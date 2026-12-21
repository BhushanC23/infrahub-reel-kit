import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from reel import prepare,safe
class ReviewPlan(unittest.TestCase):
    def setUp(self):
        self.index=[dict(file='new name.mov',metadata=dict(audio=True,duration=6),sha256='sample',words=[[.1,.3,'आज',1],[.5,.9,'येऊ',1]])]
        self.job=dict(script='आज येऊ',shots=[dict(clip='new name.mov',cues=[[.1,'आज|येऊ']],range=[0,2])])
    def test_timing(self):
        p=prepare(self.job,self.index)
        self.assertEqual(p['frames'],60)
        self.assertEqual(p['captions'][0][3],[3,15])
    def test_revision(self):
        self.job['style']={'sizes':[70,96],'reveal':'phrase'}
        p=prepare(self.job,self.index)
        self.assertEqual(p['captions'][0][3],[3,3])
        self.assertEqual(p['sizes'],[70,96])
    def test_wrong_script(self):
        self.job['script']='Different'
        with self.assertRaises(ValueError):prepare(self.job,self.index)
    def test_bad_trim(self):
        self.job['shots'][0]['range']=[1,7]
        with self.assertRaises(ValueError):prepare(self.job,self.index)
    def test_outside_inputs(self):
        with self.assertRaises(ValueError):safe('clips','../README.md')
if __name__=='__main__':unittest.main()
