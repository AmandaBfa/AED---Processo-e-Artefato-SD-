// Casos complementares do QA (29/11/2026) para o projeto-final do grupo de UX/UI.
// Bloco IMP: impacto das regras do professor no repositório do Davi (ESP-FRN-001 v2.4 / ESP-PRD-001 v2.5-2.6).
// Uso: node casos-complementares.cjs  (sobe o projeto-final na porta 4310)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const PRODUTO = (process.env.PRODUTO_DIR || require('path').resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final'));
const PORT = 4310, BASE = `http://127.0.0.1:${PORT}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const resultados = [];

async function server() {
  const s = spawn(process.execPath, ['server.js'], { cwd: PRODUTO, env: { ...process.env, PORT: String(PORT) }, stdio: 'ignore' });
  for (let i = 0; i < 50; i++) { try { if ((await fetch(BASE + '/dashboard')).ok) return s; } catch {} await new Promise((r) => setTimeout(r, 200)); }
  throw new Error('servidor não subiu');
}
async function abrir(browser, rota, perfil) {
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.addInitScript((p) => { try { sessionStorage.setItem('portal-demo-perfil', p); } catch {} }, perfil);
  await page.goto(BASE + rota);
  await page.waitForFunction(() => window.portalDemo && !document.querySelector('#main-content .state-loading'));
  await page.waitForTimeout(300);
  return page;
}
async function caso(id, titulo, origem, fn, browser) {
  let st, obs, page;
  try { const r = await fn(browser); st = r.st; obs = r.obs; page = r.page; }
  catch (e) { st = 'ERRO'; obs = String(e).split('\n')[0]; }
  if (page) { try { await page.screenshot({ path: path.join(OUT, id + '.png'), fullPage: true }); await page.context().close(); } catch {} }
  resultados.push({ id, titulo, origem, resultado: st, obs });
  console.log(`${id.padEnd(7)} ${st.padEnd(14)} ${titulo} — ${obs}`);
}
const texto = (p) => p.locator('#main-content').innerText();
async function publicar(page, { produto = 'Soja em grão', qtd = '10', preco = '150,00', cidade = 'Sorriso', uf = 'MT' } = {}) {
  await page.locator('#btn-novo-for').click();
  const f = page.locator('dialog[open] #for-form'); await f.waitFor();
  await f.locator('[name=produto_id]').selectOption({ label: produto });
  await f.locator('[name=quantidade]').fill(qtd);
  await f.locator('[name=preco]').fill(preco);
  await f.locator('[name=cidade]').fill(cidade);
  await f.locator('[name=uf]').selectOption(uf);
  await f.locator('[data-submit]').click();
  await page.waitForTimeout(1200);
}
const kpis = (page) => page.locator('#for-kpis .kpi').evaluateAll((ks) => Object.fromEntries(ks.map((k) => [k.querySelector('h3').textContent.trim(), k.querySelector('.kpi-value').textContent.trim()])));

(async () => {
  const srv = await server();
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  try {
    // ---------------- IMP: impacto das regras do professor ----------------
    await caso('IMP-01', 'Cadastro de oferta com preço 0 é aceito (ESP-FRN v2.4: POST com preço 0 → 201)', 'RN-16; e-mail do grupo de Fornecimento', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'fornecedor');
      const n0 = await page.evaluate(() => window.portalDemo.state.fornecimentos?.length ?? null);
      const linhas0 = await page.locator('#for-table tbody tr').count();
      await publicar(page, { preco: '0' });
      const erro = await page.locator('dialog[open] .field-error, dialog[open] .form-summary:not([hidden])').count();
      const txt = await texto(page);
      const ok = erro === 0 && !(await page.locator('dialog[open] #for-form').count());
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: ok ? 'oferta publicada sem erro de validação' : `formulário recusou preço 0 (erros: ${erro})`, page };
    }, browser);

    await caso('IMP-02', 'Hint do formulário informa que preço 0 não aparece para compradores', 'RN-18 v2.4', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'fornecedor');
      await page.locator('#btn-novo-for').click();
      const hint = await page.locator('dialog[open] #for-form').innerText();
      const ok = /Preço 0 é aceito, mas a oferta não aparece para compradores/.test(hint);
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: ok ? 'texto de ajuda presente no campo Preço' : 'texto de ajuda ausente', page };
    }, browser);

    await caso('IMP-03', 'Oferta com preço 0 é sinalizada como fora da vitrine na lista e nos indicadores', 'RN-18 v2.4 (oferta zerada inclui preço 0)', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'fornecedor');
      const antes = await kpis(page);
      await publicar(page, { produto: 'Milho', preco: '0', qtd: '50' });
      const depois = await kpis(page);
      const linha = await page.locator('#for-table tbody tr', { hasText: 'Milho' }).filter({ hasText: 'R$ 0,00' }).first().innerText().catch(() => '');
      const zerAntes = Number(antes['Ofertas zeradas']), zerDepois = Number(depois['Ofertas zeradas']);
      const comEstAntes = Number(antes['Ofertas com estoque']), comEstDepois = Number(depois['Ofertas com estoque']);
      const sinalizada = zerDepois === zerAntes + 1 || /Zerada|fora da vitrine|não aparece/i.test(linha);
      return { st: sinalizada ? 'PASSOU' : 'FALHOU',
        obs: `“Ofertas com estoque” ${comEstAntes}→${comEstDepois}; “Ofertas zeradas” ${zerAntes}→${zerDepois}; linha: “${linha.replace(/\s+/g, ' ').slice(0, 90)}”. O card diz “Disponível zero: não aparecem para compradores”, mas a oferta de preço 0 também não aparece e não é sinalizada`, page };
    }, browser);

    await caso('IMP-04', 'Alterar oferta para preço 0 é aceito (CA-63: PATCH preco 0 → 200)', 'CA-63', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'fornecedor');
      await page.locator('#for-table [data-acoes]').first().click();
      const f = page.locator('dialog[open] #alt-form'); await f.waitFor();
      await f.locator('[name=preco]').fill('0');
      await page.locator('dialog[open] button', { hasText: 'Salvar alteração' }).click();
      await page.waitForTimeout(1200);
      const aberto = await page.locator('dialog[open] #alt-form').count();
      const row = await page.locator('#for-table tbody tr').first().innerText();
      const ok = !aberto && /R\$\s?0,00/.test(row);
      return { st: ok ? 'PASSOU' : 'FALHOU', obs: ok ? 'preço passou a R$ 0,00 na primeira linha' : `diálogo aberto=${aberto}; linha: ${row.replace(/\s+/g, ' ').slice(0, 100)}`, page };
    }, browser);

    await caso('IMP-05', 'Perfil “Administrador da empresa” (TENANT_ADMIN) consegue cadastrar e alterar fornecimentos', 'RN-01/RN-17 ESP-FRN v2.4; CA-63', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'admin');
      const h1 = await page.locator('h1').first().innerText();
      const botao = await page.locator('#btn-novo-for').count();
      const t = await texto(page);
      const menu = await page.locator('#nav-list a', { hasText: 'Fornecimentos' }).count();
      const ok = botao > 0;
      return { st: ok ? 'PASSOU' : 'FALHOU',
        obs: ok ? 'tela e botão disponíveis' : `rota bloqueada para o perfil (h1 “${h1}”); Fornecimentos ${menu ? 'aparece' : 'não aparece'} no menu do Administrador; tela pede troca para o perfil Fornecedor. O perfil foi criado “só de visualização” na issue #2, antes da resposta do professor (26/11)`, page };
    }, browser);

    await caso('IMP-06', 'Sem tela de alteração/exclusão de produto: mudança do catálogo compartilhado não afeta o front', 'RN-10 ESP-PRD v2.5 (PRODUTO_DE_OUTRA_EMPRESA removido)', async (b) => {
      const page = await abrir(b, '/fornecimentos', 'fornecedor');
      const fora = await page.locator('#nav-list [data-out="Produtos"] .nav-badge').innerText().catch(() => '');
      const src = ['pages.js', 'logic.js', 'core.js', 'app.js', 'mercado.js', 'pedidos.js'].map((f) => fs.readFileSync(path.join(PRODUTO, 'public/js', f), 'utf8')).join('\n');
      const usa = /PRODUTO_DE_OUTRA_EMPRESA|PUT\s+\/api\/v1\/produtos|DELETE\s+\/api\/v1\/produtos/.test(src);
      const ok = /fora do recorte/.test(fora) && !usa;
      return { st: ok ? 'SEM IMPACTO' : 'VERIFICAR', obs: `menu Produtos: “${fora}”; código-fonte cita PRODUTO_DE_OUTRA_EMPRESA ou PUT/DELETE de produto: ${usa ? 'sim' : 'não'}`, page };
    }, browser);

    await caso('IMP-07', 'Instantes com milissegundos não quebram a formatação de datas da tela', 'Contrato de eventos 2.6 (timestamp com .158Z); API REST sem frações', async () => {
      const L = await import(path.join(PRODUTO, 'public/js/logic.js'));
      const a = L.formatDateTime('2026-11-26T12:14:57.158Z'), c = L.formatDateTime('2026-11-26T12:14:57Z');
      const f = L.fornecimentoFromApi({ fornecimento_id: 'X', produto_id: 'PROD-01', unidade: 'TON', preco: 0, quantidade_disponivel: 1, origem: { cidade: 'Sorriso', uf: 'MT' }, atualizado_em: '2026-11-26T12:14:57.158Z' }, [{ produto_id: 'PROD-01', nome: 'Soja em grão', categoria: 'GRAOS' }]);
      const ok = a === c && !/Invalid|NaN/.test(a) && f.preco_centavos === 0;
      return { st: ok ? 'SEM IMPACTO' : 'FALHOU', obs: `formatDateTime com ms = “${a}”, sem ms = “${c}”; o front não consome eventos e a API REST não mudou` };
    }, browser);

    await caso('IMP-08', 'Vitrine do Mercado não lista oferta com preço 0', 'RN-18 v2.4 (mesma regra aplicada no mock do mercado-service)', async () => {
      const src = fs.readFileSync(path.join(PRODUTO, 'public/js/mercado.js'), 'utf8');
      const filtros = (src.match(/precoUnitario > 0/g) || []).length;
      return { st: filtros >= 3 ? 'PASSOU' : 'FALHOU', obs: `inspeção de código: ${filtros} filtros “precoUnitario > 0” (vitrine, balanço e elegíveis do leilão). Não há oferta de preço 0 na fixture para teste dinâmico` };
    }, browser);

  } finally {
    await browser.close(); srv.kill();
    fs.writeFileSync(path.join(__dirname, 'resultados', 'resultado_complementares.json'), JSON.stringify(resultados, null, 1));
  }
})();
