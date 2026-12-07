## Introdução

Este relatório apresenta o parecer final da dupla 02 do grupo de Testes sobre quatro microsserviços do portal B2B desenvolvido na disciplina de Sistemas Distribuídos: Mercado, Negociação e Leilão, Pedidos e Compra e Demanda. Os três primeiros vivem no mesmo repositório, mantido por Brunno Alexcson, Caio Almeida Oliveira e Daniel Junio. O quarto pertence ao grupo coordenado por Lucca Stuart.

O trabalho de QA começou em 30 de novembro de 2026 e passou por várias rodadas de reteste, acompanhando cada commit relevante dos grupos avaliados. Esta é a rodada final, de 7 de dezembro de 2026, e o parecer vale para o commit `bbd89efcd5182e665d7ba35be18ab2fff5b1b6cb` (Mercado, Negociação e Pedidos) e para o commit `f1586a2204202ee37528547f7c6b2a950ae3a384` (Compra e Demanda). Os resultados das rodadas anteriores aparecem só como histórico, e os números desta rodada vêm de execuções registradas em `evidencias/`. Os números de rodadas anteriores trazem a data e o commit, e foram tirados dos relatórios por microsserviço.

O relatório descreve a metodologia e o ambiente, apresenta os resultados por módulo, consolida a conformidade com o teste de hipótese, classifica os achados e termina com limitações, riscos, recomendações e o parecer.

## Metodologia

### Critério de conformidade

A conformidade de um módulo é a razão entre os critérios de aceitação atendidos e o total de critérios da especificação, multiplicada por 100. Um critério parcial conta como não atendido. Um critério só conta como atendido quando todos os testes ligados a ele passaram no commit avaliado.

Para comparar a conformidade com a meta de 85%, a dupla usou o limite inferior unilateral de Clopper-Pearson com 95% de confiança (CLOPPER; PEARSON, 1934). A hipótese nula (H0) é que a conformidade real é menor que 85%, a alternativa (H1) é que ela é de 85% ou mais, e o nível de significância é de 5%. H0 é rejeitada quando o limite inferior atinge ou passa de 85%. O cálculo foi refeito nesta rodada por bisseção da distribuição binomial, num script avulso que a dupla não arquivou, e os valores dos módulos com todos os critérios atendidos coincidem com os das rodadas anteriores (95,0% para 59 de 59 e 92,6% para 39 de 39).

### Origem das evidências

Os testes se dividem em três grupos. O primeiro são as suítes do próprio repositório de cada grupo, que a dupla apenas executa. Elas foram escritas junto com o código, e por isso a dupla não as trata como evidência independente. O segundo grupo são os testes independentes da dupla, em `tests-qa/`, que cobrem contratos entre serviços, o deploy, o banco, a concorrência e a autenticação. O terceiro é o fluxo real em Docker, executado a partir do `compose.demo.yml` de cada serviço.

Há uma exceção: os critérios RNF-01 e RNF-05 de Compra e Demanda, que a especificação liga a um auxiliar de teste e à leitura de código, foram ligados a testes da dupla (`test_erro_vem_em_rfc7807` e `test_timeouts_da_prontidao`). Nenhum código-fonte, Dockerfile ou teste original foi alterado. O código foi extraído com `git archive` do commit exato, em pasta nova, e todas as saídas foram arquivadas em `evidencias/2026-12-07-*`.

### Rastreabilidade

Para Mercado, Negociação e Pedidos, a matriz liga cada critério de aceitação (CA) de `docs/<serviço>/requisitos.md` aos testes que o citam e ao resultado do junit. Para Compra e Demanda, a matriz parte da tabela de critérios da ESP-01 e confere se cada teste citado existe e passou. Em ambos os casos, o que não tem teste ou só foi pulado fica como não comprovado, e o que a dupla não rodou fica como não executado, com o motivo.

## Ambiente e versões testadas

Os repositórios avaliados são o de Mercado, Negociação e Pedidos (BRUNNOALEXCSON, 2026) e o de Compra e Demanda (LUCCASTUART, 2026); os artefatos de QA ficam no repositório do grupo de Testes (AMANDABFA, 2026).

