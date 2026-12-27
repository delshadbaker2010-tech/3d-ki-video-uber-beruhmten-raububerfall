import numpy as np,soundfile as sf,json
from scipy.signal import butter,sosfilt,resample_poly
from render_times import F,DUR
sr=48000;N=int(DUR*sr);t=np.arange(N)/sr;rng=np.random.default_rng(1)
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);voice=np.zeros(N);voice[:len(v)]=v[:N]
def filt(x,f,k='low'): return sosfilt(butter(2,f,k,fs=sr,output='sos'),x)
bpm=108;b=60/bpm;mus=np.zeros(N)
def add(buf,x,at,g=1.):
    i=int(at*sr)
    if i<0 or i>=len(buf):return
    e=min(len(buf),i+len(x));buf[i:e]+=x[:e-i]*g
def note(f,d,dec,kind):
    q=np.arange(int(d*sr))/sr;e=np.exp(-q*dec)*np.minimum(1,q*300)
    if kind=='bass': return filt(np.sign(np.sin(2*np.pi*f*q))*.5+np.sin(2*np.pi*f*q),420)*e
    if kind=='pl': return (np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q)+.2*np.sin(6.01*np.pi*f*q))*e
m=lambda n:440*2**((n-69)/12)
prog=[45,45,41,40]           # A A F E - sneaky minor
arp=[0,7,12,15,12,7,3,7]
bars=int(DUR/(4*b))+1
cut=[f for f in F if f[0]=='s_dawn'][0][2]/24; quiet=lambda x: cut-.1<x<cut+3.6   # drop before the sandwich reveal
for B in range(bars):
    r=prog[B%4]
    for s in range(16):
        at=(B*4+s/4)*b
        if at>DUR-1: break
        if s in(0,3,6,10,12) and not quiet(at): add(mus,note(m(r-12 if s!=10 else r-5),.4,7,'bass'),at,.34)
        if s%2==0: add(mus,note(m(r+24+(arp[s//2] if r!=40 else [0,7,12,16,12,7,4,7][s//2])),.5,9,'pl'),at,.10)
        if not quiet(at) and at>6:
            if s in(0,8): q=np.arange(int(.25*sr))/sr;add(mus,np.sin(2*np.pi*(45*q+18*(1-np.exp(-q*28))))*np.exp(-q*14),at,.55)
            if s in(4,12): add(mus,filt(rng.standard_normal(int(.13*sr)),1500,'high')*np.exp(-np.arange(int(.13*sr))/sr*32),at,.12)
            if s%2==0: add(mus,filt(rng.standard_normal(int(.04*sr)),7000,'high')*np.exp(-np.arange(int(.04*sr))/sr*90),at,.10)
sfx=np.zeros(N)
def whoosh(d=.4):
    n=int(d*sr);x=rng.standard_normal(n);e=np.sin(np.pi*np.linspace(0,1,n))**2;return filt(filt(x,2600),350,'high')*e
def boom(): q=np.arange(int(1.2*sr))/sr;return np.sin(2*np.pi*(38*q+12*(1-np.exp(-q*12))))*np.exp(-q*3.5)
def ding(f=1568): q=np.arange(int(.9*sr))/sr;return (np.sin(2*np.pi*f*q)+.5*np.sin(2*np.pi*f*1.5*q))*np.exp(-q*6)
def clank(): q=np.arange(int(.5*sr))/sr;return sum(np.sin(2*np.pi*f*q) for f in(410,967,1523,2210))*np.exp(-q*14)/3
st={f[0]:f[1]/24 for f in F}
for f in F[1:]: add(sfx,whoosh(),f[1]/24-.2,.30)
for k in('s_hook','s_sand','s_down','s_night','s_found','s_end'): add(sfx,boom(),st[k],.6)
for k,d in(('s_sand',.1),('s_found',1.2),('s_dna',1.7),('s_end',.2)): add(sfx,ding(),st[k]+d,.16)
for i in range(6): add(sfx,ding(880),st['s_laser']+.4+i*.8,.09)
add(sfx,filt(rng.standard_normal(int(3*sr)),3500,'high')*np.minimum(1,np.arange(3*sr)/2000),st['s_spray']+.4,.09)
add(sfx,clank(),st['s_magnet']+1.2,.22);add(sfx,clank(),st['s_jail']+.2,.4)
for i in range(16): add(sfx,clank(),st['s_boxes']+.2+i*.24,.06)
for i in range(12): add(sfx,ding(2000+300*(i%4)),st['s_loot']+i*.12,.05)
for k,d in(('s_dawn',2.6),('s_trash',3)): q=np.arange(int(d*sr))/sr;add(sfx,filt(rng.standard_normal(len(q)),260)*np.sin(np.pi*q/d)*2+.15*np.sin(2*np.pi*85*q)*np.sin(np.pi*q/d),st[k],.35)
add(sfx,boom(),st['s_trash']+2.1,.5)
env=filt(np.abs(voice),6);duck=1-.5*np.clip(env/.05,0,1)
fade=np.clip((DUR-t)/1.0,0,1)
voice=filt(voice,80,'high');voice/=np.abs(voice).max()
mix=voice*.9+(mus*.42*duck+sfx*.55)*fade
mix=np.tanh(mix*1.05)
st2=np.stack([mix,mix],1);sf.write('mix.wav',st2,sr)
