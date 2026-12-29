"""python3 profil.py : TikTok profile picture with Captain and his duck -> out/BaboToons_Profilbild.png (1080x1080, safe for the round crop)"""
import os,sys,math,numpy as np,cv2;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);R=D+'/out/profil_raw.png'
N=1080;SPP=int(os.environ.get('SPP',48));RES=int(os.environ.get('RES',1080))
if '-c' not in sys.argv:
    import bpy,town as W,memes
    S=W.setup(RES,RES,SPP);W.tone((.45,.62,1),.48,(.9,.80,.75));W.sun(rot=(.95,.35,-.75),e=3.3,col=(1,.90,.76));W.light((1.8,1.4,2.6),(0,0,1.6),60,1.,(1,.85,.55))
    h=W.captain((0,0,0),.12);h.pose((.30,2.55),(.25,.30),head=(-.02,.09,.02));h.face('joy',float(os.environ.get('TALK',.0)),1,'open');h.mo.scale=(1.45,1,1.05);h.look(-.1,0)
    memes.duck((.47,-.10,.86),-.35,1.3)
    W.C(((.0,-5.0,1.46),(.02,0,1.30)),((.0,-5.0,1.46),(.02,0,1.30)),0,116,shake=0)
    S.render.film_transparent=True;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.filepath=R;bpy.ops.render.render(write_still=True)
im=cv2.resize(cv2.imread(R,-1),(N,N),interpolation=cv2.INTER_AREA if RES>N else cv2.INTER_LANCZOS4).astype(np.float32)/255;f,a=im[...,:3],im[...,3]
f=f/np.maximum(a,1e-3)[...,None];f=np.clip(f,0,1);f=f*f*(3-2*f)*.35+f*.65;y=(f@np.array([.114,.587,.299],np.float32))[...,None];f=np.clip(y+(f-y)*1.22,0,1)
Y,X=np.mgrid[:N,:N].astype(np.float32);dx,dy=X-N/2,Y-N*.52;r=np.hypot(dx,dy)/(N*.72);t=np.arctan2(dy,dx)
ray=np.clip((np.sin(t*14)*r*8)+.5,0,1)[...,None];c1=np.array([20,196,255],np.float32)/255;c2=np.array([0,165,255],np.float32)/255;bg=c1*(1-ray)+c2*ray;bg=bg+(np.array([.62,.93,1],np.float32)-bg)*np.clip(1-r*1.5,0,1)[...,None]**1.5*.8
def dil(m,k): return cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),(0,0),1.2)
sh=cv2.GaussianBlur(np.roll(np.roll(dil(a,41),18,0),10,1),(0,0),14)[...,None]*.42;o=bg*(1-sh)+np.array([.10,.05,.25],np.float32)*sh
w=dil(a,35)[...,None];o=o*(1-w)+w;o=o*(1-a[...,None])+f*a[...,None];o=(np.clip(o,0,1)*255+.5).astype(np.uint8);cv2.imwrite(D+'/out/BaboToons_Profilbild.png',o)
m=(np.hypot(X-N/2,Y-N/2)<N/2)[...,None];big=np.where(m,o,30).astype(np.uint8);sm=np.full((N,260,3),30,np.uint8)
yy=40
for s in(200,100,48): sm[yy:yy+s,30:30+s]=cv2.resize(big,(s,s),interpolation=cv2.INTER_AREA);yy+=s+40
cv2.imwrite(D+'/out/profil_test.jpg',np.hstack([big,sm]))
