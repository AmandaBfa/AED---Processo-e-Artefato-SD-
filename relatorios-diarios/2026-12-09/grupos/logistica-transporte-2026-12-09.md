# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 09/12/2026 (quarta-feira) · Gerado em: 2026-12-09 23:08 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 26 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 19:17 | `1a56b9b` | ArrozbR | feat: persistência no modelo 010 do banco do grupo de Banco, com ids UUID (L25) |
| 19:18 | `e5f4719` | ArrozbR | docs: ESP-LOG-001 1.14 e ESP-TRP-001 1.10 no modelo do banco do grupo de Banco |

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Falhou | Passou |
| `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Falhou | Passou |
| `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Falhou | Passou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).