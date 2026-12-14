# Teste manual no site oficial — UX/UI — 14/12/2026

- **Quem testou:** Lavínia Maria Moreira Silva (com apoio de automação de navegador)
- **Ambiente:** https://portal-b2b.printf-pedro.com.br (ambiente AWS de integração)
- **Versão publicada:** commit `3ff9f60` (Eduardo, 14/12, 18:17). Os arquivos `pages.js`, `mercado.js`, `core.js`, `auth.js` e `app.css` servidos têm o mesmo SHA-256 do commit
- **Navegador:** navegador do app Claude (Chromium), 1280 × 800 e 320 × 640
- **Horário:** das 18h30 às 18h45, aproximadamente
- **Conta:** administrador da empresa (`administrador@b2b.com`), com a sessão aberta em 13/12. Os papéis Comprador e Fornecedor foram testados pela troca de escopo do menu da conta, sem novo login. Vendedor e transportador não foram refeitos: as telas só deles não mudaram hoje
- **Sem gravação de dados:** nenhuma compra, negociação, lance, cadastro ou alteração foi enviada. “Comprar” não aparece no site sem uma demanda da empresa para um produto com oferta de outra empresa, e criar essa demanda gravaria dados; por isso “Comprar” foi testado com serviços simulados (casos N14-03 e N14-04)

## Passos

| Passo | O que foi feito | Esperado | Obtido | Resultado | Evidência |
|---|---|---|---|---|---|
| 1 | Conferir a versão publicada | Arquivos iguais ao `3ff9f60` | SHA-256 iguais em 5 arquivos | OK | — |
| 2 | Comprador: vitrine de Café em grão RB-4827 | Preço da oferta | “R$ 150,00 / kg” nas duas ofertas | OK (F-26 corrigida) | [print](evidencias/site-14-12-comprador-vitrine-preco-corrigido.jpg) |
| 3 | Comprador: consultar as ofertas dos 31 produtos do seletor | Nenhum erro de produto não encontrado | Os 31 respondem 200; 5 têm ofertas | OK (F-27 não se reproduz) | — |
| 4 | Comprador: menu Mercado | Abrir numa vitrine útil | Abre em “arroz branco”, sem ofertas | OK, com observação (F-27) | — |
| 5 | Negociações do Mercado (lista) | Data de criação | Datas de 14/12 em todas as linhas | OK (F-26 corrigida) | [print](evidencias/site-14-12-mercado-negociacoes-datas-corrigidas.jpg) |
| 6 | Formação do leilão de Café em grão | Início, fim e preço inicial | Início 17:42 e Fim 17:45 corretos; “Preço inicial R$ 12.000,00 / kg” num lote de 80 kg a R$ 150,00/kg | FALHOU (F-28) | [print](evidencias/site-14-12-formacao-leilao-F-28-continua.jpg) |
| 7 | Comprador: abrir negociação de outro comprador pela API | Não ver dados alheios | 404 “Negociação não encontrada” | OK | — |
| 8 | Comprador: chamar `/api/demandas/abertas` | Recusado (é só do fornecedor) | 403 | OK | — |
| 9 | Trocar escopo para Fornecedor | Menu de fornecedor sem novo login | Como esperado | OK | — |
| 10 | Fornecimentos: filtro de categoria | Categorias do catálogo | Grãos, Hortifrúti, Laticínios, Mercearia, Outros | OK (F-22 corrigida) | — |
| 11 | Fornecimentos: seção “Demandas abertas” | Demandas dos compradores, sem comprador e sem preço máximo | 15 demandas com produto, tipo, quantidade, destino, prazo e data | OK, com observação (demanda com prazo de 12/12 ainda listada) | [print](evidencias/site-14-12-fornecedor-demandas-abertas.jpg) |
| 12 | Demandas abertas: filtrar por Café em grão RB-4827 | Só as do produto e um resumo | 2 demandas e “2 demanda(s) aberta(s), 200 kg no total” | OK, com observação (F-29) | [print](evidencias/site-14-12-fornecedor-demandas-abertas-filtro.jpg) |
| 13 | Venda direta fechada (Soja) | Preço anunciado fora da lista de propostas | Quadro “Preço anunciado na vitrine”; “Compra pelo preço anunciado, sem troca de propostas”; resumo com preço anunciado e total | OK | [print](evidencias/site-14-12-venda-direta-preco-anunciado.jpg) |
| 14 | Produtos: coluna Unidade | Só a unidade | “kg”, “pacote”, “cx” (antes “KG (kg)”) | OK | — |
| 15 | Produtos: filtro de categoria | Cada categoria uma vez | “Hortifrúti” e “Laticínios” aparecem duas vezes; o primeiro “Hortifrúti” mostra 2 dos 4 produtos | FALHOU (F-31) | [print](evidencias/site-14-12-produtos-categoria-repetida.jpg) |
| 16 | 320 px: Fornecimentos, Produtos, venda direta, Negociações do Mercado, formação do leilão, Mercado do fornecedor e Pedidos | Sem rolagem lateral | Largura da página igual à da tela nas 7 | OK | — |
| 17 | Voltar o escopo para Comprador | Sessão como estava | Comprador | OK | — |

## Resumo

| Resultado | Passos |
|---|---|
| OK | 13 |
| OK, com observação | 2 |
| Falhou | 2 (passos 6 e 15: F-28 e F-31) |

## Coberto só com serviços simulados

| Caso | O que verifica | Resultado em `3ff9f60` |
|---|---|---|
| N14-03 | Oferta apta tem “Comprar” e “Negociar” | Passou ([print](evidencias/N14-03-vitrine-comprar-3ff9f60.png)) |
| N14-04 | “Comprar” mostra o total (80 kg × R$ 45,00 = R$ 3.600,00) e envia `compraImediata: true` | Passou ([print](evidencias/N14-04-confirmar-compra-3ff9f60.png)) |
| N14-05 | Venda direta com contraproposta: preço anunciado fora da lista e contraproposta como “Proposta 1” | Passou |
| N14-06 | Sessão revogada no Identity: cookie apagado e volta ao login com `next` | Passou |
