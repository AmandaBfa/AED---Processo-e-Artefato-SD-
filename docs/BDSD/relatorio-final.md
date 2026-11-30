# Relatório técnico final — Avaliação de QA do banco de dados do Portal B2B

**Projeto avaliado:** `zzMaverick/BDSD` (contrato DR-BD-002 v1.0) · **Commit:** `c07e0e30fe1d` (2026-11-30 13:19:27 -0300; "feat: adicionado scripts de geração do banco") · **Data da avaliação:** 2026-11-30 · **Responsável:** equipe de Testes e Qualidade

## 1. Resumo executivo

- **Parecer: Aprovado com ressalvas** para o escopo entregue pela equipe de Banco de Dados — o modelo relacional único `portal_b2b` (13 tabelas, 107 colunas) — e **sem aprovar a arquitetura distribuída de nove bancos** (CA-050).
- **Conformidade:** 49 de 50 critérios atendidos (**98.0%**); 1 não atendido (**CA-050, crítico**); 0 não validado. Os resultados reproduzem os declarados pelo grupo (49/50).
- **Testes:** 408 casos cadastrados, 6 não aplicáveis, 401 executados com resultado conclusivo: **398 aprovados, 3 reprovados**, 1 bloqueado (instalação em PostgreSQL 17.6 indisponível). Cobertura de execução 99.75%; taxa de aprovação 99.25% (não é a conformidade do projeto).
- **Não foi encontrada nenhuma falha de integridade, consistência, atomicidade ou durabilidade** no código SQL entregue. As 7 ocorrências registradas são: 1 requisito não atendido já declarado (F-001, Alta), 2 inconsistências documentais (F-002 e F-003, Baixas) e 4 observações Informativas.
- **Ressalva principal de validação:** os testes foram executados em PostgreSQL nativo **16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)**, não na versão-alvo 17.6 (binários indisponíveis; instalar software não foi autorizado).

## 2. Objetivo e escopo da avaliação

Avaliar de forma crítica, técnica e imparcial o trabalho da equipe de Banco de Dados: se o banco atende aos requisitos de `Requisitos_Originais.md`, preserva a integridade dos dados e é reproduzível a partir da documentação. **Dentro do escopo:** scripts SQL 00–05, executor 06, README, evidências e a especificação. **Fora do escopo** (conforme seção 2 da especificação): telas, backend, login, Kafka, matching, leilão, comissão, pagamentos. Itens do roteiro de QA sem contrapartida no entregável foram marcados como NÃO APLICÁVEIS com justificativa (plano, suíte N).

Nenhum arquivo do repositório avaliado foi modificado (`evidencias/integridade_repositorio.txt`). Todos os testes que escrevem dados rodaram em clusters PostgreSQL novos e descartáveis, com dados fictícios.

## 3. Arquivos e componentes analisados

Repositório clonado em modo somente leitura (commit único, autor `joaopedrolima`).

| Arquivo | Papel | Tamanho (bytes) |
| --- | --- | ---: |
| `00_criar_banco.sql` | script SQL | 169 |
| `01_estrutura.sql` | script SQL | 11182 |
| `02_carga_perfis.sql` | script SQL | 275 |
| `03_dados_demonstracao.sql` | script SQL | 4135 |
| `04_consultas_validacao.sql` | script SQL | 2947 |
| `05_testes_aceitacao.sql` | script SQL | 40241 |
| `06_executar_testes.py` | executor | 9822 |
| `README.md` | documentação/evidência | 10510 |
| `RESULTADO_VALIDACAO.md` | documentação/evidência | 6356 |
| `Requisitos_Originais.md` | especificação | 48044 |
| `SHA256SUMS.txt` | documentação/evidência | 1742 |
| `evidencias/AMBIENTE_VALIDACAO.md` | documentação/evidência | 2709 |
| `evidencias/adaptador_uid_ambiente.c` | documentação/evidência | 689 |
| `evidencias/execucao.log` | documentação/evidência | 42834 |
| `evidencias/matriz_aceitacao.csv` | documentação/evidência | 5910 |
| `evidencias/resultado.json` | documentação/evidência | 2060 |
| `evidencias/resultados_sql.csv` | documentação/evidência | 4816 |
| `evidencias/servidor.log` | documentação/evidência | 2632 |
| `evidencias/tentativa_01_execucao.log` | documentação/evidência | 33676 |
| `evidencias/tentativa_01_falha.txt` | documentação/evidência | 113 |

