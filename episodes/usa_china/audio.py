"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.4;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,2.7,(33,34),1.),(6.95,11.2,(33,36),.9),(13.3,18.0,(33,34),.8),(20.95,25.85,(33,36),.95),(35.0,36.6,(36,38),.9),(57.3,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((2.8,6.9,(41,48,53,57),.5,1300),(11.25,13.2,(41,48,53,57),.5,1200),(18.7,20.9,(38,45,50),.5,1000),(25.95,31.0,(41,48,53,57),.5,1300),(31.05,34.9,(33,40,45),.45,800),(36.7,44.7,(38,45,50,57),.5,1200),(44.8,53.7,(41,48,53,57,60),.5,1300),(53.85,57.1,(33,40),.55,480)): bed(a,b,n,g,c)
bass_walk(2.8,6.8,st*4,(38,41,43,44,43,41),.2);bass_walk(25.95,30.9,st*4,(38,41,43,44,43,41),.2);bass_walk(38.0,53.6,st*4,(33,36,38,39,38,36),.2)
for T in(54.1,55.2,56.3): add(mus,heart(),T,.6)
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
s=S['a_face'];growl(s+.02,.7,.22);add(fx,bonk(),s+.30,.45);add(fx,thud(),s+.30,1.8);add(fx,braam(33,1.),s+.25,.3)
s=S['a_ring'];ding(s+.02,.3);cheer(s,s+.8,.14)
s=S['a_bro'];add(fx,slide(.45,1100,600),s+.35,.06);add(fx,pop(),s+.85,.2)
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['c_flex'];add(fx,metal(.5,.6),s+.2,.10);add(fx,metal(.35,1.4),s+.80,.24);add(fx,thump(),s+.80,1.);add(fx,sparkle(),s+1.1,.06)
s=S['c_car'];jetfly(s+.1,s+2.1,.45);horn(s+.05,.14);flip(s+.85,.5)
s=S['c_three'];[(plop(s+.15+.14*i,.16),quack(s+.20+.14*i,.10)) for i in range(3)];flip(s+.88,.4);add(fx,crickets(.6),s+1.35,.07)
s=S['d_sold'];[add(fx,pop(),s+.05+.03*i,.16,-.5) for i in range(13)];[add(fx,pop(),s+.9+.035*i,.18,.5) for i in range(20)];add(fx,thump(),s+1.65,.8)
s=S['d_ships'];horn(s+.05,.18);wind(s,s+1.9,.14);add(fx,braam(33,1.),s+.25,.28)
s=S['e_sink'];add(fx,slide(.7,1200,280),s+.12,.09);plop(s+.55,.35);add(fx,slide(.3,1700,700),s+.98,.08);plop(s+1.28,.5);add(fx,bell(1568,.8),s+1.45,.22)
s=S['e_yard'];[(add(fx,metal(.6,.18),s+.15+.23*i,.12,-.4+.05*i),add(fx,thud(),s+.15+.23*i,.5)) for i in range(15)];add(fx,braam(33,1.2),s+1.25,.4);add(fx,thump(),s+1.25,1.)
s=S['e_200'];add(fx,boom(1.),s+.03,.8);add(fx,scratch(),s+.02,.22)
s=S['f_chat'];[(add(fx,bell(1318+90*i,.35),s+x,.17),add(fx,pop(),s+x,.3)) for i,x in enumerate((.55,1.75,2.30,2.98))]
s=S['f_squad'];cheer(s,s+1.4,.20);add(fx,levelup(),s+.1,.12)
s=S['g_alone'];wind(s,s+1.4,.2);add(fx,crickets(1.2),s+.1,.09)
s=S['g_nk'];k=q(.5);add(fx,env(fl(np.sign(np.sin(tau*(470+90*np.sin(np.pi*k/.5))*k)),2600),.02,.1),s+.05,.09);add(fx,noise(.35,800,6000)*np.exp(-q(.35)*12),s+.1,.3);add(fx,trombone(),s+.45,.08)
s=S['g_list'];add(fx,thud(),s+.52,1.8);add(fx,snap(),s+.52,.4)
s=S['h_win'];add(fx,levelup(),s+.05,.16);cheer(s,s+1.6,.24)
s=S['h_hmm'];add(fx,scratch(),s+.02,.38);add(fx,bonk(),s+.26,.2)
s=S['i_toys'];quack(s+.3);quack(s+.7);[add(fx,bell(f,.4),s+.1+.14*i,.07) for i,f in enumerate((1047,1319,1568,1319,1760,1568,2093))];[(add(fx,thud(),s+1.67+.16*i,1.3,-.5+.5*i),add(fx,snap(),s+1.67+.16*i,.3)) for i in range(3)]
s=S['i_flag'];wind(s,s+3.,.28);add(fx,thud(),s+2.08,2.);add(fx,pipe(),s+2.1,.13)
s=S['i_face'];add(fx,snap(),s+.12,.45);add(fx,trombone(),s+.2,.09)
s=S['j_trade'];[add(fx,tick(2600),s+.1+.06*i,.22) for i in range(24)];add(fx,kaching(),s+.5,.24);add(fx,kaching(),s+1.6,.16)
s=S['j_toxic'];[add(fx,bell(f,.7),s+.1+.18*i,.10) for i,f in enumerate((784,988,1175))];add(fx,metal(1.6,.3),s+.88,.2);add(fx,scratch(),s+.88,.22);add(fx,trombone(),s+1.35,.10)
s=S['k_ocean'];wind(s,s+3.5,.26);[plop(s+.3+.35*i,.12) for i in range(9)];quack(s+2.6,.10);add(fx,trombone(),s+1.4,.09)
s=S['l_nukes'];add(fx,boom(2.2),s+.02,.7)
s=S['l_lose'];add(fx,bell(220,2.),s+.05,.14);add(fx,boom(1.),s+.05,.4)
s=S['m_ring'];ding(s+.05,.24);[(add(fx,beep(190,.25),s+x,.18),add(fx,thud(),s+x,1.4)) for x in(.47,1.15)];add(fx,braam(33,1.2),s+1.58,.4)
s=S['n_end'];cheer(s,s+3.3,.15);add(fx,pop(),s+.1,.3);[(cheer(s+x,s+x+.8,.22),add(fx,thump(),s+x,.8)) for x in(.68,1.62)];[add(fx,tick(),s+2.3+i*.2,.22) for i in range(5)]
fx*=.72;mus*=.76
master(END-.2,[(24.60,24.72,.05),(36.55,36.68,.05),(53.68,53.84,.05),(57.10,57.22,.05)],comp=.18,duck=.6)
