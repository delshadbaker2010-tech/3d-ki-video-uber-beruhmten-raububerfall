"""score + comedy sound design -> mix.wav"""
from gags import *
END=66.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((6.62,8.72,(33,34),1.),(8.84,15.35,(33,36),1.),(15.47,21.21,(33,36),1.),(23.22,27.75,(33,36),1.),(60.87,63.5,(33,36),1.),(63.62,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0.06,4.38,(41,48,53,57),0.56,1400),(4.5,6.5,(33,36,40),0.58,1400),(21.33,23.1,(33,36,40),0.58,1400),(27.87,30.88,(38,45,50,57),0.58,1500),(31.0,33.74,(33,36,40),0.54,1200),(33.86,37.36,(41,48,53,57),0.6,1600),(37.48,38.76,(41,48,53,57),0.58,1400),(38.88,44.19,(38,45,50,57),0.56,1500),(44.31,46.15,(41,48,53,57),0.6,1700),(46.27,48.23,(38,45,50,57),0.58,1500),(48.35,52.1,(41,48,53,57),0.58,1500),(52.24,60.76,(36,43,48,55),0.34,600)): bed(a,b,n,g,c)
bass_walk(0.06,4.38,st*4,(38,41,43,44,43,41),.2);bass_walk(4.5,6.5,st*4,(38,41,43,44,43,41),.2);bass_walk(21.33,23.1,st*4,(38,41,43,44,43,41),.2);bass_walk(27.87,30.88,st*4,(38,41,43,44,43,41),.2);bass_walk(31.0,33.74,st*4,(38,41,43,44,43,41),.2);bass_walk(33.86,37.36,st*4,(38,41,43,44,43,41),.2);bass_walk(37.48,38.76,st*4,(38,41,43,44,43,41),.2);bass_walk(38.88,44.19,st*4,(38,41,43,44,43,41),.2);bass_walk(44.31,46.15,st*4,(38,41,43,44,43,41),.2);bass_walk(46.27,48.23,st*4,(38,41,43,44,43,41),.2);bass_walk(48.35,52.1,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_ket'];wind(s,s+.5,.06);add(fx,slide(.5),s+.15,.14);plop(s+.3,.5);plop(s+.8,.4);add(fx,scratch(),s+1.28,.20);add(fx,boom(1.6),s+1.30,1.1);add(fx,riser(.5),s+2.5,.30);add(fx,boom(1.8),s+3.04,1.6);[plop(s+3.06+.09*i,.7) for i in range(7)];add(fx,thud(),s+3.98,.9);add(fx,boing(),s+4.0,.15)
s=S['a_cop'];[add(fx,bell(740 if i%2 else 980,.22),s+.05+.2*i,.13) for i in range(10)];add(fx,thump(),s+.1,.8);add(fx,boom(1.7),s+1.19,1.4);add(fx,whoosh(.25),s+1.3,.5);add(fx,slide(.3),s+1.36,.12);add(fx,trombone(),s+1.5,.08)
s=S['b_who'];add(fx,thump(),s+.06,1.);add(fx,thump(),s+.78,1.);add(fx,braam(33,.8),s+1.32,.4);crowdy(s+.9,s+2.2,.22)
s=S['c_sold'];add(fx,bell(880,.7),s+.05,.2);[add(fx,tick(480+14*i),s+1.72+.05*i,.18) for i in range(17)];add(fx,boom(1.5),s+2.9,1.);add(fx,whoosh(.5),s+3.05,.5);[add(fx,tick(520+12*i),s+3.92+.045*i,.18) for i in range(22)];add(fx,boom(1.7),s+4.95,1.4);add(fx,levelup(),s+5.54,.18);cheer(s+5.5,s+6.5,.28)
s=S['d_tank'];add(fx,bell(98,1.4),s+.05,.24);[add(fx,metal(.3,.6),s+1.72+.08*i,.12) for i in range(6)];add(fx,thud(),s+2.3,.8);add(fx,whoosh(.5),s+2.6,.5);[add(fx,metal(.3,.5),s+3.32+.055*i,.10) for i in range(19)];add(fx,boom(1.8),s+3.90,1.5);add(fx,levelup(),s+5.0,.18);cheer(s+5.,s+5.8,.28)
s=S['e_cook'];stampede(s,s+1.,.16);[add(fx,metal(.4,.4),s+.1+.12*i,.12) for i in range(6)];add(fx,boom(1.8),s+.96,1.5);add(fx,scratch(),s+.94,.16);add(fx,trombone(),s+1.05,.11)
s=S['f_duck'];surf(s,s+4.6,.12);add(fx,braam(33,.8),s+.86,.30);add(fx,riser(.6),s+1.9,.20);add(fx,crickets(.8),s+2.60,.26);plop(s+3.44,1.);quack(s+3.62,.20);quack(s+4.0,.16);add(fx,trombone(),s+4.0,.09)
s=S['f_car'];surf(s,s+3.,.10);add(fx,braam(33,.9),s+.05,.34);add(fx,boom(1.7),s+.72,1.4);jetfly(s+1.35,s+2.7,.30);add(fx,whoosh(.4),s+1.7,.5);ding(s+2.43,.16);add(fx,levelup(),s+2.46,.18);cheer(s+2.4,s+3.1,.34);quack(s+2.8,.08)
s=S['g_din'];add(fx,bell(82,1.2),s+.1,.2);add(fx,sparkle(),s+1.0,.08);add(fx,riser(.5),s+1.45,.26);add(fx,boom(1.8),s+2.0,1.5);add(fx,bell(1760,1.),s+2.05,.14);add(fx,sparkle(),s+2.1,.12)
s=S['g_four'];[add(fx,tick(900 if i%2 else 700),s+.1+.15*i,.20) for i in range(9)];[(add(fx,thud(),s+x,1.1),add(fx,boom(1.4),s+x,.9),add(fx,metal(.3,.4),s+x+.02,.10)) for x in(1.47,2.22,2.84)];[plop(s+x+.3,.6) for x in(1.47,2.22,2.84)]
s=S['g_full'];add(fx,thud(),s+.05,.8);add(fx,trombone(),s+.62,.13);add(fx,boom(1.6),s+.64,1.2);add(fx,boing(),s+.7,.12)
s=S['h_anth'];add(fx,bell(880,.7),s+.05,.18);crowdy(s,s+5.4,.18);[add(fx,bell(m(x),1.),s+1.1+.26*i,.10) for i,x in enumerate((60,64,67,72))];add(fx,pop(),s+2.50,.7);ding(s+2.53,.16);add(fx,boom(1.5),s+2.53,1.1);[add(fx,bell(m(x),1.),s+3.3+.26*i,.10) for i,x in enumerate((62,65,69,74))];add(fx,pop(),s+4.60,.7);ding(s+4.64,.16);add(fx,boom(1.7),s+4.64,1.4);cheer(s+4.6,s+5.4,.34)
s=S['h_mar'];cheer(s+.3,s+1.4,.26);[add(fx,bell(m(x),1.4),s+.6+.22*i,.12) for i,x in enumerate((72,76,79,84))];add(fx,thump(),s+1.55,1.1);add(fx,crickets(.35),s+1.62,.2)
s=S['i_queen'];add(fx,braam(44,.7),s+.03,.30);add(fx,riser(.5),s+.85,.24);add(fx,boom(1.7),s+1.32,1.4);add(fx,sparkle(),s+1.34,.16);cheer(s+1.3,s+2.1,.30)
s=S['i_veg'];add(fx,pop(),s+.3,.5);add(fx,pop(),s+.8,.5);add(fx,whoosh(.3),s+2.15,.5);add(fx,boom(1.7),s+2.21,1.3);add(fx,bonk(),s+2.45,.18);add(fx,levelup(),s+3.38,.16);cheer(s+3.35,s+3.85,.22)
s=S['j_44'];wind(s,s+4.1,.05);add(fx,bell(m(45),3.4),s+1.0,.16);add(fx,bell(m(52),3.),s+2.9,.10)
s=S['j_cas'];wind(s,s+3.2,.05);add(fx,bell(m(45),3.),s+.1,.14);add(fx,bell(m(48),3.),s+2.1,.09)
s=S['k_fl'];wind(s,s+1.3,.05);[add(fx,bell(m(x),2.4),s+.1+.35*i,.11) for i,x in enumerate((60,64,67))]
s=S['l_last'];add(fx,braam(33,.8),s+.05,.34);crowdy(s+.2,s+2.7,.24);add(fx,riser(.5),s+.75,.22);add(fx,boom(1.6),s+1.26,1.3);add(fx,thud(),s+1.27,.7);add(fx,boom(1.7),s+2.14,1.5);add(fx,thud(),s+2.15,.7);cheer(s+2.1,s+2.75,.30)
s=S['m_end'];crowdy(s+.1,s+3.1,.2);[add(fx,thump(),s+x,.9) for x in(.06,.80)];add(fx,riser(.5),s+.86,.2);add(fx,braam(33,.8),s+1.38,.32)
fx*=.55;mus*=.56
master(END-.2,[(2.96,3.08,0.13),(4.37,4.49,0.06),(6.49,6.61,0.06),(8.71,8.83,0.06),(15.34,15.46,0.06),(21.2,21.32,0.06),(23.09,23.21,0.06),(26.45,26.57,0.13),(27.74,27.86,0.06),(30.87,30.99,0.06),(32.85,32.97,0.13),(33.73,33.85,0.06),(37.35,37.47,0.06),(38.75,38.87,0.06),(44.18,44.3,0.06),(45.72,45.84,0.13),(46.14,46.26,0.06),(48.22,48.34,0.06),(50.42,50.54,0.13),(52.09,52.21,0.06),(56.18,56.3,0.06),(59.4,59.52,0.06),(60.74,60.86,0.06),(63.49,63.61,0.06)],comp=.18,duck=.6)
