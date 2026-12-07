#!/usr/bin/env python3
"""
Teste de INTEGRAÇÃO: tokens reais do Identity-Service validados por outro microsserviço.

Consumidor usado: produtos-service (Sistema-MicServ-SD @ 96a7a8c), com o seu próprio código de
validação (`app.http_comum.autenticar`) e o adaptador real de JWKS (`adaptadores.chaves_jwks`).
Só o repositório e o barramento são substituídos pelos fakes da própria suíte do grupo, para
não depender do banco e do Kafka do kit.

Executar num contêiner python:3.12 com o produtos-service montado em /svc:
  pip install -r /svc/requirements-dev.txt
  IDENTITY=http://host.docker.internal:8081 QA_DEMO_PASSWORD=... python /qa/qa-integracao-produtos.py /out/integracao.json
"""
import base64, json, os, sys, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, "/svc")
sys.stdout.reconfigure(encoding="utf-8")
from fastapi.testclient import TestClient  # noqa: E402
from adaptadores.chaves_jwks import ChavesJwks  # noqa: E402
from adaptadores.relogio import RelogioSistema  # noqa: E402
from app.main import create_app  # noqa: E402
from tests.conftest import FakeBus, FakeRepoProdutos, PRODUTO_VALIDO  # noqa: E402

ID = os.environ.get("IDENTITY", "http://host.docker.internal:8081").rstrip("/")
PW = os.environ["QA_DEMO_PASSWORD"]
OUT = sys.argv[1] if len(sys.argv) > 1 else "integracao-produtos.json"
MATRIZ, FILIAL, GROUP = "01900000-0000-7000-8000-000000000010", "01900000-0000-7000-8000-000000000020", "01900000-0000-7000-8000-000000000001"
R = []


def rec(tid, nome, ok, evid, status=None):
    st = status or ("PASS" if ok else "FAIL")
    R.append({"id": tid, "nome": nome, "status": st, "evidencia": evid})
    print(f"[{st:7}] {tid} {nome} :: {evid}", flush=True)


def idp(method, path, body=None, token=None, form=None):
    h = {}
    data = None
    if body is not None:
        h["Content-Type"] = "application/json; charset=utf-8"; data = json.dumps(body).encode()
    if form is not None:
        h["Content-Type"] = "application/x-www-form-urlencoded"; data = form.encode()
    if token:
        h["Authorization"] = f"Bearer {token}"
    try:
        with urllib.request.urlopen(urllib.request.Request(ID + path, data=data, headers=h, method=method), timeout=20) as r:
            return r.status, json.loads(r.read() or b"null")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"null")


def login(email):
    return idp("POST", "/api/v1/auth/login", {"email": email, "password": PW})[1]


def single(email, scope, tenant=MATRIZ):
    t = login(email)["access_token"]
    return idp("POST", "/api/v1/auth/switch-context", {"view_mode": "SINGLE", "target_scope": scope, "target_tenant_id": tenant}, token=t)[1]["access_token"]


cl = lambda t: json.loads(base64.urlsafe_b64decode(t.split(".")[1] + "=="))
app = create_app(FakeBus(), RelogioSistema(), FakeRepoProdutos(), ChavesJwks(f"{ID}/.well-known/jwks.json"))
api = TestClient(app)
H = lambda t: {"Authorization": f"Bearer {t}"}
corpo = lambda: {k: v for k, v in PRODUTO_VALIDO.items()}

# I-01 utilizador em contexto SINGLE
t = single("fornecedor@agrobrasil.com.br", "SUPPLIER")
a = api.post("/api/v1/produtos", json=corpo(), headers=H(t)); b = api.get("/api/v1/produtos", headers=H(t))
rec("IT-01", "Token SINGLE real do Identity é aceito pelo Produtos (cadastro e consulta)", a.status_code == 201 and b.status_code == 200,
    f"POST={a.status_code} GET={b.status_code}; claims usados: tenant_id={cl(t)['tenant_id'][:8]}…, active_scope={cl(t)['active_scope']}")

# I-02 token de login (NONE)
n = login("fornecedor@agrobrasil.com.br")["access_token"]
c = api.get("/api/v1/produtos", headers=H(n))
rec("IT-02", "Token sem contexto (view_mode NONE) é recusado pelo Produtos", c.status_code == 403, f"GET={c.status_code} {c.json().get('code') or c.json().get('codigo') or c.text[:80]}")

