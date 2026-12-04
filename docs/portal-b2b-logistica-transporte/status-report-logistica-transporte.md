# Status Report de QA — Logística e Transporte

**Projeto:** Portal B2B Distribuído (Sistemas Distribuídos — 2026)  
**Entrega avaliada:** `portal-b2b-logistica-transporte` (`logistica-service` + `transportadoras-service`)  
**Data:** 04/12/2026 · **Responsável QA:** Nicole Gomes C Yssob  
**Versão avaliada:** commit de origem `a3c25a2` (sincronizado na branch QA `qa/sincronizacao-1fc34a0d09e709480f114740b551239b92327916`, commit `3f6ec15`)

---

## 1. Situação atual da entrega

**Parecer da rodada atual (`a3c25a2`):** **Reprovado no build limpo** devido a um **defeito crítico de empacotamento (`BUG-LOG-001`)** que impede 100% dos endpoints HTTP de responderem (HTTP 500) em qualquer build novo.

**Ressalva técnica essencial:** o código de domínio, a arquitetura distribuída e **ambas as correções da rodada anterior (30/11/2026)** apresentam **alta maturidade técnica**. Em uma rodada diagnóstica autorizada (restringindo apenas `opentelemetry-api<1.46` na cópia temporária, sem alterar código de negócio nem testes), **242 de 242 testes automatizados passaram** (213 unitários + 20 integração + 9 complementares). Assim que o grupo fixar as versões das dependências em `comum/pyproject.toml`, a entrega ficará pronta para reteste rápido.

---

## 2. Histórico vs. Execução Atual

| Indicador | Rodada Histórica (30/11/2026) | Rodada Atual — Build Limpo (`a3c25a2`) | Rodada Atual — Diagnóstica (`otel 1.45.3`) |
| :--- | :---: | :---: | :---: |
| **Testes unitários planejados** | 184 | 213 | 213 |
| **Testes unitários aprovados** | 184 | 194 | **213** |
| **Testes unitários reprovados** | 0 | **19** (`BUG-LOG-001`) | 0 |
| **Testes de integração planejados** | 17 (pendentes) | 20 | 20 |
| **Testes de integração aprovados** | — | 0 | **20** (141,63 s) |
| **Testes de integração bloqueados** | 17 | **20** (`BUG-LOG-001`) | 0 |
| **Testes complementares QA** | — | 0 (bloqueados) | **9/9 aprovados** (6,43 s) |
| **Cenários de carga (`k6`)** | Não executados pelo QA | 0 (bloqueados) | 2 executados: 0% erro HTTP, **thresholds `p95` violados** (`BUG-LOG-002`) |
| **Integração com kit compartilhado (`afa8bf3`)** | Bloqueada | Bloqueada (`IMP-INFRA-001`) | Bloqueada (`IMP-INFRA-001`) |

---

## 3. Situação dos defeitos

### Novos defeitos abertos nesta rodada

| ID | Severidade | Resumo | Status |
| :--- | :---: | :--- | :---: |
| **BUG-LOG-001** | **Crítica** | Dependências não fixadas (`fastapi>=0.115`) instalam `fastapi 0.165.1` + `opentelemetry-api 1.46.0`, derrubando 100% das rotas HTTP com `HTTP 500` e falhando 19/213 testes em builds limpos (local e deploy AWS) | Aberto |
| **BUG-LOG-002** | **Média** | Latência `p95` acima dos thresholds nos testes `k6` em WSL2 (leitura `2,08–2,48 s` vs `500 ms`; escrita `escolher 909 ms`, `pedido_ate_cotacoes 33,08 s` vs `20 s`), com 0% de erros e 0 duplicações | Aberto |
| **BUG-LOG-003** | **Baixa** | Divergências pontuais de contagem de testes, escopo documental e threshold entre `README.md`, `07-relatorio-tecnico.md`, `ESP-LOG-001` e `escrita.js` | Aberto |

### Validação das correções anteriores (30/11/2026)

| ID Histórico | Defeito anterior | Situação em `a3c25a2` |
| :--- | :--- | :--- |
| **BUG-HIST-001** | Condição de corrida entre cancelamento e abertura de frete | **Corrigido e validado na rodada diagnóstica** (`pg_advisory_xact_lock`; 40/40 pares simultâneos consistentes em `test_corrida_cancelamento.py`) |
| **BUG-HIST-002** | Peso de `0,001 kg` arredondado para `0,00` | **Corrigido e validado na rodada diagnóstica** (`NUMERIC(13,3)` nos dois serviços + validação de 3 casas; `0,001 kg` e `12345,678 kg` exatos, `0,0001`/`0`/`-10,5` → DLT) |

---

## 4. Principais riscos e impedimentos

1. **Risco imediato em CI/CD (AWS):** qualquer novo push que acione `deploy-logistica.yml` ou `deploy-transportadoras.yml` reproduzirá o `BUG-LOG-001` em nuvem se as dependências não forem fixadas.
2. **Saturação de latência sob o limite de pool do kit (`DB_POOL_MAX=5`):** sob carga sustentada de 200 VUs sem pausa ou 10 pedidos/s, as filas sobre 10 conexões totais elevam o `p95` em ambientes com 3,7 GiB RAM.
3. **Impedimento de Infraestrutura (`IMP-INFRA-001`, externo):** o Redpanda do kit compartilhado `afa8bf3` não sobe no Windows (`--set` não reconhecida), impedindo validação acoplada ao `compose.qa-local.yml`.
4. **Pendências inter-grupos (`IMP-EXT-001`, externo):** validação com token RS256 real do `Identity-Service`, fluxo real com `pedidos-service`, aplicação do DDL pelo grupo BDSD e criação dos 4 tópicos novos pela Infraestrutura.

---

## 5. Próximas atividades

1. **Grupo de Logística e Transporte:** corrigir imediatamente o `BUG-LOG-001` fixando versões compatíveis em `comum/pyproject.toml` (e/ou *lockfile* nos Dockerfiles), revisar a eficiência das consultas sob carga (`BUG-LOG-002`) e alinhar as divergências documentais (`BUG-LOG-003`).
2. **Grupo de QA:** sincronizar a cópia após o commit de correção do `BUG-LOG-001` e executar reteste limpo para reclassificar a entrega; manter o reteste acoplado ao kit compartilhado assim que a Infraestrutura corrigir o Redpanda (`IMP-INFRA-001`).
