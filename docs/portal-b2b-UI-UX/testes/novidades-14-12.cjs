// Testes das mudanças de 14/12 do projeto-final (PRs #39 a #42 e commit 1660857, até 3ff9f60) — QA.
// Sobe o servidor do frontend com Identity, Produtos, Demandas, Mercado e Negociação SIMULADOS neste arquivo,
// no formato que as APIs reais devolveram no site oficial em 13 e 14/12/2026. Credenciais: só de teste, criadas aqui.
// Uso: node novidades-14-12.cjs            (cópia de repositorios-analisados)
//      PRODUTO_DIR=<pasta> ROTULO=3ff9f60 node novidades-14-12.cjs
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const http = require('http');
const fs = require('fs');
const path = require('path');

const PRODUTO = process.env.PRODUTO_DIR || path.resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final');
const ROTULO = process.env.ROTULO || 'atual';
const P_REAL = 4370, P_FAKE = 4395;
const BASE = `http://127.0.0.1:${P_REAL}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const resultados = [];

// ---------- Serviços simulados ----------
const TENANT = '11111111-1111-4111-8111-111111111111';
const OUTRA = '22222222-2222-4222-8222-222222222222';
const CAFE = '38ae89a7-d69c-4f8b-babf-37f55a6fa1a9';
const D1 = 'a63dabee-f6fb-4c89-8d6f-ee3b0bf20031';
const FORN = 'e7496df5-671e-48ad-985c-c7a6c67d04a8';
const NEGD = 'ceab40ca-0b9c-4bd9-816c-1bf0171086ee';
const AGORA = new Date().toISOString();
const produtos = [
  { produto_id: CAFE, nome: 'Café QA', categoria: 'GRAOS', unidade: 'KG', tipo_transporte: 'SECO' },
  { produto_id: 'b1000000-0000-4000-8000-000000000001', nome: 'Banana QA', categoria: 'HORTIFRUTI', unidade: 'KG', tipo_transporte: 'VENTILADO' },
  { produto_id: 'b1000000-0000-4000-8000-000000000002', nome: 'Batata QA', categoria: 'Hortifrúti', unidade: 'kg', tipo_transporte: 'seco' },
  { produto_id: 'b1000000-0000-4000-8000-000000000003', nome: 'Arroz pacote QA', categoria: 'Mercearia', unidade: 'pacote', tipo_transporte: 'seco' },
  { produto_id: 'b1000000-0000-4000-8000-000000000004', nome: 'Ervilha QA', categoria: 'Congelados', unidade: 'kg', tipo_transporte: 'refrigerado' },
];
let revogada = false;
const enviados = [];
const fake = http.createServer(async (req, res) => {
  let body = ''; for await (const c of req) body += c;
  const u = new URL(req.url, 'http://x');
  const json = (s, o) => { res.writeHead(s, { 'Content-Type': 'application/json' }); res.end(s === 204 ? undefined : JSON.stringify(o)); };
  const ctxs = [{ tenant_id: TENANT, legal_name: 'Matriz QA', available_scopes: ['BUYER', 'SUPPLIER'] }];
  if (u.pathname === '/api/v1/auth/login') {
    const b = JSON.parse(body || '{}');
    const escopo = /fornecedor/.test(b.email) ? 'SUPPLIER' : 'BUYER';
    return json(200, { access_token: `tk-${escopo}`, refresh_token: 'rt', refresh_expires_in: 900, user: { id: 'u1', email: b.email, name: 'QA' },
      available_contexts: [{ ...ctxs[0], available_scopes: [escopo] }] });
  }
  if (u.pathname === '/api/v1/auth/refresh') return revogada ? json(401, { status: 401, codigo: 'REFRESH_REVOGADO' }) : json(200, { access_token: 'tk-BUYER', refresh_token: 'rt' });
  const scope = (req.headers.authorization || '').replace('Bearer tk-', '');
  if (!scope || revogada) return json(401, { status: 401 });
  if (u.pathname === '/api/v1/auth/switch-context') {
    const b = JSON.parse(body || '{}');
    return json(200, { access_token: `tk-${b.target_scope}`, refresh_token: 'rt', context: { tenant_id: TENANT, active_scope: b.target_scope, legal_name: 'Matriz QA' } });
  }
  if (u.pathname === '/api/v1/auth/me') return json(200, { tenant_id: TENANT, active_scope: scope, view_mode: 'SINGLE', available_contexts: ctxs });
  if (u.pathname === '/api/v1/auth/logout') return json(204);
  if (u.pathname === '/api/v1/produtos') return json(200, { itens: produtos, page: 1, size: 100, total: produtos.length });
  if (u.pathname === '/api/v1/fornecimentos' || u.pathname.startsWith('/api/v1/fornecimentos')) return json(200, { itens: [], page: 1, size: 100, total: 0 });
  if (u.pathname === '/api/v1/demandas/abertas/resumo') return json(200, { produtoId: u.searchParams.get('produtoId'), totalDemandas: 2, quantidadeTotal: 200, unidade: 'KG' });
  if (u.pathname === '/api/v1/demandas/abertas') {
    const itens = [
      { demandaId: 'd0000000-0000-4000-8000-000000000001', produtoId: CAFE, unidade: 'KG', quantidade: 100, destino: { cidade: 'Brasília', uf: 'DF' }, prazoDesejado: '2026-12-26T00:00:00.000Z', tipo: 'UNICA', criadoEm: '2026-12-14T20:27:00.000Z' },
      { demandaId: 'd0000000-0000-4000-8000-000000000002', produtoId: CAFE, unidade: 'KG', quantidade: 100, destino: { cidade: 'Brasília', uf: 'DF' }, prazoDesejado: '2026-12-19T00:00:00.000Z', tipo: 'UNICA', criadoEm: '2026-12-14T20:24:00.000Z' },
    ];
    return json(200, { items: itens, page: 1, size: 10, total: itens.length });
  }
  if (u.pathname === '/api/v1/demandas') {
    return json(200, { items: [{ demandaId: D1, compradorId: TENANT, produtoId: CAFE, unidade: 'KG', quantidade: 100, precoMaximo: 50, destino: { cidade: 'Goiânia', uf: 'GO' }, prazoDesejado: '2026-12-20T00:00:00.000Z', tipo: 'UNICA', status: 'ATIVA', criadoEm: '2026-12-14T15:00:00.000Z' }], page: 1, size: 100, total: 1 });
  }
  if (u.pathname === `/api/v1/mercado/demandas/${D1}`) {
    return json(200, { demandaId: D1, produtoId: CAFE, quantidade: 100, saldo: 100, emNegociacao: 0, saldoNegociavel: 100, precoMaximo: 50, destino: { cidade: 'Goiânia', uf: 'GO' }, prazo: '2026-12-20T00:00:00.000Z', situacao: 'AGUARDANDO', prazoVencido: false });
  }
  if (u.pathname === `/api/v1/mercado/produtos/${CAFE}/balanco`) return json(200, { produtoId: CAFE, situacao: 'EQUILIBRIO', situacaoDesde: null, ofertaTotal: 80, demandaTotal: 100, excessoDemanda: 20 });
  if (u.pathname === `/api/v1/mercado/produtos/${CAFE}/ofertas`) {
    const comDemanda = !!u.searchParams.get('demandaId');
    return json(200, { items: [{ apta: comDemanda ? true : null, fornecedorId: OUTRA, fornecimentoId: FORN, origem: { cidade: 'Goiânia', uf: 'GO' }, preco: 45, quantidadeDisponivel: 80 }], page: 1, size: 10, total: 1 });
  }
  if (u.pathname === '/api/v1/mercado/negociacoes' && req.method === 'POST') {
    enviados.push(JSON.parse(body || '{}'));
    return json(201, { negociacaoId: NEGD });
  }
  if (u.pathname === `/api/v1/negociacoes/${NEGD}`) {
    return json(200, { negociacaoId: NEGD, modo: 'VENDA_DIRETA', status: 'ABERTO', produtoId: CAFE, quantidade: 10, precoOferta: 45, precoAtual: 40, fornecedorId: OUTRA, compradorId: TENANT,
      demandaId: D1, fornecimentoId: FORN, compraImediata: false, vez: 'FORNECEDOR', totalPropostas: 2, reservaSituacao: 'CONFIRMADA', criadoEm: '2026-12-14T15:00:00.000Z', expiraEm: '2026-12-16T15:00:00.000Z', agora: AGORA, acoesPermitidas: [] });
  }
  if (u.pathname === `/api/v1/negociacoes/${NEGD}/propostas`) {
    return json(200, { items: [
      { sequencia: 1, autor: 'FORNECEDOR', precoUnitario: 45, criadoEm: '2026-12-14T15:00:00.000Z' },
      { sequencia: 2, autor: 'COMPRADOR', precoUnitario: 40, criadoEm: '2026-12-14T15:05:00.000Z' },
    ], page: 1, size: 100, total: 2 });
  }
  if (u.pathname.startsWith('/api/v1/negociacoes') || u.pathname.startsWith('/api/v1/pedidos') || u.pathname.startsWith('/api/v1/mercado')) return json(200, { items: [], page: 1, size: 10, total: 0 });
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
  await espera(1800);
};

async function entrar(browser, email) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 800 }, locale: 'pt-BR', timezoneId: 'America/Sao_Paulo' });
  const p = await ctx.newPage();
  await p.goto(BASE + '/'); await p.fill('#auth-email', email); await p.fill('input[type=password]', 'teste-qa'); await p.keyboard.press('Enter');
  await p.waitForSelector('[data-i]', { timeout: 6000 }).then(() => p.click('[data-i="0"]')).catch(() => {});
  await p.waitForSelector('#page-title', { timeout: 10000 }); await espera(1200);
  return { ctx, p };
}

(async () => {
  await new Promise((r) => fake.listen(P_FAKE, '127.0.0.1', r));
  const F = `http://127.0.0.1:${P_FAKE}`;
  const servidor = await subir(P_REAL, { IDENTITY_BASE_URL: F, PRODUTOS_BASE_URL: F, FORNECIMENTOS_BASE_URL: F, DEMANDA_BASE_URL: F, MERCADO_BASE_URL: F, NEGOCIACAO_BASE_URL: F, PEDIDOS_BASE_URL: F });
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });

  // ----- Comprador -----
  const { ctx: cc, p } = await entrar(browser, 'comprador@teste.qa');

  await caso('N14-01', 'Filtro de categoria de Produtos usa as categorias do catálogo (F-22, PR #41)', async () => {
    await ir(p, '/produtos');
    const ops = await p.locator('#prod-cat option').allInnerTexts();
    return { ok: ops.includes('Mercearia') && ops.includes('Congelados'), obs: `opções: ${ops.join(', ')}` };
  });

  await caso('N14-02', 'Mesma categoria com grafias diferentes aparece uma vez só e filtra todos os produtos dela (F-31)', async () => {
    const ops = await p.locator('#prod-cat option').allInnerTexts();
    const repetidas = ops.filter((t, i) => ops.indexOf(t) !== i);
    const valores = await p.locator('#prod-cat option').evaluateAll((os) => os.map((o) => o.value));
    const primeiro = valores[ops.indexOf('Hortifrúti')];
    await p.selectOption('#prod-cat', primeiro); await espera(500);
    const vistos = await p.locator('#prod-table tbody th').allInnerTexts();
    await p.screenshot({ path: path.join(OUT, `N14-02-categoria-repetida-${ROTULO}.png`) });
    return { ok: repetidas.length === 0 && vistos.length === 2, obs: `repetidas: ${repetidas.join(', ') || 'nenhuma'}; “Hortifrúti” mostra ${vistos.length} de 2 produtos (${vistos.join(', ')})` };
  });

  await caso('N14-03', 'Vitrine com demanda: oferta apta tem “Comprar” e “Negociar” (PR #42)', async () => {
    await ir(p, `/mercado/produtos/${CAFE}/ofertas?demandaId=${D1}`);
    await espera(800);
    const comprar = await p.locator('[data-comprar]').count(), negociar = await p.locator('[data-negociar]').count();
    const linha = (await p.locator('#vit-table tbody tr').first().innerText()).replace(/\s+/g, ' ');
    await p.screenshot({ path: path.join(OUT, `N14-03-vitrine-comprar-${ROTULO}.png`) });
    return { ok: comprar === 1 && negociar === 1, obs: `botões Comprar: ${comprar}, Negociar: ${negociar}; linha: “${linha.trim()}”` };
  });

  await caso('N14-04', '“Comprar” mostra o total e envia compraImediata: true (PR #42)', async () => {
    await p.click('[data-comprar]'); await espera(500);
    const dlg = (await p.locator('dialog[open]').last().innerText()).replace(/\s+/g, ' ');
    const temTotal = /Total da compra R\$ 3\.600,00/.test(dlg);
    await p.screenshot({ path: path.join(OUT, `N14-04-confirmar-compra-${ROTULO}.png`) });
    await p.click('[data-submit]'); await espera(1500);
    const corpo = enviados[enviados.length - 1] || {};
    return { ok: temTotal && corpo.compraImediata === true && corpo.quantidade === 80, obs: `total no diálogo: ${temTotal ? 'R$ 3.600,00 (80 kg × R$ 45,00)' : 'não encontrado'}; corpo enviado: ${JSON.stringify(corpo)}` };
  });

  await caso('N14-05', 'Venda direta: preço anunciado fora da lista e propostas numeradas a partir de 1 (PR #42)', async () => {
    await ir(p, `/negociacoes/${NEGD}`);
    await espera(1000);
    const t = (await p.locator('#neg-propostas').innerText()).replace(/\s+/g, ' ');
    const anunciado = /Preço anunciado na vitrine/i.test(t), prop1 = /Proposta 1/.test(t), prop2 = /Proposta 2/.test(t);
    await p.screenshot({ path: path.join(OUT, `N14-05-venda-direta-${ROTULO}.png`) });
    return { ok: anunciado && prop1 && !prop2, obs: `quadro do preço anunciado: ${anunciado}; “Proposta 1” (contraproposta do comprador): ${prop1}; “Proposta 2”: ${prop2}` };
  });

  await caso('N14-06', 'Sessão revogada no Identity: apaga o cookie e leva ao login com next (PR #40)', async () => {
    await ir(p, '/demandas');
    revogada = true;
    await p.click('#nav-list a[href="/pedidos"]').catch(() => ir(p, '/pedidos'));
    await p.waitForURL(/\/login/, { timeout: 8000 }).catch(() => {});
    const url = new URL(p.url());
    const cookies = await cc.cookies(BASE);
    revogada = false;
    return { ok: url.pathname === '/login' && cookies.length === 0, obs: `endereço: ${url.pathname}${url.search}; cookies restantes: ${cookies.length}` };
  });
  await cc.close();

  // ----- Fornecedor -----
  const { ctx: cf, p: f } = await entrar(browser, 'fornecedor@teste.qa');
  await caso('N14-07', 'Fornecedor vê “Demandas abertas” com filtro por produto e resumo (PR #41)', async () => {
    await ir(f, '/fornecimentos'); await espera(800);
    const titulo = await f.locator('#dab-t').innerText().catch(() => '');
    await f.selectOption('#dab-prod', CAFE); await espera(1200);
    const resumo = await f.locator('#dab-resumo').innerText();
    const linhas = await f.locator('#dab-t').locator('xpath=ancestor::section[1]').locator('tbody tr').count();
    await f.locator('#dab-t').scrollIntoViewIfNeeded();
    await f.screenshot({ path: path.join(OUT, `N14-07-demandas-abertas-${ROTULO}.png`) });
    return { ok: /Demandas abertas/.test(titulo) && linhas === 2 && /2 demanda/.test(resumo), obs: `título: “${titulo.trim()}”; linhas: ${linhas}; resumo: “${resumo.trim()}”` };
  });
  await cf.close();

  await browser.close(); servidor.kill(); fake.close();
  const n = resultados.filter((r) => r.resultado === 'PASSOU').length;
  console.log(`${n} de ${resultados.length} passaram (${ROTULO})`);
  fs.mkdirSync(path.join(__dirname, 'resultados'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'resultados', `novidades-14-12-${ROTULO}.json`), JSON.stringify(resultados, null, 2));
})().catch((e) => { console.error(e); process.exit(1); });
