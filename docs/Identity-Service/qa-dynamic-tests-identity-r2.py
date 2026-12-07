#!/usr/bin/env python3
"""
2ª rodada de testes DINÂMICOS do Identity-Service — Grupo de Teste e Qualidade.

Cobre o que a 1ª rodada deixou só com a suíte do grupo: administração de tenants e membros,
suspensão de tenant, MACRO_GROUP, impersonation, eventos no Kafka, isolamento RLS no
PostgreSQL, concorrência e indisponibilidade de Redis, PostgreSQL e Kafka.

Requer o ambiente local de `subir-ambiente-identity.sh` (contêineres identity-postgres,
identity-redis, identity-kafka e identity-service-blue) e o Docker CLI.
Uso:  QA_DEMO_PASSWORD=<senha das personas> python -I qa-dynamic-tests-identity-r2.py [BASE_URL] [saida.json]
      ou: python -I qa-dynamic-tests-identity-r2.py BASE saida.json <caminho>/pages/js/personas.js

ATENÇÃO: para e reinicia contêineres e altera dados. Só em ambiente local.
"""
import base64, json, os, re, subprocess, sys, threading, time, urllib.error, urllib.request, uuid

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8081").rstrip("/")
OUT = sys.argv[2] if len(sys.argv) > 2 else "dynamic-results-identity-r2.json"
PW = os.environ.get("QA_DEMO_PASSWORD") or (re.search(r"password:\s*'([^']+)'", open(sys.argv[3], encoding="utf-8").read()).group(1) if len(sys.argv) > 3 else None)
if not PW:
    sys.exit("Informe a senha de demonstração em QA_DEMO_PASSWORD ou o caminho do personas.js")
EMAIL = {k: f"{k}@agrobrasil.com.br" for k in ("admin", "fornecedor", "comprador", "transportador", "platform-admin")}
GROUP = "01900000-0000-7000-8000-000000000001"
MATRIZ, FILIAL = "01900000-0000-7000-8000-000000000010", "01900000-0000-7000-8000-000000000020"
U_COMPRADOR, U_TRANSP = "01900000-0000-7000-8000-000000000103", "01900000-0000-7000-8000-000000000104"
ROLE_BUYER = "01900000-0000-7000-8000-000000000001"
ENV = {**os.environ, "MSYS_NO_PATHCONV": "1"}
R, S = [], {}


