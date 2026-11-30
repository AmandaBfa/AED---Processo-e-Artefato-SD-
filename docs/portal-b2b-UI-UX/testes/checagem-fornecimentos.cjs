// Checagem própria do QA (29/11/2026) dos critérios UX-FOR-01 a 08 no projeto-final.
// Motivo: o instrumento DASH_FOR da R5 usa o formulário antigo (antes da issue #22) e não roda mais.
// Cada critério: subaceite A e B pelo texto do inventário; nota pela rubrica da R5 (1 / 0,5 / 0).
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const PRODUTO = (process.env.PRODUTO_DIR || require('path').resolve(__dirname, '../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final'));
const PORT = 4311, BASE = `http://127.0.0.1:${PORT}`;
const OUT = path.join(__dirname, 'resultados', 'evidencias'); fs.mkdirSync(OUT, { recursive: true });
const R = {};
const reg = (id, sub, ok, nome, det = '') => { (R[id] ??= { A: [], B: [] })[sub].push({ ok, nome, det }); console.log(`${id} ${sub} ${ok ? 'OK ' : 'FALHOU'} ${nome}${det ? ' :: ' + det : ''}`); };

async function abrir(b, perfil = 'fornecedor', rota = '/fornecimentos') {
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.addInitScript((p) => { try { sessionStorage.setItem('portal-demo-perfil', p); } catch {} }, perfil);
  await page.goto(BASE + rota);
  await page.waitForFunction(() => window.portalDemo && document.querySelector('#for-table table'));
  return page;
}
const kpis = (page) => page.locator('#for-kpis .kpi').evaluateAll((ks) => ks.map((k) => `${k.querySelector('h3').textContent.trim()}=${k.querySelector('.kpi-value').textContent.trim()}`));
const linhas = (page) => page.locator('#for-table tbody tr').count();

