"""Episode 15: the fake lawn company that dug into the central bank, Fortaleza 2005. Comedy; the thieves do not win."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
from shots import tree,sandwich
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
def mic_(p): cyl((0,0,0),.03,.22,DST(),p);sph((0,0,.15),.06,mat('mch',(.25,.25,.27),.5,.4),p,seg=16)

def east(loc,rz=0,k=0,mood='flat'):
    """1989 East Berliner: denim / colourful jackets, big hair"""
    col=[(.10,.20,.38),(.55,.12,.30),(.60,.42,.10),(.16,.34,.24),(.34,.14,.40),(.45,.20,.10)][k%6];m=mat('ej%d'%(k%6),col,.8,noise=18);c=Char(loc,rz,'plain',mood,.98,suit=m);H=c.head;h=mat('eh%d'%(k%4),[(.12,.05,.02),(.42,.24,.08),(.03,.02,.015),(.50,.30,.12)][k%4],.6);hair(H,h,1 if k%2 else -1)
    if k%2: sph((0,.13,.26),(.43,.29,.38),h,H)
    cap((0,-.215,.84),(0,-.165,1.1),.055,mat('es%d'%(k%3),[(.85,.82,.72),(.80,.25,.12),(.20,.45,.60)][k%3],.8),c.body);tor((0,0,.62),.28,.02,m,c.body);return c
def scha(loc,rz=0,mood='flat',scale=1.05):
    c=Char(loc,rz,'plain',mood,scale,suit=mat('scs',(.17,.18,.21),.8,noise=14));H=c.head;h=mat('sch',(.40,.38,.35),.6);hair(H,h,1);[sph((d*.34,.06,.32),(.06,.14,.13),h,H) for d in(-1,1)];[tor((d*.135,-.355,.40),.10,.014,DST(),H,(pi/2,0,0)) for d in(-1,1)];cap((-.04,-.37,.41),(.04,-.37,.41),.012,DST(),H);cap((0,-.215,.84),(0,-.165,1.1),.07,WHT(),c.body);cap((0,-.275,.80),(0,-.225,1.08),.026,mat('sct',(.45,.06,.05),.6),c.body);return c
def bguard(loc,rz=0,mood='flat',k=0): return officer_(loc,rz,(.26,.29,.24),(.12,.30,.16),k+3,mood)
def note(p=None,s='NOTE',k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,0),(.40,.012,.54),PAP(),e,bev=0);[box((0,-.008,.10-.07*i),(.30-.04*(i%3),.003,.018),mat('lin',(.25,.24,.22),.9),e,bev=0) for i in range(5)];text(s,(0,-.009,.18),.085,RED(),e,ext=.001);return e
def wallseg(x,p=None,art=False,k=0,h=2.6):
    e=emp((x,0,0),p);m=mat('wl',(.56,.55,.52),.9,noise=5);box((0,0,h/2),(1.17,.20,h),m,e,bev=.015);cyl((0,0,h+.04),.20,1.18,m,e,(0,pi/2,0),v=28);box((0,-.35,.06),(1.17,.9,.12),m,e,bev=.01)
    if art:
        r=random.Random(k);C=[(.95,.22,.12),(.10,.45,.90),(1,.75,.10),(.15,.70,.35),(.85,.20,.60)]
        for j in range(5): x_,z=r.uniform(-.35,.35),r.uniform(.5,2.2);c=mat('gr%d'%((j+k)%5),C[(j+k)%5],.7);sph((x_,-.10,z),(r.uniform(.12,.24),.012,r.uniform(.12,.24)),c,e,seg=20)
    return e
def bwall(y=2.6,n=9,art=False): return [wallseg((i-(n-1)/2)*1.18,emp((0,y,0)),art,i) for i in range(n)]
def night(): W_((.012,.018,.045),.8,(.05,.06,.11));floor((.10,.10,.115),.45)
def lamps(): [(cyl((x,y,1.9),.04,3.8,DST()),box((x,y-.2,3.8),(.20,.5,.08),mat('lpp',(1,.86,.55),.4,emit=6))) for x,y in((-3,3.4),(3,3.4))];light((-3,2.6,3.7),(-1,1.,0),260,.3,(1,.82,.55));light((3,2.6,3.7),(1,1.,0),260,.3,(1,.82,.55))
def tv(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;box((0,.30,0),(1.7,.6,1.25),mat('tvw',(.24,.11,.045),.45,noise=4),e,bev=.05);box((-.17,-.01,0),(1.24,.04,1.04),BLK(),e,bev=.05);s=box((-.17,-.035,0),(1.12,.015,.92),mat('tvs',(.16,.26,.42),.3,emit=.6),e,bev=0);[cyl((.65,-.02,z),.07,.06,STEEL(),e,(pi/2,0,0)) for z in(.35,.13)];[box((.65,-.01,-.15-.07*i),(.22,.02,.025),DST(),e,bev=0) for i in range(4)];[cap((0,.3,.62),(d*.45,.3,1.2),.012,STEEL(),e) for d in(-1,1)];return e
def flat_(c,y=.12): c.root.scale=(c.root.scale[0],c.root.scale[1]*y,c.root.scale[2])
def confroom(bg=True):
    W_((.04,.045,.055),.6);floor((.22,.16,.12),.7);box((0,3.2,3.7),(10,.1,8),mat('cfw',(.55,.50,.40),.9),None,bev=0);bxs([(-4+.8*i,3.12,3.7,.05,.05,7.6) for i in range(11)],mat('cfl',(.42,.36,.27),.8));light((-2,-2.6,4),(0,1,1.2),360,.5,(1,.90,.74));light((2.6,-2,3),(0,1,1.2),170,.5,(.8,.88,1))
def table_(y=.75,w=2.4): box((0,y,.45),(w,.7,.9),mat('tbl',(.32,.17,.08),.5,noise=4),None,bev=.02);[(cap((x,y-.12,.92),(x*.8,y-.02,1.12),.012,DST()),sph((x*.8,y-.02,1.15),.04,BLK(),seg=12)) for x in(-.5,-.3,.3,.5)]
def trabi(p=None,col=(.42,.62,.62)):
    e=emp((0,0,0),p);m=mat('tb%d'%int(col[0]*99),col,.35);w=mat('tbw',(.85,.83,.76),.5);box((0,0,.52),(1.15,2.5,.42),m,e,bev=.12);box((0,.12,.92),(1.0,1.35,.42),w,e,bev=.12);box((0,-.57,.93),(.85,.04,.30),mat('tbg',(.10,.16,.20),.1),e,bev=.02);[(cyl((x,y,.24),.24,.16,BLK(),e,(0,pi/2,0)),cyl((x*1.12,y,.24),.12,.10,STEEL(),e,(0,pi/2,0))) for x in(-.55,.55) for y in(-.8,.8)];[sph((x,-1.24,.56),(.12,.06,.12),mat('hlm2',(1,.92,.65),.2,emit=3.5),e,seg=16) for x in(-.4,.4)];box((0,-1.26,.40),(.6,.03,.10),DST(),e);return e
class Fire:
    """fireworks"""
    def __init__(s,n=4,y=9,seed=2):
        r=random.Random(seed);s.b=[]
        for i in range(n): c=mat('fw%d'%(i%4),[(1,.25,.12),(.25,.7,1),(1,.8,.25),(.4,1,.45)][i%4],.4,emit=7);P=(r.uniform(-3.4,3.4),y,r.uniform(4.6,7.2));s.b.append((P,i*.42+.05,[(sph((0,0,-9),.055,c,seg=6),r.uniform(0,6.28),r.uniform(-1.,1.)) for _ in range(26)]))
    def __call__(s,t):
        for P,t0,L in s.b:
            a=(t-t0)%1.7 if t>t0 else -1
            for o,an,f in L:
                if a<0: o.location=(0,0,-9);continue
                R=1.5*(1-math.exp(-a*3.2));q=math.sqrt(1-f*f);o.location=(P[0]+R*q*cos(an),P[1],P[2]+R*q*sin(an)*1.-.45*a*a);o.scale=(.055*max(.01,1-a/1.6),)*3
class Dust2:
    def __init__(s,n=18,seed=1): r=random.Random(seed);s.o=[(sph((0,0,-9),1,mat('dsw',(.62,.60,.56),1,alpha=.35),seg=12),r.uniform(-1.6,1.6),r.uniform(-.5,.5),r.uniform(.5,1.1)) for _ in range(n)]
    def __call__(s,a,y=0):
        for o,x,b,k in s.o: o.location=(x*(1+.5*a),y+b-.7*a,.2+.6*a*k) if a>0 else (0,0,-9);o.scale=(.12+.38*min(a,1.2)*k,)*3

from shots import vaultdoor,cash
# ---------------------------------------------------------------- cast + sets
GRN=(.10,.42,.13)
SOIL=lambda:mat('soil',(.23,.11,.045),.95,noise=7);LAWN=lambda:mat('lawn',(.13,.50,.09),.95,noise=30)
def crew(loc,rz=0,k=0,mood='smirk'):
    """fake lawn company worker: green overall, cap, moustache on one"""
    c=Char(loc,rz,'plain',mood,1,suit=mat('crw',(.82,.78,.66),.85,noise=14));H=c.head;hair(H,mat('crh%d'%(k%4),[(.05,.03,.02),(.18,.08,.03),(.02,.015,.012),(.30,.17,.06)][k%4],.6),1);g=mat('crg',GRN,.8,noise=12);box((0,-.235,.86),(.30,.05,.30),g,c.body,bev=.03);tor((0,0,.60),.275,.09,g,c.body).scale=(1,.86,1);[cap((d*.13,-.23,1.0),(d*.15,-.10,1.15),.028,g,c.body) for d in(-1,1)];cyl((0,.02,.60),.37,.16,g,H,r2=.31,bev=.04);sph((0,-.36,.55),(.25,.18,.022),g,H);sph((0,-.33,.64),(.09,.03,.06),mat('lgo',(.95,.85,.25),.5,emit=.3),H,seg=14)
    if k%3==1: moust(H)
    return c
def moust(H): [sph((d*.075,-.385,.215),(.10,.03,.035),mat('mst',(.05,.03,.02),.7),H,seg=14) for d in(-1,1)]
def mole(loc,rz=0,k=.62):
    """lucky mascot mole with goggles"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;f=mat('mol',(.10,.075,.07),.9,noise=24);sph((0,0,.52),(.42,.38,.55),f,e);h=emp((0,-.06,1.0),e);sph((0,0,.10),(.40,.38,.36),f,h);sph((0,-.38,.02),(.17,.15,.12),mat('snt',(.75,.38,.36),.7),h);sph((0,-.53,.05),(.065,.05,.05),RED(),h,seg=14);[(tor((d*.15,-.32,.20),.115,.032,G(),h,(pi/2-.12,0,0)),sph((d*.15,-.31,.20),(.10,.04,.10),WHT(),h,seg=18),sph((d*.13,-.35,.20),(.045,.02,.05),BLK(),h,seg=12)) for d in(-1,1)];tor((0,.02,.22),.385,.026,BLK(),h);A=[emp((d*.36,-.06,.72),e) for d in(-1,1)];[(cap((0,0,0),(0,-.28,-.10),.085,f,a),sph((0,-.34,-.10),(.13,.10,.07),mat('snt'),a)) for a in A];[sph((d*.18,-.16,.05),(.14,.22,.06),mat('snt'),e) for d in(-1,1)];cyl((0,0,.42),.31,.13,mat('hlmt',(1,.72,.06),.4),h,r2=.20,bev=.04);return e,h,A
