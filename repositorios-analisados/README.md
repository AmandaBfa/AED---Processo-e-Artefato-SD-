# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`80a3669`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/80a3669961ae99da4432447634ef788f1ee0e2eb) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`166497d`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/166497dbd10b9440097dff6f2a016567e229fb3f) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`3ca868b`](https://github.com/Matheus-Allvz/Identity-Service/tree/3ca868b341a2ba99a5b1aac588022c67ac7685f2) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`94e08ee`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/94e08eed729313217f7b6d92e0aef141f5fbb097) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`810f6af`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/810f6af6e3cc51d075175e998abc61663e851fb3) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`f1586a2`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/f1586a2204202ee37528547f7c6b2a950ae3a384) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`e316db3`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/e316db38a55fb05cba14f4ca2f4472eac9422a93) |
| Banco de Dados | [BDSD](./BDSD/) | [`0c58e32`](https://github.com/zzMaverick/BDSD/tree/0c58e32b3efdfb225f066e49528558b2ab06d85b) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
