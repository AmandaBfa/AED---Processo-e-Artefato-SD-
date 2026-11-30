"""Infra dos testes de QA: PostgreSQL descartavel (pgserver), caminhos e helpers.

Variaveis de ambiente (todas opcionais):
  QA_PGDATA   pasta ASCII para o cluster descartavel (padrao: tempdir novo)
  QA_REPO     clone do repositorio (padrao: ../../repo)
  QA_SQL_DIR  pasta com o zip extraido portal_b2b (padrao: ../../sql/portal_b2b)
  QA_REQ_BD   Requisitos_Banco_Portal_B2B_Para_IA.md (DR-BD-002)
"""
import os
import re
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import psycopg
import pytest

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
REPO = Path(os.environ.get("QA_REPO", RAIZ / "repo"))
SQL_DIR = Path(os.environ.get("QA_SQL_DIR", RAIZ / "sql" / "portal_b2b"))
REQ_BD = Path(os.environ.get(
    "QA_REQ_BD", Path.home() / "Downloads" / "OneDrive_1_30-11-2026" / "Requisitos_Banco_Portal_B2B_Para_IA.md"))
SERVICOS = REPO / "services"


class _Nativo:
    """PostgreSQL nativo (QA_PG_BIN = pasta bin, ex.: PG 17.6 em D:), cluster novo e descartavel."""

    def __init__(self, bin_, pgdata):
        import socket
        self.bin, self.pgdata = Path(bin_), Path(pgdata)
        with socket.socket() as sk:
            sk.bind(("127.0.0.1", 0))
            self.porta = sk.getsockname()[1]
        env = {**os.environ, "PGCLIENTENCODING": "UTF8"}
        if not (self.pgdata / "PG_VERSION").exists():
            r = subprocess.run([str(self.bin / "initdb.exe"), "-D", str(self.pgdata), "-U", "postgres", "--auth=trust",
                                "-E", "UTF8", "--locale=C"], capture_output=True, text=True, env=env, errors="replace")
            assert r.returncode == 0, r.stdout + r.stderr
        subprocess.run([str(self.bin / "pg_ctl.exe"), "-D", str(self.pgdata), "-o", f"-p {self.porta}", "-l",
                        str(self.pgdata) + ".log", "-w", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)

    def get_uri(self):
        return f"postgresql://postgres@127.0.0.1:{self.porta}/postgres"

    def parar(self):
        subprocess.run([str(self.bin / "pg_ctl.exe"), "-D", str(self.pgdata), "-m", "fast", "-w", "stop"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


@pytest.fixture(scope="session")
def servidor():
    if os.environ.get("QA_PG_BIN"):
        srv = _Nativo(os.environ["QA_PG_BIN"], os.environ.get("QA_PGDATA") or tempfile.mkdtemp(prefix="qa_pg_"))
        yield srv
        srv.parar()
        return
    pgserver = pytest.importorskip("pgserver")
    pgdata = os.environ.get("QA_PGDATA") or tempfile.mkdtemp(prefix="qa_pg_")
    srv = pgserver.get_server(pgdata, cleanup_mode="stop")
    yield srv


@pytest.fixture(scope="session")
def psql_bin(servidor):
    if os.environ.get("QA_PG_BIN"):
        return Path(os.environ["QA_PG_BIN"]) / "psql.exe"
    import pgserver
    return Path(pgserver.__file__).parent / "pginstall" / "bin" / "psql.exe"


@pytest.fixture(scope="session")
def uri_base(servidor):
    return servidor.get_uri()


def uri_db(uri_base, nome):
    return re.sub(r"/[^/]*$", "/" + nome, uri_base)


@pytest.fixture
def novo_banco(uri_base):
    """Cria um banco vazio e devolve (nome, uri). Remove ao final."""
    nome = "qa_" + uuid.uuid4().hex[:10]
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute(f'CREATE DATABASE "{nome}"')
    yield nome, uri_db(uri_base, nome)
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute(f'DROP DATABASE IF EXISTS "{nome}" WITH (FORCE)')


def rodar_psql(psql_bin, uri, sql_texto, variaveis=None, on_error_stop=True):
    cmd = [str(psql_bin), "-X", "-q", "-d", uri]
    if on_error_stop:
        cmd += ["-v", "ON_ERROR_STOP=1"]
    for k, v in (variaveis or {}).items():
        cmd += ["-v", f"{k}={v}"]
    env = {**os.environ, "PGCLIENTENCODING": "UTF8"}
    return subprocess.run(cmd, input=sql_texto.encode("utf-8"), capture_output=True, env=env)


def ler(p):
    return Path(p).read_text(encoding="utf-8")
