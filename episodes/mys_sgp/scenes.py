"""Malaysia vs. Singapore, a friendly debate on the 3D flag map: the public road that turns into a runway, soldiers, tanks on a tiny island, the water tap for less than a cent, toilet water that becomes drinking water, three partners who belong to both, the fastest break-up, fighter jets as the deciding round. Tiger and lion hoods stand for the two countries; no likeness, no logos. Singapore is drawn four times too large on the map (label on screen). The quiet part: 1942."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_n=_load('aus_nzl','aus_nzl/scenes.py');nz=_n.nz;aus=_load('aus_gbr','aus_gbr/scenes.py').aus;heart_=_n.heart_;palm_=_load('aus_idn','aus_idn/scenes.py').palm_;cres=du.cres
INK=lambda:mat('ink',(.010,.010,.013),.95);MYT=lambda:mat('myt',(1,.74,.10),.4,emit=2.2);SGT=lambda:mat('sgt',(1,.30,.30),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
NAT.update(mys=('hyh',0),sgp=('rwr',0))
# ---------------------------------------------------------------- Singapore is missing in the 1:50m data: own rough outline, four times enlarged and moved south-east
_S=[(103.61,1.24),(103.66,1.20),(103.72,1.30),(103.77,1.28),(103.83,1.26),(103.87,1.28),(103.94,1.305),(104.03,1.32),(104.035,1.36),(103.99,1.39),(103.93,1.40),(103.90,1.43),(103.85,1.45),(103.82,1.475),(103.78,1.45),(103.74,1.45),(103.70,1.44),(103.67,1.41),(103.64,1.35),(103.61,1.30)]
_G=gm.data();SX,SY=104.95,.30;_G['Singapore']=[[[SX+(a-103.825)*4.6,SY+(b-1.335)*4.6] for a,b in _S]];_G['Malaysia']=sorted(_G['Malaysia'],key=lambda r:r[0][0]);_G['Indonesia']=[r for r in _G['Indonesia'] if not(103.3<sum(p[0] for p in r)/len(r)<106.6 and -1.2<sum(p[1] for p in r)/len(r)<1.6)]
def hoodie(c,f,g,ears):
    H=c.head;m=mat('hd'+g,f,.85,noise=18);sph((0,.085,.44),(.415,.36,.40),m,H,seg=36);tor((0,-.10,.40),.345,.062,m,H,(pi/2,0,0)).scale=(1,1.08,1);[(sph((d*.28,.06,.80),(.12,.07,.12),m,H,seg=18),sph((d*.28,-.005,.80),(.07,.03,.07),mat('hdi',(.85,.55,.45),.8),H,seg=14)) for d in ears];return m
def mys(loc,rz=0,mood='smirk',k=1.):
    """Malaysia: blue and yellow jumper with crescent and star, tiger hood"""
    c=nat('mys',loc,rz,mood,k);nohair(c);H=c.head;hoodie(c,(.95,.40,.04),'t',(-1,1));b=mat('tgs',(.02,.015,.012),.85);[tube([(.20*a+d*.02,-.235+.03*abs(a),.66+.10*(1-abs(a))),(.17*a,-.12,.79-.03*abs(a)),(.15*a,.06,.845-.03*abs(a))],.026,b,H) for a in(-1,0,1) for d in(0,)];[tube([(d*.40,-.02,z),(d*.425,.10,z+.03),(d*.36,.27,z+.04)],.024,b,H) for d in(-1,1) for z in(.26,.42,.56)];q=mat('ylw',(1,.66,.04),.4,emit=.3);cres((-.035,-.277,.86),.075,mat('nvj',(.01,.03,.22),.6),c.body);star((.055,-.277,.86),.042,mat('nvj',(.01,.03,.22),.6),c.body);return c
def sgp(loc,rz=0,mood='smirk',k=1.):
    """Singapore: red and white jumper with a crescent, lion hood with a mane"""
    c=nat('sgp',loc,rz,mood,k);nohair(c);H=c.head;hoodie(c,(.90,.60,.18),'l',(-1,1));m=mat('mne',(.42,.17,.04),.9,noise=16);[sph((.43*sin(a),.03,.42+.43*cos(a)),(.115,.10,.115),m,H,seg=14) for a in[-2.3+.42*i for i in range(12)] if abs(abs(a)-.62)>.0];w=mat('rdj',(.70,.02,.04),.6);cres((-.04,-.277,.86),.075,w,c.body);[star((.045+.030*sin(a),-.277,.86+.030*cos(a)),.014,w,c.body) for a in[i*2*pi/5 for i in range(5)]];return c
nohair=_load('egy_tur','egy_tur/scenes.py').nohair
A_=dict(n='Malaysia',t='MALAYSIA',h=.35,flag=('my',{'main':2,'panel':2}),f=mys,at=(102.1,4.6),view=(103.0,2.9,4.7,.80,-.05),num=(97,3),col=MYT,pc='y',tk=(.30,.26,.10),k=.60,win=2.8)
B_=dict(n='Singapore',t='SINGAPORE',h=.33,flag=('sg',{'panel':1}),f=sgp,at=(104.75,.52),view=(105.45,.10,3.0,.80,.05),num=(108,-2),col=SGT,pc='r',tk=(.26,.30,.24),k=.46,win=2.3)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,*((.13,.035) if n=='Singapore' else (ra,m)))
        for n,w in(('Malaysia',.016),('Singapore',.011)):
            for o in M.c[n].children:
                if o.data.dimensions=='3D': o.data.bevel_depth=w
        return M
    def panels(s):
        A=super().panels()     # Singapore smaller than Malaysia
        for e,k in zip(A,(1.12,.52)): w=emp(tuple(e.location));w.scale=(k,)*3;e.parent=w;e.location=(0,0,0)
        return A
D=Duel_(A_,B_,(88,126,-10,16),.48,3.,((101.6,5.2,.20),(102.5,5.6,.16),(116.5,6.0,.3)))
# ================================================================ HOOK: the road that is a runway
def street():
    daysky((.30,.58,.92));box((0,20,-.05),(60,90,.1),mat('lwn',(.16,.42,.10),.95,noise=9),None,bev=0);box((0,20,.005),(3.6,90,.02),mat('asp',(.11,.11,.125),.9,noise=30),None,bev=0);w=mat('rlw',(.90,.90,.88),.7);[box((0,-3+2.2*i,.02),(.12,1.2,.012),w,None,bev=0) for i in range(22)];[box((d*1.68,20,.02),(.07,90,.012),w,None,bev=0) for d in(-1,1)];m=mat('hdb',(.86,.84,.78),.9);g=mat('hdw',(.10,.16,.22),.3)
    for x,y,h,c in((-6.2,17,4.6,(.80,.30,.24)),(-3.9,21,5.8,(.24,.48,.62)),(4.2,20,5.2,(.88,.62,.20)),(6.6,17,4.2,(.28,.55,.40))): box((x,y,h/2),(1.9,1.2,h),m,None,bev=.03);box((x-.7,y-.62,h/2),(.3,.03,h),mat('hb%d'%int(x*9),c,.8),None,bev=0);[box((x+.18,y-.61,.5+.45*i),(1.1,.02,.18),g,None,bev=0) for i in range(int(h/.45)-1)]
    return [palm_(x,y,k,s) for x,y,k,s in((-2.6,5.,.95,.2),(2.6,5.6,1.,.5),(-2.8,9.5,1.,.9),(2.9,10.5,1.,.1))]
def auto(c):
    e=emp((0,0,0));m=mat('aut%d'%int(c[0]*99),c,.35);box((0,0,.26),(.62,1.20,.26),m,e,bev=.08);box((0,.06,.47),(.52,.62,.24),mat('agl',(.05,.08,.12),.1),e,bev=.08);[cyl((d*.31,y,.14),.14,.10,BLK(),e,(0,pi/2,0)) for d in(-1,1) for y in(-.38,.38)];[sph((d*.20,-.60,.27),(.06,.03,.05),WE(1.5),e,seg=10) for d in(-1,1)];return e
def a_road():
    street();c=sgp((1.05,.35,0),-.25,'smirk',.86);A=[(auto(k),x,y,v) for k,x,y,v in(((.75,.05,.04),-.75,9.,4.6),((.95,.70,.05),-.85,13.5,4.6),((.10,.30,.70),.55,-3.,-4.2))];A[2][0].rotation_euler=(0,0,pi);H=hud(('A NORMAL ROAD...',.235,INK(),.15,99),y=.92)
    def u(p,t):
        for o,x,y,v in A: o.location=(x,y-v*t,.01*sin(t*30))
        c.pose(la=(.5,.1),ra=(1.5,.85),le=.4,re=.2,brow=.3,look=(-.6,0));c.idle(1.);c.mouth('grin' if sin(t*13)>0 else 'open');titles(H,t);camh(mix((.9,-1.9,1.35),(.1,-3.0,1.62),ease(t/1.3)),mix((.8,.6,1.35),(0,1.5,1.36),ease(t/1.3)),29,t,.008)
    return u
def a_jets():
    street();c=sgp((1.05,.35,0),-.25,'open',.86);J=[(jet(None,1.05),0.,.15),(jet(None,.95),-.2,1.15)];SK=smoke(16,(.90,.90,.92),.6);S2=sweat(c);H=hud(('FIGHTER JETS!!',.30,RDK(),.25,2.34),('BRO, WHAT?!',.34,RDK(),2.44,99),y=.94)
    def u(p,t):
        for i,(o,x,d) in enumerate(J): q=t-d;y=22-15.5*q+(2.2*q*q if q<2.2 else 0);z=max(.38,3.4-2.9*q);o.location=(x-.55,y,z);o.rotation_euler=(.16 if z>.4 else 0,.05*sin(t*9+i),0);hid(o,q<0 or y<-5)
        for i,x in enumerate(SK): f=(t-1.15-.035*i)/.9;x.location=(-.55+(.45 if i%2 else -.45)*(1+f),4.5-4*(i/16)*1.+.0,.12+.5*f) if 0<f<1 else (0,0,-9);x.scale=(.06+.22*max(0,f),)*3
        o=1.1<t;c.root.location.z=.16*abs(sin(t*12))*(1.1<t<2.3);c.pose(la=(2.6,.35),ra=(2.6,.35),le=.3,re=.3,brow=.98,look=(-.9 if t>1.2 else -.5,.2)) if t>.35 else c.pose(la=(.5,.1),ra=(1.5,.85),le=.4,re=.2,brow=.5,look=(-.6,.4));c.idle(1.);c.mouth('open');drip(S2,t);titles(H,t);z=sm(2.3,2.6,t);camh(mix((.1,-3.0,1.62),(.9,-1.35,1.5),z),mix((0,1.5,1.36),(.95,.5,1.42),z),29,t,.010+.09*math.exp(-abs(t-1.35)*4)+.07*math.exp(-abs(t-2.35)*5))
    return u
def b_vs(): return D.vs(.10,.72,.38)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.34),[dict(i=1,t=0,tt=[('SINGAPORE',.33,SGT(),1.40,2.02),('60,000',.48,WE(2.),2.08,2.92),('MAP: SINGAPORE ENLARGED',.14,WE(1.6),.05,2.92,.56)],kind='pawn',n=10,d=.16,ps=.36,ts=1.5,dt=.06),dict(i=0,t=3.02,tt=[('MALAYSIA',.35,MYT(),3.04,3.78),('136,000',.44,WE(2.),3.84,5.44)],kind='pawn',n=44,d=.24,ps=.52,ts=3.2,dt=.028)],(5.50,'1 : 0 MALAYSIA',.255,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.30),[dict(i=0,t=0,tt=[('MALAYSIA',.35,MYT(),1.36,1.72),('48',.62,WE(2.),1.78,2.48)],kind='tank',n=7,d=.42,k=.9,ts=1.3,dt=.06),dict(i=1,t=2.60,tt=[('SINGAPORE?',.31,SGT(),2.56,3.22),('170!!',.56,WE(2.),3.28,4.60)],kind='tank',n=17,d=.17,k=.50,ts=2.9,dt=.05)],(4.68,'1 : 1',.66,1))
def d_tiny():
    """the island is full: one more tank and something has to go"""
    daysky((.30,.58,.92));S=Sea(cy=12,w=46,d=34,amp=.05,col=(.02,.22,.36));sph((0,1.5,-.30),(1.45,1.05,.50),mat('isd',(.78,.66,.42),.95,noise=8),None,seg=36);sph((0,1.55,-.16),(1.20,.85,.44),mat('isg',(.16,.40,.10),.95,noise=10),None,seg=30);c=sgp((0,1.45,.26),0,'grin',.66);T=[]
    for x,y,z,r in((-.72,1.2,.20,.5),(.72,1.2,.20,-.5),(-.50,2.05,.22,.3),(.52,2.05,.22,-.3),(-.95,1.7,.12,.9),(.95,1.7,.12,-.9)): o=emp((x,y,z));tank2(o,mat('tks',(.24,.28,.20),.6),.27,1);o.rotation_euler=(0,0,r);T.append((o,z))
    F=emp((0,0,-9));tank2(F,mat('tks',(.24,.28,.20),.6),.27,1);SP=smoke(10,(.85,.93,1),.7);H=hud(('TINY ISLAND!!',.30,INK(),.05,99),y=.90)
    def u(p,t):
        S.set(t)
        for i,(o,z) in enumerate(T): k=ease((t-.03*i)/.16);o.location.z=z+1.4*(1-k)
        q=(t-.45)/.75;F.location=(.95+.5*q,.95-.15*q,.35+.5*q-1.9*q*q) if 0<q<1.05 else ((.9,1.0,.2) if q<=0 else (0,0,-9));F.rotation_euler=(0,1.6*max(0,q),-.9)
        for i,x in enumerate(SP): f=(t-1.05-.01*i)/.6;x.location=(1.4+.4*f*cos(i*2.1),.85+.3*f*sin(i*2.1),.05+.9*f-1.*f*f) if 0<f<1 else (0,0,-9);x.scale=(.07,)*3
        c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.9*sin(t*6),0)) if t<.9 else c.pose(la=(1.1,.5),ra=(2.3,.2),le=.5,re=1.2,brow=.95,look=(.9,-.3));c.idle(1.);c.mouth('grin' if t<.9 else 'open');titles(H,t);camh(mix((.4,-1.7,1.5),(0,-2.9,2.1),ease(t/.7)),(0,1.5,1.0),30,t,.009)
    return u
# ================================================================ STRATEGY: the water tap
class Tap:
    """huge brass tap on a pipe; h turns the red wheel"""
    def __init__(s,loc,k=1.):
        b=mat('brs',(.80,.52,.14),.25,.8);s.r=emp(loc);s.r.scale=(k,)*3;cyl((-1.0,0,1.5),.20,1.9,mat('pip',(.45,.48,.52),.3,.7),s.r,(0,pi/2,0));cyl((0,0,1.5),.27,.30,b,s.r,(0,pi/2,0),bev=.03);tube([(0,0,1.5),(.35,0,1.52),(.52,0,1.40),(.55,0,1.12)],.17,b,s.r);cyl((.55,0,1.08),.20,.09,b,s.r,bev=.02);cyl((.05,0,1.84),.07,.40,b,s.r);s.w=emp((.05,0,2.06),s.r);tor((0,0,0),.30,.055,RED(),s.w);[cap((-.28*cos(a),-.28*sin(a),0),(.28*cos(a),.28*sin(a),0),.035,RED(),s.w) for a in(0,pi/2)]
        s.f=cyl((.55,0,.52),.10,1.05,mat('wtr',(.20,.62,1),.06,emit=.35,alpha=.75),s.r)
    def set(s,t,on=1.,a=None): s.w.rotation_euler=(0,0,t*3 if a is None else a);s.f.scale=(on*(1+.12*sin(t*31))+.001,on*(1+.12*cos(t*27))+.001,1)
def g_tap():
    daysky((.30,.58,.92));S=Sea(cy=12,w=46,d=34,amp=.05,col=(.02,.22,.36));sph((-.9,1.6,-.34),(1.9,1.3,.60),mat('isg',(.16,.40,.10),.95,noise=10),None,seg=36);palm_(-1.7,2.6,.8,.3);T=Tap((-.38,1.7,.16),.92);m=mys((-.66,.80,.16),.15,'smirk',.84);o_=emp((1.02,1.5,0));sph((0,0,-.10),(.52,.42,.30),mat('isd',(.78,.66,.42),.95,noise=8),o_,seg=24);s_=sgp((1.02,1.45,.18),-.35,'flat',.50);tk=emp((-.2,3.2,-9));tank2(tk,mat('tkm',(.30,.26,.10),.6),.40,1);H=hud(('THE STRATEGY!',.30,RDK(),.05,1.24),('NO TANKS NEEDED',.235,INK(),1.30,3.24),('THE WATER TAP!!',.255,RDK(),4.10,99),y=.92)
    def u(p,t):
        S.set(t);T.set(t,sm(4.4,4.6,t)*1.,-3*sm(4.0,4.7,t));tk.location=(1.0-.0*t,3.6,.3+.02*sin(t*20)) if 1.3<t<3.2 else (0,0,-9);tk.rotation_euler=(0,0,.6);cross=3.3<t<4.0
        if t<1.25: cross_(m)
        elif t<3.2: m.pose(la=(.5,.1),ra=(1.5,.9+.4*sin(t*11)),le=.4,re=.25,brow=-.2,look=(.5,0))
        else: m.pose(la=(.9,-.5),ra=(2.35,.05),le=1.4,re=.3,brow=-.45,lid=.2,look=(.7,.5))
        m.idle(1.);m.mouth('smirk' if sin(t*9)>.2 else 'grin');s_.pose(la=(.6,.1),ra=(.6,.1),le=.5,re=.5,brow=.4,look=(-.8,.2)) if t<4.1 else s_.pose(la=(2.4,.3),ra=(2.4,.3),le=.3,re=.3,brow=.98,look=(-.9,.5));s_.idle(1.);s_.mouth('flat' if t<4.1 else 'open');titles(H,t);z=sm(3.9,4.3,t);camh(mix(mix((-1.0,-1.4,1.5),(-.1,-2.6,1.7),ease(t/1.2)),(.15,-3.1,1.75),z),mix((-.5,1.,1.35),(.05,1.5,1.38),z),30,t,.008+.05*math.exp(-abs(t-4.45)*8))
    return u
def g_price():
    daysky((.30,.58,.92));box((0,12,-.05),(50,40,.1),mat('lwn',(.20,.46,.12),.95,noise=9),None,bev=0);tk=emp((.55,2.1,0));cyl((0,0,1.15),.98,2.1,mat('tnk',(.62,.66,.70),.3,.5),tk,bev=.05,v=40);cyl((0,0,1.25),.995,1.5,mat('twt',(.10,.45,.95),.12,emit=.25),tk,v=40);[tor((0,0,z),1.0,.035,STEEL(),tk) for z in(.35,2.12)];lb=emp((0,-1.03,1.30),tk);box((0,0,0),(1.30,.04,.62),WHT(),lb,bev=.02);text('1,000',(0,-.03,.02),.30,INK(),lb,ext=.004);text('GALLONS',(0,-.03,-.20),.17,INK(),lb,ext=.004);s_=sgp((-.62,.75,0),.15,'grin',.90);m=mys((.98,.62,0),-.4,'sad',.66);cn=emp((0,-.05,0),s_.hand if hasattr(s_,'hand') else None);cyl((0,0,0),.11,.03,G(),cn,(pi/2,0,0),bev=.006);text('<1c',(0,-.02,-.035),.085,INK(),cn,ext=.002);H=hud(('SINGAPORE BUYS WATER',.19,INK(),.05,1.90),('THE PRICE?',.33,RDK(),1.96,2.58),('LESS THAN 1 CENT',.235,INK(),2.64,4.14),('1,000 GALLONS?!',.265,RDK(),4.20,99),y=.94)
    def u(p,t):
        o=t>4.1;c=2.5<t<4.1;cn.location=(-.20,.18,1.36+.03*sin(t*9)) if t>2.4 else (0,0,-9);cn.rotation_euler=(0,0,.5*sin(t*4));tk.scale=(1+.05*sin(t*18)*math.exp(-abs(t-4.3)*3),)*2+(1+.08*sin(t*18)*math.exp(-abs(t-4.3)*3),)
        s_.pose(la=(.5,.1),ra=(1.5,.8),le=.4,re=.3,brow=.1,look=(.8,.2)) if t<1.95 else (s_.pose(la=(.9,-.5),ra=(1.75,.30),le=1.5,re=.85,brow=-.3,lid=.25,look=(.6,.2)) if not o else s_.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.9,look=(.5*sin(t*6),.2)));s_.idle(1.);s_.mouth('grin' if not o else 'open');m.pose(la=(.4,.2),ra=(.4,.2),le=.3,re=.3,brow=.9,lid=.1,look=(-.8,.1)) if not o else m.pose(la=(2.55,-.28),ra=(2.55,-.28),le=1.0,re=1.0,brow=.98,look=(0,-.5));m.idle(1.);m.mouth('sad' if not o else 'open')
        titles(H,t);z=sm(2.5,2.8,t)*(1-sm(3.95,4.25,t));camh(mix(mix((.9,-2.0,1.3),(0,-3.0,1.66),ease(t/1.1)),(-.28,-1.25,1.55),z),mix((.1,1.2,1.42),(-.36,.7,1.50),z),30,t,.008+.05*math.exp(-abs(t-4.3)*8))
    return u
# ================================================================ toilet water
def loo(loc,rz=0):
    e=emp(loc,None,(0,0,rz));w=mat('lo_',(.92,.93,.95),.12);lathe([(.20,0),(.17,.12),(.16,.22),(.27,.38),(.33,.48),(.33,.52),(.26,.52),(.22,.44),(.01,.36)],w,e,32);tor((0,0,.53),.295,.045,w,e);cyl((0,0,.46),.25,.02,mat('lwt',(.20,.55,.80),.05,emit=.2),e);box((0,.40,.72),(.66,.26,.66),w,e,bev=.05);box((0,.40,1.07),(.70,.30,.06),w,e,bev=.02);sph((.18,.26,.94),(.06,.03,.04),STEEL(),e,seg=10);return e
def h_toil():
    W_((.10,.16,.20),.9,(.45,.60,.66));floor((.30,.42,.46),.25);tl=mat('til',(.42,.62,.68),.3);box((0,3,2),(9,.1,6),tl,None,bev=0);g=mat('tlg',(.80,.90,.92),.5);[box((0,2.94,.5*i),(9,.01,.02),g,None,bev=0) for i in range(1,9)];[box((-4+.5*i,2.94,2),(.02,.01,5),g,None,bev=0) for i in range(17)]
    loo((-.95,1.45,0),.35);M=emp((.05,1.9,0));box((0,0,.75),(.95,.6,1.3),mat('mch',(.10,.42,.62),.35),M,bev=.07);cyl((0,-.32,.98),.20,.03,mat('mgl',(.55,.90,1),.1,emit=.9),M,(pi/2,0,0));[box((-.28+.19*i,-.31,.52),(.11,.02,.11),mat('mb%d'%i,c,.4,emit=1.2),M,bev=.01) for i,c in enumerate(((.1,.9,.3),(1,.7,.1),(.1,.9,.3),(.1,.6,1)))];pp=mat('pip',(.45,.48,.52),.3,.7);tube([(-.95,1.9,.35),(-.70,2.1,.30),(-.35,2.1,.45)],.07,pp,None);tube([(.5,1.8,1.0),(.78,1.75,1.05),(.86,1.70,.86)],.055,pp,None)
    c=sgp((.86,.72,0),-.2,'smirk',.86);gl=emp((0,0,-9));gm_=mat('gl2',(.70,.90,1),.05,emit=.15,alpha=.45);cyl((0,0,.12),.085,.25,gm_,gl,bev=.01);cyl((0,0,.10),.070,.19,mat('wt2',(.25,.65,1),.05,emit=.45),gl);DP=[sph((0,0,-9),(.045,.045,.06),mat('drb%d'%i,((.45,.38,.12) if i<4 else (.25,.65,1)),.1,emit=.3),None,seg=12) for i in range(8)];m=mys((-.42,.60,0),.35,'flat',.70);S2=sweat(m);light((-2.4,-2.8,3.6),(0,1,1.1),430,.6,(1,.94,.86));light((2.6,-2.4,2.8),(0,1,1.1),260,.6,(.8,.95,1));H=hud(('TAP OFF?',.38,RG(),.10,.90),('TOILET WATER?!',.275,Y_(2.3),1.9,3.25),('AND DRINKS IT!',.275,RG(),3.35,4.72),('BRO, NO WAY!!',.29,Y_(2.3),4.78,99),y=.94)
    def u(p,t):
        for i,o in enumerate(DP): f=(t*.9+(i%4)/4)%1;o.location=(-.95+.6*f,1.9,.35+.45*f) if i<4 else (.86,1.70,.84-.42*f);hid(o,t<1.0)
        M.scale=(1+.02*sin(t*40),1,1+.02*cos(t*37));d=t>3.3;r=t>4.75
        gl.location=(.66,.34,.98) if not d else (mix(.66,.84,sm(3.3,3.55,t)),mix(.34,.26,sm(3.3,3.55,t)),mix(.98,1.12,sm(3.3,3.55,t)));gl.rotation_euler=(-.9*sm(3.5,3.8,t)*(1-sm(4.6,4.8,t)),0,0)
        if t<.95: c.pose(la=(.9,.1),ra=(1.1,.0),le=1.0,re=.5,brow=.9,look=(-.5,0))
        elif not d: c.pose(la=(1.15,-.05),ra=(1.45,.85),le=1.15,re=.3,brow=-.2,lid=.2,look=(-.8,0))
        elif not r: c.pose(la=(1.6,-.25),ra=(.5,.1),le=1.5,re=.3,brow=.1,lid=.55,look=(0,.3),head=(-.10,0,0))
        else: c.pose(la=(1.4,.0),ra=(2.2,.1),le=1.2,re=.4,brow=-.3,lid=.2,look=(-.6,0))
        c.idle(1.);c.mouth('smirk' if d else 'grin')
        m.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.4,lid=.25,look=(.8,0)) if t<1.9 else (m.pose(la=(.6,.2),ra=(.6,.2),le=.9,re=.9,brow=.9,look=(.9,.1)) if not d else m.pose(la=(2.5,-.25),ra=(2.5,-.25),le=1.0,re=1.0,brow=.98,look=(.9,0)));m.idle(1.);m.mouth('smirk' if t<1.9 else ('flat' if not d else 'open'));drip(S2,t if d else -9);titles(H,t);z=sm(3.2,3.5,t)*(1-sm(4.6,4.85,t));z2=sm(1.0,1.3,t)*(1-sm(3.1,3.4,t));camh(mix(mix((.9,-1.9,1.4),(0,-3.1,1.60),ease((t)/.9)),(.55,-1.2,1.40),z),mix((.05,1.1,1.28),(.55,.7,1.38),z),30,t,.008+.04*math.exp(-abs(t-4.8)*8))
    return u
# ================================================================ PARTNERS: three who belong to both
def i_part():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,3,2),(9,.1,6),mat('wl8',(.07,.08,.28),.85),None,bev=0);box((0,1.95,.33),(2.9,.9,.66),mat('stp',(.14,.16,.42),.6),None,bev=.04);light((0,-.6,3.6),(0,1.8,1.7),330,.8,(1,.95,.88));P=[(gbr((-.72,1.85,0),0,'grin',.74),.80),(aus((.0,1.85,0),0,'grin',.74),1.50),(nz((.72,1.85,0),0,'grin',.74),2.20)];a=mys((-.72,.55,0),.35,'grin',.74);b=sgp((.72,.55,0),-.35,'grin',.74);HT=[(heart_(None,.30),d,i) for d in(-1,1) for i in range(4)];light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.72),('UK + AUS + NZ',.28,WE(2.),.80,2.98),('WITH BOTH?!',.34,RG(),3.05,4.20),('PICK A SIDE!!',.31,Y_(2.3),4.26,99),y=.94)
    def u(p,t):
        o=3.0<t<4.25;r=t>=4.25
        for i,(c,d) in enumerate(P):
            k=ease((t-d)/.22);c.root.location.z=mix(-2.4,.66,k)+.10*max(0,sin((t-d)*12))*math.exp(-(t-d)*4)*(t>d)
            if r: c.pose(la=(1.4,.85),ra=(1.4,.85),le=.4,re=.4,brow=.95,look=(.9*(1 if int(t*4+i)%2 else -1),0))
            elif o: c.pose(la=(2.2,.5),ra=(2.2,.5),le=.3,re=.3,brow=.3,look=(.9*sin(t*6+i),-.2))
            else: c.pose(la=(.5,.1),ra=(2.5,.3+.3*sin(t*15)),le=.3,re=.4,brow=.3)
            c.idle(1.);c.mouth('open' if r else 'grin')
        for i,(c,d) in enumerate(((a,-1),(b,1))):
            if r: c.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.9,lid=.25,look=(-.9*d,0))
            elif o: yes(c)
            else: fists(c,t,i,-d)
            c.idle(1.);c.mouth('flat' if r else 'grin')
        for h,d,i in HT: f=((t-3.05)*.9+i*.25)%1;h.location=(d*(.72+.12*sin(i*3+t*3)),.35,1.45+.75*f) if o else (0,0,-9);h.scale=(.30*(1-f*.5),)*3
        titles(H,t);camh(mix((-.9,-2.0,1.2),(0,-3.1,1.72),ease(t/.9)),(0,1.1,1.46),30,t,.008+.05*math.exp(-abs(t-4.3)*8)+.03*math.exp(-abs(t-3.05)*8))
    return u
# ================================================================ PLOT TWIST: the break-up
def j_one():
    W_((.10,.04,.10),.8,(.50,.26,.36));floor((.24,.08,.14),.35);box((0,3.2,2),(9,.1,6),mat('wlp',(.42,.12,.22),.85),None,bev=0);Lh=emp((0,1.7,1.45));h=mat('hrt',(.80,.02,.06),.3);HL=[];
    for d in(-1,1): e=emp((0,0,0),Lh);V=[(0,.45)]+[(d*(.16*16*sin(a)**3)/2.2,(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))*.16/2.2) for a in[pi*i/22 for i in range(1,22)]]+[(0,-1.20),(.14,-.80),(-.14,-.45),(.14,-.05),(-.10,.22)];n=len(V);me=bpy.data.meshes.new('hh');me.from_pydata([(x,-.12,z) for x,z in V]+[(x,.12,z) for x,z in V],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);me.materials.append(h);o=bpy.data.objects.new('hh',me);lib.S.collection.objects.link(o);o.parent=e;HL.append(e)
    a=mys((-.40,.75,0),.25,'grin',.90);b=sgp((.40,.75,0),-.25,'grin',.90);S2=sweat(a);yr=emp((0,.55,.40));box((0,0,0),(1.50,.06,.34),mat('dkb2',(.02,.02,.05),.5),yr,bev=.03);text('1963 - 1965',(0,-.04,-.07),.20,Y_(1.8),yr,ext=.004);light((-2.4,-2.8,3.6),(0,.9,1.2),460,.6,(1,.86,.76));light((2.6,-2.4,2.8),(0,.9,1.2),270,.6,(1,.7,.9));H=hud(('PLOT TWIST!',.35,Y_(2.3),.10,1.18),('ONE COUNTRY!!',.285,WE(2.),1.55,3.15),('NOT EVEN 2 YEARS',.225,Y_(2.3),3.22,4.35),('FASTEST BREAKUP!',.235,RG(),4.42,99),y=.94)
    def u(p,t):
        k=sm(3.2,3.6,t);s_=pops(t,1.45,8);Lh.scale=(s_*(1+.05*sin(t*8)*(1-k))+.001,)*3
        for e,d in zip(HL,(-1,1)): e.location=(d*.42*k,0,-.25*k);e.rotation_euler=(0,d*.35*k,0)
        x=mix(.62,mix(.34,.68,k),sm(1.2,1.5,t));a.root.location.x=-x;b.root.location.x=x;yr.scale=(pops(t,3.25,8)+.001,)*3;yr.location.z=.42
        if t<1.2: [fists(c,t,i,d) for i,(c,d) in enumerate(((a,1),(b,-1)))]
        elif t<3.2: [c.pose(**{h1:(1.45,.9),h2:(.6,.1)},le=.3,re=.3,brow=.3,lid=.45,look=(d*.5,0),head=(0,d*.10,0)) for c,d,h1,h2 in((a,1,'la','ra'),(b,-1,'ra','la'))]
        else: a.pose(la=(2.5,-.25),ra=(2.5,-.25),le=1.,re=1.,brow=.98,look=(.9,0));b.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.5,lid=.3,look=(.8,.2),head=(0,0,-.3))
        for c,i in((a,0),(b,1)): c.idle(1.);c.mouth('grin' if t<3.2 else ('open' if i==0 else 'smirk'))
        drip(S2,t if t>3.3 else -9);titles(H,t);camh(mix((.8,-2.0,1.1),(0,-3.0,1.62),ease(t/1.)),(0,1.,1.34),28,t,.008+.06*math.exp(-abs(t-3.3)*8))
    return u
# ================================================================ FINAL ROUND
def k_jet(): return D.count(('LAST ROUND!',.37,Y_(2.4),.08,.66),[dict(i=0,t=0,tt=[('FIGHTER JETS!',.31,Y_(2.4),.72,1.62),('MALAYSIA',.35,MYT(),1.68,2.16),('26',.62,WE(2.),2.22,2.98)],kind='jet',n=6,ts=1.5,dt=.07,k=.75,org=(99.6,6.6,3,2.3,2.4),z=.75),dict(i=1,t=3.10,tt=[('SINGAPORE?',.31,SGT(),3.06,3.80),('100!!',.62,WE(2.),3.86,4.90)],kind='jet',n=23,ts=3.4,dt=.035,k=.48,org=(102.7,1.9,6,.84,.78),z=.55)],(5.00,'2 : 1 SINGAPORE',.24,1))
# ================================================================ 1942 (quiet)
def night(): W_((.02,.035,.08),.8,(.12,.15,.26));S=Sea(cy=12,w=46,d=34,amp=.03,col=(.01,.035,.07));light((-3,-3.4,5),(0,1,1),230,1.2,(.62,.74,1));light((3,-1,3),(0,1,1),60,1.,(1,.72,.45));sph((1.9,16,5.2),(.55,.2,.55),mat('mon',(.90,.92,1),.5,emit=1.6),None,seg=28);return S
def hut(loc,k,lit):
    e=emp(loc);e.scale=(k,)*3;w=mat('hwd',(.20,.12,.07),.95,noise=8);[cyl((x,y,.10),.04,.9,w,e) for x in(-.5,.5) for y in(-.3,.3)];box((0,0,.90),(1.2,.9,.75),w,e,bev=.02);lathe([(.95,0),(.55,.38),(.03,.62)],mat('hrf',(.13,.10,.07),.95,noise=10),e,4).location=(0,0,1.26);box((0,-.46,.92),(.34,.02,.34),lit,e,bev=0);return e
def l_night():
    S=night();L=[mat('lw%d'%i,(1,.60,.22),.5,emit=2.2) for i in range(4)];[sph((d*1.9,3.2,-.30),(1.6,1.5,.45),mat('shr',(.05,.07,.05),.95,noise=8),None,seg=28) for d in(-1,1)];[hut(l,k,L[i]) for i,(l,k) in enumerate((((-.95,2.9,.12),.80),((-2.0,4.2,.10),.80),((.95,2.9,.12),.80),((2.0,4.2,.10),.80)))];H=hud(('1942',.50,WE(1.6),.10,1.0),('WAR COMES TO BOTH',.215,WE(1.6),1.1,99),y=.90)
    N=[[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0] for m in L]
    def u(p,t):
        S.set(t*.5)
        for i,b in enumerate(N): b.inputs['Emission Strength'].default_value=mix(2.2,.0,sm(1.1+.28*i,1.35+.28*i,t))
        titles(H,t);camh(mix((.1,-2.5,1.5),(0,-3.0,1.7),ease(p)),(0,2.2,1.28),28,t,.002)
    return u
def l_lamp():
    S=night();r=random.Random(5);wx=mat('lnp',(1,.70,.34),.6,emit=1.9);b=mat('lnb',(.16,.08,.04),.9);A=[]
    for i in range(30):
        x,y=r.uniform(-1,1),.6+8.5*(i/30);e=emp((x*(.55+.33*y),y,0));k=.9+.2*r.random();e.scale=(k,)*3;box((0,0,.03),(.26,.26,.05),b,e,bev=.01);box((0,0,.17),(.17,.17,.24),wx,e,bev=.02);A.append((e,r.random()*6))
    light((0,-.4,1.4),(0,2,0),60,1.2,(1,.68,.36));H=hud(('THOUSANDS OF CIVILIANS',.165,WE(1.7),.12,1.62),('NOBODY NEEDS THIS WAR',.180,WE(1.7),1.70,99),y=.90)
    def u(p,t):
        S.set(t*.5)
        for e,f in A: e.location.z=.01+.02*sin(t*1.5+f);e.rotation_euler=(.04*sin(t*1.2+f),.04*cos(t*1.1+f),f)
        titles(H,t);camh(mix((.1,-1.8,1.15),(0,-2.2,1.35),ease(p)),(0,2.2,.55),28,t,.002)
    return u
def m_end(): return D.end(.24,1.10,1.70,2.34)
CUTS=[(0,a_road,'cut'),(1.92,a_jets,'cut'),(5.36,b_vs,'whip'),(6.56,b_who,'cut'),(7.28,c_sold,'whip'),(13.38,d_tank,'whip'),(18.78,d_tiny,'cut'),(20.38,g_tap,'whip'),(25.82,g_price,'cut'),(31.58,h_toil,'whip'),(37.52,i_part,'whip'),(43.16,j_one,'whip'),(49.28,k_jet,'whip'),(55.52,l_night,'black'),(58.12,l_lamp,'cut'),(60.98,m_end,'whip')]
END=64.5
