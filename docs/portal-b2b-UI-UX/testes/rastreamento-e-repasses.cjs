// Testes das novidades de 06 e 07/12 do projeto-final (commits 5fce950 a 3c5faf7) — QA.
// RTR: rastreamento real (API de Logística do grupo 5). RPD: repasse /api/demandas/*. SRV: mudanças no servidor.
// Sobe o servidor do frontend em AUTH_MODE=identity com Identity, Logística e Demandas SIMULADOS neste arquivo.
// Credenciais usadas: só de teste, criadas aqui. Uso: node rastreamento-e-repasses.cjs
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const PRODUTO = process.env.PRODUTO_DIR || path.resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final');
const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const P_REAL = 4340, P_SEM = 4341, P_PROD = 4342, P_FAKE = 4398;
const BASE = `http://127.0.0.1:${P_REAL}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const resultados = [];
const espera = (ms) => new Promise((r) => setTimeout(r, ms));

// ---------- Serviços simulados (Identity, Logística e Demandas no mesmo processo) ----------
const ID_ENT = '11111111-1111-4111-8111-111111111111';
const ID_DEM = '22222222-2222-4222-8222-222222222222';
const sim = { status: 'EM_TRANSITO', fator: 1, falha: 0, vazio: false, chamadas: [] };
const agora = () => new Date().toISOString();
const emMin = (m) => new Date(Date.now() + m * 60000).toISOString();
const entrega = () => ({ id: ID_ENT, pedido_id: 'PD-QA-1', status: sim.status, progresso: sim.status === 'ENTREGUE' ? 1 : 0.42,
  origem_cidade: 'Sorriso', origem_uf: 'MT', destino_cidade: 'Santos', destino_uf: 'SP', transportadora_nome: 'Transportadora QA',
  veiculo_placa: 'QAT-1E57', motorista_nome: 'Motorista QA', produto_nome: 'Soja', peso_kg: 24000, valor_carga: 192000,
  coletada_em: emMin(-120), previsao_chegada: emMin(180), entregue_em: sim.status === 'ENTREGUE' ? agora() : null });
const rastreio = () => ({ pedidoId: 'PD-QA-1', status: sim.status, progresso: entrega().progresso, posicaoEm: emMin(-1), previsaoChegada: emMin(180),
  rota: [[-12.54, -55.72], [-16.47, -54.63], [-23.96, -46.33]], ocorrencias: [],
  eventos: [{ tipo: 'VIAGEM_ALOCADA', ocorrido_em: emMin(-150) }, { tipo: 'COLETA_REALIZADA', ocorrido_em: emMin(-120) }, { tipo: 'POSICAO', ocorrido_em: emMin(-1) },
    ...(sim.status === 'ENTREGUE' ? [{ tipo: 'ENTREGA_REALIZADA', ocorrido_em: agora() }] : [])] });
const fake = http.createServer(async (req, res) => {
  let body = ''; for await (const c of req) body += c;
  const u = new URL(req.url, 'http://x');
  const json = (s, o, h = {}) => { res.writeHead(s, { 'Content-Type': 'application/json', ...h }); res.end(s === 204 ? undefined : JSON.stringify(o)); };
  if (u.pathname === '/api/v1/auth/login') {
    const { email } = JSON.parse(body);
    const scope = email.startsWith('fornecedor') ? 'SUPPLIER' : 'BUYER';
    return json(200, { access_token: `tk-${scope}`, refresh_token: 'rt', refresh_expires_in: 900, user: { id: email, email, name: 'QA' },
      available_contexts: [{ tenant_id: 't', legal_name: 'AgroBrasil Teste', available_scopes: [scope] }], context: { tenant_id: 't', active_scope: scope } });
  }
  const scope = (req.headers.authorization || '').replace('Bearer tk-', '');
  if (!scope) return json(401, { status: 401 });
  if (u.pathname === '/api/v1/auth/me') return json(200, { tenant_id: 't', active_scope: scope, view_mode: 'SINGLE' });
  if (u.pathname === '/api/v1/auth/logout') return json(204);
  sim.chamadas.push({ metodo: req.method, caminho: u.pathname, query: u.search, t: Date.now() });
  if (u.pathname.startsWith('/api/v1/logistica/')) {
    if (sim.falha) return json(sim.falha, { status: sim.falha });
    const r = u.pathname.slice('/api/v1/logistica'.length);
    if (r === '/relogio') return json(200, { horaDoModulo: agora(), fator: sim.fator });
    if (r === '/entregas') return json(200, sim.vazio ? { items: [], total: 0 } : { items: [entrega()], total: 1 });
    if (r === `/entregas/${ID_ENT}`) return json(200, entrega());
    if (r === `/entregas/${ID_ENT}/rastreio`) return json(200, rastreio());
    return json(404, { status: 404 });
  }
  if (u.pathname === '/api/v1/demandas' && req.method === 'POST') return json(201, { id: ID_DEM }, { Location: `/api/v1/demandas/${ID_DEM}` });
  if (u.pathname === '/api/v1/demandas') return json(200, { content: [] });
  if (u.pathname === `/api/v1/demandas/${ID_DEM}`) return req.method === 'DELETE' ? json(204) : json(200, { id: ID_DEM });
  return json(404, { status: 404 });
});

async function subir(port, env) {
  const limpo = { ...process.env, NODE_OPTIONS: '', PORT: String(port) };
  for (const k of ['SESSION_SECRET', 'LOGISTICA_BASE_URL', 'DEMANDA_BASE_URL', 'NODE_ENV', 'VERCEL', 'AUTH_MODE', 'HOST']) delete limpo[k];
  const s = spawn(process.execPath, ['server.js'], { cwd: PRODUTO, env: { ...limpo, ...env }, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) { try { if ((await fetch(`http://127.0.0.1:${port}/health`)).ok) return s; } catch {} await espera(200); }
  s.kill(); throw new Error(`servidor não subiu na porta ${port}`);
}

