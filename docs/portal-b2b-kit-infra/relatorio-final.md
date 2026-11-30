# Relatório Técnico de Avaliação de QA — Infraestrutura (`portal-b2b-kit-infra`)

**Disciplina:** Sistemas Distribuídos  
**Sistema:** Portal B2B Distribuído  
**Componente Avaliado:** Kit de Infraestrutura (`repositorios-analisados/portal-b2b-kit-infra`, commit `f791e23`)  
**Equipe de QA Responsável:** Amanda Barbosa, Antonio Calixto e Matheus Silva Pains  
**Data da Avaliação:** 30/11/2026  

> **Versão avaliada:** os resultados e o parecer da rodada original valem para `f791e23` (30/11/2026, 08h56). A seção 8.3 registra a revisão de código até `30c0b30` e a implantação anunciada pela Infraestrutura. O reteste permanece pendente. A cópia local já está em `76f863b`. Os dois commits após `30c0b30` (`36f3ebb` e `76f863b`) alteram o checklist de produção, o RDS (`apply_immediately`) e o alarme de hosts não saudáveis do ALB. Esse alarme corrigiu o nome da métrica (`UnHealthyHostCount`), mas o período passou de 10 s para 60 s. O comentário anterior vinculava os 10 s à detecção em até 15 s (RNF-02), então o reteste deve verificar se esse requisito continua atendido.

---

## 1. Resumo Executivo

A entrega da equipe de Infraestrutura (`portal-b2b-kit-infra`, commit `f791e23`) foi avaliada sob aspectos de configuração estática, segurança, observabilidade, mensageria, banco de dados, gateway e infraestrutura como código (Terraform/AWS).

Dos **55 requisitos** mapeados, **18 (32,73%)** foram considerados **Atendidos**, **6 (10,91%)** **Parciais**, **13 (23,64%)** **Não Atendidos** e **18 (32,73%)** **Não Validados** (dependentes de execução completa da stack em contêineres ou de ambiente AWS). Nos **58 testes estáticos** executados (de um total de **80 testes planejados**, sendo 22 dinâmicos), **30 foram aprovados (51,72%)** e **28 falharam (48,28%)**.

A camada Terraform/AWS apresenta boa aderência estrutural aos requisitos `INF-*` (rede multi-AZ, ALB/WAF, SSM, ECR, Secrets Manager, CloudWatch com KMS e Budget). Contudo, o ambiente local/reduzido e a camada de aplicação/observabilidade apresentam **falhas impeditivas** em requisitos obrigatórios (`Must`), incluindo credenciais literais versionadas em 16 arquivos, endpoints `/health/ready` e `/metrics` estáticos/fictícios, ausência do cliente `aiokafka` (eventos gravados apenas em memória), ausência de coletores/exportadores de observabilidade, exposição de portas sensíveis em `0.0.0.0` e ausência da suíte `make test`.

**Parecer Técnico Final:** **REPROVADO**.

---

## 2. Objetivo e Escopo da Avaliação

- **Objetivo:** Verificar objetivamente a conformidade da entrega de Infraestrutura (`portal-b2b-kit-infra`) frente aos requisitos funcionais de infraestrutura (`RFI-*`), requisitos de infraestrutura em nuvem (`INF-*`), requisitos não funcionais (`RNF-*`), contratos de eventos (`CT-E*`) e padrões de empacotamento (`SW-*`).
- **Escopo:** Inspeção estática automatizada e manual do repositório em `repositorios-analisados/portal-b2b-kit-infra`, validação de sintaxe (`docker compose config`, `py_compile`), consolidação dos artefatos de QA em `docs/portal-b2b-kit-infra/` e verificação de conectividade nos contêineres de infraestrutura locais disponíveis.
- **Fora de escopo / Limitações:** Provisionamento real em conta AWS (`terraform apply`), testes de caos completos na stack de 34 contêineres e validação em ambiente `hml`/`prod` na nuvem.

