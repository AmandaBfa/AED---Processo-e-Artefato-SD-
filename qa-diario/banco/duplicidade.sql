-- Duplicidade de estrutura: cópias provisórias ainda existentes e índices equivalentes na mesma tabela.
\pset format unaligned
\pset fieldsep ';'
\pset footer off
WITH copias(copia, origem) AS (VALUES
  ('mercado.produto', 'public.produto'), ('mercado.oferta', 'public.fornecimento'), ('mercado.demanda', 'public.demanda'),
  ('negociacao.negociacao', 'demanda, oferta e pedido'), ('negociacao.oferta_leilao', 'oferta, pedido e lote'))
SELECT 'copia' AS tipo, copia AS item, origem AS repete FROM copias WHERE to_regclass(copia) IS NOT NULL
UNION ALL
SELECT 'indice', indrelid::regclass::text, string_agg(indexrelid::regclass::text, ' = ' ORDER BY indexrelid::regclass::text)
FROM pg_index i JOIN pg_class c ON c.oid = i.indexrelid JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname NOT IN ('pg_catalog', 'information_schema', 'pg_toast')
GROUP BY indrelid, c.relam, indkey::text, indclass::text, indcollation::text, indoption::text, indisunique,
         coalesce(pg_get_expr(indpred, indrelid), ''), coalesce(pg_get_expr(indexprs, indrelid), '')
HAVING count(*) > 1;
