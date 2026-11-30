#!/usr/bin/env python3
"""
Testes DINÂMICOS (caixa-preta) do Identity-Service — Grupo de Teste e Qualidade.

Executa pedidos HTTP contra uma instância LOCAL do serviço com o seed de demonstração
(`seed-demo.sql`) aplicado. Usa só a biblioteca padrão do Python.

Uso:  python -I qa-dynamic-tests-identity.py [BASE_URL] [saida.json]
      BASE_URL padrão: http://127.0.0.1:8081

Efeitos colaterais no ambiente de teste: bloqueia e reativa o utilizador
`transportador@...`, suspende e reativa `comprador@...` e revoga sessões. Não rode
contra o ambiente público do grupo.
"""
import base64, hashlib, hmac, json, sys, time, urllib.error, urllib.parse, urllib.request

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8081").rstrip("/")
OUT = sys.argv[2] if len(sys.argv) > 2 else "dynamic-results-identity.json"
PW = "SenhaForte@2026!"  # senha de demonstração documentada em pages/js/personas.js
U = {k: f"{k}@agrobrasil.com.br" for k in ("admin", "fornecedor", "comprador", "transportador", "platform-admin")}
ID_COMPRADOR = "01900000-0000-7000-8000-000000000103"
ID_TRANSPORTADOR = "01900000-0000-7000-8000-000000000104"
GROUP_ID = "01900000-0000-7000-8000-000000000001"
TENANT_FORA = "01900000-0000-7000-8000-000000000030"  # AgroLog: fornecedor não é membro
PROBLEM_FIELDS = {"type", "title", "status", "code", "detail", "correlation_id"}
R = []


