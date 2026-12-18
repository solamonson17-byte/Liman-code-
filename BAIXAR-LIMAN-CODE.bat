@echo off
title Instalar Liman Code na Area de Trabalho
powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0windows\INSTALAR-NA-AREA-DE-TRABALHO.ps1"
if errorlevel 1 pause
