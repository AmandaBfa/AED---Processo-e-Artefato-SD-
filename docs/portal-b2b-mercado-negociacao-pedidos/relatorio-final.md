# Relatório de QA: Mercado, Negociação/Leilão e Pedidos

**Disciplina:** Sistemas Distribuídos. **Professor:** André Luiz Barreto Esperidião.
**Equipe avaliadora:** Grupo de Testes (QA), dupla 02: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno.
**Equipe avaliada:** grupo de Mercado, Negociação/Leilão e Pedidos (contato: Brunno Alexcson de Carvalho).
**Objeto:** `brunnoalexcson/portal-b2b-mercado-negociacao-pedidos`, commit `e21df5f` (ESP-MRC-001 v0.14, ESP-NEG-001 v1.7 e ESP-PED-001 v2.3), e o pacote SQL `Portal_B2B_PostgreSQL_17_6.zip` (DR-BD-002 v1.0), referência do schema da Negociação.

**Reteste de 30/11/2026 (commit `e20c75b` do Pedidos):** a suíte do Pedidos passou a 109 aprovados e 21 pulados (linha de base: 86 e 6), os testes independentes da dupla ficaram em 79 aprovados e 9 falhas (linha de base: 76 e 12), o E-01 foi corrigido e não houve regressão. O `deploy-pedidos.yml` também passou a rodar os testes Node do cliente de UX antes do push; o padrão do teste `test_ci_deploy.py` foi ampliado para reconhecer os testes de Pedidos, e o risco R-01 continua valendo só para os deploys de Negociação e Mercado. Novo reteste do Mercado no commit `f118385` (métricas no formato Prometheus, migração `0003_outbox_traceparent` e cinco dependências de OpenTelemetry): sem regressão, com 79 aprovados e 9 falhas nos testes da dupla (as mesmas de antes) e a suíte do Mercado sem falhas e com 4 pulados; os testes com Docker, Postgres e Redpanda não foram reexecutados. O commit reforça o R-01, porque o deploy do Mercado mudou dependências e banco e continua sem rodar testes. As contagens de conformidade acima permanecem as medidas no commit `e21df5f`; os testes que exigem Docker não foram reexecutados. Reteste de 02/12/2026 (commit `3fb68a6` do Mercado): o `deploy-mercado.yml` passou a rodar a suíte e o fluxo real antes de qualquer passo da AWS (linhas 42 a 54), e a falha de `test_ci_deploy.py` para esse workflow deixou de ocorrer; nos testes da dupla ficaram 80 aprovados e 8 falhas (linha anterior: 79 e 9), a suíte do Mercado segue com 211 aprovados e 4 pulados, e não houve regressão. O R-01 fica restrito ao `deploy-negociacao.yml`, que continua sem rodar testes antes do push. O estado do job de CI relatado pelo grupo na execução #5 não foi verificado pela dupla, e os testes com Docker não foram reexecutados.
**Data da avaliação:** 30 de novembro de 2026.

## Parecer

**Aprovado com ressalvas.** A ressalva principal é o CA-050 do DR-BD-002, que o próprio documento classifica como crítico e que não é atendido (banco único em vez de nove). Dos 211 critérios de aceitação avaliados, 208 estão atendidos (98,6%; limite inferior de confiança de 96,4%), todos executados em ambiente real: PostgreSQL 17.6, Redpanda, Nginx, duas réplicas por serviço e carga com k6. Além disso, os três serviços reais rodaram juntos dentro do kit completo da infraestrutura (34 containers, Postgres com réplica e três brokers Redpanda), e os oito cenários do roteiro integrado do próprio grupo passaram de ponta a ponta (seção 2.2). Três critérios não são atendidos ou ficam parciais (BD-CA-050, NEG-CA-57 e NEG-CA-58) e há doze achados registrados, dos quais um (E-01) foi corrigido no reteste de 30/11/2026 (nenhum de perda de dados em operação normal). As recomendações estão na seção 3.

O repositório avaliado não foi alterado. As evidências, a matriz de rastreabilidade e os testes independentes acompanham este relatório nesta pasta.

## 1. Método

