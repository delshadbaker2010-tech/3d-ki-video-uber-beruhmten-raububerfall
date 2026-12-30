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
# ---------------------------------------------------------------- Korea
def disc(loc,r,m,p=None,a0=0,a1=2*pi,th=.012,n=32):
    P=[(r*cos(a0+(a1-a0)*i/n),r*sin(a0+(a1-a0)*i/n)) for i in range(n+1)];k=n+1;me=bpy.data.meshes.new('ds');me.from_pydata([(x,-th/2,z) for x,z in P]+[(x,th/2,z) for x,z in P],[],[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]);me.materials.append(m);o=bpy.data.objects.new('ds',me);lib.S.collection.objects.link(o);o.location=loc;o.parent=p;return o
def taeg(loc,r,p=None,rot=-.55):
    e=emp(loc,p);e.rotation_euler=(0,rot,0);R=FR_();B=FB_();disc((0,0,0),r,R,e,0,pi);disc((0,0,0),r,B,e,pi,2*pi);disc((-r/2,-.008,0),r/2,R,e);disc((r/2,-.008,0),r/2,B,e);return e
_flg0=flg
def flg(k,p=None,s=1.,h=1.5):
    if k not in('kr','kp','cn','jp','in'): return _flg0(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);w=FW_();r=FR_();b=FB_();k_=BLK();y=mat('fly',(1,.72,.03),.6,emit=.25)
    if k=='kr':
        box((.42,0,0),(.84,.02,.56),w,f,bev=0);taeg((.42,-.016,0),.135,f)
        for x,z,a in((.17,.17,.6),(.67,.17,-.6),(.17,-.17,-.6),(.67,-.17,.6)): q=emp((x,-.014,z),f);q.rotation_euler=(0,a+pi/2,0);[box((0,0,.032*i),(.12,.012,.018),k_,q,bev=0) for i in(-1,0,1)]
    elif k=='kp': [box((.42,0,z),(.84,.02,h_),m,f,bev=0) for z,h_,m in((.235,.09,b),(.175,.03,w),(0,.32,r),(-.175,.03,w),(-.235,.09,b))];disc((.30,-.014,0),.125,w,f);star((.30,-.024,0),.115,r,f)
    elif k=='cn': box((.42,0,0),(.84,.02,.56),r,f,bev=0);star((.16,-.014,.12),.095,y,f);[star((x,-.014,z),.035,y,f) for x,z in((.31,.21),(.36,.14),(.36,.05),(.31,-.02))]
    elif k=='jp': box((.42,0,0),(.84,.02,.56),w,f,bev=0);disc((.42,-.014,0),.165,r,f)
    elif k=='in': [box((.42,0,z),(.84,.02,.187),m,f,bev=0) for z,m in((.187,mat('flo',(1,.38,.03),.7,emit=.12)),(0,w),(-.187,mat('fln',(.02,.35,.05),.7,emit=.12)))];tor((.42,-.014,0),.075,.010,b,f,(pi/2,0,0));[cap((.42,-.014,0),(.42+.075*cos(a),-.014,.075*sin(a)),.004,b,f) for a in[i*pi/6 for i in range(12)]]
    return e,f
NAT.update(skr=('www',0),nkr=('hrh',0))
def skr(loc,rz=0,mood='smirk',k=1.,gl=False):
    """South Korea: white jumper with the red and blue circle, pastel hair and headphones"""
    c=nat('skr',loc,rz,mood,k);H=c.head;h=mat('skh',(.62,.30,.75),.45);sph((0,.055,.46),(.375,.335,.33),h,H,seg=36);[sph((-.24+.12*i,-.17,.64+.03*sin(i*.8)),(.10,.17,.10),h,H,rot=(.45,.15*(i-2),.25)) for i in range(5)];taeg((0,-.268,.86),.125,c.body);d=mat('hps',(.03,.03,.04),.35);tor((0,.03,.44),.415,.035,d,H,(pi/2,0,0));[(cyl((x*.40,.03,.40),.115,.10,d,H,(0,pi/2,0),bev=.03),cyl((x*.455,.03,.40),.07,.02,mat('hpn',(.2,.8,1),.4,emit=2),H,(0,pi/2,0))) for x in(-1,1)];c.gl=shades(H,gl);return c
def nkr(loc,rz=0,mood='smirk',k=1.,gl=False):
    """North Korea: blue and red jumper with a star, big peaked cap (no resemblance to any leader)"""
    c=nat('nkr',loc,rz,mood,k);H=c.head;hair0(H,mat('nkh',(.02,.012,.008),.5));g=mat('pkc',(.16,.20,.08),.75);cyl((0,.03,.56),.375,.14,mat('pkb',(.55,.02,.02),.6),H,bev=.02);cyl((0,.02,.71),.40,.15,g,H,r2=.56,bev=.03);cyl((0,.02,.80),.56,.05,g,H,bev=.02);sph((0,-.31,.50),(.26,.16,.03),BLK(),H,rot=(.25,0,0));star((0,-.52,.72),.075,G(),H);disc((0,-.262,.84),.125,JM('w',WHC),c.body);star((0,-.275,.84),.115,JM('r',REDC),c.body);c.gl=shades(H,gl);return c
