"""Screen-space type, shot-local matting and independent graphic motion."""
import av, cv2 as cv,numpy as np,onnxruntime as ort,math,json
from functools import lru_cache
from pathlib import Path
from projects import location
W,H=1080,1920
cv.setNumThreads(2)
def clip(x):return min(1,max(0,x))
def ease(x):return .5-.5*math.cos(math.pi*clip(x))
@lru_cache(8)
def image(name,width=0):
    p=(location('asset')/name).resolve()
    if not p.is_relative_to(location('asset').resolve()):raise ValueError('Outside asset')
    im=cv.imdecode(np.fromfile(p,dtype=np.uint8),cv.IMREAD_UNCHANGED)
    if im is None or im.ndim!=3:raise ValueError('Use RGB or RGBA image '+name)
    if not width:return im[:,:,:3].copy()
    if im.shape[2]!=4:raise ValueError('Use transparent PNG '+name)
    raw=im.astype(np.float32)
    raw[:,:,:3]*=raw[:,:,3:4]/255
    return cv.resize(raw,(width,round(len(im)*width/im.shape[1])),interpolation=cv.INTER_AREA)
def over(frame,pic,x,y,mask=None,amount=1):
    h,w=pic.shape[:2]
    a,b=max(0,x),min(W,x+w);c,d=max(0,y),min(H,y+h)
    if a>=b or c>=d:return
    img=pic[c-y:d-y,a-x:b-x];roi=frame[c:d,a:b]
    if mask is not None:amount=amount*(1-mask[c:d,a:b,None])
    roi[:]=np.clip(roi*(1-amount*img[:,:,3:4]/255)+amount*img[:,:,:3],0,255)
@lru_cache(10)
def ink(path):
    im=cv.imdecode(np.fromfile(path,dtype=np.uint8),-1)
    if im is None:raise ValueError('Missing caption')
    x,y,w,h=cv.boundingRect((im[:,:,3]>96).astype('uint8'))
    if x<36 or x+w>1044 or y<1 or y+h>=339:raise ValueError('Caption clipped. Split the cue.')
    return im[:,:,:3].copy(),im[:,:,3].astype('float32')/255
def eye(model,im):
    det=model.detect(cv.resize(im,(360,640)))[1]
    if det is None:return None
    box=max(det,key=lambda b:b[2])
    return np.array([(box[4]+box[6])*1.5,(box[5]+box[7])*1.5])
def matte(net,im,states,start):
    x=cv.cvtColor(im,cv.COLOR_BGR2RGB).transpose(2,0,1)[None].astype('float32')/255
    for _ in range(3 if start else 1):
        p=dict(zip(['src','r1i','r2i','r3i','r4i','downsample_ratio'],[x,*states,np.array([.25],np.float32)]))
        a,*states=net.run(['pha','r1o','r2o','r3o','r4o'],p)
    return np.clip((a[0,0]-.035)*1.078,0,1),states