---

## 3. Arquivos e Componentes Analisados

- **Orquestração e Ambiente:** `docker-compose.yml`, `docker-compose.aws.yml`, `.env.example`, `.gitignore`, `Makefile`, `services/*-service/docker-compose.yml` (9 arquivos).
- **Gateway e Front-ends:** `gateway/nginx.conf`, `gateway/nginx.aws.conf`, `gateway/common_routes.conf`, `gateway/Dockerfile`, `frontends/Dockerfile`, `frontends/nginx.conf`.
- **Serviços e Biblioteca Comum:** `services/common/{auth.py,db.py,events.py,audit.py,consumer.py,errors.py,db_roles.sql}` e `services/*-service/{main.py,Dockerfile,requirements.txt}` (9 serviços).
- **Banco de Dados e Scripts:** `database/01-init.sql`, `scripts/{init_topics.sh,aws-init-rds.sh,aws-migrate-logistica.sh,aws-deploy-service.sh,aws-sync-env.sh}`.
- **Observabilidade:** `observabilidade/{prometheus.yml,alerts.yml,alertmanager.yml}`.
- **Infraestrutura como Código (Terraform):** `terraform/envs/{integracao,hml,prod}/*` e `terraform/modules/{network,security,alb,compute_app,compute_msg,rds,ecr,secrets,observability,budgets,scheduler}/*`, além de `terraform/scripts/{user_data_app.sh,user_data_msg.sh}`.
- **Documentação e Contratos:** `README.md`, `CONTRACTS.md`, `ORIENTACOES-ARQUITETURA-GRUPOS.md`, `docs/03-REQUISITOS-PORTAL-B2B-v1.0.md`, `docs/arquitetura-aws.md`.

---

## 4. Ambiente Utilizado para os Testes

- **Sistema Operacional:** Windows (PowerShell) com Git Bash disponível (`C:\Program Files\Git\bin\bash.exe`).
- **Ferramentas disponíveis:**
  - Docker Engine `29.10.1` / Docker Compose `v5.8.1`
  - Python 3 (`C:\msys64\ucrt64\bin\python.exe`)
  - Git (`C:\Program Files\Git\cmd\git.exe`)
- **Ferramentas ausentes no host:** `terraform`, `psql` (cliente local), `nginx` (local), `rpk` (local), `k6`.
- **Contêineres locais observados ativos:** `portal-b2b-pg-primary`, `portal-b2b-rp-0`, `portal-b2b-rp-1`, `portal-b2b-rp-2`, `portal_b2b_redis`.

---

## 5. Metodologia Aplicada

1. **Levantamento de requisitos:** Consolidação dos 55 requisitos aplicáveis a partir de `docs/03-REQUISITOS-PORTAL-B2B-v1.0.md`, `CONTRACTS.md`, `ORIENTACOES-ARQUITETURA-GRUPOS.md` e `docs/portal-b2b-kit-infra/matriz-rastreabilidade.csv`.
2. **Análise estática automatizada e revisão manual:** Validação via `qa-static-checks.py` (`static-results.json`, 58 verificações `ST-01` a `ST-41` e `T-INF-01` a `T-RNF-25`), revalidação direta de `docker compose config --quiet` (exit code 0), `py_compile` nos 17 módulos Python e inspeção direta de trechos críticos (ex.: `docker-compose.yml`).
3. **Verificação dinâmica parcial:** Inspeção dos serviços base em execução (`rpk cluster info`, `rpk topic list`, `redis-cli ping`, `psql` no contêiner `portal-b2b-pg-primary`).
4. **Classificação de severidade:**
   - **Crítica:** Compromete segurança, integridade, disponibilidade ou viola requisito obrigatório (`Must`) de forma impeditiva.
   - **Alta:** Funcionalidade obrigatória ausente ou incorreta com impacto direto na operação/validação.
   - **Média:** Desvio parcial ou limitação operacional relevante, sem bloqueio total imediato.
   - **Baixa / Informativa:** Oportunidade de melhoria ou inconsistência documental sem impacto funcional severo.

