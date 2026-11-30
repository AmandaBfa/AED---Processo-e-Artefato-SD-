# tests-qa: como rodar

Pré-requisitos: Python 3.12 e uma venv em caminho **sem acento** (o initdb do pgserver quebra com acento).

```powershell
python -m venv C:\qa-venv
C:\qa-venv\Scripts\pip install -r ..\..\repo\services\negociacao-service\requirements.txt -r ..\..\repo\services\mercado-service\requirements.txt -r ..\..\repo\services\pedidos-service\requirements.txt -r ..\..\repo\services\negociacao-service\requirements-test.txt pgserver
$env:QA_PGDATA="C:\qa-pgdata"
C:\qa-venv\Scripts\python -m pytest -p no:cacheprovider -q -rf .
C:\qa-venv\Scripts\python gerar_matriz.py ..\..\repo ..
```

Variáveis: `QA_PGDATA`, `QA_REPO`, `QA_SQL_DIR`, `QA_REQ_BD` (veja `conftest.py`). Resultado desta rodada: 70 aprovados e 13 falhas (8 nos serviços Mercado, Negociação e Pedidos e 5 em Compra e Demanda), cada uma ligada a um achado dos relatórios. Para usar PostgreSQL nativo em vez do `pgserver`, defina `QA_PG_BIN` com a pasta `bin` (ex.: PostgreSQL 17.6) e `QA_PGDATA` com uma pasta nova sem acentos. O PostgreSQL embutido é 16.2; no Windows só o fuso `GMT` existe (os scripts 03 e 05 são adaptados em memória).
