"""score + sound design for the Mona Lisa episode -> mix.wav"""
from synth import *
st=60/108/4
for a,b,n,g,c in((0,4.4,(33,40,45),.55,600),(4.45,9.3,(45,52,57,61),.45,1200),(9.35,16.8,(38,45,50,53),.45,900),(16.85,19.7,(33,45,51),.5,700),(19.8,27.4,(33,40,48),.45,900),(27.5,32.5,(34,41,46),.5,800),(32.5,34.1,(33,34),.5,450),(34.15,38.4,(38,45,50,54),.45,1100),(38.5,41.0,(45,52,57,61,64),.7,2200),
 (41.15,46.7,(40,47,52,55),.4,1000),(46.75,47.9,(33,34),.45,450),(47.95,53.5,(38,45,50,53),.45,1000),(53.65,57.1,(33,39,45),.5,700),(57.2,61.9,(33,40,48),.45,800),(61.95,67.5,(33,45,52,57),.5,1300),(68.7,72.5,(41,48,53,57),.6,1800),(72.55,77.7,(38,45,50),.5,900),(77.75,79.1,(33,),.4,450),(79.15,82.7,(41,48,53,57,60),.7,2200),(82.75,END,(33,40,45,49),.55,900)): bed(a,b,n,g,c)
groove(4.5,9.35,st,(45,42),'kat',.9);groove(9.35,16.85,st,(38,34,33),'bkta',.95);groove(16.85,19.75,st,(33,31),'bkth');groove(22.5,27.5,st,(33,33,29),'bksh',1.05);groove(27.5,30.5,st,(34,33),'bksth',1.1);groove(34.15,38.45,st,(38,34),'bta',.9);groove(38.5,41.1,st,(33,29),'bksha',1.15)
groove(41.15,43.0,st,(40,),'ta',.9);groove(43.95,46.7,st,(40,38),'bta',.8);groove(47.95,53.55,st,(38,34,33),'bksha',.95);groove(53.65,57.1,st,(33,32),'bkt');groove(57.2,61.9,st,(33,29),'bt',.9);groove(68.7,74.2,st,(29,33),'bksta',.95);groove(74.25,77.7,st,(38,33),'bkt',.9);groove(79.15,82.7,st,(29,31),'bksha',1.15)
for a,b,r in((.1,1.8,.6),(19.9,22.4,1.0),(30.6,32.5,.8),(32.5,34.1,.45),(61.95,64.6,.8),(64.9,67.5,1.0),(82.8,84.6,.9)):
    T=a
    while T<b: add(mus,heart(),T,.75);T+=r
