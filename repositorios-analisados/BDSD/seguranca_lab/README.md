# BDSD: laboratório de segurança (Aula 09)

Prova, num banco de teste, que um comprador não vê nem altera as demandas de outro, e mostra como diagnosticar, registrar e conferir os acessos. Segue os slides da Aula 09, do diagnóstico (slides 24 e 25) à nota de SQL injection (slide 23).

**As 13 tabelas do `public` não mudam.** Não há tabela, coluna, índice, constraint nem trigger novo no `public`, e nenhuma FK de outro schema aponta para ele. O laboratório só liga a RLS em `demanda`, concede privilégios e cria objetos no schema `seguranca`. Com a RLS, os papéis, a view, os GRANTs do kit e os logs aplicados, os 47 critérios que o `05_testes_aceitacao.sql` verifica continuam atendidos.

Tudo roda em banco de teste, como pedem os slides 14 e 25 ("não alterar a base original"). Nada foi aplicado no RDS.

## O que cada slide virou

| Slide | Assunto | Onde está |
|---|---|---|
| 6, 8, 9 | Roles, GRANT e conferência pelo catálogo | `01`, `05`, `07` |
| 7 | Administrador, serviço, leitor e auditor | `08` e testes L e U do `09` |
| 10 | Privilégios em tabelas futuras | `06` e item D6 do `07` |
| 12, 13, 15, 17 | RLS, bloqueio por padrão, `USING` e `WITH CHECK` | `01` e `04` |
| 14, 18 | Clone, dados fictícios e duas sessões | `03` e `04` |
| 16 | Identidade por empresa e pool de conexões | `01` e testes K do `09` |
| 19 | View com `security_invoker` | `08` e testes V do `09` |
| 20 | `SECURITY DEFINER` com `search_path` fixo | `01` e item D8 do `07` |
| 21 | TLS, `pg_hba.conf` e SCRAM | Documentado na seção "Conexão", com os itens D10 a D12 do `07`. Sem teste de conexão |
| 22 | Logs e `pg_stat_activity` | `02`, `10` e `evidencias/log_servidor.txt` |
| 23 | SQL injection | Seção "SQL injection" abaixo |
| 24, 25 | Checklist e desafio final | `06`, `07` e as duas seções seguintes |

## Arquivos

| Arquivo | O que faz | Vai além do teste? |
|---|---|---|
| `01_rls_demanda.sql` | Liga a RLS em `public.demanda` e cria as 4 políticas. Cria o schema `seguranca`, o vínculo papel → empresa e a função `seguranca.empresa_do_papel()` | Candidato ao RDS |
| `02_logs.sql` | Liga os logs de conexão, de erro e de comandos que alteram dados | Parâmetros são da Infra |
| `03_identidades_e_dados_lab.sql` | Cria os logins de teste e uma compradora B fictícia | Só teste |
| `04_teste_dois_compradores.sql` | Dois compradores rodam o mesmo SELECT; o B tenta 11 acessos indevidos | Só teste |
| `05_evidencias_catalogo.sql` | Confere roles, políticas e privilégios pelo catálogo | Só leitura |
| `06_cenario_infra_lab.sql` | Recria no teste as 9 roles `svc_*` e os GRANTs do kit da Infra | Só teste |
| `07_diagnostico.sql` | Inventário de roles, GRANTs, RLS, funções, views e parâmetros | Só leitura |
| `08_papeis_e_view.sql` | Cria os papéis de leitor e de auditor e a view `seguranca.minhas_demandas` | Candidato ao RDS |
| `09_teste_papeis_view_pool.sql` | Testa o GRANT amplo, a view, o leitor, o auditor e o pool | Só teste |
| `10_sessoes_ativas.sql` | Consulta as sessões abertas em `pg_stat_activity` | Só leitura |
| `executar_lab.sh` | Monta o banco do zero, roda tudo e grava as saídas em `evidencias/` | Só teste |

## Como rodar

Precisa de `docker` e de um container PostgreSQL 17 de teste com a pasta do BDSD montada em `/bdsd`. A versão 17.6 é a mesma do RDS:

```bash
docker run -d --name bdsd-pg176 -e POSTGRES_PASSWORD=<senha de teste> -v <pasta do BDSD>:/bdsd:ro,z postgres:17.6-alpine
```