const ctxs = [];
async function caso(id, titulo, fn) {
  let ok, obs;
  Object.assign(sim, { status: 'EM_TRANSITO', fator: 1, falha: 0, vazio: false });
  try { ({ ok, obs } = await fn()); } catch (e) { ok = false; obs = 'erro no roteiro: ' + String(e).split('\n')[0]; }
  // fecha as abas do caso: uma tela aberta continua consultando a API e contaminaria o caso seguinte
  for (const c of ctxs.splice(0)) await c.close().catch(() => {});
  resultados.push({ id, titulo, resultado: ok ? 'PASSOU' : 'FALHOU', obs });
  console.log(`${id.padEnd(7)} ${(ok ? 'PASSOU' : 'FALHOU').padEnd(7)} ${titulo} — ${obs}`);
}

(async () => {
  await new Promise((r) => fake.listen(P_FAKE, '127.0.0.1', r));
  const F = `http://127.0.0.1:${P_FAKE}`;
  const servidores = [
    await subir(P_REAL, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: F, LOGISTICA_BASE_URL: F, DEMANDA_BASE_URL: F }),
    await subir(P_SEM, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: F }),
    await subir(P_PROD, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: F, NODE_ENV: 'production' }),
  ];
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  async function entrar(email = 'comprador@teste.qa', base = BASE, largura = 1280) {
    const ctx = await browser.newContext({ viewport: { width: largura, height: 860 }, locale: 'pt-BR' }); ctxs.push(ctx);
    const p = await ctx.newPage();
    await p.goto(base + '/'); await p.fill('#auth-email', email); await p.fill('input[type=password]', 'teste-qa'); await p.keyboard.press('Enter');
    await p.waitForSelector('#page-title');
    return p;
  }
  const ir = async (p, rota) => { await p.evaluate((r) => { const a = document.createElement('a'); a.href = r; a.dataset.link = ''; document.body.append(a); a.click(); a.remove(); }, rota); await espera(700); };
  const texto = (p) => p.locator('#main-content').innerText();
  const detalhe = async (largura) => { const p = await entrar(undefined, BASE, largura); await ir(p, `/fretes/entregas/${ID_ENT}`); await p.waitForSelector('#ras-pct'); await espera(800); return p; };
  const foto = (p, id) => p.screenshot({ path: path.join(OUT, id + '.png'), fullPage: true });
  const axe = async (p) => { await p.addScriptTag({ content: AXE }); return p.evaluate(async () => (await window.axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'] })).violations.map((v) => `${v.id} (${v.impact})`)); };

  await caso('RTR-01', 'Sem API de Logística, o menu Fretes segue levando à entrega simulada FR-1084', async () => {
    const p = await entrar(undefined, `http://127.0.0.1:${P_SEM}`);
    await p.getByRole('link', { name: /Fretes/ }).first().click(); await espera(800);
    const url = new URL(p.url()).pathname;
    await ir(p, '/fretes/entregas'); const t = await texto(p);
    return { ok: url === '/fretes/entregas/FR-1084' && /Sem dados reais/.test(t), obs: `menu → ${url}; /fretes/entregas avisa que não há dados reais: ${/Sem dados reais/.test(t)}` };
  });
  await caso('RTR-02', 'Com a API ligada, o menu Fretes abre a lista de entregas com rota, status e progresso', async () => {
    const p = await entrar(); await p.getByRole('link', { name: /Fretes/ }).first().click(); await p.waitForSelector('#ent-list table');
    const url = new URL(p.url()).pathname, t = await texto(p); await foto(p, 'RTR-02');
    return { ok: url === '/fretes/entregas' && /PD-QA-1/.test(t) && /Sorriso\/MT/.test(t) && /Em transporte/.test(t) && /42%/.test(t), obs: `menu → ${url}; linha com PD-QA-1, Sorriso/MT, Em transporte, 42%` };
  });
  await caso('RTR-03', 'Lista sem entregas mostra estado vazio', async () => {
    const p = await entrar(); sim.vazio = true; await ir(p, '/fretes/entregas');
    const t = await texto(p); return { ok: /Nenhuma entrega/.test(t), obs: 'mensagem “Nenhuma entrega para a sua empresa ainda”' };
  });
  await caso('RTR-04', 'Detalhe mostra status, progresso abaixo de 100%, eventos, mapa, carga e motorista', async () => {
    const p = await detalhe(); const t = await texto(p); const pct = await p.locator('#ras-pct').innerText(); await foto(p, 'RTR-04');
    const mapa = await p.locator('#ras-leaflet').count();
    return { ok: /Em transporte/.test(t) && parseInt(pct, 10) < 100 && /2 de 5|3 de 5/.test(t) && mapa === 1 && /Soja/.test(t) && /Motorista QA/.test(t), obs: `progresso ${pct}; eventos ${(t.match(/\d de 5/) || [])[0]}; mapa: ${mapa}` };
  });
  await caso('RTR-05', 'Só ENTREGUE mostra 100%, e a consulta para', async () => {
    sim.status = 'ENTREGUE'; const p = await detalhe(); const pct = await p.locator('#ras-pct').innerText();
    const n = sim.chamadas.length; await espera(6500);
    return { ok: pct === '100%' && sim.chamadas.length === n, obs: `progresso ${pct}; consultas nos 6,5 s seguintes: ${sim.chamadas.length - n}` };
  });
  const intervalo = async (fator) => {
    sim.fator = fator; const p = await detalhe(); const t0 = Date.now(); await espera(11000);
    const ts = sim.chamadas.filter((c) => c.caminho.endsWith('/rastreio') && c.t >= t0).map((c) => c.t);
    const d = ts.slice(1).map((t, i) => (t - ts[i]) / 1000); await p.context().close();
    return d.length ? d.reduce((a, b) => a + b, 0) / d.length : 0;
  };
  await caso('RTR-06', 'Consulta a cada 5 s, ou 2 s com o relógio acelerado', async () => {
    const normal = await intervalo(1), acelerado = await intervalo(360);
    return { ok: Math.abs(normal - 5) < 1 && Math.abs(acelerado - 2) < 0.8, obs: `normal ${normal.toFixed(1)} s; acelerado ${acelerado.toFixed(1)} s` };
  });
  await caso('RTR-07', 'API caindo no meio: mantém a última leitura, avisa e se recupera', async () => {
    const p = await detalhe(); sim.falha = 503; await espera(6000);
    const t = await texto(p); await foto(p, 'RTR-07');
    const manteve = /Atualização falhou/.test(t) && /Motorista QA/.test(t);
    sim.falha = 0; await espera(6000); const voltou = !/Atualização falhou/.test(await texto(p));
    return { ok: manteve && voltou, obs: `aviso com dados mantidos: ${manteve}; aviso some quando a API volta: ${voltou}` };
  });
  await caso('RTR-08', 'Falha na primeira leitura mostra erro, nova tentativa e link para a entrega simulada', async () => {
    const p = await entrar(); sim.falha = 503; await ir(p, `/fretes/entregas/${ID_ENT}`);
    const t = await texto(p);
    sim.falha = 0; await p.click('[data-retry]'); await p.waitForSelector('#ras-pct');
    return { ok: /não respondeu/.test(t) && /FR-1084/.test(t), obs: 'erro com link para FR-1084; “Tentar novamente” carrega a entrega' };
  });
  await caso('RTR-09', 'Entrega inexistente (404) mostra mensagem própria', async () => {
    const p = await entrar(); await ir(p, '/fretes/entregas/99999999-9999-4999-8999-999999999999');
    const t = await texto(p); return { ok: /Entrega não encontrada/.test(t), obs: (t.match(/Erro: .*/) || [''])[0] };
  });
  await caso('RTR-10', 'Token fora do navegador; repasse só de leitura e só das rotas previstas', async () => {
    const p = await detalhe(); const n = sim.chamadas.length;
    const r = await p.evaluate(async () => ({ cookie: document.cookie, post: (await fetch('/api/logistica/entregas', { method: 'POST' })).headers.get('content-type'),
      admin: (await fetch('/api/logistica/admin/relogio')).headers.get('content-type'), storage: JSON.stringify(localStorage) + JSON.stringify(sessionStorage) }));
    const vazou = /tk-/.test(r.cookie + r.storage);
    const repassou = sim.chamadas.slice(n).some((c) => c.metodo === 'POST' || c.caminho.includes('admin'));
    return { ok: !vazou && !repassou, obs: `token visível ao JavaScript: ${vazou}; POST ou rota admin chegaram à API: ${repassou}` };
  });
  await caso('RTR-11', 'Fornecedor não vê as entregas do Comprador', async () => {
    const p = await entrar('fornecedor@teste.qa'); const n = sim.chamadas.length; await ir(p, '/fretes/entregas');
    const t = await texto(p);
    return { ok: !/PD-QA-1/.test(t) && sim.chamadas.length === n, obs: `lista não aparece; chamadas à API: ${sim.chamadas.length - n}` };
  });
  await caso('RTR-12', 'Lista e detalhe sem rolagem lateral em 320 px', async () => {
    const p = await detalhe(320); const sobra = () => p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const d = await sobra(); await ir(p, '/fretes/entregas'); await p.waitForSelector('#ent-list table'); const l = await sobra();
    return { ok: d <= 0 && l <= 0, obs: `sobra de largura: detalhe ${d}px, lista ${l}px` };
  });
  await caso('RTR-13', 'Lista de entregas sem violações WCAG A/AA', async () => {
    const p = await entrar(); await ir(p, '/fretes/entregas'); await p.waitForSelector('#ent-list table');
    const v = await axe(p); return { ok: !v.length, obs: v.join(', ') || 'nenhuma violação' };
  });
  await caso('RTR-14', 'Detalhe da entrega real sem violações WCAG A/AA', async () => {
    const p = await detalhe(); const v = await axe(p); return { ok: !v.length, obs: v.join(', ') || 'nenhuma violação' };
  });

  // ---------- Repasse de Demandas ----------
  let api; const pagina = async () => (api && !api.isClosed() ? api : (api = await entrar()));
  const chamar = async (url, opt) => (await pagina()).evaluate(async ([u, o]) => { const r = await fetch(u, o); return { s: r.status, loc: r.headers.get('location'), tipo: r.headers.get('content-type') || '', corpo: await r.text() }; }, [url, opt || {}]);
  const post = (obj) => ({ method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(obj) });
  await caso('RPD-01', 'Sem sessão, o repasse responde 401', async () => {
    const r = await fetch(`${BASE}/api/demandas`); const j = await r.json();
    return { ok: r.status === 401 && j.code === 'ERR-AUTH-002', obs: `${r.status} ${j.code}` };
  });
  await caso('RPD-02', 'Listagem repassa só page, size e sort', async () => {
    const r = await chamar('/api/demandas?page=0&size=5&sort=id&tenant=outro'); const q = sim.chamadas.at(-1).query;
    return { ok: r.s === 200 && q === '?page=0&size=5&sort=id', obs: `${r.s}; parâmetros recebidos pelo serviço: ${q}` };
  });
  await caso('RPD-03', 'Criação devolve 201 com Location do próprio portal', async () => {
    const r = await chamar('/api/demandas', post({ titulo: 'QA' }));
    return { ok: r.s === 201 && r.loc === `/api/demandas/${ID_DEM}`, obs: `${r.s}; Location ${r.loc}` };
  });
  await caso('RPD-04', 'Consulta e exclusão por identificador', async () => {
    const g = await chamar(`/api/demandas/${ID_DEM}`), d = await chamar(`/api/demandas/${ID_DEM}`, { method: 'DELETE' });
    return { ok: g.s === 200 && d.s === 204 && d.corpo === '', obs: `GET ${g.s}; DELETE ${d.s} sem corpo` };
  });
  await caso('RPD-05', 'Métodos e caminhos fora da lista não chegam ao serviço', async () => {
    await pagina(); const n = sim.chamadas.length;
    await chamar(`/api/demandas/${ID_DEM}`, { method: 'PUT' }); await chamar('/api/demandas/abc'); await chamar('/api/demandas', { method: 'DELETE' });
    return { ok: sim.chamadas.length === n, obs: `chamadas que chegaram ao serviço: ${sim.chamadas.length - n}` };
  });
  await caso('RPD-06', 'Corpo acima de 8 KB é recusado', async () => {
    await pagina(); const n = sim.chamadas.length; const r = await chamar('/api/demandas', post({ t: 'x'.repeat(9000) }));
    return { ok: r.s === 400 && sim.chamadas.length === n, obs: `${r.s}; chegou ao serviço: ${sim.chamadas.length !== n}` };
  });

  // ---------- Servidor ----------
  await caso('SRV-01', 'Endereços de saúde respondem 200', async () => {
    const s = await Promise.all(['/health', '/health/live', '/health/ready'].map(async (u) => (await fetch(BASE + u)).status));
    return { ok: s.every((x) => x === 200), obs: s.join(', ') };
  });
  await caso('SRV-02', 'Endereço malformado responde 400 e o servidor continua no ar', async () => {
    const a = (await fetch(`${BASE}/%E0`)).status, b = (await fetch(`${BASE}/health`)).status;
    return { ok: a === 400 && b === 200, obs: `/%E0 → ${a}; depois /health → ${b}` };
  });
  await caso('SRV-03', 'Produção sem SESSION_SECRET recusa o login com ERR-CONFIG', async () => {
    const r = await fetch(`http://127.0.0.1:${P_PROD}/api/auth/login`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: '{"email":"a@teste.qa","password":"x"}' });
    const j = await r.json(); return { ok: r.status === 500 && j.code === 'ERR-CONFIG', obs: `${r.status} ${j.code}` };
  });

  await browser.close(); servidores.forEach((s) => s.kill()); fake.close();
  fs.writeFileSync(path.join(__dirname, 'resultados', 'resultado_novidades.json'), JSON.stringify(resultados, null, 1));
  console.log(`${resultados.filter((r) => r.resultado === 'PASSOU').length} de ${resultados.length} passaram`);
  process.exit(0);
})();
