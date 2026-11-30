"""Gera a matriz de rastreabilidade (CA da especificacao -> testes do repositorio -> resultado real).

Uso: python gerar_matriz.py <repo> <saida_dir>
- Le os CAs de docs/<svc>/requisitos.md (linhas '# CA-NN' e '### RF-NN — titulo').
- Roda a suite de cada servico com --junitxml e le o resultado real de cada teste.
- Liga CA -> testes pela primeira linha do docstring ('CA-NN:') ou pelo nome da funcao (caNN).
Status: ATENDIDO (todos os testes ligados passaram) | NAO COMPROVADO (sem teste ligado ou so skip) | FALHOU.
"""
import ast
import csv
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

repo, saida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
SVCS = (("mercado", "MRC"), ("negociacao", "NEG"), ("pedidos", "PED"))
linhas = []
resumo = {}

for svc, pre in SVCS:
    sdir = repo / "services" / f"{svc}-service"
    xml = saida / f"junit_{svc}.xml"
    subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={xml}", "tests"],
                   cwd=sdir, capture_output=True)
    res = {}
    for tc in ET.parse(xml).getroot().iter("testcase"):
        nome = tc.get("classname").split(".")[-1] + "::" + tc.get("name")
        nome = nome.split("[")[0]
        st = "falhou" if (tc.find("failure") is not None or tc.find("error") is not None) else \
            "skip" if tc.find("skipped") is not None else "passou"
        ordem = {"falhou": 0, "skip": 1, "passou": 2}
        res[nome] = st if nome not in res or ordem[st] < ordem[res[nome]] else res[nome]
    ligados = {}
    for f in sorted((sdir / "tests").glob("test_*.py")):
        tree = ast.parse(f.read_text(encoding="utf-8"))
        for n in ast.walk(tree):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name.startswith("test"):
                doc = (ast.get_docstring(n) or "").splitlines()[:1]
                ids = set(re.findall(r"CA-(\d+)", doc[0] if doc else ""))
                ids |= set(re.findall(r"(?<![a-z])ca(\d{2})", n.name))
                for i in ids:
                    ligados.setdefault(i.zfill(2), []).append(f"{f.stem}::{n.name}")
    cas, rf, rft = [], None, None
    for i, l in enumerate((repo / "docs" / svc / "requisitos.md").read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"### (RF-\d+) — (.*)", l)
        if m:
            rf, rft = m.group(1), m.group(2)
        m = re.match(r"#\s*CA-(\d+)\b", l)
        if m:
            cas.append((m.group(1).zfill(2), rf, rft, i))
    cont = {"ATENDIDO": 0, "NAO COMPROVADO": 0, "FALHOU": 0}
    for num, rf, rft, linha in cas:
        ts = ligados.get(num, [])
        sts = [res.get(t.split("::", 1)[0] + "::" + t.split("::", 1)[1], "?") for t in ts]
        sts = [res.get(f"test_{t}", s) if s == "?" else s for t, s in zip(ts, sts)]
        if "falhou" in sts:
            status = "FALHOU"
        elif sts and all(s == "passou" for s in sts):
            status = "ATENDIDO"
        else:
            status = "NAO COMPROVADO"
        cont[status] += 1
        linhas.append((f"{pre}-CA-{num}", svc, rf, rft, f"docs/{svc}/requisitos.md:{linha}", "; ".join(ts), status))
    resumo[svc] = cont

with open(saida / "matriz-rastreabilidade.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ID", "servico", "RF", "titulo_RF", "fonte", "testes_ligados", "status"])
    w.writerows(linhas)
print(resumo)
