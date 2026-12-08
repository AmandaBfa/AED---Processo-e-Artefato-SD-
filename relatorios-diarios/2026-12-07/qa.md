# Relatório diário do grupo de QA
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-08 00:01</p>

Este relatório é interno: diz o que cada dupla precisa validar à mão a partir da rodada automática.

## Quadro geral
| Grupo | Situação | Commits no dia | Falhas | Dupla de QA |
|---|---|---|---|---|
| Autenticação | <span class='st-v'>APROVADO</span> | 31 | 0 | Kayky, Gabriel |
| Fornecimento e Produtos | <span class='st-v'>APROVADO</span> | 8 | 0 | Kayky, Gabriel |
| Mercado, Negociação e Pedidos | <span class='st-v'>APROVADO</span> | 12 | 0 | Igor, Igor |
| Compra e Demanda | <span class='st-r'>RECUSADO</span> | 0 | 4 | Igor, Igor |
| Logística/Transporte | <span class='st-r'>RECUSADO</span> | 7 | 16 | Lavínia, Nicole |
| UX/UI | <span class='st-a'>ATENÇÃO</span> | 7 | 0 | Lavínia, Nicole |
| Banco de Dados | <span class='st-v'>APROVADO</span> | 11 | 0 | Amanda, Antônio, Matheus |
| Infraestrutura | <span class='st-a'>ATENÇÃO</span> | 9 | 0 | Amanda, Antônio, Matheus |

## Kayky Momoli e Gabriel Jonas Lucio

### Autenticação — <span class='st-v'>APROVADO</span>
31 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/autenticacao.pdf`.

- [ ] Login, troca de empresa/perfil e saída com cada uma das 4 contas
- [ ] Senha errada várias vezes: a conta deve ser bloqueada
- [ ] Token vencido ou revogado deve dar 401

Registrar o resultado em `docs/Identity-Service/` com o commit testado, os passos, o esperado, o obtido e a evidência.

### Fornecimento e Produtos — <span class='st-v'>APROVADO</span>
8 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/fornecimento-produtos.pdf`.

- [ ] Cadastro de produto e de fornecimento pelo fornecedor
- [ ] Produto cadastrado aparece no Mercado (evento entre serviços)
- [ ] Reserva e atualização de estoque
- [ ] Montar a matriz de rastreabilidade (é o único grupo sem matriz)

Registrar o resultado em `docs/Sistema-MicServ-SD/` com o commit testado, os passos, o esperado, o obtido e a evidência.

## Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno

### Mercado, Negociação e Pedidos — <span class='st-v'>APROVADO</span>
12 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/mercado-negociacao-pedidos.pdf`.

- [ ] Fluxo oferta ou lance até virar pedido
- [ ] Transições de estado do pedido e casos recusados
- [ ] Comprador não vê pedido de outra empresa

Registrar o resultado em `docs/portal-b2b-mercado-negociacao-pedidos/` com o commit testado, os passos, o esperado, o obtido e a evidência.

### Compra e Demanda — <span class='st-r'>RECUSADO</span>
0 commit(s) no dia. 4 falha(s) automática(s). Relatório do grupo: `grupos/compra-demanda.pdf`.

- [ ] Confirmar a falha: **`GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER)** — Respondeu 500: Erro interno
- [ ] Confirmar a falha: **`GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER)** — Respondeu 500: Erro interno
- [ ] Confirmar a falha: **`GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER)** — Respondeu 500: Erro interno
- [ ] Confirmar a falha: **Comprador consegue criar uma demanda** — POST /api/v1/demandas respondeu 500: Erro interno
- [ ] Cadastro, alteração e cancelamento de demanda
- [ ] Validação de campos (UF, quantidade, unidade)
- [ ] Demanda criada aparece no Mercado

Registrar o resultado em `docs/portal-b2b-compra-demanda/` com o commit testado, os passos, o esperado, o obtido e a evidência.

## Lavínia Maria Moreira Silva e Nicole Gomes C Yssob

### Logística/Transporte — <span class='st-r'>RECUSADO</span>
7 commit(s) no dia. 16 falha(s) automática(s). Relatório do grupo: `grupos/logistica-transporte.pdf`.

- [ ] Confirmar a falha: **`GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `2dfecd6a4590ad50f59a9ab0cf1ab987`)
- [ ] Confirmar a falha: **`GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `0cd0ab602ba6e7081a41ab69876f604d`)
- [ ] Confirmar a falha: **`GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5fa3a985eab99390efa04aeb6b24071a`)
- [ ] Confirmar a falha: **`GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `707cc16e813c3131b7c434b4038514bc`)
- [ ] Confirmar a falha: **`GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `df2b50121d24cf34b6713cfdbac15b1b`)
- [ ] Confirmar a falha: **`GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `81e7e39b103a86ee2032909476091e15`)
- [ ] Confirmar a falha: **`GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `cbfc2f0a11131c1a413186fbd2a38520`)
- [ ] Confirmar a falha: **`GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER)** — Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5115b9083ac051d4e58c7f939a8ed0b2`)
- [ ] Mais 8 falha(s) no relatório do grupo
- [ ] Cotação, escolha e rastreio do frete
- [ ] Comportamento sem cotação disponível ou com dados inválidos
- [ ] Transportadora só vê as próprias entregas

Registrar o resultado em `docs/portal-b2b-logistica-transporte/` com o commit testado, os passos, o esperado, o obtido e a evidência.

### UX/UI — <span class='st-a'>ATENÇÃO</span>
7 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/ux-ui.pdf`.

- [ ] Navegação, formulários e mensagens de erro
- [ ] Uso em tela de celular
- [ ] Acessibilidade básica por teclado

Registrar o resultado em `docs/portal-b2b-UI-UX/` com o commit testado, os passos, o esperado, o obtido e a evidência.

## Amanda Barbosa Ferreira Agapito e Antônio Calixto da Silva e Matheus Silva Pains

### Banco de Dados — <span class='st-v'>APROVADO</span>
11 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/banco-de-dados.pdf`.

- [ ] Scripts de aceitação do BDSD em banco descartável
- [ ] Restrições de integridade e o critério CA-050

Registrar o resultado em `docs/BDSD/` com o commit testado, os passos, o esperado, o obtido e a evidência.

### Infraestrutura — <span class='st-a'>ATENÇÃO</span>
9 commit(s) no dia. 0 falha(s) automática(s). Relatório do grupo: `grupos/infraestrutura.pdf`.

- [ ] Saúde dos 9 serviços, brokers e banco
- [ ] Certificado HTTPS e tempo de resposta
- [ ] Horário de liga/desliga da AWS

Registrar o resultado em `docs/portal-b2b-kit-infra/` com o commit testado, os passos, o esperado, o obtido e a evidência.

## Dados criados no ambiente pelo QA
| Hora | Ação | Recurso | Id | Perfil | Rota | Observação |
|---|---|---|---|---|---|---|
| 23:32:38 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:33:36 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:40:05 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |
| 23:46:31 | TENTATIVA_SEM_CRIACAO | demanda | — | comprador | POST /api/v1/demandas | Erro interno |

## Lembretes
- A AWS liga às 09:50 e desliga às 00:00. Testes manuais só nesse intervalo.
- Falha marcada como **inconclusiva** não deve ser reportada ao grupo como defeito.
- Dados criados por teste levam o prefixo `QA-AUTO` e ficam no log `qa-diario/log-dados-criados.jsonl`.