Tabela 1 resume os componentes usados.

::c Tabela 1 - Ambiente da rodada de 7 de dezembro de 2026

| Item | Valor |
|---|---|
| Sistema | Windows 11, notebook da dupla |
| Python | 3.12.10 |
| PostgreSQL | 17.6, binários nativos |
| Docker e Compose | 29.1.3 e 2.40.3, em WSL2 (cópia da distribuição Ubuntu) |
| Commit de Mercado, Negociação e Pedidos | `bbd89efcd5182e665d7ba35be18ab2fff5b1b6cb` |
| Commit de Compra e Demanda | `f1586a2204202ee37528547f7c6b2a950ae3a384` |
| Medição de carga | k6, usado nas rodadas anteriores (30/11, 02 e 03/12), não nesta |

Fonte: `evidencias/2026-12-07-ambiente-igor.txt`.

O Docker rodou numa cópia da distribuição Ubuntu, e não no Docker Desktop. A primeira tentativa de fluxo real falhou com `No such container` por causa de metadados corrompidos de containers antigos dessa distribuição. A dupla removeu os containers e o cache de build da própria distribuição de QA e repetiu a rodada uma vez, em sequência. A dupla não usou o parâmetro `--no-cache`, e não há log que prove a reconstrução completa das imagens; esse ponto fica como não confirmado.

Os serviços reais de Identity, Produtos, Fornecimento e Logística não participaram da rodada. O ambiente também não inclui a AWS, onde nenhum tempo foi medido.

## Histórico de rodadas

Tabela 2 mostra os commits avaliados ao longo do trabalho.

::c Tabela 2 - Rodadas de QA por commit

| Data | Módulos | Commit | Resultado resumido |
|---|---|---|---|
| 30/11/2026 | Mercado, Negociação, Pedidos | `e21df5f` | Primeira avaliação completa; E-01, E-02, E-04 a E-08 |
| 30/11/2026 | Pedidos | `e20c75b` | E-01 corrigido |
| 30/11/2026 | Mercado | `f118385` | Sem regressão; risco R-01 (deploy sem testes) |
| 02/12/2026 | Mercado | `3fb68a6` | R-01 corrigido no Mercado |
| 03/12/2026 | Negociação | `9e8c7c9` | Correções de 02/12 (E-02, E-06, E-08 e R-01) confirmadas; E-09 a E-11 medidos desde 30/11; CA-57 e CA-58 não atendidos |
| 07/12/2026 | Mercado, Negociação, Pedidos | `bbd89ef` | Esta rodada; mudança do modelo de dados para tabelas `public` |
| 30/11/2026 | Compra e Demanda | `d0b96c6` e `48a4e63` | API implementada entre as duas; CD-01 a CD-05 |
| 07/12/2026 | Compra e Demanda | `f1586a2` | Esta rodada; CD-01 a CD-05 corrigidos, CD-06 novo |

Fonte: relatórios por microsserviço em `por-microsservico/` e `relatorio-compra-demanda.md`.

## Resultados por módulo

### Mercado

A suíte do repositório rodou com 236 testes aprovados e 24 pulados, por exigirem o Compose ou o Postgres do Banco (`MERCADO_BDSD_ADMIN_URL`). No fluxo real em Docker, os 25 testes do serviço passaram. A matriz liga os 59 critérios do Mercado a testes aprovados, e a conformidade é de 100% (59 de 59), com limite inferior de 95,0%.

Nenhum defeito do módulo ficou aberto. Os dois achados anteriores, a divergência dos contratos de evento com Pedidos (E-01) e o deploy sem testes (R-01), foram corrigidos em `e20c75b` e `3fb68a6`. Os testes independentes de contratos cruzados (25 casos) e de deploy (3 casos) passaram.

A ressalva do parecer diz respeito à origem da evidência. A maior parte dos critérios depende da suíte escrita junto com o código, e os testes independentes cobrem só os pontos de contrato e de deploy.

### Negociação e Leilão

