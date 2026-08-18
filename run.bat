@echo off
title DockiApp - Servidor Local

echo ===================================================
echo             DockiApp - Ejecutando App
echo ===================================================
echo.

cd /d "%~dp0"

set "VENV_OK=0"

if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe -c "import flask" >nul 2>&1
    if %errorlevel% equ 0 (
        set "VENV_OK=1"
    )
)

if "%VENV_OK%"=="0" (
    echo [AVISO] El entorno virtual .venv no esta listo o requiere preparacion.
    echo Ejecutando instalador.bat de forma automatica...
    echo.
    call instalador.bat
    echo.
)

if not exist ".venv\Scripts\python.exe" (
    echo [ERROR] No se pudo preparar el entorno virtual .venv.
    echo Revisa las instrucciones en LEAME_INSTALACION.txt.
    pause
    exit /b 1
)

echo [1/2] Abriendo navegador en http://127.0.0.1:5000...
start "" cmd /c "timeout /t 3 >nul && start http://127.0.0.1:5000"

echo [2/2] Iniciando servidor local Flask...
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

