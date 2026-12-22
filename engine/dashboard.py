"""A local, read-only project index. No web server or external dependencies."""
from html import escape
from pathlib import Path
from datetime import datetime
import projects


def link(path, title):
    return f'<a href="{escape(path.as_uri())}">{escape(title)}</a>'


def build():
    home = projects.private_area('Projects')
    home.mkdir(parents=True, exist_ok=True)
    cards = []
    for meta in sorted(home.glob('*/*/.internal/project.json')):
        key = meta.parents[2].name + '/' + meta.parents[1].name
        try:
            folder = projects.project(key)
            data = projects.read(meta)
            versions = sorted((folder / '04-Previews').glob('V*/preview.mp4'),
                              key=lambda p: int(p.parent.name[1:]), reverse=True)
            buttons = [link(folder, 'Open folder'), link(folder/'01-Clips','Clips')]
            status = 'Awaiting first preview'
            if versions:
                latest = versions[0].parent
                status = latest.name + ' available'
                for file,label in [('smooth.mp4','Play smooth'),('preview.mp4','Full HD'),
                                   ('captions.srt','Captions'),('checks.json','Checks')]:
                    if (latest/file).is_file():
                        buttons.append(link(latest/file,label))
            cards.append(f'<article><b>{escape(data["language"].upper())} &nbsp; / &nbsp; {status}</b>'
                         f'<h2>{escape(key)}</h2><div>{" ".join(buttons)}</div></article>')
        except (OSError,ValueError,KeyError,TypeError):
            cards.append(f'<article>Check project metadata or folder links for {escape(key)}.</article>')
    target = home.parent/'My-Projects.html'
    if target.is_symlink() or target.is_junction():
        raise ValueError('Choose a real local index file.')
    target.write_text("""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>InfraHub | My reels</title>
<style>
body{background:#101b25;color:#faf9f6;margin:6vw auto;padding:0 6vw;max-width:1080px;font:16px/1.6 "Segoe UI",sans-serif}
b{color:#77e5cc;font-size:13px;letter-spacing:1.8px}h1{font-size:clamp(40px,6vw,80px);line-height:1.05;margin:18px 0}
p{color:#becedb}article{border-top:1px solid #415567;padding:26px 0}h2{margin:4px 0 19px;overflow-wrap:anywhere}
a{display:inline-block;padding:8px 16px;border-radius:7px;background:#223646;color:white;margin:0 4px 8px 0;text-decoration:none}
a:first-child,a:hover{background:#77e5cc;color:#10252b}input{font:inherit;padding:12px 18px;border-radius:8px;margin:12px 0 32px;width:min(80%,500px)}
</style><body><b>INFRAHUB &nbsp; / &nbsp; REEL KIT</b><h1>My projects</h1>
<p>Run New-Project.cmd to start a reel. Reopen My-Projects.cmd to refresh this list.</p>
<input type="search" aria-label="Search projects" placeholder="Find a client or reel" oninput="for(const a of document.querySelectorAll('article'))a.hidden=!a.textContent.toLowerCase().includes(this.value.toLowerCase())">
""" + (''.join(cards) or '<article>Your first reel will appear here.</article>') +
                      f'<p>Local index generated {datetime.now():%d %b %Y at %H:%M}</p></body></html>', encoding='utf8')
    return target
