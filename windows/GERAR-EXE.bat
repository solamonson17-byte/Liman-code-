@echo off
chcp 65001 >nul
title Liman Code - Gerador do aplicativo Windows
cd /d "%~dp0"

echo ==========================================
echo          LIMAN CODE - WINDOWS
echo ==========================================
echo.
echo 1. Verificando Python...
py --version
if errorlevel 1 (
  echo Python nao encontrado. Instale Python para Windows e marque "Add Python to PATH".
  pause
  exit /b 1
)

echo.
echo 2. Instalando dependencias...
py -m pip install --upgrade pip
py -m pip install -r requirements-windows.txt
if errorlevel 1 (
  echo Falha ao instalar dependencias.
  pause
  exit /b 1
)

echo.
echo 3. Criando icone...
py criar_icone.py
if errorlevel 1 (
  echo Falha ao criar icone.
  pause
  exit /b 1
)

echo.
echo 4. Gerando aplicativo...
py -m PyInstaller --noconfirm --clean --windowed --onefile --name LimanCode --icon liman.ico --add-data "Liman_Code_Windows.html;windows" launcher.py
if errorlevel 1 (
  echo Falha ao gerar o EXE.
  pause
  exit /b 1
)

echo.
echo ==========================================
echo CONCLUIDO! O aplicativo esta em:
echo %CD%\dist\LimanCode.exe
echo ==========================================
pause
