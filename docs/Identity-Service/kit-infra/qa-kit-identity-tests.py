#!/usr/bin/env python3
"""
Testes da Autenticação (Identity-Service) integrada ao kit de Infraestrutura, SOMENTE em ambiente local.

Montagem testada: kit portal-b2b-kit-infra (Postgres primário/réplica, Redpanda 3 nós com TLS+SASL, Redis,
gateway Nginx, health-aggregator e boilerplates) com duas réplicas do Identity-Service no lugar de
app1-usuarios e app2-usuarios. Todo o tráfego passa pelo gateway (https://localhost:8443).

Uso: python -I qa-kit-identity-tests.py <pasta-do-kit> <Identity>/pages/js/personas.js <saida.json>
A senha das personas é lida do personas.js e as do kit, do .env local; nenhuma é impressa ou gravada.
O filtro QA_ONLY=KT-01,KT-05 roda só os testes listados.
"""
import base64, http.client, json, os, re, ssl, subprocess, sys, time, uuid, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
KIT, PERSONAS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
GW = "https://127.0.0.1:8443"  # no Windows, "localhost" tenta ::1 antes e espera ~21 s por conexão
ENV = {}
for l in open(os.path.join(KIT, ".env"), encoding="utf-8-sig").read().splitlines():
    if "=" in l and not l.lstrip().startswith("#"):
        k, v = l.split("=", 1); ENV[k.strip()] = v.strip()
PW = re.search(r"password:\s*'([^']+)'", open(PERSONAS, encoding="utf-8").read()).group(1)
ADM = ENV["POSTGRES_MASTER_USER"]
MATRIZ, FILIAL = "01900000-0000-7000-8000-000000000010", "01900000-0000-7000-8000-000000000020"
ID_TRANSP = "01900000-0000-7000-8000-000000000104"
ROLE_BUYER = "01900000-0000-7000-8000-000000000001"
ONLY = {x.strip() for x in os.environ.get("QA_ONLY", "").split(",") if x.strip()}
CTX = ssl.create_default_context(); CTX.check_hostname = False; CTX.verify_mode = ssl.CERT_NONE  # cert autoassinado do kit
R = []


