# Registro de falhas e observações

Gerado em 2026-11-30. Severidade segundo o roteiro de QA (Crítica, Alta, Média, Baixa, Informativa), com base no impacto demonstrado. **Nenhuma falha Crítica foi encontrada** (nenhuma perda, corrupção ou exposição de dados; nenhuma violação de integridade comprovada). Hipóteses são rotuladas como tais.

| ID | Título | Severidade | Requisito |
| --- | --- | --- | --- |
| F-001 | CA-050 / RNF-002 — v1.1: tabelas de `public` liberadas a todos os serviços (antes: nove bancos não implementados) | Alta | RNF-002 / CA-050 (crítico) |
| F-002 | `SHA256SUMS.txt` não confere para `README.md` e `evidencias/matriz_aceitacao.csv` | Baixa | Documentação (rastreabilidade das evidências) |
| F-003 | Executor entregue possui desvio não documentado (variável que desativa a guarda de root) e a evidência foi gerada com adaptador de UID | Baixa | Documentação / reprodutibilidade |
| F-004 | Scripts 01/02/03 dependem de `ON_ERROR_STOP` externo; sem ele o `psql` encerra com código 0 mesmo após erro | Informativa | Seção 3 (em erro, interromper e não anunciar conclusão) |
| F-005 | Cinco FKs sem índice de apoio na coluna filha | Informativa | Seção 8 (lista fechada de 19 índices) |
| F-006 | `05_testes_aceitacao.sql` deixa resíduos na base de demonstração | Informativa | Documentação |
| F-007 | Lacunas de regras de negócio da especificação aceitam dados semanticamente estranhos | Informativa | Seções 6 e 7 (contrato explícito) |

## F-001 — CA-050 / RNF-002 — isolamento em nove bancos com credenciais próprias não implementado

> **Atualização de 10/12/2026 — corrigido.** O grupo de BD publicou a matriz de permissões e o RLS por serviço (migration 021). O Claude (agente de IA), a pedido do QA, recriou o banco do zero e repetiu o teste: 20 de 20 tentativas com o resultado esperado e nenhuma permissão além da matriz. O mesmo teste passou de novo em 14/12 com BDSD `23bbfac` e Infra `f0e866e`. Teste em cópia recriada, não no RDS. Evidências: `relatorios-diarios/2026-12-10/evidencias/banco/` e `relatorios-diarios/2026-12-13/evidencias/banco/`.
>
> **Atualização de 09/12/2026 — reteste no critério v1.1.** O grupo de BD revisou o RNF-002 e o CA-050 (PR #32, commit `ee0e2e0`): banco compartilhado, com credenciais e permissões por serviço. O Claude (agente de IA), a pedido do QA, retestou nesse critério. **Continua não atendido:** os schemas de domínio estão isolados, mas o `01_roles_e_permissoes.sql` da Infra concede SELECT, INSERT, UPDATE e DELETE em todas as tabelas de `public` aos 9 serviços. Também faltam a matriz de permissões aprovada e o RLS de Demanda nas migrations. Detalhes e evidências: [reteste-ca050-v1.1](reteste-ca050-v1.1/README.md). Responsáveis: BD e Infra. O texto abaixo é o registro original, do critério v1.0.

- **Componente afetado:** Arquitetura do banco (modelo relacional único `portal_b2b`)
- **Requisito relacionado:** RNF-002 / CA-050 (crítico)
- **Descrição:** O entregue é um único banco relacional. O critério exige nove bancos de domínio com credenciais próprias e rejeição de acesso entre domínios. A especificação (seção 13) e o README do grupo registram o critério como não atendido.
- **Pré-condições:** Base nova com 00+01+02.
- **Passos para reprodução:** 1) Listar bancos e papéis do cluster após a instalação. 2) Comparar com o critério.
- **Consulta/comando:** `SELECT datname FROM pg_database WHERE NOT datistemplate; SELECT rolname FROM pg_roles WHERE rolname NOT LIKE 'pg\_%';`
- **Resultado esperado:** 9 bancos de negócio e papéis por domínio; tentativas de acesso indevido rejeitadas.
- **Resultado obtido:** 1 banco de negócio (portal_b2b); nenhum papel além do usuário do cluster de teste; nenhum GRANT/REVOKE nos scripts.
- **Evidências:** `evidencias/fase_b_oraculo.json` (extras), teste B-ORC-09; `evidencias/fase_g_estatico.json` (S03).
- **Impacto:** A arquitetura distribuída de nove bancos não é comprovada; o resultado do modelo único não pode ser apresentado como aprovação dela. Não há perda ou corrupção de dados.
- **Severidade:** Alta
- **Possível causa:** Decisão de escopo documentada: a distribuição depende de nova especificação dos contratos entre domínios (projeções, validações, eventos) — fato registrado em `Requisitos_Originais.md` §13.
- **Equipe possivelmente responsável:** Equipe de BD em conjunto com as demais equipes e quem mantém a especificação; **não é falha de implementação do grupo**.
- **Recomendação:** Abrir nova versão da especificação com contratos entre domínios; só então implementar. Não remover FKs nem criar schemas para "aparentar" a distribuição (a especificação veda isso).

