# Registro de falhas — Frontend do Portal B2B (UX/UI)

Rodada de 29/11/2026, reteste de 06/12/2026 (commit `2273610`) e reteste de 07/12/2026 (commit `b0e76c0`) e teste manual na AWS em 08/12/2026 ([roteiro e resultados](teste-manual-aws-08-12.md)). Endereço avaliado: https://portal-b2b-ui-ux-public.vercel.app/. Responsável pela correção: grupo de UX/UI.

| ID | Prioridade | Falha | Critério ou caso | Situação |
|---|---|---|---|---|
| F-01 | Baixa | O endereço antigo do Vercel mostrava o protótipo | Publicação | Corrigida (verificada em 06/12) |
| F-02 | Alta | Critérios de Fornecimentos descreviam a versão antiga da tela | UX-FOR-01, 02, 05 | Corrigida em `df671f7` |
| F-03 | Média | O administrador da empresa não acessava Fornecimentos | IMP-05 | Corrigida em `df671f7` |
| F-04 | Média | Contraste insuficiente no texto do card selecionado | UX-GLB-10 | Corrigida em `df671f7` |
| F-05 | Média | Rolagem lateral na negociação em celular de 320 px | UX-GLB-11 | Corrigida em `df671f7` |
| F-06 | Baixa | Oferta com preço zero não aparecia como fora da vitrine | IMP-03 | Corrigida em `df671f7` |
| F-07 | Baixa | O mapa depende de um serviço de internet externo | Observação | **Aberta** |
| F-08 | Média | Mapa do rastreamento com botões que o leitor de tela não anuncia | UX-GLB-10, RTR-14 | **Aberta** (confirmada na AWS em 08/12) |
| F-09 | Baixa | Login com campos vazios mostra só “E-mail ou senha inválidos” | LOG-03 | **Aberta** (confirmada na AWS em 08/12) |
| F-10 | Média | Endereço público sem conta de teste | Publicação | Resolvida em 06/12 (contas de demonstração) |
| F-11 | Média | Opções repetidas na escolha de empresa e papel | VP-02 | **Aberta** (não apareceu na AWS em 08/12) |
| F-12 | Baixa | Faixa de aviso chama de fictícios os dados da entrega real | RTR-04 | **Aberta** (aparece na AWS) |
| F-13 | Média | Selo “Destaque ilustrativo” cortado na negociação | Visual | **Nova, aberta** |
| F-14 | Baixa | Erro de concordância na falha de envio da demanda | Texto | **Nova, aberta** |
| F-15 | Média | Rolagem lateral em 320 px na tela de troca de perfil | UX-GLB-11 | **Nova, aberta** |
| F-16 | Baixa | Botões de zoom do mapa em inglês | Idioma | **Nova, aberta** |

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
- **Sugestão:** nas telas de entrega real, trocar o texto da faixa para separar o que é real do que é demonstração.

### F-13 — Selo “Destaque ilustrativo” cortado na negociação

- **Prioridade:** Média
- **Como reproduzir:** como comprador, abrir `/negociacoes/NG-2048` e olhar o primeiro cartão de proposta.
- **Esperado:** o texto do selo inteiro dentro do fundo verde.
- **Obtido:** o selo fica oval e parte das letras sai do fundo, ficando ilegível.
- **Evidência:** [print](evidencias/aws-F-13-selo-cortado.png)
- **Sugestão:** diminuir o arredondamento de `.tag-highlight` no `app.css`.

### F-14 — Erro de concordância na falha de envio

- **Prioridade:** Baixa
- **Como reproduzir:** marcar “Falha de envio” nos controles do demo e publicar uma demanda.
- **Esperado:** “A publicação da demanda não foi concluída”.
- **Obtido:** “não foi concluído”.
- **Evidência:** [print](evidencias/aws-F-14-falha-de-envio.png)
- **Sugestão:** a frase é montada em `sendErrorHtml` (`core.js`); usar um texto que não dependa do gênero, como “Não foi possível concluir: …”.

### F-15 — Rolagem lateral em 320 px na tela de troca de perfil

- **Prioridade:** Média
- **Como reproduzir:** em largura 320, como comprador, abrir Fornecimentos.
- **Esperado:** a página cabe na largura da tela.
- **Obtido:** o botão “Ir para a tela inicial do perfil Comprador” passa da borda e a página arrasta para o lado.
- **Evidência:** [print](evidencias/aws-F-15-320-rolagem-lateral.png)
- **Sugestão:** permitir que o texto do botão quebre em duas linhas.

### F-16 — Botões de zoom do mapa em inglês

- **Prioridade:** Baixa
- **Como reproduzir:** em `/fretes/entregas/FR-1084`, passar o mouse ou o foco no botão + do mapa.
- **Esperado:** texto em português (“Aproximar” e “Afastar”).
- **Obtido:** “Zoom in”.
- **Evidência:** [print](evidencias/aws-F-08-F-16-zoom-do-mapa.png)
- **Sugestão:** informar `zoomInTitle` e `zoomOutTitle` no controle de zoom do mapa.

## Falhas corrigidas

| ID | Corrigido em | Verificado por |
|---|---|---|
| F-10 | Contas de demonstração do Identity-Service (comprador, fornecedor, transportador e administrador da AgroBrasil) | Login real no Vercel com Fornecedor, Comprador e Administrador; casos VP-01 a VP-10 no relatório. Sugestão: indicar no README qual conta usar |
| F-01 | Retirada do ar do endereço antigo (verificada em 06/12) | `https://portal-b2b-ui-ux.vercel.app/` responde 404 e não mostra mais o protótipo |
| F-02 | `df671f7` (30/11): critérios UX-FOR-01, 02 e 05 revisados no README do `projeto-final` | `checagem-fornecimentos.cjs`: UX-FOR-01 a 08 com nota 1 |
| F-03 | `df671f7` (30/11) | IMP-05 e LOG-05 aprovados. Evidência: [`evidencias/reteste-F-03-administrador-em-fornecimentos.png`](evidencias/reteste-F-03-administrador-em-fornecimentos.png) |
| F-04 | `df671f7` (30/11) | Contraste medido de 6,63:1 (antes 4,36:1). Evidência: [`evidencias/reteste-F-04-contraste-corrigido.png`](evidencias/reteste-F-04-contraste-corrigido.png) |
| F-05 | `df671f7` (30/11) | UX-GLB-11 sem falhas; largura da página igual à da tela em 320 px. Evidência: [`evidencias/reteste-F-05-negociacao-320px-sem-rolagem.png`](evidencias/reteste-F-05-negociacao-320px-sem-rolagem.png) |
| F-06 | `df671f7` (30/11) | IMP-03 e UX-FOR-02/B aprovados: KPI “Ofertas sem preço” e marca “Fora da vitrine”. Evidência: [`evidencias/reteste-F-06-oferta-preco-zero-fora-da-vitrine.png`](evidencias/reteste-F-06-oferta-preco-zero-fora-da-vitrine.png) |

As capturas `evidencias/F-0X-*.png` (sem o prefixo `reteste-`) mostram as falhas como estavam em 29/11.
