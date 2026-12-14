# Relatório de reteste de QA — Infraestrutura do Portal B2B

**Resultado atualizado: reteste da borda pública aprovado; aceite integral da infraestrutura ainda não concluído.**

Esta revisão incorpora o repositório oficial de QA e compara suas **12 verificações de 13/12 com o reteste já realizado: 10 com evidência de aprovação e duas inconclusivas**. A suíte precisa de ajustes de URL, interpretação da saúde e classificação dos erros. Os resultados históricos permanecem preservados nas fontes.

- Execução: **13/12/2026, 23:08:00 a 23:08:21**, horário de São Paulo (UTC−03).
- Ambiente testado: <https://portal-b2b.printf-pedro.com.br>.
- Repositório de infraestrutura analisado: `Printf-PedroCardoso/portal-b2b-kit-infra`.
- Branch: `main`. HEAD analisado: `f0e866e819c58663bc0848271b62f4275ded141a`.
- Repositório de testes analisado: `AmandaBfa/AED---Processo-e-Artefato-SD-`, branch `main`, commit **`3c9628da334351e57c6af3b8f1dd1cc7364b428b`** — relatório diário de 13/12 gerado às 23:03:10, antes do reteste das 23:08.
- Revisão documental: sete rodadas diárias (07 a 13/12), avaliação estática de 30/11, reteste local de 04/12, pacote integrado BDSD/Infra de 10/12 e respectivos executores. A revisão não executou novamente essas suítes.
- Commit de correção conferido: `ece31328851e24a712a647d954f2a4ae4d89954e`, presente na ancestralidade do HEAD.
- Método: requisições HTTP reais com Node.js 24.16.0, validação TLS habilitada e redirecionamentos sem acompanhamento automático. Uma consulta inicial independente com curl/Schannel também validou `/login`.

## Retorno para a equipe

O domínio oficial apresenta certificado público confiável e compatível com o hostname. O JWKS está acessível, o HSTS está presente e a rota inexistente retorna 404 em JSON. Esses resultados foram observados em respostas de `app1` e `app2`. As quatro contas de QA autenticaram com sucesso.

A suíte diária ainda tem o DNS bruto do ALB como URL padrão em `coletar_aws.py`. A evidência da rodada de 13/12 confirma que o processo realmente usou esse endereço: recebeu **HTTP 403 com `{"error":"Forbidden","message":"Use o dominio oficial"}`** em saúde e JWKS, além de falhar na validação TLS por incompatibilidade de hostname. Portanto, essa rodada não prova indisponibilidade do portal ou falha dos serviços por trás do ALB. O Terraform analisado contém a recusa explícita de Host diferente do domínio oficial.

É necessário alterar o padrão ou definir `QA_AWS_URL` no processo, adaptar a leitura da saúde pública e gerar uma nova rodada. O ambiente privado do agendamento não foi acessado; sua configuração não é conhecida diretamente, mas o campo `base` da evidência comprova o endereço usado naquela execução. As falhas e lacunas das avaliações locais anteriores não foram todas retestadas e impedem estender a aprovação da borda a toda a infraestrutura.

## O que o repositório de QA já testou

