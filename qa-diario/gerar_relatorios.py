"""Gera os relatórios do dia a partir de qa-diario/dados-brutos/AAAA-MM-DD/.

Saída em relatorios-diarios/AAAA-MM-DD/:
  professor-AAAA-MM-DD.pdf (+ .md)         visão geral para o professor
  qa-AAAA-MM-DD.pdf (+ .md)                tarefas do grupo de QA, por dupla
  grupos/<grupo>-AAAA-MM-DD.pdf (+ .md)    um relatório para cada grupo de microsserviço
  resultado.json                resultado normalizado (base da comparação do dia seguinte)
  evidencias/                   prints e dados brutos
"""
import json
import shutil
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

import markdown

from coletar_aws import BASE, TZ, agora
from grupos import GRUPOS, VALIDACAO_MANUAL

RAIZ_QA = Path(__file__).resolve().parent
REPO = RAIZ_QA.parent
SAIDA_RAIZ = REPO / "relatorios-diarios"

INTEGRANTES = [
    "Amanda Barbosa Ferreira Agapito", "Matheus Silva Pains", "Antônio Calixto da Silva",
    "Gabriel Jonas Lucio", "Igor Nascimento Balduíno", "Igor Santos Chediack Pimenta Bueno",
    "Kayky Momoli", "Lavínia Maria Moreira Silva", "Nicole Gomes C Yssob",
]
PROFESSOR = "André Luiz Barreto Esperidião"

ROTULO = {"passou": "Passou", "falhou": "Falhou", "aviso": "Atenção", "inconclusivo": "Inconclusivo",
          "nao_testado": "Não testado"}
SEMAFORO = {"vermelho": "<span class='st-r'>RECUSADO</span>", "amarelo": "<span class='st-a'>ATENÇÃO</span>",
            "verde": "<span class='st-v'>APROVADO</span>"}
DIAS_SEMANA = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]


def br(d: date):
    return f"{d.strftime('%d/%m/%Y')} ({DIAS_SEMANA[d.weekday()]})"


