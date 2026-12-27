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
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
def cheer(a,b,g=.16): k=q(b-a);add(fx,env(noise(b-a,500,3200)*(.6+.4*np.sin(tau*2.2*k)),.15,.3),a,g)
def ring(at,g=.16): k=q(.5);add(fx,env((np.sin(tau*1320*k)+np.sin(tau*1660*k))*(np.sin(tau*22*k)>0),.01,.05),at,g)
def bang(at,g=.35,p=0): add(fx,fl(nz(.9),500)*np.exp(-q(.9)*5),at,g,p);add(fx,noise(.7,2500,8000)*np.exp(-q(.7)*4)*(rng.random(int(.7*sr))>.6),at+.05,g*.35,p)
def bla(at,f=170,g=.06): k=q(.13);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(f*(1+.15*np.sin(tau*6*k)))/sr)),900),.01,.04),at,g)
def snore(at,g=.16): k=q(.7);add(fx,env(noise(.7,90,600)*(.5+.5*np.sign(np.sin(tau*27*k)))*np.sin(np.pi*k/.7),.1,.1),at,g)
# ---- music
for a,b,r,g in((0,1.75,(33,33),1.),(2.68,4.2,(38,34),.95),(11.65,14.1,(33,36),.95),(41.35,42.9,(33,),1.),(45.72,47.3,(38,38),1.),(55.1,58.2,(33,34),.95),(61.62,65.8,(41,38),1.),(73.3,76.4,(41,38),1.)): phonk(a,b,st,r,g)
for a,b,n in((14.2,20.2,(38,41,43,44,43,41)),(20.35,25.7,(33,36,38,39,38,36)),(50.1,55.0,(33,36,38,39,38,36)),(69.0,73.1,(41,45,48,50,48,45))): bass_walk(a,b,st*4,n)
for a,b,n,g,c in((1.86,2.6,(33,40,45),.5,900),(4.35,9.2,(33,36,43),.55,800),(9.3,11.5,(33,40,45),.55,700),(25.9,32.2,(38,45,50),.35,700),(32.3,36.7,(33,34,41),.45,800),(36.85,41.2,(33,34,40),.55,700),(43.4,45.6,(33,34,40),.45,600),(47.4,50.0,(33,34,41),.45,700),(58.4,61.5,(33,34,40),.5,650),(65.95,68.9,(41,48,53,57),.65,1500)): bed(a,b,n,g,c)
groove(66.0,68.8,st,(41,38),'bksa',.8)
T=38.6
while T<41.2: add(mus,heart(),T,.8);T+=.55 if T<39.9 else .36
T=58.4
while T<60.3: add(mus,heart(),T,.75);T+=.55
cutfx()
# ---- gags
s=0;add(fx,slide(.6,900,200),s+.05,.12);add(fx,boom(1.4),s+.67,1.4);add(fx,thump(),s+.67,1.);add(fx,noise(.8,150,1500)*np.exp(-q(.8)*4),s+.67,.5)
s=S['a_oops'];add(fx,bonk(),s+.12,.35);add(fx,pop(),s+.4,.2)
s=S['a_note'];add(fx,thud(),s+.16,1.4);add(fx,cloth(.2),s+.05,.3);add(fx,bonk(),s+.86,.35)
s=S['b_globe'];add(fx,whoosh(.9),s,.35);add(fx,thud(),s+.95,1.2);[add(fx,beep(990,.06),s+1.05+i*.33,.08) for i in range(3)]
s=S['b_wall'];wind(s,S['b_memo'],.28);add(fx,thud(),s+.12,1.3)
s=S['b_memo'];add(fx,bell(110,2.6),s+.05,.30);add(fx,bell(165,2.2),s+.05,.08)
s=S['c_prot'];murmur(s,s+2.5,.22);foot(s,s+2.5,.268,.6);cheer(s,s+2.5,.08)
s=S['d_rule'];[add(fx,click(),s+.05+i*.075,.6) for i in range(10)];add(fx,thud(),s+.95,1.7);add(fx,bell(1318,.5),s+1.0,.12)
s=S['d_cal'];add(fx,noise(.25,2000,6500)*np.sin(np.pi*q(.25)/.25),s+.22,.25);add(fx,pop(),s+.45,.25)
s=S['d_paper'];[add(fx,cloth(.07),s+i*.022*2,.22) for i in range(17)];add(fx,pop(),s+.8,.25);[add(fx,tick(),s+1.0+i*.25,.14) for i in range(7)];add(fx,trombone(),s+1.55,.10)
s=S['e_hand'];foot(s,s+.9,.22,.6);add(fx,cloth(.25),s+.95,.45);add(fx,bell(784,1.),s+2.25,.16);add(fx,bell(1175,1.),s+2.37,.12)
s=S['e_conf'];[add(fx,pop(),s+x,.3,p) for x,p in((.15,-.5),(.30,.5))];add(fx,boing(),s+1.25,.25)
s=S['f_tv'];add(fx,noise(.25,1500,7000),s,.10);[bla(s+.15+i*.17,(150,170,160,140)[i%4],.10) for i in range(11)]
s=S['f_sleep'];[snore(s+.05+i*1.05) for i in range(4)];add(fx,crickets(2.),s+.4,.05);add(fx,slide(.35,900,300),s+2.65,.10);add(fx,thud(),s+3.02,1.7);add(fx,bonk(),s+3.03,.30)
s=S['g_find'];[add(fx,cloth(.12),s+.03+i*.08,.40) for i in range(7)];add(fx,bell(1568,1.),s+.64,.25);add(fx,sparkle(),s+.68,.10)
s=S['g_leave'];add(fx,noise(.2,1500,7000),s,.08);add(fx,scratch(),s+.40,.40);add(fx,pop(),s+.55,.35)
s=S['h_when'];[add(fx,cloth(.12),s+.05,.4)];add(fx,crickets(.8),s+.1,.06);add(fx,thud(),s+.98,1.4)
s=S['h_flip'];add(fx,cloth(.3),s+1.15,.7);add(fx,cloth(.25),s+1.78,.6);[add(fx,bell(1900,.12),s+x,.05) for x in(.5,.95,1.5,2.0)];swell(s+2.78,1.2,.28)
s=S['h_now'];add(fx,thump(),s+.08,1.3);add(fx,braam(33,1.5),s+.08,.5)
s=S['h_guess'];[add(fx,pop(),s+.45+.18*i,.32,(-.5,0,.5)[i]) for i in range(3)];add(fx,crickets(.8),s+1.3,.07)
s=S['i_run'];stampede(s,s+1.65,.9);cheer(s,s+1.6,.16);[add(fx,env(fl(np.sign(np.sin(tau*f*q(.3))),1500),.01,.04),s+x,.10,p) for f,x,p in((410,.35,-.6),(330,.9,.6))]
s=S['j_tv'];[add(fx,noise(.07,1400,6500)*np.exp(-q(.07)*45),s+.1+i*.2,.35) for i in range(5)];add(fx,scratch(),s+1.08,.45);add(fx,thump(),s+1.15,.8)
s=S['j_call'];ring(s+.05);ring(s+.95);ring(s+2.42);ring(s+2.98);[bla(s+.5+i*.14,230,.07) for i in range(3)];add(fx,pop(),s+.35,.25)
s=S['j_boss'];add(fx,trombone(),s+.38,.17)
s=S['k_gate'];murmur(s,S['k_open'],.30);cheer(s,s+3.1,.12);foot(s+1.7,s+3.1,.27,1.1);swell(S['k_open'],.7,.2)
s=S['k_open'];add(fx,noise(.7,200,1300)*np.sin(np.pi*q(.7)/.7),s+.3,.20);add(fx,metal(.7,.25),s+1.95,.20);add(fx,slide(.5,350,900),s+1.98,.08);cheer(s+2.3,s+4.,.30)
s=S['l_hug'];cheer(s,S['m_one'],.24);[bang(s+x,.40,p) for x,p in((.05,.4),(.5,-.4),(1.0,.2),(1.75,-.2),(2.25,.5))];add(fx,sparkle(),s+.3,.08)
s=S['l_dance'];[bang(s+x,.40,p) for x,p in((.05,-.3),(.47,.4),(.9,0),(1.3,-.5))]
s=S['m_one'];cheer(s,s+3.,.20);[bang(s+x,.45,p) for x,p in((.05,.3),(.47,-.4),(.9,.5),(1.3,0),(1.75,-.3),(2.2,.3))];add(fx,bell(1046,1.4),s+.35,.16);add(fx,bell(1318,1.4),s+.47,.12)
s=S['n_btn'];add(fx,click(),s+1.55,1.3);add(fx,boom(1.),s+1.60,.6);add(fx,pop(),s+1.75,.3);add(fx,boing(),s+1.8,.22)
s=S['q_end'];[add(fx,pop(),s+x,.35,p) for x,p in((.32,-.5),(1.32,.5))];[add(fx,tick(),s+2.3+i*.22,.16) for i in range(4)];add(fx,bell(1318,1.),s+3.2,.2)
fx*=.85;mus*=.88
master(76.6,[(2.55,2.68,.1),(4.2,4.33,.1),(20.15,20.32,.1),(25.7,25.88,.05),(36.7,36.82,.05),(41.1,41.3,.05),(42.9,43.36,.35),(45.5,45.74,.05),(60.35,60.6,.3),(73.1,73.24,.1)])
