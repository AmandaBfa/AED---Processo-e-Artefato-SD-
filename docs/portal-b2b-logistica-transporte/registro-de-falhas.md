# Registro de Falhas e Impedimentos — Logística e Transporte

**Projeto:** Portal B2B Distribuído (Sistemas Distribuídos — 2026)  
**Entrega avaliada:** `portal-b2b-logistica-transporte` (`logistica-service` e `transportadoras-service`)  
**Rodada 1 (QA):** 04/12/2026 — commit `a3c25a226e187b439b25551de5d60ec52b19a48a` (`a3c25a2`)  
**Rodada 2 (Reteste limpo):** 07/12/2026 — commit `810f6af6e3cc51d075175e998abc61663e851fb3` (`810f6af`, via branch QA `qa/sincronizacao-4d36d97045a88c0798332180cb50d7388e72d1ea`)  
**Rodada 3 (Validação ao vivo AWS — somente leitura + auditoria de contratos):** 09/12/2026 — commit `810f6af` (ambiente AWS de integração)  
**Rodada 4 (Reteste ao vivo AWS — Issue #8 / `BUG-AWS-LOG-001`):** 10/12/2026 — deploy AWS pós-commit `1a56b9b`  
**Rodada 5 (Validação ao vivo no domínio oficial AWS + dados reais + suíte unitária):** 13/12/2026 — commit `1bcbf7df4cab717608a70df6276fe932a4aeebf0` (`1bcbf7d`, cópia local atualizada com `origin/main`)  
**Responsável QA:** Nicole Gomes C Yssob  

---

## 1. Defeitos Identificados pelo QA (Rodadas de 04/12/2026 e 07/12/2026)

### BUG-LOG-001 — Build limpo falhava com HTTP 500 em todas as rotas por dependências não fixadas (`fastapi 0.165.1` + `opentelemetry-api 1.46.0`)

- **Identificador:** `BUG-LOG-001`
- **Título:** Dependências sem travamento de versão em `comum/pyproject.toml` quebravam 100% dos endpoints HTTP e 19 testes unitários em builds limpos
- **Serviço afetado:** `comum`, `logistica-service`, `transportadoras-service`, `usuarios-falso`, `pedidos-falso`
- **Requisito relacionado:** ESP-LOG-001 (§5 Restrições técnicas, API-01 a API-19); ESP-TRP-001 (§5 Restrições técnicas, API-01 a API-17)
- **Commit avaliado:** Identificado em `a3c25a2` (04/12/2026); corrigido em `1b9aaea` e validado em `810f6af` (07/12/2026)
- **Descrição:** Na rodada de 04/12/2026, `comum/pyproject.toml` declarava apenas limite inferior (`"fastapi>=0.115"`) sem *constraints*/*lockfile*, fazendo o build limpo instalar `fastapi==0.165.1` + `opentelemetry-api==1.46.0` e lançar `TypeError: get_logger()...` em toda requisição HTTP. No commit `1b9aaea` (`810f6af`), o grupo criou `comum/versoes-fixas.txt` (`fastapi==0.165.0`, `opentelemetry-api==1.45.2`), adicionou limites superiores + `"opentelemetry-api<1.46"` em `comum/pyproject.toml`, atualizou ambos os `Dockerfile` para `pip install -c /opt/comum/versoes-fixas.txt /opt/comum` e criou `comum/tests/test_versoes_fixas.py`.
- **Pré-condições:** Ambiente limpo (`.venv` nova e `docker compose build --no-cache` sem alterações no SUT).
- **Passos para reprodução / reteste:**
  1. Extrair `810f6af` para pasta temporária isolada.
  2. Testar `.venv` com `pip install -c comum/versoes-fixas.txt -e "comum[testes]"` e rodar `pytest -v`.
  3. Testar `.venv-sem-c` com `pip install -e "comum[testes]"` (reproduzindo o passo original) e rodar `pytest -v`.
  4. Executar `docker compose build --no-cache logistica-1 transportadoras-1 postgres portal` e `docker compose up -d`, consultando `/health`, `/health/live`, `/health/ready` nas 4 réplicas e rodando `pytest testes_integracao -v`.
- **Resultado esperado:** Todos os testes unitários aprovados em ambos os modos de instalação; build limpo Docker com `/health`, `/health/live` e `/health/ready` respondendo `200` nas 4 réplicas e 20/20 testes de integração aprovados.
- **Resultado obtido (07/12/2026 — `810f6af`):**
  - `.venv` com `-c comum/versoes-fixas.txt`: instalou `fastapi 0.165.0` + `opentelemetry-api 1.45.2` → **223/223 aprovados** (`16,41 s`).
  - `.venv-sem-c` sem `-c`: instalou `fastapi 0.165.2` + `opentelemetry-api 1.45.3` → **223/223 aprovados** (`6,95 s`).
  - Build Docker `--no-cache` (`qa-logistica-nicole-r2`): `logistica-1` instalou `fastapi 0.165.0` + `opentelemetry-api 1.45.2`; todas as 4 réplicas (`8108`, `8118`, `8109`, `8119`) responderam `200 UP/READY` em `/health`, `/health/live` e `/health/ready`; `/api/v1/auth/me` respondeu `200`; **20/20 testes de integração** e **9/9 complementares** aprovados sem qualquer mitigação externa.
- **Evidências:**
  - Falha original (04/12): `evidencias/2026-12-04-pytest-logistica-nicole.log`, `evidencias/2026-12-04-docker-build-limpo-nicole.log`, `evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log`
  - Validação da correção (07/12): `evidencias/2026-12-07-pytest-logistica-nicole.log`, `evidencias/2026-12-07-pytest-sem-constraints-nicole.log`, `evidencias/2026-12-07-docker-build-limpo-nicole.log`, `evidencias/2026-12-07-testes-integracao-nicole.log`
- **Severidade:** Crítica (Bloqueante)
- **Impacto:** Bloqueio totalmente eliminado tanto em instalações locais (com ou sem `-c`) quanto em builds Docker limpos e deploys CI/CD.
- **Status:** Corrigido e validado
- **Observações:** Issue #6 aberta em `ArrozbR/portal-b2b-logistica-transporte` pronta para comentário de validação e encerramento mediante autorização.

---

### BUG-LOG-002 — Violação dos thresholds de latência `p95` sob carga em ambiente local (WSL2 / 3,72 GiB RAM)

- **Identificador:** `BUG-LOG-002`
- **Título:** Latência `p95` acima dos thresholds configurados nos scripts `k6` (`leitura.js` e `escrita.js`) em execução local isolada
- **Serviço afetado:** `logistica-service`, `transportadoras-service`, `portal` (Nginx)
- **Requisito relacionado:** Critério de desempenho do kit de infraestrutura (guia §10.2: `p95 <= 500 ms` para leitura com 200 requisições simultâneas e `< 1%` de erro; `p95 <= 1000 ms` para escrita) e thresholds de `testes_carga/leitura.js` e `testes_carga/escrita.js`
- **Commit avaliado:** `a3c25a2` (04/12/2026) e retestado em `810f6af` (07/12/2026)
- **Descrição:** Em ambas as rodadas sobre Docker Desktop WSL2 (8 CPUs, 3,722 GiB RAM), o sistema manteve `0,00%` de erros HTTP e `0` solicitações duplicadas, porém violou os limites de latência `p95`:
  - **Rodada 1 (04/12, `a3c25a2` diagnóstico):** `leitura.js` (`5.016` reqs, `p95`: entregas `2,48 s`, rastreio `2,35 s`, comparação `2,08 s`, `EXIT=99`); `escrita.js` `TAXA=10` (`9.171` reqs, `escolher p95 = 909,37 ms`, `pedido_ate_cotacoes p95 = 33,08 s`, `342` `dropped_iterations`, 18 timeouts, `EXIT=99`).
  - **Rodada 2 (07/12, `810f6af` build limpo):** `leitura.js` (`3.399` reqs, `105,58 req/s`, `100%` checks, `0,00%` erros, `p95`: entregas `3,87 s`, rastreio `2,74 s`, comparação `2,88 s`, `EXIT=99`); `escrita.js` `TAXA=10` (`10.266` reqs, `125,26 req/s`, `412` iterações completas, `188` `dropped_iterations`, **`100,00%` checks / 0 timeouts**, `0,00%` erros, `0` duplicadas, `criar_pedido p95 = 28,26 ms`, `escolher p95 = 1,09 s`, `pedido_ate_cotacoes p95 = 25,94 s`, `EXIT=99`).
- **Pré-condições:** Ambiente `qa-logistica-nicole-r2` em execução no Docker Desktop WSL2 (8 CPUs, 3,722 GiB RAM), relógio em `1x` e entregas existentes.
- **Passos para reprodução:** Executar `grafana/k6:0.54.0` com `testes_carga/leitura.js` e `testes_carga/escrita.js` (`-e TAXA=10`) na rede isolada do Docker Compose.
- **Resultado esperado:** Thresholds de `leitura.js` (`p95 < 500 ms`) e `escrita.js` (`escolher p95 < 500 ms`, `pedido_ate_cotacoes p95 < 20 s`) atendidos com `EXIT=0`.
- **Resultado obtido:** Ambos os scripts encerraram com `EXIT=99` por violação de `p95`, mantendo `0,00%` de erro HTTP, `100%` de checks e `0` solicitações duplicadas.
- **Evidências:** `evidencias/2026-12-04-testes-carga-nicole.log`, `evidencias/2026-12-07-testes-carga-nicole.log`
- **Severidade:** Média
- **Impacto:** Sob concorrência sustentada em hardware restrito (3,72 GiB RAM compartilhando 10 contêineres + `k6`), o enfileiramento sobre o pool limitado pelo kit (`DB_POOL_MAX=5` por réplica = 10 conexões totais) eleva o `p95`, sem perda de integridade ou falhas HTTP.
- **Status:** Aberto *(ressalva de desempenho documentada pelo grupo em `docs/07-relatorio-tecnico.md` §11.3 e §13)*
- **Observações:** Na rodada de 07/12, o cenário de escrita melhorou em completude (`412` iterações completas vs `258` em 04/12; `100%` de checks / 0 timeouts vs 18 timeouts em 04/12; `dropped_iterations` caiu de `342` para `188`), mas o `p95` segue acima do threshold neste ambiente.

---

### BUG-LOG-003 — Divergências pontuais de documentação frente à implementação atual

- **Identificador:** `BUG-LOG-003`
- **Título:** Inconsistências de contagem de testes, escopo documental e threshold entre documentação e código/scripts
- **Serviço afetado:** Documentação (`README.md`, `docs/07-relatorio-tecnico.md`, `docs/especificacoes/ESP-LOG-001_Logistica.md`, `testes_carga/escrita.js`)
- **Requisito relacionado:** Rastreabilidade e conformidade documental (ESP-LOG-001 §3.1/§3.2/§5; Relatório Técnico §11)
- **Commit avaliado:** Identificado em `a3c25a2` (04/12/2026); corrigido em `b55c055` / `810f6af` (07/12/2026)
- **Descrição:** As três divergências reportadas em 04/12 foram verificadas diretamente em `810f6af`:
  1. `README.md` (linhas 124 e 131) foi atualizado para `pip install -c comum/versoes-fixas.txt -e "comum[testes]"` e `# 20 testes` de integração; `docs/07-relatorio-tecnico.md` (§11.1) foi atualizado para `223` testes unitários e `20` de integração (conferindo exatamente com a coleta do `pytest`).
  2. `docs/07-relatorio-tecnico.md` (§11.3, linha 241) passou a explicitar a diferença entre o critério do kit (`<= 1000 ms`) e o threshold mais rígido do script `escrita.js` (`500 ms`), além de registrar as medições da máquina do QA (§11.3 e §13).
  3. `docs/especificacoes/ESP-LOG-001_Logistica.md` (§5, v1.12, linhas 110 e 113) alinhou `fpdf2`, `notificacoes.py`, `documentos.py` e `pedidos.py` com o escopo de §3.1.
- **Pré-condições:** Inspeção estática dos arquivos em `810f6af` confrontada com a coleta real do `pytest`.
- **Passos para reprodução / reteste:** Comparar `README.md:124,131`, `docs/07-relatorio-tecnico.md:204-205,241,258` e `ESP-LOG-001_Logistica.md:110-115` com as saídas do `pytest`.
- **Resultado esperado:** Documentação alinhada com a implementação e coleta real de testes.
- **Resultado obtido:** 100% alinhado em `810f6af` (`223` unitários, `20` integração, escopo consistente e thresholds explicados).
- **Evidências:** `evidencias/2026-12-07-pytest-logistica-nicole.log`, `evidencias/2026-12-07-testes-integracao-nicole.log`, inspeção de `810f6af`.
- **Severidade:** Baixa
- **Impacto:** Rastreabilidade documental restaurada.
- **Status:** Corrigido e validado
- **Observações:** Nenhuma pendência remanescente neste item.

---

### BUG-AWS-LOG-001 — Erro interno HTTP 500 na AWS de integração em todas as rotas dependentes de `transportadoras.transportadora` e `logistica.solicitacao_frete` (divergência de schema L25/BDSD)

- **Identificador:** `BUG-AWS-LOG-001`
- **Título:** Rotas autenticadas de consulta em `logistica-service` e `transportadoras-service` retornam HTTP 500 (`ERRO_INTERNO`) na AWS de integração por incompatibilidade entre o código e a migração `010_logistica_transportadoras.sql` do `BDSD`
- **Serviço afetado:** `logistica-service` e `transportadoras-service` (ambiente AWS de integração)
- **Requisito relacionado:** `ESP-LOG-001` (`RF-05`, `RF-11`, `API-04`, `API-07`); `ESP-TRP-001` (`RF-04`, `RF-06`, `API-04`); `KIT-INFRA-SHARED` (`L25`)
- **Commit avaliado:** Identificado em `810f6af` (07–09/12/2026); **corrigido em `1a56b9b` (deploy AWS de 09/12 às 22:18 UTC) e validado ao vivo pelo QA em 10/12/2026**
- **Descrição:** Na AWS de integração, a autenticação JWT RS256 (`Identity-Service`), a exigência de contexto (`403 CONTEXTO_NAO_SELECIONADO`), o RBAC entre perfis (`403 PERFIL_NAO_PERMITIDO`), a validação de entrada (`422 DADOS_INVALIDOS` em RFC 7807) e a propagação de `X-Correlation-Id` funcionam integralmente. Contudo, todas as rotas autenticadas que consultam tabelas renomeadas/divididas na migração `010_logistica_transportadoras.sql` do grupo `BDSD` (`transportadoras.transportadora` → `transportadoras.transportadora_detalhe`/`public`; `logistica.solicitacao_frete` → `logistica.solicitacao_frete_detalhe`/`public`) retornam HTTP 500 `ERRO_INTERNO`. Em contrapartida, rotas cujas tabelas mantiveram o nome original no schema `logistica` (`GET /api/v1/logistica/notificacoes` → `logistica.notificacao` e `GET /api/v1/logistica/relogio` → `logistica.relogio`) responderam HTTP 200 na mesma execução, comprovando a causa raiz (`L25`).
- **Pré-condições:** Ambiente AWS de integração ativo (janela 09:50–00:00 BRT), contas de teste autenticadas com troca de contexto (`POST /api/v1/auth/switch-context`) e execução estritamente de leitura.
- **Passos para reprodução:**
  1. Autenticar via `POST /api/v1/auth/login` e selecionar contexto autorizado (`BUYER`, `SUPPLIER` ou `CARRIER`) via `POST /api/v1/auth/switch-context`.
  2. Chamar `GET /api/v1/transportadoras`, `GET /api/v1/logistica/entregas`, `GET /api/v1/logistica/solicitacoes`, `GET /api/v1/transportadoras/minha`, `GET /api/v1/transportadoras/solicitacoes`, `GET /api/v1/transportadoras/ranking`, `GET /api/v1/transportadoras/{id}/motoristas`, `GET /api/v1/transportadoras/{id}/veiculos`, `GET /api/v1/logistica/solicitacoes/{id}/comparacao`, `GET /api/v1/logistica/entregas/{id}/rastreio` ou `GET /api/v1/logistica/pedidos/{id}/entrega`.
- **Resultado esperado:** HTTP 200 com listagem/detalhe conforme permissão do perfil (ou HTTP 404 para ID inexistente).
- **Resultado obtido (09/12/2026 — `810f6af`):** 25/25 chamadas autenticadas nas rotas listadas (16 da rodada diária + 6 rotas adicionais/`CARRIER` + 3 de comparação/rastreio/pedido) retornaram HTTP 500 `ERRO_INTERNO`, mantendo o grupo como `RECUSADO`.
- **Resultado do reteste (10/12/2026 — deploy pós-`1a56b9b`):** **68/68 verificações aprovadas na AWS (0 erros HTTP 500)**. Todas as **16 rotas da rodada diária** responderam `HTTP 200` (confirmando o relatório automático de 09/12: `APROVADO`, 26/26), com isolamento multi-tenant comprovado ao vivo (`Filial BUYER` e `Matriz SUPPLIER` visualizam `1` solicitação; `Matriz BUYER` visualiza `0`). Todas as **9 rotas adicionais** responderam conforme especificação: `GET /api/v1/transportadoras/ranking` (`200`), `/minha` (`404 SEM_TRANSPORTADORA`), `/transportadoras/solicitacoes` (`403 SEM_TRANSPORTADORA`), `/motoristas` e `/veiculos` (`404 TRANSPORTADORA_NAO_ENCONTRADA`), `/comparacao` (`404 SOLICITACAO_NAO_ENCONTRADA`), `/rastreio` e `/pedidos/{id}/entrega` (`404 ENTREGA_NAO_ENCONTRADA`).
- **Correlation_id:**
  - Falha original (09/12): `e54dc9b2233e04f64cda5a706e0bd81b`, `dfcc618d22f4c9e9695412032bec6a62`, `da219a89689c45fca22df5aaa3279b52`, `2b52bbe4521217e7025bd9e94ff41a8c`, `7b378b47be807ac7f446c8076b03c933`, `8c9e3c2523aa0789d0d16c6290b92acd`, `7fc4a51e1b0dcda64a71df1d076ee3bd`.
  - Reteste aprovado (10/12): `845d4abb572b9bca62ad2dc9bae0f445`, `ff1612cb5a5d41614d74898f25c1e33d`, `64c207d6a64bb0ff706843aac38be1da`, `89aa7f8a60d4de195cb1be9c9a81b544`, `7f34356f706901ebfbaafee078ca75b0`, `5b841ecb76b86c60111af8243adcfebf`, `40e63a76f160e4297dae8753611e1966`, `dce11c60aaa26cf74e36ceeb2528d0ad`, `0843c383e0ca45e56d9e6e5e04245184`.
- **Evidências:**
  - Falha original (09/12): `evidencias/2026-12-09-validacao-aws-leitura-nicole.log`, `evidencias/2026-12-09-validacao-aws-rotas-carrier-nicole.log`, `evidencias/2026-12-09-validacao-manual-aws-nicole.log`, `relatorios-diarios/2026-12-08/grupos/logistica-transporte-2026-12-08.md`.
  - Validação da correção (10/12): `evidencias/2026-12-10-reteste-aws-bug-aws-log-001-nicole.log`, `relatorios-diarios/2026-12-09/grupos/logistica-transporte-2026-12-09.md`.
- **Severidade:** Crítica (Bloqueante no ambiente AWS de integração)
- **Impacto:** Bloqueio de persistência na AWS eliminado; grupo reclassificado para **`APROVADO`** no relatório diário da AWS.
- **Status:** Corrigido e validado
- **Observações:** Issue #8 em `ArrozbR/portal-b2b-logistica-transporte` validada e encerrada em 10/12/2026. Nenhuma alteração ou criação de dados foi feita na AWS durante o reteste.

---

## 2. Validação dos Defeitos Históricos (Rodada Anterior — 30/11/2026)

### BUG-HIST-001 — Condição de corrida entre cancelamento de pedido e abertura de frete

- **Identificador:** `BUG-HIST-001`
- **Título:** Pedido cancelado simultaneamente à abertura do frete permanecia com solicitação `ABERTA`
- **Serviço afetado:** `logistica-service`
- **Requisito relacionado:** ESP-LOG-001 (`RN-06`, `RN-38`, `CA-92`, `ADR-030`)
- **Commit avaliado:** `a3c25a2` (04/12/2026, rodada diagnóstica) e revalidado em build limpo em `810f6af` (07/12/2026)
- **Descrição:** Trava consultiva transacional no PostgreSQL (`pg_advisory_xact_lock(hashtext('pedido:' || pedido_id))` via `travar_pedido` em `servico.py` e `rastreio.py`, e `tentar_travar_pedido` sem espera cruzada na rotina de prazos).
- **Pré-condições:** Ambiente limpo (`qa-logistica-nicole-r2`) com 2 réplicas de cada serviço, PostgreSQL 16 e Redpanda v24.2.7.
- **Passos para reprodução:** Executar `pytest testes_integracao/test_corrida_cancelamento.py -v` (40 pares simultâneos de `pedido_criado` + `pedido_atualizado CANCELADO`).
- **Resultado esperado:** Nenhum dos 40 pedidos permanece com solicitação aberta (`ABERTA`, `COTADA`, `SEM_COTACAO`); todos possuem solicitação `CANCELADA` ou registro em `logistica.pedido_cancelado`.
- **Resultado obtido:** Aprovado no build limpo (`1 passed in 3.59s` no teste dedicado e aprovado novamente na suíte completa de 20 testes).
- **Evidências:** `evidencias/2026-12-07-regressao-cancelamento-nicole.log`, `evidencias/2026-12-07-testes-integracao-nicole.log` (e evidências anteriores de 04/12).
- **Severidade:** Alta (histórica)
- **Impacto:** Inconsistência eliminada sob concorrência entre réplicas.
- **Status:** Corrigido e validado
- **Observações:** Validado em build limpo sem nenhuma mitigação externa.

---

### BUG-HIST-002 — Peso de `0,001 kg` arredondado indevidamente para `0,00`

- **Identificador:** `BUG-HIST-002`
- **Título:** Precisão de 2 casas decimais no banco rejeitava cargas de `0,001 kg` (arredondamento para `0,00`)
- **Serviço afetado:** `logistica-service` e `transportadoras-service`
- **Requisito relacionado:** ESP-LOG-001 (`RN-01`, `CA-93`); ESP-TRP-001 (`SolicitacaoRecebida`); contrato `ESP-PED-001`
- **Commit avaliado:** `a3c25a2` (04/12/2026, rodada diagnóstica) e revalidado em build limpo em `810f6af` (07/12/2026)
- **Descrição:** Migrações `009_peso_tres_casas.sql` e `006_peso_tres_casas.sql` (`NUMERIC(13,3)`) + validação `peso_dentro_das_casas` em `logistica/regras.py` (enviando >3 casas direto para DLT na 1ª tentativa).
- **Pré-condições:** Ambiente limpo (`qa-logistica-nicole-r2`) com migrações aplicadas.
- **Passos para reprodução:** Executar `test_regras.py`, `testes_integracao/test_peso_da_carga.py` e `TC-QA-04` (`test_complementares_qa.py`).
- **Resultado esperado:** `0,001 kg` e `12345,678 kg` persistidos exatamente como `Decimal` nos dois schemas e retornados pela API; `0`, `-10,5` e `0,0001` enviados à DLT na 1ª tentativa.
- **Resultado obtido:** Todos aprovados no build limpo (`2 passed in 3.55s` em `test_peso_da_carga.py` + `TC-QA-04` aprovado).
- **Evidências:** `evidencias/2026-12-07-regressao-peso-nicole.log`, `evidencias/2026-12-07-testes-complementares-nicole.log`, `evidencias/2026-12-07-pytest-logistica-nicole.log`.
- **Severidade:** Alta (histórica)
- **Impacto:** Conformidade plena com o contrato de Pedidos (precisão em gramas).
- **Status:** Corrigido e validado
- **Observações:** Validado em build limpo sem nenhuma mitigação externa.

---

## 3. Limitações e Impedimentos Externos (Não Atribuídos ao Grupo de Logística)

### IMP-INFRA-001 — Integração local acoplada ao kit compartilhado da Infraestrutura

- **Identificador:** `IMP-INFRA-001`
- **Título:** Kit compartilhado `portal-b2b-kit-infra` na `main` QA (`afa8bf3`) não iniciava o Redpanda localmente no Windows
- **Serviço afetado:** Infraestrutura compartilhada (externo à entrega de Logística)
- **Descrição:** Na `main` do repositório de QA (`afa8bf3`, commit `348cda6`), o Redpanda do kit não inicia localmente (`opção --set não reconhecida`). Embora o repositório de Infraestrutura tenha novos commits (`55e09a7` na sincronização pendente), a validação de Logística acoplada ao kit compartilhado permanece fora de escopo até consolidação da Infraestrutura. Todos os testes de integração e carga de Logística foram executados contra o `docker-compose.yml` próprio do módulo (`redpanda:v24.2.7`).
- **Status:** Bloqueado (responsabilidade externa — Infraestrutura)

### IMP-EXT-001 — Integração ponta a ponta na AWS: transportadora e entrega reais validadas (13/12); ressalva externa sobre endereço antigo do ALB (11/12)

- **Identificador:** `IMP-EXT-001`
- **Título:** Fluxo real com transportadora homologada e entrega `EM_TRANSITO` superado em `1bcbf7d` (13/12); `HTTP 403` da rodada automática de 11/12 restrito ao endereço antigo do ALB (Infraestrutura)
- **Serviço afetado:** Infraestrutura / script automático `qa-diario/coletar_aws.py` (externo à entrega de Logística)
- **Descrição:** Com os commits `dac8a61` e `74a71c2` (`EV-06`, até `1bcbf7d`), a pendência anterior de transportadora homologada foi **superada na AWS**: na validação ao vivo de 13/12/2026 no domínio oficial (`https://portal-b2b.printf-pedro.com.br`, TLS válido), foram validados **48/48 casos (0 falhas)** incluindo transportadora real (`GET /api/v1/transportadoras/minha` → `200`, frota com `2` motoristas e `2` veículos), solicitação `SELECIONADA` com cotação e comparação (`200`), entrega real `EM_TRANSITO` (`progresso=0.2038`, `4.469` eventos de rastreio reais), isolamento multi-tenant por ID direto (`Matriz BUYER` → `404`) e RBAC (`BUYER` na frota e `CARRIER` em entregas → `403`), além de **`249/249` testes unitários aprovados** localmente em `1bcbf7d`. Quanto à classificação `RECUSADO` no relatório automático de 11/12 (3 falhas `403` sem login), confirmou-se em 13/12 que ela **não é defeito de Logística**: o acesso pelo endereço antigo do ALB (`portal-b2b-integracao-alb-...`) passou a retornar `403` direto do `awselb/2.0` para todos os serviços após a migração para o domínio oficial (`portal-b2b.printf-pedro.com.br`), exigindo apenas atualização da URL padrão no script de coleta automática (`qa-diario/coletar_aws.py`).
- **Status:** Superado para Logística em 13/12/2026 *(pendência residual restrita à URL do ALB antigo na coleta automática de QA / Infraestrutura)*
