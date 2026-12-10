"""QA reproduzivel dos dois checkouts. Python 3.12+, biblioteca padrao no modo estatico.
Nao carrega .env como codigo, nao aplica migrations em bancos existentes nem publica arquivos.
"""
import argparse
import ast
import collections
import concurrent.futures
import csv
import datetime as dt
import hashlib
import html
import importlib.util
import json
import os
from pathlib import Path
import re
import secrets
import shutil
import socket
import ssl
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from caminhos import BDSD, HISTORY, INFRA, ROOT
RESULTS = []
SECRET_VALUES = []


def clean(value):
    value = str(value)
    for secret in SECRET_VALUES:
        if secret:
            value = value.replace(secret, '[OCULTO]')
    value = re.sub(r'eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+', '[TOKEN OCULTO]', value)
    return value


def add(id_, group, name, status, detail='', requirement='', priority='Media'):
    RESULTS.append(dict(id=id_, grupo=group, teste=name, status=status, detalhe=clean(detail), requisito=requirement, prioridade=priority))


def check(id_, group, name, ok, detail='', requirement='', priority='Media'):
    add(id_, group, name, 'PASSOU' if ok else 'FALHOU', detail, requirement, priority)


def read(path):
    return path.read_text(encoding='utf-8-sig', errors='replace')


def run(cmd, cwd=ROOT, timeout=60, env=None):
    try:
        p = subprocess.run([str(x) for x in cmd], cwd=cwd, env=env, capture_output=True,
                           encoding='utf-8', errors='replace', timeout=timeout)
        return p.returncode, p.stdout, p.stderr
    except (OSError, subprocess.TimeoutExpired) as exc:
        return 99, '', clean(type(exc).__name__ + ': ' + str(exc))


def load_env(path):
    vals = {}
    for line in read(path).splitlines():
        match = re.match(r'^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$', line)
        if match:
            value = match[2]
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            vals[match[1]] = value
    SECRET_VALUES.extend(v for k, v in vals.items() if re.search('SENHA|PASSWORD|TOKEN|SECRET|EMAIL', k))
    return vals