Hipótese nula H0: a conformidade entre documento e software é menor que 85%. Hipótese alternativa H1: é igual ou maior que 85%. O nível de significância é alfa = 0,05, e a regra de decisão, fixada antes das medições finais, é rejeitar H0 quando o limite inferior unilateral de 95% (Clopper-Pearson exato) for igual ou superior a 85%. A unidade de análise é o critério de aceitação. A amostra é uma única geração de código por serviço (n = 1) e, como os critérios saem do mesmo documento, eles não são independentes entre si; por isso o intervalo é otimista e deve ser lido junto com as ameaças à validade (seção 5).

Conformidade = requisitos obrigatórios atendidos ÷ total × 100. Critérios parcialmente reproduzidos contam como não atendidos e aparecem à parte. Os requisitos obrigatórios usados são os critérios de aceitação (CA) dos quatro documentos: DR-BD-002 (50), ESP-MRC-001 (59), ESP-NEG-001 v1.7 (63) e ESP-PED-001 (39). O status de cada CA está na [matriz de rastreabilidade](matriz-rastreabilidade.md).

Passos executados: (1) clone e extração em pastas novas; (2) reexecução das suítes do próprio repositório; (3) extração dos CAs por script e ligação a testes por docstring e nome; (4) testes novos em `tests-qa/`, rodando em PostgreSQL 17.6 nativo descartável e, para os critérios de integração, na stack real do Docker (Postgres 16, Redpanda, Nginx e duas réplicas) com k6, contra o contrato lido do próprio Markdown do DR-BD-002, sem valores fixos que façam o teste passar.

## 2. Resultado da conformidade

| Artefato | Atendidos | Total | Razão | Limite inferior 95% |
|---|---:|---:|---:|---:|
| SQL do zip contra o DR-BD-002 | 49 | 50 | 98,0% | 90,9% |
| Mercado (ESP-MRC-001 v0.14) | 59 | 59 | 100% | 95,0% |
| Negociação (ESP-NEG-001 v1.7) | 61 | 63 | 96,8% | 90,3% |
| Pedidos (ESP-PED-001 v2.3) | 39 | 39 | 100% | 92,6% |
| **Conjunto** | **208** | **211** | **98,6%** | **96,4%** |

Limite inferior: Clopper-Pearson exato, unilateral de 95%. Em todos os artefatos o limite fica acima de 85%, então H0 (conformidade abaixo de 85%) é rejeitada em cada um e no conjunto.

Não atendidos ou parciais (3): BD-CA-050 (banco único; o próprio DR-BD-002 §13 registra assim), NEG-CA-57 (parcial) e NEG-CA-58 (leitura acima do limite neste ambiente). Parcial vale zero na conta.

### 2.1 Critérios de integração da Negociação (NEG-CA-55 a 61)

| CA | Resultado | Evidência (stack real: Postgres, Redpanda, Nginx e duas réplicas) |
|---|---|---|
| NEG-CA-55 | Atendido | `test_fluxo_real::test_compra_imediata_com_cinco_entregas_repetidas` passou: cinco entregas repetidas geram uma mensagem |
| NEG-CA-56 | Atendido | 50 lances simultâneos pelo gateway: 13 aceitos (201) e 37 recusados (422), nenhum 5xx; sequências de 1 a 13 sem buracos, valores crescentes, melhor lance é o maior, 13 mensagens em `lance_realizado` |
| NEG-CA-57 | Parcial | Réplicas no ar: 1 mensagem, 991 ms depois de `dataFim` (atendido). Réplicas paradas e subindo depois: 1 mensagem, mas 10,4 s depois de subir (limite 5 s) |
| NEG-CA-58 | Não atendido neste ambiente | Lances p95 289,7 ms e 5xx 0% atendem. Leituras p95 750 ms contra 500 ms |
| NEG-CA-59 | Atendido | Broker parado, lance 201 fica pendente na outbox, `app1` encerrada, broker volta: o `eventId` gravado chega ao tópico e há 1 cópia |
| NEG-CA-60 | Atendido | `svc_negociacao` lê `negociacao.lance`; ler `pedidos.pedido` dá `permission denied for schema pedidos`; nenhuma FK fora do schema; no máximo 5 conexões por réplica durante o k6 |
| NEG-CA-61 | Atendido | Queda e volta do Redpanda e do PostgreSQL: 503 em 4,14 s e 4,26 s, 200 de novo em 8,10 s e 6,31 s (limite 10 s), `/health` sempre 200 |