def day(): W_((.30,.55,.92),.9,(1,.88,.70));floor((.46,.44,.41),.9);light((-3,-4,5),(0,1,1.2),640,.6,(1,.90,.74));light((3.5,-3,3),(0,1,1),170,.8,(.6,.8,1))
def bankb(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bkb',(.74,.70,.62),.7,noise=5);g=mat('bkg',(.10,.17,.22),.2);box((0,0,1.7),(3.2,1.2,3.4),m,e,bev=.03);bxs([(-1.2+.6*i,-.62,1.2+.62*j,.34,.05,.40) for i in range(5) for j in range(3)],g,e);[cyl((x,-.80,.55),.10,1.1,m,e) for x in(-.6,-.2,.2,.6)];box((0,-.80,1.16),(1.6,.42,.14),m,e);box((0,-.72,3.10),(2.7,.10,.42),mat('bks',(.05,.12,.28),.5),e,bev=.02);text('CENTRAL BANK',(0,-.78,3.10),.27,WE(1.4),e,ext=.004);return e
def shop(p=None,sign=True,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,1.0),(2.3,1.3,2.0),mat('shp',(.93,.70,.30),.8,noise=5),e,bev=.03);box((0,0,2.08),(2.5,1.5,.16),mat('shr',(.55,.16,.07),.7),e,bev=.03);box((-.55,-.66,.70),(.62,.05,1.3),mat('shd',(.12,.30,.16),.6),e,bev=.02);sph((-.32,-.71,.70),.035,G(),e);box((.50,-.66,1.0),(.85,.05,.62),mat('shw',(.55,.80,.95),.15,emit=.25),e);bxs([(.50,-.69,1.0,.04,.03,.62),(.50,-.69,1.0,.85,.03,.04)],WHT(),e);s=emp((0,-.76,1.66),e);box((0,0,0),(2.1,.07,.44),mat('ssg',GRN,.6),s,bev=.02);text('GRAMA SINTETICA',(0,-.04,.05),.185,WE(1.3),s,ext=.003);text('(FAKE GRASS)',(0,-.04,-.13),.095,Y_(1.4),s,ext=.002);return e,s
def tube_(lit=1.,y1=9):
    """timbered tunnel seen lengthwise, bulbs return as list"""
    W_((.006,.005,.004),.4);so=SOIL();w=mat('tim',(.42,.23,.09),.8,noise=4);[box((d*1.25,3.6,1.1),(.3,11,2.8),so,None,bev=0) for d in(-1,1)];box((0,3.6,-.08),(2.6,11,.16),so,None,bev=0);box((0,3.6,2.42),(2.6,11,.3),so,None,bev=0);box((0,y1,1.1),(2.6,.2,2.6),mat('dkk',(.01,.008,.006),1),None,bev=0);B=[]
    for i in range(6): y=.75+1.35*i;[box((d*1.0,y,1.1),(.14,.16,2.2),w,None,bev=.02) for d in(-1,1)];box((0,y,2.17),(2.15,.18,.16),w,None,bev=.02);o=sph((0,y+.45,2.02),.075,mat('blb%d'%i,(1,.78,.40),.3,emit=7*lit),None,seg=14);cap((0,y+.45,2.08),(0,y+.45,2.27),.012,BLK());B.append((o,light((0,y+.45,1.92),(0,y,0),34*lit,.12,(1,.72,.38),'POINT'),i))
    cap((-.12,.2,2.22),(-.12,8.6,2.22),.014,BLK());return B
def earthcut(y=0.,x0=-3.2,x1=3.2,zt=-1.55,ht=.72):
    """cross section: lawn on top, soil, open tunnel slot between x0 and x1"""
    so=SOIL();box((0,y+1.2,-.10),(16,2.4,.2),LAWN(),None,bev=0);box((0,y+1.25,(zt+ht/2-.2)/2-.0),(16,2.3,abs(zt+ht/2+.2)),so,None,bev=0);box((0,y+1.25,zt-ht/2-2.2),(16,2.3,4.4),so,None,bev=0);box((0,y+2.2,zt),(16,.3,ht+.1),mat('sol2',(.12,.055,.022),.95,noise=6),None,bev=0);r=random.Random(8);[sph((r.uniform(-3.4,3.4),y+.10,z),(r.uniform(.06,.16),.07,r.uniform(.05,.11)),mat('peb',(.42,.36,.30),.9),None,seg=10) for z in [r.uniform(-1.0,-.35) for _ in range(9)]+[r.uniform(-4.0,-2.2) for _ in range(20)]]
def pallet(loc,n=(4,2,5),k=1.,p=None):
    e=emp(loc,p);e.scale=(k,)*3;box((0,0,.05),(1.4,.62,.10),OAK(),e,bev=.01);a=[];b=[]
    for i in range(n[0]):
        for j in range(n[1]):
            for q in range(n[2]): x,y,z=(i-(n[0]-1)/2)*.335,(j-(n[1]-1)/2)*.30,.15+.115*q;a.append((x,y,z,.31,.27,.105));b.append((x,y-.0,z+.001,.08,.276,.108))
    bxs(a,mat('csh2',(.72,.42,.14),.7),e);bxs(b,WHT(),e);return e
