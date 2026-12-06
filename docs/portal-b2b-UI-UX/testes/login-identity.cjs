// Testes do login real (Identity-Service) do projeto-final — QA, reteste de 06/12/2026.
// Sobe o servidor do frontend com AUTH_MODE=identity apontando para um Identity-Service simulado
// (mesmo formato de resposta usado nos testes do próprio projeto) e exercita a tela de acesso no navegador.
// Credenciais usadas: só de teste, criadas aqui. Uso: node login-identity.cjs
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const PRODUTO = process.env.PRODUTO_DIR || path.resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final');
const PORT = 4330, ID_PORT = 4399, BASE = `http://127.0.0.1:${PORT}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const resultados = [];

// ---------- Identity-Service simulado ----------
const CONTAS = {
  'fornecedor@teste.qa': { senha: 'teste-qa-1', nome: 'Fornecedor Teste', ctx: [{ tenant_id: 't-agro', legal_name: 'AgroBrasil Teste', available_scopes: ['SUPPLIER'] }] },
  'multi@teste.qa': { senha: 'teste-qa-2', nome: 'Conta Multi', ctx: [{ tenant_id: 't-agro', legal_name: 'AgroBrasil Teste', available_scopes: ['BUYER', 'TENANT_ADMIN'] }, { tenant_id: 't-coop', legal_name: 'CoopAgro Teste', available_scopes: ['CARRIER'] }] },
  'suporte@teste.qa': { senha: 'teste-qa-3', nome: 'Agente Suporte', ctx: [{ tenant_id: 't-plat', legal_name: 'Plataforma', available_scopes: ['SUPPORT_AGENT'] }] },
};
const tokens = new Map(); // access token -> { email, ctx }
let seq = 0;
function identity() {
  return http.createServer(async (req, res) => {
    let body = ''; for await (const c of req) body += c;
    const b = body ? JSON.parse(body) : {};
    const json = (s, o) => { res.writeHead(s, { 'Content-Type': 'application/json' }); res.end(s === 204 ? undefined : JSON.stringify(o)); };
    const tk = (req.headers.authorization || '').replace('Bearer ', '');
    if (req.url === '/api/v1/auth/login') {
      const c = CONTAS[b.email];
      if (!c || c.senha !== b.password) return json(401, { status: 401, code: 'ERR-AUTH-001', detail: 'E-mail ou senha inválidos' });
      const access = `at-${++seq}`;
      const unico = c.ctx.length === 1 && c.ctx[0].available_scopes.length === 1;
      const context = unico ? { tenant_id: c.ctx[0].tenant_id, active_scope: c.ctx[0].available_scopes[0] } : null;
      tokens.set(access, { email: b.email, ctx: context });
      return json(200, { access_token: access, refresh_token: `rt-${seq}`, refresh_expires_in: 900, user: { id: b.email, email: b.email, name: c.nome }, available_contexts: c.ctx, context });
    }
    const s = tokens.get(tk);
    if (!s) return json(401, { status: 401, code: 'ERR-AUTH-002', detail: 'Sem sessão' });
    if (req.url === '/api/v1/auth/switch-context') { s.ctx = { tenant_id: b.target_tenant_id, active_scope: b.target_scope }; return json(200, { access_token: tk, context: s.ctx }); }
    if (req.url === '/api/v1/auth/me') return json(200, s.ctx ? { ...s.ctx, view_mode: 'SINGLE' } : { view_mode: 'NONE' });
    if (req.url === '/api/v1/auth/logout') { tokens.delete(tk); return json(204); }
    json(404, {});
  }).listen(ID_PORT, '127.0.0.1');
}

async function subir(port, env) {
  const s = spawn(process.execPath, ['server.js'], { cwd: PRODUTO, env: { ...process.env, PORT: String(port), ...env }, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) { try { if ((await fetch(`http://127.0.0.1:${port}/api/auth/mode`)).ok) return s; } catch {} await new Promise((r) => setTimeout(r, 200)); }
  throw new Error('servidor não subiu');
}
async function caso(id, titulo, fn, browser) {
  let st, obs, page;
  try { const r = await fn(browser); st = r.st; obs = r.obs; page = r.page; } catch (e) { st = 'ERRO'; obs = String(e).split('\n')[0]; }
  if (page) { try { await page.screenshot({ path: path.join(OUT, id + '.png') }); await page.context().close(); } catch {} }
  resultados.push({ id, titulo, resultado: st, obs });
  console.log(`${id.padEnd(7)} ${st.padEnd(7)} ${titulo} — ${obs}`);
}
const nova = async (b, base = BASE) => { const ctx = await b.newContext({ viewport: { width: 1280, height: 860 }, locale: 'pt-BR' }); const p = await ctx.newPage(); await p.goto(base + '/'); await p.waitForTimeout(800); return p; };
async function entrar(p, email, senha) {
  await p.fill('#auth-email', email); await p.fill('#auth-pass', senha);
  await p.click('#auth-form button[type=submit]'); await p.waitForTimeout(1000);
}