def tballoon(p=None,k=1.,c=(.90,.90,.92)):
    """balloon with a rubbish bag"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bln%d'%int(c[1]*99),c,.25,emit=.05);sph((0,0,.62),(.30,.30,.37),m,e,seg=28);sph((0,0,.24),(.04,.04,.04),m,e,seg=10);cap((0,0,.24),(0,0,-.10),.007,WHT(),e);b=mat('tbg',(.05,.055,.06),.35);sph((0,0,-.28),(.18,.17,.18),b,e,seg=18);sph((0,0,-.09),(.05,.05,.07),b,e,seg=10);r=random.Random(int(k*99));[box((r.uniform(-.14,.14),r.uniform(-.16,-.05),-.18+r.uniform(-.05,.08)),(.08,.06,.05),mat('tr%d'%i,q,.7),e,bev=.01,rot=(r.random()*3,r.random()*3,0)) for i,q in enumerate(((.80,.70,.40),(.65,.10,.08),(.10,.40,.65)))];return e
def biplane(p=None,k=1.):
    """old generic biplane, nose toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('bpw',(.58,.38,.18),.8,noise=6);g=mat('bpg',(.20,.24,.10),.8);o=lathe([(.01,-1.0),(.22,-.95),(.27,-.6),(.27,.1),(.18,.8),(.07,1.4),(.01,1.45)],g,e,24);o.rotation_euler=(-pi/2,0,0);[box((0,-.35,z),(L,.46,.04),w,e,bev=.015) for z,L in((.52,3.1),(-.14,2.5))];[cap((x,y,-.14),(x,y,.52),.02,w,e) for x in(-1.05,-.55,.55,1.05) for y in(-.50,-.20)];[cap((x,-.35,-.14),(x*1.9 if abs(x)<.6 else x*.52,-.35,.52),.008,BLK(),e) for x in(-1.05,-.55,.55,1.05)];box((0,1.25,.06),(1.0,.30,.03),w,e,bev=.01);box((0,1.30,.28),(.03,.30,.46),w,e,bev=.01);[cyl((x,-.55,-.52),.15,.08,BLK(),e,(0,pi/2,0),bev=.02) for x in(-.35,.35)];[cap((x*.6,-.45,-.15),(x,-.55,-.52),.022,DST(),e) for x in(-.35,.35)];q=emp((0,-1.02,0),e);box((0,0,0),(1.15,.03,.11),w,q,bev=.02);sph((0,0,0),(.07,.09,.07),BLK(),q,seg=12);return e,q
def cannon(p=None,k=1.):
    """generic long gun, barrel toward -y and up"""
    e=emp((0,0,0),p);e.scale=(k,)*3;g=mat('cng',(.17,.21,.09),.75);box((0,.3,.42),(.8,1.6,.34),g,e,bev=.06);[box((d*.44,.3,.30),(.22,1.8,.50),DST(),e,bev=.14) for d in(-1,1)];b=emp((0,.1,.72),e);b.rotation_euler=(-.55,0,0);cap((0,0,0),(0,-1.9,0),.075,g,b);cyl((0,-1.9,0),.11,.22,g,b,(pi/2,0,0),bev=.02);box((0,.1,0),(.42,.6,.32),g,b,bev=.05);fl=sph((0,-2.25,0),(.24,.40,.24),mat('mzf',(1,.62,.15),.4,emit=9),b,seg=14);return e,b,fl
def skyline(n=26,seed=3,y=3.,w=7.,lit=False,h=(1.,3.2)):
    r=random.Random(seed);A=[];wn=mat('cwl',(1,.80,.42),.4,emit=2.4) if lit else mat('cwd',(.35,.60,.80),.1,emit=.08)
    for i in range(n):
        x=-w/2+w*((i*.618)%1);yy=y+.35*(i%5)+r.uniform(0,.2);H=r.uniform(*h);b=r.uniform(.38,.62);box((x,yy,H/2),(b,.4,H),mat('cb%d'%(i%4),((.35,.42,.52),(.52,.50,.48),(.28,.33,.42),(.60,.58,.56))[i%4] if not lit else ((.05,.06,.10),(.07,.07,.10),(.04,.05,.09),(.06,.05,.08))[i%4],.6),None,bev=.01)
        for zz in range(int(H/.24)-1):
            for xx in(-1,0,1):
                if r.random()<(.55 if lit else .95): A.append(box((x+xx*b*.29,yy-.205,.26+.24*zz),(b*.17,.012,.12),wn,None,bev=0))
    return A
def wire(y,x0=-2.4,x1=2.4,h=1.15):
    m=STEEL();n=9;[cap((x0+(x1-x0)*i/(n-1),y,0),(x0+(x1-x0)*i/(n-1),y,h),.028,m) for i in range(n)];[cap((x0,y,h*z),(x1,y,h*z),.009,m) for z in(.25,.5,.75,.97)];tube([(x0+(x1-x0)*i/90,y+.10*cos(i*1.1),h+.10+.10*sin(i*1.1)) for i in range(91)],.008,m)
