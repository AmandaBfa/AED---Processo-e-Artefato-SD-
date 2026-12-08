# Status Report — Testes do Frontend (Portal B2B UX/UI)

**Grupo:** Testes / QA · **Entrega testada:** frontend do Portal B2B (grupo de UX/UI) · **Reteste:** 07/12/2026, sobre a versão de 07/12 (commit `b0e76c0`) · **Teste manual na AWS:** 08/12/2026

**Responsável pela auditoria:** Lavínia Maria Moreira Silva

**Endereço avaliado:** https://portal-b2b-ui-ux-public.vercel.app/ (já publica a versão nova, com o rastreamento real e o repasse de demandas desligados)

Versão em PDF: [`status-report-testes-frontend.pdf`](status-report-testes-frontend.pdf)

## 1. Resumo

| Item | Status | Situação |
|---|---|---|
| **Status geral** | 🟢 VERDE | O frontend continua aprovado depois dos commits de 06 e 07/12. Nenhuma regressão |
| Qualidade do produto | 🟢 VERDE | 99,2% de conformidade (meta 85%), nenhum critério crítico reprovado |
| Rastreamento real (novo) | 🟡 AMARELO | 13 de 14 casos aprovados com API simulada. Falta a acessibilidade do mapa, a faixa de aviso contradiz a tela e a função está desligada no Vercel |
| Repasse de Demandas e servidor (novos) | 🟢 VERDE | 9 de 9 casos aprovados |
| Regras novas do professor | 🟢 VERDE | Todas atendidas |
| Login | 🟢 VERDE | 10 de 10 testes aprovados |
| Validação no endereço público | 🟢 VERDE | Feita em 06/12: 10 de 11 casos aprovados, Transportadora pendente |
| Teste manual na AWS (08/12) | 🟡 AMARELO | Fluxos principais funcionaram; 4 falhas novas de baixa e média prioridade; Transportadora bloqueada |

**Pendências:** acessibilidade do mapa do rastreamento, mapa dependente de internet externa, mensagem do login com campos vazios, opções repetidas na escolha de empresa e papel, faixa de “dados fictícios” na entrega real e, do teste de 08/12, selo cortado, erro de concordância, rolagem lateral em 320 px e zoom do mapa em inglês.

## 2. Indicadores

| Conformidade | Critérios avaliados | Com nota máxima | Críticos reprovados |
|:---:|:---:|:---:|:---:|
| **99,2%** (meta 85%) | **66** | **65** | **0** |

| Verificações automáticas | Casos complementares | Casos no endereço público | Falhas anteriores corrigidas | Pendências abertas |
|:---:|:---:|:---:|:---:|:---:|
| **564** | **18/18 sem falha** | **10 de 11** | **6 de 7** | **9** |

A conformidade de 99,2% é da rodada automática de 07/12 e não considera o teste manual de 08/12. A F-15 atinge o UX-GLB-11 (não crítico), que precisa ser reavaliado depois da correção.

![Conformidade por área](evidencias/grafico-conformidade-por-area.png)

| Área | 29/11 | 06/12 e 07/12 |
|---|---|---|
| Visão geral, Demanda, Negociação, Pedido, Fretes, Rastreamento | 100% | 100% |
| Fornecimentos | 68,8% | **100%** |
| Global (navegação, acessibilidade, layout) | 91,7% | **95,8%** |

O único critério abaixo de 1 é o UX-GLB-10 (nota 0,5): o mapa do rastreamento tem botões que o leitor de tela não anuncia (F-08). O resultado de cada critério está em [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv).

## 3. Evolução desde a rodada anterior

| Indicador | 29/11 | 06/12 | 07/12 |
|---|---|---|---|
| Conformidade | 94,7% | 99,2% | 99,2% |
| Critérios com nota máxima | 61 de 66 | 65 de 66 | 65 de 66 |
| Áreas com 100% | 6 de 8 | 7 de 8 | 7 de 8 |
| Regras novas atendidas | 2 de 4 | 4 de 4 | 4 de 4 |
| Falhas abertas | 7 | 4 | 5 (1 nova: F-12) |

## 4. Como os testes foram feitos

