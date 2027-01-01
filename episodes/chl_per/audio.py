"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((12.88,14.6,(33,34),1.),(17.16,23.4,(33,36),1.),(23.56,29.7,(33,36),1.),(33.87,39.3,(33,36),1.),(62.78,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.0,(41,48,53,57),.58,1400),(3.1,6.9,(38,45,50,57),.5,1000),(7.0,9.8,(41,48,53,57),.52,1100),(10.3,11.55,(41,48,53,57),.6,1500),(11.7,12.8,(38,45,50,57),.55,1200),(14.75,17.05,(41,48,53,57),.5,1100),(29.8,33.1,(41,48,53,57),.52,1200),(40.9,46.6,(33,36,40),.52,900),(46.8,49.5,(41,48,53,57),.55,1300),(50.6,51.4,(41,48,53,57),.5,1200),(52.3,57.4,(33,40,45),.34,420),(57.8,60.6,(36,43,48,55),.42,700),(60.75,62.6,(33,40,45),.34,420)): bed(a,b,n,g,c)
bass_walk(0.05,3.0,st*4,(38,41,43,44,43,41),.22);bass_walk(3.1,6.9,st*4,(38,41,43,44,43,41),.2);bass_walk(7.0,9.6,st*4,(38,41,43,44,43,41),.2);bass_walk(10.3,11.55,st*2,(38,41,43,44,43,41),.22);bass_walk(11.7,12.8,st*4,(38,41,43,44,43,41),.22);bass_walk(14.75,17.05,st*4,(38,41,43,44,43,41),.2);bass_walk(29.8,33.1,st*4,(38,41,43,44,43,41),.2);bass_walk(40.9,46.6,st*4,(33,36,38,39,38,36),.22);bass_walk(46.8,49.5,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_town'];add(fx,thump(),s+.03,1.);[add(fx,metal(260,.25),s+.10+.35*i,.24) for i in range(3)];add(fx,scratch(),s+.60,.3);add(fx,whoosh(.3),s+.62,.5);add(fx,boom(1.3),s+.84,1.2);add(fx,sparkle(),s+.95,.2);ding(s+.95,.24);cheer(s+.95,s+2.6,.24)
s=S['a_drink'];add(fx,bell(880,.5),s+.05,.18);[add(fx,bell(1900,.12),s+1.0+.22*i,.12) for i in range(13)];ding(s+1.5,.24);add(fx,boom(1.1),s+2.5,1.);crowdy(s+2.3,s+3.8,.24);quack(s+3.1,.16)
s=S['a_map'];add(fx,whoosh(.5),s+.05,.5);add(fx,pop(),s+.5,.8);ding(s+.55,.22);add(fx,whoosh(.7),s+1.35,.7);add(fx,bell(98,1.3),s+1.4,.22);add(fx,thump(),s+2.9,1.1);add(fx,pop(),s+3.35,.9);add(fx,levelup(),s+3.4,.16);[quack(s+3.9+.17*i,.16) for i in range(3)]
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.91)];add(fx,whoosh(.5),s+.55,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.7,.24);add(fx,boom(1.1),s+1.1,1.)
s=S['b_beef'];add(fx,bell(1480,.3),s+.05,.16);add(fx,sparkle(),s+.95,.3);add(fx,bell(m(69),1.2),s+1.3,.18);add(fx,bell(m(76),1.2),s+1.45,.14);add(fx,bonk(),s+2.0,.2)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.1+.08*i,.2) for i in range(12)];[add(fx,tick(900+90*i),s+1.95+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.3,.8);add(fx,whoosh(.7),s+2.55,.7);[add(fx,pop(),s+2.9+.06*i,.18) for i in range(17)];[add(fx,tick(900+90*i),s+3.77+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.47,1.4);add(fx,levelup(),s+5.1,.17);cheer(s+5.1,s+6.3,.24)
s=S['d_jets'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.5,s+3.4,.34);[add(fx,tick(900+90*i),s+2.1+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+2.95,1.2);add(fx,whoosh(.7),s+3.5,.7);jetfly(s+4.2,s+5.8,.30);[add(fx,tick(900+90*i),s+4.72+.045*i,.26) for i in range(3)];add(fx,sparkle(),s+5.3,.26);ding(s+5.35,.22)
s=S['d_ship'];[flip(s+.25+.30*i,.5) for i in range(3)];add(fx,thump(),s+.9,1.);add(fx,trombone(),s+1.1,.15);[add(fx,boing(),s+.5+.62*i,.06) for i in range(5)];add(fx,crickets(.8),s+2.1,.24);ding(s+3.42,.3);add(fx,thump(),s+3.42,.9)
s=S['e_sub'];add(fx,bell(880,.7),s+.05,.2);[plop(s+1.0+.10*i,.45) for i in range(4)];add(fx,tick(1100),s+1.9,.3);add(fx,whoosh(.7),s+2.1,.7);[plop(s+2.45+.08*i,.45) for i in range(5)];add(fx,boom(1.4),s+2.8,1.3);add(fx,trombone(),s+3.6,.11);quack(s+3.75,.2);add(fx,levelup(),s+4.52,.17);cheer(s+4.5,s+5.4,.24)
s=S['g_des'];add(fx,bell(98,1.8),s+.05,.26);add(fx,riser(1.3),s+.1,.24);add(fx,braam(33,.9),s+1.5,.4);wind(s+1.5,s+7.3,.20);add(fx,whoosh(.6),s+1.45,.6);add(fx,pop(),s+4.4,.8);quack(s+4.6,.22);quack(s+5.65,.2);add(fx,boom(1.2),s+6.2,1.);add(fx,trombone(),s+6.35,.15)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.2) for x in(.7,.88,1.06)];add(fx,whoosh(.5),s+1.45,.6);add(fx,braam(50,.5),s+1.85,.3);cheer(s+1.9,s+2.7,.2);add(fx,scratch(),s+2.78,.34);wind(s+2.9,s+3.9,.14);add(fx,crickets(.5),s+3.1,.3);add(fx,bonk(),s+4.1,.28);quack(s+4.4,.24)
s=S['i_war'];add(fx,scratch(),s+.04,.14);add(fx,bell(98,2.2),s+.72,.26);surf(s+.3,s+6.2,.14);wind(s+.3,s+6.2,.05);add(fx,boom(1.8),s+3.7,.6);add(fx,bell(m(45),3.0),s+4.95,.16)
s=S['i_save'];surf(s,s+3.,.12);plop(s+.5,.35);plop(s+1.3,.3);add(fx,bell(m(57),2.4),s+.35,.14);add(fx,bell(m(61),2.4),s+1.0,.13);add(fx,bell(m(64),2.6),s+2.06,.16)
s=S['j_end'];surf(s,s+2.0,.08);add(fx,bell(m(45),2.8),s+.1,.14);add(fx,bell(m(52),2.4),s+1.,.11)
s=S['m_end'];crowdy(s+.3,s+3.7,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.67,2.26)];crowdy(s+1.6,s+2.5,.22);add(fx,riser(.5),s+2.0,.2);add(fx,braam(33,.8),s+2.62,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.95,3.08,.06),(5.25,5.45,.08),(6.85,6.98,.06),(9.7,9.84,.1),(10.1,10.28,.1),(11.5,11.65,.07),(17.0,17.11,.05),(23.4,23.5,.05),(29.65,29.78,.06),(33.7,33.83,.06),(36.5,36.62,.1),(39.28,39.38,.05),(40.7,40.84,.1),(46.6,46.76,.07),(49.4,49.5,.08),(50.4,50.6,.15),(51.3,51.5,.1),(56.25,56.42,.15),(62.55,62.72,.07)],comp=.18,duck=.6)
