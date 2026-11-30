# Status report de testes: Mercado, Negociação/Leilão, Pedidos e Compra e Demanda

**Disciplina:** Sistemas Distribuídos. **Professor:** André Luiz Barreto Esperidião.
**Equipe avaliadora:** Grupo de Testes (QA), dupla 02: Igor Santos Chediack Pimenta Bueno e Igor Nascimento Balduíno.
**Sistemas sob teste:** `brunnoalexcson/portal-b2b-mercado-negociacao-pedidos` (commit `e21df5f`) e `LuccaStuart/portal-b2b-compra-demanda` (primeira rodada no commit `d0b96c6`, reteste no `48a4e63`).
**Data:** 30 de novembro de 2026 (versão final).

Relatórios completos, matriz de rastreabilidade, evidências e testes: `docs/portal-b2b-mercado-negociacao-pedidos/` e `docs/portal-b2b-compra-demanda/` no repositório de QA.

## 1. Resumo executivo

- **Mercado, Negociação/Leilão e Pedidos: aprovado com ressalvas.** 208 dos 211 critérios de aceitação atendidos (98,6%; limite inferior de confiança de 96,4%, contra a meta de 85%). A ressalva é o BD-CA-050, critério crítico do DR-BD-002. Três critérios não passam por completo: BD-CA-050 (banco único, já registrado no DR-BD-002), NEG-CA-57 (fechamento 10,4 s depois de as réplicas subirem, limite 5 s) e NEG-CA-58 (leituras com p95 de 750 ms, limite 500 ms).
- **Compra e Demanda: aprovação parcial.** Entre as duas rodadas o grupo publicou a API de demandas (167 testes do repositório aprovados). Faltam a persistência (as demandas ficam na memória de cada réplica), o token do Identity (aceita só HS256), o `/health/ready` real e uma especificação para medir conformidade.
- **Itens mais críticos:** (1) contratos de evento divergentes entre Mercado e Pedidos; (2) migração 0001 da Negociação que apaga dados sem aviso; (3) outbox que publica um evento por transação e atrasa o encerramento sob carga; (4) Compra e Demanda sem persistência, com token HS256 e sem especificação.
- **Issues abertas nos repositórios avaliados:** Mercado, Negociação e Pedidos, #43 a #49 (contrato, migração, outbox, retestes na AWS, deploy sem teste, expurgo e roteiro de operação); Compra e Demanda, #18 a #20 e #23 (estado em memória, prontidão, especificação e token). A dupla acompanha as respostas e reexecuta os testes quando os grupos publicam correções.
- **Teste de hipótese:** H0, conformidade abaixo de 85%; H1, conformidade de 85% ou mais. Com nível de significância de 0,05, rejeitamos H0 para o banco de dados, o Mercado, a Negociação e Pedidos, e para o conjunto. Limites inferiores de Clopper-Pearson unilateral de 95%: banco 90,9%, Mercado 95,0%, Negociação 90,3%, Pedidos 92,6% e conjunto 96,4%. Detalhes e ameaças à validade nas seções 9 e 10.
- **Fluxo integrado executado:** o kit completo da infraestrutura (34 containers) subiu e, com Mercado, Negociação e Pedidos reais no lugar das réplicas de referência, os oito cenários do roteiro integrado do grupo passaram de ponta a ponta (direta, compra imediata, leilão com lances, encerramento com rateio, reserva recusada, leilão com recusa, leilão sem lance e deserto).
- **Achados novos no kit:** o `.env.example` aponta o Kafka para a porta externa dos brokers (os serviços reais ficam em 503 dentro da rede do Docker) e faltam dois tópicos (`pedido_temporario_solicitado` e `demanda_cancelada`).
- **Limite principal desta rodada:** Identity, Produtos, Fornecimento, Demanda e Logística reais não participaram do fluxo (o kit usa réplicas de referência e um emissor de tokens de teste), e a interface foi só conferida (200), sem teste funcional.

## 2. Visão geral e encaixe na arquitetura

