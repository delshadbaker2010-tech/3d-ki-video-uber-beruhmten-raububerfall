"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/112/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.35*(-1)**i);T+=r;i+=1
def stampede(a,b,g=.5):
    T=a
    while T<b: add(fx,fl(nz(.10),420)*np.exp(-q(.10)*42),T,g*rng.uniform(.5,1),rng.uniform(-.7,.7));T+=rng.uniform(.03,.075)
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
def cheer(a,b,g=.16): k=q(b-a);add(fx,env(noise(b-a,500,3200)*(.6+.4*np.sin(tau*2.2*k)),.15,.3),a,g)
def ring(at,g=.16): k=q(.5);add(fx,env((np.sin(tau*1320*k)+np.sin(tau*1660*k))*(np.sin(tau*22*k)>0),.01,.05),at,g)
def bang(at,g=.35,p=0): add(fx,fl(nz(.9),500)*np.exp(-q(.9)*5),at,g,p);add(fx,noise(.7,2500,8000)*np.exp(-q(.7)*4)*(rng.random(int(.7*sr))>.6),at+.05,g*.35,p)
def bla(at,f=170,g=.06): k=q(.13);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(f*(1+.15*np.sin(tau*6*k)))/sr)),900),.01,.04),at,g)
def snore(at,g=.16): k=q(.7);add(fx,env(noise(.7,90,600)*(.5+.5*np.sign(np.sin(tau*27*k)))*np.sin(np.pi*k/.7),.1,.1),at,g)
def digs(a,b,r=.31,g=.5):
    t=a
    while t<b: add(fx,noise(.14,300,2600)*np.exp(-q(.14)*22),t,g);add(fx,metal(.9,.12),t+.02,g*.18);t+=r
def horns(at,f=410,g=.10,p=0): add(fx,env(fl(np.sign(np.sin(tau*f*q(.28)))+np.sign(np.sin(tau*f*1.25*q(.28))),1500),.01,.04),at,g*.6,p)
def siren(a,b,g=.08): k=q(b-a);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(620+240*np.sin(tau*1.5*k))/sr)),2200),.03,.08),a,g)
def money(a,b,g=.25):
    t=a
    while t<b: add(fx,cloth(.06),t,g,rng.uniform(-.5,.5));t+=.09