Ressalvas:

1. Para Mercado, Negociação e Pedidos, "atendido" nos CAs 01 a 54, 62 e 63 quer dizer que o teste da própria suíte do repositório passou (206, 190 e 86 testes, mais 4, 6 e 92 testes de fluxo real no Docker). Essa suíte foi gerada junto com o código; os testes de `tests-qa/` são independentes.
2. As medições de tempo (CA-57 e CA-58) vieram de um notebook com WSL2, com k6, Postgres, Redpanda e as duas réplicas na mesma máquina. Na AWS os números podem ser outros.
3. O CA-050 do DR-BD-002 é crítico e não está atendido; 98% no banco não equivale a aprovação da arquitetura distribuída.
4. A medição anterior do grupo de QA (40 de 40 CAs na Negociação) usou uma versão anterior da especificação, com 40 CAs; a v1.7 tem 63.
5. Conformidade e cobertura de execução são medidas diferentes. Ao fim desta rodada os 211 critérios foram executados (cobertura de 100%). Durante o dia a Negociação ia de 56/63 a 61/63 só porque os critérios de integração foram executados mais tarde, depois da instalação do Docker. A conformidade final é a da tabela; ela não mede o que não foi executado.
6. Todos os critérios pesam igual na fórmula. O CA-050 é crítico segundo o DR-BD-002 e não é atendido, e por isso o parecer é "aprovado com ressalvas" e não "aprovado".

### 2.2 Fluxo integrado no kit completo

**Ambiente.** O kit `portal-b2b-kit-infra` (cópia em `repositorios-analisados`, iniciado por `iniciar-portal.sh`) subiu com 34 containers: nove serviços de referência com duas réplicas cada, gateway, frontends, PostgreSQL primário e réplica, Redis, três brokers Redpanda, Prometheus, Grafana, Loki, Jaeger, Alertmanager, Uptime Kuma, pgAdmin, Kafka UI e a interface de UX/UI (`/dashboard`, 200, com dados simulados). Sobre ele, as seis réplicas de referência de Mercado, Negociação e Pedidos foram trocadas pelas reais (`compose.mercado.yml`, `compose.negociacao.yml` e `compose.pedidos.yml` do repositório avaliado), com as migrações das três roles concluídas e um emissor de tokens de teste no lugar do Identity. Produtos, Fornecimento e Demanda foram simulados pelo roteiro, que publica os eventos no formato dos contratos.

**Resultado.** Os oito cenários do `validacao/roteiro_integrado.py` do próprio grupo passaram:

| Cenário | Resultado observado |
|---|---|
| `direta` | Mercado abre, Negociação recebe, Pedidos cria o pedido temporário, a reserva confirma, contraproposta de 7,00 e aceite: `VENDA_CONCLUIDA` de 70,00. Aceite antes da reserva: 409 |
| Compra imediata (dentro de `direta`) | Fecha sozinha ao confirmar a reserva: `ENCERRADO` a 8,00 e `VENDA_CONCLUIDA` de 40,00 |
| `leilao` | Aceites dos dois fornecedores, `leilao_iniciado`, `AGUARDANDO_RESERVAS` com dois pedidos temporários, reservas confirmadas, `ABERTO`, dois lances (201) |
| `fechar` | Com o `data_fim` adiantado, `ENCERRADO` com o Comprador B a 671,65; rateio 444,40 + 227,25 = 671,65, igual ao lance; Mercado em `CONCLUIDA` |
| `recusada` | Reserva recusada: Pedidos `CANCELADO` (`ESTOQUE_INSUFICIENTE`), Negociação `RECUSADO`, Mercado `SEM_ACORDO` e saldo da demanda restaurado |
| `leilao-recusa` | Uma oferta recusada: lote recalculado de 100 para 60 (preço inicial 780,00 para 480,00) e leilão `ABERTO` |
| `leilao-sem-lance` | Duas reservas confirmadas, leilão `ABERTO` sem lances |
| `deserto` | Com o `data_fim` adiantado: `DESERTO`, os dois pedidos `CANCELADO` (`NEGOCIACAO_SEM_VENDA`), Mercado `SEM_ACORDO` |

