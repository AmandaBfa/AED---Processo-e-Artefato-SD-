# Status Report — Testes do Frontend (Portal B2B UX/UI)

**Grupo:** Testes / QA · **Entrega testada:** frontend do Portal B2B (grupo de UX/UI) · **Rodada:** 29/11/2026

Versão em PDF: [`status-report-testes-frontend.pdf`](status-report-testes-frontend.pdf)

## 1. Resumo

| Item | Status | Situação |
|---|---|---|
| **Status geral** | 🟢 VERDE | O produto passou nos testes e a versão final está publicada; os ajustes pendentes não bloqueiam a entrega |
| Qualidade do produto | 🟢 VERDE | 94,7% de conformidade (meta 85%) e nenhum critério crítico reprovado |
| Publicação | 🟢 VERDE | A versão final está em [portal-b2b-ui-ux-public.vercel.app](https://portal-b2b-ui-ux-public.vercel.app/), idêntica à versão do repositório. O endereço antigo ainda mostra o protótipo |
| Regras novas do professor | 🟡 AMARELO | Duas de quatro regras ainda precisam de ajuste nas telas |

| Item | Situação |
|---|---|
| Escopo do grupo | Testar o frontend do Portal B2B produzido pelo grupo de UX/UI |
| Situação geral | Rodada de testes de 29/11 concluída sobre a versão final, já com as atualizações do grupo de UX/UI. O produto atende aos critérios da disciplina e está publicado |
| Endereço avaliado | https://portal-b2b-ui-ux-public.vercel.app/ |
| Bloqueio principal | Nenhum. Pendências: atualizar os critérios de Fornecimentos e ajustar as telas às regras novas do professor |

## 2. Indicadores

| Conformidade | Critérios avaliados | Com nota máxima | Críticos reprovados |
|:---:|:---:|:---:|:---:|
| **94,7%** (meta 85%) | **66** | **61** | **0** |

| Verificações automáticas | Casos complementares | Áreas com 100% | Melhorias pendentes |
|:---:|:---:|:---:|:---:|
| **564** | **8** | **6 de 8** | **7** |

![Conformidade por área](evidencias/grafico-conformidade-por-area.png)

| Área | Nota |
|---|---|
| Visão geral, Demanda, Negociação, Pedido, Fretes, Rastreamento | 100% |
| Global (navegação, acessibilidade, layout) | 11 de 12 (91,7%) |
| Fornecimentos | 5,5 de 8 (68,8%) |

Fornecimentos perde pontos porque três critérios ainda descrevem a versão antiga da tela. Global perde por um problema de contraste de texto e outro de layout em celular estreito. O resultado de cada critério está em [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv).

## 3. Como os testes foram feitos

1. **Critérios.** Os 66 critérios de aceitação do produto, cada um com uma parte principal (A) e uma complementar (B). 13 são críticos.
2. **Automação.** Cada critério virou um roteiro executado num navegador real, que clica, preenche e confere o resultado como um usuário faria.
3. **Cobertura.** Quatro tamanhos de tela (computador, tablet, celular e 320 px), uso por teclado, falhas e atrasos simulados e verificação automática de acessibilidade (WCAG).
4. **Nota.** 1 quando A e B passam; 0,5 quando só A passa; 0 quando A falha. Um crítico com nota 0 reprova o produto.
5. **Causa raiz.** Cada reprovação foi investigada para separar defeito do produto, problema do teste e requisito desatualizado.
6. **Casos complementares.** 8 testes para as regras de negócio atualizadas pelo professor: perfil administrador, oferta com preço zero, catálogo compartilhado e datas.

## 4. Entregas do grupo

| Entrega | Situação | Onde |
|---|---|---|
| Roteiros de teste dos 66 critérios | Entregue | [`testes/`](testes/) |
| Casos complementares para as regras novas do professor | Entregue | [`testes/casos-complementares.cjs`](testes/casos-complementares.cjs) |
| Matriz de rastreabilidade | Entregue | [`matriz-de-rastreabilidade.csv`](matriz-de-rastreabilidade.csv) |
| Registro de falhas | Entregue | [`registro-de-falhas.md`](registro-de-falhas.md) |
| Conferência da versão publicada | Entregue | O endereço público serve exatamente a versão do repositório |
| Reteste com as telas novas de Negociação | Pendente | Telas adicionadas em 30/11, depois da rodada de testes |

## 5. Regras novas do professor

| Regra | Efeito nas telas | Resultado |
|---|---|---|
| O administrador da empresa pode cadastrar e alterar ofertas | Precisa de ajuste: o perfil Administrador não acessa Fornecimentos | Falhou (F-03) |
| Oferta com preço zero sai da vitrine | O cadastro com preço zero e a vitrine estão corretos; falta marcar a oferta como fora da vitrine para o fornecedor | Parcial (F-06) |
| Qualquer empresa altera ou exclui produto do catálogo | Sem impacto: o frontend não tem tela de produtos | Sem impacto |
| Datas dos eventos com milissegundos | Sem impacto: o frontend não lê eventos | Sem impacto |

## 6. Próximos passos

| # | Ação | Responsável |
|---|---|---|
| 1 | Desativar ou redirecionar o endereço antigo do Vercel, que ainda mostra o protótipo | Grupo de UX/UI |
| 2 | Atualizar os critérios da tela de Fornecimentos para a versão atual da tela | Grupo de UX/UI, com revisão do grupo de Teste |
| 3 | Permitir que o administrador da empresa gerencie ofertas | Grupo de UX/UI |
| 4 | Corrigir o contraste do texto nos cards selecionados e o layout da negociação em celular estreito | Grupo de UX/UI |
| 5 | Marcar a oferta com preço zero como fora da vitrine para o fornecedor | Grupo de UX/UI |
| 6 | Repetir os testes na versão publicada, incluindo as telas novas de Negociação, e emitir a validação final | Grupo de Teste |

## 7. Dependências de outros grupos

| Grupo | O que falta | Efeito para nós |
|---|---|---|
| UX/UI | Desativar o endereço antigo | Evita que alguém avalie o protótipo antigo por engano |
| UX/UI | Atualizar os critérios de Fornecimentos | Três critérios ficam reprovados por descreverem uma versão antiga; a nota iria a 98,5% |
| UX/UI | Decidir o acesso do administrador às ofertas | Define se o caso de teste do administrador passa a ser exigido |

## 8. Riscos

| Risco | Efeito | Tratamento |
|---|---|---|
| Endereço antigo ainda no ar | Quem abrir o link antigo vê o protótipo, que não atende aos critérios | Divulgar só o endereço -public e desativar o antigo |
| Telas novas de Negociação ainda não retestadas | Defeitos nessas telas podem passar despercebidos | Reteste dos 66 critérios na versão publicada |
| Critérios de Fornecimentos desatualizados | A nota oficial fica abaixo da qualidade real da tela | Revisão conjunta UX/UI e Teste |
| Mapa depende de um serviço de internet externo | Sem conexão, o mapa do rastreamento não aparece | Recomendado manter uma cópia local |
| Mudanças de última hora nas telas | Defeitos novos sem tempo de reteste | Reteste automático dos 66 critérios a cada nova versão |

## 9. Conclusão

O frontend está aprovado na meta da disciplina, com 94,7% de conformidade e nenhum critério crítico reprovado. A versão final está publicada; as telas de Negociação adicionadas em 30/11 entram no próximo reteste. Faltam atualizar os critérios de Fornecimentos e ajustar as telas às regras novas do professor. Com os ajustes recomendados, o produto chega a 66 de 66 critérios.
