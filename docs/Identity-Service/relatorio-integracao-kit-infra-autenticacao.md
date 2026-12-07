# Relatório de QA: Autenticação integrada ao kit de Infraestrutura

**Responsável:** Kayky Momoli, Grupo de Testes / QA (entrega de Autenticação)
**Data da execução:** 06/12/2026
**Versões testadas:** kit `Printf-PedroCardoso/portal-b2b-kit-infra` @ `7dec127` e Identity-Service `Matheus-Allvz/Identity-Service` @ `3ca868b` (os dois na `main` de 06/12/2026)
**Ambiente:** somente local (Windows 11, Docker Desktop 29.5.3, 16 GB). Nenhum teste tocou o ambiente público ou a AWS de nenhuma equipe.
**Parecer:** **integração aprovada com ressalvas.** Depois de montado, o núcleo da autenticação funciona dentro do kit. Mas o kit, como está, não sobe o Identity sem quatro contornos (seção 3).

---

## 1. Resumo

Subimos o kit de Infra (banco primário e réplica, Redpanda de 3 nós com TLS e SASL, Redis, gateway Nginx, health-aggregator e os serviços de exemplo do kit) com **duas réplicas do Identity-Service no lugar de `app1-usuarios` e `app2-usuarios`**. Todos os testes passaram pelo gateway (`https://127.0.0.1:8443`).

| Resultado | Quantidade |
|---|---|
| Testes executados | 17 (KT-01 a KT-17) |
| Aprovados | 12 (o KT-09 foi aprovado na reexecução; ver 4) |
| Reprovados | 5 |
| Achados novos | 8 (K-01 a K-08): 3 altos, 4 médios e 1 baixo |

**O que funciona dentro do kit:**
- login pelo gateway com token RS256;
- JWKS publicado pela borda;
- balanceamento entre as duas réplicas;
- logout numa réplica revogando o token na outra (Redis compartilhado);
- detecção de reuso do refresh token entre réplicas;
- queda de uma réplica sem interromper o login;
- Redis fora do ar → 503 e recuperação sozinha;
- limite de payload (413) e de requisições (429);
- evento `tenant_bloqueado` entregue ao Redpanda com TLS e SASL.

**O que não funciona:**
- o Redpanda do kit não inicia;
- o banco do kit não comporta o Identity;
- o tópico `usuario_cadastrado` não existe, e o evento se perde;
- o identificador de rastreio se quebra entre o gateway e o Identity;
- os serviços de exemplo do kit recusam o token do Identity e aceitam requisições sem token;
- o healthcheck do kit marca o Identity como `unhealthy`;
- o bloqueio por senha (D-02) continua burlável.

## 2. Escopo

**Executado:** integração do Identity com o gateway, o Redis, o PostgreSQL e o Redpanda do kit; alta disponibilidade (2 réplicas); eventos; compatibilidade dos serviços de exemplo do kit com o token do Identity; reverificação dos defeitos D-01 a D-07 na versão nova do Identity.

**Não executado, e por quê:**
- **AWS:** fora do escopo (só ambiente local). Além disso, o commit `5c1565a` do kit diz que a conta AWS foi suspensa. Isso não foi verificado.
- **Observabilidade** (Prometheus, Grafana, Loki, Jaeger): não subimos essa parte do kit. O `/metrics` do Identity não foi testado pelo Prometheus.
- **Front-ends e carga:** fora do foco de autenticação.
- **D-05 e D-07:** não reavaliados nesta rodada.

## 3. Montagem do ambiente e contornos necessários