def rec(tid, nome, crit, ok, evid, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R.append({"id": tid, "nome": nome, "criterio": crit, "status": st, "evidencia": evid})
    print(f"[{st:7}] {tid} {nome} :: {evid}", flush=True)


def call(method, path, body=None, token=None, timeout=20):
    h = {"Content-Type": "application/json; charset=utf-8"} if body is not None else {}
    if token:
        h["Authorization"] = f"Bearer {token}"
    rq = urllib.request.Request(BASE + path, data=json.dumps(body).encode() if body is not None else None, method=method, headers=h)
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(rq, timeout=timeout) as r:
            st, b, hd = r.status, r.read(), dict(r.headers)
    except urllib.error.HTTPError as e:
        st, b, hd = e.code, e.read(), dict(e.headers)
    except Exception as e:  # noqa: BLE001
        return 0, {"erro": f"{type(e).__name__}: {e}"}, time.perf_counter() - t0, {}
    try:
        js = json.loads(b) if b else None
    except ValueError:
        js = None
    return st, js, time.perf_counter() - t0, hd


code = lambda js: (js or {}).get("code") if isinstance(js, dict) else None
claims = lambda tok: json.loads(base64.urlsafe_b64decode(tok.split(".")[1] + "=="))


def sh(*cmd, timeout=60):
    p = subprocess.run(list(cmd), capture_output=True, text=True, timeout=timeout, env=ENV)
    return p.returncode, (p.stdout + p.stderr).strip()


def psql(sql):
    return sh("docker", "exec", "identity-postgres", "psql", "-U", "identity", "-d", "identity", "-v", "ON_ERROR_STOP=1", "-tAc", sql)


def kafka_msgs(topic, timeout_ms=6000):
    rc, out = sh("docker", "exec", "identity-kafka", "/opt/kafka/bin/kafka-console-consumer.sh", "--bootstrap-server", "localhost:9092",
                 "--topic", topic, "--from-beginning", "--timeout-ms", str(timeout_ms), timeout=60)
    msgs = []
    for line in out.splitlines():
        try:
            msgs.append(json.loads(line))
        except ValueError:
            pass
    return msgs


def esperar(cond, teto, passo=0.5):
    fim = time.time() + teto
    while time.time() < fim:
        v = cond()
        if v:
            return v
        time.sleep(passo)
    return cond()


def login(who, pw=None):
    return call("POST", "/api/v1/auth/login", {"email": EMAIL[who], "password": pw or PW})


def tok(who):
    st, js, _, _ = login(who)
    if st != 200:
        raise RuntimeError(f"login {who} = {st} {code(js)}")
    return js


def cnpj(base12):
    def dv(n, p):
        s = sum(a * b for a, b in zip(n, p)) % 11
        return 0 if s < 2 else 11 - s
    n = [int(c) for c in base12]
    n.append(dv(n, [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2])); n.append(dv(n, [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]))
    return "".join(map(str, n))


sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ONLY = set(filter(None, os.environ.get("QA_ONLY", "").split(",")))  # ex.: QA_ONLY=DT-25,DT-26


def guard(tid, nome, crit):
    def deco(fn):
        if ONLY and tid not in ONLY:
            return fn
        try:
            fn()
        except Exception as e:  # noqa: BLE001
            rec(tid, nome, crit, False, f"erro de execução: {type(e).__name__}: {e}", status="BLOCKED")
        return fn
    return deco


def evento(topic, campo, valor, teto=15):
    return esperar(lambda: next((m for m in kafka_msgs(topic) if json.dumps(m).find(valor) >= 0 and (campo is None or m.get(campo) == valor)), None), teto, 1)


# ---------------------------------------------------------------- administração
@guard("DT-19", "PLATFORM_ADMIN cria tenant e o evento empresa_cadastrada é publicado", "CA-07.2, CA-14.1")
def _():
    adm = tok("platform-admin")["access_token"]
    novo = cnpj(str(int(time.time()))[-8:].rjust(8, "1") + "0001")
    body = {"group_id": GROUP, "cnpj": novo, "legal_name": "QA Rodada 2 Ltda", "branch_type": "BRANCH",
            "geo_lat": -16.6869, "geo_lng": -49.2648, "scopes": ["BUYER"]}
    st, js, _, hd = call("POST", "/api/v1/tenants", body, token=adm)
    tid = (js or {}).get("id")
    S["tenant"] = tid
    dup = call("POST", "/api/v1/tenants", body, token=adm)
    ev = evento("empresa_cadastrada", "tenant_id", tid or "-") if tid else None
    campos = {"event_id", "tenant_id", "group_id", "cnpj", "legal_name", "branch_type", "geo_lat", "geo_lng", "status", "scopes", "created_at"}
    faltam = sorted(campos - set(ev or {}))
    ok = st == 201 and tid and hd.get("Location", "").endswith(tid) and (js or {}).get("status") == "ACTIVE" \
        and (dup[0], code(dup[1])) == (409, "ERR-CTX-005") and ev and not faltam
    rec("DT-19", "PLATFORM_ADMIN cria tenant e o evento empresa_cadastrada é publicado", "CA-07.2, CA-07.3, CA-14.1", ok,
        f"criar={st} Location={hd.get('Location')}; CNPJ repetido={dup[0]} {code(dup[1])}; evento no Kafka={'sim' if ev else 'não'}; campos ausentes={faltam}")


@guard("DT-20", "Vincular membro ao tenant novo e recusar vínculo duplicado", "CA-08.2, CA-08.3")
def _():
    adm = tok("platform-admin")["access_token"]
    body = {"user_id": U_COMPRADOR, "is_owner": False, "can_view_group": True, "role_ids": [ROLE_BUYER]}
    a = call("POST", f"/api/v1/tenants/{S['tenant']}/members", body, token=adm)
    b = call("POST", f"/api/v1/tenants/{S['tenant']}/members", body, token=adm)
    c = call("POST", f"/api/v1/tenants/{uuid.uuid4()}/members", body, token=adm)
    ok = a[0] == 201 and (a[1] or {}).get("roles") == ["BUYER_OPERATOR"] and (b[0], code(b[1])) == (409, "ERR-CTX-005") and (c[0], code(c[1])) == (404, "ERR-CTX-008")
    rec("DT-20", "Vincular membro ao tenant novo e recusar vínculo duplicado", "CA-08.2, CA-08.3, CA-08.7", ok,
        f"vincular={a[0]} papéis={(a[1] or {}).get('roles')}; duplicado={b[0]} {code(b[1])}; tenant inexistente={c[0]} {code(c[1])}")


@guard("DT-21", "Suspensão de tenant invalida sessões nele e publica tenant_bloqueado; reativação libera", "CA-09.1, CA-12.1, CA-14.2")
def _():
    s = tok("comprador")
    sw = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": S["tenant"]}, token=s["access_token"])
    t_ctx = sw[1]["access_token"]
    antes = call("GET", "/api/v1/auth/me", token=t_ctx)[0]
    adm = tok("platform-admin")["access_token"]
    sus = call("PATCH", f"/api/v1/tenants/{S['tenant']}/status", {"status": "SUSPENDED", "reason": "teste de QA rodada 2"}, token=adm)
    me = call("GET", "/api/v1/auth/me", token=t_ctx)
    rf = call("POST", "/api/v1/auth/refresh", {"refresh_token": s["refresh_token"]})
    novo = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": S["tenant"]}, token=tok("comprador")["access_token"])
    ev = evento("tenant_bloqueado", "tenant_id", S["tenant"])
    rea = call("PATCH", f"/api/v1/tenants/{S['tenant']}/status", {"status": "ACTIVE", "reason": "teste de QA rodada 2"}, token=adm)
    time.sleep(1.2)
    depois = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": S["tenant"]}, token=tok("comprador")["access_token"])
    ok = sw[0] == 200 and antes == 200 and sus[0] == 200 and (me[0], code(me[1])) == (403, "ERR-CTX-002") and rf[0] in (401, 403) \
        and (novo[0], code(novo[1])) == (403, "ERR-CTX-002") and ev and (ev.get("blocked_by_user_id") == claims(adm)["sub"]) and rea[0] == 200 and depois[0] == 200
    rec("DT-21", "Suspensão de tenant invalida sessões nele e publica tenant_bloqueado; reativação libera", "CA-09.1, CA-12.1, CA-14.2", ok,
        f"token no tenant antes={antes}; suspender={sus[0]}; mesmo token depois={me[0]} {code(me[1])}; refresh da família={rf[0]} {code(rf[1])}; "
        f"novo contexto no tenant suspenso={novo[0]} {code(novo[1])}; evento={'sim' if ev else 'não'} (blocked_by correto={bool(ev) and ev.get('blocked_by_user_id') == claims(adm)['sub']}); "
        f"reativar={rea[0]}; contexto após reativar={depois[0]}")


@guard("DT-22", "MACRO_GROUP: visão de grupo para quem pode e recusa para quem não pode", "CA-03.1, CA-03.2")
def _():
    body = {"view_mode": "MACRO_GROUP", "target_scope": "BUYER", "target_group_id": GROUP, "target_tenants": [FILIAL, MATRIZ]}
    a = call("POST", "/api/v1/auth/switch-context", body, token=tok("comprador")["access_token"])
    c = claims(a[1]["access_token"]) if a[0] == 200 else {}
    b = call("POST", "/api/v1/auth/switch-context", {**body, "target_scope": "SUPPLIER", "target_tenants": [MATRIZ]}, token=tok("fornecedor")["access_token"])
    ok = a[0] == 200 and c.get("view_mode") == "MACRO_GROUP" and c.get("tenant_id") is None and c.get("allowed_tenants") == sorted([MATRIZ, FILIAL]) \
        and b[0] == 403
    rec("DT-22", "MACRO_GROUP: visão de grupo para quem pode e recusa para quem não pode", "CA-03.1, CA-03.2", ok,
        f"comprador (can_view_group)={a[0]} allowed_tenants={c.get('allowed_tenants')} tenant_id={c.get('tenant_id')}; fornecedor (sem can_view_group)={b[0]} {code(b[1])}")


@guard("DT-23", "Impersonation pelo PLATFORM_ADMIN: token com act, restrições e logout", "CA-06.1, CA-02.2, CA-05.2, CA-11.6")
def _():
    adm = tok("platform-admin")["access_token"]
    body = {"target_user_id": U_COMPRADOR, "target_tenant_id": MATRIZ, "target_scope": "BUYER", "ticket_id": "SUP-123"}
    a = call("POST", "/api/v1/auth/impersonate", body, token=adm)
    it = (a[1] or {}).get("access_token")
    c = claims(it) if it else {}
    ticket_ruim = call("POST", "/api/v1/auth/impersonate", {**body, "ticket_id": "sup-123"}, token=adm)
    me = call("GET", "/api/v1/auth/me", token=it)
    sw = call("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": MATRIZ}, token=it)
    rede = call("POST", "/api/v1/auth/impersonate", body, token=it)
    lo = call("POST", "/api/v1/auth/logout", token=it)
    pos = call("GET", "/api/v1/auth/me", token=it)
    ok = a[0] == 200 and c.get("sub") == U_COMPRADOR and (c.get("act") or {}).get("sub") == claims(adm)["sub"] and (c.get("act") or {}).get("ticket_id") == "SUP-123" \
        and "fid" not in c and "refresh_token" not in (a[1] or {}) and ticket_ruim[0] == 422 and me[0] == 200 and (me[1] or {}).get("act") \
        and (sw[0], code(sw[1])) == (403, "ERR-CTX-007") and rede[0] == 403 and lo[0] == 204 and pos[0] == 401
    rec("DT-23", "Impersonation pelo PLATFORM_ADMIN: token com act, restrições e logout", "CA-06.1, CA-06.6, CA-02.2, CA-05.2, CA-11.6", ok,
        f"impersonate={a[0]} sub=alvo:{c.get('sub') == U_COMPRADOR} act={c.get('act')} fid ausente={'fid' not in c} sem refresh={'refresh_token' not in (a[1] or {})}; "
        f"ticket minúsculo={ticket_ruim[0]} {code(ticket_ruim[1])}; /me={me[0]}; switch-context sob act={sw[0]} {code(sw[1])}; "
        f"impersonate encadeado={rede[0]} {code(rede[1])}; logout={lo[0]}; token após logout={pos[0]}")