## F-002 — `SHA256SUMS.txt` não confere para `README.md` e `evidencias/matriz_aceitacao.csv`

- **Componente afetado:** Documentação / evidências
- **Requisito relacionado:** Documentação (rastreabilidade das evidências)
- **Descrição:** Dos 19 arquivos listados, 2 têm hash divergente: README.md, evidencias/matriz_aceitacao.csv. O README descreve o arquivo como hashes do conteúdo entregue. Além disso, a matriz do repositório tem 6 colunas (criterio, requisito, critico, atendido, esperado, observado), enquanto o executor entregue grava 4 (criterio, atendido, esperado, observado): o CSV versionado não é a saída bruta do executor.
- **Pré-condições:** Repositório clonado.
- **Passos para reprodução:** `sha256sum -c SHA256SUMS.txt`; comparar o cabeçalho do CSV com o código do executor (linha `fieldnames`).
- **Consulta/comando:** `sha256sum -c SHA256SUMS.txt`
- **Resultado esperado:** Todos os arquivos conferem.
- **Resultado obtido:** 2 divergências (README.md, evidencias/matriz_aceitacao.csv).
- **Evidências:** `evidencias/fase_g_estatico.json` (D01, D03, D05); teste G-D01.
- **Impacto:** Reduz a confiança na cadeia de evidências. Os hashes dos SQL, do executor e da especificação **conferem** (G-D02), então o código executado está íntegro.
- **Severidade:** Baixa
- **Possível causa:** Hipótese (não comprovada): README e CSV foram alterados depois da geração da lista de hashes; o CSV parece ter sido enriquecido (colunas `requisito` e `critico`) após a execução.
- **Equipe possivelmente responsável:** Equipe de BD.
- **Recomendação:** Regenerar `SHA256SUMS.txt` ao final e informar que o CSV versionado foi enriquecido, ou versionar a saída bruta do executor.

## F-003 — Executor entregue possui desvio não documentado (variável que desativa a guarda de root) e a evidência foi gerada com adaptador de UID

- **Componente afetado:** `06_executar_testes.py`, README, `evidencias/AMBIENTE_VALIDACAO.md`
- **Requisito relacionado:** Documentação / reprodutibilidade
- **Descrição:** O executor aceita `B2B_NAMESPACE_TEST_ADAPTER` para ignorar a recusa de execução como root; essa variável não aparece no README. A evidência de 17.6 foi produzida com um adaptador `LD_PRELOAD` de `geteuid` (divulgado em `AMBIENTE_VALIDACAO.md`). Os logs também trazem caminhos absolutos do ambiente do autor (`/workspace/scratch/...`).
- **Pré-condições:** Repositório clonado.
- **Passos para reprodução:** Buscar `B2B_NAMESPACE_TEST_ADAPTER` em README.md e 06_executar_testes.py.
- **Consulta/comando:** `grep -n B2B_NAMESPACE_TEST_ADAPTER README.md 06_executar_testes.py`
- **Resultado esperado:** Todo desvio do executor documentado.
- **Resultado obtido:** Presente no executor; ausente no README.
- **Evidências:** `evidencias/fase_g_estatico.json` (D07, D08); teste G-D08.
- **Impacto:** Baixo: o adaptador altera só a consulta de UID e foi divulgado; a execução independente desta equipe em PostgreSQL nativo não-root reproduziu os mesmos resultados (G-D06, F-02). A evidência em 17.6 do grupo não pôde ser reproduzida aqui.
- **Severidade:** Baixa
- **Possível causa:** Ambiente de execução do autor com apenas UID 0 mapeado (descrito pelo próprio grupo).
- **Equipe possivelmente responsável:** Equipe de BD.
- **Recomendação:** Documentar ou remover a variável; repetir a validação em 17.6 num ambiente padrão não-root e anexar o log.

