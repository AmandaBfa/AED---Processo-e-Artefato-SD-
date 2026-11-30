"""Conformidade do SQL do zip (Portal_B2B_PostgreSQL_17_6.zip) com o DR-BD-002 v1.0.

O contrato e lido do proprio markdown (dicionario, FKs, indices, CHECKs), sem valores
fixos escritos aqui, para nao enfraquecer a validacao.
"""
import hashlib
import re

import psycopg
import pytest

from conftest import REQ_BD, SQL_DIR, ler, rodar_psql, uri_db

MD = ler(REQ_BD)


def parse_dicionario():
    tabelas = {}
    for m in re.finditer(r"### 4\.\d+ (\w+)\n(.*?)(?=\n### 4\.|\n## 5 )", MD, re.S):
        nome, corpo = m.group(1), m.group(2)
        cols = []
        for l in corpo.splitlines():
            r = re.match(r"\| `(\w+)` \| `([^`]+)` \| (Sim|Não) \| (?:`([^`]*)`|(Nenhum)) \|", l)
            if r:
                cols.append(dict(nome=r.group(1), tipo=r.group(2), nulo=r.group(3) == "Sim", padrao=r.group(4)))
        tabelas[nome] = cols
    return tabelas


DIC = parse_dicionario()
FKS = re.findall(r"\| `(fk_\w+)` \| `(\w+)\.(\w+)` \| `(\w+)\.id` \|", MD)
IDX = re.findall(r"\| `(idx_\w+)` \| `(\w+)` \| `(\w+)` \|", MD)
CHECKS = re.findall(r"\| (ck_\w+) \| (\w+) \| ([^|]+?) \|", MD)


def tipo_pg(tipo):
    t = tipo.upper()
    if t == "UUID": return ("uuid", None, None, None)
    if t == "BOOLEAN": return ("boolean", None, None, None)
    if t == "TIMESTAMPTZ": return ("timestamp with time zone", None, None, None)
    if t == "DATE": return ("date", None, None, None)
    if t in ("INT", "INTEGER"): return ("integer", None, None, None)
    m = re.match(r"VARCHAR\((\d+)\)", t)
    if m: return ("character varying", int(m.group(1)), None, None)
    m = re.match(r"(?:DECIMAL|NUMERIC)\((\d+),(\d+)\)", t)
    if m: return ("numeric", None, int(m.group(1)), int(m.group(2)))
    raise AssertionError("tipo desconhecido no md: " + tipo)


@pytest.fixture(scope="module")
def instalado(uri_base, psql_bin):
    """Instala 00 (fora de transacao) + 01 + 02 em base nova, como manda o README do zip."""
    import conftest
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute("DROP DATABASE IF EXISTS portal_b2b WITH (FORCE)")
    r0 = rodar_psql(psql_bin, uri_base, ler(SQL_DIR / "00_criar_banco.sql"))
    assert r0.returncode == 0, r0.stderr.decode()
    uri = uri_db(uri_base, "portal_b2b")
    for f in ("01_estrutura.sql", "02_carga_perfis.sql"):
        r = rodar_psql(psql_bin, uri, ler(SQL_DIR / f))
        assert r.returncode == 0, f + ": " + r.stderr.decode()
    with psycopg.connect(uri, autocommit=True) as c:
        yield c
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute("DROP DATABASE IF EXISTS portal_b2b WITH (FORCE)")


def test_md_e_o_mesmo_do_zip():
    assert hashlib.sha256((SQL_DIR / "Requisitos_Originais.md").read_bytes()).hexdigest() == \
        hashlib.sha256(REQ_BD.read_bytes()).hexdigest()


def test_dicionario_tem_13_tabelas_107_colunas():
    assert len(DIC) == 13
    assert sum(len(v) for v in DIC.values()) == 107


def test_contagens_catalogo(instalado):
    q = lambda s: instalado.execute(s).fetchone()[0]
    assert q("select count(*) from pg_tables where schemaname='public'") == 13
    assert q("select count(*) from information_schema.columns where table_schema='public'") == 107
    assert q("select count(*) from pg_constraint where contype='f' and connamespace='public'::regnamespace") == 25
    assert q("select count(*) from pg_constraint where contype='c' and connamespace='public'::regnamespace") == 4
    assert q("select count(*) from pg_constraint where contype='u' and connamespace='public'::regnamespace") == 5
    assert q("select count(*) from pg_constraint where contype='p' and connamespace='public'::regnamespace") == 13
    assert q("select count(*) from pg_indexes where schemaname='public' and indexname like 'idx\\_%'") == 19


