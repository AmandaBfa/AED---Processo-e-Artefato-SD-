#!/bin/bash
# Tentativas reais com o login de cada serviço (TCP, senha conferida). Cada operação em BEGIN ... ROLLBACK.
# Com RLS, a recusa pode vir como erro ou como 0 linhas afetadas/visíveis numa tabela que tem dados.
# Saída CSV: servico;tipo;operacao;esperado;obtido;resultado;detalhe
C=${C:-qa-ca050}
IP=$(docker inspect -f '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' "$C")
t(){ local svc=$1 esp=$2 tipo=$3 sql=$4 senha=${5:-qa_$1}
  out=$(docker exec -e PGPASSWORD="$senha" "$C" psql -X -h "$IP" -U "svc_$svc" -d portal_b2b -tA \
        -c "BEGIN" -c "$sql" -c "ROLLBACK" 2>&1)
  if echo "$out" | grep -qiE "permission denied|password authentication failed|row-level security|violates row"; then obt=BLOQUEADO
  elif echo "$out" | grep -qiE "error"; then obt=ERRO
  else n=$(echo "$out" | grep -E '^(UPDATE|DELETE|INSERT 0) [0-9]+$|^[0-9]+$' | grep -oE '[0-9]+$' | tail -1)
       if [ "${n:-1}" = "0" ]; then obt=BLOQUEADO; else obt=PERMITIDO; fi; fi
  det=$(echo "$out" | grep -viE "^(BEGIN|ROLLBACK)$" | tr '\n' ' ' | sed 's/;/,/g' | cut -c1-140)
  [ "$obt" = "$esp" ] && res=OK || res=FALHA
  echo "svc_$svc;$tipo;$sql;$esp;$obt;$res;$det"; }
echo "servico;tipo;operacao;esperado;obtido;resultado;detalhe"
t usuarios BLOQUEADO credencial "SELECT 1" senha_errada
t pedidos PERMITIDO credencial "SELECT current_user"
t produtos BLOQUEADO regra_negocio "UPDATE public.produto SET nome = nome"
t demanda PERMITIDO proprio "UPDATE public.demanda SET status = status"
t produtos PERMITIDO proprio "SELECT count(*) FROM public.produto"
t pedidos PERMITIDO proprio "UPDATE public.pedido SET status = status"
t demanda PERMITIDO proprio "SELECT count(*) FROM public.demanda"
t transportadoras PERMITIDO leitura_permitida "SELECT count(*) FROM public.pedido"
t logistica BLOQUEADO outro_schema "SELECT count(*) FROM pedidos.pedido_temporario"
t mercado BLOQUEADO outro_schema "SELECT count(*) FROM usuarios.user_account"
t demanda BLOQUEADO outro_schema "SELECT count(*) FROM logistica.entrega"
t usuarios BLOQUEADO public_outro_dominio "SELECT count(*) FROM public.pedido"
t usuarios BLOQUEADO public_outro_dominio "UPDATE public.pedido SET status = status"
t logistica BLOQUEADO public_outro_dominio "DELETE FROM public.produto"
t transportadoras BLOQUEADO public_outro_dominio "UPDATE public.empresa SET email = email"
t demanda BLOQUEADO public_outro_dominio "DELETE FROM public.pedido"
t mercado BLOQUEADO public_outro_dominio "UPDATE public.cotacao_frete SET status = status"
t produtos BLOQUEADO public_outro_dominio "DELETE FROM public.empresa"
t negociacao BLOQUEADO public_outro_dominio "UPDATE public.demanda SET status = status"
t pedidos BLOQUEADO public_outro_dominio "DELETE FROM public.demanda"