## 4. SGBD e tecnologias utilizadas

- **Alvo do projeto:** PostgreSQL 17.6, banco `portal_b2b`, schema `public`; SQL puro, `psql`, Python (biblioteca padrão) no executor.
- **Usado por esta equipe:** PostgreSQL **16.15 (Ubuntu 16.15-0ubuntu0.24.04.1)** (pacote Ubuntu 24.04). Os scripts não usam recurso exclusivo da 17; `gen_random_uuid()` é nativo desde a 13 (confirmado: sem `pgcrypto`).

## 5. Ambiente utilizado para os testes

Contêiner Linux na nuvem da Anthropic, Python 3.13, `psql`/`initdb`/`pg_ctl`/`pgbench`/`pg_dump`/`pg_amcheck` da 16.15. Cada fase cria um **cluster novo** em `/tmp/qa_pg/<fase>`, executado pelo usuário de sistema `postgres` (nunca root), escutando só em `127.0.0.1`, autenticação `trust` local, UTF-8, sessões em UTC. Sem instalação de pacotes e sem bancos compartilhados (a rede foi usada apenas para clonar o repositório avaliado). Os clusters são destruídos ao fim de cada fase.

## 6. Avaliação da arquitetura e da modelagem

- **Correspondência com a especificação:** o oráculo independente, derivado das tabelas Markdown das seções 4–8, confirmou **sem divergência** 13 tabelas, 107 colunas (nome, ordem, tipo, nulidade, padrão), 13 PKs UUID, 5 unicidades, 25 FKs nomeadas (NO ACTION, não diferíveis), 4 CHECKs e 19 índices explícitos; **nenhum** trigger, função, view, sequência, enum ou extensão não solicitados; carga de perfis exata (seção 9.1).
- **Integridade:** todas as 25 FKs rejeitam pai inexistente (23503); DELETE e UPDATE de id de pai referenciado são bloqueados; todas as colunas NOT NULL rejeitam NULL explícito (inclusive as com DEFAULT); varreduras de órfãos deram 0 após testes concorrentes e recuperação.
- **Decisões de modelagem observadas:** modelo relacional único com ciclo `demanda`↔`solicitacao_frete`/`cotacao_frete` resolvido por `ALTER TABLE` posterior; campos de resultado em `demanda` e totais em `pedido` são informados pela aplicação (desnormalização explícita da especificação, não tratada como falha). Riscos potenciais (hipóteses, não defeitos): fornecedor sem perfil FORNECEDOR, produto do pedido diferente do da negociação, cotação selecionada de outra solicitação, total ≠ quantidade × unitário — todos aceitos **por desenho** (§6 e §7 vedam triggers/constraints extras); ver F-007.
- **Arquitetura distribuída:** não implementada (F-001/CA-050), como a própria especificação registra.

## 7. Metodologia aplicada

Caixa-branca (leitura dos scripts e do catálogo), caixa-preta (comportamento via `psql`), caixa-cinza (conhecimento da modelagem para os casos), testes positivos e negativos, valores-limite, concorrência com sessões `psql` independentes, recuperação por parada imediata, backup/restauração, regressão (reexecução completa pelo orquestrador) e análise estática rotulada como tal. **Regra aplicada:** nenhum teste foi aprovado só por ausência de erro — cada caso compara SQLSTATE ou condição observada; a aceitação indevida de uma operação inválida reprova o caso.

## 8. Requisitos identificados

