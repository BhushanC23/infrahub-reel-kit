"""Peak-aligned local effects and dialogue-sensitive music for presenter previews."""
import json
import wave

import av
import numpy as np

RATE = 48000


def pcm(path):
    with wave.open(str(path)) as stream:
        if (stream.getnchannels(), stream.getframerate(), stream.getsampwidth()) != (2, RATE, 2):
            raise ValueError(f'Expected stereo 48 kHz PCM16 at {path}')
        raw = stream.readframes(stream.getnframes())
    return np.frombuffer(raw, '<i2').reshape(-1, 2).astype('float32') / 32768


def write(path, audio):
    with wave.open(str(path), 'wb') as stream:
        stream.setparams((2, 2, RATE, 0, 'NONE', ''))
        stream.writeframes((np.clip(audio, -1, 1) * 32767).astype('<i2').tobytes())


def place(bus, path, target, level, pan, span):
    if not (-42 <= level <= -14 and abs(pan) <= 1 and .08 <= span <= 3):
        raise ValueError('Check cue RMS, pan or duration')
    with av.open(str(path)) as source:
        res = av.AudioResampler(format='fltp', layout='stereo', rate=RATE)
        pieces = [o.to_ndarray().T for frame in source.decode(audio=0)
                  for o in res.resample(frame)]
        pieces.extend(o.to_ndarray().T for o in res.resample(None))
    if not pieces:
        raise ValueError(f'Empty effect {path}')
    samples = np.concatenate(pieces)
    peak = int(abs(samples).max(axis=1).argmax())
    offset = max(0, peak - min(target, round(RATE * min(.26, span*.4))))
    start = target - (peak-offset)
    x = samples[offset:offset+min(round(span*RATE),len(bus)-start)].copy()
    t = np.arange(len(x))
    x *= np.minimum(1, t / max(1,min(192, peak-offset)))[:,None]
    x *= np.minimum(1, t[::-1] / max(1,min(2400,len(x)-1-peak+offset)))[:,None]
    if peak == offset:
        x[0] = samples[peak]
    rms = np.sqrt(np.mean(np.pad(x, ((0,(-len(x))%1920),(0,0))).reshape(-1,3840)**2,1).max())
    if rms < 1e-7:
        raise ValueError(f'Silent or unusable cue {path}')
    x *= min(.34/abs(x).max(), 10**(level/20)/rms)
    x *= [1-max(pan,0), 1+min(pan,0)]
    bus[start:start+len(x)] += x
    return round((start + int(abs(x).max(axis=1).argmax())) / RATE, 5)


def mix(job, plan, folder):
    from reel import safe, ff
    from score import compose
    voice = np.concatenate([pcm(folder/f'voice{i}.wav') for i in range(len(plan['shots']))])
    n = plan['speech'] * 1600
    seconds = n / RATE
    effects = np.zeros((n,2), 'float32')
    log = []
    palette = job.get('palette', {})
    for role, when in job.get('sounds', []):
        file, level, pan, span = palette[role]
        at = round(when * RATE)
        if not 0 <= at < n:
            raise ValueError('Sound target outside speech')
        actual = place(effects, safe('SFX',file), at, level, pan, span)
        log.append(dict(role=role, file=file, requested=when, peak=actual))
    if job.get('music',True):
        cfg = dict(tempo=job.get('tempo',108), quiet=job.get('quiet',[seconds,seconds]),
                   bedDb=job.get('musicDb',-29))
        db = compose(folder/'bed.wav', seconds, cfg)
        blocks = np.pad(voice[:n], ((0, (-n) % 480), (0, 0)))
        levels = np.sqrt(np.mean(blocks.reshape(-1,960)**2,1))
        env = np.convolve(np.clip(levels/.065,0,1), np.hanning(29)/14, 'same')
        gain = 1-.36*np.interp(np.arange(n),np.arange(len(env))*480,env)
        bed = pcm(folder/'bed.wav')[:n] * gain[:,None] * 10**(db/20)
        write(folder/'music.wav',bed)
        voice[:n] += bed
    peak = float(abs(effects).max())
    if peak > .71:
        effects *= .71/peak
    write(folder/'effects.wav', effects)
    (folder/'sound-cues.json').write_text(json.dumps(log,indent=2),encoding='utf8')
    voice[:n] += effects
    # Float input preserves transient headroom ahead of the limiter.
    raw = folder/'mix.f32'
    voice.astype('<f4').tofile(raw)
    ff('-f','f32le','-ar',str(RATE),'-ac','2','-i',raw,
       '-af','alimiter=limit=0.76:level=0:latency=1','-c:a','aac','-b:a','256k',folder/'mix.m4a')
