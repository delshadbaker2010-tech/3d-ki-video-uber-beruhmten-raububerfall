"""score + comedy sound design -> mix.wav"""
from gags import *
END=65.2;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.92,8.14,(33,34),1.),(8.26,8.9,(33,34),1.),(9.02,17.08,(33,36),1.),(47.72,53.82,(33,36),1.),(62.5,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,4.52,(33,36,40),0.56,1400),(4.64,6.8,(41,48,53,57),0.6,1600),(17.2,26.6,(41,48,53,57),0.6,1600),(26.72,29.08,(33,36,40),0.58,1500),(29.2,32.66,(38,45,50,57),0.54,1300),(32.78,35.82,(33,36,40),0.6,1600),(35.94,41.14,(41,48,53,57),0.56,1400),(41.26,47.6,(38,45,50,57),0.56,1400),(59.66,62.38,(33,36,40),0.6,1500),(53.96,59.55,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,4.52,st*4,(38,41,43,44,43,41),.2);bass_walk(4.64,6.8,st*4,(38,41,43,44,43,41),.2);bass_walk(17.2,26.6,st*4,(38,41,43,44,43,41),.2);bass_walk(26.72,29.08,st*4,(38,41,43,44,43,41),.2);bass_walk(29.2,32.66,st*4,(38,41,43,44,43,41),.2);bass_walk(32.78,35.82,st*4,(38,41,43,44,43,41),.2);bass_walk(35.94,41.14,st*4,(38,41,43,44,43,41),.2);bass_walk(41.26,47.6,st*4,(38,41,43,44,43,41),.2);bass_walk(59.66,62.38,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_chap'];[(add(fx,thump(),s+x,.9),add(fx,metal(.15,2),s+x+.02,.10)) for x in(.34,.44)];add(fx,braam(33,.8),s+.90,.34);add(fx,boom(1.4),s+2.17,1.3);add(fx,scratch(),s+3.28,.30);add(fx,crickets(.9),s+3.62,.22)
s=S['b_out'];[add(fx,tick(1500),s+x,.20) for x in(.3,.42,.9)];quack(s+.62,.26);add(fx,boom(1.3),s+1.46,1.15);add(fx,trombone(),s+1.55,.11)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.08,.83)];add(fx,whoosh(.4),s+.48,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.7,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(700+30*i),s+2.2+.07*i,.20) for i in range(9)];add(fx,thump(),s+2.78,.8);add(fx,whoosh(.7),s+3.5,.7);[add(fx,tick(500+8*i),s+4.3+.032*i,.14) for i in range(62)];stampede(s+4.5,s+6.3,.16);add(fx,boom(1.5),s+6.34,1.4);add(fx,levelup(),s+7.06,.18);cheer(s+7.06,s+8.0,.3)
s=S['d_beer'];add(fx,bell(880,.7),s+.05,.2);add(fx,pop(),s+.52,.8);[add(fx,bell(m(x),.8),s+.55+.09*i,.11) for i,x in enumerate((72,76,79))];quack(s+1.9,.24);add(fx,thud(),s+2.96,.9);plop(s+3.05,.8);surf(s+3.0,s+3.9,.16);add(fx,boom(1.6),s+3.84,1.4);cheer(s+3.9,s+6.1,.34);add(fx,pop(),s+4.72,.9);add(fx,sparkle(),s+4.76,.3);add(fx,levelup(),s+6.28,.20);add(fx,boing(),s+7.64,.22);crowdy(s+7.9,s+9.2,.18)
s=S['e_strat'];add(fx,bell(98,1.6),s+.05,.24);add(fx,riser(.6),s+.25,.2);stampede(s+.9,s+2.45,.34);[add(fx,metal(.15,2),s+1.0+.22*i,.09) for i in range(6)]
s=S['e_igel'];[plop(s+.35+.15*i,.35) for i in range(6)];add(fx,sparkle(),s+1.34,.36);[add(fx,bell(m(x),1.),s+1.34+.12*i,.11) for i,x in enumerate((76,79,84))];add(fx,scratch(),s+2.12,.34);quack(s+2.9,.28)
s=S['f_steel'];[(add(fx,metal(.5,2),s+.28+.12*i,.26),add(fx,thump(),s+.28+.12*i,.9)) for i in range(3)];stampede(s+1.0,s+2.4,.24);add(fx,boom(1.7),s+2.45,1.5);add(fx,metal(.9,2),s+2.46,.34);add(fx,bonk(),s+2.48,.4);add(fx,sparkle(),s+2.7,.16)
s=S['i_part'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1568,.10),s+1.0+.07*i,.10) for i in range(5)];ding(s+1.82,.24);[add(fx,bell(1318,.10),s+2.3+.07*i,.10) for i in range(5)];add(fx,scratch(),s+3.22,.26);add(fx,crickets(.45),s+3.5,.2);add(fx,boom(1.3),s+4.24,1.1);add(fx,trombone(),s+4.5,.11)
s=S['j_debt'];add(fx,boom(1.4),s+.12,1.1);[add(fx,tick(900),s+1.2+.11*i,.14) for i in range(24)];add(fx,boom(1.3),s+2.48,1.1);add(fx,riser(.5),s+2.8,.2);quack(s+3.9,.24);add(fx,kaching(),s+5.05,.34);plop(s+5.05,.8);add(fx,boing(),s+5.6,.2)
s=S['k_tank'];add(fx,braam(33,.8),s+.05,.34);add(fx,bell(98,1.6),s+.1,.24);[add(fx,thud(),s+1.5+.07*i,.24) for i in range(5)];add(fx,thump(),s+1.92,.9);add(fx,whoosh(.7),s+2.4,.6);[add(fx,thud(),s+3.1+.032*i,.13) for i in range(42)];add(fx,boom(1.7),s+3.74,1.5);add(fx,levelup(),s+4.84,.22);cheer(s+4.84,s+6.0,.36)
s=S['l_snow'];wind(s,s+3.,.10);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+1.6,.10)
s=S['l_cand'];wind(s,s+2.7,.07);[add(fx,bell(m(x),2.6),s+.2+.45*i,.11) for i,x in enumerate((60,64,67))]
s=S['n_hedge'];add(fx,boom(1.3),s+.08,1.1);stampede(s+.1,s+1.9,.24);add(fx,riser(.6),s+1.4,.22);add(fx,boing(),s+2.16,.34);add(fx,sparkle(),s+2.3,.2)
s=S['m_end'];crowdy(s+.1,s+2.6,.2);[add(fx,thump(),s+x,.9) for x in(.04,.62)];add(fx,riser(.4),s+.86,.2);add(fx,braam(33,.8),s+1.28,.32)
fx*=.55;mus*=.56
master(END-.2,[(3.28,3.4,0.13),(4.51,4.63,0.06),(6.79,6.91,0.06),(8.13,8.25,0.06),(8.89,9.01,0.06),(15.16,15.28,0.13),(17.07,17.19,0.06),(20.84,20.96,0.13),(26.59,26.71,0.06),(29.07,29.19,0.06),(32.65,32.77,0.06),(35.81,35.93,0.06),(39.02,39.14,0.13),(41.13,41.25,0.06),(43.52,43.64,0.13),(47.59,47.71,0.06),(51.24,51.36,0.13),(53.81,53.93,0.06),(56.83,56.95,0.06),(59.53,59.65,0.06),(62.37,62.49,0.06)],comp=.18,duck=.6)