def rec(tid, nome, ca, ok, evid, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R.append({"id": tid, "nome": nome, "criterio": ca, "status": st, "evidencia": evid})
    print(f"[{st:7}] {tid} {nome} :: {evid}")


def call(method, path, body=None, token=None, headers=None, raw=None, ctype="application/json; charset=utf-8"):
    h = dict(headers or {})
    data = raw
    if body is not None:
        data = json.dumps(body).encode()
    if data is not None and ctype and "Content-Type" not in h:
        h["Content-Type"] = ctype
    if token:
        h["Authorization"] = f"Bearer {token}"
    rq = urllib.request.Request(BASE + path, data=data, method=method, headers=h)
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(rq, timeout=20) as r:
            st, hd, b = r.status, {k.lower(): v for k, v in r.headers.items()}, r.read()
    except urllib.error.HTTPError as e:
        st, hd, b = e.code, {k.lower(): v for k, v in e.headers.items()}, e.read()
    dt = time.perf_counter() - t0
    try:
        js = json.loads(b) if b else None
    except ValueError:
        js = None
    return st, hd, js, dt, b


def code(js):
    return (js or {}).get("code") if isinstance(js, dict) else None


def b64d(s):
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def b64e(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def jwt_parts(tok):
    h, p, s = tok.split(".")
    return json.loads(b64d(h)), json.loads(b64d(p)), s


def login(email, pw=PW):
    return call("POST", "/api/v1/auth/login", {"email": email, "password": pw})


def switch_single(tok, ctx):
    return call("POST", "/api/v1/auth/switch-context", {
        "view_mode": "SINGLE", "target_scope": ctx["available_scopes"][0],
        "target_tenant_id": ctx["tenant_id"]}, token=tok)


def cnpj_valido(base12):
    def dv(nums, pesos):
        s = sum(n * p for n, p in zip(nums, pesos)) % 11
        return 0 if s < 2 else 11 - s
    n = [int(c) for c in base12]
    n.append(dv(n, [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]))
    n.append(dv(n, [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]))
    return "".join(map(str, n))


def guard(tid, nome, ca):
    """Decorator: registra BLOCKED se o teste lançar exceção (ex.: serviço fora do ar)."""
    def deco(fn):
        try:
            fn()
        except Exception as e:  # noqa: BLE001
            rec(tid, nome, ca, False, f"erro de execução: {type(e).__name__}: {e}", status="BLOCKED")
        return fn
    return deco


# ------------------------------------------------------------------ disponibilidade
@guard("DT-01", "Health live e ready respondem 200", "CA-15.2")
def _():
    a = call("GET", "/health/live")[0]; b = call("GET", "/health/ready")[0]
    rec("DT-01", "Health live e ready respondem 200", "CA-15.2", a == 200 and b == 200, f"live={a} ready={b}")


JWKS = {}


@guard("DT-02", "JWKS público, RS256, ignora query", "CA-11.1")
def _():
    st, hd, js, _, _ = call("GET", "/.well-known/jwks.json?x=1")
    keys = (js or {}).get("keys") or []
    k = keys[0] if keys else {}
    JWKS.update(k)
    ok = st == 200 and len(keys) >= 1 and k.get("kty") == "RSA" and k.get("alg") == "RS256" and k.get("use") == "sig" and k.get("kid")
    rec("DT-02", "JWKS público, RS256, ignora query", "CA-11.1", ok, f"status={st} chaves={len(keys)} kid={k.get('kid')} alg={k.get('alg')}")


# ------------------------------------------------------------------ login
S = {}


@guard("DT-03", "Login com e-mail normalizado emite sessão e tokens corretos", "CA-01.1, RNF-03")
def _():
    st, hd, js, _, _ = login("  Fornecedor@AgroBrasil.COM.BR ")
    js = js or {}
    S["forn"] = js
    at = js.get("access_token", "")
    h, p, _ = jwt_parts(at) if at.count(".") == 2 else ({}, {}, "")
    chk = {
        "200": st == 200, "Bearer": js.get("token_type") == "Bearer", "expires_in=900": js.get("expires_in") == 900,
        "refresh 43": len(js.get("refresh_token", "")) == 43, "refresh_expires_in=604800": js.get("refresh_expires_in") == 604800,
        "no-store": "no-store" in hd.get("cache-control", ""), "pragma": hd.get("pragma") == "no-cache",
        "alg RS256": h.get("alg") == "RS256", "kid=JWKS": h.get("kid") == JWKS.get("kid"),
        "iss": p.get("iss") == "identity-service", "aud": p.get("aud") == "b2b-platform" or "b2b-platform" in (p.get("aud") or []),
        "exp-iat=900": (p.get("exp", 0) - p.get("iat", 0)) == 900, "view_mode NONE": p.get("view_mode") == "NONE",
        "contextos": bool(js.get("available_contexts")),
    }
    falhas = [k for k, v in chk.items() if not v]
    rec("DT-03", "Login com e-mail normalizado emite sessão e tokens corretos", "CA-01.1, RNF-03", not falhas,
        f"status={st}; verificações falhas={falhas or 'nenhuma'}")


@guard("DT-04", "Credencial errada e e-mail inexistente: mesma resposta 401", "CA-01.3")
def _():
    a = login(U["fornecedor"], "SenhaErrada@2026!")
    b = login("ninguem.existe@agrobrasil.com.br", "SenhaErrada@2026!")
    corpo_igual = {k: v for k, v in (a[2] or {}).items() if k != "correlation_id"} == {k: v for k, v in (b[2] or {}).items() if k != "correlation_id"}
    ok = a[0] == b[0] == 401 and code(a[2]) == code(b[2]) == "ERR-AUTH-001" and corpo_igual
    rec("DT-04", "Credencial errada e e-mail inexistente: mesma resposta 401", "CA-01.3", ok,
        f"senha errada={a[0]} {code(a[2])}; e-mail inexistente={b[0]} {code(b[2])}; corpo igual={corpo_igual}")
    # limpa o contador de falhas do fornecedor
    login(U["fornecedor"])


@guard("DT-05", "Tempo de resposta não revela se o e-mail existe", "CA-01.3, RNF-01")
def _():
    t_exist, t_none = [], []
    for _ in range(4):
        t_exist.append(login(U["admin"], "SenhaErrada@2026!")[3])
        t_none.append(login("fantasma@agrobrasil.com.br", "SenhaErrada@2026!")[3])
    login(U["admin"])  # zera falhas (4 < 5, sem bloqueio)
    me, mn = sorted(t_exist)[1], sorted(t_none)[1]
    ratio = max(me, mn) / max(min(me, mn), 1e-6)
    rec("DT-05", "Tempo de resposta não revela se o e-mail existe", "CA-01.3, RNF-01", ratio < 1.5,
        f"mediana aprox.: existente={me*1000:.0f} ms, inexistente={mn*1000:.0f} ms, razão={ratio:.2f} (limite 1,5)")


@guard("DT-06", "Validação de entrada do login (400/413/415/422)", "CA-01.2, CA-15.3")
def _():
    casos = [
        ("sem password", call("POST", "/api/v1/auth/login", {"email": U["admin"]}), 400, "ERR-VAL-001"),
        ("campo extra", call("POST", "/api/v1/auth/login", {"email": U["admin"], "password": PW, "x": 1}), 400, "ERR-VAL-001"),
        ("JSON inválido", call("POST", "/api/v1/auth/login", raw=b"{email:"), 400, "ERR-VAL-001"),
        ("e-mail inválido", call("POST", "/api/v1/auth/login", {"email": "sem-arroba", "password": PW}), 422, "ERR-VAL-003"),
        ("senha 11 chars", call("POST", "/api/v1/auth/login", {"email": U["admin"], "password": "Abcdef1234!"}), 422, "ERR-VAL-003"),
        ("senha sem especial", call("POST", "/api/v1/auth/login", {"email": U["admin"], "password": "Abcdefgh12345"}), 422, "ERR-VAL-003"),
        ("text/plain", call("POST", "/api/v1/auth/login", raw=json.dumps({"email": U["admin"], "password": PW}).encode(), ctype="text/plain"), 415, "ERR-REQ-004"),
        ("corpo > 64 KiB", call("POST", "/api/v1/auth/login", raw=b'{"email":"' + b"a" * 70000 + b'"}'), 413, "ERR-REQ-003"),
        ("método GET", call("GET", "/api/v1/auth/login"), 405, "ERR-REQ-002"),
        ("rota inexistente", call("GET", "/api/v1/nao-existe"), 404, "ERR-REQ-001"),
    ]
    falhas = [f"{n}: {r[0]} {code(r[2])} (esperado {s} {c})" for n, r, s, c in casos if r[0] != s or code(r[2]) != c]
    rec("DT-06", "Validação de entrada do login (400/413/415/422)", "CA-01.2, CA-15.3", not falhas,
        f"{len(casos) - len(falhas)}/{len(casos)} ok" + (f"; {falhas}" if falhas else ""))


# ------------------------------------------------------------------ token e camada 2
@guard("DT-07", "Rotas protegidas recusam token ausente, forjado ou adulterado", "CA-15.1")
def _():
    at = S["forn"]["access_token"]
    h, p, sig = at.split(".")
    pj = json.loads(b64d(p)); pj["platform_role"] = "PLATFORM_ADMIN"
    adulterado = f"{h}.{b64e(json.dumps(pj).encode())}.{sig}"
    hn = b64e(json.dumps({"alg": "none", "typ": "JWT", "kid": JWKS.get("kid")}).encode())
    alg_none = f"{hn}.{p}."
    hh = b64e(json.dumps({"alg": "HS256", "typ": "JWT", "kid": JWKS.get("kid")}).encode())
    mac = hmac.new(b64d(JWKS.get("n", "")), f"{hh}.{p}".encode(), hashlib.sha256).digest()
    confusao = f"{hh}.{p}.{b64e(mac)}"
    casos = {"sem token": None, "lixo": "abc.def.ghi", "payload adulterado": adulterado, "alg none": alg_none, "HS256 com chave pública": confusao}
    res = {n: call("GET", "/api/v1/auth/me", token=t) for n, t in casos.items()}
    falhas = [f"{n}: {r[0]} {code(r[2])}" for n, r in res.items() if r[0] != 401 or code(r[2]) != "ERR-AUTH-002"]
    S["resp_adulterado"] = res["payload adulterado"]
    rec("DT-07", "Rotas protegidas recusam token ausente, forjado ou adulterado", "CA-15.1", not falhas,
        f"{len(casos) - len(falhas)}/{len(casos)} recusados com 401 ERR-AUTH-002" + (f"; falhas={falhas}" if falhas else ""))


@guard("DT-08", "Respostas de erro seguem RFC 9457 sem vazar detalhes internos", "40-contratos §1, RNF segurança")
def _():
    st, hd, js, _, raw = S["resp_adulterado"]
    campos = set((js or {}).keys())
    txt = raw.decode(errors="replace")
    vaza = any(m in txt for m in ("Exception", "   at ", "Microsoft.IdentityModel", "IDX1", "StackTrace"))
    ok = "application/problem+json" in hd.get("content-type", "") and campos <= PROBLEM_FIELDS and not vaza
    rec("DT-08", "Respostas de erro seguem RFC 9457 sem vazar detalhes internos", "40-contratos §1, RNF segurança", ok,
        f"content-type={hd.get('content-type')}; campos extras={sorted(campos - PROBLEM_FIELDS)}; vaza exceção={vaza}; detail[:160]={str((js or {}).get('detail'))[:160]!r}")


@guard("DT-09", "GET /auth/me devolve as claims do token (NONE)", "CA-QW02.2, CA-QW02.4")
def _():
    tok = S["forn"]["access_token"]
    claims = jwt_parts(tok)[1]
    st, hd, js, _, _ = call("GET", "/api/v1/auth/me", token=tok)
    js = js or {}
    iguais = all(js.get(k) == claims.get(k) for k in ("sub", "jti", "iat", "exp", "view_mode"))
    vazio = js.get("tenant_id") is None and js.get("allowed_tenants") == [] and js.get("active_scope") is None
    sem = call("GET", "/api/v1/auth/me")
    ok = st == 200 and iguais and vazio and "no-store" in hd.get("cache-control", "") and (sem[0], code(sem[2])) == (401, "ERR-AUTH-002")
    rec("DT-09", "GET /auth/me devolve as claims do token (NONE)", "CA-QW02.2, CA-QW02.4", ok,
        f"status={st}; claims iguais ao token={iguais}; contexto vazio={vazio}; sem token={sem[0]} {code(sem[2])}")


# ------------------------------------------------------------------ contexto
@guard("DT-10", "Troca de contexto SINGLE válida e recusa de tenant sem vínculo", "CA-02.1, CA-02.4")
def _():
    st, _, js, _, _ = login(U["fornecedor"]); S["forn"] = js
    ctx = js["available_contexts"][0]
    a = switch_single(js["access_token"], ctx)
    claims = jwt_parts(a[2]["access_token"])[1] if a[0] == 200 else {}
    S["forn_single"] = (a[2] or {}).get("access_token")
    st2, _, js2, _, _ = login(U["fornecedor"])
    b = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "SUPPLIER", "target_tenant_id": TENANT_FORA}, token=js2["access_token"])
    ok = a[0] == 200 and claims.get("tenant_id") == ctx["tenant_id"] and claims.get("view_mode") == "SINGLE" and b[0] == 403 and code(b[2]) == "ERR-CTX-001"
    rec("DT-10", "Troca de contexto SINGLE válida e recusa de tenant sem vínculo", "CA-02.1, CA-02.4", ok,
        f"válida={a[0]} tenant={claims.get('tenant_id')}; sem vínculo={b[0]} {code(b[2])} (esperado 403 ERR-CTX-001)")


