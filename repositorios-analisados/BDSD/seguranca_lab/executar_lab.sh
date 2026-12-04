#!/usr/bin/env bash
# Laboratório de segurança do BDSD (Aula 09): monta o banco de teste do zero,
# faz o diagnóstico, aplica RLS, papéis, view e logs, roda os testes e guarda
# as evidências em ./evidencias.
#
# Pré-requisitos:
#   - docker nesta máquina;
#   - um container PostgreSQL 17 de TESTE com a pasta do BDSD montada em /bdsd
#     (somente leitura). Exemplo:
#       docker run -d --name bdsd-pg176 -e POSTGRES_PASSWORD=<senha de teste> \
#         -v <pasta do BDSD>:/bdsd:ro,z postgres:17.6-alpine
#
# Uso: ./executar_lab.sh        (CONTAINER e BANCO podem ser trocados por variável)
#
# ATENÇÃO: apaga e recria o banco $BANCO e as roles do laboratório, e liga os
# logs no servidor do container. Só funciona por "docker exec" num container
# local. Nunca apontar para um servidor de verdade.
set -euo pipefail

CONTAINER="${CONTAINER:-bdsd-pg176}"
BANCO="${BANCO:-lab_seguranca}"
AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
EVID="$AQUI/evidencias"
mkdir -p "$EVID"

command -v docker >/dev/null || { echo "Falta o programa: docker" >&2; exit 1; }

# O "2>&1" fica DENTRO do container: saída e erros saem pelo mesmo canal e na
# ordem em que aconteceram (por canais separados, o docker embaralha as linhas).
psql_como() {
    local login="$1"; shift
    docker exec -i -w /tmp "$CONTAINER" sh -c 'exec psql -X "$@" 2>&1' psql -U "$login" "$@"
}
psql_admin() { psql_como postgres "$@"; }
# Esconde só os avisos (NOTICE). Com pipefail, um erro do psql ainda interrompe o script.
sem_notice() { grep -v '^NOTICE' || true; }
# Conferência automática: se um resultado central não for o esperado, o script falha.
confere() {   # confere "descrição" valor_observado valor_esperado
    if [ "$2" != "$3" ]; then
        echo "FALHOU: $1 (observado: $2; esperado: $3)" >&2; exit 1
    fi
}
conta() { grep -c -- "$1" "$2" || true; }

ROLES_DO_LAB="comprador_a comprador_b servico_sem_politica servico_pool leitor_lab auditor_lab
portal_comprador portal_leitor portal_auditor portal_admin
svc_usuarios svc_produtos svc_fornecimentos svc_demanda svc_mercado svc_negociacao
svc_pedidos svc_logistica svc_transportadoras"

# Trava: o banco real se chama portal_b2b. Se o servidor do container tiver um
# banco com esse nome, o script não toca em nada (ele apagaria as roles svc_*).
if [ "$(psql_admin -At -d postgres -c "SELECT count(*) FROM pg_database WHERE datname = 'portal_b2b'")" != "0" ]; then
    echo "O servidor do container $CONTAINER tem um banco portal_b2b. Use um container só do laboratório." >&2; exit 1
fi

