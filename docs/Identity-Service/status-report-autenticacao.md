# Status Report de QA — Autenticação (Identity-Service)

**Disciplina:** Sistemas Distribuídos · **Sistema:** Portal B2B Distribuído · **Grupo:** Testes / QA, dupla 01
**Equipe de QA:** Kayky Momoli e Gabriel Jonas Lucio
**Equipe avaliada:** Autenticação (Equipe A) — contato: Matheus Alves da Costa
**Sistema sob teste:** [`Matheus-Allvz/Identity-Service@5e43fcb`](https://github.com/Matheus-Allvz/Identity-Service/tree/5e43fcbc7a4c5fda9ef8268efd00a5fa6c75837a), último commit da `main` em 30/11/2026
**Referência de requisitos:** especificação modular v2 (`Etapa2/spec-v2`, 15 módulos, 109 critérios de aceitação) e `Docs/Especificacao-Melhorias-Pos-MVP.md`
**Data:** 30/11/2026 · **Rodadas:** 1ª (manhã/tarde, [relatório técnico](relatorio-tecnico-qa-autenticacao-identity-service.md)) e 2ª (fim da tarde, este documento)

---

## 1. Visão geral do serviço na arquitetura

O Identity-Service é o **emissor único de identidade** do portal. Os outros microsserviços não chamam o Identity a cada requisição: validam localmente a assinatura dos tokens com a chave pública publicada no JWKS.

| Aspecto | Como funciona | Evidência |
|---|---|---|
| Stack | .NET 10, PostgreSQL 17.6 com Row Level Security, Redis 7.4.6 (denylist), Kafka 3.9.1 (outbox) | `10-nucleo.md`, `docker-compose.infra.yml` |
| Emissão de tokens | JWT RS256, `kid = key-2026-01`, `iss = identity-service`, `aud = b2b-platform`, validade de 900 s; refresh opaco de 43 caracteres com validade de 7 dias e rotação | DT-02, DT-03 |
| Quem valida | Cada microsserviço, pelo `GET /.well-known/jwks.json`. O Produtos guarda as chaves em cache por 1 h | `Sistema-MicServ-SD/.../chaves_jwks.py`, IT-01 |
| Claims consumidos pelos outros serviços | `sub`, `tenant_id`, `allowed_tenants`, `view_mode` (NONE, SINGLE, MACRO_GROUP), `active_scope` (BUYER, SUPPLIER, CARRIER, TENANT_ADMIN), `roles`, `permissions`; `act` em impersonation; `token_use = service` e `client_id` em tokens de serviço | `40-contratos.md`, IT-01 a IT-06 |
| Revogação | Denylist no Redis (`jti`, utilizador e tenant), consultada **só pelo próprio Identity** | `AuthContextMiddleware.cs`, IT-05 |
| Isolamento entre empresas | RLS forçado em `tenant_member`, `member_role`, `tenant_scope` e `service_account`, com o papel `identity_app` e as variáveis `app.allowed_tenants` e `app.write_tenants` | `30-dados.md` §5, DT-25 |
| Eventos publicados | `empresa_cadastrada`, `tenant_bloqueado`, `usuario_bloqueado`, `sessao_comprometida`, pela tabela `outbox_message` | `40-contratos.md` §3, DT-19, DT-21, DT-24, DT-30 |

## 2. Escopo

### 2.1 Executado

| Frente | Ambiente | Resultado |
|---|---|---|
| Suíte automatizada do próprio grupo (integração e aceitação) | Contêiner `dotnet/sdk:10.0.402` + Testcontainers | **476/476** |
| Verificações estáticas do QA (ST-01 a ST-11) | Código no commit `5e43fcb` | **6/11** |
| Testes caixa-preta do QA, 1ª rodada (DT-01 a DT-18) | Serviço em contêiner local, `127.0.0.1:8081`, com o seed de demonstração | **17/18** |
| Testes caixa-preta do QA, 2ª rodada (DT-19 a DT-30) | Mesmo ambiente, com parada e pausa de contêineres | **11/12** |
| Integração com outro microsserviço (IT-01 a IT-08) | Código de validação do `produtos-service` (Sistema-MicServ-SD@96a7a8c) contra o Identity local | **7 aprovados, 1 risco** |

### 2.2 Não executado e por quê

| Item | Justificativa |
|---|---|
| Ambiente público e AWS da equipe de Autenticação | Fora do escopo autorizado: os testes alteram estado (bloqueios, suspensões) e só foram feitos em ambiente local |
| Carga e desempenho (latência dos RNF) | Não houve tempo nesta rodada; requer gerador de carga em contêiner na mesma rede do serviço |
| Expiração natural do access token (900 s) e do refresh (7 dias) | Exige relógio controlado; coberto apenas pela suíte do grupo (CA-04.5, CA-04.8), que substitui o `TimeProvider` |
| Rotação de chave e troca de `kid` | O serviço tem uma única chave configurada; não há procedimento de rotação documentado para executar |
| Deploy blue/green sem indisponibilidade | Depende do servidor da equipe; só o script foi lido |
| Consumo dos eventos por outros serviços | Verificamos a publicação no Kafka do Identity; os consumidores rodam em outro broker (Redpanda do kit) |
| Integração via gateway do kit e com Mercado, Pedidos e Logística | Exige o ambiente integrado; a dupla 02 testou o Mercado com um emissor de token simulado, não com o Identity |

## 3. Casos de teste

Legenda: **Aprovado**, **Reprovado**, **Risco** (comportamento conforme o desenho, mas com impacto para o sistema), **Não verificado**.

### 3.1 Funcionais

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| DT-03 | Login com e-mail com espaços e maiúsculas | 200, tokens e claims do contrato, `no-store` | Conforme | Aprovado |
| DT-13 | 5 senhas erradas em sequência | Conta `LOCKED` por 900 s | `LOCKED`; senha correta continua 401 | Aprovado |
| DT-15 | Refresh e reuso do token antigo | Rotação; reuso → 401 e família revogada | 200; reuso 401 `ERR-AUTH-006`; novo 401 | Aprovado |
| DT-14 | Logout | 204; token revogado → 401 | Conforme | Aprovado |
| DT-10 | Troca de contexto SINGLE | 200; tenant sem vínculo → 403 `ERR-CTX-001` | Conforme | Aprovado |
| DT-22 | Troca de contexto MACRO_GROUP | 200 com `allowed_tenants`; sem `can_view_group` → 403 | 200 com 2 tenants; 403 `ERR-CTX-004` | Aprovado |
| DT-23 | Impersonation pelo `PLATFORM_ADMIN` | Token com `act`, sem `fid` e sem refresh; ticket inválido → 422; sob `act` não troca contexto nem encadeia; logout funciona | Tudo conforme | Aprovado |
| DT-16, DT-17, DT-18 | Client credentials e introspect | Token `token_use = service`; recusado pelo próprio Identity; introspect ativo/inativo | Conforme | Aprovado |
| DT-19 | Criar tenant | 201 com `Location`; CNPJ repetido → 409 | Conforme | Aprovado |
| DT-20 | Vincular membro | 201 com papéis; duplicado → 409; tenant inexistente → 404 | Conforme | Aprovado |
| DT-12 | Suspender e reativar utilizador | Login com senha correta → 403 `ERR-AUTH-004`; reativação libera | Conforme | Aprovado |
| DT-21 | Suspender e reativar tenant | Token no tenant → 403 `ERR-CTX-002`; refresh da família → 401; reativação libera | Conforme | Aprovado |

### 3.2 Autorização

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| DT-07 | Sem token, token lixo, adulterado, `alg none`, HS256 com a chave pública | 401 `ERR-AUTH-002` | 5/5 recusados | Aprovado |
| DT-11 | Utilizador comum cria tenant, altera status, faz impersonation | 403 | 403 `ERR-CTX-007` e `ERR-AUTH-010` | Aprovado |
| DT-25 | RLS com o papel `identity_app` | Lê só `app.allowed_tenants`; sem variáveis lê 0; escrita fora de `write_tenants` falha | Lê só a Matriz; 0 linhas; INSERT recusado por RLS; UPDATE cruzado afeta 0 | Aprovado |

### 3.3 Segurança

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| DT-04, DT-05 | Enumeração de utilizadores | Mesma resposta e tempo semelhante | Corpos iguais; 249 ms × 211 ms | Aprovado |
| DT-08 | Corpo do erro de token inválido | RFC 9457 sem detalhes internos | Exceção do .NET com stack trace no `detail` | **Reprovado** |
| DT-27 | 8 senhas erradas **simultâneas** | Conta `LOCKED` e 1 evento `usuario_bloqueado` | `ACTIVE` com `failed_login_attempts = 1`; nenhum evento | **Reprovado** |
| ST-06, ST-09, ST-10 | Segredos e contas de demonstração | Nada sensível versionado nem aplicado no servidor | Chave privada no compose; seed aplicado no deploy | **Reprovado** |

### 3.4 Integração entre serviços

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| IT-01 | Token SINGLE real no Produtos | Cadastro 201 e consulta 200 | Conforme | Aprovado |
| IT-02 | Token NONE no Produtos | 403 | 403 `CONTEXTO_NAO_SELECIONADO` | Aprovado |
| IT-03 | Token MACRO_GROUP no Produtos | Consulta 200; cadastro 403 | Conforme | Aprovado |
| IT-04 | Token de serviço no Produtos | Aceito | 200 | Aprovado |
| IT-06 | Token de impersonation no Produtos | Aceito | 200 | Aprovado |
| IT-07 | Token com `tenant_id` adulterado | 401 | 401 | Aprovado |
| IT-08 | JWKS do Identity fora do ar | 503, não 401 | 503 | Aprovado |
| IT-05 | Token revogado por logout no Identity | Recusado pelo consumidor | Identity 401; **Produtos 200** até o token expirar | **Risco** |
| DT-19, DT-21, DT-24 | Eventos no Kafka | Mensagem em cada tópico com os campos do contrato | Publicados os 4 eventos; campos completos | Aprovado |
| — | Consumo dos eventos pelos outros serviços | — | — | Não verificado |

### 3.5 Falha e tolerância

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| DT-28 | Redis parado | 503 `ERR-SYS-002` em até 15 s; recupera | 503 em 5,4 s; `ready` 503; recuperou | Aprovado |
| DT-29 | PostgreSQL parado | 503 sem detalhes; recupera | 503 em 4,0 s; sem vazamento; recuperou | Aprovado |
| DT-30 | Kafka pausado | Operação conclui; outbox `PENDING`; publica ao voltar | 201 imediato; `PENDING` com 2 tentativas; `PUBLISHED` e evento no tópico | Aprovado |

### 3.6 Concorrência e consistência

| ID | Caso | Esperado | Observado | Status |
|---|---|---|---|---|
| DT-26 | 6 refresh simultâneos com o mesmo token | No máximo 1 sucesso; família revogada | `[200, 401 × 5]`; refresh emitido na corrida → 401 | Aprovado |
| DT-27 | 5 logouts simultâneos com o mesmo token | Só 204 ou 401; token revogado | `[204 × 3, 401 × 2]`; token 401 | Aprovado |
| DT-27 | Senhas erradas simultâneas | Contador atômico | Contador perde atualizações | **Reprovado** (ver D-02) |

## 4. Defeitos e riscos

| ID | Severidade | Defeito ou risco | Evidência | Sugestão à equipe de Autenticação |
|---|---|---|---|---|
| D-01 | **Crítica** | Chave privada de assinatura versionada no `docker-compose.yml`, que o `deploy.sh` usa no servidor | ST-06; `docker-compose.yml`, variável `JWT_RSA_PRIVATE_KEY_PEM` | Gerar chave nova fora do repositório (segredo do GitHub ou do servidor) e tratar a atual como comprometida. **Confirmar** se o servidor público usa essa chave |
| D-02 | **Alta** | **Bloqueio por tentativas contornável com requisições paralelas.** O contador de falhas é lido, incrementado em memória e gravado sem trava nem controle de concorrência; requisições simultâneas sobrescrevem umas às outras | DT-27 e [`repro-lockout-concorrente.log`](evidencias/repro-lockout-concorrente.log): 3 rajadas de 10 senhas erradas → contador 1, 2, 3; conta nunca bloqueou; login correto em seguida = 200. Em sequência, 5 erros bloqueiam. Código: `Modules/M01Login/LoginEndpoint.cs`, linhas 82 a 87 (`user.FailedLoginAttempts += 1` seguido de `SaveChangesAsync`) | Incremento atômico no banco (`UPDATE user_account SET failed_login_attempts = failed_login_attempts + 1 ... RETURNING`), ou `SELECT ... FOR UPDATE`, ou token de concorrência (`xmin`) com nova tentativa. Acrescentar ao CA-01.4 um cenário com pedidos simultâneos |
| D-03 | **Alta** | Contas de demonstração com senha pública aplicadas no servidor, inclusive `PLATFORM_ADMIN`; contas de serviço com o mesmo segredo | ST-09, ST-10; `deploy.sh` aplica `seed-demo.sql`; senha em `pages/js/personas.js` | Aplicar o seed só em ambiente local; criar contas e segredos próprios no servidor |
| D-04 | **Média** | Detalhes internos no corpo do erro 401 | DT-08; `AuthContextMiddleware.cs`, linhas 89 e 90 | Mensagem fixa no `detail`; exceção só no log com o `correlation_id` |
| D-05 | **Média** (risco de integração) | Revogação não chega aos consumidores: depois de logout, suspensão de utilizador ou de tenant, o token continua aceito pelos outros serviços por até 900 s | IT-05. A RN-NEW06.5 só documenta isso para tokens de serviço e diz que a suspensão de tenant "invalida de imediato nos serviços que consultam a denylist", mas nenhum consumidor consulta | Documentar a janela no contrato para todos os tokens, ou oferecer um mecanismo para os consumidores (evento de revogação, introspect com cache curto ou denylist compartilhada) |
| D-06 | **Baixa** | Senha do PostgreSQL literal no compose; mesmo hash e sal para todas as contas | ST-07, ST-10 | Variáveis de ambiente fora do Git; sal por conta |
| D-07 | **Baixa** (documentação) | Formato dos eventos ambíguo: cada mensagem traz os mesmos campos três vezes (snake_case, camelCase e dentro de `payload`). O documento de alinhamento chama isso de "envelope híbrido" na linha 366 e de "flat payload" na linha 424 | Mensagem de `tenant_bloqueado` lida no Kafka (DT-21); `Docs/Alinhamento-Ecossistema-B2B.md` | Fixar um único formato no contrato do kit e dizer aos consumidores qual campo ler |

## 5. Lacunas de cobertura e de documentação

- **Concorrência no login:** a suíte do grupo testa o bloqueio só em sequência, por isso não detectou o D-02.
- **Seed sem `SUPPORT_AGENT`:** a impersonation só pôde ser testada com `PLATFORM_ADMIN`.
- **Pré-requisitos da suíte não documentados:** ela precisa do comando `docker` no PATH e falha se `ASPNETCORE_HTTP_PORTS` estiver definido, como acontece na imagem oficial do SDK. Sem isso, 87 testes falham por motivo de ambiente.
- **Contrato de revogação para consumidores:** não está escrito o que um serviço deve fazer depois de um logout ou de uma suspensão (D-05).
- **Rotação de chave:** não há procedimento descrito para trocar o `kid` sem derrubar os consumidores.
- **Integração ponta a ponta:** nenhum teste da turma usou ainda o Identity real atrás do gateway do kit.

## 6. Recomendações priorizadas

### 6.1 Equipe de Autenticação

| Prioridade | Ação | Resolve |
|---|---|---|
| 1 | Trocar a chave de assinatura e tirá-la do repositório | D-01 |
| 2 | Tornar atômico o contador de falhas de login e testar em paralelo | D-02 |
| 3 | Não aplicar o seed de demonstração no servidor | D-03 |
| 4 | Remover a exceção do `detail` dos erros | D-04 |
| 5 | Documentar a janela de revogação para consumidores ou oferecer mecanismo de revogação | D-05 |
| 6 | Unificar o formato dos eventos e corrigir o documento de alinhamento | D-07 |
| 7 | Documentar os pré-requisitos da suíte e acrescentar uma persona `SUPPORT_AGENT` ao seed | Lacunas da §5 |

### 6.2 Grupo de QA

| Prioridade | Ação |
|---|---|
| 1 | Repetir os scripts do QA no commit com as correções (D-01 a D-04) |
| 2 | Testar o Identity real atrás do gateway do kit, com Produtos, Mercado e Pedidos validando os tokens |
| 3 | Verificar o consumo dos 4 eventos pelos serviços que os assinam |
| 4 | Teste de carga em login e refresh, comparando com os RNF |
| 5 | Teste de rotação de chave quando a equipe definir o procedimento |

## 7. Limitações

- Ambiente local em Windows 11 com Docker Desktop; os serviços rodam em contêineres Linux.
- Os dados de teste são os do `seed-demo.sql` da própria equipe; este relatório não reproduz senhas, chaves nem tokens.
- Nenhum requisito específico do professor sobre autenticação foi fornecido ao QA além da especificação da equipe.
- Os resultados valem para o commit `5e43fcb`.

## 8. Reprodução

Scripts nesta pasta: [`qa-static-checks-identity.py`](qa-static-checks-identity.py), [`qa-dynamic-tests-identity.py`](qa-dynamic-tests-identity.py) (1ª rodada), [`qa-dynamic-tests-identity-r2.py`](qa-dynamic-tests-identity-r2.py) (2ª rodada), [`qa-integracao-produtos.py`](qa-integracao-produtos.py) e [`subir-ambiente-identity.sh`](subir-ambiente-identity.sh). A 2ª rodada lê a senha de demonstração do `pages/js/personas.js` do repositório testado ou da variável `QA_DEMO_PASSWORD`. Evidências em [`evidencias/`](evidencias/).

## 9. Resumo executivo

O Identity-Service está **funcionalmente conforme** à especificação: a suíte da equipe passou inteira (476/476) e 28 dos 30 testes independentes do QA foram aprovados, cobrindo login, sessão, contexto, impersonation, administração, RLS, eventos e falhas de Redis, PostgreSQL e Kafka. Tokens reais do Identity foram aceitos corretamente por outro microsserviço da turma (Produtos).

**Parecer: aprovado com ressalvas.** Antes da integração final, a equipe precisa corrigir:

1. **Crítico:** chave privada de assinatura versionada e usada no deploy (D-01).
2. **Alto:** bloqueio por tentativas contornável com requisições paralelas (D-02), encontrado nesta rodada.
3. **Alto:** contas de demonstração com senha pública no servidor (D-03).

O risco de integração mais relevante é que logout e suspensões não invalidam os tokens nos outros serviços antes de expirarem (D-05).