| Avaliação existente | Versão / alcance | Resultado registrado | Como usar neste parecer |
|---|---|---|---|
| Auditoria estática de 30/11 | Infra `f791e23`; 58 verificações executadas | **30 PASS, 28 FAIL**; matriz de **55 requisitos**: 18 atendidos, 6 parciais, 13 não atendidos e 18 não validados | Histórico daquele commit. Não são resultados atuais de `f0e866e` e não foram reexecutados nesta revisão. |
| Plano dinâmico da auditoria | 22 testes planejados, stack Docker completa | Ciclo completo não executado na avaliação original; houve verificações pontuais nos serviços base | Existência do script não comprova que todos os cenários passaram. |
| Reteste de `make infra-up` em 04/12 | Infra `afa8bf3`, Windows | Banco, réplica e montagem de rotas com correções confirmadas; ainda havia falha de boot do Redpanda/gateway, problemas de certificados no Git Bash e replicação assíncrona a avaliar | Registra execução real, mas em versão anterior. Não confundir com o portal público de 13/12. |
| Pacote BDSD + Infra de 10/12 | Infra `61d2afa`, BDSD `8648809`; sintaxe/configuração, exemplos locais, PostgreSQL local e borda AWS | **792 verificações: 741 passaram, 40 falharam, 6 bloqueadas e 5 pendentes** | Resultado misto, não 792 testes exclusivos da infraestrutura. O commit antecede a correção `ece3132`. |
| Ensaio de banco integrado dentro do pacote de 10/12 | PostgreSQL local descartável | README registra **376 verificações sem falhas**, incluindo permissões, concorrência e backup/restauração | Esse subtotal pertence ao pacote; não deve ser somado novamente às 792 verificações nem comprova RDS. |
| Rodadas diárias de 07 a 13/12 | Coletas HTTP, saúde, JWKS, personas, telas e verificações adicionais conforme o dia | Resultados detalhados abaixo; todas as sete evidências usaram o DNS bruto do ALB | Base para comparar o histórico com o reteste no domínio correto. |
| Reteste desta entrega em 13/12, 23:08 | Domínio oficial, TLS estrito, respostas de `app1`/`app2`, quatro personas | 39 requisições e 10 critérios próprios aprovados; uma pendência de URL na análise da suíte | Confirma a borda pública e os logins dentro do escopo documentado. |

Fontes: [auditoria histórica](../relatorio-final.md), [resultados estáticos](../static-results.json), [matriz de requisitos](../matriz-rastreabilidade.csv), [log do reteste de 04/12](../evidencias/2026-12-04-reteste-make-infra-up-afa8bf3-matheus-windows.log) e [pacote integrado de 10/12](../../qa-bdsd-infra/2026-12-10/README.md).

### Histórico das rodadas diárias de infraestrutura

Contagens extraídas de `resultado.json`, filtrando `grupo == infraestrutura`. A quantidade de verificações varia entre as rodadas; não é uma série de cobertura constante.

| Dia | Total | Passou | Falhou | Atenção | Inconclusivo | Saúde / JWKS no endereço usado |
|---|---|---|---|---|---|---|
| 07/12 | 4 | 3 | 0 | 1 | 0 | 200 / 200 |
| 08/12 | 4 | 3 | 0 | 1 | 0 | 200 / 200 |
| 09/12 | 5 | 3 | 0 | 2 | 0 | 200 / 200 |
| 10/12 | 5 | 3 | 0 | 1 | 1 | 200 / sem resposta HTTP no registro de JWKS |
| 11/12 | 12 | 2 | 3 | 5 | 2 | 403 / 403 |
| 12/12 | 4 | 0 | 1 | 2 | 1 | 403 / 403 |
| 13/12 | 12 | 2 | 3 | 5 | 2 | 403 / 403 |

Nas sete coletas, `certificado_valido` é falso no host ALB. De 07 a 10/12, os quatro logins retornaram 200; de 11 a 13/12, retornaram 403. A recusa de domínio observada nas evidências explica por que esses 403 não constituem, por si só, regressões de autenticação ou autorização dos serviços.

### Comparação das 12 verificações de 13/12

O [relatório oficial da rodada](../../../relatorios-diarios/2026-12-13/grupos/infraestrutura-2026-12-13.md) registra **RECUSADO**, com duas aprovações, três falhas, cinco alertas e dois resultados inconclusivos. A comparação abaixo é um parecer adicional baseado no reteste das 23:08; não substitui nem altera os arquivos históricos do repositório de QA.

