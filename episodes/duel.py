"""Shared cast and props for the 'who would win?' series: generic fighters in national colours, flags, vehicles. No leaders, no religious symbols beyond national flags, no brand logos."""
import sys,os,math,importlib.util
_H=os.path.dirname(os.path.abspath(__file__))
_s=importlib.util.spec_from_file_location('anz',os.path.join(_H,'aus_nzl/scenes.py'));an=importlib.util.module_from_spec(_s);_s.loader.exec_module(an)
globals().update({k:v for k,v in vars(an).items() if not k.startswith('__')})
C_['h']=(.02,.16,.62)
def cres(loc,r,m,p=None,th=.014,off=.26,ri=.80):
    """crescent, opening toward +x"""
    n=28;a0=math.acos((1+off*off-ri*ri)/(2*off));O=[(cos(a0+(2*pi-2*a0)*i/n),sin(a0+(2*pi-2*a0)*i/n)) for i in range(n+1)];b0=math.atan2(sin(a0),cos(a0)-off);I=[(off+ri*cos(-b0-(2*pi-2*b0)*i/n),ri*sin(-b0-(2*pi-2*b0)*i/n)) for i in range(n+1)];I=I[::-1]
    V=[(x*r,-th/2,z*r) for x,z in O+I]+[(x*r,th/2,z*r) for x,z in O+I];k=n+1;F=[(i,i+1,k+i+1,k+i) for i in range(n)];me=bpy.data.meshes.new('cr');me.from_pydata(V,[],F+[tuple(2*k+j for j in reversed(f)) for f in F]);me.materials.append(m);o=bpy.data.objects.new('cr',me);lib.S.collection.objects.link(o);o.location=loc;o.parent=p;return o