| # | Problema na subida | De quem | Contorno usado (sem alterar o kit) | Evidência |
|---|---|---|---|---|
| C-1 | Redpanda não inicia: `Argument parse error: unrecognised option '--set=redpanda.kafka_api_tls=...'` | Infra (K-01) | Override `kit-infra/compose.qa-redpanda-fix.json`: TLS via `rpk redpanda config set` e `enable_sasl`/`superusers` via `.bootstrap.yaml` | `2026-12-06-kit-redpanda-nao-inicia-kayky.log` |
| C-2 | `gen_certs.sh` falha no Git Bash do Windows (caminhos `/tmp` no OpenSSL nativo e quebras de linha CRLF) | Ambiente (não é defeito do kit) | Script do próprio kit rodado num contêiner Alpine | — |
| C-3 | Identity não sobe com o banco do kit (`permission denied for schema public`; com `DB_SCHEMA=usuarios`, "schema 'usuarios' não existe") | Infra/DBA (K-02) | Papel de DBA: `CREATE SCHEMA usuarios`, migração com o usuário administrador e depois `svc_usuarios` só com DML + `identity_app` | `2026-12-06-kit-banco-tentativa1-kayky.log`, `...tentativa2...` |
| C-4 | Envio de eventos em loop de erro: `relation "outbox_message" does not exist` | Identity (K-03) | `GRANT USAGE ON SCHEMA usuarios TO identity_app` | `2026-12-06-kit-banco-tentativa3-usage-kayky.log` |

Comandos de DBA aplicados no C-3 e no C-4 (no banco local do kit):

```
CREATE SCHEMA usuarios AUTHORIZATION portal_admin;
-- migração do Identity com AUTO_MIGRATE=true e DB_SCHEMA=usuarios, usando portal_admin (uma vez)
GRANT USAGE ON SCHEMA usuarios TO identity_app, svc_usuarios;
GRANT identity_app TO svc_usuarios;
GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA usuarios TO svc_usuarios;
GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA usuarios TO svc_usuarios;
-- seed-demo.sql aplicado com search_path=usuarios (somente local)
-- réplicas sobem com svc_usuarios, AUTO_MIGRATE=false e DB_SCHEMA=usuarios
```

A chave de assinatura usada é uma chave RSA de 2048 bits gerada só para este teste. Ela fica na pasta temporária do QA e não foi versionada. As senhas do kit são aleatórias e locais, no `.env` (que não é versionado).

## 4. Casos de teste

| ID | Teste | Resultado | Evidência principal |
|---|---|---|---|
| KT-01 | JWKS publicado pelo gateway | ✅ | 200, kid da chave do teste, sem parte privada, `X-Service-Name: usuarios-service` |
| KT-02 | HTTP 8080 → HTTPS | ✅ | 301 para `https://…:8443`; ver observação O-1 |
| KT-03 | Login pelo gateway: token RS256 com `iss`/`aud` iguais aos do kit | ✅ | `iss=identity-service`, `aud=b2b-platform`, `expires_in=900` |
| KT-04 | Balanceamento ativo-ativo | ✅ | 20 chamadas: 10 em cada réplica |
| KT-05 | Logout numa réplica revoga o token na outra | ✅ | logout 204 na app2; 10× `/me` = 401 `ERR-AUTH-002` nas duas réplicas |
| KT-06 | Rotação e reuso do refresh token entre réplicas | ✅ | refresh 200 (app2); reuso 401 `ERR-AUTH-006` (app1); token novo revogado, 401 `ERR-AUTH-005` |
| KT-07 | Troca de contexto SINGLE pelo gateway | ✅ | `view_mode=SINGLE`, `active_scope=SUPPLIER` |
| KT-08 | Mesmo `X-Correlation-Id` no gateway e no Identity | ❌ | K-05 |
| KT-09 | Limite de requisições do gateway (429) | ✅ (reexecução) | 1ª tentativa com 300 logins: nenhum 429, porque o login (Argon2) não chega a 100 req/s. Isso é limite do teste, não defeito. Reexecução em `/.well-known/jwks.json` e `/auth/me` a ~700 req/s: 463 e 470 respostas 429 em 600 |
| KT-10 | Limite de payload de 1 MB | ✅ | 413 antes de chegar ao Identity |
| KT-11 | Cadastro de usuário publica `usuario_cadastrado` | ❌ | K-04 |
| KT-12 | Suspensão de tenant publica `tenant_bloqueado` (TLS + SASL) | ✅ | outbox `PUBLISHED`; mensagem lida do Redpanda com SASL_SSL, com o tenant correto |
| KT-13 | Serviço de exemplo do kit (`fornecimentos-service`) aceita o token do Identity | ❌ | K-06 |
| KT-14 | Healthcheck do kit para as réplicas do Identity | ❌ | K-07 |
| KT-15 | Queda de uma réplica não interrompe o login | ✅ | `app1-usuarios` parada: 20/20 logins com 200 |
| KT-16 | Redis do kit fora: recusa segura e recuperação | ✅ | 503 `ERR-SYS-002`; 200 depois de religar o Redis |
| KT-17 | Bloqueio após 5 senhas erradas, com 2 réplicas e rajadas paralelas | ❌ | K-08 (D-02) |

