# Relatório Técnico de QA — Infraestrutura

<p class='meta'>PUC Goiás · Ciência da Computação · Sistemas Distribuídos · Professor: André Luiz Barreto Esperidião · Sistema: Portal B2B Distribuído</p>

| Item | Valor |
|---|---|
| Elemento testado | Infraestrutura do Portal B2B: kit local (`Printf-PedroCardoso/portal-b2b-kit-infra`) e ambiente de integração na AWS |
| Equipe de QA responsável | Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva e Matheus Silva Pains |
| Período | 30/11/2026 a 16/12/2026 |
| Versões avaliadas | Kit `f791e23` (30/11), `afa8bf3` (04/12), `61d2afa` (10/12), `f0e866e` (13/12) e `bf883af` (16/12) |
| Ambiente AWS | <https://portal-b2b.printf-pedro.com.br> (domínio oficial desde 10/12) |
| Repositório de QA | <https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-> |

## 1. Resumo e parecer

**Parecer: aprovado com ressalvas para o ambiente da AWS. O kit local não foi retestado por inteiro.**

- **Ambiente da AWS:** de 14 a 16/12, passou em todas as verificações que foi possível testar: certificado válido, redirecionamento para HTTPS, HSTS, cabeçalhos de segurança, chave pública de autenticação (JWKS), rota inexistente com 404, balanceamento entre duas instâncias e prontidão em menos de 2 segundos.
- **Avaliação de 30/11:** reprovou o kit local, com 18 de 55 requisitos atendidos e falhas críticas de segurança, saúde e mensageria. Parte foi corrigida depois, como mostra a seção 6, mas o kit não passou por uma nova avaliação completa.
- **Ressalvas:**
    1. Desde 10/12, a saúde pública só informa "UP" para Redpanda e serviços, sem número de brokers nem situação de cada serviço. Por isso o quórum do Redpanda ficou sem teste.
    2. Queda de instância (failover), carga e recuperação do RDS não foram testados.
    3. As falhas do kit local de 30/11 não foram todas retestadas.

## 2. Objetivo e escopo

**Objetivo:** verificar se a infraestrutura atende aos requisitos de infraestrutura, nuvem, segurança, observabilidade e mensageria, e se o ambiente da AWS está acessível e seguro para os grupos e para o professor.

**Dentro do escopo:**

- Os arquivos do kit: Docker Compose, Nginx, Terraform e scripts.
- A subida local do kit com `make infra-up`.
- A borda pública da AWS: TLS, rotas, cabeçalhos e balanceamento.
- A saúde pública e os scripts de permissão do banco.

**Fora do escopo:**

- `terraform apply` em conta própria.
- Testes de caos e de carga no ambiente compartilhado: o ambiente é de todos os grupos, e derrubá-lo atrapalharia o trabalho deles.

## 3. Linha do tempo do trabalho

| Data | O que foi feito | Resultado |
|---|---|---|
| 30/11 | Auditoria estática do kit `f791e23`: 58 verificações automáticas e revisão manual | 30 passaram, 28 falharam. 18 de 55 requisitos atendidos. **Reprovado** |
| 30/11 | Subida local com `make infra-up` no Windows (Antônio e Matheus) e no macOS (Matheus) | Falhas de boot registradas em issue para a Infraestrutura |
| 04/12 | Reteste do `make infra-up` no kit `afa8bf3`, no Windows | Banco, réplica e rotas corrigidos. Redpanda e gateway ainda falhavam na subida |
| 07 a 10/12 | Rodada automática diária na AWS | Saúde e JWKS respondendo. Certificado sem validade para o endereço do ALB |
| 10/12 | Pacote integrado BDSD + Infra, executado pelo Antônio | Registrou certificado incompatível, HSTS ausente e rota inexistente com 302 no endereço do ALB |
| 10/12, 23:37 | Infraestrutura passa a exigir o domínio oficial (commit `7b50c67`) | O endereço antigo passou a responder 403 |
| 11 a 13/12 | Rodada automática ainda no endereço antigo | **Sem teste válido** da AWS. Erro da rodada automática do QA |
| 13/12, 23:08 | Reteste manual no domínio oficial (Antônio) | 10 critérios aprovados, 2 inconclusivos |
| 14 a 16/12 | Rodada automática corrigida, no domínio oficial | Todas as verificações possíveis passaram |

## 4. Metodologia e justificativa das decisões

