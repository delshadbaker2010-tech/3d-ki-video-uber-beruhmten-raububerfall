"""USA vs. Japan, a friendly debate on the 3D flag map across the Pacific: the toy train of 1854 and the officials who rode on its roof, soldiers, fast trains, the biggest ocean, American soldiers who already live in Japan, a promise that gets confusing, carriers as the deciding round. The line about 1945 is quiet and shows only paper lanterns on water. Generic figures, no real people, no logos."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;_gj=_load('ger_jpn','ger_jpn/scenes.py');trn=_gj.trn;deep_=_gj.deep_;Bub_=_gj.Bub_;_g=_load('gbr_ger','gbr_ger/scenes.py');puffs=_g.puffs;puff=_g.puff;_w=_load('us_world','us_world/scenes.py');carrier=_w.carrier;soldier=_w.soldier;am=_load('usa_mexico','usa_mexico/scenes.py').am;Ld=_load('ind_jpn','ind_jpn/scenes.py')
# the map runs across the Pacific, so everything in the Americas moves 360 degrees to the east
_D=gm.data()
for _n in list(_D): _D[_n]=[[[x+360,y] for x,y in r] if max(p[0] for p in r)<-25 else r for r in _D[_n]]
NAT.update(sam=('uuu',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);UST=lambda:mat('ust',(.35,.62,1),.4,emit=2.3);JPT=lambda:mat('jpt',(1,.90,.90),.4,emit=2.1)
def usa_(loc,rz=0,mood='smirk',k=1.): return am(loc,rz,mood,1.03*k)
def sam(loc,rz=0,mood='smirk',k=1.,c=(.05,.07,.20)):
    """official of 1854: dark robe with a light collar and a belt, hair in a topknot"""
    q=nat('sam',loc,rz,mood,k);nohair(q);H=q.head;h=mat('jph',(.018,.016,.030),.4);hair0(H,h);m=mat('rb%d'%int(c[0]*99+c[2]*9),c,.85,noise=16);f=_w._rad;o=lathe([(.01,.10),(.37,.10),(.375,.24),(.365,.40)]+[(f(z)*1.07,z) for z in(.52,.58,.72,.82,.92,1.02,1.10)]+[(.10,1.17),(.01,1.18)],m,q.body,36);o.scale=(1,.89,1);w=mat('clw',(.90,.88,.82),.8);[cap((d*.15,-.17,1.12),(-d*.03,-.305,.70),.026,w,q.body) for d in(-1,1)];tor((0,0,.62),.335,.035,mat('blt',(.55,.10,.06),.7),q.body).scale=(1,.90,1);[o_.data.materials.__setitem__(0,m) for o_ in q.root.children_recursive if o_.type in('MESH','CURVE') and o_.data.materials and o_.data.materials[0] and o_.data.materials[0].name.split('.')[0]==JM('u',C_['u']).name.split('.')[0]];sph((0,.06,.80),(.10,.10,.06),h,H,seg=18);cap((0,.16,.86),(0,-.12,.90),.045,h,H);return q
A_=dict(n='United States of America',t='USA',h=.58,flag=('us',{'panel':1}),f=usa_,at=(266,40.0),view=(263,41.5,11.6,.80,-.04),num=(263,23.5),col=UST,pc='b',tk=(.30,.27,.17),k=1.30,win=5.6)
B_=dict(n='Japan',t='JAPAN',h=.50,flag=('jp',dict(main=4,disc=(138.2,36.3,1.75))),f=jpn,at=(139.6,38.4),view=(138.0,35.6,4.4,.80,-.05),num=(146.2,35.6),col=JPT,pc='r',tk=(.20,.25,.17),k=.44,win=2.2)
D=Duel(A_,B_,(112,302,6,64),.28,48.,((247,44,.5),(250,41,.5),(253,38.5,.55),(241,37.5,.45)))
SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
# ================================================================ HOOK: the toy train of 1854
def toy(p=None,k=1.):
    """small steam engine with tender and a tiny carriage, nose toward -y; returns root, wheels, riders' seat"""
    e=emp((0,0,0),p);e.scale=(k,)*3;g=mat('tye',(.03,.16,.08),.35,.2);b=mat('tyb',(.80,.52,.14),.25,.8);d=mat('tyd',(.02,.02,.025),.5);r=mat('tyr',(.55,.03,.03),.4);W=[]
    cyl((0,-.95,.42),.22,.95,g,e,(pi/2,0,0),bev=.02);cyl((0,-1.45,.42),.235,.06,b,e,(pi/2,0,0),bev=.01);[cyl((0,y,.42),.228,.04,b,e,(pi/2,0,0)) for y in(-1.15,-.75)];cyl((0,-1.28,.78),.07,.34,d,e,r2=.12);sph((0,-.90,.68),(.10,.10,.12),b,e,seg=18);box((0,-.32,.62),(.52,.44,.74),g,e,bev=.03);box((0,-.32,1.02),(.62,.54,.06),r,e,bev=.02);box((0,-.545,.78),(.34,.01,.20),mat('cpy',(.05,.09,.14),.05),e,bev=0);sph((0,-1.50,.62),(.07,.05,.07),mat('hdl',(1,.95,.7),.3,emit=12),e,seg=12);box((0,-.85,.16),(.44,1.4,.08),d,e,bev=.01);box((0,-1.60,.12),(.44,.10,.12),r,e,bev=.02)
    box((0,1.05,.52),(.62,1.75,.60),r,e,bev=.05);box((0,1.05,.86),(.74,1.90,.07),mat('tyc',(.86,.78,.58),.6),e,bev=.02);[box((s*.315,.45+.40*i,.60),(.01,.24,.26),mat('wng',(.03,.05,.09),.1),e,bev=0) for s in(-1,1) for i in range(4)];box((0,1.05,.17),(.46,1.8,.08),d,e,bev=.01)
    for s in(-1,1):
        for y,R_ in((-1.25,.13),(-.85,.18),(-.38,.18),(.45,.13),(1.60,.13)): q=emp((s*.25,y,R_),e);cyl((0,0,0),R_,.05,r,q,(0,pi/2,0),bev=.01);box((0,0,0),(.06,.03,R_*1.7),b,q,bev=0);W.append(q)
    return e,W
