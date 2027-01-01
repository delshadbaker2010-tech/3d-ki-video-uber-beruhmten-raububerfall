"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.5;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((8.6,10.3,(33,34),1.),(16.62,22.5,(33,36),1.),(22.66,27.5,(33,36),1.),(29.41,34.85,(33,36),1.),(62.3,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,2.5,(41,48,53,57),.58,1400),(3.15,5.95,(41,48,53,57),.55,1300),(7.28,8.55,(38,45,50,57),.55,1200),(10.4,13.9,(38,45,50,57),.5,1000),(15.6,16.5,(41,48,53,57),.6,1500),(27.6,28.5,(41,48,53,57),.5,1000),(34.95,38.8,(33,36,40),.52,900),(39.8,41.65,(41,48,53,57),.55,1300),(41.75,47.15,(41,48,53,57),.52,1200),(47.3,50.7,(38,45,50,57),.52,1000),(52.5,60.6,(36,43,48,55),.36,520),(60.75,62.1,(33,40,45),.32,420)): bed(a,b,n,g,c)
bass_walk(0.05,2.5,st*4,(38,41,43,44,43,41),.22);bass_walk(3.15,5.9,st*4,(38,41,43,44,43,41),.22);bass_walk(7.28,8.5,st*4,(38,41,43,44,43,41),.2);bass_walk(10.4,13.2,st*4,(38,41,43,44,43,41),.2);bass_walk(15.6,16.5,st*2,(38,41,43,44,43,41),.22);bass_walk(34.95,38.8,st*4,(33,36,38,39,38,36),.22);bass_walk(39.8,41.6,st*4,(38,41,43,44,43,41),.2);bass_walk(41.75,47.1,st*4,(38,41,43,44,43,41),.2);bass_walk(47.3,50.7,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_tea'];add(fx,thump(),s+.03,1.);add(fx,boing(),s+.12,.14);ding(s+.35,.26);[add(fx,tick(700+40*i),s+.5+.15*i,.16) for i in range(8)];wind(s+.5,s+2.4,.06);add(fx,sparkle(),s+1.5,.2);add(fx,boom(1.1),s+2.1,.9);add(fx,bonk(),s+2.75,.2)
s=S['a_beer'];add(fx,whoosh(.4),s+.03,.6);[add(fx,thud(),s+.25+.5*i,.45) for i in range(6)];add(fx,riser(.8),s+.5,.2);add(fx,bell(1900,.4),s+1.1,.2);add(fx,sparkle(),s+1.5,.26);cheer(s+1.6,s+2.7,.24);add(fx,scratch(),s+2.72,.34);quack(s+3.2,.24);add(fx,boom(1.2),s+3.18,1.)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.80)];add(fx,whoosh(.5),s+.42,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.7,.24);add(fx,boom(1.1),s+.97,1.)
s=S['b_royal'];add(fx,bell(1480,.3),s+.05,.16);[add(fx,bell(m(x),.8),s+1.1+.13*i,.14) for i,x in enumerate((60,64,67,72))];add(fx,trombone(),s+2.95,.14);add(fx,bell(98,1.4),s+3.65,.24);add(fx,whoosh(.35),s+4.70,.6);add(fx,thump(),s+5.0,.9);add(fx,levelup(),s+5.1,.15);quack(s+5.95,.18)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.3+.05*i,.18) for i in range(18)];[add(fx,tick(900+90*i),s+2.10+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.5,.8);add(fx,whoosh(.7),s+2.85,.7);[add(fx,pop(),s+3.2+.045*i,.16) for i in range(25)];[add(fx,tick(900+90*i),s+3.85+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.3,1.3);add(fx,levelup(),s+4.9,.17);cheer(s+4.9,s+5.95,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,metal(150,.3),s+1.0+.07*i,.14) for i in range(9)];[add(fx,tick(900+90*i),s+1.8+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.4,.7);[add(fx,metal(150,.3),s+2.75+.06*i,.14) for i in range(13)];add(fx,boom(1.4),s+3.6,1.3);add(fx,levelup(),s+4.2,.17);cheer(s+4.2,s+4.9,.24)
s=S['d_cook'];[plop(s+.1+.16*i,.34) for i in range(8)];add(fx,trombone(),s+.5,.14);add(fx,bell(98,1.2),s+1.06,.24);add(fx,riser(.6),s+1.1,.2);add(fx,snap(),s+1.36,.4)
s=S['e_sea'];add(fx,bell(880,.7),s+.05,.2);surf(s,s+5.4,.10);[plop(s+1.35+.3*i,.55) for i in range(2)];add(fx,bell(98,1.0),s+1.5,.26);add(fx,boom(1.4),s+1.85,1.2);add(fx,whoosh(.7),s+2.45,.7);add(fx,crickets(.5),s+2.75,.3);quack(s+3.5,.30);quack(s+3.95,.22);add(fx,trombone(),s+3.9,.11);add(fx,levelup(),s+4.6,.17);cheer(s+4.58,s+5.5,.26)
s=S['g_isl'];add(fx,bell(98,1.8),s+.05,.24);surf(s+.9,s+3.8,.10);add(fx,braam(33,.8),s+1.9,.34);add(fx,whoosh(.6),s+2.3,.6);[add(fx,tick(1100+50*i),s+2.55+.09*i,.3) for i in range(9)];add(fx,pop(),s+3.3,.8)
s=S['g_ferry'];add(fx,bell(98,1.2),s+.05,.3);add(fx,bell(147,1.2),s+.08,.22);add(fx,boom(1.1),s+.25,.9);surf(s,s+2.8,.08);ding(s+1.0,.3);add(fx,bonk(),s+1.75,.24);quack(s+2.15,.24)
s=S['h_deal'];add(fx,bell(880,.7),s+.05,.2);add(fx,riser(.8),s+.3,.2);add(fx,boom(1.2),s+1.3,1.);[flip(s+2.5+.13*i,.45) for i in range(6)];add(fx,thump(),s+3.4,.9);add(fx,pop(),s+4.75,.8);add(fx,sparkle(),s+4.8,.28);cheer(s+4.9,s+5.5,.26)
s=S['h_self'];add(fx,braam(33,.7),s+.05,.3);add(fx,thump(),s+.95,1.);add(fx,whoosh(.35),s+1.45,.6);add(fx,pop(),s+1.8,.9);add(fx,bonk(),s+2.9,.2);add(fx,scratch(),s+3.45,.36);add(fx,crickets(.25),s+3.5,.2);add(fx,boom(1.2),s+4.1,1.1);quack(s+4.55,.26)
s=S['i_truce'];wind(s,s+4.6,.10);add(fx,bell(m(69),2.6),s+.4,.13);add(fx,bell(m(64),2.6),s+1.3,.11);add(fx,boom(1.8),s+1.9,.3);add(fx,bell(m(57),3.),s+3.95,.14)
s=S['i_hand'];wind(s,s+4.,.07);[add(fx,thud(),s+.1+.25*i,.14) for i in range(3)];[add(fx,bell(m(x),2.4),s+.9+.55*i,.12) for i,x in enumerate((60,64,67,72,67))]
s=S['j_end'];wind(s,s+1.5,.07);add(fx,bell(m(60),2.8),s+.1,.12)
s=S['m_end'];crowdy(s+.3,s+3.1,.14);add(fx,bell(880,.7),s+.46,.2);[add(fx,thump(),s+x,.9) for x in(1.14,1.81)];crowdy(s+1.1,s+2.1,.22);add(fx,riser(.5),s+1.65,.2);add(fx,braam(33,.8),s+2.2,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.45,2.6,.07),(3.02,3.13,.06),(5.9,6.0,.08),(7.12,7.25,.06),(10.2,10.35,.06),(13.75,13.95,.1),(16.45,16.55,.05),(22.5,22.6,.05),(28.45,28.6,.08),(29.25,29.35,.05),(32.5,32.66,.1),(34.8,34.92,.06),(38.8,38.9,.08),(41.6,41.7,.05),(47.1,47.2,.05),(50.6,50.88,.12),(51.8,52.0,.1),(62.1,62.28,.07)],comp=.18,duck=.6)
