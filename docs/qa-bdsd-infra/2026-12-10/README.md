# QA de BDSD e Infraestrutura — 10/12/2026

Resultado consolidado: **741 verificações passaram, 40 falharam, 6 ficaram bloqueadas e 5 pendentes**. As contagens incluem verificações de sintaxe, configuração e comportamento; não representam percentual de conformidade dos requisitos. Várias falhas são ocorrências do mesmo problema em serviços diferentes.

| Artefato | Conteúdo |
| --- | --- |
| [Relatório HTML](relatorio.html) | Escopo, resultados, achados e pendências; baixar e abrir no navegador |
| [Resultado JSON](resultado.json) | Metadados, commits e todas as 792 verificações |
| [Resultados CSV](resultados.csv) | Lista de verificações para análise em planilha |
| [Executor](../../../qa-validacao/README.md) | Scripts e instruções de reprodução |
| [Proveniência](proveniencia.json) | Hashes dos executores e do resultado consolidado |

## Versões avaliadas

| Projeto | Commit |
| --- | --- |
| BDSD | `8648809815e464c111ad342abc382ab6b279ef8a` |
| portal-b2b-kit-infra | `61d2afaad46d31f4be86eb7845b075a93e1170ca` |
| Repositório QA consultado | `c101b42b30dfc407fe1ecb14f2980dda90388bdd` |

## Resultados e triagem

**BDSD:** os dois modos oficiais passaram em PostgreSQL 17.6 nativo, incluindo persistência após reinício, 47 critérios SQL em cada modo, migrations 001–024, RLS, auditoria, Mercado e Demanda. O [ensaio integrado](banco-integrado-final/resultado.json) concluiu **376 verificações sem falhas**, incluindo os 305 casos SQL independentes anteriores, credenciais próprias dos serviços, recusas de senha incorreta, permissões, concorrência e backup/restauração das 13 tabelas.

O modo base registra CA-050 histórico como não atendido na versão 1.0. Esse resultado histórico não substitui a validação de permissões da versão 1.1 no ensaio integrado. Não houve consulta SQL direta ao RDS.

**Exemplos locais do kit:** foram reproduzidos acesso sem token em rotas de negócio, erros 404/422 fora de `application/problem+json`, falta de `aiokafka`, tracing desativado por falta de `pkg_resources` com as dependências resolvidas e HTTP 500 ao selecionar frete sem corpo. Esses resultados se aplicam aos exemplos do kit; não comprovam falha das implementações oficiais AWS nem transferem a propriedade dos requisitos de domínio para a Infraestrutura.

**Borda AWS:** no hostname ALB usado pelos relatórios anteriores, foram reproduzidos certificado incompatível com o hostname, HSTS ausente e rota API inexistente respondendo 302. Falta identificar o domínio oficial válido para concluir os quatro logins de `env.qa`. As credenciais não foram enviadas com validação de certificado desativada.

## Pendências

- Docker Engine funcionando para validar a stack e a mensageria real: entrega, ISR, DLT e Schema Registry.
- Terraform CLI para `fmt`/`validate` e evidências das configurações AWS.
- Domínio HTTPS válido para login das quatro personas, seleção de contexto, RBAC e isolamento entre tenants.
- Carga, failover, RPO/RTO, recuperação do RDS e matriz efetiva de permissões no banco implantado.
- Reteste das correções antes do aceite integral.

## Evidências incluídas

Os diretórios `postgres-base/evidencias/` e `postgres-organizacao/evidencias/` preservam as saídas dos executores oficiais. `banco-integrado-final/` contém a execução conjunta, os 305 resultados independentes e a comparação do backup/restauração. Arquivos `servico-*.json` e `servico-*.log` registram os testes locais dos nove exemplos.

Os artefatos finais foram copiados sem alterar seus bytes. Caminhos locais nos logs identificam o ambiente da execução. Tentativas intermediárias que exigiram corrigir a preparação do cluster foram substituídas pelo reteste final; o JSON descreve essa consolidação. Não foram incluídos `env.qa`, ambientes virtuais, binários, clusters PostgreSQL ou dumps de banco.

Fontes anteriores: [relatórios diários de 10/12/2026](../../../relatorios-diarios/2026-12-10/), [pacote de testes BDSD](../../BDSD/testes-banco-de-dados.zip) e [demarcação da Infraestrutura](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/blob/61d2afaad46d31f4be86eb7845b075a93e1170ca/docs/JURISDICAO-INFRA-E-DEMARCACAO-REQUISITOS.md).