def field():
    daysky((.34,.58,.90));box((0,10,-.05),(60,50,.1),mat('fld',(.30,.38,.10),.95,noise=8),None,bev=0);s=mat('fuj',(.20,.28,.45),.95,noise=5);w=mat('fus',(.93,.95,.98),.9);cyl((1.6,24,3.0),7.5,6.4,s,None,r2=.9,v=40);cyl((1.6,24,5.45),2.75,1.5,w,None,r2=.88,v=40);p=mat('sak',(1,.52,.62),.95,noise=10);[(cap((x,y,0),(x,y,1.2),.09,OAK(),None),[sph((x+a,y+b,1.6+c),(.55,.5,.45),p,None,seg=16) for a,b,c in((-.3,0,0),(.35,.1,.1),(0,-.1,.4))]) for x,y in((-3.0,6),(3.3,7),(-4.6,9))]
def ring_track(cx,cy,R_):
    [tor((cx,cy,.03),R_+d*.19,.022,STEEL(),None) for d in(-1,1)];sl=mat('slp',(.20,.13,.08),.9);[box((cx+R_*cos(a),cy+R_*sin(a),.0),(.56,.11,.05),sl,None,rot=(0,0,a),bev=.01) for a in[2*pi*i/44 for i in range(44)]]
def a_roof():
    field();ring_track(0,2.5,1.9);e,W=toy(None,.82);S_=[sam((0,y,.72),0,'open',.62,c) for y,c in((.55,(.05,.07,.20)),(1.45,(.22,.05,.06)))];[setattr(c.root,'parent',e) for c in S_];PF=[sph((0,0,-9),(.1,)*3,mat('stm',(.96,.96,.97),.95,alpha=.5),None,seg=12) for _ in range(14)];H=hud(('A TOY TRAIN?!',.34,INK(),.05,2.16),('ON THE ROOF!!',.37,RDK(),2.22,99),y=1.0)
    def at(t): return -pi/2+1.30-.52*t
    def u(p,t):
        a=at(t);x,y=1.9*cos(a),2.5+1.9*sin(a);e.location=(x,y,.05+.012*abs(sin(t*18)));e.rotation_euler=(0,.03*sin(t*14),a);[setattr(q,'rotation_euler',(t*9,0,0)) for q in W]
        for i,c in enumerate(S_): (c.pose(la=(2.6,.3+.2*sin(t*13)),ra=(2.6,.3-.2*sin(t*13)),le=.2,re=.2,brow=.7,look=(.5*sin(t*4+i),0)) if i==0 or t>2.1 else c.pose(la=(1.1,-.25),ra=(1.1,-.25),le=.9,re=.9,brow=.95));c.root.rotation_euler=(0,0,-a);c.root.location.z=.72+.05*abs(sin(t*9+i));c.idle(1.);c.mouth('open')
        for i,o in enumerate(PF): f=(t*.9+i/14)%1;b=at(t-f*.9);o.location=((1.9+.0*f)*cos(b-.55)+.1*sin(i*3),2.5+1.9*sin(b-.55),.95+1.1*f);o.scale=(.07+.20*f,)*3
        b=a+.42;cx,cy=1.9*cos(b),2.5+1.9*sin(b);titles(H,t);k=ease((t-2.05)/.35);camh(mix(mix((1.5,-1.6,.55),(.5,-2.7,1.55),ease(t/1.3)),(cx*.6,-2.0,1.75),k),mix((cx*.8,cy,1.15),(cx*.9,cy,1.50),max(k,ease(t/1.3)*.7)),29,t,.012+.04*math.exp(-abs(t-2.5)*6))
    return u
