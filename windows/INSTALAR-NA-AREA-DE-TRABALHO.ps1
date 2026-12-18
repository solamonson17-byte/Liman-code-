$ErrorActionPreference = "Stop"
$repoZip = "https://github.com/solamonson17-byte/Claude-code-de-gra-a-liman-code-/archive/refs/heads/main.zip"
$desktop = [Environment]::GetFolderPath("Desktop")
$target = Join-Path $desktop "Liman Code"
$temp = Join-Path $env:TEMP "LimanCode-download.zip"
$extract = Join-Path $env:TEMP "LimanCode-extract"
Write-Host "Baixando Liman Code..."
Invoke-WebRequest -Uri $repoZip -OutFile $temp
if (Test-Path $extract) { Remove-Item $extract -Recurse -Force }
Expand-Archive -Path $temp -DestinationPath $extract -Force
$source = Get-ChildItem $extract -Directory | Select-Object -First 1
if (-not $source) { throw "Arquivos do projeto não encontrados." }
if (Test-Path $target) { Remove-Item $target -Recurse -Force }
New-Item -ItemType Directory -Path $target | Out-Null
Copy-Item (Join-Path $source.FullName "*") $target -Recurse -Force
$py = Get-Command py -ErrorAction SilentlyContinue
if (-not $py) { throw "Instale Python 3.13 e tente novamente." }
& py -3.13 -m venv (Join-Path $target ".venv")
if ($LASTEXITCODE -ne 0) { throw "Não consegui preparar Python 3.13." }
$pip = Join-Path $target ".venv\Scripts\python.exe"
& $pip -m pip install --upgrade pip
& $pip -m pip install "pywebview>=5.0,<7" "Pillow>=10.0"
if ($LASTEXITCODE -ne 0) { throw "Falha ao instalar dependências." }
Push-Location $target
try { & $pip (Join-Path $target "windows\criar_icone.py") } finally { Pop-Location }
$ws = New-Object -ComObject WScript.Shell
$link = $ws.CreateShortcut((Join-Path $desktop "Liman Code.lnk"))
$link.TargetPath = Join-Path $target ".venv\Scripts\pythonw.exe"
$link.Arguments = '"' + (Join-Path $target "windows\launcher.py") + '"'
$link.WorkingDirectory = $target
$link.IconLocation = Join-Path $target "liman.ico"
$link.Description = "Abrir Liman Code"
$link.Save()
Remove-Item $temp -Force -ErrorAction SilentlyContinue
Remove-Item $extract -Recurse -Force -ErrorAction SilentlyContinue
Write-Host "Atalho Liman Code criado na Área de Trabalho."
Read-Host "Pressione ENTER para fechar"
