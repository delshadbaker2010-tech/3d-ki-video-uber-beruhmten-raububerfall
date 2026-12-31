"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.4;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((1.95,4.1,(33,36),1.),(7.4,10.8,(33,34),1.),(13.7,19.3,(33,36),1.),(19.5,24.3,(33,36),1.),(26.8,28.9,(36,38),1.),(30.8,32.0,(33,36),1.),(40.2,42.1,(33,36),1.),(49.25,51.9,(36,38),1.),(58.75,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,1.90,(38,45,50,57),.6,1200),(4.2,7.2,(33,40,45),.55,1100),(10.9,13.55,(41,48,53,57),.5,1200),(24.4,26.6,(33,40,45),.5,900),(29.0,30.7,(41,48,53,57),.5,1200),(32.2,34.1,(33,40,45),.55,900),(34.2,37.9,(38,45,50,57),.5,900),(38.0,40.1,(41,48,53,57),.5,1200),(43.9,47.4,(33,36,40),.5,900),(47.5,49.2,(38,45,50),.5,900),(52.1,58.6,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,1.9,st*4,(38,41,43,44,43,41),.24);bass_walk(10.9,13.5,st*4,(33,36,38,39,38,36),.2);bass_walk(32.2,34.1,st*4,(33,36,38,39,38,36),.2);bass_walk(43.9,47.4,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_emu'];wind(s,s+1.9,.08);add(fx,crickets(1.2),s+.4,.10);stampede(s+1.0,s+1.95,.22);add(fx,boom(1.4),s+2.0,1.4);[quack(s+x,.16) for x in(2.1,2.45,2.8,3.4,3.7)];add(fx,trombone(),s+3.3,.07)
s=S['a_chase'];stampede(s,s+3.1,.42);add(fx,whoosh(.6),s+.05,.5);add(fx,boom(1.2),s+.14,1.);[add(fx,bonk(),s+.5+.33*i,.10) for i in range(6)];add(fx,thud(),s+2.44,1.6)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.12)];add(fx,riser(.9),s+2.55,.28);add(fx,braam(33,.8),s+2.64,.4);crowdy(s,s+3.5,.22)
s=S['b_chat'];add(fx,sparkle(),s+.1,.10);add(fx,pop(),s+.86,.5);[add(fx,pop(),s+1.35+.20*i,.42) for i in range(5)];crowdy(s+1.3,s+2.7,.16)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);stampede(s+.1,s+2.9,.28);add(fx,boom(1.1),s+2.07,1.);[add(fx,pop(),s+2.9+.05*i,.16) for i in range(14)];add(fx,thump(),s+3.92,.8);add(fx,crickets(.8),s+4.6,.12);add(fx,bonk(),s+5.3,.2)
s=S['d_park'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+.1+.07*i,.16) for i in range(15)];add(fx,thump(),s+1.92,.9);add(fx,scratch(),s+2.5,.28);add(fx,boom(1.),s+3.07,.8);add(fx,pop(),s+4.08,.6);add(fx,bonk(),s+4.4,.3);horn(s+4.7,.2)
s=S['e_72'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.1,s+1.6,.42);jetfly(s+.9,s+2.4,.34);add(fx,whoosh(.6),s+1.4,.55);add(fx,boom(1.4),s+2.24,1.4);jetfly(s+2.1,s+3.5,.30)
s=S['e_2'];add(fx,levelup(),s+.08,.16);crowdy(s,s+1.2,.16);add(fx,scratch(),s+1.70,.32);add(fx,thud(),s+1.88,2.);add(fx,trombone(),s+2.1,.07)
s=S['g_inv'];surf(s,s+2.0,.13);add(fx,whoosh(.5),s+.05,.4);[plop(s+.3+.42*i,.25) for i in range(4)];add(fx,scratch(),s+1.1,.2)
s=S['g_cold'];wind(s,s+3.7,.16);add(fx,boom(1.),s+.88,.8);[add(fx,tick(1500+90*(i%3)),s+.9+.055*i,.10) for i in range(36)];[add(fx,bell(1900+160*i,.5),s+2.42+.05*i,.08) for i in range(5)];add(fx,metal(.35,1.9),s+3.05,.5);add(fx,thud(),s+3.05,1.6)
s=S['g_zoo'];add(fx,sparkle(),s+.1,.10);add(fx,crickets(1.2),s+.5,.14);add(fx,scratch(),s+1.03,.28);[(add(fx,boom(1.),s+x,1.),add(fx,pop(),s+x,.4)) for x in(2.24,3.02,3.62)];add(fx,noise(.5,3500,9000),s+2.26,.16);[add(fx,tick(1100),s+3.05+.05*i,.18) for i in range(9)];[add(fx,snap(),s+3.66+.21*i,.30) for i in range(3)]
s=S['g_nope'];add(fx,pop(),s+.07,.5);add(fx,pop(),s+.54,.5);add(fx,whoosh(.7),s+.98,.6);stampede(s+1.0,s+1.65,.26);add(fx,boing(),s+1.0,.16)
s=S['h_call'];[add(fx,bell(1320+120*(i%2),.16),s+.05+.09*i,.10) for i in range(12)];add(fx,whoosh(.5),s+1.66,.5);add(fx,boom(1.2),s+1.86,1.1);add(fx,scratch(),s+2.5,.28);add(fx,crickets(.8),s+2.65,.13)
s=S['h_king'];add(fx,riser(1.2),s+.1,.26);add(fx,braam(33,.9),s+1.55,.4);add(fx,boom(1.4),s+1.76,1.2);add(fx,levelup(),s+2.52,.14);add(fx,thud(),s+3.42,1.8);add(fx,boing(),s+3.6,.16);add(fx,bell(880,.7),s+3.9,.2)
s=S['j_quiet'];wind(s+.2,s+6.4,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),3.),s+2.9,.10);add(fx,bell(m(45),2.6),s+5.80,.13)
s=S['m_end'];crowdy(s+.3,s+3.6,.14);add(fx,bell(880,.7),s+.64,.2);[add(fx,thump(),s+x,.9) for x in(1.30,2.14)];crowdy(s+1.3,s+2.7,.22);add(fx,riser(.5),s+2.64,.2);add(fx,braam(33,.8),s+2.70,.32)
fx*=.62;mus*=.64
master(END-.2,[(1.88,1.96,.05),(30.7,30.79,.05),(40.1,40.18,.05),(51.92,52.05,.06)],comp=.18,duck=.6)
