-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slide 22)
-- 10_sessoes_ativas.sql: pg_stat_activity mostra as sessões ATUAIS, não o histórico
--
-- SOMENTE LEITURA. O executar_lab.sh roda este arquivo três vezes:
--   1. como auditor, com uma sessão do comprador_a aberta;
--   2. como comprador_b, no mesmo instante;
--   3. como auditor, depois que a sessão do comprador_a fechou.
-- Quem não é dono da sessão nem tem pg_read_all_stats vê que a sessão existe
-- (usuário, banco e aplicação), mas não vê o estado nem o texto da consulta.
-- ==============================================================================
\pset pager off

SELECT current_user AS quem_consulta,
       a.usename AS usuario_da_sessao,
       a.application_name AS aplicacao,
       a.state AS estado,
       left(a.query, 60) AS consulta
  FROM pg_stat_activity AS a
 WHERE a.datname = current_database()
   AND a.usename IS NOT NULL
   AND a.pid <> pg_backend_pid()
 ORDER BY a.usename, a.pid;
