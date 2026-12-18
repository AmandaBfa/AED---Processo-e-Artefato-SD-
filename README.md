# Grupo de Testes / QA — Portal B2B Distribuído

**PUC Goiás · Ciência da Computação · Sistemas Distribuídos**
**Professor:** André Luiz Barreto Esperidião · **Período:** outubro a dezembro de 2026

Este repositório reúne o trabalho do grupo de Testes e Garantia da Qualidade (QA) no Portal B2B Distribuído. O grupo avaliou, de forma independente, as entregas dos outros oito grupos da disciplina: primeiro em ambiente local e depois no ambiente integrado da AWS. Cada resultado está ligado a um commit, a um roteiro e a uma evidência.

## Entrega final

> **Comece por aqui:** [relatório técnico final consolidado (PDF)](docs/entrega/relatorios-tecnicos/relatorios-tecnicos/00-Relatorio-Tecnico-Final-QA-Portal-B2B.pdf)

O relatório final reúne a trajetória do grupo, a metodologia, os resultados por frente, os roteiros de reprodução e os apêndices de defeitos e evidências. Os seis relatórios técnicos por escopo estão na mesma pasta, com um índice: [`docs/entrega/relatorios-tecnicos/`](docs/entrega/relatorios-tecnicos/relatorios-tecnicos/).

### Parecer por frente (corte de 16/12/2026)

| Frente | Responsáveis no QA | Parecer |
|---|---|---|
| Fornecimento e Produtos | Gabriel Jonas Lucio | Aprovado nos cenários executados |
| Compra e Demanda | Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno | Aprovado com ressalvas |
| Mercado e Pedidos | Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno | Aprovados com ressalvas |
| Negociação e Leilão | Igor Santos Chediack Pimenta Bueno, Igor Nascimento Balduíno | Validação parcial |
| Banco de Dados | Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains | Aprovado com ressalvas (ambiente reconstruído) |
| Autenticação (Equipe A) | Kayky Momoli | Aprovado com ressalvas |
| Infraestrutura | Amanda Barbosa Ferreira Agapito, Antônio Calixto da Silva, Matheus Silva Pains | Comportamentos públicos aprovados com ressalvas; aceite integral pendente |
| Logística e Transporte | Nicole Gomes C. Yssob | Aprovado na AWS; aprovado com ressalvas no ambiente local |
| UX/UI | Lavínia Maria Moreira Silva | Aprovado com ressalvas |

Os motivos de cada ressalva e as pendências abertas estão nas seções 7 e 9 do relatório final.

## Integrantes

Amanda Barbosa Ferreira Agapito · Antônio Calixto da Silva · Gabriel Jonas Lucio · Igor Nascimento Balduíno · Igor Santos Chediack Pimenta Bueno · Kayky Momoli · Lavínia Maria Moreira Silva · Matheus Silva Pains · Nicole Gomes C. Yssob

A divisão das frentes entre duplas e trio está em [`divisao-qa.txt`](divisao-qa.txt).

## Mapa do repositório

