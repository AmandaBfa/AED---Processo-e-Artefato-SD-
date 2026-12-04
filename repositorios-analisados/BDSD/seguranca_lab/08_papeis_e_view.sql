-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 7 e 19)
-- 08_papeis_e_view.sql: papéis de leitor e de auditor, e view security_invoker
--
-- Depende do 01_rls_demanda.sql (schema seguranca e role portal_comprador).
-- Não cria nem altera tabela, coluna, índice, constraint ou trigger do public:
-- só concede privilégios e cria uma view FORA do public.
-- Pode ser executado mais de uma vez.
-- ==============================================================================

BEGIN;

-- 1. Roles de grupo, sem login (slides 6 e 7).
DO $$
DECLARE
    r text;
BEGIN
    FOREACH r IN ARRAY ARRAY['portal_leitor', 'portal_auditor'] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
            EXECUTE format('CREATE ROLE %I NOLOGIN', r);
        END IF;
    END LOOP;
END
$$;

-- 2. Leitor: "SELECT restrito" (slide 7). Lê só o catálogo de produtos.
--    Não lê empresa nem demanda e não grava nada.
GRANT USAGE ON SCHEMA public TO portal_leitor;
GRANT SELECT ON public.categoria_produto, public.produto TO portal_leitor;

-- 3. Auditor: "acesso a evidências" (slides 7 e 22). Vê as sessões de todos
--    (pg_read_all_stats) e o vínculo papel -> empresa.
--    Não lê nem grava as tabelas de negócio.
GRANT pg_read_all_stats TO portal_auditor;
GRANT USAGE ON SCHEMA seguranca TO portal_auditor;
GRANT SELECT ON seguranca.papel_empresa TO portal_auditor;

-- 4. View com security_invoker (slide 19): a consulta roda com os privilégios
--    e as políticas de QUEM CONSULTA, não de quem criou a view. Sem essa opção,
--    uma view criada por superusuário devolveria as demandas de todos.
CREATE OR REPLACE VIEW seguranca.minhas_demandas
WITH (security_invoker = true) AS
SELECT d.id, d.produto_id, d.quantidade_desejada, d.status, d.data_criacao
  FROM public.demanda AS d;
REVOKE ALL ON seguranca.minhas_demandas FROM PUBLIC;
GRANT SELECT ON seguranca.minhas_demandas TO portal_comprador;

COMMIT;