def composite(job,plan,d,profile=None):
    if profile:
        from ready import browser
        labels=profile.titles(plan,d,browser)
        camera=[]
    style=plan['style']
    keys=json.loads((d/'frames.json').read_text())
    face=cv.FaceDetectorYN_create('models/yunet.onnx','',(360,640),.58)
    opts=ort.SessionOptions();opts.intra_op_num_threads=2
    net=ort.InferenceSession('models/rvm.onnx',opts,providers=['CPUExecutionProvider'])
    checks=[];samples=[]
    with av.open(str(d/'picture.mp4'),'w') as out:
        stream=out.add_stream('libx264',rate=30)
        ctx=stream.codec_context;ctx.width=W;ctx.height=H;ctx.pix_fmt='yuv420p';ctx.thread_count=3
        ctx.options={'crf':'15','preset':'veryfast','x264-params':'colorprim=bt709:transfer=bt709:colormatrix=bt709:rc-lookahead=5'}
        if profile:ctx.options={**ctx.options,'maxrate':'10500k','bufsize':'15000k','g':'45'}
        for i,s in enumerate(plan['shots']):
            states=[np.zeros((1,1,1,1),np.float32)]*4;target=None;active=False
            print('Shot',i+1,flush=True)
            if profile and not s.get("outro"):
                cam,anchors=profile.track(d/f"base{i}.mp4",s,face,checks,i==0,style)
                camera.extend(cam.tolist())
            with av.open(str(d/f'base{i}.mp4')) as inp:
                inp.streams.video[0].codec_context.thread_count=2
                for j,raw in enumerate(inp.decode(video=0)):
                    f=s['dest']+j
                    frame=raw.to_ndarray(format='bgr24',src_colorspace='ITU709')
                    if not s.get('outro'):
                        if profile:
                            z,x,y=cam[j]
                            center=anchors[j]
                        else:
                            if j%6==0:
                                point=eye(face,frame)
                                if point is not None:
                                    target=point if target is None else target*.68+point*.32
                                checks.append([f,point.tolist() if point is not None else None])
                            center=target if target is not None else np.array([540,672])
                            a,b=s.get('zoom',[1.04,1.12] if i%2==0 else [1.12,1.04])
                            z=max(1,min(1.45,a+(b-a)*ease(j/max(1,s['frames']-1))))
                            x=np.clip(540-center[0]*z,W*(1-z),0)
                            y=np.clip(672-center[1]*z,H*(1-z),0)
                        sec=j/30
                        def progress(g):
                            return min(ease((sec-g['from']+.033)/.60),ease((g['to']-sec-.032)/.46))
                        layers=[g for g in s.get('visuals',[]) if g['from']<=sec<g['to']]
                        panel=next((g for g in layers if g['kind']=='panel'),None)
                        u=progress(panel) if panel else 0
                        # Only slide as far as the current headroom permits.
                        panelH=int(min(760,max(360,center[1]*z+y+386-251)))
                        M=np.float32([[z,0,x],[0,z,y+386*u]])
                        fg=cv.warpAffine(frame,M,(W,H),borderMode=cv.BORDER_REPLICATE)
                        if profile:
                            original=frame
                            frame=fg
                            if any(g['kind']!='panel' for g in layers):
                                mask,states=matte(net,original,states,not active)
                                active=True
                                mask=cv.warpAffine(mask,M,(W,H),borderMode=cv.BORDER_REPLICATE)
                                mask=cv.GaussianBlur(cv.dilate(mask,np.ones((3,3),np.uint8)),(5,5),.95)
                                frame=profile.graphics(fg,mask,layers,sec,labels,style)
                            elif active:
                                states=[np.zeros((1,1,1,1),np.float32)]*4
                                active=False
                        else:
                            mask,states=matte(net,frame,states,j==0)
                            mask=cv.warpAffine(mask,M,(W,H),borderMode=cv.BORDER_REPLICATE)
                            soft=cv.resize(cv.GaussianBlur(cv.resize(fg,(432,768)),(7,7),1.27),(W,H))
                            blend=(1-mask)*clip(float(style.get('depth',1)))
                            frame=cv.blendLinear(fg,cv.convertScaleAbs(soft,alpha=.93,beta=3),1-blend,blend)
                            for g in layers:
                                if g['kind']!='prop':continue
                                p=progress(g);w=int(g.get('width',400))
                                if not 40<=w<=850:raise ValueError('Bad prop width')
                                item=image(g['file'],w)
                                right=g.get('side')=='right'
                                xx=(W-w-56 if right else 56)+(1-p)*(w+90)*(1 if right else -1)
                                yy=round(295+12*math.sin(sec*2))
                                if p<.95:item=cv.blur(item,(int((1-p)*31)|1,1))
                                over(frame,item,round(xx),yy,mask,min(1,p*4))
                        h=round(panelH*u)
                        if h:
                            photo=image(panel['file'])
                            ratio=max(W/photo.shape[1],panelH/len(photo))*(1+.05*(sec-panel['from'])/(panel['to']-panel['from']))
                            mat=np.float32([[ratio,0,(W-photo.shape[1]*ratio)/2],[0,ratio,h-(panelH+len(photo)*ratio)/2]])
                            frame[:h]=cv.warpAffine(photo,mat,(W,h),borderMode=cv.BORDER_REPLICATE)
                            frame[max(0,h-5):h]=(209,235,255)
                        fade=np.clip((np.arange(H,dtype='float32')-852-160*u)/(1068-160*u),0,1)
                        fall=1-clip(float(style.get('gradient',.9)))*(fade**2*(3-2*fade))**.76
                        frame=cv.multiply(frame,np.broadcast_to(fall[:,None,None],frame.shape),dtype=cv.CV_8U)
                        for side in ('left','right'):
                            name=job.get('logos',{}).get(side)
                            if name:
                                w=int(style.get('logoWidth',200));inset=int(style.get('inset',72))
                                logo=image(name,w)
                                if len(logo)>w*.65:logo=image(name,max(1,round(w*w*.65/len(logo))))
                                over(frame,logo,inset if side=='left' else W-inset-logo.shape[1],int(style.get('logoTop',196)))
                        if profile and s.get('step') and not panel:
                            profile.indicator(frame,s['step'])
                        if keys[f] and style.get('captions',True):
                            rgb,alpha=ink(d/'strips'/(keys[f]+'.png'))
                            top=int(s.get('captionY',1320)+96*u)-170
                            if not 0<=top<=H-340:raise ValueError('Caption placement')
                            frame[top:top+340]=cv.blendLinear(rgb,frame[top:top+340],alpha,1-alpha)
                    if j==s['frames']//2:samples.append(cv.resize(frame,(216,384),interpolation=cv.INTER_AREA))
                    pic=av.VideoFrame.from_ndarray(frame,format='bgr24').reformat(format='yuv420p',dst_colorspace='ITU709')
                    pic.pts=f
                    for packet in stream.encode(pic):out.mux(packet)
                if j+1!=s['frames']:raise ValueError('Source shorter than requested trim')
        for packet in stream.encode():out.mux(packet)
    if profile:(d/'camera.json').write_text(json.dumps(camera))
    (d/'eyes.json').write_text(json.dumps(checks))
    cv.imencode('.jpg',np.hstack(samples[:8]))[1].tofile(d/'frames.jpg')
