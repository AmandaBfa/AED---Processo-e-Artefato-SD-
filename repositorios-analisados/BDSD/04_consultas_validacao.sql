SET TIME ZONE 'UTC';

-- Q-001
SELECT e.id AS empresa_id, e.razao_social, p.nome AS perfil
FROM public.empresa e
JOIN public.empresa_perfil ep ON ep.empresa_id=e.id
JOIN public.perfil p ON p.id=ep.perfil_id
WHERE ep.ativo=TRUE
ORDER BY e.razao_social, p.nome;

-- Q-002
SELECT pe.id AS pedido_id, c.razao_social AS comprador,
       f.razao_social AS fornecedor, pr.nome AS produto,
       pe.quantidade, pe.valor_unitario, pe.valor_total
FROM public.pedido pe
JOIN public.empresa c ON c.id=pe.comprador_id
JOIN public.empresa f ON f.id=pe.fornecedor_id
JOIN public.produto pr ON pr.id=pe.produto_id
ORDER BY pe.id;

-- Q-003
SELECT s.id AS solicitacao_id, c.id AS cotacao_id,
       e.razao_social AS transportadora, c.valor_frete, c.prazo_entrega_dias
FROM public.solicitacao_frete s
JOIN public.cotacao_frete c ON c.solicitacao_frete_id=s.id
JOIN public.transportadora t ON t.id=c.transportadora_id
JOIN public.empresa e ON e.id=t.empresa_id
ORDER BY s.id, c.valor_frete, c.id;

-- Q-004: catálogo. Os 37 índices incluem 13 PKs, 5 UNIQUEs e 19 de apoio.
SELECT table_schema, table_name FROM information_schema.tables
WHERE table_schema='public' AND table_type='BASE TABLE' ORDER BY table_name;
SELECT c.relname AS tabela, a.attnum AS posicao, a.attname AS coluna,
       format_type(a.atttypid,a.atttypmod) AS tipo,
       NOT a.attnotnull AS permite_null, pg_get_expr(d.adbin,d.adrelid) AS padrao
FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace
JOIN pg_attribute a ON a.attrelid=c.oid AND a.attnum>0 AND NOT a.attisdropped
LEFT JOIN pg_attrdef d ON d.adrelid=c.oid AND d.adnum=a.attnum
WHERE n.nspname='public' AND c.relkind='r' ORDER BY c.relname,a.attnum;
SELECT c.relname AS tabela, k.conname AS restricao, k.contype AS tipo,
       pg_get_constraintdef(k.oid,TRUE) AS definicao,
       k.condeferrable AS diferivel, k.condeferred AS inicialmente_diferida
FROM pg_constraint k JOIN pg_class c ON c.oid=k.conrelid
JOIN pg_namespace n ON n.oid=c.relnamespace
WHERE n.nspname='public' AND k.contype IN ('p','u','f','c') ORDER BY c.relname,k.contype,k.conname;
SELECT tablename, indexname, indexdef FROM pg_indexes
WHERE schemaname='public' ORDER BY tablename,indexname;
SELECT 'tabelas' AS objeto, count(*) AS quantidade FROM information_schema.tables
WHERE table_schema='public' AND table_type='BASE TABLE'
UNION ALL SELECT 'colunas',count(*) FROM information_schema.columns WHERE table_schema='public'
UNION ALL SELECT 'PK',count(*) FROM pg_constraint WHERE connamespace='public'::regnamespace AND contype='p'
UNION ALL SELECT 'UNIQUE',count(*) FROM pg_constraint WHERE connamespace='public'::regnamespace AND contype='u'
UNION ALL SELECT 'FK',count(*) FROM pg_constraint WHERE connamespace='public'::regnamespace AND contype='f'
UNION ALL SELECT 'CHECK',count(*) FROM pg_constraint WHERE connamespace='public'::regnamespace AND contype='c'
UNION ALL SELECT 'indices_totais',count(*) FROM pg_indexes WHERE schemaname='public';