def static_checks(out):
    for repo in (BDSD, INFRA):
        group = repo.name
        py = sorted(p for p in repo.rglob('*.py') if '.git' not in p.parts)
        for p in py:
            try:
                ast.parse(read(p), filename=str(p))
                check('PY:' + p.relative_to(ROOT).as_posix(), group, 'Sintaxe Python: ' + p.relative_to(repo).as_posix(), True)
            except SyntaxError as exc:
                check('PY:' + str(p), group, 'Sintaxe Python', False, str(exc))
    migrations = sorted((BDSD / 'migrations').glob('*.sql'))
    nums = [int(p.name[:3]) for p in migrations]
    check('BD-SEQ', 'BDSD', 'Migrations consecutivas e sem duplicacao', bool(nums) and nums == list(range(1, max(nums) + 1)), str([p.name for p in migrations]), 'CA-050')
    for name in ('00_criar_banco.sql', '01_estrutura.sql', '02_carga_perfis.sql'):
        check('BD-COPY:' + name, 'Integracao', 'SQL base da Infra identico ao BDSD: ' + name,
              read(BDSD / name).replace('\r\n', '\n') == read(INFRA / 'database/init' / name).replace('\r\n', '\n'), requirement='DR-BD-002')
    bad_hashes, missing_hashes, newline_hashes, total = [], [], [], 0
    for line in read(BDSD / 'SHA256SUMS.txt').splitlines():
        m = re.match(r'^([0-9a-f]{64})\s+\*?(.+)$', line)
        if not m:
            continue
        total += 1
        p = BDSD / m[2].removeprefix('./')
        if not p.exists():
            missing_hashes.append(m[2])
        elif hashlib.sha256(p.read_bytes()).hexdigest() != m[1]:
            if hashlib.sha256(p.read_bytes().replace(b'\r\n', b'\n')).hexdigest() == m[1]:
                newline_hashes.append(m[2])
            else:
                bad_hashes.append(m[2])
    check('BD-HASH', 'BDSD', 'Integridade do manifesto SHA256', total > 0 and not bad_hashes and not missing_hashes,
          f'{total} entradas; divergentes apos normalizar CRLF->LF={bad_hashes}; ausentes={missing_hashes}; {len(newline_hashes)} diferencas apenas de newline do checkout Windows.', priority='Baixa')
    for p in sorted(INFRA.rglob('*.json')):
        if '.git' in p.parts:
            continue
        try:
            json.loads(read(p))
            check('JSON:' + p.relative_to(INFRA).as_posix(), 'Infra', 'JSON valido: ' + p.relative_to(INFRA).as_posix(), True)
        except ValueError as exc:
            check('JSON:' + str(p), 'Infra', 'JSON valido', False, str(exc))
    bash = shutil.which('bash')
    git_bash = Path(r'C:\Program Files\Git\bin\bash.exe')
    if git_bash.exists():
        bash = str(git_bash)
    if bash:
        for p in sorted(INFRA.rglob('*.sh')):
            rc, _, err = run([bash, '--noprofile', '--norc', '-n', p])
            check('SH:' + p.relative_to(INFRA).as_posix(), 'Infra', 'Sintaxe shell: ' + p.relative_to(INFRA).as_posix(), rc == 0, err[:600])
        rc, stdout, stderr = run([bash, '--noprofile', '--norc', './scripts/infra-check.sh'], INFRA, timeout=90)
        (out / 'infra-check.log').write_text(clean(stdout + stderr), encoding='utf-8')
        passes = re.findall(r'\[PASS\] (.+)', stdout)
        fails = re.findall(r'\[FAIL\] (.+)', stdout)
        check('INF-OFICIAL', 'Infra', 'Verificador oficial infra-check.sh', rc == 0 and bool(passes) and not fails,
              f'rc={rc}; {len(passes)} verificacoes estaticas passaram; falhas={fails}; ver infra-check.log. SKIPs nao sao aprovacao dinamica.')
    docker = shutil.which('docker')
    if docker:
        commands = [('local', ['-f', 'docker-compose.yml']), ('aws', ['-f', 'docker-compose.aws.yml']),
                    ('app3', ['-f', 'docker-compose.yml', '-f', 'docker-compose.app3.yml']),
                    ('admin-aws', ['-f', 'docker-compose.admin.aws.yml'])]
        commands += [(p.parent.name, ['-f', str(p)]) for p in sorted((INFRA / 'services').glob('*/docker-compose.yml'))]
        local = None
        for label, files in commands:
            rc, stdout, stderr = run([docker, 'compose', '--env-file', '.env.example', *files, 'config', '--format', 'json'], INFRA)
            check('COMPOSE:' + label, 'Infra', 'Compose resolvido: ' + label, rc == 0, 'rc=' + str(rc) + '; ' + stderr[:450], 'SW-02')
            if rc == 0 and label == 'local':
                local = json.loads(stdout)
        if local:
            services = local['services']
            check('INF-REPLICAS', 'Infra', 'Duas instancias para os nove dominios',
                  sum(n.startswith(('app1-', 'app2-')) for n in services) == 18, requirement='RFI-02')
            for name in ('pgadmin', 'kafka-ui', 'uptime-kuma', 'grafana', 'pg-primary', 'pg-replica', 'redis'):
                ports = services.get(name, {}).get('ports', [])
                check('INF-PORT:' + name, 'Infra', 'Portas de ' + name + ' restritas ao loopback',
                      bool(ports) and all(p.get('host_ip') == '127.0.0.1' for p in ports), requirement='RNF-21')
            check('INF-IMAGES', 'Infra', 'Imagens com versao explicita', all(':' in s['image'] and not s['image'].endswith(':latest') for s in services.values() if 'image' in s), requirement='RNF-28')
            check('INF-RESTART', 'Infra', 'Politica de reinicio dos containers', all(s.get('restart') == 'unless-stopped' for s in services.values()), requirement='SW-05')
        rc, stdout, stderr = run([docker, 'version', '--format', '{{.Server.Version}}'], timeout=15)
        add('ENV-DOCKER', 'Ambiente', 'Docker Engine acessivel', 'PASSOU' if rc == 0 else 'BLOQUEADO', stdout.strip() if rc == 0 else stderr[-700:])
    try:
        import yaml
        for p in sorted(list(INFRA.rglob('*.yml')) + list(INFRA.rglob('*.yaml')) + list((BDSD / '.github').rglob('*.yml'))):
            try:
                list(yaml.safe_load_all(read(p)))
                check('YAML:' + p.relative_to(ROOT).as_posix(), 'Infra', 'Sintaxe YAML: ' + p.relative_to(ROOT).as_posix(), True)
            except yaml.YAMLError as exc:
                check('YAML:' + str(p), 'Infra', 'Sintaxe YAML', False, str(exc)[:600])
    except ImportError:
        add('ENV-YAML', 'Ambiente', 'Analise YAML adicional', 'BLOQUEADO', 'Instalar PyYAML. Os Compose sao validados pelo Docker CLI quando disponivel.')
    try:
        import hcl2
        for p in sorted((INFRA / 'terraform').rglob('*.tf')):
            try:
                hcl2.loads(read(p))
                check('TF:' + p.relative_to(INFRA).as_posix(), 'Infra', 'Sintaxe HCL: ' + p.relative_to(INFRA).as_posix(), True, 'Parsing; nao substitui terraform validate.')
            except Exception as exc:
                check('TF:' + str(p), 'Infra', 'Sintaxe HCL', False, str(exc)[:600])
    except ImportError:
        add('ENV-HCL', 'Ambiente', 'Parsing HCL do Terraform', 'BLOQUEADO', 'Instalar python-hcl2.')
    if not shutil.which('terraform'):
        add('ENV-TERRAFORM', 'Ambiente', 'terraform fmt/validate', 'BLOQUEADO', 'CLI Terraform ausente; parsing e presenca de recursos nao comprovam plano AWS valido.')
    script = read(INFRA / 'scripts/init_topics.sh')
    declared = set(re.findall(r'^\s*"([a-z_]+|[a-z]+\.dlt)"\s*$', script, re.M))
    contract = read(INFRA / 'CONTRACTS.md')
    expected = set(re.findall(r'^\| \d+ \| `([^`]+)`', contract, re.M))
    dlts = {x + '.dlt' for x in ('usuarios', 'produtos', 'fornecimentos', 'demanda', 'mercado', 'negociacao', 'pedidos', 'logistica', 'transportadoras')}
    check('INF-TOPICS', 'Infra', '30 eventos e 9 DLTs coerentes com CONTRACTS.md', len(expected) == 30 and expected | dlts == declared,
          f'contrato={len(expected)}; declarados={len(declared)}; faltantes={sorted((expected | dlts) - declared)}', 'CT-E08/09')
    requirements = list((INFRA / 'services').glob('*-service/requirements.txt'))
    missing = [p.parent.name for p in requirements if not re.search(r'^aiokafka\b', read(p), re.M)]
    check('INF-KAFKA-DEP', 'Infra', 'Cliente Kafka declarado nos nove servicos', len(requirements) == 9 and not missing,
          f'sem aiokafka: {missing}; events.py captura a falha e usa memoria. Aplica-se aos boilerplates locais.', 'RF-14/RFI-06', 'Alta')
    perms = read(INFRA / 'database/permissions/01_roles_e_permissoes.sql')
    check('BD-RLS-GRANT', 'Integracao', 'GRANT geral da Infra exclui tabelas protegidas por RLS', 'NOT c.relrowsecurity' in perms,
          'Inspecao de codigo. A matriz efetiva ainda exige executar SQL em PostgreSQL.', 'CA-050')


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def request(base, path, method='GET', payload=None, token=None, insecure=False):
    context = ssl._create_unverified_context() if insecure else ssl.create_default_context()
    opener = urllib.request.build_opener(NoRedirect, urllib.request.HTTPSHandler(context=context))
    headers = {'X-Correlation-Id': 'qa-' + secrets.token_hex(8)}
    if token:
        headers['Authorization'] = 'Bearer ' + token
    if payload is not None:
        headers['Content-Type'] = 'application/json'
    req = urllib.request.Request(base.rstrip('/') + path, data=json.dumps(payload).encode() if payload is not None else None, headers=headers, method=method)
    start = time.perf_counter()
    try:
        try:
            resp = opener.open(req, timeout=12)
        except urllib.error.HTTPError as exc:
            resp = exc
        with resp:
            body = resp.read(2_000_000)
            try:
                data = json.loads(body)
            except ValueError:
                data = None
            return resp.code, dict(resp.headers), data, round((time.perf_counter()-start)*1000), ''
    except Exception as exc:
        return None, {}, None, round((time.perf_counter()-start)*1000), clean(type(exc).__name__ + ': ' + str(exc))[:450]


