"""score + comedy sound design -> mix.wav"""
from gags import *
END=67.8;st=60/112/4;C=[c[0] for c in CUTS]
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
for a,b,r,g in((4.2,6.85,(33,34),1.),(15.2,18.5,(33,36),1.),(20.4,23.4,(33,34),1.),(23.6,28.3,(36,38),1.),(35.55,39.5,(33,36),1.),(41.55,46.95,(36,38),1.),(49.8,51.05,(33,36),1.),(52.8,55.9,(33,36),1.),(63.3,END-.3,(33,34),1.)): phonk(a,b,st,r,g)
for a,b,n,g,c in((0,2.8,(33,40,45),.55,700),(2.8,4.1,(41,48,53,57),.5,1200),(6.95,9.55,(41,48,53,57),.5,1300),(9.65,12.3,(33,40,45),.55,900),(12.4,15.1,(41,48,53,57),.5,1200),(18.6,20.3,(41,48,53,57),.5,1200),(28.4,32.3,(38,45,50,57),.5,1200),(33.95,35.5,(33,40,45),.6,600),(39.6,41.4,(41,48,53,57),.55,1400),(47.0,49.7,(45,52,57,60),.55,1300),(51.1,52.75,(33,40,45),.55,700),(56.1,59.8,(33,40,45),.42,480),(59.9,63.1,(45,52,57,60),.6,1100)): bed(a,b,n,g,c)
bass_walk(6.95,9.5,st*4,(38,41,43,44,43,41),.2);bass_walk(12.4,15.1,st*4,(38,41,43,44,43,41),.2);bass_walk(28.4,32.2,st*4,(33,36,38,39,38,36),.22)
cutfx()
def whis(at,d=.5,g=.12): k=q(d);add(fx,env(np.sin(tau*2350*k+3*np.sin(tau*38*k))+.35*nz(d),.02,.06),at,g)
def kickb(at,g=1.): add(fx,thud(),at,1.6*g);add(fx,snap(),at,.35*g)
def crowdy(a,b,g=.16): cheer(a,b,g);murmur(a,b,g*.5)
# ---- sound
def flip(at,g=.5,p=0): add(fx,thud(),at,1.7*g,p);add(fx,pop(),at+.02,.5*g,p)
def growl(at,d=.9,g=.22,f0=78): k=q(d);x=np.sign(np.sin(tau*np.cumsum(f0+16*np.sin(np.pi*k/d))/sr))*(.6+.4*np.sin(tau*27*k))+.5*nz(d);add(fx,env(fl(x,620),.10,.30),at,g)
def plop(at,g=.4): add(fx,noise(.6,250,2600)*np.exp(-q(.6)*7),at,g);add(fx,thump(),at,.7*g)
def quack(at,g=.12): k=q(.16);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-420*k)/sr)),1800),.01,.05),at,g)
def coo(at,g=.16): k=q(.5);add(fx,env(np.sin(tau*np.cumsum(430+70*np.sin(tau*2.2*k)+12*np.sin(tau*24*k))/sr),.05,.12),at,g)
def baa(at,g=.10): k=q(.6);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(330-50*k+22*np.sign(np.sin(tau*8*k)))/sr)),1500)*(.7+.3*np.sin(tau*8*k)),.03,.15),at,g)
s=S['a_rock'];wind(s,s+2.7,.16);add(fx,noise(2.7,60,420),s,.3);[add(fx,heart(),s+x,1.1) for x in(.1,.7,1.3)];growl(s+.6,1.0,.12);add(fx,riser(1.1),s+1.1,.34);add(fx,boom(1.5),s+2.26,1.2);add(fx,braam(33,.9),s+2.26,.42)
s=S['a_goat'];[add(fx,noise(.06,900,4000),s+.1+.22*i,.12) for i in range(5)]
k=q(.85);bl=np.sign(np.sin(tau*(310+18*np.sign(np.sin(tau*11*k)))*k))*np.sin(np.pi*k/.85)**.6*(.6+.4*np.sin(tau*11*k));add(fx,bl,s+.36,.055)
s=S['b_vs'];whis(s+.02,.3,.10);[add(fx,thump(),s+x,.9) for x in(.05,.65)];add(fx,riser(.9),s+1.1,.26);add(fx,braam(33,.9),s+2.08,.4);crowdy(s,s+2.7,.2)
s=S['b_note'];flip(s+.1,.5);add(fx,tick(),s+1.1,.5);add(fx,bell(1760,.8),s+2.0,.15)
s=S['c_sold'];add(fx,bell(880,.7),s+.03,.2);[add(fx,pop(),s+.72+.03*i,.2,-.4) for i in range(6)];[add(fx,pop(),s+1.35+.045*i,.2,.4) for i in range(14)];add(fx,boom(1.1),s+1.82,.9)
s=S['c_cook'];[add(fx,pop(),s+.05+.12*i,.13,rng.uniform(-.5,.5)) for i in range(11)];add(fx,noise(1.5,200,900),s,.18);add(fx,trombone(),s+.45,.10)
s=S['d_hold'];add(fx,scratch(),s+.02,.3);add(fx,bell(880,.7),s+.66,.22);add(fx,whoosh(.2),s+.58,.4)
s=S['d_tanks'];add(fx,noise(2.3,45,260),s,.75);[add(fx,snap(),s+.12*i,.12,rng.uniform(-.6,.6)) for i in range(18)];add(fx,horn_(110,.7) if 'horn_' in globals() else thump(),s+.7,.3);add(fx,boom(1.2),s+1.62,.9)
s=S['d_why'];add(fx,noise(.9,45,260),s,.45);add(fx,scratch(),s+.98,.26);add(fx,bonk(),s+1.33,.45)
s=S['d_tt'];add(fx,noise(3.8,45,260),s,.7);add(fx,riser(.9),s+.3,.3);add(fx,boom(1.4),s+1.26,1.1);add(fx,braam(31,1.2),s+1.26,.4);add(fx,crickets(.9),s+2.9,.07)
s=S['e_sky'];add(fx,bell(880,.7),s+.05,.22);jetfly(s,s+2.,.4);jetfly(s+2.2,s+4.0,.34);add(fx,sparkle(),s+3.92,.14);add(fx,bell(1760,1.),s+3.92,.16)
s=S['e_miss'];[add(fx,thud(),s+x,1.3) for x in(.42,.78)];add(fx,noise(1.4,45,200),s,.35)
s=S['e_kick'];murmur(s,s+.55,.14);add(fx,whoosh(.2),s+.42,.5);add(fx,thud(),s+.60,2.4);add(fx,bonk(),s+.62,.5);add(fx,boing(),s+.95,.2);add(fx,trombone(),s+1.15,.10)
s=S['e_dmg'];add(fx,thud(),s+.02,2.2);[add(fx,beep(900-90*i,.05),s+.4+.07*i,.10) for i in range(7)];add(fx,boom(1.2),s+.58,.9)
s=S['f_secret'];[add(fx,heart(),s+x,1.1) for x in(.05,.6,1.1)];add(fx,riser(1.4),s+.1,.32);[add(fx,snap(),s+.95+.09*i,.18) for i in range(6)]
s=S['f_drone'];add(fx,boom(1.3),s+.03,1.);k=q(2.7);add(fx,(np.sin(tau*92*k)+.5*np.sin(tau*187*k)+.4*np.sin(tau*281*k))*np.sin(np.pi*k/2.7)**.5,s,.07);[add(fx,whoosh(.4),s+x,.25,p) for x,p in((.4,-.6),(1.1,.6),(1.8,-.4))];add(fx,levelup(),s+1.32,.12)
s=S['f_aura'];add(fx,braam(33,1.1),s+.05,.36);add(fx,levelup(),s+.35,.15)
s=S['g_win'];crowdy(s,s+1.85,.34);add(fx,levelup(),s+.2,.13);add(fx,scratch(),s+1.80,.34);add(fx,boom(1.3),s+1.96,1.2)
s=S['g_isl'];[add(fx,pop(),s+.05+.045*i,.16,rng.uniform(-.7,.7)) for i in range(34)];wind(s,s+2.8,.10);add(fx,bonk(),s+1.62,.3)
s=S['g_boss'];add(fx,braam(31,1.3),s+.1,.45);[add(fx,tick(900+90*i),s+.12+.08*i,.25) for i in range(8)]
s=S['h_best'];[add(fx,bell(m(n),1.2),s+.45+.08*i,.10) for i,n in enumerate((64,67,72,76))];add(fx,thump(),s+1.16,.8);flip(s+1.8,.5);add(fx,thud(),s+2.2,1.3)
s=S['h_both'];growl(s+.05,1.1,.12);add(fx,boom(1.2),s+.74,1.)
s=S['i_team'];add(fx,riser(1.4),s+.1,.32);add(fx,boom(1.4),s+1.70,1.1);add(fx,bonk(),s+1.74,.4);add(fx,thump(),s+2.95,.9);[add(fx,boing(),s+3.7+.35*i,.10) for i in range(3)]
s=S['j_quiet'];wind(s,s+3.8,.10);add(fx,bell(m(57),2.4),s+.7,.12);add(fx,bell(m(52),2.6),s+2.9,.12)
s=S['k_quake'];add(fx,noise(1.8,60,300),s+.3,.35);add(fx,thud(),s+1.8,1.1);[add(fx,bell(m(n),1.8),s+2.55+.10*i,.10) for i,n in enumerate((60,64,67,72,76))]
s=S['m_end'];crowdy(s,s+4.2,.14);[add(fx,thump(),s+x,.9) for x in(.80,2.12,2.64)];add(fx,bell(880,.7),s+1.5,.2);crowdy(s+2.1,s+3.2,.24);add(fx,riser(.6),s+2.7,.2);add(fx,braam(33,1.),s+3.26,.32)
fx*=.62;mus*=.66
master(END-.2,[(2.18,2.28,.06),(15.08,15.21,.06),(30.58,30.68,.05),(35.42,35.53,.05),(41.36,41.53,.05),(52.70,52.80,.05)],comp=.18,duck=.6)
