"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.05;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.05,8.1,(33,36),1.),(8.25,9.3,(33,34),1.),(13.1,19.1,(33,36),1.),(19.3,25.1,(33,36),1.),(25.3,29.3,(36,38),1.),(45.5,48.6,(33,34),1.),(53.4,56.7,(33,36),1.),(61.6,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.0,(33,36,40),.6,700),(4.15,5.9,(38,45,50,57),.55,1200),(9.5,11.5,(41,48,53,57),.5,1200),(11.6,12.95,(33,36,40),.5,900),(29.45,32.8,(41,48,53,57),.5,1200),(33.0,36.4,(33,36,40),.5,900),(36.5,41.0,(38,45,50,57),.55,900),(41.2,45.2,(41,48,53,57),.5,1200),(48.75,53.3,(33,36,40),.5,900),(57.0,61.4,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,4.0,st*4,(33,36,38,39,38,36),.24);bass_walk(29.45,32.8,st*4,(38,41,43,44,43,41),.2);bass_walk(33.0,36.4,st*4,(33,36,38,39,38,36),.2);bass_walk(48.75,53.3,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_divers'];surf(s,s+4.,.08);[add(fx,bell(980,1.1),s+x,.09) for x in(.1,1.5,2.9)];[plop(s+.2+.27*i,.18) for i in range(14)];add(fx,riser(1.),s+.1,.22);add(fx,metal(.5,.7),s+.05,.24);add(fx,whoosh(.7),s+.7,.4);add(fx,boom(1.4),s+3.42,1.4)
s=S['a_movie'];add(fx,snap(),s+.36,.9);add(fx,thud(),s+.36,1.4);add(fx,braam(33,.8),s+1.05,.34);cheer(s+1.,s+1.9,.24);[flip(s+.6+.1*i,.2) for i in range(6)]
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.80)];add(fx,whoosh(.5),s+.46,.65);add(fx,riser(.6),s+1.55,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.28,.4);crowdy(s,s+1.2,.24);add(fx,bell(880,.7),s+.32,.2)
s=S['b_pals'];add(fx,sparkle(),s+.1,.10);add(fx,levelup(),s+.95,.10);add(fx,scratch(),s+1.92,.26);[add(fx,bonk(),s+2.25+.17*i,.17) for i in range(7)];[add(fx,boing(),s+2.4+.4*i,.09) for i in range(3)];stampede(s+2.2,s+3.5,.2);add(fx,boom(1.),s+2.2,.8)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.85+.045*i,.16) for i in range(22)];[add(fx,tick(900+90*i),s+2.35+.09*i,.26) for i in range(4)];add(fx,boom(1.1),s+2.74,1.);add(fx,whoosh(.6),s+3.4,.65);[add(fx,pop(),s+3.82+.045*i,.16) for i in range(17)];[add(fx,tick(900+90*i),s+4.42+.09*i,.26) for i in range(3)];add(fx,thump(),s+4.7,.8);add(fx,whoosh(.5),s+4.85,.6);add(fx,levelup(),s+5.22,.17);crowdy(s+5.2,s+6.2,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.3+.08*i,.5) for i in range(9)];[add(fx,tick(900+90*i),s+2.72+.09*i,.26) for i in range(2)];add(fx,thump(),s+2.95,.8);add(fx,whoosh(.6),s+3.1,.65);[add(fx,thud(),s+3.55+.07*i,.5) for i in range(13)];[add(fx,tick(900+90*i),s+4.1+.09*i,.26) for i in range(3)];add(fx,boom(1.8),s+4.78,1.8);add(fx,levelup(),s+5.32,.17);crowdy(s+5.3,s+6.,.24)
s=S['e_sea'];surf(s,s+4.1,.12);add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.5),s+1.6,.5);[(add(fx,thud(),s+x,1.3),add(fx,horn_fx(),s+x,.0) if 0 else plop(s+x,.3)) for x in(1.78,2.1)];[add(fx,bell(980,1.),s+x,.09) for x in(2.55,2.86)];jetfly(s+2.9,s+4.1,.44);add(fx,boom(1.1),s+3.3,.9)
s=S['e_nah'];ding(s+.1,.24);add(fx,sparkle(),s+.15,.16);add(fx,scratch(),s+1.0,.34);add(fx,whoosh(.5),s+1.15,.7);jetfly(s+1.2,s+1.9,.3);add(fx,metal(.5,1.),s+1.75,.40);add(fx,crickets(.7),s+1.9,.12);add(fx,boing(),s+2.45,.12)
s=S['g_plan'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(.6),s+1.1,.2);add(fx,boom(1.),s+1.74,.8);add(fx,scratch(),s+2.55,.24);add(fx,crickets(.9),s+2.6,.16);add(fx,whoosh(.5),s+3.3,.6);add(fx,boing(),s+5.33,.22);[add(fx,tick(900+70*i),s+5.38+.055*i,.22) for i in range(12)];add(fx,thud(),s+6.06,1.8);plop(s+6.1,.3);add(fx,levelup(),s+6.3,.15)
s=S['h_call'];add(fx,bell(880,.7),s+.08,.2);[add(fx,bell(1320+120*(i%2),.16),s+.2+.09*i,.10) for i in range(8)];[add(fx,pop(),s+1.1+.06*i,.28) for i in range(17)];[add(fx,thump(),s+x,.8) for x in(1.35,2.63)];add(fx,riser(.8),s+3.2,.34)
s=S['h_gran'];add(fx,boom(1.8),s+.06,1.9);add(fx,braam(33,.8),s+.06,.42);[add(fx,metal(.3,1.1),s+x,.34) for x in(.78,1.4,1.75)];[add(fx,bonk(),s+x,.24) for x in(1.0,1.55,2.0)];crowdy(s+.1,s+2.2,.26);add(fx,scratch(),s+2.3,.18);add(fx,crickets(.6),s+2.5,.12)
s=S['i_hist'];add(fx,riser(.9),s+.15,.26);add(fx,boom(1.3),s+1.22,1.3);add(fx,levelup(),s+1.3,.14);[add(fx,pop(),s+1.25+.09*i,.28) for i in range(7)];add(fx,thump(),s+3.46,.9);add(fx,bell(880,.7),s+3.5,.2);add(fx,whoosh(.5),s+4.6,.65);add(fx,boom(1.4),s+5.44,1.5);add(fx,braam(33,.8),s+5.46,.36);[add(fx,pop(),s+5.65+.08*i,.28) for i in range(8)];cheer(s+6.7,s+8.,.24);add(fx,scratch(),s+6.78,.2)
s=S['j_side'];wind(s+.2,s+4.4,.05);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),2.6),s+2.9,.11)
s=S['m_end'];crowdy(s+.3,s+3.3,.14);add(fx,bell(880,.7),s+.6,.2);[add(fx,thump(),s+x,.9) for x in(1.32,2.20)];crowdy(s+1.3,s+2.6,.22);add(fx,riser(.5),s+2.25,.2);add(fx,braam(33,.8),s+2.74,.32)
fx*=.58;mus*=.60
master(END-.2,[(5.95,6.03,.05),(29.26,29.36,.04),(45.26,45.38,.05),(48.62,48.72,.03),(56.84,56.98,.06)],comp=.18,duck=.6)
