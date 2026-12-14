# Relatório diário de QA — Infraestrutura
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-14 06:54 · Repositório: Printf-PedroCardoso/portal-b2b-kit-infra<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 13/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-c'>SEM TESTE</span>

Verificações automáticas: **1**. 0 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 11 | 10 | 0 | 2 | 1 | <span class='st-a'>ATENÇÃO</span> |
| 11/12 | 1 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |

## Testes feitos pelas duplas neste dia
| Grupo | Quem testou | Resultado | Onde está |
|---|---|---|---|
| Infraestrutura | Antônio Calixto | Domínio oficial, 23:08: 10 critérios aprovados (certificado, HSTS, JWKS, 404, duas instâncias, 4 logins). Quórum do Redpanda e saúde individual dos serviços inconclusivos | `docs/portal-b2b-kit-infra/reteste-2026-12-13/RELATORIO-QA-INFRA.md` |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| Certificado HTTPS válido | Atenção | 07/12 | Aberto em 10/12; sem novo teste desde então |
| Gateway envia cabeçalhos básicos de segurança HTTP | Atenção | 09/12 | Corrigido (passou em 10/12) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #19 | Portal: PEDIDOS_BASE_URL no app1/app2 e redirecionamento de /pedidos para :8080 | 10/12 | FECHADA hoje |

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

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).