## 5. Achados

### K-01 (Alta, Infra): o Redpanda local não inicia com o `docker-compose.yml` atual

- **Fato:** com o comando do `rp-0` exatamente como está no compose (`7dec127`), o processo termina com `Argument parse error: unrecognised option '--set=redpanda.kafka_api_tls=...'`. O `rpk` v24.1.8 repassa esse `--set` direto ao binário. Com o TLS corrigido, o erro passa para `--set=redpanda.superusers=[admin]`.
- **Impacto:** `make infra-up` / `make up` não sobem a mensageria, e nenhum serviço do portal publica eventos localmente. É o mesmo sintoma já registrado em 04/12 (`afa8bf3`). O commit de hoje (`7dec127`) mexeu só na configuração da AWS.
- **Sugestão:** pôr `enable_sasl` e `superusers` num `.bootstrap.yaml` (são propriedades do cluster) e o `kafka_api_tls` no `redpanda.yaml` ou via `rpk redpanda config set`, como no override `kit-infra/compose.qa-redpanda-fix.json`.

### K-02 (Alta, Infra/DBA): o banco do kit não comporta o Identity-Service

- **Fato:** `svc_usuarios` não tem `CREATE` em `public`, não pode criar papéis, e o kit não cria o schema `usuarios`. Com `AUTO_MIGRATE=true`, o Identity falha com `42501: permission denied for schema public` e o contêiner reinicia sem parar. Com `DB_SCHEMA=usuarios`, encerra dizendo que o schema não existe. Esse segundo comportamento é correto e bem sinalizado pelo Identity.
- **Impacto:** o serviço de autenticação real não sobe no kit sem intervenção manual de DBA. Os itens D-ECO-06 e D-ECO-12 do `Alinhamento-Ecossistema-B2B.md` continuam abertos do lado da Infra.
- **Sugestão:** um script de provisionamento no kit, como na seção 3 (schema `usuarios`, migração por um usuário com DDL e `GRANT identity_app` + DML a `svc_usuarios`). Ou combinar com o Identity um DDL completo para DBAs, como o que já existe para a migração `AddUserProvisioning`.

### K-03 (Média, Identity): com `DB_SCHEMA`, o papel `identity_app` fica sem `USAGE` no schema

- **Fato:** depois da migração em `usuarios`, `has_schema_privilege('identity_app','usuarios','USAGE') = false`, embora `identity_app` tenha `SELECT` nas tabelas. Como o serviço faz `SET LOCAL ROLE identity_app`, o worker da outbox falhou 249 vezes em cerca de 40 s com `relation "outbox_message" does not exist`. Bastou o `GRANT USAGE` para normalizar.
- **Não verificado:** se login e demais consultas com RLS falham da mesma forma (corrigimos antes de testar).
- **Sugestão:** a migração conceder `USAGE` no schema configurado quando ele não é `public`, ou o README e o DDL para DBAs incluírem esse `GRANT`. Hoje ele só aparece como exemplo genérico no `Guia-RLS-Contexto-Banco.md`.

### K-04 (Média, Infra): tópico `usuario_cadastrado` não provisionado; o evento se perde

