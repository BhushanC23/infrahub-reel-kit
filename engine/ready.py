"""Bootstrap public model files by pinned SHA and run local checks before any media processing."""
import hashlib, os, json, sys, subprocess as sp, shutil, urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def browser():
    choices=[os.getenv('REEL_BROWSER'),*(shutil.which(n) for n in ['chrome','chromium','msedge','google-chrome'])]
    for env in ['ProgramFiles','ProgramFiles(x86)','LOCALAPPDATA']:
        for rel in ['Google/Chrome/Application/chrome.exe','Microsoft/Edge/Application/msedge.exe']:
            choices.append(Path(os.getenv(env,'.'))/rel)
    return next((str(p) for p in choices if p and Path(p).is_file()),None)
def sha(p):
    with open(p,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def setup(install=False):
    if install:
        import truststore
        truststore.inject_into_ssl()
    if sys.version_info[:2]!=(3,12):raise RuntimeError('Use the project Python 3.12 environment.')
    for name in ('ffmpeg','ffprobe','node'):
        if not shutil.which(name):raise RuntimeError('Missing '+name)
    for mode,items in [('filters','fps trim zscale tonemap loudnorm acompressor highpass afade amix ebur128'),('encoders','libx264 aac')]:
        report=sp.check_output(['ffmpeg','-hide_banner','-'+mode],text=True,errors='replace')
        for item in items.split():
            if ' '+item+' ' not in report:raise RuntimeError('Missing FFmpeg '+item)
    if not browser():raise RuntimeError('Set REEL_BROWSER to Chrome or Edge.')
    for name,(url,h) in json.loads(Path('engine/files.json').read_text(encoding='utf8')).items():
        path=Path(name)
        if path.exists() and sha(path)==h:continue
        if not install or not url:raise RuntimeError('Missing or changed '+name+'. Restore the file or run Setup.')
        path.parent.mkdir(exist_ok=True,parents=True)
        print('Downloading',name,flush=True)
        tmp=path.with_suffix('.partial')
        with urllib.request.urlopen(url,timeout=120) as r,tmp.open('wb') as out:shutil.copyfileobj(r,out)
        if sha(tmp)!=h:raise ValueError('Unexpected checksum '+name)
        tmp.replace(path)
    import av,cv2,numpy as np,onnxruntime as ort
    from faster_whisper import WhisperModel
    model=WhisperModel('models/small',device='cpu',compute_type='int8',cpu_threads=2,local_files_only=True)
    segments,_=model.transcribe(np.zeros(16000,dtype='float32'),language='mr',vad_filter=True)
    list(segments)
    opts=ort.SessionOptions();opts.intra_op_num_threads=2
    mat=ort.InferenceSession('models/rvm.onnx',opts,providers=['CPUExecutionProvider'])
    mat.run(None,dict(zip(['src','r1i','r2i','r3i','r4i','downsample_ratio'],[np.zeros((1,3,128,128),np.float32),*[np.zeros((1,1,1,1),np.float32)]*4,np.array([.5],np.float32)])))
    cv2.FaceDetectorYN_create('models/yunet.onnx','',(320,320)).detect(np.zeros((320,320,3),np.uint8))
    av.codec.Codec('libx264','w')
    sp.run(['node','engine/mr_type.cjs',browser(),'.cache/check','check'],check=True)
    print('READY: offline transcription, face detection, matting, Marathi shaping and codecs.',flush=True)
if __name__=='__main__':
    if '--browser' in sys.argv:sys.exit(0 if browser() else 1)
    setup('--install' in sys.argv)
