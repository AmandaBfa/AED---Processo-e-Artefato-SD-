"""Coleta de evidências da AWS de integração (rodada das 23:00).

Grava em qa-diario/dados-brutos/AAAA-MM-DD/:
  aws.json        respostas resumidas (sem tokens, sem senhas)
  prints/*.png    telas do portal
Nenhum dado é criado no ambiente por este script.
"""
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import httpx

# Domínio oficial. Desde 10/12/2026 23:37 a Infra recusa (403) qualquer acesso direto pelo endereço do ALB.
BASE = os.environ.get("QA_AWS_URL", "https://portal-b2b.printf-pedro.com.br").rstrip("/")
TZ = ZoneInfo("America/Sao_Paulo")
RAIZ = Path(__file__).resolve().parent

# Rotas por grupo. "esperado_sem_login" é o código correto quando não há token.
ROTAS = [
    ("Autenticação", "usuarios-service", "GET", "/api/v1/auth/me", 401),
    ("Fornecimento e Produtos", "produtos-service", "GET", "/api/v1/produtos", 401),
    ("Fornecimento e Produtos", "fornecimentos-service", "GET", "/api/v1/fornecimentos", 401),
    ("Compra e Demanda", "demanda-service", "GET", "/api/v1/demandas", 401),
    ("Mercado, Negociação e Pedidos", "mercado-service", "GET", "/api/v1/mercado/negociacoes", 401),
    ("Mercado, Negociação e Pedidos", "negociacao-service", "GET", "/api/v1/negociacoes", 401),
    ("Mercado, Negociação e Pedidos", "pedidos-service", "GET", "/api/v1/pedidos", 401),
    ("Logística/Transporte", "transportadoras-service", "GET", "/api/v1/transportadoras", 401),
    ("Logística/Transporte", "logistica-service", "GET", "/api/v1/logistica/entregas", 401),
    ("Logística/Transporte", "logistica-service", "GET", "/api/v1/logistica/solicitacoes", 401),
    ("Infraestrutura", "gateway", "GET", "/.well-known/jwks.json", 200),
]


def agora():
    return datetime.now(TZ).isoformat(timespec="seconds")


def carregar_personas():
    arq = RAIZ / ".env.qa"
    vals = {}
    if arq.exists():
        for linha in arq.read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if linha and not linha.startswith("#") and "=" in linha:
                k, v = linha.split("=", 1)
                vals[k.strip()] = v.strip().strip('"').strip("'")
    personas = []
    for i in range(1, 10):
        email = vals.get(f"QA_PERSONA_{i}_EMAIL")
        senha = vals.get(f"QA_PERSONA_{i}_SENHA")
        if email and senha:
            personas.append({"perfil": vals.get(f"QA_PERSONA_{i}_PERFIL") or f"conta-{i}",
                             "email": email, "senha": senha})
    return personas


def resumo_corpo(r):
    """Resumo do corpo sem dados sensíveis: tipo, tamanho, chaves e contagem."""
    try:
        d = r.json()
    except Exception:
        return {"tipo": "texto", "tamanho": len(r.content), "inicio": r.text[:160]}
    if isinstance(d, list):
        return {"tipo": "lista", "itens": len(d), "chaves_item": sorted(d[0].keys())[:20] if d and isinstance(d[0], dict) else []}
    if isinstance(d, dict):
        out = {"tipo": "objeto", "chaves": sorted(d.keys())[:25]}
        for k in ("items", "itens", "data", "content", "results"):
            if isinstance(d.get(k), list):
                out["itens"] = len(d[k])
        for k in ("correlation_id", "correlationId", "code", "title", "detail", "message", "mensagem", "erro", "error", "status"):
            if k in d and not isinstance(d[k], (dict, list)):
                out[k] = str(d[k])[:200]
        return out
    return {"tipo": type(d).__name__}


