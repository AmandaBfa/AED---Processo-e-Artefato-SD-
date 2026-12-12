# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 11/12/2026 (sexta-feira) · Gerado em: 2026-12-11 23:01 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **4 verificações** automáticas no ambiente da AWS de integração: 0 passaram, 3 falharam, 0 com atenção, 1 inconclusivas e 0 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 403. | — |
| 2 | `/api/v1/negociacoes` sem login responde 401 | Respondeu 403. | — |
| 3 | `/api/v1/pedidos` sem login responde 401 | Respondeu 403. | — |

## O que mudou no código hoje
Nenhum commit na `main` neste dia.

## Mudanças em relação ao dia anterior
| Verificação | Antes | Agora |
|---|---|---|
| Ambiente da AWS no ar | novo | Inconclusivo |
| `/api/v1/mercado/negociacoes` sem login responde 401 | Passou | Falhou |
| `/api/v1/negociacoes` sem login responde 401 | Passou | Falhou |
| `/api/v1/pedidos` sem login responde 401 | Passou | Falhou |

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Falhou | `/api/v1/mercado/negociacoes` sem login responde 401 | Respondeu 403. |
| Falhou | `/api/v1/negociacoes` sem login responde 401 | Respondeu 403. |
| Falhou | `/api/v1/pedidos` sem login responde 401 | Respondeu 403. |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).