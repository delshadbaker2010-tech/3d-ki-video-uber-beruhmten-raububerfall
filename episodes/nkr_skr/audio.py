"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.7;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((3.35,5.3,(36,38),1.1),(5.45,8.75,(33,34),1.),(14.8,16.4,(33,36),1.),(17.6,20.1,(36,38),1.),(24.7,30.5,(36,38),1.),(36.25,38.9,(33,34),1.),(41.2,43.0,(33,36),1.),(47.6,50.7,(33,36),1.),(52.2,53.9,(33,34),1.),(61.4,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0,3.25,(38,45,50,57),.5,1100),(8.85,12.7,(33,40,45),.55,700),(12.85,14.7,(33,40,45),.55,900),(16.5,17.5,(41,48,53,57),.5,1200),(20.15,24.6,(41,48,53,57),.55,1300),(30.65,32.9,(41,48,53,57),.5,1300),(33.1,36.2,(33,40,45),.55,700),(39.0,41.1,(41,48,53,57),.55,1400),(43.0,47.5,(38,45,50,57),.5,1200),(50.85,52.2,(33,40,45),.55,800),(55.95,61.1,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(20.15,24.6,st*4,(38,41,43,44,43,41),.22);bass_walk(39.0,41.1,st*4,(38,41,43,44,43,41),.2);bass_walk(43.0,47.4,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_trash'];wind(s,s+3.2,.12);[add(fx,pop(),s+.2+.24*i,.10,rng.uniform(-.6,.6)) for i in range(8)];add(fx,riser(1.6),s+.7,.28);k=q(1.1);add(fx,np.sin(tau*(1500*k-420*k*k))*np.sin(np.pi*k/1.1)**.7,s+1.4,.05);add(fx,thud(),s+2.55,2.);add(fx,bonk(),s+2.57,.5)
s=S['a_kpop'];crowdy(s,s+2.1,.34);add(fx,boom(1.3),s+1.18,1.);[add(fx,whoosh(.2),s+x,.3,p) for x,p in((.05,-.5),(.6,.5))];[add(fx,bell(m(n),.5),s+.1+.11*i,.09) for i,n in enumerate((72,76,79,84,79,84,88,84,91,88))]
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.05,.65)];add(fx,riser(1.0),s+1.4,.28);add(fx,braam(33,.9),s+2.58,.4);crowdy(s,s+3.3,.2)
s=S['b_war'];wind(s,s+3.9,.16);add(fx,thud(),s+.87,1.2);growl(s+1.2,1.,.10);add(fx,braam(31,1.2),s+1.6,.36);add(fx,crickets(.8),s+3.0,.06)
s=S['c_sold'];add(fx,bell(880,.7),s+.03,.2);[add(fx,thud(),s+.25+.225*i,.8) for i in range(12)];[add(fx,pop(),s+.20+.045*i,.12,-.4) for i in range(25)];[add(fx,pop(),s+2.5+.03*i,.2,.5) for i in range(9)];add(fx,boom(1.2),s+1.95,1.)
s=S['c_yikes'];add(fx,scratch(),s+.02,.26);add(fx,boing(),s+.2,.2)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.22);jetfly(s,s+1.3,.4);jetfly(s+1.0,s+2.6,.42);add(fx,sparkle(),s+1.88,.12)
s=S['d_bi'];k=q(2.45);pt=np.sin(tau*14*k)>.55;add(fx,noise(2.45,80,900)*pt*(.7+.3*np.sin(tau*1.3*k)),s,.34);add(fx,scratch(),s+.02,.2);[add(fx,bonk(),s+x,.2) for x in(.7,1.5)];add(fx,trombone(),s+1.3,.09)
s=S['d_mus'];add(fx,boom(1.),s+.54,.8);[add(fx,snap(),s+.1+.33*i,.2,rng.uniform(-.5,.5)) for i in range(4)];murmur(s,s+1.3,.10)
s=S['d_cook'];[add(fx,pop(),s+.05+.09*i,.14,rng.uniform(-.5,.5)) for i in range(5)];add(fx,thump(),s+.04,.9)
s=S['e_money'];add(fx,bell(880,.7),s+.05,.22);[add(fx,bell(1760+200*i,.4),s+.98+.09*i,.10) for i in range(5)];[add(fx,pop(),s+x,.45) for x in(2.40,2.92)];[add(fx,bell(m(n),.6),s+3.65+.08*i,.10) for i,n in enumerate((72,76,79,84,88))]
s=S['e_aura'];add(fx,braam(33,1.1),s+.05,.36);add(fx,levelup(),s+.35,.15)
s=S['f_win'];crowdy(s,s+1.0,.32);add(fx,levelup(),s+.15,.12);add(fx,scratch(),s+1.0,.32);add(fx,crickets(.9),s+1.4,.07);add(fx,thump(),s+1.5,.8)
s=S['f_seoul'];murmur(s,s+1.,.12);add(fx,whoosh(.6),s+1.0,.4);[add(fx,tick(1000+60*i),s+1.15+.07*i,.24) for i in range(10)];add(fx,riser(.8),s+2.3,.3)
s=S['f_guns'];[(add(fx,boom(1.),s+.18+.13*((i*3)%8),.55,rng.uniform(-.6,.6)),add(fx,snap(),s+.18+.13*((i*3)%8),.3)) for i in range(8)]
s=S['f_main'];[add(fx,beep(1250,.05),s+.1+.16*i,.12) for i in range(8)];[add(fx,heart(),s+x,1.1) for x in(.1,.55,1.0)];add(fx,boom(1.1),s+1.04,.9)
s=S['g_fake'];[add(fx,pluck(n),s+.12*i,.08) for i,n in enumerate((60,64,67,72,67,64,67,72,76))];add(fx,scratch(),s+2.05,.3);add(fx,boom(1.2),s+2.2,1.);add(fx,crickets(.8),s+3.15,.09);[add(fx,snap(),s+4.05+.14*i,.2) for i in range(5)]
s=S['g_who'];add(fx,bonk(),s+.08,.4);add(fx,boing(),s+.62,.2)
s=S['h_pole'];wind(s,s+5.4,.10)
for x,f0,f1 in((.65,240,520),(2.45,240,840)): k=q(.8);add(fx,np.sin(tau*(f0*k+(f1-f0)*k*k/1.6))*.8,s+x,.055);add(fx,noise(.8,300,1500),s+x,.10)
[add(fx,bell(m(n),.8),s+x,.14) for x,n in((1.45,76),(3.25,84))];add(fx,thud(),s+3.25,1.4);add(fx,bonk(),s+3.95,.4);add(fx,trombone(),s+4.3,.09)
s=S['i_squad'];crowdy(s,s+3.,.18);[(add(fx,whoosh(.16),s+x-.16,.4),add(fx,thud(),s+x,2.3)) for x in(1.56,2.62)];add(fx,boom(1.4),s+2.62,1.);growl(s+2.7,.5,.12);add(fx,scratch(),s+3.1,.26);add(fx,crickets(1.1),s+3.6,.08)
s=S['j_quiet'];wind(s,s+5.2,.08);add(fx,bell(m(57),2.4),s+.75,.12);add(fx,bell(m(52),2.6),s+4.4,.12)
s=S['m_end'];crowdy(s+.3,s+5.2,.14);[add(fx,thump(),s+x,.9) for x in(1.06,1.75,3.08,3.70)];add(fx,bell(880,.7),s+2.38,.2);crowdy(s+3.05,s+4.2,.24);add(fx,riser(.7),s+3.5,.2);add(fx,braam(33,1.),s+4.22,.32)
fx*=.62;mus*=.66
master(END-.2,[(2.08,2.18,.06),(4.40,4.49,.05),(21.84,21.93,.05),(41.06,41.16,.06),(53.24,53.34,.06)],comp=.18,duck=.6)
