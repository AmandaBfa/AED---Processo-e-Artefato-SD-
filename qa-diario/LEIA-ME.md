# QA diário automatizado

Plano completo: [docs/plano-qa-diario/PLANO.md](../docs/plano-qa-diario/PLANO.md).

## Situação: encerrado em 16/12/2026

As rodadas automáticas rodaram de 07/12 a 16/12/2026 e foram desligadas para a entrega. O agendamento (launchd) foi desativado no Mac que as executava. Os relatórios de cada dia estão em [relatorios-diarios/](../relatorios-diarios/), e o resumo do período em [evolucao-desde-2026-12-10.pdf](../relatorios-diarios/evolucao-desde-2026-12-10.pdf).

Enquanto esteve ativo, `rodada_23h.sh` rodava às 23:00, antes de a AWS desligar à meia-noite. Ele testava a AWS, recriava o banco, coletava os commits do dia, gerava os relatórios e publicava na main. Para rodar um dia à mão (com a AWS ligada): `zsh qa-diario/rodada_23h.sh`.

## Arquivos

| Arquivo | Função |
| --- | --- |
| `grupos.py` | Grupos, repositórios, serviços, duplas de QA e o que validar à mão |
| `coletar_aws.py` | Coleta na AWS. Não grava senha nem token |
| `teste_criar_demanda.py` | Cria uma demanda `QA-AUTO`, confere e cancela. Registra tudo no log |
| `testes_seguranca.py` | Segurança e robustez, sem alterar dados |
| `testes_infra_bd.py` | Infraestrutura na AWS e banco recriado do zero em Docker (permissões, cópias entre schemas, índices) |
| `testes_duplicidade.py` | Duplicidade e cópias divergentes entre serviços: pedidos, entregas, ofertas, demandas, negociações, unidades |
| `testes_isolamento.py` | Uma empresa tenta abrir pelo id registros de outra |
| `historico.py`, `gerar_evolucao.py` | Evolução entre os dias e situação dos erros |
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
