"""score + comedy sound design -> mix.wav"""
from gags import *
END=69.7;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((10.06,10.8,(33,34),1.),(15.95,24.9,(33,36),1.),(25.05,31.4,(33,36),1.),(31.56,38.9,(36,38),1.),(66.1,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.0,(41,48,53,57),.5,1000),(3.7,5.82,(41,48,53,57),.58,1300),(7.86,10.0,(38,45,50,57),.55,1200),(10.9,14.1,(41,48,53,57),.5,1200),(15.05,15.85,(41,48,53,57),.5,1300),(39.1,42.66,(33,36,40),.55,900),(44.2,47.8,(36,43,48,55),.62,1500),(47.95,51.7,(38,45,50,57),.5,1200),(52.5,56.9,(38,45,50,57),.55,1200),(57.9,63.8,(41,48,53,57),.38,700),(64.0,66.0,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.0,st*4,(38,41,43,44,43,41),.22);bass_walk(7.86,10.0,st*4,(38,41,43,44,43,41),.22);bass_walk(10.9,14.1,st*4,(38,41,43,44,43,41),.2);bass_walk(39.1,42.66,st*4,(33,36,38,39,38,36),.22);bass_walk(44.2,47.8,st*2,(36,36,43,36,39,36,41,43),.24);bass_walk(47.95,51.7,st*4,(38,41,43,44,43,41),.2);bass_walk(52.5,56.9,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_keep'];crowdy(s,s+3.0,.26);add(fx,bell(880,.9),s+.1,.24);add(fx,boom(1.2),s+.12,1.1);[add(fx,thud(),s+.5+.35*i,.3) for i in range(7)];add(fx,riser(.9),s+2.0,.22);wind(s+2.95,s+3.64,.30);add(fx,boom(1.2),s+3.17,1.1);add(fx,crickets(.5),s+3.1,.2)
s=S['a_goal'];crowdy(s,s+2.2,.2);ding(s+.95,.34);add(fx,thump(),s+1.26,1.2);add(fx,whoosh(.4),s+1.28,.5);add(fx,boom(1.4),s+1.70,1.4);cheer(s+1.68,s+2.25,.5)
s=S['a_out'];add(fx,scratch(),s+.02,.3);add(fx,boom(1.4),s+.74,1.3);add(fx,bell(147,.9),s+.76,.26);add(fx,trombone(),s+1.1,.17);[add(fx,thud(),s+.95+.28*i,.35) for i in range(3)]
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.08)];add(fx,whoosh(.5),s+.84,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.08,.4);crowdy(s,s+.78,.24);add(fx,bell(880,.7),s+.1,.2)
s=S['b_cab'];add(fx,sparkle(),s+.95,.16);ding(s+.95,.24);[add(fx,thump(),s+x,1.1) for x in(2.2,2.6)];[add(fx,bonk(),s+x,.14) for x in(2.24,2.64)];add(fx,scratch(),s+3.36,.34);add(fx,pop(),s+4.16,.8);add(fx,boing(),s+4.2,.24);add(fx,boom(1.1),s+4.2,1.);[quack(s+4.5+.22*i,.16) for i in range(2)]
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.5+.08*i,.18) for i in range(13)];[add(fx,tick(900+90*i),s+3.0+.045*i,.26) for i in range(3)];add(fx,thump(),s+3.25,.8);add(fx,whoosh(.7),s+3.85,.7);[add(fx,pop(),s+4.5+.06*i,.16) for i in range(32)];[add(fx,tick(900+90*i),s+6.35+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+6.7,1.4);add(fx,levelup(),s+7.66,.17);cheer(s+7.6,s+9.0,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.5+.10*i,.6) for i in range(5)];add(fx,thump(),s+2.2,.8);add(fx,whoosh(.7),s+2.6,.7);[add(fx,thud(),s+3.1+.05*i,.45) for i in range(26)];[add(fx,tick(900+90*i),s+4.05+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.3,1.4);add(fx,levelup(),s+5.4,.17);cheer(s+5.4,s+6.4,.24)
s=S['e_money'];add(fx,bell(880,.7),s+.05,.2);[ding(s+1.8+.10*i,.14) for i in range(10)];add(fx,thump(),s+2.78,.8);add(fx,whoosh(.7),s+3.75,.7);[ding(s+4.2+.07*i,.14) for i in range(22)];add(fx,boom(1.4),s+4.95,1.3);add(fx,levelup(),s+6.4,.17);cheer(s+6.4,s+7.3,.24)
s=S['g_serve'];add(fx,whoosh(.9),s+.05,.6);add(fx,riser(.7),s+.5,.2);[add(fx,pop(),s+1.25+.03*i,.16) for i in range(30)];[add(fx,thump(),s+1.3+.3*i,.55) for i in range(8)];add(fx,boom(1.2),s+3.14,1.1)
s=S['g_kpop'];add(fx,scratch(),s+.05,.3);add(fx,boom(1.2),s+.9,1.1);add(fx,pop(),s+1.5,.6);cheer(s+1.5,s+5.1,.32);add(fx,boom(1.1),s+3.2,1.);add(fx,sparkle(),s+3.95,.24);add(fx,sparkle(),s+4.4,.2);add(fx,whoosh(.4),s+3.8,.4)
s=S['g_sub'];surf(s,s+4.5,.08);add(fx,bell(1480,1.1),s+.5,.14);plop(s+.8,.6);add(fx,levelup(),s+1.3,.13);[add(fx,snap(),s+2.65+.11*i,.3) for i in range(9)];ding(s+2.7,.3);[plop(s+2.95+.08*i,.35) for i in range(7)];add(fx,crickets(.5),s+3.9,.24);add(fx,bonk(),s+3.96,.22)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.18) for x in(.72,.88,2.14,2.30)];add(fx,boom(1.2),s+1.56,1.1);add(fx,scratch(),s+2.86,.34);add(fx,boom(1.2),s+2.95,1.2);add(fx,bell(620,.2),s+4.16,.3);[add(fx,bell(f,.24),s+4.35+.13*i,.13) for i,f in enumerate((523,659,784,659,523))]
s=S['i_60'];add(fx,scratch(),s+.04,.24);add(fx,riser(.6),s+.4,.14);add(fx,bell(98,1.8),s+1.16,.24);add(fx,bell(m(57),2.),s+3.3,.13);add(fx,bell(m(60),2.),s+4.2,.13);add(fx,bell(m(64),2.2),s+5.2,.13);ding(s+4.7,.14)
s=S['j_end'];wind(s+.1,s+2.1,.04);add(fx,bell(m(45),3.0),s+.1,.13);add(fx,bell(m(52),2.2),s+1.1,.11)
s=S['m_end'];crowdy(s+.3,s+3.4,.14);add(fx,bell(880,.7),s+.48,.2);[add(fx,thump(),s+x,.9) for x in(1.23,2.06)];crowdy(s+1.2,s+2.5,.22);add(fx,riser(.5),s+1.98,.2);add(fx,braam(33,.8),s+2.54,.32)
fx*=.58;mus*=.60
master(END-.2,[(3.05,3.60,.16),(5.84,5.92,.05),(6.95,7.80,.35),(14.15,14.85,.14),(24.92,25.0,.04),(31.44,31.52,.04),(38.95,39.04,.04),(47.82,47.9,.04),(51.75,52.4,.14),(57.5,57.62,.05),(63.84,63.94,.06),(66.0,66.08,.06)],comp=.18,duck=.6)
