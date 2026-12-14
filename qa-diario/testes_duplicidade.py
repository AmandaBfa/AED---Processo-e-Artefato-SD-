"""Testes de duplicidade e de cópias divergentes entre os serviços na AWS (só leitura).

Grava em qa-diario/dados-brutos/AAAA-MM-DD/duplicidade.json, no mesmo formato de seguranca.json.
As duplicidades de estrutura do banco ficam em testes_infra_bd.py.
"""
import json
import sys
from collections import Counter
from datetime import datetime

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora, ambiente_do_dia, carregar_personas

UNIDADES_CONTRATO = {"KG", "TON", "UN", "CX", "L"}
# Situação no Mercado -> situações equivalentes na Negociação. Fora do mapa (em andamento), os nomes mudam e não se compara.
FINAIS = {"CONCLUIDA": {"ENCERRADO"}, "SEM_ACORDO": {"DESERTO", "RECUSADO", "EXPIRADO"}}


def contextos(cli, personas, com_empresa=False):
    """Um cabeçalho de autorização por persona, empresa e perfil. O token só vale até o próximo contexto."""
    for p in personas:
        def entrar():
            r = cli.post(BASE + "/api/v1/auth/login", json={"email": p["email"], "password": p["senha"]})
            r.raise_for_status()
            return r.json()
        for c in entrar()["available_contexts"]:
            for perfil in c["available_scopes"]:
                r = cli.post(BASE + "/api/v1/auth/switch-context", headers={"Authorization": f"Bearer {entrar()['access_token']}"},
                             json={"view_mode": "SINGLE", "target_scope": perfil, "target_tenant_id": c["tenant_id"]})
                r.raise_for_status()
                h = {"Authorization": f"Bearer {r.json()['access_token']}"}
                yield (perfil, c["tenant_id"], h) if com_empresa else (perfil, h)


def listar(cli, rota, h):
    """Todas as páginas de uma lista. None quando o perfil não tem acesso."""
    itens = []
    for pagina in range(1, 101):
        r = cli.get(BASE + rota, headers=h, params={"page": pagina, "size": 10})
        if r.status_code in (401, 403):
            return None
        r.raise_for_status()
        d = r.json()
        novos = next((v for v in d.values() if isinstance(v, list)), [])
        itens += novos
        total = (d.get("meta") or d).get("total", 0)
        if not novos or len(itens) >= total:
            return itens
    raise RuntimeError(f"{rota}: mais de 100 páginas")


