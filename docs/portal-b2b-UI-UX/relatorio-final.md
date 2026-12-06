# Status Report — Testes do Frontend (Portal B2B UX/UI)

**Grupo:** Testes / QA · **Entrega testada:** frontend do Portal B2B (grupo de UX/UI) · **Reteste:** 06/12/2026, sobre a versão de 03/12 (commit `2273610`)

**Responsável pela auditoria:** Lavínia Maria Moreira Silva

**Endereço avaliado:** https://portal-b2b-ui-ux-public.vercel.app/ (idêntico à versão atual do repositório)

Versão em PDF: [`status-report-testes-frontend.pdf`](status-report-testes-frontend.pdf)

## 1. Resumo

| Item | Status | Situação |
|---|---|---|
| **Status geral** | 🟢 VERDE | O frontend está aprovado e publicado. Seis das sete falhas da rodada anterior foram corrigidas |
| Qualidade do produto | 🟢 VERDE | 99,2% de conformidade (meta 85%), nenhum critério crítico reprovado |
| Regras novas do professor | 🟢 VERDE | Todas atendidas: o administrador gerencia ofertas e a oferta com preço zero aparece como fora da vitrine |
| Login (novo) | 🟢 VERDE | Entrada com conta real funcionando: 10 de 10 testes aprovados |
| Validação no endereço público | 🟢 VERDE | Testado no Vercel com contas reais de demonstração: 10 de 11 casos aprovados, Transportadora pendente de acesso |

**Pendências:** acessibilidade do mapa do rastreamento, mapa dependente de internet externa, mensagem do login com campos vazios e opções repetidas na escolha de empresa e papel.

## 2. Indicadores

| Conformidade | Critérios avaliados | Com nota máxima | Críticos reprovados |
|:---:|:---:|:---:|:---:|
| **99,2%** (meta 85%) | **66** | **65** | **0** |

| Verificações automáticas | Casos complementares | Casos no endereço público | Falhas anteriores corrigidas | Pendências abertas |
|:---:|:---:|:---:|:---:|:---:|
| **564** | **18/18 sem falha** | **10 de 11** | **6 de 7** | **4** |

![Conformidade por área](evidencias/grafico-conformidade-por-area.png)

| Área | 29/11 | 06/12 |
|---|---|---|
| Visão geral, Demanda, Negociação, Pedido, Fretes, Rastreamento | 100% | 100% |
| Fornecimentos | 68,8% | **100%** |
| Global (navegação, acessibilidade, layout) | 91,7% | **95,8%** |

O único critério abaixo de 1 é o UX-GLB-10 (nota 0,5): o mapa do rastreamento tem botões que o leitor de tela não anuncia (F-08). O resultado de cada critério está em [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv).

## 3. Evolução desde a rodada anterior

| Indicador | 29/11 | 06/12 | Variação |
|---|---|---|---|
| Conformidade | 94,7% | 99,2% | +4,5 pontos |
| Critérios com nota máxima | 61 de 66 | 65 de 66 | +4 |
| Áreas com 100% | 6 de 8 | 7 de 8 | +1 |
| Regras novas atendidas | 2 de 4 | 4 de 4 | todas |
| Falhas abertas | 7 | 4 | 6 corrigidas, 4 novas encontradas, 1 resolvida no mesmo dia |

## 4. Como os testes foram feitos

