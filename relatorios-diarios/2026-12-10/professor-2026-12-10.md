# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 10/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## 1. Resumo
Em 10/12/2026 (quinta-feira), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente da AWS e o banco recriado do zero. 9 de 9 microsserviços responderam a chamadas com login. Os 8 grupos fizeram **104 commits** na branch principal. Das **167 verificações**, 159 passaram, 0 falharam, 6 pedem atenção e 2 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 26 | 32 | 0 |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 4 | 19 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 8 | 27 | 0 |
| Compra e Demanda | <span class='st-v'>APROVADO</span> | 4 | 10 | 0 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 7 | 26 | 0 |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 30 | 10 | 0 |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 14 | 25 | 0 |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | 11 | 10 | 0 |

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
| Portal web mostra dados das APIs | Em parte: A faixa ainda diz que os dados são fictícios, mas Produtos e Fornecimentos, Pedidos, Fretes, Demanda já vêm das APIs; Mercado, Negociações ainda não. |

## 4. Principais falhas encontradas
Nenhuma falha automática neste dia.

## 5. Evolução
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 104 | 159 | 0 | 6 | 2 | 5 <span class='st-v'>APROVADO</span> · 3 <span class='st-a'>ATENÇÃO</span> |

Em relação ao último teste válido de cada item:

- Corrigido: **6** — `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER); `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER); `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER); Tela de entrada carrega todos os arquivos; Comprador consegue criar uma demanda; Gateway envia cabeçalhos básicos de segurança HTTP
- Quebrou: **0**
- Verificações novas: **38**

### Erros por grupo
| Grupo | Testes: abertos | Testes: corrigidos | Registro do QA: abertos / resolvidos | Issues abertas | Issues fechadas no dia |
|---|---|---|---|---|---|
| Autenticação | 1 | 0 | — | 3 | 1 |
| Fornecimento e Produtos | 0 | 0 | — | 4 | 2 |
| Mercado, Negociação e Pedidos | 0 | 0 | — | 9 | 5 |
| Compra e Demanda | 0 | 4 | — | 1 | 4 |
| Logística/Transporte | 0 | 16 | 3 / 5 | 4 | 1 |
| UX/UI | 3 | 1 | 16 / 9 | 10 | 2 |
| Banco de Dados | 0 | 0 | 0 / 1 | 3 | 1 |
| Infraestrutura | 1 | 1 | — | 1 | 6 |

### Erros graves em aberto
Nenhum.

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
| Infraestrutura | 11 | 7b50c67 |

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
| 18:10:24 | CRIADO | demanda | — |  | video_demo.py |  |
| 18:11:39 | CANCELADO | demanda | — |  | video_demo.py |  |
| 18:12:08 | CRIADO | demanda | 6dbca355-56af-4efc-a184-fd31d5bc44b2 |  | diagnóstico manual do vídeo (Claude) |  |
| 18:12:08 | CANCELADO | demanda | 6dbca355-56af-4efc-a184-fd31d5bc44b2 |  | diagnóstico manual do vídeo (Claude) |  |
| 18:13:24 | CRIADO | demanda | 6f618f81-52fb-47a3-9917-142dec033719 |  | video_demo.py |  |
| 18:14:39 | CANCELADO | demanda | 6f618f81-52fb-47a3-9917-142dec033719 |  | video_demo.py |  |
| 18:19:00 | CRIADO | demanda | 0131e1ab-0670-41a0-bf4f-548c4f153d7a |  | video_demo.py |  |
| 18:20:32 | CANCELADO | demanda | 0131e1ab-0670-41a0-bf4f-548c4f153d7a |  | video_demo.py |  |
| 18:34:57 | CRIADO | demanda | ae38efe4-ddc0-4281-9523-dc4e6813b13e |  | video_demo.py |  |
| 18:41:22 | CANCELADO | demanda | ae38efe4-ddc0-4281-9523-dc4e6813b13e |  | video_demo.py |  |
| 18:46:28 | CRIADO | demanda | 43e3f730-56b2-42cd-a20f-05b8a7ce831d |  | video_demo.py |  |
| 18:49:52 | CANCELADO | demanda | 43e3f730-56b2-42cd-a20f-05b8a7ce831d |  | video_demo.py |  |
| 19:24:53 | CRIADO | demanda | 751d5a88-380c-44d0-85da-d79b4c3c44b7 |  | video_demo.py |  |
| 19:28:12 | CANCELADO | demanda | 751d5a88-380c-44d0-85da-d79b4c3c44b7 |  | video_demo.py |  |
| 20:03:46 | CRIADO | demanda | d19fc80e-10c0-467b-a342-17e90cb48ba6 |  | video_demo.py |  |
| 20:07:21 | CANCELADO | demanda | d19fc80e-10c0-467b-a342-17e90cb48ba6 |  | limpeza manual após falha de rede no video_demo.py (Claude) |  |
| 20:10:38 | CRIADO | demanda | e08a0fcf-ffb4-44ed-870c-74c28a093187 |  | video_demo.py |  |
| 20:13:53 | CANCELADO | demanda | e08a0fcf-ffb4-44ed-870c-74c28a093187 |  | video_demo.py |  |
| 21:16:25 | CRIADO | demanda | 78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | comprador | POST /api/v1/demandas |  |
| 21:16:25 | CANCELADO | demanda | 78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | comprador | DELETE /api/v1/demandas/78b0b6b2-9ded-4c9d-aa64-249ca061e8fb | O serviço não apaga: muda o status para CANCELADA. |
| 23:05:08 | CRIADO | demanda | 01007d5a-f053-41db-8cfc-e8c7a36b5a35 | comprador | POST /api/v1/demandas |  |
| 23:05:08 | CANCELADO | demanda | 01007d5a-f053-41db-8cfc-e8c7a36b5a35 | comprador | DELETE /api/v1/demandas/01007d5a-f053-41db-8cfc-e8c7a36b5a35 | O serviço não apaga: muda o status para CANCELADA. |

## 9. Metodologia e limitações
- A rodada automática é às 23:00, porque o ambiente é desligado às 00:00. Quando há uma rodada extra durante o dia, ela é refeita às 23:00.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.