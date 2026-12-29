"""score + comedy sound design -> mix.wav"""
from gags import *
END=62.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,8.85,(33,34),.95),(12.0,13.5,(33,34),1.),(20.2,22.15,(33,36),.9),(26.15,27.4,(33,36),1.),(31.78,33.25,(36,38),1.),(38.25,45.2,(33,36),1.),(52.95,57.3,(36,38),1.),(57.35,END-.3,(33,34),.95)): phonk(a,b,st,r,g)
for a,b,n,g,c in((8.95,11.95,(41,48,53,57),.5,1300),(13.55,20.15,(38,45,50,57),.5,1200),(22.2,26.1,(41,48,53,57),.5,1200),(27.5,31.7,(33,40,45),.55,800),(33.3,38.2,(41,48,53,57),.55,1000),(45.25,48.25,(38,45,50,57),.5,1200),(48.3,51.85,(41,48,53,57),.5,1300),(51.95,52.9,(33,40,45),.5,400)): bed(a,b,n,g,c)
bass_walk(8.95,11.9,st*4,(38,41,43,44,43,41),.22);bass_walk(13.55,20.1,st*4,(33,36,38,39,38,36),.2);bass_walk(45.25,51.8,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_rob'];[add(fx,tick(900),s+.1+.225*i,.22,.5*(-1)**i) for i in range(12)];[add(fx,pluck(n),s+.1+.225*i,.12) for i,n in enumerate((45,48,45,51,45,48,50,49,48,45,44,45))];add(fx,braam(33,1.),s+.45,.3)
s=S['a_hand'];add(fx,whoosh(.4),s+.15,.5);kickb(s+.62,1.2);add(fx,boom(1.4),s+.62,1.)
s=S['a_tv'];add(fx,noise(.25,1500,8000),s,.3);crowdy(s,s+1.9,.12);[add(fx,beep(1500,.07),s+x,.10) for x in(.05,.65,1.25)];kickb(s+.3,.4);kickb(s+.97,.4)
s=S['b_vs'];whis(s+.02,.45,.13);crowdy(s,s+2.7,.20);[add(fx,thump(),s+x,.9) for x in(.1,.75)];add(fx,braam(33,1.),s+1.3,.32)
s=S['c_ship'];horn(s+.05,.24);add(fx,noise(2.,200,1400),s,.14);add(fx,scratch(),s,.2);[add(fx,pop(),s+.45*i,.12) for i in range(5)]
s=S['c_give'];add(fx,pop(),s+.42,.35);add(fx,sparkle(),s+.5,.07)
s=S['c_boss'];add(fx,riser(.5),s,.3);add(fx,boom(1.4),s+.52,1.1);add(fx,braam(33,1.1),s+.52,.5)
s=S['d_66'];whis(s+.05,.7,.16);crowdy(s,s+2.9,.12);flip(s+.45,.4);flip(s+1.45,.5);quack(s+1.7,.10)
s=S['d_nope'];add(fx,scratch(),s+.45,.32);add(fx,bonk(),s+.64,.4);add(fx,crickets(.6),s+.8,.06)
s=S['e_carp'];add(fx,thud(),s+.33,1.8);[add(fx,bell(m(n),.5),s+.5+.13*i,.12) for i,n in enumerate((67,72,76,79))];whis(s+1.3,.3,.10);whis(s+1.7,.35,.10)
s=S['e_aura'];add(fx,levelup(),s+.05,.18);add(fx,sparkle(),s+.45,.09);add(fx,bell(1760,.9),s+.45,.18)
s=S['f_light'];[add(fx,beep(f,.12),s+x,.12) for f,x in((900,.05),(700,.9),(500,1.45))];flip(s+1.05,.4);flip(s+1.85,.6);add(fx,braam(38,1.),s+1.95,.3)
s=S['f_card'];whis(s+.02,.35,.15);flip(s+.25,.5)
s=S['g_86'];crowdy(s,s+1.4,.30);stampede(s,s+1.3,.12);add(fx,braam(33,1.),s+.3,.3)
s=S['g_jump'];crowdy(s,s+1.2,.10);add(fx,riser(1.2),s+.05,.32);add(fx,boom(1.4),s+1.28,1.1);kickb(s+1.28,1.2);crowdy(s+1.4,s+2.6,.24)
s=S['g_ref'];add(fx,crickets(1.4),s+.05,.09);[add(fx,pop(),s+.15+.15*i,.25) for i in range(2)];[add(fx,tick(600),s+.4+.4*i,.25) for i in range(3)]
s=S['g_goal'];crowdy(s,s+1.5,.40);horn(s+.05,.16);add(fx,braam(33,1.),s+.50,.40);growl(s+.6,.6,.10)
s=S['h_mic'];[add(fx,snap(),s+x,.4,p) for x,p in((.05,-.5),(.32,.4),(.65,-.2),(.97,.5),(1.29,0))];murmur(s,s+1.6,.16)
s=S['h_god'];[add(fx,bell(m(n),1.6),s+1.2+.09*i,.12) for i,n in enumerate((60,64,67,72,76))];add(fx,pop(),s+.35,.3);add(fx,sparkle(),s+1.3,.12);add(fx,braam(45,1.4),s+1.45,.22)
s=S['h_bruh'];add(fx,bonk(),s+.05,.35)
s=S['i_run'];crowdy(s,s+2.9,.26);stampede(s,s+2.9,.22);[(add(fx,whoosh(.25),s+.55+.5*i,.35,.5*(-1)**i),add(fx,boing(),s+.65+.5*i,.08)) for i in range(5)];add(fx,riser(2.2),s+.7,.22)
s=S['i_goal'];crowdy(s,s+1.5,.42);horn(s+.05,.18);kickb(s,.8);add(fx,boom(1.2),s+.4,.8)
s=S['j_split'];growl(s+.08,.6,.16);add(fx,braam(33,.8),s+.05,.35);[add(fx,bell(m(n),1.),s+.78+.07*i,.13) for i,n in enumerate((72,76,79))];flip(s+1.28,.5)
s=S['k_shirt'];murmur(s,s+2.9,.10);flip(s+1.2,.4);add(fx,bell(2093,.8),s+1.25,.17);add(fx,thud(),s+2.07,2.2);add(fx,snap(),s+2.07,.5);[add(fx,snap(),s+2.35+.06*i,.10,rng.uniform(-.6,.6)) for i in range(9)]
s=S['l_lead'];crowdy(s,s+3.5,.26);add(fx,levelup(),s+.35,.14);[add(fx,tick(),s+2.45+.2*i,.35) for i in range(6)]
s=S['l_know'];add(fx,heart(),s+.05,.9);add(fx,heart(),s+.55,.9);wind(s,s+1.,.12)
s=S['l_two'];[(add(fx,whoosh(.25),s+d,.4),kickb(s+d+.30,.9),add(fx,boom(1.),s+d+.32,.7)) for d in(.45,1.10)];crowdy(s+.75,s+2.2,.42);horn(s+.85,.14)
s=S['l_cook'];add(fx,noise(2.1,200,900),s,.22);[add(fx,pop(),s+.1+.17*i,.12,rng.uniform(-.5,.5)) for i in range(12)];add(fx,trombone(),s+.5,.13)
s=S['m_end'];crowdy(s,s+5.2,.12);add(fx,thump(),s+.75,.9);[add(fx,bell(m(n),.9),s+1.55+.07*i,.11) for i,n in enumerate((72,76,79))];add(fx,braam(33,1.),s+2.3,.32);flip(s+3.65,.4);[add(fx,tick(),s+4.15+i*.2,.22) for i in range(5)]
fx*=.72;mus*=.76
master(END-.2,[(13.42,13.55,.08),(17.05,17.19,.08),(30.0,30.13,.1),(52.85,52.95,.05),(57.2,57.32,.05)],comp=.18,duck=.6)
