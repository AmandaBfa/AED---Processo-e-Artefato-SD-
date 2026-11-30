# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`f791e23`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/f791e232bab1f04100cd798e8c19d5f5db90c95d) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`96a7a8c`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/96a7a8cfe93696dddfb69f938a203503e101b0f2) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`a763ed5`](https://github.com/Matheus-Allvz/Identity-Service/tree/a763ed5bf99f142c436e1e0ea28ff35ddadeb1ef) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`2247f6d`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/2247f6d9a42e6a22579175176f9a3b595256954d) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`ce4c755`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/ce4c7551142c1856d7787a0242ddec115b76a9af) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`d0b96c6`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/d0b96c6c985071f42ba14a6862d33fe27de58077) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`94fbe88`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/94fbe88eafdfb10c42aae04ced31517c24f5f74f) |

O grupo de **Banco de Dados** ficou sem link na lista recebida. Seus integrantes são Rafael Miranda Borba, Rafaella Agapito, Leonardo Oliveira, João Pedro Lima Ribeiro Costa e Marcus Vinícius Santos Silva.

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
