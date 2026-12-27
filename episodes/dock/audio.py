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
for a,b,n,g,c in((0,7.0,(33,34,40),.6,700),(7.1,11.4,(38,45,50),.55,1000),(11.6,15.1,(33,36,43),.55,900),(15.3,19.0,(33,34,40),.6,650),(19.05,29.2,(31,38,43),.55,900),(29.3,33.2,(33,34,41),.5,800),(33.3,41.1,(33,40,45),.55,900),(41.3,47.5,(28,40,43),.6,600),(47.6,50.5,(33,40,45),.55,900),(50.6,56.7,(45,52,57),.55,800),(56.85,59.0,(33,40,45),.55,900),(59.1,71.2,(33,36,40),.55,800),(71.35,75.9,(38,41,45),.55,1000),(76.1,79.2,(28,40,43),.55,600),(79.35,83.6,(33,40,45),.5,900)): bed(a,b,n,g,c)
def pulse(a,b,r=.62,g=.62):
    T=a
    while T<b: add(mus,heart(),T,g);T+=r
pulse(.4,4.4);pulse(15.4,24.8);pulse(29.4,33.1,.5,.75);pulse(59.3,71.0,.7);pulse(79.5,83.2,.6)
cutfx()
add(fx,boom(1.6),.06,1.4);add(fx,metal(.5,.5),.06,.30);add(fx,thud(),.06,1.6);[add(fx,thud(),.35+i*.19,.5) for i in range(5)];add(fx,braam(33,1.5),.08,.5)
s=S['b_globe'];add(fx,env(noise(1.1,250,3800)*np.linspace(.15,1,int(1.1*sr))**2,.1,.05),s,.38);add(fx,thud(),s+1.0,1.2)
s=S['b_city'];[add(fx,boom(1.5),s+x,g,p) for x,g,p in((.12,1.1,-.4),(.62,.8,.5))];wind(s,S['b_bunker'],.25)
s=S['b_bunker'];wind(s,S['c_lab'],.22);add(fx,click(),s+1.55,1.);add(fx,click(),s+1.72,1.);add(fx,thud(),s+1.74,1.1)
s=S['c_lab'];tick(s+.3,s+3.2,.5,.3);add(fx,beep(880,.10),s+1.36,.10);add(fx,beep(880,.10),s+3.50,.14);add(fx,beep(1320,.16),s+3.62,.14)
s=S['d_globe'];[add(fx,env(np.sin(tau*1180*q(.7))*np.exp(-q(.7)*5),.005,.2),s+x,.10) for x in(.25,1.05,1.85)];add(fx,thud(),s+2.8,1.7);add(fx,bell(196,1.6),s+2.8,.16)
s=S['e_what'];add(fx,rewind(.7),s,.20);[add(fx,thud(),s+.5+i*.24,.45) for i in range(5)];swell(s+2.,1.1,.22);add(fx,thud(),s+2.0,1.3)
murmur(S['f_three'],S['f_church'],.10);s=S['f_church'];add(fx,thud(),s+.80,1.4);murmur(s,S['f_stamp'],.03)
s=S['f_stamp'];add(fx,thud(),s+.22,1.9);add(fx,knock(),s+.22,.5)
murmur(S['g_two'],S['g_court'],.06);s=S['g_court'];[add(fx,cloth(.12),s+.75+.05*i,.30) for i in range(9)];add(fx,thud(),s+1.2,1.)
s=S['h_choice'];[add(fx,knock(),s+x,.40,p) for x,p in((1.22,-.5),(1.72,.5))];tick(s+2.4,s+3.9,.25,.5)
s=S['i_nurem'];add(fx,thud(),s+.92,1.5);[add(fx,beep(990,.09),s+.95+.28*i,.08) for i in range(4)]
s=S['j_dock'];tick(s+.1,s+1.85,.08,.35);murmur(s,S['j_twelve'],.04);s=S['j_twelve'];add(fx,bell(110,2.2),s+.12,.35);add(fx,thud(),s+.12,1.4)
s=S['k_chair'];add(fx,knock(),s+.08,.6);add(fx,click(),s+.08,1.);wind(s+.3,S['l_sit'],.09)
s=S['l_sit'];[add(fx,thud(),s+x,1.1) for x in(1.13,1.91,2.69)];murmur(s,s+1.0,.05)
s=S['m_pages'];[add(fx,cloth(.10),s+.28+.052*i,.24,.5*np.sin(i*1.7)) for i in range(48)]
s=S['n_candles'];add(fx,bell(220,3.6),s+.05,.22);add(fx,bell(262,3.2),s+.05,.09);add(fx,bell(220,2.4),s+1.7,.14)
s=S['o_surv'];add(fx,bell(330,2.4),s+.1,.08)
s=S['p_gavel'];[add(fx,knock(),s+x,1.0) for x in(1.24,1.59,1.94)];add(fx,bell(110,1.6),s+1.24,.22)
s=S['q_people'];murmur(s,S['r_poll'],.05);wind(s,S['s_bar'],.10);swell(S['r_poll'],1.2,.14)
s=S['r_poll'];add(fx,thud(),s+.12,1.);[add(fx,env(noise(.12,2500,6500),.01,.04),s+.8+.33*i,.09) for i in range(9)]
s=S['s_bar'];tick(s,s+.87,.03,.35);add(fx,braam(33,1.8),s+.38,.55);add(fx,thud(),s+.38,1.5)
s=S['t_eyes'];add(fx,cloth(.35),s+.75,.5);add(fx,bell(784,1.2),s+1.0,.08)
s=S['u_stage'];add(fx,knock(),s+.36,.6);k=q(.9);add(fx,env(np.sin(tau*2100*k)+.4*np.sin(tau*2130*k),.25,.3),s+.6,.022);swell(s+1.3,.8,.18);add(fx,thud(),s+1.3,1.1)
s=S['v_empty'];wind(s,s+2.6,.10);add(fx,click(),s+2.64,1.);add(fx,knock(),s+2.64,.7)
s=S['w_end'];[add(fx,knock(),s+x,.4,p) for x,p in((.94,-.5),(1.46,.5))];tick(s+2.2,s+4.2,.25,.4)
master(END-.15,[(14.95,15.24,.2),(28.95,29.3,.3),(32.7,33.3,.4),(41.05,41.24,.05),(43.1,43.6,.4),(50.3,50.56,.1),(53.7,54.5,.4),(75.75,76.04,.15),(78.72,79.32,.06)])