A suíte do repositório rodou com 218 testes aprovados e 13 pulados. O fluxo real em Docker aprovou os 13 testes do serviço, entre eles o de cinco entregas repetidas da compra imediata, o do escoamento de mil eventos da outbox em cinco segundos e o de queda e volta da prontidão.

A mudança de 5 a 7 de dezembro, segundo o histórico de commits do repositório, trouxe um novo modelo de dados. Negociação e Pedidos passaram a gravar nas tabelas do `public` do grupo de Banco (`processo_negociacao`, `negociacao_detalhe`, `negociacao_lance`, `negociacao_proposta`), mantendo no schema `negociacao` apenas as tabelas de apoio. As migrações Alembic foram retiradas. Por isso, os testes independentes antigos sobre migração deixaram de valer e foram para a pasta `tests-qa/legado/`, e a dupla escreveu oito testes novos do DDL (`test_negociacao_ddl.py`) e adaptou a fixture dos cinco testes de concorrência com Postgres real.

Dos 63 critérios, 56 estão atendidos, o que dá conformidade de 88,9% e limite inferior de 80,1%. Esse limite fica abaixo da meta de 85%, e a hipótese nula não é rejeitada para este módulo isolado. Os sete critérios que não estão atendidos aparecem na Tabela 3.

::c Tabela 3 - Critérios de integração da Negociação sem atendimento comprovado em `bbd89ef`

| Critério | Situação | Motivo |
|---|---|---|
| NEG-CA-55 | Não comprovado | Idempotência de cinco entregas repetidas não foi reexecutada com contagem em `processed_events`; a suíte do grupo cobre entregas repetidas |
| NEG-CA-56 | Não comprovado | 50 lances simultâneos passaram com Postgres real em uma réplica; falta o cenário com duas réplicas |
| NEG-CA-57 | Não executado | Roteiro escrito para o schema antigo; última medição (9,7 s contra limite de 5 s) é de `9e8c7c9` |
| NEG-CA-58 | Não executado | k6 escrito para o schema antigo; última medição (leituras com p95 de 812,6 ms contra 500 ms) é de `9e8c7c9` |
| NEG-CA-59 | Não comprovado | Suíte do grupo passou na ordem e no escoamento da outbox; falta o cenário com réplica encerrada |
| NEG-CA-60 | Falhou | `svc_negociacao` lê `public.pedido` (E-14) |
| NEG-CA-61 | Não comprovado | Queda por falta de acesso a uma tabela passou; parada real de Postgres e Redpanda não foi repetida |

Fonte: `matriz-de-rastreabilidade.csv`.

Na rodada de 3 de dezembro (`9e8c7c9`), a dupla havia executado os critérios 55, 56, 59 e 61 com roteiros próprios contra a pilha real, e a conformidade medida era de 61 de 63 (96,8%), conforme `por-microsservico/relatorio-negociacao-leilao.md`. Esses roteiros gravam em `negociacao.*`, e a dupla não os adaptou ao modelo novo. O relatório não aproveita o resultado antigo para o commit novo, e por isso a conformidade desta rodada é menor. Com a adaptação dos roteiros, parte desses critérios pode voltar a ser comprovada.

O achado novo é o E-14. O critério NEG-CA-60 e o RNF-11 da ESP-NEG-001 v1.12 pedem que `SELECT` em `public.pedido` falhe por permissão para `svc_negociacao`. Nos testes, a leitura funcionou, e o `DELETE` também foi aceito em `public.pedido`, `public.produto`, `public.empresa` e `public.fornecimento`. O arquivo `services/negociacao-service/demo/init.sql` do commit `bbd89ef` concede `SELECT, INSERT, UPDATE` e `DELETE` em todas as tabelas do `public`, e o comentário do arquivo informa que o kit da Infra dá as mesmas permissões no RDS. A dupla não verificou o RDS. A causa é compartilhada entre o módulo e o kit da Infra.

### Pedidos

