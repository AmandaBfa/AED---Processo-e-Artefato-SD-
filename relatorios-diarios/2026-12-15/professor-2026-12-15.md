# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 15/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório montado em 16/12/2026.** A rodada das 23h de 15/12 começou às 23:14, mas o Mac entrou em repouso (estava na bateria) e ela só continuou às 08:11 de 16/12, com a AWS desligada. Valem deste dia: a saúde da AWS, os 4 logins e as rotas, testados às 23:15. Telas, escrita, segurança, duplicidade, isolamento e infraestrutura não foram testados. O banco foi recriado em 16/12 com os scripts que estavam na main no fim de 15/12. Os dados da rodada original estão em evidencias/rodada-original-invalida.

## 1. Resumo
Em 15/12/2026 (terça-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente da AWS e o banco recriado do zero. 9 de 9 microsserviços responderam a chamadas com login. Os 8 grupos fizeram **5 commits** na branch principal. Das **131 verificações**, 116 passaram, 0 falharam, 2 pedem atenção e 13 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 0 | 22 | 0 |
| Fornecimento e Produtos | <span class='st-a'>ATENÇÃO</span> | 1 | 15 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-a'>ATENÇÃO</span> | 0 | 21 | 0 |
| Compra e Demanda | <span class='st-a'>ATENÇÃO</span> | 3 | 7 | 0 |
| Logística/Transporte | <span class='st-a'>ATENÇÃO</span> | 1 | 21 | 0 |
| UX/UI | <span class='st-c'>SEM TESTE</span> | 0 | 0 | 0 |
| Banco de Dados | <span class='st-a'>ATENÇÃO</span> | 0 | 25 | 0 |
| Infraestrutura | <span class='st-v'>APROVADO</span> | 0 | 5 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou; SEM TESTE quando não houve teste automático válido no dia.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Passou |
| Mensageria Redpanda (Kafka) | Passou |
| Microsserviços respondendo com login | 9 de 9 |
| Login com as contas de teste | 4 de 4 |
| Troca de empresa e perfil | 7 de 7 |
| Gravar dados de negócio (criar demanda) | Não testado |
| Login pelo portal web | Não testado |
| Portal web mostra dados das APIs | Não testado |

## 4. Principais falhas encontradas
Nenhuma falha automática neste dia.

## 5. Evolução
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 104 | 159 | 0 | 6 | 2 | 5 <span class='st-v'>APROVADO</span> · 3 <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 5 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 12/12 | 10 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 13/12 | 14 | 24 | 0 | 0 | 8 | 1 <span class='st-a'>ATENÇÃO</span> · 7 <span class='st-c'>SEM TESTE</span> |
| 14/12 | 36 | 161 | 0 | 6 | 7 | 4 <span class='st-v'>APROVADO</span> · 4 <span class='st-a'>ATENÇÃO</span> |
| 15/12 | 5 | 116 | 0 | 2 | 13 | 1 <span class='st-v'>APROVADO</span> · 6 <span class='st-a'>ATENÇÃO</span> · 1 <span class='st-c'>SEM TESTE</span> |

Em relação ao último teste válido de cada item:

- Corrigido: **0**
- Quebrou: **0**
- Verificações novas: **0**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 2 | 0 |
| Fornecimento e Produtos | 2 | 0 | — | 2 | 0 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 0 | 3 |
| Compra e Demanda | 1 | 4 | — | 0 | 2 |
| Logística/Transporte | 0 | 16 | 2 / 6 | 4 | 0 |
| UX/UI | 0 | 4 | 13 / 18 | 4 | 0 |
| Banco de Dados | 2 | 0 | 0 / 1 | 4 | 0 |
| Infraestrutura | 0 | 2 | — | 1 | 0 |

### Erros graves em aberto
Nenhum.

### Erros do próprio QA já corrigidos
| Grupo | Erro | Situação |
|---|---|---|
| Grupo de QA | Erro do próprio QA: a rodada automática usava o endereço antigo da AWS, recusado pela Infra desde 10/12 às 23:37, e marcou falhas falsas em 11, 12 e 13/12 | Corrigido em 14/12: testes no domínio oficial, e ambiente bloqueado ou desligado não conta mais como falha |

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 0 | 9c6f1e5 |
| Fornecimento e Produtos | 1 | 58cbd07 |
| Mercado, Negociação e Pedidos | 0 | afbf061 |
| Compra e Demanda | 3 | 9149e18 |
| Logística/Transporte | 1 | 480a282 |
| UX/UI | 0 | 7b9b349 |
| Banco de Dados | 0 | 6a12674 |
| Infraestrutura | 0 | 0faafb9 |

## 8. Dados criados pelo QA no ambiente
Nenhum dado foi criado pelo QA neste dia.

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.