def ler(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


# ---------------------------------------------------------------------------
# 1. Normalização: transforma os dados brutos numa lista de verificações
# ---------------------------------------------------------------------------

def verificacoes(aws, escrita):
    """Lista de {id, grupo, titulo, status, detalhe, como_reproduzir}."""
    v = []

    def add(grupo, id_, titulo, status, detalhe="", reproduzir=""):
        v.append({"id": id_, "grupo": grupo, "titulo": titulo, "status": status,
                  "detalhe": detalhe, "como_reproduzir": reproduzir})

    servico_grupo = {s: g["id"] for g in GRUPOS for s in g["servicos"]}

    if not aws:
        for g in GRUPOS:
            add(g["id"], "aws", "Ambiente da AWS", "inconclusivo", "Não houve coleta na AWS neste dia.")
        return v

    saude = aws.get("saude", {})
    checks = saude.get("checks") or {}
    servicos = (checks.get("services") or {})
    if saude.get("status") is None:
        for g in GRUPOS:
            add(g["id"], "aws", "Ambiente da AWS no ar", "inconclusivo",
                "A AWS não respondeu na hora do teste (pode estar desligada).")
    else:
        for nome, info in servicos.items():
            s = nome.split(":")[0]
            gid = servico_grupo.get(s)
            if gid:
                ok = info.get("status") == "UP"
                add(gid, f"saude:{s}", f"`{s}` responde à verificação de saúde",
                    "passou" if ok else "falhou", info.get("detail", ""),
                    f"GET {BASE}/health/ready?full=true")
        db = checks.get("database") or {}
        add("banco-de-dados", "saude:database", "Banco PostgreSQL (RDS) acessível",
            "passou" if db.get("status") == "UP" else "falhou", db.get("detail", ""))
        rp = checks.get("redpanda") or {}
        add("infraestrutura", "saude:redpanda", "Redpanda (Kafka) com brokers suficientes",
            "passou" if rp.get("status") == "UP" else "falhou",
            f"{rp.get('reachable')} de {rp.get('total')} brokers no ar (mínimo {rp.get('min_required')})")
        add("infraestrutura", "saude:geral", "Verificação geral de prontidão (`/health/ready`)",
            "passou" if saude.get("status") == "READY" else "falhou",
            f"status {saude.get('status')}, nó {checks and saude.get('geral', {}).get('ms')} ms")

    if aws.get("certificado_valido") is False:
        add("infraestrutura", "certificado", "Certificado HTTPS válido", "aviso",
            "O certificado não é reconhecido pelo navegador (autoassinado). Quem acessa vê o aviso de conexão não segura.",
            f"Abrir {BASE} no navegador")

    for r in aws.get("sem_login", []):
        gid = servico_grupo.get(r["servico"], "infraestrutura")
        st = r.get("status")
        if st is None:
            status = "inconclusivo"
        elif st == r["esperado"]:
            status = "passou"
        else:
            status = "falhou"
        titulo = (f"`{r['rota']}` sem login responde {r['esperado']}" if r["esperado"] != 200
                  else f"`{r['rota']}` está publicado")
        add(gid, f"semlogin:{r['rota']}", titulo, status, f"Respondeu {st}.", f"GET {BASE}{r['rota']} sem token")

    # Logins e contextos (Autenticação)
    personas = aws.get("personas", [])
    if not personas:
        add("autenticacao", "login", "Login das contas de teste", "inconclusivo", "Sem contas configuradas.")
    for p in personas:
        st = (p.get("login") or {}).get("status")
        add("autenticacao", f"login:{p['perfil']}", f"Login da conta **{p['perfil']}**",
            "passou" if st == 200 else ("inconclusivo" if st is None else "falhou"), f"Respondeu {st}.",
            "POST /api/v1/auth/login")
        for t in p.get("trocas_contexto", []):
            add("autenticacao", f"contexto:{p['perfil']}:{t['empresa']}:{t['escopo']}",
                f"Conta **{p['perfil']}** entra em {t['empresa']} como {t['escopo']}",
                "passou" if t.get("status") == 200 else "falhou",
                f"Respondeu {t.get('status')}. {(t.get('corpo') or {}).get('detail', '')}",
                "POST /api/v1/auth/switch-context")

    # Rotas com login, por perfil e contexto
    for p in personas:
        for r in p.get("rotas", []):
            if r["contexto"] == "sem contexto" and r["rota"] != "/api/v1/auth/me":
                continue  # sem empresa escolhida, os serviços recusam: não é falha
            if r["rota"] == "/.well-known/jwks.json":
                continue
            gid = servico_grupo.get(r["servico"], "infraestrutura")
            st = r.get("status")
            corpo = r.get("corpo") or {}
            cid = corpo.get("correlation_id") or corpo.get("correlationId")
            if st is None:
                status, det = "inconclusivo", r.get("erro", "")
            elif 200 <= st < 300:
                n = corpo.get("itens")
                status, det = "passou", f"Respondeu {st}" + (f", {n} registro(s)." if n is not None else ".")
            elif st == 403:
                status, det = "passou", f"Acesso negado a esse perfil (403): {corpo.get('detail', '')}"
            else:
                status = "falhou"
                det = f"Respondeu {st}: {corpo.get('detail') or corpo.get('title') or ''}"
                if cid and cid != "None":
                    det += f" (correlation_id `{cid}`)"
            add(gid, f"rota:{p['perfil']}:{r['contexto']}:{r['rota']}",
                f"`GET {r['rota']}` como **{p['perfil']}** ({r['contexto']})", status, det,
                f"Login como {p['perfil']}, entrar em {r['contexto']}, chamar GET {r['rota']}")

    # Frontend
    telas = aws.get("telas", [])
    inicio = [t for t in telas if t.get("tela", "").startswith("inicio") and t.get("arquivo")]
    add("ux-ui", "telas:inicio", "Tela de entrada abre no computador e no celular",
        "passou" if len(inicio) >= 2 else ("falhou" if telas else "inconclusivo"),
        f"{len(inicio)} de 2 telas capturadas. Título: {inicio[0]['titulo'] if inicio else '—'}.")
    err404 = sorted({e for t in inicio for e in t.get("erros_console", []) if "404" in e})
    if err404:
        add("ux-ui", "telas:console404", "Tela de entrada carrega todos os arquivos", "aviso",
            "O navegador registrou recurso não encontrado (404) ao abrir a página.", f"Abrir {BASE} com o console do navegador aberto")
    for t in telas:
        if not t.get("tela", "").startswith("login-") or t["tela"].endswith("-contexto"):
            continue
        perfil = t.get("perfil", "")
        entrou = t.get("arquivo") and not (t.get("titulo") or "").startswith("Entrar")
        ctx_txt = f" (escolheu {t['contexto_escolhido']})" if t.get("contexto_escolhido") else ""
        add("ux-ui", f"portal:login:{perfil}", f"Conta **{perfil}** entra no portal pela tela de login",
            "passou" if entrou else ("inconclusivo" if t.get("erro") else "falhou"),
            (f"Chegou em `{t.get('url_final')}` — {t.get('titulo')}{ctx_txt}." if entrou else (t.get("erro") or "Continuou na tela de login.")),
            f"Abrir {BASE}, entrar com a conta {perfil}")
    ta = [t for t in ((aws or {}).get("telas_api") or []) if t.get("area")]
    if ta:
        areas = {}
        for t in ta:
            areas.setdefault(t["area"], []).append(t)
        reais = [a for a, ts in areas.items() if any(t.get("usa_api") for t in ts)]
        demo = [a for a, ts in areas.items() if not any(t.get("usa_api") for t in ts)]
        faixa = any(t.get("aviso_demo") for t in telas)
        det = (("A faixa ainda diz que os dados são fictícios, mas " if faixa else "") +
               (f"{', '.join(reais)} já vêm das APIs" if reais else "nenhuma área vem das APIs") +
               (f"; {', '.join(demo)} ainda não." if demo else "."))
        add("ux-ui", "portal:demo", "Portal mostra dados reais dos microsserviços", "passou" if not demo else "aviso", det,
            "Logar no portal, abrir cada tela com o DevTools (aba Network) e ver se há chamadas /api/ de negócio")
        for area, ts in areas.items():
            ok = any(t.get("usa_api") for t in ts)
            add("ux-ui", f"portal:api:{area}", f"Tela de {area} usa a API real",
                "passou" if ok else "aviso",
                "; ".join(f"{t['rota']}: {', '.join(t.get('chamadas') or []) or 'nenhuma chamada de API'}" for t in ts)[:300])
    elif any(t.get("aviso_demo") for t in telas):
        add("ux-ui", "portal:demo", "Portal mostra dados reais dos microsserviços", "aviso",
            "O login é real (Identity-Service), mas a tela avisa: \"Dados de negócio fictícios, guardados só na memória desta aba\". "
            "Não foi possível conferir tela por tela quais áreas já usam as APIs.")

    # Escrita
    if escrita:
        etapas = {e["etapa"]: e for e in escrita.get("etapas", [])}
        c = etapas.get("criar", {})
        st = c.get("status")
        add("compra-demanda", "escrita:demanda", "Comprador consegue criar uma demanda",
            "passou" if st == 201 else ("inconclusivo" if st is None else "falhou"),
            f"POST /api/v1/demandas respondeu {st}: {(c.get('corpo') or {}).get('detail', '')}",
            "Login como comprador, entrar como BUYER, POST /api/v1/demandas com produto, unidade KG, quantidade 1.00 e destino GO")
    else:
        add("compra-demanda", "escrita:demanda", "Comprador consegue criar uma demanda", "nao_testado")

    add("banco-de-dados", "bdsd:aceitacao", "Scripts de aceitação do BDSD em banco descartável", "nao_testado",
        "Ainda não automatizado na rodada diária; validação manual da dupla.")
    return v


def status_grupo(vs):
    c = Counter(x["status"] for x in vs)
    if c["falhou"]:
        return "vermelho"
    if c["aviso"] or c["inconclusivo"] or not c["passou"]:
        return "amarelo"
    return "verde"


# ---------------------------------------------------------------------------
# 2. Comparação com o dia anterior
# ---------------------------------------------------------------------------

def comparar(hoje, ontem):
    if not ontem:
        return None
    antes = {x["id"]: x["status"] for x in ontem["verificacoes"]}
    mud = []
    for x in hoje:
        a = antes.get(x["id"])
        if a and a != x["status"]:
            mud.append({**x, "antes": a})
        elif a is None:
            mud.append({**x, "antes": "novo"})
    return mud


# ---------------------------------------------------------------------------
# 3. Escrita dos relatórios
# ---------------------------------------------------------------------------

def tabela(linhas, cab):
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    for l in linhas:
        out.append("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", " ") for c in l) + " |")
    return "\n".join(out)


