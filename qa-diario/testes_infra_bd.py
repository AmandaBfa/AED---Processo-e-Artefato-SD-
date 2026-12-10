"""Testes automatizados de Infraestrutura (AWS, caixa-preta) e de Banco de Dados (banco recriado do zero).

Grava em qa-diario/dados-brutos/AAAA-MM-DD/infra-bd.json, no mesmo formato de seguranca.json.
Infra: só leituras na AWS, sem login. Banco: roda em Docker local, nunca no RDS.
"""
import csv
import hashlib
import json
import re
import subprocess
import sys
import time
from datetime import datetime

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora

REPOS = RAIZ.parent / "repositorios-analisados"
SERVICOS_ESPERADOS = 9


def add(lista, grupo, id_, titulo, status, detalhe="", reproduzir=""):
    lista.append({"id": f"infrabd:{id_}", "grupo": grupo, "titulo": titulo, "status": status,
                  "detalhe": detalhe, "como_reproduzir": reproduzir})


def testes_infra(v):
    g = "infraestrutura"
    with httpx.Client(verify=False, timeout=20) as cli:
        # HTTP -> HTTPS
        try:
            r = cli.get(BASE.replace("https://", "http://") + "/", follow_redirects=False)
            ok = r.status_code in (301, 302, 307, 308) and r.headers.get("location", "").startswith("https://")
            add(v, g, "http-para-https", "Acesso por HTTP é redirecionado para HTTPS", "passou" if ok else "falhou",
                f"HTTP {r.status_code} → {r.headers.get('location', '-')}", f"curl -I {BASE.replace('https://', 'http://')}/")
        except Exception as e:
            add(v, g, "http-para-https", "Acesso por HTTP é redirecionado para HTTPS", "inconclusivo", str(e)[:150])

        # Saúde completa
        try:
            t0 = time.time()
            r = cli.get(f"{BASE}/health/ready?full=true")
            ms = (time.time() - t0) * 1000
            d = r.json()
            ch = d.get("checks", {})
            servs = ch.get("services", {})
            fora = [k for k, x in servs.items() if x.get("status") != "UP"]
            db = ch.get("database", {}).get("status")
            rp = ch.get("redpanda", {})
            st = "passou" if (not fora and len(servs) >= SERVICOS_ESPERADOS and db == "UP") else "falhou"
            add(v, g, "componentes", f"Todos os componentes no ar ({len(servs)} serviços, banco e Redpanda)", st,
                f"serviços fora: {fora or 'nenhum'}; banco: {db}; Redpanda: {rp.get('reachable')}/{rp.get('total')}",
                f"curl -k '{BASE}/health/ready?full=true'")
            q = rp.get("reachable", 0) == rp.get("total", -1)
            add(v, g, "redpanda-quorum", "Redpanda com todos os brokers alcançáveis",
                "passou" if q else ("aviso" if rp.get("reachable", 0) >= rp.get("min_required", 99) else "falhou"),
                f"{rp.get('reachable')}/{rp.get('total')} (mínimo {rp.get('min_required')})")
            add(v, g, "latencia-health", "Verificação de saúde responde em menos de 2 s",
                "passou" if ms < 2000 else "aviso", f"{ms:.0f} ms (interno: {d.get('latencyMs')} ms)")
        except Exception as e:
            add(v, g, "componentes", "Todos os componentes no ar", "inconclusivo", str(e)[:150])

        # Balanceamento entre instâncias
        nos = set()
        for _ in range(8):
            try:
                nos.add(cli.get(f"{BASE}/health/ready").json().get("node"))
            except Exception:
                pass
        nos.discard(None)
        add(v, g, "balanceamento", "Load balancer distribui entre mais de uma instância",
            "passou" if len(nos) >= 2 else ("aviso" if nos else "inconclusivo"),
            f"instâncias vistas em 8 chamadas: {sorted(nos) or '-'}", f"repetir curl -k {BASE}/health/ready e olhar o campo node")

        # Rota inexistente
        try:
            r = cli.get(f"{BASE}/api/v1/rota-inexistente-qa")
            st = "passou" if r.status_code in (401, 404) else ("falhou" if r.status_code >= 500 else "aviso")
            add(v, g, "rota-inexistente", "Rota inexistente da API responde 404/401, nunca 5xx", st,
                f"HTTP {r.status_code}", f"curl -k {BASE}/api/v1/rota-inexistente-qa")
        except Exception as e:
            add(v, g, "rota-inexistente", "Rota inexistente da API responde 404/401", "inconclusivo", str(e)[:150])

        # HSTS e certificado
        try:
            r = cli.get(f"{BASE}/")
            add(v, g, "hsts", "HTTPS com cabeçalho Strict-Transport-Security",
                "passou" if r.headers.get("strict-transport-security") else "aviso",
                r.headers.get("strict-transport-security", "ausente"))
        except Exception as e:
            add(v, g, "hsts", "HTTPS com cabeçalho Strict-Transport-Security", "inconclusivo", str(e)[:150])
        try:
            httpx.get(f"{BASE}/health/ready", timeout=15)
            add(v, g, "certificado", "Certificado HTTPS válido (confiado pelo navegador)", "passou")
        except httpx.ConnectError as e:
            add(v, g, "certificado", "Certificado HTTPS válido (confiado pelo navegador)", "aviso",
                "certificado autoassinado: o navegador mostra alerta" if "self" in str(e).lower() else str(e)[:150])
        except Exception as e:
            add(v, g, "certificado", "Certificado HTTPS válido", "inconclusivo", str(e)[:150])


