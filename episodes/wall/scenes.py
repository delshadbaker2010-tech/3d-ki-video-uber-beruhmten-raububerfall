"""Episode 13: a misread note opens the Berlin Wall, 9 November 1989. Comedy about the press conference; the victims of the Wall get a quiet scene."""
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
# ================================================================ HOOK
def a_drop():
    """a wall segment crashes down behind an unaware man"""
    W_((.30,.45,.75),1.,(1,.86,.70));floor((.40,.38,.35),.9);S_=[wallseg((i-3)*1.18,emp((0,2.9,0)),True,i) for i in range(7)];P=S_[3];c=scha((0,-.1,0),0,'smirk');N=note(c.elb[1],'NOTE',.8);N.location=(0,-.12,-.36);D=Dust2(24);light((-4,-5,6),(0,1,1),1100,.8,(1,.90,.76));light((4,-3,4),(0,1,1),260,1,COOL)
    def u(p,t): k=min(1,max(0,(t-.05)/.62));P.rotation_euler=(1.52*k*k,0,0);D(max(0,t-.66),1.2);j=math.exp(-abs(t-.68)*9);c.root.location.z=.22*max(0,math.sin((t-.68)*9))*(.68<t<1.03);a=t>.75;c.pose(ra=(1.4,.05),re=.7,la=(.2,.1) if not a else (2.4,.5),le=.3,head=(0,0,.0 if not a else .9*ease((t-1.)/.2)),brow=.4*a,look=(.6*a,0));c.idle(1.);c.wide(1+.3*a);c.mouth('open' if a else 'smirk');camh(mix((.5,-3.9,1.3),(.1,-3.2,1.5),ease(p)),(0,.6,1.45),24,t,.01+.11*j)
    return u
def a_oops():
    W_((.30,.45,.75),1.,(1,.86,.70));floor((.40,.38,.35),.9);[wallseg((i-3)*1.18,emp((0,2.9,0)),True,i) for i in(0,1,2,4,5,6)];c=scha((0,0,0),0,'flat');T=text('OOPS',(0,.4,2.52),.42,Y_(2),ext=.02);light((-4,-5,6),(0,1,1),1000,.8,(1,.90,.76));light((4,-3,4),(0,1,1),260,1,COOL)
    def u(p,t): c.pose(la=(.5,.5),ra=(.5,.5),le=1.9,re=1.9,head=(0,.08,0),brow=.35,browz=.05,look=(.7 if t<.4 else -.7,0));c.idle(1.);c.wide(1.15);c.mouth('sad');T.scale=(pops(t,.12),)*3;camh(mix((0,-2.0,1.65),(0,-1.5,1.65),p),(0,0,1.72),28,t,.006)
    return u
def a_note():
    desk_();light((.5,-1.2,2.4),(0,.1,0),60,.5,(1,.94,.84));e=emp((0,.12,.02));box((0,0,0),(1.05,1.4,.012),PAP(),e,bev=0);[text(s,(0,.42-.24*i,.012),k,RED() if i<2 else BLK(),e,(0,0,0),.002) for i,(s,k) in enumerate((('READ ME',.17),('FIRST!!!',.17),('STARTS: TOMORROW',.085)))];bxs([(0,-.28-.09*i,.008,.75-.1*(i%3),.02,.003) for i in range(4)],mat('lin',(.25,.24,.22),.9),e);S_=emp((.30,-.42,.03));box((0,0,0),(.62,.20,.006),mat('ywn',(1,.82,.15),.7),S_,bev=0);text('NOT READ',(0,0,.006),.10,BLK(),S_,(0,0,0),.001);S_.rotation_euler=(0,0,.22)
    def u(p,t): z=1.8*(1-min(1,t/.16))**2;e.location.z=.02+z;e.rotation_euler=(0,0,-.08);S_.scale=(pops(t,.72,9),)*3;camh(mix((.3,-1.7,1.9),(0,-1.15,1.75),ease(p)),(0,.08,.05),27,t,.004+.04*math.exp(-abs(t-.17)*9)+.03*math.exp(-abs(t-.86)*9))
    return u
# ================================================================ THE WALL
def b_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(12.6,52.,hot=('Germany',));P=geo.ll(13.40,52.52,12.6,1.004);q=emp(P,tl);q.rotation_euler=Vector(P).to_track_quat('Z','Y').to_euler();R_=[tor((0,0,.001),.016,.0012,Y_(3),q) for _ in range(3)];T=text('BERLIN',(0,-1.03,.075),.036,WE(),ext=.0006);T2=text('1989',(0,-1.03,-.085),.045,Y_(2),ext=.0006);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t): k=ease(t/.95);d=3.4*(.40/3.4)**k;e.rotation_euler=(0,0,-1.6*(1-k));C.scale=(1+.25*k,)*3;[setattr(o,'scale',(.3+1.6*((t*.9+i/3)%1),)*3) for i,o in enumerate(R_)];T.scale=(pops(t,.85),)*3;T2.scale=(pops(t,1.05),)*3;camh((0,-1-d,.02),(0,-k,.008*k),25,t,.003*d)
    return u
