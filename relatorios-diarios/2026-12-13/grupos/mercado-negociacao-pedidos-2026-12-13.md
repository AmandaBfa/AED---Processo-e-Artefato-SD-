# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-13 23:03 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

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
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 16:21 | `ae0c059` | Caio Almeida | docs(negociacao): #46 D61 registra o CA-58 como não atendido (ESP v1.15) |
| 16:21 | `bae8a8c` | Caio Almeida | ci(negociacao): #64 deploy no modelo atual do kit |
| 16:27 | `efd4aea` | Brunno Alexcson | docs(mercado): fluxo completo na AWS no relatório técnico do grupo (#42) |
| 16:29 | `defedd1` | Brunno Alexcson | Merge origin/main: resolve conflito no relatório técnico (#42) [skip ci] |
| 16:48 | `264865b` | Caio Almeida | docs(negociacao): #42 validação operacional e principais decisões no relatório técnico |
| 17:46 | `d4507b4` | ^Vdev-danielJunio | docs(pedidos): #42 uso de IA, testes manuais e fluxo completo na AWS no relatório técnico [skip ci] |
| 17:55 | `e49f997` | ^Vdev-danielJunio | docs(pedidos): fluxo na AWS até FRETE_SELECIONADO pelo portal [skip ci] |
| 19:31 | `0c38e19` | Brunno Alexcson | feat(mercado): duração do leilão em minutos no aceite que fecha o lote (DG-73, ESP v0.23) |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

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