## F-004 — Scripts 01/02/03 dependem de `ON_ERROR_STOP` externo; sem ele o `psql` encerra com código 0 mesmo após erro

- **Componente afetado:** `01_estrutura.sql`, `02_carga_perfis.sql`, `03_dados_demonstracao.sql`
- **Requisito relacionado:** Seção 3 (em erro, interromper e não anunciar conclusão)
- **Descrição:** Com uma tabela pré-existente conflitante, 01 falha e a transação é revertida nos dois modos (nenhuma tabela parcial), mas sem o flag o `psql` retorna 0. A proteção dos dados é do SGBD; o risco é de automação que confie no código de saída.
- **Pré-condições:** Base vazia com `cotacao_frete` pré-criada.
- **Passos para reprodução:** Executar 01 com e sem `-v ON_ERROR_STOP=1`.
- **Consulta/comando:** `psql -f 01_estrutura.sql (com/sem ON_ERROR_STOP)`
- **Resultado esperado:** Transação revertida; falha sinalizada.
- **Resultado obtido:** com flag: rc=3; sem flag: rc=0; tabelas restantes nos dois casos: cotacao_frete (somente a pré-existente).
- **Evidências:** `evidencias/fase_a_resultado.json` (atomicidade_01); testes A-AT-*.
- **Impacto:** Nenhum dano a dados comprovado. README já exige o flag.
- **Severidade:** Informativa
- **Possível causa:** Os arquivos dependem do cliente para o comportamento de erro (o 05 já usa `\set ON_ERROR_STOP on`).
- **Equipe possivelmente responsável:** Equipe de BD.
- **Recomendação:** Considerar `\set ON_ERROR_STOP on` no início dos arquivos executados via psql, ponderando que metacomandos não funcionam no Query Tool do pgAdmin (o README já adverte para o 05).

## F-005 — Cinco FKs sem índice de apoio na coluna filha

- **Componente afetado:** `01_estrutura.sql` (índices)
- **Requisito relacionado:** Seção 8 (lista fechada de 19 índices)
- **Descrição:** A especificação fixa exatamente 19 índices e proíbe indexar todas as FKs. Ficam sem índice de apoio: demanda.frete_selecionado_id (fk_demanda_frete_selecionado); demanda.solicitacao_frete_id (fk_demanda_solicitacao_frete); pedido.endereco_destino_id (fk_pedido_endereco); solicitacao_frete.destino_id (fk_solicitacao_destino); solicitacao_frete.origem_id (fk_solicitacao_origem). O entregue **está conforme** a especificação.
- **Pré-condições:** Base descartável com volume sintético (ver Fase E).
- **Passos para reprodução:** `EXPLAIN (ANALYZE)` de DELETE em `endereco` sem filhos, com e sem índices temporários na cópia descartável.
- **Consulta/comando:** `BEGIN; EXPLAIN (ANALYZE) DELETE FROM endereco WHERE id=...; ROLLBACK;`
- **Resultado esperado:** Sem critério de desempenho definido.
- **Resultado obtido:** Sem índices: Trigger for constraint fk_pedido_endereco: time=18.185 calls=1; Trigger for constraint fk_solicitacao_origem: time=12.366 calls=1; Trigger for constraint fk_solicitacao_destino: time=11.589 calls=1. Com índices temporários: Trigger for constraint fk_pedido_endereco: time=0.692 calls=1; Trigger for constraint fk_solicitacao_origem: time=0.330 calls=1; Trigger for constraint fk_solicitacao_destino: time=0.150 calls=1.
- **Evidências:** `evidencias/fase_e_desempenho.json`.
- **Impacto:** Em volume acadêmico é irrelevante; com centenas de milhares de linhas, a verificação de FK na exclusão do pai varre as tabelas filhas.
- **Severidade:** Informativa
- **Possível causa:** Consequência direta da lista fechada de índices da especificação.
- **Equipe possivelmente responsável:** Especificação (não é falha do grupo).
- **Recomendação:** Avaliar na próxima versão da especificação; não alterar o entregue.

