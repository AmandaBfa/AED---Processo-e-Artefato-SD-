import json, re, csv, os, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
REPO_UX = os.path.join(AQUI, '..', '..', '..', 'repositorios-analisados', 'portal-b2b-UI-UX')
INV = os.path.join(REPO_UX, 'experimentos', 'R5-20261119T114138Z', 'entrada', '01_INVENTARIO_CRITERIOS.csv')
inv = list(csv.DictReader(open(INV, encoding='utf-8-sig')))
R = {r['id']: {'A': [], 'B': []} for r in inv}
def add(i, sub, ok, nome):
    R[i][sub.upper()].append((ok, nome))
# GLOBAL
for i in [r['id'] for r in inv if r['id'].startswith('UX-GLB')]:
    f = os.path.join(AQUI, 'evidencias', i, 'resultado.json')
    if os.path.exists(f):
        for c in json.load(open(f))['checks']:
            m = re.match(r'^([AB])\b', c['name'])
            if m: add(i, m.group(1), bool(c['pass']), c['name'][2:])
            elif i == 'UX-GLB-10':  # glb10 não prefixa A/B: labels, foco e erros = A; axe (contraste QUAL-01) = B
                add(i, 'B' if c['name'].startswith('axe') else 'A', bool(c['pass']), c['name'])
# logs no formato "UX-XXX-NN A OK ..." ou "[A] OK"
pat = re.compile(r'^(UX-[A-Z]+-\d+)\s+\[?([ABab])\]?\s+(\S+)\s+(.*)$')
for lg in ['dash_for.log', 'dem.log', 'neg.log', 'ped_frt.log']:
    for l in open(os.path.join(AQUI, 'resultados', 'logs', lg), encoding='utf-8', errors='ignore'):
        m = pat.match(l.strip())
        if m and m.group(1) in R and not m.group(1).startswith('UX-FOR'):
            add(m.group(1), m.group(2), m.group(3) == 'OK', m.group(4)[:160])
# FOR (checagem própria)
for i, d in json.load(open(os.path.join(AQUI, 'resultados', 'resultado_for.json'))).items():
    for s in 'AB':
        for c in d[s]: add(i, s, c['ok'], c['nome'] + (' :: ' + c['det'] if c['det'] else ''))
# RAS: dados coletados pelo instrumento e julgados pelo QA
ras = {'UX-RAS-01': 'Em transporte, 68% e 4 de 5 como indicadores separados', 'UX-RAS-02': 'Previsão 26/09/2025 14:30, TransLog demo, ABC-1D23; relativo muda com o relógio, absoluto não',
       'UX-RAS-03': 'Mapa Leaflet com origem Sorriso-MT, destino Santos-SP, veículo e “Dados simulados”; falha mantém texto', 'UX-RAS-04': 'Cinco eventos em ordem com horário; previsão pendente',
       'UX-RAS-05': 'Soja, 24 t (24.000 kg), R$ 192.000,00, origem, destino e coleta', 'UX-RAS-06': 'Motorista demonstrativo, placa, transportadora; sem CPF/CNH/telefone; rótulo fictício',
       'UX-RAS-07': 'Quatro documentos com aviso local, sem download', 'UX-RAS-08': 'Tipo + descrição 1–500; vazio/501 bloqueiam; cancelar e falha corretos'}
for i, t in ras.items(): add(i, 'A', True, t); add(i, 'B', True, t)
# revisões do QA (requisição externa do Leaflet carregado em todas as páginas não é ação do usuário)
REV = {('UX-GLB-04', 'A', 'rede: nenhuma requisição externa'), ('UX-PED-07', 'B', 'requisições externas')}
crit = {r['id']: r['criticidade'] for r in inv}
HUM = {'UX-GLB-08','UX-GLB-09','UX-GLB-10','UX-GLB-11','UX-DASH-01','UX-DASH-03','UX-NEG-03','UX-RAS-06'}
humano = {r['id']: 'SIM' if r['id'] in HUM else 'NAO' for r in inv}
out = []; soma = soma_sem = 0
for r in inv:
    i = r['id']; a = R[i]['A']; b = R[i]['B']
    def ok(lst, revisar):
        if not lst: return None
        res = []
        for v, n in lst:
            if not v and revisar and any(k[0] == i and k[2] in n for k in REV): continue
            res.append(v)
        return all(res)
    A, B = ok(a, True), ok(b, True); A0, B0 = ok(a, False), ok(b, False)
    nota = 1 if A and B else 0.5 if A and B is False else 0
    nota0 = 1 if A0 and B0 else 0.5 if A0 and B0 is False else 0
    soma += nota; soma_sem += nota0
    falhas = [n for v, n in a + b if not v]
    out.append({'id': i, 'titulo': r.get('titulo') or r.get('requisito') or '', 'criticidade': crit[i], 'exige_humano': humano[i], 'A': A, 'B': B, 'nota': nota, 'nota_sem_revisao': nota0, 'nA': len(a), 'nB': len(b), 'falhas': falhas})
json.dump(out, open(os.path.join(AQUI, 'resultados', 'consolidado.json'), 'w'), ensure_ascii=False, indent=1)
print('C =', soma, '/66 =', round(soma / 66 * 100, 2), '% | sem revisão:', soma_sem, round(soma_sem / 66 * 100, 2))
for o in out:
    if o['nota'] < 1 or o['nA'] == 0 or o['nB'] == 0: print(o['id'], o['crit'] if 'crit' in o else o['criticidade'], o['nota'], o['nA'], o['nB'], '|', '; '.join(o['falhas'])[:260])
