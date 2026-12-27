"""Episode 14: the officer who said no, submarine B-59, 27 October 1962. Tense, light jokes only about staying calm."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
from shots import tree
WE=lambda e=1.6:mat('whe%d'%int(e*10),(1,1,1),.4,emit=e);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);OAK=lambda:mat('oak',(.20,.085,.032),.38,noise=3)
# ---------------------------------------------------------------- cast
def soldier(loc,rz=0,mood='flat',k=0):
    col=((.19,.18,.10),(.24,.20,.11),(.15,.18,.12))[k%3];m=mat('sld%d'%(k%3),col,.9,noise=18);c=Char(loc,rz,'plain',mood,1,suit=m);H=c.head;hair(H,mat('soh%d'%(k%3),[(.10,.045,.02),(.34,.19,.06),(.02,.014,.012)][k%3],.5),1);h=mat('helm',(.11,.13,.07),.55);sph((0,.02,.53),(.42,.44,.30),h,H);cyl((0,.02,.50),.44,.03,h,H,bev=.01);cap((-.20,-.17,1.12),(.20,-.21,.70),.022,LEA(),c.body);tor((0,0,.62),.28,.03,LEA(),c.body).scale=(1,.84,1);return c
def judge_(loc,rz=0,k=0,mood='flat'):
    r=mat('robe',(.012,.012,.016),.85);c=Char(loc,rz,'plain',mood,1.02,suit=r);H=c.head;h=mat('jh%d'%(k%4),[(.55,.54,.52),(.30,.28,.26),(.12,.06,.03),(.68,.66,.62)][k%4],.6);hair(H,h,1);skirt(c,r,.38,.14);cap((0,-.225,1.10),(0,-.275,.86),.055,mat('jab',(.85,.85,.82),.8),c.body)
    if k%2==0: [tor((d*.13,-.36,.40),.085,.012,DST(),H,(pi/2,0,0)) for d in(-1,1)];cap((-.05,-.37,.40),(.05,-.37,.40),.010,DST(),H)
    return c
def churchill(loc,rz=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1.05,suit=mat('csu',(.028,.030,.040),.8));H=c.head;sph((0,.10,.36),(.375,.34,.36),SK(),H);[sph((d*.33,.10,.28),(.07,.16,.14),mat('chh',(.70,.68,.64),.7),H) for d in(-1,1)];w=WHT();cap((0,-.215,.84),(0,-.165,1.1),.075,w,c.body);[sph((d*.06,-.215,1.12),(.06,.025,.035),mat('bow',(.05,.07,.22),.6),c.body,seg=14) for d in(-1,1)];cyl((0,.02,.70),.29,.26,mat('hbg',(.02,.02,.025),.6),H,bev=.05);cyl((0,.02,.60),.45,.03,mat('hbg'),H,bev=.01);return c
def officer_(loc,rz,col,band,k=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1.02,suit=mat('of%d'%k,col,.8));H=c.head;hair(H,mat('ofh%d'%k,[(.12,.05,.02),(.05,.03,.02)][k%2],.5),1);m=mat('of%d'%k);cyl((0,.02,.60),.35,.10,mat('ofb%d'%k,band,.6),H,bev=.02);cyl((0,.02,.70),.46,.09,m,H,r2=.41,bev=.03);sph((0,-.31,.555),(.22,.16,.022),BLK(),H);cap((0,-.268,.80),(0,-.222,1.08),.022,BLK(),c.body);[box((d*.285,0,1.14),(.13,.11,.022),G(),c.body) for d in(-1,1)];return c
def civ(loc,rz=0,k=0,mood='flat',old=False):
    col=((.16,.13,.11),(.10,.14,.18),(.22,.17,.12),(.13,.15,.10),(.20,.11,.10))[k%5];m=mat('cv%d'%(k%5),col,.9,noise=20);c=Char(loc,rz,'plain',mood,.98 if k%2 else 1.0,suit=m);H=c.head;h=mat('cvh%d'%(k%4+4*old),[(.62,.60,.57),(.45,.43,.41),(.70,.69,.66),(.35,.33,.31)][k%4] if old else [(.10,.045,.02),(.25,.12,.04),(.03,.02,.015),(.38,.24,.10)][k%4],.6);hair(H,h,-1 if k%2 else 1)
    if k%2: skirt(c,m,.36,.18);sph((0,.10,.30),(.37,.29,.29),h,H)
    else: cap((0,-.215,.84),(0,-.165,1.1),.055,mat('ysh',(.75,.72,.64),.8),c.body)
    return c
# ---------------------------------------------------------------- sets
def chair_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;w=OAK();box((0,0,.62),(.62,.56,.07),w,e,bev=.02);box((0,.27,1.28),(.62,.06,.34),w,e,bev=.02);[box((x,.27,.95),(.05,.05,.66),w,e,bev=.01) for x in(-.27,-.09,.09,.27)];[box((x,y,.31),(.06,.06,.62),w,e,bev=.01) for x in(-.27,.27) for y in(-.24,.24)];return e
def court(lit=1.,wall=True):
    W_((.012,.013,.018),.5);floor((.10,.045,.02),.30)
    if wall: w=mat('pan',(.16,.065,.025),.45,noise=3);box((0,4.6,3.2),(14,.2,7),w,None,bev=0);bxs([(-6+1.5*i,4.46,3.0,.10,.10,6.4) for i in range(9)]+[(0,4.46,z,13,.08,.10) for z in(1.2,4.6)],OAK())
    light((0,-2.,5.),(0,1.5,1),520*lit,.6,(1,.86,.68));light((-3.5,-2,3),(0,1,1),150*lit,.5,(.6,.7,1))
def rail(y=0,w=5.,z=.95): box((0,y,z),(w,.12,.10),OAK(),None,bev=.02);box((0,y,.10),(w,.10,.12),OAK());bxs([(-w/2+.05+(w-.1)*i/16,y,z/2,.06,.06,z) for i in range(17)],OAK())
def paperp(p=None,s=0):
    e=emp((0,0,0),p);box((0,0,0),(.56,.78,.010),PAP(),e,bev=0);bxs([(-.02*(i%3),.28-.075*i,.007,.42-.05*((i+s)%3),.020,.003) for i in range(8)],mat('lin',(.25,.24,.22),.9),e);return e
def bunkroom():
    W_((.008,.009,.012),.4);m=mat('bcon',(.15,.155,.15),.9,noise=4);floor((.07,.07,.07),.6);box((0,4.0,2.),(8,.2,5),m,None,bev=0);[box((d*2.6,1,2.),(.2,7,5),m,None,bev=0) for d in(-1,1)];box((0,1,3.7),(6,7,.2),m,None,bev=0);bxs([(-2.4+.8*i,3.88,1.8,.03,.03,4) for i in range(7)],mat('bcl',(.09,.095,.09),.9))
def torchray(col=(1,.93,.78)): return light((0,0,0),(0,3,1),0,.05,col,'SPOT',.55)
CON=lambda:mat('cnc',(.36,.35,.33),.9,noise=6);STN=lambda:mat('stn',(.62,.58,.50),.8,noise=5)
def pops(t,x,f=7): return ease((t-x)*f) or .001
def desk_():
    W_((.008,.009,.013),.4);box((0,.4,-.05),(5,4,.1),OAK(),None,bev=0);light((-.9,.5,2.4),(0,.1,0),95,.12,(1,.82,.55),'SPOT',1.1);light((1.6,-1.8,1.6),(0,0,0),22,.4,(.5,.65,1))
def gate(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=STN();bxs([(0,0,2.62,6.2,1.1,.5),(0,0,3.05,5.8,1.,.4),(0,0,3.45,2.6,.9,.45),(0,0,.06,6.4,1.3,.12)]+[(-2.7+1.08*i,0,1.25,.34,.9,2.4) for i in range(6)],m,e);bz=mat('brz',(.14,.36,.28),.5,.4);[(sph((-.55+.37*i,-.1,4.0),(.12,.24,.18),bz,e,seg=12),cap((-.55+.37*i,-.28,4.08),(-.55+.37*i,-.40,4.32),.06,bz,e)) for i in range(4)];cap((0,.2,3.9),(0,.2,4.6),.10,bz,e);return e
def domeb(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('dmw',(.66,.64,.60),.7);g=mat('dmg',(.26,.42,.37),.5);box((0,0,.55),(3.2,3.2,1.1),m,e,bev=.02);cyl((0,0,1.2),1.45,.30,m,e,v=48);o=sph((0,0,1.30),(1.38,1.38,1.25),g,e,seg=48);cyl((0,0,2.62),.20,.24,m,e,v=20);bxs([(-1.4+.2*i,-1.64,.55,.07,.08,1.0) for i in range(15)],m,e);return e
def kid(loc,rz=0,k=0,mood='flat',scale=.74): c=civ(loc,rz,k*2,mood);c.root.scale=(scale,)*3;return c
def teen(loc,rz=0,k=0,mood='flat'):
    m=mat('hd%d'%k,[(.10,.32,.62),(.75,.22,.12),(.16,.45,.26)][k%3],.85,noise=18);c=Char(loc,rz,'plain',mood,.95,suit=m);H=c.head;h=mat('th%d'%k,[(.10,.045,.02),(.03,.02,.015),(.45,.25,.08)][k%3],.6);hair(H,h,1 if k!=1 else -1);tor((0,.05,1.16),.20,.07,m,c.body);tor((0,0,.62),.28,.02,m,c.body)
    if k==1: sph((0,.12,.22),(.40,.28,.42),h,H)
    return c
def phone(p,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,0),(.24,.025,.46),BLK(),e,bev=.02);box((0,-.014,0),(.21,.004,.41),mat('scr',(.35,.55,.9),.2,emit=1.2),e,bev=0);return e
def stone_field(n=9,d=9,step=1.1): 
    m=mat('grs',(.46,.46,.48),.9);L=[]
    for j in range(d):
        for i in range(-n,n+1): L.append(((i+.5*(j%2))*step,1.+j*1.35,.32,.42,.12,.64+.12*((i*3+j)%3)/2))
    bxs(L,m)
def mist(): W_((.16,.18,.21),1.,(.40,.40,.42))

def wroom():
    W_((.012,.014,.02),.5);floor((.13,.08,.045),.8);box((0,3.0,2.),(9,.1,4.4),mat('wrw',(.23,.19,.14),.95,noise=5),None,bev=0);box((1.0,2.93,1.9),(.9,.04,1.0),mat('wng',(.16,.24,.38),.3,emit=.5),None,bev=0);bxs([(1.0,2.9,1.9,.05,.05,1.),(1.0,2.9,1.9,.9,.05,.05)],OAK())
def door_(x=0,y=2.4,col=(.30,.14,.06)):
    """hinged door in a wall, returns pivot (hinge left)"""
    d=emp((x-.55,y,0));m=mat('dr1',col,.55,noise=4);box((.55,0,1.15),(1.08,.08,2.28),m,d,bev=.02);[box((.55,-.045,z),(.78,.02,.86),mat('dr2',tuple(c*.72 for c in col),.55,noise=4),d,bev=.02) for z in(.62,1.68)];sph((.98,-.10,1.08),.05,G(),d,seg=14);return d
def hall_(warm=False):
    W_((.010,.012,.02),.5) if not warm else W_((.10,.09,.08),.6);floor((.16,.09,.05),.45);w=mat('hw%d'%warm,(.20,.22,.28) if not warm else (.78,.62,.42),.9);box((-2.3,2.5,2.4),(3.44,.12,4.8),w,None,bev=0);box((2.3,2.5,2.4),(3.44,.12,4.8),w,None,bev=0);box((0,2.52,3.6),(1.3,.12,2.5),w,None,bev=0);bxs([(-.62,2.42,1.17,.09,.10,2.36),(.62,2.42,1.17,.09,.10,2.36),(0,2.42,2.36,1.33,.10,.09)],OAK())
def officer2(loc,rz=0,k=0,mood='flat'): return officer_(loc,rz,(.13,.15,.10),(.10,.11,.08),k,mood)
def throne(k=1.):
    e=emp();e.scale=(k,)*3;m=mat('thr',(.030,.030,.036),.45);r=mat('thr2',(.20,.02,.02),.7);box((0,0,.55),(1.0,.9,.18),r,e,bev=.05);box((0,.42,1.5),(1.05,.16,2.1),m,e,bev=.05);box((0,.33,1.5),(.80,.05,1.7),r,e,bev=.04);[(box((d*.52,0,.80),(.14,.9,.14),m,e,bev=.04),box((d*.45,0,.28),(.14,.8,.56),m,e,bev=.03)) for d in(-1,1)];return e
def eye_(p,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;sph((0,0,0),(.50,.05,.29),mat('eyw',(.92,.92,.95),.3,emit=.7),e,seg=32);i=emp((0,0,0),e);sph((0,-.045,0),(.21,.03,.21),mat('eyi',(.75,.05,.03),.3,emit=1.2),i,seg=28);sph((0,-.075,0),(.10,.02,.10),BLK(),i,seg=20);return e,i
def screens(nx=5,nz=4,y=3.2,z0=.9,w=.92,h=.62):
    S_=[];F=[]
    for j in range(nz):
        for i in range(nx): x=(i-(nx-1)/2)*(w+.08);z=z0+j*(h+.08);F.append((x,y+.05,z,w,.08,h));S_.append((box((x,y,z),(w-.08,.02,h-.08),mat('sc%d'%((i*3+j)%4),[(.10,.30,.50),(.14,.38,.42),(.10,.22,.46),(.18,.32,.55)][(i*3+j)%4],.3,emit=.8),None,bev=0),x,z))
    bxs(F,BLK());return S_
def bust(p,x,z,k=1.,col=(.70,.85,.95),y=-.02): m=mat('bst%d'%int(col[0]*99),col,.4,emit=.9);e=emp((x,y,z),p);e.scale=(k,)*3;sph((0,0,.06),(.09,.015,.11),m,e,seg=16);sph((0,0,-.13),(.17,.015,.10),m,e,seg=16);return e
def bigphone(w=1.3,h=2.4,col=(.05,.09,.18)):
    f=emp((0,.4,1.55));box((0,0,0),(w,.10,h),BLK(),f,bev=.08);box((0,-.055,0),(w-.12,.01,h-.16),mat('bps',col,.3,emit=.6),f,bev=0);return f
def camlens(p): m=DST();box((0,.10,0),(.20,.36,.20),m,p,bev=.02);cyl((0,-.12,0),.075,.12,m,p,(pi/2,0,0),v=24);cyl((0,-.185,0),.055,.01,mat('lred',(1,.08,.04),.2,emit=2.5),p,(pi/2,0,0),v=20)
def lamp_(loc,k=1.):
    """spinning red alarm light; returns updater"""
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,-.02),.15,.08,DST(),e,bev=.01);m=mat('alm',(1,.05,.02),.2,emit=3);lathe([(.12,.02),(.125,.16),(.09,.25),(.02,.28)],m,e,24);L=light(loc,(loc[0],loc[1]-3,loc[2]),0,.05,(1,.08,.03),'SPOT',1.7);w=Vector(loc)+Vector((0,0,.12*k));L.location=w
    def u(t,on=1,g=900): a=t*7.5;aim(L,(w.x+3*sin(a),w.y-3*cos(a)*1.,w.z-1.0));L.data.energy=g*on;emis(m,(3+3*sin(a*2))*on+.1)
    return u

# ---------------------------------------------------------------- submarine
NVY=(.022,.035,.075)
def cap_(loc,rz=0,mood='flat',k=0): return officer_(loc,rz,NVY,(.012,.014,.022),40+k,mood)
def arkh(loc,rz=0,mood='flat'):
    """calm number three: cap, soft eyebrows, blue shirt"""
    c=officer_(loc,rz,(.07,.13,.24),(.012,.014,.022),46,mood);return c
def sailor(loc,rz=0,k=0,mood='flat'):
    m=mat('tel',(.80,.80,.78),.9,noise=14);c=Char(loc,rz,'plain',mood,.98,suit=m);hair(c.head,mat('slh%d'%(k%3),[(.12,.05,.02),(.03,.02,.015),(.45,.27,.09)][k%3],.6),1);b=mat('tels',(.04,.08,.22),.9);[tor((0,0,z),r,.020,b,c.body).__setattr__('scale',(1,.84,1)) for z,r in((.55,.292),(.69,.290),(.83,.272),(.97,.240))];return c
def sweat(c,n=3): s=mat('swt',(.55,.78,1),.05,emit=.2);return [(sph((0,0,0),(.022,.02,.034),s,c.head,seg=10),j) for j in range(n)]
def drip(D,t): [setattr(o,'location',((-.30,.30,.24)[j%3],-.24,.58-.34*((t*.8+j*.37)%1))) for o,j in D]
def hull(red=0.,k=1.):
    """cramped control room: ribs, pipes, gauges, valves"""
    W_((.012,.012,.012),.4);floor((.05,.055,.05),.5);g=mat('hul',(.17,.24,.21),.6,noise=5);box((0,3.1,1.8),(7,.2,3.8),g,None,bev=0);bxs([(-3+1.0*i,2.92,1.8,.12,.18,3.7) for i in range(7)],mat('hlr',(.12,.17,.15),.6));box((0,1.,3.55),(7,5,.15),g,None,bev=0)
    cp=mat('cpp',(.45,.20,.07),.35,.7);st=mat('pps',(.34,.36,.34),.4,.5);[cap((-3.4,2.7-.24*i,3.25-.10*(i%2)),(3.4,2.7-.24*i,3.25-.10*(i%2)),.055+.02*(i%2),cp if i%2 else st) for i in range(5)];[cap((x,2.78,0),(x,2.78,3.4),.06,st if i%2 else cp) for i,x in enumerate((-2.2,-1.35,1.45,2.3))]
    for i,(x,z) in enumerate(((-1.8,1.95),(-.85,2.25),(.0,2.05),(.9,2.3),(1.9,1.9))): cyl((x,2.82,z),.20,.10,DST(),None,(pi/2,0,0),v=28);cyl((x,2.76,z),.165,.02,mat('gfc',(.86,.82,.68),.4,emit=.35),None,(pi/2,0,0),v=28);cap((x,2.74,z),(x+.11*cos(i*1.7),2.74,z+.11*sin(i*1.7)+.03),.012,RED())
    for x,z in((-1.35,1.2),(1.45,1.35)): tor((x,2.62,z),.20,.028,RED(),None,(pi/2,0,0));[cap((x-.19*cos(a),2.62,z-.19*sin(a)),(x+.19*cos(a),2.62,z+.19*sin(a)),.016,RED()) for a in(0,1.05,2.1)]
    light((-1.6,-2.4,2.9),(0,.6,1.3),190*k,.5,(1,.74,.42) if not red else (1,.30,.16));light((2.2,-1.8,2.6),(0,.6,1.2),95*k,.5,(1,.45,.20) if not red else (1,.12,.06));light((0,1.9,3.2),(0,2.8,1.8),70*k,.4,(1,.80,.50) if not red else (1,.2,.1))
def subm(p=None,k=1.):
    """1960s diesel submarine, bow toward +x, sail with windows (generic)"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('sbm',(.085,.10,.12),.45);lathe([(.01,-3.1),(.16,-2.7),(.36,-1.6),(.42,-.4),(.42,1.2),(.36,2.2),(.20,2.8),(.01,3.0)],m,e,32).rotation_euler=(0,pi/2,0);box((.35,0,.62),(1.15,.26,.62),m,e,bev=.10);box((.10,0,.42),(3.7,.34,.10),m,e,bev=.03);[box((.62+.0,d*.135,.72),(.30,.01,.07),mat('sbw',(1,.72,.35),.3,emit=3),e,bev=0) for d in(-1,1)];cyl((.45,0,1.08),.025,.5,DST(),e);cyl((.20,0,1.02),.018,.35,DST(),e);box((-2.75,0,.30),(.42,.05,.62),m,e,bev=.03);box((-2.7,0,0),(.42,1.0,.05),m,e,bev=.02);box((2.0,0,.0),(.40,1.15,.05),m,e,bev=.02);r=emp((-3.12,0,0),e);[box((0,.17*cos(a),.17*sin(a)),(.03,.13,.30),G(),r,bev=.01,rot=(a,0,.5)) for a in(0,2.09,4.19)]
    text('B-59',(.35,-.135,.52),.17,WE(.9),e,ext=.002);return e,r
