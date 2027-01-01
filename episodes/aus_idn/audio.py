"""score + comedy sound design -> mix.wav"""
from gags import *
END=67.7;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((9.4,10.4,(33,36),1.),(10.5,11.45,(33,34),1.),(13.8,20.8,(33,36),1.),(20.9,27.9,(33,36),1.),(28.0,32.0,(36,38),1.),(63.35,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.05,4.06,(33,36,40),.6,800),(4.18,6.36,(41,48,53,57),.55,1200),(6.46,9.3,(38,45,50,57),.55,1200),(11.5,13.7,(41,48,53,57),.5,1200),(32.06,35.16,(33,36,40),.5,900),(35.3,40.95,(33,36,40),.55,900),(41.08,43.68,(41,48,53,57),.58,1300),(43.8,47.55,(38,45,50,57),.5,1200),(47.68,51.6,(41,48,53,57),.5,1200),(51.75,55.3,(33,40,45),.45,600),(55.42,59.3,(33,36,40),.6,900),(59.5,63.2,(33,40,45),.36,440)): bed(a,b,n,g,c)
bass_walk(0.05,4.06,st*4,(33,36,38,39,38,36),.24);bass_walk(4.18,6.36,st*4,(38,41,43,44,43,41),.22);bass_walk(6.46,9.3,st*4,(38,41,43,44,43,41),.2);bass_walk(35.3,40.95,st*4,(33,36,38,39,38,36),.22);bass_walk(41.08,43.68,st*4,(38,41,43,44,43,41),.24);bass_walk(43.8,47.55,st*4,(38,41,43,44,43,41),.2);bass_walk(55.42,59.3,st*4,(33,36,38,39,38,36),.22)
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
s=S['a_drag'];wind(s,s+4.,.08);add(fx,braam(33,.8),s+.08,.30);[add(fx,thud(),s+.25+.28*i,.7) for i in range(7)];add(fx,riser(.6),s+1.6,.2);add(fx,boom(1.4),s+2.26,1.4);add(fx,metal(1.,.6),s+3.05,.12);add(fx,whoosh(.4),s+2.95,.5);[add(fx,tick(900+60*i),s+3.1+.045*i,.2) for i in range(9)]
s=S['a_roo'];add(fx,scratch(),s+.02,.34);add(fx,boing(),s+.3,.18);ding(s+.94,.36);[add(fx,thump(),s+1.0+.185*i,.8) for i in range(7)];[add(fx,bonk(),s+1.09+.37*i,.14) for i in range(3)];crowdy(s+.9,s+2.3,.3)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,1.06)];add(fx,whoosh(.5),s+.84,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.1,.4);crowdy(s,s+1.0,.24);add(fx,bell(880,.7),s+.1,.2)
s=S['b_water'];surf(s,s+3.3,.12);add(fx,bell(880,.5),s+1.2,.2);add(fx,whoosh(.6),s+1.75,.6);plop(s+2.1,.5);[add(fx,tick(500),s+2.3+.3*i,.2) for i in range(3)];add(fx,boing(),s+1.85,.16)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);add(fx,whoosh(.6),s+.1,.5);[add(fx,pop(),s+1.6+.10*i,.18) for i in range(7)];[add(fx,tick(900+90*i),s+2.72+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.95,.8);add(fx,whoosh(.6),s+3.4,.65);[add(fx,pop(),s+3.8+.045*i,.16) for i in range(34)];[add(fx,tick(900+90*i),s+5.24+.045*i,.26) for i in range(3)];add(fx,boom(1.4),s+5.5,1.4);add(fx,levelup(),s+6.35,.17);cheer(s+6.3,s+7.0,.24)
s=S['d_jet'];add(fx,bell(880,.7),s+.05,.2);[jetfly(s+2.0+.22*i,s+2.7+.22*i,.13) for i in range(4)];[add(fx,tick(900+90*i),s+2.64+.045*i,.26) for i in range(3)];add(fx,thump(),s+2.9,.8);add(fx,whoosh(.6),s+3.9,.65);[jetfly(s+4.3+.18*i,s+5.0+.18*i,.15) for i in range(6)];add(fx,boom(1.4),s+5.2,1.2);add(fx,riser(.3),s+5.5,.16);add(fx,sparkle(),s+5.85,.2);add(fx,levelup(),s+6.44,.17);cheer(s+6.4,s+7.0,.24)
s=S['e_sub'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1480,1.1),s+x,.13) for x in(.9,2.2,3.35)];[plop(s+1.5+.16*i,.4) for i in range(4)];[plop(s+2.8+.09*i,.4) for i in range(6)];add(fx,thump(),s+2.22,.8);add(fx,whoosh(.5),s+2.5,.6);add(fx,boom(1.3),s+3.34,1.2)
s=S['e_hide'];surf(s,s+3.2,.08);[add(fx,bell(1480,1.1),s+x,.12) for x in(.1,1.0)];[add(fx,pop(),s+1.1+.12*i,.3) for i in range(4)];add(fx,bonk(),s+1.3,.16);add(fx,boing(),s+2.22,.2);add(fx,trombone(),s+2.4,.14)
s=S['g_map'];add(fx,whoosh(.6),s+.05,.5);add(fx,riser(.9),s+1.2,.2);add(fx,braam(33,.7),s+2.05,.26);add(fx,pop(),s+2.4,.5);[jetfly(s+2.1+.5*i,s+3.+.5*i,.10) for i in range(6)];add(fx,boom(1.3),s+3.5,1.2);[ding(s+4.2+.16*i,.18) for i in range(8)]
s=S['g_bali'];surf(s,s+2.7,.10);stampede(s,s+1.1,.30);cheer(s,s+2.6,.34);add(fx,boom(1.1),s+.10,1.);add(fx,whoosh(.4),s+.96,.5);[add(fx,bonk(),s+1.15+.24*i,.13) for i in range(6)];[quack(s+1.3+.48*i,.18) for i in range(2)]
s=S['h_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1240,.14),s+x,.18) for x in(.9,1.06,2.25,2.41)];add(fx,boom(1.3),s+1.64,1.2);cheer(s+1.7,s+2.2,.2);add(fx,whoosh(.6),s+2.05,.6);add(fx,whoosh(.4),s+2.95,.6);add(fx,scratch(),s+3.02,.34);add(fx,boom(1.1),s+3.12,1.1);add(fx,bonk(),s+3.45,.22)
s=S['h_sign'];[add(fx,scratch(),s+.15+.35*i,.06) for i in range(4)];ding(s+1.40,.3);add(fx,thump(),s+2.0,.7);add(fx,riser(.5),s+2.4,.18);add(fx,snap(),s+2.98,.9);add(fx,boom(1.1),s+3.0,1.);cheer(s+3.0,s+4.0,.34);add(fx,levelup(),s+3.1,.17)
s=S['i_45'];wind(s,s+3.6,.05);add(fx,scratch(),s+.1,.24);add(fx,boom(1.3),s+.75,1.);add(fx,bell(98,1.8),s+1.24,.28);add(fx,bell(m(57),2.),s+2.4,.12);add(fx,bell(m(64),2.),s+3.1,.12)
s=S['i_dock'];surf(s,s+4.,.10);add(fx,bell(82,1.7),s+.9,.30);add(fx,riser(.4),s+1.65,.18);add(fx,boom(1.5),s+2.1,1.4);add(fx,scratch(),s+2.08,.3);[plop(s+2.6+.06*i,.3) for i in range(9)];add(fx,bell(98,1.3),s+2.8,.24);add(fx,metal(1.,.6),s+3.6,.2);add(fx,boom(1.2),s+3.6,1.2)
s=S['j_beach'];surf(s+.1,s+3.7,.06);add(fx,bell(m(45),3.0),s+.3,.13);ding(s+1.45,.12);add(fx,bell(m(52),2.2),s+2.2,.11)
s=S['m_end'];crowdy(s+.3,s+4.,.14);add(fx,bell(880,.7),s+.78,.2);[add(fx,thump(),s+x,.9) for x in(1.52,2.62)];crowdy(s+1.5,s+3.1,.22);add(fx,riser(.5),s+2.65,.2);add(fx,braam(33,.8),s+3.25,.32)
fx*=.58;mus*=.60
master(END-.2,[(4.07,4.14,.04),(9.30,9.38,.04),(13.70,13.78,.04),(46.66,46.88,.12),(51.62,51.72,.05),(57.36,57.50,.12),(59.32,59.44,.06),(63.20,63.30,.06)],comp=.18,duck=.6)
