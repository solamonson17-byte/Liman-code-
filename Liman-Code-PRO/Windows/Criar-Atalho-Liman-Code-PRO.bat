@echo off
setlocal
cd /d "%~dp0"
set "TARGET=%~dp0Abrir-Liman-Code-PRO.bat"
set "LINK=%USERPROFILE%\Desktop\LIMAN CODE PRO.lnk"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$s=(New-Object -ComObject WScript.Shell).CreateShortcut($env:USERPROFILE + '\Desktop\LIMAN CODE PRO.lnk'); $s.TargetPath='%~dp0Abrir-Liman-Code-PRO.bat'; $s.WorkingDirectory='%~dp0'; $s.Description='Abrir LIMAN CODE PRO'; $s.Save()"
if exist "%LINK%" (
 echo Atalho criado na area de trabalho: LIMAN CODE PRO
) else (
 echo Nao foi possivel criar o atalho automaticamente.
)
pause
