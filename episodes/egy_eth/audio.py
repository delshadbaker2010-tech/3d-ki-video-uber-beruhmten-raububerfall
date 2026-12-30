"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.1;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0.05,1.75,(33,34),.7),(4.75,5.85,(33,36),1.),(5.95,11.0,(33,34),1.),(14.45,17.5,(36,38),1.),(22.45,27.9,(33,36),1.),(28.05,33.4,(36,38),1.),(34.5,37.55,(33,36),1.),(50.85,53.5,(36,38),1.),(58.6,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((11.2,14.3,(33,40,45),.55,900),(17.65,22.3,(38,45,50,57),.5,900),(37.65,40.2,(41,48,53,57),.55,1400),(40.35,41.85,(41,48,53,57),.5,1300),(42.2,46.15,(33,40,45),.55,900),(46.25,48.35,(38,45,50,57),.55,1300),(48.45,50.6,(33,40,45),.5,800),(53.95,58.4,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(37.65,40.2,st*4,(38,41,43,44,43,41),.22);bass_walk(17.65,20.1,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_dam'];rush(s,s+2.2,.10);whis(s+.4,.6,.05);add(fx,riser(.8),s+2.45,.34);add(fx,boom(1.6),s+2.55,1.4);slam(s+2.56,.7);plop(s+2.62,.7);rush(s+3.0,s+5.8,.24);add(fx,scratch(),s+4.18,.28);add(fx,braam(33,1.),s+4.80,.40)
s=S['b_vs'];growl(s+.1,.5,.10);[add(fx,thump(),s+x,.9) for x in(.10,.95,1.72)];baa(s+1.0,.08);add(fx,riser(1.0),s+4.1,.28);add(fx,boom(1.2),s+4.12,1.);crowdy(s,s+5.2,.22)
s=S['b_now'];[add(fx,bell(m(n),.5),s+.04+.12*i,.13) for i,n in enumerate((69,69,76,69))];add(fx,thump(),s+.92,.8);add(fx,thud(),s+1.75,2.);[add(fx,snap(),s+1.8+.09*i,.16,rng.uniform(-.6,.6)) for i in range(6)];add(fx,boing(),s+1.9,.14)
s=S['c_built'];rush(s,s+3.1,.14);add(fx,boom(1.2),s+.85,.9);[add(fx,pop(),s+2.05+.06*i,.32) for i in range(7)];add(fx,levelup(),s+2.10,.15);baa(s+2.45,.09)
s=S['c_river'];[drop(s+.15+.17*i,.13) for i in range(13)];rush(s,s+2.5,.07);add(fx,scratch(),s+2.62,.25);k=q(1.3);add(fx,env(noise(1.3,60,260)*(.5+.5*np.sin(tau*13*k)),.05,.1),s+2.9,.4);add(fx,boom(1.),s+4.10,1.)
s=S['d_tank'];k=q(5.4);add(fx,noise(5.4,40,240)*(.7+.3*np.sin(tau*9*k)),s,.5);add(fx,bell(880,.7),s+.05,.2);add(fx,boom(1.3),s+2.04,1.1);[add(fx,thump(),s+3.75+.12*i,.5) for i in range(3)];add(fx,scratch(),s+4.74,.24);add(fx,trombone(),s+4.82,.10)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.2,s+2.2,.40);add(fx,boom(1.2),s+2.22,1.);jetfly(s+2.3,s+4.,.36);k=q(1.4);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(70+14*np.sin(tau*3*k))/sr)),700)*(.6+.4*np.sin(tau*11*k)),.08,.2),s+4.0,.16);add(fx,thud(),s+5.5,2.);add(fx,trombone(),s+5.62,.11)
s=S['f_sea'];rush(s,s+3.1,.14);horn(s+.3,.26);add(fx,bell(880,.7),s+.05,.2);add(fx,boom(1.3),s+2.0,1.1);horn(s+1.95,.20)
s=S['f_beach'];add(fx,scratch(),s+.04,.24);add(fx,crickets(1.),s+.35,.09);quack(s+1.02,.14);add(fx,thud(),s+1.70,1.6);quack(s+2.15,.13);quack(s+2.33,.13);add(fx,boing(),s+2.45,.12)
s=S['g_win'];crowdy(s,s+1.45,.30);[add(fx,bell(m(n),.9),s+.12+.10*i,.10) for i,n in enumerate((72,76,79))];add(fx,scratch(),s+1.48,.36);add(fx,braam(33,1.),s+1.86,.36)
s=S['g_gap'];wind(s,s+3.,.26);add(fx,thud(),s+.45,1.4);[add(fx,tick(900+50*i),s+1.35+.07*i,.24) for i in range(11)];add(fx,boom(1.4),s+1.92,1.);add(fx,boing(),s+2.5,.14)
s=S['g_mtn'];wind(s,s+2.2,.36);add(fx,boom(1.5),s+.47,1.2);coo(s+1.0,.08);add(fx,thump(),s+1.24,.9);add(fx,trombone(),s+1.4,.09)
s=S['h_old'];add(fx,pop(),s+.05,.4);[add(fx,snap(),s+x,.2) for x in(.12,.3)];[add(fx,tick(700+40*i),s+1.35+.10*i,.25) for i in range(9)];add(fx,riser(.9),s+2.40,.3);add(fx,boom(1.4),s+2.46,1.3);crowdy(s+2.46,s+5.2,.34);baa(s+2.7,.09);add(fx,levelup(),s+3.42,.17);add(fx,sparkle(),s+4.0,.12)
s=S['j_quiet'];wind(s,s+4.4,.09);[drop(s+x,.10) for x in(.25,1.75,3.25)];add(fx,bell(m(57),2.4),s+.6,.11);add(fx,bell(m(52),2.4),s+3.74,.13)
s=S['m_end'];crowdy(s+.3,s+3.4,.14);add(fx,bell(880,.7),s+.50,.2);[add(fx,thump(),s+x,.9) for x in(1.12,1.90)];crowdy(s+1.1,s+2.3,.22);add(fx,riser(.5),s+2.44,.2);add(fx,braam(33,1.),s+2.48,.32)
fx*=.62;mus*=.66
master(END-.2,[(2.44,2.54,.05),(17.50,17.58,.06),(42.02,42.15,.05),(50.72,50.86,.05),(53.70,53.84,.06)],comp=.18,duck=.6)