1. **Critérios.** Os 66 critérios de aceitação do produto, cada um com uma parte principal (A) e uma complementar (B). 13 são críticos. Para UX-FOR-01, 02 e 05 vale a revisão publicada pelo grupo de UX/UI no README do `projeto-final`, que adapta os critérios à API de fornecimentos.
2. **Automação.** Cada critério virou um roteiro executado num navegador real, que clica, preenche e confere o resultado como um usuário faria.
3. **Cobertura.** Quatro tamanhos de tela (computador, tablet, celular e 320 px), uso por teclado, falhas e atrasos simulados e verificação automática de acessibilidade (WCAG).
4. **Nota.** 1 quando A e B passam; 0,5 quando só A passa; 0 quando A falha. Um crítico com nota 0 reprova o produto.
5. **Causa raiz.** Cada reprovação foi investigada para separar defeito do produto, problema do teste e requisito desatualizado.
6. **Casos complementares.** 8 casos para as regras de negócio atualizadas pelo professor, 10 para o login e 23 para as novidades de 06 e 07/12.
7. **Endereço público.** Em 06/12, os arquivos publicados no Vercel foram comparados com o repositório: eram idênticos. O login foi testado de duas formas: localmente, com um Identity-Service simulado (casos LOG), e no próprio Vercel, com as contas de demonstração do Identity-Service (casos VP). A senha foi digitada pelo testador; ela não aparece em nenhum documento.

## 5. Login

| Caso | O que verifica | Resultado |
|---|---|---|
| LOG-01 | Sem sessão, só a tela de acesso aparece, com labels e foco no e-mail | Passou |
| LOG-02 | Senha errada mostra mensagem e permite tentar de novo | Passou |
| LOG-03 | Campos vazios não entram no portal | Passou, com observação (F-09) |
| LOG-04 | Conta com um papel entra no perfil certo; perfil travado, botão Sair, sessão protegida | Passou |
| LOG-05 | Conta com vários vínculos escolhe empresa e papel; administrador acessa Fornecimentos | Passou |
| LOG-06 | Papel sem tela no portal é recusado com mensagem clara | Passou |
| LOG-07 | Sair encerra a sessão | Passou |
| LOG-08 | Sessão continua ao recarregar a página | Passou |
| LOG-09 | Identity-Service fora do ar mostra aviso | Passou |
| LOG-10 | Sem login configurado, o portal segue em modo demonstração | Passou |

<div class="bloco">
<p><b>Prints do login</b></p>
<table class="prints"><tr><td width="50%"><b>Tela de acesso (LOG-01)</b><br><img src="evidencias/reteste-login-tela-de-acesso.png" alt="Prints do login Tela de acesso (LOG-01)" width="100%"></td><td width="50%"><b>Administrador em Fornecimentos (LOG-05)</b><br><img src="evidencias/reteste-login-administrador-fornecimentos.png" alt="Prints do login Administrador em Fornecimentos (LOG-05)" width="100%"></td></tr></table>
<p><i>Reteste de 06/12, com Identity-Service simulado.</i></p>
</div>

## 6. Validação no endereço público com login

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

## 7. Novidades de 06 e 07/12

| Commit | O que mudou | Entra nos testes? |
|---|---|---|
| `5fce950` | Publicação do frontend na AWS com Nginx | Substituído pelo `2135635` |
| `8352bb4` | Rastreamento real com a API de Logística (grupo 5): telas `/fretes/entregas` e `/fretes/entregas/{id}` | Sim: casos RTR |
| `2135635` | Na AWS, o servidor Node substitui o Nginx; endereços de saúde, endereço malformado e segredo de sessão obrigatório | Sim: casos SRV |
| `3c5faf7` | Repasse autenticado `/api/demandas` para o serviço de Demandas (sem tela nova) | Sim: casos RPD |

