"""Blend a tight opening crop into a stabilized (scale, x, y) camera path."""
import numpy as np


def zoom_out(path, fps=30, seconds=16/30, factor=1.55, pivot=(540, 669),
             size=(1080, 1920), eye_drop=55):
    cam = np.array(path, dtype=float, copy=True)
    if len(cam) < 3:
        return cam
    end = min(len(cam) - 1, max(2, round(fps * seconds)))
    t = np.arange(end + 1) / end
    # Quintic ease-in/out: zero slope and acceleration at both ends.
    tight = 1 - t**3 * (10 - 15*t + 6*t**2)
    base = cam[:end + 1, 0].copy()
    start = max(base.max(), base[-1] * factor)
    scale = base + tight * (start - base)
    ratio = (scale / base)[:, None]
    offset = pivot + (cam[:end + 1, 1:] - pivot) * ratio
    offset[:, 1] += eye_drop * tight
    cam[:end + 1, 0] = scale
    cam[:end + 1, 1:] = np.clip(offset, (1 - scale[:, None]) * size, 0)
    return cam