def bloco_commits(cm, limite=40):
    if cm is None:
        return "_Não foi possível ler os commits deste grupo._"
    if not cm:
        return "Nenhum commit na `main` neste dia."
    linhas = [(c["hora"], f"`{c['sha']}`", c["autor"], c["mensagem"][:110]) for c in sorted(cm, key=lambda c: c["data"])]
    extra = f"\n\n_E mais {len(linhas) - limite} commit(s)._" if len(linhas) > limite else ""
    return tabela(linhas[:limite], ["Hora", "Commit", "Autor", "Mensagem"]) + extra


def log_do_dia(dia):
    arq = RAIZ_QA / "log-dados-criados.jsonl"
    if not arq.exists():
        return []
    out = []
    for l in arq.read_text(encoding="utf-8").splitlines():
        if l.strip():
            x = json.loads(l)
            if x["quando"].startswith(dia.isoformat()):
                out.append(x)
    return out


def bloco_log(itens):
    if not itens:
        return "Nenhum dado foi criado pelo QA neste dia."
    linhas = [(x["quando"][11:19], x["acao"], x.get("recurso", ""), x.get("id") or "—", x.get("perfil", ""),
               x.get("rota", ""), x.get("detalhe") or x.get("observacao") or (f"status {x.get('status')}" if x.get("status") else ""))
              for x in itens]
    return tabela(linhas, ["Hora", "Ação", "Recurso", "Id", "Perfil", "Rota", "Observação"])


