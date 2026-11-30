#!/usr/bin/env bash
# Teste da issue "make infra-up não sobe sozinho" em clone limpo do kit (volumes zerados).
# Uso: teste-infra-up.sh <dir-repo-QA> <dir-trabalho>
set -u
REPO="$1"; WORK="$2"
LOG="$WORK/teste-infra-up.log"
KIT="$WORK/kit"
export COMPOSE_PROJECT_NAME=qa-infraup
SVCS="pg-primary rp-0 rp-1 rp-2 redis gateway pgadmin kafka-ui frontends"

mkdir -p "$WORK"; : > "$LOG"
log(){ printf '[%s] %s\n' "$(date +%H:%M:%S)" "$*" | tee -a "$LOG"; }
run(){ log "\$ $*"; "$@" >>"$LOG" 2>&1; local rc=$?; log "  -> exit $rc"; return $rc; }
sql(){ docker exec portal-b2b-pg-primary psql -U portal_admin -d portal_b2b -tAc "$1" 2>&1; }

log "=== ETAPA 0: ambiente"
log "kit = $(git -C "$REPO" log -1 --format=%h -- repositorios-analisados/portal-b2b-kit-infra) (cópia em repositorios-analisados), docker $(docker version --format '{{.Server.Version}}')"

log "=== ETAPA 1: clone limpo (git archive, sem .env, volumes novos no projeto $COMPOSE_PROJECT_NAME)"
rm -rf "$KIT"; mkdir -p "$KIT"
git -C "$REPO" archive HEAD:repositorios-analisados/portal-b2b-kit-infra | tar -x -C "$KIT"
cd "$KIT"
log "make env  ->  cp .env.example .env"; cp .env.example .env

log "=== ETAPA 2: make infra-up (mesmo comando do Makefile)"
run docker compose up -d $SVCS
log "sleep 10 (igual ao Makefile)"; sleep 10
log "Contêineres criados pelo infra-up:"
docker compose ps -a --format '{{.Name}}\t{{.State}}\t{{.Status}}' | tee -a "$LOG"
run bash ./scripts/init_topics.sh

log "=== ETAPA 3: diagnóstico do GATEWAY (espera 20s para ver se estabiliza)"
sleep 20
log "estado: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}} exit={{.State.ExitCode}}' portal-b2b-gateway)"
log "logs do gateway (últimas 15 linhas):"; docker logs --tail 15 portal-b2b-gateway 2>&1 | tee -a "$LOG"
log "GET http://localhost:8080/health -> $(curl -s -o /dev/null -w '%{http_code}' --max-time 5 http://localhost:8080/health)"

log "=== ETAPA 4: diagnóstico do BANCO sem réplica"
log "synchronous_standby_names = $(sql 'show synchronous_standby_names')"
log "réplicas conectadas (pg_stat_replication) = $(sql 'select count(*) from pg_stat_replication')"
log "leitura simples: $(timeout 10 docker exec portal-b2b-pg-primary psql -U portal_admin -d portal_b2b -tAc 'select 1' 2>&1)"
log "escrita: CREATE TABLE + INSERT com limite de 20s..."
t0=$(date +%s)
timeout 20 docker exec portal-b2b-pg-primary psql -U portal_admin -d portal_b2b -c "create table if not exists qa_teste(x int); insert into qa_teste values (1);" >>"$LOG" 2>&1
rc=$?; log "  -> exit $rc em $(( $(date +%s)-t0 ))s (124 = travou e foi cortada pelo timeout)"
log "sessões esperando réplica (wait_event SyncRep):"
sql "select pid, wait_event, left(query,60) from pg_stat_activity where wait_event='SyncRep'" | tee -a "$LOG"

log "=== ETAPA 5: controle — subir a pg-replica manualmente e ver se destrava"
run docker compose up -d pg-replica
sleep 30
log "estado da réplica: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-pg-replica)"
log "logs da réplica (últimas 15 linhas):"; docker logs --tail 15 portal-b2b-pg-replica 2>&1 | tee -a "$LOG"
log "logs do primário com 'replication' / 'pg_hba':"; docker logs portal-b2b-pg-primary 2>&1 | grep -iE 'pg_hba|replication' | tail -5 | tee -a "$LOG"
log "réplicas conectadas agora = $(sql 'select count(*) from pg_stat_replication')"
log "sessões ainda em SyncRep = $(sql "select count(*) from pg_stat_activity where wait_event='SyncRep'")"

log "=== ETAPA 6: controle — gateway depois de subir os 18 serviços (make up)"
run docker compose up -d
sleep 25
log "estado: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-gateway)"
log "GET http://localhost:8080/health -> $(curl -s -o /dev/null -w '%{http_code}' --max-time 5 http://localhost:8080/health)"
log "réplicas conectadas = $(sql 'select count(*) from pg_stat_replication')"
log "=== FIM. Log em $LOG"
