"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0.05,2.95,(33,34),.8),(3.55,5.5,(33,36),1.),(5.62,8.45,(33,34),1.),(17.70,18.8,(33,36),1.),(18.95,25.8,(33,36),1.),(25.95,31.3,(36,38),1.),(31.45,33.9,(33,36),1.),(35.75,40.05,(36,38),1.),(51.0,52.8,(36,38),1.),(60.2,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((8.65,14.35,(41,48,53,57),.55,1200),(14.5,17.6,(38,45,50,57),.5,900),(34.0,35.6,(33,40,45),.45,800),(40.2,41.6,(41,48,53,57),.5,1300),(41.8,43.9,(33,40,45),.5,800),(44.05,48.8,(38,45,50,57),.55,1000),(48.95,50.9,(41,48,53,57),.5,1300),(53.95,60.0,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(8.65,13.3,st*4,(38,41,43,44,43,41),.22);bass_walk(14.5,17.6,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_rock'];surf(s,s+5.5,.14);foot(s+.5,s+2.7,.17,.55);moo(s+.15,.7,.10);growl(s+1.2,.8,.12);add(fx,riser(.9),s+2.55+.9,.3);add(fx,scratch(),s+3.42,.3);add(fx,boom(1.4),s+3.53,1.4);baa(s+3.9,.13);baa(s+4.62,.10);add(fx,boom(1.),s+5.0,.8)
s=S['b_vs'];moo(s+.08,.6,.12);growl(s+.9,.6,.12);[add(fx,thump(),s+x,.9) for x in(.06,.86)];add(fx,riser(.8),s+2.26,.28);add(fx,braam(33,.9),s+2.3,.4);crowdy(s,s+2.9,.22)
s=S['b_mini'];add(fx,scratch(),s+.02,.16);[add(fx,pop(),s+x,.3) for x in(.9,1.1)];add(fx,thud(),s+1.56,1.5);add(fx,whoosh(.4),s+2.3,.35);[add(fx,pop(),s+3.64+.11*i,.22) for i in range(9)];add(fx,boing(),s+4.2,.14);add(fx,thud(),s+4.98,2.1);add(fx,crickets(.6),s+5.25,.09)
s=S['c_city'];surf(s,s+4.3,.12);[add(fx,pop(),s+x,.35) for x in(.55,.75)];add(fx,boom(1.),s+1.22,.9);growl(s+2.35,.9,.24,70);add(fx,boing(),s+2.6,.14);moo(s+3.2,.7,.17);add(fx,braam(33,.9),s+3.28,.38)
s=S['d_tank'];k=q(6.9);add(fx,noise(6.9,40,240)*(.7+.3*np.sin(tau*9*k)),s,.5);add(fx,bell(880,.7),s+.05,.2);moo(s+1.5,.6,.11);add(fx,boom(1.),s+1.44,.7);[add(fx,thump(),s+2.95+.10*i,.6) for i in range(7)];add(fx,boom(1.4),s+3.64,1.2);growl(s+4.4,.7,.15);add(fx,levelup(),s+4.72,.15);add(fx,snap(),s+5.42,.35)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+.2,s+2.1,.40);add(fx,boom(1.2),s+2.12,1.);add(fx,whoosh(.7),s+2.55,.55);jetfly(s+2.5,s+5.3,.32);add(fx,levelup(),s+3.56,.17);add(fx,sparkle(),s+4.2,.12)
s=S['f_sub'];surf(s,s+2.6,.13);add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1320,.9),s+x,.12) for x in(.55,1.05)];plop(s+1.45,.9);add(fx,boom(1.4),s+1.88,1.1)
s=S['f_zero'];surf(s,s+1.7,.10);add(fx,crickets(.6),s+.05,.08);quack(s+.60,.14);[drop(s+1.2+.13*i,.16) for i in range(4)];add(fx,trombone(),s+1.22,.11)
s=S['f_money'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1700+37*(i%9),.3),s+1.5+.045*i,.07,rng.uniform(-.5,.5)) for i in range(26)];add(fx,boom(1.2),s+2.28,1.);[add(fx,bell(2200+50*(i%5),.4),s+3.27+.10*i,.07,rng.uniform(-.5,.5)) for i in range(9)];moo(s+3.3,.6,.12)
s=S['g_win'];crowdy(s,s+1.5,.30);[add(fx,bell(m(n),.9),s+.12+.10*i,.10) for i,n in enumerate((72,76,79))];add(fx,scratch(),s+1.50,.36);add(fx,crickets(.8),s+1.8,.08);add(fx,braam(33,1.),s+2.70,.38)
s=S['g_nato'];rain(s,s+4.8,.13);add(fx,whoosh(.4),s+.1,.4);add(fx,thump(),s+1.1,.9);add(fx,riser(.7),s+2.3,.26);add(fx,boom(1.4),s+2.38,1.2);add(fx,boing(),s+3.92,.18);add(fx,thud(),s+3.93,1.6)
s=S['h_cup'];crowdy(s,s+1.8,.16);add(fx,riser(1.),s+2.1,.26);[add(fx,bell(m(n),.8),s+2.02+.11*i,.10) for i,n in enumerate((67,72,76))];add(fx,boom(1.3),s+3.26,1.2);crowdy(s+3.26,s+3.98,.40);add(fx,scratch(),s+3.98,.34);add(fx,crickets(.7),s+4.2,.10)
s=S['j_quiet'];surf(s,s+6.,.07);add(fx,bell(m(57),2.6),s+.4,.11);add(fx,bell(m(60),2.6),s+2.7,.08);add(fx,bell(m(52),2.4),s+4.88,.13)
s=S['m_end'];crowdy(s+.3,s+3.2,.14);add(fx,bell(880,.7),s+.50,.2);[add(fx,thump(),s+x,.9) for x in(1.10,1.50)];moo(s+1.1,.4,.10);growl(s+1.5,.4,.12);crowdy(s+1.1,s+2.,.22);add(fx,riser(.5),s+1.95,.2);add(fx,braam(33,1.),s+1.98,.32)
fx*=.62;mus*=.66
master(END-.2,[(3.38,3.50,.05),(13.42,13.54,.05),(41.62,41.76,.05),(52.80,52.94,.05),(53.74,53.86,.06)],comp=.18,duck=.6)
