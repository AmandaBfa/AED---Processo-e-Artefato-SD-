# Relatório de Testes — Autenticação (Identity-Service), 3ª rodada

**Grupo de Testes / QA — responsável: Kayky Momoli**
**Data:** 07/12/2026
**Versão testada:** commit `3ca868b` (06/12/2026, 21:52, merge do PR #38 `fix/ma/qa-outbox`), a mais recente da `main` de `Matheus-Allvz/Identity-Service` no momento do teste.

## 1. Resumo

A versão mais recente do Identity-Service foi testada em ambiente local com quatro baterias: duas de testes dinâmicos do QA e as duas suítes automatizadas da própria equipe. Só um defeito apareceu, o **D-02**: o contador de tentativas de senha se perde quando as tentativas são simultâneas. Ele já tinha sido relatado e continua presente.

| Bateria | Casos | Passaram | Falharam |
|---|---|---|---|
| QA, testes dinâmicos, 1ª rodada (DT-01 a DT-18) | 18 | 18 | 0 |
| QA, testes dinâmicos, 2ª rodada (DT-19 a DT-30) | 12 | 11 | 1 (DT-27, D-02) |
| Equipe, testes unitários (`IdentityService.Tests`) | 393 | 393 | 0 |
| Equipe, testes de aceitação (`IdentityService.Acceptance`) | 211 | 211 | 0 |

## 2. Ambiente

- Ambiente local na máquina do QA. Não houve teste contra o ambiente público da equipe de Autenticação.
- Infraestrutura pelo `docker-compose.infra.yml` do repositório: PostgreSQL 17.6, Redis 7.4.6 e Kafka 3.9.1.
- Serviço pelo `docker-compose.yml`: instância `identity-service-blue`, na porta 8081.
- Personas de demonstração carregadas pelo `seed-demo.sql`.
- Configuração num `.env` local, que o Git ignora, com chave RSA de teste gerada pelo QA. Chaves e senhas não aparecem neste relatório.
- As suítes da equipe rodaram no contêiner `mcr.microsoft.com/dotnet/sdk:10.0.402`, o mesmo SDK do `Dockerfile` do projeto.

## 3. Mudanças desde a rodada anterior

| Commit | Mudança |
|---|---|
| `6267a4e` | Outbox: o tempo limite de entrega passa a cobrir as retentativas, e `FAILED` passa a indicar falha real (achado A-01 do QA) |
| `774b2e0` | Registra o desvio D-31: tempo limite de entrega de 30 s no Kafka, que contraria a RN-167 |
| `36df6af` | Merge do PR #36 (`qa-observabilidade`) |
| `0d69e8f` | Merge do PR #37 (`qa-robustez`) |
| `6402301` | Chave de assinatura inválida passa a sair no log em JSON |
| `3ca868b` | Merge do PR #38 (`qa-outbox`), com os testes novos em `QaOutboxTests.cs` |

## 4. Resultados dos testes dinâmicos do QA

**1ª rodada (DT-01 a DT-18): 18 de 18 passaram.** Cobrem login, refresh, troca de contexto, logout, introspecção, bloqueio por senha, suspensão global e permissões.

**2ª rodada (DT-19 a DT-30): 11 de 12 passaram.**

| Caso | O que verifica | Resultado |
|---|---|---|
| DT-19 | Criar tenant e publicar `empresa_cadastrada`. CNPJ repetido → 409 | PASS |
| DT-20 | Vincular membro e recusar vínculo duplicado (409) ou tenant inexistente (404) | PASS |
| DT-21 | Suspender tenant invalida as sessões e publica `tenant_bloqueado`. Reativar libera | PASS |
| DT-22 | Visão de grupo (`MACRO_GROUP`) liberada para quem pode e recusada para quem não pode | PASS |
| DT-23 | Personificação pelo `PLATFORM_ADMIN`: token com `act`, sem refresh, restrições e logout | PASS (ver 6.1) |
| DT-24 | Bloqueio publica `usuario_bloqueado`. Reuso de refresh publica `sessao_comprometida` | PASS |
| DT-25 | Isolamento RLS no PostgreSQL | PASS |
| DT-26 | 6 refresh simultâneos com o mesmo token: 1 sucesso e família revogada | PASS |
| **DT-27** | **Logout e senhas erradas em paralelo mantêm o estado consistente** | **FAIL** |
| DT-28 | Redis fora do ar → 503 `ERR-SYS-002` em 5,1 s, e o serviço se recupera | PASS |
| DT-29 | PostgreSQL fora do ar → 503 sem vazar detalhes, e o serviço se recupera | PASS |
| DT-30 | Kafka fora do ar: a operação conclui, o outbox retém o evento e publica quando o broker volta | PASS |

## 5. Defeito confirmado: D-02, contador de bloqueio sob concorrência

**Severidade:** Alta (segurança).

**Passos (DT-27):**
1. Enviar 8 tentativas de login com senha errada, **ao mesmo tempo**, para a mesma conta.

**Esperado:** o contador de falhas chega a 5 ou mais, a conta fica `LOCKED` e o evento `usuario_bloqueado` é publicado (RN-32).

**Obtido:**
- todas as 8 respostas foram `401`;
- no banco, `status = ACTIVE` e `failed_login_attempts = 1`;
- nenhum evento `usuario_bloqueado` novo.

**Impacto:** quem dispara tentativas em paralelo escapa do bloqueio por força bruta. No kit de Infra, em 06/12, o mesmo teste com 30 tentativas paralelas deixou o contador em 3, e a conta seguiu ativa.

**Causa provável:** em `CredentialFailureHandler.cs` (linhas 35–37), o serviço lê o contador, soma um e grava de volta, sem trava nem incremento atômico no banco. Requisições simultâneas leem o mesmo valor e sobrescrevem umas às outras.

**Sugestão:** incremento atômico no banco (`UPDATE ... SET failed_login_attempts = failed_login_attempts + 1 ... RETURNING`) ou trava da linha (`SELECT ... FOR UPDATE`). Também convém um teste automatizado de concorrência para a regra RN-32.

Nenhum commit desde a rodada anterior alterou esse trecho.

## 6. Observações (não são defeitos)

### 6.1 DT-23: falha inicial causada pela ordem dos testes

Na primeira execução, a personificação do comprador voltou `403 ERR-AUTH-004`. Pouco antes, um teste da 1ª rodada (DT-12) tinha suspendido e reativado essa mesma conta. A suspensão grava no Redis a marca `denylist:user`, que dura 15 minutos, e a regra **RN-83** da especificação (`M-06-impersonation.md`) manda recusar a personificação enquanto ela existir. O comportamento está conforme a especificação. Depois que a marca expirou, repeti o teste e ele passou em todos os pontos verificados.

Um ponto para a equipe avaliar: um usuário reativado continua sem poder ser personificado por até 15 minutos, mesmo já conseguindo fazer login. Isso está na especificação, mas pode confundir o suporte.

### 6.2 Suítes da equipe: 4 falhas causadas pelo ambiente de execução

Na primeira execução, 4 testes unitários falharam porque o contêiner de testes não tinha o programa `docker`. Esses testes param o Kafka de propósito: os 3 testes `QaOutboxTests.A01_*` e o `M14EventosTests.CA_14_8_*`.

Com o `docker` disponível no contêiner, todos passaram. Fica a sugestão de documentar esse pré-requisito no README dos testes.

## 7. Situação dos defeitos já relatados

| Defeito | Situação em `3ca868b` |
|---|---|
| D-01: chave privada no histórico do Git | Já não está no compose. Continua no histórico. A troca da chave **não foi verificada** |
| D-02: contador de bloqueio sob concorrência | **Persiste** (seção 5) |
| D-03 | Corrigido |
| D-04 | Corrigido |
| D-06: personas de demonstração | Parcial: os hashes agora são únicos, mas todas as personas usam a mesma senha |
| D-05 e D-07 | Não reavaliados nesta rodada |

## 8. Limitações

- Um único ambiente local. Não foi testado na AWS nem no ambiente público.
- Não foram testados desempenho e carga.
- As branches que não estão na `main` não foram testadas: `feat/ma/observabilidade-infra` e `fix/ma/aws-prontidao`.

## 9. Evidências

As evidências estão no repositório do grupo, em `docs/Identity-Service/evidencias/`, com o prefixo `2026-12-07-r3-`:

| Conteúdo | Arquivo |
|---|---|
| Subida do ambiente | `...-subida-ambiente-kayky.log` |
| Testes dinâmicos, 1ª rodada | `...-dinamicos-r1-kayky.json` / `.log` |
| Testes dinâmicos, 2ª rodada | `...-dinamicos-r2-kayky.json` / `.log` |
| Reexecução do DT-23 | `...-DT23-reexec-kayky.json` / `.log` |
| Suítes da equipe (resumo) | `...-suite-equipe-kayky.log` |
| Reexecução dos testes do Kafka | `...-suite-reexec-kafka-kayky.log` / `.trx` |

Os scripts dos testes dinâmicos são `qa-dynamic-tests-identity.py` e `qa-dynamic-tests-identity-r2.py`, na mesma pasta. Os resultados completos das suítes da equipe (`.trx`, cerca de 1 MB cada) ficam com o QA e podem ser enviados sob pedido.
