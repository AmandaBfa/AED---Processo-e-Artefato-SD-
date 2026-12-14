# Relatório diário de QA — Mercado, Negociação e Pedidos
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-14 06:54 · Repositório: brunnoalexcson/portal-b2b-mercado-negociacao-pedidos<br>Responsáveis no QA: Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 13/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-c'>SEM TESTE</span>

Verificações automáticas: **1**. 0 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 8 | 27 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 4 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 9 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
Nenhum erro ou ponto de atenção até este dia.

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #64 | Negociação: deploy ainda no modelo de 27/11 (app1 e app2 ao mesmo tempo e sem Trivy) | 12/12 | FECHADA hoje |
| #60 | Negociação: leilão na AWS, telas do portal na API real e fechamento das issues antes da apresentação | 10/12 | FECHADA hoje |
| #58 | Identity-Service: evento empresa_atualizada (EV-06), estado em 2026-12-10 | 10/12 | FECHADA hoje |
| #46 | [QA] Reteste na AWS: leituras com p95 de 750 ms (NEG-CA-58) e fechamento em 10,4 s após subir as réplicas (NEG-CA-57) | 30/11 | FECHADA hoje |
| #42 | Grupo: consolidar relatório técnico final e documento de requisitos para entrega | 29/11 | FECHADA hoje |
| #63 | [QA] Sem rota para retirar oferta de teste e sem limpeza de pedidos e negociações na AWS | 10/12 | Aberta |
| #62 | [QA] Demanda recém-criada responde 404/422 no Mercado por alguns segundos | 10/12 | Aberta |
| #61 | [QA] Oferta criada em POST /fornecimentos não aparece na vitrine do Mercado nem abre negociação | 10/12 | Aberta |
| #57 | [QA] svc_negociacao lê e altera tabelas do public, contra o NEG-CA-60 | 08/12 | Aberta |

## O que mudou no código no dia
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
| 23:34 | `3ca1fff` | Brunno Alexcson | docs: documento de requisitos são as três ESPs e relatório com a ESP-MRC-001 v0.23 (#42) [skip ci] |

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