def a_gift():
    field();b=emp((0,1.5,0));rd=mat('gbx',(.75,.04,.06),.5);gd=mat('gbr',(1,.72,.16),.3,.5);box((0,0,.36),(1.5,.95,.72),rd,b,bev=.03);[box((0,y,.36),(.20,.01,.72),gd,b,bev=0) for y in(-.48,)];L=emp((0,0,.74),b);box((0,0,.05),(1.6,1.05,.14),rd,L,bev=.03);box((0,0,.055),(.21,1.06,.145),gd,L,bev=.01);[tor((d*.19,0,.24),.16,.05,gd,L,(pi/2,0,d*.3)) for d in(-1,1)];e,W=toy(None,.50);a=usa_((-.92,.85,0),.3,'grin',.86);s=sam((.92,.85,0),-.3,'flat',.80);CF=Conf(50,4,.8);H=hud(('IT WAS A GIFT...',.31,INK(),.05,.86),('FROM AMERICA!!',.33,RDK(),.92,99),y=1.0)
    def u(p,t):
        k=ease((t-.72)/.35);L.location=(.35*k,.25*k,.74+1.6*k);L.rotation_euler=(.6*k,.9*k,0);e.location=(0,1.5,mix(.05,.92,k)+.05*sin(t*6)*k);e.rotation_euler=(0,0,-.9+.5*sin(t*1.5));hid(e,t<.72);[setattr(q,'rotation_euler',(t*9,0,0)) for q in W]
        a.pose(la=(1.25,.35),ra=(1.5,.9),le=.4,re=.5,brow=-.1,look=(.7,0));s.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.3,look=(-.7,-.2)) if t<.8 else s.pose(la=(2.6,.35),ra=(2.6,.35),le=.2,re=.2,brow=.95,look=(-.7,.2));[c.idle(1.) for c in(a,s)];a.mouth('grin');s.mouth('flat' if t<.8 else 'open');CF(t,.8) if t>.8 else CF(0,9);titles(H,t);camh(mix((-.8,-2.1,1.0),(0,-3.0,1.75),ease(t/.9)),(0,1.1,1.25),29,t,.010+.05*math.exp(-abs(t-.85)*8))
    return u
def a_what():
    W_((.14,.05,.04),.9,(.95,.40,.20));s=sam((0,.75,0),0,'open',1.05);a=usa_((.85,1.7,0),-.3,'grin',.85);r=random.Random(2);ln=mat('spd_',(1,.85,.55),.5,emit=1.3);[cap((1.6*cos(q),3.2,1.5+1.6*sin(q)),(3.6*cos(q),3.2,1.5+3.6*sin(q)),.02+.03*r.random(),ln,None) for q in[2*pi*i/26 for i in range(26)]];light((-1.8,-2.4,3.2),(0,.7,1.4),330,.5,(1,.9,.78));light((2.2,-2,2),(0,.7,1.3),200,.5,(1,.6,.4));H=hud(('BRO, WHAT?!',.42,Y_(2.3),.06,99),y=1.05)
    def u(p,t): s.pose(la=(2.7,.55),ra=(2.7,.55),le=1.5,re=1.5,brow=.98,look=(.0,0));s.root.rotation_euler=(0,.05*sin(t*26),0);a.pose(la=(.4,.1),ra=(1.4,.4),le=.4,re=.5,brow=-.1,look=(-.6,0));[c.idle(1.) for c in(s,a)];s.mouth('open');a.mouth('grin');titles(H,t);camh(mix((0,-2.9,1.7),(0,-1.35,1.62),ease(t/.9)),(0,.7,1.58),27,t,.014)
    return u
def b_vs(): return D.vs(.05,.70,.34)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.245,Y_(2.3),.03,1.38),[dict(i=1,t=0,tt=[('JAPAN',.50,JPT(),1.44,3.02),(SC[0],.15,SC[2](),.05,3.02,.56)],kind='pawn',n=9,d=.22,ps=.55,ts=1.55,dt=.06,vals=['60,000','140,000','220,000'],tv=2.25,ns=.34,ne=3.05,num=(138.6,30.9)),dict(i=0,t=3.18,tt=[('USA',.58,UST(),3.22,4.74),('1.3 MILLION!!',.34,WE(2.),4.80,5.38)],kind='pawn',n=64,d=.52,ps=1.15,ts=3.5,dt=.022,vals=['400,000','900,000','1,300,000'],tv=4.15,ns=.86,ne=5.4)],(5.46,'1 : 0 USA',.42,0))
def rail_(c=None):
    field();L=[box((d*.36,10,.05),(.06,50,.09),STEEL(),None,bev=.01) for d in(-1,1)];return [box((0,0,.0),(1.15,.17,.07),mat('slp',(.20,.13,.08),.9),None,bev=.01) for i in range(26)]