def destroyer(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('dsh',(.30,.34,.38),.6);w=mat('dsd',(.22,.25,.28),.6);v=[(-3,.0),(-3,.7),(3.5,1.05),(2.8,0)];box((-.1,0,.32),(5.6,.95,.62),m,e,bev=.08);cap((2.55,0,.35),(3.3,0,.62),.20,m,e);box((.6,0,.85),(1.6,.62,.55),m,e,bev=.05);box((.85,0,1.28),(.8,.52,.42),m,e,bev=.05);box((1.26,0,1.32),(.02,.44,.12),mat('dsg',(1,.85,.5),.2,emit=2.),e,bev=0);cyl((-.55,0,1.2),.20,.75,w,e);cyl((-1.35,0,1.05),.17,.6,w,e);cap((.55,0,1.4),(.55,0,2.5),.035,w,e);cap((.55,-.35,2.15),(.55,.35,2.15),.02,w,e);[(sph((x,0,.86),(.24,.22,.17),w,e),cap((x,0,.90),(x+s*.55,0,1.0),.035,w,e)) for x,s in((1.95,1),(-2.15,-1))];text('NAVY',(1.9,-.485,.40),.26,WE(.9),e,ext=.002);return e
def deep(c=(.004,.030,.055)): 
    W_(c,1.,(.02,.10,.16));light((-1,-3,7),(0,1,0),520,2.2,(.35,.75,1));light((3,-3,1),(0,1,1),120,1.,(.25,.55,.9))
class Bub:
    def __init__(s,n=26,seed=1,w=3.,y=.5,h=4.): r=random.Random(seed);s.h=h;m=mat('bbl',(.60,.85,1),.05,alpha=.45);s.o=[(sph((0,0,0),1,m,seg=10),r.uniform(-w,w),r.uniform(-1,1)+y,r.random(),r.uniform(.02,.07)) for _ in range(n)]
    def __call__(s,t,z0=-1.): [(setattr(o,'location',(x+.08*sin(t*4+f*9),y,z0+s.h*((f+t*.35)%1))),setattr(o,'scale',(k,)*3)) for o,x,y,f,k in s.o]
class Burst:
    """underwater thud: glowing core plus bubbles"""
    def __init__(s,P,seed=1,k=1.): r=random.Random(seed);s.P=P;s.k=k;s.c=sph(P,.001,mat('ubc',(.75,.95,1),.3,emit=5),seg=20);s.L=light((P[0],P[1]-.6,P[2]),P,0,.4,(.6,.9,1),'POINT');m=mat('bbl',(.60,.85,1),.05,alpha=.45);s.b=[(sph((0,0,-90),1,m,seg=10),[r.gauss(0,1) for _ in range(3)],r.uniform(.05,.13)) for _ in range(26)]
    def __call__(s,a):
        if a<0: s.c.scale=(.001,)*3;s.L.data.energy=0;[setattr(o,'location',(0,0,-90)) for o,_,_ in s.b];return
        q=1-math.exp(-a*9);s.c.scale=(s.k*.42*q*max(.002,1-a/.35),)*3;s.L.data.energy=700*s.k*math.exp(-a*7)
        for o,d,k in s.b: n=math.sqrt(sum(x*x for x in d));R=s.k*(.35+.75*q);o.location=(s.P[0]+d[0]/n*R,s.P[1]+d[1]/n*R*.6,s.P[2]+d[2]/n*R+.7*a);o.scale=(k*s.k*max(.01,1-a/1.6),)*3
def torp(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,-1.7),(.10,-1.55),(.22,-1.1),(.24,.0),(.24,1.15),(.17,1.5),(.01,1.62)],mat('tpb',(.16,.22,.20),.35,.4),e,32).rotation_euler=(0,pi/2,0);lathe([(.245,1.0),(.245,1.18),(.175,1.505),(.01,1.63)],mat('tpn',(.62,.05,.03),.4),e,32).rotation_euler=(0,pi/2,0);[box((-1.35,0,0),(.42,.03,.62),DST(),e,bev=.01,rot=(a,0,0)) for a in(0,pi/2)];r=emp((0,-.243,0),e);cyl((0,0,0),.17,.006,mat('nky',(1,.75,.05),.5,emit=.4),r,(pi/2,0,0),v=36)
    for i in range(3): a=pi/2+i*2.094;q=[(.0,-.006,0)]+[(.14*cos(a+b),-.006,.14*sin(a+b)) for b in(-.5,-.25,0,.25,.5)];me=bpy.data.meshes.new('nk');me.from_pydata(q,[],[(0,j,j+1) for j in range(1,5)]);o=bpy.data.objects.new('nk',me);lib.S.collection.objects.link(o);o.parent=r;me.materials.append(BLK())
    sph((0,-.008,0),(.030,.004,.030),mat('nky'),r,seg=14);return e