SKT=lambda:mat('skt',(.45,.72,1),.4,emit=2.2);NKT=lambda:mat('nkt',(1,.16,.14),.4,emit=2.4);NVT=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
# ---------------------------------------------------------------- mountains, helicopter, China vs. India
def peak(loc,r=1.4,h=2.6,seed=1,snow_=.55,p=None):
    """jagged mountain with a snow cap"""
    R_=random.Random(seed);n=22;L=9;V=[];F=[];rk=mat('pkr',(.26,.24,.25),.95,noise=4);sn=mat('pks',(.88,.92,.98),.7,noise=8);J=[R_.uniform(.78,1.18) for _ in range(n)]
    for l in range(L):
        z=l/L;q=(1-z)**1.12
        for i in range(n): a=2*pi*i/n;j=1+(J[i]-1)*(1-.3*z)+R_.uniform(-.07,.07);V.append((r*q*j*cos(a),r*q*j*sin(a),h*(z+R_.uniform(-.025,.025)*(l>0))))
    V.append((0,0,h));f2=[]
    for l in range(L-1):
        for i in range(n): F.append((l*n+i,l*n+(i+1)%n,(l+1)*n+(i+1)%n,(l+1)*n+i));f2.append((l+.5)/L>snow_+.10*sin(i*2.1)+.05*sin(i*5.3))
    for i in range(n): F.append(((L-1)*n+i,(L-1)*n+(i+1)%n,L*n));f2.append(True)
    me=bpy.data.meshes.new('pk');me.from_pydata(V,[],F);me.materials.append(rk);me.materials.append(sn)
    for q,b in zip(me.polygons,f2): q.material_index=int(b)
    o=bpy.data.objects.new('pk',me);lib.S.collection.objects.link(o);o.location=loc;o.parent=p;return o
def ridge(y=5.,n=7,w=9.,h=(2.4,4.2),seed=3): r=random.Random(seed);return [peak((-w/2+w*i/(n-1)+r.uniform(-.3,.3),y+r.uniform(-.6,.9),-.1),r.uniform(1.5,2.1),r.uniform(*h),seed*20+i) for i in range(n)]
def alps(night=False):
    if night: W_((.012,.018,.045),.6,(.05,.06,.12));light((-3,-4,6),(0,1,1),260,.9,(.6,.75,1))
    else: W_((.10,.30,.78),1.,(.70,.84,.98));light((-4,-5,7),(0,2,1.4),900,.8,(1,.93,.82));light((4,-3,3),(0,2,1),220,1,(.6,.8,1))
    box((0,10,-.06),(40,40,.1),mat('snf',(.84,.88,.95),.85,noise=6),None,bev=0)
def heli(p=None,k=1.,m=None):
    """generic helicopter, nose toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=m or mat('hlg',(.16,.24,.10),.6);sph((0,0,0),(.62,.34,.36),m,e,seg=28);sph((-.34,0,.05),(.32,.29,.27),mat('hlw',(.05,.09,.14),.05),e,seg=22);cap((.45,0,.08),(1.55,0,.20),.07,m,e);box((1.58,0,.38),(.20,.04,.42),m,e,bev=.01);[cap((-.45,d*.28,-.46),(.45,d*.28,-.46),.03,BLK(),e) for d in(-1,1)];[cap((x,d*.18,-.25),(x,d*.28,-.46),.02,BLK(),e) for x in(-.25,.25) for d in(-1,1)];cap((0,0,.3),(0,0,.52),.04,BLK(),e);q=emp((0,0,.53),e);[box((0,0,0),(2.5,.10,.02),BLK(),q,bev=0,rot=(0,0,a)) for a in(0,pi/2)];s=emp((1.60,-.05,.42),e);[box((0,0,0),(.42,.02,.05),BLK(),s,bev=0,rot=(0,a,0)) for a in(0,pi/2)];return e,q,s
_flg1=flg
def flg(k,p=None,s=1.,h=1.5):
    if k!='ru': return _flg1(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);[box((.42,0,z),(.84,.02,.187),m,f,bev=0) for z,m in((.187,FW_()),(0,FB_()),(-.187,FR_()))];return e,f
CHT=lambda:mat('cht',(1,.20,.12),.4,emit=2.4);INT=lambda:mat('int',(1,.52,.08),.4,emit=2.3)
# ---------------------------------------------------------------- Japan
NAT.update(jpn=('www',0))
def jpn(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Japan: white jumper with the red sun, spiky anime hair, red and white headband"""
    c=nat('jpn',loc,rz,mood,k);H=c.head;h=mat('jph',(.018,.016,.030),.4);sph((0,.06,.46),(.375,.335,.33),h,H,seg=36)
    for x,y,z,a,b,L in((-.30,.02,.62,-.9,0,.34),(-.16,.0,.74,-.45,0,.40),(.02,.0,.80,.05,0,.44),(.20,.0,.74,.55,0,.40),(.32,.04,.60,1.0,0,.32),(-.10,.20,.72,-.3,.8,.36),(.14,.22,.70,.4,.8,.36)):
        e=emp((x,y,z),H);e.rotation_euler=(-b,a,0);lathe([(.15,-.12),(.13,.05),(.07,.22),(.004,L)],h,e,14)
    for i in range(5): e=emp((-.24+.12*i,-.27,.60),H);e.rotation_euler=(2.55,.22*(i-2),0);lathe([(.085,-.06),(.075,.05),(.003,.20)],h,e,12)
    tor((0,.02,.50),.392,.036,WHT(),H);disc((0,-.415,.50),.055,FR_(),H,th=.03);disc((0,-.268,.86),.125,JM('r',REDC),c.body);c.gl=shades(H,gl);return c
