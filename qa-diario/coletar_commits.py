"""Commits do dia (00:00 a 23:59, horário de Brasília) na main de cada grupo."""
import json
import subprocess
import sys
from datetime import datetime, time, timedelta

from coletar_aws import RAIZ, TZ, agora
from grupos import GRUPOS


def commits_do_dia(repo, dia):
    ini = datetime.combine(dia, time(0, 0), TZ)
    fim = ini + timedelta(days=1)
    q = (f"repos/{repo}/commits?sha=main&per_page=100"
         f"&since={ini.isoformat()}&until={fim.isoformat()}")
    r = subprocess.run(["gh", "api", "--paginate", q, "--jq",
                        '.[] | {sha: .sha[0:7], data: .commit.author.date, autor: .commit.author.name, '
                        'mensagem: (.commit.message | split("\\n")[0]), merge: ((.parents | length) > 1)}'],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return None, r.stderr.strip()[:200]
    itens = [json.loads(l) for l in r.stdout.splitlines() if l.strip()]
    for c in itens:
        c["hora"] = datetime.fromisoformat(c["data"].replace("Z", "+00:00")).astimezone(TZ).strftime("%H:%M")
    return itens, None


def ultimo_commit(repo, dia):
    """Último commit da main até o fim do dia (não o de agora)."""
    fim = datetime.combine(dia, time(0, 0), TZ) + timedelta(days=1)
    r = subprocess.run(["gh", "api", f"repos/{repo}/commits?sha=main&per_page=1&until={fim.isoformat()}", "--jq",
                        '.[0] | {sha: .sha[0:7], data: .commit.author.date}'], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 and r.stdout.strip() else None


def issues(repo):
    """Todas as issues, com abertura e fechamento: permite dizer como estava cada uma em qualquer dia."""
    r = subprocess.run(["gh", "issue", "list", "-R", repo, "--state", "all", "-L", "300", "--json",
                        "number,title,createdAt,closedAt,author,url"], capture_output=True, text=True)
    if r.returncode != 0:
        return None
    return [{"numero": i["number"], "titulo": i["title"], "aberta": i["createdAt"], "fechada": i["closedAt"],
             "autor": (i.get("author") or {}).get("login"), "url": i["url"]} for i in json.loads(r.stdout)]


def main():
    dia = datetime.fromisoformat(sys.argv[1]).date() if len(sys.argv) > 1 else datetime.now(TZ).date()
    pasta = RAIZ / "dados-brutos" / dia.isoformat()
    pasta.mkdir(parents=True, exist_ok=True)
    saida = {"coletado_em": agora(), "dia": dia.isoformat(), "grupos": {}}
    for g in GRUPOS:
        itens, erro = commits_do_dia(g["repo"], dia)
        saida["grupos"][g["id"]] = {"repo": g["repo"], "commits": itens, "erro": erro, "issues": issues(g["repo"]),
                                    "ultimo": ultimo_commit(g["repo"], dia)}
        print(f"{g['nome']}: {len(itens) if itens is not None else 'erro'} commits")
    (pasta / "commits.json").write_text(json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
