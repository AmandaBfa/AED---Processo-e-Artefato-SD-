#!/bin/bash
# Reproduz a ordem da AWS: roles (Infra) -> baseline + migrations (BDSD) -> permissões (Infra)
set -u
L=$1
P=(psql -X -v ON_ERROR_STOP=1 -U portal_admin -d portal_b2b)
ENVS=()
for s in usuarios produtos fornecimentos demanda mercado negociacao pedidos logistica transportadoras; do
  ENVS+=(-e "SVC_$(echo $s | tr a-z A-Z)_PASSWORD=qa_$s")
done
ENVS+=(-e POSTGRES_REPLICA_PASSWORD=qa_rep)
run(){ local nome=$1; shift; docker exec "$@" >>"$L" 2>&1; echo "$nome rc=$?" | tee -a "$L"; }
run "00_criar_roles (Infra)" "${ENVS[@]}" qa-ca050 "${P[@]}" -f /kit/database/permissions/00_criar_roles.sql
run "01_estrutura (BDSD)" qa-ca050 "${P[@]}" -f /bdsd/01_estrutura.sql
run "02_carga_perfis (BDSD)" qa-ca050 "${P[@]}" -f /bdsd/02_carga_perfis.sql
for f in $(ls "$2/migrations" | grep "\.sql$" | LC_ALL=C sort); do
  if grep -qi concurrently "$2/migrations/$f"; then o=(); else o=(--single-transaction); fi
  run "migrations/$f" qa-ca050 "${P[@]}" "${o[@]}" -f "/bdsd/migrations/$f"
done
run "01_roles_e_permissoes (Infra)" qa-ca050 "${P[@]}" -f /kit/database/permissions/01_roles_e_permissoes.sql
