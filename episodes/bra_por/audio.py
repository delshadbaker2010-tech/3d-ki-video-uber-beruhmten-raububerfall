"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((11.95,14.65,(33,34),1.),(16.7,23.5,(33,36),1.),(23.6,29.3,(33,36),1.),(31.2,35.35,(33,36),1.),(60.75,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,5.25,(41,48,53,57),0.58,1400),(5.35,6.2,(38,45,50,57),0.6,1100),(6.3,9.8,(41,48,53,57),0.58,1500),(9.95,11.85,(33,36,40),0.46,800),(14.75,16.6,(41,48,53,57),0.52,1200),(29.4,31.05,(38,45,50,57),0.54,1100),(35.5,38.1,(38,45,50,57),0.5,1000),(38.2,39.6,(33,36,40),0.44,800),(39.7,43.0,(41,48,53,57),0.54,1200),(43.1,45.75,(41,48,53,57),0.6,1600),(45.9,50.4,(38,45,50,57),0.54,1200),(50.5,52.4,(41,48,53,57),0.56,1300),(52.55,56.2,(33,40,45),0.32,420),(56.3,59.45,(36,43,48,55),0.36,650),(59.5,60.6,(36,43,48,55),0.34,700)): bed(a,b,n,g,c)
bass_walk(0.05,5.25,st*4,(38,41,43,44,43,41),.2);bass_walk(6.3,9.8,st*4,(38,41,43,44,43,41),.2);bass_walk(29.4,31.05,st*4,(38,41,43,44,43,41),.2);bass_walk(39.7,43.0,st*4,(38,41,43,44,43,41),.2);bass_walk(43.1,45.75,st*4,(38,41,43,44,43,41),.2);bass_walk(45.9,50.4,st*4,(38,41,43,44,43,41),.2);bass_walk(50.5,52.4,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_cap'];add(fx,bell(880,.7),s+.05,.18);add(fx,sparkle(),s+.3,.2);add(fx,boing(),s+1.28,.18);add(fx,whoosh(.7),s+1.35,.8);add(fx,boom(1.6),s+2.12,1.35);add(fx,metal(700,.5),s+2.14,.22);cheer(s+2.2,s+3.0,.24);add(fx,whoosh(.6),s+2.98,.6);add(fx,scratch(),s+3.02,.28)
s=S['a_nap'];[add(fx,thud(),s+.05+.31*i,.5) for i in range(4)];add(fx,braam(33,.8),s+.05,.34)
s=S['a_pack'];surf(s,s+3.6,.16);stampede(s,s+2.4,.16);[add(fx,thump(),s+x,.6) for x in(.85,1.02,1.18,1.32,1.46)];quack(s+1.55,.2);add(fx,bell(520,.9),s+1.9,.16);add(fx,whoosh(.9),s+2.58,.9);add(fx,boom(1.3),s+2.62,1.2)
s=S['a_empty'];add(fx,thud(),s+.05,.7);wind(s+.9,s+2.,.2);add(fx,crickets(.8),s+1.15,.3);add(fx,trombone(),s+1.5,.11)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.05,.98)];add(fx,whoosh(.4),s+.58,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.9,.24);add(fx,boom(1.1),s+.08,.9)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.5+.07*i,.18) for i in range(6)];[add(fx,tick(900+90*i),s+2.1+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.72,.7);[add(fx,pop(),s+3.3+.03*i,.13) for i in range(50)];[add(fx,tick(900+90*i),s+4.35+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.03,1.2);add(fx,levelup(),s+5.88,.16);cheer(s+5.88,s+6.8,.22)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.4,s+2.7,.26);[add(fx,tick(900+90*i),s+2.1+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.72,.7);jetfly(s+3.2,s+5.0,.36);[add(fx,tick(900+90*i),s+4.3+.045*i,.26) for i in range(3)];add(fx,boom(1.3),s+4.6,1.1);add(fx,levelup(),s+5.08,.16)
s=S['d_cook'];[add(fx,pop(),s+.1+.11*i,.3) for i in range(14)];add(fx,snap(),s+.3,.1);add(fx,boom(1.2),s+.73,1.1);quack(s+1.35,.22)
s=S['h_nato'];add(fx,bell(880,.7),s+.05,.2);[ding(s+x,.2) for x in(1.02,1.18)];[add(fx,bell(300+14*i,.2),s+1.75+.035*i,.08) for i in range(29)];add(fx,boom(1.3),s+2.35,1.);add(fx,whoosh(.5),s+3.1,.5);add(fx,levelup(),s+3.46,.18)
s=S['h_fine'];flip(s+.1,.3);add(fx,riser(1.2),s+.7,.16);add(fx,boom(1.3),s+2.0,1.1);add(fx,bonk(),s+2.05,.22)
s=S['h_alone'];surf(s,s+1.4,.16);add(fx,whoosh(.5),s+.1,.4);add(fx,crickets(.7),s+.5,.3);add(fx,trombone(),s+.75,.10)
s=S['g_sea'];add(fx,bell(98,1.6),s+.05,.24);add(fx,whoosh(.8),s+.4,.6);surf(s+.6,s+3.3,.16);[add(fx,tick(900+90*i),s+1.15+.045*i,.26) for i in range(3)];add(fx,bell(520,.8),s+2.3,.12)
s=S['g_burn'];surf(s,s+2.6,.14);stampede(s,s+.9,.2);add(fx,boom(1.2),s+1.04,1.1);[add(fx,snap(),s+1.1+.13*i,.12) for i in range(8)];add(fx,boing(),s+1.25,.2);quack(s+2.1,.22)
s=S['i_son'];add(fx,scratch(),s+.02,.3);add(fx,riser(1.6),s+1.1,.2);add(fx,whoosh(.35),s+2.72,.7);add(fx,boom(1.5),s+2.82,1.3);[add(fx,bell(m(x),.5),s+2.9+.12*i,.15) for i,x in enumerate((60,64,67))];add(fx,bonk(),s+3.4,.2);crowdy(s+2.9,s+4.5,.2)
s=S['i_ghost'];[ding(s+.12+.17*i,.16) for i in range(4)];add(fx,boing(),s+.2,.16);add(fx,boom(1.2),s+1.35,1.1);add(fx,trombone(),s+1.38,.12)
s=S['i_dict'];wind(s,s+2.6,.14);add(fx,bell(m(45),3.2),s+.2,.17);[add(fx,thud(),s+1.2+.4*i,.10) for i in range(4)]
s=S['i_run'];wind(s,s+1.1,.12);[add(fx,thud(),s+.1+.22*i,.16) for i in range(5)]
s=S['i_door'];add(fx,bell(m(48),3.),s+.1,.13);[add(fx,thump(),s+.9+.2*i,.35) for i in range(3)];[add(fx,bell(m(x),2.4),s+1.7+.35*i,.14) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];add(fx,bell(m(60),2.6),s+.1,.12)
s=S['m_end'];crowdy(s+.2,s+3.7,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.68,2.4)];crowdy(s+1.6,s+2.9,.22);add(fx,riser(.5),s+2.4,.2);add(fx,braam(33,.8),s+3.0,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.02,2.11,.06),(5.22,5.32,.05),(8.78,8.87,.07),(9.8,9.9,.05),(11.05,11.17,.1),(11.84,11.94,.05),(16.58,16.68,.05),(23.47,23.57,.05),(29.98,30.07,.07),(31.05,31.15,.05),(35.34,35.44,.05),(37.34,37.44,.07),(39.57,39.67,.05),(42.98,43.08,.05),(44.97,45.07,.07),(45.74,45.84,.05),(48.5,48.62,.1),(52.42,52.56,.07),(60.58,60.72,.07)],comp=.18,duck=.6)
