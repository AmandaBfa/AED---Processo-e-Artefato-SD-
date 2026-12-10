# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 09/12/2026 (quarta-feira) · Gerado em: 2026-12-09 23:08 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Foram feitas **33 verificações** automáticas no ambiente da AWS de integração: 32 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 21:21 | `e19e2bc` | Matheus-Allvz | docs: record NEW-11 to NEW-13, D-36 to D-38 and mark NEW-09 as implemented and published |
| 21:21 | `346586c` | Matheus-Allvz | docs(new-12,new-13): track the tasks.md of features 004 and 005 as written by the planning |
| 21:21 | `16bc133` | Matheus-Allvz | docs(new-11): track the 003 tasks and cancel T-006 to T-012, revoked by D-37 |
| 21:21 | `196039e` | Matheus-Allvz | docs(specs): mark the finished tasks of features 001 and 002 as done |
| 21:21 | `e687211` | Matheus-Allvz | chore: ignore the Aracne state folders and keep the spec folder tracked |
| 21:21 | `f523db0` | Matheus-Allvz | docs(aracne): track the PRDs, ADRs, tasks and board cards of features 001 and 003 to 006 |
| 21:21 | `9f92f87` | Matheus-Allvz | Merge remote-tracking branch 'origin/main' into feat/ma/esqueci-senha-email |
| 21:23 | `3123ab5` | Matheus Alves | Merge pull request #54 from Matheus-Allvz/docs/ma/q185-answered |
| 21:27 | `5c41351` | Matheus-Allvz | feat(playground): label environments PRD (AWS, integração) and VPS (legado) (C-078, Q-5) |
| 21:29 | `f5c9ccc` | Matheus Alves | Merge pull request #56 from Matheus-Allvz/fix/ma/front-sem-credenciais |
| 21:36 | `3c2e89e` | Matheus-Allvz-Actuar | docs: replace the old demo password with a placeholder |
| 21:36 | `64eb3ff` | Matheus Alves | Merge pull request #57 from Matheus-Allvz/docs/c-081-troca-senha-demo |
| 21:43 | `2467b2a` | Matheus-Allvz | Merge origin/main into feat/ma/esqueci-senha-email |
| 21:50 | `25eb8e4` | Matheus Alves | Merge pull request #58 from Matheus-Allvz/feat/ma/esqueci-senha-email |

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Login recusa payloads de SQL Injection sem erro 500 | novo | Passou |
| Login recusa JSON malformado com 400/422 (sem erro 500) | novo | Passou |
| API recusa token malformado e JWT com alg:none (401) | novo | Passou |
| Proteção contra tentativas repetidas de login (rate limit) | novo | Atenção |
| Login não revela se o e-mail existe (resposta genérica) | novo | Passou |
| API recusa JWT com assinatura adulterada (401) | novo | Passou |
| Token anterior é recusado após troca de contexto (401) | novo | Passou |
| Vendedor não consegue trocar para escopo BUYER (403) | novo | Passou |
| Comprador não acessa rota administrativa /api/v1/tenants (403/405) | novo | Passou |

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
| Passou | Login recusa payloads de SQL Injection sem erro 500 | Todos os payloads retornaram 400/401/422. |
| Passou | Login recusa JSON malformado com 400/422 (sem erro 500) | Respondeu 400. |
| Passou | API recusa token malformado e JWT com alg:none (401) | Ambos recusados com 401. |
| Atenção | Proteção contra tentativas repetidas de login (rate limit) | 6 tentativas seguidas sem 429 (respostas: [401, 401, 401, 401, 401, 401]); conferir política de rate limit. |
| Passou | Login não revela se o e-mail existe (resposta genérica) | Inexistente: 401 (Credenciais inválidas) \| Existente com senha errada: 401 (Credenciais inválidas) |
| Passou | API recusa JWT com assinatura adulterada (401) | Respondeu 401. |
| Passou | Token anterior é recusado após troca de contexto (401) | Token antigo respondeu 401 em /api/v1/auth/me. |
| Passou | Vendedor não consegue trocar para escopo BUYER (403) | Respondeu 403: ERR-CTX-003 |
| Passou | Comprador não acessa rota administrativa /api/v1/tenants (403/405) | Respondeu 405. |

## Pontos de atenção

- **Proteção contra tentativas repetidas de login (rate limit):** 6 tentativas seguidas sem 429 (respostas: [401, 401, 401, 401, 401, 401]); conferir política de rate limit.

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).