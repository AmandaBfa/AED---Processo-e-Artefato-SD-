"""Avalia a matriz efetiva de privilégios (CA-050 v1.1) contra o dono de cada tabela."""
import collections
import csv
import sys

# Dono de cada tabela compartilhada de public, pelo domínio do dado.
DONO_PUBLIC = {
    'empresa': 'usuarios', 'empresa_perfil': 'usuarios', 'perfil': 'usuarios', 'endereco': 'usuarios',
    'categoria_produto': 'produtos', 'produto': 'produtos', 'fornecimento': 'fornecimentos', 'demanda': 'demanda',
    'processo_negociacao': 'mercado', 'negociacao_detalhe': 'negociacao', 'negociacao_lance': 'negociacao',
    'negociacao_proposta': 'negociacao', 'pedido': 'pedidos', 'solicitacao_frete': 'logistica',
    'cotacao_frete': 'transportadoras', 'transportadora': 'transportadoras',
}

linhas = [l for l in csv.DictReader(x for x in open(sys.argv[1]) if x.count(',') >= 7)]
b = lambda v: v == 't'
viol = collections.defaultdict(list)
por_servico = collections.Counter()
leitura_cruzada = []
for l in linhas:
    svc = l['papel'][4:]
    dono = DONO_PUBLIC.get(l['tabela']) if l['schema'] == 'public' else l['schema']
    escreve = [p for p in ('ins', 'upd', 'del') if b(l[p])]
    if dono != svc and escreve:
        viol[l['schema']].append((svc, l['tabela'], dono, '+'.join(escreve)))
        por_servico[svc] += 1
    if l['schema'] not in ('public', svc) and b(l['sel']):
        leitura_cruzada.append((svc, f"{l['schema']}.{l['tabela']}"))

print("combinações:", len(linhas))
for s, v in viol.items():
    print(f"\nESCRITA EM TABELA DE OUTRO DOMÍNIO — schema {s}: {len(v)} combinações")
    if s != 'public':
        for x in v:
            print("  ", x)
print("\npor serviço:", dict(por_servico))
print("\nleitura de schema de outro serviço:", leitura_cruzada)
pub = [l for l in linhas if l['schema'] == 'public']
todos = all(b(l['sel']) and b(l['ins']) and b(l['upd']) and b(l['del']) for l in pub)
print(f"\npublic: {len(pub)} combinações; os 9 serviços com SELECT/INSERT/UPDATE/DELETE em todas: {todos}")
proprio = [l for l in linhas if l['schema'] == l['papel'][4:]]
print(f"schema próprio: {len(proprio)} combinações; todas com leitura e escrita: "
      f"{all(b(l['sel']) and b(l['ins']) for l in proprio)}")
sem_schema = sorted({l['papel'] for l in linhas} - {'svc_' + l['schema'] for l in linhas})
print("serviços sem schema próprio:", sem_schema)