(async () => {
  const srv = spawn(process.execPath, ['server.js'], { cwd: PRODUTO, env: { ...process.env, PORT: String(PORT) }, stdio: 'ignore' });
  await new Promise((r) => setTimeout(r, 800));
  const b = await chromium.launch({ executablePath: process.env.CHROME_PATH });
  try {
    // FOR-01
    let p = await abrir(b);
    const k0 = await kpis(p);
    reg('UX-FOR-01', 'A', false, 'KPIs “cinco ativos, 6900 t, dois em negociação, três abaixo de 500 t”', `tela mostra: ${k0.join('; ')} (sem status “ativo/em negociação”: removido pela issue #22)`);
    const txt = await p.locator('#for-kpis').innerText();
    reg('UX-FOR-01', 'B', /antes de filtros/.test(txt), 'KPIs calculados sobre a lista completa antes de filtros', txt.split('\n').pop());
    await p.screenshot({ path: path.join(OUT, 'UX-FOR-01.png') }); await p.context().close();

    // FOR-02
    p = await abrir(b);
    const th = await p.locator('#for-table thead th').allInnerTexts();
    const n = await linhas(p);
    const falta = ['Produto', 'Categoria', 'Origem', 'Quantidade', 'Preço', 'Status', 'Atualiza'].filter((c) => !th.some((h) => h.includes(c)));
    reg('UX-FOR-02', 'A', n === 8 && falta.length === 0, 'Oito linhas com produto, categoria, origem, quantidade/unidade, preço, status e atualização', `${n} linhas; colunas: ${th.join(' | ')}; faltam: ${falta.join(', ') || 'nenhuma'}`);
    const acoesNome = await p.locator('#for-table [data-acoes]').first().getAttribute('aria-label');
    const ptbr = /R\$\s?\d/.test(await p.locator('#for-table tbody').innerText());
    reg('UX-FOR-02', 'B', !!acoesNome && ptbr, 'Valores em pt-BR e ações com nome acessível', `ação: “${acoesNome}”`);
    await p.context().close();

    // FOR-03
    p = await abrir(b);
    await p.fill('#for-q', 'SOJA'); await p.selectOption('#for-cat', 'GRAOS'); await p.waitForTimeout(400);
    const filt = await p.locator('#for-table tbody tr').allInnerTexts();
    const okInter = filt.length > 0 && filt.every((l) => /soja/i.test(l) && /Grãos/.test(l));
    reg('UX-FOR-03', 'A', okInter, 'Busca “SOJA” + categoria Grãos mostra só registros que atendem aos dois', `${filt.length} linha(s)`);
    await p.fill('#for-q', 'xyz-inexistente'); await p.waitForTimeout(300);
    const vazio = await p.locator('#for-table').innerText();
    await p.click('#for-clear'); await p.waitForTimeout(300);
    const nClear = await linhas(p);
    await p.fill('#for-q', 'graos'); await p.selectOption('#for-cat', ''); await p.waitForTimeout(300);
    const nAcento = await linhas(p);
    reg('UX-FOR-03', 'B', /nenhum|sem resultado|não encontr/i.test(vazio) && nClear === 8 && nAcento > 0, 'Vazio sem resultados; Limpar restaura 8; ignora acento e caixa', `limpar → ${nClear}; “graos” → ${nAcento}`);
    await p.context().close();

    // FOR-04
    p = await abrir(b);
    await p.click('#btn-novo-for');
    const dlg = p.locator('dialog[open]');
    const titulo = await dlg.locator('h2, h1').first().innerText();
    const fechar = await dlg.getByRole('button', { name: /fechar/i }).count();
    const foco = await p.evaluate(() => document.activeElement?.name || document.activeElement?.id);
    reg('UX-FOR-04', 'A', /Novo fornecimento/.test(titulo) && fechar > 0 && foco === 'produto_id', 'Drawer com título, Fechar e foco inicial no produto', `título “${titulo}”; foco em ${foco}`);
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    const voltou = await p.evaluate(() => document.activeElement?.id);
    await p.click('#btn-novo-for'); await dlg.locator('[name=cidade]').fill('Teste');
    await p.keyboard.press('Escape'); await p.waitForTimeout(300);
    const conf = await p.locator('dialog[open]').last().innerText();
    reg('UX-FOR-04', 'B', voltou === 'btn-novo-for' && /Descartar/.test(conf) && /Continuar editando/.test(conf), 'Escape devolve foco; com alterações pede Descartar ou Continuar editando', `foco após Escape: ${voltou}`);
    await p.context().close();

    // FOR-05
    p = await abrir(b);
    await p.click('#btn-novo-for');
    const f = p.locator('dialog[open] #for-form');
    await f.locator('[data-submit]').click(); await p.waitForTimeout(300);
    const erros = await f.locator('.field-error, [id$="-error"]').allInnerTexts();
    const labels = await f.locator('label').allInnerTexts();
    await f.locator('[name=produto_id]').selectOption({ label: 'Soja em grão' });
    const info = await p.locator('#for-prod-info').innerText();
    const temUnidade = /unidade.*t\b|TON|\bt\b/i.test(info);
    reg('UX-FOR-05', 'A', erros.filter(Boolean).length >= 4 && temUnidade, 'Produto, quantidade, unidade, preço e origem obrigatórios com labels visíveis', `labels: ${labels.join(' | ')}; unidade vem do produto: “${info}”`);
    await f.locator('[name=quantidade]').fill('2,555'); await f.locator('[name=preco]').fill('150,00'); await f.locator('[name=cidade]').fill('Sorriso'); await f.locator('[name=uf]').selectOption('MT');
    await f.locator('[data-submit]').click(); await p.waitForTimeout(800);
    const aceitou3 = (await p.locator('dialog[open] #for-form').count()) === 0;
    reg('UX-FOR-05', 'B', aceitou3, 'Quantidade aceita até três casas decimais (2,555)', aceitou3 ? 'aceito' : 'recusado: o contrato da API (ESP-FRN) aceita só 2 casas');
    await p.context().close();

    // FOR-06
    p = await abrir(b);
    const t0 = await linhas(p);
    await p.click('#btn-novo-for');
    const g = p.locator('dialog[open] #for-form');
    await g.locator('[name=quantidade]').fill('-1'); await g.locator('[name=preco]').fill('abc');
    await g.locator('[data-submit]').click(); await p.waitForTimeout(300);
    const focoErro = await p.evaluate(() => document.activeElement?.name);
    const msgs = await g.locator('.field-error, [id$="-error"]').allInnerTexts();
    reg('UX-FOR-06', 'A', (await p.locator('dialog[open] #for-form').count()) === 1 && msgs.filter(Boolean).length >= 3 && focoErro === 'produto_id', 'Nada é criado; mensagens textuais e foco no primeiro erro', `foco: ${focoErro}; mensagens: ${msgs.filter(Boolean).slice(0, 3).join(' / ')}`);
    await g.locator('[name=produto_id]').selectOption({ label: 'Soja em grão' }); await g.locator('[name=quantidade]').fill('2'); await g.locator('[name=preco]').fill('150,00');
    await g.locator('[name=cidade]').fill('Sorriso'); await g.locator('[name=uf]').selectOption('MT');
    await g.locator('[data-submit]').dblclick(); await p.waitForTimeout(1500);
    const t1 = await p.evaluate(() => window.portalDemo.state.data.fornecimentos.length);
    reg('UX-FOR-06', 'B', t1 === 9, 'Corrigido (soja, 2 t, R$ 150,00, Sorriso/MT) envia; duplo clique cria um só registro', `itens: 8 → ${t1}`);
    await p.context().close();

    // FOR-07
    p = await abrir(b);
    const kA = await kpis(p);
    await p.click('#btn-novo-for');
    const h = p.locator('dialog[open] #for-form');
    await h.locator('[name=produto_id]').selectOption({ label: 'Milho' }); await h.locator('[name=quantidade]').fill('5'); await h.locator('[name=preco]').fill('80,00');
    await h.locator('[name=cidade]').fill('Jataí'); await h.locator('[name=uf]').selectOption('GO');
    await h.locator('[data-submit]').click(); await p.waitForTimeout(1500);
    const msg = await p.locator('#for-msg').innerText();
    const kB = await kpis(p);
    reg('UX-FOR-07', 'A', /publicado/i.test(msg) && /demonstra/i.test(msg) && (await p.locator('#for-table tbody tr', { hasText: 'Jataí' }).count()) >= 1, 'Registro novo na lista e mensagem “Fornecimento publicado em demonstração”', `mensagem: “${msg}”`);
    await p.evaluate(() => window.portalDemo.reset('FOR-A')); await p.waitForTimeout(800);
    const nReset = await p.evaluate(() => window.portalDemo.state.data.fornecimentos.length);
    reg('UX-FOR-07', 'B', (await p.locator('dialog[open] #for-form').count()) === 0 && kA.join() !== kB.join() && nReset === 8, 'Drawer fecha, KPIs atualizam e reset restaura a fixture', `KPIs ${kA.join(', ')} → ${kB.join(', ')}; após reset: ${nReset} itens`);
    await p.context().close();

    // FOR-08
    p = await abrir(b);
    await p.evaluate(() => window.portalDemo.reset('FOR-PAG')); await p.waitForTimeout(800);
    const c1 = await p.locator('#for-count').innerText();
    const n1 = await linhas(p);
    await p.click('#for-pag [data-page="next"]'); await p.waitForTimeout(300);
    const c2 = await p.locator('#for-count').innerText(); const n2 = await linhas(p);
    const nextDis = await p.locator('#for-pag [data-page="next"]').isDisabled();
    reg('UX-FOR-08', 'A', n1 === 10 && n2 === 2 && /1.?10 de 12/.test(c1) && /11.?12 de 12/.test(c2) && nextDis, 'Página 1 = 1-10 de 12; página 2 = 11-12 de 12; limites respeitados', `“${c1}” / “${c2}”`);
    await p.fill('#for-q', 'a'); await p.waitForTimeout(300);
    const pgTxt = await p.locator('#for-pag').innerText();
    await p.evaluate(() => window.portalDemo.reset('FOR-A')); await p.waitForTimeout(800);
    const nxt = await p.locator('#for-pag [data-page="next"]').isDisabled().catch(() => true);
    reg('UX-FOR-08', 'B', /Página 1/.test(pgTxt) && nxt, 'Filtrar volta à página 1; reset com FOR-A (8 itens) não deixa avançar', `paginação após filtro: “${pgTxt.replace(/\s+/g, ' ')}”`);
    await p.context().close();
  } finally {
    await b.close(); srv.kill();
    fs.writeFileSync(path.join(__dirname, 'resultados', 'resultado_for.json'), JSON.stringify(R, null, 1));
  }
})();