# ------------------------------------------------------------------ autorização
@guard("DT-11", "Utilizador comum não cria tenant, não altera status nem faz impersonation", "CA-07.6, CA-10.3, CA-06.2")
def _():
    tok = S.get("forn_single") or login(U["fornecedor"])[2]["access_token"]
    body = {"group_id": GROUP_ID, "cnpj": cnpj_valido("123456780001"), "legal_name": "QA Teste Ltda", "branch_type": "BRANCH",
            "geo_lat": -16.68, "geo_lng": -49.25, "scopes": ["BUYER"]}
    a = call("POST", "/api/v1/tenants", body, token=tok)
    b = call("PATCH", f"/api/v1/users/{ID_COMPRADOR}/status", {"status": "SUSPENDED", "reason": "teste QA"}, token=tok)
    c = call("POST", "/api/v1/auth/impersonate", {"target_user_id": ID_COMPRADOR, "target_tenant_id": "01900000-0000-7000-8000-000000000010",
                                                   "target_scope": "BUYER", "ticket_id": "QA-1"}, token=tok)
    ok = (a[0], code(a[2])) == (403, "ERR-CTX-007") and (b[0], code(b[2])) == (403, "ERR-CTX-007") and (c[0], code(c[2])) == (403, "ERR-AUTH-010")
    rec("DT-11", "Utilizador comum não cria tenant, não altera status nem faz impersonation", "CA-07.6, CA-10.3, CA-06.2", ok,
        f"criar tenant={a[0]} {code(a[2])}; status utilizador={b[0]} {code(b[2])}; impersonate={c[0]} {code(c[2])}")