- **Fato:** o cadastro (EP-15) devolveu 201, mas a mensagem da outbox terminou em `FAILED` com `retry_count=5` (`Local: Unknown topic`). No kit, `auto_create_topics_enabled=false`, e o `init_topics.sh` cria só 4 dos 5 tópicos do Identity. A seção 4.1 do alinhamento já pede o 5º.
- **Sugestão:** acrescentar `usuario_cadastrado` (e sua DLT) ao `init_topics.sh` e ao `CONTRACTS.md`.

### K-05 (Média, Infra; D-ECO-08): o identificador de rastreio se quebra entre o gateway e o Identity

- **Fato:** sem cabeçalho do cliente, o gateway gera um identificador de 32 caracteres hexadecimais. O Identity não aceita esse formato e gera outro (UUIDv7). A resposta sai com **dois `X-Correlation-Id` diferentes**, e o log do gateway e o do Identity registram identificadores diferentes. O mesmo ocorre com um valor do cliente fora do formato UUID. Com um UUID enviado pelo cliente, o valor é preservado, mas o cabeçalho sai duplicado.
- **Impacto:** não dá para seguir uma requisição da borda até o Identity nos logs.
- **Sugestão:** o gateway gerar o identificador no formato UUID com hífens e não acrescentar o cabeçalho quando o serviço já o devolve. Ou o Identity passar a aceitar o formato de 32 caracteres.

### K-06 (Média, Infra/Grupo 2; D-ECO-03): os serviços de exemplo do kit não interoperam com o token do Identity

- **Fato:** no `fornecimentos-service` do kit, um token válido do Identity (fornecedor ou comprador) recebe 401 "Token Inválido". **Sem token, o cadastro é aceito (201).** O `services/common/auth.py` valida HS256 com `JWT_SECRET_KEY` e lê o claim `perfil`, enquanto o Identity emite RS256 via JWKS com `active_scope`.
- **Impacto:** um serviço feito a partir do modelo do kit recusa usuários reais e aceita anônimos. A validação RS256/JWKS pedida no alinhamento (seção 3.3) ainda não foi aplicada.
- **Sugestão:** trocar o validador comum pelo de JWKS, recusando requisições sem token nas rotas protegidas.

### K-07 (Baixa, Infra + Identity): o healthcheck do kit marca o Identity como `unhealthy`

- **Fato:** o healthcheck comum do kit roda `python3`, que não existe na imagem do Identity (`/bin/sh: 1: python3: not found`). Já o `/health/ready` do health-aggregator mostra as duas réplicas como `up`: as duas fontes se contradizem.
- **Sugestão:** sobrescrever o healthcheck do `usuarios` com o script `healthcheck` que a própria imagem do Identity oferece (ex.: `curl -f http://127.0.0.1:8101/health`), ou usar uma verificação que não dependa de linguagem.

### K-08 (Alta, Identity; é o D-02): o bloqueio por senha continua burlável na versão nova

- **Fato:** 30 senhas erradas em 3 rajadas paralelas de 10, distribuídas entre as duas réplicas (14/16), deixaram o contador em **3** e a conta **ACTIVE**. O login com a senha certa funcionou em seguida.
- **Causa no código de `3ca868b`:** `src/IdentityService/Modules/M01Login/CredentialFailureHandler.cs`, linhas 35–37. A lógica mudou de arquivo, mas continua lendo o contador, somando 1 em memória e gravando de volta, sem trava. Com duas réplicas, o efeito é o mesmo de antes.
- **Sugestão:** incremento atômico no banco (`UPDATE … SET failed_login_attempts = failed_login_attempts + 1 … RETURNING`) ou bloqueio da linha.

### Observação O-1 (informativa): 301 em POST

Um `POST` em HTTP recebe 301. Pelo padrão HTTP, clientes podem repetir como `GET` e perder o corpo. Um 308 preservaria o método. Não impede o uso, porque os clientes devem usar HTTPS direto.

## 6. Defeitos anteriores (relatório de 30/11) na versão `3ca868b`

