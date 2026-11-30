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
    codigo = "\n".join(p.read_text(encoding="utf-8") for p in (CD / "services" / "demanda-service" / "demanda").glob("*.py"))
    import re
    for metodo, caminho in (("post", ""), ("get", ""), ("get", "/{demanda_id}"), ("delete", "/{demanda_id}")):
        assert re.search(rf'@router\.{metodo}\("{re.escape(caminho)}"', codigo), f"rota ausente: {metodo.upper()} {caminho or '/'}"


# ---- comportamento da API nova (commit 48a4e63) ------------------------------------------------

SEGREDO = "qa-segredo-de-teste-com-32-bytes-ok!"
CORPO = {"produtoId": "milho-1", "unidade": "TON", "quantidade": 10, "precoMaximo": 4.8,
         "destino": {"cidade": "Goiania", "uf": "GO"}}


def _cliente(armazenamento=None):
    import sys
    pasta = str(CD / "services" / "demanda-service")
    os.environ["JWT_SECRET_KEY"] = SEGREDO
    os.environ["JWT_ALGORITHM"] = "HS256"
    from fastapi import FastAPI
    from fastapi.testclient import TestClient
    sys.path.insert(0, pasta)
    try:
        from demanda import problemas
        from demanda.api import router
        from demanda.armazenamento import ArmazenamentoMemoria
    finally:
        sys.path.remove(pasta)  # o pacote "tests" desse servico colidiria com o "tests" da Negociacao
    app = FastAPI()
    app.state.armazenamento = armazenamento or ArmazenamentoMemoria()
    problemas.instalar(app)
    app.include_router(router)
    return TestClient(app, raise_server_exceptions=False)


def _token_hs256(empresa="emp-1", perfil="comprador"):
    import jwt
    return jwt.encode({"sub": "u-1", "empresa_id": empresa, "perfil": perfil}, SEGREDO, algorithm="HS256")


def _auth(tok):
    return {"Authorization": f"Bearer {tok}"}


def test_api_cria_e_consulta_demanda():
    c = _cliente()
    r = c.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256()))
    assert r.status_code == 201, r.text
    i = r.json()["demandaId"]
    g = c.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256()))
    assert g.status_code == 200 and g.json()["compradorId"] == "emp-1"


def test_api_sem_token_e_401_e_outra_empresa_nao_ve_a_demanda():
    c = _cliente()
    assert c.post("/api/v1/demandas", json=CORPO).status_code == 401
    i = c.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256("emp-1"))).json()["demandaId"]
    assert c.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256("emp-2"))).status_code in (403, 404)


def test_api_recusa_quantidade_com_tres_casas_e_uf_invalida():
    c = _cliente()
    h = _auth(_token_hs256())
    assert c.post("/api/v1/demandas", json={**CORPO, "quantidade": 10.123}, headers=h).status_code == 422
    assert c.post("/api/v1/demandas", json={**CORPO, "destino": {"cidade": "X", "uf": "ZZ"}}, headers=h).status_code == 422


def test_duas_replicas_enxergam_a_mesma_demanda():
    """No kit cada servico tem duas replicas atras do gateway. Com armazenamento em memoria, cada uma tem o seu estado."""
    replica1, replica2 = _cliente(), _cliente()
    i = replica1.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256())).json()["demandaId"]
    r = replica2.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256()))
    assert r.status_code == 200, f"a segunda replica respondeu {r.status_code}: o estado fica na memoria de cada processo"


def test_aceita_token_rs256_do_identity():
    """O Identity do portal emite RS256 (JWKS) com tenant_id, active_scope e view_mode; outros servicos validam assim."""
    import jwt
    from cryptography.hazmat.primitives.asymmetric import rsa
    chave = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    tok = jwt.encode({"iss": "identity-service", "aud": "b2b-platform", "sub": "u-1", "tenant_id": "emp-1",
                      "active_scope": "BUYER", "view_mode": "SINGLE"}, chave, algorithm="RS256", headers={"kid": "k1"})
    r = _cliente().post("/api/v1/demandas", json=CORPO, headers=_auth(tok))
    assert r.status_code != 401, "token RS256 no formato do Identity foi recusado (servico valida so HS256 com segredo compartilhado)"
