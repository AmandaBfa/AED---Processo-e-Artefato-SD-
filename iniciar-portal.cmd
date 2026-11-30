@echo off
setlocal
title Portal B2B - inicializacao local
powershell.exe -NoLogo -NoProfile -ExecutionPolicy Bypass -File "%~dp0iniciar-portal.ps1" %*
set "portalExitCode=%errorlevel%"
if /i "%~1"=="-Check" exit /b %portalExitCode%
echo.
if "%portalExitCode%"=="0" (
    start "" "http://127.0.0.1:4178/dashboard"
) else (
    echo Inicializacao interrompida. Veja o erro acima.
)
pause
exit /b %portalExitCode%
