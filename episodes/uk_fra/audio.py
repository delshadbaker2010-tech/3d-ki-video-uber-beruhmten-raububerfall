"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((1.5,4.7,(33,36),1.),(8.35,11.9,(33,34),1.),(13.95,17.0,(36,38),1.),(17.2,23.3,(33,36),1.),(23.5,28.0,(33,36),1.),(29.1,32.5,(36,38),1.),(35.75,38.5,(33,36),1.),(40.2,41.9,(36,38),1.),(47.4,48.45,(33,36),1.),(58.85,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,1.42,(38,45,50,57),.6,1200),(4.85,6.45,(38,45,50,57),.5,1100),(6.6,8.2,(33,40,45),.5,900),(12.05,13.85,(41,48,53,57),.5,1200),(32.6,35.6,(38,45,50,57),.5,900),(38.6,40.1,(41,48,53,57),.5,1200),(42.1,45.3,(33,40,45),.55,900),(45.5,47.3,(41,48,53,57),.5,1200),(48.6,53.2,(33,36,40),.5,900),(53.45,58.7,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,1.42,st*4,(38,41,43,44,43,41),.24);bass_walk(6.6,8.2,st*4,(33,36,38,39,38,36),.2);bass_walk(42.1,45.3,st*4,(33,36,38,39,38,36),.2);bass_walk(48.6,53.2,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_bonk'];wind(s,s+4.7,.07);[add(fx,bell(980,1.),s+x,.12) for x in(.15,.85)];horn(s+.4,.10);add(fx,thud(),s+1.45,2.5);add(fx,metal(.4,1.6),s+1.46,.55);add(fx,bonk(),s+1.5,.4);add(fx,boom(1.4),s+2.48,.8);slam(s+3.68,.9);add(fx,boing(),s+3.9,.14)
s=S['a_ocean'];add(fx,whoosh(.6),s+.05,.5);surf(s,s+1.7,.10);add(fx,pop(),s+1.0,.5);add(fx,bonk(),s+1.08,.2)
s=S['a_how'];surf(s,s+1.7,.09);add(fx,scratch(),s+.02,.30);add(fx,crickets(1.),s+.6,.10)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.12,1.02)];add(fx,riser(.9),s+2.9,.28);add(fx,braam(33,.8),s+2.97,.4);crowdy(s,s+3.7,.22)
s=S['b_war'];add(fx,sparkle(),s+.5,.12);add(fx,scratch(),s+1.72,.30);[add(fx,metal(.12,1.2),s+1.95+.24*i,.12) for i in range(9)];[add(fx,tick(800+120*i),s+x,.36) for i,x in enumerate((1.95,2.55,3.,3.4,3.72))];add(fx,boom(1.4),s+4.07,1.3);add(fx,trombone(),s+4.3,.06)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);stampede(s+.1,s+3.,.28);add(fx,boom(1.1),s+2.24,1.);[add(fx,pop(),s+3.1+.05*i,.16) for i in range(14)];add(fx,thump(),s+4.04,.8);add(fx,levelup(),s+4.80,.17);crowdy(s+4.8,s+6.2,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);add(fx,noise(5.4,40,170),s+.1,.26);[add(fx,pop(),s+.1+.05*i,.14) for i in range(14)];[add(fx,pop(),s+2.55+.04*i,.14) for i in range(20)];add(fx,thump(),s+1.86,.9);add(fx,boom(1.2),s+3.14,1.1);add(fx,levelup(),s+4.64,.17);crowdy(s+4.6,s+5.6,.22)
s=S['e_two'];surf(s,s+3.5,.13);add(fx,bell(880,.7),s+.05,.2);horn(s+.9,.24);add(fx,boom(1.4),s+2.10,1.2);horn(s+2.15,.2)
s=S['e_one'];surf(s,s+3.1,.08);add(fx,thump(),s+.14,.8);add(fx,crickets(.6),s+.4,.08);add(fx,riser(.5),s+1.02,.25);add(fx,boom(1.5),s+1.08,1.3);[add(fx,bell(520,.9),s+1.3+.4*i,.09) for i in range(3)];add(fx,levelup(),s+2.14,.12)
s=S['f_uk'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.2,s+2.,.42);add(fx,whoosh(.6),s+1.3,.55);add(fx,boom(1.3),s+2.12,1.2);jetfly(s+1.8,s+2.8,.28)
s=S['f_fr'];[add(fx,metal(.10,1.5),s+.15+.32*i,.12) for i in range(5)];add(fx,thump(),s+.44,.9);add(fx,boom(1.2),s+1.74,1.1);add(fx,levelup(),s+1.8,.17);add(fx,sparkle(),s+2.3,.12);crowdy(s+1.7,s+3.4,.22)
s=S['g_map'];add(fx,whoosh(.5),s+.05,.4);add(fx,pop(),s+.12,.4);[add(fx,tick(900+70*i),s+1.75+.11*i,.30) for i in range(6)];add(fx,scratch(),s+2.9,.18)
s=S['g_train'];rush(s+.2,s+2.0,.26);[add(fx,thump(),s+.3+.2*i,.35) for i in range(8)];horn(s+1.0,.28);add(fx,boom(1.1),s+1.26,.9);add(fx,scratch(),s+1.94,.34);add(fx,bell(1760,.9),s+2.04,.2);add(fx,bell(1760,.9),s+2.18,.2)
s=S['h_nato'];[add(fx,bell(1320+120*(i%2),.16),s+.05+.09*i,.10) for i in range(5)];add(fx,crickets(.7),s+.95,.11);add(fx,thump(),s+1.82,.8);[add(fx,snap(),s+x,.12) for x in(1.2,1.6,2.3,2.7,3.2)];add(fx,boom(1.2),s+2.80,1.);add(fx,thud(),s+3.76,2.);add(fx,boing(),s+4.1,.12)
s=S['j_quiet'];wind(s+.2,s+5.2,.04);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),3.),s+2.5,.10);add(fx,bell(m(45),2.6),s+4.64,.13)
s=S['m_end'];crowdy(s+.3,s+3.7,.14);add(fx,bell(880,.7),s+.57,.2);[add(fx,thump(),s+x,.9) for x in(1.52,2.14)];crowdy(s+1.5,s+2.8,.22);add(fx,riser(.5),s+2.76,.2);add(fx,braam(33,.8),s+2.82,.32)
fx*=.56;mus*=.58
master(END-.2,[(1.34,1.42,.05),(6.44,6.54,.05),(47.24,47.36,.05),(53.24,53.38,.06)],comp=.18,duck=.6)
