"""score + comedy sound design -> mix.wav"""
from gags import *
END=68.9;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((5.59,8.23,(33,34),1.),(13.44,19.26,(33,36),1.),(19.38,25.01,(33,36),1.),(27.84,33.22,(33,36),1.),(63.51,65.65,(33,36),1.),(65.77,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,3.06,(33,36,40),0.56,1300),(3.18,5.47,(41,48,53,57),0.58,1500),(8.35,13.32,(38,45,50,57),0.56,1400),(25.13,27.72,(41,48,53,57),0.6,1600),(33.34,36.1,(41,48,53,57),0.58,1500),(36.22,39.27,(33,36,40),0.56,1300),(39.39,43.52,(38,45,50,57),0.56,1400),(43.64,46.41,(41,48,53,57),0.6,1600),(46.53,50.71,(41,48,53,57),0.58,1500),(50.83,54.86,(38,45,50,57),0.58,1500),(55.0,63.4,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,3.06,st*4,(38,41,43,44,43,41),.2);bass_walk(3.18,5.47,st*4,(38,41,43,44,43,41),.2);bass_walk(8.35,13.32,st*4,(38,41,43,44,43,41),.2);bass_walk(25.13,27.72,st*4,(38,41,43,44,43,41),.2);bass_walk(33.34,36.1,st*4,(38,41,43,44,43,41),.2);bass_walk(36.22,39.27,st*4,(38,41,43,44,43,41),.2);bass_walk(39.39,43.52,st*4,(38,41,43,44,43,41),.2);bass_walk(43.64,46.41,st*4,(38,41,43,44,43,41),.2);bass_walk(46.53,50.71,st*4,(38,41,43,44,43,41),.2);bass_walk(50.83,54.86,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_wiz'];wind(s,s+1.,.10);add(fx,riser(.6),s+.65,.28);add(fx,boom(1.7),s+1.30,1.5);add(fx,sparkle(),s+1.32,.16);add(fx,whoosh(.3),s+2.1,.5);add(fx,thud(),s+2.42,.9);add(fx,kaching(),s+2.48,.22)
s=S['a_mag'];[ding(s+.1+.14*i,.10) for i in range(5)];add(fx,riser(.7),s+1.1,.28);add(fx,boom(1.6),s+1.86,1.3);add(fx,sparkle(),s+1.86,.15);add(fx,pop(),s+1.90,.7);add(fx,boing(),s+1.95,.14)
s=S['b_who'];add(fx,thump(),s+.06,1.);add(fx,thump(),s+1.22,1.);add(fx,braam(33,.8),s+1.92,.4);crowdy(s+1.2,s+2.7,.22)
s=S['b_map'];add(fx,scratch(),s+.02,.26);surf(s,s+5.,.12);add(fx,crickets(.8),s+.95,.26);quack(s+1.45,.12);add(fx,trombone(),s+2.9,.11);add(fx,slide(.45),s+3.75,.20);add(fx,boom(1.9),s+4.24,1.8);add(fx,metal(.5,.6),s+4.25,.18);[plop(s+4.3+.08*i,.6) for i in range(6)];cheer(s+4.35,s+5.05,.28)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(600+20*i),s+1.95+.08*i,.20) for i in range(8)];add(fx,whoosh(.5),s+2.75,.5);[add(fx,tick(480+20*i),s+3.75+.08*i,.20) for i in range(9)];add(fx,boom(1.6),s+4.25,1.2);add(fx,levelup(),s+5.32,.18);cheer(s+5.3,s+5.9,.28)
s=S['d_jets'];add(fx,bell(98,1.4),s+.05,.24);jetfly(s+.2,s+1.5,.16);add(fx,metal(.6,.5),s+2.05,.16);add(fx,slide(.35),s+2.08,.10);add(fx,crickets(.8),s+2.62,.28);add(fx,whoosh(.45),s+3.28,.5);add(fx,metal(.6,.5),s+4.02,.16);add(fx,slide(.35),s+4.05,.10);quack(s+4.95,.15);add(fx,trombone(),s+5.1,.10)
s=S['e_pil'];[add(fx,thud(),s+.13+.26*i,.55) for i in range(5)];add(fx,boom(1.6),s+1.42,1.3);[add(fx,thud(),s+1.66+.26*i,.7) for i in range(4)];[add(fx,whoosh(.2),s+.05+.26*i,.35) for i in range(10)];add(fx,boing(),s+1.5,.14);cheer(s+1.4,s+2.7,.26)
s=S['f_sheep'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.95+.06*i,.28) for i in range(8)];add(fx,whoosh(.5),s+3.0,.5);[add(fx,pop(),s+3.75+.035*i,.20) for i in range(38)];stampede(s+3.8,s+5.5,.20);add(fx,boom(1.7),s+4.70,1.4)
s=S['f_cook'];add(fx,levelup(),s+.10,.18);stampede(s,s+2.9,.24);cheer(s,s+1.,.22);add(fx,trombone(),s+1.0,.10);add(fx,boom(1.7),s+2.42,1.4);add(fx,scratch(),s+2.40,.16)
s=S['g_weap'];surf(s,s+3.2,.10);add(fx,sparkle(),s+1.6,.10);add(fx,riser(.5),s+2.05,.26);add(fx,boom(1.8),s+2.54,1.5);[plop(s+2.56+.09*i,.6) for i in range(4)];add(fx,bell(82,1.2),s+.1,.2)
s=S['g_navy'];surf(s,s+4.2,.12);add(fx,braam(33,.9),s+.10,.30);add(fx,bell(98,1.5),s+1.0,.20);add(fx,crickets(.6),s+2.55,.22);add(fx,thud(),s+3.0,1.);add(fx,bonk(),s+3.02,.18);plop(s+3.8,.5)
s=S['g_move'];surf(s,s+2.9,.12);add(fx,slide(.5),s+.1,.16);add(fx,boom(1.7),s+.70,1.5);[plop(s+.8+.1*i,.5) for i in range(5)];cheer(s+.8,s+2.9,.34);ding(s+2.22,.16);add(fx,levelup(),s+2.28,.18)
s=S['h_wiz'];[add(fx,bell(1180,.09),s+.9+.11*i,.12) for i in range(4)];add(fx,bell(880,.7),s+.05,.2);add(fx,sparkle(),s+1.7,.12);add(fx,scratch(),s+2.30,.22);add(fx,riser(.5),s+2.45,.26);add(fx,boom(1.8),s+3.0,1.6);add(fx,thud(),s+3.05,.8);add(fx,trombone(),s+3.6,.12)
s=S['i_gran'];[add(fx,bell(1180,.09),s+.05+.11*i,.12) for i in range(4)];add(fx,pop(),s+1.52,.6);ding(s+1.56,.14);add(fx,riser(.5),s+1.9,.26);stampede(s+2.1,s+3.0,.18);add(fx,boom(1.8),s+2.48,1.5);cheer(s+2.3,s+4.1,.44)
s=S['j_17'];wind(s,s+5.5,.05);add(fx,bell(m(45),3.4),s+1.0,.16);add(fx,bell(m(52),3.),s+3.7,.10)
s=S['j_helm'];wind(s,s+1.5,.05);add(fx,bell(m(45),3.),s+.05,.14)
s=S['k_fl'];wind(s,s+1.5,.05);[add(fx,bell(m(x),2.4),s+.1+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);add(fx,thud(),s+.55,.8);crowdy(s+.2,s+2.3,.24);add(fx,riser(.5),s+1.0,.22);add(fx,boom(1.7),s+1.50,1.5);add(fx,bell(2400,.4),s+1.52,.12);cheer(s+1.5,s+2.3,.34)
s=S['m_end'];crowdy(s+.1,s+2.8,.2);[add(fx,thump(),s+x,.9) for x in(.06,.64)];add(fx,riser(.5),s+.80,.2);add(fx,braam(33,.8),s+1.34,.32)
fx*=.55;mus*=.56
master(END-.2,[(1.3,1.42,0.13),(3.05,3.17,0.06),(5.46,5.58,0.06),(8.22,8.34,0.06),(12.3,12.42,0.13),(13.31,13.43,0.06),(19.25,19.37,0.06),(21.75,21.87,0.13),(24.1,24.22,0.13),(25.0,25.12,0.06),(27.71,27.83,0.06),(33.21,33.33,0.06),(36.09,36.21,0.06),(38.68,38.8,0.13),(39.26,39.38,0.06),(42.25,42.37,0.13),(43.51,43.63,0.06),(46.4,46.52,0.06),(49.38,49.5,0.13),(50.7,50.82,0.06),(54.85,54.97,0.06),(60.41,60.53,0.06),(61.84,61.96,0.06),(63.38,63.5,0.06),(65.64,65.76,0.06)],comp=.18,duck=.6)
