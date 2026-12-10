# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 09/12/2026 (quarta-feira) · Gerado em: 2026-12-09 23:08 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **27 verificações** automáticas no ambiente da AWS de integração: 27 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `mercado-service` responde à verificação de saúde | mercado-service:8105 HTTP 200 |
| Passou | `pedidos-service` responde à verificação de saúde | pedidos-service:8107 HTTP 200 |
| Passou | `negociacao-service` responde à verificação de saúde | negociacao-service:8106 HTTP 200 |
| Passou | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/negociacoes` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/pedidos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/pedidos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/negociacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/pedidos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/mercado/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/negociacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |
| Passou | `GET /api/v1/pedidos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Você não tem permissão para esta operação. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).