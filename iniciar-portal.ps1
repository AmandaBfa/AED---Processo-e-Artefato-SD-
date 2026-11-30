param(
    [switch]$Check
)

$ErrorActionPreference = 'Stop'

function Find-GitBash {
    $candidates = @(
        (Join-Path $env:ProgramFiles 'Git/bin/bash.exe')
        (Join-Path $env:LOCALAPPDATA 'Programs/Git/bin/bash.exe')
    )
    $gitCommand = Get-Command git.exe -ErrorAction SilentlyContinue
    if ($gitCommand) {
        $gitRoot = Split-Path -Parent (Split-Path -Parent $gitCommand.Source)
        $candidates += (Join-Path $gitRoot 'bin/bash.exe')
    }
    $candidates | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } |
        Select-Object -First 1
}

function Find-DockerDesktop {
    $candidates = @(
        (Join-Path $env:ProgramFiles 'Docker/Docker/Docker Desktop.exe')
        (Join-Path $env:LOCALAPPDATA 'Programs/DockerDesktop/Docker Desktop.exe')
        (Join-Path $env:LOCALAPPDATA 'Programs/Docker/Docker/Docker Desktop.exe')
    )
    $dockerCommand = Get-Command docker.exe -ErrorAction SilentlyContinue
    if ($dockerCommand) {
        $dockerRoot = Split-Path -Parent (Split-Path -Parent (Split-Path -Parent $dockerCommand.Source))
        $candidates += (Join-Path $dockerRoot 'Docker Desktop.exe')
    }
    $candidates | Where-Object { Test-Path -LiteralPath $_ -PathType Leaf } |
        Select-Object -First 1
}

function Install-PortalDependency {
    param([string]$Id)

    $winget = Get-Command winget.exe -ErrorAction SilentlyContinue
    if (-not $winget) {
        throw "WinGet indisponivel. Instale ou atualize o App Installer pela Microsoft Store e abra o inicializador novamente. Pacote pendente: $Id."
    }
    Write-Host "Instalando $Id pelo WinGet..."
    & $winget.Source install --id $Id --exact --source winget --no-upgrade --accept-source-agreements
    if ($LASTEXITCODE -ne 0) {
        throw "O WinGet nao concluiu a instalacao de $Id (codigo $LASTEXITCODE). Confira a mensagem acima."
    }
}

$gitBash = Find-GitBash
if (-not $gitBash -and -not $Check) {
    Install-PortalDependency 'Git.Git'
    $gitBash = Find-GitBash
}
if (-not $gitBash) {
    throw 'Git Bash nao encontrado. Verifique a instalacao do Git para Windows.'
}

$dockerDesktop = Find-DockerDesktop
if (-not $dockerDesktop -and -not $Check) {
    cmd.exe /d /c 'wsl.exe --version >nul 2>&1'
    if ($LASTEXITCODE -ne 0) {
        Write-Host 'Preparando o WSL 2 para o Docker Desktop...'
        $wslSetup = Start-Process -FilePath "$env:SystemRoot/System32/wsl.exe" `
            -ArgumentList '--install', '--no-distribution' -Verb RunAs -PassThru -Wait
        if ($wslSetup.ExitCode -notin @(0, 3010)) {
            throw "A instalacao do WSL falhou (codigo $($wslSetup.ExitCode))."
        }
        cmd.exe /d /c 'wsl.exe --version >nul 2>&1'
        if ($wslSetup.ExitCode -eq 3010 -or $LASTEXITCODE -ne 0) {
            throw 'Reinicie o Windows para concluir a configuracao do WSL e abra o inicializador novamente.'
        }
    }
    Install-PortalDependency 'Docker.DockerDesktop'
    $dockerDesktop = Find-DockerDesktop
}

if ($dockerDesktop) {
    $dockerBin = Join-Path (Split-Path -Parent $dockerDesktop) 'resources/bin'
    $env:Path = "$dockerBin;$env:Path"
}
if (-not $Check) {
    if (-not $dockerDesktop -or -not (Get-Command docker.exe -ErrorAction SilentlyContinue)) {
        throw 'Docker Desktop indisponivel. Se acabou de instalar, reinicie o Windows e abra o inicializador novamente.'
    }
    $env:DOCKER_CONTEXT = 'desktop-linux'
    function Test-DockerReady {
        $ErrorActionPreference = 'Continue'
        $engine = & docker.exe --context desktop-linux info --format '{{.OSType}}' 2>$null
        return ($LASTEXITCODE -eq 0 -and ([string]$engine).Trim() -eq 'linux')
    }

    if (-not (Test-DockerReady)) {
        if (-not (Get-Process -Name 'Docker Desktop' -ErrorAction SilentlyContinue)) {
            Write-Host 'Abrindo o Docker Desktop...'
            Start-Process -FilePath $dockerDesktop -WindowStyle Hidden
        }
        Write-Host 'Aguardando o motor Linux do Docker...'
        $deadline = [DateTime]::UtcNow.AddMinutes(5)
        while (-not (Test-DockerReady)) {
            if ([DateTime]::UtcNow -ge $deadline) {
                throw 'O Docker nao iniciou em 5 minutos. Confira se o Docker Desktop pede alguma acao inicial.'
            }
            Start-Sleep -Seconds 3
        }
    }
}

$bashArgs = @('./iniciar-portal.sh')
if ($Check) {
    $bashArgs += '--check'
}

Push-Location -LiteralPath $PSScriptRoot
try {
    & $gitBash @bashArgs
    $portalExitCode = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $portalExitCode