def chamar(cli, metodo, rota, **kw):
    t0 = time.perf_counter()
    try:
        r = cli.request(metodo, BASE + rota, **kw)
        return {"status": r.status_code, "ms": round((time.perf_counter() - t0) * 1000), "corpo": resumo_corpo(r)}, r
    except Exception as e:
        return {"status": None, "ms": round((time.perf_counter() - t0) * 1000), "erro": f"{type(e).__name__}: {e}"[:200]}, None


def diagnosticar_ambiente(tentativas=3, espera=20):
    """Diz se o ambiente pode ser testado. Bloqueio de endereço ou AWS desligada não é defeito dos grupos."""
    motivo = ""
    for i in range(tentativas):
        try:
            r = httpx.get(BASE + "/health/ready", timeout=20)
            if r.status_code == 200:
                return {"valido": True, "motivo": ""}
            if r.status_code == 403:
                motivo = f"O endereço usado no teste foi recusado pela borda da AWS (403): {r.text[:120]}"
            elif r.status_code in (502, 503, 504):
                motivo = f"AWS desligada ou sem instâncias no ar (HTTP {r.status_code})."
                try:  # 503 do próprio sistema (JSON com status) é resultado válido, não ambiente desligado
                    if "status" in r.json():
                        return {"valido": True, "motivo": ""}
                except Exception:
                    pass
            else:
                motivo = f"/health/ready respondeu HTTP {r.status_code}."
        except Exception as e:
            motivo = f"Sem conexão com o ambiente: {type(e).__name__}: {str(e)[:120]}"
        if i < tentativas - 1:
            time.sleep(espera)
    return {"valido": False, "motivo": motivo}


def ambiente_do_dia(dia):
    """Diz se os testes do dia podem rodar contra a AWS.

    Vale o diagnóstico gravado pela coleta e, no dia corrente, também uma checagem feita agora: se o Mac dormir
    no meio da rodada, o resto dela pode rodar com a AWS já desligada (aconteceu em 15/12, retomada às 08:11)."""
    arq = RAIZ / "dados-brutos" / dia / "aws.json"
    gravado = (json.loads(arq.read_text(encoding="utf-8")).get("ambiente") if arq.exists() else None) or {"valido": True, "motivo": ""}
    if not gravado["valido"] or dia != datetime.now(TZ).date().isoformat():
        return gravado
    agora_ = diagnosticar_ambiente(2, 15)
    if not agora_["valido"]:
        agora_["motivo"] = f"No momento deste teste ({datetime.now(TZ):%d/%m %H:%M}): {agora_['motivo']}"
    return agora_


def campo(d, *nomes):
    for n in nomes:
        if isinstance(d, dict) and n in d:
            return d[n]
    return None


