"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.3;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,3.85,(33,34),.95),(3.95,7.4,(33,34),1.),(14.35,16.4,(33,36),1.),(17.95,21.1,(33,36),1.),(26.3,26.95,(33,36),1.),(28.8,30.05,(33,36),1.),(33.05,37.55,(36,38),1.),(44.5,47.1,(33,36),1.),(52.25,53.8,(33,36),1.),(53.9,57.35,(36,38),1.),(61.1,END-.3,(33,34),.95)): phonk(a,b,st,r,g)
for a,b,n,g,c in((7.5,11.35,(38,45,50,57),.5,1200),(11.4,13.25,(33,40,45),.55,700),(16.45,17.9,(41,48,53,57),.5,1200),(21.2,26.25,(41,48,53,57),.5,1300),(27.0,28.75,(33,40,45),.5,700),(30.1,33.0,(41,48,53,57),.5,1200),(37.6,41.15,(33,40,45),.55,800),(41.2,44.4,(41,48,53,57),.5,1200),(47.2,52.2,(33,40,45),.55,800),(57.45,61.0,(45,52,57,60),.6,1100)): bed(a,b,n,g,c)
bass_walk(7.5,11.3,st*4,(33,36,38,39,38,36),.2);bass_walk(22.7,26.2,st*4,(38,41,43,44,43,41),.22);bass_walk(30.1,33.,st*4,(38,41,43,44,43,41),.2);bass_walk(41.2,44.4,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_ball'];crowdy(s,s+1.6,.14);add(fx,noise(1.6,60,420),s,.45);[add(fx,tick(350),s+.12*i,.2) for i in range(12)];add(fx,riser(1.2),s+.3,.3)
s=S['a_pm'];[add(fx,noise(.3,2000,8000),s+x,.13) for x in(.1,.55,1.0,1.7)];growl(s+.1,1.,.13);add(fx,boom(1.4),s+1.38,1.1);add(fx,braam(33,1.1),s+1.38,.42)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.08,.85)];crowdy(s,s+1.4,.2)
s=S['b_sib'];[add(fx,boing(),s+.12+.571*i,.14) for i in range(4)];[add(fx,pop(),s+.12+.571*i,.2) for i in range(4)]
s=S['c_final'];crowdy(s,s+2.1,.26);whis(s+.05,.3,.08);add(fx,heart(),s+1.4,.9);add(fx,heart(),s+1.8,.9)
s=S['c_needs'];add(fx,riser(.6),s,.22);add(fx,whoosh(.3),s+.6,.6);add(fx,snap(),s+.80,.6);crowdy(s+.8,s+1.7,.24)
s=S['c_roll'];add(fx,crickets(.9),s+.05,.07);add(fx,scratch(),s+.85,.25);add(fx,noise(1.8,60,420),s+1.,.5);add(fx,boom(1.3),s+1.9,.9);add(fx,trombone(),s+2.1,.09)
s=S['c_bowl'];add(fx,noise(.6,60,420),s,.5);[(add(fx,snap(),s+.62+.045*i,.5,rng.uniform(-.6,.6)),add(fx,thud(),s+.62+.045*i,.5)) for i in range(7)];add(fx,bonk(),s+.68,.4);crowdy(s+.7,s+2.,.2)
s=S['c_legal'];add(fx,bell(1760,.8),s+.1,.15);add(fx,boom(1.2),s+1.5,1.);add(fx,braam(33,1.),s+1.5,.42)
s=S['c_cow'];[add(fx,thud(),s+.22+.449*i,1.2) for i in range(5)];[add(fx,snap(),s+x,.3,p) for x,p in((.1,-.4),(.9,.4),(1.6,-.2))];add(fx,braam(33,1.),s+1.88,.36);murmur(s,s+2.5,.13)
s=S['c_rule'];flip(s+.05,.5);add(fx,thud(),s+.57,2.4);add(fx,boom(1.),s+.57,.8)
s=S['d_war'];add(fx,whoosh(.25),s,.35);add(fx,thump(),s+.25,.9);add(fx,sparkle(),s+.3,.12);add(fx,braam(38,.9),s+.9,.28)
s=S['d_me'];[add(fx,boing(),s+1.4+.26*i,.10) for i in range(4)];add(fx,riser(.7),s+1.45,.22);[add(fx,thump(),s+x,.9) for x in(2.18,2.26)];growl(s+1.5,.7,.09)
s=S['d_dict'];flip(s+.05,.6);[add(fx,thump(),s+x,.7) for x in(1.02,1.18,1.42)];add(fx,bell(m(79),1.),s+1.42,.13)
s=S['d_dmg'];add(fx,thud(),s+.02,2.2);add(fx,bonk(),s+.04,.5);[add(fx,beep(900-90*i,.05),s+.4+.07*i,.10) for i in range(7)];add(fx,boom(1.2),s+.48,.9)
s=S['d_ger'];add(fx,pluck(57),s+.1,.16);add(fx,pluck(64),s+.25,.16);add(fx,levelup(),s+1.78,.15);add(fx,bonk(),s+2.36,.4)
s=S['e_horse'];stampede(s,s+2.6,.34);crowdy(s,s+2.6,.24);add(fx,braam(33,1.),s+1.05,.32);add(fx,levelup(),s+1.72,.14)
s=S['e_split'];[add(fx,thump(),s+x,.8) for x in(.08,.25)];growl(s+.2,1.2,.09);add(fx,riser(.9),s+.9,.26)
s=S['e_three'];[add(fx,whoosh(.28),s+x,.4) for x in(.92,1.92)];[add(fx,bell(m(n),1.),s+x,.13) for n,x in((72,.05),(74,1.05),(76,2.05))];[add(fx,heart(),s+1.05+.42*i,1.) for i in range(2)];[add(fx,tick(1400+80*i),s+2.1+.07*i,.22) for i in range(9)]
s=S['e_who'];add(fx,crickets(1.2),s+.05,.09);add(fx,bonk(),s+.08,.3)
s=S['f_flags'];wind(s,s+1.8,.12);[add(fx,pluck(n),s+.15*i,.09) for i,n in enumerate((60,64,67,72,67,64,60,64,67,72,76,72))]
s=S['f_change'];growl(s+.1,.6,.07);add(fx,boom(1.2),s+1.98,1.);add(fx,braam(33,1.),s+1.98,.36)
s=S['g_const'];add(fx,riser(.6),s,.18);flip(s+1.75,.6);[add(fx,tick(),s+2.05+.22*i,.4) for i in range(4)];add(fx,boom(1.4),s+3.14,1.1);add(fx,scratch(),s+3.0,.2);add(fx,crickets(1.),s+4.0,.06)
s=S['g_go'];[add(fx,boing(),s+.1+.3*i,.10) for i in range(4)];add(fx,trombone(),s+.5,.12)
s=S['h_rugby'];crowdy(s,s+2.8,.34);horn(s+.1,.16);[add(fx,tick(),s+.70+.21*i,.4) for i in range(7)];add(fx,bonk(),s+2.0,.35)
s=S['h_cook'];add(fx,noise(.7,200,900),s,.25);[add(fx,pop(),s+.05+.1*i,.14,rng.uniform(-.5,.5)) for i in range(6)];add(fx,trombone(),s+.1,.10)
s=S['i_back'];add(fx,noise(3.6,120,900),s,.10);[add(fx,bell(m(n),1.8),s+1.5+.10*i,.10) for i,n in enumerate((60,64,67,72,76))];add(fx,sparkle(),s+1.6,.08);add(fx,levelup(),s+2.6,.08)
s=S['m_end'];crowdy(s,s+5.,.10);[add(fx,thump(),s+x,.8) for x in(1.25,2.82,3.62)];add(fx,braam(33,1.),s+1.3,.28);[add(fx,tick(),s+3.75+.2*i,.18) for i in range(4)]
fx*=.62;mus*=.66
master(END-.2,[(2.96,3.04,.06),(13.2,13.3,.08),(17.86,17.94,.06),(26.2,26.31,.08),(53.0,53.1,.05)],comp=.18,duck=.6)
