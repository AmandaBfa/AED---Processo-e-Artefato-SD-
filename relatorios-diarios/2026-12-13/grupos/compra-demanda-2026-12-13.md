# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-13 23:03 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

## Resumo
**Situação:** <span class='st-r'>RECUSADO</span>

Foram feitas **3 verificações** automáticas no ambiente da AWS de integração: 0 passaram, 1 falharam, 0 com atenção, 1 inconclusivas e 1 ainda sem teste automático.

## O que precisa de correção
Para reproduzir: entrar com a conta indicada, escolher a empresa e o perfil entre parênteses e chamar a rota. O correlation_id localiza o erro nos logs do serviço (CloudWatch).

| # | Verificação | Resultado | correlation_id |
|---|---|---|---|
| 1 | `/api/v1/demandas` sem login responde 401 | Respondeu 403. | — |

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 13:10 | `4b4debb` | Matheus Caetano | docs: TENANT_ADMIN nas demandas abertas |
| 13:10 | `c1096dc` | Matheus Caetano | test(demanda): TENANT_ADMIN nas demandas abertas |
| 13:10 | `2edc01d` | Matheus Caetano | feat(demanda): TENANT_ADMIN tambem consulta as demandas abertas |
| 13:28 | `90c3372` | Matheus Caetano | docs: rotulo das demandas abertas no README |
| 13:29 | `c86753d` | Matheus Caetano | Merge pull request #44 from LuccaStuart/feat/demandas-abertas-tenant-admin |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Ambiente da AWS no ar | A AWS não respondeu na hora do teste (pode estar desligada). |
| Falhou | `/api/v1/demandas` sem login responde 401 | Respondeu 403. |
| Não testado | Comprador consegue criar uma demanda |  |

## Pontos de atenção

- **Ambiente da AWS no ar:** A AWS não respondeu na hora do teste (pode estar desligada).
- **Comprador consegue criar uma demanda:** Não testado

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).