"""score + comedy sound design -> mix.wav"""
from gags import *
END=69.3;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.12,12.0,(33,34),1.),(16.3,22.7,(33,36),1.),(22.83,28.65,(33,36),1.),(28.77,36.1,(36,38),1.),(65.05,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,5.3,(41,48,53,57),.5,1000),(5.45,8.3,(41,48,53,57),.56,1300),(8.5,10.0,(38,45,50,57),.55,1200),(12.15,15.55,(41,48,53,57),.5,1200),(36.25,41.15,(33,36,40),.55,900),(41.3,44.5,(36,43,48,55),.58,1400),(44.9,52.9,(38,45,50,57),.55,1200),(53.4,56.9,(33,36,40),.5,800),(57.95,60.3,(41,48,53,57),.6,1400),(60.6,64.9,(33,40,45),.38,480)): bed(a,b,n,g,c)
bass_walk(0.05,5.3,st*4,(38,41,43,44,43,41),.22);bass_walk(5.45,8.3,st*2,(38,41,43,44,43,41),.2);bass_walk(8.5,10.0,st*4,(38,41,43,44,43,41),.22);bass_walk(12.15,15.55,st*4,(38,41,43,44,43,41),.2);bass_walk(36.25,41.15,st*4,(33,36,38,39,38,36),.22);bass_walk(41.3,44.5,st*4,(36,39,41,42,41,39),.22);bass_walk(44.9,52.9,st*4,(38,41,43,44,43,41),.2);bass_walk(53.4,56.9,st*4,(33,36,38,39,38,36),.22);bass_walk(57.95,60.3,st*2,(38,41,43,44,43,41),.22)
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
s=S['a_door'];add(fx,bell(880,.9),s+.05,.24);add(fx,thump(),s+.1,1.);add(fx,riser(.9),s+.7,.2);add(fx,boom(1.2),s+1.55,1.1);[(add(fx,boom(1.1),s+x,1.1),add(fx,pop(),s+x+.05,.6)) for x in(3.02,4.32)];cheer(s+4.35,s+5.3,.22)
s=S['a_tax'];[add(fx,thud(),s+.2+.28*i,.35) for i in range(5)];[quack(s+.35+.5*i,.12) for i in range(2)];add(fx,scratch(),s+1.70,.34);add(fx,thump(),s+1.98,.9);add(fx,whoosh(.7),s+2.15,.6);add(fx,metal(160,.5),s+2.2,.16);add(fx,boing(),s+2.88,.24);add(fx,levelup(),s+2.9,.14)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.98)];add(fx,whoosh(.5),s+.76,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.08,.4);crowdy(s,s+1.5,.24);add(fx,boom(1.1),s+.75,1.)
s=S['b_fries'];ding(s+1.0,.26);add(fx,sparkle(),s+2.0,.18);add(fx,pop(),s+2.02,.6);add(fx,riser(1.1),s+2.4,.2);add(fx,braam(33,.7),s+3.56,.42);add(fx,boom(1.3),s+3.56,1.3)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.7+.07*i,.2) for i in range(9)];[add(fx,tick(900+90*i),s+2.5+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.9,.8);add(fx,whoosh(.7),s+2.98,.7);[add(fx,pop(),s+3.5+.07*i,.2) for i in range(17)];[add(fx,tick(900+90*i),s+4.25+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.75,1.4);add(fx,levelup(),s+5.7,.17);cheer(s+5.7,s+6.45,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+.9+.05*i,.5) for i in range(18)];add(fx,boom(1.2),s+1.96,1.2);add(fx,scratch(),s+2.86,.34);add(fx,bell(1480,.5),s+3.48,.24);add(fx,bell(1480,.5),s+3.66,.2);add(fx,whoosh(.5),s+4.0,.6);add(fx,crickets(.4),s+4.4,.24);add(fx,trombone(),s+4.8,.14);add(fx,levelup(),s+5.15,.17)
s=S['e_food'];add(fx,bell(880,.7),s+.05,.2);add(fx,thud(),s+1.9,.8);quack(s+2.1,.2);add(fx,crickets(.4),s+2.45,.2);[(add(fx,thump(),s+x+.1,1.3),add(fx,boom(1.1),s+x+.1,.9),ding(s+x+.15,.22)) for x in(3.56,4.16,4.68)];add(fx,bonk(),s+5.38,.26);add(fx,boom(1.4),s+5.40,1.4);add(fx,bell(740,.5),s+5.75,.26);add(fx,bell(740,.5),s+5.95,.24);cheer(s+5.4,s+7.3,.30);add(fx,levelup(),s+6.65,.17)
s=S['g_flood'];add(fx,whoosh(.9),s+.05,.6);add(fx,riser(1.),s+2.1,.22);surf(s+3.2,s+5.0,.34);add(fx,boom(1.4),s+3.32,1.4);plop(s+3.5,.5);plop(s+3.9,.4);add(fx,boom(1.2),s+4.2,1.)
s=S['g_water'];surf(s,s+3.6,.10);[plop(s+.1+.2*i,.45) for i in range(5)];[plop(s+2.3+.2*i,.25) for i in range(5)];add(fx,bell(98,1.),s+.95,.2);add(fx,metal(90,.8),s+1.36,.30);add(fx,thump(),s+1.38,1.2);add(fx,levelup(),s+2.24,.17);quack(s+2.5,.22);add(fx,sparkle(),s+2.3,.18)
s=S['h_adm'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.2) for x in(.84,1.0,1.16,2.04,2.20,2.36)];add(fx,scratch(),s+3.36,.34);add(fx,boom(1.4),s+3.92,1.4);add(fx,braam(33,.7),s+3.94,.3);[quack(s+4.75+.2*i,.16) for i in range(2)];add(fx,thump(),s+5.1,.8);add(fx,boing(),s+6.92,.22);add(fx,boing(),s+7.4,.2)
s=S['i_1831'];add(fx,scratch(),s+.04,.24);add(fx,bell(98,1.8),s+.84,.26);[add(fx,thump(),s+1.0+.35*i,.55) for i in range(7)];add(fx,whoosh(.5),s+3.3,.5);add(fx,braam(33,.8),s+3.55,.42);add(fx,boom(1.3),s+3.55,1.3);add(fx,bonk(),s+4.62,.24);[add(fx,tick(900),s+4.8+.09*i,.3) for i in range(18)];add(fx,whoosh(.7),s+5.0,.6);add(fx,trombone(),s+6.0,.16)
s=S['j_end'];wind(s+.1,s+4.3,.03);add(fx,bell(m(45),3.0),s+.2,.13);add(fx,bell(m(52),2.6),s+1.4,.11);add(fx,bell(m(57),2.4),s+2.7,.11);ding(s+2.55,.16)
s=S['m_end'];crowdy(s+.3,s+3.8,.14);add(fx,bell(880,.7),s+.52,.2);[add(fx,thump(),s+x,.9) for x in(1.4,2.1)];crowdy(s+1.4,s+2.9,.22);add(fx,riser(.6),s+2.35,.2);add(fx,braam(33,.8),s+2.96,.32)
fx*=.55;mus*=.56
master(END-.2,[(5.34,5.42,.05),(7.05,7.16,.08),(11.68,12.1,.2),(15.55,15.72,.1),(22.7,22.78,.04),(28.66,28.74,.04),(36.1,36.2,.04),(44.5,44.84,.1),(48.08,48.27,.12),(52.95,53.34,.1),(56.85,57.0,.08),(60.4,60.55,.06),(64.9,65.02,.06)],comp=.18,duck=.6)
