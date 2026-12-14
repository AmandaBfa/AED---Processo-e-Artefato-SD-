// Testes das mudanças de 10/12 (noite) a 12/12 do projeto-final (commits 4816845 a d15b935) — QA.
// Sobe o servidor do frontend com Identity, Produtos, Demandas, Mercado e Negociação SIMULADOS neste arquivo.
// Os formatos de resposta do Mercado copiam os que a API real devolveu no site oficial em 13/12/2026.
// Credenciais usadas: só de teste, criadas aqui.
// Uso: node novidades-13-12.cjs            (cópia de repositorios-analisados)
//      PRODUTO_DIR=<pasta> ROTULO=d15b935 node novidades-13-12.cjs
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const PRODUTO = process.env.PRODUTO_DIR || path.resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final');
const ROTULO = process.env.ROTULO || 'atual';
const P_REAL = 4360, P_FAKE = 4396;
const BASE = `http://127.0.0.1:${P_REAL}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const resultados = [];

// ---------- Serviços simulados ----------
const TENANT = '11111111-1111-4111-8111-111111111111';
const CAFE = '7db4d1c7-fe38-4119-90d9-05b4160257a8';
const BATATA = 'f6294438-eb83-4ec3-a222-1935332eb698';
const NEG = '2fbf3237-b26d-4f2d-b07d-bdf8de993e51';
const T0 = '2026-12-13T23:34:05.108Z', T1 = '2026-12-13T23:37:05.108Z';
const produtos = [
  { produto_id: CAFE, nome: 'Café arábica QA', categoria: 'GRAOS', unidade: 'KG', tipo_transporte: 'SECO', peso_unitario_kg: 1 },
  { produto_id: BATATA, nome: 'Batata QA', categoria: 'HORTIFRUTI', unidade: 'kg', tipo_transporte: 'ventilado', peso_unitario_kg: null },
];
const fake = http.createServer(async (req, res) => {
  let body = ''; for await (const c of req) body += c;
  const u = new URL(req.url, 'http://x');
  const json = (s, o) => { res.writeHead(s, { 'Content-Type': 'application/json' }); res.end(s === 204 ? undefined : JSON.stringify(o)); };
  const ctxs = [{ tenant_id: TENANT, legal_name: 'Matriz QA', available_scopes: ['BUYER', 'SUPPLIER'] }];
  if (u.pathname === '/api/v1/auth/login') {
    return json(200, { access_token: 'tk-BUYER', refresh_token: 'rt', refresh_expires_in: 900, user: { id: 'u1', email: 'qa@teste.qa', name: 'QA' },
      available_contexts: ctxs });
  }
  const scope = (req.headers.authorization || '').replace('Bearer tk-', '');
  if (!scope) return json(401, { status: 401 });
  if (u.pathname === '/api/v1/auth/switch-context') {
    const b = JSON.parse(body || '{}');
    return json(200, { access_token: `tk-${b.target_scope}`, refresh_token: 'rt', context: { tenant_id: TENANT, active_scope: b.target_scope, legal_name: 'Matriz QA' } });
  }
  if (u.pathname === '/api/v1/auth/me') return json(200, { tenant_id: TENANT, active_scope: scope, view_mode: 'SINGLE', available_contexts: ctxs });
  if (u.pathname === '/api/v1/auth/logout') return json(204);
  if (u.pathname === '/api/v1/produtos') return json(200, { itens: produtos, page: 1, size: 100, total: produtos.length });
  if (u.pathname === '/api/v1/demandas') return json(200, { items: [], page: 1, size: 20, total: 0 });
  if (u.pathname === `/api/v1/mercado/produtos/${CAFE}/ofertas`) {
    return json(200, { items: [{ apta: null, fornecedorId: '22222222-2222-4222-8222-222222222222', fornecimentoId: 'e7496df5-671e-48ad-985c-c7a6c67d04a8', origem: { cidade: 'Goiânia', uf: 'GO' }, preco: 45, quantidadeDisponivel: 100 }], page: 1, size: 10, total: 1 });
  }
  if (u.pathname === `/api/v1/mercado/produtos/${BATATA}/ofertas`) {
    return json(404, { status: 404, codigo: 'PRODUTO_NAO_ENCONTRADO', detail: 'Produto não encontrado.', instance: u.pathname });
  }
  if (u.pathname === '/api/v1/mercado/negociacoes') {
    return json(200, { items: [{ negociacaoId: NEG, modo: 'LEILAO_DIRETO', produtoId: CAFE, situacao: 'CONCLUIDA', quantidadeTotal: 100, valorReferencia: 4500, definidaEm: T0 }], page: 1, size: 10, total: 1 });
  }
  if (u.pathname === `/api/v1/mercado/negociacoes/${NEG}`) {
    return json(200, { negociacaoId: NEG, modo: 'LEILAO_DIRETO', produtoId: CAFE, unidade: 'KG', situacao: 'CONCLUIDA', demandaId: null, compradorId: null, compraImediata: false,
      quantidadeTotal: 100, valorReferencia: 4500, precoInicial: 4500, incrementoMinimo: 45, iniciaEm: T0, encerraEm: T1,
      itens: [{ fornecimentoId: 'e7496df5-671e-48ad-985c-c7a6c67d04a8', fornecedorId: '22222222-2222-4222-8222-222222222222', quantidade: 100, precoUnitario: 45, valorItem: 4500, participacao: 1, origem: { uf: 'GO', cidade: 'Goiânia' } }],
      definidaEm: T0, encerradaEm: T1, agora: new Date().toISOString() });
  }
  if (u.pathname.startsWith('/api/v1/negociacoes')) return json(200, { items: [], page: 1, size: 10, total: 0 });
  if (u.pathname.startsWith('/api/v1/pedidos')) return json(200, { items: [], page: 1, size: 10, total: 0 });
  return json(404, { status: 404 });
});

async function subir(port, env) {
  const limpo = { ...process.env, NODE_OPTIONS: '', PORT: String(port) };
  for (const k of ['SESSION_SECRET', 'NODE_ENV', 'VERCEL', 'AUTH_MODE', 'HOST']) delete limpo[k];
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

const ir = async (p, rota) => {
  await p.evaluate((r) => { const a = document.createElement('a'); a.href = r; a.dataset.link = ''; document.body.append(a); a.click(); a.remove(); }, rota);
  await espera(1500);
};

(async () => {
  await new Promise((r) => fake.listen(P_FAKE, '127.0.0.1', r));
  const F = `http://127.0.0.1:${P_FAKE}`;
  const servidor = await subir(P_REAL, { IDENTITY_BASE_URL: F, PRODUTOS_BASE_URL: F, DEMANDA_BASE_URL: F, MERCADO_BASE_URL: F, NEGOCIACAO_BASE_URL: F, PEDIDOS_BASE_URL: F });

  await caso('N13-01', 'Sem sessão: página vai para /login e arquivos internos respondem 401 (9190090)', async () => {
    const pag = await fetch(BASE + '/dashboard', { redirect: 'manual' });
    const js = await fetch(BASE + '/js/app.js');
    const hist = await fetch(BASE + '/fixtures.json');
    return { ok: pag.status === 302 && js.status === 401 && hist.status === 401, obs: `/dashboard ${pag.status} → ${pag.headers.get('location')}; /js/app.js ${js.status}; /fixtures.json ${hist.status}` };
  });

  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, locale: 'pt-BR', timezoneId: 'America/Sao_Paulo' });
  const p = await ctx.newPage();
  await p.goto(BASE + '/'); await p.fill('#auth-email', 'comprador@teste.qa'); await p.fill('input[type=password]', 'teste-qa'); await p.keyboard.press('Enter');
  await p.waitForSelector('[data-i]', { timeout: 10000 }).then(() => p.click('[data-i="0"]')).catch(() => {});
  await p.waitForSelector('#page-title'); await espera(1500);

  await caso('N13-02', 'Faixa “dados fictícios” saiu do portal (F-12 e F-19)', async () => {
    const faixa = await p.locator('.demo-banner').count();
    const texto = await p.locator('body').innerText();
    return { ok: faixa === 0 && !/fictíci/i.test(texto), obs: `faixa: ${faixa ? 'presente' : 'ausente'}; “fictício” no texto: ${/fictíci/i.test(texto)}` };
  });

  await caso('N13-03', 'Menu mostra só as telas do perfil (628c1f9)', async () => {
    const itens = await p.locator('#nav-list a').allInnerTexts();
    const nomes = itens.map((t) => t.split('\n').pop().trim());
    return { ok: !nomes.includes('Fornecimentos') && nomes.includes('Mercado'), obs: `Comprador vê: ${nomes.join(', ')}` };
  });

  await caso('N13-04', 'Vitrine mostra o preço da oferta (F-26)', async () => {
    await ir(p, `/mercado/produtos/${CAFE}/ofertas`);
    const linha = await p.locator('#main-content table tbody tr').first().innerText();
    await p.screenshot({ path: path.join(OUT, `N13-04-vitrine-${ROTULO}.png`) });
    return { ok: !/NaN/.test(linha) && /45,00/.test(linha), obs: `linha da oferta: “${linha.replace(/\s+/g, ' ').trim()}”; API manda o campo preco: 45` };
  });

  await caso('N13-05', 'Lista “Negociações do Mercado” mostra a data (F-26)', async () => {
    await ir(p, '/mercado/negociacoes');
    const linha = await p.locator('#main-content table tbody tr').first().innerText();
    return { ok: !/NaN/.test(linha), obs: `linha: “${linha.replace(/\s+/g, ' ').trim()}”; API manda definidaEm` };
  });

  await caso('N13-06', 'Formação do leilão: início, fim e preço inicial coerentes (F-26 e F-28)', async () => {
    await ir(p, `/mercado/negociacoes/${NEG}`);
    const t = (await p.locator('#main-content').innerText()).replace(/\s+/g, ' ');
    const ini = /Início (\S+ \S+)/.exec(t)?.[1], fim = /Fim (\S+ \S+)/.exec(t)?.[1], preco = /Preço inicial (R\$ [\d.,]+(?: \/ \S+)?)/.exec(t)?.[1];
    await p.screenshot({ path: path.join(OUT, `N13-06-formacao-${ROTULO}.png`) });
    return { ok: !/NaN/.test(`${ini}${fim}`) && !/4\.500,00 \/ kg/.test(preco || ''), obs: `Início: ${ini}; Fim: ${fim}; Preço inicial: ${preco} (lote de 100 kg a R$ 45,00/kg)` };
  });

  await caso('N13-07', 'Produto que o Mercado não conhece não leva a erro com “Tentar novamente” (F-27)', async () => {
    await ir(p, `/mercado/produtos/${BATATA}/ofertas`);
    const t = (await p.locator('#main-content').innerText()).replace(/\s+/g, ' ');
    const erro = /Erro: Produto não encontrado/.test(t), retry = /Tentar novamente/.test(t);
    return { ok: !(erro && retry), obs: `produto listado no seletor da vitrine; mensagem de erro: ${erro}; botão Tentar novamente: ${retry}` };
  });

  await caso('N13-08', 'Rotas históricas NG-2048, FR-1084 e PD-4578 respondem página não encontrada (d15b935)', async () => {
    const st = [];
    for (const r of ['/negociacoes/NG-2048', '/fretes/entregas/FR-1084', '/pedidos/PD-4578']) st.push(`${r} ${(await p.request.get(BASE + r)).status()}`);
    return { ok: st.every((s) => s.endsWith('404')), obs: st.join('; ') };
  });

  await caso('N13-09', 'Trocar escopo pelo menu da conta, sem novo login (4652fa7)', async () => {
    await ir(p, '/pedidos');
    await p.click('#btn-account'); await p.click('#btn-scope-toggle');
    await p.locator('.scope-option').first().click(); await espera(1500);
    const papel = await p.locator('#user-role').innerText();
    const itens = (await p.locator('#nav-list a').allInnerTexts()).map((t) => t.split('\n').pop().trim());
    await p.reload(); await p.waitForSelector('#page-title'); await espera(1000);
    const depois = await p.locator('#user-role').innerText();
    return { ok: papel === 'Fornecedor' && itens.includes('Fornecimentos') && depois === 'Fornecedor', obs: `papel depois da troca: ${papel}; menu: ${itens.join(', ')}; depois de recarregar: ${depois}` };
  });

  await caso('N13-10', 'Tela de acesso restrito cabe em 320 px (F-15)', async () => {
    await p.setViewportSize({ width: 320, height: 640 });
    await ir(p, '/dashboard');
    const sobra = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const titulo = await p.locator('#page-title').innerText();
    return { ok: sobra <= 0 && /acesso restrito/.test(titulo), obs: `tela: “${titulo}”; sobra de largura: ${sobra}px` };
  });

  await browser.close(); servidor.kill(); fake.close();
  const n = resultados.filter((r) => r.resultado === 'PASSOU').length;
  console.log(`${n} de ${resultados.length} passaram (${ROTULO})`);
  fs.mkdirSync(path.join(__dirname, 'resultados'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'resultados', `novidades-13-12-${ROTULO}.json`), JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error(e); process.exit(1); });
