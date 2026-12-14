"""Isolamento entre empresas na AWS (só leitura).

Uma empresa tenta abrir, pelo id, registros que só outra empresa enxerga. O correto é 403 ou 404.
Para o teste valer, a dona precisa conseguir abrir o mesmo registro (200); sem isso, uma rota errada
passaria por bloqueio. Grava em qa-diario/dados-brutos/AAAA-MM-DD/isolamento.json.
"""
import json
import sys
from datetime import datetime

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora, ambiente_do_dia, carregar_personas
from testes_duplicidade import contextos, listar

# nome, grupo, campo do id, rota
RECURSOS = [("demandas", "compra-demanda", "demandaId", "/api/v1/demandas"),
            ("pedidos", "mercado-negociacao-pedidos", "pedidoId", "/api/v1/pedidos"),
            ("negociações", "mercado-negociacao-pedidos", "negociacaoId", "/api/v1/negociacoes"),
            ("negociações do Mercado", "mercado-negociacao-pedidos", "negociacaoId", "/api/v1/mercado/negociacoes"),
            ("entregas", "logistica-transporte", "id", "/api/v1/logistica/entregas"),
            ("solicitações de frete", "logistica-transporte", "id", "/api/v1/logistica/solicitacoes")]
AMOSTRA = 5


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    amb = ambiente_do_dia(dia)
    if not amb["valido"]:
        print("Isolamento não testado:", amb["motivo"])
        return
    erro = None
    tent = {r[0]: {"ok": 0, "mesmo_perfil": 0, "vazou": [], "outros": []} for r in RECURSOS}
    vistos = []
    try:
        with httpx.Client(timeout=25) as cli:
            # 1ª volta: o que cada empresa enxerga e consegue abrir. 2ª volta: cada uma tenta abrir o que é das outras.
            for perfil, empresa, h in contextos(cli, carregar_personas(), com_empresa=True):
                d = {}
                for nome, _, k, rota in RECURSOS:
                    ids = [i[k] for i in listar(cli, rota, h) or []]
                    d[nome] = (set(ids), [i for i in ids[:AMOSTRA] if cli.get(f"{BASE}{rota}/{i}", headers=h).status_code == 200])
                vistos.append((perfil, empresa, d))
            for perfil, empresa, h in contextos(cli, carregar_personas(), com_empresa=True):
                for nome, _, _, rota in RECURSOS:
                    # tudo o que esta empresa enxerga, em qualquer perfil, é dela e não conta
                    meus = set().union(*(d[nome][0] for p, e, d in vistos if e == empresa))
                    alheios = {}
                    for p, e, d in vistos:
                        if e != empresa:
                            for i in d[nome][1]:
                                if i not in meus:
                                    alheios[i] = alheios.get(i, False) or p == perfil
                    for i, mesmo in alheios.items():
                        st = cli.get(f"{BASE}{rota}/{i}", headers=h).status_code
                        t = tent[nome]
                        if st == 200:
                            t["vazou"].append(f"{i[:8]} aberto por outra empresa como {perfil}")
                        elif st in (403, 404):
                            t["ok"] += 1
                            t["mesmo_perfil"] += mesmo
                        else:
                            t["outros"].append(f"{i[:8]}: HTTP {st}")
    except Exception as e:
        erro = type(e).__name__
    v = []
    for nome, grupo, _, rota in RECURSOS:
        t = tent[nome]
        st = "falhou" if t["vazou"] else ("inconclusivo" if erro or t["outros"] or not t["ok"] else
                                             "passou" if t["mesmo_perfil"] else "nao_testado")
        det = f"{t['ok']} tentativas bloqueadas (403/404), {t['mesmo_perfil']} delas com o mesmo perfil da dona"
        det += f"; acessos indevidos: {', '.join(t['vazou']) or 'nenhum'}"
        if st == "nao_testado":
            det += "; nenhuma com o mesmo perfil, então o bloqueio pode ser do perfil e não da empresa. Falta conta de uma terceira empresa"
        if t["outros"]:
            det += f"; outras respostas: {', '.join(t['outros'][:5])}"
        if erro:
            det += f"; teste interrompido: {erro}"
        v.append({"id": f"iso:{rota}", "grupo": grupo, "titulo": f"Uma empresa não abre {nome} de outra pelo id", "status": st,
                  "detalhe": det, "como_reproduzir": f"GET {rota}/{{id de outra empresa}}"})
        print(st, "|", nome, "|", det)
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "isolamento.json").write_text(json.dumps({"gerado_em": agora(), "verificacoes": v}, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