---

## 6. Requisitos Identificados

Foram identificados **55 requisitos** distribuídos em cinco grupos:
- **Infraestrutura Local/Reduzida (`RFI-*`):** 15 requisitos (`RFI-01` a `RFI-07`, `RFI-10` a `RFI-16`, incluindo `RFI-13.1` e `RFI-13.2`).
- **Infraestrutura AWS (`INF-*`):** 12 requisitos (`INF-01` a `INF-12`).
- **Requisitos Não Funcionais (`RNF-*`):** 19 requisitos (`RNF-02` a `RNF-05`, `RNF-16`, `RNF-19` a `RNF-22`, `RNF-29` a `RNF-37`, `RNF-41` a `RNF-43`).
- **Contratos de Eventos (`CT-E*`):** 3 requisitos (`CT-E07`, `CT-E08`, `CT-E09`).
- **Empacotamento e Software (`SW-*`):** 4 requisitos (`SW-01`, `SW-02`, `SW-03`, `SW-05`).
- *(Observação: requisitos `RNF-11`, `RNF-23`, `RNF-25`, `RNF-28`, `CT-A01`, `CT-A03`, `CT-A07`, `CA-07`, `CA-08` também foram cobertos nos testes estáticos associados.)*

---

## 7. Plano de Testes

O plano contempla **80 casos de teste**:
- **58 testes estáticos** (`ST-01` a `ST-41`, incluindo `ST-07a`/`ST-07b`, e `T-INF-01` a `T-INF-12`, `T-RNF-19`, `T-RNF-22`, `T-RNF-25`, `T-RNF-36`), automatizados em `docs/portal-b2b-kit-infra/qa-static-checks.py`.
- **22 testes dinâmicos** (`DT-01` a `DT-12`, `DT-14`, `DT-16` a `DT-24`), especificados em `docs/portal-b2b-kit-infra/qa-dynamic-tests.sh`, cobrindo subida completa (`make up`), subida parcial (`make infra-up`), replicação síncrona, TLS/redirect, rate limiting, `X-Correlation-Id`, balanceamento ativo-ativo, failover, roteamento de APIs/front-ends, tópicos Redpanda, segurança de portas e alertas Prometheus.

---

## 8. Resultados dos Testes

### 8.1 Resumo Quantitativo
- **Testes Estáticos Executados:** 58 / 58
  - **Aprovados (`PASS`):** 30 (**51,72%**)
  - **Reprovados (`FAIL`):** 28 (**48,28%**)
- **Testes Dinâmicos Planejados:** 22
  - **Executados no ciclo completo:** 0 (**Bloqueados** — stack completa de 34 contêineres não iniciada nesta rodada; apenas verificações pontuais de conectividade realizadas nos contêineres base já ativos).
- **Verificações Diretas Adicionais (30/11/2026):**
  - `docker compose --env-file .env.example -f docker-compose.yml config --quiet`: **PASS** (exit code `0`).
  - `python -m py_compile` em 17 arquivos Python de `services/`: **PASS** (17/17 compilados sem erro de sintaxe).
  - Contêineres locais ativos: Redpanda 3 nós (`rp-0`, `rp-1`, `rp-2`) respondendo a `rpk cluster info` (0 tópicos criados na instância ativa); Redis respondendo `PONG`.

