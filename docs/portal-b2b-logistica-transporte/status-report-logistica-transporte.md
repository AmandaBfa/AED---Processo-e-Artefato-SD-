# Status Report de QA — Logística e Transporte

**Projeto:** Portal B2B Distribuído (Sistemas Distribuídos — 2026)  
**Entrega avaliada:** `portal-b2b-logistica-transporte` (`logistica-service` + `transportadoras-service`)  
**Última atualização:** 13/12/2026 (validação ao vivo no domínio oficial AWS + dados reais + `249` unitários em `1bcbf7d`) · **Responsável QA:** Nicole Gomes C Yssob  
**Versão avaliada atual:** commit de origem `1bcbf7d` (cópia local atualizada na `main` de QA em 13/12/2026)

---

## 1. Situação atual da entrega

**Parecer atualizado (`1bcbf7d` — 13/12/2026):**
- **Ambiente AWS de integração — domínio oficial `https://portal-b2b.printf-pedro.com.br` (validação ao vivo 13/12/2026):** **APROVADO** (**48/48 verificações aprovadas**, `0` falhas, TLS válido, fluxo real ponta a ponta validado com transportadora homologada, frota `2/2`, solicitação `SELECIONADA`, entrega `EM_TRANSITO` e `4.469` eventos de rastreio). *(Nota: o `RECUSADO` de 11/12 por `403` no relatório automático foi causado pela migração de domínio/restrição no ALB antigo para todos os grupos — dependência externa de Infraestrutura / `coletar_aws.py`, não defeito de Logística; o relatório de 12/12 não foi gerado.)*
- **Suíte unitária local (`1bcbf7d`, 13/12/2026):** **249/249 aprovados** (`19,06 s`, com `-c comum/versoes-fixas.txt`), mantendo-se apenas a ressalva local histórica `BUG-LOG-002` (latência `p95` sob carga `k6` em WSL2 de 3,72 GiB).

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
| **BUG-AWS-LOG-001** | **Crítica** | HTTP 500 `ERRO_INTERNO` na AWS em 25 chamadas autenticadas (16 da rodada diária + 9 adicionais/fluxo) sobre modelo `010` do `BDSD` (`L25`) | Aberto (09/12) | **Corrigido e validado** (`1a56b9b` — 68/68 na AWS em 10/12, Issue #8 fechada) |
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

1. Avisar o grupo de QA para atualizar a URL padrão de `qa-diario/coletar_aws.py` do endereço antigo do ALB para o domínio oficial `https://portal-b2b.printf-pedro.com.br` (eliminando os falsos `403` registrados em 11/12).
2. Corrigir internamente no grupo de QA o falso positivo do Conflito #1 (`RF-10` / `pedido_cancelado`) em `docs/plano-qa-diario/analise-requisitos.md` e `analise-requisitos.csv`.
3. Acompanhar eventuais novos commits de Logística até a apresentação final (18/12) e reexecutar testes de regressão se houver mudanças no código.
