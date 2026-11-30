"""Propriedades das regras puras do leilao (RN-05, RN-11) com entradas aleatorias reprodutiveis."""
import random
import sys
from decimal import Decimal as D, ROUND_HALF_UP

from conftest import SERVICOS

sys.path.insert(0, str(SERVICOS / "negociacao-service"))
from app.dominio import incremento_minimo, participacoes, ratear  # noqa: E402


def lote(rng, n):
    itens = []
    for i in range(n):
        q = D(rng.randint(1, 500)) / 2
        pu = D(rng.randint(1, 100000)) / 100
        itens.append({"fornecimentoId": f"f{i}", "fornecedorId": f"s{i}", "pedidoId": f"p{i}", "quantidade": q,
                      "valorItem": (q * pu).quantize(D("0.01"), ROUND_HALF_UP), "ordem": i + 1})
    return itens


def test_participacoes_somam_1_e_respeitam_piso():
    rng = random.Random(20261130)
    for _ in range(3000):
        valores = [lote(rng, 1)[0]["valorItem"] for _ in range(rng.randint(1, 12))]
        p = participacoes(valores)
        assert sum(p) == D("1.0000"), (valores, p)
        assert all(x >= D("0.0001") for x in p), (valores, p)


def test_rateio_soma_exata_e_nunca_abaixo_do_valor_do_item():
    rng = random.Random(7)
    for _ in range(3000):
        l = lote(rng, rng.randint(1, 8))
        preco = sum(o["valorItem"] for o in l)
        v = preco + D(rng.randint(0, 100000)) / 100
        r = ratear(v, preco, l)
        assert sum(a["valorTotal"] for a in r) == v, (v, preco)
        for o, a in zip(l, r):
            assert a["valorTotal"] >= o["valorItem"], (v, preco, o, a)


def test_incremento_minimo_half_up_e_piso_de_um_centavo():
    rng = random.Random(3)
    for _ in range(3000):
        preco = D(rng.randint(1, 10**8)) / 100
        perc = D(rng.randint(0, 5000)) / 100
        esperado = max(D("0.01"), (preco * perc / 100).quantize(D("0.01"), ROUND_HALF_UP))
        assert incremento_minimo(preco, perc) == esperado
