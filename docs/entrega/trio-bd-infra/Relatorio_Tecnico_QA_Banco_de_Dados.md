# Relatório Técnico de QA — Banco de Dados

<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião · Sistema: Portal B2B Distribuído</p>

| Item | Valor |
|---|---|
| Elemento testado | Banco de Dados do Portal B2B (repositório `zzMaverick/BDSD`) |
| Equipe de QA responsável | Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva e Matheus Silva Pains |
| Período | 30/11/2026 a 16/12/2026 |
| Versões avaliadas | BDSD `c07e0e3` (30/11), `ee0e2e0` (09/12), `8648809` (10/12), `23bbfac` (11 a 14/12) e `6a12674` (15 e 16/12); kit da Infraestrutura nas versões correspondentes |
| Repositório de QA | <https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-> |

## 1. Resumo e parecer

**Parecer: aprovado com ressalvas.**

- O banco cumpre o contrato especificado. Na avaliação inicial, 49 de 50 critérios foram atendidos, e o único que faltava, o isolamento entre serviços (CA-050), foi corrigido em 10/12.
- De 10 a 16/12, o banco foi recriado do zero a cada rodada, na mesma ordem do deploy da AWS, sem nenhum erro. Nas 20 tentativas de acesso feitas a cada rodada, com o login de cada serviço, todas tiveram o resultado esperado.
- **Ressalvas:**
    1. Cinco tabelas provisórias dos schemas `mercado` e `negociacao` guardam cópias de dados que já existem em `public`.
    2. Há um índice único repetido na tabela `usuarios.tenant_member`.
    3. Os testes foram feitos em cópias do banco recriadas pelos scripts. O QA não teve acesso ao RDS da AWS.

## 2. Objetivo e escopo

**Objetivo:** verificar se o banco atende aos requisitos, se preserva a integridade dos dados, se pode ser reproduzido a partir dos scripts entregues e se cada serviço só acessa o que lhe cabe.

**Dentro do escopo:**

- Scripts `00` a `05` e o executor `06` do BDSD.
- As migrations `001` a `026`.
- Os scripts de papéis e permissões do kit da Infraestrutura (`00_criar_roles.sql` e `01_roles_e_permissoes.sql`).
- A documentação e as evidências do grupo.

**Fora do escopo:**

- Telas, regras de negócio dos serviços, mensageria e o banco real da AWS (RDS), ao qual o QA não teve acesso.

## 3. Linha do tempo do trabalho

