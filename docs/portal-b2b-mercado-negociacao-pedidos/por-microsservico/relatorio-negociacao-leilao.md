# Relatório de QA: Negociação e Leilão

## 1. Identificação
- Microsserviço: Negociação e Leilão (`negociacao-service`, porta 8106)
- Grupo avaliado (integrantes): Caio Almeida Oliveira (Negociação/Leilão), com Brunno Alexcson (Mercado) e Daniel Junio (Pedidos) no mesmo repositório
- Repositório: https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação usada como referência (nome e versão): ESP-NEG-001 v1.7 e DR-BD-002 v1.0 (schema do banco)
- Ambiente de teste: notebook com WSL2, PostgreSQL 17.6 nativo, Docker com Postgres 16, Redpanda, Nginx e duas réplicas, k6 para carga

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `e21df5f` | Suíte do repositório (190 testes), fluxo real em Docker (6 testes), testes independentes de concorrência, idempotência, rateio, migrações e isolamento de roles | Suíte aprovada; os testes independentes apontaram os achados E-02, E-04 e E-06, e a leitura do código apontou o E-07 |
| 30/11/2026 | `e21df5f` | Critérios de integração NEG-CA-55 a 61 com k6, amostragem de conexões, queda de Postgres e Redpanda, e fluxo integrado no kit com Mercado, Negociação e Pedidos reais | Cinco critérios atendidos; NEG-CA-57 e NEG-CA-58 não atendidos no ambiente da dupla |
| 30/11/2026 | `e20c75b` | Reteste da suíte independente da dupla (mudança só em Pedidos) | Negociação sem mudança: mesmas falhas |
| 30/11/2026 | `f118385` | Reteste da suíte da dupla depois do commit do Mercado | Sem regressão, sem mudança na Negociação |
| 03/12/2026 | `9e8c7c9` (correções com data de commit de 02/12/2026) | Reteste depois dos PRs #50 e #51 do grupo: suíte do repositório, 11 testes de fluxo real no Docker, testes independentes da dupla, k6 (4,5 min) e fechamento de leilão com réplicas paradas | Suíte com 196 aprovados e 11 não executados sem Docker; fluxo real com 11 aprovados; nos 88 testes da dupla, 83 aprovados e 5 falhas (E-04 e, de Compra e Demanda, CD-01 a CD-04); E-02, E-06, E-08 e R-01 corrigidos e E-11 corrigido em parte; NEG-CA-57 e NEG-CA-58 continuam não atendidos |
| 03/12/2026 | `9e8c7c9` | Conferência das respostas do grupo nas issues e dos commits do repositório | Sem commit novo. #45, #47, #48 e #49 fechadas pelo grupo; #44 respondida com a zzMaverick/BDSD#6; #46 sem resposta nova |

