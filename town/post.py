"""python3 post.py <story> [frame ...]: 1080x1920, colour, word-by-word captions -> out/<story>.mp4"""
import sys,os,json,re,subprocess,importlib,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);n=sys.argv[1];O=D+'/out/'+n+'/';J=json.load(open(O+'time.json'));N=J['frames'];W,H=1080,1920;cv2.setNumThreads(1);import render
ST=importlib.import_module(n);CINE=getattr(ST,'CINE',0)
if CINE: F=ImageFont.truetype(D+'/fonts/Montserrat.ttf',104);F.set_variation_by_axes([800])
else: F=ImageFont.truetype(D+'/fonts/Fredoka.ttf',118);F.set_variation_by_axes([700,100] if F.get_variation_axes()[0]['name'] in(b'Weight','Weight') else [100,700])
CC=dict(dict(K=(255,255,255),G=(255,214,70),R=(190,225,255),C=(255,150,60),M=(255,170,205),T=(190,255,170),H=(150,200,255),O=(255,190,120),S=(255,170,205)),**getattr(ST,'COL',{}))
EM=getattr(ST,'EMO',{});LOUD=('angry','shout');NEW=getattr(ST,'NEW',0)
if NEW: CC={k:(202,255,20) for k in [*CC,*(l['who'] for l in J['lines'])]};CC.update(getattr(ST,'COL',{}))
if CINE: CC={k:(255,255,255) for k in CC}
def sprite(w,c):
    x0,y0,x1,y1=F.getbbox(w,stroke_width=13);p=30;im=Image.new('L',(x1-x0+2*p,190+2*p),0);d=ImageDraw.Draw(im);d.text((p-x0,p+8),w,font=F,fill=255,stroke_width=13);o=np.asarray(im,np.float32)/255;im=Image.new('L',im.size,0);ImageDraw.Draw(im).text((p-x0,p+8),w,font=F,fill=255);f=np.asarray(im,np.float32)[...,None]/255
    sh=cv2.GaussianBlur(np.roll(o,9,0),(0,0),7)*.6;a=np.maximum(o,sh)[...,None];g=np.linspace(1.04,.90,f.shape[0])[:,None,None];rgb=np.clip(np.array(c,np.float32)/255*g,0,1)*f+np.array((.05,.035,.05),np.float32)*(1-f);return np.dstack([rgb[...,::-1]*o[...,None]+0*(1-o[...,None]),a[...,0]])
WD=[]
for l in J['lines']:
    w=l['w'];g=[];i=0;e_=EM.get(l['i'],'plain');zz=1.16 if e_ in LOUD else 1.
    if l['i']==0 and l['text'].startswith(('In this town','In this world')):                 # the three words build up big and yellow
        hk=[0,max(w[1][1],.30),max(w[2][1],.52),w[3][1]]
        for j in range(3): WD.append((hk[j]-.04 if j else 0,hk[j+1]-.04,sprite(' '.join(a for a,_ in w[:j+1]).upper().strip(',.!'),(255,205,60) if CINE else (202,255,20) if NEW else (255,226,30)),1.28,2))
        i=3
    while i<len(w):                                          # very short words are shown together with the next one
        k=i+1
        while k<len(w) and w[k][1]-w[i][1]<(.09 if NEW else .17) and k-i<3 and len(' '.join(a for a,_ in w[i:k+1]))<15 and not re.search('[.!?,]$',w[k-1][0]): k+=1
        g.append((w[i][1],' '.join(a for a,_ in w[i:k])));i=k
    for a,(t,x) in enumerate(g): e=g[a+1][0] if a+1<len(g) else l['t1']+.12;WD.append((t-.04,e-.04,sprite(re.sub('[.,]$','',x).upper() if e_ in LOUD else re.sub('[.,]$','',x),(255,84,60) if e_ in LOUD and l['who']=='K' and not NEW else CC[l['who']]),zz,1 if e_ in LOUD else 0))
FLY=dict(grav='w',gta='a',power='c',forget='b',six='a',house='c',future='b',truth='a',black='c',window='n',secret='b',thought='a',invis='c',task='b',name='a',deed='c',dream='b').get(n,'a')
OFF=16;K0=round(J['lines'][0]['w'][3][1]*24)-1;NF=44
if NEW: OFF=K0=0
#                # every video starts with a flight over the town: OFF extra pictures, then until the fourth word
VG=np.float32(1-.34*np.clip(np.hypot(*np.meshgrid(np.linspace(-.85,.85,W),np.linspace(-1,1,H)))-.45,0,1)**1.6)[...,None]
PART=getattr(ST,'PART','');EXT=48 if PART else 0                            # a story that goes on ends with a dark still picture and e.g. PART 2?
if PART:
    F0=F;F=ImageFont.truetype(D+'/fonts/Montserrat.ttf',150);F.set_variation_by_axes([900]);PS=sprite(PART,(255,205,60));F=F0
