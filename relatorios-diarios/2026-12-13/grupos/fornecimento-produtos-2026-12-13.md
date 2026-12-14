# Relatório diário de QA — Fornecimento e Produtos
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-14 06:54 · Repositório: davicalvarenga/Sistema-MicServ-SD<br>Responsáveis no QA: Kayky Momoli, Gabriel Jonas Lucio</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 13/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-c'>SEM TESTE</span>

Verificações automáticas: **1**. 0 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 4 | 19 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #74 | Consulta de demandas abertas por produto para o fornecedor (`GET /api/v1/demandas/abertas`) | 12/12 | Aberta |
| #72 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | Aberta |
| #69 | Identity: como trocar a senha temporária do fornecedor@b2b.com (primeiro acesso) | 08/12 | Aberta |
| #22 | Protótipo do UX/UI diverge do contrato da API de Produtos e Fornecimentos | 12/11 | Aberta |
| #12 | Kit de infraestrutura: correções e ajustes a pedir ao grupo de Infraestrutura | 26/10 | Aberta |

## O que mudou no código no dia
Nenhum commit na `main` neste dia.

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

Dúvidas ou correções sobre este relatório: falar com Kayky Momoli, Gabriel Jonas Lucio (grupo de QA).