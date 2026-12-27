"""narration mastering + scene-adaptive score + sound design -> mix.wav (stereo, 48 kHz)"""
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
# ---------- score
def bed(a,b,notes,g=.5,cut=800): addst(mus,pad(notes,b-a+.8,cut),a,g)
bed(0,5.6,(33,40,45),.55,600);bed(5.6,13.2,(45,52,57,60),.42,1100);bed(13.2,21.9,(33,45,51),.5,700);bed(21.9,33.1,(38,45,50,53),.45,900)
bed(33.1,39.9,(33,40,48),.42,900);bed(39.9,46.2,(34,41,46,49),.5,800);bed(46.2,52.9,(33,45,48,52),.45,1000);bed(54.62,56.3,(33,),.25,400);bed(56.3,61,(33,45,52,57),.5,1500)
bed(61,63.7,(41,48,53,57,60),.75,2200);bed(64.9,69.5,(38,45,50),.42,800);bed(69.5,77.9,(33,40,46),.5,700);bed(77.9,END,(33,34,45),.55,650)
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
st=60/112/4
groove(5.65,13.2,st,(33,33,29,28),'kat');groove(15.2,21.88,st,(33,29),'ta',.8);groove(21.88,26.42,st,(33,31),'bk');groove(26.42,31.28,st,(33,28),'bkstah',.95)
groove(33.14,37.16,st,(33,29),'bkta');groove(39.9,44.9,st,(34,33),'bkt');groove(46.22,53.0,st,(33,33,29,31),'bksha',1.05)
groove(56.28,61.03,st,(33,29),'bksha',1.15);groove(64.9,69.4,st,(33,29),'bta');groove(73.9,77.8,st,(33,28),'bkt')
T=37.2
for a,b,r in((.3,2.8,1.05),(13.3,15.1,.8),(37.2,39.8,.85),(44.9,46.2,.52),(53,54.6,.62),(77.9,85.2,1.0)):
    T=a
    while T<b: add(mus,heart(),T,.75);T+=r
# ---------- sound design
for (a,n,k),(p) in zip(CUTS[1:],CUTS):
    if k=='whip': add(fx,whoosh(.44),a-.24,.42,-.3)
    if k=='zoom': add(fx,riser(.7),a-.7,.16);add(fx,boom(1.2),a,.55)
    if k=='flash': add(fx,riser(.9),a-.9,.18);add(fx,boom(),a,.75);add(fx,metal(.6,.8),a,.12)
    if k=='black': add(fx,boom(1.5),a,.55);add(fx,whoosh(.6)[::-1],a-.45,.2)
add(fx,boom(2.2),.1,.9);add(fx,braam(33),.12,.5)
for i in range(3): add(fx,tick(900),.02+i*.09,.2)                                   # lamp flicker
v=S['h_diamond']+1.45;add(fx,riser(1.2),v-1.2,.2);add(fx,boom(),v,.8);add(fx,bell(1760),v+.1,.10)
add(fx,bell(1318),S['o_wide']+.5,.05);add(fx,braam(32,1.7),S['o_face']+.85,.62);add(fx,boom(),S['o_face']+.85,.6)
for i,x in enumerate((1.72,2.4,3.05)): add(fx,boom(.9),S['p_face']+x,.45+.1*i);add(fx,metal(.5,.5),S['p_face']+x,.07)
add(fx,noise(2.4,60,240)*np.sin(np.pi*q(2.4)/2.4),S['d_down'],.35);add(fx,braam(31,2.2),S['d_door'],.6);add(fx,metal(.35,1.6),S['d_door'],.2)
for i in range(10): add(fx,env(np.sin(tau*(1500-300*i/10)*q(.16)+4*np.sin(tau*90*q(.16))),.004,.1),max(S['l_laser'],S['l_laser']+i*.22-.35),.06,(-1)**i*.5)
add(fx,noise(1.1,500,1800)*(.6+.4*np.sin(tau*24*q(1.1))),S['l_cam']+.1,.07)
for i in range(5): add(fx,beep(1250,.07),S['l_cam']+.3+i*.42,.05)
k=q(1.8);add(fx,env(fl(np.sign(np.sin(tau*(620*k-110/8/np.pi*np.cos(tau*2.2*k)*8))),2400),.03,.3),S['l_alarm'],.13);add(fx,riser(1.8),S['l_alarm'],.2)
for i in range(6): add(fx,tick(2300),S['r_watch']+i/6,.3,.4)
for i in range(3): add(fx,beep(700,.16),S['x_sensor']+.1+i*.84,.09)
def steps(a,b,r,g): 
    T=a;i=0
    while T<b: add(fx,fl(nz(.07),900)*np.exp(-q(.07)*60),T,g,.25*(-1)**i);T+=r;i+=1
