# Relatório de QA: Compra e Demanda

## 1. Identificação
- Microsserviço: Compra e Demanda (`demanda-service`, porta 8104)
- Grupo avaliado: Lucca Stuart, Gabriel Martins, Matheus Caetano, Daniel Junior Teixeira e Gabriel Whinter
- Repositório: https://github.com/LuccaStuart/portal-b2b-compra-demanda
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação de referência: nenhuma (`docs/especificacoes/` está vazia)
- Ambiente de teste: Python 3.12 em notebook, sem Postgres e sem Redpanda, porque o serviço ainda não os usa

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `d0b96c6` | Suíte do repositório (23 testes), contratos de evento contra o schema do Mercado | 23 aprovados; faltavam a API de demandas e dois exemplos de evento |
| 30/11/2026 | `48a4e63` | Reteste: suíte do repositório (167 testes) e 14 testes independentes da dupla (API, isolamento entre empresas, validação, duas réplicas, token RS256) | 167 aprovados no repositório; nos 14 da dupla, 10 aprovados e 4 falhas (CD-01 a CD-04) |

Não houve commit novo no repositório depois do `48a4e63`, até o fechamento deste relatório.

## 3. Parecer atual
Aprovação parcial. O grupo entregou a API de demandas e ampliou os testes, mas as demandas ficam só na memória de cada processo, o token aceito é HS256 e não o RS256 do Identity, e o `/health/ready` responde sempre UP. Não há especificação para medir conformidade.

## 4. Conformidade
Não calculada: sem especificação não existem critérios de aceitação para contar, e o teste de hipótese exige amostra com critérios definidos.
Critérios não atendidos: não se aplica.

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| CD-01 | média | As demandas ficam em memória, sem Postgres nem outbox; a segunda réplica responde 404 | `demanda/main.py` (`ArmazenamentoMemoria`); `test_duas_replicas_enxergam_a_mesma_demanda` | 30/11/2026 | enviado ao grupo | não corrigido |
| CD-02 | média | O token aceito é HS256 com segredo compartilhado; token RS256 no formato do Identity dá 401 | `demanda/auth.py`; `test_aceita_token_rs256_do_identity` | 30/11/2026 | enviado ao grupo | não corrigido |
| CD-03 | média | `/health/ready` responde sempre UP, mesmo sem banco ou broker | `demanda/main.py`; `test_ready_reflete_dependencias` | 30/11/2026 | enviado ao grupo | não corrigido |
| CD-04 | baixa | `requirements.txt` sem `pytest`, `httpx` e `jsonschema`, que a suíte exige | `test_requirements_cobre_os_testes` | 30/11/2026 | enviado ao grupo | não corrigido |
| CD-05 | média | Sem especificação, não há como medir conformidade | `docs/especificacoes/` vazia | 30/11/2026 | enviado ao grupo | não corrigido |

Corrigidos entre as duas rodadas, ambos em 30/11/2026: a API de demandas (antes só um `GET` provisório) e os exemplos de `demanda_cancelada` e `demanda_recorrente_gerada`.

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#18](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/18) | 30/11/2026 | Demandas só em memória e estado diferente em cada réplica (CD-01) | Sem resposta até o fechamento deste relatório. A API foi publicada entre as rodadas |
| [#19](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/19) | 30/11/2026 | `/health/ready` sempre UP (CD-03) | Sem resposta |
| [#20](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/20) | 30/11/2026 | `requirements.txt` e especificação (CD-04, CD-05) | Sem resposta |
| [#23](https://github.com/LuccaStuart/portal-b2b-compra-demanda/issues/23) | 30/11/2026 | Token HS256 incompatível com o RS256 do Identity (CD-02) | Sem resposta |

## 7. Limites desta avaliação
- O serviço não foi executado com Postgres e Redpanda, porque o repositório não os liga e não traz Compose de demonstração; a integração foi conferida por contrato (schemas) e pelo comportamento da API em memória.
- O comportamento entre réplicas foi demonstrado com duas instâncias da aplicação no mesmo processo de teste, não com o gateway do kit.
- Uma única geração do serviço foi avaliada.

## 8. Como reproduzir
Arquivo `test_compra_demanda.py` na pasta `docs/portal-b2b-compra-demanda/` do repositório de QA. Comando: `python -m pytest -p no:cacheprovider -q -rf test_compra_demanda.py`.