Os casos rodam localmente, com Identity-Service, Logística e Demandas simulados ([`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs)). Nesta rodada automática, a integração com os serviços reais não foi testada; o teste manual na AWS está na seção 8. Os testes do próprio projeto de UX/UI (`npm test`) passam: 83 de 83.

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

## 8. Teste manual na AWS (08/12)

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

## 9. Regras novas do professor

| Regra | Resultado |
|---|---|
| O administrador da empresa cadastra e altera ofertas | Atendida: lista “Fornecimentos da empresa” com Novo fornecimento e Alterar |
| Oferta com preço zero sai da vitrine | Atendida: KPI “Ofertas sem preço” e marca “Fora da vitrine” na tabela; vitrine do Mercado não mostra a oferta |
| Qualquer empresa altera ou exclui produto do catálogo | Sem impacto: o frontend não tem tela de produtos |
| Datas dos eventos com milissegundos | Sem impacto: o frontend não lê eventos |

## 10. Situação das falhas

| ID | Falha | Situação |
|---|---|---|
| F-01 | Endereço antigo mostrava o protótipo | Corrigida |
| F-02 | Critérios de Fornecimentos desatualizados | Corrigida |
| F-03 | Administrador sem acesso a Fornecimentos | Corrigida |
| F-04 | Contraste insuficiente no card selecionado | Corrigida |
| F-05 | Rolagem lateral em celular de 320 px | Corrigida |
| F-06 | Oferta com preço zero sem aviso | Corrigida |
| F-07 | Mapa depende de internet externa | Aberta |
| F-08 | Mapa com botões que o leitor de tela não anuncia | Aberta |
| F-09 | Login com campos vazios mostra mensagem genérica | Aberta |
| F-10 | Endereço público sem conta de teste | Corrigida |
| F-11 | Opções repetidas na escolha de empresa e papel | Aberta |
| F-12 | Faixa de “dados fictícios” na entrega real | Aberta |
| F-13 | Selo “Destaque ilustrativo” cortado | Nova |
| F-14 | Erro de concordância na falha de envio | Nova |
| F-15 | Rolagem lateral em 320 px na tela de troca de perfil | Nova |
| F-16 | Zoom do mapa em inglês | Nova |

### Falhas em aberto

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

## 11. Entregas do grupo

| Entrega | Situação | Onde |
|---|---|---|
| Roteiros de teste dos 66 critérios | Atualizado | [`testes/`](testes/) |
| Casos das regras novas do professor | Atualizado | [`testes/casos-complementares.cjs`](testes/casos-complementares.cjs) |
| Testes das novidades de 06 e 07/12 | Novo | [`testes/rastreamento-e-repasses.cjs`](testes/rastreamento-e-repasses.cjs) |
| Testes do login | Reexecutado em 07/12 | [`testes/login-identity.cjs`](testes/login-identity.cjs) |
| Matriz de rastreabilidade | Atualizado | [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv) |
| Teste manual na AWS (08/12) | Novo | [`teste-manual-aws-08-12.md`](teste-manual-aws-08-12.md) |
| Registro de falhas | Atualizado | [`registro-de-falhas.md`](registro-de-falhas.md) |
| Validação no endereço público | Concluída | Comprador, Fornecedor e Administrador testados no Vercel com login; Transportadora aprovada localmente |

## 12. Próximos passos

| # | Ação | Responsável |
|---|---|---|
| 1 | Corrigir a acessibilidade do mapa nas duas telas de rastreamento | Grupo de UX/UI |
| 2 | Ajustar a faixa de aviso quando os dados da entrega forem reais | Grupo de UX/UI |
| 3 | Diferenciar as opções repetidas na escolha de empresa e papel | Grupo de UX/UI e Identity-Service |
| 4 | Indicar o campo vazio na tela de login, em português do Brasil | Grupo de UX/UI |
| 5 | Guardar uma cópia local da biblioteca do mapa | Grupo de UX/UI |
| 6 | Indicar no README qual conta de demonstração usar para cada papel | Grupo de UX/UI |
| 7 | Testar a Transportadora no endereço público | Grupo de Teste |
| 8 | Corrigir o erro 500 das entregas na AWS e repetir o teste do rastreamento real | Logística e Grupo de Teste |
| 9 | Corrigir o selo cortado, a rolagem em 320 px, a concordância e o zoom em inglês (F-13 a F-16) | Grupo de UX/UI |
| 10 | Corrigir a senha da conta de vendedor e liberar uma conta de transportadora | Fornecimento e responsáveis pelas contas |

## 13. Riscos

| Risco | Efeito | Tratamento |
|---|---|---|
| Professor não sabe qual conta usar | Não passa da tela de acesso na apresentação | Indicar as contas de demonstração no README e no roteiro da apresentação |
| Rastreamento real desligado no Vercel | Na apresentação aparece só a entrega simulada FR-1084 | Avisar no roteiro ou demonstrar localmente com o ambiente do grupo 5 |
| Mapa depende de um serviço de internet externo | Sem conexão, o mapa não aparece | Cópia local da biblioteca |
| Mudanças de última hora nas telas | Defeitos novos sem tempo de reteste | Reteste automático a cada nova versão |

## 14. Conclusão

O frontend segue aprovado, com 99,2% de conformidade e nenhum critério crítico reprovado. Os commits de 06 e 07/12 não causaram regressão. Das novidades, 22 de 23 casos passaram: o mapa da entrega real repete o problema de acessibilidade já conhecido (F-08), e a faixa de aviso precisa deixar de chamar de fictícios os dados reais (F-12). O teste manual na AWS, em 08/12, confirmou os fluxos principais, encontrou quatro falhas novas (F-13 a F-16) e mostrou que as entregas reais ainda não carregam: o serviço de Logística responde com erro 500.
