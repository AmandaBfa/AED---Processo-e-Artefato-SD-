# STATUS REPORT DIÁRIO DE QA — PORTAL B2B DISTRIBUÍDO — 12/12/2026
<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião<br>Grupo de QA: Amanda Barbosa Ferreira Agapito, Matheus Silva Pains, Antônio Calixto da Silva, Gabriel Jonas Lucio, Igor Nascimento Balduíno, Igor Santos Chediack Pimenta Bueno, Kayky Momoli, Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## 1. Resumo
Em 12/12/2026 (sábado), a rodada automatizada do QA (scripts criados e executados pelo Claude, agente de IA) testou o ambiente de integração da AWS e o banco recriado do zero. Os 8 grupos fizeram **0 commits** na branch principal. 0 de 9 microsserviços responderam à verificação de saúde. Das **37 verificações**, 1 passaram, 18 falharam, 4 pedem atenção e 14 ficaram inconclusivas ou sem teste automático.

## 2. Situação por grupo
| Grupo | Situação | Commits | Passou | Falhou |
|---|---|---|---|---|
| Autenticação | <span class='st-r'>RECUSADO</span> | 0 | 0 | 8 |
| Fornecimento e Produtos | <span class='st-r'>RECUSADO</span> | 0 | 0 | 2 |
| Mercado, Negociação e Pedidos | <span class='st-r'>RECUSADO</span> | 0 | 0 | 3 |
| Compra e Demanda | <span class='st-r'>RECUSADO</span> | 0 | 0 | 1 |
| Logística/Transporte | <span class='st-r'>RECUSADO</span> | 0 | 0 | 3 |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 0 | 1 | 0 |
| Banco de Dados | <span class='st-a'>ATENÇÃO</span> | 0 | 0 | 0 |
| Infraestrutura | <span class='st-r'>RECUSADO</span> | 0 | 0 | 1 |

**Critério:** RECUSADO quando há ao menos uma falha; ATENÇÃO quando há ponto de atenção ou teste inconclusivo; APROVADO quando tudo passou.

## 3. Integração entre os serviços
| Item | Situação |
|---|---|
| Banco PostgreSQL (RDS) | Inconclusivo |
| Mensageria Redpanda (Kafka) | Inconclusivo |
| Microsserviços no ar | 0 de 9 |
| Login com as contas de teste | 0 de 4 |
| Troca de empresa e perfil | 0 de 0 |
| Gravar dados de negócio (criar demanda) | Não testado |
| Login pelo portal web | 0 de 4 contas |
| Portal web mostra dados das APIs | Sim |

## 4. Principais falhas encontradas
**Autenticação** (8):

- `/api/v1/auth/me` sem login responde 401: Respondeu 403.
- Login da conta **administrador**: Respondeu 403.
- Login da conta **vendedor**: Respondeu 403.
- Login da conta **comprador**: Respondeu 403.
- Login da conta **transportador**: Respondeu 403.
- Login recusa payloads de SQL Injection sem erro 500: Respostas inesperadas: "' OR '1'='1" -> 403, "admin'--" -> 403, 'a" OR ""="a' -> 403
- Login recusa JSON malformado com 400/422 (sem erro 500): Respondeu 403.
- API recusa token malformado e JWT com alg:none (401): Respostas inesperadas: malformado -> 403, alg:none -> 403

**Fornecimento e Produtos** (2):

- `/api/v1/produtos` sem login responde 401: Respondeu 403.
- `/api/v1/fornecimentos` sem login responde 401: Respondeu 403.

**Mercado, Negociação e Pedidos** (3):

- `/api/v1/mercado/negociacoes` sem login responde 401: Respondeu 403.
- `/api/v1/negociacoes` sem login responde 401: Respondeu 403.
- `/api/v1/pedidos` sem login responde 401: Respondeu 403.

**Compra e Demanda** (1):

- `/api/v1/demandas` sem login responde 401: Respondeu 403.

**Logística/Transporte** (3):

- `/api/v1/transportadoras` sem login responde 401: Respondeu 403.
- `/api/v1/logistica/entregas` sem login responde 401: Respondeu 403.
- `/api/v1/logistica/solicitacoes` sem login responde 401: Respondeu 403.

**Infraestrutura** (1):

- `/.well-known/jwks.json` está publicado: Respondeu 403.

## 5. Evolução em relação ao dia anterior
- Corrigido desde ontem: **0**
- Quebrou desde ontem: **0**
- Verificações novas: **0**

## 6. Commits por grupo no dia
| Grupo | Commits | Último commit |
|---|---|---|
| Autenticação | 0 | — |
| Fornecimento e Produtos | 0 | — |
| Mercado, Negociação e Pedidos | 0 | — |
| Compra e Demanda | 0 | — |
| Logística/Transporte | 0 | — |
| UX/UI | 0 | — |
| Banco de Dados | 0 | — |
| Infraestrutura | 0 | — |

## 7. Evidências
<div class='grade'><figure><img src='evidencias/inicio-desktop.png'><figcaption>inicio-desktop</figcaption></figure><figure><img src='evidencias/inicio-celular.png'><figcaption>inicio-celular</figcaption></figure></div>

## 8. Dados criados pelo QA no ambiente
Nenhum dado foi criado pelo QA neste dia.

## 9. Metodologia e limitações
- A rodada da AWS roda às 23:00, porque o ambiente é desligado às 00:00. Os relatórios do dia são gerados às 00:01.
- São testadas as 4 contas de teste fornecidas pelo grupo de Autenticação, em todas as empresas e perfis de cada uma.
- Os testes são caixa-preta (pelas APIs públicas). Senhas e tokens não são gravados.
- Resultados inconclusivos (ambiente fora do ar, tempo esgotado) não são contados como defeito do grupo.
- Testes de carga, de segurança aprofundada e avaliação visual seguem manuais, feitos pelas duplas de QA.

Relatórios detalhados de cada grupo: pasta `grupos/` deste dia.