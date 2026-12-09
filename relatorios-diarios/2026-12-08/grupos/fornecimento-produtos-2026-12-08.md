# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 08/12/2026 (terça-feira) · Gerado em: 2026-12-08 21:50 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **18 verificações** automáticas no ambiente da AWS de integração: 18 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 10:43 | `2010faa` | Davi Coelho de Alvarenga | Consome empresa_cadastrada no fornecimentos-service |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `fornecimentos-service` responde à verificação de saúde | fornecimentos-service:8103 HTTP 200 |
| Passou | `produtos-service` responde à verificação de saúde | produtos-service:8102 HTTP 200 |
| Passou | `/api/v1/produtos` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/fornecimentos` sem login responde 401 | Respondeu 401. |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 2 registro(s). |
| Passou | `GET /api/v1/produtos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200, 2 registro(s). |
| Passou | `GET /api/v1/produtos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200, 2 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200, 0 registro(s). |
| Passou | `GET /api/v1/produtos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200, 10 registro(s). |
| Passou | `GET /api/v1/fornecimentos` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O escopo CARRIER não tem permissão para esta operação. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).