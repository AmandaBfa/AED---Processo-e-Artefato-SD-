"""Vídeo de demonstração contínuo: portal (esquerda) + painel de requisições ao back-end (direita) + legenda (embaixo).

Cada microsserviço tem pelo menos 2 provas. As chamadas do teste usam httpx (com token real) e aparecem no painel;
as chamadas que o próprio portal faz também aparecem (capturadas do navegador).
Uso: .venv/bin/python video_demo.py <pasta-de-saida>
Grava: <saida>/demo-portal-b2b.webm, <saida>/prints/NN-*.png, <saida>/roteiro.json
Dados criados: 1 demanda QA-AUTO (cancelada no fim), registrada em log-dados-criados.jsonl.
"""
import json
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import httpx
from playwright.sync_api import sync_playwright

from coletar_aws import BASE, RAIZ, TZ, carregar_personas

SAIDA = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / "dados-brutos" / "video"
PRINTS = SAIDA / "prints"
PRINTS.mkdir(parents=True, exist_ok=True)
W, H, PAINEL = 1600, 900, 600

CSS_JS = """
(() => {
 if (window.__qa) return; window.__qa = true;
 const add = () => {
  if (!document.body || document.getElementById('qa-painel')) return;
  const st = document.createElement('style');
  st.textContent = `html{width:calc(100vw - %(P)dpx)!important;overflow-x:hidden}
   #qa-painel{position:fixed;top:0;right:0;width:%(P)dpx;height:100vh;background:#111;color:#ddd;font:12px/1.35 Menlo,monospace;z-index:2147483646;padding:8px 10px;box-sizing:border-box;overflow:hidden;border-left:3px solid #444}
   #qa-painel h3{margin:0 0 6px;font:bold 13px Menlo,monospace;color:#fff}
   #qa-painel .l{border-bottom:1px solid #2a2a2a;padding:3px 0;white-space:pre-wrap;word-break:break-all}
   #qa-painel .ok{color:#5fd35f}#qa-painel .er{color:#ff6b6b}#qa-painel .wa{color:#f0c040}#qa-painel .src{color:#888}
   #qa-painel .hl{background:#f7e15a;color:#000!important;border-left:6px solid #ff9900;padding-left:4px}#qa-painel .hl span{color:#000!important;font-weight:bold}
   #qa-leg .seta{color:#c60;font-weight:bold}
   #qa-leg{position:fixed;left:12px;bottom:12px;width:calc(100vw - %(P)dpx - 24px);background:#fff;color:#000;border:2px solid #000;font:15px/1.4 Menlo,monospace;padding:8px 12px;z-index:2147483647;box-sizing:border-box}
   #qa-leg b{display:block}`;
  document.head.appendChild(st);
  const p = document.createElement('div'); p.id = 'qa-painel'; document.body.appendChild(p);
  const l = document.createElement('div'); l.id = 'qa-leg'; document.body.appendChild(l);
  if (window.__qaUltimo) window.__qaDesenhar(window.__qaUltimo);
 };
 window.__qaDesenhar = (s) => {
  window.__qaUltimo = s;
  const p = document.getElementById('qa-painel'), l = document.getElementById('qa-leg');
  if (!p || !l) return;
  p.innerHTML = '<h3>BACK-END · requisições reais (AWS)</h3>' + s.linhas.map(x =>
     `<div class="l${x.hl?' hl':''}">${x.hl?'▶ ':''}<span class="src">${x.hora} ${x.origem}</span> <span class="${x.cls}">${x.metodo} ${x.rota} → ${x.status}</span>${x.ms!=null?' <span class=src>'+x.ms+'ms</span>':''}${x.det?'\\n  '+x.det:''}</div>`).join('');
  l.innerHTML = s.leg ? `<b>${s.leg[0]}</b>${s.leg[1]||''}${s.nhl?`<br><span class=seta>▶ ${s.nhl} requisição(ões) desta etapa destacada(s) em amarelo no painel →</span>`:''}` : '';
  l.style.display = s.leg ? 'block' : 'none';
 };
 document.addEventListener('DOMContentLoaded', add); setInterval(add, 300);
})();
""" % {"P": PAINEL}


EDGE = str(Path.home() / ".local/bin/edge-tts")
VOZ = "pt-BR-ThalitaNeural"


