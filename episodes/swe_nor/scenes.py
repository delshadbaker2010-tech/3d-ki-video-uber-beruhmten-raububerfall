"""Sweden vs. Norway, a friendly debate on the 3D flag map: the penguin general of the Norwegian King's Guard, tanks, jets, the Swedish submarine that beat a US carrier in an exercise, shopping trips across the border, NATO, Norway's savings and the peaceful split of 1905."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
eu=_load('usa_europe','usa_europe/scenes.py').eu;am=_load('usa_mexico','usa_mexico/scenes.py').am;car_=_load('tur_ger','tur_ger/scenes.py').car_;_c=_load('chn_jpn','chn_jpn/scenes.py');deep_=_c.deep_;Bub_=_c.Bub_;_r=_load('rus_usa','rus_usa/scenes.py');tundra=_r.tundra;snow=_r.snow
NAT.update(nor=('rwr',0),grd=('kkk',0))
SWT=lambda:mat('swt',(1,.78,.08),.4,emit=2.2);NOT=lambda:mat('not_',(1,.25,.22),.4,emit=2.3)
def swe(loc,rz=0,mood='smirk',k=1.): return eu('swe',loc,rz,mood,k)
def nor(loc,rz=0,mood='smirk',k=1.):
    """Norway: red jumper with a white band, red knitted bobble hat"""
    c=nat('nor',loc,rz,mood,k);H=c.head;r=mat('knr',(.62,.02,.03),.95,noise=26);w=mat('knw',(.92,.92,.90),.95,noise=26);b=mat('knb',(.02,.07,.28),.95,noise=26);sph((0,.02,.60),(.415,.395,.30),r,H);tor((0,.0,.53),.385,.065,w,H);sph((0,.02,.95),(.12,.12,.12),w,H,seg=16);[sph((.385*sin(a),.02-.375*cos(a),.665),(.045,.03,.045),(w,b)[i%2],H,seg=8) for i,a in enumerate(-1.5+.3*j for j in range(11))];return c
def guard(loc,rz=0,mood='flat',k=1.):
    c=nat('grd',loc,rz,mood,k);H=c.head;bk=mat('bwh',(.02,.02,.028),.5);cyl((0,0,.555),.50,.035,bk,H,bev=.01);sph((0,.02,.60),(.345,.335,.24),bk,H);[sph((.40+.02*i,.10+.05*i,.60-.10*i),(.10,.09,.12),mat('plm',(.03,.03,.035),.95,noise=20),H,seg=12) for i in range(4)];[cap((0,-.255,z),(0,-.262,z),.025,G(),c.body) for z in(.62,.76,.90)];return c
class Peng:
    """king penguin; medal and cap optional"""
    def __init__(s,loc,k=1.,hat=True):
        s.root=emp(loc);s.root.scale=(k,)*3;s.b=emp((0,0,0),s.root);bk=mat('pgb',(.035,.045,.07),.5);w=mat('pgw',(.93,.93,.90),.6);o=mat('pgo',(1,.48,.04),.5);b=s.b
        sph((0,.03,.72),(.42,.36,.70),bk,b,seg=36);sph((0,-.09,.68),(.34,.29,.60),w,b,seg=36);sph((0,-.27,1.10),(.20,.09,.13),o,b);s.h=emp((0,0,1.42),b);sph((0,0,.12),(.30,.29,.29),bk,s.h,seg=30);[sph((d*.245,-.09,.06),(.07,.12,.14),o,s.h) for d in(-1,1)];s.bk=emp((0,-.27,.08),s.h);cyl((0,-.14,.0),.075,.30,mat('pgk',(.05,.05,.06),.3),s.bk,(pi/2,0,0),r2=.012);cyl((0,-.13,-.045),.055,.24,o,s.bk,(pi/2,0,0),r2=.01)
        s.e=[]
        for d in(-1,1): sph((d*.125,-.235,.19),(.075,.045,.085),WHT(),s.h,seg=16);s.e.append(sph((d*.120,-.275,.185),(.036,.016,.045),BLK(),s.h,seg=12))
        s.f=[]
        for d in(-1,1): q=emp((d*.38,.02,1.08),b);sph((0,0,-.34),(.055,.14,.40),bk,q);s.f.append(q);sph((d*.17,-.20,.05),(.13,.20,.05),o,s.root)
        g=G();s.m=emp((-.17,-.385,.90),b);box((0,.02,.09),(.09,.02,.13),JM('r',REDC),s.m,bev=0);cyl((0,0,-.03),.075,.025,g,s.m,(pi/2,0,0),bev=.006);star((0,-.018,-.03),.05,WHT(),s.m)
        if hat: q=emp((0,.02,.38),s.h);cyl((0,0,.03),.27,.10,bk,q,bev=.02);cyl((0,0,.13),.36,.09,mat('ofc',(.05,.08,.20),.6),q,r2=.33,bev=.03);tor((0,0,.03),.272,.018,g,q);sph((0,-.27,.02),(.20,.14,.022),bk,q);star((0,-.345,.13),.055,g,q)
        for d in(-1,1): box((d*.36,-.0,1.13),(.16,.22,.04),g,b,bev=.015)
    def pose(s,a=.3,b=.3,look=0,nod=0,tilt=0): s.f[0].rotation_euler=(0,a,0);s.f[1].rotation_euler=(0,-b,0);s.h.rotation_euler=(nod,tilt,look)
A_=dict(n='Sweden',t='SWEDEN',h=.46,flag=('se',{'panel':1}),f=swe,at=(15.6,64.4),view=(15.4,63.6,8.0,.80,-.05),num=(20.0,56.2),col=SWT,pc='y',tk=(.24,.28,.18),k=.80,win=3.2)
B_=dict(n='Norway',t='NORWAY',h=.44,flag=('no',{'panel':1}),f=nor,at=(8.9,61.6),view=(12.4,63.6,7.8,.80,.08),num=(7.0,56.5),col=NOT,pc='r',tk=(.18,.24,.20),k=.80,win=3.2)
_n=gm.data()['Norway'];_n[:]=[q for q in _n if min(v[1] for v in q)<72]     # without far-away Svalbard
PK=((8.2,60.4,.30),(9.8,60.3,.24),(7.0,61.6,.26),(12.6,63.6,.30),(13.8,65.6,.32),(16.6,67.6,.34),(18.4,68.3,.30),(21.0,69.0,.26))
D=Duel(A_,B_,(-6,36,50,73),.44,62.,PK)
# ================================================================ HOOK
def a_peng():
    W_((.38,.56,.80),1.,(.95,.88,.76));clouds(18,9,5,(.97,.96,.95));w=mat('plw',(.86,.74,.50),.85,noise=5);box((0,7,1.7),(9,.4,3.6),w,None,bev=0);[box((-3.6+1.2*i,6.78,1.9),(.5,.05,1.1),mat('win',(.10,.14,.20),.2),None,bev=0) for i in range(7)];box((0,6.7,3.6),(9.4,.6,.2),mat('gsm',(.80,.78,.74),.8),None,bev=0);box((0,8,-.05),(30,30,.1),mat('gvl',(.46,.41,.34),.95,noise=10),None,bev=0);pg=Peng((0,-.05,0),.98);GD=[guard((d*(.86+.10*j),1.25+1.15*j,0),-d*.25,'flat',.95) for j in range(3) for d in(-1,1)];light((-3,-4,5),(0,.6,1.2),780,.8,(1,.93,.80));light((3,-3,3),(0,.6,1.2),280,.8,(.75,.85,1));H=hud(('THIS PENGUIN...',.31,BLK(),.10,1.32),('IS A GENERAL!!',.33,RDK(),1.36,2.34),('IN A REAL ARMY!!',.30,BLK(),2.40,99),y=.96)
    def u(p,t):
        o=t>2.38;s_=ease((t-1.4)/.2);pg.pose(.25+.1*sin(t*3),mix(.25,2.35,s_)+.05*sin(t*18)*(t>1.6),.55*sin(t*2.2)*(t<1.3),0,.08*sin(t*7)*o);pg.root.location.z=.12*abs(sin(t*10))*o
        for i,c in enumerate(GD): k=ease((t-2.42-.05*i)/.14);c.pose(la=(.05,.02),ra=(mix(.05,2.35,k),mix(.02,-.55,k)),le=.05,re=mix(.05,1.95,k),brow=-.3,lid=.2);c.idle(.6);c.mouth('flat' if t<2.5 else 'open')
        titles(H,t);k=sm(2.28,2.48,t);camh(mix(mix((.35,-1.75,1.55),(0,-2.35,1.45),ease(t/1.6)),(0,-3.2,1.72),k),(0,.3,mix(mix(1.45,1.38,ease(t/1.6)),1.45,k)),27,t,.007+.04*math.exp(-abs(t-2.42)*8))
    return u
def a_rank():
    W_((.10,.03,.04),.8,(.30,.10,.10));floor((.30,.03,.04),.6);[box((-2.6+.52*i,3.2,2.),(.30,.12,5),mat('crt',(.42,.02,.04),.95,noise=8),None,bev=.05) for i in range(11)];pg=Peng((-.52,.55,0),.92);n=nor((.62,.75,0),-.45,'grin',.95);md=emp((0,0,0));g=G();cyl((0,0,0),.15,.04,g,md,(pi/2,0,0),bev=.01);star((0,-.03,0),.10,WHT(),md);[cap((d*.03,0,.12),(d*.10,0,.34),.022,JM('r',REDC),md) for d in(-1,1)];s=swe((.62,-.95,0),0,'open',.95);key3((0,.7,1.4),1.3);H=hud(('NORWAY GAVE IT',.29,WE(2.),.08,1.16),('A RANK!!',.46,Y_(2.3),1.18,1.70),('BRO, WHAT?!',.40,RG(),1.74,99),y=.96)
    def u(p,t):
        o=t>1.72;k=ease((t-.5)/.55);md.location=(mix(.30,-.42,k),mix(.10,.01,k),mix(1.25,1.08,k)+.16*sin(pi*k));pg.pose(.3+.5*(t>1.1),.3+.5*(t>1.1),.35,-.10*(t>1.1));n.pose(la=(.3,.1),ra=(1.45,mix(-.1,-.65,k)),le=.2,re=.4,brow=.3,look=(-.8,0));n.idle(1.);n.mouth('grin')
        s.root.location=(0,-.75,0) if o else (0,0,-9);s.pose(la=(2.6,-.45),ra=(2.6,-.45),le=1.3,re=1.3,brow=1.);s.idle(1.);s.mouth('open');titles(H,t);k=1 if o else 0;camh(mix(mix((-1.3,-1.9,1.3),(0,-2.7,1.62),ease(t/1.2)),mix((0,-3.6,1.70),(0,-3.0,1.70),ease((t-1.72)/.5)),k),(0,mix(.5,-.7,k),mix(1.5,1.70,k)),27,t,.008+.05*math.exp(-abs(t-1.74)*8))
    return u
def b_vs(): return D.vs(.05,1.08,.72)
def b_who(): return D.who()
def b_roast():
    daysky();lawn();r=mat('flr',(.50,.06,.04),.85);w=mat('hwt',(.92,.91,.88),.8);rf=mat('rof',(.10,.09,.09),.9)
    for x,c in((-1.7,mat('hs1',(.86,.60,.12),.85)),(1.7,r)):
        box((x,5.2,.9),(1.9,1.6,1.8),c,None,bev=.02);[box((x+d*.95,4.38,.9),(.09,.06,1.8),w,None,bev=0) for d in(-1,1)];[box((x+d*.45,4.37,1.1),(.42,.05,.5),w,None,bev=0) for d in(-1,1)];o=cyl((x,5.2,2.25),1.5,1.7,rf,None,(pi/2,0,0),v=3,bev=0);o.scale=(1,.62,1);o.rotation_euler=(pi/2,0,0)
    [(box((0,.7+.34*i,.45),(.06,.24,.9),w,None,bev=.02),) for i in range(9)];[box((0,2.0,z),(.04,3.,.08),w,None,bev=0) for z in(.3,.68)];a=swe((-.62,.75,0),.5,'grin',.92);b=nor((.62,.75,0),-.5,'grin',.92);BB=[];bl=mat('bub',(.95,.95,.97),.5,emit=.35)
    for i,(q,x,z) in enumerate((('CUTE LITTLE HILLS, BRO',-.12,2.46),('YOU EAT CHIPS TACOS',.12,2.77),('OK FLAT-LAND',.30,3.06))[:0]+(('NICE HILLS. NOT.',-.36,2.44),('OK FLATLANDER!',.40,2.74),('WE HAVE ABBA!',-.36,3.04))): e=emp((x,.75,z));box((0,0,0),(.14+.098*len(q),.05,.27),bl,e,bev=.05);text(q,(0,-.032,-.005),.135,(BLU_(),RED())[i%2],e,ext=.002);BB.append((e,2.0+.44*i,z))
    H=hud(('JUST A SCENARIO',.29,BLK(),.05,.72),('NEIGHBORS!',.42,RDK(),.78,1.50),('EVERY. SINGLE. DAY.',.245,BLK(),1.58,99),y=.97)
    def u(p,t):
        o=t>1.55
        for c,d in((a,1),(b,-1)): on=o and (int((t-2.0)/.44)%2==(0 if d>0 else 1));(c.pose(**{('ra' if d>0 else 'la'):(2.2+.3*sin(t*12),.5 if not o else .1),('la' if d>0 else 'ra'):(.4,.1)},le=.3,re=.3,brow=.4) if not o else (c.pose(la=(1.4,-.3),ra=(1.5+.3*sin(t*16),-.2),le=.4,re=.4,brow=-.6,lid=.2,look=(d*.9,0),lean=.06) if on else c.pose(la=(.9,-.4),ra=(.9,-.4),le=1.6,re=1.6,brow=.7,look=(d*.9,0))));c.root.rotation_euler=(0,0,d*(.2 if not o else .6));c.idle(1.);c.mouth('grin' if not o else ('open' if on else 'flat'))
        for i,(e,d,z) in enumerate(BB): e.scale=(pops(t,d,9),)*3;e.location.z=z+.02*sin(t*8+i)
        titles(H,t);camh(mix((1.2,-2.2,1.3),(0,-2.95,1.80),ease(t/1.5)),(0,.6,mix(1.55,1.85,ease(t/1.5))),27,t,.008)
    return u
def BLU_(): return mat('blx',(.02,.14,.50),.6)
# ================================================================ ROUNDS ON THE MAP
def c_tank(): return D.count(('ROUND 1: TANKS',.27,Y_(2.3),.05,1.18),[dict(i=1,t=0,tt=[('NORWAY',.44,NOT(),1.24,2.62)],kind='tank',n=5,d=.40,k=.80,ts=1.35,dt=.10,vals=['20','30','40'],tv=1.96,ns=.62,ne=2.7),dict(i=0,t=2.72,tt=[('SWEDEN',.46,SWT(),2.74,4.16)],kind='tank',n=13,d=.56,k=.90,ts=2.85,dt=.05,vals=['50','80','100+'],tv=3.42,ns=.62,ne=4.2)],(4.22,'1 : 0 SWEDEN!',.36,0))
def d_jet(): return D.count(('ROUND 2: THE SKY',.26,Y_(2.3),.05,1.32),[dict(i=0,t=0,tt=[('OWN JETS!',.44,SWT(),1.40,2.84),('RESPECT!',.48,WE(2.),2.90,3.50)],kind='jet',n=6,ts=1.45,dt=.14,k=.95,org=(12.2,62.2,2,5.2,2.3)),dict(i=1,t=3.62,tt=[('NORWAY',.44,NOT(),3.66,4.80),('STEALTH JETS!',.33,WE(2.),4.86,5.92)],kind='jet',n=12,ts=4.0,dt=.07,k=.75,org=(5.2,64.6,4,3.2,1.9),vals=['20','40','50+'],tv=4.86,ns=.60,ne=6.0)],(6.02,'1 : 1',.70,1))
def e_sea():
    W_((.34,.52,.76),1.,(.90,.86,.78));clouds(20,9,6,(.96,.95,.94));dm=mat('dpw',(.015,.12,.19),.7);box((0,9,-6),(60,.1,12),dm,None,bev=0) and None;box((0,14,-.02),(60,10,.04),mat('sfw',(.03,.22,.30),.2,noise=5),None,bev=0);cv=emp((0,6.8,-.12));carrier(cv,.62);sb=emp((0,2.0,-1.3));q=emp((0,0,0),sb);submarine(q,.42);q.rotation_euler=(0,0,-pi/2);[sph((d,-.17,.05),(.085,.045,.095),WHT(),sb,seg=14) for d in(.42,.60)];[sph((d+.02,-.215,.05),(.038,.018,.045),BLK(),sb,seg=10) for d in(.42,.60)];bb=[sph((0,0,-9),(.05,)*3,mat('bbl',(.75,.92,1),.1,alpha=.4),None,seg=10) for _ in range(26)];lg=emp((0,0,0));light((-3,-4,5),(0,4,0),900,1.,(1,.93,.82));light((0,-1.5,.6),(0,2,-1.2),130,1.,(.5,.8,1));wl=[sph((-3.2+.32*i,6.0,.0),(.20,.12,.05),mat('fom',(.90,.96,.98),.6),None,seg=10) for i in range(21)];pg=[emp((0,0,-9)) for _ in range(3)];[tor((0,0,0),.25,.012,mat('png',(.3,1,.6),.4,emit=2.5),e,(pi/2,0,0)) for e in pg];H=hud(('ROUND 3: THE SEA',.26,BLK(),.05,1.60),('JUST A WAR GAME',.27,RDK(),1.70,2.58),('1 SWEDISH SUB',.30,BLK(),2.64,3.66),('VS A US CARRIER?!',.265,RDK(),3.72,99),y=.97)
    def u(p,t):
        cv.location=(1.4-.45*t,6.8,-.10+.03*sin(t*2));cv.rotation_euler=(0,.01*sin(t*2),0);k=ease((t-2.1)/2.2);sb.location=(mix(-2.6,-.10,k),2.0,mix(-1.35,-.95,k)+.04*sin(t*3));sb.rotation_euler=(0,-.10*sin(pi*k),0)
        for i,o in enumerate(bb): f=(t*.8+i/26)%1;o.location=(sb.location.x-.95-.5*f,2.0+.2*sin(i*3),sb.location.z+.9*f);o.scale=(.015+.03*f,)*3
        for i,o in enumerate(wl): o.location.z=.02+.03*sin(t*4+i)
        for i,e in enumerate(pg): f=(t*1.3+i/3)%1;e.location=(sb.location.x+.3,1.9,sb.location.z+.05) if t>2.9 else (0,0,-9);e.scale=(.3+4.5*f,)*3
        titles(H,t);v=mix((.9,-3.0,.9),(0,-3.4,.55),ease(t/2.));k2=sm(2.0,2.6,t)*(1-sm(4.5,5.0,t));camh(mix(v,(0,-2.6,-.15),k2),mix((0,4,.62),(0,4,.05),k2),28,t,.007)
    return u
def e_hum():
    W_((.34,.52,.76),1.,(.92,.84,.70));clouds(20,9,6,(.96,.95,.94));box((0,12,-.30),(50,30,.1),mat('sfw',(.03,.22,.30),.2,noise=5),None,bev=0);dk=mat('dck',(.16,.17,.185),.85,noise=6);box((0,1.2,-.05),(3.3,3.,.1),dk,None,bev=.03);[box((-.9+.6*i,1.2,.004),(.05,2.6,.006),WE(.7),None,bev=0) for i in range(4)];c=am((.50,.75,0),-.25,'flat',.98);D_=[sweat(c)];s=swe((-1.05,.2,-.35),.5,'grin',.80);sb=emp((-1.05,.35,-.42));q=emp((0,0,0),sb);submarine(q,.36);ST=[sph((0,0,-9),(.05,)*3,G(),None,seg=10) for _ in range(5)];tg=emp((.5,1.6,2.46));box((0,0,0),(1.5,.05,.42),PAP(),tg,bev=.03);text('SUNK! (GAME)',(0,-.035,-.01),.165,RED(),tg,ext=.003);light((-3,-3.5,5),(0,.8,1.2),760,.8,(1,.92,.78));light((3,-2.4,3),(0,.8,1.2),280,.8,(.75,.85,1));H=hud(('ONE TINY SUB!!',.32,RDK(),.04,1.10),('BRO GOT HUMBLED',.27,BLK(),1.16,99),y=.98)
    def u(p,t):
        c.pose(la=(2.5,-.55),ra=(2.5,-.55),le=1.5,re=1.5,brow=.9,look=(-.8,-.4));c.idle(1.);c.mouth('open' if t<1.1 else 'flat');drip(D_[0],t);s.root.location.z=-.35+.12*abs(sin(t*9));sb.location.z=-.42+.03*sin(t*4);s.pose(la=(2.3,.35+.3*sin(t*13)),ra=(1.4,-.35),le=.3,re=.4,brow=.3,look=(.8,0));s.idle(1.);s.mouth('grin' if sin(t*15)<0 else 'open')
        for i,o in enumerate(ST): a=t*4+i*1.257;o.location=(.5+.48*cos(a),.75+.48*sin(a),2.22+.03*sin(t*5+i)) if t>1.1 else (0,0,-9)
        tg.scale=(pops(t,.35,8),)*3;tg.rotation_euler=(0,.05*sin(t*6),0);titles(H,t);camh(mix((-.9,-2.7,1.),(0,-3.05,1.72),ease(t/.9)),(-.15,.7,1.62),27,t,.009+.05*math.exp(-abs(t-.1)*8))
    return u
# ================================================================ STRATEGY
def g_snow():
    M=D.map();F=D.figs(M);R=random.Random(6);a=mat('gpk',(.30,.27,.25),.95,noise=8);w=mat('gsn',(.92,.94,.97),.8);PP=[]
    for n,m in(('Norway',20),('Sweden',12)):
        G_=M.grid(n,.36,[M.P(*q['at'],M.top) for q in D.S],.45);R.shuffle(G_);[PP.append((emp(v),R.uniform(.22,.40),i)) for i,v in enumerate(G_[:m])]
    for e,h,i in PP: cyl((0,0,h/2),h*.62,h,a,e,v=7,r2=.012);cyl((0,0,h*.78),h*.62*.46,h*.46,w,e,v=7,r2=.004)
    c0=M.P(13.5,65.2);FL=[(sph((0,0,-9),(.022,)*3,mat('flk',(1,1,1),.6,emit=1.2),None,seg=6),R.uniform(-3.4,3.4),R.uniform(-4,3.5),R.random(),R.uniform(.5,1.)) for _ in range(130)];H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.02),('MOUNTAINS...',.36,WE(2.),1.06,1.44),('SNOW...',.42,WE(2.),1.48,1.94),('EVERYWHERE!!',.37,Y_(2.3),1.98,2.56),('REAL INVASION?',.30,RG(),2.62,99))
    def u(p,t):
        for e,h,i in PP: e.scale=(pops(t,.95+.03*i,8),)*3
        for o,x,y,f,s in FL: g=(f+t*.45*s)%1;o.location=c0+Vector((x+.2*sin(t*2+f*9),y,2.9-2.9*g)) if t>1.3+f*.7 else (0,0,-9)
        for i,(c,d) in enumerate(zip(F,(-1,1))): (fists(c,t,i,d) if t<1. else c.pose(la=(.9,-.55),ra=(.9,-.55),le=1.75,re=1.75,brow=.5) if t<2.6 else c.pose(la=(.4,.1),ra=(2.3,-.75),le=.5,re=1.75,brow=.2,look=(d*.9,0)));c.idle(1.+2*(1.4<t<2.6));c.root.rotation_euler.z=.05*sin(t*40)*(1.4<t<2.6);c.mouth('flat' if t<2.6 else 'smirk')
        titles(H,t);look(c0+Vector((0,-.2+.5*ease(p),.3)),mix(9.2,7.4,ease(t/1.6)),mix(.62,.80,ease(t/2.)),mix(-.30,.12,ease(p)),t=t,amt=.007)
    return u
def g_inv():
    M=D.map();F=D.figs(M,.66);RT=[(10.6,60.6),(11.4,59.7),(11.3,59.0),(12.4,58.7),(13.6,58.9),(14.8,59.3)];P=[M.P(x,y,.19) for x,y in RT];L=[0]
    for u0,u1 in zip(P,P[1:]): L.append(L[-1]+(u1-u0).length)
    def at(f): s=min(max(f,0),.9999)*L[-1];j=max(k for k in range(len(L)-1) if L[k]<=s);return P[j].lerp(P[j+1],(s-L[j])/(L[j+1]-L[j])),P[j+1]-P[j]
    dm=mat('dsh',(1,.8,.1),.5,emit=2.2);[sph(at((i+.5)/26)[0]-Vector((0,0,.015)),(.030,.030,.018),dm,None,seg=8) for i in range(26)];C=[car_(None,.14,c) for c in((.10,.30,.62),(.60,.08,.06),(.12,.45,.20),(.75,.55,.08),(.45,.45,.48),(.35,.12,.42),(.10,.30,.63))];sp=emp(M.P(15.6,59.7,M.top));box((0,0,.17),(.62,.34,.34),mat('mal',(.90,.88,.84),.7),sp,bev=.02);box((0,-.18,.26),(.60,.03,.12),mat('mas',(.90,.10,.10),.5,emit=.6),sp,bev=0);text('SHOP',(0,-.20,.255),.10,WE(1.5),sp,ext=.002);H=hud(('EVERY WEEKEND!!',.30,RG(),.04,1.34),('TO SWEDEN!',.42,SWT(),1.42,99));v=(M.P(12.6,62.0,.25),5.0,.74,.0)
    def u(p,t):
        for i,c in enumerate(C): f=t*.42-.11*i+.35;q,d=at(f);c.location=q+Vector((0,0,.01*abs(sin(t*26+i))));c.rotation_euler=(0,.04*sin(t*20+i),math.atan2(d[0],-d[1]));c.scale=(.14 if .0<f<.97 else .0001,)*3
        F[0].pose(la=(2.5,.3+.3*sin(t*12)),ra=(2.5,.3-.3*sin(t*12)),le=.2,re=.2,brow=.5);F[1].pose(la=(.4,.1),ra=(1.5,-.2),le=.3,re=.1,brow=-.5,lid=.2);[c.idle(1.) for c in F];F[0].mouth('open');F[1].mouth('grin');titles(H,t);look(v[0],v[1]*(1.25-.25*ease(t/1.)),v[2],mix(.2,-.08,ease(p)),t=t,amt=.008)
    return u
def g_shop():
    W_((.60,.62,.66),1.,(.85,.86,.88));box((0,6,-.05),(20,20,.1),mat('tle',(.62,.62,.60),.35),None,bev=0);sh=mat('shf',(.80,.80,.82),.6);R=random.Random(5);CO=[mat('cd%d'%i,c,.45) for i,c in enumerate(((.90,.08,.12),(1,.70,.05),(.10,.55,.20),(.10,.35,.80),(.85,.20,.60),(1,.40,.05)))]
    for d in(-1,1):
        for z in(.35,.95,1.55,2.15): box((d*1.75,3.2,z),(.7,5.,.05),sh,None,bev=0);[box((d*(1.52+.12*(i%2)),1.0+.24*i,z+.17),(.16,.20,.28),CO[R.randrange(6)],None,bev=.03) for i in range(18)]
    box((0,6.2,1.6),(3.,.1,3.2),mat('bck',(.16,.30,.60),.7),None,bev=0);n=nor((0,1.35,0),0,'grin',.96);ct=emp((0,.35,0));mt=mat('crt2',(.70,.72,.76),.25,.9)
    [cap((x,-.42,z),(x,.42,z),.016,mt,ct) for x in(-.44,.44) for z in(.45,.62,.80,.95)];[cap((-.44,y,z),(.44,y,z),.016,mt,ct) for y in(-.42,.42) for z in(.45,.62,.80,.95)];[cap((-.44+.11*i,-.42,.45),(-.44+.11*i,-.42,.95),.010,mt,ct) for i in range(9)];box((0,0,.44),(.86,.82,.03),mt,ct,bev=0);[cyl((x,y,.09),.08,.05,BLK(),ct,(0,pi/2,0)) for x in(-.36,.36) for y in(-.36,.36)];[cap((x,y,.12),(x,y,.45),.016,mt,ct) for x in(-.36,.36) for y in(-.36,.36)];cap((-.44,.55,1.02),(.44,.55,1.02),.025,JM('r',REDC),ct)
    IT=[]
    for i in range(30):
        e=emp((0,0,0),ct);x,y,z=(-.30+.15*(i%5)),(-.26+.26*((i//5)%3)),.60+.20*(i//15)+.09*((i*7)%3);b=i%3==2
        if b: [box((0,0,-.045+.045*j),(.26,.17,.044),mat('bc%d'%(j%2),((.62,.10,.08),(.92,.72,.64))[j%2],.5),e,bev=.012) for j in range(4)]
        else: sph((0,0,0),(.085,.07,.07),CO[i%6],e,seg=12);[cyl((d*.12,0,0),.055,.07,CO[i%6],e,(0,d*pi/2,0),r2=.01) for d in(-1,1)]
        IT.append((e,Vector((x,y,z)),(.05+.045*i) if not b else 1.10+.035*i))
    s=swe((-1.02,2.9,0),.35,'grin',.88);light((0,-2.4,4.2),(0,.8,1.2),620,1.2,(1,.97,.92));light((2,-2,1.6),(0,.8,1.2),160,.8,(1,.85,.7));H=hud(('CHEAP CANDY!!',.33,RDK(),.10,1.18),('AND BACON!!',.38,BLK(),1.24,99),y=.98)
    def u(p,t):
        ct.location=(.03*sin(t*9),.35,0);ct.rotation_euler=(0,.015*sin(t*14),0)
        for i,(e,v,d) in enumerate(IT): f=min(max((t-d)/.28,0),1);e.location=v+Vector((0,0,1.7*(1-f*f)));hid(e,t<d);e.rotation_euler=(i*.7,i*1.1,i*.5+5*(1-f))
        n.pose(la=(2.6+.2*sin(t*15),.2),ra=(2.6-.2*sin(t*15),.2),le=.3,re=.3,brow=.6);n.root.location.z=.08*abs(sin(t*11));n.idle(1.);n.mouth('open');s.pose(la=(.4,.1),ra=(1.3+.2*sin(t*18),-.6),le=.3,re=1.5,brow=.3,look=(.4,0));s.idle(1.);s.mouth('grin');titles(H,t);camh(mix((1.1,-2.4,2.2),(0,-3.0,1.75),ease(t/1.2)),(0,.8,mix(1.2,1.62,ease(t/1.2))),27,t,.009+.03*math.exp(-abs(t-1.24)*8))
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Belgium','Netherlands','Luxembourg','Denmark','Finland','Estonia','Latvia','Lithuania','Poland','Germany','Czechia','Slovakia')
def h_call():
    M=D.map(NATO_);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);S_=[];ga=gm.data()
    for i,n in enumerate(NATO_): R=[M._r(r) for r in ga[n] if max(p[1] for p in r)>49 and max(p[0] for p in r)>-9 and min(p[1] for p in r)<72];gm._poly(R,-.06,.05,mat('glnd',(.15,.23,.085),.95,noise=4));S_.append((gm._poly(R,-.06,.12,nb,None,wl,.012),1.0+.05*((i*5)%14)))
    F=D.figs(M,1.05);H=hud(('THE PARTNERS!',.29,Y_(2.3),.08,1.00),('BOTH IN NATO!',.32,WE(2.),1.06,99));c0=M.P(13.5,64.6,.3)
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        for i,c in enumerate(F): (yes(c) if t>1. else fists(c,t,i,(-1,1)[i]));c.idle(1.);c.mouth('open' if t>1. else 'smirk');c.root.rotation_euler.z=.0
        titles(H,t);look(c0,mix(9.6,7.6,ease(t/1.4)),.80,mix(.22,-.05,ease(p)),t=t,amt=.007)
    return u
def h_money():
    W_((.02,.05,.04),.8,(.06,.20,.12));floor((.03,.10,.06),.35);g1=mat('coi',(1,.66,.12),.25,.6);g2=mat('coj',(.80,.45,.06),.3,.6);r=random.Random(7);sph((0,2.0,-.25),(2.1,1.5,1.45),g2,None,seg=40)
    for i in range(330): a=r.uniform(0,2*pi);q=math.sqrt(r.random());x,y=2.15*q*cos(a),1.5*q*sin(a);z=-.25+1.45*math.sqrt(max(0,1-(x/2.15)**2-(y/1.5)**2));(z>.0) and cyl((x,2.0+y,z+.02),.15,.04,(g1,g2)[i%2],None,(r.uniform(-.7,.7),r.uniform(-.7,.7),0),v=16,bev=0)
    n=nor((0,1.75,1.05),0,'smirk',.90);n.gl=shades(n.head,True);s=swe((-.80,.25,0),.4,'open',.80);RN=[cyl((0,0,-9),.12,.035,g1,None,v=16,bev=0) for _ in range(40)];light((-2.4,-2.6,4.4),(0,1.4,1.6),520,.6,(1,.88,.62));light((2.6,-2,3),(0,1.4,1.4),240,.7,(.6,1,.8));light((0,4.4,4),(0,1.6,1.8),260,.6,(1,.9,.6));H=hud(('AND NORWAY HAS...',.25,WE(2.),.05,1.04),('$2 TRILLION SAVED',.25,Y_(2.4),1.10,3.08),('BUY THE WAR!!',.34,RG(),3.14,99),y=1.03)
    def u(p,t):
        o=t>3.12;n.pose(la=(1.0,-.65),ra=(1.0,-.65),le=1.8,re=1.8,brow=-.1) if not o else n.pose(la=(2.3+.3*sin(t*15),-.1),ra=(2.3-.3*sin(t*15),-.1),le=.6,re=.6,brow=.2);n.idle(1.);n.mouth('smirk' if not o else 'open');s.pose(la=(2.5,-.5),ra=(2.5,-.5),le=1.4,re=1.4,brow=1.,look=(.5,.9));s.idle(1.);s.mouth('open')
        for i,c in enumerate(RN): f=(t*.8+i/40)%1;c.location=(1.5*sin(i*7.3),.9+.9*sin(i*3.1),3.6-3.3*f) if t>1.1 else (0,0,-9);c.rotation_euler=(t*6+i,t*4+i,0)
        titles(H,t);k=sm(3.0,3.2,t);camh(mix(mix((-.4,-2.0,1.0),(0,-3.3,1.9),ease(t/1.3)),(0,-1.5,2.35),k),(0,1.4,mix(mix(1.4,1.85,ease(t/1.3)),2.50,k)),28,t,.008+.04*math.exp(-abs(t-3.14)*8))
    return u
# ================================================================ PLOT TWIST: 1905
def i_tog():
    W_((.16,.10,.07),.8,(.40,.24,.15));box((0,3.4,2),(9,.1,7),mat('wpp',(.34,.20,.14),.9,noise=5),None,bev=0);floor((.20,.11,.06),.7);cu=mat('sof2',(.10,.16,.30),.95,noise=14);box((0,1.35,.34),(2.0,.85,.42),cu,None,bev=.12);box((0,1.75,.85),(2.0,.26,.85),cu,None,bev=.12);a=swe((-.40,.95,0),.18,'grin',.94);b=nor((.40,.95,0),-.18,'grin',.94);h=emp((0,.7,2.30));rd=mat('hrt',(.90,.05,.12),.35);[sph((d*.10,0,.07),(.135,.07,.135),rd,h) for d in(-1,1)];o=cyl((0,0,-.09),.21,.12,rd,h,(pi/2,0,0),v=4,bev=.02);o.scale=(1,1,1);sg=emp((0,3.3,2.62));box((0,0,0),(1.5,.05,.42),mat('frm',(.55,.34,.10),.5),sg,bev=.02);box((0,-.03,0),(1.38,.03,.32),PAP(),sg,bev=0);text('SINCE 1814',(0,-.05,-.01),.17,BLK(),sg,ext=.002);key3((0,.8,1.4),1.2);H=hud(('PLOT TWIST...',.33,Y_(2.3),.06,1.16),('TOGETHER?!',.42,WE(2.),1.24,99),y=.97)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(1.35,-.60),('la' if d>0 else 'ra'):(2.2+.25*sin(t*9),.5)},le=.3,re=.3,brow=.4,look=(d*.7,0));c.idle(1.);c.mouth('grin')
        k=pops(t,1.55,7);h.scale=(k*(1+.10*sin(t*12)),)*3;titles(H,t);camh(mix((-.8,-1.7,1.5),(0,-2.75,1.75),ease(t/1.7)),(0,.7,mix(1.5,1.78,ease(t/1.7))),27,t,.006)
    return u
def i_vote():
    W_((.10,.10,.13),.8,(.30,.26,.24));floor((.16,.12,.09),.6);wd=mat('vbx',(.42,.24,.10),.7,noise=6);B=[]
    for x,q,c in((-.62,'YES',mat('ygn',(.10,.50,.16),.6)),(.62,'NO',RED())): box((x,.9,.45),(.92,.70,.9),wd,None,bev=.03);box((x,.545,.55),(.62,.02,.30),c,None,bev=.01);text(q,(x,.525,.545),.20,WE(1.5),None,ext=.002)
    r=random.Random(8);pp=[mat('pp%d'%i,(v,v,v*.97),.8) for i,v in enumerate((.95,.86,.78))];Y=[]
    for i in range(210): f=i/210;a=r.uniform(0,2*pi);q=math.sqrt(r.random())*(.62-.46*f);Y.append((box((0,0,-9),(.17,.11,.012),pp[i%3],None,bev=0,rot=(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(0,3))),Vector((-.62+q*cos(a),.9+.7*q*sin(a),.92+1.05*f)),1.95+1.7*f**.8))
    N=[(box((0,0,-9),(.17,.11,.012),pp[0],None,bev=0,rot=(0,.1,.3*i)),Vector((.62+.05*i,.85,.92+.02*i)),4.98+.12*i) for i in range(3)];s=swe((1.25,1.9,0),-.2,'flat',.92);n=nor((-1.25,1.9,0),.2,'grin',.92);D_=sweat(s);cr=crickets_=None;key3((0,.9,1.4),1.35);NY=num((-.62,.45,2.12),['120,000','240,000','360,000+'],.245,Y_(2.3),2.95) if 0 else None;H=hud(('1905',.62,WE(2.),.06,.82),('NORWAY WANTS OUT!',.255,NOT(),.90,2.10),('YES: 360,000+',.32,mat('gr2',(.35,1,.45),.4,emit=2.3),2.26,4.60),('NO: ...',.40,RG(),4.76,5.36),('NO: 184',.52,RG(),5.42,99),y=1.0)
    def u(p,t):
        for o,v,d in Y+N: f=min(max((t-d)/.30,0),1);o.location=v+Vector((0,0,1.5*(1-f*f))) if t>d else (0,0,-9)
        yes(n) if 2.<t<4.6 else n.pose(la=(.5,-.3),ra=(1.4,-.3),le=1.2,re=.6,brow=.2,look=(.8,0));s.pose(la=(.9,-.55),ra=(.9,-.55),le=1.75,re=1.75,brow=.9,look=(-.8,0)) if t<4.7 else s.pose(la=(2.4,-.55),ra=(2.4,-.55),le=1.5,re=1.5,brow=1.);n.idle(1.);s.idle(1.);n.mouth('open' if 2.<t<4.6 else 'smirk');s.mouth('flat' if t<5.4 else 'open');drip(D_,t);titles(H,t);k=sm(4.6,4.85,t);k3=sm(5.35,5.5,t);v=mix((-1.0,-2.0,1.2),(-.1,-2.95,1.72),ease(t/2.));v=mix(v,(.55,-1.55,1.45),k);v=mix(v,(.45,-2.5,1.62),k3);q=mix((0,.9,1.62),(.62,.9,1.20),k);q=mix(q,(.35,.9,1.58),k3);camh(v,q,27,t,.007+.04*math.exp(-abs(t-5.42)*8))
    return u
def i_break():
    W_((.10,.12,.20),.8,(.30,.30,.42));box((0,6,-.05),(30,24,.1),mat('pvm',(.16,.17,.20),.4),None,bev=0);s=swe((-.55,.6,0),.15,'flat',.96);n=nor((.75,1.4,0),-.5,'smirk',.96);n.gl=shades(n.head,True);sc=emp((0,0,0),n.root);box((.62,.0,.32),(.40,.28,.52),mat('sut',(.45,.22,.08),.6),sc,bev=.05);cap((.52,0,.60),(.72,0,.60),.02,BLK(),sc);P=[];rd=mat('hrt',(.90,.05,.12),.35)
    for d in(-1,1): e=emp((0,0,0),s.root);sph((d*.09,0,.06),(.115,.06,.115),rd,e);sph((d*.05,0,-.03),(.085,.055,.10),rd,e);o=cyl((d*.045,0,-.13),.012,.24,rd,e,(0,-d*.32,0),r2=.105,v=18,bev=0);o.scale=(1,.52,1);P.append((e,d))
    RA=[cap((0,0,0),(-.01,0,.13),.006,mat('rai',(.65,.78,.95),.3,alpha=.6),None) for _ in range(110)];r=random.Random(2);RP=[(r.uniform(-2,2),r.uniform(-1.0,3.4),r.random()) for _ in RA];light((-2.4,-2.6,3.4),(0,.7,1.3),420,.5,(.75,.85,1));light((2.4,-2,2.6),(0,.7,1.3),240,.6,(1,.80,.62));H=hud(('WORST BREAKUP',.31,WE(2.),.04,.98),('EVER!!',.62,RG(),1.04,99),y=.97)
    def u(p,t):
        s.pose(la=(1.2,-.5),ra=(1.2,-.5),le=1.1,re=1.1,brow=1.,look=(.6,-.2));s.idle(1.);s.mouth('open' if sin(t*13)>-.2 else 'flat');n.root.location.y=1.4+1.0*t;n.root.location.x=.75+.25*t;n.root.rotation_euler=(0,.06*sin(t*11),mix(-.4,2.6,ease((t-.35)/.5)));n.pose(la=(2.2+.2*sin(t*12),.4) if t<.9 else (.2,.1),ra=(.1,.05),le=.3,re=.05,brow=0);n.idle(1.);n.mouth('grin')
        for e,d in P: k=ease((t-.5)/.25);e.location=(d*.13*k,-.50,1.05-.03*k);e.rotation_euler=(0,d*.35*k,0)
        for o,(x,y,f) in zip(RA,RP): o.location=(x,y,3.2-3.2*((f+t*1.6)%1))
        titles(H,t);camh(mix((.7,-2.3,1.3),(0,-2.75,1.68),ease(t/.9)),(0,.7,1.62),27,t,.006+.04*math.exp(-abs(t-1.04)*8))
    return u
# ================================================================ SERIOUS PART
def j_fire():
    W_((.008,.014,.045),.8,(.03,.07,.12));r=random.Random(4);[sph((r.uniform(-9,9),16,r.uniform(1.5,11)),(.02,)*3,mat('stx',(1,1,1),.5,emit=5),None,seg=6) for _ in range(90)];sn=mat('snw',(.80,.86,.95),.9,noise=6);box((0,8,-.06),(30,30,.1),sn,None,bev=0);[cyl((x,11+.6*(i%2),h/2-.1),h*.85,h,mat('mtn',(.10,.13,.20),.95,noise=5),None,v=7,r2=.02) for i,(x,h) in enumerate(((-4.6,2.4),(-2.2,3.1),(.6,2.2),(3.0,3.3),(5.4,2.5)))]
    AU=[]
    for i in range(3): e=emp((0,14+.3*i,4.6+.8*i));[box((-8+.16*j,.5*sin(j*.22+i),.4*sin(j*.14+i)+.35*q*(.7+.3*sin(j*1.7))),(.17,.02,(1.9-.7*q)*(.72+.28*sin(j*1.7+i))),mat('aur%d'%i,((.10,1,.45),(.15,.75,.85),(.45,.35,1))[i],.5,emit=(.8,.5,.4)[i],alpha=.13),e,bev=0) for j in range(100) for q in(-1,0,1)];AU.append(e)
    lg=mat('lgg',(.22,.12,.06),.9,noise=8);[cap((-.3,.15,.07),(.3,.35,.10),.06,lg,None),cap((.3,.15,.07),(-.3,.35,.12),.06,lg,None)];FL=[sph((0,0,-9),(.1,)*3,mat('fir%d'%(i%3),((1,.35,.03),(1,.62,.08),(1,.85,.35))[i%3],.5,emit=7),None,seg=10) for i in range(16)];cap((-1.05,1.15,.22),(1.05,1.15,.22),.20,lg,None);a=swe((-.48,.85,0),.22,'smirk',.92);b=nor((.48,.85,0),-.22,'smirk',.92);MG=[emp((0,0,0)) for _ in(0,1)];[(cyl((0,0,0),.075,.15,(mat('mg1',(.03,.20,.60),.4),JM('r',REDC))[i],e,bev=.015),tor((.09,0,0),.045,.014,(mat('mg1',(.03,.20,.60),.4),JM('r',REDC))[i],e,(pi/2,0,0))) for i,e in enumerate(MG)];fl=light((0,-.1,.55),(0,.8,1.2),95,.4,(1,.52,.20));light((-2.4,-2.6,3.4),(0,.8,1.2),130,.7,(.55,.75,1));H=hud(('THEY SPLIT UP',.30,WE(1.7),.62,1.44),('WITHOUT A WAR',.29,WE(1.7),1.50,2.68),("THAT'S HOW YOU DO IT",.22,WE(1.7),2.76,99),y=.95)
    def u(p,t):
        for i,o in enumerate(FL): f=(t*1.5+i/16)%1;o.location=(.12*sin(i*5)*(1-f),.25+.08*sin(i*3),.10+.55*f);o.scale=(.10*(1-f)+.01,)*3
        for i,e in enumerate(AU): e.location.x=.6*sin(t*.5+i);e.scale=(1,1,1+.15*sin(t*1.1+i))
        k=ease((t-1.5)/.6)
        for i,(c,d) in enumerate(((a,1),(b,-1))): c.pose(**{('ra' if d>0 else 'la'):(mix(1.0,1.45,k),mix(-.1,-.30,k)),('la' if d>0 else 'ra'):(.6,-.2)},le=.9,re=.9,brow=.3,look=(d*.6,0));c.idle(1.);c.mouth('smirk');MG[i].location=(-d*mix(.30,.09,k),.34,mix(.92,1.20,k)+.01*sin(t*3+i))
        titles(H,t);camh(mix((-.5,-2.7,1.25),(.25,-2.95,1.45),ease(p)),(0,.7,1.68),27,t,.003)
    return u
def m_end(): return D.end(.54,1.30,2.36,2.80)
CUTS=[(0,a_peng,'cut'),(3.74,a_rank,'cut'),(6.44,b_vs,'whip'),(8.72,b_who,'cut'),(9.52,b_roast,'cut'),(13.28,c_tank,'whip'),(18.30,d_jet,'whip'),(25.36,e_sea,'cut'),(30.64,e_hum,'cut'),(33.10,g_snow,'whip'),(36.76,g_inv,'whip'),(39.58,g_shop,'cut'),(41.90,h_call,'whip'),(43.94,h_money,'cut'),(48.50,i_tog,'cut'),(51.22,i_vote,'cut'),(57.94,i_break,'cut'),(59.58,j_fire,'black'),(63.80,m_end,'whip')]
END=67.6
