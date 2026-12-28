"""score + comedy sound design -> mix.wav"""
from gags import *
import gags
# the sounds are written on the clock of the first voice; W() moves them to the timing of the acted voice (warp.json)
WP=json.load(open('warp.json'));_a=[x[0] for x in WP['map']];_b=[x[1] for x in WP['map']];W=lambda t:float(np.interp(t,_a,_b));S={n:t for t,n in WP['cuts']}
raw=gags.add
def add(b,x,at,g=1.,pan=0.): raw(b,x,W(at),g,pan)
_ph,_bd,_bw=phonk,bed,bass_walk
phonk=lambda a,b,*k:_ph(W(a),W(b),*k)
bed=lambda a,b,*k:_bd(W(a),W(b),*k)
bass_walk=lambda a,b,*k:_bw(W(a),W(b),*k)
def long(f): return lambda a,b,*k:f(a,a+W(b)-W(a),*k)
st=60/112/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): raw(fx,riser(d),W(at)-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
def stampede(a,b,g=.5):
    T=a
    while T<b: add(fx,fl(nz(.10),420)*np.exp(-q(.10)*42),T,g*rng.uniform(.5,1),rng.uniform(-.7,.7));T+=rng.uniform(.03,.075)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.35*(-1)**i);T+=r;i+=1
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
def cheer(a,b,g=.2): k=q(b-a);add(fx,env(noise(b-a,500,3200)*(.75+.25*np.sin(tau*3.1*k)),.10,.25),a,g)
def ding(at,g=.3): [add(fx,bell(1760,1.1)+.6*bell(2640,1.1),at+i*.13,g) for i in range(2)]      # ring bell
def slam(at,g=1.): add(fx,metal(.35,1.6),at,.35*g);add(fx,thud(),at,1.5*g)
def jetfly(a,b,g=.4): k=q(b-a);add(fx,noise(b-a,120,2600)*np.sin(np.pi*k/(b-a))**1.3,a,g)
def sob(at,g=.12): k=q(.55);add(fx,np.sin(tau*np.cumsum(520-240*k/.55+26*np.sin(tau*8*k))/sr)*np.sin(np.pi*k/.55)**.7,at,g)
def horn(at,g=.2): k=q(1.4);add(fx,env(fl(sum(np.sign(np.sin(tau*f*k)) for f in(87,110)),420),.08,.4),at,g)
wind,murmur,cheer,jetfly=map(long,(wind,murmur,cheer,jetfly))
# ---- music
for a,b,r,g in((0,10.0,(33,34),1.),(16.4,20.1,(33,36),1.),(23.2,30.1,(38,36),.95),(33.7,43.2,(33,36),.95),(54.95,56.1,(33,34),.8),(58.6,63.0,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((10.06,16.35,(33,40,45),.55,800),(20.1,23.0,(33,34,40),.5,600),(30.2,33.6,(41,48,53,57),.5,1200),(43.3,53.3,(33,34,40),.6,520),(56.6,58.5,(38,45,50,53),.55,900)): bed(a,b,n,g,c)
bass_walk(12.3,16.3,st*4,(38,41,43,44,43,41),.26);bass_walk(43.3,47.3,st*4,(33,36,38,39,38,36),.24);bass_walk(50.1,53.3,st*4,(38,41,43,44,43,41),.22)
T=20.3;d=.6
while T<22.95: add(mus,heart(),T,.9);T+=d;d=max(.30,d*.92)
cutfx()
# ---- sound
def clack(at,g=.2,p=0): k=q(.05);f=rng.uniform(1500,2700);add(fx,(np.sin(tau*f*k)*.6+np.sin(tau*f*1.53*k)*.4+.6*nz(.05))*np.exp(-k*110),at,g,p)
def clatter(a,b,n,g=.2): [clack(a+(b-a)*rng.random()**.8,g*rng.uniform(.4,1),rng.uniform(-.8,.8)) for _ in range(n)]
def siren(a,b,g=.1): k=q(b-a);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(760+330*np.sin(tau*2.6*k))/sr)),1900),.05,.15),a,g)
def engine(a,b,g=.2,f0=55): k=q(b-a);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(f0+14*np.sin(tau*1.3*k))/sr))+.6*nz(b-a),320),.08,.15),a,g)
def skid(at,d=.5,g=.12): k=q(d);add(fx,env((np.sin(tau*np.cumsum(1150-260*k/d+40*np.sin(tau*31*k))/sr)+.5*noise(d,900,3500)),.02,.18),at,g)
def boo(at,g=.14): k=q(1.);add(fx,env(np.sin(tau*np.cumsum(420+170*np.sin(np.pi*k)+16*np.sin(tau*6*k))/sr),.12,.35),at,g)
siren,engine=map(long,(siren,engine))
s=S['a_loot'];stampede(s,s+1.7,.5);clatter(s,s+1.76,40,.22);add(fx,braam(33,1.),s+.02,.3)
s=S['a_face'];add(fx,kaching(),s+.02,.3);add(fx,thump(),s+.24,1.1);clatter(s,s+.9,14,.15)
s=S['b_cap'];add(fx,scratch(),s+.10,.28);add(fx,thud(),s+.32,1.9);add(fx,bonk(),s+.32,.35);add(fx,thump(),s+.74,.8)
s=S['b_cal'];[add(fx,noise(.12,900,6000),s+.06+.13*i,.22) for i in range(3)];add(fx,bell(1318,.9),s+.50,.18)
s=S['c_truck'];engine(s,s+2.8,.34,48);horn(s+.35,.24);jetfly(s,s+2.8,.12)
s=S['c_map'];add(fx,slide(.6,500,1500),s+.12,.08);add(fx,pop(),s+.05,.3);add(fx,pop(),s+.56,.3);add(fx,bell(1568,.7),s+.76,.2)
s=S['d_ghost'];[add(fx,tick(1500),s+.15+.22*i,.32) for i in range(4)];boo(s+.9,.17);add(fx,sparkle(),s+1.3,.05);add(fx,leveldown(),s+1.65,.12)
s=S['e_desert'];wind(s,s+2.5,.34);add(fx,crickets(1.6),s+.2,.05);add(fx,boing(),s+1.55,.16)
s=S['e_sus'];[add(fx,pop(),s+x,.22,p) for x,p in((.12,-.4),(.45,.4),(.80,-.4))];add(fx,thump(),s+1.0,1.2);add(fx,scratch(),s+.98,.12)
s=S['f_cops'];siren(s,s+.85,.10);skid(s+.12,.55,.14);engine(s,s+.8,.3,70)
s=S['f_dip'];siren(s,s+1.5,.08);engine(s,s+1.5,.36,82);skid(s,.35,.12);clatter(s,s+1.5,34,.2)
s=S['f_nope'];add(fx,scratch(),s,.22);add(fx,thump(),s+.12,1.3);add(fx,bonk(),s+.62,.3)
s=S['g_guess'];[add(fx,pop(),s+x,.4,p) for x,p in((.98,-.4),(1.42,0),(1.82,.4))];add(fx,kaching(),s+1.0,.12);boo(s+1.85,.08);[add(fx,thud(),s+x,1.2) for x in(2.3,2.55,2.75)];swell(s+3.0,1.3,.35)
s=S['g_lego'];add(fx,metal(.35,1.4),s+.04,.25);add(fx,boom(1.2),s+.08,1.0);clatter(s+.1,s+1.54,130,.34);add(fx,levelup(),s+.85,.16)
s=S['h_sand'];wind(s,s+2.1,.28);add(fx,whoosh(.8),s,.35);[add(fx,metal(.3,.7),s+x,.07) for x in(.7,1.4)]
s=S['h_aura'];add(fx,leveldown(),s+.35,.24);add(fx,metal(.12,.8),s+.95,.18);clatter(s+.6,s+1.0,8,.12);add(fx,trombone(),s+.45,.10)
s=S['h_big'];cheer(s,s+1.7,.16);add(fx,levelup(),s+.1,.2);clatter(s,s+1.6,18,.12)
s=S['i_susp'];[(add(fx,snap(),s+x,.5),add(fx,noise(.18,2500,9000)*np.exp(-q(.18)*25),s+x,.3)) for x in(.12,.62,1.1)];add(fx,thud(),s+1.68,1.4);add(fx,bell(880,.9),s+1.7,.14)
s=S['j_scale'];add(fx,pop(),s+.15,.3,-.5);add(fx,slide(1.2,1700,600),s+.25,.07);add(fx,metal(.4,1.2),s+1.5,.22);add(fx,thud(),s+1.5,1.7);add(fx,boing(),s+1.72,.22);add(fx,slide(.7,600,1800),s+1.75,.09)
s=S['j_study'];[clack(s+.51+.22*i+.05*j,.30,-.6+.24*i) for i,n in enumerate((2,3,4,6,8,11)) for j in range(n)];add(fx,slide(.5,500,1700),s+1.9,.09);add(fx,kaching(),s+2.27,.22)
s=S['j_bank'];add(fx,slide(.5,1500,500),s+.6,.08);add(fx,thump(),s+1.03,1.2);add(fx,kaching(),s+1.3,.26);[add(fx,noise(.1,1500,7000),s+1.4+.17*i,.08,rng.uniform(-.7,.7)) for i in range(6)]
s=S['k_house'];add(fx,crickets(1.8),s+.05,.05);foot(s+.1,s+1.9,.31,.5);add(fx,braam(33,1.),s+.95,.2)
s=S['k_in'];foot(s,s+1.3,.4,.3);add(fx,tick(2400),s+.05,.4);wind(s,s+2.2,.10);clatter(s+1.2,s+1.6,5,.14)
s=S['l_heads'];add(fx,braam(33,1.3),s+.5,.42);add(fx,boom(1.4),s+.52,.6);add(fx,scratch(),s+.90,.12);swell(s+.5,.5,.25)
s=S['l_sort'];add(fx,bell(1318,.8),s+1.6,.26);add(fx,sparkle(),s+1.6,.05);add(fx,bonk(),s+1.95,.35);add(fx,beep(150,.3),s+1.97,.16);add(fx,trombone()[int(1.0*sr):],s+2.36,.18)
s=S['l_who'];add(fx,crickets(.9),s+.05,.07);add(fx,pipe(),s+.62,.10)
s=S['m_step'];add(fx,slide(1.05,1700,380),s+.15,.10);clack(s+1.22,.7);add(fx,thud(),s+1.22,1.4);k=q(.45);add(fx,env(np.sign(np.sin(tau*np.cumsum(620+320*np.sin(np.pi*k/.45)+18*np.sin(tau*22*k))/sr))*.4,.01,.15),s+1.26,.17)
s=S['m_dmg'];add(fx,noise(1.9,900,5000),s,.10);add(fx,boom(1.3),s+.02,.5);[add(fx,thump(),s+x,1.2) for x in(.64,1.08)];sob(s+.15,.12)
s=S['n_q'];[add(fx,tick(),s+.2+i*.25,.28) for i in range(17)];add(fx,pop(),s+.82,.4,-.5);add(fx,kaching(),s+1.0,.12);add(fx,pop(),s+1.87,.4,.5);clatter(s+1.9,s+2.5,12,.2);ding(s+3.2,.22)
fx*=.58;mus*=.62
master(END-.2,[(W(a),W(b),v) for a,b,v in((22.95,23.15,.03),(47.75,47.93,.05),(54.70,54.92,.05),(56.10,56.16,.1))],comp=.18,duck=.6)
