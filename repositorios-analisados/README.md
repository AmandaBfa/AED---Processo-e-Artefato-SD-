# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`5c1565a`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/5c1565a654707aec4682dfb7fb6985c9b9470ff7) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`acf3ce4`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/acf3ce439789273c892a6d5fef45123b8cbd9d1e) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`6693ba1`](https://github.com/Matheus-Allvz/Identity-Service/tree/6693ba1563bec0c20e4d3ef07a7813a088104613) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`2273610`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/227361096ee7ffdd3d9814c02aab52183263302d) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`a3c25a2`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/a3c25a226e187b439b25551de5d60ec52b19a48a) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`93386a4`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/93386a4a6a9a13b627c547987c6ea5e513b0d6fc) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`f85d591`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/f85d591b18960a98264ddde6047bd9011888bc21) |
| Banco de Dados | [BDSD](./BDSD/) | [`a5e92ba`](https://github.com/zzMaverick/BDSD/tree/a5e92ba35fec0398162754227a6ed5fd17460fed) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
