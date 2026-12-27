"""score + comedy sound design -> mix.wav"""
from gags import *
st=60/104/4;C=[c[0] for c in CUTS]
def after(n): return [x for x in C if x>S[n]+.01][0]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def waves(a,b,g=.2): k=q(b-a);add(fx,env(noise(b-a,160,1100)*(.55+.45*np.sin(tau*.42*k-1)),.12,.12),a,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
def rainfx(a,b,g=.16): add(fx,env(noise(b-a,1800,8000),.06,.1),a,g)
def jet(a,b,g=.13): k=q(b-a);add(fx,env(noise(b-a,120,520)+.18*np.sin(tau*880*k)*(.7+.3*np.sin(tau*.5*k)),.08,.1),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.25*(-1)**i);T+=r;i+=1
# ---- music
for a,b,r,g in((0,3.70,(33,33),1.),(7.42,13.8,(38,34),.95),(27.3,30.65,(33,36),.95),(32.3,36.8,(38,34),.9),(44.5,46.6,(33,),1.),(52.85,54.6,(38,),.95),(62.85,66.9,(33,34),.9),(77.75,79.35,(41,),1.),(84.62,87.3,(41,38),1.)): phonk(a,b,st,r,g)
for a,b,n in((13.9,19.45,(38,41,43,44,43,41)),(36.9,43.3,(33,36,38,39,38,36)),(68.5,73.9,(41,45,48,50,48,45)),(79.45,82.9,(38,36,34,33))): bass_walk(a,b,st*4 if a>60 else st*2,n)
for a,b,n,g,c in((3.76,6.3,(33,40,45),.5,900),(20.65,23.4,(33,34,41),.45,600),(23.5,27.2,(33,34,40),.5,700),(46.7,52.7,(38,45,50,53),.55,1100),(54.7,56.9,(33,40,45),.4,700),(57.0,62.7,(38,45,50),.45,900),(66.9,68.4,(33,34,40),.5,700),(74.1,77.7,(41,48,53,57),.5,1300),(83.1,84.5,(33,34,40),.5,600),(87.4,89.6,(33,40,45),.45,800)): bed(a,b,n,g,c)
groove(57.05,62.6,st,(38,34),'bksta',.9);groove(47.0,50.7,st,(38,),'bkt',.9);groove(74.1,76.5,st,(41,),'bksa',.8)
T=20.7
while T<27.1: add(mus,heart(),T,.75);T+=.62 if T<23.4 else .44
cutfx()
# ---- gags (one per joke)
add(fx,thump(),.03,.9);rainfx(0,6.3);wind(0,6.3,.35);add(fx,fl(nz(1.4),500)*np.exp(-q(1.4)*2.2),.62,.8);add(fx,kaching(),S['a_face']+.45,.30)
s=S['a_fall'];add(fx,slide(2.1),s+.35,.17);jet(s,s+1.2,.2)
s=S['b_rew'];add(fx,rewind(1.0),s,.34)
s=S['b_plane'];jet(s,s+2.,.16);add(fx,bell(784,1.2),s+.12,.10);add(fx,bell(1046,1.2),s+.30,.10)
s=S['b_ticket'];[add(fx,noise(.07,2500,8000)*np.sin(np.pi*q(.07)/.07),s+.15+i*.12,.14) for i in range(14)]
s=S['c_main'];foot(s+.1,s+2.6,.36,.7);add(fx,sparkle(),s+1.62,.11);[add(fx,pop(),s+x,.28,p) for x,p in((.05,-.4),(.24,0),(.50,.4))]
s=S['c_drink'];[add(fx,bell(f,.5),s+x,.08) for x,f in((.10,2093),(.19,2637),(.9,1760))]
s=S['c_note'];add(fx,cloth(.25),s+.3,.35)
s=S['d_purse'];add(fx,sparkle(),s+.35,.09);add(fx,pop(),s+1.35,.25);add(fx,cloth(.2),s+2.0,.3);add(fx,leveldown(),s+2.25,.30)
s=S['d_awk'];add(fx,crickets(1.05),s+.02,.10);add(fx,slide(.32,700,420),s+.42,.09);add(fx,bonk(),s+.76,.30)
s=S['e_lean'];add(fx,cloth(.4),s+.3,.3);swell(S['e_bomb'],1.3,.26)
s=S['e_bomb'];add(fx,thump(),s+.60,1.2);add(fx,braam(33,1.4),s+.60,.4)
s=S['f_case'];[add(fx,click(),s+x,.8) for x in(.03,.07)];add(fx,metal(.8,.4),s+.10,.18);[add(fx,beep(1320,.06),x,.10) for x in np.arange(25.5,27.1,.4)]
s=S['f_wire'];add(fx,trombone(),s+.50,.13)
s=S['g_money'];[add(fx,thud(),s+.2+i*.055,.30,.4*np.sin(i)) for i in range(16)];add(fx,kaching(),s+.95,.45)
s=S['g_chutes'];[(add(fx,thud(),s+.26+i*.24,1.1,(-.4,0,.4,0)[i]),add(fx,pop(),s+.34+i*.24,.25)) for i in range(4)]
s=S['g_why'];add(fx,scratch(),s+.04,.55);add(fx,boing(),s+.55,.30)
s=S['h_fbi'];add(fx,scratch()[:int(.2*sr)],s+.3,.10);add(fx,bonk(),s+1.0,.25)
s=S['h_gen'];[add(fx,bonk(),s+x,.10) for x in(.05,.17,.29)];add(fx,bell(1568,1.),s+.34,.28);add(fx,sparkle(),s+.38,.12)
s=S['i_money'];rainfx(s,S['j_order'],.10);foot(s+.1,s+1.5,.29,.8);add(fx,metal(2.,.15),s+.5,.05)
s=S['i_free'];foot(s,s+1.6,.14,.4);[add(fx,pop(),s+.2+i*.2,.12,.5*np.sin(i*2)) for i in range(5)]
s=S['j_order'];add(fx,noise(.25,900,2800),s+.02,.22);add(fx,beep(740,.12),s+.10,.14);add(fx,noise(.1,900,2800),s+1.35,.2)
s=S['j_low'];jet(s,s+1.8,.2);[add(fx,pop(),s+x,.3) for x in(.62,1.10)]
s=S['k_cock'];foot(s,s+.8,.29,.5);add(fx,thud(),s+.98,1.4);add(fx,click(),s+.99,.7)
s=S['k_alone'];add(fx,levelup(),s+.94,.20)
s=S['l_light'];[add(fx,beep(880,.10),s+.95+i*.4,.24) for i in range(3)]
s=S['l_stairs'];add(fx,metal(.5,1.0),s+.12,.35);add(fx,thud(),s+.85,1.5);wind(s,S['n_tie'],.5);rainfx(s,S['n_tie'],.16)
s=S['m_out'];add(fx,fl(nz(1.8),420)*np.exp(-q(1.8)*2.),s+1.06,1.0)
s=S['m_loaf'];[add(fx,bonk(),s+.1+i*.21,.07,.4*(-1)**i) for i in range(6)];add(fx,scratch(),s+.90,.40);add(fx,boing(),s+1.05,.20)
s=S['n_tie'];wind(s,S['o_reno'],.4);add(fx,cloth(.25),s+.18,.6)
s=S['n_jump'];add(fx,slide(1.0,1500,260),s+.52,.13);swell(S['o_reno'],.6,.2)
s=S['o_reno'];k=q(1.4);[add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(620+240*np.sin(tau*1.1*k+p))/sr)),1900),.1,.3),s,.06,pn) for p,pn in((0,-.4),(1,.4))];foot(s,s+1.4,.22,.7);add(fx,noise(.5,900,3500)*np.exp(-q(.5)*5),s+.05,.35)
s=S['o_fbi'];foot(s,s+2.1,.33,.6);[add(fx,cloth(.15),s+.2+i*.45,.25,.5*(-1)**i) for i in range(4)]
s=S['o_tie'];[add(fx,bonk(),s+x,.18) for x in(.12,.46)];add(fx,thump(),s+1.42,.8)
s=S['p_chute'];add(fx,scratch(),s+.36,.35);[add(fx,pop(),s+.2+i*.1,.14) for i in range(3)];add(fx,pop(),s+2.5,.4)
s=S['p_shut'];[add(fx,noise(.1,300,1800)*np.sin(np.pi*q(.1)/.1),s+.05+i*.15,.45) for i in range(4)];add(fx,pipe(),s+.62,.28)
s=S['p_know'];wind(s,s+1.4,.55);add(fx,thump(),s+.09,1.0);[add(fx,click(),s+.5+i*.11,.35) for i in range(7)]
s=S['q_boy'];waves(s,S['r_match'],.16);[add(fx,noise(.14,500,2600)*np.sin(np.pi*q(.14)/.14),s+.15+i*.31,.40) for i in range(8)];add(fx,bell(1318,.8),s+2.66,.18)
s=S['q_cash'];add(fx,sparkle(),s+.25,.10);add(fx,kaching(),s+.70,.50)
s=S['r_match'];add(fx,cloth(.5),s+.15,.2);[add(fx,bell(f,.6),s+x,.14) for x,f in((.80,1046),(1.0,1318))];add(fx,levelup(),s+1.3,.18)
s=S['r_rest'];add(fx,crickets(1.1),s,.06);foot(s,s+1.1,.36,.35)
s=S['r_yard'];[(add(fx,noise(.12,400,2400)*np.sin(np.pi*q(.12)/.12),s+.05+i*.21,.5),add(fx,metal(1.5,.08),s+.05+i*.21,.08)) for i in range(8)];add(fx,boing(),s+.4,.16)
s=S['s_2016'];add(fx,thud(),s+1.42,1.7);add(fx,trombone(),s+1.55,.10);add(fx,click(),s+3.05,.9)
s=S['t_dead'];wind(s,s+1.4,.4);add(fx,braam(33,1.2),s+.1,.4)
s=S['t_rich'];waves(s,S['u_end'],.2);add(fx,kaching(),s+.35,.22);add(fx,bell(2093,.5),s+.8,.08)
s=S['u_end'];add(fx,slide(.3,800,500),s+.05,.08);add(fx,bell(2637,1.),s+1.74,.26);add(fx,bell(3520,.9),s+1.80,.15)
master(s+2.32,[(3.62,3.86,.12),(6.02,6.34,.25),(19.42,20.62,.55),(23.2,24.05,.10),(24.06,24.7,1.3),(30.55,30.72,.1),(31.85,32.28,.35),(48.36,48.5,.1),(52.60,52.8,.2),(54.40,54.7,.2),(55.70,55.98,.06),(56.0,56.4,1.2),(61.4,62.0,.12),(65.55,66.38,.15),(66.95,67.10,.05),(71.45,71.66,.2),(82.0,82.45,.2),(82.85,83.1,.2),(87.05,87.36,.1)])