| Requisito | Descrição | Critérios | Atendidos | Não atendidos |
| --- | --- | ---: | ---: | ---: |
| RF-001 | Contrato das 13 tabelas, chaves e índices | 14 | 14 | 0 |
| RF-002 | Tipos, precisão, datas e padrões | 5 | 5 | 0 |
| RF-003 | Transações e persistência | 4 | 4 | 0 |
| RF-004 | Consultas de relacionamento | 3 | 3 | 0 |
| RN-001 | Unicidades | 5 | 5 | 0 |
| RN-002 | FKs e exclusão de pai | 9 | 9 | 0 |
| RN-003 | Nulidade | 2 | 2 | 0 |
| RN-004 | CHECKs | 6 | 6 | 0 |
| RNF-001 | Criação e carga em PostgreSQL nativo | 1 | 1 | 0 |
| RNF-002 | Nove bancos com isolamento | 1 | 0 | 1 |

Lacunas de definição registradas (não transformadas em requisito): unidade de `raio_atendimento`, faixa de `avaliacao_media`, domínio dos campos de status, relação entre cotação selecionada e solicitação, regras de coerência entre produtos/participantes. Nenhum critério de aprovação (nota mínima) é definido no projeto.

## 9. Plano de testes

Detalhado em `plano-de-testes.md` (408 casos em 6 suítes + não aplicáveis). Resumo por suíte: A: 55 aprovado; B: 8 aprovado, 1 reprovado; C: 305 aprovado; D: 19 aprovado; F: 1 bloqueado, 2 aprovado; G: 9 aprovado, 2 reprovado; N: 6 não aplicável.

## 10. Resultados dos testes

- **Reprodução do grupo (Suíte A):** instalação 00→01→02→03 conforme o README, 04 sem erro, 05 com **47/47** critérios; contagens do catálogo `13|107|13|5|25|4|37` (tabelas|colunas|PK|UQ|FK|CK|índices). Os resultados são idênticos aos de `evidencias/resultados_sql.csv` do grupo (G-D06). Persistência após `pg_ctl stop`/`start`: estado antes = depois, com reinício real do servidor. A reexecução de 00, 01 e 02 falha **sem alterar nada** (não idempotente, como documentado). A instalação 01 é **atômica**: com uma tabela conflitante, nenhuma tabela parcial permanece, com e sem `ON_ERROR_STOP`.
- **Oráculo independente (B):** contrato conforme. O único reprovado é B-ORC-09 (nove bancos), que corresponde a CA-050.
- **Adicionais (C):** 305 de 305 aprovados (25 FKs, todos os NOT NULL e anuláveis, estouros de VARCHAR/NUMERIC/INT, entradas inválidas, valores-limite dos CHECKs, unicidade sem normalização, ausência de automatismos, Q-001..Q-003 em cenários extras).
- **Concorrência, recuperação e backup (D):** 19/19 aprovados. Segunda inserção do mesmo `perfil.nome` espera a primeira e falha com 23505 (A rc=0; B rc=3 sqlstate=23505 espera=2.01s); sem leitura suja; deadlock cruzado detectado (40P01) com uma transação concluindo; filho inserido durante exclusão do pai falha com 23503 sem órfãos; `pgbench` 16 clientes: transações=64755; empresas=64755; endereços=64755; falhas=0; após parada imediata o servidor recupera sozinho, o confirmado permanece e o não confirmado some (confirmado=1; não confirmado=0; telefone=62900000001); `pg_amcheck` sem corrupção; `pg_dump`/`pg_restore` idênticos em dados e estrutura. **Lost update** com leitura-e-escrita em duas etapas ocorreu (saldo final=80): é comportamento **permitido** por READ COMMITTED e não requisito do projeto (sem baixa de estoque, seção 7); `UPDATE` atômico e `SELECT … FOR UPDATE` evitam o problema.
- **Executor do grupo (F):** o original recusa corretamente versões ≠ 17.6; uma cópia com só a versão-alvo trocada reproduz **49/50**.
- **Estático/documentação (G):** sem credenciais; `senha_hash` de demonstração é marcador não utilizável; sem DROP/TRUNCATE/DELETE nos scripts 00–03; BEGIN/COMMIT onde exigido. Reprovados: G-D01 (hashes) e G-D08 (variável não documentada) — F-002 e F-003.
- **Desempenho (informativo, sem limites definidos):** com o volume sintético (20000 empresas, 200000 pedidos, 400000 cotações de frete), Q-002 completa 291 ms e Q-003 completa 319 ms (sem filtro, como entregues); filtradas usam os índices (Q-002 por comprador 1.1 ms; Q-003 por solicitação 6.5 ms). Custo das FKs sem índice de apoio na exclusão de um endereço: Trigger for constraint fk_pedido_endereco: time=18.185 calls=1; Trigger for constraint fk_solicitacao_origem: time=12.366 calls=1; Trigger for constraint fk_solicitacao_destino: time=11.589 calls=1 vs. com índices ilustrativos: Trigger for constraint fk_pedido_endereco: time=0.692 calls=1; Trigger for constraint fk_solicitacao_origem: time=0.330 calls=1; Trigger for constraint fk_solicitacao_destino: time=0.150 calls=1.

