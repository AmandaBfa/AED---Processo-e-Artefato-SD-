# Análise dos commits de 10/12/2026 — UX/UI (repo do Hugo)

- **Quem analisou:** Lavínia Maria Moreira Silva (com apoio de análise de código)
- **Repositório:** `HugoParzival007/portal-b2b-UI-UX`, branch `main`
- **Commits analisados:** de `4176636` (12:19) a `89ee896` (20:01), 25 commits: PRs #23, #25, #26, #28 e #29 e quatro commits diretos do Eduardo (`48000cd`, `86477f0`, `abe07ab` e `89ee896`)
- **Escopo:** `projeto-final/` (é o que o `Dockerfile` publica na AWS)
- **Teste ao vivo:** feito no site oficial https://portal-b2b.printf-pedro.com.br, que publica o `86477f0` ([roteiro e resultados](teste-manual-site-oficial-10-12.md)). O endereço `*.elb.amazonaws.com` do ALB foi recusado pelo navegador por certificado inválido; o site oficial tem certificado válido.

## O que mudou em 10/12

| Commit / PR | Mudança | Issue |
|---|---|---|
| PR #23 (`4176636` a `5f8b5e1`) | Telas de Fretes ligadas ao grupo 5: solicitações e cotação da transportadora, comparação e escolha de frete pelo comprador, sino de notificações, link do pedido para a entrega, ocorrências e PDFs no rastreio, ranking e frota | #20 |
| PR #25 (`e061e11`, `64e4cb8`) | Primeiro acesso troca a senha temporária; política com letras acentuadas | #21 |
| PR #26 (`4600f1d`, `430e8d3`) | Login no servidor (302 para `/login`) e fim do fallback para o modo demo quando a detecção falha (fail-closed) | #22 |
| PR #28 (`192feaa`) | Tela de Pedidos na API real do pedidos-service, via repasse com o token da sessão | #24 |
| PR #29 (`a6a8bcf`) | Transportadoras no próprio endereço (`TRANSPORTADORAS_BASE_URL`) e frota paginada | #20 |
| `48000cd` (Eduardo, direto na main, sem PR) | Remove o seletor de perfil e o painel "Controles do demo" | — |

## Verificação automática

| Verificação | Resultado |
|---|---|
| `npm test` em `projeto-final` (HEAD `48000cd`) | 104 de 104 passaram |
| `npm test` antes do commit do Eduardo (`080ffc7`) | 104 de 104 passaram |
| E2E (`npm run test:e2e`) | **Não roda mais**: depende de `window.portalDemo` e `#perfil-select`, removidos em `48000cd` (ver F-18) |
| Nossos roteiros (`testes/`) | Em `48000cd`: complementares 0 de 6, fornecimentos não executa, login 8 de 10, novidades 22 de 23. Em `080ffc7`: 6 de 6, 16 de 16, 10 de 10 |

Os testes de unidade não cobrem a shell (`app.js` e `index.html`), por isso não pegaram as remoções do último commit.

## Dados fictícios: situação por tela (modo com login real, como na AWS)

O status report anterior apontou o uso de dados fictícios. Com os commits de hoje, **só Pedidos e Fretes passaram a usar dados reais**, e mesmo assim só quando o servidor tem as variáveis de repasse ligadas. O resto continua lendo `fixtures.json` ou mocks em memória da aba, mesmo com usuário logado no Identity-Service.

