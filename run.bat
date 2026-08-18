@echo off
chcp 65001 >nul
title DockiApp - Servidor Local

echo ===================================================
echo             DockiApp - Ejecutando App
echo ===================================================
echo.

cd /d "%~dp0"

REM Verificar si el entorno virtual .venv existe y funciona
set "VENV_OK=0"
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe -c "import sys" >nul 2>&1
    if %errorlevel% equ 0 (
        set "VENV_OK=1"
    )
)

if "%VENV_OK%"=="0" (
    echo [AVISO] El entorno virtual .venv no existe, esta incompleto o es incompatible con esta maquina.
    echo Configurando entorno e instalando dependencias automaticamente...
    echo.
    call instalador.bat --auto
    echo.
)

if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] No se pudo preparar el entorno virtual .venv\Scripts\python.exe.
    echo Por favor ejecuta instalador.bat manualmente.
    pause
    exit /b 1
)

echo [1/2] Abriendo navegador en http://127.0.0.1:5000...
start "" cmd /c "timeout /t 2 >nul && start http://127.0.0.1:5000"

echo [2/2] Iniciando servidor Flask...
echo.
echo Presiona Ctrl+C para detener el servidor.
echo ---------------------------------------------------
echo.

.venv\Scripts\python.exe app.py

if %errorlevel% neq 0 (
    echo.
    echo ===================================================
    echo [ERROR] El servidor Flask se detuvo con errores.
    echo Revisa el mensaje de error anterior.
    echo ===================================================
    echo.
    pause
)