| Data | O que foi feito | Resultado |
|---|---|---|
| 30/11 | Avaliação completa do DR-BD-002 v1.0: 408 casos de teste em 6 suítes | 49 de 50 critérios atendidos. CA-050 não atendido |
| 09/12 | Reteste do CA-050 no critério revisado (v1.1, PR #32) | Ainda não atendido: os 9 serviços podiam ler, criar, alterar e apagar todas as tabelas de `public` |
| 10/12 | Pacote integrado BDSD + Infra, executado pelo Antônio | 376 verificações do banco integrado sem falhas |
| 10/12 | Grupo de BD publica a migration 021 (RLS por serviço). QA reteste | **CA-050 corrigido**: 20 de 20 tentativas corretas |
| 10 a 16/12 | Rodada automática diária: banco recriado do zero e testes de permissão | Sem erros de instalação. 20 de 20 tentativas corretas em cada rodada |
| 14/12 | Inclusão de testes de duplicidade de estrutura | Encontradas 5 tabelas com cópias e 1 índice repetido |

## 4. Metodologia e justificativa das decisões

| Decisão | Justificativa |
|---|---|
| Testar em bancos descartáveis (PostgreSQL em Docker), recriados do zero a cada rodada | O QA não tem acesso ao RDS. Recriar do zero prova que os scripts entregues bastam para montar o banco e não deixa resíduo entre testes |
| Aplicar os scripts **na mesma ordem do deploy da AWS**: papéis da Infra, estrutura e migrations do BDSD, permissões da Infra | Os erros de permissão do CA-050 só aparecem com os scripts das duas equipes juntos. Testar o BDSD sozinho escondia o problema |
| Usar as versões que estavam na `main` no **fim de cada dia** testado | Cada relatório diário precisa refletir o que estava publicado naquele dia, e não uma versão posterior |
| Testar permissões com o **login real de cada serviço**, sempre dentro de `BEGIN … ROLLBACK` | Ler só o catálogo de permissões não prova o comportamento. Com o rollback, nada é gravado |
| Comparar as permissões efetivas com a **matriz aprovada pelo grupo** (issue #25) | Assim o critério de aprovado ou reprovado é do próprio grupo, e não uma opinião do QA |
| Oráculo independente na avaliação de 30/11, montado a partir das tabelas da especificação | Os testes do próprio grupo foram escritos junto com o código. Um oráculo derivado da especificação evita confirmar os mesmos erros |
| Nenhum teste é aprovado só por não dar erro | Cada caso compara o código de erro (SQLSTATE) ou a condição esperada. Aceitar uma operação inválida reprova o caso |
| Incluir testes de duplicidade de estrutura em 14/12 | O QA percebeu uma **lacuna de cobertura**: testava instalação e permissões, mas não se o mesmo dado estava guardado em dois lugares |

## 5. Resultados

### 5.1 Avaliação completa de 30/11 (DR-BD-002 v1.0)

| Indicador | Valor |
|---|---|
| Critérios atendidos | 49 de 50 (98,0%) |
| Casos de teste executados | 401, com 398 aprovados, 3 reprovados e 1 bloqueado |
| Integridade, consistência, atomicidade e durabilidade | Nenhuma falha encontrada |
| Concorrência, recuperação após queda e backup/restauração | 19 de 19 aprovados |
| Casos adicionais (chaves estrangeiras, nulos, limites, CHECKs) | 305 de 305 aprovados |

Os 3 reprovados correspondem ao CA-050 e a duas inconsistências de documentação (F-002 e F-003).

### 5.2 Rodadas diárias (10 a 16/12)

| Verificação | 10/12 | 11 a 13/12 | 14/12 | 15/12 | 16/12 |
|---|---|---|---|---|---|
| Banco recriado sem erro, na ordem da AWS | Passou (29 scripts) | Passou | Passou (30) | Passou | Passou (31) |
| CA-050: tentativas de acesso com o login de cada serviço | 20 de 20 | 20 de 20 | 20 de 20 | 20 de 20 | 20 de 20 |
| Permissões em `public` dentro da matriz aprovada | Passou | Passou | Passou | Passou | Passou |
| RLS das tabelas compartilhadas nas migrations | Passou | Passou | Passou | Passou | Passou |
| Migrations sem lacuna nem número repetido | Passou | Passou | Passou | Passou | Passou |
| Tabelas que copiam dados de outro schema | — | — | Atenção (5) | Atenção (5) | Atenção (5) |
| Índices iguais na mesma tabela | — | — | Atenção (1) | Atenção (1) | Atenção (1) |
| Banco da AWS respondendo (pela saúde pública) | Passou | Sem teste | Passou | Passou | Passou |

Os dias 11 a 13/12 não tiveram teste válido da AWS. A rodada automática usou o endereço antigo da AWS, que a Infraestrutura passou a recusar em 10/12. O erro foi da rodada automática do QA, não dos grupos. Os testes do banco desses dias foram refeitos em 14/12, com as versões que estavam publicadas em cada dia.

## 6. Falhas e situação

| ID | Descrição | Severidade | Situação |
|---|---|---|---|
| F-001 | CA-050: os 9 serviços podiam ler, criar, alterar e apagar todas as tabelas compartilhadas | Alta | **Corrigida em 10/12** (migration 021, RLS por serviço) |
| F-002 | `SHA256SUMS.txt` não confere para dois arquivos de documentação | Baixa | Não retestada |
| F-003 | Executor com variável não documentada que desliga a proteção contra rodar como root | Baixa | Não retestada |
| F-004 a F-007 | Observações: dependência de `ON_ERROR_STOP`, FKs sem índice, resíduos de teste, regras de negócio deixadas à aplicação | Informativa | Registradas |
| D-01 | Cinco tabelas provisórias com cópia de dados: `mercado.produto`, `mercado.oferta`, `mercado.demanda`, `negociacao.negociacao` e `negociacao.oferta_leilao` | Média | **Aberta.** O próprio grupo registrou essas tabelas como provisórias (migrations 011 e 014, issues #12 e #13) |
| D-02 | Índices únicos iguais em `usuarios.tenant_member` (`ak_tenant_member_id_tenant_id` e `uq_tenant_member_id_tenant_id`) | Baixa | Aberta |

**Sobre o D-01:** se uma cópia não for atualizada, cada serviço pode mostrar uma informação diferente. Nos testes de 14 a 16/12, os preços e quantidades das ofertas e as 23 negociações estavam iguais nos dois lados. Duas demandas ativas apareciam no Mercado com unidade diferente: "2 potes" aparecia como 2 toneladas. A causa provável são 5 produtos cadastrados com unidade fora do padrão (registrado no relatório de Fornecimento e Produtos).

Os registros detalhados estão em `docs/BDSD/registro-de-falhas.md`.

## 7. Limitações

1. **RDS:** o QA não teve acesso ao banco real da AWS. Todos os testes foram feitos em cópias recriadas pelos mesmos scripts. A Infraestrutura pode conferir o RDS com a consulta `docs/BDSD/reteste-ca050-v1.1/consulta-permissoes.sql`, que só lê o catálogo.
2. **Versão:** a avaliação de 30/11 rodou em PostgreSQL 16.15. As de 09/12 em diante rodaram em PostgreSQL 17, a mesma versão principal do RDS (17.6).
3. **Unicidade:** tabelas como `pedido`, `cotacao_frete` e `produto` aceitam linhas repetidas com outro id. Isso **segue o requisito**, que pede exatamente 5 regras de unicidade. A proteção fica a cargo dos serviços.
4. **Scripts de aceitação do BDSD** (`05` e `06`) não entraram na rodada diária. Eles foram executados nas avaliações de 30/11 e 10/12.

## 8. Recomendações

1. Remover as tabelas provisórias (D-01) quando os serviços de Mercado e Negociação passarem a usar `public`, como o próprio grupo previu.
2. Remover um dos dois índices iguais (D-02).
3. Avaliar com os grupos se pedido, frete e nome de produto devem ter trava de unicidade. Isso exige mudar o requisito antes. Em `pedido`, um leilão pode gerar mais de um pedido para a mesma negociação.
4. Rodar no RDS a consulta de permissões e comparar com o resultado deste relatório.

## 9. Como reproduzir

Os testes do banco rodam **sem a AWS**: basta Docker e Python 3.9 ou mais novo.

```sh
git clone https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-
cd AED---Processo-e-Artefato-SD-/qa-diario
python3 -m venv .venv && .venv/bin/pip install httpx playwright markdown

# Recria o banco do zero com o BDSD e o kit da Infra que estavam na main no fim do dia
# e roda instalação, CA-050, matriz de permissões, cópias entre schemas e índices
.venv/bin/python testes_infra_bd.py 2026-12-16 --so-banco
# Resultado: dados-brutos/2026-12-16/infra-bd.json e dados-brutos/2026-12-16/banco/
```

| O que reproduzir | Onde está |
|---|---|
| Rodada diária do banco (recriação, CA-050, permissões, duplicidade) | `qa-diario/testes_infra_bd.py` e `qa-diario/banco/` |
| Reteste do CA-050 de 09/12 | `docs/BDSD/reteste-ca050-v1.1/` (README com os comandos) |
| Avaliação completa de 30/11 (408 casos) | `docs/BDSD/testes-banco-de-dados.zip` |
| Pacote integrado de 10/12 | `qa-validacao/` e `docs/qa-bdsd-infra/2026-12-10/` |

Para simular uma falha e ver o teste pegá-la, basta comentar a linha de RLS de uma tabela na migration 021 e rodar de novo: as tentativas indevidas passam a ser aceitas e o CA-050 falha.

## 10. Evidências

| Evidência | Caminho no repositório de QA |
|---|---|
| Relatório da avaliação de 30/11 | `docs/BDSD/relatorio-final.md` |
| Plano de testes e matriz de rastreabilidade | `docs/BDSD/plano-de-testes.md` e `docs/BDSD/matriz-de-rastreabilidade.md` |
| Registro de falhas | `docs/BDSD/registro-de-falhas.md` |
| Reteste do CA-050 (09/12) | `docs/BDSD/reteste-ca050-v1.1/` |
| Pacote integrado de 10/12 | `docs/qa-bdsd-infra/2026-12-10/` |
| Logs de cada rodada diária (aplicação dos scripts, tentativas, matriz, duplicidade) | `relatorios-diarios/<dia>/evidencias/banco/` |
| Relatório diário do grupo de BD | `relatorios-diarios/<dia>/grupos/banco-de-dados-<dia>.pdf` |
| Evolução de 10 a 16/12 | `relatorios-diarios/evolucao-desde-2026-12-10.pdf` |

## 11. Quem fez o quê

| Parte do trabalho | Quem fez |
|---|---|
| Avaliação de 30/11, reteste do CA-050 de 09/12, rodada automática diária, testes de duplicidade e relatórios diários | Scripts criados e executados pelo Claude (agente de IA), a pedido do trio |
| Pacote integrado BDSD + Infra de 10/12 (executor `qa-validacao/`) | Antônio Calixto da Silva |
| Acompanhamento do grupo de BD, decisões e revisão dos resultados | Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva e Matheus Silva Pains |
