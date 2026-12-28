"""Episode 16: America versus the entire world (scenario, no nukes). Funny; countries are cartoon characters, no leaders, no real weapons in hands."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
from shots import tree
WE=lambda e=1.6:mat('whe%d'%int(e*10),(1,1,1),.4,emit=e);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);OAK=lambda:mat('oak',(.20,.085,.032),.38,noise=3)
# ---------------------------------------------------------------- cast
def hair0(H,m): sph((0,.055,.43),(.360,.315,.30),m,H,seg=40)      # short hair that stays under a hat
def soldier(loc,rz=0,mood='flat',k=0):
    col=((.19,.18,.10),(.24,.20,.11),(.15,.18,.12))[k%3];m=mat('sld%d'%(k%3),col,.9,noise=18);c=Char(loc,rz,'plain',mood,1,suit=m);H=c.head;hair0(H,mat('soh%d'%(k%3),[(.10,.045,.02),(.34,.19,.06),(.02,.014,.012)][k%3],.5));h=mat('helm',(.11,.13,.07),.55);sph((0,.02,.53),(.42,.44,.30),h,H);cyl((0,.02,.50),.44,.03,h,H,bev=.01);cap((-.20,-.17,1.12),(.20,-.21,.70),.022,LEA(),c.body);tor((0,0,.62),.28,.03,LEA(),c.body).scale=(1,.84,1);return c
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

def sweat(c,n=3): s=mat('swt',(.55,.78,1),.05,emit=.2);return [(sph((0,0,0),(.022,.02,.034),s,c.head,seg=10),j) for j in range(n)]
def drip(D,t): [setattr(o,'location',((-.30,.30,.24)[j%3],-.24,.58-.34*((t*.8+j*.37)%1))) for o,j in D]

# ---------------------------------------------------------------- cast: countries
BLU=(.03,.08,.34);REDC=(.62,.03,.035);WHC=(.86,.86,.86)
JM=lambda n,c:mat('j_'+n,c,.8,noise=16)
C_={'r':REDC,'w':WHC,'g':(.03,.34,.10),'k':(.02,.02,.025),'y':(.90,.58,.04),'b':BLU,'o':(.90,.33,.05),'s':(.20,.50,.85),'u':(.10,.12,.06)}
_pr=[(.45,.12),(.5,.25),(.66,.29),(.85,.29),(1.02,.27),(1.16,.20),(1.22,.10)]
def _rad(z): return float(np.interp(z,[a for a,_ in _pr],[b for _,b in _pr]))
def band(c,z0,z1,m):
    n=6;o=lathe([(_rad(z0+(z1-z0)*i/n)+.012,z0+(z1-z0)*i/n) for i in range(n+1)],m,c.body,sy=.84,smooth=False);[setattr(f,'use_smooth',True) for f in o.data.polygons]
def star(loc,r,m,p=None,rot=(0,0,0)):
    V=[(0,-.012,0)]+[((r if i%2==0 else r*.42)*sin(i*pi/5),0,(r if i%2==0 else r*.42)*cos(i*pi/5)) for i in range(10)];me=bpy.data.meshes.new('st');me.from_pydata(V,[],[(0,1+(i+1)%10,1+i) for i in range(10)]);me.materials.append(m);o=bpy.data.objects.new('st',me);lib.S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=p;return o
def tint(c,k):
    if not k: return
    m=mat('sk%d'%k,[(.86,.50,.34),(.52,.26,.13),(.20,.085,.045),(.72,.42,.24)][k],.45)
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,q in enumerate(o.data.materials):
                if q and q.name=='skin': o.data.materials[i]=m
def shades(H,on=True):
    g=emp((0,0,0),H);m=mat('lens',(.006,.006,.008),.06);[sph((.130*d,-.355,.405),(.118,.022,.090),m,g) for d in(-1,1)];cap((-.04,-.37,.425),(.04,-.37,.425),.013,m,g);[tube([(.24*d,-.33,.43),(.345*d,-.15,.43),(.36*d,.03,.42)],.012,m,g) for d in(-1,1)];hid(g,not on);return g
def usa(loc,rz=0,mood='smirk',gl=False,scale=1.03):
    """America: red-white stripes, blue cap with a star"""
    c=Char(loc,rz,'plain',mood,scale,suit=JM('b',BLU));H=c.head;hair0(H,mat('ush',(.35,.18,.06),.6))
    for i in range(6): band(c,.50+.075*i,.575+.075*i,JM('r',REDC) if i%2==0 else JM('w',WHC))
    b=JM('b',BLU);cyl((0,.02,.61),.375,.19,b,H,r2=.32,bev=.05);sph((0,.02,.67),(.34,.33,.13),b,H);sph((0,-.36,.55),(.27,.20,.025),JM('r',REDC),H);star((0,-.372,.635),.085,mat('stw',(1,1,1),.5,emit=.5),H,(-.25,0,0));c.gl=shades(H,gl);return c
NAT=dict(can=('rwr',0),mex=('gwr',3),ger=('kry',0),fra=('bwr',0),bra=('gyb',1),jpn=('www',0),ind=('owg',1),nga=('gwg',2),chn=('rrr',0),ita=('gwr',0),ken=('krg',2),arg=('sws',0))
def nat(n,loc,rz=0,mood='smirk',scale=.98):
    b,sk=NAT[n];i=list(NAT).index(n);c=Char(loc,rz,'plain',mood,scale,suit=JM(b[0],C_[b[0]]));H=c.head;h=mat('nh%d'%(i%4),[(.03,.02,.015),(.12,.05,.02),(.50,.30,.10),(.012,.010,.010)][i%4 if sk==0 else 3],.55);(hair0 if n in('can','mex') else hair)(H,h);[band(c,z0,z1,JM(k,C_[k])) for (z0,z1),k in zip(((.94,1.13),(.73,.94),(.50,.73)),b)]
    if n in('ind','nga','fra'): sph((0,.12,.24),(.42,.28,.40),h,H)
    if n=='jpn': sph((0,-.225,.84),(.12,.04,.12),JM('r',REDC),c.body)
    if n=='chn': star((0,-.262,.90),.10,mat('sty',(1,.72,.05),.5,emit=.4),c.body)
    if n=='mex': f=mat('strw',(.72,.52,.20),.95,noise=24);cyl((0,0,.57),.66,.035,f,H,bev=.012);tor((0,0,.60),.63,.035,f,H);cyl((0,.02,.74),.30,.32,f,H,r2=.16,bev=.05);tor((0,.02,.62),.30,.03,JM('r',REDC),H)
    if n=='can': m=JM('r',REDC);sph((0,.02,.60),(.375,.36,.22),m,H);tor((0,.0,.52),.352,.055,JM('w',WHC),H);sph((0,.02,.85),.085,JM('w',WHC),H,seg=16)
    tint(c,sk);return c
class World:
    """the Earth as a boxer: real globe with a face, gloves and short legs"""
    def __init__(s,loc=(0,0,0),rz=0,k=.74,mood='smirk',gl=False,lon=-25,arms=True):
        s.loc=loc;s.root=emp(loc,None,(0,0,rz));s.k=k;s.b=emp((0,0,k+.42),s.root);s.b.scale=(k,)*3;e,t,C=geo.earth_globe(lon,14,hot=(),states=False,em=.22);e.parent=s.b;s.g=e;s.c=C;s.f=emp((0,0,0),s.b);s.pu=[];s.br=[];s.lid=[];F=s.f
        for d in(-1,1):
            q=emp((d*.31,-.90,.24),F,(0,0,d*.30));sph((0,0,0),(.235,.13,.27),mat('eyew',(.95,.95,.95),.12),q);P=emp((0,0,0),q);sph((-d*.03,-.095,0),(.13,.05,.14),mat('wir',(.05,.18,.42),.2),P);sph((-d*.03,-.125,0),(.075,.035,.085),BLK(),P);sph((-d*.03+.03,-.150,.045),.022,mat('glint',(1,1,1),.2,emit=1.5),P);s.pu.append(P);l=sph((0,-.005,.30),(.25,.15,.16),mat('wld',(.10,.30,.62),.5),q);s.lid.append(l)
            b=emp((d*.33,-.98,.62),F);cap((-.17*d,0,-.01),(.16*d,.05,.03),.045,mat('hair',(.018,.01,.007),.5),b);s.br.append(b)
        y=-1.0;mm=mat('mouth',(.25,.04,.03),.5);dk=mat('mouthd',(.09,.01,.01),.6);M=s.mo={}
        M['smirk']=[tube([(-.20,y+.02,-.22),(-.05,y-.03,-.30),(.12,y-.03,-.26),(.27,y+.05,-.13)],.034,mm,F)];M['flat']=[tube([(-.18,y+.02,-.25),(-.05,y-.03,-.25),(.05,y-.03,-.25),(.18,y+.02,-.25)],.034,mm,F)];M['sad']=[tube([(-.22,y+.05,-.33),(-.07,y-.02,-.20),(.07,y-.02,-.20),(.22,y+.05,-.33)],.034,mm,F)];M['open']=[sph((0,y+.03,-.27),(.15,.06,.17),dk,F)]
        M['grin']=[tube([(-.30,y+.09,-.12),(-.12,y-.02,-.32),(.12,y-.02,-.32),(.30,y+.09,-.12)],.040,mm,F),tube([(-.24,y+.05,-.15),(-.10,y-.03,-.27),(.10,y-.03,-.27),(.24,y+.05,-.15)],.055,mat('teeth',(.95,.93,.88),.25),F)]
        s.arm=[];s.elb=[];gm=mat('glv',(.75,.03,.025),.3);lm=mat('wlg',(.10,.30,.62),.5)
        for d in(-1,1):
            A=emp((d*(k*.97),0,-.05),s.root);A.location=(d*k*.97,0,k+.38);cap((0,0,0),(d*.05,0,-.26),.075,lm,A);E=emp((d*.05,0,-.26),A);cap((0,0,0),(0,0,-.20),.07,lm,E);cyl((0,0,-.22),.10,.10,WHT(),E,bev=.02);sph((0,-.02,-.38),(.155,.17,.175),gm,E);sph((-d*.11,-.10,-.34),(.07,.08,.10),gm,E);s.arm.append(A);s.elb.append(E)
        s.leg=[]
        for d in(-1,1): L=emp((d*.24,0,.50),s.root);cap((0,0,0),(0,0,-.36),.085,lm,L);sph((0,-.08,-.43),(.13,.22,.085),gm,L);s.leg.append(L)
        s.gl=emp((0,0,0),F);m=mat('lens',(.006,.006,.008),.06);[sph((d*.31,-1.03,.24),(.27,.05,.20),m,s.gl) for d in(-1,1)];cap((-.1,-1.07,.29),(.1,-1.07,.29),.03,m,s.gl);hid(s.gl,not gl);s.mouth(mood);s.pose()
    def mouth(s,m): [setattr(o,'hide_render',k!=m) for k,v in s.mo.items() for o in v]
    def pose(s,la=(1.0,.25),ra=(1.0,.25),le=1.5,re=1.5,rot=(0,0,0),brow=0,browz=0,look=(0,0),lid=.0):
        s.arm[0].rotation_euler=(-la[0],la[1],0);s.arm[1].rotation_euler=(-ra[0],-ra[1],0);s.elb[0].rotation_euler=(-le,0,0);s.elb[1].rotation_euler=(-re,0,0);s.b.rotation_euler=rot
        for b,d in zip(s.br,(-1,1)): b.rotation_euler=(0,brow*d,0);b.location.z=.62+browz
        [setattr(q,'location',(look[0]*.07,0,look[1]*.07)) for q in s.pu];[setattr(l,'location',(0,-.005-.02*lid,.33-.22*lid)) for l in s.lid]
    def bob(s,t,f=5): s.root.location=(s.loc[0],s.loc[1],s.loc[2]+.05*abs(sin(t*f)));s.c.rotation_euler=(0,0,.15*t)
    def talk(s,t): s.mouth('open' if sin(t*15.5)+.5*sin(t*9.3)>-.15 else 'flat')
    def run(s,t,f=1.7): a=sin(t*2*pi*f);s.leg[0].rotation_euler.x=a*.8;s.leg[1].rotation_euler.x=-a*.8;s.root.location=(s.loc[0],s.loc[1],s.loc[2]+.08*abs(cos(t*2*pi*f)))
_pw={}
def pawn(k,loc,s=1.):
    """tiny board-game person; shares its mesh, so hundreds are cheap"""
    try: me=_pw[k];me.name
    except(KeyError,ReferenceError):
        o=lathe([(.001,0),(.17,.0),(.17,.05),(.10,.14),(.07,.30),(.10,.33),(.05,.36),(.10,.41),(.125,.49),(.10,.57),(.05,.61),(.001,.62)],mat('pw%s'%k,C_[k],.5),None,14,smooth=False);[setattr(f,'use_smooth',True) for f in o.data.polygons];me=_pw[k]=o.data;bpy.data.objects.remove(o)
    o=bpy.data.objects.new('pw',me);lib.S.collection.objects.link(o);o.location=loc;o.scale=(s,)*3;return o
def ring_():
    """boxing ring under spot lights"""
    W_((.010,.012,.022),.5);box((0,1.2,-.05),(6,5,.1),mat('mat_',(.30,.38,.52),.9,noise=9),None,bev=0);[cap((-3,3.4,z),(3,3.4,z),.035,mat('rp%d'%i,(REDC,WHC,BLU)[i],.5)) for i,z in enumerate((.7,1.15,1.6))];[(cyl((x,3.4,1.),.09,2.,DST()),box((x,3.28,1.15),(.26,.12,1.1),mat('pad',REDC,.5),None,bev=.05)) for x in(-2.4,2.4)];r=random.Random(2);[pawn(r.choice('rwgkybos'),(r.uniform(-4,4),r.uniform(4.6,8),r.uniform(.1,.6)),1.7) for _ in range(46)];light((0,-1.2,5.),(0,.8,.9),620,.4,(1,.93,.82),'SPOT',1.3);light((-3,-2.4,3),(0,.8,1.2),170,.5,(.4,.6,1));light((3,-2.4,3),(0,.8,1.2),170,.5,(1,.5,.35));light((0,6,6),(0,6,0),260,1,(.6,.7,1))
def daysky(c=(.30,.55,.92)): W_(c,1.,(1,.88,.72));clouds(30,9,6,(.97,.96,.95));light((-4,-5,6),(0,1,1),800,.7,(1,.91,.76));light((4,-3,3),(0,1,1),190,1,(.6,.8,1))
def lawn(c=(.20,.46,.12)): box((0,20,-.05),(60,60,.1),mat('lwn',c,.95,noise=9),None,bev=0)
def jet(p=None,k=1.):
    """generic grey jet, nose toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('jgr',(.36,.40,.45),.45,.2);f=lathe([(.01,-1.5),(.10,-1.15),(.17,-.7),(.21,-.1),(.21,.7),(.14,1.1),(.11,1.15)],m,e,24);f.rotation_euler=(-pi/2,0,0);sph((0,-.62,.15),(.11,.32,.12),mat('cpy',(.05,.09,.14),.05),e,seg=18);cyl((0,1.17,0),.10,.03,mat('jfl',(1,.55,.15),.4,emit=9),e,(pi/2,0,0))
    def tri(V):
        me=bpy.data.meshes.new('w');n=len(V)//2;me.from_pydata(V,[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]);me.materials.append(m);o=bpy.data.objects.new('w',me);lib.S.collection.objects.link(o);o.parent=e
    for d in(-1,1):
        P=[(d*.12,-.45),(d*1.05,.55),(d*1.05,.80),(d*.12,.72)];tri([(x,y,.02) for x,y in P]+[(x,y,-.03) for x,y in P]);P=[(d*.10,.78),(d*.55,1.15),(d*.55,1.32),(d*.10,1.12)];tri([(x,y,.02) for x,y in P]+[(x,y,-.02) for x,y in P]);Q=[(.55,.12),(.95,.62),(1.18,.62),(1.08,.12)];tri([(d*(.16+.10*(z-.1)),y,z) for y,z in Q]+[(d*(.19+.10*(z-.1)),y,z) for y,z in Q]);star((d*.62,.45,.024),.13,mat('stw',(1,1,1),.5,emit=.5),e,(-pi/2,0,0))
    return e
