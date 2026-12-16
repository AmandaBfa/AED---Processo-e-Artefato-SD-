# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 14/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 14/12/2026 (segunda-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente da AWS e o banco recriado do zero. 9 de 9 microsserviços responderam a chamadas com login. Os 8 grupos fizeram **36 commits** na branch principal. Das **174 verificações**, 161 passaram, 0 falharam, 6 pedem atenção e 7 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 11 | 31 | 0 |
| Fornecimento e Produtos | <span class='st-a'>ATENÇÃO</span> | 4 | 17 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 2 | 27 | 0 |
| Compra e Demanda | <span class='st-a'>ATENÇÃO</span> | 0 | 10 | 0 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 3 | 25 | 0 |
| UX/UI | <span class='st-v'>APROVADO</span> | 11 | 15 | 0 |
| Banco de Dados | <span class='st-a'>ATENÇÃO</span> | 4 | 25 | 0 |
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

Em relação ao último teste válido de cada item:

- Corrigido: **4** — Certificado HTTPS válido; Portal mostra dados reais dos microsserviços; Tela de Mercado usa a API real; Tela de Negociações usa a API real
- Quebrou: **0**
- Verificações novas: **13**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 2 | 1 |
| Fornecimento e Produtos | 2 | 0 | — | 2 | 3 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 3 | 3 |
| Compra e Demanda | 1 | 4 | — | 2 | 0 |
| Logística/Transporte | 0 | 16 | 2 / 6 | 4 | 1 |
| UX/UI | 0 | 4 | 13 / 18 | 4 | 3 |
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
| Autenticação | 11 | 9c6f1e5 |
| Fornecimento e Produtos | 4 | 6efcd5a |
| Mercado, Negociação e Pedidos | 2 | afbf061 |
| Compra e Demanda | 0 | c86753d |
| Logística/Transporte | 3 | 326d31e |
| UX/UI | 11 | 7b9b349 |
| Banco de Dados | 4 | 6a12674 |
| Infraestrutura | 1 | 0faafb9 |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 10:06:24 | CRIADO | demanda | 2db91b68-a199-4c3a-aaef-2ffb50da59b0 | comprador | POST /api/v1/demandas |  |
| 10:06:24 | CANCELADO | demanda | 2db91b68-a199-4c3a-aaef-2ffb50da59b0 | comprador | DELETE /api/v1/demandas/2db91b68-a199-4c3a-aaef-2ffb50da59b0 | O serviço não apaga: muda o status para CANCELADA. |
| 18:12:59 | CRIADO | demanda | 028f2e5d-1c6a-460c-a687-0906111aa1a8 | comprador | POST /api/v1/demandas |  |
| 18:13:03 | CANCELADO | demanda | 028f2e5d-1c6a-460c-a687-0906111aa1a8 | comprador | DELETE /api/v1/demandas/028f2e5d-1c6a-460c-a687-0906111aa1a8 |  |
| 18:13:06 | CRIADO | fornecimento | d98be4a6-7233-48a2-ab9c-04d586f5f245 | vendedor | POST /api/v1/fornecimentos |  |
| 18:13:10 | CRIADO | demanda | 8f126687-18c3-4719-bdf9-3192f785a454 | comprador | POST /api/v1/demandas |  |
| 18:13:15 | CRIADO | negociacao | 69cdd5af-dfc3-4578-ac0b-d2b3431f4ad4 | comprador | POST /api/v1/mercado/negociacoes |  |
| 18:13:15 | CANCELADO | demanda | 8f126687-18c3-4719-bdf9-3192f785a454 | comprador | DELETE /api/v1/demandas/8f126687-18c3-4719-bdf9-3192f785a454 |  |
| 18:26:56 | CRIADO | negociacao | 9cc25d29-0432-4a2f-90ad-240ed94a58cf | vendedor | POST sugestoes-leilao/aceites |  |
| 18:30:15 | CRIADO | pedido | 57dd1eb0-ff29-4aab-8fb6-26787c9dce9d | comprador | via leilão |  |
| 18:33:49 | CRIADO | negociacao | e364f697-5788-4cc5-93ee-e052da2a160d | vendedor | corrida aceite |  |
| 18:37:07 | CRIADO | pedido | 7b7f9beb-d2d1-4c18-8247-e0e2f34c81ae | comprador | corrida leilão |  |

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.