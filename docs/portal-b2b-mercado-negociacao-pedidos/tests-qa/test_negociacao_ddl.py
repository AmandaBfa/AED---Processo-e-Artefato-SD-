"""DDL da Negociacao no commit bbd89ef (sem Alembic): tabelas negociacao_* no public do Banco e schema negociacao.

Substitui legado/test_negociacao_migracoes_alembic.py, que cobria as migracoes 0001 a 0003 retiradas do repositorio.
"""
import re

import psycopg
import pytest

from bootstrap_neg import SCRIPTS, SVC, criar_roles, instalar
from conftest import ler


def com_senha(uri, usuario):
    return re.sub(r"//[^@]*@", f"//{usuario}:x@", uri)


@pytest.fixture
def banco(novo_banco, psql_bin, uri_base):
    criar_roles(uri_base)
    nome, uri = novo_banco
    instalar(psql_bin, uri)
    with psycopg.connect(uri, autocommit=True) as c:
        yield c, uri


def test_instalacao_limpa_aplica_os_quatro_scripts(banco):
    c, _ = banco
    tabs_public = {r[0] for r in c.execute("select tablename from pg_tables where schemaname='public'")}
    assert {"processo_negociacao", "negociacao_detalhe", "negociacao_lance", "negociacao_proposta"} <= tabs_public
    tabs_neg = {r[0] for r in c.execute("select tablename from pg_tables where schemaname='negociacao'")}
    assert tabs_neg >= {"negociacao", "oferta_leilao", "idempotency_keys", "processed_events", "outbox"}


def test_scripts_do_grupo_nao_apagam_nada():
    """DR-BD-002 §3: sem DROP DATABASE, DROP SCHEMA, DROP TABLE nem TRUNCATE (E-02 deixou de existir com a retirada do Alembic)."""
    for caminho in SCRIPTS[1:]:
        sql = re.sub(r"--[^\n]*", "", ler(caminho))
        assert not re.search(r"\b(DROP\s+(DATABASE|SCHEMA|TABLE)|TRUNCATE)\b", sql, re.I), caminho.name


def test_processo_negociacao_e_a_tabela_do_banco_sem_desvio(banco):
    """E-04: agora a Negociacao grava na tabela do Banco; os 7 campos do DR-BD-002 §4.7 ficam como no DR, sem desvio."""
    c, _ = banco
    esperado = {
        "id": ("uuid", False), "produto_id": ("uuid", False), "modo": ("character varying(20)", True),
        "status": ("character varying(20)", False), "data_inicio": ("timestamp with time zone", False),
        "data_fim": ("timestamp with time zone", True), "valor_reserva": ("numeric(18,4)", True),
    }
    reais = {r[0]: (r[1], r[2]) for r in c.execute(
        """select a.attname, format_type(a.atttypid, a.atttypmod), not a.attnotnull from pg_attribute a
           where a.attrelid='public.processo_negociacao'::regclass and a.attnum>0 and not a.attisdropped""")}
    for nome, par in esperado.items():
        assert reais[nome] == par, f"{nome}: {reais.get(nome)} (DR: {par})"


def test_dinheiro_numeric_18_4(banco):
    c, _ = banco
    rows = c.execute(
        """select table_schema||'.'||table_name, column_name, numeric_precision, numeric_scale
           from information_schema.columns where (table_name like 'negociacao%' or table_schema='negociacao')
             and (column_name like 'valor%' or column_name like 'preco%' or column_name like 'incremento_minimo'
                  or column_name like 'lance%')
             and data_type='numeric'""").fetchall()
    assert rows
    assert all((p, s) == (18, 4) for _, _, p, s in rows if "percentual" not in _), rows


def test_svc_negociacao_nao_apaga_nem_cria_objetos(banco):
    _, uri = banco
    with psycopg.connect(com_senha(uri, "svc_negociacao"), autocommit=True) as s:
        s.execute("insert into negociacao.outbox(event_id,topico,chave,envelope) values (gen_random_uuid(),'t','k','{}')")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("drop table negociacao.outbox")
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("create table negociacao.x(i int)")


def test_isolamento_ca60_nao_le_pedido_do_public(banco):
    """RNF-11 / NEG-CA-60 na v1.12: SELECT em public.pedido deve falhar por permissao para svc_negociacao."""
    _, uri = banco
    with psycopg.connect(com_senha(uri, "svc_negociacao"), autocommit=True) as s:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            s.execute("select * from public.pedido limit 1")


def test_isolamento_ca60_nao_altera_tabelas_de_outros_dominios(banco):
    """Complemento do CA-60: svc_negociacao nao deve fazer DML em tabelas que nao sao dele (public.empresa, pedido, produto)."""
    _, uri = banco
    alteravel = []
    with psycopg.connect(com_senha(uri, "svc_negociacao"), autocommit=True) as s:
        for tabela in ("public.pedido", "public.produto", "public.empresa", "public.fornecimento"):
            try:
                s.execute(f"delete from {tabela} where false")
                alteravel.append(tabela)
            except psycopg.errors.InsufficientPrivilege:
                pass
    assert alteravel == [], f"svc_negociacao tem DELETE em: {alteravel}"


def test_sem_rotina_de_expurgo_para_idempotencia_e_eventos():
    """E-06: idempotency_keys (24 h) e processed_events precisam de expurgo no codigo do servico."""
    codigo = "\n".join(p.read_text(encoding="utf-8") for p in (SVC / "app").rglob("*.py"))
    assert re.search(r"DELETE\s+FROM\s+negociacao\.(idempotency_keys|processed_events)", codigo, re.I), \
        "nenhum DELETE de expurgo em idempotency_keys/processed_events"
