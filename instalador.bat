@echo off
chcp 65001 >nul
title DockiApp - Instalador de Requerimientos

set "AUTO_MODE=0"
if "%~1"=="--auto" set "AUTO_MODE=1"

echo ===================================================
echo        DockiApp - Instalador de Requerimientos
echo ===================================================
echo.

cd /d "%~dp0"

set "FOUND_PYTHON="

REM 1. Probar comando py launcher
py -c "import sys; sys.exit(0)" >nul 2>&1
if %errorlevel% equ 0 (
    set "FOUND_PYTHON=py"
    goto :python_ready
)

REM 2. Probar comando python del sistema
python -c "import sys; sys.exit(0)" >nul 2>&1
if %errorlevel% equ 0 (
    set "FOUND_PYTHON=python"
    goto :python_ready
)

REM 3. Buscar en ubicaciones estándar y comunes de Windows
for /d %%D in ("%LOCALAPPDATA%\Programs\Python\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("%USERPROFILE%\AppData\Local\Programs\Python\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("C:\Programas\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("C:\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("%ProgramFiles%\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("%ProgramFiles(x86)%\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

for /d %%D in ("C:\Program Files\Python*") do (
    if exist "%%D\python.exe" (
        set "FOUND_PYTHON=%%D\python.exe"
        goto :python_ready
    )
)

if exist "%USERPROFILE%\miniconda3\python.exe" (
    set "FOUND_PYTHON=%USERPROFILE%\miniconda3\python.exe"
    goto :python_ready
)

if exist "%USERPROFILE%\anaconda3\python.exe" (
    set "FOUND_PYTHON=%USERPROFILE%\anaconda3\python.exe"
    goto :python_ready
)

if exist "C:\ProgramData\miniconda3\python.exe" (
    set "FOUND_PYTHON=C:\ProgramData\miniconda3\python.exe"
    goto :python_ready
)

if exist "C:\ProgramData\anaconda3\python.exe" (
    set "FOUND_PYTHON=C:\ProgramData\anaconda3\python.exe"
    goto :python_ready
)

:python_not_found
echo [ERROR] No se pudo encontrar Python instalado en tu sistema.
echo.

REM Intentar instalar automaticamente con winget si esta disponible
where winget >nul 2>&1
if %errorlevel% equ 0 (
    echo ¿Deseas que instalemos Python automaticamente ahora mismo usando Windows Package Manager (winget)?
    set /p "INSTALL_PY=Presiona [S] para instalar o [N] para salir (S/N): "
    if /i "%INSTALL_PY%"=="S" (
        echo.
        echo Instalando Python 3.12 via winget...
        winget install Python.Python.3.12 --scope currentuser --accept-package-agreements --accept-source-agreements
        echo.
        echo [AVISO] Se ha instalado Python. Por favor cierra esta ventana y vuelve a ejecutar run.bat.
        pause
        exit /b 0
    )
)

echo Causa principal:
echo 1. Python no esta instalado en Windows.
echo 2. El alias de Microsoft Store esta bloqueando el comando 'python'.
echo.
echo SOLUCION EN 2 PASOS:
echo.
echo PASO 1: Si ya tienes Python instalado en tu equipo:
echo   a) Ve al menu Inicio ^> Configuracion ^> Aplicaciones.
echo   b) Haz clic en "Alias de ejecucion de aplicaciones".
echo   c) DESACTIVA las casillas "Python" y "Python3" (Instalador de la aplicacion).
echo.
echo PASO 2: Si NO tienes Python instalado:
echo   a) Descargalo gratis desde: https://www.python.org/downloads/
echo   b) Durante la instalacion, MARCA la casilla "Add Python.exe to PATH".
echo.
pause
exit /b 1

:python_ready
echo [OK] Python detectado correctamente: %FOUND_PYTHON%
echo.

REM Verificar si el entorno virtual existente está dañado o apunta a otra máquina
if exist ".venv\Scripts\python.exe" (
    .venv\Scripts\python.exe -c "import sys" >nul 2>&1
    if %errorlevel% neq 0 (
        echo [AVISO] El entorno virtual .venv existente no es compatible o esta corrupto.
        echo Recreando entorno virtual .venv limpio...
        rmdir /s /q .venv
    )
)

echo [1/3] Preparando entorno virtual local .venv...
if not exist ".venv" (
    "%FOUND_PYTHON%" -m venv .venv
    if %errorlevel% neq 0 (
        echo [ERROR] No se pudo crear el entorno virtual .venv.
        pause
        exit /b 1
    )
    echo [OK] Entorno virtual creado con exito.
) else (
    echo [OK] Entorno virtual .venv verificado y listo.
)

echo.
echo [2/3] Verificando pip...
.venv\Scripts\python.exe -m pip install --upgrade pip >nul 2>&1

echo.
echo [3/3] Instalando requerimientos (Flask, openpyxl, python-docx, pypdf, pandas, pillow)...
.venv\Scripts\pip.exe install -r requirements.txt

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Fallo la instalacion de requerimientos.
    pause
    exit /b 1
)

echo.
echo ===================================================
echo [OK] Instalacion completada con exito.
echo Ya puedes ejecutar run.bat para iniciar la app.
echo ===================================================
echo.
if "%AUTO_MODE%"=="0" pause
exit /b 0
