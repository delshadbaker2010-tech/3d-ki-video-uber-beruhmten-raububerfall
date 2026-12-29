"""Canada vs. Denmark: the friendly 'whisky war' over Hans Island. Generic figures, nobody drinks, no brands; the real people involved are not portrayed."""
import sys,os,math,importlib.util
_H=os.path.dirname(os.path.abspath(__file__))
_s=importlib.util.spec_from_file_location('umx',os.path.join(_H,'../usa_mexico/scenes.py'));um=importlib.util.module_from_spec(_s);_s.loader.exec_module(um)
globals().update({k:v for k,v in vars(um).items() if not k.startswith('__')})
CAR=lambda:mat('car',(1,.20,.16),.4,emit=2.3);DKB=lambda:mat('dkb',(.35,.75,1),.4,emit=2.1)
NAT.update(cn=('rwr',0),dk=('rrr',0))
def ca(loc,rz=0,mood='smirk',k=1.,gl=False,tie=False,arm=False):
    c=nat('cn',loc,rz,mood,k);H=c.head;hair0(H,mat('cnh',(.10,.045,.018),.55))
    if arm: helm(H)
    else: m=JM('r',REDC);sph((0,.02,.60),(.375,.36,.22),m,H);tor((0,.0,.52),.352,.055,JM('w',WHC),H);sph((0,.02,.85),.085,JM('w',WHC),H,seg=16)
    if tie: tie_(c)
    c.gl=shades(H,gl);return c
def dan(loc,rz=0,mood='smirk',k=1.,gl=False,tie=False,arm=False):
    c=nat('dk',loc,rz,mood,k);H=c.head;w=JM('w',WHC);bl=mat('msb',(.80,.52,.14),.55);cap((-.09,-.215,.60),(-.09,-.20,1.08),.045,w,c.body);cap((-.24,-.10,.86),(.24,-.10,.86),.03,w,c.body);tor((0,0,.86),.272,.045,w,c.body)
    m=mat('vkh',(.42,.44,.48),.3,.8);lathe([(.455,.0),(.45,.10),(.41,.22),(.30,.33),(.14,.39),(.01,.40)],m,H,40).location=(0,.05,.53);tor((0,.05,.54),.445,.04,G(),H);horn_(H,mat('hrn',(.88,.82,.66),.5));[sph((x,-.255,z),r,bl,H,seg=16) for x,z,r in((0,.05,.11),(-.14,.10,.10),(.14,.10,.10),(0,-.05,.09))]
    if tie: tie_(c)
    c.gl=shades(H,gl);return c
def tie_(c): n=mat('jkt',(.02,.03,.08),.7);[cap((d*.13,-.20,.55),(d*.11,-.15,1.12),.075,n,c.body) for d in(-1,1)];cap((0,-.285,.62),(0,-.225,1.08),.036,mat('tib',(.05,.12,.45),.4),c.body)
def helm(H): m=mat('hlm',(.10,.17,.06),.8);sph((0,.02,.58),(.41,.40,.25),m,H);tor((0,.02,.55),.40,.035,m,H)
LEAF=[(0,1),(.16,.68),(.36,.78),(.28,.36),(.52,.58),(.60,.44),(.92,.50),(.80,.22),(.94,.12),(.50,-.24),(.56,-.42),(.06,-.34),(.06,-.75)]
def leaf(loc,r,m,p=None):
    V=[(x*r,0,z*r) for x,z in LEAF]+[(-x*r,0,z*r) for x,z in reversed(LEAF[1:])];me=bpy.data.meshes.new('lf');me.from_pydata([(0,0,-.05*r)]+V,[],[(0,1+(i+1)%len(V),1+i) for i in range(len(V))]);me.materials.append(m);o=bpy.data.objects.new('lf',me);lib.S.collection.objects.link(o);o.location=loc;o.parent=p;return o
def flag2(k='ca',p=None,s=1.,h=1.5):
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.28),e);r=mat('flr',(.80,.02,.03),.7,emit=.12);w=mat('flw',(.93,.93,.93),.7,emit=.10)
    if k=='ca': box((.43,0,0),(.84,.02,.48),w,f,bev=0);[box((x,0,0),(.21,.026,.48),r,f,bev=0) for x in(.115,.745)];leaf((.43,-.016,0),.17,r,f)
    else: box((.43,0,0),(.84,.02,.52),r,f,bev=0);box((.43,0,0),(.84,.026,.09),w,f,bev=0);box((.31,0,0),(.09,.028,.52),w,f,bev=0)
    return e,f
def bottle(k='w',p=None,s=1.):
    e=emp((0,0,0),p);e.scale=(s,)*3;c=mat('bta',(.62,.22,.02),.08,emit=.12) if k=='w' else mat('btc',(.62,.82,.90),.05,emit=.10);lathe([(.01,0),(.19,0),(.20,.04),(.20,.55),(.16,.66),(.07,.74),(.065,.95),(.01,.95)],c,e,32);cyl((0,0,.98),.078,.12,BLK() if k=='w' else REDM(),e,bev=.015);o=lathe([(.214,.14),(.214,.46)],PAP(),e,32);text('WHISKY' if k=='w' else 'SCHNAPPS',(0,-.226,.27),.092 if k=='w' else .070,BLK(),e,ext=.003);return e
REDM=lambda:mat('rdm',(.70,.02,.03),.4)
def rock(loc=(0,1,0),k=1.,col=(.20,.15,.11),seed=2,sx=1.6,sy=1.0,h=.75,p=None):
    """bare rock with a flat top at height h*k"""
    r=random.Random(seed);n=16;Z=((0,1.05),(.35,1.0),(.75,.86),(1.,.70));V=[];F=[]
    for z,q in Z:
        for i in range(n): a=i*2*pi/n;j=1+r.uniform(-.10,.10)*(z<1.) ;V.append((sx*q*j*cos(a),sy*q*j*sin(a),h*z+(r.uniform(-.05,.05) if 0<z<1 else 0)))
    for l in range(3): F+=[(l*n+i,l*n+(i+1)%n,(l+1)*n+(i+1)%n,(l+1)*n+i) for i in range(n)]
    F.append(tuple(3*n+i for i in range(n)));me=bpy.data.meshes.new('rk');me.from_pydata(V,[],F);me.materials.append(mat('rk%d'%int(col[0]*99),col,.95,noise=5));o=bpy.data.objects.new('rk',me);lib.S.collection.objects.link(o);o.location=loc;o.scale=(k,)*3;o.parent=p;return o
