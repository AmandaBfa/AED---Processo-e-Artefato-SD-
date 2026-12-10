"""Resolve checkouts vizinhos ou as copias de repositorios-analisados."""
import os
from pathlib import Path

HISTORY = Path(__file__).resolve().parent.parent
override = os.environ.get('QA_WORKSPACE')
candidates = [Path(override).expanduser()] if override else [HISTORY.parent, HISTORY / 'repositorios-analisados']
ROOT = next((p.resolve() for p in candidates if (p / 'BDSD').is_dir() and (p / 'portal-b2b-kit-infra').is_dir()), None)
if ROOT is None:
    raise RuntimeError('Clone BDSD e portal-b2b-kit-infra ao lado do repositorio QA, ou defina QA_WORKSPACE com a pasta que contem ambos.')
BDSD = ROOT / 'BDSD'
INFRA = ROOT / 'portal-b2b-kit-infra'
