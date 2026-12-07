# Matriz de rastreabilidade

> Atualização de 07/12/2026 (commit `bbd89ef`): a matriz vigente é `matriz-de-rastreabilidade.csv`, com as colunas `commit` e `evidencia`. Nela, Mercado tem 59 de 59 atendidos, Pedidos 39 de 39 e Negociação 56 de 63 (NEG-CA-60 falhou, NEG-CA-57 e NEG-CA-58 não executados, NEG-CA-55, 56, 59 e 61 não comprovados). A tabela abaixo é a de 03/12/2026 (commit `9e8c7c9`) e fica como histórico; Compra e Demanda tem matriz própria em `../portal-b2b-compra-demanda/`.

Fontes: DR-BD-002 v1.0 (50 CAs, banco), ESP-MRC-001 (59 CAs), ESP-NEG-001 v1.7 (63 CAs) e ESP-PED-001 (39 CAs), extraídos por script (`tests-qa/gerar_matriz.py`) dos arquivos `docs/*/requisitos.md`. Os IDs ganham prefixo (MRC, NEG, PED, BD) porque cada documento numera os CAs de novo.

Coluna Código: arquivo:linha das citações do RF e das RNs do §12 da especificação nas docstrings de `app/` (ligação por citação, não por análise de fluxo).

Regra de status: **Atendido** quando todo teste ligado ao CA passou na execução desta rodada; **Parcial** (conta como não atendido) quando só uma parte das condições do CA foi reproduzida; **Não comprovado** sem teste executado; **Não atendido** quando há evidência contrária. Os testes ligados aos CAs MRC/NEG/PED são os da própria suíte do repositório (`services/*/tests`), reexecutados por mim (206, 190 e 86 aprovados, para MRC, NEG e PED). Eles não são independentes do código gerado; por isso os testes de `tests-qa/` foram acrescentados.

- **MRC**: 59 CAs; Atendido 59
- **NEG**: 63 CAs; Atendido 61, Parcial 1 (CA-57), Não atendido 1 (CA-58)
- **PED**: 39 CAs; Atendido 39
- **BD (zip SQL)**: 50 CAs; Atendido 49, Não atendido 1 (CA-050)

## DR-BD-002 (Portal_B2B_PostgreSQL_17_6.zip)

| ID | Status | Evidência |
|---|---|---|
| BD-CA-001 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-002 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-003 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-004 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-005 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-006 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-007 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-008 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-009 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-010 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-011 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-012 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-013 | Atendido | test_db_zip_vs_dr_bd_002.py::test_contrato_da_tabela (colunas, tipos, nulidade, padrões) + test_indices_e_checks |
| BD-CA-014 | Atendido | test_contagens_catalogo + 05_testes_aceitacao.sql executado |
| BD-CA-015 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-016 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-017 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-018 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-019 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-020 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-021 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-022 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-023 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-024 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-025 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-026 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-027 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-028 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-029 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-030 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-031 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-032 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-033 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-034 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-035 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-036 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-037 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-038 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-039 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-040 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-041 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-042 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-043 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-044 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-045 | Atendido | test_db_persistencia.py: parada e reinício reais do servidor, linha confirmada permaneceu |
| BD-CA-046 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-047 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-048 | Atendido | 05_testes_aceitacao.sql (47 critérios SQL, todos verdadeiros) + test_comportamento_checks_e_unicidade |
| BD-CA-049 | Atendido | Executor original do zip em PostgreSQL 17.6 nativo: 49 de 50 |
| BD-CA-050 | Não atendido | Banco único portal_b2b, 13 tabelas em public; DR-BD-002 §13 registra como não atendido |

## MRC (mercado-service)

