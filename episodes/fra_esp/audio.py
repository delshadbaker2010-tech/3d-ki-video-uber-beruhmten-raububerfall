"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.2;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((7.06,9.3,(33,34),1.),(10.9,16.4,(33,36),1.),(16.52,21.85,(33,36),1.),(25.1,29.45,(33,36),1.),(59.92,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,5.2,(41,48,53,57),0.56,1300),(5.3,6.95,(33,36,40),0.5,900),(9.4,10.8,(41,48,53,57),0.52,1200),(21.95,25.0,(41,48,53,57),0.58,1500),(29.55,32.95,(38,45,50,57),0.55,1300),(33.05,37.9,(33,36,40),0.52,900),(37.96,39.2,(41,48,53,57),0.58,1500),(39.3,42.8,(38,45,50,57),0.52,1100),(42.9,48.3,(41,48,53,57),0.55,1300),(48.6,52.4,(33,40,45),0.32,420),(52.5,58.2,(36,43,48,55),0.36,650),(58.35,59.8,(33,40,45),0.3,420)): bed(a,b,n,g,c)
bass_walk(0.05,5.2,st*4,(38,41,43,44,43,41),.2);bass_walk(9.4,10.8,st*4,(38,41,43,44,43,41),.2);bass_walk(21.95,25.0,st*4,(38,41,43,44,43,41),.2);bass_walk(29.55,32.95,st*4,(38,41,43,44,43,41),.2);bass_walk(37.96,39.2,st*4,(38,41,43,44,43,41),.2);bass_walk(39.3,42.8,st*4,(38,41,43,44,43,41),.2);bass_walk(42.9,48.3,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_vil'];add(fx,whoosh(.3),s+.02,.5);add(fx,bell(520,1.),s+.3,.14);add(fx,bell(520,1.),s+.9,.14);add(fx,boom(1.1),s+1.56,1.);[flip(s+2.98+.07*i,.3) for i in range(13)];add(fx,riser(.8),s+3.1,.18);add(fx,boom(1.4),s+4.55,1.2);add(fx,boing(),s+4.6,.28);quack(s+4.95,.18)
s=S['a_zero'];crickets_=crickets(1.1);add(fx,crickets_,s+.1,.24);wind(s,s+1.2,.10);add(fx,pop(),s+1.36,.9);add(fx,bonk(),s+1.4,.2);add(fx,trombone(),s+1.42,.10)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.05,.84)];add(fx,whoosh(.4),s+.46,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.4,.24);add(fx,boom(1.1),s+.1,.9)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.4+.035*i,.16) for i in range(18)];[add(fx,tick(900+90*i),s+2.2+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.7,.7);[add(fx,pop(),s+3.1+.03*i,.15) for i in range(30)];[add(fx,tick(900+90*i),s+3.95+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.05,1.1);add(fx,levelup(),s+4.66,.16);cheer(s+4.66,s+5.6,.22)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.3+.06*i,.22) for i in range(12)];[add(fx,tick(900+90*i),s+2.1+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.55,.7);[add(fx,thud(),s+3.0+.05*i,.22) for i in range(18)];add(fx,boom(1.4),s+3.85,1.2);add(fx,levelup(),s+4.72,.16);cheer(s+4.72,s+5.4,.2)
s=S['e_march'];add(fx,bell(880,.7),s+.05,.2);stampede(s+.1,s+3.0,.26);add(fx,boom(1.2),s+.66,1.);add(fx,scratch(),s+1.48,.3);[flip(s+x,.55) for x in(1.9,2.3,2.7)];quack(s+2.85,.2)
s=S['e_tour'];[add(fx,pop(),s+.15+.045*i,.15) for i in range(24)];[add(fx,tick(900+90*i),s+.85+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+1.9,.7);[add(fx,pop(),s+2.3+.035*i,.14) for i in range(34)];add(fx,boom(1.4),s+3.05,1.2);flip(s+3.3,.5);flip(s+3.6,.5);cheer(s+3.1,s+4.3,.2)
s=S['e_wc'];add(fx,boing(),s+.5,.14);add(fx,whoosh(.35),s+.95,.5);[add(fx,thud(),s+1.3+.2*i,.5) for i in range(5)];add(fx,bonk(),s+2.1,.24);plop(s+2.3,.6);add(fx,levelup(),s+2.68,.16)
s=S['g_wall'];add(fx,bell(98,1.6),s+.05,.24);add(fx,whoosh(.6),s+.6,.6);wind(s+.6,s+2.9,.16);[add(fx,thump(),s+.9+.15*i,.35) for i in range(6)];stampede(s+2.8,s+4.9,.26);[add(fx,pop(),s+3.3+.07*i,.2) for i in range(20)];add(fx,boing(),s+4.1,.22)
s=S['g_jam'];[ (add(fx,bell(f,.32),s+x,.20),add(fx,bell(f*1.26,.32),s+x,.20)) for x,f in((.05,330),(.3,392),(.5,330),(.75,440),(1.0,370))];quack(s+.62,.2)
s=S['h_nato'];add(fx,bell(880,.7),s+.05,.2);[ding(s+x,.24) for x in(1.1,1.26,1.5,1.66,1.9)];add(fx,pop(),s+2.12,.8);add(fx,scratch(),s+2.82,.34);add(fx,crickets(.5),s+3.0,.3)
s=S['i_isl'];add(fx,riser(.4),s+.02,.16);add(fx,boom(1.2),s+.45,1.);surf(s,s+5.6,.10);add(fx,whoosh(.4),s+.9,.5);add(fx,boing(),s+2.4,.22);add(fx,pop(),s+2.65,.7);add(fx,boing(),s+3.44,.22);add(fx,pop(),s+3.7,.7);add(fx,bonk(),s+4.34,.22);[add(fx,snap(),s+4.5+.35*i,.2) for i in range(3)];quack(s+5.2,.18)
s=S['j_paris'];wind(s,s+3.9,.10);add(fx,bell(m(45),3.2),s+.2,.17);add(fx,bell(m(52),2.8),s+2.5,.11)
s=S['j_roll'];[add(fx,thud(),s+.1+.12*i,.10) for i in range(19)];add(fx,bell(m(57),2.6),s+.2,.12);add(fx,bell(m(60),2.6),s+1.4,.12)
s=S['j_close'];wind(s,s+3.3,.06);[add(fx,bell(m(x),2.4),s+.15+.9*i,.12) for i,x in enumerate((60,64,67,72))]
s=S['j_end'];[add(fx,bell(m(x),2.6),s+.1+.3*i,.13) for i,x in enumerate((60,67,72,76))]
s=S['m_end'];crowdy(s+.2,s+3.2,.14);add(fx,bell(880,.7),s+.1,.2);[add(fx,thump(),s+x,.9) for x in(1.32,2.06)];crowdy(s+1.2,s+2.4,.22);add(fx,riser(.4),s+2.0,.2);add(fx,braam(33,.8),s+2.48,.32)
fx*=.55;mus*=.56
master(END-.2,[(4.42,4.54,.07),(5.2,5.28,.05),(6.44,6.57,.1),(6.98,7.06,.05),(10.76,10.88,.05),(16.4,16.5,.05),(21.85,21.94,.05),(25.0,25.08,.05),(29.45,29.56,.1),(32.95,33.04,.05),(37.88,37.98,.05),(39.2,39.28,.05),(42.0,42.12,.1),(42.8,42.88,.05),(48.4,48.56,.07),(59.78,59.94,.07)],comp=.18,duck=.6)
