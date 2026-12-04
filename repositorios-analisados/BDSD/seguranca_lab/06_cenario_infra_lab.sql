-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 24 e 25)
-- 06_cenario_infra_lab.sql: recria, no banco de TESTE, as roles e os GRANTs que
-- o kit da Infraestrutura aplica no RDS, para o diagnóstico ter o que medir.
--
-- Fonte: github.com/Printf-PedroCardoso/portal-b2b-kit-infra, commit cab3ad1,
--   database/permissions/00_criar_roles.sql e 01_roles_e_permissoes.sql.
-- Os GRANTs abaixo repetem os do kit. As diferenças são só de ambiente:
--   - as roles não recebem senha (no kit, a senha vem de variável de ambiente);
--   - portal_admin é NOLOGIN aqui (no RDS é o usuário administrador);
--   - a role replicator do kit não é criada (não há réplica no teste).
--
-- SOMENTE em banco de teste. Não é migration e não vai para o RDS.
-- Uso: psql -v banco=<nome do banco de teste> -f 06_cenario_infra_lab.sql
-- ==============================================================================

BEGIN;

DO $$
DECLARE
    r text;
BEGIN
    FOREACH r IN ARRAY ARRAY['svc_usuarios', 'svc_produtos', 'svc_fornecimentos',
                             'svc_demanda', 'svc_mercado', 'svc_negociacao',
                             'svc_pedidos', 'svc_logistica', 'svc_transportadoras'] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
            EXECUTE format('CREATE ROLE %I LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION', r);
        END IF;
    END LOOP;
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'portal_admin') THEN
        CREATE ROLE portal_admin NOLOGIN;
    END IF;
END
$$;

GRANT CONNECT ON DATABASE :"banco" TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

GRANT USAGE ON SCHEMA public TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

-- Tabelas futuras criadas por portal_admin já nascem com o mesmo GRANT (slide 10).
ALTER DEFAULT PRIVILEGES FOR ROLE portal_admin IN SCHEMA public
    GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

ALTER DEFAULT PRIVILEGES FOR ROLE portal_admin IN SCHEMA public
    GRANT USAGE, SELECT ON SEQUENCES TO
    svc_usuarios, svc_produtos, svc_fornecimentos, svc_demanda, svc_mercado,
    svc_negociacao, svc_pedidos, svc_logistica, svc_transportadoras;

COMMIT;