# I-03 MACRO_GROUP
tc = login("comprador@agrobrasil.com.br")["access_token"]
m = idp("POST", "/api/v1/auth/switch-context", {"view_mode": "MACRO_GROUP", "target_scope": "BUYER", "target_group_id": GROUP, "target_tenants": [MATRIZ, FILIAL]}, token=tc)[1]["access_token"]
g = api.get("/api/v1/produtos", headers=H(m)); p = api.post("/api/v1/produtos", json=corpo(), headers=H(m))
rec("IT-03", "Token MACRO_GROUP: consulta aceita e cadastro recusado no Produtos", g.status_code == 200 and p.status_code == 403, f"GET={g.status_code} POST={p.status_code}")

# I-04 token de serviço (client credentials)
st, sv = idp("POST", "/api/v1/auth/token", form=f"grant_type=client_credentials&client_id=catalog-service&client_secret={urllib.parse.quote(PW)}")
s = (sv or {}).get("access_token")
gs = api.get("/api/v1/produtos", headers=H(s)) if s else None
rec("IT-04", "Token de serviço (client credentials) é aceito pelo Produtos", st == 200 and gs is not None and gs.status_code == 200,
    f"emissão={st}; GET={gs.status_code if gs else '-'}; token_use={cl(s).get('token_use') if s else '-'}, active_scope={cl(s).get('active_scope') if s else '-'}")

# I-05 token revogado no Identity (logout) continua aceito pelo consumidor
t2 = single("fornecedor@agrobrasil.com.br", "SUPPLIER")
lo = idp("POST", "/api/v1/auth/logout", token=t2)[0]
me = idp("GET", "/api/v1/auth/me", token=t2)[0]
gp = api.get("/api/v1/produtos", headers=H(t2))
rec("IT-05", "Token revogado por logout no Identity ainda é aceito pelo Produtos até expirar", gp.status_code != 200,
    f"logout={lo}; Identity /me com o token={me}; Produtos GET={gp.status_code} (o consumidor valida só assinatura e exp, sem denylist; janela de até 900 s)",
    status="RISCO" if gp.status_code == 200 else None)

# I-06 impersonation
adm = login("platform-admin@agrobrasil.com.br")["access_token"]
# alvo: o primeiro utilizador sem denylist:user ativa (reuso de refresh e bloqueios anteriores gravam a chave, PRS-46)
tentativas = []
it = None
for alvo, esc in (("01900000-0000-7000-8000-000000000101", "TENANT_ADMIN"), ("01900000-0000-7000-8000-000000000103", "BUYER"), ("01900000-0000-7000-8000-000000000102", "SUPPLIER")):
    st, js = idp("POST", "/api/v1/auth/impersonate", {"target_user_id": alvo, "target_tenant_id": MATRIZ, "target_scope": esc, "ticket_id": "SUP-321"}, token=adm)
    tentativas.append(f"{alvo[-3:]}/{esc}={st} {(js or {}).get('code', '')}".strip())
    if st == 200:
        it = js["access_token"]; break
gi = api.get("/api/v1/produtos", headers=H(it)) if it else None
rec("IT-06", "Token de impersonation (claim act) é aceito pelo Produtos", gi is not None and gi.status_code == 200,
    f"impersonate: {tentativas}; GET={gi.status_code if gi else '-'}; act={cl(it).get('act') if it else '-'}",
    status=None if it else "BLOCKED")

# I-07 adulterado
h, pl, sg = t.split(".")
pj = cl(t); pj["tenant_id"] = FILIAL
falso = f"{h}.{base64.urlsafe_b64encode(json.dumps(pj).encode()).rstrip(b'=').decode()}.{sg}"
fa = api.get("/api/v1/produtos", headers=H(falso))
rec("IT-07", "Token com tenant adulterado é recusado pelo Produtos", fa.status_code == 401, f"GET={fa.status_code}")

# I-08 JWKS indisponível
app2 = create_app(FakeBus(), RelogioSistema(), FakeRepoProdutos(), ChavesJwks("http://host.docker.internal:9/.well-known/jwks.json"))
x = TestClient(app2).get("/api/v1/produtos", headers=H(t))
rec("IT-08", "Identity (JWKS) indisponível: Produtos responde 503, não 401", x.status_code == 503, f"GET={x.status_code}")

json.dump({"identity": ID, "consumidor": "produtos-service (Sistema-MicServ-SD@96a7a8c)", "resultados": R}, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Resumo:", {s: sum(r["status"] == s for r in R) for s in ("PASS", "FAIL", "RISCO")})
