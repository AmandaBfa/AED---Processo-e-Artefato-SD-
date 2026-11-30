#!/bin/bash
# QA dupla 02: fecha NEG-CA-56 a 61 contra a stack real (Postgres, Redpanda, 2 replicas, gateway).
G=/mnt/d/qa-deps/gaps
exec > $G/run_k6.log 2>&1
S="/mnt/c/Users/Igor/Documents/Tarefas/Sistemas Distribuídos/QA-B2B/repo/services/negociacao-service"
cd "$S" || exit 9
export NEGOCIACAO_HTTP_PORT=18126 NEGOCIACAO_CONSOLE_PORT=18096
P=negociacao-validacao
C="docker compose -p $P -f compose.demo.yml"
DB=$P-db-1; BR=$P-broker-1
RES=$G/resultados4.txt; : > $RES
res() { echo "$1" | tee -a $RES; }
dbq() { docker exec $DB psql -U demo_admin -d portal_b2b -At -c "$1"; }
tok() { curl -s -X POST "http://127.0.0.1:18107/token?empresa=$1&escopo=${2:-BUYER}&minutos=120" | python3 -c 'import sys,json;print(json.load(sys.stdin)["access_token"])'; }
BASE=http://127.0.0.1:18126
msgs() { docker exec $BR timeout 20 rpk topic consume "$1" --offset start -f '%k|%d|%v\n' 2>/dev/null; }

$C up -d gateway console >/dev/null 2>&1
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)" = 200 ] && break; sleep 2; done
echo "ready=$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)"
echo "== CA-60 (isolamento de roles)"
SQLAPP() { docker exec -e PGPASSWORD=negociacao_demo_app $DB psql -U svc_negociacao -d portal_b2b -At -c "$1" 2>&1; }
dbq "create schema if not exists pedidos; create table if not exists pedidos.pedido(id int primary key); insert into pedidos.pedido values (1) on conflict do nothing" >/dev/null
OKSEL=$(SQLAPP "select count(*)>=0 from negociacao.lance")
NEGSEL=$(SQLAPP "select * from pedidos.pedido" | head -1)
FKFORA=$(dbq "select count(*) from pg_constraint where contype='f' and connamespace='negociacao'::regnamespace and confrelid::regclass::text not like 'negociacao.%'")
echo "ok_select=$OKSEL negado=[$NEGSEL] fk_fora=$FKFORA"

echo "== k6 (CA-58) e conexoes (CA-60)"
if [ ! -x /mnt/d/qa-deps/k6/k6 ]; then mkdir -p /mnt/d/qa-deps/k6 && curl -sL https://github.com/grafana/k6/releases/download/v0.55.0/k6-v0.55.0-linux-amd64.tar.gz | tar -xz -C /mnt/d/qa-deps/k6 --strip-components=1; fi
/mnt/d/qa-deps/k6/k6 version
echo "negociacoes semeadas: $(dbq "select count(*) from negociacao.processo_negociacao where produto_id like 'prod-k6%'")"
: > $G/conexoes.txt
( while true; do dbq "select coalesce(client_addr::text,'x')||' '||count(*) from pg_stat_activity where usename='svc_negociacao' group by client_addr" >> $G/conexoes.txt; echo "--" >> $G/conexoes.txt; sleep 2; done ) &
SAMPLER=$!
/mnt/d/qa-deps/k6/k6 run --summary-export=$G/k6_summary.json /mnt/d/qa-deps/gaps/ca58.js > $G/k6.log 2>&1
K6RC=$?
kill $SAMPLER 2>/dev/null
tail -30 $G/k6.log
MAXC=$(grep -v '^--' $G/conexoes.txt | awk '{print $NF}' | sort -n | tail -1)
python3 - <<'PY' >> $RES
import json
d=json.load(open("/mnt/d/qa-deps/gaps/k6_summary.json"))["metrics"]
def p95(n):
    m=d.get(n,{}); return m.get("p(95)")
print("K6", "lance_p95_ms=",p95("http_req_duration{name:lance}"),"leitura_p95_ms=",p95("http_req_duration{name:leitura}"),"taxa_5xx=",d.get("erro_5xx",{}).get("value"))
PY
if [ "$K6RC" = 0 ]; then res "NEG-CA-58 PASS (thresholds do k6 atendidos; ver K6 acima)"; else res "NEG-CA-58 FAIL (k6 rc=$K6RC)"; fi
case "$OKSEL$NEGSEL" in *"permission denied"*|*"permissão negada"*|*"negada"*) NEGOU=sim;; *) NEGOU=nao;; esac
if [ "$OKSEL" = t ] && [ "$NEGOU" = sim ] && [ "$FKFORA" = 0 ] && [ -n "$MAXC" ] && [ "$MAXC" -le 5 ]; then R=PASS; else R=FAIL; fi
res "NEG-CA-60 $R select_proprio_schema=$OKSEL leitura_pedidos_negada=$NEGOU fk_fora_do_schema=$FKFORA max_conexoes_por_replica_durante_k6=$MAXC"
echo FIM_GAPS