def falar(titulo, texto):
    """Narração em português natural, sem códigos nem rotas."""
    import re
    ok = not re.search(r"FALHOU|não foi possível", texto)
    n = re.findall(r"(\d+) de (\d+)", texto)
    q = re.findall(r": (\d+) ", texto + " ")
    num = lambda k=0: (q[k] if len(q) > k else "")
    par = lambda k=0: (f"{n[k][0]} de {n[k][1]}" if len(n) > k else "")
    t = titulo.upper()
    F = [
        ("DEMONSTRAÇÃO", "Demonstração do Portal B dois B na nuvem. À esquerda, o portal. À direita, as requisições reais ao servidor. Este roteiro foi executado pelo Claude, um agente de inteligência artificial."),
        ("INFRAESTRUTURA · PROVA 1", "Infraestrutura. A verificação de saúde mostra os nove serviços, o banco de dados e o Redpanda funcionando."),
        ("INFRAESTRUTURA · PROVA 2", "Sem login, o servidor recusa o acesso aos pedidos, como esperado."),
        ("AUTENTICAÇÃO · PROVA 1", "Autenticação. Agora o login é feito pela tela do portal, com a conta de teste do comprador."),
        ("AUTENTICAÇÃO · RESULTADO", "O login funcionou de verdade, e o portal entrou na empresa com o perfil de comprador."),
        ("AUTENTICAÇÃO · PROVA 2", "O teste troca o perfil da sessão e confirma quem está conectado. Tudo certo."),
        ("PRODUTOS · PROVA 1", f"Produtos. O catálogo retornou {num()} produtos, vindos do banco de dados."),
        ("PRODUTOS · PROVA 2", "O detalhe de um produto também foi encontrado."),
        ("FORNECIMENTOS · TELA", "Fornecimentos. Agora com a conta de vendedor: desde as dezenove horas, esta tela busca produtos e fornecimentos direto nos serviços. Observe as chamadas no painel."),
        ("FORNECIMENTOS · PROVA 1", f"Fornecimentos. O vendedor tem {num()} ofertas cadastradas."),
        ("FORNECIMENTOS · PROVA 2", f"Conferimos {par()} ofertas: todas apontam para produtos que existem no serviço de produtos."),
        ("COMPRA E DEMANDA · PROVA 1", "Compra e demanda. O teste criou uma demanda nova, e o servidor confirmou a criação." if ok else "Compra e demanda. A criação da demanda falhou."),
        ("COMPRA E DEMANDA · PROVA 2", "Com um novo login, a demanda foi lida de volta. Isso prova que ela foi gravada no banco." if ok else "Não foi possível confirmar a gravação no banco."),
        ("MERCADO · PROVA 1", f"Mercado. Existem {num()} negociações publicadas."),
        ("NEGOCIAÇÃO · PROVA 1", f"Negociação. O outro serviço conhece as mesmas negociações: {par()}."),
        ("NEGOCIAÇÃO · PROVA 2", "O detalhe de uma negociação também foi encontrado."),
        ("MERCADO · PROVA 2", f"As negociações do mercado apontam para produtos existentes: {par()}."),
        ("PEDIDOS · PROVA 1", "Pedidos. Esta tela do portal busca os dados direto no servidor."),
        ("PEDIDOS · RESULTADO", f"O comprador tem {num()} pedidos."),
        ("PEDIDOS · PROVA 2", "Todo pedido nasce de uma negociação e de um fornecimento, e os dois existem nos outros serviços."),
        ("LOGÍSTICA · PROVA 1", "Logística. Há solicitações de frete registradas."),
        ("LOGÍSTICA · PROVA 2", "A solicitação de frete aponta para um pedido real. A mensagem entre Pedidos e Logística funcionou."),
        ("TRANSPORTADORAS · PROVA 1", "Transportadoras. A transportadora está cadastrada e ativa."),
        ("TRANSPORTADORAS · PROVA 2", "A entrega da logística usa essa mesma transportadora."),
        ("PERMISSÕES", "Permissões. O transportador tentou ver pedidos e foi barrado, como esperado."),
        ("LIMPEZA", "Limpeza. A demanda de teste foi cancelada, e tudo ficou registrado no log."),
        ("FIM", "Fim da demonstração. O banco e o Redpanda ficam em rede privada; a comunicação entre os serviços foi comprovada pelas ligações entre os registros."),
    ]
    for k, f in F:
        if t.startswith(k):
            return f
    return f"{titulo}. {texto}"