def warship(p=None,k=1.,c=(.36,.40,.44)):
    """generic modern warship, bow toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('wsp%d'%int(c[0]*99),c,.5);d=mat('wsd',(.12,.13,.15),.6)
    V=[(-.28,1.5,0),(.28,1.5,0),(.30,-.7,0),(0,-1.55,0),(-.30,-.7,0),(-.36,1.55,.34),(.36,1.55,.34),(.38,-.8,.36),(0,-1.95,.46),(-.38,-.8,.36)];me=bpy.data.meshes.new('ws');me.from_pydata(V,[],[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9),(5,6,7,8,9),(4,3,2,1,0)]);me.materials.append(m);o=bpy.data.objects.new('ws',me);lib.S.collection.objects.link(o);o.parent=e
    box((0,-.10,.52),(.44,.80,.36),m,e,bev=.04);box((0,-.28,.80),(.34,.36,.24),m,e,bev=.04);box((0,-.465,.82),(.28,.02,.07),d,e,bev=0);cap((0,-.1,.9),(0,-.1,1.45),.03,d,e);box((0,-.1,1.30),(.30,.04,.05),d,e,bev=0);box((0,.55,.50),(.26,.30,.32),d,e,bev=.03);sph((0,-1.05,.46),(.11,.13,.10),m,e,seg=14);cap((0,-1.1,.50),(0,-1.48,.56),.022,d,e);return e
def sushi(p=None,k=1.,face=True):
    """salmon sushi with a face"""
    e=emp((0,0,0),p);e.scale=(k,)*3;r=mat('rice',(.94,.93,.88),.8,noise=30);s=mat('slm',(1,.32,.12),.35);box((0,0,.20),(.92,.50,.38),r,e,bev=.16);box((0,0,.45),(1.06,.56,.16),s,e,bev=.07);[box((x,0,.535),(.03,.50,.012),mat('sll',(1,.72,.55),.4),e,bev=0,rot=(0,0,.35)) for x in(-.32,-.10,.12,.34)]
    if face: [(sph((d*.17,-.25,.25),(.075,.04,.09),mat('eyew',(.95,.95,.95),.12),e,seg=16),sph((d*.17-.0,-.285,.25),(.035,.02,.045),BLK(),e,seg=12)) for d in(-1,1)];tube([(-.07,-.262,.13),(0,-.268,.10),(.07,-.262,.13)],.014,BLK(),e)
    return e
# ---------------------------------------------------------------- Morocco (Atlas lion) and Algeria (fennec fox), the nicknames of their football teams
def _shirt(c,m,m2=None):
    f=_rad;o=lathe([(.01,.52)]+[(f(z)*1.045,z) for z in(.54,.62,.72,.82,.92,1.02,1.10)]+[(.10,1.17),(.01,1.18)],m,c.body,36);o.scale=(1,.87,1)
    if m2: q=lathe([(f(z)*1.06,z) for z in(.80,.84,.88,.92,.96)],m2,c.body,36);q.scale=(1,.87,1)
    for e in c.arm: cap((0,0,.0),(0,0,-.13),.092,m,e)
def lion(loc,rz=0,mood='smirk',scale=1.05,gl=False):
    """Morocco: Atlas lion with a big mane, red shirt and green star"""
    f=mat('lif',(.80,.47,.16),.92,noise=22);w=FW();n=mat('lim',(.24,.085,.025),.95,noise=14);c,H=_beast(loc,rz,mood,scale,f,w);r=random.Random(3)
    for q,(R,y,k,s) in enumerate(((.43,.10,15,.150),(.50,.20,17,.165))): [sph((R*cos(a)*1.0,y,.36+R*1.0*sin(a)),(s,.13,s),n,H,seg=16) for a in[2*pi*i/k+.2*q for i in range(k)]]
    [sph((-.14+.07*i,-.12,.735),(.075,.13,.08),n,H,seg=14) for i in range(5)]
    [sph((d*.075,-.285,.185),(.125,.115,.105),w,H,seg=28) for d in(-1,1)];sph((0,-.24,.10),(.15,.12,.08),w,H,seg=20);sph((0,-.405,.262),(.070,.042,.046),mat('lns',(.10,.035,.03),.35),H,seg=20)
    [(sph((d*.27,-.03,.72),(.10,.06,.10),f,H,seg=20),sph((d*.27,-.08,.72),(.058,.03,.058),w,H,seg=14)) for d in(-1,1)];[cap((d*.13,-.385,.185+.028*j),(d*.33,-.36,.165+.055*j),.0045,w,H) for d in(-1,1) for j in(0,1)]
    tube([(0,.22,.55),(.10,.42,.50),(.26,.50,.62),(.32,.48,.82)],.035,f,c.body);sph((.33,.475,.88),(.09,.09,.11),n,c.body,seg=14);_shirt(c,JM('mr',(.62,.012,.022)));g=mat('mgs',(.01,.34,.12),.6,emit=.1);star((0,-.30,.86),.12,g,c.body);c.gl=shades(H,gl);c.gl.location.y=-.03;return c
def fennec(loc,rz=0,mood='smirk',scale=1.05,gl=False):
    """Algeria: fennec fox with huge ears, green and white shirt with crescent and star"""
    f=mat('fnf',(.86,.62,.34),.92,noise=22);w=FW();p=mat('fnp',(.86,.52,.42),.85);c,H=_beast(loc,rz,mood,scale,f,w)
    for d in(-1,1): e=emp((d*.23,.05,.62),H);e.rotation_euler=(0,d*.36,0);a=lathe([(.02,-.05),(.15,.05),(.185,.20),(.14,.42),(.05,.62),(.005,.70)],f,e,22);a.scale=(1,.42,1);b=lathe([(.01,.02),(.10,.08),(.125,.21),(.09,.40),(.03,.56),(.004,.60)],p,e,18);b.scale=(1,.30,1);b.location=(0,-.045,0)
    [sph((d*.19,-.20,.235),(.16,.13,.115),w,H,seg=22) for d in(-1,1)];lathe([(.15,-.02),(.115,.09),(.065,.17),(.02,.21)],w,H,20).rotation_euler=(pi/2+.10,0,0);H.children[-1].location=(0,-.24,.225);sph((0,-.455,.255),(.048,.040,.040),BLK(),H,seg=14)
    [cap((d*.12,-.36,.19+.028*j),(d*.33,-.33,.165+.055*j),.0045,w,H) for d in(-1,1) for j in(0,1)]
    tube([(0,.22,.55),(.14,.44,.52),(.32,.52,.70),(.36,.48,.95)],.085,f,c.body);sph((.365,.475,1.0),(.10,.10,.13),w,c.body,seg=14);_shirt(c,JM('aw',(.90,.90,.88)),JM('ag',(.01,.33,.12)));m=FR_();cres((-.03,-.30,.74),.085,m,c.body,.03);star((.035,-.31,.74),.048,m,c.body);c.gl=shades(H,gl);c.gl.location.y=-.03;return c
_flg2=flg
def flg(k,p=None,s=1.,h=1.5):
    if k not in('ma','dz'): return _flg2(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);r=FR_();g=mat('flgn',(.01,.30,.09),.7,emit=.12)
    if k=='ma': box((.42,0,0),(.84,.02,.56),r,f,bev=0);P=[(.42+.17*cos(pi/2+2*pi*i*2/5),-.018,.17*sin(pi/2+2*pi*i*2/5)) for i in range(6)];[cap(P[i],P[i+1],.013,g,f) for i in range(5)]
    else: box((.21,0,0),(.42,.02,.56),g,f,bev=0);box((.63,0,0),(.42,.02,.56),FW_(),f,bev=0);cres((.40,-.016,0),.145,r,f);star((.49,-.024,0),.065,r,f)
    return e,f
MAT_=lambda:mat('mrt',(1,.14,.14),.4,emit=2.4);DZT=lambda:mat('dzt',(.15,1,.35),.4,emit=2.0)
# ---------------------------------------------------------------- Egypt (pharaoh, nickname of the football team) and Ethiopia (Walia ibex, nickname of the football team)
NAT.update(egy=('rwr',0))
def egy(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Egypt: red, white and black jumper, striped gold and blue headdress"""
    c=nat('egy',loc,rz,mood,k);H=c.head;g=mat('nmg',(.95,.60,.08),.32,.5);b=mat('nmb',(.02,.10,.42),.5)
    sph((0,.055,.46),(.392,.350,.332),g,H,seg=40);[tube([(.398*cos(q)*sin(a),.055-.356*cos(a),.46+.338*sin(q)*sin(a)) for q in[pi*(.04+.92*i/16) for i in range(17)]],.013,b,H) for a in(.62,.86,1.10,1.36,1.62,1.9)]
    for d in(-1,1):
        e=emp((d*.375,.0,.20),H);e.rotation_euler=(0,-d*.10,0);[box((0,0,.20-.085*i),(.15+.012*i,.20,.080),g if i%2 else b,e,bev=.02) for i in range(7)]
    tor((0,.015,.535),.378,.038,g,H);[sph((0,-.375-.02*i,.55+.055*i),(.032,.034,.04),b if i%2 else g,H,seg=12) for i in range(4)];cap((0,-.33,.02),(0,-.36,-.16),.036,b,H)
    disc((0,-.268,.86),.105,mat('egd',(.85,.55,.08),.4,.4),c.body);star((0,-.280,.86),.075,JM('r',REDC),c.body);c.gl=shades(H,gl);return c
