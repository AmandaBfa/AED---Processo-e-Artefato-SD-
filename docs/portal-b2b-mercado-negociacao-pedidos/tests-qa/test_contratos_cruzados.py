"""Contratos de eventos compartilhados entre Mercado, Negociacao e Pedidos.

Para cada evento presente em mais de um servico, valida os exemplos do produtor contra o schema do
consumidor (e vice-versa). Divergencia = quebra de integracao entre servicos distribuidos.
"""
import json
from itertools import permutations

import pytest
from jsonschema import Draft202012Validator, ValidationError

from conftest import REPO

DOCS = REPO / "docs"
SERVICOS = ("mercado", "negociacao", "pedidos")
EVENTOS = sorted({p.name[: -len(".schema.json")] for s in SERVICOS for p in (DOCS / s / "contratos").glob("*.schema.json")})
COMPARTILHADOS = [e for e in EVENTOS if sum((DOCS / s / "contratos" / f"{e}.schema.json").exists() for s in SERVICOS) > 1]


def carregar(servico, evento):
    f = DOCS / servico / "contratos" / f"{evento}.schema.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else None


def exemplos(servico, evento):
    pasta = DOCS / servico / "contratos"
    return {p.name: json.loads(p.read_text(encoding="utf-8")) for p in sorted(pasta.glob(f"{evento}*.exemplo.json"))}


def casos():
    for evento in COMPARTILHADOS:
        for origem, destino in permutations(SERVICOS, 2):
            if carregar(origem, evento) and carregar(destino, evento) and exemplos(origem, evento):
                yield pytest.param(evento, origem, destino, id=f"{evento}:{origem}->{destino}")


@pytest.mark.parametrize("evento,origem,destino", list(casos()))
def test_exemplo_de_um_servico_valida_no_schema_do_outro(evento, origem, destino):
    validador = Draft202012Validator(carregar(destino, evento))
    falhas = []
    for nome, ex in exemplos(origem, evento).items():
        for e in validador.iter_errors(ex):
            falhas.append(f"{nome}: {'/'.join(map(str, e.absolute_path)) or '<raiz>'}: {e.message[:140]}")
    assert not falhas, f"exemplo de {origem} rejeitado pelo schema de {destino}: " + " | ".join(falhas[:4])


@pytest.mark.parametrize("servico", SERVICOS)
def test_exemplos_validam_no_proprio_schema(servico):
    erros = []
    for p in (DOCS / servico / "contratos").glob("*.schema.json"):
        evento = p.name[: -len(".schema.json")]
        v = Draft202012Validator(json.loads(p.read_text(encoding="utf-8")))
        for nome, ex in exemplos(servico, evento).items():
            if list(v.iter_errors(ex)):
                erros.append(nome)
    assert not erros, erros
