@echo off
chcp 65001 >nul
title DockiApp - Limpiar para Compartir / Distribuir
cd /d "%~dp0"

echo ===================================================
echo     DockiApp - Preparar Carpeta para Distribuir
echo ===================================================
echo.
echo Este script eliminara archivos temporales (.venv, __pycache__)
echo para dejar la carpeta liviana (1-2 MB) lista para comprimir en .ZIP
echo o enviar por correo/pendrive a cualquier otra computadora.
echo.
echo NOTA: En la nueva computadora solo habra que hacer doble clic
echo en run.bat para que se autoconfigure.
echo.
pause

echo Limpiando entorno virtual .venv...
if exist ".venv" rmdir /s /q ".venv"

echo Limpiando archivos de cache de Python...
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"
del /s /q *.pyc >nul 2>&1

echo.
echo ===================================================
echo [OK] Limpieza completada. 
echo La carpeta ya esta lista para comprimir y compartir.
echo ===================================================
pause
