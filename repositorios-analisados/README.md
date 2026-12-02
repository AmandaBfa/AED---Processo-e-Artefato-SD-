# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`e36991a`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/e36991a92a7b6b72c3ad97bf9a570ad9d2894e22) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`a7e6b62`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/a7e6b626ecf5188de98ac24069e1810acdb5df53) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`d829241`](https://github.com/Matheus-Allvz/Identity-Service/tree/d829241c59db5f0ac48becba55b5e68792cde6c2) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`ab173f7`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/ab173f7a0dbd245fe275f4108d21ff2efdb1b961) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`82a6e8f`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/82a6e8f2b11317fb6c236174d2afd935cc82aaf3) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`48a4e63`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/48a4e63b7e5b54a48e0676db1f9201151f248813) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`3fb68a6`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/3fb68a641fbc409e018504d9f2e5054569534347) |
| Banco de Dados | [BDSD](./BDSD/) | [`c07e0e3`](https://github.com/zzMaverick/BDSD/tree/c07e0e30fe1db32a1bdbac9a5a886779d75d7842) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