| Módulo | Papel | Entradas | Saídas | Porta |
|---|---|---|---|---|
| Compra e Demanda | Registra a demanda do comprador | API REST, `produto_cadastrado` e `produto_excluido` | `demanda_criada`, `demanda_cancelada`, `demanda_recorrente_gerada` | 8104 |
| Mercado | Cruza oferta e demanda, mostra a vitrine pelo menor preço, abre a negociação direta ou o leilão | Eventos de produtos, fornecimentos, estoque e demanda | `modo_negociacao_definido`, `leilao_iniciado` | 8105 |
| Negociação e Leilão | Conduz leilões e negociações diretas | `leilao_iniciado`, `modo_negociacao_definido`, `pedido_atualizado` | `pedido_temporario_solicitado`, `lance_realizado`, `negociacao_fechada` | 8106 |
| Pedidos | Reserva o estoque, efetiva ou cancela o pedido e acompanha frete e entrega | `pedido_temporario_solicitado`, `negociacao_fechada` e eventos de estoque e frete | `pedido_criado`, `pedido_atualizado` | 8107 |

Fluxo: Compra e Demanda publica a demanda; o Mercado a cruza com as ofertas e define o modo; a Negociação conduz a disputa e fecha; Pedidos efetiva e segue para o frete da Logística. Comunicação por eventos no Redpanda (Kafka), com outbox transacional, deduplicação em `processed_events` e DLT; API REST atrás do Nginx, com JWT RS256 do Identity; um schema PostgreSQL e uma role por serviço.

## 3. Escopo

**Realizado:**
- Suítes dos próprios repositórios (206 no Mercado, 190 na Negociação, 86 em Pedidos, 23 em Compra e Demanda).
- 83 testes independentes de banco, Negociação, Mercado e Pedidos (70 aprovados, 13 reprovados, cada falha ligada a um achado), em PostgreSQL 17.6 nativo, mais 14 de Compra e Demanda (10 aprovados, 4 reprovados, ligados a CD-01 a CD-04).
- Testes de fluxo real em Docker (Postgres 16, Redpanda, Nginx e duas réplicas): 4 no Mercado, 6 na Negociação, 92 em Pedidos.
- Critérios de integração da Negociação (NEG-CA-55 a 61), com k6 e amostragem de conexões.
- Conferência do pacote SQL do DR-BD-002 (executor original: 49 de 50).
- Fluxo integrado: kit completo da infraestrutura (34 containers) com Mercado, Negociação e Pedidos reais; oito cenários do roteiro do grupo aprovados.

**Não realizado, com justificativa:**

| Item | Justificativa |
|---|---|
| Teste funcional da interface de UX/UI | A interface usa dados simulados; foi só conferida (`/dashboard` com 200) |
| Identity, Produtos, Fornecimento, Demanda e Logística reais dentro do fluxo | O kit usa réplicas de referência para eles e um emissor de tokens de teste |
| Autenticação real | Os testes usam um emissor de tokens de teste, não o Identity |
| Fornecimento e Produtos, Logística | Fora da alocação desta dupla; o contrato dos eventos foi verificado só por schema |
| Compra e Demanda com banco e broker | O serviço ainda não liga Postgres nem Kafka e não tem Compose de demonstração |
| Medições de tempo na AWS | Todos os tempos vieram de um notebook com a stack e o k6 na mesma máquina |

## 4. Casos de teste

Legenda: **A** aprovado, **R** reprovado, **P** parcial, **NV** não verificado.