def ibex(loc,rz=0,mood='smirk',scale=.98,gl=False):
    """Ethiopia: Walia ibex with big ridged horns, green shirt with yellow and red bands"""
    f=mat('ibf',(.36,.19,.085),.95,noise=24);w=mat('ibw',(.86,.78,.66),.95,noise=24);hn=mat('ibh',(.13,.085,.055),.6);c,H=_beast(loc,rz,mood,scale,f,w)
    sph((0,-.25,.20),(.195,.19,.165),w,H,seg=30);sph((0,-.41,.285),(.090,.045,.045),mat('ibn',(.10,.05,.035),.5),H,seg=20);[sph((d*.40,.04,.42),(.150,.05,.070),f,H,rot=(0,d*.40,0),seg=20) for d in(-1,1)];lathe([(.005,-.34),(.045,-.22),(.075,-.06),(.06,.04)],f,H,16).location=(0,-.29,.05)
    for d in(-1,1):
        Q=[(d*(.13+.17*s),.02-.10*sin(s*2.4)+.42*s*s,.64+.62*sin(s*1.75)) for s in[i/22 for i in range(23)]];[sph(q,(.082*(1-.62*i/22),)*3,hn,H,seg=12) for i,q in enumerate(Q)];[tor(Q[i],.080*(1-.55*i/22),.016,hn,H,(.4+.05*i,0,0)) for i in range(2,20,3)]
    _shirt(c,mat('ibs',(.01,.36,.10),.85,noise=16))
    for z,m in((.92,mat('iby',(1,.66,.02),.8)),(.80,mat('ibr',(.72,.015,.02),.8))): q=lathe([(_rad(z-.055)*1.06,z-.055),(_rad(z)*1.07,z),(_rad(z+.055)*1.06,z+.055)],m,c.body,36);q.scale=(1,.87,1)
    disc((0,-.292,.86),.088,mat('ibb',(.01,.14,.62),.6),c.body);star((0,-.302,.86),.072,mat('iby'),c.body);c.gl=shades(H,gl);return c
