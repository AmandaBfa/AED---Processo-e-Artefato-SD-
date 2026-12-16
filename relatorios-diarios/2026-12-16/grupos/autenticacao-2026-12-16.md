# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 16/12/2026 (quarta-feira) · Gerado em: 2026-12-16 17:28 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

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
| 15/12 | 0 | 22 | 0 | 0 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 16/12 | 17 | 31 | 0 | 1 | 0 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Proteção contra tentativas repetidas de login (rate limit) | Atenção | 09/12 | Aberto |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #41 | [Fornecimento e Produtos] Usuário com escopo SUPPLIER ou TENANT_ADMIN no RDS | 07/12 | Aberta |
| #39 | [Compra e Demanda] Valores de iss/aud do token e previsão de empresas em public.empresa | 06/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 09:02 | `742b761` | Matheus-Allvz-Actuar | docs: technical report of the Authentication service for the course delivery |
| 09:03 | `ba2389e` | Matheus Alves da Costa | docs(relatorio): eleven post-MVP improvements published, not twelve |
| 09:09 | `a4202ae` | Matheus Alves da Costa | docs(relatorio): fill in the group members on the cover |
| 09:22 | `0d7b8ae` | Matheus-Allvz | docs(manual): step-by-step implementation manual for the Identity service, tested from a clean copy |
| 09:25 | `ea7a3dd` | Matheus-Allvz | Merge branch 'docs/entrega-manual' into docs/entrega-autenticacao |
| 09:25 | `6b59b12` | Matheus-Allvz | Merge branch 'docs/entrega-relatorio' into docs/entrega-autenticacao |
| 09:25 | `0b4f7b2` | Matheus-Allvz | Merge branch 'docs/c-142-relatorio-versao-estavel' into docs/entrega-autenticacao |
| 09:27 | `1285ab1` | Matheus-Allvz | chore(entrega): script that builds the Authentication delivery zip outside Git |
| 09:34 | `b4ffe75` | Matheus-Allvz | chore(entrega): extract git archive parts with .NET zip instead of tar |
| 09:51 | `256556d` | Matheus-Allvz | chore(entrega): class on the report cover and personal data cleanup in the zip |
| 10:22 | `f77b0a7` | Matheus Alves | Merge pull request #70 from Matheus-Allvz/feat/ma/gestao-usuarios |
| 10:36 | `40da5c2` | Matheus Alves da Costa | docs: deliver the report with user management published and AWS off (C-154) |
| 10:38 | `57fc865` | Matheus Alves da Costa | docs: record the VPS smoke test of user management (C-157) |
| 10:41 | `ace4862` | Matheus Alves da Costa | docs: remove item duplicado e ajusta frases sobre migração e validação do manual |
| 11:44 | `650e189` | Matheus-Allvz | docs(manual): user management walkthrough, new variables and migrations, tested on a clean copy of main f77b0a |
| 11:46 | `314f1c5` | Matheus-Allvz | Merge branch 'docs/c-155-manual-gestao' into docs/c-156-publicar-entrega |
| 11:47 | `eda202b` | Matheus Alves | Merge pull request #71 from Matheus-Allvz/docs/c-156-publicar-entrega [skip ci] |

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