```bash
./executar_lab.sh
```

O script apaga e recria o banco `lab_seguranca` e as roles do laboratório, incluindo as `svc_*` do cenário, e liga os logs no servidor do container. Ele só alcança um container local, por `docker exec`, e se recusa a rodar se o servidor tiver um banco `portal_b2b`. Nunca apontar para um servidor de verdade.

No fim, o script confere sozinho os resultados centrais (47 critérios, número de erros esperados nos testes e no log, sessões e pool) e termina com erro se algum divergir. As evidências antigas são apagadas no início de cada execução.

## Checklist de auditoria (slide 24)

O `07_diagnostico.sql` roda duas vezes: antes da RLS, com o banco como o kit da Infra o deixa (`evidencias/diagnostico_antes.out`), e no fim (`evidencias/diagnostico_depois.out`).

O "antes" é uma reprodução: o `06_cenario_infra_lab.sql` repete os GRANTs do kit da Infra (repositório `Printf-PedroCardoso/portal-b2b-kit-infra`, commit `cab3ad1`). Ninguém do grupo tem acesso ao RDS, então o estado real de lá não foi conferido. O `07` só lê o catálogo e pode ser rodado no RDS pela Infraestrutura.

**1. Identidades: quem possui LOGIN ou SUPERUSER?** (itens D1, D2 e D12)

- No cenário reproduzido há um superusuário (`postgres`) e 9 logins de serviço `svc_*`, sem SUPERUSER, BYPASSRLS, CREATEROLE nem CREATEDB.
- Pelo kit, o administrador do RDS é o `portal_admin`. Quais atributos ele tem lá, só o `07` rodado no RDS responde.
- O kit tem um arquivo de ambiente local (`services/common/db_roles.sql`) que cria `portal_admin` como SUPERUSER e traz senhas fixas no texto. Os scripts do RDS que lemos não chamam esse arquivo; neles, as senhas vêm de variáveis de ambiente.

**2. Privilégios: quais GRANTs estão amplos?** (itens D3 a D6)

- As 9 roles `svc_*` têm SELECT, INSERT, UPDATE e DELETE nas 13 tabelas do `public`. Cada serviço pode ler e alterar as tabelas de todos os outros.
- O teste mostra o efeito: o serviço de logística lê o hash de senha de todas as empresas (G1) e altera pedidos (G2).
- O `ALTER DEFAULT PRIVILEGES` do kit dá o mesmo acesso a toda tabela futura criada por `portal_admin` no `public`.
- O script de migração do kit reaplica esses GRANTs a cada execução, então um REVOKE feito à mão não dura.
- `PUBLIC` pode conectar ao banco, criar tabela temporária e usar o schema `public`. Não pode criar objeto no `public`.

**3. Isolamento: a RLS protege as demandas privadas?** (itens D7 a D9)

- Antes: nenhuma tabela tinha RLS. Qualquer `svc_*` lia todas as demandas.
- Depois: `public.demanda` tem RLS ligada e forçada, com 4 políticas. Os testes A, B e K provam que cada comprador só vê e grava o que é da própria empresa.
- As outras 12 tabelas continuam protegidas apenas por GRANT.
- O dono das tabelas no teste é superusuário, e superusuário ignora a RLS mesmo com `FORCE`.

**4. Evidências: como registrar e verificar acessos?** (item D10)

- Antes: `log_connections` desligado e `log_statement = none`, que é o padrão do PostgreSQL. O servidor não registrava quem conectou nem o que foi alterado. O script devolve os logs do servidor de teste a esse padrão antes de medir.
- Depois: o log registra conexões, método de autenticação, erros e comandos que alteram dados, com usuário, banco e aplicação em cada linha.
- `pg_stat_activity` mostra as sessões abertas naquele instante. Não guarda histórico.
- Nenhuma extensão de auditoria está carregada no servidor de teste (`shared_preload_libraries` vazio), então leituras não ficam registradas.
- No Terraform do kit, o RDS só tem `rds.force_ssl = 1` e `log_min_duration_statement = 1000`. Não há parâmetro de log de conexão nem pgAudit.

## Desafio final (slide 25)