A suíte do repositório rodou com 117 testes aprovados e 11 pulados. No fluxo real em Docker, 124 testes passaram e 4 foram pulados. A matriz liga os 39 critérios de Pedidos a testes aprovados, com conformidade de 100% (39 de 39) e limite inferior de 92,6%. O único defeito encontrado, o E-01 (contratos de evento), foi corrigido em `e20c75b` e confirmado.

### Compra e Demanda

Na primeira avaliação, em 30 de novembro, o serviço guardava as demandas na memória do processo, aceitava só token HS256, devolvia sempre UP em `/health/ready` e não tinha especificação. Em `f1586a2`, o serviço usa Postgres, valida o token RS256 do Identity pelo JWKS, devolve 503 quando falta dependência e tem a ESP-01 publicada.

A suíte do repositório, executada com o Postgres da dupla, teve 285 testes aprovados e nenhum pulado (sem o banco, eram 274 aprovados e 11 pulados, saída que a dupla não arquivou). Dos 17 testes independentes da dupla, 14 passaram. Os cinco achados de 30 de novembro (CD-01 a CD-05) foram confirmados como corrigidos, e o teste de duas réplicas sobre o mesmo banco passou.

A ESP-01 traz 67 critérios, e 66 têm todos os testes citados aprovados. A conformidade é de 98,5% (66 de 67), com limite inferior de 93,1%. O critério RNF-15, que exige imagem multiestágio, usuário sem privilégio e Trivy sem vulnerabilidade crítica, depende do job de imagem do grupo e não foi executado. Os critérios RNF-01 (erros em RFC 7807) e RNF-05 (tempos de prontidão) foram confirmados por testes da dupla, porque a especificação os liga a um auxiliar de teste e à leitura de código. O formato de erro segue a RFC 7807 (IETF, 2016), substituída pela RFC 9457 (IETF, 2023).

O achado novo é o CD-06. Os três exemplos de evento em `comum/contratos` usam identificadores como `dem-120` e `emp-12`, e o schema do Mercado exige UUID. O schema do próprio serviço não exige UUID nesses campos. A dupla não conferiu um evento realmente publicado, e a severidade baixa vem da evidência do schema; a falta de conferência de um evento publicado é uma ressalva à parte.

## Consolidação

Tabela 4 reúne a conformidade de cada módulo no commit desta rodada.

::c Tabela 4 - Conformidade por módulo e limite inferior unilateral de 95%

| Módulo | Atendidos | Total | Conformidade | Limite inferior | Rejeita H0 (meta de 85%) |
|---|---|---|---|---|---|
| Mercado | 59 | 59 | 100,0% | 95,0% | Sim |
| Negociação e Leilão | 56 | 63 | 88,9% | 80,1% | Não |
| Pedidos | 39 | 39 | 100,0% | 92,6% | Sim |
| Compra e Demanda | 66 | 67 | 98,5% | 93,1% | Sim |
| Mercado, Negociação e Pedidos | 154 | 161 | 95,7% | 92,0% | Sim |
| Os quatro módulos | 220 | 228 | 96,5% | 93,8% | Sim |

Nota: o limite de Clopper-Pearson supõe critérios independentes, e boa parte das aprovações vem de suítes escritas junto com o código, o que enfraquece essa suposição.

Fonte: `matriz-de-rastreabilidade.csv` (três primeiros módulos) e `portal-b2b-compra-demanda/matriz-de-rastreabilidade.csv`.

No conjunto dos quatro módulos, a hipótese de conformidade abaixo de 85% é rejeitada. Para a Negociação isolada ela não é, e a diferença vem de um critério que falhou, dois não executados e quatro não comprovados. A dupla pondera esse resultado com a ressalva de que a amostra de critérios não é aleatória e de que boa parte das aprovações vem de suítes escritas junto com o código.

## Testes independentes da dupla

Tabela 5 mostra o resultado dos 85 testes independentes desta rodada, que incluem 24 testes da dupla sobre o pacote SQL do grupo de Banco. Eles entram na contagem por rodarem na mesma suíte e todos passaram, mas ficam fora da análise de conformidade, que trata só dos quatro módulos.

::c Tabela 5 - Testes independentes em 7 de dezembro de 2026

