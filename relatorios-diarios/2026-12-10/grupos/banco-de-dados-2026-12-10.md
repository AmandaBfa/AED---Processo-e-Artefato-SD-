# Relatório diário de QA — Banco de Dados
<p class='meta'>Dia: 10/12/2026 (quinta-feira) · Gerado em: 2026-12-10 23:05 · Repositório: zzMaverick/BDSD<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **2 verificações** automáticas no ambiente da AWS de integração: 1 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 1 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 07:56 | `a419e95` | joaopedrolima | feat(banco): aplica RLS por serviço no public e integra migrations 017–021 (#25) |
| 11:13 | `fe58854` | Auditoria BDSD | feat(banco): trilha de auditoria por trigger (migration 022) |
| 11:35 | `1c3147c` | Luis Fernando | Merge remote-tracking branch 'origin/main' into dev |
| 11:43 | `08bea7c` | Luis | Merge pull request #33 from zzMaverick/dev |
| 12:55 | `54e5a4e` | Luis | docs: documenta a trilha de auditoria no README |
| 13:16 | `3f0a08f` | Luis | docs: atualiza hash do README |
| 13:19 | `500d5c2` | Luis | Merge pull request #36 from zzMaverick/dev |
| 15:13 | `55bb4ba` | Rael | Protege os gatilhos da trilha de auditoria contra DDL de domínio |
| 15:14 | `2b64d50` | Rafael Miranda | Merge pull request #37 from zzMaverick/codex/35-integridade-auditoria |
| 15:21 | `c840c21` | Rael | Preserva a leitura de empresa por coluna após os GRANTs da integração |
| 15:22 | `8648809` | Rafael Miranda | Merge pull request #38 from zzMaverick/codex/34-permissoes-empresa |
| 16:13 | `5124cb2` | Lulro | feat(usuarios): catálogo de funções de acesso por tipo de usuário (025) |
| 19:27 | `09d00fc` | João Pedro | Merge pull request #39 from Lulro/fun-acessar-sistema |
| 19:34 | `23bbfac` | joaopedrolima | fix(ci): espera 23503 na violação de FK em PostgreSQL 17 |

## Mudanças em relação ao dia anterior
Nenhuma mudança de resultado em relação ao dia anterior.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Banco PostgreSQL (RDS) acessível | portal-b2b-integracao-rds.c5gmwksy22s1.us-east-2.rds.amazonaws.com:5432 reachable |
| Não testado | Scripts de aceitação do BDSD em banco descartável | Ainda não automatizado na rodada diária; validação manual da dupla. |

## Pontos de atenção

- **Scripts de aceitação do BDSD em banco descartável:** Ainda não automatizado na rodada diária; validação manual da dupla.

## Vídeos de evidência

- [demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4](../evidencias/demo-video/demo-portal-b2b-frontend-backend-elevenlabs.mp4) (ver [LEIA-ME](../evidencias/demo-video/LEIA-ME.md))
- [video-cadastro-fornecimento-vendedor.mp4](../evidencias/video-cadastro-fornecimento-vendedor.mp4)

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).