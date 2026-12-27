"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/112/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.35*(-1)**i);T+=r;i+=1
def stampede(a,b,g=.5):
    T=a
    while T<b: add(fx,fl(nz(.10),420)*np.exp(-q(.10)*42),T,g*rng.uniform(.5,1),rng.uniform(-.7,.7));T+=rng.uniform(.03,.075)
def drum(f=62,d=.38): k=q(d);return np.sin(tau*np.cumsum(f*(1+.35*np.exp(-k*22)))/sr)*np.exp(-k*9)     # the emu's booming call
def emu(at,n=3,g=.5,r=.16): [add(fx,drum(66+4*(i%2)),at+i*r,g) for i in range(n)]
def squawk(f=520,d=.22): k=q(d);return np.tanh(2*np.sin(tau*np.cumsum(f*(1+.35*np.sin(np.pi*k/d)+.05*np.sin(tau*47*k)))/sr))*np.sin(np.pi*k/d)**.6
munch=lambda:noise(.07,1400,6500)*np.exp(-q(.07)*45)
def engine(a,b,f=34,g=.16): k=q(b-a);p=np.cumsum(f*(1+.10*np.sin(tau*3.1*k)))/sr;add(fx,env(fl(np.sign(np.sin(tau*p))+.6*np.sign(np.sin(tau*2.02*p)),650)*(.8+.2*np.sin(tau*17*k)),.08,.12),a,g)
def slide_gtr(at,n=57,g=.3):
    k=q(.9);f=m(n)*(1+.12*np.minimum(1,k/.25)-.12);add(mus,np.tanh(1.8*sum(np.sin(tau*h*np.cumsum(f*(1+.006*np.sin(tau*5.5*k)))/sr)/h for h in(1,2,3,4,5)))*np.exp(-k*2.6)*np.minimum(1,k*60),at,g*.5)
