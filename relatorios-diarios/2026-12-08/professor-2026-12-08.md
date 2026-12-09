# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 08/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 08/12/2026 (terça-feira), o grupo de QA executou a rodada automatizada no ambiente de integração da AWS. Os 8 grupos fizeram **15 commits** na branch principal. 9 de 9 microsserviços responderam à verificação de saúde. Das **118 verificações**, 94 passaram, 20 falharam, 3 pedem atenção e 1 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-v'>APROVADO</span> | 13 | 24 | 0 |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 1 | 18 | 0 |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 0 | 27 | 0 |
| Compra e Demanda | <span class='st-r'>RECUSADO</span> | 0 | 6 | 4 |
| Logística/Transporte | <span class='st-r'>RECUSADO</span> | 0 | 10 | 16 |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 0 | 5 | 0 |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 0 | 1 | 0 |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | 1 | 3 | 0 |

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

**Logística/Transporte** (16):

- `GET /api/v1/transportadoras`: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte.
- `GET /api/v1/logistica/entregas`: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte.
- `GET /api/v1/logistica/solicitacoes`: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte.

## 5. Evolução em relação ao dia anterior
- Corrigido desde ontem: **0**
- Quebrou desde ontem: **0**
- Verificações novas: **0**

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 13 | 28d1007 |
| Fornecimento e Produtos | 1 | 2010faa |
| Mercado, Negociação e Pedidos | 0 | 349225b |
| Compra e Demanda | 0 | f1586a2 |
| Logística/Transporte | 0 | 810f6af |
| UX/UI | 0 | b0e76c0 |
| Banco de Dados | 0 | ecb46be |
| Infraestrutura | 1 | 3b69e72 |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure><figure><img src='evidencias/login-administrador-contexto.png'><figcaption>login-administrador-contexto</figcaption></figure><figure><img src='evidencias/login-administrador.png'><figcaption>login-administrador</figcaption></figure><figure><img src='evidencias/login-vendedor.png'><figcaption>login-vendedor</figcaption></figure><figure><img src='evidencias/login-comprador-contexto.png'><figcaption>login-comprador-contexto</figcaption></figure><figure><img src='evidencias/login-comprador.png'><figcaption>login-comprador</figcaption></figure><figure><img src='evidencias/login-transportador.png'><figcaption>login-transportador</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 21:50:45 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |

## 9. Metodologia e limitações
- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.