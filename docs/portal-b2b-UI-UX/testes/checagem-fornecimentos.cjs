// Checagem própria do QA dos critérios UX-FOR-01 a 08 no projeto-final.
// Motivo: o instrumento DASH_FOR da R5 usa o formulário antigo (antes da issue #22) e não roda mais.
// UX-FOR-01, 02 e 05 seguem a revisão publicada pelo grupo de UX/UI no README do projeto-final
// (reteste de 06/12/2026); os demais seguem o texto do inventário. Nota pela rubrica da R5 (1 / 0,5 / 0).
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
    // FOR-01 (revisado): 7 na vitrine, 0 sem preço, 1 zerada, 6.600 t; lista completa antes dos filtros; publicar recalcula
    let p = await abrir(b);
    const k0 = await kpis(p);
    const kv = (lst, nome) => (lst.find((x) => x.startsWith(nome + '=')) || '').split('=')[1];
    const okA = kv(k0, 'Ofertas na vitrine') === '7' && kv(k0, 'Ofertas sem preço') === '0' && kv(k0, 'Ofertas zeradas') === '1' && /6\.600/.test(kv(k0, 'Estoque disponível') || '');
    reg('UX-FOR-01', 'A', okA, 'KPIs com FOR-A: 7 na vitrine, 0 sem preço, 1 zerada e 6.600 t', k0.join('; '));
    await p.fill('#for-q', 'soja'); await p.waitForTimeout(300);
    const kF = await kpis(p);
    await p.click('#for-clear'); await p.waitForTimeout(300);
    await p.click('#btn-novo-for');
    const nf = p.locator('dialog[open] #for-form');
    await nf.locator('[name=produto_id]').selectOption({ label: 'Milho' }); await nf.locator('[name=quantidade]').fill('5'); await nf.locator('[name=preco]').fill('80,00');
    await nf.locator('[name=cidade]').fill('Jataí'); await nf.locator('[name=uf]').selectOption('GO');
    await nf.locator('[data-submit]').click(); await p.waitForTimeout(1500);
    const kP = await kpis(p);
    reg('UX-FOR-01', 'B', kF.join() === k0.join() && kv(kP, 'Ofertas na vitrine') === '8', 'Contagens usam a lista completa antes dos filtros; publicar recalcula', `com filtro: ${kF.join('; ')}; após publicar: ${kP.join('; ')}`);
    await p.screenshot({ path: path.join(OUT, 'UX-FOR-01.png') }); await p.context().close();

    // FOR-02 (revisado): 8 linhas; produto, categoria, origem, disponível com unidade, preço por unidade, atualização, Alterar; tags Zerada e Fora da vitrine
    p = await abrir(b);
    const th = await p.locator('#for-table thead th').allInnerTexts();
    const n = await linhas(p);
    const corpo = await p.locator('#for-table tbody').innerText();
    const falta = ['Produto', 'Categoria', 'Origem', 'Disponível', 'Preço', 'Atualiza'].filter((c) => !th.some((h) => h.includes(c)));
    const alterar = await p.locator('#for-table tbody [data-acoes]').count();
    reg('UX-FOR-02', 'A', n === 8 && falta.length === 0 && alterar === 8 && /R\$\s?[\d.,]+\/\w+/.test(corpo), 'Oito linhas com produto, categoria, origem, disponível com unidade, preço por unidade, atualização e ação Alterar', `${n} linhas; colunas: ${th.join(' | ')}; faltam: ${falta.join(', ') || 'nenhuma'}; ações: ${alterar}`);
    const zerada = await p.locator('#for-table tbody tr', { hasText: 'Zerada' }).count();
    await p.click('#btn-novo-for');
    const z = p.locator('dialog[open] #for-form');
    await z.locator('[name=produto_id]').selectOption({ label: 'Soja em grão' }); await z.locator('[name=quantidade]').fill('3'); await z.locator('[name=preco]').fill('0');
    await z.locator('[name=cidade]').fill('Rio Verde'); await z.locator('[name=uf]').selectOption('GO');
    await z.locator('[data-submit]').click(); await p.waitForTimeout(1500);
    const fora = await p.locator('#for-table tbody tr', { hasText: 'Rio Verde' }).filter({ hasText: 'Fora da vitrine' }).count();
    reg('UX-FOR-02', 'B', zerada >= 1 && fora === 1, 'Disponível 0 mostra “Zerada”; preço 0 mostra “Fora da vitrine”', `linhas Zerada: ${zerada}; oferta de preço 0 com “Fora da vitrine”: ${fora}`);
    await p.screenshot({ path: path.join(OUT, 'UX-FOR-02.png'), fullPage: true }); await p.context().close();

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

    // FOR-05 (revisado): obrigatórios com labels; unidade vem do produto e aparece junto do preço; quantidade e preço até 2 casas
    p = await abrir(b);
    await p.click('#btn-novo-for');
    const f = p.locator('dialog[open] #for-form');
    await f.locator('[data-submit]').click(); await p.waitForTimeout(300);
    const erros = (await f.locator('.field-error, [id$="-error"]').allInnerTexts()).filter(Boolean);
    const labels = await f.locator('label').allInnerTexts();
    await f.locator('[name=produto_id]').selectOption({ label: 'Soja em grão' });
    const info = await p.locator('#for-prod-info').innerText();
    const precoLbl = (await f.locator('label:has([name=preco]), label[for]').allInnerTexts()).join(' ');
    reg('UX-FOR-05', 'A', erros.length >= 5 && ['Produto', 'Quantidade', 'Preço', 'Cidade', 'UF'].every((x) => labels.some((l) => l.includes(x))) && /\bt\b|ton/i.test(info + precoLbl), 'Produto, quantidade, preço e origem (cidade e UF) obrigatórios com labels; unidade junto do preço', `erros: ${erros.length}; labels: ${labels.join(' | ')}; produto: “${info}”`);
    await f.locator('[name=quantidade]').fill('2,55'); await f.locator('[name=preco]').fill('150,25'); await f.locator('[name=cidade]').fill('Sorriso'); await f.locator('[name=uf]').selectOption('MT');
    await f.locator('[name=quantidade]').fill('2,555'); await f.locator('[data-submit]').click(); await p.waitForTimeout(500);
    const recusou3 = (await p.locator('dialog[open] #for-form').count()) === 1;
    await f.locator('[name=quantidade]').fill('2,55'); await f.locator('[data-submit]').click(); await p.waitForTimeout(1200);
    const aceitou2 = (await p.locator('dialog[open] #for-form').count()) === 0;
    reg('UX-FOR-05', 'B', recusou3 && aceitou2, 'Quantidade e preço aceitam até 2 casas decimais', `2,555 recusado: ${recusou3}; 2,55 e 150,25 aceitos: ${aceitou2}`);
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
