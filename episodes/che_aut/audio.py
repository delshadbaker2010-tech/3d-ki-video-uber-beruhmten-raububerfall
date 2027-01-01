"""score + comedy sound design -> mix.wav"""
from gags import *
END=70.1;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.86,12.5,(33,34),1.),(17.71,25.8,(33,36),1.),(25.97,31.4,(33,36),1.),(66.54,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((2.9,6.5,(33,36,40),.45,700),(8.1,8.95,(41,48,53,57),.52,1200),(9.06,10.8,(38,45,50,57),.55,1200),(12.64,17.5,(41,48,53,57),.5,1100),(31.55,35.9,(33,36,40),.5,800),(39.1,42.4,(41,48,53,57),.58,1400),(42.6,46.1,(38,45,50,57),.5,1100),(47.1,49.6,(41,48,53,57),.55,1300),(49.7,54.5,(38,45,50,57),.5,1100),(56.14,61.0,(36,43,48,55),.52,1100),(61.3,62.85,(41,48,53,57),.55,1300),(63.0,66.4,(33,40,45),.38,480)): bed(a,b,n,g,c)
bass_walk(0.05,2.8,st*4,(33,36,38,39,38,36),.2);bass_walk(9.06,10.8,st*4,(38,41,43,44,43,41),.22);bass_walk(12.64,16.9,st*4,(38,41,43,44,43,41),.2);bass_walk(31.55,35.9,st*4,(33,36,38,39,38,36),.22);bass_walk(39.1,42.4,st*2,(38,41,43,44,43,41),.22);bass_walk(42.6,46.1,st*4,(38,41,43,44,43,41),.2);bass_walk(47.1,49.6,st*2,(38,41,43,44,43,41),.22);bass_walk(49.7,54.5,st*4,(38,41,43,44,43,41),.2);bass_walk(56.14,61.0,st*4,(36,39,41,42,41,39),.22)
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
s=S['a_rain'];add(fx,bell(98,1.6),s+.05,.3);add(fx,boom(1.3),s+.10,1.0);surf(s,s+7.0,.16);wind(s,s+7.0,.10);[add(fx,thud(),s+.2+.39*i,.55) for i in range(17)];add(fx,boom(1.6),s+3.9,.8);add(fx,riser(1.1),s+5.0,.2);add(fx,scratch(),s+5.95,.28)
s=S['a_lie'];add(fx,braam(33,.7),s+.04,.3);add(fx,boom(1.2),s+.06,1.1);surf(s,s+1.9,.10);add(fx,bonk(),s+1.0,.3);[quack(s+1.42+.16*i,.16) for i in range(3)];[add(fx,thud(),s+1.45+.12*i,.5) for i in range(4)]
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.2)];add(fx,whoosh(.5),s+.95,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.7,.24);add(fx,boom(1.1),s+1.1,1.)
s=S['b_neu'];add(fx,bell(1480,.3),s+.05,.18);ding(s+1.38,.24);add(fx,boing(),s+1.9,.12);add(fx,boing(),s+2.45,.14);[add(fx,tick(1000),s+.1+.5*i,.24) for i in range(6)];[add(fx,tick(1300),s+3.1+.07*i,.24) for i in range(18)];add(fx,crickets(.8),s+3.9,.28);quack(s+4.5,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+2.0+.09*i,.2) for i in range(11)];[add(fx,tick(900+90*i),s+3.3+.045*i,.26) for i in range(3)];add(fx,thump(),s+3.6,.8);add(fx,whoosh(.7),s+4.5,.7);[add(fx,pop(),s+4.8+.05*i,.18) for i in range(28)];[add(fx,tick(900+90*i),s+5.72+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+6.1,1.4);add(fx,levelup(),s+7.1,.17);cheer(s+7.1,s+8.2,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.1+.12*i,.6) for i in range(6)];add(fx,thump(),s+2.3,.8);add(fx,whoosh(.7),s+2.72,.7);[add(fx,thud(),s+2.95+.06*i,.5) for i in range(14)];[add(fx,tick(900+90*i),s+3.45+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.8,1.4);add(fx,levelup(),s+4.6,.17);cheer(s+4.6,s+5.5,.24)
s=S['e_six'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.2,s+4.3,.20);add(fx,bell(98,1.8),s+1.24,.26);[add(fx,tick(1000),s+1.9+.25*i,.3) for i in range(4)];add(fx,riser(1.4),s+2.9,.22);add(fx,thump(),s+2.72,1.)
s=S['e_shut'];add(fx,crickets(.5),s+.1,.22);add(fx,scratch(),s+1.52,.36);add(fx,metal(180,.6),s+1.6,.24);add(fx,trombone(),s+1.75,.15);ding(s+2.9,.28);add(fx,boom(1.2),s+3.3,1.);cheer(s+3.3,s+4.9,.34);add(fx,levelup(),s+4.3,.17);flip(s+5.1,.4);add(fx,metal(140,.8),s+5.3,.14);ding(s+5.25,.2)
s=S['g_house'];add(fx,bell(880,.7),s+.05,.2);add(fx,bell(620,.5),s+1.3,.14);add(fx,bell(560,.5),s+1.9,.12);add(fx,sparkle(),s+1.5,.18);add(fx,bell(98,1.6),s+2.58,.24);add(fx,riser(.8),s+2.8,.24);flip(s+3.62,.5);add(fx,metal(160,.5),s+3.8,.24);add(fx,boom(1.6),s+4.0,1.5);quack(s+4.3,.2)
s=S['g_bunk'];[(add(fx,pop(),s+x,.7),add(fx,metal(200,.3),s+x,.1)) for x in(.15,.55,.85,1.15,1.35)];cheer(s+1.5,s+2.5,.26)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.2) for x in(.8,.98,1.16,2.88,3.06,3.24)];add(fx,bell(98,1.),s+1.48,.2);add(fx,trombone(),s+1.96,.11);add(fx,bell(98,1.),s+3.54,.2);add(fx,bonk(),s+4.38,.26);wind(s+4.7,s+6.4,.26);add(fx,crickets(1.0),s+5.1,.28)
s=S['i_habs'];add(fx,scratch(),s+.04,.24);add(fx,braam(33,.8),s+1.1,.26);add(fx,sparkle(),s+1.2,.2);add(fx,whoosh(.5),s+3.5,.6);add(fx,riser(1.0),s+3.9,.22);add(fx,boom(1.4),s+5.1,1.3);ding(s+5.15,.3);add(fx,pop(),s+6.05,.8);[quack(s+6.25+.18*i,.2) for i in range(3)]
s=S['j_end'];wind(s+.1,s+3.3,.03);add(fx,bell(m(45),3.0),s+.3,.13);add(fx,bell(m(52),2.6),s+1.3,.11);add(fx,bell(m(57),2.4),s+2.46,.12);add(fx,bell(620,.5),s+1.9,.05)
s=S['m_end'];crowdy(s+.3,s+3.3,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.14,1.88)];crowdy(s+1.2,s+2.3,.22);add(fx,riser(.5),s+1.8,.2);add(fx,braam(33,.8),s+2.34,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.72,2.88,.08),(7.02,7.10,.06),(7.95,8.10,.08),(17.25,17.6,.1),(25.82,25.92,.05),(35.85,35.97,.06),(37.35,37.55,.1),(42.4,42.5,.06),(45.84,45.94,.1),(49.56,49.66,.05),(54.5,54.7,.1),(56.0,56.1,.06),(60.8,61.0,.12),(62.8,62.95,.06),(66.38,66.5,.06)],comp=.18,duck=.6)
