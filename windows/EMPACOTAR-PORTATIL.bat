@echo off
chcp 65001 >nul
title Liman Code - Criar ZIP portátil
cd /d "%~dp0"
if not exist "dist\LimanCode.exe" (
  echo O arquivo dist\LimanCode.exe não existe.
  echo Primeiro execute GERAR-EXE.bat e aguarde terminar.
  pause
  exit /b 1
)
if not exist "dist\pacote" mkdir "dist\pacote"
copy /Y "dist\LimanCode.exe" "dist\pacote\LimanCode.exe" >nul
copy /Y "CRIAR-ATALHO.bat" "dist\pacote\CRIAR-ATALHO.bat" >nul
powershell -NoProfile -ExecutionPolicy Bypass -Command "Compress-Archive -Path 'dist\pacote\*' -DestinationPath 'dist\LimanCode-Portatil.zip' -Force"
if errorlevel 1 (
  echo Falha ao criar o ZIP.
  pause
  exit /b 1
)
echo.
echo ZIP criado em:
echo %CD%\dist\LimanCode-Portatil.zip
echo.
echo Quem receber o ZIP deve extrair tudo e abrir LimanCode.exe.
echo Para criar um atalho na Área de Trabalho, executar CRIAR-ATALHO.bat.
pause
