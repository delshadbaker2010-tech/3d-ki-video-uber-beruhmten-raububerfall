"""score + comedy sound design -> mix.wav"""
from gags import *
END=68.1;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((7.23,8.29,(33,34),1.),(8.41,8.98,(33,34),1.),(9.1,14.54,(33,36),1.),(14.66,19.73,(33,36),1.),(36.66,41.86,(33,36),1.),(62.44,64.69,(33,36),1.),(64.81,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,7.11,(41,48,53,57),0.58,1500),(19.85,22.08,(38,45,50,57),0.56,1400),(22.2,26.63,(33,36,40),0.58,1500),(26.75,28.69,(41,48,53,57),0.56,1400),(28.81,30.16,(38,45,50,57),0.56,1300),(30.28,36.54,(33,36,40),0.58,1500),(41.98,44.54,(41,48,53,57),0.58,1500),(44.66,46.02,(41,48,53,57),0.58,1500),(46.14,48.7,(41,48,53,57),0.58,1500),(48.82,50.69,(38,45,50,57),0.56,1400),(50.83,62.33,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,7.11,st*4,(38,41,43,44,43,41),.2);bass_walk(19.85,22.08,st*4,(38,41,43,44,43,41),.2);bass_walk(22.2,26.63,st*4,(38,41,43,44,43,41),.2);bass_walk(26.75,28.69,st*4,(38,41,43,44,43,41),.2);bass_walk(28.81,30.16,st*4,(38,41,43,44,43,41),.2);bass_walk(30.28,36.54,st*4,(38,41,43,44,43,41),.2);bass_walk(41.98,44.54,st*4,(38,41,43,44,43,41),.2);bass_walk(44.66,46.02,st*4,(38,41,43,44,43,41),.2);bass_walk(46.14,48.7,st*4,(38,41,43,44,43,41),.2);bass_walk(48.82,50.69,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_fans'];jetfly(s,s+1.2,.30);add(fx,boom(1.6),s+.45,1.2);cheer(s+.4,s+3.0,.34);[add(fx,pop(),s+.5+.08*i,.35) for i in range(5)];add(fx,slide(.3),s+3.05,.14);add(fx,thud(),s+3.45,1.);add(fx,whoosh(.5),s+4.68,.6);add(fx,scratch(),s+5.10,.26);add(fx,boom(1.6),s+5.14,1.3);add(fx,crickets(.5),s+6.55,.14);add(fx,boing(),s+5.75,.15)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.62)];add(fx,whoosh(.4),s+.42,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.03,.4);crowdy(s,s+.65,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.08,.2);[add(fx,tick(600+12*i),s+1.6+.05*i,.18) for i in range(16)];add(fx,whoosh(.6),s+2.5,.5);[add(fx,tick(500+12*i),s+3.2+.035*i,.16) for i in range(28)];stampede(s+3.2,s+4.8,.15);add(fx,boom(1.6),s+3.68,1.2);add(fx,levelup(),s+4.87,.18);cheer(s+4.85,s+5.5,.30)
s=S['d_jet'];add(fx,bell(98,1.4),s+.08,.24);jetfly(s+1.3,s+2.4,.20);add(fx,thud(),s+1.82,.9);add(fx,whoosh(.6),s+2.1,.5);jetfly(s+2.5,s+4.4,.36);add(fx,boom(1.7),s+3.35,1.4);add(fx,levelup(),s+4.24,.20);cheer(s+4.3,s+5.1,.30)
s=S['e_cook'];surf(s,s+2.3,.12);jetfly(s+.1,s+1.3,.18);add(fx,riser(.5),s+.6,.24);[plop(s+1.05+.09*i,.5) for i in range(12)];add(fx,boom(1.4),s+1.66,1.);add(fx,trombone(),s+1.5,.11)
s=S['f_cube'];add(fx,sparkle(),s+.84,.10);add(fx,riser(.4),s+1.95,.28);add(fx,boom(1.8),s+2.38,1.5);add(fx,thud(),s+2.38,1.);[add(fx,snap(),s+2.6+.28*i,.34) for i in range(7)];add(fx,levelup(),s+2.55,.16)
s=S['f_stuck'];[add(fx,snap(),s+.05+.13*i,.30) for i in range(10)];add(fx,scratch(),s+1.28,.22);add(fx,boing(),s+1.35,.15);quack(s+1.62,.15)
s=S['f_drac'];wind(s,s+1.4,.14);add(fx,bell(82,1.6),s+.1,.24);add(fx,riser(.4),s+.5,.24);add(fx,boom(1.8),s+.94,1.5);add(fx,braam(33,.8),s+.95,.28)
s=S['g_jail'];add(fx,scratch(),s+.06,.26);add(fx,riser(.6),s+2.2,.26);add(fx,metal(.7,5),s+2.86,.34);add(fx,boom(1.8),s+2.86,1.5);[add(fx,metal(.15,9),s+3.25+.16*i,.10) for i in range(5)];[add(fx,tick(700),s+4.44+.07*i,.24) for i in range(12)];add(fx,crickets(.7),s+5.62,.24);quack(s+6.1,.12)
s=S['h_oly'];add(fx,bell(98,1.4),s+.05,.22);crowdy(s,s+3.4,.20);[ding(s+2.3+.18*i,.12) for i in range(3)];[ding(s+3.7+.09*i,.11) for i in range(6)];add(fx,boom(1.7),s+3.92,1.4);cheer(s+3.9,s+5.3,.42);add(fx,levelup(),s+4.68,.18)
s=S['i_mda'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+1.15+.11*i,.12) for i in range(4)];add(fx,pop(),s+1.95,.6);cheer(s+1.95,s+2.7,.26)
s=S['i_pol'];[add(fx,bell(1180,.09),s+.1+.11*i,.12) for i in range(4)];add(fx,pop(),s+.76,.7);add(fx,levelup(),s+.85,.14)
s=S['i_fly'];jetfly(s,s+2.1,.28);[add(fx,pop(),s+x,.5) for x in(.25,.50)];add(fx,slide(.4),s+1.5,.16);add(fx,thud(),s+2.10,1.);add(fx,boom(1.2),s+2.10,.9)
s=S['i_wrong'];add(fx,scratch(),s+.04,.26);add(fx,boom(1.7),s+.56,1.4);add(fx,trombone(),s+.8,.13);add(fx,boing(),s+1.0,.13)
s=S['j_89'];wind(s,s+10.5,.06);add(fx,bell(m(45),3.4),s+.2,.16);add(fx,bell(m(52),3.),s+4.2,.11);[add(fx,bell(m(x),2.8),s+7.8+.5*i,.10) for i,x in enumerate((57,60,64,69))]
s=S['k_fl'];wind(s,s+1.1,.05);[add(fx,bell(m(x),2.4),s+.1+.3*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);add(fx,thud(),s+.38,.6);ding(s+.42,.14);crowdy(s+.3,s+2.3,.2);add(fx,thump(),s+1.06,1.);add(fx,boom(1.5),s+1.70,1.2)
s=S['m_end'];crowdy(s+.1,s+3.1,.2);[add(fx,thump(),s+x,.9) for x in(.06,.84)];add(fx,riser(.5),s+1.6,.2);add(fx,braam(33,.8),s+2.14,.32)
fx*=.55;mus*=.56
master(END-.2,[(4.95,5.07,0.13),(7.1,7.22,0.06),(8.28,8.4,0.06),(8.97,9.09,0.06),(14.53,14.65,0.06),(16.3,16.42,0.13),(19.72,19.84,0.06),(22.07,22.19,0.06),(24.0,24.12,0.13),(26.62,26.74,0.06),(28.68,28.8,0.06),(30.15,30.27,0.06),(32.95,33.07,0.13),(36.53,36.65,0.06),(40.4,40.52,0.13),(41.85,41.97,0.06),(44.53,44.65,0.06),(46.01,46.13,0.06),(48.05,48.17,0.13),(48.69,48.81,0.06),(50.68,50.8,0.06),(61.23,61.35,0.06),(62.31,62.43,0.06),(64.68,64.8,0.06)],comp=.18,duck=.6)