# ---- music
for a,b,r,g in((0,2.4,(33,33),1.),(12.95,16.2,(33,36),.95),(34.9,36.2,(38,41),.95),(38.9,43.9,(41,38),1.),(51.5,57.9,(33,34),.95),(62.1,66.6,(41,38),1.)): phonk(a,b,st,r,g)
for a,b,n in((5.1,12.9,(38,41,43,44,43,41)),(16.3,25.3,(33,36,38,39,38,36)),(27.5,32.1,(38,41,43,44,43,41)),(57.95,61.9,(33,36,38,39,38,36))): bass_walk(a,b,st*4,n)
for a,b,n,g,c in((2.5,5.0,(41,48,53),.4,900),(25.4,27.4,(33,34,40),.4,600),(32.2,34.8,(33,34,40),.5,700),(36.3,38.8,(33,34,40),.45,600),(43.95,48.4,(38,45,50),.35,900),(48.5,50.3,(33,34,40),.45,650),(50.4,51.3,(41,48,53,57),.6,1500)): bed(a,b,n,g,c)
T=32.2
while T<33.3: add(mus,heart(),T,.9);T+=.36
cutfx()
# ---- gags
s=0;foot(s,s+2.4,.20,.7);money(s,s+2.4,.18);add(fx,thump(),s+.75,1.);add(fx,kaching(),s+.78,.22)
s=S['a_sleep'];[snore(s+.1+i*1.05,.20) for i in range(2)];add(fx,crickets(2.4),s+.1,.05);add(fx,pop(),s+1.35,.25)
s=S['b_globe'];add(fx,whoosh(.8),s,.35);add(fx,thud(),s+.65,1.1);[add(fx,beep(990,.06),s+.8+i*.33,.08) for i in range(2)]
s=S['b_shop'];cheer(s+.75,s+2.65,.16);add(fx,cloth(.15),s+.72,.7);add(fx,pop(),s+.8,.35);add(fx,sparkle(),s+.85,.12)
s=S['b_grass'];add(fx,cloth(.3),s+.02,.5);add(fx,bell(1568,.7),s+.4,.14)
s=S['b_fake'];add(fx,scratch(),s+.15,.35);add(fx,slide(.35,900,250),s+1.15,.12);add(fx,metal(.5,1.),s+1.5,.30);add(fx,bonk(),s+1.5,.3);add(fx,thump(),s+1.5,.8)
s=S['c_dig'];digs(s+.05,s+3.3);add(fx,pop(),s+.9,.25);[add(fx,cloth(.12),s+x,.45) for x in(1.1,2.2)]
s=S['c_len'];foot(s,s+2.,.19,.4);add(fx,slide(.7,300,1100),s+.05,.09);add(fx,thud(),s+.32,1.);add(fx,thud(),s+1.22,1.)
s=S['c_street'];add(fx,fl(nz(2.4),220)*np.minimum(1,q(2.4)/.2),s+.02,.8);[horns(s+x,f,.13,p) for x,f,p in((.3,410,-.4),(.55,410,-.4),(1.5,330,.5),(2.0,470,.1))]
s=S['d_fancy'];add(fx,thud(),s+1.45,1.);[(add(fx,click(),s+2.40+.1*i,1.),add(fx,bell(900+90*i,.3),s+2.41+.1*i,.05)) for i in range(6)]
s=S['d_ac'];add(fx,noise(1.15,600,2600)*np.minimum(1,q(1.15)/.1),s,.12);add(fx,bell(1318,.7),s+.05,.18)
s=S['d_bro'];add(fx,scratch(),s+.02,.35);add(fx,trombone(),s+.75,.14);add(fx,fl(nz(2.),300)*(.6+.4*np.sin(tau*9*q(2.))),s+.05,.25)
s=S['e_bags'];foot(s,s+1.5,.27,.7);[add(fx,cloth(.15),s+x,.4) for x in(.2,.7,1.2)]
s=S['e_nobody'];[add(fx,env(np.sin(tau*(f+18*np.sin(tau*6*q(.2)))*q(.2)),.02,.05),s+.1+i*.24,.05,.4) for i,f in enumerate((1318,1568,1318,1175,1318,1568,1760,1568,1318))];add(fx,pop(),s+.3,.25,-.4);add(fx,bell(1046,.6),s+1.6,.16)
s=S['f_break'];digs(s+.05,s+1.2,.23,.7);add(fx,boom(1.3),s+1.25,1.3);add(fx,noise(.9,150,1700)*np.exp(-q(.9)*4),s+1.25,.7);add(fx,boing(),s+1.5,.2)
s=S['f_vault'];add(fx,kaching(),s+.35,.35);add(fx,sparkle(),s+.4,.16)
s=S['g_guess'];[add(fx,pop(),s+.9+.15*i,.32,(-.5,0,.5)[i]) for i in range(3)];[add(fx,tick(),s+1.4+i*.22,.35) for i in range(5)]
s=S['g_pile'];[add(fx,thud(),s+.05+.05*i,.5) for i in range(6)];money(s+.3,s+3.6,.22);add(fx,kaching(),s+.6,.35);add(fx,kaching(),s+2.25,.30);cheer(s+.2,s+3.6,.08)
s=S['g_used'];add(fx,cloth(.2),s+.05,.5);add(fx,pop(),s+.4,.3)
s=S['h_alarm'];snore(s+.1,.35);add(fx,bell(500,.4),s+.55,.06)
s=S['h_bank'];snore(s+.6,.10);add(fx,noise(.35,1500,6000)*np.sin(np.pi*q(.35)/.35),s+.25,.14);add(fx,pop(),s+.6,.25)
s=S['i_monday'];add(fx,bell(784,1.),s+.1,.16);add(fx,metal(.3,1.4),s+1.0,.25);add(fx,noise(.8,90,700)*np.sin(np.pi*q(.8)/.8),s+1.05,.5)
s=S['i_hole'];add(fx,scratch(),s+.5,.4);add(fx,thump(),s+.6,1.1);add(fx,slide(.25,400,1100),s+1.02,.10);add(fx,slide(.2,1100,400),s+1.68,.10)
s=S['j_perfect'];cheer(s,s+.8,.18);add(fx,bonk(),s+.82,.4);add(fx,beep(180,.28),s+.82,.22)
s=S['j_hard'];siren(s,s+2.3,.05);[add(fx,cloth(.08),s+.1+i*.13,.25) for i in range(16)];add(fx,pop(),s+.95,.3)
s=S['k_five'];siren(s,s+1.95,.10);add(fx,click(),s+.02,1.2);add(fx,thump(),s+.05,1.);add(fx,pop(),s+1.0,.3)
s=S['k_cash'];[add(fx,thud(),s+.08+.1*i,.7) for i in range(3)];add(fx,kaching(),s+.35,.25)
s=S['k_jail'];add(fx,metal(.35,1.4),s+.28,.5);add(fx,boom(1.),s+.28,.8);add(fx,trombone(),s+.6,.12)
s=S['k_never'];wind(s,s+2.5,.20);add(fx,crickets(2.),s+.3,.04);add(fx,thud(),s+1.05,1.)
s=S['l_end'];add(fx,pop(),s+.2,.35,-.5);add(fx,pop(),s+1.0,.35,.5);[add(fx,tick(),s+2.3+i*.22,.2) for i in range(9)];add(fx,bell(1318,1.),s+4.3,.2)
fx*=.85;mus*=.88
master(66.6,[(2.36,2.46,.05),(10.36,10.50,.1),(25.25,25.35,.05),(34.72,34.87,.1),(38.72,38.87,.1),(48.36,48.46,.05),(51.4,51.51,.05),(61.95,62.08,.1)])
