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
for a,b,r,g in((0,3.3,(33,36),1.),(22.4,24.4,(33,34),.9),(30.1,35.9,(38,36),.95),(42.9,48.0,(33,34),1.),(53.5,54.2,(33,33),.8),(77.7,80.7,(33,36),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((3.4,13.9,(41,48,53,57),.5,1300),(13.95,22.3,(33,40,45,48),.55,900),(24.5,30.0,(38,45,50,57),.5,1200),(36.1,42.8,(33,40,45),.5,900),(48.1,53.5,(33,40,45),.45,800),(56.6,61.0,(41,48,53,57),.5,1300),(61.2,67.2,(33,34,40),.55,420),(67.4,73.2,(41,48,53,57,60),.6,1900),(73.35,77.6,(33,34,39),.65,600)): bed(a,b,n,g,c)
bass_walk(3.4,13.8,st*4,(38,41,43,44,43,41),.22);bass_walk(24.5,30.0,st*4,(38,41,43,44,43,41),.22);bass_walk(67.4,73.2,st*4,(41,45,48,45,43,41),.2)
T=13.95
while T<22.3: add(mus,kick(),T,.5);T+=60/112
T=54.5;d=.6
while T<56.5: add(mus,heart(),T,.9);T+=d;d=max(.34,d*.93)
T=73.4
while T<77.5: add(mus,heart(),T,.7);T+=.8
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
s=S['a_hook'];add(fx,braam(33,1.2),s+.02,.35);add(fx,thump(),s+.35,1.1);add(fx,whoosh(.3),s+.2,.3)
s=S['a_zoom'];add(fx,thud(),s+.42,1.6);add(fx,slide(.7,900,250),s+.35,.10)
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['c_canada'];flip(s+1.45);add(fx,pop(),s+.9,.3);add(fx,boing(),s+2.55,.24)
s=S['c_green'];flip(s+.42);add(fx,boing(),s+.8,.18)
s=S['c_war'];ding(s+.05,.30);add(fx,braam(33,1.3),s+.9,.35)
s=S['d_nato'];flip(s+.40);flip(s+1.02);[flip(s+2.60+.12*i,.42,-.7+.2*i) for i in range(8)];add(fx,bell(880,.8),s+1.85,.16);add(fx,scratch(),s+2.2,.25)
s=S['d_red'];[add(fx,tick(),s+.1+.05*i,.35) for i in range(11)]
s=S['e_join'];flip(s+.20,.7,.5);flip(s+.68,.8,.3);[flip(s+1.35+.10*i,.42,-.6+.2*i) for i in range(7)];add(fx,braam(33,1.2),s+1.3,.3)
s=S['e_count'];stampede(s,s+1.9,.35);murmur(s,s+2.0,.30);add(fx,slide(.5,900,300),s+.3,.08)
s=S['f_money'];[add(fx,tick(2600),s+.03+.032*i,.28,-.4 if i<10 else .4) for i in range(20)];add(fx,kaching(),s+.88,.18)
s=S['f_bases'];[add(fx,pop(),s+.10+.035*i,.16,rng.uniform(-.6,.6)) for i in range(40)];add(fx,thud(),s+1.15,1.);add(fx,braam(33,.9),s+2.30,.35);[add(fx,beep(900,.08),s+2.4+.2*i,.12) for i in range(3)]
s=S['g_plan'];add(fx,levelup(),s+.05,.12)
s=S['g_neigh'];[(add(fx,whoosh(.4),s+x-.45,.3),flip(s+x,.6),add(fx,bell(f,.7),s+x+.03,.18)) for x,f in((1.02,1047),(1.62,1319),(2.07,1568))]
s=S['g_ice'];wind(s,s+2.6,.14);k=q(.6);baa=np.sign(np.sin(tau*np.cumsum(330+25*np.sin(tau*9*k))/sr));[add(fx,env(fl(baa,1500),.04,.15),s+x,.09,.4) for x in(.75,1.95)];add(fx,trombone(),s+1.2,.11)
s=S['h_eur'];wind(s,s+1.3,.12);add(fx,scratch(),s+1.3,.3);add(fx,boom(1.),s+1.44,1.);[add(fx,beep(620,.13),s+1.5+.25*i,.12) for i in range(2)]
s=S['h_ind'];cheer(s,s+2.4,.26);stampede(s+.2,s+2.3,.3);add(fx,thump(),s+.65,.9)
s=S['h_rus'];[add(fx,tick(),s+.45+.09*i,.42,-.6+.1*i) for i in range(16)];wind(s,s+2.1,.18);add(fx,bell(660,1.),s+.62,.14)
s=S['i_china'];flip(s+.30,.9);add(fx,whoosh(.6),s+.4,.3);add(fx,boom(1.6),s+1.27,1.3);add(fx,braam(33,1.4),s+1.3,.45);add(fx,slide(.5,200,900),s+1.4,.08)
s=S['i_troops'];T=s
while T<s+1.1: stampede(T,T+.05,1.2);add(fx,thud(),T,.8);T+=.26
s=S['i_fleet'];horn(s+.05,.24);add(fx,noise(1.8,200,900),s,.12)
s=S['k_army'];T=s
while T<s+3.0: stampede(T,T+.05,1.);add(fx,thud(),T,.6);T+=.42
s=S['k_bars'];add(fx,slide(1.15,1900,250),s+.02,.13);add(fx,thud(),s+1.15,1.6);add(fx,boing(),s+1.35,.22,.5)
s=S['k_bruh'];add(fx,scratch(),s+.0,.25);add(fx,bonk(),s+.16,.35)
s=S['m_guess'];[add(fx,tick(),s+.2+i*.25,.35) for i in range(8)];add(fx,pop(),s+.25,.3,-.5);add(fx,pop(),s+.43,.3,.5);swell(s+2.15,1.4,.35)
s=S['n_nobody'];add(fx,boom(1.8),s+.03,1.3);add(fx,pipe(),s+.10,.10);add(fx,trombone(),s+.8,.08)
s=S['n_ocean'];add(fx,noise(2.4,200,900),s,.13);[add(fx,thud(),s+x,.9) for x in(.04,.70)]
s=S['o_ww2'];add(fx,boom(2.4),s+.02,.6);[add(fx,bell(220,2.4),s+x,.10) for x in(1.2,2.7)]
s=S['o_nuke'];add(fx,boom(2.4),s+.05,1.);wind(s,s+1.8,.14)
s=S['p_one'];[add(fx,bell(m(72+x),.8),s+.35+.11*i,.09,-.5+.14*i) for i,x in enumerate((0,2,4,7,9,12,14,16))];add(fx,sparkle(),s+1.28,.14)
s=S['p_pass'];add(fx,whoosh(.3),s+.02,.3);add(fx,thud(),s+.32,1.4);add(fx,sparkle(),s+.4,.08)
s=S['p_free'];cheer(s,s+2.8,.26);add(fx,sparkle(),s+.05,.12);add(fx,pop(),s+.78,.3)
s=S['q_evil'];add(fx,boom(2.2),s+.02,.8);wind(s,s+2.7,.14);add(fx,braam(33,1.2),s+1.95,.4)
s=S['q_run'];foot(s+.02,s+1.65,.10,.6);add(fx,metal(.35,1.4),s+.56,.18);add(fx,thud(),s+.56,1.4)
s=S['r_end'];add(fx,whoosh(.3),s,.2);add(fx,pop(),s+.10,.3);add(fx,bell(1047,.7),s+.87,.18,-.5);add(fx,beep(240,.2),s+1.23,.14,.5);[add(fx,tick(),s+1.8+i*.2,.24) for i in range(7)]
fx*=.72;mus*=.78
master(80.8,[(56.42,56.6,.03),(61.0,61.16,.05),(73.12,73.32,.05)])
