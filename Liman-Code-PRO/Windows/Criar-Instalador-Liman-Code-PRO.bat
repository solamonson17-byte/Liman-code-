@echo off
title Criar instalador do Liman Code PRO
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
 echo Node.js nao foi encontrado. Instale a versao LTS em https://nodejs.org/
 pause
 exit /b 1
)
echo Instalando dependencias para gerar o instalador...
call npm install
if errorlevel 1 (
 echo Falha ao instalar dependencias.
 pause
 exit /b 1
)
echo.
echo Gerando instalador do Liman Code PRO para Windows...
call npm run dist
if errorlevel 1 (
 echo Nao foi possivel gerar o instalador.
 pause
 exit /b 1
)
echo.
echo Pronto! Abra a pasta dist e execute o instalador Liman Code PRO.
pause
