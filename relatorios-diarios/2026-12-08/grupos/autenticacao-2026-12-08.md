# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 08/12/2026 (terça-feira) · Gerado em: 2026-12-08 21:50 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **24 verificações** automáticas no ambiente da AWS de integração: 24 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 10:16 | `25465d7` | Matheus-Allvz | feat(playground): consume Identity on AWS with guided flow, first access and test options (C-071) |
| 10:25 | `236588b` | Matheus-Allvz | ci(pages): publish pages/ to the static folder served at pages-identity (C-073) |
| 10:26 | `059f21f` | Matheus Alves | Merge pull request #48 from Matheus-Allvz/feat/ma/front-testes-aws2 |
| 10:33 | `6a4197b` | Matheus-Allvz | ci(pages): sync pages/ to the static folder from deploy.sh; workflow only tests (C-073) |
| 10:33 | `3dce401` | Matheus Alves | Merge pull request #49 from Matheus-Allvz/feat/ma/pages-sync-deploy |
| 10:54 | `60b5186` | Matheus-Allvz | feat(playground): call AWS through the /aws-api proxy when served at pages-identity (C-074) |
| 10:55 | `e779258` | Matheus Alves | Merge pull request #50 from Matheus-Allvz/feat/ma/pages-aws-proxy |
| 11:03 | `80710fb` | Matheus-Allvz | fix(playground): bust the cached config.js import after the /aws-api change (C-074) |
| 11:03 | `4456a4e` | Matheus Alves | Merge pull request #51 from Matheus-Allvz/feat/ma/pages-cache-bust |
| 11:10 | `b80bbb3` | Matheus-Allvz | fix(playground): version every module import to drop the stale Cloudflare cache (C-074) |
| 11:10 | `eddf4cd` | Matheus Alves | Merge pull request #52 from Matheus-Allvz/feat/ma/pages-cache-bust2 |
| 13:38 | `93fa674` | Matheus-Allvz | fix(playground): fill {{...}} placeholders from the session and disable openapi on AWS (C-076) |
| 13:39 | `28d1007` | Matheus Alves | Merge pull request #53 from Matheus-Allvz/fix/ma/front-placeholders |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | `usuarios-service` responde à verificação de saúde | usuarios-service:8101 HTTP 200 |
| Passou | `/api/v1/auth/me` sem login responde 401 | Respondeu 401. |
| Passou | Login da conta **administrador** | Respondeu 200. |
| Passou | Conta **administrador** entra em Matriz B2B Integracao como BUYER | Respondeu 200.  |
| Passou | Conta **administrador** entra em Matriz B2B Integracao como SUPPLIER | Respondeu 200.  |
| Passou | Conta **administrador** entra em Matriz B2B Integracao como TENANT_ADMIN | Respondeu 200.  |
| Passou | Login da conta **vendedor** | Respondeu 200. |
| Passou | Conta **vendedor** entra em Matriz B2B Integracao como SUPPLIER | Respondeu 200.  |
| Passou | Login da conta **comprador** | Respondeu 200. |
| Passou | Conta **comprador** entra em Filial B2B Integracao como BUYER | Respondeu 200.  |
| Passou | Conta **comprador** entra em Matriz B2B Integracao como BUYER | Respondeu 200.  |
| Passou | Login da conta **transportador** | Respondeu 200. |
| Passou | Conta **transportador** entra em Transportadora B2B Integracao como CARRIER | Respondeu 200.  |
| Passou | `GET /api/v1/auth/me` como **administrador** (sem contexto) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **administrador** (Matriz B2B Integracao / BUYER) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **administrador** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **administrador** (Matriz B2B Integracao / TENANT_ADMIN) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **vendedor** (sem contexto) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **vendedor** (Matriz B2B Integracao / SUPPLIER) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **comprador** (sem contexto) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **comprador** (Filial B2B Integracao / BUYER) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **comprador** (Matriz B2B Integracao / BUYER) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **transportador** (sem contexto) | Respondeu 200. |
| Passou | `GET /api/v1/auth/me` como **transportador** (Transportadora B2B Integracao / CARRIER) | Respondeu 200. |

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).