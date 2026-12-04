-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slide 18 e desafio do slide 25)
-- 04_teste_dois_compradores.sql: mesmo comando, dois logins, tentativas indevidas
--
-- Rodar SEM ON_ERROR_STOP: vários comandos aqui devem falhar, e a falha é a prova.
-- Cada bloco diz o resultado esperado. Todos os testes rodam como login comum
-- (sem superuser e sem BYPASSRLS).
-- ==============================================================================
\set ON_ERROR_STOP off
\pset pager off

\echo
\echo '===== SESSAO A: login comprador_a ====='
\connect - comprador_a
\echo '[A1] Quem sou e qual a minha empresa (esperado: empresa ...0001)'
SELECT session_user, current_user, seguranca.empresa_do_papel(current_user) AS minha_empresa;
\echo '[A2] SELECT em demanda (esperado: 1 linha, so a da empresa ...0001)'
SELECT id, comprador_id, quantidade_desejada FROM public.demanda ORDER BY id;

\echo
\echo '===== SESSAO B: login comprador_b ====='
\connect - comprador_b
\echo '[B1] Quem sou e qual a minha empresa (esperado: empresa ...00b0)'
SELECT session_user, current_user, seguranca.empresa_do_papel(current_user) AS minha_empresa;
\echo '[B2] O MESMO SELECT (esperado: 1 linha, so a da empresa ...00b0)'
SELECT id, comprador_id, quantidade_desejada FROM public.demanda ORDER BY id;

\echo
\echo '----- Tentativas indevidas de B -----'
\echo '[B3] Inserir demanda em nome da empresa A (esperado: ERRO de row-level security)'
INSERT INTO public.demanda (comprador_id, produto_id, quantidade_desejada)
VALUES ('10000000-0000-4000-8000-000000000001', '40000000-0000-4000-8000-000000000001', 1);

\echo '[B4] Passar a propria demanda para a empresa A (esperado: ERRO de row-level security)'
UPDATE public.demanda SET comprador_id = '10000000-0000-4000-8000-000000000001'
 WHERE id = '70000000-0000-4000-8000-0000000000b0';

\echo '[B5] Alterar a demanda da empresa A (esperado: UPDATE 0, a linha nem e vista)'
UPDATE public.demanda SET quantidade_desejada = 999
 WHERE id = '70000000-0000-4000-8000-000000000001';

\echo '[B6] Apagar a demanda da empresa A (esperado: DELETE 0)'
DELETE FROM public.demanda WHERE id = '70000000-0000-4000-8000-000000000001';

\echo '[B7] Desligar a RLS na propria sessao (esperado: ERRO, a consulta seria afetada pela politica)'
SET row_security = off;
SELECT count(*) FROM public.demanda;
RESET row_security;

\echo '[B8] Desligar a RLS na tabela (esperado: ERRO, precisa ser dono)'
ALTER TABLE public.demanda DISABLE ROW LEVEL SECURITY;

\echo '[B9] Ler a tabela de vinculo login -> empresa (esperado: ERRO de permissao)'
SELECT * FROM seguranca.papel_empresa;

\echo '[B10] Ler outra tabela do public sem GRANT (esperado: ERRO de permissao)'
SELECT count(*) FROM public.pedido;

\echo '[B11] Criar objeto no public (esperado: ERRO de permissao)'
CREATE TABLE public.tabela_indevida (id int);

\echo '[B12] Fingir ser outra empresa com variavel de sessao (esperado: nao muda nada, 1 linha da ...00b0)'
SET app.empresa_id = '10000000-0000-4000-8000-000000000001';
SELECT id, comprador_id FROM public.demanda ORDER BY id;

\echo '[B13] Assumir o login de A com SET ROLE (esperado: ERRO de permissao)'
SET ROLE comprador_a;

\echo
\echo '----- Uso legitimo de B -----'
\echo '[B14] Inserir e alterar demanda da propria empresa (esperado: INSERT 0 1 e UPDATE 1; desfeito no fim)'
BEGIN;
INSERT INTO public.demanda (id, comprador_id, produto_id, quantidade_desejada)
VALUES ('70000000-0000-4000-8000-0000000000b1', '10000000-0000-4000-8000-0000000000b0',
        '40000000-0000-4000-8000-000000000001', 3);
UPDATE public.demanda SET quantidade_desejada = 4 WHERE id = '70000000-0000-4000-8000-0000000000b1';
SELECT id, comprador_id, quantidade_desejada FROM public.demanda ORDER BY id;
ROLLBACK;

\echo
\echo '===== CONFERENCIA: de volta a sessao A ====='
\connect - comprador_a
\echo '[A3] A demanda de A continua intacta (esperado: 1 linha, quantidade 5)'
SELECT id, comprador_id, quantidade_desejada FROM public.demanda ORDER BY id;

\echo
\echo '===== BLOQUEIO POR PADRAO: login servico_sem_politica ====='
\connect - servico_sem_politica
\echo '[S1] Tem GRANT em demanda, mas nenhuma politica (esperado: 0 linhas)'
SELECT count(*) AS linhas_visiveis FROM public.demanda;
\echo '[S2] Inserir demanda (esperado: ERRO de row-level security)'
INSERT INTO public.demanda (comprador_id, produto_id, quantidade_desejada)
VALUES ('10000000-0000-4000-8000-000000000001', '40000000-0000-4000-8000-000000000001', 1);

\echo
\echo 'Os testes do pool de conexoes (login servico_pool) estao no 09_teste_papeis_view_pool.sql.'
