# Relatório de QA: Compra e Demanda

## 1. Identificação
- Microsserviço: Compra e Demanda (`demanda-service`, porta 8104)
- Grupo avaliado: Lucca Stuart, Gabriel Martins, Matheus Caetano, Daniel Junior Teixeira e Gabriel Whinter
- Repositório: https://github.com/LuccaStuart/portal-b2b-compra-demanda
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação de referência: ESP-01 (`docs/especificacoes/ESP-01-demanda-service.md`), publicada pelo grupo depois da primeira rodada
- Ambiente de teste: Python 3.12 em notebook com PostgreSQL 17.6 nativo; sem Redpanda nem gateway do kit

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `d0b96c6` | Suíte do repositório (23 testes), contratos de evento contra o schema do Mercado | 23 aprovados; faltavam a API de demandas e dois exemplos de evento |
| 30/11/2026 | `48a4e63` | Reteste: suíte do repositório (167 testes) e 14 testes independentes da dupla (API, isolamento entre empresas, validação, duas réplicas, token RS256) | 167 aprovados no repositório; nos 14 da dupla, 10 aprovados e 4 falhas (CD-01 a CD-04) |

| 07/12/2026 | `f1586a2` | Suíte do repositório com Postgres (285 aprovados, nenhum pulado; sem Postgres eram 274 aprovados e 11 pulados), 17 testes independentes da dupla e matriz da ESP-01 | 14 dos 17 independentes aprovados; as 3 falhas são os exemplos de evento sem UUID (CD-06). Os CD-01 a CD-05 foram corrigidos |

## 3. Parecer atual
Aprovado com ressalvas. No commit `f1586a2` o serviço guarda demandas e eventos no Postgres (duas réplicas enxergam a mesma demanda), valida o token RS256 do Identity pelo JWKS, devolve 503 na prontidão quando falta dependência e tem especificação própria. Dos 67 critérios da ESP-01, 66 têm teste aprovado. A ressalva é o CD-06: os exemplos de evento de `comum/contratos` usam identificadores que não são UUID e o schema do Mercado os rejeita.

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior unilateral (95%) | Meta |
|---|---|---|---|---|
| 67 | 66 | 98,5% | 93,1% | 85% |

Critérios não atendidos: RNF-15 (imagem multiestágio, usuário não-root e Trivy sem CRITICAL), que depende do job `imagem` do workflow do grupo e que a dupla não executou.
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. Um critério conta como atendido quando todos os testes que a ESP-01 cita para ele existem e passaram no commit `f1586a2`; os RNF-01 e RNF-05 foram confirmados por testes da dupla (`test_erro_vem_em_rfc7807` e `test_timeouts_da_prontidao`). Boa parte da cobertura vem da suíte do próprio repositório, escrita junto com o código. Limite inferior de Clopper-Pearson unilateral de 95%. Matriz em `matriz-de-rastreabilidade.csv`.

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| CD-01 | média | Demandas em memória, sem Postgres nem outbox; a segunda réplica respondia 404 | `test_duas_replicas_enxergam_a_mesma_demanda` (agora com Postgres) | 30/11/2026 | corrigido e confirmado no reteste | commit `f1586a2` (confirmado em 07/12/2026) |
| CD-02 | média | Só HS256 com segredo compartilhado; token RS256 do Identity dava 401 | `test_aceita_token_rs256_do_identity_via_jwks` | 30/11/2026 | corrigido e confirmado no reteste | commit `f1586a2` (confirmado em 07/12/2026) |
| CD-03 | média | `/health/ready` sempre UP | `test_ready_reflete_dependencias` | 30/11/2026 | corrigido e confirmado no reteste | commit `f1586a2` (confirmado em 07/12/2026) |
| CD-04 | baixa | `requirements.txt` sem `pytest`, `httpx` e `jsonschema` | `test_requirements_cobre_os_testes` | 30/11/2026 | corrigido (`requirements-test.txt`) e confirmado | commit `f1586a2` (confirmado em 07/12/2026) |
| CD-05 | média | Sem especificação, sem como medir conformidade | `docs/especificacoes/ESP-01-demanda-service.md` | 30/11/2026 | corrigido | commit `f1586a2` (confirmado em 07/12/2026) |
| CD-06 | baixa | Os três exemplos de `comum/contratos` (`demanda_criada`, `demanda_cancelada`, `demanda_recorrente_gerada`) usam ids como `dem-120`, `emp-12` e `prod-1`; o schema do Mercado exige UUID e rejeita os três. O schema do próprio serviço não exige UUID nesses campos. A dupla não conferiu um evento realmente publicado pelo serviço | `test_exemplo_da_demanda_valida_no_schema_do_mercado` (3 falhas) | 07/12/2026 | aberto, ainda não enviado ao grupo | não corrigido |

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#18](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/18) | 30/11/2026 | Demandas só em memória e estado diferente em cada réplica (CD-01) | Sem resposta até o fechamento deste relatório. A API foi publicada entre as rodadas |
| [#19](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/19) | 30/11/2026 | `/health/ready` sempre UP (CD-03) | Sem resposta |
| [#20](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/20) | 30/11/2026 | `requirements.txt` e especificação (CD-04, CD-05) | Sem resposta |
| [#23](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/23) | 30/11/2026 | Token HS256 incompatível com o RS256 do Identity (CD-02) | Sem resposta |

## 7. Limites desta avaliação
- O serviço foi executado com Postgres, mas sem Redpanda e sem o gateway do kit; a publicação no Kafka foi conferida pelos testes do próprio repositório.
- O comportamento entre réplicas foi demonstrado com duas instâncias da aplicação sobre o mesmo banco, no mesmo processo de teste.
- O RNF-15 (imagem e Trivy) não foi executado.
- Uma única geração do serviço foi avaliada.

## 8. Como reproduzir
Arquivo `test_compra_demanda.py` na pasta `docs/portal-b2b-compra-demanda/` do repositório de QA. Comando: `python -m pytest -p no:cacheprovider -q -rf test_compra_demanda.py`, com `QA_CD_REPO` apontando para o commit `f1586a2` e `QA_CD_DSN` para um Postgres com o DDL do Banco e as migrações 003 a 005. Matriz: `gerar_matriz_cd.py`. Evidências em `evidencias/2026-12-07-*`.