def grade(telas, prefixo):
    itens = "".join(f"<figure><img src='{prefixo}{t['arquivo']}'><figcaption>{t['tela']}</figcaption></figure>" for t in telas)
    return f"<div class='grade'>{itens}</div>"


def videos_extra(pasta, prefixo):
    """Vídeos salvos à mão em evidencias/ (ex.: demonstração gravada pelo Claude). Sobrevivem à regeração."""
    ev = pasta / "evidencias"
    vids = sorted(ev.rglob("*.mp4")) if ev.exists() else []
    if not vids:
        return []
    md = ["## Vídeos de evidência", ""]
    for v in vids:
        rel = v.relative_to(ev).as_posix()
        leia = v.parent / "LEIA-ME.md"
        md.append(f"- [{rel}]({prefixo}{rel})" + (f" (ver [LEIA-ME]({prefixo}{leia.relative_to(ev).as_posix()}))" if leia.exists() and leia.parent != ev else ""))
    return md + [""]


def rel_grupo(g, vs, cm, mud, dia, telas, pasta):
    st = status_grupo(vs)
    c = Counter(x["status"] for x in vs)
    falhas = [x for x in vs if x["status"] == "falhou"]
    avisos = [x for x in vs if x["status"] in ("aviso", "inconclusivo", "nao_testado")]
    md = [f"# Relatório diário de QA — {g['nome']}",
          f"<p class='meta'>Dia: {br(dia)} · Gerado em: {agora()[:16].replace('T', ' ')} · Repositório: {g['repo']}<br>"
          f"Responsáveis no QA: {', '.join(g['qa'])}</p>",
          "",
          "## Resumo",
          f"**Situação:** {SEMAFORO[st]}",
          "",
          f"Foram feitas **{len(vs)} verificações** automáticas no ambiente da AWS de integração: "
          f"{c['passou']} passaram, {c['falhou']} falharam, {c['aviso']} com atenção, "
          f"{c['inconclusivo']} inconclusivas e {c['nao_testado']} ainda sem teste automático.",
          ""]
    if falhas:
        linhas = []
        for n, x in enumerate(falhas, 1):
            det, _, cid = x["detalhe"].partition(" (correlation_id ")
            cod = det.replace("Respondeu ", "").split(":")[0].split(" ")[0].strip(".")
            curto = {"500": "500 erro interno", "404": "404 rota não existe", "401": "401 não autenticado",
                     "400": "400 pedido inválido"}.get(cod, det[:60])
            linhas.append((n, x["titulo"].replace("**", ""), curto, cid.strip("`)") or "—"))
        md += ["## O que precisa de correção",
               "Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. "
               "O correlation_id localiza o erro nos logs do serviço (CloudWatch).", "",
               tabela(linhas, ["#", "Verificação", "Resultado", "correlation_id"]), ""]
    md += ["## O que mudou no código hoje", bloco_commits(cm), ""]
    md += ["## Mudanças em relação ao dia anterior"]
    if mud is None:
        md += ["Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias."]
    else:
        mm = [x for x in mud if x["grupo"] == g["id"]]
        md += [tabela([(x["titulo"], ROTULO.get(x["antes"], x["antes"]), ROTULO[x["status"]]) for x in mm],
                      ["Verificação", "Antes", "Agora"]) if mm else "Nenhuma mudança de resultado em relação ao dia anterior."]
    md += ["", "## Todas as verificações",
           tabela([(ROTULO[x["status"]], x["titulo"], x["detalhe"]) for x in vs], ["Resultado", "Verificação", "Detalhe"]), ""]
    if avisos:
        md += ["## Pontos de atenção", ""] + [f"- **{x['titulo']}:** {x['detalhe'] or ROTULO[x['status']]}" for x in avisos] + [""]
    if g["id"] == "ux-ui" and telas:
        md += ["## Evidências (telas)", ""]
        for t in telas:
            pass
        md += [grade(telas, "../evidencias/"), ""]
    md += videos_extra(pasta, "../evidencias/")
    md += ["## Como ler este relatório",
           "- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.",
           "- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).",
           "- **Atenção:** funciona, mas há algo a melhorar.",
           "- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.",
           "",
           f"Dúvidas ou correções sobre este relatório: falar com {', '.join(g['qa'])} (grupo de QA)."]
    return "\n".join(md), st


