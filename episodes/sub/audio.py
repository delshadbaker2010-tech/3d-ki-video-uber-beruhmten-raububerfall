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
def after(n): return [x for x in C if x>S[n]+.01][0] if any(x>S[n]+.01 for x in C) else S[n]+4
def hum(a,b,g=.10): k=q(b-a);add(fx,env(fl(nz(b-a),160)*1.4+.25*np.sin(tau*55*k)*(.8+.2*np.sin(tau*.7*k)),.08,.1),a,g)
def ping(at,g=.16): k=q(1.6);add(fx,np.sin(tau*(1180-25*k)*k)*np.exp(-k*3.2)*np.minimum(1,k/.004),at,g);add(fx,np.sin(tau*(1180-25*k)*k)*np.exp(-k*3.2),at+.32,g*.3)
def klaxon(a,b,g=.09): k=q(b-a);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330+90*(np.sin(tau*1.8*k)>0))/sr)),1500),.02,.06),a,g)
def ubang(at,g=1.): add(fx,boom(1.6),at,1.3*g);add(fx,fl(nz(1.6),420)*np.exp(-q(1.6)*3.2),at,.9*g);add(fx,metal(.35,1.4),at+.05,.16*g)
def creak(at,g=.10): k=q(.9);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(62+26*np.sin(tau*1.1*k)+9*np.sin(tau*7*k))/sr)),700),.1,.3),at,g)
def bubbles(a,b,g=.10):
    t=a
    while t<b: k=q(.07);f=rng.uniform(350,900);add(fx,np.sin(tau*np.cumsum(f*(1+k*9))/sr)*np.sin(np.pi*k/.07),t,g,rng.uniform(-.6,.6));t+=rng.uniform(.05,.16)
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
# ---- music
for a,b,r,g in((0,1.2,(33,33),1.),(7.4,11.4,(33,34),.85),(15.8,19.55,(33,36),.9),(41.32,43.0,(33,34),.95),(53.6,55.6,(33,34),1.),(55.75,58.9,(41,38),.9),(75.5,80.2,(33,36),.95)): phonk(a,b,st,r,g)
for a,b,n,g,c in((1.26,3.7,(41,48,53,57),.55,1500),(3.8,7.3,(33,40,45),.55,900),(11.6,15.7,(33,34,41),.45,650),(19.65,21.5,(33,34,40),.5,600),(21.65,31.3,(33,34,40),.45,600),(33.05,35.5,(38,45,50),.3,900),(37.8,41.2,(33,34,40),.55,650),(43.2,52.0,(33,34,40),.5,600),(59.2,63.4,(41,48,53,57),.6,1300),(63.45,69.0,(38,45,50,57),.45,1100),(71.8,75.4,(41,48,53,57),.65,1500)): bed(a,b,n,g,c)
bass_walk(69.1,71.7,st*4,(33,36,38,39,38,36))
groove(72.0,75.3,st,(41,38),'bksa',.8)
T=43.2;d=.62
while T<51.9: add(mus,heart(),T,.85);T+=d;d=max(.34,d*.965)
T=21.8
while T<31.2: add(mus,heart(),T,.55);T+=.75
cutfx()
# ---- sound
for n in('d_hell','d_therm','d_faint','d_radio','d_think','f_snap','f_war','f_ready','g_three','g_cap','g_pol','g_ark','h_talk'): hum(S[n],after(n),.16)
s=S['a_no'];klaxon(s,s+.78,.12);murmur(s,s+.78,.30);add(fx,thump(),s+.82,1.3);add(fx,braam(33,1.2),s+.82,.35)
s=S['a_alive'];add(fx,sparkle(),s+.1,.12);add(fx,pop(),s+.55,.3)
s=S['b_globe'];add(fx,whoosh(1.1),s,.35);add(fx,thud(),s+1.15,1.3);[add(fx,beep(990,.06),s+1.4+i*.4,.07) for i in range(4)]
s=S['b_table'];add(fx,thud(),s+1.65,1.4);[add(fx,tick(),s+.2+i*.4,.30) for i in range(9)]
s=S['c_sub'];bubbles(s,s+2.2,.12);creak(s+.5,.12);hum(s,s+2.3,.25)
s=S['c_navy'];[ping(s+x) for x in(.05,.85)];add(fx,noise(1.8,200,900),s,.10);add(fx,thud(),s+.76,1.)
s=S['c_torp'];add(fx,metal(.5,1.4),s+.1,.22);add(fx,thump(),s+.80,1.1);[add(fx,tick(),s+1.4+i*.18,.25) for i in range(12)]
s=S['c_size'];add(fx,slide(.35,300,700),s+.05,.08);add(fx,slide(.35,300,700),s+.30,.08);add(fx,thud(),s+.68,1.2)
s=S['d_hell'];add(fx,noise(1.8,2500,8000),s+.05,.06);add(fx,scratch(),s+1.05,.25);bubbles(s+.4,s+1.9,.04)
s=S['d_therm'];add(fx,slide(.7,300,1500),s+.02,.12);add(fx,bell(1568,.7),s+.72,.22);klaxon(s+.75,s+1.2,.05)
s=S['d_faint'];add(fx,slide(.42,900,250),s+.55,.11);add(fx,thud(),s+1.0,1.7)
s=S['d_radio'];add(fx,noise(1.7,900,5000)*(.4+.6*(rng.random(int(1.7*sr))>.5)),s,.09);add(fx,beep(420,.25),s+.45,.09);creak(s+.9,.07)
s=S['d_think'];creak(s+.4,.14);creak(s+1.8,.12);add(fx,crickets(1.),s+.9,.03);swell(s+3.3,1.4,.30)
s=S['e_boom'];ubang(s+.30,1.1);ubang(s+.98,.7);bubbles(s+.4,s+1.6,.12)
s=S['e_sign'];wind(s,s+2.4,.18);add(fx,pop(),s+1.75,.35);add(fx,boing(),s+1.8,.20)
s=S['e_shake'];[ubang(s+x,1.) for x in(.02,.64,1.27)];klaxon(s+.1,s+2.2,.08);murmur(s+.1,s+2.2,.20)
s=S['f_snap'];add(fx,scratch(),s+.35,.35);add(fx,thump(),s+.5,.9);klaxon(s,s+1.4,.05)
s=S['f_war'];add(fx,pop(),s+.1,.3);[add(fx,slide(.6,1500,350),s+.2+i*.42,.035,(-.5,.5)[i%2]) for i in range(4)]
s=S['f_ready'];add(fx,metal(.6,1.2),s+.05,.18);add(fx,noise(1.5,150,900)*np.sin(np.pi*q(1.5)/1.5),s+.1,.25);klaxon(s,s+1.7,.07);add(fx,metal(.4,1.),s+1.45,.20)
s=S['g_three'];[add(fx,pop(),s+.45+.2*i,.28,(-.5,0,.5)[i]) for i in range(3)]
for n,x in(('g_cap',.60),('g_pol',1.04)): s=S[n];add(fx,thump(),s+x,1.2);add(fx,bonk(),s+x,.22)
s=S['g_ark'];add(fx,whoosh(.5),s,.3);add(fx,bell(784,1.4),s+.56,.12)
s=S['g_guess'];[add(fx,tick(),s+.2+i*.25,.35) for i in range(8)];add(fx,pop(),s+.35,.3,-.5);add(fx,pop(),s+.53,.3,.5);swell(s+2.2,1.4,.35)
s=S['h_no'];add(fx,boom(2.),s+.44,1.5);add(fx,braam(33,1.8),s+.44,.45)
s=S['h_yell'];murmur(s,s+2.1,.50);klaxon(s,s+2.1,.08);foot(s,s+2.0,.22,.5)
s=S['h_ac'];add(fx,bell(1318,.7),s+.95,.22);add(fx,noise(2.4,600,2600)*np.minimum(1,q(2.4)/.2),s+.98,.12);add(fx,sparkle(),s+1.0,.13)
s=S['h_up'];add(fx,noise(1.,250,3500)*np.exp(-q(1.)*2.5),s+.25,.45);bubbles(s,s+.6,.12)
s=S['h_world'];add(fx,bell(1046,1.6),s+.1,.12);add(fx,bell(1568,1.6),s+.35,.09)
s=S['i_bed'];[add(fx,env(noise(.8,120,700)*np.sin(np.pi*q(.8)/.8),.1,.1),s+.15+i*1.05,.16) for i in range(3)];add(fx,crickets(2.8),s+.1,.03)
s=S['i_file'];add(fx,cloth(.3),s+.02,.5);[add(fx,tick(),s+.25+i*.36,.5) for i in range(1,5)];add(fx,thud(),s+1.7,1.2)
s=S['j_hist'];murmur(s,s+2.6,.16);add(fx,pop(),s+.25,.3,-.5);add(fx,pop(),s+.85,.3,.5)
s=S['j_calm'];wind(s,s+3.5,.14);add(fx,levelup(),s+2.1,.13)
s=S['k_end'];add(fx,scratch(),s+.15,.25);klaxon(s,s+2.4,.05);ubang(s+1.65,.9);[add(fx,pop(),s+x,.35,p) for x,p in((2.9,-.5),(3.05,.5))];[add(fx,tick(),s+3.2+i*.22,.2) for i in range(6)]
fx*=.74;mus*=.80
master(80.2,[(1.12,1.24,.05),(11.42,11.58,.1),(31.25,31.42,.05),(51.6,52.4,.03),(53.2,53.57,.15),(75.3,75.48,.1)])
