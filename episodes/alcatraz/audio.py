"""score + sound design -> mix.wav. A foghorn-like two-note motif, ticking night music, silence before every reveal."""
from synth import *
st=60/100/4
def riff(a,b,root,g=.12,step=st*4,oct=12):
    """music-box motif of the escape: rising, never resolving"""
    T=a;i=0
    while T<b-.05:
        n=root+oct+(0,7,8,3,0,7,10,8)[i%8];x=pluck(n)+.45*np.r_[bell(m(n+12),.55),np.zeros(max(0,int(.6*sr)-int(.55*sr)))][:int(.6*sr)];add(mus,x,T,g,.35*(-1)**i);T+=step;i+=1
def low(a,b,n,g=.30):
    k=q(b-a);x=sum(2*((m(n+d)*k+r)%1)-1 for d,r in((0,0),(.08,.3),(12.04,.6),(-.07,.8)))/4;x=fl(x,520)*(.62+.38*np.sin(tau*8.3*k));add(mus,env(x,.25,.25),a,g)
def swell(at,d=1.2,g=.24): add(fx,riser(d),at-d,g)
def hit(at,g=.8,n=33): add(fx,boom(1.9),at,g);add(fx,braam(n,1.8),at,g*.62);add(fx,sub(n-9 if n>36 else n-5,.9),at,g*.30)
def horn(at,g=.3,d=2.2): k=q(d);add(fx,env(fl(sum(np.sin(tau*f*k+.3*np.sin(tau*f*2*k)) for f in(87,87.6,130.8)),500),.25,.7),at,g,-.3)
for a,b,n,g,c in((0,4.4,(33,40,45,46),.5,600),(6.25,8.8,(33,34,41),.45,600),(8.87,14.2,(38,45,50,53),.55,1100),(14.25,18.5,(33,40,45,48),.55,900),(18.55,22.5,(38,45,50),.38,850),(22.6,25.2,(33,40,45,48),.45,1000),(26.55,31.6,(38,41,45,50),.45,950),(31.66,35.4,(41,48,53,57),.5,1400),(35.45,39.2,(33,34,40),.45,600),(39.28,41.8,(38,44,50),.42,850),
 (41.9,45.0,(33,40),.5,500),(45.13,48.9,(34,41,46,49),.5,900),(48.96,50.3,(33,40,45),.45,650),(50.38,53.0,(38,45,50,53),.55,1200),(54.92,59.1,(41,48,53,57),.65,1900),(59.12,62.1,(33,40,48),.42,750),(62.14,66.3,(38,45,50),.5,1000),(66.36,71.0,(33,40,45,48),.45,850),(71.12,75.1,(38,45,53),.38,850),(77.18,82.2,(33,45,52,57),.42,1100),(82.27,85.2,(38,45,50,53),.38,900),
 (85.23,89.5,(41,48,53,57),.55,1700),(89.58,92.0,(38,45,50),.5,1000),(92.08,93.65,(33,34,40),.6,500),(93.68,95.5,(41,48,53,57,60),.75,2300),(95.75,98.4,(33,34,40),.45,600)): bed(a,b,n,g,c)
