# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-07 23:49 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **10 verificações** automáticas no ambiente da AWS de integração: 6 passaram, 4 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | — |
| 2 | `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | — |
| 3 | `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | — |
| 4 | Comprador consegue criar uma demanda | POST /api/v1/demandas respondeu 500: Erro interno | — |

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `demanda-service` responde à verificação de saúde | demanda-service:8104 HTTP 200 |
| Passou | `/api/v1/demandas` sem login responde 401 | Respondeu 401. |
| Falhou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Erro interno |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Passou | `GET /api/v1/demandas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Falhou | `GET /api/v1/demandas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Erro interno |
| Falhou | `GET /api/v1/demandas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Erro interno |
| Passou | `GET /api/v1/demandas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): Escopo BUYER exigido |
| Falhou | Comprador consegue criar uma demanda | POST /api/v1/demandas respondeu 500: Erro interno |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).