"""python3 mvbeat.py <artist>: own instrumental (placeholder until the original sound is added in TikTok) + picture sound effects -> out/<artist>/mix.wav"""
import sys,os,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import artists
n_=sys.argv[1];A=artists.AR[n_];BT=60/A['bpm'];st=BT/4;sr=48000;N=60*sr;tau=2*np.pi;rng=np.random.default_rng(sum(map(ord,n_)));style=A.get('beat','trap');KEY=A.get('key',45)
fl=lambda x,f,k='low',o=2:sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
q=lambda d:np.arange(int(d*sr))/sr
m=lambda n:440*2**((n-69)/12);nz=lambda d:rng.standard_normal(int(d*sr))
bus={k:np.zeros((N,2)) for k in('drum','bass','mus','fx')}
def add(b,x,at,g=1.,pan=0.):
    i=int(round(at*sr))
    if i<0:x=x[-i:];i=0
    e=min(N,i+len(x))
    if e>i: bus[b][i:e]+=x[:e-i]*g if x.ndim==2 else x[:e-i,None]*g*1.41*np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])
def env(x,a,r): n=len(x);k=np.arange(n)/sr;return (x.T*np.minimum(1,k/a)*np.minimum(1,(n/sr-k)/r)).T
def kick(): k=q(.34);return np.tanh(1.6*np.sin(tau*(47*k+5.2*(1-np.exp(-k*42))))*np.exp(-k*9))+.35*fl(nz(.34),3500,'high')*np.exp(-k*300)
def clap(): k=q(.30);x=fl(fl(nz(.30),900,'high'),7500);e=sum(np.where(k>=d,np.exp(-(k-d)*120),0) for d in(0,.011,.023))*.6+np.where(k>.03,np.exp(-np.maximum(0,k-.03)*20),0);return x*e*.8+.35*np.sin(tau*190*k)*np.exp(-k*32)
def hat(o=0): d=.05 if not o else .28;k=q(d);return fl(nz(d),8200,'high',4)*np.exp(-k*(90 if not o else 13))
def b808(n,d): k=q(d);p=tau*m(n)*k;return env(np.tanh(2.2*(np.sin(p)+.12*np.sin(2*p))*np.exp(-k*1.1))*.8+.10*fl(np.tanh(9*np.sin(p)),1400),.004,.05)
def bell(n,d=1.6): k=q(d);f=m(n);return (np.sin(tau*f*k+1.3*np.sin(tau*2*f*k)*np.exp(-k*9))+.35*np.sin(tau*3.01*f*k)*np.exp(-k*7))*np.exp(-k*3.4)*np.minimum(1,k*500)
def pluck(n,d=.7):
    p=int(sr/m(n));b=fl(nz((p+1)/sr)[:p],5200);b/=abs(b).max()+1e-9;o=[]
    for _ in range(int(d*sr)//p+1): o.append(b);b=.996*(.5*b+.5*np.roll(b,1))
    return env(np.concatenate(o)[:int(d*sr)],.002,.1)
def pad(ns,d,cut,det=1.):
    k=q(d+.35);o=np.zeros((len(k),2))
    for n in ns:
        for j,dt in enumerate((-.11,-.04,.05,.12)): o[:,j%2]+=2*((m(n+dt*det)*k+rng.random())%1)-1
    return env(np.stack([fl(o[:,c],cut,o=3) for c in(0,1)],1)/len(ns)/2,.05,.35)
def saw(n,d,cut=2600): k=q(d);return env(fl(sum(2*((m(n+x)*k+rng.random())%1)-1 for x in(-.08,.08)),cut)/2,.004,.04)
def riser(d): k=q(d)/d;x=nz(d);return (fl(x,1200)*(1-k)+fl(x,3000,'high')*k)*k**2.4+.25*np.sin(tau*(200*q(d)+600*d*k**3/3))*k**2.5
def whoosh(d=.4): k=q(d)/d;return fl(fl(nz(d),3600),350,'high')*np.sin(np.pi*k)**2.4
def boom(d=1.8): k=q(d);return np.sin(tau*(34*k+7*(1-np.exp(-k*12))))*np.exp(-k*2.4)+fl(nz(d),240)*np.exp(-k*6)*1.4
def metal(f=1.,d=1.2): k=q(d);return sum(a*np.sin(tau*x*f*k)*np.exp(-k*r) for x,a,r in((311,1,5),(733,.7,7),(1187,.5,9),(1913,.35,13),(2741,.2,18)))
# chords per bar as (root offset, minor)
CH={'trap':[(0,1),(-4,0),(-2,0),(-5,1)],'sad':[(0,1),(5,1),(-4,0),(-2,0)],'orient':[(0,1),(1,0),(0,1),(-2,1)],'afro':[(0,1),(-4,0),(3,0),(-2,0)],'psy':[(0,0),(-3,1),(5,0),(7,0)],'funk':[(0,1),(0,1),(5,1),(7,1)],'bounce':[(0,1),(0,1),(-4,0),(-5,1)]}[style]
KP={'trap':[(0,7,10),(0,3,10)],'sad':[(0,10),(0,6,10)],'orient':[(0,6,10),(0,3,10,14)],'afro':[(0,6,8,14),(0,6,8,12)],'psy':[(0,4,8,12)]*2,'funk':[(0,6,8),(0,3,8,10)],'bounce':[(0,3,8,11),(0,3,8)]}[style]
SN={'afro':(3,6,11,14),'psy':(4,12),'funk':(4,12),'bounce':(4,12)}.get(style,(4,12) if A['bpm']<100 else (8,))
B=4*BT;nb=int(np.ceil(60/B));brk=set(A.get('break',(nb//2,)))
for b in range(nb):
    T=b*B;o,mn=CH[b%4];r=KEY+o;ch=[r+12,r+12+(3 if mn else 4),r+19,r+24];full=b>=2 and b not in brk
    add('mus',pad(ch[:3],B,2300 if full else 900,2. if style=='psy' else 1.),T,.18)
    arp={'orient':(0,1,0,2,1,0,3,2),'psy':(0,2,3,2,1,2,3,1),'funk':(3,3,2,3,1,2,0,2)}.get(style,(0,2,3,1,2,3,1,2))
    for s,i in zip(range(0,16,2),arp):
        x=ch[i]+12+(1 if style=='orient' and s in(6,12) else 0)
        if style=='psy': add('mus',saw(x,st*1.7,900+1500*(.5+.5*np.sin(T+s*.3))),T+s*st,.075,.6*np.sin(s+b))
        elif style=='funk': add('mus',saw(x+12,st*1.6,5200),T+s*st,.030,.3*(-1)**s)
        else: add('mus',pluck(x),T+s*st,.24,.55*np.sin(s+b))
    if b%4 in(2,3) or b>=nb//2:
        for s,i in((0,3),(3,2),(6,3),(11,1),(14,2)): add('mus',bell(ch[i]+12),T+s*st,.055,-.4 if s%2 else .4)
    if b in brk: add('fx',riser(B*.95),T,.3)
    else:
        K=KP[b%2];rr=r-12 if r-12>=31 else r
        for s,s2 in zip(K,K[1:]+(16,)): add('drum',kick(),T+s*st,.85);add('bass',b808(rr,(s2-s)*st),T+s*st,.55)
        [add('drum',clap(),T+s*st,.60 if len(SN)<3 else .34) for s in SN]
        for s in range(0,16,1 if full else 2):
            if s%2 and (s+b)%3: continue
            add('drum',hat(),T+s*st,.20 if s%4==0 else .13,.3)
        if b%2 and style in('trap','sad','orient'): [add('drum',hat(),T+(12+j/2)*st,.06+.016*j,.3-.08*j) for j in range(8)]
        if full: add('drum',hat(1),T+4*st,.09,-.2);add('drum',hat(1),T+12*st,.09,-.2)
FX=dict(cityslam=lambda a:[add('fx',boom(.9),a+i*BT*(1 if len(A['code'])<4 else .5),.9) for i in range(len(A['code']))],wall=lambda a:(add('fx',boom(2.4),a+2*BT,1.5),[add('fx',fl(nz(.25),900)*np.exp(-q(.25)*16),a+2*BT+.05+i*.07,.8,rng.uniform(-.8,.8)) for i in range(9)]),boxing=lambda a:[add('fx',boom(.4),a+i*BT,.8) for i in range(4)],throne_=lambda a:(add('fx',metal(1.2,1.4),a+1.5,.14),add('fx',boom(.8),a+1.5,.6)),shades=lambda a:add('fx',metal(2.6,.4),a+.42,.10),chain=lambda a:[add('fx',metal(3.+i*.2,.2),a+.1+i*.12,.05) for i in range(5)],chess=lambda a:[add('fx',boom(.6),a+1.45*BT+i*.12,.7) for i in range(3)],phone=lambda a:[add('fx',bell(88+i%5*2,.3),a+.1+i*.07,.05,.5*(-1)**i) for i in range(18)],record=lambda a:add('fx',metal(1.5,1.8),a+.1,.14),watch=lambda a:[add('fx',metal(4.,.05),a+i*BT/2,.12) for i in range(4)],ride=lambda a:add('fx',env(fl(np.tanh(3*np.sin(tau*np.cumsum(62+34*q(2.2)/2.2)/sr)),420),.2,.5),a,.22),stage=lambda a:add('fx',env(fl(fl(nz(4.),3200),500,'high'),.4,.8),a,.10),stage2=lambda a:add('fx',env(fl(fl(nz(3.),3200),500,'high'),.3,.8),a,.08))
b=0
for i,(d,s) in enumerate(A['shots']):
    a=b*BT
    if i: add('fx',whoosh(),a-.2,.22,.5*(-1)**i)
    if d>=4 and i%3==0: add('fx',boom(),a,.45);add('fx',fl(nz(1.6),5000,'high')*np.exp(-q(1.6)*2.6),a,.09)
    if s in FX: FX[s](a)
    b+=d
IR=np.stack([fl(fl(nz(1.6),6000),250,'high')*np.exp(-q(1.6)*4.2) for _ in(0,1)],1);IR/=np.sqrt((IR**2).sum(0));rev=lambda x:np.stack([fftconvolve(x[:,c],IR[:,c])[:N] for c in(0,1)],1)
kk=np.clip(np.sqrt(np.maximum(0,sosfiltfilt(butter(1,14,fs=sr,output='sos'),bus['drum'].mean(1)**2)))/.25,0,1)[:,None]
M=bus['mus'];M=np.stack([fl(M[:,c],140,'high') for c in(0,1)],1);M=(M+rev(M)*.25)*(1-.4*kk);X=M*2.4+bus['drum']*.55+bus['bass']*(1-.25*kk)*.50+(bus['fx']+rev(bus['fx'])*.15)*.42
X=np.tanh(X*.9);X[-960:]*=np.linspace(1,0,960)[:,None];os.makedirs(D+'/out/'+n_,exist_ok=True);sf.write(D+'/out/'+n_+'/mix.wav',X,sr)
