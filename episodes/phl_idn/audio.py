"""score + comedy sound design -> mix.wav"""
from gags import *
END=67.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((7.04,8.03,(33,34),1.),(8.15,8.76,(33,34),1.),(8.88,15.66,(33,36),1.),(15.78,18.28,(33,36),1.),(38.19,43.68,(33,36),1.),(61.54,64.18,(33,36),1.),(64.3,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,1.32,(33,36,40),0.56,1300),(1.44,2.97,(41,48,53,57),0.58,1500),(3.09,4.85,(41,48,53,57),0.58,1500),(4.97,6.92,(41,48,53,57),0.6,1600),(18.4,23.14,(38,45,50,57),0.56,1400),(23.26,25.88,(33,36,40),0.6,1600),(26.0,28.52,(41,48,53,57),0.58,1500),(28.64,31.21,(33,36,40),0.56,1300),(31.33,35.29,(38,45,50,57),0.56,1400),(35.41,38.07,(41,48,53,57),0.58,1500),(43.8,46.38,(41,48,53,57),0.58,1500),(46.5,52.74,(38,45,50,57),0.58,1500),(52.88,61.43,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,1.32,st*4,(38,41,43,44,43,41),.2);bass_walk(1.44,2.97,st*4,(38,41,43,44,43,41),.2);bass_walk(3.09,4.85,st*4,(38,41,43,44,43,41),.2);bass_walk(4.97,6.92,st*4,(38,41,43,44,43,41),.2);bass_walk(18.4,23.14,st*4,(38,41,43,44,43,41),.2);bass_walk(23.26,25.88,st*4,(38,41,43,44,43,41),.2);bass_walk(26.0,28.52,st*4,(38,41,43,44,43,41),.2);bass_walk(28.64,31.21,st*4,(38,41,43,44,43,41),.2);bass_walk(31.33,35.29,st*4,(38,41,43,44,43,41),.2);bass_walk(35.41,38.07,st*4,(38,41,43,44,43,41),.2);bass_walk(43.8,46.38,st*4,(38,41,43,44,43,41),.2);bass_walk(46.5,52.74,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_ring'];add(fx,whoosh(.3),s+.55,.6);add(fx,boom(1.5),s+.67,1.4);[add(fx,thump(),s+.75+.185*i,.9) for i in range(4)];crowdy(s+.66,s+1.4,.2)
s=S['a_city'];add(fx,crickets(.7),s+.05,.22);wind(s,s+1.6,.10);add(fx,scratch(),s+.90,.20);add(fx,boom(1.6),s+.95,1.3);ding(s+1.27,.14)
s=S['a_tv'];crowdy(s,s+1.9,.16);add(fx,pop(),s+.96,.6);cheer(s+.95,s+1.9,.34);add(fx,boing(),s+1.0,.13)
s=S['a_pac'];[add(fx,bell(880,.5),s+.02+.14*i,.18) for i in range(3)];add(fx,boom(1.6),s+.05,1.2);cheer(s,s+2.0,.42);add(fx,levelup(),s+1.0,.14)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.60)];add(fx,whoosh(.4),s+.40,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.04,.4);crowdy(s,s+.7,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.08,.2);[add(fx,tick(600+12*i),s+2.3+.05*i,.18) for i in range(16)];add(fx,whoosh(.6),s+3.5,.5);[add(fx,tick(480+6*i),s+4.1+.02*i,.13) for i in range(70)];stampede(s+4.1,s+5.9,.17);add(fx,boom(1.7),s+4.48,1.4);add(fx,levelup(),s+6.04,.18);cheer(s+6.0,s+6.85,.30)
s=S['d_sub'];add(fx,bell(98,1.4),s+.08,.24);surf(s,s+2.6,.10);[plop(s+1.5+.16*i,.6) for i in range(4)];add(fx,boom(1.6),s+2.04,1.2);[ding(s+2.1+.3*i,.10) for i in range(2)]
s=S['e_zero'];surf(s,s+4.8,.13);quack(s+.5,.13);add(fx,crickets(.8),s+1.08,.26);add(fx,trombone(),s+1.95,.10);add(fx,riser(.5),s+2.4,.26);add(fx,boom(1.7),s+2.88,1.4);[plop(s+2.9+.08*i,.6) for i in range(8)];[ding(s+3.3+.45*i,.09) for i in range(3)];add(fx,scratch(),s+3.84,.16)
s=S['f_kara'];add(fx,sparkle(),s+.68,.10);add(fx,riser(.5),s+1.35,.28);add(fx,boom(1.8),s+1.90,1.5);add(fx,braam(33,.8),s+1.92,.24);[add(fx,bell(m(x),.5),s+1.95+.10*i,.14) for i,x in enumerate((72,76,79,84,79,76,72))];cheer(s+1.9,s+2.7,.24)
s=S['f_bed'];[add(fx,bell(1180,.09),s+.05+.10*i,.13) for i in range(4)];add(fx,thud(),s+.08,.8);[add(fx,bell(m(x),.4),s+.6+.16*i,.10) for i,x in enumerate((72,74,76,79,76,74,79,84,83,79,76))];add(fx,boing(),s+1.68,.15);[add(fx,thump(),s+.2+.35*i,.5) for i in range(7)]
s=S['g_ghost'];wind(s,s+2.7,.15);add(fx,bell(82,1.6),s+.1,.24);add(fx,riser(.5),s+.85,.26);add(fx,boom(1.8),s+1.40,1.6);add(fx,braam(33,.8),s+1.42,.26);add(fx,slide(.5),s+1.5,.14);add(fx,pop(),s+2.1,.5)
s=S['g_vil'];wind(s,s+4.,.10);add(fx,crickets(1.2),s+.1,.16);[add(fx,tick(300),s+.2+.31*i,.20) for i in range(5)];add(fx,riser(.5),s+1.5,.24);add(fx,boom(1.7),s+2.06,1.4);add(fx,slide(.4),s+2.1,.16);stampede(s+2.7,s+3.6,.22);add(fx,whoosh(.5),s+2.7,.6)
s=S['g_see'];add(fx,scratch(),s+.05,.26);stampede(s+.9,s+1.5,.24);cheer(s+1.0,s+2.7,.26);[add(fx,snap(),s+1.35+.19*i,.34) for i in range(7)];add(fx,boing(),s+1.75,.13)
s=S['h_miss'];add(fx,bell(98,1.4),s+.05,.22);crowdy(s,s+3.6,.18);add(fx,sparkle(),s+.66,.10);add(fx,trombone(),s+2.25,.13);add(fx,crickets(.5),s+2.55,.14);[ding(s+3.7+.13*i,.13) for i in range(4)];add(fx,boom(1.7),s+3.92,1.4);cheer(s+3.9,s+5.4,.42);add(fx,levelup(),s+4.50,.18)
s=S['i_usa'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+1.15+.11*i,.12) for i in range(4)];add(fx,pop(),s+1.92,.6);cheer(s+1.95,s+2.7,.26)
s=S['i_boss'];[add(fx,bell(1180,.09),s+.1+.11*i+(.5 if i>3 else 0),.12) for i in range(9)];add(fx,thud(),s+1.02,.8);add(fx,riser(.6),s+3.1,.28);add(fx,slide(.35),s+3.74,.16);add(fx,boom(1.8),s+4.05,1.6);add(fx,scratch(),s+4.02,.20);add(fx,crickets(.8),s+5.15,.24);quack(s+5.8,.12)
s=S['j_96'];wind(s,s+7.,.04);add(fx,bell(m(45),3.4),s+.9,.16);add(fx,bell(m(52),3.),s+4.0,.10);[add(fx,bell(m(x),2.8),s+5.6+.35*i,.10) for i,x in enumerate((57,60,64,69))]
s=S['k_fl'];wind(s,s+1.5,.05);[add(fx,bell(m(x),2.4),s+.1+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);add(fx,thud(),s+.38,.6);ding(s+.42,.14);crowdy(s+.3,s+2.6,.2);add(fx,thump(),s+1.14,1.);add(fx,boom(1.5),s+1.96,1.2)
s=S['m_end'];crowdy(s+.1,s+3.1,.2);[add(fx,thump(),s+x,.9) for x in(.06,.92)];add(fx,riser(.5),s+1.2,.2);add(fx,braam(33,.8),s+1.74,.32)
fx*=.55;mus*=.56
master(END-.2,[(0.58,0.7,0.13),(1.31,1.43,0.06),(2.96,3.08,0.06),(4.84,4.96,0.06),(6.91,7.03,0.06),(8.02,8.14,0.06),(8.75,8.87,0.06),(15.65,15.77,0.06),(18.27,18.39,0.06),(19.3,19.42,0.13),(23.13,23.25,0.06),(25.02,25.14,0.13),(25.87,25.99,0.06),(28.51,28.63,0.06),(29.9,30.02,0.13),(31.2,31.32,0.06),(35.28,35.4,0.06),(38.06,38.18,0.06),(42.0,42.12,0.13),(43.67,43.79,0.06),(46.37,46.49,0.06),(50.45,50.57,0.13),(52.73,52.85,0.06),(59.83,59.95,0.06),(61.41,61.53,0.06),(64.17,64.29,0.06)],comp=.18,duck=.6)