def slp(S_,t,v): [setattr(o,'location',(0,-3+((i*.6+t*-v)%15.6),.0)) for i,o in enumerate(S_)]
def d_us():
    S_=rail_();e=trn(None,.86,(.04,.13,.50),(.80,.83,.88));box((0,-.1,.0),(.01,.01,.01),RED(),e);a=usa_((0,.95,1.15),0,'grin',.84);a.root.parent=e;PL=[box((0,0,-9),(.12,.12,1.9),OAK(),None,bev=.01) for _ in range(6)];H=hud(('ROUND 2: TRAINS!',.285,INK(),.04,1.28),("AMERICA'S FASTEST",.245,mat('usk',(.02,.08,.42),.8),1.34,2.42),('160 MPH',.52,mat('usk',(.02,.08,.42),.8),2.48,99),y=1.0)
    def u(p,t):
        slp(S_,t,9);e.location=(0,mix(5.5,1.9,ease(t/1.1)),.03+.01*sin(t*40));[setattr(o,'location',((-1.6 if i%2 else 1.6),12-((i*2.5+t*11)%15),.9)) for i,o in enumerate(PL)];(yes(a) if t<2.4 else cross_(a));a.idle(1.);a.mouth('open' if t<2.4 else 'grin');titles(H,t);camh(mix((1.5,-1.3,.5),(.1,-2.5,1.9),ease(t/1.3)),mix((0,2.4,1.3),(0,2.,1.95),ease(t/1.2)),29,t,.014)
    return u
def d_jp():
    S_=rail_();e=trn(None,.86,(.92,.94,.97),(.04,.20,.62));j=jpn((0,.95,1.15),0,'smirk',.84);j.root.parent=e;sg=shades(j.head,True);r=random.Random(4);SP=[(box((0,0,-9),(.02,1.3,.02),mat('spl',(1,1,1),.5,emit=1.2),None,bev=0),r.uniform(-1.9,1.9),r.uniform(.4,3.0),r.random()) for _ in range(34)];H=hud(('AND JAPAN?',.37,INK(),.05,.92),('200 MPH!!',.33,RDK(),.98,1.98,.74),('1 : 1',.60,INK(),2.04,99,.72),y=1.0)
    def u(p,t):
        f=t>.9;v=6 if not f else 24;slp(S_,t,v);e.location=(0,mix(7.5,1.9,ease((t-.35)/.65)),.03+.012*sin(t*50));e.rotation_euler=(0,.02*sin(t*22),0);sg.scale=(1,)*3
        for o,x,z,q in SP: o.location=(x if abs(x)>.9 else x+1.4*(1 if x>0 else -1),9-((q*12+t*26)%12),z) if f else (0,0,-9)
        (j.pose(la=(1.5,.95),ra=(1.5,.95),le=.1,re=.1,brow=-.2) if t<2.0 else yes(j));j.root.rotation_euler=(0,.10*sin(t*7),.35 if t<2. else 0);j.idle(1.);j.mouth('grin' if t<2. else 'open');titles(H,t);camh(mix((-1.6,-1.2,.45),(0,-2.5,1.9),ease((t-.5)/.9)),mix((0,3.,1.3),(0,2.,1.95),ease((t-.3)/.9)),mix(29,33,sm(.9,1.2,t)),t,.010+.03*f)
    return u
def d_gift():
    S_=rail_();[setattr(o,'location',(0,2.9+0*i,-.2)) for i,o in enumerate(S_)]
    for o in list(lib.S.collection.objects):
        if o.type=='MESH' and abs(abs(o.location.x)-.36)<.001 and abs(o.location.y-10)<.01: o.location=(o.location.x,o.location.y,-3)
    e=trn(None,.8,(.92,.94,.97),(.04,.20,.62));e.rotation_euler=(0,0,-pi/2);[box((0,3.6+d*.3,.05),(40,.06,.09),STEEL(),None,bev=.01) for d in(-1,1)];a=usa_((-.08,.85,0),0,'grin',1.0);ty,W=toy(None,.40);S2=sweat(a);ht=puffs(8,.5);H=hud(('AMERICA GAVE THEM',.255,mat('usk',(.02,.08,.42),.8),.05,1.68),('A TRAIN...',.38,mat('usk',(.02,.08,.42),.8),1.74,2.88),('...AND LOST!!',.37,RDK(),2.94,99),y=1.0)
    def u(p,t):
        o=t>2.9;q=max(0,t-2.55);e.location=(-9+17*q,3.6,.03);hid(e,t<2.5)
        if not o: a.pose(la=(1.15,-.35),ra=(1.15,-.35),le=.7,re=.7,brow=.2,look=(0,-.5))
        else: a.pose(la=(.9,-.2),ra=(.9,-.2),le=.5,re=.5,brow=.95,look=(.9*sin(t*2.5),.1))
        ty.location=(-.08,.38,mix(.92,.80,sm(2.9,3.2,t)));ty.rotation_euler=(0,0,pi/2-.25+.1*sin(t*3));[setattr(w,'rotation_euler',(t*8,0,0)) for w in W];puff(ht,t,(-.60,.36,1.20),.5,.06,.55);a.idle(1.);a.mouth('grin' if not o else 'sad');drip(S2,t if o else -9);titles(H,t);camh(mix(mix((.9,-1.6,1.2),(0,-2.2,1.55),ease(t/1.2)),(0,-2.9,1.6),sm(2.6,3.1,t)),mix((-.05,.5,1.15),(0,1.1,1.45),sm(2.6,3.1,t)),29,t,.008+.05*math.exp(-abs(t-3.1)*6))
    return u