| ID | RF | Código | Fonte | Testes ligados | Status | Observação |
|---|---|---|---|---|---|---|
| MRC-CA-01 | RF-01 | dominio.py:441, dominio.py:495, contratos.py:294 | docs/mercado/requisitos.md:1105 | test_aceitacao_dominio::test_ca01_oferta_nova_aparece_na_vitrine | Atendido |  |
| MRC-CA-02 | RF-01 | dominio.py:441, dominio.py:495, contratos.py:294 | docs/mercado/requisitos.md:1111 | test_aceitacao_dominio::test_ca02_evento_de_estoque_mais_antigo_e_ignorado | Atendido |  |
| MRC-CA-03 | RF-01 | dominio.py:441, dominio.py:495, contratos.py:294 | docs/mercado/requisitos.md:1121 | test_aceitacao_dominio::test_ca03_alteracao_de_preco_e_oferta_zerada | Atendido |  |
| MRC-CA-04 | RF-01 | dominio.py:441, dominio.py:495, contratos.py:294 | docs/mercado/requisitos.md:1130 | test_aceitacao_dominio::test_ca04_oferta_com_unidade_diferente_vai_para_a_dlt | Atendido |  |
| MRC-CA-05 | RF-01 | dominio.py:441, dominio.py:495, contratos.py:294 | docs/mercado/requisitos.md:1137 | test_aceitacao_dominio::test_ca05_estoque_de_oferta_desconhecida_e_ignorado | Atendido |  |
| MRC-CA-06 | RF-02 | dominio.py:431, contratos.py:294, dominio.py:394 | docs/mercado/requisitos.md:1152 | test_aceitacao_dominio::test_ca06_produto_cadastrado_define_a_unidade_do_balanco | Atendido |  |
| MRC-CA-07 | RF-02 | dominio.py:431, contratos.py:294, dominio.py:394 | docs/mercado/requisitos.md:1158 | test_aceitacao_dominio::test_ca07_produto_sem_nome_vai_para_a_dlt | Atendido |  |
| MRC-CA-08 | RF-03 | contratos.py:294, dominio.py:394, dominio.py:78 | docs/mercado/requisitos.md:1173 | test_aceitacao_dominio::test_ca08_demanda_unica_aguardando_oferta | Atendido |  |
| MRC-CA-09 | RF-03 | contratos.py:294, dominio.py:394, dominio.py:78 | docs/mercado/requisitos.md:1181 | test_aceitacao_dominio::test_ca09_modelo_recorrente_nao_entra_no_balanco | Atendido |  |
| MRC-CA-10 | RF-03 | contratos.py:294, dominio.py:394, dominio.py:78 | docs/mercado/requisitos.md:1188 | test_aceitacao_dominio::test_ca10_ocorrencia_de_demanda_recorrente_entra_no_balanco | Atendido |  |
| MRC-CA-11 | RF-03 | contratos.py:294, dominio.py:394, dominio.py:78 | docs/mercado/requisitos.md:1195 | test_aceitacao_dominio::test_ca11_demanda_sem_destino_vai_para_a_dlt | Atendido |  |
| MRC-CA-12 | RF-04 | dominio.py:78, dominio.py:271, postgres.py:220 | docs/mercado/requisitos.md:1210 | test_aceitacao_dominio::test_ca12_demanda_aguardando_e_cancelada | Atendido |  |
| MRC-CA-13 | RF-04 | dominio.py:78, dominio.py:271, postgres.py:220 | docs/mercado/requisitos.md:1221 | test_aceitacao_dominio::test_ca13_cancelar_modelo_recorrente_cancela_ocorrencias_abertas | Atendido |  |
| MRC-CA-14 | RF-04 | dominio.py:78, dominio.py:271, postgres.py:220 | docs/mercado/requisitos.md:1229 | test_aceitacao_dominio::test_ca14_cancelamento_repetido_desconhecido_e_modelo_ainda_desconhecido | Atendido |  |
| MRC-CA-15 | RF-05 | dominio.py:236, dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1250 | test_aceitacao_dominio::test_ca15_demanda_maior_que_a_oferta; test_http::test_ca15_balanco_pela_api | Atendido |  |
| MRC-CA-16 | RF-05 | dominio.py:236, dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1256 | test_aceitacao_dominio::test_ca16_oferta_cobre_a_demanda | Atendido |  |
| MRC-CA-17 | RF-05 | dominio.py:236, dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1262 | test_aceitacao_dominio::test_ca17_produto_desconhecido; test_http::test_ca17_produto_desconhecido_e_escopo_... | Atendido |  |
| MRC-CA-18 | RF-05 | dominio.py:236, dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1269 | test_aceitacao_dominio::test_ca18_excesso_abaixo_do_limiar_nao_abre_sugestao | Atendido |  |
| MRC-CA-19 | RF-06 | dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1286 | test_aceitacao_dominio::test_ca19_sugestao_aparece_so_para_fornecedores_elegiveis | Atendido |  |
| MRC-CA-20 | RF-06 | dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1294 | test_aceitacao_dominio::test_ca20_sugestao_some_quando_a_oferta_passa_a_cobrir_a_demanda | Atendido |  |
| MRC-CA-21 | RF-06 | dominio.py:78, dominio.py:271 | docs/mercado/requisitos.md:1302 | test_http::test_ca21_comprador_nao_consulta_sugestoes | Atendido |  |
| MRC-CA-22 | RF-07 | dominio.py:103, http.py:286, dominio.py:110 | docs/mercado/requisitos.md:1316 | test_aceitacao_dominio::test_ca22_vitrine_ordenada_por_menor_preco_com_aptidao | Atendido |  |
| MRC-CA-23 | RF-07 | dominio.py:103, http.py:286, dominio.py:110 | docs/mercado/requisitos.md:1322 | test_aceitacao_dominio::test_ca23_oferta_acima_do_preco_maximo_nao_e_apta | Atendido |  |
| MRC-CA-24 | RF-07 | dominio.py:103, http.py:286, dominio.py:110 | docs/mercado/requisitos.md:1328 | test_aceitacao_dominio::test_ca24_demanda_de_outra_empresa_ou_de_outro_produto; test_http::test_ca24_demand... | Atendido |  |
| MRC-CA-25 | RF-07 | dominio.py:103, http.py:286, dominio.py:110 | docs/mercado/requisitos.md:1338 | test_aceitacao_dominio::test_ca25_demanda_visivel_so_ao_dono; test_http::test_ca25_demanda_visivel_so_ao_dono | Atendido |  |
| MRC-CA-26 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1355 | test_aceitacao_dominio::test_ca26_comprador_abre_negociacao_direta; test_aceitacao_dominio::test_ca26_event... | Atendido |  |
| MRC-CA-27 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1364 | test_aceitacao_dominio::test_ca27_negociacoes_simultaneas_limitadas_ao_saldo | Atendido |  |
| MRC-CA-28 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1374 | test_aceitacao_dominio::test_ca28_preco_acima_do_maximo_e_quantidade_acima_do_disponivel | Atendido |  |
| MRC-CA-29 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1382 | test_aceitacao_dominio::test_ca29_empresa_nao_negocia_com_oferta_propria | Atendido |  |
| MRC-CA-30 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1389 | test_aceitacao_dominio::test_ca30_oferta_inexistente_ou_de_outro_produto | Atendido |  |
| MRC-CA-31 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1397 | test_aceitacao_dominio::test_ca31_demanda_de_outra_empresa_ou_encerrada | Atendido |  |
| MRC-CA-32 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1405 | test_aceitacao_dominio::test_ca32_valor_do_item_zerado_e_rejeitado_sem_efeito; test_http::test_ca32_escopo_... | Atendido |  |
| MRC-CA-33 | RF-08 | dominio.py:103, http.py:286, dominio.py:56 | docs/mercado/requisitos.md:1419 | test_aceitacao_dominio::test_ca33_compra_imediata; test_aceitacao_dominio::test_ca33_idempotencia_no_domini... | Atendido |  |
| MRC-CA-34 | RF-09 | dominio.py:236, dominio.py:271 | docs/mercado/requisitos.md:1440 | test_aceitacao_dominio::test_ca34_primeiro_aceite_abre_a_janela_de_adesao | Atendido |  |
| MRC-CA-35 | RF-09 | dominio.py:236, dominio.py:271 | docs/mercado/requisitos.md:1448 | test_aceitacao_dominio::test_ca35_alterar_quantidade_e_sair_do_lote | Atendido |  |
| MRC-CA-36 | RF-09 | dominio.py:236, dominio.py:271 | docs/mercado/requisitos.md:1461 | test_aceitacao_dominio::test_ca36_oferta_de_outra_empresa_outro_produto_repetida_ou_acima_do_disponivel | Atendido |  |
| MRC-CA-37 | RF-09 | dominio.py:236, dominio.py:271 | docs/mercado/requisitos.md:1477 | test_aceitacao_dominio::test_ca37_sugestao_inexistente_ou_encerrada | Atendido |  |
| MRC-CA-38 | RF-09 | dominio.py:236, dominio.py:271 | docs/mercado/requisitos.md:1485 | test_aceitacao_dominio::test_ca38_oferta_zerada_nao_entra_no_lote | Atendido |  |
| MRC-CA-39 | RF-10 | dominio.py:144, dominio.py:271, dominio.py:301 | docs/mercado/requisitos.md:1500 | test_aceitacao_dominio::test_ca39_lote_fecha_quando_todos_os_elegiveis_aceitam; test_aceitacao_dominio::tes... | Atendido |  |
| MRC-CA-40 | RF-10 | dominio.py:144, dominio.py:271, dominio.py:301 | docs/mercado/requisitos.md:1508 | test_aceitacao_dominio::test_ca40_lote_fecha_no_fim_da_janela_com_um_unico_fornecedor | Atendido |  |
| MRC-CA-41 | RF-10 | dominio.py:144, dominio.py:271, dominio.py:301 | docs/mercado/requisitos.md:1518 | test_aceitacao_dominio::test_ca41_oferta_nova_durante_a_formacao_fecha_o_lote | Atendido |  |
| MRC-CA-42 | RF-10 | dominio.py:144, dominio.py:271, dominio.py:301 | docs/mercado/requisitos.md:1524 | test_aceitacao_dominio::test_ca42_item_cuja_oferta_encerrou_durante_a_formacao_sai_do_lote | Atendido |  |
| MRC-CA-43 | RF-10 | dominio.py:144, dominio.py:271, dominio.py:301 | docs/mercado/requisitos.md:1530 | test_aceitacao_dominio::test_ca43_fornecedor_com_leilao_aberto_nao_entra_em_outra_sugestao | Atendido |  |
| MRC-CA-44 | RF-11 | dominio.py:607 | docs/mercado/requisitos.md:1548 | test_aceitacao_dominio::test_ca44_acordo_na_direta_abate_o_saldo | Atendido |  |
| MRC-CA-45 | RF-11 | dominio.py:607 | docs/mercado/requisitos.md:1557 | test_aceitacao_dominio::test_ca45_direta_sem_acordo_devolve_a_quantidade | Atendido |  |
| MRC-CA-46 | RF-11 | dominio.py:607 | docs/mercado/requisitos.md:1563 | test_aceitacao_dominio::test_ca46_leilao_vencido_com_demanda_indicada | Atendido |  |
| MRC-CA-47 | RF-11 | dominio.py:607 | docs/mercado/requisitos.md:1569 | test_aceitacao_dominio::test_ca47_leilao_deserto_nao_muda_demandas | Atendido |  |
| MRC-CA-48 | RF-11 | dominio.py:607 | docs/mercado/requisitos.md:1575 | test_aceitacao_dominio::test_ca48_fechamento_desconhecido_repetido_ou_com_demanda_de_outro_comprador | Atendido |  |
| MRC-CA-49 | RF-12 | dominio.py:78, dominio.py:640, dominio.py:56 | docs/mercado/requisitos.md:1594 | test_aceitacao_dominio::test_ca49_demanda_com_prazo_vencido_sai_do_balanco | Atendido |  |
| MRC-CA-50 | RF-13 | dominio.py:832 | docs/mercado/requisitos.md:1613 | test_aceitacao_dominio::test_ca50_cada_empresa_ve_leiloes_e_as_proprias_diretas; test_http::test_ca50_negoc... | Atendido |  |
| MRC-CA-51 | RF-13 | dominio.py:832 | docs/mercado/requisitos.md:1625 | test_aceitacao_dominio::test_ca51_leilao_aberto_mostra_que_a_oferta_passou_a_cobrir_a_demanda | Atendido |  |
| MRC-CA-52 | RF-13 | dominio.py:832 | docs/mercado/requisitos.md:1631 | test_aceitacao_dominio::test_ca52_direta_de_outra_empresa | Atendido |  |
| MRC-CA-53 | RF-14 | dominio.py:832 | docs/mercado/requisitos.md:1646 | test_http::test_ca53_token_ausente_sem_contexto_e_escopo_errado | Atendido |  |
| MRC-CA-54 | RF-14 | dominio.py:832 | docs/mercado/requisitos.md:1655 | test_http::test_ca54_chaves_publicas_indisponiveis | Atendido |  |
| MRC-CA-55 | RF-15 | dominio.py:339, contratos.py:57 | docs/mercado/requisitos.md:1670 | test_aceitacao_dominio::test_ca55_mesma_demanda_entregue_cinco_vezes | Atendido |  |
| MRC-CA-56 | RF-15 | dominio.py:339, contratos.py:57 | docs/mercado/requisitos.md:1676 | test_aceitacao_dominio::test_ca56_envelope_sem_payload_duas_vezes; test_aceitacao_dominio::test_ca56_mensag... | Atendido |  |
| MRC-CA-57 | RF-15 | dominio.py:339, contratos.py:57 | docs/mercado/requisitos.md:1682 | test_aceitacao_dominio::test_ca57_banco_indisponivel_e_falha_persistente | Atendido |  |
| MRC-CA-58 | RF-16 | sem citação direta (ver docstrings por tema) | docs/mercado/requisitos.md:1701 | test_http::test_ca58_saude_prontidao_e_metricas | Atendido |  |
| MRC-CA-59 | RF-17 | sem citação direta (ver docstrings por tema) | docs/mercado/requisitos.md:1723 | test_aceitacao_dominio::test_ca59_excecao_inesperada_do_repositorio_nao_publica; test_http::test_ca59_excec... | Atendido |  |

