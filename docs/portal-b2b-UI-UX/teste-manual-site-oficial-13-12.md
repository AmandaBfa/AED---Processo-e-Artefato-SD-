# Teste manual no site oficial — UX/UI — 13/12/2026

- **Quem testou:** Lavínia Maria Moreira Silva (com apoio de automação de navegador)
- **Ambiente:** https://portal-b2b.printf-pedro.com.br (certificado HTTPS válido). O endereço do ALB (`portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com`) foi recusado pelo navegador por certificado de outro nome (`ERR_CERT_COMMON_NAME_INVALID`); o site oficial aponta para o mesmo ambiente AWS de integração
- **Versão publicada:** commit `d15b935` (Eduardo, 12/12, 14:34). Os arquivos públicos `/css/app.css`, `/js/auth.js` e `/js/login.js` têm o mesmo SHA-256 do commit; sem sessão, `/js/app.js` e `/index.html` respondem 401, como o `9190090` prevê
- **Repasses ligados** (`/api/auth/mode` logado): demandas, fornecimentos, logistica, mercado, negociacoes, pedidos e produtos
- **Navegador:** navegador do app Claude (Chromium), 1280 × 800, 710 de largura e 320 × 640
- **Horário:** das 20h25 às 20h45, aproximadamente
- **Contas:** comprador, vendedor, transportador e administrador da empresa (`@b2b.com`). A testadora digitou as senhas no navegador; elas não aparecem em nenhum arquivo
- **Sem gravação de dados:** nenhum cadastro, cotação, lance, alteração ou exclusão foi enviado aos serviços. Os formulários foram testados só com envio vazio, barrado no navegador. Os únicos envios foram login, troca de escopo e saída

## Passos

