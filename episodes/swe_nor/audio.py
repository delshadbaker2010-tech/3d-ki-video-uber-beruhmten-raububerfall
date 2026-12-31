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
for a,b,r,g in((6.46,8.7,(33,36),1.),(8.74,9.48,(33,34),1.),(13.32,18.25,(33,36),1.),(18.34,25.3,(33,36),1.),(25.4,33.05,(36,38),1.),(63.85,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.68,(33,40,45),.55,900),(3.78,6.4,(41,48,53,57),.55,1200),(9.56,13.2,(38,45,50,57),.5,1200),(33.14,36.7,(33,36,40),.55,900),(36.8,39.5,(41,48,53,57),.5,1200),(39.62,41.84,(41,48,53,57),.5,1300),(41.94,43.9,(38,45,50,57),.5,1200),(43.98,48.4,(41,48,53,57),.55,1200),(48.56,51.2,(41,48,53,57),.4,800),(51.26,57.9,(33,36,40),.55,900),(57.98,59.5,(38,45,50,57),.5,1000),(59.66,63.7,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(3.78,6.4,st*4,(38,41,43,44,43,41),.22);bass_walk(9.56,13.2,st*4,(38,41,43,44,43,41),.2);bass_walk(33.14,36.7,st*4,(33,36,38,39,38,36),.2);bass_walk(36.8,41.84,st*4,(38,41,43,44,43,41),.22);bass_walk(43.98,48.4,st*4,(38,41,43,44,43,41),.2);bass_walk(51.26,57.9,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_peng'];wind(s,s+2.3,.05);[quack(s+x,.12) for x in(.18,1.0)];add(fx,riser(.8),s+.6,.2);add(fx,snap(),s+1.42,.6);ding(s+1.7,.28);[add(fx,thud(),s+2.42+.05*i,.6) for i in range(6)];add(fx,boom(1.4),s+2.42,1.4);add(fx,braam(33,.8),s+2.62,.32)
s=S['a_rank'];crowdy(s,s+1.1,.18);add(fx,whoosh(.5),s+.5,.4);ding(s+1.08,.36);add(fx,levelup(),s+1.16,.14);cheer(s+1.1,s+1.7,.24);quack(s+1.45,.18);add(fx,scratch(),s+1.66,.34);add(fx,bonk(),s+1.76,.2);add(fx,boom(1.),s+1.76,1.)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,1.10)];add(fx,whoosh(.5),s+.65,.6);add(fx,riser(.6),s+1.6,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.14,.4);crowdy(s,s+.7,.24);add(fx,bell(880,.7),s+.2,.2)
s=S['b_roast'];add(fx,sparkle(),s+.7,.14);add(fx,scratch(),s+1.56,.26);[(add(fx,pop(),s+2.0+.44*i,.4),add(fx,bonk(),s+2.12+.44*i,.14)) for i in range(3)];crowdy(s+1.7,s+3.7,.26);add(fx,trombone(),s+3.0,.08)
s=S['c_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.35+.10*i,.6) for i in range(5)];[add(fx,tick(900+90*i),s+1.96+.045*i,.26) for i in range(3)];add(fx,whoosh(.6),s+2.4,.65);[add(fx,thud(),s+2.85+.05*i,.5) for i in range(13)];add(fx,boom(1.5),s+3.70,1.4);add(fx,levelup(),s+4.26,.17);cheer(s+4.2,s+5.,.24)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);[jetfly(s+1.35+.3*i,s+2.1+.3*i,.16) for i in range(3)];ding(s+2.94,.28);cheer(s+2.9,s+3.5,.2);add(fx,whoosh(.6),s+3.3,.65);[jetfly(s+3.9+.22*i,s+4.6+.22*i,.14) for i in range(4)];[add(fx,tick(900+90*i),s+4.86+.045*i,.26) for i in range(3)];add(fx,boom(1.6),s+5.28,1.4);add(fx,levelup(),s+6.06,.17);cheer(s+6.0,s+6.9,.22)
s=S['e_sea'];add(fx,bell(880,.7),s+.05,.2);surf(s,s+5.2,.10);[plop(s+1.8+.25*i,.16) for i in range(12)];[add(fx,bell(1240,1.0),s+2.9+.77*i,.14) for i in range(3)];add(fx,riser(1.),s+3.9,.24);add(fx,bell(98,1.4),s+4.7,.24)
s=S['e_hum'];add(fx,boom(1.6),s+.12,1.5);plop(s+.3,.5);add(fx,pop(),s+.37,.5);add(fx,trombone(),s+1.2,.14);[add(fx,sparkle(),s+1.2+.4*i,.1) for i in range(3)];cheer(s+1.2,s+2.2,.18)
s=S['g_snow'];add(fx,whoosh(.6),s+.05,.5);[add(fx,pop(),s+.95+.03*i,.18) for i in range(32)];wind(s+1.3,s+3.6,.16);add(fx,boom(1.2),s+2.06,1.1);add(fx,riser(.7),s+2.75,.24)
s=S['g_inv'];add(fx,bell(740,.18),s+.05,.2);add(fx,bell(740,.3),s+.28,.2);stampede(s+.1,s+2.6,.12);[add(fx,boing(),s+.5+.45*i,.09) for i in range(4)];add(fx,bell(660,.25),s+1.7,.18);add(fx,levelup(),s+1.5,.12)
s=S['g_shop'];[plop(s+.05+.07*i,.18) for i in range(20)];ding(s+.3,.26);add(fx,sparkle(),s+.7,.14);[add(fx,thud(),s+1.25+.10*i,.45) for i in range(8)];add(fx,levelup(),s+1.3,.14);cheer(s+1.2,s+2.2,.22)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.0+.05*i,.2) for i in range(14)];add(fx,thump(),s+1.05,.9);cheer(s+1.1,s+1.9,.2)
s=S['h_money'];add(fx,whoosh(.5),s+.05,.4);[add(fx,tick(1200+17*i),s+1.1+.04*i,.14) for i in range(48)];ding(s+1.12,.34);ding(s+2.6,.28);add(fx,snap(),s+3.0,.8);add(fx,boom(1.4),s+3.14,1.3);[flip(s+3.2+.12*i,.22) for i in range(10)];cheer(s+3.2,s+4.4,.22)
s=S['i_tog'];add(fx,riser(.9),s+.1,.18);add(fx,sparkle(),s+1.55,.22);add(fx,bell(880,.9),s+1.6,.16);[add(fx,thump(),s+1.8+.36*i,.4) for i in range(3)]
s=S['i_vote'];add(fx,boom(1.1),s+.08,1.);[flip(s+1.95+.09*i,.18) for i in range(24)];cheer(s+2.3,s+4.5,.22);ding(s+3.9,.24);add(fx,scratch(),s+4.62,.26);add(fx,crickets(.7),s+4.8,.2);[plop(s+5.28+.12*i,.3) for i in range(3)];add(fx,bonk(),s+5.44,.2);add(fx,trombone(),s+5.75,.10)
s=S['i_break'];wind(s,s+1.6,.12);add(fx,snap(),s+.5,.8);add(fx,metal(.2,.5),s+.52,.14);add(fx,boom(1.2),s+1.04,1.2);add(fx,braam(33,.7),s+1.05,.3)
s=S['j_fire'];wind(s+.2,s+4.1,.05);[add(fx,snap(),s+.5+.47*i,.10) for i in range(8)];add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(1240,.8),s+2.05,.10);add(fx,bell(m(52),2.4),s+2.9,.11)
s=S['m_end'];crowdy(s+.3,s+3.7,.14);add(fx,bell(880,.7),s+.54,.2);[add(fx,thump(),s+x,.9) for x in(1.34,2.40)];crowdy(s+1.3,s+2.8,.22);add(fx,riser(.5),s+2.3,.2);add(fx,braam(33,.8),s+2.82,.32)
fx*=.58;mus*=.60
master(END-.2,[(6.36,6.44,.05),(18.22,18.30,.04),(33.02,33.10,.04),(48.38,48.50,.05),(56.16,56.60,.18),(59.46,59.60,.06),(63.70,63.80,.06)],comp=.18,duck=.6)
