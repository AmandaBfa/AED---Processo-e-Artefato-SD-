# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 16/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 16/12/2026 (quarta-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente da AWS e o banco recriado do zero. 9 de 9 microsserviços responderam a chamadas com login. Os 8 grupos fizeram **22 commits** na branch principal. Das **174 verificações**, 162 passaram, 0 falharam, 5 pedem atenção e 7 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 17 | 31 | 0 |
| Fornecimento e Produtos | <span class='st-a'>ATENÇÃO</span> | 2 | 18 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 0 | 27 | 0 |
| Compra e Demanda | <span class='st-a'>ATENÇÃO</span> | 2 | 10 | 0 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 0 | 25 | 0 |
| UX/UI | <span class='st-v'>APROVADO</span> | 0 | 15 | 0 |
| Banco de Dados | <span class='st-a'>ATENÇÃO</span> | 0 | 25 | 0 |
| Infraestrutura | <span class='st-v'>APROVADO</span> | 1 | 11 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou; SEM TESTE quando não houve teste automático válido no dia.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Passou |
| Mensageria Redpanda (Kafka) | Passou |
| Microsserviços respondendo com login | 9 de 9 |
| Login com as contas de teste | 4 de 4 |
| Troca de empresa e perfil | 7 de 7 |
| Gravar dados de negócio (criar demanda) | Passou |
| Login pelo portal web | 4 de 4 contas |
| Portal web mostra dados das APIs | Sim |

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
| 16/12 | 22 | 162 | 0 | 5 | 7 | 4 <span class='st-v'>APROVADO</span> · 4 <span class='st-a'>ATENÇÃO</span> |

Em relação ao último teste válido de cada item:

- Corrigido: **1** — Toda oferta ativa de Fornecimentos aparece no Mercado
- Quebrou: **0**
- Verificações novas: **0**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 2 | 0 |
| Fornecimento e Produtos | 1 | 1 | — | 2 | 0 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 0 | 0 |
| Compra e Demanda | 1 | 4 | — | 0 | 0 |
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
| Autenticação | 17 | eda202b |
| Fornecimento e Produtos | 2 | c722ef5 |
| Mercado, Negociação e Pedidos | 0 | afbf061 |
| Compra e Demanda | 2 | 8f69178 |
| Logística/Transporte | 0 | 480a282 |
| UX/UI | 0 | 7b9b349 |
| Banco de Dados | 0 | 6a12674 |
| Infraestrutura | 1 | bf883af |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 17:26:34 | CRIADO | demanda | 2bce2085-f732-4271-af46-8d00b7ea4a38 | comprador | POST /api/v1/demandas |  |
| 17:26:35 | CANCELADO | demanda | 2bce2085-f732-4271-af46-8d00b7ea4a38 | comprador | DELETE /api/v1/demandas/2bce2085-f732-4271-af46-8d00b7ea4a38 | O serviço não apaga: muda o status para CANCELADA. |

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.