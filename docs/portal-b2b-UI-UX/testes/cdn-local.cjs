// Shim de teste (QA, 29/11/2026): o ambiente de testes não tem internet.
// Serve o Leaflet 1.9.4 (mesma versão do CDN, instalado do npm) quando a página pede unpkg.com
// e devolve um PNG vazio para os tiles do OpenStreetMap. Não altera o produto testado.
// Uso: NODE_OPTIONS="--require ./cdn-local.cjs" node <instrumento>
const fs = require('fs');
const path = require('path');
const pw = require('playwright');
const DIST = require('path').dirname(require.resolve('leaflet/dist/leaflet.js'));
const PNG = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+ip1sAAAAASUVORK5CYII=', 'base64');
const externas = [];

async function rotas(ctx) {
  await ctx.route('https://unpkg.com/leaflet@1.9.4/dist/**', (route) => {
    const f = path.join(DIST, new URL(route.request().url()).pathname.replace('/leaflet@1.9.4/dist/', ''));
    externas.push(route.request().url());
    if (!fs.existsSync(f)) return route.fulfill({ status: 404, body: '' });
    route.fulfill({ status: 200, body: fs.readFileSync(f), contentType: f.endsWith('.css') ? 'text/css' : f.endsWith('.png') ? 'image/png' : 'application/javascript' });
  });
  await ctx.route('https://tile.openstreetmap.org/**', (route) => { externas.push(route.request().url()); route.fulfill({ status: 200, body: PNG, contentType: 'image/png' }); });
}

const launchOrig = pw.chromium.launch.bind(pw.chromium);
pw.chromium.launch = async (...args) => {
  const o0 = { ...(args[0] || {}) }; o0.args = [...(o0.args || []), '--lang=pt-BR']; const browser = await launchOrig(o0, ...args.slice(1));
  const newCtx = browser.newContext.bind(browser);
  browser.newContext = async (...a) => { const o = { locale: 'pt-BR', timezoneId: 'America/Sao_Paulo', ...(a[0] || {}) }; const ctx = await newCtx(o, ...a.slice(1)); await rotas(ctx); return ctx; };
  const newPage = browser.newPage.bind(browser);
  browser.newPage = async (...a) => { const ctx = await browser.newContext(...a); return ctx.newPage(); };
  return browser;
};
process.on('exit', () => { if (externas.length) process.stderr.write(`[cdn_shim] ${externas.length} pedidos externos atendidos localmente (unpkg/OSM)\n`); });
