"""serious score and sound design, no gag sounds -> mix.wav"""
from gags import *
st=60/92/4;C=[c[0] for c in CUTS]
def after(n): return [x for x in C if x>S[n]+.01][0]
def swell(at,d=1.2,g=.22): add(fx,riser(d),at-d,g)
def wind(a,b,g=.3): k=q(b-a);add(fx,env(noise(b-a,180,900)*(.65+.35*np.sin(tau*.5*k)),.15,.2),a,g)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
boom=lambda d=2.6,c=360:(fl(nz(d),c)+.7*np.sin(tau*(34*q(d)+9*(1-np.exp(-q(d)*5)))))*np.exp(-q(d)*1.7)
def siren(a,b,g=.07): k=q(b-a);f=300+125*np.sin(tau*.17*k-1.3);x=np.sin(tau*np.cumsum(f)/sr);add(fx,env(x+.4*np.sin(tau*np.cumsum(2*f)/sr),.3,.4),a,g)
def geiger(a,b,r0,r1,g=.30):
    r=random_(int(a*10));T=a
    while T<b: add(fx,click(),T,g*(.6+.4*r.random()),.3*(r.random()-.5));k=(T-a)/(b-a);T+=r.exponential(1/(r0+(r1-r0)*k))
def random_(s): return np.random.default_rng(s)
def foot(a,b,r,g):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.25*(-1)**i);T+=r;i+=1
def tick(a,b,r=.5,g=.5):
    T=a
    while T<b: add(fx,click(),T,g);T+=r
def glass(at,g):
    add(fx,noise(1.1,2600,9000)*np.exp(-q(1.1)*6),at,g*.9);r=random_(3);[add(fx,bell(r.uniform(2200,5200),.35),at+r.random()*.45,g*.16,r.uniform(-.6,.6)) for _ in range(22)]