# ================================================================ STRATEGY
def g_ocean():
    """the real way across the Pacific, seen from above"""
    M=D.map();P0=M.P(236,36);P1=M.P(147,35.5);e=emp(tuple(P0));sh=warship(e,.42,(.50,.55,.62));sh.rotation_euler=(0,0,-pi/2);a=usa_((0,0,.25),0,'grin',.78);a.root.parent=e;lean(a,-.25);S2=sweat(a);j=jpn(M.P(139.6,38.4,M.top),0,'smirk',.62);lean(j);dm=mat('dsh',(1,.8,.1),.5,emit=1.6);N=46;DS=[box(tuple(P0.lerp(P1,i/N)+Vector((0,0,.05))),(.24,.11,.03),dm,None,bev=0) for i in range(N)];H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,1.14),('CROSS THIS?!',.36,WE(2.),1.20,1.96),('BIGGEST OCEAN EVER!!',.235,WE(2.),2.02,99))
    def u(p,t):
        k=min(1,max(0,(t-1.0)/2.7));q=P0.lerp(P1,k*.94);e.location=q+Vector((0,0,.02+.03*sin(t*7)));e.rotation_euler=(.04*sin(t*6),.05*sin(t*5),0)
        for i,o in enumerate(DS): o.scale=tuple(c if i/N>k*.94 and t>.7 else .001 for c in(.24,.11,.03))
        (fists(a,t) if t<1.1 else a.pose(la=(1.4,.8),ra=(1.4,.8),le=.6,re=.6,brow=.95,look=(-.8,.2)));a.idle(1.);a.mouth('grin' if t<1.1 else 'open');drip(S2,t if t>1.3 else -9);cross_(j);j.idle(1.);j.mouth('grin');titles(H,t)
        m=sm(1.0,1.7,t)*(1-sm(2.9,3.5,t));look(q+Vector((-1.2*sm(.9,1.5,t)*(1-sm(3.,3.6,t)),0,.55)),3.9+5.2*m,.55+.35*m,mix(.45,-.1,ease(t/2)),t=t,amt=.008)
    return u
def g_sub():
    deep_();A=submarine(None,.50);B=submarine(None,.42);j=jpn((0,-.85,.36),0,'smirk',1.12);k2=jpn((0,-.85,.36),0,'smirk',1.12);j.root.parent=A;k2.root.parent=B;bb=Bub_(26,1,1.9,.8,3.6);light((0,-2.4,2.2),(0,1,1.2),330,.6,(.8,.93,1));mk=mat('nmk',(.03,.03,.05),.8)
    for c in(j,k2): sph((0,-.02,.07),(.40,.385,.20),mk,c.head)
    H=hud(("JAPAN'S SUBMARINES",.24,JPT(),.72,1.90),('SUPER QUIET...',.28,WE(1.7),1.96,2.84),('SHHH...',.46,WE(1.7),2.90,99),y=1.0)
    def u(p,t):
        bb(t*.5);o=t>1.9;A.location=(mix(1.9,-.28,ease((t-.3)/1.3)),.95,.52+.03*sin(t*2));A.rotation_euler=(0,0,-pi/2);B.location=(mix(3.2,.75,ease((t-.6)/1.5)),2.3,1.05+.03*sin(t*2+1));B.rotation_euler=(0,0,-pi/2);j.root.rotation_euler=k2.root.rotation_euler=(0,0,pi/2)
        for c in(j,k2): (cross_(c) if not o else c.pose(la=(.4,.1),ra=(1.72,-.52),le=.4,re=1.62,brow=.2,lid=.35,look=(.8*sin(t*2.2),0)));c.idle(.6)
        titles(H,t);camh(mix(mix((1.0,-2.0,1.0),(0,-2.9,1.55),ease(t/1.6)),(-.25,-1.7,1.50),sm(2.2,3.0,t)),mix((.1,1.,1.30),(-.28,1.,1.38),sm(2.2,3.0,t)),28,t,.004)
    return u