_flg3=flg
def flg(k,p=None,s=1.,h=1.5):
    if k not in('eg','et'): return _flg3(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);M=(FR_(),FW_(),mat('flk',(.012,.012,.014),.7)) if k=='eg' else (mat('flgn',(.01,.30,.09),.7,emit=.12),mat('fly',(1,.72,.03),.6,emit=.25),FR_());[box((.42,0,z),(.84,.02,.187),m,f,bev=0) for z,m in zip((.187,0,-.187),M)]
    if k=='eg': g=mat('egg',(.75,.48,.06),.4,.4);sph((.42,-.012,-.005),(.035,.012,.060),g,f,seg=12);[box((.42+d*.045,-.013,.012),(.055,.012,.075),g,f,bev=.01,rot=(0,d*.35,0)) for d in(-1,1)];sph((.42,-.014,.062),(.018,.012,.018),g,f,seg=10)
    else: disc((.42,-.014,0),.125,FB_(),f);star((.42,-.022,0),.105,mat('fly'),f)
    return e,f
EGT=lambda:mat('egt',(1,.62,.10),.4,emit=2.4);ETT=lambda:mat('ett',(.20,1,.35),.4,emit=2.0)
def pyramid(loc,k=1.):
    m=mat('pyr',(.78,.54,.26),.9,noise=14);e=emp(loc);e.scale=(k,)*3;n=11
    for i in range(n): s=2.2*(1-i/n);box((0,0,.14*i+.07),(s,s,.142),m,e,bev=.012)
    return e
def dam(p=None,k=1.,w=4.6,h=2.1):
    """concrete gravity dam with spillways"""
    e=emp((0,0,0),p);e.scale=(k,)*3;c=mat('dmc',(.52,.53,.54),.85,noise=7);d=mat('dmd',(.30,.31,.33),.8);W=mat('dmw',(.80,.92,1),.3,emit=.25);n=9
    for i in range(n):
        x=-w/2+w*(i+.5)/n;me=bpy.data.meshes.new('dm');b=w/n*.49;P=[(-b,.0,0),(b,.0,0),(b,.9,0),(-b,.9,0),(-b,.62,h),(b,.62,h),(b,.9,h),(-b,.9,h)];me.from_pydata([(x+a,y,z) for a,y,z in P],[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]);me.materials.append(c);o=bpy.data.objects.new('dm',me);lib.S.collection.objects.link(o);o.parent=e;box((x+w/n/2,.60,h/2+.06),(.06,.66,h+.12),d,e,bev=.01)
    box((0,.74,h+.05),(w,.42,.10),d,e,bev=.01);[box((-w/2+.25+.5*i,.55,h+.16),(.04,.03,.14),d,e,bev=0) for i in range(int(w/.5))];wt=[box((-w/2+w*(i+.5)/n,.27,h/2),(w/n*.55,.05,h*1.02),W,e,bev=0,rot=(-.29,0,0)) for i in(3,4,5)];return e,wt
