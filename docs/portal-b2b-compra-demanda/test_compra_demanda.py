"""Compra e Demanda (LuccaStuart/portal-b2b-compra-demanda) contra o consumidor Mercado e o DR-BD-002.
QA_CD_REPO aponta para o clone (padrao D:/qa-deps/compra-demanda)."""
import json
import os
from pathlib import Path

import pytest
from jsonschema import Draft202012Validator, FormatChecker

from conftest import REPO

CD = Path(os.environ.get("QA_CD_REPO", "D:/qa-deps/compra-demanda"))
pytestmark = pytest.mark.skipif(not CD.exists(), reason="clone de Compra e Demanda ausente")
EVENTOS = ("demanda_criada", "demanda_cancelada", "demanda_recorrente_gerada")


def j(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


@pytest.mark.parametrize("evento", EVENTOS)
def test_exemplo_da_demanda_valida_no_schema_do_mercado(evento):
    exemplos = sorted((CD / "comum" / "contratos").glob(f"{evento}*.exemplo.json"))
    assert exemplos, f"Compra e Demanda nao traz exemplo de {evento}"
    v = Draft202012Validator(j(REPO / "docs" / "mercado" / "contratos" / f"{evento}.schema.json"), format_checker=FormatChecker())
    erros = [e.message[:130] for ex in exemplos for e in v.iter_errors(j(ex))]
    assert not erros, erros[:3]


@pytest.mark.parametrize("evento", EVENTOS)
def test_exemplo_do_mercado_valida_no_schema_da_demanda(evento):
    v = Draft202012Validator(j(CD / "comum" / "contratos" / f"{evento}.schema.json"), format_checker=FormatChecker())
    erros = [e.message[:130] for ex in sorted((REPO / "docs" / "mercado" / "contratos").glob(f"{evento}*.exemplo.json"))
             for e in v.iter_errors(j(ex))]
    assert not erros, erros[:3]


def test_ready_reflete_dependencias():
    """Pronta so de verdade quando banco e broker respondem (padrao exigido dos demais servicos)."""
    src = (CD / "services" / "demanda-service" / "demanda" / "main.py").read_text(encoding="utf-8")
    codigo = "\n".join(l for l in src.splitlines() if not l.strip().startswith("#"))
    assert "503" in codigo, "/health/ready nunca devolve 503 (so comentario): nao reflete Postgres nem Kafka"


def test_requirements_cobre_os_testes():
    reqs = (CD / "services" / "demanda-service" / "requirements.txt").read_text(encoding="utf-8").lower()
    for pacote in ("pytest", "httpx", "jsonschema"):
        assert pacote in reqs, f"requirements.txt sem {pacote}, mas a suite precisa dele"


def test_api_de_demandas_implementada():
    src = (CD / "services" / "demanda-service" / "demanda" / "main.py").read_text(encoding="utf-8")
    assert "@app.post" in src and "/api/v1/demandas" in src, "README promete POST/GET/DELETE /api/v1/demandas; main.py so tem GET provisorio"
