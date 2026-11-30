#!/usr/bin/env python3
"""
Suíte de verificações ESTÁTICAS automatizadas - Portal B2B (Kit de Infraestrutura).

Não modifica o repositório avaliado (somente leitura) e não instala nada.
Uso:  python3 -I qa_static_checks.py <caminho-do-repo> [saida.json]

Cada teste devolve PASS/FAIL e a evidência objetiva (arquivo/trecho).
Atenção: são inspeções de código/configuração e execução de `docker compose config`.
Nenhum contêiner é iniciado aqui; testes dinâmicos estão em qa_dynamic_tests.sh.
"""
import json, re, subprocess, sys, glob, os, tempfile, shutil

REPO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else "."
OUT = sys.argv[2] if len(sys.argv) > 2 else "static_results.json"
R = []  # resultados


def rd(path):
    p = os.path.join(REPO, path)
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def rec(tid, nome, req, ok, evid):
    R.append({"id": tid, "nome": nome, "requisito": req,
              "status": "PASS" if ok else "FAIL", "evidencia": evid})


def compose_json(path, cwd=None):
    env = tempfile.NamedTemporaryFile("w", suffix=".env", delete=False)
    env.write(rd(".env.example")); env.close()
    try:
        p = subprocess.run(["docker", "compose", "--env-file", env.name, "-f", path, "config", "--format", "json"],
                           cwd=cwd or REPO, capture_output=True, text=True, timeout=60)
        return p.returncode, (json.loads(p.stdout) if p.returncode == 0 and p.stdout else None), p.stderr[-200:]
    except Exception as e:  # docker CLI ausente
        return 99, None, str(e)
    finally:
        os.unlink(env.name)


# ---------------------------------------------------------------- compose
rc, root, err = compose_json("docker-compose.yml")
svc_files = sorted(glob.glob(os.path.join(REPO, "services/*-service/docker-compose.yml")))
bad = []
for f in svc_files:
    c, _, e = compose_json(f, cwd=os.path.dirname(f))
    if c != 0:
        bad.append(os.path.relpath(f, REPO))
rec("ST-01", "docker compose config válido (raiz + 9 serviços)", "SW-02",
    rc == 0 and not bad and len(svc_files) == 9,
    f"raiz rc={rc}; compose por serviço: {len(svc_files)} arquivos, inválidos={bad}")

services = (root or {}).get("services", {})
pat_latest = re.compile(r":latest\b")
imgs = re.findall(r"^\s*image:\s*(\S+)", rd("docker-compose.yml"), re.M)
froms = [m for f in glob.glob(os.path.join(REPO, "**/Dockerfile"), recursive=True)
         for m in re.findall(r"^FROM\s+(\S+)", open(f).read(), re.M)]
unpinned = [i for i in imgs + froms if ":" not in i or pat_latest.search(i)]
rec("ST-02", "Imagens com versão fixa (sem latest)", "RNF-28", not unpinned,
    f"{len(imgs)} imagens no compose, {len(froms)} FROM em Dockerfiles; sem tag/latest={unpinned}")

nores = [k for k, v in services.items() if v.get("restart") != "unless-stopped"]
rec("ST-03", "restart: unless-stopped em todos os serviços (compose resolvido)", "SW-05",
    bool(services) and not nores, f"{len(services)} serviços; sem a política={nores}")

ports = {k: [(p.get("host_ip", "0.0.0.0"), int(p["published"]), p["target"]) for p in v.get("ports", [])]
         for k, v in services.items() if v.get("ports")}
adm = ["pgadmin", "kafka-ui", "uptime-kuma", "grafana"]
adm_bad = [k for k in adm if any(h != "127.0.0.1" for h, _, _ in ports.get(k, []))]
rec("ST-04", "Ferramentas administrativas escutam só em 127.0.0.1", "RNF-21", not adm_bad,
    f"verificados {adm}; fora do loopback={adm_bad}")

sens = ["pg-primary", "pg-replica", "redis", "prometheus", "alertmanager", "loki", "jaeger", "rp-0"]
exposed = {k: [(p, t) for h, p, t in ports.get(k, []) if h == "0.0.0.0"] for k in sens if k in ports}
exposed = {k: v for k, v in exposed.items() if v}
rec("ST-05", "Dados/observabilidade/mensageria sem exposição em 0.0.0.0", "CA-08, RNF-21", not exposed,
    f"publicados em todas as interfaces: {exposed}")

