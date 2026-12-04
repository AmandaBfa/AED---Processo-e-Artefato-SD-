# Registro de Falhas e Impedimentos — Logística e Transporte

**Projeto:** Portal B2B Distribuído (Sistemas Distribuídos — 2026)  
**Entrega avaliada:** `portal-b2b-logistica-transporte` (`logistica-service` e `transportadoras-service`)  
**Commit de origem avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a` (`a3c25a2`, via branch QA `qa/sincronizacao-1fc34a0d09e709480f114740b551239b92327916`, commit `3f6ec15`)  
**Data da avaliação:** 04/12/2026  
**Responsável QA:** Nicole Gomes C Yssob  

---

## 1. Defeitos da Aplicação / Empacotamento (Rodada Atual — 04/12/2026)

### BUG-LOG-001 — Build limpo falha com HTTP 500 em todas as rotas por dependências não fixadas (`fastapi 0.165.1` + `opentelemetry-api 1.46.0`)

- **Identificador:** `BUG-LOG-001`
- **Título:** Dependências sem travamento de versão em `comum/pyproject.toml` quebram 100% dos endpoints HTTP e 19 testes unitários em builds limpos
- **Serviço afetado:** `comum`, `logistica-service`, `transportadoras-service`, `usuarios-falso`, `pedidos-falso`
- **Requisito relacionado:** ESP-LOG-001 (§5 Restrições técnicas, API-01 a API-19); ESP-TRP-001 (§5 Restrições técnicas, API-01 a API-17)
- **Commit avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a`
- **Descrição:** O arquivo `comum/pyproject.toml` declara dependências apenas com limite inferior (`"fastapi>=0.115"`), sem limite superior, arquivo de restrições (*constraints*) ou *lockfile*. Ambos os `Dockerfile` executam `RUN pip install /opt/comum`. Em um build limpo realizado em 04/12/2026, o `pip` resolveu `fastapi==0.165.1` em conjunto com `opentelemetry-api==1.46.0`, que possui incompatibilidade de assinatura em `fastapi/telemetry/_asgi.py:332` (`TypeError: get_logger() takes 1 positional argument but 3 positional arguments (and 1 keyword-only argument) were given`). Como consequência, toda requisição HTTP ASGI dispara exceção antes de alcançar as rotas da aplicação.
- **Pré-condições:** Ambiente limpo com acesso ao PyPI (`.venv` nova ou `docker compose up -d --build` sem cache de imagem antiga).
- **Passos para reprodução:**
  1. Extrair o commit `a3c25a2` em uma pasta temporária isolada.
  2. Executar `python -m venv .venv` e `.venv/Scripts/python -m pip install -e "comum[testes]"`.
  3. Executar `.venv/Scripts/python -m pytest -v`.
  4. Executar `docker compose up -d --build` e consultar `GET http://localhost:8108/health/ready`, `GET http://localhost:8109/health/ready` ou `GET http://localhost:8088/api/v1/usuarios/demonstracao`.
- **Resultado esperado:** Todos os 213 testes unitários aprovados; endpoints `/health/ready` respondendo `HTTP 200` com `{"status": "READY", "checks": {"banco": "UP", "kafka": "UP"}}`.
- **Resultado obtido:**
  - Suíte unitária (`pytest -v`): 194 aprovados e **19 reprovados** (todos os 13 testes de `comum/tests/test_pedidos_falso.py` e todos os 6 de `comum/tests/test_usuarios_falso.py`), todos com o mesmo `TypeError` em `fastapi/telemetry/_asgi.py:332`.
  - Contêineres Docker (`qa-logistica-nicole`): PostgreSQL e Redpanda sobem saudáveis e os consumidores Kafka conectam, mas **100% dos endpoints HTTP** nas 4 réplicas (`8108`, `8118`, `8109`, `8119`) e no portal (`8088`) respondem **HTTP 500**.
  - Suíte de integração (`pytest testes_integracao -v`): **20 testes bloqueados/ignorados** porque `conftest.py` valida `/health/ready == 200`.