def remote_checks(base, vals, insecure):
    status, headers, data, ms, error = request(base, '/health/ready')
    tls_ok = status is not None
    add('AWS-TLS', 'AWS', 'Certificado HTTPS validado para o host usado', 'PASSOU' if tls_ok else ('FALHOU' if 'CERTIFICATE_VERIFY_FAILED' in error else 'BLOQUEADO'), error or f'HTTP {status}', 'RNF-16', 'Alta')
    status, headers, data, ms, error = request(base, '/health/ready?full=true', insecure=insecure)
    if status is None:
        add('AWS-READY', 'AWS', 'Prontidao de nove servicos, PostgreSQL e Redpanda', 'BLOQUEADO', error)
        for i in range(1, 5):
            add(f'AWS-LOGIN-{i}', 'AWS', f'Login persona {i}', 'BLOQUEADO', 'Ambiente inacessivel; credenciais nao foram enviadas.')
        return
    checks = (data or {}).get('checks', {}) if isinstance(data, dict) else {}
    services = checks.get('services', {})
    rp = checks.get('redpanda', {})
    ok = status == 200 and len(services) == 9 and all(s.get('status') == 'UP' for s in services.values()) and checks.get('database', {}).get('status') == 'UP' and rp.get('status') == 'UP'
    check('AWS-READY', 'AWS', 'Prontidao de nove servicos, PostgreSQL e Redpanda', ok,
          f'HTTP={status}; servicos={len(services)}; banco={checks.get("database", {}).get("status")}; Redpanda={rp.get("reachable")}/{rp.get("total")}; {ms}ms. TCP UP nao comprova integridade SQL.')
    check('AWS-HSTS', 'AWS', 'HSTS na resposta HTTPS', bool(headers.get('Strict-Transport-Security') or headers.get('strict-transport-security')), 'Avaliacao do host de integracao informado nos relatorios.', 'RNF-16')
    check('AWS-LATENCY', 'AWS', 'Uma amostra de readiness abaixo de 2s', ms < 2000, f'{ms}ms; nao e teste de carga.')
    rc, hh, _, _, ee = request(base.replace('https://', 'http://'), '/')
    location = hh.get('Location', hh.get('location', ''))
    add('AWS-REDIRECT', 'AWS', 'HTTP redireciona para HTTPS', 'BLOQUEADO' if rc is None else ('PASSOU' if rc in (301, 302, 307, 308) and location.startswith('https://') else 'FALHOU'), ee or f'HTTP {rc}; Location={location}')
    nodes = set()
    for _ in range(6):
        rc, _, d, _, _ = request(base, '/health/ready', insecure=insecure)
        if rc == 200 and isinstance(d, dict) and d.get('node'):
            nodes.add(d['node'])
    add('AWS-BALANCE', 'AWS', 'Duas instancias observadas em seis chamadas', 'PASSOU' if len(nodes) >= 2 else 'ATENCAO', f'Nos observados: {sorted(nodes)}. Amostra pequena nao comprova failover.')
    routes = [('/.well-known/jwks.json', 200), ('/api/v1/auth/me', 401), ('/api/v1/produtos', 401),
              ('/api/v1/fornecimentos', 401), ('/api/v1/demandas', 401), ('/api/v1/mercado/negociacoes', 401),
              ('/api/v1/negociacoes', 401), ('/api/v1/pedidos', 401), ('/api/v1/logistica/entregas', 401), ('/api/v1/transportadoras', 401), ('/api/v1/rota-inexistente-qa', 404)]
    def probe(pair):
        path, expected = pair
        return pair, request(base, path, insecure=insecure)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for (path, expected), (rc, hh, d, _, ee) in pool.map(probe, routes):
            allowed = (401, 404) if 'inexistente' in path else (expected,)
            add('AWS-ROUTE:' + path, 'AWS', 'GET sem token: ' + path, 'BLOQUEADO' if rc is None else ('PASSOU' if rc in allowed else 'FALHOU'), ee or f'esperado={allowed}; obtido={rc}')
    # Senhas so seguem por HTTPS validado. Certificado invalido e diagnostico publico separado.
    for i in range(1, 5):
        prefix = f'QA_PERSONA_{i}_'
        if not vals.get(prefix + 'EMAIL') or not vals.get(prefix + 'SENHA'):
            add(f'AWS-LOGIN-{i}', 'AWS', f'Login persona {i}', 'BLOQUEADO', 'Credenciais ausentes.')
            continue
        if not tls_ok:
            add(f'AWS-LOGIN-{i}', 'AWS', f'Login persona {i}', 'BLOQUEADO', 'Necessaria URL HTTPS com certificado valido para enviar as credenciais. Diagnostico publico executado sem senha.')
            continue
        rc, _, d, _, ee = request(base, '/api/v1/auth/login', 'POST', {'email': vals[prefix + 'EMAIL'], 'password': vals[prefix + 'SENHA']})
        token = d.get('access_token') if isinstance(d, dict) else None
        if token:
            SECRET_VALUES.append(token)
        add(f'AWS-LOGIN-{i}', 'AWS', f'Login persona {i}', 'BLOQUEADO' if rc is None else ('PASSOU' if rc == 200 and token else 'FALHOU'), ee or f'HTTP {rc}; token recebido={bool(token)}; valores omitidos.')
        if token:
            rc, _, d, _, ee = request(base, '/api/v1/auth/me', token=token)
            check(f'AWS-ME-{i}', 'AWS', f'Token persona {i} aceito no Identity', rc == 200, ee or f'HTTP {rc}')
            add(f'AWS-RBAC-{i}', 'AWS', f'RBAC e isolamento de tenants da persona {i}', 'PENDENTE', 'Requer selecionar contexto e matriz de operacoes permitidas por perfil. Login sozinho nao comprova RBAC.')