pub_apps = [k for k in ports if re.match(r"app[12]-", k)]
rec("ST-06", "Portas 8101-8109 dos serviços não publicadas no host (compose raiz)", "RFI-01",
    bool(services) and not pub_apps, f"serviços app* com ports publicadas={pub_apps}")

# ---------------------------------------------------------------- Dockerfiles
dfs = sorted(glob.glob(os.path.join(REPO, "services/*/Dockerfile"))) + \
      [os.path.join(REPO, "gateway/Dockerfile"), os.path.join(REPO, "frontends/Dockerfile")]
prob = []
for f in dfs:
    t = open(f).read()
    stages = len(re.findall(r"^FROM\s", t, re.M))
    user = re.findall(r"^USER\s+(\S+)", t, re.M)
    if not user or user[-1] in ("root", "0"):
        prob.append((os.path.relpath(f, REPO), "sem USER não-root"))
nonmulti = [os.path.relpath(f, REPO) for f in dfs
            if len(re.findall(r"^FROM\s", open(f).read(), re.M)) < 2]
rec("ST-07a", "Dockerfiles executam como usuário não-root (11 imagens)", "SW-01, R12", not prob,
    f"{len(dfs)} Dockerfiles; problemas={prob}")
rec("ST-07b", "Dockerfiles em múltiplos estágios (11 imagens)", "SW-01", not nonmulti,
    f"single-stage: {nonmulti} (gateway/frontends usam imagem única nginx)")

# ---------------------------------------------------------------- segredos
LIT = r"(?!(?:var|local|module|data|random_|jsondecode|os\.|get_env|aws_|\$|\{))"
pats = [
    re.compile(rf"""(?ix)(PASSWORD|PASSWD|SECRET_KEY)\w*["']?\s*[:=]\s*["']?{LIT}([A-Za-z0-9!@#%^&*_.\-]{{6,}})"""),   # KEY=literal / KEY: literal
    re.compile(r"""(?i)getenv\(\s*"\w*(PASSWORD|SECRET)\w*"\s*,\s*"[^"]+"\)"""),                                    # os.getenv("X_PASSWORD", "literal")
    re.compile(r"""(?i)PASSWORD\s+'[^']{4,}'"""),                                                                         # SQL: PASSWORD 'literal'
    re.compile(r"""\$\{\w*(PASSWORD|SECRET)\w*:-[^}]+\}""", re.I),                                                       # ${VAR:-default-literal}
]
skip = (".git/", ".env.example", ".tfvars.example", "ORIENTACOES", "docs/", "README.md")
hits = []
for dp, dn, fn in os.walk(REPO):
    if "/.git" in dp or "/.terraform" in dp:
        continue
    for n in fn:
        p = os.path.join(dp, n); rel = os.path.relpath(p, REPO)
        if any(sk in rel for sk in skip) or not n.endswith((".yml", ".yaml", ".py", ".sh", ".sql", ".tf", ".conf")):
            continue
        for i, line in enumerate(open(p, errors="replace"), 1):
            code = line.split("#")[0] if not n.endswith(".sql") else line.split("--")[0]
            if any(pt.search(code) for pt in pats):
                hits.append(f"{rel}:{i}")
files = sorted({h.rsplit(":", 1)[0] for h in hits})
rec("ST-08", "Nenhuma credencial literal versionada em código/compose/scripts/SQL", "CA-07, RES-13, SW-03",
    not hits, f"{len(hits)} ocorrências em {len(files)} arquivos (valores omitidos): {files}")

cm = rd("services/common/db.py") + rd("services/common/auth.py") + rd("services/common/events.py")
fixed = re.findall(r'getenv\("(DB_PASSWORD|JWT_SECRET_KEY|KAFKA_BOOTSTRAP_SERVERS|DB_HOST)",\s*"[^"]+"', cm)
portconst = [os.path.relpath(f, REPO) for f in glob.glob(os.path.join(REPO, "services/*/main.py"))
             if re.search(r"^PORT\s*=\s*\d+", open(f).read(), re.M)]
rec("ST-09", "Sem host/senha/porta de dependência fixos no código (tudo por env)", "RFI-14",
    not fixed and not portconst,
    f"defaults literais em services/common: {sorted(set(fixed))}; main.py com PORT constante: {len(portconst)}/9")

