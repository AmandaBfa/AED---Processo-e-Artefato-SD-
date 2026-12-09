#!/bin/zsh
# Rodada das 23:00: testa a AWS antes de ela desligar à meia-noite.
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
cd "${0:A:h}" || exit 1
DIA=$(TZ=America/Sao_Paulo date +%F)
[ -f "pular-$DIA" ] && echo "== $(date) pulando rodada 23h de $DIA" && exit 0
echo "== $(date) rodada 23h do dia $DIA"
.venv/bin/python -W ignore coletar_aws.py "$DIA"
.venv/bin/python -W ignore teste_criar_demanda.py "$DIA"
.venv/bin/python -W ignore testes_seguranca.py "$DIA"