def admin_token():
    st, _, js, _, _ = login(U["platform-admin"])
    return js["access_token"]


def set_status(uid, status):
    return call("PATCH", f"/api/v1/users/{uid}/status", {"status": status, "reason": "teste de QA"}, token=admin_token())


@guard("DT-12", "Suspensão global bloqueia login com senha correta; reativação libera", "CA-10.1, CA-01.6, CA-13.1")
def _():
    a = set_status(ID_COMPRADOR, "SUSPENDED")
    b = login(U["comprador"])
    c = set_status(ID_COMPRADOR, "ACTIVE")
    time.sleep(1.2)
    d = login(U["comprador"])
    ok = a[0] == 200 and (b[0], code(b[2])) == (403, "ERR-AUTH-004") and c[0] == 200 and d[0] == 200
    rec("DT-12", "Suspensão global bloqueia login com senha correta; reativação libera", "CA-10.1, CA-01.6, CA-13.1", ok,
        f"suspender={a[0]} {code(a[2])}; login suspenso={b[0]} {code(b[2])}; reativar={c[0]}; login após={d[0]}")


@guard("DT-13", "Bloqueio após 5 senhas erradas e desbloqueio administrativo", "CA-01.4, CA-13.1")
def _():
    tent = [login(U["transportador"], "SenhaErrada@2026!")[0] for _ in range(5)]
    depois = login(U["transportador"])  # senha correta, conta LOCKED
    c = set_status(ID_TRANSPORTADOR, "ACTIVE")
    time.sleep(1.2)
    d = login(U["transportador"])
    ok = tent == [401] * 5 and (depois[0], code(depois[2])) == (401, "ERR-AUTH-001") and c[0] == 200 and d[0] == 200
    rec("DT-13", "Bloqueio após 5 senhas erradas e desbloqueio administrativo", "CA-01.4, CA-13.1", ok,
        f"5 tentativas={tent}; senha correta com conta bloqueada={depois[0]} {code(depois[2])}; reativar={c[0]}; login após={d[0]}")