def arctic(night=False,storm=False):
    if night: W_((.02,.04,.10),.8,(.10,.12,.22) if not storm else (.05,.04,.08));light((-3,-4,6),(0,1,1),420,.8,(.65,.80,1));light((3,-3,3),(0,1,1),200,.8,(1,.75,.55))
    else: W_((.36,.56,.80),1.,(.86,.88,.90));clouds(26,9,6,(.95,.96,.98));light((-4,-5,6),(0,1,1),760,.7,(1,.94,.84));light((4,-3,3),(0,1,1),190,1,(.6,.8,1))
    s=Sea(cy=10,w=44,d=44,amp=.05,col=(.02,.09,.15));r=random.Random(4);ic=mat('ice',(.80,.90,.96),.5,noise=4)
    for x,y,z in((-4.6,11,1.6),(-2.2,14,1.1),(2.4,12,1.3),(5.2,14,2.2),(.4,17,1.5),(-1.9,6.2,.32),(2.2,5.4,.28)): rock((x,y,-.1),1.,(.80,.90,.96),int(x*10)+99,z*1.1,z*.8,z)
    return s
def boat_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('zod',(.85,.22,.03),.5);tube([(-.42,.9,.18),(-.44,-.2,.18),(-.25,-.85,.26),(0,-1.05,.32),(.25,-.85,.26),(.44,-.2,.18),(.42,.9,.18)],.16,m,e);box((0,.05,.10),(.72,1.7,.08),DST(),e,bev=.02);box((0,.95,.40),(.22,.2,.5),BLK(),e,bev=.04);return e
def wship(p=None,k=1.):
    """generic grey patrol ship, bow toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('wsg',(.30,.35,.40),.6);me=bpy.data.meshes.new('ws');V=[(-1.9,0,0),(-1.4,-.32,0),(1.9,-.34,0),(1.9,.34,0),(-1.4,.32,0),(-2.5,0,.75),(-1.5,-.46,.62),(2.0,-.46,.55),(2.0,.46,.55),(-1.5,.46,.62)];me.from_pydata(V,[],[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)]);me.materials.append(m);o=bpy.data.objects.new('ws',me);lib.S.collection.objects.link(o);o.parent=e;w=mat('wsw',(.55,.60,.64),.6)
    box((.1,0,.90),(1.5,.62,.62),w,e,bev=.05);box((-.15,0,1.36),(.8,.52,.34),w,e,bev=.05);box((-.15,-.265,1.40),(.7,.02,.13),BLK(),e,bev=0);box((-.45,-.02,1.40),(.22,.54,.13),BLK(),e,bev=0);cap((.05,0,1.5),(.05,0,2.25),.03,DST(),e);cap((-.2,0,2.0),(.3,0,2.0),.018,DST(),e);cyl((.75,0,1.4),.16,.5,m,e,bev=.03);f,q=flag2('dk',e,.55,1.3);f.location=(1.75,0,.55);return e
# ================================================================ HOOK
def a_war():
    s=arctic(True,True);rock((0,1.2,-.1),1.);a=ca((-.62,1.0,.65),.75,'flat',.86);d=dan((.62,1.0,.65),-.75,'flat',.86);T=[big('40 YEARS',(0,.4,3.22),.36,Y_(2.3),.02),big('OF WAR',(0,.4,2.84),.36,RG(),.03)];fl=light((0,3,5.),(0,1.2,1.2),0,.6,(.75,.85,1));fb=light((0,-3,4.),(0,1.2,1.2),0,.5,(.75,.85,1))
    def u(p,t):
        s.set(t);x=1. if (t%1.05)<.07 or .12<(t%1.05)<.17 else 0;fl.data.energy=2600*x;fb.data.energy=900*x;[(c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.7,lid=.3,lean=-.12,look=(0,0)),c.idle(1.)) for c in(a,d)];grow(T[0],t,1.75);grow(T[1],t,2.05);camh(mix((.9,-2.1,.6),(0,-2.9,1.35),ease(p)),(0,1.0,1.85),27,t,.012)
    return u
def a_whis():
    room((.30,.08,.02));b=bottle('w',None,1.75);T=big('WHISKY!',(0,.3,2.92),.42,Y_(2.4),.03);key3((0,.6,1.4),1.2);C=Conf(40,3,.8);a=ca((-.72,1.5,0),.3,'open',.74);d=dan((.74,1.5,0),-.3,'open',.74)
    def u(p,t): h=max(0,t-.30);b.location=(0,.55,mix(3.2,.10,min(1,(t/.30)**2))+.10*math.exp(-h*7)*abs(sin(h*22)));b.rotation_euler=(0,.05*math.exp(-h*4)*sin(h*30),0);C(t);[(c.pose(la=(2.6,.4),ra=(2.6,.4),le=.2,re=.2,brow=.5),c.idle(1.)) for c in(a,d)];grow(T,t,.32);camh(mix((.4,-2.0,1.0),(0,-2.35,1.45),ease(p)),(0,.5,1.62),26,t,.010+.06*math.exp(-abs(t-.32)*9))
    return u
def a_shots():
    room((.05,.10,.24));box((0,.5,.45),(2.2,.8,.9),OAK(),None,bev=.04);S_=[];g=mat('sgl',(.80,.92,1),.03,trans=1,alpha=.25)
    for i in range(5): e=emp((-.64+.32*i,.35,.90));lathe([(.01,0),(.085,0),(.12,.26),(.105,.26),(.075,.04),(.01,.04)],g,e,24);lathe([(.01,.045),(.074,.045),(.098,.18),(.01,.18)],mat('sap',(1,.42,.04),.1,emit=.35),e,24);S_.append(e)
    a=ca((-.42,1.35,.12),.1,'smirk',.92);d=dan((.45,1.35,.12),-.1,'smirk',.92);T=[big('0 SHOTS FIRED',(0,.3,2.90),.28,GG(),.02),big('WELL...',(0,.3,2.90),.36,Y_(2.3),.02)];key3((0,.7,1.5),1.1)
    def u(p,t):
        q=t>1.5;[setattr(o,'location',(-.64+.32*i,.35,.90+max(0,1.6*(1-(t-1.5-.09*i)*6)) if t>1.5+.05*i else -3)) for i,o in enumerate(S_)];[(c.pose(la=(.5,.1),ra=(.5,.1),brow=-.1 if not q else -.4,lid=.15 if not q else .4,look=(0,0) if not q else (s_*.9,-.2),head=(0,0,.1*sin(t*4))),c.idle(1.),c.mouth('grin' if q else 'smirk')) for c,s_ in((a,1),(d,-1))];T[0].scale=(pops(t,.12) if t<1.5 else .001,)*3;grow(T[1],t,1.55);camh(mix((.3,-2.2,1.6),(0,-2.35,1.62),ease(p)),(0,.6,1.66),26,t,.007)
    return u
def b_vs():
    ring_();a=ca((-.52,.45,0),.4,'flat',.98);m=dan((.52,.45,0),-.4,'flat',.98);T=[big('CANADA',(-.50,.3,2.56),.22,CAR()),big('DENMARK',(.52,.3,2.56),.19,DKB())]
    def u(p,t): [(c.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.55,lid=.2,lean=-.10,look=(d*.7,0)),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.05);grow(T[1],t,.72);camh(mix((-.5,-1.8,1.1),(0,-2.55,1.6),ease(t/1.2)),(0,.4,1.68),26,t,.012)
    return u
def bub(s,loc,m,z=.15,w=.9):
    e=emp(loc);box((0,.02,0),(w,.05,.34),WHT(),e,bev=.10);text(s,(0,-.015,0),z,BLK(),e,ext=.003);return e
def b_pol():
    room((.05,.22,.20));a=ca((-.50,.7,0),.9,'grin',.98);d=dan((.50,.7,0),-.9,'grin',.98);B=[bub('SORRY!',(-.50,.3,2.30),CAR(),.14,.78),bub('NO, SORRY!',(.42,.3,2.42),DKB(),.115,.92)];T=big('MOST POLITE BEEF',(0,.3,2.92),.225,Y_(2.3));key3((0,.6,1.4),1.05)
    def u(p,t): k=.5+.5*sin(t*6);[(c.pose(la=(.6,.1),ra=(1.4,-.1),le=.4,re=.3,brow=.3,lean=-.45*v,head=(.15*v,0,0)),c.idle(1.)) for c,v in((a,k),(d,1-k))];grow(B[0],t,.15);grow(B[1],t,.65);grow(T,t,.85);camh(mix((-.3,-2.3,1.4),(0,-2.6,1.6),ease(p)),(0,.5,1.66),26,t,.008)
    return u
# ================================================================ THE PRIZE
def c_rock():
    s=arctic();o=rock((0,2.6,-.12),1.25);T=big('THE PRIZE:',(0,1.0,3.05),.34,mat('rdk',(.85,.02,.02),.5,emit=.35),.02);L=light((0,1.,6.),(0,2.6,.5),900,.2,(1,.92,.7),'SPOT',.5);S_=[(star((0,0,-9),.08,Y_(3.)),i*1.05) for i in range(6)]
    def u(p,t): s.set(t);[(setattr(q,'location',(2.0*cos(a+t),2.2+.4*sin(a+t),1.2+.6*sin(a*2+t*2))),setattr(q,'scale',(.5+.5*abs(sin(t*6+a)),)*3)) for q,a in S_];grow(T,t,.08);camh(mix((-1.8,-3.2,2.2),(0,-3.0,1.3),ease(p)),(0,2.2,1.30),27,t,.006)
    return u
def c_none():
    s=arctic();rock((0,1.2,-.1),1.);a=ca((.0,1.0,.65),0,'flat',.90);ph=phone(None,.55);T=[big(x,(0,.4,z),.27,mat('nvk',(.01,.04,.14),.6),.02) for x,z in(('TREES: 0',3.30),('PEOPLE: 0',2.98),('WI-FI: 0',2.66))];Q=big('NOTHING!',(0,.4,3.0),.40,mat('rdk',(.85,.02,.02),.5,emit=.35),.03);D=sweat(a)
    def u(p,t): s.set(t);q=t>2.72;[setattr(o,'scale',((pops(t,.15+.74*i) if not q else .001),)*3) for i,o in enumerate(T)];grow(Q,t,2.75);a.pose(la=(.4,.1) if not q else (1.25,.95),ra=(2.4,-.05) if not q else (1.25,.95),le=.3 if not q else .9,re=.45 if not q else .9,brow=.3,look=(.7*sin(t*3),.3 if not q else 0),head=(0,0,.4*sin(t*2.6)));a.idle(1.);drip(D,t);ph.location=(.40,.50,2.02+.05*sin(t*6)) if not q else (0,0,-9);camh(mix((.5,-2.2,1.2),(0,-2.7,1.6),ease(p)),(0,.9,2.02),26,t,.007)
    return u
# ================================================================ 1984
def d_land():
    s=arctic();rock((1.5,3.6,-.1),1.);b=boat_(None,.95);A=[ca((x,y,.12),0,'grin',.66,arm=True) for x,y in((0,-.35),(-.2,.35),(.2,.35))];[setattr(c.root,'parent',b) for c in A];T=big('1984',(0,.6,2.78),.46,mat('rdk',(.85,.02,.02),.5,emit=.35),.03);f,q=flag2('ca',b,.9);f.location=(.36,.8,.2)
    def u(p,t): s.set(t);b.location=(.10*sin(t*2),mix(2.6,.75,ease(p)),.05+.06*sin(t*6));b.rotation_euler=(-.08+.04*sin(t*6),.04*sin(t*4),0);q.rotation_euler=(0,0,.25*sin(t*8));[(c.pose(la=(1.0+.2*sin(t*7+i),.15),ra=(1.0-.2*sin(t*7+i),.15),le=.6,re=.6,brow=-.2),c.idle(1.)) for i,c in enumerate(A)];grow(T,t,.12);camh(mix((.7,-2.8,.6),(0,-2.7,1.2),ease(p)),(0,.9,1.45),26,t,.014)
    return u
def d_flag():
    s=arctic();rock((0,1.3,-.1),1.);a=ca((-.28,1.05,.65),.2,'grin',.88,arm=True);f,q=flag2('ca',None,1.1,1.65);T=big('BOOP.',(0,.4,3.22),.36,mat('rdk',(.85,.02,.02),.5,emit=.35),.03)
    def u(p,t): s.set(t);k=ease(t/.30);f.location=(.28,.95,mix(1.9,.60,k));q.rotation_euler=(0,0,.25*sin(t*8));a.pose(la=(.6,.3),ra=(1.55,-.15),le=.4,re=.2,brow=.1);a.idle(1.);grow(T,t,.32);camh(mix((-.4,-2.0,1.2),(.05,-2.6,1.55),ease(p)),(.08,.9,1.98),26,t,.008+.04*math.exp(-abs(t-.3)*9))
    return u
def d_bot():
    s=arctic();rock((0,1.0,-.1),1.);b=bottle('w',None,1.25);f,q=flag2('ca',None,.95,1.65);f.location=(-.75,1.5,.6);T=big('+ GIFT',(0,.4,2.62),.34,mat('gdk',(.02,.35,.08),.5,emit=.3),.02);bw=mat('bow',(.85,.03,.05),.4);[sph((d*.12,-.02,1.10),(.12,.05,.07),bw,b,seg=14) for d in(-1,1)]
    def u(p,t): s.set(t);q.rotation_euler=(0,0,.25*sin(t*8));k=ease((t-.05)/.3);b.location=(.08,.75,mix(2.4,.64,k));b.rotation_euler=(0,.12*math.exp(-max(0,t-.35)*4)*sin(t*30),0);grow(T,t,.35);camh(mix((.4,-1.7,1.1),(0,-2.0,1.4),ease(p)),(0,.8,1.52),26,t,.008)
    return u
def d_flex():
    room((.34,.04,.03));a=ca((0,.5,0),0,'smirk',1.10,True);T=big('FLEX.',(0,.3,2.86),.46,Y_(2.3),.03);key3((0,.4,1.5),1.)
    def u(p,t): a.pose(la=(1.55,1.25),ra=(1.55,1.25),le=1.9,re=1.9,brow=-.4,head=(-.06,0,.12*sin(t*5)));a.idle(1.);grow(T,t,.05);camh((mix(.3,0,p),mix(-2.1,-1.8,ease(p)),1.55),(0,.4,1.80),26,t,.006)
    return u
# ================================================================ DENMARK STRIKES BACK
def e_no():
    room((.32,.05,.02));d=dan((0,.6,0),0,'open',1.05);T=big('NOT HAVING IT!',(0,.35,2.98),.255,RG(),.02);st=[sph((0,0,-9),.1,mat('smk',(.8,.8,.82),1),None,seg=12) for _ in range(8)];key3((0,.5,1.5),1.)
    def u(p,t): d.root.location.x=.03*sin(t*50);d.root.location.z=.10*abs(sin(t*12));d.pose(la=(.95,.6+.1*sin(t*20)),ra=(.95,.6-.1*sin(t*20)),le=1.5,re=1.5,brow=-.8,lid=.1);d.idle(1.);[(setattr(o,'location',((-1 if i%2 else 1)*(.40+.45*k),.6,1.78+.55*k)),setattr(o,'scale',(.05+.10*k,)*3)) for i,o in enumerate(st) for k in[((t*1.6+i/8)%1)]];grow(T,t,.62);camh(mix((.2,-2.4,1.5),(0,-1.95,1.6),ease(p)),(0,.4,1.80),26,t,.010+.05*math.exp(-abs(t-.68)*8))
    return u
def e_min():
    s=arctic();rock((0,1.2,-.1),1.);d=dan((0,1.0,.65),0,'smirk',.92,tie=True);c=box((0,0,0),(.42,.14,.30),mat('case',(.14,.06,.02),.4),None,bev=.03);tor((0,0,.17),.07,.018,BLK(),c,(pi/2,0,0));T=big('THE MINISTER',(0,.4,3.22),.27,mat('rdk',(.85,.02,.02),.5,emit=.35),.02)
    def u(p,t): s.set(t);x=mix(-.9,.0,ease(t/.8));w=(t<.8);d.root.location=(x,1.0,.65+.06*abs(sin(t*10))*w);d.pose(la=(.6*sin(t*10)*w+.2,.1),ra=(-.4*sin(t*10)*w+.1,.08),le=.3,re=.05,brow=-.5,lid=.25,head=(-.05,0,0));d.idle(1.);c.location=(x+.36,.92,1.08+.06*abs(sin(t*10))*w);grow(T,t,.15);camh(mix((.6,-2.0,1.1),(0,-2.65,1.6),ease(p)),(0,.9,1.98),26,t,.008)
    return u
def e_swap():
    s=arctic();rock((0,1.3,-.1),1.);d=dan((-.34,1.05,.65),.2,'grin',.86);f,q=flag2('dk',None,1.1,1.65);f2,q2=flag2('ca',None,1.1,1.65);b=bottle('s',None,.80);T=big('REVERSE CARD!',(0,.4,3.22),.25,mat('bdk',(.02,.10,.55),.5,emit=.3),.02)
    def u(p,t): s.set(t);k=ease((t-.05)/.35);f2.location=(mix(.28,2.4,k),.95,.60+1.2*k);f2.rotation_euler=(0,2.6*k,0);j=ease((t-.12)/.3);f.location=(.24,.95,mix(2.3,.60,j));q.rotation_euler=(0,0,.25*sin(t*8));b.location=(.70,.72,mix(2.4,.64,ease((t-.72)/.25)));d.pose(la=(.6,.3),ra=(1.55,-.15),le=.4,re=.2,brow=-.2);d.idle(1.);grow(T,t,.40);camh(mix((-.4,-2.1,1.3),(.08,-2.65,1.55),ease(p)),(.12,.9,1.98),26,t,.008+.04*math.exp(-abs(t-.42)*9))
    return u
def e_note():
    W_((.10,.16,.24),.8);box((0,1.6,1.2),(7,.1,5),mat('rkw',(.20,.15,.11),.95,noise=5),None,bev=0);n=emp((0,.6,1.62));box((0,.02,0),(1.42,.03,1.30),PAP(),n,bev=.01);[text(x,(0,-.01,z),sz,m,n,ext=.004) for x,z,sz,m in(('WELCOME',.34,.215,BLK()),('TO THE',.10,.13,BLK()),('DANISH',-.13,.235,REDM()),('ISLAND',-.40,.215,REDM()))];b=bottle('s',None,.75);b.location=(.66,.25,.52);h=[sph((0,0,-9),.05,REDM(),None,seg=12) for _ in range(1)];light((-1.6,-2,3),(0,.6,1.6),230,.5,(1,.92,.80));light((2,-2,1.5),(0,.6,1.5),110,.5,(.6,.8,1));box((0,.5,.42),(2.4,.9,.2),mat('rkw'),None,bev=.05);S_=[star((x,.4,z),.08,Y_(2.5)) for x,z in((-.78,2.42),(.80,2.36),(-.85,1.0))];T=big('ONE NOTE:',(0,.4,2.86),.28,WE(1.9))
    def u(p,t): n.rotation_euler=(0,.05*sin(t*3),0);n.scale=(pops(t,.04),)*3;[setattr(o,'scale',(.6+.4*sin(t*7+i),)*3) for i,o in enumerate(S_)];grow(T,t,.10);camh(mix((-.3,-2.3,1.55),(0,-1.95,1.62),ease(p)),(0,.5,1.68),26,t,.005)
    return u
def e_dia():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);a=dan((0,.75,0),0,'smirk',1.08,True);b=bottle('s',None,.95);light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=big('DIABOLICAL',(0,.4,3.08),.31,RG(),.03)
    def u(p,t): a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,head=(-.06,0,.08*sin(t*3)));a.idle(1.);b.location=(.66,.45,0);grow(T,t,.08);camh(mix((.6,-1.9,.6),(0,-2.25,1.2),ease(p)),(0,.7,1.76),26,t,.010)
    return u
# ================================================================ PRANK WAR
def f_swap():
    s=arctic();rock((0,1.3,-.1),1.);F=[flag2(k,None,1.05,2.12) for k in('ca','dk')];a=ca((0,0,-9),.3,'grin',.80);d=dan((0,0,-9),-.3,'grin',.80);B=[bottle('ws'[i%2],None,.52) for i in range(8)];Y=[big('%d'%y,(0,.4,3.24),.40,mat('rdk',(.85,.02,.02),.5,emit=.35),.03) for y in(1984,1988,1991,1995,1997,2000,2002,2004)]
    SW=(.0,1.18,2.55,3.32,3.95,4.35,4.70,5.02)
    def u(p,t):
        s.set(t);i=max(j for j,x in enumerate(SW) if t>=x);k=ease((t-SW[i])/.22);c=i%2
        for j,(f,q) in enumerate(F): f.location=(0,1.3,mix(2.3,.60,k)) if j==c else ((mix(0,2.4,k),1.3,.60+1.3*k) if i>0 else (0,0,-9));f.rotation_euler=(0,0 if j==c else 2.6*k,0);q.rotation_euler=(0,0,.25*sin(t*8))
        for j,(g,x) in enumerate(((a,-.60),(d,.62))): on=(j==c);g.root.location=(x,1.0,.65+(.16*abs(sin(t*10)) if on else 0));g.pose(la=(2.6,.3) if on else (2.2,-.4),ra=(2.6,.3) if on else (2.2,-.4),le=.2 if on else 1.7,re=.2 if on else 1.7,brow=-.1 if on else .6);g.idle(1.);g.mouth('grin' if on else 'open')
        [setattr(o,'location',(-.80+.23*j,.58,.62+max(0,1.2*(1-(t-SW[j]-.1)*5))) if t>SW[j]+.1 else (0,0,-9)) for j,o in enumerate(B)];[setattr(o,'scale',((1+.2*math.exp(-(t-SW[i])*8) if j==i else .001),)*3) for j,o in enumerate(Y)];camh(mix((-.4,-2.6,1.3),(0,-3.0,1.6),ease(p)),(0,.9,1.98),26,t,.010+.02*math.exp(-(t-SW[i])*9))
    return u
def f_prank():
    room((.20,.05,.26));a=ca((-.44,.7,0),.15,'grin',.96,arm=True);d=dan((.46,.7,0),-.15,'grin',.96);T=[big('PRANK WAR',(0,.35,2.96),.34,Y_(2.4),.03),big('WITH ARMIES',(0,.35,2.96),.28,RG(),.03)];key3((0,.5,1.5),1.05);C=Conf(40,3,.8)
    def u(p,t): C(t);h=.05*abs(sin(t*18));[(c.pose(la=(1.0,-.35),ra=(1.0,-.35),le=1.5,re=1.5,brow=.2,lid=.45,head=(-.12+.10*sin(t*18+i),0,0)),c.idle(1.),setattr(c.root.location,'z',h)) for i,c in enumerate((a,d))];T[0].scale=(pops(t,.55) if t<1.60 else .001,)*3;grow(T[1],t,1.64);camh(mix((.3,-2.3,1.3),(0,-2.45,1.55),ease(p)),(0,.5,1.72),26,t,.010)
    return u
# ================================================================ 2005
def g_spicy():
    s=arctic();rock((0,1.2,-.1),1.);a=ca((0,1.0,.65),0,'smirk',.92,True,tie=True);f,q=flag2('ca',None,1.0,2.15);f.location=(-.92,1.3,.55);R=mat('rdk',(.85,.02,.02),.5,emit=.35);T=[big('2005',(0,.4,3.24),.42,R,.03),big('SPICY',(0,.4,3.24),.42,R,.03),big('MINISTER LANDS',(0,.4,3.24),.235,R,.02)];P=[]
    for i in range(3): e=emp((.62+.17*i-.17,.45,2.55));tube([(0,0,.10),(.03,0,0),(.0,0,-.14),(-.08,0,-.22)],.045,mat('chl',(.85,.02,.02),.25),e);cap((0,0,.10),(-.02,0,.18),.02,mat('chg',(.05,.30,.05),.6),e);P.append(e)
    def u(p,t): s.set(t);q.rotation_euler=(0,0,.25*sin(t*8));a.root.location.z=.65+max(0,1.8*(1-t*2.2))*0;a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.4,head=(-.06,0,.08*sin(t*3)));a.idle(1.);[(setattr(o,'scale',((pops(t,1.1) if t<1.75 else .001),)*3),setattr(o,'rotation_euler',(0,.3*sin(t*9+i),0))) for i,o in enumerate(P)];T[0].scale=(pops(t,.08) if t<1.05 else .001,)*3;T[1].scale=(pops(t,1.08) if t<1.75 else .001,)*3;grow(T[2],t,1.78);camh(mix((.6,-2.1,1.0),(0,-2.7,1.6),ease(p)),(0,.9,1.98),26,t,.008)
    return u
def g_ship():
    s=arctic(True);w=wship(None,.95);T=big('WARSHIP?!',(0,.4,2.98),.35,RG(),.03);L=light((-2.5,-1,2.),(0,3,1),240,.4,(1,.85,.6));a=ca((.52,.2,.12),pi-.3,'open',.58);rock((.55,.25,-.30),1.,seed=5,sx=.62,sy=.45,h=.42)
    def u(p,t): s.set(t);x=mix(1.9,.15,ease(p));w.location=(x,3.2,-.10+.06*sin(t*3));w.rotation_euler=(.02*sin(t*2),.03*sin(t*2.4),.35);a.pose(la=(2.6,.4+.2*sin(t*18)),ra=(2.6,.4-.2*sin(t*18)),le=.2,re=.2,brow=.6);a.idle(1.);grow(T,t,.88);camh(mix((-.8,-2.6,.5),(0,-2.9,1.1),ease(p)),(0,1.8,1.32),27,t,.014+.04*math.exp(-abs(t-.95)*8))
    return u
def g_calm():
    W_((.02,.03,.07),.5);floor((.08,.10,.14),.5);a=ca((-.42,.7,0),.5,'flat',1.02);d=dan((.44,.7,0),-.5,'flat',1.02);D=[sweat(a),sweat(d)];light((0,-1.8,3.4),(0,.6,1.5),330,1.4,(1,.80,.55));light((0,2.6,2.2),(0,.6,1.4),320,.5,(.3,.5,1));T=big('STAY CALM...',(0,.3,2.94),.29,WE(1.7))
    def u(p,t): k=min(1,max(0,(t-.3)*2));[(c.pose(la=(.5,.12),ra=(.5,.12),le=.5,re=.5,brow=-.3,lid=.45,look=(s_*.9*(1 if (t*1.6)%2<1 else .0),0)),c.idle(.3),drip(q,t)) for c,s_,q in((a,1,D[0]),(d,-1,D[1]))];grow(T,t,.10);camh(mix((0,-2.7,1.6),(0,-2.0,1.66),ease(p)),(0,.5,1.72),27,t,.002)
    return u
def g_talk():
    room((.22,.16,.08));a=ca((-.62,.85,0),.6,'grin',.94);d=dan((.62,.85,0),-.6,'grin',.94);cyl((0,.45,.40),.46,.8,WHT(),None,bev=.03);K=[]
    for x in(-.2,.2): e=emp((x,.35,.80));lathe([(.01,0),(.08,0),(.13,.14),(.11,.14),(.07,.03),(.01,.03)],mat('tcp',(.85,.88,.95),.3),e,24);cyl((0,0,-.0),.17,.02,mat('tcp'),e);sph((0,0,.12),(.10,.10,.012),mat('tea',(.35,.14,.03),.2),e,seg=14);K.append(e)
    st=[sph((0,0,-9),.05,mat('stm',(.9,.9,.92),1,alpha=.35),None,seg=10) for _ in range(6)];T=big('LIKE ADULTS',(0,.35,2.90),.30,GG(),.02);key3((0,.6,1.4),1.05)
    def u(p,t): [(c.pose(la=(.9,.0),ra=(1.35+.15*sin(t*5+i),-.05),le=.9,re=.7,brow=.2,head=(.10*abs(sin(t*4+i)),0,0)),c.idle(1.),c.mouth('grin' if sin(t*9+i*3)<.2 else 'open')) for i,c in enumerate((a,d))];[(setattr(o,'location',((-.2 if i%2 else .2)+.03*sin(t*4+i),.35,.98+.35*k)),setattr(o,'scale',(.03+.04*k,)*3)) for i,o in enumerate(st) for k in[((t*.8+i/6)%1)]];grow(T,t,.78);camh(mix((-.3,-2.2,1.4),(0,-2.5,1.55),ease(p)),(0,.6,1.64),26,t,.006)
    return u
# ================================================================ 2022
def half(d,p=None,sx=1.6):
    """left (d=-1) or right (d=1) part of the island"""
    r=rock((0,0,0),1.,sx=sx);e=emp((0,0,0),p);me=r.data;import bmesh;b=bmesh.new();b.from_mesh(me);g=bmesh.ops.bisect_plane(b,geom=b.verts[:]+b.edges[:]+b.faces[:],plane_co=(.0,0,0),plane_no=(-d,0,0),clear_outer=True);E_=[x for x in g['geom_cut'] if isinstance(x,bmesh.types.BMEdge)];bmesh.ops.edgeloop_fill(b,edges=E_);b.to_mesh(me);b.free();r.parent=e;return e
def h_cut():
    s=arctic();H=[half(-1),half(1)];T=[big('2022',(0,.6,3.10),.44,mat('rdk',(.85,.02,.02),.5,emit=.35),.03),big('CUT IN HALF!',(0,.6,3.10),.29,mat('rdk'),.03)];K=emp((0,1.0,3));box((0,0,.55),(.05,.9,1.1),STEEL(),K,bev=.01);cap((0,-.35,1.2),(0,.35,1.2),.06,OAK(),K);a=ca((-.82,0,.72),.3,'grin',.72);d=dan((.82,0,.72),-.3,'grin',.72);a.root.parent=H[0];d.root.parent=H[1]
    def u(p,t):
        s.set(t);X=2.12;k=min(1,max(0,(t-1.75)/(X-1.75)));g=ease((t-X)/.5);[setattr(o,'location',(d_*(.02+.26*g),1.9,-.10+.03*sin(t*3+d_))) for o,d_ in zip(H,(-1,1))];H[0].rotation_euler=(0,-.05*g,0);H[1].rotation_euler=(0,.05*g,0);K.location=(0,1.5,mix(2.6,.10,k*k)) if t<X+.22 else (0,1.5,.10+3*(t-X-.22)*2)
        [(c.pose(la=(.5,.2) if t<X else (2.6,.4),ra=(.5,.2) if t<X else (2.6,.4),le=.4,re=.4,brow=.2),c.idle(1.),c.mouth('grin' if t<1.75 or t>X+.3 else 'open')) for c in(a,d)];T[0].scale=(pops(t,.08) if t<1.6 else .001,)*3;grow(T[1],t,X);camh(mix((-.7,-2.8,1.9),(0,-2.75,1.7),ease(p)),(0,1.5,1.42),27,t,.008+.06*math.exp(-abs(t-X)*8))
    return u
def h_last():
    s=arctic();rock((0,1.2,-.1),1.);a=ca((-.60,1.0,.65),.75,'grin',.88,tie=True);d=dan((.60,1.0,.65),-.75,'grin',.88,tie=True);b=[bottle('w',None,.58),bottle('s',None,.58)];C=Conf(50,3,1.);T=big('LAST SWAP',(0,.4,3.16),.33,mat('rdk',(.85,.02,.02),.5,emit=.35),.03)
    def u(p,t): s.set(t);C(t);k=ease((t-.45)/.7);z=1.38;b[0].location=(mix(-.26,.26,k),.62,z+.16*sin(pi*k));b[1].location=(mix(.26,-.26,k),.52,z-.10*sin(pi*k));[(c.pose(la=(1.5,-.05),ra=(1.5,-.05),le=.25,re=.25,brow=.2),c.idle(1.)) for c in(a,d)];grow(T,t,.40);camh(mix((-.4,-2.3,1.4),(0,-2.75,1.62),ease(p)),(0,.9,1.92),26,t,.007)
    return u
def h_eu():
    s=arctic();rock((0,1.3,-.1),1.15,sx=1.8);a=ca((-.66,1.05,.76),.1,'open',.84);d=dan((.66,1.05,.76),-.1,'grin',.84);R=[box((0,.25+.22*i,.775),(.07,.13,.012),mat('ln_',(1,.75,.02),.5,emit=.8),None,bev=0) for i in range(9)];po=emp((0,1.55,.76));cyl((0,0,.55),.05,1.1,mat('pol',(.9,.9,.9),.6),po);[cyl((0,0,.15+.3*i),.052,.14,REDM(),po) for i in range(4)];S1=sign_('CANADA',REDM(),(-.72,1.9,1.92),.17);S2=sign_('EUROPE',mat('eub',(.04,.10,.52),.6),(.72,1.9,1.92),.17);T=big('NEW BORDER',(0,.4,3.36),.31,mat('rdk',(.85,.02,.02),.5,emit=.35),.02)
    def u(p,t): s.set(t);a.root.location.z=.76+.12*abs(sin(t*9))*(t>1.1);[(c.pose(la=(.5,.2),ra=(.5,.2) if c is d else (1.5,-.2),le=.3,re=.3,brow=.4,look=(g*.7,-.2)),c.idle(1.)) for c,g in((a,1),(d,-1))];[setattr(o,'scale',(1,max(.001,pops(t,.1+.06*i)),1)) for i,o in enumerate(R)];S1.scale=(1,1,max(.001,pops(t,.40)));S2.scale=(1,1,max(.001,pops(t,2.25)));grow(T,t,1.52);camh(mix((-.5,-2.4,2.2),(0,-2.95,1.75),ease(p)),(0,1.0,2.02),26,t,.007)
    return u
def h_joke():
    room((.03,.07,.34));a=ca((0,.55,0),0,'grin',1.06);n=12;S_=[(star((0,0,-9),.10,mat('euy2',(1,.74,.05),.4,emit=1.6)),i*2*pi/n) for i in range(n)];T=big('LET ME IN!',(0,.3,2.96),.34,Y_(2.3),.02);key3((0,.4,1.5),1.)
    def u(p,t): [setattr(o,'location',(.98*cos(g+t*.7),1.4,1.62+.98*sin(g+t*.7))) for o,g in S_];a.pose(la=(1.4+.5*abs(sin(t*9)),.1),ra=(1.4+.5*abs(cos(t*9)),.1),le=.8,re=.8,brow=.3,head=(0,0,.12*sin(t*5)));a.idle(1.);grow(T,t,.55);camh(mix((.3,-2.3,1.5),(0,-2.05,1.58),ease(p)),(0,.5,1.72),26,t,.006)
    return u
def i_safe():
    arctic(True);rock((0,1.2,-.1),1.);a=ca((-.30,1.0,.65),.15,'smirk',.90);d=dan((.32,1.0,.65),-.15,'smirk',.90);T=big('0 HURT',(0,.4,3.16),.36,GG(),.02)
    def u(p,t): [(c.pose(la=(.4,.1) if g>0 else (1.35,-1.0),ra=(1.35,-1.0) if g>0 else (.4,.1),le=.3,re=.3,brow=.1,lid=.25,head=(0,.08*sin(t*3),g*.12)),c.idle(1.)) for c,g in((a,1),(d,-1))];grow(T,t,.15);camh(mix((0,-2.8,1.5),(0,-2.45,1.62),ease(p)),(0,.9,1.94),26,t,.004)
    return u
def i_aura():
    room((.02,.20,.42));a=ca((-.42,.5,0),.1,'smirk',.96,True);d=dan((.44,.5,0),-.1,'smirk',.96,True);r=random.Random(6);A=[(star((0,0,-9),.07,Y_(2.6)),r.uniform(-1,1),r.random()) for _ in range(16)];T=big('+1000 AURA',(0,.30,2.90),.27,GG(),.03);Q=big('BOTH',(0,.30,2.56),.22,WE(1.9));key3((0,.4,1.5),1.)
    def u(p,t): [(c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,head=(-.06,0,.08*sin(t*3))),c.idle(1.)) for c in(a,d)];[(setattr(o,'location',(x,1.1,2.9*((f+t*.45)%1))),setattr(o,'rotation_euler',(0,t*3+f*6,0))) for o,x,f in A];grow(T,t,.22);grow(Q,t,.92);camh((mix(.3,0,p),mix(-2.5,-2.2,ease(p)),1.55),(0,.4,1.72),26,t,.006)
    return u
# ================================================================ WHO WON?
def j_big():
    s=arctic();r_=rock((0,1.5,-.1),1.2,sx=1.55);a=ca((-.72,1.2,.80),.25,'sad',.66);d=dan((.42,1.2,.80),-.15,'grin',1.0);[box((-.30,.35+.2*i,.815),(.06,.12,.012),mat('ln_',(1,.75,.02),.5,emit=.8),None,bev=0) for i in range(9)];R=mat('rdk',(.85,.02,.02),.5,emit=.35);T=[big('40%',(-.72,.6,2.72),.26,R,.02),big('60%',(.42,.6,3.20),.36,R,.03)];Q=big('HMM...',(0,.6,3.52),.0001,R)
    def u(p,t): s.set(t);k=mix(.72,1.0,ease((t-.9)/.4));d.root.scale=(k,)*3;d.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,head=(-.06,0,0));d.idle(1.);a.pose(la=(.4,.1),ra=(1.6,-.42),le=.3,re=1.9,brow=-.3,lid=.35,look=(.9,.4),head=(0,0,.25));a.idle(1.);a.mouth('flat');grow(T[0],t,.60);grow(T[1],t,1.35);camh(mix((-.5,-2.3,1.5),(0,-2.95,1.75),ease(p)),(-.05,1.0,2.02),26,t,.008)
    return u
def j_end():
    ring_();a=ca((-.56,.6,0),.3,'smirk',.98);d=dan((.58,.6,0),-.3,'smirk',.98);b=[bottle('w',None,.62),bottle('s',None,.62)];T=big('WHO WON?',(0,.3,2.98),.36,Y_(2.3),.03);N=[big('CANADA?',(-.52,.3,2.52),.21,CAR()),big('DENMARK?',(.52,.3,2.52),.185,DKB())]
    def u(p,t): [(c.pose(la=(1.0,-.2),ra=(1.35+.08*sin(t*6+i),.05),le=1.3,re=.5,brow=-.4,lid=.2,look=(g*.8,0),head=(-.04,0,.05*sin(t*4+i))),c.idle(1.),setattr(c.root.location,'z',.10*abs(sin(t*8))*(1.75<t<2.4 if i==0 else t>2.5))) for i,(c,g) in enumerate(((a,1),(d,-1)))];b[0].location=(-.24,.20,.95+.03*sin(t*6));b[1].location=(.26,.20,.95+.03*sin(t*6+1));grow(T,t,.80);grow(N[0],t,1.80);grow(N[1],t,2.60);camh(mix((-.3,-2.3,1.3),(0,-2.7,1.6),ease(p*1.4)),(0,.5,1.68),26,t,.009)
    return u
CUTS=[(0,a_war,'cut'),(2.68,a_whis,'cut'),(3.92,a_shots,'cut'),(6.42,b_vs,'whip'),(7.86,b_pol,'cut'),(10.40,c_rock,'whip'),(11.78,c_none,'cut'),(15.72,d_land,'whip'),(17.58,d_flag,'cut'),(18.48,d_bot,'cut'),(19.56,d_flex,'cut'),(20.48,e_no,'whip'),(22.30,e_min,'cut'),(23.80,e_swap,'cut'),(25.52,e_note,'cut'),(27.96,e_dia,'cut'),(29.30,f_swap,'whip'),(34.82,f_prank,'cut'),(37.60,g_spicy,'whip'),(40.72,g_ship,'cut'),(42.50,g_calm,'cut'),(44.12,g_talk,'cut'),(45.82,h_cut,'whip'),(48.50,h_last,'cut'),(51.00,h_eu,'whip'),(53.94,h_joke,'cut'),(55.58,i_safe,'cut'),(56.62,i_aura,'cut'),(58.20,j_big,'whip'),(60.86,j_end,'whip')]
END=64.6
