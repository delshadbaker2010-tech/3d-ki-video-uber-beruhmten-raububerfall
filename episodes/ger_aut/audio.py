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
for a,b,r,g in((6.12,7.16,(33,34),1.),(7.28,7.86,(33,34),1.),(7.98,15.1,(33,36),1.),(46.86,53.56,(33,36),1.),(63.56,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,1.54,(38,45,50,57),0.54,1200),(1.66,6.0,(41,48,53,57),0.6,1600),(15.22,21.88,(41,48,53,57),0.6,1600),(22.0,24.3,(33,36,40),0.58,1500),(24.42,28.18,(38,45,50,57),0.54,1300),(28.3,32.02,(33,36,40),0.56,1400),(32.14,38.12,(41,48,53,57),0.56,1400),(38.24,43.46,(38,45,50,57),0.58,1500),(61.76,63.44,(33,36,40),0.6,1500),(53.7,61.65,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,1.54,st*4,(38,41,43,44,43,41),.2);bass_walk(1.66,6.0,st*4,(38,41,43,44,43,41),.2);bass_walk(15.22,21.88,st*4,(38,41,43,44,43,41),.2);bass_walk(22.0,24.3,st*4,(38,41,43,44,43,41),.2);bass_walk(24.42,28.18,st*4,(38,41,43,44,43,41),.2);bass_walk(28.3,32.02,st*4,(38,41,43,44,43,41),.2);bass_walk(32.14,38.12,st*4,(38,41,43,44,43,41),.2);bass_walk(38.24,43.46,st*4,(38,41,43,44,43,41),.2);bass_walk(61.76,63.44,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_vill'];add(fx,bell(m(69),2.2),s+.1,.20);add(fx,bell(m(76),2.),s+.55,.14);add(fx,whoosh(.5),s+.1,.3)
s=S['a_drive'];[add(fx,bell(440,.12),s+x,.14) for x in(.35,.52)];surf(s+.1,s+2.8,.10);add(fx,riser(.5),s+1.6,.2);add(fx,boom(1.5),s+2.20,1.35);add(fx,scratch(),s+2.98,.36);quack(s+3.55,.28)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.10,.73)];add(fx,whoosh(.4),s+.38,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.65,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(700+30*i),s+1.9+.07*i,.20) for i in range(8)];add(fx,thump(),s+2.34,.8);add(fx,whoosh(.7),s+3.3,.7);[add(fx,tick(500+8*i),s+4.0+.032*i,.14) for i in range(60)];stampede(s+4.2,s+5.6,.16);add(fx,boom(1.5),s+5.38,1.4);add(fx,levelup(),s+6.28,.18);cheer(s+6.28,s+7.1,.3)
s=S['d_ski'];add(fx,bell(880,.7),s+.05,.2);wind(s+.1,s+2.,.10);surf(s+.1,s+2.0,.16);add(fx,thud(),s+2.04,1.);plop(s+2.08,.9);add(fx,boing(),s+2.2,.26);[ding(s+3.5+.10*i,.12) for i in range(9)];add(fx,boom(1.6),s+5.12,1.4);cheer(s+3.9,s+6.6,.32);add(fx,sparkle(),s+3.6,.26);add(fx,levelup(),s+5.78,.20)
s=S['e_strat'];add(fx,bell(98,1.6),s+.05,.24);add(fx,riser(.6),s+.25,.2);stampede(s+.9,s+2.4,.34);[add(fx,metal(.15,2),s+1.0+.22*i,.09) for i in range(6)]
s=S['e_alp'];wind(s,s+1.6,.10);[add(fx,bell(m(x),1.2),s+.2+.16*i,.11) for i,x in enumerate((72,76,79))];stampede(s+1.1,s+2.3,.16);add(fx,scratch(),s+2.34,.28);add(fx,slide(1.1),s+2.42,.20);add(fx,bonk(),s+3.35,.45);add(fx,boom(1.),s+3.36,1.)
s=S['i_part'];add(fx,bell(880,.7),s+.05,.2);[add(fx,pop(),s+1.0+.07*i,.30) for i in range(12)];cheer(s+1.2,s+2.45,.34);add(fx,scratch(),s+2.52,.26);add(fx,crickets(.95),s+2.72,.26);wind(s+2.6,s+3.8,.12)
s=S['i_eu'];add(fx,bell(880,.7),s+.1,.2);add(fx,sparkle(),s+1.18,.3);add(fx,riser(.5),s+2.3,.18);ding(s+2.9,.24);add(fx,pop(),s+3.9,.9);add(fx,boing(),s+4.05,.22);add(fx,riser(.5),s+4.75,.22);add(fx,boom(1.7),s+5.58,1.45);quack(s+5.95,.16)
s=S['j_cup'];add(fx,boom(1.4),s+.12,1.1);crowdy(s+.9,s+2.6,.24);add(fx,riser(.6),s+2.1,.22);add(fx,thud(),s+2.75,1.1);add(fx,boom(1.3),s+3.28,1.2);cheer(s+3.1,s+4.2,.46);add(fx,trombone(),s+4.3,.13)
s=S['j_plane'];surf(s,s+3.2,.14);add(fx,bell(988,.5),s+.1,.14);add(fx,bell(784,.6),s+.32,.14);add(fx,scratch(),s+2.06,.24);add(fx,crickets(.8),s+2.3,.24)
s=S['k_jet'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.24);jetfly(s+1.8,s+3.0,.28);add(fx,thump(),s+2.40,.9);add(fx,whoosh(.7),s+2.84,.6);jetfly(s+3.5,s+5.4,.50);add(fx,boom(1.7),s+4.20,1.5);add(fx,levelup(),s+5.56,.22);cheer(s+5.56,s+6.7,.36)
s=S['l_field'];wind(s,s+6.3,.09);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+2.2,.10);add(fx,bell(m(45),3.),s+4.3,.12)
s=S['l_cross'];wind(s,s+1.8,.07);[add(fx,bell(m(x),2.4),s+.1+.4*i,.11) for i,x in enumerate((60,64,67))]
s=S['n_alp'];add(fx,boom(1.3),s+.08,1.1);wind(s+.1,s+1.7,.14);add(fx,riser(.6),s+1.1,.22)
s=S['m_end'];crowdy(s+.1,s+2.7,.2);[add(fx,thump(),s+x,.9) for x in(.06,.64)];add(fx,riser(.4),s+1.18,.2);add(fx,braam(33,.8),s+1.60,.32)
fx*=.55;mus*=.56
master(END-.2,[(1.53,1.65,0.06),(4.58,4.7,0.13),(5.99,6.11,0.06),(7.15,7.27,0.06),(7.85,7.97,0.06),(13.18,13.3,0.13),(15.09,15.21,0.06),(20.14,20.26,0.13),(21.87,21.99,0.06),(24.29,24.41,0.06),(28.17,28.29,0.06),(31.36,31.48,0.13),(32.01,32.13,0.06),(37.52,37.64,0.13),(38.11,38.23,0.06),(43.45,43.57,0.06),(45.58,45.7,0.13),(46.73,46.85,0.06),(50.84,50.96,0.13),(53.55,53.67,0.06),(59.87,59.99,0.06),(61.63,61.75,0.06),(63.43,63.55,0.06)],comp=.18,duck=.6)
