# Status Report de QA — Logística e Transporte

**Projeto:** Portal B2B Distribuído (Sistemas Distribuídos — 2026)  
**Entrega avaliada:** `portal-b2b-logistica-transporte` (`logistica-service` + `transportadoras-service`)  
**Última atualização:** 09/12/2026 (validação ao vivo AWS — somente leitura) · **Responsável QA:** Nicole Gomes C Yssob  
**Versão avaliada atual:** commit de origem `810f6af` (cópia sincronizada na `main` de QA; atualizada frente a `origin/main` em 09/12/2026)

---

## 1. Situação atual da entrega

**Parecer atualizado (`810f6af`):**
- **Ambiente local isolado (07/12/2026):** **Aprovado com ressalvas** *(evolução em relação ao parecer "Reprovado" de 04/12/2026 em `a3c25a2`)*.
- **Ambiente AWS de integração (relatórios diários 07–08/12 e confirmação ao vivo em 09/12/2026):** **RECUSADO** *(bloqueado por `BUG-AWS-LOG-001` — HTTP 500 nas rotas dependentes de tabelas renomeadas no `BDSD` / `L25`)*.

Na validação ao vivo na AWS em 09/12/2026 (somente leitura, sem UX/UI), confirmou-se que saúde (`/health/ready`), autenticação JWT RS256 (`Identity-Service`), exigência de contexto (`403`), RBAC entre perfis (`403`), validação de entrada (`422` RFC 7807), propagação de `X-Correlation-Id` e as rotas `/api/v1/logistica/notificacoes` e `/api/v1/logistica/relogio` (`200`) funcionam corretamente. Já todas as 25 chamadas autenticadas sobre `transportadoras.transportadora` e `logistica.solicitacao_frete` (incluindo as 16 do relatório diário) falharam com HTTP 500 `ERRO_INTERNO`, comprovando a causa raiz na divergência de schema com `010_logistica_transportadoras.sql` do `BDSD` (`L25`). A auditoria estática de contratos em 09/12 também confirmou compatibilidade de `pedido_atualizado` com `pedidos-service` (`349225b`, descartando o falso positivo do Conflito #1 de `analise-requisitos.md`) e provisionamento dos 4 tópicos extras na Infraestrutura (`3b69e72`).

O bloqueador crítico da rodada anterior (**`BUG-LOG-001`**) e as divergências documentais (**`BUG-LOG-003`**) foram **corrigidos e integralmente validados em build limpo sem cache**. Todos os **252 testes automatizados** (223 unitários com e sem `-c`, 20 integração distribuída e 9 complementares de QA), além das novas rotas `/health/live`, `/api/v1/auth/me` e prioridade `JWT_JWKS_URL`, passaram sem qualquer mitigação externa.

As **ressalvas** mantidas referem-se à latência `p95` sob carga sustentada em máquina WSL2 de 3,72 GiB (`BUG-LOG-002`, com `0,00%` de erros HTTP e `0` duplicações) e às integrações externas pendentes com outros grupos (`IMP-INFRA-001` e `IMP-EXT-001`, incluindo convergência de schema com o `BDSD`).

---

## 2. Evolução Histórica vs. Reteste Atual (07/12/2026)

| Indicador | Rodada Histórica (30/11) | Rodada 1 — Build Limpo (04/12, `a3c25a2`) | Rodada 1 — Diagnóstica (04/12) | **Rodada 2 — Reteste Limpo (07/12, `810f6af`)** |
| :--- | :---: | :---: | :---: | :---: |
| **Testes unitários (com `-c` / padrão)** | 184/184 | 194/213 (**19 falhas**) | 213/213 | **223/223 aprovados** (`16,41 s`) |
| **Testes unitários (sem `-c`)** | — | 194/213 (**19 falhas**) | — | **223/223 aprovados** (`6,95 s`) |
| **Build Docker limpo (`/health/ready` 4 réplicas)** | — | **HTTP 500** (`BUG-LOG-001`) | 200 READY (com pin) | **200 UP/READY** (`/health`, `/health/live`, `/health/ready`) |
| **Testes de integração (`testes_integracao/`)** | 17 pendentes | **20 bloqueados** | 20/20 (`141,63 s`) | **20/20 aprovados** (`152,66 s`) |
| **Testes complementares QA** | — | Bloqueados | 9/9 (`6,43 s`) | **9/9 aprovados** (`5,90 s`) |
| **Cenários de carga (`k6`)** | Não executados | Bloqueados | 0% erro, `p95` violado | **0% erro, 100% checks, 0 duplicadas**, `p95` violado (`BUG-LOG-002`) |
| **Integração com outros grupos / kit Infra** | Bloqueada | Bloqueada | Bloqueada | **Bloqueada (externo)** (`IMP-INFRA-001`, `IMP-EXT-001`) |

---

## 3. Situação consolidada dos defeitos

| ID | Severidade | Resumo | Status em 04/12 | Status em 07/12 (`810f6af`) |
| :--- | :---: | :--- | :---: | :---: |
| **BUG-AWS-LOG-001** | **Crítica** | HTTP 500 `ERRO_INTERNO` na AWS em 25 chamadas autenticadas (16 da rodada diária + 9 adicionais/fluxo) sobre `transportadoras.transportadora` e `logistica.solicitacao_frete` (schema `L25`/`BDSD`) | — | **Aberto (confirmado ao vivo em 09/12)** |
| **BUG-LOG-001** | **Crítica** | Build limpo com `HTTP 500` por dependências não fixadas (`fastapi 0.165.1` + `otel 1.46.0`) | Aberto | **Corrigido e validado** (`comum/versoes-fixas.txt` + `pyproject.toml`) |
| **BUG-LOG-002** | **Média** | Latência `p95` acima dos thresholds nos testes `k6` em WSL2 (`leitura 2,74–3,87 s`; `escrita escolher 1,09 s`, `pedido_ate_cotacoes 25,94 s`), com `0%` erro HTTP e `0` duplicações | Aberto | **Aberto** *(ressalva documentada pelo grupo em §11.3/§13)* |
| **BUG-LOG-003** | **Baixa** | Divergências documentais (contagem de testes, escopo `ESP-LOG-001` §5, limite de escrita) | Aberto | **Corrigido e validado** (`README`, `07-relatorio-tecnico.md`, `ESP-LOG-001` v1.12) |
| **BUG-HIST-001** | Alta (hist.) | Condição de corrida entre cancelamento e abertura de frete | Validado (diagnóstica) | **Corrigido e validado** (build limpo: `1/1`, `3,59 s`) |
| **BUG-HIST-002** | Alta (hist.) | Peso de `0,001 kg` arredondado para `0,00` | Validado (diagnóstica) | **Corrigido e validado** (build limpo: `2/2`, `3,55 s` + `TC-QA-04`) |

---

## 4. Principais riscos e impedimentos remanescentes

1. **Desempenho sob carga sustentada (`BUG-LOG-002`):** a limitação arquitetural do kit (`DB_POOL_MAX=5` por réplica) gera fila sob 200 VUs sem pausa ou 10 pedidos/s em ambiente local com 3,72 GiB RAM, embora sem falhas HTTP nem inconsistências de dados.
2. **Convergência de banco na nuvem (`IMP-EXT-001` / L25):** o grupo `BDSD` reescreveu as tabelas no `public` em UUID (`010_logistica_transportadoras.sql`), divergindo do DDL proposto por Logística; a demonstração completa segue validada no ambiente local próprio até a estabilização do schema do `BDSD`.
3. **Integração inter-grupos e kit compartilhado (`IMP-INFRA-001` / `IMP-EXT-001`):** validação ponta a ponta com `pedidos-service`, token real do `Identity-Service` e provisão dos 4 tópicos novos pela Infraestrutura permanecem pendentes de integração entre grupos.

---

## 5. Próximas atividades

1. Comunicar à equipe de Logística e Transporte (e ao grupo `BDSD`) a confirmação ao vivo de `BUG-AWS-LOG-001` na AWS com os novos `correlation_id` de 09/12 e o diagnóstico de schema (`logistica.notificacao`/`relogio` retornando `200` vs tabelas renomeadas retornando `500`).
2. Corrigir internamente no grupo de QA o falso positivo do Conflito #1 (`RF-10` / `pedido_cancelado`) em `docs/plano-qa-diario/analise-requisitos.md` e `analise-requisitos.csv`.
3. Reexecutar a validação manual na AWS (`VALIDACAO_MANUAL`) assim que o schema `L25`/`BDSD` for convergido e o fluxo upstream (`Compra e Demanda` → `Pedidos`) permitir pedidos ativos na AWS.
