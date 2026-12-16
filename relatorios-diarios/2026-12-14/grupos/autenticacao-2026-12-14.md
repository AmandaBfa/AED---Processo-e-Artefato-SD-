# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 14/12/2026 (segunda-feira) · Gerado em: 2026-12-16 17:24 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **32**. 31 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 26 | 32 | 0 | 1 | 0 | <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 14/12 | 11 | 31 | 0 | 1 | 0 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Proteção contra tentativas repetidas de login (rate limit) | Atenção | 09/12 | Aberto |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #47 | [Fornecimento e Produtos] Primeiro acesso com senha temporária (ERR-AUTH-011) não redireciona para troca de senha | 07/12 | FECHADA hoje |
| #41 | [Fornecimento e Produtos] Usuário com escopo SUPPLIER ou TENANT_ADMIN no RDS | 07/12 | Aberta |
| #39 | [Compra e Demanda] Valores de iss/aud do token e previsão de empresas em public.empresa | 06/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 10:52 | `9c6f1e5` | Matheus-Allvz | feat(m02): record the login IP as the session origin and keep it on every refresh rotation |
| 10:35 | `e678c99` | Matheus-Allvz | feat(m02): list user sessions (EP-40) without token values, scoped for tenant admins, audited when the caller  |
| 10:44 | `c635bd9` | Matheus-Allvz-Actuar | feat(m02): revoke one or all sessions of a user (EP-41, EP-42), checking the session belongs to the target and |
| 10:49 | `feba5b9` | Matheus-Allvz-Actuar | merge: fase baixa, trilha B (T-033, T-039, T-040, T-041) |
| 10:49 | `c94bf6e` | Matheus-Allvz-Actuar | merge: fase baixa, trilha C (T-036, T-037, T-038) |
| 10:59 | `a500471` | Matheus-Allvz-Actuar | docs(api): complete openapi.json and post-MVP spec for user management (T-042) |
| 11:57 | `2e94f2c` | Matheus-Allvz-Actuar | feat(telemetry): user management metrics and mutation log without personal data (T-049) |
| 12:02 | `ac687b1` | Matheus-Allvz | docs(user-management): closing documents and prepared request package, nothing sent (T-050) |
| 19:59 | `a36b487` | Matheus-Allvz | docs: stable release technical report and documentation index (C-142) |
| 20:00 | `de01e2c` | Matheus-Allvz | docs: apply the owner's decisions to the stable release report (C-142) |
| 20:03 | `70aace8` | Matheus-Allvz | docs: user management is now in a GitHub PR, waiting for BDSD#40 and kit-infra#20 (C-142) |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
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
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).