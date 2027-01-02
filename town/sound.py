"""python3 sound.py <story>: own music and sound effects under the voices -> out/<story>/mix.wav
the story module may define MUSIC=[(line, style)] with style fun|soft|sad|warm and FX=[(line, word, seconds offset, name, gain)]"""
import sys,os,json,importlib,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);n=sys.argv[1];ST=importlib.import_module(n);O=D+'/out/'+n+'/';J=json.load(open(O+'time.json'));V,sr=sf.read(O+'voice.wav');L=J['lines'];N=int(J['frames']/24*sr);V=np.pad(V,(0,max(0,N-len(V))))[:N];tau=2*np.pi;R=np.random.default_rng(4)
fl=lambda x,f,k='low',o=2:sosfilt(butter(o,f,k,fs=sr,output='sos'),x);q=lambda d:np.arange(int(d*sr))/sr;hz=lambda m:440*2**((m-69)/12);nz=lambda d:R.standard_normal(int(d*sr))
M=np.zeros((N,2));F=np.zeros((N,2))
def add(B,x,t,g=1.,pan=0.):
    i=int(t*sr)
    if i<0: x=x[-i:];i=0
    e=min(N,i+len(x))
    if e>i: a=(pan+1)*np.pi/4;B[i:e]+=x[:e-i,None]*g*1.41*np.array([np.cos(a),np.sin(a)])
def piano(m,d=2.6,v=1.): k=q(d);f=hz(m);x=sum(a*np.sin(tau*f*h*(1+.0004*h*h)*k)*np.exp(-k*(1.1+.55*h)) for h,a in((1,1),(2,.42),(3,.20),(4,.10),(5,.05)));return v*(x*np.minimum(1,k*220)*np.minimum(1,(d-k)*8)+.03*fl(nz(d),1800)*np.exp(-k*60))
def pizz(m,d=.45): k=q(d);f=hz(m);return sum(a*np.sin(tau*f*h*k)*np.exp(-k*(9+4*h)) for h,a in((1,1),(2,.5),(3,.25),(4,.1)))*np.minimum(1,k*400)
def bell(m,d=1.4): k=q(d);f=hz(m);return (np.sin(tau*f*k)*np.exp(-k*4)+.35*np.sin(tau*3.93*f*k)*np.exp(-k*9))*np.minimum(1,k*500)
def strings(m,d):
    k=q(d+.8);x=np.zeros(len(k))
    for det in(-.07,-.02,.03,.08): p=hz(m+det)*k+.004*np.sin(tau*(4.7+det)*k)*hz(m)/tau*.6;x+=2*(p%1)-1
    return fl(x,1500,o=3)/4*np.minimum(1,k/.6)*np.minimum(1,(k[-1]-k)/.8)