def rel_qa(dia, por_grupo, commits, mud, logs):
    md = [f"# Relatório diário do grupo de QA", f"<p class='meta'>Dia: {br(dia)} · Gerado em: {agora()[:16].replace('T', ' ')}</p>", "",
          "Este relatório é interno: diz o que cada dupla precisa validar à mão a partir da rodada automática.", "",
          "## Quadro geral",
          tabela([(g["nome"], SEMAFORO[por_grupo[g["id"]]["status"]],
                   len((commits.get(g["id"]) or {}).get("commits") or []),
                   sum(1 for x in por_grupo[g["id"]]["vs"] if x["status"] == "falhou"),
                   ", ".join(n.split()[0] for n in g["qa"])) for g in GRUPOS],
                 ["Grupo", "Situação", "Commits no dia", "Falhas", "Dupla de QA"]), ""]
    duplas = defaultdict(list)
    for g in GRUPOS:
        duplas[" e ".join(g["qa"])].append(g)
    for nomes, gs in duplas.items():
        md += [f"## {nomes}", ""]
        for g in gs:
            pg = por_grupo[g["id"]]
            n_cm = len((commits.get(g["id"]) or {}).get("commits") or [])
            falhas = [x for x in pg["vs"] if x["status"] == "falhou"]
            md += [f"### {g['nome']} — {SEMAFORO[pg['status']]}",
                   f"{n_cm} commit(s) no dia. {len(falhas)} falha(s) automática(s). Relatório do grupo: `grupos/{g['id']}-{dia.isoformat()}.pdf`.", ""]
            tarefas = []
            for x in falhas[:8]:
                tarefas.append(f"- [ ] Confirmar a falha: **{x['titulo']}** — {x['detalhe']}")
            if len(falhas) > 8:
                tarefas.append(f"- [ ] Mais {len(falhas) - 8} falha(s) no relatório do grupo")
            if n_cm or falhas:
                tarefas += [f"- [ ] {t}" for t in VALIDACAO_MANUAL[g["id"]]]
            else:
                tarefas.append("- [ ] Sem commits nem falhas: nada novo para validar hoje.")
            if g["id"] == "fornecimento-produtos":
                tarefas.append("- [ ] Montar a matriz de rastreabilidade (é o único grupo sem matriz)")
            md += tarefas + ["", "Registrar o resultado em "
                             f"`{g['docs_qa']}/` com o commit testado, os passos, o esperado, o obtido e a evidência.", ""]
    md += ["## Dados criados no ambiente pelo QA", bloco_log(logs), "",
           "## Lembretes",
           "- A AWS liga às 09:50 e desliga às 00:00. Testes manuais só nesse intervalo.",
           "- Falha marcada como **inconclusiva** não deve ser reportada ao grupo como defeito.",
           "- Dados criados por teste levam o prefixo `QA-AUTO` e ficam no log `qa-diario/log-dados-criados.jsonl`."]
    return "\n".join(md)


