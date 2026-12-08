# Relatório diário de QA — Logística/Transporte
**Dia:** 07/12/2026 (segunda-feira) · **Gerado em:** 2026-12-07 23:40 · **Repositório:** `ArrozbR/portal-b2b-logistica-transporte`
**Responsáveis no QA:** Lavínia Maria Moreira Silva, Nicole Gomes C Yssob

## Resumo
**Situação:** 🔴 Vermelho

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 10 passaram, 16 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Cada item abaixo traz como reproduzir. Quando há `correlation_id`, ele permite achar o erro nos logs do serviço (CloudWatch).

1. **`GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e9f85479b5a922abc46c555fde720566`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/transportadoras
2. **`GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `d58cf740b3cf06dc1ef93b51c948aea6`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/logistica/entregas
3. **`GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `f905a9a32a6161b57dbf16bd95d2d1f2`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/logistica/solicitacoes
4. **`GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `dc9f59a333089b3f9341cea09d8a6e70`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/transportadoras
5. **`GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `148032fd838c2e6494efa4ffe6baec65`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/logistica/entregas
6. **`GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ce7047606ac7eb1fe5930d1be80787f7`)
   - Como reproduzir: Login como administrador, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/logistica/solicitacoes
7. **`GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `673bffb60008bf9ff3f84ef03ad23cd9`)
   - Como reproduzir: Login como vendedor, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/transportadoras
8. **`GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `4f2169b00852ab23e0bc960501096efe`)
   - Como reproduzir: Login como vendedor, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/logistica/entregas
9. **`GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `140683d7be85644e2efb37f0f1dd710e`)
   - Como reproduzir: Login como vendedor, entrar em Matriz B2B Integracao / SUPPLIER, chamar GET /api/v1/logistica/solicitacoes
10. **`GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `7780daf5bba0f8d2629ee715e74a7c36`)
   - Como reproduzir: Login como comprador, entrar em Filial B2B Integracao / BUYER, chamar GET /api/v1/transportadoras
11. **`GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `646abd8022b7b04959ad5db1a156ae58`)
   - Como reproduzir: Login como comprador, entrar em Filial B2B Integracao / BUYER, chamar GET /api/v1/logistica/entregas
12. **`GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ff333333e54efea17c568258ff1a807d`)
   - Como reproduzir: Login como comprador, entrar em Filial B2B Integracao / BUYER, chamar GET /api/v1/logistica/solicitacoes
13. **`GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `281eb2e271b631819b328c1619448d02`)
   - Como reproduzir: Login como comprador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/transportadoras
14. **`GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `46ac55fd93b947054bc7dc197d642384`)
   - Como reproduzir: Login como comprador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/logistica/entregas
15. **`GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ce2e5dc88f8ac7b174fc798b73b64a1a`)
   - Como reproduzir: Login como comprador, entrar em Matriz B2B Integracao / BUYER, chamar GET /api/v1/logistica/solicitacoes
16. **`GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER)**
   - Resultado: Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `4e02d06c34e1340e2a8e08ea7a426f67`)
   - Como reproduzir: Login como transportador, entrar em Transportadora B2B Integracao / CARRIER, chamar GET /api/v1/transportadoras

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
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e9f85479b5a922abc46c555fde720566`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `d58cf740b3cf06dc1ef93b51c948aea6`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `f905a9a32a6161b57dbf16bd95d2d1f2`) |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `dc9f59a333089b3f9341cea09d8a6e70`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `148032fd838c2e6494efa4ffe6baec65`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ce7047606ac7eb1fe5930d1be80787f7`) |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Falhou | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `673bffb60008bf9ff3f84ef03ad23cd9`) |
| Falhou | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `4f2169b00852ab23e0bc960501096efe`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `140683d7be85644e2efb37f0f1dd710e`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `7780daf5bba0f8d2629ee715e74a7c36`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `646abd8022b7b04959ad5db1a156ae58`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ff333333e54efea17c568258ff1a807d`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `281eb2e271b631819b328c1619448d02`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `46ac55fd93b947054bc7dc197d642384`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ce2e5dc88f8ac7b174fc798b73b64a1a`) |
| Falhou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `4e02d06c34e1340e2a8e08ea7a426f67`) |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).