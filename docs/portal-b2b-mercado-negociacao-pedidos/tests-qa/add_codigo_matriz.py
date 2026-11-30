"""Acrescenta a coluna 'codigo' (arquivo:linha) a matriz: CA -> RF -> RNs (tabela do §12 da ESP) -> citacoes de RN/RF nas docstrings de app/*.py."""
import re
import sys
from pathlib import Path

repo, md_path = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
mapa = {}
for svc, pre in (("mercado", "MRC"), ("negociacao", "NEG"), ("pedidos", "PED")):
    spec = (repo / "docs" / svc / "requisitos.md").read_text(encoding="utf-8")
    rf_rn = {}
    for m in re.finditer(r"^\| (RF-\d+) \| ([^|]*) \|", spec, re.M):
        rf_rn[m.group(1)] = re.findall(r"RN-\d+", m.group(2))
    achados = {}
    for f in sorted((repo / "services" / f"{svc}-service" / "app").rglob("*.py")):
        for n, l in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for ident in set(re.findall(r"R[NF]-\d+", l)):
                achados.setdefault(ident, []).append(f"{f.name}:{n}")
    mapa[pre] = (rf_rn, achados)

saida = []
cab = False
for linha in md_path.read_text(encoding="utf-8").splitlines():
    m = re.match(r"\| ((?:MRC|NEG|PED)-CA-\d+) \| (RF-\d+) \|", linha)
    if linha.startswith("| ID | RF |"):
        linha = linha.replace("| RF |", "| RF | Código |", 1)
    elif linha.startswith("|---|---|---|---|---|---|") :
        linha = "|---|---|---|---|---|---|---|"
    elif m:
        rf_rn, achados = mapa[m.group(1)[:3]]
        refs = []
        for ident in [m.group(2)] + rf_rn.get(m.group(2), []):
            refs += achados.get(ident, [])
        cod = ", ".join(dict.fromkeys(refs[:3])) or "sem citação direta (ver docstrings por tema)"
        linha = linha.replace(f"| {m.group(2)} |", f"| {m.group(2)} | {cod} |", 1)
    saida.append(linha)
md_path.write_text("\n".join(saida) + "\n", encoding="utf-8")