- **Evidências:**
  - `evidencias/2026-12-04-pytest-logistica-nicole.log`
  - `evidencias/2026-12-04-docker-build-limpo-nicole.log`
  - `evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log`
  - Confirmação de causa raiz na rodada diagnóstica (apenas restringindo `opentelemetry-api<1.46`, instalando `1.45.3`): `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log` (213/213 aprovados) e `evidencias/2026-12-04-testes-integracao-nicole.log` (20/20 aprovados).
- **Severidade:** Crítica (Bloqueante)
- **Impacto:** Impede o funcionamento de todas as APIs REST em qualquer instalação limpa (máquina do professor, ambiente de QA e pipelines de deploy na AWS via `.github/workflows/deploy-logistica.yml` e `deploy-transportadoras.yml`).
- **Status:** Aberto
- **Observações:** Correção recomendada: fixar versões testadas em `comum/pyproject.toml` ou fornecer `requirements.lock` / `constraints.txt` nos Dockerfiles (por exemplo, restringindo `opentelemetry-api<1.46` e/ou travando `fastapi` em versão validada).

---

### BUG-LOG-002 — Violação dos thresholds de latência `p95` sob carga em ambiente local (WSL2 / 3,72 GiB RAM)

- **Identificador:** `BUG-LOG-002`
- **Título:** Latência `p95` acima dos thresholds configurados nos scripts `k6` (`leitura.js` e `escrita.js`) em execução local isolada
- **Serviço afetado:** `logistica-service`, `transportadoras-service`, `portal` (Nginx)
- **Requisito relacionado:** Critério de desempenho do kit de infraestrutura (guia §10.2: `p95 <= 500 ms` para leitura com 200 requisições simultâneas e `< 1%` de erro; `p95 <= 1000 ms` para escrita) e thresholds de `testes_carga/leitura.js` e `testes_carga/escrita.js`
- **Commit avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a` (rodada diagnóstica com `opentelemetry-api==1.45.3`)
- **Descrição:** Na execução local isolada dos dois cenários de carga com `grafana/k6:0.54.0`:
  - Em `leitura.js` (200 VUs, 30 s, 5.016 requisições, 157,49 req/s): taxa de erros HTTP foi `0,00%`, porém os percentis `p95` ficaram em `2,48 s` (`entregas`), `2,35 s` (`rastreio`) e `2,08 s` (`comparacao`), acima do limite de `500 ms` (`EXIT_LEITURA=99`).
  - Em `escrita.js` (`TAXA=10` pedidos/s, 60 s, 9.171 requisições, 115,07 req/s): taxa de erros HTTP foi `0,00%` e `solicitacoes_duplicadas = 0`, `criar_pedido` teve `p95 = 61,38 ms` (aprovado), mas `rota:escolher` teve `p95 = 909,37 ms` (acima dos `500 ms` definidos no script `escrita.js`, embora abaixo dos `1.000 ms` citados no relatório técnico §11.3), `pedido_ate_cotacoes` teve `p95 = 33,08 s` (acima de `20 s`), 18/258 pedidos não concluíram abertura/cotação dentro do timeout de 40 s e 342 iterações foram descartadas (`dropped_iterations`) ao saturar `maxVUs=120` (`EXIT_ESCRITA=99`).
- **Pré-condições:** Ambiente diagnóstico `qa-logistica-nicole-diag` em execução no Docker Desktop (WSL2, 8 CPUs, 3,722 GiB RAM), com relógio em `1x` e ao menos uma entrega persistida.
- **Passos para reprodução:**
  1. Subir o ambiente diagnóstico e executar a suíte de integração para gerar entregas.
  2. Executar `docker run --rm --network qa-logistica-nicole-diag_default -v "<pasta>/testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/leitura.js`.
  3. Executar `docker run --rm --network qa-logistica-nicole-diag_default -e TAXA=10 -v "<pasta>/testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/escrita.js`.
