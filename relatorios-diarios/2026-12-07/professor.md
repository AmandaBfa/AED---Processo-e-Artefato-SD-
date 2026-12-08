<div class='capa'>
<p class='inst'>PONTIFÍCIA UNIVERSIDADE CATÓLICA DE GOIÁS<br>ESCOLA POLITÉCNICA E DE ARTES / CIÊNCIA DA COMPUTAÇÃO<br>SISTEMAS DISTRIBUÍDOS</p>
<p class='autores'>AMANDA BARBOSA FERREIRA AGAPITO<br>MATHEUS SILVA PAINS<br>ANTÔNIO CALIXTO DA SILVA<br>GABRIEL JONAS LUCIO<br>IGOR NASCIMENTO BALDUÍNO<br>IGOR SANTOS CHEDIACK PIMENTA BUENO<br>KAYKY MOMOLI<br>LAVÍNIA MARIA MOREIRA SILVA<br>NICOLE GOMES C YSSOB</p>
<h1 class='titulo'>STATUS REPORT DIÁRIO DE QA: PORTAL B2B DISTRIBUÍDO</h1>
<p class='sub'>Rodada automatizada de 07/12/2026</p>
<p class='prof'>Professor: André Luiz Barreto Esperidião</p>
<p class='local'>GOIÂNIA<br>2026</p></div>

## 1. Resumo
Em 07/12/2026 (segunda-feira), o grupo de QA executou a rodada automatizada no ambiente de integração da AWS. Os 8 grupos fizeram **85 commits** na branch principal. 9 de 9 microsserviços responderam à verificação de saúde. Das **118 verificações**, 94 passaram, 20 falharam, 3 pedem atenção e 1 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | 🟢 Verde | 31 | 24 | 0 |
| Fornecimento e Produtos | 🟢 Verde | 8 | 18 | 0 |
| Mercado, Negociação e Pedidos | 🟢 Verde | 12 | 27 | 0 |
| Compra e Demanda | 🔴 Vermelho | 0 | 6 | 4 |
| Logística/Transporte | 🔴 Vermelho | 7 | 10 | 16 |
| UX/UI | 🟡 Amarelo | 7 | 5 | 0 |
| Banco de Dados | 🟢 Verde | 11 | 1 | 0 |
| Infraestrutura | 🟡 Amarelo | 9 | 3 | 0 |

**Critério:** vermelho quando há ao menos uma falha; amarelo quando há ponto de atenção ou teste inconclusivo; verde quando tudo passou.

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
Primeiro relatório da série: serve de linha de base para os próximos dias.

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 31 | 2367a13 |
| Fornecimento e Produtos | 8 | a9eac37 |
| Mercado, Negociação e Pedidos | 12 | 349225b |
| Compra e Demanda | 0 | f1586a2 |
| Logística/Transporte | 7 | 810f6af |
| UX/UI | 7 | b0e76c0 |
| Banco de Dados | 11 | ecb46be |
| Infraestrutura | 9 | e68f5a1 |

## 7. Evidências
**Figura — inicio-desktop**

![inicio-desktop](evidencias/inicio-desktop.png)

**Figura — inicio-celular**

![inicio-celular](evidencias/inicio-celular.png)

**Figura — login-administrador-contexto**

![login-administrador-contexto](evidencias/login-administrador-contexto.png)

**Figura — login-administrador**

![login-administrador](evidencias/login-administrador.png)

**Figura — login-vendedor**

![login-vendedor](evidencias/login-vendedor.png)

**Figura — login-comprador-contexto**

![login-comprador-contexto](evidencias/login-comprador-contexto.png)

**Figura — login-comprador**

![login-comprador](evidencias/login-comprador.png)

**Figura — login-transportador**

![login-transportador](evidencias/login-transportador.png)

## 8. Dados criados pelo QA no ambiente
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 23:32:38 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:33:36 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:40:05 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |

## 9. Metodologia e limitações
- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.