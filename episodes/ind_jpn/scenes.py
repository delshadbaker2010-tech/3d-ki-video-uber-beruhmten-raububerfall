"""India vs. Japan, a friendly debate on the 3D flag map: the 4.5 km freight train (2025) and the train that left 20 seconds early (2017), soldiers, tanks, submarines, an ocean in between, everybody in the same group chat, and the elephant India sent to the children of Tokyo in 1949. The line about nuclear weapons is quiet and shows only paper lanterns on water. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;_gj=_load('ger_jpn','ger_jpn/scenes.py');station=_gj.station;clock=_gj.clock;trn=_gj.trn;am=_load('usa_mexico','usa_mexico/scenes.py').am;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
NAT.update(ind=('owg',0),kd1=('sss',0),kd2=('yyy',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);NDT=lambda:mat('ndt',(1,.55,.12),.4,emit=2.3);JPT=lambda:mat('jpt',(1,.90,.90),.4,emit=2.1)
def ind(loc,rz=0,mood='smirk',k=1.):
    """India: orange, white and green jumper, blue cricket cap, moustache"""
    c=nat('ind',loc,rz,mood,k);nohair(c);H=c.head;h=mat('inh',(.022,.014,.010),.45);hair0(H,h);b=mat('ccp',(.02,.12,.50),.8,noise=14);sph((0,.03,.60),(.385,.365,.27),b,H,seg=36);o=sph((0,-.36,.60),(.27,.24,.035),b,H,seg=28);o.rotation_euler=(.18,0,0);sph((0,.03,.865),(.035,)*3,mat('cbt',(1,.45,.05),.7),H,seg=12);people.moustache(H,h,1.0);return c
A_=dict(n='India',t='INDIA',h=.50,flag=('in',{'disc':(80.5,21.8,1.)}),f=ind,at=(77.2,30.6),view=(80.5,19.5,7.0,.80,.04),num=(68.0,14.5),col=NDT,pc='o',tk=(.27,.26,.12),k=.62,win=3.1)
B_=dict(n='Japan',t='JAPAN',h=.50,flag=('jp',dict(main=4,disc=(138.2,36.3,1.75))),f=jpn,at=(139.2,39.2),view=(137.5,35.0,5.2,.80,-.05),num=(146.3,36.8),col=JPT,pc='w',tk=(.20,.25,.17),k=.52,win=2.6)
D=Duel(A_,B_,(58,156,-6,50),.14,26.,((80,29.6,.10),(83,28.6,.13),(86,27.9,.14),(89,27.9,.12)))
# ================================================================ HOOK: two trains
def a_train():
    daysky((.30,.55,.90));box((0,10,-.05),(60,50,.1),mat('fld',(.34,.36,.10),.95,noise=8),None,bev=0);g=mat('tre',(.05,.20,.05),.95,noise=8);[(cap((x,y,0),(x,y,.9),.07,OAK(),None),sph((x,y,1.35),(.62,.62,.52),g,None,seg=18)) for x,y in((-3.4,7),(-1.2,8.4),(2.2,7.6),(4.4,9),(0.4,10.5),(-5.5,9.5))];box((0,3.0,.03),(60,1.5,.12),mat('bal',(.16,.15,.14),.95,noise=14),None,bev=.03);[box((0,3.0+d*.40,.13),(60,.06,.08),STEEL(),None,bev=.01) for d in(-1,1)];TR=emp((0,3.0,.15));C=[mat('cn%d'%i,c,.55) for i,c in enumerate(((.55,.09,.05),(.06,.20,.42),(.62,.34,.06),(.10,.32,.14)))];bk=mat('whl',(.02,.02,.025),.6);r=random.Random(5)
    def eng(x): box((x,0,.72),(1.7,.92,1.05),mat('eng',(.75,.25,.04),.45),TR,bev=.06);box((x,0,.62),(1.72,.94,.16),WHT(),TR,bev=.01);box((x+.50,-.47,1.0),(.42,.02,.28),BLK(),TR,bev=0);box((x+.86,0,1.0),(.03,.66,.28),BLK(),TR,bev=0);[sph((x+.87,d*.28,.55),(.03,.08,.08),mat('hdl',(1,.95,.7),.3,emit=12),TR,seg=10) for d in(-1,1)];[cyl((x+a,-.42,.14),.15,.08,bk,TR,(pi/2,0,0)) for a in(-.55,-.2,.2,.55)]
    eng(0);eng(-1.85)
    for i in range(40): x=-3.65-1.72*i;box((x,0,.66),(1.58,.86,.92),C[r.randrange(4)],TR,bev=.03);box((x,0,.24),(1.66,.80,.10),bk,TR,bev=0);[cyl((x+a,-.42,.14),.14,.08,bk,TR,(pi/2,0,0)) for a in(-.5,.5)]
    a=ind((-.10,1.05,0),0,'flat',.90);H=hud(('ONE TRAIN...',.34,INK(),.05,.92),('4.5 KM LONG!!',.33,RDK(),.98,3.40),('WHERE DOES IT END?!',.22,INK(),3.48,5.25),('INDIA!',.52,RDK(),5.32,99),y=1.0)
    def u(p,t):
        TR.location=(3.2+9.6*t,3.0,.15+.008*sin(t*40));w=3.45<t<5.3
        (a.pose(la=(.4,.1),ra=(1.5,.15),le=.3,re=.1,brow=.5,look=(.8*sin(t*5),.1)) if t<3.4 else a.pose(la=(2.9,.25),ra=(.9,.7),le=.1,re=1.2,brow=.9,look=(-.9,.2)) if w else a.pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.5,re=1.5,brow=.5,look=(0,0)));a.root.rotation_euler=(0,0,-.55*(1 if w else 0));a.idle(1.);a.mouth('open' if w or t<1.2 else 'grin');titles(H,t)
        camh(mix(mix((2.6,-.6,.5),(1.3,-2.4,1.5),ease(t/1.3)),(0,-2.9,1.6),sm(3.2,3.7,t)),mix((.8,2.9,.9),(0,1.6,1.50),ease(t/1.2)),27,t,.014)
    return u
def a_jap():
    station(mat('rf1',(.70,.08,.10),.6),'');e=trn(None,.82,(.86,.88,.92),(.05,.20,.60));j=jpn((-.58,-.05,.50),.25,'flat',.84);ck,h=clock((.88,.9,2.15),.62);S=sweat(j);P=[jpn((x,.9+.5*i,.50),.15,'flat',.70) for i,x in enumerate((-1.0,-1.35))];H=hud(('IN JAPAN...',.34,INK(),.08,1.02),('ONE TRAIN LEFT...',.255,INK(),1.10,1.84),('20 SEC EARLY!!',.30,RDK(),1.90,3.24),('"SO SORRY!"',.38,INK(),3.30,4.28),('TO EVERYBODY!!',.30,RDK(),4.34,99),y=1.0)
    def u(p,t):
        y=2.0 if t<1.55 else 2.0-9*(t-1.55)**1.6;e.location=(.22,y,.03);hid(e,y<-9);b=sm(3.25,3.5,t);q=.5+.5*sin((t-3.3)*9);pn=1.75<t<3.3
        for i,c in enumerate([j]+P): c.pose(la=(2.4,.3) if pn else (.2,.05),ra=(2.4,.3) if pn else (.2,.05),le=.4,re=.4,brow=.9 if t>1.75 else .1,lean=(.28+.34*q)*b,look=(.8,0) if t<3.25 else (0,-.3));c.idle(1.);c.mouth('open' if pn or (b>.5 and i==0 and q<.5) else 'flat')
        drip(S,t if t>1.8 else -9);[setattr(x.rotation_euler,'y',a) for x,a in zip(h,(1.2,-.08,-2*pi/3+t*.105))];titles(H,t);camh(mix(mix((.5,-2.3,1.3),(.05,-2.9,1.7),ease(t/1.4)),(-.25,-2.9,1.6),sm(3.1,3.5,t)),mix((0,.9,1.6),(-.10,.6,1.80),ease(t/1.3)),28,t,.008+.05*math.exp(-abs(t-1.95)*5))
    return u
def b_vs(): return D.vs(.06,.66,.50)
def b_who(): return D.who()
def b_tea():
    W_((.16,.07,.04),.8,(.72,.40,.20));floor((.30,.15,.08),.5);a=ind((-.66,.85,0),.35,'smirk',.94);b=jpn((.66,.85,0),-.35,'smirk',.94);cyl((0,.55,.62),.46,.06,OAK(),None,bev=.02);cyl((0,.55,.30),.07,.60,OAK(),None);CU=[]
    for d,m,l in((-1,mat('cpa',(.75,.32,.08),.4),mat('chi',(.50,.24,.08),.3)),(1,mat('cpb',(.10,.28,.18),.4),mat('grt',(.25,.42,.06),.3))): e=emp((d*.22,.42,.66));cyl((0,0,.09),.085,.18,m,e,r2=.105,bev=.01);cyl((0,0,.178),.092,.01,l,e);CU.append(e)
    SM=[sph((0,0,-9),(.04,)*3,mat('stm',(.95,.93,.9),.95,alpha=.35),None,seg=10) for _ in range(8)];HE=[heart_(None,.26,RED()) for _ in range(5)];B=[]
    for i,(x,z,s_) in enumerate(((-.60,.50,'INDIA W'),(.55,.72,'JAPAN BRO'),(-.52,.98,'WHO WINS??'),(.58,1.20,'ANSWER US'),(-.05,.30,'???'))): e=emp((x*.62,-.35,z));box((0,0,0),(.74,.03,.19),mat('bub%d'%(i%2),((.92,.93,.95),(.10,.55,.25))[i%2],.5),e,bev=.02);text(s_,(0,-.022,-.03),.085,BLK(),e,ext=.002);B.append((e,1.72+.16*i))
    light((-2.6,-3,3.6),(0,.8,1.3),460,.6,(1,.82,.60));light((2.6,-2.6,2.6),(0,.8,1.3),230,.6,(.75,.80,1));H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.80),('FRIENDS!',.46,Y_(2.3),.86,1.62),('CHAT NEEDS ANSWERS',.215,RG(),1.68,99),y=1.0)
    def u(p,t):
        o=t>1.68
        for i,x in enumerate(SM): g=(t*.8+i/8)%1;x.location=((-1,1)[i%2]*.22+.04*sin(g*8+i),.42,.88+.42*g);x.scale=(.018+.03*g,)*3
        for i,x in enumerate(HE): g=(t-.85-.10*i)/1.1;x.location=(-.36+.18*i,.75,2.0+.55*g) if 0<g<1 else (0,0,-9)
        for c,d in((a,1),(b,-1)): (c.pose(**{('ra' if d>0 else 'la'):(1.25,-.25),('la' if d>0 else 'ra'):(.3,.1)},le=.7,re=.7,brow=.4,look=(d*.6,-.1)) if not o else c.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9,look=(d*.1,-.5)));c.idle(1.);c.mouth('grin' if not o else 'open')
        for e,d in B: e.scale=(pops(t,d,9)+.001,)*3
        titles(H,t);camh(mix((-.9,-2.1,1.2),(.05,-2.9,1.55),ease(t/1.1)),(0,.8,1.45),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.24),[dict(i=1,t=0,tt=[('JAPAN',.50,JPT(),1.40,3.36)],kind='pawn',n=9,d=.17,ps=.30,ts=1.55,dt=.08,vals=['100,000','200,000','250,000'],tv=2.20,ns=.27,ne=3.40),dict(i=0,t=3.52,tt=[('INDIA',.50,NDT(),3.52,5.95)],kind='pawn',n=46,d=.26,ps=.40,ts=3.9,dt=.03,vals=['500,000','1,000,000','1,400,000'],tv=4.55,ns=.28,ne=6.0)],(6.12,'1 : 0',.70,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.16),[dict(i=1,t=0,tt=[('JAPAN',.50,JPT(),1.25,2.48)],kind='tank',n=5,d=.24,k=.44,ts=1.35,dt=.10,vals=['200','400','500'],tv=1.80,ns=.40,ne=2.52),dict(i=0,t=2.62,tt=[('INDIA',.50,NDT(),2.62,3.96)],kind='tank',n=34,d=.32,k=.52,ts=2.75,dt=.025,vals=['1,000','2,500','4,000'],tv=2.95,ns=.46,ne=4.0)],(4.05,'2 : 0',.70,0))
def e_sub(): return D.count(('OR IS IT?!',.42,RG(),.05,.78),[dict(i=0,t=0,tt=[('ROUND 3: SUBS',.29,Y_(2.3),.86,2.12),('INDIA',.50,NDT(),2.18,3.08)],kind='sub',n=19,k=.80,ts=2.0,dt=.03,org=(84.5,15.5,4,2.9,1.9),vals=['5','12','19'],tv=2.45,ns=.52,ne=3.10),dict(i=1,t=3.14,tt=[('JAPAN',.50,JPT(),3.14,5.02),('SURPRISE!!',.40,RG(),5.08,5.78)],kind='sub',n=25,k=.66,ts=3.5,dt=.03,org=(142.5,32.6,5,2.0,1.4),vals=['10','18','25'],tv=4.05,ns=.46,nz=.35,ne=5.0)],(5.85,'2 : 1',.70,1))
# ================================================================ STRATEGY: the ocean
def g_sea():
    M=D.map();F=D.figs(M,1.);av=[M.P(*q['at'],M.top) for q in D.S];G_=M.grid('India',.30,av,.42);random.Random(4).shuffle(G_);TK=[]
    for v in G_[:26]: o=emp(v);tank2(o,mat('tkInd',A_['tk'],.6),.065,1);TK.append((o,v))
    PT=[M.P(lo,la,.05) for lo,la in((81.5,12.5),(88,8),(95,6.2),(99.5,4.3),(103.6,1.0),(106.5,5),(111,11),(118,20),(126,27),(134.5,32.6))];L=[0]
    for p_,q_ in zip(PT,PT[1:]): L.append(L[-1]+(q_-p_).length)
    def at(f): s=min(max(f,0),.9999)*L[-1];j=max(k for k in range(len(L)-1) if L[k]<=s);return PT[j].lerp(PT[j+1],(s-L[j])/(L[j+1]-L[j]))
    dm=mat('dsh',(1,.8,.1),.5,emit=2.2);DS=[sph(at((i+.5)/34),(.045,.045,.02),dm,None,seg=8) for i in range(34)];a=D.V(M,0,1.05);far=(M.P(108,17,0),14.2,.95,0);H=hud(('THE STRATEGY',.31,Y_(2.3),.05,.88),('INDIA HAS NUMBERS',.235,NDT(),.95,2.05),('SMALL PROBLEM...',.27,WE(2.),2.12,3.98),('THOUSANDS OF KM!!',.245,RG(),4.04,99),y=1.0)
    def u(p,t):
        for i,(o,v) in enumerate(TK): o.scale=(pops(t,.9+.02*i,9)+.001,)*3;o.location=v+Vector((0,0,.06*abs(sin(t*9+i))*(t<2.2)))
        yes(F[0]) if t<2.1 else F[0].pose(la=(.9,.7),ra=(.9,.7),le=1.3,re=1.3,brow=.9);F[1].pose(la=(.3,.1),ra=(2.4+.3*sin(t*12),.2),le=.3,re=.3,brow=.5);[c.idle(1.) for c in F];F[0].mouth('open' if t<2.1 else 'flat');F[1].mouth('grin')
        for i,o in enumerate(DS): o.scale=(.05*pops(t,3.9+.035*i,9)+.0001,)*3
        titles(H,t);v=fly((a[0],a[1]*(1.4-.4*ease(t/1.0)),a[2],a[3]),far,(t-3.55)/.75,2.);look(*v,t=t,amt=.008)
    return u
def g_swim():
    s=seaday(.08);T=emp((.42,1.5,0));tank2(T,mat('tkb',(.27,.26,.12),.6),.62,1);a=ind((-.62,.62,-9),.3,'open',.80);rg=emp((0,0,0));tor((0,0,0),.40,.115,mat('rng',(.95,.30,.05),.4),rg);[box((.40*cos(x),.40*sin(x),0),(.15,.15,.245),WHT(),rg,bev=.05,rot=(0,0,x)) for x in(0,pi/2,pi,3*pi/2)];BB=[sph((0,0,-9),(.06,)*3,mat('bbl',(.90,.96,1),.1,alpha=.55),None,seg=12) for _ in range(14)];H=hud(("TANKS CAN'T SWIM!!",.245,RDK(),.04,99),y=1.0)
    def u(p,t):
        s.set(t);h=s.h(.1,1.5,t);k=max(0,t-.35);T.location=(.42,1.5,.10+h-.95*ease(k/2.0));T.rotation_euler=(.50*ease(k/1.0),.10*sin(t*6),.3);z=s.h(-.62,.62,t);a.root.location=(-.62,.62,-.62+z);a.root.rotation_euler=(.05*sin(t*3),.08*sin(t*2.3),.3);rg.location=(-.62,.62,.12+z);(a.pose(la=(1.9,.6),ra=(1.9,.6),le=.5,re=.5,brow=.9,look=(.7,.2)) if t<.95 else a.pose(la=(1.3,.9),ra=(1.3,.9),le=1.0,re=1.0,brow=.2,lid=.4,look=(0,0)));a.idle(1.);a.mouth('open' if t<.95 else 'flat')
        for i,x in enumerate(BB): g=(t*1.6+i/14)%1;x.location=(.42+.45*sin(i*2.4),1.35+.3*cos(i*1.7),.05+h+.28*g) if t>.5 else (0,0,-9);x.scale=(.05+.06*g,)*3
        titles(H,t);camh(mix((.8,-2.0,1.0),(0,-2.7,1.55),ease(t/.7)),(-.05,1.1,1.05),27,t,.010)
    return u
# ================================================================ PARTNERS
def h_call():
    W_((.03,.04,.10),.7);floor((.07,.09,.18),.4);b=jpn((-.86,.70,0),.3,'smirk',.86);m=am((0,1.15,0),0,'smirk',.96,True);a=ind((.86,.70,0),-.3,'smirk',.86);[handset(c,1,False) for c in(a,b,m)];L=[light((x,-1.0,4.2),(x,.8,.9),0,.25,(1,.94,.82),'SPOT',.62) for x in(-.86,0,.86)];light((0,-3.4,2.4),(0,.8,1.3),190,.8,(.6,.72,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.74),('JAPAN CALLS...',.27,JPT(),.80,1.36),('AMERICA!',.44,mat('amt',(.45,.65,1),.4,emit=2.3),1.42,1.90),('INDIA CALLS...',.27,NDT(),1.96,2.80),('...AMERICA?',.38,mat('amt',(.45,.65,1),.4,emit=2.3),2.86,99),y=1.0)
    def u(p,t):
        for l,on in zip(L,(t<2.1 or t>2.8,1.35<t<2.1 or t>2.8,t>1.9)): l.data.energy=620 if on else 40
        for c,d,x,y in((b,1,.75,1.95),(a,-1,1.95,2.8)): on=x<t<y;c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.4 if t<2.85 else .95,look=(0,.2) if t<2.85 else (d*.9,0));c.idle(1.);c.mouth('open' if on and sin(t*14)>0 else 'flat')
        m.pose(la=(.4,.1) if t<2.85 else (1.2,.8),ra=(2.05,-.30),le=.4 if t<2.85 else 1.2,re=1.95,brow=.3);m.idle(1.);m.mouth('grin' if 1.4<t<2.85 else 'flat');titles(H,t);z=sm(2.7,3.0,t);cx=mix(-.72,.72,sm(1.75,2.0,t));camh(mix((cx-.15,-2.2,1.5),(0,-3.5,1.65),z),mix((cx*.95,.8,1.45),(0,.8,1.42),z),27,t,.007)
    return u
def h_chat():
    W_((.10,.05,.20),.8,(.45,.18,.40));floor((.16,.08,.26),.4);P=emp((0,1.5,1.72));P.scale=(1.16,)*3;box((0,0,0),(1.42,.14,2.42),BLK(),P,bev=.10);box((0,-.075,0),(1.28,.01,2.24),mat('wsc',(.80,.86,.92),.5,emit=.5),P,bev=.02);box((0,-.085,.98),(1.28,.012,.28),mat('whd',(.02,.30,.22),.5,emit=.3),P,bev=0);text('THE GROUP CHAT',(0,-.095,.95),.105,WE(1.6),P,ext=.002);B=[]
    for s_,x,z,c,d in(('JAPAN: HELP!',-.13,.66,(.95,.95,.96),.10),('INDIA: HELP!',.13,.36,(.62,.92,.58),.40),('USA: ...',-.13,.06,(.95,.95,.96),.72),("AUSTRALIA: G'DAY",.10,-.24,(.62,.92,.58),1.02)): e=emp((x,-.10,z),P);box((0,0,0),(1.02,.02,.24),mat('cb%d'%int(c[0]*100),c,.5,emit=.35),e,bev=.03);text(s_,(0,-.016,-.032),.112,INK(),e,ext=.002);B.append((e,d))
    b=jpn((-.72,.50,0),.3,'flat',.70);a=ind((.72,.50,0),-.3,'flat',.70);light((-2.4,-3,3.6),(0,.9,1.3),460,.6,(1,.85,.72));light((2.6,-2.6,2.6),(0,.9,1.3),260,.6,(.70,.75,1));H=hud(('SAME GROUP CHAT!!',.245,Y_(2.3),.05,1.42),('AWKWARD!!',.44,RG(),1.48,99),y=1.05)
    def u(p,t):
        for e,d in B: e.scale=(pops(t,d,9)+.001,)*3
        o=t>1.48
        for c,d in((b,1),(a,-1)): (c.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9,look=(d*.3,.4)) if not o else c.pose(la=(.4,.1),ra=(2.3,-.2),le=.4,re=1.7,brow=.6,look=(-d*.8,-.1)));c.root.rotation_euler=(0,0,d*.3-(d*.7 if o else 0));c.idle(1.);c.mouth('open' if not o else 'flat')
        P.rotation_euler=(0,.02*sin(t*3),0);titles(H,t);camh(mix((0,-1.6,1.9),(0,-3.0,1.55),ease(t/.7)),mix((0,1.5,1.8),(0,1.0,1.55),ease(t/.7)),27,t,.007)
    return u
# ================================================================ PLOT TWIST: 1949
class Ele:
    """friendly elephant, nose toward -y"""
    def __init__(s,k=1.,small=False):
        s.e=emp((0,0,0));s.e.scale=(k,)*3;g=mat('elg',(.36,.37,.42),.85,noise=10);d=mat('eld',(.62,.40,.42),.85);w=WHT();b=BLK();sph((0,.25,1.15),(.72,.95,.70),g,s.e,seg=36);s.L=[]
        for x,y in((-.38,-.35),(.38,-.35),(-.38,.85),(.38,.85)): q=emp((x,y,.85),s.e);cyl((0,0,-.42),.21,.86,g,q,bev=.05);[sph((a,-.17,-.80),(.06,.05,.05),mat('nal',(.80,.76,.68),.6),q,seg=8) for a in(-.10,0,.10)];s.L.append(q)
        s.H=emp((0,-.62,1.55),s.e);sph((0,-.10,.10),(.50,.46,.48),g,s.H,seg=34);s.E=[]
        for a in(-1,1): q=emp((a*.40,.02,.15),s.H);sph((a*.34,.0,-.05),(.40,.07,.46),g,q,seg=26);sph((a*.34,-.045,-.05),(.30,.05,.36),d,q,seg=24);s.E.append((q,a))
        for a in(-1,1): sph((a*.19,-.50,.20),(.10,.06,.115),mat('eyew',(.95,.95,.95),.12),s.H);sph((a*.18,-.555,.20),(.052,.022,.062),b,s.H);sph((a*.17+.02,-.575,.225),.014,mat('glint',(1,1,1),.2,emit=1.5),s.H);cap((a*.20,-.45,-.18),(a*.24,-.72,-.24),.045,mat('tsk',(.92,.88,.76),.4),s.H)
        s.T=[];p=emp((0,-.50,-.02),s.H);r=.165
        for i in range(9): sph((0,0,0),(r,r,r*1.05),g,p,seg=18);s.T.append(p);q=emp((0,-.02,-.135),p);p=q;r*=.93
        cap((0,1.15,1.25),(0,1.32,.80),.035,g,s.e);rb=RED();tor((0,0,0),.30,.06,rb,emp((0,-.02,-.36),s.H)) if 0 else None
        bw=emp((0,-.05,.62),s.H);[sph((a*.15,0,0),(.15,.07,.11),rb,bw,rot=(0,a*.35,0)) for a in(-1,1)];sph((0,-.03,0),(.065,)*3,rb,bw)
    def up(s,t,walk=1.,lift=0.):
        for i,q in enumerate(s.L): q.rotation_euler=(.32*walk*sin(t*6+(0,pi,pi,0)[i]),0,0)
        s.e.rotation_euler=(0,.03*walk*sin(t*6),0);s.H.rotation_euler=(-.10*lift+.05*sin(t*3),0,.06*sin(t*2))
        for q,a in s.E: q.rotation_euler=(0,0,a*(-.35+.30*sin(t*5)))
        for i,q in enumerate(s.T): q.rotation_euler=(mix(.06,-.30,lift)+.05*sin(t*4+i*.5),.05*sin(t*3+i*.6),0)
def zoo(sky=True):
    daysky((.34,.58,.90));lawn((.20,.38,.10));g=mat('tre',(.05,.22,.06),.95,noise=8);[(cap((x,y,0),(x,y,1.3),.10,OAK(),None),sph((x,y,1.9),(.95,.9,.80),g,None,seg=20)) for x,y in((-3.3,8),(3.4,8.4),(-1.5,10.5),(1.6,11))];box((0,6.6,.9),(7,.2,1.8),mat('zwl',(.60,.56,.48),.9,noise=8),None,bev=.03)
def fence(y):
    w=mat('fnc',(.50,.30,.12),.85,noise=7);return [box((0,y,z),(6.4,.07,.10),w,None,bev=.02) for z in(.35,.68)]+[box((-2.8+.62*i,y-.05,.42),(.10,.08,.86),w,None,bev=.02) for i in range(10)]
def kids():
    K=[]
    for i,(x,n) in enumerate(((-.66,'jpn'),(.02,'kd1'),(.70,'kd2'))):
        if n=='jpn': c=jpn((x,.85,0),0,'smirk',.68)
        else:
            c=nat(n,(x,.85,0),0,'smirk',.68);nohair(c);h=mat('jph',(.018,.016,.030),.4);hair0(c.head,h);sph((0,-.05,.60),(.35,.33,.17),h,c.head,seg=26)
            if n=='kd1': [sph((d*.36,.10,.40),(.11,.11,.17),h,c.head,seg=16) for d in(-1,1)]
        K.append(c)
    return K
def i_kids():
    zoo();fence(2.6);K=kids();sg=emp((0,2.5,1.85));box((0,0,0),(1.50,.06,.56),WHT(),sg,bev=.03);text('ELEPHANT',(0,-.04,.07),.20,INK(),sg,ext=.004);X=text('NONE',(0,-.05,-.19),.18,RDK(),sg,ext=.004);[cap((d*.60,.02,-.25),(d*.60,.02,-1.85),.04,OAK(),sg) for d in(-1,1)];TB=emp((0,1.9,2.75));[sph(q,s_,mat('thk',(.96,.97,1),.9,alpha=.92),TB,seg=18) for q,s_ in(((0,0,0),(.52,.10,.34)),((-.36,0,-.05),(.28,.09,.24)),((.36,0,-.05),(.28,.09,.24)))];el=Ele(.25);el.e.parent=TB;el.e.location=(0,-.20,-.30);el.e.rotation_euler=(0,0,0)
    LT=[];r=random.Random(6);pp=PAP();rr=RED()
    for i in range(44): e=emp((0,0,-9));box((0,0,0),(.24,.015,.16),pp,e,bev=0);[cap((d*.115,-.010,.07),(0,-.012,-.01),.006,mat('inl',(.35,.30,.25),.8),e) for d in(-1,1)];sph((0,-.014,-.01),(.022,.008,.022),rr,e,seg=8);LT.append((e,r.uniform(-.9,.9),r.uniform(-.5,1.2),r.uniform(0,1.4),r.uniform(-3,3)))
    H=hud(('PLOT TWIST...',.33,INK(),.05,.80),('1949',.58,INK(),.88,1.56),('KIDS IN TOKYO',.29,INK(),1.62,2.70),('WANT AN ELEPHANT!',.235,RDK(),2.76,3.96),('SOLD OUT?!' if 0 else 'NONE.',.50,INK(),4.02,4.30),('HUNDREDS OF LETTERS!',.205,RDK(),4.38,99),y=1.0)
    def u(p,t):
        o=t>4.35;el.up(t,.6,.5);el.e.rotation_euler=(0,0,.5*sin(t*1.5));TB.scale=(pops(t,2.62,7)*(1-sm(3.15,3.3,t))+.001,)*3;X.scale=(pops(t,3.72,8)+.001,)*3
        for i,c in enumerate(K):
            (c.pose(la=(1.1,-.3),ra=(1.1,-.3),le=1.7,re=1.7,brow=.7,look=(0,.7)) if t<3.3 else c.pose(la=(.2,.05),ra=(.2,.05),le=.1,re=.1,brow=.95,lid=.25,lean=.14,look=(0,-.3)) if not o else c.pose(la=(2.6,.3),ra=(2.3+.3*sin(t*14+i),.2),le=.2,re=.2,brow=.6,look=(.3,.8)));c.idle(1.);c.mouth('grin' if t<3.3 else 'flat' if not o else 'open');c.root.location.z=.10*abs(sin(t*9+i))*o
        for e,x,dx,d,w in LT: g=(t-4.38-d)/1.3;e.location=(x*.9+dx*g*.9,.55+.9*g,1.1+2.5*g+.1*sin(g*9+w)) if 0<g<1.25 else (0,0,-9);e.rotation_euler=(.4*sin(g*5+w),.5*sin(g*4+w),.6*sin(g*3+w))
        titles(H,t);camh(mix(mix((-.9,-2.2,1.0),(.1,-2.9,1.45),ease(t/1.6)),mix((.1,-2.4,1.3),(0,-3.1,1.35),sm(4.2,4.6,t)),sm(3.0,3.4,t)),mix((0,1.1,1.25),(0,1.3,1.45),ease(t/1.5)),27,t,.006)
    return u
def i_send():
    zoo();E=Ele(1.05);K=kids();C=Conf(70,5,.9);fl=[flg(k,None,.55,1.5) for k in('jp','jp')];H=hud(('INDIA SENDS ONE!!',.245,RDK(),.25,1.66),('A REAL ELEPHANT!!!',.235,RDK(),1.72,99),y=1.05)
    [setattr(f[0],'location',(d*1.55,3.3,0)) for f,d in zip(fl,(-1,1))]
    def u(p,t):
        q=ease(t/1.5);E.e.location=(mix(.9,.0,q),mix(6.0,2.35,q),.03*abs(sin(t*6)));E.up(t,1. if t<1.5 else .15,sm(1.5,1.8,t));E.e.rotation_euler=(0,.03*sin(t*6),mix(-.18,0,q))
        for i,c in enumerate(K): x=(-.94,-.60,.90)[i];c.root.location=(x,(.95,.25,.75)[i],.16*abs(sin(t*10+i)));c.root.rotation_euler=(0,0,(-.45,-.35,.45)[i]);c.pose(la=(2.7,.3+.3*sin(t*13+i)),ra=(2.7,.3-.3*sin(t*13+i)),le=.2,re=.2,brow=.7,look=(0,.3));c.idle(1.);c.mouth('open')
        C(t,.9) if t>.8 else C(0,9);hid(K[1].root,True) if 0 else None;titles(H,t);camh(mix((-.9,-2.3,.8),(.1,-3.2,1.45),ease(t/1.4)),(0,1.7,1.45),27,t,.009+.03*math.exp(-abs(t-1.7)*6))
    return u
# ================================================================ SERIOUS PART
def j_end():
    """paper lanterns floating on dark water, no jokes"""
    W_((.008,.012,.030),.5,(.03,.035,.08));s=Sea(.025);r=random.Random(5);A=[]
    for i in range(13):
        x,y=((-.42,.9),(.02,.55),(.44,1.05))[i] if i<3 else (r.uniform(-2.2,2.2),r.uniform(1.8,7));e=emp((x,y,.05));k=.85 if i<3 else .8;e.scale=(k,)*3;box((0,0,.02),(.30,.30,.04),OAK(),e,bev=.01);box((0,0,.20),(.24,.24,.30),mat('lnt',(1,.55,.20),.7,emit=1.5),e,bev=.01);[box((dx*.125,dy*.125,.20),(.02,.02,.32),OAK(),e,bev=0) for dx in(-1,1) for dy in(-1,1)];A.append((e,x,y,r.random()*6))
        if i<5: light((x,y-.25,.32),(x,y,.1),10,.08,(1,.55,.2))
    light((0,-2.6,2.4),(0,2,1),24,.8,(.6,.7,1));H=hud(('NOBODY NEEDS THIS WAR',.20,WE(1.5),3.10,99),y=.96)
    def u(p,t): s.set(t*.35);[(setattr(e,'location',(x+.03*sin(t*.6+f),y+.05*t,.05+.012*sin(t*1.3+f))),setattr(e,'rotation_euler',(.03*sin(t+f),.03*sin(t*.8+f),.2*sin(f)))) for e,x,y,f in A];titles(H,t);camh(mix((.40,-1.5,.75),(0,-2.3,1.05),ease(p)),mix((0,.9,.40),(0,1.,.80),ease(p)),26,t,.003)
    return u
def m_end(): return D.end(.50,1.56,2.07,2.44)
CUTS=[(0,a_train,'cut'),(6.12,a_jap,'whip'),(11.92,b_vs,'whip'),(13.10,b_who,'cut'),(14.85,b_tea,'cut'),(18.27,c_sold,'whip'),(25.38,d_tank,'whip'),(31.35,e_sub,'whip'),(37.95,g_sea,'whip'),(43.74,g_swim,'cut'),(45.50,h_call,'cut'),(48.80,h_chat,'cut'),(51.14,i_kids,'cut'),(57.50,i_send,'whip'),(60.75,j_end,'cut'),(65.36,m_end,'whip')]
END=69.1
