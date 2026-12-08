# Relatório diário de QA — Banco de Dados
<p class='meta'>Dia: 07/12/2026 (segunda-feira) · Gerado em: 2026-12-07 23:49 · Repositório: zzMaverick/BDSD<br>Responsáveis no QA: Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains</p>

## Resumo
**Situação:** <span class='st-v'>APROVADO</span>

Foram feitas **2 verificações** automáticas no ambiente da AWS de integração: 1 passaram, 0 falharam, 0 com atenção, 0 inconclusivas e 1 ainda sem teste automático.

## O que mudou no código hoje
| Hora | Commit | Autor | Mensagem |
|---|---|---|---|
| 10:07 | `c38ca85` | Marcus Vinicius | feat(migrations): leitura de ofertas pelo svc_produtos e carga provisória de empresas |
| 10:10 | `04435f7` | Marcus Vinicius | fix(migrations): 014 grava só as coordenadas do tenant no endereço |
| 10:53 | `0c58e32` | Marcus Vinicius | chore(migrations): tira a carga provisória de empresas da dev |
| 12:29 | `8ff1518` | Marcus Vinicius | ci: roda o 05 depois das migrations e confere as permissões dos serviços |
| 12:29 | `c851dc6` | Marcus Vinicius | fix(migrations): move as tabelas da negociação para o schema negociacao |
| 12:31 | `15bc8a3` | Marcus Vinicius | Revert "fix(migrations): move as tabelas da negociação para o schema negociacao" |
| 12:31 | `3394a26` | Marcus Vinicius | Revert "ci: roda o 05 depois das migrations e confere as permissões dos serviços" |
| 17:25 | `49ff236` | Marcus Vinicius | feat(migrations): cria o schema negociacao com o SQL da #13 (provisória) |
| 17:29 | `48c36cc` | Marcus Vinicius | Merge pull request #24 from zzMaverick/dev |
| 18:20 | `f14e51e` | Marcus Vinicius | feat(migrations): Identity grava public.empresa e empresa_perfil (Identity-Service#40) |
| 18:30 | `ecb46be` | Marcus Vinicius | Merge pull request #26 from zzMaverick/dev |

## Mudanças em relação ao dia anterior
Este é o primeiro relatório: ele serve de **linha de base** para os próximos dias.

## Todas as verificações
| Resultado | Verificação | Detalhe |
|---|---|---|
| Passou | Banco PostgreSQL (RDS) acessível | portal-b2b-integracao-rds.c5gmwksy22s1.us-east-2.rds.amazonaws.com:5432 reachable |
| Não testado | Scripts de aceitação do BDSD em banco descartável | Ainda não automatizado na rodada diária; validação manual da dupla. |

## Pontos de atenção

- **Scripts de aceitação do BDSD em banco descartável:** Ainda não automatizado na rodada diária; validação manual da dupla.

## Como ler este relatório
- **Passou:** o sistema respondeu como esperado. Um 403 (acesso negado) conta como passou quando o perfil não deveria ter acesso.
- **Falhou:** o sistema respondeu errado (por exemplo, erro 500 ou rota inexistente).
- **Atenção:** funciona, mas há algo a melhorar.
- **Inconclusivo:** não deu para testar (ambiente fora do ar ou tempo esgotado). Não conta como defeito do grupo.

Dúvidas ou correções sobre este relatório: falar com Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains (grupo de QA).