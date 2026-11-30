#!/usr/bin/env python3
"""Instala e testa em um cluster PostgreSQL 17.6 novo. Biblioteca padrão Python."""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bin-dir', type=Path, required=True, help='Pasta bin do PostgreSQL 17.6 (initdb, pg_ctl, psql, postgres).')
    parser.add_argument('--work-dir', type=Path, help='Pasta nova para cluster e evidências. Recusa pasta existente.')
    args = parser.parse_args()
    bindir = args.bin_dir.resolve()
    suffix = '.exe' if os.name == 'nt' else ''
    bins = {k: bindir / (k + suffix) for k in ('initdb', 'pg_ctl', 'psql', 'postgres')}
    for path in bins.values():
        if not path.is_file():
            parser.error('Executável não encontrado: ' + str(path))
    if hasattr(os, 'geteuid') and os.geteuid() == 0 and not os.environ.get('B2B_NAMESPACE_TEST_ADAPTER'):
        parser.error('Execute com usuário sem privilégios de root; o PostgreSQL exige isso.')
    if args.work_dir:
        work = args.work_dir.resolve()
        work.mkdir(parents=True, exist_ok=False)
    else:
        work = Path(tempfile.mkdtemp(prefix='portal_b2b_teste_'))
    evidence = work / 'evidencias'
    evidence.mkdir()
    data = work / 'dados'
    env = os.environ.copy()
    # As conexões sempre usam o novo cluster local; não herdam conexão de produção.
    for key in ('PGHOST', 'PGPORT', 'PGUSER', 'PGDATABASE', 'PGSERVICE', 'PGSERVICEFILE', 'PGOPTIONS', 'PGPASSWORD'):
        env.pop(key, None)
    env['PGCLIENTENCODING'] = 'UTF8'
    env['PGAPPNAME'] = 'portal_b2b_aceitacao'
    log = evidence / 'execucao.log'
    started = False
    now = lambda: dt.datetime.now(dt.timezone.utc).isoformat()

    def run(command, label, expected=0):
        cp = subprocess.run([str(x) for x in command], cwd=evidence, env=env,
                            text=True, encoding='utf-8', errors='replace', capture_output=True)
        with log.open('a', encoding='utf-8') as stream:
            stream.write('\n[' + now() + '] ' + label + '\n')
            stream.write(cp.stdout)
            stream.write(cp.stderr)
            stream.write('\nexit_code=' + str(cp.returncode) + '\n')
        if cp.returncode != expected:
            raise RuntimeError(label + ' falhou (código ' + str(cp.returncode) + '). Veja ' + str(log))
        return cp.stdout.strip()

    try:
        version = run([bins['postgres'], '--version'], 'Versão do executável nativo')
        if not re.search(r'PostgreSQL\) 17\.6\b', version):
            raise RuntimeError('O experimento exige PostgreSQL 17.6; encontrado: ' + version)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        run([bins['initdb'], '-D', data, '-U', 'b2b_teste', '-A', 'trust', '--encoding=UTF8', '--locale=C', '--no-instructions'], 'Inicialização de cluster isolado')
        options = '-p ' + str(port) + ' -h 127.0.0.1 -c unix_socket_directories= -c timezone=UTC'
        ctl = [bins['pg_ctl'], '-D', data, '-l', evidence / 'servidor.log', '-w', '-t', '60']
        run(ctl + ['-o', options, 'start'], 'Início do servidor isolado')
        started = True
        psql = [bins['psql'], '-X', '-w', '-v', 'ON_ERROR_STOP=1', '-h', '127.0.0.1', '-p', str(port), '-U', 'b2b_teste']
        run(psql + ['-d', 'postgres', '-f', ROOT / '00_criar_banco.sql'], '00 criação de portal_b2b')
        connection = psql + ['-d', 'portal_b2b']
        for filename in ('01_estrutura.sql', '02_carga_perfis.sql', '03_dados_demonstracao.sql', '04_consultas_validacao.sql'):
            run(connection + ['-f', ROOT / filename], filename)
        run(connection + ['-v', 'ambiente_teste=isolado', '-f', ROOT / '05_testes_aceitacao.sql'], '05 testes SQL')
        rows = list(csv.DictReader((evidence / 'resultados_sql.csv').open(encoding='utf-8', newline='')))
        expected_ids = {f'CA-{i:03}' for i in range(1, 49)} - {'CA-045'}
        if len(rows) != 47 or {x['criterio'] for x in rows} != expected_ids or any(x['atendido'] != 't' for x in rows):
            raise RuntimeError('A exportação SQL não comprova os 47 critérios esperados.')
        # Leituras em conexões independentes de psql; sem inferir outra sessão da mesma conexão.
        probe = """SELECT json_build_object(
          'banco',current_database(),'usuario',current_user,
          'perfil_commit',(SELECT id::text FROM public.perfil WHERE nome='TESTE_COMMIT'),
          'perfil_savepoint',(SELECT id::text FROM public.perfil WHERE nome='TESTE_SAVEPOINT'),
          'telefone',(SELECT telefone FROM public.empresa WHERE email='compradora@b2b.test'),
          'saldo',(SELECT quantidade_disponivel FROM public.fornecimento WHERE id='60000000-0000-4000-8000-000000000001'),
          'pedidos',(SELECT count(*) FROM public.pedido),
          'total_pedido',(SELECT valor_total::text FROM public.pedido WHERE id='80000000-0000-4000-8000-000000000001'))::text;"""
        before = json.loads(run(connection + ['-At', '-c', probe], 'CA-045 estado confirmado antes do encerramento'))
        if not before['perfil_commit'] or not before['perfil_savepoint'] or before['telefone'] != '62911110044' or before['saldo'] != 100 or before['total_pedido'] != '50.6170':
            raise RuntimeError('Estado confirmado anterior ao reinício está incorreto.')
        session_before = run(connection + ['-At', '-c', "SELECT pg_backend_pid()::text||'|'||pg_postmaster_start_time()::text;"], 'Identificação da sessão/servidor antes')
        run(ctl + ['-m', 'fast', 'stop'], 'CA-045 encerramento normal do servidor')
        started = False
        run(ctl + ['-o', options, 'start'], 'CA-045 reabertura do mesmo armazenamento')
        started = True
        after = json.loads(run(connection + ['-At', '-c', probe], 'CA-045 leitura em nova conexão após reinício'))
        session_after = run(connection + ['-At', '-c', "SELECT pg_backend_pid()::text||'|'||pg_postmaster_start_time()::text;"], 'Identificação da sessão/servidor depois')
        if before != after or session_before.split('|')[1] == session_after.split('|')[1]:
            raise RuntimeError('Persistência ou reinício real não confirmado.')
        server_version = run(connection + ['-At', '-c', "SHOW server_version;"], 'Versão efetiva do servidor')
        if server_version.split()[0] != '17.6':
            raise RuntimeError('A versão efetiva do servidor não é 17.6.')
        rows += [
            {'criterio': 'CA-045', 'atendido': 't', 'esperado': 'Dados confirmados após encerramento normal e reabertura do armazenamento', 'observado': 'pg_ctl stop/start; nova conexão; UUIDs, telefone, saldo e valores iguais antes/depois'},
            {'criterio': 'CA-049', 'atendido': 't', 'esperado': 'Criação e carga executadas em PostgreSQL nativo', 'observado': 'initdb + pg_ctl + psql; servidor PostgreSQL ' + server_version + '; todos os scripts concluídos'},
            {'criterio': 'CA-050', 'atendido': 'f', 'esperado': 'Nove bancos com credenciais próprias e rejeição de acesso entre domínios', 'observado': 'Não atendido: o contrato gera somente portal_b2b; distribuição depende de nova especificação.'}
        ]
        rows.sort(key=lambda x: x['criterio'])
        if len(rows) != 50 or len({x['criterio'] for x in rows}) != 50:
            raise RuntimeError('A matriz final não contém exatamente 50 critérios distintos.')
        with (evidence / 'matriz_aceitacao.csv').open('w', encoding='utf-8-sig', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=['criterio','atendido','esperado','observado'])
            writer.writeheader()
            writer.writerows(rows)
        accepted = sum(x['atendido'] == 't' for x in rows)
        hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(ROOT.iterdir()) if p.is_file() and p.suffix in ('.sql','.py','.md') and p.name != 'README.md'}
        result = {'instante_utc': now(), 'versao_executavel': version, 'versao_servidor': server_version,
                  'banco': 'portal_b2b', 'usuario': 'b2b_teste', 'cluster_novo': str(data), 'porta_local': port,
                  'estado_antes': before, 'estado_depois': after, 'sessao_antes': session_before, 'sessao_depois': session_after,
                  'atendidos': accepted, 'total': 50, 'conformidade_percentual': accepted * 100 / 50,
                  'ca050': 'não atendido', 'adaptacao_namespace_uid': bool(os.environ.get('B2B_NAMESPACE_TEST_ADAPTER')),
                  'hashes_arquivos_executados': hashes,
                  'limite_prova': 'Persistência após encerramento normal; não comprova pane, backup ou restauração.'}
        (evidence / 'resultado.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(f'{accepted}/50 critérios atendidos ({accepted * 100 / 50:.0f}%). CA-050 não atendido.')
        print('Evidências: ' + str(evidence))
        return 0 if accepted == 49 else 1
    except (RuntimeError, OSError, ValueError) as error:
        (evidence / 'falha.txt').write_text(str(error) + '\n', encoding='utf-8')
        print(str(error), file=sys.stderr)
        return 1
    finally:
        if started:
            try:
                run(ctl + ['-m', 'fast', 'stop'], 'Encerramento final do servidor isolado')
            except (RuntimeError, OSError) as error:
                print('Falha no encerramento: ' + str(error), file=sys.stderr)
        # Nenhum cluster ou arquivo existente é removido automaticamente.

if __name__ == '__main__':
    sys.exit(main())