def didge(a,b,g=.20): k=q(b-a);add(mus,env(fl(np.sign(np.sin(tau*65*k)),260+0*0)*(.6+.4*np.sin(tau*3.7*k)),.08,.2),a,g)
# ---- music
for a,b,r,g in((0,1.64,(33,33),1.),(6.04,8.45,(38,34),.95),(17.85,22.9,(33,36),.95),(39.83,41.2,(33,),1.),(43.5,45.8,(38,33),.95),(47.75,53.4,(33,34),.9),(63.2,64.7,(38,),.95),(78.86,83.4,(41,38),1.)): phonk(a,b,st,r,g)
for a,b,n in((10.84,15.8,(38,41,43,44,43,41)),(26.74,30.9,(33,36,38,39,38,36)),(64.8,69.5,(41,45,48,50,48,45))): bass_walk(a,b,st*4,n)
for a,b,n,g,c in((1.76,2.72,(33,40,45),.5,900),(2.78,5.9,(38,45,50),.45,900),(23.07,26.5,(33,40,45),.45,800),(31.0,33.1,(33,34,40),.55,700),(35.8,38.0,(33,34,40),.45,600),(45.98,47.7,(33,34,41),.45,700),(55.3,57.3,(38,45,50,53),.6,1100),(57.45,60.5,(41,48,53),.45,1000),(60.7,63.1,(41,48,53,57),.6,1500),(69.7,73.9,(33,40,45),.55,900),(74.06,78.7,(41,48,53,57),.5,1300)): bed(a,b,n,g,c)
groove(23.1,26.4,st,(38,34),'bksta',.9);groove(74.1,78.6,st,(41,38),'bksa',.8);groove(60.7,63.0,st,(41,),'bksa',.8)
for at,n in((2.85,57),(4.50,62),(11.0,57),(14.55,60),(23.1,57),(26.8,57),(35.8,55),(45.0,57),(55.35,60),(56.3,57),(74.1,62)): slide_gtr(at,n)
didge(2.76,6.0);didge(10.9,13.0);didge(47.8,52.3)
T=31.0
while T<33.1: add(mus,heart(),T,.8);T+=.55 if T<32 else .36
cutfx()
# ---- gags
s=0;stampede(0,1.70,.85);add(fx,thump(),.03,.8);[add(fx,squawk(f),x,.13,p) for f,x,p in((520,.15,-.5),(640,.55,.5),(470,.95,0))]
s=S['a_lost'];add(fx,boom(1.6),s+.10,.9);add(fx,thump(),s+.10,.9)
s=S['b_globe'];add(fx,whoosh(.9),s,.35);add(fx,pop(),s+.58,.3);add(fx,bell(1046,1.),s+.72,.16);add(fx,boing(),s+.97,.28)
s=S['b_emu'];add(fx,slide(.3,500,900),s+.33,.09);add(fx,thump(),s+.72,.9);emu(s+.80,4,.8)
s=S['b_tall'];add(fx,slide(.35,400,1500),s+.05,.10);add(fx,bell(1568,.8),s+.42,.14)
s=S['b_fast'];stampede(s,s+1.5,.5);foot(s,s+1.5,.115,.9);wind(s,s+1.5,.5);add(fx,noise(.3,900,3500)*np.sin(np.pi*q(.3)/.3)**2,s+.45,.4)
s=S['b_zero'];add(fx,crickets(1.7),s+.55,.11);[add(fx,beep(880,.05),s+.6+i*.25,.07) for i in range(6)];add(fx,bonk(),s+1.75,.28)
s=S['c_walk'];stampede(s,s+2.25,.55);emu(s+.2,5,.5,.21);swell(S['c_eat'],1.,.2)
s=S['c_eat'];[add(fx,munch(),s+.05+i*.085,.42,.6*np.sin(i*2.1)) for i in range(15)];[add(fx,pop(),s+.15+i*.22,.2) for i in range(3)]
s=S['d_farm'];[add(fx,bell(f,.18),s+i*.05,.13) for i,f in enumerate((1318,1661)*4)]
s=S['d_less'];add(fx,whoosh(.3),s+.80,.25);add(fx,metal(1.6,.2),s+1.05,.18);add(fx,thump(),s+1.05,.9)
s=S['e_mere'];[add(fx,snap(),s+x,g) for x,g in((.10,.3),(.18,.3),(.26,.55),(.46,.3),(.54,.3),(.62,.5))];add(fx,thud(),s+.26,1.0)
s=S['e_guns'];[add(fx,metal(.7,.25),s+x,.25) for x in(.05,.38)];[add(fx,click(),s+x,.9) for x in(.12,.45,.60)]
s=S['e_bull'];[add(fx,metal(rng.uniform(2.2,3.4),.10),s+.25+i*.022,.11,rng.uniform(-.6,.6)) for i in range(40)];add(fx,bonk(),s+.14,.2)
s=S['e_bro'];add(fx,scratch(),s+.02,.45);add(fx,crickets(.9),s+.5,.09);add(fx,pop(),s+.82,.25)
s=S['f_aim'];add(fx,thud(),s+.05,1.);[add(fx,click(),s+x,.9) for x in(.55,.66)];swell(S['f_split'],.8,.22)
s=S['f_split'];[add(fx,pop(),s+.42+i*.05,.28,.6*np.sin(i*2)) for i in range(7)];stampede(s+.4,s+1.9,.75);[add(fx,squawk(f),s+x,.10,p) for f,x,p in((560,.5,-.6),(690,.75,.6),(500,1.1,-.2))];add(fx,trombone(),s+1.0,.10)
s=S['g_plan'];[add(fx,noise(.07,2500,7000)*np.sin(np.pi*q(.07)/.07),s+.2+i*.15,.30) for i in range(12)]
s=S['g_dam'];stampede(s,s+2.,.40);[add(fx,pop(),s+.13,.25)];emu(s+.7,4,.4,.3)
s=S['g_wait'];[add(fx,tick(),s+i*.27,.16) for i in range(8)];[add(fx,bell(1900,.12),s+x,.05) for x in(.6,1.25)];swell(s+2.05,1.6,.30)
s=S['g_jam'];add(fx,click(),s+.34,1.);add(fx,boing(),s+.38,.50);[add(fx,bonk(),s+x,.20*.7**i) for i,x in enumerate((1.0,1.16,1.27,1.35))]
s=S['h_gone'];wind(s,s+.95,.5);add(fx,pop(),s+.12,.25);add(fx,slide(.5,900,350),s+.35,.09)
s=S['h_guess'];add(fx,trombone(),s+.95,.16);[add(fx,pop(),s+x,.35,p) for x,p in((.70,-.5),(.82,.5))];add(fx,crickets(.6),s+1.7,.08)
s=S['i_idea'];add(fx,pop(),s+.35,.2);add(fx,bell(2093,1.2),s+.80,.32);add(fx,sparkle(),s+.84,.13)
s=S['i_truck'];add(fx,slide(.3,1200,400),s+.02,.12);add(fx,thump(),s+.33,1.1);add(fx,metal(.5,.5),s+.34,.3);[add(fx,boing(),s+.55,.18)];engine(s+.7,s+1.5,28)
s=S['i_race'];engine(s,S['j_bino'],38,.17);foot(s,s+2.2,.125,1.);add(fx,noise(.4,700,3000)*np.sin(np.pi*q(.4)/.4)**2,s+1.0,.45,.3);[add(fx,squawk(620,.14),s+x,.13) for x in(1.15,1.33)]
s=S['i_shake'];[add(fx,metal(rng.uniform(.5,1.1),.12),s+i*.105,.13,rng.uniform(-.5,.5)) for i in range(22)];[add(fx,boing(),s+x,.13) for x in(.2,.9,1.6)];add(fx,bonk(),s+.96,.35)
s=S['j_bino'];add(fx,thump(),s+1.0,.9);add(fx,slide(.3,500,1100),s+.85,.08)
s=S['j_leader'];swell(s+.8,.8,.22);add(fx,braam(33,1.5),s+.80,.38);emu(s+1.45,5,.75,.2);[add(fx,munch(),s+3.3+i*.09,.34,.6*np.sin(i*2)) for i in range(13)];add(fx,pop(),s+3.36,.25)
s=S['k_tac'];[add(fx,noise(.05,900,3500)*np.exp(-q(.05)*60),s+.05+i*.13,.35) for i in range(7)];emu(s+.15,4,.4,.2)
s=S['k_truck'];add(fx,noise(.95,2200,8000)*np.exp(-q(.95)*1.5),s,.14);add(fx,metal(.45,.5),s+.02,.3);add(fx,leveldown(),s+.42,.25)
s=S['k_bruh'];add(fx,thump(),s+.02,1.1)
s=S['l_home'];engine(s,s+2.,24,.09);add(fx,trombone(),s+.9,.10);emu(s+1.3,3,.4,.2)
s=S['m_parl'];[add(fx,bonk(),s+x,.22) for x in(.02,.2)];add(fx,env(noise(3.1,250,900)*(.6+.4*np.sin(tau*3.3*q(3.1))),.1,.3),s,.10);add(fx,bell(1318,1.),s+1.97,.16);[add(fx,tick(),s+2.65+i*.15,.12) for i in range(4)]
s=S['m_medal'];add(fx,levelup(),s+.88,.30);add(fx,sparkle(),s+1.05,.12);k=q(1.9);add(fx,env(noise(1.9,500,3200)*(.6+.4*np.sin(tau*2.2*k)),.25,.5),s+.75,.13);[add(fx,noise(.03,900,3500)*np.exp(-q(.03)*90),s+.8+i*.028,.20*rng.uniform(.4,1),rng.uniform(-.8,.8)) for i in range(60)];[add(fx,pop(),s+.55+i*.08,.18,p) for i,p in enumerate((-.6,.6,-.3))]
s=S['n_second'];[add(fx,cloth(.12),s+.05+i*.31,.40) for i in range(5)];[add(fx,bell(784,.5),s+x,.20) for x in(.20,.36)]
s=S['n_score'];[add(fx,tick(2200+40*i),s+1.85+i*.042,.13) for i in range(32)];add(fx,bell(1318,1.),s+3.20,.24);add(fx,bonk(),s+3.56,.3);add(fx,trombone(),s+3.9,.13)
s=S['o_tank'];engine(s,s+4.3,22,.13);[(add(fx,pop(),s+.05+i*.114*1,.10,-.5)) for i in range(20)];[add(fx,bonk(),s+.45+i*.23,.07) for i in range(8)];add(fx,thump(),s+2.45,1.0);add(fx,sparkle(),s+3.4,.08)
s=S['p_today'];[add(fx,munch(),s+.6+i*.2,.2,.5*np.sin(i)) for i in range(8)];emu(s+1.3,4,.4,.24);add(fx,pop(),s+.1,.25)
s=S['p_arms'];add(fx,bell(1046,1.4),s+.02,.2);add(fx,bell(1568,1.4),s+.14,.16);add(fx,sparkle(),s+.8,.08);add(fx,boing(),s+1.22,.2)
s=S['q_end'];[add(fx,bell(784,1.),s+x,.22) for x in(.02,.14)];add(fx,pop(),s+.76,.35,-.4);add(fx,pop(),s+1.14,.35,.4);emu(s+1.35,3,.6);foot(s,s+3.2,.285,.5);add(fx,boom(1.4),s+3.35,.6);add(fx,squawk(560,.25),s+3.40,.16)
fx*=.80;mus*=.85
master(83.7,[(1.62,1.76,.1),(9.4,10.78,.45),(21.5,22.2,.2),(32.85,33.22,.10),(34.55,34.80,.15),(38.0,38.08,.1),(53.38,53.5,.2),(54.25,54.43,.06),(55.0,55.3,.4),(60.4,60.7,.2)])
