-- Matriz efetiva: role x tabela x privilégio (somente tabelas de aplicação)
\pset format unaligned
\pset fieldsep ','
\pset footer off
WITH roles AS (SELECT unnest(ARRAY['svc_usuarios','svc_produtos','svc_fornecimentos','svc_demanda','svc_mercado','svc_negociacao','svc_pedidos','svc_logistica','svc_transportadoras']) AS r),
t AS (SELECT n.nspname s, c.relname t, c.oid FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
      WHERE c.relkind IN ('r','p') AND n.nspname NOT IN ('pg_catalog','information_schema','pg_toast'))
SELECT r AS papel, s AS schema, t AS tabela,
  has_schema_privilege(r, s, 'USAGE') AS usage_schema,
  has_table_privilege(r, oid, 'SELECT') AS sel, has_table_privilege(r, oid, 'INSERT') AS ins,
  has_table_privilege(r, oid, 'UPDATE') AS upd, has_table_privilege(r, oid, 'DELETE') AS del
FROM roles, t ORDER BY 1,2,3;
