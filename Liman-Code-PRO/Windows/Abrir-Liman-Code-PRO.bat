@echo off
title Liman Code PRO
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (echo Node.js nao foi encontrado. Instale a versao LTS em https://nodejs.org/ & pause & exit /b 1)
if not exist node_modules (
 echo Preparando o aplicativo pela primeira vez...
 call npm install
 if errorlevel 1 (echo Falha ao instalar os componentes. & pause & exit /b 1)
)
if not exist .env copy .env.example .env >nul
call npm start
if errorlevel 1 pause
