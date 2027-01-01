"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.9;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((9.5,10.85,(33,34),1.),(14.4,20.95,(33,36),1.),(21.05,26.7,(33,36),1.),(26.8,32.3,(33,36),1.),(61.62,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.6,(41,48,53,57),0.55,1300),(4.8,6.85,(41,48,53,57),0.58,1400),(8.27,9.4,(38,45,50,57),0.55,1200),(10.95,14.2,(41,48,53,57),0.52,1200),(32.45,34.7,(33,36,40),0.52,900),(34.9,38.5,(41,48,53,57),0.58,1500),(38.75,43.6,(38,45,50,57),0.52,1100),(43.8,46.5,(41,48,53,57),0.55,1300),(46.7,48.9,(33,36,40),0.52,1000),(49.05,50.95,(41,48,53,57),0.52,1200),(51.5,56.4,(33,40,45),0.34,420),(56.6,60.0,(36,43,48,55),0.42,750),(60.15,61.45,(33,40,45),0.32,420)): bed(a,b,n,g,c)
bass_walk(0.05,4.6,st*4,(38,41,43,44,43,41),.2);bass_walk(4.8,6.85,st*4,(38,41,43,44,43,41),.2);bass_walk(8.27,9.4,st*4,(38,41,43,44,43,41),.2);bass_walk(10.95,14.2,st*4,(38,41,43,44,43,41),.2);bass_walk(34.9,38.5,st*4,(38,41,43,44,43,41),.2);bass_walk(38.75,43.6,st*4,(38,41,43,44,43,41),.2);bass_walk(43.8,46.5,st*4,(38,41,43,44,43,41),.2);bass_walk(49.05,50.95,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_heist'];add(fx,crickets(.5),s+.02,.24);add(fx,metal(420,.2),s+.7,.2);add(fx,whoosh(.35),s+1.05,.6);[add(fx,thud(),s+1.3+.22*i,.16) for i in range(10)];add(fx,boom(1.4),s+2.12,1.2);add(fx,sparkle(),s+2.15,.26);add(fx,pop(),s+3.72,.9);quack(s+4.25,.18)
s=S['a_room'];add(fx,whoosh(.3),s+.02,.5);flip(s+1.2,.6);flip(s+1.55,.6);add(fx,bell(880,.5),s+1.28,.16);add(fx,scratch(),s+2.12,.34);add(fx,boom(1.2),s+2.2,1.);quack(s+3.0,.24)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.12,.69)];add(fx,whoosh(.4),s+.38,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.3,.24);add(fx,boom(1.1),s+.78,1.)
s=S['b_salty'];crowdy(s,s+1.,.16);add(fx,boing(),s+.2,.14);add(fx,whoosh(.25),s+.92,.6);add(fx,bonk(),s+1.15,.2);add(fx,trombone(),s+1.5,.11);[add(fx,snap(),s+2.25+.13*i,.14) for i in range(8)]
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.2+.05*i,.18) for i in range(16)];[add(fx,tick(900+90*i),s+2.0+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.75,.7);[add(fx,pop(),s+3.1+.05*i,.16) for i in range(20)];[add(fx,tick(900+90*i),s+4.05+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.65,1.2);add(fx,levelup(),s+5.68,.16);cheer(s+5.68,s+6.5,.22)
s=S['d_sea'];add(fx,bell(880,.7),s+.05,.2);surf(s+.8,s+5.1,.10);plop(s+1.5,.6);add(fx,bell(98,1.3),s+1.55,.28);add(fx,whoosh(.6),s+2.8,.6);plop(s+3.5,.5);plop(s+3.75,.5);jetfly(s+4.2,s+5.2,.30);add(fx,boom(1.3),s+4.4,1.1);add(fx,levelup(),s+5.26,.16)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.4,s+2.9,.32);[add(fx,tick(900+90*i),s+2.3+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.9,.7);jetfly(s+3.1,s+4.9,.34);[add(fx,tick(900+90*i),s+4.1+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.4,1.2);add(fx,levelup(),s+5.1,.16);cheer(s+5.1,s+5.6,.2)
s=S['g_alps'];add(fx,bell(98,1.6),s+.05,.24);add(fx,whoosh(.5),s+.6,.5);[add(fx,pop(),s+.78+.03*i,.2) for i in range(15)];wind(s+.8,s+1.7,.16);add(fx,sparkle(),s+1.78,.24)
s=S['g_toll'];add(fx,whoosh(.4),s+.02,.5);add(fx,riser(.3),s+.1,.16);add(fx,scratch(),s+.45,.4);add(fx,metal(300,.3),s+.52,.3);ding(s+.75,.3);quack(s+1.5,.22);[add(fx,metal(900+80*i,.18),s+2.6+.18*i,.22) for i in range(5)];ding(s+3.5,.3)
s=S['h_meet'];[add(fx,tick(700),s+.25*i,.10) for i in range(8)];[flip(s+1.05+.2*i,.35) for i in range(3)];add(fx,boing(),s+2.55,.28);add(fx,bell(98,1.1),s+2.72,.26);quack(s+4.0,.20)
s=S['h_notes'];[add(fx,scratch(),s+.2+.28*i,.07) for i in range(9)];add(fx,boom(1.1),s+1.55,.9);add(fx,bonk(),s+2.35,.2)
s=S['i_nap'];add(fx,braam(33,.8),s+.05,.35);add(fx,bell(98,1.),s+.86,.2);add(fx,scratch(),s+1.3,.35);add(fx,boom(1.2),s+1.44,1.1);add(fx,boing(),s+1.5,.2)
s=S['i_map'];add(fx,whoosh(.6),s+.15,.6);surf(s,s+2.,.08);add(fx,pop(),s+1.36,.9);add(fx,sparkle(),s+1.4,.26);quack(s+1.7,.2)
s=S['j_war'];wind(s,s+5.3,.15);add(fx,bell(m(45),3.2),s+.1,.17);add(fx,boom(1.8),s+1.05,.35);add(fx,bell(m(52),2.8),s+1.9,.11);add(fx,bell(m(48),2.8),s+3.8,.11)
s=S['j_tun'];[add(fx,metal(700+60*(i%2),.16),s+.15+.285*i,.13) for i in range(8)];add(fx,thud(),s+2.38,1.);add(fx,boom(1.2),s+2.4,.5);[add(fx,bell(m(x),2.4),s+2.55+.25*i,.14) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];wind(s,s+1.4,.06);add(fx,bell(m(60),2.8),s+.1,.12)
s=S['m_end'];crowdy(s+.3,s+3.2,.14);add(fx,bell(880,.7),s+.62,.2);[add(fx,thump(),s+x,.9) for x in(1.28,1.8)];crowdy(s+1.2,s+2.3,.22);add(fx,riser(.5),s+1.85,.2);add(fx,braam(33,.8),s+2.38,.32)
fx*=.55;mus*=.56
master(END-.2,[(4.62,4.76,.07),(6.72,6.9,.1),(8.1,8.24,.05),(9.36,9.47,.05),(14.25,14.35,.05),(20.9,21.02,.05),(26.65,26.76,.05),(32.3,32.4,.05),(34.1,34.22,.1),(38.55,38.68,.05),(43.6,43.76,.06),(46.55,46.66,.05),(47.9,48.05,.1),(50.9,51.16,.07),(61.45,61.6,.07)],comp=.18,duck=.6)
