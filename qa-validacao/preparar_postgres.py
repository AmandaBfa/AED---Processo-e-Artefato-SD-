"""Baixa PostgreSQL 17.6 portatil da EDB; extrai somente bin/lib/share nesta pasta."""
import hashlib
import json
from pathlib import Path
import urllib.request
import zipfile

root = Path(__file__).resolve().parent / 'ferramentas'
root.mkdir(exist_ok=True)
url = 'https://get.enterprisedb.com/postgresql/postgresql-17.6-1-windows-x64-binaries.zip'
archive = root / 'postgresql-17.6-1-windows-x64-binaries.zip'
if not archive.exists():
    with urllib.request.urlopen(url, timeout=30) as response, archive.with_suffix('.part').open('wb') as stream:
        expected = int(response.headers.get('Content-Length', 0))
        total = 0
        while chunk := response.read(4 * 1024 * 1024):
            stream.write(chunk)
            total += len(chunk)
            if total % (40 * 1024 * 1024) == 0:
                print(f'{total // 1024 // 1024} MiB baixados', flush=True)
        if expected and total != expected:
            raise RuntimeError('Download incompleto')
    archive.with_suffix('.part').replace(archive)
digest = hashlib.file_digest(archive.open('rb'), 'sha256').hexdigest()
with zipfile.ZipFile(archive) as z:
    for item in z.infolist():
        if item.filename.startswith(('pgsql/bin/', 'pgsql/lib/', 'pgsql/share/')):
            target = (root / item.filename).resolve()
            if not target.is_relative_to(root.resolve()):
                raise RuntimeError('Caminho invalido no ZIP')
            z.extract(item, root)
(root / 'origem-postgres.json').write_text(json.dumps({'url': url, 'sha256_observado': digest,
    'origem': 'https://www.enterprisedb.com/download-postgresql-binaries',
    'nota': 'Checksum observado para rastreabilidade; nao e checksum independente publicado pelo fornecedor.'}, indent=2), encoding='utf-8')
print(root / 'pgsql/bin', flush=True)