Evidências em `evidencias/integrado/` (log dos cenários, saúde do kit e scripts). O passo de adiantar o `data_fim` no banco é o que o próprio `relatorio-integrado.md` do grupo indica, porque o leilão do roteiro dura 120 minutos.

**Limites.** Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram (as réplicas do kit são de referência, e o `/health/ready` delas é fixo, como o relatório de QA da Infraestrutura já apontou); a interface de UX/UI foi só conferida (200), sem teste funcional.

## 3. Tabela de erros

Legenda de evidência: **Executado** (reproduzido nesta rodada), **Estático** (leitura de arquivo e linha) e **Inferência** (depende de algo que não consegui executar).

| ID | Sev. | Requisito violado | Evidência | Esperado × obtido | Como reproduzir | Sugestão |
|---|---|---|---|---|---|---|
| E-01 | Corrigido em e20c75b, verificado por `test_contratos_cruzados.py` (3 falhas anteriores agora aprovadas, 24 casos aprovados). Gravidade original: Média (inferência) | Fontes em conflito: ESP-MRC-001 §7.3 e `docs/pedidos/requisitos.md:448`. O D1 da ESP-NEG-001 cobre só o envelope, não o payload | Executado: 3 falhas em `test_contratos_cruzados.py`. `docs/pedidos/requisitos.md:448` exige `tipoTransporte` em `produto_cadastrado` e `produto_atualizado` e `origem` em `fornecimento_criado`; o schema do Mercado exige `cadastradoEm`, `atualizadoEm`, `preco`, `quantidadeDisponivel` e `criadoEm` | Esperado: o mesmo tópico ter um contrato que os dois consumidores aceitem. Obtido: o exemplo de Pedidos é rejeitado pelo schema do Mercado nos três tópicos (`'preco' is a required property`, `'cadastradoEm' is a required property`, `'atualizadoEm' is a required property`) | `pytest tests-qa/test_contratos_cruzados.py` | Publicar o contrato do produtor (Produtos e Fornecimento) com a união dos campos e fazer os dois consumidores validarem o mesmo schema. Inferência: se o produtor real enviar só um dos formatos, o outro serviço manda a mensagem para a DLT |
| E-02 | Média | DR-BD-002 §3 (L39): "Não incluir DROP DATABASE, DROP SCHEMA, DROP TABLE, TRUNCATE" | Executado: `test_migracao_0001_nao_apaga_linhas_existentes`. `0001_negociacao.py:15` faz `DROP TABLE IF EXISTS negociacao.negociacao, lance, idempotency_keys, processed_events` | Esperado: abortar ou preservar quando as tabelas homônimas têm linhas. Obtido: `alembic upgrade head` termina com código 0 e as linhas inseridas em `negociacao.negociacao` e `idempotency_keys` somem sem aviso | `pytest tests-qa/test_negociacao_migracoes.py -k apaga` | Trocar o DROP por uma checagem que aborte se houver linhas (`SELECT 1 ... LIMIT 1`), ou mover a limpeza para o `01-init.sql` do kit. O anexo do Caio documenta o DROP, mas não o risco |
| E-04 | Média | Anexo do Caio promete "mantivemos os 7 nomes" e lista as diferenças com o DR-BD-002; DR-BD-002 §4.7 define o contrato de `processo_negociacao` | Executado: `test_desvios_nao_documentados_no_anexo_do_caio` lista 5 desvios que o anexo não cita: `modo` e `status` viraram `text` (DR: `VARCHAR(20)`), `modo` ficou `NOT NULL` (DR: aceita NULL), `status` sem `DEFAULT 'ABERTO'`, `data_inicio` sem `DEFAULT NOW()`. Linhas `0001_negociacao.py:20-25` | Esperado: toda diferença documentada com motivo. Obtido: 5 diferenças só visíveis lendo o DDL | `pytest tests-qa/test_negociacao_migracoes.py -k desvios` | Acrescentar as 5 linhas à tabela do anexo, ou alinhar o DDL. São ajustes coerentes com o serviço (o estado inicial é `AGUARDANDO_RESERVAS`, não `ABERTO`), faltou registrá-los |
| E-05 | Média (documental) | DR-BD-002 CA-050 e §13: "Nove bancos com credenciais próprias impedem acesso entre domínios" | Executado: `test_isolamento_entre_schemas_como_no_ca_60` passa (42501 ao ler outro schema, nenhuma FK externa). Estático: `compose.demo.yml:14` usa o mesmo banco `portal_b2b` para o serviço | Esperado para CA-050: um banco por domínio. Obtido: um banco, um schema e uma role por serviço. O isolamento por role funciona, mas o anexo escreve que isso "atende ao CA-050" | `pytest tests-qa/test_negociacao_migracoes.py -k isolamento` | Reescrever como "atende ao isolamento por schema e role (NEG-CA-60); CA-050 continua dependendo de revisão do DR-BD-002 §13" |
| E-06 | Baixa (inferência) | ESP-NEG-001 §6.1 (L323): `idempotency_keys` com validade de 24 h; RN-18 | Executado: `test_sem_rotina_de_expurgo_para_idempotencia_e_eventos` não encontra nenhum `DELETE` no código. Só o replay ignora registros vencidos (`dominio.py:450`); `processed_events` e `outbox` confirmados também não são apagados | Esperado: limpeza periódica. Obtido: as três tabelas só crescem | `pytest tests-qa/test_negociacao_migracoes.py -k expurgo` | Tarefa de expurgo no agendador existente (`main.py:agendar`). Não medi o impacto; depende do volume |
| E-07 | Baixa (desempenho, sem medição de tempo) | Nenhum requisito de índice no schema `negociacao`; NEG-CA-58: leituras acima do limite no k6 (E-09) | Executado: `test_explain_das_consultas_reais_do_adaptador`, com 50 mil linhas, `listar_vencidas` e `listar_negociacoes` usam `Seq Scan`. O agendador chama `listar_vencidas` a cada 1 s por réplica (`main.py:agendar`) | Esperado: consulta periódica com índice. Obtido: varredura completa a cada segundo. Nenhuma consulta filtra `produto_id` | `pytest -s tests-qa/test_negociacao_migracoes.py -k explain` | Ver `resposta-caio.md`: índice parcial só se o CA-58 acusar, e não `idx_negociacao_produto` |
| E-08 | Média | ESP-NEG-001 RN-19 e RN-21 (publicação transacional) e NEG-CA-57 | Executado: com 1.599 a 2.575 eventos pendentes na outbox após o k6, 20 s depois restavam 347 a menos (cerca de 17 eventos/s no total). O `negociacao_fechada` de um leilão encerrado ficou sem publicar por mais de 90 s (`tentativas=0`) porque entrou atrás do backlog. `kafka.py:_publicar_um` envia um evento por transação (`send_and_wait`, `LIMIT 1`) | Esperado: a outbox acompanhar o ritmo de lances aceitos. Obtido: o backlog cresce durante a carga e atrasa todos os eventos, inclusive o de encerramento. Depende da máquina (WSL2 com k6 e a stack juntos) | Rodar o k6 do CA-58 e depois `select count(*) from negociacao.outbox where confirmado_em is null` a cada 20 s | Publicar em lote (vários eventos por transação ou um envio por chave) e medir na AWS |
| E-09 | Média (depende do ambiente) | NEG-CA-58: p95 das leituras de 500 ms ou menos | Executado: k6 (30 s de aquecimento, 2 min de lances com 20 usuários, 2 min de leituras com 200 usuários, 100 leilões e 1.100 negociações): lances p95 = 289,7 ms (limite 1000), 5xx = 0%, todos os 87.906 checks ok, mas leituras p95 = 750,0 ms | Esperado: leituras com p95 de 500 ms ou menos. Obtido: 750 ms. O CA-60 limita o pool a 5 conexões por réplica, o que enfileira 200 leitores | `k6 run evidencias/scripts/ca58.js` com a stack de `compose.demo.yml` | Repetir na AWS do kit antes de concluir; se persistir, reduzir as duas consultas da listagem (SELECT e `count(*)`) a uma e criar índice para `listar_negociacoes` |
| E-10 | Baixa (depende do ambiente) | NEG-CA-57, segundo cenário: até 5 s depois de as réplicas subirem | Executado (`evidencias/run_57b.log`): com o backlog zerado, o leilão vencido fechou ao subir as réplicas e saiu exatamente 1 mensagem, mas 10,4 s depois do `compose start` | Esperado: até 5 s. Obtido: 10,4 s. O primeiro cenário (réplicas no ar) passou com 991 ms | `bash evidencias/scripts/run_57b.sh` | Medir a partir da prontidão e não do `compose start`; reduzir a espera de rebalanceamento do grupo de consumo na subida |
| E-11 | Baixa | Roteiro `validacao/validar-operacao.sh` do próprio grupo | Executado: (a) quebra de linha CRLF no Windows e `date +%s%3N` em sistema com `date` do uutils (devolve nanossegundos) fazem o roteiro falhar logo na prontidão inicial; (b) com tudo certo, a queda e a volta do broker (4,14 s e 8,10 s) e do banco (4,26 s e 6,31 s) ficam dentro de 10 s, mas ao reiniciar a `app2` sob carga houve 28 falhas em 62 requisições (a `app1` teve 0) | Esperado: roteiro portátil e reinício de réplica sem falhas. Obtido: depende de Linux/GNU e a `app2` falha | `evidencias/ca61.log` | Gravar o script com LF (`.gitattributes`), trocar `%3N` por `python3 -c` e conferir o `proxy_next_upstream` do gateway no reinício |
| E-12 | Média | Kit de infraestrutura (grupo de Infra): integração com os serviços reais | Executado: o `.env.example` do kit define `KAFKA_BOOTSTRAP_SERVERS=rp-0:19092,rp-1:19092,rp-2:19092`, a porta externa dos brokers, que anuncia `localhost:19092` a `19094` (`docker-compose.yml:93`, `118` e `141`). Com esse valor, as réplicas reais tentam conectar em `localhost` dentro da rede do Docker e ficam em 503 `DEPENDENCIA_INDISPONIVEL` (log: `Unable connect to node ... ('::1', 19093)`) | Esperado: serviços na rede do kit alcançam o Kafka. Obtido: só alcançam com `rp-0:9092,rp-1:9092,rp-2:9092`, o listener interno | `evidencias/integrado/` (o ambiente usado já traz a correção) | Usar a porta interna 9092 no `.env.example` para serviços em container e deixar a 19092 só para clientes no host |
| E-13 | Baixa | Kit de infraestrutura: tópicos | Executado: o kit atual não cria `pedido_temporario_solicitado` (a Negociação publica e Pedidos consome) nem `demanda_cancelada`; a dupla criou os dois por `rpk` antes dos cenários. Sem o primeiro, a Negociação não consegue abrir as reservas | Esperado: o `init_topics.sh` cria os tópicos dos contratos. Obtido: faltam 2 dos 22 tópicos conferidos | `rpk topic list` no broker `rp-0` | Acrescentar os dois tópicos ao `init_topics.sh` |