| Arquivo | Aprovados | Falhas | Assunto |
|---|---|---|---|
| `test_contratos_cruzados.py` | 25 | 0 | Exemplos de evento contra os schemas dos consumidores |
| `test_ci_deploy.py` | 3 | 0 | Deploy roda testes antes do push |
| `test_negociacao_regras_puras.py` | 3 | 0 | Rateio e regras de lance |
| `test_negociacao_ddl.py` | 6 | 2 | DDL novo e isolamento (E-14) |
| `test_negociacao_concorrencia_pg.py` | 5 | 0 | 50 lances simultâneos, limite numérico, idempotência, prazo e contratos de saída |
| `test_compra_demanda.py` | 14 | 3 | API, token, réplicas, contratos (CD-06) |
| Testes do pacote SQL do Banco | 24 | 0 | Fora do escopo |
| Total | 80 | 5 | |

Fonte: `evidencias/2026-12-07-testes-independentes-igor.log`.

## Classificação dos achados

A dupla separa os achados em quatro classes. O defeito do módulo é uma falha que o grupo dono pode corrigir sozinho. A ressalva de ambiente é um resultado que depende da máquina de teste. O impedimento externo depende de outro grupo ou de infraestrutura que a dupla não controla. O risco é uma condição sem requisito violado, mas com consequência possível.

::c Tabela 6 - Achados abertos na rodada de 7 de dezembro de 2026

| ID | Classe | Severidade | Módulo | Situação |
|---|---|---|---|---|
| E-14 | Defeito do módulo, com causa compartilhada com a Infra | Média | Negociação | Aberto; ainda não enviado ao grupo |
| CD-06 | Defeito do módulo | Baixa | Compra e Demanda | Aberto; ainda não enviado ao grupo |
| E-07 | Risco | Baixa | Negociação | Sem requisito violado; não reavaliado em `bbd89ef` |
| E-09 | Ressalva de ambiente | Média | Negociação | Não executado; última medição em `9e8c7c9` |
| E-10 | Ressalva de ambiente | Baixa (média no relatório da Negociação) | Negociação | Não executado; última medição em `9e8c7c9` |
| E-11 | Defeito do módulo | Baixa (média no relatório da Negociação) | Negociação | Item (b) sem reprodução pelo grupo |
| E-05 | Impedimento externo | Média (documental) | Negociação e Banco | Depende do grupo de Banco |
| E-12 e E-13 | Impedimento externo | Média e baixa | Kit da Infra | Registrados; sem reavaliação nesta rodada |
| Repetição na AWS | Impedimento externo | Não se aplica | Negociação | RDS sem o schema `negociacao` (issue 46) |
| RNF-15 | Impedimento externo | Não se aplica | Compra e Demanda | Não comprovado: depende do job de imagem do grupo |

Fonte: `registro-de-falhas.md` e `relatorio-compra-demanda.md`.

Os achados já corrigidos são o E-01 (contratos de evento), o E-02 (migração, que ficou obsoleta com a retirada do Alembic), o E-04 (desvios do DDL, resolvidos porque a tabela passou a ser a do Banco), o E-06 (expurgo), o E-08 (outbox em lote), o R-01 (deploy sem testes) e os cinco achados CD-01 a CD-05 de Compra e Demanda.

## Comunicação com as equipes

A dupla abriu as issues 43 a 49 no repositório de Mercado, Negociação e Pedidos (a 43 é do Mercado e a 47 cobre Mercado e Negociação), e as issues 18, 19, 20 e 23 no repositório de Compra e Demanda. O grupo do Mercado fechou a 43 em 2 de dezembro, o da Negociação fechou as 45, 47, 48 e 49, e as issues 44 e 46 continuam abertas. O grupo de Compra e Demanda corrigiu os cinco achados, e a dupla confirmou as correções por reteste. No fechamento do relatório anterior, as quatro issues estavam sem resposta, e a dupla não voltou a conferir o estado delas nesta rodada.

Os achados E-14 e CD-06 desta rodada ainda não foram comunicados. A dupla recomenda abrir uma issue para cada, e a decisão sobre o envio é do grupo de testes.