# ---------------------------------------------------------------- Spain (bull) for Spain vs. Morocco
def toro(loc,rz=0,mood='smirk',scale=.98,gl=False):
    """Spain: chunky dark brown bull, short light horns, red shirt with a yellow band"""
    f=mat('tof',(.075,.038,.024),.92,noise=22);w=mat('tow',(.62,.42,.31),.9,noise=18);hn=mat('toh',(.88,.80,.62),.4);c,H=_beast(loc,rz,mood,scale,f,w)
    sph((0,-.27,.175),(.225,.17,.145),w,H,seg=32);[sph((d*.085,-.432,.215),(.034,.018,.026),mat('ton',(.05,.02,.018),.5),H,seg=14) for d in(-1,1)];r=tor((0,-.445,.145),.062,.011,G(),H,(pi/2-.2,0,0))
    for d in(-1,1):
        Q=[(d*(.22+.36*sin(q*1.35)),.02-.10*q,.56+.34*q*q) for q in[i/14 for i in range(15)]];[sph(q,(.085*(1-.75*i/14),)*3,hn if i>3 else mat('to2',(.30,.20,.13),.6),H,seg=14) for i,q in enumerate(Q)]
        sph((d*.41,.05,.40),(.135,.045,.075),f,H,rot=(0,d*.25,0),seg=18)
    [sph((-.12+.08*i,-.16,.70+.03*(i%2)),(.075,.10,.075),mat('toc',(.035,.017,.011),.95,noise=14),H,seg=14) for i in range(4)];tube([(0,.22,.50),(.12,.44,.44),(.30,.52,.36),(.42,.50,.18)],.024,f,c.body);sph((.43,.50,.13),(.06,.06,.09),mat('toc'),c.body,seg=12)
    _shirt(c,mat('tsr',(.66,.012,.018),.85,noise=16))
    for z in(.86,): q=lathe([(_rad(z-.09)*1.06,z-.09),(_rad(z)*1.07,z),(_rad(z+.09)*1.06,z+.09)],mat('tsy',(1,.60,.02),.8),c.body,36);q.scale=(1,.87,1)
    c.gl=shades(H,gl);c.gl.location.y=-.02;return c
_flg4=flg
def flg(k,p=None,s=1.,h=1.5):
    if k!='es': return _flg4(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e);[box((.42,0,z),(.84,.02,w),m,f,bev=0) for z,w,m in((.21,.14,FR_()),(0,.28,mat('fly2',(1,.62,.02),.6,emit=.22)),(-.21,.14,FR_()))];return e,f
SPT=lambda:mat('spt',(1,.66,.08),.4,emit=2.4)
def submarine(p=None,k=1.):
    """generic submarine, bow toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('sbm',(.075,.085,.10),.38);d=mat('sbd',(.03,.034,.04),.5);sph((0,0,0),(.40,2.1,.40),m,e,seg=40);box((0,-.25,.52),(.24,.72,.50),m,e,bev=.09);[box((d_*.34,-.35,.58),(.44,.22,.04),m,e,bev=.015) for d_ in(-1,1)];cap((0,-.25,.7),(0,-.25,1.15),.028,d,e);box((0,-.29,1.15),(.09,.10,.06),d,e,bev=.01);[box((d_*.24,1.75,0),(.5,.26,.04),m,e,bev=.01) for d_ in(-1,1)];box((0,1.75,.24),(.04,.26,.5),m,e,bev=.01);[sph((d_*.10,-1.72,.17),(.05,.05,.03),mat('sbl',(1,.9,.5),.3,emit=3),e,seg=10) for d_ in(-1,1)];return e
def casas(p=None,k=1.,lit=False,seed=2,n=11):
    """little white seaside town"""
    e=emp((0,0,0),p);e.scale=(k,)*3;r=random.Random(seed);w=mat('csw',(.90,.86,.78),.85);t=mat('cst',(.62,.20,.08),.8);g=mat('csg',(1,.72,.30),.4,emit=3.2) if lit else mat('csb',(.08,.18,.28),.2)
    for i in range(n):
        x=-1.0+.40*(i%6)+.12*(i//6);y=.42*(i//6);h=.34+.34*r.random()+.18*(i//6);box((x,y,h/2),(.34,.34,h),w,e,bev=.01);q=cyl((x,y,h+.06),.27,.13,t,e,rot=(0,0,pi/4),v=4,r2=.03);[box((x+dx,y-.176,z),(.06,.01,.09),g,e,bev=0) for dx in(-.08,.08) for z in(h*.35,h*.72)]
    box((.35,.55,.62),(.24,.24,1.24),w,e,bev=.01);cyl((.35,.55,1.33),.20,.24,t,e,rot=(0,0,pi/4),v=4,r2=.01);return e
# ---------------------------------------------------------------- UK and Argentina
NAT.update(gbr=('bwb',0),agn=('sws',0))
def gbr(loc,rz=0,mood='smirk',k=1.,gl=False):
    """UK: blue jumper with a red and white cross badge, bowler hat"""
    c=nat('gbr',loc,rz,mood,k);people.hat(c.head,mat('bwl',(.02,.02,.025),.6),kind='bowler');disc((0,-.268,.86),.115,WHT(),c.body);box((0,-.276,.86),(.19,.012,.045),JM('r',REDC),c.body,bev=0);box((0,-.276,.86),(.045,.012,.19),JM('r',REDC),c.body,bev=0);c.gl=shades(c.head,gl);return c
def agn(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Argentina: sky blue and white stripes, golden sun, dark curls"""
    c=nat('agn',loc,rz,mood,k);_curl(c.head);g=mat('sun_',(1,.62,.03),.4,emit=.4);disc((0,-.272,.86),.062,g,c.body);[cap((.075*cos(a),-.274,.86+.075*sin(a)),(.115*cos(a),-.274,.86+.115*sin(a)),.010,g,c.body) for a in[i*pi/6 for i in range(12)]];c.gl=shades(c.head,gl);return c
