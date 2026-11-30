#!/usr/bin/env python3
"""
Verificações ESTÁTICAS do Identity-Service — Grupo de Teste e Qualidade.

Somente leitura: lê os arquivos versionados no commit atual (git show HEAD:...),
o que evita diferenças de fim de linha do checkout no Windows.
Uso:  python -I qa-static-checks-identity.py <caminho-do-Identity-Service> [saida.json]
"""
import glob, hashlib, json, os, re, subprocess, sys

REPO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "static-results-identity.json"
R = []


def git(*a):
    return subprocess.run(["git", "-C", REPO, *a], capture_output=True).stdout


def rd(path):
    return git("show", f"HEAD:{path}").decode("utf-8", "replace")


def files():
    return git("ls-files").decode("utf-8", "replace").splitlines()


def rec(tid, nome, req, ok, evid):
    R.append({"id": tid, "nome": nome, "requisito": req, "status": "PASS" if ok else "FAIL", "evidencia": evid})
    print(f"[{'PASS' if ok else 'FAIL'}] {tid} {nome} :: {evid}")


head = git("rev-parse", "--short", "HEAD").decode().strip()

# ST-01 integridade da especificação congelada (Gate 4)
lines = rd("Etapa2/spec-v2/spec.sha256").splitlines()
div = []
for l in lines:
    h, f = l.split(None, 1)
    f = f.strip().replace("\\", "/")
    if hashlib.sha256(git("show", f"HEAD:Etapa2/spec-v2/{f}")).hexdigest() != h:
        div.append(f)
rec("ST-01", "Especificação congelada confere com spec.sha256", "Gate 4 / README", lines and not div,
    f"{len(lines)} arquivos; divergentes={div}")

# ST-02 endpoints EP-01..EP-10 implementados
src = "\n".join(rd(f) for f in files() if f.startswith("src/") and f.endswith(".cs"))
eps = ["/api/v1/auth/login", "/api/v1/auth/switch-context", "/api/v1/auth/refresh", "/api/v1/auth/logout",
       "/api/v1/auth/impersonate", "/api/v1/tenants", "/api/v1/tenants/{tenant_id}/members",
       "/api/v1/tenants/{tenant_id}/status", "/api/v1/users/{user_id}/status", "/.well-known/jwks.json"]
falta = [e for e in eps if f'"{e}"' not in src]
rec("ST-02", "Os 10 endpoints do contrato (EP-01 a EP-10) estão mapeados", "40-contratos §1", not falta, f"ausentes={falta}")

# ST-03 parâmetros Argon2id
ph = rd("src/IdentityService/Modules/M01Login/PasswordHasher.cs")
ok = all(re.search(p, ph) for p in (r"MemorySize = 19456", r"Iterations = 2", r"DegreeOfParallelism = 1"))
rec("ST-03", "Argon2id com m=19456, t=2, p=1", "RNF-01", ok, "PasswordHasher.cs")

# ST-04 validação do token: RS256 fixo, sem tolerância de relógio, emissor e audiência
mw = rd("src/IdentityService/Modules/M00Transversal/Middleware/AuthContextMiddleware.cs")
chk = {"ValidateIssuer": "ValidateIssuer = true" in mw, "ValidateAudience": "ValidateAudience = true" in mw,
       "ClockSkew zero": "ClockSkew = TimeSpan.Zero" in mw, "alg RS256": 'jwt.Alg != "RS256"' in mw}
rec("ST-04", "Validação do token exige emissor, audiência, RS256 e sem tolerância de relógio", "RG-06", all(chk.values()),
    f"{chk}")

# ST-05 todos os CAs da especificação têm teste
cas = set()
for f in files():
    if f.startswith("Etapa2/spec-v2/50-modulos/M-"):
        cas |= set(re.findall(r"@CA-(\d+)\.(\d+)", rd(f)))
tests = "\n".join(rd(f) for f in files() if f.startswith("tests/") and f.endswith(".cs"))
sem = sorted(f"CA-{a}.{b}" for a, b in cas if f"CA_{int(a):02d}_{b}" not in tests and f"CA_{a}_{b}" not in tests)
rec("ST-05", "Cada critério de aceitação tem teste automatizado", "70-ambiente-teste §2", cas and not sem,
    f"{len(cas)} CAs; sem teste={sem}")

# ST-06 chave privada versionada
chaves = [f for f in files() if "BEGIN PRIVATE KEY" in rd(f) or "BEGIN RSA PRIVATE KEY" in rd(f)]
rec("ST-06", "Nenhuma chave privada versionada no repositório", "Segurança / RNF-segredos", not chaves, f"arquivos={chaves}")

# ST-07 senhas de banco literais no compose de produção
dc = rd("docker-compose.yml")
lit = re.findall(r"Password=([^;\s]+)", dc)
rec("ST-07", "docker-compose.yml sem senhas literais", "Segurança", not lit, f"senhas literais={lit}")

# ST-08 portas só no loopback
pub = re.findall(r'^\s*-\s*"?([\d.:]+)"?\s*$', dc, re.M)
fora = [p for p in pub if p.count(":") >= 1 and not p.startswith("127.0.0.1:")]
rec("ST-08", "Portas do serviço publicadas só em 127.0.0.1", "Segurança", not fora, f"publicadas={pub}")

# ST-09 seed de demonstração aplicado no deploy
dp = rd("deploy.sh")
aplica = "seed-demo.sql" in dp and "docker exec identity-postgres psql" in dp
rec("ST-09", "deploy.sh não aplica o seed de demonstração no servidor", "Segurança", not aplica,
    "deploy.sh executa psql < seed-demo.sql no deploy" if aplica else "ok")

# ST-10 mesmo hash/sal para todas as personas e contas de serviço
sd = rd("seed-demo.sql")
hashes = re.findall(r"'(\$argon2id\$[^']+)'", sd)
rec("ST-10", "Seed não reutiliza o mesmo segredo entre utilizadores e contas de serviço", "NEW-06 / Segurança",
    len(set(hashes)) == len(hashes), f"{len(hashes)} hashes, {len(set(hashes))} distintos (inclui PLATFORM_ADMIN e client_secret)")

# ST-11 texto de exceção no detail
leak = "Exception?.ToString()" in mw
rec("ST-11", "Erros de autenticação não incluem o texto da exceção no detail", "10-nucleo §3.4 / Segurança", not leak,
    "AuthContextMiddleware.cs usa validationResult.Exception?.ToString() como detail" if leak else "ok")

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"commit": head, "resultados": R}, f, ensure_ascii=False, indent=1)
print(f"\ncommit {head}: {sum(r['status'] == 'PASS' for r in R)}/{len(R)} PASS -> {OUT}")
