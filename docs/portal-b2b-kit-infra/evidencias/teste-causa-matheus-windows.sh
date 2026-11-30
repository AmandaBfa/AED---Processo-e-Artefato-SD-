#!/usr/bin/env bash
# Testes de causa da issue "make infra-up não sobe numa máquina nova".
# Muda UMA coisa por vez numa cópia limpa do kit (volumes vazios, projeto qa-causa).
# Uso: teste-causa.sh <dir-repo-QA> <dir-trabalho>
set -u
REPO="$1"; WORK="$2"; KIT="$WORK/kit"; LOG="$WORK/teste-causa.log"
export COMPOSE_PROJECT_NAME=qa-causa
INFRA="pg-primary rp-0 rp-1 rp-2 redis gateway pgadmin kafka-ui frontends"
mkdir -p "$WORK"; : > "$LOG"
log(){ printf '[%s] %s\n' "$(date +%H:%M:%S)" "$*" | tee -a "$LOG"; }
q(){ docker exec portal-b2b-pg-primary psql -U portal_admin -d "${2:-postgres}" -tAc "$1" 2>&1 | tr '\n' ' '; }
gw(){ log "gateway: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-gateway 2>&1) | /health -> $(curl -s -o /dev/null -w '%{http_code}' --max-time 5 http://localhost:8080/health)"
      log "erros emerg distintos (desde a última recriação):"; docker logs portal-b2b-gateway 2>&1 | grep -oE 'emerg\].*' | sed 's/^emerg\] [0-9]*#[0-9]*: //' | sort | uniq -c | tee -a "$LOG"; }
waitdb(){ for i in $(seq 1 40); do docker exec portal-b2b-pg-primary pg_isready -h 127.0.0.1 >/dev/null 2>&1 && return 0; sleep 3; done; return 1; }

left=$(docker ps -a --format '{{.Names}}' | grep -E '^(portal-b2b-|portal_b2b_|app[12]-)' || true)
if [ -n "$left" ]; then log "ABORTADO: existem contêineres do portal de outra execução. Rode 'docker compose down' (sem -v) antes:"; echo "$left" | tee -a "$LOG"; exit 1; fi

rm -rf "$KIT"; mkdir -p "$KIT"
git -C "$REPO" archive HEAD:repositorios-analisados/portal-b2b-kit-infra | tar -x -C "$KIT"
cd "$KIT"; cp .env.example .env
log "kit: $(git -C "$REPO" log -1 --format=%h -- repositorios-analisados/portal-b2b-kit-infra) | docker $(docker version --format '{{.Server.Version}}') | projeto $COMPOSE_PROJECT_NAME"

# Override A: mesmo comando do compose, SEM a linha synchronous_standby_names (única diferença).
cat > override-sem-sync.yml <<'EOF'
services:
  pg-primary:
    command: [postgres, -c, wal_level=replica, -c, max_wal_senders=10, -c, max_replication_slots=10]
EOF
# Override B: só monta o common_routes.conf no gateway (única diferença).
cat > override-common-routes.yml <<'EOF'
services:
  gateway:
    volumes:
      - ./gateway/common_routes.conf:/etc/nginx/common_routes.conf:ro
EOF
log "diff do override A em relação ao compose original: remove '-c synchronous_standby_names=FIRST 1 (walreceiver)'"

log "=== TESTE A: infra-up com volume vazio, SEM a replicação síncrona"
docker compose -f docker-compose.yml -f override-sem-sync.yml up -d $INFRA >>"$LOG" 2>&1
if waitdb; then log "pg-primary aceitando conexões TCP"; else log "pg-primary NÃO ficou pronto"; fi
log "banco portal_b2b existe? $(q "select count(*) from pg_database where datname='portal_b2b'")"
log "schemas criados pelo 01-init.sql: $(q "select count(*) from pg_namespace where nspname not like 'pg_%' and nspname not in ('information_schema','public')" portal_b2b)"
log "sessões presas em SyncRep: $(q "select count(*) from pg_stat_activity where wait_event='SyncRep'")"
log "fim da inicialização no log do postgres: $(docker logs portal-b2b-pg-primary 2>&1 | grep -c 'PostgreSQL init process complete') ocorrência(s) de 'PostgreSQL init process complete'"

log "=== TESTE C: gateway no infra-up (banco OK, common_routes montado) — sobra só a falta dos serviços?"
docker compose -f docker-compose.yml -f override-sem-sync.yml -f override-common-routes.yml up -d --force-recreate gateway >>"$LOG" 2>&1
sleep 20; gw

log "=== TESTE B0 (linha de base): todos os serviços no ar, SEM common_routes montado"
docker compose -f docker-compose.yml -f override-sem-sync.yml up -d >>"$LOG" 2>&1
docker compose -f docker-compose.yml -f override-sem-sync.yml up -d --force-recreate gateway >>"$LOG" 2>&1
sleep 40; gw
log "serviços app reiniciando: $(docker ps -a --filter name=app --format '{{.Names}} {{.Status}}' | grep -c Restarting)"

log "=== TESTE B: todos os serviços no ar, COM common_routes montado (única diferença em relação ao B0)"
docker compose -f docker-compose.yml -f override-sem-sync.yml -f override-common-routes.yml up -d --force-recreate gateway >>"$LOG" 2>&1
sleep 20; gw

log "=== TESTE D: religar a replicação síncrona ORIGINAL reaproveitando o volume já inicializado"
docker compose -f docker-compose.yml -f override-common-routes.yml up -d --force-recreate pg-primary >>"$LOG" 2>&1
waitdb && log "pg-primary subiu com a config original" || log "pg-primary NÃO subiu"
log "synchronous_standby_names = $(q 'show synchronous_standby_names')"
docker compose -f docker-compose.yml -f override-common-routes.yml up -d pg-replica >>"$LOG" 2>&1
sleep 40
log "réplica: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-pg-replica)"
log "réplica (últimas 6 linhas do log):"; docker logs --tail 6 portal-b2b-pg-replica 2>&1 | tee -a "$LOG"
log "primário, linhas com pg_hba/replication:"; docker logs portal-b2b-pg-primary 2>&1 | grep -iE 'pg_hba|replication' | tail -4 | tee -a "$LOG"
log "pg_stat_replication: $(q "select coalesce(string_agg(application_name||'/'||state||'/'||sync_state, ', '),'nenhuma') from pg_stat_replication")"
t0=$(date +%s)
timeout 20 docker exec portal-b2b-pg-primary psql -U portal_admin -d portal_b2b -c "create table qa_causa(x int); insert into qa_causa values (1);" >>"$LOG" 2>&1
rc=$?; log "escrita no primário: exit $rc em $(( $(date +%s)-t0 ))s (124 = travou esperando réplica)"

log "=== FIM"
