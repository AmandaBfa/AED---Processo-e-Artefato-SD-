# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-14 06:53 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

> **Relatório completado em 14/12/2026.** Os resultados são os da rodada de 10/12 às 23:00, no endereço antigo da AWS, que ainda funcionava. Foram acrescentados a evolução, a situação dos erros, os commits feitos depois das 23:00 e os testes de Infra e Banco da rodada das 21:17, que não tinham entrado no relatório.

## Resumo
**Situação:** <span class='st-a'>ATENÇÃO</span>

Verificações automáticas: **33**. 32 passaram, 0 falharam, 1 com atenção, 0 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 26 | 32 | 0 | 1 | 0 | <span class='st-a'>ATENÇÃO</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Proteção contra tentativas repetidas de login (rate limit) | Atenção | 09/12 | Aberto |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #40 | Quem grava public.empresa e public.empresa_perfil no RDS | 07/12 | FECHADA hoje |
| #47 | [Fornecimento e Produtos] Primeiro acesso com senha temporária (ERR-AUTH-011) não redireciona para troca de senha | 07/12 | Aberta |
| #41 | [Fornecimento e Produtos] Usuário com escopo SUPPLIER ou TENANT_ADMIN no RDS | 07/12 | Aberta |
| #39 | [Compra e Demanda] Valores de iss/aud do token e previsão de empresas em public.empresa | 06/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 07:39 | `815b6b3` | Matheus-Allvz | docs(new-11): close feature 003 after BDSD#27, replaced by EV-06 from NEW-12 (D-39, C-091) |
| 07:42 | `03ab3c7` | Matheus Alves | Merge pull request #59 from Matheus-Allvz/docs/ma/new-11-encerrada |
| 07:46 | `8142d85` | Matheus-Allvz | fix(deps): pin Microsoft.Bcl.Cryptography 10.0.16 for GHSA-jhxf-6qff-p2jg |
| 07:47 | `7a50ce3` | Matheus-Allvz | merge: bring main (NEW-13) into the NEW-12 trunk; keep both startup blocks in Program.cs and both rows in the  |
| 07:47 | `b4037f8` | Matheus-Allvz | merge: bring the Microsoft.Bcl.Cryptography 10.0.16 pin (PR #60) into the NEW-12 trunk (C-083) |
| 07:55 | `68de1a5` | Matheus-Allvz | merge: bring main (NEW-11 closure, PR #59) into the NEW-12 trunk (C-083) |
| 07:55 | `d220637` | Matheus Alves | Merge pull request #55 from Matheus-Allvz/feat/ma/empresa-evento-cdc |
| 07:56 | `185852a` | Matheus-Allvz | docs: move the spec workspace to the new Tekumi folder |
| 07:57 | `4cd7c0b` | Matheus Alves | Merge pull request #61 from Matheus-Allvz/docs/c-081-troca-senha-demo |
| 08:38 | `d0558ba` | Matheus-Allvz | fix(compose): pass the password reset variables to the VPS container |
| 08:42 | `36e3bca` | Matheus Alves | Merge pull request #62 from Matheus-Allvz/fix/c-096-compose-reset-env |
| 09:29 | `44b5502` | Matheus-Allvz | docs(reset): password reset variables go in the Identity .env, not the gateway's |
| 09:30 | `70dd4e6` | Matheus-Allvz | docs(reset): make the enabled-switch check case and space tolerant |
| 09:30 | `bee1ed3` | Matheus Alves | Merge pull request #63 from Matheus-Allvz/docs/c-102-env-esqueci-senha |
| 09:37 | `13ec067` | Matheus-Allvz | fix(compose): pass EMPRESA_EVENT_ENABLED and EMPRESA_EVENT_INITIAL_LOAD to the container (off by default) |
| 09:38 | `14103e5` | Matheus Alves | Merge pull request #64 from Matheus-Allvz/feat/c-084-compose-empresa-event |
| 10:06 | `11314ed` | Matheus-Allvz | docs(new-12): mark T-011 done on the VPS and record the AWS as pending |
| 10:07 | `a55a2ce` | Matheus-Allvz | docs(new-12): T-011 status doing, since only the VPS is done |
| 10:07 | `19624b7` | Matheus Alves | Merge pull request #65 from Matheus-Allvz/docs/c-085-t011-done |
| 10:25 | `a1e6fc4` | Matheus-Allvz | docs(front): integration guide for the front team (login, first access, password reset, errors) |
| 10:27 | `1f9b19c` | Matheus-Allvz | docs(front): clarify password reset edge cases |
| 10:28 | `956bd09` | Matheus Alves | Merge pull request #66 from Matheus-Allvz/docs/c-104-guia-front |
| 12:30 | `a4fdbfe` | Matheus-Allvz | docs(reset): record Q-4 (X-Forwarded-For) as fixed on AWS and pending on the VPS |
| 12:32 | `a62f213` | Matheus-Allvz | docs(reset): sender display name may differ per environment |
| 12:33 | `3815734` | Matheus Alves | Merge pull request #67 from Matheus-Allvz/docs/c-109-q4-forwarded |
| 12:34 | `26f2fe5` | Matheus Alves | Merge pull request #68 from Matheus-Allvz/docs/c-108-remetente-por-ambiente |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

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

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).