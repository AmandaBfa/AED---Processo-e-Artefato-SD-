# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`30c0b30`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/30c0b30e71c5cc1f05d90cccb3b2858a3b7650f9) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`96a7a8c`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/96a7a8cfe93696dddfb69f938a203503e101b0f2) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`5e43fcb`](https://github.com/Matheus-Allvz/Identity-Service/tree/5e43fcbc7a4c5fda9ef8268efd00a5fa6c75837a) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`aa19b77`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/aa19b77c3689a635911b0cb789e8ab1cb12f2c74) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`82a6e8f`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/82a6e8f2b11317fb6c236174d2afd935cc82aaf3) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`d0b96c6`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/d0b96c6c985071f42ba14a6862d33fe27de58077) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`e21df5f`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/e21df5f9628e0f578da7e2dae26e5a1320f2feb5) |
| Banco de Dados | [BDSD](./BDSD/) | [`c07e0e3`](https://github.com/zzMaverick/BDSD/tree/c07e0e30fe1db32a1bdbac9a5a886779d75d7842) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