### 10.1 Evidência complementar de integração com Logística (30/11/2026)

A equipe de Logística reportou **20 testes de integração aprovados** depois de aplicar o `01_estrutura.sql` do BDSD ao seu banco local, preservando os schemas `logistica` e `transportadoras` e suas migrações. O resultado cobre os serviços de Logística e foi registrado pelo próprio grupo. A equipe de QA ainda precisa reproduzi-lo. [Registro de Logística (L20)](https://github.com/ArrozbR/portal-b2b-logistica-transporte/commit/82a6e8f2b11317fb6c236174d2afd935cc82aaf3)

O SQL do BDSD cria as 13 tabelas de negócio em `public`. Os serviços de Logística dependem dos usuários e schemas do kit, que precisam ser preservados. A ordem proposta para o RDS é provisionar usuários e schemas do kit, aplicar o SQL do BDSD e executar as migrações oficiais de Logística. No commit de Infraestrutura `30c0b30`, o script `aws-migrate-logistica.sh` ainda omite `009_peso_tres_casas.sql` de Logística e `006_peso_tres_casas.sql` de Transportadoras. A ordem e a execução no RDS ficam pendentes de validação. [Script de migração da Infraestrutura](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/blob/30c0b30/scripts/aws-migrate-logistica.sh)

Essa evidência de coexistência mantém o **CA-050 não atendido**. O critério exige nove bancos isolados por domínio, com credenciais próprias. Os indicadores da rodada original registram os testes do banco único.

## 11. Matriz de rastreabilidade

Em `matriz-de-rastreabilidade.md` (50 critérios × componente × casos × evidência × status).

## 12. Falhas identificadas e respectivas evidências

| ID | Título | Severidade |
| --- | --- | --- |
| F-001 | CA-050 / RNF-002 — isolamento em nove bancos com credenciais próprias não implementado | Alta |
| F-002 | `SHA256SUMS.txt` não confere para `README.md` e `evidencias/matriz_aceitacao.csv` | Baixa |
| F-003 | Executor entregue possui desvio não documentado (variável que desativa a guarda de root) e a evidência foi gerada com adaptador de UID | Baixa |
| F-004 | Scripts 01/02/03 dependem de `ON_ERROR_STOP` externo; sem ele o `psql` encerra com código 0 mesmo após erro | Informativa |
| F-005 | Cinco FKs sem índice de apoio na coluna filha | Informativa |
| F-006 | `05_testes_aceitacao.sql` deixa resíduos na base de demonstração | Informativa |
| F-007 | Lacunas de regras de negócio da especificação aceitam dados semanticamente estranhos | Informativa |

Detalhes completos em `registro-de-falhas.md`. Não houve falha Crítica nem Média.

## 13. Indicadores de qualidade e conformidade

| Indicador | Valor |
| --- | ---: |
| Requisitos atendidos | 49/50 = 98.0% |
| Requisitos não atendidos | 1/50 = 2.0% (CA-050) |
| Requisitos não validados | 0/50 = 0.0% |
| Cobertura de execução | 401/402 = 99.75% |
| Taxa de aprovação dos testes executados | 398/401 = 99.25% |
| Sensibilidade: se CA-049 exigir PostgreSQL 17.6 | conformidade 96.0%; não validados 2.0% |

Os testes reprovados não indicam defeito do banco: representam o requisito não atendido e duas inconsistências documentais.

## 14. Limitações da avaliação

1. **Versão:** PostgreSQL 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1), não 17.6. A evidência do grupo em 17.6 foi verificada quanto à coerência (hashes dos SQL/executor conferem; resultados idênticos aos reproduzidos), mas **não reproduzida** na versão-alvo; foi gerada com um adaptador de UID (F-003).
2. A parada "abrupta" é `pg_ctl stop -m immediate` (equivale a pane do processo), não queda de energia nem falha de disco.
3. Concorrência, recuperação, backup e desempenho são complementares: a especificação não os exige nem fixa limites. As medições usam volume sintético, contêiner compartilhado e cache quente.
4. A rodada original cobriu o banco isolado. O teste de integração publicado por Logística complementa a avaliação na seção 10.1. Tratamento de erros de conexão da aplicação e SQL Injection ficaram fora da rodada original.
5. O oráculo depende da extração fiel das tabelas Markdown (validada por contagens 13/107/25/4/19).
6. Defeitos dos próprios testes da QA corrigidos durante o trabalho estão listados no final do registro de falhas.

