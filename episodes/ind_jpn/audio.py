"""score + comedy sound design -> mix.wav"""
from gags import *
END=69.1;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((13.14,14.8,(33,34),1.),(18.32,25.3,(33,36),1.),(25.43,31.2,(33,36),1.),(32.2,37.9,(33,36),1.),(65.42,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,5.2,(41,48,53,57),.5,1100),(5.35,6.05,(41,48,53,57),.6,1500),(6.2,9.3,(41,48,53,57),.46,900),(9.45,11.4,(41,48,53,57),.52,1100),(12.0,13.0,(38,45,50,57),.55,1200),(14.9,18.1,(41,48,53,57),.52,1100),(38.0,42.0,(38,45,50,57),.5,1000),(43.7,45.4,(41,48,53,57),.55,1300),(45.55,48.2,(38,45,50,57),.5,1100),(48.8,51.0,(41,48,53,57),.55,1300),(51.2,55.3,(36,43,48,55),.46,800),(55.5,57.45,(36,43,48,55),.55,1100),(57.55,60.7,(41,48,53,57),.62,1600),(60.9,65.3,(33,40,45),.36,420)): bed(a,b,n,g,c)
bass_walk(0.05,5.2,st*4,(38,41,43,44,43,41),.22);bass_walk(6.2,9.0,st*4,(38,41,43,44,43,41),.18);bass_walk(12.0,13.0,st*4,(38,41,43,44,43,41),.22);bass_walk(14.9,18.1,st*4,(38,41,43,44,43,41),.2);bass_walk(38.0,41.9,st*4,(33,36,38,39,38,36),.22);bass_walk(43.7,45.4,st*2,(38,41,43,44,43,41),.2);bass_walk(45.55,48.2,st*4,(38,41,43,44,43,41),.2);bass_walk(55.5,57.45,st*4,(36,39,41,42,41,39),.2);bass_walk(57.55,60.7,st*2,(38,41,43,44,43,41),.22)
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
s=S['a_train'];add(fx,braam(38,.9),s+.05,.34);add(fx,bell(m(69),.9),s+.06,.2);add(fx,bell(m(73),.9),s+.06,.16);wind(s,s+6.0,.18);[(add(fx,thud(),s+.15+.36*i,.55),add(fx,metal(190,.2),s+.20+.36*i,.12)) for i in range(16)];add(fx,boom(1.2),s+1.0,1.);add(fx,scratch(),s+3.45,.3);add(fx,bonk(),s+4.5,.2);ding(s+5.35,.26)
s=S['a_jap'];add(fx,bell(1480,.5),s+.05,.18);add(fx,bell(1240,.5),s+.2,.16);[add(fx,tick(1100),s+.3+.25*i,.26) for i in range(5)];add(fx,whoosh(1.),s+1.55,.7);add(fx,riser(.5),s+1.4,.2);add(fx,boom(1.1),s+1.95,1.);add(fx,thump(),s+3.45,.9);add(fx,bell(98,1.3),s+3.5,.2);add(fx,trombone(),s+4.3,.13);quack(s+5.25,.2)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.66)];add(fx,whoosh(.5),s+.45,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.7,.24);add(fx,boom(1.1),s+1.15,1.)
s=S['b_tea'];add(fx,bell(1480,.3),s+.05,.16);ding(s+.9,.26);add(fx,sparkle(),s+.95,.18);[add(fx,pop(),s+1.72+.16*i,.6) for i in range(5)]
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.55+.08*i,.2) for i in range(9)];[add(fx,tick(900+90*i),s+2.2+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.5,.8);add(fx,whoosh(.7),s+3.4,.7);[add(fx,pop(),s+3.9+.03*i,.16) for i in range(46)];[add(fx,tick(900+90*i),s+4.55+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.45,1.4);add(fx,levelup(),s+6.2,.17);cheer(s+6.2,s+7.0,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.35+.10*i,.6) for i in range(5)];add(fx,thump(),s+2.0,.8);add(fx,whoosh(.7),s+2.45,.7);[add(fx,thud(),s+2.75+.025*i,.35) for i in range(34)];[add(fx,tick(900+90*i),s+2.95+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.4,1.4);add(fx,levelup(),s+4.1,.17);cheer(s+4.1,s+4.8,.22);add(fx,trombone(),s+5.15,.13)
s=S['e_sub'];add(fx,scratch(),s+.02,.34);add(fx,bell(98,1.4),s+.5,.24);[plop(s+2.0+.06*i,.3) for i in range(10)];[add(fx,tick(900+90*i),s+2.45+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.95,.7);[plop(s+3.5+.05*i,.3) for i in range(14)];[add(fx,tick(900+90*i),s+4.05+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.45,1.3);add(fx,sparkle(),s+5.1,.24);cheer(s+5.1,s+6.5,.32);add(fx,levelup(),s+5.85,.17)
s=S['g_sea'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+.9+.03*i,.35) for i in range(26)];add(fx,riser(1.3),s+2.6,.24);add(fx,whoosh(.9),s+3.5,.8);[add(fx,tick(700+25*i),s+3.9+.035*i,.24) for i in range(34)];add(fx,boom(1.5),s+4.12,1.2);surf(s+3.9,s+5.7,.2)
s=S['g_swim'];surf(s,s+1.75,.26);[plop(s+.35+.14*i,.5) for i in range(9)];add(fx,trombone(),s+.5,.13);quack(s+1.05,.24)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.2) for x in(.8,.98,1.16,1.98,2.16,2.34)];ding(s+1.45,.24);add(fx,scratch(),s+2.72,.3);add(fx,bonk(),s+2.95,.26);add(fx,crickets(.4),s+2.9,.2)
s=S['h_chat'];[(add(fx,pop(),s+d,.8),add(fx,bell(1680,.2),s+d+.02,.16)) for d in(.10,.40,.72,1.02)];add(fx,trombone(),s+1.5,.14);quack(s+1.95,.2)
s=S['i_kids'];add(fx,scratch(),s+.04,.2);add(fx,bell(98,1.8),s+.88,.24);add(fx,sparkle(),s+2.65,.24);add(fx,pop(),s+3.2,.6);add(fx,bell(m(57),1.2),s+3.75,.2);add(fx,bell(m(53),1.4),s+3.95,.18);add(fx,whoosh(.8),s+4.4,.5);[flip(s+4.42+.10*i,.34) for i in range(14)];add(fx,riser(1.1),s+5.2,.24)
s=S['i_send'];[add(fx,thump(),s+.1+.30*i,1.) for i in range(5)];add(fx,braam(58,.7),s+1.62,.36);add(fx,braam(63,.5),s+1.72,.24);add(fx,boom(1.3),s+1.35,1.1);cheer(s+.8,s+3.2,.42);add(fx,sparkle(),s+1.4,.24);add(fx,levelup(),s+2.5,.16)
s=S['j_end'];wind(s+.1,s+4.5,.025);add(fx,bell(m(45),3.4),s+.2,.13);add(fx,bell(m(52),3.0),s+1.7,.11);add(fx,bell(m(57),2.6),s+3.15,.12)
s=S['m_end'];crowdy(s+.3,s+3.4,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.58,2.1)];crowdy(s+1.5,s+2.4,.22);add(fx,riser(.5),s+1.9,.2);add(fx,braam(33,.8),s+2.46,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.36,3.5,.06),(5.05,5.3,.1),(6.02,6.12,.05),(9.28,9.42,.08),(11.75,11.92,.08),(18.05,18.27,.08),(25.25,25.38,.06),(31.2,31.38,.08),(36.25,36.42,.1),(37.85,37.95,.05),(41.9,42.04,.08),(45.3,45.5,.08),(48.1,48.33,.12),(51.0,51.14,.06),(54.95,55.5,.25),(60.68,60.9,.12),(65.2,65.36,.08)],comp=.18,duck=.6)
