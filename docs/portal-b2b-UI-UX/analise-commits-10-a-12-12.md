# Análise dos commits de 10/12 (noite) a 12/12/2026 — UX/UI (repo do Hugo)

- **Quem analisou:** Lavínia Maria Moreira Silva (com apoio de análise de código)
- **Repositório:** `HugoParzival007/portal-b2b-UI-UX`, branch `main`
- **Commits analisados:** 10 commits depois do `89ee896` (último da [análise anterior](analise-commits-10-12.md)), de `4816845` (10/12, 20:08) a `d15b935` (12/12, 14:34). Até 13/12 às 20h não houve commit novo.
- **Escopo:** `projeto-final/` (é o que o `Dockerfile` publica na AWS)
- **Teste ao vivo:** feito em 13/12 no site oficial https://portal-b2b.printf-pedro.com.br, com as 4 contas ([roteiro e resultados](teste-manual-site-oficial-13-12.md)). Os arquivos públicos servidos (`/css/app.css`, `/js/auth.js`, `/js/login.js`) têm o mesmo SHA-256 do `d15b935`. O endereço `*.elb.amazonaws.com` do ALB foi recusado de novo pelo navegador por certificado de outro nome (`ERR_CERT_COMMON_NAME_INVALID`).

## O que mudou

| Commit | Data | Autor | Mudança | Efeito no teste |
|---|---|---|---|---|
| `4816845` | 10/12 20:08 | Eduardo | Título da aba passa de “Portal B2B (demo)” para “Portal B2B” | Sem caso novo |
| `4652fa7` + `0779d4c` (merge) | 10/12 21:06 | Eduardo | **Menu da conta** no canto superior direito com “Trocar escopo” (troca de papel sem sair) e “Sair”. O botão Sair saiu do cabeçalho | Caso N13-09; quebra LOG-04 e LOG-07 (procuram o botão Sair antigo) |
| `17d72d7` | 10/12 21:40 | Eduardo | Pedidos: aceita `items` ou `itens`, mostra `detail` do erro do serviço, nome do produto pelo catálogo | Sem falha nova |
| `628c1f9` | 10/12 21:51 | Eduardo | **Menu só com as telas do perfil** (sumiram os itens “fora do recorte” e “perfil X”); tela de bloqueio vira “acesso restrito” com botão curto | Caso N13-03; **F-15 corrigida** |
| `0caf4f5` | 11/12 00:06 | Eduardo | **Mercado e Negociações ligados às APIs reais** (repasses `/api/mercado` e `/api/negociacoes`, variáveis `MERCADO_BASE_URL` e `NEGOCIACAO_BASE_URL`); ajustes no login | Casos N13-04 a N13-07; **causa F-26, F-27 e F-28** |
| `e15df79` + `706a32f` (PR #34, Hugo) | 11/12 09:08 | Hugo | Coluna Produto na lista de Pedidos (issue #24) | Conferido no site: coluna presente |
| `9190090` | 12/12 13:22 | Eduardo | Perfis saem do `core.js` para o `auth.js`; **sem sessão, só `app.css`, `login.js` e `auth.js` são públicos** (os outros arquivos respondem 401); novo visual (`app.css` +2.243 linhas) | Caso N13-01 |
| `d15b935` | 12/12 14:34 | Eduardo | **Remove todo o modo demonstração**: mocks, `fixtures.json`, rotas históricas (NG-2048, FR-1084, PD-4578), faixa de aviso, busca demonstrativa, painel do demo e o E2E (`test/e2e/`). O servidor passa a exigir login sempre | Casos N13-02 e N13-08; **F-12, F-14 e F-19 corrigidas**; F-13 e F-18 encerradas |

Só o PR #34 passou por revisão. Os outros 8 commits foram feitos direto na `main`, sem PR, como em 10/12.

## Verificação automática

| Verificação | Resultado em `d15b935` |
|---|---|
| `npm test` em `projeto-final` | **63 de 63** passaram. Eram 109 em `89ee896`: 46 testes saíram junto com os mocks (`logic`, `mercado`, `negociacao`, `pedidos`, `server`). O E2E foi apagado |
| Novidades de 11 e 12/12 (`npm run novidades-13-12`, roteiro novo) | **6 de 10**. Falham N13-04 a N13-07 (F-26, F-27 e F-28) |
| Novidades de 10/12 (`npm run novidades-10-12`) | 3 de 5. N10-03 não acha mais a faixa (removida: F-19 corrigida, o roteiro ficou obsoleto); N10-05 procura o gancho do demo, que não volta |
| Rastreamento e repasses (`npm run novidades`) | 20 de 23. RTR-14 falha pela F-08 (mapa). RTR-01 e RTR-08 esperam a entrega simulada FR-1084, removida de propósito: casos obsoletos |
| Login (`npm run login`) | 7 de 10. LOG-04 e LOG-07 procuram o botão Sair antigo e LOG-10 o modo demo: roteiros a adaptar. LOG-03 passa com observação (F-09) |
| Regras do professor e Fornecimentos | Não executam: dependem do modo demo, que deixou de existir |

## Dados fictícios

Com o `d15b935` **não há mais dados fictícios** no portal. Todas as telas leem os serviços reais, e no site oficial todos os repasses estão ligados (`/api/auth/mode` logado: `logistica`, `demandas`, `pedidos`, `produtos`, `fornecimentos`, `mercado` e `negociacoes` = `true`).

| Tela | Origem em `d15b935` |
|---|---|
| Visão geral, Demandas, Nova demanda | Serviço de Demandas, Pedidos, Negociação e Logística |
| Produtos | Serviço de Produtos (27 produtos em 13/12) |
| Fornecimentos | Serviço de Fornecimentos |
| Mercado (vitrine, mercado do fornecedor, negociações do Mercado) | **Serviço de Mercado (novo)** |
| Negociações (lista e detalhe) | **Serviço de Negociação (novo)** |
| Pedidos | Serviço de Pedidos |
| Fretes, frota, ranking e sino | Módulos do grupo 5 |
| NG-2048, FR-1084 e PD-4578 | **Removidas** (respondem “Página não encontrada”) |

## Falhas novas

| ID | Prioridade | Falha |
|---|---|---|
| F-26 | **Alta** | O Mercado lê campos com nomes diferentes dos que a API real devolve: preço “R$ NaN,NaN” na vitrine e datas “NaN/NaN/NaN” nas negociações do Mercado |
| F-27 | Média | 6 dos 27 produtos que a vitrine oferece no seletor não existem no serviço de Mercado: a tela mostra “Produto não encontrado” com um “Tentar novamente” que não resolve |
| F-28 | Média | Na formação do leilão, o “Preço inicial” mostra o valor do lote inteiro como preço por unidade (“R$ 4.500,00 / kg” num lote de 100 kg a R$ 45,00/kg) |
| F-29 | Baixa | Textos: “1 transportadoras ativas” no ranking; “Comprador ou Fornecedor ou Administrador da empresa ou Suporte” na tela de acesso restrito |
| F-30 | Baixa | README do `projeto-final` desatualizado (ainda descreve a demonstração com dados fictícios, as rotas NG-2048, FR-1084 e PD-4578 e o E2E) e cobertura de testes reduzida (109 → 63, sem teste das telas reais) |

### F-26 — Campos do Mercado com nomes diferentes da API

- **Onde:** `public/js/pages.js` (linhas 2265, 2283, 2299 e 2482: `o.precoUnitario`; 2623 e 2994: `n.criadaEm`; 3007 e 3008: `n.inicioEm` e `n.fimEm`); `public/js/mercado.js`, linha 71 (`oferta.precoUnitario` na regra de preço máximo).
- **API real (13/12):** `GET /api/v1/mercado/produtos/{id}/ofertas` devolve `preco`; `GET /api/v1/mercado/negociacoes` devolve `definidaEm`; o detalhe devolve `iniciaEm` e `encerraEm`.
- **Obtido no site:** vitrine do Café arábica com “R$ NaN,NaN / kg”; lista “Negociações do Mercado” com “NaN/NaN/NaN NaN:NaN” em todas as linhas; formação do leilão com Início e Fim “NaN/NaN/NaN NaN:NaN”.
- **Efeito além da tela:** o valor estimado ao abrir negociação direta também usa `precoUnitario` (fica NaN), e a regra “Acima do seu preço máximo” compara `undefined > precoMaximo`, que é sempre falso: uma oferta acima do preço máximo aparece como apta.
- **Provável causa:** as telas foram feitas sobre o mock, que usava `precoUnitario`, `criadaEm`, `inicioEm` e `fimEm`. No `0caf4f5` o mock virou a API real, mas os nomes não foram conferidos. O `d15b935` apagou os testes que usavam o mock, por isso nenhum teste pegou.
- **Reprodução automática:** casos N13-04, N13-05 e N13-06 em [`testes/novidades-13-12.cjs`](testes/novidades-13-12.cjs), com o serviço de Mercado simulado no formato da API real.
- **Sugestão:** ler `preco`, `definidaEm`, `iniciaEm` e `encerraEm` (ou combinar com o grupo de Mercado um nome único) e criar um teste com uma resposta real copiada da API.

### F-27 — Produtos que o Mercado não conhece

- **Onde:** seletor “Produto” da vitrine (`/mercado/produtos/{id}/ofertas`), montado com o catálogo do serviço de Produtos.
- **Obtido no site:** Batata-inglesa, Ervilha congelada, Feijão carioca, Leite pasteurizado, Óleo de soja e Queijo minas frescal respondem 404 `PRODUTO_NAO_ENCONTRADO` no serviço de Mercado. A tela mostra “Erro: Produto não encontrado.” com código para o suporte e “Tentar novamente”, que repete o mesmo erro.
- **Também:** o menu Mercado do comprador abre sempre no primeiro produto do catálogo (“arroz branco”), que não tem oferta. A primeira tela do Mercado é uma vitrine vazia.
- **Sugestão:** tratar o 404 do Mercado como “Este produto ainda não tem ofertas no Mercado”, sem “Tentar novamente”; abrir o Mercado num produto que tenha ofertas ou numa lista de produtos.

### F-28 — Preço inicial do leilão por unidade

- **Onde:** `public/js/pages.js`, linha 3005 (`reais(n.precoInicial) / unidade`).
- **Obtido no site:** formação do leilão de Café arábica: “Preço inicial R$ 4.500,00 / kg”. O lote tem 100 kg a R$ 45,00/kg; R$ 4.500,00 é o valor do lote. A tela da Negociação (`/negociacoes/{id}`) mostra o mesmo valor sem “/ kg”, que está certo.
- **Sugestão:** tirar a unidade ou escrever “Preço inicial do lote”.

### F-29 — Textos

- `/fretes/ranking`: “1 transportadoras ativas”.
- Tela de acesso restrito de Pedidos para a transportadora: “Esta tela pertence ao perfil Comprador ou Fornecedor ou Administrador da empresa ou Suporte (somente leitura)”. Sugestão: “Comprador, Fornecedor, Administrador da empresa ou Suporte”.

### F-30 — README e testes do projeto desatualizados

- O README do `projeto-final` ainda começa com “Produto demonstrativo: sete telas, dados fictícios das fixtures… Não há backend, autenticação…”, lista as rotas NG-2048, FR-1084 e PD-4578 e explica o E2E, tudo removido no `d15b935`.
- `npm test` caiu de 109 para 63 testes. Os testes removidos cobriam regras de Mercado, Negociação e Pedidos sobre o mock; não foram trocados por testes com respostas reais. A F-26 passou por esse buraco.
- Sugestão: atualizar o README e criar testes das telas com respostas reais copiadas das APIs.

## Falhas abertas: situação no `d15b935`

| ID | Situação |
|---|---|
| F-07 (mapa depende do unpkg.com) | Continua: `index.html` ainda carrega o Leaflet do `unpkg.com` |
| F-08 (mapa com botões que o leitor de tela não anuncia) | Continua: RTR-14 falha com “nested-interactive” |
| F-09 (login vazio) | Continua, confirmada no site em 13/12 |
| F-11 (opções repetidas) | Não reproduzida em 13/12: a conta de administrador mostra 3 opções diferentes |
| F-12 e F-19 (faixa de dados fictícios) | **Corrigidas em `d15b935`**: a faixa saiu do portal |
| F-13 (selo cortado em NG-2048) | **Encerrada**: a tela NG-2048 foi removida. O estilo `.tag-highlight` continua na coluna “Destaques” das cotações de frete; conferir quando houver cotação com selo |
| F-14 (concordância na falha de envio) | **Encerrada**: `sendErrorHtml` foi removido em `d15b935` |
| F-15 (rolagem em 320 px na troca de perfil) | **Corrigida em `628c1f9`**: botão curto; 13 telas sem rolagem lateral em 320 px no site |
| F-16 (zoom do mapa em inglês) | Continua no código (sem `zoomInTitle`); sem entrega real no site para ver |
| F-18 (gancho do demo) | **Encerrada pelo grupo de UX/UI**: o modo demo e o E2E foram removidos de vez. Os roteiros do QA que dependiam dele precisam ser refeitos com serviços simulados (feito para as novidades em `novidades-13-12.cjs`) |
| F-21 (`pedidos-ajustes.patch` na raiz) | Continua |
| F-22 (categorias fixas) | Continua: Produtos lista “Mercearia” e “Congelados”, que não estão no filtro |
| F-23 (identificadores técnicos) | Continua: UUID do pedido nas notificações, `CARRETA_GRANELEIRA` na frota, “(comprador 01a252e8-…)” em Pedidos |
| F-24 (tabela de cargas) | Continua em 1280 px |
| F-25 (“Sua cotação venceu”) | Continua |

## Ponto a confirmar com o grupo de Produtos

O comprador vê “Novo produto”, “Editar” e “Excluir” no catálogo (`/produtos` tem os perfis comprador, fornecedor e administrador). Pela regra nova do professor, qualquer empresa altera o catálogo, mas vale confirmar se o comprador deve poder excluir produtos. Não foi clicado, para não alterar dados.
