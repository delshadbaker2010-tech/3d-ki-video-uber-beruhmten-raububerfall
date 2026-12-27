"""score + sound design -> mix.wav: comedy until the shots, then no gags"""
from gags import *
st=60/104/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
boom=lambda d=1.8:fl(nz(d),420)*np.exp(-q(d)*2.)
def tick(a,b,r=.5,g=.5):
    T=a
    while T<b: add(fx,click(),T,g);T+=r
def motor(a,b,g=.10): d=b-a;k=q(d);add(fx,env(fl(np.sign(np.sin(tau*46*k))*(np.sin(tau*11.5*k)>-.2),700),.05,.08),a,g)
def honk(at,g=.16):
    for x in(0,.17): k=q(.13);add(fx,env(np.tanh(2*np.sin(tau*330*k)+np.sin(tau*415*k)),.01,.03),at+x,g)
def crowd(a,b,g=.07): k=q(b-a);add(fx,env(noise(b-a,500,2600)*(.6+.4*np.sin(tau*2.3*k)*np.sin(tau*3.7*k)),.1,.12),a,g)
def ping(at,g=.16): add(fx,bell(1318,.3),at,g);add(fx,bell(1760,.45),at+.07,g)
# ---- music
for a,b,r,g in((0,3.40,(33,33),1.),(18.0,20.3,(38,),.95),(48.85,56.8,(33,36,31,34),.95)): phonk(a,b,st,r,g)
for a,b,n in((3.5,14.1,(41,45,48,45,43,41)),(21.9,29.1,(38,36,34,33,38,41)),(29.25,35.8,(33,36,38,39))): bass_walk(a,b,st*2,n)
for a,b,n,g,c in((14.2,17.9,(33,34,40),.5,700),(36.0,44.9,(33,34,40),.55,600),(45.9,48.6,(45,52,57),.5,900),(56.9,59.8,(33,40,41),.6,800),(59.9,61.9,(48,55,60),.45,1400),(62.0,66.95,(33,40,45),.6,700),(67.0,75.8,(38,45,53),.55,1000),(75.9,79.1,(45,52,60),.5,1000),(79.2,84.4,(38,45,50),.45,900)): bed(a,b,n,g,c)
T=36.1
while T<44.9: add(mus,heart(),T,.75);T+=.62 if T<41.5 else .85
cutfx()
# ---- the visit
motor(0,2.35,.16);add(fx,slide(.55,1500,700),.35,.12);add(fx,env(noise(.5,1800,4200)*np.sign(np.sin(tau*7*q(.5))+1.2),.02,.1),.45,.22);honk(1.02);add(fx,thump(),.95,.9);add(fx,crickets(.8),2.45,.05);add(fx,bonk(),2.68,.25)
s=S['b_city'];add(fx,bell(784,1.4),s+.34,.14);add(fx,bell(523,1.6),s+1.0,.08)
s=S['b_franz'];[add(fx,bell(f,.5),s+.1+i*.16,.09) for i,f in enumerate((523,523,659,784,1046))];[add(fx,thud(),s+.3+i*.38,.5) for i in range(9)];add(fx,sparkle(),s+2.2,.12)
s=S['b_car'];motor(s,S['b_news'],.12);crowd(s,S['b_news'],.10);honk(s+.5,.10)
s=S['b_news'];add(fx,cloth(.35),s+.02,.45);[add(fx,pop(),s+.56+.08*i,.18,.1*i-.4) for i in range(9)];add(fx,bonk(),s+1.26,.25);add(fx,thump(),13.44,.8)
s=S['c_six'];crowd(s,S['c_throw'],.06);[add(fx,pop(),s+.35+.16*i,.24,.3*(i-2.5)/2.5) for i in range(6)]
s=S['c_freeze'];[add(fx,bell(2400+300*i,.3),s+.38+.05*i,.09) for i in range(5)];add(fx,env(noise(.4,3000,9000),.01,.3),s+.38,.14)
s=S['c_throw'];add(fx,cloth(.2),s+.55,.5);add(fx,slide(.85,500,1250),s+.70,.12);add(fx,env(noise(1.4,4000,9500),.05,.1),s+.1,.05)
s=S['c_bounce'];add(fx,boing(),s+.30,.36);add(fx,metal(.9,.2),s+.30,.18);add(fx,slide(.6,900,400),s+.5,.10)
s=S['c_boom'];add(fx,boom(2.4),s+.02,1.5);add(fx,thud(),s+.02,1.3);crowd(s+.2,s+1.4,.09)
s=S['d_poison'];add(fx,crickets(.7),s+1.0,.05);add(fx,trombone()[:int(1.0*sr)],s+1.70,.12)
s=S['d_river'];add(fx,slide(.5,1400,500),s+.02,.15);add(fx,env(noise(.9,400,5200),.005,.6),s+.55,.42);add(fx,crickets(.7),s+1.0,.05);add(fx,leveldown(),s+1.5,.20)
s=S['d_home'];[add(fx,thud(),s+.1+.25*i,.35) for i in range(9)];add(fx,leveldown(),s+.32,.18)
s=S['e_wrong'];add(fx,scratch(),s-.05,.45);add(fx,pop(),s+.76,.3)
s=S['e_driver'];motor(s,S['f_right'],.09);[add(fx,env(np.sin(tau*(f+12*np.sin(tau*6*q(.2)))*q(.2)),.02,.05),s+.1+i*.21,.07) for i,f in enumerate((1046,1174,1318,1046,1318,1568,1318))];[add(fx,pop(),s+1.66+.12*i,.3) for i in range(3)]
s=S['f_right'];motor(s,S['f_stop'],.10);tick(s+.3,s+.75,.12,.4);add(fx,bonk(),s+.78,.3)
s=S['f_stop'];add(fx,env(noise(.4,1800,4400),.01,.12),s+.05,.25);add(fx,thump(),s+.42,.8);motor(s+1.0,S['f_corner'],.09)
swell(S['f_princip'],2.6,.28);wind(S['f_princip'],S['g_doves'],.10)
# ---- the shots: two dry cracks, wings, silence
for x in(45.02,45.27): add(fx,env(noise(.5,120,3200),.001,.45)*np.exp(-q(.5)*9),x,.85)
s=S['g_doves'];add(fx,noise(1.2,700,4200)*(.5+.5*np.sin(tau*13*q(1.2))),s+.08,.12);s=S['g_hat'];wind(s,S['h_chat']-.1,.16);add(fx,bell(220,2.2),s+.1,.18)
# ---- group chat
s=S['h_chat'];[ping(s+x) for x in(.35,.95,1.45,1.95)];s=S['h_chat2'];[ping(s+x) for x in(.12,.62)];crowd(S['h_table'],S['h_chat2'],.09);[add(fx,thud(),S['h_table']+x,.9) for x in(.15,1.35,2.55)]
s=S['h_37'];tick(s,s+.62,.045,.4);add(fx,thud(),s+.64,1.5)
for i in range(4): add(fx,boom(1.3),S['h_war']+.05+.28*i,.75,.4*(-1)**i);add(fx,thud(),S['h_war']+.05+.28*i,.8)
# ---- the war: no gags
s=S['i_xmas'];crowd(s,S['i_years'],.09);k=q(.8);add(fx,env(np.sin(tau*587*k)+np.sin(tau*740*k)+np.sin(tau*880*k),.08,.2),s+.3,.05)
s=S['i_years'];[add(fx,cloth(.14),s+.19*i,.35) for i in range(5)];wind(S['i_mud'],S['j_train'],.32);add(fx,env(noise(.36,2000,8000),.02,.05),S['i_mud'],.18)
[add(fx,boom(1.6),x,.35,p) for x,p in((63.0,-.5),(63.55,.5),(64.1,-.3))];s=S['i_cross'];add(fx,bell(220,3.),s+.05,.22);add(fx,bell(262,2.6),s+.05,.09)
s=S['j_train'];k=q(2.3);add(fx,env(noise(2.3,200,1500)*(np.sin(tau*1.6*k)>.2),.05,.3),s,.08);wind(s,S['j_sign'],.12)
s=S['j_sign'];add(fx,env(noise(1.3,2500,6500)*(.5+.5*np.sin(tau*6.5*q(1.3))),.03,.1),s+.25,.10);tick(s,S['j_guns'],.5,.35)
for i in range(2): add(fx,boom(1.2),S['j_guns']+.12+.62*i,1.0);add(fx,thud(),S['j_guns']+.12+.62*i,1.2)
s=S['j_clock'];[add(fx,bell(196,2.4),s+x,.20) for x in(.14,.96,2.13)]
s=S['k_last'];wind(s,S['l_end']-.1,.16);tick(s+.1,s+1.6,.5,.4);add(fx,bell(196,2.2),s+1.6,.16)
s=S['l_end'];add(fx,pop(),s+2.38,.3);add(fx,pop(),s+2.72,.3)
master(END-.15,[(3.3,3.46,.2),(28.65,29.2,.35),(35.85,36.05,.2),(39.35,39.65,.3),(44.55,45.0,.03),(45.35,45.65,.5),(48.1,48.76,.08),(62.75,62.93,.3),(66.4,67.0,.3),(72.0,72.40,.10),(78.4,79.18,.15)])