## Limitações

Cinco limitações pesam sobre o parecer.

A primeira é a dependência das suítes dos próprios grupos, que foram escritas junto com o código e não garantem independência. A segunda é a falta de execução da carga e do fechamento com réplicas no modelo novo (NEG-CA-57 e NEG-CA-58). A terceira é que as verificações de prontidão em todas as réplicas, a integração distribuída com duas réplicas (failover e cancelamento simultâneo) e a parada real de Postgres e Redpanda não foram repetidas nesta rodada, e o relatório as trata como não comprovadas, e como não executadas só as de carga e de fechamento (NEG-CA-57 e NEG-CA-58). A quarta é que todos os tempos vêm de um notebook, com a pilha e os testes na mesma máquina. A quinta é que cada serviço foi avaliado numa única geração do código, sem comparação com outras.

## Riscos

O principal risco é o isolamento de banco: enquanto as contas de serviço tiverem escrita em todo o `public`, um defeito em um serviço pode alterar dados de outro, e o CA-60 não protege. Um segundo risco é o prazo de fechamento do leilão, que ficou acima do limite na última medição e não foi medido de novo. Um terceiro é a dependência do kit da Infra, cujo `.env.example` e a lista de tópicos já causaram falhas de integração (E-12 e E-13).

## Recomendações

Ao grupo de Negociação e à Infra, recomenda-se restringir os `GRANT` do `svc_negociacao` às tabelas `negociacao_*`, à `processo_negociacao` e às leituras necessárias, ou, se o grupo decidir manter a regra atual, alterar o CA-60 da especificação para refletir a regra real. Recomenda-se também adaptar os roteiros de carga e de réplicas ao modelo `public.*` e repeti-los, de preferência na AWS do kit, para comprovar os critérios 55 a 59 e 61 (o NEG-CA-60 depende da correção das permissões).

Ao grupo de Compra e Demanda, recomenda-se trocar os identificadores dos exemplos de evento por UUID, ou estender o schema do serviço para exigir o formato, e executar o job de imagem para fechar o RNF-15.

Ao grupo de Testes, recomenda-se publicar o relatório e as matrizes, e arquivar as evidências desta rodada junto com as dos módulos de outros grupos.

## Parecer

Tabela 7 apresenta o parecer sugerido por módulo.

::c Tabela 7 - Parecer sugerido

| Módulo | Parecer | Fundamento |
|---|---|---|
| Mercado | Aprovado com ressalvas | 59 de 59 critérios; evidência em boa parte da suíte do próprio grupo |
| Negociação e Leilão | Validação parcial | 56 de 63 critérios; NEG-CA-60 falhou; NEG-CA-57 e NEG-CA-58 não executados |
| Pedidos | Aprovado com ressalvas | 39 de 39 critérios; nenhum defeito aberto; mesma ressalva de origem da evidência do Mercado |
| Compra e Demanda | Aprovado com ressalvas | 66 de 67 critérios; CD-06 aberto; RNF-15 não executado |

Fonte: elaboração da dupla.

Para o conjunto, a dupla sugere o parecer de aprovado com ressalvas. Com 220 critérios atendidos de 228, a conformidade é de 96,5%, e o limite inferior de 93,8% rejeita a hipótese de conformidade abaixo de 85%. Ficam abertos três defeitos de severidade baixa nos módulos (CD-06, E-07 e o item b do E-11), um defeito de integração com a Infra (E-14) e sete critérios da Negociação sem atendimento comprovado, seis a reexecutar e o NEG-CA-60 a corrigir. O parecer final é decisão do grupo de Testes e do professor.

## Conclusão

A rodada final confirma que os quatro serviços evoluíram desde a primeira avaliação. Os achados de 30 de novembro foram corrigidos pelos grupos, com exceção do E-07 e do item (b) do E-11 da Negociação, que seguem abertos, e dos que dependem de infraestrutura. A mudança do modelo de dados da Negociação trouxe um achado novo de isolamento e exigiu que a dupla reescrevesse parte dos testes, e os critérios de carga e de réplicas precisam ser repetidos para fechar o parecer do módulo.