steps(S['w_walk']+.1,S['w_spray'],.294,.8);steps(S['n_wide']+.1,S['n_feet'],.21,.35);steps(S['n_feet']+.05,S['m_plate'],.333,1.0)
add(fx,env(noise(2.2,3200,11000),.05,.5),S['w_spray']+.38,.13,.3)
for i in range(4): add(fx,beep(700,.1),S['w_hold']+.1+i*.3,.08)
add(fx,metal(.8,.9),S['m_plate']+1.25,.36);add(fx,boom(1.),S['m_plate']+1.25,.5)
d=1.5;k=q(d);add(fx,(noise(d,70,420)*1.2+.22*np.sin(tau*(95+14*np.sin(tau*3*k))*k))*np.sin(np.pi*k/d),S['m_open']+.1,.45);add(fx,metal(.4,1.4),S['m_open']+.12,.25)
add(fx,bell(1046,1.2),S['m_hold']+.72,.12);add(fx,bell(1568,1.2),S['m_hold']+.82,.09)
for i in range(9): add(fx,metal(1.2+.1*(i%3),.3),S['b_dark']+.1+i*.19,.07,(-1)**i*.5)
add(fx,metal(1.0,.7),S['b_inside']+.1,.16);[add(fx,bell(2093*2**(j/12),.9),S['b_inside']+.6+i*.05,.05,(-1)**i*.4) for i,j in enumerate((0,4,7,12,16))]
for x,g in((.07,.5),(.62,.5),(.95,.6)): add(fx,boom(.8),S['g_loot']+x,g)
for i in range(12): add(fx,bell(2300+170*(i%5),.4),S['g_loot']+.05+i*.1,.03,(-1)**i*.6)
def car(a,d,g): k=q(d);x=fl(sum(np.sin(tau*f*k+np.sin(tau*7*k))*w for f,w in((74,1),(111,.6),(148,.5)))+noise(d,60,500)*.8,520);add(fx,env(x,.3,.4),a,g)
car(S['a_dawn'],2.8,.24);car(S['t_toss'],2.6,.22)
r=S['a_face']+.1;k=q(.55);add(fx,env(fl(sum(((f*np.cumsum(1-.72*k/.55)/sr)%1)*2-1 for f in(420,633)),2600),.005,.05),r-.02,.12);add(fx,boom(),r+.05,.7)   # record-stop
add(fx,whoosh(.5),S['t_toss']+.65,.35);add(fx,boom(.7),S['t_land']+.5,.9);add(fx,noise(.35,900,5000)*np.exp(-q(.35)*12),S['t_land']+.5,.25)
crick=lambda d:noise(d,4000,5200)*(np.sin(tau*17*q(d))>.3)*(np.sin(tau*1.3*q(d))>0);add(fx,crick(2.4),S['f_cop'],.05,.6)
for x in(.1,.45,.8): add(fx,noise(.22,1200,6000)*np.exp(-q(.22)*10),S['f_cop']+x,.14)
add(fx,riser(1.0),S['f_sandwich']-.75,.2);add(fx,braam(33,2.2),S['f_sandwich']+.25,.62);[add(fx,bell(m(n),2.),S['f_sandwich']+.5,.06) for n in(81,84,88)]
for i in range(6): add(fx,beep(1600,.04),S['x_dna']+.1+i*.13,.05)
add(fx,beep(1318,.12),S['x_dna']+.95,.1);add(fx,beep(1760,.2),S['x_dna']+1.08,.1);add(fx,boom(1.),S['x_dna']+.95,.5)
add(fx,metal(.55,1.6),S['j_jail']+.24,.6);add(fx,boom(1.6),S['j_jail']+.24,.9)
for i,x in enumerate((0,)): add(fx,metal(.7,.5),S['k_lineup']+.02,.12)
add(fx,metal(.7,.6),S['k_lineup']+.95,.22);add(fx,boom(),S['k_lineup']+.97,.7)
for i in range(5): add(fx,bell(2637+90*i,.6),S['k_king']+.15+i*.36,.035,.4)
add(fx,riser(2.9),S['k_eyes']+.1,.26);add(fx,braam(28,2.0),S['k_eyes']+.78,.4);e=S['k_eyes']+3.05
# ---------- space
ir=np.stack([nz(1.9)*np.exp(-q(1.9)*3.2) for _ in(0,1)],1);ir=np.stack([fl(fl(ir[:,c],4200),180,'high') for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda x,w:x+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
# ---------- voice: warmth, presence, compression, a touch of room
v,_=sf.read('voice.wav');v=resample_poly(v,2,1);vo=np.zeros(N);vo[:min(N,len(v))]=v[:N];vo=fl(vo,70,'high')
bp=lambda x,a,b:sosfiltfilt(butter(1,(a,b),'band',fs=sr,output='sos'),x)
vo=vo+.45*bp(vo,95,230)+.30*bp(vo,2600,5200);en=np.sqrt(np.maximum(1e-9,sosfiltfilt(butter(1,18,fs=sr,output='sos'),vo**2)));vo*=np.minimum(3.,(np.maximum(en,.02)/.12)**-.45);vo/=np.abs(vo).max()
va=np.clip(sosfiltfilt(butter(1,5,fs=sr,output='sos'),np.abs(vo))/.06,0,1)[:,None]
mus=rv(mus,.10)*(1-.68*va);fx=rv(fx,.16)*(1-.55*va);sil=np.ones(N)
def mute(a,b,to): i=(t>=a)&(t<b);sil[i]=to
mute(S['m_hold'],S['m_hold']+.70,.12)          # the held breath
sil=np.convolve(sil,np.ones(960)/960,'same');sil*=np.clip((e+.02-t)/.03,0,1)   # hard cut to silence on the last frame
back=(mus*.62+fx*.60)*sil[:,None];end=np.zeros((N,2));add(end,boom(),e,.5)
V=np.stack([vo,vo],1);mix=rv(V*.95,.035)+back+end*.6;mix=np.tanh(mix*1.05)
sf.write('mix.wav',mix,sr);r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);on=va[:,0]>.8
print('voice/back dB while speaking',round(r(V[on]*.95)-r(back[on]),1),' peak',np.abs(mix).max().round(2))
for (a,n,_),b in zip(CUTS,[c[0] for c in CUTS[1:]]+[END]): print(n,round(r(back[int(a*sr):int(b*sr)]),1),end='; ')