- **Resultado esperado:** Thresholds de `leitura.js` (`p95 < 500 ms`) e `escrita.js` (`rota:escolher p95 < 500 ms`, `pedido_ate_cotacoes p95 < 20 s`) atendidos com `EXIT=0`.
- **Resultado obtido:** Ambos os cenários encerraram com `EXIT=99` por violação de latência `p95`, mantendo `0,00%` de erros HTTP e `0` solicitações duplicadas. Memória permaneceu controlada (`logistica-1`: 82,4 MiB; `logistica-2`: 86,3 MiB; `postgres`: 154,6 MiB; `redpanda`: 392,2 MiB).
- **Evidências:** `evidencias/2026-12-04-testes-carga-nicole.log`
- **Severidade:** Média
- **Impacto:** Sob alta concorrência sustentada (200 VUs sem pausa ou 10 pedidos/s ponta a ponta), o enfileiramento sobre o pool de conexões limitado pelo kit (`DB_POOL_MAX=5` por réplica = 10 conexões totais) degrada a latência `p95` em ambientes com recursos mais restritos (WSL2 3,72 GiB RAM), embora sem perda de integridade nem falhas HTTP.
- **Status:** Aberto
- **Observações:** O próprio relatório técnico do grupo (§11.3) já registrava margem estreita (`470–477 ms` para limite de `500 ms`) devido à restrição de `DB_POOL_MAX=5` imposta pelo kit. Recomenda-se revisar consultas com múltiplos `JOIN`/`SELECT` em `comparacao`/`entregas` (reduzindo round-trips por requisição dentro da transação) e documentar o perfil de hardware de referência para reprodução dos testes de carga.

---

### BUG-LOG-003 — Divergências pontuais de documentação frente à implementação atual

