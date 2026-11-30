# Matriz de rastreabilidade

Gerada em 2026-11-30. Fonte dos requisitos: `Requisitos_Originais.md` (seção 12, 50 critérios; requisitos RF-001..004, RN-001..004, RNF-001..002).
Regra de status: **ATENDIDO** somente se todos os testes vinculados estão APROVADOS; **NÃO ATENDIDO** se algum está REPROVADO; **NÃO VALIDADO** se há teste BLOQUEADO/NÃO EXECUTADO ou nenhum teste vinculado.

| Critério | Requisito | Crítico | Verificação esperada | Componente responsável | Casos de teste | Evidência | Status |
| --- | --- | :-: | --- | --- | --- | --- | --- |
| CA-001 | RF-001 | Sim | Contrato completo da tabela perfil | 01_estrutura.sql — tabela perfil | A-CA-001, B-ORC-01, B-ORC-02, B-ORC-03 … (+12) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-002 | RF-001 | Sim | Contrato completo da tabela empresa | 01_estrutura.sql — tabela empresa | A-CA-002, B-ORC-01, B-ORC-02, B-ORC-03 … (+27) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-003 | RF-001 | Sim | Contrato completo da tabela empresa_perfil | 01_estrutura.sql — tabela empresa_perfil | A-CA-003, B-ORC-01, B-ORC-02, B-ORC-03 … (+8) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-004 | RF-001 | Sim | Contrato completo da tabela endereco | 01_estrutura.sql — tabela endereco | A-CA-004, B-ORC-01, B-ORC-02, B-ORC-03 … (+34) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-005 | RF-001 | Sim | Contrato completo da tabela categoria_produto | 01_estrutura.sql — tabela categoria_produto | A-CA-005, B-ORC-01, B-ORC-02, B-ORC-03 … (+12) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-006 | RF-001 | Sim | Contrato completo da tabela produto | 01_estrutura.sql — tabela produto | A-CA-006, B-ORC-01, B-ORC-02, B-ORC-03 … (+19) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-007 | RF-001 | Sim | Contrato completo da tabela processo_negociacao | 01_estrutura.sql — tabela processo_negociacao | A-CA-007, B-ORC-01, B-ORC-02, B-ORC-03 … (+17) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-008 | RF-001 | Sim | Contrato completo da tabela fornecimento | 01_estrutura.sql — tabela fornecimento | A-CA-008, B-ORC-01, B-ORC-02, B-ORC-03 … (+15) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-009 | RF-001 | Sim | Contrato completo da tabela demanda | 01_estrutura.sql — tabela demanda | A-CA-009, B-ORC-01, B-ORC-02, B-ORC-03 … (+40) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-010 | RF-001 | Sim | Contrato completo da tabela pedido | 01_estrutura.sql — tabela pedido | A-CA-010, B-ORC-01, B-ORC-02, B-ORC-03 … (+26) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-011 | RF-001 | Sim | Contrato completo da tabela transportadora | 01_estrutura.sql — tabela transportadora | A-CA-011, B-ORC-01, B-ORC-02, B-ORC-03 … (+19) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-012 | RF-001 | Sim | Contrato completo da tabela solicitacao_frete | 01_estrutura.sql — tabela solicitacao_frete | A-CA-012, B-ORC-01, B-ORC-02, B-ORC-03 … (+16) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-013 | RF-001 | Sim | Contrato completo da tabela cotacao_frete | 01_estrutura.sql — tabela cotacao_frete | A-CA-013, B-ORC-01, B-ORC-02, B-ORC-03 … (+20) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-014 | RF-001 | Sim | As 13 tabelas têm chave primária UUID e geração automática utilizável | 01_estrutura.sql (PK/UUID) | A-CA-014, A-CNT, B-ORC-02, T-299 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-015 | RN-001 | Não | Perfil não aceita nome repetido | 01_estrutura.sql (UNIQUE) | A-CA-015, B-ORC-03, D-C-01, D-C-01b | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_d_resultado.json | **ATENDIDO** |
| CA-016 | RN-001 | Sim | Empresa não aceita email repetido | 01_estrutura.sql (UNIQUE) | A-CA-016, B-ORC-03, T-277, T-279 … (+6) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-017 | RN-001 | Sim | Empresa não aceita CNPJ repetido | 01_estrutura.sql (UNIQUE) | A-CA-017, B-ORC-03, T-277, T-279 … (+6) | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-018 | RN-001 | Não | Empresa e perfil não admitem associação repetida | 01_estrutura.sql (UNIQUE) | A-CA-018, B-ORC-03 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json | **ATENDIDO** |
| CA-019 | RN-001 | Não | Uma empresa não tem duas linhas de transportadora | 01_estrutura.sql (UNIQUE) | A-CA-019, B-ORC-03 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json | **ATENDIDO** |
| CA-020 | RN-002 | Não | Associação com perfil inexistente é rejeitada | 01_estrutura.sql (FK) | A-CA-020, B-ORC-04, T-010 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-021 | RN-002 | Não | Demanda com comprador inexistente é rejeitada | 01_estrutura.sql (FK) | A-CA-021, B-ORC-04, T-003 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-022 | RN-002 | Não | Produto com categoria inexistente é rejeitado | 01_estrutura.sql (FK) | A-CA-022, B-ORC-04, T-021 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-023 | RN-002 | Não | Fornecimento com produto inexistente é rejeitado | 01_estrutura.sql (FK) | A-CA-023, B-ORC-04, T-014 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-024 | RN-002 | Não | Pedido com comprador inexistente é rejeitado | 01_estrutura.sql (FK) | A-CA-024, B-ORC-04, T-016 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-025 | RN-002 | Não | Solicitação com pedido inexistente é rejeitada | 01_estrutura.sql (FK) | A-CA-025, B-ORC-04, T-024 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-026 | RN-002 | Não | Cotação com transportadora inexistente é rejeitada | 01_estrutura.sql (FK) | A-CA-026, B-ORC-04, T-002 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-027 | RN-002 | Não | Demanda com cotação selecionada inexistente é rejeitada | 01_estrutura.sql (FK) | A-CA-027, B-ORC-04, T-006 | fase_a_*, resultados_sql.csv; fase_b_oraculo.json; fase_c_resultados.csv | **ATENDIDO** |
| CA-028 | RN-002 | Sim | Exclusão de empresa referenciada é impedida | 01_estrutura.sql (FK) | A-CA-028, T-026, T-027, T-028 … (+20) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv; fase_d_resultado.json | **ATENDIDO** |
| CA-029 | RN-003 | Não | Empresa não aceita razão social nula | 01_estrutura.sql (NOT NULL) | A-CA-029, T-048, T-049, T-050 … (+59) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-030 | RN-003 | Não | Pedido não aceita valor unitário nulo | 01_estrutura.sql (NOT NULL) | A-CA-030, T-048, T-049, T-050 … (+59) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-031 | RN-004 | Não | Fornecimento aceita preço e saldo zero | 01_estrutura.sql (CHECK) | A-CA-031, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-032 | RN-004 | Sim | Fornecimento rejeita preço negativo | 01_estrutura.sql (CHECK) | A-CA-032, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-033 | RN-004 | Sim | Fornecimento rejeita saldo negativo | 01_estrutura.sql (CHECK) | A-CA-033, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-034 | RN-004 | Não | Demanda rejeita quantidade zero | 01_estrutura.sql (CHECK) | A-CA-034, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-035 | RN-004 | Não | Demanda rejeita quantidade negativa | 01_estrutura.sql (CHECK) | A-CA-035, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-036 | RN-004 | Não | Pedido rejeita quantidade zero | 01_estrutura.sql (CHECK) | A-CA-036, T-265, T-266, T-267 … (+9) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-037 | RF-002 | Não | Preço de fornecimento conserva quatro casas decimais | 01_estrutura.sql (tipos NUMERIC/TIMESTAMPTZ/padrões) | A-CA-037, T-160, T-172, T-176 … (+11) | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-038 | RF-002 | Não | Pedido conserva valores decimais informados sem cálculo implícito | 01_estrutura.sql (tipos NUMERIC/TIMESTAMPTZ/padrões) | A-CA-038, T-294 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-039 | RF-002 | Não | Timestamp com fuso representa o instante informado | 01_estrutura.sql (tipos NUMERIC/TIMESTAMPTZ/padrões) | A-CA-039, T-298 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-040 | RF-002 | Não | Empresa recebe status ATIVA e data por padrão | 01_estrutura.sql (tipos NUMERIC/TIMESTAMPTZ/padrões) | A-CA-040, T-298 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-041 | RF-002 | Não | Campos booleanos recebem os padrões definidos | 01_estrutura.sql (tipos NUMERIC/TIMESTAMPTZ/padrões) | A-CA-041, T-300 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-042 | RF-003 | Sim | COMMIT confirma inclusão válida | SGBD (transações) + 05_testes_aceitacao.sql | A-CA-042, D-R-02, D-B-02 | fase_a_*, resultados_sql.csv; fase_d_resultado.json | **ATENDIDO** |
| CA-043 | RF-003 | Sim | ROLLBACK desfaz alterações da transação | SGBD (transações) + 05_testes_aceitacao.sql | A-CA-043, D-R-02 | fase_a_*, resultados_sql.csv; fase_d_resultado.json | **ATENDIDO** |
| CA-044 | RF-003 | Não | SAVEPOINT permite tratar erro e concluir a transação | SGBD (transações) + 05_testes_aceitacao.sql | A-CA-044, A-CA-045 | fase_a_*, resultados_sql.csv | **ATENDIDO** |
| CA-045 | RF-003 | Sim | Dados confirmados permanecem após fechar e reabrir o armazenamento | SGBD + 06_executar_testes.py | A-CA-045, D-R-01, D-R-02, D-R-04, F-02 | fase_a_*, resultados_sql.csv; fase_d_resultado.json; fase_f_executor_pg16/ | **ATENDIDO** |
| CA-046 | RF-004 | Não | Consulta retorna os perfis de uma empresa | 04_consultas_validacao.sql | A-CA-046, T-302, T-303, T-304, A-Q04 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-047 | RF-004 | Não | Consulta relaciona pedido com comprador fornecedor e produto | 04_consultas_validacao.sql | A-CA-047, T-302, T-303, T-304, A-Q04 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-048 | RF-004 | Não | Consulta retorna cotações da solicitação ordenadas por valor | 04_consultas_validacao.sql | A-CA-048, T-302, T-303, T-304, A-Q04 | fase_a_*, resultados_sql.csv; fase_c_resultados.csv | **ATENDIDO** |
| CA-049 | RNF-001 | Sim | Criação e carga são comprovadas em servidor PostgreSQL nativo | 00–03 + README (instalação) | A-CNT, A-AT-com_ON_ERROR_STOP, F-02, G-D02 | fase_a_*, resultados_sql.csv; fase_f_executor_pg16/; fase_g_estatico.json | **ATENDIDO** |
| CA-050 | RNF-002 | Sim | Nove bancos com credenciais próprias impedem acesso entre domínios | Arquitetura (equipe de BD + demais equipes) | B-ORC-09 | fase_b_oraculo.json | **NÃO ATENDIDO** |

## Indicadores de conformidade (requisitos)

| Indicador | Fórmula | Valor |
| --- | --- | ---: |
| Requisitos atendidos | atendidos / aplicáveis × 100 | 49/50 = **98.0%** |
| Requisitos não atendidos | não atendidos / aplicáveis × 100 | 1/50 = **2.0%** |
| Requisitos não validados | sem validação conclusiva / aplicáveis × 100 | 0/50 = **0.0%** |
| Cobertura de execução dos testes | executados / aplicáveis planejados × 100 | 401/402 = **99.75%** |
| Taxa de aprovação dos testes | aprovados / executados com resultado conclusivo × 100 | 398/401 = **99.25%** |

A taxa de aprovação dos testes **não** é a conformidade do projeto: os testes reprovados são justamente os que evidenciam o requisito não atendido (CA-050) e as inconsistências documentais F-002 e F-003.
**Sensibilidade (CA-049):** os scripts foram executados aqui em PostgreSQL nativo 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1), não na versão-alvo 17.6. Se o projeto exigir 17.6 para CA-049, a conformidade passa a 48/50 = 96.0% e os não validados a 2.0%.
Não existe, nos documentos do projeto, nota mínima ou regra oficial de aprovação; nenhuma foi inventada.
