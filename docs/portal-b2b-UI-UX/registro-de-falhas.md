# Registro de falhas — Frontend do Portal B2B (UX/UI)

Rodada de 29/11/2026, reteste de 06/12/2026 (commit `2273610`), reteste de 07/12/2026 (commit `b0e76c0`), teste manual na AWS em 08/12/2026 ([roteiro e resultados](teste-manual-aws-08-12.md)) reteste de 10/12/2026 (commits `48000cd` e `86477f0`, comparados com `080ffc7`; [análise dos commits](analise-commits-10-12.md)) e teste manual no site oficial em 10/12/2026 (https://portal-b2b.printf-pedro.com.br, versões `86477f0` e `89ee896`; [roteiro e resultados](teste-manual-site-oficial-10-12.md)). Endereço avaliado: https://portal-b2b-ui-ux-public.vercel.app/. Responsável pela correção: grupo de UX/UI.

| ID | Prioridade | Falha | Critério ou caso | Situação |
|---|---|---|---|---|
| F-01 | Baixa | O endereço antigo do Vercel mostrava o protótipo | Publicação | Corrigida (verificada em 06/12) |
| F-02 | Alta | Critérios de Fornecimentos descreviam a versão antiga da tela | UX-FOR-01, 02, 05 | Corrigida em `df671f7` |
| F-03 | Média | O administrador da empresa não acessava Fornecimentos | IMP-05 | Corrigida em `df671f7` |
| F-04 | Média | Contraste insuficiente no texto do card selecionado | UX-GLB-10 | Corrigida em `df671f7` |
| F-05 | Média | Rolagem lateral na negociação em celular de 320 px | UX-GLB-11 | Corrigida em `df671f7` |
| F-06 | Baixa | Oferta com preço zero não aparecia como fora da vitrine | IMP-03 | Corrigida em `df671f7` |
| F-07 | Baixa | O mapa depende de um serviço de internet externo | Observação | **Aberta** |
| F-08 | Média | Mapa do rastreamento com botões que o leitor de tela não anuncia | UX-GLB-10, RTR-14 | **Aberta** (confirmada na AWS em 08/12; RTR-14 falhou de novo em 10/12) |
| F-09 | Baixa | Login com campos vazios mostra só “E-mail ou senha inválidos” | LOG-03 | **Aberta** (confirmada na AWS em 08/12 e no site oficial em 10/12) |
| F-10 | Média | Endereço público sem conta de teste | Publicação | Resolvida em 06/12 (contas de demonstração) |
| F-11 | Média | Opções repetidas na escolha de empresa e papel | VP-02 | **Aberta** (não apareceu na AWS em 08/12 nem no site oficial em 10/12) |
| F-12 | Baixa | Faixa de aviso chama de fictícios os dados da entrega real | RTR-04, N10-03 | **Aberta** (aparece na AWS; agravada pela F-19) |
| F-13 | Média | Selo “Destaque ilustrativo” cortado na negociação | Visual | **Aberta** (confirmada no site oficial em 10/12) |
| F-14 | Baixa | Erro de concordância na falha de envio da demanda | Texto | **Aberta** (código sem mudança em 10/12) |
| F-15 | Média | Rolagem lateral em 320 px na tela de troca de perfil | UX-GLB-11 | **Aberta** (confirmada no site oficial em 10/12) |
| F-16 | Baixa | Botões de zoom do mapa em inglês | Idioma | **Aberta** (confirmada no site oficial em 10/12) |
| F-17 | Alta | O sino de notificações reais foi apagado no mesmo dia em que foi criado | N10-01 | Corrigida em `86477f0` (verificada no site oficial em 10/12) |
| F-18 | Baixa | Sem `window.portalDemo` e o seletor de perfil, o E2E do projeto e os roteiros de QA não rodam (só afeta os testes) | N10-05, IMP-01 a 06, UX-FOR, LOG-04, LOG-10 | **Nova, aberta** |
| F-19 | Média | A faixa diz “Nenhuma transação, envio” em telas que agora gravam nos serviços reais | N10-03 | **Nova, aberta** (confirmada no site oficial em 10/12) |
| F-20 | Média | A Nova demanda não usa o repasse ao demanda-service | N10-04 | Corrigida em `89ee896` (verificada no site oficial em 10/12) |
| F-21 | Baixa | Arquivo `pedidos-ajustes.patch` solto na raiz e protótipo histórico alterado | Repositório | **Nova, aberta** |
| F-22 | Média | Filtro de categoria com lista fixa que não tem categorias reais do catálogo | Site oficial, passo 12 | **Nova, aberta** |
| F-23 | Baixa | Identificadores técnicos na tela (UUID de empresas, código do pedido diferente entre lista e notificações, `CARRETA_GRANELEIRA`) | Site oficial, passos 8, 16 e 24 | **Nova, aberta** |
| F-24 | Média | Em 1280 px, a tabela de cargas da transportadora esconde Situação e Ação atrás de rolagem lateral | Site oficial, passo 23 | **Nova, aberta** |
| F-25 | Baixa | “Sua cotação venceu” é ambíguo (ganhou ou expirou?) | Site oficial, passo 23 | **Nova, aberta** |

---

## Falhas abertas

### F-07 — O mapa depende de um serviço de internet externo

- **Prioridade:** Baixa (observação)
- **O que acontece:** todas as páginas baixam a biblioteca do mapa de um servidor externo (unpkg.com), e o mapa usa imagens de outro serviço na internet (OpenStreetMap).
- **Efeito:** sem conexão, o mapa do rastreamento não aparece. A tela mostra o aviso de mapa indisponível e mantém as informações em texto, como o critério exige.
- **Reteste 06/12:** sem mudança.
- **Reteste 07/12:** sem mudança; a tela nova de entrega real usa o mesmo mapa.
- **Sugestão:** guardar uma cópia local da biblioteca e carregá-la só na tela de rastreamento.

### F-08 — Mapa do rastreamento com botões que o leitor de tela não anuncia

- **Confirmado no endereço público (06/12):** com login de comprador, o mapa de FR-1084 tem `role="img"` e 3 elementos focáveis dentro.
- **Prioridade:** Média (reduz o UX-GLB-10, crítico, para nota 0,5)
- **Reteste 07/12:** continua em FR-1084 e se repete na tela nova `/fretes/entregas/{id}` (caso RTR-14, axe “nested-interactive”).
- **Como reproduzir:** abrir `/fretes/entregas/FR-1084` e navegar com Tab até o mapa, ou rodar o axe na página.
- **Esperado:** nenhuma violação séria de acessibilidade (WCAG A/AA).
- **Obtido:** o contêiner do mapa (`#ras-leaflet`) está marcado como imagem (`role="img"`), mas tem elementos focáveis dentro (o próprio mapa e os controles de zoom). Quem usa teclado cai em elementos que o leitor de tela não anuncia. O axe aponta “nested-interactive” (sério).
- **Observação:** o mapa existe desde 29/11, mas naquela rodada ele não carregou no roteiro de acessibilidade. Por isso a falha só apareceu agora.
- **Sugestão:** tirar o `role="img"` do contêiner e deixar a descrição num texto associado (`aria-describedby`), ou desativar o foco dos controles do mapa e manter a descrição textual.

### F-09 — Login com campos vazios mostra só “E-mail ou senha inválidos”

- **Prioridade:** Baixa
- **Como reproduzir:** na tela de acesso, clicar em Entrar sem preencher nada.
- **Esperado:** a tela indica qual campo falta, junto do campo.
- **Obtido:** o pedido vai ao Identity-Service mesmo vazio e volta a mensagem genérica “E-mail ou senha inválidos”. Não entra no portal, então não há risco, mas a mensagem não ajuda.
- **Confirmação no endereço público (06/12):** o pedido vazio também vai ao Identity-Service, que responde “Formato de e-mail ou política de palavra-passe violada”. A mensagem é genérica e usa português de Portugal (“palavra-passe”). Nenhum campo é destacado.
- **Confirmação no site oficial (10/12):** mesma mensagem, sem destacar campo ([print](evidencias/site-login-campos-vazios.jpg)).
- **Evidência:** caso LOG-03 em [`testes/login-identity.cjs`](testes/login-identity.cjs).
- **Sugestão:** validar e-mail e senha antes de enviar, com mensagem junto de cada campo.

### F-11 — Opções repetidas na escolha de empresa e papel

- **Prioridade:** Média
- **Como reproduzir:** no endereço público, entrar com a conta de demonstração do administrador (`admin@agrobrasil.com.br`) e abrir a lista de empresa e papel.
- **Esperado:** cada opção da lista é única e dá para saber qual empresa está sendo escolhida.
- **Obtido:** a lista tem 9 opções, mas só 5 são diferentes. “AgroBrasil Armazéns e Silos S.A. — Administrador” aparece 4 vezes e “AgroBrasil Armazens e Silos SA — Administrador” aparece 2 vezes. Sem CNPJ ou outro identificador, o usuário não sabe qual escolher.
- **Causa raiz:** os vínculos repetidos vêm do cadastro de demonstração do Identity-Service; a tela do portal mostra só nome e papel, então não ajuda a diferenciar.
- **Sugestão:** limpar os vínculos repetidos no cadastro de demonstração e mostrar o CNPJ (ou parte do identificador) ao lado do nome da empresa.

### F-12 — Faixa de aviso chama de fictícios os dados da entrega real

- **Prioridade:** Baixa
- **Como reproduzir:** com login e a API de Logística ligada (testado com API simulada), abrir uma entrega em Fretes.
- **Esperado:** o aviso do topo combina com a origem dos dados da tela.
- **Obtido:** a faixa diz “Dados de negócio fictícios” e “Nenhuma transação, envio ou GPS real”, enquanto a tela diz “Dados reais do módulo de Logística (grupo 5)”.
- **Efeito:** o usuário não sabe se a posição mostrada é real. No Vercel não aparece, porque o rastreamento real está desligado. Na AWS (08/12) aparece: a faixa fala em dados fictícios e a tela diz que as entregas são lidas do módulo de Logística ([print](evidencias/aws-fretes-erro-logistica.png)).
- **Evidência:** [`evidencias/F-12-faixa-dados-ficticios-na-entrega-real.png`](evidencias/F-12-faixa-dados-ficticios-na-entrega-real.png)
- **Reteste 10/12:** continua em `48000cd` e ficou mais grave: ver F-19.
- **Sugestão:** nas telas de entrega real, trocar o texto da faixa para separar o que é real do que é demonstração.

### F-13 — Selo “Destaque ilustrativo” cortado na negociação

- **Prioridade:** Média
- **Como reproduzir:** como comprador, abrir `/negociacoes/NG-2048` e olhar o primeiro cartão de proposta.
- **Esperado:** o texto do selo inteiro dentro do fundo verde.
- **Obtido:** o selo fica oval e parte das letras sai do fundo, ficando ilegível.
- **Evidência:** [print](evidencias/aws-F-13-selo-cortado.png); no site oficial em 10/12: [print](evidencias/site-F-13-selo.jpg)
- **Sugestão:** diminuir o arredondamento de `.tag-highlight` no `app.css`.

### F-14 — Erro de concordância na falha de envio

- **Prioridade:** Baixa
- **Como reproduzir:** marcar “Falha de envio” nos controles do demo e publicar uma demanda.
- **Esperado:** “A publicação da demanda não foi concluída”.
- **Obtido:** “não foi concluído”.
- **Evidência:** [print](evidencias/aws-F-14-falha-de-envio.png)
- **Reteste 10/12:** o texto continua igual em `sendErrorHtml`. Como o painel do demo saiu (F-18), a falha de envio não pode mais ser provocada pela tela.
- **Sugestão:** a frase é montada em `sendErrorHtml` (`core.js`); usar um texto que não dependa do gênero, como “Não foi possível concluir: …”.

### F-15 — Rolagem lateral em 320 px na tela de troca de perfil

- **Prioridade:** Média
- **Como reproduzir:** em largura 320, como comprador, abrir Fornecimentos.
- **Esperado:** a página cabe na largura da tela.
- **Obtido:** o botão “Ir para a tela inicial do perfil Comprador” passa da borda e a página arrasta para o lado.
- **Evidência:** [print](evidencias/aws-F-15-320-rolagem-lateral.png)
- **Reteste 10/12:** com login real, a tela de troca de perfil não tem mais o botão de troca, mas o botão “Ir para a tela inicial do perfil …” continua e passa da borda em 320 px no site oficial ([print](evidencias/site-F-15-320.jpg)).
- **Sugestão:** permitir que o texto do botão quebre em duas linhas.

### F-16 — Botões de zoom do mapa em inglês

- **Prioridade:** Baixa
- **Como reproduzir:** em `/fretes/entregas/FR-1084`, passar o mouse ou o foco no botão + do mapa.
- **Esperado:** texto em português (“Aproximar” e “Afastar”).
- **Obtido:** “Zoom in”.
- **Evidência:** [print](evidencias/aws-F-08-F-16-zoom-do-mapa.png); no site oficial em 10/12, os botões continuam “Zoom in” e “Zoom out”
- **Sugestão:** informar `zoomInTitle` e `zoomOutTitle` no controle de zoom do mapa.

### F-18 — E2E do projeto e roteiros de QA sem como rodar

- **Prioridade:** Baixa. Não aparece para quem usa o portal nem no site oficial; afeta só os testes automáticos (do grupo de UX/UI e do QA) e impede medir a conformidade com os roteiros atuais.
- **Tratamento previsto pelo QA:** adaptar os nossos roteiros ao login real com serviços simulados, como já faz `rastreamento-e-repasses.cjs`, sem depender do gancho. Fica como aviso ao grupo de UX/UI, porque o E2E do próprio projeto também depende dele.
- **Onde:** commit `48000cd`. Saíram `window.portalDemo` (gancho de automação) e `#perfil-select`.
- **Efeito no projeto:** `test/e2e/cdp.mjs` espera `window.portalDemo` antes de cada tela, e `test/e2e/run-e2e.mjs` usa `switchProfile`, `setMock`, `reset` e `#perfil-select`. O E2E do próprio grupo de UX/UI não roda.
- **Efeito no QA (reexecução de 10/12):** em `48000cd`, `casos-complementares.cjs` dá erro em IMP-01 a IMP-06, `checagem-fornecimentos.cjs` não executa, `login-identity.cjs` dá erro em LOG-04 e LOG-10, e os 66 critérios (`instrumentos-r5-ajustados/`) usam o mesmo gancho. Em `080ffc7`, com o mesmo Chrome, tudo passa (6 de 6, 16 de 16 e 10 de 10). Os passos 16 a 19 do teste manual de 08/12 (falhas simuladas) também não podem mais ser refeitos.
- **Reteste em `86477f0` e `89ee896`:** continua. O commit editou `test/e2e/run-e2e.mjs` e manteve as chamadas a `window.portalDemo`. Nos roteiros de QA: os 12 blocos GLOBAL param depois de esperar `window.portalDemo` por 30 s, IMP-01 a IMP-06 e LOG-04 e LOG-10 dão erro, e `checagem-fornecimentos.cjs` não executa.
- **Sugestão:** manter `window.portalDemo` só no modo demo (sem `AUTH_MODE`), ou combinar com o Grupo de Teste outra forma de simular falhas. Adaptar LOG-04 e LOG-10 à tela sem seletor.

### F-19 — Faixa de aviso desmente as telas reais

- **Prioridade:** Média
- **Onde:** `setupIdentityShell()` em `public/js/app.js`.
- **Como reproduzir:** com login real e a Logística ligada, abrir Fretes > Entregas. Caso N10-03.
- **Esperado:** o aviso do topo combina com a origem dos dados de cada tela.
- **Obtido:** “Dados de negócio fictícios, guardados só na memória desta aba. Nenhuma transação, envio ou GPS real.” Desde 10/12, porém, Pedidos (definição de destino), envio de cotação, escolha de frete, registro de ocorrência e cadastro de motorista e veículo gravam nos serviços dos outros grupos.
- **Efeito:** o usuário pode achar que uma ação real é só simulação.
- **Evidência:** [`evidencias/F-19-faixa-em-entregas-reais.png`](evidencias/F-19-faixa-em-entregas-reais.png). No site oficial em 10/12, a faixa aparece sobre um pedido real ([print](evidencias/site-F-19-pedido-real-com-faixa.jpg)), sobre “Dados reais do serviço de Fornecimentos” e sobre a tela da transportadora que diz “A cotação enviada aqui é real”.
- **Sugestão:** faixa por tela, ou um texto que diga quais telas são reais.

### F-21 — Arquivo solto e protótipo histórico alterado

- **Prioridade:** Baixa
- **Onde:** commit `48000cd`.
- **Obtido:** `pedidos-ajustes.patch` (243 linhas) foi commitado na raiz do repositório. O mesmo commit alterou `index.html`, `src/main.js` e `src/styles.css` da raiz, que o README descreve como protótipo histórico “intacto”, e removeu comentários explicativos de `projeto-final/api/*`.
- **Efeito:** não afeta o uso do portal; dificulta entender o repositório.
- **Sugestão:** remover o `.patch` e confirmar se a alteração do protótipo foi intencional.

### F-22 — Filtro de categoria sem as categorias reais do catálogo

- **Prioridade:** Média
- **Onde:** telas Produtos e Fornecimentos, campo “Categoria”.
- **Como reproduzir:** no site oficial, abrir Produtos e abrir a lista de categorias.
- **Esperado:** as opções correspondem às categorias dos produtos cadastrados.
- **Obtido:** a lista é fixa (Grãos, Insumos, Subprodutos, Laticínios, Carnes, Hortifrúti, Bebidas, Outros). O catálogo real tem “Mercearia” (Arroz branco, Feijão carioca) e “Congelados” (Ervilha congelada), que não aparecem. Esses produtos não podem ser filtrados por categoria.
- **Evidência:** [print](evidencias/site-produtos.jpg) (a coluna Categoria mostra Mercearia e Congelados)
- **Sugestão:** montar a lista a partir das categorias dos produtos carregados, ou alinhar a lista com o serviço de Produtos.

### F-23 — Identificadores técnicos na tela

- **Prioridade:** Baixa
- **Onde:** Pedidos, sino de notificações e Minha frota.
- **Obtido no site oficial:** status de demanda aparece como `ATIVA` (enum em maiúsculas) na Visão geral e na lista de Demandas; empresas aparecem como “…7f8dd09e (comprador 01a252e8-941f-…)”; a lista chama o pedido de “Pedido 8a47fd48” (fim do identificador), mas a notificação fala do “pedido 0ae0a84f-4d62-43de-9b48-71978a47fd48” (identificador completo), e o usuário não consegue ligar um ao outro; o tipo de veículo aparece como `CARRETA_GRANELEIRA`.
- **Causa:** a API de pedidos devolve só identificadores (o próprio portal avisa); o texto das notificações vem pronto do grupo 5.
- **Evidência:** [print](evidencias/site-sino-vendedor-notificacoes-reais.jpg), [print](evidencias/site-transportador-frota.jpg)
- **Sugestão:** usar o mesmo código curto do pedido nos dois lugares e mostrar o tipo do veículo com nome legível.

### F-24 — Tabela de cargas esconde Situação e Ação

- **Prioridade:** Média
- **Onde:** `/fretes/solicitacoes` (transportador), em 1280 px.
- **Obtido:** com o painel “Enviar cotação” ao lado, a tabela de cargas fica estreita e as colunas Situação e Ação (botão “Selecionar”) só aparecem rolando a tabela para o lado.
- **Efeito:** a transportadora pode não achar o botão para cotar.
- **Evidência:** [print](evidencias/site-transportador-solicitacoes.jpg)
- **Sugestão:** deixar a linha inteira clicável, ou empilhar o painel abaixo da tabela em larguras menores.

### F-25 — “Sua cotação venceu” é ambíguo

- **Prioridade:** Baixa
- **Onde:** `/fretes/solicitacoes`, coluna Situação.
- **Obtido:** a etiqueta “Sua cotação venceu” (verde) aparece numa carga em que o detalhe diz “O comprador escolheu a sua cotação”. “Venceu” também pode ser lido como “expirou”, e a coluna ao lado mostra o prazo “Cotar até”.
- **Evidência:** [print](evidencias/site-transportador-carga-selecionada.jpg)
- **Sugestão:** “Sua cotação foi escolhida”.

## Falhas corrigidas

| ID | Corrigido em | Verificado por |
|---|---|---|
| F-20 | `89ee896` (Eduardo, 10/12, 20:01): Nova demanda e lista `/demandas` no serviço de Demandas (issue #31) | N10-04 aprovado em `89ee896`; no site oficial, a lista mostra “Dados reais do serviço de Demandas” e a Nova demanda diz “publicação no serviço de Demandas”. Evidência: [`evidencias/site-comprador-demandas-reais.jpg`](evidencias/site-comprador-demandas-reais.jpg) |
| F-17 | `86477f0` (Eduardo, 10/12, 19:02): sino e bloco “Sino (issue #20)” restaurados | N10-01 aprovado em `86477f0`; no site oficial, o sino mostrou as notificações reais do vendedor. Evidência: [`evidencias/site-sino-vendedor-notificacoes-reais.jpg`](evidencias/site-sino-vendedor-notificacoes-reais.jpg); antes e depois do apagamento: [`F-17-sino-antes-080ffc7.png`](evidencias/F-17-sino-antes-080ffc7.png), [`F-17-sino-depois-48000cd.png`](evidencias/F-17-sino-depois-48000cd.png) |
| F-10 | Contas de demonstração do Identity-Service (comprador, fornecedor, transportador e administrador da AgroBrasil) | Login real no Vercel com Fornecedor, Comprador e Administrador; casos VP-01 a VP-10 no relatório. Sugestão: indicar no README qual conta usar |
| F-01 | Retirada do ar do endereço antigo (verificada em 06/12) | `https://portal-b2b-ui-ux.vercel.app/` responde 404 e não mostra mais o protótipo |
| F-02 | `df671f7` (30/11): critérios UX-FOR-01, 02 e 05 revisados no README do `projeto-final` | `checagem-fornecimentos.cjs`: UX-FOR-01 a 08 com nota 1 |
| F-03 | `df671f7` (30/11) | IMP-05 e LOG-05 aprovados. Evidência: [`evidencias/reteste-F-03-administrador-em-fornecimentos.png`](evidencias/reteste-F-03-administrador-em-fornecimentos.png) |
| F-04 | `df671f7` (30/11) | Contraste medido de 6,63:1 (antes 4,36:1). Evidência: [`evidencias/reteste-F-04-contraste-corrigido.png`](evidencias/reteste-F-04-contraste-corrigido.png) |
| F-05 | `df671f7` (30/11) | UX-GLB-11 sem falhas; largura da página igual à da tela em 320 px. Evidência: [`evidencias/reteste-F-05-negociacao-320px-sem-rolagem.png`](evidencias/reteste-F-05-negociacao-320px-sem-rolagem.png) |
| F-06 | `df671f7` (30/11) | IMP-03 e UX-FOR-02/B aprovados: KPI “Ofertas sem preço” e marca “Fora da vitrine”. Evidência: [`evidencias/reteste-F-06-oferta-preco-zero-fora-da-vitrine.png`](evidencias/reteste-F-06-oferta-preco-zero-fora-da-vitrine.png) |

As capturas `evidencias/F-0X-*.png` (sem o prefixo `reteste-`) mostram as falhas como estavam em 29/11.
