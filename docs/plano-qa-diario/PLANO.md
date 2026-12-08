# Plano de QA diário automatizado — Portal B2B

Período: 08/12/2026 a 18/12/2026. Um relatório por dia para cada grupo e um consolidado para o professor.

Levantamento feito em 07/12/2026, por volta das 23h. Os itens marcados como **verificado** foram conferidos no código ou no ambiente da AWS. Os marcados como **a confirmar** dependem de outro grupo ou de login.

---

## Etapa 1 — Mapa dos grupos e microsserviços

São 8 grupos externos ao QA e 9 microsserviços de domínio, mais o frontend e o banco.

| Grupo | Repositório | Microsserviços / peças | Dupla de QA |
| --- | --- | --- | --- |
| Autenticação | Matheus-Allvz/Identity-Service | `usuarios-service` (.NET) | Kayky e Gabriel |
| Fornecimento e Produtos | davicalvarenga/Sistema-MicServ-SD | `produtos-service`, `fornecimentos-service` | Kayky e Gabriel |
| Mercado, Negociação e Pedidos | brunnoalexcson/portal-b2b-mercado-negociacao-pedidos | `mercado-service`, `negociacao-service`, `pedidos-service` | Igor S. e Igor B. |
| Compra e Demanda | LuccaStuart/portal-b2b-compra-demanda | `demanda-service` | Igor S. e Igor B. |
| Logística/Transporte | ArrozbR/portal-b2b-logistica-transporte | `logistica-service`, `transportadoras-service` | Lavínia e Nicole |
| UX/UI | HugoParzival007/portal-b2b-UI-UX | frontend | Lavínia e Nicole |
| Banco de Dados | zzMaverick/BDSD | modelo único `portal_b2b` (PostgreSQL 17, RDS) | Amanda, Antonio e Matheus |
| Infraestrutura | Printf-PedroCardoso/portal-b2b-kit-infra | gateway, Redpanda (Kafka), observabilidade, Terraform AWS | Amanda, Antonio e Matheus |

**Verificado:** todos os grupos com microsserviço têm workflow de deploy na AWS de integração, e os últimos deploys deram certo entre 06/12 e 07/12. Ou seja, na AWS roda o código de cada grupo, não o código provisório do kit.

### Requisitos por grupo

Cada grupo escreveu os próprios requisitos (RF, RNF, RN, CA), e a Infraestrutura escreveu um documento geral do portal (`docs/03-REQUISITOS-PORTAL-B2B-v1.0.md`) que cobre todos os serviços. As matrizes que o QA já montou são o ponto de partida:

| Grupo | Matriz de rastreabilidade do QA | Linhas |
| --- | --- | --- |
| Mercado, Negociação e Pedidos | `docs/portal-b2b-mercado-negociacao-pedidos/matriz-de-rastreabilidade.csv` | 160 |
| Banco de Dados | `docs/BDSD/matriz-de-rastreabilidade.md` | ~70 |
| Compra e Demanda | `docs/portal-b2b-compra-demanda/matriz-de-rastreabilidade.csv` | 66 |
| UX/UI | `docs/portal-b2b-UI-UX/matriz-de-rastreabilidade.csv` | 65 |
| Infraestrutura | `docs/portal-b2b-kit-infra/matriz-rastreabilidade.csv` | 54 |
| Logística/Transporte | `docs/portal-b2b-logistica-transporte/matriz-de-rastreabilidade.csv` | 23 |
| Autenticação | `docs/Identity-Service/matriz-rastreabilidade.csv` | 22 |
| Fornecimento e Produtos | — | **sem matriz** |

**Tarefa:** juntar tudo num inventário único (`inventario-requisitos.csv`) com as colunas: grupo, serviço, id original, texto, tipo (funcional, não funcional, regra), critério de aceitação, como testar, automatizável (sim/não), e status no último relatório. Fornecimento e Produtos precisa de matriz própria antes.

---

## Etapa 2 — Requisitos duplicados ou em conflito

Fontes prováveis de duplicação, para revisar no inventário:

1. **Documento geral da Infra × requisitos de cada grupo.** O `03-REQUISITOS-PORTAL-B2B` descreve os 9 serviços, e cada grupo descreve o seu. O mesmo requisito pode estar escrito duas vezes, com critérios diferentes.
2. **Banco de Dados × serviços.** As regras de integridade (por exemplo, CNPJ como texto, estados de pedido) estão no BDSD e também nos serviços.
3. **Login.** Autenticação define papéis e escopos; Logística, Pedidos e Demanda têm regras de permissão próprias que precisam bater com as de Autenticação.
4. **Eventos (Kafka).** O mesmo evento (por exemplo, `produto_cadastrado`, `fornecimento_criado`) aparece no produtor e no consumidor, às vezes com esquemas diferentes.
5. **Frontend.** UX/UI tem um frontend próprio e a Infra publica outro (`frontends`).

