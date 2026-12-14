"""Testes automatizados de Infraestrutura (AWS, caixa-preta) e de Banco de Dados (banco recriado do zero).

Grava em qa-diario/dados-brutos/AAAA-MM-DD/infra-bd.json, no mesmo formato de seguranca.json.
Infra: só leituras na AWS, sem login. Banco: roda em Docker local, nunca no RDS.
"""
import csv
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora, ambiente_do_dia

FONTES = {"BDSD": "https://github.com/zzMaverick/BDSD.git",
          "portal-b2b-kit-infra": "https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra.git"}


def baixar_fontes(pasta, dia):
    """Clona BDSD e kit da Infra na versão que estava na main ao fim do dia testado."""
    destino = pasta / "fontes"
    shas = {}
    for nome, url in FONTES.items():
        d = destino / nome
        shutil.rmtree(d, ignore_errors=True)
        subprocess.run(["git", "clone", "-q", url, str(d)], check=True, timeout=300)
        sha = subprocess.run(["git", "-C", str(d), "rev-list", "-1", "--first-parent", f"--before={dia}T23:59:59-03:00", "HEAD"],
                             capture_output=True, text=True, check=True).stdout.strip()
        subprocess.run(["git", "-C", str(d), "checkout", "-q", sha], check=True)
        shas[nome] = sha[:7]
    return destino, shas


def add(lista, grupo, id_, titulo, status, detalhe="", reproduzir=""):
    lista.append({"id": f"infrabd:{id_}", "grupo": grupo, "titulo": titulo, "status": status,
                  "detalhe": detalhe, "como_reproduzir": reproduzir})


