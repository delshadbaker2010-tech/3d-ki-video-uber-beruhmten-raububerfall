"""score + sound design, version 2 -> mix.wav. A four-note motif carries the mystery, music drops out before every reveal."""
from synth import *
st=60/104/4
def riff(a,b,root,g=.12,step=st*4,oct=12):
    """the 'Mona' motif: minor, chromatic turn, music-box colour"""
    T=a;i=0
    while T<b-.05:
        n=root+oct+(0,3,7,6,3,2,-1,2)[i%8];x=pluck(n)+.5*np.r_[bell(m(n+12),.55),np.zeros(max(0,int(.6*sr)-int(.55*sr)))][:int(.6*sr)];add(mus,x,T,g,.35*(-1)**i);T+=step;i+=1
def low(a,b,n,g=.30):
    """tremolo low strings"""
    k=q(b-a);x=sum(2*((m(n+d)*k+r)%1)-1 for d,r in((0,0),(.08,.3),(12.04,.6),(-.07,.8)))/4;x=fl(x,520)*(.62+.38*np.sin(tau*8.7*k));add(mus,env(x,.25,.25),a,g)
def swell(at,d=1.2,g=.24): add(fx,riser(d),at-d,g)
def hit(at,g=.8,n=33): add(fx,boom(1.9),at,g);add(fx,braam(n,1.8),at,g*.62);add(fx,sub(n-9 if n>36 else n-5,.9),at,g*.30)
for a,b,n,g,c in((0,4.3,(33,40,45,46),.55,650),(4.5,6.35,(33,34),.5,500),(6.42,9.95,(45,52,57,60),.45,1200),(10.03,15.2,(38,45,50,53),.40,850),(15.24,19.9,(33,40,48),.45,750),(19.95,23.4,(34,41,46),.45,600),(23.55,28.0,(33,40,45,48),.45,950),(28.13,29.8,(34,41),.5,700),(30.95,32.5,(33,34),.5,450),(32.55,34.6,(38,45,50),.35,900),
 (34.9,36.7,(41,48,53,57),.55,1500),(36.8,39.5,(45,52,57,60,64),.7,2200),(39.6,43.6,(33,39,45),.45,700),(43.8,49.3,(40,47,52,55),.38,1000),(50.55,55.4,(38,45,50,53),.45,1000),(55.45,59.9,(33,39,45),.48,750),(60.05,64.3,(33,40,48),.42,750),(65.75,70.3,(33,45,52,57),.5,1400),(71.65,76.4,(41,48,53,57),.55,1700),(76.5,81.8,(38,45,50),.48,900),(81.95,84.2,(33,40),.4,500),(84.27,87.6,(41,48,53,57,60),.7,2200),(87.75,90.8,(33,40,45,49),.55,900)): bed(a,b,n,g,c)
for a,b,n in((.05,2.9,33),(15.3,17.1,33),(19.95,22.2,34),(28.13,29.9,34),(31.0,32.5,33),(39.7,42.3,33),(55.5,57.0,33),(60.1,62.1,33),(64.4,65.4,32),(69.1,70.4,33),(82.0,83.3,33)): low(a,b,n)
riff(6.5,9.9,45,.11);riff(17.2,19.8,45,.10);riff(26.3,28.0,45,.10,st*2);riff(39.8,43.6,45,.10,st*2);riff(46.8,49.2,52,.07);riff(65.8,70.3,45,.12);riff(71.8,75.0,41,.10);riff(82.0,84.1,45,.10);riff(87.8,90.4,45,.14)
groove(6.42,9.95,st,(45,42),'ka',.7);groove(10.03,15.24,st,(38,38,34,36),'bkst',1.);groove(15.24,17.1,st,(33,),'bt',.9);groove(17.17,19.9,st,(33,31),'bksth',1.);groove(23.55,28.1,st,(33,33,29,31),'bksha',1.1);groove(28.13,29.85,st,(34,),'bksth',1.2);groove(35.2,36.75,st,(41,),'bta',.8);groove(36.8,39.55,st,(33,29),'bksha',1.2)
groove(39.6,42.4,st,(33,),'t',1.2);groove(42.4,43.65,st/1.5,(33,),'tbk',.9);groove(44.95,46.7,st,(40,),'bta',.8);groove(46.77,49.35,st,(40,38),'bt',.8);groove(50.55,55.4,st,(38,34,33),'bksha',1.);groove(55.45,59.0,st,(33,32),'bkst',.95);groove(62.25,64.3,st,(33,),'bt',.8);groove(67.28,70.4,st,(33,29),'bksha',1.05);groove(71.65,76.4,st,(29,33),'bksta',.9);groove(76.5,81.9,st,(38,33),'bkst',1.);groove(84.27,87.7,st,(29,31),'bksha',1.2)
for a,b,r in((.1,2.9,.62),(4.6,6.3,.7),(20.0,22.2,.85),(30.0,30.9,.5),(30.95,32.5,.42),(49.5,50.4,.45),(60.1,62.1,.6),(64.4,65.6,.55),(87.8,90.3,.8)):
    T=a
    while T<b: add(mus,heart(),T,.78);T+=r
