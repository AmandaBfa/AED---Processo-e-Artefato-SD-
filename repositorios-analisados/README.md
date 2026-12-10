# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`849af5d`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/849af5d9154ab1b17ec370fcd7a287d0b4a71967) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`520e590`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/520e590a1ddf9577d4a7335e5f8ed428b691e037) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`26f2fe5`](https://github.com/Matheus-Allvz/Identity-Service/tree/26f2fe5c70887ee19684026dc47a58b233592bcf) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`b0e76c0`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/b0e76c073df7c7541ea731d6b3e4a28fed4c5bc7) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`18cf354`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/18cf3543828148e94a76e62d521724a8c71ceb28) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`fda6141`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/fda6141e378417e4ea0e81acbf27f292d35544a6) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`16f9e9f`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/16f9e9ff6944c94c1e2c85434e7cb1c8287775a1) |
| Banco de Dados | [BDSD](./BDSD/) | [`08bea7c`](https://github.com/zzMaverick/BDSD/tree/08bea7c45b4cda97663fa580e101c50f809de59f) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
