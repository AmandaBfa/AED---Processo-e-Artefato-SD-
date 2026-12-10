# Repositórios para análise de QA

Cada pasta contém os arquivos rastreados no commit indicado da branch `main` do projeto de origem.

| Grupo | Cópia local | Origem e commit |
| --- | --- | --- |
| Infraestrutura | [portal-b2b-kit-infra](./portal-b2b-kit-infra/) | [`61d2afa`](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/tree/61d2afaad46d31f4be86eb7845b075a93e1170ca) |
| Fornecimento e Produtos | [Sistema-MicServ-SD](./Sistema-MicServ-SD/) | [`99a25ef`](https://github.com/davicalvarenga/Sistema-MicServ-SD/tree/99a25ef4c2ea5cff1e0fbe7dff522086bd5ec6f5) |
| Autenticação (Equipe A) | [Identity-Service](./Identity-Service/) | [`26f2fe5`](https://github.com/Matheus-Allvz/Identity-Service/tree/26f2fe5c70887ee19684026dc47a58b233592bcf) |
| UX/UI | [portal-b2b-UI-UX](./portal-b2b-UI-UX/) | [`080ffc7`](https://github.com/HugoParzival007/portal-b2b-UI-UX/tree/080ffc7a1f7f955b8da1a12eca9503683650067e) |
| Logística/Transporte | [portal-b2b-logistica-transporte](./portal-b2b-logistica-transporte/) | [`1bcbf7d`](https://github.com/ArrozbR/portal-b2b-logistica-transporte/tree/1bcbf7df4cab717608a70df6276fe932a4aeebf0) |
| Compra e Demanda | [portal-b2b-compra-demanda](./portal-b2b-compra-demanda/) | [`fda6141`](https://github.com/LuccaStuart/portal-b2b-compra-demanda/tree/fda6141e378417e4ea0e81acbf27f292d35544a6) |
| Mercado, Negociação/Leilão e Pedidos | [portal-b2b-mercado-negociacao-pedidos](./portal-b2b-mercado-negociacao-pedidos/) | [`d006b70`](https://github.com/brunnoalexcson/portal-b2b-mercado-negociacao-pedidos/tree/d006b70d6411cf2733eadf2f64be6f805a48a25b) |
| Banco de Dados | [BDSD](./BDSD/) | [`8648809`](https://github.com/zzMaverick/BDSD/tree/8648809815e464c111ad342abc382ab6b279ef8a) |

A entrega do grupo de **Teste/QA** está neste repositório, em [Entrega_QA_ERS-LLM](../Entrega_QA_ERS-LLM/).

## Atualizações

O workflow [Atualizar cópias de QA](../.github/workflows/sync-qa.yml) confere as origens diariamente às 9h23, horário de Brasília. Também é possível executá-lo manualmente na aba Actions. Quando há mudanças, o workflow abre um pull request com as cópias atualizadas e os novos commits de origem. A equipe pode revisar o PR e fazer o merge quando concluir os testes da versão atual.
