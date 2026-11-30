// NEG-CA-58: 30 s de aquecimento, 2 min de lances com 20 usuarios, 2 min de leituras com 200 usuarios.
// Limites: p95 de POST /lances <= 1000 ms, p95 das leituras <= 500 ms, taxa de 5xx < 1%.
import http from 'k6/http';
import { check } from 'k6';
import { Rate } from 'k6/metrics';

const BASE = 'http://127.0.0.1:18126';
const IDENTITY = 'http://127.0.0.1:18107';
const erro5xx = new Rate('erro_5xx');

export const options = {
  scenarios: {
    aquecimento: { executor: 'constant-vus', vus: 5, duration: '30s', exec: 'lances', tags: { fase: 'aquecimento' } },
    lances: { executor: 'constant-vus', vus: 20, duration: '2m', startTime: '30s', exec: 'lances', tags: { fase: 'medida' } },
    leituras: { executor: 'constant-vus', vus: 200, duration: '2m', startTime: '2m30s', exec: 'leituras', tags: { fase: 'medida' } },
  },
  thresholds: {
    'http_req_duration{name:lance,fase:medida}': ['p(95)<=1000'],
    'http_req_duration{name:leitura,fase:medida}': ['p(95)<=500'],
    erro_5xx: ['rate<0.01'],
  },
  summaryTrendStats: ['avg', 'p(90)', 'p(95)', 'max'],
};

function token(empresa, escopo) {
  const r = http.post(`${IDENTITY}/token?empresa=${empresa}&escopo=${escopo}&minutos=120`);
  return r.json('access_token');
}

export function setup() {
  const compradores = [];
  for (let i = 1; i <= 20; i++) compradores.push(token(`k6-comprador-${i}`, 'BUYER'));
  return { compradores };
}

export function lances(d) {
  const i = (__VU - 1) % 20;
  const leilao = ((__VU - 1) + __ITER) % 100 + 1;
  const id = `58000000-0000-4000-8000-${String(leilao).padStart(12, '0')}`;
  const valor = (2550 + __ITER * 3 + __VU * 0.01).toFixed(2);
  const r = http.post(`${BASE}/api/v1/negociacoes/${id}/lances`, `{"valor": ${valor}}`, {
    headers: { Authorization: `Bearer ${d.compradores[i]}`, 'Content-Type': 'application/json' },
    tags: { name: 'lance' },
  });
  erro5xx.add(r.status >= 500);
  check(r, { 'lance 201 ou 422': (x) => x.status === 201 || x.status === 422 });
}

export function leituras(d) {
  const i = (__VU - 1) % 20;
  const h = { headers: { Authorization: `Bearer ${d.compradores[i]}` } };
  const id = `58000000-0000-4000-8000-${String((__ITER % 100) + 1).padStart(12, '0')}`;
  const a = http.get(`${BASE}/api/v1/negociacoes?page=1&size=20`, { ...h, tags: { name: 'leitura' } });
  const b = http.get(`${BASE}/api/v1/negociacoes/${id}`, { ...h, tags: { name: 'leitura' } });
  erro5xx.add(a.status >= 500);
  erro5xx.add(b.status >= 500);
  check(a, { 'lista 200': (x) => x.status === 200 });
  check(b, { 'detalhe 200': (x) => x.status === 200 });
}
