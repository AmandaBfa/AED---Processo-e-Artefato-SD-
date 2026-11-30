# Resposta ao Caio (Negociação e Leilão): rascunho para revisão

Nada foi enviado. Anexo analisado: `negociacao-schema-banco-de-dados.md`. As migrações foram executadas em PostgreSQL 16.2 descartável (não 17.6).

## Pergunta 1: manter as migrações 0001 e 0002 como DDL oficial do schema `negociacao`?

**Recomendação: sim, com três condições.**

Evidência a favor: `alembic upgrade head` chega à revisão 0002, o ciclo `downgrade base` e `upgrade head` funciona, o dinheiro está em `NUMERIC(18,4)` como o anexo afirma (`test_dinheiro_numeric_18_4_como_afirmado`), a role `svc_negociacao` faz DML mas não cria nem apaga tabela, e ler outro schema dá erro 42501 sem nenhuma FK para fora do schema (`test_isolamento_entre_schemas_como_no_ca_60`). O DR-BD-002 descreve o modelo único em `public` e, no §13, diz que a divisão por domínio exige revisão; então não há DDL oficial concorrente.

Condições:

1. Completar a tabela do anexo. Cinco diferenças em `processo_negociacao` não aparecem nele: `modo` e `status` são `text` (DR: `VARCHAR(20)`), `modo` é `NOT NULL` (DR: aceita NULL), `status` não tem `DEFAULT 'ABERTO'` e `data_inicio` não tem `DEFAULT NOW()` (`0001_negociacao.py:20-25`).
2. Tratar o `DROP TABLE IF EXISTS` do início da 0001. O DR-BD-002 §3 proíbe DROP nos arquivos de instalação, e o teste `test_migracao_0001_nao_apaga_linhas_existentes` mostra que linhas de `negociacao.negociacao` e `idempotency_keys` somem com código de saída 0. Sugestão: abortar se as tabelas homônimas tiverem linhas.
3. Trocar "atende ao CA-050" por "atende ao isolamento por schema e role". O CA-050 pede nove bancos com credenciais próprias, e o serviço usa o banco `portal_b2b` com um schema por serviço.

## Pergunta 2: incluir `idx_negociacao_produto` ou outro ajuste?

**Recomendação: não incluir `idx_negociacao_produto`.**

Evidência: nenhuma consulta do adaptador filtra `processo_negociacao` por `produto_id` (`postgres.py` linhas 62 a 157: filtros por `id`, `modo`, `status`, `comprador_id`, `fornecedor_id`, `data_fim`, `expira_em` e `negociacao_id`). O `produto_id` aqui é `varchar(64)` sem FK, então a justificativa do DR-BD-002 §8 (apoiar a FK) também não vale. Com 50 mil linhas, `EXPLAIN` mostra varredura sequencial em `listar_vencidas` e em `listar_negociacoes`, e nenhum dos dois usaria um índice em `produto_id`.

Outro ajuste: só se o volume crescer. O agendador chama `listar_vencidas` uma vez por segundo em cada réplica. Um índice parcial sobre `coalesce(data_fim, expira_em)` limitado aos status abertos resolveria, mas não medi tempo de resposta, e o cenário do CA-58 tem só 1.100 negociações. Sugiro decidir depois de rodar o k6 do CA-58. Também falta um expurgo de `idempotency_keys` e `processed_events`, que hoje só crescem.

## Rascunho curto da resposta

Oi, Caio. Aqui é do grupo de testes. A decisão final sobre o DDL oficial é do grupo de banco de dados, mas deixamos a nossa recomendação. Analisamos as migrações 0001 e 0002 contra o DR-BD-002 em um PostgreSQL descartável, e elas sobem, voltam e sobem de novo sem erro. Podem manter as duas como DDL oficial do schema `negociacao`, com três ajustes no anexo e na 0001.

Primeiro, o anexo deixa de citar cinco diferenças em `processo_negociacao`: `modo` e `status` como `text`, `modo` obrigatório, e a falta dos padrões `'ABERTO'` e `NOW()` em `status` e `data_inicio`. Basta incluí-las na tabela com o motivo. Segundo, o `DROP TABLE IF EXISTS` da 0001 apaga linhas existentes sem avisar, e o DR-BD-002 proíbe DROP na instalação; vale abortar quando as tabelas tiverem dados. Terceiro, o isolamento por schema e role funciona, mas o CA-050 fala em nove bancos, então a frase "atende ao CA-050" deve virar "atende ao isolamento por schema".

Sobre o `idx_negociacao_produto`, não recomendamos: nenhuma consulta do serviço filtra por `produto_id`. Se o k6 do CA-58 mostrar lentidão, o candidato é um índice parcial para a consulta de prazos vencidos, que roda a cada segundo. Valeu pelo material.