def b_wall():
    W_((.22,.24,.28),1.,(.46,.45,.45));floor((.34,.34,.34),.9);bwall(3.4,11);T_=emp((2.3,5.2,0));cyl((0,0,2.2),.45,4.4,mat('wtw',(.50,.49,.46),.9),T_);cyl((0,0,4.8),.85,.9,mat('wtg',(.12,.18,.22),.2),T_,v=8);cyl((0,0,5.35),1.0,.2,mat('wtw'),T_,v=8);A=[east((x,1.3+.3*abs(x),0),pi+r_,i) for i,(x,r_) in enumerate(((-.8,-.1),(0,0),(.85,.1)))];K=light((2.3,4.4,4.9),(0,1.5,0),700,.2,(1,.95,.8),'SPOT',.3);light((-4,-4,6),(0,2,1),700,1.4,(.85,.90,1));T=text('28 YEARS',(0,3.0,3.75),.50,WE(),ext=.015)
    def u(p,t): aim(K,(1.4*sin(t*1.3),1.5,0));[a.pose(head=(-.25,0,.08*sin(t+i))) for i,a in enumerate(A)];T.scale=(pops(t,.12),)*3;camh(mix((.4,-2.6,.9),(0,-3.4,1.5),ease(p)),(0,3,1.9),23,t,.007)
    return u
def b_memo():
    W_((.03,.035,.05),.6);floor((.10,.10,.11),.6);bwall(2.4,7);w=mat('crs',(.80,.80,.78),.7);[(box((x,1.75,.55),(.09,.05,1.1),w),box((x,1.745,.78),(.48,.045,.09),w)) for x in(-.75,0,.75)];wx=mat('wax',(.80,.74,.62),.6);F=[]
    for i,x in enumerate((-.95,-.55,-.2,.22,.6,.95)): h=.16+.07*(i%3);cyl((x,1.35+.12*(i%2),h/2),.05,h,wx);F.append((sph((x,1.35+.12*(i%2),h+.06),(.026,.026,.055),mat('flm',(1,.62,.20),.4,emit=9),seg=8),i));light((x,1.3,h+.25),(0,0,0),5,.1,(1,.62,.28),'POINT')
    [[sph((x+.05*cos(i*2.1),1.55+.04*sin(i*2.1),.07),(.045,.04,.04),WHT(),seg=10) for i in range(3)] for x in(-.38,.40)];light((-2.5,-2,4),(0,1.5,.6),110,.8,(.55,.68,1))
    def u(p,t): [setattr(o,'scale',(.026,.026,.055*(1+.25*sin(t*11+i*1.7)))) for o,i in F];camh(mix((.3,-1.6,1.0),(0,-1.1,.9),ease(p)),(0,1.8,.75),25,t,.004)
    return u
