#!/usr/bin/env bash
# Reprodução independente do "make env + make infra-up" do kit da Infra numa cópia limpa.
# Uso: bash 2026-11-30-teste-make-infra-up-matheus.sh <raiz-do-repo> <arquivo-log>
set -u
REPO="$1"; LOG="$2"
WORK="$(mktemp -d /tmp/qa-infraup.XXXXXX)"
export COMPOSE_PROJECT_NAME=qa-infraup
exec > >(tee -a "$LOG") 2>&1
ts(){ echo; echo "===== [$(date '+%Y-%m-%d %H:%M:%S')] $* ====="; }
run(){ echo "+ $*"; "$@"; echo "(exit $?)"; }

ts "Ambiente"; sw_vers; uname -m; docker version --format 'Docker client {{.Client.Version}} / server {{.Server.Version}}'; docker compose version; docker context show
ts "Commit"; git -C "$REPO" log -1 --oneline; grep -i infraestrutura "$REPO/repositorios-analisados/README.md"
ts "Cópia limpa via git archive em $WORK"
git -C "$REPO" archive HEAD:repositorios-analisados/portal-b2b-kit-infra | tar -x -C "$WORK"; cd "$WORK"; ls
ts "make env (equivalente)"; cp .env.example .env && echo ".env criado"
ts "infra-up passo 1: docker compose up -d pg-primary rp-0 rp-1 rp-2 redis gateway pgadmin kafka-ui frontends"
run docker compose up -d pg-primary rp-0 rp-1 rp-2 redis gateway pgadmin kafka-ui frontends
ts "infra-up passo 2: sleep 10"; sleep 10
ts "infra-up passo 3: bash ./scripts/init_topics.sh"; run bash ./scripts/init_topics.sh
T0=$(date +%s)

collect(){
  ts "Coleta: $1"
  docker compose ps -a
  for c in $(docker compose ps -aq); do docker inspect -f '{{.Name}} status={{.State.Status}} restarts={{.RestartCount}} exit={{.State.ExitCode}} started={{.State.StartedAt}}' "$c"; done
  echo "--- gateway: linhas 'emerg'"; docker logs portal-b2b-gateway 2>&1 | grep -i emerg | sort | uniq -c
  echo "--- gateway: últimas 15 linhas"; docker logs --tail 15 portal-b2b-gateway 2>&1
  echo "--- GET /health"; curl -sS -m 5 -w '\nHTTP %{http_code}\n' http://localhost:8080/health
  P="docker exec portal-b2b-pg-primary psql -U ${PGUSER_QA:-postgres} -X -A"
  echo "--- portal_b2b existe?"; $P -d postgres -c "select datname from pg_database order by 1"
  echo "--- pg_stat_activity (há $(( $(date +%s)-T0 ))s desde o fim do infra-up)"; $P -d postgres -c "select pid,datname,usename,application_name,state,wait_event_type,wait_event,now()-query_start as dur,left(query,200) q from pg_stat_activity order by pid"
  $P -d postgres -c "show synchronous_standby_names" -c "show listen_addresses" -c "select count(*) from pg_stat_replication"
  echo "--- ps no pg-primary"; docker exec portal-b2b-pg-primary ps -eo pid,etime,args 2>&1 || docker top portal-b2b-pg-primary
}
sleep 30; collect "30s após infra-up"
echo "--- logs pg-primary (últimas 40)"; docker logs --tail 40 portal-b2b-pg-primary 2>&1

ts "Controle a: up -d pg-replica"; run docker compose up -d pg-replica; sleep 30
collect "30s após subir pg-replica"
echo "--- logs pg-replica"; docker logs --tail 40 portal-b2b-pg-replica 2>&1

ts "Controle b: docker compose up -d (make up)"; run docker compose up -d; sleep 30
collect "30s após docker compose up -d"

ts "Limpeza: docker compose down -v (projeto qa-infraup)"; run docker compose down -v
docker volume ls --filter label=com.docker.compose.project=qa-infraup
echo "Cópia em $WORK"