def rec(tid, nome, ok, evid, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R.append({"id": tid, "nome": nome, "status": st, "evidencia": evid})
    print(f"[{st:6}] {tid} {nome}\n         {evid}", flush=True)


def guard(tid, nome):
    def deco(fn):
        if ONLY and tid not in ONLY:
            return fn
        try:
            fn(tid, nome)
        except Exception as e:  # erro do próprio teste: BLOCKED, nunca vira defeito do grupo
            rec(tid, nome, False, f"erro do script: {type(e).__name__}: {e}", status="BLOCKED")
        return fn
    return deco


def call(method, path, body=None, token=None, headers=None, raw=None, timeout=20):
    h = dict(headers or {})
    data = raw
    if body is not None:
        data = json.dumps(body).encode(); h["Content-Type"] = "application/json; charset=utf-8"
    if token:
        h["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(GW + path, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
            txt = r.read()
            return r.status, _js(txt), r.headers
    except urllib.error.HTTPError as e:
        return e.code, _js(e.read()), e.headers


def _js(b):
    try:
        return json.loads(b or b"null")
    except Exception:
        return {"_texto": (b or b"")[:200].decode("utf-8", "replace")}


def code(js):
    return (js or {}).get("code") or (js or {}).get("title") or ""


def claims(t):
    p = t.split(".")
    return json.loads(base64.urlsafe_b64decode(p[0] + "==")), json.loads(base64.urlsafe_b64decode(p[1] + "=="))


def sh(args, timeout=60):
    try:
        r = subprocess.run(args, capture_output=True, timeout=timeout)
        return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")
    except subprocess.TimeoutExpired as e:
        return -1, (e.stdout or b"").decode("utf-8", "replace"), "timeout"


def psql(sql):
    return sh(["docker", "exec", "portal-b2b-pg-primary", "psql", "-U", ADM, "-d", "portal_b2b", "-Atc", sql])[1].strip()


def rpk(*a, timeout=30):
    sec = ["-X", "tls.enabled=true", "-X", "tls.ca=/etc/redpanda/certs/ca.crt", "-X", f"user={ENV.get('REDPANDA_SUPERUSER', 'admin')}",
           "-X", f"pass={ENV['REDPANDA_SUPERUSER_PASSWORD']}", "-X", "sasl.mechanism=SCRAM-SHA-256", "-X", "brokers=rp-0:9092"]
    return sh(["docker", "exec", "portal-b2b-rp-0", "rpk", *a, *sec], timeout=timeout)


def login(email):
    st, js, h = call("POST", "/api/v1/auth/login", {"email": email, "password": PW})
    assert st == 200, f"login {email} devolveu {st} {code(js)}"
    return js


def single(email, scope, tenant=MATRIZ):
    t = login(email)["access_token"]
    st, js, _ = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": scope, "target_tenant_id": tenant}, token=t)
    assert st == 200, f"switch-context {st} {code(js)}"
    return js


def replicas():
    m = {}
    for c in ("app1-usuarios", "app2-usuarios"):
        ip = sh(["docker", "inspect", c, "--format", "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}"])[1].strip()
        if ip:
            m[ip] = c
    return m


def served(h):
    v = (h.get("X-Served-By") or "").split(",")[-1].strip()
    return REP.get(v.split(":")[0], v or "?")


def esperar(cond, limite=60, passo=2):
    fim = time.time() + limite
    while time.time() < fim:
        v = cond()
        if v:
            return v
        time.sleep(passo)
    return None


REP = replicas()
print("Réplicas do Identity no kit:", REP, flush=True)


@guard("KT-01", "JWKS publicado pelo gateway com a chave do Identity")
def _(tid, nome):
    st, js, h = call("GET", "/.well-known/jwks.json")
    kids = [k.get("kid") for k in (js or {}).get("keys", [])]
    ok = st == 200 and "qa-kit-2026-12" in kids and all(k.get("kty") == "RSA" and "d" not in k for k in js["keys"]) \
        and (h.get("X-Service-Name") or "").startswith("usuarios-service")
    rec(tid, nome, ok, f"status={st}; kids={kids}; sem parte privada={all('d' not in k for k in (js or {}).get('keys', []))}; X-Service-Name={h.get('X-Service-Name')}; Cache-Control={h.get('Cache-Control')}")


@guard("KT-02", "HTTP 8080 redireciona para HTTPS antes de chegar ao Identity")
def _(tid, nome):
    c = http.client.HTTPConnection("127.0.0.1", 8080, timeout=10)
    c.request("POST", "/api/v1/auth/login", body=json.dumps({"email": "x@y.z", "password": "x"}), headers={"Content-Type": "application/json"})
    r = c.getresponse(); loc = r.getheader("Location")
    rec(tid, nome, r.status in (301, 308) and (loc or "").startswith("https://"),
        f"status={r.status}; Location={loc} (com POST, 301 faz o cliente repetir como GET; 308 preservaria o método)")


@guard("KT-03", "Login pelo gateway emite token RS256 com iss/aud do ecossistema")
def _(tid, nome):
    js = login("fornecedor@agrobrasil.com.br")
    hd, c = claims(js["access_token"])
    ok = hd.get("alg") == "RS256" and hd.get("kid") == "qa-kit-2026-12" and c.get("iss") == ENV.get("JWT_ISSUER", "identity-service") \
        and c.get("aud") in (ENV.get("JWT_AUDIENCE", "b2b-platform"), [ENV.get("JWT_AUDIENCE", "b2b-platform")]) and js.get("expires_in") == 900
    rec(tid, nome, ok, f"alg={hd.get('alg')} kid={hd.get('kid')} iss={c.get('iss')} aud={c.get('aud')} expires_in={js.get('expires_in')}; "
        f"kit espera JWT_ISSUER={ENV.get('JWT_ISSUER')} JWT_AUDIENCE={ENV.get('JWT_AUDIENCE')}")


@guard("KT-04", "Balanceamento ativo-ativo: o gateway distribui entre as duas réplicas")
def _(tid, nome):
    t = login("fornecedor@agrobrasil.com.br")["access_token"]
    res = [call("GET", "/api/v1/auth/me", token=t) for _ in range(20)]
    sts = [r[0] for r in res]; quem = [served(r[2]) for r in res]
    rec(tid, nome, all(s == 200 for s in sts) and len(set(quem)) == 2,
        f"20× /auth/me: status={sorted(set(sts))}; réplicas={ {q: quem.count(q) for q in set(quem)} }")


@guard("KT-05", "Logout numa réplica revoga o token na outra (denylist no Redis do kit)")
def _(tid, nome):
    t = login("comprador@agrobrasil.com.br")["access_token"]
    lo = call("POST", "/api/v1/auth/logout", token=t)
    res = [call("GET", "/api/v1/auth/me", token=t) for _ in range(10)]
    quem = [served(r[2]) for r in res]
    rec(tid, nome, lo[0] in (200, 204) and all(r[0] == 401 for r in res) and len(set(quem)) == 2,
        f"logout={lo[0]} em {served(lo[2])}; depois 10× /me: status={sorted({r[0] for r in res})} {sorted({code(r[1]) for r in res})}; réplicas={ {q: quem.count(q) for q in set(quem)} }")


@guard("KT-06", "Refresh: rotação e detecção de reuso valem entre réplicas")
def _(tid, nome):
    js = login("transportador@agrobrasil.com.br")
    rt1 = js["refresh_token"]
    a = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt1})
    rt2 = (a[1] or {}).get("refresh_token", "x" * 43)
    b = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt1})
    c = call("POST", "/api/v1/auth/refresh", {"refresh_token": rt2})
    rec(tid, nome, a[0] == 200 and b[0] == 401 and c[0] == 401,
        f"1º refresh={a[0]} ({served(a[2])}); reuso do antigo={b[0]} {code(b[1])} ({served(b[2])}); novo depois do reuso={c[0]} {code(c[1])} ({served(c[2])})")


