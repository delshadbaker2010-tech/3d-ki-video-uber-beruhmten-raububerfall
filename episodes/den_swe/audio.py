"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.0,11.85,(33,34),1.),(13.95,19.1,(33,36),1.),(19.25,23.5,(33,36),1.),(25.75,32.0,(33,36),1.),(63.1,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.28,(41,48,53,57),0.58,1400),(4.38,6.03,(38,45,50,57),0.6,1200),(6.15,9.9,(33,36,40),0.52,1000),(11.95,13.85,(41,48,53,57),0.52,1200),(23.6,25.65,(41,48,53,57),0.56,1300),(32.1,35.35,(38,45,50,57),0.52,1000),(35.45,39.3,(41,48,53,57),0.6,1600),(39.4,42.35,(38,45,50,57),0.54,1200),(42.45,46.1,(33,36,40),0.48,900),(46.2,48.8,(38,45,50,57),0.6,1500),(48.9,51.0,(41,48,53,57),0.6,1600),(51.2,57.9,(33,40,45),0.32,420),(58.0,61.75,(36,43,48,55),0.38,700),(61.85,62.95,(36,43,48,55),0.34,700)): bed(a,b,n,g,c)
bass_walk(0.05,4.28,st*4,(38,41,43,44,43,41),.2);bass_walk(4.38,6.03,st*4,(38,41,43,44,43,41),.2);bass_walk(6.15,9.9,st*4,(38,41,43,44,43,41),.2);bass_walk(23.6,25.65,st*4,(38,41,43,44,43,41),.2);bass_walk(35.45,39.3,st*4,(38,41,43,44,43,41),.2);bass_walk(39.4,42.35,st*4,(38,41,43,44,43,41),.2);bass_walk(46.2,48.8,st*4,(38,41,43,44,43,41),.2);bass_walk(48.9,51.0,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_moose'];[(add(fx,whoosh(.25),s+d-.3,.3),add(fx,thud(),s+d,.9),add(fx,boom(.6),s+d,.5)) for d in(.55,.95,1.35,1.72)];add(fx,boom(1.6),s+2.10,1.35);[quack(s+x,g) for x,g in((.75,.16),(1.5,.16),(2.35,.24))];add(fx,boing(),s+2.15,.2);add(fx,bonk(),s+2.72,.2);cheer(s+2.7,s+3.5,.18);add(fx,crickets(.5),s+3.75,.2)
s=S['a_tweet'];[add(fx,pop(),s+.05+.30*i,.8) for i in range(5)];[add(fx,tick(1400+120*(i%3)),s+.06*i,.10) for i in range(26)];add(fx,thump(),s+.05,.7)
s=S['a_cens'];add(fx,riser(1.1),s+.1,.18);add(fx,bell(1000,.5),s+1.26,.3);add(fx,thud(),s+1.28,1.);add(fx,crickets(.7),s+2.3,.26);add(fx,tick(1200),s+2.98,.3);[add(fx,tick(1300+80*(i%2)),s+3.1+.07*i,.14) for i in range(8)]
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.05,.78)];add(fx,whoosh(.4),s+.42,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.9,.24);add(fx,boom(1.1),s+.3,.9)
s=S['c_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,metal(160,.2),s+1.1+.07*i,.16) for i in range(7)];[add(fx,tick(900+90*i),s+1.8+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.25,.7);[add(fx,metal(140+5*i,.2),s+2.8+.035*i,.10) for i in range(30)];[add(fx,tick(900+90*i),s+3.75+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.88,1.2);add(fx,levelup(),s+4.72,.16);cheer(s+4.72,s+5.25,.2)
s=S['d_sub'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(620,.9),s+1.45+.13*i,.12) for i in range(5)];surf(s+1.4,s+2.7,.14);add(fx,whoosh(.7),s+2.55,.6);add(fx,crickets(.6),s+3.1,.24);add(fx,trombone(),s+3.78,.11)
s=S['d_gone'];add(fx,scratch(),s+.03,.3);add(fx,bell(1500,.4),s+.5,.2);add(fx,boing(),s+.3,.14);add(fx,levelup(),s+.88,.18);quack(s+1.5,.2)
s=S['e_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.2,s+2.4,.34);add(fx,whoosh(.7),s+2.15,.6);jetfly(s+2.9,s+4.3,.26);[add(fx,whoosh(.2),s+4.42+.08*i,.4) for i in range(3)];add(fx,sparkle(),s+4.6,.26);add(fx,crickets(.4),s+4.8,.2);add(fx,levelup(),s+5.54,.18)
s=S['g_freeze'];add(fx,bell(98,1.6),s+.05,.24);wind(s+1.2,s+3.3,.26);[add(fx,snap(),s+2.15+.06*i,.10) for i in range(16)];add(fx,sparkle(),s+2.3,.24)
s=S['g_walk'];stampede(s,s+3.9,.26);wind(s,s+3.9,.12);add(fx,snap(),s+1.1,.2);add(fx,snap(),s+1.9,.2);add(fx,boom(1.3),s+2.48,1.1);plop(s+2.5,.5);quack(s+3.3,.22)
s=S['g_third'];add(fx,bonk(),s+.75,.2);add(fx,whoosh(.4),s+1.35,.7);add(fx,boom(1.3),s+1.45,1.1);add(fx,trombone(),s+1.9,.12)
s=S['h_nato'];add(fx,bell(880,.7),s+.05,.2);[ding(s+x,.2) for x in(.86,1.02)];add(fx,scratch(),s+1.8,.3);add(fx,crickets(.9),s+2.75,.34);add(fx,bell(330,.8),s+3.1,.12)
s=S['i_wars'];[add(fx,(thud if i%2 else bonk)(),s+.35+.15*i,.5 if i%2 else .2) for i in range(11)];stampede(s+.2,s+2.6,.2);add(fx,braam(33,.8),s+.05,.3);add(fx,metal(500,.4),s+1.1,.2)
s=S['i_bridge'];add(fx,scratch(),s+.02,.2);add(fx,whoosh(.9),s+.1,.6);surf(s,s+2.2,.14);add(fx,boom(1.3),s+1.15,1.1);add(fx,sparkle(),s+.6,.24);cheer(s+.6,s+2.1,.3)
s=S['i_oct'];wind(s,s+4.4,.16);add(fx,bell(m(45),3.2),s+.2,.17);add(fx,bell(m(52),2.8),s+2.5,.11);[add(fx,thud(),s+2.7+.42*i,.10) for i in range(4)]
s=S['i_boat'];surf(s,s+2.3,.15);add(fx,bell(m(48),3.),s+.1,.13)
s=S['i_shore'];surf(s,s+3.8,.09);[add(fx,bell(m(x),2.4),s+.4+.4*i,.14) for i,x in enumerate((60,64,67,72,76))]
s=S['j_end'];surf(s,s+1.2,.08);add(fx,bell(m(60),2.6),s+.1,.12)
s=S['m_end'];crowdy(s+.2,s+3.6,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.84,2.40)];crowdy(s+1.8,s+2.7,.22);add(fx,riser(.4),s+2.35,.2);add(fx,braam(33,.8),s+2.84,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.0,2.1,.07),(4.26,4.38,.05),(6.0,6.12,.05),(7.28,7.4,.1),(9.9,10.0,.05),(13.82,13.94,.05),(19.1,19.22,.05),(22.85,22.97,.1),(23.48,23.6,.05),(25.62,25.74,.05),(31.98,32.1,.05),(35.32,35.44,.05),(38.48,38.58,.08),(39.28,39.4,.05),(42.32,42.44,.05),(45.05,45.16,.1),(46.1,46.22,.05),(48.8,48.9,.07),(51.0,51.18,.07),(62.9,63.06,.07)],comp=.18,duck=.6)
