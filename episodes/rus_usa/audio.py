"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((0,2.6,(33,34),1.),(15.7,20.4,(33,36),.95),(22.7,25.0,(33,34),.9),(40.2,45.6,(38,36),.95),(46.4,53.4,(33,34),.95),(71.8,75.0,(33,36),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((2.7,15.6,(41,48,53,57),.5,1300),(20.45,22.7,(33,40,45),.55,800),(25.1,40.1,(38,45,50,57),.5,1200),(55.7,56.95,(33,40),.5,700),(57.0,66.0,(33,34,40),.55,420),(66.1,71.7,(41,48,53,57,60),.55,1300)): bed(a,b,n,g,c)
bass_walk(2.7,15.5,st*4,(38,41,43,44,43,41),.22);bass_walk(25.1,40.0,st*4,(33,36,38,39,38,36),.22)
T=53.6;d=.6
while T<55.6: add(mus,heart(),T,.9);T+=d;d=max(.34,d*.93)
T=59.9
while T<65.8: add(mus,heart(),T,.55);T+=1.1
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
s=S['a_face'];growl(s+.02,1.1,.30);add(fx,bonk(),s+.30,.45);add(fx,thud(),s+.30,1.8);add(fx,braam(33,1.),s+.25,.3)
s=S['a_map'];add(fx,whoosh(.6),s,.35);[flip(s+x,.5) for x in(.05,.18)]
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['c_neigh'];add(fx,slide(.7,400,1200),s+.2,.07);add(fx,bell(1318,.9),s+1.0,.18);[add(fx,pop(),s+x,.25) for x in(.35,.6)]
s=S['c_isl'];add(fx,noise(2.4,200,900),s,.12);add(fx,boing(),s+.35,.14);add(fx,pop(),s+.85,.3)
s=S['d_jets'];jetfly(s-.05,s+1.7,.55);add(fx,slide(1.4,1500,500),s+.3,.07);add(fx,bonk(),s+1.72,.5);add(fx,boom(1.),s+1.72,.9);add(fx,trombone(),s+2.2,.12)
s=S['d_fault'];[(growl(s+.02+.9*i,.40,.17,95),add(fx,beep(330,.10),s+.50+.9*i,.05,.4),add(fx,beep(300,.12),s+.66+.9*i,.05,.4)) for i in range(3)];add(fx,scratch(),s+.85,.28)
s=S['e_alaska'];add(fx,whoosh(.7),s+.35,.4);flip(s+.85,.8);flip(s+1.05,.8);add(fx,braam(33,1.),s+.05,.35)
s=S['e_cold'];wind(s,s+2.9,.34);[add(fx,tick(1900),s+.4+.06*i,.20) for i in range(30)];add(fx,metal(.3,.7),s+1.3,.08)
s=S['f_nato'];add(fx,scratch(),s+.02,.25);[flip(s+1.55+.11*i,.42,-.6+.2*i) for i in range(7)];add(fx,bell(880,.9),s+1.6,.18)
s=S['f_crowd'];stampede(s,s+1.2,.30);murmur(s,s+2.3,.28);add(fx,slide(.5,900,300),s+.3,.08);add(fx,boing(),s+1.3,.18)
s=S['g_bel'];add(fx,crickets(1.1),s+.15,.06);flip(s+1.42,.7)
s=S['g_nk'];flip(s+.25,.6);add(fx,snap(),s+1.0,.5);add(fx,thud(),s+1.02,1.2);[add(fx,beep(520,.1),s+2.0+.2*i,.08) for i in range(2)]
s=S['g_chn'];add(fx,slide(.3,1300,500),s+.9,.09);add(fx,bell(1568,.8),s+1.2,.2);[add(fx,kaching(),s+x,.15,p) for x,p in((1.7,-.4),(2.3,.4),(2.9,0))]
s=S['h_sold'];[add(fx,pop(),s+.55+.04*i,.18,-.5) for i in range(13)];[add(fx,pop(),s+2.2+.025*i,.14,.5) for i in range(33)]
s=S['h_money'];[add(fx,tick(2600),s+.05+.05*i,.28,.4) for i in range(17)];add(fx,kaching(),s+.90,.2)
s=S['i_car'];horn(s+.05,.20);jetfly(s+.1,s+1.7,.35);add(fx,thump(),s+.82,1.)
s=S['i_broken'];add(fx,leveldown(),s+.55,.14);[add(fx,metal(.12,.5),s+x,.10) for x in(.1,.9,1.8,2.5)];add(fx,trombone(),s+1.5,.14);k=q(.9);[add(fx,env(noise(.3,80,500),.02,.15),s+.2+.45*i,.35) for i in range(6)]
s=S['i_bruh'];add(fx,pipe(),s+.02,.14);growl(s+.1,.6,.12,60)
s=S['j_q'];add(fx,whoosh(.7),s+.5,.35);add(fx,beep(200,.35),s+1.72,.22);add(fx,thud(),s+1.72,1.8);add(fx,whoosh(.7),s+2.45,.35);add(fx,beep(180,.4),s+3.55,.22);add(fx,thud(),s+3.55,1.8)
s=S['j_big'];add(fx,braam(33,1.2),s+.05,.35);add(fx,thump(),s+.4,1.)
s=S['j_nap'];wind(s,s+1.5,.36);k=q(1.2);add(fx,env(np.sin(tau*np.cumsum(np.array([523,523,523,698,698,784])[(k/1.2*5.99).astype(int)])/sr)*.6+np.sign(np.sin(tau*np.cumsum(np.array([523,523,523,698,698,784])[(k/1.2*5.99).astype(int)])/sr))*.15,.03,.2),s+.05,.10)
s=S['k_guess'];[add(fx,tick(),s+.2+i*.25,.35) for i in range(8)];add(fx,pop(),s+.25,.3,-.5);add(fx,pop(),s+.43,.3,.5);swell(s+2.1,1.4,.35)
s=S['l_nobody'];add(fx,boom(1.2),s+.03,1.3);add(fx,pipe(),s+.10,.10)
s=S['l_nukes'];add(fx,boom(2.2),s+.02,.8);[add(fx,metal(.35,.6),s+.35+.07*i,.07,-.6+.15*i) for i in range(9)]
s=S['m_die'];add(fx,boom(2.4),s+.02,.5);[add(fx,bell(220,2.6),s+x,.10) for x in(1.75,4.35)];wind(s+3.5,s+6.2,.12)
s=S['n_doc'];[add(fx,snap(),s+x,.22) for x in(.35,.75,1.15,1.55)]
s=S['n_earth'];add(fx,sparkle(),s+.6,.06);add(fx,bell(523,2.),s+2.05,.12)
s=S['o_end'];ding(s+.02,.30);cheer(s,s+3.1,.13);[add(fx,pop(),s+x,.3) for x in(.12,.5)];[add(fx,tick(),s+1.9+i*.2,.22) for i in range(6)]
fx*=.72;mus*=.78
master(75.0,[(53.4,53.55,.10),(55.55,55.72,.03),(56.9,57.02,.05),(65.9,66.1,.05)])
