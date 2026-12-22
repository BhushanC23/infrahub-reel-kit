import cv2 as cv, numpy as np,math
from visual import ease,clip
from opening import zoom_out
from visual import eye, image, over
from pathlib import Path
import av, json, subprocess
def soften(frame,mask,amount):
 small=cv.resize(frame,(270,480),interpolation=cv.INTER_AREA)
 soft=cv.resize(cv.GaussianBlur(small,(7,7),1.52),(1080,1920))
 alpha=(1-mask)*(.86*amount)
 return cv.blendLinear(frame,soft,1-alpha,alpha)
def motion(kind,t,duration,width,rest_y):
 side=-1 if kind=='L' else 1
 launch=min(.57,duration*.345);end=min(.36,duration*.2)
 q=clip(t/launch);exit=ease((t-duration+end)/end)
 move=ease(q);settle=max(0,t-launch)
 bump=math.sin(q*math.pi)**2
 # Subtle pendulum once past the launch apex.
 swing=math.sin(settle*3.7)*ease(settle/.22)
 glide=(move+.038*math.sin(math.pi*move))*(1-exit)
 cx=540+side*((540-(width*.49+40))*glide+22*bump+6*swing)
 cy=900-(900-rest_y)*glide-114*bump+6*swing
 angle=side*(33-45*move-4*bump+2.9*swing+18*exit)
 scale=.38+.62*glide+.085*math.sin(move*math.pi)
 return width,cx,cy,angle,scale,min(ease(t/.16),1-exit),min(ease(t/.35),1-exit)