def redvote(s,x,z,col,k=.24): return text(s,(x,-.1,z),k,col,ext=.012)
# ================================================================ HOOK
def a_no():
    hull(1);A=[cap_((-.72,.75,0),.35,'open',1),cap_((.72,.75,0),-.35,'open',2)];c=arkh((0,.15,0),0,'flat');U=lamp_((0,1.9,2.75),1.);T=text('NO.',(0,-.1,2.35),.62,WE(2),ext=.03);D=sweat(c,2)
    def u(p,t): U(t);[(a.pose(la=(1.7+.4*sin(t*15+i),-.15),ra=(1.7+.4*sin(t*14+i*2),-.15),le=.5,re=.5,brow=-.5,lean=.08),a.idle(1.),a.talk(t*1.6+i*.4)) for i,a in enumerate(A)];c.pose(ra=(1.55*ease(t/.22),.05),re=1.35*ease(t/.22),brow=-.12,lid=.15);c.live(t);c.mouth('open' if .75<t<.98 else 'flat');drip(D,t);T.scale=(pops(t,.80,10),)*3;camh(mix((.35,-2.5,1.5),(0,-1.55,1.7),ease(p)),(0,.3,1.68),25,t,.012+.05*math.exp(-abs(t-.84)*9))
    return u
def a_alive():
    W_((.45,.62,.95),.9,(1,.90,.76));floor((.30,.50,.20),.9);light((-2.4,-3,4.4),(0,1,1.2),420,.5,(1,.92,.78));A=[teen((-.62,1.,0),.05,0),kid((.02,.75,0),0,1),civ((.66,1.,0),-.05,1)];[tree(x,y,1.,random.Random(i)) for i,(x,y) in enumerate(((-2.4,4.),(2.5,4.4)))];w=text('YOU',(0,.6,2.62),.42,Y_(2),ext=.02);ar=emp((0,.6,2.2));cyl((0,0,0),.001,.30,Y_(2),ar,v=4,r2=.17)
    def u(p,t): [(a.pose(ra=(2.6+.4*sin(t*9+i),.2),la=(.2,.1),head=(0,.08*sin(t*4+i),0)),a.live(t+i),a.mouth('grin')) for i,a in enumerate(A)];w.scale=(pops(t,.55),)*3;ar.scale=(pops(t,.6),)*3;ar.location.z=2.22+.05*sin(t*9);camh(mix((.5,-3.1,1.4),(0,-2.5,1.5),ease(p)),(0,.8,1.5),25,t,.006)
    return u
