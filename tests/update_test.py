"""Exercise a private local dummy remote. Does not contact GitHub or require a client project."""
from pathlib import Path
import subprocess as sp,shutil,uuid
root=Path(__file__).resolve().parents[1]
d=root/'.cache'/('git-test-'+uuid.uuid4().hex[:8])
owner=d/'owner';team=d/'employee'
owner.mkdir(parents=True)
def git(folder,*args):
    sp.run(['git','-C',folder,'-c','user.name=Test','-c','user.email=test@example.invalid',*args],check=True)
def receive(ok):
    res=sp.run(['powershell.exe','-NoProfile','-ExecutionPolicy','RemoteSigned','-File',team/'update.ps1'],capture_output=True,text=True)
    if ok:assert res.returncode==0 and 'Test setup reached' in res.stdout,(res.stdout,res.stderr)
    else:assert res.returncode and 'Incoming change' in res.stderr,res.stderr
git(owner,'init','-q','-b','main')
for name in ['update.ps1','.gitignore']:shutil.copyfile(root/name,owner/name)
(owner/'setup.ps1').write_text('Write-Host "Test setup reached"')
git(owner,'add','--','update.ps1','.gitignore','setup.ps1')
git(owner,'commit','-qm','before')
git(d,'clone','-q',str(owner),str(team))
(team/'job.json').write_text('private file')
local=team/'.local/Projects/Client/001-Test'
local.mkdir(parents=True)
(local/'note.txt').write_text('private project')
(owner/'notes.txt').write_text('new notes')
git(owner,'add','--','notes.txt')
git(owner,'commit','-qm','update')
receive(True)
assert (team/'notes.txt').read_text()=='new notes' and (team/'job.json').read_text()=='private file'
(owner/'.local').mkdir()
(owner/'.local/blocked.txt').write_text('must not enter private folders')
git(owner,'add','-f','--','.local/blocked.txt')
git(owner,'commit','-qm','private path guard')
receive(False)
assert (local/'note.txt').read_text()=='private project' and not (team/'.local/blocked.txt').exists()
git(owner,'rm','-q','.local/blocked.txt')
(owner/'job.json').write_text('must not replace')
git(owner,'add','-f','--','job.json')
git(owner,'commit','-qm','guard')
receive(False)
assert (team/'job.json').read_text()=='private file'
print('PASS: local owner update, setup invocation and protection of employee work.')
