#!/usr/bin/env bash
# Uso: bash iniciar-portal.sh [--check]
# Inicializa a stack local de referência da Infraestrutura para o QA.
# O kit usa seu próprio DDL e as implementações de referência dos serviços.
# A integração dos repositórios individuais, incluindo o BDSD, depende
# dos contratos e das migrações acordados entre as equipes.

set -euo pipefail

case "${1:-}" in
  --help|-h)
    printf '%s\n' 'Uso: bash iniciar-portal.sh [--check]' \
      'Sem argumentos: inicia a stack local do kit de Infraestrutura.' \
      '--check: valida o Compose e lista os serviços sem iniciá-los.' \
      'A configuração usa o .env do kit, ou o .env.example se ele estiver ausente.'
    exit 0
    ;;
  ''|--check) ;;
  *) printf 'Opção desconhecida: %s\n' "$1" >&2; exit 2 ;;
esac
if (( $# > 1 )); then
  printf '%s\n' 'Uso: bash iniciar-portal.sh [--check]' >&2
  exit 2
fi

root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd -- "$root/repositorios-analisados/portal-b2b-kit-infra"

env_file=.env.example
if [[ -f .env ]]; then
  env_file=.env
fi
compose=(docker compose --env-file "$env_file" -f docker-compose.yml -f "$root/compose.qa-local.yml")

if ! docker compose version >/dev/null 2>&1; then
  printf '%s\n' 'Docker com o plugin Compose V2 é necessário.' >&2
  exit 1
fi

services="$("${compose[@]}" config --services)"
if [[ "${1:-}" == --check ]]; then
  printf '%s\n' "$services"
  exit 0
fi
if ! docker info --format '{{.ServerVersion}}' >/dev/null 2>&1; then
  printf '%s\n' 'Docker indisponível. Inicie o Docker Desktop ou o serviço Docker e tente novamente.' >&2
  exit 1
fi
if ! command -v curl >/dev/null; then
  printf '%s\n' 'curl é necessário para verificar o gateway.' >&2
  exit 1
fi

printf '%s\n' 'Subindo PostgreSQL, Redpanda e Redis...'
"${compose[@]}" up -d --wait --wait-timeout 120 pg-primary rp-0 rp-1 rp-2 redis

ready=false
for ((attempt = 1; attempt <= 60; attempt++)); do
  if "${compose[@]}" exec -T pg-primary pg_isready -h 127.0.0.1 >/dev/null 2>&1 &&
     "${compose[@]}" exec -T rp-0 rpk cluster health -X admin.hosts=rp-0:9644 2>/dev/null |
       grep -Ei 'Healthy:[[:space:]]+true' >/dev/null; then
    ready=true
    break
  fi
  sleep 2
done
if [[ "$ready" != true ]]; then
  printf '%s\n' 'PostgreSQL ou Redpanda não ficou pronto. Consulte os logs do kit.' >&2
  "${compose[@]}" ps
  exit 1
fi

# O PostgreSQL do kit não autoriza a réplica da rede do Compose por padrão.
"${compose[@]}" exec -T --user postgres pg-primary sh -ec '
  rule="host replication portal_admin samenet scram-sha-256"
  if ! grep -Fxq "$rule" "$PGDATA/pg_hba.conf"; then
    printf "\n%s\n" "$rule" >> "$PGDATA/pg_hba.conf"
    pg_ctl reload -D "$PGDATA"
  fi
'

printf '%s\n' 'Inicializando e conferindo os tópicos do kit...'
# Remove CRLF de checkouts do Windows antes de executar o script original.
sed 's/\r$//' scripts/init_topics.sh | bash
topics="$("${compose[@]}" exec -T rp-0 rpk topic list --brokers rp-0:9092 | awk '{ print $1 }')"
while IFS= read -r topic; do
  if ! grep -Fxq -- "$topic" <<< "$topics"; then
    printf 'Tópico ausente no Redpanda: %s\n' "$topic" >&2
    exit 1
  fi
done < <(awk -F '"' '/^[[:space:]]*"[^"]+"[[:space:]]*\r?$/ { print $2 }' scripts/init_topics.sh)

printf '%s\n' 'Subindo os microsserviços, a interface unificada de UX/UI e as ferramentas do kit...'
# O gateway resolve os nomes dos upstreams ao iniciar. Suba-o por último.
mapfile -t upstream_services <<< "$services"
for index in "${!upstream_services[@]}"; do
  if [[ "${upstream_services[index]}" == gateway ]]; then
    unset 'upstream_services[index]'
  fi
done
"${compose[@]}" up -d --build --wait --wait-timeout 180 "${upstream_services[@]}"
"${compose[@]}" up -d --build --wait --wait-timeout 90 gateway

url='http://localhost:8080'
if ! curl --fail --silent --show-error --max-time 5 --retry 10 \
    --retry-delay 2 --retry-connrefused "$url/health" >/dev/null; then
  "${compose[@]}" ps
  "${compose[@]}" logs --tail 30 gateway
  exit 1
fi
dashboard='http://127.0.0.1:4178/dashboard'
if ! curl --fail --silent --show-error --max-time 10 --noproxy 127.0.0.1 "$dashboard" >/dev/null; then
  "${compose[@]}" logs --tail 30 ux-ui
  exit 1
fi
"${compose[@]}" ps
printf 'Gateway do kit respondeu em %s/health\n' "$url"
printf 'Interface unificada de UX/UI disponível em %s\n' "$dashboard"
printf '%s\n' 'A interface de demonstração usa dados simulados. O backend do kit está disponível na porta 8080.'
