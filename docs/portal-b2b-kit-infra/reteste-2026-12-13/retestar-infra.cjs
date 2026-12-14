'use strict';
// Node.js >= 22. Only standard modules. Never writes passwords, cookies or tokens.
const fs = require('node:fs');
const path = require('node:path');
const https = require('node:https');
const http = require('node:http');
const tls = require('node:tls');
const dns = require('node:dns').promises;
const { execFileSync } = require('node:child_process');
const BASE = 'https://portal-b2b.printf-pedro.com.br';
const RAW = 'https://portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com';
const OUT = path.join(__dirname, 'evidencias');
fs.mkdirSync(OUT, { recursive: true });
const report = { started: new Date().toISOString(), timezone: 'America/Sao_Paulo', base: BASE, tlsVerification: true, redirectsFollowed: false, requests: [], personas: [] };
const allowedHeaders = ['content-type', 'strict-transport-security', 'location', 'x-correlation-id', 'x-served-by', 'x-service-name', 'x-content-type-options', 'x-frame-options', 'referrer-policy', 'permissions-policy', 'server', 'date'];
function summary(buffer, route) {
  const text = buffer.toString('utf8');
  try {
    const data = JSON.parse(text);
    const result = { type: Array.isArray(data) ? 'array' : 'object', keys: Object.keys(data).sort() };
    if (route.startsWith('/health')) {
      result.status = data.status;
      // Public readiness contains no service addresses. Store exactly that public response.
      result.publicHealth = data;
    }
    if (route === '/.well-known/jwks.json') {
      result.keyCount = Array.isArray(data.keys) ? data.keys.length : 0;
      result.keysSummary = (data.keys || []).map(k => ({ kty: k.kty, alg: k.alg, use: k.use, hasKid: !!k.kid, hasPrivateMaterial: ['d','p','q','dp','dq','qi','k'].some(key => key in k) }));
    }
    if (route === '/api/v1' || route === '/api/v1/' || route.startsWith('/api/v1/rota-inexistente-qa')) result.publicError = data;
    return result;
  } catch { return { type: 'text', bytes: buffer.length, title: text.match(/<title>([^<]*)<\/title>/i)?.[1] }; }
}
function request(label, route, options = {}) {
  const url = new URL(route, options.base || BASE);
  const started = Date.now();
  return new Promise(resolve => {
    const headers = { 'User-Agent': 'QA-Infra-Reteste/1.0', 'X-Correlation-Id': 'qa-infra-' + Date.now() + '-' + report.requests.length, ...options.headers };
    const payload = options.json ? JSON.stringify(options.json) : undefined;
    if (payload) { headers['Content-Type'] = 'application/json'; headers['Content-Length'] = Buffer.byteLength(payload); }
    const req = (url.protocol === 'https:' ? https : http).request(url, { method: payload ? 'POST' : 'GET', headers, timeout: 15000, rejectUnauthorized: true, agent: false, ...(options.ip ? { lookup: (_host, _opts, cb) => cb(null, [{address: options.ip, family: 4}]) } : {}) }, res => {
      const chunks = [];
      res.on('data', chunk => chunks.push(chunk));
      res.on('end', () => {
        const body = Buffer.concat(chunks);
        const entry = { label, at: new Date().toISOString(), method: payload ? 'POST' : 'GET', url: url.href, resolvedIp: options.ip, status: res.statusCode, elapsedMs: Date.now() - started, tlsAuthorized: url.protocol === 'https:' ? res.socket.authorized : undefined, headers: Object.fromEntries(allowedHeaders.filter(k => res.headers[k] !== undefined).map(k => [k, res.headers[k]])), body: summary(body, url.pathname) };
        report.requests.push(entry);
        console.log(`${label}: HTTP ${entry.status}, HSTS=${!!entry.headers['strict-transport-security']}, node=${entry.headers['x-served-by'] || '-'}`);
        let data; try { data = JSON.parse(body.toString('utf8')); } catch {}
        resolve({ entry, data });
      });
    });
    req.on('timeout', () => req.destroy(new Error('Request timed out')));
    req.on('error', error => {
      const entry = { label, at: new Date().toISOString(), method: payload ? 'POST' : 'GET', url: url.href, status: null, elapsedMs: Date.now() - started, error: { code: error.code, message: error.message } };
      report.requests.push(entry);
      console.log(`${label}: ${error.code || error.message}`);
      resolve({ entry });
    });
    req.end(payload);
  });
}
function certificate() {
  return new Promise(resolve => {
    const socket = tls.connect({ host: new URL(BASE).hostname, port: 443, servername: new URL(BASE).hostname, rejectUnauthorized: true }, () => {
      const cert = socket.getPeerCertificate();
      const result = { authorized: socket.authorized, protocol: socket.getProtocol(), subject: cert.subject, issuer: cert.issuer, subjectAltName: cert.subjectaltname, validFrom: cert.valid_from, validTo: cert.valid_to, fingerprint256: cert.fingerprint256 };
      socket.end(); resolve(result);
    });
    socket.setTimeout(15000, () => socket.destroy(new Error('TLS timeout')));
    socket.on('error', error => resolve({ authorized: false, error: { code: error.code, message: error.message } }));
  });
}
function personas(file) {
  if (!file) return [];
  const values = {};
  for (const line of fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/)) {
    const match = line.match(/^\s*(QA_PERSONA_\d+_(?:PERFIL|EMAIL|SENHA))\s*=\s*(.*?)\s*$/);
    if (match) values[match[1]] = match[2].replace(/^(['"])(.*)\1$/, '$2');
  }
  return Array.from({ length: 9 }, (_, n) => { const key = `QA_PERSONA_${n + 1}_`; return { profile: values[key + 'PERFIL'], email: values[key + 'EMAIL'], password: values[key + 'SENHA'] }; }).filter(p => p.email && p.password);
}
async function main() {
  report.cloneHead = execFileSync('git', ['-C', (process.env.QA_INFRA_ROOT || path.resolve(__dirname, '../../../../portal-b2b-kit-infra')), 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
  report.dns = { cname: await dns.resolveCname(new URL(BASE).hostname), ipv4: await dns.resolve4(new URL(BASE).hostname) };
  report.certificate = await certificate();
  console.log(`TLS certificate authorized=${report.certificate.authorized}`);
  const routes = ['/', '/login', '/health', '/health/live', '/health/ready', '/health/ready?full=true', '/.well-known/jwks.json', '/api/v1/rota-inexistente-qa', '/api/v1', '/api/v1/', '/api/auth/me', '/api/v1/auth/me', '/pedidos'];
  for (const route of routes) await request(`anonymous ${route}`, route);
  await request('HTTP redirect', '/login', { base: BASE.replace('https:', 'http:') });
  await request('raw ALB hostname negative control', '/health/ready', { base: RAW });
  for (const ip of report.dns.ipv4) {
    for (const route of ['/login', '/api/v1/rota-inexistente-qa']) await request(`ALB IP ${ip} ${route}`, route, { ip });
  }
  // Four low-volume requests per route help sample both target nodes without a load test.
  for (let i = 0; i < 4; i++) {
    await request(`sample ${i + 1} readiness`, '/health/ready');
    await request(`sample ${i + 1} unknown API`, '/api/v1/rota-inexistente-qa');
  }
  for (const persona of personas(process.argv[2])) {
    const { entry, data } = await request(`login ${persona.profile}`, '/api/v1/auth/login', { json: { email: persona.email, password: persona.password } });
    const item = { profile: persona.profile, loginStatus: entry.status, tokenReceived: !!data?.access_token, availableContextCount: Array.isArray(data?.available_contexts) ? data.available_contexts.length : null };
    if (entry.status === 200 && data?.access_token) {
      const headers = { Authorization: 'Bearer ' + data.access_token };
      item.meStatus = (await request(`authenticated ${persona.profile} me`, '/api/v1/auth/me', { headers })).entry.status;
      item.unknownRouteStatus = (await request(`authenticated ${persona.profile} unknown API`, '/api/v1/rota-inexistente-qa', { headers })).entry.status;
    }
    report.personas.push(item);
  }
  report.finished = new Date().toISOString();
  fs.writeFileSync(path.join(OUT, 'reteste.json'), JSON.stringify(report, null, 2) + '\n');
  console.log(`Evidence saved: ${path.join(OUT, 'reteste.json')}`);
}
main().catch(error => { console.error(error.code || error.message); process.exitCode = 1; });
