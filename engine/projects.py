"""Private client library and project folders. Each process selects its own reel."""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = ROOT / '.local'
LANGUAGES = ('mr', 'hi', 'en')
FOLDERS = {'clips': '01-Clips', 'script': '02-Script', 'asset': '03-Assets',
           'output': '04-Previews', 'final': '05-Final', 'review': '06-Review',
           'jobs': '.internal/jobs', '.cache': '.internal/cache'}
active = None


def slug(value):
    value = re.sub(r'\s+', '-', value.strip())
    if not re.fullmatch(r'[\w][\w\u0900-\u097F-]{0,39}', value) or Path(value).is_reserved():
        raise ValueError('Use 1-40 letters, numbers, spaces, underscores or hyphens.')
    return value


def within(base, relative):
    if Path(relative).anchor or '..' in Path(relative).parts or ':' in str(relative):
        raise ValueError('Use a relative path inside the selected folder.')
    path = base / relative
    if not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Path outside the selected folder.')
    return path


def check_tree(folder):
    if folder.is_symlink() or folder.is_junction():
        raise ValueError('Choose a real folder, without links or junctions.')
    if folder.is_dir():
        for child in folder.iterdir():
            check_tree(child)


def private_area(name):
    area = HOME / name
    for part in (HOME, area):
        if part.is_symlink() or part.is_junction():
            raise ValueError('Private project folders cannot be links.')
    return area


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write_new(path, data):
    with path.open('x', encoding='utf8') as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)


def profile(client, language='mr'):
    client = slug(client)
    folder = within(private_area('Clients'), client)
    if folder.exists():
        check_tree(folder)
        read(folder / 'client.json')
        return folder
    folder.mkdir(parents=True)
    for name in ('Logos', 'Fonts', 'Outro', 'Brand-Guide'):
        (folder / name).mkdir()
    write_new(folder / 'client.json', dict(client=client, language=language, logos={},
                                          outro=None, direction='', style={}))
    return folder


def new_project(client, topic, language=None, unbranded=False):
    client, topic = slug(client), slug(topic)
    src = profile(client, language or 'mr')
    if src.name != read(src / 'client.json')['client']:
        raise ValueError('Use the exact client name, including capital letters.')
    prefs = read(src / 'client.json')
    lang = language or prefs['language']
    if lang not in LANGUAGES:
        raise ValueError('Choose mr, hi or en.')
    group = within(private_area('Projects'), client)
    group.mkdir(parents=True, exist_ok=True)
    if group.is_junction() or group.is_symlink():
        raise ValueError('Client folder cannot be a link.')
    used = [int(p.name.split('-')[0]) for p in group.iterdir()
            if re.match(r'^\d+-', p.name)]
    number = max(used, default=0) + 1
    while True:
        folder = group / f'{number:03d}-{topic}'
        try:
            folder.mkdir()
            break
        except FileExistsError:
            number += 1
    for name in FOLDERS.values():
        (folder / name).mkdir(parents=True)
    assets = folder / FOLDERS['asset']
    for name in ('Provided-Images', 'Generated-Images'):
        (assets / name).mkdir()
    if not unbranded:
        shutil.copytree(src, assets / 'Branding')
    key = f'{client}/{folder.name}'
    write_new(folder / '.internal/project.json', dict(project=key, language=lang,
              created=datetime.now(timezone.utc).isoformat(), branding=not unbranded))
    (folder / '02-Script/Approved-Script.txt').touch()
    for name in ('Feedback.md', 'Edit-History.md'):
        (folder / '06-Review' / name).touch()
    return folder


def project(key):
    parts = key.split('/')
    if len(parts) != 2 or not re.fullmatch(r'\d{3,}-[\w\u0900-\u097F-]+', parts[1]):
        raise ValueError('Use Client/001-Topic from the project list.')
    folder = within(private_area('Projects'), slug(parts[0]) + '/' + parts[1])
    if folder.parent.is_junction() or folder.parent.is_symlink():
        raise ValueError('Client folder cannot be a link.')
    check_tree(folder)
    if read(folder / '.internal/project.json')['project'] != key:
        raise ValueError('Use the exact project ID from the list.')
    return folder


def location(name):
    if active and name in FOLDERS:
        return within(active, FOLDERS[name])
    return ROOT / name


def version(folder):
    last = max((int(p.name[1:]) for p in folder.iterdir() if re.fullmatch(r'V\d+', p.name)), default=0)
    for n in range(last+1, 100000):
        dest = folder / f'V{n:02d}'
        try:
            dest.mkdir()
            return dest
        except FileExistsError:
            continue
    raise ValueError('Version limit reached.')