- **Identificador:** `BUG-LOG-003`
- **Título:** Inconsistências de contagem de testes, escopo documental e threshold entre documentação e código/scripts
- **Serviço afetado:** Documentação (`README.md`, `docs/07-relatorio-tecnico.md`, `docs/especificacoes/ESP-LOG-001_Logistica.md`, `testes_carga/escrita.js`)
- **Requisito relacionado:** Rastreabilidade e conformidade documental (ESP-LOG-001 §3.1/§3.2/§5; Relatório Técnico §11)
- **Commit avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a`
- **Descrição:** Na conferência entre documentação e código-fonte foram identificadas três divergências objetivas:
  1. `docs/07-relatorio-tecnico.md` (§11.1) registra `142` testes unitários e `9` testes de integração, e `README.md` (linha 131) cita `10 testes` de integração; na implementação real de `a3c25a2` há **213 testes unitários** e **20 testes de integração**.
  2. `docs/07-relatorio-tecnico.md` (§11.3) informa que o critério de escrita do kit é `p95 <= 1000 ms`, enquanto `testes_carga/escrita.js` (linha 48) aplica threshold `p(95)<500` para `rota:escolher`.
  3. `docs/especificacoes/ESP-LOG-001_Logistica.md` (§5, tabela de restrições técnicas) afirma que `fpdf2`, `notificacoes.py` e `documentos.py` ficam "fora desta versão (§3.2)", contradizendo §3.1 e as rotas API-16 a API-19 presentes na mesma especificação e implementadas no serviço.
- **Pré-condições:** Inspeção estática dos arquivos no commit `a3c25a2`.
- **Passos para reprodução:** Comparar `README.md:131`, `docs/07-relatorio-tecnico.md:202-203,239`, `docs/especificacoes/ESP-LOG-001_Logistica.md:62-63,110,113` e `testes_carga/escrita.js:48` com a coleta real do `pytest`.
- **Resultado esperado:** Documentação alinhada com a quantidade real de testes, escopo ativo e critérios de carga.
- **Resultado obtido:** Valores desatualizados ou contraditórios entre documentos.
- **Evidências:** `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log`, `evidencias/2026-12-04-testes-integracao-nicole.log`, inspeção de código/documentação em `a3c25a2`.
- **Severidade:** Baixa
- **Impacto:** Não afeta o funcionamento em execução, mas pode confundir avaliadores e comprometer a rastreabilidade formal (gate G1 do modelo ERS-LLM).
- **Status:** Aberto
- **Observações:** Ajuste puramente documental, de fácil correção.

---

## 2. Validação dos Defeitos Históricos (Rodada Anterior — 30/11/2026)

### BUG-HIST-001 — Condição de corrida entre cancelamento de pedido e abertura de frete

- **Identificador:** `BUG-HIST-001`
- **Título:** Pedido cancelado simultaneamente à abertura do frete permanecia com solicitação `ABERTA`
- **Serviço afetado:** `logistica-service`
- **Requisito relacionado:** ESP-LOG-001 (`RN-06`, `RN-38`, `CA-92`, `ADR-030`)
- **Commit avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a`
- **Descrição:** Eventos `pedido_criado` e `pedido_atualizado (CANCELADO)` chegam por tópicos Kafka distintos e podiam ser consumidos em paralelo pelas duas réplicas sem serialização por pedido. O grupo implementou trava consultiva transacional no PostgreSQL (`pg_advisory_xact_lock(hashtext('pedido:' || pedido_id))` via `travar_pedido` em `servico.py` e `rastreio.py`, e `tentar_travar_pedido` sem espera cruzada na rotina de prazos).
- **Pré-condições:** Ambiente diagnóstico com 2 réplicas de `logistica-service`, 2 de `transportadoras-service`, PostgreSQL e Redpanda ativos.
- **Passos para reprodução:** Executar `pytest testes_integracao/test_corrida_cancelamento.py -v` (publica simultaneamente 40 pares de `pedido_criado` + `pedido_atualizado CANCELADO` sem intervalo e verifica o banco após processamento de todos os 80 eventos).
- **Resultado esperado:** Nenhum dos 40 pedidos permanece com solicitação em status aberto (`ABERTA`, `COTADA`, `SEM_COTACAO`), e todo pedido possui solicitação `CANCELADA` ou registro em `logistica.pedido_cancelado`.
- **Resultado obtido:** Aprovado (`1 passed in 3.71s` no teste dedicado e aprovado novamente na suíte completa de integração).
- **Evidências:** `evidencias/2026-12-04-regressao-cancelamento-nicole.log`, `evidencias/2026-12-04-testes-integracao-nicole.log`, análise de `services/logistica-service/logistica/servico.py` e `rastreio.py`.
- **Severidade:** Alta (histórica)
- **Impacto:** Eliminada a inconsistência entre pedido cancelado e frete aberto sob concorrência entre réplicas.
- **Status:** Corrigido e validado *(validado em execução na rodada diagnóstica com `opentelemetry-api==1.45.3`; no build limpo original a execução automatizada ficou bloqueada pelo `BUG-LOG-001`)*
- **Observações:** Revisão de código confirmou também proteção contra *deadlock* na rotina de prazos via `pg_try_advisory_xact_lock`.

---

### BUG-HIST-002 — Peso de `0,001 kg` arredondado indevidamente para `0,00`

- **Identificador:** `BUG-HIST-002`
- **Título:** Precisão de 2 casas decimais no banco rejeitava cargas de `0,001 kg` (arredondamento para `0,00`)
- **Serviço afetado:** `logistica-service` e `transportadoras-service`
- **Requisito relacionado:** ESP-LOG-001 (`RN-01`, `CA-93`); ESP-TRP-001 (`SolicitacaoRecebida`); contrato `ESP-PED-001`
- **Commit avaliado:** `a3c25a226e187b439b25551de5d60ec52b19a48a`
- **Descrição:** As colunas `logistica.solicitacao_frete.peso_kg` e `transportadoras.solicitacao_recebida.peso_kg` foram alteradas para `NUMERIC(13,3)` nas migrações `009_peso_tres_casas.sql` e `006_peso_tres_casas.sql`. A função `peso_dentro_das_casas` em `logistica/regras.py` valida até 3 casas decimais via `Decimal(str(peso_kg))`, enviando valores com mais de 3 casas (`0,0001 kg`) direto para `logistica.dlt` na 1ª tentativa.
- **Pré-condições:** Ambiente diagnóstico com banco migrado até `009_peso_tres_casas.sql` / `006_peso_tres_casas.sql`.
- **Passos para reprodução:**
  1. Executar `pytest services/logistica-service/tests/test_regras.py -v` (testa `0.001`, `1234.567`, `"0.010"`, `0.0001`, `1234.5678`, `1e-7`).
  2. Executar `pytest testes_integracao/test_peso_da_carga.py -v` (`0.001 kg` nos dois bancos + cotações; `0.0001 kg` → DLT em `failedAtAttempt == 1`).
  3. Executar caso complementar `TC-QA-04` (`0`, `-10.5` → DLT; `12345.678` preservado no BD e na resposta JSON da API).
