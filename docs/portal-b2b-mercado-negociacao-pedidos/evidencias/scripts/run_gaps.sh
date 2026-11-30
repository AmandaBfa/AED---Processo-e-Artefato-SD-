#!/bin/bash
# QA dupla 02: fecha NEG-CA-56 a 61 contra a stack real (Postgres, Redpanda, 2 replicas, gateway).
G=/mnt/d/qa-deps/gaps
exec > $G/run_gaps.log 2>&1
S="/mnt/c/Users/Igor/Documents/Tarefas/Sistemas Distribuídos/QA-B2B/repo/services/negociacao-service"
cd "$S" || exit 9
export NEGOCIACAO_HTTP_PORT=18126 NEGOCIACAO_CONSOLE_PORT=18096
P=negociacao-validacao
C="docker compose -p $P -f compose.demo.yml"
DB=$P-db-1; BR=$P-broker-1
RES=$G/resultados.txt; : > $RES
res() { echo "$1" | tee -a $RES; }
dbq() { docker exec $DB psql -U demo_admin -d portal_b2b -At -c "$1"; }
tok() { curl -s -X POST "http://127.0.0.1:18107/token?empresa=$1&escopo=${2:-BUYER}&minutos=120" | python3 -c 'import sys,json;print(json.load(sys.stdin)["access_token"])'; }
BASE=http://127.0.0.1:18126
msgs() { docker exec $BR timeout 20 rpk topic consume "$1" --offset start -f '%k|%d|%v\n' 2>/dev/null; }

echo "== subir stack"
$C down -v >/dev/null 2>&1
$C up -d db
for i in $(seq 1 90); do s=$(docker inspect $DB --format '{{.State.Health.Status}}' 2>/dev/null); [ "$s" = healthy ] && break; sleep 3; done
$C up -d --build gateway console || { res "FALHA subir stack"; exit 1; }
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)" = 200 ] && break; sleep 3; done
echo "ready=$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)"

echo "== CA-61 (roteiro do repositorio, copia LF)"
if bash /mnt/d/qa-deps/validar-operacao.sh "$S" > $G/ca61.log 2>&1; then res "NEG-CA-61 PASS $(grep -E 'indisponivel|restabelecido' $G/ca61.log | tr '\n' ';')"; else res "NEG-CA-61 FAIL $(tail -2 $G/ca61.log | tr '\n' ' ')"; fi
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)" = 200 ] && break; sleep 2; done

novo_leilao() { # id preco incremento intervalo
  dbq "insert into negociacao.processo_negociacao(id,modo,status,produto_id,data_inicio,data_fim,quantidade_total,valor_reserva,incremento_minimo,incremento_minimo_percentual,total_lances,compra_imediata,correlation_id,criado_em)
       values ('$1','LEILAO_DIRETO','ABERTO','prod-qa',now(),now()+interval '$4',20,$2,$3,0.04,0,false,'qa-$1',now());
       insert into negociacao.oferta_leilao values ('$1','of-a-$1','forn-a',10,100,1500,0.5882,1,'CONFIRMADA','ped-a-$1'),('$1','of-b-$1','forn-b',10,105,1050,0.4118,2,'CONFIRMADA','ped-b-$1');" >/dev/null
}

