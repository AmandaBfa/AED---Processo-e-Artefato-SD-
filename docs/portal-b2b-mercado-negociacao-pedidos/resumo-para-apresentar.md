# Resumo para apresentar: QA da dupla 02

Duração: uns 5 minutos. Professor: André Luiz Barreto Esperidião.

## O que foi testado

A dupla testou dois blocos do portal B2B: Mercado, Negociação/Leilão e Pedidos (repositório do Brunno) e Compra e Demanda (repositório do Lucca). O fluxo é este: Compra e Demanda publica a demanda, o Mercado cruza com as ofertas, a Negociação conduz o leilão e Pedidos efetiva o pedido. Tudo conversa por eventos no Kafka, com outbox e um schema PostgreSQL por serviço.

## Resultado principal

Mercado, Negociação e Pedidos ficaram aprovados com ressalvas. Dos 211 critérios de aceitação, 208 foram atendidos, o que dá 98,6% de conformidade. A meta era 85%. No teste de hipótese (H0: conformidade abaixo de 85%, nível de significância 0,05), o limite inferior de confiança do conjunto é 96,4%, então H0 é rejeitada. O mesmo vale para banco de dados (90,9%), Mercado (95,0%), Negociação (90,3%) e Pedidos (92,6%).

## O que não passou

Três critérios:
- BD-CA-050, que é crítico no documento de banco: o grupo usou um banco único com schemas, e o documento exige nove bancos. Por isso o parecer é "com ressalvas".
- NEG-CA-57: o leilão fechou 10,4 s depois de as réplicas subirem, e o limite é 5 s.
- NEG-CA-58: leituras com p95 de 750 ms, e o limite é 500 ms.

Os dois tempos foram medidos num notebook, com tudo na mesma máquina. Falta repetir na AWS.

## Fluxo integrado

A dupla subiu o kit completo da infraestrutura (34 containers) com os três serviços reais e os oito cenários do roteiro do grupo passaram de ponta a ponta. No leilão com rateio, a soma das partes (444,40 + 227,25) é igual ao lance vencedor, 671,65.

## Compra e Demanda

Aprovação parcial. Entre as duas rodadas, o grupo publicou a API de demandas e a suíte deles passou de 23 para 167 testes, todos aprovados. Dos 14 testes independentes da dupla, 10 passaram e 4 falharam, e cada falha mostra um problema de sistema distribuído: as demandas ficam só na memória (sem Postgres nem outbox, e uma segunda réplica responde 404), o token aceito é HS256 e o Identity emite RS256, e o `/health/ready` responde sempre UP. Também não existe especificação, então não deu para calcular conformidade.

## Defeitos e issues

Foram 12 achados com evidência. Os mais sérios: contratos de evento diferentes entre Mercado e Pedidos para o mesmo tópico, migração 0001 da Negociação que apaga dados sem aviso, e outbox que publica um evento por transação e atrasa o encerramento sob carga. Já foram abertas issues só nos repositórios testados: #43 a #49 (Mercado, Negociação e Pedidos) e #18, #19, #20 e #23 (Compra e Demanda).

## Limites do método

- Uma única geração de código por serviço, então o resultado descreve esse software e não o processo.
- Os critérios saem do mesmo documento, então não são independentes e o intervalo de confiança é otimista.
- 154 dos 161 critérios dos serviços passaram em testes escritos junto com o código. A dupla acrescentou testes independentes nos pontos mais sensíveis.
- Ambiente único, sem AWS.

## Melhorias propostas ao processo e ao artefato

1. Um contrato único por tópico de evento, validado no CI de quem produz e de quem consome.
2. Requisitos não funcionais obrigatórios no modelo do documento: persistência, comportamento com duas réplicas, formato do token e prontidão real.
3. Especificação aprovada antes de gerar o código.
4. Critério crítico com peso próprio, e limites de tempo com ambiente de referência declarado.

## Próximos passos

Repetir as medições de tempo na AWS e reexecutar os testes sempre que os grupos publicarem correção.