FW_=lambda:mat('flw',(.93,.93,.93),.7,emit=.10);FR_=lambda:mat('flr',(.80,.02,.03),.7,emit=.12);FB_=lambda:mat('flg_',(.02,.14,.60),.7,emit=.12)
def flg(k,p=None,s=1.,h=1.5):
    """national flag on a pole; returns root, cloth"""
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);w=FW_();r=FR_();b=FB_()
    if k=='gr':
        [box((.42,0,.24-.06*i),(.84,.02,.06),b if i%2==0 else w,f,bev=0) for i in range(9)];box((.15,-.004,.12),(.30,.024,.30),b,f,bev=0);box((.15,-.010,.12),(.30,.024,.06),w,f,bev=0);box((.15,-.010,.12),(.06,.024,.30),w,f,bev=0)
    elif k=='tr': box((.42,0,0),(.84,.02,.56),r,f,bev=0);cres((.30,-.016,0),.145,w,f);q=star((.475,-.018,0),.075,w,f)
    elif k=='fr': [box((.14+.28*i,0,0),(.28,.02,.56),m,f,bev=0) for i,m in enumerate((b,w,r))]
    elif k=='us': [box((.42,0,.24-.08*i),(.84,.02,.08),r if i%2==0 else w,f,bev=0) for i in range(7)];box((.18,-.006,.12),(.36,.024,.32),b,f,bev=0);[star((.07+.075*(i%4),-.022,.22-.09*(i//4)),.03,w,f) for i in range(12)]
    return e,f
# ---------------------------------------------------------------- fighters
NAT.update(grc=('hwh',0),tur=('rrr',0),usd=('bwr',0))
def gre(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Greece: striped blue and white jumper, bronze crested helmet pushed up"""
    c=nat('grc',loc,rz,mood,k);H=c.head;hair0(H,mat('grh',(.045,.02,.01),.5));m=mat('brz',(.78,.45,.13),.26,.85);b=mat('crb',(.02,.13,.62),.8,noise=18);lathe([(.44,.0),(.435,.10),(.40,.21),(.30,.31),(.14,.37),(.01,.38)],m,H,40).location=(0,.05,.52);tor((0,.05,.53),.435,.035,m,H)
    [sph((0,.05-.40*cos(a),.60+.46*sin(a)),(.055,.12,.12),b,H,seg=14) for a in[.55+.235*i for i in range(12)]];c.gl=shades(H,gl);return c
def tur(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Turkey: red jumper with crescent and star, red beret"""
    c=nat('tur',loc,rz,mood,k);H=c.head;hair0(H,mat('trh',(.025,.012,.007),.5));w=JM('w',WHC);cres((-.045,-.268,.86),.105,w,c.body,.03);star((.075,-.278,.86),.058,w,c.body);r=mat('brt2',(.62,.012,.018),.85,noise=14);sph((.05,.03,.60),(.46,.44,.20),r,H,rot=(0,.14,0));sph((0,.05,.50),(.385,.36,.20),r,H);tor((0,.01,.53),.365,.035,mat('brb',(.25,.005,.008),.6),H);sph((-.20,-.33,.60),(.055,.02,.055),G(),H,seg=14);c.gl=shades(H,gl);return c
def yes(c,on=1.): c.pose(la=(2.85,-.12),ra=(2.85,-.12),le=.1,re=.1,brow=.2)
def fists(c,t,i=0,d=1): c.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.55,lid=.2,look=(d*.7,0))
def cross_(c,**k): c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,**{**dict(brow=-.4,lid=.25),**k})
# ---------------------------------------------------------------- props
def goat(p=None,k=1.):
    """little white goat facing -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;f=mat('gtw',(.86,.80,.70),.95,noise=22);d=mat('gtd',(.18,.11,.07),.7);sph((0,.18,.52),(.25,.40,.25),f,e);[cap((x,y,.42),(x,y,.05),.055,f,e) for x in(-.14,.14) for y in(-.05,.42)];[sph((x,y,.03),(.065,.075,.04),d,e,seg=12) for x in(-.14,.14) for y in(-.05,.42)];cap((0,-.10,.62),(0,-.25,.86),.12,f,e)
    H=emp((0,-.27,.93),e);sph((0,0,0),(.17,.19,.18),f,H);sph((0,-.17,-.07),(.105,.13,.09),mat('gtm',(.80,.62,.52),.8),H);[sph((x*.035,-.295,-.05),(.012,.008,.016),BLK(),H,seg=8) for x in(-1,1)];[(sph((x*.095,-.135,.06),(.050,.035,.055),mat('eyew',(.95,.95,.95),.12),H,seg=16),sph((x*.098,-.166,.06),(.034,.012,.014),BLK(),H,seg=10),sph((x*.23,.02,.03),(.12,.045,.05),f,H,rot=(0,x*.5,0),seg=14),tube([(x*.07,.03,.15),(x*.10,.10,.30),(x*.13,.22,.36)],.032,d,H)) for x in(-1,1)]
    J=emp((0,-.17,-.13),H);sph((0,0,0),(.08,.10,.045),f,J);cap((0,-.02,-.02),(0,-.01,-.17),.028,f,J);cap((.04,-.10,.02),(.20,-.16,.05),.010,mat('gss',(.15,.50,.05),.7),J);return e,H,J
def drone_(p=None,k=1.,m=None):
    """generic propeller drone, nose toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=m or mat('dro',(.55,.58,.62),.4);sph((0,-.1,0),(.13,.62,.13),m,e);sph((0,-.55,.03),(.12,.18,.13),m,e,seg=18);box((0,-.05,.05),(2.5,.24,.03),m,e,bev=.01);[(box((d*.42,.55,.02),(.05,1.0,.05),m,e,bev=.01),box((d*.24,1.02,.18),(.46,.14,.03),m,e,bev=0,rot=(0,d*-.7,0))) for d in(-1,1)];sph((0,-.50,-.13),.075,BLK(),e,seg=14);q=emp((0,.56,0),e);box((0,0,0),(.60,.02,.06),BLK(),q,bev=0);return e,q
def sam(p=None,k=1.):
    """generic launcher truck with upright tubes"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('smg',(.14,.22,.09),.75);box((0,0,.45),(2.3,.72,.26),m,e,bev=.04);box((-.92,0,.78),(.50,.70,.52),m,e,bev=.06);box((-1.18,0,.86),(.02,.56,.24),mat('wsd',(.06,.10,.14),.05),e,bev=0);[cyl((x,y,.24),.24,.16,BLK(),e,(pi/2,0,0),bev=.04) for x in(-.85,-.2,.35,.9) for y in(-.32,.32)];[cyl((.25+.36*i,y,1.25),.15,1.45,m,e,bev=.03) for i in range(3) for y in(-.18,.18)];return e
def tanks(m,n,cols=4,x0=0,y0=1.,k=.24,dx=.62,dy=.95,seed=1):
    r=random.Random(seed);A=[]
    for i in range(n): e=emp((x0+dx*(i%cols-(cols-1)/2),y0+dy*(i//cols),0));tank2(e,m,k,1);A.append((e,r.random()*6,i))
    return A
def islet(loc,k=1.,seed=1,green=True):
    e=emp(loc);e.scale=(k,)*3;rock((0,0,-.12),1.,(.62,.52,.36),seed,.62,.46,.34,e)
    if green: r=random.Random(seed);[sph((r.uniform(-.28,.28),r.uniform(-.2,.2),.26),(.10,.10,.09),mat('bsh',(.10,.28,.06),.9,noise=10),e,seg=10) for _ in range(4)]
    return e
def hut(p,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,.10),(.24,.20,.20),mat('htw',(.93,.92,.88),.8),e,bev=.015);sph((0,0,.20),(.10,.09,.09),mat('htb',(.03,.18,.68),.5),e,seg=16);box((0,-.102,.06),(.05,.01,.11),mat('htb'),e,bev=0);return e
def seaday(amp=.07): W_((.22,.44,.80),1.,(.80,.88,.95));clouds(24,9,6,(.96,.96,.97));light((-4,-5,6),(0,1,1),820,.8,(1,.93,.80));light((4,-3,3),(0,1,1),220,1,(.6,.8,1));return Sea(cy=10,w=46,d=44,amp=amp,col=(.02,.17,.30))
def night_(): W_((.02,.04,.10),.8,(.10,.12,.22));light((-3,-4,6),(0,1,1),420,.8,(.65,.80,1));light((3,-3,3),(0,1,1),220,.8,(1,.75,.55));return Sea(cy=10,w=46,d=44,amp=.09,col=(.01,.05,.10))
def flash_(x=.6,n=1100): return light((x,-2.4,2.4),(0,.7,1.4),0,.2)
GRT=lambda:mat('grt',(.35,.68,1),.4,emit=2.2);TRT=lambda:mat('trt',(1,.16,.14),.4,emit=2.4)
