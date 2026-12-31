"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.0;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((5.1,7.6,(33,36),1.),(7.7,8.55,(33,34),1.),(11.7,17.9,(33,36),1.),(18.0,23.1,(33,36),1.),(24.6,30.4,(36,38),1.),(32.85,35.6,(33,36),1.),(43.3,45.2,(33,36),1.),(53.7,54.9,(33,34),1.),(61.7,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.85,(33,40,45),.55,900),(3.95,5.0,(38,45,50,57),.6,1200),(8.7,10.6,(41,48,53,57),.5,1200),(10.65,11.5,(33,36,40),.5,900),(23.25,24.5,(41,48,53,57),.5,1200),(30.55,32.7,(41,48,53,57),.5,1200),(35.7,38.9,(33,36,40),.5,900),(39.1,41.1,(38,45,50,57),.5,900),(41.35,43.2,(38,45,50,57),.5,900),(45.3,49.2,(41,48,53,57),.5,1200),(49.4,53.6,(33,36,40),.5,900),(55.6,61.5,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.8,st*4,(33,36,38,39,38,36),.22);bass_walk(23.25,24.5,st*4,(38,41,43,44,43,41),.2);bass_walk(35.7,38.9,st*4,(33,36,38,39,38,36),.2);bass_walk(49.4,53.6,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_sink'];surf(s,s+3.9,.12);add(fx,tick(900),s+.42,.6);add(fx,boom(1.6),s+.80,1.7);[plop(s+1.3+.17*i,.20) for i in range(13)];add(fx,metal(.7,.7),s+1.05,.26);add(fx,horn(1.) if 0 else thud(),s+1.6,1.4);add(fx,trombone(),s+3.0,.05)
s=S['a_why'];add(fx,scratch(),s+.02,.30);add(fx,boom(1.),s+.08,.9);[plop(s+.2+.2*i,.22) for i in range(4)];add(fx,crickets(.4),s+.8,.10)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.06)];add(fx,whoosh(.5),s+.82,.65);add(fx,riser(.6),s+1.95,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.04,.4);crowdy(s,s+.9,.24);add(fx,bell(880,.7),s+.3,.2)
s=S['b_ball'];add(fx,sparkle(),s+.1,.10);add(fx,levelup(),s+.88,.12);[add(fx,boing(),s+x,.12) for x in(1.62,2.0)];add(fx,scratch(),s+2.05,.32);add(fx,boom(1.1),s+2.1,1.);[steamy for steamy in()]
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.9+.036*i,.15) for i in range(36)];[add(fx,tick(900+90*i),s+2.10+.09*i,.26) for i in range(5)];add(fx,boom(1.1),s+2.5,1.);add(fx,whoosh(.5),s+2.85,.65);[add(fx,pop(),s+3.3+.06*i,.17) for i in range(10)];[add(fx,tick(900+90*i),s+4.22+.09*i,.26) for i in range(5)];add(fx,thump(),s+4.6,.8);add(fx,whoosh(.5),s+4.92,.65);add(fx,levelup(),s+5.22,.17);crowdy(s+5.15,s+6.3,.24)
s=S['d_sea'];surf(s,s+5.2,.12);add(fx,bell(880,.7),s+.05,.2);[plop(s+1.35+.16*i,.32) for i in range(4)];[add(fx,bell(980,1.),s+x,.09) for x in(2.0,2.6)];add(fx,thump(),s+2.3,.9);add(fx,whoosh(.5),s+2.98,.65);add(fx,crickets(1.1),s+3.9,.14);add(fx,bonk(),s+4.85,.3);add(fx,scratch(),s+4.83,.20)
s=S['d_shop'];rush(s,s+.7,.4);add(fx,metal(.3,1.5),s+.55,.3);ding(s+.62,.22);ding(s+.8,.2);add(fx,levelup(),s+.7,.12)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.9,s+3.2,.36);[add(fx,tick(900+90*i),s+2.0+.09*i,.26) for i in range(5)];add(fx,boom(1.2),s+2.4,1.1);add(fx,sparkle(),s+2.72,.14);add(fx,whoosh(.5),s+3.3,.65);jetfly(s+3.7,s+5.,.24);[add(fx,tick(900+90*i),s+4.4+.09*i,.26) for i in range(4)];add(fx,scratch(),s+5.02,.30);add(fx,trombone(),s+5.15,.05)
s=S['e_thrift'];ding(s+.12,.24);[add(fx,metal(.12,1.),s+.3+.17*i,.13) for i in range(7)];[add(fx,thump(),s+.9+.13*i,.35) for i in range(4)];jetfly(s+1.5,s+2.4,.46);cheer(s+1.7,s+2.3,.22)
s=S['g_march'];add(fx,whoosh(.6),s+.05,.5);add(fx,boom(1.4),s+1.76,1.5);add(fx,riser(.5),s+1.3,.18);add(fx,whoosh(.5),s+2.9,.6);stampede(s+3.,s+5.4,.24);[add(fx,tick(900+110*i),s+3.35+.42*i,.36) for i in range(4)];add(fx,thump(),s+4.62,.8);add(fx,riser(.7),s+5.4,.26)
s=S['g_falls'];wind(s,s+2.2,.22);surf(s,s+2.25,.34);add(fx,boom(1.2),s+.10,1.);[add(fx,boing(),s+x,.10) for x in(.35,.8)];add(fx,scratch(),s+1.15,.34);add(fx,whoosh(.5),s+1.35,.5)
s=S['h_call'];[add(fx,bell(1320+120*(i%2),.16),s+1.05+.09*i,.10) for i in range(9)];add(fx,bell(880,.7),s+.08,.2);add(fx,whoosh(.5),s+2.0,.5);[(add(fx,whoosh(.4),s+x-.2,.4),add(fx,thud(),s+x,2.),add(fx,boom(1.),s+x,.8)) for x in(2.86,3.37,6.71)];add(fx,whoosh(.5),s+3.9,.6);add(fx,pop(),s+4.66,.5);flip(s+4.75,.4);add(fx,scratch(),s+5.64,.30);add(fx,whoosh(.5),s+5.7,.5);cheer(s+6.75,s+7.8,.22)
s=S['i_war'];add(fx,riser(.9),s+.1,.26);add(fx,boom(1.2),s+1.08,1.1);[add(fx,bonk(),s+1.3+.37*i,.14) for i in range(8)];[add(fx,boing(),s+1.5+.7*i,.06) for i in range(4)];stampede(s+1.1,s+3.3,.16);add(fx,riser(.9),s+3.4,.30);add(fx,braam(33,.8),s+4.44,.42);add(fx,levelup(),s+4.5,.18);crowdy(s+4.4,s+6.,.28);add(fx,boom(1.),s+5.35,.8)
s=S['j_check'];wind(s+.2,s+5.9,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),3.),s+3.1,.10);[add(fx,tick(1200),s+x,.10) for x in(3.74,4.08)];add(fx,bell(m(45),2.6),s+5.2,.13)
s=S['m_end'];crowdy(s+.3,s+3.2,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.23,1.97)];crowdy(s+1.2,s+2.5,.22);add(fx,riser(.5),s+2.1,.2);add(fx,braam(33,.8),s+2.60,.32)
fx*=.58;mus*=.60
master(END-.2,[(5.02,5.10,.05),(24.50,24.58,.04),(40.02,40.16,.05),(53.60,53.74,.05),(55.40,55.52,.06)],comp=.18,duck=.6)
