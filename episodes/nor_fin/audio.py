"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.95;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.06,12.5,(33,34),1.),(14.1,21.25,(33,36),1.),(21.4,28.7,(33,36),1.),(28.82,35.1,(33,36),1.),(59.5,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.38,(41,48,53,57),0.58,1400),(3.45,4.75,(33,36,40),0.5,900),(4.85,7.58,(41,48,53,57),0.55,1300),(7.65,9.95,(38,45,50,57),0.52,1000),(12.6,14.0,(41,48,53,57),0.52,1200),(35.2,37.3,(33,36,40),0.52,900),(37.42,40.15,(41,48,53,57),0.6,1600),(40.25,42.2,(41,48,53,57),0.6,1600),(42.3,47.8,(38,45,50,57),0.53,1200),(48.0,52.4,(33,40,45),0.32,420),(52.5,56.5,(33,40,45),0.3,420),(56.65,59.4,(36,43,48,55),0.38,700)): bed(a,b,n,g,c)
bass_walk(0.05,3.38,st*4,(38,41,43,44,43,41),.2);bass_walk(4.85,7.58,st*4,(38,41,43,44,43,41),.2);bass_walk(7.65,9.95,st*4,(38,41,43,44,43,41),.2);bass_walk(12.6,14.0,st*4,(38,41,43,44,43,41),.2);bass_walk(37.42,40.15,st*4,(38,41,43,44,43,41),.2);bass_walk(40.25,42.2,st*4,(38,41,43,44,43,41),.2);bass_walk(42.3,47.8,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_gift'];add(fx,riser(1.2),s+.2,.2);add(fx,boing(),s+.3,.14);add(fx,whoosh(.3),s+1.45,.6);add(fx,boom(1.6),s+1.73,1.35);add(fx,thud(),s+1.74,1.);add(fx,sparkle(),s+2.62,.28);cheer(s+2.6,s+3.35,.24)
s=S['a_sock'];add(fx,scratch(),s+.02,.36);add(fx,crickets(.6),s+.55,.28);add(fx,trombone(),s+.5,.10)
s=S['a_move'];add(fx,whoosh(.3),s+.02,.4);[add(fx,metal(300+12*i,.12),s+.45+.11*i,.10) for i in range(9)];add(fx,pop(),s+1.5,.9);add(fx,levelup(),s+1.6,.18);cheer(s+1.6,s+2.5,.2)
s=S['a_no'];add(fx,riser(.7),s+.2,.16);add(fx,boom(1.4),s+1.0,1.25);add(fx,bonk(),s+1.03,.24);add(fx,trombone(),s+1.5,.12);quack(s+2.0,.2)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.05,1.14)];add(fx,whoosh(.4),s+.74,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.4,.24);add(fx,boom(1.1),s+.08,.9)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.5+.06*i,.18) for i in range(12)];[add(fx,tick(900+90*i),s+2.72+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+3.4,.7);[add(fx,pop(),s+3.9+.035*i,.14) for i in range(40)];[add(fx,tick(900+90*i),s+5.0+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.1,1.2);add(fx,levelup(),s+6.44,.16);cheer(s+6.44,s+7.25,.22)
s=S['d_gun'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.5+.09*i,.4) for i in range(5)];add(fx,whoosh(.7),s+2.4,.7);[add(fx,thud(),s+3.05+.04*i,.2) for i in range(20)];[add(fx,boom(.7),s+4.02+.17*i,.42) for i in range(4)];add(fx,scratch(),s+4.62,.3);quack(s+5.95,.2);add(fx,levelup(),s+6.52,.16)
s=S['e_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.5,s+3.1,.34);[add(fx,tick(900+90*i),s+2.05+.045*i,.26) for i in range(3)];add(fx,boom(1.2),s+2.62,1.);add(fx,whoosh(.6),s+3.1,.6);[add(fx,tick(620),s+4.2+.18*i,.16) for i in range(8)];add(fx,bonk(),s+5.3,.2);add(fx,levelup(),s+5.78,.16)
s=S['g_snow'];add(fx,bell(98,1.6),s+.05,.24);wind(s+.3,s+2.2,.26);[add(fx,pop(),s+.95+.05*i,.18) for i in range(12)]
s=S['g_ski'];add(fx,whoosh(.35),s+.02,.5);[add(fx,whoosh(.28),s+.2+.42*i,.26) for i in range(6)];wind(s,s+2.8,.12);add(fx,boom(1.2),s+1.7,1.1);cheer(s+1.75,s+2.8,.28)
s=S['g_olym'];[add(fx,bell(m(x),.5),s+.05+.14*i,.16) for i,x in enumerate((60,64,67,72))];add(fx,boom(1.2),s+.8,1.);cheer(s+.8,s+2.,.3);add(fx,sparkle(),s+.85,.26)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[ding(s+x,.2) for x in(.85,1.0)];add(fx,pop(),s+1.9,.7);[ding(s+x,.2) for x in(2.8,2.95)];add(fx,pop(),s+3.6,.7);[add(fx,bell(480,.28),s+4.62+.36*i,.24) for i in range(3)]
s=S['i_north'];wind(s,s+4.5,.16);add(fx,bell(m(45),3.2),s+.2,.17);add(fx,bell(m(52),2.8),s+2.4,.11);[add(fx,thud(),s+2.5+.27*i,.12) for i in range(7)]
s=S['i_burn'];wind(s,s+2.8,.18);[add(fx,snap(),s+.1+.17*i,.09) for i in range(15)];add(fx,bell(m(48),3.),s+.1,.14)
s=S['i_ash'];wind(s,s+1.3,.14);add(fx,bell(m(45),2.4),s+.5,.14)
s=S['i_build'];[add(fx,thud(),s+.1+.24*i,.4) for i in range(5)];[add(fx,bell(m(x),2.4),s+.15+.35*i,.14) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];wind(s,s+1.1,.06);add(fx,bell(m(60),2.6),s+.1,.12)
s=S['m_end'];crowdy(s+.2,s+3.3,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.42,2.06)];crowdy(s+1.3,s+2.5,.22);add(fx,riser(.5),s+2.05,.2);add(fx,braam(33,.8),s+2.6,.32)
fx*=.55;mus*=.56
master(END-.2,[(1.56,1.66,.07),(3.33,3.42,.05),(4.74,4.82,.05),(7.52,7.62,.05),(8.52,8.62,.1),(9.94,10.04,.05),(13.95,14.04,.05),(21.25,21.34,.05),(28.68,28.78,.05),(33.44,33.54,.1),(35.06,35.16,.05),(37.3,37.4,.05),(40.1,40.22,.05),(42.18,42.27,.05),(46.8,46.9,.1),(47.84,47.98,.07),(59.36,59.5,.07)],comp=.18,duck=.6)
