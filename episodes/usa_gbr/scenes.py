"""USA vs. UK, a friendly debate on the 3D flag map: the Pig War of 1859 (the pig was the only casualty), soldiers, carriers, the tea of 1773 and the White House dinner of 1814, submarines with missiles made in America, NATO, and June 1944 as the quiet part. Neutral figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;_g=_load('gbr_ger','gbr_ger/scenes.py');puffs=_g.puffs;puff=_g.puff;tcup=_g.tcup;_w=_load('us_world','us_world/scenes.py');carrier=_w.carrier;soldier=_w.soldier;am=_load('usa_mexico','usa_mexico/scenes.py').am;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
INK=lambda:mat('ink',(.010,.010,.013),.95);UST=lambda:mat('ust',(.35,.62,1),.4,emit=2.3);UKT=lambda:mat('ukt2',(1,.34,.28),.4,emit=2.3)
def usa_(loc,rz=0,mood='smirk',k=1.): return am(loc,rz,mood,1.03*k)
A_=dict(n='United States of America',t='USA',h=.58,flag=('us',{'panel':1}),f=usa_,at=(-94,40.0),view=(-97,41.5,11.6,.80,-.04),num=(-97,23.5),col=UST,pc='b',tk=(.30,.27,.17),k=1.30,win=5.6)
B_=dict(n='United Kingdom',t='UK',h=.66,flag=('gb',{'panel':2}),f=gbr,at=(-1.3,52.6),view=(-3.2,53.6,3.9,.74,.05),num=(-9.9,57.6),col=UKT,pc='r',tk=(.22,.27,.13),k=.44,win=2.2)
D=Duel(A_,B_,(-134,14,16,63),.28,48.,((-113,44,.5),(-110,41,.5),(-107,38.5,.55),(-119,37.5,.45)))
def pig(p=None,k=1.):
    """pink cartoon pig, snout toward -y; returns root, head, legs"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('pgk',(.86,.42,.40),.6);d=mat('pgd',(.66,.24,.25),.6);sph((0,.10,.42),(.34,.48,.32),m,e,seg=32);L=[]
    for x in(-1,1):
        for y in(-.18,.38): q=emp((x*.18,y,.24),e);cap((0,0,0),(0,0,-.17),.075,m,q);cyl((0,0,-.20),.075,.07,d,q,v=16);L.append(q)
    H=emp((0,-.36,.56),e);sph((0,0,0),(.27,.25,.25),m,H,seg=28);cyl((0,-.25,-.05),.115,.12,d,H,(pi/2,0,0),bev=.03);[sph((x*.045,-.315,-.05),(.022,.010,.030),BLK(),H,seg=10) for x in(-1,1)]
    for x in(-1,1): sph((x*.10,-.205,.08),(.062,.040,.072),WHT(),H,seg=16);sph((x*.095,-.240,.08),(.030,.014,.038),BLK(),H,seg=12);cyl((x*.17,.02,.24),.10,.16,d,H,(0,x*.5,0),r2=.01,v=4)
    tube([(0,.56,.50),(.06,.64,.56),(-.02,.68,.62),(-.06,.64,.56),(.03,.66,.50)],.022,m,e);return e,H,L
def spud(p=None,k=1.): return sph((0,0,0),(.11*k,.08*k,.075*k),mat('spd',(.46,.28,.11),.9,noise=18),p,seg=14)
def patch():
    daysky((.34,.58,.90));lawn((.18,.40,.09));s=mat('soil',(.20,.10,.045),.97,noise=9);[sph((0,y,-.05),(2.4,.20,.15),s,None,seg=26) for y in(1.9,2.5,3.1)];g=mat('ptl',(.06,.30,.05),.9,noise=12);r=random.Random(3);[[sph((x+.09*cos(a),y+.09*sin(a),.17),(.10,.10,.08),g,None,seg=10) for a in(0,2.1,4.2)] for y in(1.9,2.5,3.1) for x in[-2.1+.6*i for i in range(8)] if abs(x)>.5];w=mat('fnc2',(.42,.27,.13),.9,noise=7);[box((0,4.6,z),(9,.07,.10),w,None,bev=.02) for z in(.35,.72)];[box((-4.2+.9*i,4.55,.45),(.11,.09,.95),w,None,bev=.02) for i in range(10)];light((-3,-4,5),(0,1.3,1),620,.8,(1,.93,.80))
# ================================================================ HOOK: the Pig War
def a_pig():
    patch();a=usa_((-.80,.95,0),.45,'flat',.86);b=gbr((.80,.95,0),-.45,'flat',.86);e,HD,L=pig(None,.86);e.location=(0,.62,0);Q=[spud() for _ in range(5)];C=mat('chb',(.46,.28,.11),.9);H=hud(('ALMOST A WAR...',.27,INK(),.05,2.50),('OVER A PIG?!',.35,RDK(),2.56,99),y=1.0)
    def u(p,t):
        o=t>2.6;e.location=(0,.55,.08*abs(sin(t*9))*o);e.scale=(.86*(1+.25*math.exp(-abs(t-2.8)*6)),)*3;HD.rotation_euler=((.30+.20*sin(t*13))*(not o),0,.25*sin(t*4)*o)
        for i,q in enumerate(Q): q.location=(-.30+.15*i,.05+.05*(i%2),.06) if i<4 or not o else (0,0,-9)
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            if not o: fists(c,t,i,d)
            else: c.pose(**{('ra' if d>0 else 'la'):(1.25,-.05),('la' if d>0 else 'ra'):(1.2,.8),('re' if d>0 else 'le'):.1,('le' if d>0 else 're'):.9},brow=.9,look=(d*.6,-.7))
            c.idle(1.);c.mouth('flat' if t<2.5 else 'open')
        titles(H,t);k=sm(2.5,2.75,t);camh(mix(mix((.8,-2.5,1.2),(0,-2.95,1.55),ease(t/1.3)),(0,-2.1,1.05),k),mix((0,.9,1.35),(0,.7,1.08),k),28,t,.008+.05*math.exp(-abs(t-2.75)*8))
    return u
