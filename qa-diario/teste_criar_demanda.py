"""Teste de escrita: cria uma demanda de teste, confere se foi gravada e a cancela.

Tudo o que é criado ou cancelado vai para qa-diario/log-dados-criados.jsonl,
uma linha por ação, com data e hora (horário de Brasília).
"""
import json
import sys
from datetime import datetime, timedelta

import httpx

from coletar_aws import BASE, RAIZ, TZ, agora, ambiente_do_dia, carregar_personas, chamar

LOG = RAIZ / "log-dados-criados.jsonl"
# Unidade do cadastro de Produtos -> unidade aceita pela API de Demanda (que recusa com 422 se não conferir).
UNIDADES = {"kg": "KG", "quilo": "KG", "t": "TON", "ton": "TON", "tonelada": "TON", "un": "UN", "unidade": "UN",
            "pacote": "UN", "cx": "CX", "caixa": "CX", "l": "L", "litro": "L"}


def registrar(**kw):
    linha = {"quando": agora(), **kw}
    with LOG.open("a", encoding="utf-8") as f:
        f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    return linha


def token_comprador(cli, p):
    r = cli.post(BASE + "/api/v1/auth/login", json={"email": p["email"], "password": p["senha"]})
    d = r.json()
    ctx = next(c for c in d["available_contexts"] if "BUYER" in c["available_scopes"])
    r2 = cli.post(BASE + "/api/v1/auth/switch-context",
                  json={"view_mode": "SINGLE", "target_scope": "BUYER", "target_tenant_id": ctx["tenant_id"]},
                  headers={"Authorization": f"Bearer {d['access_token']}"})
    return r2.json()["access_token"], ctx["legal_name"]


def main():
    dia = sys.argv[1] if len(sys.argv) > 1 else datetime.now(TZ).date().isoformat()
    amb = ambiente_do_dia(dia)
    if not amb["valido"]:
        print("Escrita não testada:", amb["motivo"])
        return
    p = next(x for x in carregar_personas() if x["perfil"].lower().startswith("compr"))
    etapas = []
    with httpx.Client(timeout=20) as cli:
        tk, empresa = token_comprador(cli, p)
        h = {"Authorization": f"Bearer {tk}"}
        _, rp = chamar(cli, "GET", "/api/v1/produtos", headers=h)
        prods = rp.json() if rp is not None and rp.status_code == 200 else []
        prods = prods if isinstance(prods, list) else (prods.get("items") or prods.get("itens") or prods.get("data") or [])
        prod = next((x for x in prods if isinstance(x, dict)), {})
        produto_id = str(prod.get("produto_id") or prod.get("produtoId") or prod.get("id") or "QA-AUTO-PRODUTO")
        corpo = {
            "produto_id": produto_id, "unidade": UNIDADES.get(str(prod.get("unidade", "")).lower(), "KG"), "quantidade": "1.00",
            "destino": {"cidade": "QA-AUTO Goiania", "uf": "GO"},
            "prazo_desejado": (datetime.now(TZ) + timedelta(days=7)).isoformat(),
        }
        info, r = chamar(cli, "POST", "/api/v1/demandas", json=corpo, headers=h)
        etapas.append({"etapa": "criar", **info})
        demanda_id = None
        if r is not None and r.status_code == 201:
            demanda_id = r.json().get("demanda_id") or r.json().get("demandaId")
            registrar(acao="CRIADO", recurso="demanda", id=demanda_id, servico="demanda-service",
                      perfil=p["perfil"], empresa=empresa, rota="POST /api/v1/demandas",
                      dados={k: corpo[k] for k in ("produto_id", "unidade", "quantidade", "destino")})
            info, _ = chamar(cli, "GET", f"/api/v1/demandas/{demanda_id}", headers=h)
            etapas.append({"etapa": "ler a demanda criada", **info})
            info, _ = chamar(cli, "GET", "/api/v1/demandas", headers=h)
            etapas.append({"etapa": "listar demandas", **info})
            info, rd = chamar(cli, "DELETE", f"/api/v1/demandas/{demanda_id}", headers=h)
            etapas.append({"etapa": "cancelar", **info})
            if rd is not None and rd.status_code == 204:
                registrar(acao="CANCELADO", recurso="demanda", id=demanda_id, servico="demanda-service",
                          perfil=p["perfil"], rota=f"DELETE /api/v1/demandas/{demanda_id}",
                          observacao="O serviço não apaga: muda o status para CANCELADA.")
            else:
                registrar(acao="CANCELAMENTO_FALHOU", recurso="demanda", id=demanda_id, status=info.get("status"))
        else:
            registrar(acao="TENTATIVA_SEM_CRIACAO", recurso="demanda", servico="demanda-service",
                      perfil=p["perfil"], rota="POST /api/v1/demandas", status=info.get("status"),
                      detalhe=(info.get("corpo") or {}).get("detail"))
    saida = RAIZ / "dados-brutos" / dia / "escrita-demanda.json"
    saida.write_text(json.dumps({"quando": agora(), "produto_usado": produto_id, "demanda_id": demanda_id,
                                 "etapas": etapas}, ensure_ascii=False, indent=2), encoding="utf-8")
    for e in etapas:
        print(e["etapa"], e.get("status"), (e.get("corpo") or {}).get("detail", ""))


if __name__ == "__main__":
    main()
