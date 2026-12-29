"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.9;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,4.35,(33,34),.95),(7.3,10.25,(33,36),1.),(12.95,21.1,(33,34),.85),(30.0,33.8,(33,36),1.),(52.3,58.2,(36,38),.95),(61.4,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((4.4,7.2,(41,48,53,57),.5,1300),(10.3,12.9,(41,48,53,57),.45,1200),(21.15,28.0,(38,45,50,57),.5,1200),(28.3,29.9,(33,40,45),.45,700),(33.9,41.2,(41,48,53,57),.5,1300),(41.35,46.0,(33,40,45,48),.5,700),(46.1,52.2,(38,45,50,57),.5,1300),(58.35,61.35,(33,40,45,48),.55,520)): bed(a,b,n,g,c)
bass_walk(21.15,27.9,st*4,(33,36,38,39,38,36),.2);bass_walk(33.9,41.2,st*4,(38,41,43,44,43,41),.22);bass_walk(46.1,52.1,st*4,(33,36,38,39,38,36),.2)
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
def coo(at,g=.16): k=q(.5);add(fx,env(np.sin(tau*np.cumsum(430+70*np.sin(tau*2.2*k)+12*np.sin(tau*24*k))/sr),.05,.12),at,g)
def baa(at,g=.10): k=q(.6);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-50*k+22*np.sign(np.sin(tau*8*k)))/sr)),1500)*(.7+.3*np.sin(tau*8*k)),.03,.15),at,g)
s=S['a_sub'];[(add(fx,np.sin(tau*1450*q(.9))*np.exp(-q(.9)*5),s+x,.13)) for x in(.05,1.0)];add(fx,noise(1.9,60,300),s,.4);[add(fx,pop(),s+.3+.2*i,.10) for i in range(7)]
s=S['a_sink'];add(fx,boom(1.4),s+.52,1.);add(fx,metal(1.4,.6),s+.55,.22);plop(s+1.3,.4);horn(s+.6,.14);add(fx,noise(1.6,250,1800),s+.7,.12)
s=S['a_game'];add(fx,scratch(),s+.02,.34);flip(s+.36,.4);add(fx,bonk(),s+.9,.35)
s=S['a_cook'];add(fx,noise(1.1,2500,8000),s,.13);[add(fx,metal(.8,.25),s+x,.14) for x in(.18,.53,.88)];add(fx,braam(33,.8),s+.36,.3)
s=S['b_vs'];ding(s+.02,.3);[(add(fx,whoosh(.25),s+1.25+.1*i,.22),add(fx,thump(),s+1.5+.1*i,.6)) for i in range(6)];cheer(s,s+3.,.16);add(fx,braam(33,1.),s+2.32,.32)
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['c_round'];ding(s+.02,.28);cheer(s,s+1.3,.18);add(fx,bell(2093,.9),s+.8,.16)
s=S['c_stack'];[add(fx,thud(),s+.70+.06*i,.55,-.3) for i in range(17)];[add(fx,thud(),s+3.5+.06*i,.55,.3) for i in range(10)];[add(fx,bell(2093,.5),s+x,.12) for x in(1.75,4.6)]
s=S['c_boss'];add(fx,boom(1.4),s+.1,1.);add(fx,braam(33,1.3),s+.1,.45);add(fx,noise(1.2,90,700),s,.2)
s=S['d_sold'];[add(fx,pop(),s+.75+.06*i,.16,-.5) for i in range(13)];[add(fx,pop(),s+3.35+.045*i,.15,.5) for i in range(20)]
s=S['d_dub'];add(fx,levelup(),s+.70,.15);cheer(s,s+1.85,.22)
s=S['e_gar'];add(fx,scratch(),s+.02,.36);add(fx,bonk(),s+.12,.35);[add(fx,metal(.12,.9),s+1.1+.07*i,.10) for i in range(10)];slam(s+1.85,.35)
s=S['e_one'];add(fx,noise(1.85,40,260),s,.55);add(fx,braam(33,1.),s+.72,.32)
s=S['e_17'];[(add(fx,thud(),s+.02+.055*i,.8,rng.uniform(-.6,.6)),add(fx,pop(),s+.02+.055*i,.12,rng.uniform(-.6,.6))) for i in range(17)];add(fx,boom(1.),s+.62,.6)
s=S['e_fit'];[add(fx,bonk(),s+.02+.35*i,.22) for i in range(5)];add(fx,trombone(),s+.7,.10)
s=S['f_talk'];murmur(s,s+3.6,.20);[(add(fx,pop(),s+x,.32,p),quack(s+x+.04,.10)) for x,p in((.02,-.5),(.40,0),(.78,.5),(1.15,-.3),(1.45,.3))];flip(s+2.2,.4)
s=S['f_chaos'];[add(fx,bell(1568,.4),s+.06+.22*i,.17) for i in range(6)];[add(fx,buzz(.2) if 'buzz' in globals() else noise(.2,80,300),s+.9+.28*i,.14) for i in range(3)];murmur(s,s+2.1,.10)
s=S['g_secret'];wind(s,s+1.5,.12);add(fx,heart(),s+.2,.7);add(fx,heart(),s+.8,.7);add(fx,metal(.4,.7),s+1.55,.2);add(fx,sparkle(),s+1.75,.09);add(fx,braam(33,1.2),s+2.3,.35)
s=S['g_earth'];add(fx,whoosh(.7),s,.35);[add(fx,np.sin(tau*1250*q(.6))*np.exp(-q(.6)*6),s+x,.12) for x in(.27,1.1)]
s=S['g_mach'];add(fx,env(np.sign(np.sin(tau*92*q(2.2)))*.4+noise(2.2,2000,6000)*.4,.1,.2),s,.07);[add(fx,beep(1400,.06),s+.2+.25*i,.07) for i in range(8)];flip(s+.85,.4)
s=S['g_phone'];add(fx,pop(),s+.1,.4);[add(fx,beep(f,.10),s+.3+.12*i,.10) for i,f in enumerate((941,1336,770))];add(fx,trombone(),s+.85,.10)
s=S['g_aura'];add(fx,levelup(),s+.05,.18);add(fx,sparkle(),s+.6,.09);add(fx,bell(1760,.9),s+.62,.18)
s=S['h_team'];[add(fx,heart(),s+x,.7) for x in(.2,.8,1.35)];add(fx,bell(1568,.9),s+1.75,.24);cheer(s+1.75,s+4.1,.30);add(fx,levelup(),s+1.8,.14)
s=S['h_green'];wind(s,s+1.8,.24);[add(fx,creak(.4) if 'creak' in globals() else noise(.3,500,1400),s+x,.12) for x in(.1,.7,1.2)];quack(s+.4,.10);quack(s+1.0,.10);flip(s+1.1,.4)
s=S['i_nukes'];wind(s,s+3.,.10);[add(fx,bell(220,2.6),s+x,.11) for x in(.1,2.35)]
s=S['k_end'];ding(s+.02,.24);cheer(s,s+5.3,.13);[(cheer(s+x,s+x+1.2,.22),add(fx,thump(),s+x,.8)) for x in(.62,2.02)];add(fx,braam(33,1.),s+3.35,.3);[add(fx,tick(),s+3.9+i*.2,.22) for i in range(6)]
fx*=.72;mus*=.76
master(END-.2,[(28.02,28.14,.1),(52.18,52.30,.05),(58.2,58.35,.03),(61.28,61.40,.05)],comp=.18,duck=.6)
