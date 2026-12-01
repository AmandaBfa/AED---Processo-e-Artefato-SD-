# Relatório de QA: Negociação e Leilão

## 1. Identificação
- Microsserviço: Negociação e Leilão (`negociacao-service`, porta 8106)
- Grupo avaliado: Caio Almeida Oliveira (Negociação/Leilão), com Brunno Alexcson (Mercado) e Daniel Junio (Pedidos) no mesmo repositório
- Repositório: https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação de referência: ESP-NEG-001 v1.7 e DR-BD-002 v1.0 (schema do banco)
- Ambiente de teste: notebook com WSL2, PostgreSQL 17.6 nativo, Docker com Postgres 16, Redpanda, Nginx e duas réplicas, k6 para carga

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `e21df5f` | Suíte do repositório (190 testes), fluxo real em Docker (6 testes), testes independentes de concorrência, idempotência, rateio, migrações e isolamento de roles | Suíte aprovada; os testes independentes apontaram os achados E-02, E-04, E-06 e E-07 |
| 30/11/2026 | `e21df5f` | Critérios de integração NEG-CA-55 a 61 com k6, amostragem de conexões, queda de Postgres e Redpanda, e fluxo integrado no kit com os serviços reais | Cinco critérios atendidos; NEG-CA-57 e NEG-CA-58 não atendidos no ambiente da dupla |
| 30/11/2026 | `e20c75b` | Reteste da suíte independente da dupla (mudança só em Pedidos) | Negociação sem mudança: mesmas falhas |
| 30/11/2026 | `f118385` | Reteste da suíte da dupla depois do commit do Mercado | Sem regressão, sem mudança na Negociação |

## 3. Parecer atual
Aprovado com ressalvas. A Negociação atende 61 de 63 critérios e não tem requisito de lógica reprovado, mas dois critérios de tempo falharam no ambiente da dupla e há defeitos de migração, outbox e documentação aberto.

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior (95%) | Meta |
|---|---|---|---|---|
| 63 | 61 | 96,8% | 90,3% | 85% |

Critérios não atendidos: NEG-CA-57 (fechamento do leilão em 10,4 s depois de as réplicas subirem, limite de 5 s) e NEG-CA-58 (leituras com p95 de 750 ms, limite de 500 ms).
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. Os dois tempos vieram de um notebook; falta repetir na AWS.

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| E-02 | média | A migração 0001 faz `DROP TABLE IF EXISTS` e apaga linhas sem aviso | `0001_negociacao.py:15`; `test_migracao_0001_nao_apaga_linhas_existentes` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-04 | média | Cinco desvios de `processo_negociacao` em relação ao DR-BD-002 fora do anexo de DDL | `test_desvios_nao_documentados_no_anexo_do_caio` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-05 | média (documental) | O texto diz "atende ao CA-050" com um banco e vários schemas | relatório do grupo; DR-BD-002 | 30/11/2026 | enviado ao grupo | não corrigido |
| E-08 | média | A outbox publica um evento por transação; backlog de 1,6 mil a 2,6 mil eventos e `negociacao_fechada` atrasado mais de 90 s sob carga | `kafka.py:_publicar_um`; `evidencias/k6_summary.json` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-09 | média (ambiente) | Leituras com p95 de 750 ms (limite 500 ms) | `evidencias/k6_summary.json` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-10 | baixa (ambiente) | 10,4 s para fechar depois que as réplicas sobem (limite 5 s) | `evidencias/run_57b.log` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-06 | baixa | Nada expurga `idempotency_keys` e `processed_events` | `test_sem_rotina_de_expurgo_para_idempotencia_e_eventos` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-07 | baixa | `listar_vencidas` roda a cada segundo por réplica com varredura sequencial | leitura do código | 30/11/2026 | não enviado (só vale com volume maior) | não corrigido |
| E-11 | baixa | `validar-operacao.sh` quebra com CRLF e com o `date` do uutils; a `app2` falha ao reiniciar sob carga (28 falhas em 62 requisições) | `evidencias/` | 30/11/2026 | enviado ao grupo | não corrigido |
| R-01 | risco | `deploy-negociacao.yml` publica na AWS sem rodar testes | `.github/workflows/deploy-negociacao.yml:66`; `test_ci_deploy.py` | 30/11/2026 | enviado ao grupo | não corrigido |

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#44](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/44) | 30/11/2026 | Migração 0001 apaga linhas e o anexo de DDL omite cinco diferenças do DR-BD-002 (E-02, E-04, E-05) | Sem resposta até o fechamento deste relatório |
| [#45](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/45) | 30/11/2026 | Outbox publica um evento por transação (E-08) | Sem resposta |
| [#46](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/46) | 30/11/2026 | Reteste na AWS dos critérios NEG-CA-57 e NEG-CA-58 (E-09, E-10) | Sem resposta |
| [#47](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/47) | 30/11/2026 | Deploys sem testes (R-01) | Sem resposta |
| [#48](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/48) | 30/11/2026 | Expurgo de idempotência e eventos (E-06) | Sem resposta |
| [#49](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/49) | 30/11/2026 | Roteiro `validar-operacao.sh` (E-11) | Sem resposta |

## 7. Limites desta avaliação
- Parte dos 63 critérios foi aprovada por testes do próprio repositório, escritos junto com o código; a dupla acrescentou testes independentes nos pontos de concorrência, idempotência, rateio, migração e isolamento.
- Todos os tempos vieram de um notebook, com a stack e o k6 na mesma máquina.
- Uma única geração do serviço foi avaliada.
- Serviço de Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram do fluxo integrado.

## 8. Como reproduzir
Pasta `docs/portal-b2b-mercado-negociacao-pedidos/tests-qa/` do repositório de QA, com `ao-vivo.ps1` para a rodada leve. Os testes de carga e de falha estão em `evidencias/scripts/`.