| ID da verificação oficial | Resultado original | Parecer após comparar com o reteste | Evidência / limite |
|---|---|---|---|
| `aws` — ambiente no ar | Inconclusivo | **PASSOU** | Domínio oficial respondeu 200 com `READY`. No histórico houve resposta 403, não ausência de resposta. |
| `certificado` | Atenção | **PASSOU** | Cadeia confiável e hostname oficial validados. A descrição histórica “autoassinado” não corresponde ao erro registrado. |
| `semlogin:/.well-known/jwks.json` | Falhou, 403 | **PASSOU** | 200 com chave pública RSA/RS256 no domínio oficial. |
| `seg:headers-seguranca` | Atenção | **PASSOU** | `X-Content-Type-Options: nosniff` e `X-Frame-Options: SAMEORIGIN` em `/health/ready`. |
| `infrabd:http-para-https` | Passou | **PASSOU** | HTTP `/login` → HTTPS no domínio oficial, com 301. |
| `infrabd:componentes` | Falhou, zero serviços / campos `None` | **INCONCLUSIVO para o critério completo** | A prontidão pública declara banco, Redpanda e serviços `UP`, mas não enumera os nove serviços individualmente. |
| `infrabd:redpanda-quorum` | Falhou, `None/None` | **INCONCLUSIVO** | `redpanda: UP` não informa quantidade de brokers, ISR ou quórum. |
| `infrabd:latencia-health` | Passou, 667 ms | **PASSOU na amostra válida** | Seis respostas 200 de prontidão entre **545 e 584 ms**. O valor histórico media uma resposta 403 e não validava prontidão. |
| `infrabd:balanceamento` | Inconclusivo | **PASSOU na amostra** | `X-Served-By` identificou `app1` e `app2`; não foi realizado failover. |
| `infrabd:rota-inexistente` | Atenção, 403 | **PASSOU** | Onze respostas 404 JSON, sem redirecionamento. |
| `infrabd:hsts` | Atenção, ausente | **PASSOU** | HSTS esperado em 37/37 respostas HTTPS oficiais. |
| `infrabd:certificado` | Atenção | **PASSOU** | Mesma evidência de TLS do item `certificado`; o painel conta esse assunto duas vezes. |

**Síntese dessa comparação: 10 itens com evidência de aprovação e dois inconclusivos.** A contagem segue os 12 IDs do relatório oficial e inclui sua duplicata de certificado; não é uma nova execução integral da suíte nem um percentual de conformidade dos 55 requisitos. Os 10 critérios próprios em `avaliacao.json` são outra lista de critérios, com escopo diferente.

No pacote de 10/12, os itens `AWS-TLS`, `AWS-HSTS` e `AWS-ROUTE:/api/v1/rota-inexistente-qa` também encontram evidência favorável neste reteste. Os quatro bloqueios `AWS-LOGIN-1` a `AWS-LOGIN-4` foram superados quanto ao login por API com TLS válido. Troca de contexto, RBAC e isolamento entre tenants continuam fora da confirmação desta entrega. O total histórico de 792 verificações não foi recalculado como se todas tivessem sido reexecutadas.

## Pontos solicitados

| Verificação | Status do reteste | Evidência |
|---|---|---|
| Certificado HTTPS confiável e hostname correto | **PASSOU** | TLS 1.3, cadeia aceita, SAN `portal-b2b.printf-pedro.com.br`; 37 requisições ao domínio oficial com TLS validado. |
| Acesso HTTPS/JWKS que estava inconclusivo | **PASSOU** | `GET /.well-known/jwks.json` → 200, uma chave pública RSA/RS256, `kid` presente, sem material privado. |
| HSTS nas respostas HTTPS | **PASSOU** | `Strict-Transport-Security: max-age=31536000; includeSubDomains` em 37/37 respostas, incluindo 200, 301, 302, 401 e 404. |
| Rota inexistente da API responde 404/401, nunca 5xx | **PASSOU** | `GET /api/v1/rota-inexistente-qa` → 404 em JSON nas 11 consultas, sem `Location`; inclui acesso anônimo e as quatro personas. |
| URL base da suíte diária | **PENDENTE** | Linha 18 ainda usa o host ALB como fallback, e `aws.json` de 13/12 confirma seu uso efetivo. A configuração privada do agendamento não foi inspecionada. |

Os dois alertas de certificado citados na mensagem têm a mesma causa técnica. A tabela separa o certificado e o acesso ao JWKS para tornar o resultado verificável; não presume que existam duas falhas independentes de TLS.

## Evidências técnicas

### Certificado e DNS

