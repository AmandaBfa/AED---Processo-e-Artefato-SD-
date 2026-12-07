"""Instalacao limpa do modelo da Negociacao no commit bbd89ef: BDSD (01_estrutura), 006_negociacao, negociacao_schema e init da demo."""
import re

import psycopg

from conftest import SERVICOS, ler, rodar_psql

SVC = SERVICOS / "negociacao-service"
BASE_BDSD = SERVICOS / "mercado-service" / "tests" / "bdsd" / "01_estrutura.sql"
SCRIPTS = [BASE_BDSD, SVC / "demo" / "006_negociacao.sql", SVC / "demo" / "negociacao_schema.sql"]
INIT = SVC / "demo" / "init.sql"


def criar_roles(uri_base):
    with psycopg.connect(uri_base, autocommit=True) as c:
        for r in ("portal_ddl", "svc_negociacao"):
            if not c.execute("select 1 from pg_roles where rolname=%s", (r,)).fetchone():
                c.execute(f"CREATE ROLE {r} LOGIN")


def instalar(psql_bin, uri):
    saidas = []
    for caminho in SCRIPTS:
        r = rodar_psql(psql_bin, uri, ler(caminho))
        saidas.append((caminho.name, r.returncode, r.stderr.decode(errors="replace")))
        assert r.returncode == 0, f"{caminho.name}: {r.stderr.decode(errors='replace')}"
    init = re.sub(r"CREATE ROLE [^;]+;\n", "", ler(INIT))
    r = rodar_psql(psql_bin, uri, init)
    assert r.returncode == 0, f"init.sql: {r.stderr.decode(errors='replace')}"
    return saidas


def semear(uri):
    """Linhas que as FKs do modelo novo exigem para os ids de tests/cenarios.py (produto, empresas e demandas)."""
    cat, prod = "d0000000-0000-4000-8000-000000000001", "35000000-0000-4000-8000-000000000001"
    empresas = ["a1000000-0000-4000-8000-00000000000%d" % i for i in (1, 2, 3)] + \
               ["b2000000-0000-4000-8000-00000000000%d" % i for i in (1, 2)]
    dem = [("36000000-0000-4000-8000-000000000001", "b2000000-0000-4000-8000-000000000001"),
           ("36000000-0000-4000-8000-000000000002", "b2000000-0000-4000-8000-000000000002")]
    with psycopg.connect(uri, autocommit=True) as c:
        c.execute("INSERT INTO public.categoria_produto (id, nome) VALUES (%s, 'qa') ON CONFLICT DO NOTHING", (cat,))
        c.execute("INSERT INTO public.produto (id, categoria_id, nome, unidade_medida) VALUES (%s, %s, 'qa', 'TON')",
                  (prod, cat))
        for i, e in enumerate(empresas):
            c.execute("INSERT INTO public.empresa (id, razao_social, cnpj, email, senha_hash) "
                      "VALUES (%s, 'qa', %s, %s, 'x')", (e, "9000000000%04d" % i, f"qa{i}@qa.local"))
        for d, comprador in dem:
            c.execute("INSERT INTO public.demanda (id, comprador_id, produto_id, quantidade_desejada) "
                      "VALUES (%s, %s, %s, 50)", (d, comprador, prod))
