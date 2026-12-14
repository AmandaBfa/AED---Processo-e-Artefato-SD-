#!/bin/bash
# Recria o banco do zero (PostgreSQL 17 em Docker) com as cópias atuais do BDSD e do kit da Infra,
# na ordem do deploy da AWS, carrega os dados fictícios do BDSD e gera:
#   $1/aplicacao.log  $1/tentativas.csv  $1/matriz.csv  $1/duplicidade.csv
# Sai com 3 se o Docker não estiver disponível (o teste fica "inconclusivo").
set -u
OUT=$1; RAIZ=$(cd "$(dirname "$0")/../.." && pwd); AQUI=$(cd "$(dirname "$0")" && pwd); C=qa-ca050
FONTES=${2:-$RAIZ/repositorios-analisados}  # pasta com BDSD/ e portal-b2b-kit-infra/
mkdir -p "$OUT"
docker info >/dev/null 2>&1 || { [ -n "${COLIMA_HOME:-}" ] && colima start >/dev/null 2>&1; }
docker info >/dev/null 2>&1 || exit 3
docker rm -f $C >/dev/null 2>&1
docker run -d --name $C -e POSTGRES_USER=portal_admin -e POSTGRES_PASSWORD=qa_admin -e POSTGRES_DB=portal_b2b postgres:17 >/dev/null || exit 3
for i in $(seq 60); do docker logs $C 2>&1 | grep -q "init process complete" && docker exec $C pg_isready -q -h 127.0.0.1 && break; sleep 2; done
docker exec $C mkdir -p /bdsd /kit
docker cp "$FONTES/BDSD/." $C:/bdsd
docker cp "$FONTES/portal-b2b-kit-infra/database" $C:/kit/
: > "$OUT/aplicacao.log"
bash "$AQUI/aplicar.sh" "$OUT/aplicacao.log" "$FONTES/BDSD" >/dev/null
docker exec $C psql -X -v ON_ERROR_STOP=1 -U portal_admin -d portal_b2b -q -f /bdsd/03_dados_demonstracao.sql >>"$OUT/aplicacao.log" 2>&1
echo "03_dados_demonstracao (BDSD) rc=$?" >> "$OUT/aplicacao.log"
C=$C bash "$AQUI/tentativas_rls.sh" > "$OUT/tentativas.csv"
docker cp "$AQUI/consulta-permissoes.sql" $C:/tmp/c.sql
docker exec $C psql -U portal_admin -d portal_b2b -f /tmp/c.sql > "$OUT/matriz.csv"
docker cp "$AQUI/duplicidade.sql" $C:/tmp/d.sql
docker exec $C psql -X -q -v ON_ERROR_STOP=1 -U portal_admin -d portal_b2b -f /tmp/d.sql > "$OUT/duplicidade.csv" || rm -f "$OUT/duplicidade.csv"
docker rm -f $C >/dev/null 2>&1
exit 0