| Tela | Origem dos dados hoje | Real? |
|---|---|---|
| Visão geral (`/dashboard`) | Fixture `DASH-A` | Não |
| Fornecimentos | Fixtures `FOR-A` e `PRD-A`; publicar e alterar gravam só na aba | Não |
| Nova demanda | Memória da aba, ID `DEMO-DEM-001` e aviso "Nenhum fornecedor real foi acionado" | Não (ver F-20) |
| Mercado (vitrine, mercado do fornecedor) | Mock `mercado.js`; nomes de produtos e empresas fictícios e fixos por ID | Não |
| Negociações e NG-2048 | Mock `negociacao.js` e fixture `NEG-A`; reputação, "fornecedor verificado" e avaliações marcadas como fictícias | Não |
| Pedidos (lista e detalhe) | pedidos-service real com `PEDIDOS_BASE_URL`; sem ela, mock `pedidos.js`. Não cai para dados fictícios em erro | **Sim**, se o repasse estiver ligado |
| Pedido PD-4578 (rota histórica) | Fixture `PED-A` | Não |
| Fretes da transportadora (solicitações, cotação, frota) | API do grupo 5 com `LOGISTICA_BASE_URL` / `TRANSPORTADORAS_BASE_URL`; sem elas, fixture `FRT-A` | **Sim**, se o repasse estiver ligado |
| Entregas, cotações, ranking (comprador) | API do grupo 5; sem ela, "Sem dados reais de entrega nesta demonstração" | **Sim**, se o repasse estiver ligado |
| Rastreamento FR-1084 | Fixture `RAS-A`, rota fixa no mapa | Não |
| Busca global | Só um aviso "demonstrativa" | Não |

Para saber quais repasses estão ligados na AWS, basta abrir `/api/auth/mode` logado: a resposta traz `logistica`, `pedidos` e `demandas` como `true` ou `false`.

**Mistura de dados a conferir na AWS:** num pedido real, o link para a negociação abre `/negociacoes/{id}`, que é lida do mock. O ID real provavelmente não existe no mock e a tela deve mostrar "não encontrada" ou "em processamento".

## Falhas novas