# ---------------------------------------------------------------- eventos de segurança
@guard("DT-24", "Bloqueio por senha publica usuario_bloqueado; reuso de refresh publica sessao_comprometida", "CA-14.3, CA-14.5")
def _():
    antes_b = len([m for m in kafka_msgs("usuario_bloqueado") if m.get("user_id") == U_TRANSP])
    for _ in range(5):
        login("transportador", "SenhaErrada@2026!")
    ev_b = esperar(lambda: len([m for m in kafka_msgs("usuario_bloqueado") if m.get("user_id") == U_TRANSP]) > antes_b, 15, 1)
    ultimo = [m for m in kafka_msgs("usuario_bloqueado") if m.get("user_id") == U_TRANSP][-1]
    call("PATCH", f"/api/v1/users/{U_TRANSP}/status", {"status": "ACTIVE", "reason": "teste de QA rodada 2"}, token=tok("platform-admin")["access_token"])
    time.sleep(1.2)
    s = tok("fornecedor")
    r1 = call("POST", "/api/v1/auth/refresh", {"refresh_token": s["refresh_token"]})
    call("POST", "/api/v1/auth/refresh", {"refresh_token": s["refresh_token"]})
    fam = claims(s["access_token"]).get("fid")
    ev_s = evento("sessao_comprometida", "family_id", fam or "-")
    time.sleep(1.2)
    ok = ev_b and ultimo.get("status") == "LOCKED" and ultimo.get("locked_until") and r1[0] == 200 and ev_s and ev_s.get("user_id") == claims(s["access_token"])["sub"]
    rec("DT-24", "Bloqueio por senha publica usuario_bloqueado; reuso de refresh publica sessao_comprometida", "CA-14.3, CA-14.5", ok,
        f"usuario_bloqueado novo={bool(ev_b)} status={ultimo.get('status')} locked_until={ultimo.get('locked_until')}; "
        f"sessao_comprometida da família={'sim' if ev_s else 'não'} campos={sorted(ev_s) if ev_s else None}")