# ================================================================ THEY ALREADY LIVE THERE
def g_live():
    M=D.map();jp=M.P(140.4,39.6,M.top);j=jpn(jp,0,'smirk',.44);lean(j);a=usa_(M.P(266,40,M.top),0,'grin',1.3);lean(a);G_=M.grid('Japan',.155,(jp,),.26,.05);random.Random(4).shuffle(G_);G_=G_[:30];PS=[(pawn('b',v,.44),i) for i,v in enumerate(G_)];S2=sweat(j);n=num((0,0,-30),['10,000','30,000','50,000'],.33,UST(),1.38);H=hud(('BUT WAIT...',.38,Y_(2.3),.05,.78),('50,000',.58,UST(),.84,2.68,.98),('US SOLDIERS',.25,UST(),.90,2.68,.75),('LIVE IN JAPAN?!',.29,Y_(2.3),2.74,99));v0=(M.P(138.4,35.9,.3),4.3,.80,-.05)
    def u(p,t):
        for o,i in PS: o.scale=(.44*pops(t,1.05+.05*i,9)*(1+.14*max(0,sin(t*9+i))),)*3
        o=t>1.2;(cross_(j) if not o else j.pose(la=(2.6,.3),ra=(2.6,.3),le=.3,re=.3,brow=.95,look=(.9*sin(t*5),-.5)));j.idle(1.);j.mouth('smirk' if not o else 'open');drip(S2,t if o else -9);n(t);titles(H,t);k=sm(2.7,3.2,t);look(v0[0]+Vector((.0,.25*k,.22*k)),mix(mix(7.,v0[1],ease(t/1.)),3.3,k),mix(.80,.62,k),mix(-.5,.10,ease(p)),t=t,amt=.008)
    return u
def g_sofa():
    W_((.10,.07,.06),.9,(.45,.32,.22));floor((.34,.28,.16),.6);box((0,3.0,2),(9,.1,6),mat('wlj',(.62,.52,.38),.9),None,bev=0);wd=mat('shj',(.20,.11,.05),.8);[box((x,2.93,1.5),(.05,.05,3.2),wd,None,bev=0) for x in(-2,-1.2,-.4,.4,1.2,2)];[box((0,2.93,z),(4.2,.05,.05),wd,None,bev=0) for z in(.6,1.3,2.0,2.7)];sf=mat('sof',(.10,.22,.42),.95,noise=12);box((.28,1.55,.26),(1.75,.75,.34),sf,None,bev=.10);box((.28,1.90,.62),(1.75,.24,.80),sf,None,bev=.10);[box((.28+d*.92,1.52,.40),(.22,.80,.56),sf,None,bev=.09) for d in(-1,1)]
    S_=[soldier((x,1.42,.12),0,'grin',i) for i,x in enumerate((-.10,.66))];bk=mat('pcb',(.80,.06,.06),.6);b=emp((.28,1.02,.78));cyl((0,0,0),.15,.28,bk,b,r2=.20);[sph((.10*cos(i*2.4),.10*sin(i*2.4),.16+.03*(i%3)),(.055,)*3,mat('pcn',(1,.92,.62),.8),b,seg=10) for i in range(12)];P=[sph((0,0,-9),(.045,)*3,mat('pcn',(1,.92,.62),.8),None,seg=10) for _ in range(6)];j=jpn((-.92,.62,0),.45,'open',.92);light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.86,.70));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(1,.85,.7));H=hud(('IN THE HOUSE?!',.31,Y_(2.3),.05,99),y=.80)
    def u(p,t):
        for i,c in enumerate(S_): c.pose(la=(1.1+.5*abs(sin(t*6+i)),-.2),ra=(2.3+.3*sin(t*10),.3) if i==1 else (1.0,-.2),le=1.4,re=.5 if i==1 else 1.2,brow=.1,look=(-.7,0));c.idle(1.);c.mouth('grin' if i else ('open' if sin(t*12)>0 else 'grin'))
        for i,o in enumerate(P): f=(t*1.1+i/6)%1;o.location=(.28+.5*sin(i*2.1)*f,1.0,.95+1.6*f*(1-f)*1.6)
        j.pose(la=(1.5,.8),ra=(2.5,.1),le=.6,re=1.4,brow=.95,look=(.8,0));j.idle(1.);j.mouth('open');titles(H,t);camh(mix((-1.7,-1.5,1.6),(-.1,-2.9,1.6),ease(t/.7)),(0,1.1,1.25),29,t,.009)
    return u
# ================================================================ PARTNERS
def shield_(p):
    e=emp((0,0,0),p);o=cyl((0,0,0),.42,.07,mat('shb',(.05,.18,.55),.35,.3),e,(pi/2,0,0),bev=.02);tor((0,-.03,0),.40,.04,WHT(),e,(pi/2,0,0));text('USA',(0,-.05,-.07),.20,WHT(),e,ext=.006);return e