(async () => {
  const idSrv = identity();
  const srv = await subir(PORT, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: `http://127.0.0.1:${ID_PORT}`, SESSION_SECRET: 'segredo-de-teste-qa' });
  const srvFora = await subir(PORT + 1, { AUTH_MODE: 'identity', IDENTITY_BASE_URL: 'http://127.0.0.1:9', SESSION_SECRET: 'segredo-de-teste-qa' });
  const srvDemo = await subir(PORT + 2, {});
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  try {
    await caso('LOG-01', 'Sem sessão, o portal abre só a tela de acesso, com labels visíveis e foco no e-mail', async (b) => {
      const p = await nova(b);
      const labels = await p.locator('#auth-root label').allInnerTexts();
      const foco = await p.evaluate(() => document.activeElement?.id);
      const menu = await p.locator('#nav-list a').evaluateAll((as) => as.filter((a) => a.offsetParent !== null).length);
      const ok = labels.join('|') === 'E-mail|Senha' && foco === 'auth-email' && menu === 0 && (await p.title()) === 'Entrar · Portal B2B';
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `labels: ${labels.join(', ')}; foco: ${foco}; itens de menu visíveis: ${menu}`, page: p };
    }, browser);

    await caso('LOG-02', 'Senha errada mostra mensagem de erro e permite tentar de novo', async (b) => {
      const p = await nova(b);
      await entrar(p, 'fornecedor@teste.qa', 'senha-errada');
      const msg = await p.locator('#auth-err').innerText();
      const role = await p.getAttribute('#auth-err', 'role');
      const ativo = await p.locator('#auth-form button[type=submit]').isEnabled();
      const ok = /inválid/i.test(msg) && role === 'alert' && ativo && (await p.locator('#auth-form').count()) === 1;
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `mensagem: “${msg}”; role=${role}; botão reativado: ${ativo}`, page: p };
    }, browser);

    await caso('LOG-03', 'Envio com campos vazios não entra e explica o problema', async (b) => {
      const p = await nova(b);
      await p.click('#auth-form button[type=submit]'); await p.waitForTimeout(800);
      const visivel = await p.locator('#auth-err').isVisible();
      const msg = visivel ? await p.locator('#auth-err').innerText() : '';
      const campoMsg = await p.locator('#auth-root .field-error').count();
      const ok = (await p.locator('#auth-form').count()) === 1 && visivel && /e-mail|senha|preencha|obrigat/i.test(msg);
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `continua na tela de acesso; mensagem: “${msg}”${campoMsg ? '' : '; nenhuma mensagem junto dos campos'}`, page: p };
    }, browser);

    await caso('LOG-04', 'Conta com um único papel entra direto no perfil certo; perfil travado e botão Sair visível', async (b) => {
      const p = await nova(b);
      await entrar(p, 'fornecedor@teste.qa', 'teste-qa-1');
      const h1 = await p.locator('#main-content h1').first().innerText().catch(() => '');
      const papel = await p.locator('#user-role').innerText();
      const travado = await p.locator('#perfil-select').isDisabled();
      const sair = await p.locator('#btn-logout').isVisible();
      const cookieJs = await p.evaluate(() => document.cookie);
      const cookies = await p.context().cookies();
      const s = cookies.find((c) => c.name === 's');
      const ok = papel === 'Fornecedor' && travado && sair && !/(^|;\s*)s=/.test(cookieJs) && s?.httpOnly === true && s?.sameSite === 'Strict';
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `tela “${h1}”; papel “${papel}”; seletor travado: ${travado}; Sair: ${sair}; cookie de sessão httpOnly: ${s?.httpOnly}, SameSite: ${s?.sameSite}, visível ao JavaScript: ${/(^|;\s*)s=/.test(cookieJs)}`, page: p };
    }, browser);

    await caso('LOG-05', 'Conta com vários vínculos escolhe empresa e papel; Administrador da empresa acessa Fornecimentos', async (b) => {
      const p = await nova(b);
      await entrar(p, 'multi@teste.qa', 'teste-qa-2');
      const opcoes = await p.locator('#auth-root [data-i]').allInnerTexts();
      await p.locator('#auth-root [data-i]', { hasText: 'Administrador' }).click(); await p.waitForTimeout(1200);
      const papel = await p.locator('#user-role').innerText();
      await p.locator('#nav-list a', { hasText: 'Fornecimentos' }).click(); await p.waitForTimeout(1000);
      const lista = await p.locator('#for-list-t').innerText().catch(() => '');
      const novo = await p.locator('#btn-novo-for').count();
      const ok = opcoes.length === 3 && papel === 'Administrador da empresa' && /Fornecimentos da empresa/.test(lista) && novo === 1;
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `opções: ${opcoes.join(' | ')}; papel “${papel}”; lista “${lista.split('\n')[0]}”; botão Novo fornecimento: ${novo}`, page: p };
    }, browser);

    await caso('LOG-06', 'Papel sem tela no portal (agente de suporte) é recusado com mensagem clara', async (b) => {
      const p = await nova(b);
      await entrar(p, 'suporte@teste.qa', 'teste-qa-3');
      const t = await p.locator('#auth-root').innerText();
      const ok = (await p.locator('#auth-form').count()) === 1 && /não tem tela neste portal/.test(t);
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `mensagem: “${(t.match(/O papel[^\n]*/) || [''])[0]}”`, page: p };
    }, browser);

    await caso('LOG-07', 'Sair encerra a sessão: volta à tela de acesso e recarregar não reabre o portal', async (b) => {
      const p = await nova(b);
      await entrar(p, 'fornecedor@teste.qa', 'teste-qa-1');
      await p.click('#btn-logout'); await p.waitForTimeout(1200);
      const tela = await p.locator('#auth-form').count();
      const me = await p.evaluate(async () => (await fetch('/api/auth/me')).status);
      await p.reload(); await p.waitForTimeout(800);
      const depois = await p.locator('#auth-form').count();
      const ok = tela === 1 && me === 401 && depois === 1;
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `tela de acesso após Sair: ${tela === 1}; /api/auth/me: ${me}; após recarregar: ${depois === 1 ? 'tela de acesso' : 'portal'}`, page: p };
    }, browser);

    await caso('LOG-08', 'Sessão continua ao recarregar a página', async (b) => {
      const p = await nova(b);
      await entrar(p, 'fornecedor@teste.qa', 'teste-qa-1');
      await p.reload(); await p.waitForTimeout(1200);
      const ok = (await p.locator('#auth-form').count()) === 0 && (await p.locator('#user-role').innerText()) === 'Fornecedor';
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: ok ? 'continua no portal como Fornecedor' : 'pediu login de novo', page: p };
    }, browser);

    await caso('LOG-09', 'Identity-Service fora do ar mostra aviso e permite tentar de novo', async (b) => {
      const p = await nova(b, `http://127.0.0.1:${PORT + 1}`);
      await entrar(p, 'fornecedor@teste.qa', 'teste-qa-1');
      const msg = await p.locator('#auth-err').innerText();
      const ok = /indisponível/i.test(msg) && (await p.locator('#auth-form button[type=submit]').isEnabled());
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `mensagem: “${msg}”`, page: p };
    }, browser);

    await caso('LOG-10', 'Sem login configurado, o portal segue em modo demonstração, sem tela de acesso e sem botão Sair', async (b) => {
      const p = await nova(b, `http://127.0.0.1:${PORT + 2}`);
      const acesso = await p.locator('#auth-form').count();
      const sair = await p.locator('#btn-logout').isVisible();
      const seletor = await p.locator('#perfil-select').isEnabled();
      const ok = acesso === 0 && !sair && seletor;
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: `tela de acesso: ${acesso}; Sair visível: ${sair}; seletor de perfil livre: ${seletor}`, page: p };
    }, browser);
  } finally {
    await browser.close(); srv.kill(); srvFora.kill(); srvDemo.kill(); idSrv.close();
    fs.writeFileSync(path.join(__dirname, 'resultados', 'resultado_login.json'), JSON.stringify(resultados, null, 1));
  }
})();
