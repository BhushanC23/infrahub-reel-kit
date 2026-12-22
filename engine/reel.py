"""Local, versioned presenter review. No automatic publication."""
import argparse, json, subprocess as sp, math, sys, re, uuid, os
from pathlib import Path
from datetime import datetime
import projects
from projects import location
from ready import setup, sha, browser, root
def save(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf8')
def read(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))
def safe(folder,name):
    p=(location(folder)/name).resolve()
    if not p.is_relative_to(location(folder).resolve()) or not p.is_file():raise ValueError('Missing or outside '+folder+': '+name)
    return p
def probe(p):
    j=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',p]))
    v=next(s for s in j['streams'] if s['codec_type']=='video')
    return dict(duration=float(v.get('duration') or j['format']['duration']),audio=any(s['codec_type']=='audio' for s in j['streams']),transfer=v.get('color_transfer','unknown'),width=v['width'],height=v['height'])
def scan(lang):
    from faster_whisper import WhisperModel
    clips=sorted(p for p in location('clips').iterdir() if p.suffix.lower() in {'.mov','.mp4','.mkv','.m4v','.webm'})
    if not clips:raise ValueError(f'Add videos directly to {location("clips")} first.')
    folder=location('.cache')/'speech';folder.mkdir(exist_ok=True,parents=True)
    result=[];model=None
    for file in clips:
        p=safe('clips',file.name);h=sha(p)
        cache=folder/(h+'-'+lang+'.json')
        if not cache.exists():
            meta=probe(p);words=[]
            if meta['audio']:
                if model is None:model=WhisperModel('models/small',device='cpu',compute_type='int8',cpu_threads=3,local_files_only=True)
                import numpy as np
                waveform=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-nostdin','-i',p,'-vn','-ar','16000','-ac','1','-f','f32le','-']),dtype='<f4').copy()
                segments,_=model.transcribe(waveform,language=lang,word_timestamps=True,condition_on_previous_text=False,vad_filter=True,beam_size=3)
                for seg in segments:
                    for w in seg.words or []:words.append([round(w.start,3),round(w.end,3),w.word.strip(),round(w.probability,2)])
            save(cache,dict(metadata=meta,sha256=h,words=words))
        result.append(dict(file=p.name,**read(cache)))
        print('Indexed',p.name,flush=True)
    save(location('.cache')/'analysis.json',result)
    return result
def timecode(f):
    ms=round(f*1000/30)
    return f'{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}'
def prepare(job,index):
    source={r['file']:r for r in index};shots=[];captions=[];start=0
    for spec in job['shots']:
        src=source[spec['clip']];meta=src['metadata']
        if not meta['audio']:raise ValueError('Presenter needs recorded audio')
        a,b=spec.get('range',[0,meta['duration']])
        if not 0<=a<b<=meta['duration']+.04:raise ValueError('Cut outside source')
        n=math.floor((b-a)*30+.001)
        if n<9:raise ValueError('Cut too short')
        cues=spec['cues']
        if not cues:raise ValueError('Each speaking shot needs approved captions')
        for i,c in enumerate(cues):
            t,copy=c[:2];tokens=copy.replace('|',' ').split()
            if not tokens or copy.count('|')>1:raise ValueError('Use one or two lines')
            lo=start+round(t*30);hi=start+(round(cues[i+1][0]*30) if i+1<len(cues) else n)
            if not start<=lo<hi<=start+n or hi-lo<max(6,len(tokens)+2):raise ValueError('Caption spacing '+copy)
            if len(c)>2:keys=[start+round(x*30) for x in c[2]]
            else:
                # Match speech onset quantiles when the ASR spelling differs from the script.
                times=[start+round((w[0]-a)*30) for w in src['words'] if lo<=start+round((w[0]-a)*30)<hi]
                keys=[lo]
                for j in range(1,len(tokens)):
                    k=times[j] if len(times)==len(tokens) else lo+round(j*(hi-lo)*.82/len(tokens))
                    keys.append(min(hi-3,max(keys[-1],k)))
            if len(keys)!=len(tokens) or keys[0]!=lo or keys!=sorted(keys) or keys[-1]>=hi:raise ValueError('Check word times '+copy)
            captions.append([lo,hi,copy,keys])
        shots.append(dict(**spec,source_start=a,frames=n,dest=start,meta=meta,sha256=src['sha256']))
        start+=n
    if not shots:raise ValueError('No selected speech')
    actual=' '.join(' '.join(c[2].replace('|',' ').split()) for c in captions)
    if actual!=' '.join(job['script'].split()):raise ValueError('Caption text differs from approved script')
    if job.get('outro'):
        file=safe('asset',job['outro']);meta=probe(file)
        shots.append(dict(clip=job["outro"],frames=round(meta['duration']*30),source_start=0,dest=start,meta=meta,outro=True,sha256=sha(file)))
    style=job.get('style',{})
    if style.get('reveal')=='phrase':
        for item in captions:item[3]=[item[0]]*len(item[3])
    return dict(frames=sum(s['frames'] for s in shots),speech=start,shots=shots,captions=captions,faces=style.get('faces',[0,1]),sizes=style.get('sizes',[80,98]),style=style,language=job.get('language','mr'))