cutfx()
glass=lambda:sum(bell(f,.9)*g for f,g in((2093,.5),(3136,.35),(4186,.25)))
creak=lambda d,f=95:(noise(d,90,500)+.25*np.sin(tau*(f+16*np.sin(tau*3*q(d)))*q(d)))*np.sin(np.pi*q(d)/d)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
s=S['h_steal'];add(fx,braam(33),.05,.5);add(fx,boom(2.),.05,.8);add(fx,metal(1.,.6),s+.45,.16);add(fx,riser(.7),s+.45,.2);add(fx,whoosh(.4),s+1.05,.6)
s=S['h_empty'];steps(s+.1,s+1.7,.33,.7)
for i,n in enumerate((76,79,81,79,84)): k=q(.2);add(fx,env(np.sin(tau*m(n+12)*k+.6*np.sin(tau*6*k)),.02,.05),s+.15+i*.26,.045,.3)      # the guard whistles
add(fx,boom(),s+1.78,.7);add(fx,bell(1318),s+1.78,.12)
for i in range(6): add(fx,click(),S['c_paris']+.2+i*.32,.16,.4*(-1)**i)
for i in range(2): add(fx,noise(1.0,70,260)*np.sin(np.pi*q(1.0))**2,S['c_quiet']+.15+i*1.25,.35,.4)   # snore
for i in range(6): add(fx,metal(1.6,.16),S['v_shop']+.12+i*.37*2/2,.28);add(fx,click(),S['v_shop']+.12+i*.37,.35)
add(fx,braam(38,1.2),S['v_face']+.45,.45)
s=S['v_case'];add(fx,glass(),s+.95,.13);add(fx,click(),s+.97,.4)
for i in range(4): add(fx,click(),s+1.9+i*.5,.22)
s=S['v_know'];add(fx,whoosh(1.2),s+.25,.5);[add(fx,metal(.8+.2*i,.5),s+.35+i*.3,.16) for i in range(4)];add(fx,bell(1760),s+1.5,.07)
s=S['g_closed'];add(fx,boom(2.),s,.5);[add(fx,creak(.35,140),s+.1+i*.6,.10,.2) for i in range(4)]
steps(S['g_smock']+.05,S['g_lift'],.322,1.0)
s=S['g_lift'];add(fx,creak(.6),s+.1,.4);add(fx,metal(.9,.8),s+.68,.34);add(fx,boom(1.),s+.7,.6);add(fx,whoosh(.6),s+.9,.35)
s=S['s_strip'];add(fx,glass(),s+1.2,.18);add(fx,noise(.35,2500,9000)*np.exp(-q(.35)*11),s+1.42,.2,.4);add(fx,boom(.8),s+1.45,.4);add(fx,creak(.35),s+1.6,.3);add(fx,boom(.8),s+2.35,.6);add(fx,click(),s+2.35,.5,-.4)
s=S['d_locked'];[add(fx,metal(1.3,.14),s+x,.32) for x in(.27,.38,.49,.6,.71,1.07,1.18,1.29,1.4,1.51)];add(fx,boom(1.),s+.9,.6)
s=S['d_sweat'];steps(s+.3,S['d_plumber']+.9,.36,1.1);add(fx,riser(1.6),s+.05,.2)
s=S['d_plumber'];add(fx,bell(1046),s+1.05,.12);add(fx,bell(1318),s+1.15,.10);add(fx,metal(1.,.3),s+1.05,.12,.4)
s=S['d_open'];add(fx,metal(1.5,.3),s+.05,.3);add(fx,creak(.9),s+.15,.5);[add(fx,bell(m(n),1.8),s+.7,.05) for n in(76,81,85)]
s=S['d_street'];steps(s+.05,s+2.6,.31,.8);[add(fx,noise(.09,700,3000)*np.exp(-q(.09)*25),s+.35+i*.055,.16,.3*(-1)**i) for i in range(16)]
s=S['n_painter'];add(fx,braam(32,1.6),s+1.2,.5);add(fx,click(),s+1.4,.4)
s=S['n_guards'];add(fx,bell(1568,.6),s+.78,.12);add(fx,click(),s+1.55,.7);add(fx,noise(.25,2500,9000)*np.exp(-q(.25)*14),s+1.56,.25)
s=S['n_isnt'];add(fx,riser(1.1),s,.28);add(fx,braam(28,1.4),s+.05,.5)
s=S['r_shut'];add(fx,metal(.45,1.6),s+.40,.65);add(fx,boom(1.5),s+.40,.9);add(fx,click(),s+.57,.4)
mur=lambda d:sum(noise(d,f,f*1.7)*(.55+.45*np.sin(tau*w*q(d)+w)) for f,w in((230,2.1),(420,3.3),(700,4.7),(1000,5.9)))
add(fx,env(mur(3.5),.2,.3),S['r_queue'],.16);[add(fx,click(),S['r_stare']+.3+i*.27,.2,(-1)**i*.5) for i in range(5)]
s=S['p_picasso'];add(fx,boom(1.5),s+.02,.7);add(fx,metal(2.,.2),s+.02,.2);add(fx,braam(33,1.4),s+1.45,.35);[add(fx,creak(.4,120),s+.4+i*1.2,.12) for i in range(2)]
s=S['a_police'];[add(fx,noise(.13,2500,8000)*np.sin(np.pi*q(.13)/.13),s+.3+i*.19,.10,.4) for i in range(8)]
s=S['a_alibi'];add(fx,bell(1318),s+.8,.10)
s=S['a_trunk'];add(fx,creak(.95),s+.7,.6);add(fx,riser(1.0),s+.2,.2);[add(fx,bell(m(n),2.),s+1.35,.07) for n in(81,84,88,93)];add(fx,bell(2637,.6),s+2.17,.10)
s=S['t_years'];[add(fx,noise(.3,1500,7000)*np.sin(np.pi*q(.3)/.3),s+.52+i*.55,.35) for i in range(2)];[add(fx,tick(2300),s+i*.25,.2,.4) for i in range(11)]
k=q(.55);add(fx,env(fl(sum(((f*np.cumsum(1-.72*k/.55)/sr)%1)*2-1 for f in(420,633)),2600),.005,.05),S['x_almost']-.05,.13);add(fx,boom(),S['x_almost']+.22,.85)
s=S['f_city'];[add(fx,sum(bell(f,2.2)*g for f,g in((392,.6),(523,.4),(784,.3))),s+.05+i*.75,.16,.2*(-1)**i) for i in range(2)]
s=S['f_show'];add(fx,whoosh(.4),s+.1,.4);[add(fx,bell(m(n),1.8),s+.5,.06) for n in(77,81,84)]
s=S['f_call'];[add(fx,bell(f,.10),s+.05+i*.05,.10,-.3) for i in range(8) for f in(1900,)]
k=q(1.5);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(np.where((q(1.5)*1.7)%1<.5,660,880))/sr)),2000),.1,.5),s+.65,.07)
s=S['j_court'];[add(fx,noise(.12,200,2500)*np.exp(-q(.12)*30),s+.05+i*.24,.9) for i in range(3)]
s=S['j_jail'];add(fx,metal(.55,1.6),s+.24,.6);add(fx,boom(1.6),s+.24,.9)
s=S['z_twist'];add(fx,metal(.7,.6),s+.12,.25);add(fx,boom(),s+.14,.8)
s=S['z_fame'];add(fx,env(mur(3.4),.3,.3),s,.14);[add(fx,click(),s+.35+i*.23,.28,(-1)**i*.6) for i in range(13)];[add(fx,noise(.06,3000,9000),s+.4+i*.46,.07) for i in range(6)]
s=S['z_smile'];add(fx,riser(1.7),s,.18);add(fx,bell(2637,1.2),s+1.74,.17);add(fx,bell(3520,1.),s+1.80,.10);add(fx,boom(1.),s+1.74,.5)
master(S['z_smile']+2.5,[(S['x_almost']+.02,S['f_city']-.12,.35)])