def h_prom():
    W_((.04,.06,.14),.8,(.25,.28,.48));floor((.08,.10,.18),.4);box((0,3,2),(9,.1,6),mat('wl9',(.05,.10,.26),.85),None,bev=0);a=usa_((-.46,1.0,0),.25,'grin',.92);j=jpn((.46,1.0,0),-.25,'grin',.92);HT=[Ld.heart_(None,.16) for _ in range(7)];light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,1.16),('AMERICA PROMISED:',.255,UST(),1.22,2.24),("WE'LL DEFEND YOU!",.25,WE(2.),2.30,99),y=1.05)
    def u(p,t):
        o=t>1.2
        if not o: fists(a,t,0,1);fists(j,t,1,-1)
        else: a.pose(la=(1.25,-.55),ra=(1.5,.9) if t<2.3 else (2.6,-.35),le=.5,re=.5,brow=.1,look=(.7,0));j.pose(la=(1.45,.9),ra=(1.25,-.55),le=.5,re=.5,brow=.5,look=(-.7,0))
        [c.idle(1.) for c in(a,j)];a.mouth('grin');j.mouth('grin' if o else 'flat');a.root.location.x=mix(-.60,-.40,sm(1.1,1.4,t));j.root.location.x=mix(.60,.40,sm(1.1,1.4,t))
        for i,h in enumerate(HT): f=(t*.55+i/7)%1;h.location=(-.9+1.8*((i*.37)%1),1.5,.9+1.7*f) if t>1.5 else (0,0,-9);h.rotation_euler=(0,.3*sin(t*3+i),0)
        titles(H,t);camh(mix((-.9,-2.0,1.1),(0,-2.8,1.65),ease(t/1.1)),(0,1.,1.45),29,t,.007)
    return u
def h_vs():
    W_((.10,.04,.05),.8,(.50,.24,.20));floor((.20,.10,.09),.45);box((0,3,2),(9,.1,6),mat('wl6',(.30,.10,.10),.85),None,bev=0);a=usa_((-.80,.95,0),.5,'smirk',.86);b=usa_((.34,.95,0),-.4,'open',.86);j=jpn((.95,1.75,0),-.2,'open',.84);hm=mat('helm',(.11,.13,.07),.55);sph((0,.02,.55),(.45,.46,.31),hm,a.head);sh=shield_(None);S2=sweat(j);light((-2.2,-2.6,3.4),(0,.9,1.2),440,.5,(1,.86,.70));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(.8,.8,1));H=hud(('AMERICA ATTACKS?',.265,RG(),.35,2.08),('AMERICA DEFENDS?',.265,UST(),2.14,4.22),('USA VS USA?!',.34,Y_(2.4),4.28,99),y=1.05)
    def u(p,t):
        o=t>2.2;w=t>4.2;k=ease((t-2.15)/.25)
        a.root.location=(mix(-2.2,-.72,ease((t-.15)/.5))+.05*sin(t*18)*(t<2.2),.95,.05*abs(sin(t*9))*(not w));b.root.location=(.28,.95,mix(3.6,0,k**2)+.04*abs(sin(t*9+1))*(o and not w));hid(b.root,t<2.1);sh.location=(.06,.45,mix(4.4,.92,k**2));sh.rotation_euler=(0,0,-.45);hid(sh,t<2.1)
        if w: [c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.95,look=(d*.8,0)) for c,d in((a,1),(b,-1))]
        else: fists(a,t,0,1);b.pose(la=(1.2,-.3),ra=(1.2,-.3),le=.8,re=.8,brow=-.7,look=(-.8,0))
        j.pose(la=(2.5,.3),ra=(2.5,.3),le=.3,re=.3,brow=.95,look=(-.8,0)) if not o else j.pose(la=(.4,.1),ra=(1.9,-.45),le=.4,re=1.7,brow=.6,look=((-.9) if int(t*2)%2 else -.3,0));j.root.location.x=mix(.45,.98,k);[c.idle(1.) for c in(a,b,j)];a.mouth('open' if w else 'grin');b.mouth('open');j.mouth('open' if not o else 'flat');drip(S2,t if t<2.3 or w else -9);titles(H,t)
        camh(mix(mix((-1.0,-1.9,1.1),(0,-2.9,1.6),ease(t/1.2)),(-.2,-2.2,1.55),sm(4.1,4.4,t)),mix((0,1.,1.4),(-.2,1.,1.48),sm(4.1,4.4,t)),29,t,.009+.06*math.exp(-abs(t-2.42)*8)+.05*math.exp(-abs(t-4.35)*8))
    return u
def h_brain():
    W_((.08,.05,.12),.8,(.35,.22,.42));floor((.15,.10,.20),.4);box((0,3,2),(9,.1,6),mat('wl5',(.26,.14,.36),.85),None,bev=0);a=usa_((0,.80,0),0,'flat',1.0);pn=emp((0,.02,.72),a.head);ir=mat('pan',(.03,.03,.035),.35,.6);cyl((0,0,0),.40,.06,ir,pn,bev=.01);tor((0,0,.05),.40,.035,ir,pn);cap((.40,0,.05),(1.0,0,.12),.04,ir,pn);br=mat('brn',(1,.45,.52),.5);BR=[sph((d*.13+.02*sin(i*3),-.14+.09*i,.14+.05*sin(i*1.1)),(.14,.085,.13),br,pn,seg=16) for d in(-1,1) for i in range(4)];PF=puffs(12,.55);light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.86,.72));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(.8,.7,1));H=hud(('MY BRAIN IS...',.31,WE(2.),.03,.44),('COOKED!!',.50,RG(),.47,99),y=1.05)
    def u(p,t): a.pose(la=(.6,.3),ra=(.6,.3),le=.4,re=.4,brow=.8,lid=.3,look=(.9*sin(t*9),.9*cos(t*9)));a.root.rotation_euler=(0,.05*sin(t*8),0);a.idle(1.);a.mouth('flat');[setattr(o.location,'z',.14+.05*sin(i*1.1)+.03*sin(t*24+i*2)) for i,o in enumerate(BR)];puff(PF,t,(0,.75,2.15),.6,.35,1.,1.4);titles(H,t);camh(mix((.5,-2.0,1.9),(0,-2.35,1.95),ease(t/.8)),(0,.8,1.72),29,t,.008)
    return u