| Decisão | Justificativa |
|---|---|
| Começar pela análise estática do kit (30/11) | Na época não havia ambiente da AWS estável. A análise dos arquivos mostra problemas de segurança, como senhas no código e portas abertas, sem precisar subir nada |
| Subir o kit em Windows e macOS | Os grupos usam os dois sistemas. Uma falha de subida que só acontece em um deles também impede o trabalho |
| Testar a AWS como **caixa-preta**, só por requisições HTTPS públicas | O QA não tem acesso ao console da AWS. Testar como um usuário externo mostra o que de fato está exposto |
| Validar o certificado em todas as requisições (TLS estrito) | Desligar a validação esconderia o erro de certificado, um dos defeitos que o QA precisava acompanhar |
| Não enviar senhas para endereço com certificado inválido | Proteger as contas de teste: com o certificado inválido, os logins de 10/12 ficaram pendentes até haver domínio com certificado válido |
| Rodada automática todos os dias às 23h | A AWS fica ligada das 09h50 à meia-noite. Às 23h, o dia de trabalho dos grupos já está no ar |
| Ambiente desligado ou endereço recusado conta como **sem teste**, nunca como falha | Depois do erro de 11 a 13/12, o QA passou a separar problema do ambiente de defeito do grupo |
| Não fazer testes de carga nem de queda de instância na AWS | O ambiente é compartilhado por todos os grupos. Esses testes dependem de combinação prévia com a Infraestrutura |

## 5. Resultados

### 5.1 Auditoria do kit (30/11, versão `f791e23`)

| Indicador | Valor |
|---|---|
| Requisitos atendidos | 18 de 55 (32,7%) |
| Requisitos parciais | 6 (10,9%) |
| Requisitos não atendidos | 13 (23,6%) |
| Requisitos sem validação (dependiam da stack completa ou da AWS) | 18 (32,7%) |
| Verificações estáticas | 58 executadas: 30 passaram e 28 falharam |
| Terraform e AWS | 11 de 12 requisitos de nuvem atendidos na análise do código |

### 5.2 Ambiente da AWS nas rodadas diárias

| Verificação | 07 a 10/12 (endereço do ALB) | 11 a 13/12 | 13/12, reteste manual | 14/12 | 16/12 |
|---|---|---|---|---|---|
| Certificado HTTPS válido | Atenção: não vale para o endereço | Sem teste | Passou | Passou | Passou |
| HTTP redireciona para HTTPS | Passou | Sem teste | Passou | Passou | Passou |
| HSTS | Atenção: ausente | Sem teste | Passou (37 de 37 respostas) | Passou | Passou |
| Cabeçalhos de segurança | Passou | Sem teste | Passou | Passou | Passou |
| JWKS publicado | Passou | Sem teste | Passou | Passou | Passou |
| Rota inexistente responde 404, nunca 5xx | Passou | Sem teste | Passou | Passou | Passou |
| Balanceamento entre duas instâncias | Passou (`app1` e `app2`) | Sem teste | Passou | Passou | Passou |
| Prontidão em menos de 2 s | Passou | Sem teste | Passou (545 a 584 ms) | Passou (231 ms) | Passou (240 ms) |
| Login das 4 contas de teste | Passou | Sem teste | Passou | Passou | Passou |
| Quórum do Redpanda | Passou (3 de 3) | Sem teste | Inconclusivo | Sem teste | Sem teste |

**Sobre o quórum do Redpanda:** a partir de 10/12, a saúde pública passou a informar só "UP", sem o número de brokers. A Infraestrutura fez isso como medida de segurança, e o QA considera a decisão correta. A consequência é que o quórum não pode mais ser conferido de fora.

**Sobre 11 a 13/12:** a rodada automática do QA continuou usando o endereço antigo depois que a Infraestrutura passou a recusá-lo, e marcou falhas falsas. Os colegas Antônio e Nicole apontaram o problema. Os relatórios desses dias foram refeitos e aparecem como "sem teste".

## 6. Falhas e situação

