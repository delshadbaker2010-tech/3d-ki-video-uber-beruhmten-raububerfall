"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.05;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.24,8.4,(33,36),1.),(8.5,9.45,(33,34),1.),(12.75,19.45,(33,36),1.),(19.54,22.4,(33,36),1.),(24.5,26.95,(33,36),1.),(27.05,32.4,(36,38),1.),(33.4,36.3,(33,36),1.),(44.1,44.9,(33,36),1.),(48.2,49.75,(33,34),1.),(62.0,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,2.0,(33,36,40),.6,900),(2.05,3.9,(33,40,45),.55,900),(3.98,6.1,(38,45,50,57),.55,1200),(9.55,11.0,(41,48,53,57),.5,1200),(11.05,12.6,(38,45,50),.5,900),(22.5,24.4,(41,48,53,57),.5,1200),(32.5,33.3,(33,40),.4,500),(36.4,39.0,(38,45,50,57),.5,900),(39.1,40.9,(33,36,40),.5,900),(41.05,44.0,(33,36,40),.5,700),(45.0,48.1,(41,48,53,57),.5,1200),(49.9,52.0,(33,36,40),.5,900),(52.1,56.7,(41,48,53,57),.5,1200),(57.0,61.8,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,2.0,st*4,(33,36,38,39,38,36),.22);bass_walk(22.5,24.4,st*4,(38,41,43,44,43,41),.2);bass_walk(41.05,44.0,st*4,(33,36,38,39,38,36),.22);bass_walk(49.9,52.0,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_castle'];wind(s,s+2.,.16);add(fx,bell(m(45),2.2),s+.05,.20);[flip(s+.2+.09*i,.22) for i in range(14)];add(fx,riser(.5),s+.2,.22);add(fx,boom(1.4),s+.70,1.4);add(fx,whoosh(.5),s+.5,.5)
s=S['a_bears'];stampede(s,s+1.3,.34);add(fx,boom(1.6),s+.72,1.6);add(fx,braam(33,.8),s+.74,.36);[add(fx,thump(),s+x,.8) for x in(.15,.4,.62)]
s=S['a_who'];add(fx,scratch(),s+.02,.32);add(fx,boing(),s+.30,.12);add(fx,crickets(.6),s+.75,.10);add(fx,levelup(),s+1.35,.12)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.66)];add(fx,whoosh(.5),s+.44,.65);add(fx,riser(.6),s+1.65,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.24,.4);crowdy(s,s+.95,.24);add(fx,bell(880,.7),s+.3,.2)
s=S['b_pals'];add(fx,sparkle(),s+.1,.10);add(fx,thump(),s+.95,.4);[add(fx,pop(),s+1.55+.16*i,.5) for i in range(6)];[add(fx,bell(1320,.2),s+1.6+.32*i,.08) for i in range(3)];crowdy(s+1.6,s+3.1,.2)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.8+.05*i,.17) for i in range(15)];[add(fx,tick(900+90*i),s+1.92+.09*i,.26) for i in range(4)];add(fx,boom(1.1),s+2.28,1.);add(fx,whoosh(.6),s+2.5,.65);[add(fx,pop(),s+2.95+.05*i,.17) for i in range(14)];[add(fx,tick(900+90*i),s+3.85+.09*i,.26) for i in range(4)];add(fx,thump(),s+4.2,.8);add(fx,scratch(),s+4.70,.30);add(fx,whoosh(.5),s+5.25,.65);add(fx,levelup(),s+5.66,.17);crowdy(s+5.6,s+6.8,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+.9+.07*i,.5) for i in range(11)];[add(fx,tick(900+90*i),s+2.0+.09*i,.26) for i in range(3)];add(fx,boom(1.3),s+2.28,1.2)
s=S['d_dad'];[add(fx,thump(),s+.05+.16*i,.30) for i in range(11)];[add(fx,metal(.12,.8),s+.1+.31*i,.12) for i in range(6)];add(fx,bonk(),s+.55,.24);add(fx,trombone(),s+1.2,.06)
s=S['d_can'];[add(fx,thud(),s+.35+.09*i,.7) for i in range(5)];add(fx,crickets(.7),s+.95,.12);add(fx,tick(1200),s+1.28,.3);add(fx,scratch(),s+1.90,.30);add(fx,boing(),s+2.05,.12)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.7,s+3.2,.46);[add(fx,bell(980,1.),s+x,.09) for x in(2.1,2.48)];add(fx,boom(1.2),s+2.66,1.);add(fx,whoosh(.6),s+3.15,.65);[add(fx,tick(900+90*i),s+4.50+.09*i,.26) for i in range(4)];add(fx,thump(),s+4.85,.9);add(fx,levelup(),s+4.9,.12)
s=S['e_load'];[add(fx,tick(1500),s+.02+.14*i,.30) for i in range(5)];add(fx,bonk(),s+.50,.24)
s=S['g_sea'];add(fx,whoosh(.6),s+.75,.6);add(fx,boom(1.4),s+1.66,1.5);add(fx,riser(.5),s+1.2,.18);add(fx,whoosh(.5),s+2.9,.6);surf(s+3.,s+5.7,.24);[plop(s+3.4+.28*i,.26) for i in range(8)];wind(s+3.2,s+5.7,.14);add(fx,horn(.9) if 0 else thump(),s+4.40,.8)
s=S['g_ice'];wind(s,s+1.95,.34);[add(fx,tick(1700),s+.1+.075*i,.16) for i in range(17)];add(fx,snap(),s+1.46,.7);add(fx,boom(1.2),s+1.47,1.3);add(fx,sparkle(),s+1.5,.18)
s=S['g_climb'];wind(s,s+2.3,.14);[add(fx,thump(),s+.3+.35*i,.4) for i in range(6)];add(fx,crickets(1.),s+1.3,.10);add(fx,riser(.9),s+2.35,.30);add(fx,boom(1.6),s+3.32,1.6);stampede(s+3.3,s+3.95,.40);add(fx,braam(33,.6),s+3.33,.32)
s=S['h_call'];add(fx,bell(880,.7),s+.08,.2);[add(fx,bell(1320+120*(i%2),.16),s+.95+.09*i,.10) for i in range(7)];add(fx,boom(1.),s+1.84,.9);[add(fx,pop(),s+1.78+.04*i,.26) for i in range(30)];add(fx,whoosh(.4),s+2.05,.5);[add(fx,bell(1320+120*(i%2),.16),s+2.28+.09*i,.10) for i in range(6)];add(fx,boom(1.),s+2.96,.9);add(fx,whoosh(.4),s+3.2,.6);add(fx,scratch(),s+3.36,.34);add(fx,boing(),s+3.75,.12);crowdy(s+3.8,s+4.9,.22)
s=S['i_boyle'];add(fx,whoosh(.5),s+.95,.5);add(fx,riser(.9),s+1.25,.30);add(fx,boom(1.4),s+2.22,1.4);add(fx,levelup(),s+2.3,.15);cheer(s+2.3,s+3.2,.22);[add(fx,metal(.25,1.2),s+x,.22) for x in(3.3,3.5)];add(fx,sparkle(),s+3.85,.20);ding(s+4.2,.24);add(fx,metal(.6,.8),s+5.02,.34);cheer(s+5.4,s+6.7,.24)
s=S['j_sky'];jetfly(s+.4,s+4.4,.10);wind(s+.2,s+4.8,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),2.6),s+3.2,.11)
s=S['m_end'];crowdy(s+.3,s+3.9,.14);add(fx,bell(880,.7),s+.8,.2);[add(fx,thump(),s+x,.9) for x in(1.58,2.40)];crowdy(s+1.5,s+3.,.22);add(fx,riser(.5),s+2.62,.2);add(fx,braam(33,.8),s+3.14,.32)
fx*=.58;mus*=.60
master(END-.2,[(6.14,6.24,.05),(17.28,17.40,.05),(32.40,32.50,.04),(40.36,40.50,.05),(44.02,44.12,.03),(56.78,56.92,.06)],comp=.18,duck=.6)
