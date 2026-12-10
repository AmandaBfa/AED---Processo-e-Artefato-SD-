// Testes das mudanças de 10/12 do projeto-final (PRs #23 a #29 e commit 48000cd) — QA.
// Sobe o servidor do frontend em AUTH_MODE=identity com Identity, Logística e Demandas SIMULADOS neste arquivo.
// Credenciais usadas: só de teste, criadas aqui.
// Uso: node novidades-10-12.cjs            (cópia de repositorios-analisados)
//      PRODUTO_DIR=<pasta> ROTULO=080ffc7 node novidades-10-12.cjs   (outra versão, para comparar)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const PRODUTO = process.env.PRODUTO_DIR || path.resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final');
const ROTULO = process.env.ROTULO || 'atual';
const P_REAL = 4350, P_FAKE = 4397;
const BASE = `http://127.0.0.1:${P_REAL}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const resultados = [];

// ---------- Serviços simulados ----------
const sim = { chamadas: [] };
const agora = () => new Date().toISOString();
const fake = http.createServer(async (req, res) => {
  let body = ''; for await (const c of req) body += c;
  const u = new URL(req.url, 'http://x');
  const json = (s, o) => { res.writeHead(s, { 'Content-Type': 'application/json' }); res.end(s === 204 ? undefined : JSON.stringify(o)); };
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
  sim.chamadas.push({ metodo: req.method, caminho: u.pathname });
  if (u.pathname === '/api/v1/logistica/notificacoes') {
    return json(200, { naoLidas: 2, items: [
      { id: 'n1', titulo: 'Cotação recebida', mensagem: 'Transportadora QA enviou uma cotação.', lida: false, criada_em: agora(), solicitacao_id: 's1' },
      { id: 'n2', titulo: 'Coleta realizada', mensagem: 'A carga do pedido PD-QA-1 foi coletada.', lida: false, criada_em: agora() }] });
  }
  if (u.pathname === '/api/v1/logistica/relogio') return json(200, { horaDoModulo: agora(), fator: 1 });
  if (u.pathname === '/api/v1/logistica/entregas') return json(200, { items: [], total: 0 });
  return json(404, { status: 404 });
});

async function subir(port, env) {
  const limpo = { ...process.env, NODE_OPTIONS: '', PORT: String(port) };
  for (const k of ['SESSION_SECRET', 'LOGISTICA_BASE_URL', 'DEMANDA_BASE_URL', 'PEDIDOS_BASE_URL', 'TRANSPORTADORAS_BASE_URL', 'NODE_ENV', 'VERCEL', 'AUTH_MODE', 'HOST']) delete limpo[k];
  const s = spawn(process.execPath, ['server.js'], { cwd: PRODUTO, env: { ...limpo, ...env }, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) { try { if ((await fetch(`http://127.0.0.1:${port}/health`)).ok) return s; } catch {} await espera(200); }
  s.kill(); throw new Error(`servidor não subiu na porta ${port}`);
}

async function caso(id, titulo, fn) {
  let ok, obs;
  try { ({ ok, obs } = await fn()); } catch (e) { ok = false; obs = 'erro no roteiro: ' + String(e).split('\n')[0]; }
  resultados.push({ id, titulo, resultado: ok ? 'PASSOU' : 'FALHOU', obs });
  console.log(`${id.padEnd(7)} ${(ok ? 'PASSOU' : 'FALHOU').padEnd(7)} ${titulo} — ${obs}`);
}

(async () => {
  await new Promise((r) => fake.listen(P_FAKE, '127.0.0.1', r));
  const F = `http://127.0.0.1:${P_FAKE}`;
  const servidor = await subir(P_REAL, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: F, LOGISTICA_BASE_URL: F, DEMANDA_BASE_URL: F });
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, locale: 'pt-BR' });
  const p = await ctx.newPage();
  await p.goto(BASE + '/'); await p.fill('#auth-email', 'comprador@teste.qa'); await p.fill('input[type=password]', 'teste-qa'); await p.keyboard.press('Enter');
  await p.waitForSelector('#page-title'); await espera(1500);

  await caso('N10-01', 'Sino de notificações reais visível para o comprador, com o contador de não lidas', async () => {
    const sino = await p.locator('#btn-bell').count();
    const rotulo = sino ? await p.locator('#btn-bell').getAttribute('aria-label') : null;
    const consultou = sim.chamadas.some((c) => c.caminho === '/api/v1/logistica/notificacoes');
    await p.screenshot({ path: path.join(OUT, `N10-01-cabecalho-${ROTULO}.png`), clip: { x: 0, y: 0, width: 1280, height: 130 } });
    return { ok: sino === 1 && /2 não lidas/.test(rotulo || ''), obs: `botão do sino: ${sino ? 'sim' : 'não'}; rótulo: ${rotulo ?? '—'}; consultou /notificacoes: ${consultou}` };
  });

  await caso('N10-02', 'Com login real: cabeçalho sem seletor de perfil e sem “Controles do demo”', async () => {
    const seletor = await p.locator('#perfil-select').count(), painel = await p.locator('#btn-demo').count();
    return { ok: seletor === 0 && painel === 0, obs: `seletor de perfil: ${seletor ? 'presente' : 'ausente'}; botão Controles do demo: ${painel ? 'presente' : 'ausente'}` };
  });

  await caso('N10-03', 'Faixa de aviso coerente com tela de dados reais (Entregas do grupo 5)', async () => {
    await p.evaluate(() => { const a = document.createElement('a'); a.href = '/fretes/entregas'; a.dataset.link = ''; document.body.append(a); a.click(); a.remove(); });
    await espera(1200);
    const faixa = await p.locator('.demo-banner').innerText();
    const tela = await p.locator('#main-content').innerText();
    await p.screenshot({ path: path.join(OUT, `N10-03-faixa-${ROTULO}.png`), clip: { x: 0, y: 0, width: 1280, height: 330 } });
    const contradiz = /Nenhuma transação, envio/.test(faixa) && /grupo 5|módulo de Logística/i.test(tela);
    return { ok: !contradiz, obs: `faixa: “${faixa.replace(/\s+/g, ' ').trim()}”` };
  });

  await caso('N10-04', 'Nova demanda publica pelo repasse /api/demandas (inspeção de código)', async () => {
    const dir = path.join(PRODUTO, 'public', 'js');
    const usa = fs.readdirSync(dir).filter((f) => f.endsWith('.js')).filter((f) => fs.readFileSync(path.join(dir, f), 'utf8').includes('/api/demandas'));
    return { ok: usa.length > 0, obs: usa.length ? `chamado em: ${usa.join(', ')}` : 'nenhum arquivo de public/js chama /api/demandas; a publicação grava só na memória da aba (DEMO-DEM-…)' };
  });

  await caso('N10-05', 'Gancho de automação window.portalDemo disponível para os roteiros de teste', async () => {
    const tem = await p.evaluate(() => typeof window.portalDemo === 'object');
    return { ok: tem, obs: tem ? 'presente' : 'ausente: os roteiros dos 66 critérios, casos-complementares e checagem-fornecimentos não rodam' };
  });

  await browser.close(); servidor.kill(); fake.close();
  const n = resultados.filter((r) => r.resultado === 'PASSOU').length;
  console.log(`${n} de ${resultados.length} passaram (${ROTULO})`);
  fs.mkdirSync(path.join(__dirname, 'resultados'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'resultados', `novidades-10-12-${ROTULO}.json`), JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error(e); process.exit(1); });
