# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 10/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 10/12/2026 (quinta-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente de integração da AWS e o banco recriado do zero. Os 8 grupos fizeram **103 commits** na branch principal. 9 de 9 microsserviços responderam à verificação de saúde. Das **134 verificações**, 127 passaram, 0 falharam, 5 pedem atenção e 2 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 26 | 32 | 0 |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 4 | 19 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 8 | 27 | 0 |
| Compra e Demanda | <span class='st-v'>APROVADO</span> | 4 | 10 | 0 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 7 | 26 | 0 |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 30 | 9 | 0 |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 14 | 1 | 0 |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | 10 | 3 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Passou |
| Mensageria Redpanda (Kafka) | Passou |
| Microsserviços no ar | 9 de 9 |
| Login com as contas de teste | 4 de 4 |
| Troca de empresa e perfil | 7 de 7 |
| Gravar dados de negócio (criar demanda) | Passou |
| Login pelo portal web | 4 de 4 contas |
| Portal web mostra dados das APIs | Em parte: A faixa ainda diz que os dados são fictícios, mas Produtos e Fornecimentos, Pedidos, Fretes, Demanda já vêm das APIs; Mercado, Negociações ainda não. |

## 4. Principais falhas encontradas
Nenhuma falha automática neste dia.

## 5. Evolução em relação ao dia anterior
- Corrigido desde ontem: **4**
- Quebrou desde ontem: **0**
- Verificações novas: **6**

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 26 | 26f2fe5 |
| Fornecimento e Produtos | 4 | f11dc5d |
| Mercado, Negociação e Pedidos | 8 | d006b70 |
| Compra e Demanda | 4 | fda6141 |
| Logística/Transporte | 7 | 1bcbf7d |
| UX/UI | 30 | 628c1f9 |
| Banco de Dados | 14 | 23bbfac |
| Infraestrutura | 10 | ece3132 |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](evidencias/video-cadastro-fornecimento-vendedor.mp4)

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 16:13:41 | CRIADO | demanda | a01f8f9b-e75e-466c-8e06-afdcf7e71627 | comprador | POST /api/v1/demandas |  |
| 16:13:42 | CANCELADO | demanda | a01f8f9b-e75e-466c-8e06-afdcf7e71627 | comprador | DELETE /api/v1/demandas/a01f8f9b-e75e-466c-8e06-afdcf7e71627 | O serviço não apaga: muda o status para CANCELADA. |
| 16:28:45 | CRIADO | fornecimento | fb71f150-95e9-4cbb-8bb9-69234cbf03fb | vendedor | POST /api/v1/fornecimentos |  |
| 16:28:45 | CRIADO | demanda | — | comprador | POST /api/v1/demandas |  |
| 16:29:01 | CRIADO | demanda | 54f7a45f-559b-46a2-9c47-5c5325b57a9e | comprador | POST /api/v1/demandas |  |
| 16:29:02 | CANCELADO | demanda | 54f7a45f-559b-46a2-9c47-5c5325b57a9e | comprador | DELETE /api/v1/demandas/54f7a45f-559b-46a2-9c47-5c5325b57a9e |  |
| 16:31:47 | CRIADO | demanda | 1219c14a-871e-4b6f-af06-e4b03a0a7a3c | comprador | POST /api/v1/demandas |  |
| 16:31:48 | CRIADO | negociacao | 332dfb10-ec8f-48af-8671-70df5d98892f | comprador | POST /api/v1/mercado/negociacoes |  |
| 16:31:53 | CRIADO | pedido | 73cd0013-3415-4795-9659-932847dbeef2 | comprador | via aceite da negociação |  |
| 16:31:55 | CANCELADO | demanda | 1219c14a-871e-4b6f-af06-e4b03a0a7a3c | comprador | DELETE /api/v1/demandas/1219c14a-871e-4b6f-af06-e4b03a0a7a3c |  |
| 16:32:28 | CRIADO | demanda | c60b04ef-69d3-493d-a5dd-2ad796ec62db | comprador | POST /api/v1/demandas |  |
| 16:32:31 | CRIADO | negociacao | 8ce67585-db1b-4bc5-a3af-c326e6703d84 | comprador | POST /api/v1/mercado/negociacoes |  |
| 16:32:35 | CRIADO | negociacao | 43735083-ab72-4189-914c-92708b325b33 | comprador | POST /api/v1/mercado/negociacoes |  |
| 16:32:38 | CRIADO | pedido | b9831b75-1c84-45d9-a50b-32c77664c356 | comprador | via compra imediata |  |
| 16:32:39 | CANCELADO | demanda | c60b04ef-69d3-493d-a5dd-2ad796ec62db | comprador | DELETE /api/v1/demandas/c60b04ef-69d3-493d-a5dd-2ad796ec62db |  |
| 17:29:26 | CRIADO | demanda | f7fffb77-ce30-4be7-8be9-08b2784fb308 | comprador | POST /api/v1/demandas |  |
| 17:29:26 | CANCELADO | demanda | f7fffb77-ce30-4be7-8be9-08b2784fb308 | comprador | DELETE /api/v1/demandas/f7fffb77-ce30-4be7-8be9-08b2784fb308 | O serviço não apaga: muda o status para CANCELADA. |
| 18:10:24 | criado |  | — |  |  |  |
| 18:11:39 | cancelado |  | — |  |  |  |
| 18:12:08 | criado |  | 6dbca355-56af-4efc-a184-fd31d5bc44b2 |  |  |  |
| 18:12:08 | cancelado |  | 6dbca355-56af-4efc-a184-fd31d5bc44b2 |  |  |  |
| 18:13:24 | criado |  | 6f618f81-52fb-47a3-9917-142dec033719 |  |  |  |
| 18:14:39 | cancelado |  | 6f618f81-52fb-47a3-9917-142dec033719 |  |  |  |
| 18:19:00 | criado |  | 0131e1ab-0670-41a0-bf4f-548c4f153d7a |  |  |  |
| 18:20:32 | cancelado |  | 0131e1ab-0670-41a0-bf4f-548c4f153d7a |  |  |  |
| 18:34:57 | criado |  | ae38efe4-ddc0-4281-9523-dc4e6813b13e |  |  |  |
| 18:41:22 | cancelado |  | ae38efe4-ddc0-4281-9523-dc4e6813b13e |  |  |  |
| 18:46:28 | criado |  | 43e3f730-56b2-42cd-a20f-05b8a7ce831d |  |  |  |
| 18:49:52 | cancelado |  | 43e3f730-56b2-42cd-a20f-05b8a7ce831d |  |  |  |
| 19:24:53 | criado |  | 751d5a88-380c-44d0-85da-d79b4c3c44b7 |  |  |  |
| 19:28:12 | cancelado |  | 751d5a88-380c-44d0-85da-d79b4c3c44b7 |  |  |  |
| 20:03:46 | criado |  | d19fc80e-10c0-467b-a342-17e90cb48ba6 |  |  |  |
| 20:07:21 | cancelado |  | d19fc80e-10c0-467b-a342-17e90cb48ba6 |  |  |  |
| 20:10:38 | criado |  | e08a0fcf-ffb4-44ed-870c-74c28a093187 |  |  |  |
| 20:13:53 | cancelado |  | e08a0fcf-ffb4-44ed-870c-74c28a093187 |  |  |  |
| 21:16:25 | CRIADO | demanda | 78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | comprador | POST /api/v1/demandas |  |
| 21:16:25 | CANCELADO | demanda | 78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | comprador | DELETE /api/v1/demandas/78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | O serviço não apaga: muda o status para CANCELADA. |
| 23:05:08 | CRIADO | demanda | 01007d5a-f053-41db-8cfc-e8c7a36b5a35 | comprador | POST /api/v1/demandas |  |
| 23:05:08 | CANCELADO | demanda | 01007d5a-f053-41db-8cfc-e8c7a36b5a35 | comprador | DELETE /api/v1/demandas/01007d5a-f053-41db-8cfc-e8c7a36b5a35 | O serviço não apaga: muda o status para CANCELADA. |

## 9. Metodologia e limitações
- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.