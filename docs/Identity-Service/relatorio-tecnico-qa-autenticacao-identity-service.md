# Relatório Técnico de QA — Autenticação (Identity-Service)

**Disciplina:** Sistemas Distribuídos · **Sistema:** Portal B2B Distribuído · **Grupo:** Testes / QA
**Equipe de QA responsável:** Kayky Momoli e Gabriel Jonas Lucio
**Entrega avaliada:** Autenticação (Equipe A) — contato: Matheus Alves da Costa
**Repositório e commit testado:** [`Matheus-Allvz/Identity-Service@5e43fcb`](https://github.com/Matheus-Allvz/Identity-Service/tree/5e43fcbc7a4c5fda9ef8268efd00a5fa6c75837a) (branch `main`, 30/11/2026 12:03, o mais recente na data do teste)
**Data da execução:** 30/11/2026

---

## 1. Resumo executivo

| Frente | Resultado |
|---|---|
| Suíte automatizada do próprio grupo (xUnit + Testcontainers) | **476/476 aprovados** (265 de integração + 211 de aceitação), depois de corrigir duas limitações do ambiente de execução do QA (§4.2) |
| Testes caixa-preta do QA na API (18 casos) | **17 aprovados, 1 reprovado** (DT-08) |
| Verificações estáticas do QA (11 casos) | **6 aprovados, 5 reprovados** (todos de segurança e configuração) |
| Rastreabilidade | 15 módulos e **109 critérios de aceitação**, todos com teste. Especificação congelada íntegra (23/23 arquivos conferem com `spec.sha256`) |

**Parecer:** a parte funcional da autenticação está **conforme a especificação**. Login, bloqueio, sessão, refresh com detecção de reuso, troca de contexto, logout, RBAC e client credentials se comportaram como os critérios de aceitação descrevem, tanto na suíte do grupo quanto nos nossos testes independentes. Tokens forjados (`alg none`, HS256 assinado com a chave pública, payload adulterado) foram todos recusados.

O serviço é **reprovado em segurança operacional** por quatro achados que não dependem da lógica de negócio:

| ID | Severidade | Achado |
|---|---|---|
| A-01 | **Crítica** | Chave privada RSA de assinatura dos tokens versionada no `docker-compose.yml`, o mesmo arquivo que o `deploy.sh` usa no servidor |
| A-02 | **Alta** | `deploy.sh` aplica o `seed-demo.sql` no servidor público. A senha das personas, inclusive a do `PLATFORM_ADMIN`, está publicada no repositório |
| A-03 | **Média** | Erro `ERR-AUTH-002` devolve no `detail` a exceção completa do .NET, com stack trace |
| A-04 | **Baixa** | Senha do PostgreSQL literal no `docker-compose.yml`; todas as personas e contas de serviço compartilham o mesmo hash e sal |

## 2. Objetivo e escopo

Verificar se o Identity-Service atende ao seu documento de requisitos (Especificação Modular v2, `Etapa2/spec-v2`, Gate 4 congelado) e às melhorias pós-MVP documentadas (`Docs/Especificacao-Melhorias-Pos-MVP.md`), conforme a divisão de QA: *revisar os requisitos e testar login, emissão e validação de token, acesso sem credenciais e permissões por perfil*.

**Dentro do escopo:** endpoints EP-01 a EP-10, EP-11 (`/auth/me`), EP-12 (`/auth/token`) e `/auth/introspect`; configuração de build e deploy versionada no repositório.

**Fora do escopo:** o ambiente público do grupo (`identity.matheus-alves.dev`) e a AWS. Nenhum teste foi executado contra eles; os achados A-01 e A-02 vêm da análise do código e dos scripts de deploy. Integração com os serviços de outros grupos não foi testada.

## 3. Componentes analisados

| Componente | Conteúdo |
|---|---|
| `src/IdentityService` | .NET 10, 17 módulos (M00 a M16), PostgreSQL 17.6 com RLS, Redis 7.4.6, Kafka 3.9.1 |
| `Etapa2/spec-v2` | Especificação v2: núcleo, dados, contratos e 15 módulos com 109 CAs em Gherkin |
| `tests/IdentityService.Tests` | 265 testes de integração por CA (Testcontainers) |
| `tests/IdentityService.Acceptance` | 211 testes de aceitação por fase (F00 a F03) |
| `docker-compose*.yml`, `Dockerfile`, `deploy.sh`, `.github/workflows` | Build, infraestrutura local e deploy blue/green |
| `seed-demo.sql`, `pages/js/personas.js` | Dados e credenciais de demonstração |

## 4. Ambiente utilizado

### 4.1 Máquina

Windows 11 Pro 10.0.26200, Docker Desktop 29.5.3 (16 CPUs, 16 GB), Python 3.13.5. O .NET SDK não está instalado na máquina: a suíte do grupo rodou dentro do contêiner oficial `mcr.microsoft.com/dotnet/sdk:10.0.402` (a versão fixada em `global.json`), com o socket do Docker montado para o Testcontainers.

O serviço para os testes caixa-preta subiu pelo caminho documentado no `deploy.sh`: `docker-compose.infra.yml` (PostgreSQL, Redis, Kafka) + slot `identity-service-blue` em `127.0.0.1:8081` + `seed-demo.sql`. Script: [`subir-ambiente-identity.sh`](subir-ambiente-identity.sh).

### 4.2 Limitações do ambiente encontradas e contornadas

| Execução | Sintoma | Causa | Correção |
|---|---|---|---|
| 1ª da suíte de integração | 264/265; falha em `CA_14_8` | O teste chama o executável `docker` para pausar o Kafka, e a imagem do SDK não tem o cliente | Reexecutado com `docker.io` instalado no contêiner: **aprovado** ([`CA_14_8_rerun.trx`](evidencias/CA_14_8_rerun.trx)) |
| 1ª da suíte de aceitação | 125/211; as 86 falhas com `0.0.0.0 ... cannot be used as a target address ([::]:8080)` | A imagem do SDK define `ASPNETCORE_HTTP_PORTS=8080`, que se sobrepõe ao `UseKestrel(0)` da fixture | Reexecutada com a variável removida: **211/211** |

Nenhuma dessas falhas é defeito do serviço. Fica a **sugestão ao grupo** de documentar no `70-ambiente-teste.md` que a suíte precisa do cliente `docker` no PATH e não pode rodar com `ASPNETCORE_HTTP_PORTS` definido.

## 5. Metodologia

1. **Revisão de requisitos e rastreabilidade:** extração dos 109 CAs das especificações dos módulos e conferência de que cada um tem teste com o nome `CA_<nn>_<m>`.
2. **Execução da suíte do grupo** sem alterar o código, com registro em TRX.
3. **Testes caixa-preta independentes (DT-xx):** 18 casos escritos pelo QA a partir dos contratos, executados por HTTP contra o serviço em contêiner. Incluem casos que a suíte do grupo não cobre: tokens forjados por confusão de algoritmo, enumeração por tempo de resposta e inspeção do corpo dos erros.
4. **Verificações estáticas (ST-xx):** integridade da especificação, mapeamento de endpoints, parâmetros criptográficos, segredos versionados e scripts de deploy.

Critério: **ATENDIDO** quando todos os testes ligados ao requisito passam; **NÃO ATENDIDO** quando algum falha.

## 6. Requisitos e plano de testes

A matriz completa está em [`matriz-rastreabilidade.csv`](matriz-rastreabilidade.csv). Resumo da cobertura caixa-preta do QA:

| Área (pedido da divisão de QA) | Casos do QA |
|---|---|
| Login | DT-03 sucesso e normalização do e-mail · DT-04 e DT-05 enumeração por resposta e por tempo · DT-06 validação de entrada (400/405/404/413/415/422) · DT-13 bloqueio após 5 falhas |
| Emissão e validação de token | DT-02 JWKS · DT-03 claims, `exp − iat = 900`, `kid` · DT-07 tokens forjados · DT-09 `/auth/me` · DT-15 rotação e reuso de refresh · DT-18 introspect |
| Acesso sem credenciais | DT-07 sem token e token inválido · DT-08 formato do erro · DT-14 token após logout |
| Permissões por perfil | DT-10 contexto sem vínculo · DT-11 utilizador comum sem acesso a tenants, status e impersonation · DT-12 suspensão pelo `PLATFORM_ADMIN` · DT-16 e DT-17 tokens de serviço |

## 7. Resultados

### 7.1 Suíte do grupo

| Projeto | Aprovados | Duração | Evidência |
|---|---|---|---|
| `IdentityService.Tests` | 265/265 (264 + `CA_14_8` na reexecução) | 2,9 min | [`IdentityService.Tests.trx`](evidencias/IdentityService.Tests.trx), [`CA_14_8_rerun.trx`](evidencias/CA_14_8_rerun.trx) |
| `IdentityService.Acceptance` | 211/211 | 53 s | [`IdentityService.Acceptance.trx`](evidencias/IdentityService.Acceptance.trx) |

Por módulo, todos os 15 tiveram 100% dos testes de CA aprovados (ver matriz).

### 7.2 Testes caixa-preta do QA

| ID | Caso | Critério | Resultado |
|---|---|---|---|
| DT-01 | Health live e ready | CA-15.2 | ✅ |
| DT-02 | JWKS público, RS256, ignora query | CA-11.1 | ✅ |
| DT-03 | Login com e-mail normalizado: tokens, claims e cabeçalhos sem cache | CA-01.1, RNF-03 | ✅ |
| DT-04 | Senha errada e e-mail inexistente com resposta idêntica | CA-01.3 | ✅ |
| DT-05 | Tempo não revela se o e-mail existe (249 ms × 211 ms, razão 1,18) | CA-01.3, RNF-01 | ✅ |
| DT-06 | Validação de entrada: 10/10 casos com status e código corretos | CA-01.2, CA-15.3 | ✅ |
| DT-07 | Sem token, lixo, payload adulterado, `alg none`, HS256 com a chave pública → 401 | CA-15.1 | ✅ |
| DT-08 | Erro em RFC 9457 sem detalhes internos | 10-nucleo §3.4 | ❌ |
| DT-09 | `/auth/me` devolve as claims do token; sem token → 401 | CA-QW02.2, CA-QW02.4 | ✅ |
| DT-10 | Troca para SINGLE; tenant sem vínculo → 403 `ERR-CTX-001` | CA-02.1, CA-02.4 | ✅ |
| DT-11 | Utilizador comum: criar tenant e alterar status → 403 `ERR-CTX-007`; impersonate → 403 `ERR-AUTH-010` | CA-07.6, CA-10.3, CA-06.2 | ✅ |
| DT-12 | Suspensão → login com senha correta 403 `ERR-AUTH-004`; reativação libera | CA-10.1, CA-01.6, CA-13.1 | ✅ |
| DT-13 | 5 senhas erradas bloqueiam; senha correta continua 401; `PLATFORM_ADMIN` desbloqueia | CA-01.4, CA-13.1 | ✅ |
| DT-14 | Logout 204; token revogado → 401; corpo com propriedades → 400 | CA-05.1, CA-05.3, CA-05.5 | ✅ |
| DT-15 | Refresh roda; reuso do antigo → 401 `ERR-AUTH-006` e revoga a família | CA-04.1, CA-04.3 | ✅ |
| DT-16 | Client credentials emite `token_use = service`; segredo errado → 401; `grant_type=password` → 400 | CA-NEW06.1, .3, .4 | ✅ |
| DT-17 | Token de serviço recusado pelo próprio Identity | CA-NEW06.6 | ✅ |
| DT-18 | Introspect: válido `active: true`, inválido `active: false` | CA-NEW06.7 | ✅ |

Evidência: [`dynamic-results-identity.json`](evidencias/dynamic-results-identity.json).

### 7.3 Verificações estáticas

| ID | Verificação | Resultado |
|---|---|---|
| ST-01 | Especificação congelada confere com `spec.sha256` (23 arquivos) | ✅ |
| ST-02 | Os 10 endpoints do contrato estão mapeados | ✅ |
| ST-03 | Argon2id `m=19456, t=2, p=1` | ✅ |
| ST-04 | Validação do token exige emissor, audiência, RS256 e tolerância de relógio zero | ✅ |
| ST-05 | 109/109 CAs com teste automatizado | ✅ |
| ST-06 | Nenhuma chave privada versionada | ❌ |
| ST-07 | `docker-compose.yml` sem senhas literais | ❌ |
| ST-08 | Portas publicadas só em `127.0.0.1` | ✅ |
| ST-09 | `deploy.sh` não aplica o seed de demonstração | ❌ |
| ST-10 | Seed sem segredo compartilhado entre contas | ❌ |
| ST-11 | Erros não incluem o texto da exceção | ❌ |

Evidência: [`static-results-identity.json`](evidencias/static-results-identity.json).

## 8. Achados

### A-01 — Chave privada de assinatura versionada (Crítica)
**Onde:** `docker-compose.yml` (âncora `x-app-environment`, variável `JWT_RSA_PRIVATE_KEY_PEM`) e `Etapa2/spec-v2/evidencias/env70/tests/IdentityService.Tests/Cunhagem.cs`.
**Impacto:** o `deploy.sh`, executado no servidor pelo workflow `deploy-vps.yml`, sobe o serviço com esse `docker-compose.yml`. Se o servidor usa essa chave, qualquer pessoa com acesso ao repositório consegue emitir tokens RS256 válidos para qualquer utilizador, tenant ou papel, inclusive `PLATFORM_ADMIN`. Os outros microsserviços validam pelo JWKS e aceitariam esses tokens.
**Não verificado pelo QA:** se o servidor público usa de fato essa chave. **Pedido ao grupo:** confirmar comparando o `n` do JWKS público com o da chave versionada.
**Recomendação:** gerar uma chave nova, guardá-la como segredo (GitHub Secrets, Secrets Manager ou arquivo fora do repositório), remover a chave do `docker-compose.yml` e tratar a atual como comprometida, já que ela continua no histórico do Git.

### A-02 — Contas de demonstração com senha pública no servidor (Alta)
**Onde:** `deploy.sh` (passo final aplica `seed-demo.sql`); senha `SenhaForte@2026!` em `pages/js/personas.js` e em `Docs/Guia-Consumo-Testes-B2B.md`.
**Impacto:** o servidor público passa a ter cinco personas com senha conhecida, inclusive `platform-admin@agrobrasil.com.br` com `PLATFORM_ADMIN`, que pode suspender utilizadores e tenants. As contas de serviço `order-service` e `catalog-service` usam a mesma senha como `client_secret` (ST-10), contrariando a RN-NEW06.2 (segredo com ≥ 256 bits de entropia).
**Recomendação:** aplicar o seed só em ambiente local e de testes; no servidor, criar contas com senhas e segredos próprios fora do repositório. Se o seed for necessário para a demonstração da disciplina, retirar o `PLATFORM_ADMIN` dele.

### A-03 — Detalhes internos no corpo do erro (Média)
**Onde:** `src/IdentityService/Modules/M00Transversal/Middleware/AuthContextMiddleware.cs`, linhas 89 e 90: `detail = validationResult.Exception?.ToString()`.
**Reprodução (DT-08):** `GET /api/v1/auth/me` com um token válido cujo payload foi alterado. A resposta 401 `ERR-AUTH-002` traz no `detail` cerca de 1,3 KB com o tipo da exceção (`SecurityTokenInvalidSignatureException`), o código `IDX10511`, o `kid`, o `InternalId` da chave e três linhas de stack trace.
**Impacto:** expõe a biblioteca, a versão do comportamento e detalhes da chave a quem sonda a API; contraria o formato de erro uniforme do contrato.
**Recomendação:** usar a mensagem fixa "Token de acesso ausente, inválido, expirado ou revogado" e registrar a exceção só no log, junto com o `correlation_id`.

### A-04 — Segredos literais e segredo compartilhado (Baixa)
Senha do PostgreSQL `identity-test` literal no `docker-compose.yml` (ST-07). As 5 personas e as 2 contas de serviço usam o mesmo hash Argon2id com o mesmo sal (ST-10). Recomendação: ler as senhas de variáveis de ambiente ou de um `.env` fora do Git e gerar um sal por conta.

### Observação — workflow de deploy
`deploy-vps.yml` conecta por SSH com `StrictHostKeyChecking=no` e tem IP e usuário padrão escritos no arquivo. Não é falha de requisito, mas deixa a conexão sujeita a interceptação. Sugestão: fixar a chave do host em `known_hosts` por segredo.

## 9. Conclusão

| Pedido da divisão de QA | Situação |
|---|---|
| Revisar os requisitos | ✅ Especificação íntegra, rastreável e totalmente coberta por testes |
| Testar login | ✅ |
| Emissão e validação de token | ✅ funcional · ❌ chave de assinatura exposta (A-01) |
| Acesso sem credenciais | ✅ recusado corretamente · ❌ erro vaza detalhes internos (A-03) |
| Permissões por perfil | ✅ funcional · ❌ `PLATFORM_ADMIN` de demonstração no servidor (A-02) |

**Recomendação ao grupo de Autenticação:** corrigir A-01 e A-02 antes da integração final com os outros grupos. Os dois são mudanças de configuração e não exigem alterar a lógica do serviço. A-03 é uma linha de código. Depois das correções, o QA reexecuta `qa-static-checks-identity.py` e `qa-dynamic-tests-identity.py` no novo commit.

### 9.1 Registro da execução de 30/11/2026

| Etapa | Resultado |
|---|---|
| Conferência da versão mais recente nas origens | `5e43fcb` é o último commit da `main` do Identity-Service; a main do QA ainda aponta para `a763ed5` (atualização pendente no PR #6) |
| Rastreabilidade e verificações estáticas | 109 CAs mapeados; 6/11 verificações aprovadas |
| Suíte de integração do grupo | 1ª execução 264/265 (limitação do ambiente); reexecução do `CA_14_8` aprovada → 265/265 |
| Suíte de aceitação do grupo | 1ª execução 125/211 (limitação do ambiente); reexecução 211/211 |
| Ambiente local para testes caixa-preta | Infraestrutura + slot blue + seed subiram saudáveis em `127.0.0.1:8081` |
| Testes caixa-preta do QA | 1ª execução 16/18: DT-08 (achado real) e DT-09 (expectativa errada do QA, corrigida pelo contrato EP-11) → 17/18 |

### 9.2 Próximos passos

1. **Grupo de Autenticação:** confirmar se o servidor público usa a chave do `docker-compose.yml` (A-01) e informar o commit com as correções de A-01 a A-04.
2. **QA:** reexecutar os scripts no commit corrigido e atualizar esta matriz.
3. **QA (2ª rodada, opcional):** testes caixa-preta dos fluxos que hoje só têm a suíte do grupo: criação de tenant e vínculo de membro (M-04, M-05), suspensão de tenant (M-12), impersonation com sucesso e `MACRO_GROUP` (M-06, M-03), eventos no Kafka (M-14) e isolamento RLS por SQL (M-13).

## 10. Reprodução

Pré-requisitos: Docker com Compose v2, Python 3, Git.

```bash
git clone https://github.com/Matheus-Allvz/Identity-Service && cd Identity-Service
git checkout 5e43fcb

# Verificações estáticas
python -I /caminho/qa-static-checks-identity.py . static-results-identity.json

# Suíte do grupo, sem instalar o .NET (ver §4.2)
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock -v "$PWD:/src" -w /src \
  -e TESTCONTAINERS_HOST_OVERRIDE=host.docker.internal --add-host host.docker.internal:host-gateway \
  mcr.microsoft.com/dotnet/sdk:10.0.402 bash -c \
  "apt-get update -qq && apt-get install -y -qq docker.io && \
   dotnet test tests/IdentityService.Tests -c Release && \
   env -u ASPNETCORE_HTTP_PORTS dotnet test tests/IdentityService.Acceptance -c Release"

# Testes caixa-preta (sobe o ambiente local, roda e derruba)
bash /caminho/subir-ambiente-identity.sh "$PWD"
python -I /caminho/qa-dynamic-tests-identity.py http://127.0.0.1:8081 dynamic-results-identity.json
bash /caminho/subir-ambiente-identity.sh "$PWD" down
```

Os testes caixa-preta alteram o estado do ambiente local (bloqueiam, suspendem e reativam personas). **Não devem ser executados contra o ambiente público do grupo.**

## Arquivos desta pasta

| Arquivo | Conteúdo |
|---|---|
| `relatorio-tecnico-qa-autenticacao-identity-service.md` e `.pdf` | Este relatório, em Markdown e em PDF |
| `matriz-rastreabilidade.csv` | Requisito, prioridade, status, CAs, testes do QA e evidência |
| `qa-static-checks-identity.py` | 11 verificações estáticas (somente leitura) |
| `qa-dynamic-tests-identity.py` | 18 testes caixa-preta (só biblioteca padrão do Python) |
| `subir-ambiente-identity.sh` | Sobe e derruba o ambiente local de teste |
| `evidencias/` | TRX da suíte do grupo, JSON e logs das execuções do QA |