O que falta decidir ou completar está em três pontos. O grupo de Testes precisa decidir se abre as issues do E-14 e do CD-06. O grupo de Negociação e a Infra precisam definir a regra de permissões. A dupla ou outra equipe precisa adaptar e repetir os roteiros de carga para os critérios NEG-CA-57 e NEG-CA-58.

## Referências

CLOPPER, C. J.; PEARSON, E. S. The use of confidence or fiducial limits illustrated in the case of the binomial. *Biometrika*, v. 26, n. 4, p. 404-413, 1934.

IETF. *RFC 7807: Problem Details for HTTP APIs*. Internet Engineering Task Force, 2016. Substituída pela RFC 9457, de 2023. Disponível em: https://www.rfc-editor.org/rfc/rfc7807. Acesso em: 7 dez. 2026.

LUCCASTUART. *ESP-01: especificação do demanda-service*. 2026. Repositório LuccaStuart/portal-b2b-compra-demanda, commit f1586a2. Disponível em: https://github.com/LuccaStuart/portal-b2b-compra-demanda. Acesso em: 7 dez. 2026.

BRUNNOALEXCSON. *Requisitos de Mercado, Negociação e Pedidos (ESP-MRC-001, ESP-NEG-001 e ESP-PED-001)*. 2026. Repositório brunnoalexcson/portal-b2b-mercado-negociacao-pedidos, commit bbd89ef. Disponível em: https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos. Acesso em: 7 dez. 2026.

AMANDABFA. *Registro de falhas, matriz de rastreabilidade e evidências*. 2026. Repositório AmandaBfa/AED---Processo-e-Artefato-SD-, pastas docs/portal-b2b-mercado-negociacao-pedidos e docs/portal-b2b-compra-demanda. Disponível em: https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-. Acesso em: 7 dez. 2026.

## Apêndice A - Comandos para repetir os testes

As etapas completas, com as variáveis de ambiente, estão em `LEIA-ME-testes.md`. Os comandos principais são os seguintes.

```
git archive <commit> | tar -x -C <pasta nova>
python -m pytest -p no:cacheprovider -q -rs          (dentro da pasta de cada serviço)
docker compose -f compose.demo.yml up -d db
docker compose -f compose.demo.yml up -d --build gateway console
docker compose -f compose.demo.yml run --build --rm teste
docker compose -f compose.demo.yml down -v
python -m pytest -p no:cacheprovider -q -rf .         (dentro de tests-qa, com QA_REPO, QA_CD_REPO, QA_PG_BIN, QA_PGDATA e QA_CD_DSN)
python gerar_matriz.py <pasta do commit> <saida>
python gerar_matriz_cd.py <ESP-01.md> <junit.xml> <saida.csv> <junit dos testes independentes>
```

## Apêndice B - Evidências desta rodada

```
evidencias/2026-12-07-ambiente-igor.txt
evidencias/2026-12-07-unit-mercado-igor.log
evidencias/2026-12-07-unit-negociacao-igor.log
evidencias/2026-12-07-unit-pedidos-igor.log
evidencias/2026-12-07-fluxo-docker-mercado-igor.log
evidencias/2026-12-07-fluxo-docker-negociacao-igor.log
evidencias/2026-12-07-fluxo-docker-pedidos-igor.log
evidencias/2026-12-07-testes-independentes-igor.log e .xml
portal-b2b-compra-demanda/evidencias/2026-12-07-unit-compra-demanda-igor.log e .xml
```

## Apêndice C - Dados a completar

```
Nomes dos integrantes na capa: [PREENCHER: confirmação].
Escola e auditor: [PREENCHER: dado ausente nas fontes].
Data e responsável pela aprovação do parecer: [PREENCHER].
Resultado do job de imagem e do Trivy de Compra e Demanda: [PREENCHER: log do job do grupo].
Medição de NEG-CA-57 e NEG-CA-58 no modelo public.*: [PREENCHER].
```
