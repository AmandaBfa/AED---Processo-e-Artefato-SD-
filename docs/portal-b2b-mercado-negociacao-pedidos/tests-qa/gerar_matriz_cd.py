"""Matriz de rastreabilidade de Compra e Demanda: criterio da ESP-01 -> testes citados -> resultado real do junit.

Uso: python gerar_matriz_cd.py <ESP-01.md> <junit.xml> <saida.csv> [junit_tests_qa.xml]
Com o 4o argumento, os criterios em EXTRA tambem contam como ligados aos testes independentes da dupla.
ATENDIDO: todos os testes citados existem no junit e passaram. FALHOU: algum falhou. NAO COMPROVADO: sem teste citado,
teste citado ausente do junit ou so pulado.
"""
import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

esp, junit, saida = (Path(a) for a in sys.argv[1:4])
extra_xml = Path(sys.argv[4]) if len(sys.argv) > 4 else None
EXTRA = {"RNF-01": ["test_compra_demanda.py::test_erro_vem_em_rfc7807"],
         "RNF-05": ["test_compra_demanda.py::test_timeouts_da_prontidao"]}
res = {}
for xml in [junit] + ([extra_xml] if extra_xml else []):
  for tc in ET.parse(xml).getroot().iter("testcase"):
    nome = tc.get("classname").split(".")[-1] + ".py::" + tc.get("name").split("[")[0]
    st = "falhou" if (tc.find("failure") is not None or tc.find("error") is not None) else \
        "skip" if tc.find("skipped") is not None else "passou"
    ordem = {"falhou": 0, "skip": 1, "passou": 2}
    if nome not in res or ordem[st] < ordem[res[nome]]:
        res[nome] = st

secao, linhas = None, []
for l in esp.read_text(encoding="utf-8").replace("\\|", "/").splitlines():
    m = re.match(r"###\s+(R[FS]-\d+\w*)", l)
    if m:
        secao = m.group(1)
    elif l.startswith("## 4"):
        secao = None
    m = re.match(r"\|\s*(\d+|RNF-\d+\w*)\s*\|(.*?)\|(.*)\|\s*$", l)
    if not m:
        continue
    chave = m.group(1)
    if chave.startswith("RNF"):
        rid = chave
        desc = m.group(2).strip()
        testes_txt = m.group(3).split("|")[-1] if m.group(3).count("|") else m.group(3)
        ult = l.rsplit("|", 2)[-2]
        testes_txt = ult
    elif secao:
        rid = f"{secao}.{chave}"
        partes = l.strip().strip("|").split("|")
        desc, testes_txt = partes[1].strip(), partes[-1]
    else:
        continue
    testes, st = [], []
    for t in EXTRA.get(rid, []) if extra_xml else []:
        testes.append(t)
        st.append(res.get(t, "ausente"))
    refs = [] if (extra_xml and rid in EXTRA) else re.findall(r"`(test_\w+\.py)(?:::(\w+\*?))?`", testes_txt)
    for arq, nome in refs:
        if nome and not nome.endswith("*") and not nome.startswith("test_"):
            testes.append(f"{arq}::{nome}")
            st.append("ausente")
            continue
        pref = f"{arq}::{nome.rstrip('*')}" if nome else f"{arq}::"
        achados = [v for k, v in res.items() if k.startswith(pref)] if (not nome or nome.endswith("*"))             else [res.get(pref, "ausente")]
        testes.append(f"{arq}::{nome}" if nome else arq)
        st.extend(achados or ["ausente"])
    if not testes:
        status = "NAO COMPROVADO"
    elif "falhou" in st:
        status = "FALHOU"
    elif all(x == "passou" for x in st):
        status = "ATENDIDO"
    else:
        status = "NAO COMPROVADO"
    linhas.append([rid, desc[:110], ";".join(testes), status])

with saida.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ID", "criterio", "testes_ligados", "status"])
    w.writerows(linhas)
cont = {}
for l in linhas:
    cont[l[3]] = cont.get(l[3], 0) + 1
print(len(linhas), cont)
for l in linhas:
    if l[3] != "ATENDIDO":
        print(l[0], l[3], l[1][:70])
