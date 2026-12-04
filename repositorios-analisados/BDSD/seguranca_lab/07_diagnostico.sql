-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 24 e 25)
-- 07_diagnostico.sql: inventário de roles e privilégios ("1. Diagnosticar")
--
-- SOMENTE LEITURA do catálogo: não cria, não altera e não apaga nada.
-- Responde às perguntas do checklist do slide 24:
--   Identidades (D1, D2, D12), Privilégios (D3 a D6), Isolamento (D7 a D9),
--   Evidências e conexão (D10, D11).
-- D12 lê pg_authid e D11 lê pg_hba_file_rules: só o superusuário consegue.
-- Onde não houver superusuário (RDS), essas duas consultas falham e as outras
-- continuam valendo.
-- Rodar como administrador do banco. No laboratório roda duas vezes: antes da
-- RLS (estado que o kit da Infra deixa) e no fim.
-- ==============================================================================
\pset pager off

\echo '[D1] IDENTIDADES: quem tem LOGIN, SUPERUSER, BYPASSRLS, CREATEROLE, CREATEDB, REPLICATION'
SELECT r.rolname,
       r.rolcanlogin    AS login,
       r.rolsuper       AS superuser,
       r.rolbypassrls   AS bypassrls,
       r.rolcreaterole  AS createrole,
       r.rolcreatedb    AS createdb,
       r.rolreplication AS replication,
       r.rolinherit     AS herda,
       r.rolconnlimit   AS limite_conexoes,
       r.rolvaliduntil  AS senha_vale_ate
  FROM pg_roles AS r
 WHERE r.rolname !~ '^pg_'
 ORDER BY r.rolsuper DESC, r.rolcanlogin DESC, r.rolname;

\echo '[D2] IDENTIDADES: quem e membro de quem (herda = usa os privilegios sem SET ROLE; assume = pode dar SET ROLE)'
SELECT m.roleid::regrole  AS papel,
       m.member::regrole  AS membro,
       m.inherit_option   AS herda,
       m.set_option       AS assume,
       m.admin_option     AS administra
  FROM pg_auth_members AS m
 WHERE m.roleid::regrole::text !~ '^pg_' OR m.member::regrole::text !~ '^pg_'
 ORDER BY 1, 2;

\echo '[D3] PRIVILEGIOS: o que PUBLIC (qualquer role) pode fazer no banco e no schema public'
SELECT has_database_privilege('public', current_database(), 'CONNECT')   AS public_conecta,
       has_database_privilege('public', current_database(), 'TEMPORARY') AS public_cria_temp,
       has_schema_privilege('public', 'public', 'USAGE')                 AS public_usa_schema_public,
       has_schema_privilege('public', 'public', 'CREATE')                AS public_cria_no_schema_public;

\echo '[D4] PRIVILEGIOS: GRANTs diretos por role nas tabelas do public (amplo = DML completo em todas as tabelas)'
WITH tabelas AS (
    SELECT c.oid, c.relname, c.relacl
      FROM pg_class AS c
      JOIN pg_namespace AS n ON n.oid = c.relnamespace
     WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
), concessoes AS (
    SELECT t.relname, a.grantee, a.privilege_type
      FROM tabelas AS t
     CROSS JOIN LATERAL aclexplode(t.relacl) AS a
)
SELECT CASE WHEN c.grantee = 0 THEN 'PUBLIC' ELSE c.grantee::regrole::text END AS role,
       count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'SELECT') AS tabelas_select,
       count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'INSERT') AS tabelas_insert,
       count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'UPDATE') AS tabelas_update,
       count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'DELETE') AS tabelas_delete,
       (SELECT count(*) FROM tabelas) AS total_tabelas,
       (count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'SELECT') = (SELECT count(*) FROM tabelas)
        AND count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'INSERT') = (SELECT count(*) FROM tabelas)
        AND count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'UPDATE') = (SELECT count(*) FROM tabelas)
        AND count(DISTINCT c.relname) FILTER (WHERE c.privilege_type = 'DELETE') = (SELECT count(*) FROM tabelas)) AS amplo
  FROM concessoes AS c
  JOIN pg_roles AS r ON r.oid = c.grantee
 WHERE NOT r.rolsuper
 GROUP BY c.grantee
 ORDER BY amplo DESC, role;

\echo '[D5] PRIVILEGIOS: GRANTs por coluna nas tabelas do public'
SELECT c.relname AS tabela, a.attname AS coluna,
       x.grantee::regrole AS role, x.privilege_type AS privilegio
  FROM pg_attribute AS a
  JOIN pg_class AS c ON c.oid = a.attrelid
  JOIN pg_namespace AS n ON n.oid = c.relnamespace
 CROSS JOIN LATERAL aclexplode(a.attacl) AS x
 WHERE n.nspname = 'public' AND a.attnum > 0 AND NOT a.attisdropped
 ORDER BY 1, a.attnum, 3;

