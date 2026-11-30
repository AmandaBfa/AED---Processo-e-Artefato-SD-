"""Fluxo de deploy: cada workflow deve rodar a suite de testes do servico antes de publicar no ECR/AWS."""
import re

import pytest

from conftest import REPO

WORKFLOWS = sorted((REPO / ".github" / "workflows").glob("deploy-*.yml"))


@pytest.mark.parametrize("wf", WORKFLOWS, ids=lambda p: p.name)
def test_workflow_roda_testes_antes_do_deploy(wf):
    texto = wf.read_text(encoding="utf-8")
    pos_teste = [m.start() for m in re.finditer(r"pytest|compose[^\n]* run [^\n]*\bteste\b|node --test|--target test\b", texto)]
    pos_push = texto.find("docker push")
    assert pos_teste and pos_teste[0] < pos_push, f"{wf.name}: deploy sem etapa de teste antes do push"