def ff(*args):sp.run(['ffmpeg','-v','error','-nostdin','-y','-threads','2','-filter_threads','2',*args],check=True)
def normalize(s,d,i):
    src=safe('asset' if s.get('outro') else 'clips',s['clip'])
    if sha(src)!=s['sha256']:raise ValueError('Input changed')
    n=s['frames'];dur=n/30;vf='fps=30,'
    if s['meta']['transfer'] in ('arib-std-b67','smpte2084'):
        vf+='zscale=transfer=linear:npl=200,format=gbrpf32le,zscale=primaries=bt709,exposure=exposure='+str(float(s.get('ev',-1.0)))+',tonemap=mobius:param=0.32:desat=1.5:peak=4,zscale=transfer=bt709:matrix=bt709:range=limited,format=yuv420p,'
    if s.get('outro'):vf+='scale=1080:1920:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,'
    else:
        cx=min(1,max(0,float(s.get('cropX',.5))))
        vf+=f"crop=w='trunc(min(iw,ih*9/16)/2)*2':h='trunc(min(ih,iw*16/9)/2)*2':x='(iw-ow)*{cx}':y='(ih-oh)/2',scale=1080:1920:flags=lanczos,"
        vf+='eq=saturation='+str(float(s.get('saturation',1)))+':gamma='+str(float(s.get('gamma',1)))+','
    vf+='setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=0.2'
    args=['-ss',str(s['source_start']),'-i',src]
    if not s['meta']['audio']:args+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
    ff(*args,'-map','0:v:0','-vf',vf,'-frames:v',str(n),'-an','-c:v','libx264','-threads','3','-preset','veryfast','-crf','15',d/f'base{i}.mp4')
    chain='volume=-2.5dB' if s.get('outro') else 'highpass=f=75,afftdn=nr=5:nf=-40,equalizer=f=2900:t=q:w=1:g=1.2,acompressor=threshold=0.19:ratio=1.5:attack=10:release=100,loudnorm=I=-16:TP=-2.5:LRA=9'
    af=f'atrim=duration={dur},asetpts=PTS-STARTPTS,{chain},aresample=48000,apad,atrim=end_sample={n*1600},afade=in:d=0.005,afade=out:st={dur-.012}:d=0.012'
    ff(*args,'-map','0:a:0' if s['meta']['audio'] else '1:a:0','-vn','-af',af,'-ac','2','-ar','48000',d/f'voice{i}.wav')
def mix(job,plan,d):
    from score import compose
    n=len(plan['shots']);inputs=[];graph=[]
    for i in range(n):inputs+=['-i',d/f'voice{i}.wav']
    graph.append(''.join(f'[{i}:a]' for i in range(n))+f'concat=n={n}:v=0:a=1[v]')
    labels=['[v]'];seconds=plan['speech']/30
    if job.get('music',True):
        gain=compose(d/'bed.wav',seconds,dict(tempo=job.get('tempo',115),quiet=job.get('quiet',[seconds,seconds]),bedDb=job.get('musicDb',-31)))
        inputs+=['-i',d/'bed.wav'];graph.append(f'[{n}:a]volume={gain}dB[m]');labels.append('[m]');n+=1
    for fx in job.get('sfx',[]):
        file,at,length,db=fx
        if not 0<=at<seconds or not .05<=length<=3 or not -60<=db<=-10:raise ValueError('SFX timing or level')
        length=min(seconds-at,length)
        inputs+=['-i',safe('SFX',file)]
        graph.append(f'[{n}:a]aresample=48000,atrim=duration={length},asetpts=PTS-STARTPTS,afade=in:d=.005,afade=out:st={max(0,length-.04)}:d=0.04,volume={db}dB,adelay={round(at*48000)}S:all=1[f{n}]'.replace('d=.005','d=0.005'))
        labels.append(f'[f{n}]');n+=1
    graph.append(''.join(labels)+f'amix=inputs={len(labels)}:duration=first:normalize=0,alimiter=limit=0.80:level=0:latency=1[out]')
    ff(*inputs,'-filter_complex',';'.join(graph),'-map','[out]','-c:a','aac','-b:a','256k','-ar','48000',d/'mix.m4a')