def bill(p=None): 
    e=emp((0,0,-9),p);box((0,0,0),(.30,.006,.15),mat('bl5',(.80,.47,.16),.7),e,bev=0);box((0,0,0),(.09,.008,.09),mat('bl6',(.95,.75,.42),.7),e,bev=0);return e
class Bills:
    def __init__(s,n=22,seed=2,y=1.,w=1.6): r=random.Random(seed);s.b=[(bill(),r.uniform(-w,w),r.uniform(-.8,.8)+y,r.random(),r.uniform(3,7)) for _ in range(n)]
    def __call__(s,t,h=3.6,v=.45): [(setattr(e,'location',(x+.18*sin(t*3+f*9),y,h-h*((f+t*v)%1))),setattr(e,'rotation_euler',(t*w,f*6,t*w*.6))) for e,x,y,f,w in s.b]
def vroom(hole=True):
    W_((.012,.014,.02),.5);g=mat('vlt',(.26,.30,.36),.5,.4,noise=4);floor((.20,.22,.25),.5);box((0,3.2,2.2),(9,.2,5),g,None,bev=0);bxs([(-4+1.0*i,3.06,2.2,.05,.06,4.6) for i in range(9)],DST());light((0,-.4,4.),(0,1,.6),330,.5,(.82,.92,1));light((-2.6,-2.4,3),(0,1,1),190,.5,(1,.80,.55))
def hole_(loc,r=.55): cyl((loc[0],loc[1],.012),r,.03,mat('dkk',(.01,.008,.006),1),None,v=28);R=random.Random(3);[box((loc[0]+(r+.04)*cos(i*.483),loc[1]+(r+.04)*sin(i*.483),.05),(R.uniform(.14,.24),R.uniform(.12,.2),R.uniform(.07,.14)),mat('crk',(.36,.38,.40),.9),None,bev=.01,rot=(R.random(),R.random(),R.random()*3)) for i in range(13)]
def guard(loc,rz=0,mood='flat',k=0): return officer_(loc,rz,(.10,.20,.40),(.04,.06,.12),60+k,mood)
def manager(loc,rz=0,mood='flat'): c=civ(loc,rz,4,mood);[tor((d*.135,-.355,.40),.10,.014,DST(),c.head,(pi/2,0,0)) for d in(-1,1)];return c
def dbag(p=None,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('dbg',(.50,.36,.20),.95,noise=16);sph((0,0,.24),(.26,.22,.27),m,e);sph((0,0,.52),(.11,.10,.07),m,e);tor((0,0,.47),.09,.022,OAK(),e);return e
# ================================================================ HOOK
def a_carry():
    B=tube_(1.);A=[crew((-.42,2.3,0),0,1,'open'),crew((.42,2.9,0),0,2,'open')];c=crew((0,1.6,0),0,0,'grin');L=[pallet((0,-.42,-.06),(2,2,7),.60,c.body)];L[0].location=(0,-.44,.62);S_=[dbag(a.elb[1],.75) for a in A];[setattr(b,'location',(0,-.10,-.78)) for b in S_];N=Bills(16,3,.9,.9);light((0,-1.6,1.9),(0,1,1.1),120,.3,(1,.86,.62));T=text('3.5 TONS',(0,.0,1.97),.20,Y_(2),ext=.012)
    def u(p,t): c.walk(t,2.6,.7,la=(1.35,-.18),ra=(1.35,-.18),le=.35,re=.35,brow=.3,lean=-.05);c.idle(1.);c.mouth('grin');c.root.location=(0,2.1-.62*t,.05*abs(sin(t*16)));[(a.walk(t+i*.2,2.6,.7,la=(.9,.1),ra=(.5*sin(t*16),.1),brow=.4),a.idle(1.),setattr(a.root.location,'y',2.9+.7*i-.62*t)) for i,a in enumerate(A)];N(t,2.4,.6);T.scale=(pops(t,.75),)*3;camh(mix((.3,-1.75,.85),(0,-1.9,1.35),ease(p)),(0,1.3,1.28),25,t,.03)
    return u
def a_sleep():
    W_((.012,.018,.05),.8,(.05,.06,.12));floor((.12,.12,.14),.6);b=bankb(None,.92);b.location=(0,2.8,0);E=[(sph((d*.62,2.02,1.95),(.32,.05,.20),WHT(),None,seg=24),cap((d*.62-.30,1.95,1.93),(d*.62+.30,1.95,1.93),.03,BLK())) for d in(-1,1)];m=sph((0,2.0,1.28),(.16,.05,.10),BLK(),None,seg=18);Z=[text('Z',(0,0,0),.26+.05*i,WE(1.6),ext=.006) for i in range(4)];sph((2.0,6,5.2),(.42,.1,.42),mat('mon',(1,.94,.75),.4,emit=3),None);light((-3,-3,4.5),(0,2.8,1.6),520,.6,(.62,.76,1));light((2.4,-2,1.5),(0,2.8,1.),170,.5,(1,.74,.42));T=text('SAT + SUN',(0,.6,.42),.27,Y_(2),ext=.01)
    def u(p,t): m.scale=(.16,.05,.05+.09*abs(sin(t*2.2)));b.scale=(.92,.92,.92*(1+.012*sin(t*4.4)));[(setattr(z,'location',(.5+.18*i+.08*sin(t*3+i),1.9,2.9+1.2*((t*.45+i/4)%1))),setattr(z,'scale',(.4+((t*.45+i/4)%1),)*3)) for i,z in enumerate(Z)];T.scale=(pops(t,1.35),)*3;camh(mix((.7,-3.6,1.1),(0,-3.9,1.7),ease(p)),(0,2.8,1.85),24,t,.008)
    return u
# ================================================================ THE COMPANY
def b_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(-45.,-7.,hot=('Brazil',),states=False);P=geo.ll(-38.5,-3.7,-45.,1.004);q=emp(P,tl);q.rotation_euler=Vector(P).to_track_quat('Z','Y').to_euler();R_=[tor((0,0,.001),.05,.004,Y_(3),q) for _ in range(3)];T=text('FORTALEZA',(0,-1.07,.24),.095,WE(),ext=.001);T2=text('2005',(0,-1.07,-.36),.12,Y_(2),ext=.001);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t): k=ease(t/.7);d=3.4*(1.35/3.4)**k;e.rotation_euler=(0,0,1.7*(1-k));[setattr(o,'scale',(.3+1.4*((t*.9+i/3)%1),)*3) for i,o in enumerate(R_)];T.scale=(pops(t,.6),)*3;T2.scale=(pops(t,.75),)*3;camh((0,-1-d,.02),(0,-k,-.02*k),25,t,.003*d)
    return u
def b_shop():
    day();e,s=shop(None,True,1.05);e.location=(-.35,2.4,0);b=bankb(None,.80);b.location=(2.7,7.5,0);[tree(x,y,1.,random.Random(i)) for i,(x,y) in enumerate(((-2.8,4.6),(-3.4,7.)))];A=[crew((-.85,.75,0),.1,0,'grin'),crew((.15,.65,0),0,1,'grin'),crew((1.0,.8,0),-.1,2,'grin')];rb=[box((-.7*d+.1,.32,.78),(1.4,.02,.10),RED(),None,bev=0) for d in(-1,1)];T=text('GRAND OPENING',(-.1,1.5,2.95),.26,RG(),ext=.01);r=random.Random(5);cf=[(box((0,0,-9),(.07,.01,.05),mat('cft%d'%(i%4),[(1,.3,.2),(.2,.6,1),(1,.8,.2),(.3,.9,.4)][i%4],.6,emit=.5),None,bev=0),r.uniform(-1.8,1.8),r.random()) for i in range(26)]
    def u(p,t): k=ease((t-.75)/.3);[setattr(o,'rotation_euler',(0,(1.1*k)*(1 if i==0 else -1),0)) or setattr(o,'location',((-.7*(-1 if i==0 else 1)+.1)*(1+.35*k),.32,.78-.45*k)) for i,o in enumerate(rb)];[(a.pose(la=(2.7+.3*sin(t*9+i),.2) if t>.75 else (.4,.1),ra=(2.7-.3*sin(t*9+i),.2) if t>.75 else (1.2,-.1)),a.idle(1.),a.mouth('grin')) for i,a in enumerate(A)];[(setattr(o,'location',(x,.6,3.4-3.2*((f+t*.5)%1)) if t>.75 else (0,0,-9)),setattr(o,'rotation_euler',(t*6+f*9,t*5,0))) for o,x,f in cf];T.scale=(pops(t,.8),)*3;camh(mix((.7,-3.3,1.2),(.1,-3.5,1.6),ease(p)),(0,1.4,1.55),24,t,.010)
    return u
