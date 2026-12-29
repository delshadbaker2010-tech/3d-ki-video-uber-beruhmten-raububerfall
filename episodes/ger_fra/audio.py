"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.5;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,6.1,(33,34),.95),(13.3,23.4,(33,36),1.),(33.95,36.1,(33,34),1.),(36.2,39.8,(33,36),.9),(49.75,52.95,(36,38),.95),(60.45,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((6.25,13.2,(38,45,50,57),.5,1100),(23.6,28.0,(33,40,45),.45,800),(28.1,33.9,(41,48,53,57),.5,1300),(39.95,41.1,(33,40,45),.3,600),(41.25,49.6,(38,45,50,57),.5,1100),(53.2,60.3,(41,48,53,57),.62,800)): bed(a,b,n,g,c)
bass_walk(6.25,13.2,st*4,(33,36,38,39,38,36),.2);bass_walk(28.1,33.8,st*4,(38,41,43,44,43,41),.22);bass_walk(44.7,49.6,st*4,(33,36,38,39,38,36),.2)
[add(mus,pluck(n),54.9+.42*i,.10) for i,n in enumerate((60,64,67,72,71,67,64,65,69,72,69,67))]
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
def coo(at,g=.16): k=q(.5);add(fx,env(np.sin(tau*np.cumsum(430+70*np.sin(tau*2.2*k)+12*np.sin(tau*24*k))/sr),.05,.12),at,g)
def baa(at,g=.10): k=q(.6);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-50*k+22*np.sign(np.sin(tau*8*k)))/sr)),1500)*(.7+.3*np.sin(tau*8*k)),.03,.15),at,g)
s=S['a_party'];cheer(s,s+2.2,.30);[add(fx,bell(m(n),.4),s+.05+.17*i,.15) for i,n in enumerate((67,67,69,67,72,71))];add(fx,snap(),s+.12,.4);add(fx,levelup(),s+.2,.12)
s=S['a_pal'];cheer(s,s+1.5,.14);add(fx,scratch(),s+.02,.22);add(fx,braam(38,1.),s+.3,.32)
s=S['a_dia'];add(fx,boom(1.2),s+.05,.7);add(fx,boom(1.4),s+1.05,1.);add(fx,braam(33,1.3),s+1.05,.45);growl(s+1.6,.6,.12)
s=S['b_wait'];[add(fx,tick(),s+.1+.14*i,.32,.4*(-1)**i) for i in range(12)];add(fx,crickets(1.),s+.3,.05);add(fx,bell(1046,1.2),s+1.42,.24)
s=S['b_sign'];[add(fx,noise(.09,2500,7000),s+.2+.17*i,.09) for i in range(9)];add(fx,thud(),s+1.82,1.8);add(fx,braam(33,1.2),s+1.82,.42)
s=S['c_petty'];[add(fx,beep(300+90*i,.07),s+.12+.065*i,.12) for i in range(10)];add(fx,levelup(),s+.78,.18);ding(s+.80,.2)
s=S['d_vs'];ding(s+.02,.3);cheer(s,s+3.,.16);[(add(fx,whoosh(.3),s+x,.3),add(fx,thump(),s+x+.1,.9)) for x in(.62,1.35)];add(fx,braam(33,1.),s+2.0,.3)
s=S['e_round'];ding(s+.02,.22);horn(s+.35,.24);jetfly(s,s+1.3,.4)
s=S['e_speed'];add(fx,noise(3.5,120,1800),s,.36);[add(fx,thud(),s+.11*i,.45) for i in range(31)];add(fx,riser(2.3),s,.25);add(fx,boom(1.2),s+2.25,.9);[add(fx,beep(500+90*i,.06),s+.15+.3*i,.08) for i in range(8)];quack(s+2.7,.12);quack(s+3.0,.12)
s=S['e_rail'];jetfly(s,s+1.1,.7);horn(s+.1,.2)
s=S['e_aura'];add(fx,levelup(),s+.05,.18);add(fx,sparkle(),s+.4,.09);add(fx,bell(1760,.9),s+.40,.18)
s=S['f_late'];[add(fx,bell(m(n),.9),s+.05+.22*i,.17) for i,n in enumerate((72,69,65))];murmur(s,s+3.3,.10);[add(fx,snap(),s+.05+.3*i,.22) for i in range(3)];flip(s+1.15,.5);add(fx,leveldown(),s+1.5,.15)
s=S['f_cook'];[add(fx,boing(),s+x,.09) for x in(.1,.6)];add(fx,trombone(),s+.45,.12);wind(s,s+1.,.12)
s=S['g_round'];ding(s+.02,.24);[add(fx,pop(),s+.05+.1*i,.2,rng.uniform(-.6,.6)) for i in range(9)]
s=S['g_bag'];add(fx,braam(45,1.4),s+.02,.22);add(fx,sparkle(),s+.1,.10);[add(fx,bell(m(n),1.2),s+.1+.11*i,.12) for i,n in enumerate((60,64,67,72))];flip(s+1.15,.4)
s=S['g_wall'];[add(fx,pop(),s+.04*i,.13,rng.uniform(-.7,.7)) for i in range(18)];add(fx,boom(1.),s+.72,.7);add(fx,bell(2093,.9),s+.75,.15)
s=S['g_boss'];add(fx,boom(1.4),s+.02,1.);growl(s+.15,1.2,.32,60);add(fx,braam(33,1.4),s+.35,.45);quack(s+1.4,.12)
s=S['h_cups'];cheer(s,s+3.6,.24);[(add(fx,bell(1568+130*i,.6),s+d,.17),add(fx,thud(),s+d,.7)) for i,d in enumerate((.45,.60,.75,.90))];[(add(fx,bell(1400,.6),s+d,.14),add(fx,thud(),s+d,.6)) for d in(2.3,2.45)];[add(fx,thump(),s+.31+.628*i,.5) for i in range(5)]
s=S['h_awk'];add(fx,crickets(1.2),s+.05,.10);add(fx,scratch(),s,.2)
s=S['i_nuke'];wind(s,s+3.4,.14);add(fx,bell(220,2.),s+1.3,.10);add(fx,bonk(),s+2.87,.35)
s=S['j_build'];[(add(fx,metal(.18,.9),s+.1+.21*i,.13,.5*(-1)**i),add(fx,snap(),s+.1+.21*i,.12)) for i in range(11)];add(fx,noise(2.2,3000,8000),s,.05);flip(s+1.3,.5)
s=S['j_money'];[add(fx,thud(),s+.05*i,.4,rng.uniform(-.5,.5)) for i in range(30)];[add(fx,bell(2093,.5),s+x,.13) for x in(.4,.55,1.0)]
s=S['j_guess'];add(fx,boing(),s+.03,.25);[add(fx,tick(),s+.1+.12*i,.3) for i in range(5)]
s=S['j_broke'];add(fx,noise(.5,2500,9000)*np.exp(-q(.5)*8),s+.28,.5);add(fx,metal(1.2,.5),s+.28,.25);add(fx,thump(),s+.28,1.2);sob(s+.6,.12);sob(s+.95,.09)
s=S['j_boss'];[quack(s+.15+.24*i,.13,.5*(-1)**i) for i in range(8)] if 0 else [quack(s+.15+.24*i,.13) for i in range(8)];[add(fx,bonk(),s+.35+.7*i,.16) for i in range(3)]
s=S['k_back'];wind(s,s+2.,.20);add(fx,bell(220,2.6),s+.1,.11)
s=S['k_deal'];add(fx,bell(880,1.6),s+.5,.12);add(fx,sparkle(),s+1.2,.06);add(fx,bell(1318,1.4),s+2.65,.13)
s=S['k_dub'];add(fx,levelup(),s+.05,.13);cheer(s,s+1.35,.20)
s=S['l_end'];ding(s+.02,.24);cheer(s,s+4.,.13);[(cheer(s+x,s+x+.8,.22),add(fx,thump(),s+x,.8)) for x in(.62,1.5)];add(fx,braam(33,1.),s+2.3,.3);[add(fx,tick(),s+2.8+i*.2,.22) for i in range(5)]
fx*=.72;mus*=.76
master(END-.2,[(39.82,39.95,.08),(41.1,41.24,.1),(52.95,53.10,.03),(60.28,60.42,.06)],comp=.18,duck=.6)
