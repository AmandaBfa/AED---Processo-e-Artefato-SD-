'use strict';
// Read-only review of the QA repository and the already collected retest.
// Does not execute upstream test runners or send network requests.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execFileSync } = require('node:child_process');
const assert = require('node:assert/strict');
const root = __dirname;
const qa = path.resolve(root, '../../..');
const read = file => JSON.parse(fs.readFileSync(file, 'utf8'));
const count = (rows, key) => rows.reduce((out, row) => { out[row[key]] = (out[row[key]] || 0) + 1; return out; }, {});
const retest = read(path.join(root, 'evidencias/reteste.json'));
const latest = read(path.join(qa, 'relatorios-diarios/2026-12-13/resultado.json'));
const checks = latest.verificacoes.filter(v => v.grupo === 'infraestrutura');
const request = label => retest.requests.find(r => r.label === label);
const official = retest.requests.filter(r => r.url.startsWith(retest.base));
const readiness = official.filter(r => new URL(r.url).pathname === '/health/ready');
const nodes = [...new Set(official.map(r => r.headers?.['x-served-by']).filter(Boolean))].sort();
const publicReady = request('anonymous /health/ready');
const pass = (status, detail) => ({ status, detail });
const verdict = condition => condition ? 'passou' : 'falhou';
const tlsOk = retest.certificate.authorized && official.every(r => r.tlsAuthorized === true);
const decisions = {
  aws: pass(verdict(publicReady.status === 200 && publicReady.body.status === 'READY'), 'Dominio oficial: HTTP 200 e status READY; o historico recebeu HTTP 403, nao ausencia de resposta.'),
  certificado: pass(verdict(tlsOk), 'Cadeia e hostname oficiais validados; a evidencia historica registra hostname mismatch, nao certificado autoassinado.'),
  'semlogin:/.well-known/jwks.json': pass(verdict(request('anonymous /.well-known/jwks.json').status === 200), 'HTTP 200 com chave publica RSA/RS256.'),
  'seg:headers-seguranca': pass(verdict(['x-content-type-options', 'x-frame-options'].every(h => !!publicReady.headers[h])), 'Nosniff e SAMEORIGIN presentes em /health/ready.'),
  'infrabd:http-para-https': pass(verdict(request('HTTP redirect').status === 301 && new URL(request('HTTP redirect').headers.location).origin === retest.base), 'HTTP /login redirecionou com 301 para o dominio oficial em HTTPS.'),
  'infrabd:componentes': pass('inconclusivo', 'Prontidao publica declara database/redpanda/services UP; resposta nao enumera nove servicos ou detalhes individuais. Nao comprova todos os componentes por consulta independente.'),
  'infrabd:redpanda-quorum': pass('inconclusivo', 'Redpanda publico UP; contagens total/reachable/min_required e quorum real nao estao disponiveis na borda.'),
  'infrabd:latencia-health': pass(verdict(readiness.length > 0 && readiness.every(r => r.status === 200 && r.elapsedMs < 2000)), `Seis respostas de prontidao com HTTP 200 em ${Math.min(...readiness.map(r => r.elapsedMs))} a ${Math.max(...readiness.map(r => r.elapsedMs))} ms; amostra sem teste de carga.`),
  'infrabd:balanceamento': pass(verdict(nodes.length >= 2), `Instancias identificadas pelo cabecalho X-Served-By: ${nodes.join(', ')}. Nao e um teste de failover.`),
  'infrabd:rota-inexistente': pass(verdict(official.filter(r => new URL(r.url).pathname === '/api/v1/rota-inexistente-qa').every(r => r.status === 404 && !r.headers.location)), 'Onze consultas retornaram 404 JSON, incluindo as quatro personas.'),
  'infrabd:hsts': pass(verdict(official.every(r => r.headers?.['strict-transport-security'] === 'max-age=31536000; includeSubDomains')), 'Valor exato de HSTS nas 37 respostas HTTPS oficiais.'),
  'infrabd:certificado': pass(verdict(tlsOk), 'Mesma evidencia TLS da verificacao certificado; e uma duplicata no painel de origem.')
};
assert.equal(checks.length, 12);
const comparison = checks.map(check => {
  assert(decisions[check.id], 'Unmapped upstream check: ' + check.id);
  return { id: check.id, title: check.titulo, upstream: { status: check.status, detail: check.detalhe }, localRetest: decisions[check.id] };
});
const history = [];
for (const day of fs.readdirSync(path.join(qa, 'relatorios-diarios')).filter(x => /^2026-12-\d\d$/.test(x)).sort()) {
  const source = path.join(qa, 'relatorios-diarios', day, 'resultado.json');
  if (!fs.existsSync(source)) continue;
  const result = read(source);
  const rows = result.verificacoes.filter(v => v.grupo === 'infraestrutura');
  const awsPath = path.join(qa, 'relatorios-diarios', day, 'evidencias/aws.json');
  const aws = fs.existsSync(awsPath) ? read(awsPath) : {};
  history.push({ day, generated: result.gerado_em, panelStatus: result.status?.infraestrutura, total: rows.length, counts: count(rows, 'status'), base: aws.base, readinessStatus: aws.saude?.geral?.status, jwksStatus: aws.sem_login?.find(r => r.rota === '/.well-known/jwks.json')?.status, certificateValid: aws.certificado_valido, loginStatuses: aws.personas?.map(p => ({ profile: p.perfil, status: p.login?.status })) });
}
const staticRows = read(path.join(qa, 'docs/portal-b2b-kit-infra/static-results.json'));
const integrated = read(path.join(qa, 'docs/qa-bdsd-infra/2026-12-10/resultado.json'));
const sourceFiles = ['qa-diario/coletar_aws.py', 'qa-diario/testes_infra_bd.py', 'qa-diario/testes_seguranca.py', 'qa-diario/gerar_relatorios.py', 'qa-diario/rodada_23h.sh', 'docs/portal-b2b-kit-infra/relatorio-final.md', 'docs/portal-b2b-kit-infra/matriz-rastreabilidade.csv', 'docs/portal-b2b-kit-infra/static-results.json', 'docs/qa-bdsd-infra/2026-12-10/resultado.json', 'relatorios-diarios/2026-12-13/resultado.json', 'relatorios-diarios/2026-12-13/evidencias/aws.json', 'relatorios-diarios/2026-12-13/evidencias/infra-bd.json'];
const sourceHashes = Object.fromEntries(sourceFiles.map(file => [file, crypto.createHash('sha256').update(fs.readFileSync(path.join(qa, file))).digest('hex')]));
const result = {
  reviewedAt: new Date().toISOString(),
  timezone: 'America/Sao_Paulo',
  qaRepository: 'https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-',
  qaCommit: execFileSync('git', ['-C', qa, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim(),
  reviewMethod: 'Read-only source/evidence comparison; no upstream tests executed and no upstream reports modified.',
  upstreamDay: latest.dia,
  upstreamGenerated: latest.gerado_em,
  retestStarted: retest.started,
  originalCounts: count(checks, 'status'),
  comparisonCounts: count(comparison.map(r => r.localRetest), 'status'),
  note: 'Mapped to the 12 upstream check IDs; certificate is counted twice upstream. These counts differ from the 10 independent criteria in avaliacao.json.',
  comparison,
  historicalDailyResults: history,
  staticEvaluation: { date: '2026-11-30', infrastructureCommit: 'f791e23', total: staticRows.length, counts: count(staticRows, 'status'), requirementCount: 55, plannedDynamicTests: 22, fullDynamicCycleExecuted: false },
  integratedEvaluation: { date: '2026-12-10', commits: integrated.metadados.commits, total: integrated.verificacoes.length, counts: count(integrated.verificacoes, 'status'), upstreamSummary: integrated.resumo, note: 'Mixed BDSD, configuration, local boilerplates and AWS checks. No global acceptance percentage inferred.' },
  sourceHashes
};
assert.equal(result.comparisonCounts.passou, 10);
assert.equal(result.comparisonCounts.inconclusivo, 2);
for (const [status, total] of Object.entries(integrated.resumo)) assert.equal(result.integratedEvaluation.counts[status], total);
const output = path.join(root, 'evidencias/comparacao-suite-qa.json');
fs.writeFileSync(output, JSON.stringify(result, null, 2) + '\n');
console.log(JSON.stringify({ qaCommit: result.qaCommit, historicalDays: history.length, originalCounts: result.originalCounts, comparisonCounts: result.comparisonCounts, static: result.staticEvaluation.counts, integrated: result.integratedEvaluation.counts, output }, null, 2));