# ================================================================ CRISIS
def b_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(-78.,23.,hot=('Cuba',),states=False);P=geo.ll(-79.,21.8,-78.,1.004);q=emp(P,tl);q.rotation_euler=Vector(P).to_track_quat('Z','Y').to_euler();R_=[tor((0,0,.001),.05,.003,Y_(3),q) for _ in range(3)];T=text('CUBA',(0,-1.05,.17),.085,WE(),ext=.001);T2=text('1962',(0,-1.05,-.20),.10,Y_(2),ext=.001);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t): k=ease(t/1.15);d=3.4*(.95/3.4)**k;e.rotation_euler=(0,0,1.7*(1-k));[setattr(o,'scale',(.3+1.4*((t*.9+i/3)%1),)*3) for i,o in enumerate(R_)];T.scale=(pops(t,1.05),)*3;T2.scale=(pops(t,1.3),)*3;camh((0,-1-d,.02),(0,-k,-.01*k),25,t,.003*d)
    return u
def b_table():
    """two sides, one red button between them"""
    W_((.012,.012,.018),.5);floor((.06,.05,.05),.5);box((0,.6,.42),(2.3,.8,.84),OAK(),None,bev=.03);A=[Char((-.88,.62,0),pi/2-.55,'plain','angry',1.02,suit=mat('usd',(.05,.09,.20),.8)),Char((.88,.62,0),-pi/2+.55,'plain','angry',1.02,suit=mat('rud',(.17,.16,.15),.8))];hair(A[0].head,mat('uh',(.24,.12,.04),.6),1);[sph((d*.33,.10,.28),(.07,.16,.14),mat('kh',(.7,.68,.64),.7),A[1].head) for d in(-1,1)];b=emp((0,.42,.84));cyl((0,0,.03),.22,.06,DST(),b,bev=.02);k_=cyl((0,0,.10),.15,.12,RG(),b,bev=.03);T=[text(s,(x,.1,.55),.13,WE(),ext=.003) for s,x in(('USA',-.62),('USSR',.62))];O=text('1 MISTAKE',(0,.5,2.42),.27,RG(),ext=.012);light((0,-.6,3.4),(0,.5,.9),260,.25,(1,.86,.66),'SPOT',1.2);light((-2.6,-2,2.4),(-.8,.6,1.4),110,.4,(.4,.6,1));light((2.6,-2,2.4),(.8,.6,1.4),110,.4,(1,.35,.2))
    def u(p,t): [(a.pose(**{('la' if i==0 else 'ra'):(1.05+.10*sin(t*6+i),-.1)},le=.35,re=.35,lean=.12,brow=-.5,look=(.3*(1-2*i),-.1)),a.live(t+i)) for i,a in enumerate(A)];O.scale=(pops(t,1.65),)*3;camh(mix((.4,-3.1,1.6),(0,-2.0,1.65),ease(p)),(0,.6,1.42),25,t,.007)
    return u
# ================================================================ THE HUNT
def c_sub():
    deep();light((0,-3,4),(0,1.5,1),420,.8,(.55,.85,1));e,r=subm(None,.66);e.location=(0,1.5,.9);B=Bub(30);[sph((x,3.6,-.9),(1.6,1.,.5+.2*(i%2)),mat('sbed',(.05,.12,.13),.9)) for i,x in enumerate((-3,-1.4,.5,2.2,3.6))]
    F=[(sph((0,0,0),(.13,.04,.07),mat('fsh',(1,.45,.08),.5),None,seg=12),i) for i in range(7)]
    def u(p,t): e.location=(-1.0+.55*t,1.5,1.+.05*sin(t*2));e.rotation_euler=(0,.02*sin(t*1.7),.55);r.rotation_euler=(t*14,0,0);B(t);[setattr(o,'location',(1.7-.6*t+.3*(i%3),-.2+.2*(i%2),.2+.16*i+.04*sin(t*8+i))) for o,i in F];camh(mix((1.6,-5.6,.5),(.4,-4.6,1.0),ease(p)),(.0,1.3,1.05),26,t,.010)
    return u
def c_navy():
    W_((.16,.24,.36),1.,(.75,.62,.50));w=Sea(amp=.12);D=[destroyer(None,.62) for _ in range(2)];light((-4,-4,6),(0,3,1),900,.8,(1,.86,.68));P=[tor((0,0,0),1.,.012,GG()) for _ in range(3)];T=text('GOT YOU',(0,3.2,3.45),.52,Y_(2),ext=.015)
    def u(p,t): w.set(t);[(setattr(d,'location',(x+.35*t,y,.12+w.h(x,y,t))),setattr(d,'rotation_euler',(.03*sin(t*2+i),.03*sin(t*1.6+i),-.55))) for i,(d,x,y) in enumerate(zip(D,(-.55,1.1),(3.2,6.)))];[(setattr(o,'location',(-.2,2.6,.16)),setattr(o,'scale',(.2+2.6*((t*.7+i/3)%1),)*2+(1,))) for i,o in enumerate(P)];T.scale=(pops(t,.75),)*3;camh(mix((.8,-3.4,.75),(.2,-3.,1.4),ease(p)),(0,3,1.35),25,t,.02)
    return u
def c_torp():
    W_((.010,.012,.014),.4);floor((.05,.055,.05),.45);g=mat('hul',(.17,.24,.21),.6,noise=5);box((0,2.2,1.8),(8,.2,3.8),g,None,bev=0);[(tor((x,2.05,z),.33,.05,DST(),None,(pi/2,0,0)),cyl((x,2.07,z),.31,.05,mat('hatch',(.30,.34,.32),.4,.6),None,(pi/2,0,0),v=32)) for x in(-.75,.75) for z in(1.45,2.35)];e=torp(None,.78);e.location=(0,.5,.78);[box((x,.5,.30),(.14,.5,.62),DST(),None,bev=.02) for x in(-.7,.7)];S_=light((-1.5,-2.2,3.),(0,.5,.8),240,.25,(1,.82,.56),'SPOT',.7);light((2,-1.5,1.8),(0,.6,.9),60,.4,(.4,.7,1));T=text('NUCLEAR',(0,.4,1.62),.34,RG(),ext=.012)
    def u(p,t): e.rotation_euler=(0,0,-.35+.12*p);T.scale=(pops(t,.78),)*3;camh(mix((1.5,-2.5,1.3),(0,-2.7,1.35),ease(p)),(0,.5,1.12),26,t,.008)
    return u
def c_size():
    """scale comparison with bars, sober"""
    W_((.012,.014,.020),.5);floor((.05,.05,.06),.4);B=[]
    for i,(x,h,col,n) in enumerate(((-.62,1.42,(.55,.56,.58),'HIROSHIMA'),(.62,1.38,(.75,.09,.04),'THIS ONE'))): o=box((x,.6,h/2),(.62,.5,h),mat('br%d'%i,col,.5,emit=.25),None,bev=.03);B.append((o,h));text(n,(x,.05,.36),.125,WE(),ext=.003)
    text('ABOUT THE SAME',(0,.6,2.12),.205,Y_(2),ext=.006);light((-2,-2.6,3.4),(0,.6,1),240,.5,WARM);light((2.4,-2,2),(0,.6,1),90,.5,COOL)
    def u(p,t):
        for i,(o,h) in enumerate(B): k=ease((t-.05-.25*i)/.4) or .001;o.scale=(1,1,k);o.location.z=h*k/2
        camh(mix((.4,-3.3,1.4),(0,-2.8,1.3),ease(p)),(0,.6,1.12),25,t,.006)
    return u
