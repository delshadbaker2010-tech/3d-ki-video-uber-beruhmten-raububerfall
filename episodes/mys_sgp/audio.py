"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.5;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((5.4,6.5,(33,34),1.),(6.6,13.3,(33,36),1.),(13.4,18.7,(33,36),1.),(49.3,55.3,(33,36),1.),(61.05,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,1.88,(33,36,40),0.5,1200),(1.95,5.3,(41,48,53,57),0.62,1600),(5.4,6.5,(38,45,50,57),0.6,1400),(18.8,20.3,(33,36,40),0.58,1500),(20.4,25.7,(38,45,50,57),0.54,1100),(25.85,31.5,(41,48,53,57),0.56,1400),(31.6,37.4,(38,45,50,57),0.56,1400),(37.55,43.1,(33,36,40),0.56,1500),(43.2,46.3,(41,48,53,57),0.5,1200),(46.4,49.2,(33,36,40),0.56,1500),(55.6,60.9,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.05,1.88,st*4,(38,41,43,44,43,41),.2);bass_walk(1.95,5.3,st*4,(38,41,43,44,43,41),.2);bass_walk(18.8,20.3,st*4,(38,41,43,44,43,41),.2);bass_walk(20.4,25.7,st*4,(38,41,43,44,43,41),.2);bass_walk(25.85,31.5,st*4,(38,41,43,44,43,41),.2);bass_walk(31.6,37.4,st*4,(38,41,43,44,43,41),.2);bass_walk(37.55,43.1,st*4,(38,41,43,44,43,41),.2);bass_walk(43.2,49.2,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_road'];[add(fx,whoosh(.5),s+x,.35) for x in(.35,1.0)];add(fx,bell(1250,.2),s+.3,.10)
s=S['a_jets'];jetfly(s+.05,s+1.9,.55);add(fx,boom(1.6),s+1.30,1.45);add(fx,scratch(),s+1.36,.24);jetfly(s+1.1,s+2.9,.42);add(fx,boom(1.1),s+2.35,1.0);quack(s+2.9,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.72)];add(fx,whoosh(.4),s+.38,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.7,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(700+30*i),s+1.5+.06*i,.20) for i in range(10)];add(fx,thump(),s+2.10,.8);add(fx,whoosh(.7),s+2.68,.7);[add(fx,tick(560+9*i),s+3.2+.028*i,.15) for i in range(44)];add(fx,boom(1.4),s+3.86,1.25);add(fx,levelup(),s+5.50,.18);cheer(s+5.50,s+6.1,.3)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.3+.06*i,.26) for i in range(7)];add(fx,thump(),s+1.80,.8);add(fx,whoosh(.7),s+2.26,.6);[add(fx,thud(),s+2.9+.05*i,.20) for i in range(17)];add(fx,boom(1.6),s+3.30,1.4);add(fx,levelup(),s+4.68,.18);cheer(s+4.68,s+5.35,.3)
s=S['d_tiny'];[add(fx,thud(),s+.05+.05*i,.4) for i in range(6)];add(fx,boing(),s+.48,.24);plop(s+1.06,1.0);quack(s+1.2,.24)
s=S['g_tap'];add(fx,bell(98,1.6),s+.05,.24);add(fx,scratch(),s+1.3,.18);add(fx,riser(.7),s+3.3,.26);[add(fx,metal(.15,2),s+4.02+.16*i,.14) for i in range(4)];surf(s+4.4,s+5.4,.34);add(fx,boom(1.4),s+4.46,1.2);add(fx,sparkle(),s+4.5,.2)
s=S['g_price'];add(fx,pop(),s+.1,.5);add(fx,bell(880,.7),s+2.0,.18);ding(s+2.7,.30);add(fx,bell(1760,.5),s+2.74,.14);add(fx,riser(.4),s+3.8,.24);add(fx,boom(1.6),s+4.28,1.4);surf(s+4.3,s+5.6,.22);quack(s+5.0,.24)
s=S['h_toil'];add(fx,scratch(),s+.35,.24);surf(s+1.3,s+2.9,.26);[plop(s+1.7+.28*i,.5) for i in range(5)];add(fx,riser(.5),s+2.9,.18);[plop(s+3.65+.24*i,.45) for i in range(4)];add(fx,boom(1.3),s+4.80,1.15);quack(s+5.3,.26);add(fx,trombone(),s+5.0,.10)
s=S['i_part'];add(fx,bell(880,.7),s+.05,.2);[(add(fx,pop(),s+x,.9),ding(s+x+.04,.16)) for x in(.82,1.52,2.22)];add(fx,sparkle(),s+3.1,.3);cheer(s+3.1,s+4.1,.26);add(fx,scratch(),s+4.26,.30);add(fx,trombone(),s+4.65,.11)
s=S['j_one'];add(fx,boom(1.4),s+.12,1.1);add(fx,sparkle(),s+1.5,.34);[add(fx,bell(m(x),1.2),s+1.6+.18*i,.12) for i,x in enumerate((72,76,79,84))];add(fx,scratch(),s+3.18,.3);add(fx,boom(1.4),s+3.32,1.25);add(fx,trombone(),s+3.8,.12);quack(s+5.4,.24)
s=S['k_jet'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.26);jetfly(s+1.4,s+2.6,.30);add(fx,thump(),s+2.24,.9);add(fx,whoosh(.7),s+2.74,.6);jetfly(s+3.2,s+4.9,.50);add(fx,boom(1.6),s+3.88,1.4);add(fx,levelup(),s+5.0,.24);cheer(s+5.0,s+6.1,.4)
s=S['l_night'];wind(s,s+2.5,.07);surf(s,s+2.5,.06);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+1.3,.10)
s=S['l_lamp'];surf(s,s+2.8,.07);[add(fx,bell(m(x),2.6),s+.2+.45*i,.11) for i,x in enumerate((60,64,67))]
s=S['m_end'];crowdy(s+.1,s+3.3,.14);add(fx,bell(880,.7),s+.24,.2);[add(fx,thump(),s+x,.9) for x in(1.10,1.70)];crowdy(s+.8,s+2.2,.22);add(fx,riser(.4),s+1.95,.2);add(fx,braam(33,.8),s+2.34,.32)
fx*=.55;mus*=.56
master(END-.2,[(1.86,1.98,.10),(5.28,5.42,.06),(6.5,6.62,.06),(12.62,12.76,.08),(13.3,13.42,.05),(16.5,16.62,.13),(18.7,18.82,.06),(20.3,20.42,.05),(24.7,24.84,.14),(25.74,25.86,.06),(29.95,30.07,.13),(31.5,31.62,.08),(35.5,35.62,.08),(37.44,37.56,.06),(43.08,43.2,.06),(46.32,46.46,.12),(49.2,49.32,.05),(53.04,53.16,.13),(55.4,55.56,.06),(60.9,61.05,.07)],comp=.18,duck=.6)