**Regra proposta:** quando houver duplicata, vale o requisito do grupo dono do serviço e o outro vira referência cruzada. Quando houver **conflito** (os dois dizem coisas diferentes), não decidimos: vira pendência no relatório para os dois grupos.

---

## Etapa 3 — Tipos de teste por tipo de peça

| Peça | Testes automatizáveis | Ferramenta |
| --- | --- | --- |
| Microsserviço (API REST) | Saúde (`/health/ready`), contrato de API (rotas, códigos de status, formato de resposta), regras de negócio por requisição, acesso sem login (deve dar 401) e com perfil errado (deve dar 403) | Python + `pytest` + `httpx` |
| Eventos entre serviços | Criar algo num serviço e conferir se o outro reagiu (por exemplo, cadastrar produto e ver se aparece no mercado) | `pytest`, com espera e tempo-limite |
| Autenticação | Login de cada perfil, troca de empresa/escopo, token vencido, senha errada, bloqueio | `pytest` |
| Banco de Dados | Scripts de aceitação do próprio BDSD em banco descartável (não no RDS) | `psql` + `06_executar_testes.py` |
| Frontend | Fluxos pelo navegador: login, navegação, formulários, mensagens de erro, tela pequena, acessibilidade básica | Playwright (Python), com captura de tela |
| Infraestrutura | Saúde dos 9 serviços, brokers do Redpanda, banco, certificado, tempo de resposta | `pytest` + `httpx` |
| Código dos grupos | Testes que o próprio grupo escreveu, rodados nas cópias | `pytest` / `dotnet test` / `npm test` |

Fica **fora** do automatizado diário: teste de carga, teste de segurança aprofundado e avaliação visual subjetiva. Esses continuam manuais, quando o relatório indicar mudança.

---

## Etapa 4 — Estado da integração

**Verificado em 07/12 por volta das 23h, na AWS de integração** (`https://portal-b2b-integracao-alb-846612406.us-east-2.elb.amazonaws.com`):

| Item | Situação |
| --- | --- |
| Banco (RDS PostgreSQL) | No ar |
| Redpanda | 3 de 3 brokers no ar |
| 9 microsserviços | Todos respondem a verificação de saúde com 200 |
| APIs protegidas (`/api/v1/demandas`, `/pedidos`, `/negociacoes`, `/fornecimentos`, `/transportadoras`, `/produtos`) | Respondem 401 sem login (correto) |
| Chaves de login (`/.well-known/jwks.json`) | Publicadas |
| Página inicial | Ainda é a demonstração do UX/UI com dados fictícios ("sem backend") |
| Certificado HTTPS | Autoassinado (navegador mostra aviso) |
| Ambiente de homologação da Infra (`portal-b2b-hml-alb-...`) | Fora do ar |

**A confirmar (depende de login):**

- Se dá para criar uma demanda de verdade pela API e ela ficar gravada no banco, ou se ainda são só dados fictícios.
- Se o caminho completo funciona: demanda → oferta/lance → pedido → frete → rastreio.
- Se os eventos passam de um serviço para outro na AWS (produto cadastrado aparece no mercado, por exemplo).
- Se o frontend com login de verdade (configurado no último commit da Infra) já está publicado.

O primeiro teste de integração vai responder isso e virar a lista "integrado × não integrado" do relatório.

### Limitação importante: a AWS desliga à meia-noite

**Verificado:** o workflow `schedule-stop-start.yml` da Infra desliga servidores e banco às **00:00** e liga às **09:50** (horário de Brasília). Uma rodada às 00:01 encontraria a AWS desligada.

**Proposta:**

| Horário | O que roda | Por quê |
| --- | --- | --- |
| **23:30** | Testes contra a AWS (saúde, APIs, login, fluxos, navegador) | Último momento com o ambiente ligado; pega o estado do fim do dia |
| **00:01** | Atualiza as cópias, roda os testes dos repositórios, junta o resultado das 23:30 e **gera os relatórios do dia que terminou** (00:00 a 23:59) | Fecha o dia, como o professor pediu |

Alternativa: pedir ao Pedro (Infraestrutura) para desligar às 00:30 em vez de 00:00.

---

## Etapa 5 — Logins e senhas

São vários perfis (comprador, fornecedor, transportadora, administrador da plataforma e outros), e cada um precisa ser testado.

- **Onde ficam:** como a rodada vai rodar no GitHub Actions (não no computador de alguém), as senhas ficam nos **Secrets do repositório** (Settings → Secrets and variables → Actions). Nunca no código, nunca num commit.
- **Formato:** um secret `QA_PERSONAS` com todas as contas, no formato:

  ```json
  [
    {"perfil": "comprador",      "email": "...", "senha": "..."},
    {"perfil": "fornecedor",     "email": "...", "senha": "..."},
    {"perfil": "transportadora", "email": "...", "senha": "..."},
    {"perfil": "admin",          "email": "...", "senha": "..."}
  ]
  ```

