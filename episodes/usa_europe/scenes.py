"""Who would win: USA vs. Europe (scenario). One caricature against a squad of friendly clichés; no quotes from real people, no brand names, the nuclear line is short and quiet."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('ind2',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../india_2v1/scenes.py'));iv=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(iv)
globals().update({k:v for k,v in vars(iv).items() if not k.startswith('__')})
_sq=importlib.util.spec_from_file_location('sbs',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sub/scenes.py'));sb=importlib.util.module_from_spec(_sq);_sq.loader.exec_module(sb)
_sw=importlib.util.spec_from_file_location('wwn',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../whatif_won/scenes.py'));wn=importlib.util.module_from_spec(_sw);_sw.loader.exec_module(wn)
import people
EUB=lambda:mat('eub',(.04,.10,.52),.6);EUY=lambda:mat('euy',(1,.72,.05),.4,emit=.5);EUT=lambda:mat('eut',(1,.80,.10),.4,emit=2.4)
NAT.update(eng=('bwb',0),swe=('byb',0),nld=('obo',0),frn=('bwb',0),grm=('ggk',0))
def horn_(H,m,k=1.):
    for d in(-1,1): T=tube([(d*.40,.02,.60),(d*.54,.02,.64),(d*.62,0,.76),(d*.60,-.02,.92)],.055*k,m,H);[setattr(q,'radius',1.1-.9*i/3) for i,q in enumerate(T.data.splines[0].bezier_points if len(T.data.splines[0].bezier_points) else T.data.splines[0].points)]
def eu(n,loc,rz=0,mood='smirk',scale=.95,gl=False):
    """European squad: fra, ger, ita, gbr, swe, nld"""
    k={'fra':'frn','ger':'grm','ita':'ita','gbr':'eng','swe':'swe','nld':'nld'}[n];c=nat(k,loc,rz,mood,scale);H=c.head;dk=mat('msd',(.05,.025,.012),.5);bl=mat('msb',(.80,.52,.14),.55)
    if n=='fra': people.hat(H,mat('brt',(.035,.04,.12),.85),kind='beret');people.moustache(H,dk,.8);tor((0,0,1.17),.14,.045,JM('r',REDC),c.body)
    if n=='ger':
        g=mat('alp',(.10,.25,.10),.85,noise=20);cyl((0,0,.585),.50,.035,g,H,bev=.01);cyl((0,.01,.72),.33,.26,g,H,r2=.24,bev=.04);tor((0,.01,.63),.325,.028,mat('alb',(.45,.30,.05),.6),H);cap((.30,-.02,.66),(.40,.04,.98),.035,mat('fth',(.90,.88,.80),.8),H);people.moustache(H,bl,1.15)
    if n=='ita': w=mat('chf',(.92,.92,.90),.8);cyl((0,.02,.66),.33,.24,w,H,bev=.03);[sph((.20*sin(q),.02+.20*cos(q),.84),.17,w,H,seg=18) for q in(0,1.26,2.51,3.77,5.03)];sph((0,.02,.90),.20,w,H,seg=18);people.moustache(H,dk,1.15)
    if n=='gbr': people.hat(H,mat('bwl',(.02,.02,.025),.6),kind='bowler');cap((-.06,-.245,1.12),(.06,-.245,1.12),.032,JM('r',REDC),c.body)
    if n=='swe': m=mat('vkh',(.42,.44,.48),.3,.8);lathe([(.455,.0),(.45,.10),(.41,.22),(.30,.33),(.14,.39),(.01,.40)],m,H,40).location=(0,.05,.53);tor((0,.05,.54),.445,.04,G(),H);horn_(H,mat('hrn',(.88,.82,.66),.5));[sph((x,-.255,z),r,bl,H,seg=16) for x,z,r in((0,.07,.12),(-.14,.11,.10),(.14,.11,.10),(0,-.04,.09))]
    if n=='nld': people.hat(H,mat('ncp',(.95,.32,.02),.7),kind='cap')
    c.gl=shades(H,gl);return c
SQ=('fra','ger','ita','gbr','swe','nld')
def subby(p=None,k=1.):
    """cute tiny submarine in yellow and blue, with eyes and a viking helmet"""
    e=emp((0,0,0),p);e.scale=(k,)*3;b=mat('sbb',(.03,.17,.60),.35);y=mat('sby',(1,.66,.03),.4);sph((0,0,0),(1.0,.46,.46),b,e,seg=40);tor((.10,0,0),.455,.05,y,e,(0,pi/2,0));tor((-.35,0,0),.43,.04,y,e,(0,pi/2,0));box((.02,0,.52),(.46,.28,.34),b,e,bev=.08);cap((.02,0,.6),(.02,0,1.02),.035,DST(),e);cap((.02,0,1.02),(.20,0,1.02),.045,DST(),e)
    [(sph((.66,d*.20,.16),(.17,.15,.17),mat('eyew',(.95,.95,.95),.12),e,seg=20),sph((.80,d*.20,.17),(.06,.075,.085),BLK(),e,seg=14)) for d in(-1,1)];tube([(.90,-.14,-.10),(.965,0,-.14),(.90,.14,-.10)],.022,mat('mouth',(.25,.04,.03),.5),e);[box((-.92,0,z),(.24,.05,.26),y,e,bev=.02) for z in(-.22,.22)];r=emp((-1.05,0,0),e);[box((0,.16*cos(a),.16*sin(a)),(.03,.12,.30),G(),r,bev=.01,rot=(a,0,.4)) for a in(0,2.09,4.19)]
    h=mat('hrn',(.88,.82,.66),.5);[tube([(.02,d*.13,.66),(.02,d*.26,.72),(.02,d*.30,.88)],.04,h,e) for d in(-1,1)];return e,r
def tank2(p,m,k=1.,v=0):
    e=emp((0,0,0),p);e.scale=(k,)*3;r=random.Random(v);h=r.uniform(.38,.62);w=r.uniform(1.45,1.8);L=r.uniform(2.1,2.7);box((0,0,.40+h/2),(w,L,h),m,e,bev=.10);[box((d*w*.54,0,.36),(.36,L+.25,.62),DST(),e,bev=.17) for d in(-1,1)];z=.40+h
    if v%3==0: cyl((0,.1,z+.17),.60,.36,m,e,v=30,bev=.06)
    elif v%3==1: box((0,.1,z+.17),(1.05,1.15,.36),m,e,bev=.10)
    else: sph((0,.1,z+.04),(.66,.70,.42),m,e,seg=24)
    cyl((0,-1.05,z+.17),r.uniform(.055,.11),r.uniform(1.2,1.9),m,e,(pi/2,0,0),v=18);return e
# ================================================================ HOOK
def a_sub():
    sb.deep();light((0,-3,5),(0,1.5,1),480,.8,(.55,.85,1));light((2.2,-2.2,1.4),(0,.8,1),90,.5,(.9,.95,1));h=mat('hul',(.030,.036,.045),.7);sph((0,5.0,3.6),(6.5,1.5,1.0),h);e,r=subby(None,.42);B=sb.Bub(26);F=[(sph((0,0,0),(.13,.04,.07),mat('fsh',(1,.45,.08),.5),None,seg=12),i) for i in range(6)];T=big('TINY',(0,.9,2.12),.42,Y_(2.3))
    def u(p,t): e.location=(-.62+.45*t,.9,1.12+.05*sin(t*4));e.rotation_euler=(0,.05*sin(t*3),-.50);r.rotation_euler=(t*16,0,0);B(t);[setattr(o,'location',(1.5-.5*t+.3*(i%3),.4+.2*(i%2),.25+.17*i+.04*sin(t*8+i))) for o,i in F];grow(T,t,.35);camh(mix((.5,-1.2,.9),(.1,-2.0,1.25),ease(p)),(0,.9,1.32),26,t,.010)
    return u
def a_sink():
    W_((.26,.42,.66),1.,(.95,.76,.56));w=Sea(cy=9,w=40,d=40,amp=.09);clouds(28,8,5,(.95,.92,.92));o=carrier(None,.62);c=trump((.1,-.2,.62),0,'open',.70);c.root.parent=o;c.loc=(.1,-.2,.62);e,r=subby(None,.34);D=sweat(c);T=big('SUNK?!',(0,1.6,2.72),.48,RG(),.03);S1=splash(22);light((-5,-5,7),(0,3,1),1050,.8,(1,.89,.70));light((4,-3,3),(0,2,1),260,1,(.5,.7,1))
    def u(p,t):
        w.set(t);k=ease((t-.45)/1.6);o.location=(.15,2.9,.08-.75*k);o.rotation_euler=(.10*k,.62*k,-.35);c.pose(la=(2.7,.3+.15*sin(t*20)),ra=(2.7,.3-.15*sin(t*20)),le=.3,re=.3,brow=.6);c.idle(1.);c.root.rotation_euler=(0,-.55*k,.35);drip(D,t);q=ease((t-1.25)/.3);e.location=(-.50,.75,mix(-.7,.20,q)+.03*sin(t*5));e.rotation_euler=(0,-.10+.06*sin(t*4),-1.15);r.rotation_euler=(t*12,0,0);S1(t-1.3,-.45,.75);grow(T,t,.52);camh(mix((.4,-1.9,1.1),(0,-2.35,1.35),ease(p)),(0,2.0,1.35),26,t,.012+.05*math.exp(-abs(t-.55)*10))
    return u
def a_game():
    room((.04,.10,.26));c=eu('swe',(-.02,.75,0),0,'smirk',1.0);tb=box((0,.05,.42),(1.9,.75,.84),OAK(),None,bev=.03);o=carrier(None,.17,(.30,.34,.39),False,False);o.location=(.34,.0,.90);o.rotation_euler=(0,.35,.4);s,r=subby(None,.15);s.rotation_euler=(0,0,.35);T=big('WAR GAME',(0,.5,2.74),.36,Y_(2.3));Q=big('2005',(0,.5,2.40),.24,WE(1.6));key3((0,.5,1.3),1.05)
    def u(p,t): c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=.4 if t<.9 else -.3);c.idle(1.);s.location=(-.46+.30*min(1,t/.9),-.05,.93+.02*sin(t*9));grow(T,t,.36);grow(Q,t,.62);camh(mix((-.4,-2.2,1.5),(0,-2.45,1.6),ease(p)),(0,.5,1.62),26,t,.007)
    return u
def a_cook():
    room((.34,.10,.03));box((0,.3,.42),(2.2,.8,.84),DST(),None,bev=.03);pn=emp((0,.25,1.0));lathe([(.02,0),(.48,.0),(.58,.16),(.55,.16),(.45,.03),(.02,.03)],mat('pan',(.03,.03,.035),.35,.5),pn,36);cap((.52,0,.10),(1.15,-.05,.16),.04,BLK(),pn);o=carrier(pn,.14,(.36,.40,.45),False,False);F=[sph((0,0,0),(.05,.05,.09),mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10) for _ in range(9)];T=big('COOKED',(0,.3,2.12),.40,RG(),.03);key3((0,.3,1.1),.95)
    def u(p,t): z=1.0+.05*abs(sin(t*9));pn.location.z=z;pn.rotation_euler=(.10*sin(t*9),0,0);o.location=(0,0,.10+.32*abs(sin(t*9)));o.rotation_euler=(t*5,0,.4);[(setattr(q,'location',(-.36+.09*i,.22,.88+.02*sin(t*20+i))),setattr(q,'scale',(.055,.055,.10+.04*sin(t*23+i*2)))) for i,q in enumerate(F)];grow(T,t,.36);camh(mix((.4,-1.6,1.7),(0,-1.9,1.6),ease(p)),(0,.3,1.42),26,t,.010)
    return u
def b_vs():
    ring_();c=trump((-.60,.45,0),.35,'flat',1.02);P=((.17,.40,0),(.55,.40,0),(.93,.40,0),(.24,1.05,.52),(.64,1.05,.52),(1.04,1.05,.52));box((.75,1.15,.26),(1.45,.55,.52),mat('rsr',(.03,.08,.36),.6),None,bev=.03);A=[eu(n,(x,y,z),-.25,'flat',.66) for n,(x,y,z) in zip(SQ,P)];T=[big('USA',(-.58,.3,2.42),.30,BL()),big('EUROPE',(.48,.3,2.42),.25,EUT())];Q=big('WHO WINS?!',(0,.3,2.92),.34,RG())
    def u(p,t):
        c.pose(la=(1.35+.15*sin(t*9),.02),ra=(1.35-.15*sin(t*9),.02),le=1.5,re=1.5,brow=-.5,lid=.2);c.idle(1.);c.root.location.z=.05*abs(sin(t*7))
        for i,(a,(x,y,z)) in enumerate(zip(A,P)): d=1.35+.10*i;k=ease((t-d)/.18);hid(a.root,t<d);hid(a.gl,True);a.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.5,lid=.2);a.idle(1.);a.root.location=(x,y,z+2.2*(1-k)+.05*abs(sin(t*7+i)))
        grow(T[0],t,.52);grow(T[1],t,1.50);grow(Q,t,2.32);camh(mix((-.2,-2.2,1.2),(0,-2.75,1.6),ease(t/1.6)),(0,.6,mix(1.45,1.62,ease(t/1.6))),26,t,.012+.04*(math.exp(-abs(t-1.6)*8)))
    return u
# ================================================================ MONEY
def c_round():
    ring_();e=emp((0,.4,1.75));box((0,0,0),(1.45,.04,.95),PAP(),e,bev=.03);text('ROUND 1',(0,-.03,.14),.25,RED(),e,ext=.004);text('MONEY',(0,-.03,-.24),.25,mat('grn',(.02,.38,.10),.5,emit=.3),e,ext=.004);r=random.Random(3);B=[(box((0,0,-9),(.22,.02,.11),mat('bilg',(.12,.55,.22),.6,emit=.3),None,bev=0),r.uniform(-1.1,1.1),r.uniform(-.3,1.8),r.random(),r.uniform(2,6)) for _ in range(34)]
    def u(p,t): e.scale=(pops(t,.02,9),)*3;e.rotation_euler=(0,.05*sin(t*7),0);[(setattr(o,'location',(x+.1*sin(t*3+f*9),y,3.2-3.2*((f+t*.55)%1))),setattr(o,'rotation_euler',(t*w,f*6,t*w*.6))) for o,x,y,f,w in B];camh(mix((.4,-2.0,1.5),(0,-2.35,1.7),ease(p)),(0,.4,1.75),26,t,.012)
    return u
def c_stack():
    """true to scale: 954 against 559 billion dollars (2025), one brick = 56 billion"""
    W_((.02,.03,.055),.7);floor((.10,.12,.18),.5);b=mat('bil2',(.12,.42,.20),.7,noise=14);w=mat('bnd',(.85,.82,.70),.8);S_=[]
    for x,n,d0 in((-.52,17,.70),(.52,10,3.50)):
        for i in range(n): e=emp((x+.02*sin(i*2.3),.9,.06+.115*i),None,(0,0,.05*sin(i*1.7)));box((0,0,0),(.80,.46,.105),b,e,bev=.012);box((0,0,0),(.16,.47,.110),w,e,bev=.004);S_.append((e,d0+.06*i))
    T=[big('USA',(-.52,.6,2.62),.25,BL()),big('$950B',(-.52,.6,2.30),.25,BL()),big('EUROPE',(.52,.6,1.84),.20,EUT()),big('$560B',(.52,.6,1.54),.25,EUT())];light((-1.8,-2.8,3.4),(0,1,1.2),330,.5,WARM);light((2.4,-2,2.4),(.4,1,.8),150,.5,(.5,.7,1))
    def u(p,t): [setattr(e,'scale',(pops(t,d,14),)*3) for e,d in S_];[grow(o,t,d) for o,d in zip(T,(.10,1.05,3.55,4.55))];k=ease((t-.6)/1.2);camh(mix((-.45,-1.7,.7),(0,-2.75,1.4),k),(mix(-.4,0,k),.8,mix(.6,1.38,k)),25,t,.008)
    return u
def c_boss():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);m=trump((0,.9,0),0,'smirk',1.12);S_=shades(m.head);r=random.Random(5);F=[(sph((0,0,-9),r.uniform(.012,.03),mat('emb',(1,.32,.05),.4,emit=7),None,seg=6),r.uniform(-1.6,1.6),r.uniform(-.2,2.2),r.random(),r.uniform(.5,1.1)) for _ in range(60)];light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=big('FINAL BOSS',(0,.4,2.72),.36,RG(),.03)
    def u(p,t): m.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,head=(-.08,0,0));m.idle(1.);[setattr(o,'location',(x+.12*sin(t*3+f*9),y,3.2*((f+t*v*.5)%1))) for o,x,y,f,v in F];grow(T,t,.12);camh(mix((.7,-1.9,.45),(-.1,-2.2,.95),ease(p)),(0,.8,mix(1.45,1.55,p)),27,t,.012+.05*math.exp(-abs(t-.15)*10))
    return u
# ================================================================ SOLDIERS
def d_sold():
    """one pawn = 100,000 active soldiers: 13 against up to 20"""
    W_((.02,.03,.055),.7);floor((.12,.15,.22),.5);A=[]
    for i in range(13): A.append((pawn('b',(-1.0+.21*(i%4),.2+.30*(i//4),0),.72),.75+.06*i))
    for i in range(20): A.append((pawn('y',(.16+.20*(i%5),.2+.30*(i//5),0),.72),3.35+.045*i))
    T=[big('USA',(-.62,1.6,2.12),.26,BL()),big('1.3 M',(-.62,1.6,1.76),.30,BL()),big('EUROPE',(.58,1.6,2.12),.22,EUT()),big('UP TO 2 M',(.58,1.6,1.76),.185,EUT())];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.72*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];[grow(o,t,d) for o,d in zip(T,(.20,2.0,3.30,4.05))];camh(mix((-.6,-2.0,1.4),(0,-2.35,1.75),ease((t-1.)/2.)),(mix(-.3,0,ease((t-1.)/2.)),.9,.98),25,t,.007)
    return u
def d_dub():
    daysky((.30,.52,.90));lawn();P=((0,.4),(-.62,.85),(.62,.85),(-1.1,1.5),(1.1,1.5),(0,1.6));A=[eu(n,(x,y,0),0,'grin',.90,i==0) for i,(n,(x,y)) in enumerate(zip(('ita','fra','ger','swe','gbr','nld'),P))];C=Conf(50,5,.6);T=big('EASY DUB?',(0,.6,2.82),.36,Y_(2.3))
    def u(p,t):
        for i,a in enumerate(A): a.pose(la=(1.55,-.9+.25*sin(t*14+i)),ra=(1.55,-.9-.25*sin(t*14+i)),le=1.6,re=1.6,head=(0,.14*sin(t*10+i),0));a.idle(1.);a.root.location.z=.12*abs(sin(t*10+i*.5));a.root.rotation_euler.z=.25*sin(t*7+i)
        C(t);grow(T,t,.70);camh(mix((-.4,-1.9,1.),(0,-2.55,1.5),ease(p)),(0,.6,1.60),26,t,.014)
    return u
# ================================================================ GARAGE
def hall(): W_((.03,.035,.05),.7);box((0,4.4,2),(16,.1,9),mat('hwl',(.17,.19,.23),.9,noise=9),None,bev=0);box((0,0,-.05),(16,16,.1),mat('hfl',(.20,.21,.23),.45),None,bev=0)
def e_gar():
    hall();m=mat('gdr',(.42,.44,.48),.5,.3);G_=emp((0,.9,0));[box((0,0,.16+.30*i),(2.3,.07,.285),m,G_,bev=.02) for i in range(8)];[box((x,.9,1.3),(1.3,.5,3.2),mat('brk',(.32,.10,.06),.9,noise=14),None,bev=0) for x in(-1.8,1.8)];box((0,.9,3.1),(4.9,.5,1.1),mat('brk'),None,bev=0);L=light((0,1.6,2.3),(0,1.6,.4),0,.8,(1,.82,.5));t1=tank2(None,mat('tnd',(.52,.42,.25),.7),.62,1);t1.location=(0,2.5,0);Q=big('NAH.',(0,.3,2.42),.52,RG(),.03);T=big('THE GARAGE',(0,.55,2.80),.30,Y_(2.3));light((-1.6,-2.8,3.2),(0,.9,1.2),330,.5,WARM);light((2.2,-2.2,2.2),(0,.9,1.2),150,.5,(.5,.7,1))
    def u(p,t): k=ease((t-1.15)/.7);G_.location.z=2.15*k;L.data.energy=380*k;Q.scale=(pops(t,.10) if t<.88 else .001,)*3;grow(T,t,1.0);camh(mix((.3,-2.6,1.2),(0,-2.3,1.45),ease(p)),(0,.9,1.50),26,t,.008+.04*math.exp(-abs(t-.15)*12))
    return u
def e_one():
    hall();e=tank2(None,mat('tnd',(.52,.42,.25),.7),.72,1);e.rotation_euler=(0,0,.45);c=trump((.10,1.25,.82),.1,'grin',.78);S_=shades(c.head);T=big('1',(0,1.6,2.95),.62,BL(),.03);light((-2,-2.8,3.6),(0,1,1.),420,.5,WARM);light((2.4,-2,2.4),(0,1,1.),190,.5,(.5,.7,1))
    def u(p,t): e.location=(.05,1.15,.012*abs(sin(t*26)));c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3);c.idle(1.);c.root.location.z=.80+.012*abs(sin(t*26));grow(T,t,.70);camh(mix((.8,-2.5,.8),(0,-2.75,1.5),ease(p)),(0,1.1,1.42),26,t,.010)
    return u
def e_17():
    hall();cc=((.10,.25,.12),(.45,.36,.20),(.20,.24,.28),(.08,.16,.38),(.42,.08,.06),(.55,.42,.08),(.30,.32,.16),(.14,.36,.38));r=random.Random(3);A=[]
    for i in range(17): e=tank2(None,mat('tk%d'%(i%8),cc[i%8],.65),r.uniform(.17,.25),i);e.location=(-.92+.46*(i%5)+(.23 if i>=15 else 0),.15+.62*(i//5),0);e.rotation_euler=(0,0,r.uniform(-.35,.35));A.append((e,.02+.055*i,e.scale[0]))
    T=big('17',(0,2.2,2.35),.78,RG(),.03);light((-1.8,-2.6,3.8),(0,1,.3),400,.5,WARM);light((2.4,-1.8,2.6),(0,1,.3),210,.5,(.5,.7,1))
    def u(p,t): [setattr(e,'scale',(k*pops(t,d,9),)*3) for e,d,k in A];grow(T,t,.62);camh(mix((-.4,-1.9,1.2),(0,-2.2,1.9),ease(p)),(0,1.1,.92),26,t,.010)
    return u
def e_fit():
    room((.12,.14,.20));A=[eu('ger',(-.70,.95,0),.45,'flat',.86),eu('fra',(.70,.95,0),-.45,'flat',.86)];box((0,.35,.38),(1.25,.65,.76),OAK(),None,bev=.03);w=mat('plk',(.72,.52,.28),.7,noise=10);box((0,.35,.82),(.72,.50,.12),w,None,bev=.02);cyl((0,.35,.885),.135,.01,BLK(),None,v=36);s=box((0,0,0),(.30,.30,.30),mat('sqb',(.85,.08,.06),.5),None,bev=.02);T=big('NOTHING FITS',(0,.5,2.42),.26,RG());key3((0,.6,1.2),1.05)
    def u(p,t): s.location=(.02*sin(t*31),.35,1.04+.22*abs(sin(t*9)));s.rotation_euler=(0,0,.3*sin(t*5));[(a.pose(la=(2.3,-.45) if t>.5 else (.9,-.1),ra=(2.3,-.45) if t>.5 else (.9,-.1),le=1.75,re=1.75,brow=.6,look=(d*.6,-.6),head=(.12,0,d*.1)),a.idle(1.)) for a,d in zip(A,(1,-1))];grow(T,t,.48);camh(mix((.3,-2.2,1.6),(0,-2.35,1.55),ease(p)),(0,.5,1.38),26,t,.008)
    return u
# ================================================================ WHO IS IN CHARGE
def f_talk():
    room((.04,.08,.30));P=((-.78,.55),(0,.45),(.78,.55),(-.45,1.35),(.45,1.35));A=[eu(n,(x,y,0),0,'open',.84) for n,(x,y) in zip(('fra','ger','ita','swe','nld'),P)];W=(('OUI!',-.62,1.98,.02),('NEIN!',.0,2.10,.40),('SCUSA?',.60,1.98,.78),('NEJ!',-.45,2.36,1.15),('NEE!',.45,2.36,1.45));B=[]
    for i,(s,x,z,d) in enumerate(W): e=emp((x,.05,z));box((0,0,0),(.10+.085*len(s),.03,.24),mat('spb',(.94,.95,.97),.5),e,bev=.012);text(s,(0,-.022,-.01),.115,mat('sp%d_'%i,((.05,.12,.55),(.10,.10,.10),(.02,.35,.12),(.05,.20,.60),(.90,.28,.02))[i],.5),e,ext=.002);B.append((e,d))
    T=big('24 LANGUAGES',(0,.05,2.72),.225,Y_(2.3));key3((0,.6,1.3),1.05)
    def u(p,t): [(a.pose(la=(1.3+.5*sin(t*11+i*2),.4),ra=(1.3-.5*sin(t*11+i*2),.4),le=.9,re=.9,brow=-.3,head=(0,.1*sin(t*9+i),.25*sin(t*6+i*2))),a.idle(1.),a.mouth('open' if sin(t*17+i*2)>0 else 'flat')) for i,a in enumerate(A)];[(grow(e,t,d),setattr(e,'rotation_euler',(0,.08*sin(t*9+i),0))) for i,(e,d) in enumerate(B)];grow(T,t,2.18);camh(mix((.3,-2.3,1.5),(0,-2.55,1.6),ease(p)),(0,.5,1.62),26,t,.010)
    return u
def f_chaos():
    room((.05,.10,.16));f=ru.w2.old.bigphone(1.75,2.75,(.04,.06,.12));text('EUROPE GROUP CHAT',(0,-.075,1.16),.112,WE(1.5),f,ext=.003);B=[]
    for i,(s,side,cc) in enumerate((("who's the boss?",1,(.30,.30,.36)),('moi',-1,(.05,.12,.42)),('ich',-1,(.32,.25,.03)),('lunch first',-1,(.03,.25,.09)),('tea?',1,(.35,.04,.05)),('300 unread',-1,(.55,.04,.03)))):
        w=min(.14+.098*len(s),1.56);e=emp((side*(.79-w/2),-.09,.84-.36*i),f);box((0,0,0),(w,.03,.27),mat('bc%d'%i,cc,.6),e,bev=.012);text(s,(0,-.025,-.02),.135,WE(1.5),e,ext=.002);B.append((e,.06+.22*i))
    key3((0,.4,1.5),.9)
    def u(p,t): [grow(e,t,d) for e,d in B];f.rotation_euler=(-.04,.05*sin(t*38)*(t>.9)*math.exp(-(t-.9)*1.5),0);camh(mix((.4,-2.8,1.5),(0,-2.6,1.56),ease(p)),(0,.4,1.55),26,t,.010)
    return u
# ================================================================ SECRET WEAPON
def g_secret():
    W_((.006,.007,.012),.4);floor((.10,.10,.13),.4);box((0,.75,.30),(1.1,.8,.60),mat('pdl',(.10,.11,.14),.4),None,bev=.03);e=emp((0,.75,.62));k=mat('sfc',(.05,.055,.07),.35,.5);box((0,0,.14),(.86,.50,.26),k,e,bev=.04);ld=emp((0,.25,.27),e);box((0,-.25,.05),(.86,.50,.10),k,ld,bev=.04);text('TOP SECRET',(0,-.262,.14),.115,RG(),e,ext=.003);gl=box((0,0,.27),(.74,.40,.01),mat('gwl',(1,.42,.04),.4,emit=6),e,bev=0);c=eu('nld',(0,1.55,0),0,'smirk',1.0,True);L=light((0,-.6,5),(0,.75,.6),520,.2,(1,.94,.82),'SPOT',.40);L2=light((0,.3,1.2),(0,1.5,1.5),0,.5,(1,.55,.15));light((-2,-2.4,2),(0,.8,1.),26,.5,(.5,.7,1));T=big('THE DUTCH',(0,1.2,2.95),.34,mat('ort',(1,.42,.05),.4,emit=2.6))
    def u(p,t): k_=ease((t-1.55)/.5);ld.rotation_euler=(-1.75*k_,0,0);L2.data.energy=260*k_;c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3);c.idle(1.);c.root.location.z=mix(-1.3,.0,ease((t-1.75)/.4));hid(c.root,t<1.7);hid(c.gl,t<1.7);grow(T,t,2.30);camh(mix((.3,-1.4,1.5),(0,-2.25,1.6),ease(t/2.2)),(0,.8,mix(.95,1.58,ease((t-1.2)/.9))),26,t,.005)
    return u
def g_earth():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.2);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(130)];e,tl,C=geo.earth_globe(5.,50.,hot=(),states=False,em=.25);hid(C,True);light((5,-5,3),(0,0,0),900,.6,(1,.93,.84));P=pin((0,-1.02,.0),mat('ort',(1,.42,.05),.4,emit=2.6),1.3);T=big('ONLY ONE',(0,-.6,1.42),.30,mat('ort',(1,.42,.05),.4,emit=2.6));R_=[tor((0,-1.05,0),.2,.008,mat('ort'),None,(pi/2,0,0)) for _ in range(2)]
    def u(p,t): grow(P,t,.25,1.3);[setattr(o,'scale',(.3+1.8*((t*1.1+i*.5)%1),)*3) for i,o in enumerate(R_)];grow(T,t,.30);camh((0,mix(-6.5,-4.4,ease(p*1.2)),.12),(0,0,.10),25,t,.003)
    return u
def g_mach():
    room((.10,.06,.20));w=mat('mcw',(.82,.84,.88),.3);box((0,1.15,1.35),(2.0,.9,1.5),w,None,bev=.08);box((0,.69,1.72),(1.5,.03,.38),mat('mcs',(.03,.04,.08),.2),None,bev=.02);text('DO NOT TOUCH',(0,.665,1.68),.135,mat('gt',(.35,1,.55),.4,emit=2.),None,ext=.002);cyl((0,.75,.72),.13,.22,DST(),None,bev=.02,r2=.17);be=cyl((0,.55,.42),.030,.62,mat('bem',(.55,.15,1),.4,emit=9),None);W=emp((0,.55,.10));cyl((0,0,0),.60,.03,mat('waf',(.35,.40,.62),.12,.9),W,v=60);[box((-.42+.14*i,-.42+.14*j,.02),(.115,.115,.012),mat('chp%d'%((i+j)%3),((.55,.25,.75),(.18,.45,.80),(.85,.62,.20))[(i+j)%3],.25,.7,emit=.25),W,bev=0) for i in range(7) for j in range(7) if (i-3)**2+(j-3)**2<11];L=light((0,.1,.55),(0,.55,.1),0,.2,(.6,.25,1));T=big('CHIP MACHINE',(0,.6,2.42),.255,Y_(2.3));key3((0,.7,1.2),1.)
    def u(p,t): W.rotation_euler=(.0,0,t*1.3);f=.5+.5*sin(t*38);be.scale=(.7+.7*f,.7+.7*f,1);L.data.energy=60+120*f;grow(T,t,.85);camh(mix((.5,-1.9,.9),(0,-2.4,1.5),ease(p)),(0,.6,mix(.7,1.35,ease(p))),26,t,.008)
    return u
def g_phone():
    room((.05,.10,.26));c=trump((-.50,.80,0),.35,'open',.95);o=emp((.45,.40,1.30),None,(0,-.08,-.12));g=mat('oph',(.30,.31,.30),.6);box((0,0,0),(.46,.20,1.05),g,o,bev=.05);cap((.16,0,.5),(.16,0,.98),.030,BLK(),o);box((0,-.105,.30),(.32,.01,.16),mat('osc',(.35,.50,.25),.4,emit=.7),o,bev=0);[box((-.11+.11*i,-.105,.10-.13*j),(.075,.03,.075),PAP(),o,bev=.01) for i in range(3) for j in range(4)];D=sweat(c);T=big('NEW PHONE: 1985',(0,.3,2.52),.205,RG());key3((0,.5,1.4),1.)
    def u(p,t): c.pose(la=(2.3,-.45),ra=(2.3,-.45),le=1.75,re=1.75,brow=.6,look=(.8,-.1),head=(0,.05*sin(t*40),.2));c.idle(1.);drip(D,t);o.rotation_euler=(0,-.08+.05*sin(t*30)*(t>.9),-.12);grow(T,t,.85);k=pops(t,.10,8);o.scale=(k,)*3;camh(mix((.3,-2.2,1.4),(0,-2.35,1.6),ease(p)),(0,.5,1.62),26,t,.010)
    return u
def g_aura():
    room((.42,.14,.01));c=eu('nld',(0,.5,0),0,'smirk',1.05,True);r=random.Random(6);A=[(star((0,0,-9),.07,EUT()),r.uniform(-1,1),r.random()) for _ in range(16)];T=big('+1000 AURA',(0,.35,2.52),.27,GG(),.03);key3((0,.4,1.5),1.)
    def u(p,t): c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,head=(-.06,0,.08*sin(t*3)));c.idle(1.);[(setattr(o,'location',(x,.9,2.9*((f+t*.45)%1))),setattr(o,'rotation_euler',(0,t*3+f*6,0))) for o,x,f in A];grow(T,t,.62);camh((mix(.3,0,p),mix(-2.2,-1.8,ease(p)),1.55),(0,.4,1.70),26,t,.006)
    return u
# ================================================================ SAME TEAM
def h_team():
    daysky((.34,.46,.70));lawn((.20,.40,.14));P=((-.55,.60),(.58,.60),(-1.05,1.25),(1.05,1.25),(-.42,1.70),(.42,1.70));c=trump((0,.45,0),0,'flat',1.0);A=[eu(n,(x,y,0),0,'flat',.88) for n,(x,y) in zip(SQ,P)];b=emp((0,1.9,2.55));box((0,0,0),(2.1,.05,.52),mat('ntb',(.02,.10,.42),.6),b,bev=.02);text('SAME TEAM',(0,-.035,-.0),.27,WE(1.6),b,ext=.004);n=big('NATO',(0,.6,3.02),.36,BL());C=Conf(44,5,.6)
    def u(p,t):
        k=ease((t-1.72)/.2)
        for i,a in enumerate([c]+A):
            if k<.5: a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.3,look=((.9 if i%2 else -.9),0),head=(0,0,.25*(1 if i%2 else -1)))
            else: a.pose(la=(1.5,1.05),ra=(1.5,1.05),le=.5,re=.5,brow=.2,head=(0,.10*sin(t*6+i),0))
            a.idle(1.);a.mouth('flat' if k<.5 else 'grin');a.root.location.z=.08*abs(sin(t*8+i))*k
        b.scale=(pops(t,1.75,8),)*3;grow(n,t,3.12);C(t,1.75);camh(mix((-.5,-1.9,1.),(0,-2.75,1.6),ease(t/1.9)),(0,.7,mix(1.45,1.75,ease(t/1.9))),26,t,.012)
    return u
def h_green():
    W_((.30,.46,.70),1.,(.95,.85,.78));w=Sea(cy=9,w=40,d=40,amp=.06);clouds(20,8,5,(.95,.95,.97));ic=mat('icf',(.80,.90,.96),.35);cyl((0,1.2,.05),1.75,.30,ic,None,v=11,bev=.05);[cyl((x,y,.35),r,h,ic,None,v=6,r2=.02) for x,y,r,h in((-.7,2.3,.5,1.1),(.2,2.5,.7,1.7),(.95,2.2,.45,.9))];c=trump((-.72,.75,.20),1.0,'open',.76);d=eu('swe',(.72,.75,.20),-1.0,'open',.76);[o.data.materials.clear() or o.data.materials.append(JM('r',REDC)) for o in d.body.children if o.type=='MESH' and any(m and m.name in('j_b','j_y') for m in o.data.materials)];rp=cap((-.62,.62,.98),(.62,.62,.98),.030,mat('rop',(.62,.46,.24),.9));fl=emp((0,.60,.98));box((0,0,-.12),(.10,.02,.24),RED(),fl,bev=0);T=big('GREENLAND',(0,.5,2.32),.30,BL());light((-4,-5,6),(0,1,1),850,.8,(1,.91,.78));light((4,-3,3),(0,1,1),240,1,(.6,.8,1))
    def u(p,t): w.set(t);s=.10*sin(t*7);[(a.pose(la=(1.45,-.12),ra=(1.45,-.12),le=.35,re=.35,brow=-.5,lean=-.22),a.idle(1.)) for a in(c,d)];c.root.location.x=-.72+s;d.root.location.x=.72+s;rp.location.x=s;fl.location.x=s;grow(T,t,1.10);camh(mix((.15,-2.75,1.2),(0,-2.75,1.45),ease(p)),(0,.8,1.35),26,t,.012)
    return u
# ================================================================ QUIET PART
def i_nukes():
    W_((.008,.010,.018),.4);floor((.05,.06,.08),.4);A=[]
    for d in(-1,1): e=w2.old.rocket();e.location=(d*.55,.9,0);e.scale=(.92,)*3;A.append(e)
    T=[big('USA',(-.55,.8,2.02),.21,BL()),big('EUROPE',(.55,.8,2.02),.185,EUT())];Q=big('NOBODY WINS',(0,.8,2.46),.25,WE(1.5));[light((d*.55,-.2,4.2),(d*.55,.9,.6),420,.12,(1,.72,.30) if d>0 else (.45,.62,1),'SPOT',.34) for d in(-1,1)];light((0,-2.6,1.6),(0,.9,.8),28,.8,(.7,.8,1))
    def u(p,t): [setattr(o,'scale',(pops(t,.7+.2*i,4),)*3) for i,o in enumerate(T)];Q.scale=(pops(t,2.35,5),)*3;camh(mix((.3,-2.9,1.35),(0,-2.45,1.35),ease(p)),(0,.9,1.35),25,t,.003)
    return u
# ================================================================ END
def k_end():
    ring_();c=trump((-.66,.45,0),.2,'smirk',1.12);P=((.17,.40,0),(.55,.40,0),(.93,.40,0),(.24,1.05,.52),(.64,1.05,.52),(1.04,1.05,.52));box((.75,1.15,.26),(1.45,.55,.52),mat('rsr',(.03,.08,.36),.6),None,bev=.03);A=[eu(n,(x,y,z),-.15,'smirk',.66) for n,(x,y,z) in zip(SQ,P)];Z=[0]+[z for _,_,z in P];r=random.Random(4);B=[(pawn('bywrg'[i%5],(.05+.17*(i%8),2.0+.25*(i//8),0),1.9),r.random()*6) for i in range(24)];T=big('WHO YOU GOT?',(0,.3,3.02),.32,Y_(2.3));N=[big('1 BOSS',(-.60,.1,2.52),.22,BL()),big('30 GUYS',(.52,.1,2.52),.21,EUT())];La=light((-.66,-.8,4.6),(-.66,.5,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((.55,-.8,4.6),(.55,.9,.6),0,.15,(1,.85,.45),'SPOT',.46)
    def u(p,t):
        a_=1 if .60<t<1.95 else .5*(t>3.4);b_=1 if 2.0<=t<3.4 else .5*(t>3.4);La.data.energy=1000*a_;Lb.data.energy=1000*b_
        for i,(q,on) in enumerate([(c,a_)]+[(a,b_) for a in A]): q.pose(la=(mix(1.3,2.75,ease(on)),.2),ra=(mix(1.3,2.75,ease(on)),.2),le=mix(1.5,.3,ease(on)),re=mix(1.5,.3,ease(on)),brow=-.3,head=(0,.08*sin(t*6+i*pi),0));q.idle(1.);q.root.location.z=Z[i]+.08*on*abs(sin(t*9+i));q.mouth('open' if on==1 else 'smirk')
        [setattr(o.location,'z',.12*b_*abs(sin(t*8+f))) for o,f in B];grow(N[0],t,.65);grow(N[1],t,2.05);grow(T,t,3.35);camh(mix((-.3,-2.5,1.4),(0,-2.75,1.65),ease(p*1.5)),(0,.5,1.70),26,t,.010)
    return u
CUTS=[(0,a_sub,'cut'),(1.88,a_sink,'cut'),(4.40,a_game,'cut'),(6.10,a_cook,'cut'),(7.25,b_vs,'whip'),(10.30,b_note,'cut'),(12.95,c_round,'whip'),(14.35,c_stack,'cut'),(19.85,c_boss,'cut'),(21.15,d_sold,'whip'),(26.20,d_dub,'cut'),(28.05,e_gar,'cut'),(30.00,e_one,'cut'),(31.85,e_17,'cut'),(33.85,e_fit,'cut'),(35.60,f_talk,'whip'),(39.20,f_chaos,'cut'),(41.35,g_secret,'cut'),(44.60,g_earth,'zoom'),(46.10,g_mach,'cut'),(48.40,g_phone,'cut'),(50.00,g_aura,'cut'),(52.30,h_team,'whip'),(56.45,h_green,'whip'),(58.28,i_nukes,'black'),(61.40,k_end,'whip')]
END=66.9