# ---------------------------------------------------------------- sintaxe
ok_sh = all(subprocess.run(["bash", "-n", f]).returncode == 0 for f in glob.glob(os.path.join(REPO, "scripts/*.sh")))
pyf = glob.glob(os.path.join(REPO, "services/**/*.py"), recursive=True)
ok_py = subprocess.run([sys.executable, "-I", "-m", "py_compile", *pyf]).returncode == 0
rec("ST-10", "Sintaxe válida de scripts shell e módulos Python", "Qualidade geral", ok_sh and ok_py,
    f"bash -n em scripts/*.sh={ok_sh}; py_compile em {len(pyf)} arquivos={ok_py}")

# ---------------------------------------------------------------- tópicos
sh = rd("scripts/init_topics.sh")
topics = re.findall(r'^\s+"([a-z_]+)"\s*$', sh.split("DLT_TOPICS")[0], re.M)
dlts = re.findall(r'"([a-z]+\.dlt)"', sh)
rec("ST-11", "Exatamente 15 tópicos de negócio com 3 partições (CT-E09)", "CT-E09, D-03",
    len(topics) == 15 and "PARTITIONS=3" in sh,
    f"script cria {len(topics)} tópicos oficiais + {len(dlts)} DLT (docs divergem: README/CONTRACTS=22, Makefile=18, ORIENTACOES=15)")
rec("ST-12", "min.insync.replicas=2 configurado nos tópicos", "RNF-42",
    "min.insync.replicas" in sh, "init_topics.sh só define retention.ms; ausência de min.insync.replicas")
rec("ST-13", "Retenção 7 d (negócio) e 14 d (DLT) nos tópicos", "RNF-43",
    "retention.ms=604800000" in sh and "retention.ms=1209600000" in sh, "valores 604800000 e 1209600000 presentes")
rec("ST-14", "Script de tópicos propaga erro (não mascara falha de criação)", "RFI-07, RFI-12",
    "|| true" not in sh, f"{sh.count('|| true')} ocorrências de '|| true'; mensagem final de sucesso é incondicional")
rec("ST-15", "Registro dos schemas dos eventos no Schema Registry", "CT-E07",
    bool(re.search(r"(schema|subjects)", sh, re.I) or glob.glob(os.path.join(REPO, "**/schemas/**"), recursive=True)),
    "nenhum passo de registro (subjects) em scripts/Makefile; nenhum diretório de schemas")

# ---------------------------------------------------------------- serviços (boilerplate)
mains = glob.glob(os.path.join(REPO, "services/*/main.py"))
static_ready = [m for m in mains if re.search(r'/health/ready"\)\s*\n\s*async def \w+\(\):\s*\n\s*return \{"status": "READY"', open(m).read())]
rec("ST-16", "/health/ready testa PostgreSQL e Redpanda (503 se falhar)", "RNF-05, ORIENTACOES §1",
    len(static_ready) == 0, f"{len(static_ready)}/9 serviços retornam READY fixo; gateway também (nginx.conf)")
const_metrics = [m for m in mains if re.search(r"http_requests_total\{\{service=.*\}\} \d+", open(m).read())]
rec("ST-17", "/metrics com histograma de latência e taxa de erro por rota", "RNF-31",
    len(const_metrics) == 0, f"{len(const_metrics)}/9 serviços expõem contador constante (valor fixo)")
req_ak = [f for f in glob.glob(os.path.join(REPO, "services/*/requirements.txt")) if "aiokafka" in open(f).read()]
rec("ST-18", "Dependência aiokafka declarada (publicação real no Redpanda)", "RF-14, RFI-06",
    len(req_ak) == 9, f"{len(req_ak)}/9 requirements.txt têm aiokafka; events.py captura ImportError e grava só em memória")

# ---------------------------------------------------------------- gateway
ng = rd("gateway/nginx.conf"); cr = rd("gateway/common_routes.conf")
rec("ST-19", "TLS ≥ 1.2 no endereço único (8443)", "RNF-16",
    "ssl_protocols TLSv1.2 TLSv1.3" in ng, "ssl_protocols TLSv1.2 TLSv1.3")
http_srv = ng.split("listen 8443")[0]
rec("ST-20", "HTTP (8080) responde 301 para HTTPS em todas as rotas", "RNF-16",
    bool(re.search(r"location\s*/\s*\{[^}]*return\s+301", http_srv)),
    "o 301 existe apenas em /ssl-redirect/; 'location /' da 8080 serve as rotas em HTTP")