## NEG (negociacao-service)

| ID | RF | Código | Fonte | Testes ligados | Status | Observação |
|---|---|---|---|---|---|---|
| NEG-CA-01 | RF-01 | dominio.py:521, dominio.py:524, dominio.py:284 | docs/negociacao/requisitos.md:930 | test_aceitacao_leilao::test_ca01_leilao_aberto_pelo_mercado | Atendido |  |
| NEG-CA-02 | RF-01 | dominio.py:521, dominio.py:524, dominio.py:284 | docs/negociacao/requisitos.md:941 | test_aceitacao_leilao::test_ca02_evento_repetido_negociacao_ja_conhecida_e_modo_de_leilao | Atendido |  |
| NEG-CA-03 | RF-01 | dominio.py:521, dominio.py:524, dominio.py:284 | docs/negociacao/requisitos.md:949 | test_aceitacao_leilao::test_ca03_leilao_iniciado_invalido | Atendido |  |
| NEG-CA-04 | RF-02 | contratos.py:132, dominio.py:284 | docs/negociacao/requisitos.md:965 | test_aceitacao_direta::test_ca04_negociacao_direta_aberta_pelo_mercado | Atendido |  |
| NEG-CA-05 | RF-02 | contratos.py:132, dominio.py:284 | docs/negociacao/requisitos.md:974 | test_aceitacao_direta::test_ca05_negociacao_direta_invalida_ou_repetida | Atendido |  |
| NEG-CA-06 | RF-03 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:991 | test_aceitacao_leilao::test_ca06_reserva_confirmada_no_leilao_com_outra_ainda_pendente | Atendido |  |
| NEG-CA-07 | RF-03 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:998 | test_aceitacao_direta::test_ca07_pedido_atualizado_que_nao_muda_nada_na_direta; test_aceitacao_leilao::test... | Atendido |  |
| NEG-CA-08 | RF-03 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1004 | test_aceitacao_direta::test_ca08_reserva_recusada_na_negociacao_direta | Atendido |  |
| NEG-CA-62 | RF-03 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1011 | test_aceitacao_direta::test_ca62_compra_imediata_fecha_sozinha_quando_a_reserva_confirma | Atendido |  |
| NEG-CA-09 | RF-04 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1036 | test_aceitacao_leilao::test_ca09_todas_as_reservas_confirmadas | Atendido |  |
| NEG-CA-10 | RF-04 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1043 | test_aceitacao_leilao::test_ca10_oferta_recusada_sai_do_lote_e_o_lote_e_recalculado | Atendido |  |
| NEG-CA-11 | RF-04 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1057 | test_aceitacao_lances::test_ca11_nenhuma_reserva_confirmada_e_lance_em_leilao_deserto; test_aceitacao_leila... | Atendido |  |
| NEG-CA-12 | RF-04 | dominio.py:309, dominio.py:521, dominio.py:547 | docs/negociacao/requisitos.md:1068 | test_aceitacao_encerramento::test_ca12_reserva_ainda_pendente_em_data_fim | Atendido |  |
| NEG-CA-13 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1089 | test_aceitacao_lances::test_ca13_primeiro_lance_igual_ao_preco_inicial_com_demanda | Atendido |  |
| NEG-CA-14 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1096 | test_aceitacao_lances::test_ca14_valor_minimo_e_incremento | Atendido |  |
| NEG-CA-15 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1108 | test_aceitacao_lances::test_ca15_lance_fora_da_janela | Atendido |  |
| NEG-CA-16 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1120 | test_aceitacao_lances::test_ca16_conflito_de_interesse_no_leilao | Atendido |  |
| NEG-CA-17 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1128 | test_aceitacao_lances::test_ca17_escopo_corpo_e_modo_no_lance | Atendido |  |
| NEG-CA-18 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1138 | test_aceitacao_lances::test_ca18_precedencia_de_erros_no_lance | Atendido |  |
| NEG-CA-19 | RF-05 | dominio.py:456, dominio.py:163, dominio.py:460 | docs/negociacao/requisitos.md:1149 | test_aceitacao_lances::test_ca19_autor_do_melhor_lance_pode_cobrir_o_proprio_lance | Atendido |  |
| NEG-CA-20 | RF-06 | dominio.py:483, dominio.py:502, dominio.py:141 | docs/negociacao/requisitos.md:1164 | test_aceitacao_encerramento::test_ca20_leilao_conjunto_encerrado_com_vencedor | Atendido |  |
| NEG-CA-21 | RF-06 | dominio.py:483, dominio.py:502, dominio.py:141 | docs/negociacao/requisitos.md:1173 | test_aceitacao_encerramento::test_ca21_leilao_aberto_sem_lances | Atendido |  |
| NEG-CA-22 | RF-06 | dominio.py:483, dominio.py:502, dominio.py:141 | docs/negociacao/requisitos.md:1180 | test_aceitacao_encerramento::test_ca22_encerramento_uma_unica_vez_e_no_instante_certo | Atendido |  |
| NEG-CA-23 | RF-06 | dominio.py:483, dominio.py:502, dominio.py:141 | docs/negociacao/requisitos.md:1189 | test_aceitacao_encerramento::test_ca23_rateio_com_centavos_que_sobram_e_lote_recalculado; test_regras::test... | Atendido |  |
| NEG-CA-24 | RF-07 | dominio.py:378, dominio.py:59, dominio.py:54 | docs/negociacao/requisitos.md:1208 | test_aceitacao_acoes::test_ca24_comprador_responde_com_contraproposta | Atendido |  |
| NEG-CA-25 | RF-07 | dominio.py:378, dominio.py:59, dominio.py:54 | docs/negociacao/requisitos.md:1216 | test_aceitacao_acoes::test_ca25_proposta_fora_da_vez_ou_acima_do_preco_da_oferta | Atendido |  |
| NEG-CA-26 | RF-07 | dominio.py:378, dominio.py:59, dominio.py:54 | docs/negociacao/requisitos.md:1228 | test_aceitacao_acoes::test_ca26_proposta_em_negociacao_encerrada_ou_vencida | Atendido |  |
| NEG-CA-27 | RF-07 | dominio.py:378, dominio.py:59, dominio.py:54 | docs/negociacao/requisitos.md:1237 | test_aceitacao_acoes::test_ca27_quem_nao_participa_nao_ve_a_negociacao_direta | Atendido |  |
| NEG-CA-28 | RF-08 | dominio.py:59, dominio.py:75, dominio.py:54 | docs/negociacao/requisitos.md:1255 | test_aceitacao_acoes::test_ca28_fornecedor_aceita_a_proposta_do_comprador | Atendido |  |
| NEG-CA-29 | RF-08 | dominio.py:59, dominio.py:75, dominio.py:54 | docs/negociacao/requisitos.md:1262 | test_aceitacao_acoes::test_ca29_aceite_fora_da_vez_ou_com_reserva_pendente | Atendido |  |
| NEG-CA-30 | RF-08 | dominio.py:59, dominio.py:75, dominio.py:54 | docs/negociacao/requisitos.md:1270 | test_aceitacao_acoes::test_ca30_corpo_invalido_e_aceite_repetido | Atendido |  |
| NEG-CA-31 | RF-09 | dominio.py:378, dominio.py:59, dominio.py:309 | docs/negociacao/requisitos.md:1289 | test_aceitacao_acoes::test_ca31_comprador_recusa_fora_da_sua_vez | Atendido |  |
| NEG-CA-32 | RF-09 | dominio.py:378, dominio.py:59, dominio.py:309 | docs/negociacao/requisitos.md:1296 | test_aceitacao_acoes::test_ca32_erros_na_recusa | Atendido |  |
| NEG-CA-63 | RF-09 | dominio.py:378, dominio.py:59, dominio.py:309 | docs/negociacao/requisitos.md:1306 | test_aceitacao_acoes::test_ca63_na_compra_imediata_ninguem_age_manualmente | Atendido |  |
| NEG-CA-33 | RF-10 | dominio.py:483, dominio.py:309, dominio.py:502 | docs/negociacao/requisitos.md:1326 | test_aceitacao_acoes::test_ca33_negociacao_direta_sem_resposta_por_48_h | Atendido |  |
| NEG-CA-34 | RF-11 | dominio.py:331, dominio.py:156, dominio.py:54 | docs/negociacao/requisitos.md:1346 | test_aceitacao_direta::test_ca34_detalhe_da_direta_com_agora_e_acoes; test_aceitacao_lances::test_ca34_deta... | Atendido |  |
| NEG-CA-35 | RF-11 | dominio.py:331, dominio.py:156, dominio.py:54 | docs/negociacao/requisitos.md:1359 | test_aceitacao_direta::test_ca35_listagem_com_visibilidade_filtro_e_paginacao; test_aceitacao_leilao::test_... | Atendido |  |
| NEG-CA-36 | RF-11 | dominio.py:331, dominio.py:156, dominio.py:54 | docs/negociacao/requisitos.md:1371 | test_aceitacao_direta::test_ca36_detalhe_invisivel_ou_inexistente | Atendido |  |
| NEG-CA-37 | RF-12 | dominio.py:331, dominio.py:156, dominio.py:54 | docs/negociacao/requisitos.md:1390 | test_aceitacao_direta::test_ca37_paginacao_das_propostas_de_d1; test_aceitacao_lances::test_ca37_lances_com... | Atendido |  |
| NEG-CA-38 | RF-12 | dominio.py:331, dominio.py:156, dominio.py:54 | docs/negociacao/requisitos.md:1400 | test_aceitacao_direta::test_ca38_propostas_e_visibilidade_na_direta; test_aceitacao_lances::test_ca38_lance... | Atendido |  |
| NEG-CA-39 | RF-13 | dominio.py:54, dominio.py:107 | docs/negociacao/requisitos.md:1419 | test_aceitacao_direta::test_ca39_token_invalido | Atendido |  |
| NEG-CA-40 | RF-13 | dominio.py:54, dominio.py:107 | docs/negociacao/requisitos.md:1424 | test_aceitacao_direta::test_ca40_token_sem_contexto_de_empresa | Atendido |  |
| NEG-CA-41 | RF-13 | dominio.py:54, dominio.py:107 | docs/negociacao/requisitos.md:1429 | test_aceitacao_direta::test_ca41_escopos_sem_acesso; test_aceitacao_lances::test_ca41_escopo_supplier_com_p... | Atendido |  |
| NEG-CA-42 | RF-13 | dominio.py:54, dominio.py:107 | docs/negociacao/requisitos.md:1436 | test_aceitacao_direta::test_ca42_dependencia_indisponivel_e_falha_inesperada | Atendido |  |
| NEG-CA-43 | RF-13 | dominio.py:54, dominio.py:107 | docs/negociacao/requisitos.md:1445 | test_aceitacao_direta::test_ca43_correlacao | Atendido |  |
| NEG-CA-44 | RF-14 | dominio.py:36, dominio.py:378 | docs/negociacao/requisitos.md:1463 | test_aceitacao_acoes::test_ca44_reenvio_da_mesma_proposta; test_aceitacao_lances::test_ca44_reenvio_do_mesm... | Atendido |  |
| NEG-CA-45 | RF-14 | dominio.py:36, dominio.py:378 | docs/negociacao/requisitos.md:1474 | test_aceitacao_acoes::test_ca45_chave_reutilizada_com_outro_corpo_de_outro_usuario_ou_invalida; test_aceita... | Atendido |  |
| NEG-CA-46 | RF-15 | dominio.py:219, contratos.py:33 | docs/negociacao/requisitos.md:1495 | test_aceitacao_direta::test_ca46_cinco_entregas_do_mesmo_evento | Atendido |  |
| NEG-CA-47 | RF-15 | dominio.py:219, contratos.py:33 | docs/negociacao/requisitos.md:1501 | test_aceitacao_direta::test_ca47_mensagem_invalida_vai_para_a_dlt | Atendido |  |
| NEG-CA-48 | RF-15 | dominio.py:219, contratos.py:33 | docs/negociacao/requisitos.md:1511 | test_aceitacao_direta::test_ca48_chave_da_dlt_sem_aggregate_id | Atendido |  |
| NEG-CA-49 | RF-15 | dominio.py:219, contratos.py:33 | docs/negociacao/requisitos.md:1518 | test_aceitacao_direta::test_ca49_falha_transitoria_falha_persistente_e_banco_indisponivel | Atendido |  |
| NEG-CA-50 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1539 | test_aceitacao_direta::test_ca50_metricas_depois_de_listar_negociacoes | Atendido |  |
| NEG-CA-51 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1654 | test_aceitacao_encerramento::test_ca51_exatidao_decimal; test_aceitacao_lances::test_ca51_exatidao_decimal_... | Atendido |  |
| NEG-CA-52 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1663 | test_aceitacao_direta::test_ca52_formato_de_erro_em_todos_os_codigos_da_parte_2 | Atendido |  |
| NEG-CA-53 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1668 | test_aceitacao_direta::test_ca53_envelope_chave_e_schema_dos_eventos_e_exemplos; test_aceitacao_leilao::tes... | Atendido |  |
| NEG-CA-54 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1675 | test_aceitacao_direta::test_ca54_duas_aplicacoes_nao_compartilham_negociacoes | Atendido |  |
| NEG-CA-55 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1681 |  | Atendido | Docker: cinco entregas repetidas geram uma mensagem (test_fluxo_real). |
| NEG-CA-56 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1687 |  | Atendido | 50 lances simultâneos pelo gateway com duas réplicas: 13 x 201, 37 x 422, sem 5xx, sequência sem buracos, 13 publicados. |
| NEG-CA-57 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1695 |  | Parcial | Réplicas no ar: 991 ms (ok). Réplicas paradas: 1 mensagem, 10,4 s depois de subir (limite 5 s). |
| NEG-CA-58 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1703 |  | Não atendido | k6: lances p95 289,7 ms e 5xx 0% ok; leituras p95 750 ms (limite 500 ms) neste ambiente. |
| NEG-CA-59 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1709 |  | Atendido | Broker parado, lance pendente na outbox, app1 encerrada: mesmo eventId publicado, 1 cópia. |
| NEG-CA-60 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1715 |  | Atendido | SELECT em pedidos.pedido negado, nenhuma FK fora do schema, no máximo 5 conexões por réplica sob k6. |
| NEG-CA-61 | RF-16 | sem citação direta (ver docstrings por tema) | docs/negociacao/requisitos.md:1720 |  | Atendido | Queda e volta de Redpanda e PostgreSQL: 503 em 4,14 s e 4,26 s; 200 em 8,10 s e 6,31 s. |

