"""serious score + sound design -> mix.wav, no gags"""
from gags import *
C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
boom=lambda d=1.8:fl(nz(d),420)*np.exp(-q(d)*2.)
knock=lambda:(np.sin(tau*(210-60*q(.2))*q(.2))+.6*noise(.2,600,3200))*np.exp(-q(.2)*30)
def tick(a,b,r=.5,g=.5):
    T=a
    while T<b: add(fx,click(),T,g);T+=r
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
for a,b,n,g,c in((0,7.4,(33,34,40),.6,700),(7.6,16.2,(33,36,43),.55,900),(16.4,21.2,(31,38,43),.55,850),(21.3,23.5,(41,48,53),.45,1100),(23.75,32.7,(33,34,40),.6,650),(32.95,39.3,(33,36,40),.55,700),(39.5,41.95,(28,40,43),.6,600),(42.1,47.5,(33,40,45),.55,750),(47.7,49.8,(33,34,41),.5,800),(50.0,64.4,(33,36,43),.55,900),(64.6,69.1,(38,41,45),.6,1000),(69.3,73.5,(33,40,45),.55,800),(73.7,79.0,(28,40,43),.6,600),(79.2,83.9,(45,52,57),.6,1200),(84.1,86.7,(33,40,45),.5,900)): bed(a,b,n,g,c)
def pulse(a,b,r=.62,g=.62):
    T=a
    while T<b: add(mus,heart(),T,g);T+=r