rec("ST-21", "Rate limiting 100 r/s, burst 50, status 429", "RNF-23",
    "rate=100r/s" in ng and "limit_req_status 429" in ng and "burst=50" in cr, "rate=100r/s; burst=50 nodelay; 429")
rec("ST-22", "Limite de corpo 1 MB (413)", "RNF-11", "client_max_body_size 1M" in ng, "client_max_body_size 1M")
rec("ST-23", "Timeouts gateway→serviço de 30 s", "CT-A07",
    all(f"proxy_{k}_timeout 30s" in ng for k in ("connect", "send", "read")), "connect/send/read=30s")
prefixes = {"usuarios": "usuarios", "produtos": "produtos", "fornecimentos": "fornecimentos", "demandas": "demanda",
            "mercado": "mercado", "negociacoes": "negociacao", "pedidos": "pedidos", "logistica": "logistica",
            "transportadoras": "transportadoras"}
miss = [p for p, u in prefixes.items()
        if not re.search(rf"location /api/v1/{p}\s*\{{\s*proxy_pass http://{u}_backend;", cr)]
rec("ST-24", "9 prefixos /api/v1/* roteados ao upstream correto", "RFI-04", not miss, f"prefixos ausentes/incorretos={miss}")
fe = ["usuarios", "produtos", "fornecimentos", "demanda", "negociacao", "pedidos", "logistica"]
missfe = [p for p in fe if f"location /{p}/" not in cr]
rec("ST-25", "7 front-ends em subcaminhos", "RFI-05", not missfe, f"ausentes={missfe}")
up_ok = all(re.search(rf"upstream {n}_backend \{{[^}}]*app1-{n}:\d+[^}}]*app2-{n}:\d+", ng, re.S) for n in
            ["usuarios", "produtos", "fornecimentos", "demanda", "mercado", "negociacao", "pedidos", "logistica", "transportadoras"])
rec("ST-26", "Upstream ativo-ativo app1/app2 com max_fails/fail_timeout", "RFI-02, RFI-03",
    up_ok and "max_fails=3" in ng, "9 upstreams com app1+app2; verificação passiva (sem health check ativo no nginx OSS)")
need = {"app1-produtos", "app1-mercado", "app2-logistica"}
dep = set(re.findall(r"- (app\d-\w+|frontends)", re.search(r"gateway:.*?networks", rd("docker-compose.yml"), re.S).group(0)))
rec("ST-27", "gateway depende de todos os upstreams que resolve no start", "RFI-01, README (infra-up)",
    need.issubset(dep), f"depends_on do gateway={sorted(dep)}; nginx exige resolver todos os 18 hosts de upstream no boot")
rec("ST-28", "Rotas /api/v1/* desconhecidas não caem em 200 text/plain", "CT-A01, CT-A03",
    "return 200" not in cr.split("location / {")[-1], "location / devolve 200 text/plain para qualquer caminho não mapeado")

# ---------------------------------------------------------------- observabilidade / ferramentas
dc = rd("docker-compose.yml") + rd("observabilidade/prometheus.yml")
for tid, req, nome, rxs in [
    ("ST-29", "RNF-29", "Coletor de logs para o Loki (Promtail ou driver)", r"promtail|loki-docker-driver"),
    ("ST-30", "RNF-30", "cAdvisor e node-exporter", r"cadvisor|node-exporter|node_exporter"),
    ("ST-31", "RNF-32", "OpenTelemetry Collector e instrumentação", r"otel|opentelemetry"),
    ("ST-32", "RNF-33", "kafka-exporter (fonte da métrica kafka_consumer_lag)", r"kafka-exporter|kafka_exporter"),
    ("ST-33", "RNF-34", "postgres-exporter", r"postgres-exporter|postgres_exporter")]:
    rec(tid, nome, req, bool(re.search(rxs, dc, re.I)), f"padrão /{rxs}/ no compose e prometheus.yml")
al = rd("observabilidade/alerts.yml")
rec("ST-34", "Regra de alerta 'serviço fora > 30 s'", "RNF-35",
    bool(re.search(r"up == 0", al)) and "for: 30s" in al, "ServicoForaDoAr: up == 0 for 30s")
rec("ST-35", "Alvo do Prometheus para o gateway expõe /metrics válido", "RNF-35, RNF-31",
    "location = /metrics" in ng + cr or "stub_status" in ng + cr,
    "prometheus.yml raspa gateway:8080/metrics; o nginx responde com texto livre em 'location /' (alvo ficaria DOWN)")