def testar_persona(cli, p):
    res = {"perfil": p["perfil"], "login": None, "contextos": [], "rotas": []}
    info, r = chamar(cli, "POST", "/api/v1/auth/login", json={"email": p["email"], "password": p["senha"]})
    res["login"] = info
    if not r or r.status_code != 200:
        return res
    d = r.json()
    user = d.get("user") or {}
    res["usuario"] = {k: user.get(k) for k in ("platform_role", "platformRole", "status", "must_change_password") if k in user}
    token = d.get("access_token")
    ctxs = d.get("available_contexts") or []
    alvo = []
    for c in ctxs:
        escopos = campo(c, "scopes", "available_scopes", "operational_scopes", "allowed_scopes") or []
        if isinstance(escopos, str):
            escopos = [escopos]
        tenant = campo(c, "tenant_id", "tenantId")
        resumo = {"empresa": campo(c, "legal_name", "legalName"), "tipo_filial": campo(c, "branch_type", "branchType"),
                  "escopos": escopos, "chaves": sorted(c.keys()) if isinstance(c, dict) else []}
        res["contextos"].append(resumo)
        for e in escopos or [None]:
            alvo.append((tenant, e, resumo["empresa"]))

    tokens = []
    for grupo, servico, metodo, rota, _ in ROTAS:
        info, _ = chamar(cli, metodo, rota, headers={"Authorization": f"Bearer {token}"})
        res["rotas"].append({"contexto": "sem contexto", "grupo": grupo, "servico": servico, "rota": rota, **info})
    for tenant, escopo, empresa in alvo[:6]:
        body = {"view_mode": "SINGLE", "target_scope": escopo, "target_tenant_id": tenant}
        # A troca de contexto revoga o token anterior: cada contexto parte de um login novo.
        _, rl = chamar(cli, "POST", "/api/v1/auth/login", json={"email": p["email"], "password": p["senha"]})
        tk_login = rl.json().get("access_token") if rl is not None and rl.status_code == 200 else token
        info, r2 = chamar(cli, "POST", "/api/v1/auth/switch-context", json=body, headers={"Authorization": f"Bearer {tk_login}"})
        res.setdefault("trocas_contexto", []).append({"empresa": empresa, "escopo": escopo, **info})
        if r2 is not None and r2.status_code == 200:
            tokens.append((f"{empresa} / {escopo}", r2.json().get("access_token")))

    for nome_ctx, tk in tokens:
        if not tk:
            continue
        for grupo, servico, metodo, rota, _ in ROTAS:
            info, _ = chamar(cli, metodo, rota, headers={"Authorization": f"Bearer {tk}"})
            res["rotas"].append({"contexto": nome_ctx, "grupo": grupo, "servico": servico, "rota": rota, **info})
    return res


def prints(destino, personas):
    from playwright.sync_api import sync_playwright
    out = []
    destino.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        nav = pw.chromium.launch(channel="chrome", headless=True)
        for largura, nome in ((1366, "desktop"), (390, "celular")):
            ctx = nav.new_context(viewport={"width": largura, "height": 900})
            pg = ctx.new_page()
            erros = []
            pg.on("console", lambda m: erros.append(m.text[:200]) if m.type == "error" else None)
            try:
                pg.goto(BASE + "/", wait_until="load", timeout=45000); pg.wait_for_timeout(3000)
                arq = destino / f"inicio-{nome}.png"
                pg.screenshot(path=str(arq), full_page=True)
                out.append({"tela": f"inicio-{nome}", "arquivo": arq.name, "titulo": pg.title(), "erros_console": erros[:10]})
            except Exception as e:
                out.append({"tela": f"inicio-{nome}", "erro": str(e)[:200]})
            ctx.close()
        # Login pelo portal com cada conta (a senha é digitada no campo, nunca gravada)
        for p in personas:
            ctx = nav.new_context(viewport={"width": 1366, "height": 900})
            pg = ctx.new_page()
            erros = []
            pg.on("console", lambda m: erros.append(m.text[:200]) if m.type == "error" else None)
            slug = "".join(ch for ch in p["perfil"].lower() if ch.isalnum() or ch == "-")
            try:
                pg.goto(BASE + "/", wait_until="load", timeout=45000)
                pg.wait_for_timeout(1500)
                pg.fill("input[type=email], input[name=email], #email", p["email"], timeout=8000)
                pg.fill("input[type=password]", p["senha"], timeout=8000)
                pg.click("button[type=submit], button:has-text('Entrar')", timeout=8000)
                pg.wait_for_timeout(5000)
                escolheu = None
                if pg.get_by_text("Escolha o contexto").count():
                    pg.screenshot(path=str(destino / f"login-{slug}-contexto.png"), full_page=True)
                    out.append({"tela": f"login-{slug}-contexto", "perfil": p["perfil"], "arquivo": f"login-{slug}-contexto.png",
                                "titulo": "Escolha do contexto"})
                    botao = pg.locator("main button, form button, .card button, button").filter(has_text="—").first
                    escolheu = botao.inner_text(timeout=5000)
                    botao.click(timeout=8000)
                    pg.wait_for_timeout(5000)
                arq = destino / f"login-{slug}.png"
                pg.screenshot(path=str(arq), full_page=True)
                out.append({"tela": f"login-{slug}", "perfil": p["perfil"], "arquivo": arq.name, "titulo": pg.title(),
                            "url_final": pg.url.replace(BASE, ""), "contexto_escolhido": escolheu,
                            "aviso_demo": pg.get_by_text("fictícios").count() > 0, "erros_console": erros[:10]})
            except Exception as e:
                out.append({"tela": f"login-{slug}", "perfil": p["perfil"], "erro": str(e)[:200]})
            ctx.close()
        nav.close()
    return out


