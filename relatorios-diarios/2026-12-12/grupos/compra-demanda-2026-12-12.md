# Relatório diário de QA — Compra e Demanda
<p class='meta'>Dia: 12/12/2026 (sábado) · Gerado em: 2026-12-14 06:53 · Repositório: LuccaStuart/portal-b2b-compra-demanda<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 12/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-c'>SEM TESTE</span>

Verificações automáticas: **1**. 0 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 10 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 4 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| `GET /api/v1/demandas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| `GET /api/v1/demandas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 10/12) |
| Comprador consegue criar uma demanda | Falhou | 07/12 | Corrigido (passou em 10/12) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #35 | Adaptar demanda-service ao desenho da migração 006 do Banco | 06/12 | Aberta |

## O que mudou no código no dia
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 15:35 | `b6d4754` | Matheus Caetano | test(demanda): demandas abertas em memoria e no Postgres |
| 15:35 | `2b84120` | Matheus Caetano | feat(demanda): consulta de demandas abertas para o fornecedor |
| 15:35 | `84c2711` | Matheus Caetano | docs: demandas abertas na ESP-01, README e arquitetura |
| 15:46 | `397e237` | Matheus Caetano | Merge pull request #43 from LuccaStuart/feat/demandas-abertas-fornecedor |

## Mudanças em relação ao último teste válido
Nenhuma mudança de resultado.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Inconclusivo | Testes na AWS | Não testado: a rodada usou o endereço antigo da AWS, que a Infra passou a recusar em 10/12 às 23:37 (403, "Use o dominio oficial"). Erro do QA, não do grupo. |

## Pontos de atenção

- **Testes na AWS:** Não testado: a rodada usou o endereço antigo da AWS, que a Infra passou a recusar em 10/12 às 23:37 (403, "Use o dominio oficial"). Erro do QA, não do grupo.

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.
- **SEM TESTE:** nenhum teste automático válido no dia. Não é aprovação nem reprovação.

Dúvidas ou correções sobre este relatório: falar com Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno (grupo de QA).