"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((8.3,9.05,(33,34),1.),(12.9,18.6,(33,36),1.),(18.7,24.6,(33,36),1.),(26.2,31.45,(36,38),1.),(60.05,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,3.72,(33,36,40),.6,800),(3.85,5.18,(41,48,53,57),.55,1200),(6.4,8.2,(38,45,50,57),.55,1200),(9.12,12.78,(38,45,50,57),.5,1200),(24.7,26.1,(41,48,53,57),.45,1200),(31.56,36.82,(33,36,40),.55,900),(36.92,38.94,(33,36,40),.6,900),(40.74,44.0,(38,45,50,57),.55,1200),(44.12,49.3,(41,48,53,57),.52,1300),(49.6,54.7,(33,40,45),.5,700),(54.78,55.7,(41,48,53,57),.55,1300),(55.95,59.9,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,3.1,st*4,(33,36,38,39,38,36),.24);bass_walk(6.4,8.2,st*4,(38,41,43,44,43,41),.22);bass_walk(9.12,12.78,st*4,(38,41,43,44,43,41),.2);bass_walk(31.56,38.94,st*4,(33,36,38,39,38,36),.22);bass_walk(40.74,49.3,st*4,(38,41,43,44,43,41),.2);bass_walk(51.9,54.7,st*4,(33,36,38,39,38,36),.24)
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
s=S['a_fleet'];surf(s,s+3.7,.14);wind(s,s+3.7,.06);add(fx,bell(98,1.6),s+.16,.30);add(fx,braam(33,.8),s+.18,.32);add(fx,boom(1.3),s+1.2,1.1);[add(fx,thud(),s+1.7+.25*i,.5) for i in range(4)];add(fx,riser(.7),s+2.5,.24);add(fx,whoosh(.4),s+2.55,.5)
s=S['a_team'];add(fx,scratch(),s+.02,.34);add(fx,boom(1.2),s+.05,1.1);add(fx,pop(),s+.60,.6);ding(s+.64,.36);cheer(s+.6,s+1.4,.4);add(fx,levelup(),s+.66,.17)
s=S['a_what'];add(fx,bonk(),s+.28,.24);add(fx,boom(1.2),s+.34,1.2);add(fx,boing(),s+.45,.2);add(fx,crickets(.6),s+.6,.14)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.75)];add(fx,whoosh(.5),s+.5,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.1,.4);crowdy(s,s+.8,.24);add(fx,bell(880,.7),s+.1,.2)
s=S['b_phar'];add(fx,sparkle(),s+.9,.16);add(fx,whoosh(.5),s+1.5,.6);add(fx,pop(),s+1.64,.7);[add(fx,boom(1.1),s+x,1.1) for x in(1.9,2.52)];add(fx,bell(98,1.2),s+1.9,.22);wind(s+2.,s+3.7,.10)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.2+.05*i,.18) for i in range(22)];[add(fx,tick(900+90*i),s+2.1+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.4,.8);add(fx,whoosh(.6),s+2.85,.65);[add(fx,pop(),s+3.2+.05*i,.16) for i in range(28)];[add(fx,tick(900+90*i),s+4.28+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+4.6,1.4);add(fx,levelup(),s+5.14,.17);cheer(s+5.1,s+5.75,.24)
s=S['d_sky'];add(fx,bell(880,.7),s+.05,.2);[jetfly(s+2.0+.22*i,s+2.7+.22*i,.13) for i in range(4)];[add(fx,tick(900+90*i),s+2.95+.045*i,.26) for i in range(3)];add(fx,thump(),s+3.15,.8);add(fx,whoosh(.6),s+3.7,.65);[jetfly(s+4.1+.2*i,s+4.8+.2*i,.13) for i in range(4)];add(fx,scratch(),s+4.72,.3);[add(fx,tick(900+90*i),s+5.4+.045*i,.26) for i in range(3)];add(fx,boom(1.2),s+5.6,1.1)
s=S['d_point'];add(fx,crickets(.9),s+.1,.24);add(fx,bonk(),s+.08,.2);add(fx,trombone(),s+.62,.15)
s=S['e_sub'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1480,1.1),s+x,.13) for x in(.9,1.7,3.0)];[plop(s+1.3+.10*i,.35) for i in range(8)];add(fx,whoosh(.5),s+2.15,.6);[plop(s+2.6+.05*i,.3) for i in range(12)];add(fx,boom(1.3),s+3.7,1.3);add(fx,levelup(),s+4.3,.17);cheer(s+4.28,s+5.2,.24)
s=S['g_suez'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(.8),s+1.2,.24);add(fx,whoosh(.5),s+.95,.5);add(fx,metal(1.2,.8),s+2.20,.34);add(fx,boom(1.4),s+2.22,1.4)
s=S['g_stuck'];surf(s,s+2.5,.07);[add(fx,bell(880,.16),s+.15+.34*i,.12) for i in range(3)];[add(fx,bell(f,1.0),s+1.22,.20) for f in(110,138)];add(fx,boom(1.1),s+1.2,1.1);[add(fx,pop(),s+1.25+.07*i,.3) for i in range(5)];crowdy(s+1.2,s+2.5,.36)
s=S['g_bos'];add(fx,whoosh(.6),s+.05,.6);add(fx,riser(.6),s+.7,.24);add(fx,metal(1.2,.8),s+1.48,.34);add(fx,boom(1.4),s+1.50,1.4)
s=S['g_pack'];[add(fx,tick(700+120*i),s+.15+.24*i,.3) for i in range(4)];add(fx,bell(196,.5),s+.88,.28);add(fx,bell(147,.7),s+1.05,.28);add(fx,trombone(),s+1.0,.14)
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.18) for x in(.66,.82,1.96,2.12)];[add(fx,thud(),s+1.5+.03*i,.4) for i in range(12)];add(fx,boom(1.3),s+1.58,1.2);add(fx,whoosh(.6),s+1.8,.6);[add(fx,thud(),s+3.0+.03*i,.35) for i in range(8)];add(fx,boom(1.2),s+3.0,1.2)
s=S['h_sea'];surf(s,s+5.3,.10);add(fx,bell(82,1.5),s+.5,.24);add(fx,riser(.5),s+2.15,.2);add(fx,pop(),s+2.68,.7);ding(s+2.72,.36);add(fx,sparkle(),s+2.8,.2);cheer(s+2.7,s+4.6,.34);add(fx,bonk(),s+3.75,.2);[quack(s+4.1+.3*i,.16) for i in range(3)]
s=S['i_kad'];add(fx,scratch(),s+.05,.26);add(fx,braam(33,.8),s+.1,.3);wind(s,s+2.5,.12);add(fx,bell(98,1.8),s+.62,.26);stampede(s+2.4,s+5.0,.30);[add(fx,bonk(),s+2.6+.32*i,.13) for i in range(7)];[add(fx,thump(),s+2.7+.3*i,.6) for i in range(7)];add(fx,boom(1.3),s+5.18,1.3);cheer(s+5.2,s+6.2,.44);ding(s+5.24,.3);ding(s+5.78,.36)
s=S['j_peace'];wind(s+.1,s+4.0,.04);add(fx,bell(m(45),3.0),s+.3,.13);add(fx,bell(m(52),2.2),s+2.8,.11)
s=S['m_end'];crowdy(s+.3,s+3.5,.14);add(fx,bell(880,.7),s+.58,.2);[add(fx,thump(),s+x,.9) for x in(1.34,2.10)];crowdy(s+1.3,s+2.7,.22);add(fx,riser(.5),s+2.15,.2);add(fx,braam(33,.8),s+2.72,.32)
fx*=.58;mus*=.60
master(END-.2,[(3.62,3.84,.05),(5.20,5.50,.08),(8.20,8.30,.04),(12.78,12.88,.04),(24.60,24.68,.04),(44.0,44.1,.05),(49.34,49.52,.05),(54.62,54.78,.05),(55.72,55.90,.06),(59.92,60.02,.06)],comp=.18,duck=.6)