@guard("KT-07", "Troca de contexto SINGLE pelo gateway")
def _(tid, nome):
    js = single("fornecedor@agrobrasil.com.br", "SUPPLIER")
    _, c = claims(js["access_token"])
    rec(tid, nome, c.get("view_mode") == "SINGLE" and c.get("tenant_id") == MATRIZ and c.get("active_scope") == "SUPPLIER",
        f"view_mode={c.get('view_mode')} tenant_id={c.get('tenant_id')} active_scope={c.get('active_scope')}")


@guard("KT-08", "X-Correlation-Id: o mesmo identificador no gateway e no Identity")
def _(tid, nome):
    u = str(uuid.uuid4())
    a = call("GET", "/api/v1/auth/me", headers={"X-Correlation-Id": u})
    b = call("GET", "/api/v1/auth/me")
    c = call("GET", "/api/v1/auth/me", headers={"X-Correlation-Id": "pedido-123"})
    def ids(r):
        return (r[2].get_all("X-Correlation-Id") or []), (r[1] or {}).get("correlation_id")
    ha, ba = ids(a); hb, bb = ids(b); hc, bc = ids(c)
    ok_uuid = ba == u
    ok_sem = bool(hb) and bb is not None and all(x.strip() == bb for v in hb for x in v.split(","))
    rec(tid, nome, ok_uuid and ok_sem,
        f"UUID enviado: corpo={ba == u}, cabeçalhos={ha}; SEM cabeçalho: gateway devolve {hb}, Identity registra correlation_id={bb}; "
        f"valor não-UUID 'pedido-123': cabeçalhos={hc}, corpo={bc}")


@guard("KT-09", "Rate limiting do gateway protege o login (429)")
def _(tid, nome):
    def um(_):
        return call("POST", "/api/v1/auth/login", {"email": f"nao.existe.{uuid.uuid4().hex[:6]}@exemplo.com", "password": "Errada@12345"}, timeout=60)[0]
    with ThreadPoolExecutor(60) as ex:
        sts = list(ex.map(um, range(300)))
    cont = {s: sts.count(s) for s in set(sts)}
    rec(tid, nome, cont.get(429, 0) > 0 and all(s in (401, 429) for s in sts), f"300 logins em paralelo: {cont}")
    time.sleep(3)


@guard("KT-10", "Limite de payload do gateway (1 MB → 413) antes do Identity")
def _(tid, nome):
    big = b'{"email":"a@b.c","password":"' + b"x" * (1024 * 1024 + 10) + b'"}'
    st, js, h = call("POST", "/api/v1/auth/login", raw=big, headers={"Content-Type": "application/json"})
    rec(tid, nome, st == 413, f"status={st}")


