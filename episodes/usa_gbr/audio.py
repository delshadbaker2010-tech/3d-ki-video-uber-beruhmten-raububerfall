"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.3;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((11.25,12.7,(33,34),1.),(15.5,20.95,(33,36),1.),(21.1,27.55,(33,36),1.),(61.42,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.55,(41,48,53,57),0.55,1300),(4.75,7.1,(41,48,53,57),0.58,1400),(7.3,10.0,(38,45,50,57),0.55,1300),(12.8,15.4,(41,48,53,57),0.52,1200),(27.7,33.2,(33,36,40),0.55,1200),(33.45,36.3,(38,45,50,57),0.52,1000),(36.4,38.1,(41,48,53,57),0.58,1500),(38.3,41.7,(33,36,40),0.52,900),(41.95,44.5,(41,48,53,57),0.52,1200),(44.8,47.4,(33,36,40),0.52,1000),(47.6,51.05,(41,48,53,57),0.55,1300),(51.3,54.0,(33,40,45),0.32,420),(54.1,58.4,(36,43,48,55),0.36,650),(58.5,61.2,(33,40,45),0.3,420)): bed(a,b,n,g,c)
bass_walk(0.05,4.55,st*4,(38,41,43,44,43,41),.2);bass_walk(4.75,7.1,st*4,(38,41,43,44,43,41),.2);bass_walk(12.8,15.4,st*4,(38,41,43,44,43,41),.2);bass_walk(27.7,33.2,st*4,(38,41,43,44,43,41),.2);bass_walk(33.45,36.3,st*4,(38,41,43,44,43,41),.2);bass_walk(41.95,44.5,st*4,(38,41,43,44,43,41),.2);bass_walk(44.8,47.4,st*4,(38,41,43,44,43,41),.2);bass_walk(47.6,51.05,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_pig'];add(fx,whoosh(.3),s+.02,.5);add(fx,riser(.9),s+1.5,.18);add(fx,boom(1.4),s+2.8,1.2);add(fx,boing(),s+2.85,.3);[add(fx,tick(500),s+.3+.35*i,.12) for i in range(6)];quack(s+3.9,.2)
s=S['a_shot'];add(fx,whoosh(.25),s+.02,.5);add(fx,riser(.4),s+.2,.2);add(fx,boom(1.2),s+.64,1.2);add(fx,snap(),s+.62,.5);[add(fx,pop(),s+1.0+.09*i,.3) for i in range(9)];add(fx,bonk(),s+1.9,.2)
s=S['a_army'];stampede(s+.2,s+1.6,.3);add(fx,bell(98,1.2),s+.7,.24);add(fx,whoosh(.6),s+1.6,.6);plop(s+1.95,.5);plop(s+2.2,.5);surf(s+1.6,s+2.9,.12);add(fx,boom(1.2),s+2.0,1.)
s=S['a_angel'];[add(fx,bell(m(x),1.2),s+.1+.14*i,.15) for i,x in enumerate((72,76,79,84))];add(fx,sparkle(),s+.72,.28)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.14,1.12)];add(fx,whoosh(.4),s+.72,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.8,.24);add(fx,boom(1.1),s+.84,1.);add(fx,boing(),s+1.9,.14)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.1+.06*i,.18) for i in range(8)];[add(fx,tick(900+90*i),s+2.02+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.7,.7);[add(fx,pop(),s+2.9+.03*i,.13) for i in range(36)];[add(fx,tick(900+90*i),s+3.95+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.1,1.2);add(fx,levelup(),s+5.08,.16);cheer(s+5.06,s+5.55,.22)
s=S['d_sea'];add(fx,bell(880,.7),s+.05,.2);surf(s+.8,s+5.8,.10);plop(s+2.42,.6);plop(s+2.6,.6);ding(s+2.7,.28);add(fx,whoosh(.6),s+3.2,.7);[plop(s+4.0+.055*i,.4) for i in range(11)];add(fx,boom(1.4),s+4.08,1.2);add(fx,scratch(),s+4.68,.34);quack(s+5.45,.22);add(fx,levelup(),s+5.97,.16)
s=S['e_tea'];add(fx,bell(880,.7),s+.05,.2);add(fx,boing(),s+1.0,.2);surf(s,s+5.6,.12);[plop(s+2.6+.11*i,.42) for i in range(24)];[add(fx,whoosh(.15),s+2.0+.22*i,.16) for i in range(11)];add(fx,boom(1.1),s+5.02,1.);add(fx,bonk(),s+5.1,.24)
s=S['e_dinner'];add(fx,whoosh(.35),s+.25,.5);ding(s+.95,.26);add(fx,sparkle(),s+1.9,.2);[add(fx,pop(),s+2.0+.22*i,.34) for i in range(4)];add(fx,boing(),s+2.75,.18)
s=S['e_fire'];add(fx,boom(1.6),s+.12,1.3);wind(s,s+1.85,.24);[add(fx,snap(),s+.1+.13*i,.13) for i in range(13)];add(fx,levelup(),s+1.35,.16);cheer(s+1.35,s+1.85,.2)
s=S['g_hide'];add(fx,bell(98,1.6),s+.05,.24);add(fx,whoosh(.6),s+.72,.6);surf(s+.6,s+3.5,.10);[add(fx,bell(1180,.9),s+x,.13) for x in(1.6,2.3,3.0)];[plop(s+1.6+.22*i,.4) for i in range(4)]
s=S['g_miss'];add(fx,scratch(),s+.05,.36);add(fx,whoosh(.3),s+.85,.5);add(fx,pop(),s+.86,.8);add(fx,riser(.5),s+1.15,.18);add(fx,boom(1.3),s+1.74,1.1);ding(s+1.8,.3);quack(s+2.45,.22)
s=S['g_supp'];[ding(s+x,.16) for x in(.12,.3)];[add(fx,tick(800),s+.5+.09*i,.10) for i in range(10)];add(fx,whoosh(.3),s+1.35,.5);[add(fx,bell(m(x),.5),s+1.95+.15*i,.13) for i,x in enumerate((72,76,79,76))];add(fx,trombone(),s+2.15,.10)
s=S['h_nato'];add(fx,bell(880,.7),s+.05,.2);add(fx,thump(),s+.84,.9);[ding(s+x,.22) for x in(1.66,1.82,2.05,2.21)];add(fx,pop(),s+2.42,.6);add(fx,boom(1.1),s+3.02,.9);add(fx,boing(),s+3.05,.28);quack(s+3.3,.16)
s=S['i_sea'];surf(s,s+2.9,.16);add(fx,bell(m(45),3.2),s+.2,.17);add(fx,boom(1.8),s+1.8,.3);wind(s,s+2.9,.10)
s=S['i_boat'];surf(s,s+4.4,.13);add(fx,bell(m(52),2.8),s+.2,.11);[add(fx,bell(m(x),2.4),s+2.85+.3*i,.13) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];surf(s,s+2.9,.08);wind(s,s+2.9,.07);add(fx,bell(m(45),3.),s+.1,.13);add(fx,bell(m(60),2.8),s+1.8,.11)
s=S['m_end'];crowdy(s+.2,s+3.7,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.5,2.44)];crowdy(s+1.4,s+2.9,.22);add(fx,riser(.5),s+2.5,.2);add(fx,braam(33,.8),s+3.08,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.52,2.62,.07),(4.52,4.62,.05),(7.08,7.2,.05),(10.0,10.12,.1),(11.1,11.22,.07),(15.35,15.46,.05),(20.95,21.04,.05),(27.55,27.64,.05),(33.25,33.34,.05),(38.15,38.24,.05),(41.75,41.86,.1),(43.4,43.5,.1),(44.6,44.7,.05),(47.4,47.5,.05),(51.05,51.2,.07),(61.2,61.38,.07)],comp=.18,duck=.6)
