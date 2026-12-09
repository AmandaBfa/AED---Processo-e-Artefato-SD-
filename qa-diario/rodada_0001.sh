#!/bin/zsh
# Rodada das 00:01: fecha o dia anterior (00:00 a 23:59), gera os relatórios e publica na main.
export PATH="/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"
cd "${0:A:h}" || exit 1
DIA=$(TZ=America/Sao_Paulo date -v-1d +%F)
[ -f "pular-$DIA" ] && echo "== $(date) pulando rodada 00:01 de $DIA" && exit 0
echo "== $(date) rodada 00:01 do dia $DIA"
cd .. && git pull --rebase --autostash -q origin main; cd qa-diario
.venv/bin/python -W ignore coletar_commits.py "$DIA"
.venv/bin/python -W ignore gerar_relatorios.py "$DIA" || exit 1
cd ..
git add "relatorios-diarios/$DIA" qa-diario/log-dados-criados.jsonl
git commit -q -m "Relatórios diários de QA de $DIA" -- "relatorios-diarios/$DIA" qa-diario/log-dados-criados.jsonl \
  && git push -q origin main && echo "publicado"