def b_grass():
    day();c=crew((0,.5,0),0,1,'grin');r_=emp((0,-.05,1.02));cyl((0,0,0),.22,1.25,LAWN(),r_,(0,pi/2,0),v=28);cyl((.63,0,0),.10,.02,mat('dkk',(.01,.008,.006),1),r_,(0,pi/2,0));g=box((0,-.16,.62),(1.2,.03,.8),LAWN(),None,bev=0);tg=emp((.42,-.30,.98));box((0,0,0),(.46,.02,.24),Y_(1.),tg,bev=.01);text('SALE',(0,-.02,0),.15,BLK(),tg,ext=.002)
    def u(p,t): c.pose(la=(1.25,-.05),ra=(1.25,-.05),le=.3,re=.3,brow=.3,head=(0,.10*sin(t*7),0));c.idle(1.);c.mouth('grin');k=ease(t/.3);g.scale=(1,1,max(.01,k));g.location.z=1.02-.4*k;tg.rotation_euler=(0,.2*sin(t*8),0);camh(mix((.4,-2.3,1.4),(0,-2.0,1.45),ease(p)),(0,.3,1.42),26,t,.008)
    return u
def b_fake():
    day();e,s=shop(None,True,1.05);e.location=(0,2.2,0);U=emp((0,-.70,1.66),e);box((0,0,0),(2.1,.05,.44),mat('dk2',(.05,.05,.06),.6),U,bev=.02);text('DIGGING LOL',(0,-.03,0),.23,RG(),U,ext=.003);[(cap((.95+.14*i,1.35,.02),(1.12+.14*i,1.42,1.3),.025,OAK()),box((.95+.14*i,1.34,.10),(.20,.03,.26),STEEL(),None,bev=.02)) for i in range(2)];c=crew((-.72,.6,0),.15,0,'smirk');e2,h,A=mole((.62,.5,0),-.1,.66)
    def u(p,t): k=min(1,max(0,(t-1.15)/.35))**2;s.rotation_euler=(0,1.35*k-.12*math.exp(-max(0,t-1.5)*5)*sin(t*20)*(t>1.5),0);s.location=(-.0-.55*k,-.80,1.66-.62*k);c.pose(ra=(.4,.1),la=(2.2,-.35) if t>1.35 else (.4,.1),le=1.7 if t>1.35 else .4,head=(0,.1*(t>1.35),0),look=(.5,.3));c.idle(1.);c.wide(1.+.2*(t>1.2));c.mouth('smirk' if t<1.2 else 'sad');h.rotation_euler=(0,.10*sin(t*6),.2*sin(t*3));[setattr(a,'rotation_euler',(-.5-.3*sin(t*9+i),0,0)) for i,a in enumerate(A)];camh(mix((.4,-2.9,1.4),(0,-2.6,1.6),ease(p)),(0,1.2,1.42),25,t,.008+.05*math.exp(-abs(t-1.5)*9))
    return u
# ================================================================ THE TUNNEL
def dig_(x,z,k=.40,i=0): c=crew((x,.55,z),-pi/2+.35,i,'grin');c.root.scale=(k,)*3;s=emp((0,-.05,-.30),c.elb[1]);cap((0,0,.25),(0,0,-.65),.03,OAK(),s);box((0,0,-.78),(.26,.05,.32),STEEL(),s,bev=.02);return c
def c_dig():
    W_((.30,.55,.92),.9,(1,.88,.70));earthcut();e,s=shop(None,True,.62);e.location=(-.72,1.0,0);light((-3,-5,4),(0,0,-.6),900,.7,(1,.90,.74));light((0,-3,-2.2),(0,.6,-1.5),190,.5,(1,.72,.40));F=box((3,.9,-1.55),(6,1.9,.84),SOIL(),None,bev=0);c=dig_(-.5,-1.90);sh=box((-1.05,.55,-.72),(.52,.9,1.45),mat('dkk',(.01,.008,.006),1),None,bev=0);sh.location.y=-.0+.45;lad=[box((-1.05,-.02,-.20-.22*i),(.36,.03,.04),OAK(),None,bev=0) for i in range(7)];[box((-1.05+d*.18,-.02,-.80),(.04,.03,1.6),OAK(),None,bev=0) for d in(-1,1)];r=random.Random(1);D=[(sph((0,0,-90),.04,mat('clod',(.40,.20,.09),.95),None,seg=8),r.random(),r.uniform(.3,1.2)) for _ in range(16)];cal=emp((.92,-.3,.92));box((0,0,0),(.78,.04,.62),PAP(),cal,bev=.01);box((0,-.02,.24),(.78,.02,.16),RED(),cal,bev=0);M=[text('MONTH %d'%(i+1),(0,-.04,-.05),.155,BLK(),cal,ext=.002) for i in range(3)]
    def u(p,t): x=-.75+.95*p;F.location.x=x+3.28;c.root.location.x=x;c.pose(ra=(1.2+.8*sin(t*13),-.1),la=(1.2+.6*sin(t*13),-.1),re=.5,le=.5,lean=.15+.1*sin(t*13));c.idle(1.);c.mouth('grin');[setattr(o,'location',(x+.2-v*((t*2.2+f)%1),-.05,-1.75+.9*((t*2.2+f)%1)-1.1*((t*2.2+f)%1)**2)) for o,f,v in D];i=min(2,int(p*3));[setattr(o,'scale',(1,)*3 if j==i else (.001,)*3) for j,o in enumerate(M)];cal.scale=(pops(t,.9),)*3;camh(mix((-.3,-3.9,-.2),(-.2,-3.3,-.5),ease(p)),(-.2,.3,-.62),25,t,.010)
    return u
def c_len():
    W_((.30,.55,.92),.9,(1,.88,.70));earthcut();e,s=shop(None,True,.50);e.location=(-2.1,1.0,0);b=bankb(None,.46);b.location=(2.2,1.1,0);light((-3,-6,4),(0,0,-.6),1500,.9,(1,.90,.74));light((0,-3,-2.2),(0,.6,-1.5),260,.8,(1,.72,.40));y=Y_(2.2);h=cap((-2.1,-.10,-1.55),(2.1,-.10,-1.55),.025,y);A=text('80 M',(0,-.2,-2.42),.62,Y_(2),ext=.012);B=text('4 M DEEP',(.0,-.2,-.68),.34,WE(2),ext=.01);v=cap((-1.35,-.10,-.02),(-1.35,-.10,-1.2),.025,WE(2));c=dig_(-2.,-1.90,.40,1)
    def u(p,t): k=ease(t/.8) or .001;c.root.location.x=-2.1+3.9*p;c.walk(t,3.2,.7,la=(.9*sin(t*18),.1),ra=(-.9*sin(t*18),.1));c.root.rotation_euler=(0,0,pi/2-.25);c.idle(1.);A.scale=(pops(t,.3),)*3;B.scale=(pops(t,1.2),)*3;camh(mix((-.6,-7.6,-.3),(0,-7.9,-.6),ease(p)),(0,.3,-.62),25,t,.012)
    return u
