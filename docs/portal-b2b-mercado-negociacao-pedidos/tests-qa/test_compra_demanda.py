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
    pasta = CD / "services" / "demanda-service"
    reqs = "\n".join((pasta / n).read_text(encoding="utf-8").lower()
                     for n in ("requirements.txt", "requirements-test.txt") if (pasta / n).exists())
    for pacote in ("pytest", "httpx", "jsonschema"):
        assert pacote in reqs, f"requirements*.txt sem {pacote}, mas a suite precisa dele"


def test_api_de_demandas_implementada():
    codigo = "\n".join(p.read_text(encoding="utf-8") for p in (CD / "services" / "demanda-service" / "demanda").glob("*.py"))
    import re
    for metodo, caminho in (("post", ""), ("get", ""), ("get", "/{demanda_id}"), ("delete", "/{demanda_id}")):
        assert re.search(rf'@router\.{metodo}\("{re.escape(caminho)}"', codigo), f"rota ausente: {metodo.upper()} {caminho or '/'}"


# ---- comportamento da API (commit f1586a2): token no formato do Identity, em memoria e em Postgres -------------

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer

SEGREDO = "qa-segredo-de-teste-com-32-bytes-ok!"
PRODUTO = "22222222-2222-4222-8222-222222222222"
EMP1 = "11111111-1111-4111-8111-111111111111"
EMP2 = "11111111-1111-4111-8111-222222222222"
CORPO = {"produtoId": PRODUTO, "unidade": "TON", "quantidade": 10, "precoMaximo": 4.8,
         "destino": {"cidade": "Goiania", "uf": "GO"}, "tipo": "UNICA"}


def _cliente(armazenamento=None):
    import sys
    pasta = str(CD / "services" / "demanda-service")
    os.environ["JWT_SECRET_KEY"] = SEGREDO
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


def _claims(empresa, escopo="BUYER"):
    return {"sub": "u-1", "tenant_id": empresa, "active_scope": escopo, "view_mode": "SINGLE",
            "exp": int(time.time()) + 300}


def _token_hs256(empresa=EMP1, escopo="BUYER"):
    import jwt
    return jwt.encode(_claims(empresa, escopo), SEGREDO, algorithm="HS256")


def _auth(tok):
    return {"Authorization": f"Bearer {tok}"}


def _cliente_com_produto():
    c = _cliente()
    c.app.state.armazenamento.produtos_referencia  # o produto so e aceito se a copia local nao o marcar excluido
    return c


def test_api_cria_e_consulta_demanda():
    c = _cliente_com_produto()
    r = c.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256()))
    assert r.status_code == 201, r.text
    i = r.json()["demandaId"]
    g = c.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256()))
    assert g.status_code == 200 and g.json()["compradorId"] == EMP1


def test_api_sem_token_e_401_e_outra_empresa_nao_ve_a_demanda():
    c = _cliente_com_produto()
    assert c.post("/api/v1/demandas", json=CORPO).status_code == 401
    i = c.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256(EMP1))).json()["demandaId"]
    assert c.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256(EMP2))).status_code in (403, 404)


def test_api_recusa_quantidade_com_tres_casas_e_uf_invalida():
    c = _cliente_com_produto()
    h = _auth(_token_hs256())
    assert c.post("/api/v1/demandas", json={**CORPO, "quantidade": 10.123}, headers=h).status_code == 422
    assert c.post("/api/v1/demandas", json={**CORPO, "destino": {"cidade": "X", "uf": "ZZ"}}, headers=h).status_code == 422


def test_token_sem_escopo_buyer_e_recusado():
    c = _cliente_com_produto()
    r = c.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256(escopo="SUPPLIER")))
    assert r.status_code == 403, r.text


