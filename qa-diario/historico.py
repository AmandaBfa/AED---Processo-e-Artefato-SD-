"""Evolução entre dias e situação dos erros (corrigido ou não), sempre como estava no fim do dia do relatório.

Fontes:
  - relatorios-diarios/*/resultado.json       resultado dos testes automáticos de cada dia
  - docs/<grupo>/registro-de-falhas.md        registro das duplas de QA, na versão do fim do dia (git)
  - commits.json (campo issues)               issues dos repositórios dos grupos
  - erros-extra.json                          erros que não estão em nenhuma das anteriores
"""
import json
import re
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path

from coletar_aws import TZ

RAIZ_QA = Path(__file__).resolve().parent
REPO = RAIZ_QA.parent
SAIDA = REPO / "relatorios-diarios"
INICIO = date(2026, 12, 10)
CONCLUSIVO = ("passou", "falhou", "aviso")
PERSONAS_QA = {"1kookieh", "nicoleyssob", "AmandaBfa", "greenBalding", "Antonio-Calixto385"}


# Verificações renomeadas ou unificadas: o histórico antigo conta para o id novo.
APELIDOS = {"infrabd:certificado": "certificado"}


def local(s):
    """Data em Brasília de um instante UTC do GitHub."""
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(TZ).date()


def dm(d):
    return (date.fromisoformat(d[:10]) if isinstance(d, str) else d).strftime("%d/%m")


def resultado(dia):
    p = SAIDA / dia.isoformat() / "resultado.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def anteriores(dia):
    """Resultados dos dias anteriores, do mais antigo para o mais novo."""
    out = []
    for p in sorted(SAIDA.glob("2026-*/resultado.json")):
        d = date.fromisoformat(p.parent.name)
        if d < dia:
            out.append((d, json.loads(p.read_text(encoding="utf-8"))))
    return out


def ultimo_valido(dia):
    """Último resultado conclusivo de cada verificação antes deste dia: {id: (dia, status)}."""
    ult = {}
    for d, r in anteriores(dia):
        for v in r["verificacoes"]:
            if v["status"] in CONCLUSIVO:
                ult[APELIDOS.get(v["id"], v["id"])] = (d, v["status"])
    return ult


def erros_automaticos(dia, vs):
    """Toda verificação que já falhou ou pediu atenção, com a situação até este dia."""
    hist = {}
    for d, vv in [(d, r["verificacoes"]) for d, r in anteriores(dia)] + [(dia, vs)]:
        for v in vv:
            if v["status"] in CONCLUSIVO:
                i = APELIDOS.get(v["id"], v["id"])
                if i != v["id"] and any(x["id"] == i for x in vv):
                    continue  # mesma verificação contada duas vezes no dia
                hist.setdefault(i, []).append((d, v))
    out = []
    for hs in hist.values():
        ruins = [(d, v) for d, v in hs if v["status"] in ("falhou", "aviso")]
        if not ruins:
            continue
        d_ult, v_ult = hs[-1]
        desde = next(d for d, v in hs if v["status"] in ("falhou", "aviso"))
        ok = v_ult["status"] == "passou"
        if ok:
            corr = next(d for i, (d, v) in enumerate(hs) if all(x["status"] == "passou" for _, x in hs[i:]))
            sit = f"Corrigido (passou em {dm(corr)})"
        elif d_ult < dia:
            sit = f"Aberto em {dm(d_ult)}; sem novo teste desde então"
        else:
            sit = "Aberto"
        out.append({"grupo": v_ult["grupo"], "titulo": v_ult["titulo"].replace("**", ""), "tipo": ruins[-1][1]["status"],
                    "desde": desde, "corrigido": corr if ok else None, "situacao": sit,
                    "detalhe": "" if ok else v_ult.get("detalhe", "")})
    return sorted(out, key=lambda e: (e["corrigido"] is not None, e["tipo"] != "falhou", e["desde"]))


def _arquivo_no_dia(caminho, dia):
    """Conteúdo do arquivo como estava no último commit até o fim do dia (None se não existia)."""
    r = subprocess.run(["git", "-C", str(REPO), "log", "-1", "--format=%H", f"--before={dia.isoformat()}T23:59:59-03:00", "--", caminho],
                       capture_output=True, text=True)
    sha = r.stdout.strip()
    if not sha:
        return None
    r = subprocess.run(["git", "-C", str(REPO), "show", f"{sha}:{caminho}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def _limpo(t):
    return re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", t).replace("*", "").strip()


def registro_qa(g, dia):
    """Falhas do registro da dupla de QA: [{id, titulo, prioridade, situacao, aberta}]."""
    out = []
    txt = _arquivo_no_dia(f"{g['docs_qa']}/registro-de-falhas.md", dia)
    if txt and g["id"] == "ux-ui":
        for l in txt.splitlines():
            c = [_limpo(x) for x in l.strip().strip("|").split("|")]
            if len(c) >= 5 and re.fullmatch(r"F-\d+", c[0]):
                out.append({"id": c[0], "prioridade": c[1], "titulo": c[2], "situacao": c[-1],
                            "aberta": "abert" in c[-1].lower()})
    elif txt and g["id"] == "logistica-transporte":
        for bloco in re.split(r"^### ", txt, flags=re.M)[1:]:
            cab = bloco.splitlines()[0]
            st = re.search(r"\*\*Status:\*\*\s*(.+)", bloco)
            if "—" in cab and st:
                i, t = cab.split("—", 1)
                s = _limpo(st.group(1))
                out.append({"id": i.strip(), "prioridade": "", "titulo": _limpo(t).split("(`")[0].strip(), "situacao": s,
                            "aberta": s.lower().startswith(("aberto", "bloqueado"))})
    extra = RAIZ_QA / "erros-extra.json"
    if extra.exists():
        for e in json.loads(extra.read_text(encoding="utf-8")):
            if e["grupo"] == g["id"] and e["aberto_em"] <= dia.isoformat():
                corr = e.get("corrigido_em") and e["corrigido_em"] <= dia.isoformat()
                out.append({"id": e["id"], "prioridade": e.get("prioridade", ""), "titulo": e["titulo"],
                            "situacao": e["como_corrigiu"] if corr else "Aberto", "aberta": not corr})
    return out


def issues_do_dia(cm, dia):
    """(abertas no fim do dia, fechadas no dia) a partir da lista completa de issues."""
    iss = (cm or {}).get("issues")
    if iss is None:
        return None, None
    loc = local
    ab, fe = [], []
    for i in iss:
        if loc(i["aberta"]) > dia:
            continue
        if i["fechada"] and loc(i["fechada"]) <= dia:
            if loc(i["fechada"]) == dia:
                fe.append(i)
        else:
            ab.append(i)
    return ab, fe


def linha_do_tempo(dia, atual):
    """[(dia, resultado)] de 10/12 até este dia. `atual` é o resultado que está sendo gerado."""
    return [(d, r) for d, r in anteriores(dia) if d >= INICIO] + [(dia, atual)]