def c_street():
    W_((.30,.55,.92),.9,(1,.88,.70));earthcut();box((0,.75,.012),(16,1.2,.04),mat('asp',(.08,.08,.09),.7),None,bev=0);bxs([(-5+.9*i,.75,.04,.42,.05,.01) for i in range(13)],WHT());light((-3,-5,4),(0,0,-.2),1000,.7,(1,.90,.74));light((0,-3,-2.2),(0,.6,-1.5),190,.5,(1,.72,.40));V=[]
    for i,(x,y,cl) in enumerate(((0,.45,(.85,.20,.10)),(2.4,1.05,(.95,.70,.10)),(-2.6,.45,(.12,.40,.75)),(4.6,.45,(.20,.55,.25)))): e=trabi(None,cl);e.scale=(.56,)*3;V.append((e,x,y,1 if y<.8 else -1))
    [box((-3+1.5*i,2.0,1.1+.3*(i%2)),(1.3,.5,2.2+.6*(i%2)),mat('bd%d'%(i%3),[(.80,.52,.38),(.65,.70,.75),(.88,.76,.52)][i%3],.8),None,bev=.02) for i in range(5)];c=dig_(.10,-1.90,.46,2);c.root.rotation_euler=(0,0,0);H=text('BEEP BEEP',(.1,-.3,1.55),.27,RG(),ext=.01);S_=text('SHHH',(.55,-.2,-1.20),.22,WE(1.8),ext=.008)
    def u(p,t): [(setattr(e,'location',(((x+d*3.1*t+4.5)%9)-4.5,y,.03+.015*abs(sin(t*24+i)))),setattr(e,'rotation_euler',(0,0,pi/2*d))) for i,(e,x,y,d) in enumerate(V)];c.pose(ra=(2.35,-.42),re=1.5,la=(.3,.1),head=(-.12,0,0),look=(0,.7),brow=.4);c.idle(1.);c.wide(1.2);c.mouth('flat');H.scale=(pops(t,.3)*(1+.1*sin(t*16)),)*3;S_.scale=(pops(t,.95),)*3;camh(mix((.4,-3.9,.2),(0,-3.4,-.35),ease(p)),(0,.4,-.48),25,t,.014)
    return u
def d_fancy():
    B=tube_(0);c=crew((0,1.5,0),0,1,'grin');light((0,-1.6,1.9),(0,1.4,1.1),75,.3,(1,.86,.62));e2,h,A=mole((.62,1.1,0),-.35,.52);T=[text(s,(0,.0,1.98),.19,Y_(2),ext=.01) for s in('WOOD','LIGHT')]
    def u(p,t):
        for o,l,i in B: on=t>2.40+.10*i;emis(o.data.materials[0],7 if on else .05);l.data.energy=34*on
        c.pose(la=(1.5+.2*sin(t*5),.55),ra=(.4,.1) if t<2.4 else (2.6,.3),brow=.3,head=(0,.08*sin(t*5),.2*sin(t*2)));c.live(t);c.mouth('grin');h.rotation_euler=(-.1,.1*sin(t*5),0);[setattr(a,'rotation_euler',(-.6-.3*sin(t*8+i),0,0)) for i,a in enumerate(A)];[setattr(o,'scale',((pops(t,x) if a_<t<b_ else .001),)*3) for o,x,a_,b_ in((T[0],1.45,1.4,2.36),(T[1],2.42,2.38,9))];camh(mix((.35,-2.0,1.1),(0,-1.75,1.38),ease(p)),(0,1.4,1.32),25,t,.008)
    return u
def d_ac():
    B=tube_(1.);c=crew((0,1.35,0),0,0,'smirk');light((0,-1.6,1.9),(0,1.4,1.1),110,.3,(.75,.90,1));B[0][0].location.z=-5;B[0][1].data.energy=0;k_=emp((0,1.75,1.98));box((0,0,0),(1.15,.30,.34),WHT(),k_,bev=.05);box((0,-.155,-.08),(.95,.02,.06),DST(),k_,bev=0);sph((.45,-.16,.08),.022,GG(),k_,seg=10);W=[tube([(-.40+.27*i+.05*sin(j*1.3+i),-.18-.05*j,-.20-.08*j) for j in range(6)],.012,mat('air',(.6,.9,1),.2,emit=1.5),k_) for i in range(4)];[(cyl((d*.15,-.375,.40),.115,.03,BLK(),c.head,(pi/2,0,0),v=24)) for d in(-1,1)];cap((-.05,-.385,.42),(.05,-.385,.42),.018,BLK(),c.head)
    def u(p,t): c.pose(la=(.6,.6),ra=(.6,.6),le=1.8,re=1.8,head=(-.12,.10*sin(t*4),0));c.idle(1.);c.mouth('smirk');[setattr(o,'scale',(1,1,.8+.25*sin(t*9+i))) for i,o in enumerate(W)];camh(mix((.3,-1.9,1.2),(0,-1.5,1.45),ease(p)),(0,1.4,1.52),25,t,.006)
    return u
def d_bro():
    W_((.10,.07,.05),.7);floor((.26,.15,.08),.7);box((0,2.4,2.4),(9,.1,5),mat('rmw',(.62,.36,.22),.9),None,bev=0);c=teen((-.15,.6,0),0,1,'sad');D=[(sph((0,0,0),(.022,.02,.034),mat('swt',(.55,.78,1),.05,emit=.2),c.head,seg=10),j) for j in range(3)];f=emp((.72,.15,.55));cyl((0,0,-.28),.12,.5,STEEL(),f);tor((0,-.02,.10),.24,.018,STEEL(),f,(pi/2,0,0));bl=emp((0,-.02,.10),f);[box((.11*cos(a),0,.11*sin(a)),(.17,.015,.07),mat('fnb',(.3,.6,.9),.4),bl,bev=0,rot=(0,-a,0)) for a in(0,2.09,4.19)];T=text('38°C',(0,1.2,2.62),.42,RG(),ext=.015);light((-2,-2.6,3.4),(0,.6,1.2),260,.5,(1,.74,.42));light((2.2,-1.8,2.4),(0,.6,1.2),90,.5,(1,.55,.3))
    def u(p,t): bl.rotation_euler=(0,t*5,0);c.pose(la=(.2,.1),ra=(1.9+.5*sin(t*17),-.2),re=1.6,head=(.05,.12*sin(t*2),-.2),lid=.4,brow=.4,look=(.4,-.2));c.idle(1.);c.mouth('sad');[setattr(o,'location',((-.30,.30,.24)[j],-.24,.58-.34*((t*.8+j*.37)%1))) for o,j in D];T.scale=(pops(t,.55),)*3;camh(mix((.3,-2.5,1.4),(0,-2.1,1.5),ease(p)),(0,.5,1.50),26,t,.006)
    return u
