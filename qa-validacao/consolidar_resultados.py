"""Consolida o reteste integrado sem repetir os ensaios ja concluidos."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import executar_qa as qa

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--rodada', type=Path, required=True)
parser.add_argument('--integrado', type=Path, required=True)
parser.add_argument('--env-file', type=Path, required=True)
args = parser.parse_args()
original = json.loads(qa.read(args.rodada / 'resultado.json'))
updated = json.loads(qa.read(args.integrado / 'resultado.json'))
if not any(r['id'] == 'BD-INT:stop' and r['status'] == 'PASSOU' for r in updated):
    raise RuntimeError('Reteste integrado nao comprova encerramento do cluster.')
qa.RESULTS.extend(r for r in original['verificacoes'] if r['grupo'] != 'Integracao SQL')
qa.RESULTS.extend(updated)
meta = original['metadados']
for repo in (qa.BDSD, qa.INFRA, qa.HISTORY):
    rc, stdout, stderr = qa.run(['git', '-c', 'safe.directory=' + str(repo), 'rev-parse', 'HEAD'], repo)
    if rc:
        raise RuntimeError('Nao foi possivel identificar o commit de ' + repo.name + ': ' + stderr)
    meta['commits'][repo.name] = stdout.strip()
meta['consolidado_em'] = dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).isoformat()
meta['reteste_integrado'] = str(args.integrado.resolve())
meta['nota_reteste'] = 'Resultados da fixture integrada inicial substituidos pelo reteste, com portal_ddl preparado e banco local portal_b2b_qa para os ensaios que exigem essa guarda. Logs anteriores preservados; scripts dos projetos nao alterados.'
meta['sha256_executores_qa'] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.glob('*.py')}
qa.report(args.rodada, meta, qa.load_env(args.env_file))
