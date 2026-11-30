# Relatório de QA: Compra e Demanda

**Disciplina:** Sistemas Distribuídos. **Professor:** André Luiz Barreto Esperidião.
**Equipe avaliadora:** Grupo de Testes (QA), dupla 02: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno.
**Equipe avaliada:** grupo de Compra e Demanda (contato: Lucca Stuart).
**Objeto:** `LuccaStuart/portal-b2b-compra-demanda`, `demanda-service`. Duas rodadas em 30 de novembro de 2026: commit `d0b96c6` (primeira) e commit `48a4e63` (reteste, depois de o grupo publicar a API de demandas).

## Parecer

**Aprovação parcial.** Entre as duas rodadas o grupo implementou a API REST de demandas (`POST`, `GET` lista, `GET {id}` e `DELETE`, com JWT, paginação e erros no formato RFC 7807), acrescentou os exemplos de contrato que faltavam e ampliou a suíte de 23 para 167 testes, todos aprovados. O que impede a aprovação plena é o que ainda não é de sistema distribuído: as demandas ficam na memória de cada processo (sem Postgres nem outbox), o token aceito é HS256 com segredo compartilhado e não o RS256 do Identity, e o `/health/ready` não reflete dependência nenhuma. Também não há especificação para medir conformidade.

## Resumo

Não calculei percentual de conformidade, porque o repositório não traz especificação: a pasta `docs/especificacoes/` continua vazia. Sem ela não existem critérios de aceitação para contar. A dupla acrescentou 14 testes independentes: 10 passaram e 4 falharam, e cada falha está explicada abaixo.

## O que foi executado

- Suíte do repositório (`services/demanda-service/tests`): 23 testes na primeira rodada e 167 no reteste, todos aprovados, em Python 3.12.
- Validação dos contratos de evento contra o schema que o Mercado usa para consumir `demanda_criada`, `demanda_cancelada` e `demanda_recorrente_gerada`.
- Testes independentes da API nova: criar e consultar com token, 401 sem token, isolamento entre empresas, recusa de quantidade com três casas e de UF inválida.
- Dois testes de sistema distribuído: o estado entre duas réplicas e a aceitação de um token no formato do Identity.
- Leitura de `main.py`, `api.py`, `auth.py`, `armazenamento.py`, `requirements.txt` e do rascunho de DDL (`migracoes/001_rascunho.sql`).

## O que está bom

- A API cumpre o contrato descrito no README: o comprador vem sempre do token, `quantidade` aceita até duas casas, a UF é validada contra as 27 siglas e o `X-Correlation-Id` e as métricas (`/metrics`) estão presentes.
- Uma empresa não enxerga a demanda de outra (resposta 403 ou 404) e a chamada sem token devolve 401.
- Os três eventos têm schema e exemplo, e o `demanda_criada` é aceito nos dois sentidos pelo schema do Mercado.
- A lógica de produto excluído e de demanda recorrente tem teste, e o README descreve com honestidade o que ainda é planejado.

## Pontos encontrados

| ID | Prioridade | Ponto | Evidência | Sugestão |
|---|---|---|---|---|
| CD-01 | Média | As demandas ficam em memória: sem Postgres, sem outbox e sem publicação no Kafka. Com duas réplicas atrás do gateway, cada uma tem o seu estado, então uma demanda criada numa réplica responde 404 na outra, e tudo se perde ao reiniciar | `demanda/main.py` (`ArmazenamentoMemoria`, comentário "PROVISÓRIO ... issue #10"); teste `test_duas_replicas_enxergam_a_mesma_demanda`: a segunda réplica respondeu 404 | Concluir a persistência em Postgres e a outbox (issue #10 do próprio grupo) antes de subir as duas réplicas |
| CD-02 | Média | O token aceito é HS256 com segredo compartilhado (`JWT_SECRET_KEY`) e as claims `empresa_id` e `perfil`. O Identity do portal emite RS256 com JWKS e as claims `tenant_id`, `active_scope` e `view_mode`, como os outros serviços validam | `demanda/auth.py`; teste `test_aceita_token_rs256_do_identity`: token no formato do Identity respondeu 401. O próprio grupo tem a issue #12 ("Validação de JWT RS256 via JWKS") aberta | Validar RS256 por JWKS e ler `tenant_id` e `active_scope` quando o Identity estiver integrado |
| CD-03 | Média | `/health/ready` responde sempre `UP`, mesmo sem banco ou broker | `demanda/main.py`, função `ready`; nenhum código devolve 503 (só aparece em comentário) | Devolver 503 quando Postgres ou Kafka estiverem fora, como fazem Negociação e Pedidos |
| CD-04 | Baixa | O `requirements.txt` ganhou `PyJWT` e `prometheus-client`, mas continua sem `pytest`, `httpx` e `jsonschema`, que a suíte exige | `requirements.txt`; teste `test_requirements_cobre_os_testes` | Criar um `requirements-test.txt` com versões fixas |
| CD-05 | Média | Sem especificação, não há como medir conformidade | `docs/especificacoes/` vazia | Preencher a ESP no modelo ERS-LLM do grupo de testes |

Resolvidos entre as duas rodadas: a API de demandas (antes só um `GET` provisório) e os exemplos de `demanda_cancelada` e `demanda_recorrente_gerada`.

Pontos de atenção que dependem do banco, ainda sem prova: o rascunho de DDL usa `VARCHAR(64)` para ids e `NUMERIC(12,2)` para quantidade e preço, diferente do DR-BD-002 (`UUID` e `INT`/`DECIMAL(18,4)`). Se for adotado como DDL oficial, vale registrar as diferenças e os motivos, como o serviço de Negociação fez.

## Limites desta rodada

- A dupla não executou o serviço com Postgres e Redpanda, porque o repositório ainda não liga o serviço a nenhum dos dois e não traz um Compose de demonstração; a integração foi conferida por contrato (schemas) e pelo comportamento da API em memória.
- O comportamento entre réplicas foi demonstrado com duas instâncias da aplicação no mesmo processo de teste, não com o gateway do kit.
- Os testes independentes ficam em `test_compra_demanda.py`, nesta pasta.
- Não há percentual de conformidade nem teste de hipótese para este serviço: sem especificação, não existem critérios de aceitação a contar, e a amostra seria de uma geração só.

## Melhorias propostas ao processo e ao artefato

1. **Especificação antes do código.** O serviço foi gerado e já tem 167 testes, mas `docs/especificacoes/` continua vazia. No processo ERS-LLM a especificação aprovada (gate G1) é pré-requisito da geração; sem ela o QA não consegue medir o que o professor pede, a conformidade entre documento e software.
2. **Requisitos não funcionais no modelo.** Persistência, comportamento com duas réplicas, formato do token e prontidão real são requisitos de sistema distribuído que o modelo deve forçar a declarar. Os pontos CD-01, CD-02 e CD-03 apareceram justamente porque nada os exigia.
3. **Dependências de teste declaradas.** Incluir no modelo a exigência de um arquivo de dependências de teste versionado, para que a suíte rode em ambiente limpo (CD-04).
