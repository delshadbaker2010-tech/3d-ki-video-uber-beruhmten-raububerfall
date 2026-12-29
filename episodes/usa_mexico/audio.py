"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.0;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,7.4,(33,34),.95),(7.45,11.2,(33,34),1.),(18.2,19.5,(33,36),1.),(26.0,29.3,(33,36),1.),(38.25,43.85,(33,36),1.),(46.3,48.7,(36,38),1.),(50.0,51.5,(36,38),.95),(53.9,57.55,(36,38),1.),(60.7,END-.3,(33,34),.95)): phonk(a,b,st,r,g)
for a,b,n,g,c in((11.25,18.15,(38,45,50,57),.5,1200),(19.55,24.45,(41,48,53,57),.5,1300),(24.5,25.95,(33,40,45),.55,700),(29.35,36.1,(33,40,45),.55,800),(36.2,38.2,(41,48,53,57),.5,1100),(43.9,46.2,(38,45,50,57),.5,1200),(48.75,49.95,(33,40,45),.5,500),(51.6,53.85,(41,48,53,57),.5,1300),(57.6,60.6,(41,48,53,57),.55,1300)): bed(a,b,n,g,c)
bass_walk(11.25,18.1,st*4,(33,36,38,39,38,36),.22);bass_walk(19.55,24.4,st*4,(38,41,43,44,43,41),.22);bass_walk(43.9,46.2,st*4,(38,41,43,44,43,41),.2);bass_walk(57.6,60.6,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_steal'];[add(fx,tick(900),s+.1+.225*i,.22,.5*(-1)**i) for i in range(11)];[add(fx,pluck(n),s+.1+.225*i,.12) for i,n in enumerate((45,48,45,51,45,48,50,49,48,45,44))];add(fx,braam(33,1.),s+1.6,.3)
s=S['a_have'];crowdy(s,s+1.7,.18);add(fx,levelup(),s+.5,.14);add(fx,boom(1.2),s+.85,.8)
s=S['a_fake'];add(fx,scratch(),s,.28);add(fx,sparkle(),s+.35,.12);add(fx,boing(),s+.4,.14)
s=S['a_who'];add(fx,bonk(),s+.08,.35);add(fx,braam(38,.8),s+.7,.3)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.08,1.02,1.7,2.12)];growl(s+2.1,.6,.10);add(fx,braam(33,1.1),s+2.62,.42);crowdy(s+2.5,s+3.7,.2)
s=S['c_run'];stampede(s,s+2.3,.16);[add(fx,boing(),s+.17+.349*i,.11,.4*(-1)**i) for i in range(6)];quack(s+1.3,.09)
s=S['c_leave'];add(fx,whoosh(.3),s+.1,.35);add(fx,thud(),s+.42,1.5);add(fx,trombone(),s+.6,.10)
s=S['c_grab'];add(fx,whoosh(.25),s+.3,.4);add(fx,pop(),s+.55,.4);crowdy(s+.6,s+1.6,.16)
s=S['c_chick'];[add(fx,snap(),s+.12+.48*i,.35,.2) for i in range(3)];[add(fx,pop(),s+.2+.48*i,.18) for i in range(3)];add(fx,crickets(1.2),s,.05)
s=S['c_dia'];add(fx,boom(1.2),s+.08,1.);add(fx,braam(33,1.),s+.08,.42)
s=S['d_mus'];murmur(s,s+2.5,.13);[add(fx,snap(),s+x,.4,p) for x,p in((.05,-.4),(.58,.4),(1.10,-.2),(1.63,.4),(2.15,0))];add(fx,bell(m(76),1.2),s+1.05,.12)
s=S['d_no'];add(fx,bonk(),s+.12,.4);[add(fx,whoosh(.18),s+.35+.39*i,.14,.5*(-1)**i) for i in range(3)];add(fx,trombone(),s+1.5,.10)
s=S['e_map'];wind(s,s+1.4,.08);add(fx,riser(1.2),s+.35,.3);add(fx,boom(1.5),s+1.56,1.2);add(fx,braam(33,1.2),s+1.56,.45);[(add(fx,thud(),s+x,1.3),add(fx,snap(),s+x,.2)) for x in(2.72,3.52,4.12)]
s=S['e_deal'];add(fx,whoosh(.3),s,.25);add(fx,thud(),s+.34,1.3);[add(fx,bell(2093+180*i,.4),s+.36+.05*i,.08) for i in range(6)]
s=S['f_nine'];flip(s+.1,.5);flip(s+.5,.4);add(fx,heart(),s+.7,.8)
s=S['f_gold'];add(fx,noise(1.8,300,1800),s,.08);add(fx,riser(.5),s+.05,.18);[add(fx,bell(m(n),1.2),s+.56+.06*i,.14) for i,n in enumerate((72,76,79,84))];add(fx,sparkle(),s+.6,.15)
s=S['f_knew'];[add(fx,pop(),s+.45+.2*i,.25) for i in range(2)];add(fx,boom(1.3),s+1.32,1.);add(fx,braam(33,1.),s+1.32,.36)
s=S['f_bruh'];add(fx,bonk(),s+.08,.4);add(fx,trombone(),s+.75,.15)
s=S['g_river'];add(fx,noise(3.1,300,2200),s,.13);add(fx,riser(1.),s+1.45,.24);add(fx,whoosh(.6),s+2.4,.6);add(fx,boom(1.4),s+2.55,1.1)
s=S['g_boom'];add(fx,boom(1.4),s+.06,1.1);add(fx,thud(),s+.14,1.6);[add(fx,pop(),s+.75+.15*i,.25) for i in range(2)];add(fx,braam(38,1.),s+1.85,.3)
s=S['g_fix'];[add(fx,tick(),s+.10+.085*i,.30,.4*(-1)**i) for i in range(17)];add(fx,bell(1760,.9),s+1.62,.16)
s=S['h_foot'];whis(s+.02,.35,.14);crowdy(s,s+2.3,.30);[(kickb(s+x,.9),add(fx,boom(.8),s+x+.1,.4)) for x in(1.0,1.33,1.66)];horn(s+1.7,.16)
s=S['h_gold'];add(fx,crickets(1.1),s+.05,.08);add(fx,riser(.7),s+.6,.2);crowdy(s+1.3,s+2.8,.36);[add(fx,bell(m(n),1.),s+1.45+.07*i,.13) for i,n in enumerate((72,76,79,84))];horn(s+1.5,.14)
s=S['i_bowl'];add(fx,sparkle(),s+.05,.07);add(fx,pop(),s+.86,.5);add(fx,scratch(),s+.92,.25);add(fx,boom(1.2),s+1.75,.9);crowdy(s+1.7,s+2.4,.12)
s=S['i_avo'];[add(fx,thud(),s+.55+.05*i,.45,rng.uniform(-.6,.6)) for i in range(28)];add(fx,riser(.6),s,.25);[add(fx,pop(),s+.6+.12*i,.14,rng.uniform(-.6,.6)) for i in range(10)]
s=S['i_aura'];add(fx,levelup(),s+.05,.18);add(fx,sparkle(),s+.45,.1);add(fx,bell(1760,.9),s+.45,.18)
s=S['j_best'];[add(fx,pop(),s+.15+.21*i,.22,.6*(-1)**i) for i in range(8)];add(fx,bell(2093,.7),s+.9,.15)
s=S['j_break'];[add(fx,boing(),s+.1+.3*i,.13) for i in range(4)];add(fx,trombone(),s+.45,.08)
s=S['m_end'];crowdy(s,s+4.3,.10);[add(fx,thump(),s+x,.8) for x in(.10,.95,2.28)];growl(s+1.,.8,.08);add(fx,whoosh(.4),s+2.2,.35);add(fx,braam(33,1.),s+2.3,.30);[add(fx,tick(),s+3.4+.2*i,.22) for i in range(5)]
fx*=.72;mus*=.76
master(END-.2,[(4.27,4.36,.08),(26.0,26.06,.06),(35.27,35.37,.08),(40.62,40.74,.08),(52.0,52.06,.06)],comp=.18,duck=.6)
