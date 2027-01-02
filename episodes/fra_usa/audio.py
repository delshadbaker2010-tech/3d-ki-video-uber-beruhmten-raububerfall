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
for a,b,r,g in((7.33,8.35,(33,34),1.),(8.47,9.36,(33,34),1.),(9.48,15.7,(33,36),1.),(15.82,21.44,(33,36),1.),(31.78,37.87,(33,36),1.),(62.58,65.22,(33,36),1.),(65.34,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,7.21,(41,48,53,57),0.58,1500),(21.56,23.04,(38,45,50,57),0.56,1400),(23.16,28.08,(33,36,40),0.58,1500),(28.2,31.66,(41,48,53,57),0.56,1400),(37.99,44.14,(33,36,40),0.58,1500),(44.26,49.32,(41,48,53,57),0.58,1500),(49.44,53.36,(41,48,53,57),0.58,1500),(53.5,62.47,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,7.21,st*4,(38,41,43,44,43,41),.2);bass_walk(21.56,23.04,st*4,(38,41,43,44,43,41),.2);bass_walk(23.16,28.08,st*4,(38,41,43,44,43,41),.2);bass_walk(28.2,31.66,st*4,(38,41,43,44,43,41),.2);bass_walk(37.99,44.14,st*4,(38,41,43,44,43,41),.2);bass_walk(44.26,49.32,st*4,(38,41,43,44,43,41),.2);bass_walk(49.44,53.36,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_fry'];add(fx,riser(.35),s+.02,.24);add(fx,boom(1.6),s+.42,1.3);add(fx,metal(.5,5),s+.44,.22);[add(fx,pop(),s+.5+.07*i,.4) for i in range(7)];add(fx,slide(.3),s+2.5,.14);add(fx,thud(),s+2.85,1.);add(fx,whoosh(.6),s+3.95,.6);add(fx,boom(1.5),s+4.55,1.2);ding(s+4.6,.14);add(fx,crickets(.5),s+5.25,.16);add(fx,boing(),s+5.6,.15)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.62)];add(fx,whoosh(.4),s+.46,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.9,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.08,.2);[add(fx,tick(600+14*i),s+1.9+.06*i,.18) for i in range(10)];add(fx,whoosh(.7),s+2.7,.6);[add(fx,tick(500+9*i),s+3.4+.028*i,.14) for i in range(50)];stampede(s+3.4,s+5.4,.16);add(fx,boom(1.6),s+4.7,1.3);add(fx,levelup(),s+5.53,.18);cheer(s+5.5,s+6.2,.30)
s=S['d_car'];add(fx,bell(98,1.4),s+.08,.24);surf(s,s+5.5,.12);plop(s+2.15,.6);add(fx,crickets(.5),s+2.7,.24);add(fx,whoosh(.6),s+3.1,.5);[plop(s+3.75+.045*i,.4) for i in range(11)];add(fx,bell(82,1.6),s+4.0,.22);add(fx,boom(1.6),s+4.06,1.3);add(fx,levelup(),s+4.72,.20);cheer(s+4.8,s+5.7,.30)
s=S['d_cook'];surf(s,s+1.6,.20);add(fx,bell(82,1.5),s+.25,.20);add(fx,boom(1.3),s+.85,1.);add(fx,trombone(),s+.95,.10)
s=S['e_stat'];add(fx,bell(880,.7),s+.1,.2);add(fx,sparkle(),s+1.1,.14);[add(fx,tick(420+40*i),s+1.95+.16*i,.14) for i in range(8)];add(fx,riser(.7),s+2.65,.28);add(fx,boom(1.8),s+3.42,1.5);add(fx,pop(),s+3.42,1.);add(fx,levelup(),s+3.5,.16);add(fx,slide(.3),s+4.35,.16);add(fx,boing(),s+4.45,.14)
s=S['e_nope'];surf(s,s+3.5,.10);add(fx,scratch(),s+.85,.16);add(fx,whoosh(.35),s+1.8,.5);add(fx,thud(),s+2.71,1.1);add(fx,boom(1.2),s+2.71,.9);add(fx,crickets(.4),s+3.15,.14)
s=S['g_out'];add(fx,bell(98,1.4),s+.05,.22);crowdy(s,s+2.9,.22);[add(fx,thud(),s+.02+.62*i,.5) for i in range(5)];add(fx,scratch(),s+2.95,.24);add(fx,trombone(),s+3.1,.13)
s=S['g_semi'];add(fx,boom(1.5),s+.62,1.2);cheer(s+.55,s+2.1,.42);add(fx,levelup(),s+1.46,.18)
s=S['h_ships'];add(fx,scratch(),s+.08,.26);surf(s+.2,s+6.2,.18);add(fx,riser(.7),s+2.6,.26);add(fx,boom(1.8),s+3.35,1.5);cheer(s+3.5,s+5.0,.30);add(fx,sparkle(),s+3.45,.14);add(fx,crickets(.6),s+5.5,.22);quack(s+6.0,.14)
s=S['i_gbr'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+.9+.11*i,.12) for i in range(4)];add(fx,pop(),s+2.3,.6);add(fx,riser(.5),s+2.9,.24);add(fx,boom(1.8),s+3.42,1.4);cheer(s+3.45,s+5.1,.40);[add(fx,thump(),s+3.8+.39*i,.6) for i in range(3)];add(fx,sparkle(),s+3.5,.16)
s=S['i_can'];[add(fx,bell(1180,.09),s+.3+.11*i,.12) for i in range(4)];[ding(s+x,.12) for x in(1.24,1.34)];add(fx,boom(1.5),s+2.17,1.2);[add(fx,whoosh(.25),s+2.25+.28*i,.34) for i in range(5)];add(fx,thud(),s+3.3,.8);add(fx,boing(),s+2.65,.14)
s=S['j_norm'];wind(s,s+7.6,.06);add(fx,bell(m(45),3.4),s+.15,.16);add(fx,bell(m(52),3.),s+3.55,.11);[add(fx,bell(m(x),2.6),s+5.6+.42*i,.09) for i,x in enumerate((57,60,64))]
s=S['k_fl'];wind(s,s+1.5,.05);[add(fx,bell(m(x),2.4),s+.1+.38*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);add(fx,thud(),s+.42,.6);ding(s+.45,.14);crowdy(s+.3,s+2.7,.2);add(fx,riser(.5),s+.85,.20);add(fx,thump(),s+1.36,1.);add(fx,boom(1.5),s+2.06,1.2)
s=S['m_end'];crowdy(s+.1,s+2.7,.2);[add(fx,thump(),s+x,.9) for x in(.06,1.02)];add(fx,braam(33,.8),s+1.66,.32)
fx*=.55;mus*=.56
master(END-.2,[(7.2,7.32,0.06),(8.34,8.46,0.06),(9.35,9.47,0.06),(15.69,15.81,0.06),(17.35,17.47,0.13),(21.43,21.55,0.06),(23.03,23.15,0.06),(26.0,26.12,0.13),(28.07,28.19,0.06),(30.72,30.84,0.13),(31.65,31.77,0.06),(35.75,35.87,0.06),(37.86,37.98,0.06),(41.0,41.12,0.13),(44.13,44.25,0.06),(47.5,47.62,0.13),(49.31,49.43,0.06),(50.45,50.57,0.13),(53.35,53.47,0.06),(60.98,61.1,0.06),(62.45,62.57,0.06),(65.21,65.33,0.06)],comp=.18,duck=.6)
