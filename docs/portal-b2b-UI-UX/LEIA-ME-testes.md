# Como executar os testes do frontend (UX/UI)

Os testes rodam contra a cópia do frontend em `repositorios-analisados/portal-b2b-UI-UX/projeto-final`, que este repositório atualiza automaticamente.

## Preparação

Requisitos: Node 20 ou mais novo e Google Chrome.

```bash
cd docs/portal-b2b-UI-UX/testes
npm install
```

Se o Chrome não estiver no caminho padrão, informe o executável em `CHROME_PATH`. Para testar outra cópia do frontend, informe a pasta em `PRODUTO_DIR`. Em Linux ou macOS, rode com `LANG=pt_BR.UTF-8` para o campo de data aceitar o formato brasileiro.

## Casos complementares, Fornecimentos, login e novidades

```bash
npm run complementares   # 8 casos das regras novas do professor (porta 4310)
npm run fornecimentos    # critérios UX-FOR-01 a UX-FOR-08 (porta 4311)
npm run login            # 10 casos do login (portas 4330 a 4332 e Identity simulado na 4399)
npm run novidades        # 23 casos de rastreamento real, repasse de demandas e servidor (portas 4340 a 4342 e simulados na 4398)
npm run novidades-10-12  # 5 casos das mudanças de 10/12: sino, cabeçalho, faixa, demanda e gancho de teste (porta 4350 e simulados na 4397)
npm run novidades-13-12  # 10 casos das mudanças de 10/12 (noite) a 12/12: login no servidor, menu por perfil, Mercado real, rotas removidas, troca de escopo e 320 px (porta 4360 e simulados na 4396)
npm run novidades-14-12  # 7 casos das mudanças de 14/12: filtro de categoria, Comprar na vitrine, preço anunciado na venda direta, sessão revogada e demandas abertas (porta 4370 e simulados na 4395)
```

**Atenção (13/12):** o commit `d15b935` removeu o modo demonstração do frontend. Os roteiros `complementares`, `fornecimentos` e os 66 critérios dependem desse modo e não rodam mais; `novidades-13-12` já usa serviços simulados com o formato das APIs reais e serve de modelo para refazê-los. Nos demais, os casos LOG-04, LOG-07, LOG-10, N10-03, N10-05, RTR-01 e RTR-08 verificam recursos removidos de propósito.

O teste de login sobe o servidor do frontend com `AUTH_MODE=identity` ligado a um Identity-Service simulado, com contas de teste criadas no próprio script. Não usa nenhuma conta real.

### Validação no endereço público (casos VP)

Os casos VP-01 a VP-11 foram feitos à mão no Vercel, com as contas de demonstração do Identity-Service (o guia de consumo do Identity-Service lista as contas). O testador digita a senha; ela não fica em nenhum arquivo deste repositório. Resultados na seção 8 do [`relatorio-final.md`](relatorio-final.md).

Os resultados ficam em `testes/resultados/`.

## Os 66 critérios

Os roteiros de `testes/instrumentos-r5-ajustados/` são os instrumentos de avaliação do próprio projeto de UX/UI, ajustados para a versão atual das telas. Cada bloco grava o log em `testes/resultados/logs/`, que o consolidador lê.

```bash
cd docs/portal-b2b-UI-UX/testes
mkdir -p resultados/logs resultados/instrumentos/DASH_FOR
mkdir -p resultados/evidencias/UX-DASH-0{1..7} resultados/evidencias/UX-FOR-0{1..8}
export NODE_OPTIONS="--require $PWD/cdn-local.cjs"   # mapa sem depender da internet

# Blocos GLOBAL (precisam do frontend rodando na porta 4301)
(cd ../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final && PORT=4301 node server.js &)
for n in 01 02 03 04 05 06 07 08 09 10 11 12; do node instrumentos-r5-ajustados/GLOBAL/glb$n.cjs; done

# Demais blocos
node instrumentos-r5-ajustados/DASH_FOR/avaliar_dash_for.cjs > resultados/logs/dash_for.log
node instrumentos-r5-ajustados/DEM_NEG/dem.cjs > resultados/logs/dem.log
node instrumentos-r5-ajustados/DEM_NEG/neg.cjs > resultados/logs/neg.log
(cd ../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final && PORT=4304 node server.js &)
node instrumentos-r5-ajustados/PED_FRT/avaliar.cjs 4304 > resultados/logs/ped_frt.log
(cd ../../../repositorios-analisados/portal-b2b-UI-UX/projeto-final && PORT=4305 node server.js &)
node instrumentos-r5-ajustados/RAS/avaliar_ras.cjs 4305

# Fornecimentos (substitui a parte FOR do DASH_FOR) e nota final
npm run fornecimentos
python3 consolidar.py
```

O consolidador calcula a nota pela rubrica (1 / 0,5 / 0) e grava `testes/resultados/consolidado.json`.

## Ajustes nos instrumentos originais

| Ajuste | Motivo |
|---|---|
| Caminhos do Windows trocados por caminhos relativos a este repositório | Rodar em qualquer máquina |
| Menu Negociações abre a lista `/negociacoes` (reteste de 06/12) | Telas de Negociação adicionadas em 30/11 |
| Imagens do mapa ignoradas na checagem de conteúdo cortado do UX-GLB-11 (reteste de 06/12) | O mapa recorta as próprias imagens de propósito; não é conteúdo escondido |
| UX-FOR-01, 02 e 05 avaliados pela revisão publicada no README do `projeto-final` (reteste de 06/12) | O grupo de UX/UI adaptou esses critérios à API de fornecimentos |
| Menu Pedidos abre a lista; menu com o item Mercado; formulário de fornecimento com produto do catálogo e origem em cidade + UF | As telas mudaram depois da avaliação original |
| Mapa lido pelo rótulo do mapa novo | O mapa foi refeito com uma biblioteca de mapas |
| `cdn-local.cjs`: serve a biblioteca do mapa localmente, com o navegador em português e no fuso de São Paulo | Ambiente sem internet; campo de data no formato brasileiro |
| A parte de Fornecimentos foi refeita em `checagem-fornecimentos.cjs` | O formulário antigo não existe mais |
| O carregamento da biblioteca do mapa não conta como "contato externo acionado" em UX-GLB-04 e UX-PED-07 | Ocorre em toda página, não pela ação testada. Sem esse ajuste, o resultado seria 61/66 (92,4%) em 29/11 e 64/66 (97,0%) em 06/12 |

A tela de rastreamento é julgada a partir dos dados que o roteiro coleta.
