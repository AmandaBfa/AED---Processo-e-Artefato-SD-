"""Extrai os requisitos de todos os grupos para um inventário único (CSV).

Uso: python inventario_requisitos.py  ->  docs/plano-qa-diario/inventario-requisitos.csv
"""
import csv
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
RA = REPO / "repositorios-analisados"

FONTES = [
    ("Infraestrutura (documento geral)", "portal-b2b-kit-infra/docs/03-REQUISITOS-PORTAL-B2B-v1.0.md"),
    ("Banco de Dados", "BDSD/Requisitos_Originais.md"),
    ("Autenticação", "Identity-Service/Etapa2/spec_identity_service.md"),
    ("Fornecimento e Produtos", "Sistema-MicServ-SD/docs/documento-de-requisitos.md"),
    ("Compra e Demanda", "portal-b2b-compra-demanda/docs/especificacoes/ESP-01-demanda-service.md"),
    ("Mercado", "portal-b2b-mercado-negociacao-pedidos/docs/mercado/requisitos.md"),
    ("Negociação", "portal-b2b-mercado-negociacao-pedidos/docs/negociacao/requisitos.md"),
    ("Pedidos", "portal-b2b-mercado-negociacao-pedidos/docs/pedidos/requisitos.md"),
    ("Logística", "portal-b2b-logistica-transporte/docs/especificacoes/ESP-LOG-001_Logistica.md"),
    ("Transportadoras", "portal-b2b-logistica-transporte/docs/especificacoes/ESP-TRP-001_Transportadoras.md"),
    ("UX/UI", "portal-b2b-UI-UX/docs/requisitos/MATRIZ_REQUISITOS.md"),
]

ID_TABELA = re.compile(r"^\|\s*\**((?:RF|RNF|RN|RFI|INF|SW|CT-[AE]|REQ|UX-[A-Z]+)-?[A-Z]{0,4}-?\d+(?:\.\d+)?)\**\s*\|(.*)$")
ID_TITULO = re.compile(r"^#{2,4}\s+((?:RF|RNF|RN)-\d+(?:\.\d+)?[a-z]?)\s*[—–·:-]\s*(.+)$")


def tipo(i):
    for p, t in (("RNF", "não funcional"), ("RFI", "infraestrutura"), ("INF", "infraestrutura"), ("RF", "funcional"),
                 ("RN", "regra de negócio"), ("SW", "software"), ("CT-A", "contrato de API"), ("CT-E", "contrato de evento"),
                 ("REQ", "funcional"), ("UX", "interface")):
        if i.startswith(p):
            return t
    return "outro"


def limpar(t):
    t = re.sub(r"`|\*\*", "", t)
    return re.sub(r"\s+", " ", t).strip()


def extrair(grupo, rel):
    arq = RA / rel
    linhas = arq.read_text(encoding="utf-8").splitlines()
    vistos, out = set(), []
    for n, l in enumerate(linhas, 1):
        m = ID_TABELA.match(l.strip())
        if m:
            celulas = [limpar(c) for c in m.group(2).strip().strip("|").split("|")]
            texto = " — ".join(c for c in celulas[:3] if c)
            criterio = celulas[-1] if len(celulas) > 1 else ""
        else:
            m = ID_TITULO.match(l.strip())
            if not m:
                continue
            texto = limpar(m.group(2))
            # primeiro parágrafo depois do título
            corpo = []
            for k in range(n, min(n + 12, len(linhas))):
                s = linhas[k].strip()
                if s.startswith("#"):
                    break
                if s:
                    corpo.append(s)
            criterio = limpar(" ".join(corpo))[:400]
        rid = m.group(1)
        if rid in vistos:
            continue
        vistos.add(rid)
        out.append({"grupo": grupo, "fonte": rel, "linha": n, "id": rid, "tipo": tipo(rid),
                    "requisito": texto[:500], "criterio": criterio[:500]})
    return out


def main():
    todos = []
    for g, rel in FONTES:
        r = extrair(g, rel)
        print(f"{g}: {len(r)}")
        todos += r
    destino = REPO / "docs" / "plano-qa-diario" / "inventario-requisitos.csv"
    with destino.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(todos[0].keys()))
        w.writeheader()
        w.writerows(todos)
    print("total", len(todos), "->", destino)


if __name__ == "__main__":
    main()
