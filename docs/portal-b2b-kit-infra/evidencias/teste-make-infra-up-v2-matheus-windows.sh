#!/usr/bin/env bash
# Reteste do "make infra-up" (Makefile novo do kit) em cópia limpa e volumes vazios.
# Uso: teste-infra-up-v2.sh <dir-repo-QA> <dir-trabalho>
set -u
REPO="$1"; WORK="$2"; KIT="$WORK/kit"; LOG="$WORK/teste-infra-up-v2.log"
export COMPOSE_PROJECT_NAME=qa-reteste
mkdir -p "$WORK"; : > "$LOG"
log(){ printf '[%s] %s\n' "$(date +%H:%M:%S)" "$*" | tee -a "$LOG"; }
q(){ docker exec "${3:-portal-b2b-pg-primary}" psql -U "$PGU" -d "${2:-postgres}" -tAc "$1" 2>&1 | tr '\n' ' '; }
gw(){ log "gateway: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-gateway 2>&1)"
      log "  HTTP  8080/health -> $(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' --max-time 5 http://localhost:8080/health)"
      log "  HTTPS 8443/health -> $(curl -sk -o /dev/null -w '%{http_code}' --max-time 5 https://localhost:8443/health)"
      log "  erros emerg distintos:"; docker logs portal-b2b-gateway 2>&1 | grep -oE 'emerg\].*' | sed -E 's/^emerg\] [0-9]+#[0-9]+: //' | sort | uniq -c | tee -a "$LOG"; }

left=$(docker ps -a --format '{{.Names}}' | grep -E '^(portal-b2b-|portal_b2b_|app[12]-)' || true)
if [ -n "$left" ]; then log "ABORTADO: há contêineres do portal de outra execução:"; echo "$left" | tee -a "$LOG"; exit 1; fi

rm -rf "$KIT"; mkdir -p "$KIT"
git -C "$REPO" archive HEAD:repositorios-analisados/portal-b2b-kit-infra | tar -x -C "$KIT"
cd "$KIT"
log "kit: $(git -C "$REPO" show HEAD:repositorios-analisados/README.md | grep -oE 'kit-infra/tree/[0-9a-f]{7}' | cut -d/ -f3) | branch QA $(git -C "$REPO" rev-parse --short HEAD) | docker $(docker version --format '{{.Server.Version}}') | projeto $COMPOSE_PROJECT_NAME"

log "=== ETAPA 1: make env + make certs"
cp .env.example .env
PGU=$(grep -E '^POSTGRES_USER=' .env | cut -d= -f2); PGU=${PGU:-portal_admin}
log "usuário do banco no .env: $PGU"
bash ./scripts/gen_certs.sh >>"$LOG" 2>&1; log "  gen_certs.sh sem ajuste (como o Makefile roda) -> exit $?"
MSYS2_ARG_CONV_EXCL="/CN" bash ./scripts/gen_certs.sh --force >>"$LOG" 2>&1; log "  AJUSTE DE AMBIENTE (Git Bash no Windows converte -subj /CN=... em caminho): gen_certs.sh com MSYS2_ARG_CONV_EXCL=/CN -> exit $?"
cat > override-porta.yml <<'EOF'
services:
  pg-primary:
    ports: !override
      - "127.0.0.1:15432:5432"
EOF
log "AJUSTE DE AMBIENTE: porta do pg-primary no host 5432 -> 15432 (5432 ocupada por PostgreSQL instalado no Windows). Não afeta a rede interna do Compose."
export COMPOSE_FILE="docker-compose.yml${PATHSEP:-;}override-porta.yml"
log "AJUSTE DE AMBIENTE: imagens locais reconstruídas a partir do kit (equivale a um clone novo, sem imagem antiga em cache)"
docker compose build gateway frontends health-aggregator >>"$LOG" 2>&1; log "  build -> exit $?"

log "=== ETAPA 2: make infra-up (comandos do Makefile)"
SVCS="pg-primary pg-replica rp-0 rp-1 rp-2 redis health-aggregator gateway pgadmin kafka-ui uptime-kuma frontends"
log "\$ docker compose up -d $SVCS"
docker compose up -d $SVCS >>"$LOG" 2>&1; log "  -> exit $?"
sleep 12
bash ./scripts/init_topics.sh >>"$LOG" 2>&1; log "init_topics.sh -> exit $?"
sleep 30
log "contêineres:"; docker compose ps -a --format '{{.Name}}\t{{.State}}\t{{.Status}}' | tee -a "$LOG"

log "=== ETAPA 3: BANCO"
log "portal_b2b existe? $(q "select count(*) from pg_database where datname='portal_b2b'")"
log "sessões presas em SyncRep: $(q "select count(*) from pg_stat_activity where wait_event='SyncRep'")"
log "synchronous_standby_names = '$(q 'show synchronous_standby_names')' | synchronous_commit = $(q 'show synchronous_commit')"
log "pg_stat_replication (app/estado/sync_state): $(q "select coalesce(string_agg(application_name||'/'||state||'/'||sync_state, ', '),'nenhuma') from pg_stat_replication")"
log "réplica: $(docker inspect -f '{{.State.Status}} restarts={{.RestartCount}}' portal-b2b-pg-replica) | em recuperação (standby)? $(docker exec portal-b2b-pg-replica psql -U "$PGU" -d postgres -tAc 'select pg_is_in_recovery()' 2>&1)"
log "réplica (últimas 4 linhas):"; docker logs --tail 4 portal-b2b-pg-replica 2>&1 | tee -a "$LOG"
t0=$(date +%s)
timeout 20 docker exec portal-b2b-pg-primary psql -U "$PGU" -d portal_b2b -c "create table qa_reteste(x int); insert into qa_reteste values (42);" >>"$LOG" 2>&1
log "escrita no primário: exit $? em $(( $(date +%s)-t0 ))s"; sleep 3
log "valor replicado na réplica: $(docker exec portal-b2b-pg-replica psql -U "$PGU" -d portal_b2b -tAc 'select x from qa_reteste' 2>&1)"

log "=== ETAPA 4: GATEWAY no infra-up (sem os 18 serviços)"
gw

log "=== ETAPA 5: controle — make up (todos os serviços) e gateway recriado"
docker compose up -d >>"$LOG" 2>&1; log "  up -d -> exit $?"
sleep 60
docker compose up -d --force-recreate gateway >>"$LOG" 2>&1; sleep 25
gw
log "serviços app reiniciando: $(docker ps -a --filter name=app --format '{{.Names}} {{.Status}}' | grep -c Restarting)"
log "=== FIM"