- **Para rodar no computador:** o mesmo JSON num arquivo `.env.qa` que está no `.gitignore`.
- **Quem cadastra:** só a pessoa que recebeu as senhas do grupo de Autenticação (Matheus Alves). Quem cadastra um secret não consegue mais lê-lo, e quem só roda os testes nunca vê a senha.
- **Como os testes usam:** cada teste é repetido para cada perfil. Também testamos o que cada perfil **não pode** fazer (por exemplo, fornecedor tentando ver pedido de outra empresa deve receber 403).
- **Cuidado:** os testes criam dados de verdade no banco de integração. Todo dado criado pelo QA leva um prefixo (`QA-AUTO-2026-12-08-...`) para os grupos saberem o que ignorar. É preciso combinar com o Banco de Dados se podemos apagar esses dados depois.

---

## Etapa 6 — Relatórios

Gerados às 00:01, em `relatorios-diarios/AAAA-MM-DD/`:

| Arquivo | Para quem | Conteúdo |
| --- | --- | --- |
| `professor.md` | Professor | Uma tabela com os 8 grupos (verde, amarelo, vermelho), o que mudou no dia, o que quebrou, o que foi corrigido, e o andamento da integração |
| `<grupo>.md` (8 arquivos) | Cada grupo | Commits do dia, testes que passaram, que falharam e inconclusivos, comparação com o dia anterior, e requisitos ainda não atendidos |

Status de cada teste:

- **Passou**
- **Falhou** — o sistema respondeu errado
- **Inconclusivo** — ambiente fora do ar, tempo esgotado ou falta de login. Não conta como defeito do grupo.
- **Não testado** — requisito ainda sem teste automático

**Linha de base:** o relatório de 08/12 (gerado às 00:01 de 09/12) é a referência. Do dia seguinte em diante, cada relatório destaca o que mudou em relação ao dia anterior.

**A decidir:** como os relatórios chegam aos grupos (pasta no repositório, issue no repositório de cada grupo, ou mensagem no grupo da turma).

---

## Cronograma até 18/12

| Quando | Entrega |
| --- | --- |
| 08/12 | Este plano revisado pelo grupo; decisão sobre horário (23:30 + 00:01) e sobre como os relatórios chegam aos grupos |
| 08/12 | Pedir as contas de teste à Autenticação; cadastrar o secret `QA_PERSONAS` |
| 08–09/12 | Primeira versão automática: saúde da AWS + rotas protegidas + commits do dia + relatórios. Primeiro relatório na madrugada de 09/12 |
| 09–10/12 | Inventário único de requisitos (Etapas 1 e 2); matriz de Fornecimento e Produtos |
| 10–11/12 | Testes com login por perfil; descobrir se a demanda é gravada de verdade |
| 11–13/12 | Fluxo completo entre serviços; testes pelo navegador (Playwright) |
| 13–18/12 | Rodadas diárias; aumentar a cobertura conforme os grupos entregam |
| 18/12 | Relatório final com a evolução dia a dia |

---

## Decisões tomadas em 07/12/2026

1. **Horário:** coleta na AWS às 23:00 e relatórios às 00:01, cobrindo o dia de 00:00 a 23:59.
2. **Contas de teste:** são 4 (administrador, vendedor, comprador e transportador), com Matheus Silva Pains. As senhas ficam só no computador dele, em `qa-diario/.env.qa`, que não vai para o git. As rodadas rodam nesse computador.
3. **Dados de teste:** o QA pode criar e apagar dados na AWS. Toda criação, cancelamento ou tentativa fica em `qa-diario/log-dados-criados.jsonl`, com data e hora.
4. **Relatórios:** ficam em `relatorios-diarios/AAAA-MM-DD/` e são publicados direto na main: `professor.pdf`, `qa.pdf` e `grupos/<grupo>.pdf`, com evidências.
5. **Revisão de requisitos:** cada dupla revisa os seus 2 grupos, seguindo `divisao-qa.txt`.
6. **Leitores:** todo o grupo de QA, os grupos de microsserviços e o professor, cada um com o seu relatório.

Como rodar à mão: ver `qa-diario/LEIA-ME.md`.

## Decisões pendentes do grupo de QA (texto original)

1. Horário: 23:30 (AWS) + 00:01 (relatórios), ou pedir à Infra para desligar mais tarde?
2. Quem recebe e cadastra as senhas das contas de teste?
3. O QA pode criar dados no banco de integração? Pode apagá-los?
4. Como os relatórios chegam aos grupos e ao professor?
5. Quem revisa o inventário de requisitos de cada grupo (sugestão: a mesma dupla de `divisao-qa.txt`)?
6. Quem do QA lê o relatório consolidado todo dia de manhã?
