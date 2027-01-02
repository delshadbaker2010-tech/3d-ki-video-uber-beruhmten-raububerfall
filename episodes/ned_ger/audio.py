"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.3;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.18,5.36,(33,34),1.),(5.48,6.28,(33,34),1.),(6.4,14.24,(33,36),1.),(19.0,21.6,(33,36),1.),(46.34,53.6,(33,36),1.),(62.56,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,4.06,(41,48,53,57),0.58,1500),(14.36,18.88,(38,45,50,57),0.56,1300),(21.72,25.04,(33,36,40),0.58,1500),(25.16,28.52,(33,36,40),0.58,1500),(28.64,33.5,(41,48,53,57),0.56,1400),(33.62,37.6,(41,48,53,57),0.6,1600),(37.72,41.14,(33,36,40),0.56,1400),(41.26,46.22,(33,36,40),0.56,1400),(60.62,62.44,(33,36,40),0.6,1500),(53.74,60.51,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,4.06,st*4,(38,41,43,44,43,41),.2);bass_walk(14.36,18.88,st*4,(38,41,43,44,43,41),.2);bass_walk(21.72,25.04,st*4,(38,41,43,44,43,41),.2);bass_walk(25.16,28.52,st*4,(38,41,43,44,43,41),.2);bass_walk(28.64,33.5,st*4,(38,41,43,44,43,41),.2);bass_walk(33.62,37.6,st*4,(38,41,43,44,43,41),.2);bass_walk(37.72,41.14,st*4,(38,41,43,44,43,41),.2);bass_walk(41.26,46.22,st*4,(38,41,43,44,43,41),.2);bass_walk(60.62,62.44,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_tank'];add(fx,boom(1.3),s+.1,.9);add(fx,metal(.5,4),s+.5,.12);add(fx,bell(880,.7),s+1.48,.16);[add(fx,slide(.25),s+2.75+.28*i,.10) for i in range(3)];add(fx,riser(.5),s+3.1,.24);add(fx,boom(1.8),s+3.68,1.5);cheer(s+3.7,s+4.2,.24)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.12,.94)];add(fx,whoosh(.4),s+.60,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.9,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(600+14*i),s+2.1+.06*i,.16) for i in range(14)];add(fx,whoosh(.7),s+3.7,.6);[add(fx,tick(500+9*i),s+4.5+.032*i,.14) for i in range(60)];stampede(s+4.6,s+6.5,.16);add(fx,boom(1.6),s+5.9,1.3);add(fx,levelup(),s+6.82,.18);cheer(s+6.85,s+7.8,.30)
s=S['d_park'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.1,s+1.3,.18);add(fx,crickets(.8),s+2.1,.26);add(fx,whoosh(.4),s+3.2,.5);add(fx,boing(),s+3.5,.26);quack(s+4.15,.28)
s=S['d_fifty'];jetfly(s+.6,s+2.6,.34);add(fx,boom(1.6),s+1.2,1.3);add(fx,levelup(),s+1.98,.20);cheer(s+2.,s+2.7,.34)
s=S['e_roll'];add(fx,bell(98,1.6),s+.05,.24);stampede(s+1.2,s+3.4,.20);add(fx,braam(33,.7),s+1.2,.26);add(fx,slide(.5),s+2.6,.12)
s=S['e_flood'];add(fx,bell(m(52),1.2),s+.1,.14);add(fx,riser(.5),s+1.35,.24);surf(s+1.9,s+3.5,.30);add(fx,boom(1.6),s+2.55,1.3);[plop(s+2.2+.2*i,.35) for i in range(5)]
s=S['f_wet'];surf(s,s+5.,.14);add(fx,boom(1.2),s+.1,.9);plop(s+1.2,.7);plop(s+2.1,.7);add(fx,trombone(),s+2.3,.12);plop(s+2.9,.8);quack(s+3.95,.30)
s=S['g_bike'];add(fx,scratch(),s+.06,.26);[add(fx,tick(900),s+.5+.10*i,.08) for i in range(18)];[add(fx,bell(f,.35),s+x,.22) for x in(2.80,3.01) for f in(2100,2650)];[add(fx,bell(2300+90*i,.3),s+3.1+.11*i,.10) for i in range(8)];stampede(s+2.3,s+4.1,.28);add(fx,boom(1.5),s+3.25,1.2)
s=S['h_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+.95+.11*i,.12) for i in range(3)];add(fx,metal(.5,4),s+2.34,.24);add(fx,pop(),s+2.42,.9);add(fx,boing(),s+2.5,.24)
s=S['h_boss'];[add(fx,bell(980,.09),s+.2+.11*i,.12) for i in range(3)];add(fx,riser(.5),s+1.5,.22);add(fx,whoosh(.4),s+1.95,.5);add(fx,boom(1.5),s+2.24,1.3);add(fx,scratch(),s+3.92,.26);add(fx,crickets(.6),s+4.4,.24)
s=S['k_cup'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.24);crowdy(s+.6,s+2.9,.20);add(fx,crickets(.7),s+3.1,.28);add(fx,whoosh(.7),s+3.8,.6);[(ding(s+4.85+.13*i,.10),add(fx,thud(),s+4.85+.13*i,.8)) for i in range(4)];add(fx,boom(1.6),s+4.84,1.2);add(fx,levelup(),s+5.7,.22);cheer(s+5.7,s+7.2,.36)
s=S['l_rot'];wind(s,s+5.4,.06);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+2.2,.10);add(fx,bell(m(45),2.6),s+3.5,.12)
s=S['l_tulip'];wind(s,s+1.3,.05);[add(fx,bell(m(x),2.4),s+.1+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['n_feet'];add(fx,boom(1.3),s+.08,1.1);surf(s,s+1.9,.12);plop(s+.75,.6);plop(s+1.7,.7)
s=S['m_end'];crowdy(s+.1,s+2.6,.2);[add(fx,thump(),s+x,.9) for x in(.08,.74)];add(fx,riser(.4),s+1.1,.2);add(fx,braam(33,.8),s+1.52,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.45,3.57,0.13),(4.05,4.17,0.06),(5.35,5.47,0.06),(6.27,6.39,0.06),(14.23,14.35,0.06),(17.45,17.57,0.13),(18.87,18.99,0.06),(21.59,21.71,0.06),(25.03,25.15,0.06),(26.75,26.87,0.13),(28.51,28.63,0.06),(31.45,31.57,0.13),(33.49,33.61,0.06),(36.2,36.32,0.13),(37.59,37.71,0.06),(41.13,41.25,0.06),(43.15,43.27,0.13),(46.21,46.33,0.06),(50.95,51.07,0.13),(53.59,53.71,0.06),(59.13,59.25,0.06),(60.49,60.61,0.06),(62.43,62.55,0.06)],comp=.18,duck=.6)