def repetidos(itens, campos):
    n = Counter(tuple(str(i[c]) for c in campos) for i in itens)
    return [k for k, q in n.items() if q > 1]


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    amb = ambiente_do_dia(dia)
    if not amb["valido"]:
        print("Duplicidade não testada:", amb["motivo"])
        return
    v = []

    def add(grupo, id_, titulo, status, detalhe, reproduzir):
        v.append({"id": f"dup:{id_}", "grupo": grupo, "titulo": titulo, "status": status, "detalhe": detalhe, "como_reproduzir": reproduzir})

    T_PED = "Nenhuma negociação tem dois pedidos para o mesmo fornecimento"
    T_ENT = "Nenhum pedido tem entrega repetida na mesma tentativa"
    T_VAL = "Preço e quantidade das ofertas iguais em Fornecimentos e no Mercado"
    T_UNI = "Produtos cadastrados com unidade do contrato (KG, TON, UN, CX, L)"
    T_DEM = "Demandas iguais em Compra e Demanda e no Mercado"
    T_NEG = "Negociações iguais no Mercado e na Negociação"
    T_SOME = "Toda oferta ativa de Fornecimentos aparece no Mercado"
    try:
        pedidos, entregas, forn, mercado, produtos = {}, {}, {}, {}, {}
        demandas, negs = {}, {}
        with httpx.Client(timeout=25) as cli:
            for perfil, h in contextos(cli, carregar_personas()):
                for i in listar(cli, "/api/v1/pedidos", h) or []:
                    pedidos[i["pedidoId"]] = i
                for i in listar(cli, "/api/v1/logistica/entregas", h) or []:
                    entregas[i["id"]] = i
                for i in listar(cli, "/api/v1/produtos", h) or []:
                    produtos[i["produto_id"]] = i
                if perfil == "BUYER":
                    for i in listar(cli, "/api/v1/demandas", h) or []:
                        # a recorrente é só o modelo: o Mercado recebe as ocorrências, com outro id
                        if i["tipo"] == "UNICA" and i["demandaId"] not in demandas:
                            r = cli.get(f"{BASE}/api/v1/mercado/demandas/{i['demandaId']}", headers=h)
                            if r.status_code not in (200, 404):
                                r.raise_for_status()
                            demandas[i["demandaId"]] = (i, r.json() if r.status_code == 200 else None)
                    for i in listar(cli, "/api/v1/mercado/negociacoes", h) or []:
                        k = i["negociacaoId"]
                        if k not in negs:
                            a, b = (cli.get(f"{BASE}/api/v1/{s}/{k}", headers=h) for s in ("mercado/negociacoes", "negociacoes"))
                            a.raise_for_status()
                            if b.status_code not in (200, 404):
                                b.raise_for_status()
                            negs[k] = (a.json(), b.json() if b.status_code == 200 else None)
                if perfil == "BUYER" and not forn:
                    forn = {i["fornecimento_id"]: i for i in listar(cli, "/api/v1/fornecimentos", h) or []
                            if i["quantidade_disponivel"] > 0 and i["preco"] > 0}

                    def ler_mercado():
                        return {o["fornecimentoId"]: o for p in {i["produto_id"] for i in forn.values()}
                                for o in listar(cli, f"/api/v1/mercado/produtos/{p}/ofertas", h) or []}
                    mercado = ler_mercado()

        def situacao(qtd, ruins, ruim="falhou"):
            return "inconclusivo" if not qtd else (ruim if ruins else "passou")

        r = repetidos(pedidos.values(), ["negociacaoId", "fornecimentoId"])
        add("mercado-negociacao-pedidos", "pedido-repetido", T_PED, situacao(len(pedidos), r),
            f"{len(pedidos)} pedidos conferidos; repetidos: {r or 'nenhum'}", "GET /api/v1/pedidos, todas as páginas")
        r = repetidos(entregas.values(), ["pedido_id", "tentativa"])
        add("logistica-transporte", "entrega-repetida", T_ENT, situacao(len(entregas), r),
            f"{len(entregas)} entregas conferidas; repetidas: {r or 'nenhuma'}", "GET /api/v1/logistica/entregas, todas as páginas")
        comuns = sorted(set(forn) & set(mercado))
        dif = [f"{i[:8]}: Fornecimentos R$ {forn[i]['preco']} / {forn[i]['quantidade_disponivel']}, Mercado R$ {mercado[i]['preco']} / {mercado[i]['quantidadeDisponivel']}"
               for i in comuns if abs(float(forn[i]["preco"]) - float(mercado[i]["preco"])) > 0.005
               or float(forn[i]["quantidade_disponivel"]) != float(mercado[i]["quantidadeDisponivel"])]
        comp = "Comparar GET /api/v1/fornecimentos com GET /api/v1/mercado/produtos/{id}/ofertas, como comprador"
        add("mercado-negociacao-pedidos", "oferta-divergente", T_VAL, situacao(len(comuns), dif),
            f"{len(comuns)} ofertas comparadas; diferentes: {'; '.join(dif) or 'nenhuma'}", comp)
        falta = sorted(set(forn) - set(mercado))
        fora = [i for i in falta if forn[i]["unidade"] not in UNIDADES_CONTRATO]
        add("fornecimento-produtos", "oferta-ausente", T_SOME, situacao(len(forn), falta, "aviso"),
            f"{len(forn)} ofertas ativas; ausentes no Mercado: " + ("; ".join(f"{i[:8]} (unidade {forn[i]['unidade']})" for i in falta) or "nenhuma")
            + (f". {len(fora)} com unidade fora do contrato (KG, TON, UN, CX, L), que o Mercado recusa (issue #61 do Mercado)" if fora else ""), comp)

        fora = [f"{i['nome'][:30]} ({i['unidade']})" for i in produtos.values() if i["unidade"] not in UNIDADES_CONTRATO]
        add("fornecimento-produtos", "unidade-produto", T_UNI, situacao(len(produtos), fora, "aviso"),
            f"{len(produtos)} produtos; fora do contrato: {'; '.join(fora) or 'nenhum'}", "GET /api/v1/produtos, todas as páginas")

        graves, unidade, sem_efeito = [], [], 0
        for k, (a, b) in demandas.items():
            ativa = a["status"] != "CANCELADA"
            if b is None:
                if ativa:
                    graves.append(f"{k[:8]} não existe no Mercado")
                continue
            dif = [c for c in ("produtoId", "quantidade", "precoMaximo", "destino") if a[c] != b[c]]
            # ATENDIDA é situação final do Mercado e pode coexistir com qualquer status da Demanda
            if b["situacao"] != "ATENDIDA" and ativa == (b["situacao"] == "CANCELADA"):
                dif.append("situação")
            if dif:
                graves.append(f"{k[:8]}: {', '.join(dif)}")
            if a["unidade"] != b["unidade"]:
                if not ativa:
                    sem_efeito += 1
                elif a["unidade"] in UNIDADES_CONTRATO:
                    graves.append(f"{k[:8]}: unidade {a['unidade']} na Demanda, {b['unidade']} no Mercado")
                else:
                    unidade.append(f"{k[:8]}: {a['quantidade']:g} {a['unidade']} na Demanda, {b['quantidade']:g} {b['unidade']} no Mercado")
        st = situacao(len(demandas), graves)
        add("compra-demanda", "demanda-divergente", T_DEM, "aviso" if st == "passou" and unidade else st,
            f"{len(demandas)} demandas comparadas; diferentes: {'; '.join(graves + unidade) or 'nenhuma'}"
            + (f"; mais {sem_efeito} já canceladas com unidade diferente" if sem_efeito else ""),
            "Comparar GET /api/v1/demandas com GET /api/v1/mercado/demandas/{id}, como comprador")

        dif = []
        for k, (a, b) in negs.items():
            if b is None:
                dif.append(f"{k[:8]} não existe na Negociação")
                continue
            c = [n for n, ruim in (("produto", a["produtoId"] != b["produtoId"]),
                                   ("quantidade", a["quantidadeTotal"] != b.get("quantidadeTotal", b.get("quantidade"))),
                                   ("comprador", bool(a["compradorId"]) and a["compradorId"] != b["compradorId"]),
                                   ("situação", a["situacao"] in FINAIS and b["status"] not in FINAIS[a["situacao"]])) if ruim]
            if c:
                dif.append(f"{k[:8]}: {', '.join(c)}")
        add("mercado-negociacao-pedidos", "negociacao-divergente", T_NEG, situacao(len(negs), dif),
            f"{len(negs)} negociações comparadas; diferentes: {'; '.join(dif) or 'nenhuma'}",
            "Comparar GET /api/v1/mercado/negociacoes/{id} com GET /api/v1/negociacoes/{id}, como comprador")
    except Exception as e:
        feitos = {x["id"] for x in v}
        for g, i, t in (("mercado-negociacao-pedidos", "pedido-repetido", T_PED), ("logistica-transporte", "entrega-repetida", T_ENT),
                        ("mercado-negociacao-pedidos", "oferta-divergente", T_VAL), ("fornecimento-produtos", "oferta-ausente", T_SOME),
                        ("fornecimento-produtos", "unidade-produto", T_UNI), ("compra-demanda", "demanda-divergente", T_DEM),
                        ("mercado-negociacao-pedidos", "negociacao-divergente", T_NEG)):
            if f"dup:{i}" not in feitos:
                add(g, i, t, "inconclusivo", f"Não foi possível ler as listas: {type(e).__name__}", "")
    pasta = RAIZ / "dados-brutos" / dia
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / "duplicidade.json").write_text(json.dumps({"gerado_em": agora(), "verificacoes": v}, ensure_ascii=False, indent=1), encoding="utf-8")
    for x in v:
        print(x["status"], "|", x["titulo"], "|", x["detalhe"])


if __name__ == "__main__":
    main()
