"""Short original instrumental cue, no samples or reference audio."""
import numpy as np
import wave
import subprocess,re


def stats(src,chain="anull"):
    r=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",src,"-vn","-af",
        chain+",ebur128=peak=true:framelog=verbose","-f","null","-"],stderr=subprocess.PIPE,check=True)
    lu,peak=re.findall(r"(?:I: +|Peak: +)([-0-9.inf]+) ",r.stderr.decode(errors="replace"))[-2:]
    return float(lu),float(peak)



def compose(dest,duration,cfg):
    sr=48000
    beat=60/cfg["tempo"]
    n=round(sr*duration)
    out=np.zeros((n,2))
    rng=np.random.default_rng(126)
    def add(at,signal,pan=0):
        a=round(at*sr)
        if a>=n:return
        s=signal[:n-a]
        out[a:a+len(s)]+=s[:,None]*np.array([1-pan,1+pan])
    def note(at,key,secs,level,pan,kind):
        f=440*2**((key-69)/12)
        t=np.arange(round(secs*sr))/sr
        p=2*np.pi*f*t
        if kind=="keys":
            s=(np.sin(p)+.35*np.sin(2.004*p)*np.exp(-4*t)+.13*np.sin(3*p))*np.exp(-3.6*t)*(1-np.exp(-180*t))
        elif kind=="pad":
            s=(np.sin(p)+np.sin(p*1.003)+.2*np.sin(2*p))*.5*np.minimum(1,t/.24)*np.minimum(1,(secs-t)/.55)
        else:s=(np.sin(p)+.3*np.sin(2*p))*np.minimum(1,t/.018)*np.exp(-2*t)
        add(at,s*level*np.clip((secs-t)*50,0,1),pan)
    chords=[(38,[54,57,61,64]),(33,[52,57,61,64]),(35,[54,57,62,66]),(31,[50,57,59,62])]
    for bar in range(int(duration/beat/4)+1):
        start=bar*4*beat
        bass,chord=chords[bar%4]
        for i,key in enumerate(chord):
            note(start,key,beat*5,.17,(i-1.5)*.24,"pad")
        for step in [0,2.5]:note(start+step*beat,bass,beat*1.6,.52,0,"bass")
        for j,step in enumerate([0,1.5,2,3.5]):
            i=[1,3,2,0][j]
            at=start+step*beat
            note(at,chord[i]+12,1.4,.23,-.2 if j%2 else .2,"keys")
            note(at+.75*beat,chord[i]+12,.87,.06,.33,"keys")
        for k in range(8):
            at=start+k*.5*beat
            t=np.arange(int(.32*sr))/sr
            noise=np.diff(rng.normal(size=len(t)+1))
            if k in (0,4):
                add(at,.7*np.sin(2*np.pi*(51*t+1.9*(1-np.exp(-44*t))))*np.exp(-15*t))
            if k in (2,6):
                add(at,.116*noise*np.exp(-33*t)+.18*np.sin(2*np.pi*183*t)*np.exp(-28*t))
            if k%2:add(at,noise*.055*np.exp(-65*t),(-1)**(k//2)*.34)
    t=np.arange(n)/sr
    a,b=cfg["quiet"]
    env=np.clip(t*10,0,1)*np.clip((duration-t)/1.2,0,1)*(1-.56*np.clip(np.minimum(t-a,b-t)*3,0,1))
    out*=env[:,None]
    with wave.open(str(dest),"wb") as f:
        f.setparams((2,2,sr,n,"NONE",""))
        f.writeframes((out/np.max(abs(out))*28500).astype("<i2").tobytes())
    return round(cfg["bedDb"]-stats(dest)[0],2)
