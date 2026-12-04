"""Testes complementares de QA — Logística e Transporte (Portal B2B Distribuído).

Cobre cenários de borda, segurança, validação de entrada, idempotência e isolamento
previstos em ESP-LOG-001 e ESP-TRP-001 que não estão diretamente cobertos na suíte
original de integração.

Execução (a partir da cópia temporária isolada do SUT, com o ambiente no ar):
    .venv/Scripts/python -m pytest "<caminho>/test_complementares_qa.py" -v
"""

from decimal import Decimal
import base64
import json
import uuid

import httpx
import pytest

from apoio import PORTAL, consultar, esperar, limpar_pedidos_de_teste, mensagens_do_topico, publicar_pedido


@pytest.fixture(scope="module")
def cliente():
    with httpx.Client(base_url=PORTAL, timeout=15) as c:
        yield c


@pytest.fixture(scope="module")
def tokens(cliente):
    cache = {}

    def _entrar(usuario_id: str) -> dict:
        if usuario_id not in cache:
            r = cliente.post("/api/v1/usuarios/demonstracao/login", json={"usuarioId": usuario_id})
            r.raise_for_status()
            cache[usuario_id] = {"Authorization": f"Bearer {r.json()['accessToken']}"}
        return cache[usuario_id]

    return _entrar


@pytest.fixture(autouse=True)
def _limpeza():
    limpar_pedidos_de_teste()
    yield
    limpar_pedidos_de_teste()


def _esperar_solicitacao_cotada(pedido_id: str) -> str:
    return esperar(
        lambda: consultar(
            "SELECT id FROM logistica.solicitacao_frete WHERE pedido_id = %s AND status = 'COTADA'",
            (pedido_id,),
        ),
        segundos=30,
        mensagem=f"solicitação do pedido {pedido_id} não ficou COTADA",
    )[0]["id"]


# --------------------------------------------------------------------------- TC-QA-01: Paginação e limites

def test_qa01_paginacao_limites_e_invalidos(cliente, tokens):
    comprador = tokens("usr-comprador-1")
    for rota in ("/api/v1/logistica/solicitacoes", "/api/v1/logistica/entregas", "/api/v1/transportadoras"):
        assert cliente.get(rota, headers=comprador, params={"page": 1, "size": 100}).status_code == 200
        for params in ({"size": 101}, {"size": 0}, {"page": 0}, {"size": -1}):
            r = cliente.get(rota, headers=comprador, params=params)
            assert r.status_code == 422, (rota, params, r.status_code)
            assert r.headers["content-type"].startswith("application/problem+json")
            assert r.json()["codigo"] == "DADOS_INVALIDOS"


# --------------------------------------------------------------------------- TC-QA-02: Autenticação, perfis e correlação

def test_qa02_seguranca_jwt_perfis_e_correlation_id(cliente, tokens):
    # Sem token -> 401 NAO_AUTENTICADO + RFC 7807 + X-Correlation-Id preservado
    cid = f"qa-corr-{uuid.uuid4().hex[:8]}"
    r = cliente.get("/api/v1/logistica/solicitacoes", headers={"X-Correlation-Id": cid})
    assert r.status_code == 401
    assert r.headers.get("X-Correlation-Id") == cid
    assert r.headers["content-type"].startswith("application/problem+json")
    corpo = r.json()
    assert corpo["codigo"] == "NAO_AUTENTICADO"
    assert corpo["correlationId"] == cid

    # Token alg=none -> 401 TOKEN_INVALIDO
    cab = base64.urlsafe_b64encode(json.dumps({"alg": "none", "typ": "JWT"}).encode()).rstrip(b"=").decode()
    pay = base64.urlsafe_b64encode(json.dumps({"sub": "atacante", "exp": 9999999999}).encode()).rstrip(b"=").decode()
    r_none = cliente.get("/api/v1/logistica/solicitacoes", headers={"Authorization": f"Bearer {cab}.{pay}."})
    assert r_none.status_code == 401 and r_none.json()["codigo"] == "TOKEN_INVALIDO"

    # Perfis não permitidos -> 403 PERFIL_NAO_PERMITIDO
    comprador = tokens("usr-comprador-1")
    fornecedor = tokens("usr-fornecedor-1")
    r_clock = cliente.post("/api/v1/logistica/admin/relogio", json={"fator": 2}, headers=comprador)
    assert r_clock.status_code == 403 and r_clock.json()["codigo"] == "PERFIL_NAO_PERMITIDO"

    r_minha = cliente.get("/api/v1/transportadoras/minha", headers=comprador)
    assert r_minha.status_code == 403 and r_minha.json()["codigo"] == "PERFIL_NAO_PERMITIDO"

    r_forn = cliente.post(
        "/api/v1/logistica/solicitacoes/00000000-0000-0000-0000-000000000000/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers={**fornecedor, "Idempotency-Key": str(uuid.uuid4())},
    )
    assert r_forn.status_code == 403 and r_forn.json()["codigo"] == "PERFIL_NAO_PERMITIDO"