def render(job,index):
    from visual import composite
    from score import stats
    plan=prepare(job,index)
    profile=None
    if plan['style'].get('preset')=='presenter':
        sys.path.insert(0,str(root/'.agents/skills/infrahub-reel/scripts'))
        import presenter as profile
        from sound import mix as mix_presenter
        if job.get('sounds') and job.get('sfx'):
            raise ValueError('Choose palette sounds or legacy sfx')
        for shot in plan['shots']:
            prior=0
            for g in sorted(shot.get('visuals',[]),key=lambda g:g['from']):
                if g['kind'] not in ('keyword','prop','panel') or not prior<=g['from']<g['to']<=shot['frames']/30+.001:
                    raise ValueError('Check visual type, overlap or shot-relative timing')
                if g['kind']=='keyword' and (not g['text'].strip() or '|' in g['text']):
                    raise ValueError('Use a short single-line keyword')
                if g['kind']=='prop' and not 40<=int(g.get('width',425))<=850:
                    raise ValueError('Bad prop width')
                prior=g['to']
            if shot.get('step'):
                current,total=shot['step']
                if not 1<=current<=total<=99:
                    raise ValueError('Check tip number')
    elif job.get('sounds') or job.get('palette'):
        raise ValueError('Sound palette requires presenter preset')
    d=projects.version(location('output')) if projects.active else Path('output')/(datetime.now().strftime('%Y%m%d-%H%M%S')+'-'+uuid.uuid4().hex[:5])
    if not projects.active:d.mkdir(parents=True)
    if projects.active:save(d/'sources.json',projects.sources(projects.active,job))
    save(d/'job.json',job);save(d/'timeline.json',plan)
    (d/'captions.srt').write_text('\n'.join(f'{i+1}\n{timecode(a)} --> {timecode(b)}\n'+s.replace('|','\n')+'\n' for i,(a,b,s,k) in enumerate(plan['captions'])),encoding='utf8')
    sp.run(['node','engine/mr_type.cjs',browser(),d],check=True)
    for i,s in enumerate(plan['shots']):normalize(s,d,i)
    if profile and not job.get('sfx'):
        mix_presenter(job,plan,d)
    else:
        mix(job,plan,d)
    composite(job,plan,d,profile)
    tmp=d/'checking.mp4'
    ff('-i',d/'picture.mp4','-i',d/'mix.m4a','-map','0:v','-map','1:a','-c','copy','-movflags','+faststart',tmp)
    v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',tmp]))['streams']
    if (v['width'],v['height'],int(v['nb_frames']))!=(1080,1920,plan['frames']) or abs(float(a['duration'])-plan['frames']/30)>.04:raise ValueError('A/V length mismatch')
    ff('-xerror','-i',tmp,'-f','null','-')
    save(d/'checks.json',dict(status='review',frames=plan['frames'],lufs_peak=stats(tmp),sha256=sha(tmp)))
    if profile:
        ff('-i',tmp,'-vf','scale=540:960:flags=area','-c:v','libx264','-threads','3',
           '-preset','veryfast','-crf','19','-g','30','-c:a','copy','-movflags','+faststart',d/'smooth.mp4')
    tmp.replace(d/'preview.mp4')
    if projects.active:
        with (location('review')/'Edit-History.md').open('a',encoding='utf8') as history:
            history.write(f"- {datetime.now():%Y-%m-%d %H:%M} {d.name} | based on {job.get('basedOn','original')} | {plan['frames']} frames | {sha(d/'preview.mp4')}\n")
    print(d/'preview.mp4')
def reviewed_index(job):
    """Use manually checked cues when ASR is incomplete. Keep media verification."""
    names = dict.fromkeys(s['clip'] for s in job['shots'])
    for shot in job['shots']:
        for cue in shot['cues']:
            if len(cue) < 3:
                raise ValueError('Reviewed mode requires explicit word onsets for every cue')
    result = []
    for name in names:
        p = safe('clips', name)
        result.append(dict(file=name, metadata=probe(p), sha256=sha(p), words=[]))
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('action',choices=['scan','preview']);ap.add_argument('--job',default='job.json');ap.add_argument('--lang',choices=['mr','hi','en'])
    ap.add_argument('--project',help='Explicit local project ID, e.g. Demo/001-Welcome')
    args=ap.parse_args()
    job={}
    if args.project is not None:
        projects.active=projects.project(args.project)
        os.environ['INFRAHUB_ASSETS']=str(location('asset'))
        if args.action=='preview':
            job=projects.job_for(projects.active,args.job)
        else:
            job={'language':args.lang or read(projects.active/'.internal/project.json')['language']}
    else:
        os.environ.pop('INFRAHUB_ASSETS',None)
        if args.action=='preview':job=read(args.job)
    lang=job.get('language',args.lang or 'mr')
    if lang not in ['mr','hi','en']:raise ValueError('Language')
    setup()
    index=reviewed_index(job) if job.get('reviewedTiming') is True else scan(lang)
    if args.action=='preview':render(job,index)
