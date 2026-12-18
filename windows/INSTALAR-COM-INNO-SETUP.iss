#define MyAppName "Liman Code"
#define MyAppVersion "0.1.0"
#define MyAppExeName "LimanCode.exe"

[Setup]
AppId={{8C16C7F1-2E54-4B9B-91A0-6D4E5A10C321}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={autopf}\Liman Code
DefaultGroupName=Liman Code
OutputDir=..\dist
OutputBaseFilename=LimanCode-Setup
SetupIconFile=..\assets\liman.ico
Compression=lzma
SolidCompression=yes
WizardStyle=modern
PrivilegesRequired=lowest
UninstallDisplayIcon={app}\{#MyAppExeName}

[Files]
Source: "..\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\Liman Code"; Filename: "{app}\{#MyAppExeName}"
Name: "{autodesktop}\Liman Code"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Criar atalho na Área de Trabalho"; GroupDescription: "Atalhos:"
