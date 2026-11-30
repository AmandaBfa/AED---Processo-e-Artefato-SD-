$ErrorActionPreference = 'Continue'
$repo = (Resolve-Path (Join-Path $PSScriptRoot '..\..\..')).Path
$log = Join-Path $PSScriptRoot '2026-11-30-teste-make-infra-up-antonio.log'
function Mark([string]$s) { Add-Content -LiteralPath $log -Encoding utf8 -Value "[$(Get-Date -Format 'yyyy-MM-ddTHH:mm:ss.fffK')] $s" }
function Run([string]$label, [scriptblock]$cmd) {
  Mark "INÍCIO: $label"
  try { & $cmd 2>&1 | ForEach-Object { Add-Content -LiteralPath $log -Encoding utf8 -Value ([string]$_) }; Mark "EXIT_CODE: $LASTEXITCODE" }
  catch { Add-Content -LiteralPath $log -Encoding utf8 -Value ("ERRO: " + $_.Exception.Message); Mark 'EXCEÇÃO' }
  Mark "FIM: $label"
}
Set-Content -LiteralPath $log -Encoding utf8 -Value "Evidência de pré-checagem; teste interrompido por bloqueios de ambiente."
Mark "Sistema: $([Environment]::OSVersion.VersionString); PowerShell $($PSVersionTable.PSVersion)"
Mark "Repositório: $repo"
Run 'git status inicial' { Set-Location $repo; git status --short --branch }
Run 'git pull --ff-only origin main (solicitado)' { Set-Location $repo; git pull --ff-only origin main }
Run 'commit HEAD após tentativa de pull' { Set-Location $repo; git show -s --format='HEAD=%H%nCommitterDate=%cI%nSubject=%s' HEAD }
Run 'linha Infraestrutura em repositorios-analisados/README.md' { Set-Location $repo; Select-String -Path 'repositorios-analisados/README.md' -Pattern 'Infraestrutura' }
Run 'versão do cliente Docker' { docker version }
Run 'conexão com Docker Engine' { docker info }
if ($LASTEXITCODE -eq 0) {
  Run 'containers do projeto original portal-b2b-kit-infra' { docker ps -a --filter 'label=com.docker.compose.project=portal-b2b-kit-infra' --format '{{.ID}}|{{.Names}}|{{.Status}}' }
  Run 'volumes do projeto original portal-b2b-kit-infra' { docker volume ls --filter 'label=com.docker.compose.project=portal-b2b-kit-infra' --format '{{.Name}}' }
} else { Mark 'Containers/volumes originais: NÃO ENUMERADOS, Docker Engine indisponível; nenhuma ação Docker executada.' }
Mark 'Resultado: teste infra-up não iniciado. Não foi criada cópia temporária, não houve docker compose down, nem alteração de containers/volumes.'