\echo '[D6] PRIVILEGIOS: privilegios padrao para objetos futuros (ALTER DEFAULT PRIVILEGES)'
SELECT d.defaclrole::regrole AS criador,
       COALESCE(n.nspname, '(todos os schemas)') AS schema,
       CASE d.defaclobjtype WHEN 'r' THEN 'tabelas' WHEN 'S' THEN 'sequences'
                            WHEN 'f' THEN 'funcoes' ELSE d.defaclobjtype::text END AS objeto,
       x.grantee::regrole AS role,
       string_agg(x.privilege_type, ', ' ORDER BY x.privilege_type) AS privilegios
  FROM pg_default_acl AS d
  LEFT JOIN pg_namespace AS n ON n.oid = d.defaclnamespace
 CROSS JOIN LATERAL aclexplode(d.defaclacl) AS x
 GROUP BY 1, 2, 3, 4
 ORDER BY 1, 2, 3, 4;

\echo '[D7] ISOLAMENTO: dono, RLS e politicas de cada tabela do public'
SELECT c.relname AS tabela,
       c.relowner::regrole AS dono,
       (SELECT o.rolsuper OR o.rolbypassrls FROM pg_roles AS o WHERE o.oid = c.relowner) AS dono_ignora_rls,
       c.relrowsecurity AS rls_ligada,
       c.relforcerowsecurity AS rls_forcada,
       (SELECT count(*) FROM pg_policy AS p WHERE p.polrelid = c.oid) AS politicas
  FROM pg_class AS c
  JOIN pg_namespace AS n ON n.oid = c.relnamespace
 WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p')
 ORDER BY c.relname;

\echo '[D8] ISOLAMENTO: funcoes SECURITY DEFINER fora dos schemas do sistema'
SELECT n.nspname AS schema, p.proname AS funcao,
       p.proowner::regrole AS dono,
       p.proconfig AS configuracao,
       EXISTS (SELECT 1 FROM unnest(p.proconfig) AS c WHERE c LIKE 'search_path=%') AS search_path_fixo,
       has_function_privilege('public', p.oid, 'EXECUTE') AS public_executa
  FROM pg_proc AS p
  JOIN pg_namespace AS n ON n.oid = p.pronamespace
 WHERE p.prosecdef AND n.nspname NOT IN ('pg_catalog', 'information_schema')
 ORDER BY 1, 2;

\echo '[D9] ISOLAMENTO: views fora dos schemas do sistema e a opcao security_invoker'
SELECT n.nspname AS schema, c.relname AS view,
       c.relowner::regrole AS dono,
       COALESCE((SELECT o.option_value::boolean
                   FROM pg_options_to_table(c.reloptions) AS o
                  WHERE o.option_name = 'security_invoker'), false) AS security_invoker
  FROM pg_class AS c
  JOIN pg_namespace AS n ON n.oid = c.relnamespace
 WHERE c.relkind = 'v' AND n.nspname NOT IN ('pg_catalog', 'information_schema')
 ORDER BY 1, 2;

\echo '[D10] EVIDENCIAS E CONEXAO: parametros que decidem o que fica registrado e como se conecta'
SELECT name AS parametro, current_setting(name) AS valor
  FROM pg_settings
 WHERE name IN ('log_connections', 'log_disconnections', 'log_statement',
                'log_min_error_statement', 'log_min_duration_statement',
                'log_line_prefix', 'ssl', 'ssl_min_protocol_version',
                'password_encryption', 'row_security', 'shared_preload_libraries')
 ORDER BY name;

\echo '[D11] CONEXAO: regras do pg_hba.conf em vigor (lidas de cima para baixo; vale a primeira que casa)'
SELECT rule_number AS regra, type AS tipo, database AS banco, user_name AS usuario,
       COALESCE(address, '(socket local)') AS origem, auth_method AS metodo
  FROM pg_hba_file_rules
 WHERE error IS NULL
 ORDER BY rule_number;

\echo '[D12] IDENTIDADES: como a senha de cada login esta guardada (so o formato, nunca o valor)'
SELECT a.rolname,
       CASE WHEN a.rolpassword IS NULL THEN 'sem senha'
            WHEN a.rolpassword LIKE 'SCRAM-SHA-256$%' THEN 'SCRAM-SHA-256'
            WHEN a.rolpassword LIKE 'md5%' THEN 'md5 (fraco)'
            ELSE 'outro formato' END AS formato_da_senha
  FROM pg_authid AS a
 WHERE a.rolcanlogin AND a.rolname !~ '^pg_'
 ORDER BY a.rolname;
