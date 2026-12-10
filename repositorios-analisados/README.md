# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`3b69e72`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/3b69e720127f5ebd4f6e7afaad8c07f23a64b00b) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`5fa0f9a`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/5fa0f9a1705a6cd05533fc2180a70a26ad617089) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`25eb8e4`](https://github.com/Matheus-Allvz/Identity-Service/tree/25eb8e4bed4360c5536c5c77315f92a7fda073b4) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`b0e76c0`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/b0e76c073df7c7541ea731d6b3e4a28fed4c5bc7) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`e5f4719`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/e5f4719bf1bfc533d5e8b23174e703f2d2cdecc3) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`f1586a2`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/f1586a2204202ee37528547f7c6b2a950ae3a384) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`349225b`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/349225b0db9d39f065953bace381f40ae5b3f0e3) |
| Banco de Dados | [BDSD](./BDSD/) | [`ee0e2e0`](https://github.com/zzMaverick/BDSD/tree/ee0e2e0aa7e30177b4652dfc0eebe3bceab1d353) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