## 3. Parecer atual
Aprovado com ressalvas. A Negociação atende 61 de 63 critérios e nenhum requisito de lógica foi reprovado. Em 02/12/2026 o grupo corrigiu a migração 0001, a outbox, o expurgo e o deploy sem testes, e a dupla confirmou no reteste de 03/12/2026. Seguem abertos dois critérios de tempo no ambiente da dupla (NEG-CA-57 com 9,7 s e NEG-CA-58 com p95 de 812,6 ms), os cinco desvios do anexo de DDL (E-04, agora documentados na zzMaverick/BDSD#6, mas sem mudança no DDL) e a frase do CA-050 (E-05). O CA-050 é do DR-BD-002 e não entra nos 63 critérios da Negociação; a conformidade de 61/63 não o cobre.

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior unilateral (95%) | Meta |
|---|---|---|---|---|
| 63 | 61 | 96,8% | 90,3% | 85% |

Critérios não atendidos: NEG-CA-57 (fechamento do leilão em 9,7 s depois que as réplicas sobem, limite de 5 s; eram 10,4 s em 30/11/2026) e NEG-CA-58 (leituras com p95 de 812,6 ms, limite de 500 ms; eram 750 ms em 30/11/2026).
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. Os 63 critérios foram executados e 61 atendidos; a matriz de rastreabilidade do repositório de QA (`matriz-de-rastreabilidade.md`, gerada em 30/11/2026) registra os mesmos 61 e o reteste de 03/12/2026 não mudou nenhum status. O limite inferior é o de Clopper-Pearson unilateral de 95%, e a meta de 85% é a hipótese nula adotada pela dupla no status report. Os dois tempos vieram de um notebook e foram medidos de novo em 03/12/2026, no commit `9e8c7c9`, sem passar a atender o limite. Falta repetir na AWS, que hoje não responde: o RDS está sem o schema `negociacao` e o JWKS do Identity devolve 502 (issue #46).

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| E-02 | média | A migração 0001 faz `DROP TABLE IF EXISTS` e apaga linhas sem aviso | `0001_negociacao.py:15`; `test_migracao_0001_nao_apaga_linhas_existentes`; em `9fb0168` o `DROP` continua, mas a migração aborta se houver linhas | 30/11/2026 | corrigido e confirmado no reteste | 02/12/2026, commit `9fb0168` (confirmado em 03/12/2026) |
| E-04 | média | Cinco desvios de `processo_negociacao` em relação ao DR-BD-002 fora do anexo de DDL | `test_desvios_nao_documentados_no_anexo_do_caio`; o grupo documentou os cinco desvios na zzMaverick/BDSD#6 (seção 3), conferido pela dupla em 03/12/2026; o DDL não mudou | 30/11/2026 | enviado ao grupo | não corrigido |
| E-05 | média | Problema documental. O anexo do grupo diz que atende ao CA-050 do DR-BD-002, que pede nove bancos com credenciais próprias, mas o serviço usa um banco com um schema por serviço | DR-BD-002 §13 (CA-050); `compose.demo.yml:14`; `test_isolamento_entre_schemas_como_no_ca_60`; a zzMaverick/BDSD#6 descreve o isolamento como "por schema e usuário" (conferido em 03/12/2026) | 30/11/2026 | enviado ao grupo | não corrigido |
| E-08 | média | A outbox publica um evento por transação; backlog de 1,6 mil a 2,6 mil eventos e `negociacao_fechada` atrasado mais de 90 s sob carga | `kafka.py:_publicar_um`; `evidencias/k6_summary.json` | 30/11/2026 | corrigido e confirmado no reteste | 02/12/2026, commit `1f5cb3e` (confirmado em 03/12/2026: fila zerada após o k6) |
| E-09 | média | Limitação do ambiente. Leituras com p95 de 750 ms (limite 500 ms); no reteste, 812,6 ms | `evidencias/k6_summary.json`; `evidencias/k6_summary_9e8c7c9.json` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-10 | média | Limitação do ambiente. 10,4 s para fechar depois que as réplicas sobem (limite 5 s); no reteste, 9,7 s. Mesma gravidade do E-09, pois os dois fazem um critério obrigatório falhar | `evidencias/run_57b.log`; `evidencias/run_57b_9e8c7c9.log` | 30/11/2026 | enviado ao grupo | não corrigido |
| E-06 | baixa | Nada expurga `idempotency_keys` e `processed_events` | `test_sem_rotina_de_expurgo_para_idempotencia_e_eventos` | 30/11/2026 | corrigido e confirmado no reteste | 02/12/2026, commit `e432ccb` (confirmado em 03/12/2026) |
| E-07 | baixa | `listar_vencidas` roda a cada segundo por réplica com varredura sequencial | leitura do código; só vale com volume maior, por isso não foi enviado ao grupo | 30/11/2026 | aberto | não corrigido |
| E-11 | média | `validar-operacao.sh` quebra com finais de linha CRLF e com o comando `date` do uutils; a `app2` falha ao reiniciar sob carga (28 falhas em 62 requisições) | `evidencias/`; item (a) corrigido em `71bab9a`; item (b) não reproduzido pelo grupo e não verificado por nós | 30/11/2026 | enviado ao grupo | 02/12/2026, commit `71bab9a` (parcial, só o item (a)) |
| R-01 | risco | `deploy-negociacao.yml` publica na AWS sem rodar testes | `.github/workflows/deploy-negociacao.yml:66`; `test_ci_deploy.py` | 30/11/2026 | corrigido e confirmado no reteste | 03/12/2026, commit `570f581` (merge `9e8c7c9`) |

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#44](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/44) | 30/11/2026 | Migração 0001 apaga linhas e o anexo de DDL omite cinco diferenças do DR-BD-002 (E-02, E-04, E-05) | Corrigido em `9fb0168` (02/12/2026); a dupla confirmou a migração em 03/12/2026. Em 03/12/2026 o grupo informou que o anexo virou a issue pública zzMaverick/BDSD#6, e a dupla conferiu que a seção 3 documenta os cinco desvios e descreve o isolamento como "por schema e usuário". O DDL não mudou, e a issue segue aberta, à espera do grupo de Banco |
| [#45](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/45) | 30/11/2026 | Outbox publica um evento por transação (E-08) | Corrigido em `1f5cb3e` (02/12/2026), com a fila zerada após o k6. O grupo fechou a issue em 03/12/2026 |
| [#46](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/46) | 30/11/2026 | Reteste na AWS dos critérios NEG-CA-57 e NEG-CA-58 (E-09, E-10) | O grupo informou em 03/12/2026 que não consegue repetir na AWS (RDS sem o schema `negociacao`, JWKS do Identity com 502). A dupla repetiu no notebook: continua não atendido. Aberta |
| [#47](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/47) | 30/11/2026 | Deploys sem testes (R-01) | Corrigido em `570f581` (02/12/2026), com a primeira execução do workflow aprovada segundo o grupo. A dupla confirmou por `test_ci_deploy.py`. O grupo fechou a issue em 03/12/2026 |
| [#48](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/48) | 30/11/2026 | Expurgo de idempotência e eventos (E-06) | Corrigido em `e432ccb` (02/12/2026). O grupo fechou a issue em 03/12/2026 |
| [#49](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/49) | 30/11/2026 | Roteiro `validar-operacao.sh` (E-11) | Item (a) corrigido em `71bab9a`; o grupo não reproduziu o item (b) e pediu o log do gateway da dupla. O grupo fechou a issue em 03/12/2026, com a ressalva de que o item (b) não foi reproduzido nem repetido por nós |

## 7. Limites desta avaliação
- Parte dos 63 critérios foi aprovada por testes do próprio repositório, escritos junto com o código; a dupla acrescentou testes independentes nos pontos de concorrência, idempotência, rateio, migração e isolamento.
- Todos os tempos vieram de um notebook, com a stack e o k6 na mesma máquina.
- Uma única geração do serviço foi avaliada.
- Os serviços reais de Identity, Produtos, Fornecimento, Demanda e Logística não participaram do fluxo integrado.
- O atraso do evento `negociacao_fechada` sob carga (E-08) não foi medido de novo no reteste, que só confirmou a fila zerada.
- Os 88 testes da dupla têm 5 falhas ligadas a achados abertos, e o commit `f026fc9` (correções do code review da outbox, do expurgo e da migração 0001) está dentro do commit retestado.

## 8. Como reproduzir
Pasta `docs/portal-b2b-mercado-negociacao-pedidos/tests-qa/` do repositório de QA. Comando: `python -m pytest -p no:cacheprovider -q -rf .` dentro da pasta. Os testes de carga e de falha estão em `docs/portal-b2b-mercado-negociacao-pedidos/evidencias/scripts/`. O `ao-vivo.ps1` (rodada leve) fica na pasta de trabalho da dupla, fora do repositório.