@guard("KT-11", "Cadastro de usuário publica usuario_cadastrado (tópico não provisionado no kit)")
def _(tid, nome):
    adm = single("admin@agrobrasil.com.br", "TENANT_ADMIN")["access_token"]
    email = f"qa.kit.{uuid.uuid4().hex[:8]}@agrobrasil.com.br"
    st, js, h = call("POST", f"/api/v1/tenants/{MATRIZ}/users", {"email": email, "name": "Usuario QA Kit", "credential_mode": "TEMPORARY_PASSWORD",
                     "role_ids": [ROLE_BUYER], "is_owner": False, "can_view_group": False}, token=adm)
    uid = (js or {}).get("user_id", "")
    existe = lambda: "usuario_cadastrado" in rpk("topic", "list")[1]
    def estado():
        v = psql(f"select status||'/'||retry_count from usuarios.outbox_message where topic='usuario_cadastrado' and payload::text like '%{uid}%' order by created_at desc limit 1")
        return v if v and not v.startswith("PENDING/0") else None
    est = esperar(estado, limite=150, passo=5) or psql(f"select status||'/'||retry_count from usuarios.outbox_message where topic='usuario_cadastrado' and payload::text like '%{uid}%' limit 1")
    t = existe()
    rec(tid, nome, st == 201 and est.startswith("PUBLISHED") and t,
        f"cadastro={st} {code(js)}; outbox usuario_cadastrado={est or '-'}; tópico existe no Redpanda={t}; "
        f"auto_create_topics_enabled={rpk('cluster', 'config', 'get', 'auto_create_topics_enabled')[1].strip() or '?'}")


@guard("KT-12", "Suspensão de tenant publica tenant_bloqueado no Redpanda (TLS+SASL)")
def _(tid, nome):
    adm = login("platform-admin@agrobrasil.com.br")["access_token"]
    a = call("PATCH", f"/api/v1/tenants/{FILIAL}/status", {"status": "SUSPENDED", "reason": "teste de QA no kit"}, token=adm)
    b = call("PATCH", f"/api/v1/tenants/{FILIAL}/status", {"status": "ACTIVE", "reason": "teste de QA no kit"}, token=adm)
    def pub():
        v = psql("select string_agg(status,',') from usuarios.outbox_message where topic='tenant_bloqueado'")
        return v if v and "PENDING" not in v else None
    est = esperar(pub, limite=90, passo=3)
    rc, out, err = rpk("topic", "consume", "tenant_bloqueado", "-o", "start", "-n", "1", "-f", "%v\n", timeout=30)
    msg = _js(out.strip().splitlines()[0].encode()) if out.strip() else {}
    tem = FILIAL in json.dumps(msg)
    rec(tid, nome, a[0] == 200 and est and "PUBLISHED" in est and tem,
        f"suspender={a[0]} reativar={b[0]}; outbox={est}; consumido do Redpanda com SASL_SSL: tenant={FILIAL[-3:] if tem else 'não encontrado'} chaves={sorted(msg)[:8]}")


@guard("KT-13", "Boilerplate do kit (fornecimentos-service) diante do token do Identity")
def _(tid, nome):
    comp = single("comprador@agrobrasil.com.br", "BUYER")["access_token"]
    forn = single("fornecedor@agrobrasil.com.br", "SUPPLIER")["access_token"]
    corpo = {"fornecedor_id": MATRIZ, "produto_id": str(uuid.uuid4()), "preco": 10.5, "quantidade_disponivel": 5, "origem": "Brasília/DF"}
    f = call("POST", "/api/v1/fornecimentos", corpo, token=forn)
    c = call("POST", "/api/v1/fornecimentos", corpo, token=comp)
    s = call("POST", "/api/v1/fornecimentos", corpo)
    rec(tid, nome, f[0] == 201 and c[0] == 403 and s[0] == 401,
        f"token Identity de fornecedor={f[0]} {code(f[1])}; de comprador={c[0]} {code(c[1])}; sem token={s[0]} "
        f"(services/common/auth.py valida HS256 com JWT_SECRET_KEY e lê 'perfil', não o RS256/JWKS do Identity)")