Risco registrado, sem requisito violado (por isso fora da tabela): `.github/workflows/deploy-negociacao.yml:66` faz `docker push` e aciona o SSM na EC2 sem rodar testes (o `deploy-mercado.yml` foi corrigido no commit `3fb68a6`, verificado por `test_ci_deploy.py[deploy-mercado.yml]`), e o estágio `runtime` dos Dockerfiles não copia nada do estágio `test`; `deploy-pedidos.yml` roda a suíte antes (linha 45). Nenhuma das três especificações exige CI. Três merges recentes saíram com `[skip ci]`. Evidência executada: `tests-qa/test_ci_deploy.py` (1 falha, a de Negociação).

Observações sem defeito: o SQL do zip passou nas 23 verificações do contrato e o executor original dele fechou 49 de 50 no PostgreSQL 17.6; 50 lances simultâneos, idempotência, rateio exato, eventos emitidos pela Negociação nos schemas dos consumidores e as propriedades das regras puras (3.000 entradas aleatórias) também passaram; os testes de Postgres do Pedidos passaram.

## 4. Lacunas

- Sem lacuna de execução nos critérios de aceitação: os 7 critérios de integração da Negociação foram executados (seção 2.1) e os três serviços foram executados juntos no kit completo (seção 2.2).
- Ficaram fora do fluxo integrado: Identity real (a dupla usou um emissor de tokens de teste), Produtos, Fornecimento, Demanda e Logística reais, e o teste funcional da interface de UX/UI. As réplicas de referência do kit para esses serviços têm `/health/ready` fixo.
- O Docker rodou numa cópia do Ubuntu em WSL2 (Docker Engine 29.1.3), não no Docker Desktop. O k6 é o v0.55.0.
- Os tempos do CA-57 e do CA-58 são de uma máquina só; recomendo repetir na AWS do kit antes de tratar E-09 e E-10 como defeitos do serviço.
- O executor `06_executar_testes.py` do zip trava no Windows (`capture_output` em `pg_ctl start`: o postmaster herda os pipes). A dupla rodou uma cópia com `stdout` em `DEVNULL`; em Linux não há o problema.
- O repositório de Compra e Demanda não traz especificação, então não há critérios para medir (ver o relatório dele).
- `pandoc` não existe na máquina, então não há `.docx`.

