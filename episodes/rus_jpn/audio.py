"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.3;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((5.7,8.7,(33,34),1.),(11.7,15.2,(36,38),1.),(15.4,20.5,(33,36),1.),(20.65,25.0,(33,36),1.),(26.1,28.5,(36,38),1.),(35.3,38.2,(36,38),1.),(39.9,41.7,(33,36),1.),(44.55,45.7,(33,36),1.),(48.2,50.3,(36,38),1.),(52.0,52.85,(33,36),1.),(59.4,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,2.5,(38,45,50,57),.5,1000),(2.6,4.5,(33,40,45),.5,900),(8.85,11.5,(33,40,45),.55,900),(28.65,31.3,(41,48,53,57),.5,1200),(31.45,32.7,(41,48,53,57),.45,1000),(32.8,34.3,(33,40,45),.4,500),(38.35,39.8,(41,48,53,57),.5,1200),(41.75,44.5,(33,40,45),.5,900),(45.75,48.0,(38,45,50,57),.5,1000),(50.5,51.9,(33,40,45),.45,700),(52.95,59.2,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,2.5,st*4,(33,36,38,39,38,36),.2);bass_walk(28.65,31.3,st*4,(38,41,43,44,43,41),.22);bass_walk(38.35,39.8,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_sign'];wind(s,s+2.4,.10);add(fx,crickets(1.2),s+.7,.08);[add(fx,tick(900+60*(i%2)),s+.3+.4*i,.18) for i in range(5)];add(fx,scratch(),s+2.52,.30);add(fx,boom(1.2),s+2.62,1.1);[add(fx,boing(),s+x,.10) for x in(3.2,3.8)];add(fx,thud(),s+4.56,2.);add(fx,bonk(),s+4.76,.28)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.68)];growl(s+.12,.7,.2);add(fx,riser(.9),s+2.2,.28);add(fx,braam(33,.9),s+2.26,.4);crowdy(s,s+3.1,.22)
s=S['b_stare'];add(fx,pop(),s+.08,.3);growl(s+.3,1.,.18,70);[add(fx,snap(),s+1.3+.21*i,.22) for i in range(7)];add(fx,braam(33,1.),s+1.32,.38)
s=S['b_isl'];surf(s,s+3.6,.12);add(fx,pop(),s+.14,.3);add(fx,thump(),s+1.22,.8);[add(fx,boing(),s+x,.12) for x in(2.1,2.45,2.8,3.15)];add(fx,trombone(),s+2.7,.04)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);stampede(s+.1,s+2.5,.30);add(fx,boom(1.3),s+1.62,1.2);[add(fx,pop(),s+2.65+.05*i,.16) for i in range(12)];add(fx,crickets(1.),s+3.3,.09);add(fx,trombone(),s+4.62,.10)
s=S['d_tanks'];add(fx,bell(880,.7),s+.05,.2);[add(fx,noise(2.4,40,170),s+.1,.30)];stampede(s+.1,s+2.6,.22);add(fx,boom(1.4),s+2.04,1.2);[add(fx,pop(),s+2.85+.18*i,.4) for i in range(3)];quack(s+3.5,.10);add(fx,bonk(),s+4.26,.28)
s=S['d_swim'];add(fx,thud(),s+.06,2.2);plop(s+.10,.55);quack(s+.55,.14);surf(s,s+2.6,.14);[drop(s+1.0+.13*i,.20) for i in range(12)];add(fx,trombone(),s+1.6,.09)
s=S['g_plan'];add(fx,pop(),s+.1,.35);[add(fx,tick(700+40*i),s+1.35+.10*i,.30) for i in range(7)];add(fx,pop(),s+2.06,.4);add(fx,scratch(),s+2.26,.2);add(fx,crickets(.4),s+2.35,.08)
s=S['g_wait'];surf(s,s+1.3,.09);coo(s+.35,.12);[add(fx,snap(),s+x,.07) for x in(.95,)];add(fx,bell(1760,.8),s+.62,.12)
s=S['g_boo'];surf(s,s+1.5,.05);[add(fx,bell(980,1.1),s+x,.10) for x in(.25,1.0)];add(fx,riser(.5),s+1.60,.25);add(fx,boom(1.6),s+1.64,1.8);plop(s+1.66,.7);add(fx,braam(40,.6),s+1.66,.3)
s=S['e_jet'];wind(s,s+1.,.2);jetfly(s+.1,s+1.6,.42);add(fx,whoosh(.6),s+.8,.55);add(fx,boom(1.1),s+.42,.9);jetfly(s+1.5,s+2.9,.28);add(fx,levelup(),s+1.6,.17);add(fx,sparkle(),s+2.1,.12)
s=S['h_usa'];[add(fx,bell(1320+120*(i%2),.16),s+.05+.09*i,.10) for i in range(4)];add(fx,whoosh(.3),s+1.6,.5);add(fx,boom(1.2),s+1.86,1.1);crowdy(s+1.85,s+2.6,.3);add(fx,thud(),s+2.70,1.2);add(fx,snap(),s+2.72,.4);add(fx,bell(2200,.6),s+2.85,.12)
s=S['h_nk'];[add(fx,bell(1320+120*(i%2),.16),s+.05+.09*i,.09) for i in range(4)];add(fx,whoosh(.25),s+1.02,.5);add(fx,braam(33,1.),s+1.24,.42);add(fx,scratch(),s+2.08,.24);add(fx,boom(1.2),s+2.92,1.2);rush(s+2.9,s+3.95,.30);[add(fx,boing(),s+3.05+.25*i,.10) for i in range(3)]
s=S['i_guess'];[add(fx,tick(900+120*(i%2)),s+.1+.2*i,.26) for i in range(10)];add(fx,thump(),s+1.20,1.);add(fx,bell(660,1.2),s+1.22,.16);add(fx,riser(.7),s+2.3,.2)
s=S['i_ship'];horn(s+.1,.26);surf(s,s+3.9,.12);[add(fx,tick(700+80*i),s+.16+.155*i,.36) for i in range(7)];add(fx,boom(1.2),s+1.34,1.1);add(fx,scratch(),s+2.32,.26);add(fx,trombone(),s+2.46,.10);add(fx,thud(),s+3.04,1.6)
s=S['i_win'];add(fx,boom(1.4),s+.06,1.4);crowdy(s,s+.85,.42);add(fx,levelup(),s+.1,.16)
s=S['j_quiet'];wind(s+.2,s+6.1,.035);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),3.),s+2.9,.10);add(fx,bell(m(45),2.6),s+5.97,.13)
s=S['m_end'];crowdy(s+.3,s+3.8,.14);add(fx,thump(),s+.82,.8);add(fx,bell(880,.7),s+1.66,.2);[add(fx,thump(),s+x,.9) for x in(2.26,2.84)];crowdy(s+2.2,s+3.2,.22);growl(s+2.28,.4,.16);add(fx,riser(.5),s+3.18,.2);add(fx,braam(33,.8),s+3.22,.32)
fx*=.56;mus*=.58
master(END-.2,[(4.42,4.52,.05),(25.86,25.98,.05),(34.26,34.38,.05),(52.80,52.94,.06)],comp=.18,duck=.6)