for a,b,n in((.05,4.3,33),(20.6,22.5,33),(35.5,37.7,33),(41.95,44.9,33),(45.2,48.8,34),(51.9,54.0,33),(60.2,62.0,33),(69.5,71.0,33),(75.95,77.1,32),(92.1,93.6,32)): low(a,b,n)
riff(6.9,8.8,45,.11);riff(18.6,22.5,50,.09);riff(26.6,31.6,50,.10,st*2);riff(39.3,41.8,50,.12);riff(50.4,53.0,50,.11,st*2);riff(66.4,69.3,45,.10);riff(77.3,82.2,45,.12);riff(82.3,85.2,50,.08);riff(96.1,98.4,45,.13)
groove(8.87,14.2,st,(38,34),'bksta',.8);groove(14.25,18.5,st,(33,31),'bksh',1.);groove(22.6,25.2,st,(33,),'bkst',.95);groove(26.55,31.66,st,(38,38,34,36),'bksht',1.);groove(31.66,35.4,st,(41,38),'bksha',1.);groove(35.45,39.2,st,(33,),'bt',.9);groove(39.28,41.85,st,(38,),'bkt',.8);groove(45.13,48.9,st,(34,),'bksth',1.1);groove(50.38,53.04,st,(38,34),'bksha',1.25)
groove(54.92,59.1,st,(41,38,33,36),'bksha',1.2);groove(62.14,66.3,st,(38,34),'bkst',1.);groove(64.7,66.3,st,(38,),'ha',.9);groove(66.36,69.4,st,(33,),'bt',.8);groove(71.12,73.7,st,(38,),'bt',.8);groove(82.27,85.2,st,(38,),'bkt',.8);groove(85.23,89.55,st,(41,38),'bksta',1.);groove(89.58,92.0,st,(38,34),'bkst',1.05);groove(93.68,95.2,st,(41,),'bksha',1.1)
for a,b,r in((.1,2.9,.72),(2.95,4.4,.5),(35.5,37.8,.62),(42.0,45.0,.72),(45.2,48.9,.5),(53.0,54.8,.42),(59.3,62.0,.6),(75.95,77.1,.55),(92.1,93.6,.62)):
    T=a
    while T<b: add(mus,heart(),T,.75);T+=r
cutfx()
click=lambda:noise(.05,1500,7000)*np.exp(-q(.05)*90)
cloth=lambda d=.18:noise(d,900,4200)*np.sin(np.pi*q(d)/d)**2
wood=lambda:(np.sin(tau*(170-60*q(.16))*q(.16))+.5*noise(.16,300,1800))*np.exp(-q(.16)*34)
thud=lambda:(np.sin(tau*(95-40*q(.25))*q(.25))+.35*fl(nz(.25),500))*np.exp(-q(.25)*17)
creak=lambda d,f=95:(noise(d,90,500)+.25*np.sin(tau*(f+16*np.sin(tau*3*q(d)))*q(d)))*np.sin(np.pi*q(d)/d)
scrape=lambda d=.13:(noise(d,1800,6500)+.5*np.sin(tau*2600*q(d))*noise(d,60,300))*np.sin(np.pi*q(d)/d)
stone=lambda:noise(.09,500,2600)*np.exp(-q(.09)*48)
def waves(a,b,g=.2):
    k=q(b-a);add(fx,env(noise(b-a,160,1100)*(.55+.45*np.sin(tau*.42*k-1))+.35*noise(b-a,1200,5000)*(.5+.5*np.sin(tau*.42*k-.4))**2,.12,.12),a,g)
def wind(a,b,g=.12): k=q(b-a);add(fx,env(noise(b-a,250,900)*(.6+.4*np.sin(tau*.6*k)),.2,.2),a,g)
def siren(a,b,g=.09):
    k=q(b-a);f=520+230*np.sin(tau*.55*k-1.2);add(fx,env(fl(np.sign(np.sin(tau*np.cumsum(f)/sr))+np.sin(tau*np.cumsum(f*1.01)/sr),1900),.1,.2),a,g,.2)
def foot(a,b,r,g,hard=1):
    T=a;i=0
    while T<b: add(fx,fl(nz(.09),700)*np.exp(-q(.09)*55),T,g,.25*(-1)**i);add(fx,noise(.03,1800,5500)*np.exp(-q(.03)*140),T+.012,g*.25*hard,.25*(-1)**i);T+=r;i+=1
