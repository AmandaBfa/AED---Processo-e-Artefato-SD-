#!/bin/bash
G=/mnt/d/qa-deps/gaps
exec > $G/run_57b.log 2>&1
S="/mnt/c/Users/Igor/Documents/Tarefas/Sistemas Distribuídos/QA-B2B/repo/services/negociacao-service"
cd "$S" || exit 9
export NEGOCIACAO_HTTP_PORT=18126 NEGOCIACAO_CONSOLE_PORT=18096
P=negociacao-validacao; C="docker compose -p $P -f compose.demo.yml"; DB=$P-db-1; BR=$P-broker-1
dbq() { docker exec $DB psql -U demo_admin -d portal_b2b -At -c "$1"; }
msgs() { docker exec $BR timeout 20 rpk topic consume "$1" --offset start -f '%k|%d|%v\n' 2>/dev/null; }
$C up -d gateway console >/dev/null 2>&1
for i in $(seq 1 60); do [ "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:18126/health/ready)" = 200 ] && break; sleep 2; done
echo "backlog inicial: $(dbq 'select count(*) from negociacao.outbox where confirmado_em is null')"
T0=$(date +%s%3N)
while [ "$(dbq 'select count(*) from negociacao.outbox where confirmado_em is null')" != 0 ]; do sleep 5; done
echo "backlog zerou em $(( ($(date +%s%3N)-T0)/1000 )) s"
ID=5d000000-0000-4000-8000-0000000057b3
dbq "insert into negociacao.processo_negociacao(id,modo,status,produto_id,data_inicio,data_fim,quantidade_total,valor_reserva,incremento_minimo,incremento_minimo_percentual,total_lances,compra_imediata,correlation_id,criado_em)
 values ('$ID','LEILAO_DIRETO','ABERTO','prod-qa',now(),now()+interval '40 seconds',20,2550,1,0.04,0,false,'qa-57b',now());
 insert into negociacao.oferta_leilao values ('$ID','of-a-57b','forn-a',10,100,1500,0.5882,1,'CONFIRMADA','pa'),('$ID','of-b-57b','forn-b',10,105,1050,0.4118,2,'CONFIRMADA','pb');
 insert into negociacao.lance values ('5d100000-0000-4000-8000-000000000001','$ID','qa-comp','qa-user',2600,null,1,now());
 update negociacao.processo_negociacao set total_lances=1, melhor_lance_id='5d100000-0000-4000-8000-000000000001' where id='$ID'" >/dev/null
FIM=$(dbq "select (extract(epoch from data_fim)*1000)::bigint from negociacao.processo_negociacao where id='$ID'")
echo "dataFim=$FIM agora=$(date +%s%3N)"
$C stop app1 app2 >/dev/null 2>&1
while [ $(date +%s%3N) -lt $((FIM+3000)) ]; do sleep 1; done
ST=$(dbq "select status from negociacao.processo_negociacao where id='$ID'")
SUBIU=$(date +%s%3N); $C start app1 app2 >/dev/null 2>&1
echo "status_antes_de_subir=$ST subiu=$SUBIU"
sleep 40
L=$(msgs negociacao_fechada | grep "^$ID|"); CNT=$(echo "$L" | grep -c .); TS=$(echo "$L" | head -1 | cut -d'|' -f2)
ST2=$(dbq "select status from negociacao.processo_negociacao where id='$ID'")
D=$((TS-SUBIU))
if [ "$CNT" = 1 ] && [ "$ST" = ABERTO ] && [ "$D" -ge 0 ] && [ "$D" -le 5000 ]; then R=PASS; else R=FAIL; fi
echo "NEG-CA-57b $R mensagens=$CNT status_antes=$ST status_depois=$ST2 ate_fechar_apos_subir_ms=$D"
echo FIM_57B
