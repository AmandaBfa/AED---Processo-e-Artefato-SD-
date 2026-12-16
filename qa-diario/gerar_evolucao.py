"""Relatório único com a evolução de 10/12 até o dia informado: relatorios-diarios/evolucao-desde-2026-12-10.(md|pdf)"""
import sys
from collections import Counter
from datetime import date, datetime

import historico as H
from coletar_aws import TZ, agora
from gerar_relatorios import ROTULO, SEMAFORO, imprimir, ler, para_pdf, tabela
from grupos import GRUPOS


def main():
    dia = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else datetime.now(TZ).date()
    dias = [(d, r) for d, r in H.linha_do_tempo(dia, H.resultado(dia)) if r]
    ult = dias[-1][1]
    nomes = {g["id"]: g["nome"] for g in GRUPOS}
    cab = [H.dm(d) for d, _ in dias]
    invalidos = [H.dm(d) for d, r in dias if not r.get("ambiente_valido", True)]
    md = [f"# Evolução do QA — Portal B2B — {H.dm(H.INICIO)} a {dia.strftime('%d/%m/%Y')}",
          f"<p class='meta'>Gerado em: {agora()[:16].replace('T', ' ')} · Testes automáticos criados e executados pelo Claude (agente de IA) para o grupo de QA</p>", ""]
    if invalidos:
        md += [f"> **Dias sem teste válido da AWS: {', '.join(invalidos)}.** A rodada usou o endereço antigo da AWS, que a Infra passou a recusar em 10/12 às 23:37. "
               "Foi erro do QA, não dos grupos. Nesses dias só valem os testes do banco, os commits, as issues e os testes manuais das duplas.", ""]
    if any(d.isoformat() == "2026-12-15" for d, _ in dias):
        md += ["> **15/12 foi testado em parte.** O Mac que roda a rodada entrou em repouso às 23:15 e ela só continuou com a AWS já desligada. "
               "Valem a saúde da AWS, os logins, as rotas, o banco e os commits; telas, escrita, segurança, duplicidade e isolamento ficaram sem teste.", ""]
    md += ["## Situação por dia",
           tabela([(g["nome"], *[SEMAFORO[r["status"][g["id"]]] for _, r in dias]) for g in GRUPOS], ["Grupo", *cab]), "",
           "## Commits por dia",
           tabela([(g["nome"], *[r["commits"].get(g["id"], "—") for _, r in dias], sum(r["commits"].get(g["id"], 0) for _, r in dias)) for g in GRUPOS]
                  + [("**Total**", *[sum(r["commits"].values()) for _, r in dias], sum(sum(r["commits"].values()) for _, r in dias))],
                  ["Grupo", *cab, "Soma"]), "",
           "## Testes automáticos por dia",
           tabela([(ROTULO[k], *[Counter(v["status"] for v in r["verificacoes"])[k] for _, r in dias]) for k in ROTULO], ["Resultado", *cab]), ""]
    total = ult["verificacoes"]
    autos = H.erros_automaticos(dia, total)
    corr = [e for e in autos if e["corrigido"] and e["corrigido"] >= H.INICIO]
    md += [f"## Corrigidos desde {H.dm(H.INICIO)} (testes automáticos): {len(corr)}",
           tabela([(nomes[e["grupo"]], e["titulo"], ROTULO[e["tipo"]], H.dm(e["desde"]), H.dm(e["corrigido"])) for e in corr],
                  ["Grupo", "Verificação", "Tipo", "Desde", "Passou em"]) if corr else "Nenhum.", ""]
    extra = [(g["nome"], r) for g in GRUPOS + [{"id": "qa", "nome": "Grupo de QA", "docs_qa": "docs/nenhum"}]
             for r in H.registro_qa(g, dia) if not r["aberta"] and r["situacao"].startswith("Corrigido em 1")]
    if extra:
        md += ["## Outros erros corrigidos no período", tabela([(n, r["titulo"], r["situacao"]) for n, r in extra], ["Grupo", "Erro", "Situação"]), ""]
    md += ["## Ainda abertos (testes automáticos)"]
    ab = [e for e in autos if not e["corrigido"]]
    md += [tabela([(nomes[e["grupo"]], e["titulo"], ROTULO[e["tipo"]], H.dm(e["desde"]), e["situacao"], e["detalhe"][:200]) for e in ab],
                  ["Grupo", "Verificação", "Tipo", "Desde", "Situação", "Detalhe"]) if ab else "Nenhum.", "",
           "## Ainda abertos (registro de falhas do QA)"]
    regs = [(g["nome"], r) for g in GRUPOS for r in H.registro_qa(g, dia) if r["aberta"]]
    md += [tabela([(n, r["id"].replace("-", "‑"), r["titulo"], r["prioridade"] or "—") for n, r in regs], ["Grupo", "ID", "Falha", "Prioridade"]) if regs else "Nenhum.", "",
           "## Issues dos repositórios por dia"]
    cms = {d: (ler(H.RAIZ_QA / "dados-brutos" / d.isoformat() / "commits.json")
               or ler(H.SAIDA / d.isoformat() / "evidencias" / "commits.json") or {}).get("grupos", {}) for d, _ in dias}
    hoje = cms[dias[-1][0]]
    linhas = []
    for g in GRUPOS:
        cel = []
        for d, _ in dias:
            a, f = H.issues_do_dia(hoje.get(g["id"]), d)
            cel.append("—" if a is None else f"{len(a)} abertas, {len(f)} fechadas")
        linhas.append((g["nome"], *cel))
    md += [tabela(linhas, ["Grupo", *cab]), "",
           "## Como ler",
           "- **SEM TESTE** não é aprovação nem reprovação: não houve teste automático válido no dia.",
           "- Um erro só conta como corrigido quando o mesmo teste passa depois. Sem novo teste, continua aberto.",
           "- Issues incluem dúvidas e pendências entre grupos, não só erros.",
           "- Detalhes de cada dia: pasta `relatorios-diarios/AAAA-MM-DD/`."]
    imprimir([para_pdf("\n".join(md), H.SAIDA / "evolucao-desde-2026-12-10.md", "QA — evolução")])
    print("Evolução gerada:", ", ".join(cab))


if __name__ == "__main__":
    main()