def rel_professor(dia, por_grupo, commits, mud, logs, aws, telas):
    total = [x for g in GRUPOS for x in por_grupo[g["id"]]["vs"]]
    c = Counter(x["status"] for x in total)
    n_cm = sum(len((commits.get(g["id"]) or {}).get("commits") or []) for g in GRUPOS)
    saude = (aws or {}).get("saude", {})
    servs = ((saude.get("checks") or {}).get("services") or {})
    up = sum(1 for s in servs.values() if s.get("status") == "UP")
    capa = [f"# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — {dia.strftime('%d/%m/%Y')}",
            "<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: " + PROFESSOR + "<br>"
            "Grupo de QA: " + ", ".join(INTEGRANTES) + "</p>", ""]
    md = capa + [
        "## 1. Resumo",
        f"Em {br(dia)}, a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente de integração da AWS e o banco recriado do zero. "
        f"Os 8 grupos fizeram **{n_cm} commits** na branch principal. "
        f"{up} de {len(servs) or 9} microsserviços responderam à verificação de saúde. "
        f"Das **{len(total)} verificações**, {c['passou']} passaram, {c['falhou']} falharam, "
        f"{c['aviso']} pedem atenção e {c['inconclusivo'] + c['nao_testado']} ficaram inconclusivas ou sem teste automático.",
        "",
        "## 2. Situação por grupo",
        tabela([(g["nome"], SEMAFORO[por_grupo[g["id"]]["status"]],
                 len((commits.get(g["id"]) or {}).get("commits") or []),
                 sum(1 for x in por_grupo[g["id"]]["vs"] if x["status"] == "passou"),
                 sum(1 for x in por_grupo[g["id"]]["vs"] if x["status"] == "falhou")) for g in GRUPOS],
               ["Grupo", "Situação", "Commits", "Passou", "Falhou"]),
        "",
        "**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou.",
        "",
        "## 3. Integração entre os serviços",
    ]
    integ = []
    integ.append(("Banco PostgreSQL (RDS)", ROTULO[next((x["status"] for x in total if x["id"] == "saude:database"), "inconclusivo")]))
    integ.append(("Mensageria Redpanda (Kafka)", ROTULO[next((x["status"] for x in total if x["id"] == "saude:redpanda"), "inconclusivo")]))
    integ.append(("Microsserviços no ar", f"{up} de {len(servs) or 9}"))
    logins = [x for x in total if x["id"].startswith("login:")]
    integ.append(("Login com as contas de teste", f"{sum(1 for x in logins if x['status'] == 'passou')} de {len(logins)}"))
    ctx = [x for x in total if x["id"].startswith("contexto:")]
    integ.append(("Troca de empresa e perfil", f"{sum(1 for x in ctx if x['status'] == 'passou')} de {len(ctx)}"))
    esc = next((x for x in total if x["id"] == "escrita:demanda"), None)
    integ.append(("Gravar dados de negócio (criar demanda)", ROTULO[esc["status"]] if esc else "Não testado"))
    pl = [x for x in total if x["id"].startswith("portal:login:")]
    integ.append(("Login pelo portal web", f"{sum(1 for x in pl if x['status'] == 'passou')} de {len(pl)} contas"))
    pdemo = next((x for x in total if x["id"] == "portal:demo"), None)
    integ.append(("Portal web mostra dados das APIs", "Sim" if not pdemo or pdemo["status"] == "passou" else f"Em parte: {pdemo['detalhe']}"))
    md += [tabela(integ, ["Item", "Situação"]), ""]
    falhas = [x for x in total if x["status"] == "falhou"]
    md += ["## 4. Principais falhas encontradas"]
    if falhas:
        agrup = defaultdict(list)
        for x in falhas:
            agrup[x["grupo"]].append(x)
        nomes = {g["id"]: g["nome"] for g in GRUPOS}
        for gid, xs in agrup.items():
            md += [f"**{nomes[gid]}** ({len(xs)}):", ""]
            vistos = set()
            for x in xs:
                chave = x["detalhe"].split(" (correlation_id")[0] + x["titulo"].split(" como ")[0]
                if chave in vistos:
                    continue
                vistos.add(chave)
                md.append(f"- {x['titulo'].split(' como ')[0]}: {x['detalhe'].split(' (correlation_id')[0]}")
            md.append("")
    else:
        md += ["Nenhuma falha automática neste dia.", ""]
    md += ["## 5. Evolução em relação ao dia anterior"]
    if mud is None:
        md += ["Primeiro relatório da série: serve de linha de base para os próximos dias.", ""]
    else:
        melhor = [x for x in mud if x["antes"] in ("falhou", "inconclusivo") and x["status"] == "passou"]
        pior = [x for x in mud if x["antes"] == "passou" and x["status"] == "falhou"]
        md += [f"- Corrigido desde ontem: **{len(melhor)}**", f"- Quebrou desde ontem: **{len(pior)}**",
               f"- Verificações novas: **{sum(1 for x in mud if x['antes'] == 'novo')}**", ""]
    md += ["## 6. Commits por grupo no dia",
           tabela([(g["nome"], len((commits.get(g["id"]) or {}).get("commits") or []),
                    (((commits.get(g["id"]) or {}).get("ultimo") or {}).get("sha") or "—")) for g in GRUPOS],
                  ["Grupo", "Commits", "Último commit"]), ""]
    if telas:
        md += ["## 7. Evidências"]
        for t in telas:
            pass
        md += [grade(telas, "evidencias/"), ""]
    md += videos_extra(SAIDA_RAIZ / str(dia), "evidencias/")
    md += ["## 8. Dados criados pelo QA no ambiente", bloco_log(logs), "",
           "## 9. Metodologia e limitações",
           "- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.",
           "- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.",
           "- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.",
           "- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.",
           "- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.",
           "", "Relatórios detalhados de cada grupo: pasta `grupos/` deste dia."]
    return "\n".join(md)


