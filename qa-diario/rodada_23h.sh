#!/bin/zsh
# Rodada única das 23:00: testa a AWS (antes de desligar à meia-noite),
# coleta os commits do dia, gera os relatórios e publica na main.
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
export COLIMA_HOME=/Volumes/greenBaldingSSD/Projects/.colima-qa
cd "${0:A:h}" || exit 1
DIA=$(TZ=America/Sao_Paulo date +%F)
[ -f "pular-$DIA" ] && echo "== $(date) pulando rodada 23h de $DIA" && exit 0
echo "== $(date) rodada 23h do dia $DIA"
cd .. && git pull --rebase --autostash -q origin main; cd qa-diario
.venv/bin/python -W ignore coletar_aws.py "$DIA"
.venv/bin/python -W ignore teste_criar_demanda.py "$DIA"
.venv/bin/python -W ignore testes_seguranca.py "$DIA"
.venv/bin/python -W ignore testes_infra_bd.py "$DIA"
.venv/bin/python -W ignore coletar_commits.py "$DIA"
.venv/bin/python -W ignore gerar_relatorios.py "$DIA" || exit 1
cd ..
git add "relatorios-diarios/$DIA" qa-diario/log-dados-criados.jsonl
git commit -q -m "Relatórios diários de QA de $DIA" -- "relatorios-diarios/$DIA" qa-diario/log-dados-criados.jsonl \
  && git push -q origin main && echo "publicado"
