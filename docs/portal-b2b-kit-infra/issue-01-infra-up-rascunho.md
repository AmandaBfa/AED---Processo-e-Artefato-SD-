# [QA] O kit não sobe numa máquina nova: `make infra-up` trava o banco e o gateway não inicia

**Grupo:** Teste/QA (Amanda, Antonio e Matheus)
**Versão testada:** `76f863b` (último commit da `main` em 30/11/2026)
**Severidade sugerida:** Média. Os grupos que clonarem o kit e seguirem o README não conseguem subir a infraestrutura local.

**Escopo:** afeta apenas o **ambiente local** (`docker-compose.yml` e `make infra-up`). O ambiente AWS (`docker-compose.aws.yml`, RDS e `nginx.aws.conf`) **não é afetado**: lá não há contêiner de PostgreSQL, e o gateway usa outro arquivo de configuração.

**Por que importa:** o README orienta os grupos a desenvolver e testar localmente ("1. Suba a infra base: `make infra-up`"). Sem o ambiente local, a única forma de testar integração é o deploy na AWS, que tem créditos limitados e fica desligada entre 0h e 10h. Hoje há testes de integração de outros grupos pendentes justamente por falta de Redpanda, gateway e réplicas rodando localmente.

## Resumo

Seguindo o README (`make env` e `make infra-up`, linhas 80 e 87) numa cópia limpa do kit, com volumes vazios:

1. O PostgreSQL primário **nunca termina a inicialização**. O banco `portal_b2b` não é criado.
2. Mesmo com o banco já criado, a réplica **não tem permissão para conectar**, e as gravações no primário ficam esperando para sempre.
3. O gateway **reinicia em loop** porque o `nginx.conf` exige os 18 serviços no ar.
4. Mesmo com os 18 serviços no ar, o gateway **não inicia** porque falta o `common_routes.conf` na imagem.

Entendemos que a replicação síncrona é requisito (RFI-08.1) e **não estamos propondo removê-la**. As correções sugeridas abaixo a mantêm.

O problema **não depende do SQL do grupo de Banco de Dados**: o travamento acontece no `CREATE DATABASE` feito pela própria imagem do Postgres, antes até do `database/01-init.sql` do kit.

## Como reproduzir

```bash
git clone https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra.git kit-limpo
cd kit-limpo
docker compose down -v   # garante volumes vazios, se já houver algo
make env
make infra-up
```

Depois de ~1 minuto:

```bash
docker exec portal-b2b-pg-primary psql -U portal_admin -d postgres \
  -c "select wait_event, now()-query_start, query from pg_stat_activity where wait_event='SyncRep'"
docker logs portal-b2b-gateway 2>&1 | grep emerg
```

Se o banco de vocês já existia antes da replicação síncrona entrar, o problema 1 não aparece. Por isso o `down -v` é necessário.

## Defeitos encontrados

### 1. A replicação síncrona trava a criação inicial do banco

- **Onde:** `docker-compose.yml`, linha 48: `synchronous_standby_names=FIRST 1 (walreceiver)` no `command` do `pg-primary`.
- **O que acontece:** na primeira subida, o entrypoint do Postgres liga um servidor temporário **com os mesmos parâmetros** e executa `CREATE DATABASE "portal_b2b"`. Esse comando espera a confirmação de uma réplica síncrona (`wait_event = SyncRep`). Só que o servidor temporário escuta apenas no socket local (`listen_addresses` vazio), então a réplica não consegue conectar. Um espera o outro indefinidamente.
- **Evidência:**
  ```
  pid | state  | wait_event | esperando_ha | query
   53 | active | SyncRep    | 00:05:22     | CREATE DATABASE "portal_b2b" ;
  synchronous_standby_names = FIRST 1 (walreceiver) | listen_addresses = '' | pg_stat_replication = 0
  ```
  Log da réplica: `pg-primary:5432 - no response` (repetido). Subir a `pg-replica` ou rodar `make up` não muda nada.
- **Causa comprovada:** a mesma cópia, com **somente** essa linha removida, inicializa normalmente: `portal_b2b` criado, 9 schemas do `01-init.sql` e `PostgreSQL init process complete`.
- **Sugestão (mantém a replicação síncrona):** tirar o parâmetro do `command` e ativá-lo no fim da inicialização, com um script em `docker-entrypoint-initdb.d`. O valor passa a valer na reinicialização que o próprio entrypoint faz logo depois:
  ```sql
  -- database/99-sync-replication.sql
  ALTER SYSTEM SET synchronous_standby_names = 'FIRST 1 (walreceiver)';
  ```

### 2. O `pg_hba.conf` não permite a conexão de replicação

