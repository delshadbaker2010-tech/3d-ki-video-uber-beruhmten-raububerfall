"""score + comedy sound design -> mix.wav"""
from gags import *
END=68.0;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.45,8.95,(33,36),1.),(9.0,10.3,(33,34),1.),(13.65,21.15,(33,36),1.),(21.25,26.7,(33,36),1.),(26.8,33.8,(36,38),1.),(62.7,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.7,(33,36,40),.6,700),(4.75,6.3,(38,45,50,57),.55,1200),(10.4,13.5,(41,48,53,57),.5,1200),(33.9,39.6,(33,36,40),.55,900),(39.75,43.3,(38,45,50,57),.5,900),(43.4,49.7,(38,45,50,57),.5,1200),(49.85,55.0,(41,48,53,57),.5,1200),(55.05,58.6,(33,36,40),.6,800),(58.75,62.5,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,4.7,st*4,(33,36,38,39,38,36),.24);bass_walk(10.4,13.5,st*4,(38,41,43,44,43,41),.2);bass_walk(33.9,39.6,st*4,(33,36,38,39,38,36),.2);bass_walk(49.85,55.0,st*4,(38,41,43,44,43,41),.2);bass_walk(55.05,58.6,st*4,(33,36,38,39,38,36),.24)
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
s=S['a_plan'];flip(s+.08,.3);add(fx,whoosh(.4),s+.08,.5);add(fx,riser(1.),s+.4,.24);add(fx,boom(1.4),s+1.52,1.4);add(fx,braam(33,.8),s+1.54,.4);add(fx,thump(),s+2.24,.9);add(fx,scratch(),s+2.6,.2)
s=S['a_too'];flip(s+.08,.3);add(fx,whoosh(.4),s+.08,.5);add(fx,boom(1.2),s+.72,1.2);add(fx,levelup(),s+.8,.15)
s=S['a_what'];add(fx,scratch(),s+.05,.3);add(fx,thud(),s+.38,1.5);add(fx,bonk(),s+.40,.26);add(fx,crickets(.7),s+.8,.16)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,1.10)];add(fx,whoosh(.5),s+.6,.65);add(fx,riser(.6),s+1.9,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.26,.4);crowdy(s,s+1.3,.24);add(fx,bell(880,.7),s+.28,.2)
s=S['b_pals'];add(fx,sparkle(),s+.95,.16);add(fx,levelup(),s+1.05,.13);add(fx,scratch(),s+1.78,.3);add(fx,crickets(.9),s+2.0,.18);add(fx,boing(),s+2.3,.12)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.9+.028*i,.14) for i in range(52)];[add(fx,tick(900+90*i),s+2.4+.09*i,.26) for i in range(4)];add(fx,boom(1.8),s+3.76,1.7);cheer(s+3.7,s+4.3,.22);add(fx,whoosh(.6),s+3.95,.65);[add(fx,pop(),s+4.75+.22*i,.44) for i in range(3)];add(fx,trombone(),s+5.35,.14)
s=S['c_stad'];cheer(s+.05,s+1.2,.4);add(fx,boom(1.),s+.6,1.);add(fx,horn(),s+.2,.0) if 0 else None
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+.6+.05*i,.5) for i in range(30)];add(fx,boom(1.8),s+2.05,1.7);add(fx,whoosh(.6),s+2.3,.65);[add(fx,thud(),s+3.0+.3*i,.7) for i in range(2)];[add(fx,tick(900+90*i),s+3.36+.09*i,.26) for i in range(3)];add(fx,crickets(.5),s+3.7,.16)
s=S['d_park'];ding(s+.1,.28);[add(fx,metal(.12,2.),s+.2+.24*i,.16) for i in range(4)];add(fx,bonk(),s+.75,.22)
s=S['e_sea'];surf(s,s+7.,.10);add(fx,bell(880,.7),s+.05,.2);[plop(s+1.95+.075*i,.24) for i in range(11)];[add(fx,tick(900+90*i),s+2.05+.045*i,.24) for i in range(4)];add(fx,bell(196,1.2),s+2.9,.2);add(fx,boom(1.5),s+3.9,1.3);add(fx,whoosh(.6),s+4.1,.65);[add(fx,boing(),s+4.6+.3*i,.09) for i in range(2)];add(fx,scratch(),s+5.18,.32);add(fx,thud(),s+5.24,1.6);add(fx,trombone(),s+5.85,.16)
s=S['g_border'];add(fx,whoosh(.6),s+.05,.5);[add(fx,tick(700+16*i),s+1.4+.036*i,.18) for i in range(48)];add(fx,riser(.8),s+2.0,.24);[add(fx,tick(900+90*i),s+3.25+.045*i,.24) for i in range(4)];add(fx,boom(1.5),s+3.9,1.4);add(fx,bonk(),s+4.62,.2);add(fx,boing(),s+5.2,.14)
s=S['g_cold'];wind(s,s+3.7,.17);add(fx,sparkle(),s+.55,.12);[add(fx,tick(1500),s+1.25+.06*i,.14) for i in range(14)];add(fx,boom(1.1),s+1.2,1.);[add(fx,bell(f,.3),s+2.42+.14*i,.16) for i,f in enumerate((880,660,440))];add(fx,crickets(.7),s+2.95,.16)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1320+120*(i%2),.16),s+.95+.09*i,.10) for i in range(6)];[add(fx,pop(),s+1.55+.022*i,.2) for i in range(30)];add(fx,thump(),s+1.62,.9);add(fx,whoosh(.5),s+2.08,.65);[add(fx,bell(1180+120*(i%2),.16),s+2.25+.08*i,.11) for i in range(3)];add(fx,snap(),s+2.5,.6);add(fx,boom(1.2),s+3.05,1.);add(fx,riser(.7),s+4.5,.2);add(fx,scratch(),s+5.4,.34);add(fx,crickets(.8),s+5.55,.2)
s=S['i_store'];add(fx,riser(.9),s+.2,.2);[add(fx,thump(),s+x,.5) for x in(1.2,1.6,2.0,2.4)];add(fx,whoosh(.6),s+2.95,.6);add(fx,boom(1.6),s+3.72,1.6);add(fx,levelup(),s+3.8,.17);cheer(s+3.8,s+5.2,.26);add(fx,metal(.5,.8),s+3.76,.24)
s=S['i_heist'];[add(fx,thud(),s+.1+.21*i,.5) for i in range(10)];add(fx,metal(.5,.6),s+.3,.3);add(fx,boom(1.2),s+.66,1.1);plop(s+2.28,.5);[add(fx,boing(),s+2.4+.35*i,.14) for i in range(3)];[add(fx,bell(740 if i%2 else 560,.26),s+2.35+.24*i,.14) for i in range(5)]
s=S['j_sky'];wind(s+.2,s+3.8,.05);jetfly(s+.6,s+3.4,.16);add(fx,bell(m(45),3.2),s+.3,.13);add(fx,bell(m(52),2.6),s+2.8,.11)
s=S['m_end'];crowdy(s+.3,s+4.6,.14);add(fx,bell(880,.7),s+.7,.2);[add(fx,thump(),s+x,.9) for x in(1.66,2.48)];crowdy(s+1.6,s+3.9,.22);add(fx,riser(.7),s+3.2,.24);add(fx,braam(33,.8),s+4.0,.32)
fx*=.58;mus*=.60
master(END-.2,[(6.34,6.42,.05),(33.78,33.88,.04),(39.62,39.70,.04),(49.68,49.80,.05),(58.6,58.74,.06),(62.56,62.66,.06)],comp=.18,duck=.6)
