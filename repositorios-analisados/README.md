# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`f0e866e`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/f0e866e819c58663bc0848271b62f4275ded141a) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`f11dc5d`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/f11dc5d5c314718fc5fab8457d93cdf5c72c9ec0) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`26f2fe5`](https://github.com/Matheus-Allvz/Identity-Service/tree/26f2fe5c70887ee19684026dc47a58b233592bcf) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`706a32f`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/706a32f98b2771f5857344873d21e3333fe690e9) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`1bcbf7d`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/1bcbf7df4cab717608a70df6276fe932a4aeebf0) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`fda6141`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/fda6141e378417e4ea0e81acbf27f292d35544a6) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`29d6b0d`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/29d6b0db104685ee64ca0acef2609bc0b3bb4e48) |
| Banco de Dados | [BDSD](./BDSD/) | [`23bbfac`](https://github.com/zzMaverick/BDSD/tree/23bbfac4a7e268a25c767936ce2e36b075b85095) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
