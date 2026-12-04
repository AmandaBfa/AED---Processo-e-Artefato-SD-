-- ==============================================================================
-- BDSD - Laboratório de segurança (Aula 09, slide 22)
-- 02_logs.sql: logs do servidor para rastrear conexões, erros e alterações
--
-- Sem trigger: o DR-BD-002 proíbe trigger no public (linha 11) e o
-- 05_testes_aceitacao.sql reprova qualquer trigger nessas tabelas (linha 278).
--
-- Onde roda: servidor de teste, como superusuário. No RDS, os mesmos
-- parâmetros ficam no parameter group, que é da Infraestrutura.
-- Uso: psql -v banco=<nome do banco de teste> -f 02_logs.sql
-- ==============================================================================

-- Quem conectou e quando saiu.
ALTER SYSTEM SET log_connections = 'on';
ALTER SYSTEM SET log_disconnections = 'on';

-- Cada linha do log mostra hora, processo, usuário, banco e aplicação.
ALTER SYSTEM SET log_line_prefix = '%m [%p] user=%u db=%d app=%a ';

-- Neste banco: registrar todo comando que altera dados ou estrutura
-- (INSERT, UPDATE, DELETE, DDL). Erros já vêm com o comando que falhou.
ALTER DATABASE :"banco" SET log_statement = 'mod';
ALTER DATABASE :"banco" SET log_min_error_statement = 'error';

SELECT pg_reload_conf();