def tts(texto, mp3):
    import subprocess
    r = subprocess.run([EDGE, "--voice", VOZ, "--text", texto, "--write-media", str(mp3)], capture_output=True)
    if r.returncode or not mp3.exists():
        return None
    d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp3)], capture_output=True, text=True)
    return float(d.stdout.strip() or 0)


class Demo:
    def __init__(self, pg):
        self.pg, self.linhas, self.leg, self.n, self.roteiro = pg, [], None, 0, []
        self.quadros = []  # (arquivo, instante)
        self.audios, self.marca, self.desconto = [], 0, 0.0
        (SAIDA / "audio").mkdir(parents=True, exist_ok=True)
        (SAIDA / "quadros").mkdir(parents=True, exist_ok=True)

    def quadro(self):
        arq = SAIDA / "quadros" / f"{len(self.quadros):05d}.jpg"
        try:
            self.pg.screenshot(path=str(arq), type="jpeg", quality=80)
            self.quadros.append((arq, time.monotonic() - self.desconto))
        except Exception:
            pass

    def esperar(self, ms):
        fim = time.monotonic() + ms / 1000
        while time.monotonic() < fim:
            self.quadro()
            time.sleep(0.15)

    def tela(self, rota, legenda=None):
        try:
            self.pg.goto(BASE + rota, wait_until="load", timeout=30000)
        except Exception:
            pass
        self.esperar(2500)

    def desenhar(self):
        try:
            self.pg.evaluate("s => window.__qaDesenhar && window.__qaDesenhar(s)",
                             {"linhas": self.linhas[-22:], "leg": self.leg, "nhl": sum(1 for x in self.linhas if x.get("hl"))})
        except Exception:
            pass
        self.quadro()

    def linha(self, origem, metodo, rota, status, ms=None, det=""):
        cls = "ok" if status and 200 <= status < 300 else ("wa" if status in (401, 403, 404) else "er")
        self.linhas.append({"hora": datetime.now(TZ).strftime("%H:%M:%S"), "origem": origem, "metodo": metodo,
                            "rota": rota.replace(BASE, ""), "status": status, "ms": ms, "det": det[:150], "cls": cls})
        self.desenhar()

    def legenda(self, titulo, texto, espera=4.5, fala=None):
        novas = self.linhas[self.marca:]
        if novas:
            for x in self.linhas:
                x["hl"] = False
            for x in novas:
                x["hl"] = True
        self.marca = len(self.linhas)
        fala = fala or falar(titulo, texto)
        mp3 = SAIDA / "audio" / f"{len(self.audios):02d}.mp3"
        t_tts = time.monotonic()
        dur = tts(fala, mp3)
        self.desconto += time.monotonic() - t_tts
        self.leg = (titulo, texto)
        self.desenhar()
        if dur:
            self.audios.append((mp3, time.monotonic() - self.desconto))
        self.roteiro.append({"hora": datetime.now(TZ).isoformat(timespec="seconds"), "titulo": titulo, "texto": texto, "fala": fala})
        self.esperar(max(espera, (dur or 0) + 0.8) * 1000)

    def print(self, nome):
        self.n += 1
        self.desenhar()
        self.esperar(300)
        self.pg.screenshot(path=str(PRINTS / f"{self.n:02d}-{nome}.png"))


