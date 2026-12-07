# Como repetir os testes da dupla 02

Rodada de 07/12/2026: Mercado, Negociação/Leilão e Pedidos no commit `bbd89efcd5182e665d7ba35be18ab2fff5b1b6cb`; Compra e Demanda no commit `f1586a2204202ee37528547f7c6b2a950ae3a384`. Os logs desta rodada estão em `evidencias/2026-12-07-*`.

## Pré-requisitos

- Python 3.12 e uma venv em caminho sem acento, com as dependências dos três serviços (`requirements.txt` e `requirements-test.txt` de cada um), `jsonschema` e `pytest`.
- PostgreSQL 17 (binários nativos). A rodada usou a 17.6.
- Para Compra e Demanda, uma venv própria com `services/demanda-service/requirements-test.txt`.
- Docker com Compose para o fluxo real (rodada com Docker 29.1.3 e Compose 2.40.3 em WSL2).
- Código dos serviços extraído em pasta nova com `git archive <commit> | tar -x`, sem editar nada.

## Passos

1. Suíte unitária de cada serviço, dentro da pasta do serviço:

```powershell
python -m pytest -p no:cacheprovider -q -rs
```

2. Suíte de Compra e Demanda com Postgres (aplicar antes o `01_estrutura.sql` do BDSD e as migrações 003, 004 e 005 do serviço):

```powershell
$env:DATABASE_URL_TESTE="postgresql://postgres@127.0.0.1:55432/cd_teste"
python -m pytest -p no:cacheprovider -q -rs
```

3. Fluxo real em Docker, um serviço por vez, nunca dois ao mesmo tempo:

```powershell
docker compose -f compose.demo.yml up -d db
docker compose -f compose.demo.yml up -d --build gateway console
docker compose -f compose.demo.yml run --build --rm teste
docker compose -f compose.demo.yml down -v
```

No Pedidos, rodar `run --build --rm semear` antes do `teste`. No Mercado, rodar da raiz do repositório com `-f services/mercado-service/compose.demo.yml`.

4. Testes independentes da dupla, a partir de `tests-qa/`:

```powershell
$env:QA_REPO="<pasta do commit bbd89ef>"
$env:QA_CD_REPO="<pasta do commit f1586a2>"
$env:QA_PG_BIN="<pasta bin do PostgreSQL 17>"
$env:QA_PGDATA="<pasta nova e vazia>"
$env:QA_CD_DSN="postgresql://postgres@127.0.0.1:55432/cd_teste"
python -m pytest -p no:cacheprovider -q -rf .
```

`QA_PGDATA` precisa ser uma pasta nova a cada execução. Sem `QA_CD_DSN`, o teste de duas réplicas de Compra e Demanda é pulado. A pasta `tests-qa/legado/` guarda os testes de migração Alembic da Negociação, que perderam o sentido com a mudança para as tabelas `public`; o `conftest.py` a ignora.

5. Matrizes de rastreabilidade:

```powershell
python gerar_matriz.py <pasta do commit bbd89ef> <pasta de saída>
python gerar_matriz_cd.py <pasta f1586a2>/docs/especificacoes/ESP-01-demanda-service.md <junit de Compra e Demanda>.xml saida.csv <junit dos testes independentes>.xml
```

O `gerar_matriz.py` deixa NEG-CA-55 a NEG-CA-61 como não comprovados porque dependem da pilha real; a matriz publicada traz o resultado de cada um com o motivo.

## O que não foi repetido

NEG-CA-57 (fechamento do leilão com duas réplicas) e NEG-CA-58 (carga com k6): os roteiros usados em 03/12/2026 gravam no schema `negociacao.*` com identificadores textuais e não foram adaptados ao modelo `public.*` do commit `bbd89ef`. Os valores de 03/12/2026 (commit `9e8c7c9`) ficam como medição anterior.

## Pontos de atenção

- O Docker rodou numa cópia de distro Ubuntu em WSL2, e não no Docker Desktop. Uma tentativa falhou com `No such container` por metadados corrompidos de containers antigos; a solução foi limpar os containers dessa distro e o cache de build antes de repetir.
- Resultados desta rodada: `relatorio-final.md`.

## Rodadas anteriores

### tests-qa (30/11 a 03/12/2026)

Pré-requisitos: Python 3.12 e uma venv em caminho **sem acento** (o initdb do pgserver quebra com acento).

```powershell
python -m venv C:\qa-venv
C:\qa-venv\Scripts\pip install -r ..\..\repo\services\negociacao-service\requirements.txt -r ..\..\repo\services\mercado-service\requirements.txt -r ..\..\repo\services\pedidos-service\requirements.txt -r ..\..\repo\services\negociacao-service\requirements-test.txt pgserver
$env:QA_PGDATA="C:\qa-pgdata"
C:\qa-venv\Scripts\python -m pytest -p no:cacheprovider -q -rf .
C:\qa-venv\Scripts\python gerar_matriz.py ..\..\repo ..
```

Variáveis: `QA_PGDATA`, `QA_REPO`, `QA_SQL_DIR`, `QA_REQ_BD` (veja `conftest.py`). Resultado do reteste de 30/11/2026 (Pedidos no commit `e20c75b`): 88 testes, 79 aprovados e 9 falhas (5 em Mercado, Negociação e Pedidos e 4 em Compra e Demanda), cada uma ligada a um achado dos relatórios; a saída está em `evidencias/resultados-reteste-e20c75b.txt`. Na rodada anterior eram 76 aprovados e 12 falhas. Para usar PostgreSQL nativo em vez do `pgserver`, defina `QA_PG_BIN` com a pasta `bin` (ex.: PostgreSQL 17.6) e `QA_PGDATA` com uma pasta nova sem acentos. O PostgreSQL embutido é 16.2; no Windows só o fuso `GMT` existe (os scripts 03 e 05 são adaptados em memória).
