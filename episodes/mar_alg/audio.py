"""score + comedy sound design -> mix.wav"""
from gags import *
END=63.75;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0.05,3.3,(33,36),1.),(4.45,5.75,(33,34),1.),(5.9,9.3,(33,34),1.),(18.7,23.4,(33,36),1.),(25.8,31.2,(36,38),1.),(33.0,34.9,(36,38),1.),(35.1,39.2,(36,38),1.),(47.95,53.3,(33,34),1.),(59.4,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((9.4,12.3,(33,40,45),.55,900),(12.45,14.7,(38,45,50,57),.5,900),(14.8,18.6,(41,48,53,57),.55,1400),(23.5,25.7,(33,40,45),.55,900),(31.35,32.9,(41,48,53,57),.5,1200),(39.4,42.0,(41,48,53,57),.5,1300),(42.15,47.85,(38,45,50,57),.55,1300),(53.55,59.2,(33,40,45),.42,480)): bed(a,b,n,g,c)
bass_walk(14.8,18.6,st*4,(38,41,43,44,43,41),.22);bass_walk(39.4,42.0,st*4,(33,36,38,39,38,36),.2)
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
s=S['a_shirt'];crowdy(s,s+3.3,.34);[add(fx,creak() if 0 else boing(),s+x,.10) for x in(.3,1.2,2.1)];growl(s+.1,.8,.12);add(fx,riser(.9),s+2.4,.3);add(fx,beep(2200,.45),s+3.28,.16);add(fx,thud(),s+3.44,2.2);add(fx,scratch(),s+3.44,.3);add(fx,crickets(.6),s+3.9,.06);add(fx,boom(1.2),s+4.5,1.);crowdy(s+4.5,s+5.8,.3)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.15,.95)];growl(s+.2,.6,.10);add(fx,riser(1.0),s+1.6,.28);add(fx,braam(33,.9),s+2.78,.4);crowdy(s,s+3.5,.22)
s=S['b_beef'];k=q(2.8);add(fx,noise(2.8,2500,9000)*(.5+.5*np.sin(tau*3*k)),s,.09);growl(s+1.5,1.2,.16);add(fx,thud(),s+1.64,1.4)
s=S['c_gate'];wind(s,s+2.3,.18);[add(fx,snap(),s+x,.3) for x in(.05,.22)];add(fx,thud(),s+.5,1.3);[add(fx,tick(900+60*i),s+1.58+.13*i,.26) for i in range(7)];add(fx,boom(1.),s+2.36,.5)
s=S['c_born'];[add(fx,bell(m(n),.8),s+.1+.22*i,.10) for i,n in enumerate((79,76,72,76,79,79,79))];add(fx,pop(),s+.55,.4);add(fx,boing(),s+1.2,.2)
s=S['c_silent'];add(fx,crickets(1.4),s+.1,.12);[add(fx,pop(),s+x,.3) for x in(.15,.35)];add(fx,thump(),s+1.18,.8)
s=S['d_tank'];k=q(5.6);add(fx,noise(5.6,40,240)*(.7+.3*np.sin(tau*9*k)),s,.5);add(fx,bell(880,.7),s+.05,.2);add(fx,boom(1.2),s+1.5,1.);add(fx,boom(1.),s+3.7,.7);add(fx,scratch(),s+4.86,.26);add(fx,trombone(),s+4.95,.10)
s=S['e_su'];add(fx,bell(880,.7),s+.05,.2);jetfly(s,s+2.4,.40);add(fx,boom(1.3),s+2.6,1.);jetfly(s+2.5,s+4.4,.40);add(fx,sparkle(),s+3.5,.12);add(fx,levelup(),s+5.08,.15)
s=S['e_f16'];[add(fx,thump(),s+x,.6) for x in(.7,.95,1.2)];add(fx,riser(.7),s+.8,.25);jetfly(s+1.45,s+2.9,.38);add(fx,pop(),s+1.6,.5);crowdy(s+1.6,s+3.,.24);add(fx,levelup(),s+3.06,.14)
s=S['f_money'];add(fx,bell(880,.7),s+.05,.2);[add(fx,bell(1700+37*(i%9),.3),s+1.55+.075*i,.07,rng.uniform(-.5,.5)) for i in range(32)];add(fx,boom(1.2),s+2.55,1.)
s=S['f_cook'];[add(fx,pop(),s+.05+.09*i,.14,rng.uniform(-.5,.5)) for i in range(15)];add(fx,scratch(),s+1.45,.32);add(fx,thud(),s+1.62,1.6);add(fx,snap(),s+1.7,.35)
s=S['g_map'];wind(s,s+2.9,.30);[add(fx,bell(m(n),1.4),s+.62+.10*i,.11) for i,n in enumerate((60,67,72))];add(fx,whoosh(.6),s+1.35,.45);add(fx,boom(1.5),s+2.08,1.1)
s=S['g_sand'];wind(s,s+2.8,.42);k=q(2.7);add(fx,noise(2.7,50,300)*(.6+.4*np.sin(tau*(9*k-1.3*k*k))),s,.5);add(fx,bonk(),s+.1,.3);add(fx,trombone(),s+1.75,.10)
s=S['h_squad'];crowdy(s+1.,s+4.,.2);[(add(fx,whoosh(.16),s+x-.16,.4),add(fx,thud(),s+x,2.2)) for x in(1.76,2.28,4.50)];growl(s+4.5,.6,.14);add(fx,pop(),s+3.5,.5);add(fx,scratch(),s+4.82,.28);add(fx,crickets(.6),s+5.,.08)
s=S['j_quiet'];wind(s,s+5.5,.10);add(fx,crickets(4.),s+.4,.025);add(fx,bell(m(57),2.4),s+.7,.12);add(fx,bell(m(52),2.6),s+5.1,.12)
s=S['m_end'];crowdy(s+.3,s+4.2,.14);[add(fx,thump(),s+x,.9) for x in(.72,1.92,2.62)];add(fx,bell(880,.7),s+1.36,.2);crowdy(s+1.9,s+3.1,.24);add(fx,riser(.6),s+2.5,.2);add(fx,braam(33,1.),s+3.12,.32)
fx*=.62;mus*=.66
master(END-.2,[(3.33,3.42,.05),(40.80,40.95,.05),(43.98,44.12,.05),(49.46,49.58,.05),(53.42,53.52,.06)],comp=.18,duck=.6)