| Passo | O que foi feito | Evidência |
|---|---|---|
| 1. Diagnosticar | Inventário de roles e privilégios, antes e depois | `diagnostico_antes.out`, `diagnostico_depois.out` |
| 2. Implementar | RLS em `demanda` no banco de teste, mais papéis e view | `01_rls_demanda.sql`, `08_papeis_e_view.sql`, `catalogo.out` |
| 3. Testar | Duas identidades, 11 tentativas indevidas, pool, leitor e auditor | `teste_dois_compradores.out`, `teste_papeis_view_pool.out` |
| 4. Justificar | Riscos e limites declarados | Seções "Limitações" e "Para levar ao RDS" |

## Como funciona a RLS

1. A tabela `seguranca.papel_empresa` diz a qual empresa cada papel de comprador pertence. Ela fica fora do `public` e não tem FK para `public.empresa`, para não criar gatilhos internos nem travar exclusões no `public`.
2. As políticas de `public.demanda` só liberam a linha quando `comprador_id = seguranca.empresa_do_papel(current_user)`. `USING` filtra o que se enxerga e `WITH CHECK` valida o que se grava.
3. O `current_user` é calculado pelo PostgreSQL, fora da função. O cliente não consegue informá-lo, como faria com uma variável de sessão (o risco que o slide 16 aponta).
4. A função é `SECURITY DEFINER` com `search_path` fixo (slide 20). O comprador executa a função, mas não lê a tabela de vínculo.
5. A função só responde se o login real (`session_user`) puder assumir aquele papel. Assim um comprador não usa a função para descobrir a empresa de outro. O item C8 do catálogo lista quem pode assumir cada papel.
6. `FORCE ROW LEVEL SECURITY` aplica as políticas também ao dono da tabela, desde que ele não seja superusuário.

## Pool de conexões (slide 16)

Com pool, uma mesma conexão atende requisições de empresas diferentes. O desenho testado é este:

- O login do pool (`servico_pool`) não tem privilégio próprio em `demanda`. Ele é membro do papel de cada comprador com `INHERIT FALSE, SET TRUE`: não herda nada, só pode assumir o papel.
- Cada requisição roda numa transação que começa com `SET LOCAL ROLE <papel do comprador>`. O contexto acaba sozinho no COMMIT ou no ROLLBACK.

```sql
BEGIN;
SET LOCAL ROLE comprador_a;
SET LOCAL application_name = 'pool:comprador_a';
-- consultas da requisição
COMMIT;
```

O que os testes K mostram, numa única conexão:

- Sem contexto, o login do pool recebe `permission denied` (K1 e K3). Esquecer o contexto bloqueia, não libera.
- Dentro da transação, ele só vê e grava as linhas do papel assumido (K2 e K4). Trocar de contexto e tentar gravar para a outra empresa falha (K4).
- **O jeito errado:** `SET ROLE` de sessão, sem `RESET`, continua valendo na requisição seguinte, que vê as demandas da empresa anterior (K5). É o vazamento de contexto que o slide descreve.

Limites deste desenho:

- **Um papel por empresa.** Serve para poucas empresas. Com muitas, criar e manter um papel para cada uma deixa de ser prático.
- **O serviço é a fronteira de confiança.** O login do pool pode assumir qualquer empresa de que é membro. A RLS impede que um comprador engane o banco; não impede que o serviço escolha a empresa errada.
- **O log mostra o login do pool**, não a empresa. O `SET LOCAL application_name` da requisição aparece no log e ajuda a distinguir.
- **O `application_name` é visível a todos.** Qualquer login do banco lê esse campo das sessões alheias em `pg_stat_activity` (teste E2). Com o nome do papel nele, um comprador consegue ver que outra empresa está ativa naquele instante. Em uso real, o valor deveria ser um identificador que não revele a empresa, como o número da requisição.
- **Não usamos variável de sessão** (`SET app.empresa_id`). Ela resolveria o problema de escala, mas quem consegue executar SQL consegue trocá-la. O teste B12 mostra que, aqui, trocá-la não tem efeito.

## View com `security_invoker` (slide 19)

A view `seguranca.minhas_demandas` é criada com `security_invoker = true`. A consulta roda com os privilégios e as políticas de quem consulta, então cada comprador vê pela view só as próprias demandas (V1 e V2).

O contraste foi medido com duas views tradicionais, criadas e apagadas dentro do teste:

