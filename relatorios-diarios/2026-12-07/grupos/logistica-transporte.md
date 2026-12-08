# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-08 00:01 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 10 passaram, 16 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | 2dfecd6a4590ad50f59a9ab0cf1ab987 |
| 2 | `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | 0cd0ab602ba6e7081a41ab69876f604d |
| 3 | `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | 5fa3a985eab99390efa04aeb6b24071a |
| 4 | `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 707cc16e813c3131b7c434b4038514bc |
| 5 | `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | df2b50121d24cf34b6713cfdbac15b1b |
| 6 | `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 81e7e39b103a86ee2032909476091e15 |
| 7 | `GET /api/v1/transportadoras` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | cbfc2f0a11131c1a413186fbd2a38520 |
| 8 | `GET /api/v1/logistica/entregas` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 5115b9083ac051d4e58c7f939a8ed0b2 |
| 9 | `GET /api/v1/logistica/solicitacoes` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 403970441faf1368f3e41f6b12255a77 |
| 10 | `GET /api/v1/transportadoras` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | d664274991a7de5707eb8075c759d0c1 |
| 11 | `GET /api/v1/logistica/entregas` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | f39c0087838ee90887d4e972cf0084c9 |
| 12 | `GET /api/v1/logistica/solicitacoes` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | 46d41606463baa77da205c1adcfae8ac |
| 13 | `GET /api/v1/transportadoras` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | bfcb7b459367f866a1620621831c15f6 |
| 14 | `GET /api/v1/logistica/entregas` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | e94313a14f9fcc4c6729ae67aa9fd010 |
| 15 | `GET /api/v1/logistica/solicitacoes` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | 395b7e39e452c6430b5b63da9166d1df |
| 16 | `GET /api/v1/transportadoras` como transportador (Transportadora B2B Integracao / CARRIER) | 500 erro interno | e89f4486d250a4e75d75217e574f2717 |

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 10:33 | `1b9aaea` | ArrozbR | fix: versões exatas das dependências em comum/versoes-fixas.txt, usadas pelos Dockerfiles (BUG-LOG-001) |
| 10:33 | `e9f702f` | ArrozbR | feat: JWKS injetado pela AWS (JWT_JWKS_URL) tentado primeiro e rota /health/live |
| 10:33 | `b55c055` | ArrozbR | docs: rodada de QA de 04/12, L24 e L25, ADR-031, ESP-LOG-001 1.12, ESP-TRP-001 1.8 e explicação 23 |
| 10:45 | `5389995` | ArrozbR | ci: deploy no modelo novo da Infra (testes, Trivy e rolling update app1 → app2) e pacotes do Debian atualizado |
| 10:45 | `ed49fe9` | ArrozbR | docs: deploy com Trivy e rolling update e decisão de esperar o grupo de Banco (L25) |
| 10:53 | `5d3a367` | ArrozbR | feat: GET /api/v1/auth/me no Identity falso, como no Identity-Service (pedido do UX) |
| 10:53 | `810f6af` | ArrozbR | docs: /auth/me do Identity falso na explicação 23 e no relatório |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `2dfecd6a4590ad50f59a9ab0cf1ab987`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `0cd0ab602ba6e7081a41ab69876f604d`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5fa3a985eab99390efa04aeb6b24071a`) |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `707cc16e813c3131b7c434b4038514bc`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `df2b50121d24cf34b6713cfdbac15b1b`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `81e7e39b103a86ee2032909476091e15`) |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Falhou | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `cbfc2f0a11131c1a413186fbd2a38520`) |
| Falhou | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5115b9083ac051d4e58c7f939a8ed0b2`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `403970441faf1368f3e41f6b12255a77`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `d664274991a7de5707eb8075c759d0c1`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `f39c0087838ee90887d4e972cf0084c9`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `46d41606463baa77da205c1adcfae8ac`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `bfcb7b459367f866a1620621831c15f6`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e94313a14f9fcc4c6729ae67aa9fd010`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `395b7e39e452c6430b5b63da9166d1df`) |
| Falhou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e89f4486d250a4e75d75217e574f2717`) |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).