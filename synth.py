"""sound toolbox shared by the episodes: instruments, groove, master()"""
import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,sosfiltfilt,resample_poly,fftconvolve
from audio_cuts import CUTS,END
S={n:a for a,n,_ in CUTS};sr=48000;N=int(END*sr);t=np.arange(N)/sr;rng=np.random.default_rng(1);tau=2*np.pi
fl=lambda x,f,k='low',o=2:sosfilt(butter(o,f,k,fs=sr,output='sos'),x)
q=lambda d:np.arange(int(d*sr))/sr
def add(b,x,at,g=1.,pan=0.):
    i=int(at*sr)
    if i<0: x=x[-i:];i=0
    e=min(N,i+len(x))
    if e>i: b[i:e,0]+=x[:e-i]*g*np.cos((pan+1)*np.pi/4)*1.41;b[i:e,1]+=x[:e-i]*g*np.sin((pan+1)*np.pi/4)*1.41
m=lambda n:440*2**((n-69)/12);nz=lambda d:rng.standard_normal(int(d*sr))
mus=np.zeros((N,2));fx=np.zeros((N,2))
def env(x,a,r): n=len(x);k=np.arange(n)/sr;return x*np.minimum(1,k/a)*np.minimum(1,(n/sr-k)/r)
def pad(notes,d,cut=900):
    k=q(d);x=np.zeros((len(k),2))
    for n in notes:
        for j,dt in enumerate((-.06,-.02,.03,.07)): x[:,j%2]+=2*((m(n+dt)*k+rng.random())%1)-1
    lfo=.7+.3*np.sin(tau*.11*k)
    return np.stack([env(fl(x[:,c],cut)*lfo,min(1.2,d/3),min(1.2,d/3)) for c in(0,1)],1)/len(notes)/2
def addst(b,x,at,g): i=int(at*sr);e=min(N,i+len(x));b[i:e]+=x[:e-i]*g
def sub(n,d): k=q(d);return env(np.tanh(1.6*np.sin(tau*m(n)*k)+.3*np.sin(2*tau*m(n)*k)),.02,.12)
def kick(g=1): k=q(.32);return np.sin(tau*(44*k+16*(1-np.exp(-k*30))))*np.exp(-k*11)
def heart(): k=q(.5);a=np.sin(tau*(46*k+5*(1-np.exp(-k*25))))*np.exp(-k*16);b=np.zeros_like(a);o=int(.17*sr);b[o:]=a[:-o]*.7;return a+b
def tick(f=3200): k=q(.05);return (np.sin(tau*f*k)+.4*rng.standard_normal(len(k)))*np.exp(-k*130)
def hat(): return fl(nz(.05),7500,'high')*np.exp(-q(.05)*80)
def snap(): return fl(fl(nz(.18),1200,'high'),6500)*np.exp(-q(.18)*26)
def pluck(n): k=q(.6);f=m(n);return (np.sin(tau*f*k)+.45*np.sin(2*tau*f*k+.3)+.2*np.sin(3*tau*f*k))*np.exp(-k*7)*np.minimum(1,k*400)
def braam(n,d=2.0): k=q(d);x=sum(2*((m(n+o)*k*(1+.002*j))%1)-1 for j,o in enumerate((0,.05,12,7)));e=np.exp(-k*1.7)*np.minimum(1,k*40);return np.tanh(fl(x,700)*1.1)*e
def boom(d=1.8): k=q(d);return np.sin(tau*(32*k+16*(1-np.exp(-k*10))))*np.exp(-k*2.6)+fl(nz(d),180)*np.exp(-k*6)*1.5
def riser(d): k=q(d)/d;x=nz(d);lo,hi=fl(x,900),fl(x,2500,'high');return (lo*(1-k)+hi*k)*k**2.2+.25*np.sin(tau*(180*q(d)+500*d*k**3/3))*k**2.5
def whoosh(d=.42): k=q(d)/d;return fl(fl(nz(d),3200),300,'high')*np.sin(np.pi*k)**2.4
def metal(f=1.,d=1.2): k=q(d);return sum(a*np.sin(tau*x*f*k)*np.exp(-k*r) for x,a,r in((311,1,5),(733,.7,7),(1187,.5,9),(1913,.35,13),(2741,.2,18)))
def bell(f,d=1.4): k=q(d);return (np.sin(tau*f*k)+.4*np.sin(tau*2.76*f*k)*np.exp(-k*4))*np.exp(-k*4)
def beep(f=1050,d=.11): return env(np.sign(np.sin(tau*f*q(d)))*.4+np.sin(tau*f*q(d)),.004,.02)
def noise(d,f1,f2): return fl(fl(nz(d),f2),f1,'high')
def bed(a,b,notes,g=.5,cut=800): addst(mus,pad(notes,b-a+.8,cut),a,g)
def groove(a,b,step,root,parts,g=1.):
    n=0;T=a
    while T<b-.03:
        s=n%16;r=root[(n//16)%len(root)]
        if 'b' in parts and s in(0,3,6,8,11,14): add(mus,sub(r,step*1.8),T,.26*g)
        if 'k' in parts and s in(0,6,8,14)[:2 if 'h' not in parts else 4]: add(mus,kick(),T,.62*g)
        if 's' in parts and s in(4,12): add(mus,snap(),T,.24*g,.1)
        if 'h' in parts and s%2==0: add(mus,hat(),T,.10*g,.35)
        if 't' in parts and s%2==0: add(mus,tick(2600 if s%4 else 3400),T,.09*g,-.4 if s%4 else .4)
        if 'a' in parts: add(mus,pluck(r+24+(0,7,12,15,12,7,3,7)[s%8]),T,.085*g,.5*np.sin(n))
        n+=1;T+=step
def steps(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.07),900)*np.exp(-q(.07)*60),T,g,.25*(-1)**i);T+=r;i+=1
def cutfx():
    """default sounds for the transitions in CUTS"""
    for (a,n,k),(p) in zip(CUTS[1:],CUTS):
        if k=='whip': add(fx,whoosh(.44),a-.24,.42,-.3)
        if k=='zoom': add(fx,riser(.7),a-.7,.16);add(fx,boom(1.2),a,.55)
        if k=='flash': add(fx,riser(.9),a-.9,.18);add(fx,boom(),a,.75);add(fx,metal(.6,.8),a,.12)
        if k=='black': add(fx,boom(1.5),a,.55);add(fx,whoosh(.6)[::-1],a-.45,.2)