- **Dono superusuário (V3): vaza.** O comprador B vê as 2 demandas. O motivo é o dono ignorar a RLS, não a view em si. É o caso realista quando as views são criadas pelo administrador.
- **Dono comum sem política (V4): 0 linhas.** A RLS se aplica ao dono, que não tem política.

## Leitor e auditor (slide 7)

- **`portal_leitor`:** lê só o catálogo, `categoria_produto` e `produto`. Não lê `empresa` nem `demanda` e não grava nada (L1 a L5).
- **`portal_auditor`:** vê as sessões de todos (`pg_read_all_stats`), o vínculo papel → empresa e as políticas. Não lê nem grava as tabelas de negócio (U1 a U5).

O auditor não é "mínimo" no sentido estrito. `pg_read_all_stats` mostra o texto das consultas de todos enquanto rodam, o que pode incluir dados como CNPJ. É o preço de poder auditar as sessões.

## Conexão: TLS, `pg_hba.conf` e SCRAM (slide 21)

Esta parte está **documentada, não testada**. O laboratório não abre conexão com TLS nem faz login com senha: todos os testes entram pelo socket local do container.

Como o servidor de teste está configurado (itens D10 a D12 do `evidencias/diagnostico_depois.out`):

- **TLS:** `ssl = off`. O container de teste não cifra as conexões.
- **`pg_hba.conf`:** socket local e `127.0.0.1` usam `trust`, sem senha. É por essa rota que os testes trocam de login, e só é aceitável em teste. Qualquer outro endereço exige `scram-sha-256`. As regras são `host`, não `hostssl`, então não obrigam TLS.
- **Senhas:** `password_encryption = scram-sha-256`. Os logins do laboratório não têm senha; o único com senha é o `postgres`, guardada como SCRAM-SHA-256.

O que o kit da Infra faz, pela leitura dos arquivos:

- No RDS, `rds.force_ssl = 1` obriga TLS, e os scripts usam `PGSSLMODE=require`. `require` cifra a conexão, mas não confere o certificado. Para conferir a identidade do servidor seria preciso `verify-full` com o certificado da AWS.
- No ambiente local do kit, o `pg_hba.conf` usa `trust` no socket e `scram-sha-256` na rede.

Para provar uma conexão, o slide avisa que `SHOW ssl` só mostra a configuração. A prova é consultar `pg_stat_ssl` de dentro da própria conexão.

## Evidências: logs e `pg_stat_activity` (slide 22)

**Log do servidor** (`evidencias/log_servidor.txt`). Cada linha traz hora, processo, usuário, banco e aplicação.

- Toda conexão e desconexão, com o usuário, o método de autenticação e a linha do `pg_hba.conf`.
- Todo comando que altera dados ou estrutura (INSERT, UPDATE, DELETE, DDL).
- Todo erro, junto com o comando que falhou. Os 19 erros dos dois arquivos de teste aparecem no log com o usuário que os causou: 8 de `comprador_b`, 4 de `leitor_lab`, 3 de `auditor_lab`, 3 de `servico_pool` e 1 de `servico_sem_politica`.

**`pg_stat_activity`** (`evidencias/sessoes_ativas.out`).

- Com uma sessão do `comprador_a` aberta, o auditor vê o usuário, a aplicação, o estado e o texto da consulta (E1).
- O `comprador_b`, no mesmo instante, vê que a sessão existe, com usuário e aplicação, mas a consulta aparece como `<insufficient privilege>` (E2).
- Depois que a sessão fecha, ela some da consulta do auditor (E3). `pg_stat_activity` mostra o presente; o histórico fica no log.

**Sem trigger e sem pgAudit.** O slide cita trigger para histórico de alterações de negócio. O DR-BD-002 proíbe trigger no `public` (linha 11), e o `05_testes_aceitacao.sql` (linha 278) reprova qualquer trigger nessas tabelas. O pgAudit não foi usado nem testado.

## SQL injection (slide 23)

A barreira contra SQL injection fica na aplicação: toda entrada do usuário vai como parâmetro (`WHERE id = $1`), nunca concatenada no texto do SQL.

O que este laboratório faz no banco reduz o estrago de uma falha, mas não a substitui:

