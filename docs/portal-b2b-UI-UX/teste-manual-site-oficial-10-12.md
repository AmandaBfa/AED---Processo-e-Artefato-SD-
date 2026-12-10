# Teste manual no site oficial — UX/UI — 10/12/2026

- **Quem testou:** Lavínia Maria Moreira Silva (com apoio de automação de navegador)
- **Ambiente:** https://portal-b2b.printf-pedro.com.br (certificado HTTPS válido)
- **Versão publicada:** commit `86477f0` (Eduardo, 10/12, 19:02) nos passos 1 a 30; commit `89ee896` (20:01) no reteste dos passos 31 a 35. Os arquivos `app.js`, `core.js`, `pages.js` e `auth.js` servidos pelo site são idênticos aos do commit (SHA-256 conferido).
- **Repasses ligados** (`/api/auth/mode`): identity, logistica, demandas, pedidos, produtos e fornecimentos
- **Navegador:** navegador do app Claude (Chromium), 1280 × 800 e 320 × 700
- **Horário:** das 19h10 às 19h30 e reteste às 20h10, aproximadamente
- **Contas:** administrador, comprador, vendedor e transportador (senhas não registradas). A primeira rodada de telas do papel Comprador foi feita com a conta de administrador, no contexto Comprador; depois a conta de comprador foi conferida
- **Sem gravação de dados:** nenhum cadastro, cotação, alteração ou marcação foi enviado aos serviços. Os formulários foram testados só com envio vazio, barrado no navegador antes de qualquer chamada

## Passos

| Passo | O que foi feito | Esperado | Obtido | Resultado | Evidência |
|---|---|---|---|---|---|
| 1 | Abrir o portal sem sessão | Tela “Entrar” | Apareceu | OK | — |
| 2 | Entrar com os campos vazios | Indicar o campo que falta | “Formato de e-mail ou política de palavra-passe violada” | FALHOU (F-09) | [print](evidencias/site-login-campos-vazios.jpg) |
| 3 | Senha digitada errada (transportador, 1ª tentativa) | Erro claro, sem entrar | “Credenciais inválidas” | OK | [print](evidencias/site-login-transportador-credenciais-invalidas.jpg) |
| 4 | Entrar como administrador | Escolha de empresa e papel sem repetição | Comprador, Fornecedor e Administrador da empresa, sem repetição | OK | [print](evidencias/site-contexto-administrador.jpg) |
| 5 | Entrar como comprador | Escolha sem repetição | Filial e Matriz, cada uma uma vez | OK (F-11 não apareceu) | — |
| 6 | Entrar a partir de `/login?next=/pedidos` | Voltar para Pedidos depois do login | Abriu Pedidos | OK | — |
| 7 | Cabeçalho com login real | Sem seletor de perfil e sem “Controles do demo”; sino presente | Como esperado | OK (F-17 corrigida) | [print](evidencias/site-sino-contexto-comprador.jpg) |
| 8 | Sino do vendedor | Notificações reais da Logística | 3 não lidas: motorista escalado, frete escolhido e falta de cotação | OK, com observação (F-23) | [print](evidencias/site-sino-vendedor-notificacoes-reais.jpg) |
| 9 | Faixa amarela nas telas reais | Aviso coerente com a origem dos dados | Diz “Dados de negócio fictícios… Nenhuma transação, envio” sobre pedidos, fornecimentos e cotações reais | FALHOU (F-19) | [print](evidencias/site-F-19-pedido-real-com-faixa.jpg), [print](evidencias/site-comprador-pedidos-faixa.jpg) |
| 10 | Visão geral | Dados da empresa | Indicadores fixos de abril/2025 (fixture) | Fictício | — |
| 11 | Produtos | Catálogo real | 18 produtos do serviço de Produtos | OK | [print](evidencias/site-produtos.jpg) |
| 12 | Filtro de categoria em Produtos e Fornecimentos | Categorias do catálogo | Lista fixa sem “Mercearia” e “Congelados”, que existem no catálogo | FALHOU (F-22) | — |
| 13 | Nova demanda | Publicar no serviço de Demandas | Tela ainda diz “Os dados ficam apenas nesta aba (demonstração)”; relógio fictício de 14/04/2025 | Fictício (F-20) | — |
| 14 | Mercado e Negociações | Dados dos serviços | Nenhuma chamada de API; negociações de 20/11/2026 vindas do mock | Fictício | — |
| 15 | Pedidos (comprador Matriz) | Lista do serviço | Lista vazia, respondida pelo serviço (200) | OK | [print](evidencias/site-comprador-pedidos-faixa.jpg) |
| 16 | Pedidos (vendedor) e detalhe | Lista e detalhe reais | 5 pedidos; detalhe com etapas, histórico, frete e transportadora. Empresas aparecem só como identificador | OK, com observação (F-23) | [print](evidencias/site-F-19-pedido-real-com-faixa.jpg) |
| 17 | Link da negociação no detalhe do pedido | Não levar a uma negociação fictícia | Leva para `/pedidos?negociacaoId=…` (filtro de pedidos) | OK | — |
| 18 | Entregas, Cotações de frete e Ranking (comprador) | Dados do grupo 5 | Entregas e cotações vazias (200); ranking com 1 transportadora. O erro 500 de 08/12 não se repetiu | OK | — |
| 19 | Fornecimentos (vendedor) | Lista real e indicadores | 7 ofertas “Dados reais do serviço de Fornecimentos”; KPIs 2 na vitrine, 28 t, 5 zeradas, 0 sem preço. “Atualizado em” vazio em todas | OK, com observação | [print](evidencias/site-vendedor-fornecimentos-reais.jpg) |
| 20 | Novo fornecimento vazio (vendedor) | Mensagens por campo, nada enviado | “Corrija 3 campos”, com mensagem junto de cada campo; nenhum POST | OK | [print](evidencias/site-vendedor-novo-fornecimento-vazio.jpg) |
| 21 | Fornecimentos (administrador da empresa) | “Fornecimentos da empresa” com Novo fornecimento | Como esperado | OK | [print](evidencias/site-admin-fornecimentos-empresa.jpg) |
| 22 | Pedidos (administrador da empresa) | Pedidos como compradora e fornecedora, só visualização | Como esperado | OK | — |
| 23 | Solicitações de frete (transportador) | Cargas reais | 1 carga real; a tela avisa que a cotação enviada é real | OK, com observação (F-24, F-25) | [print](evidencias/site-transportador-solicitacoes.jpg), [print](evidencias/site-transportador-carga-selecionada.jpg) |
| 24 | Minha frota (transportador) | Motoristas e veículos reais | 1 motorista e 1 veículo “Em viagem”. Tipo do veículo aparece como `CARRETA_GRANELEIRA` | OK, com observação (F-23) | [print](evidencias/site-transportador-frota.jpg) |
| 25 | Cadastrar motorista vazio | Mensagens por campo, nada enviado | “Corrija 4 campos”, com mensagens claras; nenhum POST | OK | [print](evidencias/site-transportador-motorista-vazio.jpg) |
| 26 | NG-2048 | Selo inteiro | Selo “Destaque ilustrativo” continua oval e cortado | FALHOU (F-13) | [print](evidencias/site-F-13-selo.jpg) |
| 27 | Mapa de FR-1084 | Botões em português | “Zoom in” e “Zoom out” | FALHOU (F-16) | — |
| 28 | Largura 320: tela de troca de perfil | Sem rolagem lateral | O botão “Ir para a tela inicial do perfil Comprador” passa da borda | FALHOU (F-15) | [print](evidencias/site-F-15-320.jpg) |
| 29 | Largura 320: Produtos | Sem rolagem lateral | Cabeçalho, filtros e botão cabem | OK | — |
| 30 | Sair e usar o “voltar” | Não mostrar o portal | Volta para o login com `next` da tela | OK | — |
| — | Falhas simuladas (leitura, listas vazias, envio, mapa) | — | Painel “Controles do demo” removido | NÃO EXECUTÁVEL (F-18) | — |

