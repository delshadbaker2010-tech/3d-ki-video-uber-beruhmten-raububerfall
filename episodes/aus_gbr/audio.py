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
for a,b,r,g in((7.1,8.6,(33,34),1.),(8.72,15.35,(33,36),1.),(15.5,20.75,(33,36),1.),(43.2,48.35,(33,36),1.),(60.85,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.3,(41,48,53,57),0.6,1600),(4.4,7.0,(33,36,40),0.58,1500),(7.1,8.65,(38,45,50,57),0.6,1400),(20.85,22.65,(33,36,40),0.58,1500),(22.75,26.05,(38,45,50,57),0.54,1100),(26.15,28.3,(33,40,45),0.34,500),(28.45,33.8,(33,36,40),0.6,1600),(33.95,36.6,(41,48,53,57),0.54,1300),(36.75,39.8,(38,45,50,57),0.56,1400),(39.9,43.1,(33,36,40),0.58,1500),(48.5,49.35,(33,40,45),0.34,500),(49.45,53.55,(41,48,53,57),0.58,1500),(53.75,60.7,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.05,4.3,st*4,(38,41,43,44,43,41),.2);bass_walk(4.4,7.0,st*4,(38,41,43,44,43,41),.2);bass_walk(20.85,22.65,st*4,(38,41,43,44,43,41),.2);bass_walk(28.45,33.8,st*4,(38,41,43,44,43,41),.2);bass_walk(33.95,36.6,st*4,(38,41,43,44,43,41),.2);bass_walk(39.9,43.1,st*4,(38,41,43,44,43,41),.2);bass_walk(49.45,53.55,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_fight'];[add(fx,bonk(),s+.17+.70*i,.30) for i in range(5)];crowdy(s,s+4.2,.22);add(fx,boom(1.2),s+1.60,.9);add(fx,riser(.5),s+2.8,.22);add(fx,scratch(),s+3.30,.28);ding(s+3.62,.30);add(fx,crickets(.45),s+3.85,.16)
s=S['a_cup'];add(fx,sparkle(),s+.1,.3);plop(s+.4,.5);[add(fx,pop(),s+1.0+.14*i,.3) for i in range(5)];add(fx,boom(1.2),s+1.92,1.1);quack(s+2.35,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,1.20)];add(fx,whoosh(.4),s+.80,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.75,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(700+40*i),s+1.4+.09*i,.24) for i in range(7)];[add(fx,tick(900+90*i),s+2.30+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.80,.7);[add(fx,tick(620+14*i),s+3.4+.06*i,.18) for i in range(17)];stampede(s+3.4,s+5.1,.16);add(fx,boom(1.4),s+4.38,1.2);add(fx,levelup(),s+5.24,.16);cheer(s+5.24,s+5.9,.2)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.3,s+2.6,.24);add(fx,thump(),s+2.30,.8);add(fx,whoosh(.7),s+2.62,.6);jetfly(s+3.2,s+4.6,.40);add(fx,boom(1.6),s+3.70,1.35);add(fx,levelup(),s+4.68,.18);cheer(s+4.68,s+5.35,.3)
s=S['d_bush'];jetfly(s+.1,s+1.7,.16);add(fx,crickets(.8),s+.1,.14);add(fx,boing(),s+1.02,.2);quack(s+1.5,.22)
s=S['g_sail'];add(fx,bell(98,1.6),s+.05,.24);surf(s+.5,s+3.4,.14);wind(s+.8,s+3.3,.12);add(fx,whoosh(.6),s+.75,.5);add(fx,boom(1.3),s+1.57,1.);[add(fx,tick(620+9*i),s+.95+.09*i,.14) for i in range(24)]
s=S['g_beach'];surf(s,s+2.1,.07);add(fx,crickets(1.1),s+.75,.18);add(fx,whoosh(.5),s+1.0,.22);add(fx,bell(m(33),1.2),s+1.45,.16);add(fx,riser(.5),s+1.72,.20)
s=S['g_bird'];add(fx,whoosh(.25),s+.02,.8);add(fx,boom(1.6),s+.30,1.45);add(fx,bonk(),s+.32,.36);[quack(s+.42+.27*i,.16+.05*(i%3)) for i in range(9)];[add(fx,whoosh(.2),s+.9+.36*i,.24) for i in range(6)];[add(fx,pop(),s+2.97+.03*i,.28) for i in range(8)];ding(s+3.15,.22);add(fx,scratch(),s+4.52,.26);plop(s+4.62,.5);quack(s+5.15,.24)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1250+250*(i%2),.16),s+.68+.07*i,.16) for i in range(13)];add(fx,scratch(),s+1.66,.26);add(fx,crickets(.7),s+1.95,.22)
s=S['h_sick'];surf(s,s+3.1,.10);add(fx,trombone(),s+1.2,.11);[add(fx,bell(620,.14),s+1.8+.3*i,.12) for i in range(3)];add(fx,riser(.5),s+2.65,.24)
s=S['h_shop'];add(fx,boom(1.4),s+.06,1.25);[add(fx,metal(.25,2),s+.25+.33*i,.16) for i in range(4)];cheer(s+.1,s+.8,.22);add(fx,scratch(),s+1.66,.26);quack(s+2.35,.24);add(fx,trombone(),s+2.3,.10)
s=S['k_sub'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.26);[plop(s+.95+.12*i,.24) for i in range(6)];[add(fx,bell(1180,.5),s+x,.10) for x in(1.5,3.0)];add(fx,thump(),s+2.17,.9);add(fx,whoosh(.7),s+2.42,.6);[plop(s+2.98+.06*i,.20) for i in range(9)];add(fx,boom(1.5),s+3.42,1.3);add(fx,levelup(),s+3.90,.18);cheer(s+3.90,s+5.1,.28)
s=S['k_port'];add(fx,scratch(),s+.08,.28);add(fx,crickets(.7),s+.25,.16);add(fx,boom(1.3),s+1.64,1.1);[add(fx,snap(),s+1.65+.1*i,.2) for i in range(5)];surf(s+1,s+5,.07);add(fx,trombone(),s+2.9,.12);quack(s+4.75,.22);crowdy(s+3.9,s+5.1,.16)
s=S['l_coast'];wind(s,s+4.2,.06);add(fx,bell(m(45),3.6),s+.2,.15);add(fx,bell(m(52),3.2),s+2.2,.11)
s=S['l_hats'];[add(fx,bell(m(x),2.6),s+.2+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['m_end'];crowdy(s+.2,s+3.6,.14);add(fx,bell(880,.7),s+.44,.2);[add(fx,thump(),s+x,.9) for x in(1.22,2.02)];crowdy(s+1.,s+2.5,.22);add(fx,riser(.4),s+2.2,.2);add(fx,braam(33,.8),s+2.64,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.2,3.34,.12),(4.3,4.42,.05),(7.0,7.12,.05),(8.6,8.72,.06),(13.75,13.86,.09),(15.34,15.46,.05),(18.95,19.08,.12),(20.75,20.86,.06),(22.64,22.76,.05),(26.04,26.16,.05),(28.24,28.38,.14),(33.8,33.92,.05),(36.6,36.72,.05),(39.72,39.86,.12),(43.05,43.2,.06),(46.4,46.52,.12),(48.34,48.46,.08),(53.5,53.72,.06),(60.7,60.86,.07)],comp=.18,duck=.6)
