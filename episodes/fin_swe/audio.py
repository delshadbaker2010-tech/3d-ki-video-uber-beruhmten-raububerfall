"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.2;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((7.7,8.95,(33,34),1.),(12.7,18.2,(33,36),1.),(20.7,26.1,(33,36),1.),(61.52,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,2.25,(41,48,53,57),.58,1400),(3.18,4.75,(41,48,53,57),.58,1500),(6.0,7.6,(38,45,50,57),.55,1200),(9.05,10.55,(38,45,50,57),.5,1000),(18.3,20.6,(41,48,53,57),.52,1200),(26.25,30.0,(41,48,53,57),.58,1500),(31.0,34.1,(41,48,53,57),.52,1100),(34.2,37.5,(33,36,40),.52,900),(37.65,40.0,(33,36,40),.52,900),(40.6,43.1,(41,48,53,57),.55,1300),(43.2,46.7,(41,48,53,57),.52,1200),(47.5,50.5,(41,48,53,57),.58,1500),(51.2,58.0,(33,40,45),.34,420),(58.05,60.1,(36,43,48,55),.42,700),(60.2,61.4,(33,40,45),.32,420)): bed(a,b,n,g,c)
bass_walk(0.05,2.2,st*4,(38,41,43,44,43,41),.22);bass_walk(3.18,4.75,st*4,(38,41,43,44,43,41),.22);bass_walk(6.0,7.6,st*4,(38,41,43,44,43,41),.2);bass_walk(9.05,10.5,st*4,(38,41,43,44,43,41),.2);bass_walk(18.3,20.6,st*4,(38,41,43,44,43,41),.2);bass_walk(26.25,30.0,st*4,(38,41,43,44,43,41),.22);bass_walk(31.0,34.1,st*4,(38,41,43,44,43,41),.2);bass_walk(34.2,37.5,st*4,(33,36,38,39,38,36),.22);bass_walk(40.6,43.1,st*4,(38,41,43,44,43,41),.2);bass_walk(43.2,46.7,st*4,(38,41,43,44,43,41),.2);bass_walk(47.5,50.5,st*4,(38,41,43,44,43,41),.22)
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
s=S['a_light'];add(fx,whoosh(.35),s+.08,.6);add(fx,boom(1.4),s+.48,1.3);surf(s,s+3.,.10);add(fx,bonk(),s+.95,.18);add(fx,bell(98,1.2),s+1.56,.26);add(fx,scratch(),s+2.28,.3);quack(s+2.75,.2)
s=S['a_bend'];add(fx,whoosh(.3),s+.02,.5);add(fx,riser(.5),s+.1,.2);add(fx,boing(),s+.6,.26);add(fx,boing(),s+1.05,.16);ding(s+1.15,.24);add(fx,boom(1.2),s+1.92,1.);quack(s+2.3,.24)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.29,1.12)];add(fx,whoosh(.5),s+.66,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.3,.24);add(fx,boom(1.1),s+.78,1.)
s=S['b_hockey'];[add(fx,snap(),s+.3+.63*i,.24) for i in range(3)];add(fx,bell(98,1.2),s+1.6,.26);crowdy(s+1.4,s+3.6,.26);add(fx,riser(.4),s+2.05,.2);[add(fx,bonk(),s+2.55+.19*i,.15) for i in range(5)];[add(fx,thud(),s+2.5+.15*i,.4) for i in range(7)]
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+2.0+.07*i,.2) for i in range(9)];[add(fx,tick(900+90*i),s+2.72+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+3.18,.7);[add(fx,pop(),s+3.5+.045*i,.16) for i in range(28)];[add(fx,tick(900+90*i),s+4.2+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.75,1.3)
s=S['c_hide'];add(fx,crickets(.4),s+.02,.24);[add(fx,pop(),s+x,.8) for x in(.62,.80,.95,1.08,1.2)];quack(s+1.05,.2);add(fx,levelup(),s+1.42,.17);cheer(s+1.42,s+2.35,.26)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.9,s+2.3,.32);[add(fx,tick(900+90*i),s+1.95+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.35,.7);jetfly(s+2.6,s+4.,.34);[add(fx,tick(900+90*i),s+3.34+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.5,1.2);[add(fx,metal(260,.25),s+4.1+.2*i,.22) for i in range(3)];add(fx,levelup(),s+5.05,.16)
s=S['e_sau'];add(fx,bell(880,.7),s+.05,.22);add(fx,sparkle(),s+.1,.24);add(fx,boom(1.1),s+.72,.9);[add(fx,pop(),s+1.75+.12*i,.34) for i in range(5)];add(fx,crickets(.25),s+2.4,.24);add(fx,whoosh(.6),s+2.55,.7);[add(fx,pop(),s+2.8+.032*i,.16) for i in range(44)];add(fx,boom(1.5),s+3.78,1.4);cheer(s+3.8,s+4.7,.26)
s=S['e_in'];[wind(s+x,s+x+.9,.12) for x in(.05,1.2)];[plop(s+.5+.45*i,.25) for i in range(4)];quack(s+1.95,.16);add(fx,levelup(),s+2.46,.17);cheer(s+2.46,s+3.1,.22)
s=S['g_forest'];add(fx,bell(98,1.6),s+.05,.24);wind(s+.4,s+3.4,.16);[add(fx,pop(),s+.4+.05*i,.13) for i in range(26)];add(fx,slide() if 'slide' in globals() else boing(),s+1.4,.12);add(fx,snap(),s+2.6,.24)
s=S['g_sub'];[plop(s+.95+.09*i,.5) for i in range(4)];add(fx,bell(1240,.9),s+1.1,.16);add(fx,whoosh(.6),s+1.55,.6);add(fx,trombone(),s+2.4,.12);quack(s+2.55,.28)
s=S['g_split'];wind(s,s+1.1,.10);add(fx,bell(880,.3),s+.1,.14);add(fx,whoosh(.4),s+1.0,.5);[plop(s+1.3+.18*i,.34) for i in range(6)];add(fx,bell(1240,.9),s+1.5,.16);quack(s+2.25,.16)
s=S['h_call'];[add(fx,bell(1480,.14),s+.1+.13*i,.18) for i in range(7)];add(fx,pop(),s+1.34,.6);add(fx,boom(1.2),s+2.3,1.);add(fx,whoosh(.3),s+2.6,.5);add(fx,scratch(),s+3.55,.34);add(fx,bonk(),s+4.05,.22)
s=S['h_same'];[flip(s+.3+.15*i,.45) for i in range(4)];add(fx,bell(98,1.1),s+1.3,.26);add(fx,thump(),s+1.3,.9);add(fx,pop(),s+2.35,.8);add(fx,sparkle(),s+2.35,.28);cheer(s+2.3,s+3.1,.26)
s=S['i_war'];wind(s,s+3.5,.12);add(fx,bell(m(45),3.2),s+.1,.17);add(fx,boom(1.8),s+2.1,.4);add(fx,bell(m(52),2.8),s+2.2,.11)
s=S['i_kids'];wind(s,s+3.7,.08);[add(fx,thud(),s+.1+.28*i,.12) for i in range(6)];[add(fx,bell(m(x),2.6),s+.3+.85*i,.12) for i,x in enumerate((57,60,64,60))]
s=S['i_door'];wind(s,s+2.1,.05);[add(fx,bell(m(x),2.4),s+.1+.45*i,.13) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];wind(s,s+1.3,.06);add(fx,bell(m(60),2.8),s+.1,.12)
s=S['m_end'];crowdy(s+.3,s+3.5,.14);add(fx,bell(880,.7),s+.53,.2);[add(fx,thump(),s+x,.9) for x in(1.21,1.9)];crowdy(s+1.2,s+2.3,.22);add(fx,riser(.5),s+1.85,.2);add(fx,braam(33,.8),s+2.4,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.2,2.34,.08),(3.0,3.15,.07),(4.7,4.83,.08),(5.85,5.98,.05),(8.9,9.0,.05),(11.7,11.88,.1),(12.5,12.64,.06),(20.55,20.67,.05),(26.05,26.18,.05),(27.75,27.88,.08),(28.75,28.9,.1),(34.05,34.15,.05),(37.5,37.6,.05),(39.95,40.06,.1),(43.05,43.17,.05),(46.7,46.83,.1),(50.45,50.7,.08),(61.35,61.5,.07)],comp=.18,duck=.6)
