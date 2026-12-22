"""Inspect a local release ZIP and reject accidental client jobs and caches."""
from pathlib import Path
from zipfile import ZipFile
import sys
def check(path):
    with ZipFile(path) as z:
        files=[e for e in z.infolist() if not e.is_dir()]
        assert len({e.filename for e in files})==len(files)
        seen=set()
        for e in files:
            folder,sep,name=e.filename.partition('/')
            assert sep and folder=='InfraHub-Reel-Kit'
            assert all(k not in name.split('/') for k in ['.cache','.venv','.git','.local','models','node_modules','output','__pycache__','..'])
            assert not name.startswith(('job','script','.env'))
            if name.startswith(('clips/','asset/')):assert name in ['asset/.gitkeep','clips/.gitkeep']
            assert e.file_size<100000000,name
            seen.add(name)
        required={'START-HERE.html','New-Project.cmd','New-Client.cmd','My-Projects.cmd','Check-Setup.cmd','engine/projects.py','engine/dashboard.py','docs/PROJECTS.md','docs/reel-kit.svg','docs/workflow.svg','.agents/skills/infrahub-manager/SKILL.md','asset/.gitkeep','clips/.gitkeep','Setup.cmd','Update.cmd','README.md','engine/reel.py','engine/files.json','references/benchmark.mp4','references/layout-review.mp4','references/motion-master.mp4','.agents/skills/infrahub-reel/SKILL.md'}
        assert not required-seen,required-seen
        assert z.testzip() is None
        print('Verified',len(files),'files,',sum(k.startswith('SFX/') for k in seen),'effects,',Path(path).stat().st_size,'bytes')
if __name__=='__main__':check(sys.argv[1])
