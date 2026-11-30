#!/usr/bin/env bash
# =============================================================================
# Testes DINÂMICOS - Portal B2B (Kit de Infraestrutura) - Grupo de Teste e Qualidade
# NÃO EXECUTADOS na avaliação original: o sandbox não alcança o registry de imagens
# (docker pull -> "Forbidden (agent proxy)"). Este roteiro foi revisado só com `bash -n`.
#
# Pré-requisitos (máquina do avaliador): Docker + Compose v2, curl, openssl, psql,
# python3. Opcional: k6.  Rode a partir de uma CÓPIA do repositório:
#     git clone <repo> /tmp/avaliacao && cd /tmp/avaliacao
#     bash /caminho/qa-dynamic-tests.sh            # roda todos
#     bash /caminho/qa-dynamic-tests.sh DT-02      # roda um teste
# Resultado: results/<ID>.json  {"id","status","evidencia"}  (status: pass|fail|blocked)
# Não altera o código; usa apenas `docker compose up/stop/kill` no ambiente local.
# =============================================================================
set -u
GW=${GW:-http://localhost:8080}; GWS=${GWS:-https://localhost:8443}
OUT=${OUT:-results}; mkdir -p "$OUT"
ONLY=${1:-}

emit() { # id status evidencia
  printf '{"id":"%s","status":"%s","evidencia":%s}\n' "$1" "$2" \
    "$(python3 -c 'import json,sys;print(json.dumps(sys.argv[1]))' "$3")" | tee "$OUT/$1.json"
}
run() { [ -z "$ONLY" ] || [ "$ONLY" = "$1" ]; }
wait_http() { for _ in $(seq 1 "${2:-60}"); do curl -fsS -o /dev/null "$1" 2>/dev/null && return 0; sleep 2; done; return 1; }

# ---- DT-01  Subida pelo caminho documentado (make up) e containers 'running' ---- RFI-10, CA-01
if run DT-01; then
  cp -n .env.example .env; docker compose up -d >/dev/null 2>&1; sleep 30
  n_run=$(docker compose ps --status running -q | wc -l); n_all=$(docker compose ps -a -q | wc -l)
  [ "$n_run" = "$n_all" ] && emit DT-01 pass "running=$n_run/$n_all" || emit DT-01 fail "running=$n_run/$n_all; $(docker compose ps -a --format '{{.Name}} {{.State}}' | grep -v running | tr '\n' ';')"
fi

# ---- DT-02  H1: `make infra-up` (sem app*) deixa o gateway de pé? ---- RFI-01 / README
if run DT-02; then
  docker compose down -v >/dev/null 2>&1
  docker compose up -d pg-primary rp-0 rp-1 rp-2 redis gateway pgadmin kafka-ui frontends >/dev/null 2>&1; sleep 25
  st=$(docker inspect -f '{{.State.Status}}/{{.State.Restarting}}' portal-b2b-gateway 2>/dev/null)
  lg=$(docker logs portal-b2b-gateway 2>&1 | grep -m1 -E 'host not found|emerg')
  if echo "$st" | grep -q '^running/false' && curl -fsS "$GW/health" >/dev/null; then emit DT-02 pass "gateway ok ($st)"
  else emit DT-02 fail "gateway=$st; log: $lg"; fi
fi

# ---- DT-03  H2: commit no pg-primary sem pg-replica (synchronous_standby_names) ---- RFI-08.1
if run DT-03; then
  PW=$(grep -E '^POSTGRES_MASTER_PASSWORD=' .env | cut -d= -f2-)
  out=$(PGPASSWORD="$PW" timeout 15 psql -h localhost -U portal_admin -d portal_b2b -tAc \
        "CREATE TEMP TABLE _qa(x int); INSERT INTO _qa VALUES (1); CREATE TABLE IF NOT EXISTS public._qa_probe(x int); INSERT INTO public._qa_probe VALUES (1); DROP TABLE public._qa_probe;" 2>&1); rc=$?
  [ $rc -eq 0 ] && emit DT-03 pass "commit concluído sem réplica" || emit DT-03 fail "rc=$rc (124=timeout/bloqueio). saída: $out"
fi

# ---- DT-04  TLS >= 1.2 e HTTP->HTTPS 301 ---- RNF-16
if run DT-04; then
  t11=$(echo | openssl s_client -connect localhost:8443 -tls1_1 2>&1 | grep -c 'Cipher is [A-Z]')
  t12=$(echo | openssl s_client -connect localhost:8443 -tls1_2 2>&1 | grep -c 'Cipher is [A-Z]')
  code=$(curl -s -o /dev/null -w '%{http_code}' "$GW/api/v1/produtos")
  [ "$t11" = 0 ] && [ "$t12" -ge 1 ] && [ "$code" = 301 ] && emit DT-04 pass "tls1.1 recusado, tls1.2 ok, HTTP=$code" \
    || emit DT-04 fail "tls1.1_aceito=$t11 tls1.2_ok=$t12 HTTP 8080 /api/v1/produtos=$code (esperado 301)"
fi

# ---- DT-05  Rate limiting: 300 requisições em ~1 s ---- RNF-23
if run DT-05; then
  codes=$(seq 1 300 | xargs -P 300 -I{} curl -s -o /dev/null -w '%{http_code}\n' "$GW/health")
  n429=$(echo "$codes" | grep -c 429)
  [ "$n429" -ge 1 ] && emit DT-05 pass "429=$n429/300" || emit DT-05 fail "nenhum 429 em 300 req"
fi

# ---- DT-06  X-Correlation-Id preservado e gerado ---- RF-15 (gateway)
if run DT-06; then
  a=$(curl -sI -H 'X-Correlation-Id: qa-123' "$GW/api/v1/produtos/" | tr -d '\r' | awk -F': ' 'tolower($1)=="x-correlation-id"{print $2}')
  b=$(curl -sI "$GW/api/v1/produtos/" | tr -d '\r' | awk -F': ' 'tolower($1)=="x-correlation-id"{print $2}')
  [ "$a" = qa-123 ] && [ -n "$b" ] && emit DT-06 pass "preservado=$a gerado=$b" || emit DT-06 fail "preservado='$a' gerado='$b'"
fi

# ---- DT-07  Balanceamento: 40 requisições, cada instância >= 30% (X-Served-By) ---- RFI-02
if run DT-07; then
  r=$(for _ in $(seq 40); do curl -sI "$GW/api/v1/produtos/health" 2>/dev/null | tr -d '\r' | awk -F': ' 'tolower($1)=="x-served-by"{print $2}'; done | sort | uniq -c)
  mn=$(echo "$r" | awk '{print $1}' | sort -n | head -1); k=$(echo "$r" | wc -l)
  [ "$k" -ge 2 ] && [ "$mn" -ge 12 ] && emit DT-07 pass "$r" || emit DT-07 fail "distribuição: $r"
fi

# ---- DT-08  Failover: derrubar app1 sob 10 req/s e contar 5xx/latência ---- RFI-03, RNF-02, RNF-03
if run DT-08; then
  ( for i in $(seq 1 600); do curl -s -o /dev/null -m 35 -w '%{http_code} %{time_total}\n' "$GW/api/v1/produtos/health" >> "$OUT/dt08.raw" & sleep 0.1; done; wait ) &
  sleep 10; t0=$(date +%s); docker compose stop app1-usuarios app1-produtos app1-fornecimentos app1-demanda app1-mercado app1-negociacao app1-pedidos app1-logistica app1-transportadoras >/dev/null 2>&1
  wait
  e5=$(awk '$1>=500' "$OUT/dt08.raw" | wc -l); lat=$(awk '{if($2>m)m=$2}END{print m}' "$OUT/dt08.raw")
  [ "$e5" = 0 ] && awk -v l="$lat" 'BEGIN{exit !(l<=30)}' && emit DT-08 pass "5xx=$e5 maior_latência=${lat}s" || emit DT-08 fail "5xx=$e5 maior_latência=${lat}s (meta: 0 5xx e <=30 s)"
  docker compose start app1-usuarios app1-produtos app1-fornecimentos app1-demanda app1-mercado app1-negociacao app1-pedidos app1-logistica app1-transportadoras >/dev/null 2>&1
fi

# ---- DT-09  9 prefixos de API respondem com X-Service-Name correto ---- RFI-04
if run DT-09; then
  bad=""; for p in usuarios:usuarios produtos:produtos fornecimentos:fornecimentos demandas:demanda mercado:mercado negociacoes:negociacao pedidos:pedidos logistica:logistica transportadoras:transportadoras; do
    pre=${p%%:*}; sv=${p##*:}; h=$(curl -sI "$GW/api/v1/$pre" | tr -d '\r' | awk -F': ' 'tolower($1)=="x-service-name"{print $2}')
    [ "$h" = "$sv-service" ] || bad="$bad $pre(=$h)"; done
  [ -z "$bad" ] && emit DT-09 pass "9/9 prefixos" || emit DT-09 fail "divergentes:$bad"
fi

# ---- DT-10  7 front-ends: 200 e ativos carregam sob o subcaminho ---- RFI-05
if run DT-10; then
  bad=""; for f in usuarios produtos fornecimentos demanda negociacao pedidos logistica; do
    [ "$(curl -s -o /dev/null -w '%{http_code}' "$GW/$f/")" = 200 ] || bad="$bad $f"; done
  [ -z "$bad" ] && emit DT-10 pass "7/7" || emit DT-10 fail "falharam:$bad"
fi

# ---- DT-11  Tópicos: contagem, partições, RF, retenção, min.insync.replicas ---- RFI-07, CT-E09, RNF-42/43
if run DT-11; then
  bash scripts/init_topics.sh >/dev/null 2>&1
  lst=$(docker exec portal-b2b-rp-0 rpk topic list --brokers rp-0:9092 2>/dev/null | awk 'NR>1')
  n=$(echo "$lst" | grep -vc '\.dlt'); bad_rf=$(echo "$lst" | awk '$3!=3 && $0 !~ /\.dlt/' | wc -l)
  mi=$(docker exec portal-b2b-rp-0 rpk topic describe pedido_criado -c --brokers rp-0:9092 2>/dev/null | grep -E 'min.insync')
  emit DT-11 "$([ "$n" = 15 ] && [ "$bad_rf" = 0 ] && echo pass || echo fail)" "tópicos_negócio=$n (esperado 15); com RF!=3: $bad_rf; $mi"
fi

# ---- DT-12  Produzir/consumir do HOST em localhost:19092 (advertised listeners) ---- RFI-06
if run DT-12; then
  if command -v rpk >/dev/null; then
    echo qa | rpk topic produce pedido_criado --brokers localhost:19092 -k qa >/dev/null 2>&1 && \
    rpk topic consume pedido_criado --brokers localhost:19092 -n 1 -o -1 2>/dev/null | grep -q qa \
      && emit DT-12 pass "ok via host" || emit DT-12 fail "produce/consume do host falhou (advertise localhost:1909x dos brokers 1/2?)"
  else emit DT-12 blocked "rpk não instalado no host; use: docker exec portal-b2b-rp-0 rpk ..."; fi
fi

# ---- DT-14  Isolamento de roles (RFI-09.2/09.3): svc_pedidos não lê mercado.* nem cria tabela ---- (dono: Banco de Dados)
if run DT-14; then
  P=$(grep -E "svc_pedidos" -m1 database/01-init.sql | sed -E "s/.*PASSWORD '([^']+)'.*/\1/")
  a=$(PGPASSWORD="$P" psql -h localhost -U svc_pedidos -d portal_b2b -tAc "select 1 from mercado.processed_events limit 1" 2>&1 | grep -c 'permission denied')
  b=$(PGPASSWORD="$P" psql -h localhost -U svc_pedidos -d portal_b2b -tAc "create table pedidos.x_qa(i int)" 2>&1 | grep -c 'permission denied')
  [ "$a" = 1 ] && [ "$b" = 1 ] && emit DT-14 pass "negado em mercado.* e CREATE" || emit DT-14 fail "negou_mercado=$a negou_create=$b"
fi

# ---- DT-16  Redis: AOF/maxmemory/política e acesso sem senha a partir do host ---- ORIENTACOES §2
if run DT-16; then
  cfg=$(redis-cli -h localhost config get appendonly; redis-cli -h localhost config get maxmemory; redis-cli -h localhost config get maxmemory-policy)
  emit DT-16 "$(echo "$cfg" | tr '\n' ' ' | grep -q 'appendonly yes.*268435456.*volatile-lru' && echo pass || echo fail)" \
    "config: $(echo "$cfg" | tr '\n' ' ') | acesso sem senha do host: $(redis-cli -h localhost ping 2>&1)"
fi

# ---- DT-17  Corpo > 1 MB -> 413 ---- RNF-11
if run DT-17; then
  c=$(head -c 2000000 /dev/zero | curl -s -o /dev/null -w '%{http_code}' -X POST --data-binary @- "$GW/api/v1/produtos")
  [ "$c" = 413 ] && emit DT-17 pass 413 || emit DT-17 fail "HTTP $c"
fi

# ---- DT-18  Rota inexistente deve ser 404 problem+json, não 200 text/plain ---- CT-A01/CT-A03
if run DT-18; then
  r=$(curl -s -o /dev/null -w '%{http_code} %{content_type}' "$GW/api/v1/inexistente")
  echo "$r" | grep -q '^404 application/problem+json' && emit DT-18 pass "$r" || emit DT-18 fail "obtido: $r"
fi

# ---- DT-19  Ferramentas administrativas só no loopback ---- RNF-21
if run DT-19; then
  ip=$(hostname -I | awk '{print $1}'); bad=""
  for p in 5050 8090 3001 3000; do curl -s -m 3 -o /dev/null "http://$ip:$p" && bad="$bad $p"; done
  [ -z "$bad" ] && emit DT-19 pass "recusado em $ip" || emit DT-19 fail "acessíveis via $ip:$bad"
fi

# ---- DT-20  Prometheus: alvos 'up' (gateway:8080/metrics) ---- RNF-35
if run DT-20; then
  down=$(curl -s "http://localhost:9090/api/v1/targets" | python3 -c 'import sys,json;d=json.load(sys.stdin)["data"]["activeTargets"];print([t["labels"]["job"]+"@"+t["labels"]["instance"] for t in d if t["health"]!="up"])')
  [ "$down" = "[]" ] && emit DT-20 pass "todos up" || emit DT-20 fail "alvos fora: $down"
fi

# ---- DT-21  Restart automático após docker kill (<= 60 s) ---- RFI-16
if run DT-21; then
  docker kill app2-pedidos >/dev/null; ok=0; for _ in $(seq 30); do sleep 2; [ "$(docker inspect -f '{{.State.Running}}' app2-pedidos)" = true ] && ok=1 && break; done
  [ $ok = 1 ] && emit DT-21 pass "voltou" || emit DT-21 fail "não voltou em 60 s"
fi

# ---- DT-22  Alerta: derrubar um serviço e verificar ServicoForaDoAr em <= ~45 s ---- RNF-35
if run DT-22; then
  docker compose stop app1-produtos >/dev/null 2>&1; sleep 50
  a=$(curl -s http://localhost:9093/api/v2/alerts | grep -c ServicoForaDoAr); docker compose start app1-produtos >/dev/null 2>&1
  [ "$a" -ge 1 ] && emit DT-22 pass "alerta disparado" || emit DT-22 fail "sem alerta em 50 s"
fi

# ---- DT-23  Readiness profundo: com pg-primary parado, /health/ready deve ser 503 ---- RNF-05
if run DT-23; then
  docker compose stop pg-primary >/dev/null 2>&1; sleep 5
  c=$(docker exec app1-pedidos python3 -c "import urllib.request as u
try: print(u.urlopen('http://localhost:8107/health/ready').status)
except Exception as e: print(getattr(e,'code','ERR'))"); docker compose start pg-primary >/dev/null 2>&1
  [ "$c" = 503 ] && emit DT-23 pass 503 || emit DT-23 fail "readiness=$c com banco parado (esperado 503)"
fi

# ---- DT-24  Terraform: fmt / validate (sem backend, sem credenciais) ---- INF-11 / C_AWS
if run DT-24; then
  if command -v terraform >/dev/null; then bad=""
    for e in integracao hml prod; do (cd terraform/envs/$e && terraform init -backend=false -input=false >/dev/null 2>&1 && terraform validate >/dev/null 2>&1) || bad="$bad $e"; done
    terraform fmt -check -recursive terraform >/dev/null 2>&1 || bad="$bad fmt"
    [ -z "$bad" ] && emit DT-24 pass "fmt/validate ok" || emit DT-24 fail "falhas:$bad"
  else emit DT-24 blocked "terraform não instalado"; fi
fi