# ---------------------------------------------------------------- RLS
@guard("DT-25", "RLS no PostgreSQL: papel da aplicação só lê e escreve nos tenants permitidos", "CA-16.4, CA-16.5, CA-19.5")
def _():
    pre = "SET ROLE identity_app; "
    rc1, so_matriz = psql(pre + f"SELECT set_config('app.allowed_tenants','{MATRIZ}',false); SELECT string_agg(DISTINCT tenant_id::text, ',') FROM tenant_member;")
    rc2, sem_var = psql(pre + "SELECT count(*) FROM tenant_member;")
    rc3, escrita = psql(pre + f"SELECT set_config('app.write_tenants','{MATRIZ}',false); "
                        f"INSERT INTO tenant_member (id, tenant_id, user_id, is_owner, can_view_group, status, created_at, updated_at) "
                        f"VALUES ('{uuid.uuid4()}', '{FILIAL}', '01900000-0000-7000-8000-000000000102', false, false, 'ACTIVE', now(), now());")
    rc4, upd = psql(pre + f"SELECT set_config('app.write_tenants','{MATRIZ}',false); SELECT set_config('app.allowed_tenants','{MATRIZ}',false); "
                    f"UPDATE tenant_member SET updated_at = now() WHERE tenant_id = '{FILIAL}';")
    ultima = lambda s: s.strip().splitlines()[-1].strip() if s.strip() else ""  # psql imprime "SET" antes do resultado
    lidos, sem_var = ultima(so_matriz), ultima(sem_var)
    ok = rc1 == 0 and lidos == MATRIZ and rc2 == 0 and sem_var == "0" and rc3 != 0 and "row-level security" in escrita and rc4 == 0 and upd.strip().endswith("UPDATE 0")
    rec("DT-25", "RLS no PostgreSQL: papel da aplicação só lê e escreve nos tenants permitidos", "CA-16.4, CA-16.5, CA-19.5", ok,
        f"leitura com allowed=Matriz → tenants vistos={lidos}; sem variáveis → linhas={sem_var.strip()}; "
        f"INSERT na Filial com write=Matriz → rc={rc3} ({escrita.splitlines()[-1][:90] if escrita else ''}); UPDATE cruzado → {upd.strip().splitlines()[-1] if upd else ''}")


