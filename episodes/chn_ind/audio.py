"""score + comedy sound design -> mix.wav"""
from gags import *
END=67.2;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.9,8.7,(33,34),1.),(12.9,14.9,(33,36),1.),(15.0,19.4,(36,38),1.),(20.6,25.1,(36,38),1.),(26.6,28.6,(33,34),1.),(42.4,44.8,(33,34),1.1),(47.3,49.0,(33,36),1.),(52.45,56.4,(36,38),1.),(61.7,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0,2.9,(33,40,45),.6,800),(2.95,4.8,(38,45,50,57),.5,1100),(8.8,11.1,(33,40,45),.55,800),(11.2,12.8,(33,40,45),.55,900),(19.55,20.55,(38,45,50,57),.5,1100),(25.25,26.5,(33,40,45),.55,900),(29.3,34.0,(38,45,50,57),.55,1300),(34.05,40.8,(41,48,53,57),.55,1300),(40.9,42.3,(33,40,45),.6,700),(44.95,47.2,(33,40,45),.55,800),(49.9,52.35,(41,48,53,57),.55,1400),(56.65,61.4,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(34.05,40.8,st*4,(38,41,43,44,43,41),.22);bass_walk(49.9,52.3,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_two'];wind(s,s+2.9,.18);add(fx,riser(1.0),s+.0,.3);add(fx,braam(31,1.2),s+.95,.42);add(fx,thud(),s+1.8,2.);growl(s+2.2,.5,.12)
s=S['a_sign'];k=q(.4);add(fx,np.sin(tau*(1500*k-1100*k*k)),s,.06);add(fx,thud(),s+.42,2.2);add(fx,bonk(),s+.44,.5);add(fx,boing(),s+.6,.18);add(fx,crickets(.7),s+1.1,.07)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.08,.76)];add(fx,riser(1.2),s+1.6,.28);add(fx,braam(33,.9),s+3.1,.4);crowdy(s,s+3.8,.22)
s=S['b_note'];[(add(fx,thud(),s+x,1.5),add(fx,snap(),s+x,.3)) for x in(.52,1.42)]
s=S['c_chn'];add(fx,bell(880,.7),s+.08,.2);[add(fx,pop(),s+.45+.055*i,.12,rng.uniform(-.6,.6)) for i in range(20)];[add(fx,thud(),s+1.7+.25*i,.8) for i in range(8)];add(fx,boom(1.2),s+2.2,1.);crowdy(s+2.,s+3.7,.2)
s=S['c_ind'];[add(fx,pop(),s+.1+.05*i,.12,rng.uniform(-.6,.6)) for i in range(18)];add(fx,boom(1.),s+.95,.9);crowdy(s+.6,s+2.2,.25);growl(s+.05,.5,.12)
s=S['c_bro'];crowdy(s,s+2.2,.36);add(fx,scratch(),s+.02,.2);add(fx,braam(33,1.),s+1.1,.36)
s=S['d_sea'];wind(s,s+3.1,.18);add(fx,bell(880,.7),s+.08,.2);[add(fx,whoosh(.3),s+.25*i,.4) for i in range(3)];add(fx,boom(1.1),s+1.5,.8)
s=S['d_two'];wind(s,s+2.4,.18);[add(fx,pop(),s+x,.4) for x in(.05,.52)];add(fx,levelup(),s+1.78,.14)
s=S['e_tank'];k=q(3.9);add(fx,noise(3.9,40,240)*(.7+.3*np.sin(tau*9*k)),s,.6);add(fx,bell(880,.7),s+.1,.2);add(fx,boom(1.2),s+2.08,1.);add(fx,crickets(.8),s+3.2,.07)
s=S['e_nah'];add(fx,scratch(),s,.3);add(fx,thud(),s+.08,1.8);add(fx,whoosh(.4),s+.45,.4);add(fx,riser(.6),s+.7,.25)
s=S['f_him'];wind(s,s+3.4,.30);[add(fx,bell(m(n),1.6),s+.15+.12*i,.12) for i,n in enumerate((60,67,72,76))];add(fx,boom(1.6),s+.15,1.);add(fx,braam(33,1.),s+2.7,.36)
s=S['f_park'];wind(s,s+1.6,.2);[add(fx,boing(),s+.2+.45*i,.12) for i in range(3)];add(fx,bonk(),s+.1,.3)
s=S['f_heli'];k=q(2.5);pt=np.maximum(0,np.sin(tau*13*k))**3;add(fx,noise(2.5,60,700)*pt*(.8+.2*np.sin(tau*.9*k)),s,.55);add(fx,trombone(),s+1.75,.10)
s=S['f_air'];[add(fx,noise(.32,500,2600)*np.sin(np.pi*np.arange(len(noise(.32,500,2600)))/len(noise(.32,500,2600))),s+.1+.5*i,.16,(-.4,.4)[i%2]) for i in range(5)];[add(fx,tick(1100+70*i),s+.55+.26*i,.26) for i in range(6)]
s=S['g_boss'];growl(s+.1,1.,.12);add(fx,riser(1.0),s+.4,.35);k=q(1.1);add(fx,noise(1.1,30,160),s+1.2,1.3);add(fx,braam(28,1.6),s+1.5,.5);[add(fx,tick(700+50*i),s+1.65+.06*i,.16) for i in range(10)];add(fx,snap(),s+2.45,.35);add(fx,levelup(),s+2.5,.16)
s=S['h_trade'];add(fx,braam(33,.8),s+.10,.34);[add(fx,tick(500+40*(i%3)),s+.9+.3*i,.18) for i in range(5)];add(fx,scratch(),s+2.32,.34);add(fx,boom(1.4),s+2.42,1.2);add(fx,bonk(),s+2.6,.4);add(fx,trombone(),s+3.3,.10);add(fx,crickets(.7),s+4.2,.07)
s=S['h_pak'];[add(fx,bell(m(n),.7),s+.85+.09*i,.11) for i,n in enumerate((72,76,79,84))];add(fx,pop(),s+1.6,.45)
s=S['h_card'];[add(fx,pop(),s+x,.45) for x in(.72,1.0,1.74)];add(fx,whoosh(.2),s+2.4,.3);[(add(fx,snap(),s+2.75+.10*i,.28),add(fx,bell(1500+120*i,.3),s+2.75+.10*i,.07)) for i in range(8)];add(fx,levelup(),s+3.6,.12)
s=S['j_quiet'];wind(s,s+4.8,.12);add(fx,bell(m(57),2.4),s+.6,.12);add(fx,bell(m(52),2.6),s+4.1,.12)
s=S['m_end'];crowdy(s+.3,s+5.4,.14);[add(fx,thump(),s+x,.9) for x in(.86,1.57,3.24,3.96)];add(fx,bell(880,.7),s+2.24,.2);crowdy(s+3.2,s+4.3,.24);add(fx,riser(.7),s+3.65,.2);add(fx,braam(33,1.),s+4.4,.32)
fx*=.62;mus*=.66
master(END-.2,[(3.28,3.35,.05),(29.18,29.30,.05),(42.31,42.40,.05),(47.18,47.29,.06),(56.55,56.66,.06)],comp=.18,duck=.6)