### 8.2 Destaques de Conformidade Reconhecidos (`PASS`)
- `ST-01`, `ST-02`, `ST-03`, `ST-06`: `docker compose config` válido (raiz + 9 serviços), imagens com tags fixas (sem `:latest`), `restart: unless-stopped` em 34/34 serviços, portas `8101-8109` não publicadas no host.
- `ST-07a`: 11/11 Dockerfiles executam com usuário não-root.
- `ST-19`, `ST-21`, `ST-22`, `ST-23`, `ST-24`, `ST-25`, `ST-26`: TLS 1.2/1.3, rate limiting `100r/s` (`burst=50`, HTTP `429`), limite de corpo `1M`, timeouts `30s`, 9 prefixos `/api/v1/*`, 7 front-ends e upstreams `app1`/`app2`.
- `T-INF-01` a `T-INF-05`, `T-INF-07` a `T-INF-12`, `T-RNF-19`, `T-RNF-22`, `T-RNF-36`: Arquitetura Terraform/AWS bem estruturada (VPC multi-AZ, SGs restritos, ALB+ACM+Route53, EC2 cifradas, SSM sem porta 22, IAM sem `*:*`, ECR imutável com scan, Budget US$ 500/80%, WAF gerenciado, CloudWatch 30d com KMS, Secrets Manager sem senhas em `user_data`).

---

### 8.3 Atualização de observabilidade e integração (30/11/2026)

Às **16h01, horário de Brasília**, a equipe de Infraestrutura informou que a observabilidade havia sido configurada na AWS. No commit `30c0b30`, o código e o guia já descrevem logs no CloudWatch com retenção de 30 dias e KMS, painéis e alarmes via SNS, coleta de métricas pelo ADOT e envio de traces para o X-Ray. **Situação: implantação anunciada pela Infraestrutura, aguardando validação do QA na AWS.** [Guia de observabilidade](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/blob/30c0b30/docs/GUIA-OBSERVABILIDADE-GRUPOS.md)

| Item | Situação após revisão do código | Evidência a obter no reteste |
| --- | --- | --- |
| RNF-27 / RF-15 — Logs | O kit configura envio ao CloudWatch. Cada grupo é responsável por emitir logs JSON com `correlationId` e sem dados sensíveis. | Confirmar a chegada de logs correlacionados no CloudWatch e revisar os campos registrados. |
| RNF-31 — Métricas HTTP | O contador fixo foi substituído nos nove serviços de referência do kit por métricas Prometheus de requisições e latência. | Confirmar que os contadores e histogramas variam com tráfego e são coletados no Prometheus local e pelo ADOT na AWS. |
| RNF-32 — Tracing | O código prevê instrumentação OpenTelemetry e coleta via ADOT/X-Ray. Cada microsserviço precisa propagar `traceparent` nos eventos Kafka. | Correlacionar a publicação e o consumo de um evento no X-Ray. |
| RNF-29, RNF-05, RFI-12 e RFI-14 | O Loki local continua sem coletor configurado. O readiness permanece fixo. O kit segue sem `make test` e mantém as configurações fixas apontadas pela auditoria. | Reavaliar esses itens após correção no kit. |