# ---------------------------------------------------------------------------
# 4. PDF (Chrome via Playwright)
# ---------------------------------------------------------------------------

CSS = """
@page { size: A4; }
body { font-family: Menlo, Consolas, 'Courier New', monospace; font-size: 8pt; line-height: 1.35; color: #000; margin: 0; }
h1 { font-size: 10.5pt; margin: 0 0 4px; padding-bottom: 3px; border-bottom: 1px solid #000; }
h2 { font-size: 9pt; margin: 12px 0 4px; text-transform: uppercase; }
h2::before { content: "## "; }
h3 { font-size: 8.5pt; margin: 9px 0 3px; }
p { margin: 3px 0; } ul, ol { margin: 3px 0; padding-left: 16px; } li { margin: 1px 0; }
.meta { font-size: 7.5pt; margin-bottom: 6px; }
table { border-collapse: collapse; width: 100%; margin: 4px 0 8px; font-size: 7.5pt; }
tr { page-break-inside: avoid; }
th { text-align: left; border-top: 1px solid #000; border-bottom: 1px solid #000; padding: 2px 4px; font-weight: bold; }
td { border-bottom: 1px dotted #999; padding: 2px 4px; vertical-align: top; }
code { font-family: inherit; font-size: inherit; }
strong { font-weight: bold; }
.st-r { color: #c00000; font-weight: bold; } .st-a { color: #b8860b; font-weight: bold; } .st-v { color: #007a1f; font-weight: bold; }
.grade { display: grid; grid-template-columns: repeat(3, 1fr); gap: 6px; margin: 4px 0; }
figure { margin: 0; page-break-inside: avoid; }
figure img { width: 100%; height: 6.2cm; object-fit: cover; object-position: top; border: 1px solid #000; display: block; }
figcaption { font-size: 7pt; margin-top: 1px; }
"""


