"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/104/4;C=[c[0] for c in CUTS]
def after(n): return [x for x in C if x>S[n]+.01][0]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
boom=lambda d=1.8:fl(nz(d),420)*np.exp(-q(d)*2.)
def klaxon(a,b,g=.10):
    T=a
    while T<b-.05: d=min(.62,b-T);k=q(d);f=290+150*np.minimum(1,k/.45);add(fx,env(np.tanh(2*np.sin(tau*np.cumsum(f)/sr)),.02,.06),T,g);T+=.72
def ring(at,g=.16,d=.5): k=q(d);add(fx,env((np.sin(tau*1300*k)+np.sin(tau*1720*k))*(np.sin(tau*22*k)>0),.01,.05),at,g)
def tick(a,b,r=.5,g=.5):
    T=a
    while T<b: add(fx,click(),T,g);T+=r
def rockets(a,b,g=.35): add(fx,env(noise(b-a,90,900)*(.8+.2*np.sin(tau*13*q(b-a))),.12,.2),a,g)
def comp(at,seq,g=.10): [add(fx,beep(f,.07),at+i*.08,g) for i,f in enumerate(seq)]
# ---- music
for a,b,r,g in((0,3.40,(33,33),1.),(11.6,15.2,(38,34),.95),(43.7,46.9,(33,36),.9),(58.2,60.9,(41,38),1.),(63.8,65.85,(41,),1.)): phonk(a,b,st,r,g)
for a,b,n in((3.5,11.5,(38,41,43,44,43,41)),(39.2,43.6,(33,36,38,39)),(61.1,63.7,(38,41,45,48)),(66.7,69.9,(38,36,34,33))): bass_walk(a,b,st*2,n)
for a,b,n,g,c in((15.25,22.9,(33,34,40),.55,700),(23.0,28.1,(33,40,41),.5,700),(28.25,39.0,(33,34,41),.55,750),(46.95,53.9,(38,45,50),.5,800),(54.1,58.0,(33,34,40),.5,450),(70.0,75.4,(45,52,57,60),.6,1300),(75.5,80.8,(38,45,50),.45,900)): bed(a,b,n,g,c)
groove(31.1,38.8,st,(33,34),'bks',.85)
T=16.4
while T<38.9: add(mus,heart(),T,.62);T+=.62 if T<28 else .46
T=47.0
while T<58.0: add(mus,heart(),T,.7);T+=.6 if T<54 else .85
cutfx()
# ---- effects
klaxon(0,3.45,.07);add(fx,slide(.42,1700,500),.0,.16);add(fx,thump(),.42,.9);add(fx,pop(),.44,.35);add(fx,sparkle(),.85,.12)
s=S['a_ignore'];comp(s+.05,(990,740)*7,.10);add(fx,cloth(.3),s+.25,.5)
s=S['b_bunker'];add(fx,bell(784,1.2),s+.48,.12);[add(fx,beep(2100,.05),s+.3+i*1.1,.04,.4) for i in range(3)]
s=S['b_desk'];add(fx,noise(.35,900,3000)*np.sin(np.pi*q(.35)/.35),s+.95,.16);comp(s+1.6,(620,780),.05)
s=S['b_screen'];[add(fx,beep(1250,.12),s+i*.8,.08) for i in range(3)]
s=S['b_war'];[add(fx,pop(),s+.78+.11*i,.22,.5*(-1)**i) for i in range(9)];add(fx,scratch(),s+2.62,.35)
tick(S['c_clock'],S['c_siren'],.25,.7);klaxon(S['c_siren'],S['c_missile'],.17);klaxon(S['c_what'],S['c_what']+.75,.06)
s=S['c_launch'];add(fx,thump(),s+.38,1.1);add(fx,braam(33,1.2),s+.38,.4)
s=S['c_missile'];rockets(s,S['c_what'],.45)
s=S['c_what'];add(fx,scratch(),s+.62,.45);add(fx,boing(),s+.80,.22)
s=S['d_report'];ring(s+.05,.14);ring(s+.55,.12,.3);[add(fx,bonk(),s+1.0+.13*i,.16+.02*i,.5*(i/4-1)) for i in range(9)];rockets(s+2.15,S['d_over'],.5)
s=S['d_over'];leveld=leveldown();add(fx,leveld,s+.5,.35);[add(fx,beep(f,.16),s+1.0+i*.17,.14) for i,f in enumerate((392,349,311,233))]
s=S['e_more'];[(add(fx,beep(880+90*i,.16),s+x,.24),add(fx,thud(),s+x,1.1)) for i,x in enumerate((.05,1.24,1.52,1.76,2.10))];add(fx,thump(),s+2.10,.9)
s=S['e_comp'];comp(s+.1,(660,880,1100,1320),.13);add(fx,levelup(),s+.50,.16)
klaxon(S['e_loud'],S['e_look'],.20);klaxon(S['e_look'],S['f_choice'],.06)
s=S['e_look'];[add(fx,cloth(.12),s+.15+i*.03,.4,.5*(-1)**i) for i in range(4)];add(fx,thud(),s+.32,1.2)
s=S['f_choice'];add(fx,cloth(.2),s+.9,.3);comp(s+1.25,(880,1175),.15);add(fx,boing(),s+2.38,.22);tick(s+2.7,s+3.95,.25,.5)
s=S['g_think'];add(fx,pop(),s+.56,.35);s=S['g_five'];[add(fx,metal(1.6,.18),s+.38+.31*i,.14) for i in range(5)]
s=S['g_sense'];add(fx,thud(),s+.05,1.3);add(fx,bonk(),s+.38,.3)
s=S['g_radar'];[add(fx,beep(1050,.22),s+.1+i*.62,.09) for i in range(4)];add(fx,crickets(.6),s+1.7,.05)
s=S['h_phone'];ring(s-.0,.10,.3);add(fx,thud(),s+.32,.9);add(fx,click(),s+.56,1.)
s=S['h_coin'];[add(fx,bell(2800,.6),s+x,.13) for x in(.05,1.75,3.45)];add(fx,noise(.7,3000,8000)*(np.sin(tau*17*q(.7))>0),s+.2,.03)
s=S['i_wait'];tick(s,S['i_then'],.25,.75);tick(S['i_then'],S['i_relief']-.3,.5,.35)
s=S['i_relief'];add(fx,env(noise(.7,500,2500),.1,.4),s+.35,.22);add(fx,sparkle(),s+.45,.13);add(fx,noise(1.0,700,4200)*(.5+.5*np.sin(tau*9*q(1.))),s+.45,.08)
s=S['i_world'];add(fx,levelup(),s+.1,.16);[add(fx,boing(),s+.2+i*.45,.09) for i in range(3)]
s=S['j_sat'];comp(s+.2,(1500,1200,1500),.07);s=S['j_sun'];add(fx,env(noise(.5,2500,9000),.02,.3),s+.05,.14);add(fx,bell(2093,1.),s+.66,.18)
s=S['j_ww3'];add(fx,boing(),s+.05,.18);add(fx,slide(.3,700,420),s+1.35,.10);add(fx,leveldown(),s+1.5,.22)
s=S['j_bruh'];add(fx,thump(),s+.10,.75)
s=S['k_medal'];add(fx,metal(.6,.4),s+.1,.12);k=q(.9);add(fx,env(np.tanh(np.sin(tau*(180+20*np.sin(tau*5*k))*k)),.1,.2),s+.4,.05);add(fx,trombone()[:int(1.0*sr)],s+.72,.10)
s=S['k_angry'];[add(fx,bonk(),s+.2+.3*i,.14,.4*(i-1)) for i in range(3)];[add(fx,env(fl(np.sign(np.sin(tau*(150+40*np.sin(tau*3*q(.22)+i))*q(.22))),900),.02,.05),s+.1+i*.29,.07,.5*(-1)**i) for i in range(6)]
s=S['k_paper'];add(fx,cloth(.45),s+.02,.5);add(fx,thud(),s+.45,1.4)
s=S['k_hero'];add(fx,sparkle(),s+.2,.09);add(fx,bell(1046,1.4),s+1.75,.09)
s=S['l_end'];comp(s+2.36,(880,1175),.15);add(fx,bonk(),s+2.70,.26);add(fx,pop(),s+3.16,.3)
master(END-.15,[(3.30,3.5,.2),(15.0,15.24,.2),(17.95,18.06,.1),(21.75,21.98,.12),(26.4,26.58,.15),(28.95,29.1,.3),(38.6,39.12,.4),(48.45,48.58,.3),(56.55,57.0,.25),(57.35,58.12,.06),(65.75,65.95,.05),(69.7,70.0,.3),(75.25,75.5,.3)])