# ---------------------------------------------------------------- concorrência
def paralelo(fns):
    res = [None] * len(fns)
    barreira = threading.Barrier(len(fns))

    def run(i, f):
        barreira.wait()
        res[i] = f()
    ts = [threading.Thread(target=run, args=(i, f)) for i, f in enumerate(fns)]
    [t.start() for t in ts]; [t.join() for t in ts]
    return res


@guard("DT-26", "Refresh simultâneo com o mesmo token: no máximo um sucesso e família revogada", "CA-04.6")
def _():
    s = tok("comprador")
    res = paralelo([lambda: call("POST", "/api/v1/auth/refresh", {"refresh_token": s["refresh_token"]})] * 6)
    sts = sorted(r[0] for r in res)
    novos = [r[1]["refresh_token"] for r in res if r[0] == 200]
    depois = [call("POST", "/api/v1/auth/refresh", {"refresh_token": n})[0] for n in novos]
    time.sleep(1.2)
    ok = sts.count(200) <= 1 and all(x in (200, 401) for x in sts) and all(d == 401 for d in depois)
    rec("DT-26", "Refresh simultâneo com o mesmo token: no máximo um sucesso e família revogada", "CA-04.6", ok,
        f"6 pedidos simultâneos → {sts}; refresh emitido na corrida usado depois → {depois}")


@guard("DT-27", "Logout simultâneo e tentativas de senha simultâneas mantêm estado consistente", "CA-05.6, CA-01.4")
def _():
    t = tok("admin")["access_token"]
    lo = sorted(r[0] for r in paralelo([lambda: call("POST", "/api/v1/auth/logout", token=t)] * 5))
    pos = call("GET", "/api/v1/auth/me", token=t)[0]
    antes = len([m for m in kafka_msgs("usuario_bloqueado") if m.get("user_id") == U_TRANSP])
    errs = sorted(r[0] for r in paralelo([lambda: login("transportador", "SenhaErrada@2026!")] * 8))
    _, estado = psql(f"SELECT status, failed_login_attempts FROM user_account WHERE id='{U_TRANSP}';")
    time.sleep(4)
    novos = len([m for m in kafka_msgs("usuario_bloqueado") if m.get("user_id") == U_TRANSP]) - antes
    call("PATCH", f"/api/v1/users/{U_TRANSP}/status", {"status": "ACTIVE", "reason": "teste de QA rodada 2"}, token=tok("platform-admin")["access_token"])
    time.sleep(1.2)
    ok = lo.count(204) >= 1 and all(x in (204, 401) for x in lo) and pos == 401 and all(e == 401 for e in errs) and estado.startswith("LOCKED") and novos == 1
    rec("DT-27", "Logout simultâneo e tentativas de senha simultâneas mantêm estado consistente", "CA-05.6, CA-01.4", ok,
        f"5 logouts simultâneos → {lo}; token depois={pos}; 8 senhas erradas simultâneas → {errs}; estado na BD={estado.strip()}; eventos usuario_bloqueado novos={novos} (esperado 1)")


