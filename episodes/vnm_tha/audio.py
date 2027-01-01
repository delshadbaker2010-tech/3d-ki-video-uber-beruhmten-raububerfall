"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.5;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((7.95,9.6,(33,34),1.),(14.4,21.55,(33,36),1.),(21.65,27.95,(33,36),1.),(61.6,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.9,(41,48,53,57),0.55,1300),(4.0,6.45,(41,48,53,57),0.58,1500),(6.6,7.9,(38,45,50,57),0.55,1200),(9.75,12.6,(41,48,53,57),0.52,1200),(28.1,33.95,(41,48,53,57),0.6,1600),(34.1,38.9,(33,36,40),0.52,900),(39.05,45.0,(41,48,53,57),0.56,1400),(45.2,49.9,(38,45,50,57),0.52,1200),(50.4,56.2,(33,40,45),0.34,420),(56.25,57.65,(36,43,48,55),0.4,650),(57.7,59.9,(36,43,48,55),0.44,900),(60.0,61.4,(33,40,45),0.32,420)): bed(a,b,n,g,c)
bass_walk(0.05,3.9,st*4,(38,41,43,44,43,41),.2);bass_walk(4.0,6.45,st*4,(38,41,43,44,43,41),.2);bass_walk(6.6,7.9,st*4,(38,41,43,44,43,41),.2);bass_walk(9.75,12.6,st*4,(38,41,43,44,43,41),.2);bass_walk(28.1,33.95,st*4,(38,41,43,44,43,41),.2);bass_walk(39.05,45.0,st*4,(38,41,43,44,43,41),.2);bass_walk(45.2,49.9,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_ship'];add(fx,bell(98,1.4),s+.05,.3);surf(s,s+3.9,.12);add(fx,riser(.5),s+1.7,.18);add(fx,scratch(),s+2.2,.34);add(fx,boom(1.3),s+2.67,1.2);add(fx,crickets(.4),s+3.35,.24)
s=S['a_park'];add(fx,whoosh(.3),s+.02,.5);[add(fx,thud(),s+.5+.16*i,.3) for i in range(5)];[add(fx,bell(520,.12),s+x,.2) for x in(.9,1.05)];ding(s+1.6,.28);quack(s+2.1,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.83)];add(fx,whoosh(.5),s+.5,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+1.6,.24);add(fx,boom(1.1),s+1.1,1.)
s=S['b_ball'];crowdy(s,s+2.,.12);add(fx,sparkle(),s+.7,.2);add(fx,thud(),s+1.9,.9);add(fx,boing(),s+1.92,.2);add(fx,bell(2100,.45),s+2.75,.24);cheer(s+3.0,s+4.6,.34);[add(fx,bonk(),s+3.1+.2*i,.14) for i in range(6)];add(fx,boom(1.3),s+3.05,1.1)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.25+.06*i,.18) for i in range(18)];[add(fx,tick(900+90*i),s+2.55+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+3.5,.7);[add(fx,pop(),s+3.85+.05*i,.16) for i in range(23)];[add(fx,tick(900+90*i),s+5.0+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.3,1.2);add(fx,levelup(),s+6.1,.16);cheer(s+6.1,s+7.1,.24)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);jetfly(s+1.15,s+2.4,.32);[add(fx,tick(900+90*i),s+1.95+.045*i,.26) for i in range(3)];add(fx,whoosh(.7),s+2.3,.7);jetfly(s+2.55,s+4.,.34);[add(fx,tick(900+90*i),s+3.45+.045*i,.26) for i in range(3)];plop(s+4.12,.6);add(fx,crickets(.3),s+4.5,.26);add(fx,trombone(),s+4.75,.10);add(fx,levelup(),s+5.66,.16)
s=S['e_moto'];add(fx,bell(880,.7),s+.05,.22);[add(fx,bell(f_,.11),s+x,.18) for f_,x in((620,1.15),(700,1.32),(560,2.2),(660,2.34),(620,3.0),(740,3.9),(560,4.05))];stampede(s+.5,s+5.4,.22);add(fx,boom(1.5),s+2.98,1.3);add(fx,riser(.5),s+4.2,.2);add(fx,boom(1.4),s+4.72,1.3);cheer(s+4.8,s+5.9,.28);add(fx,levelup(),s+5.6,.16)
s=S['g_sub'];add(fx,bell(98,1.6),s+.05,.24);[plop(s+1.15+.13*i,.42) for i in range(6)];[add(fx,bell(1240,.9),s+x,.15) for x in(1.3,2.2,3.9,4.5)];add(fx,whoosh(.5),s+2.5,.5);add(fx,boom(1.1),s+3.2,.8);[plop(s+3.78+.12*i,.3) for i in range(3)]
s=S['g_gps'];add(fx,bell(98,1.1),s+.05,.24);ding(s+.5,.24);add(fx,scratch(),s+1.5,.35);[add(fx,tick(700+60*i),s+1.62+.13*i,.26) for i in range(10)];add(fx,boom(1.2),s+3.1,1.);quack(s+3.75,.26);[add(fx,tick(1300+70*(i%3)),s+4.25+.10*i,.16) for i in range(13)];add(fx,bonk(),s+5.6,.2)
s=S['h_chat'];add(fx,pop(),s+.1,.5);add(fx,sparkle(),s+1.95,.2);[ding(s+x,.3) for x in(2.55,2.85)];ding(s+3.55,.22);add(fx,scratch(),s+3.75,.34);ding(s+3.95,.22);add(fx,crickets(.4),s+4.45,.26)
s=S['i_war'];wind(s,s+2.8,.13);add(fx,bell(m(45),3.2),s+.1,.17);add(fx,boom(1.8),s+2.1,.45);add(fx,boom(1.6),s+.7,.18)
s=S['i_river'];surf(s,s+3.3,.10);[plop(s+.5+1.3*i,.16) for i in range(3)];[add(fx,bell(m(x),2.8),s+.2+.95*i,.12) for i,x in enumerate((57,60,64))]
s=S['i_in'];surf(s,s+1.4,.05);[add(fx,bell(m(x),2.4),s+.1+.5*i,.13) for i,x in enumerate((60,64,67))]
s=S['i_today'];[add(fx,bell(m(x),1.8),s+.1+.45*i,.12) for i,x in enumerate((72,67,69,72))]
s=S['j_end'];surf(s,s+1.5,.05);add(fx,bell(m(60),2.8),s+.1,.12)
s=S['m_end'];crowdy(s+.3,s+3.8,.14);add(fx,bell(880,.7),s+.95,.2);[add(fx,thump(),s+x,.9) for x in(1.82,2.52)];crowdy(s+1.8,s+3.0,.22);add(fx,riser(.5),s+2.5,.2);add(fx,braam(33,.8),s+3.08,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.85,3.98,.05),(6.42,6.55,.05),(7.85,7.95,.05),(9.55,9.68,.05),(12.5,12.68,.1),(14.2,14.36,.06),(21.5,21.62,.05),(27.9,28.02,.05),(33.95,34.05,.05),(37.1,37.24,.1),(38.85,38.98,.06),(42.95,43.15,.08),(45.0,45.14,.06),(48.95,49.1,.1),(49.9,50.1,.07),(61.4,61.55,.07)],comp=.18,duck=.6)
