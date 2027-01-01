"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.0;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.25,7.8,(33,34),1.),(7.86,13.85,(33,36),1.),(48.1,53.6,(33,36),1.),(60.4,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.05,(41,48,53,57),0.6,1600),(3.12,4.84,(33,36,40),0.56,1400),(4.9,6.15,(38,45,50,57),0.6,1400),(13.95,17.6,(41,48,53,57),0.56,1400),(17.66,20.15,(38,45,50,57),0.6,1600),(20.25,25.05,(33,36,40),0.5,1000),(25.15,28.95,(38,45,50,57),0.54,1100),(29.05,32.35,(33,40,45),0.34,500),(32.45,36.7,(41,48,53,57),0.56,1300),(36.8,38.05,(33,36,40),0.6,1600),(38.15,41.0,(33,36,40),0.52,1200),(41.1,46.55,(38,45,50,57),0.56,1300),(46.65,48.0,(41,48,53,57),0.6,1600),(53.75,60.2,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.05,3.05,st*4,(38,41,43,44,43,41),.2);bass_walk(3.12,4.84,st*4,(38,41,43,44,43,41),.2);bass_walk(13.95,17.6,st*4,(38,41,43,44,43,41),.2);bass_walk(17.66,20.15,st*4,(38,41,43,44,43,41),.2);bass_walk(20.25,25.05,st*4,(38,41,43,44,43,41),.2);bass_walk(32.45,36.7,st*4,(38,41,43,44,43,41),.2);bass_walk(36.8,38.05,st*4,(38,41,43,44,43,41),.2);bass_walk(41.1,46.55,st*4,(38,41,43,44,43,41),.2);bass_walk(46.65,48.0,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_roof'];[add(fx,metal(180,.15),s+.05+.16*i,.10) for i in range(18)];add(fx,bell(1400,.6),s+.25,.2);add(fx,bell(1400,.6),s+.5,.2);wind(s,s+3.,.10);add(fx,riser(.5),s+1.9,.2);add(fx,boom(1.4),s+2.48,1.2);cheer(s+2.5,s+3.05,.24)
s=S['a_gift'];add(fx,riser(.6),s+.1,.18);add(fx,pop(),s+.74,.9);add(fx,levelup(),s+.85,.2);cheer(s+.9,s+1.75,.26);add(fx,sparkle(),s+1.,.24)
s=S['a_what'];add(fx,whoosh(.3),s+.02,.6);add(fx,boom(1.1),s+.18,1.2);add(fx,boing(),s+.5,.18);add(fx,scratch(),s+.95,.2)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.05,.70)];add(fx,whoosh(.4),s+.34,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.03,.4);crowdy(s,s+.68,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.03,.2);[add(fx,tick(700+40*i),s+1.55+.06*i,.24) for i in range(9)];[add(fx,tick(900+90*i),s+2.25+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.85,.7);[add(fx,tick(600+8*i),s+3.5+.022*i,.14) for i in range(60)];stampede(s+3.5,s+5.3,.16);add(fx,boom(1.4),s+4.83,1.2);add(fx,levelup(),s+5.46,.16);cheer(s+5.46,s+6.,.2)
s=S['d_us'];add(fx,bell(880,.7),s+.04,.2);jetfly(s+.1,s+1.6,.16);[add(fx,metal(220,.12),s+.1+.14*i,.07) for i in range(25)];add(fx,thud(),s+2.48,1.);add(fx,sparkle(),s+2.6,.2);quack(s+3.45,.18)
s=S['d_jp'];add(fx,riser(.8),s+.1,.22);jetfly(s+.6,s+2.1,.40);add(fx,boom(1.3),s+1.22,1.2);add(fx,levelup(),s+2.08,.18);cheer(s+2.08,s+2.5,.22)
s=S['d_gift'];add(fx,bell(1400,.5),s+.1,.14);add(fx,sparkle(),s+1.2,.2);add(fx,pop(),s+1.76,.7);jetfly(s+2.5,s+3.6,.30);add(fx,scratch(),s+2.9,.22);add(fx,trombone(),s+3.95,.13);quack(s+4.5,.2)
s=S['g_ocean'];add(fx,bell(98,1.6),s+.05,.24);surf(s+.2,s+3.8,.22);add(fx,whoosh(.9),s+1.,.7);add(fx,boom(1.3),s+2.02,1.);plop(s+3.1,.4);add(fx,crickets(.5),s+3.3,.16)
s=S['g_sub'];surf(s,s+1.8,.08);[add(fx,bell(620,1.1),s+x,.10) for x in(.3,1.5,2.5)];add(fx,crickets(.4),s+2.95,.10)
s=S['g_live'];add(fx,scratch(),s+.03,.3);add(fx,bell(1500,.4),s+.25,.2);[add(fx,pop(),s+1.05+.05*i,.28) for i in range(30)];[add(fx,tick(900+90*i),s+1.38+.045*i,.26) for i in range(3)];add(fx,boom(1.3),s+3.11,1.2);add(fx,boing(),s+3.8,.2)
s=S['g_sofa'];add(fx,bonk(),s+.05,.2);[add(fx,pop(),s+.2+.2*i,.5) for i in range(5)];cheer(s+.85,s+1.3,.2);quack(s+1.05,.2)
s=S['h_prom'];add(fx,bell(880,.7),s+.05,.2);add(fx,pop(),s+1.22,.7);add(fx,sparkle(),s+1.6,.28);ding(s+2.3,.2)
s=S['h_vs'];add(fx,whoosh(.4),s+.15,.6);stampede(s+.2,s+2.,.16);add(fx,riser(.9),s+1.2,.2);add(fx,metal(420,.9),s+2.40,.34);add(fx,boom(1.4),s+2.40,1.);add(fx,crickets(.5),s+3.6,.16);add(fx,boom(1.4),s+4.73,1.3);add(fx,scratch(),s+4.3,.24);quack(s+5.2,.2)
s=S['h_brain'];wind(s,s+1.4,.24);[add(fx,pop(),s+.1+.13*i,.34) for i in range(9)];add(fx,bell(1200,.6),s+.48,.3);add(fx,trombone(),s+.75,.11)
s=S['k_car'];add(fx,braam(33,.8),s+.03,.4);add(fx,bell(880,.7),s+.05,.2);[plop(s+x,.5) for x in(2.25,2.45)];add(fx,crickets(.4),s+2.6,.22);add(fx,riser(.7),s+3.05,.24);[plop(s+3.55+.045*i,.22) for i in range(11)];add(fx,boom(1.6),s+3.79,1.35);add(fx,levelup(),s+4.58,.2);cheer(s+4.58,s+5.4,.3)
s=S['l_quiet'];surf(s,s+6.5,.06);add(fx,bell(m(45),3.6),s+.4,.15);add(fx,bell(m(52),3.2),s+2.6,.11);[add(fx,bell(m(x),2.6),s+4.46+.3*i,.11) for i,x in enumerate((60,64,67))]
s=S['m_end'];crowdy(s+.2,s+3.5,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.40,1.94)];crowdy(s+1.4,s+2.4,.22);add(fx,riser(.4),s+2.0,.2);add(fx,braam(33,.8),s+2.44,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.38,2.46,.07),(3.0,3.1,.05),(4.8,4.9,.06),(6.12,6.24,.06),(7.74,7.84,.05),(12.5,12.63,.09),(13.82,13.92,.05),(18.45,18.58,.1),(20.12,20.24,.05),(25.05,25.16,.05),(28.95,29.05,.06),(32.32,32.44,.08),(36.7,36.8,.05),(38.05,38.15,.05),(41.0,41.1,.05),(45.1,45.3,.1),(46.55,46.65,.05),(48.0,48.1,.05),(51.65,51.83,.14),(53.5,53.75,.07),(60.2,60.35,.07)],comp=.18,duck=.6)
