-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slides 7, 16, 19 e 24)
-- 09_teste_papeis_view_pool.sql: GRANT amplo, view, leitor, auditor e pool
--
-- Rodar SEM ON_ERROR_STOP: vários comandos aqui devem falhar, e a falha é a prova.
-- Cada bloco diz o resultado esperado. Onde está "observado", o teste registra
-- o comportamento em vez de prever.
-- ==============================================================================
\set ON_ERROR_STOP off
\pset pager off

\echo
\echo '===== GRANT AMPLO DO KIT DA INFRA: login svc_logistica ====='
\connect - svc_logistica
\echo '[G1] O servico de logistica le o hash de senha de todas as empresas (esperado: 4 linhas)'
SELECT razao_social, left(senha_hash, 12) AS inicio_do_hash FROM public.empresa ORDER BY razao_social;
\echo '[G2] O servico de logistica altera pedidos, que nao sao do seu dominio (esperado: UPDATE 1; desfeito)'
BEGIN;
UPDATE public.pedido SET valor_total = 0;
ROLLBACK;
\echo
\echo '===== EFEITO DA RLS NOS SERVICOS: login svc_demanda ====='
\connect - svc_demanda
\echo '[G3] O servico de demanda tem GRANT, mas nenhuma politica (esperado: 0 linhas)'
SELECT count(*) AS linhas_visiveis FROM public.demanda;

\echo
\echo '===== VIEW COM security_invoker (slide 19) ====='
\connect - comprador_a
\echo '[V1] comprador_a consulta a view (esperado: 1 linha, quantidade 5)'
SELECT id, quantidade_desejada FROM seguranca.minhas_demandas ORDER BY id;
\connect - comprador_b
\echo '[V2] comprador_b consulta a MESMA view (esperado: 1 linha, quantidade 7)'
SELECT id, quantidade_desejada FROM seguranca.minhas_demandas ORDER BY id;

\echo
\echo '----- Contraste: a mesma consulta em views SEM security_invoker (criadas e apagadas aqui) -----'
\connect - postgres
CREATE VIEW seguranca.contraste_dono_superusuario AS
    SELECT id, comprador_id, quantidade_desejada FROM public.demanda;
CREATE VIEW seguranca.contraste_dono_comum AS
    SELECT id, comprador_id, quantidade_desejada FROM public.demanda;
ALTER VIEW seguranca.contraste_dono_comum OWNER TO servico_sem_politica;
GRANT SELECT ON seguranca.contraste_dono_superusuario, seguranca.contraste_dono_comum TO portal_comprador;
\connect - comprador_b
\echo '[V3] View tradicional cujo dono e superusuario (esperado: VAZAMENTO, B ve as 2 demandas)'
SELECT id, comprador_id, quantidade_desejada FROM seguranca.contraste_dono_superusuario ORDER BY id;
\echo '[V4] View tradicional cujo dono e um login comum sem politica (observado)'
SELECT id, comprador_id, quantidade_desejada FROM seguranca.contraste_dono_comum ORDER BY id;
\connect - postgres
DROP VIEW seguranca.contraste_dono_superusuario, seguranca.contraste_dono_comum;

\echo
\echo '===== LEITOR (slide 7): login leitor_lab ====='
\connect - leitor_lab
\echo '[L1] Ler o catalogo de produtos (esperado: 1 linha)'
SELECT nome FROM public.produto ORDER BY nome;
\echo '[L2] Ler empresa (esperado: ERRO de permissao)'
SELECT razao_social FROM public.empresa;
\echo '[L3] Ler demanda (esperado: ERRO de permissao)'
SELECT count(*) FROM public.demanda;
\echo '[L4] Gravar no catalogo (esperado: ERRO de permissao)'
INSERT INTO public.categoria_produto (nome) VALUES ('Indevida');
\echo '[L5] Usar a view dos compradores (esperado: ERRO de permissao)'
SELECT count(*) FROM seguranca.minhas_demandas;

\echo
\echo '===== AUDITOR (slides 7 e 22): login auditor_lab ====='
\connect - auditor_lab
\echo '[U1] Ler o vinculo papel -> empresa (esperado: 2 linhas)'
SELECT papel, empresa_id FROM seguranca.papel_empresa ORDER BY papel;
\echo '[U2] Ler as politicas de RLS pelo catalogo (esperado: 4 linhas)'
SELECT policyname, cmd FROM pg_policies WHERE schemaname = 'public' AND tablename = 'demanda' ORDER BY policyname;
\echo '[U3] Ler demanda (esperado: ERRO de permissao: o auditor ve evidencias, nao dados de negocio)'
SELECT count(*) FROM public.demanda;
\echo '[U4] Ler empresa (esperado: ERRO de permissao)'
SELECT count(*) FROM public.empresa;
\echo '[U5] Alterar o vinculo (esperado: ERRO de permissao)'
UPDATE seguranca.papel_empresa SET empresa_id = '10000000-0000-4000-8000-000000000001' WHERE papel = 'comprador_b';

\echo
\echo '===== POOL DE CONEXOES (slide 16): login servico_pool, UMA conexao, varias requisicoes ====='
\connect - servico_pool
\echo '[K1] Sem contexto, o login do pool nao acessa demanda (esperado: ERRO de permissao)'
SELECT count(*) FROM public.demanda;

\echo '[K2] Requisicao da empresa A: contexto so dentro da transacao (esperado: 1 linha, da empresa ...0001)'
BEGIN;
SET LOCAL ROLE comprador_a;
SET LOCAL application_name = 'pool:comprador_a';
SELECT session_user, current_user, seguranca.empresa_do_papel(current_user) AS empresa;
SELECT id, comprador_id FROM public.demanda ORDER BY id;
COMMIT;

\echo '[K3] Depois do COMMIT o contexto acabou (esperado: current_user = servico_pool e ERRO de permissao)'
SELECT current_user;
SELECT count(*) FROM public.demanda;

\echo '[K4] Requisicao da empresa B na MESMA conexao, com tentativas indevidas'
\echo '     (esperado: 1 linha da ...00b0; UPDATE 0 na demanda de A; ERRO de row-level security no INSERT para A)'
BEGIN;
SET LOCAL ROLE comprador_b;
SET LOCAL application_name = 'pool:comprador_b';
SELECT id, comprador_id FROM public.demanda ORDER BY id;
UPDATE public.demanda SET quantidade_desejada = 999 WHERE id = '70000000-0000-4000-8000-000000000001';
INSERT INTO public.demanda (comprador_id, produto_id, quantidade_desejada)
VALUES ('10000000-0000-4000-8000-000000000001', '40000000-0000-4000-8000-000000000001', 1);
ROLLBACK;

\echo '[K5] O JEITO ERRADO: SET ROLE de sessao, sem RESET, vaza para a requisicao seguinte'
\echo '     (esperado: a segunda consulta, que nao definiu contexto, ainda ve a demanda de A)'
SET ROLE comprador_a;
SELECT id, comprador_id FROM public.demanda ORDER BY id;
\echo '     ... a conexao volta ao pool e atende outra requisicao, que esqueceu o contexto:'
SELECT current_user, count(*) AS demandas_de_a_visiveis FROM public.demanda GROUP BY 1;
RESET ROLE;