cutfx()
glass=lambda:sum(bell(f,.9)*g for f,g in((2093,.5),(3136,.35),(4186,.25)))
creak=lambda d,f=95:(noise(d,90,500)+.25*np.sin(tau*(f+16*np.sin(tau*3*q(d)))*q(d)))*np.sin(np.pi*q(d)/d)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
mur=lambda d:sum(noise(d,f,f*1.7)*(.55+.45*np.sin(tau*w*q(d)+w)) for f,w in((230,2.1),(420,3.3),(700,4.7),(1000,5.9)))
wood=lambda:(np.sin(tau*(170-60*q(.16))*q(.16))+.5*noise(.16,300,1800))*np.exp(-q(.16)*34)
def foot(a,b,r,g,hard=1):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.25*(-1)**i);add(fx,noise(.03,1800,5500)*np.exp(-q(.03)*140),T+.012,g*.25*hard,.25*(-1)**i);T+=r;i+=1
# hook
hit(.04,.75);s=S['k_thief'];swell(s+.42,.9,.18);add(fx,boom(1.2),s+.42,.7);add(fx,bell(1318,1.),s+.42,.07)
s=S['k_leave'];foot(s+.05,s+1.4,.29,.8);add(fx,braam(32,1.4),s+.78,.35)
s=S['h_steal'];add(fx,metal(1.,.6),s+.45,.16);add(fx,whoosh(.4),s+1.05,.6);swell(S['c_crane'],.8)
s=S['c_crane'];[add(fx,click(),s+.15+i*.3,.14,.4*(-1)**i) for i in range(5)];[add(fx,sum(bell(f,2.)*g for f,g in((523,.5),(784,.3),(1046,.2))),s+.1+i*.8,.10,-.3) for i in range(2)]
s=S['g_closed'];[add(fx,creak(.35,140),s+.1+i*.6,.10,.2) for i in range(3)]
foot(S['g_feet']+.02,S['g_face'],.27,1.2);foot(S['g_face'],S['g_pass'],.303,.8);foot(S['g_pass'],S['v_secret'],.286,.75)
s=S['g_pass'];[add(fx,metal(1.4,.14),s+.2+i*.57,.10,.3) for i in range(3)];add(fx,cloth(),s+1.0,.25)
s=S['v_secret'];add(fx,braam(33,1.5),s+.6,.45)
s=S['v_know'];add(fx,whoosh(.8),s+.05,.5);[add(fx,metal(.8+.2*i,.5),s+.15+i*.22,.17) for i in range(4)]
s=S['v_case'];add(fx,glass(),s+.72,.15);add(fx,click(),s+.74,.5)
s=S['w_wait'];foot(s+.05,s+2.1,.294,.45);add(fx,cloth(.3),s+.25,.2);swell(S['g_hookm'],.9,.2)
s=S['g_hookm'];add(fx,creak(.5),s+.2,.45);[add(fx,metal(1.1,.4),s+.62+i*.07,.20,.3*(-1)**i) for i in range(2)];add(fx,boom(1.2),s+.62,.7)
s=S['g_lift'];add(fx,whoosh(.6),s+.1,.35);add(fx,cloth(.25),s+.5,.2)
s=S['s_down'];foot(s,S['s_strip'],.238,1.1)
s=S['s_strip'];add(fx,glass(),s+.45,.2);add(fx,noise(.35,2500,9000)*np.exp(-q(.35)*11),s+.68,.22,.4);add(fx,boom(.8),s+.70,.4);add(fx,creak(.3),s+.95,.3);add(fx,wood(),s+1.55,.8,-.4)
s=S['d_run'];foot(s,S['d_locked'],.208,1.1);swell(S['d_locked'],1.4,.26)
s=S['d_locked'];[add(fx,metal(1.3,.14),s+x,.34) for x in(.27,.38,.49,.6,.71)];hit(s+.08,.8,32)
s=S['d_sweat'];foot(s+.02,s+1.6,.40,1.5);swell(S['d_plumber'],1.5,.26)
s=S['d_plumber'];foot(s,s+.95,.294,.8);add(fx,bell(1046),s+1.02,.12);add(fx,bell(1318),s+1.12,.10);add(fx,metal(1.,.3),s+1.0,.12,.4);add(fx,creak(.3),s+1.7,.12)
s=S['d_open'];add(fx,metal(1.5,.3),s+.05,.35);add(fx,creak(.9),s+.15,.5);[add(fx,bell(m(n),1.8),s+.7,.05) for n in(76,81,85)]
s=S['d_street'];foot(s+.05,s+2.7,.31,.8);[add(fx,noise(.09,700,3000)*np.exp(-q(.09)*25),s+.35+i*.055,.16,.3*(-1)**i) for i in range(16)]
s=S['t_clock'];[add(fx,tick(1900 if i%2 else 2500),s+sum(max(.09,.42-.028*j) for j in range(i)),.42,.2*(-1)**i) for i in range(13)];swell(S['t_day'],2.2,.28)
s=S['t_fast'];foot(s,s+1.3,.13,.7);[add(fx,tick(2300),s+i*.08,.28,.3*(-1)**i) for i in range(16)]
s=S['t_day'];add(fx,sum(bell(f,2.4)*g for f,g in((262,.6),(392,.4),(523,.4),(660,.2))),s,.22);add(fx,noise(.35,1500,7000)*np.sin(np.pi*q(.35)/.35),s+.28,.45);hit(s,.7,33)
s=S['n_painter'];add(fx,braam(32,1.4),s+.85,.5);add(fx,wood(),s+.95,.6,.4)
s=S['n_guards'];add(fx,bell(1568,.6),s+1.12,.12);add(fx,click(),s+2.0,.7);add(fx,noise(.25,2500,9000)*np.exp(-q(.25)*14),s+2.01,.25)
s=S['n_isnt'];swell(S['r_shut'],1.0,.3);hit(s+.02,.6,28)
s=S['r_shut'];add(fx,metal(.45,1.6),s+.40,.65);add(fx,boom(1.5),s+.40,.9);add(fx,click(),s+.57,.4)
add(fx,env(mur(3.0),.2,.3),S['r_queue'],.17);[add(fx,click(),S['r_stare']+.15+i*.2,.2,(-1)**i*.5) for i in range(4)]
s=S['p_board'];[add(fx,wood(),s+x,.5,.2) for x in(.3,1.05)];add(fx,noise(.2,2500,8000)*np.sin(np.pi*q(.2)/.2),s+.55,.14)
s=S['p_picasso'];add(fx,metal(2.,.2),s+.02,.25);hit(s+.72,.6,33);add(fx,creak(.4,120),s+.4,.12)
s=S['p_wrong'];k=q(.55);add(fx,env(fl(sum(((f*np.cumsum(1-.72*k/.55)/sr)%1)*2-1 for f in(420,633)),2600),.005,.05),s,.10);add(fx,cloth(),s+.3,.2)
s=S['a_knock'];[(add(fx,wood(),s+.19+i*.37,1.6),add(fx,boom(.4),s+.19+i*.37,.35)) for i in range(3)];add(fx,creak(.55),s+1.2,.5);add(fx,metal(1.4,.2),s+1.18,.2)
s=S['a_police'];[add(fx,noise(.13,2500,8000)*np.sin(np.pi*q(.13)/.13),s+.1+i*.17,.11,.4) for i in range(6)]
s=S['a_believe'];add(fx,wood(),s+.55,.35)
s=S['a_trunk'];foot(s+.05,s+1.0,.29,.6);swell(s+1.18,1.1,.3);add(fx,creak(.85),s+1.12,.65);hit(s+1.30,.7,33);[add(fx,bell(m(n),2.2),s+1.5,.075) for n in(81,84,88,93)]
s=S['t_years'];[add(fx,noise(.3,1500,7000)*np.sin(np.pi*q(.3)/.3),s+.32+i*.45,.35) for i in range(2)];[add(fx,tick(2300),s+i*.2,.2,.4) for i in range(9)]
s=S['x_perfect'];[add(fx,wood(),s+.1+i*.31,.22) for i in range(4)]
s=S['x_almost'];hit(s+.22,.95,28)
s=S['f_city'];[add(fx,sum(bell(f,2.2)*g for f,g in((392,.6),(523,.4),(784,.3))),s+.05+i*.75,.16,.2*(-1)**i) for i in range(2)];foot(s+.1,s+1.6,.33,.35)
s=S['f_show'];add(fx,whoosh(.4),s+.1,.4);[add(fx,bell(m(n),1.8),s+.45,.06) for n in(77,81,84)]
s=S['f_play'];add(fx,bell(2093,.7),s+.65,.09);add(fx,braam(33,1.),s+.68,.3)
s=S['f_call'];[add(fx,bell(1900,.10),s+.03+i*.05,.10,-.3) for i in range(8)]
k=q(1.4);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(np.where((k*1.7)%1<.5,660,880))/sr)),2000),.1,.4),s+.6,.07)
s=S['j_court'];[add(fx,wood(),s+.05+i*.24,1.3) for i in range(3)]
s=S['j_jail'];add(fx,metal(.55,1.6),s+.24,.6);add(fx,boom(1.6),s+.24,.9)
s=S['z_twist'];add(fx,metal(.6,.4),s+1.4,.2);hit(s+1.60,.75,33);swell(s+1.55,1.2,.2)
s=S['z_fame'];add(fx,env(mur(3.4),.3,.3),s,.14);[add(fx,click(),s+.35+i*.23,.28,(-1)**i*.6) for i in range(13)]
s=S['z_smile'];foot(s,s+1.1,.28,.6);swell(s+2.42,1.9,.22);add(fx,bell(2637,1.),s+2.44,.18);add(fx,bell(3520,.9),s+2.50,.11);add(fx,boom(1.),s+2.44,.6)
master(S['z_smile']+3.06,[(29.88,30.0,.1),(30.66,30.95,.35),(49.33,49.46,.15),(65.36,65.52,.2),(70.40,70.72,.18),(83.38,83.5,.15)])