def shaker(): k=q(.06);return fl(nz(.06),6000,'high')*np.exp(-k*70)
def kick(): k=q(.22);return np.sin(tau*(55*k+3*(1-np.exp(-k*40))))*np.exp(-k*14)
FXS=dict(
 dong=lambda:(lambda k:sum(a*np.sin(tau*196*f*k+f)*np.exp(-k*d) for f,a,d in((.5,.7,.8),(1,1.,1.1),(1.19,.6,1.5),(1.5,.4,1.8),(2,.7,2.2),(2.74,.4,3.),(4.1,.25,5.),(5.4,.18,7.)))*np.minimum(1,k*400)*.55)(q(2.6)),
 moo=lambda:(lambda k:fl(np.tanh(2*(2*((150+45*np.sin(np.pi*k/1.0)-20*k)*k%1)-1)),900)*np.sin(np.pi*k)**.6*.6)(q(1.)),
 fall=lambda:(lambda k:np.sin(tau*np.cumsum(1500-900*(k/.8)**1.3)/sr)*np.minimum(1,k*20)*np.minimum(1,(.8-k)*8)*.35)(q(.8)),
 fart=lambda:(lambda k:fl(np.tanh(3.5*(2*(np.cumsum(88-34*k+16*np.sin(tau*7*k)+9*np.sin(tau*23*k))/sr%1)-1)*(1+.6*np.sin(tau*17*k))),1100)*np.minimum(1,k*50)*np.minimum(1,(.95-k)*9)*.75)(q(.95)),
 bok=lambda:np.concatenate([x for d,f0,g in((.09,520,.30),(.09,540,.34),(.26,620,.55)) for x in((lambda k:fl(np.tanh(2.5*(2*((f0+380*np.sin(np.pi*k/d))*k%1)-1)),3200)*np.sin(np.pi*k/d)**.6*g)(q(d)),np.zeros(int(.05*sr)))]),
 caw=lambda:np.concatenate([(lambda k:fl(np.tanh(3*np.sin(tau*(1250-2100*k)*k+2.5*np.sin(tau*95*k))),4200)*np.sin(np.pi*k/.16)*.45)(q(.16)),np.zeros(int(.07*sr))]*2),
 pop=lambda:(lambda k:np.sin(tau*(420*k+900*k*k*3))*np.exp(-k*26))(q(.16)),
 poof=lambda:(lambda k:fl(fl(nz(.55),2600),250,'high')*np.exp(-k*8)*np.minimum(1,k*60)*1.6)(q(.55)),
 shimmer=lambda:sum(np.pad(bell(m,1.)*.5,(int(i*.055*sr),0))[:int(1.5*sr)] if 0 else np.r_[np.zeros(int(i*.055*sr)),bell(m,1.),np.zeros(int((7-i)*.055*sr))][:int(1.38*sr)] for i,m in enumerate((84,88,91,96,93,98,100,103)))*.35,
 fade=lambda:sum(np.r_[np.zeros(int(i*.08*sr)),bell(m,1.),np.zeros(int((7-i)*.08*sr))][:int(1.5*sr)] for i,m in enumerate((98,95,91,88,86,83,79,76)))*.32,
 boing=lambda:(lambda k:np.sin(tau*(180*k+22*np.sin(tau*9*k)*np.exp(-k*3)/9*2))*np.exp(-k*5))(q(.6)),
 whoosh=lambda:(lambda k:fl(fl(nz(.4),3200),300,'high')*np.sin(np.pi*k/.4)**2*1.3)(q(.4)),
 laugh=lambda:sum(np.r_[np.zeros(int(r_*sr)),(lambda k:(2*((f*(1+.05*np.sin(k*9)))*k%1)-1)*np.maximum(0,np.sin(tau*5.2*k))**2*np.exp(-k*1.6))(q(1.3)),np.zeros(int((.3-r_)*sr))][:int(1.55*sr)] for f,r_ in((170,.0),(235,.08),(310,.15),(205,.22)))*0,
 horn=lambda:(lambda k:fl(np.tanh(2*(np.sin(tau*98*k)+.8*np.sin(tau*147*k)+.4*np.sin(tau*196.6*k))),900)*np.minimum(1,k*8)*np.minimum(1,(2.-k)*3)*.8)(q(2.)),
 quack=lambda:(lambda k:fl(np.tanh(4*(2*((250-160*k/.22)*k%1)-1)),2600)*np.minimum(1,k*90)*np.minimum(1,(.22-k)*25)*.55)(q(.22)),
 ding=lambda:bell(88,1.2),
 alarm=lambda:(lambda k:np.tanh(3*np.sin(tau*(740+190*(np.sin(tau*3*k)>0))*k))*np.minimum(1,k*80)*np.minimum(1,(1.1-k)*14)*.22)(q(1.1)),
 crash=lambda:sum(np.exp(-q(.7)*a)*np.sin(tau*f*q(.7)) for f,a in((2310,9),(3170,12),(4630,15),(1520,11)))*.4+fl(nz(.7),3500,'high')*np.exp(-q(.7)*22),
 heart=lambda:np.r_[np.sin(tau*52*q(.16))*np.exp(-q(.16)*16),np.zeros(int(.12*sr)),np.sin(tau*46*q(.3))*np.exp(-q(.3)*13)]*1.5,
 rain=lambda:fl(nz(1.),5000)*np.minimum(1,q(1.)*8)*np.minimum(1,(1-q(1.))*8)*.35,
 waves=lambda:(lambda k:fl(nz(7.),700)*(.4+.6*np.sin(np.pi*k/3.5)**2)*np.minimum(1,k)*np.minimum(1,(7-k))*.9)(q(7.)),
 sting=lambda:sum(piano(m,3.) for m in(33,45,48,51))*.5,
 tung=lambda:(lambda k:np.tanh(2.2*(np.sin(tau*(118*k+2.2*(1-np.exp(-k*55))))*np.exp(-k*13)+.55*np.sin(tau*405*k)*np.exp(-k*34)+.25*fl(nz(.42),2500)*np.exp(-k*120))))(q(.42))*1.3,
 ring=lambda:np.concatenate([(lambda k:(np.sin(tau*hz(m)*k)+.4*np.sin(tau*2*hz(m)*k))*np.exp(-k*9)*np.minimum(1,k*300))(q(.13)) for m in(76,80,83,88,83,80,76,80,83,88)])*.6,
 flush=lambda:(lambda k:fl(fl(nz(1.6),1500+0),180,'high')*np.minimum(1,k*9)*np.exp(-np.maximum(0,k-.6)*3.2)*(1+.35*np.sin(tau*(5+7*k)*k))*1.5+.25*np.sin(tau*(160-60*k)*k+3*np.sin(tau*9*k))*np.maximum(0,k-.7)*np.exp(-np.maximum(0,k-1)*6))(q(1.6)),
 hit=lambda:(lambda k:np.tanh(3*np.sin(tau*(46*k+5*(1-np.exp(-k*26))))*np.exp(-k*6))+.35*fl(nz(.9),900)*np.exp(-k*14))(q(.9))*1.2,
 swish=lambda:(lambda k:fl(fl(nz(.24),7000),900,'high')*np.sin(np.pi*k/.24)**3*1.0)(q(.24)),
 scratch=lambda:(lambda k:fl(fl(nz(.34)*(1+np.sin(tau*(38+90*np.sin(tau*3.2*k))*k)),5200),700,'high')*np.minimum(1,k*50)*np.minimum(1,(.34-k)*30)*.8)(q(.34)),
 stepf=lambda:(lambda k:fl(nz(.09),700)*np.exp(-k*60)*2.4)(q(.09)),
 sigh_=lambda:(lambda k:fl(fl(nz(.7),1700),350,'high')*np.sin(np.pi*k/.7)**2*.5)(q(.7)),
 womp=lambda:np.concatenate([(lambda k:fl(2*((hz(m)*k*(1-.02*k/d))%1)-1,900)*np.minimum(1,k*40)*np.minimum(1,(d-k)*14)*(1+.3*np.sin(tau*6*k)))(q(d)) for m,d in((58,.26),(57,.26),(56,.26),(55,.62))])*.55,
 siren=lambda:(lambda k:np.tanh(1.8*np.sin(tau*np.cumsum(330+330*np.sin(np.pi*np.clip(k/2.6,0,1))**.7)/sr)+.6*np.sin(tau*np.cumsum(333+331*np.sin(np.pi*np.clip(k/2.6,0,1))**.7)*2/sr))*np.minimum(1,k*5)*np.minimum(1,(2.8-k)*2)*.34)(q(2.8)),
 gstep=lambda:(lambda k:np.tanh(2.6*np.sin(tau*(33*k+4.5*(1-np.exp(-k*20))))*np.exp(-k*4.6))+.5*fl(nz(1.1),420)*np.exp(-k*7)+.10*fl(nz(1.1),2600)*np.exp(-k*11))(q(1.1))*1.1,
 freeze=lambda:(lambda k:np.tanh(3*np.sin(tau*(41*k+6*(1-np.exp(-k*30))))*np.exp(-k*5))+sum(.10*np.sin(tau*f*k)*np.exp(-k*3.2) for f in(1760,2637,3520)))(q(1.2)),
 tick=lambda:(lambda k:(np.sin(tau*2300*k)*np.exp(-k*130)+.7*np.sin(tau*900*k)*np.exp(-k*70)))(q(.10))*1.4,
 creak=lambda:(lambda k:fl(np.sign(np.sin(tau*np.cumsum(52+34*np.sin(tau*.9*k)+9*np.sin(tau*5*k))/sr))*np.sin(np.pi*k/.8)**.7,(500,1900),'band')*1.3)(q(.8)),
 buzz=lambda:(lambda k:fl(2*(np.cumsum(205+26*np.sin(tau*2.6*k)+9*np.sin(tau*11*k))/sr%1)-1,2600)*np.sin(np.pi*k/1.1)**.8*(.6+.4*np.sin(tau*1.8*k))*.5)(q(1.1)),
 growl=lambda:(lambda k:fl(np.tanh(3*(2*(np.cumsum(47-10*k)/sr%1)-1)*(1+.7*np.sin(tau*21*k))),520)*np.sin(np.pi*k/1.3)**.8*1.1)(q(1.3)),
 knock=lambda:np.concatenate([(lambda k:np.tanh(2*(np.sin(tau*(150*k+1.5*(1-np.exp(-k*60))))*np.exp(-k*26)+.4*np.sin(tau*430*k)*np.exp(-k*60))))(q(.24)) for _ in range(3)])*1.5,
 click=lambda:(lambda k:np.sin(tau*1500*k)*np.exp(-k*160)+.8*fl(nz(.09),4200)*np.exp(-k*95))(q(.09))*1.5,
 powerd=lambda:(lambda k:fl(2*(np.cumsum(190*np.exp(-k*2.6)+24)/sr%1)-1,1100)*np.exp(-k*2.2))(q(1.3))*1.0,
 riser=lambda:(lambda k:fl(nz(1.4),4000)*k**2.5*.5+sum(np.sin(tau*hz(m)*q(1.4)) for m in(72,79,84))*k**2*.12)(q(1.4)/1.4))