| ID | Situação | Evidência |
|---|---|---|
| D-01 Chave privada versionada | **Removida do compose** (`0c029db`), que agora exige `JWT_RSA_PRIVATE_KEY_PEM` do `.env`. **Continua no histórico do git** (presente em `5e43fcb`), então deve ser considerada comprometida. A troca da chave em ambiente real **não foi verificada** | `git grep` no histórico |
| D-02 Bloqueio burlável | **Continua** | KT-17 / K-08 |
| D-03 Seed de demonstração em produção | **Corrigido:** o `deploy.sh` só aplica a seed com `APPLY_DEMO_SEED=true` (padrão `false`) | `deploy.sh`, linhas 94–96 |
| D-04 Exceção no `detail` | **Corrigido:** token malformado pelo gateway recebe `detail` genérico, sem stack trace | resposta 401 `ERR-AUTH-002` |
| D-05 Revogação não chega aos consumidores | Não reavaliado. O validador comum do kit também não consulta a lista de revogação | — |
| D-06 Segredos literais e mesmo hash | **Parcial:** cada persona tem agora salt e hash próprios. A senha de demonstração continua a mesma para todas (por desenho da demo) | `seed-demo.sql` |
| D-07 Formato do evento ambíguo | Não verificado | — |

## 7. Limitações

- O kit foi montado com 4 contornos (seção 3). Os resultados valem para essa montagem; sem eles, o Identity não sobe no kit.
- Redpanda em `--mode=dev-container`, certificado autoassinado e uma única máquina.
- O passo de DBA foi feito pelo QA, imitando o processo da AWS descrito pelo Identity. Pode diferir do que a Infra e o grupo de Banco vão adotar.
- Usamos `127.0.0.1` em vez de `localhost`: no Windows, `localhost` tenta primeiro `::1`, onde o gateway não escuta, e cada conexão espera ~21 s. É limitação do ambiente, não defeito.

## 8. Reprodução

Arquivos nesta pasta:
- `kit-infra/qa-kit-identity-tests.py`: os testes KT-01 a KT-17;
- `kit-infra/compose.qa-redpanda-fix.json`: o contorno C-1;
- `kit-infra/compose.qa-identity.json`: troca de `app1/app2-usuarios` pela imagem do Identity; segredos lidos de variáveis de ambiente.

Passos:
1. **Kit (`7dec127`):** `.env` com senhas locais; certificados com `scripts/gen_certs.sh` (num contêiner Linux, no Windows).
2. **Base:** `docker compose -f docker-compose.yml -f <compose.qa-redpanda-fix.json> up -d pg-primary pg-replica rp-0 rp-1 rp-2 redis`, depois `scripts/init_topics.sh`.
3. **Identity (`3ca868b`):** `docker build -t qa/identity-service:3ca868b .`; aplicar os passos de DBA da seção 3.
4. **Réplicas do Identity:** com `QA_JWT_PEM`, `QA_AUTO_MIGRATE=false` e `QA_DB_SCHEMA=usuarios` definidos, `docker compose ... -f <compose.qa-identity.json> up -d app1-usuarios app2-usuarios`. Depois, os demais `app1-*`/`app2-*`, o `health-aggregator` e o `gateway`.
5. **Testes:** `python -I qa-kit-identity-tests.py <pasta-do-kit> <Identity>/pages/js/personas.js <saida.json>`.

Evidências em `evidencias/2026-12-06-kit-*-kayky.*`.

## 9. Recomendações

**Para a Infra (kit):**
1. Corrigir a configuração do Redpanda (K-01).
2. Provisionar o banco do Identity (K-02).
3. Criar o tópico `usuario_cadastrado` (K-04).
4. Corrigir o identificador de rastreio (K-05).
5. Trocar o validador comum para RS256/JWKS (K-06).
6. Ajustar o healthcheck do `usuarios` (K-07).

**Para a Autenticação (Identity):**
1. Corrigir o bloqueio por senha (K-08 / D-02).
2. Conceder ou documentar o `USAGE` no schema (K-03).
3. Confirmar a troca da chave que esteve no histórico do git (D-01).

**Para o QA:**
1. Repetir o KT-11, o KT-13 e o KT-17 depois das correções.
2. Testar a coleta do `/metrics` pelo Prometheus do kit.
3. Reavaliar D-05 e D-07.