# Telas do portal e a área de negócio que cada uma mostra. Ignora chamadas globais (login, notificações).
TELAS_AREAS = [
    ("vendedor", "Fornecedor", "/fornecimentos", "Produtos e Fornecimentos"),
    ("comprador", "Comprador", "/pedidos", "Pedidos"),
    ("comprador", "Comprador", "/fretes/entregas", "Fretes"),
    ("comprador", "Comprador", "/fretes/cotacoes", "Fretes"),
    ("comprador", "Comprador", "/demandas/nova", "Demanda"),
    ("comprador", "Comprador", "/mercado/negociacoes", "Mercado"),
    ("vendedor", "Fornecedor", "/mercado/fornecedor", "Mercado"),
    ("comprador", "Comprador", "/dashboard", "Visão geral"),
    ("vendedor", "Fornecedor", "/mercado/negociacoes", "Mercado"),
    ("comprador", "Comprador", "/negociacoes", "Negociações"),
]


def produto_com_oferta(p):
    """Id de um produto com oferta disponível, para abrir a vitrine do Mercado com preço na tela."""
    with httpx.Client(timeout=20) as cli:
        d = cli.post(BASE + "/api/v1/auth/login", json={"email": p["email"], "password": p["senha"]}).json()
        for c in d.get("available_contexts") or []:
            if "BUYER" not in c["available_scopes"]:
                continue
            t = cli.post(BASE + "/api/v1/auth/switch-context", headers={"Authorization": f"Bearer {d['access_token']}"},
                         json={"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": c["tenant_id"]}).json()
            h = {"Authorization": f"Bearer {t['access_token']}"}
            fs = cli.get(BASE + "/api/v1/fornecimentos", headers=h).json().get("itens") or []
            for f in fs:
                if (f.get("quantidade_disponivel") or 0) > 0 and (f.get("preco") or 0) > 0:
                    r = cli.get(BASE + f"/api/v1/mercado/produtos/{f['produto_id']}/ofertas", headers=h)
                    if r.status_code == 200 and "preco" in r.text:
                        return f["produto_id"]
            break
    return None