@guard("KT-14", "Healthcheck e prontidão do kit para as réplicas do Identity")
def _(tid, nome):
    h = {c: sh(["docker", "inspect", c, "--format", "{{.State.Health.Status}}"])[1].strip() for c in ("app1-usuarios", "app2-usuarios")}
    log = sh(["docker", "inspect", "app1-usuarios", "--format", "{{(index .State.Health.Log 0).Output}}"])[1].strip()[:80]
    st, js, _ = call("GET", "/health/ready")
    u = json.dumps((js or {})).lower()
    trecho = re.findall(r'"usuarios[^}]{0,160}', u)[:1]
    rec(tid, nome, all(v == "healthy" for v in h.values()),
        f"docker health={h} (saída: {log!r}); /health/ready={st} {trecho}")


@guard("KT-15", "Failover: queda de uma réplica não interrompe o login")
def _(tid, nome):
    sh(["docker", "stop", "app1-usuarios"])
    t0 = time.time(); sts = []
    for _ in range(20):
        sts.append(call("POST", "/api/v1/auth/login", {"email": "fornecedor@agrobrasil.com.br", "password": PW}, timeout=30)[0])
    dur = time.time() - t0
    sh(["docker", "start", "app1-usuarios"])
    esperar(lambda: call("GET", "/api/v1/auth/me")[0] == 401 and len({served(call("GET", "/.well-known/jwks.json")[2]) for _ in range(6)}) == 2, limite=60)
    cont = {s: sts.count(s) for s in set(sts)}
    rec(tid, nome, cont.get(200, 0) == 20, f"20 logins com app1 parada: {cont} em {dur:.1f}s; app1 religada")


@guard("KT-16", "Redis do kit fora: o Identity recusa (fail-closed) e volta sozinho")
def _(tid, nome):
    t = login("fornecedor@agrobrasil.com.br")["access_token"]
    sh(["docker", "stop", "portal_b2b_redis"])
    t0 = time.time(); a = call("GET", "/api/v1/auth/me", token=t, timeout=30); dur = time.time() - t0
    sh(["docker", "start", "portal_b2b_redis"])
    b = esperar(lambda: (lambda r: r if r[0] == 200 else None)(call("GET", "/api/v1/auth/me", token=t)), limite=60)
    rec(tid, nome, a[0] == 503 and b is not None, f"com Redis parado: {a[0]} {code(a[1])} em {dur:.1f}s; depois de religar: {b[0] if b else 'não voltou em 60 s'}")


@guard("KT-17", "Bloqueio após 5 senhas erradas com 2 réplicas e rajadas paralelas (D-02)")
def _(tid, nome):
    psql(f"update usuarios.user_account set failed_login_attempts=0, status='ACTIVE' where id='{ID_TRANSP}'")
    def errada(_):
        return call("POST", "/api/v1/auth/login", {"email": "transportador@agrobrasil.com.br", "password": "SenhaErrada@2026"}, timeout=60)
    sts, quem = [], []
    for _ in range(3):
        with ThreadPoolExecutor(10) as ex:
            res = list(ex.map(errada, range(10)))
        sts += [r[0] for r in res]; quem += [served(r[2]) for r in res]
        time.sleep(1)
    cont = psql(f"select failed_login_attempts||'/'||status from usuarios.user_account where id='{ID_TRANSP}'")
    ok_login = call("POST", "/api/v1/auth/login", {"email": "transportador@agrobrasil.com.br", "password": PW})[0]
    psql(f"update usuarios.user_account set failed_login_attempts=0, status='ACTIVE' where id='{ID_TRANSP}'")
    rec(tid, nome, cont.endswith("LOCKED") and ok_login != 200,
        f"30 senhas erradas (3 rajadas de 10): respostas={ {s: sts.count(s) for s in set(sts)} }, réplicas={ {q: quem.count(q) for q in set(quem)} }; "
        f"contador/estado no banco={cont}; login com a senha certa depois={ok_login}")


json.dump({"gateway": GW, "replicas": REP, "resultados": R}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Resumo:", {s: sum(r["status"] == s for r in R) for s in ("PASS", "FAIL", "BLOCKED")})