echo "== CA-56 (50 lances simultaneos, 2 replicas atras do gateway)"
L56=56000000-0000-4000-8000-000000000056
novo_leilao $L56 2550.00 1.00 "10 hours"
mkdir -p $G/tok56; for i in $(seq 0 49); do tok "qa-comprador-$i" > $G/tok56/$i; done
seq 0 49 | xargs -P 50 -I{} sh -c "curl -s -o /dev/null -w '%{http_code}\n' -X POST $BASE/api/v1/negociacoes/$L56/lances -H \"Authorization: Bearer \$(cat $G/tok56/{})\" -H 'Content-Type: application/json' -d '{\"valor\": '\$((2550+{}))'.00}'" > $G/ca56_status.txt
ST=$(sort $G/ca56_status.txt | uniq -c | tr '\n' ' ')
N201=$(grep -c '^201' $G/ca56_status.txt); BAD=$(grep -vc '^201\|^422' $G/ca56_status.txt)
SEQ=$(dbq "select count(*)=max(sequencia) and count(distinct sequencia)=count(*) from negociacao.lance where negociacao_id='$L56'")
INC=$(dbq "select coalesce(bool_and(valor>ant),true) from (select valor, lag(valor) over (order by sequencia) ant from negociacao.lance where negociacao_id='$L56') t where ant is not null")
MEL=$(dbq "select (select valor from negociacao.lance l where l.id=p.melhor_lance_id)=(select max(valor) from negociacao.lance where negociacao_id=p.id) from negociacao.processo_negociacao p where id='$L56'")
sleep 5
PUB=$(msgs lance_realizado | grep -c "^$L56|")
if [ "$BAD" = 0 ] && [ "$SEQ" = t ] && [ "$INC" = t ] && [ "$MEL" = t ] && [ "$PUB" = "$N201" ] && [ "$N201" -ge 1 ]; then R=PASS; else R=FAIL; fi
res "NEG-CA-56 $R status=[$ST] aceitos=$N201 sem5xx(outros=$BAD) seq_sem_buracos=$SEQ crescente=$INC melhor=$MEL publicados=$PUB"

echo "== CA-57a (encerramento ate 2 s apos dataFim, 2 replicas)"
L57A=57000000-0000-4000-8000-00000000057a
novo_leilao $L57A 2550.00 1.00 "25 seconds"
dbq "insert into negociacao.lance values ('57a00000-0000-4000-8000-000000000001','$L57A','qa-comp','qa-user',2600,null,1,now()); update negociacao.processo_negociacao set total_lances=1, melhor_lance_id='57a00000-0000-4000-8000-000000000001' where id='$L57A'" >/dev/null
FIMA=$(dbq "select (extract(epoch from data_fim)*1000)::bigint from negociacao.processo_negociacao where id='$L57A'")
sleep 35
LA=$(msgs negociacao_fechada | grep "^$L57A|"); CNTA=$(echo "$LA" | grep -c .); TSA=$(echo "$LA" | head -1 | cut -d'|' -f2)
DIFA=$((TSA-FIMA))
if [ "$CNTA" = 1 ] && [ "$DIFA" -le 2000 ] && [ "$DIFA" -ge -1000 ]; then R=PASS; else R=FAIL; fi
res "NEG-CA-57a $R mensagens=$CNTA atraso_ms=$DIFA"

echo "== CA-57b (replicas paradas antes de dataFim, sobem depois: ate 5 s)"
L57B=57000000-0000-4000-8000-00000000057b
novo_leilao $L57B 2550.00 1.00 "40 seconds"
dbq "insert into negociacao.lance values ('57b00000-0000-4000-8000-000000000001','$L57B','qa-comp','qa-user',2600,null,1,now()); update negociacao.processo_negociacao set total_lances=1, melhor_lance_id='57b00000-0000-4000-8000-000000000001' where id='$L57B'" >/dev/null
FIMB=$(dbq "select (extract(epoch from data_fim)*1000)::bigint from negociacao.processo_negociacao where id='$L57B'")
$C stop app1 app2 >/dev/null 2>&1
while [ $(date +%s%3N) -lt $((FIMB+3000)) ]; do sleep 1; done
SUBIU=$(date +%s%3N); $C start app1 app2 >/dev/null 2>&1
sleep 20
LB=$(msgs negociacao_fechada | grep "^$L57B|"); CNTB=$(echo "$LB" | grep -c .); TSB=$(echo "$LB" | head -1 | cut -d'|' -f2)
DIFB=$((TSB-SUBIU))
if [ "$CNTB" = 1 ] && [ "$DIFB" -le 5000 ]; then R=PASS; else R=FAIL; fi
res "NEG-CA-57b $R mensagens=$CNTB ate_fechar_apos_subir_ms=$DIFB"
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)" = 200 ] && break; sleep 2; done

