# QA diário automatizado

Plano completo: [docs/plano-qa-diario/PLANO.md](../docs/plano-qa-diario/PLANO.md).

## O que roda e quando

| Horário | Script | O que faz |
| --- | --- | --- |
| 23:00 | `rodada_23h.sh` | Testa a AWS antes de ela desligar (00:00): saúde, rotas, login das 4 contas em todas as empresas e perfis, login pelo portal com prints, e a tentativa de criar uma demanda |
| 00:01 | `rodada_0001.sh` | Coleta os commits do dia anterior, gera os relatórios e publica na main |

## Arquivos

| Arquivo | Função |
| --- | --- |
| `grupos.py` | Grupos, repositórios, serviços, duplas de QA e o que validar à mão |
| `coletar_aws.py` | Coleta na AWS. Não grava senha nem token |
| `teste_criar_demanda.py` | Cria uma demanda `QA-AUTO`, confere e cancela. Registra tudo no log |
| `coletar_commits.py` | Commits do dia (00:00 a 23:59) na main de cada grupo |
| `gerar_relatorios.py` | Gera os relatórios em Markdown e PDF |
| `log-dados-criados.jsonl` | Log de tudo que o QA criou, cancelou ou tentou criar na AWS |
| `.env.qa` | Contas de teste. **Não vai para o git** |

## Rodar à mão

```sh
cd qa-diario
python3 -m venv .venv && .venv/bin/pip install httpx playwright jinja2 markdown
.venv/bin/python coletar_aws.py 2026-12-08          # só com a AWS ligada (09:50 às 00:00)
.venv/bin/python teste_criar_demanda.py 2026-12-08
.venv/bin/python coletar_commits.py 2026-12-08
.venv/bin/python gerar_relatorios.py 2026-12-08
```

Os PDFs são gerados pelo Google Chrome instalado no computador.