| Campo | Resultado |
|---|---|
| CN / SAN | `portal-b2b.printf-pedro.com.br` |
| Emissor | Amazon — `Amazon RSA 2048 S21` |
| Início da validade | 10/12/2026 12:17:35 UTC |
| Fim da validade | 26/06/2027 13:17:35 UTC |
| Validação de confiança e hostname | Aceita, sem desabilitar a verificação |
| CNAME | `portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com` |
| IPv4 observados no momento | `3.20.146.157`, `18.190.79.196` |

Os dois IPv4 também foram consultados preservando o hostname oficial e o SNI: `/login` retornou 200 e a rota inexistente retornou 404 em ambos. Esses IPs são uma observação da rodada, não uma configuração recomendada para a suíte.

O controle negativo acessou o DNS bruto do ALB com validação habilitada e recebeu `ERR_TLS_CERT_ALTNAME_INVALID`, antes de uma resposta HTTP. Essa falha era esperada e reproduz o problema do coletor antigo. A evidência histórica registra `Hostname mismatch`; ela não demonstra certificado autoassinado.

### Rotas e cabeçalhos

| Método / rota | Resposta observada | Avaliação |
|---|---|---|
| `GET /` | 302 → `/login` | Redirecionamento normal do portal |
| `GET /login` | 200 | Portal acessível por HTTPS |
| `GET /health` e `/health/live` | 200, `status: UP` | Liveness acessível |
| `GET /health/ready` | 200, `status: READY` | Banco, Redpanda e serviços declarados `UP` pela prontidão pública |
| `GET /health/ready?full=true` | 200, resposta pública resumida | Não expõe detalhes internos nesta consulta |
| `GET /.well-known/jwks.json` | 200 | JWKS publicado |
| `GET /api/v1/rota-inexistente-qa` | 404 JSON | Catch-all observado nas duas instâncias |
| `GET /api/v1` e `/api/v1/` | 404 JSON | Ambas as variações cobertas |
| `GET /api/auth/me`, sem login | 401 | Rota BFF fora de `/api/v1/` continua atendendo |
| `GET /api/v1/auth/me`, sem login | 401 | Autenticação exigida |
| `GET /pedidos` | 301 → `/pedidos/` | Não expõe a porta interna `8080` nessa resposta |
| `GET http://.../login` | 301 → `https://portal-b2b.printf-pedro.com.br:443/login` | Redirecionamento HTTP → HTTPS correto |

Corpo observado na rota inexistente:

```json
{"error":"Not Found","message":"Rota de API nao encontrada"}
```

Foram registradas **39 requisições HTTP(S)**: 38 receberam resposta HTTP e uma falhou por TLS no controle negativo esperado. Nenhuma resposta HTTP foi 5xx. As 37 respostas HTTPS do domínio oficial continham o HSTS esperado. A amostragem de prontidão retornou `READY` em `app1` e `app2`.

### Uso do arquivo `.env`

O arquivo fornecido contém quatro conjuntos `QA_PERSONA_n_PERFIL`, `QA_PERSONA_n_EMAIL` e `QA_PERSONA_n_SENHA`. Ele auxilia testes autenticados, não a configuração ou administração da AWS. Não contém `QA_AWS_URL` nem credenciais de acesso à conta AWS.

As credenciais foram lidas diretamente do arquivo original e usadas em um login por perfil. Senhas, e-mails, cookies e valores de tokens não foram incluídos nas novas evidências. O arquivo original não foi copiado para o repositório.

| Persona | `POST /api/v1/auth/login` | `GET /api/v1/auth/me` com token | Rota inexistente com token |
|---|---|---|---|
| administrador | 200 | 200 | 404 |
| vendedor | 200 | 200 | 404 |
| comprador | 200 | 200 | 404 |
| transportador | 200 | 200 | 404 |

Os testes com token não trocaram contexto de empresa. Eles comprovam autenticação e o comportamento do catch-all; não validam permissões de negócio por contexto nem fluxos funcionais completos.

## Estado das issues no GitHub

A consulta à API pública nesta rodada retornou **17 issues, todas fechadas**, excluídos dois pull requests. Isso descreve o estado no GitHub; não representa um reteste integral das 17 issues.

