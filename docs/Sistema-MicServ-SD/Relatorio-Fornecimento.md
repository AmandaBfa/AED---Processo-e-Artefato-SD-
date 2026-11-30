# Relatório Técnico de QA — Fornecimento e Produtos (`fornecimentos-servicos` e `produtos-servicos`)

* **Sistema:** Portal B2B Distribuído
* **Serviços avaliados:** `fornecimentos-service` e `produtos-service` (`Sistema-MicServ-SD`)


* **Ambiente de execução:** Linux, Python `3.12.3`, `pytest-8.3.4`, `anyio-4.16.0`


**Disciplina:** Sistemas Distribuídos · **Grupo:** Testes / QA Equipe de QA **Responsável:** Gabriel Jonas Lucio e Kayky Momoli


---

## Resumo

Aprovação integral de todos os testes unitários, de chaves/JWKS e de critérios de aceitação executados sem banco de dados nos dois serviços (**163 aprovados, 0 falhas e 18 ignorados** no total). Os **18 testes ignorados** (`SKIPPED`) correspondem exclusivamente aos testes de integração com PostgreSQL (`tests/test_postgres.py`), pois `PG_ADMIN_DSN` não foi configurado na execução.

---

## O que foi executado

* **`fornecimentos-service` (`resultados_fornecimento.log` — `14.74s`, `116` itens coletados):**
* `tests/test_chaves_jwks.py`: 4 testes aprovados (`test_chave_conhecida_e_cache`, `test_kid_desconhecido_nao_busca_o_jwks_a_cada_requisicao`, `test_chave_nova_da_autenticacao_e_encontrada`, `test_jwks_fora_do_ar_lanca_excecao`).


* `tests/test_conformidade.py`: 97 testes aprovados (`test_CA01` a `test_CA63`, incluindo parametrizações de `test_CA03` [18 casos], `test_CA24` [9 casos] e `test_CA56` [10 casos]).


* `tests/test_postgres.py`: 15 testes ignorados (`SKIPPED` por ausência de `PG_ADMIN_DSN`).


* **Resultado consolidado:** `101 passed, 15 skipped`.




* **`produtos-service` (`resultados_produtos.log` — `17.70s`, `65` itens coletados):**
* `tests/test_chaves_jwks.py`: 4 testes aprovados (mesma suíte de cache, rotação de chave, `kid` desconhecido e JWKS fora do ar).


* `tests/test_conformidade.py`: 58 testes aprovados (`test_CA01` a `test_CA41`, incluindo parametrizações de `test_CA04` [14 casos] e `test_CA32` [5 casos]).


* `tests/test_postgres.py`: 3 testes ignorados (`SKIPPED` por ausência de `PG_ADMIN_DSN`: `test_fluxo_completo_com_o_servico`, `test_outbox_publica_produto_cadastrado`, `test_alteracao_exclusao_e_movimentacao`).


* **Resultado consolidado:** `62 passed, 3 skipped`.





---

## O que está bom

* Zero falhas nos critérios de aceitação testados em `test_conformidade.py` (`CA01`–`CA63` em fornecimentos e `CA01`–`CA41` em produtos).


* Cobertura de cenários variados de entrada/mensagens via testes parametrizados em ambos os serviços.


* Comportamento de validação e cache de chaves JWKS testado tanto para cenários normais quanto para indisponibilidade do JWKS.


* Estrutura de testes de persistência e padrão *outbox* já prevista em `tests/test_postgres.py` para ambos os microsserviços.



---

## Pontos encontrados / Pendências

| ID | Serviço | Prioridade | Ponto | Evidência | Sugestão |
| --- | --- | --- | --- | --- | --- |
| FP-01 | `fornecimentos-service` e `produtos-service` | Média | Testes de integração com PostgreSQL (`test_postgres.py`) não foram executados, ficando em `SKIPPED` | `resultados_fornecimento.log` (15 `SKIPPED`) e `resultados_produtos.log` (3 `SKIPPED`) por falta de `PG_ADMIN_DSN`

 | Rodar `pytest` com `PG_ADMIN_DSN` e `KIT_INIT_SQL` apontando para o PostgreSQL 16 e `database/01-init.sql` para validar transações, concorrência e *outbox*