echo "== CA-59 (outbox: publicacao travada, replica encerrada, outra assume)"
L59=59000000-0000-4000-8000-000000000059
novo_leilao $L59 2550.00 1.00 "10 hours"
T59=$(tok qa-comprador-59)
$C stop broker >/dev/null 2>&1
HTTP=$(curl -s -o /dev/null -w '%{http_code}' -X POST $BASE/api/v1/negociacoes/$L59/lances -H "Authorization: Bearer $T59" -H 'Content-Type: application/json' -d '{"valor": 2600.00}')
sleep 2
EV=$(dbq "select event_id from negociacao.outbox where topico='lance_realizado' and chave='$L59' order by sequencia desc limit 1")
PEND=$(dbq "select confirmado_em is null from negociacao.outbox where event_id='$EV'")
$C stop app1 >/dev/null 2>&1
$C start broker >/dev/null 2>&1
CONF=f; for i in $(seq 1 40); do CONF=$(dbq "select confirmado_em is not null from negociacao.outbox where event_id='$EV'"); [ "$CONF" = t ] && break; sleep 2; done
sleep 3
M59=$(msgs lance_realizado | grep "^$L59|"); CNT59=$(echo "$M59" | grep -c .); ID59=$(echo "$M59" | grep -c "$EV")
if [ "$HTTP" = 201 ] && [ "$PEND" = t ] && [ "$CONF" = t ] && [ "$CNT59" = 1 ] && [ "$ID59" = 1 ]; then R=PASS; else R=FAIL; fi
res "NEG-CA-59 $R lance_http=$HTTP pendente_com_broker_parado=$PEND confirmado_depois=$CONF copias_no_topico=$CNT59 com_eventId_gravado=$ID59"
$C start app1 >/dev/null 2>&1
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' $BASE/health/ready)" = 200 ] && break; sleep 2; done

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
dbq "insert into negociacao.processo_negociacao(id,modo,status,produto_id,data_inicio,data_fim,quantidade_total,valor_reserva,incremento_minimo,incremento_minimo_percentual,total_lances,compra_imediata,correlation_id,criado_em)
     select ('58000000-0000-4000-8000-'||lpad(g::text,12,'0'))::uuid,'LEILAO_DIRETO','ABERTO','prod-k6',now(),now()+interval '10 hours',20,2550.00,1.00,0.04,0,false,'k6-'||g,now() from generate_series(1,100) g;
     insert into negociacao.oferta_leilao select ('58000000-0000-4000-8000-'||lpad(g::text,12,'0'))::uuid,'of-a-'||g,'forn-a',10,100,1500,0.5882,1,'CONFIRMADA','ped-a-'||g from generate_series(1,100) g;
     insert into negociacao.oferta_leilao select ('58000000-0000-4000-8000-'||lpad(g::text,12,'0'))::uuid,'of-b-'||g,'forn-b',10,105,1050,0.4118,2,'CONFIRMADA','ped-b-'||g from generate_series(1,100) g;
     insert into negociacao.processo_negociacao(id,modo,status,produto_id,data_inicio,quantidade_total,comprador_id,fornecimento_id,fornecedor_id,quantidade,preco_oferta,preco_atual,vez,compra_imediata,expira_em,reserva_situacao,pedido_id,total_propostas,total_lances,correlation_id,criado_em)
     select ('59000000-0000-4000-8000-'||lpad(g::text,12,'0'))::uuid,'VENDA_DIRETA','ABERTO','prod-k6-d',now(),10,'k6-comprador-'||(g%20+1),'fo-'||g,'k6-fornecedor-'||(g%20+1),10,130,130,'BUYER',false,now()+interval '10 hours','CONFIRMADA','pd-'||g,0,0,'k6d-'||g,now() from generate_series(1,1000) g;" >/dev/null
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
