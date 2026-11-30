"""Migracoes 0001/0002 do negociacao-service contra o DR-BD-002 e contra o anexo do Caio.

Ambiente replicado de services/negociacao-service/demo/init.sql (roles, schema, tabelas de exemplo do kit).
"""
import os
import re
import subprocess
import sys

import psycopg
import pytest

from conftest import SERVICOS, ler, rodar_psql, uri_db

SVC = SERVICOS / "negociacao-service"
INIT = ler(SVC / "demo" / "init.sql")
ADAPTADOR = ler(SVC / "app" / "adaptadores" / "postgres.py")


def com_senha(uri, usuario):
    return re.sub(r"//[^@]*@", f"//{usuario}:x@", uri)


def alembic(uri, *args):
    env = {**os.environ, "MIGRATION_DATABASE_URL": com_senha(uri, "portal_ddl")}
    return subprocess.run([sys.executable, "-m", "alembic", "-c", "alembic.ini", *args], cwd=SVC,
                          env=env, capture_output=True, text=True, encoding="utf-8")


@pytest.fixture(scope="module", autouse=True)
def roles(uri_base):
    with psycopg.connect(uri_base, autocommit=True) as c:
        for r in ("portal_ddl", "svc_negociacao"):
            if not c.execute("select 1 from pg_roles where rolname=%s", (r,)).fetchone():
                c.execute(f"CREATE ROLE {r} LOGIN")


@pytest.fixture
def migrado(novo_banco, psql_bin):
    nome, uri = novo_banco
    # init.sql cria os roles (ja existem no cluster descartavel): usa so schema + tabelas de exemplo
    init = re.sub(r"CREATE ROLE [^;]+;\n", "", INIT)
    r = rodar_psql(psql_bin, uri, init)
    assert r.returncode == 0, r.stderr.decode()
    r = alembic(uri, "upgrade", "head")
    assert r.returncode == 0, r.stdout + r.stderr
    with psycopg.connect(uri, autocommit=True) as c:
        yield c, uri


def test_upgrade_head_chega_a_0002(migrado):
    c, _ = migrado
    assert c.execute("select version_num from negociacao.alembic_version").fetchone()[0] == "0002"
    tabs = {r[0] for r in c.execute("select tablename from pg_tables where schemaname='negociacao'")}
    assert tabs >= {"processo_negociacao", "oferta_leilao", "lance", "proposta", "idempotency_keys",
                    "processed_events", "outbox", "alembic_version"}
    assert "negociacao" not in tabs, "tabela de exemplo do kit deveria ter sido removida"


def test_0002_corpo_vira_text(migrado):
    c, _ = migrado
    assert c.execute("select data_type from information_schema.columns where table_schema='negociacao' "
                     "and table_name='idempotency_keys' and column_name='corpo'").fetchone()[0] == "text"


def test_ciclo_downgrade_upgrade(migrado):
    _, uri = migrado
    assert alembic(uri, "downgrade", "0001").returncode == 0
    assert alembic(uri, "downgrade", "base").returncode == 0
    r = alembic(uri, "upgrade", "head")
    assert r.returncode == 0, r.stdout + r.stderr


def test_migracao_sem_roles_do_kit_falha(novo_banco):
    """Pre-requisito implicito: schema 'negociacao' e role svc_negociacao precisam existir (vem do kit)."""
    _, uri = novo_banco
    r = alembic(uri, "upgrade", "head")
    assert r.returncode != 0


# DR-BD-002 §4.7 processo_negociacao
DR_PROCESSO = {
    "id": ("uuid", False, "gen_random_uuid()"),
    "produto_id": ("uuid", False, None),
    "modo": ("character varying(20)", True, None),
    "status": ("character varying(20)", False, "'ABERTO'"),
    "data_inicio": ("timestamp with time zone", False, "now()"),
    "data_fim": ("timestamp with time zone", True, None),
    "valor_reserva": ("numeric(18,4)", True, None),
}

# o que o anexo do Caio declara como diferenca
DOCUMENTADO = {("produto_id", "tipo"), ("produto_id", "fk"), ("modo", "check"), ("status", "check"),
               ("id", "default")}


def colunas(c, tabela):
    return {r[0]: r for r in c.execute(
        """select a.attname, format_type(a.atttypid, a.atttypmod), not a.attnotnull,
                  pg_get_expr(d.adbin, d.adrelid)
           from pg_attribute a left join pg_attrdef d on d.adrelid=a.attrelid and d.adnum=a.attnum
           where a.attrelid=%s::regclass and a.attnum>0 and not a.attisdropped""", (f"negociacao.{tabela}",))}


def test_processo_negociacao_preserva_os_7_nomes_do_dr(migrado):
    c, _ = migrado
    assert set(DR_PROCESSO) <= set(colunas(c, "processo_negociacao"))


def test_desvios_nao_documentados_no_anexo_do_caio(migrado):
    """Lista cada diferenca de tipo/nulidade/default em relacao ao DR-BD-002 e separa as nao documentadas."""
    c, _ = migrado
    reais = colunas(c, "processo_negociacao")
    nao_doc = []
    for nome, (tipo, nulo, padrao) in DR_PROCESSO.items():
        _, t, n, p = reais[nome]
        if t != tipo and (nome, "tipo") not in DOCUMENTADO:
            nao_doc.append(f"{nome}: tipo {t} (DR: {tipo})")
        if n != nulo:
            nao_doc.append(f"{nome}: nulidade {'NULL' if n else 'NOT NULL'} (DR: {'NULL' if nulo else 'NOT NULL'})")
        if (p is None) != (padrao is None) and (nome, "default") not in DOCUMENTADO:
            nao_doc.append(f"{nome}: DEFAULT {p} (DR: {padrao})")
    assert not nao_doc, "desvios nao documentados: " + " | ".join(nao_doc)


