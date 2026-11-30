# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`0db9f36`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/0db9f364229480fb524744337e370dcff5b42a24) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`96a7a8c`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/96a7a8cfe93696dddfb69f938a203503e101b0f2) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`5e43fcb`](https://github.com/Matheus-Allvz/Identity-Service/tree/5e43fcbc7a4c5fda9ef8268efd00a5fa6c75837a) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`aa19b77`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/aa19b77c3689a635911b0cb789e8ab1cb12f2c74) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`958d12b`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/958d12ba48d7d1b660c915302e4b0d6961be3c97) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`d0b96c6`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/d0b96c6c985071f42ba14a6862d33fe27de58077) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`94fbe88`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/94fbe88eafdfb10c42aae04ced31517c24f5f74f) |
| Banco de Dados | [BDSD](./BDSD/) | [`c07e0e3`](https://github.com/zzMaverick/BDSD/tree/c07e0e30fe1db32a1bdbac9a5a886779d75d7842) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
