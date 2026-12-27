"""cast, props and sets around aircraft, offices and forests, shared by the episodes"""
import math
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
def cockpit():
    W_((.012,.018,.04),.6);d=mat('cpd',(.045,.05,.055),.6);box((0,-1.05,.80),(2.7,.45,.75),d,None,bev=.06);box((0,-.55,.55),(.42,1.0,.5),d);box((0,1.35,1.4),(3,.1,3),mat('cpw',(.22,.24,.23),.7));box((0,.2,2.55),(3,2.6,.1),d);[box((x*1.42,.1,1.2),(.1,2.8,2.7),mat('cpw'),None,bev=0) for x in(-1,1)];r=random.Random(6);L=[]
    for i in range(24): m=mat('btn%d'%(i%4),[(1,.55,.10),(.1,.8,.3),(.9,.85,.6),(.2,.45,1)][i%4],.4,emit=2.);L.append(cyl((-1.05+.19*(i%12),-.80,.80+.17*(i//12)),.035,.03,m,None,(pi/2,0,0),v=14))
    [cyl((x,-.81,1.10),.10,.03,mat('dial',(.75,.72,.62),.5,emit=.35),None,(pi/2,0,0),v=24) for x in(-.95,-.65,-.35,.35,.65,.95)];P=[pilot((-.62,.15,-.05),0,0),pilot((.62,.15,-.05),0,1)]
    for c in P: sit(c)
    [tor((x,-.42,1.0),.17,.022,BLK(),None,(1.2,0,0)) for x in(-.62,.62)];return P

def bxs(L,m,p=None):
    """many plain blocks (x,y,z centre, w,d,h) in one mesh: far faster than single boxes"""
    V=[];F=[]
    for x,y,z,w,d,h in L: n=len(V);V+=[(x+a*w/2,y+b*d/2,z+c*h/2) for c in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];F+=[tuple(n+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    me=bpy.data.meshes.new('bl');me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new('bl',me);lib.S.collection.objects.link(o);o.parent=p;return o