| Passo | O que foi feito | Esperado | Obtido | Resultado | Evidência |
|---|---|---|---|---|---|
| 1 | Abrir `/dashboard` sem sessão | Ir para `/login?next=/dashboard` | Foi para a tela “Entrar” com `next` | OK | — |
| 2 | Entrar com os campos vazios | Indicar o campo que falta | “Formato de e-mail ou política de palavra-passe violada”, sem destacar campo | FALHOU (F-09) | [print](evidencias/site-13-12-login-campos-vazios.jpg) |
| 3 | Comprador: escolha de contexto | Opções sem repetição | Filial e Matriz B2B Integracao, cada uma uma vez | OK (F-11 não apareceu) | [print](evidencias/site-13-12-comprador-escolha-contexto.jpg) |
| 4 | Comprador: Visão geral | Dados reais, sem faixa de dados fictícios | Demandas, negociações, pedidos e fretes dos serviços; sem faixa | OK (F-12 e F-19 corrigidas). Status como `ATIVA` e `CANCELADA` (F-23) | [print](evidencias/site-13-12-comprador-visao-geral.jpg) |
| 5 | Menu lateral do comprador | Só as telas do perfil | Visão geral, Produtos, Demandas, Mercado, Negociações, Pedidos e Fretes; sem itens “fora do recorte” | OK | — |
| 6 | Menu da conta (canto superior direito) | Nome, papel, empresa, “Trocar escopo” e “Sair” | Como esperado | OK | [print](evidencias/site-13-12-comprador-menu-conta-trocar-escopo.jpg) |
| 7 | Sino do comprador | Notificações reais ou estado vazio | “Nenhuma notificação” | OK | [print](evidencias/site-13-12-comprador-sino.jpg) |
| 8 | Mercado (menu) | Vitrine com ofertas | Abre na vitrine de “arroz branco” (primeiro do catálogo), sem ofertas | OK, com observação (F-27) | [print](evidencias/site-13-12-comprador-mercado-vitrine-vazia.jpg) |
| 9 | Vitrine de Batata-inglesa | Ofertas ou aviso de que não há | “Erro: Produto não encontrado.” com “Tentar novamente”. 6 dos 27 produtos do seletor dão o mesmo erro | FALHOU (F-27) | [print](evidencias/site-13-12-comprador-mercado-produto-nao-encontrado.jpg) |
| 10 | Vitrine de Café arábica | Preço da oferta | “R$ NaN,NaN / kg”; a API manda `preco: 45` | FALHOU (F-26) | [print](evidencias/site-13-12-comprador-mercado-preco-nan.jpg) |
| 11 | Negociações (lista) | Negociações reais | 1 leilão real encerrado com venda | OK | [print](evidencias/site-13-12-comprador-negociacoes-lista.jpg) |
| 12 | Detalhe do leilão | Lances, ofertas do lote e resumo | Lance, vencedor, reserva confirmada e resumo do lote coerentes | OK | [print](evidencias/site-13-12-comprador-leilao-real.jpg) |
| 13 | Pedidos, Entregas, Cotações e Ranking | Dados dos serviços ou estado vazio | Pedidos, entregas e cotações vazios com texto explicativo; ranking com 1 transportadora (“1 transportadoras ativas”) | OK, com observação (F-29) | — |
| 14 | Demandas e Produtos | Dados reais | 6 demandas; catálogo com 27 produtos. Filtro de categoria sem “Mercearia” e “Congelados” | OK, com observação (F-22) | [print](evidencias/site-13-12-comprador-produtos-editar-excluir.jpg) |
| 15 | Produtos (comprador) | Confirmar o que o comprador pode fazer | Vê “Novo produto”, “Editar” e “Excluir”. Não foi clicado | A confirmar com o grupo de Produtos | [print](evidencias/site-13-12-comprador-produtos-editar-excluir.jpg) |
| 16 | `/fornecimentos` como comprador | Acesso restrito com orientação | “Fornecimentos: acesso restrito… altere-o no menu do perfil” | OK | [print](evidencias/site-13-12-comprador-acesso-restrito.jpg) |
| 17 | Rotas antigas NG-2048, FR-1084, PD-4578 e rota inexistente | Página não encontrada | “Página não encontrada” nas quatro | OK (rotas removidas em `d15b935`) | — |
| 18 | Nova demanda vazia | Mensagens por campo, nada enviado | “Corrija 5 campos”, com mensagem junto de cada campo | OK | [print](evidencias/site-13-12-comprador-nova-demanda-validacao.jpg) |
| 19 | 320 px: acesso restrito e outras 12 telas do comprador | Sem rolagem lateral | Largura da página igual à da tela em todas; botão “Ir para a tela inicial (Comprador)” cabe | OK (F-15 corrigida) | [print](evidencias/site-13-12-F-15-320-corrigida.jpg) |
| 20 | Sair pelo menu da conta | Voltar à tela “Entrar” | Voltou | OK | — |
| 21 | Vendedor: tela inicial | Fornecimentos reais | 21 fornecimentos, KPIs 7 na vitrine, 27 t, 14 zeradas, 0 sem preço | OK | [print](evidencias/site-13-12-vendedor-fornecimentos.jpg) |
| 22 | Sino do vendedor | Notificações reais | 4 não lidas da Logística; citam o pedido pelo identificador completo | OK, com observação (F-23) | [print](evidencias/site-13-12-vendedor-sino-uuid.jpg) |
| 23 | Pedidos (vendedor) | Pedidos das ofertas | 7 pedidos com coluna Produto (PR #34) | OK, com observação (F-23) | — |
| 24 | Mercado do fornecedor | Sugestões de leilão reais | 1 sugestão aberta de Soja; “Aceitar” não clicado | OK | — |
| 25 | Negociações do Mercado (lista) | Data de criação | “NaN/NaN/NaN NaN:NaN” em todas as linhas; a API manda `definidaEm` | FALHOU (F-26) | [print](evidencias/site-13-12-vendedor-mercado-negociacoes-data-nan.jpg) |
| 26 | Formação do leilão de Café arábica | Início, fim e preço inicial | Início e Fim “NaN/NaN/NaN NaN:NaN”; “Preço inicial R$ 4.500,00 / kg” num lote de 100 kg a R$ 45,00/kg | FALHOU (F-26 e F-28) | [print](evidencias/site-13-12-vendedor-mercado-leilao-nan-preco-por-kg.jpg) |
| 27 | Novo fornecimento vazio | Mensagens por campo, nada enviado | “Corrija 3 campos”, com mensagem junto de cada campo | OK | [print](evidencias/site-13-12-vendedor-novo-fornecimento-validacao.jpg) |
| 28 | `/dashboard` e `/fretes/solicitacoes` como vendedor | Acesso restrito | Como esperado | OK | — |
| 29 | Transportador: Solicitações de frete | Cargas reais | 2 cargas reais. Situação cortada e Ação escondida atrás da rolagem; “Sua cotação venceu” | OK, com observação (F-24 e F-25) | [print](evidencias/site-13-12-transportador-solicitacoes-F24-F25.jpg) |
| 30 | Minha frota | Motoristas e veículos reais | 2 motoristas e 2 veículos “Em viagem”; tipo `CARRETA_GRANELEIRA` | OK, com observação (F-23) | [print](evidencias/site-13-12-transportador-frota.jpg) |
| 31 | `/pedidos` e `/produtos` como transportador | Acesso restrito | Como esperado; texto “Comprador ou Fornecedor ou Administrador da empresa ou Suporte” | OK, com observação (F-29) | — |
| 32 | Administrador: escolha de contexto | 3 papéis sem repetição | Comprador, Fornecedor e Administrador da empresa da Matriz | OK | [print](evidencias/site-13-12-admin-escolha-contexto.jpg) |
| 33 | Administrador da empresa: Fornecimentos e Pedidos | Fornecimentos da empresa; pedidos só para visualização | Como esperado; menu com Produtos, Fornecimentos e Pedidos | OK | [print](evidencias/site-13-12-admin-fornecimentos.jpg), [print](evidencias/site-13-12-admin-pedidos.jpg) |
| 34 | Trocar escopo para Comprador pelo menu da conta | Muda papel e menu sem novo login | Lista “Escopos disponíveis” com Comprador e Fornecedor; depois da troca, aviso “Escopo alterado para Comprador”, menu de comprador | OK | [print](evidencias/site-13-12-admin-trocar-escopo-lista.jpg), [print](evidencias/site-13-12-admin-escopo-trocado-comprador.jpg) |
| 35 | Recarregar depois da troca | Continuar no papel novo | Continua como Comprador | OK | — |

## Resumo

| Resultado | Passos |
|---|---|
| OK | 20 |
| OK, com observação | 9 |
| Falhou | 5 (passos 2, 9, 10, 25 e 26: F-09, F-26, F-27 e F-28) |
| A confirmar | 1 (passo 15) |

## Itens que não puderam ser vistos no site

- **Mapa do rastreamento (F-07, F-08 e F-16):** nenhuma conta tem entrega real em andamento, e as rotas históricas com mapa (FR-1084) foram removidas. No código, o mapa não mudou; o roteiro automático com Logística simulada (RTR-14) continua apontando a F-08.
- **Falhas simuladas (leitura, envio, listas vazias):** o modo demo foi removido. As listas vazias apareceram de verdade (pedidos, entregas, cotações e sino do comprador), todas com texto explicativo.
