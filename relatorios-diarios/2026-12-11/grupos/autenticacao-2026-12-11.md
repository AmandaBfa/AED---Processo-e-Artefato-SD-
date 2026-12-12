# Relatório diário de QA — Autenticação
<p class='meta'>Dia: 11/12/2026 (sexta-feira) · Gerado em: 2026-12-11 23:01 · Repositório: Matheus-Allvz/Identity-Service<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **11 verificações** automáticas no ambiente da AWS de integração: 0 passaram, 8 falharam, 2 com atenção, 1 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `/api/v1/auth/me` sem login responde 401 | Respondeu 403. | — |
| 2 | Login da conta administrador | Respondeu 403. | — |
| 3 | Login da conta vendedor | Respondeu 403. | — |
| 4 | Login da conta comprador | Respondeu 403. | — |
| 5 | Login da conta transportador | Respondeu 403. | — |
| 6 | Login recusa payloads de SQL Injection sem erro 500 | Respostas inesperadas: "' OR '1'='1" -> 403, "admin'--" -> 4 | — |
| 7 | Login recusa JSON malformado com 400/422 (sem erro 500) | Respondeu 403. | — |
| 8 | API recusa token malformado e JWT com alg:none (401) | Respostas inesperadas: malformado -> 403, alg:none -> 403 | — |

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Ambiente da AWS no ar | novo | Inconclusivo |
| `/api/v1/auth/me` sem login responde 401 | Passou | Falhou |
| Login da conta **administrador** | Passou | Falhou |
| Login da conta **vendedor** | Passou | Falhou |
| Login da conta **comprador** | Passou | Falhou |
| Login da conta **transportador** | Passou | Falhou |
| Login recusa payloads de SQL Injection sem erro 500 | Passou | Falhou |
| Login recusa JSON malformado com 400/422 (sem erro 500) | Passou | Falhou |
| API recusa token malformado e JWT com alg:none (401) | Passou | Falhou |
| Login não revela se o e-mail existe (resposta genérica) | Passou | Atenção |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Falhou | `/api/v1/auth/me` sem login responde 401 | Respondeu 403. |
| Falhou | Login da conta **administrador** | Respondeu 403. |
| Falhou | Login da conta **vendedor** | Respondeu 403. |
| Falhou | Login da conta **comprador** | Respondeu 403. |
| Falhou | Login da conta **transportador** | Respondeu 403. |
| Falhou | Login recusa payloads de SQL Injection sem erro 500 | Respostas inesperadas: "' OR '1'='1" -> 403, "admin'--" -> 403, 'a" OR ""="a' -> 403 |
| Falhou | Login recusa JSON malformado com 400/422 (sem erro 500) | Respondeu 403. |
| Falhou | API recusa token malformado e JWT com alg:none (401) | Respostas inesperadas: malformado -> 403, alg:none -> 403 |
| Atenção | Proteção contra tentativas repetidas de login (rate limit) | 6 tentativas seguidas sem 429 (respostas: [403, 403, 403, 403, 403, 403]); conferir política de rate limit. |
| Atenção | Login não revela se o e-mail existe (resposta genérica) | Inexistente: 403 (None) \| Existente com senha errada: 403 (None) |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).
- **Proteção contra tentativas repetidas de login (rate limit):** 6 tentativas seguidas sem 429 (respostas: [403, 403, 403, 403, 403, 403]); conferir política de rate limit.
- **Login não revela se o e-mail existe (resposta genérica):** Inexistente: 403 (None) | Existente com senha errada: 403 (None)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).