def _curl(H):
    m=mat('crl_',(.018,.012,.010),.6);r=random.Random(3)
    for i in range(46):
        a=r.uniform(0,6.28);e=r.uniform(.05,1.45);x,y,z=.36*cos(a)*cos(e),.05+.34*sin(a)*cos(e),.50+.27*sin(e)
        if y<-.12 and z<.60: continue
        sph((x,y,z),r.uniform(.085,.12),m,H,seg=12)
_flg5=flg
def flg(k,p=None,s=1.,h=1.5):
    if k not in('gb','ar'): return _flg5(k,p,s,h)
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.30),e)
    if k=='ar': S_=mat('fls',(.22,.55,.92),.7,emit=.14);[box((.42,0,z),(.84,.02,.187),m,f,bev=0) for z,m in((.187,S_),(0,FW_()),(-.187,S_))];disc((.42,-.014,0),.07,mat('sun_',(1,.62,.03),.4,emit=.4),f)
    else:
        box((.42,0,0),(.84,.02,.56),mat('flb2',(.01,.04,.32),.7,emit=.10),f,bev=0);a=math.atan2(.56,.84);L=.985
        for d in(-1,1): box((.42,-.012,0),(L,.004,.085),FW_(),f,bev=0,rot=(0,d*a,0));box((.42,-.015,0),(L,.004,.032),FR_(),f,bev=0,rot=(0,d*a,0))
        for s_,m,y in((.17,FW_(),-.018),(.10,FR_(),-.021)): box((.42,y,0),(.84,.004,s_),m,f,bev=0);box((.42,y,0),(s_,.004,.56),m,f,bev=0)
    return e,f
GBT=lambda:mat('gbt',(.40,.66,1),.4,emit=2.2);AGT=lambda:mat('agt',(.30,.85,1),.4,emit=2.0)
class Pingu:
    """round little penguin facing -y"""
    def __init__(s,loc,k=1.,rz=0,p=None,f=0):
        s.loc=Vector(loc);s.f=f;e=s.root=emp(loc,p);e.scale=(k,)*3;e.rotation_euler=(0,0,rz);s.rz=rz;B=mat('pgb',(.018,.022,.035),.55);W=mat('pgw',(.93,.92,.88),.7);O=mat('pgo',(1,.38,.03),.5);b=s.body=emp((0,0,0),e)
        sph((0,.02,.46),(.33,.29,.44),B,b,seg=28);sph((0,-.075,.42),(.265,.235,.365),W,b,seg=26);H=s.head=emp((0,0,.92),b);sph((0,0,0),(.255,.235,.235),B,H,seg=26);[sph((d*.095,-.075,-.012),(.115,.172,.135),W,H,seg=20) for d in(-1,1)]
        s.eye=[sph((d*.098,-.232,.03),(.036,.022,.045),BLK(),H,seg=14) for d in(-1,1)];[sph((d*.098-.012,-.253,.048),.011,WHT(),H,seg=8) for d in(-1,1)];s.jaw=lathe([(.0,-.10),(.025,-.07),(.048,.0)],O,H,14);s.jaw.location=(0,-.25,-.055);s.jaw.rotation_euler=(-pi/2+.2,0,0);q=lathe([(.0,-.13),(.03,-.085),(.060,.0)],O,H,14);q.location=(0,-.25,-.030);q.rotation_euler=(-pi/2,0,0)
        s.w=[]
        for d in(-1,1): a=emp((d*.30,.02,.66),b);sph((d*.035,0,-.20),(.055,.12,.24),B,a,seg=16);s.w.append(a)
        [sph((d*.13,-.10,.03),(.10,.15,.035),O,e,seg=14) for d in(-1,1)]
    def go(s,t,hop=.0,wob=1.,flap=.3,op=0,look=0):
        q=t*9+s.f;s.root.location=s.loc+Vector((0,0,hop*abs(sin(q))));s.body.rotation_euler=(0,.09*wob*sin(q),0);s.head.rotation_euler=(0,0,look);s.jaw.rotation_euler=(-pi/2+.2+.45*op,0,0)
        for d,a in zip((-1,1),s.w): a.rotation_euler=(0,-d*(.25+flap*abs(sin(q*1.3))),0)
        b=(t*.6+s.f)%2.6<.10;[setattr(e,'scale',(.036,.022,.006 if b else .045)) for e in s.eye]