- **Onde:** não há regra `replication` para a rede do Compose. A imagem só gera `host all all all scram-sha-256`, que **não cobre** conexões de replicação.
- **O que acontece:** com o banco já inicializado e a replicação síncrona ativa, a réplica é recusada, e qualquer gravação no primário fica esperando a confirmação dela.
- **Evidência:**
  ```
  pg_basebackup: error: ... FATAL: no pg_hba.conf entry for replication connection
  from host "172.19.0.12", user "portal_admin", no encryption
  ```
  Uma gravação simples (`create table` e `insert`) ficou bloqueada até ser cortada em 20 s.
- **Sugestão:** um script de inicialização que acrescente a regra, por exemplo:
  ```sh
  # database/00-replication-hba.sh
  echo "host replication portal_admin samenet scram-sha-256" >> "$PGDATA/pg_hba.conf"
  ```
  Além disso, incluir `pg-replica` no `make infra-up`. Com a replicação síncrona ligada, sem a réplica nenhuma gravação conclui.

### 3. O gateway exige os 18 serviços no momento em que inicia

- **Onde:** `gateway/nginx.conf`, blocos `upstream` a partir da linha 35, com hosts fixos (`app1-produtos:8102` etc.). O `depends_on` do gateway lista só `app1-usuarios`, `app2-usuarios` e `frontends`.
- **O que acontece:** o `make infra-up` sobe o gateway sem os outros serviços, e o nginx aborta ao não resolver os nomes, reiniciando em loop.
- **Evidência:** `[emerg] host not found in upstream "app1-produtos:8102" in /etc/nginx/nginx.conf:42`. Foram 21 reinícios no Windows e 12 no macOS, com `/health` sem resposta.
- **Causa comprovada:** com o banco funcionando e o `common_routes.conf` presente, o erro continua no `infra-up` e some quando todos os serviços estão no ar.
- **Pergunta:** o `make infra-up` deveria entregar o gateway funcionando sem os serviços, como o README promete (`Gateway (Borda): http://localhost:8080`)? Se sim, uma opção é a resolução dinâmica (`resolver 127.0.0.11` com o upstream em variável), que permite ao nginx subir e responder 502 só para o serviço ausente. Se não, sugerimos tirar o gateway do `infra-up` ou ajustar o README.

### 4. `common_routes.conf` não é copiado para a imagem do gateway

- **Onde:** `gateway/nginx.conf`, linhas 109 e 134 (`include /etc/nginx/common_routes.conf;`). O `gateway/Dockerfile`, linha 12, copia apenas o `nginx.conf`.
- **Evidência:** com os 18 serviços no ar: `[emerg] open() "/etc/nginx/common_routes.conf" failed (2: No such file or directory) in /etc/nginx/nginx.conf:109`.
- **Causa comprovada:** montando **somente** esse arquivo no contêiner, o gateway sobe e `/health` responde 200.
- **Sugestão:** no `gateway/Dockerfile`:
  ```dockerfile
  COPY common_routes.conf /etc/nginx/common_routes.conf
  ```

## Reprodução

| Máquina | Sistema | Docker | Defeitos 1 e 3 | Testes de causa (1 a 4) |
|---|---|---|---|---|
| Matheus | Windows 11 Pro (x86_64) | 29.10.1 | Reproduzidos | Comprovados |
| Matheus | macOS 27.0.1 (Apple Silicon) | 29.5.2 (Colima) | Reproduzidos | — |
| Antonio | Windows | 29.4.3 | Reproduzidos | Comprovados (1, 2 e 4)* |

\* Na máquina do Antonio, o teste do defeito 4 confirmou que o erro do `common_routes.conf` some ao montar o arquivo. O `/health` ainda não respondeu porque um serviço (`app2-transportadoras`) não estava pronto naquele momento, o que é o próprio defeito 3.

## Evidências

Logs completos e scripts usados (cada teste de causa muda uma única coisa numa cópia limpa):
- [`docs/portal-b2b-kit-infra/evidencias/`](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/tree/main/docs/portal-b2b-kit-infra/evidencias)
  - `2026-11-30-teste-make-infra-up-matheus-windows.log` e `...-matheus-macos.log`: reprodução do `make infra-up`
  - `2026-11-30-teste-make-infra-up-antonio-windows.log`: reprodução independente
  - `2026-11-30-teste-causa-matheus-windows.log` e `...-antonio-windows.log`: testes de causa
  - `teste-make-infra-up-matheus-windows.sh` e `teste-causa-matheus-windows.sh`: scripts para vocês reproduzirem

Ficamos à disposição para testar de novo depois das correções.
