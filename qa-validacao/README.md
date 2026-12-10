# Executor de QA — BDSD e Infraestrutura

Executa verificações de configuração, testes dos nove exemplos FastAPI do kit, os dois modos do executor oficial BDSD e um ensaio integrado em PostgreSQL novo. O ensaio integrado inclui os 305 casos SQL independentes já publicados pelo QA, autenticação SCRAM por serviço, permissões, concorrência e backup/restauração.

Os testes dos exemplos locais não substituem os testes dos serviços oficiais implantados. Os detalhes da execução registrada estão em [10/12/2026](../docs/qa-bdsd-infra/2026-12-10/README.md).

## Executar no Windows

Requisitos: Python 3.12, Git Bash e Docker CLI para validar os Compose. O PostgreSQL 17.6 pode ser instalado como pacote portátil pelo próprio inicializador. Docker Engine e Terraform são necessários para as validações correspondentes; sua ausência é registrada como bloqueio.

Clone `BDSD` e `portal-b2b-kit-infra` ao lado deste repositório de QA. O nome da pasta do repositório QA pode variar. Na raiz deste repositório:

```powershell
.\qa-validacao\executar-qa.ps1 -PrepararPostgres
```

O script instala as dependências em `.venv` e baixa aproximadamente 330 MB de binários PostgreSQL da EDB. Para usar binários existentes:

```powershell
.\qa-validacao\executar-qa.ps1 -PostgresBin 'C:\Program Files\PostgreSQL\17\bin'
```

Para outro diretório de checkouts, defina `QA_WORKSPACE` com a pasta que contém os dois projetos. Sem os checkouts vizinhos, o executor procura as cópias em `repositorios-analisados/`; confira os commits registrados no resultado para saber qual versão foi testada.

Para avaliar o ambiente remoto e as quatro personas:

```powershell
.\qa-validacao\executar-qa.ps1 `
  -EnvFile (Join-Path $env:USERPROFILE 'Downloads\env.qa') `
  -QaUrl 'https://DOMINIO-VALIDO-DO-QA'
```

`env.qa` é lido como dados. Senhas e tokens não são gravados nos resultados. O parâmetro `-DiagnosticoTls` permite GETs públicos para diagnosticar certificado inválido; logins continuam exigindo HTTPS validado. Os bancos SQL são locais, novos e isolados, sem migrations em RDS ou em banco existente.

Resultados ficam em `qa-validacao/resultados/<data-hora>/`: HTML, JSON, CSV e logs. Saída `1` indica falhas; `2`, bloqueios ou pendências sem falhas; `0`, plano executado sem falhas nem pendências.

## Reprodução e limites

- `dependencias-resolvidas.txt` registra as versões usadas. O problema de tracing foi reproduzido com `setuptools` sem `pkg_resources`; isso não comprova o estado de uma imagem já implantada.
- A ausência de `aiokafka` nos requisitos do kit faz parte da avaliação; o executor não acrescenta essa dependência aos exemplos.
- Readiness nos testes ASGI usa TCP simulado. Não comprova conectividade real.
- O cluster integrado prepara `portal_admin` e `portal_ddl` como fixtures; não comprova execução do deploy real pela role `portal_ddl` no RDS.
- O sandbox Windows bloqueou `initdb`; os ensaios SQL foram concluídos fora dessa restrição. Os servidores locais são encerrados ao final e os diretórios de dados são preservados para inspeção.
- A execução não faz deploy, push, teste de caos ou carga em AWS. Esses itens permanecem no relatório como pendentes.

O relatório preserva os hashes dos executores efetivamente usados. [proveniencia.json](../docs/qa-bdsd-infra/2026-12-10/proveniencia.json) compara esses arquivos com os scripts deste pacote, adaptados para localizar os checkouts a partir do repositório QA.