def toss(frame,item,mask,pose):
 width,cx,cy,angle,scale,opacity,blur=pose
 h,w=item.shape[:2]
 T=cv.getRotationMatrix2D((w/2,h/2),angle,scale)
 T[:,2]+=np.array([cx-w/2,cy-h/2])
 x,y,bw,bh=cv.boundingRect(cv.transform(np.float32([[[0,0],[w,0],[w,h],[0,h]]]),T))
 x0=max(0,x-43);y0=max(0,y-38);x1=min(1080,x+bw+54);y1=min(1920,y+bh+62)
 T[:,2]-=[x0,y0]
 size=(x1-x0,y1-y0)
 rgba=cv.warpAffine(item,T,size)
 a=rgba[:,:,3]/255
 shadow=cv.resize(a,(max(1,size[0]//4),max(1,size[1]//4)),interpolation=cv.INTER_AREA)
 shadow=cv.GaussianBlur(shadow,(19,19),3.4)
 shadow=cv.warpAffine(shadow,np.float32([[4,0,7],[0,4,17]]),size)*.34
 fg=mask[y0:y1,x0:x1]
 roi=frame[y0:y1,x0:x1]
 reveal=(1-fg)*opacity
 fade=1-reveal*(a+shadow*(1-a))
 roi[:]=np.clip(roi*fade[:,:,None]+rgba[:,:,:3]*reveal[:,:,None],0,255)



def smooth(a, sigma):
    return cv.GaussianBlur(a.astype('float64'), (1, 6*sigma+1), sigma,
                           borderType=cv.BORDER_REFLECT).reshape(a.shape)


def track(video, shot, detector, checks, first, options):
    """Measure background motion and interpolate face anchors before encoding."""
    samples, path = [], [np.zeros(2)]
    prev = None
    with av.open(str(video)) as src:
        src.streams.video[0].codec_context.thread_count = 2
        for j, raw in enumerate(src.decode(video=0)):
            frame = raw.reformat(width=360, height=640, format='bgr24').to_ndarray()
            if j % 6 == 0:
                pt = eye(detector, frame)
                checks.append([shot['dest']+j, None if pt is None else pt.tolist()])
                if pt is not None:
                    samples.append([j, *pt])
            gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
            if prev is not None:
                edges = np.ones_like(gray)
                edges[:, 85:275] = 0
                pts = cv.goodFeaturesToTrack(prev, 100, .01, 10, mask=edges)
                delta = np.zeros(2)
                if pts is not None and len(pts)>6:
                    q, st, err = cv.calcOpticalFlowPyrLK(prev, gray, pts, None)
                    ok = (st.ravel()==1) & (err.ravel()<20)
                    if ok.sum()>6:
                        delta = np.median((q-pts)[ok,0], axis=0)
                path.append(path[-1]+3*np.clip(delta,-8,8))
            prev = gray
    n = shot['frames']
    if len(path)!=n:
        raise ValueError('Tracking frame count differs from cut')
    path = np.array(path)
    fix = (smooth(path,4)-path)*.83
    points = np.array(samples or [[0,540,672]])
    t = np.arange(n)
    anchors = np.column_stack([np.interp(t, points[:,0], points[:,k]) for k in (1,2)])
    anchors = smooth(anchors+fix,13)
    anchors = .56*anchors+.44*np.median(anchors,axis=0)
    a,b = shot.get('zoom', [1.10,1.21])
    if first and options.get('opening', True):
        a=b
    scale = np.clip(a+(b-a)*(.5-.5*np.cos(np.pi*t/(n-1))),1,1.45)
    lower = (1-scale[:,None])*[1080,1920]
    shift = smooth(np.clip([540,669]-anchors*scale[:,None],lower,0),5)
    cam = np.column_stack([scale,np.clip(shift+fix*scale[:,None],lower,0)])
    if first and options.get('opening',True):
        cam = zoom_out(cam, factor=options.get('factor',1.55),seconds=options.get('seconds',16/30))
    return cam, anchors


def titles(plan, folder, browser):
    labels = list(dict.fromkeys(g['text'] for s in plan['shots'] for g in s.get('visuals',[]) if g['kind']=='keyword'))
    if not labels:
        return {}
    path = folder/'keywords'
    path.mkdir(exist_ok=True)
    cues = [[5*i,5*i+5,line,[5*i]*len(line.split())] for i,line in enumerate(labels)]
    cfg = dict(language=plan['language'],frames=5*len(labels),faces=[1,2],sizes=[135,180],
               style={'accent':'#fff2bd'}, captions=cues)
    (path/'timeline.json').write_text(json.dumps(cfg),encoding='utf8')
    subprocess.run(['node','engine/mr_type.cjs',browser(),path],check=True)
    ids = json.loads((path/'frames.json').read_text())
    out = {}
    for i,label in enumerate(labels):
        pic = cv.imread(str(path/'strips'/(ids[5*i+4]+'.png')),-1).astype('float32')
        pic[:,:,:3] *= pic[:,:,3:4]/255
        out[label] = pic
    return out


def graphics(frame,mask,layers,sec,labels,style):
    for g in layers:
        if g['kind']=='panel':
            continue
        t = sec-g['from']+.016
        dur = g['to']-g['from']
        if g['kind']=='keyword':
            p = min(ease(t/.32),ease((dur-t)/.3))
            frame = soften(frame,mask,p*.65*style.get('depth',1))
            over(frame,labels[g['text']],0,round(g.get('top',264)+45*(1-p)),mask,p)
        else:
            w = int(g.get('width',425))
            item = image(g['file'],w)
            y = g.get('centerY',max(540,320+len(item)//2))
            pose = motion('R' if g.get('side')=='right' else 'L',t,dur,w,y)
            frame = soften(frame,mask,pose[-1]*style.get('depth',1))
            toss(frame,item,mask,pose)
    return frame


def indicator(frame,step):
    current,total = step
    label = f'{current:02d} / {total:02d}'
    face = cv.FONT_HERSHEY_DUPLEX
    x = (1080-cv.getTextSize(label,face,1.1,2)[0][0])//2
    for stroke,color in [(7,(23,23,23)),(2,(235,249,255))]:
        cv.putText(frame,label,(x,1078),face,1.1,color,stroke,cv.LINE_AA)
    cv.line(frame,(431,1100),(649,1100),(39,39,39),10,cv.LINE_AA)
    cv.line(frame,(431,1100),(431+round(218*current/total),1100),(40,219,255),6,cv.LINE_AA)
