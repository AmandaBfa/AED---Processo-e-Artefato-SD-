# Status Report — Testes do Frontend (Portal B2B UX/UI)

**Grupo:** Testes / QA · **Entrega testada:** frontend do Portal B2B (grupo de UX/UI) · **Reteste:** 10/12/2026, sobre os commits `48000cd`, `86477f0` e `89ee896`, com `080ffc7` como comparação · **Teste manual no site oficial:** 10/12/2026 · **Rodadas anteriores:** 29/11, 06/12, 07/12 (commit `b0e76c0`) e teste manual na AWS em 08/12

**Responsável pela auditoria:** Lavínia Maria Moreira Silva

**Endereço avaliado:** https://portal-b2b.printf-pedro.com.br (site oficial, publica o commit `89ee896`, com todos os repasses ligados: Identity, Logística, Demandas, Pedidos, Produtos e Fornecimentos)

Versão em PDF: [`status-report-testes-frontend.pdf`](status-report-testes-frontend.pdf) · Análise dos commits: [`analise-commits-10-12.md`](analise-commits-10-12.md) · Teste no site oficial: [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md)

## 1. Resumo

| Item | Status | Situação |
|---|---|---|
| **Status geral** | 🟡 AMARELO | O site oficial funciona com as quatro contas, e quase todo o portal já usa dados reais (só Mercado e Negociações continuam fictícios). Continuam: faixa de aviso que diz que nada é real (F-19) e defeitos visuais de média prioridade. Os testes automáticos estão travados (F-18), mas isso não afeta o site |
| Qualidade do produto | ⚪ NÃO MEDIDA | Os roteiros dos 66 critérios dependem de um gancho de teste que saiu em `48000cd` (F-18, baixa: não afeta o site). Última medição: 99,2% em 07/12; nesta rodada, a avaliação foi manual no site oficial |
| Teste manual no site oficial | 🟡 AMARELO | 30 passos com as 4 contas: 16 OK, 5 OK com observação, 6 falharam (F-09, F-13, F-15, F-16, F-19 e F-22) e 3 mostraram telas ainda fictícias; as falhas simuladas não puderam ser testadas (F-18). Transportadora testada pela primeira vez no ambiente publicado. No reteste das 20h (`89ee896`), mais 5 passos: Visão geral, Demandas e Nova demanda já reais |
| Dados fictícios | 🟡 AMARELO | 8 áreas reais (Visão geral, Produtos, Fornecimentos, Demandas, Pedidos, Fretes, Frota e sino); 2 fictícias (Mercado e Negociações), além das rotas históricas |
| Novidades de 10/12 | 🟡 AMARELO | Casos N10: 3 de 5 em `89ee896`. O sino voltou em `86477f0` (F-17 corrigida) e a Nova demanda passou a usar o serviço real em `89ee896` (F-20 corrigida) |
| Rastreamento e repasses (06 e 07/12) | 🟢 VERDE | 22 de 23, o mesmo resultado de 07/12. No site, as entregas carregam: o erro 500 da Logística de 08/12 não se repetiu |
| Login | 🟢 VERDE | No site: as 4 contas entram, “Sair” e “voltar” protegidos, `next` funciona. Automatizado: 8 de 10 (LOG-04 e LOG-10 procuram o seletor de perfil, que saiu) |
| Regras novas do professor | ⚪ NÃO MEDIDA | Os 6 casos automáticos dependem do gancho removido (F-18); em `080ffc7` passavam 6 de 6. No site oficial, o administrador da empresa cadastra e altera ofertas, e os indicadores separam ofertas zeradas e sem preço |

**Pendências para a apresentação:** faixa de aviso (F-12 e F-19), Mercado e Negociações ainda fictícios, filtro de categoria (F-22), tabela de cargas da transportadora (F-24), textos técnicos e ambíguos (F-23 e F-25) e as pendências anteriores: acessibilidade e idioma do mapa, mapa dependente de internet externa, login com campos vazios, selo cortado, concordância e rolagem em 320 px.

**Pendências internas dos testes (baixa urgência):** gancho de testes removido (F-18) e revisão dos critérios de Fornecimentos às validações novas.

## 2. Indicadores

| Conformidade | Passos no site oficial | Contas testadas | Falhas novas em 10/12 | Pendências abertas |
|:---:|:---:|:---:|:---:|:---:|
| **não medida** (última: 99,2%) | **21 de 30** OK ou OK com observação | **4 de 4** | **9** (F-17 a F-25; F-17 e F-20 já corrigidas) | **16** |

| Roteiro | `080ffc7` | `48000cd` | `86477f0` | `89ee896` (site oficial) |
|---|:---:|:---:|:---:|:---:|
| Testes do próprio projeto (`npm test`) | 104 de 104 | 104 de 104 | 107 de 107 | 109 de 109 |
| Regras novas do professor (`npm run complementares`) | 6 de 6 | **0 de 6** | **0 de 6** | não reexecutado (mesma causa) |
| Fornecimentos (`npm run fornecimentos`) | 16 de 16 | **não executa** | **não executa** | não reexecutado (mesma causa) |
| Login (`npm run login`) | 10 de 10 | 8 de 10 | 8 de 10 | não reexecutado |
| Rastreamento e repasses (`npm run novidades`) | — | 22 de 23 | 22 de 23 | não reexecutado |
| Novidades de 10/12 (`npm run novidades-10-12`) | 2 de 5 | 1 de 5 | 2 de 5 | 3 de 5 |
| 66 critérios (`instrumentos-r5-ajustados/`) | — | **não executa** | **não executa** (os 12 blocos GLOBAL param em 30 s) | não reexecutado (mesma causa) |