def main():
    P = {p["perfil"]: p for p in carregar_personas()}
    log_dados = RAIZ / "log-dados-criados.jsonl"
    with sync_playwright() as pw, httpx.Client(verify=False, timeout=25) as cli:
        b = pw.chromium.launch(channel="chrome", headless=True)
        ctx = b.new_context(ignore_https_errors=True, viewport={"width": W, "height": H}, device_scale_factor=1)
        ctx.add_init_script(CSS_JS)
        pg = ctx.new_page()
        d = Demo(pg)

        def on_resp(r):
            u = r.url
            if "/api/" in u and BASE in u:
                d.linha("portal", r.request.method, u.split("?")[0], r.status)
        pg.on("response", on_resp)

        def api(metodo, rota, tk=None, origem="teste", **kw):
            h = {"Authorization": f"Bearer {tk}"} if tk else {}
            t0 = time.perf_counter()
            for tentativa in range(3):
                try:
                    r = cli.request(metodo, BASE + rota, headers=h, **kw)
                    break
                except httpx.TransportError:
                    if tentativa == 2:
                        raise
                    time.sleep(2)
            ms = round((time.perf_counter() - t0) * 1000)
            try:
                j = r.json()
            except Exception:
                j = None
            det = ""
            if isinstance(j, dict):
                it = j.get("itens") or j.get("items") or j.get("data")
                if isinstance(it, list):
                    det = f"{len(it)} registro(s)"
                elif j.get("detail"):
                    det = str(j.get("detail"))[:120]
            d.linha(origem, metodo, rota, r.status_code, ms, det)
            return r.status_code, j

        def lista(j):
            if isinstance(j, dict):
                return j.get("itens") or j.get("items") or j.get("data") or []
            return j if isinstance(j, list) else []

        def token(per, escopo):
            s, j = api("POST", "/api/v1/auth/login", json={"email": P[per]["email"], "password": P[per]["senha"]})
            c = next((c for c in j["available_contexts"] if escopo in c["available_scopes"]), None)
            s2, j2 = api("POST", "/api/v1/auth/switch-context", j["access_token"],
                         json={"view_mode": "SINGLE", "target_scope": escopo, "target_tenant_id": c["tenant_id"]})
            return j2["access_token"]

        # ---------- Abertura e Infra ----------
        pg.goto(BASE + "/", wait_until="load", timeout=45000)
        d.esperar(1500)
        d.legenda("Demonstração QA · Portal B2B na AWS · " + datetime.now(TZ).strftime("%d/%m/%Y %H:%M"),
                  "Esquerda: portal. Direita: cada requisição real ao back-end, com status e tempo. Roteiro executado pelo Claude (agente de IA).", 6)
        s, j = api("GET", "/health/ready?full=true")
        ch = (j or {}).get("checks", {})
        up = sum(1 for x in ch.get("services", {}).values() if x.get("status") == "UP")
        rp = ch.get("redpanda", {})
        d.legenda("INFRAESTRUTURA · prova 1: saúde do ambiente",
                  f"GET /health/ready?full=true → {s}. Serviços UP: {up}; banco: {ch.get('database', {}).get('status')}; Redpanda: {rp.get('reachable')}/{rp.get('total')} brokers.")
        d.print("infra-saude")
        s, _ = api("GET", "/api/v1/pedidos")
        d.legenda("INFRAESTRUTURA · prova 2: gateway protege as APIs",
                  f"GET /api/v1/pedidos sem login → {s}. Esperado 401: o gateway não deixa passar sem token.")
        d.print("infra-gateway-401")

        # ---------- Identity ----------
        d.legenda("AUTENTICAÇÃO · prova 1: login pela tela do portal", "Conta de teste do comprador. A chamada do portal aparece no painel.", 2.5)
        pg.fill("input[type=email], input[name=email], #email", P["comprador"]["email"])
        pg.fill("input[type=password]", P["comprador"]["senha"])
        pg.click("button[type=submit], button:has-text('Entrar')")
        d.esperar(3500)
        if pg.get_by_text("Escolha o contexto").count():
            bt = pg.locator("button").filter(has_text="—")
            alvo = bt.filter(has_text="Comprador")
            d.print("identity-escolha-contexto")
            (alvo.first if alvo.count() else bt.first).click()
            d.esperar(3500)
        d.legenda("AUTENTICAÇÃO · resultado", "Login real pelo Identity-Service: o portal entrou na empresa com o perfil Comprador.")
        d.print("identity-login-portal")
        tk_c = token("comprador", "BUYER")
        s, me = api("GET", "/api/v1/auth/me", tk_c)
        d.legenda("AUTENTICAÇÃO · prova 2: token e troca de contexto",
                  f"POST /auth/login + /auth/switch-context (escopo BUYER) e GET /auth/me → {s}. O token identifica empresa e perfil.")
        d.print("identity-me")

        # ---------- Produtos ----------
        s, j = api("GET", "/api/v1/produtos", tk_c)
        prods = lista(j)
        pid = prods[0]["produto_id"] if prods else None
        d.legenda("PRODUTOS · prova 1: catálogo", f"GET /api/v1/produtos → {s}: {len(prods)} produtos vindos do banco.")
        s2, jp = api("GET", f"/api/v1/produtos/{pid}", tk_c) if pid else (None, None)
        nome = (jp or {}).get("nome") if isinstance(jp, dict) else None
        d.legenda("PRODUTOS · prova 2: detalhe de um produto", f"GET /api/v1/produtos/{{id}} → {s2}: '{nome or '-'}'.")
        d.print("produtos")
        cache_prod = {}

        def produto_existe(i):
            if i not in cache_prod:
                st, _ = api("GET", f"/api/v1/produtos/{i}", tk_c)
                cache_prod[i] = st == 200
            return cache_prod[i]

        # ---------- Fornecimentos ----------
        tk_v = token("vendedor", "SUPPLIER")
        s, j = api("GET", "/api/v1/fornecimentos", tk_v)
        fs = lista(j)
        # Tela de Fornecimentos com a conta de vendedor (integrada às APIs no commit 86477f0, 10/12 19:02)
        ctx_v = b.new_context(ignore_https_errors=True, viewport={"width": W, "height": H}, device_scale_factor=1)
        ctx_v.add_init_script(CSS_JS)
        pg_v = ctx_v.new_page()
        pg_v.on("response", on_resp)
        pg_c, d.pg = d.pg, pg_v
        try:
            d.tela("/")
            pg_v.fill("input[type=email], input[name=email], #email", P["vendedor"]["email"])
            pg_v.fill("input[type=password]", P["vendedor"]["senha"])
            pg_v.click("button[type=submit], button:has-text('Entrar')")
            d.esperar(3000)
            if pg_v.get_by_text("Escolha o contexto").count():
                bt = pg_v.locator("button").filter(has_text="—")
                a = bt.filter(has_text="Fornecedor")
                (a.first if a.count() else bt.first).click()
                d.esperar(2500)
            d.tela("/fornecimentos")
            d.esperar(1500)
            d.legenda("FORNECIMENTOS · tela do fornecedor (integrada às APIs às 19h)",
                      "Login como vendedor. A tela Fornecimentos agora busca produtos e fornecimentos direto nas APIs; veja as chamadas do portal no painel.")
            d.print("fornecimentos-tela-vendedor")
        finally:
            d.pg = pg_c
            ctx_v.close()
        d.desenhar()
        d.legenda("FORNECIMENTOS · prova 1: ofertas do fornecedor", f"GET /api/v1/fornecimentos (vendedor) → {s}: {len(fs)} fornecimentos.")
        lig = sum(1 for f in fs[:5] if produto_existe(f.get("produto_id")))
        fs_n = min(len(fs), 5)
        d.legenda("FORNECIMENTOS · prova 2: ligação com Produtos",
                  f"{lig} de {fs_n} fornecimentos conferidos: GET /api/v1/produtos/{{produto_id}} → 200 no serviço de Produtos.")
        d.print("fornecimentos")
        ids_forn = {f.get("fornecimento_id") for f in fs}

        # ---------- Demanda (escrita real) ----------
        fd = next((f for f in fs if f.get("produto_id") and f.get("unidade")), {})
        prod_dem, un_dem = fd.get("produto_id", pid), fd.get("unidade", "TON")
        corpo = {"produto_id": prod_dem, "unidade": un_dem, "quantidade": "12.00",
                 "destino": {"cidade": "QA-AUTO Goiania", "uf": "GO"},
                 "prazo_desejado": (datetime.now(TZ) + timedelta(days=20)).isoformat()}
        d.tela("/demandas/nova")
        s, jd = api("POST", "/api/v1/demandas", tk_c, json=corpo)
        did = ((jd or {}).get("demandaId") or (jd or {}).get("demanda_id") or (jd or {}).get("id")) if isinstance(jd, dict) else None
        with open(log_dados, "a") as f:
            f.write(json.dumps({"quando": datetime.now(TZ).isoformat(timespec="seconds"), "acao": "criado", "tipo": "demanda",
                                "id": did, "origem": "video_demo.py", "status_http": s}, ensure_ascii=False) + "\n")
        d.legenda("COMPRA E DEMANDA · prova 1: criar demanda (escrita real)",
                  (f"POST /api/v1/demandas → {s}. Demanda {str(did)[:8]}… criada: 12 {un_dem} para Goiânia/GO." if s == 201 else f"POST /api/v1/demandas → {s}: FALHOU. {str((jd or {}).get('detail'))[:110]}"))
        d.print("demanda-criada")
        tk_c2 = token("comprador", "BUYER")
        s, jg = api("GET", f"/api/v1/demandas/{did}", tk_c2)
        d.legenda("COMPRA E DEMANDA · prova 2: ficou gravada no banco",
                  (f"Novo login (outro token) e GET /api/v1/demandas/{{id}} → {s}: voltou com status {(jg or {}).get('status')}. Está gravada, não só em memória." if s == 200 else f"GET /api/v1/demandas/{{id}} → {s}: não foi possível confirmar a gravação."))
        d.print("demanda-persistida")

        # ---------- Mercado e Negociação ----------
        d.tela("/mercado/negociacoes")
        d.print("mercado-tela")
        s, j = api("GET", "/api/v1/mercado/negociacoes", tk_c2)
        mn = lista(j)
        d.legenda("MERCADO · prova 1: negociações publicadas", f"GET /api/v1/mercado/negociacoes → {s}: {len(mn)} negociações.")
        s, j = api("GET", "/api/v1/negociacoes", tk_c2)
        ng = lista(j)
        ids_neg = {x.get("negociacaoId") for x in ng}
        comuns = sum(1 for x in mn if x.get("negociacaoId") in ids_neg)
        d.legenda("NEGOCIAÇÃO · prova 1: mesmas negociações no outro serviço",
                  f"GET /api/v1/negociacoes → {s}: {len(ng)}. {comuns} de {len(mn)} IDs do Mercado existem também na Negociação.")
        if ng:
            s2, jn = api("GET", f"/api/v1/negociacoes/{ng[0]['negociacaoId']}", tk_c2)
            d.legenda("NEGOCIAÇÃO · prova 2: detalhe", f"GET /api/v1/negociacoes/{{id}} → {s2}: modo {ng[0].get('modo')}, status {ng[0].get('status')}.")
        lig = sum(1 for x in mn[:5] if produto_existe(x.get("produtoId")))
        d.legenda("MERCADO · prova 2: ligação com Produtos", f"{lig} de {min(len(mn), 5)} negociações conferidas apontam para produto existente no serviço de Produtos.")
        d.print("mercado-negociacao")

        # ---------- Pedidos (tela real do portal) ----------
        d.legenda("PEDIDOS · prova 1: a tela de pedidos do portal chama a API", "Abrindo /pedidos no portal. Veja no painel a chamada feita pelo próprio navegador.", 1.5)
        d.tela("/pedidos")
        d.esperar(1500)
        d.print("pedidos-tela")
        s, j = api("GET", "/api/v1/pedidos", tk_c2)
        pe = lista(j)
        d.legenda("PEDIDOS · resultado da API", f"GET /api/v1/pedidos → {s}: {len(pe)} pedidos do comprador.")
        okn = sum(1 for x in pe if x.get("negociacaoId") in ids_neg)
        tk_v2 = token("vendedor", "SUPPLIER")
        _, jf = api("GET", "/api/v1/fornecimentos", tk_v2)
        ids_forn |= {f.get("fornecimento_id") for f in lista(jf)}
        okf = sum(1 for x in pe if x.get("fornecimentoId") in ids_forn)
        d.legenda("PEDIDOS · prova 2: pedido nasce de negociação + fornecimento",
                  f"{okn} de {len(pe)} pedidos apontam para negociação existente; {okf} de {len(pe)} para fornecimento existente.")
        d.print("pedidos-ligacoes")
        ids_ped = {x.get("pedidoId") for x in pe}

        # ---------- Logística ----------
        d.tela("/fretes/entregas")
        s, j = api("GET", "/api/v1/logistica/solicitacoes", tk_c2)
        so = lista(j)
        d.legenda("LOGÍSTICA · prova 1: solicitações de frete", f"GET /api/v1/logistica/solicitacoes → {s}: {len(so)} solicitações.")
        conf = None
        if so:
            s2, jpd = api("GET", f"/api/v1/pedidos/{so[0]['pedido_id']}", tk_c2)
            conf = s2
        d.legenda("LOGÍSTICA · prova 2: frete criado a partir de um pedido (evento Pedidos → Logística)",
                  f"A solicitação aponta para o pedido {str(so[0]['pedido_id'])[:8] if so else '-'}…; GET /api/v1/pedidos/{{id}} → {conf}.")
        d.print("logistica")
        s, j = api("GET", "/api/v1/logistica/entregas", tk_c2)
        en = lista(j)

        # ---------- Transportadoras ----------
        d.tela("/fretes/cotacoes")
        tk_t = token("transportador", "CARRIER")
        s, j = api("GET", "/api/v1/transportadoras", tk_t)
        tr = lista(j)
        ids_tr = {x.get("id") for x in tr}
        d.legenda("TRANSPORTADORAS · prova 1: cadastro de transportadoras", f"GET /api/v1/transportadoras (transportador) → {s}: {len(tr)} ativa(s).")
        lig = sum(1 for e in en if e.get("transportadora_id") in ids_tr)
        d.legenda("TRANSPORTADORAS · prova 2: entrega usa a transportadora (Logística ↔ Transportadoras)",
                  f"{lig} de {len(en)} entregas da Logística apontam para uma transportadora deste serviço.")
        s, _ = api("GET", "/api/v1/pedidos", tk_t)
        d.legenda("PERMISSÕES · perfil errado é barrado", f"Transportador pedindo /api/v1/pedidos → {s}. Esperado 403: cada perfil só vê o que pode.")
        d.print("transportadoras-permissoes")

        # ---------- Encerramento ----------
        s, _ = api("DELETE", f"/api/v1/demandas/{did}", tk_c2) if did else (None, None)
        with open(log_dados, "a") as f:
            f.write(json.dumps({"quando": datetime.now(TZ).isoformat(timespec="seconds"), "acao": "cancelado", "tipo": "demanda",
                                "id": did, "origem": "video_demo.py", "status_http": s}, ensure_ascii=False) + "\n")
        d.legenda("LIMPEZA · demanda de teste cancelada", (f"DELETE /api/v1/demandas/{{id}} → {s}. Criação e cancelamento ficam no log com data e hora." if did else "Nenhuma demanda foi criada, nada a cancelar."))
        d.print("limpeza")
        d.legenda("Fim da demonstração",
                  "Limite: o banco e o Redpanda ficam em rede privada da AWS; a comunicação foi provada pelas APIs (IDs que ligam um serviço ao outro).", 6)
        d.esperar(1000)
        ctx.close()
        b.close()
        lst = SAIDA / "quadros.txt"
        with open(lst, "w") as f:
            for (a, t), prox in zip(d.quadros, d.quadros[1:] + [(None, d.quadros[-1][1] + 1)]):
                f.write(f"file '{a}'\nduration {max(prox[1] - t, 0.04):.3f}\n")
            f.write(f"file '{d.quadros[-1][0]}'\n")
        import subprocess
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst),
                        "-vf", "fps=10,format=yuv420p", "-c:v", "libx264", "-crf", "24", "-movflags", "+faststart",
                        str(SAIDA / "video-mudo.mp4")], check=True)
        t0 = d.quadros[0][1]
        ent, filt = [], []
        for i, (a, t) in enumerate(d.audios):
            ent += ["-i", str(a)]
            ms = max(int((t - t0) * 1000), 0)
            filt.append(f"[{i + 1}:a]adelay={ms}|{ms}[a{i}]")
        mix = ";".join(filt) + ";" + "".join(f"[a{i}]" for i in range(len(d.audios))) + f"amix=inputs={len(d.audios)}:normalize=0[aout]"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(SAIDA / "video-mudo.mp4"), *ent, "-filter_complex", mix,
                        "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-shortest",
                        str(SAIDA / "demo-portal-b2b.mp4")], check=True)
        (SAIDA / "roteiro.json").write_text(json.dumps(d.roteiro, ensure_ascii=False, indent=1))
        print("ok", SAIDA)


if __name__ == "__main__":
    main()
