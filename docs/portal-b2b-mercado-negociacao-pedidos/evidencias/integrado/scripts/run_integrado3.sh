#!/bin/bash
exec > /mnt/d/qa-deps/integrado5.log 2>&1
K=/mnt/d/qa-deps/repo-qa/repositorios-analisados/portal-b2b-kit-infra
R="/mnt/c/Users/Igor/Documents/Tarefas/Sistemas Distribuídos/QA-B2B/repo/services"
cd "$K" || exit 9
C=(docker compose -p portal-b2b-kit-infra --env-file /mnt/d/qa-deps/kit-real.env -f docker-compose.yml -f /mnt/d/qa-deps/repo-qa/compose.qa-local.yml -f "$R/mercado-service/compose.mercado.yml" -f "$R/negociacao-service/compose.negociacao.yml" -f "$R/pedidos-service/compose.pedidos.yml" -f /mnt/d/qa-deps/identity-teste.yml)
echo "== topicos faltantes"
existentes=$(docker exec portal-b2b-rp-0 rpk topic list 2>/dev/null | awk 'NR>1{print $1}')
for t in pedido_temporario_solicitado reserva_estoque_recusada produto_atualizado entrega_concluida frete_indisponivel rastreio_atualizado relogio_ajustado fornecimento_atualizado demanda_criada demanda_cancelada demanda_recorrente_gerada estoque_atualizado fornecimento_criado produto_cadastrado pedido_criado pedido_atualizado negociacao_fechada leilao_iniciado modo_negociacao_definido lance_realizado produto_excluido; do
  echo "$existentes" | grep -qx "$t" || { echo "criando $t"; docker exec portal-b2b-rp-0 rpk topic create "$t" -p 3 -r 3 2>&1 | tail -1; }
done
echo "== recriando replicas reais (cluster estavel)"
"${C[@]}" up -d --force-recreate app1-mercado app2-mercado app1-negociacao app2-negociacao app1-pedidos app2-pedidos 2>&1 | tail -3
for i in $(seq 1 30); do
  ok=0
  for c in app1-mercado app2-mercado app1-negociacao app2-negociacao app1-pedidos app2-pedidos; do
    p=8105; [[ $c == *negociacao* ]] && p=8106; [[ $c == *pedidos* ]] && p=8107
    s=$(docker exec $c python -c "import urllib.request
try: print(urllib.request.urlopen('http://127.0.0.1:$p/health/ready',timeout=3).status)
except Exception as e: print(getattr(e,'code',e))" 2>&1 | tail -1)
    [ "$s" = 200 ] && ok=$((ok+1))
  done
  echo "prontas: $ok/6"; [ $ok = 6 ] && break; sleep 5
done
NET=$(docker network ls --format '{{.Name}}' | grep portal-net | head -1)
for f in direta leilao fechar recusada leilao-recusa leilao-sem-lance; do
  echo "== roteiro $f"
  docker run --rm --network $NET -v /mnt/d/qa-deps/integ-run:/integ -e PYTHONPATH=/srv/negociacao -w /srv/negociacao negociacao-demo-popular python /integ/roteiro_integrado.py $f 2>&1 | tail -16 | cut -c1-230
done
echo FIM_INTEGRADO
