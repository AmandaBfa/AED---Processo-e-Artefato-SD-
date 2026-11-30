#!/usr/bin/env bash
# Sobe o Identity-Service LOCAL para os testes dinâmicos de QA, pelo caminho documentado
# no deploy.sh do grupo (infra + slot blue + seed-demo.sql), sem alterar o repositório.
# Uso: bash subir-ambiente-identity.sh <caminho-do-Identity-Service>
#      bash subir-ambiente-identity.sh <caminho> down   # derruba e apaga volumes
set -u
REPO=${1:?caminho do repositório}; ACAO=${2:-up}
cd "$REPO" || exit 1
if [ "$ACAO" = down ]; then
  docker compose -f docker-compose.yml stop identity-service-blue identity-service-green >/dev/null 2>&1
  docker compose -f docker-compose.yml rm -f identity-service-blue identity-service-green >/dev/null 2>&1
  docker compose -f docker-compose.infra.yml down -v
  exit 0
fi
docker network create identity-net >/dev/null 2>&1 || true
docker network create observability-net >/dev/null 2>&1 || true
docker compose -f docker-compose.infra.yml up -d --wait || exit 2
docker compose -f docker-compose.yml build identity-service-blue || exit 3
docker compose -f docker-compose.yml up -d --no-deps --wait identity-service-blue || { docker logs --tail 80 identity-service-blue; exit 4; }
docker exec -i identity-postgres psql -v ON_ERROR_STOP=1 -U identity -d identity < seed-demo.sql > /dev/null || exit 5
curl -fsS http://127.0.0.1:8081/health/ready && echo " <- pronto em http://127.0.0.1:8081"
