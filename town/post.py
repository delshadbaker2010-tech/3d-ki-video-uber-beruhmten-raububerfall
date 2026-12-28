"""python3 post.py <story> [frame ...]: 1080x1920, colour, word-by-word captions -> out/<story>.mp4"""
import sys,os,json,re,subprocess,importlib,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);n=sys.argv[1];O=D+'/out/'+n+'/';J=json.load(open(O+'time.json'));N=J['frames'];W,H=1080,1920;cv2.setNumThreads(1);import render
ST=importlib.import_module(n);F=ImageFont.truetype(D+'/fonts/Fredoka.ttf',118);F.set_variation_by_axes([700,100] if F.get_variation_axes()[0]['name'] in(b'Weight','Weight') else [100,700])
CC=dict(dict(K=(255,255,255),G=(255,214,70),R=(190,225,255),C=(255,150,60)),**getattr(ST,'COL',{}))
def sprite(w,c):
    x0,y0,x1,y1=F.getbbox(w,stroke_width=13);p=30;im=Image.new('L',(x1-x0+2*p,190+2*p),0);d=ImageDraw.Draw(im);d.text((p-x0,p+8),w,font=F,fill=255,stroke_width=13);o=np.asarray(im,np.float32)/255;im=Image.new('L',im.size,0);ImageDraw.Draw(im).text((p-x0,p+8),w,font=F,fill=255);f=np.asarray(im,np.float32)[...,None]/255
    sh=cv2.GaussianBlur(np.roll(o,9,0),(0,0),7)*.6;a=np.maximum(o,sh)[...,None];g=np.linspace(1.04,.90,f.shape[0])[:,None,None];rgb=np.clip(np.array(c,np.float32)/255*g,0,1)*f+np.array((.05,.035,.05),np.float32)*(1-f);return np.dstack([rgb[...,::-1]*o[...,None]+0*(1-o[...,None]),a[...,0]])
WD=[]
for l in J['lines']:
    w=l['w'];g=[];i=0
    while i<len(w):                                          # very short words are shown together with the next one
        k=i+1
        while k<len(w) and w[k][1]-w[i][1]<.17 and k-i<3 and len(' '.join(a for a,_ in w[i:k+1]))<15 and not re.search('[.!?,]$',w[k-1][0]): k+=1
        g.append((w[i][1],' '.join(a for a,_ in w[i:k])));i=k
    for a,(t,x) in enumerate(g): e=g[a+1][0] if a+1<len(g) else l['t1']+.12;WD.append((t-.04,e-.04,sprite(re.sub('[.,]$','',x),CC[l['who']])))
CUT={}
def frame(i):
    a=cv2.imread(O+'frames/%05d.jpg'%i);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255;a=np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),1.5)),0,1)
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);b=cv2.GaussianBlur(s*np.clip((l-.80)/.2,0,1),(0,0),9);a=1-(1-a)*(1-np.clip(cv2.resize(b,(W,H)),0,1)*.22)
    a=a*a*(3-2*a)*.38+a*.62;y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=np.clip(y+(a-y)*1.24,0,1)
    k=min((i-c for c in CUTS if i>=c),default=9)
    if 0<k<=3 and i>5: z=1+.022*(1-k/4);M=cv2.getRotationMatrix2D((W/2,H/2),0,z);a=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    t=i/24
    for t0,t1,s in WD:
        if t0<=t+1e-6<t1:
            x=min(1,(t-t0)/.10+.25);z=min(1.,1000/s.shape[1])*(.82+.18*(1+2.2*(x-1)**3+1.2*(x-1)**2));o=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);h,w=o.shape[:2];w=min(w,W);o=o[:,:w];y0=int(1290-h/2);x0=(W-w)//2;r=a[y0:y0+h,x0:x0+w];r*=1-o[...,3:];r+=o[...,:3]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
Q=importlib.import_module(n+'_shots');CUTS=[a for _,a,_ in render.plan(n,Q)]
if __name__=='__main__':
    if len(sys.argv)>2: cv2.imwrite(O+'post.jpg',cv2.resize(np.hstack([np.frombuffer(frame(int(k)),np.uint8).reshape(H,W,3) for k in sys.argv[2:]]),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA));sys.exit()
    r=subprocess.run(['ffmpeg','-hide_banner','-i',O+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14-float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1])
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',O+'mix.wav','-c:v','libx264','-preset','medium','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p','-af','volume=%.2fdB,alimiter=limit=0.80:level=0,aresample=48000'%g,'-c:a','aac','-b:a','192k','-movflags','+faststart','-t','%.4f'%(N/24),D+'/out/%s.mp4'%n],stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for f in pool.imap(frame,range(N),chunksize=4): p.stdin.write(f)
    p.stdin.close();sys.exit(p.wait())
