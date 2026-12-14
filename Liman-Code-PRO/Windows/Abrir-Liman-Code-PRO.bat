@echo off
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js nao foi encontrado.
  echo Instale a versao LTS em https://nodejs.org/
  pause
  exit /b 1
)
if not exist node_modules (
  echo Instalando os componentes necessarios...
  call npm install
  if errorlevel 1 pause & exit /b 1
)
if not exist .env (
  copy .env.example .env >nul
  echo.
  echo Foi criado o arquivo .env.
  echo Abra-o no Bloco de Notas e configure OPENAI_API_KEY.
  echo Nunca compartilhe esse arquivo.
  notepad .env
  pause
)
call npm start
pause
