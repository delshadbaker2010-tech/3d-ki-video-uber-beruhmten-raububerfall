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
for a,b,r,g in((4.4,5.54,(33,34),1.),(5.66,6.28,(33,34),1.),(6.4,12.49,(33,36),1.),(12.61,18.96,(33,36),1.),(28.64,32.09,(33,36),1.),(61.78,64.24,(33,36),1.),(64.36,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,4.28,(41,48,53,57),0.58,1500),(19.08,20.89,(38,45,50,57),0.56,1400),(21.01,25.59,(33,36,40),0.58,1500),(25.71,28.52,(41,48,53,57),0.58,1600),(32.21,35.14,(38,45,50,57),0.54,1200),(35.26,39.39,(33,36,40),0.58,1500),(39.51,41.76,(38,45,50,57),0.52,1100),(41.88,49.79,(41,48,53,57),0.58,1500),(49.93,61.67,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,4.28,st*4,(38,41,43,44,43,41),.2);bass_walk(19.08,20.89,st*4,(38,41,43,44,43,41),.2);bass_walk(21.01,25.59,st*4,(38,41,43,44,43,41),.2);bass_walk(25.71,28.52,st*4,(38,41,43,44,43,41),.2);bass_walk(32.21,35.14,st*4,(38,41,43,44,43,41),.2);bass_walk(35.26,39.39,st*4,(38,41,43,44,43,41),.2);bass_walk(39.51,41.76,st*4,(38,41,43,44,43,41),.2);bass_walk(41.88,49.79,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_rice'];add(fx,boom(1.3),s+.06,.9);[add(fx,slide(.25),s+.3+.6*i,.09) for i in range(4)];add(fx,riser(.7),s+1.75,.26);add(fx,boom(1.7),s+2.52,1.4);add(fx,pop(),s+2.52,1.);surf(s+2.6,s+3.6,.20);[plop(s+2.95+.10*i,.35) for i in range(6)];add(fx,thud(),s+3.45,.8);add(fx,crickets(.4),s+3.9,.22)
s=S['b_vs'];[add(fx,thump(),s+x,.9) for x in(.06,.78)];add(fx,whoosh(.4),s+.62,.6)
s=S['b_who'];add(fx,braam(33,.8),s+.05,.4);crowdy(s,s+.7,.24)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(600+14*i),s+1.9+.09*i,.18) for i in range(6)];add(fx,whoosh(.7),s+2.6,.6);[add(fx,tick(500+9*i),s+3.5+.035*i,.14) for i in range(40)];stampede(s+3.5,s+5.3,.16);add(fx,boom(1.6),s+4.2,1.3);add(fx,levelup(),s+5.38,.18);cheer(s+5.4,s+6.1,.30)
s=S['d_air'];add(fx,bell(98,1.4),s+.05,.24);[add(fx,pop(),s+1.82+.10*i,.4) for i in range(4)];add(fx,crickets(.6),s+2.9,.26);add(fx,whoosh(.6),s+3.5,.5);jetfly(s+4.0,s+5.6,.12);add(fx,boom(1.6),s+4.42,1.3);add(fx,levelup(),s+5.49,.20);cheer(s+5.5,s+6.3,.30)
s=S['d_sky'];jetfly(s,s+1.95,.20);add(fx,boom(1.4),s+.70,1.1);add(fx,trombone(),s+1.0,.10)
s=S['e_drive'];add(fx,bell(880,.7),s+.05,.2);surf(s+.95,s+2.3,.18);add(fx,scratch(),s+2.32,.30);[(add(fx,thump(),s+3.12+.14*i,1.),add(fx,boing(),s+3.14+.14*i,.16)) for i in range(2)];add(fx,boom(1.4),s+3.14,1.1)
s=S['f_jam'];[(add(fx,bell(f,.30),s+x,.10),add(fx,bell(f*1.26,.30),s+x,.08)) for x,f in((.05,392),(.38,440),(.62,349),(1.0,392),(1.25,466),(1.8,349),(2.1,440),(2.5,392))];quack(s+1.62,.20);quack(s+2.55,.26);crowdy(s,s+2.8,.12)
s=S['g_foot'];add(fx,bell(98,1.4),s+.05,.22);crowdy(s,s+3.5,.22);[add(fx,thud(),s+.02+.62*i,.5) for i in range(4)];add(fx,thump(),s+2.05,1.);add(fx,whoosh(.4),s+2.1,.5);cheer(s+2.5,s+3.5,.40)
s=S['g_tv'];cheer(s,s+1.5,.07);add(fx,crickets(.8),s+1.05,.14);add(fx,trombone(),s+1.75,.13);add(fx,levelup(),s+2.28,.18)
s=S['h_stop'];add(fx,scratch(),s+.04,.26);surf(s+.6,s+2.6,.18);add(fx,riser(.5),s+2.1,.22);add(fx,metal(.5,5),s+2.66,.30);add(fx,boom(1.6),s+2.68,1.4);[plop(s+2.95+.09*i,.45) for i in range(9)]
s=S['h_cry'];[plop(s+.3+.13*i,.22) for i in range(14)];add(fx,trombone(),s+.7,.12);add(fx,boing(),s+1.46,.16)
s=S['i_call'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1180,.09),s+.55+.11*i,.12) for i in range(3)];add(fx,pop(),s+1.35,.9);add(fx,whoosh(.4),s+1.3,.4);[ding(s+x,.12) for x in(2.02,2.10)];add(fx,riser(.5),s+4.55,.20);add(fx,boom(1.8),s+5.25,1.4);add(fx,sparkle(),s+5.3,.18);add(fx,metal(.5,5),s+6.75,.22);add(fx,trombone(),s+6.9,.14)
s=S['j_bag'];wind(s,s+10.3,.06);add(fx,bell(m(45),3.4),s+.1,.16);add(fx,bell(m(52),3.),s+3.95,.11);add(fx,bell(m(48),3.),s+7.5,.09);add(fx,bell(m(45),2.8),s+9.3,.12)
s=S['k_fl'];wind(s,s+1.5,.05);[add(fx,bell(m(x),2.4),s+.1+.38*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);[add(fx,thud(),s+.42,.6) for _ in(0,)];ding(s+.45,.14);crowdy(s+.3,s+2.5,.2);add(fx,riser(.6),s+1.45,.20);add(fx,boom(1.5),s+2.14,1.2)
s=S['m_end'];crowdy(s+.1,s+2.6,.2);[add(fx,thump(),s+x,.9) for x in(.04,.80)];add(fx,braam(33,.8),s+1.46,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.38,2.5,0.13),(4.27,4.39,0.06),(5.53,5.65,0.06),(6.27,6.39,0.06),(12.48,12.6,0.06),(14.95,15.07,0.13),(18.95,19.07,0.06),(20.88,21.0,0.06),(23.22,23.34,0.13),(25.58,25.7,0.06),(28.51,28.63,0.06),(32.08,32.2,0.06),(33.05,33.17,0.13),(35.13,35.25,0.06),(37.75,37.87,0.13),(39.38,39.5,0.06),(41.75,41.87,0.06),(46.35,46.47,0.13),(49.78,49.9,0.06),(60.13,60.25,0.06),(61.65,61.77,0.06),(64.23,64.35,0.06)],comp=.18,duck=.6)