1. **Critérios.** Os 66 critérios de aceitação do produto, cada um com uma parte principal (A) e uma complementar (B). 13 são críticos. Para UX-FOR-01, 02 e 05 vale a revisão publicada pelo grupo de UX/UI no README do `projeto-final`, que adapta os critérios à API de fornecimentos.
2. **Automação.** Cada critério virou um roteiro executado num navegador real, que clica, preenche e confere o resultado como um usuário faria.
3. **Cobertura.** Quatro tamanhos de tela (computador, tablet, celular e 320 px), uso por teclado, falhas e atrasos simulados e verificação automática de acessibilidade (WCAG).
4. **Nota.** 1 quando A e B passam; 0,5 quando só A passa; 0 quando A falha. Um crítico com nota 0 reprova o produto.
5. **Causa raiz.** Cada reprovação foi investigada para separar defeito do produto, problema do teste e requisito desatualizado.
6. **Casos complementares.** 8 casos para as regras de negócio atualizadas pelo professor e 10 casos para o login novo.
7. **Endereço público.** Os arquivos publicados no Vercel foram comparados com o repositório: são idênticos. O login foi testado de duas formas: localmente, com um Identity-Service simulado (casos LOG), e no próprio Vercel, com as contas de demonstração do Identity-Service (casos VP). A senha foi digitada pelo testador; ela não aparece em nenhum documento.

## 5. Login (novo)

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

## 6. Validação no endereço público com login

Feita em 06/12 no endereço https://portal-b2b-ui-ux-public.vercel.app/, entrando com as contas de demonstração do Identity-Service.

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

## 7. Regras novas do professor

| Regra | Resultado |
|---|---|
| O administrador da empresa cadastra e altera ofertas | Atendida: lista “Fornecimentos da empresa” com Novo fornecimento e Alterar |
| Oferta com preço zero sai da vitrine | Atendida: KPI “Ofertas sem preço” e marca “Fora da vitrine” na tabela; vitrine do Mercado não mostra a oferta |
| Qualquer empresa altera ou exclui produto do catálogo | Sem impacto: o frontend não tem tela de produtos |
| Datas dos eventos com milissegundos | Sem impacto: o frontend não lê eventos |

## 8. Entregas do grupo

| Entrega | Situação | Onde |
|---|---|---|
| Roteiros de teste dos 66 critérios | Atualizado | [`testes/`](testes/) |
| Casos das regras novas do professor | Atualizado | [`testes/casos-complementares.cjs`](testes/casos-complementares.cjs) |
| Testes do login | Novo | [`testes/login-identity.cjs`](testes/login-identity.cjs) |
| Matriz de rastreabilidade | Atualizado | [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv) |
| Registro de falhas | Atualizado | [`registro-de-falhas.md`](registro-de-falhas.md) |
| Validação no endereço público | Concluída | Comprador, Fornecedor e Administrador testados no Vercel com login; Transportadora aprovada localmente |

## 9. Próximos passos

| # | Ação | Responsável |
|---|---|---|
| 1 | Corrigir a acessibilidade do mapa do rastreamento | Grupo de UX/UI |
| 2 | Diferenciar as opções repetidas na escolha de empresa e papel | Grupo de UX/UI e Identity-Service |
| 3 | Indicar o campo vazio na tela de login, em português do Brasil | Grupo de UX/UI |
| 4 | Guardar uma cópia local da biblioteca do mapa | Grupo de UX/UI |
| 5 | Indicar no README qual conta de demonstração usar para cada papel | Grupo de UX/UI |
| 6 | Testar a Transportadora no endereço público | Grupo de Teste |

## 10. Riscos

| Risco | Efeito | Tratamento |
|---|---|---|
| Professor não sabe qual conta usar | Não passa da tela de acesso na apresentação | Indicar as contas de demonstração no README e no roteiro da apresentação |
| Mapa depende de um serviço de internet externo | Sem conexão, o mapa do rastreamento não aparece | Cópia local da biblioteca |
| Mudanças de última hora nas telas | Defeitos novos sem tempo de reteste | Reteste automático dos 66 critérios a cada nova versão |

## 11. Conclusão

O frontend está aprovado, com 99,2% de conformidade e nenhum critério crítico reprovado. O grupo de UX/UI corrigiu seis das sete falhas apontadas, atendeu às regras novas do professor e entregou um login que passou em todos os testes. No endereço público, com login real, as telas de Comprador, Fornecedor e Administrador se comportaram como no teste automático. Falta a acessibilidade do mapa para chegar a 66 de 66 e diferenciar as opções repetidas na escolha de empresa e papel.
