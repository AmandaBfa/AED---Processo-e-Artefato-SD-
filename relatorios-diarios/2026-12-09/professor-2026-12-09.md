# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 09/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 09/12/2026 (quarta-feira), o grupo de QA executou a rodada automatizada no ambiente de integração da AWS. Os 8 grupos fizeram **25 commits** na branch principal. 9 de 9 microsserviços responderam à verificação de saúde. Das **129 verificações**, 119 passaram, 4 falharam, 5 pedem atenção e 1 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-a'>ATENÇÃO</span> | 14 | 32 | 0 |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 1 | 19 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 0 | 27 | 0 |
| Compra e Demanda | <span class='st-r'>RECUSADO</span> | 0 | 6 | 4 |
| Logística/Transporte | <span class='st-v'>APROVADO</span> | 2 | 26 | 0 |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 0 | 5 | 0 |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 8 | 1 | 0 |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | 0 | 3 | 0 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Passou |
| Mensageria Redpanda (Kafka) | Passou |
| Microsserviços no ar | 9 de 9 |
| Login com as contas de teste | 4 de 4 |
| Troca de empresa e perfil | 7 de 7 |
| Gravar dados de negócio (criar demanda) | Falhou |
| Login pelo portal web | 4 de 4 contas |
| Portal web mostra dados das APIs | Não: dados de negócio ainda fictícios |

## 4. Principais falhas encontradas
**Compra e Demanda** (4):

- `GET /api/v1/demandas`: Respondeu 500: Erro interno
- Comprador consegue criar uma demanda: POST /api/v1/demandas respondeu 500: Erro interno

## 5. Evolução em relação ao dia anterior
- Corrigido desde ontem: **16**
- Quebrou desde ontem: **0**
- Verificações novas: **11**

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 14 | 25eb8e4 |
| Fornecimento e Produtos | 1 | 5fa0f9a |
| Mercado, Negociação e Pedidos | 0 | 349225b |
| Compra e Demanda | 0 | f1586a2 |
| Logística/Transporte | 2 | e5f4719 |
| UX/UI | 0 | b0e76c0 |
| Banco de Dados | 8 | ee0e2e0 |
| Infraestrutura | 0 | 3b69e72 |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 20:48:20 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:02:02 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |

## 9. Metodologia e limitações
- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.