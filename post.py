"""post: upscale, bloom, colour grade, grain, camera-style transitions, captions -> final mp4"""
import sys,os,subprocess,numpy as np,cv2
from multiprocessing import Pool
from audio_cuts import CUTS,END
FPS=24;W,H=1080,1920;N=round(END*FPS);OUT=os.environ.get('OUT','antwerp_heist_v2.mp4')
cv2.setNumThreads(1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=np.sqrt(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.68))**2);VIG=(1-float(os.environ.get('VIG','.42'))*np.clip(rr-.35,0,1)**1.6)[...,None].astype(np.float32)
CF=[(round(a*FPS),k) for a,_,k in CUTS[1:]]
import json
FXJ=json.load(open('fx.json')) if os.path.exists('fx.json') else {}
def zoom(im,s,rot=0,dx=0,dy=0):
    M=cv2.getRotationMatrix2D((W/2,H/2),rot,s);M[:,2]+=(dx,dy);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def frame(i):
    a=cv2.imread('frames/%05d.jpg'%i)
    a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4);a=a.astype(np.float32)/255
    a=np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),1.6)),0,1)
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);b=s*np.clip((l-.62)/.38,0,1)
    b=.6*cv2.GaussianBlur(b,(0,0),7)+.5*cv2.GaussianBlur(b,(0,0),24);a=1-(1-a)*(1-np.clip(cv2.resize(b,(W,H)),0,1)*.75)
    a=np.power(a,.84);a=a*a*(3-2*a)*.42+a*.58                                      # lift + soft S-curve
    y=a@np.array([.114,.587,.299],np.float32);y=y[...,None];a=y+(a-y)*1.20
    sh=np.clip(1-y*2.2,0,1);hi=np.clip(y*1.6-.6,0,1);a=a+sh*np.array([.022,.008,-.006],np.float32)+hi*np.array([-.022,.004,.022],np.float32)  # teal/orange (BGR)
    a*=VIG
    for c,k in CF:
        d=i-c                                            # <0 before the cut, >=0 after
        if k=='whip' and -4<=d<4:
            v=((d+5)/4)**2 if d<0 else ((4-d)/4)**2;L=int(260*v)|1
            if L>3: a=cv2.blur(zoom(a,1+.05*v,0,(-1 if d<0 else 1)*150*v,0),(L,1))
        elif k=='zoom' and -5<=d<4:
            v=((d+6)/5)**2 if d<0 else ((4-d)/4)**2;z=[zoom(a,1+(.30 if d<0 else .16)*v*j/5) for j in range(6)];a=sum(z)/6
        elif k=='flash' and 0<=d<5: v=(1-d/5)**2;a=a+(1-a)*.85*v;a=zoom(a,1+.07*v)
        elif k=='black' and -6<=d<6: v=((-d-1)/6) if d<0 else (d+.5)/6;a=a*max(0,min(1,v))**1.2
    for t0,z,d in FXJ.get('punch',()):                    # comedy punch-in with a little shake
        k=i/FPS-t0
        if 0<=k<d: v=min(1,k/.07)*min(1,(d-k)/.10);j=np.exp(-k*9);a=zoom(a,1+(z-1)*v+.02*j,1.6*np.sin(k*70)*j,16*np.sin(k*83)*j,12*np.cos(k*71)*j)
    for t0,t1 in FXJ.get('bw',()):
        if t0<=i/FPS<t1: l=a@np.array([.114,.587,.299],np.float32);a=np.repeat(l[...,None],3,2)*np.array([.90,.98,1.04],np.float32)
    for t0,t1 in FXJ.get('rewind',()):                    # tape rewind: tearing lines
        if t0<=i/FPS<t1:
            r=np.random.default_rng(i)
            for _ in range(5): y0=int(r.integers(0,H-90));h=int(r.integers(12,80));a[y0:y0+h]=np.roll(a[y0:y0+h],int(r.integers(-160,160)),1)*1.15+.05
            a[...,2]=np.roll(a[...,2],10,1)
    g=np.random.default_rng(i).standard_normal((H//2,W//2,1)).astype(np.float32);g=cv2.resize(g,(W,H))[...,None];a=a+g*.016*(1-.6*y)
    if i==N-1: a*=0
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
def level():
    """one fixed gain to -14 LUFS plus a limiter: keeps the quiet moments quiet (loudnorm's automatic mode lifts them)"""
    import re
    r=subprocess.run(['ffmpeg','-hide_banner','-i','mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return 'volume=%.2fdB,alimiter=limit=.82:level=0:attack=2:release=60'%(-14-float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1]))
if __name__=='__main__':
    if len(sys.argv)>1:
        ims=[np.frombuffer(frame(int(k)),np.uint8).reshape(H,W,3) for k in sys.argv[1:]];cv2.imwrite('prev/post.jpg',cv2.resize(np.hstack(ims),None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA));sys.exit()
    AF=level();p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r',str(FPS),'-i','-','-i','mix.wav','-vf','ass=subs.ass,format=yuv420p','-c:v','libx264','-preset','medium','-crf','20','-maxrate','9M','-bufsize','16M','-af',AF,'-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(4) as P:
        for f in P.imap(frame,range(N),chunksize=2): p.stdin.write(f)
    p.stdin.close();sys.exit(p.wait())