def a_shot():
    patch();c=usa_((-.72,1.05,0),.55,'flat',.90);e,HD,L=pig(None,.95);e.location=(.42,.95,0);e.rotation_euler=(0,0,-.75);Q=[(spud(None,1.1),i) for i in range(14)];B=star((.42,.45,.62),.62,mat('bng',(1,.62,.05),.4,emit=2.2));B2=star((.42,.43,.62),.42,mat('bn2',(1,.95,.55),.4,emit=2.6));BT=text('BANG!',(.42,.38,.55),.24,RDK(),None,ext=.02);S_=puffs(12,.55);H=hud(('HE ATE MY POTATOES!',.215,INK(),.95,99),y=1.0)
    def u(p,t):
        k=pops(t,.60,9)*(1-sm(1.15,1.3,t));[setattr(x,'scale',(k*s_+.001,)*3) for x,s_ in((B,1),(B2,1),(BT,1))];hid(e,t>.72);HD.rotation_euler=(.35+.2*sin(t*16),0,0)
        for i,x in enumerate(S_): f=(t-.68)/.9;x.location=(.42+(.2+.7*f)*cos(i*.524),.85,.35+(.1+.5*f)*sin(i*1.7)+.3*f) if 0<f<1 else (0,0,-9);x.scale=(.18*(1-f)+.02,)*3
        for x,i in Q: g=t-.66;x.location=((.42+1.1*cos(i*2.4)*g,.75-.5*g*abs(sin(i)),max(.05,.3+(1.9+.3*(i%3))*g-3.4*g*g)) if g>0 else (.18+.07*(i%5),.45+.07*(i%3),.05+.05*(i//7)));x.rotation_euler=(t*5*(g>0 and g<.8),i,0)
        fists(c,t,0,1) if t<.95 else c.pose(la=(2.5+.3*sin(t*14),.2),ra=(1.4+.15*sin(t*12),-.05),le=.9,re=.1,brow=-.9,lid=.1,look=(.6,-.3));c.root.location.z=.10*abs(sin(t*11))*(t>.95);c.idle(1.);c.mouth('open');titles(H,t);camh(mix((-.4,-2.4,1.1),(0,-2.9,1.45),ease(t/.8)),(0,.9,1.20),28,t,.009+.06*math.exp(-abs(t-.66)*9))
    return u
def a_army():
    daysky((.30,.55,.90));s=Sea(cy=12,w=46,d=40,amp=.05,col=(.03,.18,.30));g=mat('isg',(.14,.36,.09),.95,noise=8);sph((0,1.5,-.55),(2.5,2.0,.72),g,None,seg=40);P=[]
    for d,col in((-1,'b'),(1,'r')):
        for i in range(15): P.append((pawn(col,(0,0,-9),.95),d*(.52+.27*(i%3)),.55+.42*(i//3),.10+.05*i,i))
    W=[(warship(None,.46),d*(1.35+.75*j),5.6+1.5*j,1.85+.16*j+.08*(d>0),d) for d in(-1,1) for j in range(3)];SG=emp((0,1.3,.20));box((0,0,.34),(.46,.04,.26),mat('wds',(.45,.26,.11),.85),SG,bev=.02);cap((0,.02,0),(0,.02,.3),.03,OAK(),SG);text('PIG',(0,-.03,.27),.16,INK(),SG,ext=.003);H=hud(('SOLDIERS!!',.38,INK(),.65,1.72),('WARSHIPS?!',.37,RDK(),1.84,99),y=1.0)
    def u(p,t):
        s.set(t)
        for o,x,y,d,i in P: k=pops(t,d,9);zz=.17-.10*((x/2.3)**2+((y-1.5)/2)**2)*1.6;o.location=(x,y,zz+.05*abs(sin(t*9+i)));o.scale=(.95*k+.001,)*3
        for o,x,y,d,q in W: k=ease((t-d)/.35);o.location=(x+q*(1-k)*4,y,.05+.03*sin(t*2+x));o.rotation_euler=(0,0,-q*1.15);hid(o,t<d)
        titles(H,t);k=sm(1.55,1.85,t);camh(mix(mix((-.7,-2.0,1.0),(0,-2.6,1.7),ease(t/1.3)),(0,-3.1,2.5),k),mix((0,1.4,.75),(0,2.8,1.05),k),30,t,.008+.05*math.exp(-abs(t-2.0)*8))
    return u
def a_angel():
    daysky((.42,.62,.92));m=mat('cl_',(.97,.97,.98),.95);[sph((x,y,z),(w,.6,.35),m,None,seg=24) for x,y,z,w in((-.9,1.8,.1,.9),(.9,1.9,.05,.95),(0,1.4,-.1,1.1),(-2,4,.9,1.3),(2.2,4.4,1.2,1.4))];e,HD,L=pig(None,1.05);tor((0,0,.42),.17,.026,mat('hlo',(1,.80,.20),.3,emit=3.),HD);W=[]
    for d in(-1,1): w=emp((d*.28,.12,.62),e);[sph((d*(.16+.10*i),0,.04+.10*i),(.20,.04,.11),m,w,seg=16) for i in range(3)];W.append((w,d))
    light((-2,-3,4),(0,1,1),500,.8,(1,.94,.8));light((0,3,2.6),(0,1,1.2),260,.8,(1,.85,.5));H=hud(('1 CASUALTY...',.31,INK(),.05,.72),('THE PIG.',.50,RDK(),.76,99),y=1.0)
    def u(p,t):
        e.location=(0,1.1,.62+.22*t+.03*sin(t*5));e.rotation_euler=(-.12,0,.35*sin(t*2));HD.rotation_euler=(-.2,0,0)
        for w,d in W: w.rotation_euler=(0,-d*.45*sin(t*14),0)
        titles(H,t);camh(mix((.3,-2.3,1.2),(0,-2.7,1.45),ease(p)),(0,1.1,1.42),27,t,.004)
    return u
def b_vs(): return D.vs(.14,1.12,.88)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.84,1.68),('JUST A SCENARIO',.29,WE(2.),1.74,99)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,.92),[dict(i=1,t=0,tt=[('UK',.66,UKT(),.98,2.62)],kind='pawn',n=8,d=.19,ps=.46,ts=1.05,dt=.06,vals=['50,000','100,000','140,000'],tv=2.02,ns=.24,ne=2.66,nz=.35),dict(i=0,t=2.74,tt=[('USA',.58,UST(),2.74,4.96)],kind='pawn',n=64,d=.46,ps=.95,ts=2.9,dt=.018,vals=['400,000','900,000','1.3 MILLION'],tv=3.95,ns=.80,ne=5.0)],(5.06,'1 : 0 USA',.42,0))
def d_sea():
    def ex(M,F):
        S_=[];Q=((-128,46.0),(-129.5,40.5),(-125.5,34.5),(-121,29.0),(-91.0,25.8),(-76,27.5),(-73.0,32.5),(-67.5,36.5),(-62.5,40.0),(-84.5,21.0),(-97,20.0))
        for lo,la,t0 in((-9.6,49.6,2.42),(3.9,54.8,2.60)): S_.append((carrier(None,.10,(.50,.55,.62),True,False),M.P(lo,la,-.02),t0,.5))
        for i,(lo,la) in enumerate(Q): S_.append((carrier(None,.24,(.50,.55,.62),i%3==0,False),M.P(lo,la,-.02),4.0+.055*i,-1.25 if lo<-110 else 1.05 if lo>-80 else .2))
        def X(t,v):
            for i,(e,w,t0,rz) in enumerate(S_): a=ease((t-t0)/.3);e.location=w+Vector((0,0,-.6+.6*a+.02*sin(t*3+i)));e.rotation_euler=(.2*(1-a),0,rz);hid(e,t<t0)
            if t>4.7: F[1].pose(la=(1.4,.8),ra=(1.4,.8),le=.6,re=.6,brow=.9,look=(-.9,0));F[1].mouth('open')
            return v
        return X
    return D.count(('ROUND 2: CARRIERS',.24,Y_(2.3),.05,1.76),[dict(i=1,t=0,tt=[('UK: 2. NICE!',.34,UKT(),1.82,3.16)],vals=['1','2'],tv=2.42,ns=.46,ne=3.2,num=(-10.2,57.4),nz=.35),dict(i=0,t=3.28,tt=[('USA',.58,UST(),3.28,3.98),('ELEVEN?!',.44,WE(2.),4.06,4.68),('STOP FLEXING!',.32,RG(),4.74,5.88)],vals=['3','7','11'],tv=4.08,ns=1.0,ne=5.9)],(5.95,'2 : 0',.70,0),ex)
def e_tea():
    W_((.05,.08,.18),.9,(.30,.32,.46));s=Sea(cy=12,w=46,d=40,amp=.06,col=(.03,.10,.16));wd=mat('shw',(.26,.13,.05),.85,noise=7);SH=emp((-.55,2.3,0));box((0,0,.55),(2.3,1.5,1.1),wd,SH,bev=.10);box((0,-.76,1.12),(2.3,.08,.14),mat('shr',(.55,.32,.10),.7),SH,bev=.02);[box((0,-.77,.30+.22*i),(2.28,.02,.02),mat('shl',(.13,.06,.02),.9),SH,bev=0) for i in range(4)];cap((.1,.3,1.0),(.1,.3,4.4),.08,wd,SH);sl=mat('sal',(.30,.20,.11),.95);box((.1,.22,3.3),(1.7,.05,1.3),sl,SH,bev=.03);a=usa_((-.60,1.85,1.06),.45,'grin',.80);b=gbr((.98,.95,.02),-.65,'flat',.80);DK=box((1.1,1.0,-.10),(1.1,1.4,.24),mat('dkw',(.34,.20,.09),.9,noise=6),None,bev=.03);cm=mat('crt',(.52,.33,.15),.85,noise=8);BX=[]
    for i in range(26): e=emp((0,0,-9));box((0,0,0),(.30,.24,.24),cm,e,bev=.02);text('TEA',(0,-.125,-.05),.13,INK(),e,ext=.002);BX.append((e,2.0+.11*i))
    SP=[sph((0,0,-9),(.05,)*3,mat('spl',(.75,.88,1),.2,alpha=.6),None,seg=8) for _ in range(24)];DR=sweat(b);light((-3,-3.5,4.5),(0,1.5,1.3),560,.8,(.72,.82,1));light((2.8,-2.5,2.6),(0,1.3,1.2),330,.6,(1,.76,.48));H=hud(('ROUND 3: PETTY',.28,Y_(2.3),.05,1.56),('USA: 342 BOXES',.28,UST(),1.62,3.90),('OF TEA?!',.48,WE(2.),3.96,4.98),('CRIMINAL!!',.38,RG(),5.06,99),y=1.0)
    def u(p,t):
        s.set(t);SH.location.z=.03*sin(t*2)
        q=(t*9)%(2*pi);o=t>5.0;a.pose(la=(1.9+.8*sin(t*13),.05),ra=(1.9-.8*sin(t*13),.05),le=.3,re=.3,brow=.3,look=(.6,-.4)) if 1.9<t<5. else (yes(a) if o else cross_(a));a.idle(1.);a.mouth('grin')
        for i,(e,d) in enumerate(BX):
            g=t-d;x0=-.45;x1=-.25+.85*((i*.37)%1);T_=.62
            if g<0: e.location=(0,0,-9)
            elif g<T_: k=g/T_;e.location=(mix(x0,x1,k),mix(1.5,.75+.5*((i*.61)%1),k),1.9+.9*k-2.75*k*k);e.rotation_euler=(g*7,g*5,g*3)
            else: e.location=(x1,.75+.5*((i*.61)%1),.05+.03*sin(t*3+i));e.rotation_euler=(.25*sin(t*2+i),.25*sin(t*1.7+i*2),i)
        for i,x in enumerate(SP): g=(t-2.6-.11*(i%24))%.9;x.location=(-.2+.8*((i*.37)%1)+.2*sin(i)*g,.9,.1+1.5*g-3.*g*g) if 2.6<t<5.2 else (0,0,-9)
        b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(-.8,-.2)) if t<5. else b.pose(la=(.5,.2),ra=(1.55,.10),le=.3,re=.05,brow=-.9,lid=.1,look=(-.9,.3));b.idle(1.);b.mouth('open' if t>2.2 else 'flat');drip(DR,t if t>3 else -9);titles(H,t);k=sm(4.95,5.15,t);camh(mix(mix((-1.0,-2.5,1.2),(0,-3.1,1.9),ease(t/1.6)),(.70,-1.7,1.45),k),mix((0,1.4,1.40),(.85,.9,1.25),k),28,t,.008)
    return u
def e_dinner():
    W_((.07,.05,.03),.7,(.36,.26,.16));w=mat('wpw',(.07,.16,.17),.9);box((0,3.2,2),(9,.1,5),w,None,bev=0);box((0,3.13,.5),(9,.03,1.0),WHT(),None,bev=0);floor((.28,.13,.05),.4);gd=mat('frame',(.75,.42,.10),.28,.9)
    for x in(-1.55,1.55): box((x,3.12,2.0),(.95,.04,1.6),mat('ngt',(.03,.05,.14),.2),None,bev=0);[cap((x+d*.55,3.05,1.1),(x+d*.55,3.05,3.0),.10,mat('crt2',(.50,.05,.06),.9),None) for d in(-1,1)]
    PN=emp((0,3.08,2.25));box((0,0,0),(.9,.06,.7),gd,PN,bev=.03);box((0,-.035,0),(.74,.02,.54),mat('pcp2',(.14,.22,.12),.8),PN,bev=0);star((0,-.05,0),.16,WHT(),PN,(0,0,0));box((0,1.0,.72),(2.9,1.0,.08),WHT(),None,bev=.03);box((0,.52,.50),(2.9,.03,.42),WHT(),None,bev=.01);c=gbr((0,1.72,.14),0,'grin',.90);tk=mat('trk',(.50,.22,.06),.35);TR=emp((0,.86,.80));cyl((0,0,0),.36,.03,STEEL(),TR,bev=.01);sph((0,0,.16),(.25,.20,.17),tk,TR,seg=28);[(sph((d*.20,-.08,.12),(.10,.12,.09),tk,TR,seg=18),cap((d*.24,-.16,.12),(d*.30,-.28,.15),.028,WHT(),TR)) for d in(-1,1)]
    for x in(-1.0,1.0): cyl((x,.85,.775),.20,.02,WHT(),None,bev=.006);sph((x,.85,.83),(.10,.09,.06),mat('fod%d'%(x>0),((.20,.45,.08),(.70,.30,.06))[x>0],.7),None,seg=14);[cyl((x*.62+d*.0,1.25,.80+.10*j),(.07,.05,.03)[j],.10,gd,None) for d in(1,) for j in range(3)];sph((x*.62,1.25,1.12),(.025,.025,.05),mat('cdf',(1,.62,.18),.4,emit=14),None,seg=10);light((x*.62,1.1,1.2),(0,1.5,1.3),40,.2,(1,.70,.36),'POINT')
    DR=emp((0,-.10,-.46),c.arm[1]);sph((0,0,0),(.09,.08,.13),tk,DR,seg=16);cap((0,0,-.10),(0,0,-.24),.025,WHT(),DR);nk=box((0,-.25,.98),(.34,.02,.34),WHT(),c.body,bev=.02);SG=emp((0,3.02,3.02));light((-2.2,-2.6,3.4),(0,1.3,1.3),400,.5,(1,.84,.60));light((2.4,-2.2,2.6),(0,1.3,1.3),200,.5,(.72,.82,1));H=hud(('BUT BRITAIN...',.33,UKT(),.05,.72),('IN THE WHITE HOUSE',.23,WE(2.),.78,1.90),('ATE HIS DINNER?!',.265,RG(),1.96,99),y=1.05)
    def u(p,t):
        k=ease((t-.25)/.5);c.root.location=(mix(-2.2,0,k),1.72,.14+.06*abs(sin(t*12))*(k<1));o=t>1.9;hid(DR,not o)
        (c.pose(la=(1.0,.5),ra=(2.2+.2*sin(t*9),.35),le=.5,re=.4,brow=.4) if not o else c.pose(la=(1.1,-.1),ra=(1.75+.25*sin(t*14),-.42),le=.9,re=1.35+.2*sin(t*14),brow=.2,look=(.2,-.4)));c.idle(1.);c.mouth('grin' if not o else ('open' if sin(t*14)>0 else 'smirk'));titles(H,t);z=sm(1.8,2.1,t);camh(mix(mix((.9,-2.3,1.5),(0,-2.6,1.85),ease(t/1.)),(0,-1.5,1.75),z),(0,1.4,mix(1.50,1.52,z)),28,t,.008)
    return u
def whouse(p=None,k=1.):
    """white mansion with a columned porch; returns root and the window/fire pieces"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('whw',(.86,.85,.81),.8);box((0,0,.95),(4.6,1.4,1.9),w,e,bev=.03);box((0,0,1.95),(4.8,1.6,.14),w,e,bev=.03);box((0,-1.0,1.90),(1.7,.9,.16),w,e,bev=.02);[cyl((-.69+.46*i,-1.28,.95),.085,1.75,w,e,bev=.01) for i in range(4)];box((0,-1.0,.06),(1.9,1.0,.12),w,e,bev=.02);me=bpy.data.meshes.new('pd');me.from_pydata([(-.95,-1.48,1.98),(.95,-1.48,1.98),(0,-1.48,2.42),(-.95,-.5,1.98),(.95,-.5,1.98),(0,-.5,2.42)],[],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2),(0,3,4,1)]);me.materials.append(w);o=bpy.data.objects.new('pd',me);lib.S.collection.objects.link(o);o.parent=e
    g=mat('wgf',(1,.42,.07),.4,emit=6.);[box((x,-.71,z),(.30,.03,.46),g,e,bev=0) for x in(-1.95,-1.35,1.35,1.95) for z in(.55,1.35)];box((0,-.71,.62),(.40,.03,1.0),g,e,bev=0);return e
def e_fire():
    W_((.03,.025,.06),.7,(.34,.13,.08));lawn((.05,.12,.04));WH=whouse(None,.95);WH.location=(0,4.2,0);FL=[];r=random.Random(5)
    for i in range(22): x=-2.0+4.0*(i/21);e=emp((x,4.0+.3*r.random(),2.02));h=r.uniform(.5,1.1);[lathe([(.01,0),(.20*s_,.10*h),(.22*s_,.28*h),(.11*s_,.66*h),(.01,h*(1 if s_>.9 else .72))],mat(n,c,.5,emit=q),e,14) for s_,n,c,q in((1.,'fl1',(1,.20,.02),4.5),(.6,'fl2',(1,.62,.08),7.))];FL.append((e,r.random()*6))
    SM=[sph((0,0,-9),(.2,)*3,mat('smk2',(.10,.09,.10),.95,alpha=.55),None,seg=14) for _ in range(16)];c=gbr((.10,.75,0),.1,'grin',.88);ST=emp((0,-.08,-.48),c.arm[0]);cap((0,0,.10),(0,0,-.75),.020,OAK(),ST);sph((0,0,-.80),(.075,.075,.085),WHT(),ST,seg=14);LG=light((0,2.6,2.2),(0,.6,1.0),420,1.,(1,.42,.12));light((-2.,-2.8,3.),(0,.8,1.2),300,.6,(1,.80,.62));EM=[sph((0,0,-9),(.018,)*3,mat('emb',(1,.45,.08),.4,emit=9),None,seg=6) for _ in range(40)];H=hud(('AND BURNED IT DOWN!!',.215,RG(),.10,1.22),('2 : 1',.70,Y_(2.3),1.32,99),y=1.05)
    def u(p,t):
        for i,(e,f) in enumerate(FL): e.scale=(1,1,.85+.35*sin(t*11+f));e.rotation_euler=(.10*sin(t*7+f),.16*sin(t*8+f*2),0)
        for i,x in enumerate(SM): f=(t*.5+i/16)%1;x.location=(-1.8+3.6*((i*.37)%1)+.5*f,4.6,2.6+2.2*f);x.scale=(.25+.5*f,)*3
        for i,x in enumerate(EM): f=(t*.6+i/40)%1;x.location=(-2+4*((i*.61)%1)+.2*sin(t*3+i),2.+2*((i*.37)%1),.8+2.8*f)
        LG.data.energy=400+150*sin(t*13)*sin(t*7.7);o=t>1.3;c.pose(la=(1.55+.06*sin(t*5),.45),ra=(.5,.2),le=.05,re=.4,brow=.1,lid=.2) if not o else c.pose(la=(1.55,.45),ra=(2.8,-.1),le=.05,re=.1,brow=.4);c.idle(1.);c.mouth('smirk' if not o else 'open');titles(H,t);camh(mix((-.5,-2.5,1.1),(0,-2.9,1.5),ease(t/1.)),(0,1.5,1.55),30,t,.010)
    return u
# ================================================================ STRATEGY
def g_hide():
    def ex(M,F):
        def X(t,v):
            k=ease((t-1.05)/.5);a_=(M.P(-30,47,.2),13.2,.82,0);return fly(a_,D.V(M,1,1.02),(t-.72)/.55,3.)
        return X
    return D.count(('THE STRATEGY',.31,Y_(2.3),.05,1.20),[dict(i=1,t=0,tt=[('HIDE IN THE SEA!',.265,UKT(),1.42,99)],kind='sub',n=4,k=.85,ts=1.55,dt=.22,org=(-13.0,58.0,2,3.0,1.7))],None,ex)
def g_miss():
    W_((.03,.07,.12),.8,(.10,.24,.34));floor((.10,.13,.17),.35);box((0,3.2,2),(9,.1,6),mat('hgr',(.14,.22,.28),.85),None,bev=0);[box((x,3.1,2),(.14,.12,5),STEEL(),None,bev=.02) for x in(-2.4,-1.2,0,1.2,2.4)];MS=emp((.45,1.75,0));wm=mat('msw',(.82,.83,.84),.4);cyl((0,0,1.35),.42,2.1,wm,MS,bev=.02);lathe([(.42,0),(.40,.22),(.28,.50),(.10,.70),(.01,.74)],mat('mst',(.55,.10,.08),.5),MS,32).location=(0,0,2.40);cyl((0,0,.20),.36,.30,DST(),MS,bev=.03);TG=emp((0,-.45,1.28),MS);box((0,0,0),(.74,.02,.46),mat('tgg',(1,.86,.45),.7),TG,bev=.02);text('MADE IN',(0,-.018,.07),.13,INK(),TG,ext=.003);text('USA',(0,-.018,-.17),.24,RDK(),TG,ext=.004)
    b=gbr((-.62,.95,0),.5,'grin',.88);a=usa_((1.45,2.25,0),-.5,'grin',.80);SA=sweat(b);light((-2.2,-2.8,3.5),(0,1.2,1.3),460,.5,(1,.90,.78));light((2.5,-2.2,2.8),(.3,1.5,1.5),300,.5,(.65,.80,1));H=hud(('BUT WAIT...',.36,WE(2.),.05,.70),('WHO MADE THEM?',.28,Y_(2.3),.76,1.64),('AMERICA!!!',.40,UST(),1.70,99),y=1.05)
    def u(p,t):
        o=t>1.55;TG.scale=((pops(t,.80,7)+.001)*(1+.18*math.exp(-abs(t-1.75)*8)),)*3;k=ease((t-1.72)/.25);a.root.location=(mix(1.9,1.12,k),1.75,.06*abs(sin(t*10))*o);hid(a.root,t<1.65);a.pose(la=(.5,.2),ra=(2.5+.35*sin(t*13),.35),le=.3,re=.3,brow=.3,look=(-.6,0));a.idle(1.);a.mouth('grin')
        (c_:=b).pose(la=(.4,.1),ra=(1.5,.15),le=.2,re=.1,brow=.3,look=(.7,.3)) if not o else b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.8,.1));b.idle(1.);b.mouth('grin' if t<.8 else 'flat' if not o else 'open');drip(SA,t if o else -9);titles(H,t);z=sm(.85,1.1,t)*(1-sm(1.62,1.8,t));camh(mix(mix((-.8,-2.5,1.1),(0,-3.0,1.65),ease(t/.9)),(.35,-1.1,1.45),z),mix((0,1.2,1.55),(.42,1.5,1.34),z),28,t,.008)
    return u
def g_supp():
    W_((.05,.06,.14),.8,(.22,.24,.40));box((-2.0,3.0,2),(4,.1,6),mat('wl_a',(.30,.10,.10),.9),None,bev=0);box((2.0,3.0,2),(4,.1,6),mat('wl_b',(.08,.16,.38),.9),None,bev=0);box((0,1.6,1.1),(.06,2.8,2.3),WHT(),None,bev=0);floor((.14,.14,.20),.4);b=gbr((-.66,.95,0),.1,'flat',.84);a=usa_((.66,.95,0),-.1,'smirk',.84);handset(b,1,False);mg=mat('hst',(.03,.03,.035),.4);tube([(-.40,0,.34),(-.30,0,.70),(0,0,.84),(.30,0,.70),(.40,0,.34)],.035,mg,a.head);[sph((d*.40,0,.30),(.07,.12,.13),mg,a.head,seg=16) for d in(-1,1)];tube([(-.40,-.05,.26),(-.34,-.28,.16),(-.16,-.40,.14)],.018,mg,a.head);DK=box((.66,.55,.34),(1.05,.42,.68),OAK(),None,bev=.03);mug=cyl((.98,.48,.76),.07,.15,RED(),None,bev=.01);SW=sweat(b);light((-2.2,-2.8,3.5),(-.4,1,1.3),420,.5,(1,.86,.72));light((2.4,-2.6,3.),(.4,1,1.3),380,.5,(.72,.84,1));H=hud(('CALL THE ENEMY...',.25,UKT(),.15,1.50),('TECH SUPPORT?!',.29,Y_(2.3),1.56,2.20),('PLEASE HOLD...',.31,UST(),2.26,99),y=1.05)
    def u(p,t):
        b.pose(la=(1.2+.3*sin(t*9),.7),ra=(2.05,-.30),le=.5,re=1.95,brow=.9,look=(.2*sin(t*5),.2));b.idle(1.);b.mouth('open' if sin(t*14)>0 else 'flat');a.pose(la=(.9,-.1),ra=(1.0+.10*sin(t*20),-.1),le=.9,re=.9,brow=-.1,lid=.4,look=(0,-.3)) if t<2.1 else a.pose(la=(1.4,1.0),ra=(1.9,-.55),le=1.9,re=1.9,brow=.1,lid=.5,look=(0,.2));a.idle(1.);a.mouth('smirk');drip(SW,t);titles(H,t);x=mix(-.35,.35,sm(1.35,1.6,t));camh(mix(mix((-.9,-2.0,1.4),(-.35,-2.3,1.6),ease(t/1.)),(0,-3.0,1.65),sm(1.3,1.65,t)),mix((-.5,.9,1.45),(0,.9,1.42),sm(1.3,1.65,t)),28,t,.007)
    return u
# ================================================================ PARTNERS
def h_nato():
    W_((.03,.07,.20),.8,(.18,.24,.46));floor((.07,.10,.20),.35);box((0,3.0,2),(9,.1,6),mat('wl9',(.04,.10,.30),.85),None,bev=0);SN=emp((0,2.85,2.55));text('NATO',(0,-.04,-.45),.62,WE(1.6),SN,ext=.02)
    a=usa_((-.70,.95,0),.15,'grin',.90);b=gbr((.70,.95,0),-.15,'grin',.90);handset(a,1,False);handset(b,-1,False);HT=heart_(None,.3);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,WE(2.),.05,.74),('BOTH: NATO',.36,Y_(2.3),.80,1.52),('THEY CALL...',.35,WE(2.),1.58,2.40),('HELLO?',.50,UST(),2.46,2.96),("IT'S ME!!",.44,UKT(),3.02,99),y=1.05)
    def u(p,t):
        w=t>2.9;f=sm(2.9,3.1,t)
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(2.05,-.30),('la' if d>0 else 'ra'):(.4,.1) if not w else (1.35,.8),('re' if d>0 else 'le'):1.95,('le' if d>0 else 're'):.4},brow=.2 if not w else .95,look=(-d*.5,.1) if not w else (d*.95,0));c.root.rotation_euler=(0,0,mix(-d*.45,d*.35,f));c.idle(1.)
        a.mouth('open' if 2.4<t<2.95 or w else 'smirk');b.mouth('open' if t>2.95 else 'smirk');HT.scale=(.001,)*3;titles(H,t);k=sm(2.4,2.6,t)*(1-sm(2.9,3.05,t));camh(mix(mix((.8,-2.6,1.2),(0,-3.0,1.65),ease(t/1.)),(-.35,-2.1,1.62),k),mix((0,.95,1.52),(-.45,.95,1.52),k),28,t,.007+.04*math.exp(-abs(t-3.05)*8))
    return u
# ================================================================ JUNE 1944 (quiet)
def dawn():
    W_((.10,.12,.18),.9,(.36,.34,.36));S=Sea(cy=12,w=50,d=44,amp=.07,col=(.05,.08,.11));light((-3.5,-3,4),(0,1,1.1),380,1.2,(.66,.76,1));light((3,6,2.4),(0,1,1.1),330,.9,(1,.70,.44));return S
def lcraft(p=None,k=1.,crew=True):
    """flat landing boat, ramp toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('lcm',(.17,.19,.19),.8,noise=6);box((0,0,.16),(2.6,1.1,.30),m,e,bev=.03);[box((0,d*.55,.48),(2.6,.07,.5),m,e,bev=.02) for d in(-1,1)];box((-1.34,0,.50),(.07,1.1,.72),m,e,rot=(0,-.25,0),bev=.02);box((1.0,0,.66),(.5,.95,.70),m,e,bev=.03)
    if crew: [(sph((x,y,.66),(.13,.13,.17),mat('sl1',(.11,.12,.09),.95),e,seg=10),sph((x,y,.88),(.13,.14,.10),mat('sl2',(.08,.10,.07),.7),e,seg=12)) for x in(-.95,-.6,-.25,.1,.45) for y in(-.25,.25)]
    return e
def i_sea():
    S=dawn();B=[];r=random.Random(7)
    for i in range(15): y=2.2+1.35*i*.9;B.append((lcraft(None,.52),r.uniform(-.34,.34)*(1+y*.55)*1.5,y,r.random()*6))
    H=hud(('THE REAL STORY',.28,WE(1.7),.45,1.72),('JUNE 1944',.42,WE(1.7),1.80,99),y=1.0)
    def u(p,t):
        S.set(t)
        for o,x,y,f in B: o.location=(x+.9-.28*t,y,-.02+.05*sin(t*1.6+f));o.rotation_euler=(.03*sin(t*1.3+f),.05*sin(t*1.6+f+1),0)
        titles(H,t);camh(mix((.2,-2.2,1.5),(0,-2.5,1.7),ease(p)),(0,3.0,1.25),29,t,.004)
    return u
def brit_(loc,rz=0):
    c=soldier(loc,rz,'flat',1);[setattr(o,'hide_render',True) for o in c.head.children_recursive if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('helm')];m=mat('bhl',(.14,.14,.08),.6);cyl((0,.01,.55),.56,.05,m,c.head,bev=.02);sph((0,.01,.57),(.37,.37,.21),m,c.head,seg=28);return c
def i_boat():
    S=dawn();B=emp((0,0,0));m=mat('lcm',(.17,.19,.19),.8,noise=6);box((0,.42,.50),(4.2,.10,.95),m,B,bev=.03);box((0,.36,.98),(4.2,.18,.08),mat('lcr',(.24,.26,.25),.7),B,bev=.03);[box((-1.9+.55*i,.36,.5),(.05,.03,.8),mat('lcr',(.24,.26,.25),.7),B,bev=0) for i in range(8)];a=soldier((-.48,1.05,.1),.12,'flat',0);b=brit_((.48,1.05,.1),-.12);X=[soldier((-1.45,1.9,.1),.1,'flat',2),brit_((1.45,1.9,.1),-.1),soldier((.0,2.15,.1),0,'flat',0)];[setattr(c.root,'parent',B) for c in(a,b,*X)];[setattr(c.root,'scale',(k,)*3) for c,k in((a,.90),(b,.90),(X[0],.86),(X[1],.86),(X[2],.86))];FR=[(lcraft(None,.34),-1.6,8.),(lcraft(None,.30),1.5,10.)];H=hud(('BOTH COUNTRIES',.29,WE(1.7),.10,1.35),('THE SAME COLD SEA',.235,WE(1.7),1.42,2.78),('TOGETHER',.42,WE(1.7),2.84,99),y=1.05)
    def u(p,t):
        S.set(t+3);B.location=(0,0,.035*sin(t*1.7));B.rotation_euler=(0,.022*sin(t*1.5),0)
        for o,x,y in FR: o.location=(x-.1*t,y,.03*sin(t*1.5+x))
        k=sm(2.7,3.3,t);a.pose(la=(.9,-.1),ra=(mix(.6,1.45,k),mix(.0,.20,k)),le=.9,re=mix(.9,.25,k),brow=.7,lid=.12,look=(mix(0,.6,k),.1));b.pose(la=(.9,-.1),ra=(.9,-.1),le=.9,re=.9,brow=.7,lid=.12,look=(mix(0,-.6,k),.1));[c.pose(la=(.5,.05),ra=(.5,.05),le=.5,re=.5,brow=.6,lid=.15,look=(0,.1)) for c in X];[c.idle(.5) for c in(a,b,*X)];[c.mouth('flat') for c in(a,b,*X)];titles(H,t);camh(mix((.25,-2.6,1.6),(0,-2.5,1.65),ease(p)),(0,1.1,1.45),28,t,.004)
    return u
def j_end():
    S=dawn();sd=mat('snd',(.42,.33,.22),.97,noise=10);box((0,-.4,.02),(16,5.2,.16),sd,None,bev=.04);hl=mat('helm',(.11,.13,.07),.55);bh=mat('bhl',(.14,.14,.08),.6)
    a=emp((-.42,.75,.06));sph((0,0,.02),(.30,.32,.26),hl,a,seg=28);cyl((0,0,.02),.33,.03,hl,a,bev=.01);a.rotation_euler=(.12,.10,0);b=emp((.42,.80,.06));cyl((0,0,.04),.44,.04,bh,b,bev=.015);sph((0,0,.05),(.30,.30,.18),bh,b,seg=28);b.rotation_euler=(.10,-.08,0);r=random.Random(3);pr=mat('pop_',(.72,.03,.03),.7)
    for i in range(17): x,y=r.uniform(-1.5,1.5),r.uniform(.15,1.35);z=r.uniform(.14,.26);cap((x,y,.04),(x+.01,y,z),.008,mat('stmg',(.06,.22,.05),.9),None);[sph((x+.035*cos(q),y+.035*sin(q),z),(.045,.045,.018),pr,None,seg=10) for q in(0,2.1,4.2)];sph((x,y-.01,z+.012),(.016,)*3,BLK(),None,seg=8)
    H=hud(('THOUSANDS NEVER CAME HOME',.160,WE(1.7),.10,1.72),('NEVER AGAIN',.34,WE(1.7),1.80,99),y=.98)
    def u(p,t): S.set(t+8);titles(H,t);camh(mix((.1,-1.7,.95),(0,-2.1,1.15),ease(p)),(0,1.3,.68),28,t,.003)
    return u
def m_end(): return D.end(.87,1.50,2.44,3.06)
CUTS=[(0,a_pig,'cut'),(4.60,a_shot,'whip'),(7.18,a_army,'whip'),(10.08,a_angel,'cut'),(11.20,b_vs,'whip'),(12.76,b_who,'cut'),(15.44,c_sold,'whip'),(21.02,d_sea,'whip'),(27.62,e_tea,'whip'),(33.32,e_dinner,'whip'),(36.34,e_fire,'cut'),(38.22,g_hide,'whip'),(41.84,g_miss,'cut'),(44.66,g_supp,'whip'),(47.48,h_nato,'whip'),(51.12,i_sea,'black'),(54.02,i_boat,'cut'),(58.44,j_end,'cut'),(61.36,m_end,'whip')]
END=65.3
