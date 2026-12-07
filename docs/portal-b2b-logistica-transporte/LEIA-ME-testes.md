# Guia de Reprodução dos Testes — Logística e Transporte

Este documento descreve como reproduzir as duas rodadas de QA realizadas sobre `portal-b2b-logistica-transporte`, sem modificar arquivos dentro de `repositorios-analisados/`:
- **Rodada 1 (04/12/2026):** commit `a3c25a2` (revelou `BUG-LOG-001`, `BUG-LOG-002`, `BUG-LOG-003` + rodada diagnóstica com `opentelemetry-api<1.46`).
- **Rodada 2 — Reteste limpo (07/12/2026):** commit `810f6af` (validou correções de `BUG-LOG-001`, `BUG-LOG-003`, novas rotas `/health/live` e `/api/v1/auth/me`, 223 unitários, 20 integração, 9 complementares e 2 cenários de carga em build limpo sem cache).

## 1. Ambiente utilizado

- **SO:** Windows 11 (`Microsoft Windows NT 10.0.26200.0`, PowerShell 5.1)
- **Git / GitHub CLI:** Git `2.51.0.windows.1` (`core.longpaths true` local no repositório de QA) / `gh 2.106.1`
- **Python:** `3.13.4` (`pip 25.1.1`) / contêineres em `Python 3.12.7-slim`
- **Pytest:** `9.2.0` (`pytest-asyncio 1.5.0`, `httpx 0.28.1` com `-c comum/versoes-fixas.txt`)
- **Docker:** `29.7.2` (Docker Desktop WSL2 — 8 CPUs, 3,722 GiB RAM) / **Docker Compose:** `v5.4.0`
- **k6:** imagem `grafana/k6:0.54.0`
- **Portas usadas pelo módulo:** `8088` (portal), `8091` (Redpanda Console), `8108`/`8118` (`logistica-1/2`), `8109`/`8119` (`transportadoras-1/2`), `15432` (PostgreSQL), `29092` (Redpanda). Sem conflito com PostgreSQL local na porta `5432`.

## 2. Reprodução do Reteste Limpo (07/12/2026 — commit `810f6af`)

### 2.1 Extração isolada (PowerShell 5.1)

```powershell
$repo = "<caminho-do-repo-qa>"
$dest = "C:\Users\<usuario>\.gemini\antigravity\scratch\qa-logistica-810f6af"
$tar  = "C:\Users\<usuario>\.gemini\antigravity\scratch\sut-810f6af.tar"

New-Item -ItemType Directory -Force -Path $dest | Out-Null
git -C $repo archive --format=tar --output=$tar "origin/qa/sincronizacao-4d36d97045a88c0798332180cb50d7388e72d1ea:repositorios-analisados/portal-b2b-logistica-transporte"
tar -xf $tar -C $dest
Remove-Item -Force $tar
```

### 2.2 Suíte unitária (com e sem `-c comum/versoes-fixas.txt`)

```powershell
Set-Location $dest

# Modo oficial recomendado (com versoes-fixas.txt -> fastapi 0.165.0 + opentelemetry-api 1.45.2)
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -c comum/versoes-fixas.txt -e "comum[testes]"
.\.venv\Scripts\python.exe -m pytest -v

# Verificação sem -c (valida limites superiores no pyproject.toml -> fastapi 0.165.2 + opentelemetry-api 1.45.3)
python -m venv .venv-sem-c
.\.venv-sem-c\Scripts\python.exe -m pip install -e "comum[testes]"
.\.venv-sem-c\Scripts\python.exe -m pytest -v
```

### 2.3 Build Docker limpo (`--no-cache`), regressões, integração, complementares e carga

