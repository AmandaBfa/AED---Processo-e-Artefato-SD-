"""Equivalente local de NEG-CA-56: 50 lances simultaneos no adaptador Postgres real (uma replica, pool de 5)."""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal

import psycopg
import pytest

from conftest import SERVICOS, ler, rodar_psql

SVC = SERVICOS / "negociacao-service"
sys.path.insert(0, str(SVC))


def com_senha(uri, usuario):
    return re.sub(r"//[^@]*@", f"//{usuario}:x@", uri)


@pytest.fixture
def ambiente(novo_banco, psql_bin, uri_base):
    from app.adaptadores.postgres import Postgres
    from app.main import create_app
    from fastapi.testclient import TestClient
    from tests.cenarios import Ambiente
    from tests.dubles import Barramento, Chaves, Relogio
    from tests.cenarios import t

    with psycopg.connect(uri_base, autocommit=True) as c:
        for r in ("portal_ddl", "svc_negociacao"):
            if not c.execute("select 1 from pg_roles where rolname=%s", (r,)).fetchone():
                c.execute(f"CREATE ROLE {r} LOGIN")
    nome, uri = novo_banco
    init = re.sub(r"CREATE ROLE [^;]+;\n", "", ler(SVC / "demo" / "init.sql"))
    assert rodar_psql(psql_bin, uri, init).returncode == 0
    env = {**os.environ, "MIGRATION_DATABASE_URL": com_senha(uri, "portal_ddl")}
    r = subprocess.run([sys.executable, "-m", "alembic", "-c", "alembic.ini", "upgrade", "head"], cwd=SVC, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr

    amb = Ambiente.__new__(Ambiente)
    amb.relogio = Relogio(t("12:01:00"))
    amb.repo = Postgres(com_senha(uri, "svc_negociacao"))
    amb.bus = Barramento()
    amb.chaves = Chaves()
    amb.app = create_app(amb.bus, amb.relogio, amb.repo, amb.chaves)
    amb.cliente = TestClient(amb.app, raise_server_exceptions=False)
    amb.respostas_erro = []
    amb.uri = uri
    yield amb
    amb.repo.fechar()


def test_50_lances_simultaneos_sem_5xx_e_sem_buracos(ambiente):
    from fastapi.testclient import TestClient
    from tests.cenarios import COMP_X, COMP_Y, L1, dumps

    ambiente.inserir_l1("ABERTO")
    compradores = [COMP_X, COMP_Y]
    valores = [Decimal("2550.00") + i for i in range(50)]

    def lance(i):
        cli = TestClient(ambiente.app, raise_server_exceptions=False)
        tok = ambiente.token("BUYER", compradores[i % 2])
        r = cli.post(f"/api/v1/negociacoes/{L1}/lances", content=dumps({"valor": valores[i]}),
                     headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
        return valores[i], r.status_code, r.text

    with ThreadPoolExecutor(50) as ex:
        res = list(ex.map(lance, range(50)))
    status = [s for _, s, _ in res]
    assert not [s for s in status if s >= 500], [(v, s, b[:120]) for v, s, b in res if s >= 500]
    assert set(status) <= {201, 422}, set(status)
    aceitos = status.count(201)
    assert aceitos >= 1
    with psycopg.connect(ambiente.uri, autocommit=True) as c:
        linhas = c.execute("select sequencia, valor from negociacao.lance order by sequencia").fetchall()
        melhor = c.execute("select l.valor from negociacao.processo_negociacao p join negociacao.lance l "
                           "on l.id=p.melhor_lance_id").fetchone()[0]
    assert [s for s, _ in linhas] == list(range(1, aceitos + 1))
    vs = [v for _, v in linhas]
    assert all(a < b for a, b in zip(vs, vs[1:])), vs
    assert melhor == max(vs)
    publicados = [m for m in ambiente.bus.publicados if m[0] == "lance_realizado"]
    assert len(publicados) == aceitos


def _lance(amb, valor, empresa=None, chave=None, bruto=None):
    from tests.cenarios import COMP_X, L1
    return amb.post(f"/api/v1/negociacoes/{L1}/lances", {"valor": valor}, "BUYER", empresa or COMP_X,
                    chave_idempotencia=chave, bruto=bruto)


def test_lance_acima_do_limite_numeric_18_4_nao_gera_5xx(ambiente):
    """O banco guarda NUMERIC(18,4): valores >= 10^14 estouram. A API deve responder 4xx, nunca 5xx."""
    ambiente.inserir_l1("ABERTO")
    for v in (Decimal("100000000000000.00"), Decimal("99999999999999999999.99"), Decimal("1E+30")):
        r = _lance(ambiente, v)
        assert r.status_code < 500, (v, r.status_code, r.text[:200])


def test_idempotencia_no_postgres_replay_e_conflito(ambiente):
    from tests.cenarios import L1
    ambiente.inserir_l1("ABERTO")
    a = _lance(ambiente, Decimal("2550.00"), chave="k-qa-1")
    b = _lance(ambiente, Decimal("2550.00"), chave="k-qa-1")
    assert a.status_code == 201 and b.status_code == 201 and a.text == b.text
    c = _lance(ambiente, Decimal("2600.00"), chave="k-qa-1")
    assert c.status_code == 409
    with psycopg.connect(ambiente.uri, autocommit=True) as conn:
        assert conn.execute("select count(*) from negociacao.lance").fetchone()[0] == 1


def test_encerramento_por_prazo_no_postgres_faz_rateio_exato(ambiente):
    from app.main import executar_prazos
    from tests.cenarios import COMP_X, L1
    ambiente.abrir_l1_aberto()
    assert _lance(ambiente, Decimal("2600.01"), COMP_X).status_code == 201
    ambiente.em("15:00:00")
    assert executar_prazos(ambiente.app) == 1
    fechadas = [m for m in ambiente.bus.publicados if m[0] == "negociacao_fechada"]
    assert len(fechadas) == 1
    p = fechadas[0][2]["payload"]
    assert p["status"] == "ENCERRADO"
    assert sum(Decimal(str(a["valorTotal"])) for a in p["alocacoes"]) == Decimal("2600.01")
    assert executar_prazos(ambiente.app) == 0, "segunda execucao nao pode reencerrar"


def test_eventos_emitidos_validam_nos_schemas_dos_consumidores(ambiente):
    """Eventos reais emitidos pela Negociacao (nao exemplos) contra os schemas de Pedidos e Mercado."""
    import json
    from jsonschema import Draft202012Validator, FormatChecker
    from app.main import executar_prazos
    from tests.cenarios import COMP_X
    from conftest import REPO

    ambiente.abrir_l1_aberto()
    assert _lance(ambiente, Decimal("2600.01"), COMP_X).status_code == 201
    ambiente.em("15:00:00")
    executar_prazos(ambiente.app)
    consumidores = {"negociacao_fechada": ("pedidos", "mercado"), "pedido_temporario_solicitado": ("pedidos",)}
    vistos = 0
    for topico, chave, msg in ambiente.bus.publicados:
        for dest in consumidores.get(topico, ()):
            schema = json.loads((REPO / "docs" / dest / "contratos" / f"{topico}.schema.json").read_text(encoding="utf-8"))
            erros = [e.message[:120] for e in Draft202012Validator(schema, format_checker=FormatChecker())
                     .iter_errors(__import__("app.jsonio", fromlist=["x"]).loads(__import__("app.jsonio", fromlist=["x"]).dumps(msg)))]
            assert not erros, f"{topico} -> {dest}: {erros}"
            vistos += 1
    assert vistos >= 3