# ------------------------------------------------------------------ sessão
@guard("DT-14", "Logout revoga o token de acesso; corpo com propriedades é recusado", "CA-05.1, CA-05.3, CA-05.5")
def _():
    tok = login(U["admin"])[2]["access_token"]
    x = call("POST", "/api/v1/auth/logout", {"a": 1}, token=tok)
    a = call("POST", "/api/v1/auth/logout", token=tok)
    b = call("GET", "/api/v1/auth/me", token=tok)
    ok = (x[0], code(x[2])) == (400, "ERR-VAL-001") and a[0] == 204 and (b[0], code(b[2])) == (401, "ERR-AUTH-002")
    rec("DT-14", "Logout revoga o token de acesso; corpo com propriedades é recusado", "CA-05.1, CA-05.3, CA-05.5", ok,
        f"logout com corpo={x[0]} {code(x[2])}; logout={a[0]}; token após logout={b[0]} {code(b[2])}")


@guard("DT-15", "Refresh roda o token; reuso revoga a família", "CA-04.1, CA-04.3")
def _():
    js = login(U["fornecedor"])[2]
    rt1 = js["refresh_token"]
    a = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt1})
    rt2 = (a[2] or {}).get("refresh_token")
    b = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt1})
    c = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt2 or "x" * 43})
    ok = a[0] == 200 and rt2 and rt2 != rt1 and b[0] == 401 and c[0] == 401
    rec("DT-15", "Refresh roda o token; reuso revoga a família", "CA-04.1, CA-04.3", ok,
        f"1ª rotação={a[0]}; reuso do antigo={b[0]} {code(b[2])}; novo após reuso={c[0]} {code(c[2])}")