## F-006 — `05_testes_aceitacao.sql` deixa resíduos na base de demonstração

- **Componente afetado:** `05_testes_aceitacao.sql`
- **Requisito relacionado:** Documentação
- **Descrição:** O verificador confirma COMMIT/SAVEPOINT de forma real: deixa os perfis `TESTE_COMMIT` e `TESTE_SAVEPOINT` e altera o telefone da compradora. O README documenta isso e exige cluster novo para repetir.
- **Pré-condições:** Após 03.
- **Passos para reprodução:** Contar perfis e ler o telefone depois do 05.
- **Consulta/comando:** `SELECT count(*) FROM perfil;`
- **Resultado esperado:** Resíduos conforme o README.
- **Resultado obtido:** perfis=5 (3 + 2 de teste); telefone=62911110044.
- **Evidências:** `evidencias/fase_a_resultado.json`.
- **Impacto:** Nenhum se usado em cluster descartável, como exigido.
- **Severidade:** Informativa
- **Possível causa:** Desenho do teste (necessário para provar COMMIT).
- **Equipe possivelmente responsável:** —
- **Recomendação:** Manter; opcionalmente oferecer limpeza em modo de teste.

## F-007 — Lacunas de regras de negócio da especificação aceitam dados semanticamente estranhos

- **Componente afetado:** Especificação (§4, §6, §7)
- **Requisito relacionado:** Seções 6 e 7 (contrato explícito)
- **Descrição:** Confirmado por casos da Fase C: o banco aceita frete negativo, avaliação média e raio fora de faixa, latitude/longitude fora de faixa geográfica, status livre, vários endereços principais, fornecedor sem perfil, origem igual ao destino, valor_total divergente de quantidade × valor_unitário e pedido que não baixa saldo.
- **Pré-condições:** Massa 03.
- **Passos para reprodução:** Casos T-xxx da categoria `sem_regra` e chk correspondentes.
- **Consulta/comando:** `ver `evidencias/fase_c_resultados.csv``
- **Resultado esperado:** Aceitação (a especificação veda CHECKs/triggers extras).
- **Resultado obtido:** Aceitos, como especificado.
- **Evidências:** `evidencias/fase_c_resultados.csv`.
- **Impacto:** Risco potencial: a aplicação deverá validar essas regras.
- **Severidade:** Informativa
- **Possível causa:** Decisão explícita da especificação ("não criar constraints que mudem o comportamento aqui solicitado").
- **Equipe possivelmente responsável:** Especificação / equipes de aplicação.
- **Recomendação:** Registrar como requisitos de validação da aplicação ou de uma versão futura do modelo.

## Registro de ajustes nos próprios testes da QA (transparência)

Durante a construção da bateria, defeitos **dos testes desta equipe** (não do banco avaliado) foram encontrados e corrigidos antes do resultado final; nenhum teste foi relaxado para aceitar comportamento do banco:

- Oráculo (Fase B): a primeira execução reportou divergência na carga de perfis porque o texto esperado usava `t` em vez de `true` (concatenação de booleano). Os dados estavam corretos.
- Fase C: a primeira execução reprovou 11 casos — 10 por usar `power()` em ponto flutuante para o valor máximo de `numeric(18,4)`, e 1 por esperar 22001 para um CNPJ com espaço final (o PostgreSQL trunca espaços finais ao atribuir a `varchar(n)`, resultando em 23505). Corrigidos e reexecutados.
- Fase D: R-04 falhou por falta da extensão `amcheck` (instalada na base descartável depois das comparações); B-03/B-04 divergiam só pelo token aleatório `\restrict` do `pg_dump` 16.15 (normalizado).
- Fase F: a primeira tentativa falhou por permissão do diretório de saída (root).
