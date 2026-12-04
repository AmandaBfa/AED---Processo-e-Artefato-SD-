-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 7, 14, 16 e 18)
-- 03_identidades_e_dados_lab.sql: logins de teste e dados fictícios
--
-- SOMENTE em banco de teste. Não é migration e não vai para o RDS.
-- Os logins não têm senha: no container de teste o acesso local é "trust".
-- Rodar depois do 01_rls_demanda.sql e do 08_papeis_e_view.sql.
-- ==============================================================================

BEGIN;

-- Logins de teste: sem superuser e sem BYPASSRLS (slide 14).
DO $$
DECLARE
    r text;
BEGIN
    FOREACH r IN ARRAY ARRAY['comprador_a', 'comprador_b'] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) THEN
            EXECUTE format('CREATE ROLE %I LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE', r);
        END IF;
        EXECUTE format('GRANT portal_comprador TO %I', r);
    END LOOP;
END
$$;

-- Login de serviço sem política, para provar o bloqueio por padrão (slide 12):
-- tem GRANT em demanda, mas nenhuma política o cobre.
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'servico_sem_politica') THEN
        CREATE ROLE servico_sem_politica LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE;
    END IF;
END
$$;
GRANT USAGE ON SCHEMA public TO servico_sem_politica;
GRANT SELECT, INSERT, UPDATE, DELETE ON public.demanda TO servico_sem_politica;

-- Login do pool de conexões (slide 16). Não tem privilégio próprio e NÃO herda
-- os dos compradores: só pode ASSUMIR o papel de cada um (SET ROLE).
-- Toda membership antiga do login é revogada antes do GRANT, para as opções
-- valerem mesmo se a role já existia com herança.
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'servico_pool') THEN
        CREATE ROLE servico_pool LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE NOINHERIT;
    END IF;
END
$$;
ALTER ROLE servico_pool NOINHERIT;
DO $$
DECLARE
    papel regrole;
BEGIN
    FOR papel IN SELECT m.roleid::regrole FROM pg_auth_members AS m
                  WHERE m.member = 'servico_pool'::regrole LOOP
        EXECUTE format('REVOKE %s FROM servico_pool', papel);
    END LOOP;
END
$$;
GRANT comprador_a, comprador_b TO servico_pool WITH INHERIT FALSE, SET TRUE;

-- Logins de teste do leitor e do auditor (slide 7). As roles de grupo vêm do
-- 08_papeis_e_view.sql.
DO $$
DECLARE
    par text[];
BEGIN
    FOREACH par SLICE 1 IN ARRAY ARRAY[['leitor_lab', 'portal_leitor'], ['auditor_lab', 'portal_auditor']] LOOP
        IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = par[1]) THEN
            EXECUTE format('CREATE ROLE %I LOGIN NOSUPERUSER NOBYPASSRLS NOCREATEDB NOCREATEROLE', par[1]);
        END IF;
        EXECUTE format('GRANT %I TO %I', par[2], par[1]);
    END LOOP;
END
$$;

-- Empresa compradora B, fictícia (a carga de demonstração só tem a compradora A).
INSERT INTO public.empresa (id, razao_social, cnpj, email, senha_hash)
VALUES ('10000000-0000-4000-8000-0000000000b0', 'Compradora B Laboratorio',
        '00000000000291', 'compradora.b@lab.invalid', 'HASH-FICTICIO-NAO-UTILIZAVEL')
ON CONFLICT (id) DO NOTHING;

INSERT INTO public.empresa_perfil (empresa_id, perfil_id)
SELECT '10000000-0000-4000-8000-0000000000b0', p.id
  FROM public.perfil AS p
 WHERE p.nome = 'COMPRADOR'
ON CONFLICT (empresa_id, perfil_id) DO NOTHING;

INSERT INTO public.demanda (id, comprador_id, produto_id, quantidade_desejada)
VALUES ('70000000-0000-4000-8000-0000000000b0', '10000000-0000-4000-8000-0000000000b0',
        '40000000-0000-4000-8000-000000000001', 7)
ON CONFLICT (id) DO NOTHING;

-- Vínculo login -> empresa.
INSERT INTO seguranca.papel_empresa (papel, empresa_id) VALUES
    ('comprador_a', '10000000-0000-4000-8000-000000000001'),
    ('comprador_b', '10000000-0000-4000-8000-0000000000b0')
ON CONFLICT (papel) DO UPDATE SET empresa_id = EXCLUDED.empresa_id;

COMMIT;
