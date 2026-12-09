# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 08/12/2026 (terça-feira) · Gerado em: 2026-12-08 21:50 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **26 verificações** automáticas no ambiente da AWS de integração: 10 passaram, 16 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | 26ed379959e2c24c7e6b36938676cbfc |
| 2 | `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | 22cc30c9d2d6ed63a57bdf4bcd5891ca |
| 3 | `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / BUYER) | 500 erro interno | e0e4664b558423da5afa25d521c7615a |
| 4 | `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 8a3479ca79406ff91aba07910aee3453 |
| 5 | `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | e880bcaea536f3be52937dd2c0c3cc16 |
| 6 | `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 7afd8963abb3bf81ba0e65fedf725ea4 |
| 7 | `GET /api/v1/transportadoras` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | b01299bea39d99f75ee512ba36a433a4 |
| 8 | `GET /api/v1/logistica/entregas` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | b5b22982b6c4388b2aef9cf842cb1dcf |
| 9 | `GET /api/v1/logistica/solicitacoes` como vendedor (Matriz B2B Integracao / SUPPLIER) | 500 erro interno | 5f5acc470afbee01448f2163e8fc322a |
| 10 | `GET /api/v1/transportadoras` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | 576d995dd22f1de934fcc51ac217a374 |
| 11 | `GET /api/v1/logistica/entregas` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | 2b5126f8c554a89056381fc1c6bf7a5f |
| 12 | `GET /api/v1/logistica/solicitacoes` como comprador (Filial B2B Integracao / BUYER) | 500 erro interno | 750b2b940b057eb132f3b92179288519 |
| 13 | `GET /api/v1/transportadoras` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | bf849196e2a1aba8bc99d7f7f81cb51c |
| 14 | `GET /api/v1/logistica/entregas` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | a7f34bd04f271f96bb4012c3be70b3db |
| 15 | `GET /api/v1/logistica/solicitacoes` como comprador (Matriz B2B Integracao / BUYER) | 500 erro interno | 5c3914ae02cd00efbc8c2abb5626d768 |
| 16 | `GET /api/v1/transportadoras` como transportador (Transportadora B2B Integracao / CARRIER) | 500 erro interno | ad2a6111baadcf4c101101d84e190058 |

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `logistica-service` responde à verificação de saúde | logistica-service:8108 HTTP 200 |
| Passou | `transportadoras-service` responde à verificação de saúde | transportadoras-service:8109 HTTP 200 |
| Passou | `/api/v1/transportadoras` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/entregas` sem login responde 401 | Respondeu 401. |
| Passou | `/api/v1/logistica/solicitacoes` sem login responde 401 | Respondeu 401. |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `26ed379959e2c24c7e6b36938676cbfc`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `22cc30c9d2d6ed63a57bdf4bcd5891ca`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e0e4664b558423da5afa25d521c7615a`) |
| Falhou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `8a3479ca79406ff91aba07910aee3453`) |
| Falhou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `e880bcaea536f3be52937dd2c0c3cc16`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `7afd8963abb3bf81ba0e65fedf725ea4`) |
| Passou | `GET /api/v1/transportadoras` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/entregas` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Acesso negado a esse perfil (403): O escopo TENANT_ADMIN administra a empresa e não usa o módulo de logística. Troque o contexto para BUYER, SUPPLIER ou CARRIER. |
| Falhou | `GET /api/v1/transportadoras` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `b01299bea39d99f75ee512ba36a433a4`) |
| Falhou | `GET /api/v1/logistica/entregas` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `b5b22982b6c4388b2aef9cf842cb1dcf`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5f5acc470afbee01448f2163e8fc322a`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `576d995dd22f1de934fcc51ac217a374`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `2b5126f8c554a89056381fc1c6bf7a5f`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `750b2b940b057eb132f3b92179288519`) |
| Falhou | `GET /api/v1/transportadoras` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `bf849196e2a1aba8bc99d7f7f81cb51c`) |
| Falhou | `GET /api/v1/logistica/entregas` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `a7f34bd04f271f96bb4012c3be70b3db`) |
| Falhou | `GET /api/v1/logistica/solicitacoes` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `5c3914ae02cd00efbc8c2abb5626d768`) |
| Falhou | `GET /api/v1/transportadoras` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 500: Ocorreu um erro inesperado. Informe o correlationId ao suporte. (correlation_id `ad2a6111baadcf4c101101d84e190058`) |
| Passou | `GET /api/v1/logistica/entregas` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |
| Passou | `GET /api/v1/logistica/solicitacoes` como **transportador** (Transportadora B2B Integracao / CARRIER) | Acesso negado a esse perfil (403): O perfil 'transportadora' não pode usar esta rota. Perfis permitidos: comprador, fornecedor, admin. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).