```powershell
$env:COMPOSE_PROJECT_NAME = "qa-logistica-nicole-r2"
docker compose build --no-cache logistica-1 transportadoras-1 postgres portal
docker compose up -d

# Verificar /health, /health/live e /health/ready nas 4 réplicas (8108, 8118, 8109, 8119)
Invoke-WebRequest http://localhost:8108/health/live -UseBasicParsing
Invoke-WebRequest http://localhost:8108/health/ready -UseBasicParsing

# Regressões dedicadas + integração completa (20 testes) + complementares QA (9 testes)
.\.venv\Scripts\python.exe -m pytest testes_integracao/test_corrida_cancelamento.py -v
.\.venv\Scripts\python.exe -m pytest testes_integracao/test_peso_da_carga.py -v
.\.venv\Scripts\python.exe -m pytest testes_integracao -v
.\.venv\Scripts\python.exe -m pytest -c "$dest\pytest.ini" "$repo\docs\portal-b2b-logistica-transporte\testes\test_complementares_qa.py" -v

# Carga k6 na rede isolada (relógio em 1x)
docker run --rm --network qa-logistica-nicole-r2_default -v "${dest}\testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/leitura.js
docker run --rm --network qa-logistica-nicole-r2_default -e TAXA=10 -v "${dest}\testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/escrita.js

# Encerrar preservando volumes (sem -v)
docker compose down
```

*(Observação: durante o build `--no-cache` completo, `docker.redpanda.com` pode responder `429 Too Many Requests` na imagem `topicos`; como `topicos` já existe localmente e não mudou em `810f6af`, o build `--no-cache` foi focado em `logistica-1`, `transportadoras-1`, `postgres` e `portal`).*

## 3. Índice de evidências

### Rodada 2 — Reteste Limpo (07/12/2026 — commit `810f6af`)

| Arquivo | Escopo |
| :--- | :--- |
| `evidencias/2026-12-07-pytest-logistica-nicole.log` | Suíte padrão com `-c comum/versoes-fixas.txt` (`223 passed in 16.41s`) |
| `evidencias/2026-12-07-pytest-sem-constraints-nicole.log` | Suíte padrão sem `-c` (`223 passed in 6.95s`) |
| `evidencias/2026-12-07-docker-build-limpo-nicole.log` | Build `--no-cache`: `docker compose ps`, `pip list` (`fastapi 0.165.0`, `otel 1.45.2`), `/health`, `/health/live`, `/health/ready` (`200`) e `/api/v1/auth/me` (`200`) |
| `evidencias/2026-12-07-regressao-cancelamento-nicole.log` | Regressão dedicada cancelamento × abertura (`1 passed in 3.59s`) |
| `evidencias/2026-12-07-regressao-peso-nicole.log` | Regressão dedicada peso `0,001 kg` (`2 passed in 3.55s`) |
| `evidencias/2026-12-07-testes-integracao-nicole.log` | Suíte completa de integração em build limpo (`20 passed in 152.66s`) |
| `evidencias/2026-12-07-testes-complementares-nicole.log` | 9 casos complementares de QA em build limpo (`9 passed in 5.90s`) |
| `evidencias/2026-12-07-testes-carga-nicole.log` | Execução `k6` (`leitura.js` e `escrita.js` `TAXA=10`) + `docker stats` |

### Rodada 1 — Histórico (04/12/2026 — commit `a3c25a2`)

| Arquivo | Escopo |
| :--- | :--- |
| `evidencias/2026-12-04-pytest-logistica-nicole.log` | Suíte padrão no build limpo original (`194 passed, 19 failed` — `BUG-LOG-001`) |
| `evidencias/2026-12-04-docker-build-limpo-nicole.log` | `docker compose ps`, `pip list` (`fastapi 0.165.1`, `otel 1.46.0`) e HTTP 500 |
| `evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log` | Integração bloqueada (`20 skipped`) no build limpo |
| `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log` | Suíte padrão diagnóstica com `otel 1.45.3` (`213 passed`) |
| `evidencias/2026-12-04-regressao-cancelamento-nicole.log` | Regressão diagnóstica cancelamento (`1 passed`) |
| `evidencias/2026-12-04-regressao-peso-nicole.log` | Regressão diagnóstica peso `0,001 kg` (`2 passed`) |
| `evidencias/2026-12-04-testes-integracao-nicole.log` | Integração diagnóstica (`20 passed in 141.63s`) |
| `evidencias/2026-12-04-testes-carga-nicole.log` | Carga `k6` diagnóstica (`leitura.js` e `escrita.js`) + `docker stats` |
| `evidencias/2026-12-04-testes-complementares-nicole.log` | 9 casos complementares diagnósticos (`9 passed in 6.43s`) |