## 15. Recomendações de correção

1. **F-001:** abrir nova versão da especificação com os contratos entre domínios (projeções, validações, eventos) antes de implementar os nove bancos; não simular a distribuição.
2. **F-002:** regenerar `SHA256SUMS.txt` ao final do trabalho e esclarecer que o CSV versionado foi enriquecido.
3. **F-003:** documentar ou remover `B2B_NAMESPACE_TEST_ADAPTER`; repetir a validação em PostgreSQL 17.6 padrão e anexar o log.
4. **F-004** (opcional): `\set ON_ERROR_STOP on` nos arquivos 01–03, ponderando a compatibilidade com o pgAdmin.
5. **F-005/F-007:** registrar nas próximas versões da especificação os índices de FKs de exclusão frequente e as validações de negócio que hoje ficam para a aplicação.
6. Para a equipe de aplicação: usar `UPDATE … SET saldo = saldo − n` ou `SELECT … FOR UPDATE` ao baixar estoque (lost update é permitido pelo isolamento padrão).

## 16. Testes que deverão ser repetidos após as correções

- B-ORC-09 / CA-050 (e todo o plano B–D) após a nova especificação de distribuição.
- G-D01, G-D02 e G-D08 após regenerar hashes e atualizar o README.
- F-00: instalação e execução do executor **original** em PostgreSQL 17.6 não-root.
- Reproduzir a integração de Logística em PostgreSQL 17.6 isolado. Preservar usuários e schemas do kit, aplicar o DDL do BDSD e as migrações de Logística e Transportadoras, executar os 20 casos e anexar os resultados. Validar a mesma ordem no RDS de testes quando o script incluir as duas migrações pendentes.
- Regressão completa: `scripts/00_executar_tudo.sh`.

## 17. Parecer técnico final

**Aprovado com ressalvas.**

**Justificativa.** O banco relacional único entregue (DR-BD-002 v1.0) atende ao contrato: 49/50 critérios comprovados por reprodução independente, oráculo derivado da especificação, 305 casos adicionais e complementos de concorrência, recuperação e backup, sem falha de integridade, consistência, atomicidade ou durabilidade identificada (segurança avaliada apenas por análise estática: o projeto não especifica papéis nem permissões). As ressalvas: (1) **CA-050, critério crítico, não atendido** — pendência já declarada pelo grupo e pela especificação, dependente de nova especificação entre equipes; **este parecer não aprova a arquitetura distribuída**; (2) validação feita em PostgreSQL 16.15 (Ubuntu 16.15-0ubuntu0.24.04.1), não 17.6; (3) inconsistências documentais de baixa severidade (F-002, F-003).

**Condição da classificação.** O projeto não define regra oficial de aprovação (nota mínima, nem se um critério crítico não atendido é impeditivo). A classificação "com ressalvas" é julgamento desta equipe, motivado por CA-050 depender de decisões fora da responsabilidade da equipe de Banco de Dados. Se os responsáveis do projeto determinarem que qualquer critério crítico não atendido é impeditivo, o parecer passa a **Reprovado** para o conjunto, sem alterar nenhuma conclusão técnica acima.
