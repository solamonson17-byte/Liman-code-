@echo off
chcp 65001 >nul
title Liman Code - Atalho da Área de Trabalho
set "APP=%~dp0LimanCode.exe"
if not exist "%APP%" set "APP=%~dp0dist\LimanCode.exe"
if not exist "%APP%" (
  echo Não encontrei LimanCode.exe.
  echo Extraia o ZIP inteiro na mesma pasta e tente novamente.
  pause
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut([Environment]::GetFolderPath('Desktop') + '\Liman Code.lnk'); $s.TargetPath='%APP%'; $s.WorkingDirectory='%~dp0'; $s.IconLocation='%APP%,0'; $s.Save()"
if errorlevel 1 (
  echo Não foi possível criar o atalho.
  pause
  exit /b 1
)
echo Atalho criado na Área de Trabalho!
pause