pulse(.8,7.3);pulse(23.8,32.6,.7);pulse(47.8,49.7,.45,.7);pulse(50.1,64.3,.66,.5);pulse(84.2,86.5,.6)
cutfx()
tone=lambda f,d:env(np.sin(tau*f*q(d)),.02,.1)
s=0;add(fx,thump(),.02,1.1);add(fx,env(noise(.8,250,3800)*np.linspace(.15,1,int(.8*sr))**2,.02,.05),0,.45);add(fx,boom(1.4),.75,1.1);add(fx,braam(33,1.6),.78,.5)
s=S['a_paper'];add(fx,thud(),s+.16,1.8);add(fx,cloth(.4),s+1.2,.45)
s=S['a_real'];[(add(fx,thud(),s+x,1.6),add(fx,knock(),s+x,.5)) for x in(.10,1.42)]
s=S['b_model'];add(fx,boom(.9),s+1.9,.7);add(fx,noise(1.2,120,700)*np.sin(np.pi*q(1.2)/1.2),s+2.4,.45);add(fx,thud(),s+3.3,1.6);add(fx,braam(31,1.2),s+3.3,.35)
s=S['b_inside'];murmur(s,s+2.9,.09);add(fx,bell(98,2.6),s+.2,.25);wind(s,s+2.9,.10)
s=S['b_size'];add(fx,thud(),s+.08,1.2)
s=S['d_block'];add(fx,boom(1.3),s+.35,1.6);add(fx,thump(),s+.35,.9);[add(fx,metal(rng.uniform(.8,1.3),.08),s+1.+i*.42,.09,.5*(-1)**i) for i in range(6)];add(fx,thud(),s+1.75,1.)
s=S['d_sink'];add(fx,noise(.9,60,420)*np.sin(np.pi*q(.9)/.9),s+.12,.9);add(fx,boom(.8),s+.70,.8)
s=S['d_today'];[add(fx,tone(f,.12)*np.exp(-q(.12)*12),s+x,.05,p) for f,x,p in((3100,.3,-.6),(3500,.45,-.6),(2900,1.3,.6),(3300,1.42,.6))];add(fx,click(),s+1.1,.5)
s=S['e_two'];add(fx,braam(33,1.4),s+.10,.40);swell(S['e_plate'],1.5,.20)
s=S['e_plate'];wind(s,S['e_home'],.20);tick(s+.2,s+2.3,.6,.4)
s=S['e_out'];[add(fx,noise(.12,700,3600)*np.sin(np.pi*q(.12)/.12),s+.08+i*.26,.24,.4*(-1)**i) for i in range(5)]
s=S['e_home'];wind(s,S['f_school'],.22);add(fx,click(),s+1.05,1.3);add(fx,metal(.35,.25),s+1.5,.08)
s=S['f_school'];[add(fx,noise(.06,2500,7000)*np.sin(np.pi*q(.06)/.06),s+.35+i*.14,.32) for i in range(15)]
s=S['f_book'];add(fx,thud(),s+.33,1.9);add(fx,cloth(.2),s+.14,.4);add(fx,thud(),s+.66,.8)
s=S['g_paper'];[add(fx,cloth(.16),s+.05+i*.13,.32,.4*(-1)**i) for i in range(12)]
s=S['g_six'];add(fx,bell(110,3.2),s+.05,.32);add(fx,bell(165,2.8),s+.05,.10);add(fx,bell(110,2.),s+1.8,.16)
s=S['g_lost'];wind(s,s+2.3,.32)
s=S['h_guess'];[add(fx,bell(f,.6),s+x,.09) for f,x in((784,.45),(880,.65),(988,.85))]
s=S['i_tank'];k=q(1.5);p=np.cumsum(30*(1-.55*k/1.5))/sr;add(fx,env(fl(np.sign(np.sin(tau*p)),500)*(1-.4*k/1.5),.05,.2),s,.20);add(fx,click(),s+1.52,1.);add(fx,thud(),s+1.55,.8)
s=S['i_bar'];add(fx,env(np.sin(tau*np.cumsum(180+260*ease(q(1.5)/1.4) if False else 180+190*q(1.5))/sr),.05,.1),s+1.3,.06);add(fx,thud(),s+2.7,1.3);add(fx,bell(523,1.2),s+2.7,.10)
s=S['i_none'];[add(fx,np.sin(tau*np.cumsum(900+900*q(.08)/.08)/sr)*np.exp(-q(.08)*30),s+x,.22) for x in(.85,1.72)];add(fx,thud(),s+1.05,.9)
s=S['j_three'];[(add(fx,noise(.3,200,1400)*np.sin(np.pi*q(.3)/.3),s+x-.2,.35),add(fx,thud(),s+x+.13,1.7),add(fx,knock(),s+x+.13,.5)) for x in(.68,1.32,2.35)]
s=S['j_same'];add(fx,noise(1.2,60,380)*np.sin(np.pi*q(1.2)/1.2),s,.6)
for n in('k_war','k_par','k_ger'): add(fx,thud(),S[n]+.05,1.5);add(fx,bell(147,1.2),S[n]+.05,.14)
s=S['l_print'];[(add(fx,knock(),s+.1+i*.45,.18),add(fx,cloth(.18),s+.25+i*.45,.35)) for i in range(5)]
s=S['l_fall'];[add(fx,cloth(.14),s+.1+i*.17,.16,.5*np.sin(i*2)) for i in range(9)];add(fx,bell(220,2.2),s+.35,.18)
s=S['m_no'];add(fx,knock(),s+.55,.9);add(fx,thud(),s+.55,1.6);add(fx,braam(33,1.2),s+.55,.3)
s=S['m_grave'];wind(s,s+2.5,.30);add(fx,bell(98,2.8),s+1.35,.30)
s=S['n_school'];murmur(s,s+1.4,.08);[add(fx,bell(f,.35),s+x,.10) for f,x in((1568,.02),(1318,.14))]
s=S['n_comm'];[add(fx,bell(f,.3),s+x,.13) for f,x in((1046,.05),(1318,.27),(1568,.49))]
s=S['n_sun'];swell(s+1.0,1.,.12);add(fx,bell(262,2.),s+1.2,.10)
s=S['q_end'];[add(fx,knock(),s+x,.45,p) for x,p in((1.2,-.5),(1.55,.5))];tick(s+1.9,s+2.7,.25,.35)
master(END-.15,[(3.95,4.6,.3),(7.2,7.58,.2),(23.3,23.7,.1),(32.55,32.92,.15),(39.0,39.45,.2),(41.7,42.1,.1),(47.3,47.68,.2),(73.4,73.66,.1),(78.7,79.2,.1)])