# ---- hook
s=0;hit(.04,.75);add(fx,click(),.03,.8);foot(.0,.5,.24,.7);[add(fx,metal(1.5,.2),s+x,.07,.4) for x in(.5,.62)];add(fx,cloth(.4),s+.6,.2);[add(fx,fl(nz(.9),420)*np.sin(np.pi*q(.9)/.9)**2,x,.22,-.3) for x in(.5,2.0,3.3)]   # "breathing"
s=S['a_sleep'];add(fx,cloth(),s+1.05,.4);swell(S['a_fall'],1.1,.26)
s=S['a_fall'];add(fx,whoosh(.4),s+.28,.6);hit(s+.70,.95,30);add(fx,wood(),s+.70,1.5);[add(fx,wood(),s+x,g) for x,g in((1.02,.7),(1.24,.4),(1.38,.25))];[add(fx,stone(),s+.78+i*.09,.35,.3*(-1)**i) for i in range(5)]
s=S['a_fake'];add(fx,braam(38,.8),s+.02,.35)
s=S['a_gone'];swell(s+1.0,.9,.18);wind(s+.6,s+2.0,.25);add(fx,boom(1.4),s+1.0,.75)
# ---- the rock
s=S['b_island'];waves(s,S['c_morris'],.22);horn(s+.15,.30);horn(S['b_bay']+.3,.24);[add(fx,sum(np.sin(tau*(1500+500*np.sin(tau*9*q(.22)+p))*q(.22))*np.sin(np.pi*q(.22)/.22) for p in(0,1)),S['b_bay']+x,.05,pn) for x,pn in((.5,.5),(.85,-.4),(1.7,.3))]
s=S['b_bay'];hit(s+1.45,.55,38)
s=S['b_water'];waves(s,s+2.35,.35);[add(fx,bell(880,1.),s+x,.10,.3) for x in(.3,1.2,1.9)];[add(fx,fl(nz(.6),900)*np.exp(-q(.6)*6),s+x,.5) for x in(.6,1.5)]
s=S['b_tower'];add(fx,metal(1.2,.25),s+.4,.18);add(fx,click(),s+1.2,.3)
s=S['c_vent'];[add(fx,stone(),s+.5+i*.13,.40*(1-.03*i),.3*(-1)**i) for i in range(11)];[add(fx,scrape(),s+.5+i*.37,.12) for i in range(3)]
s=S['c_trio'];[add(fx,metal(1.3,.2),s+.05+i*.78,.13,-.4+.4*i) for i in range(3)]
s=S['c_spoon'];hit(s+.36,.6,33);add(fx,bell(2637,1.2),s+.50,.16);add(fx,bell(3951,1.),s+.54,.08);add(fx,scrape(.3),s+.30,.12)
s=S['c_dig'];[add(fx,scrape(),s+.05+i*.15,.26,.3*(-1)**i) for i in range(12)];[add(fx,stone(),s+.2+i*.21,.25) for i in range(8)]
s=S['d_hole'];add(fx,thud(),s+.55,.9);add(fx,stone(),s+.72,.8);hit(s+.95,.6,31);[add(fx,stone(),s+1.0+i*.08,.3,.3*(-1)**i) for i in range(5)]
s=S['d_climb'];[add(fx,metal(.9,.3),s+.05+i*.24,.16,.3*(-1)**i) for i in range(4)]
s=S['e_sew'];[add(fx,cloth(.16),s+.1+i*.39,.22,.3*(-1)**i) for i in range(5)];[add(fx,click(),s+.25+i*.39,.12) for i in range(4)]
s=S['e_coats'];[add(fx,cloth(.25),s+.05+i*.25,.24,.5*(-1)**i) for i in range(5)];add(fx,boom(1.),s+.6,.5);add(fx,bell(1568,.8),s+.62,.10)
# ---- doubles
s=S['f_patrol'];foot(s,s+2.3,.31,1.1);[add(fx,metal(1.5,.13),s+.2+i*.62,.09,.4) for i in range(4)];add(fx,click(),s+.05,.5)
s=S['f_double'];add(fx,braam(38,1.),s+.8,.3)
s=S['f_make'];add(fx,thud(),s+.20,.9,-.3);add(fx,thud(),s+.56,.9,.3);add(fx,cloth(.2),s+.75,.3)
s=S['f_hair'];[add(fx,scrape(.07),s+i*.35+.05,.35,.4) for i in range(4)];[add(fx,metal(3.,.08),s+i*.35+.1,.12,.4) for i in range(4)];swell(s+.80,.8,.16);add(fx,boom(1.),s+.80,.55)
# ---- the night
s=S['g_lights'];foot(s,s+1.9,.31,.6);[(add(fx,thud(),s+1.02+i*.13,.9,0),add(fx,metal(.7,.5),s+1.02+i*.13,.18)) for i in range(4)]
s=S['g_eyes'];hit(s+.40,.6,33);add(fx,cloth(.25),s+.75,.25)
s=S['h_west'];[add(fx,scrape(.16),s+.1+i*.21,.22,.2*(-1)**i) for i in range(8)];[add(fx,thud(),s+.2+i*.42,.5) for i in range(4)]
s=S['h_west2'];[add(fx,scrape(.14),s+.08+i*.18,.24) for i in range(7)];[add(fx,stone(),s+.1+i*.2,.3) for i in range(6)]
s=S['h_wait'];add(fx,boom(1.4),s+.62,.6)
s=S['i_wall'];add(fx,cloth(.5),s+.02,.5);[add(fx,scrape(.1),s+.1+i*.14,.15) for i in range(4)]
s=S['i_pipes'];[add(fx,metal(.9+.15*(i%3),.3),s+.03+i*.13,.17,.4*(-1)**i) for i in range(7)]
s=S['i_roof'];add(fx,metal(.6,.8),s+.10,.45);add(fx,creak(.3),s+.02,.5);wind(s,S['j_shore'],.22)
s=S['i_sound'];foot(s,s+.55,.2,.5);[add(fx,metal(1.9,.35),s+x,g) for x,g in((.52,.75),(.75,.42),(.93,.25),(1.07,.15))]
s=S['j_shore'];waves(s,S['k_west'],.26);foot(s,s+1.1,.17,.8,.3)
s=S['j_pump'];[add(fx,noise(.15,300,2200)*np.sin(np.pi*q(.15)/.15),s+.02+i*.165,.34,-.3) for i in range(8)];add(fx,creak(.8,140),s+.2,.2)
s=S['j_row'];[add(fx,fl(nz(.4),1300)*np.sin(np.pi*q(.4)/.4)*np.exp(-q(.4)*3),s+.1+i*.60,.6,.3*(-1)**i) for i in range(3)];horn(s+.5,.22,1.6)
s=S['k_west'];add(fx,metal(.6,.7),s+.12,.3);wind(s,S['l_beds'],.24);add(fx,braam(31,1.2),s+1.45,.25)
s=S['k_gone'];waves(s,s+.96,.28);add(fx,boom(1.4),s+.06,.6)
# ---- the hunt
s=S['l_beds'];[(add(fx,boom(.9),s+x,.7),add(fx,braam(33+i,.6),s+x,.3)) for i,x in enumerate((.10,.42,1.02))];add(fx,whoosh(.5),s+1.35,.6);hit(s+1.85,.6,30)
siren(s+1.2,S['m_finds'],.10);s=S['l_hunt'];waves(s,s+1.7,.25);k=q(1.7);add(fx,env(fl(np.sign(np.sin(tau*62*k))*(.7+.3*np.sin(tau*11*k)),420),.1,.2),s,.25)
s=S['m_finds'];[(add(fx,thud(),s+x,1.1),add(fx,wood(),s+x,.5)) for x in(.33,1.23,1.93)]
s=S['m_men'];[(add(fx,click(),s+.55+i*.22,.9,-.4+.4*i),add(fx,thud(),s+.55+i*.22,.6,-.4+.4*i)) for i in range(3)];swell(s+1.4,1.2,.12)
s=S['n_fbi'];[add(fx,click(),s+.2+i*.11+.03*(i%3),.16,.5) for i in range(18)]
s=S['n_stamp'];swell(s+1.30,1.2,.2);add(fx,thud(),s+1.40,2.2);add(fx,wood(),s+1.40,1.4);add(fx,boom(1.6),s+1.40,1.)
s=S['n_isit'];add(fx,cloth(.5),s+.12,.35);add(fx,creak(.6,70),s+.1,.4)
s=S['o_letter'];add(fx,whoosh(.4),s+.75,.4);add(fx,thud(),s+1.13,.8);add(fx,bell(1318,1.4),s+1.15,.12)
s=S['o_read'];[add(fx,noise(.07,2500,8000)*np.sin(np.pi*q(.07)/.07),s+.05+i*.085,.10,.3*np.sin(i)) for i in range(24)];add(fx,braam(33,1.4),s+1.75,.30)
s=S['o_expert'];[(add(fx,bell(f,.7),s+x,.13),add(fx,boom(.6),s+x,.35)) for x,f in((.08,1046),(.53,698))]
# ---- the tides
s=S['p_tide'];waves(s,S['q_marsh'],.12);[add(fx,tick(2400 if i%2 else 1900),s+i*.27,.30,.2*(-1)**i) for i in range(16)]
s=S['p_path'];[add(fx,sum(bell(f,2.2)*g for f,g in((262,.6),(392,.4),(523,.3))),s+.55+i*.62,.17) for i in range(2)];swell(s+1.9,1.4,.2);[add(fx,bell(m(n),1.6),s+1.92+i*.05,.09) for i,n in enumerate((77,81,84))]
s=S['q_marsh'];foot(s+.1,s+1.,.3,.4);add(fx,braam(33,1.4),s+.55,.4)
# ---- the question
s=S['r_bay'];k=q(1.6);add(fx,env(fl(nz(1.6),260),.05,.2),s,1.1);[add(fx,np.sin(tau*np.cumsum(300+500*q(.08)/.08*(1+.2*(i%3)))/sr)*np.sin(np.pi*q(.08)/.08),s+.1+i*.13,.12,.4*(-1)**i) for i in range(11)]
s=S['r_beat'];waves(s,s+1.5,.22);[add(fx,bell(m(n),2.4),s+.05,.07) for n in(77,81,84,89)];swell(S['r_wink'],1.2,.24)
s=S['r_wink'];add(fx,boom(1.4),s+.42,1.1);add(fx,cloth(.12),s+.40,.4);add(fx,braam(38,.7),s+.44,.3);add(fx,bell(2637,1.),s+3.0,.24);add(fx,bell(3520,.9),s+3.06,.15)
T=s+.9
while T<s+3.1: add(mus,heart(),T,.7);T+=.55
# close-up of the frozen men; morning torch; real drop-outs in front of every reveal
add(fx,braam(34,.7),S['i_sound']+1.12,.35)
master(S['r_wink']+3.25,[(4.10,5.10,.05),(5.70,6.42,.10),(24.95,25.52,.05),(26.10,26.55,.45),(28.62,28.93,.10),(41.45,41.95,.30),(43.45,44.18,.06),(50.02,50.38,.15),(52.70,53.02,.20),(53.66,53.74,.25),(54.12,54.92,.18),(60.85,61.18,.05),(74.72,75.08,.10),(76.85,77.18,.12),(80.75,81.05,.15),(91.6,92.08,.25),(95.30,95.61,.12),(96.0,96.14,.1),(5.10,5.62,1.35),(6.50,6.86,1.4),(25.54,26.05,1.5),(28.95,29.6,1.3),(44.20,44.8,1.6),(53.54,53.66,1.5),(61.24,61.9,1.4),(75.10,75.7,1.25),(95.62,96.0,.55)])