@pytest.mark.skipif(not os.environ.get("QA_CD_DSN"), reason="QA_CD_DSN nao definida (Postgres com 01_estrutura e migracoes 003 a 005)")
def test_duas_replicas_enxergam_a_mesma_demanda():
    """Cada servico tem duas replicas atras do gateway; o estado precisa estar no banco, nao na memoria do processo."""
    import sys
    import psycopg
    pasta = str(CD / "services" / "demanda-service")
    dsn = os.environ["QA_CD_DSN"]
    with psycopg.connect(dsn, autocommit=True) as con:
        con.execute("INSERT INTO public.categoria_produto (id, nome) VALUES ('33333333-3333-4333-8333-333333333333','qa') ON CONFLICT DO NOTHING")
        con.execute("INSERT INTO public.produto (id, categoria_id, nome) VALUES (%s,'33333333-3333-4333-8333-333333333333','qa') ON CONFLICT DO NOTHING", (PRODUTO,))
        con.execute("INSERT INTO public.empresa (id, razao_social, cnpj, email, senha_hash) VALUES (%s,'qa','00000000000272','qa-cd@qa.local','x') ON CONFLICT DO NOTHING", (EMP1,))
    sys.path.insert(0, pasta)
    try:
        from demanda.armazenamento_pg import ArmazenamentoPostgres
    finally:
        sys.path.remove(pasta)
    r1, r2 = ArmazenamentoPostgres(dsn), ArmazenamentoPostgres(dsn)
    try:
        replica1, replica2 = _cliente(r1), _cliente(r2)
        i = replica1.post("/api/v1/demandas", json=CORPO, headers=_auth(_token_hs256())).json()["demandaId"]
        r = replica2.get(f"/api/v1/demandas/{i}", headers=_auth(_token_hs256()))
        assert r.status_code == 200, f"a segunda replica respondeu {r.status_code}"
    finally:
        r1.fechar()
        r2.fechar()


def test_aceita_token_rs256_do_identity_via_jwks():
    """O Identity emite RS256 com chave publica no JWKS; o servico precisa aceitar e recusar assinatura de outra chave."""
    import base64
    import jwt
    from cryptography.hazmat.primitives.asymmetric import rsa

    def b64(n):
        return base64.urlsafe_b64encode(n.to_bytes((n.bit_length() + 7) // 8, "big")).rstrip(b"=").decode()

    chave = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    outra = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    nums = chave.public_key().public_numbers()
    jwks = json.dumps({"keys": [{"kty": "RSA", "kid": "k1", "use": "sig", "alg": "RS256", "n": b64(nums.n), "e": b64(nums.e)}]}).encode()

    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(jwks)

        def log_message(self, *a):
            pass

    srv = HTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    os.environ["JWT_JWKS_URL"] = f"http://127.0.0.1:{srv.server_port}/jwks.json"
    try:
        c = _cliente_com_produto()
        bom = jwt.encode(_claims(EMP1), chave, algorithm="RS256", headers={"kid": "k1"})
        ruim = jwt.encode(_claims(EMP1), outra, algorithm="RS256", headers={"kid": "k1"})
        assert c.post("/api/v1/demandas", json=CORPO, headers=_auth(bom)).status_code == 201
        assert c.post("/api/v1/demandas", json=CORPO, headers=_auth(ruim)).status_code == 401
    finally:
        os.environ.pop("JWT_JWKS_URL", None)
        srv.shutdown()


def test_erro_vem_em_rfc7807():
    """RNF-01 da ESP-01: todo erro sai como application/problem+json com type, title, status, detail e instance."""
    c = _cliente_com_produto()
    r = c.post("/api/v1/demandas", json={**CORPO, "quantidade": 10.123}, headers=_auth(_token_hs256()))
    assert r.status_code == 422
    assert r.headers["content-type"].startswith("application/problem+json"), r.headers["content-type"]
    assert {"type", "title", "status", "detail", "instance"} <= set(r.json()), r.json()
    sem = c.get("/api/v1/demandas")
    assert sem.status_code == 401 and sem.headers["content-type"].startswith("application/problem+json")


def test_timeouts_da_prontidao():
    """RNF-05 da ESP-01: banco limitado a 3 s e cada broker a 2 s (revisao do codigo, sem rede)."""
    import re
    base = CD / "services" / "demanda-service" / "demanda"
    pg = (base / "armazenamento_pg.py").read_text(encoding="utf-8")
    kf = (base / "kafka_config.py").read_text(encoding="utf-8")
    assert float(re.search(r"TIMEOUT_PING_S\s*=\s*([\d.]+)", pg).group(1)) <= 3.0
    assert float(re.search(r"def broker_alcancavel\([^)]*timeout:\s*float\s*=\s*([\d.]+)", kf).group(1)) <= 2.0
