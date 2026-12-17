# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`b97041c`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/b97041c1dcdf8a8a2cebd909cc17a45037dfa930) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`c722ef5`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/c722ef5add91062d650859bc81a3f7259563e43e) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`eda202b`](https://github.com/Matheus-Allvz/Identity-Service/tree/eda202bb82145fa9d413e132f20125b3f7832886) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`f009dac`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/f009dac408251b438af917a9f0b05696584f0391) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`480a282`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/480a282d0f8862635a4086be8607fb7f19749e5a) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`8f69178`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/8f691780f7de2eaf1ab9ac382d0dbcb6dd88df10) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`afbf061`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/afbf0611dbf16df21cd76451e21c6c2e6927e1a1) |
| Banco de Dados | [BDSD](./BDSD/) | [`6a12674`](https://github.com/zzMaverick/BDSD/tree/6a126746740c830be540d3f53c5053cc1d7baf4b) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
