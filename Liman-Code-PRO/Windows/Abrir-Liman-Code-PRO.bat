@echo off
cd /d "%~dp0"
where node >nul 2>nul
if errorlevel 1 (
  echo Node.js nao foi encontrado.
  echo Instale a versao LTS em https://nodejs.org/
  pause
  exit /b 1
)
echo Verificando os componentes necessarios...
call npm install
if errorlevel 1 (
  echo Nao foi possivel instalar os componentes.
  pause
  exit /b 1
)
if not exist .env (
  copy .env.example .env >nul
  echo.
  echo Foi criado o arquivo .env.
  echo Configure OPENAI_API_KEY no Bloco de Notas.
  echo Nunca compartilhe esse arquivo.
  notepad .env
)
call npm start
pause