for l,w,o,nm,g in ST.FX: add(F,FXS[nm](),L[l]['w'][min(w,len(L[l]['w'])-1)][1]+o,.22*g,R.uniform(-.25,.25))
# automatic layer from the director's cut list: swishes on cuts, booms on loud close-ups, steps, rising tension
import glob,re
EM=getattr(ST,'EMO',{});near=[L[l]['w'][min(w,len(L[l]['w'])-1)][1]+o for l,w,o,_,_ in ST.FX];P_=lambda t,nm,g,r=.22:None if any(abs(t-x)<r for x in near) else add(F,FXS[nm](),t,.22*g,R.uniform(-.4,.4))
CU=sorted((json.load(open(f)) for f in glob.glob(O+'cut_*.json')),key=lambda c:c['a']);soft=('sad','cry','warm','low','sigh')
for c in CU:
    e=EM.get(c['line'],'plain')
    if c['a']>0 and e not in soft: P_(c['a']/24-.12,'swish',.75)
    if c['cut']:
        e=c['emo']
        if e in('angry','shout','scared','hype'): P_(c['cut']/24-.03,'hit',.85 if e in('angry','shout') else .5,.12);P_(c['cut']/24-.14,'swish',.8,.05)
        elif e not in soft: P_(c['cut']/24-.10,'swish',.5)
