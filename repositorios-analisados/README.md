# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`0faafb9`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/0faafb9c2b395931636480f852c62236243a1528) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`6efcd5a`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/6efcd5a755a372171c27e4288ea10c6760e0ca2c) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`26f2fe5`](https://github.com/Matheus-Allvz/Identity-Service/tree/26f2fe5c70887ee19684026dc47a58b233592bcf) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`7b9b349`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/7b9b34949a0670768c26131bb8257dfdc68c89d1) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`326d31e`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/326d31e776a4caee79041582d9a7ca0754b1163e) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`c86753d`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/c86753d145ef22ce7b85d83ed41091c280c96199) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`afbf061`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/afbf0611dbf16df21cd76451e21c6c2e6927e1a1) |
| Banco de Dados | [BDSD](./BDSD/) | [`6a12674`](https://github.com/zzMaverick/BDSD/tree/6a126746740c830be540d3f53c5053cc1d7baf4b) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