## PED (pedidos-service)

| ID | RF | Código | Fonte | Testes ligados | Status | Observação |
|---|---|---|---|---|---|---|
| PED-CA-01 | RF-01 | servico.py:209, servico.py:86, servico.py:539 | docs/pedidos/requisitos.md:554 | test_aceitacao::test_ca01_projecoes_alimentam_o_snapshot | Atendido |  |
| PED-CA-02 | RF-01 | servico.py:209, servico.py:86, servico.py:539 | docs/pedidos/requisitos.md:561 | test_aceitacao::test_ca02_produto_com_mesmo_timestamp_e_conflito | Atendido |  |
| PED-CA-03 | RF-01 | servico.py:209, servico.py:86, servico.py:539 | docs/pedidos/requisitos.md:568 | test_aceitacao::test_ca03_oferta_com_uf_invalida_vai_para_dlt | Atendido |  |
| PED-CA-04 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:584 | test_aceitacao::test_ca04_pedido_temporario_criado | Atendido |  |
| PED-CA-05 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:592 | test_aceitacao::test_ca05_solicitacao_repetida_nao_duplica | Atendido |  |
| PED-CA-06 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:600 | test_aceitacao::test_ca06_leilao_conjunto_cria_um_pedido_por_oferta | Atendido |  |
| PED-CA-07 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:607 | test_aceitacao::test_ca07_solicitacao_espera_projecao_e_reconciliador_nao_duplica | Atendido |  |
| PED-CA-08 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:618 | test_aceitacao::test_ca08_solicitacao_para_negociacao_encerrada_e_descartada | Atendido |  |
| PED-CA-09 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:625 | test_aceitacao::test_ca09_fornecedor_divergente_vai_para_dlt | Atendido |  |
| PED-CA-10 | RF-02 | servico.py:231, dominio.py:34, dominio.py:45 | docs/pedidos/requisitos.md:632 | test_aceitacao::test_ca10_outra_solicitacao_com_dados_diferentes_e_conflito | Atendido |  |
| PED-CA-11 | RF-03 | servico.py:297 | docs/pedidos/requisitos.md:648 | test_aceitacao::test_ca11_reserva_confirmada | Atendido |  |
| PED-CA-12 | RF-03 | servico.py:297 | docs/pedidos/requisitos.md:655 | test_aceitacao::test_ca12_reserva_recusada_cancela_uma_vez | Atendido |  |
| PED-CA-13 | RF-03 | servico.py:297 | docs/pedidos/requisitos.md:662 | test_aceitacao::test_ca13_reposicao_e_liberacao_nao_mudam_o_pedido | Atendido |  |
| PED-CA-14 | RF-03 | servico.py:297 | docs/pedidos/requisitos.md:671 | test_aceitacao::test_ca14_reserva_com_quantidade_diferente_e_conflito | Atendido |  |
| PED-CA-15 | RF-04 | servico.py:339, dominio.py:74, servico.py:361 | docs/pedidos/requisitos.md:687 | test_aceitacao::test_ca15_venda_concluida_no_leilao_conjunto | Atendido |  |
| PED-CA-16 | RF-04 | servico.py:339, dominio.py:74, servico.py:361 | docs/pedidos/requisitos.md:695 | test_aceitacao::test_ca16_oferta_fora_do_lote_e_cancelada | Atendido |  |
| PED-CA-17 | RF-04 | servico.py:339, dominio.py:74, servico.py:361 | docs/pedidos/requisitos.md:702 | test_aceitacao::test_ca17_leilao_deserto_cancela_todos_uma_vez | Atendido |  |
| PED-CA-18 | RF-04 | servico.py:339, dominio.py:74, servico.py:361 | docs/pedidos/requisitos.md:709 | test_aceitacao::test_ca18_fechamento_incompativel_e_rejeitado_inteiro | Atendido |  |
| PED-CA-19 | RF-04 | servico.py:339, dominio.py:74, servico.py:361 | docs/pedidos/requisitos.md:718 | test_aceitacao::test_ca19_segundo_fechamento_diferente_nao_desfaz | Atendido |  |
| PED-CA-20 | RF-05 | servico.py:647, dominio.py:92 | docs/pedidos/requisitos.md:735 | test_aceitacao::test_ca20_destino_informado_e_repetido | Atendido |  |
| PED-CA-21 | RF-05 | servico.py:647, dominio.py:92 | docs/pedidos/requisitos.md:745 | test_aceitacao::test_ca21_quem_nao_pode_informar_destino | Atendido |  |
| PED-CA-22 | RF-05 | servico.py:647, dominio.py:92 | docs/pedidos/requisitos.md:757 | test_aceitacao::test_ca22_destino_invalido | Atendido |  |
| PED-CA-23 | RF-05 | servico.py:647, dominio.py:92 | docs/pedidos/requisitos.md:770 | test_aceitacao::test_ca23_chave_de_idempotencia | Atendido |  |
| PED-CA-24 | RF-06 | servico.py:375, servico.py:379 | docs/pedidos/requisitos.md:788 | test_aceitacao::test_ca24_frete_selecionado | Atendido |  |
| PED-CA-25 | RF-06 | servico.py:375, servico.py:379 | docs/pedidos/requisitos.md:795 | test_aceitacao::test_ca25_troca_de_transportadora | Atendido |  |
| PED-CA-26 | RF-06 | servico.py:375, servico.py:379 | docs/pedidos/requisitos.md:803 | test_aceitacao::test_ca26_entrega_antes_da_selecao | Atendido |  |
| PED-CA-27 | RF-06 | servico.py:375, servico.py:379 | docs/pedidos/requisitos.md:812 | test_aceitacao::test_ca27_frete_indisponivel_nao_cancela | Atendido |  |
| PED-CA-28 | RF-06 | servico.py:375, servico.py:379 | docs/pedidos/requisitos.md:824 | test_aceitacao::test_ca28_evento_de_frete_fora_de_estado_ou_sem_pedido | Atendido |  |
| PED-CA-29 | RF-07 | dominio.py:92 | docs/pedidos/requisitos.md:841 | test_aceitacao::test_ca29_visibilidade_do_fornecedor_e_do_comprador | Atendido |  |
| PED-CA-30 | RF-07 | dominio.py:92 | docs/pedidos/requisitos.md:854 | test_aceitacao::test_ca30_paginacao_e_parametros_invalidos | Atendido |  |
| PED-CA-31 | RF-07 | dominio.py:92 | docs/pedidos/requisitos.md:864 | test_aceitacao::test_ca31_pedido_de_outra_empresa | Atendido |  |
| PED-CA-32 | RF-08 | dominio.py:92 | docs/pedidos/requisitos.md:879 | test_aceitacao::test_ca32_token_invalido_e_chaves_indisponiveis | Atendido |  |
| PED-CA-33 | RF-08 | dominio.py:92 | docs/pedidos/requisitos.md:889 | test_aceitacao::test_ca33_contexto_e_escopo | Atendido |  |
| PED-CA-34 | RF-09 | servico.py:26, servico.py:182 | docs/pedidos/requisitos.md:910 | test_aceitacao::test_ca34_envelope_sem_payload | Atendido |  |
| PED-CA-35 | RF-09 | servico.py:26, servico.py:182 | docs/pedidos/requisitos.md:917 | test_aceitacao::test_ca35_falha_transitoria_e_esgotada | Atendido |  |
| PED-CA-36 | RF-09 | servico.py:26, servico.py:182 | docs/pedidos/requisitos.md:928 | test_aceitacao::test_ca36_banco_indisponivel_volta_ao_adaptador | Atendido |  |
| PED-CA-37 | RF-09 | servico.py:26, servico.py:182 | docs/pedidos/requisitos.md:935 | test_aceitacao::test_ca37_mensagem_duplicada_e_invalida | Atendido |  |
| PED-CA-38 | RF-10 | sem citação direta (ver docstrings por tema) | docs/pedidos/requisitos.md:950 | test_aceitacao::test_ca38_prontidao | Atendido |  |
| PED-CA-39 | RF-10 | sem citação direta (ver docstrings por tema) | docs/pedidos/requisitos.md:961 | test_aceitacao::test_ca39_falha_inesperada | Atendido |  |