| Issue relacionada | Estado no GitHub | Cobertura desta rodada |
|---|---|---|
| [#13 — acesso sem erro de certificado](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/issues/13) | Fechada | HTTPS do domínio oficial validado. Fluxo completo de Logística/UX não executado. |
| [#14 — endereço HTTPS oficial e alinhamento Identity](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/issues/14) | Fechada | Domínio, JWKS e autenticação verificados. VPS e tópicos Kafka não inspecionados diretamente. |
| [#19 — redirecionamento de pedidos e variável do frontend](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/issues/19) | Fechada | `/pedidos` redireciona para `/pedidos/`. Variáveis dos containers não inspecionadas. |

Nenhuma issue foi aberta, fechada ou comentada durante este trabalho.

## Ajuste necessário na suíte

A fonte consultada usa:

```python
BASE = os.environ.get("QA_AWS_URL", "https://portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com")
```

O arquivo [ajuste-url-suite.patch](ajuste-url-suite.patch) contém a alteração proposta do fallback para o domínio oficial. Ele se destina ao repositório de QA `AmandaBfa/AED---Processo-e-Artefato-SD-`, onde está o coletor. A aplicação foi validada com `git apply --check` sobre uma cópia temporária da fonte. A proposta acompanha este relatório como documentação; a alteração não foi aplicada ao coletor da suíte diária.

Como alternativa, o processo de coleta pode receber esta variável. Exemplo em PowerShell:

```powershell
$env:QA_AWS_URL = 'https://portal-b2b.printf-pedro.com.br'
```

Só adicionar essa variável ao arquivo de personas não garante efeito: `BASE` é lido de `os.environ`, e o parser de `.env.qa` do coletor utiliza apenas as personas. Se o agendamento já definir `QA_AWS_URL`, prevalecerá o valor configurado nele, mesmo após aplicar o patch.

A fonte também usa `httpx.Client(verify=False)` e contextos Playwright com `ignore_https_errors=True`. Embora tenha uma consulta separada com validação TLS habilitada, essas configurações não servem como prova de TLS nas demais chamadas. O reteste entregue aqui validou TLS em todas as chamadas HTTPS, incluindo o controle negativo. Para a suíte contínua, recomenda-se habilitar a validação também nos clientes principais e no navegador.

### Correções adicionais identificadas nos executores

**Alterar apenas a URL não basta para normalizar a suíte atual.** A resposta pública observada tem este formato:

```json
{"status":"READY","checks":{"database":"UP","redpanda":"UP","services":"UP"}}
```

| Arquivo / comportamento atual | Efeito observado ou identificado por leitura | Ajuste necessário |
|---|---|---|
| `coletar_aws.py`, linha 18 | Usa o host ALB; a rodada de 13/12 recebeu “Use o dominio oficial” | Configurar o domínio oficial e registrar a URL efetivamente usada. |
| `testes_infra_bd.py`, bloco de saúde | Espera `checks.services` como mapa e `database`/`redpanda` como objetos; no formato público são strings | Validar status HTTP e schema antes de acessar campos; aceitar o resumo público para prontidão e marcar detalhes não expostos como inconclusivos. A leitura indica risco de erro de atributo ao trocar somente a URL. |
| `gerar_relatorios.py`, normalização da saúde | Também espera `.items()` em serviços e `.get()` no banco/Redpanda | Adaptar o gerador ao schema público; com strings `UP`, a leitura do código indica que ele pode abortar a geração. Esse caminho não foi executado nesta revisão. |
| `testes_infra_bd.py`, balanceamento | Procura `node` no JSON, ausente na saúde pública sanitizada | Usar o `X-Served-By` disponível na resposta; amostrar mais de uma conexão e distinguir distribuição de failover. |
| `testes_infra_bd.py`, latência | Conta tempo menor que dois segundos sem exigir HTTP 200 e `READY` | Validar sucesso e prontidão antes de aprovar tempo de resposta. O histórico aprovou o tempo de uma resposta 403. |
| `gerar_relatorios.py`, disponibilidade | Ausência do campo de saúde vira “AWS não respondeu”, mesmo havendo HTTP 403 | Registrar que houve resposta e classificar recusa de domínio como configuração incorreta da coleta. |
| `gerar_relatorios.py`, certificado | Qualquer `certificado_valido == false` recebe texto de certificado autoassinado | Preservar a causa real: hostname incompatível, expiração, cadeia inválida ou falha de rede. |
| Coletor e teste de infraestrutura | Geram `certificado` e `infrabd:certificado` para o mesmo problema | Consolidar a verificação ou explicitar a duplicação para não tratar os dois alertas como defeitos independentes. |

O gateway e o agregador de saúde analisados removem detalhes internos da resposta pública e não liberam esses detalhes só por `?full=true`. Portanto, a suíte não deve exigir exposição pública de hosts, IPs ou portas internos para aprovar a borda. A confirmação dos nove serviços e do quórum deve usar evidências internas autorizadas, separadas da coleta pública.

### Pendências para aceite integral

- Reexecutar a rodada diária no domínio oficial após adaptar os parsers, a validação TLS e a classificação dos erros; gerar novos resultados e relatórios, mantendo a trilha histórica.
- Obter evidência interna dos nove serviços, da quantidade de brokers e do quórum real. A prontidão pública `UP` não atende sozinha a esse detalhe do critério.
- Reexecutar os testes locais e estáticos aplicáveis no commit atual. As 28 falhas estáticas de 30/11 e as falhas dos exemplos locais de 10/12 são históricas; não foram todas reconfirmadas nem encerradas por este reteste.
- Completar os cenários ainda pendentes no pacote integrado: carga/SLOs, failover/replicação, recuperação/RPO/RTO, mensageria real/ISR/DLT/Schema Registry e permissões efetivas no RDS. A aprovação do backup/restauração em PostgreSQL local não confirma recuperação na AWS.
- Validar seleção de contexto, RBAC, isolamento entre tenants, fluxos de negócio e os cenários visuais no domínio correto. Nesta entrega, o `.env` confirmou os quatro logins e `/auth/me`, sem troca de contexto.

O parecer atual aprova os comportamentos públicos retestados e mantém o aceite global pendente. Não há base para promover toda a matriz de 55 requisitos a “Atendido” ou declarar encerradas todas as falhas do kit.

## Relação com o relatório de 10/12

O Markdown de 10/12 lista cinco verificações: três passaram, uma ficou em atenção (certificado) e uma inconclusiva (JWKS). Nessa versão do documento, HSTS e rota inexistente não aparecem como verificações próprias. A análise ampliada do repositório encontrou esses testes em `testes_infra_bd.py` e nos relatórios de 11 e 13/12. Também encontrou o pacote integrado de 10/12 que já havia exercitado esses dois comportamentos no host ALB. A comparação foi atualizada para incluir essas fontes, mantendo o resultado original de cada rodada.

A prontidão atual pública informa Redpanda `UP`, mas não informa a quantidade de brokers. Portanto, este reteste não reconfirma a contagem histórica de 3/3 brokers. A afirmação de `READY` provém da API pública, não de acesso direto a banco, brokers ou EC2.

## Arquivos e reprodução

- [evidencias/reteste.json](evidencias/reteste.json): respostas resumidas, horários UTC, certificado, DNS, cabeçalhos e resultados por persona.
- [evidencias/avaliacao.json](evidencias/avaliacao.json): avaliação automática, com **10 critérios aprovados e uma pendência de configuração da suíte**.
- [evidencias/comparacao-suite-qa.json](evidencias/comparacao-suite-qa.json): mapeamento dos 12 IDs oficiais, resultados originais, parecer do reteste, histórico de sete dias, contagens estáticas/integradas e hashes das fontes consultadas.
- [comparar-suite-qa.cjs](comparar-suite-qa.cjs): reproduz a comparação a partir do clone de QA e das evidências locais, sem chamadas de rede ou execução dos testes externos.
- [Resultado diário de 13/12](../../../relatorios-diarios/2026-12-13/resultado.json), [aws.json](../../../relatorios-diarios/2026-12-13/evidencias/aws.json), [infra-bd.json](../../../relatorios-diarios/2026-12-13/evidencias/infra-bd.json) e [seguranca.json](../../../relatorios-diarios/2026-12-13/evidencias/seguranca.json): evidências históricas já versionadas no repositório de QA.
- [retestar-infra.cjs](retestar-infra.cjs): coletor com módulos padrão do Node.js, sem instalar dependências.
- [avaliar-evidencias.cjs](avaliar-evidencias.cjs): aplica os critérios às evidências salvas e retorna erro se houver falha nos testes.
- [fontes/coletar_aws.py](fontes/coletar_aws.py), [relatório histórico](../../../relatorios-diarios/2026-12-10/grupos/infraestrutura-2026-12-10.md), [evidência histórica](../../../relatorios-diarios/2026-12-10/evidencias/aws.json) e [resumo das issues](fontes/github-issues.json): snapshot histórico do coletor, evidências versionadas e resumo das issues consultadas sem os corpos dos comentários.
- [manifesto-sha256.txt](manifesto-sha256.txt): hashes dos arquivos desta entrega, exceto o próprio manifesto.

Para repetir a coleta, execute na raiz do repositório de QA, com Node.js e Git disponíveis. O coletor procura o clone de infraestrutura ao lado do clone de QA; para outro caminho, defina `QA_INFRA_ROOT`. Informe um arquivo de personas mantido fora do Git:

```powershell
node .\docs\portal-b2b-kit-infra\reteste-2026-12-13\retestar-infra.cjs 'C:\caminho-privado\env.qa'
node .\docs\portal-b2b-kit-infra\reteste-2026-12-13\avaliar-evidencias.cjs
node .\docs\portal-b2b-kit-infra\reteste-2026-12-13\comparar-suite-qa.cjs
```

A execução substitui os JSONs de evidências da pasta; preserve uma cópia se desejar comparar rodadas e recalcule o manifesto após executar. O script de avaliação utiliza também a cópia histórica do coletor em `fontes/`; sua pendência descreve essa cópia, não uma nova consulta ao agendamento. O comparador usa o clone de QA e registra seu SHA. Os horários do reteste nos JSONs são UTC, correspondentes a 13/12 no horário de São Paulo; os registros históricos preservam os fusos das fontes.

## Limites do parecer

Parecer restrito ao comportamento público observado no reteste e à revisão do código e das evidências versionadas. A versão efetivamente implantada não foi identificada por SHA; o comportamento em execução é compatível com as correções analisadas. Nesta revisão não houve nova execução HTTP, deploy, alteração de infraestrutura, escrita de dados de negócio, carga, inspeção autenticada da conta AWS ou teste visual em navegador. Nenhum script externo de instalação, criação de demanda, banco, publicação ou agendamento foi executado. Esta entrega adiciona o relatório, evidências resumidas e executores de reprodução em `docs/portal-b2b-kit-infra/reteste-2026-12-13/`. O código da suíte diária e os resultados históricos permanecem como foram analisados. O clone de infraestrutura não foi alterado.

## Fontes externas

- [Repositório de infraestrutura](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra).
- [Repositório de QA no commit analisado](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/tree/3c9628da334351e57c6af3b8f1dd1cc7364b428b).
- [Relatório de infraestrutura de 13/12 no commit analisado](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/blob/3c9628da334351e57c6af3b8f1dd1cc7364b428b/relatorios-diarios/2026-12-13/grupos/infraestrutura-2026-12-13.md).
- [Pacote integrado BDSD/Infra de 10/12 no commit analisado](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/blob/3c9628da334351e57c6af3b8f1dd1cc7364b428b/docs/qa-bdsd-infra/2026-12-10/README.md).
- [Commit de HSTS e catch-all](https://github.com/Printf-PedroCardoso/portal-b2b-kit-infra/commit/ece31328851e24a712a647d954f2a4ae4d89954e).
- [Coletor diário de QA](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/blob/main/qa-diario/coletar_aws.py).
- [Relatório de 10/12/2026](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/blob/main/relatorios-diarios/2026-12-10/grupos/infraestrutura-2026-12-10.md).
- [Evidência AWS de 10/12/2026](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/blob/main/relatorios-diarios/2026-12-10/evidencias/aws.json).
