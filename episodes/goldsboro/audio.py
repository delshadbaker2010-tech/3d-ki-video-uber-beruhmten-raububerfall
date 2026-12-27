"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/104/4;C=[c[0] for c in CUTS]
def after(n): return [x for x in C if x>S[n]+.01][0]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
def jet(a,b,g=.13): k=q(b-a);add(fx,env(noise(b-a,120,520)+.18*np.sin(tau*640*k)*(.7+.3*np.sin(tau*.5*k)),.08,.1),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
boom=lambda d=1.8:fl(nz(d),420)*np.exp(-q(d)*2.)
def moo(d=.9): k=q(d);f=150+45*np.sin(np.pi*k/d);return env(fl(2*((np.cumsum(f)/sr)%1)-1,900),.12,.25)
def whistle(d,a,b): return env(np.sin(tau*np.cumsum(a*(b/a)**(q(d)/d))/sr),.05,.06)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.25*(-1)**i);T+=r;i+=1
def alarm(a,b,g=.14):
    T=a
    while T<b-.1: add(fx,beep(880,.16),T,g);T+=.42
def dig(a,b,r=.30):
    T=a
    while T<b: add(fx,noise(.14,400,2400)*np.sin(np.pi*q(.14)/.14),T,.42,.3);add(fx,metal(1.5,.07),T,.07);T+=r