| Pasta | Conteúdo |
|---|---|
| [`docs/entrega/`](docs/entrega/) | Relatório final, relatórios técnicos por escopo, relatório geral anterior (10/12) e vídeo de demonstração |
| [`docs/BDSD/`](docs/BDSD/) | Banco de Dados: plano, matriz, registro de falhas, testes e reteste do CA-050 |
| [`docs/portal-b2b-kit-infra/`](docs/portal-b2b-kit-infra/) | Infraestrutura: auditoria estática, logs de subida e reteste da borda de 13/12 |
| [`docs/qa-bdsd-infra/`](docs/qa-bdsd-infra/) e [`qa-validacao/`](qa-validacao/) | Pacote integrado de Banco e Infraestrutura de 10/12 (792 verificações) |
| [`docs/Identity-Service/`](docs/Identity-Service/) | Autenticação: relatórios de rodada, scripts e evidências |
| [`docs/portal-b2b-mercado-negociacao-pedidos/`](docs/portal-b2b-mercado-negociacao-pedidos/) | Mercado, Negociação e Pedidos: matrizes, testes independentes e evidências da AWS |
| [`docs/portal-b2b-compra-demanda/`](docs/portal-b2b-compra-demanda/) | Compra e Demanda: matriz da ESP-01, relatórios e evidências |
| [`docs/portal-b2b-logistica-transporte/`](docs/portal-b2b-logistica-transporte/) | Logística e Transporte: matriz, registro de falhas, testes complementares e logs |
| [`docs/portal-b2b-UI-UX/`](docs/portal-b2b-UI-UX/) | UX/UI: 66 critérios, roteiros Playwright, testes manuais e capturas |
| [`docs/plano-qa-diario/`](docs/plano-qa-diario/) | Plano da rotina diária e análise de 605 requisitos dos oito grupos |
| [`qa-diario/`](qa-diario/) | Scripts da rotina diária automatizada (AWS, banco, segurança, isolamento e duplicidade) |
| [`relatorios-diarios/`](relatorios-diarios/) | Relatórios gerados pela rotina de 07 a 16/12 e a [evolução do período](relatorios-diarios/evolucao-desde-2026-12-10.md) |
| [`repositorios-analisados/`](repositorios-analisados/) | Cópias dos repositórios avaliados, com o commit de cada uma no [índice](repositorios-analisados/README.md) |
| [`Entrega_QA_ERS-LLM/`](Entrega_QA_ERS-LLM/) | Processo de requisitos ERS-LLM e experimento de outubro |

