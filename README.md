# Entrega — Processo de Análise de Requisitos para Geração de Código por LLM

**Disciplina:** Sistemas Distribuídos · **Sistema:** Portal B2B Distribuído · **Grupo:** Testes / QA

**Integrantes:** Amanda Barbosa; Kayky Momoli; Lavínia Maria Moreira; Gabriel Jonas Lucio; Matheus Silva Pains; Igor Santos; Nicole Gomes C Yssob; Igor Nascimento Balduíno; Antonio Calixto.

| Entregável | Arquivo |
|---|---|
| 1. Processo | `01_Processo_Analise_Requisitos.md` |
| 2. Artefato (modelo do documento de requisitos) | `02_Template_Documento_Requisitos.md` |
| 3. Instruções de preenchimento | `03_Instrucoes_Preenchimento.md` |
| 4. Relatório técnico do experimento | `04_Relatorio_Tecnico_Experimento.md` |

Anexos em `experimento/`: documento preenchido (`especificacao/ESP-NEG-001_Negociacao_Leilao.md`), documento de controle, prompt de geração, suíte de testes de aceitação, avaliador, análise estatística e resultados.

## Ambiente local de QA no Windows

O inicializador foi criado para que a equipe de testes consiga reproduzir o ambiente local do Portal B2B com um duplo clique. Ele automatiza a preparação do Windows, a ordem de subida dos serviços e a abertura da interface unificada de UX/UI. Isso dá ao grupo um ponto de partida comum para testar o kit e a interface.

### Como iniciar

1. Clone o repositório ou baixe o ZIP pelo GitHub e extraia a pasta inteira. Os scripts, o Compose e as cópias em `repositorios-analisados/` precisam estar juntos.
2. Na raiz da pasta, dê dois cliques em [iniciar-portal.cmd](iniciar-portal.cmd). A primeira execução precisa de internet para baixar os programas que faltarem e as imagens do Docker. O Windows pode pedir permissão de administrador, aceite de licença ou reinicialização. Se pedir para reiniciar, abra o mesmo arquivo depois.
3. Aguarde o navegador abrir o [dashboard unificado](http://127.0.0.1:4178/dashboard). A mensagem “Pressione qualquer tecla para continuar” encerra a janela do inicializador. Os serviços continuam rodando no Docker. Para encerrá-los, use **Stop** no projeto `portal-b2b-kit-infra`, na aba **Containers** do Docker Desktop.

### O que acontece no duplo clique

1. O [script PowerShell](iniciar-portal.ps1) procura o Git Bash e o Docker Desktop. Se faltarem, ele usa o WinGet para instalá-los e prepara o WSL 2 quando necessário. Em seguida, aguarda o motor Linux do Docker.
2. O [script Bash](iniciar-portal.sh) aplica os [ajustes do Compose para QA](compose.qa-local.yml) sobre o kit de Infraestrutura. Ele sobe PostgreSQL, Redpanda e Redis, prepara a réplica local do PostgreSQL e confere os tópicos do Redpanda.
3. O Compose sobe os microsserviços de referência, as ferramentas do kit e a interface unificada a partir da pasta `projeto-final` da entrega de UX/UI. O Node roda em contêiner. O script verifica o [gateway do kit](http://localhost:8080/health) e o dashboard antes de liberar a abertura do navegador.

O gateway fica na porta **8080** e a interface unificada na **4178**. A interface é a demo do grupo de UX/UI e usa dados simulados. A stack de referência permite testar o kit e navegar pela demo, mas os fluxos que dependem das APIs e do PostgreSQL ainda exigem validação de integração entre as entregas. O kit usa seu próprio SQL de inicialização. O SQL da entrega BDSD fica disponível para avaliação em separado.

Se o navegador não abrir, a janela do CMD mostra a última etapa e o erro encontrado. Para validar a configuração e listar os serviços sem iniciá-los, rode `.\iniciar-portal.cmd -Check` no PowerShell.

## Estado após auditoria de QA (18/10/2026)

O relatório e os CSVs registram resultados históricos declarados pelo grupo. O pacote **não inclui** as implementações geradas, a referência, os mutantes, o documento piloto v1.0 e os logs/XMLs individuais; por isso um terceiro não consegue confirmar ou reproduzir os 40/40 relatados somente com estes arquivos. Veja o adendo da seção 11 do relatório.

A especificação v1.1, o prompt histórico, a suíte e os CSVs foram mantidos para rastreabilidade. `experimento/especificacao/ESP-NEG-001_v1.2_rascunho.md` e `experimento/prompt_geracao_v1.2_proposta.md` são propostas para **nova rodada**, ainda não aprovadas para geração. Processo, template e guia foram revisados como proposta v1.2. Os resultados antigos não se aplicam automaticamente a essa versão.

O `experimento/avaliar.py` atual verifica a quantidade de casos esperados por CA, detecta falha do instrumento e aceita `--evidencias <diretório>` para guardar XML e saídas do pytest. Foi alterado depois do experimento; seu hash não corresponde ao manifesto histórico. `experimento/analise_estatistica_revisada.py` reanalisa os CSVs sem sobrescrever o resultado original. A execução dos scripts depende de um ambiente Python e das implementações, ausentes neste workspace.
