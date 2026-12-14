# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 12/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 12/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## 1. Resumo
Em 12/12/2026 (sábado), **não há teste automático válido da AWS**. O banco foi testado numa cópia recriada do zero com os scripts daquele dia (scripts criados e executados pelo Claude, agente de IA). Os 8 grupos fizeram **10 commits** na branch principal. Das **32 verificações**, 24 passaram, 0 falharam, 0 pedem atenção e 8 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-c'>SEM TESTE</span> | 0 | 0 | 0 |
| Fornecimento e Produtos | <span class='st-c'>SEM TESTE</span> | 0 | 0 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-c'>SEM TESTE</span> | 4 | 0 | 0 |
| Compra e Demanda | <span class='st-c'>SEM TESTE</span> | 4 | 0 | 0 |
| Logística/Transporte | <span class='st-c'>SEM TESTE</span> | 0 | 0 | 0 |
| UX/UI | <span class='st-c'>SEM TESTE</span> | 2 | 0 | 0 |
| Banco de Dados | <span class='st-a'>ATENÇÃO</span> | 0 | 24 | 0 |
| Infraestrutura | <span class='st-c'>SEM TESTE</span> | 0 | 0 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou; SEM TESTE quando não houve teste automático válido no dia.

## 3. Integração entre os serviços
Não testado neste dia.

## 4. Principais falhas encontradas
Sem teste válido da AWS; nenhuma falha no teste do banco.

## 5. Evolução
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 104 | 159 | 0 | 6 | 2 | 5 <span class='st-v'>APROVADO</span> · 3 <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 5 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 12/12 | 10 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |

Em relação ao último teste válido de cada item:

- Corrigido: **0**
- Quebrou: **0**
- Verificações novas: **0**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 3 | 0 |
| Fornecimento e Produtos | 0 | 0 | — | 5 | 0 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 9 | 0 |
| Compra e Demanda | 0 | 4 | — | 1 | 0 |
| Logística/Transporte | 0 | 16 | 3 / 5 | 4 | 0 |
| UX/UI | 3 | 1 | 16 / 9 | 2 | 8 |
| Banco de Dados | 0 | 0 | 0 / 1 | 3 | 0 |
| Infraestrutura | 1 | 1 | — | 1 | 0 |

### Erros graves em aberto
| Grupo | Erro | Situação |
|---|---|---|
| Grupo de QA | Erro do próprio QA: a rodada automática usava o endereço antigo da AWS, recusado pela Infra desde 10/12 às 23:37, e marcou falhas falsas em 11, 12 e 13/12 | Aberto |

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 0 | 26f2fe5 |
| Fornecimento e Produtos | 0 | f11dc5d |
| Mercado, Negociação e Pedidos | 4 | 4280a81 |
| Compra e Demanda | 4 | 397e237 |
| Logística/Transporte | 0 | 1bcbf7d |
| UX/UI | 2 | d15b935 |
| Banco de Dados | 0 | 23bbfac |
| Infraestrutura | 0 | f0e866e |

## 8. Dados criados pelo QA no ambiente
Nenhum dado foi criado pelo QA neste dia.

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.