add(F,FXS['hit'](),L[0]['w'][min(2,len(L[0]['w'])-1)][1]-.02,.22*1.1)                                   # IN THIS *TOWN*
for i,l in enumerate(L):
    e=EM.get(i,'plain');p=EM.get(i-1,'plain') if i else ''
    if e=='scared' and p!='scared' and i>1: P_(l['t0']-1.35,'riser',.42,.05)
    if e=='sigh': P_(l['t0']-.25,'sigh_',.6)
    if re.search(r'\b(ran|run|runs|walked|walk|followed)\b',l['text'].lower()): [add(F,FXS['stepf'](),l['t0']+j*(.17 if 'ran' in l['text'] else .30),.20) for j in range(int((l['t1']-l['t0'])/(.17 if 'ran' in l['text'] else .30)))]
seg=[(0 if i==0 else L[l]['t0']-.12,s) for i,(l,s) in enumerate(ST.MUSIC)]+[(N/sr,'')]
FUN=[(48,(60,64,67)),(45,(60,64,69)),(41,(60,65,69)),(43,(59,65,67))];SAD=[(45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62))];WARM=[(48,(60,64,67,74)),(43,(59,62,67,74)),(45,(60,64,69,72)),(41,(60,65,69,72))]
DARK=[(38,(50,53,57)),(38,(50,53,58)),(34,(50,53,58)),(37,(49,52,57))]
for (a,s),(b,_) in zip(seg,seg[1:]):
    bt=dict(fun=.40,soft=.62,sad=.80,warm=.66,dark=.60,chase=.36)[s];c=0;t=a
    while t<b-.05:
        d=bt*4;CH={'fun':FUN,'soft':FUN,'sad':SAD,'warm':WARM,'dark':DARK,'chase':DARK}[s];r,ch=CH[c%4];fit=lambda x,at:x[:max(1,int((b+.5-at)*sr))]*np.minimum(1,np.arange(max(1,min(len(x),int((b+.5-at)*sr))))[::-1]/(.3*sr))
        if s=='dark':                                                          # suspense: deep drone, ticking clock, heartbeat, single piano notes
            k=q(min(d,b-t)+.6);dr_=sum(np.sin(tau*hz(r-12+x)*k)+.45*np.sin(tau*hz(r+x)*k+.6*np.sin(tau*.7*k)) for x in(0,.08))*np.minimum(1,k/.5)*np.minimum(1,(k[-1]-k)/.6);add(M,dr_,t,.070)
            for m in ch: add(M,fit(strings(m,min(d,b-t)),t),t,.050*(.75+.25*(c%2)),.5*np.sign(m%3-1))
            for i in range(8):
                at=t+i*bt/2
                if at>=b: break
                add(M,FXS['tick']()*(.8 if i%2 else 1.),at,.030 if i%2 else .045,.35*(-1)**i)
                if i in(0,1): add(M,kick(),t+i*.24,.20-.07*i)
            for i,m in((1.5,ch[2]+12),(3,ch[1]+12)) if c%2 else ((2,ch[0]+24),):
                if t+i*bt<b: add(M,fit(piano(m,2.6),t+i*bt),t+i*bt,.10,.25)
        elif s=='chase':
            for i in range(16):
                at=t+i*bt/4
                if at>=b: break
                add(M,pizz(r+(12 if i%4==2 else 0),.25),at,.17,-.1);add(M,shaker(),at,.030,.4)
                if i%4==0: add(M,kick(),at,.32)
            for m in ch: add(M,fit(strings(m+12,min(d,b-t)),t),t,.06,.4*np.sign(m%3-1))
        elif s=='fun':
            for i in range(8):
                at=t+i*bt/2
                if at>=b: break
                if i%2==0: add(M,pizz(r+(7 if i%4==2 else 0)),at,.20,-.2);add(M,kick(),at,.16) if i%4==0 else 0
                else: [add(M,pizz(m),at,.075,.3) for m in ch]
                add(M,shaker(),at,.022,.5)
            for i,m in((0,ch[2]+12),(1.5,ch[1]+12),(2,ch[2]+12),(3,ch[0]+24)) if c%2==0 else ((0,ch[0]+24),(1,ch[2]+12),(2.5,ch[1]+12)):
                if t+i*bt<b: add(M,bell(m,.9),t+i*bt,.065,.1)
        else:
            for m in(r,r+12): add(M,fit(piano(m,3.4),t),t,.12,-.15)
            P=(0,1,2,1,3 if len(ch)>3 else 2,2,1,2)
            for i in range(8):
                at=t+i*bt/2
                if at>=b: break
                add(M,fit(piano(ch[P[i]%len(ch)]+(12 if s!='sad' else 0),2.2),at),at,(.085 if i else .11),.2*np.sin(i))
            if s in('sad','warm') and (c>0 or s=='warm'):
                for m in ch[:3]: add(M,fit(strings(m,min(d,b-t)),t),t,.055 if s=='sad' else .085,.35*np.sign(m%3-1))
            if s=='warm': add(M,fit(piano(ch[-1]+12,2.4),t),t,.10,.3);add(M,fit(piano(ch[2]+12,2.4),t+bt*2.5),t+bt*2.5,.08,.3)
        t+=d;c+=1