# ================================================================ INSIDE
def d_hell():
    hull(0);A=[sailor((-.70,.9,0),.15,0,'sad'),sailor((.02,.55,0),0,1,'open'),sailor((.74,.95,0),-.15,2,'sad')];D=[sweat(a) for a in A];T=emp((1.0,.0,1.55));f=emp((-.85,1.6,2.55));cyl((0,0,0),.05,.22,DST(),f,(pi/2,0,0));bl=[box((.17*cos(a),-.13,.17*sin(a)),(.28,.02,.11),mat('fbl',(.40,.42,.42),.4,.4),f,bev=.01,rot=(0,-a,0)) for a in(0,2.09,4.19)];tor((0,-.12,0),.36,.02,DST(),f,(pi/2,0,0));st=[sph((0,0,0),1,mat('stm',(.85,.80,.74),1,alpha=.16),seg=12) for _ in range(9)]
    def u(p,t): [(a.pose(la=(.3,.2),ra=((1.9+.5*sin(t*18),-.2) if i==1 else (.3,.2)),re=1.7 if i==1 else .3,head=(-.10+.06*sin(t*2.5+i),.12*sin(t*2+i),0),lid=.42,brow=.35,lean=.05*sin(t*2)),a.idle(t+i),drip(D[i],t+i*.3)) for i,a in enumerate(A)];f.rotation_euler=(0,-.35*max(0,1-t)*sin(t*20)*.4+.2*sin(t*1.2),0);[(setattr(o,'location',(-2.+.5*i+.2*sin(t+i),1.3,.4+2.6*((t*.3+i*.37)%1))),setattr(o,'scale',(.35,.2,.28))) for i,o in enumerate(st)];camh(mix((.5,-2.7,1.3),(-.1,-2.1,1.55),ease(p)),(0,.8,1.5),25,t,.012)
    return u
def d_therm():
    hull(0,.6);e=emp((0,.2,1.40));box((0,.05,0),(.95,.06,2.0),WHT(),e,bev=.04);cap((0,-.03,-.62),(0,-.03,.80),.075,mat('thg',(.60,.62,.62),.2),e);sph((0,-.04,-.70),.15,RG(),e);q=emp((0,-.075,-.62),e);cyl((0,0,.5),.050,1.,RG(),q);[(box((.21,-.0,-.5+.25*i),(.14,.02,.015),BLK(),e,bev=0),text(str(i*10),(.36,-.0,-.5+.25*i),.10,BLK(),e,ext=.002)) for i in range(6)];T=text('50°C',(0,.1,2.66),.40,RG(),ext=.015);light((0,-2.4,2.6),(0,.2,1.4),150,.4,(1,.86,.68))
    def u(p,t): k=ease(t/.75);q.scale=(1,1,.35+1.02*k);T.scale=(pops(t,.62),)*3;e.location.x=.012*sin(t*50)*(t>.6);camh(mix((.35,-2.7,1.4),(0,-2.2,1.6),ease(p)),(0,.2,1.62),26,t,.006)
    return u
def d_faint():
    hull(0);A=[sailor((-.62,1.1,0),.2,2,'open'),sailor((.62,1.1,0),-.2,0,'open')];c=sailor((0,.55,0),0,1,'flat');D=sweat(c);r=[sph((0,0,-9),(.05,.02,.05),Y_(2.5),None,seg=8) for _ in range(5)]
    def u(p,t): k=ease((t-.55)/.45)**1.6;c.root.rotation_euler=(-1.45*k,0,0);c.root.location=(0,.55+.25*k,.16*k);c.pose(la=(.2+.4*k,.3),ra=(.2+.4*k,.3),head=(-.2*(1-k),.2*sin(t*6)*(1-k),0),lid=.55+.4*min(1,t*2));c.idle(1.);drip(D,t);[(a.pose(la=(1.3*k,.1),ra=(1.3*k,.1),head=(.25*k,0,0),brow=.4),a.idle(1.),a.wide(1.2)) for a in A];[setattr(o,'location',(.42*cos(t*5+i*1.257),.55-.1*sin(t*5+i*1.257),2.05-.9*k)) for i,o in enumerate(r)];camh(mix((.5,-2.5,1.5),(.1,-2.2,1.35),ease(p)),(0,.7,1.25-.2*k),25,t,.010)
    return u
def d_radio():
    hull(0);c=sailor((0,.9,0),0,2,'sad');[(cyl((d*.36,.03,.36),.10,.07,BLK(),c.head,(0,pi/2,0),v=20)) for d in(-1,1)];tor((0,.03,.40),.385,.02,BLK(),c.head,(pi/2,0,0));box((0,.30,.45),(1.9,.62,.9),mat('rdo',(.13,.18,.16),.5),None,bev=.03);[cyl((x,-.02,.62),.07,.05,STEEL(),None,(pi/2,0,0)) for x in(-.7,-.5,.5,.7)];box((0,-.015,.62),(.72,.02,.34),mat('rds',(.02,.07,.04),.3,emit=.5),None,bev=0);L=[box((-.32+.04*i,-.03,.62),(.018,.01,.02),GG(),None,bev=0) for i in range(17)];T=text('NO SIGNAL',(0,.7,2.42),.28,RG(),ext=.01)
    def u(p,t): c.pose(ra=(1.0+.12*sin(t*13),-.1),la=(2.05,-.1),re=.5,le=1.6,head=(.10,.10,.2*sin(t*2)),brow=.35);c.live(t);[setattr(o,'scale',(1,1,1+3.*abs(sin(t*31+i*1.9)*sin(i*.7+t*7))*(.3 if t>.7 else 2.4))) for i,o in enumerate(L)];v=int(t*4)%4;T.scale=(pops(t,.45),)*3;camh(mix((.4,-2.4,1.5),(0,-1.9,1.5),ease(p)),(0,.6,1.35),25,t,.008)
    return u
def d_think():
    hull(1,.8);A=[sailor((-.72,1.0,0),.3,0),cap_((.0,.65,0),0,'flat',1),sailor((.74,1.0,0),-.3,1)];D=[sweat(a) for a in A];T=text('WAR ???',(0,.8,2.62),.40,WE(),ext=.02)
    def u(p,t): [(a.pose(la=(.2,.1),ra=(.2,.1),head=(-.22,0,.3*sin(t*1.7+i)),look=(.4*sin(t*1.7+i),.7),brow=.35),a.idle(t+i),drip(D[i],t+.3*i),a.mouth('flat')) for i,a in enumerate(A)];T.scale=(pops(t,1.05),)*3;camh(mix((.4,-1.9,1.25),(0,-2.3,1.5),ease(p)),(0,.8,1.62),25,t,.008)
    return u
# ================================================================ BOOM
def e_boom():
    deep();light((0,-3,4),(0,1.5,1),420,.8,(.55,.85,1));e,r=subm(None,.70);X=[Burst(P,i,k) for i,(P,k) in enumerate((((.9,.3,2.1),1.25),((-1.2,.8,.1),.9),((1.2,1.,-.2),.9)))];B=Bub(24)
    def u(p,t): a=t-.26;h=math.exp(-max(0,a)*3)*(a>0);e.location=(.05*sin(t*40)*h,1.5,1.-.25*h);e.rotation_euler=(.35*h*sin(t*14),.12*h,.5);r.rotation_euler=(t*14,0,0);[x(t-d) for x,d in zip(X,(.26,.95,1.6))];B(t);camh(mix((1.2,-4.9,.7),(.3,-4.3,1.),ease(p)),(0,1.4,1.05),26,t,.012+.13*h+.06*math.exp(-abs(t-.97)*9))
    return u
def e_sign():
    """Navy sailor's small charge with a note"""
    W_((.16,.24,.36),1.,(.75,.62,.50));w=Sea(cy=9,amp=.12);w.o.location.z=-.75;floor_=box((0,.6,-.05),(4,2.2,.1),mat('dck',(.28,.31,.34),.7),None,bev=0);[cap((x,1.6,0),(x,1.6,.75),.025,STEEL()) for x in(-1.4,-.5,.5,1.4)];[cap((-2,1.6,z),(2,1.6,z),.018,STEEL()) for z in(.4,.75)];c=sailorus((0,.4,0),0);b=emp((0,-.12,-.42),c.elb[1]);cyl((0,0,0),.085,.24,mat('chg',(.75,.55,.10),.4,.3),b,bev=.02);S_=emp((.0,-.62,.60));box((0,0,0),(1.5,.03,.44),PAP(),S_,bev=.01);text('PLS COME UP',(0,-.03,0),.175,BLK(),S_,ext=.002);light((-3,-4,5),(0,.6,1.2),620,.7,(1,.88,.70))
    def u(p,t): w.set(t);k=ease((t-.5)/.25);c.pose(ra=(1.6+.12*sin(t*5),-.05),re=.8,la=(.3,.1),brow=.2,head=(0,.08*sin(t*3),0));c.live(t);c.mouth('smirk');S_.scale=(pops(t,1.75),)*3;camh(mix((.5,-2.7,1.5),(0,-2.4,1.45),ease(p)),(0,.3,1.30),25,t,.012)
    return u
