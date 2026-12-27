"""Episode 4: D. B. Cooper, 1971. Shot list + sets."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from sets import *
SK=lambda:mat('skin',(.86,.50,.34),.45);BLK=lambda:mat('pup',(.004,)*3,.05);WHT=lambda:mat('white',(.9,.9,.9),.5);WOOD=lambda:mat('wood',(.22,.09,.035),.35,noise=3);PAP=lambda:mat('paper',(.80,.74,.58),.85)
RED=lambda:mat('nwred',(.62,.025,.02),.35);SUIT=lambda:mat('dcs',(.030,.026,.028),.7);BILL=lambda:mat('bill',(.30,.42,.24),.8,noise=14);CANV=lambda:mat('canv',(.16,.19,.09),.85,noise=10);LEA=lambda:mat('case',(.045,.022,.012),.4)
SIT=-1.42
_text=text
def text(*a,**k): o=_text(*a,**k);o.visible_shadow=False;return o
# ---------------------------------------------------------------- cast
def cooper(loc,rz=0,mood='flat',glasses=True,tie=True,scale=1):
    c=Char(loc,rz,'plain',mood,scale,suit=SUIT());H=c.head;hair(H,mat('dch',(.012,.008,.007),.3),1);cap((0,-.215,.84),(0,-.165,1.1),.066,WHT(),c.body)
    for d in(-1,1): cap((.08*d,-.215,.78),(.14*d,-.13,1.12),.034,mat('lapd',(.05,.044,.048),.6),c.body)
    c.tie=emp((0,0,0),c.body);cap((0,-.272,.80),(0,-.226,1.07),.026,BLK(),c.tie);sph((0,-.225,1.09),(.04,.025,.032),BLK(),c.tie);box((.0,-.292,.90),(.075,.012,.016),G(),c.tie,bev=.003)
    c.gl=emp((0,0,0),H);m=mat('lens',(.006,.006,.008),.06)
    for d in(-1,1): sph((.130*d,-.355,.405),(.118,.022,.090),m,c.gl);tube([(.24*d,-.33,.43),(.345*d,-.15,.43),(.36*d,.03,.42)],.012,m,c.gl)
    cap((-.04,-.37,.425),(.04,-.37,.425),.013,m,c.gl)
    for o in [c.gl]+list(c.gl.children): o.hide_render=not glasses
    for o in c.tie.children: o.hide_render=not tie
    return c
def attendant(loc,rz=0,mood='smirk',scale=.96):
    b=mat('fauni',(.50,.035,.05),.7);c=Char(loc,rz,'plain',mood,scale,suit=b);H=c.head;h=mat('fah',(.30,.12,.035),.45);hair(H,h,-1);skirt(c,b,.36,.20);sph((0,.10,.30),(.375,.30,.30),h,H,seg=36);[sph((.31*d,-.02,.20),(.10,.16,.20),h,H) for d in(-1,1)]
    cyl((.06,.0,.74),.17,.10,b,H,rot=(.05,.12,0),bev=.03);sph((.06,-.17,.75),(.035,.02,.035),G(),H,seg=14);tor((0,0,1.185),.12,.036,mat('fasc',(.85,.75,.55),.7),c.body);sph((.13,-.235,.98),(.05,.02,.025),G(),c.body)
    for d in(-1,1): [cap((d*(.19+.03*j),-.335,.475+.012*j),(d*(.23+.03*j),-.36,.50+.02*j),.007,BLK(),H) for j in(0,1)]
    return c
def pilot(loc,rz=0,k=0):
    c=Char(loc,rz,'plain','flat',1,suit=mat('pil',(.80,.80,.78),.7));H=c.head;hair(H,mat('plh%d'%k,[(.30,.28,.26),(.12,.05,.02)][k],.5));m=mat('pcap',(.02,.03,.08),.6);cyl((0,.02,.60),.35,.12,m,H,bev=.03);cyl((0,.02,.70),.43,.09,m,H,r2=.36,bev=.03);sph((0,-.31,.555),(.22,.16,.025),BLK(),H);sph((0,-.36,.67),(.06,.02,.05),G(),H)
    cap((0,-.268,.80),(0,-.222,1.08),.022,BLK(),c.body);[box((.285*d,0,1.14),(.12,.10,.02),G(),c.body) for d in(-1,1)];tor((0,.02,.42),.375,.018,DST(),H,(0,pi/2*0+pi/2,pi/2));[sph((.355*d,.02,.36),(.05,.08,.09),DST(),H) for d in(-1,1)];tube([(-.35,-.05,.30),(-.27,-.28,.16),(-.10,-.36,.12)],.012,DST(),H)
    return c
def agent(loc,rz=0):
    c=Char(loc,rz,'plain','flat',1,suit=mat('gsuit',(.045,.05,.065),.7));hair(c.head,mat('agh',(.10,.05,.02),.5));cap((0,-.215,.84),(0,-.165,1.1),.062,WHT(),c.body);cap((0,-.268,.80),(0,-.222,1.08),.022,mat('tie2',(.35,.03,.04),.5),c.body);hat(c.head,mat('fedo',(.10,.085,.07),.8),mat('fedb',(.02,.02,.02),.6),'bowler');return c
def sit(c): [setattr(l.rotation_euler,'x',SIT) for l in c.leg]
def arm_(p,d=(0,-1.,.25),m=None,r=.085): sph((0,0,0),(.09,.10,.11),SK(),p);[cap((x*.045,.06,.02),(x*.05,.15,-.01),.022,SK(),p) for x in(-1,0,1)];v=Vector(d);cap(tuple(v.normalized()*.15),d,r,m or SUIT(),p)
def torch_(p): e=emp((0,-.02,-.36),p);cyl((0,0,-.05),.035,.26,DST(),e);cyl((0,0,-.2),.065,.08,DST(),e,r2=.04);cyl((0,0,-.245),.055,.01,mat('tl',(1,.92,.7),.3,emit=14),e);return e
# ---------------------------------------------------------------- props
def stack(loc,p=None,rz=0,k=1.):
    e=emp(loc,p,(0,0,rz));e.scale=(k,)*3;box((0,0,.05),(.34,.15,.10),BILL(),e,bev=.008);box((0,0,.05),(.07,.153,.103),mat('band_',(.80,.72,.50),.8),e,bev=0);return e
def moneybag(loc=(0,0,0),p=None,k=1.):
    e=emp(loc,p);e.scale=(k,)*3;m=mat('sackm',(.60,.54,.42),.9,noise=10);lathe([(.20,0),(.27,.06),(.29,.22),(.22,.36),(.09,.43),(.13,.50)],m,e,28,sy=.8);tor((0,0,.43),.095,.018,mat('rope2',(.40,.28,.14),.9),e);o=text('$',(0,-.245,.20),.24,mat('sgn',(.05,.16,.06),.8),e,ext=.006);o.visible_shadow=False;return e
def chute(loc=(0,0,0),p=None,k=1.):
    e=emp(loc,p);e.scale=(k,)*3;m=CANV();lathe([(.12,.02),(.22,.06),(.26,.20),(.25,.42),(.17,.58),(.06,.62)],m,e,28,sy=.62);box((0,-.145,.27),(.32,.07,.30),mat('canv2',(.22,.25,.12),.85,noise=10),e,bev=.03);[box((x,-.185,.27),(.035,.02,.30),mat('strp',(.45,.38,.22),.8),e,bev=.005) for x in(-.13,.13)];tor((.15,-.19,.44),.05,.012,RED(),e,(pi/2,0,0));[tube([(x,.10,.55),(x*1.2,.30,.42),(x,.12,.06)],.022,mat('strp'),e) for x in(-.14,.14)];return e
def case_():
    e=emp((0,0,0));m=LEA();box((0,0,.07),(.92,.60,.14),m,e,bev=.03);box((0,0,.135),(.84,.52,.02),mat('vel',(.10,.02,.025),.9),e,bev=0);l=emp((0,.30,.14),e);box((0,-.30,.03),(.92,.60,.06),m,l,bev=.03);[box((x,-.605,.02),(.09,.02,.07),G(),l) for x in(-.28,.28)];tor((0,-.31,.07),.09,.018,m,e)
    for i in range(8): cyl((-.27+.085*(i%4),-.09+.0*i,.20+.085*(i//4)),.042,.40,mat('stick',(.62,.03,.02),.55),e,(pi/2,0,0),v=20,bev=.01)
    box((-.14,-.02,.245),(.36,.05,.20),mat('tape',(.03,.03,.03),.4),e,bev=.01);cyl((.24,-.02,.24),.085,.34,mat('batt',(.10,.10,.11),.35,.3),e,(pi/2,0,0),bev=.01);cyl((.24,-.20,.24),.03,.03,G(),e,(pi/2,0,0))
    W=[tube([(-.26+.085*i,-.29,.22+.08*(i%2)),(-.2+.09*i,-.34-.02*i,.36),(.05+.05*i,-.33,.40-.03*i),(.22+.012*i,-.215,.25)],.011,mat('wire%d'%i,[(.8,.05,.03),(.85,.65,.05),(.05,.25,.75),(.05,.55,.15)][i],.35),e) for i in range(4)]
    return e,l
def seat(x,y,p=None):
    e=emp((x,y,0),p);m=mat('seat',(.55,.17,.035),.85,noise=22);n=mat('seat2',(.10,.27,.28),.85,noise=22)
    for d in(-.30,.30): box((d,0,.44),(.54,.56,.18),m,e,bev=.06);box((d,.30,.86),(.52,.16,.80),m,e,bev=.07,rot=(-.10,0,0));box((d,.33,1.24),(.38,.17,.22),n,e,bev=.06,rot=(-.10,0,0))
    for d in(-.60,0,.60): box((d,.0,.62),(.06,.52,.06),DST(),e,bev=.02)
    box((0,.02,.17),(1.0,.36,.34),DST(),e);return e
# ---------------------------------------------------------------- sets
def cabin(rows=4,y0=0,lit=1.,door=True,skip=()):
    """aisle along y; people in the seats look towards -y (cockpit); the last row is at y0, the back door behind it"""
    w=mat('cabw',(.62,.58,.50),.7);n=9+rows;L=[]
    for d in(-1,1):
        box((d*1.78,y0-2.2,.55),(.10,9,1.1),mat('cabl',(.30,.33,.33),.7),None,bev=0)
        for i in range(9):
            y=y0+1.7-i*1.05;box((d*1.78,y,1.95),(.10,.62,1.7),w,None,bev=0);box((d*1.78,y-.525,1.23),(.10,.43,.26),w,None,bev=0);box((d*1.78,y-.525,2.2),(.10,.43,1.0),w,None,bev=0);q=tor((d*1.735,y-.525,1.53),.20,.035,mat('wfr',(.75,.72,.66),.5),None,(0,pi/2,0));q.scale=(1.15,.95,1);box((d*1.90,y-.525,1.53),(.02,.5,.5),mat('ngl',(.012,.022,.05),.08),None,bev=0)
        box((d*1.42,y0-2.2,2.28),(.66,9,.34),w,None,bev=.10)
    box((0,y0-2.2,2.62),(3.6,9,.08),w,None,bev=0);box((0,y0-2.2,-.05),(3.6,9,.1),mat('carp',(.09,.12,.15),.95,noise=30),None,bev=0)
    for i in range(4): y=y0+1.2-i*2.1;box((0,y,2.57),(.34,.95,.03),mat('cl',(1,.82,.55),.4,emit=2.2*lit),None,bev=0);L.append(light((0,y,2.50),(0,y,0),48*lit,.6,(1,.80,.55)))
    for r in range(rows): [seat(d*1.12,y0-r*1.12) for d in(-1,1) if (r,d) not in skip]
    if door:
        for d in(-1,1): box((d*1.13,y0+1.95,1.3),(1.32,.1,2.6),w,None,bev=0)
        box((0,y0+1.95,2.35),(1.0,.1,.55),w,None,bev=0);box((0,y0+1.97,1.03),(.92,.06,2.06),mat('bdoor',(.40,.44,.44),.5),None);text('EXIT',(0,y0+1.88,2.27),.17,mat('exit',(1,.10,.04),.4,emit=2.5),ext=.004)
    return L
def rain(n=60,cx=0,cy=0,w=8,d=8,h=7,z0=-1,seed=3,k=.5):
    r=random.Random(seed);m=mat('rainm',(.55,.68,.95),.3,emit=.35);R=[]
    for i in range(n): o=cyl((0,0,0),.008,k,m,None,v=6);o.visible_shadow=False;R.append((o,cx+r.uniform(-w/2,w/2),cy+r.uniform(-d/2,d/2),r.random()*h,r.uniform(.8,1.2)))
    def u(t,wx=2.,wy=0,v=11):
        for o,x,y,z,s in R: q=(z+t*v*s)%h;o.location=(x+wx*q/h,y+wy*q/h,z0+h-q);o.rotation_euler=(-math.atan2(wy,h),math.atan2(-wx,h)*-1*-1,0)
    return u
def sky(moon=True,cl=True,c=(.010,.016,.045)):
    W_(c,1.0,(.03,.045,.09));r=random.Random(9);m=mat('star',(1,1,1),.5,emit=1.6);[sph((r.uniform(-22,22),40,r.uniform(2,26)),r.uniform(.03,.07),m,seg=8) for _ in range(70)]
    if moon: sph((-4.5,38,12),1.3,mat('moonm',(.95,.93,.82),.9,emit=2.2))
    if cl:
        q=random.Random(5);m=mat('ncl',(.10,.13,.21),1)
        for i in range(10): [sph((q.uniform(-14,14)+(j-2)*1.3,q.uniform(16,30),q.uniform(-5,-1.5)+.4*sin(j*2.)),(2.1,1.2,1.0),m,seg=20) for j in range(5)]
def plane(k=1.,stairs=0.,lit=True):
    """727-like jet: nose at -y, stairs under the tail; returns the pivot and the stairs"""
    e=emp();e.scale=(k,)*3;w=mat('hull',(.70,.72,.74),.28,.25);r=RED()
    f=lathe([(.02,-4.4),(.32,-4.2),(.52,-3.7),(.62,-3.0),(.62,2.2),(.50,3.2),(.30,4.2),(.10,4.9)],w,e,40);f.rotation_euler=(-pi/2,0,0)
    s=lathe([(.625,-3.0),(.628,-2.9),(.628,2.1),(.625,2.2)],r,e,40);s.rotation_euler=(-pi/2,0,0);s.scale=(1,.10,1);s.location=(0,0,.10);s.scale=(1.005,.16,1)
    for d in(-1,1):
        for i in range(17): box((d*.60,-2.6+i*.28,.20),(.05,.13,.12),mat('pwin',(1,.78,.42),.3,emit=3.0 if lit else 0),e,bev=.02)
        me=bpy.data.meshes.new('wing');me.from_pydata([(d*.45,-.9,-.30),(d*4.3,1.5,-.05),(d*4.3,2.0,-.05),(d*.45,1.1,-.30),(d*.45,-.9,-.42),(d*4.3,1.5,-.10),(d*4.3,2.0,-.10),(d*.45,1.1,-.42)],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.materials.append(w);o=bpy.data.objects.new('wing',me);lib.S.collection.objects.link(o);o.parent=e
        me=bpy.data.meshes.new('tw');me.from_pydata([(0,4.3,2.05),(d*1.5,5.0,2.10),(d*1.5,5.35,2.10),(0,5.15,2.05),(0,4.3,1.98),(d*1.5,5.0,2.06),(d*1.5,5.35,2.06),(0,5.15,1.98)],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.materials.append(r);o=bpy.data.objects.new('tw',me);lib.S.collection.objects.link(o);o.parent=e
        cyl((d*.72,2.9,.32),.25,1.3,w,e,(pi/2,0,0),bev=.04);cyl((d*.72,2.24,.32),.20,.04,BLK(),e,(pi/2,0,0));sph((d*4.3,1.75,-.07),.05,mat('nav%d'%(d>0),[(1,.03,.02),(.03,1,.1)][d>0],.3,emit=9),e,seg=12)
    me=bpy.data.meshes.new('fin');me.from_pydata([(x,y,z) for x in(-.05,.05) for y,z in((2.7,.55),(4.25,2.1),(5.2,2.1),(4.6,.30))],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.materials.append(r);o=bpy.data.objects.new('fin',me);lib.S.collection.objects.link(o);o.parent=e
    box((0,-3.78,.30),(.62,.34,.17),mat('cwin',(.95,.75,.45),.2,emit=1.4),e,bev=.05,rot=(.6,0,0))
    h=emp((0,2.95,-.36),e,(stairs,0,0));m=DST();box((0,.75,-.03),(.40,1.5,.05),m,h,bev=.01);[box((0,.12+i*.17,.03),(.36,.05,.07),STEEL(),h,bev=.005) for i in range(8)]
    cyl((0,-3.0,-.85),.04,.6,m,e);[cyl((x,-3.0,-1.12),.10,.06,BLK(),e,(0,pi/2,0)) for x in(-.07,.07)];[cyl((x,.7,-.80),.05,.7,m,e) for x in(-.7,.7)];[cyl((x+d,.7,-1.10),.14,.08,BLK(),e,(0,pi/2,0)) for x in(-.7,.7) for d in(-.08,.08)]
    return e,h
def stairwell():
    """the open back stairs seen from inside/behind: opening at y=0, steps go down towards +y"""
    w=mat('cabw',(.62,.58,.50),.7);[box((d*1.05,0,1.2),(.9,.12,2.9),w,None,bev=0) for d in(-1,1)];[sph((d*3.2,-.35,1.0),(2.6,.5,3.6),mat('hull',(.70,.72,.74),.28,.25)) for d in(-1,1)];box((0,-.1,4.0),(3.6,.2,2.2),mat('hull'),None,bev=.05);box((0,0,2.65),(1.4,.12,.6),w,None,bev=0);[box((d*.66,-1.5,1.2),(.08,3,2.9),w,None,bev=0) for d in(-1,1)];box((0,-1.5,-.05),(1.4,3,.1),DST(),None,bev=0);box((0,-1.5,2.4),(1.4,3,.1),w,None,bev=0)
    for i in range(7): box((0,.20+i*.30,-.12-i*.20),(1.05,.26,.05),STEEL(),None,bev=.01)
    for d in(-1,1): cap((d*.56,.1,.72),(d*.56,2.2,-.68),.028,STEEL());[cap((d*.56,.25+i*.6,.62-i*.4),(d*.56,.25+i*.6,-.15-i*.4),.016,STEEL()) for i in range(4)];cap((d*.60,.05,-.15),(d*.60,2.3,-1.62),.05,DST())
    text('EXIT',(0,-.10,2.52),.15,mat('exit',(1,.10,.04),.4,emit=2.5),ext=.004)
def desk():
    W_((.03,.035,.05),.5);box((0,3,2.2),(9,.1,6),mat('offw',(.13,.12,.09),.85,noise=2));box((0,.15,.78),(3.2,1.3,.09),WOOD());box((0,-.4,.38),(2.8,.06,.75),WOOD());floor((.09,.05,.03),.35);[box((-2.0+i*.62,2.75,.75),(.56,.4,1.5),mat('fcab',(.13,.18,.15),.45,.4)) for i in range(3)];[box((-2.0+i*.62,2.53,.3+.48*j),(.48,.02,.4),mat('fcab2',(.17,.23,.19),.45,.4)) for i in range(3) for j in range(3)]
def forest(n=26,seed=2,y0=2.,y1=16):
    r=random.Random(seed);b=mat('bark',(.06,.035,.02),.95,noise=8);g=mat('fir',(.018,.055,.035),.95,noise=9)
    for i in range(n):
        x,y=r.uniform(-8,8),r.uniform(y0,y1);x+=1.2*(1 if x>0 else -1);h=r.uniform(4.5,8);e=emp((x,y,0));cyl((0,0,h*.3),.14,h*.6,b,e,v=12);[cyl((0,0,h*(.38+.17*j)),h*(.20-.042*j),h*.26,g,e,v=18,r2=.02) for j in range(4)]
    box((0,8,-.1),(40,40,.2),mat('fgr',(.035,.05,.028),.98,noise=5))
def canopy(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3
    for i in range(12):
        a,b=i*pi/6,(i+1)*pi/6;V=[];F=[]
        for j in range(8):
            q=j/7*pi/2
            for s in range(4): c=a+(b-a)*s/3;rr=cos(q)*(1+.04*sin(pi*s/3));V.append((rr*cos(c),rr*sin(c),.72*sin(q)))
        F=[(j*4+s,j*4+s+1,(j+1)*4+s+1,(j+1)*4+s) for j in range(7) for s in range(3)];me=bpy.data.meshes.new('cn');me.from_pydata(V,[],F);me.materials.append(mat('cano%d'%(i%2),[(.85,.80,.70),(.60,.10,.05)][i%2],.8));[setattr(f,'use_smooth',True) for f in me.polygons];o=bpy.data.objects.new('cn',me);lib.S.collection.objects.link(o);o.parent=e
        tube([(cos(a),sin(a),0),(.03*cos(a),.03*sin(a),-1.25)],.006,WHT(),e)
    return e
# ================================================================ HOOK
def a_jump():
    sky(True);stairwell();c=cooper((0,.35,-.14),pi,'flat');mb=moneybag((0,.30,.62),c.body,.62);mb.rotation_euler=(0,0,pi);R=rain(70,0,3.2,5,5,7,-3);light((0,-1.6,2.2),(0,.4,1.2),70,.2,WARM);light((2.4,3.2,3.0),(0,.4,1.1),190,.3,MOON);K=light((-4,9,5),(0,.4,1),0,.4,(.75,.85,1))
    def u(p,t):
        R(t,2.4,-1.5);K.data.energy=1700 if .62<t<.70 or .80<t<.95 else 0;f=sin(t*21);c.pose(la=(.35,.95),ra=(.35,.95),le=.15,re=.15,lean=.10+.03*f,head=(.18,0,.10*sin(t*5)));c.live(t);c.root.location=(0,.35+.55*ease(t/2.3),-.14-.36*ease(t/2.3));camh(mix((.10,-2.55,1.75),(.0,-1.25,1.55),ease(p)),(0,1.3,.75),25,t,.05)
    return u
def a_face():
    sky(True);stairwell();c=cooper((0,.62,-.36),pi*0+pi,'smirk');mb=moneybag((0,-.36,.52),c.body,.62);R=rain(70,0,2.6,4,4,6,-2);light((-1.2,3.2,1.6),(0,.7,1.0),75,.2,(1,.78,.5));light((1.8,2.6,2.8),(0,.6,1.2),120,.3,MOON);light((0,-1.2,2.2),(0,.4,1.3),60,.2,WARM);T=text('$200,000',(0,.95,1.86),.20,mat('ttl',(1,.80,.35),.4,emit=1.6),rot=(pi/2,0,pi),ext=.012)
    def u(p,t):
        R(t,2.,1.5);k=ease((t-.45)*7);T.scale=(max(.001,k*(1+.15*max(0,1-abs((t-.65)*7)))),)*3;c.pose(la=(.55,-.25),ra=(.55,-.25),le=1.25,re=1.25,lean=.06,head=(-.02,.05*sin(t*3),.12*sin(t*2.2)));c.live(t);c.tie.rotation_euler=(0,.05*sin(t*19),0);camh(mix((-.75,3.7,.55),(-.25,3.05,.85),ease(p)),(0,.6,1.15),25,t,.03,3.2,focus=(0,.4,1.2))
    return u
def a_fall():
    sky(True);e,h=plane(1.,.55);e.location=(0,9,2.6);e.rotation_euler=(0,0,.65);c=cooper((0,0,0),0,'flat',scale=1.);mb=moneybag((0,-.36,.52),c.body,.62);R=rain(80,0,5,9,8,9,-4,k=.7);light((-6,2,9),(0,8,1),2300,.8,MOON);light((3,-1,4),(0,6,0),520,.5,(.6,.75,1))
    def u(p,t):
        R(t,2.5,0,16);e.location=(.4-1.6*t,9-.8*t,2.7+.1*sin(t*3));f=ease(t/1.9)**1.3;c.root.location=mix((.75,5.2,1.7),(.30,7.0,-4.8),f);c.root.rotation_euler=(1.2+1.6*t,.6*t,1.2+2.2*t);c.pose(la=(.8,1.1),ra=(.8,1.1),le=.3,re=.3,head=(-.3,0,0));[setattr(l.rotation_euler,'x',.3*d) for l,d in zip(c.leg,(-1,1))];c.idle(1.);camh(mix((-.6,-2.2,1.6),(.2,-1.6,2.1),ease(p)),mix((.2,8,2.0),(.45,8,-.9),ease(t/1.6)),27,t,.05,roll=.10*p)
    return u
# ================================================================ THE STRANGER
def b_plane():
    W_((.42,.24,.30),1.0,(1.0,.45,.18));clouds(30,3,9,(.90,.45,.35));q=random.Random(4);m=mat('dcl',(.85,.50,.42),1);[sph((q.uniform(-16,16),q.uniform(10,26),q.uniform(-5,-3)),(3.2,2.,1.1),m,seg=20) for _ in range(16)];e,h=plane(1.,0);light((9,6,4),(0,9,1),3800,1.,(1,.62,.32));light((-7,-2,6),(0,9,1),900,1.,COOL);T=text('1971',(0,11,5.6),1.5,mat('ttl',(1,.86,.60),.4,emit=1.6),ext=.08)
    def u(p,t): e.location=(2.4-1.5*t,9-.4*t,1.5+.12*sin(t*2));e.rotation_euler=(-.05,.10*sin(t*1.4),-1.05+.1*p);k=ease((t-.12)*6);T.scale=(max(.001,k),)*3;camh(mix((2.2,-2.0,4.4),(-.8,-3.0,3.4),ease(p)),mix((.6,9,2.2),(-.4,9,2.5),ease(p)),26,t,.03)
    return u
def b_ticket():
    W_((.05,.045,.05),.5);box((0,.3,.80),(4,1.8,.1),WOOD());box((0,3,2),(9,.1,6),mat('tw',(.20,.13,.07),.85,noise=2));tk=emp((0,.0,.86),None,(0,0,.10));box((0,0,0),(1.30,.62,.012),PAP(),tk,bev=0);box((0,.23,.008),(1.30,.13,.004),RED(),tk,bev=0);text('AIRLINE TICKET',(0,.23,.012),.075,WHT(),tk,rot=(0,0,0),ext=.001);ft=bpy.data.fonts.load(os.path.abspath('../../fonts/hand.ttf'),check_existing=True);N=[]
    for i,ch in enumerate('Dan Cooper'):
        if ch!=' ': o=text(ch,(-.47+.105*i,-.05,.010),.26,mat('ink',(.02,.04,.25),.5),tk,rot=(0,0,0),ext=.001);o.data.font=ft;N.append(o)
    [box((0,z,.008),(1.15,.006,.003),mat('ln',(.3,.3,.3),.6),tk,bev=0) for z in(-.14,-.24)];h=emp((0,0,0));arm_(h,(.35,-.95,.40));pn=cap((-.03,.10,-.10),(.06,.02,.26),.016,BLK(),h);c=cooper((0,2.0,0),0,'flat');light((-1.2,-.8,2.4),(0,.1,.9),85,.12,WARM);light((1.6,.9,2.6),(0,1.2,1.2),90,.3,COOL)
    def u(p,t): q=min(1,max(0,(t-.15)/1.75));[setattr(o,'hide_render',i/len(N)>q) for i,o in enumerate(N)];x=-.47+.95*q;h.location=(x+.10,-.16+.03*sin(t*30)*(q<1),1.02+(.35*ease((t-1.95)*3)));c.live(t);camh(mix((-.45,-.95,1.65),(.15,-1.05,1.95),ease(p)),mix((-.15,.0,.88),(.05,.05,.88),ease(p)),24,t,.01)
    return u
def c_drink():
    W_((.03,.035,.05),.5);cabin(3,0,skip=((1,-1),(2,-1)));c=cooper((-1.40,.02,-.06),0,'flat');sit(c);bg=[person('crowd',(x,y,-.06),0,'flat',seed=s) for x,y,s in((.84,-1.12,3),(1.40,0,8))];[sit(b) for b in bg];tr=box((-1.40,-.52,.80),(.50,.36,.03),mat('tray',(.70,.67,.60),.5));gl=emp((-1.30,-.55,.82));cyl((0,0,.08),.055,.16,mat('glas',(.85,.92,1),.05,alpha=.22),gl);cyl((0,0,.06),.048,.10,mat('brb',(.62,.22,.03),.1,emit=.25),gl);box((.0,0,.12),(.05,.05,.05),mat('icec',(.9,.95,1),.1,trans=.6),gl,rot=(.3,.4,.2));light((-.4,-1.9,2.0),(-1.4,0,1.2),60,.12,WARM);light((-1.7,-1.2,1.6),(-1.3,0,1.1),12,.1,COOL)
    def u(p,t): q=ease((t-.55)*2.2);sit(c);c.pose(ra=(1.05+.45*q,-.05),re=.75+.75*q,la=(.6,.05),le=.8,head=(-.10*q,0,.20*(1-q)));c.live(t);gl.location=mix((-1.30,-.55,.82),(-1.29,-.44,1.17),q);gl.rotation_euler=(.5*q,0,0);[(sit(b),b.live(t+i)) for i,b in enumerate(bg)];camh(mix((-.25,-2.5,1.30),(-1.0,-2.0,1.36),ease(p)),mix((-1.15,0,1.12),(-1.35,0,1.16),ease(p)),27,t,.012,3.2,focus=(-1.4,-.2,1.3))
    return u
def note_(p=None): e=emp((0,0,0),p);box((0,0,0),(.30,.012,.19),WHT(),e,bev=0);box((0,-.008,.0),(.30,.006,.004),mat('fold',(.6,.6,.6),.8),e,bev=0);return e
def c_note():
    W_((.03,.035,.05),.5);cabin(3,0,skip=((1,-1),(2,-1)));c=cooper((-.84,.02,-.06),0,'flat');sit(c);a=attendant((.25,-.42,0),-1.75);n=note_();light((.6,-2.2,2.0),(-.4,-.2,1.3),75,.12,WARM);light((-1.4,-2.0,2.1),(0,-.6,1.4),45,.15,COOL)
    def u(p,t): q=ease(t/.7);sit(c);c.pose(ra=(.9+.45*q,.25*q),re=.55,la=(.6,.05),le=.8,head=(-.05,0,.55*q));c.live(t);a.pose(la=(1.15*q,-.1),le=.45,ra=(.2,.1),head=(.22,0,.15),look=(.1,-.5));a.live(t);lib.bpy.context.view_layer.update();n.location=c.elb[1].matrix_world@Vector((0,-.04,-.42));n.rotation_euler=(.2,.1*sin(t*6),.5);camh(mix((-.95,-2.9,1.35),(-.45,-2.35,1.38),ease(p)),(-.32,-.2,1.20),25,t,.012)
    return u
def d_purse():
    W_((.03,.035,.05),.5);cabin(3,0);a=attendant((.0,-.75,0),0,'smirk');c=cooper((-.84,.02,-.06),0,'flat');sit(c);n=note_();light((-.8,-2.6,2.0),(0,-.7,1.5),85,.12,WARM);light((1.3,-1.7,2.1),(0,-.7,1.4),45,.15,COOL)
    def u(p,t): q=ease((t-1.95)/.5);f=ease((t-.3)*3)*(1-q);a.pose(la=(.4,.05),le=.6,ra=(1.45-.75*q,-.10),re=.75+.35*q,head=(.06+.2*q,.12*f,.18*f),look=(-.9*f,-.7*q),lid=.30*f,brow=.12*f,browz=.03*f);a.live(t);a.mouth('grin' if t<1.9 else 'smirk');lib.bpy.context.view_layer.update();n.location=a.elb[1].matrix_world@Vector((0,-.05,-.40));n.rotation_euler=(.1,0,.1);n.scale=(1-.8*ease((t-2.32)*4),)*3;sit(c);c.pose(la=(.6,.05),ra=(.6,.05),le=.8,re=.8,head=(0,0,.5));c.live(t);camh(mix((.35,-2.6,1.55),(.18,-2.0,1.52),ease(p)),mix((-.12,-.6,1.42),(-.05,-.6,1.40),ease(p)),27,t,.012,2.8,focus=(0,-.95,1.5))
    return u
def e_lean():
    W_((.02,.025,.04),.5);cabin(3,0,.55);c=cooper((-.80,.02,-.06),0,'flat');sit(c);a=attendant((.68,.02,-.06),0,'smirk');sit(a);light((-.5,-1.9,2.0),(-.7,0,1.2),50,.10,WARM);light((1.4,-1.9,1.9),(.7,0,1.2),42,.15,COOL)
    def u(p,t): q=ease((t-.25)/.7);sit(c);c.body.location.x=0;c.pose(la=(.5,.1),ra=(.7,.35*q),le=.6,re=.6,head=(0,0,.65*q));c.live(t);c.body.rotation_euler.y=.30*q;c.mouth('open' if t>.98 and t<2.6 and sin(t*22)>-.1 else 'flat');sit(a);w=ease((t-2.35)*5);a.pose(la=(.6,.05),ra=(.6,.05),le=.8,re=.8,head=(0,0,-.60*ease((t-1.35)*4)),look=(-.6,0),browz=.06*w,brow=.45*w);a.live(t);a.wide(1+.22*w);a.mouth('open' if w>.5 else 'flat');camh(mix((.10,-3.1,1.35),(-.02,-2.15,1.30),ease(p)),(0,0,1.22),27,t,.012)
    return u
def e_bomb():
    W_((.02,.02,.03),.5);a=attendant((0,0,0),0,'open');box((0,2.2,1.5),(6,.1,5),mat('cabw',(.62,.58,.50),.7));K=light((-.8,-1.8,1.9),(0,-.2,1.6),55,.08,(1,.45,.30));light((1.2,-1.3,2.0),(0,-.2,1.6),40,.12,COOL);n=note_();h=emp();arm_(h,(.35,-.7,-.5),mat('fauni',(.50,.035,.05),.7))
    def u(p,t): a.pose(head=(.05,.02*sin(t*31),0),look=(.12*sin(t*26),-.25*(t<.35)),browz=.08,brow=.55,la=(.3,.1),ra=(.3,.1));a.live(t);a.wide(1.32);a.mouth('open' if t>.3 else 'flat');n.location=(.06,-.75,1.17+.01*sin(t*40));n.rotation_euler=(.35,.03*sin(t*37),.1);h.location=(.22,-.78,1.12+.01*sin(t*40));camh(mix((.15,-2.15,1.58),(.03,-1.55,1.62),ease(p)),(0,-.2,1.56),31,t,.02,2.8,focus=(0,-.35,1.6))
    return u
def f_case():
    W_((.02,.02,.03),.5);cabin(2,2.2,.3,False);e,l=case_();e.location=(0,0,.80);box((0,0,.75),(1.6,.9,.09),mat('seat',(.55,.17,.035),.85,noise=22));c=cooper((0,.95,.0),0,'flat');R=light((0,-.1,1.05),(0,.3,1.5),0,.15,(1,.25,.12),'POINT');light((-1.1,-1.1,2.3),(0,0,.95),70,.10,WARM);light((1.4,1.2,2.4),(0,.3,1.2),70,.2,COOL)
    def u(p,t): q=ease((t-.05)/.42);l.rotation_euler.x=-1.75*q;R.data.energy=7*q*(1+.2*sin(t*16));c.pose(la=(1.0,.05),ra=(1.0,.05),le=.5,re=.5,head=(.25,0,0));c.live(t);camh(mix((-.35,-1.45,1.85),(.10,-1.02,1.50),ease(p)),(0,.12,1.08),29,t,.012)
    return u
def f_wire():
    W_((.02,.02,.03),.5);e,l=case_();l.rotation_euler.x=-1.75;h=emp();h.scale=(.55,)*3;arm_(h,(.75,-1.0,.9));light((-.6,-.9,.9),(0,-.2,.3),16,.05,(1,.55,.35));light((.9,-.3,.9),(0,-.2,.3),14,.1,COOL);box((0,0,-.05),(4,4,.08),mat('blackc',(.022,.022,.03),.7));box((0,2,1),(6,.1,4),mat('bbk',(.05,.02,.02),.9));L=mat('led2',(1,.03,.01),.3,emit=8);sph((.24,-.215,.335),.022,L,e);G_=light((.24,-.28,.36),(.1,-.2,.2),1.,.03,(1,.1,.05),'POINT')
    def u(p,t): on=int(t*5)%2==0;emis(L,14 if on else .4);G_.data.energy=1.1 if on else 0;q=ease(t/1.3);h.location=(.10+.18*(1-q)+.004*sin(t*45),-.56-.05*(1-q),.43+.006*sin(t*38));h.rotation_euler=(0,0,.1);camh(mix((-.42,-1.05,.62),(-.12,-.95,.50),ease(p)),(.06,-.22,.29),33,t,.007,2.0,focus=(.08,-.42,.36))
    return u
# ================================================================ THE DEMAND
def g_money():
    W_((.02,.03,.03),.5);floor((.05,.07,.06),.25);r=random.Random(2);P=[(x*.37+.02*r.random(),y*.17,z*.105,r.uniform(-.06,.06)) for z in range(5) for y in range(-2,3) for x in range(-2+z//2,3-z//2)];S_=[stack((a,b,c),None,d) for a,b,c,d in P];T=text('$200,000',(0,.55,1.22),.34,mat('ttl',(1,.80,.35),.4,emit=1.6),ext=.02);light((-1.4,-1.8,2.3),(0,0,.3),120,.12,WARM);light((1.6,1.0,2.0),(0,0,.4),80,.2,(.4,1,.6));box((0,2.6,1.5),(8,.1,5),mat('gbk',(.03,.07,.05),.9))
    def u(p,t):
        for i,(o,q) in enumerate(zip(S_,P)): f=max(0,1-(t-.012*i)/.22);o.location=(q[0],q[1],q[2]+2.6*f*f)
        k=ease((t-.75)*6);T.scale=(max(.001,k*(1+.15*max(0,1-abs((t-.98)*6)))),)*3;camh(mix((-.8,-2.5,.55),(.3,-2.35,1.15),ease(p)),(0,.1,.66),28,t,.012)
    return u
def four(why=False):
    W_((.02,.03,.04),.5);floor((.06,.07,.08),.2);box((0,2.4,1.5),(9,.1,5),mat('hbk',(.06,.09,.11),.9,noise=2));C=[chute((x,y,0),None,1.) for x,y in((-.62,.25),(.0,.45),(.62,.25),(.05,-.35))];light((-1.7,-2.0,2.6),(0,0,.4),130,.12,WARM);light((1.8,1.4,2.3),(0,0,.4),110,.2,COOL);return C
def g_chutes():
    C=four();N=[text(str(i+1),(q.location.x,q.location.y-.32,.86),.24,mat('ttl',(1,.80,.35),.4,emit=1.6),ext=.012) for i,q in enumerate(C)]
    def u(p,t):
        sh=0
        for i,(c,n) in enumerate(zip(C,N)): a=.10+.24*i;f=max(0,1-(t-a)/.16) if t>a else 3;c.location.z=2.4*f*f if f<2 else 9;k=ease((t-a-.12)*9);n.scale=(max(.001,k),)*3;sh+=math.exp(-(t-a-.16)*11)*(t>a+.16)
        camh(mix((.8,-2.5,1.5),(-.1,-2.45,1.1),ease(p)),(0,.1,.50),32,t,.008+.03*sh)
    return u
def g_why():
    W_((.02,.025,.04),.5);cabin(3,0,.45);c=cooper((-.80,.02,-.06),0,'smirk');sit(c);T=text('4?',(.02,.35,1.72),.46,mat('ttl',(1,.80,.35),.4,emit=1.6),ext=.03);light((-.2,-1.9,1.9),(-.8,0,1.2),52,.10,WARM);light((-1.6,-1.4,1.8),(-.8,0,1.2),26,.12,COOL)
    def u(p,t): sit(c);k=ease((t-.50)*6);T.scale=(max(.001,k),)*3;T.rotation_euler.z=.12*sin(t*4);q=ease((t-.5)*3);c.pose(ra=(1.55,-.35),re=1.75,la=(.6,.05),le=.8,head=(.06,.10*q,.18));c.gl.location=(0,-.03*q,-.085*q);c.gl.rotation_euler=(.10*q,0,0);c.pose(ra=(1.0,.0),re=.9,la=(.6,.05),le=.8,head=(.10*q,.08*q,.20),look=(.4,.35),brow=.25*q,browz=.05*q,lid=.12);c.live(t);camh(mix((.15,-2.1,1.32),(-.25,-1.6,1.36),ease(p)),mix((-.40,0,1.36),(-.42,0,1.38),ease(p)),25,t,.01)
    return u
def h_host():
    W_((.02,.025,.04),.5);cabin(3,.6,.5);c=cooper((-.40,-.55,0),0,'flat');a=attendant((.42,-.55,0),0,'sad');C=[chute((x,-1.15,0),None,.85) for x in(-.40,.42)];light((-.9,-3.0,2.1),(0,-.5,1.2),90,.12,WARM);light((1.3,-2.6,2.1),(0,-.5,1.2),60,.15,COOL)
    def u(p,t): q=ease((t-.6)*3);c.pose(ra=(.25,.55*q+.1),re=.25,la=(.2,.12),head=(0,0,.35*q));c.live(t);a.pose(la=(.9*q,-.2),ra=(.9*q,-.2),le=1.3*q,re=1.3*q,head=(.05,0,-.30*q),look=(-.5*q,-.3),browz=.05*q,brow=.45*q);a.live(t);a.wide(1+.15*q);[setattr(o.rotation_euler,'z',.12*sin(t*2+i)) for i,o in enumerate(C)];camh(mix((.7,-3.6,.65),(.05,-3.2,1.25),ease(p)),(0,-.6,.98),28,t,.012)
    return u
def h_fbi():
    desk();a=agent((0,1.0,0),0);q=chute((.0,.10,.83),None,.72);sc=emp();[cap((0,0,0),(s*.035,0,.24),.012,STEEL(),sc) for s in(-1,1)];[tor((s*.035,0,-.06),.045,.013,mat('sch',(.6,.05,.03),.4),sc,(pi/2,0,0)) for s in(-1,1)];light((-1.5,-1.6,2.6),(0,.8,1.5),130,.15,WARM);light((2.0,1.9,2.8),(0,1,1.5),130,.3,COOL);gobo((.3,2.9,1.9),(3.,-2.6,3.6),700,(1,.78,.5),2,7)
    def u(p,t): w=ease((t-.95)*4);a.pose(ra=(1.35-.35*w,-.10+.2*w),re=.8,la=(.9,-.1),le=.7,head=(.12*(1-w),.0,.30*sin(t*9)*w*(t<1.9)),look=(0,-.5*(1-w)),brow=.45*w-.2*(1-w),browz=.04*w);a.live(t);a.mouth('sad' if w>.5 else 'flat');lib.bpy.context.view_layer.update();sc.location=a.elb[1].matrix_world@Vector((0,-.05,-.36));sc.rotation_euler=(.6+.8*w,0,.3);camh(mix((.95,-2.3,1.3),(.15,-1.85,1.5),ease(p)),(0,.7,1.40),29,t,.012)
    return u
def tarmac(rain_=True):
    sky(False,False);floor((.018,.022,.032),.12);r=random.Random(3);[sph((r.uniform(-14,14),r.uniform(18,30),.12),.05,mat('rl%d'%(i%2),[(1,.75,.35),(.2,.45,1)][i%2],.3,emit=10),seg=8) for i in range(26)];[box((x,32,1.2),(3.5,1,2.4),mat('term',(.05,.06,.09),.9),None,bev=0) for x in(-8,-3.5,6)];[box((x+dx*.5,31.4,1.2),(.3,.05,.3),mat('tw2',(1,.75,.40),.4,emit=2.4),None,bev=0) for x in(-8,-3.5,6) for dx in range(-3,4)]
def i_money():
    tarmac();e,h=plane(1.5,.62);e.location=(3.4,5.6,1.88);e.rotation_euler.z=pi;a=agent((.35,-2.3,0),.0);b=moneybag((0,0,0),None,1.25);R=rain(50,0,-1,7,6,6,0);light((-3.,-4.6,3.2),(0,-2,1),260,.3,WARM);light((4,1,5),(0,-1,1),500,.5,MOON);light((0,-.6,1.6),(0,-1.4,.3),60,.2,WARM)
    a.root.rotation_euler.z=pi
    def u(p,t): R(t,1.5);a.loc=(.25,-3.4,0);a.root.location.x=.25;a.root.location.y=-3.4+t*.75;a.walk(t,1.7,.45,ra=(.9,-.05),la=(.9,-.05),le=.9,re=.9);b.location=(.25,a.root.location.y+.46,.62+.02*sin(t*10));camh(mix((-3.0,-.9,.70),(-2.5,-1.5,1.05),ease(p)),(.25,a.root.location.y+.35,1.05),27,t,.02)
    return u
def i_free():
    tarmac();e,h=plane(1.7,.0);e.location=(-1.8,8.6,2.15);e.rotation_euler.z=-1.15;P=[person('lady' if i%2 else 'crowd',(-1.5+.72*(i%3)+.2*(i//3),1.2+1.15*(i//3)+.3*(i%3),0),0,'smirk' if i%3 else 'grin',.95,seed=20+i) for i in range(6)];R=rain(45,0,0,7,5,6,0);light((-2.2,-3.2,3.0),(0,.5,1.1),230,.3,WARM);light((3.5,4,5),(0,1,1),420,.5,MOON)
    def u(p,t):
        R(t,1.5)
        for i,c in enumerate(P): y=c.loc[1]-t*1.05;c.root.location.y=y;c.walk(t+i*.21,1.8,.45,head=(-.02,0,.2*sin(t*2+i)),browz=.03);c.root.location.y=y
        camh(mix((.7,-4.2,1.0),(-.1,-4.7,1.6),ease(p)),(-.1,1.,1.15),27,t,.016)
    return u
# ================================================================ THE ORDER
def cockpit():
    W_((.012,.018,.04),.6);d=mat('cpd',(.045,.05,.055),.6);box((0,-1.05,.80),(2.7,.45,.75),d,None,bev=.06);box((0,-.55,.55),(.42,1.0,.5),d);box((0,1.35,1.4),(3,.1,3),mat('cpw',(.22,.24,.23),.7));box((0,.2,2.55),(3,2.6,.1),d);[box((x*1.42,.1,1.2),(.1,2.8,2.7),mat('cpw'),None,bev=0) for x in(-1,1)];r=random.Random(6);L=[]
    for i in range(24): m=mat('btn%d'%(i%4),[(1,.55,.10),(.1,.8,.3),(.9,.85,.6),(.2,.45,1)][i%4],.4,emit=2.);L.append(cyl((-1.05+.19*(i%12),-.80,.80+.17*(i//12)),.035,.03,m,None,(pi/2,0,0),v=14))
    [cyl((x,-.81,1.10),.10,.03,mat('dial',(.75,.72,.62),.5,emit=.35),None,(pi/2,0,0),v=24) for x in(-.95,-.65,-.35,.35,.65,.95)];P=[pilot((-.62,.15,-.05),0,0),pilot((.62,.15,-.05),0,1)]
    for c in P: sit(c)
    [tor((x,-.42,1.0),.17,.022,BLK(),None,(1.2,0,0)) for x in(-.62,.62)];return P
def j_order():
    P=cockpit();light((-1.0,-1.6,2.1),(-.3,.1,1.3),60,.12,WARM);light((1.2,-1.5,1.9),(.4,.1,1.3),50,.15,COOL);sp=emp((0,.35,2.18));box((0,0,0),(.42,.12,.26),DST(),sp);[box((0,-.065,-.08+.04*i),(.32,.01,.012),BLK(),sp,bev=0) for i in range(5)];wv=[tor((0,-.12,0),.18,.008,mat('wv',(1,.55,.15),.4,emit=2.),sp,(pi/2,0,0)) for _ in range(3)]
    def u(p,t):
        for i,o in enumerate(wv): q=(t*1.6+i/3)%1;o.scale=(1+1.3*q,1+1.3*q,1);o.hide_render=q>.85
        for i,c in enumerate(P): s=1 if i==0 else -1;w=ease((t-.5-.15*i)*4);sit(c);c.pose(la=(1.0,.05),ra=(1.0,.05),le=.35,re=.35,head=(-.25*w+(.10 if t>1.45 else 0),0,s*(.35*w)),look=(.3*s*w,.6*w*(t<1.4)),browz=.05*w,brow=.35*w);c.live(t+i);c.wide(1+.12*w)
        camh(mix((.35,-3.1,1.15),(-.05,-2.35,1.5),ease(p)),(0,.1,1.52),26,t,.012)
    return u
def j_low():
    sky(True);e,h=plane(1.,0);forest(46,7,6,26);light((-6,2,10),(0,10,2),3000,1.,MOON);light((4,-2,5),(0,8,2),500,.6,(.6,.7,1));T=[text(s,(x,8.5,z),1.25,mat('ttl',(1,.80,.35),.4,emit=1.6),ext=.05) for s,x,z in(('LOW',-.7,9.9),('SLOW',.4,8.6))];R=rain(60,0,4,9,8,10,0)
    def u(p,t):
        R(t,2.);e.location=(3.4-1.75*t,11,6.6+.10*sin(t*2.4));e.rotation_euler=(-.06,.05*sin(t*2),-1.3)
        for o,a in zip(T,(.60,1.08)): k=ease((t-a)*6);o.scale=(max(.001,k),)*3
        camh(mix((1.4,-3.8,2.6),(-.5,-4.2,3.6),ease(p)),(.0,10,6.3),25,t,.025)
    return u
def k_cock():
    W_((.02,.025,.04),.5);cabin(4,1.5,.7,False);dr=emp((-.48,-2.6,0));m=mat('bdoor',(.40,.44,.44),.5);[box((d*1.13,-2.6,1.3),(1.30,.1,2.6),mat('cabw',(.62,.58,.50),.7)) for d in(-1,1)];box((0,-2.6,2.38),(1.0,.1,.5),mat('cabw'));box((.48,0,1.05),(.94,.05,2.1),m,dr);sph((.84,-.05,1.05),.04,G(),dr);a=attendant((.0,-3.0,0),0,'sad');c=cooper((0,.9,0),0,'flat');light((-.8,-4.8,2.2),(0,-3,1.4),70,.12,WARM);light((0,-1.6,2.2),(0,.9,1.2),50,.3,WARM);light((1.2,-4.2,1.8),(0,-3,1.4),35,.15,COOL)
    def u(p,t): y=-2.0-t*.75;a.root.location=(0,y,0);a.loc=(0,y,0);a.walk(t,1.7,.35,head=(0,0,.75*(.35<t<.95)),browz=.05,brow=.45);a.root.location.y=y;dr.rotation_euler.z=-1.6*(1-ease((t-.72)/.26));c.pose(la=(.2,.15),ra=(1.4,-.1),re=.1);c.live(t);camh(mix((.65,-5.4,1.5),(.35,-5.6,1.35),ease(p)),(0,-1.5,1.30),29,t,.012+.03*math.exp(-abs(t-.98)*12))
    return u
def k_alone():
    W_((.012,.018,.035),.5);L=cabin(7,1.2,.6);c=cooper((0,1.2,0),0,'flat');b=moneybag((0,.95-.55,0),None,.75);q=chute((-.0,.27,.62),c.body,.62);q.rotation_euler=(0,0,pi);light((0,-.8,2.3),(0,1.2,1.1),55,.2,WARM);light((1.,2.7,2.2),(0,1.2,1.3),40,.3,COOL)
    def u(p,t): f=.35 if int(t*9)%7==3 else 1;[setattr(l.data,'energy',28*f) for l in L];c.pose(la=(.35,.35),ra=(.35,.35),le=.4,re=.4,head=(.05,0,.15*sin(t*2)));c.live(t);camh(mix((0,-6.2,1.0),(0,-3.6,1.25),ease(p)),(0,1.2,1.12),29,t,.012)
    return u
# ================================================================ THE STAIRS
def l_light():
    P=cockpit();light((-1.0,-1.6,2.1),(-.3,.1,1.3),32,.12,WARM);light((1.2,-1.5,1.9),(.4,.1,1.3),32,.15,COOL);m=mat('warn',(1,.03,.01),.3,emit=1);b=emp((0,-1.02,1.32));box((0,.0,0),(.62,.10,.22),DST(),b);T=text('BACK STAIRS',(0,-.058,.0),.075,m,b,ext=.004);sph((.0,-.03,.17),(.06,.06,.06),m,b);K=light((0,-1.3,1.6),(0,.1,1.4),0,.15,(1,.05,.02),'POINT')
    def u(p,t):
        on=t>.95 and int((t-.95)*5)%2==0;emis(m,9 if on else .15);K.data.energy=26 if on else 0
        for i,c in enumerate(P): s=1 if i==0 else -1;w=ease((t-1.15-.12*i)*5);sit(c);c.pose(la=(1.0,.05),ra=(1.0,.05),le=.35,re=.35,head=(.14*w,0,s*.30*w),look=(.35*s*w,-.7*w),browz=.06*w,brow=.45*w);c.live(t+i);c.wide(1+.2*w);c.mouth('open' if w>.6 and i else 'flat')
        z=ease((t-.75)/.5);camh(mix((-.9,-2.75,1.55),(.0,-2.55,1.62),z),mix((-.35,.1,1.45),(0,.0,1.45),z),mix(30,27,z),t,.012)
    return u
def l_stairs():
    sky(True);e,h=plane(2.4,0);e.location=(0,0,3.2);e.rotation_euler=(0,0,pi/2+.35);e.scale=(3.2,)*3;lib.bpy.context.view_layer.update();s0=h.matrix_world@Vector((0,.9,.0));R=rain(80,-7,-3,8,8,9,-3,k=.7);light((-14,-8,7),(-7,-2,2),1700,.6,MOON);light((-12,-7,-1),(-7,-2,2),420,.5,(.6,.7,1));g=light((0,3.5,-.55),(0,4.3,-1.5),0,.12,WARM,'POINT');g.parent=e
    def u(p,t): R(t,3.,0,16);q=ease((t-.12)/.75);q+=.05*sin((t-.87)*22)*math.exp(-max(0,t-.87)*5)*(t>.87);h.rotation_euler.x=-.62*q;g.data.energy=60*q;camh((s0.x-6.0+1.2*p,s0.y-4.6+.6*p,s0.z-2.0+.7*p),(s0.x+.5,s0.y+.2,s0.z+.35),25,t,.04)
    return u
def m_out():
    sky(False);stairwell();R=rain(110,0,3.4,4.5,6,8,-4,k=.6);light((0,-1.6,2.2),(0,1,.2),45,.2,WARM);K=light((-3,14,6),(0,2,0),0,.6,(.75,.85,1));q=random.Random(8);m=mat('ncl2',(.07,.09,.15),1);[sph((q.uniform(-9,9),q.uniform(7,16),q.uniform(-7,-4.5)),(2.6,1.8,1.1),m,seg=18) for _ in range(18)];z=[(1.2,20,8),(.7,20,5.8),(1.6,20,4.3),(.9,20,2.4),(1.5,20,.6),(1.0,20,-1.6)];b=tube(z,.05,mat('blt',(.8,.9,1),.3,emit=22));B=light((1,17,3),(0,3,0),0,.6,(.7,.82,1),'POINT')
    def u(p,t): R(t,2.8,-2.5,15);on=1.0<t<1.09 or 1.17<t<1.36 or 2.2<t<2.26;b.hide_render=not on;K.data.energy=2600 if on else 60;B.data.energy=2600 if on else 0;camh(mix((.10,-1.9,1.65),(.0,-.35,1.45),ease(p)),mix((0,3,.35),(0,3,-1.0),ease(p)),mix(23,21,p),t,.05,roll=.05*sin(t*2.3))
    return u
def n_tie():
    W_((.02,.025,.04),.5);cabin(3,.4,.5);c=cooper((0,-.7,0),0,'flat');tt=c.tie;light((-.8,-2.8,2.0),(0,-.7,1.4),75,.10,WARM);light((1.3,-2.0,1.9),(0,-.7,1.3),50,.12,MOON)
    def u(p,t): q=ease((t-.18)/.28);c.pose(ra=(1.55-.3*q,-.45+.7*q),re=1.45-.7*q,la=(.2,.15),head=(.04,.08*q,-.10*q));c.live(t);tt.location=(.34*q,-.20*q,-.02*q);tt.rotation_euler=(0,.5*q+.2*sin(t*8)*q,.0);c.mouth('smirk' if t>.45 else 'flat');camh(mix((-.35,-2.5,1.35),(-.12,-1.95,1.42),ease(p)),(.04,-.7,1.30),29,t,.012,2.8,focus=(0,-1.0,1.3))
    return u
def n_jump():
    sky(True);e,h=plane(3.2,-.62);e.location=(0,0,3.2);e.rotation_euler=(0,0,pi/2+.35);c=cooper((0,0,0),0,'flat',scale=.52);moneybag((0,-.36,.52),c.body,.62);R=rain(90,0,-2,9,9,10,-6,k=.7);light((-7,-10,7),(-7,2,1),2200,.6,MOON);light((-12,-4,-1),(-9,3,1),500,.5,(.6,.7,1));lib.bpy.context.view_layer.update();s0=h.matrix_world@Vector((0,1.35,.08));g=light(tuple(s0+Vector((0,0,.9))),tuple(s0),110,.1,WARM,'POINT')
    def u(p,t):
        R(t,-3.,0,16);q=max(0,t-.45);c.root.location=s0+Vector((-1.1*q-.12*ease(t/.43),-.5*q,-.02-3.6*q*q-1.0*q));c.root.rotation_euler=(-.6*q,1.6*q,-pi/2+.3-.9*q);c.pose(la=(.5+.6*min(1,q*4),.4+.9*min(1,q*4)),ra=(.5+.6*min(1,q*4),.4+.9*min(1,q*4)),le=.2,re=.2,lean=.25*ease(t/.43));c.idle(1.);z=min(1,q/.8);camh((s0.x-1.2,s0.y-4.4,s0.z+.3),(s0.x-.3-.6*z,s0.y,s0.z+.5-1.6*z),25,t,.05,roll=.12*z)
    return u
# ================================================================ THE SEARCH
def o_reno():
    tarmac();e,h=plane(1.6,-.72);e.location=(.6,7.5,1.95);e.rotation_euler.z=-2.35;C=[]
    for i,(x,y,rz) in enumerate(((-2.1,1.6,.5),(1.9,1.0,-.6))):
        q=emp((x,y,0),None,(0,0,rz));b=mat('pcar',(.02,.05,.14),.3);box((0,0,.42),(.95,2.1,.42),b,q,bev=.12);box((0,.1,.76),(.82,1.05,.38),mat('pcg',(.02,.03,.05),.1),q,bev=.12);[cyl((sx*.48,sy,.24),.23,.14,BLK(),q,(0,pi/2,0)) for sx in(-1,1) for sy in(-.65,.65)];l=mat('pl%d'%i,(1,.05,.03),.3,emit=5);cyl((0,.1,1.01),.12,.14,l,q);[sph((sx*.3,-1.05,.45),.09,mat('hl',(1,.9,.7),.3,emit=9),q) for sx in(-1,1)];P=light((x,y+.1,1.5),(0,3,1),0,.2,(1,.06,.04),'POINT');C.append((l,P))
    light((-4,-3,5),(0,5,1.5),700,.6,MOON);light((3,-2,3),(0,4,1.5),260,.4,WARM);A=[agent((-.45,-.2,0),pi),agent((.55,.3,0),pi)]
    def u(p,t):
        for i,(l,P) in enumerate(C): on=int(t*6+i)%2==0;emis(l,14 if on else .3);P.data.energy=160 if on else 0
        for i,a in enumerate(A): y=a.loc[1]+t*1.3;a.root.location.y=y;a.walk(t+i*.3,2.2,.6,lean=.15);a.root.location.y=y
        camh(mix((-1.5,-4.4,.6),(.2,-4.6,1.35),ease(p)),(.15,4,1.55),27,t,.022)
    return u
def o_fbi():
    W_((.012,.018,.035),.5);cabin(5,1.0,.10);A=[agent((-.12,-1.6,0),.0),agent((.10,.6,0),0)];T=[]
    for a in A: torch_(a.elb[1]);T.append((light((0,0,1),(0,-3,1),260,.04,(1,.92,.72),'SPOT',.6),beam((0,0,0),(0,3,0),.55,(1,.92,.72),.4,.04)))
    light((-1.1,-3.4,2.1),(0,-1.5,1.4),45,.12,WARM);light((1.2,-2.8,2.0),(0,-1.4,1.4),40,.15,COOL)
    def u(p,t):
        for i,(a,(L,B)) in enumerate(zip(A,T)):
            s=sin(t*3.4+i*2.2);a.pose(ra=(1.25,-.15+.25*s),re=.15,la=(.3,.2),le=.5,head=(.10,0,.75*s),look=(.5*s,-.3),brow=-.2);a.live(t);lib.bpy.context.view_layer.update();o=a.elb[1].matrix_world@Vector((0,-.02,-.62));tg=o+Vector((1.6*s,-1.5,-.75));L.location=o;aim(L,tg);B.location=o;aim(B,tg)
        camh(mix((.75,-4.3,1.9),(-.25,-4.0,1.35),ease(p)),(0,-1.3,1.25),27,t,.014)
    return u
def o_tie():
    W_((.012,.018,.035),.5);cabin(2,.0,.12,False,((1,-1),));tt=emp((-.86,-.08,.565),None,(pi/2-.05,0,.55));cap((0,0,-.22),(0,0,.12),.030,BLK(),tt);sph((0,0,.16),(.05,.03,.04),BLK(),tt);box((0,.030,-.05),(.09,.012,.018),G(),tt,bev=.003);L=light((.9,-2.0,2.0),(-.9,0,.55),0,.05,(1,.92,.72),'SPOT',.36);B=beam((1.0,-1.6,2.2),(-.85,-.05,.6),.28,(1,.92,.72),.4,.03);light((.5,-1.7,1.5),(-.9,0,.6),34,.2,COOL);a=agent((.55,.55,0),.75)
    def u(p,t): q=ease((t-1.15)/.4);L.data.energy=420;aim(L,mix((.6,-1.4,.5),(-.86,-.06,.56),q));aim(B,mix((.6,-1.4,.5),(-.86,-.06,.56),q));w=ease((t-1.5)*4);a.pose(head=(.30,0,-.05),look=(-.3,-.5),browz=.05*w,brow=.4*w,la=(.2,.2),ra=(.2,.2));a.live(t);camh(mix((.35,-2.0,1.75),(-.55,-1.10,1.22),ease(p)),mix((-.35,.1,.95),(-.84,.0,.60),ease(p)),27,t,.01)
    return u
# ================================================================ THE TWIST
def tbl():
    W_((.03,.035,.05),.5);box((0,3,2.2),(9,.1,6),mat('labw',(.08,.14,.17),.85));box((0,.2,.78),(3.4,1.6,.09),STEEL());floor((.05,.06,.07),.3)
def p_chute():
    C=[];tbl();P=[(-.72,.35),(0,.45),(.72,.35)];C=[chute((x,y,.83),None,.72) for x,y in P];tg=emp((0,.0,.0),C[1]);box((0,-.20,.24),(.44,.012,.20),mat('tagr',(.75,.05,.03),.6),tg,bev=.004);o=text('TRAINING',(0,-.21,.275),.072,WHT(),tg,ext=.003);o2=text('ONLY',(0,-.21,.205),.072,WHT(),tg,ext=.003);light((-1.5,-1.6,2.6),(0,.3,1.0),115,.12,WARM);light((2.0,1.4,2.6),(0,.3,1.1),100,.2,COOL)
    def u(p,t): z=ease((t-1.9)/.5);k=ease((t-2.45)*6);tg.scale=(1,1,max(.001,k));C[1].location=(0,mix(.45,.10,z),.83+.10*z);C[1].rotation_euler.z=.12*sin(t*2.4)*(1-z);camh(mix(mix((-1.0,-2.0,1.6),(.45,-2.1,1.45),min(1,t/1.9)),(.05,-1.25,1.22),z),mix((0,.3,1.02),(0,.10,1.08),z),mix(25,28,z),t,.01)
    return u
def p_shut():
    W_((.03,.03,.04),.5);m=CANV();a=box((0,-.0,-.32),(2.6,.20,.60),m,None,bev=.09);b=box((0,.0,.32),(2.6,.20,.60),m,None,bev=.09);[tube([(x-.05,-.10,.10),(x-.02,-.135,.05),(x+.02,-.135,-.05),(x+.05,-.10,-.10)],.013,mat('thr',(.85,.12,.06),.6)) for x in [-.9+.15*i for i in range(13)]];H=[emp() for _ in(0,1)];[setattr(h,'scale',(.7,)*3) for h in H];[arm_(h,(1.0*s,-.45,.55*s)) for h,s in zip(H,(1,-1))];light((-.8,-1.4,1.2),(0,0,0),42,.06,WARM);light((1.,-1.,1.),(0,0,0),26,.1,COOL)
    def u(p,t): s=.5+.5*sin(t*13);d=.018*s;b.location.z=.32+d;a.location.z=-.32-d;H[0].location=(-.34,-.20,.24+d);H[1].location=(.34,-.20,-.24-d);camh(mix((-.35,-1.45,.35),(.05,-1.05,.05),ease(p)),(0,0,0),27,t,.008+.006*s,2.6,focus=(0,-.12,0))
    return u
def p_know():
    sky(False,True,(.014,.022,.055));c=cooper((0,0,0),0,'flat');mb=moneybag((-.0,.30,.5),c.body,.62);R=rain(80,0,1,5,5,8,-4);rr=tor((0,0,0),.05,.014,RED());light((-1.2,-1.8,1.6),(0,0,.4),75,.15,(.7,.82,1));light((1.4,-.8,-.8),(0,0,.2),45,.2,WARM);c.root.rotation_euler=(-.5,0,0)
    def u(p,t):
        R(-t,.5,0,16);q=.5+.5*sin(t*19);c.root.location=(.05*sin(t*7),0,-.95+.05*sin(t*9));c.root.rotation_euler=(-.45,.10*sin(t*4),.15*sin(t*3));w=ease((t-.45)*5);c.pose(ra=(1.35,-.55),re=1.35+.3*q,la=(1.2,1.0),le=.4,head=(.18,0,.05),look=(.2,-.5),browz=.07*w,brow=.5*w);[setattr(l.rotation_euler,'x',.5*d+.2*sin(t*13+d)) for l,d in zip(c.leg,(-1,1))];c.idle(1.);c.wide(1+.25*w);c.gl.location=(0,-.05*w,.21*w);c.gl.rotation_euler=(-.35*w,0,0);c.mouth('open' if w>.5 else 'flat');lib.bpy.context.view_layer.update();rr.location=c.elb[1].matrix_world@Vector((0,-.10,-.32));camh(mix((.3,-2.5,.10),(.05,-1.9,.30),ease(p)),(0,0,.42),27,t,.05,roll=.15*sin(t*2.6))
    return u
def q_boy():
    W_((.45,.55,.70),1.0,(1.0,.72,.45));s=Sea(0,15,40,24,90,.05,(.05,.12,.16));box((0,-1.2,-.12),(16,8,.3),mat('sand',(.52,.40,.25),.95,noise=9));clouds(38,9,7,(.95,.85,.80));q=random.Random(3);[cyl((q.uniform(-18,18),30,1.2),q.uniform(.9,1.5),q.uniform(3,5),mat('fir2',(.05,.13,.07),.95),None,v=14,r2=.05) for _ in range(24)];b=Char((0,.2,-.02),0,'plain','smirk',.72,suit=mat('bsh',(.75,.10,.05),.7));hair(b.head,mat('bh',(.45,.25,.08),.5),1);box((0,.35,.055),(.9,.6,.03),mat('hole',(.24,.17,.09),.98),None,bev=.01);T=text('1980',(0,6,3.0),.85,mat('ttl2',(1,.95,.85),.4,emit=1.2),ext=.05);light((3,-3,5),(0,0,.5),330,.4,(1,.85,.62));light((-3,-2,3),(0,0,.5),90,.4,COOL);r=random.Random(5);D=[(sph((0,0,-9),r.uniform(.02,.045),mat('sand'),seg=8),r.random(),r.uniform(-1,1)) for _ in range(16)];b.root.rotation_euler.z=.0
    def u(p,t):
        s.set(t);k=ease((t-.25)*6);T.scale=(max(.001,k),)*3;f=ease((t-2.6)*5);y=sin(t*10)*(1-f);b.pose(la=(.95+.35*y,-.05),ra=(.95-.35*y,-.05),le=.35,re=.35,lean=.35-.10*f,head=(.22-.1*f,0,.08*y),look=(0,-.6),browz=.07*f,brow=.2*f);[setattr(l.rotation_euler,'x',-1.0) for l in b.leg];b.root.location.z=-.20;b.live(t);b.wide(1+.25*f);b.mouth('open' if f>.5 else 'smirk')
        for o,a,x in D: g=(t*1.7+a)%1;o.location=(x*.5*(.4+g),.0-.2*g,.10+1.2*g*(1-g)*1.0) if t<2.6 else (0,0,-9)
        camh(mix((1.5,-3.6,.95),(.1,-2.3,.95),ease(p)),mix((0,.8,.95),(0,.2,.62),ease(p)),27,t,.014)
    return u
def q_cash():
    W_((.35,.42,.55),.8,(1.0,.72,.45));box((0,0,-.1),(8,8,.2),mat('sand',(.52,.40,.25),.95,noise=9));r=random.Random(7);S_=[];m=mat('rot',(.24,.29,.17),.95,noise=16)
    for i,(x,y,a) in enumerate(((-.14,.02,.15),(.18,.08,-.2),(.02,-.15,.05))): e=emp((x,y,.05),None,(.06,-.08,a));[box((r.uniform(-.012,.012),r.uniform(-.01,.01),.010*j),(.40-.02*r.random(),.17-.02*r.random(),.008),m,e,bev=0) for j in range(7)];box((0,0,.03),(.03,.175,.085),mat('rub',(.35,.12,.05),.7),e,bev=0);S_.append(e)
    [sph((r.uniform(-.6,.6),r.uniform(-.5,.5),0),r.uniform(.02,.07),mat('sand'),seg=12) for _ in range(40)];H=[emp() for _ in(0,1)];[arm_(h,(.5*s,-.8,.25),mat('bsh',(.75,.10,.05),.7),.075) for h,s in zip(H,(-1,1))];T=text('$5,800',(0,.62,.42),.30,mat('ttl',(1,.80,.35),.4,emit=1.6),rot=(1.0,0,0),ext=.02);light((1.4,-1.0,2.0),(0,0,0),62,.10,(1,.82,.55));light((-1.5,-.5,1.5),(0,0,0),26,.3,COOL)
    def u(p,t): q=ease(t/.6);[(setattr(e.location,'z',-.10+.17*ease((t-.10*i)/.45))) for i,e in enumerate(S_)];[setattr(h,'location',(s*(.62-.18*q),-.16,.12+.05*sin(t*5+s))) for h,s in zip(H,(-1,1))];k=ease((t-.65)*6);T.scale=(max(.001,k*(1+.15*max(0,1-abs((t-.85)*6)))),)*3;camh(mix((.35,-1.25,1.35),(.0,-1.15,1.05),ease(p)),(0,.12,.14),27,t,.01)
    return u
def bill(loc,p=None,old=False,rz=0):
    e=emp(loc,p,(0,0,rz));m=mat('rot2',(.30,.32,.20),.95,noise=9) if old else mat('billb',(.52,.60,.44),.8,noise=6);d=mat('bdk',(.07,.14,.07),.8);box((0,0,0),(1.10,.48,.008),m,e,bev=0);[box((0,s*.21,.006),(1.02,.012,.002),d,e,bev=0) for s in(-1,1)];[box((s*.50,0,.006),(.012,.43,.002),d,e,bev=0) for s in(-1,1)];cyl((0,0,.006),.15,.003,d,e);sph((0,0,.008),(.09,.115,.003),m,e);[text('20',(s*.40,.13,.008),.12,d,e,rot=(0,0,0),ext=.001) for s in(-1,1)];q=[box((s*.33-.12+.035*i,-.12,.008),(.018,.045,.002),mat('srl',(.03,.22,.08),.6),e,bev=0) for s in(-1,1) for i in range(8)];return e
def r_match():
    tbl();a=bill((-.0,.30,.832),None,False,.03);b=bill((.0,-.30,.832),None,True,-.02);[sph((x,y,.838),(.06,.05,.008),mat('hole2',(.16,.14,.08),.95),b) if 0 else None for x,y in((.5,.2),)];L=emp((0,0,1.12));tor((0,0,0),.20,.022,G(),L);cap((.17,-.12,0),(.42,-.32,.05),.028,WOOD(),L);h=emp((.44,-.34,.06),L);arm_(h,(.25,-.8,.45),mat('gsuit',(.045,.05,.065),.7));fr=[tor((x,y,.845),.17,.010,mat('okg',(.1,.9,.3),.4,emit=2.),None) for x,y in((-.33,.175),(-.33,-.425))];[setattr(o,'scale',(1.35,.55,1)) for o in fr];T=text('MATCH!',(0,.98,1.12),.36,mat('okt',(.15,.95,.35),.4,emit=1.6),rot=(1.0,0,0),ext=.02);light((-1.2,-1.1,2.4),(0,0,.85),75,.08,WARM);light((1.4,1.0,2.2),(0,0,.85),55,.2,COOL)
    def u(p,t): y=mix(.10,-.48,ease((t-.15)/.6));L.location=(-.20,y,1.02);[setattr(o,'hide_render',t<x) for o,x in zip(fr,(.80,1.0))];k=ease((t-1.02)*6);T.scale=(max(.001,k*(1+.2*max(0,1-abs((t-1.2)*6)))),)*3;camh(mix((-.45,-1.35,2.0),(.0,-1.25,2.15),ease(p)),mix((-.15,.0,.86),(0,.20,.90),ease(p)),28,t,.008)
    return u
def r_rest():
    sky(True);forest(40,5,3,15);A=[agent((x,y,0),pi+rz) for x,y,rz in((-.8,.6,.2),(.7,1.5,-.2))];T=[]
    for a in A: torch_(a.elb[0]);T.append((light((0,0,1),(0,3,1),900,.05,(1,.92,.72),'SPOT',.5),beam((0,0,0),(0,3,0),.9,(1,.92,.72),.4,.04)))
    fogm=mat('fgm',(.30,.36,.50),1,alpha=.10);[sph((q*2.4-3,5+q,.35),(2.6,1.1,.45),fogm,seg=20) for q in range(4)];light((-5,-2,8),(0,4,1),900,.7,MOON);light((2.,-3,2.6),(0,.6,1.2),190,.3,COOL)
    def u(p,t):
        for i,(a,(L,B)) in enumerate(zip(A,T)):
            s=sin(t*2.4+i*2.6);y=a.loc[1]+t*.7;a.walk(t+i*.4,1.4,.35,la=(1.35,.05+.2*s),le=.1,head=(0,0,.45*s));a.root.location.y=y;lib.bpy.context.view_layer.update();o=a.elb[0].matrix_world@Vector((0,-.02,-.62));tg=o+Vector((1.8*s,5,-.3));L.location=o;aim(L,tg);B.location=o;aim(B,tg)
        camh(mix((.4,-3.6,.7),(-.1,-3.2,1.6),ease(p)),(0,3,1.7),25,t,.018)
    return u
def s_2016():
    desk();a=agent((0,1.0,0),0);bx=emp((0,.05,.83));m=mat('card',(.45,.30,.16),.9,noise=6);box((0,0,.22),(.90,.55,.44),m,bx,bev=.01);ld=emp((0,0,.45),bx);box((0,0,.03),(.94,.59,.08),mat('card2',(.52,.36,.20),.9,noise=6),ld,bev=.01);text('COOPER',(0,-.285,.26),.15,BLK(),bx,ext=.003).visible_shadow=False;text('UNSOLVED',(0,-.285,.11),.10,RED(),bx,ext=.003).visible_shadow=False;T=text('2016',(0,2.4,2.62),.55,mat('ttl',(1,.86,.60),.4,emit=1.6),ext=.03);K=light((-1.5,-1.6,2.6),(0,.8,1.4),130,.15,WARM);C=light((2.0,1.9,2.8),(0,1,1.5),130,.3,COOL)
    def u(p,t): q=ease((t-1.0)/.42);ld.location=(0,0,.45+.20*(1-q));off=t>3.05;K.data.energy=0 if off else 130;C.data.energy=60 if off else 130;k=ease((t-.12)*6);T.scale=(max(.001,k),)*3;a.pose(la=(1.0+.10*(1-q),.15),ra=(1.0+.10*(1-q),.15),le=.55+.45*(1-q),re=.55+.45*(1-q),head=(.22-.1*ease((t-1.8)*3),0,.22*sin(t*4)*(t>1.9)),look=(0,-.5),brow=.35,lid=.25);a.live(t);a.mouth('sad');camh(mix((.8,-2.7,1.95),(.0,-2.35,1.95),ease(p)),(0,.6,1.52),27,t,.012+.02*math.exp(-abs(t-1.42)*12))
    return u
# ================================================================ THE QUESTION
def t_dead():
    sky(True);forest(34,11,5,15);b=mat('bark',(.06,.035,.02),.95,noise=8);cyl((-1.35,2.6,3),.22,6,b,None,v=14);cap((-1.35,2.6,3.0),(1.3,2.5,3.35),.09,b);c=canopy(None,1.35);c.location=(.15,2.4,3.0);c.rotation_euler=(.45,.35,0);g=emp((.25,.35,.09),None,(.15,.1,.5));m=mat('lens',(.006,.006,.008),.06);[sph((.13*d,0,0),(.118,.022,.09),m,g) for d in(-1,1)];[tube([(.24*d,.02,.03),(.27*d,.35,.02)],.012,m,g) for d in(-1,1)];cap((-.03,-.01,.02),(.03,-.01,.02),.013,m,g);light((-4,-1,7),(0,2,2),650,.5,MOON);light((1.8,-1.6,1.4),(.2,.4,.2),40,.2,(.7,.82,1));fogm=mat('fgm',(.30,.36,.50),1,alpha=.10);[sph((q*2.4-3,5+q,.35),(2.6,1.1,.45),fogm,seg=20) for q in range(4)]
    def u(p,t): c.rotation_euler=(.45+.05*sin(t*3),.35+.06*sin(t*2.4),0);camh(mix((-.4,-2.2,.35),(.25,-2.9,1.1),ease(p)),mix((.2,.6,.45),(.1,2.0,1.75),ease(p)),25,t,.012)
    return u
def t_rich():
    W_((.55,.30,.32),1.05,(1.0,.45,.15));s=Sea(0,15,44,26,100,.06,(.06,.10,.16));sph((1.6,40,4.2),2.4,mat('sun',(1,.62,.22),.9,emit=5));clouds(38,9,7,(.95,.50,.35));box((0,-1.2,-.12),(16,8,.3),mat('sand',(.52,.40,.25),.95,noise=9));c=cooper((0,.0,-.10),.35,'grin',True,False);w=WOOD();f=mat('cloth',(.10,.45,.50),.8);box((0,.12,.38),(.62,.75,.05),f,None,bev=.02);box((.08,.42,.80),(.62,.05,.95),f,None,bev=.02,rot=(-.35,0,0));[cap((x,-.25,0),(x,.35,.42),.025,w) for x in(-.32,.32)];b=moneybag((-.70,-.05,.03),None,.85);[stack((-.62+.1*i,-.45-.05*i,.03),None,.5*i) for i in range(3)];gl=emp();cyl((0,0,.08),.055,.16,mat('glas',(.85,.92,1),.05,alpha=.22),gl);cyl((0,0,.06),.048,.10,mat('jui',(1,.35,.05),.1,emit=.3),gl);um=cyl((.03,0,.22),.10,.05,RED(),gl,r2=.005);cyl((1.75,3.0,1.6),.10,3.4,mat('palm',(.20,.11,.05),.9,noise=9),None,(0,-.12,0),r2=.07);[tube([(1.55,3.0,3.3),(1.55+.7*cos(a),3+.7*sin(a),3.55),(1.55+1.35*cos(a),3+1.35*sin(a),2.9)],.07,mat('leaf',(.04,.16,.05),.8)) for a in [i*pi/3.5 for i in range(7)]];light((3,5,4),(0,0,.9),900,.4,(1,.62,.32));light((-1.8,-2.8,2.2),(0,0,.9),90,.3,(1,.8,.6))
    def u(p,t): s.set(t);sit(c);q=ease((t-.35)*2.4);c.pose(ra=(1.0+.55*q,.1),re=.9,la=(.5,.35),le=.5,head=(-.06,.10*sin(t*4),.05*sin(t*3)),lean=-.18);c.live(t);lib.bpy.context.view_layer.update();gl.location=c.elb[1].matrix_world@Vector((0,-.06,-.38));camh(mix((-1.2,-3.3,.75),(-.1,-2.8,1.05),ease(p)),(0,.2,.98),27,t,.012)
    return u
def u_end():
    W_((.02,.025,.04),.5);cabin(3,.4,.5);c=cooper((0,-.7,0),0,'smirk');A=light((-.8,-2.8,2.0),(0,-.7,1.5),75,.10,WARM);B=light((1.3,-2.0,1.9),(0,-.7,1.4),50,.12,MOON);L=[o for o in lib.S.objects if o.type=='LIGHT'];E0=[o.data.energy for o in L]
    def u(p,t):
        k=0 if t>2.32 else 1;[setattr(o.data,'energy',e*k) for o,e in zip(L,E0)];emis(mat('cl'),1.1*k);sp=.28<t<.68 or .72<t<.90 or .93<t<1.40;q=ease((t-.05)*3);w=1.72<t<1.96;c.pose(ra=(.3,.12),la=(.3,.12),head=(.06*q,.05*sin(t*4),.08*sin(t*2)),look=(0,.05),brow=.18,browz=.03*q);c.live(t);c.gl.location=(0,-.035*q,-.115*q);c.gl.rotation_euler=(.12*q,0,0);c.lids[1].rotation_euler.x=1.35 if w else -1.0;c.mouth('open' if sp and sin(t*24)>-.35 else 'smirk');camh(mix((.25,-2.35,1.55),(.05,-1.75,1.60),ease(p)),(0,-.9,1.53),28,t,.01,2.8,focus=(0,-1.05,1.6))
    return u
# ================================================================ GAGS
def b_rew():
    """the fall, backwards"""
    v=a_fall()
    def u(p,t): v(1-p,max(0,1.5*(1-p)))
    return u
def c_main():
    """main character walk"""
    W_((.05,.035,.05),.5);cabin(5,1.6,.8);c=cooper((0,.8,0),0,'smirk');light((0,2.9,1.6),(0,0,1.3),260,.3,(1,.65,.30));light((-1.0,-2.6,2.0),(0,-.4,1.4),75,.12,WARM);light((1.1,-2.4,1.6),(0,-.4,1.3),45,.12,(1,.3,.6));bg=[person('crowd' if d<0 else 'lady',(d*1.12,y,-.06),0,'open',seed=s) for d,y,s in((-1,.48,3),(1,.48,6),(-1,-.64,9),(1,-.64,2))];m=mat('spk',(1,.95,.7),.3,emit=8);SP=[box((0,0,0),(.012,.012,l),m,None,bev=0,rot=(0,a,0)) for l,a in((.26,0),(.26,pi/2),(.14,.78),(.14,-.78))]
    def u(p,t):
        y=.9-t*.62;c.loc=(0,y,0);c.walk(t*.62,1.5,.42,head=(-.08,.05*sin(t*3),.1*sin(t*2.6)),la=(.3*sin(t*6),.25),ra=(.3*sin(t*6+3),.25));c.root.location.y=y
        for i,b in enumerate(bg): sit(b);a=math.atan2(-b.root.location.x,-(y-b.root.location.y)+1e-3);b.pose(head=(0,0,max(-1.1,min(1.1,(1 if b.root.location.x<0 else -1)*(.9 if y>b.root.location.y-.5 else .4)))),browz=.05,brow=.3);b.live(t+i);b.wide(1.15)
        k=max(0,1-abs(t-1.75)*4);[(setattr(o,'location',(.15,y-.50,1.70)),setattr(o,'scale',(max(.001,k),)*3)) for o in SP];camh(mix((.25,-2.9,.55),(-.15,-2.6,.85),ease(p)),(0,y,1.28),27,t,.012)
    return u
def d_awk():
    """dead silence: he stares into the camera, the sunglasses slide down on their own"""
    W_((.03,.035,.05),.5);cabin(3,0,skip=((1,-1),(2,-1)));c=cooper((-1.12,-.10,-.06),0,'flat');sit(c);light((-.5,-2.2,2.0),(-1.1,0,1.3),70,.12,WARM);light((-1.7,-1.6,1.7),(-1.1,0,1.2),18,.12,COOL)
    def u(p,t): q=ease((t-.42)/.35);sit(c);c.pose(la=(.6,.05),ra=(.6,.05),le=.8,re=.8,head=(0,0,.12),lid=.30,look=(0,0));c.idle(1. if not .86<t<.96 else 0);c.gl.location=(0,-.035*q,-.12*q);c.gl.rotation_euler=(.13*q,0,0);camh(mix((-.85,-1.95,1.38),(-.95,-1.62,1.40),p),(-1.12,0,1.36),28,0,0)
    return u
def h_gen():
    """taps his temple"""
    W_((.03,.02,.06),.5);box((0,2.4,1.5),(8,.1,5),mat('gbk2',(.10,.05,.20),.9));c=cooper((0,0,0),0,'smirk');m=mat('idea',(1,.80,.25),.3,emit=5);b=emp((.52,.0,2.05));sph((0,0,0),(.13,.13,.15),m,b);cyl((0,0,-.17),.065,.10,STEEL(),b);K=light((.52,-.4,2.05),(0,0,1.5),0,.1,(1,.8,.4),'POINT');RY=[box((.24*cos(a),0,.24*sin(a)),(.10,.02,.025),m,b,bev=0,rot=(0,-a,0)) for a in [i*pi/4 for i in range(8)]];light((-1.1,-2.0,2.2),(0,0,1.4),85,.12,WARM);light((1.4,-1.4,1.4),(0,0,1.4),45,.15,(.6,.3,1))
    def u(p,t): on=t>.34;b.scale=(ease((t-.05)*7)*(1+.10*sin(t*20)*on) or .001,)*3;[setattr(o,'hide_render',not on) for o in RY];emis(m,7 if on else .3);K.data.energy=24 if on else 0;c.pose(la=(.3,.12),ra=(2.05,-.18+.05*sin(t*24)),re=1.75,head=(0,-.10,-.12),brow=.25);c.live(t);c.gl.location=(0,0,.004*sin(t*24));camh(mix((-.3,-2.4,1.45),(.05,-1.95,1.60),ease(p)),(.10,0,1.62),27,t,.01)
    return u
def m_loaf():
    """loafers on icy steel steps"""
    sky(False);R=rain(70,0,.6,3.4,3,4,-1,k=.35);[box((0,.30+i*.34,.0-i*.20),(1.7,.30,.06),STEEL(),None,bev=.012) for i in range(-2,5)];L=[];lo=mat('loaf',(.10,.035,.015),.18);pt=SUIT();sk=mat('sock',(.85,.85,.82),.8)
    for d in(-1,1):
        e=emp((d*.19,.28,.10));sph((0,.10,0),(.13,.27,.085),lo,e);sph((0,.02,.045),(.10,.15,.07),lo,e);box((0,.11,.115),(.17,.05,.02),mat('strapl',(.05,.015,.008),.2),e,bev=.006,rot=(-.35,0,0));sph((0,.16,.115),(.025,.02,.012),G(),e);cyl((0,-.05,.13),.085,.14,sk,e);cyl((0,-.05,.52),.125,.70,pt,e,r2=.15);L.append(e)
    light((-1.2,1.6,1.4),(0,.4,.1),60,.1,(.7,.82,1));light((1.2,-.9,1.3),(0,.3,.2),40,.15,WARM)
    def u(p,t): R(t,1.6,-1,9);[(setattr(e.rotation_euler,'x',.12*max(0,sin(t*15+i*2.5))),setattr(e.location,'x',(i*2-1)*.19+.018*sin(t*27+i)),setattr(e.rotation_euler,'z',.10*sin(t*4+i*2))) for i,e in enumerate(L)];camh(mix((1.0,1.95,.55),(.25,1.75,.42),ease(p)),(0,.30,.20),28,t,.014)
    return u
def r_yard():
    """somebody took the hint"""
    W_((.42,.58,.80),1.0,(.85,.90,.95));box((0,3,-.1),(30,30,.2),mat('lawn',(.09,.24,.04),.95,noise=20));clouds(30,9,5,(.95,.95,.97));w=mat('hous',(.75,.62,.45),.85);box((-2.6,9,1.7),(4.4,3,3.4),w);o=cyl((-2.6,9,4.2),3.4,1.7,mat('roof',(.40,.10,.05),.8),None,(0,0,pi/4),v=4,r2=.1);[box((-3.6+i*2,7.45,1.8),(.8,.08,.9),mat('hwin',(.25,.45,.60),.1),None) for i in(0,1)];[box((-7+i*.42,6.2,.55),(.30,.06,1.1),WHT(),None,bev=.02) for i in range(34)];dm=mat('dirt',(.14,.07,.03),.98,noise=9);r=random.Random(3);[(cyl((x,y,.012),.42,.02,mat('dhole',(.03,.015,.008),1),None),sph((x+.55,y+.1,0),(.36,.30,.24),dm)) for x,y in((-1.5,1.6),(1.45,2.3),(-.4,3.6),(1.2,.45),(-1.55,-.1))];c=person('crowd',(0,.35,-.42),0,'grin',.95,seed=5);cyl((0,.30,.01),.55,.03,mat('dhole'),None);sh=emp();cap((0,0,.55),(0,0,-.35),.022,WOOD(),sh);box((0,0,-.52),(.24,.035,.34),STEEL(),sh,bev=.02);D=[(sph((0,0,-9),r.uniform(.03,.08),dm,seg=8),r.random(),r.uniform(-1,1)) for _ in range(22)];light((3,-4,6),(0,0,.6),420,.3,(1,.93,.80));light((-3,-3,2.5),(0,0,.8),90,.4,COOL)
    def u(p,t):
        y=sin(t*15);c.pose(la=(1.0+.3*y,-.10),ra=(1.0+.3*y,-.10),le=.7,re=.7,lean=.18+.12*y,head=(-.05,0,.15*sin(t*7)),look=(.2*sin(t*6),0),browz=.05);c.idle(1.);c.wide(1.22);sh.location=(.0,-.10,.62+.10*y);sh.rotation_euler=(.55+.25*y,0,.15)
        for o,a,x in D: g=(t*1.9+a)%1;o.location=(x*1.1*g+.2,.0+.5*g,.05+4.6*g*(1-g))
        camh(mix((1.0,-3.6,1.6),(-.1,-3.3,1.25),ease(p)),(0,.6,.85),25,t,.018)
    return u
CUTS=[(0,a_jump,'cut'),(1.95,a_face,'cut'),(3.76,a_fall,'zoom'),(6.34,b_rew,'cut'),(7.36,b_plane,'flash'),(9.40,b_ticket,'whip'),(11.20,c_main,'whip'),(13.86,c_drink,'cut'),(15.0,c_note,'cut'),(16.72,d_purse,'cut'),(19.50,d_awk,'cut'),(20.62,e_lean,'whip'),(23.46,e_bomb,'zoom'),(25.06,f_case,'cut'),(26.02,f_wire,'zoom'),
(27.28,g_money,'whip'),(29.38,g_chutes,'cut'),(30.70,g_why,'zoom'),(32.28,h_host,'whip'),(33.72,h_fbi,'cut'),(35.66,h_gen,'cut'),(36.85,i_money,'flash'),(38.42,i_free,'cut'),(40.02,j_order,'whip'),(41.50,j_low,'cut'),(43.34,k_cock,'whip'),(44.50,k_alone,'cut'),(46.70,l_light,'whip'),(48.50,l_stairs,'zoom'),(50.82,m_out,'cut'),(52.80,m_loaf,'cut'),(54.66,n_tie,'cut'),(55.55,n_jump,'cut'),
(57.0,o_reno,'flash'),(58.44,o_fbi,'whip'),(60.60,o_tie,'cut'),(62.80,p_chute,'whip'),(65.80,p_shut,'zoom'),(67.02,p_know,'cut'),(68.45,q_boy,'flash'),(71.66,q_cash,'zoom'),(74.08,r_match,'whip'),(76.60,r_rest,'cut'),(77.72,r_yard,'cut'),(79.40,s_2016,'whip'),(83.10,t_dead,'black'),(84.58,t_rich,'flash'),(87.36,u_end,'cut')]
END=90.0
