"""USA vs. Mexico: weird neighbour history. Friendly generic figures (no real leaders, no border politics, no stereotypes as punchline); the 1847 general is a plain cartoon officer and nobody gets hurt."""
import sys,os,math,importlib.util
_H=os.path.dirname(os.path.abspath(__file__))
def _ld(n,p): s=importlib.util.spec_from_file_location(n,os.path.join(_H,p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ae=_ld('aeg','../arg_eng/scenes.py');globals().update({k:v for k,v in vars(ae).items() if not k.startswith('__')})
_u=_ld('uso','../us_world/scenes.py');W2=_ld('uw2','../us_world2/scenes.py');Map=W2.Map
USB=lambda:mat('usb_',(.25,.50,1),.4,emit=2.3);MXG=lambda:mat('mxg',(.10,1,.35),.4,emit=1.9)
NAT.update(mg=('gwr',0),sd=('bbb',0),gn=('bbb',0))
def am(loc,rz=0,mood='smirk',k=1.,gl=False): return _u.usa(loc,rz,mood,gl,k)
def mx(loc,rz=0,mood='smirk',k=1.,gl=False):
    c=nat('mg',loc,rz,mood,k);tint(c,3);H=c.head;h=mat('mxh',(.014,.010,.009),.45);sph((0,.055,.47),(.365,.32,.31),h,H,seg=36);[sph((-.22+.11*i,-.16,.69+.03*sin(i*.8)),(.10,.17,.085),h,H,rot=(.35,0,.25)) for i in range(5)];tor((0,0,1.17),.14,.045,JM('r',REDC),c.body);c.gl=shades(H,gl);return c
def gen(loc,rz=0,mood='smirk',k=1.,gl=False):
    """plain cartoon officer of the 1840s with a two-pointed hat; the right leg can be hidden"""
    c=nat('gn',loc,rz,mood,k);tint(c,3);H=c.head;g=GOLD();n=mat('bic',(.012,.014,.03),.7);hair0(H,mat('mxh',(.014,.010,.009),.45));V=[(-.50,.60),(-.30,.56),(0,.60),(.30,.56),(.50,.60),(.36,.86),(.16,1.04),(0,1.08),(-.16,1.04),(-.36,.86)];[(lambda me:(me.from_pydata([(x,y0,z) for x,z in V]+[(x,y0+.07,z) for x,z in V],[],[tuple(range(10)),tuple(range(19,9,-1))]+[(i,10+i,10+(i+1)%10,(i+1)%10) for i in range(10)]),me.materials.append(n),lib.S.collection.objects.link(o:=bpy.data.objects.new('bc',me)),setattr(o,'parent',H)))(bpy.data.meshes.new('bc')) for y0 in(-.36,)];sph((0,.0,.62),(.36,.36,.24),n,H);tube([(x,-.37,z) for x,z in(V[4:]+V[:1])],.020,g,H);sph((0,-.375,.84),(.075,.03,.055),mat('coc',(.7,.05,.05),.5),H,seg=14)
    [(cyl((d*.30,0,1.10),.13,.06,g,c.body,bev=.02),[cap((d*.30+.10*cos(a),.10*sin(a),1.07),(d*.30+.12*cos(a),.12*sin(a),.98),.014,g,c.body) for a in[j*pi/4 for j in range(8)]]) for d in(-1,1)];[sph((d*.09,-.25+.0*z,z),.022,g,c.body,seg=8) for d in(-1,1) for z in(.62,.74,.86,.98)];cap((-.20,-.17,1.08),(.22,-.20,.62),.035,mat('ssh',(.05,.45,.12),.6),c.body);c.gl=shades(H,gl);return c
def leg_(p=None,k=1.):
    """a polished wooden leg with a boot and leather straps (about 1.2 high, standing on the origin)"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('lgw',(.62,.30,.10),.35,noise=5);l=mat('lgs',(.16,.06,.02),.6);lathe([(.02,.10),(.10,.12),(.11,.30),(.17,.62),(.19,.80),(.16,.98),(.20,1.12),(.21,1.24),(.17,1.25),(.13,1.10),(.02,1.05)],w,e,32);sph((0,-.10,.09),(.13,.27,.10),mat('lgb',(.02,.012,.01),.2),e,seg=28);cyl((0,.03,.16),.13,.16,mat('lgb'),e,bev=.03);[tor((0,0,z),r,.022,l,e) for z,r in((.72,.185),(1.0,.170))];[box((0,-r-.01,z),(.07,.03,.07),GOLD(),e,bev=.01) for z,r in((.72,.19),(1.0,.175))];return e
def coach_(loc,k=1.):
    """open travelling carriage seen from the side"""
    e=emp(loc);e.scale=(k,)*3;m=mat('chb',(.30,.02,.03),.35);g=GOLD();sph((0,0,.95),(.95,.48,.42),m,e,seg=40);box((0,0,1.18),(1.7,.80,.12),m,e,bev=.05);box((0,-.02,1.25),(1.4,.62,.06),mat('cus',(.55,.38,.20),.9),e,bev=.02);sph((.78,0,1.62),(.22,.46,.62),m,e,seg=30);tube([(-.92,-.42,1.22),(0,-.50,1.26),(.80,-.46,1.30)],.025,g,e);Wh=[]
    for x,r in((-.72,.42),(.72,.50)):
        for y in(-.52,.52): w=emp((x,y,r),e);tor((0,0,0),r-.04,.045,mat('whl',(.10,.04,.015),.6),w,(pi/2,0,0));[cap((0,0,0),((r-.05)*cos(a),0,(r-.05)*sin(a)),.018,g,w) for a in[j*pi/4 for j in range(8)]];cyl((0,0,0),.07,.12,g,w,(pi/2,0,0));Wh.append(w)
    cap((-.9,0,.62),(-2.0,0,.72),.04,mat('whl'),e);return e,Wh
def chick(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('rst',(.62,.24,.05),.28,noise=8);cyl((0,0,.02),.46,.04,WHT(),e,bev=.015);sph((0,0,.24),(.30,.24,.20),m,e,seg=28);[(sph((d*.24,-.10,.24),(.13,.11,.12),m,e,seg=18),cap((d*.32,-.13,.30),(d*.46,-.17,.42),.028,WHT(),e),sph((d*.47,-.17,.43),.042,WHT(),e,seg=10)) for d in(-1,1)];return e
def desert(night=False):
    if night: W_((.015,.02,.06),.7)
    else: daysky((.36,.58,.88))
    box((0,20,-.05),(70,60,.1),mat('dsr',(.55,.32,.13),.95,noise=7),None,bev=0);[sph((x,11+(i%2)*2,-.2),(3.2,1.5,z),mat('msa',(.48,.22,.10),.95,noise=4),None,seg=24) for i,(x,z) in enumerate(((-5,2.4),(-1.2,1.7),(2.6,2.3),(6,1.9)))]
def avo(p=None,k=1.,half=True):
    e=emp((0,0,0),p);e.scale=(k,)*3;s=mat('avs',(.05,.13,.03),.7,noise=26);lathe([(.01,-.34),(.20,-.28),(.29,-.10),(.25,.10),(.15,.27),(.07,.36),(.01,.38)],s,e,24)
    if half: f=mat('avf',(.62,.78,.22),.5);o=lathe([(.01,-.31),(.185,-.255),(.265,-.09),(.225,.09),(.13,.245),(.05,.33),(.01,.345)],f,e,24);o.scale=(1,.35,1);o.location=(0,-.21,0);sph((0,-.31,-.09),(.115,.07,.115),mat('avp',(.30,.12,.03),.35),e,seg=20)
    return e
def bagm(p,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bgm',(.45,.30,.12),.9,noise=14);sph((0,0,.26),(.32,.28,.29),m,e,seg=24);cyl((0,0,.56),.09,.14,m,e,r2=.15,bev=.02);tor((0,0,.52),.10,.022,G(),e);text('$',(0,-.285,.26),.30,BLK(),e,ext=.006);return e
# ================================================================ HOOK
def a_steal():
    W_((.012,.018,.05),.5);floor((.09,.08,.14),.7);c=am((0,.8,0),0,'smirk',1.05);l=leg_(None,.82);light((0,-.6,5.2),(0,.8,.9),1000,.18,(1,.94,.75),'SPOT',.40);light((-2,-2.4,2.2),(0,.8,1.2),130,.5,(.5,.7,1));light((2.2,2.4,2.4),(0,.8,1.3),300,.4,(.4,.6,1));T=[big('STOLEN:',(0,.4,3.16),.25,WE(1.9)),big('1 LEG',(0,.4,2.80),.42,RG(),.03)]
    def u(p,t): x=mix(-.55,.10,ease(p));b=.05*abs(sin(t*7));c.root.location=(x,.8,b);c.root.rotation_euler=(0,.07*sin(t*7),.22*sin(t*3.5));c.pose(la=(2.95,-.10),ra=(2.95,-.10),le=.15,re=.15,brow=-.4,look=(.9*sin(t*5),0),lean=-.08);c.idle(1.);l.location=(x-.42,.62,2.30+b);l.rotation_euler=(0,pi/2-.12+.10*sin(t*7),0);grow(T[0],t,.40);grow(T[1],t,1.60);camh(mix((.5,-1.7,.8),(0,-2.7,1.45),ease(p)),(0,.6,1.66),26,t,.010)
    return u
def a_have():
    room((.05,.13,.36));c=am((0,.7,0),0,'open',1.05);l=leg_(None,.80);T=big('STILL HAVE IT!',(0,.4,2.98),.275,Y_(2.3),.02);key3((0,.5,1.5),1.);C=Conf(40,3,.8)
    def u(p,t): C(t);b=.14*abs(sin(t*9));c.root.location.z=b;c.root.location.x=-.18;c.pose(la=(2.7,.35+.15*sin(t*12)),ra=(1.9,.10),le=.1,re=.35,brow=.1,head=(0,.10*sin(t*9),0));c.idle(1.);l.location=(.42,.36,1.05+b);l.rotation_euler=(0,.10+.14*sin(t*9),.4);grow(T,t,.55);camh(mix((.3,-2.0,1.2),(0,-2.45,1.55),ease(p)),(0,.5,1.72),26,t,.010+.04*math.exp(-abs(t-.85)*9))
    return u
def a_fake():
    W_((.03,.02,.06),.6);floor((.12,.05,.05),.3);cyl((0,.8,.30),.55,.6,WHT(),None,bev=.04);l=leg_(None,1.15);light((0,-.5,5.),(0,.8,1.2),1100,.16,(1,.93,.75),'SPOT',.34);light((-2.2,-2,2),(0,.8,1.2),220,.5,(.6,.75,1));light((2,2.4,2.2),(0,.8,1.2),380,.4,(1,.45,.2));T=big('*FAKE LEG',(0,.5,2.72),.34,GG(),.02);S_=[(star((0,0,-9),.06,Y_(2.5)),i*1.05) for i in range(6)]
    def u(p,t): l.location=(0,.8,.60);l.rotation_euler=(0,0,t*2.6);[(setattr(o,'location',(.75*cos(a+t),.8+.3*sin(a+t),1.2+.5*sin(a*2+t*2))),setattr(o,'scale',(.6+.4*sin(t*8+a),)*3)) for o,a in S_];grow(T,t,.35);camh(mix((-.5,-1.6,1.0),(0,-2.35,1.45),ease(p)),(0,.7,1.55),26,t,.006)
    return u
def a_who():
    room((.28,.05,.04));c=mx((0,.5,0),0,'open',1.1);T=big('WHO DOES THAT?!',(0,.3,2.84),.195,WE(1.9));key3((0,.4,1.5),1.)
    def u(p,t): c.pose(la=(1.25,.95),ra=(1.25,.95),le=.9,re=.9,brow=.5,head=(-.05,.08*sin(t*18),0));c.idle(1.);c.mouth('open' if t<1. else 'flat');grow(T,t,.15);camh(mix((.1,-2.2,1.5),(0,-1.65,1.62),ease(p)),(0,.4,1.80),26,t,.006+.03*math.exp(-abs(t-.75)*8))
    return u
def b_vs():
    ring_();a=am((-.52,.45,0),.4,'flat',1.0);m=mx((.52,.45,0),-.4,'flat',1.0);T=[big('USA',(-.50,.3,2.46),.28,USB()),big('MEXICO',(.50,.3,2.46),.22,MXG())];Q=big('PURE CHAOS!',(0,.3,2.90),.29,RG())
    def u(p,t):
        s=.10*sin(t*11)*(t>2.4);[(c.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.55,lid=.2,lean=-.10,look=(d*.7,0)),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i))),setattr(c.root.location,'x',-d*.52+s)) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.08);grow(T[1],t,1.02);grow(Q,t,2.60);camh(mix((-.5,-1.8,1.1),(0,-2.55,1.6),ease(t/1.8)),(0,.4,1.64),26,t,.012+.03*(t>2.6)*math.exp(-(t-2.6)*4))
    return u
# ================================================================ THE LEG, 1847
def c_run():
    desert();g=gen((0,.6,0),0,'open',.98);hid(g.leg[1],True);D=sweat(g);U=[(sph((0,0,-9),.1,mat('dst2',(.72,.55,.36),1),None,seg=12),i/9) for i in range(9)];Cc,Wh=coach_((1.0,4.2,0),.9);T=big('1847',(0,.5,2.98),.44,Y_(2.3),.03);Q=big('RUN!!',(0,.5,2.98),.40,RG(),.03)
    def u(p,t):
        h=abs(sin(t*9));g.root.location=(.18*sin(t*2.2),1.6-1.25*p,.20*h);g.root.rotation_euler=(0,.10*sin(t*9),.15*sin(t*3));g.pose(la=(2.4,.5+.25*sin(t*17)),ra=(2.4,.5-.25*sin(t*17)),le=.4,re=.4,brow=.6);g.idle(1.);drip(D,t);[(setattr(o,'location',(.18*sin(t*2.2)+.35*sin(f*40),2.0-1.25*p+1.4*k,.12+.35*k)),setattr(o,'scale',(.05+.14*k,)*3)) for o,f in U for k in[((t*1.4+f)%1)]];T.scale=(pops(t,.12) if t<1.25 else .001,)*3;grow(Q,t,1.28);camh(mix((.7,-2.3,.55),(0,-2.75,1.4),ease(p)),(0,.8,1.52),27,t,.016)
    return u
def c_leave():
    desert();e,Wh=coach_((0,1.3,0),1.0);l=leg_(None,.95);T=big('FORGOT: LEG',(0,.6,2.95),.30,RG(),.02);A=[star((0,0,-9),.06,Y_(2.5)) for _ in range(5)]
    def u(p,t): k=ease(t/.45);l.location=(-.25,1.2,mix(2.2,1.26,k)+.05*math.exp(-max(0,t-.45)*6)*sin(t*40));l.rotation_euler=(0,-.10+.06*sin(t*6),.6);[setattr(o,'location',(-.25+.55*cos(i*1.26+t*2),1.0,2.0+.45*sin(i*1.26+t*2)) if t>.5 else (0,0,-9)) for i,o in enumerate(A)];grow(T,t,.40);camh(mix((-.8,-1.9,1.0),(-.05,-2.35,1.5),ease(p)),(-.05,1.0,1.60),26,t,.007)
    return u
def c_grab():
    desert();a=am((-.45,.9,0),.35,'grin',.98);b=am((.50,.85,0),-.35,'open',.94);l=leg_(None,.92);T=big('YOINK!',(0,.5,2.95),.42,Y_(2.3),.03)
    def u(p,t): k=ease((t-.35)/.25);h=.12*abs(sin(t*9))*(t>.6);[(c.pose(la=(mix(1.2,2.7,k),-.15),ra=(mix(1.2,2.7,k),-.15),le=.2,re=.2,brow=.2),c.idle(1.),setattr(c.root.location,'z',h)) for c in(a,b)];l.location=(mix(0,-.42,k),.55,mix(.35,2.12,k)+h);l.rotation_euler=(0,mix(0,pi/2,k),0);grow(T,t,.50);camh(mix((.5,-2.2,1.0),(0,-2.75,1.55),ease(p)),(0,.7,1.60),26,t,.012)
    return u
def c_chick():
    desert(True);a=am((0,.75,0),0,'grin',1.02);box((0,.12,.38),(1.5,.6,.76),OAK(),None,bev=.03);ch=chick(None,.85);ch.location=(-.28,.02,.76);d=emp();m=mat('rst',(.62,.24,.05),.28,noise=8);sph((0,0,0),(.13,.10,.16),m,d,seg=16);cap((0,0,-.12),(0,0,-.30),.028,WHT(),d);T=big('NOM NOM',(0,.4,2.80),.36,Y_(2.3));light((-1.4,-2.2,2.6),(0,.6,1.3),260,.5,(1,.72,.40));light((2,-2,2.2),(0,.6,1.2),120,.5,(.5,.65,1));light((0,2.8,2.4),(0,.7,1.4),260,.5,(1,.5,.2))
    def u(p,t): k=.5+.5*sin(t*13);a.pose(la=(.95,.1),ra=(1.75+.18*k,-.42),le=1.0,re=1.45+.25*k,brow=.2,lid=.3,head=(.05*k,0,0));a.idle(1.);a.mouth('open' if k>.5 else 'grin');d.location=(.20,.22,1.42+.07*k);d.rotation_euler=(.3,-.7,0);grow(T,t,.20);camh(mix((.4,-1.9,1.35),(0,-2.15,1.5),ease(p)),(0,.5,1.62),26,t,.008)
    return u
def c_dia():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);a=am((0,.75,0),0,'smirk',1.12,True);l=leg_(None,.80);light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=big('DIABOLICAL',(0,.4,2.98),.31,RG(),.03)
    def u(p,t): a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,head=(-.06,0,.08*sin(t*3)));a.idle(1.);l.location=(.66,.62,0);l.rotation_euler=(0,.12,.3);grow(T,t,.08);camh(mix((.6,-1.9,.6),(0,-2.2,1.2),ease(p)),(0,.7,1.70),26,t,.010)
    return u
def d_mus():
    W_((.02,.025,.05),.6);floor((.16,.12,.10),.3);box((0,3.2,2),(9,.1,7),mat('msw',(.07,.16,.17),.8),None,bev=0);cyl((0,1.1,.40),.52,.8,WHT(),None,bev=.04);l=leg_(None,1.0);l.location=(0,1.1,.80);g=mat('gls_',(.85,.95,1),.02,trans=1,alpha=.16);box((0,1.1,1.50),(.90,.90,1.42),g,None,bev=.02);[cap((dx*.45,1.1+dy*.45,.80),(dx*.45,1.1+dy*.45,2.2),.018,GOLD()) for dx in(-1,1) for dy in(-1,1)];box((0,.56,.42),(.62,.03,.24),GOLD(),None,bev=.01);text('LEG',(0,.535,.42),.17,BLK(),None,ext=.003);r=random.Random(4);P=[(pawn(r.choice('rwgbyo'),(x,y,0),1.75),i) for i,(x,y) in enumerate(((-1.0,.6),(1.0,.5),(-1.25,1.5),(1.2,1.6)))];light((0,-.2,5.),(0,1.1,1.4),1100,.16,(1,.94,.80),'SPOT',.36);light((-2.4,-2,2.6),(0,1,1),200,.5,(1,.85,.65));light((2.4,-1.6,2.2),(0,1,1),150,.5,(.55,.75,1));T=[big('MUSEUM',(0,.7,2.98),.36,Y_(2.3)),big('ILLINOIS',(0,.7,2.62),.23,USB())];fl=light((1.2,-1.6,1.8),(0,1.,1.4),0,.15)
    def u(p,t): l.rotation_euler=(0,0,t*.9);[(setattr(o.location,'z',.07*abs(sin(t*6+i*1.7)))) for o,i in P];fl.data.energy=900 if (t*1.9)%1<.10 else 0;grow(T[0],t,1.05);grow(T[1],t,1.85);camh(mix((.9,-2.0,.9),(0,-2.55,1.55),ease(p)),(0,.9,1.62),26,t,.006)
    return u
def d_no():
    room((.04,.14,.34));a=am((-.18,.7,0),0,'smirk',1.05);l=leg_(None,.92);T=[big('NOPE.',(0,.4,2.85),.44,RG(),.03),big('0% SHAME',(0,.4,2.85),.32,GG(),.03)];h=mx((.86,1.3,0),-.55,'sad',.82);key3((0,.5,1.5),1.)
    def u(p,t): q=t<1.50;a.pose(la=(1.2,.10),ra=(1.35,-.60),le=.8,re=.9,brow=-.3,lid=.35,look=(.5,0),head=(0,0,.30*sin(t*8) if q else .08*sin(t*3)));a.idle(1.);l.location=(-.66,.34,.45);l.rotation_euler=(0,.34+.05*sin(t*5),.3);h.pose(la=(1.5,.1),ra=(1.5+.15*sin(t*12),.0),le=.1,re=.1,brow=.6);h.idle(1.);T[0].scale=(pops(t,.12) if q else .001,)*3;grow(T[1],t,1.52);camh(mix((.4,-2.3,1.4),(.05,-2.35,1.55),ease(p)),(.05,.5,1.68),26,t,.006)
    return u
# ================================================================ HALF THE LAND, 1848
CES=[(-124.2,42),(-124.4,40.4),(-123.7,38.9),(-122.4,37.2),(-121.9,36.4),(-120.6,34.6),(-118.4,33.9),(-117.1,32.5),(-114.7,32.6),(-112,32.9),(-109,32.8),(-106.7,32.0),(-106.9,34),(-106.2,36.2),(-106.4,38.5),(-107,40),(-107.3,42)]
def flat_(M,V,m,y):
    P=[M.P(lo,la,y) for lo,la in V];me=bpy.data.meshes.new('fl');me.from_pydata(P,[],[tuple(range(len(P)))]);me.materials.append(m);o=bpy.data.objects.new('fl',me);lib.S.collection.objects.link(o);return o
def e_map():
    M=Map([(0,{'Mexico':(24,150,70),U_:US,'*':GY})],b=(-127,-84,14,49),w=2.9,W=1500);g=flat_(M,CES,mat('cs1',(.03,.42,.10),.5,emit=.55),-.012);b=flat_(M,CES,mat('cs2',(1,.62,.05),.5,emit=1.0),-.020);L=[M.lab(s,lo,la,z*1.12,mat('ldk',(.01,.012,.03),.6)) for s,lo,la,z in(('CALIFORNIA',-119.6,36.4,.105),('NEVADA',-116.9,39.6,.115),('UTAH',-111.6,39.4,.125))];M.lab('USA',-97,40,.24,WE(1.6));M.lab('MEXICO',-102.5,23.6,.20,WE(1.6));T=big('-55%',(0,-.3,1.80),.50,RG(),.03);Q=big('1848',(0,-.3,1.80),.40,Y_(2.3),.03)
    a=emp()
    def u(p,t): k=t>1.55;hid(b,not k or (t<2.1 and (t*9)%1>.6));[grow(o,t,d) for o,d in zip(L,(2.72,3.52,4.12))];Q.scale=(pops(t,.10) if t<1.5 else .001,)*3;grow(T,t,1.55);z=ease((t-2.4)/1.2);camh(mix(mix((0,-4.9,.1),(0,-4.5,.25),ease(t/2)),(-.70,-3.7,.80),z),mix((0,0,.25),(-.62,0,.80),z),32,t,.006+.05*math.exp(-abs(t-1.55)*9));T.location=mix((0,-.3,1.80),(-.62,-.3,1.84),z)
    return u
def e_deal():
    room((.12,.05,.22));a=am((-.50,.95,0),.35,'grin',.95);m=mx((.50,.95,0),-.35,'sad',.95);box((0,.25,.36),(1.7,.6,.72),OAK(),None,bev=.03);B=bagm(None,.62);T=big('$15 MILLION',(0,.5,2.80),.30,GG(),.03);key3((0,.6,1.4),1.05)
    def u(p,t): k=ease(t/.35);B.location=(mix(-.45,.18,k),.15,.72+.25*sin(pi*k));a.pose(la=(.8,.1),ra=(1.5,-.1),le=.8,re=.2,brow=-.2,look=(.5,-.3));a.idle(1.);m.pose(la=(.6,.1),ra=(.6,.1),le=1.0,re=1.0,brow=.6,lid=.35,look=(-.4,-.8),head=(.12,0,0));m.idle(1.);grow(T,t,.12);camh(mix((-.4,-2.1,1.5),(0,-2.4,1.55),ease(p)),(0,.5,1.60),26,t,.007)
    return u
def f_nine():
    room((.05,.10,.26));cal=emp((0,.8,1.55));box((0,.04,0),(1.35,.10,1.45),PAP(),cal,bev=.03);box((0,-.02,.58),(1.35,.08,.32),JM('r',REDC),cal,bev=.02);text('JAN 24',(0,-.07,.58),.22,WHT(),cal,ext=.004);[tor((d*.4,-.02,.76),.06,.018,STEEL(),cal,(0,pi/2,0)) for d in(-1,1)];N=text('9',(0,-.03,-.12),.80,BLK(),cal,ext=.006);text('DAYS BEFORE',(0,-.03,-.58),.135,BLK(),cal,ext=.004);T=big('PLOT TWIST',(0,.5,2.86),.31,Y_(2.3));key3((0,.6,1.5),1.1)
    def u(p,t): cal.rotation_euler=(0,.05*sin(t*5),0);N.scale=(1+.12*math.exp(-abs(t-.5)*8),)*3;grow(T,t,.15);camh(mix((-.4,-2.1,1.4),(0,-2.35,1.55),ease(p)),(0,.6,1.66),26,t,.006)
    return u
def f_gold():
    daysky((.34,.56,.86));lawn((.12,.30,.08));w=box((0,2.2,.0),(30,3.0,.10),mat('rvr',(.05,.25,.42),.06),None,bev=0);[sph((x,3.9+.6*(i%2),.4),(.8,.7,1.3+.5*(i%3)),mat('lf',(.08,.26,.06),.9,noise=14),None,seg=16) for i,x in enumerate((-3,-2,-1,.2,1.3,2.3,3.2))];c=civ((0,.85,0),0,0,'open');P=emp((0,.30,1.02));lathe([(.02,0),(.30,0),(.42,.12),(.40,.13),(.28,.03),(.02,.03)],DST(),P,32);N=[(lambda e:(sph((0,0,0),(s,s*.9,s*.8),mat('ngt',(1,.60,.08),.25,.6,emit=.35),e,seg=9),e)[1])(emp((x,y,.10),P)) for x,y,s in((0,0,.20),(-.20,.03,.12),(.19,.04,.13),(.05,-.14,.09))];gl=light((0,.15,1.5),(0,.7,1.6),0,.12,(1,.70,.2));S_=[(star((0,0,-9),.07,Y_(3.)),i*1.26) for i in range(5)];T=big('GOLD!!!',(0,.4,2.72),.48,Y_(2.5),.03)
    def u(p,t): k=pops(t,.55);c.pose(la=(1.35,-.12),ra=(1.35,-.12),le=.35,re=.35,brow=.6,look=(0,-.7) if t<1. else (0,0));c.idle(1.);c.root.location.z=.10*abs(sin(t*9))*(t>.8);P.location.z=1.02+c.root.location.z;[setattr(o,'scale',(k,)*3) for o in N];gl.data.energy=14*k;[setattr(o,'location',(.55*cos(a+t*2),.12,1.25+.35*sin(a+t*2)) if t>.6 else (0,0,-9)) for o,a in S_];grow(T,t,.58);camh(mix((.4,-1.9,1.6),(0,-2.25,1.5),ease(p)),(0,.5,1.56),26,t,.008)
    return u
def f_knew():
    room((.10,.04,.18));a=am((-.50,.95,0),.2,'grin',.95);m=mx((.50,.95,0),-.2,'flat',.95);box((0,.25,.36),(1.7,.6,.72),OAK(),None,bev=.03);pp=box((0,.12,.735),(.62,.36,.012),PAP(),None,bev=0);[box((0,.22-.05*i,.745),(.46,.015,.003),BLK(),None,bev=0) for i in range(4)];N=[big('?',(x,.6,2.32),.34,Y_(2.3)) for x in(-.5,.5)];T=big('NOBODY KNEW',(0,.45,2.86),.30,RG(),.02);key3((0,.6,1.4),1.05)
    def u(p,t):
        q=t>1.15;[(c.pose(la=(.9,.0) if not q else (2.2,-.4),ra=(1.1,-.05+.08*sin(t*17)) if not q else (2.2,-.4),le=.9 if not q else 1.7,re=.7 if not q else 1.7,brow=.1 if not q else .6,look=(0,-.7) if not q else (0,0)),c.idle(1.),c.mouth('open' if q else ('grin' if c is a else 'flat'))) for c in(a,m)];[grow(o,t,.45+.2*i) for i,o in enumerate(N)];grow(T,t,.95);camh(mix((-.3,-2.1,1.4),(0,-2.45,1.58),ease(p)),(0,.5,1.62),26,t,.008+.05*math.exp(-abs(t-1.2)*9))
    return u
def f_bruh():
    room((.30,.04,.05));c=mx((0,.5,0),0,'flat',1.12);D=sweat(c);T=[big('BRUH.',(0,.3,2.84),.42,WE(1.8)),big('WORST TIMING EVER',(0,.3,2.86),.165,RG(),.02)];key3((0,.4,1.5),1.)
    def u(p,t): c.pose(la=(.35,.1),ra=(2.35,-.42),le=.3,re=1.9,brow=.5,lid=.45,head=(.05,0,.14*sin(t*4)));c.idle(1.);drip(D,t);T[0].scale=(pops(t,.08) if t<.62 else .001,)*3;grow(T[1],t,.64);camh(mix((0,-2.0,1.6),(0,-1.65,1.66),p),(0,.4,1.80),26,t,.004)
    return u
# ================================================================ THE RIVER
def _riv(m,n=15):
    """river as a flat strip from front to back; returns a function that bends it"""
    me=bpy.data.meshes.new('rv');me.from_pydata([(0,0,0)]*(2*n),[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]);me.materials.append(m);o=bpy.data.objects.new('rv',me);lib.S.collection.objects.link(o)
    def set_(f,w):
        for i in range(n): y=-1.6+i*.5;x=f(y);me.vertices[2*i].co=(x-w,y,.035);me.vertices[2*i+1].co=(x+w,y,.035)
        me.update()
    return set_
def _land():
    daysky((.34,.56,.90));box((0,20,-.05),(70,60,.1),mat('lnd3',(.42,.30,.11),.95,noise=6),None,bev=0);r=random.Random(5);[sph((x,y,.10),(.16,.14,.16),mat('bsh',(.10,.24,.06),.95,noise=16),None,seg=12) for x,y in[(r.choice((-1,1))*r.uniform(1.5,3.2),r.uniform(1.5,6)) for _ in range(16)]]
def sign_(s,m,loc,z=.19):
    e=emp(loc);cap((0,0,-loc[2]),(0,0,.95),.03,OAK(),e);box((0,-.02,1.02),(.92,.06,.32),m,e,bev=.03);text(s,(0,-.06,1.02),z,WHT(),e,ext=.004);return e
def house(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;box((0,0,.3),(.75,.6,.6),mat('hsw',(.90,.62,.36),.9),e,bev=.03);box((0,0,.63),(.85,.7,.08),mat('hsr',(.55,.16,.06),.8),e,bev=.02);box((0,-.31,.2),(.18,.02,.4),OAK(),e);return e
RVM=lambda:mat('rvr2',(.03,.24,.50),.08,emit=.10)
def g_river():
    _land();R=_riv(RVM());a=am((-.95,.9,0),.25,'smirk',.80);m=mx((.95,.9,0),-.25,'smirk',.80);sign_('TEXAS',JM('b',BLU),(-1.02,1.5,.62));sign_('MEXICO',mat('sgr',(.02,.36,.10),.6),(1.05,1.5,.62),.17);T=[big('WEIRDER...',(0,.5,2.72),.30,Y_(2.3)),big('BORDER',(0,.5,2.72),.40,WE(1.9)),big('IT MOVED!',(0,.5,2.72),.36,mat('rdk',(.85,.02,.02),.5,emit=.25),.03)];h=house((.40,1.6,0),.55)
    def u(p,t):
        k=ease((t-2.45)/.55);R(lambda y:mix(-.05,.62,k)*1+.14*sin(y*1.3+.5)+.03*sin(y*3+t*5),.24);[(c.pose(la=(.4,.1),ra=(.4,.1),brow=.1 if k<.2 else .6,look=(d*.8*(k>.1),-.5)),c.idle(1.),c.mouth('smirk' if k<.2 else 'open')) for c,d in((a,1),(m,-1))];m.root.location.z=.20*sin(pi*min(1,k));m.root.location.x=mix(.95,1.12,k);T[0].scale=(pops(t,.10) if t<.72 else .001,)*3;T[1].scale=(pops(t,.85) if t<2.45 else .001,)*3;grow(T[2],t,2.50);camh(mix((0,-3.0,2.4),(0,-3.1,1.9),ease(p)),(0,.8,1.35),26,t,.008+.04*math.exp(-abs(t-2.6)*6))
    return u
def g_boom():
    _land();R=_riv(RVM());m=mx((-.18,.8,0),0,'open',1.0);h=house((-1.05,2.6,0),1.0);s=sign_('TEXAS',JM('b',BLU),(.60,.25,-.12),.22);Q=[big('?',(x,.6,z),.28,Y_(2.3)) for x,z in((-.50,2.20),(.50,2.28))];T=big('NOW IT\'S TEXAS?!',(0,.4,2.84),.235,mat('rdk',(.85,.02,.02),.5,emit=.25),.02)
    def u(p,t): R(lambda y:1.35+.12*sin(y*1.3)+.03*sin(y*3+t*5),.30);s.scale=(1,1,max(.001,pops(t,.12)));m.pose(la=(1.2,.95),ra=(1.2,.95),le=1.0,re=1.0,brow=.6,look=(.9*sin(t*5),-.2),head=(0,0,.25*sin(t*4)));m.idle(1.);m.root.location.z=.12*math.exp(-t*3)*abs(sin(t*12));[grow(o,t,.75+.15*i) for i,o in enumerate(Q)];grow(T,t,1.30);camh(mix((-.4,-2.1,1.3),(0,-2.45,1.55),ease(p)),(0,.6,1.64),26,t,.009+.04*math.exp(-t*5))
    return u
def g_fix():
    room((.05,.12,.24));m=mx((0,.7,0),0,'flat',1.05);N=[big('%d'%y,(0,.4,2.86),.46,Y_(2.3)) for y in(1864,1878,1892,1906,1920,1934,1948,1963)];w=big('NO CAP',(0,.4,2.86),.36,GG());bd=[sph((0,-.24,-.02-.075*i),(.20-.02*i,.09,.08),mat('gbe',(.75,.75,.76),.8),m.head,seg=14) for i in range(5)];ck=emp((-.75,1.6,1.9));cyl((0,0,0),.34,.06,PAP(),ck,(pi/2,0,0),v=40);tor((0,-.03,0),.34,.03,GOLD(),ck,(pi/2,0,0));H=[emp((0,-.05,0),ck) for _ in range(2)];cap((0,0,0),(0,0,.25),.018,BLK(),H[0]);cap((0,0,0),(0,0,.17),.025,BLK(),H[1]);key3((0,.5,1.5),1.05)
    def u(p,t): k=min(7,int(max(0,t-.10)/.17));[hid(o,i!=k or t>1.62) for i,o in enumerate(N)];grow(w,t,1.62);[hid(o,t<.25+.2*i) for i,o in enumerate(bd)];H[0].rotation_euler=(0,t*24,0);H[1].rotation_euler=(0,t*4,0);m.pose(la=(.9,-.1),ra=(.9,-.1),le=1.7,re=1.7,brow=-.4,lid=.4,look=(.3*sin(t*2),0));m.idle(1.);camh(mix((-.3,-2.3,1.5),(0,-2.05,1.6),ease(p)),(0,.5,1.78),26,t,.006)
    return u
# ================================================================ FOOTBALL, FOOD
def h_foot():
    A=Crowd(stad(True,60,9));goal_(2.6,1.25,1.75);a=am((-.50,.6,0),.15,'open',.98);m=mx((.58,.75,0),-.2,'sad',.92);C=Conf(50,3,.8);b=ball_(.17);T=[big('USA',(-.55,.4,2.92),.25,USB()),big('MEX',(.60,.4,2.92),.25,MXG())];N=[big('%d - 0'%i,(0,.4,2.92),.32,WE(2.1)) for i in range(4)];Y=big('2026',(0,.4,2.52),.20,Y_(2.3))
    def u(p,t):
        A(t,.24);C(t);n=min(3,int(max(0,t-1.0)/.33)+(t>1.0));[hid(o,i!=n) for i,o in enumerate(N)];N[n].scale=(1+.25*math.exp(-((t-1.0)%.33)*9)*(1.0<t<2.0),)*3;k=((t-.75)%.33)/.33 if .9<t<2.0 else 1;b.location=(.1+.4*sin(n*2.3),mix(-1.8,2.8,k),.3+1.0*k);b.rotation_euler=(t*12,0,0);a.root.location.z=.20*abs(sin(t*8));a.pose(la=(2.7,.3),ra=(2.7,.3),le=.1,re=.1,brow=.2);a.idle(1.);m.pose(la=(2.3,-.45),ra=(2.3,-.45),le=1.75,re=1.75,brow=.6);m.idle(1.);grow(T[0],t,.05);grow(T[1],t,.12);grow(Y,t,.45);camh(mix((-.4,-2.2,1.2),(0,-2.7,1.6),ease(p)),(0,.7,1.70),26,t,.012)
    return u
def h_gold():
    A=Crowd(stad(True,60,7));m=mx((.05,.7,0),0,'flat',1.05);a=am((-.92,1.4,0),.4,'sad',.82);c=cup(None,.95);C=Conf(70,3,.8);T=[big('HMM...',(0,.4,2.98),.34,WE(1.8)),big('GOLD CUP 2025',(0,.4,3.04),.27,Y_(2.4),.02)];lg=light((0,-.4,2.6),(0,.6,2.),0,.3,(1,.8,.3))
    def u(p,t):
        q=t>1.25;A(t,.26 if q else .05);k=ease((t-1.2)/.3)
        if q: C(t)
        else: C(0)
        m.pose(la=(mix(1.2,2.85,k),mix(-.3,-.12,k)),ra=(mix(1.6,2.85,k),mix(-.3,-.12,k)),le=mix(1.4,.1,k),re=mix(1.6,.1,k),brow=-.2 if not q else .2,look=(-.6,.2) if not q else (0,.4));m.idle(1.);m.mouth('grin' if q else 'flat');h=.16*abs(sin(t*9))*q;m.root.location.z=h;c.location=(.05,.55,mix(-1.2,1.98,k)+h);a.pose(la=(.4,.1),ra=(.4,.1),brow=.6,lid=.3);a.idle(1.);T[0].scale=(pops(t,.08) if not q else .001,)*3;grow(T[1],t,1.55);lg.data.energy=70*k;camh(mix((.4,-2.2,1.3),(0,-2.75,1.65),ease(p)),(0,.6,1.76),26,t,.008)
    return u
def i_bowl():
    room((.05,.24,.08));a=am((0,.8,0),0,'open',1.0);box((0,.18,.36),(1.7,.62,.72),OAK(),None,bev=.03);B=emp((0,.10,.72));lathe([(.02,0),(.22,.01),(.40,.16),(.46,.30),(.42,.30),(.36,.17),(.02,.05)],mat('bwl2',(.80,.22,.06),.5),B,40);G_=[sph((r_*cos(q),r_*sin(q),.26),(.17,.17,.12),mat('gua',(.36,.56,.10),.7,noise=16),B,seg=16) for q,r_ in((0,0),(0.,.2),(2.1,.2),(4.2,.2),(1.,.2),(3.1,.2),(5.3,.2))];K=[box((-.5+.12*i,-.02,.76),(.16,.14,.02),mat('chp',(1,.62,.14),.7),None,bev=.005,rot=(.2,.1*i,i)) for i in range(3)];T=[big('NO MEXICO',(0,.4,2.82),.33,MXG()),big('NO GUACAMOLE!',(0,.4,2.82),.27,RG(),.02)];key3((0,.6,1.4),1.05)
    def u(p,t): g=t>.85;[setattr(o,'scale',(.17,.17,.12) if not g else (max(.001,.17*(1-(t-.85)*7)),)*3) for o in G_];q=t>1.0;a.pose(la=(1.0,.3) if not q else (2.5,.25+.25*sin(t*18)),ra=(1.0,.3) if not q else (2.5,.25-.25*sin(t*18)),le=.9 if not q else .35,re=.9 if not q else .35,brow=.1 if not q else .6,look=(0,-.6) if not q else (0,.1));a.idle(1.);a.mouth('grin' if not q else 'open');T[0].scale=(pops(t,.78) if t<1.52 else .001,)*3;grow(T[1],t,1.54);camh(mix((.3,-2.2,1.6),(0,-2.35,1.6),ease(p)),(0,.5,1.62),26,t,.008+.05*math.exp(-abs(t-1.75)*9))
    return u
def i_avo():
    daysky((.34,.58,.92));lawn((.14,.34,.08));m=mx((0,.75,0),0,'grin',.95);r=random.Random(7);A=[(avo(None,r.uniform(.42,.62),i%2==0),r.uniform(-1.25,1.25),r.uniform(-.25,1.9),r.random(),r.uniform(-3,3)) for i in range(30)];T=[big('300 MILLION',(0,.3,3.02),.29,Y_(2.3)),big('POUNDS',(0,.3,2.68),.29,GG())]
    for i,(o,x,y,f,s) in enumerate(A):
        if abs(x)<.45 and y<1.1: A[i]=(o,x+(.8 if x>0 else -.8),y,f,s)
    def u(p,t):
        for i,(o,x,y,f,s) in enumerate(A): d=.05+f*1.3;h=max(.14+.16*(i%3)*(y>.8),4.2-6*max(0,t-d)**2*1.4);o.location=(x,y,h);o.rotation_euler=(.3 if h<.6 else t*s,s*.4,s if h<.6 else t*s)
        m.pose(la=(2.6,.4),ra=(2.6,.4),le=.15,re=.15,brow=.2);m.idle(1.);m.root.location.z=.14*abs(sin(t*9));grow(T[0],t,.12);grow(T[1],t,1.02);camh(mix((.5,-2.0,.9),(0,-2.7,1.6),ease(p)),(0,.6,1.60),27,t,.014)
    return u
def i_aura():
    room((.02,.26,.22));a=mx((0,.5,0),0,'smirk',1.08,True);r=random.Random(6);A=[(star((0,0,-9),.07,GG()),r.uniform(-1,1),r.random()) for _ in range(16)];T=big('+1000 AURA',(0,.35,2.80),.27,GG(),.03);v=avo(None,.62);key3((0,.4,1.5),1.)
    def u(p,t): a.pose(la=(.95,-.55),ra=(1.5,.35),le=1.7,re=1.0,brow=-.3,head=(-.06,0,.08*sin(t*3)));a.idle(1.);v.location=(.52,.10,1.50+.04*sin(t*6));v.rotation_euler=(0,0,.4*sin(t*4));[(setattr(o,'location',(x,.9,2.9*((f+t*.45)%1))),setattr(o,'rotation_euler',(0,t*3+f*6,0))) for o,x,f in A];grow(T,t,.40);camh((mix(.3,0,p),mix(-2.2,-1.85,ease(p)),1.55),(0,.4,1.80),26,t,.006)
    return u
# ================================================================ TRUTH + QUESTION
def j_best():
    daysky((.40,.52,.82));lawn((.12,.32,.09));a=am((-.62,.75,0),.5,'grin',.98);m=mx((.62,.75,0),-.5,'grin',.98);K=[]
    for i in range(6): e=emp();c=(mat('cr1',(.05,.16,.62),.6),mat('cr2',(.02,.42,.14),.6))[i%2];box((0,0,0),(.30,.26,.24),c,e,bev=.02);box((0,-.135,0),(.30,.01,.05),WHT(),e,bev=0);K.append((e,i))
    T=big('BIGGEST CUSTOMERS',(0,.4,2.80),.215,Y_(2.3))
    def u(p,t):
        for e,i in K: k=(t*.8+i/6)%1;d=1 if i%2 else -1;e.location=(mix(-.34,.34,k)*d,.25-.2*(i%2),1.05+1.15*sin(pi*k));e.rotation_euler=(0,k*6*d,0)
        [(c.pose(la=(1.5+.2*sin(t*12+i),.05),ra=(1.5-.2*sin(t*12+i),.05),le=.35,re=.35,brow=.3),c.idle(1.)) for i,c in enumerate((a,m))];grow(T,t,.85);camh(mix((-.3,-2.2,1.3),(0,-2.55,1.55),ease(p)),(0,.5,1.60),26,t,.008)
    return u
def j_break():
    room((.26,.04,.14));a=am((-.36,.7,0),.10,'flat',.98);m=mx((.36,.7,0),-.10,'flat',.98);ro=mat('rop',(.60,.42,.18),.9,noise=20);R=[tor((0,.70,z),.62,.05,ro) for z in(.62,.74,.86)];[setattr(o,'scale',(1.05,.50,1)) for o in R];T=big("CAN'T BREAK UP",(0,.4,2.76),.26,mat('pnk',(1,.25,.55),.4,emit=2.2));key3((0,.5,1.4),1.)
    def u(p,t): s=.07*sin(t*16);[(c.pose(la=(.3,.05),ra=(.3,.05),brow=-.4,lid=.2,look=(d*.9,0),head=(0,0,-d*.3)),c.idle(1.),setattr(c.root.location,'x',-d*.36+s),setattr(c.root.rotation_euler,'y',.05*sin(t*16)*d)) for c,d in((a,1),(m,-1))];[setattr(o.location,'x',s) for o in R];grow(T,t,.30);camh(mix((.3,-2.4,1.4),(0,-2.25,1.55),ease(p)),(0,.5,1.62),26,t,.008)
    return u
def m_end():
    ring_();a=am((-.72,.7,0),.55,'smirk',.98);m=mx((.72,.7,0),-.55,'flat',.98);l=leg_(None,.85);T=[big('SO, CHAT...',(0,.3,2.96),.32,WE(1.8)),big('GIVE IT BACK?',(0,.3,2.96),.29,MXG()),big('FINDERS KEEPERS?',(0,.3,2.96),.235,USB())]
    def u(p,t):
        s=.13*sin(t*5)+(.0 if t<2.2 else -.10);l.location=(-.52+s,.38,1.10);l.rotation_euler=(0,pi/2+.05*sin(t*11),0);[(c.pose(la=(1.45,-.05),ra=(1.45,-.05),le=.15,re=.15,brow=-.5,lid=.15,lean=.10,look=(d*.5,0)),c.idle(1.),setattr(c.root.location,'x',-d*.72+s),setattr(c.root.rotation_euler,'y',-d*.10+.06*sin(t*5))) for c,d in((a,1),(m,-1))];a.mouth('smirk' if t<2.2 else 'grin');m.mouth('open' if .9<t<2.3 else 'flat');T[0].scale=(pops(t,.10) if t<.92 else .001,)*3;T[1].scale=(pops(t,.95) if t<2.25 else .001,)*3;grow(T[2],t,2.28);camh(mix((-.3,-2.75,1.3),(0,-3.0,1.6),ease(p*1.4)),(-.03,.5,1.62),26,t,.010)
    return u
CUTS=[(0,a_steal,'cut'),(2.55,a_have,'cut'),(4.30,a_fake,'cut'),(6.08,a_who,'cut'),(7.45,b_vs,'whip'),(11.22,c_run,'whip'),(13.62,c_leave,'cut'),(15.14,c_grab,'cut'),(16.80,c_chick,'cut'),(18.18,c_dia,'cut'),(19.52,d_mus,'whip'),(22.08,d_no,'cut'),(24.50,e_map,'whip'),(29.32,e_deal,'cut'),(30.58,f_nine,'whip'),(32.10,f_gold,'cut'),(34.02,f_knew,'cut'),(36.16,f_bruh,'cut'),(38.20,g_river,'whip'),(41.38,g_boom,'cut'),(43.90,g_fix,'cut'),(46.28,h_foot,'whip'),(48.72,h_gold,'cut'),(51.58,i_bowl,'whip'),(54.10,i_avo,'cut'),(56.10,i_aura,'cut'),(57.62,j_best,'whip'),(59.44,j_break,'cut'),(60.66,m_end,'whip')]
END=65.0
