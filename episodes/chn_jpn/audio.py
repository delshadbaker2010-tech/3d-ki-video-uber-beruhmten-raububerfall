"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.85;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.95,8.05,(33,34),1.),(16.2,21.1,(33,36),1.),(23.4,25.4,(36,38),1.),(28.5,29.95,(33,34),1.1),(30.1,38.3,(36,38),1.),(45.35,47.7,(33,34),1.),(49.9,53.2,(33,34),1.),(59.0,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0,2.4,(38,45,50,57),.5,1000),(2.6,4.8,(41,48,53,57),.55,1300),(8.2,10.6,(33,40,45),.55,900),(10.65,16.0,(41,48,53,57),.55,1400),(21.2,23.3,(38,45,50,57),.5,1100),(25.55,28.3,(33,40,45),.5,500),(38.5,40.4,(41,48,53,57),.5,1300),(41.45,45.25,(38,45,50,57),.55,1300),(47.85,49.7,(33,40,45),.55,700),(53.45,58.7,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(10.65,16.0,st*4,(38,41,43,44,43,41),.22);bass_walk(2.6,4.8,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_panda'];growl(s+.05,.9,.14);[add(fx,thud(),s+x,.9) for x in(.1,.75)];add(fx,riser(1.0),s+1.4,.3);add(fx,boom(1.3),s+2.55,1.1);[add(fx,pluck(n),s+2.6+.11*i,.08) for i,n in enumerate((72,69,67,64,60,64,60,57))];[add(fx,pop(),s+2.4+.18*i,.16,-.1*i) for i in range(9)];add(fx,trombone(),s+3.6,.10)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.08,.60)];add(fx,riser(1.0),s+1.3,.28);add(fx,braam(33,.9),s+2.45,.4);crowdy(s,s+3.1,.22)
s=S['b_beef'];k=q(2.4);add(fx,noise(2.4,2500,9000)*(.6+.4*np.sin(tau*5*k)),s,.09);add(fx,whoosh(.4),s+.8,.35);add(fx,thud(),s+1.32,1.4)
s=S['b_ghost'];jetfly(s,s+.9,.22);add(fx,beep(300,.16),s+.86,.25);add(fx,beep(240,.28),s+1.04,.25);add(fx,pop(),s+1.92,.45);k=q(1.3);add(fx,np.sin(tau*(520*k+60*np.sin(tau*3*k)/tau*2))*np.sin(np.pi*k/1.3),s+3.4,.07);add(fx,boing(),s+4.0,.22);add(fx,crickets(.8),s+4.6,.07)
s=S['c_sold'];add(fx,bell(880,.7),s+.03,.2);[add(fx,pop(),s+1.15+.05*i,.12,-.4) for i in range(18)];add(fx,boom(1.2),s+1.72,1.);[add(fx,pop(),s+3.45+.07*i,.3,.5) for i in range(8)];add(fx,crickets(.6),s+2.7,.08);add(fx,scratch(),s+5.05,.26);add(fx,boing(),s+5.2,.18)
s=S['d_fleet'];wind(s,s+3.4,.18);add(fx,bell(880,.7),s+.08,.2);horn(s+.5,.14);horn(s+1.9,.16);add(fx,boom(1.1),s+1.95,.9)
s=S['d_quiet'];[add(fx,bell(1300,1.2),s+x,.10) for x in(.3,1.3,2.2)];add(fx,noise(2.9,40,200),s,.35);add(fx,thud(),s+3.0,2.6);add(fx,braam(38,.6),s+3.0,.4);whis(s+3.65,.4,.12);add(fx,snap(),s+3.72,.3)
s=S['e_swarm'];add(fx,bell(880,.7),s+.05,.22);jetfly(s,s+1.5,.42);jetfly(s+1.3,s+2.9,.42);add(fx,boom(1.),s+1.62,.8)
s=S['e_f35'];jetfly(s,s+2.,.36);add(fx,sparkle(),s+1.55,.12);jetfly(s+3.2,s+5.,.36);add(fx,levelup(),s+4.3,.15)
s=S['f_win'];crowdy(s,s+1.5,.32);add(fx,levelup(),s+.15,.12);add(fx,scratch(),s+1.55,.32);add(fx,crickets(.6),s+1.7,.07);add(fx,thump(),s+2.0,.8)
s=S['f_ocean'];wind(s,s+3.8,.22);horn(s+.8,.10);[(add(fx,pop(),s+2.1+.17*i,.35,rng.uniform(-.6,.6)),add(fx,bell(m(72+2*i),.4),s+2.12+.17*i,.08)) for i in range(6)]
s=S['f_boss'];growl(s+.1,.7,.12);add(fx,braam(28,1.5),s+.92,.46);add(fx,thud(),s+.94,1.6);[add(fx,tick(700+50*i),s+.6+.05*i,.14) for i in range(8)]
s=S['g_who'];add(fx,riser(1.1),s+.9,.32);add(fx,thud(),s+2.04,2.6);add(fx,boom(1.4),s+2.06,1.1);crowdy(s+2.1,s+3.3,.3);add(fx,snap(),s+3.1,.3);add(fx,whoosh(.25),s+3.9,.4);add(fx,braam(33,1.),s+4.78,.38)
s=S['j_quiet'];wind(s,s+5.2,.07);add(fx,bell(m(57),2.4),s+.6,.12);add(fx,bell(m(52),2.6),s+4.6,.12)
s=S['m_end'];crowdy(s+.3,s+5.6,.14);[add(fx,thump(),s+x,.9) for x in(.72,1.48,3.42,4.26)];add(fx,bell(880,.7),s+2.56,.2);crowdy(s+3.4,s+4.6,.24);add(fx,riser(.7),s+4.0,.2);add(fx,braam(33,1.),s+4.76,.32)
fx*=.62;mus*=.66
master(END-.2,[(2.42,2.50,.05),(28.38,28.50,.05),(39.95,40.10,.05),(49.76,49.88,.05),(53.33,53.44,.06)],comp=.18,duck=.6)