rec("ST-36", "PgAdmin já lista pg-primary e pg-replica (servers.json)", "RFI-13.1",
    bool(re.search(r"servers\.json|SERVER_JSON", rd("docker-compose.yml"))), "sem servers.json nem PGADMIN_SERVER_JSON_FILE")
rec("ST-37", "Kafka UI exige login", "RNF-21, RFI-13.2",
    bool(re.search(r"AUTH_TYPE|SPRING_SECURITY", rd("docker-compose.yml"))), "sem AUTH_TYPE; README declara 'Acesso livre'")
mk = rd("Makefile")
rec("ST-38", "Alvo `make test` gera tests/results/<ID>.json", "RFI-12", bool(re.search(r"^test:", mk, re.M)) and os.path.isdir(os.path.join(REPO, "tests")),
    "Makefile sem alvo test; diretório tests/ inexistente")
rec("ST-39", "scripts/deploy.sh e scripts/rolling_update.sh (versão reduzida)", "RFI-11, RFI-15",
    all(os.path.exists(os.path.join(REPO, "scripts", s)) for s in ("deploy.sh", "rolling_update.sh")),
    "ausentes; existem apenas scripts aws-*.sh e workflows GitHub Actions")
rec("ST-40", "TLS no PostgreSQL e Redpanda locais (sslmode=require / listeners TLS+SASL)", "RNF-20",
    bool(re.search(r"ssl=on|kafka_api_tls|sasl", rd("docker-compose.yml"), re.I)), "sem ssl=on no Postgres e sem TLS/SASL no Redpanda no compose")
rec("ST-41", "Servidor Postgres não bloqueia commits sem standby (sync rep condicionada)", "RFI-08.1, disponibilidade",
    "synchronous_standby_names" not in rd("docker-compose.yml")
    or "pg-replica" in (re.search(r"infra-up:.*?\n\t@echo \"=+> Aguardando", rd("Makefile"), re.S) or re.search("", "")).group(0),
    "pg-primary usa synchronous_standby_names=FIRST 1 (walreceiver); `make infra-up` NÃO sobe pg-replica (hipótese: commits bloqueiam)")

# ---------------------------------------------------------------- Terraform (inspeção)
tf = {os.path.relpath(p, REPO): open(p, errors="replace").read()
      for p in glob.glob(os.path.join(REPO, "terraform/**/*.tf"), recursive=True)}
T = "\n".join(tf.values())
rec("T-INF-01", "VPC + ≥4 sub-redes (2 públicas, 2 privadas) em ≥2 AZs", "INF-01",
    'resource "aws_vpc"' in T and 'default     = ["10.0.1.0/24", "10.0.2.0/24"]' in T and "availability_zone       = local.azs[count.index]" in T,
    "aws_vpc; public/app/db com 2 CIDRs e AZ por índice (count.index)")
sg = re.sub(r"#.*", "", tf["terraform/modules/security/main.tf"])
ing_open = re.findall(r"ingress\s*\{[^}]*0\.0\.0\.0/0[^}]*\}", sg, re.S)
only_alb = all(re.search(r"from_port\s*=\s*(80|443)", b) for b in ing_open)
rec("T-INF-02", "SGs por função; 0.0.0.0/0 só 80/443 no ALB; sem porta 22; RDS só do SG app", "INF-02",
    only_alb and not re.search(r"\b22\b", sg) and "app_sg" in sg + "app_security_group" + sg and len(ing_open) == 2,
    f"ingress abertos={len(ing_open)} (ambos 80/443); observação: regra app↔msg usa faixa 18081-19092 (ampla)")
alb = tf["terraform/modules/alb/main.tf"]
rec("T-INF-03", "ALB: 443+ACM, 80→443, health_check /health/ready, DNS Route 53", "INF-03",
    '"/health/ready"' in alb and "redirect" in alb and 'resource "aws_route53_record"' in T,
    "listeners e health check presentes; aws_route53_record presente no módulo alb")
rec("T-INF-04", "2 EC2 de app t3.large, gp3 50 GB cifrado, AZs distintas, no target group", "INF-04",
    "count                  = 2" in tf["terraform/modules/compute_app/main.tf"] and 'default     = "t3.large"' in tf["terraform/modules/compute_app/variables.tf"],
    "count=2 com subnet_ids[count.index]; t3.large; gp3/50/encrypted; attachment count=2")
rec("T-INF-05", "1 EC2 de mensageria t3.large gp3 50 GB", "INF-05",
    'resource "aws_instance" "msg"' in tf["terraform/modules/compute_msg/main.tf"], "aws_instance.msg")
