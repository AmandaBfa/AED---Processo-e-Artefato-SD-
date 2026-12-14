# Registro de falhas — Frontend do Portal B2B (UX/UI)

Rodada de 29/11/2026, reteste de 06/12/2026 (commit `2273610`), reteste de 07/12/2026 (commit `b0e76c0`), teste manual na AWS em 08/12/2026 ([roteiro e resultados](teste-manual-aws-08-12.md)) reteste de 10/12/2026 (commits `48000cd` e `86477f0`, comparados com `080ffc7`; [análise dos commits](analise-commits-10-12.md)) teste manual no site oficial em 10/12/2026 (https://portal-b2b.printf-pedro.com.br, versões `86477f0` e `89ee896`; [roteiro e resultados](teste-manual-site-oficial-10-12.md)), reteste de 13/12/2026 sobre os commits de 10/12 (noite) a 12/12, até `d15b935` ([análise dos commits](analise-commits-10-a-12-12.md)) teste manual no site oficial em 13/12/2026, versão `d15b935` ([roteiro e resultados](teste-manual-site-oficial-13-12.md)), reteste de 14/12/2026 sobre os PRs #39 a #42 e o commit `1660857`, até `3ff9f60` ([análise dos commits](analise-commits-14-12.md)) e teste manual no site oficial em 14/12/2026, versão `3ff9f60` ([roteiro e resultados](teste-manual-site-oficial-14-12.md)). Endereço avaliado: https://portal-b2b-ui-ux-public.vercel.app/. Responsável pela correção: grupo de UX/UI.

| ID | Prioridade | Falha | Critério ou caso | Situação |
|---|---|---|---|---|
| F-01 | Baixa | O endereço antigo do Vercel mostrava o protótipo | Publicação | Corrigida (verificada em 06/12) |
| F-02 | Alta | Critérios de Fornecimentos descreviam a versão antiga da tela | UX-FOR-01, 02, 05 | Corrigida em `df671f7` |
| F-03 | Média | O administrador da empresa não acessava Fornecimentos | IMP-05 | Corrigida em `df671f7` |
| F-04 | Média | Contraste insuficiente no texto do card selecionado | UX-GLB-10 | Corrigida em `df671f7` |
| F-05 | Média | Rolagem lateral na negociação em celular de 320 px | UX-GLB-11 | Corrigida em `df671f7` |
| F-06 | Baixa | Oferta com preço zero não aparecia como fora da vitrine | IMP-03 | Corrigida em `df671f7` |
| F-07 | Baixa | O mapa depende de um serviço de internet externo | Observação | **Aberta** (código sem mudança em `d15b935`) |
| F-08 | Média | Mapa do rastreamento com botões que o leitor de tela não anuncia | UX-GLB-10, RTR-14 | **Aberta** (RTR-14 falhou de novo em `d15b935`, 13/12) |
| F-09 | Baixa | Login com campos vazios mostra só “E-mail ou senha inválidos” | LOG-03 | **Aberta** (confirmada no site oficial em 10/12 e 13/12) |
| F-10 | Média | Endereço público sem conta de teste | Publicação | Resolvida em 06/12 (contas de demonstração) |
| F-11 | Média | Opções repetidas na escolha de empresa e papel | VP-02 | Não reproduzida desde 08/12 (contas de integração sem repetição em 13/12) |
| F-12 | Baixa | Faixa de aviso chama de fictícios os dados da entrega real | RTR-04, N10-03 | Corrigida em `d15b935` (faixa removida; verificada no site em 13/12) |
| F-13 | Média | Selo “Destaque ilustrativo” cortado na negociação | Visual | Encerrada: a tela NG-2048 foi removida em `d15b935` |
| F-14 | Baixa | Erro de concordância na falha de envio da demanda | Texto | Encerrada: `sendErrorHtml` removido em `d15b935` |
| F-15 | Média | Rolagem lateral em 320 px na tela de troca de perfil | UX-GLB-11 | Corrigida em `628c1f9` (verificada no site em 13/12, N13-10) |
| F-16 | Baixa | Botões de zoom do mapa em inglês | Idioma | **Aberta** (código sem mudança em `d15b935`) |
| F-17 | Alta | O sino de notificações reais foi apagado no mesmo dia em que foi criado | N10-01 | Corrigida em `86477f0` (verificada no site oficial em 10/12) |
| F-18 | Baixa | Sem `window.portalDemo` e o seletor de perfil, o E2E do projeto e os roteiros de QA não rodam (só afeta os testes) | N10-05, IMP-01 a 06, UX-FOR, LOG-04, LOG-10 | Encerrada: modo demo e E2E removidos de vez em `d15b935`; roteiros do QA a refazer |
| F-19 | Média | A faixa diz “Nenhuma transação, envio” em telas que agora gravam nos serviços reais | N10-03 | Corrigida em `d15b935` (faixa removida; N13-02) |
| F-20 | Média | A Nova demanda não usa o repasse ao demanda-service | N10-04 | Corrigida em `89ee896` (verificada no site oficial em 10/12) |
| F-21 | Baixa | Arquivo `pedidos-ajustes.patch` solto na raiz e protótipo histórico alterado | Repositório | **Aberta** (continua em `d15b935`) |
| F-22 | Média | Filtro de categoria com lista fixa que não tem categorias reais do catálogo | Site oficial, passo 12; N14-01 | Corrigida em `169d07f` (PR #41, 14/12); a agregação nova causa a F-31 |
| F-23 | Baixa | Identificadores técnicos na tela (UUID de empresas, código do pedido diferente entre lista e notificações, `CARRETA_GRANELEIRA`) | Site oficial, passos 8, 16 e 24 | **Aberta** (continua em 14/12) |
| F-24 | Média | Em 1280 px, a tabela de cargas da transportadora esconde Situação e Ação atrás de rolagem lateral | Site oficial, passo 23 | **Aberta** (confirmada em 13/12) |
| F-25 | Baixa | “Sua cotação venceu” é ambíguo (ganhou ou expirou?) | Site oficial, passo 23 | **Aberta** (confirmada em 13/12) |
| F-26 | Alta | O Mercado lê campos com nomes diferentes dos da API real: preço “R$ NaN,NaN” na vitrine e datas “NaN/NaN/NaN” nas negociações do Mercado | N13-04, N13-05, N13-06; site 13/12, passos 10, 25 e 26 | Corrigida em `e161846` (PR #39, 14/12; verificada no site) |
| F-27 | Média | Produtos do seletor da vitrine que o Mercado não conhece dão erro com “Tentar novamente”; Mercado abre numa vitrine vazia | N13-07; site 13/12, passos 8 e 9 | **Aberta, parcial**: no site o erro não acontece mais (o Mercado conhece os 31 produtos em 14/12); a tela e a vitrine inicial vazia não mudaram |
| F-28 | Média | “Preço inicial” do leilão mostra o valor do lote como preço por unidade | N13-06; site 13/12, passo 26; site 14/12, passo 6 | **Aberta** (confirmada em 14/12) |
| F-29 | Baixa | Textos: “1 transportadoras ativas”; “Comprador ou Fornecedor ou Administrador da empresa ou Suporte”; “2 demanda(s) aberta(s)” | Site 13/12, passos 13 e 31; site 14/12, passo 12 | **Aberta** |
| F-30 | Baixa | README do `projeto-final` descreve a demonstração removida; testes do projeto caíram de 109 para 63 sem cobrir as telas reais | Repositório | **Aberta, parcial** (14/12: testes em 67; README só ganhou notas da issue #38) |
| F-31 | Média | Filtro de categoria mostra a mesma categoria duas vezes quando o catálogo usa grafias diferentes, e cada opção mostra só parte dos produtos | N14-02; site 14/12, passo 15 | **Nova, aberta** |

---

## Falhas abertas

### F-07 — O mapa depende de um serviço de internet externo

- **Prioridade:** Baixa (observação)
- **O que acontece:** todas as páginas baixam a biblioteca do mapa de um servidor externo (unpkg.com), e o mapa usa imagens de outro serviço na internet (OpenStreetMap).
- **Efeito:** sem conexão, o mapa do rastreamento não aparece. A tela mostra o aviso de mapa indisponível e mantém as informações em texto, como o critério exige.
- **Reteste 06/12:** sem mudança.
- **Reteste 07/12:** sem mudança; a tela nova de entrega real usa o mesmo mapa.
- **Sugestão:** guardar uma cópia local da biblioteca e carregá-la só na tela de rastreamento.
- **Reteste 13/12 (`d15b935`):** sem mudança; `index.html` continua carregando o Leaflet do `unpkg.com`.

### F-08 — Mapa do rastreamento com botões que o leitor de tela não anuncia

- **Confirmado no endereço público (06/12):** com login de comprador, o mapa de FR-1084 tem `role="img"` e 3 elementos focáveis dentro.
- **Prioridade:** Média (reduz o UX-GLB-10, crítico, para nota 0,5)
- **Reteste 07/12:** continua em FR-1084 e se repete na tela nova `/fretes/entregas/{id}` (caso RTR-14, axe “nested-interactive”).
- **Como reproduzir:** abrir `/fretes/entregas/FR-1084` e navegar com Tab até o mapa, ou rodar o axe na página.
- **Esperado:** nenhuma violação séria de acessibilidade (WCAG A/AA).
- **Obtido:** o contêiner do mapa (`#ras-leaflet`) está marcado como imagem (`role="img"`), mas tem elementos focáveis dentro (o próprio mapa e os controles de zoom). Quem usa teclado cai em elementos que o leitor de tela não anuncia. O axe aponta “nested-interactive” (sério).
- **Observação:** o mapa existe desde 29/11, mas naquela rodada ele não carregou no roteiro de acessibilidade. Por isso a falha só apareceu agora.
- **Sugestão:** tirar o `role="img"` do contêiner e deixar a descrição num texto associado (`aria-describedby`), ou desativar o foco dos controles do mapa e manter a descrição textual.
- **Reteste 13/12 (`d15b935`):** RTR-14 falha de novo (“nested-interactive”). No site não há entrega real em andamento para ver o mapa, e FR-1084 foi removida.
- **Reteste 14/12 (`3ff9f60`):** RTR-14 falha de novo.

### F-09 — Login com campos vazios mostra só “E-mail ou senha inválidos”

- **Prioridade:** Baixa
- **Como reproduzir:** na tela de acesso, clicar em Entrar sem preencher nada.
- **Esperado:** a tela indica qual campo falta, junto do campo.
- **Obtido:** o pedido vai ao Identity-Service mesmo vazio e volta a mensagem genérica “E-mail ou senha inválidos”. Não entra no portal, então não há risco, mas a mensagem não ajuda.
- **Confirmação no endereço público (06/12):** o pedido vazio também vai ao Identity-Service, que responde “Formato de e-mail ou política de palavra-passe violada”. A mensagem é genérica e usa português de Portugal (“palavra-passe”). Nenhum campo é destacado.
- **Confirmação no site oficial (10/12):** mesma mensagem, sem destacar campo ([print](evidencias/site-login-campos-vazios.jpg)).
- **Evidência:** caso LOG-03 em [`testes/login-identity.cjs`](testes/login-identity.cjs).
- **Sugestão:** validar e-mail e senha antes de enviar, com mensagem junto de cada campo.
- **Confirmação no site oficial (13/12):** mesma mensagem ([print](evidencias/site-13-12-login-campos-vazios.jpg)).

### F-11 — Opções repetidas na escolha de empresa e papel

- **Prioridade:** Média
- **Como reproduzir:** no endereço público, entrar com a conta de demonstração do administrador (`admin@agrobrasil.com.br`) e abrir a lista de empresa e papel.
- **Esperado:** cada opção da lista é única e dá para saber qual empresa está sendo escolhida.
- **Obtido:** a lista tem 9 opções, mas só 5 são diferentes. “AgroBrasil Armazéns e Silos S.A. — Administrador” aparece 4 vezes e “AgroBrasil Armazens e Silos SA — Administrador” aparece 2 vezes. Sem CNPJ ou outro identificador, o usuário não sabe qual escolher.
- **Causa raiz:** os vínculos repetidos vêm do cadastro de demonstração do Identity-Service; a tela do portal mostra só nome e papel, então não ajuda a diferenciar.
- **Sugestão:** limpar os vínculos repetidos no cadastro de demonstração e mostrar o CNPJ (ou parte do identificador) ao lado do nome da empresa.
- **13/12:** não apareceu. Comprador com Filial e Matriz, administrador com 3 papéis da Matriz, sem repetição ([print](evidencias/site-13-12-admin-escolha-contexto.jpg)). Se não voltar até a apresentação, pode ser encerrada.

### F-16 — Botões de zoom do mapa em inglês

- **Prioridade:** Baixa
- **Como reproduzir:** em `/fretes/entregas/FR-1084`, passar o mouse ou o foco no botão + do mapa.
- **Esperado:** texto em português (“Aproximar” e “Afastar”).
- **Obtido:** “Zoom in”.
- **Evidência:** [print](evidencias/aws-F-08-F-16-zoom-do-mapa.png); no site oficial em 10/12, os botões continuam “Zoom in” e “Zoom out”
- **Sugestão:** informar `zoomInTitle` e `zoomOutTitle` no controle de zoom do mapa.
- **Reteste 13/12:** o código continua sem `zoomInTitle` e `zoomOutTitle`. Sem entrega real no site para ver o mapa.

### F-21 — Arquivo solto e protótipo histórico alterado

- **Prioridade:** Baixa
- **Onde:** commit `48000cd`.
- **Obtido:** `pedidos-ajustes.patch` (243 linhas) foi commitado na raiz do repositório. O mesmo commit alterou `index.html`, `src/main.js` e `src/styles.css` da raiz, que o README descreve como protótipo histórico “intacto”, e removeu comentários explicativos de `projeto-final/api/*`.
- **Efeito:** não afeta o uso do portal; dificulta entender o repositório.
- **Sugestão:** remover o `.patch` e confirmar se a alteração do protótipo foi intencional.
- **Reteste 13/12:** o `.patch` continua na raiz em `d15b935`.

### F-23 — Identificadores técnicos na tela

- **Prioridade:** Baixa
- **Onde:** Pedidos, sino de notificações e Minha frota.
- **Obtido no site oficial:** status de demanda aparece como `ATIVA` (enum em maiúsculas) na Visão geral e na lista de Demandas; empresas aparecem como “…7f8dd09e (comprador 01a252e8-941f-…)”; a lista chama o pedido de “Pedido 8a47fd48” (fim do identificador), mas a notificação fala do “pedido 0ae0a84f-4d62-43de-9b48-71978a47fd48” (identificador completo), e o usuário não consegue ligar um ao outro; o tipo de veículo aparece como `CARRETA_GRANELEIRA`.
- **Causa:** a API de pedidos devolve só identificadores (o próprio portal avisa); o texto das notificações vem pronto do grupo 5.
- **Evidência:** [print](evidencias/site-sino-vendedor-notificacoes-reais.jpg), [print](evidencias/site-transportador-frota.jpg)
- **Sugestão:** usar o mesmo código curto do pedido nos dois lugares e mostrar o tipo do veículo com nome legível.
- **Reteste 13/12:** continua: status `ATIVA`/`CANCELADA` na Visão geral, UUID do pedido nas notificações do vendedor ([print](evidencias/site-13-12-vendedor-sino-uuid.jpg)), “(comprador 01a252e8-…)” em Pedidos e `CARRETA_GRANELEIRA` na frota ([print](evidencias/site-13-12-transportador-frota.jpg)).
- **Reteste 14/12:** continua: “Comprador: Empresa …7f8dd09e” na venda direta e a dica “Ex.: CARRETA_GRANELEIRA” no cadastro de veículo.

### F-24 — Tabela de cargas esconde Situação e Ação

- **Prioridade:** Média
- **Onde:** `/fretes/solicitacoes` (transportador), em 1280 px.
- **Obtido:** com o painel “Enviar cotação” ao lado, a tabela de cargas fica estreita e as colunas Situação e Ação (botão “Selecionar”) só aparecem rolando a tabela para o lado.
- **Efeito:** a transportadora pode não achar o botão para cotar.
- **Evidência:** [print](evidencias/site-transportador-solicitacoes.jpg)
- **Sugestão:** deixar a linha inteira clicável, ou empilhar o painel abaixo da tabela em larguras menores.
- **Reteste 13/12:** continua ([print](evidencias/site-13-12-transportador-solicitacoes-F24-F25.jpg)).

### F-25 — “Sua cotação venceu” é ambíguo

- **Prioridade:** Baixa
- **Onde:** `/fretes/solicitacoes`, coluna Situação.
- **Obtido:** a etiqueta “Sua cotação venceu” (verde) aparece numa carga em que o detalhe diz “O comprador escolheu a sua cotação”. “Venceu” também pode ser lido como “expirou”, e a coluna ao lado mostra o prazo “Cotar até”.
- **Evidência:** [print](evidencias/site-transportador-carga-selecionada.jpg)
- **Sugestão:** “Sua cotação foi escolhida”.
- **Reteste 13/12:** continua, nas duas cargas da transportadora.

### F-27 — Produtos que o Mercado não conhece

- **Prioridade:** Média
- **Onde:** seletor “Produto” da vitrine, que usa o catálogo do serviço de Produtos.
- **Como reproduzir:** como comprador, abrir Mercado e escolher “Batata-inglesa”.
- **Esperado:** aviso de que o produto ainda não tem ofertas no Mercado.
- **Obtido:** “Erro: Produto não encontrado.”, código para o suporte e “Tentar novamente”, que repete o erro. Acontece com 6 dos 27 produtos (Batata-inglesa, Ervilha congelada, Feijão carioca, Leite pasteurizado, Óleo de soja e Queijo minas frescal). Além disso, o menu Mercado abre sempre no primeiro produto do catálogo (“arroz branco”), que não tem oferta.
- **Evidência:** [produto não encontrado](evidencias/site-13-12-comprador-mercado-produto-nao-encontrado.jpg), [vitrine inicial vazia](evidencias/site-13-12-comprador-mercado-vitrine-vazia.jpg); caso N13-07.
- **Sugestão:** tratar o 404 como “sem ofertas no Mercado”, sem “Tentar novamente”; abrir o Mercado num produto com ofertas ou numa lista de produtos.
- **Reteste 14/12 (`3ff9f60`):** no site, o serviço de Mercado responde 200 para os 31 produtos do seletor, então o erro não aparece mais. O código da tela não mudou: com um 404, ainda mostra “Tentar novamente” (N13-07 falha). O menu Mercado continua abrindo em “arroz branco”, sem ofertas.

### F-28 — “Preço inicial” do leilão por unidade

- **Prioridade:** Média
- **Onde:** formação do leilão em `/mercado/negociacoes/{id}` (`pages.js`, linha 3005).
- **Obtido:** “Preço inicial R$ 4.500,00 / kg” num lote de 100 kg a R$ 45,00/kg. R$ 4.500,00 é o valor do lote; a tela da Negociação mostra o mesmo valor sem unidade, corretamente.
- **Evidência:** [print](evidencias/site-13-12-vendedor-mercado-leilao-nan-preco-por-kg.jpg); caso N13-06.
- **Sugestão:** tirar “/ kg” ou escrever “Preço inicial do lote”.
- **Reteste 14/12 (`3ff9f60`):** continua: “Preço inicial R$ 12.000,00 / kg” num lote de 80 kg a R$ 150,00/kg ([print](evidencias/site-14-12-formacao-leilao-F-28-continua.jpg)). A tela da Negociação (`/negociacoes/{id}`) mostra o valor sem unidade, corretamente.

### F-29 — Textos com erro

- **Prioridade:** Baixa
- **Obtido:** “1 transportadoras ativas” em `/fretes/ranking`; “Esta tela pertence ao perfil Comprador ou Fornecedor ou Administrador da empresa ou Suporte (somente leitura)” na tela de acesso restrito de Pedidos.
- **Sugestão:** concordar o plural com o número e listar os perfis com vírgulas (“Comprador, Fornecedor, Administrador da empresa ou Suporte”).
- **Reteste 14/12:** novo caso no resumo de Demandas abertas: “2 demanda(s) aberta(s), 200 kg no total”. Sugestão: “2 demandas abertas”.

### F-30 — README e testes do projeto desatualizados

- **Prioridade:** Baixa (não aparece para o usuário)
- **Obtido:** o README do `projeto-final` ainda diz “Produto demonstrativo… dados fictícios… Não há backend, autenticação…”, lista as rotas NG-2048, FR-1084 e PD-4578 e explica o E2E, tudo removido em `d15b935`. O `npm test` caiu de 109 para 63 testes; os que saíram cobriam Mercado, Negociação e Pedidos sobre o mock e não foram trocados por testes com respostas reais (a F-26 passou por esse buraco).
- **Sugestão:** atualizar o README e criar testes das telas com respostas reais.
- **Reteste 14/12:** o `npm test` subiu para 67 (testes novos de sessão e repasses). O README ganhou 2 linhas sobre a issue #38, mas a primeira linha ainda diz “Produto demonstrativo… dados fictícios… Não há backend”.

### F-31 — Categoria repetida no filtro

- **Prioridade:** Média
- **Onde:** função `opcoesCategoria` (`public/js/pages.js`, linhas 24 a 33), nos filtros de Produtos e Fornecimentos. Entrou no `169d07f` (PR #41), junto com a correção da F-22.
- **Como reproduzir:** no site oficial, abrir Produtos e o filtro Categoria; escolher o primeiro “Hortifrúti”.
- **Esperado:** cada categoria uma vez; “Hortifrúti” mostra os 4 produtos de hortifrúti.
- **Obtido:** o catálogo grava a mesma categoria de dois jeitos (`HORTIFRUTI` e `Hortifrúti`; `LATICINIOS` e `Laticínios`). O filtro separa pela grafia exata: “Hortifrúti” e “Laticínios” aparecem duas vezes. O primeiro “Hortifrúti” mostra só Batata-inglesa e Ervilha congelada; Banana-prata e Cebola amarela ficam na outra opção.
- **Evidência:** [print](evidencias/site-14-12-produtos-categoria-repetida.jpg); caso N14-02 em [`testes/novidades-14-12.cjs`](testes/novidades-14-12.cjs).
- **Sugestão:** agrupar e filtrar pelo rótulo (`catLabel`) ou normalizar a categoria antes de comparar. Avisar o grupo de Produtos das duas grafias no catálogo.

## Falhas corrigidas

| ID | Corrigido em | Verificado por |
|---|---|---|
| F-26 | `e161846` (PR #39, Hugo, 14/12): o Mercado lê `preco`, `definidaEm`, `iniciaEm` e `encerraEm` | N13-04 e N13-05 aprovados; no site, a vitrine mostra “R$ 150,00 / kg” e as datas aparecem. Evidência: [`evidencias/site-14-12-comprador-vitrine-preco-corrigido.jpg`](evidencias/site-14-12-comprador-vitrine-preco-corrigido.jpg), [`evidencias/site-14-12-mercado-negociacoes-datas-corrigidas.jpg`](evidencias/site-14-12-mercado-negociacoes-datas-corrigidas.jpg) |
| F-22 | `169d07f` (PR #41, Hugo, 14/12): filtro montado com as categorias dos itens | N14-01 aprovado; no site, Mercearia, Congelados e Subprodutos aparecem. A agregação pela grafia exata causa a F-31 |
| F-19 e F-12 | `d15b935` (Eduardo, 12/12): faixa de aviso removida junto com o modo demonstração | N13-02 aprovado; no site oficial em 13/12 nenhuma tela mostra a faixa. Evidência: [`evidencias/site-13-12-comprador-visao-geral.jpg`](evidencias/site-13-12-comprador-visao-geral.jpg) |
| F-15 | `628c1f9` (Eduardo, 10/12, 21:51): tela de “acesso restrito” com botão curto | N13-10 aprovado; no site, 13 telas sem rolagem lateral em 320 px. Evidência: [`evidencias/site-13-12-F-15-320-corrigida.jpg`](evidencias/site-13-12-F-15-320-corrigida.jpg) |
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

## Falhas encerradas sem correção

Falhas que deixaram de existir porque a tela ou o recurso foi removido em `d15b935` (12/12). A descrição completa continua nos registros anteriores no histórico do repositório.

| ID | Motivo |
|---|---|
| F-13 | A tela NG-2048, onde o selo aparecia cortado, foi removida. O estilo `.tag-highlight` continua na coluna “Destaques” das cotações de frete; conferir quando houver cotação com selo |
| F-14 | A função `sendErrorHtml`, que montava a frase com erro de concordância, foi removida com o modo demo |
| F-18 | O modo demo, o gancho `window.portalDemo` e o E2E do projeto foram removidos de vez. Do lado do QA, os roteiros que dependiam do gancho ficaram obsoletos; as novidades passaram a ser testadas com serviços simulados em `novidades-13-12.cjs` |
