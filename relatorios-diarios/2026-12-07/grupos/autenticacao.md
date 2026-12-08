# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-08 00:01 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **24 verificações** automáticas no ambiente da AWS de integração: 24 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 09:43 | `1692c24` | Matheus-Allvz | docs(state): record the NEW-10 test baseline (T-001) |
| 09:44 | `19007d4` | Matheus-Allvz | feat(login): PasswordHasher.TryParse and the hash-password subcommand (NEW-10, T-002) |
| 09:49 | `0a8c7b6` | Matheus-Allvz | feat(login): read and validate the first platform admin variables (NEW-10, T-003) |
| 09:56 | `536e383` | Matheus-Allvz | fix(login): TryParse requires the exact salt (16) and hash (32) sizes, so a truncated hash is not accepted (NE |
| 14:41 | `8aab40c` | Matheus-Allvz | feat(login): create the first platform admin at startup with a lock and audit (NEW-10, T-004) |
| 14:57 | `9fb0b4f` | Matheus-Allvz | feat(login): fail the startup on invalid first admin configuration and keep secrets out of the logs (NEW-10, T |
| 15:13 | `e832458` | Matheus-Allvz | feat(tenants): EP-19 POST /api/v1/economic-groups for PLATFORM_ADMIN (NEW-10, T-006) |
| 15:25 | `3d5a7f7` | Matheus-Allvz | feat(login): EP-20 POST /api/v1/platform/users for PLATFORM_ADMIN (NEW-10, T-007) |
| 15:35 | `4ee692c` | Matheus-Allvz | feat(login): EP-21 POST /api/v1/platform/users/{user_id}/temporary-password (NEW-10, T-008) |
| 15:47 | `eb964cc` | Matheus-Allvz | docs(openapi): document the NEW-10 routes and extend the drift test (NEW-10, T-009) |
| 16:04 | `07f5b01` | Matheus-Allvz | feat(service-accounts): create service accounts at startup from numbered variables (NEW-10, D-35, T-015) |
| 16:45 | `3d4ffb0` | Matheus-Allvz | test(carga): load the seed personas only through the API with a resumable state file (NEW-10, T-010) |
| 16:49 | `ff132fb` | Matheus-Allvz | docs(postman): load collection for the seed personas with resumable variables and folders for EP-19, EP-20 and |
| 16:53 | `a1387fd` | Matheus-Allvz | docs(operation): first admin, hash-password, load collection and G2 docs for EP-19/20/21 (NEW-10, T-012) |
| 16:56 | `aebf9a3` | Matheus-Allvz | docs(service-accounts): two-round procedure and SERVICE_ACCOUNT_BOOTSTRAP variables (NEW-10, D-35, T-017) |
| 16:57 | `7c3c92c` | Matheus-Allvz | docs(new-10): record the bootstrap admin feature - PRD, ADR-15, tasks, decisions D-32 to D-35 and addendum 6D |
| 18:16 | `4d4ed42` | Matheus-Allvz | test(infra): stop real service processes a test leaves running, so they do not leak into later tests (C-046) |
| 19:41 | `ed957da` | Matheus-Allvz | ci(bootstrap): manual workflow to write and remove the bootstrap variables in the AWS env file through SSM (NE |
| 19:47 | `4ecd46c` | Matheus-Allvz | docs(new-10): close the feature - canonical count 663, addendum 9 board and UT-6-09 (NEW-10, T-013) |
| 19:52 | `98f4148` | Matheus-Allvz | ci(bootstrap): keep only the latest backup and delete every backup when the block is removed (NEW-10, C-048) |
| 19:55 | `89b6bf6` | Matheus Alves | Merge pull request #42 from Matheus-Allvz/feat/ma/bootstrap-admin |
| 20:09 | `36a3bb9` | Matheus-Allvz | fix(ci): accept the base64 padding in the hash check of the bootstrap workflow (NEW-10, C-048) |
| 20:10 | `308ffa8` | Matheus Alves | Merge pull request #43 from Matheus-Allvz/fix/ma/bootstrap-env-hash-padding |
| 20:27 | `a903bf9` | Matheus-Allvz | fix(ci): run the remote bootstrap command under bash, since AWS-RunShellScript uses sh (NEW-10, C-048) |
| 20:32 | `db30843` | Matheus Alves | Merge pull request #44 from Matheus-Allvz/fix/ma/bootstrap-env-ssm-bash |
| 21:01 | `8431ad3` | Matheus-Allvz | docs(gateway): record the applied route rule for the NEW-10 prefixes and how it was verified (NEW-10, T-016) |
| 21:10 | `8f2c020` | Matheus-Allvz | docs(alignment): publish the real integration ids and the service account client_ids, without secrets (NEW-10, |
| 21:10 | `b88833f` | Matheus Alves | Merge pull request #45 from Matheus-Allvz/docs/ma/bootstrap-gateway-rule |
| 21:21 | `d8574d2` | Matheus-Allvz | docs(new-10): record the answer to Q-185, the injection mechanism of the bootstrap variables (NEW-10, T-014) |
| 21:28 | `d574a1b` | Matheus-Allvz | docs(new-10): say the team writes the bootstrap block through SSM instead of the infrastructure injecting it ( |
| 21:29 | `2367a13` | Matheus Alves | Merge pull request #46 from Matheus-Allvz/docs/ma/q185-answered |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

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