| # | Categoria | Caso | Esperado | Observado | Status |
|---|---|---|---|---|---|
| 1 | Funcional | Suítes dos três serviços (CA-01 a CA-54, 62, 63) | Todos passam | 206, 190 e 86 aprovados | A |
| 2 | Funcional | Fluxo real de cada serviço em Docker | Passa com Postgres, Redpanda e duas réplicas | 4, 6 e 92 aprovados | A |
| 3 | Integração | Exemplo de evento validado no schema do consumidor | Aceito | `produto_cadastrado`, `produto_atualizado` e `fornecimento_criado` de Pedidos rejeitados pelo Mercado | R |
| 4 | Integração | Eventos reais emitidos pela Negociação nos schemas de Pedidos e Mercado | Válidos | Válidos | A |
| 5 | Integração | `demanda_criada` entre Compra e Demanda e Mercado, nos dois sentidos | Aceito | Aceito | A |
| 6 | Integração | Exemplos de `demanda_cancelada` e `demanda_recorrente_gerada` | Existem e validam | Não existem exemplos | R |
| 7 | Concorrência | 50 lances simultâneos pelo gateway, duas réplicas (NEG-CA-56) | Só 201 ou 422, sequência sem buracos | 13 x 201, 37 x 422, nenhum 5xx, sequência 1 a 13, 13 eventos | A |
| 8 | Concorrência | 50 lances simultâneos em Postgres real, uma réplica | Idem | Idem | A |
| 9 | Consistência | Idempotência: mesma chave, mesmo corpo e corpo diferente | Mesma resposta e 409 | Passou | A |
| 10 | Consistência | Rateio exato (3.000 entradas aleatórias) | Soma igual ao lance, nenhuma oferta abaixo do próprio valor | Passou | A |
| 11 | Consistência | Entregas repetidas do mesmo evento (NEG-CA-55) | Uma mensagem | Uma mensagem | A |
| 12 | Falha | Broker parado, lance aceito, réplica encerrada (NEG-CA-59) | Mesmo `eventId` publicado depois, uma cópia | Passou | A |
| 13 | Falha | Queda e volta do PostgreSQL e do Redpanda (NEG-CA-61) | 503 e 200 em até 10 s, `/health` sempre 200 | 4,14 s e 8,10 s (broker); 4,26 s e 6,31 s (banco) | A |
| 14 | Falha | Reinício da `app2` sob carga | Sem falhas | 28 falhas em 62 requisições | R |
| 15 | Tolerância | Encerramento com as réplicas no ar (NEG-CA-57, parte 1) | Uma mensagem em até 2 s | 991 ms | A |
| 16 | Tolerância | Réplicas paradas antes do prazo e subindo depois (parte 2) | Uma mensagem em até 5 s | Uma mensagem, 10,4 s | R |
| 17 | Desempenho | k6, lances com 20 usuários (NEG-CA-58) | p95 de 1000 ms ou menos, 5xx abaixo de 1% | p95 289,7 ms, 5xx 0% | A |
| 18 | Desempenho | k6, leituras com 200 usuários | p95 de 500 ms ou menos | p95 750 ms | R |
| 19 | Desempenho | Outbox sob carga | Escoar no ritmo dos lances | Cerca de 17 eventos/s; backlog de mais de 2 mil eventos | R |
| 20 | Segurança | Isolamento de roles (NEG-CA-60) | Leitura de outro schema negada, sem FK externa, até 5 conexões por réplica | Negada (42501), sem FK, 5 conexões | A |
| 21 | Banco | SQL do DR-BD-002 (zip), 23 verificações do contrato e executor original | 50 critérios | 49 de 50 (CA-050 não atendido por desenho) | P |
| 22 | Banco | Migração 0001 com dados nas tabelas de exemplo | Não apagar | Apaga as linhas, saída 0 | R |
| 23 | Banco | Migrações 0001 e 0002: subir, voltar e subir | Sem erro | Sem erro | A |
| 24 | CI | Workflows de deploy rodam testes antes do push | Sim | Não na Negociação nem no Mercado | R |
| 25 | Compra e Demanda | API de demandas (criar, consultar, listar, cancelar), commit `48a4e63` | Existe e valida a entrada | Existe; 401 sem token, isolamento entre empresas e validação de quantidade e UF passaram | A |
| 26 | Compra e Demanda | `/health/ready` reflete banco e broker | 503 quando caem | Sempre UP | R |
| 26a | Compra e Demanda | Duas réplicas enxergam a mesma demanda | Sim | A segunda réplica responde 404 (estado em memória) | R |
| 26b | Compra e Demanda | Token RS256 no formato do Identity | Aceito | 401; o serviço valida só HS256 com segredo compartilhado | R |
| 27 | Integração | Mercado, Negociação e Pedidos reais juntos no kit: direta, compra imediata, leilão com lances, encerramento com rateio, reserva recusada, leilão com recusa, leilão sem lance e deserto | Fluxo ponta a ponta | Os oito cenários do roteiro do grupo passaram; rateio 444,40 + 227,25 = 671,65, igual ao lance | A |
| 28 | Integração | Kit completo (34 containers) e interface | Sobem e respondem | Subiu; gateway e `/dashboard` com 200; interface só conferida, sem teste funcional | P |
| 29 | Integração | Réplicas reais no kit com o `.env.example` | Alcançam o Kafka | 503 até trocar a porta externa 19092 pela interna 9092 | R |
| 30 | Integração | Tópicos do kit para os três serviços | Todos criados | Faltam `pedido_temporario_solicitado` e `demanda_cancelada` | R |

## 5. Defeitos e riscos