- **Privilégio mínimo:** um login de comprador só alcança `demanda`. Uma injeção nele não lê `empresa` nem `pedido`.
- **RLS:** mesmo em `demanda`, a injeção só alcança as linhas da própria empresa.
- **GRANT amplo anula as duas proteções.** Com o GRANT atual do kit, uma injeção em qualquer serviço lê e altera as 13 tabelas, inclusive o hash de senha das empresas (G1 e G2).
- **No desenho com pool, a injeção é mais grave.** Quem injeta SQL na conexão do pool pode executar `SET ROLE` e assumir outra empresa. Por isso o nome do papel no `SET LOCAL ROLE` nunca pode vir de texto livre: tem de sair de uma lista fechada ou passar por `format('%I', ...)`.

## Resultado dos testes

Rodado em PostgreSQL 17.6, com logins sem superuser e sem BYPASSRLS. Saídas completas em `evidencias/`. O resumo dos 47 critérios está em `evidencias/aceitacao_resumo.txt`.

**Dois compradores** (`teste_dois_compradores.out`)

| Teste | Resultado |
|---|---|
| A e B rodam o mesmo SELECT (A2, B2) | Cada um vê 1 linha, a da própria empresa |
| B insere demanda em nome de A (B3) | Erro: `new row violates row-level security policy` |
| B passa a própria demanda para A (B4) | Erro: `new row violates row-level security policy` |
| B altera a demanda de A (B5) | `UPDATE 0` |
| B apaga a demanda de A (B6) | `DELETE 0` |
| B roda `SET row_security = off` e consulta (B7) | Erro: `query would be affected by row-level security policy` |
| B tenta desligar a RLS da tabela (B8) | Erro: `must be owner of table demanda` |
| B lê a tabela de vínculo (B9) | Erro: `permission denied for table papel_empresa` |
| B lê `public.pedido` (B10) | Erro: `permission denied for table pedido` |
| B cria tabela no `public` (B11) | Erro: `permission denied for schema public` |
| B define `app.empresa_id` com a empresa de A (B12) | Não muda nada: continua vendo só a própria linha |
| B roda `SET ROLE comprador_a` (B13) | Erro: `permission denied to set role` |
| B insere e altera demanda da própria empresa (B14) | Funciona |
| A confere a própria demanda no fim (A3) | Intacta, quantidade 5 |
| `servico_sem_politica` (tem GRANT, mas nenhuma política) consulta (S1) | 0 linhas |
| `servico_sem_politica` insere demanda (S2) | Erro: `new row violates row-level security policy` |

**GRANT amplo, view, leitor, auditor e pool** (`teste_papeis_view_pool.out`)

| Teste | Resultado |
|---|---|
| `svc_logistica` lê `senha_hash` de todas as empresas (G1) | 4 linhas |
| `svc_logistica` altera pedidos (G2) | `UPDATE 1`, desfeito |
| `svc_demanda` consulta `demanda` com a RLS ligada (G3) | 0 linhas |
| A e B consultam a view `security_invoker` (V1, V2) | Cada um vê 1 linha, a própria |
| B consulta view tradicional de dono superusuário (V3) | Vê as 2 demandas |
| B consulta view tradicional de dono comum sem política (V4) | 0 linhas |
| Leitor lê o catálogo de produtos (L1) | Funciona |
| Leitor tenta ler empresa e demanda, gravar e usar a view (L2 a L5) | 4 erros de permissão |
| Auditor lê o vínculo e as políticas (U1, U2) | Funciona |
| Auditor tenta ler demanda e empresa e alterar o vínculo (U3 a U5) | 3 erros de permissão |
| Pool sem contexto (K1, K3) | Erro: `permission denied for table demanda` |
| Pool como A e depois como B, na mesma conexão (K2, K4) | Cada requisição vê só a própria linha |
| Pool como B altera e insere para A (K4) | `UPDATE 0` e erro de RLS |
| `SET ROLE` de sessão sem `RESET` (K5) | A requisição seguinte ainda vê a demanda de A |

## Limitações

