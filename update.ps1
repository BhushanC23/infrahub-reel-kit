$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
function Invoke-InfraGit {
 $result=& git @args
 if($LASTEXITCODE -ne 0){throw 'Git command failed. Check the clone, owner permissions and internet connection.'}
 return $result
}
if(!(Test-Path -LiteralPath .git)){throw 'This is not a Git clone. Clone the owner repository in another folder first.'}
if((Invoke-InfraGit branch --show-current) -ne 'main'){throw 'Switch to the shared main branch after saving local changes.'}
if(Invoke-InfraGit status --porcelain --untracked-files=normal){throw 'Local changes found. Keep your work and review it with the owner before updating.'}
$before=Invoke-InfraGit rev-parse HEAD
Invoke-InfraGit fetch --no-tags origin main
$next=Invoke-InfraGit rev-parse FETCH_HEAD
& git merge-base --is-ancestor $before $next
if($LASTEXITCODE -ne 0){throw 'The local branch has its own commits. No changes applied.'}
$paths=Invoke-InfraGit diff --name-only --no-renames $before $next
foreach($path in $paths){
 if($path -match '^(asset/|clips/|output/|models/|\.cache/|\.local/|\.venv|job[^/]*\.json$|script[^/]*\.txt$)'){throw "Incoming change to local project paths blocked: $path"}
}
if($before -ne $next){Invoke-InfraGit merge --ff-only --no-overwrite-ignore $next}
Write-Host 'Shared files checked. Verifying setup.'
& (Join-Path $PSScriptRoot 'setup.ps1')
if(!$?){throw 'Rerun Setup before editing.'}
