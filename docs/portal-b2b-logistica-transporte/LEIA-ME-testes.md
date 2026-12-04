# Guia de Reprodução dos Testes — Logística e Transporte

Este documento descreve como reproduzir exatamente a rodada de QA realizada em **04/12/2026** sobre o commit `a3c25a226e187b439b25551de5d60ec52b19a48a` (`portal-b2b-logistica-transporte`), sem modificar arquivos dentro de `repositorios-analisados/`.

## 1. Ambiente utilizado

- **SO:** Windows 11 (`Microsoft Windows NT 10.0.26200.0`, PowerShell 5.1)
- **Git:** `2.51.0.windows.1` (`core.longpaths true` local no repositório de QA)
- **Python:** `3.13.4` (`pip 25.1.1`)
- **Pytest:** `9.2.0` (`pytest-asyncio 1.5.0`, `httpx 0.29.0`)
- **Docker:** `29.7.2` (Docker Desktop WSL2 — 8 CPUs, 3,722 GiB RAM) / **Docker Compose:** `v5.4.0`
- **k6:** imagem `grafana/k6:0.54.0`
- **Portas usadas pelo módulo:** `8088` (portal), `8091` (Redpanda Console), `8108`/`8118` (`logistica-1/2`), `8109`/`8119` (`transportadoras-1/2`), `15432` (PostgreSQL), `29092` (Redpanda). Não há conflito com eventual PostgreSQL local na porta `5432`.

## 2. Extração da cópia temporária isolada

Nunca execute testes diretamente dentro de `repositorios-analisados/`. No Windows PowerShell 5.1, gere um arquivo `.tar` intermediário (evitando pipe binário que corrompe o fluxo):

```powershell
$repo = "<caminho-do-repo-qa>"
$dest = "C:\Users\<usuario>\.gemini\antigravity\scratch\qa-logistica-a3c25a2"
$tar  = "C:\Users\<usuario>\.gemini\antigravity\scratch\sut-a3c25a2.tar"

New-Item -ItemType Directory -Force -Path $dest | Out-Null
git -C $repo archive --format=tar --output=$tar "origin/qa/sincronizacao-1fc34a0d09e709480f114740b551239b92327916:repositorios-analisados/portal-b2b-logistica-transporte"
tar -xf $tar -C $dest
Remove-Item -Force $tar
```

## 3. Reprodução do build limpo original (comprovação do `BUG-LOG-001`)

```powershell
Set-Location $dest
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e "comum[testes]"
.\.venv\Scripts\python.exe -m pytest -v
```

No build limpo de 04/12/2026 (`fastapi 0.165.1` + `opentelemetry-api 1.46.0`), 19/213 testes falham com `TypeError: get_logger()...`. O mesmo ocorre nos contêineres Docker:

```powershell
$env:COMPOSE_PROJECT_NAME = "qa-logistica-nicole"
docker compose up -d --build
Invoke-WebRequest http://localhost:8108/health/ready   # retorna HTTP 500
.\.venv\Scripts\python.exe -m pytest testes_integracao -v   # 20 skipped
docker compose down
```

## 4. Reprodução da rodada diagnóstica (com `opentelemetry-api<1.46` apenas na cópia temporária)

Para destravar o runtime HTTP e validar regras de negócio, regressões, integração, carga e testes complementares (mantendo o `BUG-LOG-001` aberto):

1. Na `.venv` temporária:
   ```powershell
   .\.venv\Scripts\python.exe -m pip install "opentelemetry-api<1.46"
   .\.venv\Scripts\python.exe -m pytest -v
   ```
2. Nos dois `Dockerfile` da **cópia temporária** (`services/logistica-service/Dockerfile` e `services/transportadoras-service/Dockerfile`), adicionar `"opentelemetry-api<1.46"` ao comando `RUN pip install /opt/comum`.
3. Subir o ambiente diagnóstico com nome de projeto exclusivo:
   ```powershell
   $env:COMPOSE_PROJECT_NAME = "qa-logistica-nicole-diag"
   docker compose up -d --build
   ```
4. Executar regressões e integração completa:
   ```powershell
   .\.venv\Scripts\python.exe -m pytest testes_integracao/test_corrida_cancelamento.py -v
   .\.venv\Scripts\python.exe -m pytest testes_integracao/test_peso_da_carga.py -v
   .\.venv\Scripts\python.exe -m pytest testes_integracao -v
   ```
5. Executar os cenários de carga (em rede isolada, com o relógio em `1x`):
   ```powershell
   docker run --rm --network qa-logistica-nicole-diag_default -v "${dest}\testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/leitura.js
   docker run --rm --network qa-logistica-nicole-diag_default -e TAXA=10 -v "${dest}\testes_carga:/scripts:ro" grafana/k6:0.54.0 run /scripts/escrita.js
   ```
6. Executar os testes complementares de QA:
   ```powershell
   .\.venv\Scripts\python.exe -m pytest -c "$dest\pytest.ini" "$repo\docs\portal-b2b-logistica-transporte\testes\test_complementares_qa.py" -v
   ```
7. Encerrar os contêineres preservando volumes (sem `-v`):
   ```powershell
   docker compose down
   ```

## 5. Índice de evidências

| Arquivo | Escopo |
| :--- | :--- |
| `evidencias/2026-12-04-pytest-logistica-nicole.log` | Suíte padrão no build limpo original (`194 passed, 19 failed`) |
| `evidencias/2026-12-04-docker-build-limpo-nicole.log` | `docker compose ps`, `pip list` e logs HTTP 500 do build limpo |
| `evidencias/2026-12-04-testes-integracao-build-limpo-nicole.log` | Integração bloqueada (`20 skipped`) no build limpo |
| `evidencias/2026-12-04-pytest-diagnostico-pin-otel-nicole.log` | Suíte padrão diagnóstica com `opentelemetry-api 1.45.3` (`213 passed`) |
| `evidencias/2026-12-04-regressao-cancelamento-nicole.log` | Regressão dedicada do defeito histórico 1 (`1 passed`) |
| `evidencias/2026-12-04-regressao-peso-nicole.log` | Regressão dedicada do defeito histórico 2 (`2 passed`) |
| `evidencias/2026-12-04-testes-integracao-nicole.log` | Suíte completa de integração (`20 passed in 141.63s`) |
| `evidencias/2026-12-04-testes-carga-nicole.log` | Execução `k6` (`leitura.js` e `escrita.js`) + `docker stats` |
| `evidencias/2026-12-04-testes-complementares-nicole.log` | 9 casos complementares de QA (`9 passed in 6.43s`) |
