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
for a,b,r,g in((6.26,8.25,(33,36),1.),(8.32,9.3,(33,34),1.),(12.55,18.9,(33,36),1.),(19.05,26.8,(33,36),1.),(26.95,33.4,(36,38),1.),(62.0,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.8,(33,36,40),.6,700),(3.9,6.1,(38,45,50,57),.55,1200),(9.4,12.4,(41,48,53,57),.5,1200),(33.55,39.7,(33,36,40),.55,900),(39.9,43.45,(41,48,53,57),.5,1200),(43.6,50.6,(38,45,50,57),.5,1200),(50.85,55.8,(41,48,53,57),.5,1200),(55.96,61.9,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.8,st*4,(33,36,38,39,38,36),.24);bass_walk(9.4,12.4,st*4,(38,41,43,44,43,41),.2);bass_walk(33.55,39.7,st*4,(33,36,38,39,38,36),.2);bass_walk(39.9,43.45,st*4,(38,41,43,44,43,41),.2);bass_walk(50.85,55.8,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_bear'];wind(s,s+3.8,.05);[add(fx,thud(),s+.17+.349*i,.8) for i in range(8)];stampede(s,s+2.9,.2);add(fx,riser(.9),s+.9,.2);add(fx,boom(1.4),s+1.82,1.1);add(fx,braam(33,.8),s+3.2,.4);add(fx,snap(),s+3.05,.7)
s=S['a_corp'];add(fx,levelup(),s+.06,.2);cheer(s+.05,s+2.2,.3);add(fx,boom(1.),s+.86,1.);add(fx,scratch(),s+1.44,.24);add(fx,boing(),s+1.8,.14)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,.88)];add(fx,whoosh(.5),s+.5,.65);add(fx,riser(.6),s+1.45,.22)
s=S['b_who'];add(fx,braam(33,.8),s+.2,.4);crowdy(s,s+1.,.24);add(fx,bell(880,.7),s+.22,.2)
s=S['b_chat'];add(fx,sparkle(),s+.1,.1);[(add(fx,pop(),s+1.35+.17*i,.36),add(fx,tick(1100+80*i),s+1.35+.17*i,.2)) for i in range(6)];crowdy(s+1.3,s+3.1,.36);add(fx,bonk(),s+2.3,.18)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+.85+.045*i,.16) for i in range(24)];[add(fx,tick(900+90*i),s+2.4+.09*i,.26) for i in range(4)];add(fx,boom(1.1),s+2.76,1.);add(fx,whoosh(.6),s+3.4,.65);[add(fx,pop(),s+3.72+.045*i,.16) for i in range(20)];[add(fx,tick(900+90*i),s+4.32+.09*i,.26) for i in range(3)];add(fx,thump(),s+4.6,.8);add(fx,whoosh(.5),s+4.85,.6);add(fx,levelup(),s+5.75,.17);crowdy(s+5.1,s+6.4,.24)
s=S['d_tank'];add(fx,bell(880,.7),s+.05,.2);[add(fx,thud(),s+1.35+.08*i,.5) for i in range(9)];add(fx,braam(33,.8),s+2.1,.3);[add(fx,tick(900+90*i),s+3.32+.09*i,.26) for i in range(3)];add(fx,trombone(),s+3.55,.13);add(fx,whoosh(.6),s+4.1,.65);[add(fx,thud(),s+4.4+.06*i,.5) for i in range(19)];[add(fx,tick(900+90*i),s+5.35+.09*i,.26) for i in range(3)];add(fx,boom(1.8),s+5.87,1.8);add(fx,levelup(),s+6.4,.17);cheer(s+6.4,s+7.7,.24)
s=S['e_money'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(1500+30*i),s+.35+.03*i,.14) for i in range(24)];add(fx,whoosh(.6),s+1.2,.65);[add(fx,tick(1300+15*i),s+1.55+.022*i,.14) for i in range(60)];ding(s+2.6,.24);add(fx,boom(1.4),s+4.33,1.4);add(fx,whoosh(.4),s+4.8,.6);ding(s+5.15,.3);[flip(s+5.2+.1*i,.2) for i in range(12)];add(fx,sparkle(),s+5.2,.14)
s=S['g_flat'];add(fx,whoosh(.6),s+.05,.5);[add(fx,thud(),s+1.+.05*i,.6) for i in range(7)];stampede(s+1.6,s+5.6,.26);add(fx,riser(.8),s+2.1,.2);add(fx,boom(1.),s+2.72,.9);add(fx,whoosh(.5),s+3.05,.65);[add(fx,tick(900+80*i),s+4.3+.07*i,.24) for i in range(7)];add(fx,boom(1.3),s+4.45,1.);add(fx,scratch(),s+5.86,.26)
s=S['g_fax'];add(fx,scratch(),s+.3,.18);[add(fx,bell(1500+400*(i%3),.10),s+.95+.07*i,.09) for i in range(20)];[add(fx,tick(700),s+1.1+.05*i,.12) for i in range(26)];[(add(fx,whoosh(.3),s+2.62+.24*i,.4),plop(s+2.9+.24*i,.28)) for i in range(3)];add(fx,crickets(.6),s+3.1,.12);ding(s+3.35,.2)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1320+120*(i%2),.16),s+.95+.09*i,.10) for i in range(8)];[add(fx,bell(1180+120*(i%2),.16),s+2.7+.09*i,.10) for i in range(8)];add(fx,thump(),s+2.0,.9);add(fx,whoosh(.5),s+2.4,.65);add(fx,boom(1.3),s+3.93,1.4);[add(fx,pop(),s+4.35+.05*i,.24) for i in range(12)];add(fx,scratch(),s+6.16,.34);add(fx,crickets(.8),s+6.3,.18)
s=S['i_woj'];add(fx,riser(.8),s+.2,.2);[add(fx,thud(),s+.4+.45*i,.7) for i in range(4)];add(fx,boom(1.4),s+2.05,1.5);cheer(s+2.05,s+3.6,.3);add(fx,metal(.5,.8),s+2.95,.36);add(fx,levelup(),s+3.35,.15);add(fx,snap(),s+4.36,.9);add(fx,braam(33,.8),s+4.36,.36)
s=S['j_1939'];wind(s+.2,s+3.7,.06);add(fx,bell(m(45),3.4),s+.4,.14)
s=S['j_today'];wind(s,s+2.2,.04);add(fx,bell(m(52),2.6),s+.4,.12)
s=S['m_end'];crowdy(s+.3,s+3.,.14);add(fx,bell(880,.7),s+.5,.2);[add(fx,thump(),s+x,.9) for x in(1.25,1.90)];crowdy(s+1.2,s+2.5,.22);add(fx,riser(.5),s+1.9,.2);add(fx,braam(33,.8),s+2.4,.32)
fx*=.58;mus*=.60
master(END-.2,[(6.16,6.24,.05),(39.74,39.84,.04),(50.68,50.80,.05),(55.84,56.0,.06),(61.9,62.0,.06)],comp=.18,duck=.6)
