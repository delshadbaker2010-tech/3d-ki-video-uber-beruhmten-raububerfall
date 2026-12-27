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
for a,b,n,g,c in((0,3.8,(33,34,40),.5,700),(3.9,9.7,(33,36,40),.6,750),(9.8,14.6,(33,40,45),.5,800),(14.75,23.2,(33,34,41),.55,850),(23.45,31.8,(33,36,40),.55,750),(31.95,40.3,(28,40,43),.6,650),(40.65,48.7,(33,40,45),.55,700),(49.05,51.1,(33,34,41),.5,800),(51.3,60.5,(33,36,40),.55,700),(60.8,67.4,(38,41,45),.55,900),(67.6,74.2,(45,52,57),.6,1200),(74.45,77.9,(41,48,53),.6,1200),(78.1,81.5,(33,40,45),.5,900)): bed(a,b,n,g,c)
def pulse(a,b,r=.62,g=.62):
    T=a
    while T<b: add(mus,heart(),T,g);T+=r
pulse(1.2,3.8,.42,.7);pulse(4.0,9.6,.66,.5);pulse(14.8,23.1,.6,.6);pulse(32.0,38.2,.7);pulse(49.1,51.0,.45,.7);pulse(53.8,58.3,.5,.6);pulse(78.1,81.2,.6)
cutfx()
tone=lambda f,d:env(np.sin(tau*f*q(d)),.02,.1)
def cam(at): add(fx,noise(.05,2500,8000)*np.exp(-q(.05)*70),at,.45);add(fx,noise(.04,1500,6000)*np.exp(-q(.04)*80),at+.07,.35)
bang=lambda:(np.sin(tau*(120-70*q(.35))*q(.35))+.8*fl(nz(.35),900))*np.exp(-q(.35)*14)
s=0;add(fx,thump(),.02,.5);add(fx,click(),.38,1.2);add(fx,whoosh(.45),.68,.45);add(fx,bell(1318,.6),.42,.16)
s=S['a_clock'];[add(fx,click(),s+.02+i*.055,.55) for i in range(16)]
s=S['a_knock'];[(add(fx,bang(),s+x,1.7),add(fx,knock(),s+x,.7)) for x in(.34,.62,.90)]
s=S['b_throne'];add(fx,noise(1.2,60,380)*np.sin(np.pi*q(1.2)/1.2),s,.6);add(fx,braam(33,1.8),s+1.30,.45);add(fx,thud(),s+1.32,1.5)
s=S['b_exp'];[(add(fx,thud(),s+x,1.6),add(fx,knock(),s+x,.5)) for x in(.10,1.55)]
s=S['c_joke'];murmur(s,s+2.4,.06);swell(S['c_camp'],1.2,.18)
s=S['c_camp'];wind(s,S['d_snitch'],.36);add(fx,metal(.4,.2),s+.3,.08)
s=S['d_snitch'];add(fx,tone(210,.35)*.6,s+.3,.05);add(fx,thud(),s+1.2,1.1)
s=S['d_phone'];[add(fx,tone(f,.12),s+x,.12) for f,x in((880,.10),(660,.55),(990,.95))];add(fx,click(),s+1.25,.6)
s=S['d_loc'];add(fx,thud(),s+.16,1.4);add(fx,bell(1046,.6),s+.18,.14)
s=S['d_chat'];[add(fx,bell(f,.25),s+x,.14) for f,x in((1318,.02),(1568,.16),(660,.32))]
s=S['d_face'];[cam(s+.06+.10*i) for i in range(5)];[cam(s+x) for x in(.85,1.15)]
s=S['d_search'];[add(fx,click(),s+.05+i*.045,.5) for i in range(9)];[add(fx,thud(),s+.72+i*.22,1.) for i in range(3)];add(fx,braam(33,1.),s+1.2,.25)
s=S['e_photo'];cam(s+.05);add(fx,noise(.5,400,3000)*np.sin(np.pi*q(.5)/.5),s+.95,.18)
s=S['e_brush'];[add(fx,noise(.18,700,4200)*np.sin(np.pi*q(.18)/.18)**2,s+.05+i*.21,.36) for i in range(6)]
s=S['e_delete'];add(fx,click(),s+.45,1.2);add(fx,env(np.sin(tau*np.cumsum(900-650*q(.28)/.28)/sr),.01,.1),s+.50,.14)
s=S['e_fake'];[add(fx,noise(.05,1200,7000),s+x,.22) for x in(.02,.55,.62,1.2,2.1,2.16)];add(fx,thud(),s+1.35,1.2);add(fx,bell(440,.7),s+1.37,.12)
s=S['f_chief'];add(fx,snap(),s+.12,.5);add(fx,thud(),s+.14,.6);swell(s+3.25,1.3,.22);add(fx,noise(.9,900,6000)*np.exp(-q(.9)*3.5),s+3.3,.32);add(fx,thud(),s+3.45,1.2)
s=S['f_power'];add(fx,thud(),s+.35,1.6)
s=S['f_shot'];add(fx,bang(),s+.42,2.0);add(fx,metal(.35,.8),s+.42,.35);add(fx,boom(1.2),s+.42,.8)
s=S['f_gone'];wind(s,s+2.,.14);add(fx,bell(147,1.8),s+.4,.18)
s=S['g_num'];add(fx,bell(110,3.4),s+.05,.30);wind(s,S['g_camps'],.13);add(fx,bell(110,2.6),s+2.4,.30)
s=S['g_camps'];wind(s,S['h_guess'],.36);add(fx,bell(98,2.8),s+.6,.30)
s=S['h_guess'];[add(fx,bell(f,.6),s+x,.09) for f,x in((784,.45),(880,.65),(988,.85))]
s=S['i_fall'];tick(s+.1,s+1.6,.5,.5);add(fx,thud(),s+1.98,1.7);add(fx,metal(3.2,.25),s+2.0,.12);[add(fx,bell(f,.3),s+x,.06) for f,x in((3100,2.0),(2700,2.12))]
s=S['i_guard'];tick(s,s+2.2,.16,.55)
s=S['i_docs'];tick(s,s+2.4,.5,.45);[add(fx,metal(2.4,.05),s+.3+i*.11,.05) for i in range(16)]
s=S['i_fear'];add(fx,env(noise(2.1,50,300)*np.linspace(.2,1,int(2.1*sr))**2,.1,.05),s,.9);add(fx,braam(28,1.6),s+.9,.4)
s=S['j_world'];[(add(fx,thud(),s+1.55+.18*i,1.2),add(fx,bell(196,.5),s+1.55+.18*i,.10)) for i in range(3)]
s=S['j_real'];wind(s,s+2.,.14);add(fx,thud(),s+.05,1.)
s=S['k_vote'];[add(fx,bell(f,.4),s+x,.10) for f,x in((784,.02),(988,.14),(1175,.26))];add(fx,cloth(.25),s+.5,.5);add(fx,click(),s+.8,.7)
s=S['k_judge'];add(fx,bang(),s+1.05,1.1);add(fx,knock(),s+1.05,1.)
s=S['k_press'];murmur(s,s+1.7,.10);[cam(s+x) for x in(.2,.55,.9,1.3)]
s=S['k_speak'];murmur(s,s+1.8,.20);[add(fx,thud(),s+.05+i*.29,.6) for i in range(6)]
s=S['l_joke'];[add(fx,env(np.sin(tau*np.cumsum(f+40*np.sin(tau*9*q(.10)))/sr),.01,.04),s+.35+i*.12,.05,p) for i,(f,p) in enumerate(((330,-.5),(300,-.5),(280,-.5),(420,.5),(390,.5),(360,.5),(260,0),(240,0)))];[add(fx,bell(f,.4),s+x,.09) for f,x in((1046,.35),(1318,.75))]
s=S['l_door'];k=q(1.5);add(fx,env(fl(np.sign(np.sin(tau*26*k)),180)*(.6+.4*np.sin(tau*1.1*k)),.2,.3),s+.05,.30)
s=S['m_end'];[add(fx,knock(),s+x,.45,p) for x,p in((1.4,-.5),(2.05,.5))];tick(s+2.5,s+3.5,.25,.35)
master(END-.15,[(3.50,3.86,.05),(9.4,9.8,.1),(14.35,14.72,.15),(31.4,31.9,.15),(40.1,40.64,.1),(48.5,49.05,.05),(50.6,51.2,.4),(60.4,60.78,.1),(67.2,67.58,.1),(77.55,78.06,.15)])