# ------------------------------------------------------------------ máquina a máquina
@guard("DT-16", "Client credentials: emite token de serviço e recusa segredo errado", "CA-NEW06.1, CA-NEW06.3, CA-NEW06.4")
def _():
    form = lambda s, g="client_credentials": f"grant_type={g}&client_id=order-service&client_secret={urllib.parse.quote(s)}".encode()
    a = call("POST", "/api/v1/auth/token", raw=form(PW), ctype="application/x-www-form-urlencoded")
    b = call("POST", "/api/v1/auth/token", raw=form("errado-errado-errado"), ctype="application/x-www-form-urlencoded")
    c = call("POST", "/api/v1/auth/token", raw=form(PW, "password"), ctype="application/x-www-form-urlencoded")
    cl = jwt_parts(a[2]["access_token"])[1] if a[0] == 200 else {}
    S["svc"] = (a[2] or {}).get("access_token")
    ok = a[0] == 200 and cl.get("token_use") == "service" and "fid" not in cl and (b[0], code(b[2])) == (401, "ERR-AUTH-001") and (c[0], code(c[2])) == (400, "ERR-VAL-001")
    rec("DT-16", "Client credentials: emite token de serviço e recusa segredo errado", "CA-NEW06.1, CA-NEW06.3, CA-NEW06.4", ok,
        f"válido={a[0]} token_use={cl.get('token_use')}; segredo errado={b[0]} {code(b[2])}; grant password={c[0]} {code(c[2])}. "
        f"Obs.: o client_secret de demonstração é a mesma senha das personas")


@guard("DT-17", "Token de serviço não é aceito pelo próprio Identity", "CA-NEW06.6")
def _():
    a = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": "01900000-0000-7000-8000-000000000010"}, token=S.get("svc"))
    rec("DT-17", "Token de serviço não é aceito pelo próprio Identity", "CA-NEW06.6", (a[0], code(a[2])) == (401, "ERR-AUTH-002"), f"{a[0]} {code(a[2])}")


@guard("DT-18", "Introspect: token válido ativo, token inválido inativo", "CA-NEW06.7")
def _():
    tok = login(U["admin"])[2]["access_token"]
    a = call("POST", "/api/v1/auth/introspect", {"token": tok})
    b = call("POST", "/api/v1/auth/introspect", {"token": "abc.def.ghi"})
    ok = a[0] == 200 and (a[2] or {}).get("active") is True and b[0] == 200 and (b[2] or {}).get("active") is False
    rec("DT-18", "Introspect: token válido ativo, token inválido inativo", "CA-NEW06.7", ok,
        f"válido={a[0]} active={(a[2] or {}).get('active')}; inválido={b[0]} active={(b[2] or {}).get('active')}")


with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"base_url": BASE, "executado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "resultados": R}, f, ensure_ascii=False, indent=1)
tot = {s: sum(1 for r in R if r["status"] == s) for s in ("PASS", "FAIL", "BLOCKED")}
print(f"\nResumo: {tot} -> {OUT}")