- **Resultado esperado:** `0,001 kg` e `12345,678 kg` persistidos exatamente como `Decimal` nos dois schemas e retornados corretamente na API; `0`, `-10,5` e `0,0001` enviados à DLT na 1ª tentativa.
- **Resultado obtido:** Todos os casos unitários, de regressão (`2 passed in 3.35s`) e complementares (`TC-QA-04`) aprovados.
- **Evidências:** `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log`, `evidencias/2026-12-04-regressao-peso-nicole.log`, `evidencias/2026-12-04-testes-complementares-nicole.log`.
- **Severidade:** Alta (histórica)
- **Impacto:** Garante conformidade com o contrato do grupo de Pedidos (precisão em gramas) sem rejeição falsa nem arredondamento silencioso.
- **Status:** Corrigido e validado *(validado em execução na rodada diagnóstica; sujeito ao `BUG-LOG-001` em build limpo)*
- **Observações:** Nenhuma regressão observada na exibição/serialização JSON do campo `peso_kg`.

---

## 3. Limitações e Impedimentos Externos (Não Atribuídos ao Grupo de Logística)

### IMP-INFRA-001 — Kit compartilhado da Infraestrutura (`afa8bf3`) não inicia o Redpanda localmente no Windows

- **Identificador:** `IMP-INFRA-001`
- **Título:** Redpanda falha na subida do `portal-b2b-kit-infra` (commit `afa8bf3`) por flag `--set` não reconhecida
- **Serviço afetado:** Infraestrutura compartilhada (`portal-b2b-kit-infra`, externo à entrega de Logística)
- **Commit avaliado:** `afa8bf3` (confirmado no repositório de QA pelo commit `348cda6` em 04/12/2026)
- **Descrição:** Conforme evidenciado no reteste do kit de Infraestrutura (`348cda6`), o Redpanda do ambiente compartilhado não inicia no Windows, impossibilitando a validação de Logística acoplada ao `compose.qa-local.yml`.
- **Impacto:** Testes de integração e carga de Logística foram executados com sucesso contra o `docker-compose.yml` próprio e autossuficiente da entrega de Logística (`redpanda:v24.2.7` + PostgreSQL 16 + 2 réplicas + Nginx), permanecendo pendente apenas a integração conjunta dentro do kit compartilhado da turma.
- **Status:** Bloqueado (responsabilidade do grupo de Infraestrutura)

### IMP-EXT-001 — Integração ponta a ponta com serviços reais de outros grupos (Pedidos, Autenticação, BDSD e Infraestrutura AWS)

- **Identificador:** `IMP-EXT-001`
- **Título:** Dependências entre grupos ainda não integradas em ambiente unificado
- **Serviço afetado:** Integração inter-grupos (`pedidos-service`, `Identity-Service`, `BDSD`, `portal-b2b-kit-infra`)
- **Descrição:** Nos testes locais, o papel de Autenticação e Pedidos foi simulado pelos contêineres `usuarios-falso` e `pedidos-falso` fornecidos pelo grupo. Permanecem pendentes de validação entre grupos: (a) emissão/validação de token RS256 real do `Identity-Service` (conforme documentado na própria `explicacoes/22-...md`), (b) consumo/produção real de eventos com o `pedidos-service`, (c) aplicação do DDL `docs/contratos/bdsd/logistica-transportadoras.sql` pelo grupo BDSD no banco central e (d) criação dos 4 tópicos novos (`rastreio_atualizado`, `entrega_concluida`, `frete_indisponivel`, `relogio_ajustado`) pela Infraestrutura.
- **Status:** Bloqueado (dependência externa entre grupos)
