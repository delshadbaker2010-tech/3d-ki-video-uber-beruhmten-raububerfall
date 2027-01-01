"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((9.0,10.1,(33,34),1.),(10.15,16.9,(33,36),1.),(17.05,21.8,(33,36),1.),(46.25,49.0,(33,36),1.),(52.85,53.85,(33,36),1.),(62.0,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.4,(41,48,53,57),0.58,1500),(3.5,8.9,(33,36,40),0.6,1600),(9.0,10.1,(38,45,50,57),0.6,1400),(21.9,23.25,(33,36,40),0.58,1500),(23.35,28.0,(38,45,50,57),0.54,1100),(28.1,30.1,(41,48,53,57),0.58,1500),(30.25,34.85,(38,45,50,57),0.58,1500),(35.0,36.4,(33,40,45),0.36,600),(36.55,39.4,(33,36,40),0.6,1600),(39.55,46.1,(41,48,53,57),0.54,1300),(49.1,52.75,(33,36,40),0.58,1500),(54.0,61.85,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.05,3.4,st*4,(38,41,43,44,43,41),.2);bass_walk(3.5,8.9,st*4,(38,41,43,44,43,41),.2);bass_walk(21.9,23.25,st*4,(38,41,43,44,43,41),.2);bass_walk(28.1,30.1,st*4,(38,41,43,44,43,41),.2);bass_walk(30.25,34.85,st*4,(38,41,43,44,43,41),.2);bass_walk(36.55,39.4,st*4,(38,41,43,44,43,41),.2);bass_walk(39.55,46.1,st*4,(38,41,43,44,43,41),.2);bass_walk(49.1,52.75,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_nerd'];surf(s,s+3.4,.10);[add(fx,tick(900+60*i),s+.35+.12*i,.16) for i in range(6)];add(fx,scratch(),s+1.42,.22);add(fx,boom(1.3),s+1.56,1.1);add(fx,riser(.7),s+2.6,.24)
s=S['a_claw'];surf(s,s+5.4,.10);add(fx,whoosh(.5),s+.45,.6);add(fx,metal(.4,2),s+1.02,.34);add(fx,boom(1.6),s+1.02,1.4);add(fx,creak(.7) if 'creak' in globals() else whoosh(.7),s+1.6,.3);quack(s+2.05,.20);add(fx,whoosh(.4),s+2.35,.3);plop(s+2.98,.8);crowdy(s+1.6,s+4.4,.18);add(fx,boom(1.1),s+4.70,1.);quack(s+5.15,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.36,.86)];add(fx,whoosh(.4),s+.52,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.7,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(700+30*i),s+1.6+.06*i,.20) for i in range(14)];add(fx,thump(),s+2.36,.8);add(fx,whoosh(.7),s+2.90,.7);[add(fx,tick(620+14*i),s+3.4+.05*i,.18) for i in range(16)];add(fx,boom(1.3),s+3.98,1.1);ding(s+4.58,.3);add(fx,levelup(),s+5.10,.16);cheer(s+5.10,s+6.0,.2)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.3+.08*i,.28) for i in range(5)];add(fx,thump(),s+2.0,.8);add(fx,whoosh(.7),s+2.30,.6);[add(fx,thud(),s+2.9+.03*i,.18) for i in range(26)];add(fx,boom(1.6),s+3.42,1.4);add(fx,levelup(),s+4.18,.18);cheer(s+4.18,s+4.8,.3)
s=S['d_park'];[add(fx,thud(),s+.05+.06*i,.4) for i in range(7)];add(fx,trombone(),s+.55,.13);quack(s+1.1,.24)
s=S['g_isl'];add(fx,bell(98,1.6),s+.05,.24);surf(s+.5,s+4.6,.12);[add(fx,pop(),s+1.5+.085*i,.22) for i in range(19)];add(fx,riser(.5),s+3.3,.24);add(fx,boom(1.6),s+3.86,1.4);[ding(s+3.95+.09*i,.10) for i in range(7)]
s=S['g_miss'];plop(s+.12,.8);add(fx,boing(),s+.2,.2);[(plop(s+.95+.07*i,.4)) for i in range(7)];add(fx,trombone(),s+1.15,.12);quack(s+1.7,.22)
s=S['h_race'];add(fx,boom(1.4),s+.12,1.1);stampede(s+.1,s+4.7,.34);crowdy(s,s+4.7,.20);add(fx,scratch(),s+1.1,.22);add(fx,sparkle(),s+2.58,.26);cheer(s+3.75,s+4.6,.26)
s=S['h_fall'];add(fx,whoosh(.3),s+.05,.7);add(fx,bonk(),s+.42,.5);add(fx,boom(1.3),s+.43,1.35);add(fx,crickets(.6),s+.9,.24)
s=S['h_won'];add(fx,levelup(),s+.1,.28);cheer(s+.1,s+1.65,.45);add(fx,boom(1.3),s+.56,1.);add(fx,scratch(),s+1.66,.20);add(fx,sparkle(),s+1.9,.3);quack(s+2.6,.22)
s=S['i_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1250+250*(i%2),.16),s+.95+.07*i,.14) for i in range(9)];add(fx,pop(),s+1.36,.8);ding(s+1.45,.22);[add(fx,bell(1250+250*(i%2),.16),s+2.88+.07*i,.16) for i in range(9)];add(fx,pop(),s+3.9,.8);ding(s+4.0,.22);add(fx,scratch(),s+5.16,.28);add(fx,boom(1.1),s+5.56,1.1);add(fx,trombone(),s+5.75,.10)
s=S['k_jet'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.26);jetfly(s+1.2,s+2.8,.38);add(fx,boom(1.5),s+2.12,1.3)
s=S['k_pack'];[add(fx,pop(),s+x,.6) for x in(.1,.45)];ding(s+.5,.16);add(fx,crickets(.8),s+1.15,.20);add(fx,boom(1.2),s+1.67,1.1);add(fx,bell(1500,.3),s+2.5,.18);add(fx,trombone(),s+2.7,.11);quack(s+3.3,.24)
s=S['k_win'];add(fx,boom(1.3),s+.06,1.1);add(fx,levelup(),s+.1,.22);cheer(s+.05,s+1.05,.36)
s=S['l_march'];wind(s,s+4.1,.10);add(fx,bell(m(45),3.6),s+.1,.15);add(fx,bell(m(52),3.2),s+2.3,.11)
s=S['l_helm'];wind(s,s+3.9,.07);[add(fx,bell(m(x),2.6),s+.2+.4*i,.11) for i,x in enumerate((60,64,67))]
s=S['m_end'];crowdy(s+.2,s+3.7,.14);add(fx,bell(880,.7),s+.38,.2);[add(fx,thump(),s+x,.9) for x in(1.42,2.00)];crowdy(s+1.,s+2.6,.22);add(fx,riser(.4),s+2.35,.2);add(fx,braam(33,.8),s+2.78,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.4,3.52,.05),(4.36,4.48,.14),(8.9,9.02,.05),(10.1,10.2,.06),(14.05,14.16,.08),(16.95,17.05,.05),(20.36,20.48,.13),(21.8,21.92,.06),(23.25,23.36,.05),(27.0,27.12,.14),(28.0,28.12,.06),(30.1,30.24,.06),(34.86,34.98,.10),(36.44,36.56,.10),(39.44,39.56,.05),(42.3,42.42,.08),(46.14,46.26,.06),(48.18,48.3,.12),(49.0,49.12,.05),(52.74,52.88,.08),(53.84,54.0,.06),(61.86,62.02,.07)],comp=.18,duck=.6)