As evidências de Fornecimento e Produtos estão na branch [`qa/fornecimentos-produtos`](https://github.com/AmandaBfa/AED---Processo-e-Artefato-SD-/tree/qa/fornecimentos-produtos/docs/Sistema-MicServ-SD).

## Como reproduzir os testes

A seção 8 do relatório final traz um roteiro por frente, com o commit e o resultado esperado. A maioria roda sem a AWS e sem contas reais. Cada frente também tem um guia próprio, por exemplo o `LEIA-ME-testes.md` da pasta correspondente em `docs/`.

Requisitos gerais: Git, Docker com Compose v2, Python 3.12, Node.js 20 ou mais novo e Google Chrome. O repositório ocupa cerca de 650 MB, porque inclui vídeos e cópias dos projetos avaliados.

Os testes na AWS dependem do ambiente ligado (das 09h50 à meia-noite, horário de Brasília) e de contas de teste gravadas em `qa-diario/.env.qa`, que não é versionado. Senhas, chaves e tokens nunca são gravados neste repositório.

## Ambiente local de QA no Windows

O inicializador reproduz o ambiente local do Portal B2B com um duplo clique. Ele prepara o Windows, sobe os serviços na ordem certa e abre a interface de UX/UI. Ele serviu de ponto de partida comum para o grupo testar o kit de Infraestrutura e a interface.

### Como iniciar

1. Clone o repositório ou baixe o ZIP pelo GitHub e extraia a pasta inteira. Os scripts, o Compose e as cópias em `repositorios-analisados/` precisam estar juntos.
2. Na raiz da pasta, dê dois cliques em [`iniciar-portal.cmd`](iniciar-portal.cmd). A primeira execução precisa de internet para baixar os programas que faltarem e as imagens do Docker. O Windows pode pedir permissão de administrador, aceite de licença ou reinicialização. Se pedir para reiniciar, abra o mesmo arquivo depois.
3. Aguarde o navegador abrir o dashboard unificado em `http://127.0.0.1:4178/dashboard`. A mensagem "Pressione qualquer tecla para continuar" encerra a janela do inicializador, e os serviços continuam rodando no Docker. Para encerrá-los, use **Stop** no projeto `portal-b2b-kit-infra`, na aba **Containers** do Docker Desktop.

Se o navegador não abrir, a janela do CMD mostra a última etapa e o erro encontrado. Para validar a configuração e listar os serviços sem iniciá-los, rode `.\iniciar-portal.cmd -Check` no PowerShell.

### O que acontece no duplo clique

1. O [script PowerShell](iniciar-portal.ps1) procura o Git Bash e o Docker Desktop. Se faltarem, usa o WinGet para instalá-los e prepara o WSL 2 quando necessário. Depois, aguarda o motor Linux do Docker.
2. O [script Bash](iniciar-portal.sh) aplica os [ajustes do Compose para QA](compose.qa-local.yml) sobre o kit de Infraestrutura. Ele sobe PostgreSQL, Redpanda e Redis, prepara a réplica local do PostgreSQL e confere os tópicos do Redpanda.
3. O Compose sobe os microsserviços de referência, as ferramentas do kit e a interface unificada, a partir da pasta `projeto-final` da entrega de UX/UI. O Node roda em contêiner. O script verifica o gateway (`http://localhost:8080/health`) e o dashboard antes de abrir o navegador.

O gateway fica na porta **8080** e a interface na **4178**. Esse ambiente usa os microsserviços de exemplo do kit e a cópia da interface em `repositorios-analisados/`. Ele serve para explorar o kit e a navegação. Os resultados do QA sobre os serviços reais vêm dos roteiros de cada frente e da AWS de integração. O kit usa o próprio SQL de inicialização; o SQL da entrega de Banco de Dados é avaliado em separado.

## Processo ERS-LLM (entrega de outubro)

Antes dos testes de integração, o grupo criou um processo para escrever requisitos testáveis e verificou se um documento feito por esse processo leva um modelo de linguagem a gerar código conforme. Os arquivos estão em [`Entrega_QA_ERS-LLM/`](Entrega_QA_ERS-LLM/):

| Entregável | Arquivo |
|---|---|
| 1. Processo | [`01_Processo_Analise_Requisitos.md`](Entrega_QA_ERS-LLM/01_Processo_Analise_Requisitos.md) |
| 2. Artefato (modelo do documento de requisitos) | [`02_Template_Documento_Requisitos.md`](Entrega_QA_ERS-LLM/02_Template_Documento_Requisitos.md) |
| 3. Instruções de preenchimento | [`03_Instrucoes_Preenchimento.md`](Entrega_QA_ERS-LLM/03_Instrucoes_Preenchimento.md) |
| 4. Relatório técnico do experimento | [`04_Relatorio_Tecnico_Experimento.md`](Entrega_QA_ERS-LLM/04_Relatorio_Tecnico_Experimento.md) |

Os anexos estão em [`Entrega_QA_ERS-LLM/experimento/`](Entrega_QA_ERS-LLM/experimento/): documento preenchido (`especificacao/ESP-NEG-001_Negociacao_Leilao.md`), documento de controle, prompt de geração, suíte de testes de aceitação, avaliador, análise estatística e resultados.

**Limitação registrada na auditoria de 18/10/2026.** O relatório e os CSVs registram os resultados declarados no experimento. O pacote não inclui as implementações geradas, a referência, os mutantes, o documento piloto v1.0 nem os logs e XMLs individuais. Por isso, um terceiro não consegue confirmar os 40/40 relatados só com estes arquivos (ver o adendo da seção 11 do relatório do experimento).

- A especificação v1.1, o prompt histórico, a suíte e os CSVs foram mantidos para rastreabilidade.
- `experimento/especificacao/ESP-NEG-001_v1.2_rascunho.md` e `experimento/prompt_geracao_v1.2_proposta.md` são propostas para uma nova rodada, ainda não aprovadas. Processo, modelo e guia foram revisados como proposta v1.2, e os resultados antigos não valem automaticamente para essa versão.
- O `experimento/avaliar.py` atual confere a quantidade de casos por critério, detecta falha do instrumento e aceita `--evidencias <diretório>` para guardar XML e saídas do pytest. Ele foi alterado depois do experimento, e seu hash não corresponde ao manifesto histórico. O `experimento/analise_estatistica_revisada.py` reanalisa os CSVs sem sobrescrever o resultado original.

## Uso de inteligência artificial

Parte do trabalho teve apoio de agentes de IA (Claude e Antigravity), na escrita de scripts, roteiros automáticos e rascunhos de relatório. As decisões, os testes manuais, a revisão e o contato com as equipes ficaram com os integrantes. O detalhamento por frente está na seção 3.3 do relatório final.