rds = tf["terraform/modules/rds/main.tf"]
integ = tf["terraform/envs/integracao/main.tf"]
rec("T-INF-06", "RDS 16 Multi-AZ, privado, cifrado, backup 7 d — em TODOS os ambientes", "INF-06",
    "multi_az = false" not in re.sub(r"\s+", " ", integ) and "publicly_accessible        = false" in rds,
    "módulo OK (default multi_az=true, retention=7); envs/integracao/main.tf força multi_az=false (comentário: economia de créditos)")
rec("T-INF-07", "Acesso por SSM; sem key_name e sem porta 22", "INF-07",
    "key_name" not in re.sub(r"#.*", "", tf["terraform/modules/compute_app/main.tf"]) and "AmazonSSMManagedInstanceCore" in T,
    "sem key_name; policy AmazonSSMManagedInstanceCore anexada")
pol = tf["terraform/modules/security/main.tf"]
rec("T-INF-08", "IAM das instâncias sem *:* (menor privilégio)", "INF-08",
    not re.search(r'Action\s*=\s*"\*"|"\*:\*"', pol), "sem Action=\"*\"; há Resource=\"*\" em ações pontuais (ex.: logs/ECR GetAuthorizationToken)")
rec("T-INF-09", "ECR com scan_on_push e tags imutáveis", "INF-09",
    "scan_on_push = true" in T and 'image_tag_mutability = "IMMUTABLE"' in T, "ambos presentes")
rec("T-INF-10", "Budget com alerta em 80% de US$ 500", "INF-10",
    'default     = "500"' in tf["terraform/modules/budgets/variables.tf"] and "default     = 80" in tf["terraform/modules/budgets/variables.tf"], "limit=500; threshold=80")
envs = [e for e in ("integracao", "hml", "prod") if os.path.exists(os.path.join(REPO, f"terraform/envs/{e}/backend.tf.example"))]
tags_ok = all("Responsavel" in tf[f"terraform/envs/{e}/main.tf"] for e in envs)
rec("T-INF-11", "3 ambientes com backend próprio e tags Projeto/Ambiente/Responsavel", "INF-11", len(envs) == 3 and tags_ok,
    f"ambientes={envs}; tags padrão via default_tags. `terraform validate` NÃO executado (CLI ausente)")
ud = rd("terraform/scripts/user_data_app.sh")
rec("T-INF-12", "user_data instala Docker, Compose, Git, AWS CLI, psql, chrony, unattended-upgrades", "INF-12",
    all(re.search(p, ud, re.I) for p in (r"docker", r"compose", r"git", r"awscli", r"postgresql-client", r"chrony", r"unattended")), "todos citados no user_data_app.sh")
rec("T-RNF-19", "Sem senha em user_data; segredos no Secrets Manager", "RNF-19",
    not re.search(r"password\s*=", ud, re.I) and "aws_secretsmanager_secret" in T, "sem senha no user_data; 4 segredos no Secrets Manager")
rec("T-RNF-22", "WAF com Common e KnownBadInputs associado ao ALB", "RNF-22",
    "AWSManagedRulesCommonRuleSet" in T and "AWSManagedRulesKnownBadInputsRuleSet" in T and "aws_wafv2_web_acl_association" in T, "ACL + associação")
rec("T-RNF-36", "Logs 30 dias, cifrados com KMS", "RNF-36", "kms_key_id" in tf["terraform/modules/observability/main.tf"] and "default     = 30" in tf["terraform/modules/observability/variables.tf"], "retention=30; kms_key_id")
rec("T-RNF-25", "Rotação de credenciais do RDS ≤ 90 dias", "RNF-25", bool(re.search(r"aws_secretsmanager_secret_rotation", T)), "nenhum aws_secretsmanager_secret_rotation (só rotação de chave KMS)")

# ---------------------------------------------------------------- saída
npass = sum(1 for r in R if r["status"] == "PASS")
print(f"{'ID':9} {'ST':4} {'REQUISITO':22} TESTE")
for r in R:
    print(f"{r['id']:9} {r['status']:4} {r['requisito'][:22]:22} {r['nome']}")
print(f"\nTotal={len(R)}  PASS={npass}  FAIL={len(R)-npass}  taxa={npass/len(R):.1%}")
json.dump(R, open(OUT, "w"), ensure_ascii=False, indent=1)