def house(a,b,g=.22):
    """soft modern pulse under the practical part"""
    T=a;i=0
    while T<b-.05:
        k=q(.32);f=m((38,38,41,36)[(i//8)%4]);add(mus,np.tanh(1.4*np.sin(tau*f*k))*np.exp(-k*6)*np.minimum(1,k*300),T,g);add(mus,hat(),T,.07,.3)
        if i%4==2: add(mus,snap(),T,.13,-.2)
        T+=st*2;i+=1
# ---- music
for a,b,n,g,c in((0,9.65,(33,40,45),.55,800),(9.7,12.75,(45,52,57,60),.45,1300),(14.7,24.8,(33,34,40),.6,700),(24.9,30.1,(45,52,57,60),.5,850),(30.3,33.0,(45,52,57),.35,1000),(34.6,43.1,(33,40,41),.5,800),(43.2,50.8,(33,34,40),.5,650),(50.9,59.5,(38,45,50),.42,900),(59.7,69.2,(38,45,53),.45,950),(69.4,78.9,(45,52,57,60),.5,800),(79.0,81.0,(33,34,40),.6,700),(81.2,86.9,(41,48,53,57),.6,1500),(87.0,90.5,(38,45,50),.45,900)): bed(a,b,n,g,c)
house(2.7,9.5,.20);house(50.9,59.4,.24);house(63.0,69.1,.18)
T=30.6
while T<43.0: add(mus,heart(),T,.62);T+=.66 if T<36 else .48
T=87.1
while T<90.2: add(mus,heart(),T,.7);T+=.6
cutfx()
# ---- effects
siren(0,5.6,.075);add(fx,braam(33,1.6),.02,.6);add(fx,env(noise(1.7,250,3800)*np.linspace(.15,1,int(1.7*sr))**2,.1,.05),.02,.42);add(fx,thud(),1.64,1.5);[add(fx,beep(1240,.09),1.66+.30*i,.10) for i in range(3)];k=q(1.15);add(fx,env(np.sin(tau*np.cumsum(1500*(.35)**(k/1.15))/sr),.03,.05),S['a_hook']+.05,.10);s=S['e_map'];add(fx,thud(),s+.05,1.);[add(fx,beep(x,.09),s+y,.10) for x,y in((990,.10),(1240,.24))]
s=S['b_paper'];add(fx,cloth(.35),s+.05,.35);s=S['b_size'];swell(s+2.6,1.3,.16);add(fx,thud(),s+2.55,1.3)
s=S['c_parl'];[add(fx,bell(f,.35),s+x,.035,.5) for x,f in((.4,2400),(.55,2800),(1.5,2500),(1.62,2950))];tick(s+.3,s+2.6,.5,.35)
s=S['c_flash'];add(fx,env(np.sin(tau*3100*q(2.)),.02,1.6),s+.32,.05);add(fx,env(noise(1.5,3000,9000),.01,1.2),s+.32,.10)
s=S['c_fire'];add(fx,boom(3.2,300),s+.05,1.5);wind(s,S['c_blast'],.45)
s=S['c_heat'];add(fx,env(noise(2.6,300,2600)*(.7+.3*np.sin(tau*9*q(2.6))),.3,.6),s+.3,.22)
s=S['c_blast'];swell(s,.7,.25);add(fx,boom(3.4,520),s+.02,1.9);glass(S['c_window'],.55);add(fx,thud(),S['c_wall'],1.8);s=S['c_build'];add(fx,boom(1.4,600),s+.1,1.3);[add(fx,thud(),s+.25+i*.09,.7,.6*np.sin(i)) for i in range(8)]
s=S['d_num'];add(fx,bell(220,3.6),s+.9,.20);add(fx,bell(330,3.),s+.9,.09);wind(s+.6,S['e_you']-.2,.12)
s=S['e_you'];[add(fx,bell(f,.3),s+x,.03,.5) for x,f in((.3,2400),(.45,2800),(1.3,2600))];s=S['e_see'];add(fx,env(np.sin(tau*3100*q(1.6)),.02,1.3),s+.15,.05);add(fx,env(noise(1.2,3000,9000),.01,1.),s+.15,.09)
s=S['e_run'];[add(fx,thud(),s+x+.06,1.) for x in(0,.24,.62)];tick(s+1.2,S['f_win'],.25,.5)
s=S['f_win'];foot(s+.62,s+1.05,.14,1.);add(fx,beep(180,.28),s+1.14,.45)
s=S['f_light'];add(fx,env(noise(.4,2500,9000),.01,.3),s,.3);s=S['f_wave'];[add(fx,beep(740,.05),s+i*2.75/14,.12+.012*i) for i in range(14)];swell(S['f_down'],2.6,.30);add(fx,env(fl(nz(3.),120),2.,.1),s,1.1)
s=S['f_down'];add(fx,cloth(.25),s+.05,.6);add(fx,boom(2.6,420),s+1.15,1.8);glass(s+1.22,.35);[add(fx,thud(),s+1.3+i*.13,.5,.6*np.sin(i)) for i in range(6)]
s=S['g_ok'];add(fx,cloth(.2),s+.1,.35)
wind(S['g_fall'],S['g_ten'],.28);geiger(S['g_fall']+.6,S['g_ten'],3,20,.30);geiger(S['g_ten'],S['h_house'],14,24,.20)
s=S['g_ten'];foot(s,s+2.2,.20,.8);tick(s,s+2.2,.25,.4)
for n in('h_car','h_tent'): add(fx,beep(180,.22),S[n]+.12,.42)
s=S['h_house'];[add(fx,bell(f,.7),s+x,.15) for x,f in((.14,1046),(.20,1568),(.97,1046),(1.03,1568))]
s=S['h_coat'];add(fx,cloth(.4),s+.15,.7);add(fx,thud(),s+.80,.6);s=S['h_wash'];add(fx,noise(.8,900,6500),s,.18)
s=S['h_close'];add(fx,thud(),s+.54,1.3);add(fx,click(),s+.60,.9);add(fx,bell(1568,.7),s+.64,.12)
s=S['i_stay'];tick(s+.2,S['i_drop'],.5,.35);[add(fx,cloth(.08),s+x,.25) for x in(.5,1.6,2.5)]
s=S['i_drop'];geiger(s+.2,s+2.6,24,16,.28);geiger(s+2.6,s+4.8,8,3,.28);geiger(s+4.8,s+6.3,2,1,.28);[add(fx,thud(),s+x,1.) for x in(.4,2.6,4.9)];[add(fx,env(np.sin(tau*np.cumsum(620*(.4)**(q(.8)/.8))/sr),.02,.1),s+x,.07) for x in(2.72,5.02)]
s=S['j_out'];wind(s,S['j_num'],.40);s=S['j_num'];add(fx,bell(220,3.6),s+.8,.20);add(fx,bell(262,3.),s+.8,.09)
s=S['k_hosp'];k=q(1.6);add(fx,env(np.sin(tau*np.cumsum(620+200*np.sign(np.sin(tau*1.1*k)))/sr),.1,.4),s,.03,.5);[add(fx,click(),s+x,.8) for x in(.25,.6,1.05)]
s=S['k_full'];[add(fx,beep(990,.08),s+.1+i*.45,.10) for i in range(4)];[add(fx,cloth(.14),s+.2+i*.35,.2) for i in range(5)]
s=S['l_small'];swell(s+1.7,1.3,.22);add(fx,thud(),s+1.65,1.6);add(fx,braam(33,1.),s+1.6,.3)
s=S['m_since'];[add(fx,click(),s+1.4+2.2*i/22,.35) for i in range(22)];add(fx,bell(784,1.6),s+3.6,.14)
s=S['m_keep'];[add(fx,cloth(.13),s+.08+i*.24,.35) for i in range(6)];add(fx,bell(1046,1.4),s+.2,.08)
s=S['n_end'];tick(s+.8,s+3.4,.25,.45)
master(END-.15,[(2.35,2.62,.3),(5.85,6.2,.35),(12.25,12.92,.08),(12.94,14.5,.8),(17.55,17.98,.6),(24.45,24.95,.10),(28.95,30.2,.55),(32.55,32.76,.2),(36.15,36.9,.8),(43.95,44.30,.12),(47.45,47.70,.2),(59.35,59.65,.2),(68.95,69.35,.2),(74.95,75.4,.4),(78.5,79.0,.2),(80.8,81.12,.1),(86.55,87.0,.2)])
