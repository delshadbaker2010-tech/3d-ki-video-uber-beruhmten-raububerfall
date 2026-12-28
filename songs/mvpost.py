"""python3 mvpost.py <artist> [frame ...]: upscale to 1080p, bloom, grade, beat zoom, 3D words, film -> out/<artist>.mp4 (with own beat) and out/<artist>_ohne_ton.mp4"""
import sys,os,re,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from multiprocessing import Pool
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import artists
n_=sys.argv[1];A=artists.AR[n_];BT=60/A['bpm'];FPS=24;N=1440;W,H=1920,1080;P=D+'/out/'+n_+'/';cv2.setNumThreads(1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=np.sqrt(((xx-W/2)/(W*.70))**2+((yy-H/2)/(H*.80))**2);VIG=(1-.38*np.clip(rr-.35,0,1)**1.6)[...,None].astype(np.float32)
COL={'W':((255,250,240),(150,138,122)),'Y':((255,190,40),(150,82,6)),'R':((255,52,48),(130,10,16)),'T':((60,235,190),(8,105,88)),'P':((205,110,255),(82,22,130)),'B':((80,170,255),(14,60,140)),'O':((255,120,30),(140,45,5)),'K':((255,110,190),(140,25,85))}
F=ImageFont.truetype(D+'/fonts/Anton.ttf',300)
def sprite(w,col):
    """one word as an extruded block letter, lit from the top left, with alpha"""
    c,dk=COL[col];x0,y0,x1,y1=F.getbbox(w);pw,ph=x1-x0+150,y1-y0+170;base=Image.new('L',(pw,ph),0);ImageDraw.Draw(base).text((40-x0,36-y0),w,font=F,fill=255);b=np.asarray(base).astype(np.float32)/255
    E=np.zeros((ph,pw,4),np.float32);n=34
    for i in range(n,0,-1):                                          # back to front, darker at the back
        M=np.float32([[1-.0009*i,0,i*1.05],[0,1-.0009*i,i*1.35]]);s=cv2.warpAffine(b,M,(pw,ph))[...,None];k=.55+.45*(1-i/n);E[...,:3]=E[...,:3]*(1-s)+np.array(dk,np.float32)/255*k*s;E[...,3:]=E[...,3:]*(1-s)+s
    g=np.linspace(1.10,.86,ph)[:,None,None];f=np.clip(np.array(c,np.float32)/255*g,0,1);er=cv2.GaussianBlur(b,(0,0),5);hi=np.clip((b-np.roll(np.roll(er,5,0),5,1))*1.3,0,1)[...,None];f=np.clip(f+hi*.35,0,1)
    s=b[...,None];E[...,:3]=E[...,:3]*(1-s)+f*s;E[...,3:]=E[...,3:]*(1-s)+s;return E          # premultiplied RGB
WD=[]                                                                 # (t in, t out, sprite, centre x, y, scale)
for b0,d,txt,col in A['words']:
    ws=txt.split();sp=[sprite(w,col) for w in ws];wd=[s.shape[1]-112 for s in sp];gap=62;tot=sum(wd)+gap*(len(ws)-1);sc=min(.62,1500/tot);x=W/2-tot*sc/2
    for i,(s,w) in enumerate(zip(sp,wd)): t0=(b0+min(.5*i,d*.5*i/len(ws)))*BT;WD.append((t0,min(60,(b0+d)*BT),s,x+w*sc/2,150,sc));x+=(w+gap)*sc
def put(a,s,cx,cy,sc,al,rot):
    h,w=s.shape[:2];M=cv2.getRotationMatrix2D((w/2-18,h/2-20),rot,sc);M[:,2]+=(cx-(w/2-18),cy-(h/2-20));q=[M@np.array([x,y,1.]) for x,y in((0,0),(w,0),(0,h),(w,h))];x0,x1=int(max(0,min(p[0] for p in q))),int(min(W,max(p[0] for p in q)+1));y0,y1=int(max(0,min(p[1] for p in q))),int(min(H,max(p[1] for p in q)+1))
    if x1<=x0 or y1<=y0: return
    M[:,2]-=(x0,y0);o=cv2.warpAffine(s,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if sc<.7 else cv2.INTER_LINEAR)*al;sh=cv2.GaussianBlur(o[...,3],(0,0),16)*.55
    r=a[y0:y1,x0:x1];r*=1-sh[...,None];r*=1-o[...,3:];r+=o[...,2::-1]
def words(a,t):
    for t0,t1,s,cx,cy,sc in WD:
        k=t-t0
        if k<-1e-6 or t>=t1-1e-6: continue
        x=min(1,k/.17);e=1+2.7*(x-1)**3+1.7*(x-1)**2;out=min(1,(t1-t)/.09);p=((t/BT)%1);put(a,s,cx,cy-46*(1-e)-26*(1-out),sc*(.55+.45*e)*(1+.035*np.exp(-p*7)),min(1,k/.07+.25)*out,-7*(1-e))
CUT=[];b=0
for d,s in A['shots']: CUT.append(round(b*BT*FPS));b+=d
KIND=[None]+['whip','zoom','flash','whip','zoom'];KD={c:(['whip','zoom','whip','flash'][i%4]) for i,c in enumerate(CUT) if i}
def zoom(im,s,dx=0,rot=0): M=cv2.getRotationMatrix2D((W/2,H/2),rot,s);M[0,2]+=dx;return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def frame(i):
    a=cv2.imread(P+'frames/%05d.jpg'%i);a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)/255;a=np.clip(a+.6*(a-cv2.GaussianBlur(a,(0,0),1.4)),0,1)
    s=cv2.resize(a,(W//4,H//4),interpolation=cv2.INTER_AREA);l=s.max(2,keepdims=True);g=s*np.clip((l-.66)/.34,0,1);g=.5*cv2.GaussianBlur(g,(0,0),6)+.45*cv2.GaussianBlur(g,(0,0),22);a=1-(1-a)*(1-np.clip(cv2.resize(g,(W,H)),0,1)*.7)
    a=np.power(a,.88);a=a*a*(3-2*a)*.45+a*.55;y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=y+(a-y)*1.18;a*=VIG
    for c,k in KD.items():
        d=i-c
        if k=='whip' and -3<=d<3:
            v=((d+4)/3)**2 if d<0 else ((3-d)/3)**2;L=int(300*v)|1;a=cv2.blur(zoom(a,1+.05*v,(-1 if d<0 else 1)*170*v),(L,1)) if L>3 else a
        elif k=='zoom' and -4<=d<3: v=((d+5)/4)**2 if d<0 else ((3-d)/3)**2;a=sum(zoom(a,1+(.30 if d<0 else .16)*v*j/5) for j in range(6))/6
        elif k=='flash' and 0<=d<4: v=(1-d/4)**2;a=a+(1-a)*.8*v;a=zoom(a,1+.07*v)
    g=np.random.default_rng(i).standard_normal((H//2,W//2,1)).astype(np.float32);a=np.clip(a+cv2.resize(g,(W,H))[...,None]*.011*(1-.6*y),0,1).astype(np.float32);words(a,i/FPS)
    return (np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes()
if __name__=='__main__':
    if len(sys.argv)>2:
        ims=[np.frombuffer(frame(int(k)),np.uint8).reshape(H,W,3) for k in sys.argv[2:]];ims+=[ims[-1]*0]*(-len(ims)%2);cv2.imwrite(P+'post.jpg',cv2.resize(np.vstack([np.hstack(ims[j:j+2]) for j in range(0,len(ims),2)]),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA));sys.exit()
    r=subprocess.run(['ffmpeg','-hide_banner','-i',P+'mix.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14-float(re.findall(r'I:\s+(-[\d.]+) LUFS',r)[-1])
    o=D+'/out/%s.mp4'%n_;p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','%dx%d'%(W,H),'-r','24','-i','-','-i',P+'mix.wav','-c:v','libx264','-preset','medium','-crf','19','-maxrate','12M','-bufsize','20M','-pix_fmt','yuv420p','-af','volume=%.2fdB,alimiter=limit=.85:level=0'%g,'-ar','48000','-c:a','aac','-b:a','192k','-t','60','-movflags','+faststart',o],stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for f in pool.imap(frame,range(N),chunksize=4): p.stdin.write(f)
    p.stdin.close();sys.exit(p.wait())