def carrier(p=None,k=1.,col=None,jets=True,det=True):
    """generic aircraft carrier, bow toward +x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('cv%s'%(int(col[0]*99) if col else 'n'),col or (.30,.34,.39),.6);dk=mat('cd%s'%(int(col[0]*99) if col else 'n'),tuple(c*.55 for c in col) if col else (.13,.14,.155),.8);me=bpy.data.meshes.new('h');V=[(-3,-.42,0),(2.4,-.30,0),(2.9,0,0),(2.4,.30,0),(-3,.42,0),(-3.1,-.62,.55),(2.7,-.5,.55),(3.5,0,.60),(2.7,.5,.55),(-3.1,.62,.55)];me.from_pydata(V,[],[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)]);me.materials.append(m);o=bpy.data.objects.new('h',me);lib.S.collection.objects.link(o);o.parent=e
    me=bpy.data.meshes.new('d');P=[(-3.15,-.72),(-1.0,-1.0),(1.0,-.95),(1.4,-.62),(3.5,-.42),(3.5,.42),(1.5,.70),(-3.15,.70)];n=len(P);me.from_pydata([(x,y,.62) for x,y in P]+[(x,y,.54) for x,y in P],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]);me.materials.append(dk);o=bpy.data.objects.new('d',me);lib.S.collection.objects.link(o);o.parent=e
    box((-.2,.52,.92),(.95,.26,.62),m,e,bev=.03);box((-.1,.52,1.32),(.55,.24,.26),m,e,bev=.03);cap((-.15,.52,1.4),(-.15,.52,1.95),.025,m,e)
    if det: bxs([(-2.6+.42*i,-.42+.02*i,.625,.24,.03,.006) for i in range(12)]+[(2.0,.15,.625,2.4,.02,.006),(2.0,-.18,.625,2.4,.02,.006)],WE(.8),e);bxs([(-.2,.385,.98+.0*i,.8,.01,.07) for i in range(1)],mat('dsg',(1,.85,.5),.2,emit=2.),e)
    if jets: [setattr(jet(e,.24),'location',q) or None for q in((1.9,.0,.68),(.95,.42,.68),(-1.4,.40,.68),(-2.2,.38,.68))]
    return e
def big(s,loc,size,m=None,ext=.02): return text(s,loc,size,m or Y_(2),ext=ext)
class Conf:
    def __init__(s,n=50,seed=1,y=.6): r=random.Random(seed);s.o=[(box((0,0,-9),(.07,.01,.045),mat('cf%d'%(i%4),[C_['r'],C_['y'],C_['s'],C_['g']][i%4],.6,emit=.4),None,bev=0),r.uniform(-1.6,1.6),r.uniform(-.8,.8)+y,r.random(),r.uniform(3,9)) for i in range(n)]
    def __call__(s,t,t0=0): [(setattr(o,'location',(x+.1*sin(t*3+f*9),y,3.4-3.4*((f+(t-t0)*.45)%1)) if t>=t0 else (0,0,-9)),setattr(o,'rotation_euler',(t*w,f*6,t*w*.7))) for o,x,y,f,w in s.o]
# ================================================================ HOOK
def a_usa():
    ring_();c=usa((0,.5,0),0,'smirk');T=big('AMERICA',(0,.9,2.62),.38,WE(2))
    def u(p,t): k=ease(t/.16);a=.5+.5*sin(t*26);c.pose(la=(1.35,-.32-.1*a),ra=(1.35,-.32-.1*a),le=.95,re=.95,brow=-.5,head=(.10,0,.12*sin(t*9)));c.idle(1.);T.scale=(pops(t,.02,9),)*3;camh(mix((.9,-1.7,1.2),(.25,-1.75,1.5),ease(p)),(0,.5,1.62),25,t,.02)
    return u
def a_world():
    ring_();w=World((0,1.35,0),0,1.0,'grin');A=[nat(n,(x,y,0),0,'grin') for n,x,y in(('mex',-1.05,.55),('nga',1.05,.55),('chn',-1.65,1.5),('ger',1.65,1.5))];T=big('THE WORLD',(0,.2,3.02),.34,WE(2))
    def u(p,t): w.bob(t,9);s_=.5+.5*sin(t*17);w.pose(la=(1.1+.5*s_,.1),ra=(1.6-.5*s_,.1),brow=-.45);[(a.pose(la=(2.3+.4*sin(t*15+i),.25),ra=(2.3-.4*sin(t*15+i),.25),le=.5,re=.5,brow=-.4),a.idle(1.)) for i,a in enumerate(A)];T.scale=(pops(t,.12,9),)*3;camh(mix((-.7,-2.3,1.2),(0,-3.3,1.5),ease(t/.55)),(0,1,1.62),25,t,.02)
    return u
def rocket(p=None):
    e=emp((0,0,0),p);w=mat('rkw',(.86,.86,.84),.35);lathe([(.24,0),(.30,.25),(.30,1.05),(.20,1.42),(.02,1.68)],w,e,32);lathe([(.305,1.04),(.205,1.42),(.02,1.70)],RED(),e,32);[box((.32*cos(a),.32*sin(a),.18),(.30,.05,.36),RED(),e,bev=.02,rot=(0,0,a)) for a in(0,pi/2,pi,-pi/2)];cyl((0,-.29,.70),.17,.05,mat('nky',(1,.75,.05),.5,emit=.4),e,(pi/2,0,0),v=32);[sph((.09*cos(a),-.33,.70+.09*sin(a)),(.045,.01,.045),BLK(),e,seg=10) for a in(pi/2,pi/2+2.09,pi/2+4.19)];return e
def a_nonuke():
    W_((.02,.022,.035),.6);floor((.10,.11,.14),.4);e=rocket();e.location=(0,.5,.35);x=emp((0,.0,1.12));m=mat('nox',(.95,.03,.02),.35,emit=1.4);tor((0,0,0),.86,.085,m,x,(pi/2,0,0));cap((-.60,0,.60),(.60,0,-.60),.08,m,x);light((-2,-2.4,3.4),(0,.4,1.1),300,.4,(1,.92,.8));light((2.4,-1.8,2),(0,.4,1.1),120,.4,(.4,.6,1))
    def u(p,t): k=pops(t,.10,11);x.scale=(k*(1+.35*max(0,1-(t-.1)*6)),)*3;e.rotation_euler=(0,0,.25*sin(t*4));camh((0,-2.6,1.35),(0,.4,1.12),25,t,.01+.05*math.exp(-abs(t-.2)*12))
    return u
def a_who():
    ring_();c=usa((-.62,.6,0),1.15,'flat');w=World((.62,.75,0),-.95,.62,'flat');T=big('VS',(0,.3,2.66),.62,RG(),.03)
    def u(p,t): k=ease(t/.5);c.pose(la=(1.3,.1),ra=(1.3,.1),le=1.5,re=1.5,brow=-.6,lean=.20*k);c.idle(1.);w.pose(brow=-.6,rot=(.12*k,0,0));w.bob(t,7);T.scale=(pops(t,.1,9)*(1+.05*sin(t*30)),)*3;camh(mix((.3,-2.8,1.5),(0,-2.2,1.55),ease(p)),(0,.6,1.52),25,t,.012)
    return u
# ================================================================ SCENARIO
def b_note():
    desk_();e=emp((0,.12,.02));box((0,0,0),(1.24,1.10,.012),PAP(),e,bev=0);S1=text('SCENARIO',(0,.36,.05),.195,RED(),None,(0,0,.10),.004);S2=text('REAL NUMBERS',(0,-.10,.06),.135,mat('grn',(.02,.38,.10),.5,emit=.3),None,(0,0,-.10),.004);k_=emp((.62,.86,.05));c=mat('clc',(.10,.11,.13),.4);box((0,0,0),(.42,.62,.06),c,k_,bev=.03);box((0,.20,.035),(.34,.12,.01),mat('cls',(.35,.62,.40),.3,emit=.5),k_,bev=0);bxs([(-.12+.12*i,.05-.11*j,.04,.08,.07,.02) for i in range(3) for j in range(3)],mat('clk',(.72,.72,.70),.5),k_);light((.5,-1.2,2.4),(0,.1,0),50,.5,(1,.94,.84))
    def u(p,t): [(setattr(s,'scale',((pops(t,a,12)*(1+1.2*max(0,1-(t-a)*8))) if t>a else .001,)*3)) for s,a in((S1,.35),(S2,1.35))];camh(mix((.35,-1.75,1.95),(0,-1.35,1.75),ease(p)),(0,.12,.05),27,t,.004+.03*math.exp(-abs(t-.45)*14)+.03*math.exp(-abs(t-1.45)*14))
    return u
# ================================================================ ROUND ONE
def c_charge():
    daysky((.42,.40,.52));lawn((.38,.33,.20));w=World((0,3.2,.9),0,1.25,'open');A=[(nat(n,(x,y,0),0,'open'),x,y) for n,x,y in(('mex',-.62,.9),('ind',.62,.9),('jpn',0,1.6),('bra',-1.5,1.9),('ger',1.5,1.9))];r=random.Random(3);B=[(pawn(r.choice('rwgkybos'),(0,0,0),2.),r.uniform(-6,6),r.uniform(4,13),r.random()*6) for _ in range(90)];T=big('ROUND 1',(0,.9,3.02),.46)
    def u(p,t): w.run(t);w.pose(la=(2.2,.3),ra=(2.2,.3),le=.5,re=.5,brow=-.5,rot=(.12,0,.1*sin(t*9)));[(a.walk(t+i*.13,2.3,.8,la=(2.5+.3*sin(t*13+i),.2),brow=-.5,lean=.15),setattr(a.root.location,'y',y-.35*t)) for i,(a,x,y) in enumerate(A)];[setattr(o,'location',(x,y-.6*t,.25*abs(sin(t*11+f)))) for o,x,y,f in B];T.scale=(pops(t,.05,9),)*3;camh(mix((.5,-2.3,.7),(0,-2.5,1.1),ease(p)),(0,1.4,1.45),24,t,.05)
    return u
def c_count():
    """crowds true to scale: 24 pawns against 1"""
    W_((.02,.03,.055),.7);floor((.12,.16,.26),.5);r=random.Random(7);A=[]
    for i in range(24): x,y=-.98+.28*(i%5)+.05*(i//5%2),.25+.36*(i//5);A.append((pawn(r.choice('rwgkyos'),(x,y,0),.82),.04*i))
    b=pawn('b',(.92,.65,0),.82);T1=big('8,000,000,000',(-.10,.6,2.30),.235);T2=big('340,000,000',(.30,.5,1.86),.20,mat('bll',(.35,.62,1),.4,emit=2),.012);light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.6,.7,.4),170,.5,(.5,.7,1));light((.92,-.1,2.4),(.92,.65,.2),90,.1,(1,1,1),'SPOT',.5)
    def u(p,t): [setattr(o,'scale',(.82*pops(t,d,9),)*3) for o,d in A];b.scale=(.82*pops(t,1.25,8)*(1+.06*sin(t*9)),)*3;T1.scale=(pops(t,.10),)*3;T2.scale=(pops(t,1.35),)*3;camh(mix((.3,-2.7,1.75),(0,-2.35,1.6),ease(p)),(0,.75,1.02),25,t,.007)
    return u
def c_easy():
    ring_();w=World((0,.9,0),0,.86,'smirk',True);T=big('EZ',(.0,.7,2.92),.40,GG())
    def u(p,t): k=ease((t-.05)/.3);w.gl.location=(0,0,1.3*(1-k));w.pose(la=(.8,.30),ra=(.8,.30),le=1.2,re=1.2,rot=(-.06,.05*sin(t*6),.10*sin(t*4)));w.bob(t,5);w.mouth('grin' if t>.45 else 'smirk');T.scale=(pops(t,.5),)*3;camh(mix((.3,-2.0,1.0),(0,-1.75,1.25),ease(p)),(0,.7,1.50),25,t,.010)
    return u
# ================================================================ OCEANS
def d_boat():
    W_((.22,.36,.55),1.,(.85,.72,.55));w=Sea(amp=.16,n=100);clouds(26,8,6,(.9,.88,.88));b=emp((0,2.2,.25));m=OAK();lathe([(.10,-.05),(.55,.0),(.80,.30),(.84,.46)],m,b,28,sy=.55);A=[]
    for i,(n,x) in enumerate((('fra',-.42),('ken',.42),('arg',0.))): c=nat(n,(x,.05-.22*(i==2),-.32),0,'sad',.72);c.root.parent=b;c.loc=(x,.05-.22*(i==2),-.32);A.append(c)
    P=emp((.75,-.35,.45),b,(0,.5,0));cap((0,0,-.6),(0,0,.5),.03,OAK(),P);box((0,0,-.75),(.20,.04,.36),OAK(),P,bev=.02);light((-4,-4,6),(0,3,1),800,.8,(1,.88,.70));T=big('ARE WE THERE YET?',(0,2.4,2.62),.225,WE(2),.01)
    def u(p,t): w.set(t);b.location.z=.10+w.h(0,2.2,t)*1.;b.rotation_euler=(.10*sin(t*2.6),.14*sin(t*2.1),.1);P.rotation_euler=(.5*sin(t*6),.5,0);[(a.pose(la=(.7+.3*sin(t*6),.0),ra=(.7+.3*sin(t*6),.0),le=.6,re=.6,brow=.4,head=(0,.1*sin(t*3+i),.3*sin(t*2+i))),a.idle(t+i)) for i,a in enumerate(A)];T.scale=(pops(t,.35),)*3;camh(mix((.4,-1.5,.95),(0,-2.6,1.6),ease(p)),(0,2.2,1.15),25,t,.03)
    return u
def d_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(110)];e,tl,C=geo.earth_globe(-98.,20.,hot={'United States of America':(40,90,235)},states=False,em=.25);hid(C,True);L=[]
    for s,lo,la in(('PACIFIC',-146.,8.),('ATLANTIC',-42.,20.)): q=emp(geo.ll(lo,la,-98.,1.01),tl);q.rotation_euler=(-math.radians(la),0,math.radians(lo+98));L.append(text(s,(0,-.02,0),.165,WE(1.8),q,ext=.004))
    light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),160,1,(.4,.6,1))
    def u(p,t): a=ease((t-.1)/1.6);e.rotation_euler=(0,0,.72-1.55*a);[setattr(o,'scale',(pops(t,d,8),)*3) for o,d in zip(L,(.02,.75))];camh(mix((0,-4.3,.2),(0,-3.7,.05),ease(p)),(0,0,-.05),25,t,.006)
    return u
# ================================================================ CARRIERS
def e_carrier():
    W_((.26,.42,.66),1.,(.95,.76,.56));w=Sea(cy=9,w=40,d=40,amp=.10);clouds(28,8,5,(.95,.92,.92));e=carrier(None,1.05);c=usa((.2,-.25,.62),0,'grin',True,.62);c.root.parent=e;c.loc=(.2,-.25,.62);J=[jet(None,.45) for _ in range(3)];T=big('11',(0,6.0,4.9),1.7,Y_(2),.05);light((-5,-5,7),(0,3,1),1100,.8,(1,.89,.70));light((4,-3,3),(0,3,1),260,1,(.5,.7,1))
    def u(p,t): w.set(t);e.location=(-.1+.12*t,3.1,.05+.04*sin(t*2));e.rotation_euler=(.015*sin(t*1.7),.015*sin(t*1.3),-.62);c.pose(la=(.6,.62),ra=(2.75,.15),le=1.75,re=.25,brow=-.1);c.idle(1.);c.root.rotation_euler=(0,0,.55);[(setattr(j,'location',(-3.4+4.6*t+.9*i-1.2,5.0-.4*i,3.1+.4*i)),setattr(j,'rotation_euler',(0,-.35,pi/2+.1))) for i,j in enumerate(J)];T.scale=(pops(t,.80),)*3;camh(mix((1.6,-2.6,.9),(.2,-3.3,2.1),ease(p)),(0,3.,1.45),25,t,.015)
    return u
def e_half():
    """21 large carriers of the world as models: 11 blue, 10 grey"""
    W_((.02,.03,.055),.7);box((0,1.2,-.05),(9,9,.1),mat('tbl2',(.035,.13,.24),.25),None,bev=0);A=[]
    for i in range(21): us=i<11;x,y=((-.62,-.40+.31*i) if us else (.62,-.24+.31*(i-11)));o=carrier(None,.155,(.08,.24,.85) if us else (.50,.50,.52),False,False);o.location=(x,y,0);A.append((o,.05*i if us else .8+.05*(i-11)))
    T=[big('USA 11',(-.72,3.3,.95),.46,mat('bll',(.35,.62,1),.4,emit=2)),big('REST 10',(.86,3.3,.95),.46,WE(1.6))];light((-1.6,-2.4,4.),(0,1.,0),420,.6,WARM);light((2.6,-1.4,3),(0,1.,0),220,.6,(.6,.75,1))
    def u(p,t): [setattr(o,'scale',(.155*pops(t,d,8),)*3) for o,d in A];T[0].scale=(pops(t,.35),)*3;T[1].scale=(pops(t,1.1),)*3;camh(mix((.3,-2.6,3.3),(0,-2.4,2.9),ease(p)),(0,1.15,.05),25,t,.006)
    return u
# ================================================================ GUNS + GRANDMA
def f_saw():
    """seesaw: 393 million guns (closed crates) outweigh 340 million people"""
    W_((.03,.035,.06),.7);floor((.16,.14,.13),.6);cyl((0,.8,.30),.42,.60,mat('svt',(.55,.10,.05),.5),None,v=3,r2=.02);b=emp((0,.8,.64));box((0,0,0),(2.5,.62,.09),OAK(),b,bev=.02);cr=mat('crt',(.34,.24,.11),.8,noise=6);K=[]
    for x,z in((-1.02,.24),(-.62,.24),(-.82,.60)): q=emp((x,0,z),b);box((0,0,0),(.37,.42,.34),cr,q,bev=.02);bxs([(0,-.215,d,.37,.012,.04) for d in(-.13,.13)],OAK(),q);text('GUNS',(0,-.225,0),.10,WE(1.),q,ext=.002);K.append(q)
    r=random.Random(5);P=[pawn(r.choice('rwb'),(0,0,0),.62) for _ in range(9)]
    for i,o in enumerate(P): o.parent=b;o.location=(.50+.30*(i%3),-.18+.18*(i//3),.05)
    T=[big('393M',(-.66,.5,2.02),.34,RG()),big('340M',(.68,.5,2.02),.30,WE(1.6))];light((-1.8,-2.6,3.6),(0,.8,.7),330,.5,WARM);light((2.4,-1.8,2.6),(0,.8,.7),130,.5,COOL)
    def u(p,t): k=ease((t-.85)/.30);j=math.exp(-max(0,t-1.15)*4)*sin(max(0,t-1.15)*18)*.05*(t>1.15);b.rotation_euler=(0,.16-.36*k+j,0);[setattr(q,'location',(q.location.x,0,(.24 if i<2 else .60)+3.*(1-ease((t-.12-.16*i)/.28)))) for i,q in enumerate(K)];[setattr(o.location,'z',.05+.45*max(0,sin(min(pi,max(0,(t-1.05-.02*i)*6))))) for i,o in enumerate(P)];T[0].scale=(pops(t,1.1),)*3;T[1].scale=(pops(t,1.75),)*3;camh(mix((.35,-2.7,1.3),(0,-2.35,1.35),ease(p)),(0,.7,1.12),25,t,.007)
    return u
def f_granny():
    daysky();lawn();box((0,3.0,1.6),(7,.2,3.4),mat('hsw',(.86,.80,.62),.8),None,bev=0);bxs([(0,2.88,.2+.22*i,7,.03,.02) for i in range(15)],mat('hsl',(.62,.56,.42),.9));box((.95,2.85,1.5),(.75,.06,1.0),mat('wng2',(.30,.45,.60),.15,emit=.2),None,bev=0);box((0,1.3,.02),(4.6,3.2,.12),OAK(),None,bev=.01);[box((x,-.1,.45),(.07,.07,.8),WHT(),None,bev=.01) for x in(-1.9,-1.5,1.5,1.9)]
    e=emp((0,.95,.10));w=OAK();[box((d*.34,.02,.03),(.06,1.1,.06),w,e,bev=.02) for d in(-1,1)];box((0,.05,.46),(.78,.62,.08),w,e,bev=.02);box((0,.38,1.0),(.78,.07,1.1),w,e,bev=.04,rot=(-.12,0,0));[box((d*.40,.0,.74),(.07,.62,.06),w,e,bev=.02) for d in(-1,1)]
    c=Char((0,.0,-.02),0,'plain','flat',.92,suit=mat('grn_',(.42,.22,.50),.85,noise=22));c.root.parent=e;H=c.head;h=mat('grh',(.78,.77,.76),.7);hair(H,h,1);sph((0,.10,.78),(.20,.19,.17),h,H);sph((0,.12,.32),(.40,.30,.34),h,H);tor((0,0,1.17),.13,.03,WHT(),c.body);sit(c);g=shades(H);r=emp((0,-.03,-.30),c.elb[1]);cyl((0,0,.0),.075,.62,mat('rpin',(.70,.46,.22),.5,noise=4),r,(0,0,0),bev=.02);[cyl((0,0,d*.39),.03,.18,RED(),r) for d in(-1,1)];T=big('TRY ME.',(0,.6,2.62),.38,RG())
    def u(p,t): k=ease((t-.45)/.25);e.rotation_euler=(.07*sin(t*5),0,0);g.location=(0,0,.9*(1-k));c.pose(la=(.8,.0),ra=(1.35+.12*sin(t*10),.0),le=.6,re=1.0,brow=-.45,head=(.05,0,0));c.idle(1.);c.mouth('smirk' if t>.8 else 'flat');T.scale=(pops(t,.95,9),)*3;camh(mix((.5,-2.5,1.4),(0,-1.55,1.45),ease(p)),(0,.8,1.52),25,t,.010)
    return u
# ================================================================ THE NEIGHBOURS
def g_map():
    W_((.012,.016,.03),.6);B=(-150,-45,8,72);U=(40,90,235);R=(214,40,26);D=(70,84,80);mk=lambda n,h:geo.world_map(n,h,.55,3.0,2600,B);o,P=mk('m0',{'United States of America':U,'*':D});a,_=mk('m1',{'United States of America':U,'Canada':R,'*':D});b,_=mk('m2',{'United States of America':U,'Canada':R,'Mexico':R,'*':D});T=[text(s,P(lo,la,-.06),z,WE(2),ext=.006) for s,lo,la,z in(('USA',-99,39.5,.22),('CANADA',-106,57.,.22),('MEXICO',-103,21.5,.13))];light((0,-3,2),(0,0,0),90,1,(1,1,1))
    def u(p,t): hid(o,t>=.72);hid(a,not(.72<=t<1.32));hid(b,t<1.32);[setattr(q,'scale',(pops(t,d,9),)*3) for q,d in zip(T,(-1,.72,1.32))];h=math.exp(-abs(t-.76)*12)+math.exp(-abs(t-1.36)*12);camh(mix((0,-2.6,-.05),(0,-2.05,.0),ease(p)),(-.12,0,-.02),25,t,.006+.03*h)
    return u
def g_walk():
    daysky();lawn();[(cap((x,1.1,0),(x,1.1,.72),.045,WHT()),) for x in(-2.6,-2.1,-1.6,-1.1,1.1,1.6,2.1,2.6)];[cap((d*1.1,1.1,z),(d*2.8,1.1,z),.03,WHT()) for d in(-1,1) for z in(.35,.60)];g=emp((-1.0,1.1,0));[cap((0,0,z),(1.95,0,z),.028,mat('gte',REDC,.5),g) for z in(.35,.60)];sg=emp((0,1.1,2.62));[cap((x,.02,-2.6),(x,.02,.2),.04,OAK(),sg) for x in(-1.12,1.12)];box((0,-.03,0),(2.4,.05,.46),mat('sgb',(.06,.30,.14),.5),sg,bev=.03);text('U.S. BORDER',(0,-.06,0),.25,WE(1.4),sg,ext=.003);A=[(nat('can',(0,0,0),0,'smirk'),-.45),(nat('mex',(0,0,0),0,'grin'),.42)];Bk=[(nat(n,(0,0,0),0,'grin'),x,y) for n,x,y in(('ger',-.7,1.7),('ind',.05,2.0),('nga',.8,1.7))]
    def u(p,t): g.rotation_euler=(0,0,-1.9*ease(t/.4));[(a.walk(t+i*.2,1.6,.5,ra=(2.6+.35*sin(t*12),.15) if i==0 else (.4,.15),brow=.15),setattr(a.root,'location',(x,1.7-1.15*t,a.root.location.z))) for i,(a,x) in enumerate(A)];[(a.walk(t+i*.3,1.6,.5,brow=.1),setattr(a.root,'location',(x,y+1.4-1.15*t,a.root.location.z))) for i,(a,x,y) in enumerate(Bk)];camh(mix((.3,-2.3,1.3),(0,-2.5,1.45),ease(p)),(0,1,1.32),25,t,.010)
    return u
def g_awk():
    daysky();lawn();c=usa((0,.4,0),0,'flat');D=sweat(c);A=[nat('can',(-.78,1.35,0),.25,'grin'),nat('mex',(.80,1.35,0),-.25,'grin')]
    def u(p,t): c.pose(la=(.15,.08),ra=(.15,.08),look=((-1 if t<.35 else 1)*1.1,0),brow=.2,lid=.15);c.idle(1.);drip(D,t);[(a.pose(ra=(2.7+.35*sin(t*13),.15),la=(.2,.1)),a.idle(1.)) for a in A];camh((0,mix(-1.75,-1.55,p),1.62),(0,.4,1.62),25,t,.002)
    return u
# ================================================================ ROUND TWO
def h_map():
    W_((.012,.016,.03),.6);o,P=geo.world_map('wh',{'United States of America':(40,90,235),'*':(150,62,46)},.5,3.9,3600);r=mat('arw',(.35,.65,1),.4,emit=2.4);U=P(-98,39,-.05);L=[]
    for i,(lo,la) in enumerate(((-60,-12),(8,48),(22,4),(100,62),(105,33),(135,-25),(78,20),(-105,60),(45,28))):
        Q=P(lo,la,-.05);q=[(U[0]+(Q[0]-U[0])*s,-.05-.55*sin(pi*s)*(.35+.25*abs(Q[0]-U[0])),U[2]+(Q[2]-U[2])*s+.22*sin(pi*s)) for s in[j/10 for j in range(11)]];T=tube(q,.016,r);T.data.bevel_factor_mapping_end='SPLINE';h=cyl(Q,.055,.12,r,None,(-pi/2,0,0),v=16,r2=.0);h.rotation_euler=(pi/2,0,0);L.append((T,h,.35+.10*i))
    st_=star(U,.10,mat('stw2',(1,1,1),.5,emit=2.));T=big('ROUND 2',(0,-.1,1.22),.40);light((0,-3,2),(0,0,0),90,1)
    def u(p,t):
        for q,h,d in L: k=ease((t-d)/.45);q.data.bevel_factor_end=max(.001,k);q.hide_render=t<d;h.scale=(pops(t,d+.38,9),)*3
        T.scale=(pops(t,.04,9),)*3;T.location.x=mix(-.75,0,ease(t/1.5));T.location.z=mix(.98,1.22,ease(t/1.5));st_.scale=(1+.25*sin(t*14),)*3;camh(mix((-.75,-2.2,.15),(0,-4.1,.0),ease(t/1.5)),mix((-.75,0,.12),(0,0,.12),ease(t/1.5)),25,t,.012)
    return u
def h_jets():
    W_((.24,.46,.86),1.,(1,.80,.60));clouds(16,-1,9,(1,.97,.94));clouds(26,6,7,(1,.95,.90));J=[(jet(None,1.0),x,y,z) for x,y,z in((0,3.0,1.35),(-1.05,4.4,1.05),(1.05,4.4,1.05),(-2.1,5.8,.8),(2.1,5.8,.8))];Tr=[cyl((0,0,0),.05,5.,mat('trl',(1,1,1),1,emit=.4,alpha=.45),None,(pi/2,0,0),v=10) for _ in J];light((-4,-5,7),(0,3,1),1000,.8,(1,.90,.72));light((3,-3,-2),(0,3,1),200,1,(.6,.8,1))
    def u(p,t):
        for i,(j,x,y,z) in enumerate(J): q=(x+.05*sin(t*3+i),y-1.5*t,z+.06*sin(t*4+i*2));j.location=q;j.rotation_euler=(.10,.16*sin(t*2.2+i*.5),0);Tr[i].location=(q[0],q[1]+3.8,q[2]+.35)
        camh(mix((.9,-1.8,2.4),(-.4,-2.0,1.9),ease(p)),(0,3.2-1.2*t,1.15),25,t,.03)
    return u
def h_easy():
    ring_();c=usa((0,.7,.42),0,'grin',True);box((0,.75,.20),(1.1,.8,.42),mat('pod',C_['y'],.4,.3),None,bev=.03);text('1',(0,.34,.20),.32,WE(1.5),ext=.006);F=Conf(46);T=big('EZ?',(0,.9,3.0),.40,GG())
    def u(p,t): F(t);b=sin(t*10);c.pose(la=(2.75+.15*b,.35),ra=(2.75-.15*b,.35),le=.35,re=.35,head=(-.05,.08*b,0),brow=.1);c.idle(1.);c.root.location.z=.42+.06*abs(sin(t*8));T.scale=(pops(t,.35),)*3;camh(mix((.5,-2.5,1.1),(0,-2.4,1.55),ease(p)),(0,.7,1.86),25,t,.012)
    return u
# ================================================================ HOLDING IT
def flagp(p=None):
    e=emp((0,0,0),p);cyl((0,0,.75),.025,1.5,STEEL(),e);sph((0,0,1.52),.045,G(),e,seg=12);f=emp((.0,0,1.28),e);[box((.34,0,.18-.065*i),(.66,.02,.065),JM('r',REDC) if i%2==0 else JM('w',WHC),f,bev=0) for i in range(7)];box((.16,-.005,.085),(.30,.022,.26),JM('b',BLU),f,bev=0);[star((.08+.08*(i%3),-.022,.15-.10*(i//3)),.03,mat('stw',(1,1,1),.5,emit=.5),f) for i in range(6)];return e,f
def hill(): box((0,20,-.75),(60,60,.1),mat('lwn2',(.24,.42,.14),.95,noise=9),None,bev=0);sph((0,1.4,-1.30),(2.6,2.2,1.32),mat('hll',(.20,.44,.13),.95,noise=8),seg=48)
def i_plant():
    daysky((.40,.45,.75));hill();c=usa((-.15,1.2,.02),.1,'grin',True);e,f=flagp();F=Conf(30,2,1.2)
    def u(p,t): k=ease(t/.28);e.location=(.52,1.05,-.02+1.1*(1-k));f.rotation_euler=(0,0,.25*sin(t*6));c.pose(la=(2.7,.3),le=.3,ra=(1.6*(1-k)+1.05*k,.12),re=.35,brow=-.2);c.idle(1.);F(t);camh(mix((.7,-1.6,.5),(.1,-1.9,1.1),ease(p)),(.08,1.1,1.25),25,t,.010+.04*math.exp(-abs(t-.28)*10))
    return u
def i_wait():
    """time lapse on the same hill: day and night pass, a beard grows"""
    W_((.3,.5,.9),1.);hill();c=usa((-.15,1.2,.02),.1,'flat');e,f=flagp();e.location=(.52,1.05,-.02);b=emp((0,-.17,.12),c.head);[sph((x,-.03+.10*abs(x)*3,-.02-.13*(1-abs(x)*3.2)),(.10,.09,.20),mat('ush',(.35,.18,.06),.6),b,seg=16) for x in(-.22,-.11,0,.11,.22)];S_=light((-4,-4,5),(0,1,1),800,.6,(1,.9,.75));n=[x for x in lib.S.world.node_tree.nodes if x.type=='BACKGROUND'][0];su=sph((0,14,0),.75,mat('sun_',(1,.85,.35),.4,emit=6))
    def u(p,t): a=t*2*pi*2.1;d=.5+.5*cos(a);n.inputs[0].default_value=(.02+.30*d,.03+.50*d,.10+.78*d,1);S_.data.energy=60+800*d;S_.location=(5*sin(a),-4,5);su.location=(-6*cos(a*.5+.6),14,5.4*abs(sin(a*.5+.6)));k=ease(t/.85);b.scale=(.3+.75*k,.6+.4*k,.05+1.25*k);c.pose(la=(.1,.05),ra=(.1,.05),lid=.35+.3*k,brow=.3*k,lean=.10*k);c.idle(1.);c.mouth('sad' if t>.4 else 'flat');f.rotation_euler=(0,.35*k,.2*sin(t*9));camh((.1,mix(-1.6,-1.4,p),1.25),(.0,1.1,1.42),25,t,.003)
    return u
def i_rule():
    """1000 little people, 20 blue helmets among them: the real ratio"""
    W_((.02,.03,.055),.7);floor((.20,.22,.27),.6);A=[];r=random.Random(4);H=[];SO=set(random.Random(11).sample([i for i in range(1000) if 1<i%26<24 and i<900],20))
    for i in range(1000):
        x,y=-1.62+.13*(i%26),.0+.13*(i//26);s=i in SO
        o=pawn('b' if s else 'w',(x,y,0),.20 if not s else .42);(H if s else A).append((o,r.random()))
    T=[big('1,000 PEOPLE',(0,3.4,2.50),.50,WE(1.6)),big('20 SOLDIERS',(0,3.4,1.86),.52,mat('bll',(.35,.62,1),.4,emit=2.2))];light((-2,-2.4,4.4),(0,1.8,0),520,.7,WARM);light((2.8,-1.,3),(0,1.8,0),240,.7,(.6,.75,1))
    def u(p,t): [setattr(o,'scale',(.42*pops(t,1.35+.55*d,8),)*3) for o,d in H];[setattr(o.location,'z',.05*max(0,sin((t*1.4+d)*2*pi))) for o,d in H if t>2];T[0].scale=(pops(t,2.35),)*3;T[1].scale=(pops(t,1.30),)*3;camh(mix((.3,-2.1,1.9),(0,-2.5,2.7),ease(p)),(0,2.0,.50),25,t,.006)
    return u
# ================================================================ THE MATH
def j_army():
    """helmets to the horizon"""
    W_((.10,.13,.20),1.,(.80,.52,.34));box((0,30,-.05),(120,90,.1),mat('gnd',(.20,.17,.12),.95,noise=2),None,bev=0);A=[soldier((x,y,0),0,'flat',i) for i,(x,y) in enumerate(((-.62,.8),(.62,.8),(0,.45)))];r=random.Random(6);[pawn('u',(-14+.62*i+.31*(j%2),2.+.75*j,0),2.1) for j in range(26) for i in range(46) if abs(-14+.62*i)<2.2+.62*j];T=big('160,000,000',(0,1.6,2.72),.37);light((-5,-3,6),(0,2,1),900,.8,(1,.80,.56));light((4,-3,3),(0,1,1),200,.8,(.5,.65,1))
    def u(p,t): [(a.pose(la=(.05,.06),ra=(2.35,.42),re=1.75,le=.1),a.idle(t+i)) for i,a in enumerate(A)];T.scale=(pops(t,.95),)*3;camh(mix((0,-1.5,1.35),(0,-2.9,2.6),ease(t/2.6)),(0,2.0,mix(1.45,1.35,p)),25,t,.010)
    return u
def j_bars():
    """true to scale: 160 against 1.3"""
    W_((.012,.015,.028),.6);floor((.05,.06,.09),.35);h=6.;a=box((-.55,1.,h/2),(.62,.6,h),mat('brn',(.80,.10,.05),.45,emit=.35),None,bev=.02);b=box((.62,1.,h*1.3/320),(.62,.6,h*1.3/160),mat('brh',(.10,.32,.95),.4,emit=.6),None,bev=0);c=usa((.62,.95,.05),-.15,'sad',False,.60);T=[text('NEED',(-.55,.66,.62),.17,WE(1.8),ext=.004),text('160M',(-.55,.66,.38),.20,WE(1.8),ext=.004),text('HAVE',(.62,.45,1.72),.17,Y_(2),ext=.004),text('1.3M',(.62,.45,1.48),.22,Y_(2),ext=.004)];light((-1.8,-2.8,3.4),(0,1,1.2),330,.5,WARM);light((2.4,-2,2.4),(.4,1,.8),170,.5,(.5,.7,1))
    def u(p,t): k=ease(t/1.15);c.pose(head=(-.55*(1-ease((t-1.3)/.4)),0,.45),look=(0,.8),brow=.45,la=(.2,.1),ra=(.2,.1));c.idle(1.);c.mouth('open' if t<1.5 else 'sad');[setattr(x,'scale',(pops(t,d),)*3) for x,d in zip(T,(.5,.6,.8,1.0))];camh(mix((.4,-2.6,4.6),(0,-2.35,1.35),k),(0,1.,mix(4.8,1.12,k)),25,t,.008)
    return u
def j_math():
    W_((.012,.02,.016),.6);box((0,2.4,1.8),(5,.1,4.2),mat('bbd',(.03,.09,.06),.9,noise=5),None,bev=0);floor((.12,.08,.05),.7);c=usa((0,.35,0),0,'flat');D=sweat(c);W=WE(1.3);F=[(text(s,(x,1.6,z),k,W,ext=.002),x,z,i) for i,(s,x,z,k) in enumerate((('1.3 = 160 ?',-.35,2.95,.25),('20 : 1000',.72,2.45,.20),('8 000 000 000',-.55,2.05,.15),('x + y = BRUH',.80,1.40,.17),('???',-1.0,1.25,.30),('2+2=5',-1.05,2.52,.22)))];light((-1.6,-2.4,3),(0,.4,1.5),190,.4,WARM);light((2,-1.8,2.4),(0,.4,1.5),100,.4,(.5,.8,1));light((0,.4,3.6),(0,2.4,2),60,.6)
    def u(p,t): c.pose(la=(.2,.1),ra=(2.2+.15*sin(t*8),-.10),re=1.75,look=(.9*sin(t*4.2),.5*cos(t*3.1)),brow=.35,head=(0,.10*sin(t*2.5),.18*sin(t*2)));c.idle(1.);drip(D,t);[(setattr(o,'location',(x*.62+.12*sin(t*1.4+i),1.6-.9*((t*.35+i*.17)%1),z+.05*sin(t*2+i*2)))) for o,x,z,i in F];camh(mix((0,-1.9,1.6),(0,-1.45,1.68),ease(p)),(0,.35,1.72),25,t,.004)
    return u
# ================================================================ TRADE
def cont(loc,col,p=None,k=1.):
    e=emp(loc,p);e.scale=(k,)*3;m=mat('ct%d'%int(col[0]*99+col[2]*9),col,.6);box((0,0,.42),(1.7,.8,.84),m,e,bev=.02);bxs([(-.78+.13*i,-.41,.42,.05,.03,.74) for i in range(13)],m,e);return e
def k_boss():
    W_((.03,.006,.006),.6,(.10,.01,.01));floor((.10,.03,.03),.3);A=[cont((x,2.6,z),c,None,.95) for x,z,c in((-.82,0,(.10,.24,.55)),(.82,0,(.62,.10,.05)),(-.82,.82,(.80,.45,.05)),(.82,.82,(.08,.38,.22)),(0,1.64,(.45,.45,.48)))];q=emp((0,2.12,2.05));[(sph((d*.30,0,0),(.24,.05,.13),mat('bey',(1,.10,.02),.3,emit=9),q,rot=(0,d*.35,0))) for d in(-1,1)];box((0,.4,3.02),(2.0,.05,.17),BLK(),None,bev=.02);hb=emp((-.96,.36,3.02));box((.96,0,0),(1.92,.05,.11),mat('hpb',(.9,.03,.02),.4,emit=1.8),hb,bev=0);T=big('TRADE  LVL 99',(0,.36,2.74),.215,WE(2),.006);c=usa((-.62,.35,0),pi-.2,'flat',False,.80);light((0,1.6,4.4),(0,2.6,1),260,.4,(1,.25,.12));light((-2.4,-1,3),(0,2,1.2),200,.5,(1,.35,.2));light((2.4,-2,2.4),(0,.3,1),120,.5,(.5,.6,1))
    def u(p,t): k=ease(t/.8);hb.scale=(max(.01,k),1,1);h=.35*(1-ease(t/.35));[setattr(a.location,'x',a.location.x) for a in A];q.scale=(1,1,.2+.8*ease((t-.35)/.2)+.15*sin(t*22));T.scale=(pops(t,.15),)*3;c.pose(la=(.3,.25),ra=(.3,.25),lean=-.08);c.idle(1.);camh(mix((.6,-2.6,.6),(0,-2.7,1.05),ease(p)),(0,1.6,1.72),25,t,.012+.05*max(0,.4-t))
    return u
def k_shut():
    """two shops, two shutters: nobody sells, nobody buys"""
    daysky((.42,.52,.70));floor((.36,.36,.38),.8);S_=[];
    for x,col,s in((-.80,(.10,.24,.60),'SELL'),(.80,(.62,.12,.08),'BUY')):
        m=mat('sh%d'%int(col[0]*99),col,.7);box((x,2.4,1.45),(1.5,.4,2.9),m,None,bev=.02);box((x,2.15,1.05),(1.16,.06,1.5),mat('dkw',(1,.78,.45),.4,emit=.8),None,bev=0);text(s,(x,2.14,2.35),.32,WE(1.8),ext=.008);q=emp((x,2.08,1.05));box((0,0,0),(1.20,.05,1.54),mat('stt',(.48,.50,.54),.4,.5),q,bev=0);bxs([(0,-.03,-.72+.13*i,1.20,.02,.03) for i in range(12)],DST(),q);b=emp((0,-.07,.05),q,(0,.12,0));box((0,0,0),(.86,.03,.28),mat('cls2',(.80,.04,.03),.5),b,bev=.02);text('CLOSED',(0,-.025,0),.165,WE(1.5),b,ext=.003);S_.append(q)
    c=usa((-.45,.75,0),-.35,'open',False,.95);w=World((.55,.95,0),.35,.50,'open')
    def u(p,t):
        for i,(q,at) in enumerate(zip(S_,(.90,1.72))): k=ease((t-at+.14)/.14);q.location.z=2.62+(1.05-2.62)*k;q.scale=(1,1,max(.05,k))
        h=sum(math.exp(-abs(t-a)*12) for a in(.90,1.72));c.pose(la=(2.4,.3),ra=(2.4,.3),le=.9,re=.9,brow=.5,head=(-.1,0,.5));c.idle(1.);c.wide(1.2);w.pose(brow=.5,browz=.1,la=(2.2,.3),ra=(2.2,.3),le=.8,re=.8);w.bob(t,6);camh(mix((.4,-2.4,1.4),(0,-2.2,1.5),ease(p)),(0,1.6,1.40),25,t,.008+.05*h)
    return u
def k_phone():
    W_((.02,.03,.06),.8);floor((.05,.06,.10),.3);f=bigphone(1.35,2.5,(.06,.10,.22));text('SOLD OUT',(0,-.075,.35),.225,RG(),f,ext=.004);sph((0,-.06,-.10),(.20,.01,.20),mat('smy',(.95,.75,.1),.5,emit=.7),f,seg=24);[sph((d*.07,-.075,-.05),(.022,.01,.03),BLK(),f,seg=10) for d in(-1,1)];tube([(-.08,-.075,-.20),(0,-.078,-.15),(.08,-.075,-.20)],.012,BLK(),f);light((-2,-2.6,3),(0,.3,1.5),240,.5,(.8,.9,1));light((2,-2,2),(0,.3,1.5),120,.5,(1,.5,.4))
    def u(p,t): f.rotation_euler=(0,.05*sin(t*30)*math.exp(-t*4),.12*sin(t*3));f.scale=(1+.12*max(0,.25-t)*4,)*3;camh((0,mix(-2.5,-2.2,p),1.55),(0,.4,1.55),25,t,.008)
    return u
def k_cup():
    W_((.05,.035,.03),.7);box((0,.6,.36),(3.4,1.8,.10),OAK(),None,bev=.02);box((0,3.2,1.8),(8,.1,4),mat('ktw',(.40,.28,.20),.9),None,bev=0);g=mat('gls',(.75,.85,.9),.05,alpha=.06);e=emp((0,.5,.42));o=lathe([(.40,.0),(.44,.05),(.50,1.05),(.50,1.12)],g,e,40);tor((0,0,1.12),.50,.022,mat('gld',(.85,.92,.95),.1),e);tor((0,0,.02),.41,.03,mat('gld'),e);tor((.62,0,.58),.24,.05,mat('gld'),e,(pi/2,0,0));L=emp((0,0,.04),e);cyl((0,0,.5),.42,1.,mat('cof',(.26,.095,.03),.25,emit=.22),L,v=40,r2=.475);S_=[sph((0,0,0),1,mat('stm',(.85,.80,.74),1,alpha=.20),seg=12) for _ in range(6)];T=big('99%',(0,.9,2.36),.55);X=big('GONE',(0,-.15,1.02),.42,RG(),.02);light((-1.8,-2.4,3.2),(0,.5,.9),300,.4,WARM);light((2.2,-1.6,2.4),(0,.5,.9),140,.4,(.6,.75,1));light((0,2.4,2.6),(0,3.2,1.8),60,.5,WARM)
    def u(p,t): k=1-.99*ease((t-.75)/1.3);L.scale=(1,1,max(.012,.98*k));[(setattr(q,'location',(.18*sin(i*2+t*2),.5,1.55+.9*((t*.5+i/6)%1))),setattr(q,'scale',((.12+.10*((t*.5+i/6)%1))*(k>.2) or .0001,)*3)) for i,q in enumerate(S_)];T.scale=(pops(t,.15)*(1+.04*sin(t*20)),)*3;X.scale=(pops(t,2.33,11),)*3;camh(mix((.45,-2.3,1.5),(0,-1.75,1.42),ease(p)),(0,.5,1.22),25,t,.005+.04*math.exp(-abs(t-2.38)*12))
    return u
def l_day3():
    W_((.10,.13,.20),1.,(.55,.42,.36));lawn((.24,.21,.13));A=[soldier((x,y,0),r,'sad',i) for i,(x,y,r) in enumerate(((-.72,1.0,.25),(.74,1.0,-.25),(0,.5,0)))];B=[]
    for c in A: m=emp((0,-.06,-.34),c.elb[1]);cyl((0,0,0),.075,.15,WHT(),m,r2=.085);tor((.09,0,0),.05,.014,WHT(),m,(pi/2,0,0))
    tr=mat('tea',(.45,.75,1),.05,emit=.5);D=[(sph((0,0,0),(.027,.024,.045),tr,c.head,seg=10),d,j) for c in A for d in(-1,1) for j in range(5)];T=big('DAY 3',(0,.9,2.72),.45);light((-3,-3,4),(0,.8,1.3),420,.6,(.80,.88,1));light((3,-2.5,2.6),(0,.8,1.3),170,.6,(1,.75,.5))
    def u(p,t):
        [(a.pose(la=(2.1+.1*sin(t*9+i),-.25) if i!=1 else (.2,.1),le=1.9 if i!=1 else .2,ra=(1.0,.05),re=.9,brow=.55,head=(.12*sin(t*5+i)-.1,.10*sin(t*3+i),0),lean=.04*sin(t*11+i),lid=.25),a.idle(1.),a.mouth('open' if sin(t*7+i*2)>.1 else 'sad')) for i,a in enumerate(A)]
        for o,d,j in D: a=(t*1.3+j*.2)%1;o.location=(d*(.15+.42*a),-.36-.22*a,.34+.45*a-1.35*a*a);o.scale=(.027,.024,.045)
        T.scale=(pops(t,.05),)*3;camh(mix((.4,-2.4,1.5),(0,-1.9,1.6),ease(p)),(0,.7,1.62),25,t,.012)
    return u
# ================================================================ WHO WINS
def m_guess():
    ring_();c=usa((-.60,.75,0),.25,'flat',False,.92);w=World((.62,.9,0),-.2,.52,'flat');B=[]
    for x,s,col in((-.62,'USA',(.06,.16,.62)),(.62,'WORLD',(.05,.40,.18))): e=emp((x*.74,-.35,.30));box((0,0,0),(.80,.16,.40),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.21,WE(2),e,ext=.006);B.append(e)
    Q=big('?',(0,.4,2.62),.55)
    def u(p,t): [setattr(b,'scale',(pops(t,.25+.18*i)*(1+.06*sin(t*8+i*pi)),)*3) for i,b in enumerate(B)];Q.scale=(pops(t,.05),)*3;Q.rotation_euler=(pi/2,.18*sin(t*5),0);c.pose(la=(1.3,.1),ra=(1.3,.1),le=1.5,re=1.5,brow=-.3,look=(.8,0));c.idle(1.);w.pose(brow=-.3,look=(-.9,0));w.bob(t,6);camh(mix((.2,-3.1,1.5),(0,-2.65,1.45),ease(p)),(0,.4,1.45),25,t,.007)
    return u
def n_nobody():
    ring_();c=usa((-.62,.6,0),.35,'sad',False,.95);w=World((.62,.8,0),-.25,.60,'sad');sph((.42,-.93,.62),(.16,.05,.10),mat('plst',(.85,.62,.42),.8),w.f);box((-.18,-.335,.56),(.16,.02,.06),mat('plst'),c.head,bev=.01,rot=(0,.4,0));S_=[star((0,0,-9),.09,Y_(2.5)) for _ in range(8)];T=big('NOBODY',(0,.4,2.62),.46,RG(),.02);sit(c)
    def u(p,t):
        k=ease(t/.3);c.root.location=(-.62,.6,-.42*k);c.pose(la=(.3,.5),ra=(.3,.5),le=.2,re=.2,head=(.22,.18*sin(t*2.5),0),lid=.55,brow=.4,lean=.08);c.idle(1.);[setattr(l.rotation_euler,'x',SIT*k) for l in c.leg];w.pose(la=(.2,.2),ra=(.2,.2),le=.2,re=.2,rot=(.15,.14*sin(t*2.2),0),brow=.45,lid=.8);w.root.location=(.62,.8,-.36*k);[setattr(l.rotation_euler,'x',SIT*k) for l in w.leg]
        for i,o in enumerate(S_): a=t*4+i*pi/2;q=(-.62,.6,1.72) if i<4 else (.62,.8,1.50);o.location=(q[0]+.42*cos(a),q[1]+.30*sin(a),q[2]+.04*sin(a*2));o.rotation_euler=(0,t*3,0)
        T.scale=(pops(t,.02,10),)*3;camh(mix((.3,-2.8,1.3),(0,-2.35,1.15),ease(p)),(0,.6,1.20),25,t,.006+.05*math.exp(-t*7))
    return u
def n_hold():
    """America tries to carry the whole globe"""
    daysky((.40,.45,.70));lawn();c=usa((0,1.,0),0,'open');D=sweat(c);e,tl,C=geo.earth_globe(20,10,hot={'United States of America':(40,90,235)},states=False,em=.2);e.scale=(1.15,)*3;cr=[box((0,0,-9),(.10,.08,.05),mat('crk',(.36,.38,.40),.9),None,bev=.01) for _ in range(12)]
    def u(p,t):
        k=ease((t-.9)/.35);sh=.03*sin(t*42)*(1+k);z=3.02-.55*k;c.root.location=(sh,1,-.10*k);c.root.scale=(1.03+.10*k,1.03+.10*k,1.03-.20*k);c.pose(la=(3.0,.32),ra=(3.0,.32),le=.15,re=.15,brow=-.5 if k<.5 else .5,head=(.05,0,sh*3),lid=.1);c.idle(1.);c.wide(1.2);c.mouth('grin' if t<.6 else 'open');drip(D,t*1.6);e.location=(sh*1.6,1.05,z);e.rotation_euler=(0,.05*sin(t*7),.4*t)
        for i,o in enumerate(cr): a=i*.52;q=max(0,t-1.0);o.location=(cos(a)*(.25+1.2*q),1+sin(a)*(.25+1.2*q),max(.02,.9*q-1.6*q*q)) if t>1 else (0,0,-9)
        camh(mix((.5,-2.9,1.0),(0,-3.1,1.4),ease(p)),(0,1,1.86),24,t,.008+.05*math.exp(-abs(t-1.15)*9))
    return u
# ================================================================ SERIOUS END
def o_dark():
    W_((.002,.003,.008),.4);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(130)];e,tl,C=geo.earth_globe(-30.,25.,hot=(),states=False,em=.10);hid(C,True);S_=light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));sm=mat('smk',(.05,.045,.045),1,alpha=.40);Q=[(sph((0,0,0),1,sm,tl,seg=16),r.uniform(-110,60),r.uniform(18,66),r.uniform(.12,.26),r.uniform(0,.8)) for _ in range(90)]
    for o,lo,la,k,d in Q: o.location=geo.ll(lo,la,-30.,1.03);o.rotation_euler=Vector(o.location).to_track_quat('Z','Y').to_euler()
    def u(p,t): [setattr(o,'scale',(max(.001,k*ease((t-.35-d)/1.4)),max(.001,k*ease((t-.35-d)/1.4)),.035)) for o,lo,la,k,d in Q];S_.data.energy=900*(1-.90*ease((t-.5)/1.9));e.rotation_euler=(0,0,.10*t);camh(mix((0,-4.2,.1),(0,-4.7,.0),p),(0,0,-.05),25,t,.003)
    return u
def p_end():
    ring_();m=mat('mst',(.10,.10,.13),.7);A=[]
    for x in(-.60,.60): q=Char((x,.55,0),-.2 if x>0 else .2,'plain','flat',.98,suit=mat('ms%d'%(x>0),REDC if x>0 else BLU,.8));s=emp((0,-.02,.36),q.head);sph((0,0,0),(.44,.42,.46),mat('msk',(.86,.80,.62),.9,noise=10),s);text('?',(0,-.44,0),.46,BLK(),s,ext=.004);A.append(q)
    T=big('? VS ?',(0,.4,2.62),.48)
    def u(p,t): [(a.pose(la=(1.35+.18*sin(t*9+i*pi),.02),ra=(1.35-.18*sin(t*9+i*pi),.02),le=1.5,re=1.5,head=(0,.10*sin(t*4+i),0)),a.idle(1.),setattr(a.root.location,'z',.04*abs(sin(t*7+i)))) for i,a in enumerate(A)];T.scale=(pops(t,.12)*(1+.05*sin(t*8)),)*3;k=ease((t-1.85)/.25);camh(mix(mix((.3,-3.0,1.5),(0,-2.5,1.5),ease(p)),(0,-2.1,1.55),k),(0,.6,1.50),25,t,.010)
    return u
CUTS=[(0,a_usa,'cut'),(.90,a_world,'whip'),(1.80,a_nonuke,'cut'),(2.40,a_who,'zoom'),(3.46,b_note,'cut'),(6.32,c_charge,'whip'),(7.80,c_count,'cut'),(10.86,c_easy,'cut'),(11.96,d_boat,'whip'),(13.44,d_globe,'zoom'),(15.34,e_carrier,'cut'),(17.66,e_half,'cut'),(20.24,f_saw,'whip'),(23.40,f_granny,'cut'),(25.28,g_map,'zoom'),(28.28,g_walk,'cut'),(29.96,g_awk,'cut'),(31.12,h_map,'whip'),(33.16,h_jets,'cut'),(34.64,h_easy,'whip'),(36.04,i_plant,'cut'),(37.48,i_wait,'cut'),(38.36,i_rule,'cut'),(42.14,j_army,'cut'),(45.46,j_bars,'cut'),(47.90,j_math,'zoom'),(49.74,k_boss,'cut'),(51.34,k_shut,'cut'),(53.62,k_phone,'cut'),(54.46,k_cup,'cut'),(57.52,l_day3,'whip'),(60.26,m_guess,'cut'),(62.32,n_nobody,'cut'),(64.96,n_hold,'whip'),(67.16,o_dark,'black'),(70.08,p_end,'whip')]
END=73.5