def c_prot():
    night();lamps();A=[east(((i%5-2)*.62+.25*(i//5%2),1.0+.7*(i//5),0),0,i,'open') for i in range(15)];S_=[]
    for i,s in((0,'FREEDOM'),(2,'WE ARE\nTHE PEOPLE'),(4,'NO WALL'),(6,'ENOUGH!')):
        e=emp((0,-.02,-.36),A[i].elb[1]);cyl((0,0,0),.018,1.3,OAK(),e);box((0,.03,-.84),(.72,.03,.36),PAP(),e,bev=.01);L=s.split('\n');[text(q,(0,.075,-.84-.08*(len(L)-1)+.15*j),.12 if len(L)<2 else .105,BLK(),e,(-pi/2,0,0),.002) for j,q in enumerate(L)]
    K=[(sph((0,-.10,-.52),(.03,.03,.05),mat('flm',(1,.62,.20),.4,emit=9),a.elb[0],seg=8),cyl((0,-.10,-.42),.03,.12,WHT(),a.elb[0])) for i,a in enumerate(A) if i%2];light((0,-2.6,2.4),(0,1.2,1.2),230,.6,(1,.76,.48))
    def u(p,t): [(a.pose(ra=(3.05+.12*sin(t*7+i),.05) if i in(0,2,4,6) else (2.4+.5*sin(t*8+i),.1),la=(.9,.0),le=.8),a.idle(1.),a.talk(t*1.2+i*.31)) for i,a in enumerate(A)];camh(mix((.5,-2.9,1.4),(0,-2.7,2.0),ease(p)),(0,1.6,1.75),24,t,.016)
    return u
# ================================================================ THE NOTE
def d_rule():
    desk_();light((.5,-1.2,2.4),(0,.1,0),60,.5,(1,.94,.84));e=emp((0,.12,.012));box((0,0,0),(1.15,1.5,.012),PAP(),e,bev=0);[text(s,(0,.50-.17*i,.01),.12,BLK(),e,(0,0,0),.002) for i,s in enumerate(('NEW','TRAVEL RULE'))];bxs([(0,.12-.1*i,.008,.82-.1*(i%3),.022,.003) for i in range(5)],mat('lin',(.25,.24,.22),.9),e);g=emp((.22,-.46,.022));box((0,0,0),(.62,.26,.003),mat('st_g',(.06,.36,.14),.7),g,bev=0);box((0,0,.002),(.57,.21,.004),PAP(),g,bev=0);text('OK',(0,0,.006),.15,mat('st_g'),g,(0,0,0),.001);g.rotation_euler=(0,0,.15);b=emp((0,0,5));cyl((0,0,.10),.28,.10,OAK(),b).scale=(1.4,.6,1);cyl((0,0,.30),.07,.4,OAK(),b);sph((0,0,.55),.13,OAK(),b)
    def u(p,t): d=t-.95;g.scale=(1,)*3 if d>0 else (.001,)*3;b.location=(.22,-.34,.03+min(2.2,max(0,abs(d)*6-.12)));camh(mix((.3,-1.7,1.9),(0,-1.3,1.8),ease(p)),(0,.08,.05),27,t,.004+.05*math.exp(-abs(d)*12))
    return u
def d_cal():
    W_((.02,.025,.04),.5);box((0,.5,1.5),(9,.1,9),mat('cfw',(.55,.50,.40),.9),None,bev=0);e=emp((0,.40,1.62));box((0,0,0),(1.15,.05,1.35),WHT(),e,bev=.01);box((0,-.03,.52),(1.15,.03,.32),RED(),e,bev=0);text('NOVEMBER',(0,-.05,.52),.145,WE(),e,ext=.002);[text(s,(x,-.03,-.10),.40,BLK(),e,ext=.002) for s,x in(('9',-.30),('10',.28))];R_=tor((.28,-.04,-.08),.25,.022,RG(),e,(pi/2,0,0));T=text('TOMORROW',(.28,-.04,-.47),.115,RED(),e,ext=.002);light((-1.6,-2.2,3),(0,.4,1.6),190,.3,WARM);light((1.8,-2,1),(0,.4,1.6),60,.3,COOL)
    def u(p,t): R_.scale=(pops(t,.25),)*3;T.scale=(pops(t,.45),)*3;camh(mix((.4,-2.2,1.6),(.05,-1.8,1.6),p),(.02,.4,1.6),27,t,.007)
    return u
def d_paper():
    confroom();table_(.9,2.2);F=[box((-.55+.012*((i*7)%5),.85,.93+.045*i),(.52,.62,.042),PAP() if i%3 else mat('fold%d'%(i%2),(.55,.42,.22),.8),None,bev=0,rot=(0,0,.05*((i*5)%7-3))) for i in range(34)];c=civ((.42,1.55,0),-.1,0,'sad',True);sn=emp((-.9,.0,0));m=mat('snl',(.55,.42,.20),.6);sph((0,0,.07),(.20,.07,.06),m,sn);sph((.03,0,.18),(.13,.08,.13),mat('shl',(.55,.22,.08),.5),sn);[cap((-.17,d*.03,.10),(-.23,d*.05,.24),.010,m,sn) for d in(-1,1)];[sph((-.23,d*.05,.25),.02,BLK(),sn) for d in(-1,1)];sn.rotation_euler=(0,0,pi);T=text('POV: GERMAN PAPERWORK',(0,.5,2.78),.145,WE(),ext=.005);W=text('LOADING... 1%',(.38,.52,.60),.115,Y_(1.8),ext=.003)
    def u(p,t): [setattr(o,'hide_render',t<i*.022) for i,o in enumerate(F)];c.pose(la=(1.1,-.1),ra=(1.1+.25*sin(t*9),-.1),le=.5,re=.6,head=(.25+.06*sin(t*3),0,.1),brow=.2,lid=.45);c.idle(1.);sn.location=(-.9+.16*t,-.05,0);T.scale=(pops(t,.8),)*3;camh(mix((.5,-2.9,1.5),(0,-2.5,1.45),ease(p)),(0,.9,1.35),25,t,.007)
    return u
def e_hand():
    confroom();c=scha((.30,.4,0),.1,'flat');o=civ((-1.0,.15,0),1.2,4);N=note(None,'NOTE',.9);T=text('GÜNTER SCHABOWSKI',(-.08,-.55,.42),.125,WE(),ext=.005)
    def u(p,t):
        q=ease((t-.45)/.45);o.root.location.x=-1.55+.55*q-1.2*ease((t-2.3)/.8);o.pose(ra=(1.4,-.1),re=.1,la=(1.45,.2) if t<1.6 else (.2,.1),brow=-.1);o.idle(1.);N.location=mix((-1.1,-.12,1.12),(-.16,-.20,1.15),ease((t-.9)/.35));N.rotation_euler=(0,.1*sin(t*3),0);N.location.x+=-.45*(1-q);c.pose(ra=(.2,.1),la=(1.5,.05) if t>.8 else (.2,.1),le=.6,head=(.10,0,-.35),look=(-.5,-.4),brow=.15);c.live(t);c.mouth('flat');T.scale=(pops(t,2.25),)*3;camh(mix((.5,-2.8,1.5),(0,-2.35,1.55),ease(p)),(-.1,.3,1.4),25,t,.008)
    return u
def e_conf():
    confroom();c=scha((0,.3,0),0,'flat');N=note(c.elb[0],'NOTE',.9);N.location=(0,-.14,-.36);Q=[text('?',(x,.2,z),.40,Y_(2),ext=.02) for x,z in((-.68,2.15),(.70,2.25))];T=text('IT\'S PROBABLY FINE',(0,-.3,.62),.115,WE(),ext=.005)
    def u(p,t): a=ease((t-1.2)/.3);c.pose(la=(1.5-1.0*a,.05),le=.8+.6*a,ra=(.3+.3*a,.1+.4*a),re=.3+1.4*a,head=(.12*(1-a),.12*a,0),brow=.2,browz=.03,look=(0,-.5*(1-a)));c.live(t);c.mouth('smirk' if a>.5 else 'flat');N.rotation_euler=(-1.2,0,.2);[(setattr(o,'scale',(pops(t,.15+.15*i)*(1-a)+.001,)*3),setattr(o,'rotation_euler',(pi/2,.2*sin(t*5+i),0))) for i,o in enumerate(Q)];T.scale=(pops(t,1.25),)*3;camh(mix((.3,-2.4,1.6),(0,-1.95,1.62),ease(p)),(0,.2,1.55),26,t,.007)
    return u
# ================================================================ PRESS CONFERENCE
def f_tv():
    W_((.02,.02,.03),.5);floor((.20,.11,.055),.6);box((0,2.6,2),(9,.1,5),mat('wpp',(.42,.27,.12),.9),None,bev=0);bxs([(-3+.6*i,2.53,z,.22,.02,.22) for i in range(11) for z in(1.1,1.8,2.5,3.2)],mat('wpq',(.60,.36,.12),.9));box((0,1.3,.35),(2.2,.8,.7),OAK(),None,bev=.02);e=tv(None,1.15);e.location=(0,1.0,1.42);c=scha((-.20,.93,.72),0,'flat',.62);flat_(c);B=[text('BLA',(0,0,0),.15,WE(1.5),ext=.003) for _ in range(5)];L=emp((.42,.90,1.80));box((0,0,0),(.28,.01,.12),RG(),L,bev=0);text('LIVE',(0,-.01,0),.085,WE(2),L,ext=.001);light((0,-.6,1.6),(0,1,1.4),45,.5,(.6,.75,1));light((-2,-2,3.4),(0,1,1.2),150,.4,WARM)
    def u(p,t): c.pose(la=(.5,.1),ra=(.7+.2*sin(t*6),.1),re=.8,lid=.3);c.idle(1.);c.talk(t);[setattr(b,'location',(.05+.12*sin(i*2+t)+.10*((t*.8+i/5)%1),.88,1.35+.55*((t*.8+i/5)%1))) for i,b in enumerate(B)];[setattr(b,'scale',(.5+.7*((t*.8+i/5)%1) if (t*.8+i/5)%1<.9 else .001,)*3) for i,b in enumerate(B)];L.scale=(1,1,1) if int(t*3)%3 else (.001,)*3;camh(mix((.4,-2.2,1.5),(-.1,-1.5,1.5),ease(p)),(-.08,1,1.45),26,t,.006)
    return u
def f_sleep():
    confroom();A=[east(((i-1.5)*.66,1.0+.12*(i%2),-.35),0,i+(i>1),'flat') for i in range(4)];[sit(a) for a in A];[box(((i-1.5)*.66,1.2,.12),(.5,.5,.5),DST(),None,bev=.03) for i in range(4)];Z=[text('Z',(0,0,0),.16+.05*(i%3),WE(1.4),ext=.004) for i in range(7)];b=emp((0,0,0),A[2].head);sph((0,-.36,.12),(.10,.10,.10),mat('bub',(.70,.85,1),.05,alpha=.45),b,seg=16)
    def u(p,t):
        for i,a in enumerate(A):
            n=.35+.12*sin(t*2.2+i*1.7);jerk=.5*max(0,sin(t*3.2+i*2)-.9)*10*.3;a.pose(head=(n-jerk*2,.25*(-1)**i,0),la=(.5,0),ra=(.5,0),le=.7,re=.7,lid=.92 if i!=1 else .55+.35*sin(t*5));a.idle(1.);a.mouth('open' if i==2 else 'flat')
        A[3].root.rotation_euler=(0,.9*ease((t-2.6)/.4)**2,0);A[3].root.location=(.99+.35*ease((t-2.6)/.4),1.12,-.35-.35*ease((t-2.6)/.4));b.scale=(.4+.8*abs(sin(t*1.8)),)*3
        for i,z in enumerate(Z): q=(t*.55+i/7)%1;z.location=((i%4-1.5)*.62+.1*sin(t*3+i),.6,1.45+1.1*q);z.scale=(.4+q if q<.9 else .001,)*3
        camh(mix((.8,-2.5,1.35),(-.2,-2.2,1.45),ease(p)),(0,1.,1.12),25,t,.006)
    return u
def g_find():
    confroom();c=scha((0,1.25,0),0,'flat');table_(.65);N=note(c.elb[1],'NOTE',.9);N.location=(0,-.12,-.36);P=[(box((0,0,-9),(.30,.02,.40),PAP(),None,bev=0),i) for i in range(9)];X=text('!',(.55,.9,2.55),.5,Y_(2),ext=.02)
    def u(p,t):
        a=ease((t-.62)/.18);c.pose(la=(1.1+.4*sin(t*22)*(1-a),.0),ra=(1.1-.4*sin(t*20)*(1-a)+1.0*a,.05),le=.8,re=.8-.3*a,head=(.2*(1-a),0,.3*sin(t*9)*(1-a)),look=(0,-.6 if a<.5 else .3),brow=.3*a);c.idle(1.);c.wide(1+.2*a);c.talk(t) if t>1.1 else c.mouth('open' if a>.5 else 'flat');hid(N,a<.5);X.scale=(pops(t,.64),)*3 if t<1.3 else (.001,)*3
        for o,i in P: s=max(0,t-.05-.06*i);o.location=((-.8+.2*i)*(.4+1.2*s),.5-.5*s,1.05+2.6*s-3.6*s*s);o.rotation_euler=(t*7+i,t*4,i)
        camh(mix((.4,-2.5,1.6),(0,-1.9,1.7),ease(p)),(0,1,1.6),25,t,.008)
    return u
def g_leave():
    W_((.02,.02,.03),.5);floor((.20,.11,.055),.6);box((0,3.4,2),(9,.1,5),mat('wpp',(.42,.27,.12),.9),None,bev=0);bxs([(-3+.6*i,3.33,z,.22,.02,.22) for i in range(11) for z in(1.1,1.8,2.5,3.2)],mat('wpq',(.60,.36,.12),.9));A=[east((-.68,1.3,-.25),.08,0),kid((0,1.1,-.12),0,1),east((.68,1.3,-.25),-.08,1)];[sit(a) for a in A];s=mat('sof',(.30,.16,.07),.9,noise=12);box((0,1.55,.25),(2.3,.8,.5),s,None,bev=.08);box((0,1.95,.75),(2.3,.25,.9),s,None,bev=.08);B=emp((0,-.05,0),A[0].elb[1]);sph((0,0,-.42),.05,mat('spn',(.7,.7,.72),.3,.6),B);light((0,-1.2,1.2),(0,1.2,1.1),130,.4,(.55,.72,1));light((-2,-1.6,3.2),(0,1.2,1),110,.4,WARM);T=text('WAIT... WHAT?!',(0,1.2,2.45),.27,Y_(2),ext=.01)
    def u(p,t): a=ease((t-.45)/.12);[(x.pose(la=(.7+1.2*a*(i!=1),.1),ra=(.7,.1),le=.8,re=.8,head=(-.05*a,0,0),brow=.5*a),x.idle(1.),x.wide(1+.35*a),x.mouth('open' if a>.5 else 'flat'),setattr(x.root.location,'z',(-.25 if i!=1 else -.12)+.10*max(0,sin((t-.45)*10))*(.45<t<.76))) for i,x in enumerate(A)];T.scale=(pops(t,.55),)*3;camh(mix((.3,-2.1,1.3),(0,-1.5,1.35),ease(p)),(0,1.2,1.35),25,t,.006+.03*math.exp(-abs(t-.5)*9))
    return u
def h_when():
    confroom();c=east((0,.4,0),0,2,'flat');A=[east((x,1.6,-.3),0,i,'flat') for i,x in((0,-.95),(3,.95))];T=text('WHEN?',(0,.3,2.62),.46,WE(),ext=.02);mic_(emp((0,-.06,-.40),c.elb[0]))
    def u(p,t): c.pose(ra=(2.95*ease(t/.2),.08),re=.05,la=(1.2,-.1),le=.9,head=(0,.05,0),brow=.35);c.live(t);c.talk(t) if .7<t<1.4 else c.mouth('flat');[(a.pose(lid=.9 if t<.9 else 0,head=(.35 if t<.9 else 0,0,0)),a.idle(1.)) for a in A];T.scale=(pops(t,.98,9),)*3;camh(mix((.4,-2.4,1.5),(0,-1.9,1.65),ease(p)),(0,.4,1.7),25,t,.007)
    return u
def h_flip():
    confroom();c=scha((0,.6,0),0,'flat');N=note(None,'NOTE',.95);s=mat('swt',(.55,.78,1),.05,emit=.2);D=[(sph((0,0,0),(.022,.02,.034),s,c.head,seg=10),j) for j in range(3)];E=text('UHHH...',(0,.4,2.62),.32,Y_(2),ext=.012)
    def u(p,t): f=ease((t-1.15)/.35)-ease((t-1.75)/.3);N.location=(0,.02,1.13+.04*sin(t*9));N.rotation_euler=(-.35,0,pi*f);c.pose(la=(1.35,-.12),ra=(1.35,-.12),le=.45,re=.45,head=(.14,0,.05*sin(t*7)),look=(.5*sin(t*9),-.6),brow=.35,browz=.03);c.idle(1.);c.mouth('sad' if t>1.1 else 'flat');[setattr(o,'location',((-.30,.30,.24)[j],-.24,.58-.34*((t*.8+j*.37)%1))) for o,j in D];E.scale=(pops(t,.35),)*3;camh(mix((.3,-2.0,1.55),(0,-1.45,1.6),ease(p)),(0,.5,1.62),26,t,.006)
    return u
def h_now():
    W_((.05,.008,.006),.8);c=scha((0,.3,0),0,'flat');light((-1.2,-2.2,2.8),(0,.2,1.6),130,.25,(1,.75,.55));light((1.8,-1.4,1.6),(0,.2,1.6),90,.25,(1,.25,.15));T=[text(s,(0,-.15,z),k,WE(2),ext=.01) for s,z,k in(('IMMEDIATELY.',2.22,.135),)]
    def u(p,t): c.pose(brow=-.1,look=(0,0),lid=.12);c.idle(1.);c.mouth('open' if t<.5 or .55<t<1.2 and int(t*9)%2 else 'flat');T[0].scale=(pops(t,.08,9),)*3;camh(mix((0,-2.0,1.72),(0,-1.45,1.76),ease(t/1.7)),(0,.2,1.84),27,t,.004+.04*math.exp(-abs(t-.12)*8))
    return u
def h_guess():
    confroom();A=[east((x,.5+.15*abs(x),0),-.1*x,i) for i,x in enumerate((-.72,0,.72))];Q=[text('?',(x,.4,z),.45,Y_(2),ext=.02) for x,z in((-.72,2.3),(0,2.62),(.72,2.3))]
    def u(p,t): [(a.pose(la=(.5,.5),ra=(.5,.5),le=1.7,re=1.7,head=(0,.10*sin(t*3+i),(.7,0,-.7)[i]*(t<.7)),brow=.4),a.idle(t+i),a.wide(1.2),a.mouth('flat')) for i,a in enumerate(A)];[(setattr(o,'scale',(pops(t,.45+.18*i),)*3),setattr(o,'rotation_euler',(pi/2,.2*sin(t*5+i),0))) for i,o in enumerate(Q)];camh(mix((.3,-2.9,1.5),(0,-2.35,1.6),ease(p)),(0,.5,1.6),25,t,.008)
    return u
# ================================================================ RUN
def i_run():
    night();lamps();A=[east(((i%5-2)*.70+.3*(i//5%2),3.0+.95*(i//5),0),0,i,'open') for i in range(15)];C_=[trabi(None,c) for c in((.42,.62,.62),(.80,.62,.30))];light((0,-3,2.6),(0,1.5,1),360,.6,(1,.82,.6))
    def u(p,t): [(a.walk(t+i*.13,3.4,1.0,la=(1.2*sin(t*20+i),.1),ra=(-1.2*sin(t*20+i),.1),le=1.2,re=1.2,lean=.15,brow=.3),a.idle(1.),a.mouth('open'),setattr(a.root.location,'y',3.0+.95*(i//5)-2.1*t),setattr(a.root.location,'z',.08*abs(sin(t*20+i)))) for i,a in enumerate(A)];[(setattr(e,'location',(x,4.2+i-2.7*t,.05*abs(sin(t*22+i)))),setattr(e,'rotation_euler',(0,.03*sin(t*19+i),0))) for i,(e,x) in enumerate(zip(C_,(-2.3,2.3)))];camh(mix((.6,-3.2,.7),(0,-3.0,1.1),ease(p)),(0,1.8,1.35),23,t,.05)
    return u
def booth():
    W_((.03,.035,.045),.6);floor((.18,.16,.14),.6);box((0,3.0,2.2),(9,.1,5),mat('bth',(.36,.42,.34),.9),None,bev=0);light((0,.2,3.4),(0,1,1),180,.3,(1,.92,.72));light((-1.6,-2.8,2.8),(0,.8,1.2),300,.5,(1,.90,.76));light((-2.4,-2,2.6),(0,1,1.2),110,.4,COOL)
def j_tv():
    booth();A=[bguard((-.62,1.1,0),.15,'flat',0),bguard((.62,1.1,0),-.15,'flat',1)];S_=emp((0,-.10,-.42),A[0].elb[1]);sandwich(S_);S_.scale=(.24,)*3;light((0,-1.4,1.3),(0,1,1.4),90,.4,(.55,.72,1));T=text('SAY WHAT NOW',(0,.8,2.62),.25,Y_(2),ext=.01)
    def u(p,t):
        a=ease((t-1.1)/.15);A[0].pose(ra=(1.9-.5*a+.1*sin(t*14)*(1-a),-.25),re=1.1-.3*a,la=(.3,.1),head=(.05,0,.1),brow=.55*a);A[1].pose(la=(.4,.1),ra=(.4,.1),re=1.,le=1.,head=(0,0,.7*sin(t*20)*0+.6*ease((t-1.6)/.15)),brow=.55*a);[(x.idle(1.),x.wide(1+.35*a),x.mouth('open' if a>.5 else 'flat')) for x in A]
        q=max(0,t-1.35);S_.location=(0,-.10-.1*q,-.42);T.scale=(pops(t,1.2),)*3;camh(mix((.3,-2.2,1.6),(0,-1.6,1.7),ease(p)),(0,1,1.65),25,t,.006+.03*math.exp(-abs(t-1.15)*9))
    return u
def j_call():
    booth();c=bguard((0,.6,0),0,'flat',0);handset_(c);N=[text(s,(0,.5,2.60),.30,Y_(2),ext=.012) for s in('CALL #1','CALL #2','CALL #3')];s=mat('swt',(.55,.78,1),.05,emit=.2);D=[(sph((0,0,0),(.022,.02,.034),s,c.head,seg=10),j) for j in range(3)];T=text('HARALD JÄGER',(0,-.4,.50),.20,WE(),ext=.006)
    def u(p,t): i=0 if t<2.45 else 1 if t<3.0 else 2;[setattr(o,'scale',(pops(t,(.9,2.45,3.0)[j],9) if j==i else .001,)*3) for j,o in enumerate(N)];c.pose(ra=(2.05,-.02),re=1.55,la=(1.3+.5*sin(t*13),.4),le=.5,head=(0,.06*sin(t*12),.25*sin(t*3)),brow=.35);c.idle(1.);c.wide(1.15);c.talk(t*1.5);[setattr(o,'location',((-.30,.30,.24)[j],-.24,.58-.34*((t*.8+j*.37)%1))) for o,j in D];T.scale=(pops(t,.35),)*3 if t<2.4 else (.001,)*3;camh(mix((.4,-2.6,1.5),(0,-1.9,1.62),ease(p)),(0,.5,1.55),26,t,.014)
    return u
def handset_(c,side=1): m=BLK();e=emp((side*.40,-.10,.27),c.head,(0,0,side*.35));cap((0,0,.13),(0,-.02,-.15),.030,m,e);sph((-side*.03,0,.17),(.06,.06,.06),m,e);sph((-side*.03,-.06,-.19),(.06,.06,.06),m,e);tube([(0,-.03,-.24),(.03,-.10,-.6),(0,-.2,-1.1)],.012,m,e);return e
def j_boss():
    confroom();c=bguard((0,1.2,0),0,'flat',1);handset_(c);table_(.55,2.);T=text('NO IDEA, BRO',(0,.9,2.62),.27,RG(),ext=.01)
    def u(p,t): c.pose(ra=(2.05,-.02),re=1.55,la=(.6,.55),le=1.9,head=(0,.14,0),brow=.3,browz=.05);c.idle(1.);c.mouth('sad');T.scale=(pops(t,.35),)*3;camh(mix((.3,-2.1,1.6),(0,-1.7,1.65),ease(p)),(0,1,1.65),26,t,.006)
    return u
def barrier(y,x=-1.5):
    e=emp((x,y,1.0));[box((.25+.42*i,0,0),(.42,.09,.13),WHT() if i%2 else RED(),e,bev=0) for i in range(8)];box((-.32,0,0),(.4,.2,.26),DST(),e,bev=.02);box((x,y,.5),(.18,.22,1.0),DST());return e
def k_gate():
    night();lamps();e=barrier(.9);c=bguard((.0,.0,0),0,'sad',0);A=[east(((i%6-2.5)*.56+.25*(i//6%2),1.55+.55*(i//6),0),0,i,'open') for i in range(24)];light((0,-2.6,2.6),(0,.8,1.2),260,.5,(1,.86,.66));T=text('OPEN IT!',(0,1.4,3.0),.46,WE(),ext=.02)
    def u(p,t): [(a.pose(ra=(2.7+.3*sin(t*9+i),.1),la=(2.5+.3*sin(t*8+i*2),.1) if i%2 else (.4,.1)),a.idle(1.),a.talk(t*1.2+i*.29),setattr(a.root.location,'z',.06*abs(sin(t*9+i)))) for i,a in enumerate(A)];c.pose(la=(.7,.4),ra=(.7,.4),le=1.3,re=1.3,head=(0,0,.5*sin(t*5)),brow=.5,look=(.6*sin(t*7),0));c.idle(1.);c.wide(1.2);c.mouth('sad');T.scale=((pops(t,1.7)*(1+.10*abs(sin(t*9)))),)*3;camh(mix((.6,-2.9,1.4),(0,-2.7,1.9),ease(p)),(0,1,1.7),24,t,.022)
    return u
def k_open():
    night();lamps();e=barrier(.9);c=bguard((-.98,.25,0),.35,'flat',0);A=[east(((i%6-2.5)*.56+.25*(i//6%2),1.65+.55*(i//6),0),0,i,'flat') for i in range(18)];light((0,-2.6,2.6),(0,.8,1.2),260,.5,(1,.86,.66))
    def u(p,t): k=ease((t-1.95)/.55);e.rotation_euler=(0,-1.35*k,0);c.pose(ra=(.2,.1),la=(.4+1.9*k,.1),le=.6,head=(.15*(t<1.2),0,0),lid=.5 if t<1.2 else .1,brow=.1);c.idle(1.);c.mouth('flat' if t<1.9 else 'smirk');[(a.pose(ra=(2.9*k+.2,.1),la=(2.7*k+.2,.1),brow=.3*k),a.idle(t+i),a.mouth('grin' if k>.4 else 'flat'),setattr(a.root.location,'z',.16*k*abs(sin(t*9+i)))) for i,a in enumerate(A)];camh(mix(mix((-.7,-1.7,1.55),(-.6,-1.4,1.6),ease(t/1.7)),(.1,-3.1,1.8),ease((t-1.7)/.5)),mix((-.9,.3,1.6),(0,1,1.65),ease((t-1.7)/.5)),24,t,.010)
    return u
def l_hug():
    night();lamps();bwall(3.6,9,True);F=Fire(3,11);A=[(east((-.98,.9,0),pi/2+.35,0,'grin'),east((-.42,.9,0),-pi/2-.35,1,'grin')),(east((.42,1.0,0),pi/2+.35,3,'grin'),bguard((.98,1.0,0),-pi/2-.35,'grin',0))];light((0,-2.6,2.8),(0,.8,1.2),330,.5,(1,.84,.62))
    def u(p,t): F(t);[(a.pose(la=(1.5,-.25),ra=(1.5,-.25),le=.55,re=.55,head=(.05,.15,0)),a.idle(1.),a.mouth('grin'),setattr(a.root.location,'z',.10*abs(sin(t*8+j)))) for j,q in enumerate(A) for a in q];camh(mix((.6,-2.7,1.4),(0,-2.4,1.6),ease(p)),(0,1,1.6),25,t,.010)
    return u
def l_dance():
    night();bwall(2.0,9,True);F=Fire(4,10,5);A=[east(((i-2)*.74,2.0,2.76),0,i,'grin') for i in range(5)];B=[east(((i-2.5)*.7,.7+.1*(i%2),0),pi,i+2) for i in range(6)];light((-3,-3,4.5),(0,1.5,2.6),620,.7,(1,.84,.62));light((3.4,-2,3),(0,1.6,2),260,.7,(.5,.6,1))
    def u(p,t): F(t);[(a.pose(la=(2.7+.4*sin(t*11+i),.2),ra=(2.7-.4*sin(t*11+i),.2),head=(0,.2*sin(t*11+i),0)),a.idle(1.),a.mouth('grin'),setattr(a.root.location,'z',2.76+.18*abs(sin(t*11+i)))) for i,a in enumerate(A)];[b.pose(la=(2.8+.2*sin(t*9+i),.15),ra=(2.8-.2*sin(t*9+i),.15)) for i,b in enumerate(B)];camh(mix((.6,-3.8,1.4),(0,-4.2,1.9),ease(p)),(0,1.8,2.75),24,t,.014)
    return u
def m_one():
    night();g=gate(None,1.15);g.location=(0,8.5,0);F=Fire(5,12,7);A=[east(((i-3)*.62,1.6+.2*(i%2),0),pi,i) for i in range(7)];light((-3,0,1.),(0,7,3),900,.6,(1,.78,.45));light((3,0,1.),(0,7,3),900,.6,(1,.78,.45));light((0,-3,4),(0,1.6,1),200,.7,WARM);T=text('3 OCTOBER 1990',(0,5,5.9),.52,WE(),ext=.015);f=[emp((x,1.2,0)) for x in(-1.6,1.0)];W=[]
    for e in f: cyl((0,0,1.4),.025,2.8,OAK(),e);W.append([box((.45,0,2.6-.2*j),(.86,.02,.2),mat('fl%d'%j,[(.01,.01,.012),(.75,.02,.02),(1,.70,.05)][j],.7),e,bev=0) for j in range(3)])
    def u(p,t): F(t);[a.pose(la=(2.7+.2*sin(t*7+i),.2),ra=(2.7-.2*sin(t*7+i),.2)) for i,a in enumerate(A)];[setattr(o,'rotation_euler',(0,.05*sin(t*5+i),.35*sin(t*4+i))) for i,w in enumerate(W) for o in w];T.scale=(pops(t,.35),)*3;camh(mix((.6,-3.4,2.0),(0,-4.2,2.9),ease(p)),(0,4,2.5),24,t,.010)
    return u
def n_brave():
    night();lamps();A=[east(((i%5-2)*.60+.25*(i//5%2),1.0+.6*(i//5),0),0,i+1,'smirk') for i in range(10)];K=[(sph((0,-.10,-.52),(.03,.03,.05),mat('flm',(1,.62,.20),.4,emit=9),a.elb[0],seg=8),cyl((0,-.10,-.42),.03,.12,WHT(),a.elb[0])) for a in A];light((0,-2.6,2.0),(0,1.,1.2),300,.5,(1,.74,.46))
    def u(p,t): [(a.pose(la=(1.0,.0),le=.8,ra=(.2,.1),brow=-.2,head=(-.05,0,0)),a.live(t+i)) for i,a in enumerate(A)];camh(mix((-.5,-1.6,1.3),(.3,-1.6,1.45),ease(p)),(0,1,1.45),25,t,.008)
    return u
def n_btn():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=scha((-.45,.8,0),.35,'flat');box((.38,.45,.45),(.62,.62,.9),DST(),None,bev=.04);b=emp((.38,.45,.92));cyl((0,0,.06),.20,.12,RG(),b,bev=.03);cyl((.38,.45,.91),.26,.04,mat('yrg',(1,.75,.08),.5));T=text('OPEN WALL',(.38,.12,.62),.10,WE(),ext=.003);O=text('OOPS',(.1,.5,2.55),.40,Y_(2),ext=.015);light((-1.8,-2.6,3.4),(0,.6,1.2),270,.4,WARM);light((2.2,-1.5,2.4),(0,.6,1.2),130,.4,COOL)
    def u(p,t): k=ease((t-1.45)/.12);c.pose(la=(1.55-.45*k,-.30),le=.25,ra=(.2,.1) if t<1.9 else (.5,.5),re=.1 if t<1.9 else 1.8,lean=.10,head=(.10*(1-k),0,.35 if t<1.8 else 0),brow=.1+.4*k,look=(.4 if t<1.8 else 0,-.4*(1-k)));c.idle(1.);c.wide(1+.25*k);c.mouth('sad' if k>.5 else 'smirk');b.location.z=.92-.07*k*(1 if t<1.8 else .3);O.scale=(pops(t,1.75),)*3;camh(mix((.4,-2.7,1.6),(0,-2.2,1.6),ease(p)),(0,.6,1.45),25,t,.006+.05*math.exp(-abs(t-1.55)*10))
    return u
def q_end():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=scha((0,.5,0),0,'flat');B=[]
    for x,L,col in((-.68,('WORST','MEETING'),(.62,.10,.07)),(.68,('BEST','MISTAKE'),(.10,.50,.22))): e=emp((x,-.25,.62));box((0,0,0),(1.02,.16,.52),mat('bt'+L[0],col,.35,emit=.5),e,bev=.05);[text(s,(0,-.09,.10-.20*j),.165,WE(2),e,ext=.005) for j,s in enumerate(L)];B.append(e)
    light((-1.8,-2.6,3.4),(0,.4,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.4,1.3),120,.4,COOL)
    def u(p,t): k=[ease((t-.3)/.12)-ease((t-1.2)/.12),ease((t-1.3)/.12)];[setattr(b,'scale',(pops(t,.03)*(1+.14*k[i]*(.6+.4*sin(t*9))),)*3) for i,b in enumerate(B)];s=-1 if t<1.2 else 1;c.pose(la=(.5,.5),ra=(.5,.5),le=1.8,re=1.8,head=(0,.10*sin(t*3),-.35*s*(t<2.2)),look=(.6*s*(t<2.2),-.3),brow=.3);c.idle(1.);c.mouth('sad' if t<1.2 else 'smirk');camh(mix((.2,-3.9,1.5),(0,-3.5,1.5),ease(p)),(0,.3,1.30),26,t,.007)
    return u
CUTS=[(0,a_drop,'cut'),(1.86,a_oops,'cut'),(2.68,a_note,'cut'),(4.33,b_globe,'zoom'),(6.37,b_wall,'cut'),(9.30,b_memo,'cut'),(11.65,c_prot,'cut'),(14.20,d_rule,'cut'),(16.10,d_cal,'cut'),(17.43,d_paper,'cut'),(20.32,e_hand,'cut'),(23.78,e_conf,'cut'),(25.88,f_tv,'zoom'),(27.95,f_sleep,'cut'),(32.28,g_find,'whip'),(34.85,g_leave,'cut'),(36.82,h_when,'cut'),(38.50,h_flip,'cut'),(41.30,h_now,'cut'),(43.36,h_guess,'cut'),(45.74,i_run,'whip'),(47.38,j_tv,'cut'),(50.10,j_call,'cut'),(53.60,j_boss,'cut'),(55.10,k_gate,'whip'),(58.38,k_open,'cut'),(61.64,l_hug,'whip'),(64.27,l_dance,'cut'),(65.93,m_one,'zoom'),(69.0,n_brave,'cut'),(70.18,n_btn,'cut'),(73.24,q_end,'whip')]
END=76.8