def job_for(folder, name):
    if not re.fullmatch(r'[\w-]+\.json', name):
        raise ValueError('Use a job filename such as edit-01.json.')
    job = read(within(folder / FOLDERS['jobs'], name))
    meta = read(folder / '.internal/project.json')
    if job.get('project') != meta['project']:
        raise ValueError('Job project must match the selected project ID.')
    script = (folder / '02-Script/Approved-Script.txt').read_text(encoding='utf-8-sig')
    if not script.strip() or script.split() != job['script'].split():
        raise ValueError('Check the approved script in 02-Script against this job.')
    job.setdefault('language', meta['language'])
    if job.get('language') not in LANGUAGES:
        raise ValueError('Choose mr, hi or en.')
    if job.get('basedOn'):
        verify_sources(folder, job['basedOn'])
    brand = folder / '03-Assets/Branding'
    prefs = read(brand / 'client.json') if meta['branding'] else {}
    def asset(name):
        path = within(brand, name)
        if not path.is_file():
            raise ValueError('Missing branding file: ' + str(name))
        return path.relative_to(folder / '03-Assets').as_posix()
    if 'logos' not in job:
        job['logos'] = {side: asset(file) for side, file in prefs.get('logos', {}).items()}
    if not job.get('basedOn') and 'outro' not in job and prefs.get('outro'):
        job['outro'] = asset(prefs['outro'])
    if not job.get('basedOn'):
        job['style'] = {'preset': 'presenter', **prefs.get('style', {}), **job.get('style', {})}
    return job


def sources(folder, job):
    """Fingerprint the exact inputs for future revisions without copying raw media."""
    paths = set()
    for shot in job['shots']:
        paths.add(within(folder / FOLDERS['clips'], shot['clip']))
        for visual in shot.get('visuals', []):
            if visual.get('file'):
                paths.add(within(folder / FOLDERS['asset'], visual['file']))
    for file in [*job.get('logos', {}).values(), job.get('outro'),
                 *job.get('style', {}).get('extraFonts', [])]:
        if file:
            paths.add(within(folder / FOLDERS['asset'], file))
    result = {}
    for path in sorted(paths):
        with path.open('rb') as stream:
            result[path.relative_to(folder).as_posix()] = hashlib.file_digest(stream, 'sha256').hexdigest()
    return result


def verify_sources(folder, source):
    if not re.fullmatch(r'V\d{2,}', source):
        raise ValueError('Choose an existing version such as V01.')
    base = folder / FOLDERS['output'] / source
    for relative, expected in read(base / 'sources.json').items():
        with within(folder, relative).open('rb') as stream:
            if hashlib.file_digest(stream, 'sha256').hexdigest() != expected:
                raise ValueError('Original changed. Restore it before revising: ' + relative)


def revise(folder, source, name):
    if not re.fullmatch(r'V\d{2,}', source) or not re.fullmatch(r'[\w-]+\.json', name):
        raise ValueError('Supply a version and a new filename, e.g. V01 edit-02.json.')
    base = folder / FOLDERS['output'] / source
    if not (base / 'preview.mp4').is_file() or not (base / 'checks.json').is_file():
        raise ValueError('Choose a completed preview.')
    verify_sources(folder, source)
    job = read(base / 'job.json')
    job['basedOn'] = source
    dest = folder / FOLDERS['jobs'] / name
    write_new(dest, job)
    return dest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    for action in ('client', 'new'):
        p = sub.add_parser(action)
        p.add_argument('client')
        p.add_argument('--lang', choices=LANGUAGES)
        if action == 'new':
            p.add_argument('topic')
            p.add_argument('--unbranded', action='store_true')
    sub.add_parser('list')
    sub.add_parser('dashboard')
    sub.add_parser('client-wizard')
    sub.add_parser('wizard')
    sub.add_parser('show').add_argument('project')
    p = sub.add_parser('revise')
    for name in ('project', 'version', 'filename'):
        p.add_argument(name)
    a = parser.parse_args()
    if a.action == 'dashboard':
        from dashboard import build
        os.startfile(build())
        return
    if a.action == 'client-wizard':
        client = input('Client name: ')
        lang = input('Default language (mr, hi or en): ').strip() or 'mr'
        if lang not in LANGUAGES:
            raise ValueError('Choose mr, hi or en.')
        os.startfile(profile(client, lang))
        return
    if a.action == 'list':
        for f in sorted(private_area('Projects').glob('*/*/.internal/project.json')):
            print(f.parents[2].name + '/' + f.parents[1].name)
        return
    if a.action == 'client':
        print(profile(a.client, a.lang or 'mr'))
        return
    if a.action == 'wizard':
        client = input('Client name: ')
        topic = input('Reel title: ')
        lang = input('Language (mr, hi, en, or Enter for client default): ').strip()
        folder = new_project(client, topic, lang or None)
    elif a.action == 'new':
        folder = new_project(a.client, a.topic, a.lang, a.unbranded)
    else:
        folder = project(a.project)
    if a.action == 'revise':
        print(revise(folder, a.version, a.filename))
        return
    print('Project ID:', read(folder / '.internal/project.json')['project'])
    print('Folder:', folder)
    print('Add original takes to 01-Clips and the approved text to 02-Script.')
    for d in sorted((folder / '04-Previews').glob('V*')):
        print(d.name, 'Complete' if (d/'preview.mp4').is_file() else 'Incomplete')
    if a.action == 'wizard':
        os.startfile(folder)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        sys.exit('Project error: ' + str(error))
