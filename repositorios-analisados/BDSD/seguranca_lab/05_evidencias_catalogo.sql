-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 6, 9, 16 e 25)
-- 05_evidencias_catalogo.sql: "verificando permissões sem adivinhar"
-- Só leitura do catálogo. Rodar como administrador do banco de teste.
-- ==============================================================================
\pset pager off

\echo '[C1] Roles do laboratorio: nenhuma e superuser nem tem BYPASSRLS'
SELECT rolname, rolcanlogin, rolsuper, rolbypassrls, rolcreatedb, rolcreaterole
  FROM pg_roles
 WHERE rolname IN ('portal_comprador', 'portal_leitor', 'portal_auditor', 'comprador_a', 'comprador_b',
                   'servico_sem_politica', 'servico_pool', 'leitor_lab', 'auditor_lab')
 ORDER BY rolname;

\echo '[C2] RLS ligada e forcada em public.demanda'
SELECT c.relname, c.relrowsecurity AS rls_ligada, c.relforcerowsecurity AS rls_forcada
  FROM pg_class AS c
 WHERE c.oid = 'public.demanda'::regclass;

\echo '[C3] Politicas de public.demanda'
SELECT policyname, cmd, roles, qual AS using_expr, with_check
  FROM pg_policies
 WHERE schemaname = 'public' AND tablename = 'demanda'
 ORDER BY policyname;

\echo '[C4] Privilegios efetivos do comprador_b em cada tabela do public'
SELECT t.tablename,
       has_table_privilege('comprador_b', format('public.%I', t.tablename), 'SELECT') AS le,
       has_table_privilege('comprador_b', format('public.%I', t.tablename), 'INSERT') AS insere,
       has_table_privilege('comprador_b', format('public.%I', t.tablename), 'UPDATE') AS altera,
       has_table_privilege('comprador_b', format('public.%I', t.tablename), 'DELETE') AS apaga
  FROM pg_tables AS t
 WHERE t.schemaname = 'public'
 ORDER BY t.tablename;

\echo '[C5] Privilegios do comprador_b nos schemas e na tabela de vinculo'
SELECT has_schema_privilege('comprador_b', 'public', 'USAGE')      AS public_usage,
       has_schema_privilege('comprador_b', 'public', 'CREATE')     AS public_create,
       has_schema_privilege('comprador_b', 'seguranca', 'USAGE')   AS seguranca_usage,
       has_schema_privilege('comprador_b', 'seguranca', 'CREATE')  AS seguranca_create,
       has_table_privilege('comprador_b', 'seguranca.papel_empresa', 'SELECT') AS le_vinculo,
       has_function_privilege('comprador_b', 'seguranca.empresa_do_papel(name)', 'EXECUTE') AS executa_funcao;

\echo '[C6] Funcao SECURITY DEFINER com search_path fixo'
SELECT p.proname, p.prosecdef AS security_definer, p.proconfig
  FROM pg_proc AS p
 WHERE p.oid = 'seguranca.empresa_do_papel(name)'::regprocedure;

\echo '[C7] O public continua com 13 tabelas, sem trigger de usuario e sem FK vinda de outro schema'
SELECT (SELECT count(*) FROM pg_tables WHERE schemaname = 'public') AS tabelas_public,
       (SELECT count(*) FROM pg_trigger AS g JOIN pg_class AS c ON c.oid = g.tgrelid
          JOIN pg_namespace AS n ON n.oid = c.relnamespace
         WHERE n.nspname = 'public' AND NOT g.tgisinternal) AS triggers_de_usuario,
       (SELECT count(*) FROM pg_trigger AS g JOIN pg_class AS c ON c.oid = g.tgrelid
          JOIN pg_namespace AS n ON n.oid = c.relnamespace
         WHERE n.nspname = 'public') AS triggers_no_total,
       (SELECT count(*) FROM pg_constraint AS k
          JOIN pg_class AS o ON o.oid = k.conrelid JOIN pg_namespace AS n1 ON n1.oid = o.relnamespace
          JOIN pg_class AS d ON d.oid = k.confrelid JOIN pg_namespace AS n2 ON n2.oid = d.relnamespace
         WHERE k.contype = 'f' AND n2.nspname = 'public' AND n1.nspname <> 'public') AS fks_de_fora_para_o_public;

\echo '[C8] Quem pode assumir o papel de cada comprador (esperado: cada comprador so o proprio; servico_pool os dois)'
SELECT l.rolname AS login, pe.papel AS papel_de_comprador, pe.empresa_id
  FROM pg_roles AS l
 CROSS JOIN seguranca.papel_empresa AS pe
  JOIN pg_roles AS r ON r.rolname = pe.papel
 WHERE l.rolcanlogin AND NOT l.rolsuper
   AND pg_has_role(l.oid, r.oid, 'SET')
 ORDER BY 1, 2;

\echo '[C9] O login do pool assume, mas nao herda (esperado: herda = f, assume = t nas 2 linhas)'
SELECT m.roleid::regrole AS papel, m.member::regrole AS membro,
       m.inherit_option AS herda, m.set_option AS assume
  FROM pg_auth_members AS m
 WHERE m.member = 'servico_pool'::regrole
 ORDER BY 1;

\echo '[C10] View dos compradores com security_invoker (esperado: security_invoker=true)'
SELECT c.relname AS view, c.relowner::regrole AS dono, c.reloptions AS opcoes
  FROM pg_class AS c
 WHERE c.oid = 'seguranca.minhas_demandas'::regclass;

\echo '[C11] O que depende de public.demanda fora do public (views e politicas que travariam uma mudanca de coluna)'
SELECT 'view' AS tipo, n.nspname || '.' || v.relname AS objeto
  FROM pg_depend AS d
  JOIN pg_rewrite AS w ON w.oid = d.objid AND d.classid = 'pg_rewrite'::regclass
  JOIN pg_class AS v ON v.oid = w.ev_class
  JOIN pg_namespace AS n ON n.oid = v.relnamespace
 WHERE d.refobjid = 'public.demanda'::regclass AND v.oid <> 'public.demanda'::regclass
 GROUP BY 1, 2
UNION ALL
SELECT 'politica', p.polname::text
  FROM pg_policy AS p
 WHERE p.polrelid = 'public.demanda'::regclass
 ORDER BY 1, 2;
