import sys
import unittest
import tempfile
import wave
from pathlib import Path
from unittest.mock import patch
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/'engine'),str(ROOT/'.agents/skills/infrahub-reel/scripts')]
import reel
import presenter
import sound
from opening import zoom_out


class TestPresenter(unittest.TestCase):
    def test_opening(self):
        original = np.tile([1.16,-70,-100], (45,1))
        cam = zoom_out(original)
        self.assertAlmostEqual(cam[0,0], 1.55*1.16)
        self.assertTrue(np.all(np.diff(cam[:,0])<=0))
        np.testing.assert_allclose(cam[16:],original[16:])
        self.assertIn(np.argmax(-np.diff(cam[:,0])), (7,8))

    def test_occlusion(self):
        image = np.full((1920,1080,3),105,np.uint8)
        mask = np.ones((1920,1080),np.float32)
        item = np.full((160,160,4),255,np.float32)
        pose = presenter.motion('L',.7,2,160,535)
        presenter.toss(image,item,mask,pose)
        self.assertTrue((image==105).all())
        presenter.toss(image,item,mask*0,pose)
        self.assertGreater(image.max(),200)
        self.assertLess(image.min(),105)

    def test_peak_and_partial_audio_block(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            n = 133 * 1600
            signal = np.zeros((48000,2),np.float32)
            signal[9011] = .9
            sound.write(d/'hit.wav',signal)
            out = np.zeros_like(signal)
            peak = sound.place(out,d/'hit.wav',12800,-20,0,.6)
            self.assertAlmostEqual(peak,8/30,places=5)
            sound.write(d/'voice0.wav',np.zeros((n,2),np.float32))
            def bed(path, seconds, settings):
                sound.write(path,np.full((n,2),.05,np.float32))
                return 0
            with patch('score.compose',bed), patch('reel.ff'):
                sound.mix({},dict(speech=133,shots=[{}]),d)
            self.assertEqual((d/'mix.f32').stat().st_size,n*8)

    def test_reviewed_timing_requires_all_words(self):
        with self.assertRaises(ValueError):
            reel.reviewed_index({'shots':[{'clip':'example.mov','cues':[[0,'hello']]}]})

if __name__=='__main__':
    unittest.main()