def frame(f):
    if f>=N+OFF: return end_(f-N-OFF)
    i=f-OFF;fly=i<K0;q=(NF-1)*f/(OFF+K0-1)
    a=cv2.imread(D+'/out/fly/%s/%05d.jpg'%(FLY,round(q)) if fly else O+'frames/%05d.jpg'%i);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255;a=np.clip(a+.55*(a-cv2.GaussianBlur(a,(0,0),1.5)),0,1)
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);b=cv2.GaussianBlur(s*np.clip((l-.80)/.2,0,1),(0,0),9);a=1-(1-a)*(1-np.clip(cv2.resize(b,(W,H)),0,1)*.22)
    a=a*a*(3-2*a)*.38+a*.62;y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=np.clip(y+(a-y)*(1.12 if NEW else 1.24),0,1)
    if CINE:                                                               # film look: deeper shadows, golden glow, cold darks, dark corners
        y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=a+(1-y)**3*np.array([.022,.004,-.012],np.float32)+y**2*np.array([-.030,.0,.020],np.float32);a=np.clip((a-.5)*1.10+.495,0,1);b=cv2.GaussianBlur(cv2.resize(a,(W//8,H//8),interpolation=cv2.INTER_AREA)**3,(0,0),14);a=1-(1-a)*(1-.20*np.clip(cv2.resize(b,(W,H)),0,1));a=(a*VG).astype(np.float32)
    for c,kind,sg in CT:                                                    # moving cuts
        d=i-c
        if not -2<=d<=2: continue
        if kind=='punch':
            if d>=0: z=1+.05*(1-d/3);M=cv2.getRotationMatrix2D((W/2,H*.42),0,z);a=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        else:
            v={-2:.35,-1:.9,0:1.,1:.55,2:.2}[d]
            if kind=='zoom':
                q=a*0
                for j in range(7): M=cv2.getRotationMatrix2D((W/2,H*.42),0,1+.22*v*j/6+(.10*v if d>=0 else 0));q+=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT)/7
                a=q
            else:
                n_=int(190*v)|1;ho=kind=='whip';a=cv2.blur(a,(n_,1) if ho else (1,n_));sh=sg*{-2:-40,-1:-190,0:210,1:80,2:22}[d];M=np.float32([[1,0,sh if ho else 0],[0,1,0 if ho else sh]]);a=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT)
        break
    t=i/24
    for t0,t1,s,zz,jt in WD:
        if t0<=t+1e-6<t1:
            x=min(1,(t-t0)/.10+.25);z=min(zz,1000/s.shape[1])*(.82+.18*(1+2.2*(x-1)**3+1.2*(x-1)**2));o=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);h,w=o.shape[:2];w=min(w,W);o=o[:,:w];y0=int(capy(t0,t1)-h/2+jt*4*np.sin(i*2.7));x0=int(np.clip((W-w)//2+jt*5*np.sin(i*3.9),0,W-w));r=a[y0:y0+h,x0:x0+w];r*=1-o[...,3:];r+=o[...,:3]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
def end_(j):
    u=j/EXT;a=np.frombuffer(frame(N+OFF-1),np.uint8).reshape(H,W,3).astype(np.float32)/255;d=min(1,(j+1)/4);y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=(a+(y-a)*.55*d)*(1-.58*d);M=cv2.getRotationMatrix2D((W/2,H*.42),0,1+.07*u);a=cv2.warpAffine(a,M,(W,H),borderMode=cv2.BORDER_REFLECT)
    k=j-4
    if k>=0:                                                                # the words slam in, shake and then breathe
        z=1.35*(1+.6*max(0,1-k/4)**2)*(1+.025*np.sin(k*.35));o=cv2.resize(PS,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR);h,w=o.shape[:2];c=max(0,(w-W)//2);o=o[:,c:c+W];w=o.shape[1];sh=14*np.exp(-k/4);y0=int(H*.40-h/2+sh*np.sin(k*2.9));x0=int(np.clip((W-w)//2+sh*np.sin(k*3.7),0,W-w));r=a[y0:y0+h,x0:x0+w];r*=1-o[...,3:];r+=o[...,:3]
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
Q=importlib.import_module(n+'_shots');import glob,random
CT=[]
for c in sorted((json.load(open(f)) for f in glob.glob(O+'cut_*.json')),key=lambda c:c['a']):
    r=random.Random(c['a']);e=EM.get(c['line'],'plain')
    if c['a']>0: CT.append((c['a'],'punch' if e in('sad','cry','warm','low','sigh') else r.choice(('whip','whip','tilt','zoom','punch')),r.choice((-1,1))))
    if c['cut'] and c['emo'] not in('sad','cry','warm','low'): CT.append((c['cut'],'punch',1))
CY=getattr(Q,'CAPY',{});CA=sorted((c['a'],c['shot']) for c in (dict(json.load(open(f)),shot=os.path.basename(f)[4:-5]) for f in glob.glob(O+'cut_*.json')))
def capy(t0,t1):                                                             # words move up or down in shots with a sign to read
    m=(t0+t1)*12;return CY.get(([b for a,b in CA if a<=m] or [''])[-1],1350 if CINE else 1430 if NEW else 1300)
if not NEW: CT.append((K0,'zoom',1))
def wind():
    """sound of the flight: wind that rises, gulls, then a soft boom when we land next to Captain"""
    import soundfile as sf;from scipy.signal import butter,sosfilt
    x,sr=sf.read(O+'mix.wav')
    if EXT:                                                                 # the music stops, a deep boom under the words, then it rings out
        m=int(EXT/24*sr);e=np.zeros((m,2));t=np.arange(m)/sr;r=np.random.RandomState(4);L=int(.25*sr);k=int(1.6*sr);ir=r.randn(k,2)*np.exp(-np.arange(k)/sr*3.4)[:,None]
        for c in(0,1):
            w=np.fft.irfft(np.fft.rfft(x[-L:,c],L+k)*np.fft.rfft(ir[:,c],L+k))[L:L+m];w=sosfilt(butter(2,2600,'low',fs=sr,output='sos'),w);e[:len(w),c]+=w/max(1e-6,np.abs(w).max())*.16
        s0=int(4/24*sr);q=t[:m-s0];p=2*np.pi*(38*q+9*(1-np.exp(-q*9)));b=np.tanh(1.8*np.sin(p)*np.exp(-q*2.1))*.55+.20*np.sin(3*p)*np.exp(-q*7);h_=sosfilt(butter(2,[180,3200],'band',fs=sr,output='sos'),r.randn(len(q)))*np.exp(-q*11)*.45;e[s0:]+=(b+h_)[:,None];e*=np.minimum(1,(m/sr-t)/.25)[:,None];x=np.vstack([x,e])
    if NEW: return sf.write(O+'mixf.wav',x,sr)
    T=(OFF+K0)/24;m=int(T*sr);t=np.arange(m)/sr;r=np.random.RandomState(3);w=np.zeros((m+sr,2))
    for c in(0,1):
        z=r.randn(m);lo=sosfilt(butter(2,[250,900],'band',fs=sr,output='sos'),z);hi=sosfilt(butter(2,[1500,5200],'band',fs=sr,output='sos'),z);u=t/T;w[:m,c]+=(lo*.30*(1-u)+hi*.34*u**2.2)*np.minimum(1,t/.08)*np.minimum(1,(T-t)/.05)
    for a,f in((.10,1150),(.30,1320)):
        k=int(.17*sr);q=np.arange(k)/sr;p=2*np.pi*np.cumsum(f*(1.25-1.9*(q/.17)*.35+.03*np.sin(q*170)))/sr;g=(np.sin(p)+.45*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*q/.17)**.7*.055;s0=int(a*sr);w[s0:s0+k]+=g[:,None]*np.array([.9,.5] if f<1200 else [.4,.9])
    q=np.arange(int(.55*sr))/sr;w[m-int(.02*sr):m-int(.02*sr)+len(q)]+=(np.sin(2*np.pi*(46*q+9*(1-np.exp(-q*22))))*np.exp(-q*8)*.42)[:,None]
    y=np.concatenate([np.zeros((int(OFF/24*sr),2)),x]);y[:len(w)]+=w*.55;sf.write(O+'mixf.wav',np.tanh(y*1.05)/1.05,sr)
if __name__=='__main__':
    if len(sys.argv)>2: cv2.imwrite(O+'post.jpg',cv2.resize(np.hstack([np.frombuffer(frame(int(k)+OFF),np.uint8).reshape(H,W,3) for k in sys.argv[2:]]),None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA));sys.exit()
    r=subprocess.run(['ffmpeg','-hide_banner','-i',O+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14-float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1])
    wind()
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',O+'mixf.wav','-c:v','libx264','-preset','medium','-crf','20','-maxrate','8M','-bufsize','16M','-pix_fmt','yuv420p','-af','volume=%.2fdB,alimiter=limit=0.80:level=0,aresample=48000'%g,'-c:a','aac','-b:a','192k','-movflags','+faststart','-t','%.4f'%((N+OFF+EXT)/24),D+'/out/%s.mp4'%n],stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for f in pool.imap(frame,range(N+OFF+EXT),chunksize=4): p.stdin.write(f)
    p.stdin.close();sys.exit(p.wait())
