@echo off
title DockiApp - Crear Acceso Directo en el Escritorio

echo ===================================================
echo     DockiApp - Crear Acceso Directo en Escritorio
echo ===================================================
echo.

cd /d "%~dp0"

set "TARGET_BAT=%~dp0run.bat"
set "WORKING_DIR=%~dp0"
set "DESKTOP_PATH=%USERPROFILE%\Desktop"
set "SHORTCUT_PATH=%DESKTOP_PATH%\DockiApp.lnk"

echo Generando acceso directo en:
echo "%SHORTCUT_PATH%"
echo.

powershell -NoProfile -ExecutionPolicy Bypass -Command "$WshShell = New-Object -ComObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%SHORTCUT_PATH%'); $Shortcut.TargetPath = '%TARGET_BAT%'; $Shortcut.WorkingDirectory = '%WORKING_DIR%'; $Shortcut.Description = 'Ejecutar DockiApp Servidor Local'; $Shortcut.IconLocation = 'imageres.dll,109'; $Shortcut.Save()"

if %errorlevel% equ 0 (
    echo ===================================================
    echo [OK] Acceso directo a DockiApp creado con exito en tu Escritorio!
    echo Puedes hacer doble clic en 'DockiApp' en tu Escritorio para iniciar la app.
    echo ===================================================
) else (
    echo [ERROR] No se pudo generar el acceso directo automaticamente.
)

echo.
pause