echo "1/10 Evidências antigas apagadas; servidor de volta ao padrão; banco ($BANCO) e roles do laboratório recriados"
rm -f "$EVID"/*.out "$EVID/log_servidor.txt" "$EVID/aceitacao_resumo.txt"
# Desfaz o que uma execução anterior ligou, para o diagnóstico ANTES medir o padrão.
psql_admin -v ON_ERROR_STOP=1 -q -d postgres \
    -c "ALTER SYSTEM RESET log_connections" -c "ALTER SYSTEM RESET log_disconnections" \
    -c "ALTER SYSTEM RESET log_line_prefix" \
    -c "SELECT pg_reload_conf()" >/dev/null
sleep 1
psql_admin -v ON_ERROR_STOP=1 -q -d postgres -c "DROP DATABASE IF EXISTS \"$BANCO\"" 2>&1 | sem_notice
for role in $ROLES_DO_LAB; do
    psql_admin -v ON_ERROR_STOP=1 -q -d postgres -c "DROP ROLE IF EXISTS \"$role\"" 2>&1 | sem_notice
done
psql_admin -v ON_ERROR_STOP=1 -q -d postgres -c "CREATE DATABASE \"$BANCO\""

echo "2/10 Baseline do BDSD (01, 02 e 03), sem alteração"
for f in 01_estrutura.sql 02_carga_perfis.sql 03_dados_demonstracao.sql; do
    psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" -f "/bdsd/$f" >/dev/null
done

echo "3/10 Cenário do kit da Infra (svc_* com GRANT amplo) e diagnóstico ANTES"
psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" -v banco="$BANCO" < "$AQUI/06_cenario_infra_lab.sql" 2>&1 | sem_notice
psql_admin -v ON_ERROR_STOP=1 -d "$BANCO" < "$AQUI/07_diagnostico.sql" > "$EVID/diagnostico_antes.out" 2>&1

echo "4/10 RLS em public.demanda, papéis de leitor e auditor e view (aplicados duas vezes para provar que podem repetir)"
for vez in 1 2; do
    psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" < "$AQUI/01_rls_demanda.sql" 2>&1 | sem_notice
    psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" < "$AQUI/08_papeis_e_view.sql" 2>&1 | sem_notice
done

echo "5/10 Logs do servidor"
psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" -v banco="$BANCO" < "$AQUI/02_logs.sql" >/dev/null

echo "6/10 Testes de aceitação do BDSD com RLS, papéis, view, GRANTs do kit e logs aplicados (04 e 05)"
# A saída completa do 04 e do 05 repete a do pacote original (evidencias/ da
# raiz); aqui fica só o resumo por critério.
saida_05="$(mktemp)"
psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" -f /bdsd/04_consultas_validacao.sql >/dev/null
psql_admin -v ON_ERROR_STOP=1 -d "$BANCO" -v ambiente_teste=isolado -f /bdsd/05_testes_aceitacao.sql > "$saida_05"
ok=$(grep -cE '^ CA-[0-9]+ +\| t ' "$saida_05" || true)
falhou=$(grep -cE '^ CA-[0-9]+ +\| f ' "$saida_05" || true)
{
    echo "05_testes_aceitacao.sql com RLS, papéis, view, GRANTs do kit e logs aplicados"
    echo "critérios atendidos: $ok"
    echo "critérios não atendidos: $falhou"
    echo "critério | atendido"
    grep -E '^ CA-[0-9]+ +\| [tf] ' "$saida_05" | awk '{print $1, "|", $3}'
} > "$EVID/aceitacao_resumo.txt"
rm -f "$saida_05"
echo "     critérios atendidos: $ok; não atendidos: $falhou"
confere "critérios atendidos no 05_testes_aceitacao.sql" "$ok" 47
confere "critérios não atendidos no 05_testes_aceitacao.sql" "$falhou" 0

echo "7/10 Logins e dados fictícios do laboratório"
psql_admin -v ON_ERROR_STOP=1 -q -d "$BANCO" < "$AQUI/03_identidades_e_dados_lab.sql" 2>&1 | sem_notice

echo "8/10 Testes: dois compradores; papéis, view e pool; sessões ativas"
sleep 2; inicio=$(date -u +%Y-%m-%dT%H:%M:%SZ); sleep 1   # separa o log dos testes do log das etapas anteriores
psql_admin -a -d "$BANCO" < "$AQUI/04_teste_dois_compradores.sql" > "$EVID/teste_dois_compradores.out" 2>&1
psql_admin -a -d "$BANCO" < "$AQUI/09_teste_papeis_view_pool.sql" > "$EVID/teste_papeis_view_pool.out" 2>&1

espera_sessoes() {   # espera até haver exatamente $1 sessões da aplicação lab_sessao_longa
    local n
    for _ in $(seq 1 80); do
        n=$(psql_admin -At -d "$BANCO" -c "SELECT count(*) FROM pg_stat_activity WHERE application_name = 'lab_sessao_longa'")
        [ "$n" = "$1" ] && return 0
        sleep 0.25
    done
    echo "A sessão de teste não chegou ao estado esperado ($1)." >&2; return 1
}
docker exec -e PGAPPNAME=lab_sessao_longa -w /tmp "$CONTAINER" \
    psql -X -q -U comprador_a -d "$BANCO" -c "SELECT pg_sleep(6)" >/dev/null &
sessao_longa=$!
espera_sessoes 1
{
    echo "[E1] Auditor consulta pg_stat_activity com a sessão do comprador_a aberta. Esperado: vê o usuário, a aplicação e a consulta"
    psql_como auditor_lab -d "$BANCO" < "$AQUI/10_sessoes_ativas.sql"
    echo "[E2] comprador_b faz a MESMA consulta no mesmo instante. Esperado: vê que a sessão existe (usuário e aplicação), mas não o estado nem a consulta"
    psql_como comprador_b -d "$BANCO" < "$AQUI/10_sessoes_ativas.sql"
} > "$EVID/sessoes_ativas.out" 2>&1
wait "$sessao_longa"
espera_sessoes 0
{
    echo "[E3] Auditor repete a consulta depois que a sessão fechou. Esperado: 0 linhas (pg_stat_activity não guarda histórico)"
    psql_como auditor_lab -d "$BANCO" < "$AQUI/10_sessoes_ativas.sql"
} >> "$EVID/sessoes_ativas.out" 2>&1

sleep 1
docker logs --since "$inicio" "$CONTAINER" > "$EVID/log_servidor.txt" 2>&1

echo "9/10 Evidências do catálogo e diagnóstico DEPOIS"
psql_admin -d "$BANCO" < "$AQUI/05_evidencias_catalogo.sql" > "$EVID/catalogo.out" 2>&1
psql_admin -v ON_ERROR_STOP=1 -d "$BANCO" < "$AQUI/07_diagnostico.sql" > "$EVID/diagnostico_depois.out" 2>&1

echo "10/10 Conferência dos resultados centrais"
erros_04=$(conta '^ERROR' "$EVID/teste_dois_compradores.out")
erros_09=$(conta '^ERROR' "$EVID/teste_papeis_view_pool.out")
confere "erros esperados no teste dos dois compradores" "$erros_04" 9
confere "erros esperados no teste de papéis, view e pool" "$erros_09" 10
confere "erros no log do servidor iguais aos dos testes" "$(conta ' ERROR: ' "$EVID/log_servidor.txt")" "$((erros_04 + erros_09))"
confere "sessão vista pelo auditor (E1) e pelo comprador_b (E2)" "$(conta 'lab_sessao_longa' "$EVID/sessoes_ativas.out")" 2
confere "consulta alheia escondida do comprador_b (E2)" "$(conta '<insufficient privilege>' "$EVID/sessoes_ativas.out")" 1
confere "pool assume sem herdar (C9)" "$(grep -cE '^ comprador_[ab] +\| servico_pool +\| f +\| t' "$EVID/catalogo.out" || true)" 2
confere "vazamento do SET ROLE de sessão demonstrado (K5)" "$(grep -cE '^ comprador_a +\| +1$' "$EVID/teste_papeis_view_pool.out" || true)" 1

echo "Pronto. Evidências em: $EVID"
