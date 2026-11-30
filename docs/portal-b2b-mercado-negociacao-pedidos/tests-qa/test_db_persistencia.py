"""DR-BD-002 CA-045: dados confirmados sobrevivem a parada normal e reinicio do servidor (cluster proprio)."""
import os
import subprocess
import tempfile
from pathlib import Path

import psycopg
import pytest

from conftest import SQL_DIR, ler, rodar_psql

import socket


def porta_livre():
    with socket.socket() as sk:
        sk.bind(("127.0.0.1", 0))
        return sk.getsockname()[1]


PORTA = porta_livre()


def test_commit_persiste_apos_reiniciar_o_servidor(psql_bin):
    bin_ = psql_bin.parent
    pasta = Path(tempfile.mkdtemp(prefix="qa_ca045_"))
    dados = pasta / "d"
    env = {**os.environ, "PGCLIENTENCODING": "UTF8"}
    run = lambda *a: subprocess.run([str(bin_ / a[0]), *a[1:]], capture_output=True, text=True, env=env, encoding="utf-8", errors="replace")
    r = run("initdb.exe", "-D", str(dados), "-U", "postgres", "--auth=trust", "-E", "UTF8")
    assert r.returncode == 0, r.stdout + r.stderr
    # stdout/stderr em DEVNULL: o postmaster herda os pipes e o capture_output nunca veria EOF no Windows
    start = lambda: subprocess.run([str(bin_ / "pg_ctl.exe"), "-D", str(dados), "-o", f"-p {PORTA}", "-l", str(pasta / "log.txt"),
                                    "-w", "start"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    stop = lambda: run("pg_ctl.exe", "-D", str(dados), "-m", "fast", "-w", "stop")
    try:
        assert start().returncode == 0
        base = f"postgresql://postgres@127.0.0.1:{PORTA}/postgres"
        assert rodar_psql(psql_bin, base, ler(SQL_DIR / "00_criar_banco.sql")).returncode == 0
        uri = f"postgresql://postgres@127.0.0.1:{PORTA}/portal_b2b"
        for f in ("01_estrutura.sql", "02_carga_perfis.sql"):
            assert rodar_psql(psql_bin, uri, ler(SQL_DIR / f)).returncode == 0
        with psycopg.connect(uri) as c:
            c.execute("insert into perfil(nome) values ('PERSISTE')")
        assert stop().returncode == 0
        assert start().returncode == 0
        with psycopg.connect(uri) as c:
            assert c.execute("select count(*) from perfil where nome='PERSISTE'").fetchone()[0] == 1
    finally:
        stop()