@pytest.mark.parametrize("tabela", sorted(DIC))
def test_contrato_da_tabela(instalado, tabela):
    reais = {r[0]: r for r in instalado.execute(
        """select column_name, data_type, character_maximum_length, numeric_precision, numeric_scale,
                  is_nullable, column_default
           from information_schema.columns where table_schema='public' and table_name=%s""", (tabela,))}
    esperadas = {c["nome"] for c in DIC[tabela]}
    assert set(reais) == esperadas, f"colunas divergentes em {tabela}: {set(reais) ^ esperadas}"
    erros = []
    for c in DIC[tabela]:
        nome, dt_, ml, prec, esc, nul, padrao = reais[c["nome"]]
        t = tipo_pg(c["tipo"])
        if t[0] != dt_: erros.append(f"{c['nome']} tipo {dt_} != {t[0]}")
        if t[1] and t[1] != ml: erros.append(f"{c['nome']} tamanho {ml} != {t[1]}")
        if t[2] and (t[2], t[3]) != (prec, esc): erros.append(f"{c['nome']} precisao {prec},{esc} != {t[2]},{t[3]}")
        if c["nulo"] != (nul == "YES"): erros.append(f"{c['nome']} nulidade")
        if c["padrao"] is None:
            if padrao is not None: erros.append(f"{c['nome']} tem DEFAULT {padrao} mas o md diz Nenhum")
        else:
            esp = c["padrao"].lower().replace("true", "true").replace("false", "false")
            if padrao is None or esp.strip("'") not in padrao.lower():
                erros.append(f"{c['nome']} default {padrao} != {c['padrao']}")
    assert not erros, "; ".join(erros)


def test_fks_nomeadas_sem_cascata(instalado):
    reais = {r[0]: r for r in instalado.execute(
        """select c.conname, c.confupdtype, c.confdeltype, c.condeferrable,
                  a.attname, c.conrelid::regclass::text, c.confrelid::regclass::text
           from pg_constraint c join pg_attribute a on a.attrelid=c.conrelid and a.attnum=c.conkey[1]
           where c.contype='f' and c.connamespace='public'::regnamespace""")}
    assert len(FKS) == 25
    for nome, tab, col, destino in FKS:
        assert nome in reais, f"FK ausente: {nome}"
        _, up, de, dif, a, orig, dst = reais[nome]
        assert (orig.split(".")[-1], a, dst.split(".")[-1]) == (tab, col, destino), nome
        assert (up, de, dif) == ("a", "a", False), f"{nome}: ON UPDATE/DELETE deve ser NO ACTION e nao diferida"


def test_indices_e_checks(instalado):
    for nome, tab, col in IDX:
        r = instalado.execute("select indexdef from pg_indexes where schemaname='public' and indexname=%s", (nome,)).fetchone()
        assert r, f"indice ausente {nome}"
        assert f"ON public.{tab} USING btree ({col})" in r[0], r[0]
    assert len(CHECKS) == 4
    for nome, tab, expr in CHECKS:
        r = instalado.execute("select pg_get_constraintdef(oid) from pg_constraint where conname=%s", (nome,)).fetchone()
        assert r, f"CHECK ausente {nome}"
        assert re.sub(r"[()\s]", "", expr) == re.sub(r"[()\s]|::numeric|::integer", "", r[0].replace("CHECK", "")), (expr, r[0])


def test_unicidades_e_ausencia_de_extras(instalado):
    uq = {r[0] for r in instalado.execute(
        "select conrelid::regclass::text||'.'||(select string_agg(attname,',' order by attnum) from pg_attribute a "
        "where a.attrelid=conrelid and a.attnum=any(conkey)) from pg_constraint where contype='u' and connamespace='public'::regnamespace")}
    assert uq == {"perfil.nome", "empresa.cnpj", "empresa.email", "empresa_perfil.empresa_id,perfil_id",
                  "transportadora.empresa_id"}
    assert instalado.execute("select count(*) from pg_constraint where conname='uq_empresa_perfil'").fetchone()[0] == 1
    assert instalado.execute("select count(*) from pg_trigger where not tgisinternal").fetchone()[0] == 0, "§7: sem triggers"
    # indices totais = 19 explicitos + 13 PK + 5 UNIQUE
    assert instalado.execute("select count(*) from pg_indexes where schemaname='public'").fetchone()[0] == 37


def test_carga_so_tres_perfis(instalado):
    nomes = [r[0] for r in instalado.execute("select nome from perfil order by nome")]
    assert nomes == ["COMPRADOR", "FORNECEDOR", "TRANSPORTADORA"]


def test_scripts_sem_comandos_proibidos_e_transacao():
    for f in ("00_criar_banco.sql", "01_estrutura.sql", "02_carga_perfis.sql"):
        t = ler(SQL_DIR / f)
        assert not re.search(r"\b(DROP\s+(DATABASE|SCHEMA|TABLE)|TRUNCATE)\b", t, re.I), f"§3 proibe em {f}"
    assert not re.search(r"^\s*(BEGIN|COMMIT)\b", ler(SQL_DIR / "00_criar_banco.sql"), re.I | re.M), "00 fora de transacao"
    for f in ("01_estrutura.sql", "02_carga_perfis.sql"):
        t = ler(SQL_DIR / f)
        assert re.search(r"^\s*BEGIN;", t, re.M) and re.search(r"^\s*COMMIT;", t, re.M), f


