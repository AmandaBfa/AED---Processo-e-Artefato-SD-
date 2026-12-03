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
| 03/12/2026 | `9e8c7c9` | Reteste depois dos PRs #50 e #51 do grupo: suíte do repositório, 11 testes de fluxo real no Docker, testes independentes da dupla, k6 (4,5 min) e fechamento de leilão com réplicas paradas | Suíte com 196 aprovados e 11 pulados sem Docker; fluxo real com 11 aprovados; testes da dupla com 83 aprovados e 5 falhas (E-04 e CD-01 a CD-04 do outro serviço); E-02, E-06, E-08 e R-01 corrigidos; NEG-CA-57 e NEG-CA-58 continuam não atendidos |

## 3. Parecer atual
Aprovado com ressalvas. A Negociação atende 61 de 63 critérios e não tem requisito de lógica reprovado. Em 03/12/2026 o grupo corrigiu a migração 0001, a outbox, o expurgo e o deploy sem testes. Seguem abertos dois critérios de tempo no ambiente da dupla (NEG-CA-57 com 9,7 s e NEG-CA-58 com p95 de 812,6 ms), os cinco desvios do anexo de DDL (E-04) e a frase do CA-050 (E-05).

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior (95%) | Meta |
|---|---|---|---|---|
| 63 | 61 | 96,8% | 90,3% | 85% |

Critérios não atendidos: NEG-CA-57 (fechamento do leilão em 10,4 s depois de as réplicas subirem, limite de 5 s) e NEG-CA-58 (leituras com p95 de 750 ms, limite de 500 ms).
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. Os dois tempos vieram de um notebook e foram medidos de novo em 03/12/2026, no commit `9e8c7c9`, sem passar a atender o limite. Falta repetir na AWS, que hoje não responde porque o RDS está sem o schema `negociacao` (issue #46).

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| E-02 | média | A migração 0001 faz `DROP TABLE IF EXISTS` e apaga linhas sem aviso | `0001_negociacao.py:15`; `test_migracao_0001_nao_apaga_linhas_existentes` | 30/11/2026 | corrigido e confirmado no reteste | 03/12/2026, commit `9fb0168` |
| E-04 | média | Cinco desvios de `processo_negociacao` em relação ao DR-BD-002 fora do anexo de DDL | `test_desvios_nao_documentados_no_anexo_do_caio` | 30/11/2026 | enviado ao grupo (a correção, segundo o grupo, está num anexo fora do repositório; não verificado) | não corrigido |
| E-05 | média (documental) | O texto diz "atende ao CA-050" com um banco e vários schemas | relatório do grupo; DR-BD-002 | 30/11/2026 | enviado ao grupo (ajuste no anexo enviado ao Banco; não verificado) | não corrigido |
| E-08 | média | A outbox publica um evento por transação; backlog de 1,6 mil a 2,6 mil eventos e `negociacao_fechada` atrasado mais de 90 s sob carga | `kafka.py:_publicar_um`; `evidencias/k6_summary.json` | 30/11/2026 | corrigido e confirmado no reteste (fila zerada após o k6; atraso do `negociacao_fechada` não medido) | 03/12/2026, commit `1f5cb3e` |
| E-09 | média (ambiente) | Leituras com p95 de 750 ms (limite 500 ms) | `evidencias/k6_summary.json` | 30/11/2026 | enviado ao grupo (reteste: p95 de 812,6 ms) | não corrigido |
| E-10 | baixa (ambiente) | 10,4 s para fechar depois que as réplicas sobem (limite 5 s) | `evidencias/run_57b.log` | 30/11/2026 | enviado ao grupo (reteste: 9,7 s) | não corrigido |
| E-06 | baixa | Nada expurga `idempotency_keys` e `processed_events` | `test_sem_rotina_de_expurgo_para_idempotencia_e_eventos` | 30/11/2026 | corrigido e confirmado no reteste | 03/12/2026, commit `e432ccb` |
| E-07 | baixa | `listar_vencidas` roda a cada segundo por réplica com varredura sequencial | leitura do código | 30/11/2026 | não enviado (só vale com volume maior) | não corrigido |
| E-11 | baixa | `validar-operacao.sh` quebra com CRLF e com o `date` do uutils; a `app2` falha ao reiniciar sob carga (28 falhas em 62 requisições) | `evidencias/` | 30/11/2026 | enviado ao grupo (item (a) corrigido em `71bab9a`; item (b) não reproduzido pelo grupo e não verificado por nós) | 03/12/2026, commit `71bab9a` (parcial) |
| R-01 | risco | `deploy-negociacao.yml` publica na AWS sem rodar testes | `.github/workflows/deploy-negociacao.yml:66`; `test_ci_deploy.py` | 30/11/2026 | corrigido e confirmado no reteste | 03/12/2026, commit `570f581` (merge `9e8c7c9`) |

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#44](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/44) | 30/11/2026 | Migração 0001 apaga linhas e o anexo de DDL omite cinco diferenças do DR-BD-002 (E-02, E-04, E-05) | Corrigido em `9fb0168` (03/12/2026); a dupla confirmou a migração. Os desvios do anexo (E-04, E-05) o grupo diz ter ajustado fora do repositório e a dupla não verificou. Issue aberta |
| [#45](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/45) | 30/11/2026 | Outbox publica um evento por transação (E-08) | Corrigido em `1f5cb3e` (03/12/2026), com a fila zerada após o k6. A dupla pode sugerir fechar |
| [#46](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/46) | 30/11/2026 | Reteste na AWS dos critérios NEG-CA-57 e NEG-CA-58 (E-09, E-10) | O grupo informou em 03/12/2026 que não consegue repetir na AWS (RDS sem o schema `negociacao`, JWKS do Identity com 502). A dupla repetiu no notebook: continua não atendido. Aberta |
| [#47](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/47) | 30/11/2026 | Deploys sem testes (R-01) | Corrigido em `570f581` (03/12/2026), com a primeira execução do workflow aprovada segundo o grupo. A dupla confirmou por `test_ci_deploy.py`. A dupla pode sugerir fechar |
| [#48](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/48) | 30/11/2026 | Expurgo de idempotência e eventos (E-06) | Corrigido em `e432ccb` (03/12/2026). A dupla pode sugerir fechar |
| [#49](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/49) | 30/11/2026 | Roteiro `validar-operacao.sh` (E-11) | Item (a) corrigido em `71bab9a`; o grupo não reproduziu o item (b) e pediu o log do gateway da dupla. Aberta |

## 7. Limites desta avaliação
- Parte dos 63 critérios foi aprovada por testes do próprio repositório, escritos junto com o código; a dupla acrescentou testes independentes nos pontos de concorrência, idempotência, rateio, migração e isolamento.
- Todos os tempos vieram de um notebook, com a stack e o k6 na mesma máquina.
- Uma única geração do serviço foi avaliada.
- Serviço de Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram do fluxo integrado.

## 8. Como reproduzir
Pasta `docs/portal-b2b-mercado-negociacao-pedidos/tests-qa/` do repositório de QA, com `ao-vivo.ps1` para a rodada leve. Os testes de carga e de falha estão em `evidencias/scripts/`.