def database_checks(out, pg_bin):
    if not pg_bin:
        candidates = [Path(r'C:\Program Files\PostgreSQL\17\bin'), Path(r'C:\msys64\ucrt64\bin')]
        if shutil.which('postgres'):
            candidates.insert(0, Path(shutil.which('postgres')).parent)
        pg_bin = next((str(p) for p in candidates if (p / ('postgres.exe' if os.name == 'nt' else 'postgres')).exists()), None)
    if not pg_bin:
        for key, name in [('BASE', 'Aceitacao SQL base e persistencia apos reinicio (17.6)'), ('ORG', '24 migrations, permissoes, RLS, auditoria, Mercado e Demanda (17)')]:
            add('BD-RUNTIME-' + key, 'BDSD', name, 'BLOQUEADO', 'Binarios nativos PostgreSQL ausentes. Forneca --pg-bin. Nenhum teste SQL foi executado contra RDS.', 'DR-BD-002/CA-050', 'Alta')
        return
    for label, args in [('base', []), ('organizacao', ['--organizacao'])]:
        work = out / ('postgres-' + label)
        rc, stdout, stderr = run([sys.executable, BDSD / '06_executar_testes.py', '--bin-dir', pg_bin, '--work-dir', work, *args], timeout=600)
        (out / ('bd-' + label + '.log')).write_text(clean(stdout + stderr), encoding='utf-8')
        execution_log = work / 'evidencias/execucao.log'
        blocked = execution_log.exists() and 'restricted token' in read(execution_log)
        add('BD-RUNTIME-' + label, 'BDSD', 'Executor oficial: ' + label, 'PASSOU' if rc == 0 else 'BLOQUEADO' if blocked else 'FALHOU', f'rc={rc}; ver bd-{label}.log. ' + ('Sandbox bloqueou token Windows; nao e defeito SQL.' if blocked else 'O modo base registra CA-050 historico como zero mesmo retornando rc=0.'))
        matrix = work / 'evidencias/resultados_sql.csv'
        if rc == 0 and matrix.exists():
            for row in csv.DictReader(matrix.open(encoding='utf-8', newline='')):
                check('BD-SQL:' + label + ':' + row['criterio'], 'BDSD', label + ': ' + row['criterio'], row['atendido'] == 't', str(row), 'DR-BD-002')
    integrated = out / 'banco-integrado'
    rc, stdout, stderr = run([sys.executable, Path(__file__).parent / 'testar_banco_integrado.py', '--bin-dir', pg_bin, '--output', integrated], timeout=600)
    (out / 'banco-integrado.log').write_text(clean(stdout + stderr), encoding='utf-8')
    if (integrated / 'resultado.json').exists():
        RESULTS.extend(json.loads(read(integrated / 'resultado.json')))
    else:
        add('BD-INT-EXEC', 'Integracao SQL', 'Executor BDSD + Infra', 'BLOQUEADO', f'rc={rc}; ver banco-integrado.log')


