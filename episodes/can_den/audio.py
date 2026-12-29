"""score + comedy sound design -> mix.wav"""
from gags import *
END=64.6;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((2.95,6.35,(33,34),.95),(6.45,10.35,(33,34),1.),(15.75,20.4,(33,36),.9),(20.5,22.25,(36,38),1.),(28.0,29.25,(33,36),1.),(29.35,37.5,(33,36),1.),(40.75,42.45,(36,38),1.),(47.95,50.95,(33,36),1.),(56.65,58.15,(36,38),1.),(60.9,END-.3,(33,34),.95)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0,2.9,(33,40,45),.55,600),(10.45,15.7,(41,48,53,57),.5,1200),(22.3,27.9,(38,45,50,57),.5,1200),(37.6,40.7,(33,40,45),.55,900),(42.5,44.1,(33,40),.5,400),(44.15,47.85,(41,48,53,57),.5,1300),(51.0,55.5,(41,48,53,57),.55,1300),(55.6,56.6,(45,52,57,60),.5,900),(58.2,60.85,(38,45,50,57),.5,1200)): bed(a,b,n,g,c)
bass_walk(10.45,15.6,st*4,(33,36,38,39,38,36),.2);bass_walk(22.3,27.9,st*4,(38,41,43,44,43,41),.22);bass_walk(44.15,47.8,st*4,(33,36,38,39,38,36),.2);bass_walk(51.0,55.5,st*4,(38,41,43,44,43,41),.2)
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
s=S['a_war'];wind(s,s+2.6,.20);[(add(fx,boom(1.6),s+x,1.0),add(fx,noise(.5,60,500),s+x,.4)) for x in(.02,1.07)];add(fx,riser(.9),s+1.8,.32);add(fx,braam(33,1.2),s+1.8,.35)
s=S['a_whis'];add(fx,thud(),s+.30,2.2);add(fx,boom(1.4),s+.30,1.);[add(fx,bell(m(n),1.),s+.34+.05*i,.13) for i,n in enumerate((76,81,88))];crowdy(s+.35,s+1.2,.2)
s=S['a_shots'];add(fx,crickets(1.2),s+.05,.07);[(add(fx,bell(1800+140*i,.35),s+1.62+.09*i,.13),add(fx,thump(),s+1.62+.09*i,.5)) for i in range(5)]
s=S['b_vs'];whis(s+.02,.35,.11);[add(fx,thump(),s+x,.9) for x in(.05,.72)];crowdy(s,s+1.4,.2)
s=S['b_pol'];[add(fx,pop(),s+x,.35) for x in(.15,.65)];[add(fx,boing(),s+x,.10) for x in(.3,.85,1.4,1.95)]
s=S['c_rock'];[add(fx,bell(m(n),1.6),s+.05+.07*i,.11) for i,n in enumerate((60,64,67,72,76))];wind(s,s+1.4,.12)
s=S['c_none'];wind(s,s+3.9,.17);[add(fx,bonk(),s+.15+.74*i,.30) for i in range(3)];add(fx,crickets(.8),s+2.0,.08);add(fx,trombone(),s+2.8,.14)
s=S['d_land'];add(fx,noise(1.8,120,900),s,.20);add(fx,noise(1.8,60,240),s,.30);stampede(s,s+1.8,.08);add(fx,braam(33,1.),s+.1,.28)
s=S['d_flag'];add(fx,whoosh(.25),s+.02,.4);add(fx,thud(),s+.28,2.);add(fx,boing(),s+.32,.13)
s=S['d_bot'];add(fx,thump(),s+.33,.9);add(fx,bell(2093,.6),s+.34,.16);add(fx,sparkle(),s+.4,.1)
s=S['d_flex'];add(fx,levelup(),s+.03,.17);add(fx,braam(33,.8),s+.05,.3)
s=S['e_no'];growl(s+.05,.9,.15);[add(fx,noise(.3,2000,8000),s+x,.13) for x in(.1,.5,.9,1.3)];add(fx,boom(1.3),s+.64,1.);add(fx,braam(33,1.),s+.64,.38)
s=S['e_min'];[add(fx,tick(500),s+.08+.16*i,.35) for i in range(5)];add(fx,braam(38,.8),s+.8,.24);wind(s,s+1.5,.1)
s=S['e_swap'];add(fx,whoosh(.4),s+.05,.5);add(fx,scratch(),s+.1,.22);add(fx,thud(),s+.40,1.8);add(fx,bell(2349,.6),s+.96,.16);add(fx,thump(),s+.95,.8)
s=S['e_note'];flip(s+.03,.5);add(fx,sparkle(),s+.3,.13);[add(fx,pluck(n),s+.7+.16*i,.10) for i,n in enumerate((60,64,67,72,67,64,60))]
s=S['e_dia'];add(fx,boom(1.2),s+.06,1.);add(fx,braam(33,1.),s+.06,.42)
s=S['f_swap'];[(add(fx,whoosh(.22),s+x,.4,.4*(-1)**i),add(fx,thud(),s+x+.2,1.3),add(fx,bell(1500+150*i,.4),s+x+.30,.10)) for i,x in enumerate((.0,1.18,2.55,3.32,3.95,4.35,4.70,5.02))];crowdy(s+3.,s+5.5,.12)
s=S['f_prank'];[add(fx,pluck(n),s+.12*i,.08) for i,n in enumerate((57,60,63,60,57,60,63,66,63,60,57,60,63,66,69,66,63,60))];add(fx,pop(),s+.55,.3);add(fx,boom(1.2),s+1.75,.9);crowdy(s+1.7,s+2.8,.2)
s=S['g_spicy'];wind(s,s+3.,.09);flip(s+.08,.4);[add(fx,noise(.35,1500,7000),s+1.1+.12*i,.14) for i in range(3)];add(fx,levelup(),s+1.8,.12)
s=S['g_ship'];horn(s+.05,.30);horn(s+.95,.34);add(fx,noise(1.8,80,700),s,.22);add(fx,boom(1.5),s+.88,1.1);add(fx,braam(33,1.2),s+.88,.40)
s=S['g_calm'];[add(fx,heart(),s+.05+.5*i,.9) for i in range(3)];add(fx,crickets(1.3),s+.1,.05)
s=S['g_talk'];[add(fx,bell(2600+90*i,.25),s+.2+.45*i,.07) for i in range(3)];[add(fx,pluck(n),s+.1+.2*i,.09) for i,n in enumerate((60,64,67,64,62,65,69,65))];add(fx,bell(m(79),.8),s+.8,.09)
s=S['h_cut'];flip(s+.08,.4);add(fx,riser(1.),s+1.05,.34);add(fx,whoosh(.35),s+1.8,.6);add(fx,boom(1.6),s+2.12,1.2);add(fx,snap(),s+2.12,.7);add(fx,noise(.9,100,1400),s+2.12,.35)
s=S['h_last'];crowdy(s,s+2.4,.26);add(fx,bell(2349,.8),s+.9,.14);add(fx,bell(2093,.8),s+1.0,.14);add(fx,sparkle(),s+.5,.09)
s=S['h_eu'];[add(fx,tick(),s+.1+.06*i,.3) for i in range(9)];add(fx,thud(),s+.42,1.2);add(fx,levelup(),s+1.52,.15);add(fx,thud(),s+2.27,1.5);add(fx,sparkle(),s+2.35,.12);crowdy(s+2.2,s+2.9,.16)
s=S['h_joke'];[(add(fx,thump(),s+.1+.175*i,.6),add(fx,tick(400),s+.1+.175*i,.25)) for i in range(8)];add(fx,pop(),s+.55,.3)
s=S['i_safe'];wind(s,s+1.,.07);[add(fx,bell(m(n),1.4),s+.12+.09*i,.08) for i,n in enumerate((64,67,71,76))]
s=S['i_aura'];add(fx,levelup(),s+.18,.18);add(fx,sparkle(),s+.3,.1);add(fx,bell(1760,.9),s+.92,.16)
s=S['j_big'];add(fx,scratch(),s+.1,.26);add(fx,boing(),s+.95,.16);add(fx,thump(),s+1.38,.9);add(fx,braam(38,.8),s+1.4,.25);add(fx,trombone(),s+1.9,.07)
s=S['j_end'];crowdy(s,s+3.7,.10);[add(fx,thump(),s+x,.8) for x in(.80,1.80,2.60)];add(fx,braam(33,1.),s+.85,.28);[add(fx,tick(),s+2.75+.2*i,.2) for i in range(4)]
fx*=.62;mus*=.66
master(END-.2,[(2.90,2.99,.08),(14.48,14.57,.08),(27.92,28.02,.06),(47.84,47.94,.06)],comp=.18,duck=.6)
