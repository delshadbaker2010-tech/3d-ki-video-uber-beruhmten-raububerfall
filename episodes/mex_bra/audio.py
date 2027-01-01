"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.7;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.07,11.05,(33,36),1.),(11.1,11.86,(33,34),1.),(14.62,20.8,(33,36),1.),(20.9,27.3,(33,36),1.),(27.42,32.55,(36,38),1.),(59.33,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.28,(33,36,40),.6,800),(3.36,6.75,(41,48,53,57),.55,1200),(6.84,10.0,(38,45,50,57),.55,1200),(11.94,14.5,(41,48,53,57),.5,1200),(32.66,34.08,(41,48,53,57),.5,1200),(34.18,36.45,(33,36,40),.55,900),(36.54,39.24,(33,36,40),.6,900),(39.34,46.9,(38,45,50,57),.5,1200),(47.05,51.5,(33,36,40),.55,900),(51.6,56.4,(41,48,53,57),.55,1300),(56.54,59.2,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.28,st*4,(33,36,38,39,38,36),.24);bass_walk(3.36,6.75,st*4,(38,41,43,44,43,41),.22);bass_walk(6.84,10.0,st*4,(38,41,43,44,43,41),.2);bass_walk(34.18,39.24,st*4,(33,36,38,39,38,36),.22);bass_walk(39.34,46.9,st*4,(38,41,43,44,43,41),.2);bass_walk(47.05,51.5,st*4,(33,36,38,39,38,36),.22);bass_walk(51.6,56.4,st*4,(38,41,43,44,43,41),.22)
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
s=S['a_ships'];surf(s,s+2.1,.14);add(fx,bell(98,1.6),s+.1,.30);add(fx,boom(1.4),s+.92,1.3);add(fx,braam(33,.8),s+.94,.34);add(fx,riser(.5),s+1.5,.2)
s=S['a_bake'];add(fx,scratch(),s+.02,.34);ding(s+.3,.34);add(fx,bell(1240,.3),s+.52,.2);add(fx,bell(1240,.3),s+.70,.2);add(fx,bonk(),s+.85,.16)
s=S['a_lob'];surf(s,s+3.4,.10);add(fx,riser(.6),s+.1,.22);plop(s+.74,.6);add(fx,boom(1.3),s+.82,1.3);[add(fx,snap(),s+1.05+.16*i,.35) for i in range(14)];[plop(s+1.1+.12*i,.3) for i in range(4)];add(fx,boing(),s+1.95,.18);add(fx,bonk(),s+2.4,.2)
s=S['b_two'];ding(s+.78,.3);add(fx,pop(),s+.80,.5);add(fx,whoosh(.5),s+1.35,.5);[add(fx,snap(),s+1.6+.2*i,.25) for i in range(7)];add(fx,pop(),s+2.2,.5);add(fx,levelup(),s+2.25,.14)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.60)];add(fx,whoosh(.5),s+.28,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.1,.4);crowdy(s,s+.7,.24);add(fx,bell(880,.7),s+.1,.2)
s=S['b_cool'];add(fx,sparkle(),s+.7,.16);[add(fx,thump(),s+x,.6) for x in(1.78,1.98,2.12)];add(fx,scratch(),s+1.72,.28);[add(fx,bonk(),s+2.16+.1*i,.16) for i in range(5)];crowdy(s+2.1,s+2.65,.4)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.1+.06*i,.18) for i in range(14)];[add(fx,tick(900+90*i),s+2.36+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.6,.8);add(fx,whoosh(.6),s+2.85,.65);[add(fx,pop(),s+3.3+.04*i,.16) for i in range(26)];[add(fx,tick(900+90*i),s+4.3+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.0,1.4);add(fx,levelup(),s+5.56,.17);cheer(s+5.5,s+6.25,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.3+.05*i,.5) for i in range(18)];[add(fx,tick(900+90*i),s+2.8+.045*i,.26) for i in range(3)];add(fx,boom(1.3),s+2.95,1.2);add(fx,whoosh(.6),s+3.25,.65);add(fx,bonk(),s+4.28,.24);wind(s+4.2,s+5.8,.16);add(fx,crickets(1.2),s+4.45,.24);add(fx,levelup(),s+5.9,.17)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.2);[jetfly(s+1.5+.22*i,s+2.2+.22*i,.15) for i in range(5)];[add(fx,tick(900+90*i),s+2.72+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+3.1,1.2);add(fx,whoosh(.6),s+3.3,.65);jetfly(s+3.9,s+4.7,.12);add(fx,trombone(),s+4.5,.14)
s=S['e_car'];add(fx,bell(740,.16),s+.06,.22);add(fx,bell(740,.4),s+.28,.22);[add(fx,boing(),s+.3+.3*i,.13) for i in range(4)];add(fx,bonk(),s+.95,.2)
s=S['g_map'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(.6),s+1.0,.22);[add(fx,pop(),s+1.2+.03*i,.16) for i in range(26)];add(fx,boom(1.1),s+1.74,1.1)
s=S['g_jung'];wind(s,s+2.8,.05);add(fx,crickets(1.3),s,.16);[add(fx,snap(),s+.12+.05*i,.2) for i in range(5)];add(fx,boom(1.),s+.34,1.);add(fx,riser(.3),s+.8,.16);add(fx,boom(1.),s+1.16,1.);[add(fx,tick(600),s+1.2+.05*i,.18) for i in range(6)];add(fx,scratch(),s+1.5,.3);stampede(s+2.0,s+2.8,.24);add(fx,boing(),s+2.0,.16)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);add(fx,levelup(),s+2.05,.14);[add(fx,boom(1.1),s+x,1.) for x in(2.78,3.42)];cheer(s+2.8,s+3.8,.2);add(fx,whoosh(.6),s+3.6,.6);add(fx,riser(.5),s+4.9,.2);add(fx,boom(1.3),s+5.62,1.2);add(fx,snap(),s+5.9,.6);add(fx,trombone(),s+6.6,.12)
s=S['i_stars'];add(fx,riser(.9),s+.1,.18);add(fx,boom(1.1),s+1.14,1.);crowdy(s+1.,s+3.,.14);add(fx,bell(880,.9),s+2.28,.2);[ding(s+3.25+.14*i,.22) for i in range(5)];cheer(s+3.2,s+4.5,.24)
s=S['i_goal'];[add(fx,tick(1100),s+.24*i,.2) for i in range(5)];add(fx,thump(),s+.86,1.1);add(fx,boom(1.4),s+1.20,1.3);cheer(s+1.2,s+2.2,.44);crowdy(s+1.2,s+2.2,.30)
s=S['i_gold'];ding(s+.1,.34);ding(s+1.04,.36);cheer(s,s+1.3,.34);add(fx,levelup(),s+.4,.18)
s=S['i_cook'];crowdy(s,s+1.35,.14);wind(s,s+1.35,.10);[add(fx,snap(),s+.1+.13*i,.18) for i in range(9)];add(fx,boom(1.1),s+.70,1.1);add(fx,trombone(),s+.75,.14)
s=S['j_pitch'];wind(s+.1,s+2.7,.04);add(fx,bell(m(45),3.0),s+.2,.13);add(fx,bell(m(52),2.2),s+1.65,.11)
s=S['m_end'];crowdy(s+.3,s+3.2,.14);add(fx,bell(880,.7),s+.51,.2);[add(fx,thump(),s+x,.9) for x in(1.36,2.00)];crowdy(s+1.3,s+2.4,.22);add(fx,riser(.5),s+1.9,.2);add(fx,braam(33,.8),s+2.42,.32)
fx*=.58;mus*=.60
master(END-.2,[(9.97,10.05,.04),(14.50,14.58,.04),(34.06,34.14,.04),(38.05,38.42,.20),(46.90,47.00,.05),(56.36,56.50,.06),(59.20,59.28,.06)],comp=.18,duck=.6)