def sailorus(loc,rz=0):
    c=Char(loc,rz,'plain','smirk',1,suit=mat('usb',(.12,.24,.42),.85,noise=14));hair(c.head,mat('ush',(.35,.18,.06),.6),1);cyl((0,.02,.60),.27,.13,WHT(),c.head,r2=.30,bev=.02);return c
def e_shake():
    hull(1);A=[sailor((-.70,.95,0),.2,0,'open'),cap_((0,.55,0),0,'open',0),sailor((.72,.95,0),-.2,2,'open')];U=lamp_((0,1.9,2.75),1.);r=random.Random(4);S_=[(sph((0,0,-9),.018,mat('spk',(1,.75,.3),.3,emit=9),None,seg=6),r.uniform(-1.5,1.5),r.random(),r.uniform(-1,1)) for _ in range(30)];T=text('BOOM',(0,.7,2.70),.55,WE(2),ext=.02)
    def u(p,t):
        h=sum(math.exp(-(t-x)*4) for x in(0,.62,1.25) if t>=x);U(t);[(a.pose(la=(2.5+.2*sin(t*12+i),.35),ra=(2.5-.2*sin(t*11+i),.35),le=.9,re=.9,brow=.5,head=(.1,.15*sin(t*13+i)*h,0),lean=.1*sin(t*11+i)*h),a.idle(1.),a.wide(1.3),a.mouth('open')) for i,a in enumerate(A)]
        for o,x,f,d in S_: a=(t*1.1+f)%1;o.location=(x+d*a,1.4,2.9-2.6*a*a)
        T.scale=(pops(t,.08,10)*(1+.12*h),)*3;camh(mix((.4,-2.4,1.5),(-.1,-2.1,1.55),ease(p)),(0,.7,1.62),25,t,.02+.09*h)
    return u
# ================================================================ THE CAPTAIN
def f_snap():
    hull(1);c=cap_((0,.4,0),0,'angry',0);D=sweat(c);U=lamp_((.9,1.9,2.6),.8);v=[box((x,-.345,z),(.02,.02,.10),mat('vei',(.70,.05,.03),.5),c.head,bev=0,rot=(0,a,0)) for x,z,a in((.24,.50,.7),(.24,.50,-.7))]
    def u(p,t): U(t);k=ease((t-.35)/.12);c.pose(la=(.6+.8*k+.1*sin(t*21)*k,.3),ra=(.6+.8*k-.1*sin(t*19)*k,.3),le=1.6*k,re=1.6*k,brow=-.6,browz=-.04,head=(.10,.03*sin(t*30)*k,0));c.idle(1.);c.wide(1+.25*k);c.talk(t*1.5) if t>.4 else c.mouth('flat');drip(D,t);camh(mix((.3,-2.0,1.5),(0,-1.15,1.72),ease(p)),(0,.3,1.74),26,t,.012+.03*k)
    return u
def f_war():
    """his fear: thought bubble with rockets over a globe"""
    hull(1,.6);c=cap_((-.45,.6,0),.2,'open',0);b=emp((.36,.9,2.40));light((0,-1.6,2.6),(.36,.9,2.4),45,.4,(1,1,1));[sph((.52*cos(a),.12,.36*sin(a)),(.34,.06,.30),mat('thb',(.80,.82,.86),.8,emit=.25),b,seg=24) for a in(0,.9,1.8,2.7,3.6,4.5,5.4)];sph((0,.1,0),(.60,.06,.45),mat('thb'),b,seg=36);[sph((-.50-.12*i,.0,-.62-.12*i),.10-.03*i,mat('thb'),b,seg=14) for i in range(3)];g=sph((0,-.05,-.08),.30,mat('ggb',(.10,.42,.85),.4,emit=.25),b,seg=30);[sph((x,-.05-.27,z),(.12,.05,.08),mat('ggl2',(.20,.62,.16),.7,emit=.2),b,seg=12) for x,z in((-.06,.0),(.10,-.16))]
    F=[]
    for i in range(4): f=emp((0,-.40,0),b);cap((0,0,-.05),(0,0,.09),.030,RED(),f);sph((0,0,-.12),(.030,.03,.06),mat('flb',(1,.62,.2),.4,emit=8),f,seg=8);F.append(f)
    def u(p,t): b.scale=(pops(t,.1),)*3;[(setattr(f,'location',(.52*cos(1.57+(1-2*(i%2))*(-1.1+2.2*((t*.6+i*.25)%1))),-.42,-.10+.48*sin(1.57+(1-2*(i%2))*(-1.1+2.2*((t*.6+i*.25)%1))))),setattr(f,'rotation_euler',(0,(1 if i%2==0 else -1)*pi/2+(1-2*(i%2))*-(-1.1+2.2*((t*.6+i*.25)%1)),0))) for i,f in enumerate(F)];c.pose(ra=(2.5,.2),la=(.4,.2),re=.3,brow=.1,look=(.5,.7),head=(-.15,0,-.2));c.idle(1.);c.wide(1.15);c.talk(t);camh(mix((.3,-2.7,1.5),(0,-2.35,1.65),ease(p)),(0,.7,1.80),25,t,.010)
    return u
def f_ready():
    W_((.014,.008,.006),.4);floor((.05,.05,.05),.45);g=mat('hul',(.17,.24,.21),.6,noise=5);box((0,2.2,1.8),(8,.2,3.8),g,None,bev=0);hx=cyl((0,2.02,1.2),.46,.06,BLK(),None,(pi/2,0,0),v=36);tor((0,1.98,1.2),.50,.08,DST(),None,(pi/2,0,0));e=torp(None,.95);A=[sailor((-.86,1.0,0),.8,0,'sad'),sailor((.86,1.0,0),-.8,1,'sad')];U=lamp_((0,1.9,2.4),1.);light((-1.4,-2.,3.),(0,.8,1.),170,.3,(1,.40,.22));light((1.6,-1.6,2.),(0,.8,1.1),70,.4,(1,.7,.4))
    def u(p,t): U(t);e.rotation_euler=(0,0,pi/2);e.location=(0,-.1+.9*ease(t/1.8),1.2);[(a.pose(la=(1.35,-.1),ra=(1.35,-.1),le=.2,re=.2,brow=.3,lean=.08),a.idle(1.)) for a in A];camh(mix((.9,-3.3,1.9),(.3,-3.1,1.75),ease(p)),(0,.8,1.25),25,t,.014)
    return u
# ================================================================ THE VOTE
def trio():
    hull(1,.9);A=[cap_((-.74,.6,0),.12,'angry',0),cap_((0,.5,0),0,'flat',2),arkh((.74,.6,0),-.12)];return A,[sweat(a,2) for a in A]
def g_three():
    A,D=trio();T=text('3 OF 3',(0,.4,2.55),.46,Y_(2),ext=.02);B=[text('?',((-.74,0,.74)[i],.2,2.06),.24,WE(),ext=.01) for i in range(3)]
    def u(p,t): [(a.pose(la=(.2,.1),ra=(.2,.1),head=(0,0,.25*sin(t*1.8+i))),a.live(t+i),drip(D[i],t+i*.4),setattr(B[i],'scale',(pops(t,.45+.2*i),)*3)) for i,a in enumerate(A)];T.scale=(pops(t,.35),)*3;camh(mix((.9,-3.,1.3),(0,-2.7,1.6),ease(p)),(0,.5,1.62),25,t,.010)
    return u
def yes_(i,at,cx):
    def f():
        A,D=trio();T=text('YES',((-.74,0,.74)[i],.1,2.22),.32,RG(),ext=.015);O=text('YES',(-.74,.2,2.10),.20,RG(),ext=.01) if i==1 else None
        def u(p,t): k=ease((t-at)/.12);[(a.pose(la=(.2,.1),ra=((2.95*k+.2 if j==i else .2),.08),brow=-.45 if j==i else .1,look=((.6 if j<i else -.6)*(j!=i),0)),a.idle(1.),a.mouth('open' if j==i and at<t<at+.3 else 'flat'),drip(D[j],t+j*.4)) for j,a in enumerate(A)];T.scale=(pops(t,at,10),)*3;camh(mix((cx*.7,-2.5,1.5),(cx*.85,-1.75,1.72),ease(p)),(cx,.5,1.76),25,t,.010+.04*math.exp(-abs(t-at-.05)*10))
        return u
    return f