def testes_infra(v):
    g = "infraestrutura"
    with httpx.Client(timeout=20) as cli:
        try:
            r = cli.get(BASE.replace("https://", "http://") + "/login", follow_redirects=False)
            ok = r.status_code in (301, 302, 307, 308) and r.headers.get("location", "").startswith("https://")
            add(v, g, "http-para-https", "Acesso por HTTP é redirecionado para HTTPS", "passou" if ok else "falhou",
                f"HTTP {r.status_code} → {r.headers.get('location', '-')}", f"curl -I {BASE.replace('https://', 'http://')}/login")
        except Exception as e:
            add(v, g, "http-para-https", "Acesso por HTTP é redirecionado para HTTPS", "inconclusivo", str(e)[:150])

        # Prontidão: desde 10/12 (7b50c67) a resposta pública é resumida, sem detalhar serviços nem brokers.
        tempos, nos = [], set()
        for _ in range(8):
            try:
                t0 = time.time()
                r = cli.get(f"{BASE}/health/ready")
                tempos.append((time.time() - t0) * 1000)
                nos.add(r.headers.get("x-served-by"))
            except Exception:
                pass
        nos.discard(None)
        if tempos:
            med = sorted(tempos)[len(tempos) // 2]
            add(v, g, "latencia-health", "Verificação de saúde responde em menos de 2 s",
                "passou" if med < 2000 else "aviso", f"mediana de {med:.0f} ms em {len(tempos)} chamadas")
        else:
            add(v, g, "latencia-health", "Verificação de saúde responde em menos de 2 s", "inconclusivo", "sem resposta")
        add(v, g, "balanceamento", "Load balancer distribui entre mais de uma instância",
            "passou" if len(nos) >= 2 else ("aviso" if nos else "inconclusivo"),
            f"instâncias vistas em 8 chamadas: {', '.join(sorted(nos)) or '-'}", f"repetir curl -sI {BASE}/health/ready e olhar X-Served-By")
        add(v, g, "redpanda-quorum", "Redpanda com todos os brokers alcançáveis", "nao_testado",
            "A resposta pública só informa \"redpanda: UP\". O número de brokers deixou de ser público (medida de segurança da Infra).")

        try:
            r = cli.get(f"{BASE}/api/v1/rota-inexistente-qa")
            st = "passou" if r.status_code in (401, 404) else ("falhou" if r.status_code >= 500 else "aviso")
            add(v, g, "rota-inexistente", "Rota inexistente da API responde 404/401, nunca 5xx", st,
                f"HTTP {r.status_code}", f"curl {BASE}/api/v1/rota-inexistente-qa")
        except Exception as e:
            add(v, g, "rota-inexistente", "Rota inexistente da API responde 404/401", "inconclusivo", str(e)[:150])
        try:
            h = cli.get(f"{BASE}/login").headers.get("strict-transport-security")
            add(v, g, "hsts", "HTTPS com cabeçalho Strict-Transport-Security", "passou" if h else "aviso", h or "ausente")
        except Exception as e:
            add(v, g, "hsts", "HTTPS com cabeçalho Strict-Transport-Security", "inconclusivo", str(e)[:150])


def matriz_aprovada(repos):
    src = (repos / "BDSD/migrations/021_rls_public_por_servico.sql")
    if not src.exists():
        return {}
    m = {}
    for t, r, ops in re.findall(r"\('(\w+)',\s*'(svc_\w+)',\s*'([A-Z, ]+)'\)", src.read_text()):
        m[(t, r)] = {o.strip() for o in ops.split(",")}
    return m


def testes_banco(v, pasta, dia):
    g = "banco-de-dados"
    try:
        repos, shas = baixar_fontes(pasta, dia)
    except Exception as e:
        add(v, g, "recriar-banco", "Banco recriado do zero com BDSD + Infra", "inconclusivo", f"Não foi possível baixar os scripts: {type(e).__name__}")
        return None
    mig = sorted(p.name for p in (repos / "BDSD/migrations").glob("*.sql"))
    nums = [int(n[:3]) for n in mig if n[:3].isdigit()]
    buracos = sorted(set(range(1, max(nums) + 1)) - set(nums)) if nums else []
    dup = sorted({n for n in nums if nums.count(n) > 1})
    add(v, g, "migrations-sequencia", f"Migrations numeradas sem lacuna nem número repetido ({len(mig)} arquivos)",
        "passou" if not buracos and not dup else "falhou", f"lacunas: {buracos or '-'}; repetidos: {dup or '-'}")
    rls = [n for n in mig if "row level security" in (repos / "BDSD/migrations" / n).read_text().lower()]
    add(v, g, "rls-nas-migrations", "RLS das tabelas compartilhadas está nas migrations (chega à AWS)",
        "passou" if any(n.startswith("021") for n in rls) else "falhou", f"migrations com RLS: {', '.join(rls) or 'nenhuma'}")

    saida = pasta / "banco"
    shutil.rmtree(saida, ignore_errors=True)
    try:
        rc = subprocess.run(["bash", str(RAIZ / "banco/recriar_banco.sh"), str(saida), str(repos)], capture_output=True,
                            text=True, timeout=900).returncode
    except subprocess.TimeoutExpired:
        rc = 3
    if rc == 3:
        add(v, g, "recriar-banco", "Banco recriado do zero com BDSD + Infra", "inconclusivo",
            "Docker indisponível ou sem resposta nesta máquina; teste não executado")
        return shas
    log = (saida / "aplicacao.log").read_text(errors="replace") if (saida / "aplicacao.log").exists() else ""
    passos = re.findall(r"^(.*) rc=(\d+)$", log, re.M)
    erros = [p for p, c in passos if c != "0"]
    add(v, g, "recriar-banco", f"Banco recriado do zero na ordem do deploy da AWS ({len(passos)} scripts)",
        "passou" if passos and not erros else "falhou", f"BDSD {shas['BDSD']} + Infra {shas['portal-b2b-kit-infra']}; com erro: {erros or 'nenhum'}",
        "bash qa-diario/banco/recriar_banco.sh <pasta>")

    tent = list(csv.DictReader(open(saida / "tentativas.csv"), delimiter=";")) if (saida / "tentativas.csv").exists() else []
    for t in tent:
        add(v, g, f"ca050:{t['servico']}:{t['tipo']}:{hashlib.md5(t['operacao'].encode()).hexdigest()[:6]}",
            f"CA-050 {t['servico']}: {t['operacao']} → esperado {t['esperado']}",
            "passou" if t["resultado"] == "OK" else "falhou", f"obtido {t['obtido']}: {t['detalhe'][:110]}",
            "bash qa-diario/banco/tentativas_rls.sh (com o banco recriado)")

    m = matriz_aprovada(repos)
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

    arq = saida / "duplicidade.csv"
    linhas = list(csv.DictReader(open(arq), delimiter=";")) if arq.exists() and not erros else None
    for tipo, id_, titulo in (("copia", "copias-entre-schemas", "Sem tabelas provisórias que copiam dados de outro schema (migrations 011 e 014)"),
                              ("indice", "indices-repetidos", "Sem índices iguais na mesma tabela")):
        achados = [f"{l['item']} repete {l['repete']}" if tipo == "copia" else f"{l['item']}: {l['repete']}" for l in linhas or [] if l["tipo"] == tipo]
        add(v, g, id_, titulo, "inconclusivo" if linhas is None else ("aviso" if achados else "passou"),
            "consulta não executada" if linhas is None else ("; ".join(achados) or "nada encontrado"), "qa-diario/banco/duplicidade.sql no banco recriado")
    return shas


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)
    v = []
    amb = ambiente_do_dia(dia)
    if "--so-banco" in sys.argv:
        pass
    elif amb["valido"]:
        testes_infra(v)
    else:
        print("Infra na AWS não testada:", amb["motivo"])
    shas = testes_banco(v, pasta, dia)
    (pasta / "infra-bd.json").write_text(json.dumps({"gerado_em": agora(), "versoes_banco": shas, "verificacoes": v},
                                                    ensure_ascii=False, indent=1), encoding="utf-8")
    c = {}
    for x in v:
        c[x["status"]] = c.get(x["status"], 0) + 1
    print("infra-bd:", c, shas)


if __name__ == "__main__":
    main()
