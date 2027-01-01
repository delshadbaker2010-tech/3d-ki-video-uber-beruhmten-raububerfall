"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.9;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((8.66,10.3,(33,34),1.),(17.37,24.0,(33,36),1.),(24.11,28.95,(33,36),1.),(62.5,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.7,(41,48,53,57),.52,1100),(5.75,7.6,(41,48,53,57),.5,1200),(7.7,8.6,(38,45,50,57),.55,1200),(10.4,13.1,(41,48,53,57),.52,1200),(15.35,17.25,(41,48,53,57),.6,1500),(29.05,30.5,(33,36,40),.5,800),(32.1,36.9,(33,36,40),.55,900),(39.0,41.15,(41,48,53,57),.6,1500),(41.27,45.8,(38,45,50,57),.55,1200),(45.95,51.7,(41,48,53,57),.52,1200),(51.85,57.6,(36,43,48,55),.55,1200),(57.8,62.35,(33,40,45),.38,480)): bed(a,b,n,g,c)
bass_walk(0.05,3.7,st*4,(38,41,43,44,43,41),.22);bass_walk(5.75,7.6,st*4,(38,41,43,44,43,41),.2);bass_walk(7.7,8.6,st*4,(38,41,43,44,43,41),.22);bass_walk(10.4,13.1,st*4,(38,41,43,44,43,41),.2);bass_walk(15.35,17.25,st*2,(38,41,43,44,43,41),.22);bass_walk(32.1,36.9,st*4,(33,36,38,39,38,36),.24);bass_walk(39.0,41.15,st*2,(38,41,43,44,43,41),.22);bass_walk(41.27,45.8,st*4,(38,41,43,44,43,41),.2);bass_walk(45.95,51.7,st*4,(38,41,43,44,43,41),.2);bass_walk(51.85,57.6,st*4,(36,39,41,42,41,39),.22)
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
s=S['a_zip'];add(fx,bell(880,.9),s+.05,.24);add(fx,metal(240,.5),s+.25,.2);wind(s+.3,s+3.7,.20);add(fx,riser(1.4),s+.5,.2);add(fx,boom(1.2),s+1.45,1.1);add(fx,thump(),s+2.06,.8);add(fx,thump(),s+2.98,.8);[add(fx,tick(1300),s+.4+.11*i,.14) for i in range(28)]
s=S['a_time'];add(fx,thud(),s+.05,1.);[add(fx,tick(900+40*i),s+.35+.055*i,.3) for i in range(17)];add(fx,bell(1480,1.),s+1.3,.26);add(fx,sparkle(),s+.5,.18);add(fx,crickets(.4),s+1.55,.2);add(fx,scratch(),s+1.92,.3);add(fx,bonk(),s+2.4,.2)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.78)];add(fx,whoosh(.5),s+.56,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.08,.4);crowdy(s,s+1.6,.24);add(fx,boom(1.1),s+1.15,1.)
s=S['b_nei'];ding(s+1.06,.26);add(fx,sparkle(),s+1.1,.14)
s=S['b_foot'];crowdy(s,s+3.2,.22);add(fx,bell(1480,.3),s+.12,.18);[add(fx,metal(200,.3),s+1.3+.45*i,.1) for i in range(4)];add(fx,thump(),s+2.7,.9);add(fx,thump(),s+3.03,1.2);add(fx,whoosh(.35),s+3.05,.5);add(fx,boom(1.4),s+3.35,1.4);cheer(s+3.35,s+5.3,.42);add(fx,trombone(),s+4.45,.13)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.3+.08*i,.2) for i in range(8)];[add(fx,tick(900+90*i),s+2.35+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.6,.8);add(fx,whoosh(.7),s+2.8,.7);[add(fx,pop(),s+3.4+.06*i,.18) for i in range(24)];[add(fx,tick(900+90*i),s+4.4+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.84,1.4);add(fx,levelup(),s+5.5,.17);cheer(s+5.5,s+6.65,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.1+.12*i,.6) for i in range(4)];add(fx,thump(),s+1.6,.8);add(fx,whoosh(.7),s+1.92,.7);[add(fx,thud(),s+2.4+.05*i,.45) for i in range(22)];[add(fx,tick(900+90*i),s+2.98+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.3,1.4);add(fx,levelup(),s+4.2,.17);cheer(s+4.2,s+4.9,.24)
s=S['d_cook'];[plop(s+.15+.27*i,.45) for i in range(6)];add(fx,trombone(),s+.55,.15);add(fx,scratch(),s+1.5,.34);add(fx,bell(98,1.2),s+2.0,.24);add(fx,sparkle(),s+2.1,.2);add(fx,braam(33,.6),s+2.1,.26)
s=S['f_hill'];add(fx,bell(98,1.8),s+.1,.26);stampede(s+.5,s+4.8,.34);add(fx,riser(1.6),s+.6,.2);add(fx,thump(),s+2.54,.9);[add(fx,thud(),s+3.7+.24*i,.7) for i in range(5)]
s=S['f_trap'];[(add(fx,boing(),s+x,.16),add(fx,boom(1.0),s+x+.10,1.1),plop(s+x+.16,.4)) for x in(.34,.78,1.24)];add(fx,thud(),s+2.17,1.1);add(fx,boom(1.3),s+2.88,1.2);cheer(s+2.86,s+4.2,.36);add(fx,levelup(),s+3.5,.18)
s=S['h_nato'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.2) for x in(.92,1.08)];[add(fx,pop(),s+1.28+.05*i,.24) for i in range(12)];add(fx,whoosh(.5),s+2.1,.5);ding(s+2.86,.3);add(fx,pop(),s+2.86,.7);add(fx,scratch(),s+3.58,.34);add(fx,crickets(.5),s+3.9,.24);quack(s+4.15,.16)
s=S['h_eng'];[add(fx,bell(1240,.14),s+x,.18) for x in(.1,.26,.42)];add(fx,whoosh(.4),s+1.45,.5);add(fx,boom(1.2),s+1.84,1.1);ding(s+2.5,.3);add(fx,sparkle(),s+2.55,.22);[add(fx,pop(),s+2.7+.2*i,.25) for i in range(6)];add(fx,thump(),s+4.45,1.1);quack(s+4.9,.26);quack(s+5.15,.2)
s=S['i_split'];add(fx,scratch(),s+.04,.24);add(fx,bell(98,1.8),s+.74,.26);add(fx,riser(1.1),s+2.1,.2);add(fx,metal(300,.6),s+2.3,.12);add(fx,boom(1.4),s+3.88,1.4);[add(fx,pop(),s+x,.6) for x in(3.92,4.02)];[quack(s+5.0+.2*i,.18) for i in range(3)];add(fx,bonk(),s+4.94,.22)
s=S['j_cup'];wind(s+.1,s+4.5,.03);add(fx,bell(m(45),3.0),s+.3,.13);add(fx,bell(m(52),2.6),s+1.4,.11);add(fx,bell(m(57),2.4),s+2.46,.12);ding(s+2.48,.14)
s=S['m_end'];crowdy(s+.3,s+3.2,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.27,1.8)];crowdy(s+1.2,s+2.3,.22);add(fx,riser(.5),s+1.75,.2);add(fx,braam(33,.8),s+2.3,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.68,3.76,.06),(5.25,5.62,.12),(14.70,15.02,.12),(23.98,24.06,.04),(30.45,31.95,.3),(36.85,36.95,.06),(41.14,41.22,.04),(44.75,44.9,.08),(45.8,45.9,.06),(51.7,51.78,.05),(57.62,57.74,.06),(62.35,62.46,.06)],comp=.18,duck=.6)