g_cap=yes_(0,.58,-.62);g_cap.__name__='g_cap';g_pol=yes_(1,1.02,0);g_pol.__name__='g_pol'
def g_ark():
    A,D=trio();T=text('VASILI ARKHIPOV',(.62,-.45,.66),.125,WE(),ext=.004)
    def u(p,t): [(a.pose(la=(.2,.1),ra=(.2,.1),head=(0,0,.75 if j<2 else 0),look=(.7 if j<2 else 0,0),brow=-.2 if j<2 else .05),a.live(t+j),drip(D[j],t+j*.4)) for j,a in enumerate(A)];T.scale=(pops(t,.55),)*3;camh(mix((.1,-2.5,1.5),(.66,-1.75,1.55),ease(t/1.0)),(.66,.5,1.52),25,t,.008)
    return u
def g_guess():
    W_((.02,.006,.006),.6);floor((.05,.02,.02),.3);c=arkh((0,.5,0),0);B=[];D=sweat(c)
    for x,s,col in((-.62,'YES',(.65,.06,.04)),(.62,'NO',(.08,.42,.20))): e=emp((x*.80,-.25,.62));box((0,0,0),(.80,.16,.44),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.28,WE(2),e,ext=.006);B.append(e)
    Q=text('?',(0,.4,2.62),.55,Y_(2),ext=.02);light((-1.6,-2.4,3.2),(0,.4,1.4),200,.35,(1,.70,.45));light((2.,-1.5,2.2),(0,.4,1.4),90,.35,(1,.25,.12))
    def u(p,t): [setattr(b,'scale',(pops(t,.35+.18*i)*(1+.06*sin(t*8+i*pi)),)*3) for i,b in enumerate(B)];Q.scale=(pops(t,.1),)*3;Q.rotation_euler=(pi/2,.18*sin(t*5),0);c.pose(la=(.2,.1),ra=(.2,.1),look=(.6*sin(t*3.2),-.2),brow=.1);c.live(t);drip(D,t);camh(mix((.2,-3.2,1.5),(0,-2.7,1.5),ease(p)),(0,.3,1.48),25,t,.007)
    return u
# ================================================================ NO
def h_no():
    W_((.004,.005,.008),.5);c=arkh((0,.3,0),0);D=sweat(c,2);light((-1.3,-2.,2.7),(0,.2,1.6),120,.2,(1,.84,.64));light((1.9,-.9,2.),(0,.3,1.6),70,.3,(.35,.6,1));T=text('NO.',(0,-.05,2.32),.44,WE(2),ext=.02)
    def u(p,t): c.pose(brow=-.05,lid=.12);c.idle(t+1);c.mouth('open' if .40<t<.66 else 'flat');drip(D,t);T.scale=(pops(t,.44,10),)*3;camh(mix((0,-1.75,1.70),(0,-1.20,1.72),ease(p)),(0,.2,1.80),27,t,.003)
    return u
def h_yell():
    hull(1);U=lamp_((0,1.9,2.75),1.);A=[cap_((-.70,.55,0),.95,'open',0),cap_((.70,.55,0),-.95,'open',2),sailor((-.55,1.35,0),.4,0,'open'),sailor((.55,1.35,0),-.4,1,'open')];c=arkh((0,.55,0),0,'flat');B=[text('!!!',((-.72,.72)[i],.2,2.25),.26,RG(),ext=.012) for i in range(2)]
    def u(p,t): U(t);[(a.pose(la=(1.8+.6*sin(t*16+i),-.1),ra=(1.8-.6*sin(t*15+i*2),-.1),le=.5,re=.5,brow=-.6,lean=.12),a.idle(1.),a.talk(t*1.8+i*.33)) for i,a in enumerate(A)];c.pose(la=(.5,-.2),ra=(.5,-.2),le=1.3,re=1.3,lid=.35,brow=.0);c.idle(t);c.mouth('flat');[setattr(b,'scale',(1+.25*sin(t*17+i*2),)*3) for i,b in enumerate(B)];camh(mix((.4,-2.6,1.5),(0,-1.75,1.65),ease(p)),(0,.6,1.65),25,t,.03)
    return u
def h_ac():
    """air conditioning inside his head"""
    W_((.02,.05,.09),.7);floor((.10,.16,.22),.3);c=arkh((0,.4,0),0,'smirk');k_=emp((0,.35,2.55));box((0,0,0),(.98,.34,.36),WHT(),k_,bev=.05);box((0,-.175,-.09),(.80,.02,.07),DST(),k_,bev=0);sph((.38,-.18,.09),.022,GG(),k_,seg=10);text('A/C',(-.28,-.18,.07),.13,BLK(),k_,ext=.002);W=[tube([(-.36+.24*i+.05*sin(j*1.3+i),-.2-.03*j,-.22-.07*j) for j in range(6)],.012,mat('air',(.6,.9,1),.2,emit=1.5),k_) for i in range(4)];r=random.Random(3);F=[(sph((0,0,0),.022,mat('snf',(1,1,1),.6,emit=1),None,seg=6),r.uniform(-1.1,1.1),r.uniform(-.4,.6),r.random()) for _ in range(34)];light((-1.8,-2.4,3.2),(0,.3,1.4),200,.4,(.80,.92,1));light((2.,-1.8,1.8),(0,.3,1.4),80,.4,(.4,.7,1));g=[cap((d*.27-.09,-.40,.40),(d*.27+.0,-.40,.40),.0,BLK(),c.head) for d in()]
    def u(p,t): k_.scale=(pops(t,.95),)*3;[(setattr(o,'location',(x+.1*sin(t*3+f*9),y,2.6-2.6*((f+t*.35)%1))),setattr(o,'scale',(.022,)*3 if t>.9 else (.0001,)*3)) for o,x,y,f in F];[setattr(o,'scale',(1,1,.8+.25*sin(t*9+i))) for i,o in enumerate(W)];c.pose(la=(.6,-.25),ra=(.6,-.25),le=1.35,re=1.35,lid=.30+.1*sin(t*2),brow=.05,head=(0,.08*sin(t*3.2),0));c.idle(t);c.mouth('smirk');camh(mix((.4,-2.8,1.5),(0,-2.35,1.68),ease(p)),(0,.35,1.68),25,t,.005)
    return u
def h_talk():
    hull(0);a=arkh((-.46,.6,0),.95,'smirk');c=cap_((.48,.6,0),-.85,'sad',0);D=sweat(c)
    def u(p,t): k=ease(t/1.0);a.pose(la=(1.45,-.22),le=.12,ra=(.9+.15*sin(t*5),.1),re=.8,brow=.12);a.idle(1.);a.talk(t);c.pose(la=(.2,.1),ra=(.2,.1),head=(.25*k,0,0),brow=.35,lean=.05*k);c.idle(1.);drip(D,t);camh(mix((-.5,-2.2,1.5),(.1,-1.9,1.6),ease(p)),(0,.6,1.60),25,t,.007)
    return u
def h_up():
    W_((.012,.020,.045),1.,(.10,.12,.20));w=Sea(amp=.12);e,r=subm(None,.60);light((-4,-3,6),(0,3,1),1300,.8,(.65,.78,1));light((3,8,3),(0,3,1.),300,.8,(1,.70,.45));D=destroyer(None,.42);S_=[(sph((0,0,-9),1,mat('spw',(.80,.88,.95),.6),None,seg=8),i) for i in range(26)]
    def u(p,t): w.set(t);k=ease((t-.05)/.7);e.location=(0,3.,-1.6+1.98*k+.06*sin(t*3));e.rotation_euler=(.03*sin(t*2),-.42*(1-k)-.02,.55);D.location=(-1.3,11.,.12);D.rotation_euler=(0,0,-.3);[(setattr(o,'location',(-1.6+.13*i,2.5+.2*(i%3),-.1+max(0,1.7*(t-.25)*(1+.3*(i%4))-3.2*(t-.25)**2) if t>.25 else -9)),setattr(o,'scale',(.05+.02*(i%3),)*3)) for o,i in S_];camh(mix((.8,-2.7,.7),(.2,-3.,1.3),ease(p)),(0,3,.95),25,t,.02)
    return u
def h_world():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(140)];e,tl,C=geo.earth_globe(0.,20.,hot=(),states=False);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-1,1),(0,0,0),260,1,(1,.72,.45))
    def u(p,t): e.rotation_euler=(0,0,-.9+.75*t);C.rotation_euler=(0,0,.12*t);camh(mix((0,-4.7,.3),(0,-5.6,.1),ease(p)),(0,0,0),25,t,.008)
    return u