def test_dinheiro_numeric_18_4_como_afirmado(migrado):
    c, _ = migrado
    rows = c.execute(
        """select table_name, column_name, numeric_precision, numeric_scale from information_schema.columns
           where table_schema='negociacao' and (column_name like 'valor%' or column_name like 'preco%'
             or column_name='incremento_minimo')""").fetchall()
    assert rows
    assert all((p, s) == (18, 4) for _, _, p, s in rows), rows


def test_privilegios_do_svc_negociacao(migrado):
    c, uri = migrado
    with psycopg.connect(com_senha(uri, "svc_negociacao"), autocommit=True) as s:
        s.execute("insert into negociacao.outbox(event_id,topico,chave,envelope) values (gen_random_uuid(),'t','k','{}')")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("drop table negociacao.outbox")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("create table negociacao.x(i int)")


def test_indice_produto_nao_e_usado_por_nenhuma_consulta():
    """Decisao sobre idx_negociacao_produto: nenhuma consulta do adaptador filtra processo_negociacao por produto_id."""
    where = re.findall(r"WHERE(.*?)(?:ORDER|LIMIT|\"\"\"|\)\s*$)", ADAPTADOR, re.S)
    assert not any("produto_id" in w for w in where)


def test_indices_existentes(migrado):
    c, _ = migrado
    idx = {r[0] for r in c.execute("select indexname from pg_indexes where schemaname='negociacao'")}
    assert "outbox_pendente" in idx
    assert not any("produto" in i for i in idx)


def test_isolamento_entre_schemas_como_no_ca_60(migrado):
    """NEG-CA-60 / DR-BD-002 CA-050: svc_negociacao nao acessa outro dominio e nao ha FK para fora do schema."""
    c, uri = migrado
    c.execute("create schema if not exists pedidos authorization postgres")
    c.execute("create table pedidos.pedido(id int primary key)")
    with psycopg.connect(com_senha(uri, "svc_negociacao"), autocommit=True) as s:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("select * from pedidos.pedido")
    fk_fora = c.execute("""select conname from pg_constraint where contype='f'
        and connamespace='negociacao'::regnamespace and confrelid::regclass::text not like 'negociacao.%'""").fetchall()
    assert fk_fora == []


def test_explain_das_consultas_reais_do_adaptador(migrado):
    """Mostra quais consultas do adaptador fariam varredura sequencial com volume (dado para a decisao do indice)."""
    c, _ = migrado
    c.execute("""insert into negociacao.processo_negociacao(id,modo,status,produto_id,data_inicio,data_fim,expira_em,comprador_id,
                 fornecedor_id,correlation_id,criado_em)
                 select gen_random_uuid(), case when g%2=0 then 'LEILAO_DIRETO' else 'VENDA_DIRETA' end,
                        case when g%50=0 then 'ABERTO' else 'ENCERRADO' end, 'prod-'||(g%200), now(), now()+interval '1 day',
                        now()+interval '1 day', 'comp-'||(g%100), 'forn-'||(g%100), 'c', now()-(g||' seconds')::interval
                 from generate_series(1,50000) g""")
    c.execute("analyze negociacao.processo_negociacao")
    def plano(sql):
        return "\n".join(r[0] for r in c.execute("explain " + sql))
    vencidas = plano("""select id from negociacao.processo_negociacao
        where (modo='LEILAO_DIRETO' and status in ('AGUARDANDO_RESERVAS','ABERTO') and data_fim <= now())
           or (modo='VENDA_DIRETA' and status='ABERTO' and expira_em <= now()) order by coalesce(data_fim,expira_em), id limit 100""")
    lista = plano("""select * from negociacao.processo_negociacao where (modo='LEILAO_DIRETO'
        or ('BUYER'='BUYER' and comprador_id='comp-1')) order by criado_em desc, id desc limit 20""")
    por_produto = plano("select * from negociacao.processo_negociacao where produto_id='prod-7'")
    print("\nPLANO listar_vencidas:\n" + vencidas + "\nPLANO listar_negociacoes:\n" + lista + "\nPLANO por produto_id (nao usado pelo app):\n" + por_produto)
    assert "Seq Scan" in vencidas and "Seq Scan" in lista


def test_migracao_0001_nao_apaga_linhas_existentes(novo_banco, psql_bin):
    """DR-BD-002 §3 proibe DROP TABLE na instalacao. A 0001 faz DROP IF EXISTS: linhas nas tabelas homonimas somem."""
    _, uri = novo_banco
    init = re.sub(r"CREATE ROLE [^;]+;\n", "", INIT)
    assert rodar_psql(psql_bin, uri, init).returncode == 0
    with psycopg.connect(uri, autocommit=True) as c:
        c.execute("insert into negociacao.negociacao(descricao) values ('dado do kit')")
        c.execute("insert into negociacao.idempotency_keys(chave) values ('k1')")
    r = alembic(uri, "upgrade", "head")
    with psycopg.connect(uri, autocommit=True) as c:
        existe = c.execute("select to_regclass('negociacao.negociacao')").fetchone()[0]
    assert r.returncode != 0 or existe is not None, "0001 apagou silenciosamente tabelas com dados (negociacao.negociacao, idempotency_keys)"


def test_sem_rotina_de_expurgo_para_idempotencia_e_eventos():
    """Inferencia: idempotency_keys (validade 24 h) e processed_events crescem sem limite, nada as apaga."""
    codigo = "\n".join(p.read_text(encoding="utf-8") for p in (SVC / "app").rglob("*.py"))
    assert re.search(r"DELETE\s+FROM\s+negociacao\.(idempotency_keys|processed_events)", codigo, re.I), \
        "nenhum DELETE de expurgo em idempotency_keys/processed_events"
