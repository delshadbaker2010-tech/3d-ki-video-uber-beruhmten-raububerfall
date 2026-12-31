"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.3;st=60/112/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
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
# ---- music
for a,b,r,g in((5.28,7.6,(33,36),1.),(7.66,8.3,(33,34),1.),(12.85,19.4,(33,36),1.),(19.5,24.4,(33,36),1.),(28.3,33.7,(36,38),1.),(62.15,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.15,(33,36,40),.6,700),(3.25,5.2,(38,45,50,57),.55,1200),(8.4,12.7,(41,48,53,57),.5,1200),(24.5,28.2,(41,48,53,57),.5,1200),(33.85,40.0,(33,36,40),.55,900),(40.1,41.25,(41,48,53,57),.5,1200),(41.4,47.5,(38,45,50,57),.5,1200),(47.65,51.0,(33,36,40),.65,800),(51.15,56.5,(41,48,53,57),.5,1200),(56.7,62.0,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.15,st*4,(33,36,38,39,38,36),.24);bass_walk(8.4,12.7,st*4,(38,41,43,44,43,41),.2);bass_walk(24.5,28.2,st*4,(38,41,43,44,43,41),.2);bass_walk(33.85,40.0,st*4,(33,36,38,39,38,36),.2);bass_walk(47.65,51.0,st*4,(33,36,38,39,38,36),.24);bass_walk(51.15,56.5,st*4,(38,41,43,44,43,41),.2)
cutfx()
def whis(at,d=.5,g=.12): k=q(d);add(fx,env(np.sin(tau*2350*k+3*np.sin(tau*38*k))+.35*nz(d),.02,.06),at,g)
def kickb(at,g=1.): add(fx,thud(),at,1.6*g);add(fx,snap(),at,.35*g)
def crowdy(a,b,g=.16): cheer(a,b,g);murmur(a,b,g*.5)
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
def coo(at,g=.16): k=q(.5);add(fx,env(np.sin(tau*np.cumsum(430+70*np.sin(tau*2.2*k)+12*np.sin(tau*24*k))/sr),.05,.12),at,g)
def baa(at,g=.10): k=q(.6);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-50*k+22*np.sign(np.sin(tau*8*k)))/sr)),1500)*(.7+.3*np.sin(tau*8*k)),.03,.15),at,g)
def rush(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,180,3800)*(.8+.2*np.sin(tau*2.3*k)),.06,.25),a,g)
def drop(at,g=.2): k=q(.22);add(fx,np.sin(tau*np.cumsum(620+900*k/.22)/sr)*np.exp(-k*15),at,g)
def moo(at,d=.8,g=.14): k=q(d);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(118+34*np.sin(np.pi*k/d))/sr)),720),.10,.25),at,g)
def drop(at,g=.2): k=q(.22);add(fx,np.sin(tau*np.cumsum(620+900*k/.22)/sr)*np.exp(-k*15),at,g)
def surf(a,b,g=.12): k=q(b-a);add(fx,env(noise(b-a,180,2400)*(.55+.45*np.sin(tau*.7*k)),.08,.2),a,g)
def rain(a,b,g=.12): add(fx,env(noise(b-a,1800,8000),.08,.2),a,g);[add(fx,tick(1500+70*(i%7)),a+rng.uniform(0,b-a-.1),.03,rng.uniform(-.7,.7)) for i in range(int((b-a)*14))]
def peng(at,g=.10,f0=410): k=q(.24);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(f0-150*np.abs(k/.24-.4)+30*np.sign(np.sin(tau*34*k)))/sr)),1900),.02,.08),at,g,rng.uniform(-.6,.6))
def colony(a,b,g=.05): [peng(a+x,g*rng.uniform(.5,1),rng.uniform(340,520)) for x in np.arange(0,b-a-.25,.13)]
s=S['a_kebab'];wind(s,s+3.1,.05);[add(fx,metal(.12,2.),s+.25+.35*i,.12) for i in range(5)];add(fx,riser(1.),s+.95,.24);add(fx,boom(1.5),s+2.0,1.5);add(fx,braam(33,.8),s+2.02,.36);[add(fx,boing(),s+2.3+.4*i,.10) for i in range(2)]
s=S['a_war'];[add(fx,boing(),s+.1+.37*i,.13) for i in range(5)];crowdy(s,s+2.,.26);[plop(s+.2+.22*i,.2) for i in range(8)];add(fx,bell(880,.9),s+1.10,.26);add(fx,boom(1.2),s+1.16,1.3);cheer(s+1.2,s+2.,.24)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,.92)];add(fx,whoosh(.5),s+.5,.65);add(fx,riser(.6),s+1.7,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.18,.4);crowdy(s,s+.7,.24);add(fx,bell(880,.7),s+.2,.2)
s=S['b_fam'];add(fx,sparkle(),s+.9,.15);add(fx,levelup(),s+1.35,.12);add(fx,scratch(),s+1.8,.28);[(add(fx,pop(),s+2.30+.28*i,.4),add(fx,bonk(),s+2.40+.28*i,.14)) for i in range(4)];crowdy(s+1.9,s+4.4,.34);add(fx,metal(.5,.9),s+3.5,.3)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.85+.06*i,.18) for i in range(13)];[add(fx,tick(900+90*i),s+2.4+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.7,.8);add(fx,whoosh(.6),s+2.85,.65);[add(fx,pop(),s+3.3+.05*i,.16) for i in range(25)];[add(fx,tick(900+90*i),s+4.86+.045*i,.26) for i in range(4)];add(fx,boom(1.4),s+5.24,1.4);add(fx,levelup(),s+5.85,.17);cheer(s+5.8,s+6.6,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.35+.10*i,.6) for i in range(5)];[add(fx,tick(900+90*i),s+2.4+.045*i,.26) for i in range(3)];add(fx,whoosh(.6),s+2.85,.65);[add(fx,thud(),s+3.3+.03*i,.45) for i in range(30)];add(fx,boom(1.8),s+4.3,1.8);cheer(s+4.3,s+4.95,.24)
s=S['d_sale'];add(fx,riser(.8),s+.3,.2);add(fx,boom(1.2),s+1.66,1.2);add(fx,braam(33,.8),s+1.66,.3);ding(s+2.14,.36);add(fx,thud(),s+2.14,1.);[flip(s+2.2+.12*i,.24) for i in range(10)];add(fx,bonk(),s+2.7,.18);cheer(s+2.2,s+3.7,.2)
s=S['e_money'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(1300+15*i),s+.9+.03*i,.15) for i in range(54)];ding(s+2.6,.28);add(fx,boom(1.4),s+3.15,1.2);add(fx,whoosh(.6),s+3.4,.65);[add(fx,tick(1500+30*i),s+3.8+.03*i,.15) for i in range(15)];add(fx,trombone(),s+4.45,.10);add(fx,levelup(),s+4.96,.2)
s=S['g_drive'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(.6),s+1.4,.2);add(fx,scratch(),s+2.0,.2);[plop(s+2.45+.18*i,.16) for i in range(12)];add(fx,bell(740,.18),s+2.6,.2);add(fx,bell(740,.3),s+2.82,.2);[add(fx,tick(900+90*i),s+2.8+.045*i,.24) for i in range(3)];add(fx,boom(1.),s+4.0,.8);add(fx,whoosh(.5),s+4.0,.4);ding(s+5.75,.2)
s=S['g_car'];wind(s,s+1.3,.10);[add(fx,bonk(),s+.1+.24*i,.13) for i in range(5)];add(fx,bell(740,.16),s+.55,.22);add(fx,bell(740,.4),s+.78,.22)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.8,.55);add(fx,thump(),s+1.5,.9);[add(fx,pop(),s+2.05+.035*i,.18) for i in range(27)];add(fx,whoosh(.5),s+2.45,.6);add(fx,thump(),s+2.8,.9);add(fx,levelup(),s+3.65,.14)
s=S['h_chat'];[ding(s+.08+.22*i,.22) for i in range(4)];add(fx,scratch(),s+.82,.34);add(fx,crickets(.9),s+1.1,.24)
s=S['i_run'];surf(s,s+3.5,.14);add(fx,riser(.9),s+.1,.22);add(fx,boom(1.3),s+.95,1.2);[(add(fx,boom(.9),s+d,.8),plop(s+d+.1,.4)) for d in(1.5,2.0,2.45,2.8)];add(fx,bell(98,1.6),s+2.6,.3);stampede(s+2.4,s+3.4,.16)
s=S['i_hats'];surf(s,s+5.4,.06);add(fx,sparkle(),s+.45,.18);add(fx,flip_(),s+1.2,.0) if 0 else flip(s+1.22,.34);add(fx,pop(),s+1.24,.5);add(fx,levelup(),s+1.86,.13);add(fx,crickets(.5),s+2.9,.12);[(add(fx,pop(),s+3.40+.12*i,.5),add(fx,boing(),s+3.42+.12*i,.12)) for i in range(3)];cheer(s+3.4,s+4.2,.26);add(fx,snap(),s+4.16,.8);add(fx,braam(33,.8),s+4.16,.32)
s=S['j_share'];wind(s+.2,s+5.2,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),2.6),s+3.6,.11)
s=S['m_end'];crowdy(s+.3,s+3.9,.14);add(fx,bell(880,.7),s+.66,.2);[add(fx,thump(),s+x,.9) for x in(1.62,2.40)];crowdy(s+1.6,s+2.9,.22);add(fx,riser(.5),s+2.35,.2);add(fx,braam(33,.8),s+2.88,.32)
fx*=.58;mus*=.60
master(END-.2,[(5.18,5.26,.05),(24.34,24.44,.04),(39.96,40.04,.04),(47.48,47.58,.05),(56.54,56.68,.06),(62.02,62.12,.06)],comp=.18,duck=.6)
