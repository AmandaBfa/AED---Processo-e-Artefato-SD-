# Relatório diário de QA — Logística/Transporte
<p class='meta'>Dia: 13/12/2026 (domingo) · Gerado em: 2026-12-14 06:54 · Repositório: ArrozbR/portal-b2b-logistica-transporte<br>Responsáveis no QA: Lavínia Maria Moreira Silva, Nicole Gomes C Yssob</p>

> **Relatório refeito em 14/12/2026.** Ele substitui o da noite de 13/12, que marcou falhas falsas em 6 grupos. Os testes da AWS deste dia não podem ser refeitos e aparecem como não testados. O banco foi recriado em 14/12 com os scripts que estavam na main no fim deste dia (BDSD 23bbfac, Infra f0e866e). Commits, issues e registros do QA são os deste dia. A rodada original está em evidencias/rodada-original-invalida.

## Resumo
**Situação:** <span class='st-c'>SEM TESTE</span>

Verificações automáticas: **1**. 0 passaram, 0 falharam, 0 com atenção, 1 inconclusivas e 0 sem teste automático.

## Evolução desde 10/12
| Dia | Commits | Passou | Falhou | Atenção | Não testado | Situação |
|---|---|---|---|---|---|---|
| 10/12 | 7 | 26 | 0 | 0 | 0 | <span class='st-v'>APROVADO</span> |
| 11/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 12/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |
| 13/12 | 0 | 0 | 0 | 0 | 1 | <span class='st-c'>SEM TESTE</span> |

## Testes feitos pelas duplas neste dia
| Grupo | Quem testou | Resultado | Onde está |
|---|---|---|---|
| Logística/Transporte | Nicole Yssob | Domínio oficial, 15:05 às 15:18: 48 de 48 verificações aprovadas com dados reais; 249 de 249 testes unitários | `docs/portal-b2b-logistica-transporte/relatorio-final.md (13.3)` |

## Erros: o que foi corrigido e o que continua
### Nos testes automáticos
| Verificação | Tipo | Desde | Situação |
|---|---|---|---|
| `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como administrador (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como vendedor (Matriz B2B Integracao / SUPPLIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como comprador (Filial B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/entregas` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/logistica/solicitacoes` como comprador (Matriz B2B Integracao / BUYER) | Falhou | 07/12 | Corrigido (passou em 09/12) |
| `GET /api/v1/transportadoras` como transportador (Transportadora B2B Integracao / CARRIER) | Falhou | 07/12 | Corrigido (passou em 09/12) |

### No registro de falhas do QA
| ID | Falha | Prioridade | Situação |
|---|---|---|---|
| BUG‑LOG‑002 | Violação dos thresholds de latência `p95` sob carga em ambiente local (WSL2 / 3,72 GiB RAM) | — | ABERTO — Aberto (ressalva de desempenho documentada pelo grupo em `docs/07-relatorio-tecnico.md` §11.3 e §13) |
| IMP‑INFRA‑001 | Integração local acoplada ao kit compartilhado da Infraestrutura | — | ABERTO — Bloqueado (responsabilidade externa — Infraestrutura) |
| BUG‑LOG‑001 | Build limpo falhava com HTTP 500 em todas as rotas por dependências não fixadas | — | Resolvido — Corrigido e validado |
| BUG‑LOG‑003 | Divergências pontuais de documentação frente à implementação atual | — | Resolvido — Corrigido e validado |
| BUG‑AWS‑LOG‑001 | Erro interno HTTP 500 na AWS de integração em todas as rotas dependentes de `transportadoras.transportadora` e `logistica.solicitacao_frete` (divergência de schema L25/BDSD) | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑001 | Condição de corrida entre cancelamento de pedido e abertura de frete | — | Resolvido — Corrigido e validado |
| BUG‑HIST‑002 | Peso de `0,001 kg` arredondado indevidamente para `0,00` | — | Resolvido — Corrigido e validado |
| IMP‑EXT‑001 | Integração ponta a ponta na AWS: transportadora e entrega reais validadas (13/12); ressalva externa sobre endereço antigo do ALB (11/12) | — | Resolvido — Superado para Logística em 13/12/2026 (pendência residual restrita à URL do ALB antigo na coleta automática de QA / Infraestrutura) |

### Issues no repositório do grupo
Inclui erros, dúvidas e pendências entre grupos.

| Issue | Assunto | Criada em | Situação |
|---|---|---|---|
| #7 | Banco: transportadora sem empresa e origem/destino da solicitação | 07/12 | Aberta |
| #5 | Perguntas ao professor e decisões da turma (P1, P2, P3, P5 e formato dos erros) | 23/11 | Aberta |
| #4 | Logística × Autenticação: tipos de carga no empresa_cadastrada e refresh com contexto | 23/11 | Aberta |
| #3 | Logística × Banco de Dados: aplicar as migrações dos schemas logistica e transportadoras | 23/11 | Aberta |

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

Dúvidas ou correções sobre este relatório: falar com Lavínia Maria Moreira Silva, Nicole Gomes C Yssob (grupo de QA).