def e_bags():
    day();e,s=shop(None,True,1.05);e.location=(.1,2.6,0);A=[crew((-1.5+.95*i,.95+.1*i,0),pi/2-.55,i,'smirk') for i in range(3)];[(lambda b:(setattr(b,'location',(0,-.08,-.90))))(dbag(a.elb[1],.95)) for a in A];P=[dbag(None,1.) for _ in range(7)];[setattr(b,'location',(1.05+.35*(i%3)-.17*(i//3),1.5,.42*(i//3))) for i,b in enumerate(P)]
    def u(p,t): [(a.walk(t+i*.23,1.9,.6,la=(.3,.1),ra=(.5+.1*sin(t*12),.15),brow=.05,look=(-.5,0)),a.idle(1.),a.mouth('smirk'),setattr(a.root.location,'x',-1.6+.95*i+.55*t)) for i,a in enumerate(A)];camh(mix((.5,-3.1,1.2),(0,-2.9,1.5),ease(p)),(0,1.1,1.25),25,t,.012)
    return u
def e_nobody():
    day();e,s=shop(None,True,1.05);e.location=(.55,3.4,0);n=civ((-.62,.7,0),.55,3,'flat',True);c=crew((.62,.8,0),-.35,1,'smirk');b=dbag(None,1.15);b.location=(1.0,.35,0);b2=dbag(None,1.);b2.location=(.35,.30,0);[cap((-1.6+.2*i,.25,0),(-1.6+.2*i,.25,.55),.03,WHT()) for i in range(7)];Q=text('?',(-.62,.6,2.32),.42,Y_(2),ext=.02);O=text('OK COOL',(-.45,.5,2.42),.24,GG(),ext=.01);N=[text(x,(0,0,0),.22,WE(1.4),ext=.005) for x in('LA','LA')]
    def u(p,t): a=t>1.55;n.pose(la=(1.5,-.1) if not a else (.5,.5),le=.3 if not a else 1.7,ra=(.2,.1) if not a else (.5,.5),re=.1 if not a else 1.7,brow=.35 if not a else 0,look=(.6,-.2),head=(0,.12*a,0));n.live(t);n.mouth('flat' if not a else 'smirk');c.pose(la=(.5,.35),ra=(.5,.35),le=1.4,re=1.4,look=(.3*sin(t*3),.8),head=(-.12,.10*sin(t*5),0));c.idle(1.);c.mouth('open' if int(t*4)%2 else 'smirk');Q.scale=(pops(t,.3) if not a else .001,)*3;O.scale=(pops(t,1.6),)*3;[(setattr(o,'location',(.75+.25*i+.05*sin(t*6),.5,1.95+.55*((t*.6+i*.5)%1))),setattr(o,'scale',(.5+.5*((t*.6+i*.5)%1),)*3)) for i,o in enumerate(N)];camh(mix((.4,-2.8,1.4),(0,-2.5,1.55),ease(p)),(0,.7,1.48),25,t,.008)
    return u
# ================================================================ THE VAULT
def f_break():
    vroom();[pallet((x,2.3,0),(3,2,6),1.05) for x in(-1.35,1.35)];pallet((0,2.7,0),(3,2,8),1.05);hl=emp((0,0,0));cyl((0,.6,.012),.55,.03,mat('dkk',(.01,.008,.006),1),hl,v=28);r=random.Random(3);R_=[(box((0,0,-9),(r.uniform(.16,.34),r.uniform(.14,.28),r.uniform(.08,.15)),mat('crk',(.36,.38,.40),.9),None,bev=.01),r.uniform(0,6.28),r.uniform(.5,1.),r.uniform(2.6,4.4)) for _ in range(18)];D=Dust2(9,3);c=crew((0,.6,-2.2),0,0,'open');ck=[emp((0,.6,.008)) for _ in range(6)];[cap((0,0,0),(.62*cos(a),.62*sin(a),0),.014,BLK(),e) for e,a in zip(ck,(.3,1.5,2.6,3.7,4.9,5.7))];W=text('CRACK!',(0,.3,2.5),.42,RG(),ext=.015)
    def u(p,t):
        a=t-1.25;[setattr(o,'scale',(max(.001,min(1,t/1.0)),)*2+(1,)) for o in ck];hl.scale=(1,1,1) if a>0 else (.001,)*3
        for o,an,v,z in R_: q=max(0,a);h=z*q-4.9*q*q;o.location=((.45+v*min(q,.9))*cos(an),.6+(.45+v*min(q,.9))*sin(an)*.7,max(.06,h)) if a>0 else (0,0,-9);o.rotation_euler=(min(q,.9)*6,min(q,.9)*5,an)
        D(max(0,a)*.55,1.7);k=ease((a-.15)/.35);c.root.location.z=-2.2+1.35*k;c.pose(la=(2.6,.5),ra=(2.6,.5),le=.4,re=.4,brow=.4);c.idle(1.);c.mouth('grin');hid(c.root,k<.02) if False else None;W.scale=(pops(t,1.27),)*3 if a<.9 else (.001,)*3;camh(mix((.4,-2.7,1.9),(0,-2.5,1.6),ease(p)),(0,.8,1.0),25,t,.01+.02*(t<1.25)*t+.10*math.exp(-abs(a)*7))
    return u
def f_vault():
    vroom();hole_((0,.55,0));[pallet((x,y,0),(3,2,n),1.05) for x,y,n in((-1.4,2.3,7),(1.4,2.3,7),(0,2.7,10))];c=crew((0,.55,-.85),0,0,'open');sh=[text('R$',(d*.135,-.40,.40),.17,GG(),c.head,ext=.004) for d in(-1,1)];S_=[sph((0,0,-9),.03,Y_(4),None,seg=6) for _ in range(12)];light((0,1.2,1.4),(0,.5,1.),90,.5,(1,.80,.35))
    def u(p,t): c.pose(la=(2.4,.35),ra=(2.4,.35),le=1.5,re=1.5,brow=.5,head=(0,.05*sin(t*12),0));c.idle(1.);c.wide(1.35);c.mouth('open');[setattr(o,'scale',(pops(t,.35)*(1+.12*sin(t*12)),)*3) for o in sh];[setattr(o,'location',(1.5*cos(i*2.4),1.7,.9+.9*abs(sin(i*1.7+t*2)))) for i,o in enumerate(S_)];camh(mix((.3,-2.3,1.2),(0,-1.5,1.25),ease(p)),(0,.6,1.02),26,t,.010)
    return u
def g_guess():
    W_((.02,.03,.07),.6);floor((.05,.07,.16),.3);B=[]
    for i,(x,n,s) in enumerate(((-.78,1,'$1M'),(0,3,'$10M'),(.78,7,'$70M'))): e=pallet((x,.8,0),(2,2,n),.86);B.append((e,text(s,(x,.4,.45+.10*n+.42),.23,WE(),ext=.006),text('?',(x,.4,.45+.10*n+.80),.30,Y_(2),ext=.01)))
    e2,h,A=mole((0,-.75,0),0,.42);light((-2,-2.8,3.6),(0,.6,1),520,.5,WARM);light((2.4,-2,2.4),(0,.6,1),130,.5,COOL)
    def u(p,t): [(e.__setattr__('scale',(.86*pops(t,.05+.15*i),)*3),setattr(a,'scale',(pops(t,.2+.15*i),)*3),setattr(b,'scale',(pops(t,.9+.15*i)*(1+.1*sin(t*8+i)),)*3)) for i,(e,a,b) in enumerate(B)];h.rotation_euler=(-.1,.12*sin(t*4),.6*sin(t*2.6));[setattr(a,'rotation_euler',(-.9-.2*sin(t*6+i),0,0)) for i,a in enumerate(A)];camh(mix((.3,-3.4,1.4),(0,-3.0,1.3),ease(p)),(0,.5,1.02),25,t,.007)
    return u
def g_pile():
    W_((.02,.03,.07),.6);floor((.05,.07,.16),.3);P=[pallet((x,y,0),(3,2,n),1.05) for x,y,n in((-.75,1.5,9),(.75,1.5,9),(0,1.0,6),(-1.6,2.2,12),(1.6,2.2,12),(0,2.4,14))];c=crew((0,1.0,.80),0,1,'grin');N=Bills(22,4,.9,1.6);T=text('R$ 160,000,000+',(0,.3,3.02),.215,Y_(2),ext=.006);T2=text('= $70,000,000',(0,.3,2.72),.175,WE(),ext=.005);light((-2,-2.8,3.8),(0,1,1),380,.5,(1,.84,.55));light((2.4,-2,2.4),(0,1,1),140,.5,COOL)
    def u(p,t): [setattr(o,'scale',(1.05,1.05,1.05*(ease((t-.04*i)/.3) or .001))) for i,o in enumerate(P)];c.root.location.z=.80*ease(t/.4)+.10*abs(sin(t*9));c.pose(la=(2.6+.4*sin(t*11),.25),ra=(2.6-.4*sin(t*11),.25),head=(0,.18*sin(t*11),0));c.idle(1.);c.mouth('grin');N(t,3.4,.5);T.scale=(pops(t,.6),)*3;T2.scale=(pops(t,2.25),)*3;camh(mix((.4,-3.4,1.2),(0,-3.1,1.5),ease(p)),(0,.9,1.62),25,t,.012)
    return u
def g_used():
    desk_();light((.5,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84));e=emp((0,.10,.05));box((0,0,0),(1.5,.76,.03),mat('bl5',(.80,.47,.16),.7,noise=9),e,bev=.02);box((0,0,.004),(1.36,.62,.03),mat('bl7',(.90,.62,.28),.7),e,bev=.01);sph((0,0,.015),(.24,.25,.03),mat('bl6',(.95,.75,.42),.7),e);[text('50',(x,y,.022),.15,BLK(),e,(0,0,0),.001) for x,y in((-.52,.18),(.52,-.18))];[(cyl((d*.09,.03,.05),.075,.02,BLK(),e,v=20)) for d in(-1,1)];cap((-.03,.04,.055),(.03,.04,.055),.012,BLK(),e);tube([(-.08,-.10,.05),(-.02,-.135,.05),(.08,-.09,.05)],.012,BLK(),e);cr=[cap((-.7+.33*i,-.34,.022),(-.55+.31*i,.34,.022),.006,mat('crs2',(.55,.32,.12),.9),e) for i in range(5)];T=text('NO TRACE',(0,.72,.05),.17,WE(),None,(0,0,0),.004)
    def u(p,t): e.rotation_euler=(0,0,.10*sin(t*6));e.location.z=.05+.4*(1-ease(t/.18));T.scale=(pops(t,.4),)*3;camh(mix((.3,-1.5,2.0),(0,-1.0,2.0),ease(p)),(0,.18,.05),27,t,.005)
    return u
def h_alarm():
    W_((.02,.03,.06),.6);box((0,1.2,1.6),(7,.1,6),mat('alw',(.30,.36,.46),.9),None,bev=0);e=emp((0,.95,1.55));sph((0,0,0),(.56,.26,.56),RG() if False else mat('alb',(.62,.05,.04),.3,.2),e,seg=36);cyl((0,.12,0),.62,.10,DST(),e,(pi/2,0,0),v=36);[cap((d*.20-.10,-.27,.10),(d*.20+.10,-.27,.10),.022,BLK(),e) for d in(-1,1)];m=sph((0,-.25,-.14),(.07,.03,.05),BLK(),e,seg=14);cp=emp((.0,.0,.52),e);lathe([(.40,-.02),(.30,.18),(.10,.42),(.03,.60)],mat('ncp',(.20,.30,.70),.9),cp,24);tor((0,0,0),.36,.06,WHT(),cp);sph((0,0,.62),.08,WHT(),cp);Z=[text('Z',(0,0,0),.20+.04*i,WE(1.6),ext=.005) for i in range(3)];light((-1.8,-2.2,3),(0,1,1.6),170,.4,WARM);light((2,-1.6,1.6),(0,1,1.6),70,.4,COOL)
    def u(p,t): m.scale=(.07,.03,.03+.05*abs(sin(t*4)));e.scale=(1,1,1+.02*sin(t*5));cp.rotation_euler=(0,.12*sin(t*3),0);[(setattr(z,'location',(.55+.15*i,.6,2.0+.8*((t*.6+i/3)%1))),setattr(z,'scale',(.5+.6*((t*.6+i/3)%1),)*3)) for i,z in enumerate(Z)];camh(mix((.3,-2.1,1.6),(0,-1.8,1.7),p),(0,1,1.72),26,t,.005)
    return u
def h_bank():
    vroom();box((0,.55,.45),(2.0,.6,.9),OAK(),None,bev=.03);c=guard((0,1.05,0),0,'smirk');cu=emp((0,-.10,-.42),c.elb[1]);cyl((0,0,0),.09,.17,WHT(),cu,bev=.02);tor((.10,0,0),.05,.015,WHT(),cu,(pi/2,0,0));M=box((-.55,.45,1.16),(.62,.06,.46),BLK(),None,bev=.03);sc=box((-.55,.412,1.16),(.54,.01,.38),mat('sc0',(.12,.35,.20),.3,emit=.9),None,bev=0);text('ALL GOOD',(-.55,.40,1.16),.095,WE(1.6),None,ext=.001);x=vaultdoor(emp((1.7,2.95,1.35)),.8) if False else None;T=text('BANK: ZZZ',(0,.6,2.62),.30,Y_(2),ext=.01)
    def u(p,t): c.pose(ra=(1.75+.12*sin(t*5),-.25),re=1.15,la=(.8,-.1),le=.6,head=(0,.12*sin(t*3.4),.15*sin(t*2)),lid=.35,brow=.15);c.live(t);c.mouth('smirk');T.scale=(pops(t,.6),)*3;camh(mix((.4,-2.6,1.5),(0,-2.2,1.55),ease(p)),(0,.8,1.52),25,t,.006)
    return u
# ================================================================ MONDAY
def i_monday():
    vroom();mm=mat('conc',(.22,.25,.31),.75,noise=4);d=emp((-1.05,1.8,1.40));v=emp((1.05,0,0),d);vaultdoor(v);tor((0,1.95,1.40),1.22,.12,DST(),None,(pi/2,0,0));cyl((0,2.05,1.40),1.16,.05,mat('dkk',(.01,.008,.006),1),None,(pi/2,0,0),v=48);m=manager((.55,.4,0),2.55,'smirk');T=text('MONDAY',(0,-.1,2.62),.36,WE(),ext=.012)
    def u(p,t): d.rotation_euler=(0,0,-1.15*ease((t-1.05)/.8));m.pose(la=(1.5+.2*sin(t*8),.0),ra=(.2,.1),le=.3,head=(0,0,.25));m.live(t);T.scale=(pops(t,.1),)*3;camh(mix((.4,-3.0,1.5),(-.2,-2.7,1.5),ease(p)),(0,1.2,1.50),24,t,.008)
    return u
def i_hole():
    vroom();hole_((0,.95,0),.62);[box((x,2.4,.06),(1.4,.7,.12),OAK(),None,bev=.01) for x in(-1.4,1.4)];m=manager((-.85,.75,0),.75,'open');g=guard((.88,.75,0),-.75,'open');cu=emp((0,-.10,-.42),g.elb[1]);cyl((0,0,0),.09,.17,WHT(),cu,bev=.02);b=bill();b.location=(.3,.45,.05);b.rotation_euler=(pi/2,0,.5);T=text('UHM...',(0,.6,2.55),.40,Y_(2),ext=.015);w=[sph((0,0,-9),.035,mat('cof',(.20,.09,.03),.3),None,seg=8) for _ in range(8)];e2,h,A=mole((0,.95,-1.),0,.55)
    def u(p,t): k=ease((t-.55)/.2);[(a.pose(la=(2.3*k,.4),ra=(2.3*k if i==0 else .5,.4),le=1.5*k,re=1.5*k,head=(.30*(1-k)+.12,0,0),brow=.5,look=(0,-.7)),a.idle(1.),a.wide(1+.4*k),a.mouth('open')) for i,a in enumerate((m,g))];T.scale=(pops(t,.7),)*3;z=ease((t-1.05)/.25)-ease((t-1.7)/.2);e2.location.z=-1.+.85*z;h.rotation_euler=(-.2,.15*sin(t*9),0);camh(mix((.3,-2.7,2.0),(0,-2.4,1.8),ease(p)),(0,.8,1.18),25,t,.010+.04*math.exp(-abs(t-.6)*9))
    return u
def j_perfect():
    day();e,s=shop(None,True,1.05);e.location=(0,3.4,0);A=[crew((-.45,.6,0),.35,0,'grin'),crew((.45,.6,0),-.35,1,'grin')];X=[box((0,-.9,1.42),(1.25,.03,.12),RG(),None,bev=.02,rot=(0,d*.75,0)) for d in(-1,1)]
    def u(p,t): f=t<.82;tt=t if f else .82;[(a.pose(**{('ra' if i==1 else 'la'):(2.5+.35*sin(tt*13),-.25*(1 if i else 1)),('la' if i==1 else 'ra'):(.6,.3)},le=.2 if i==0 else 1.2,re=.2 if i==1 else 1.2),a.idle(1.),a.mouth('grin')) for i,a in enumerate(A)];[setattr(o,'scale',(pops(t,.80,12),)*3) for o in X];camh(mix((.3,-2.5,1.4),(0,-2.2,1.5),ease(tt)),(0,.6,1.48),25,tt,.006)
    return u
def j_hard():
    night();[tree(x,y,1.1,random.Random(i)) for i,(x,y) in enumerate(((-2.2,4.),(2.4,4.6),(.3,6.)))];A=[crew((-.52,1.2,0),0,0,'open'),crew((.52,1.25,0),0,1,'open'),crew((0,1.5,0),0,2,'open')];b=emp((0,.55,0));r=random.Random(3);[sph((r.uniform(-.55,.55),0+r.uniform(-.1,.1),r.uniform(.12,.55)),r.uniform(.16,.24),mat('bsh',(.08,.30,.07),.95,noise=18),b,seg=14) for _ in range(16)];cone=light((0,-5,5),(0,1,1),1500,.12,(1,.95,.80),'SPOT',.22);light((0,-2.6,2.6),(0,1,1.2),150,.5,(.55,.68,1));T=text('HIDE!!!',(0,1.,2.62),.40,RG(),ext=.015)
    def u(p,t): aim(cone,(2.4*cos(t*2.6),1.2,1.3));[(a.pose(la=(1.1,-.2),ra=(1.1,-.2),le=1.2,re=1.2,look=(.8*cos(t*2.6),.1),brow=.5,head=(0,.04*sin(t*23+i),0)),a.idle(1.),a.wide(1.3),a.mouth('sad')) for i,a in enumerate(A)];b.location.x=.02*sin(t*40);T.scale=(pops(t,.95),)*3;camh(mix((.5,-2.8,1.3),(0,-2.4,1.45),ease(p)),(0,1,1.42),25,t,.012)
    return u
# ================================================================ CAUGHT
def k_five():
    night();box((0,2.6,2.),(9,.2,4.4),mat('brk',(.36,.15,.09),.9,noise=7),None,bev=0);A=[crew(((i-2)*.56,1.3-.12*abs(i-2)*0,0),0,i,'sad') for i in range(5)];L=light((0,-4,3.2),(0,1.3,1.2),1600,.15,(1,.96,.86),'SPOT',.55);R_=light((-2.6,-1,2.),(0,1.5,1.2),0,.3,(1,.08,.05));B_=light((2.6,-1,2.),(0,1.5,1.2),0,.3,(.08,.25,1));T=text('5 / ???',(0,1.,2.72),.40,WE(),ext=.015);e2,h,M=mole((0,.35,0),0,.55)
    def u(p,t): k=ease(t/.18);f=int(t*6)%2;R_.data.energy=360*f;B_.data.energy=420*(1-f);[(a.pose(la=(2.75*k,.18),ra=(2.75*k,.18),le=.1,re=.1,brow=.45,look=(.3*sin(t*5+i),0),lid=.1),a.idle(1.),a.wide(1.2),a.mouth('sad')) for i,a in enumerate(A)];[setattr(a,'rotation_euler',(1.6*-k-.2,0,0)) for a in M];h.rotation_euler=(-.15,0,.3*sin(t*5));T.scale=(pops(t,1.0),)*3;camh(mix((.4,-3.0,1.5),(0,-2.7,1.5),ease(p)),(0,1.1,1.45),25,t,.010)
    return u
def k_cash():
    W_((.02,.025,.04),.5);floor((.10,.10,.12),.5);box((0,2.6,2.),(9,.2,4.4),mat('plw',(.30,.36,.44),.9),None,bev=0);bxs([(0,2.48,.6+.42*i,9,.03,.03) for i in range(8)],BLK());box((0,.7,.42),(2.2,.9,.84),mat('stt',(.42,.45,.48),.4,.5),None,bev=.03);P=[pallet((x,.7,.84),(2,2,n),.72) for x,n in((-.62,4),(.62,4),(0,6))];g=guard((0,1.75,0),0,'smirk',1);T=text('R$ 5,000,000+',(0,.2,2.42),.24,GG(),ext=.008);light((-2,-2.4,3.4),(0,.8,1.2),270,.5,WARM);light((2.4,-2,2.4),(0,.8,1.2),120,.5,COOL)
    def u(p,t): g.pose(la=(.5,.5),ra=(.5,.5),le=1.6,re=1.6,brow=-.1,head=(0,.05*sin(t*4),0));g.live(t);g.mouth('smirk');[setattr(o,'scale',(.72*pops(t,.05+.1*i),)*3) for i,o in enumerate(P)];T.scale=(pops(t,.35),)*3;camh(mix((.4,-2.8,1.5),(0,-2.4,1.5),ease(p)),(0,.8,1.46),25,t,.006)
    return u
def k_jail():
    W_((.02,.025,.035),.5);floor((.10,.10,.11),.6);box((0,3.6,2.),(9,.2,4.8),mat('jlw',(.30,.32,.34),.9,noise=5),None,bev=0);A=[crew((((i%5)-2)*.58+.28*(i//5%2),1.1+.65*(i//5),0),0,i,'sad') for i in range(15)];b=emp((0,.35,0));[cap((-1.6+.27*i,0,0),(-1.6+.27*i,0,3.4),.035,STEEL(),b) for i in range(13)];[box((0,0,z),(4,.08,.10),STEEL(),b,bev=0) for z in(.25,2.55)];light((0,-2.6,3.4),(0,1.4,1.2),330,.5,(1,.86,.64));light((0,2.9,3.2),(0,1.4,1.4),110,.4,(.5,.7,1))
    def u(p,t): k=min(1,t/.28);b.location.z=3.6*(1-k*k);[(a.pose(la=(1.3,-.05),ra=(1.3,-.05),le=.6,re=.6,brow=.45,head=(.1*sin(t*3+i),0,0)),a.idle(t+i),a.mouth('sad')) for i,a in enumerate(A)];camh(mix((.4,-2.9,1.4),(0,-2.6,1.6),ease(p)),(0,1,1.5),25,t,.008+.06*math.exp(-abs(t-.29)*10))
    return u
def k_never():
    W_((.012,.014,.024),.5);floor((.10,.075,.05),.7);box((0,.9,.06),(1.6,.8,.12),OAK(),None,bev=.01);sp=light((0,.4,4.2),(0,.9,0),420,.2,(1,.90,.66),'SPOT',.55);Q=text('?',(0,.8,1.25),1.1,Y_(2),ext=.04);N=Bills(9,7,.9,1.1);T=text('STILL MISSING',(0,-.1,2.52),.24,RG(),ext=.008);w=[cap((-.7,.5,.14),(-.2,1.1,.14),.004,WHT())];light((-2,-2.4,2.4),(0,.8,1),80,.5,COOL);e2,h,A=mole((.95,.35,0),-.5,.55)
    def u(p,t): Q.rotation_euler=(pi/2,0,.9*sin(t*2.2));Q.location.z=1.25+.06*sin(t*4);N(t,3.2,.28);T.scale=(pops(t,1.05),)*3;h.rotation_euler=(-.1,.15*sin(t*3),.5*sin(t*2.));[setattr(a,'rotation_euler',(-1.2-.1*sin(t*5),0,0)) for a in A];camh(mix((.4,-3.2,1.3),(0,-2.7,1.4),ease(p)),(0,.6,1.32),25,t,.006)
    return u
def l_end():
    B_=tube_(1.);c=crew((-.30,.95,0),.05,1,'smirk');e2,h,A=mole((.52,.75,0),-.1,.66);light((0,-1.9,1.9),(0,.9,1.2),130,.35,(1,.86,.62));B=[]
    for x,s,col in((-.46,'GENIUS',(.10,.50,.22)),(.46,'DUMBEST',(.62,.10,.07))): e=emp((x,-.25,.24));box((0,0,0),(.82,.14,.36),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.08,0),.145,WE(2),e,ext=.005);B.append(e)
    def u(p,t): k=[ease((t-.2)/.12)-ease((t-1.0)/.12),ease((t-1.0)/.12)-ease((t-2.4)/.2)];[setattr(b,'scale',(pops(t,.03)*(1+.13*k[i]*(.6+.4*sin(t*9))),)*3) for i,b in enumerate(B)];c.pose(la=(.5,.5),ra=(.5,.5),le=1.8,re=1.8,head=(0,.10*sin(t*3),.35*(1 if t<1 else -1)*(t<2.4)),brow=.3);c.idle(1.);c.mouth('smirk');h.rotation_euler=(-.1,.15*sin(t*4),0);[setattr(a,'rotation_euler',(-.8-.4*sin(t*8+i*2),0,0)) for i,a in enumerate(A)];camh(mix((.2,-2.9,1.35),(0,-2.5,1.3),ease(p)),(0,.5,1.22),25,t,.007)
    return u
CUTS=[(0,a_carry,'cut'),(2.46,a_sleep,'cut'),(5.10,b_globe,'zoom'),(6.76,b_shop,'cut'),(9.47,b_grass,'whip'),(10.50,b_fake,'cut'),(12.95,c_dig,'zoom'),(16.29,c_len,'cut'),(18.38,c_street,'cut'),(20.90,d_fancy,'whip'),(24.14,d_ac,'cut'),(25.35,d_bro,'cut'),(27.53,e_bags,'whip'),(29.08,e_nobody,'cut'),(32.17,f_break,'cut'),(34.87,f_vault,'cut'),(36.29,g_guess,'zoom'),(38.87,g_pile,'whip'),(42.61,g_used,'cut'),(43.94,h_alarm,'cut'),(44.84,h_bank,'cut'),(46.37,i_monday,'cut'),(48.46,i_hole,'whip'),(50.37,j_perfect,'cut'),(51.51,j_hard,'cut'),(53.88,k_five,'cut'),(55.86,k_cash,'cut'),(57.94,k_jail,'cut'),(59.50,k_never,'cut'),(62.08,l_end,'whip')]
END=66.8