# ---- comportamento (independente do 05 do zip) --------------------------------------------------

def sqlstate(conn, sql, params=None):
    try:
        with conn.transaction():
            conn.execute(sql, params)
    except psycopg.Error as e:
        return e.sqlstate
    return None


def test_comportamento_checks_e_unicidade(instalado):
    c = instalado
    emp = c.execute("insert into empresa(razao_social,cnpj,email,senha_hash) values('A','11111111000111','a@b2b.test','x') returning id").fetchone()[0]
    prod_cat = c.execute("insert into categoria_produto(nome) values('c') returning id").fetchone()[0]
    prod = c.execute("insert into produto(categoria_id,nome) values(%s,'p') returning id", (prod_cat,)).fetchone()[0]
    neg = c.execute("insert into processo_negociacao(produto_id) values(%s) returning id, status", (prod,)).fetchone()
    assert neg[1] == "ABERTO"
    f = "insert into fornecimento(negociacao_id,fornecedor_id,produto_id,preco_unitario,quantidade_disponivel) values(%s,%s,%s,%s,%s)"
    assert sqlstate(c, f, (neg[0], emp, prod, 0, 0)) is None
    assert sqlstate(c, f, (neg[0], emp, prod, -1, 1)) == "23514"
    assert sqlstate(c, f, (neg[0], emp, prod, 1, -1)) == "23514"
    assert sqlstate(c, "insert into demanda(comprador_id,produto_id,quantidade_desejada) values(%s,%s,0)", (emp, prod)) == "23514"
    assert sqlstate(c, "insert into demanda(comprador_id,produto_id,quantidade_desejada) values(%s,%s,-3)", (emp, prod)) == "23514"
    assert sqlstate(c, "insert into pedido(negociacao_id,comprador_id,fornecedor_id,produto_id,quantidade,valor_unitario,valor_total) "
                       "values(%s,%s,%s,%s,0,1,1)", (neg[0], emp, emp, prod)) == "23514"
    assert sqlstate(c, "insert into empresa(razao_social,cnpj,email,senha_hash) values('B','11111111000111','z@b2b.test','x')") == "23505"
    assert sqlstate(c, "insert into empresa(razao_social,cnpj,email,senha_hash) values('B','22222222000122','a@b2b.test','x')") == "23505"
    assert sqlstate(c, "insert into empresa(razao_social,cnpj,email,senha_hash) values(NULL,'33333333000133','n@b2b.test','x')") == "23502"
    assert sqlstate(c, "insert into produto(categoria_id,nome) values(gen_random_uuid(),'q')") == "23503"
    assert sqlstate(c, "delete from empresa where id=%s", (emp,)) == "23503"
    # decimais de 4 casas e default de status/data
    c.execute("update fornecimento set preco_unitario=10.1234 where preco_unitario=0")
    assert c.execute("select preco_unitario::text from fornecimento where preco_unitario=10.1234").fetchone()[0] == "10.1234"
    st, dc = c.execute("select status, data_cadastro from empresa where id=%s", (emp,)).fetchone()
    assert st == "ATIVA" and dc is not None


def test_scripts_03_04_05_do_zip_executam_em_base_isolada(uri_base, psql_bin, tmp_path):
    import os, subprocess
    nome = "qa_zip05"
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute(f"DROP DATABASE IF EXISTS {nome} WITH (FORCE)")
        c.execute(f"CREATE DATABASE {nome}")
    uri = uri_db(uri_base, nome)
    for f in ("01_estrutura.sql", "02_carga_perfis.sql", "03_dados_demonstracao.sql", "04_consultas_validacao.sql"):
        r = rodar_psql(psql_bin, uri, ler(SQL_DIR / f).replace("'UTC'", "'GMT'"))
        assert r.returncode == 0, f + ": " + r.stderr.decode()
    # pgserver (Windows) nao traz o diretorio de fusos: so 'GMT' e aceito. GMT == UTC+0; unica adaptacao feita.
    (tmp_path / "05.sql").write_text(ler(SQL_DIR / "05_testes_aceitacao.sql").replace("'UTC'", "'GMT'"), encoding="utf-8")
    env = {**os.environ, "PGCLIENTENCODING": "UTF8"}
    r = subprocess.run([str(psql_bin), "-X", "-q", "-v", "ON_ERROR_STOP=1", "-v", "ambiente_teste=isolado", "-d", uri,
                        "-f", str(tmp_path / "05.sql")], cwd=tmp_path, env=env, capture_output=True)
    assert r.returncode == 0, r.stderr.decode(errors="replace")[-1500:]
    linhas = (tmp_path / "resultados_sql.csv").read_text(encoding="utf-8").splitlines()[1:]
    assert len(linhas) == 47
    assert all(l.split(",")[1] == "t" or ",true," in l for l in linhas)
    with psycopg.connect(uri_base, autocommit=True) as c:
        c.execute(f"DROP DATABASE IF EXISTS {nome} WITH (FORCE)")
