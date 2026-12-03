# Relatório de QA: Mercado

## 1. Identificação
- Microsserviço: Mercado (`mercado-service`, porta 8105)
- Grupo avaliado: Brunno Alexcson (Mercado), com Caio Almeida Oliveira (Negociação/Leilão) e Daniel Junio (Pedidos) no mesmo repositório
- Repositório: https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação de referência: ESP-MRC-001 v0.14
- Ambiente de teste: notebook com WSL2, PostgreSQL 17.6 nativo, Docker com Postgres 16, Redpanda e Nginx

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `e21df5f` | Suíte do repositório (206 testes), fluxo real em Docker (4 testes), validação de contratos de evento contra Pedidos, fluxo integrado no kit com os três serviços reais | Suíte e fluxo real aprovados; contratos de Pedidos rejeitados pelo Mercado (E-01) |
| 30/11/2026 | `e20c75b` (correção em Pedidos) | Reteste dos contratos cruzados e da suíte independente da dupla | E-01 corrigido; testes independentes passaram de 76 aprovados e 12 falhas para 79 e 9 |
| 30/11/2026 | `f118385` | Suíte da dupla e suíte do Mercado (métricas Prometheus, migração 0003, cinco dependências de OpenTelemetry) | Sem regressão: 79 aprovados e 9 falhas na suíte da dupla; suíte do Mercado sem falhas, com 4 pulados. Testes com Docker não reexecutados |
| 02/12/2026 | `3fb68a6` | Reteste do `deploy-mercado.yml` e da suíte da dupla | `test_ci_deploy.py` passa para o workflow do Mercado; suíte do Mercado com 211 aprovados e 4 pulados; R-01 corrigido para o Mercado |
| 03/12/2026 | `9e8c7c9` | Reteste dos testes independentes depois dos PRs da Negociação | Sem regressão no Mercado; 83 aprovados e 5 falhas nos testes da dupla, nenhuma do Mercado |

## 3. Parecer atual
Aprovado. Os 59 critérios do Mercado foram atendidos e o único risco registrado, o deploy sem testes (R-01), foi corrigido em 02/12/2026.

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior (95%) | Meta |
|---|---|---|---|---|
| 59 | 59 | 100% | 95,0% | 85% |

Critérios não atendidos: nenhum.
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. A conformidade foi medida no commit `e21df5f`.

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| E-01 | média (inferência) | Os exemplos de `produto_cadastrado`, `produto_atualizado` e `fornecimento_criado` de Pedidos eram rejeitados pelos schemas do Mercado | `test_contratos_cruzados.py` (3 casos) | 30/11/2026 | corrigido e confirmado no reteste | 30/11/2026, commit `e20c75b` (correção em Pedidos) |
| R-01 | risco | `deploy-mercado.yml` publica na AWS sem rodar testes. O commit `f118385` trouxe cinco dependências e uma migração e manteve o deploy sem teste | `.github/workflows/deploy-mercado.yml:66`; `test_ci_deploy.py` | 30/11/2026 | corrigido e confirmado no reteste | 02/12/2026, commit `3fb68a6` |

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#43](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/43) | 30/11/2026 | Contratos de evento divergentes entre Mercado e Pedidos | Corrigido no commit `e20c75b`; dupla comentou o reteste e sugeriu fechar. O grupo fechou a issue em 02/12/2026 |
| [#47](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/47) | 30/11/2026 | Deploys do Mercado e da Negociação sem testes | Parte do Mercado corrigida em `3fb68a6` (02/12/2026) e confirmada pela dupla; a issue segue aberta para a Negociação |

## 7. Limites desta avaliação
- A conformidade vem em boa parte da suíte do próprio repositório, gerada junto com o código, o que torna a medida circular. A dupla acrescentou testes independentes nos pontos mais sensíveis.
- Uma única geração do serviço foi avaliada.
- Os tempos vieram de um notebook; não houve medição na AWS.
- Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram do fluxo integrado.

## 8. Como reproduzir
Pasta `docs/portal-b2b-mercado-negociacao-pedidos/tests-qa/` do repositório de QA. Comando: `ao-vivo.ps1` para a rodada leve, ou `python -m pytest -p no:cacheprovider -q -rf .` para a completa.
