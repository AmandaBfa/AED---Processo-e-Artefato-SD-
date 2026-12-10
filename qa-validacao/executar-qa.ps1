param(
    [string]$EnvFile,
    [string]$QaUrl,
    [string]$PostgresBin,
    [string]$Python,
    [switch]$PrepararPostgres,
    [switch]$DiagnosticoTls
)
$ErrorActionPreference = 'Stop'
$qaRoot = $PSScriptRoot
if (-not $Python) {
    $qaCandidates = @(
        "$env:LOCALAPPDATA\Python\pythoncore-3.12-64\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"
    )
    $Python = $qaCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
    if (-not $Python) { $Python = (Get-Command python -ErrorAction Stop).Source }
}
$qaVenvPython = Join-Path $qaRoot '.venv\Scripts\python.exe'
if (-not (Test-Path -LiteralPath $qaVenvPython)) {
    & $Python -m venv (Join-Path $qaRoot '.venv')
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao criar ambiente Python.' }
}
& $qaVenvPython -m pip --isolated --disable-pip-version-check install --no-cache-dir --no-input --keyring-provider disabled -r (Join-Path $qaRoot 'dependencias-resolvidas.txt')
if ($LASTEXITCODE -ne 0) { throw 'Falha ao instalar dependencias de QA.' }
if ($PrepararPostgres) {
    & $qaVenvPython (Join-Path $qaRoot 'preparar_postgres.py')
    if ($LASTEXITCODE -ne 0) { throw 'Falha ao preparar PostgreSQL portatil.' }
    $PostgresBin = Join-Path $qaRoot 'ferramentas\pgsql\bin'
}
if (-not $PostgresBin -and (Test-Path (Join-Path $qaRoot 'ferramentas\pgsql\bin\postgres.exe'))) {
    $PostgresBin = Join-Path $qaRoot 'ferramentas\pgsql\bin'
}
$qaArguments = @((Join-Path $qaRoot 'executar_qa.py'))
if ($EnvFile) { $qaArguments += @('--env-file', $EnvFile) }
if ($QaUrl) { $qaArguments += @('--base-url', $QaUrl) }
if ($PostgresBin) { $qaArguments += @('--pg-bin', $PostgresBin) }
if ($DiagnosticoTls) { $qaArguments += '--diagnostico-tls' }
& $qaVenvPython @qaArguments
exit $LASTEXITCODE