O teste publicado por Logística indica que o SQL do BDSD pode coexistir com seus schemas atuais. Para o reteste integrado, preservar usuários e schemas do kit e conferir as migrações de peso `009` e `006`, ainda ausentes da lista de `aws-migrate-logistica.sh` em `30c0b30`. A execução no RDS segue pendente. [Evidência de Logística](https://github.com/ArrozbR/portal-b2b-logistica-transporte/commit/82a6e8f2b11317fb6c236174d2afd935cc82aaf3) · [Script de migração](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/blob/30c0b30/scripts/aws-migrate-logistica.sh)

## 9. Matriz de Rastreabilidade

A matriz completa de 55 requisitos está versionada em [`matriz-rastreabilidade.csv`](file:///C:/Users/matheuspains/OneDrive%20-%20Sociedade%20Goiana%20de%20Cultura/Área%20de%20Trabalho/AED---Processo-e-Artefato-SD-/docs/portal-b2b-kit-infra/matriz-rastreabilidade.csv). Abaixo, a síntese consolidada por status:

| Requisito | Componente Responsável | Casos de Teste | Evidência Principal | Status |
| :--- | :--- | :--- | :--- | :--- |
| **INF-01** a **INF-05**, **INF-07** a **INF-12** | `terraform/modules/*`, `terraform/envs/*` | `T-INF-01`..`05`, `07`..`12` | Recursos AWS declarados conforme especificação (observação: `terraform validate` não executado por ausência do CLI). | **Atendido** (11) |
| **RNF-19**, **RNF-22**, **RNF-36**, **RNF-41** | `terraform/modules/{secrets,alb,observability}`, `docs/arquitetura-aws.md` | `T-RNF-19`, `22`, `36`, inspeção | Secrets Manager, WAF Common+KnownBadInputs, logs 30d+KMS, runbook §7.3. | **Atendido** (4) |
| **CT-E08**, **SW-03**, **SW-05** | `CONTRACTS.md`, `.env.example`, `docker-compose.yml` | Inspeção, `ST-03` | 15 produtores definidos; `.env` ignorado; `unless-stopped` em 34/34 serviços. | **Atendido** (3) |
| **INF-06** | `terraform/envs/integracao/main.tf` | `T-INF-06` | Módulo RDS OK, mas `envs/integracao` força `multi_az=false`. | **Parcial** |
| **RNF-16** | `gateway/nginx.conf` | `ST-19`, `ST-20`, `DT-04` | TLS 1.2/1.3 OK; HTTP 8080 só redireciona 301 em `/ssl-redirect/`. | **Parcial** |
| **RNF-21** | `docker-compose.yml` | `ST-04`, `ST-05`, `ST-37`, `DT-19` | Ferramentas admin em `127.0.0.1`, mas Kafka UI sem login e portas de dados em `0.0.0.0`. | **Parcial** |
| **RNF-33** | `observabilidade/alerts.yml`, `docker-compose.yml` | `ST-32`, `ST-34` | Regra de alerta existe, mas falta `kafka-exporter`. | **Parcial** |
| **RNF-42** | `scripts/init_topics.sh`, `services/common/events.py` | `ST-12`, `ST-18`, `DT-13` | `acks=all` no código, mas sem `min.insync.replicas=2` e `aiokafka` ausente. | **Parcial** |
| **CT-E09** | `scripts/init_topics.sh`, `CONTRACTS.md` | `ST-11`, `DT-11` | Cria 22 tópicos + 9 DLT (requisito pede exatamente 15; docs divergem entre 15, 18 e 22). | **Parcial** |
| **RFI-11**, **RFI-15** | `scripts/` | `ST-39` | `scripts/deploy.sh` e `scripts/rolling_update.sh` ausentes. | **Não Atendido** (2) |
| **RFI-12** | `Makefile`, `tests/` | `ST-38` | Sem alvo `make test` e diretório `tests/` inexistente. | **Não Atendido** |
| **RFI-13.1** | `docker-compose.yml` (PgAdmin) | `ST-36` | Sem `servers.json` / `PGADMIN_SERVER_JSON_FILE`. | **Não Atendido** |
| **RFI-14** | `services/common/*`, `services/*/main.py` | `ST-09`, `ST-08` | Defaults literais de host/senha/JWT e `PORT` constante em 9/9 serviços. | **Não Atendido** |
| **RNF-05** | `services/*/main.py`, `gateway/nginx.conf` | `ST-16`, `DT-23` | `/health/ready` retorna `READY` fixo sem testar PostgreSQL ou Redpanda. | **Não Atendido** |
| **RNF-20** | `docker-compose.yml` | `ST-40` | Sem TLS no PostgreSQL e Redpanda locais. | **Não Atendido** |
| **RNF-29**, **RNF-30**, **RNF-31**, **RNF-32**, **RNF-34** | `docker-compose.yml`, `observabilidade/*`, `services/*` | `ST-17`, `ST-29`..`33` | Sem Promtail/driver Loki, sem cAdvisor/node-exporter, `/metrics` constante, sem OTel Collector, sem `postgres-exporter`. | **Não Atendido** (5) |
| **CT-E07** | `scripts/`, `Makefile` | `ST-15` | Nenhum registro de schemas no Schema Registry. | **Não Atendido** |
| **RFI-01**..**07**, **RFI-10**, **RFI-13.2**, **RFI-16**, **RNF-02**..**04**, **RNF-35**, **RNF-37**, **RNF-43**, **SW-01**, **SW-02** | Stack completa / AWS `hml` | `DT-01`..`24`, `ST-*` | Dependentes de execução dinâmica completa ou exercício em `hml`. | **Não Validado** (18) |

---

## 10. Falhas Identificadas e Respectivas Evidências

| ID | Severidade | Descrição da Falha | Evidência Objetiva | Requisitos Impactados |
| :--- | :--- | :--- | :--- | :--- |
| **F-01** | **Crítica** | Credenciais literais versionadas no repositório | `ST-08`: 52 ocorrências em 16 arquivos (ex.: `docker-compose.yml` L34 `${POSTGRES_MASTER_PASSWORD:-AdminMasterPass2026!#}`, `database/01-init.sql`, `services/common/auth.py`, `db.py`, `db_roles.sql`, 9 composes de serviço). | `CA-07`, `RES-13`, `SW-03`, `RFI-14` |
| **F-02** | **Crítica** | `/health/ready` não verifica dependências reais | `ST-16`: 9/9 serviços e o gateway (`nginx.conf`) retornam `READY` estático sem testar PostgreSQL ou Redpanda (não devolvem `503`). | `RNF-05`, `INF-03` |
| **F-03** | **Crítica** | Publicação de eventos simulada em memória (`aiokafka` ausente) | `ST-18`: 0/9 `requirements.txt` declaram `aiokafka`; `services/common/events.py` captura `ImportError` e grava apenas em memória. | `RF-14`, `RFI-06`, `RNF-42` |
| **F-04** | **Crítica** | Ausência de suíte de testes automatizados (`make test`) | `ST-38`: `Makefile` não possui alvo `test` e diretório `tests/` não existe. | `RFI-12` |
| **F-05** | **Alta** | Exposição de portas de dados, mensageria e observabilidade em `0.0.0.0` | `ST-05`: `pg-primary` (5432), `pg-replica` (5433), `redis` (6379), `prometheus` (9090), `alertmanager` (9093), `loki` (3100), `jaeger` (4317/4318), `rp-0` (19092/18081) publicados sem bind `127.0.0.1`. | `CA-08`, `RNF-21` |
| **F-06** | **Alta** | Pilha de observabilidade incompleta (métricas, logs, traces e exporters) | `ST-17`, `ST-29`..`ST-33`, `ST-35`: `/metrics` com contador constante em 9/9 serviços; ausência de Promtail/driver Loki, cAdvisor, node-exporter, OTel Collector, kafka-exporter e postgres-exporter; Prometheus raspa `gateway:8080/metrics` que cai em `location /` (texto livre). | `RNF-29`, `RNF-30`, `RNF-31`, `RNF-32`, `RNF-33`, `RNF-34`, `RNF-35` |
| **F-07** | **Alta** | Falhas na governança de tópicos e Schema Registry | `ST-11`, `ST-12`, `ST-14`, `ST-15`: `init_topics.sh` cria 22 tópicos (divergindo de 15 exigidos), omite `min.insync.replicas=2`, mascara erros com 4 ocorrências de `\|\| true` e não registra schemas no Schema Registry. | `CT-E07`, `CT-E09`, `RFI-07`, `RNF-42` |
| **F-08** | **Alta** | Configuração fixa no código (não parametrizada por ambiente) | `ST-09`: defaults literais em `services/common` (`DB_HOST`, `DB_PASSWORD`, `JWT_SECRET_KEY`, `KAFKA_BOOTSTRAP_SERVERS`) e `PORT` constante em 9/9 `main.py`. | `RFI-14` |
| **F-09** | **Média** | Redirecionamento HTTP→HTTPS (301) restrito a `/ssl-redirect/` | `ST-20`: porta `8080` serve rotas em HTTP em `location /` em vez de redirecionar 301 para HTTPS em todas as rotas. | `RNF-16` |
| **F-10** | **Média** | Risco de falha no boot parcial (`make infra-up`) e bloqueio de commits | `ST-27`, `ST-41`: `gateway` tem `depends_on` apenas de 3 serviços, mas `nginx.conf` resolve 18 hosts no boot; `pg-primary` usa `synchronous_standby_names=FIRST 1 (walreceiver)` enquanto `make infra-up` não sobe `pg-replica` *(hipótese técnica a confirmar em execução isolada)*. | `RFI-01`, `RFI-08.1` |
| **F-11** | **Média** | Rotação automática de segredos RDS e TLS local ausentes | `T-RNF-25`, `ST-40`: ausência de `aws_secretsmanager_secret_rotation` no Terraform; ausência de TLS no PostgreSQL/Redpanda locais. | `RNF-25`, `RNF-20` |
| **F-12** | **Média** | Scripts de deploy/rolling update, PgAdmin e autenticação Kafka UI | `ST-36`, `ST-37`, `ST-39`: ausência de `scripts/deploy.sh`, `scripts/rolling_update.sh`, `servers.json` no PgAdmin e `AUTH_TYPE` no Kafka UI. | `RFI-11`, `RFI-13.1`, `RFI-15`, `RNF-21` |
| **F-13** | **Baixa** | `envs/integracao` força `multi_az=false` no RDS; rotas desconhecidas retornam `200`; Dockerfiles single-stage | `T-INF-06`, `ST-28`, `ST-07b`: desvio em `integracao/main.tf`; `location /` retorna `200 text/plain` para rotas `/api/v1/*` desconhecidas; `gateway/Dockerfile` e `frontends/Dockerfile` são single-stage. | `INF-06`, `CT-A01`, `CT-A03`, `SW-01` |

---

## 11. Indicadores de Qualidade e Conformidade

| Indicador | Fórmula / Base | Valor |
| :--- | :--- | :--- |
| **Requisitos Atendidos** | `18 / 55` | **32,73%** |
| **Requisitos Parcialmente Atendidos** | `6 / 55` | **10,91%** |
| **Requisitos Não Atendidos** | `13 / 55` | **23,64%** |
| **Requisitos Não Validados** | `18 / 55` | **32,73%** |
| **Cobertura dos Testes Planejados** | `58 executados / 80 planejados` | **72,50%** |
| **Taxa de Aprovação dos Testes Executados** | `30 PASS / 58 executados` | **51,72%** |

> **Nota metodológica:** Requisitos **Não Validados** (32,73%) não foram contabilizados como atendidos. A taxa de aprovação dos testes executados (51,72%) reflete apenas as 58 verificações estáticas e não deve ser confundida com conformidade geral do projeto (32,73% de requisitos plenamente atendidos).

---

## 12. Limitações da Avaliação

1. **Testes dinâmicos (`DT-01` a `DT-24`) não executados integralmente:** A suíte `qa-dynamic-tests.sh` não foi executada contra a stack completa de 34 contêineres; portanto, 18 requisitos dependentes de runtime (failover, latência, caos, consumo real de eventos, carga de ativos) permanecem como **Não Validados**.
2. **Ausência de `terraform` CLI e conta AWS:** Os módulos Terraform foram validados por inspeção estática de código HCL, sem `terraform validate`, `terraform plan` ou exercício de recuperação em `hml` (`RNF-37`).
3. **Incompatibilidade Windows no script `qa-static-checks.py`:** O script original assume separador `/` em `os.path.relpath` e `/bin/bash` via WSL, o que exige adaptação para execução nativa em Windows (os resultados estáticos consolidados em `static-results.json` foram validados em conjunto com `docker compose config` e `py_compile` nativos).

---

## 13. Recomendações de Correção

1. **Segurança (Prioridade Imediata):** Remover todas as credenciais literais dos 16 arquivos (`ST-08`), exigir variáveis de ambiente sem fallback inseguro (`ST-09`), restringir portas de dados/mensageria/observabilidade a `127.0.0.1` (`ST-05`), habilitar autenticação no Kafka UI (`ST-37`) e configurar `aws_secretsmanager_secret_rotation` (`T-RNF-25`).
2. **Saúde, Mensageria e Contratos:** Implementar checagem real de PostgreSQL e Redpanda em `/health/ready` com retorno `503` em falha (`ST-16`); adicionar `aiokafka` aos `requirements.txt` (`ST-18`); alinhar `init_topics.sh` para exatamente 15 tópicos de negócio, `min.insync.replicas=2`, remoção de `|| true` e registro de schemas no Schema Registry (`ST-11`, `ST-12`, `ST-14`, `ST-15`).
3. **Observabilidade:** Instrumentar `/metrics` reais nos 9 serviços (`ST-17`), corrigir o endpoint de métricas do gateway (`ST-35`) e adicionar Promtail/driver Loki, cAdvisor, node-exporter, OTel Collector, kafka-exporter e postgres-exporter (`ST-29`..`ST-33`).
4. **Gateway e Operação:** Redirecionar todas as rotas HTTP `8080` com `301` para HTTPS (`ST-20`), retornar `404` JSON para `/api/v1/*` desconhecidas (`ST-28`), ajustar `depends_on`/resolução dinâmica de upstreams no Nginx (`ST-27`) e condicionar `synchronous_standby_names` à presença de réplica (`ST-41`).
5. **Entregáveis de Automação:** Criar alvo `make test` com saída em `tests/results/<ID>.json` (`ST-38`), adicionar `scripts/deploy.sh`, `scripts/rolling_update.sh` (`ST-39`) e `servers.json` no PgAdmin (`ST-36`).

---

## 14. Testes que Deverão Ser Repetidos Após as Correções

- **Regressão Estática Completa:** Reexecutar todos os 28 casos `FAIL` de `qa-static-checks.py` (`ST-05`, `ST-07b`, `ST-08`, `ST-09`, `ST-11`, `ST-12`, `ST-14`..`ST-18`, `ST-20`, `ST-27`..`ST-33`, `ST-35`..`ST-41`, `T-INF-06`, `T-RNF-25`), além de `terraform validate` nos 3 ambientes (`integracao`, `hml`, `prod`).
- **Execução Dinâmica Completa:** Executar todos os 22 casos de `qa-dynamic-tests.sh` (`DT-01` a `DT-24`) em ambiente limpo com Docker Compose, com atenção especial a `DT-01` (subida completa), `DT-02` (`make infra-up`), `DT-03` (commit sem réplica), `DT-04` (TLS/301), `DT-08` (failover), `DT-11`/`DT-12` (Redpanda) e `DT-23` (`/health/ready` com `503`).

---

## 15. Parecer Técnico Final

**Classificação:** **REPROVADO**

**Justificativa Objetiva:** Embora a modelagem Terraform/AWS demonstre boa aderência arquitetural (11 de 12 requisitos `INF-*` atendidos estaticamente), a entrega apresenta **múltiplas falhas críticas e impeditivas em requisitos obrigatórios (`Must`)**, comprovadas por evidências estáticas reprodutíveis: exposição de credenciais literais em 16 arquivos, `/health/ready` e `/metrics` fictícios, ausência de publicação real no Redpanda (`aiokafka` não instalado), ausência de `make test`, lacunas estruturais na pilha de observabilidade e exposição de serviços internos em `0.0.0.0`. Com apenas **32,73%** dos requisitos atendidos, **23,64%** não atendidos, **10,91%** parciais e **32,73%** ainda não validados dinamicamente, a entrega não reúne condições técnicas para aprovação na versão atual (commit `f791e23`).
