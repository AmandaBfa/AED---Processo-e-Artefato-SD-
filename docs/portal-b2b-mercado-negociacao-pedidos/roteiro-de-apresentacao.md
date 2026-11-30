# Roteiro de fala: QA da dupla 02 (uns 5 minutos)

Para ler em voz alta, na ordem. O que está entre colchetes é só dica de apoio, não precisa falar.

**1. Abertura (30 s)**
Bom dia, professor. Somos a dupla 02 do grupo de testes. Nós testamos dois blocos do portal B2B: Mercado, Negociação e Pedidos, que são do grupo do Brunno, e Compra e Demanda, do grupo do Lucca. O resultado resumido é este: 208 de 211 critérios de aceitação foram atendidos, e vou explicar como medimos isso e o que ficou pendente.

**2. O que foi testado (30 s)**
O fluxo é: Compra e Demanda publica a demanda, o Mercado cruza com as ofertas, a Negociação conduz o leilão e Pedidos efetiva o pedido. Tudo conversa por eventos no Kafka, com outbox, e cada serviço tem o seu schema no PostgreSQL.

**3. Resultado e método (1 min)**
Medimos a conformidade, que é critérios atendidos dividido pelo total. Deu 98,6%, e a meta era 85%. Como é uma amostra, fizemos o teste de hipótese: a hipótese nula diz que a conformidade é menor que 85%. Com nível de significância de 0,05, o limite inferior de confiança do conjunto foi 96,4%, então rejeitamos a hipótese nula. Isso vale também para cada parte: banco de dados, Mercado, Negociação e Pedidos. Critério parcial contou como não atendido, para ser rígido.

**4. O que não passou (45 s)**
Três critérios falharam. O mais importante é o BD-CA-050, que o documento de banco marca como crítico: o grupo usou um banco único com schemas, e o documento pede nove bancos. Por isso o parecer é aprovado com ressalvas. Os outros dois são de tempo: o encerramento do leilão levou 10,4 segundos depois de as réplicas subirem, e o limite é 5, e as leituras ficaram em 750 milissegundos no p95, com limite de 500. Esses tempos foram medidos num notebook, então falta repetir na AWS.

**5. Fluxo integrado (30 s)**
Além dos testes isolados, nós subimos o kit completo da infraestrutura, com 34 containers, usando os três serviços reais. Os oito cenários do roteiro do grupo passaram de ponta a ponta. No leilão com rateio, a soma das partes bate exatamente com o lance vencedor.

**6. Compra e Demanda (45 s)**
Aqui a aprovação é parcial. Entre as duas rodadas o grupo publicou a API, e os testes deles passaram de 23 para 167, todos aprovados. Mas dos nossos 14 testes independentes, 4 falharam, e cada falha é um problema de sistema distribuído: as demandas ficam só na memória, então uma segunda réplica responde 404; o token aceito é HS256 e o Identity emite RS256; e o health de prontidão responde sempre UP. Também não existe especificação, então não deu para calcular a conformidade.

**7. Defeitos e issues (30 s)**
Documentamos 12 achados com evidência. Os mais sérios são o contrato de evento diferente entre Mercado e Pedidos, a migração da Negociação que apaga dados sem aviso e a outbox que publica um evento por vez. Abrimos issues só nos repositórios que testamos: de 43 a 49 no do Brunno e 18, 19, 20 e 23 no do Lucca.

**8. Limites (30 s)**
Para ser honesto sobre o método: temos uma geração de código por serviço, então o resultado descreve esse software e não o processo. Os critérios vêm do mesmo documento, então não são independentes. E a maior parte dos testes que aprovaram foi escrita junto com o código, por isso acrescentamos testes independentes nossos nos pontos mais sensíveis.

**9. Melhorias e fechamento (30 s)**
Como proposta de melhoria no processo e no artefato: um contrato único por tópico de evento, requisitos não funcionais obrigatórios no modelo do documento, especificação aprovada antes de gerar o código, e critério crítico com peso próprio. Os próximos passos são repetir os tempos na AWS e reexecutar os testes quando os grupos corrigirem. Estou à disposição para perguntas.

## Se o professor perguntar

- Por que "com ressalvas" se deu 98,6%? Porque o critério crítico do banco não foi atendido e, na média, todos pesam igual.
- Por que Compra e Demanda não tem percentual? Sem especificação não há critério de aceitação para contar.
- Os testes não são circulares? Em parte sim: 154 dos 161 critérios dos serviços passaram em testes escritos junto com o código. Por isso há testes independentes da dupla nos pontos mais sensíveis, e isso está nas ameaças à validade do relatório.