O `89ee896` não devolveu o `window.portalDemo`, então os roteiros que dependem dele não foram rodados de novo. Em `48000cd` e `86477f0`, os erros são todos do mesmo tipo: o roteiro espera `window.portalDemo` ou `#perfil-select` por 30 s e desiste. Na mesma máquina e com os mesmos roteiros, a versão `080ffc7` passa. O problema não é do ambiente de teste.

### Última medição dos 66 critérios (07/12)

| Conformidade | Critérios avaliados | Com nota máxima | Críticos reprovados |
|:---:|:---:|:---:|:---:|
| **99,2%** (meta 85%) | **66** | **65** | **0** |

![Conformidade por área](evidencias/grafico-conformidade-por-area.png)

| Área | 29/11 | 06/12 e 07/12 |
|---|---|---|
| Visão geral, Demanda, Negociação, Pedido, Fretes, Rastreamento | 100% | 100% |
| Fornecimentos | 68,8% | **100%** |
| Global (navegação, acessibilidade, layout) | 91,7% | **95,8%** |

O único critério abaixo de 1 é o UX-GLB-10 (nota 0,5): o mapa do rastreamento tem botões que o leitor de tela não anuncia (F-08). O resultado de cada critério está em [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv), que continua sendo a de 07/12. Com as validações novas de `86477f0`, os critérios UX-FOR-05 e UX-FOR-06 precisam ser revistos antes da próxima medição.

## 3. Evolução desde a rodada anterior

| Indicador | 29/11 | 06/12 | 07/12 | 10/12 |
|---|---|---|---|---|
| Conformidade | 94,7% | 99,2% | 99,2% | não medida |
| Critérios com nota máxima | 61 de 66 | 65 de 66 | 65 de 66 | não medido |
| Regras novas atendidas | 2 de 4 | 4 de 4 | 4 de 4 | não verificável automaticamente |
| Testes de login | — | 10 de 10 | 10 de 10 | 8 de 10 (automatizado); 4 de 4 contas no site |
| Áreas com dados reais | 0 | 0 | 1 (Entregas) | 8 (Visão geral, Produtos, Fornecimentos, Demandas, Pedidos, Fretes, Frota e sino) |
| Falhas abertas | 7 | 4 | 5 (1 nova: F-12) | 16 (7 novas abertas: F-18, F-19 e F-21 a F-25) |

## 4. Como os testes foram feitos

1. **Critérios.** Os 66 critérios de aceitação do produto, cada um com uma parte principal (A) e uma complementar (B). 13 são críticos. Para UX-FOR-01, 02 e 05 vale a revisão publicada pelo grupo de UX/UI no README do `projeto-final`, que adapta os critérios à API de fornecimentos.
2. **Automação.** Cada critério virou um roteiro executado num navegador real, que clica, preenche e confere o resultado como um usuário faria.
3. **Cobertura.** Quatro tamanhos de tela (computador, tablet, celular e 320 px), uso por teclado, falhas e atrasos simulados e verificação automática de acessibilidade (WCAG).
4. **Nota.** 1 quando A e B passam; 0,5 quando só A passa; 0 quando A falha. Um crítico com nota 0 reprova o produto.
5. **Causa raiz.** Cada reprovação foi investigada para separar defeito do produto, problema do teste e requisito desatualizado.
6. **Casos complementares.** 8 casos para as regras de negócio atualizadas pelo professor, 10 para o login, 23 para as novidades de 06 e 07/12 e 5 para as de 10/12.
7. **Endereço público.** Em 06/12, os arquivos publicados no Vercel foram comparados com o repositório: eram idênticos. O login foi testado de duas formas: localmente, com um Identity-Service simulado (casos LOG), e no próprio Vercel, com as contas de demonstração do Identity-Service (casos VP). A senha foi digitada pelo testador; ela não aparece em nenhum documento.
8. **Comparação de versões (10/12).** Cada roteiro rodou em três versões: `080ffc7`, `48000cd` e `86477f0`. Assim se separa o que é defeito novo do produto do que é problema do ambiente de teste.
9. **Site oficial (10/12).** Os arquivos servidos por https://portal-b2b.printf-pedro.com.br foram comparados com o `86477f0` (SHA-256 idêntico); às 20h, o `app.js` servido já tinha o código do `89ee896`. O teste manual percorreu as telas com as quatro contas, olhando as chamadas de rede de cada tela para separar dados reais de fictícios. Nenhum dado foi gravado nos serviços: os formulários foram testados só com envio vazio.

## 5. Novidades de 10/12

| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| PR #23 (`4176636` a `5f8b5e1`) | Fretes do grupo 5: solicitações e cotação da transportadora, comparação e escolha do frete, sino de notificações, link do pedido para a entrega, ocorrências e PDFs no rastreio, ranking e frota | Sim: N10-01 e passos 8, 18, 23 a 25 do site |
| PR #25 (`e061e11`, `64e4cb8`) | Primeiro acesso troca a senha temporária; política com letras acentuadas | Sim: precisa de casos novos (as contas de teste não têm senha temporária) |
| PR #26 (`4600f1d`, `430e8d3`) | Login no servidor (302 para `/login`) e fim do fallback para o modo demo | Sim: LOG-01 a LOG-09 e passos 1 a 6 e 30 do site |
| PR #28 (`192feaa`) | Pedidos no pedidos-service real | Sim: passos 15 a 17 e 22 do site |
| PR #29 (`a6a8bcf`) | Transportadoras no próprio endereço e frota paginada | Sim: passos 23 a 25 do site |
| `48000cd` (Eduardo) | Remove o seletor de perfil e o painel “Controles do demo”; apaga junto o sino | Sim: N10-02 e N10-05; causa F-17 e F-18 |
| `86477f0` (Eduardo) | Devolve o sino; tela nova de Produtos e Fornecimentos com os serviços reais (issue #30); validações novas | Sim: N10-01 e passos 11, 12 e 19 a 21 do site; F-17 corrigida |
| `abe07ab` (Eduardo) | Sem `IDENTITY_BASE_URL`, o servidor usa o Identity da AWS por padrão | Sem efeito nas telas |
| `89ee896` (Eduardo) | Demandas (lista, detalhe, cancelar e Nova demanda) e Visão geral nas APIs reais (issue #31) | Sim: N10-04 e passos 31 a 35 do site; F-20 corrigida |

Detalhes de cada commit em [`analise-commits-10-12.md`](analise-commits-10-12.md). Os casos N10 rodam localmente, com Identity-Service e Logística simulados ([`testes/novidades-10-12.cjs`](testes/novidades-10-12.cjs)).

| Caso | O que verifica | `080ffc7` | `48000cd` | `86477f0` | `89ee896` |
|---|---|---|---|---|---|
| N10-01 | Sino de notificações reais visível para o comprador, com contador de não lidas | Passou | **Falhou (F-17)** | Passou | Passou |
| N10-02 | Com login real, cabeçalho sem seletor de perfil e sem “Controles do demo” | Falhou | Passou | Passou | Passou |
| N10-03 | Faixa de aviso coerente com a tela de Entregas, que lê o grupo 5 | **Falhou (F-12)** | **Falhou (F-19)** | **Falhou (F-19)** | **Falhou (F-19)** |
| N10-04 | Nova demanda publica pelo repasse `/api/demandas` (inspeção de código) | **Falhou (F-20)** | **Falhou (F-20)** | **Falhou (F-20)** | Passou |
| N10-05 | Gancho de automação `window.portalDemo` disponível para os roteiros | Passou | **Falhou (F-18)** | **Falhou (F-18)** | **Falhou (F-18)** |

<div class="bloco">
<p><b>F-17: o sino de notificações sumiu</b></p>
<table class="prints"><tr><td width="100%"><b>Antes (`080ffc7`)</b><br><img src="evidencias/F-17-sino-antes-080ffc7.png" alt="F-17 antes: sino com 2 notificações" width="100%"></td></tr>
<tr><td><b>Depois (`48000cd`)</b><br><img src="evidencias/F-17-sino-depois-48000cd.png" alt="F-17 depois: sem o sino" width="100%"></td></tr></table>
<p><i>Antes, o sino mostrava 2 notificações não lidas do módulo de Logística. Depois do último commit, saíram o seletor e os controles do demo (esperado), mas também o sino (não esperado).</i></p>
</div>

## 6. Dados fictícios por tela

Confirmado no site oficial em 10/12, com todos os repasses ligados, olhando as chamadas de rede de cada tela. Situação depois do `89ee896` (reteste das 20h).

| Tela | Dados | Real? |
|---|---|---|
| Visão geral | Demandas, Pedidos e Logística (até `86477f0`: fixture de abril/2025) | **Sim** |
| Produtos | Serviço de Produtos (18 produtos) | **Sim** |
| Fornecimentos | Serviço de Fornecimentos (7 ofertas), com “Dados reais do serviço de Fornecimentos” | **Sim** |
| Demandas e Nova demanda | Serviço de Demandas (até `86477f0`: memória da aba, F-20) | **Sim** |
| Mercado | Mock, sem chamada de API | Não |
| Negociações | Mock, sem chamada de API (negociações de 20/11/2026) | Não |
| Pedidos | Serviço de Pedidos (5 pedidos para o vendedor) | **Sim** |
| Entregas, cotações, ranking, solicitações de frete e frota | Módulos do grupo 5 | **Sim** |
| Sino de notificações | Módulo de Logística (3 notificações do vendedor) | **Sim** |
| NG-2048, FR-1084 e PD-4578 | Fixtures (rotas históricas) | Não |

O link da negociação no detalhe de um pedido real leva para a lista de pedidos filtrada (`/pedidos?negociacaoId=…`), e não para uma negociação fictícia. A mistura de dados temida em 10/12 de manhã não acontece.

## 7. Login

| Caso | O que verifica | 07/12 | 10/12 (`86477f0`) |
|---|---|---|---|
| LOG-01 | Sem sessão, só a tela de acesso aparece, com labels e foco no e-mail | Passou | Passou |
| LOG-02 | Senha errada mostra mensagem e permite tentar de novo | Passou | Passou |
| LOG-03 | Campos vazios não entram no portal | Passou, com observação (F-09) | Passou, com observação (F-09) |
| LOG-04 | Conta com um papel entra no perfil certo; perfil travado, botão Sair, sessão protegida | Passou | **Erro no roteiro**: procura o seletor de perfil, que saiu |
| LOG-05 | Conta com vários vínculos escolhe empresa e papel; administrador acessa Fornecimentos | Passou | Passou |
| LOG-06 | Papel sem tela no portal é recusado com mensagem clara | Passou | Passou |
| LOG-07 | Sair encerra a sessão | Passou | Passou |
| LOG-08 | Sessão continua ao recarregar a página | Passou | Passou |
| LOG-09 | Identity-Service fora do ar mostra aviso | Passou | Passou |
| LOG-10 | Sem login configurado, o portal segue em modo demonstração | Passou | **Erro no roteiro**: procura o seletor de perfil, que saiu |

LOG-04 e LOG-10 precisam ser adaptados à tela sem seletor. No site oficial, o comportamento que o LOG-04 verifica foi conferido à mão: o vendedor e o transportador entram direto no seu papel, sem escolha, com o botão Sair.

<div class="bloco">
<p><b>Prints do login</b></p>
<table class="prints"><tr><td width="50%"><b>Tela de acesso (LOG-01)</b><br><img src="evidencias/reteste-login-tela-de-acesso.png" alt="Prints do login Tela de acesso (LOG-01)" width="100%"></td><td width="50%"><b>Administrador em Fornecimentos (LOG-05)</b><br><img src="evidencias/reteste-login-administrador-fornecimentos.png" alt="Prints do login Administrador em Fornecimentos (LOG-05)" width="100%"></td></tr></table>
<p><i>Reteste de 06/12, com Identity-Service simulado.</i></p>
</div>

## 8. Validação no endereço público com login

Feita em 06/12, sobre a versão `2273610`, e não repetida em 07/12. Endereço https://portal-b2b-ui-ux-public.vercel.app/, entrando com as contas de demonstração do Identity-Service.

| Caso | O que verifica | Resultado |
|---|---|---|
| VP-01 | Sem sessão, o endereço abre só na tela de acesso | Passou |
| VP-02 | Conta com vários vínculos escolhe empresa e papel | Passou, com observação (F-11) |
| VP-03 | Fornecedor: perfil travado, botão Sair, sessão protegida (o navegador não expõe o token) | Passou |
| VP-04 | Fornecedor: oferta com preço zero aparece como “Fora da vitrine” e entra no KPI “Ofertas sem preço” | Passou |
| VP-05 | Fornecedor: telas de outros papéis bloqueadas com mensagem orientando a sair e entrar com outro contexto | Passou |
| VP-06 | Comprador: painel, nova demanda (rascunho não publica), negociação, pedidos e rastreamento com mapa | Passou, com observação (F-08 confirmada) |
| VP-07 | Administrador: “Fornecimentos da empresa”, novo fornecimento e alteração para preço zero; Pedidos só para visualização | Passou |
| VP-08 | Recarregar a página mantém a sessão | Passou |
| VP-09 | Sair encerra a sessão e volta à tela de acesso | Passou |
| VP-10 | Entrar com campos vazios | Passou, com observação (F-09) |
| VP-11 | Transportadora: solicitações, cotação e rastreamento | Não executado no Vercel (aprovado localmente) |

Observação: ao recarregar a página, os dados de demonstração voltam ao estado inicial. É o comportamento esperado do protótipo, que guarda os dados só na memória da página.

## 9. Novidades de 06 e 07/12

| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| `5fce950` | Publicação do frontend na AWS com Nginx | Substituído pelo `2135635` |
| `8352bb4` | Rastreamento real com a API de Logística (grupo 5): telas `/fretes/entregas` e `/fretes/entregas/{id}` | Sim: casos RTR |
| `2135635` | Na AWS, o servidor Node substitui o Nginx; endereços de saúde, endereço malformado e segredo de sessão obrigatório | Sim: casos SRV |
| `3c5faf7` | Repasse autenticado `/api/demandas` para o serviço de Demandas (sem tela nova) | Sim: casos RPD |

Os casos rodam localmente, com Identity-Service, Logística e Demandas simulados ([`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs)). Nesta rodada automática, a integração com os serviços reais não foi testada; o teste manual na AWS está na seção 10. Os testes do próprio projeto de UX/UI (`npm test`) passavam: 83 de 83.

**Reexecução em 10/12, sobre `48000cd` e `86477f0`:** 22 de 23 nas duas, o mesmo resultado (RTR-14 continua falhando pela F-08).

| Caso | O que verifica | Resultado |
|---|---|---|
| RTR-01 | Sem a API de Logística, o menu Fretes segue levando à entrega simulada FR-1084 | Passou |
| RTR-02 | Com a API, o menu Fretes abre a lista de entregas | Passou |
| RTR-03 | Lista sem entregas mostra estado vazio | Passou |
| RTR-04 | Detalhe mostra status, progresso, eventos, mapa, carga e motorista | Passou, com observação (F-12) |
| RTR-05 | Só a entrega concluída mostra 100%, e a consulta para | Passou |
| RTR-06 | Consulta a cada 5 s, ou 2 s com o relógio acelerado | Passou |
| RTR-07 | API caindo no meio: mantém a última leitura, avisa e se recupera | Passou |
| RTR-08 | Falha na primeira leitura mostra erro e permite tentar de novo | Passou |
| RTR-09 | Entrega inexistente mostra mensagem própria | Passou |
| RTR-10 | Token fora do navegador; só leitura e só as rotas previstas | Passou |
| RTR-11 | Fornecedor não vê as entregas do Comprador | Passou |
| RTR-12 | Lista e detalhe sem rolagem lateral em 320 px | Passou |
| RTR-13 | Lista de entregas sem violações de acessibilidade | Passou |
| RTR-14 | Detalhe da entrega sem violações de acessibilidade | **Falhou (F-08)** |
| RPD-01 | Sem sessão, o repasse responde 401 | Passou |
| RPD-02 | Listagem repassa só `page`, `size` e `sort` | Passou |
| RPD-03 | Criação devolve 201 com o endereço do próprio portal | Passou |
| RPD-04 | Consulta e exclusão por identificador | Passou |
| RPD-05 | Métodos e caminhos fora da lista não chegam ao serviço | Passou |
| RPD-06 | Corpo acima de 8 KB é recusado | Passou |
| SRV-01 | Endereços de saúde respondem 200 | Passou |
| SRV-02 | Endereço malformado responde 400 e o servidor continua no ar | Passou |
| SRV-03 | Em produção, sem segredo de sessão o login é recusado | Passou |

### Prints das novidades

Capturados em 07/12 com o frontend rodando localmente (commit `b0e76c0`) e serviços simulados. O fundo do mapa aparece em branco porque o ambiente de teste não tem internet.

<div class="bloco">
<p><b>RTR-02: lista de entregas</b></p>
<p align="center"><img src="evidencias/print-RTR-02.png" alt="RTR-02: lista de entregas" width="80%"></p>
<p><i>O menu Fretes abre a lista com rota, status e progresso.</i></p>
</div>
<div class="bloco">
<p><b>RTR-04: acompanhamento da entrega</b></p>
<p align="center"><img src="evidencias/print-RTR-04.png" alt="RTR-04: acompanhamento da entrega" width="80%"></p>
<p><i>Status, progresso, eventos e mapa da viagem.</i></p>
</div>
<div class="bloco">
<p><b>RTR-07: API fora do ar no meio do acompanhamento</b></p>
<p align="center"><img src="evidencias/print-RTR-07.png" alt="RTR-07: API fora do ar no meio do acompanhamento" width="80%"></p>
<p><i>A tela avisa a falha e mantém a última leitura.</i></p>
</div>

## 10. Teste manual no site oficial (10/12)

Feito no navegador do app Claude, com as quatro contas, sobre o `86477f0` (passos 1 a 30) e, no reteste das 20h, sobre o `89ee896` com a conta de comprador (passos 31 a 35). Roteiro completo, com os 35 passos e as evidências, em [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md).

| Área | Resultado |
|---|---|
| Login, contexto, sessão, Sair e `next` | Passou, com observação (F-09) |
| Cabeçalho e sino | Passou (F-17 corrigida) |
| Visão geral, Demandas e Nova demanda (reteste das 20h, `89ee896`) | Passou: dados reais e formulário vazio barrado (F-20 corrigida) |
| Faixa de aviso | <strong>Falhou (F-19)</strong> |
| Produtos e Fornecimentos (vendedor e administrador) | Passou, com observação (F-22) |
| Pedidos (comprador, vendedor e administrador) | Passou, com observação (F-23) |
| Fretes do comprador (entregas, cotações e ranking) | Passou. O erro 500 da Logística de 08/12 não se repetiu |
| Transportadora (solicitações, carga e frota) | Passou, com observação (F-23, F-24 e F-25). Primeira vez no ambiente publicado |
| Formulários vazios (novo fornecimento e novo motorista) | Passou: mensagens por campo e nada enviado |
| Negociação NG-2048 e mapa de FR-1084 | <strong>Falhou (F-13 e F-16)</strong> |
| Celular em 320 px | <strong>Falhou (F-15)</strong> na tela de troca de perfil; Produtos sem rolagem |
| Falhas simuladas | Não executável (F-18) |

<div class="bloco">
<p><b>Transportadora: cargas reais no site oficial</b></p>
<p align="center"><img src="evidencias/site-transportador-solicitacoes.jpg" alt="Solicitações de frete com carga real" width="90%"></p>
<p><i>A tela avisa que a cotação enviada é real, logo abaixo da faixa que diz “Nenhuma transação, envio”. As colunas Situação e Ação ficam escondidas na rolagem da tabela (F-24).</i></p>
</div>
<div class="bloco">
<p><b>Vendedor: notificações reais no sino</b></p>
<p align="center"><img src="evidencias/site-sino-vendedor-notificacoes-reais.jpg" alt="Sino com notificações reais" width="90%"></p>
<p><i>As notificações citam o pedido pelo identificador completo, que não bate com o código curto da lista de pedidos (F-23).</i></p>
</div>

## 11. Teste manual na AWS (08/12)

Mantido como registro. Em 10/12 o teste manual foi refeito no site oficial (seção 10). Os passos de erros simulados abaixo não podem mais ser refeitos, porque o painel “Controles do demo” saiu da tela (F-18).

Feito no Edge, com as contas de comprador e administrador. Roteiro completo, com os 28 passos e as evidências, em [`teste-manual-aws-08-12.md`](teste-manual-aws-08-12.md).

| Área | Resultado |
|---|---|
| Login, sessão e navegação | Passou, com observação (F-09) |
| Formulários de demanda, negociação, pedido e ocorrência | Passou, com observação (F-13) |
| Erros simulados (leitura, listas vazias, envio, mapa) | Passou, com observação (F-14) |
| Celular em 320 px | <strong>Falhou (F-15)</strong> |
| Tablet em 768 px e teclado | Passou, com observação (F-08) |
| Fornecimentos com o administrador | Passou |
| Fornecimentos com o vendedor | Não executado: senha da conta com problema |
| Transportadora | Não executado: sem conta com o papel |
| Entregas reais (Logística) | <strong>Falhou na integração: o serviço respondeu 500</strong>; a tela tratou o erro |

<div class="bloco">
<p><b>F-13: selo cortado</b></p>
<p align="center"><img src="evidencias/aws-F-13-selo-cortado.png" alt="F-13: selo cortado" width="90%"></p>
</div>
<div class="bloco">
<p><b>F-14: erro de concordância</b></p>
<p align="center"><img src="evidencias/aws-F-14-falha-de-envio.png" alt="F-14: erro de concordância" width="80%"></p>
</div>
<div class="bloco">
<p><b>F-15: rolagem lateral em 320 px</b></p>
<p align="center"><img src="evidencias/aws-F-15-320-rolagem-lateral.png" alt="F-15: rolagem lateral em 320 px" width="55%"></p>
</div>
<div class="bloco">
<p><b>F-08 e F-16: foco dentro do mapa e zoom em inglês</b></p>
<p align="center"><img src="evidencias/aws-F-08-F-16-zoom-do-mapa.png" alt="F-08 e F-16" width="80%"></p>
</div>
<div class="bloco">
<p><b>Entregas reais na AWS (F-12 e erro da Logística)</b></p>
<p align="center"><img src="evidencias/aws-fretes-erro-logistica.png" alt="Erro da Logística na AWS" width="100%"></p>
</div>

## 12. Regras novas do professor

| Regra | Resultado |
|---|---|
| O administrador da empresa cadastra e altera ofertas | Atendida: lista “Fornecimentos da empresa” com Novo fornecimento e Alterar |
| Oferta com preço zero sai da vitrine | Atendida: KPI “Ofertas sem preço” e marca “Fora da vitrine” na tabela; vitrine do Mercado não mostra a oferta |
| Qualquer empresa altera ou exclui produto do catálogo | Sem impacto: o frontend não tem tela de produtos |
| Datas dos eventos com milissegundos | Sem impacto: o frontend não lê eventos |

**Reexecução em 10/12:** em `080ffc7`, os 6 casos executáveis passaram de novo. Em `48000cd` e `86477f0`, os 6 dão erro de execução porque o roteiro espera `window.portalDemo` (F-18). No site oficial, o administrador da empresa abre “Fornecimentos da empresa” com Novo fornecimento e Alterar, e a vitrine conta à parte as ofertas zeradas e sem preço. O `86477f0` mudou as validações de Fornecimentos (quantidade inteira, 0 aceito no cadastro), então os casos IMP e UX-FOR precisam ser revistos quando voltarem a rodar.

## 13. Situação das falhas

| ID | Falha | Situação |
|---|---|---|
| F-01 | Endereço antigo mostrava o protótipo | Corrigida |
| F-02 | Critérios de Fornecimentos desatualizados | Corrigida |
| F-03 | Administrador sem acesso a Fornecimentos | Corrigida |
| F-04 | Contraste insuficiente no card selecionado | Corrigida |
| F-05 | Rolagem lateral em celular de 320 px | Corrigida |
| F-06 | Oferta com preço zero sem aviso | Corrigida |
| F-07 | Mapa depende de internet externa | Aberta |
| F-08 | Mapa com botões que o leitor de tela não anuncia | Aberta (RTR-14 falhou de novo) |
| F-09 | Login com campos vazios mostra mensagem genérica | Aberta (confirmada no site oficial) |
| F-10 | Endereço público sem conta de teste | Corrigida |
| F-11 | Opções repetidas na escolha de empresa e papel | Aberta (não apareceu no site oficial) |
| F-12 | Faixa de “dados fictícios” na entrega real | Aberta, agravada pela F-19 |
| F-13 | Selo “Destaque ilustrativo” cortado | Aberta (confirmada no site oficial) |
| F-14 | Erro de concordância na falha de envio | Aberta (não pode mais ser provocada pela tela) |
| F-15 | Rolagem lateral em 320 px na tela de troca de perfil | Aberta (confirmada no site oficial) |
| F-16 | Zoom do mapa em inglês | Aberta (confirmada no site oficial) |
| F-17 | Sino de notificações reais apagado | **Corrigida em `86477f0`** |
| F-18 | Sem `window.portalDemo` e o seletor de perfil, o E2E do projeto e os nossos roteiros não rodam | Nova, baixa (só afeta os testes) |
| F-19 | Faixa diz “Nenhuma transação, envio” em telas que gravam nos serviços reais | **Nova, média** |
| F-20 | Nova demanda não usa o repasse ao demanda-service | **Corrigida em `89ee896`** |
| F-21 | Arquivo `pedidos-ajustes.patch` solto na raiz e protótipo histórico alterado | **Nova, baixa** |
| F-22 | Filtro de categoria sem as categorias reais do catálogo | **Nova, média** |
| F-23 | Identificadores técnicos na tela | **Nova, baixa** |
| F-24 | Tabela de cargas esconde Situação e Ação em 1280 px | **Nova, média** |
| F-25 | “Sua cotação venceu” é ambíguo | **Nova, baixa** |

Descrição completa de cada falha em [`registro-de-falhas.md`](registro-de-falhas.md).

### Falhas em aberto

<div class="bloco">
<p><b>F-19 no site oficial: a faixa sobre um pedido real</b></p>
<p align="center"><img src="evidencias/site-F-19-pedido-real-com-faixa.jpg" alt="F-19: faixa de dados fictícios sobre pedido real" width="90%"></p>
<p><i>Pedido real do serviço de Pedidos, com etapas e frete escolhido; no topo, a faixa diz que os dados são fictícios.</i></p>
</div>
<div class="bloco">
<p><b>F-19: a faixa diz que nada é real na tela de Entregas</b></p>
<p align="center"><img src="evidencias/F-19-faixa-em-entregas-reais.png" alt="F-19: faixa de dados fictícios na tela de entregas reais" width="100%"></p>
<p><i>Captura de 10/12 (`48000cd`), com a Logística simulada. A faixa diz “Nenhuma transação, envio ou GPS real”; logo abaixo, a tela diz que as entregas são lidas do módulo de Logística (grupo 5).</i></p>
</div>

<div class="bloco">
<p><b>F-15 no site oficial: 320 px na tela de troca de perfil</b></p>
<p align="center"><img src="evidencias/site-F-15-320.jpg" alt="F-15: botão passa da borda em 320 px" width="45%"></p>
</div>
Capturas de 07/12, com o frontend rodando localmente. A F-11 não tem print: só aparece no endereço público, com a conta real de demonstração.

<div class="bloco">
<p><b>F-12: a faixa contradiz a tela</b></p>
<p align="center"><img src="evidencias/F-12-faixa-dados-ficticios-na-entrega-real.png" alt="F-12: a faixa contradiz a tela" width="100%"></p>
<p><i>A faixa amarela fala em dados fictícios e sem GPS real; logo abaixo, a tela informa dados reais do módulo de Logística.</i></p>
</div>
<div class="bloco">
<p><b>F-08: o teclado entra no mapa</b></p>
<p align="center"><img src="evidencias/print-F-08.png" alt="F-08: o teclado entra no mapa" width="55%"></p>
<p><i>O foco (contorno azul no botão +) está dentro de um elemento marcado como imagem, por isso o leitor de tela não anuncia o botão.</i></p>
</div>
<div class="bloco">
<p><b>F-07: sem o servidor externo, o mapa não aparece</b></p>
<p align="center"><img src="evidencias/print-F-07.png" alt="F-07: sem o servidor externo, o mapa não aparece" width="60%"></p>
<p><i>Internet externa bloqueada no teste. As informações continuam disponíveis em texto.</i></p>
</div>
<div class="bloco">
<p><b>F-09: login com os campos vazios</b></p>
<p align="center"><img src="evidencias/print-F-09.png" alt="F-09: login com os campos vazios" width="70%"></p>
<p><i>Mensagem genérica, sem indicar o campo. Print com Identity-Service simulado; no Vercel, em 06/12, o texto foi “Formato de e-mail ou política de palavra-passe violada”.</i></p>
</div>

### Falhas corrigidas: antes e depois

<div class="bloco">
<p><b>F-03: administrador em Fornecimentos</b></p>
<table class="prints"><tr><td width="100%"><b>Antes</b><br><img src="evidencias/print-F-03-antes.png" alt="F-03: administrador em Fornecimentos Antes" width="100%"></td></tr>
<tr><td><b>Depois</b><br><img src="evidencias/print-F-03-depois.png" alt="F-03: administrador em Fornecimentos Depois" width="100%"></td></tr></table>
<p><i>O administrador era barrado; agora vê a lista e o botão Novo fornecimento.</i></p>
</div>
<div class="bloco">
<p><b>F-04: contraste do card selecionado</b></p>
<table class="prints"><tr><td width="50%"><b>Antes</b><br><img src="evidencias/F-04-contraste-card-selecionado.png" alt="F-04: contraste do card selecionado Antes" width="100%"></td><td width="50%"><b>Depois</b><br><img src="evidencias/reteste-F-04-contraste-corrigido.png" alt="F-04: contraste do card selecionado Depois" width="100%"></td></tr></table>
<p><i>Contraste medido: de 4,36:1 para 6,63:1 (mínimo 4,5:1).</i></p>
</div>
<div class="bloco">
<p><b>F-05: negociação em celular de 320 px</b></p>
<table class="prints"><tr><td width="50%"><b>Antes</b><br><img src="evidencias/print-F-05-antes.png" alt="F-05: negociação em celular de 320 px Antes" width="100%"></td><td width="50%"><b>Depois</b><br><img src="evidencias/print-F-05-depois.png" alt="F-05: negociação em celular de 320 px Depois" width="100%"></td></tr></table>
<p><i>Antes, o campo de ordenação e os cartões passavam da largura da tela; agora cabem.</i></p>
</div>
<div class="bloco">
<p><b>F-06: oferta com preço zero</b></p>
<table class="prints"><tr><td width="100%"><b>Antes</b><br><img src="evidencias/print-F-06-antes.png" alt="F-06: oferta com preço zero Antes" width="100%"></td></tr>
<tr><td><b>Depois</b><br><img src="evidencias/print-F-06-depois.png" alt="F-06: oferta com preço zero Depois" width="100%"></td></tr></table>
<p><i>Agora há o indicador “Ofertas sem preço” e a marca “Fora da vitrine”.</i></p>
</div>

## 14. Entregas do grupo

| Entrega | Situação | Onde |
|---|---|---|
| Teste manual no site oficial (10/12) | Novo | [`teste-manual-site-oficial-10-12.md`](teste-manual-site-oficial-10-12.md) |
| Análise dos commits de 10/12 | Novo | [`analise-commits-10-12.md`](analise-commits-10-12.md) |
| Testes das novidades de 10/12 | Novo | [`testes/novidades-10-12.cjs`](testes/novidades-10-12.cjs) |
| Roteiros de teste dos 66 critérios | Bloqueados desde `48000cd` (F-18) | [`testes/`](testes/) |
| Casos das regras novas do professor | Reexecutados em 10/12 | [`testes/casos-complementares.cjs`](testes/casos-complementares.cjs) |
| Testes das novidades de 06 e 07/12 | Reexecutados em 10/12 | [`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs) |
| Testes do login | Reexecutados em 10/12 | [`testes/login-identity.cjs`](testes/login-identity.cjs) |
| Matriz de rastreabilidade | Mantida (última medição: 07/12) | [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv) |
| Teste manual na AWS (08/12) | Concluído | [`teste-manual-aws-08-12.md`](teste-manual-aws-08-12.md) |
| Registro de falhas | Atualizado | [`registro-de-falhas.md`](registro-de-falhas.md) |

## 15. Próximos passos

Em ordem de urgência para a reta final.

| # | Ação | Responsável |
|---|---|---|
| 1 | Ajustar a faixa de aviso por tela (F-12 e F-19) | Grupo de UX/UI |
| 2 | Ligar Mercado e Negociações aos serviços reais | Grupo de UX/UI |
| 3 | Montar o filtro de categoria com as categorias do catálogo (F-22) | Grupo de UX/UI |
| 4 | Mostrar Situação e Ação da tabela de cargas sem rolagem (F-24) e trocar “venceu” por “foi escolhida” (F-25) | Grupo de UX/UI |
| 5 | Corrigir o selo cortado, a rolagem em 320 px e a concordância (F-13 a F-15) | Grupo de UX/UI |
| 6 | Usar o mesmo código de pedido na lista e nas notificações e nomes legíveis para status e tipos de veículo (F-23) | Grupo de UX/UI e grupo 5 |
| 7 | Corrigir a acessibilidade e o idioma do mapa (F-08 e F-16) | Grupo de UX/UI |
| 8 | Indicar o campo vazio na tela de login, em português do Brasil (F-09) | Grupo de UX/UI |
| 9 | Guardar uma cópia local da biblioteca do mapa (F-07) | Grupo de UX/UI |
| 10 | Remover o `pedidos-ajustes.patch` da raiz (F-21) | Grupo de UX/UI |
| 11 | Adaptar os nossos roteiros ao login real com serviços simulados, sem depender de `window.portalDemo` (F-18) | Grupo de Teste |
| 12 | Adaptar LOG-04 e LOG-10 à tela sem seletor de perfil | Grupo de Teste |
| 13 | Rever UX-FOR-05, UX-FOR-06 e os casos IMP às validações novas de Fornecimentos | Grupo de Teste |
| 14 | Criar casos para Produtos, Demandas, Pedidos reais, Fretes do grupo 5 e troca de senha temporária | Grupo de Teste |
| 15 | Avisar o grupo de UX/UI que o E2E do próprio projeto depende do gancho removido (F-18) | Grupo de Teste |
| 16 | Fazer merge do PR automático das cópias de QA (a cópia do frontend está em `080ffc7`) | Grupo de Teste |

## 16. Riscos

| Risco | Efeito | Tratamento |
|---|---|---|
| Commits direto na main, sem PR | Funcionalidade apagada e devolvida no mesmo dia (F-17); mudanças sem revisão no site oficial | Pedir que as mudanças passem por PR, como as do Hugo |
| Roteiros de teste presos ao painel do demo | Sem medida automática de conformidade até a apresentação (o site em si não é afetado) | Avaliação manual no site oficial nesta rodada; adaptar os roteiros ao login real (itens 11 a 14) |
| Faixa de aviso desatualizada | Usuário pensa que uma ação real é simulação | Item 1 dos próximos passos |
| Dados de teste de outros grupos no catálogo real | Nomes como “Fumaca Leite UHT Editado d22753” aparecem na apresentação | Combinar com os grupos uma limpeza antes da apresentação |
| Telas ainda fictícias ao lado de telas reais | Mercado e Negociações mostram negociações de novembro vindas do mock, ao lado de demandas e pedidos reais | Ligar as telas restantes ou avisar no roteiro da apresentação |
| Mapa depende de um serviço de internet externo | Sem conexão, o mapa não aparece | Cópia local da biblioteca |

## 17. Conclusão

O site oficial (https://portal-b2b.printf-pedro.com.br) publica o commit `89ee896` e funciona com as quatro contas, incluindo a transportadora, testada pela primeira vez no ambiente publicado. O principal ponto do último status report foi quase todo resolvido ao longo do dia: Visão geral, Produtos, Fornecimentos, Demandas, Pedidos, Fretes, Frota e o sino agora usam os serviços reais, e o erro 500 da Logística de 08/12 não se repetiu. Só Mercado e Negociações (e as rotas históricas) continuam fictícios, mas a faixa de aviso ainda diz que nada é real, até sobre pedidos, demandas e cotações reais. Duas falhas novas do dia já foram corrigidas (o sino, F-17, e a Nova demanda, F-20). O gancho de que dependem os testes automáticos não voltou, então a conformidade não foi medida pelos roteiros; isso não afeta o site, e nesta rodada a avaliação foi feita manualmente no site oficial. O teste manual encontrou quatro falhas novas de média e baixa prioridade (F-22 a F-25) e confirmou as anteriores do mapa, do login, do selo e da tela em 320 px. O status geral fica amarelo até o grupo de UX/UI ajustar a faixa de aviso (F-19) e ligar Mercado e Negociações.
