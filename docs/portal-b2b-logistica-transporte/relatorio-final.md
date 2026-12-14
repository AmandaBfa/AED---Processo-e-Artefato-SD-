# Relatório Final de QA — Logística e Transporte

## 1. Identificação do projeto

- **Disciplina:** Sistemas Distribuídos (2026)
- **Sistema:** Portal B2B Distribuído
- **Entrega sob teste:** Grupo 5 — Logística e Transporte ([ArrozbR/portal-b2b-logistica-transporte](https://github.com/ArrozbR/portal-b2b-logistica-transporte))
- **Repositório de QA:** [AmandaBfa/AED---Processo-e-Artefato-SD-](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-)
- **Responsável pela auditoria:** Nicole Gomes C Yssob (Grupo de Teste/QA)
- **Datas das avaliações:** Rodada 1 em 04/12/2026 (`a3c25a2`); Rodada 2 (Reteste limpo local) em 07/12/2026 (`810f6af`); Rodada 3 (Validação ao vivo AWS + auditoria de contratos) em 09/12/2026 (`810f6af`); Rodada 4 (Reteste ao vivo AWS — Issue #8) em 10/12/2026 (`1a56b9b`); Rodada 5 (Domínio oficial AWS com dados reais + 249 unitários) em 13/12/2026 (`1bcbf7d`); **Rodada 6 (Validação ao vivo `produto_id` — Issue #9) em 14/12/2026 (`29dff75`/`326d31e`)**

## 2. Objetivo da avaliação

Auditar a entrega de Logística e Transporte quanto à conformidade com `ESP-LOG-001` (v1.12), `ESP-TRP-001` (v1.8) e requisitos transversais do kit de infraestrutura; revalidar em build limpo as correções dos defeitos históricos (30/11/2026) e dos defeitos abertos na Rodada 1 (`BUG-LOG-001`, `BUG-LOG-002`, `BUG-LOG-003`); executar suítes unitárias, de regressão, integração distribuída, carga e testes complementares; e emitir parecer fundamentado em evidências reproduzíveis.

## 3. Escopo do QA

**Dentro do escopo:**
- Microsserviços `logistica-service`, `transportadoras-service`, biblioteca compartilhada `comum/` (incluindo `versoes-fixas.txt`), `usuarios-falso`, `pedidos-falso`, migrações SQL, contratos JSON Schema, publicação via Outbox, consumo idempotente e DLT, autenticação JWT (`RS256`/`HS256`, `JWT_JWKS_URL`, `/api/v1/auth/me`), Kafka `PLAINTEXT`/`SASL_SSL`, probes `/health`, `/health/live`, `/health/ready`, concorrência entre réplicas, failover, carga (`k6`) e testes complementares.

**Fora do escopo:**
- Auditoria de código de outros grupos do Portal B2B. Componentes externos (`portal-b2b-kit-infra`, `Identity-Service`, `pedidos-service`, `BDSD`) foram referenciados apenas para registrar impedimentos externos de integração.

## 4. Arquitetura resumida do sistema

O módulo adota arquitetura orientada a eventos com dois microsserviços Python/FastAPI executados em **duas réplicas cada** (`logistica-1/2` nas portas `8108/8118` e `transportadoras-1/2` nas portas `8109/8119`) atrás de um gateway Nginx (`portal`, porta `8088`):

- **Persistência:** PostgreSQL 16 (`portal_b2b`, porta local `15432`), schemas isolados `logistica` (`svc_logistica`) e `transportadoras` (`svc_transportadoras`), `DB_POOL_MAX=5` conexões por instância.
- **Mensageria:** Redpanda `v24.2.7` (porta local `29092`), padrão **Transactional Outbox** (`pg_try_advisory_xact_lock`), consumo idempotente via `processed_events`, 3 retentativas (1 s, 2 s, 4 s) e DLTs (`logistica.dlt`, `transportadoras.dlt`).
- **Tópicos:** `pedido_criado`, `pedido_atualizado`, `solicitacao_frete_criada`, `cotacao_recebida`, `frete_selecionado`, `rastreio_atualizado`, `entrega_concluida`, `frete_indisponivel`, `relogio_ajustado`, `empresa_cadastrada`.
- **Concorrência e consistência:** gravação condicional (`UPDATE ... WHERE`) para escolha de frete e reserva de frota, `FOR UPDATE SKIP LOCKED` em rotinas agendadas, relógio virtual lido do banco sem cache e trava consultiva por pedido (`pg_advisory_xact_lock` / `pg_try_advisory_xact_lock`).
- **Empacotamento (desde `1b9aaea`):** versões exatas fixadas em `comum/versoes-fixas.txt` (consumidas por `pip install -c` nos `Dockerfile` e na `.venv`), faixas com limite superior + `opentelemetry-api<1.46` em `comum/pyproject.toml` e atualização de pacotes de segurança Debian nos `Dockerfile`.

## 5. Versão e commit avaliados

- **Rodada 1 (04/12/2026):** commit `a3c25a226e187b439b25551de5d60ec52b19a48a` (`a3c25a2`, branch QA `qa/sincronizacao-1fc34a0d09e709480f114740b551239b92327916`).
- **Rodada 2 — Reteste limpo (07/12/2026):** commit **`810f6af6e3cc51d075175e998abc61663e851fb3`** (`810f6af`, sincronizado via workflow `sync-qa.yml` na branch QA `qa/sincronizacao-4d36d97045a88c0798332180cb50d7388e72d1ea`).
- **Principais alterações incorporadas entre `a3c25a2` e `810f6af` (7 commits de 07/12/2026):**
  1. `1b9aaea` — `comum/versoes-fixas.txt`, limites superiores + `opentelemetry-api<1.46` em `pyproject.toml`, `pip install -c` nos `Dockerfile` e `comum/tests/test_versoes_fixas.py` (correção do `BUG-LOG-001`).
  2. `e9f702f` — prioridade para `JWT_JWKS_URL` injetado pela AWS em `comum/comum/auth.py`, rota `GET /health/live` em `comum/comum/web.py` e `comum/tests/test_saude.py`.
  3. `b55c055`, `ed49fe9`, `810f6af` — atualização de `README.md`, `07-relatorio-tecnico.md` (incluindo números do QA de 04/12 e ADR-031), `ESP-LOG-001` v1.12, `ESP-TRP-001` v1.8 e `explicacoes/23-...md` (correção do `BUG-LOG-003`).
  4. `5389995` — pipelines de deploy AWS com testes, Trivy, rolling update e `apt-get upgrade` nas imagens base.
  5. `5d3a367` — rota `GET /api/v1/auth/me` no `usuarios-falso` (com testes em `test_usuarios_falso.py`).

## 6. Ambiente de testes

| Componente | Versão / Configuração |
| :--- | :--- |
| Sistema Operacional | Windows 11 (`Microsoft Windows NT 10.0.26200.0`, PowerShell 5.1) |
| Git / GitHub CLI | Git `2.51.0.windows.1` (Git Bash presente) / `gh 2.106.1` |
| Python / pip | Python `3.13.4` / `pip 25.1.1` (contêineres em Python `3.12.7-slim`) |
| Pytest | `pytest 9.2.0`, `pytest-asyncio 1.5.0` (`fastapi 0.165.0` + `opentelemetry-api 1.45.2` com `-c`; `fastapi 0.165.2` + `opentelemetry-api 1.45.3` sem `-c`) |
| Docker / Compose | Docker Engine `29.7.2` (WSL2: 8 CPUs, 3,722 GiB RAM) / Compose `v5.4.0` |
| Ferramenta de carga | `grafana/k6:0.54.0` em rede Docker local isolada |
| Isolamento | Execução integral fora de `repositorios-analisados/`, em pasta temporária nova (`scratch/qa-logistica-810f6af`), projeto Compose exclusivo (`qa-logistica-nicole-r2`) |
| Portas | Módulo usa `15432`, `29092`, `8088`, `8091`, `8108/8118`, `8109/8119` — todas livres (sem conflito com PostgreSQL local na `5432`) |

## 7. Metodologia utilizada

Na Rodada 2 (07/12/2026), todas as execuções ocorreram em **build 100% limpo**, sem nenhuma edição no código-fonte, nos `Dockerfile` ou nos testes originais:
1. Extração limpa de `810f6af` via `git archive` para pasta temporária isolada.
2. Validação dupla da suíte unitária em ambientes virtuais independentes: com `-c comum/versoes-fixas.txt` (comando oficial) e sem `-c` (reproduzindo o comando da Rodada 1).
3. Build `--no-cache` das imagens de aplicação, banco e portal (`qa-logistica-nicole-r2`) e verificação direta de `pip list`, `/health`, `/health/live`, `/health/ready` e `/api/v1/auth/me`.
4. Execução sequencial de regressões dedicadas, 20 testes de integração, 9 testes complementares e 2 cenários de carga `k6`, seguida de encerramento limpo com `docker compose down` (sem `-v`).

## 8. Requisitos avaliados

Requisitos reais documentados em `ESP-LOG-001` v1.12 (`RF-01` a `RF-21`, `RN-01` a `RN-38`, `API-01` a `API-19`), `ESP-TRP-001` v1.8 (`RF-01` a `RF-14`, `RN-01` a `RN-26`, `API-01` a `API-17`), critérios de carga do kit (§10.2) e casos complementares de QA (`TC-QA-01` a `TC-QA-09`), detalhados em [matriz-de-rastreabilidade.csv](./matriz-de-rastreabilidade.csv).

## 9. Testes executados

- **Suíte padrão (unitários):** 223 casos em `comum/tests/`, `services/logistica-service/tests/` e `services/transportadoras-service/tests/` (executada duas vezes: com `-c` e sem `-c`).
- **Verificação de build e probes HTTP:** `/health`, `/health/live` e `/health/ready` nas 4 réplicas (`8108/8118/8109/8119`) + `/api/v1/auth/me` no portal (`8088`).
- **Regressão dedicada:** `test_corrida_cancelamento.py` (1 caso, 40 pares concorrentes) e `test_peso_da_carga.py` (2 casos).
- **Suíte completa de integração:** 20 casos em `testes_integracao/`.
- **Testes complementares de QA:** 9 casos em [testes/test_complementares_qa.py](./testes/test_complementares_qa.py).
- **Testes de carga (`k6`):** `testes_carga/leitura.js` (200 VUs, 30 s) e `testes_carga/escrita.js` (`TAXA=10` pedidos/s, 60 s).

## 10. Resultados quantitativos

| Bateria | Rodada 1 — Limpo (04/12, `a3c25a2`) | Rodada 1 — Diagnóstica (04/12) | **Rodada 2 — Reteste Limpo (07/12, `810f6af`)** |
| :--- | :---: | :---: | :---: |
| **Unitários com `-c versoes-fixas.txt`** | — | 213/213 (`3,88 s`) | **223/223 aprovados** (`16,41 s`) |
| **Unitários sem `-c`** | 194/213 (**19 falhas**) | — | **223/223 aprovados** (`6,95 s`) |
| **Regressão Cancelamento** | Bloqueado | 1/1 (`3,71 s`) | **1/1 aprovado** (`3,59 s`) |
| **Regressão Peso `0,001 kg`** | Bloqueado | 2/2 (`3,35 s`) | **2/2 aprovados** (`3,55 s`) |
| **Integração completa** | **20 bloqueados** | 20/20 (`141,63 s`) | **20/20 aprovados** (`152,66 s`) |
| **Testes complementares QA** | Bloqueado | 9/9 (`6,43 s`) | **9/9 aprovados** (`5,90 s`) |
| **Carga (`k6` leitura + escrita)** | Bloqueado | 0% erro, 2/2 thresholds `p95` violados | **0% erro, 100% checks, 0 duplicadas**, 2/2 thresholds `p95` violados |

**Evolução da suíte:** 184 unitários (30/11) → 213 (04/12) → **223 (07/12)** (+10 novos testes em `test_versoes_fixas.py`, `test_saude.py`, `test_auth.py` e `test_usuarios_falso.py`); integração 17 pendentes (30/11) → **20/20 aprovados em build limpo (07/12)**.

## 11. Defeitos identificados

Detalhamento completo em [registro-de-falhas.md](./registro-de-falhas.md):

1. **`BUG-AWS-LOG-001` (Crítica — Corrigido e validado em 10/12, ambiente AWS):** erro interno HTTP 500 (`ERRO_INTERNO`) em 25 chamadas autenticadas na AWS (09/12, `810f6af`) por divergência com a migração `010_logistica_transportadoras.sql` do `BDSD` (`L25`); corrigido no commit `1a56b9b` (`ADR-032`, deploy em 09/12 às 22:18 UTC) e **validado ao vivo em 10/12/2026 com 68/68 verificações aprovadas e 0 erros HTTP 500** (Issue #8 encerrada).
2. **`BUG-LOG-001` (Crítica — Corrigido e validado em 07/12):** build limpo com HTTP 500 por dependências não fixadas resolvido por `comum/versoes-fixas.txt`, limites superiores + `opentelemetry-api<1.46` em `pyproject.toml` e `pip install -c` nos `Dockerfile`.
3. **`BUG-LOG-002` (Média — Aberto):** violação dos thresholds de latência `p95` nos dois cenários `k6` no ambiente local WSL2 (3,72 GiB RAM), mantendo `0,00%` de erros HTTP, `100%` de checks e `0` duplicações.
4. **`BUG-LOG-003` (Baixa — Corrigido e validado em 07/12):** divergências de contagem de testes, escopo documental em `ESP-LOG-001` §5 e explicação dos thresholds de escrita totalmente corrigidas.

## 12. Validação das correções anteriores

- **`BUG-HIST-001` (corrida cancelamento × abertura):** **Corrigido e validado em build limpo** (`pg_advisory_xact_lock`; `test_corrida_cancelamento.py` aprovado `1/1` em `3,59 s`).
- **`BUG-HIST-002` (peso `0,001 kg`):** **Corrigido e validado em build limpo** (`NUMERIC(13,3)` + `peso_dentro_das_casas`; `test_peso_da_carga.py` aprovado `2/2` em `3,55 s` + `TC-QA-04` aprovado).
- **`BUG-LOG-001` e `BUG-LOG-003` (Rodada 1):** ambos **corrigidos e validados em build limpo** no commit `810f6af`.

## 13. Resultados dos testes de integração

Em build limpo sem cache (`qa-logistica-nicole-r2`, `fastapi 0.165.0` + `opentelemetry-api 1.45.2`), **todos os 20 testes de integração e 9 complementares passaram (0 falhas, 0 bloqueios)**:
- Probes HTTP: `/health`, `/health/live` (`200 UP`) e `/health/ready` (`200 READY`, banco UP, kafka UP) nas 4 réplicas (`8108/8118/8109/8119`); `/api/v1/auth/me` (`200`) no portal (`8088`).
- Cenários distribuídos: idempotência (5x duplicado), escolhas simultâneas entre 2 réplicas + vencimento de prazo, failover derrubando `logistica-1` e `transportadoras-1` no meio da viagem sem buraco na sequência `1..N`, e cancelamento antes de `frete_selecionado` sem prender frota.
- Fluxos de negócio e borda: fluxo ponta a ponta (216 pontos rodoviários, 4 PDFs, notificações), leilão, frete indisponível abrindo rodada 2, frota (`409` no `PUT`), `empresa_cadastrada` (`CARRIER`), ocultação LGPD por perfil, paginação, segurança JWT (`alg=none`, 401/403), `Idempotency-Key` (replay e isolamento), limites de peso/ocorrências/frota/cotação/relógio.

### 13.1 Validação ao vivo no ambiente de integração da AWS e auditoria de contratos (09/12/2026 — `810f6af`)

Em 09/12/2026 (15:45–17:20 BRT), foram executadas **68 verificações somente leitura** na AWS de integração (sem criação/alteração de dados e sem UX/UI) somadas à auditoria estática de contratos inter-grupos:
- **Aprovado na AWS (43 verificações):** prontidão `200 UP` em `logistica-service:8108` e `transportadoras-service:8109` (`/health/ready?full=true`), acesso sem login `401 NAO_AUTENTICADO` (3/3), token sem contexto `403 CONTEXTO_NAO_SELECIONADO` (12/12), RBAC cruzado `403 PERFIL_NAO_PERMITIDO` (13/13), validação de entrada `422 DADOS_INVALIDOS` em RFC 7807 (8/8), propagação exata de `X-Correlation-Id` customizado (3/3), `GET /api/v1/logistica/notificacoes` (`200`, 2/2) e `GET /api/v1/logistica/relogio` (`200`, 2/2).
- **Falhas confirmadas na AWS (`BUG-AWS-LOG-001`, 25 verificações HTTP 500):** 16/16 falhas recorrentes do relatório diário (`GET /api/v1/transportadoras`, `/logistica/entregas`, `/logistica/solicitacoes`) + 6 rotas adicionais/`CARRIER` (`/minha`, `/transportadoras/solicitacoes`, `/ranking`, `/motoristas`, `/veiculos`) + 3 rotas de fluxo (`/comparacao`, `/rastreio`, `/pedidos/{id}/entrega`). O contraste entre `200` em `logistica.notificacao`/`logistica.relogio` e `500` nas demais comprova a causa raiz na divergência de schema com `010_logistica_transportadoras.sql` do `BDSD` (`L25`).
- **Dependência upstream:** `GET /api/v1/pedidos` respondeu `200` com `total=0` (somado ao HTTP 500 em Compra e Demanda), bloqueando testes manuais ponta a ponta na AWS.
- **Auditoria de contratos de eventos:** confirmou compatibilidade entre Logística (`810f6af`) e Pedidos (`349225b`) no tópico `pedido_atualizado` (`CANCELADO`) — descartando o Conflito #1 de `docs/plano-qa-diario/analise-requisitos.md` como **falso positivo** (`pedido_cancelado` é apenas tabela interna) — e confirmou que os 4 tópicos extras de Logística já estão provisionados pela Infraestrutura (`CONTRACTS.md` e `init_topics.sh` em `3b69e72`).

### 13.2 Reteste ao vivo na AWS após correção de `BUG-AWS-LOG-001` (10/12/2026 — deploy pós-`1a56b9b`)

Após o commit `1a56b9b` (adaptação ao modelo `010` do `BDSD`, `L25`/`ADR-032`) e o relatório automático de 09/12 indicar **`APROVADO`** (`26/26`), o QA executou em 10/12/2026 (16:16 BRT) o reteste ao vivo completo das **68 verificações somente leitura** na AWS:
- **68/68 verificações aprovadas (`0` erros HTTP 500):** todas as **16 rotas da rodada diária** responderam `HTTP 200` e todas as **9 rotas adicionais** da Issue #8 responderam conforme especificação (`/ranking` `200`, `/minha` `404 SEM_TRANSPORTADORA`, `/transportadoras/solicitacoes` `403 SEM_TRANSPORTADORA`, `/motoristas` e `/veiculos` `404 TRANSPORTADORA_NAO_ENCONTRADA`, `/comparacao` `404 SOLICITACAO_NAO_ENCONTRADA`, `/rastreio` e `/pedidos/{id}/entrega` `404 ENTREGA_NAO_ENCONTRADA`).
- **Isolamento multi-tenant comprovado ao vivo:** com `1` pedido real em `pedidos-service` (`GET /api/v1/pedidos` → `total=1`), `GET /api/v1/logistica/solicitacoes` retornou `1` item para `Filial BUYER` e `Matriz SUPPLIER` (além de `1` notificação para ambos) e `0` itens para `Matriz BUYER`.
- **Nenhuma regressão** em saúde (`200 UP`), `401` (3/3), `403` sem contexto (12/12), `403` RBAC (13/13), `422` RFC 7807 (8/8), eco de `X-Correlation-Id` (3/3), `/notificacoes` (`200`) e `/relogio` (`200`).
- **Ressalva externa remanescente (`IMP-EXT-001`):** `0` transportadoras homologadas na AWS (`SEM_TRANSPORTADORA` para `CARRIER`) por dependência aberta na Issue #7 / `Identity-Service#40` (`public.empresa`).

### 13.3 Validação no domínio oficial da AWS com dados reais e suíte unitária (13/12/2026 — commit `1bcbf7d`)

Em 13/12/2026 (15:05–15:18 BRT), após sincronização da cópia local para **`1bcbf7d`** (incorporando `1a56b9b` e `74a71c2` / `EV-06`), foram executadas **48 verificações somente leitura** na AWS e a suíte unitária completa em ambiente isolado:
- **Diagnóstico do `403` de 11/12:** o endereço antigo do ALB (`portal-b2b-integracao-alb-...`) passou a responder `403` direto do `awselb/2.0` (com `Hostname mismatch` no TLS), enquanto o domínio oficial **`https://portal-b2b.printf-pedro.com.br`** respondeu com **certificado TLS válido (`200`)**, `/health/ready?full=true` `200 READY` (`database: UP`, `redpanda: UP`) e `401 NAO_AUTENTICADO` sem login — confirmando que o `RECUSADO` de 11/12 foi uma mudança de Infraestrutura / URL no `coletar_aws.py`, e não defeito de Logística.
- **48/48 verificações aprovadas no domínio oficial com dados reais (`0` falhas):**
  - Transportadora homologada (`01a252e8-96bc-7a41-af46-0a68654a42ab`): `GET /api/v1/transportadoras/minha` (`200`), `/transportadoras/solicitacoes` (`200`, `1` carga), `/ranking` (`200`, `1`), `/motoristas` (`200`, `2` motoristas) e `/veiculos` (`200`, `2` veículos), com RBAC bloqueando `BUYER` na frota (`403`).
  - Solicitação (`0b000ef6-bdc5-46ee-8a75-9e013250b616`) e entrega real (`26f6fe65-1fff-4af0-9c03-55d0eb44b85f`): `/solicitacoes/{id}` (`200`, `SELECIONADA`, `1` cotação), `/comparacao` (`200`), `/entregas/{id}` (`200`, `EM_TRANSITO`, progresso `20,38%`, `11` pontos de rota), `/rastreio` (`200`, **`4.469` eventos reais**) e `/ocorrencias` (`200`, `0` itens).
  - Isolamento multi-tenant por ID direto: `Matriz BUYER` recebeu `404` em todas as 4 tentativas sobre recursos da `Filial`; `CARRIER` recebeu `403` em `/entregas/{id}`.
  - Regressão: `/notificacoes` (`200`, `4` itens), `/relogio` (`200`) e `422 DADOS_INVALIDOS` com eco exato de `X-Correlation-Id`.
- **Suíte unitária atualizada (`1bcbf7d`):** **`249/249` testes aprovados em `19,06 s`** com `-c comum/versoes-fixas.txt` (evolução de `223` → `249` casos, validando `test_modelo_bdsd.py`, `test_ids_e_demonstracao.py`, `RN-39` e `EV-06`).

### 13.4 Validação ao vivo da funcionalidade `produto_id` em entregas (14/12/2026 — commit `29dff75` / Issue #9)

Em 14/12/2026 (16:19 BRT), após o relatório diário oficial confirmar **`APROVADO` (`24/24`)** no domínio oficial e a equipe publicar o commit `29dff75` (`326d31e`, `ESP-LOG-001 1.16` `API-08`/`CA-54`), foram executados **21 cenários somente leitura** na AWS (`https://portal-b2b.printf-pedro.com.br`, TLS verificado), com **21/21 aprovados (`0` falhas)**:
- **Campo `produto_id` (6/6):** presente nas `2` entregas reais em `GET /api/v1/logistica/entregas` (`d859f4e0-d5a4-4d13-bb63-3596a739b384`) e idêntico em `GET /entregas/{id}` e `GET /pedidos/{pedido_id}/entrega` (`Filial BUYER` e `Matriz SUPPLIER`).
- **Filtro `?produto_id=` e combinações (6/6):** retornou `200` com `total=2` (100% correspondentes + eco exato de `X-Correlation-Id`), combinando corretamente com `status=EM_TRANSITO` (`2`), `status=CANCELADA` (`0`), `incluir_recusadas=true` (`2`) e `status=INVALIDO` (`422 DADOS_INVALIDOS`).
- **Isolamento multi-tenant e RBAC (4/4):** `Matriz BUYER` filtrando pelo `produto_id` real da Filial recebeu `200` com `total=0` (sem vazamento) e `404` em `/pedidos/{pedido_id}/entrega`; `TENANT_ADMIN` e `CARRIER` mantiveram bloqueio `403 PERFIL_NAO_PERMITIDO`.
- **Bordas e segurança (3/3) + Saúde/Auth (2/2):** UUID inexistente, texto não-UUID (`nao-e-um-uuid`, `CA-54`) e payload `' OR '1'='1` retornaram `200` com `total=0` sem erro `500`; `/health/ready` `200 READY` e acesso sem login `401 NAO_AUTENTICADO`. *(Cópia local em `repositorios-analisados/` segue em `1bcbf7d` aguardando sincronização.)*

## 14. Resultados dos testes de carga (Reteste 07/12/2026 — `810f6af`)

Executados em rede Docker local isolada (`qa-logistica-nicole-r2_default`, Docker Desktop WSL2 8 CPUs / 3,722 GiB RAM):

| Cenário | Requisições | Taxa | Checks | Erros HTTP | Latência média | Latência `p95` | Thresholds |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`leitura.js`** (200 VUs, 30 s) | 3.399 | 105,58 req/s | **100,00%** (3.396/3.396) | **0,00%** | 1,83 s | Global `3,15 s` (`entregas`: `3,87 s`; `rastreio`: `2,74 s`; `comparacao`: `2,88 s`) | Violou `p95 < 500 ms` (`EXIT=99`) |
| **`escrita.js`** (`TAXA=10`/s, 60 s) | 10.266 | 125,26 req/s | **100,00%** (1.402/1.402, **0 timeouts**) | **0,00%** | 257,4 ms | `criar_pedido`: `28,26 ms`; `escolher`: `1,09 s`; `pedido_ate_cotacoes`: `25,94 s`; `escolha_ate_alocacao`: `27,89 s` | **0 duplicadas**; violou `escolher < 500 ms` e `pedido_ate_cotacoes < 20 s` (`EXIT=99`, `412` iterações completas, `188` `dropped_iterations`) |

Em relação à Rodada 1, o cenário de escrita concluiu mais iterações (`412` vs `258`), eliminou timeouts (`100%` de checks vs 18 falhas em 04/12) e reduziu `dropped_iterations` (`188` vs `342`), mantendo `0,00%` de erros HTTP e `0` duplicações. O gargalo de `p95` permanece ligado ao enfileiramento sobre o pool de 5 conexões/réplica (regra do kit) em máquina WSL2 de 3,72 GiB RAM.

## 15. Limitações e impedimentos

- **`IMP-INFRA-001` (Infraestrutura):** kit compartilhado na `main` QA (`afa8bf3`) não inicia o Redpanda localmente no Windows; testes validados no `docker-compose.yml` próprio do módulo.
- **`IMP-EXT-001` (Inter-grupos — superado para Logística em 13/12):** transportadora real homologada, frota (`2/2`), solicitação `SELECIONADA`, entrega `EM_TRANSITO` e `4.469` eventos de rastreio foram todos validados ao vivo na AWS em 13/12 (`1bcbf7d`). Resta apenas pendência externa de atualização da URL padrão em `qa-diario/coletar_aws.py` para o domínio oficial (`portal-b2b.printf-pedro.com.br`), evitando os falsos `403` registrados em 11/12 pelo ALB antigo.

## 16. Riscos identificados

1. **Divergência de schema na AWS com o `BDSD` (L25):** rotas dependentes de banco na nuvem aguardam definição final do schema pelo grupo de Banco de Dados.
2. **Latência sob picos sustentados (`BUG-LOG-002`):** com `DB_POOL_MAX=5` por réplica, picos de 200 VUs sem pausa excedem `500 ms` em `p95` em ambientes com memória reduzida.
3. **Rate limit do registry `docker.redpanda.com` (`429 Too Many Requests`):** builds `--no-cache` repetidos da imagem `topicos` podem sofrer limitação temporária do registry externo.

## 17. Recomendações

1. Manter `comum/versoes-fixas.txt` atualizado e validado por `test_versoes_fixas.py` a cada atualização de dependência (boa prática já implementada).
2. Alinhar com o grupo `BDSD` o schema definitivo na AWS (L25) e, com `Infraestrutura`/`Pedidos`/`Autenticação`, realizar teste integrado ponta a ponta antes da apresentação final.
3. Caso haja necessidade de maior folga em `p95` sob carga em máquinas menores, avaliar redução do número de consultas dentro da mesma transação nas rotas de leitura (`comparacao`/`entregas`).

## 18. Conclusão

**Classificação geral da entrega (`29dff75`/`326d31e` na AWS; `1bcbf7d` local — 14/12/2026):**
- **Ambiente AWS de integração (`https://portal-b2b.printf-pedro.com.br`):** **APROVADO** (relatório diário de 14/12 `24/24` + validação ao vivo de 13/12 `48/48` + validação ao vivo de 14/12 `21/21` para `produto_id` / Issue #9; `0` falhas).
- **Ambiente local isolado:** **Aprovado com ressalvas** (`249/249` unitários em `1bcbf7d` + `20` integração e `9` complementares validados em build limpo; ressalva única mantida para `BUG-LOG-002` — `p95` sob carga `k6` em WSL2 de 3,72 GiB, com `0%` de erro HTTP e `0` duplicações).

**Justificativa objetiva:** todos os defeitos críticos (`BUG-LOG-001` e `BUG-AWS-LOG-001`), documentais (`BUG-LOG-003`) e históricos (`BUG-HIST-001`, `BUG-HIST-002`) foram corrigidos e validados com evidências reproduzíveis, e o fluxo real de Logística e Transporte na AWS está operacional de ponta a ponta no domínio oficial.

## 19. Referências às evidências

- Documentos consolidados: `registro-de-falhas.md`, `matriz-de-rastreabilidade.csv`, `status-report-logistica-transporte.md`, `LEIA-ME-testes.md`, `testes/test_complementares_qa.py`.
- **Evidências da Rodada 6 (14/12/2026 — `29dff75`/`326d31e`, validação ao vivo `produto_id` / Issue #9 na AWS):**
  - `evidencias/2026-12-14-validacao-aws-produto-id-nicole.log`
  - `relatorios-diarios/2026-12-14/grupos/logistica-transporte-2026-12-14.md`
- **Evidências da Rodada 5 (13/12/2026 — `1bcbf7d`, domínio oficial AWS com dados reais e `249` unitários):**
  - `evidencias/2026-12-13-validacao-aws-dominio-e-dados-reais-nicole.log`
  - `evidencias/2026-12-13-pytest-logistica-1bcbf7d-nicole.log`
  - `relatorios-diarios/2026-12-10/grupos/logistica-transporte-2026-12-10.md`
- **Evidências da Rodada 4 (10/12/2026 — deploy AWS pós-`1a56b9b`, reteste `BUG-AWS-LOG-001` / Issue #8):**
  - `evidencias/2026-12-10-reteste-aws-bug-aws-log-001-nicole.log`
  - `relatorios-diarios/2026-12-09/grupos/logistica-transporte-2026-12-09.md`
- **Evidências da Rodada 3 (09/12/2026 — `810f6af`, validação ao vivo AWS somente leitura e auditoria de contratos):**
  - `evidencias/2026-12-09-validacao-aws-leitura-nicole.log`
  - `evidencias/2026-12-09-validacao-aws-rotas-carrier-nicole.log`
  - `evidencias/2026-12-09-auditoria-conflitos-eventos-nicole.log`
  - `evidencias/2026-12-09-validacao-manual-aws-nicole.log`
- **Evidências da Rodada 2 (07/12/2026 — `810f6af`, build limpo):**
  - `evidencias/2026-12-07-pytest-logistica-nicole.log`
  - `evidencias/2026-12-07-pytest-sem-constraints-nicole.log`
  - `evidencias/2026-12-07-docker-build-limpo-nicole.log`
  - `evidencias/2026-12-07-regressao-cancelamento-nicole.log`
  - `evidencias/2026-12-07-regressao-peso-nicole.log`
  - `evidencias/2026-12-07-testes-integracao-nicole.log`
  - `evidencias/2026-12-07-testes-complementares-nicole.log`
  - `evidencias/2026-12-07-testes-carga-nicole.log`
- **Evidências históricas da Rodada 1 (04/12/2026 — `a3c25a2`):**
  - `evidencias/2026-12-04-pytest-logistica-nicole.log`
  - `evidencias/2026-12-04-docker-build-limpo-nicole.log`
  - `evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log`
  - `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log`
  - `evidencias/2026-12-04-regressao-cancelamento-nicole.log`
  - `evidencias/2026-12-04-regressao-peso-nicole.log`
  - `evidencias/2026-12-04-testes-integracao-nicole.log`
  - `evidencias/2026-12-04-testes-carga-nicole.log`
  - `evidencias/2026-12-04-testes-complementares-nicole.log`