# --------------------------------------------------------------------------- TC-QA-03: Idempotency-Key e replay

def test_qa03_idempotency_key_obrigatoria_replay_e_isolamento(cliente, tokens):
    comprador = tokens("usr-comprador-1")
    ped1 = publicar_pedido()["aggregateId"]
    ped2 = publicar_pedido()["aggregateId"]
    sol1 = _esperar_solicitacao_cotada(ped1)
    sol2 = _esperar_solicitacao_cotada(ped2)

    # Sem Idempotency-Key -> 400
    r_sem = cliente.post(
        f"/api/v1/logistica/solicitacoes/{sol1}/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers=comprador,
    )
    assert r_sem.status_code == 400 and r_sem.json()["codigo"] == "IDEMPOTENCY_KEY_AUSENTE"

    # Corpo ambíguo (cotacaoId e modo ao mesmo tempo) ou vazio -> 422
    for corpo in ({}, {"cotacaoId": "c1", "modo": "AUTOMATICO"}):
        r_inv = cliente.post(
            f"/api/v1/logistica/solicitacoes/{sol1}/selecionar-frete",
            json=corpo,
            headers={**comprador, "Idempotency-Key": str(uuid.uuid4())},
        )
        assert r_inv.status_code == 422 and r_inv.json()["codigo"] == "DADOS_INVALIDOS"

    # Primeira escolha com chave fixa
    chave = f"qa-idem-{uuid.uuid4().hex}"
    r1 = cliente.post(
        f"/api/v1/logistica/solicitacoes/{sol1}/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers={**comprador, "Idempotency-Key": chave},
    )
    assert r1.status_code == 200, r1.text

    # Replay na mesma solicitação devolve exatamente a mesma resposta (200) sem criar nova entrega
    r1_replay = cliente.post(
        f"/api/v1/logistica/solicitacoes/{sol1}/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers={**comprador, "Idempotency-Key": chave},
    )
    assert r1_replay.status_code == 200
    assert r1_replay.json()["entregaId"] == r1.json()["entregaId"]
    assert consultar("SELECT count(*) AS n FROM logistica.entrega WHERE pedido_id = %s", (ped1,))[0]["n"] == 1

    # Mesma Idempotency-Key em OUTRA solicitação deve gerar entrega distinta (isolamento por solicitação)
    r2 = cliente.post(
        f"/api/v1/logistica/solicitacoes/{sol2}/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers={**comprador, "Idempotency-Key": chave},
    )
    assert r2.status_code == 200, r2.text
    assert r2.json()["entregaId"] != r1.json()["entregaId"]


# --------------------------------------------------------------------------- TC-QA-04: Limites e negativos de pesoKg

def test_qa04_peso_limites_zero_negativo_e_tres_casas(cliente, tokens):
    comprador = tokens("usr-comprador-1")

    # Pesos inválidos (0 e negativo) devem ir direto para a DLT sem abrir solicitação
    for peso_invalido in (0, -10.5):
        env = publicar_pedido(pesoKg=peso_invalido)
        pid = env["aggregateId"]
        na_dlt = esperar(
            lambda: [m for m in mensagens_do_topico("logistica.dlt", pid)
                     if m["payload"]["originalEvent"]["eventId"] == env["eventId"]],
            segundos=20,
            mensagem=f"peso inválido {peso_invalido} não foi para a DLT",
        )
        assert na_dlt[0]["payload"]["failedAtAttempt"] == 1
        assert consultar("SELECT 1 FROM logistica.solicitacao_frete WHERE pedido_id = %s", (pid,)) == []

    # Peso válido com 3 casas (12345.678 kg) preservado no banco e na API
    pid_ok = publicar_pedido(pesoKg=12345.678)["aggregateId"]
    sol = esperar(
        lambda: consultar("SELECT id, peso_kg FROM logistica.solicitacao_frete WHERE pedido_id = %s", (pid_ok,)),
        segundos=20,
        mensagem="solicitação com 12345.678 kg não foi aberta",
    )[0]
    assert sol["peso_kg"] == Decimal("12345.678")
    detalhe = cliente.get(f"/api/v1/logistica/solicitacoes/{sol['id']}", headers=comprador)
    assert detalhe.status_code == 200
    assert detalhe.json()["peso_kg"] == 12345.678


# --------------------------------------------------------------------------- TC-QA-05: Validações de ocorrências