- **Os 47 critérios não provam a RLS.** O `05_testes_aceitacao.sql` roda como superusuário, que ignora a RLS. Ele prova que a estrutura do `public` e a ausência de trigger continuam iguais. A prova do isolamento são os testes A, B, S, V e K.
- **Com a RLS ligada, os serviços perdem o acesso a `demanda`.** Quem tem GRANT mas não tem política vê 0 linhas (G3 e S1). Isso é o comportamento esperado da RLS, não um ajuste concluído: antes de aplicar no RDS, os serviços que usam `demanda` precisam de política ou do desenho do pool.
- **Nem toda tentativa indevida gera erro.** Inserir ou mover uma linha para outra empresa gera erro e fica no log como erro. Alterar ou apagar a linha de outra empresa afeta 0 linhas: o comando aparece no log, mas nada marca que foi uma tentativa barrada.
- **Leituras não são registradas.** `log_statement = 'mod'` não grava SELECT. Para auditar leitura, o slide 22 cita o pgAudit, que não foi testado.
- **Só `demanda` tem RLS**, como no exemplo da aula. As outras 12 tabelas ficam protegidas apenas por GRANT.
- **Superusuário ignora a RLS**, mesmo com `FORCE`. No teste, o dono das tabelas, da função e da view é o superusuário `postgres`. O ideal é um dono sem login e sem superuser; o comportamento com esse dono não foi testado.
- **O vínculo não tem FK.** O banco não impede um `empresa_id` inexistente em `seguranca.papel_empresa`, e o login fica sem ver nenhuma linha. Um papel apagado e recriado com o mesmo nome herda o vínculo antigo.
- **A view e as políticas dependem das colunas de `demanda`.** O item C11 do catálogo lista o que depende da tabela. Pela documentação do PostgreSQL, mudar o tipo de uma coluna usada por view ou política é recusado enquanto elas existirem; isso não faz parte dos testes. Como o `public` não muda, só pesa se o DR-BD-002 for revisto.
- **Quem pode assumir um papel alcança a empresa dele.** O isolamento depende de ninguém receber o papel de outro comprador. O item C8 do catálogo lista quem pode assumir cada papel.

## Para levar ao RDS

Isso não foi feito e depende de decisão do grupo e da Infraestrutura.

- **Diagnóstico:** pedir à Infra que rode o `07_diagnostico.sql` no RDS. Ele só lê o catálogo. Os itens D11 e D12 pedem superusuário e podem falhar no RDS; os outros continuam valendo.
- **GRANT amplo:** restringir cada `svc_*` às tabelas do próprio domínio exige mudar o `01_roles_e_permissoes.sql` do kit, que é da Infra e é reaplicado a cada migração.
- **Logs:** os parâmetros do `02_logs.sql` ficam no parameter group do RDS, que é da Infra. O mesmo vale para o pgAudit.
- **RLS, papéis e view:** `01_rls_demanda.sql` e `08_papeis_e_view.sql` são os candidatos. Antes, é preciso decidir quais serviços acessam `demanda` e como (política própria ou pool), e testar com o administrador do RDS, que não é superusuário de verdade. Nada disso foi testado lá.
- **Só teste:** os arquivos `03`, `04`, `06`, `09` e `10`, os logins `comprador_a`, `comprador_b`, `servico_sem_politica`, `servico_pool`, `leitor_lab` e `auditor_lab`, e a compradora B fictícia não vão para o RDS.

## Executor completo do BDSD (`06_executar_testes.py`)

O `06` exige os binários do PostgreSQL 17.6 exato. Ele cria um cluster próprio e aplica só os arquivos `00` a `05` da raiz; não aplica nada deste laboratório. No container de teste, roda assim:

```bash
docker exec -u root bdsd-pg176 apk add --no-cache python3
```

```bash
docker exec -u postgres bdsd-pg176 python3 /bdsd/06_executar_testes.py --bin-dir /usr/local/bin --work-dir /tmp/teste_b2b_01
```

Em 03/12/2026, com os mesmos arquivos da raiz desta branch, o resultado foi 49 de 50 critérios, com o CA-050 não atendido, e código de saída 0. É o resultado esperado do pacote. A saída dessa execução não foi guardada nesta pasta; as evidências do pacote ficam em `evidencias/` na raiz do repositório.

## Desfazer no servidor de teste

O container `bdsd-pg176` é só do laboratório. Para voltar a configuração dele ao padrão:

```sql
ALTER SYSTEM RESET log_connections;
ALTER SYSTEM RESET log_disconnections;
ALTER SYSTEM RESET log_line_prefix;
SELECT pg_reload_conf();
DROP DATABASE lab_seguranca;
```

As roles do laboratório são removidas pelo próprio `executar_lab.sh` no início de cada execução.