## 5. Ameaças à validade

- **Circularidade.** Para os critérios 01 a 54, 62 e 63 de Mercado, Negociação e Pedidos, "atendido" significa que o teste da própria suíte do repositório passou. Essa suíte foi gerada junto com o código, então concordância entre as duas não prova independência. Só o banco (verificado pelos testes e pelo executor do pacote), os critérios de integração NEG-CA-55 a 61 e os 88 testes de `tests-qa/` foram executados pela dupla.
- **Amostra mínima.** Há uma única geração de código por serviço (n = 1). O resultado descreve esse software, não a capacidade do processo de gerar código com 85% ou mais de conformidade de forma repetida.
- **Independência entre critérios.** Os critérios vêm do mesmo documento e do mesmo código; o intervalo de Clopper-Pearson supõe independência e, por isso, é otimista.
- **Ambiente único.** Os tempos do NEG-CA-57 e do NEG-CA-58 vieram de um notebook com WSL2, com a stack e o k6 na mesma máquina. Em AWS os números podem diferir.
- **Sem grupo de controle.** Não há uma geração sem o documento estruturado para comparar; a comparação com a medição anterior do grupo de QA usou uma versão diferente da especificação.
- **Escopo.** Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram do fluxo integrado.

## 6. Melhorias propostas ao processo e ao artefato

