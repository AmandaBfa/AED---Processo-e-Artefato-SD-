#!/bin/bash
exec > /mnt/d/qa-deps/integrado7.log 2>&1
q() { docker exec portal-b2b-pg-primary psql -U portal_admin -d portal_b2b -At -c "$1"; }
NET=$(docker network ls --format '{{.Name}}' | grep portal-net | head -1)
rod() { docker run --rm --network $NET -v /mnt/d/qa-deps/integ-run:/integ -e PYTHONPATH=/srv/negociacao -w /srv/negociacao negociacao-demo-popular python /integ/roteiro_integrado.py "$1" 2>&1 | tail -${2:-16} | cut -c1-230; }
echo "== direta (cenario novo)"; rod direta 3
echo "== leilao"; rod leilao 6
LID=$(python3 -c "import json;print(json.load(open('/mnt/d/qa-deps/integ-run/estado.json'))['leilao'])")
echo "== adiantando data_fim de $LID"
q "update negociacao.processo_negociacao set data_fim = now() + interval '3 seconds' where id='$LID'"
echo "== fechar"; rod fechar 18
echo FIM_FECHAR
