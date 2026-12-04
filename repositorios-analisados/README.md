# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`afa8bf3`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/afa8bf3c945575284eee1eb29f7cb2527878518c) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`b70b3ec`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/b70b3ec8f10f55cc9d826c5acea18cdb686021f0) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`9a18fa8`](https://github.com/Matheus-Allvz/Identity-Service/tree/9a18fa80aa9956c997a0f17fd771028cf863b727) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`2273610`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/227361096ee7ffdd3d9814c02aab52183263302d) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`107b6aa`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/107b6aa57e8f918b2d7777e36ca242a02f574c26) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`8fc61ba`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/8fc61baf58014e92fe09012b0588d063b23edf85) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`ee4dc1d`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/ee4dc1d186bf8cae642d17e6ef79df67d7b6ad71) |
| Banco de Dados | [BDSD](./BDSD/) | [`a547975`](https://github.com/zzMaverick/BDSD/tree/a547975188707517ef68bc4df4fa25acf4d6974e) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
