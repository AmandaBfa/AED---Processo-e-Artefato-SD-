# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`3b69e72`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/3b69e720127f5ebd4f6e7afaad8c07f23a64b00b) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`2010faa`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/2010faad429b1ccb4a80d99912b4bea8a2ecbd69) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`28d1007`](https://github.com/Matheus-Allvz/Identity-Service/tree/28d1007783d6f88a7f368f76ff732b37047dd4f9) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`b0e76c0`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/b0e76c073df7c7541ea731d6b3e4a28fed4c5bc7) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`810f6af`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/810f6af6e3cc51d075175e998abc61663e851fb3) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`f1586a2`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/f1586a2204202ee37528547f7c6b2a950ae3a384) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`349225b`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/349225b0db9d39f065953bace381f40ae5b3f0e3) |
| Banco de Dados | [BDSD](./BDSD/) | [`ecb46be`](https://github.com/zzMaverick/BDSD/tree/ecb46be75e6778f49e36da8532e994937b1d838c) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
