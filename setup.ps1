param([switch]$Offline,[string]$Python)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
function Test-InfraResult([string]$Stage) {
 if ($LASTEXITCODE -ne 0) {throw "$Stage failed ($LASTEXITCODE). Resolve the error above and rerun setup."}
}
function Install-InfraTool([string]$Id){
 if($Offline){throw "Missing $Id. Rerun online."}
 if(!(Get-Command winget.exe -ErrorAction SilentlyContinue)){throw "Install Microsoft App Installer for winget, or install $Id manually."}
 winget.exe install --id $Id --exact --source winget --accept-source-agreements --accept-package-agreements
 Test-InfraResult $Id
 $env:Path=[Environment]::GetEnvironmentVariable('Path','Machine')+';'+[Environment]::GetEnvironmentVariable('Path','User')+';'+$env:Path
}
$py=Join-Path $PSScriptRoot '.venv\Scripts\python.exe'
if(!(Test-Path $py)){
 if(!$Python){
  if(Get-Command py.exe -ErrorAction SilentlyContinue){
   try {$Python=(& py.exe -3.12 -c 'import sys;print(sys.executable)' 2>$null)
    if($LASTEXITCODE -ne 0){$Python=$null}
   } catch {$Python=$null}
  }
  if(!$Python){
   Install-InfraTool 'Python.Python.3.12'
   $Python=Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'
   if(!(Test-Path $Python)){$Python=(& py.exe -3.12 -c 'import sys;print(sys.executable)')}
  }
 }
 & $Python -m venv .venv
 Test-InfraResult 'Python virtual environment'
}
& $py -c 'import sys; assert sys.version_info[:2]==(3,12) and sys.maxsize>2**32'
Test-InfraResult 'Python 3.12 x64 (use a fresh project folder if the venv moved)'
if(!(Get-Command node.exe -ErrorAction SilentlyContinue) -or !(Get-Command npm.cmd -ErrorAction SilentlyContinue)){Install-InfraTool 'OpenJS.NodeJS.LTS'}
if(!(Get-Command ffmpeg.exe -ErrorAction SilentlyContinue) -or !(Get-Command ffprobe.exe -ErrorAction SilentlyContinue)){Install-InfraTool 'Gyan.FFmpeg'}
if(!$Offline){
 & $py -m pip install --only-binary=:all: --disable-pip-version-check -r engine/requirements.lock
 Test-InfraResult 'Python libraries'
 npm.cmd ci --prefix engine --ignore-scripts --no-fund --no-audit
 Test-InfraResult 'Playwright Core'
 & $py engine/ready.py --browser
 if($LASTEXITCODE -ne 0){Install-InfraTool 'Google.Chrome'}
}
Write-Host '[2/3] Checking packages, models, captions and codecs.'
& $py -m pip check
Test-InfraResult 'Python dependency integrity'
if($Offline){ & $py engine/ready.py }else{ & $py engine/ready.py --install }
Test-InfraResult 'Readiness checks'
Write-Host 'READY - all required tools and models loaded.'