| ID | Severidade | Onde | Evidência | Sugestão |
|---|---|---|---|---|
| E-01 | Média (inferência) | Mercado e Pedidos | `docs/pedidos/requisitos.md:448` exige `tipoTransporte` e `origem`; os schemas do Mercado exigem `cadastradoEm`, `atualizadoEm`, `preco`, `quantidadeDisponivel` e `criadoEm` | Um contrato único por tópico, com a união dos campos |
| E-02 | Média | Negociação | `0001_negociacao.py:15` faz `DROP TABLE IF EXISTS` e apaga linhas sem aviso | Abortar quando houver dados |
| E-04 | Média | Negociação | Cinco desvios de `processo_negociacao` em relação ao DR-BD-002 fora do anexo | Registrar as diferenças com o motivo |
| E-05 | Média (documental) | Negociação | "Atende ao CA-050" com um banco e vários schemas | Escrever "atende ao isolamento por schema e role" |
| E-08 | Média | Negociação | `kafka.py:_publicar_um` publica um evento por transação; backlog de 1,6 mil a 2,6 mil eventos e `negociacao_fechada` atrasado mais de 90 s | Publicar em lote |
| E-09 | Média (ambiente) | Negociação | Leituras com p95 de 750 ms (limite 500 ms) | Repetir na AWS; uma consulta só na listagem |
| E-10 | Baixa (ambiente) | Negociação | 10,4 s para fechar depois que as réplicas sobem (limite 5 s) | Repetir na AWS e medir da prontidão |
| E-06 | Baixa | Negociação | Nada expurga `idempotency_keys` e `processed_events` | Tarefa de expurgo no agendador |
| E-07 | Baixa | Negociação | `listar_vencidas` roda a cada segundo por réplica com varredura sequencial | Índice parcial só se o volume crescer |
| E-11 | Baixa | Negociação | `validar-operacao.sh` quebra com CRLF e com o `date` do uutils | LF no `.gitattributes` e `date` portátil |
| E-12 | Média | Kit de infraestrutura | `.env.example` aponta `KAFKA_BOOTSTRAP_SERVERS` para a porta externa 19092, que anuncia `localhost`; serviços reais ficam em 503 dentro da rede do Docker | Usar a porta interna `rp-0:9092,rp-1:9092,rp-2:9092` |
| E-13 | Baixa | Kit de infraestrutura | Faltam os tópicos `pedido_temporario_solicitado` e `demanda_cancelada` | Acrescentar ao `init_topics.sh` |
| R-01 | Risco | Negociação e Mercado | Deploy na AWS sem rodar a suíte; Pedidos roda | Copiar o passo de teste de Pedidos |
| CD-01 | Média | Compra e Demanda | Demandas em `ArmazenamentoMemoria`: sem Postgres, sem outbox; a segunda réplica responde 404 | Concluir Postgres e outbox (issue #10 do grupo) antes de ter duas réplicas |
| CD-02 | Média | Compra e Demanda | `auth.py` valida HS256 com segredo compartilhado; token RS256 do Identity dá 401 | Validar RS256 por JWKS (issue #12 do grupo) |
| CD-03 | Média | Compra e Demanda | `/health/ready` sempre UP | Devolver 503 com Postgres ou Kafka fora |
| CD-04 | Baixa | Compra e Demanda | `requirements.txt` sem `pytest`, `httpx` e `jsonschema` | `requirements-test.txt` com versões fixas |
| CD-05 | Média | Compra e Demanda | `docs/especificacoes/` vazia | Preencher a ESP no modelo ERS-LLM |

## 6. Lacunas de cobertura e de documentação

- **Compra e Demanda:** sem especificação, não existem critérios de aceitação; o percentual de conformidade não pode ser calculado.
- **Fluxo integrado:** executado com os três serviços reais no kit completo. Ainda sem cobertura: Identity, Produtos, Fornecimento, Demanda e Logística reais, e o teste funcional da interface.
- **Contratos do produtor:** não há um contrato único dos tópicos que vêm de Produtos e Fornecimento; Mercado e Pedidos descrevem formatos diferentes.
- **Medições de tempo:** só existem de uma máquina; faltam valores da AWS.
- **Anexo de DDL:** o anexo do serviço de Negociação ao grupo de banco de dados não lista todas as diferenças (E-04).
- **Roteiro de operação:** o `validar-operacao.sh` não é portátil (E-11).

## 7. Recomendações priorizadas

**Responsabilidade dos grupos avaliados:**
1. (Alta) Compra e Demanda: persistência em Postgres com outbox, token RS256 do Identity e `/health/ready` real (CD-01, CD-02, CD-03).
2. (Alta) Mercado e Pedidos: fechar o contrato único dos tópicos compartilhados (E-01).
3. (Média) Negociação: proteger a migração 0001 e completar o anexo de DDL (E-02, E-04, E-05).
4. (Média) Negociação: publicar a outbox em lote (E-08).
5. (Baixa) Negociação e Mercado: testes antes do deploy (R-01); expurgo de idempotência (E-06); roteiro portátil (E-11).

**Responsabilidade do grupo de QA:**
1. Repetir o fluxo integrado quando Identity, Produtos, Fornecimento e Demanda reais estiverem no kit, e testar a interface de UX/UI quando deixar de usar dados simulados.
2. Repetir as medições de tempo (NEG-CA-57 e NEG-CA-58) na AWS do kit.
3. Reexecutar a suíte quando Compra e Demanda subir a API e a especificação.
4. Abrir as issues nos repositórios dos grupos (rascunhos prontos em `issues-para-os-grupos.md`).

## 8. Limitações deste relatório

- Os testes de Mercado, Negociação e Pedidos marcados como aprovados nos critérios 01 a 54, 62 e 63 vêm da suíte dos próprios repositórios, gerada junto com o código; os 83 testes independentes cobrem os pontos mais sensíveis.
- Tempos medidos em WSL2, num notebook, com tudo na mesma máquina.
- Não havia dados de teste nem requisitos do professor além das especificações dos grupos; o formato deste relatório segue o combinado entre os alunos.

## 9. Método e resultado do teste de hipótese

A métrica é a conformidade: critérios de aceitação obrigatórios atendidos divididos pelo total, em percentual. Um critério parcial conta como não atendido. A regra de decisão foi fixada antes da medição: rejeitar H0 quando o limite inferior unilateral de 95% (Clopper-Pearson) ficar em 85% ou mais.

| Conjunto | Atendidos | Conformidade | Limite inferior (95%) | Decisão |
|---|---|---|---|---|
| Banco de dados (DR-BD-002) | 49 de 50 | 98,0% | 90,9% | Rejeita H0 |
| Mercado (ESP-MRC-001 v0.14) | 59 de 59 | 100% | 95,0% | Rejeita H0 |
| Negociação (ESP-NEG-001 v1.7) | 61 de 63 | 96,8% | 90,3% | Rejeita H0 |
| Pedidos (ESP-PED-001 v2.3) | 39 de 39 | 100% | 92,6% | Rejeita H0 |
| Conjunto | 208 de 211 | 98,6% | 96,4% | Rejeita H0 |

Compra e Demanda não entra: sem especificação não há critério a contar.

## 10. Ameaças à validade

- Amostra de uma única geração de código por serviço (n = 1): o resultado descreve esse software, não o processo de geração.
- Os critérios saem do mesmo documento e da mesma geração, então não são independentes; o intervalo de confiança é otimista.
- Circularidade: 154 dos 161 critérios dos serviços foram aprovados por testes escritos junto com o código avaliado. Os testes independentes da dupla cobrem os pontos mais sensíveis, mas não todos.
- Ambiente único: um notebook com WSL2, sem a AWS do kit.
- Todos os critérios pesam igual, inclusive o CA-050, que o DR-BD-002 marca como crítico; por isso o parecer é de aprovação com ressalvas.

## 11. Melhorias propostas ao processo e ao artefato

1. Contrato único por tópico de evento, mantido num só lugar e validado no CI de produtores e consumidores. Evita o E-01.
2. Requisitos não funcionais como seção obrigatória do modelo de documento: persistência, comportamento com duas réplicas, formato do token e prontidão real. Os pontos CD-01 a CD-03 apareceram porque nada os exigia.
3. Especificação aprovada antes da geração do código, como pré-requisito do processo. Compra e Demanda gerou 167 testes sem especificação e, por isso, não pôde ser medida.
4. Limites de tempo com ambiente de referência declarado (E-09 e E-10).
5. Critério crítico com peso próprio na regra de decisão, para um critério como o CA-050 não sumir na média.
6. Mais de uma geração por serviço e testes escritos por quem não gerou o código, para tirar a circularidade.