def test_qa05_ocorrencias_espacos_tamanho_e_perfil(cliente, tokens):
    comprador = tokens("usr-comprador-1")
    admin = tokens("usr-admin")
    ped = publicar_pedido()["aggregateId"]
    sol = _esperar_solicitacao_cotada(ped)
    escolha = cliente.post(
        f"/api/v1/logistica/solicitacoes/{sol}/selecionar-frete",
        json={"modo": "AUTOMATICO"},
        headers={**comprador, "Idempotency-Key": str(uuid.uuid4())},
    )
    entrega_id = escolha.json()["entregaId"]
    rota = f"/api/v1/logistica/entregas/{entrega_id}/ocorrencias"

    # Só espaços -> 422
    r_esp = cliente.post(rota, json={"descricao": "     "}, headers=comprador)
    assert r_esp.status_code == 422 and r_esp.json()["codigo"] == "DADOS_INVALIDOS"

    # > 500 caracteres -> 422
    r_longa = cliente.post(rota, json={"descricao": "x" * 501}, headers=comprador)
    assert r_longa.status_code == 422 and r_longa.json()["codigo"] == "DADOS_INVALIDOS"

    # Admin não pode reportar ocorrência -> 403
    r_adm = cliente.post(rota, json={"descricao": "Teste admin"}, headers=admin)
    assert r_adm.status_code == 403 and r_adm.json()["codigo"] == "PERFIL_NAO_PERMITIDO"


# --------------------------------------------------------------------------- TC-QA-06: Frota — limites e isolamento

def test_qa06_frota_dados_invalidos_e_isolamento_transportadora(cliente, tokens):
    rodovia = tokens("usr-transp-rodovia")

    # Isolamento: Rodovia Sul não pode acessar frota da Expressa
    r_iso = cliente.get("/api/v1/transportadoras/transp-expressa/veiculos", headers=rodovia)
    assert r_iso.status_code == 403 and r_iso.json()["codigo"] == "OUTRA_TRANSPORTADORA"

    # Veículos com dados inválidos -> 422
    base_veic = {
        "placa": "QAT9A99",
        "tipo": "CARRETA_GRANELEIRA",
        "capacidadeKg": 25000,
        "tiposCarga": ["GRANEL"],
        "categoriaCnhExigida": "E",
    }
    for mudanca in (
        {"capacidadeKg": 0},
        {"capacidadeKg": -500},
        {"capacidadeKg": 80001},
        {"placa": "ABC-1234"},
        {"tiposCarga": []},
    ):
        r = cliente.post("/api/v1/transportadoras/transp-rodovia/veiculos", json={**base_veic, **mudanca}, headers=rodovia)
        assert r.status_code == 422 and r.json()["codigo"] == "DADOS_INVALIDOS", mudanca

    # Motorista com CNH inválida -> 422
    r_mot = cliente.post(
        "/api/v1/transportadoras/transp-rodovia/motoristas",
        json={"nome": "Teste QA", "cnhNumero": "12345", "cnhCategoria": "E", "cnhValidade": "2030-01-01"},
        headers=rodovia,
    )
    assert r_mot.status_code == 422 and r_mot.json()["codigo"] == "DADOS_INVALIDOS"


# --------------------------------------------------------------------------- TC-QA-07: Cotação digitada inválida

def test_qa07_cotacao_digitada_valores_invalidos(cliente, tokens):
    rodovia = tokens("usr-transp-rodovia")
    for valor_invalido in (0, -50, 100.005):
        r = cliente.post(
            "/api/v1/transportadoras/solicitacoes/00000000-0000-0000-0000-000000000000/cotacoes",
            json={"valor": valor_invalido, "dataEntregaPrevista": "2030-01-10", "validaAte": "2030-01-05"},
            headers=rodovia,
        )
        assert r.status_code == 422 and r.json()["codigo"] == "DADOS_INVALIDOS", valor_invalido


# --------------------------------------------------------------------------- TC-QA-08: Relógio limites inválidos

def test_qa08_relogio_fatores_invalidos(cliente, tokens):
    admin = tokens("usr-admin")
    for corpo in ({"fator": 0}, {"fator": -1}, {"fator": 0.001}, {"fator": 100001}):
        r = cliente.post("/api/v1/logistica/admin/relogio", json=corpo, headers=admin)
        assert r.status_code == 422 and r.json()["codigo"] == "DADOS_INVALIDOS", corpo


# --------------------------------------------------------------------------- TC-QA-09: Documentos e 404

def test_qa09_documento_invalido_e_entrega_inexistente(cliente, tokens):
    comprador = tokens("usr-comprador-1")
    fake_id = "00000000-0000-0000-0000-000000000000"
    r_doc = cliente.get(f"/api/v1/logistica/entregas/{fake_id}/documentos/invalido", headers=comprador)
    assert r_doc.status_code == 422 and r_doc.json()["codigo"] == "DADOS_INVALIDOS"

    r_ras = cliente.get(f"/api/v1/logistica/entregas/{fake_id}/rastreio", headers=comprador)
    assert r_ras.status_code == 404 and r_ras.json()["codigo"] == "ENTREGA_NAO_ENCONTRADA"
