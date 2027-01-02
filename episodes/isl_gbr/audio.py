"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.7;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((5.51,6.76,(33,34),1.),(6.88,7.96,(33,34),1.),(8.08,14.9,(33,36),1.),(48.14,53.92,(33,36),1.),(62.04,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,2.08,(38,45,50,57),0.54,1200),(2.2,5.39,(41,48,53,57),0.6,1600),(15.02,19.29,(41,48,53,57),0.58,1500),(19.41,22.68,(33,36,40),0.58,1500),(22.8,25.56,(38,45,50,57),0.56,1300),(25.68,27.72,(41,48,53,57),0.6,1600),(27.84,32.28,(33,36,40),0.56,1400),(32.4,36.94,(33,36,40),0.58,1500),(37.06,42.16,(41,48,53,57),0.56,1400),(42.28,48.02,(33,36,40),0.56,1400),(59.92,61.92,(33,36,40),0.6,1500),(54.06,59.81,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,2.08,st*4,(38,41,43,44,43,41),.2);bass_walk(2.2,5.39,st*4,(38,41,43,44,43,41),.2);bass_walk(15.02,19.29,st*4,(38,41,43,44,43,41),.2);bass_walk(19.41,22.68,st*4,(38,41,43,44,43,41),.2);bass_walk(22.8,25.56,st*4,(38,41,43,44,43,41),.2);bass_walk(25.68,27.72,st*4,(38,41,43,44,43,41),.2);bass_walk(27.84,32.28,st*4,(38,41,43,44,43,41),.2);bass_walk(32.4,36.94,st*4,(38,41,43,44,43,41),.2);bass_walk(37.06,42.16,st*4,(38,41,43,44,43,41),.2);bass_walk(42.28,48.02,st*4,(38,41,43,44,43,41),.2);bass_walk(59.92,61.92,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_noarmy'];wind(s,s+1.,.10);add(fx,bell(m(76),1.4),s+.1,.14);add(fx,pop(),s+.36,.6);add(fx,boom(1.3),s+.74,1.1);quack(s+1.50,.22)
s=S['a_beat'];[(add(fx,whoosh(.25),s+x-.14,.5),add(fx,thud(),s+x,1.2),add(fx,bonk(),s+x,.38)) for x in(.62,1.14,1.56)];plop(s+1.6,.4);add(fx,boom(1.3),s+2.55,1.1);add(fx,boing(),s+2.75,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.42,.90)];add(fx,whoosh(.4),s+.58,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.95,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(600+12*i),s+1.7+.03*i,.16) for i in range(34)];stampede(s+1.9,s+3.0,.14);add(fx,boom(1.4),s+2.64,1.2);add(fx,whoosh(.7),s+2.94,.6);add(fx,crickets(.6),s+4.0,.26);add(fx,pop(),s+4.55,.8);quack(s+4.72,.30);add(fx,boom(1.5),s+5.37,1.2);add(fx,levelup(),s+6.28,.18);cheer(s+6.3,s+6.9,.26)
s=S['d_fish'];surf(s,s+4.3,.14);add(fx,bell(880,.7),s+.05,.2);add(fx,boom(1.3),s+.94,1.);plop(s+1.5,.9);add(fx,boing(),s+1.75,.26);add(fx,whoosh(.5),s+2.5,.5);add(fx,thud(),s+2.92,.8);[add(fx,boing(),s+3.4+.45*i,.12) for i in range(2)]
s=S['d_navy'];surf(s,s+3.3,.16);add(fx,braam(33,.9),s+.2,.34);add(fx,boom(1.5),s+.84,1.3);add(fx,whoosh(.4),s+1.64,.4);quack(s+2.05,.30);add(fx,crickets(.5),s+2.75,.18)
s=S['d_cut'];[add(fx,bell(m(x),.9),s+.1+.14*i,.07) for i,x in enumerate((60,64,67))];[add(fx,metal(.10,3),s+x,.16) for x in(.45,.72,.99,1.26)];add(fx,snap(),s+1.66,1.);add(fx,metal(.2,3),s+1.66,.22);add(fx,slide(.7),s+1.75,.16);[plop(s+1.95+.12*i,.3) for i in range(5)]
s=S['d_crash'];surf(s,s+2.1,.22);add(fx,riser(.4),s+.06,.26);add(fx,boom(1.8),s+.47,1.6);add(fx,metal(.9,2),s+.48,.34);add(fx,thud(),s+.48,1.2);add(fx,metal(.5,4),s+1.0,.14)
s=S['d_nato'];[add(fx,thump(),s+.25+.35*i,.5) for i in range(5)];add(fx,scratch(),s+1.96,.34);quack(s+2.25,.26);add(fx,boom(1.3),s+2.9,1.1);add(fx,levelup(),s+3.42,.20);cheer(s+3.42,s+4.5,.36)
s=S['e_strat'];add(fx,bell(98,1.6),s+.05,.24);surf(s+.9,s+2.7,.16);add(fx,braam(33,.7),s+1.57,.26);add(fx,whoosh(.6),s+2.72,.6);add(fx,riser(.5),s+3.1,.22);add(fx,boom(1.8),s+3.77,1.5);wind(s+3.7,s+4.6,.2)
s=S['e_vol'];add(fx,boom(1.9),s+.1,1.5);wind(s+.1,s+3.2,.16);jetfly(s+.5,s+1.8,.24);add(fx,scratch(),s+1.76,.26);jetfly(s+1.9,s+2.9,.20);add(fx,pop(),s+2.95,.8);add(fx,boing(),s+3.5,.18);add(fx,crickets(.6),s+4.5,.22)
s=S['i_part'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+.92+.11*i,.12) for i in range(3)];[add(fx,bell(980,.09),s+2.5+.11*i,.12) for i in range(3)];add(fx,riser(.5),s+4.15,.2);add(fx,scratch(),s+4.66,.26);add(fx,trombone(),s+4.95,.15)
s=S['k_carr'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.24);quack(s+2.66,.34);add(fx,whoosh(.7),s+2.84,.6);surf(s+3.2,s+4.8,.18);[add(fx,boom(1.6),s+x,1.2) for x in(3.68,3.84)];add(fx,levelup(),s+4.86,.22);cheer(s+4.86,s+5.8,.34)
s=S['l_ship'];surf(s,s+4.6,.06);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+2.,.10);add(fx,bell(m(45),2.6),s+3.1,.12)
s=S['l_wreath'];surf(s,s+1.3,.06);[add(fx,bell(m(x),2.4),s+.1+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['n_last'];add(fx,boom(1.3),s+.08,1.1);surf(s,s+2.,.10);plop(s+.7,.5);add(fx,riser(.6),s+1.45,.22)
s=S['m_end'];crowdy(s+.1,s+2.5,.2);[add(fx,thump(),s+x,.9) for x in(.06,.72)];add(fx,riser(.4),s+.92,.2);add(fx,braam(33,.8),s+1.32,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.07,2.19,0.06),(4.5,4.62,0.13),(5.38,5.5,0.06),(6.75,6.87,0.06),(7.95,8.07,0.06),(11.74,11.86,0.13),(14.89,15.01,0.06),(19.28,19.4,0.06),(22.67,22.79,0.06),(24.28,24.4,0.13),(25.55,25.67,0.06),(26.0,26.12,0.13),(27.71,27.83,0.06),(32.27,32.39,0.06),(35.98,36.1,0.13),(36.93,37.05,0.06),(42.15,42.27,0.06),(46.84,46.96,0.13),(48.01,48.13,0.06),(51.6,51.72,0.13),(53.91,54.03,0.06),(58.49,58.61,0.06),(59.79,59.91,0.06),(61.91,62.03,0.06)],comp=.18,duck=.6)