def matriz_aprovada():
    src = (REPOS / "BDSD/migrations/021_rls_public_por_servico.sql")
    if not src.exists():
        return {}
    m = {}
    for t, r, ops in re.findall(r"\('(\w+)',\s*'(svc_\w+)',\s*'([A-Z, ]+)'\)", src.read_text()):
        m[(t, r)] = {o.strip() for o in ops.split(",")}
    return m


def testes_banco(v, pasta):
    g = "banco-de-dados"
    mig = sorted(p.name for p in (REPOS / "BDSD/migrations").glob("*.sql"))
    nums = [int(n[:3]) for n in mig if n[:3].isdigit()]
    buracos = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
    dup = sorted({n for n in nums if nums.count(n) > 1})
    add(v, g, "migrations-sequencia", f"Migrations numeradas sem lacuna nem número repetido ({len(mig)} arquivos)",
        "passou" if not buracos and not dup else "falhou", f"lacunas: {buracos or '-'}; repetidos: {dup or '-'}")
    rls = [n for n in mig if "row level security" in (REPOS / "BDSD/migrations" / n).read_text().lower()]
    add(v, g, "rls-nas-migrations", "RLS das tabelas compartilhadas está nas migrations (chega à AWS)",
        "passou" if any(n.startswith("021") for n in rls) else "falhou", f"migrations com RLS: {', '.join(rls) or 'nenhuma'}")

    saida = pasta / "banco"
    rc = subprocess.run(["bash", str(RAIZ / "banco/recriar_banco.sh"), str(saida)], capture_output=True, text=True,
                        timeout=900).returncode
    if rc == 3:
        add(v, g, "recriar-banco", "Banco recriado do zero com BDSD + Infra", "inconclusivo",
            "Docker indisponível nesta máquina; teste não executado")
        return
    log = (saida / "aplicacao.log").read_text(errors="replace") if (saida / "aplicacao.log").exists() else ""
    passos = re.findall(r"^(.*) rc=(\d+)$", log, re.M)
    erros = [p for p, c in passos if c != "0"]
    add(v, g, "recriar-banco", f"Banco recriado do zero na ordem do deploy da AWS ({len(passos)} scripts)",
        "passou" if passos and not erros else "falhou", f"com erro: {erros or 'nenhum'}",
        "bash qa-diario/banco/recriar_banco.sh <pasta>")

    tent = list(csv.DictReader(open(saida / "tentativas.csv"), delimiter=";")) if (saida / "tentativas.csv").exists() else []
    for t in tent:
        add(v, g, f"ca050:{t['servico']}:{t['tipo']}:{hashlib.md5(t['operacao'].encode()).hexdigest()[:6]}",
            f"CA-050 {t['servico']}: {t['operacao']} → esperado {t['esperado']}",
            "passou" if t["resultado"] == "OK" else "falhou", f"obtido {t['obtido']}: {t['detalhe'][:110]}",
            "bash qa-diario/banco/tentativas_rls.sh (com o banco recriado)")

    m = matriz_aprovada()
    if m and (saida / "matriz.csv").exists():
        mp = {"sel": "SELECT", "ins": "INSERT", "upd": "UPDATE", "del": "DELETE"}
        tabs = {t for t, _ in m}
        extra = []
        for l in csv.DictReader(x for x in open(saida / "matriz.csv") if x.count(",") >= 7):
            if l["schema"] != "public" or l["tabela"] not in tabs:
                continue
            ef = {mp[k] for k in mp if l[k] == "t"}
            a_mais = ef - m.get((l["tabela"], l["papel"]), set())
            if a_mais:
                extra.append(f"{l['papel']}→{l['tabela']} {'+'.join(sorted(a_mais))}")
        add(v, g, "matriz-aprovada", "Permissões efetivas no public não vão além da matriz aprovada (#25, migration 021)",
            "passou" if not extra else "falhou", f"além da matriz: {extra or 'nada'}")


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)
    v = []
    testes_infra(v)
    testes_banco(v, pasta)
    (pasta / "infra-bd.json").write_text(json.dumps({"gerado_em": agora(), "verificacoes": v}, ensure_ascii=False, indent=1))
    c = {}
    for x in v:
        c[x["status"]] = c.get(x["status"], 0) + 1
    print("infra-bd:", c)


if __name__ == "__main__":
    main()
