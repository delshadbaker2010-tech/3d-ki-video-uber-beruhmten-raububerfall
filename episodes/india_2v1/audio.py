"""score + comedy sound design -> mix.wav"""
from gags import *
END=67.0;st=60/112/4;C=[c[0] for c in CUTS]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,200,1100)*(.65+.35*np.sin(tau*.8*k)),.08,.12),a,g)
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
def stampede(a,b,g=.5):
    T=a
    while T<b: add(fx,fl(nz(.10),420)*np.exp(-q(.10)*42),T,g*rng.uniform(.5,1),rng.uniform(-.7,.7));T+=rng.uniform(.03,.075)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.35*(-1)**i);T+=r;i+=1
def murmur(a,b,g=.05): k=q(b-a);add(fx,env(noise(b-a,250,1100)*(.6+.4*np.sin(tau*2.9*k)*np.sin(tau*4.3*k)),.1,.12),a,g)
def cheer(a,b,g=.2): k=q(b-a);add(fx,env(noise(b-a,500,3200)*(.75+.25*np.sin(tau*3.1*k)),.10,.25),a,g)
def ding(at,g=.3): [add(fx,bell(1760,1.1)+.6*bell(2640,1.1),at+i*.13,g) for i in range(2)]      # ring bell
def slam(at,g=1.): add(fx,metal(.35,1.6),at,.35*g);add(fx,thud(),at,1.5*g)
def jetfly(a,b,g=.4): k=q(b-a);add(fx,noise(b-a,120,2600)*np.sin(np.pi*k/(b-a))**1.3,a,g)
def sob(at,g=.12): k=q(.55);add(fx,np.sin(tau*np.cumsum(520-240*k/.55+26*np.sin(tau*8*k))/sr)*np.sin(np.pi*k/.55)**.7,at,g)
def horn(at,g=.2): k=q(1.4);add(fx,env(fl(sum(np.sign(np.sin(tau*f*k)) for f in(87,110)),420),.08,.4),at,g)
# ---- music
for a,b,r,g in((0,4.25,(33,34),.95),(7.35,10.4,(33,36),1.),(13.0,17.9,(33,34),.85),(22.55,26.3,(33,36),1.),(26.35,32.2,(33,34),.85),(57.0,63.0,(36,38),.9),(63.1,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((4.3,7.3,(41,48,53,57),.5,1300),(10.45,12.9,(41,48,53,57),.45,1200),(18.0,21.5,(38,45,50),.5,1000),(33.95,39.3,(41,48,53,57),.5,1300),(39.45,40.9,(33,40,45),.45,700),(41.0,51.2,(38,45,50,57),.5,1200),(51.4,56.9,(33,40,45,48),.55,520)): bed(a,b,n,g,c)
bass_walk(33.95,39.2,st*4,(38,41,43,44,43,41),.22);bass_walk(41.0,51.1,st*4,(33,36,38,39,38,36),.2)
cutfx()
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
def coo(at,g=.16): k=q(.5);add(fx,env(np.sin(tau*np.cumsum(430+70*np.sin(tau*2.2*k)+12*np.sin(tau*24*k))/sr),.05,.12),at,g)
def baa(at,g=.10): k=q(.6);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-50*k+22*np.sign(np.sin(tau*8*k)))/sr)),1500)*(.7+.3*np.sin(tau*8*k)),.03,.15),at,g)
s=S['a_jail'];add(fx,metal(.35,1.4),s+.02,.40);add(fx,thud(),s+.02,1.8);coo(s+.45);coo(s+1.4);add(fx,metal(.5,.8),s+.82,.25)
s=S['a_spy'];[add(fx,bell(m(n),.35),s+.05+.16*i,.13) for i,n in enumerate((64,65,66,65))];add(fx,braam(33,1.),s+.15,.25)
s=S['a_pak'];baa(s+.15);coo(s+.55,.12)
s=S['a_beef'];[(add(fx,thud(),s+.28+.11*i,1.3),add(fx,snap(),s+.28+.11*i,.18)) for i in range(8)];add(fx,pop(),s+.88,.35)
s=S['b_ask'];add(fx,bell(1568,.6),s+.03,.24);add(fx,pop(),s+.05,.4)
s=S['b_ring'];ding(s+.02,.3);growl(s+.05,.6,.22);[(add(fx,whoosh(.3),s+x,.35),add(fx,thump(),s+x+.25,.9)) for x in(.70,1.55)];baa(s+.95,.09);cheer(s,s+3.,.14);add(fx,braam(33,1.),s+2.2,.3)
s=S['b_note'];[(add(fx,thud(),s+x,1.4),add(fx,snap(),s+x,.3)) for x in(.42,1.42)]
s=S['d_ind'];add(fx,braam(33,1.),s+.85,.30);growl(s+1.4,.45,.26,95)
s=S['d_ban'];add(fx,levelup(),s+.02,.12);growl(s+1.05,.4,.18,140);add(fx,crickets(.6),s+.75,.05)
s=S['d_copy'];[(add(fx,snap(),s+x,.4),add(fx,beep(1200,.08),s+x,.10),add(fx,whoosh(.3),s+x-.1,.2)) for x in(.5,.98)]
s=S['d_goat'];baa(s+.95,.12);add(fx,pop(),s+1.05,.3);add(fx,braam(38,1.2),s+2.24,.42);add(fx,thump(),s+2.24,1.);add(fx,sparkle(),s+2.3,.07);add(fx,slide(.5,300,900),s+2.75,.06)
s=S['d_laugh'];wind(s,s+.95,.12);add(fx,heart(),s+.1,.7);add(fx,heart(),s+.6,.7)
s=S['d_boss'];add(fx,riser(.7),s+.1,.25);add(fx,boom(1.4),s+.85,1.);add(fx,braam(33,1.4),s+.85,.45);[add(fx,tick(1500+90*i),s+.15+.07*i,.2) for i in range(10)]
s=S['e_cook'];add(fx,noise(1.95,2500,8000),s,.10);[add(fx,metal(.8,.25),s+x,.14) for x in(.22,.67,1.12,1.57)];add(fx,bell(1568,.6),s+1.2,.2)
s=S['e_sold'];[add(fx,pop(),s+.05+.055*i,.17,-.5) for i in range(13)];[add(fx,pop(),s+1.95+.07*i,.18,.5) for i in range(9)]
s=S['e_car'];jetfly(s,s+1.2,.2);horn(s+.05,.18);flip(s+.88,.5);quack(s+1.48,.14);add(fx,pop(),s+1.50,.3)
s=S['e_easy'];add(fx,levelup(),s+.04,.15);cheer(s,s+.95,.2)
s=S['e_nope'];add(fx,scratch(),s+.0,.36);add(fx,bonk(),s+.28,.3)
s=S['f_seat'];add(fx,noise(5.4,90,500),s,.22);add(fx,bell(880,.9),s+.1,.12);add(fx,bell(698,.9),s+.35,.12);[add(fx,pop(),s+x,.35,p) for x,p in((1.45,-.6),(2.30,.6))];[add(fx,bonk(),s+3.8+.38*i,.16,.5*(-1)**i) for i in range(4)];baa(s+2.9,.06);add(fx,trombone(),s+4.55,.10)
s=S['f_aura'];add(fx,leveldown(),s+.05,.20);add(fx,crickets(.9),s+.6,.05)
s=S['g_one'];add(fx,scratch(),s+.1,.14);add(fx,whoosh(.4),s+2.1,.3);add(fx,bell(1318,.8),s+2.27,.18);add(fx,boing(),s+3.88,.26)
s=S['g_who'];[(add(fx,thud(),s+x,1.5),add(fx,snap(),s+x,.35)) for x in(.38,.70)];add(fx,pipe(),s+.05,.10)
s=S['h_poet'];[add(fx,noise(.09,2500,7000),s+.1+.16*i,.09) for i in range(19)];[add(fx,pluck(n),s+.3+.28*i,.10) for i,n in enumerate((62,64,66,69,66,64,62))];add(fx,thud(),s+1.64,1.4)
s=S['h_mhm'];add(fx,bell(1568,.7),s+.42,.18);add(fx,sparkle(),s+.42,.05)
s=S['i_real'];wind(s,s+5.5,.10);[add(fx,bell(220,2.6),s+x,.11) for x in(.1,3.85)]
s=S['j_bat'];ding(s+.02,.12);cheer(s,s+1.8,.18);add(fx,whoosh(.35),s+.75,.35);add(fx,bonk(),s+1.08,.6);add(fx,snap(),s+1.08,.6);cheer(s+1.1,s+1.85,.25)
s=S['j_fans'];cheer(s,s+2.6,.34);stampede(s,s+2.6,.25);horn(s+.8,.10)
s=S['j_tv'];add(fx,whoosh(.4),s+.05,.4);add(fx,noise(.5,2500,9000)*np.exp(-q(.5)*8),s+.43,.55);add(fx,metal(1.6,.5),s+.43,.25);add(fx,thump(),s+.43,1.);add(fx,trombone(),s+.75,.10)
s=S['k_team'];growl(s+.05,.7,.2)
s=S['k_end'];ding(s+.02,.24);cheer(s,s+2.8,.15);[(cheer(s+x,s+x+.7,.22),add(fx,thump(),s+x,.8)) for x in(.22,.98)];[add(fx,tick(),s+1.8+i*.2,.22) for i in range(5)]
fx*=.72;mus*=.76
master(END-.2,[(20.12,20.24,.1),(33.26,33.40,.05),(51.20,51.40,.03),(56.88,57.02,.05)],comp=.18,duck=.6)