# ---- music: cheeky on the comedy beats, held tension on the serious ones
for a,b,r,g in((0,3.40,(33,33),1.),(29.4,35.1,(38,34),.9),(56.6,61.4,(33,31),1.),(79.3,83.3,(41,38),.95)): phonk(a,b,st,r,g)
for a,b,n in((4.8,12.9,(38,41,43,44,43,41)),(27.1,29.3,(38,41,43,41)),(69.6,73.4,(33,36,38,39))): bass_walk(a,b,st*2,n)
for a,b,n,g,c in((12.95,16.7,(33,34,40),.5,600),(16.8,24.0,(33,40,41),.5,800),(24.05,27.0,(45,52,57,60),.5,900),(38.9,44.5,(38,45,50),.5,900),(44.6,51.9,(33,34,40),.55,700),(52.0,56.4,(38,45,50),.4,800),(61.5,67.9,(33,34,41),.5,700),(73.5,76.0,(33,34,40),.5,700),(76.1,79.2,(33,40,45),.5,700),(83.4,85.6,(38,45,50),.45,900),(85.7,88.6,(33,40,45),.45,800)): bed(a,b,n,g,c)
groove(19.0,23.9,st,(33,34),'bkst',.9);groove(45.4,49.6,st,(33,),'bkt',.95)
T=62.0
while T<67.6: add(mus,heart(),T,.7);T+=.62 if T<65 else .42
cutfx()
# ---- gags and effects
add(fx,thump(),.03,.95);add(fx,whistle(2.2,1500,420),.10,.10);wind(0,2.4,.35)
s=S['a_usa'];add(fx,pop(),s+.05,.35);add(fx,moo(),s+.30,.16,.4)
s=S['a_oops'];add(fx,scratch(),s+.02,.50);add(fx,leveldown(),s+.80,.24)
s=S['b_sky'];jet(s,after('b_circle'),.20);add(fx,bell(784,1.2),s+.45,.10)
s=S['b_crew'];[add(fx,pop(),s+.12+i*.1,.10,.5*np.sin(i*2)) for i in range(8)]
s=S['b_bay'];add(fx,braam(33,1.5),s+.1,.42);add(fx,metal(.4,.9),s+.05,.12)
s=S['b_size'];add(fx,bell(1046,.8),s+.05,.14);[add(fx,pop(),s+.80+1.45*i/30,.05+.07*i/30,.5*np.sin(i)) for i in range(30)];add(fx,thump(),s+2.32,.8)
s=S['c_leak'];wind(s,S['c_gauge'],.45);add(fx,noise(1.9,2500,8000),s+.1,.07);add(fx,beep(740,.12),s+.12,.14)
s=S['c_gauge'];alarm(s,S['c_break']);add(fx,slide(1.0,900,240),s+.05,.07)
s=S['c_break'];jet(s,s+1.,.22);add(fx,metal(.35,1.2),s+.78,.35);add(fx,boom(2.),s+.85,1.1);wind(s+.9,S['d_three']-.1,.4)
s=S['d_out'];[add(fx,cloth(.22),s+.12+.18*i,.45,.4*(-1)**i) for i in range(5)]
s=S['e_seat'];add(fx,crickets(.55),s+1.55,.05);add(fx,boing(),s+1.38,.20);alarm(s,s+1.2,.05)
s=S['e_hatch'];add(fx,metal(.6,.7),s+.02,.28);wind(s,S['e_float'],.55);add(fx,pop(),s+.42,.35)
s=S['e_float'];add(fx,cloth(.35),s,.6);add(fx,sparkle(),s+.25,.11)
s=S['f_gate'];foot(s,s+2.8,.294,.7);[add(fx,cloth(.12),s+.15+i*.294,.12) for i in range(9)]
s=S['f_guard'];add(fx,scratch(),s+.28,.40);[add(fx,thud(),s+.42+i*.08,1.) for i in(0,1)];add(fx,cloth(.3),s+.72,.35);[add(fx,click(),s+x,.8) for x in(1.15,1.22)]
s=S["f_bruh"];add(fx,thump(),s+.08,.7)
s=S['g_two'];add(fx,whistle(1.75,1300,520),s,.11);wind(s,S['g_chute'],.4)
s=S['g_chute'];add(fx,cloth(.4),s+.6,.8);add(fx,thud(),s+.66,.8)
s=S['g_tree'];add(fx,noise(.35,500,3000)*np.exp(-q(.35)*8),s+.03,.5);add(fx,thud(),s+.03,.9);add(fx,moo(.7),s+.55,.15,.4)
s=S['h_steps'];[(add(fx,click(),s+x,.9),add(fx,beep(660+110*i,.14),s+x,.22),add(fx,thud(),s+x,.7)) for i,x in enumerate((2.84,3.70,4.53))];swell(S['h_guess'],1.0,.20)
s=S['h_guess'];add(fx,crickets(1.2),s+.1,.05);foot(s,s+.7,.33,.4)
s=S['h_switch'];add(fx,click(),s+.05,1.);add(fx,thump(),s+.10,1.);add(fx,slide(.35,500,1500),s+1.15,.07)
s=S['h_armor'];add(fx,metal(1.4,.8),s+.56,.22);add(fx,levelup(),s+.62,.20)
s=S['i_drop'];add(fx,whistle(1.6,1900,500),s,.13);wind(s,S['i_hit']+.3,.6)
s=S['i_hit'];add(fx,boom(2.4),s+.30,1.5);add(fx,thump(),s+.30,1.1);[add(fx,fl(nz(.12),600)*np.exp(-q(.12)*40),s+1.0+i*.13,.35,.5*np.sin(i)) for i in range(10)];add(fx,moo(1.),s+2.1,.18,-.4)
dig(S['i_dig'],S['i_found']-.1);s=S['i_found'];add(fx,levelup(),s+.85,.18);add(fx,cloth(.2),s+.75,.4)
s=S['j_great'];add(fx,sparkle(),s+.02,.08);add(fx,scratch(),s+.28,.45)
s=S['j_arm'];add(fx,braam(33,1.3),s+.40,.5);[add(fx,beep(990,.09),s+.42+i*.31,.18) for i in range(4)]
s=S['j_noboom'];[add(fx,pop(),s+x,.25,p) for x,p in((.62,0),(.80,-.4),(.98,.4))];add(fx,env(noise(.5,500,2500),.1,.3),s+1.1,.18)
s=S['k_argue'];[add(fx,bonk(),s+.3+i*.72,.10,.4*(-1)**i) for i in range(3)]
s=S['k_memo'];add(fx,cloth(.3),s+.05,.3);add(fx,thud(),s+.67,1.7)
s=S['k_wall'];add(fx,env(fl(nz(2.4),160),.2,.3),s,.9);[add(fx,metal(.5,.12),s+.3+i*.4,.08) for i in range(5)]
s=S['l_hole'];add(fx,slide(1.45,1400,180),s+.75,.12);add(fx,boing(),s+2.18,.22)
s=S['l_farm'];[add(fx,pop(),s+.17+.13*i,.26,.5*np.sin(i*2)) for i in range(7)];add(fx,moo(.8),s+1.5,.15,.4)
s=S['l_dig'];add(fx,scratch(),s+.32,.35);add(fx,bonk(),s+.42,.28)
s=S['m_eng'];add(fx,click(),s+.2,.6);add(fx,bell(1568,.8),s+.3,.14)
s=S['m_luck'];add(fx,sparkle(),s+.05,.13);add(fx,boing(),s+.05,.14)
s=S['n_end'];add(fx,pop(),s+1.64,.3);add(fx,moo(.8),s+1.95,.20,.4);add(fx,bell(2637,1.),s+1.78,.14)
master(END-.15,[(2.30,2.44,.3),(3.34,3.50,.2),(16.55,16.82,.25),(20.9,21.3,.7),(22.0,22.19,.15),(26.7,27.05,.3),(35.12,35.3,.2),(37.75,38.05,.1),(48.95,49.7,.6),(51.75,52.02,.05),(58.24,58.43,.08),(65.40,65.56,.2),(66.55,66.80,.06),(66.8,67.3,1.2),(67.75,68.45,.25),(73.3,73.5,.3),(82.3,82.44,.15),(85.5,85.72,.1)])