# ================================================================ FINAL ROUND
def k_car():
    def ex(M,F):
        S_=[(carrier(None,.10,(.50,.55,.62),True,False),M.P(lo,la,-.02),t0,.5) for lo,la,t0 in((143.9,35.0,2.25),(144.9,37.6,2.45))]
        for i,(lo,la) in enumerate(((232,46),(230.5,40.5),(234.5,34.5),(239,29),(269,25.8),(284,27.5),(287,32.5),(292.5,36.5),(297,40),(275.5,21),(263,20))): S_.append((carrier(None,.24,(.50,.55,.62),i%3==0,False),M.P(lo,la,-.02),3.55+.045*i,-1.25 if lo<250 else 1.05 if lo>280 else .2))
        def X(t,v):
            for i,(e,w,t0,rz) in enumerate(S_): a=ease((t-t0)/.3);e.location=w+Vector((0,0,-.6+.6*a+.02*sin(t*3+i)));e.rotation_euler=(.2*(1-a),0,rz);hid(e,t<t0)
            return v
        return X
    return D.count(('FINAL ROUND!',.36,Y_(2.4),.03,.70),[dict(i=1,t=0,tt=[('CARRIERS!',.38,WE(2.),.76,1.68),('JAPAN: 2 SMALL',.285,JPT(),1.74,2.96)],vals=['1','2'],tv=2.28,ns=.50,ne=3.,num=(144.9,39.6),nz=.3),dict(i=0,t=3.10,tt=[('USA...',.50,UST(),3.12,3.72),('ELEVEN!!',.48,WE(2.),3.78,4.50)],zoom=1.32,vals=['4','8','11'],tv=3.78,ns=1.3,ne=4.52)],(4.58,'2 : 1 USA',.44,0),ex)
# ================================================================ 1945 (quiet)
def l_quiet():
    W_((.008,.012,.030),.5,(.03,.035,.08));s=Sea(.025);r=random.Random(7);A=[]
    for i in range(15):
        x,y=((-.42,.9),(.02,.55),(.44,1.05))[i] if i<3 else (r.uniform(-2.2,2.2),r.uniform(1.8,7));e=emp((x,y,.05));k=.85 if i<3 else .8;e.scale=(k,)*3;box((0,0,.02),(.30,.30,.04),OAK(),e,bev=.01);box((0,0,.20),(.24,.24,.30),mat('lnt',(1,.55,.20),.7,emit=1.5),e,bev=.01);[box((dx*.125,dy*.125,.20),(.02,.02,.32),OAK(),e,bev=0) for dx in(-1,1) for dy in(-1,1)];A.append((e,x,y,r.random()*6))
        if i<5: light((x,y-.25,.32),(x,y,.1),10,.08,(1,.55,.2))
    light((0,-2.6,2.4),(0,2,1),24,.8,(.6,.7,1));H=hud(('1945',.34,WE(1.5),.50,2.50),('OVER 100,000 LIVES',.225,WE(1.5),2.62,4.34),('TODAY: FRIENDS',.28,WE(1.5),4.46,5.60),('NOBODY NEEDS THIS WAR',.20,WE(1.5),5.68,99),y=.96)
    def u(p,t): s.set(t*.35);[(setattr(e,'location',(x+.03*sin(t*.6+f),y+.05*t,.05+.012*sin(t*1.3+f))),setattr(e,'rotation_euler',(.03*sin(t+f),.03*sin(t*.8+f),.2*sin(f)))) for e,x,y,f in A];titles(H,t);camh(mix((-.45,-1.4,.70),(.05,-2.4,1.15),ease(p)),mix((0,.9,.40),(0,1.1,.82),ease(p)),26,t,.003)
    return u
def m_end(): return D.end(.55,1.40,1.94,2.42)
CUTS=[(0,a_roof,'cut'),(3.08,a_gift,'whip'),(4.86,a_what,'cut'),(6.20,b_vs,'whip'),(7.14,b_who,'cut'),(7.82,c_sold,'whip'),(13.90,d_us,'whip'),(17.62,d_jp,'whip'),(20.20,d_gift,'cut'),(25.12,g_ocean,'whip'),(29.00,g_sub,'whip'),(32.40,g_live,'whip'),(36.76,g_sofa,'cut'),(38.12,h_prom,'whip'),(41.04,h_vs,'cut'),(46.62,h_brain,'cut'),(48.06,k_car,'whip'),(53.66,l_quiet,'black'),(60.30,m_end,'whip')]
END=64.0
