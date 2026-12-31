"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.4;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.5,5.4,(33,36),1.),(5.55,8.6,(33,34),1.),(12.3,18.2,(33,36),1.),(18.3,23.8,(33,36),1.),(23.9,28.75,(36,38),1.),(30.3,31.05,(33,36),1.),(42.4,43.6,(33,36),1.),(50.6,52.4,(33,34),1.),(58.65,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.15,(33,40,45),.55,900),(3.25,4.4,(38,45,50,57),.6,1200),(8.7,10.6,(41,48,53,57),.5,1200),(10.65,12.1,(38,45,50),.5,900),(28.85,29.7,(33,40),.4,500),(31.15,35.3,(38,45,50,57),.5,900),(35.45,38.6,(41,48,53,57),.5,1200),(38.7,42.3,(33,36,40),.5,900),(43.7,48.2,(41,48,53,57),.5,1200),(48.3,50.5,(33,36,40),.5,900),(52.6,58.5,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.1,st*4,(33,36,38,39,38,36),.22);bass_walk(31.2,35.3,st*4,(38,41,43,44,43,41),.2);bass_walk(38.7,42.3,st*4,(33,36,38,39,38,36),.2);bass_walk(48.3,50.5,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_lock'];[add(fx,metal(.12,1.3),s+.12+.21*i,.16) for i in range(7)];add(fx,thump(),s+.1,.9);add(fx,thud(),s+1.6,2.);add(fx,metal(.35,1.1),s+2.82,.40);add(fx,crickets(.5),s+2.2,.08)
s=S['a_beast'];add(fx,riser(1.1),s+.15,.34);add(fx,boom(1.6),s+1.36,1.6);add(fx,braam(33,.8),s+1.36,.4);jetfly(s+.9,s+2.2,.34);add(fx,levelup(),s+1.45,.15)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.78)];add(fx,whoosh(.5),s+.5,.6);add(fx,riser(.9),s+2.3,.28);add(fx,braam(33,.8),s+2.36,.4);crowdy(s,s+3.2,.22)
s=S['b_pals'];add(fx,sparkle(),s+.1,.10);add(fx,whoosh(.4),s+.78,.4);add(fx,pop(),s+1.25,.5);add(fx,scratch(),s+1.95,.30);add(fx,boom(1.),s+2.07,.8)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.9+.045*i,.16) for i in range(22)];[add(fx,tick(900+90*i),s+1.95+.045*i,.26) for i in range(5)];add(fx,boom(1.1),s+2.14,1.);add(fx,whoosh(.5),s+3.02,.65);[add(fx,pop(),s+3.35+.045*i,.16) for i in range(18)];[add(fx,tick(900+90*i),s+4.0+.045*i,.26) for i in range(5)];add(fx,thump(),s+4.2,.8);add(fx,whoosh(.5),s+4.72,.65);add(fx,levelup(),s+4.96,.17);crowdy(s+4.9,s+6.,.24)
s=S['d_money'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.5),s+1.27,.6);[ding(s+1.75+.06*i,.09) for i in range(15)];add(fx,boom(1.2),s+2.62,1.1);add(fx,sparkle(),s+3.42,.16);[flip(s+3.45+.11*i,.30) for i in range(10)];add(fx,levelup(),s+4.80,.17);crowdy(s+4.75,s+5.5,.22)
s=S['e_sea'];surf(s,s+4.9,.12);add(fx,bell(880,.7),s+.05,.2);[plop(s+1.55+.13*i,.24) for i in range(6)];add(fx,thump(),s+2.4,.9);add(fx,whoosh(.5),s+3.0,.6);[plop(s+3.42+.028*i,.16) for i in range(23)];add(fx,boom(1.3),s+3.98,1.2)
s=S['e_boo'];[add(fx,bell(980,1.),s+x,.10) for x in(.08,)];add(fx,boom(1.4),s+.98,1.6);add(fx,scratch(),s+.99,.24);add(fx,whoosh(.4),s+1.5,.4);add(fx,metal(.3,1.9),s+1.6,.3)
s=S['g_fly'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(1.1),s+.2,.22);jetfly(s+1.2,s+3.4,.42);[add(fx,tick(800+80*i),s+1.5+.21*i,.26) for i in range(9)];add(fx,scratch(),s+3.36,.24);[add(fx,tick(1100+300*(i%2)),s+3.5+.16*i,.36) for i in range(5)]
s=S['g_jap'];[add(fx,bell(990 if i%2 else 1320,.4),s+.08+.18*i,.10) for i in range(3)];rush(s+.7,s+2.,.42);add(fx,whoosh(.7),s+.95,.6);add(fx,scratch(),s+1.1,.24);[add(fx,boing(),s+2.75+.57*i,.10) for i in range(2)]
s=S['g_ger'];[add(fx,bell(990 if i%2 else 740,.5),s+.05+.22*i,.12) for i in range(3)];[(flip(s+x,.5),add(fx,tick(900),s+x,.3)) for x in(.9,1.66,2.42)];wind(s+.9,s+3.7,.13);add(fx,crickets(1.4),s+1.1,.14);add(fx,trombone(),s+2.45,.05);add(fx,boom(1.2),s+3.84,1.2);add(fx,bonk(),s+4.1,.26)
s=S['h_call'];[add(fx,bell(1320+120*(i%2),.16),s+.05+.09*i,.10) for i in range(9)];[add(fx,pop(),s+1.62+.034*i,.30) for i in range(28)];add(fx,whoosh(.5),s+2.98,.6);cheer(s+2.1,s+3.0,.20);add(fx,boom(1.),s+2.2,.8);add(fx,whoosh(.5),s+3.7,.5);add(fx,boom(1.2),s+4.04,1.1)
s=S['h_usa'];add(fx,scratch(),s+.04,.34);add(fx,crickets(.8),s+.9,.10);add(fx,bell(880,.7),s+2.38,.22);add(fx,whoosh(.5),s+2.26,.5);crowdy(s+2.4,s+3.5,.22);add(fx,thud(),s+3.62,2.);add(fx,boing(),s+3.85,.14)
s=S['j_quiet'];wind(s+.2,s+5.8,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),3.),s+2.8,.10);add(fx,bell(m(45),2.6),s+5.18,.13)
s=S['m_end'];crowdy(s+.3,s+3.7,.14);add(fx,bell(880,.7),s+.56,.2);[add(fx,thump(),s+x,.9) for x in(1.34,1.88)];crowdy(s+1.3,s+2.4,.22);add(fx,riser(.5),s+2.34,.2);add(fx,braam(33,.8),s+2.40,.32)
fx*=.58;mus*=.60
master(END-.2,[(4.42,4.50,.05),(29.70,29.78,.04),(42.30,42.44,.05),(52.42,52.55,.06)],comp=.18,duck=.6)
