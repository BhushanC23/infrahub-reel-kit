import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
import projects as p
import dashboard


class Projects(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        change = patch.object(p, 'HOME', Path(temp.name) / '.local')
        change.start()
        self.addCleanup(change.stop)
        self.key = 'North/001-Summer'
        self.a = p.new_project('North', 'Summer', 'hi')
        self.b = p.new_project('South', 'Summer', 'en', True)
        self.job = dict(project=self.key, script='Hello', shots=[dict(clip='one.mov')])
        p.write_new(self.a / '.internal/jobs/job.json', self.job)
        for f in [self.a, self.b]:
            (f / '02-Script/Approved-Script.txt').write_text('Hello')
            (f / '01-Clips/one.mov').write_text(f.parent.name)

    def test_identical_filenames(self):
        for key, client in [(self.key, 'North'), ('South/001-Summer', 'South')]:
            with patch.object(p, 'active', p.project(key)):
                self.assertEqual((p.location('clips')/'one.mov').read_text(), client)
                self.assertIn(client, str(p.location('.cache')))
        self.assertFalse((self.b/'03-Assets/Branding').exists())

    def test_brand_snapshot(self):
        src = p.profile('North')
        cfg = src/'client.json'
        data = p.read(cfg)
        data['logos'] = {'left':'Logos/mark.png'}
        cfg.write_text(json.dumps(data))
        logo = src/'Logos/mark.png'
        logo.write_bytes(b'old')
        second = p.new_project('North','Summer')
        logo.write_bytes(b'new')
        self.assertEqual(second.name,'002-Summer')
        self.assertEqual((second/'03-Assets/Branding/Logos/mark.png').read_bytes(),b'old')
        self.assertEqual(p.job_for(self.a,'job.json')['logos'], {})
        self.assertEqual(p.job_for(self.a,'job.json')['language'],'hi')

    def test_cross_project_and_script(self):
        p.write_new(self.b/'.internal/jobs/job.json',self.job)
        with self.assertRaisesRegex(ValueError,'project'):
            p.job_for(self.b,'job.json')
        (self.a/'02-Script/Approved-Script.txt').write_text('Changed')
        with self.assertRaisesRegex(ValueError,'approved'):
            p.job_for(self.a,'job.json')

    def test_bad_paths(self):
        for name in ['../client','C:\\x','CON','A/B','..','','bad:input']:
            with self.assertRaises(ValueError):
                p.new_project(name,'Title')
        with self.assertRaises(ValueError):
            p.job_for(self.a,'../job.json')
        with self.assertRaises(ValueError):
            p.within(self.a,'../South')

    def test_numbered_revisions(self):
        versions = self.a/'04-Previews'
        first = p.version(versions)
        self.assertEqual(first.name,'V01')
        with self.assertRaises(ValueError):
            p.revise(self.a,'V01','next.json')
        (first/'preview.mp4').touch()
        (first/'checks.json').touch()
        p.write_new(first/'job.json',self.job)
        p.write_new(first/'sources.json',p.sources(self.a,self.job))
        self.assertEqual(p.read(p.revise(self.a,'V01','next.json'))['basedOn'],'V01')
        with self.assertRaises(FileExistsError):
            p.revise(self.a,'V01','next.json')
        (self.a/'01-Clips/one.mov').write_text('changed')
        with self.assertRaisesRegex(ValueError,'Original changed'):
            p.revise(self.a,'V01','other.json')
        self.assertEqual(p.version(versions).name,'V02')

    def test_index(self):
        page = dashboard.build().read_text(encoding='utf8')
        self.assertIn(self.key,page)
        self.assertIn('South/001-Summer',page)
        self.assertNotIn('https://', page)

    def test_marathi(self):
        path = p.new_project('आरोग्य','परीक्षण')
        self.assertEqual(p.project('आरोग्य/001-परीक्षण'),path)


if __name__ == '__main__':
    unittest.main()
