"""score + comedy sound design -> mix.wav"""
from gags import *
END=69.5;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.66,6.13,(33,34),1.),(6.25,6.97,(33,34),1.),(7.09,13.87,(33,36),1.),(13.99,20.36,(33,36),1.),(64.13,66.7,(33,36),1.),(66.82,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,4.54,(41,48,53,57),0.58,1500),(20.48,23.44,(33,36,40),0.58,1500),(23.56,27.27,(38,45,50,57),0.54,1200),(27.39,32.7,(33,36,40),0.58,1500),(32.82,36.94,(41,48,53,57),0.58,1500),(37.06,40.99,(41,48,53,57),0.6,1600),(41.11,42.01,(41,48,53,57),0.6,1600),(42.13,48.69,(33,36,40),0.56,1400),(48.81,52.81,(41,48,53,57),0.6,1700),(52.95,64.02,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,4.54,st*4,(38,41,43,44,43,41),.2);bass_walk(20.48,23.44,st*4,(38,41,43,44,43,41),.2);bass_walk(23.56,27.27,st*4,(38,41,43,44,43,41),.2);bass_walk(27.39,32.7,st*4,(38,41,43,44,43,41),.2);bass_walk(32.82,36.94,st*4,(38,41,43,44,43,41),.2);bass_walk(37.06,40.99,st*4,(38,41,43,44,43,41),.2);bass_walk(41.11,42.01,st*4,(38,41,43,44,43,41),.2);bass_walk(42.13,48.69,st*4,(38,41,43,44,43,41),.2);bass_walk(48.81,52.81,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_berry'];add(fx,boom(1.3),s+.06,.9);[add(fx,slide(.25),s+.5+.55*i,.10) for i in range(5)];add(fx,boing(),s+1.3,.18);add(fx,riser(.5),s+2.9,.24);add(fx,boom(1.6),s+3.5,1.4);add(fx,pop(),s+3.5,1.);[plop(s+3.55+.10*i,.45) for i in range(5)];add(fx,crickets(.5),s+4.0,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.00)];add(fx,whoosh(.4),s+.84,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.8,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(600+14*i),s+1.7+.06*i,.16) for i in range(16)];add(fx,whoosh(.7),s+2.9,.6);[add(fx,tick(500+12*i),s+3.9+.045*i,.15) for i in range(32)];stampede(s+4.,s+5.9,.16);add(fx,boom(1.6),s+5.5,1.3);add(fx,levelup(),s+6.32,.18);cheer(s+6.34,s+6.9,.30)
s=S['d_ship'];add(fx,bell(98,1.4),s+.05,.24);[plop(s+1.85+.05*i,.18) for i in range(13)];add(fx,whoosh(.6),s+2.7,.5);surf(s+2.9,s+6.4,.12);[plop(s+4.45+.05*i,.16) for i in range(16)];add(fx,boom(1.6),s+4.86,1.3);add(fx,levelup(),s+5.99,.20);cheer(s+6.,s+6.49,.34)
s=S['e_cross'];add(fx,bell(880,.7),s+.05,.2);surf(s+.4,s+3.,.16);add(fx,bell(196,1.2),s+1.5,.14)
s=S['e_deep'];surf(s,s+3.8,.10);[(plop(s+.80+.14*i,.45),add(fx,bell(1046,.5),s+.9+.28*i,.07)) for i in range(6)];add(fx,bell(1318,1.),s+1.6,.10);surf(s+2.4,s+3.3,.28);add(fx,pop(),s+2.62,.9);add(fx,boing(),s+2.66,.24);quack(s+3.45,.26)
s=S['f_old'];add(fx,bell(98,1.6),s+.05,.24);surf(s,s+5.4,.12);add(fx,boom(1.3),s+1.86,1.1);[plop(s+3.0+.08*i,.4) for i in range(4)];add(fx,riser(.5),s+3.8,.22);add(fx,boom(1.8),s+4.3,1.4);add(fx,scratch(),s+4.95,.20)
s=S['f_flip'];surf(s,s+2.2,.26);add(fx,whoosh(.7),s+.6,.6);add(fx,riser(.5),s+1.4,.22);add(fx,boom(1.6),s+1.95,1.4);[add(fx,bonk(),s+1.97+.24*i,.30) for i in range(5)];add(fx,crickets(.6),s+3.3,.22);ding(s+3.6,.14)
s=S['g_storm'];add(fx,scratch(),s+.04,.26);stampede(s+.8,s+3.3,.28);[add(fx,pop(),s+.9+.11*i,.22) for i in range(18)];add(fx,boom(1.5),s+1.0,1.1);cheer(s+1.2,s+3.1,.20);add(fx,sparkle(),s+3.35,.20)
s=S['g_ramen'];[add(fx,slide(.16),s+.15+.22*i,.12) for i in range(3)];ding(s+.1,.14)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+1.05+.11*i,.12) for i in range(3)];add(fx,whoosh(.4),s+2.25,.45);[add(fx,bell(980,.09),s+2.45+.11*i,.12) for i in range(3)];add(fx,riser(.4),s+3.7,.20);add(fx,whoosh(.4),s+4.1,.5);add(fx,boom(1.5),s+4.42,1.3);add(fx,trombone(),s+5.5,.12)
s=S['i_drum'];add(fx,bell(880,.7),s+.05,.18);[(add(fx,thump(),s+1.0+.42*i,.8),add(fx,snap(),s+1.21+.42*i,.30),add(fx,tick(1800),s+1.1+.42*i,.10)) for i in range(5)];[add(fx,thud(),s+2.95+.07*i,.6) for i in range(5)];add(fx,metal(.6,5),s+3.32,.24);cheer(s+3.3,s+4.1,.32)
s=S['j_rail'];wind(s,s+9.3,.06);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+2.0,.10);add(fx,bell(m(48),3.),s+5.2,.09);add(fx,bell(m(45),2.8),s+8.4,.12)
s=S['k_fl'];wind(s,s+1.7,.05);[add(fx,bell(m(x),2.4),s+.1+.38*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);crowdy(s+.3,s+1.3,.2);cheer(s+1.35,s+1.85,.28);[add(fx,bell(f,.4),s+1.36+.08*i,.10) for i,f in enumerate((784,988,1175))];add(fx,whoosh(.4),s+1.75,.5);add(fx,boom(1.7),s+1.92,1.4);add(fx,riser(.6),s+1.95,.20)
s=S['m_end'];crowdy(s+.1,s+2.6,.2);[add(fx,thump(),s+x,.9) for x in(.04,1.04)];add(fx,braam(33,.8),s+1.56,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.2,2.32,0.13),(4.53,4.65,0.06),(6.12,6.24,0.06),(6.96,7.08,0.06),(13.86,13.98,0.06),(18.5,18.62,0.13),(20.35,20.47,0.06),(23.43,23.55,0.06),(25.2,25.32,0.13),(27.26,27.38,0.06),(32.69,32.81,0.06),(32.7,32.82,0.13),(36.93,37.05,0.06),(40.25,40.37,0.13),(40.98,41.1,0.06),(42.0,42.12,0.06),(45.6,45.72,0.13),(48.68,48.8,0.06),(52.8,52.92,0.06),(62.23,62.35,0.06),(64.0,64.12,0.06),(66.69,66.81,0.06)],comp=.18,duck=.6)
