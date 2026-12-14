"""Testes automatizados de segurança e robustez (caixa-preta, não destrutivos).

Grava em qa-diario/dados-brutos/AAAA-MM-DD/seguranca.json.
Não trava as contas de teste (rate limit usa e-mail fictício) e não grava tokens/senhas.
"""
import base64
import json
import sys
from datetime import datetime

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora, ambiente_do_dia, carregar_personas, chamar


def add(lista, grupo, id_, titulo, status, detalhe="", reproduzir=""):
    lista.append({
        "id": f"seg:{id_}",
        "grupo": grupo,
        "titulo": titulo,
        "status": status,
        "detalhe": detalhe,
        "como_reproduzir": reproduzir,
    })


def b64url(obj):
    raw = json.dumps(obj, separators=(",", ":")).encode()
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)

    amb = ambiente_do_dia(dia)
    if not amb["valido"]:
        print("Segurança não testada:", amb["motivo"])
        return

    personas = carregar_personas()
    checks = []

    with httpx.Client(timeout=20) as cli:
        # 1. SQL Injection e caracteres especiais no login
        payloads_sqli = [
            ("' OR '1'='1", "x"),
            ("admin'--", "x"),
            ('a" OR ""="a', "' OR 1=1--"),
        ]
        falhas_sqli = []
        for email_p, senha_p in payloads_sqli:
            info, _ = chamar(cli, "POST", "/api/v1/auth/login", json={"email": email_p, "password": senha_p})
            st = info.get("status")
            if st not in (400, 401, 422):
                falhas_sqli.append(f"{email_p!r} -> {st}")
        add(
            checks, "autenticacao", "login-sqli",
            "Login recusa payloads de SQL Injection sem erro 500",
            "passou" if not falhas_sqli else "falhou",
            "Todos os payloads retornaram 400/401/422." if not falhas_sqli else f"Respostas inesperadas: {', '.join(falhas_sqli)}",
            "POST /api/v1/auth/login com email \"' OR '1'='1\" e \"admin'--\"",
        )

        # 2. JSON malformado no login
        info_bad, _ = chamar(
            cli, "POST", "/api/v1/auth/login",
            content=b"{json-quebrado",
            headers={"Content-Type": "application/json"},
        )
        st_bad = info_bad.get("status")
        add(
            checks, "autenticacao", "login-json-invalido",
            "Login recusa JSON malformado com 400/422 (sem erro 500)",
            "passou" if st_bad in (400, 422) else ("inconclusivo" if st_bad is None else "falhou"),
            f"Respondeu {st_bad}.",
            "POST /api/v1/auth/login com corpo '{json-quebrado'",
        )

        # 3. Token inválido, adulterado e alg:none
        jwt_none = f"{b64url({'alg': 'none', 'typ': 'JWT'})}.{b64url({'sub': '00000000-0000-0000-0000-000000000000'})}."
        tokens_ruins = [
            ("malformado", "nao-e-um-jwt"),
            ("alg:none", jwt_none),
        ]
        falhas_tk = []
        for nome_t, tk in tokens_ruins:
            info, _ = chamar(cli, "GET", "/api/v1/auth/me", headers={"Authorization": f"Bearer {tk}"})
            if info.get("status") != 401:
                falhas_tk.append(f"{nome_t} -> {info.get('status')}")
        add(
            checks, "autenticacao", "token-invalido",
            "API recusa token malformado e JWT com alg:none (401)",
            "passou" if not falhas_tk else "falhou",
            "Ambos recusados com 401." if not falhas_tk else f"Respostas inesperadas: {', '.join(falhas_tk)}",
            "GET /api/v1/auth/me com Bearer inválido e JWT alg:none",
        )

        # 4. Rate limit / força bruta em e-mail fictício (não trava contas reais)
        statuses_rl = []
        for _ in range(6):
            info, _ = chamar(
                cli, "POST", "/api/v1/auth/login",
                json={"email": "qa-auto-inexistente@exemplo.invalid", "password": "SenhaErrada!123"},
            )
            statuses_rl.append(info.get("status"))
        if any(s == 500 for s in statuses_rl):
            st_rl, det_rl = "falhou", f"Erro 500 durante tentativas repetidas: {statuses_rl}"
        elif 429 in statuses_rl:
            st_rl, det_rl = "passou", f"Rate limit ativo (429): {statuses_rl}"
        else:
            st_rl, det_rl = "aviso", f"6 tentativas seguidas sem 429 (respostas: {statuses_rl}); conferir política de rate limit."
        add(
            checks, "autenticacao", "rate-limit-login",
            "Proteção contra tentativas repetidas de login (rate limit)",
            st_rl, det_rl,
            "6x POST /api/v1/auth/login seguidos com e-mail fictício",
        )

        # Testes que usam as contas configuradas
        comprador = next((p for p in personas if p["perfil"].lower().startswith("compr")), None)
        vendedor = next((p for p in personas if p["perfil"].lower().startswith("vend")), None)

        # 5. Enumeração de usuários (1 tentativa com senha errada vs e-mail inexistente)
        if comprador:
            i_inex, _ = chamar(cli, "POST", "/api/v1/auth/login",
                               json={"email": "qa-auto-enum@exemplo.invalid", "password": "SenhaErrada!999"})
            i_err, _ = chamar(cli, "POST", "/api/v1/auth/login",
                              json={"email": comprador["email"], "password": "SenhaErrada!999"})
            s1, s2 = i_inex.get("status"), i_err.get("status")
            d1 = (i_inex.get("corpo") or {}).get("detail")
            d2 = (i_err.get("corpo") or {}).get("detail")
            ok_enum = (s1 == 401 and s2 == 401 and d1 == d2)
            add(
                checks, "autenticacao", "enumeracao-usuario",
                "Login não revela se o e-mail existe (resposta genérica)",
                "passou" if ok_enum else "aviso",
                f"Inexistente: {s1} ({d1}) | Existente com senha errada: {s2} ({d2})",
                "Comparar POST /api/v1/auth/login com e-mail inexistente vs e-mail válido e senha errada",
            )

        # 6. Reuso de token revogado após switch-context + assinatura adulterada
        tk_buyer = None
        if comprador:
            _, rl = chamar(cli, "POST", "/api/v1/auth/login",
                           json={"email": comprador["email"], "password": comprador["senha"]})
            if rl is not None and rl.status_code == 200:
                d = rl.json()
                tk_inicial = d["access_token"]
                # Assinatura adulterada num token real
                partes = tk_inicial.split(".")
                if len(partes) == 3:
                    adulterado = f"{partes[0]}.{partes[1]}.{'A' * len(partes[2])}"
                    i_ad, _ = chamar(cli, "GET", "/api/v1/auth/me", headers={"Authorization": f"Bearer {adulterado}"})
                    add(
                        checks, "autenticacao", "token-adulterado",
                        "API recusa JWT com assinatura adulterada (401)",
                        "passou" if i_ad.get("status") == 401 else "falhou",
                        f"Respondeu {i_ad.get('status')}.",
                        "Alterar a assinatura de um JWT válido e chamar GET /api/v1/auth/me",
                    )
                ctx = next((c for c in d.get("available_contexts", []) if "BUYER" in (c.get("available_scopes") or [])), None)
                if ctx:
                    _, rs = chamar(
                        cli, "POST", "/api/v1/auth/switch-context",
                        json={"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": ctx["tenant_id"]},
                        headers={"Authorization": f"Bearer {tk_inicial}"},
                    )
                    if rs is not None and rs.status_code == 200:
                        tk_buyer = rs.json().get("access_token")
                        i_rev, _ = chamar(cli, "GET", "/api/v1/auth/me", headers={"Authorization": f"Bearer {tk_inicial}"})
                        add(
                            checks, "autenticacao", "token-revogado",
                            "Token anterior é recusado após troca de contexto (401)",
                            "passou" if i_rev.get("status") == 401 else "falhou",
                            f"Token antigo respondeu {i_rev.get('status')} em /api/v1/auth/me.",
                            "Fazer login, chamar switch-context e reutilizar o token antigo em GET /api/v1/auth/me",
                        )

        # 7. Troca de contexto indevida (vendedor pedindo BUYER)
        if vendedor:
            _, rl = chamar(cli, "POST", "/api/v1/auth/login",
                           json={"email": vendedor["email"], "password": vendedor["senha"]})
            if rl is not None and rl.status_code == 200:
                d = rl.json()
                ctx = (d.get("available_contexts") or [None])[0]
                if ctx:
                    i_esc, _ = chamar(
                        cli, "POST", "/api/v1/auth/switch-context",
                        json={"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": ctx["tenant_id"]},
                        headers={"Authorization": f"Bearer {d['access_token']}"},
                    )
                    st_e = i_esc.get("status")
                    add(
                        checks, "autenticacao", "contexto-indevido",
                        "Vendedor não consegue trocar para escopo BUYER (403)",
                        "passou" if st_e in (400, 403) else "falhou",
                        f"Respondeu {st_e}: {(i_esc.get('corpo') or {}).get('detail', '')}",
                        "Login como vendedor e POST /api/v1/auth/switch-context com target_scope=BUYER",
                    )

        # 8. Escalação de privilégio e SQLi/XSS em busca (com token de comprador)
        if tk_buyer:
            h = {"Authorization": f"Bearer {tk_buyer}"}
            i_adm, _ = chamar(cli, "GET", "/api/v1/tenants", headers=h)
            st_a = i_adm.get("status")
            add(
                checks, "autenticacao", "escalacao-tenants",
                "Comprador não acessa rota administrativa /api/v1/tenants (403/405)",
                "passou" if st_a in (403, 404, 405) else "falhou",
                f"Respondeu {st_a}.",
                "GET /api/v1/tenants com token de comprador (BUYER)",
            )

            i_sq, _ = chamar(cli, "GET", "/api/v1/produtos", params={"q": "' OR 1=1--"}, headers=h)
            i_xs, _ = chamar(cli, "GET", "/api/v1/produtos", params={"q": "<script>alert(1)</script>"}, headers=h)
            ok_busca = (i_sq.get("status") in (200, 400, 403, 422) and i_xs.get("status") in (200, 400, 403, 422))
            add(
                checks, "fornecimento-produtos", "produtos-sqli-xss",
                "Busca de produtos trata ou bloqueia SQLi/XSS em query params (sem 500)",
                "passou" if ok_busca else "falhou",
                f"SQLi -> {i_sq.get('status')} | XSS -> {i_xs.get('status')} (403 indica bloqueio pelo WAF)",
                "GET /api/v1/produtos?q=' OR 1=1-- e ?q=<script>alert(1)</script>",
            )

        # 9. Cabeçalhos de segurança no gateway
        try:
            rg = cli.get(BASE + "/health/ready")
            hdrs = {k.lower(): v for k, v in rg.headers.items()}
            faltando = [h for h in ("x-content-type-options", "x-frame-options") if h not in hdrs]
            add(
                checks, "infraestrutura", "headers-seguranca",
                "Gateway envia cabeçalhos básicos de segurança HTTP",
                "passou" if not faltando else "aviso",
                "Cabeçalhos presentes." if not faltando else f"Ausentes em /health/ready: {', '.join(faltando)}",
                f"curl -sI {BASE}/health/ready",
            )
        except Exception as e:
            add(checks, "infraestrutura", "headers-seguranca", "Cabeçalhos básicos de segurança HTTP",
                "inconclusivo", str(e)[:150])

    saida = pasta / "seguranca.json"
    saida.write_text(json.dumps({"quando": agora(), "dia": dia, "verificacoes": checks}, ensure_ascii=False, indent=2),
                     encoding="utf-8")
    passou = sum(1 for c in checks if c["status"] == "passou")
    falhou = sum(1 for c in checks if c["status"] == "falhou")
    aviso = sum(1 for c in checks if c["status"] == "aviso")
    print(f"Segurança: {passou} passou | {falhou} falhou | {aviso} aviso | {saida}")


if __name__ == "__main__":
    main()
