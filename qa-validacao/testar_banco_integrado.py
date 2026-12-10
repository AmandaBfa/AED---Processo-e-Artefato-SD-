"""Reproduz BDSD + permissoes Infra em cluster NOVO, nunca em banco externo."""
import argparse
import csv
import json
import os
from pathlib import Path
import re
import secrets
import socket
import subprocess
import zipfile
import concurrent.futures

from caminhos import ROOT, HISTORY


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bin-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    bdsd = ROOT / 'BDSD'
    infra = ROOT / 'portal-b2b-kit-infra'
    ext = '.exe' if os.name == 'nt' else ''
    binary = lambda name: args.bin_dir.resolve() / (name + ext)
    data = out / 'dados'
    rows = []
    svc = ['usuarios', 'produtos', 'fornecimentos', 'demanda', 'mercado', 'negociacao', 'pedidos', 'logistica', 'transportadoras']
    passwords = {name: secrets.token_hex(24) for name in svc + ['admin', 'replicator']}
    env = {k: v for k, v in os.environ.items() if not k.startswith('PG')}
    env['PGCLIENTENCODING'] = 'UTF8'
    env['PGPASSWORD'] = passwords['admin']
    for name in svc:
        env['SVC_' + name.upper() + '_PASSWORD'] = passwords[name]
    env['POSTGRES_REPLICA_PASSWORD'] = passwords['replicator']
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    ctl = [binary('pg_ctl'), '-D', data, '-l', out / 'servidor.log', '-w', '-t', '45']
    psql = [binary('psql'), '-X', '-w', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=verbose', '-h', '127.0.0.1', '-p', str(port)]
    def run(command, label, expected=0, custom_env=None, fatal=True):
        with (out / 'aplicacao.log').open('a', encoding='utf-8') as log:
            log.write('\n' + label + '\n')
            # pg_ctl/servidor nao podem manter os pipes herdados abertos no Windows.
            import tempfile
            with tempfile.TemporaryFile() as so, tempfile.TemporaryFile() as se:
                cp = subprocess.run([str(v) for v in command], cwd=out, env=custom_env or env, stdout=so, stderr=se, timeout=90)
                so.seek(0); se.seek(0)
                stdout = so.read().decode('utf-8', 'replace')
                stderr = se.read().decode('utf-8', 'replace')
            text = stdout + stderr
            for value in passwords.values():
                text = text.replace(value, '[OCULTO]')
            log.write(text + '\nrc=' + str(cp.returncode) + '\n')
        if fatal and cp.returncode != expected:
            raise RuntimeError(f'{label}: rc={cp.returncode}; ver aplicacao.log')
        return cp.returncode, stdout, stderr
    def sql(statement, user='portal_admin', database='portal_b2b', fatal=True):
        penv = env.copy()
        penv['PGPASSWORD'] = passwords.get(user.removeprefix('svc_'), passwords['admin'])
        return run(psql + ['-U', user, '-d', database, '-Atq', '-c', statement], 'SQL como ' + user, custom_env=penv, fatal=fatal)
    def record(key, name, passed, detail=''):
        rows.append(dict(id='BD-INT:' + key, grupo='Integracao SQL', teste=name, status='PASSOU' if passed else 'FALHOU', detalhe=detail, requisito='CA-050/DR-BD-002', prioridade='Alta'))
    started = False
    try:
        run([binary('initdb'), '-D', data, '-U', 'portal_admin', '-A', 'trust', '--encoding=UTF8', '--locale=C', '--no-instructions'], 'initdb novo')
        run(ctl + ['-o', f'-p {port} -h 127.0.0.1 -c unix_socket_directories= -c timezone=UTC', 'start'], 'start local')
        started = True
        sql("ALTER ROLE portal_admin PASSWORD '" + passwords['admin'] + "'", database='postgres')
        sql('CREATE DATABASE portal_b2b', database='postgres')
        sql('CREATE ROLE portal_ddl NOLOGIN', database='postgres')
        # Exige senha real por TCP, inclusive para cada svc_*. Nao usa SET ROLE para simular login.
        (data / 'pg_hba.conf').write_text('host all all 127.0.0.1/32 scram-sha-256\n', encoding='ascii')
        run(ctl + ['reload'], 'exigir senha SCRAM local')
        files = [infra / 'database/permissions/00_criar_roles.sql', bdsd / '01_estrutura.sql', bdsd / '02_carga_perfis.sql']
        files += sorted((bdsd / 'migrations').glob('*.sql'))
        files += [infra / 'database/permissions/01_roles_e_permissoes.sql']
        for file in files:
            run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b', '-f', file], file.relative_to(ROOT).as_posix())
            record('apply-' + file.name, 'Aplica ' + file.relative_to(ROOT).as_posix(), True, 'Ordem roles Infra -> baseline e 24 migrations BDSD -> permissoes Infra; psql ON_ERROR_STOP=1.')
        for file in [bdsd / '03_dados_demonstracao.sql', bdsd / 'ci/verificar_rls_public.sql', bdsd / 'ci/verificar_auditoria.sql']:
            run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b', '-f', file], file.relative_to(ROOT).as_posix())
            record(file.name, 'Valida ' + file.relative_to(ROOT).as_posix(), True, 'Executado apos script real de permissoes da Infra.')
        # Os ensaios de qa/ exigem esse nome de banco e loopback. A guarda original e preservada.
        sql('CREATE DATABASE portal_b2b_qa TEMPLATE portal_b2b', database='postgres')
        for file in [bdsd / 'qa/verificar_demanda.sql', bdsd / 'qa/verificar_mercado.sql']:
            run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b_qa', '-f', file], file.relative_to(ROOT).as_posix())
            record(file.name, 'Valida ' + file.relative_to(ROOT).as_posix(), True, 'Clone local portal_b2b_qa; guarda original de isolamento preservada.')
        for name in svc:
            user = 'svc_' + name
            rc, stdout, _ = sql('SELECT current_user', user)
            record('login-' + name, 'Login proprio ' + user, rc == 0 and stdout.strip() == user, 'Conexao TCP autenticada por senha efemera SCRAM.')
            bad_env = env.copy(); bad_env['PGPASSWORD'] = secrets.token_hex(24)
            rc, _, stderr = run(psql + ['-U', user, '-d', 'portal_b2b', '-Atq', '-c', 'SELECT 1'], 'Senha incorreta ' + user, custom_env=bad_env, fatal=False)
            record('bad-password-' + name, 'Senha incorreta recusada para ' + user, rc != 0 and 'password authentication failed' in stderr, f'rc={rc}; exige erro de autenticacao, nao qualquer falha.')
        scenarios = [
            ('usuarios', 'SELECT count(*) FROM public.pedido', False),
            ('logistica', 'SELECT count(*) FROM pedidos.pedido_temporario', False),
            ('mercado', 'SELECT count(*) FROM usuarios.user_account', False),
            ('demanda', 'SELECT count(*) FROM logistica.entrega', False),
            ('produtos', 'SELECT count(*) FROM public.produto', True),
            ('demanda', 'SELECT count(*) FROM public.demanda', True),
            ('transportadoras', 'SELECT count(*) FROM public.pedido', True),
            ('usuarios', 'UPDATE public.pedido SET status=status RETURNING id', False),
            ('logistica', 'DELETE FROM public.produto RETURNING id', False),
            ('transportadoras', 'UPDATE public.empresa SET email=email RETURNING id', False),
            ('demanda', 'DELETE FROM public.pedido RETURNING id', False),
            ('mercado', 'UPDATE public.cotacao_frete SET valor_frete=valor_frete RETURNING id', False),
            ('produtos', 'DELETE FROM public.empresa RETURNING id', False),
            ('negociacao', 'UPDATE public.demanda SET status=status RETURNING id', False),
            ('pedidos', 'UPDATE public.pedido SET status=status RETURNING id', True),
        ]
        for index, (name, statement, allowed) in enumerate(scenarios):
            rc, stdout, stderr = sql('BEGIN; ' + statement + '; ROLLBACK;', 'svc_' + name, fatal=False)
            # Permissao negada precisa ser 42501; erro de sintaxe/coluna nao e sucesso.
            denied = rc != 0 and '42501' in stderr
            passed = (rc == 0 and bool(stdout.strip())) if allowed else denied or (rc == 0 and not stdout.strip())
            record('operation-' + str(index), 'svc_' + name + ': ' + statement, passed,
                   f'esperado={"permitido" if allowed else "bloqueado"}; rc={rc}; linhas/retorno={stdout.strip()[:120]}; SQLSTATE42501={denied}; {stderr[:250] if rc and not denied else ""}')
        before = sql('SELECT count(*) FROM public.pedido')[1].strip()
        run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b', '-f', infra / 'database/permissions/01_roles_e_permissoes.sql'], 'Reaplica permissoes Infra')
        run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b', '-f', bdsd / 'ci/verificar_rls_public.sql'], 'RLS apos reaplicacao Infra')
        after = sql('SELECT count(*) FROM public.pedido')[1].strip()
        record('reapply', 'Permissoes reaplicadas preservam RLS e dados', before == after, f'pedidos antes={before}, depois={after}; suite RLS concluida.')
        # Reutiliza, sem alterar, os 305 casos SQL independentes publicados pelo QA.
        sql('CREATE DATABASE portal_b2b_legado', database='postgres')
        for name in ('01_estrutura.sql', '02_carga_perfis.sql', '03_dados_demonstracao.sql'):
            run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b_legado', '-f', bdsd / name], 'Base independente: ' + name)
        bundle = HISTORY / 'docs/BDSD/testes-banco-de-dados.zip'
        with zipfile.ZipFile(bundle) as archive:
            sql_file = out / '03_testes_adicionais_qa_original.sql'
            sql_file.write_bytes(archive.read('testes-banco-de-dados/scripts/sql/03_testes_adicionais.sql'))
        run(psql + ['-U', 'portal_admin', '-d', 'portal_b2b_legado', '-f', sql_file], '305 casos independentes originais QA')
        original_rows = list(csv.DictReader((out / 'fase_c_resultados.csv').open(encoding='utf-8', newline='')))
        record('qa305-total', 'Suite SQL independente produziu os 305 casos', len(original_rows) == 305, 'Fonte: docs/BDSD/testes-banco-de-dados.zip, scripts/sql/03_testes_adicionais.sql; executado sem edicao.')
        for case in original_rows:
            record('qa305-' + case['id'], case['descricao'], case['ok'] == 't', f"esperado={case['esperado']}; obtido={case['obtido']}; {case['detalhe']}")
        # Corrida real em duas conexoes independentes, nao em um mock.
        statement = "INSERT INTO public.perfil (nome) VALUES ('QA_CONCORRENCIA_UNICO') RETURNING id"
        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            races = list(pool.map(lambda _: sql(statement, database='portal_b2b_legado', fatal=False), range(2)))
        record('concurrency-unique', 'Duas conexoes concorrentes preservam unicidade',
               sum(rc == 0 for rc, _, _ in races) == 1 and sum('23505' in err for _, _, err in races) == 1,
               'Esperado um INSERT confirmado e um SQLSTATE 23505; duas sessoes psql independentes.')
        sql("DELETE FROM public.perfil WHERE nome='QA_CONCORRENCIA_UNICO'", database='portal_b2b_legado')
        tables = sql("SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename", database='portal_b2b_legado')[1].split()
        def fingerprint(database):
            return {table: sql(f"SELECT count(*)::text || ':' || md5(COALESCE(string_agg(to_jsonb(t)::text, '' ORDER BY to_jsonb(t)::text), '')) FROM public.{table} t", database=database)[1].strip() for table in tables}
        snapshot = fingerprint('portal_b2b_legado')
        run([binary('pg_dump'), '-h', '127.0.0.1', '-p', str(port), '-U', 'portal_admin', '-d', 'portal_b2b_legado', '-Fc', '-f', out / 'backup-base.dump'], 'Backup logico real')
        sql('CREATE DATABASE portal_b2b_restaurado', database='postgres')
        run([binary('pg_restore'), '-h', '127.0.0.1', '-p', str(port), '-U', 'portal_admin', '-d', 'portal_b2b_restaurado', '--exit-on-error', out / 'backup-base.dump'], 'Restaura em banco novo')
        restored = fingerprint('portal_b2b_restaurado')
        record('backup-restore', 'pg_dump/pg_restore preservam conteudo das 13 tabelas', len(tables) == 13 and snapshot == restored,
               f'{len(tables)} tabelas; comparados contagens e fingerprint MD5 do JSON ordenado de todas as linhas. Nao comprova RPO/RTO do RDS.')
        (out / 'backup-comparacao.json').write_text(json.dumps({'antes': snapshot, 'restaurado': restored}, indent=2), encoding='utf-8')
    except Exception as exc:
        record('execution', 'Execucao do cluster integrado', False, str(exc))
    finally:
        if started:
            rc, _, _ = run(ctl + ['-m', 'fast', 'stop'], 'stop cluster QA', fatal=False)
            record('stop', 'Cluster isolado encerrado', rc == 0)
        (out / 'resultado.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'verificacoes': len(rows), 'falhas': sum(r['status'] == 'FALHOU' for r in rows)}))
    return int(any(r['status'] == 'FALHOU' for r in rows))


if __name__ == '__main__':
    raise SystemExit(main())