| ID | Prioridade | Falha |
|---|---|---|
| F-17 | Alta | O sino de notificações reais, criado hoje (`e1ee669`), foi apagado em `48000cd` |
| F-18 | Baixa | Sem `window.portalDemo` e `#perfil-select`, o E2E não roda e os passos 16 a 19 do teste de 08/12 não podem ser repetidos |
| F-19 | Média | A faixa de aviso diz "Nenhuma transação, envio" mas Pedidos, cotação, escolha de frete e frota agora gravam de verdade (agrava F-12) |
| F-20 | Média | O servidor repassa `/api/demandas` ao demanda-service (issue #14), mas a tela de Nova demanda nunca chama esse endereço |
| F-21 | Baixa | `pedidos-ajustes.patch` commitado solto na raiz; o mesmo commit alterou o protótipo histórico da raiz, que o README chama de "intacto" |

### F-17 — Sino de notificações reais removido

- **Onde:** `48000cd`, `projeto-final/public/index.html` e `public/js/app.js`.
- **Esperado:** o sino 🔔 no topo lista as notificações do módulo de Logística para comprador e fornecedor (README, linha "Sino de notificações reais (grupo 5)").
- **Obtido no código:** o botão `#btn-bell` saiu do HTML. As funções `sinoReal`, `abrirNotificacoes`, `atualizarSino` e a consulta a cada minuto saíram do `app.js`. Ficaram sem uso `LOG.listarNotificacoes`, `marcarNotificacao` e `marcarTodasLidas` (`logistica.js`) e o estilo `#btn-bell` (`app.css`, linha 43).
- **Provável causa:** o commit tinha o objetivo de tirar os controles do demo e levou junto o sino, que estava no mesmo trecho do cabeçalho. Foi direto na main, sem a revisão que os PRs do dia tiveram.
- **Sugestão:** restaurar o botão e o bloco "Sino (issue #20)" de `080ffc7`.

### F-18 — E2E e testes de falha simulada sem como rodar

- **Onde:** `48000cd`; `test/e2e/cdp.mjs` (linha 75) espera `window.portalDemo` antes de cada tela; `test/e2e/run-e2e.mjs` usa `portalDemo.switchProfile`, `setMock`, `reset` e `#perfil-select`.
- **Efeito:** a suíte E2E do próprio Hugo para em espera em todas as telas. Para o nosso grupo, os passos 16 (falha de leitura), 17 (listas vazias), 18 (falha de envio) e 19 (mapa indisponível) do teste manual de 08/12 dependiam do painel que saiu. O código das falhas simuladas (`state.mocks`) continua lá, mas sem como ligar.
- **Confirmado na reexecução de 10/12:** os nossos roteiros também param. Em `48000cd`, `casos-complementares.cjs` dá erro em IMP-01 a IMP-06, `checagem-fornecimentos.cjs` não executa e `login-identity.cjs` dá erro em LOG-04 e LOG-10. Os 66 critérios (`instrumentos-r5-ajustados/`) usam o mesmo gancho. Em `080ffc7`, com o mesmo Chrome, tudo passa (6 de 6, 16 de 16 e 10 de 10).
- **Prioridade:** baixa. Não afeta o usuário nem o site oficial; afeta só os testes automáticos.
- **Sugestão:** manter o gancho `window.portalDemo` só no modo demo (sem `AUTH_MODE`) ou atualizar o E2E. Do lado do QA, adaptar os roteiros ao login real.

### F-19 — Faixa de aviso desatualizada (agrava F-12)

- **Onde:** `setupIdentityShell()` em `public/js/app.js`.
- **Obtido no código:** "identidade real via Identity-Service. Dados de negócio fictícios, guardados só na memória desta aba. Nenhuma transação, envio ou GPS real."
- **Problema:** desde hoje a faixa contradiz Pedidos (`PUT .../destino` real), envio de cotação, escolha de frete (`selecionar-frete`), ocorrência e cadastro de motorista e veículo, que gravam nos serviços dos outros grupos. O usuário pode achar que uma ação real é só simulação.
- **Sugestão:** faixa por tela, ou texto que diga quais telas são reais.

### F-20 — Nova demanda não usa o demanda-service

- **Onde:** `public/js/pages.js` (publicação por volta da linha 520) e `auth-proxy.mjs` (linhas 159 a 166).
- **Obtido no código:** o servidor já tem o repasse `GET|POST /api/demandas` e `GET|DELETE /api/demandas/{id}` (issue #14) e informa `demandas: true` em `/api/auth/mode`. Mas nenhum arquivo em `public/js` chama `/api/demandas`; a publicação usa `submitDemo` e grava em `state.data.demandas`.
- **Sugestão:** ligar a tela ao repasse como foi feito com Pedidos (`pedidosReal`).

### F-21 — Arquivo solto e protótipo histórico alterado

- `pedidos-ajustes.patch` (243 linhas) foi commitado na raiz junto com `48000cd`.
- O mesmo commit alterou `index.html`, `src/main.js` e `src/styles.css` da raiz (+1000 linhas de CSS), que o README descreve como protótipo histórico "intacto".
- Também removeu comentários explicativos de `api/*` e deixou arquivos sem quebra de linha no fim. Não afeta o uso.

## Falhas abertas: situação no código de hoje

| ID | Situação em `48000cd` |
|---|---|
| F-07, F-08, F-16 (mapa) | Sem mudança: Leaflet do `unpkg.com`, controles de zoom padrão |
| F-09 (login vazio) | Sem mudança visível no código; reconfirmar na AWS |
| F-12 (faixa de dados fictícios) | Continua e piorou (F-19) |
| F-13 (selo cortado) | Mesmo texto e classe; reconfirmar na AWS |
| F-14 (concordância) | Continua: `sendErrorHtml` monta "A publicação da demanda não foi concluído" |
| F-15 (320 px na troca de perfil) | Com login real, a tela de troca não tem mais o botão; reconfirmar se a rolagem lateral sumiu |

## Passos planejados para o teste ao vivo (executados no site oficial em [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md))

O endereço do ALB usa certificado de outro nome. No teste de 08/12 o Edge abriu depois do aviso; seguir do mesmo jeito.

| Passo | O que fazer | Esperado |
|---|---|---|
| 1 | Logada, abrir `/api/auth/mode` | Anotar `logistica`, `pedidos` e `demandas` |
| 2 | Conferir o cabeçalho | Sem seletor de perfil e sem "Controles do demo"; confirmar se o 🔔 sumiu (F-17) |
| 3 | Login com conta nova ou senha temporária | Tela "Defina sua nova senha" (PR #25) |
| 4 | Abrir `/dashboard` sem sessão em aba anônima | Ir para `/login?next=/dashboard` |
| 5 | Comprador: Pedidos | Lista vinda do serviço (sem PD-4578); anotar se vazia ou com erro |
| 6 | Comprador: Fretes, Cotações, Ranking | Dados do grupo 5 ou erro claro |
| 7 | Transportador: Solicitações e Frota | Primeira vez com esta conta; antes bloqueado por falta de conta |
| 8 | Vendedor: Fornecimentos | Antes bloqueado pela senha; ver se já entra |
| 9 | Nova demanda | Confirmar se publica com `DEMO-DEM-` (F-20) |
| 10 | Refazer F-09, F-13, F-14 e F-15 | Atualizar o registro de falhas |

## Atualização: commit `86477f0` (19:02) e site oficial

O Eduardo enviou mais um commit direto na main, `86477f0` (“integra APIs de Produtos e Fornecimentos e ajusta validações”, issue #30). É a versão publicada no site oficial: os arquivos servidos são idênticos aos do commit.

| Mudança | Efeito no teste |
|---|---|
| Sino de notificações restaurado (botão e bloco “Sino (issue #20)”) | **F-17 corrigida.** N10-01 volta a passar; no site, o sino do vendedor mostrou 3 notificações reais |
| Tela nova de **Produtos** (`/produtos`) com o serviço de Produtos (listar, cadastrar, editar e excluir) | Produtos deixa de ser “fora do recorte”. Precisa de casos novos |
| **Fornecimentos** passa a usar o serviço real (`/api/fornecimentos`), com “Dados reais do serviço de Fornecimentos” | Fornecimentos sai da lista de telas fictícias |
| Validações novas: quantidade inteira de 0 a 2.147.483.647; quantidade 0 aceita no cadastro | Os critérios UX-FOR-05 (2 casas decimais) e UX-FOR-06 (quantidade 0 bloqueada) ficaram desatualizados e precisam de revisão |
| `window.portalDemo` não voltou; `test/e2e/run-e2e.mjs` foi editado e ainda usa o gancho | **F-18 continua** |
| Faixa de aviso, Nova demanda e `pedidos-ajustes.patch` sem mudança | F-19, F-20 e F-21 continuam |

Verificação em `86477f0`: `npm test` 107 de 107; casos N10 2 de 5 (N10-01 e N10-02); rastreamento e repasses 22 de 23 (RTR-14, F-08); login 8 de 10 (LOG-04 e LOG-10 com erro de roteiro); regras do professor 0 de 6 executáveis (IMP-08 passou por inspeção de código; IMP-07 sem impacto); Fornecimentos e os 66 critérios não executam.

Situação dos dados fictícios no site oficial (todas as rotas de repasse ligadas):

| Tela | Origem confirmada no site |
|---|---|
| Visão geral | Fixture (indicadores de abril/2025) |
| Produtos | Serviço de Produtos (18 produtos) |
| Fornecimentos | Serviço de Fornecimentos (7 ofertas) |
| Nova demanda | Memória da aba (“demonstração”) |
| Mercado e Negociações | Mock, sem chamada de API |
| Pedidos | Serviço de Pedidos |
| Entregas, cotações, ranking, solicitações, frota e sino | Módulos do grupo 5 |
| NG-2048, FR-1084 e PD-4578 | Fixtures (rotas históricas) |

## Atualização: commits `abe07ab` (19:19) e `89ee896` (20:01)

| Commit | Mudança | Efeito no teste |
|---|---|---|
| `abe07ab` | Sem `IDENTITY_BASE_URL`, o servidor passa a usar o Identity da AWS (`portal-b2b.printf-pedro.com.br`) em vez de `identity.matheus-alves.dev` | Sem efeito nas telas. Os roteiros de QA sempre definem `IDENTITY_BASE_URL` para o Identity simulado |
| `89ee896` | Demandas (lista `/demandas`, detalhe, cancelar e Nova demanda) e Visão geral ligadas às APIs reais (issue #31) | **F-20 corrigida.** N10-04 passa. Visão geral e Demanda saem da lista de telas fictícias |

Verificação em `89ee896`: `npm test` 109 de 109; casos N10 3 de 5 (falham N10-03, F-19, e N10-05, F-18). O site oficial publica o `89ee896`: o `app.js` servido tem o menu Demandas apontando para `/demandas`.

Telas ainda fictícias depois do `89ee896`: Mercado, Negociações e as rotas históricas NG-2048, FR-1084 e PD-4578.

