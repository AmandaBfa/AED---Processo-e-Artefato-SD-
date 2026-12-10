#!/bin/bash
# Tentativas reais com o login e a senha de cada serviço, via TCP (senha conferida pelo PostgreSQL).
# Cada operação roda em BEGIN ... ROLLBACK: nada fica gravado.
# Saída: CSV  servico;tipo;operacao;esperado;obtido;resultado;detalhe
t(){ # servico esperado tipo sql
  local svc=$1 esp=$2 tipo=$3 sql=$4 senha=${5:-qa_$1}
  out=$(docker exec -e PGPASSWORD="$senha" qa-ca050 psql -X -h 172.17.0.2 -U "svc_$svc" -d portal_b2b -v ON_ERROR_STOP=1 -tA \
        -c "BEGIN" -c "$sql" -c "ROLLBACK" 2>&1)
  if echo "$out" | grep -qiE "permission denied|password authentication failed"; then obt=BLOQUEADO; else
     if echo "$out" | grep -qiE "error"; then obt=ERRO; else obt=PERMITIDO; fi; fi
  det=$(echo "$out" | grep -viE "^(BEGIN|ROLLBACK)$" | tr '\n' ' ' | sed 's/;/,/g' | cut -c1-140)
  [ "$obt" = "$esp" ] && res=OK || res=FALHA
  echo "svc_$svc;$tipo;$sql;$esp;$obt;$res;$det"
}
echo "servico;tipo;operacao;esperado;obtido;resultado;detalhe"
# Credenciais
t usuarios BLOQUEADO credencial "SELECT 1" senha_errada
t usuarios PERMITIDO credencial "SELECT current_user"
# Permitidos (próprio domínio e exemplo do roteiro)
t usuarios PERMITIDO proprio 'SELECT count(*) FROM usuarios."__EFMigrationsHistory"'
t pedidos PERMITIDO proprio "SELECT count(*) FROM pedidos.pedido_temporario"
t logistica PERMITIDO proprio "SELECT count(*) FROM logistica.entrega"
t produtos PERMITIDO proprio "UPDATE public.produto SET nome = nome"
t pedidos PERMITIDO proprio "UPDATE public.pedido SET status = status"
# Proibidos: schema de outro serviço
t logistica BLOQUEADO outro_schema "SELECT count(*) FROM pedidos.pedido_temporario"
t mercado BLOQUEADO outro_schema "SELECT count(*) FROM usuarios.user_account"
t produtos BLOQUEADO outro_schema "DELETE FROM fornecimentos.oferta WHERE false"
t demanda BLOQUEADO outro_schema "SELECT count(*) FROM logistica.entrega"
# Proibidos: tabela compartilhada de outro domínio (public)
t usuarios BLOQUEADO public_outro_dominio "SELECT count(*) FROM public.pedido"
t usuarios BLOQUEADO public_outro_dominio "UPDATE public.pedido SET status = status"
t logistica BLOQUEADO public_outro_dominio "DELETE FROM public.produto WHERE false"
t transportadoras BLOQUEADO public_outro_dominio "UPDATE public.empresa SET status = status"
t demanda BLOQUEADO public_outro_dominio "DELETE FROM public.pedido WHERE false"
t mercado BLOQUEADO public_outro_dominio "UPDATE public.cotacao_frete SET status = status"
t produtos BLOQUEADO public_outro_dominio "DELETE FROM public.empresa WHERE false"
t negociacao BLOQUEADO public_outro_dominio "UPDATE public.demanda SET status = status"
# A confirmar na matriz: escrita do Mercado em tabela de Fornecimentos (migration 008)
t mercado CONFIRMAR outro_schema "INSERT INTO fornecimentos.fornecimento_oferta SELECT * FROM fornecimentos.fornecimento_oferta WHERE false"