# ---------------------------------------------------------------- falhas de dependência
def ready():
    return call("GET", "/health/ready", timeout=10)[0]


@guard("DT-28", "Redis indisponível: 503 ERR-SYS-002 em até 15 s e recuperação", "CA-17.1, CA-09.4")
def _():
    t = tok("fornecedor")["access_token"]
    sh("docker", "stop", "identity-redis")
    try:
        me = call("GET", "/api/v1/auth/me", token=t, timeout=30)
        lg = login("fornecedor")
        rd = ready()
    finally:
        sh("docker", "start", "identity-redis")
    volta = esperar(lambda: ready() == 200, 60, 2)
    me2 = esperar(lambda: call("GET", "/api/v1/auth/me", token=tok("fornecedor")["access_token"])[0] == 200, 60, 2)
    ok = (me[0], code(me[1])) == (503, "ERR-SYS-002") and me[2] <= 15 and lg[0] == 503 and rd != 200 and volta and me2
    rec("DT-28", "Redis indisponível: 503 ERR-SYS-002 em até 15 s e recuperação", "CA-17.1", ok,
        f"/me sem Redis={me[0]} {code(me[1])} em {me[2]:.1f} s; login={lg[0]} {code(lg[1])}; ready={rd}; recuperou ready={bool(volta)}; /me após volta={bool(me2)}")


@guard("DT-29", "PostgreSQL indisponível: 503 sem vazar detalhes e recuperação", "CA-17.1, CA-01.7")
def _():
    sh("docker", "stop", "identity-postgres")
    try:
        lg = login("fornecedor")
        rd = ready()
    finally:
        sh("docker", "start", "identity-postgres")
    volta = esperar(lambda: ready() == 200, 90, 2)
    lg2 = esperar(lambda: login("fornecedor")[0] == 200, 60, 2)
    vaza = "Npgsql" in json.dumps(lg[1]) or "Exception" in json.dumps(lg[1])
    ok = (lg[0], code(lg[1])) == (503, "ERR-SYS-002") and lg[2] <= 15 and not vaza and rd != 200 and volta and lg2
    rec("DT-29", "PostgreSQL indisponível: 503 sem vazar detalhes e recuperação", "CA-17.1", ok,
        f"login sem BD={lg[0]} {code(lg[1])} em {lg[2]:.1f} s; vaza detalhe={vaza}; ready={rd}; recuperou={bool(volta)}; login após volta={bool(lg2)}")


@guard("DT-30", "Kafka indisponível: operação conclui, outbox retém e publica quando o broker volta", "CA-14.8, CA-14.7, RNF-05")
def _():
    adm = tok("platform-admin")["access_token"]
    sh("docker", "pause", "identity-kafka")
    try:
        body = {"group_id": GROUP, "cnpj": cnpj(str(int(time.time()) + 7)[-8:].rjust(8, "2") + "0001"), "legal_name": "QA Kafka Fora Ltda",
                "branch_type": "BRANCH", "geo_lat": -10.0, "geo_lng": -48.0, "scopes": ["BUYER"]}
        st, js, dt, _ = call("POST", "/api/v1/tenants", body, token=adm)
        tid = (js or {}).get("id")
        time.sleep(8)
        _, pend = psql(f"SELECT status, retry_count FROM outbox_message WHERE payload::text LIKE '%{tid}%' ORDER BY created_at DESC LIMIT 1;")
    finally:
        sh("docker", "unpause", "identity-kafka")
    pub = esperar(lambda: psql(f"SELECT status FROM outbox_message WHERE payload::text LIKE '%{tid}%' ORDER BY created_at DESC LIMIT 1;")[1].strip() == "PUBLISHED", 60, 2)
    ev = evento("empresa_cadastrada", "tenant_id", tid or "-", 20)
    ok = st == 201 and dt < 5 and pend.startswith("PENDING") and pub and ev
    rec("DT-30", "Kafka indisponível: operação conclui, outbox retém e publica quando o broker volta", "CA-14.8, CA-14.7", ok,
        f"criar tenant com Kafka pausado={st} em {dt:.1f} s; outbox após 8 s={pend.strip()}; após voltar PUBLISHED={bool(pub)}; evento no tópico={'sim' if ev else 'não'}")


with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"base_url": BASE, "executado_em": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "resultados": R}, f, ensure_ascii=False, indent=1)
print(f"\nResumo: { {s: sum(r['status'] == s for r in R) for s in ('PASS', 'FAIL', 'BLOCKED')} } -> {OUT}")