# ================================================================ AFTERMATH
def i_bed():
    W_((.012,.018,.045),.7);floor((.12,.07,.04),.8);box((0,2.6,2.2),(9,.1,5),mat('bdw',(.18,.22,.34),.9),None,bev=0);box((.95,2.52,2.05),(.95,.04,1.05),mat('nwn',(.05,.10,.26),.3,emit=.7),None,bev=0);bxs([(.95,2.48,2.05,.05,.05,1.05),(.95,2.48,2.05,.95,.05,.05)],WHT());sph((1.13,2.47,2.32),(.11,.02,.11),mat('mon',(1,.94,.75),.4,emit=3),None,seg=20);e=emp((-.05,1.2,0));box((0,0,.28),(1.35,2.0,.36),OAK(),e,bev=.03);box((0,.98,.72),(1.4,.10,.95),OAK(),e,bev=.04);box((0,0,.52),(1.28,1.9,.22),WHT(),e,bev=.08);c=kid((0,2.0,.80),0,0,'smirk',.9);c.root.rotation_euler=(-1.18,0,0);c.root.location=(-.05,1.10,.58);q=box((-.05,.75,.74),(1.36,1.25,.34),mat('blk',(.55,.20,.12),.9,noise=12),None,bev=.14);sph((-.05,1.98,.98),(.46,.16,.24),WHT());Z=[text('Z',(0,0,0),.17+.05*i,WE(1.4),ext=.004) for i in range(4)];light((-.9,2.2,1.6),(0,1.6,.9),35,.2,(1,.75,.42),'POINT');light((1.4,-.8,3.2),(0,1.3,.8),110,.6,(.5,.68,1))
    def u(p,t): c.pose(lid=1.,la=(.2,.1),ra=(.2,.1));c.idle(1.);q.scale=(1,1,1+.10*sin(t*2.4));[(setattr(z,'location',(.15+.12*i+.05*sin(t*3+i),1.5,1.35+.9*((t*.4+i/4)%1))),setattr(z,'scale',(.4+((t*.4+i/4)%1),)*3)) for i,z in enumerate(Z)];camh(mix((.6,-1.6,2.1),(.1,-1.3,2.3),ease(p)),(0,1.4,1.12),25,t,.005)
    return u
def i_file():
    desk_();e=emp((0,.12,.02));box((0,0,0),(1.25,1.6,.03),mat('fold0',(.55,.42,.22),.8),e,bev=.01);box((.30,.84,0),(.5,.12,.03),mat('fold0'),e,bev=.01);text('TOP SECRET',(0,.30,.02),.165,RED(),e,(0,0,0),.002);T=text('1962',(0,-.18,.02),.30,BLK(),e,(0,0,0),.002);Y=[text(s,(0,-.18,.022),.30,BLK(),e,(0,0,0),.002) for s in('1962','1970','1980','1990','2002')];T.scale=(.001,)*3;light((.5,-1.2,2.4),(0,.1,0),50,.5,(1,.94,.84))
    def u(p,t): k=min(4,int(max(0,t-.25)/.36));[setattr(o,'scale',(1,)*3 if i==k else (.001,)*3) for i,o in enumerate(Y)];e.rotation_euler=(0,0,.06);camh(mix((.3,-1.8,1.95),(0,-1.4,1.9),ease(p)),(0,.12,.05),27,t,.004)
    return u
def j_hist():
    W_((.03,.028,.03),.6);floor((.20,.10,.05),.5);w=OAK();box((0,3.0,2.),(8,.1,4.4),w,None,bev=0);r=random.Random(6);[box((-2.4+.17*i,2.80,z+.0),(.13,.24,r.uniform(.34,.48)),mat('bk%d'%(i%5),[(.36,.06,.04),(.07,.16,.28),(.12,.24,.10),(.44,.30,.10),(.24,.10,.22)][i%5],.7),None,bev=.01) for i in range(29) for z in(.95,1.65,2.35)];bxs([(0,2.8,z,5.4,.34,.05) for z in(.68,1.38,2.08,2.78)],OAK());A=[civ((-.60,.9,0),.75,0,'open',True),civ((.60,.9,0),-.75,1,'open',True)];[[tor((d*.135,-.355,.40),.10,.014,DST(),a.head,(pi/2,0,0)) for d in(-1,1)] for a in A];T=[text(s,(x,.3,2.28),.17,m,ext=.006) for s,x,m in(('VERY CLOSE!',-.52,RG()),('NOT SURE!',.56,Y_(2)))];light((-2,-2.4,3.2),(0,.9,1.3),230,.5,WARM);light((2.2,-1.8,2.6),(0,.9,1.3),110,.5,COOL)
    def u(p,t): f=int(t/.55)%2;[(a.pose(la=(1.5+.4*sin(t*11+i),-.1) if i==f else (.3,.1),ra=(1.5+.4*sin(t*10),-.1) if i==f else (.3,.1),le=.6,re=.6,brow=-.3 if i==f else .2),a.idle(1.),a.talk(t*1.4) if i==f else a.mouth('flat'),setattr(T[i],'scale',(pops(t,.25+.6*i)*(1.12 if i==f else .92),)*3)) for i,a in enumerate(A)];camh(mix((.4,-2.9,1.5),(0,-2.5,1.6),ease(p)),(0,.8,1.58),25,t,.008)
    return u
def j_calm():
    W_((.10,.16,.30),1.,(1,.62,.36));w=Sea(amp=.09);c=arkh((0,1.0,.30),0,'smirk');box((0,1.2,.12),(3.2,1.5,.30),mat('sbm',(.085,.10,.12),.45),None,bev=.06);light((-3,-3.5,4.),(0,1,1.4),520,.6,(1,.78,.52));light((3,5,3),(0,1,1.6),500,.6,(1,.55,.28));T=text('STAYING CALM',(0,.7,2.86),.25,WE(),ext=.01);T2=text('= SUPERPOWER',(0,.7,2.56),.21,Y_(2),ext=.008);K=mat('cpe',(.55,.04,.03),.8);q=[box((0,.27+.03*i,1.02-.13*i),(.66+.07*i,.03,.17),K,c.body,bev=0) for i in range(7)]
    def u(p,t): w.set(t);c.pose(la=(.6,.62),ra=(.6,.62),le=1.75,re=1.75,brow=-.08,head=(-.05,0,0));c.live(t);c.mouth('smirk');[setattr(o,'location',(.02*sin(t*5-i*.6)*i*.25,.27+.05*i+.02*i*sin(t*6-i*.5),1.02-.12*i)) for i,o in enumerate(q)];T.scale=(pops(t,1.3),)*3;T2.scale=(pops(t,2.1),)*3;camh(mix((.4,-2.3,1.1),(0,-2.7,1.45),ease(p)),(0,1,1.76),25,t,.010)
    return u
def k_end():
    hull(1);c=teen((0,.45,0),0,0,'open');D=sweat(c);U=lamp_((0,1.9,2.75),1.);B=[]
    for x,s,col in((-.62,'YES',(.65,.06,.04)),(.62,'NO',(.08,.42,.20))): e=emp((x*.80,-.25,.60));box((0,0,0),(.80,.16,.42),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.27,WE(2),e,ext=.006);B.append(e)
    T=text('YOU?',(0,.3,2.62),.45,Y_(2),ext=.02)
    def u(p,t): U(t);h=math.exp(-abs(t-1.65)*5);[setattr(b,'scale',(pops(t,2.9+.15*i)*(1+.07*sin(t*8+i*pi)),)*3) for i,b in enumerate(B)];T.scale=(pops(t,.2),)*3;c.pose(la=(.5,.3),ra=(2.2+.3*sin(t*14),-.1) if t<2.4 else (.5,.3),le=1.2,re=1.5 if t<2.4 else 1.2,look=(.6*sin(t*4),-.1),brow=.45,head=(0,.06*sin(t*9),0));c.idle(1.);c.wide(1.2);c.mouth('open' if t<2.6 else 'sad');drip(D,t);camh(mix((.3,-3.1,1.5),(0,-2.6,1.5),ease(p)),(0,.3,1.50),25,t,.010+.06*h)
    return u
CUTS=[(0,a_no,'cut'),(1.24,a_alive,'whip'),(3.78,b_globe,'zoom'),(7.38,b_table,'cut'),(11.58,c_sub,'whip'),(13.94,c_navy,'cut'),(15.76,c_torp,'cut'),(19.64,c_size,'cut'),(21.62,d_hell,'whip'),(23.64,d_therm,'cut'),(24.90,d_faint,'cut'),(26.34,d_radio,'cut'),(28.08,d_think,'cut'),(31.40,e_boom,'cut'),(33.05,e_sign,'cut'),(35.54,e_shake,'whip'),(37.80,f_snap,'cut'),(39.25,f_war,'cut'),(41.30,f_ready,'cut'),(43.15,g_three,'cut'),(45.18,g_cap,'whip'),(46.12,g_pol,'whip'),(48.07,g_ark,'whip'),(49.74,g_guess,'zoom'),(52.02,h_no,'cut'),(53.57,h_yell,'cut'),(55.70,h_ac,'whip'),(59.21,h_talk,'cut'),(60.50,h_up,'whip'),(61.50,h_world,'zoom'),(63.43,i_bed,'cut'),(66.54,i_file,'cut'),(69.06,j_hist,'cut'),(71.78,j_calm,'cut'),(75.48,k_end,'whip')]
END=80.4