Os achados dizem como o processo de requisitos e o modelo do documento (ERS-LLM) deveriam mudar, além do que cada serviço precisa corrigir.

1. **Contrato único por tópico.** O E-01 (Mercado e Pedidos exigem campos diferentes nos mesmos tópicos) mostra que o modelo não obriga a registrar o contrato de um evento num só lugar. Acrescentar ao modelo uma seção de catálogo de eventos com o schema canônico, e exigir que cada serviço cite o schema em vez de reescrevê-lo.
2. **Ambiente de referência para critérios de tempo.** Os critérios NEG-CA-57 e NEG-CA-58 fixam limites (5 s e 500 ms) sem dizer em que ambiente valem. Exigir no modelo que todo critério de desempenho declare máquina, carga e método de medição.
3. **Critérios com peso.** Todos os critérios valem o mesmo, mas alguns são críticos (CA-050). O modelo deve marcar a criticidade e a fórmula de conformidade deve ter uma condição de aprovação separada para os críticos.
4. **Especificação antes do código.** Compra e Demanda gerou código sem especificação no modelo, e por isso não há critério a medir. Tornar a especificação aprovada (gate G1) pré-requisito da geração, como no processo ERS-LLM.
5. **Anexos de DDL com todas as diferenças.** O E-04 mostra que as diferenças em relação ao DR-BD-002 foram listadas de forma incompleta. Incluir no modelo uma tabela obrigatória de desvios (item, valor de referência, valor adotado, motivo) conferida por script.
6. **Verificação independente da suíte gerada.** Para reduzir a circularidade, reservar uma amostra dos critérios (por exemplo, 20%) para teste escrito por quem não gerou o código.
7. **Geração repetida.** Para testar a hipótese do processo, e não de um software, repetir a geração do código algumas vezes a partir do mesmo documento e relatar a média e o intervalo, como o grupo de QA fez com seis gerações.