IR=np.stack([fl(fl(nz(1.8),5000),250,'high')*np.exp(-q(1.8)*3.6) for _ in(0,1)],1);IR/=np.sqrt((IR**2).sum(0));rv=lambda x:np.stack([fftconvolve(x[:,c],IR[:,c])[:N] for c in(0,1)],1)
e=np.sqrt(np.convolve(V**2,np.ones(4800)/4800,'same'));e=np.clip(np.convolve(e,np.ones(7200)/7200,'same')/.07,0,1)[:,None]
for i in {'battery':(5,)}.get(sys.argv[1],()): # whispered lines: voice up, music and effects down
    l=json.load(open(O+'time.json'))['lines'][i];g=np.clip(np.minimum(q(N/sr)[:N]-l['t0']+.25,l['t1']+.25-q(N/sr)[:N])/.2,0,1);V=V*(1+.35*g);M=M*(1-.6*g[:,None]);F=F*(1-.6*g[:,None])
v=V+.10*fl(V,3000,'high');v2=np.stack([v,v],1);X=v2*1.25+.05*rv(v2)+(M+.28*rv(M))*(1.25-.78*e)+(F+.18*rv(F))*(1.05-.50*e);X=np.tanh(X*1.3)/1.3;X[-600:]*=np.linspace(1,0,600)[:,None]
sf.write(O+'mix.wav',X,sr);b=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',b(v*1.25),'music',b(M*1.0),'fx',b(F),'peak',round(float(abs(X).max()),2))