def master(end_at,mutes=(),comp=.45,duck=0.):
    """comp: how much the voice is evened out (.45 flat narrator, .2 keeps whispers quiet and shouts loud); duck: extra dip of the music under quiet speech"""
    global mus,fx
    e=end_at
    # ---------- space
    ir=np.stack([nz(1.9)*np.exp(-q(1.9)*3.2) for _ in(0,1)],1);ir=np.stack([fl(fl(ir[:,c],4200),180,'high') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
    rv=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
    # ---------- voice: warmth, presence, compression, a touch of room
    v,_=sf.read('voice.wav');v=resample_poly(v,2,1);vo=np.zeros(N);vo[:min(N,len(v))]=v[:N];vo=fl(vo,70,'high')
    bp=lambda x,a,b:sosfiltfilt(butter(1,(a,b),'band',fs=sr,output='sos'),x)
    vo=vo+.45*bp(vo,95,230)+.30*bp(vo,2600,5200);en=np.sqrt(np.maximum(1e-9,sosfiltfilt(butter(1,18,fs=sr,output='sos'),vo**2)));vo*=np.minimum(3.,(np.maximum(en,.02)/.12)**-comp);vo/=np.abs(vo).max()
    va=np.clip(sosfiltfilt(butter(1,5,fs=sr,output='sos'),np.abs(vo))/.06,0,1)[:,None]
    lv=np.clip(sosfiltfilt(butter(1,1.2,fs=sr,output='sos'),np.abs(vo))/.12,.0,1)[:,None];dk=1-duck*va*(1-lv)
    mus=rv(mus,.10)*(1-.68*va)*dk;fx=rv(fx,.16)*(1-.55*va)*dk;sil=np.ones(N)
    def mute(a,b,to): i=(t>=a)&(t<b);sil[i]=to
    for z in mutes: mute(*z)
    sil=np.convolve(sil,np.ones(960)/960,'same');sil*=np.clip((e+.02-t)/.03,0,1)   # hard cut to silence on the last frame
    back=(mus*.62+fx*.60)*sil[:,None];end=np.zeros((N,2));add(end,boom(),e,.5)
    V=np.stack([vo,vo],1);mix=rv(V*.95,.035)+back+end*.6;mix=np.tanh(mix*1.05)
    sf.write('mix.wav',mix,sr);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);on=va[:,0]>.8
    print('voice/back dB while speaking',round(r(V[on]*.95)-r(back[on]),1),' peak',np.abs(mix).max().round(2))
    for (a,n,_),b in zip(CUTS,[c[0] for c in CUTS[1:]]+[END]): print(n,round(r(back[int(a*sr):int(b*sr)]),1),end='; ')
