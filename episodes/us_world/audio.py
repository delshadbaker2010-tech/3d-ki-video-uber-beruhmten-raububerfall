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
for a,b,r,g in((0,1.8,(33,33),1.),(2.4,3.4,(33,34),.9),(6.35,11.9,(38,36),.95),(20.25,25.2,(33,36),.9),(31.15,36.0,(33,38),1.),(42.2,45.4,(33,34),.85),(49.75,53.5,(33,34),.95),(70.1,73.3,(33,36),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((3.5,6.3,(41,48,53,57),.5,1300),(12.,20.2,(38,45,50,57),.5,1200),(36.1,42.1,(41,48,53,57),.5,1300),(53.6,57.4,(33,40,45),.45,800),(64.95,67.1,(41,48,53,57),.5,1300),(67.2,70.0,(33,34,40),.6,500)): bed(a,b,n,g,c)
bass_walk(25.35,29.9,st*4,(33,36,38,39,38,36));bass_walk(36.1,42.0,st*4,(38,41,43,44,43,41),.22);bass_walk(47.95,49.6,st*4,(33,36,38,39))
T=60.3;d=.6
while T<62.2: add(mus,heart(),T,.9);T+=d;d=max(.34,d*.93)
cutfx()
# ---- sound
s=S['a_usa'];ding(s+.0,.30);cheer(s,s+1.8,.16);[add(fx,snap(),s+x,.5) for x in(.22,.46)];add(fx,thump(),s+.02,.8)
s=S['a_world'];add(fx,thump(),s+.12,1.2)
s=S['a_nonuke'];add(fx,scratch(),s+.02,.35);add(fx,bonk(),s+.14,.45);add(fx,thud(),s+.14,1.4)
s=S['a_who'];add(fx,braam(33,1.),s+.1,.35);add(fx,thud(),s+.1,1.2)
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['c_charge'];ding(s+.02,.34);stampede(s+.1,s+1.5,.6);murmur(s,s+1.5,.35)
s=S['c_count'];[add(fx,pop(),s+.03+.04*i,.16,rng.uniform(-.6,.2)) for i in range(24)];add(fx,slide(.3,300,900),s+1.0,.07);add(fx,boing(),s+1.27,.22,.5)
s=S['c_easy'];add(fx,slide(.3,1300,500),s+.05,.09);add(fx,bell(1568,.8),s+.36,.22);add(fx,sparkle(),s+.42,.10)
s=S['d_boat'];add(fx,scratch(),s+.03,.35);wind(s,s+1.5,.22);add(fx,noise(1.45,200,900),s,.14);[add(fx,bubl,s+x,.2) for x in(.5,1.0) for bubl in(pop(),)]
s=S['d_globe'];add(fx,whoosh(1.2),s+.1,.35);[add(fx,thud(),s+x,.9) for x in(.04,.80)]
s=S['e_carrier'];horn(s+.05,.20);jetfly(s+.1,s+1.7,.35);add(fx,noise(2.2,200,900),s,.10);add(fx,thump(),s+.82,1.)
s=S['e_half'];[add(fx,tick(),s+(.05*i if i<11 else .8+.05*(i-11)),.45,-.5 if i<11 else .5) for i in range(21)];add(fx,kaching(),s+1.35,.14)
s=S['f_saw'];[add(fx,thud(),s+.40+.16*i,1.1,-.4) for i in range(3)];add(fx,slide(.35,300,900),s+.85,.10);add(fx,boing(),s+1.15,.25);[add(fx,pop(),s+1.2+.03*i,.10,.5) for i in range(9)]
s=S['f_granny'];[add(fx,metal(.06,.5),s+.1+x,.05) for x in(0,.6)];add(fx,slide(.25,1400,500),s+.45,.09);add(fx,thump(),s+.72,1.1);add(fx,bell(1318,.8),s+.72,.2)
s=S['g_map'];add(fx,scratch(),s+.02,.38);[(add(fx,bonk(),s+x,.35,p),add(fx,thud(),s+x,1.)) for x,p in((.74,-.3),(1.34,.3))];murmur(s+1.4,s+2.9,.10)
s=S['g_walk'];add(fx,creak_,s+.02,.12) if (creak_:=env(np.sin(tau*np.cumsum(620+240*np.sin(tau*2.4*q(.4)))/sr),.03,.1)) is not None else 0;foot(s+.05,s+1.6,.16,.6);k=q(1.6);add(fx,env(np.sin(tau*np.cumsum(np.array([880,988,1175,988,1319,1175,988,880])[(k/1.6*7.99).astype(int)]*(1+.01*np.sin(tau*6*k)))/sr),.03,.1),s+.03,.07)  # whistling
s=S['g_awk'];add(fx,crickets(1.1),s+.02,.09)
s=S['h_map'];ding(s+.02,.34);[add(fx,slide(.4,500,1500),s+.35+.10*i,.045,rng.uniform(-.6,.6)) for i in range(9)];[add(fx,thud(),s+.78+.10*i,.45) for i in range(9)]
s=S['h_jets'];jetfly(s-.1,s+1.7,.75)
s=S['h_easy'];cheer(s,s+1.35,.28);add(fx,levelup(),s+.1,.14)
s=S['i_plant'];add(fx,metal(.3,.6),s+.28,.16);add(fx,thud(),s+.28,1.5);add(fx,sparkle(),s+.35,.10)
s=S['i_wait'];[add(fx,tick(),s+.06*i,.35) for i in range(14)];add(fx,leveldown(),s+.4,.12)
s=S['i_rule'];add(fx,noise(1.2,1500,6000)*np.minimum(1,q(1.2)*3)*np.exp(-q(1.2)*2),s,.06);[add(fx,pop(),s+1.35+.028*i,.22,rng.uniform(-.7,.7)) for i in range(20)];add(fx,thud(),s+2.36,1.)
s=S['j_army'];T=s
while T<s+3.1: stampede(T,T+.05,1.2);add(fx,thud(),T,.7);T+=.42
add(fx,braam(33,1.4),s+.95,.35)
s=S['j_bars'];add(fx,slide(1.15,1900,250),s+.02,.13);add(fx,thud(),s+1.15,1.6);add(fx,boing(),s+1.35,.22,.5)
s=S['j_math'];add(fx,trombone(),s+.15,.17);add(fx,crickets(.9),s+.9,.04)
s=S['k_boss'];add(fx,boom(1.6),s+.02,1.3);add(fx,braam(33,1.5),s+.3,.45);add(fx,slide(.7,200,900),s+.1,.08)
s=S['k_shut'];slam(s+.90,1.);slam(s+1.72,1.)
s=S['k_phone'];add(fx,beep(240,.18),s+.05,.16);add(fx,beep(200,.25),s+.28,.16)
s=S['k_cup'];add(fx,env(np.sin(tau*np.cumsum(260+420*(q(1.3)/1.3)**2+30*np.sin(tau*17*q(1.3)))/sr)*(np.sin(tau*17*q(1.3))>0),.05,.05),s+.75,.10);add(fx,thump(),s+2.36,1.3)
s=S['l_day3'];[sob(s+x,.10) for x in(.1,.75,1.4,2.0)];add(fx,trombone(),s+.7,.10)
s=S['m_guess'];[add(fx,tick(),s+.2+i*.25,.35) for i in range(8)];add(fx,pop(),s+.25,.3,-.5);add(fx,pop(),s+.43,.3,.5);swell(s+1.95,1.4,.35)
s=S['n_nobody'];add(fx,boom(1.8),s+.05,1.4);add(fx,pipe(),s+.10,.10);[add(fx,bell(m(96+x),.4),s+.6+i*.2,.05,.5*(-1)**i) for i,x in enumerate((0,4,7,4,0,4,7,4))]
s=S['n_hold'];add(fx,slide(.8,300,700),s+.05,.09);add(fx,thud(),s+1.15,1.9);add(fx,noise(.6,150,900)*np.exp(-q(.6)*6),s+1.15,.4)
s=S['o_dark'];add(fx,boom(2.6),s+.25,1.0);wind(s,s+2.8,.14)
s=S['p_end'];ding(s+.02,.30);cheer(s,s+3.2,.13);[add(fx,pop(),s+x,.3) for x in(.12,.5)];[add(fx,tick(),s+1.9+i*.2,.22) for i in range(6)]
fx*=.72;mus*=.78
master(73.3,[(11.85,11.97,.08),(29.85,31.1,.25),(62.1,62.33,.03),(66.95,67.2,.05)])
