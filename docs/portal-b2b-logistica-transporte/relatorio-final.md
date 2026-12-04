# Relatório Final de QA — Logística e Transporte

## 1. Identificação do projeto

- **Disciplina:** Sistemas Distribuídos (2026)
- **Sistema:** Portal B2B Distribuído
- **Entrega sob teste:** Grupo 5 — Logística e Transporte ([ArrozbR/portal-b2b-logistica-transporte](https://github.com/ArrozbR/portal-b2b-logistica-transporte))
- **Repositório de QA:** [AmandaBfa/AED---Processo-e-Artefato-SD-](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-)
- **Responsável pela auditoria:** Nicole Gomes C Yssob (Grupo de Teste/QA)
- **Data da avaliação:** 04/12/2026

## 2. Objetivo da avaliação

Auditar a entrega de Logística e Transporte quanto à conformidade com as especificações oficiais (`ESP-LOG-001` e `ESP-TRP-001`) e requisitos transversais do kit de infraestrutura, revalidar as correções publicadas para os dois defeitos da rodada anterior (30/11/2026), executar testes unitários, de regressão, de integração distribuída, de carga e testes complementares de borda/segurança, e produzir evidências reproduzíveis para decisão de qualidade.

## 3. Escopo do QA

**Dentro do escopo:**
- Microsserviços `logistica-service` (`services/logistica-service/`), `transportadoras-service` (`services/transportadoras-service/`) e biblioteca compartilhada `comum/` (`comum/comum/`).
- Migrações SQL dos schemas `logistica` e `transportadoras`, contratos JSON Schema, publicação via Outbox, consumo idempotente e DLT, autenticação JWT (RS256/HS256 e fallback JWKS), suporte Kafka `PLAINTEXT`/`SASL_SSL`, concorrência entre réplicas, failover, testes de carga (`k6`) e testes complementares de QA.

**Fora do escopo:**
- Auditoria de código de outros grupos do Portal B2B. Componentes externos (`portal-b2b-kit-infra`, `Identity-Service`, `pedidos-service`, `BDSD`) foram consultados apenas para caracterizar impedimentos de integração.

## 4. Arquitetura resumida do sistema

O módulo adota arquitetura orientada a eventos com dois microsserviços Python/FastAPI executados em **duas réplicas cada** (`logistica-1/2` nas portas `8108/8118` e `transportadoras-1/2` nas portas `8109/8119`) atrás de um gateway Nginx (`portal`, porta `8088`):

- **Persistência:** PostgreSQL 16 (`portal_b2b`, porta local `15432`), schemas isolados `logistica` (`svc_logistica`) e `transportadoras` (`svc_transportadoras`), `DB_POOL_MAX=5` conexões por instância.
- **Mensageria:** Redpanda `v24.2.7` (porta local `29092`), padrão **Transactional Outbox** (`pg_try_advisory_xact_lock`), consumo idempotente com tabela `processed_events`, 3 retentativas (1 s, 2 s, 4 s) e DLTs (`logistica.dlt`, `transportadoras.dlt`).
- **Tópicos:** `pedido_criado`, `pedido_atualizado`, `solicitacao_frete_criada`, `cotacao_recebida`, `frete_selecionado`, `rastreio_atualizado`, `entrega_concluida`, `frete_indisponivel`, `relogio_ajustado`, `empresa_cadastrada`.
- **Concorrência e consistência:** gravação condicional (`UPDATE ... WHERE`) para escolha de frete e reserva de frota, `FOR UPDATE SKIP LOCKED` em rotinas agendadas, relógio virtual lido do banco sem cache, e trava consultiva por pedido (`pg_advisory_xact_lock` / `pg_try_advisory_xact_lock`) para serializar eventos do mesmo pedido vindos de tópicos distintos.
- **Serviços de apoio locais:** `usuarios-falso` (emite RS256/JWKS no formato do `Identity-Service`) e `pedidos-falso` (simula o `pedidos-service`), ambos opcionais.

## 5. Versão e commit avaliados

- **Cópia originalmente presente na `main` do repositório de QA (`348cda6`):** `107b6aa57e8f918b2d7777e36ca242a02f574c26` (`107b6aa`).
- **Commit de origem sincronizado via workflow `sync-qa.yml` (branch `qa/sincronizacao-1fc34a0d09e709480f114740b551239b92327916`, commit QA `3f6ec15`):** **`a3c25a226e187b439b25551de5d60ec52b19a48a`** (`a3c25a2`).
- **Alterações incorporadas entre `107b6aa` e `a3c25a2` (2 commits de 04/12/2026 às 13:12 BRT):**
  1. `78c1698` — fallback de múltiplos endereços JWKS em `comum/comum/auth.py`, suporte a Kafka com TLS/SCRAM (`SASL_SSL`) em `comum/comum/kafka.py`, ampliação de `comum/tests/test_auth.py` (+5 testes) e adição de `comum/tests/test_kafka.py` (+8 testes).
  2. `a3c25a2` — atualização de `ESP-LOG-001` (v1.11), `ESP-TRP-001` (v1.7), `CLAUDE.md`, `04-analise-do-kit.md`, `07-relatorio-tecnico.md` e inclusão de `docs/explicacoes/22-kafka-com-senha-e-jwks-da-autenticacao.md`.

## 6. Ambiente de testes

| Componente | Versão / Configuração |
| :--- | :--- |
| Sistema Operacional | Windows 11 (`Microsoft Windows NT 10.0.26200.0`, PowerShell 5.1) |
| Git / GitHub CLI | Git `2.51.0.windows.1` (Git Bash presente) / `gh 2.106.1` |
| Python / pip | Python `3.13.4` / `pip 25.1.1` (contêineres em Python `3.12.7-slim`) |
| Pytest | `pytest 9.2.0`, `pytest-asyncio 1.5.0`, `httpx 0.29.0` |
| Docker / Compose | Docker Engine `29.7.2` (WSL2: 8 CPUs, 3,722 GiB RAM) / Compose `v5.4.0` |
| Ferramenta de carga | `grafana/k6:0.54.0` em rede Docker local isolada |
| Isolamento | Execução integral fora de `repositorios-analisados/`, em pasta temporária (`scratch/qa-logistica-a3c25a2`), projetos Compose exclusivos (`qa-logistica-nicole` e `qa-logistica-nicole-diag`) |
| Conflito de portas | PostgreSQL local ocupava a porta `5432`; módulo de Logística utiliza `15432`, `29092`, `8088`, `8091`, `8108/8118`, `8109/8119` — todas livres |

## 7. Metodologia utilizada

A avaliação foi conduzida em duas fases estritamente separadas e sem modificação de `repositorios-analisados/`, do código de negócio ou dos testes originais:

1. **Fase 1 — Build limpo original (`a3c25a2` sem qualquer alteração):** instalação fiel ao `README.md` (`pip install -e "comum[testes]"`) e subida do `docker-compose.yml` original (`qa-logistica-nicole`). Revelou o defeito crítico **`BUG-LOG-001`**.
2. **Fase 2 — Rodada diagnóstica autorizada (somente na cópia temporária):** aplicação da restrição pontual `opentelemetry-api<1.46` (`1.45.3`) na `.venv` e nos Dockerfiles temporários (`qa-logistica-nicole-diag`) para confirmar a causa raiz e possibilitar a execução real de regressão, integração distribuída, carga e testes complementares.

## 8. Requisitos avaliados

Foram avaliados os requisitos documentados em `ESP-LOG-001` (`RF-01` a `RF-21`, `RN-01` a `RN-38`, `API-01` a `API-19`), `ESP-TRP-001` (`RF-01` a `RF-14`, `RN-01` a `RN-26`, `API-01` a `API-17`) e critérios de desempenho do kit de infraestrutura (§10.2), detalhados caso a caso em [matriz-de-rastreabilidade.csv](./matriz-de-rastreabilidade.csv).

## 9. Testes executados

- **Suíte padrão (unitários):** 213 casos em `comum/tests/`, `services/logistica-service/tests/` e `services/transportadoras-service/tests/`.
- **Regressão dedicada:** `testes_integracao/test_corrida_cancelamento.py` (1 caso com 40 pares concorrentes) e `testes_integracao/test_peso_da_carga.py` (2 casos).
- **Suíte completa de integração:** 20 casos em `testes_integracao/` cobrindo fluxo completo, 4 cenários distribuídos, frota, leilão, frete indisponível/nova rodada, ocorrências, notificações, `empresa_cadastrada`, perfis LGPD, rota rodoviária, corrida de cancelamento e precisão de peso.
- **Testes de carga (`k6`):** `testes_carga/leitura.js` (200 VUs, 30 s) e `testes_carga/escrita.js` (`TAXA=10` pedidos/s, 60 s).
- **Testes complementares de QA:** 9 casos novos em [testes/test_complementares_qa.py](./testes/test_complementares_qa.py) (`TC-QA-01` a `TC-QA-09`) cobrindo limites de paginação, segurança JWT (`alg=none`, 401/403, `X-Correlation-Id`), `Idempotency-Key` (ausência, replay e isolamento entre solicitações), pesos `0`/`-10,5`/`12345,678`, validação de ocorrências (espaços/tamanho/perfil), limites e isolamento da frota, cotação digitada inválida, limites do relógio e documentos/404.

## 10. Resultados quantitativos

| Bateria | Coletados | Aprovados | Reprovados | Bloqueados / Ignorados | Tempo |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Build limpo original — Unitários (`pytest -v`)** | 213 | 194 | **19** | 0 | 12,60 s |
| **Build limpo original — Integração (`pytest testes_integracao -v`)** | 20 | 0 | 0 | **20** | 2,63 s |
| **Diagnóstica (`otel 1.45.3`) — Unitários (`pytest -v`)** | 213 | **213** | 0 | 0 | 3,88 s |
| **Diagnóstica — Regressão Cancelamento** | 1 | **1** | 0 | 0 | 3,71 s |
| **Diagnóstica — Regressão Peso `0,001 kg`** | 2 | **2** | 0 | 0 | 3,35 s |
| **Diagnóstica — Integração completa** | 20 | **20** | 0 | 0 | 141,63 s |
| **Diagnóstica — Testes complementares QA** | 9 | **9** | 0 | 0 | 6,43 s |
| **Diagnóstica — Carga (`k6`: leitura + escrita)** | 2 cenários | 0 (thresholds `p95`) | **2** (thresholds `p95`, 0% erro HTTP) | 0 | ~112 s |

**Comparação com a rodada anterior (184 unitários aprovados, 17 integração pendentes):** houve incremento real de **+29 testes unitários** (total 213, incluindo +13 no commit `78c1698` para JWKS e Kafka `SASL_SSL`, além de DDL BDSD e precisão de peso) e **+3 testes de integração** (total 20, somando os testes de regressão dos dois defeitos anteriores).

## 11. Defeitos identificados

Detalhamento completo em [registro-de-falhas.md](./registro-de-falhas.md):

1. **`BUG-LOG-001` (Crítica — Aberto):** `comum/pyproject.toml` não fixa versões das dependências (`fastapi>=0.115`), fazendo builds limpos resolverem `fastapi==0.165.1` + `opentelemetry-api==1.46.0` e quebrando 100% das rotas HTTP com `HTTP 500` (`TypeError: get_logger()...`), além de reprovar 19/213 testes unitários e bloquear toda a integração no build original.
2. **`BUG-LOG-002` (Média — Aberto):** Violação dos thresholds de latência `p95` nos dois cenários `k6` no ambiente local WSL2 (3,72 GiB RAM), com 0% de erros HTTP e 0 duplicações.
3. **`BUG-LOG-003` (Baixa — Aberto):** Divergências documentais pontuais de contagem de testes (`142`/`9`/`10` vs `213`/`20`), escopo de `documentos.py`/`notificacoes.py` em `ESP-LOG-001` §5 e threshold de escrita (`500 ms` no script vs `1000 ms` no relatório).

## 12. Validação das correções anteriores

- **Defeito Histórico 1 (`BUG-HIST-001` — corrida cancelamento × abertura):** **Corrigido e validado na lógica de aplicação.** Código auditado confirmou `pg_advisory_xact_lock(hashtext('pedido:...'))` em `abrir_solicitacao`, `atualizar_pedido`, `cancelar_pedido` e `registrar_rastreio`, além de `pg_try_advisory_xact_lock` na rotina de prazos (evitando *deadlock*). Em execução diagnóstica, `test_corrida_cancelamento.py` passou (40 pares simultâneos, zero solicitações abertas em pedidos cancelados).
- **Defeito Histórico 2 (`BUG-HIST-002` — precisão de `0,001 kg`):** **Corrigido e validado na lógica de aplicação.** Migrações `009_peso_tres_casas.sql` e `006_peso_tres_casas.sql` alteram `peso_kg` para `NUMERIC(13,3)`; `peso_dentro_das_casas` rejeita >3 casas direto para a DLT (`failedAtAttempt == 1`). Validado em testes unitários, `test_peso_da_carga.py` (2/2) e no teste complementar `TC-QA-04` (`0`, `-10,5` → DLT; `12345,678` exato no BD e na API).
- *Ressalva de empacotamento:* no build limpo sem a mitigação do `BUG-LOG-001`, a suíte automatizada de integração não consegue validar nenhum dos cenários por conta do HTTP 500 em `/health/ready`.

## 13. Resultados dos testes de integração

Na rodada diagnóstica contra o `docker-compose.yml` próprio do módulo (PostgreSQL 16, Redpanda `v24.2.7`, 2 réplicas de cada serviço e gateway Nginx), **todos os 20 testes de integração passaram em 141,63 s**:

- **Idempotência de eventos:** 5 cópias do mesmo `pedido_criado` geram 1 solicitação, 4 eventos contabilizados como duplicados em `/metrics`, 1 publicação na outbox e 3 cotações.
- **Concorrência entre réplicas:** 6 escolhas simultâneas alternando `logistica-1` e `logistica-2` + aceleração do relógio (`100000x`) geram no máximo uma resposta `200`, 1 `frete_selecionado` e 1 entrega.
- **Resiliência e failover:** derrubando `logistica-1` e `transportadoras-1` no meio da viagem, as réplicas `2` assumem e concluem a entrega sem lacunas nem duplicações na sequência `1..N` de rastreio.
- **Fora de ordem entre tópicos:** cancelamento chegando antes de `frete_selecionado` não aloca nem prende motorista/veículo; fechamento de leilão chegando antes de `pedido_criado` é mesclado corretamente.
- **Fluxo ponta a ponta e contratos:** `correlationId` preservado do `pedido_criado` até `entrega_concluida`, 4 documentos PDF válidos, notificações isoladas por perfil, ocultação LGPD de telefone/CNH do motorista, cadastro de frota com 409 em duplicidade no `PUT` e criação de transportadora real por `empresa_cadastrada` (`CARRIER`).

## 14. Resultados dos testes de carga

Executados em rede Docker local isolada (`qa-logistica-nicole-diag_default`, Docker Desktop WSL2 8 CPUs / 3,722 GiB RAM):

| Cenário | Requisições | Taxa (req/s) | Erros HTTP | Latência média | Latência `p95` | Resultado thresholds |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`leitura.js`** (200 VUs, 30 s) | 5.016 | 157,49 | **0,00%** (0/5.016) | 1,22 s | Global: `2,36 s` (`entregas`: `2,48 s`; `rastreio`: `2,35 s`; `comparacao`: `2,08 s`) | Violou `p95 < 500 ms` (`EXIT=99`) |
| **`escrita.js`** (`TAXA=10`/s, 60 s) | 9.171 | 115,07 | **0,00%** (0/9.171) | 351,01 ms | `criar_pedido`: `61,38 ms`; `escolher`: `909,37 ms`; `pedido_ate_cotacoes`: `33,08 s`; `escolha_ate_alocacao`: `20,18 s` | `0` duplicadas; violou `escolher < 500 ms` e `pedido_ate_cotacoes < 20 s` (`EXIT=99`, 342 `dropped_iterations`, 18/258 timeouts) |

**Consumo de recursos (`docker stats` após carga):** uso de memória estável e baixo em todos os contêineres (`logistica-1`: 82,4 MiB; `logistica-2`: 86,3 MiB; `transportadoras-1/2`: ~61–63 MiB; `postgres`: 154,6 MiB; `redpanda`: 392,2 MiB), indicando que o gargalo principal de latência sob 200 VUs sem pausa é a fila sobre o pool de conexões limitado a `5` conexões por réplica (`DB_POOL_MAX=5` imposto pelo kit) somado ao overhead do ambiente WSL2.

## 15. Limitações e impedimentos

- **`IMP-INFRA-001` (Infraestrutura):** o kit compartilhado (`portal-b2b-kit-infra`, commit `afa8bf3`) permanece incapaz de iniciar o Redpanda no Windows (`opção --set não reconhecida`, comprovado no commit QA `348cda6`). Este impedimento **não** é atribuído ao grupo de Logística.
- **`IMP-EXT-001` (Integração entre grupos):** não foi possível testar em ambiente unificado com o `pedidos-service` real, token RS256 emitido em produção pelo `Identity-Service`, banco gerido pelo grupo `BDSD` e tópicos novos provisionados na AWS pela Infraestrutura.

## 16. Riscos identificados

1. **Quebra imediata de deploys na AWS (`BUG-LOG-001`):** qualquer novo build nas pipelines GitHub Actions do grupo sem travamento de dependências tornará os serviços indisponíveis (`HTTP 500`).
2. **Degradação de latência sob pico de leitura (`BUG-LOG-002`):** com `DB_POOL_MAX=5` por réplica, picos elevados de requisições simultâneas excedem o limite de `500 ms` em `p95`.
3. **Dependência de integração final entre grupos:** mudanças futuras de contrato em Pedidos, Autenticação ou BDSD podem exigir ajustes de compatibilidade antes da demonstração integrada.

## 17. Recomendações

1. **Prioridade Crítica (imediata):** travar versões compatíveis em `comum/pyproject.toml` (ou gerar *lockfile* / `constraints.txt` aplicado nos `Dockerfile` e no `.venv`), impedindo a combinação `fastapi 0.165.1` + `opentelemetry-api 1.46.0` (ex.: `opentelemetry-api<1.46` ou fixação exata do conjunto validado).
2. **Prioridade Média:** otimizar consultas de leitura mais pesadas (`comparacao`, `entregas`, `rastreio`) para reduzir tempo de posse das conexões do pool (`DB_POOL_MAX=5`) e alinhar o threshold de `escrita.js` com o critério documentado do kit (`1.000 ms` vs `500 ms`).
3. **Prioridade Baixa:** atualizar as contagens de testes e o texto de escopo em `README.md`, `docs/07-relatorio-tecnico.md` e `ESP-LOG-001` §5.

## 18. Conclusão

**Classificação geral da entrega (commit `a3c25a2`):** **Reprovado** *(no estado de build limpo atual)*.

**Justificativa objetiva:** embora a engenharia de sistemas distribuídos, os contratos, a resiliência entre réplicas, os 9 cenários complementares e as correções dos dois defeitos históricos tenham sido **integralmente validados na rodada diagnóstica (242/242 testes aprovados)**, o commit `a3c25a2` **não passa em um build limpo** devido ao defeito crítico **`BUG-LOG-001`** (dependências não fixadas derrubando 100% das rotas HTTP com `HTTP 500` e reprovando 19/213 testes unitários). Por critério objetivo de QA, uma entrega cujas APIs não sobem em build reproduzível não pode ser aprovada até o travamento das dependências e reteste limpo.

## 19. Referências às evidências

- `docs/portal-b2b-logistica-transporte/registro-de-falhas.md`
- `docs/portal-b2b-logistica-transporte/matriz-de-rastreabilidade.csv`
- `docs/portal-b2b-logistica-transporte/status-report-logistica-transporte.md`
- `docs/portal-b2b-logistica-transporte/LEIA-ME-testes.md`
- `docs/portal-b2b-logistica-transporte/testes/test_complementares_qa.py`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-pytest-logistica-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-docker-build-limpo-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-regressao-cancelamento-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-regressao-peso-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-testes-integracao-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-testes-carga-nicole.log`
- `docs/portal-b2b-logistica-transporte/evidencias/2026-12-04-testes-complementares-nicole.log`