def telas_api(personas, pasta=None):
    """Abre cada tela do portal logado e registra as chamadas de API de negócio que o navegador faz."""
    from playwright.sync_api import sync_playwright
    P = {p["perfil"]: p for p in personas}
    out = []
    telas = list(TELAS_AREAS)
    try:
        pid = produto_com_oferta(P["comprador"])
        if pid:
            telas.append(("comprador", "Comprador", f"/mercado/produtos/{pid}/ofertas", "Mercado"))
    except Exception:
        pass
    with sync_playwright() as pw:
        nav = pw.chromium.launch(channel="chrome", headless=True)
        for perfil in dict.fromkeys(t[0] for t in telas):
            if perfil not in P:
                continue
            alvo = next(t[1] for t in telas if t[0] == perfil)
            pg = nav.new_context().new_page()
            chamadas = []
            pg.on("response", lambda r: chamadas.append(f"{r.request.method} {r.url.replace(BASE, '').split('?')[0]} {r.status}")
                  if "/api/" in r.url else None)
            try:
                pg.goto(BASE + "/", wait_until="load", timeout=45000)
                pg.fill("input[type=email], input[name=email], #email", P[perfil]["email"], timeout=8000)
                pg.fill("input[type=password]", P[perfil]["senha"], timeout=8000)
                pg.click("button[type=submit], button:has-text('Entrar')", timeout=8000)
                pg.wait_for_timeout(3500)
                if pg.get_by_text("Escolha o contexto").count():
                    bt = pg.locator("button").filter(has_text="—")
                    a = bt.filter(has_text=alvo)
                    (a.first if a.count() else bt.first).click(timeout=8000)
                    pg.wait_for_timeout(3000)
            except Exception as e:
                out.append({"perfil": perfil, "erro": str(e)[:200]})
                continue
            for per, _, rota, area in telas:
                if per != perfil:
                    continue
                chamadas.clear()
                try:
                    pg.goto(BASE + rota, wait_until="load", timeout=30000)
                    pg.wait_for_timeout(3500)
                except Exception as e:
                    out.append({"perfil": perfil, "rota": rota, "area": area, "erro": str(e)[:200]})
                    continue
                neg = sorted({c for c in chamadas if not c.split()[1].startswith(("/api/auth", "/api/logistica/notificacoes"))})
                texto = pg.locator("body").inner_text()
                invalidos = sorted({m for m in re.findall(r"\S*(?:NaN|undefined|\[object Object\])\S*", texto)})[:5]
                arq = None
                if invalidos and pasta:
                    arq = f"valor-invalido-{perfil}-{area.lower().split()[0]}-{len(out)}.png"
                    pg.screenshot(path=str(pasta / arq))
                out.append({"perfil": perfil, "rota": rota, "area": area, "chamadas": neg, "valores_invalidos": invalidos, "print": arq,
                            "usa_api": any(c.endswith(tuple(f" {x}" for x in range(200, 300))) for c in neg)})
        nav.close()
    return out


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)
    rel = {"inicio": agora(), "base": BASE, "dia": dia}
    personas = carregar_personas()
    rel["personas_configuradas"] = [p["perfil"] for p in personas]
    rel["ambiente"] = diagnosticar_ambiente()
    if not rel["ambiente"]["valido"]:
        rel["fim"] = agora()
        (pasta / "aws.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
        print("AWS não testada:", rel["ambiente"]["motivo"])
        return

    with httpx.Client(timeout=20) as cli:
        info, r = chamar(cli, "GET", "/health/ready?full=true")
        saude = {"geral": info}
        if r is not None and r.status_code in (200, 503):
            d = r.json()
            saude["status"] = d.get("status")
            saude["checks"] = d.get("checks")
        rel["saude"] = saude
        rel["sem_login"] = []
        for grupo, servico, metodo, rota, esperado in ROTAS:
            info, _ = chamar(cli, metodo, rota)
            rel["sem_login"].append({"grupo": grupo, "servico": servico, "rota": rota, "esperado": esperado, **info})
        rel["certificado_valido"] = True
        try:
            httpx.get(BASE + "/health/ready", timeout=10)
        except Exception as e:
            rel["certificado_valido"] = False
            rel["certificado_erro"] = str(e)[:200]
        rel["personas"] = [testar_persona(cli, p) for p in personas]

    try:
        rel["telas"] = prints(pasta / "prints", personas)
        rel["telas_api"] = telas_api(personas, pasta / "prints")
    except Exception as e:
        rel["telas"] = [{"erro": f"{type(e).__name__}: {e}"[:300]}]

    rel["fim"] = agora()
    (pasta / "aws.json").write_text(json.dumps(rel, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for p in rel["personas"] if (p["login"] or {}).get("status") == 200)
    print(f"AWS: {saude.get('status')} | logins ok {ok}/{len(personas)} | telas {len(rel['telas'])} | {pasta/'aws.json'}")


if __name__ == "__main__":
    main()