def para_pdf(md_texto, destino_md: Path, titulo):
    destino_md.write_text(md_texto, encoding="utf-8")
    html = markdown.markdown(md_texto, extensions=["tables", "sane_lists"])
    html_path = destino_md.with_suffix(".html")
    html_path.write_text(f"<!doctype html><html lang='pt-BR'><head><meta charset='utf-8'><title>{titulo}</title>"
                         f"<style>{CSS}</style></head><body>{html}</body></html>", encoding="utf-8")
    return html_path


def imprimir(htmls):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        nav = pw.chromium.launch(channel="chrome", headless=True)
        pg = nav.new_page()
        for h in htmls:
            pg.goto(h.as_uri(), wait_until="load")
            pg.pdf(path=str(h.with_suffix(".pdf")), format="A4", print_background=True,
                   display_header_footer=True, header_template="<span></span>",
                   footer_template="<div style='font-family:Menlo,monospace;font-size:7px;width:100%;text-align:right;padding-right:1cm;'>"
                                   "<span class='pageNumber'></span> / <span class='totalPages'></span></div>",
                   margin={"top": "0.9cm", "bottom": "1cm", "left": "1cm", "right": "1cm"})
            h.unlink()
        nav.close()


def main():
    dia = datetime.fromisoformat(sys.argv[1]).date() if len(sys.argv) > 1 else (datetime.now(TZ) - timedelta(days=1)).date()
    bruto = RAIZ_QA / "dados-brutos" / dia.isoformat()
    aws = ler(bruto / "aws.json")
    escrita = ler(bruto / "escrita-demanda.json")
    seguranca = ler(bruto / "seguranca.json")
    infrabd = ler(bruto / "infra-bd.json")
    commits = (ler(bruto / "commits.json") or {}).get("grupos", {})
    vs = verificacoes(aws, escrita) + ((seguranca or {}).get("verificacoes") or []) + ((infrabd or {}).get("verificacoes") or [])
    ontem = ler(SAIDA_RAIZ / (dia - timedelta(days=1)).isoformat() / "resultado.json")
    mud = comparar(vs, ontem)

    pasta = SAIDA_RAIZ / dia.isoformat()
    (pasta / "grupos").mkdir(parents=True, exist_ok=True)
    ev = pasta / "evidencias"
    ev.mkdir(exist_ok=True)
    telas = [t for t in ((aws or {}).get("telas") or []) if t.get("arquivo")]
    for t in telas:
        shutil.copy2(bruto / "prints" / t["arquivo"], ev / t["arquivo"])
    for nome in ("aws.json", "commits.json", "escrita-demanda.json", "seguranca.json", "infra-bd.json"):
        if (bruto / nome).exists():
            shutil.copy2(bruto / nome, ev / nome)
    if (bruto / "banco").is_dir():
        shutil.copytree(bruto / "banco", ev / "banco", dirs_exist_ok=True)
    logs = log_do_dia(dia)

    dia_str = dia.isoformat()
    por_grupo = {}
    htmls = []
    for g in GRUPOS:
        gvs = [x for x in vs if x["grupo"] == g["id"]]
        md, st = rel_grupo(g, gvs, (commits.get(g["id"]) or {}).get("commits"), mud, dia, telas, pasta)
        por_grupo[g["id"]] = {"status": st, "vs": gvs}
        htmls.append(para_pdf(md, pasta / "grupos" / f"{g['id']}-{dia_str}.md", f"QA — {g['nome']} ({dia_str})"))
    htmls.append(para_pdf(rel_qa(dia, por_grupo, commits, mud, logs), pasta / f"qa-{dia_str}.md", f"QA — grupo de QA ({dia_str})"))
    htmls.append(para_pdf(rel_professor(dia, por_grupo, commits, mud, logs, aws, telas), pasta / f"professor-{dia_str}.md",
                          f"QA — status report diário ({dia_str})"))
    imprimir(htmls)
    (pasta / "resultado.json").write_text(json.dumps(
        {"dia": dia.isoformat(), "gerado_em": agora(), "status": {k: v["status"] for k, v in por_grupo.items()},
         "verificacoes": vs}, ensure_ascii=False, indent=2), encoding="utf-8")
    print("Relatórios em", pasta)
    for g in GRUPOS:
        print(f"  {g['nome']}: {por_grupo[g['id']]['status']}")


if __name__ == "__main__":
    main()
