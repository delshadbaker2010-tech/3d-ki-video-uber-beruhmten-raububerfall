"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((2.95,5.05,(33,36),1.),(6.45,10.4,(33,34),1.),(14.2,15.2,(33,36),1.),(15.35,19.75,(33,36),1.),(19.9,24.75,(36,38),1.),(26.6,31.6,(33,36),1.),(31.8,35.7,(36,38),1.),(42.3,43.7,(36,38),1.),(49.85,51.9,(36,38),1.),(60.05,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,2.9,(41,48,53,57),.6,1500),(10.6,13.1,(41,48,53,57),.5,1200),(24.85,26.45,(33,40,45),.45,800),(35.9,37.3,(41,48,53,57),.5,1300),(37.5,38.8,(33,40,45),.5,800),(38.95,42.2,(38,45,50,57),.55,1100),(43.85,45.2,(33,40,45),.5,900),(45.35,49.8,(38,45,50,57),.5,1100),(52.5,53.85,(33,40,45),.5,900),(54.05,59.8,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,2.9,st*4,(38,41,43,44,43,41),.24);bass_walk(10.6,13.1,st*4,(33,36,38,39,38,36),.2);bass_walk(43.85,45.2,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_peng'];surf(s,s+6.3,.10);colony(s,s+2.9,.075);[add(fx,pop(),s+x,.3) for x in(.35,.65)];add(fx,boom(1.),s+1.58,.9);add(fx,whoosh(.35),s+2.80,.5);[add(fx,boing(),s+x,.12) for x in(3.4,3.95,4.5)];add(fx,scratch(),s+5.10,.32);add(fx,thud(),s+5.16,2.1);add(fx,crickets(.7),s+5.4,.09);peng(s+5.98,.16,470)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,1.02)];peng(s+.6,.08);add(fx,riser(1.),s+3.02,.28);add(fx,braam(33,.9),s+3.08,.4);crowdy(s,s+4.1,.22)
s=S['b_again'];add(fx,pop(),s+.1,.3);[(add(fx,thud(),s+1.15+.28*i,1.0+.1*i)) for i in range(6)];add(fx,scratch(),s+2.60,.22);add(fx,boom(1.),s+2.64,1.);[add(fx,bell(2400+300*i,.35),s+2.92+.05*i,.09) for i in range(4)];add(fx,braam(33,1.),s+3.78,.36)
s=S['c_money'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1700+37*(i%9),.3),s+1.62+.05*i,.07,rng.uniform(-.5,.5)) for i in range(28)];add(fx,boom(1.2),s+2.34,1.1);[add(fx,bell(2200+50*(i%5),.4),s+3.68+.09*i,.07,rng.uniform(-.5,.5)) for i in range(9)];add(fx,trombone(),s+3.8,.05)
s=S['d_sea'];surf(s,s+4.9,.13);add(fx,bell(880,.7),s+.05,.2);horn(s+1.2,.28);add(fx,boom(1.4),s+2.58,1.2);horn(s+2.6,.22)
s=S['d_zero'];surf(s,s+1.7,.09);quack(s+.12,.13);quack(s+.84,.15);add(fx,trombone(),s+1.27,.11)
s=S['e_f16'];add(fx,bell(880,.7),s+.05,.2);wind(s,s+2.,.22);jetfly(s+1.7,s+3.6,.42);add(fx,boom(1.1),s+3.12,.9);jetfly(s+3.3,s+5.1,.28);crowdy(s+4.55,s+5.1,.26);add(fx,levelup(),s+4.64,.13)
s=S['e_stealth'];wind(s,s+1.,.2);add(fx,riser(.8),s+1.02,.3);add(fx,boom(1.6),s+1.08,1.4);add(fx,whoosh(.6),s+1.4,.55);jetfly(s+1.2,s+4.,.32);add(fx,levelup(),s+2.2,.17);add(fx,sparkle(),s+2.9,.12)
s=S['g_win'];crowdy(s,s+1.55,.30);[add(fx,bell(m(n),.9),s+.12+.10*i,.10) for i,n in enumerate((72,76,79))];add(fx,scratch(),s+1.58,.34);add(fx,braam(33,1.),s+2.16,.38)
s=S['g_map'];add(fx,whoosh(.7),s+.1,.45);add(fx,pop(),s+.36,.4);[add(fx,tick(1000+80*i),s+1.35+.09*i,.26) for i in range(5)];add(fx,thump(),s+1.74,.8);add(fx,whoosh(.4),s+2.86,.55);[add(fx,tick(700+24*i),s+3.02+.026*i,.12) for i in range(38)];add(fx,boom(1.6),s+3.40,1.4)
s=S['g_snack'];surf(s,s+1.5,.10);[add(fx,snap(),s+x,.28) for x in(.42,.72,1.02,1.28)];add(fx,boing(),s+.5,.14)
s=S['h_vote'];surf(s,s+5.1,.07);murmur(s,s+4.4,.06);[add(fx,snap(),s+1.72+.35*i,.2) for i in range(7)];add(fx,thud(),s+1.6,1.);add(fx,riser(1.2),s+4.5,.3);add(fx,boom(1.4),s+4.58,1.3);crowdy(s+4.58,s+5.2,.4);colony(s+4.6,s+5.1,.07)
s=S['h_three'];surf(s,s+2.,.07);[add(fx,pop(),s+.38+.13*i,.45) for i in range(3)];add(fx,crickets(1.),s+.8,.10);add(fx,bonk(),s+1.56,.3)
s=S['h_arg'];add(fx,scratch(),s+.05,.18);[add(fx,whoosh(.14),s+x,.2) for x in(.3,.6,.9)];add(fx,thud(),s+.86,1.9);add(fx,boing(),s+1.15,.12)
s=S['j_quiet'];surf(s,s+5.9,.055);add(fx,bell(m(45),3.2),s+.55,.13);add(fx,bell(m(52),3.),s+2.75,.10);add(fx,bell(m(45),2.6),s+5.02,.13)
s=S['m_end'];crowdy(s+.3,s+3.5,.14);add(fx,bell(880,.7),s+.50,.2);[add(fx,thump(),s+x,.9) for x in(1.24,1.66)];crowdy(s+1.2,s+2.2,.22);peng(s+2.05,.12);add(fx,riser(.5),s+2.22,.2);add(fx,braam(33,1.),s+2.26,.32)
fx*=.62;mus*=.66
master(END-.2,[(5.04,5.14,.05),(37.36,37.48,.05),(49.66,49.80,.05),(53.86,53.98,.06)],comp=.18,duck=.6)
