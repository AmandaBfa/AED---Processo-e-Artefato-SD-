# Relatório de QA: Pedidos

## 1. Identificação
- Microsserviço: Pedidos (`pedidos-service`, porta 8107)
- Grupo avaliado: Daniel Junio (Pedidos), com Brunno Alexcson (Mercado) e Caio Almeida Oliveira (Negociação/Leilão) no mesmo repositório
- Repositório: https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos
- Dupla de QA responsável: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno
- Especificação de referência: ESP-PED-001 v2.3
- Ambiente de teste: notebook com WSL2, PostgreSQL 17.6 nativo, Docker com Postgres 16, Redpanda, Nginx e duas réplicas

## 2. Histórico de execuções
| Data | Commit testado | O que foi executado | Resultado |
|---|---|---|---|
| 30/11/2026 | `e21df5f` | Suíte do repositório (86 testes), fluxo real em Docker (92 testes), validação de contratos de evento contra o Mercado, fluxo integrado no kit com os três serviços reais | Suíte e fluxo real aprovados; três exemplos de evento rejeitados pelo Mercado (E-01) |
| 30/11/2026 | `e20c75b` | Reteste dos contratos cruzados, do deploy e da suíte independente da dupla | E-01 corrigido; suíte do Pedidos em 109 aprovados e 21 pulados (antes 86 e 6); testes da dupla em 79 aprovados e 9 falhas (antes 76 e 12); sem regressão |

## 3. Parecer atual
Aprovado. Os 39 critérios do Pedidos foram atendidos e o único defeito encontrado, o E-01, foi corrigido e confirmado no reteste.

## 4. Conformidade
| Critérios obrigatórios | Atendidos | Conformidade | Limite inferior (95%) | Meta |
|---|---|---|---|---|
| 39 | 39 | 100% | 92,6% | 85% |

Critérios não atendidos: nenhum.
Fórmula: atendidos ÷ total × 100. Critério parcial conta como não atendido. A conformidade foi medida no commit `e21df5f`; o reteste de `e20c75b` não reexecutou os testes que exigem Docker.

## 5. Erros encontrados
| ID | Severidade | Descrição | Evidência | Encontrado em | Situação | Corrigido em |
|---|---|---|---|---|---|---|
| E-01 | média (inferência) | Os exemplos de `produto_cadastrado`, `produto_atualizado` e `fornecimento_criado` de Pedidos exigiam `tipoTransporte` e `origem` e eram rejeitados pelos schemas do Mercado | `docs/pedidos/requisitos.md:448`; `test_contratos_cruzados.py` | 30/11/2026 | corrigido e confirmado no reteste | 30/11/2026, commit `e20c75b` |

Observação: o commit `e20c75b` também protegeu a migração de Pedidos (recusa rodar com dados existentes), acrescentou testes Node ao deploy e um cliente HTTP para a interface. A dupla não os avaliou a fundo; só confirmou que o deploy de Pedidos roda testes antes do push.

## 6. O que foi passado ao grupo para corrigir
| Issue ou canal | Data | Assunto | Resposta do grupo |
|---|---|---|---|
| [#43](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/issues/43) | 30/11/2026 | Contratos de evento divergentes entre Mercado e Pedidos | Corrigido em `e20c75b`, com relato de validação em `docs/pedidos/validacao-qa-2026-11-30.md`. A dupla comentou o reteste e sugeriu fechar |

## 7. Limites desta avaliação
- Os 39 critérios do Pedidos foram aprovados pela suíte do próprio repositório, gerada junto com o código; os testes independentes da dupla cobrem contratos e deploy.
- Uma única geração do serviço foi avaliada.
- Parceiros externos (Identity, Logística) são simulados no fluxo integrado.

## 8. Como reproduzir
Pasta `docs/portal-b2b-mercado-negociacao-pedidos/tests-qa/` do repositório de QA, com `ao-vivo.ps1` para a rodada leve.