| ID | Descrição (auditoria de 30/11) | Severidade | Situação em 16/12 |
|---|---|---|---|
| F-01 | Senhas escritas no código em 16 arquivos | Crítica | Não retestada no kit |
| F-02 | `/health/ready` respondia "READY" sem testar banco e Redpanda | Crítica | **Corrigida na AWS**: a saúde informa banco, Redpanda e serviços (issue #12, aberta pelo QA) |
| F-03 | Publicação de eventos só em memória (`aiokafka` ausente) | Crítica | Não retestada no kit. Na AWS, os serviços dos grupos trocam eventos |
| F-04 | Sem suíte `make test` | Crítica | Não retestada |
| F-05 | Portas de banco, mensageria e observabilidade abertas para qualquer rede | Alta | Não retestada |
| F-06 | Observabilidade incompleta | Alta | Não retestada |
| F-07 | Tópicos e Schema Registry fora do especificado | Alta | Não retestada |
| F-08 | Configuração fixa no código | Alta | Não retestada |
| F-09 | Redirecionamento para HTTPS só em parte das rotas | Média | **Corrigida na AWS** |
| F-10 | Falha de boot no `make infra-up` | Média | **Parcial em 04/12**: banco, réplica e rotas corrigidos; Redpanda e gateway ainda falhavam |
| F-11 | Sem rotação automática de segredos do RDS e sem TLS local | Média | Não retestada |
| F-12 | Scripts de deploy, PgAdmin e autenticação do Kafka UI | Média | Não retestada |
| F-13 | RDS sem multi-AZ na integração e rotas desconhecidas com 200 | Baixa | **Rotas desconhecidas corrigidas na AWS** (404). Multi-AZ não verificado |
| CA-050 | Permissões amplas no banco, concedidas pelo `01_roles_e_permissoes.sql` | Alta | **Corrigida em 10/12**, junto com o grupo de BD (ver relatório de Banco de Dados) |

O kit também recebeu issues do QA (#12 e #16). Em 16/12, 17 das 18 issues do repositório estavam fechadas. A única aberta era a #20, da Autenticação. Issue fechada não substitui reteste: as falhas marcadas como "não retestada" continuam sem confirmação.

## 7. Limitações

1. O QA não teve acesso ao console da AWS, ao Terraform aplicado nem aos logs. Toda a avaliação da AWS é pela borda pública.
2. A auditoria do kit é de 30/11 (`f791e23`). Não houve nova auditoria completa nas versões seguintes.
3. A suíte dinâmica do kit (`qa-dynamic-tests.sh`, 22 casos) não rodou com a stack completa de 34 contêineres.
4. Queda de instância, carga, RPO/RTO e restauração do RDS não foram testados.
5. Em 15/12, a rodada automática foi interrompida pelo repouso do computador. Só a saúde, os logins e as rotas desse dia valem.

## 8. Recomendações

1. Refazer a auditoria estática no kit atual (`qa-static-checks.py`), começando pelas falhas críticas F-01, F-03 e F-04.
2. Oferecer um endpoint interno, protegido, com o número de brokers do Redpanda e a situação de cada serviço, para que o quórum possa ser verificado.
3. Combinar com a Infraestrutura uma janela para testar queda de instância e restauração do RDS.
4. Ligar o multi-AZ do RDS no ambiente de homologação, se o requisito valer para ele.

## 9. Como reproduzir

**Sem a AWS** (kit local e análise estática):

```sh
git clone https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra kit
git clone https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD- qa
python3 qa/docs/portal-b2b-kit-infra/qa-static-checks.py kit static-results.json   # 58 verificações estáticas
cd kit && make infra-up                                     # subida local, como nos logs de 30/11 e 04/12
bash ../qa/docs/portal-b2b-kit-infra/qa-dynamic-tests.sh    # 22 casos dinâmicos, rodando dentro da pasta do kit com a stack no ar
```

**Com a AWS ligada** (09h50 à meia-noite):

```sh
cd qa/qa-diario
python3 -m venv .venv && .venv/bin/pip install httpx playwright markdown
.venv/bin/python testes_infra_bd.py $(date +%F)            # borda, TLS, HSTS, 404, balanceamento, prontidão
node ../docs/portal-b2b-kit-infra/reteste-2026-12-13/retestar-infra.cjs   # reteste de 13/12
```

As contas de teste ficam em `qa-diario/.env.qa`, que não é versionado. O professor pode usar as contas fornecidas pelo grupo de Autenticação. Sem elas, os testes que não exigem login rodam normalmente.

## 10. Evidências

| Evidência | Caminho no repositório de QA |
|---|---|
| Auditoria de 30/11 | `docs/portal-b2b-kit-infra/relatorio-final.md` e `relatorio-tecnico-qa-infraestrutura-portal-b2b-distribuido.pdf` |
| Resultados estáticos e matriz de requisitos | `docs/portal-b2b-kit-infra/static-results.json` e `matriz-rastreabilidade.csv` |
| Logs do `make infra-up` (30/11 e 04/12) | `docs/portal-b2b-kit-infra/evidencias/` |
| Pacote integrado de 10/12 | `docs/qa-bdsd-infra/2026-12-10/` |
| Reteste no domínio oficial (13/12) | `docs/portal-b2b-kit-infra/reteste-2026-12-13/` |
| Relatório diário do grupo de Infraestrutura | `relatorios-diarios/<dia>/grupos/infraestrutura-<dia>.pdf` |
| Evolução de 10 a 16/12 | `relatorios-diarios/evolucao-desde-2026-12-10.pdf` |

## 11. Quem fez o quê

| Parte do trabalho | Quem fez |
|---|---|
| Testes do `make infra-up` no Windows (30/11) e pacote integrado de 10/12 | Antônio Calixto da Silva |
| Reteste no domínio oficial (13/12) | Antônio Calixto da Silva |
| Testes do `make infra-up` no macOS e no Windows (30/11 e 04/12) | Matheus Silva Pains |
| Issues do QA para a Infraestrutura (#12 e #16) | Amanda Barbosa Ferreira Agapito |
| Auditoria estática de 30/11 | O trio, com scripts gerados por agente de IA |
| Rodada automática diária e relatórios diários (07 a 16/12) | Scripts criados e executados pelo Claude (agente de IA), a pedido do trio |
| Decisões, acompanhamento do grupo e revisão dos resultados | Amanda, Antônio e Matheus |