## Reteste às 20h (commit `89ee896`)

O Eduardo publicou o `89ee896` (“integradas telas de Demandas e Dashboard à API real”, issue #31). O `app.js` servido pelo site já tinha o código novo. Reteste com a conta de comprador (Matriz):

| Passo | O que foi feito | Esperado | Obtido | Resultado | Evidência |
|---|---|---|---|---|---|
| 31 | Visão geral | Indicadores da empresa | Indicadores lidos de Demandas, Pedidos e Logística (1 demanda ativa, 0 pedidos, 0 cotações, 0 entregas); “Demandas recentes” com a demanda real. Status aparece como `ATIVA`, em maiúsculas | OK, com observação (F-23). Substitui o passo 10 | [print](evidencias/site-comprador-visao-geral-real.jpg) |
| 32 | Demandas (lista nova, `/demandas`) | Lista do serviço | “Dados reais do serviço de Demandas”, 1 demanda, com Detalhes e Cancelar | OK | [print](evidencias/site-comprador-demandas-reais.jpg) |
| 33 | Nova demanda | Publicar no serviço de Demandas | Tela diz “publicação no serviço de Demandas”; produtos vêm do catálogo real; data mínima pelo relógio real | OK. Substitui o passo 13 (F-20 corrigida) | — |
| 34 | Nova demanda vazia | Mensagens por campo, nada enviado | “Corrija 5 campos”, com mensagem junto de cada campo; nenhum POST | OK | [print](evidencias/site-comprador-nova-demanda-vazia.jpg) |
| 35 | Mercado e Negociações | Dados dos serviços | Continuam sem chamada de API (mock) | Fictício | — |

O botão “Cancelar” da lista de Demandas exclui a demanda no serviço real. Não foi clicado.

## Falhas novas

Detalhes em [`registro-de-falhas.md`](registro-de-falhas.md).

| ID | Prioridade | Falha |
|---|---|---|
| F-22 | Média | Filtro de categoria com lista fixa que não tem categorias reais do catálogo (“Mercearia”, “Congelados”) |
| F-23 | Baixa | Identificadores técnicos na tela: empresas como UUID, pedido com códigos diferentes na lista e nas notificações, tipo de veículo `CARRETA_GRANELEIRA` |
| F-24 | Média | Em 1280 px, a tabela de cargas da transportadora esconde Situação e Ação atrás de rolagem lateral |
| F-25 | Baixa | “Sua cotação venceu” é ambíguo (ganhou ou expirou?) |

## Observações (gravidade baixa)

| ID | Observação |
|---|---|
| O-6 | O título da aba do navegador continua “Portal B2B (demo)” em todas as telas, mesmo com login real |
| O-7 | No menu da transportadora, quase todos os itens levam a telas de outros perfis (“perfil Comprador”), inclusive a Visão geral |
| O-8 | A conta `administrador@b2b.com` aparece como “Administrador do Grupo” mesmo no contexto Comprador |
| O-9 | Em Fornecimentos, “Atualizado em” fica “—” em todas as linhas |
| O-10 | O catálogo real tem produtos de teste de outros grupos (“Fumaca Leite UHT Editado d22753”, “Soja E2E Pedidos 1210132454”) e transporte com maiúsculas misturadas (“seco” e “Refrigerado”). Não é falha do frontend, mas aparece na apresentação |