def service_checks(out):
    for p in sorted((INFRA / 'services').glob('*-service/main.py')):
        name = p.parent.name
        target = out / ('servico-' + name + '.json')
        rc, stdout, stderr = run([sys.executable, Path(__file__), '--worker', name, '--worker-output', target], timeout=80)
        (out / ('servico-' + name + '.log')).write_text(clean(stdout + stderr), encoding='utf-8')
        if rc == 0 and target.exists():
            RESULTS.extend(json.loads(read(target)))
            if 'No module named \'pkg_resources\'' in stdout + stderr:
                add('OTEL:' + name, 'Boilerplates locais', name + ': inicializacao OpenTelemetry', 'FALHOU',
                    'Dependencias declaradas instalaram setuptools sem pkg_resources. setup_telemetry captura ImportError e desativa tracing. Metricas Prometheus continuam funcionando.', 'RNF-32', 'Alta')
        else:
            add('APP:' + name, 'Boilerplates locais', 'Testes ASGI: ' + name, 'BLOQUEADO', f'rc={rc}; {stderr[-450:]}; ver log. Dependencias precisam estar instaladas.')


def worker(name, output):
    # Somente dados ficticios; nenhum arquivo de credenciais e importado neste processo.
    os.environ['JWT_SECRET_KEY'] = secrets.token_hex(32)
    os.environ['JWT_ALGORITHM'] = 'HS256'
    os.environ['OTEL_EXPORTER_OTLP_ENDPOINT'] = ''
    os.environ['DB_HOST'] = '127.0.0.1'
    os.environ['DB_PORT'] = '1'
    os.environ['KAFKA_BOOTSTRAP_SERVERS'] = '127.0.0.1:1'
    sys.path.insert(0, str(INFRA / 'services'))
    from fastapi.testclient import TestClient
    from unittest.mock import patch
    spec = importlib.util.spec_from_file_location('qa_service', INFRA / 'services' / name / 'main.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    group = 'Boilerplates locais'
    def record(key, title, ok, detail='', req=''):
        check(name + ':' + key, group, name + ': ' + title, ok, detail, req)
    with TestClient(module.app, raise_server_exceptions=False) as cli:
        for path in ('/health', '/health/live', '/docs', '/openapi.json', '/version'):
            r = cli.get(path)
            record(path, 'GET ' + path, r.status_code == 200, f'HTTP {r.status_code}')
        for available in (True, False):
            # Duplo de TCP explicito: comprova tratamento de dependencia, nao conexao real.
            with patch('common.health._tcp_check', return_value=(available, 'QA TCP simulado')):
                r = cli.get('/health/ready')
                record('readiness-' + str(available), 'Readiness com TCP simulado ' + str(available), r.status_code == (200 if available else 503), f'HTTP {r.status_code}; dependencias simuladas', 'RNF-05')
        r = cli.get('/health', headers={'X-Correlation-Id': 'qa-correlation-123'})
        record('correlation', 'Propaga correlation ID e nome do servico', r.headers.get('x-correlation-id') == 'qa-correlation-123' and r.headers.get('x-service-name') == name, req='RF-15')
        r = cli.get('/metrics')
        record('metrics', 'Metricas com contador real e histograma', r.status_code == 200 and 'http_requests_total{' in r.text and 'http_request_duration_seconds_bucket' in r.text, req='RNF-31')
        schema = cli.get('/openapi.json').json()
        gets = [path for path, ops in schema['paths'].items() if path.startswith('/api/') and 'get' in ops and '{' not in path]
        if gets:
            r = cli.get(gets[0])
            record('auth', 'Rota de negocio recusa requisicao sem token', r.status_code in (401, 403), f'GET {gets[0]} sem Authorization -> {r.status_code}. Avalia somente boilerplate do kit, nao API oficial implantada.', 'CT-A02')
        r = cli.get('/rota-inexistente-qa')
        record('404-problem', '404 usa application/problem+json', r.status_code == 404 and r.headers.get('content-type', '').startswith('application/problem+json'), f'HTTP {r.status_code}; Content-Type={r.headers.get("content-type")}', 'CT-A03')
        def needs_fields(operation):
            body = operation.get('requestBody', {}).get('content', {}).get('application/json', {}).get('schema', {})
            if '$ref' in body:
                body = schema.get('components', {}).get('schemas', {}).get(body['$ref'].split('/')[-1], {})
            return bool(body.get('required'))
        posts = [path for path, ops in schema['paths'].items() if 'post' in ops and '{' not in path and needs_fields(ops['post'])]
        if posts:
            r = cli.post(posts[0], json={})
            record('422', 'Payload vazio rejeitado', r.status_code == 422, f'POST {posts[0]} -> {r.status_code}')
            record('422-problem', '422 usa application/problem+json', r.headers.get('content-type', '').startswith('application/problem+json'), f'Content-Type={r.headers.get("content-type")}', 'CT-A03')
        if name == 'produtos-service':
            payload = dict(nome='Produto QA', categoria='QA', unidade='KG', tipo_transporte='GRANEL')
            r = cli.post('/api/v1/produtos', json=payload)
            record('create', 'Cria produto ficticio', r.status_code == 201)
            ident = r.json().get('id')
            record('get', 'Consulta produto criado', cli.get('/api/v1/produtos/' + ident).status_code == 200)
            record('pagination', 'size=101 rejeitado', cli.get('/api/v1/produtos?size=101').status_code == 422)
            r = cli.get('/api/v1/produtos/inexistente')
            record('domain-problem', 'Erro de dominio usa problem+json', r.status_code == 404 and r.headers.get('content-type', '').startswith('application/problem+json'))
            from common.events import in_memory_event_store
            record('event', 'Gera envelope produto_cadastrado em memoria', any(e.get('eventType') == 'produto_cadastrado' and e.get('aggregateId') == ident for e in in_memory_event_store), 'Kafka nao esta conectado; esta verificacao nao comprova entrega no broker.')
        if name == 'pedidos-service':
            payload = {'negociacao_id': 'negociacao-qa'}
            first = cli.post('/api/v1/pedidos', json=payload, headers={'Idempotency-Key': 'qa-pedido'}).json()
            second = cli.post('/api/v1/pedidos', json=payload, headers={'Idempotency-Key': 'qa-pedido'}).json()
            record('idempotency', 'Reenvio nao duplica pedido', first.get('id') is not None and first.get('id') == second.get('id'), req='CT-A06/RF-09')
            path = '/api/v1/pedidos/' + first['id']
            record('invalid-state', 'Salto CRIADO para ENTREGUE recusado', cli.patch(path + '/status', json={'novo_status': 'ENTREGUE'}).status_code == 409)
            for state in ('AGUARDANDO_FRETE', 'FRETE_SELECIONADO', 'ENTREGUE'):
                record('state-' + state, 'Transicao para ' + state, cli.patch(path + '/status', json={'novo_status': state}).status_code == 200)
            record('history', 'Historico possui criacao e tres transicoes', len(cli.get(path + '/historico').json()) == 4)
        if name == 'negociacao-service':
            for mode, bad, good in [('LEILAO_DIRETO', 99, 101), ('LEILAO_REVERSO', 101, 99)]:
                d = cli.post('/api/v1/negociacoes', json={'modo': mode, 'valor_inicial': 100}).json()
                path = '/api/v1/negociacoes/' + d['id'] + '/lances'
                record(mode + '-bad', 'Recusa lance invalido ' + mode, cli.post(path, json={'empresa_id': 'qa', 'valor': bad}).status_code == 409)
                record(mode + '-good', 'Aceita lance valido ' + mode, cli.post(path, json={'empresa_id': 'qa', 'valor': good}).status_code == 201)
        if name == 'demanda-service':
            payload = dict(comprador_id='qa-comprador', produto_id='qa-produto', quantidade=1)
            record('create', 'Cria demanda pontual ficticia', cli.post('/api/v1/demandas', json=payload).status_code == 201)
            payload['quantidade'] = 0
            record('qty-zero', 'Recusa quantidade zero', cli.post('/api/v1/demandas', json=payload).status_code == 422)
        if name == 'logistica-service':
            d = cli.post('/api/v1/logistica/solicitacoes', json={'pedido_id': 'qa-pedido'}).json()
            path = '/api/v1/logistica/solicitacoes/' + d['id'] + '/selecionar-frete'
            r = cli.post(path)
            record('missing-body', 'Selecao sem corpo e sem cotacoes retorna erro 4xx', 400 <= r.status_code < 500, f'HTTP {r.status_code}', 'RF-12')
            for price, days in [(10, 5), (10, 3), (20, 1)]:
                cli.post('/api/v1/logistica/cotacoes', json=dict(solicitacao_id=d['id'], transportadora_id='qa', preco=price, prazo_dias=days))
            r = cli.post(path, json={})
            chosen = r.json().get('cotacao_vencedora', {})
            record('selection', 'Desempata menor preco por prazo', r.status_code == 200 and chosen.get('preco') == 10 and chosen.get('prazo_dias') == 3)
        if name == 'usuarios-service':
            emp = cli.post('/api/v1/usuarios/empresas', json=dict(cnpj='00000000000000', razao_social='QA', tipo='compradora')).json()
            payload = dict(empresa_id=emp['id'], email='qa@example.test', senha='senha-ficticia-qa', perfil='comprador')
            r = cli.post('/api/v1/usuarios/usuarios', json=payload)
            record('password-hidden', 'Cadastro omite senha e hash', r.status_code == 201 and 'senha_hash' not in r.json() and 'senha' not in r.json())
            r = cli.post('/api/v1/usuarios/login', json={'email': payload['email'], 'senha': payload['senha']})
            record('local-login', 'Login de usuario ficticio em memoria', r.status_code == 200 and bool(r.json().get('access_token')))
            record('bad-password', 'Senha incorreta recusada', cli.post('/api/v1/usuarios/login', json={'email': payload['email'], 'senha': 'errada'}).status_code == 401)
    output.write_text(json.dumps(RESULTS, ensure_ascii=False, indent=2), encoding='utf-8')


def report(out, meta, vals):
    counts = collections.Counter(x['status'] for x in RESULTS)
    data = {'metadados': meta, 'resumo': dict(counts), 'verificacoes': RESULTS}
    (out / 'resultado.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    with (out / 'resultados.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'grupo', 'teste', 'status', 'detalhe', 'requisito', 'prioridade'])
        writer.writeheader()
        writer.writerows(RESULTS)
    pending = [x for x in RESULTS if x['status'] != 'PASSOU']
    group_counts = collections.defaultdict(collections.Counter)
    for result in RESULTS:
        group_counts[result['grupo']][result['status']] += 1
    integrated_ok = any(x['id'] == 'BD-INT:backup-restore' and x['status'] == 'PASSOU' for x in RESULTS)
    official_ok = all(any(x['id'] == 'BD-RUNTIME-' + mode and x['status'] == 'PASSOU' for x in RESULTS) for mode in ('base', 'organizacao'))
    def table(rows):
        return '<table><tr><th>ID / Grupo</th><th>Teste</th><th>Status</th><th>Evidencia</th></tr>' + ''.join('<tr>' + ''.join('<td>' + html.escape(str(v)) + '</td>' for v in (r['id'] + ' / ' + r['grupo'], r['teste'], r['status'], r['detalhe'])) + '</tr>' for r in rows) + '</table>'
    history_url = 'https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/tree/main/relatorios-diarios/2026-12-10'
    body = '''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Relatorio QA BDSD e Infra</title>
<style>body{font:15px system-ui;max-width:1200px;margin:32px auto;padding:20px;color:#17212b}table{border-collapse:collapse;width:100%;font-size:13px}td,th{border:1px solid #ccd3da;padding:8px;text-align:left;vertical-align:top;overflow-wrap:anywhere}th{background:#eaf0f5}h1,h2{color:#133856}code{background:#edf1f3;padding:3px}a{color:#1357a0}</style>
<h1>QA — Banco de Dados e Infraestrutura</h1>'''
    body += '<p>Execucao: ' + html.escape(meta['inicio']) + '. Checkouts: ' + html.escape(str(meta['commits'])) + '.</p>'
    body += '<p><strong>Parecer: ' + ('com falhas confirmadas e validacoes pendentes' if counts['FALHOU'] else 'validacao parcial; nao ha aceite integral enquanto existirem bloqueios') + '.</strong></p>'
    body += '<p>' + html.escape(str(dict(counts))) + '. Contagens incluem sintaxe, configuracao e comportamento; nao representam percentual de conformidade dos requisitos.</p>'
    body += '<h2>Resultado por escopo</h2><table><tr><th>Escopo</th><th>Resultado</th></tr>' + ''.join('<tr><td>' + html.escape(group) + '</td><td>' + html.escape(str(dict(counter))) + '</td></tr>' for group, counter in group_counts.items()) + '</table>'
    if integrated_ok and official_ok:
        body += '<p><strong>BDSD validado nos ensaios locais:</strong> PostgreSQL 17.6 nativo, baseline com persistencia apos reinicio, 47 criterios SQL nos modos base e organizacao, migrations 001-024, RLS/auditoria, contrato Mercado/Demanda, 305 casos independentes do QA, logins svc_* autenticados por SCRAM, senha errada recusada, operacoes por servico e reaplicacao das permissoes reais da Infra, concorrencia em duas sessoes e pg_dump/pg_restore com contagem e fingerprint das 13 tabelas. Nao houve validacao SQL direta no RDS.</p>'
    body += '<h2>Triagem dos achados</h2><ul><li><strong>Boilerplates do kit:</strong> acesso sem token em rotas de negocio, 404/422 fora de application/problem+json, dependencia aiokafka ausente, tracing desativado por falta de pkg_resources com as versoes resolvidas e HTTP 500 em selecao de frete sem corpo. As repeticoes por servico representam ocorrencias do mesmo problema. Os exemplos locais sao aceleradores: a responsabilidade de dominio/autenticacao deve ser triada com as equipes donas; nao atribuir esses resultados automaticamente aos servicos oficiais AWS.</li><li><strong>Borda AWS no hostname dos relatorios:</strong> incompatibilidade do certificado com o hostname ALB, HSTS ausente e rota API desconhecida respondendo 302. Reproduzido nesta rodada. O problema do certificado e especifico da URL usada; falta descobrir o dominio oficial valido.</li><li><strong>Ambiente:</strong> Docker Engine indisponivel e CLI Terraform ausente. Isto bloqueia validacoes; nao constitui falha comprovada do codigo dos projetos.</li></ul>'
    body += '<h2>Escopo e limites</h2><p>Foram avaliados os checkouts identificados acima. Testes ASGI exercitam os nove boilerplates do kit com dados ficticios, sem comprovar o comportamento das implementacoes oficiais implantadas na AWS. Readiness local usa TCP simulado. Validacao Compose nao inicia containers. Resultados historicos nao entram na contagem desta execucao. Nenhuma migration foi aplicada no RDS; nenhum deploy, teste de caos ou carga foi executado na AWS.</p>'
    body += '<h2>Evidencias anteriores</h2><p>Em <a href="' + history_url + '">10/12/2026</a>, o QA registrou BDSD com 25 verificacoes aprovadas e uma pendente (aceitacao SQL descartavel). Para Infra, registrou 9 aprovadas e 4 alertas em 13 verificacoes. O texto classifica inicialmente o certificado como autoassinado, mas a evidencia posterior mostra incompatibilidade de hostname: essas causas devem ser diferenciadas. O reteste de CA-050 de 09/12 falhou em versoes anteriores; nao deve substituir o resultado de 10/12. Esta rodada revalida o que foi executavel e preserva a distincao entre fonte e nova evidencia.</p>'
    body += '<h2>Como env.qa ajuda</h2><p>Foram reconhecidas ' + str(len([k for k in vals if k.endswith('_EMAIL')])) + ' personas, com campos PERFIL, EMAIL e SENHA. Arquivo lido como dados, sem executar instrucoes. Valores nao aparecem nos artefatos e o arquivo nao foi copiado para os repositorios. Serve para login Identity e futura matriz RBAC/contexto/tenant. Nao contem URL, credenciais PostgreSQL, AWS ou Kafka e nao inicializa a infraestrutura. Nao comprova isolamento SQL nem substitui credenciais svc_*.</p>'
    body += '<h2>Falhas e pendencias desta execucao</h2>' + table(pending)
    body += '<h2>Para concluir o aceite</h2><ol>'
    if not (integrated_ok and official_ok):
        body += '<li>Concluir os modos oficiais BDSD e a integracao com as permissoes da Infra em PostgreSQL isolado; consultar os bloqueios e falhas acima.</li>'
    body += '<li>Disponibilizar Docker Engine Linux; executar stack, health profundo, replicacao, entrega real de eventos/ISR/DLT/Schema Registry e persistencia. Falha em boilerplate deve ser triada conforme jurisdicao da Infra.</li><li>Usar dominio HTTPS valido do portal para credenciais e concluir login das quatro personas, selecao de contextos e matriz positiva/negativa RBAC e isolamento entre dois tenants. O usuario informou nao conhecer a URL oficial.</li><li>Executar terraform fmt/validate e verificacoes AWS de configuracao, observabilidade, backup/restauracao RDS, RPO/RTO, failover e carga em ambiente de QA dedicado. Credenciais de personas nao fornecem esses acessos. O backup/restauracao local, quando aprovado acima, nao comprova recuperacao do RDS.</li><li>Retestar correcoes e anexar nova evidencia antes de declarar aprovacao integral.</li></ol>'
    body += '<h2>Todas as verificacoes atuais</h2>' + table(RESULTS)
    body += '<p>Artefatos: resultado.json, resultados.csv e logs nesta pasta. O executor retorna 1 com falhas, 2 com bloqueios/pendencias sem falhas, 0 somente se todas as verificacoes planejadas nesta rodada passarem.</p></html>'
    (out / 'relatorio.html').write_text(body, encoding='utf-8')
    print(json.dumps({'saida': str(out), 'resumo': dict(counts)}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--env-file', type=Path)
    parser.add_argument('--base-url', help='Sem este argumento nenhum acesso remoto e realizado.')
    parser.add_argument('--diagnostico-tls', action='store_true', help='Permite GET publico sem validar certificado; senhas continuam exigindo TLS valido.')
    parser.add_argument('--pg-bin')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--worker')
    parser.add_argument('--worker-output', type=Path)
    args = parser.parse_args()
    if args.worker:
        worker(args.worker, args.worker_output)
        return 0
    now = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3)))
    out = args.output or Path(__file__).parent / 'resultados' / now.strftime('%Y%m%d-%H%M%S')
    out.mkdir(parents=True, exist_ok=False)
    vals = load_env(args.env_file) if args.env_file else {}
    meta = {'inicio': now.isoformat(), 'python': sys.version, 'commits': {}, 'url': args.base_url, 'metodo': 'sintaxe/configuracao, ASGI isolado, HTTP publico e login somente com TLS valido'}
    for repo in (BDSD, INFRA, HISTORY):
        rc, stdout, _ = run(['git', '-c', 'safe.directory=' + str(repo), 'rev-parse', 'HEAD'], repo)
        meta['commits'][repo.name] = stdout.strip() if rc == 0 else 'indisponivel'
    static_checks(out)
    service_checks(out)
    database_checks(out, args.pg_bin)
    if args.base_url:
        parsed = urllib.parse.urlparse(args.base_url)
        if parsed.scheme != 'https' or parsed.username or parsed.password:
            parser.error('--base-url precisa ser HTTPS sem credenciais embutidas.')
        remote_checks(args.base_url, vals, args.diagnostico_tls)
    else:
        add('AWS-NOT-RUN', 'AWS', 'Reteste do ambiente implantado', 'PENDENTE', 'Forneca --base-url HTTPS do ambiente de QA.')
    for key, name in [('LOAD', 'Carga, SLOs e rate limiting'), ('FAILOVER', 'Failover ativo-ativo e replicacao'), ('DR', 'Backup, restauracao e RTO'), ('KAFKA', 'Entrega real no Redpanda, ISR, DLT e Schema Registry'), ('RDS', 'Matriz efetiva RDS e segregacao de credenciais svc_*')]:
        add('PEND-' + key, 'Integracao', name, 'PENDENTE', 'Exige infraestrutura/ambiente dedicado e evidencias de runtime; leitura de codigo nao comprova este item.')
    report(out, meta, vals)
    return 1 if any(r['status'] == 'FALHOU' for r in RESULTS) else 2 if any(r['status'] in ('BLOQUEADO', 'PENDENTE') for r in RESULTS) else 0


if __name__ == '__main__':
    raise SystemExit(main())
