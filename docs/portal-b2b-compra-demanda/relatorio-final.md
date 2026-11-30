# Relatório de QA: Compra e Demanda

**Disciplina:** Sistemas Distribuídos. **Professor:** André Luiz Barreto Esperidião.
**Equipe avaliadora:** Grupo de Testes (QA), dupla 02: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno.
**Equipe avaliada:** grupo de Compra e Demanda (contato: Lucca Stuart).
**Objeto:** `LuccaStuart/portal-b2b-compra-demanda`, commit `d0b96c6` (`demanda-service`).
**Data da avaliação:** 30 de novembro de 2026.

## Parecer

**Aprovação parcial do esqueleto.** O que existe funciona e está bem coberto por teste, mas o serviço ainda não oferece a API de demandas, que é a responsabilidade principal descrita no README. Os 23 testes do próprio repositório passam. A dupla acrescentou 9 testes independentes: 4 passaram e 5 falharam, e cada falha está explicada abaixo.

## Resumo

Não calculei percentual de conformidade, porque o repositório não traz especificação: a pasta `docs/especificacoes/` está vazia. Sem ela não existem critérios de aceitação para contar.

## O que foi executado

- Suíte do repositório (`services/demanda-service/tests`): 23 testes aprovados, em Python 3.12 com as dependências instaladas por mim.
- Validação dos contratos de evento contra o schema que o Mercado usa para consumir `demanda_criada`, `demanda_cancelada` e `demanda_recorrente_gerada`.
- Leitura de `main.py`, do `requirements.txt` e do rascunho de DDL (`migracoes/001_rascunho.sql`).

## O que está bom

- O exemplo de `demanda_criada` é aceito pelo schema do Mercado, e o exemplo do Mercado é aceito pelo schema de vocês.
- A lógica de produto excluído e de demanda recorrente já tem teste em memória (UUID por ocorrência, parada no cancelamento).
- O README descreve com honestidade o que está pronto e o que ainda é planejado.

## Pontos encontrados

| ID | Prioridade | Ponto | Evidência | Sugestão |
|---|---|---|---|---|
| CD-01 | Alta | A API de demandas não existe. O README descreve criar, consultar, listar e cancelar, mas `main.py` só tem um `GET /api/v1/demandas` provisório que devolve lista vazia | `demanda/main.py`, linhas 29 a 39: sem `POST`, sem `GET /{id}` e sem `DELETE` | Implementar a API com o comprador vindo do token JWT, como descrito nos comentários do próprio arquivo |
| CD-02 | Média | `/health/ready` responde sempre `UP`, mesmo sem banco ou broker | `demanda/main.py`, função `ready`; nenhum código devolve 503 (só aparece em comentário) | Devolver 503 quando Postgres ou Kafka estiverem fora, como fazem os serviços de Negociação e Pedidos |
| CD-03 | Média | O `requirements.txt` não lista `pytest`, `httpx` nem `jsonschema`, e a suíte nem coleta sem eles | `requirements.txt` tem só `fastapi`, `uvicorn` e `pydantic`; erro `ModuleNotFoundError: jsonschema` | Criar um `requirements-test.txt` e fixar as versões |
| CD-04 | Baixa | Faltam exemplos de `demanda_cancelada` e `demanda_recorrente_gerada` | `comum/contratos` só tem `demanda_criada.exemplo.json`; o README promete schema e exemplo | Acrescentar os dois exemplos |
| CD-05 | Média | Sem especificação, não há como medir conformidade | `docs/especificacoes/` vazia | Preencher a ESP no modelo ERS-LLM do grupo de testes |

Pontos de atenção que dependem do banco, ainda sem prova: o rascunho de DDL usa `VARCHAR(64)` para ids e `NUMERIC(12,2)` para quantidade e preço, diferente do DR-BD-002 (`UUID` e `INT`/`DECIMAL(18,4)`). Se for adotado como DDL oficial, vale registrar as diferenças e os motivos, como o serviço de Negociação fez.

## Parecer

O esqueleto está saudável (`/health` e `/saude` respondem) e o desenho dos eventos é compatível com o Mercado. Para passar de aprovação parcial para aprovada faltam a API de demandas, o `/health/ready` real, a integração com Postgres e Kafka e a especificação. Repetimos os testes quando essas partes subirem.

## Limites desta rodada

Não executei o serviço com Postgres e Redpanda, porque o repositório ainda não liga o serviço a nenhum dos dois e não traz um Compose de demonstração. Os testes ficam em `relatorio-testes/tests-qa/test_compra_demanda.py`.
