# Análise dos commits de 14/12/2026 — UX/UI (repo do Hugo)

- **Quem analisou:** Lavínia Maria Moreira Silva (com apoio de análise de código)
- **Repositório:** `HugoParzival007/portal-b2b-UI-UX`, branch `main`
- **Commits analisados:** depois do `d15b935` (último da [análise anterior](analise-commits-10-a-12-12.md)): 4 PRs do Hugo (#39 a #42, de `e161846` a `41c612f`), 1 commit do Eduardo (`1660857`) e o merge final `3ff9f60` (14/12, 18:17)
- **Escopo:** `projeto-final/` (é o que o `Dockerfile` publica na AWS)
- **Teste ao vivo:** feito em 14/12 no site oficial https://portal-b2b.printf-pedro.com.br ([roteiro e resultados](teste-manual-site-oficial-14-12.md)). Os arquivos `pages.js`, `mercado.js`, `core.js`, `auth.js` e `app.css` servidos têm o mesmo SHA-256 do `3ff9f60`.

## O que mudou

| Commit | Autor | Issue | Mudança | Efeito no teste |
|---|---|---|---|---|
| `e161846` (PR #39) | Hugo | #35 | Mercado lê os campos da API real (`preco`, `definidaEm`, `iniciaEm`, `encerraEm`); demanda aberta segue `situacao` e `prazoVencido`; aptidão segue o `apta` da API; repasse de Pedidos devolve o 422 do serviço; duração do leilão em minutos | **F-26 corrigida** (N13-04 e N13-05 passam; no site, preço e datas aparecem) |
| `9dfdf2f` (PR #40) | Hugo | #37 | Sessão revogada no Identity: refresh recusado com 401 apaga o cookie, e qualquer 401 de dados leva a `/login?next=<tela atual>` | Caso N14-06 aprovado |
| `169d07f` (PR #41) | Hugo | #36 | Seção “Demandas abertas” em Fornecimentos (repasse só de leitura para `/api/demandas/abertas` e `/resumo`); filtro de categoria de Produtos e Fornecimentos montado com as categorias dos itens | Casos N14-01 e N14-07; **F-22 corrigida**, mas com **falha nova F-31** |
| `d1ed474` (PR #42) | Hugo | #38 | Vitrine: “Comprar” (compra imediata pelo preço anunciado) ao lado de “Negociar”; venda direta mostra o preço anunciado num quadro separado, e as propostas são numeradas a partir de 1 | Casos N14-03 a N14-05 aprovados |
| `1660857` | Eduardo | — | Coluna Unidade de Produtos mostra só o nome da unidade (antes “KG (kg)”); entra a apresentação final em `docs/apresentacao/` | Conferido no site |
| `3ff9f60` | Eduardo | — | Merge para resolver conflitos | — |

Desta vez as 4 mudanças grandes passaram por PR do Hugo, ligadas a issues abertas pelos outros grupos (Davi, Caio e outros). A issue #36 cita a nossa F-22 pelo número.

## Verificação automática

| Verificação | `d15b935` (13/12) | `3ff9f60` (14/12) |
|---|:---:|:---:|
| `npm test` em `projeto-final` | 63 de 63 | **67 de 67** (4 testes novos de sessão e repasses) |
| Novidades de 14/12 (`npm run novidades-14-12`, roteiro novo) | 0 de 7 | **6 de 7** (falha N14-02, F-31) |
| Novidades de 11 e 12/12 (`npm run novidades-13-12`) | 6 de 10 | **8 de 10** (continuam N13-06, F-28, e N13-07, F-27) |
| Novidades de 10/12 (`npm run novidades-10-12`) | 3 de 5 | 3 de 5 (N10-03 e N10-05 obsoletos) |
| Rastreamento e repasses (`npm run novidades`) | 20 de 23 | 20 de 23 (RTR-14 pela F-08; RTR-01 e RTR-08 obsoletos) |
| Login (`npm run login`) | 7 de 10 | 7 de 10 (LOG-04, LOG-07 e LOG-10 a adaptar ou aposentar) |

O roteiro novo [`testes/novidades-14-12.cjs`](testes/novidades-14-12.cjs) sobe o frontend com Identity, Produtos, Demandas, Mercado e Negociação simulados no formato real. Ele cobre o que não dá para fazer no site sem gravar dados: “Comprar” envia `compraImediata: true`, e a sessão é revogada no Identity.

## Falha nova

### F-31 — Categoria repetida no filtro quando o catálogo usa grafias diferentes

- **Prioridade:** Média
- **Onde:** função `opcoesCategoria` (`public/js/pages.js`, linhas 24 a 33), usada nos filtros de Produtos e Fornecimentos. Entrou no `169d07f` (PR #41), que corrigiu a F-22.
- **Como reproduzir:** no site oficial, abrir Produtos e abrir o filtro Categoria.
- **Esperado:** cada categoria uma vez; escolher “Hortifrúti” mostra todos os produtos de hortifrúti.
- **Obtido:** o catálogo real grava a mesma categoria de dois jeitos (`HORTIFRUTI` e `Hortifrúti`, `LATICINIOS` e `Laticínios`). O filtro separa pela grafia exata e mostra o mesmo nome duas vezes: “Hortifrúti, Hortifrúti, Laticínios, Laticínios”. Escolhendo o primeiro “Hortifrúti”, aparecem só Batata-inglesa e Ervilha congelada; Banana-prata e Cebola amarela ficam no outro. Com “Laticínios”, é 12 de um lado e 1 do outro.
- **Evidência:** [print](evidencias/site-14-12-produtos-categoria-repetida.jpg); caso N14-02.
- **Sugestão:** agrupar pelo rótulo (`catLabel`) e filtrar comparando o rótulo, ou normalizar a categoria (sem acento, maiúsculas) antes de comparar. Avisar o grupo de Produtos de que o catálogo tem as duas grafias.

## Falhas abertas: situação no `3ff9f60`

| ID | Situação |
|---|---|
| F-07 e F-16 (mapa no unpkg.com, zoom em inglês) | Continuam: `index.html` sem mudança |
| F-08 (mapa e leitor de tela) | Continua: RTR-14 falha |
| F-09 (login vazio) | Continua (LOG-03 com a mesma mensagem genérica) |
| F-21 (`pedidos-ajustes.patch`) | Continua na raiz |
| F-22 (categorias fixas) | **Corrigida em `169d07f`**: Mercearia, Congelados e Subprodutos aparecem. A agregação causa a F-31 |
| F-23 (identificadores técnicos) | Continua: “Comprador: Empresa …7f8dd09e” na venda direta; dica “Ex.: CARRETA_GRANELEIRA” no cadastro de veículo |
| F-24 e F-25 (tabela e texto da transportadora) | Continuam: `logistica.js` sem mudança nesses pontos. Não refeitas no site hoje |
| F-26 (Mercado com NaN) | **Corrigida em `e161846`**: no site, a vitrine mostra “R$ 150,00 / kg” e as datas aparecem |
| F-27 (produto que o Mercado não conhece) | **Não se reproduz no site**: o serviço de Mercado agora responde 200 para os 31 produtos. A tela continua tratando o 404 como erro com “Tentar novamente” (N13-07), e o menu Mercado ainda abre em “arroz branco”, sem ofertas |
| F-28 (preço inicial por unidade) | Continua: “Preço inicial R$ 12.000,00 / kg” num lote de 80 kg a R$ 150,00/kg (`pages.js`, linha 3125) |
| F-29 (textos) | Continua; novo caso: “2 demanda(s) aberta(s)” no resumo de Demandas abertas |
| F-30 (README e testes) | Parcial: o README ganhou 2 linhas sobre a issue #38, mas ainda começa com “Produto demonstrativo… dados fictícios… Não há backend”. Os testes subiram de 63 para 67 |

## Pontos a confirmar com outros grupos

- **Demandas:** “Demandas abertas” lista demanda com prazo já vencido (“arroz branco”, prazo 12/12/2026). A tela mostra o que o serviço devolve; vale confirmar se `/abertas` deveria tirar as vencidas.
- **Produtos:** o comprador continua vendo “Editar” e “Excluir” no catálogo (ponto aberto em 13/12).
