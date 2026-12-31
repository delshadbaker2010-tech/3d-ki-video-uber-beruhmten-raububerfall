"""shots of "sun": the town without a sky, the rich town on the roof, the lamp that plays the sun"""
from door_shots import *
from w3 import *
import w3
KEEP=STILL=()
SH=[(0,0,'open_'),(0,4,'stall'),(1,0,'roof_'),(1,6,'rich_'),(2,0,'night_'),(2,7,'me_'),(2,11,'soup'),(2,15,'lamps'),(3,0,'price'),(3,10,'bday'),(4,0,'greg5'),(4,8,'cooked'),(5,0,'worth'),(6,0,'elev'),(6,9,'picked'),(7,0,'luna1'),(7,8,'wave_'),(8,0,'never_'),(9,0,'finn1'),(10,0,'finn2'),(10,3,'finn3'),(11,0,'crazy_'),(12,0,'light1'),(12,6,'onme'),(13,0,'cheer_'),(13,2,'hug_'),(13,7,'lastjar'),(14,0,'mom2'),(15,0,'up1'),(15,4,'up2'),(16,0,'pools'),(16,1,'palms'),(16,3,'ice'),(16,6,'perfect'),(17,0,'nokids'),(17,8,'notone'),(18,0,'looksun'),(18,8,'screw'),(19,0,'lampsun'),(20,0,'climb'),(20,5,'peek'),(21,0,'winners'),(21,4,'rows'),(21,7,'asleepk'),(22,0,'sell1'),(22,4,'sell2'),(23,0,'found'),(23,4,'shake'),(23,11,'eyes_'),(24,0,'who_'),(25,0,'broke'),(25,4,'pocket'),(26,0,'opened'),(26,4,'memory'),(26,7,'memory2'),(27,0,'capt'),(28,0,'hugback'),(28,3,'sunout'),(28,9,'below'),(29,0,'need'),(29,6,'coming'),(30,0,'mominside'),(30,4,'smiling'),(31,0,'last_')]
GOLD=lambda:mat('gold3',(1,.62,.14),.28,1);WARM=(1,.60,.24);BLUE=(.32,.52,1);SUNC=(1,.64,.25)
def tw(l,w,sh):
    """second inside a shot at which word w of line l is spoken"""
    import json
    try:
        J=json.load(open(D+'/out/sun/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);a=J[s[0]]['w'][s[1]][1];return J[l]['w'][w][1]-a+.08
    except Exception: return 1.
def nosun(k=1.):
    for o in list(lib.S.collection.objects):
        if o.type=='LIGHT' and o.data.type=='SUN': bpy.data.objects.remove(o)
def key(p=(0,0),e=1.,c=WARM,rim=BLUE,h=1.4):
    """warm lamp from the front left, cold light from behind"""
    x,y=p;light((x-1.9,y-2.3,2.7),(x,y,h),95*e,.7,c);light((x+2.1,y+1.7,3.0),(x,y,h),120*e,.6,rim);light((x+1.6,y-3.4,1.4),(x,y,h),16*e,1.6,(.62,.70,1))
# ------------------------------------------------------------------ things
def jar(loc=(0,0,0),p=None,s=1.,on=1.,lt=0,tag=None):
    """glass jar full of sunlight. returns root, core, lamp"""
    e=emp(loc,p);e.scale=(s,)*3;g=mat('jgl',(.75,.88,.95),.06,alpha=.16);co=mat('jco',(1,.60,.13),.5,emit=1.7);cyl((0,0,.17),.135,.30,g,e,v=28,bev=.03);cyl((0,0,.35),.10,.06,g,e,v=24);cyl((0,0,.395),.115,.05,mat('rustlid',(.50,.30,.14),.4,.8),e,v=24,bev=.012);tor((0,0,.36),.118,.010,GOLD(),e);c=sph((0,0,.165),(.095,.095,.115),co,e,seg=20);h=sph((0,0,.165),(.118,.118,.138),mat('jha',(1,.62,.16),.5,emit=1.2,alpha=.35),e,seg=20)
    if tag: q=emp((0,-.15,.17),e,(-.05,0,.03));box((0,0,0),(.24,.012,.15),mat('tagp',(.90,.82,.62),.9),q,.0);word(tag,(0,-.01,0),.058,mat('ktx',INK),q)
    L=light((0,0,0),(0,0,-1),lt,.06,SUNC,'POINT') if lt else None
    if L: L.parent=e;L.location=(0,0,.55)
    return e,[c,h],L
def cage(loc=(0,0,0),k=1.,lt=60):
    """the golden elevator"""
    e=emp(loc);g=GOLD();n=10;cyl((0,0,.08),1.15,.16,g,e,v=40,bev=.03);cyl((0,0,2.75),1.18,.16,g,e,v=40,bev=.03);cyl((0,0,3.12),1.1,.60,g,e,v=40,r2=.25);sph((0,0,3.55),.20,g,e,seg=20)
    for i in range(n):
        a=2*pi*(i+.5)/n
        if abs(a-pi)<.55: continue
        cyl((1.05*sin(a),1.05*cos(a),1.42),.030,2.6,g,e,v=10);tor((1.05*sin(a),1.05*cos(a),2.45),.07,.012,g,e,(0,0,-a))
    for z in(.55,1.0): 
        P=[(1.05*sin(a),1.05*cos(a),z) for a in [-2.5+5.0*i/14 for i in range(15)]];tube(P,.018,g,e)
    f=emp((0,-1.12,2.98),e);cyl((0,0,0),.30,.06,g,f,(pi/2,0,0),32);sph((0,-.04,0),(.17,.03,.17),mat('sunb',(1,.66,.16),.4,emit=1.4),f,seg=24);[box((.30*sin(a),0,.30*cos(a)),(.05,.05,.20),g,f,.01,(0,a,0)) for a in [i*pi/6 for i in range(12)]]
    cyl((0,0,8),.05,9.,mat('lpr',(.05,.05,.06),.4),e,v=10);sph((0,0,2.60),.13,mat('cbulb',(1,.72,.30),.4,emit=1.7),e,seg=16)
    if lt: L=light((0,0,0),(0,0,-1),lt,.25,SUNC,'POINT');L.parent=e;L.location=(0,0,2.35)
    return e
def clutter(seed=1,near=True):
    """crates, barrels, washing lines, strings of small lamps"""
    r=random.Random(seed);w=mat('sbdc',(.30,.17,.08),.8);w2_=mat('sbdd',(.18,.10,.05),.8);bl=mat('blb',(1,.62,.20),.4,emit=2.2)
    for y in(3.5,9,20,27,35):
        z0=4.7+.5*r.random();P=[(-5.4+10.8*i/10,y,z0-1.1*(1-(i/5-1)**2)) for i in range(11)];tube(P,.014,mat('lpc',(.03,.03,.03),.6))
        [sph((a,b,c-.09),.062,bl,None,seg=10) for a,b,c in P[1:-1]]
    for y in(6.2,23,31):
        z0=6.2;P=[(-5.5+11*i/10,y,z0-.7*(1-(i/5-1)**2)) for i in range(11)];tube(P,.012,mat('lpc'))
        for i in range(1,10):
            if r.random()<.75: a,b,c=P[i];box((a,b,c-.42),(.62,.02,.80),mat('clo%d'%(i%5),((.42,.36,.28),(.24,.28,.32),(.40,.18,.13),(.45,.42,.36),(.22,.30,.20))[i%5],.95),None,.0,(r.uniform(-.1,.1),0,0))
    for d in(-1,1):
        for y in((1.2,4.2,7,12,21,26,33) if near else(12,21,26,33)):
            x=d*(4.5+r.random()*.6)
            for j in range(r.randint(1,3)): s=r.uniform(.45,.70);box((x+r.uniform(-.3,.3),y+.65*j,.09+s/2),(s,s,s),(w,w2_)[j%2],None,.02,(0,0,r.uniform(-.5,.5)))
            if r.random()<.6: cyl((x-d*.7,y-.5,.09+.40),.28,.80,w2_,None,v=20,bev=.03);tor((x-d*.7,y-.5,.75),.285,.015,mat('rusth',(.30,.17,.10),.5,.7));tor((x-d*.7,y-.5,.28),.285,.015,mat('rusth'))
class Under:
    """the dark town under the roof. .c elevator"""
    def __init__(s,people=0,z=None,near=True,shaft=True,hole=1.,roof=True,fogd=.020,seed=2,sy=30):
        air((.030,.042,.075),fogd);s.s=Street('night',cars=False,park=False,bunt=False);nosun();world((.13,.18,.33),.80,(.012,.017,.032));O=lib.S.collection.objects
        for o in O:
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0].startswith(('hl2','gr2')): o.hide_render=True
            if o.type=='MESH' and len(o.data.materials)>1 and any(m and ('leaf' in m.name or m.name.startswith('tr2')) for m in o.data.materials): o.hide_render=True
        for o in O:
            if o.type=='MESH' and (o.location.y>68 or abs(o.location.x)>60) and o.data.materials: o.hide_render=True
        box((0,40,-.12),(300,300,.1),mat('stfg',(.05,.05,.06),.9),None,0);clutter(3,near)
        if roof:
            st=mat('rustr',(.16,.13,.12),.7,.3);b=mat('rustb',(.10,.08,.075),.7,.3);box((0,40,23.4),(170,170,1.),st,None,0)
            [box((x,40,22.4),(1.0,150,1.3),b,None,0) for x in(-36,-24,-12,12,24,36)];[box((0,y,22.3),(150,.8,1.0),b,None,0) for y in range(-20,100,10)];[cyl((x,40,21.6),.45,150,mat('rustp',(.30,.14,.07),.5,.6),None,(pi/2,0,0),16) for x in(-6.5,7.2,-17)]
            [box((x,y,11),(1.5,1.5,24),b,None,.1) for x in(-15,15) for y in(4,34,64)]
        s.c=None
        if shaft:
            g=GOLD();[cyl((dx*1.35,sy+dy*1.35,11.5),.09,23,g,None,v=10) for dx in(-1,1) for dy in(-1,1)];[(box((0,sy+d*1.35,z_),(2.8,.10,.12),g,None,0),box((d*1.35,sy,z_),(.10,2.8,.12),g,None,0)) for z_ in range(4,23,3) for d in(-1,1)]
            if hole: cyl((0,sy,22.0),2.3,.2,mat('hole',(1,.72,.30),.5,emit=2.*hole),None,v=30);tor((0,sy,21.9),2.5,.22,g);ray((0,sy,22),(0,sy,0),2.1,4.6,(1,.60,.20),.16*hole);light((0,sy,20),(0,sy,0),5200*hole,2.,SUNC,'SPOT',.55)
            if z is not None: s.c=cage((0,sy,z),lt=320)
        for d in(-1,1): light((d*4.6,5,3.3),(d*2,5,0),150,.3,WARM,'POINT');light((d*4.4,13,3.6),(d*2,13,0),220,.3,WARM,'POINT');light((d*4.6,23,3.6),(d*2,20,0),260,.3,WARM,'POINT')
        s.P=[worker(i*3+seed,(((-1)**i)*(1.3+.62*(i%4)),4.5+1.9*i,0),pi if i%3 else 0) for i in range(people)]
    def walk(s,T): [(p.walk(T+i*.3,1.1,.3),setattr(p.r.location,'y',p.x0.y+(.6 if p.rz else -.6)*T%3),p.face('neutral',0,p.idle(T))) for i,p in enumerate(s.P)]
def crowd(n=9,y=2.,look=0,sp=1.05,seed=3,x0=0):
    r=random.Random(seed);L=[]
    for i in range(n): row=i//5;L.append(worker(i+seed,(x0+(i%5-2)*sp+.4*(row%2)+r.uniform(-.12,.12),y+1.0*row,0),look+r.uniform(-.15,.15)))
    return L
def cheers(X,T,m='joy',a=1.):
    for i,p in enumerate(X): b=abs(sin(T*5+i*1.3));p.pose((.3,1.4+1.1*b*a),(.3,1.4+1.1*abs(sin(T*5+i*1.3+.5))*a),z=.10*b*a);p.face(m,.5*b,p.idle(T),'open' if i%2 else None)
def skyday():
    q=MOOD['day'];sky(q[0],q[1],q[2],.80,None,cover=.50);sun((1.0,.10,-.50),3.0,(1,.90,.72),.04);sun((1.15,0,.25),.45,(1,.95,.88),.4)
def water(): return mat('pool',(.02,.42,.62),.05)
def palm(x,y,s=1.,z=0,rz=0):
    e=emp((x,y,z),None,(0,0,rz));e.scale=(s,)*3;w=mat('wdp',(.42,.27,.14),.9);g=mat('plm',(.12,.44,.09),.6);P=[(.10*i*i*.22,0,.62*i) for i in range(7)]
    [cyl((a,b,c+.3),.16-.010*i,.66,w,e,v=12,r2=.19-.010*i) for i,(a,b,c) in enumerate(P)];X=P[-1][0]+.1;Z=4.35
    for i in range(11):
        a=2*pi*i/11+.2;V=[];n=7
        for j in range(n): u=j/(n-1);q=1.9*u;z_=Z+.42*sin(pi*u*.72)-1.15*u*u;h=.24*sin(pi*(.12+.85*u));V+=[(X+q*cos(a)-h*sin(a),q*sin(a)+h*cos(a),z_-.10),(X+q*cos(a),q*sin(a),z_+.05),(X+q*cos(a)+h*sin(a),q*sin(a)-h*cos(a),z_-.10)]
        me=bpy.data.meshes.new('pl');me.from_pydata(V,[],[(3*j+k,3*j+k+1,3*j+k+4,3*j+k+3) for j in range(n-1) for k in(0,1)]);w2._obj(me,g,e,(0,0,0),(0,0,0))
    [sph((X+.17*cos(i*2.1),.17*sin(i*2.1),Z-.16),.12,mat('coc',(.22,.11,.05),.8),e,seg=12) for i in range(3)]
def lounge(x,y,rz=0,c=(.95,.94,.90)):
    e=emp((x,y,0),None,(0,0,rz));g=GOLD();m=mat('clol',c,.9);box((0,-.35,.42),(.80,1.35,.12),m,e,.05);box((0,.62,.72),(.80,.12,.95),m,e,.05,(-.62,0,0));[tube([(d*.42,-1.05,.36),(d*.42,.32,.36),(d*.42,.95,1.05)],.028,g,e) for d in(-1,1)];[cyl((d*.40,y_,.18),.025,.36,g,e,v=10) for d in(-1,1) for y_ in(-.95,.30)];return e
def umbrella(x,y,c=(.92,.22,.16),s=1.):
    e=emp((x,y,0));e.scale=(s,)*3;cyl((0,0,1.35),.035,2.7,GOLD(),e,v=10)
    for i in range(12): a=2*pi*i/12;b=2*pi*(i+1)/12;me=bpy.data.meshes.new('u');me.from_pydata([(0,0,2.85),(1.5*cos(a),1.5*sin(a),2.25),(1.5*cos(b),1.5*sin(b),2.25),(1.5*cos(a),1.5*sin(a),2.10),(1.5*cos(b),1.5*sin(b),2.10)],[],[(0,1,2),(1,3,4,2)]);w2._obj(me,mat('clou%d%.2f'%(i%2,c[0]),c if i%2 else (.96,.95,.90),.8),e,(0,0,0),(0,0,0))
def villa(x,y,rz=0,k=1.,seed=0):
    e=emp((x,y,0),None,(0,0,rz));e.scale=(k,)*3;w=mat('vil',(.84,.81,.75),.7);t=mat('rfv',(.16,.30,.46),.6);g=mat('gl9',(.20,.42,.60),.08);go=GOLD();box((0,0,2.4),(7,5,4.8),w,e,.06);box((0,0,4.95),(7.6,5.6,.25),w,e,.05);me=bpy.data.meshes.new('r');me.from_pydata([(-3.8,-2.8,5.05),(3.8,-2.8,5.05),(3.8,2.8,5.05),(-3.8,2.8,5.05),(-1.8,0,6.9),(1.8,0,6.9)],[],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)]);w2._obj(me,t,e,(0,0,0),(0,0,0))
    [cyl((-2.7+1.8*i,-3.3,2.1),.17,4.1,w,e,v=16) for i in range(4)];box((0,-3.1,4.35),(6.6,1.4,.35),w,e,.05);box((0,-3.1,.10),(7,1.8,.20),w,e,.03);box((0,-2.52,1.2),(1.1,.1,2.2),go,e,.02)
    for x_ in(-2.4,-1.3,1.3,2.4): [box((x_,-2.52,z),(.75,.08,1.15),g,e,.0) for z in(1.4,3.4)];[box((x_,-2.55,z),(.85,.06,.07),go,e,0) for z in(.80,2.0,2.8,4.0)]
SUNP=(0,64,25)
def bigsun(R=8.,on=1.,mech=False):
    """the 'sun' of the rich: from far a disc, close a lamp in a steel frame"""
    x,y,z=SUNP;m=mat('sunm%.2f'%on,(1,.76,.22) if on else (.20,.15,.10),.4,emit=1.35*on);s=sph((x,y,z),(R,R*.35,R),m,None,seg=48)
    if 0: h=mat('sunh',(1,.72,.24),.5,emit=1.2,alpha=.16);[setattr(sph((x,y+1,z),(R*q,.3,R*q),h,None,seg=40),'visible_shadow',False) for q in(1.12,1.28,1.5)]
    if mech:
        f=mat('rustf',(.16,.14,.14),.45,.7);tor((x,y-1.2,z),R*1.03,.55,f,None,(pi/2,0,0));[box((x,y-R*.36,z),(.30,.30,R*2),f,None,.05,(0,a,0)) for a in(0,pi/3,-pi/3)]
        for i in range(12): a=i*pi/6;e=emp((x+R*1.03*sin(a),y-1.9,z+R*1.03*cos(a)));cyl((0,0,0),.36,.25,mat('rimS',(.65,.62,.58),.3,.9),e,(pi/2,0,0),16,None,.04);box((0,-.14,0),(.46,.05,.10),f,e,0,(0,i,0));box((0,-.14,0),(.10,.05,.46),f,e,0,(0,i,0))
        [box((x+d*4.2,y+.5,z/2-R*.5),(.7,.7,z),f,None,0,(0,-d*.10,0)) for d in(-1,1)];[box((x,y+.5,q),(8.2,.35,.35),f,None,0) for q in(3,7,11,15)];lx=5.9;[cyl((x+lx+d*.45,y-2.2,z/2),.07,z+4,mat('rimS'),None,v=10) for d in(-1,1)];[cyl((x+lx,y-2.2,.5+.55*i),.045,.9,mat('rimS'),None,(0,pi/2,0),8) for i in range(48)]
        [tube([(x+d*3,y+1.5,z-5),(x+d*7,y+1,z-12),(x+d*9,y,1.),(x+d*13,y-3,.2)],.28,mat('lpk',(.04,.04,.05),.5)) for d in(-1,1)]
    return s
class Top:
    """the rich town on the roof"""
    def __init__(s,mech=False,people=True,on=1.,kids=False):
        air((.62,.80,.98) if on else (.02,.03,.06),.0035 if on else .02);skyday()
        if not on: nosun();world((.10,.14,.30),.6,(.010,.014,.030));light((6,-6,12),(0,8,0),700,6,(.5,.65,1))
        box((0,30,-.1),(150,150,.2),mat('gr3',(.20,.52,.10),.95),None,0);box((0,26,-.03),(9,90,.10),mat('pvt',(.66,.56,.42),.7),None,0);[box((d*4.6,26,.06),(.28,90,.16),GOLD(),None,.02) for d in(-1,1)]
        box((-11,8,-.02),(11,15,.12),mat('pvt'),None,0);box((-11.5,8,.05),(7.4,11.4,.06),water(),None,0);[box((-11.5+dx*3.85,8+dy*5.85,.10),(.45 if dx else 8.1,.45 if dy else 12.1,.16),mat('vil',(.84,.81,.75),.7),None,.04) for dx,dy in((-1,0),(1,0),(0,-1),(0,1))]
        [villa(d*(15+2*(i%2)),24+13*i,-d*pi/2*.86,1.) for i in range(3) for d in(-1,1)];[palm(d*6.2,1+9*i,1.+.12*((i+d)%2),0,i*2.+d) for i in range(6) for d in(-1,1)];hd=mat('hdg',(.10,.34,.08),.95);[box((d*7.4,12+11*i,.45),(.9,6,.9),hd,None,.15) for i in range(4) for d in(-1,1)];fl=[mat('flw%d'%i,c,.8) for i,c in enumerate(((.95,.25,.35),(1,.80,.20),(.95,.55,.80)))];r=random.Random(2);[sph((d*7.4+r.uniform(-.45,.45),r.uniform(9,48),.92),.10,fl[i%3],None,seg=8) for i in range(70) for d in(-1,1)]
        s.sun=bigsun(on=on,mech=mech)
def glasses_(p):
    k=mat('sgl',(.02,.02,.03),.1);[p.A('head',box((.135*d,-.045,.035),(.21,.03,.13),k,p.f,.02)) for d in(-1,1)];p.A('head',box((0,-.045,.06),(.1,.02,.03),k,p.f,0))
def rich1(loc,rz=0): return P3(loc,rz,1.03,skin=(.95,.70,.54),top=(.93,.92,.90),coat=(.42,.05,.16),pants=(.30,.03,.10),shoes=(.9,.8,.5),hair=(.03,.025,.03),cut='side',dirt=0)
class Core:
    """inside the lamp: glass tubes with sleeping kids, cables, gold light"""
    def __init__(s,n=5,rows=True,k=1.,empty=None,red=False):
        air((.10,.045,.012) if not red else (.10,.008,.006),.030);world((.16,.09,.05) if not red else (.14,.03,.02),.5,(.03,.012,.004));st=mat('stfi',(.09,.08,.08),.55);fm=mat('rusti',(.17,.11,.08),.5,.6);box((0,14,-.06),(40,60,.12),st,None,0);[box((0,-3+1.2*i,.012),(2.6,.06,.03),fm,None,0) for i in range(30)];[box((d*1.35,14,.06),(.10,40,.12),mat('rimS',(.65,.62,.58),.3,.9),None,.02) for d in(-1,1)]
        for i in range(8): 
            y=-1+4*i;[box((d*5.6,y,3.2),(.55,.55,6.6),fm,None,.05) for d in(-1,1)];box((0,y,6.4),(11.6,.5,.5),fm,None,.05)
        [box((d*6.2,14,3.2),(.3,46,7),mat('stwi',(.12,.10,.10),.8),None,0) for d in(-1,1)];s.K=[];gl=mat('tgl',(1,.80,.45),.08,alpha=.045);go=GOLD();em=mat('tring',(1,.62,.16),.4,emit=2.*max(k,.4))
        for i in range(n if rows else 0):
            for d in(-1,1):
                x,y=d*2.9,1.2+2.6*i;cyl((x,y,.16),.72,.32,fm,None,v=28,bev=.03);tor((x,y,.34),.60,.035,em);cyl((x,y,2.55),.72,.34,fm,None,v=28,bev=.03);tor((x,y,2.36),.60,.035,em)
                if (d,i)==empty: continue
                cyl((x,y,1.35),.62,2.0,gl,None,v=30).visible_shadow=False;p=worker(i*2+(d>0),(x,y,.34),-d*.55,scale=1) if 0 else one_(i*2+(d>0)+3,(x,y,.34),-d*.75);p.pose((.1,.08),(.1,.08),head=(.22,0,0));p.face('happy',0,1,'shut');s.K.append(p);tube([(x,y,2.7),(x*.92,y+.3,4.4),(d*1.2,y+1.4,5.6),(0,17,5.2)],.055,mat('lpk',(.04,.04,.05),.5));light((x-d*.25,y-.25,2.25),(x,y,1),20*k,.2,SUNC,'POINT')
        s.core=sph((0,17,3.4),2.3,mat('core',(1,.64,.18),.4,emit=1.7*max(k,.45)),None,seg=36);tor((0,16.6,3.4),2.6,.22,go,None,(pi/2,0,0));L=light((0,13.8,3.4),(0,0,1),1500*k,2.,SUNC);
        if red: light((0,-2,5.6),(0,2,0),260,1.,(1,.08,.04))
def Home3(mood='night'): 
    air((.05,.035,.03),.004);H=Home(mood);return H
# ------------------------------------------------------------------ 0
def open_():
    """the whole world cut open: sun and villas above, the dark town below"""
    u_=Under(z=None,near=False,shaft=False,roof=False,fogd=.0035);w3.FOG[0]=None;q=MOOD['day'];sky(q[0],q[1],q[2],.80,None,cover=.50);zr=21.;st=mat('rusts',(.20,.15,.13),.7,.3);box((0,40,zr+.6),(150,117,1.6),st,None,0);[box((x,-18.7,zr+.55),(.55,.5,1.9),mat('rustq',(.12,.09,.08),.6,.4),None,.05) for x in range(-40,41,4)];[cyl((0,-18.9,zr+q),.13,150,mat('rustp',(.30,.14,.07),.5,.6),None,(0,pi/2,0),12) for q in(-.1,1.15)]
    box((0,40,zr+1.45),(150,117,.12),mat('gr3',(.20,.52,.10),.95),None,0);box((0,40,zr+1.49),(7,117,.12),mat('pvt',(.66,.56,.42),.7),None,0);[box((d*3.6,40,zr+1.55),(.3,117,.16),GOLD(),None,0) for d in(-1,1)]
    G=emp((0,0,zr+1.5));old=set(lib.S.collection.objects);[villa(d*(8.4+.6*(i%2)),-9+9*i,-d*.75,.80) for i in range(4) for d in(-1,1)];[palm(d*4.7,-15+6*i,.95,0,i) for i in range(8) for d in(-1,1)];box((-8.3,-14.6,.03),(5.6,5.4,.08),water(),None,0);lounge(1.25,-15.6,.25);umbrella(2.35,-14.7);p=rich1((1.25,-15.6,0),.25);p.sit((.4,.4),(.4,.4),(0,0,0));w_=one_(1,(-1.5,-15.2,0),.25);w_.pose((.2,2.4),(.2,.3));w_.face('joy',0,1,'happy')
    for o in set(lib.S.collection.objects)-old:
        if o.parent is None: o.parent=G
    box((0,86,7.5),(220,.4,27),mat('bkd',(.010,.013,.028),1.),None,0);[box((d*62,30,7.5),(.4,120,27),mat('bkd'),None,0) for d in(-1,1)]
    for w_ in lib.S.world.node_tree.nodes:
        if w_.type=='BACKGROUND' and not w_.inputs[0].links: w_.inputs[1].default_value=.30;w_.inputs[0].default_value=(.20,.30,.62,1)
    sph((0,95,44),(8,2,8),mat('sunm1',(1,.76,.22),.4,emit=1.35),None,seg=40);sun((.62,.25,-.3),3.6,(1,.90,.70),.03);cyl((0,18,20.3),2.2,.3,mat('hole',(1,.72,.30),.5,emit=2.),None,v=30);ray((0,18,20.4),(0,18,0),2.,4.6,(1,.60,.20),.24);light((0,18,19),(0,18,0),6500,2.,SUNC,'SPOT',.7)
    for y in(-14,-4,6,28): [light((d*4.4,y,4.5),(d*2,y,0),320,.4,WARM,'POINT') for d in(-1,1)]
    c1=S3(((.6,-25,25.4),(0,10,25.6)),((0,-27,25.0),(0,10,24.6)),24,f=0);c2=S3(((0,-27,25.0),(0,10,24.6)),((0,-29,10.5),(0,14,10.2)),24,f=0)
    def u(k,t,T): c1(k/.42,T) if k<.42 else c2(ease((k-.42)/.50),T)
    return u
def shelf():
    w=mat('sbdc',(.30,.17,.08),.8);box((0,.1,.55),(3.0,.9,1.0),w,None,.03);box((0,.0,1.08),(3.2,1.1,.08),mat('sbde',(.38,.22,.11),.7),None,.02);[box((d*1.5,.4,1.6),(.10,.10,3.0),w,None,.02) for d in(-1,1)];box((0,.55,1.90),(3.0,.36,.06),w,None,.01);a=[mat('clos%d'%i,c,.9) for i,c in enumerate(((.45,.08,.06),(.62,.54,.40)))];[box((-1.40+.40*i,-.05,3.02),(.40,1.5,.05),a[i%2],None,.0,(.32,0,0)) for i in range(8)];b=box((0,-.62,2.62),(2.3,.06,.42),mat('sbdf',(.20,.11,.05),.8),None,.02);word('SUNLIGHT',(0,-.67,2.62),.30,mat('sgnl',(1,.70,.25),.5,emit=3.2))
def stall():
    U=Under();shelf();J=[jar((x,.0,1.12),None,1.05+.1*(i%2),lt=5,tag=('$900','$950','$999')[i]) for i,x in enumerate((-.75,0,.75))];[jar((-1.2+.40*i,.55,1.93),None,.72,lt=0) for i in range(7)];s=finn((.55,1.05,0),0,scarf=None);s.r.location=(.9,1.0,0);h=hero((-.55,-1.55,0),pi-.15);key((0,-.4),.55);light((0,-.6,2.2),(0,.3,1.2),16,.5,SUNC);c=S3(((-1.25,-4.3,1.75),(.1,0,1.55)),((-.65,-2.9,1.62),(.1,0,1.50)),28,focus=(0,0,1.3))
    def u(k,t,T): h.pose((.15,.1),(.15,.1),head=(-.05,0,-.2));s.pose((.2,.1),(1.1,-.1));s.face('neutral',0,s.idle(T));c(k,T)
    return u
# ------------------------------------------------------------------ 1
def roof_():
    U=Under(people=9);X=crowd(5,5.5,pi);light((0,1,4),(0,6,1),200,1.5,WARM);c=S3(((-1.6,-3.5,1.0),(0,24,9.0)),((-.9,-1.5,1.2),(0,28,13.5)),21,f=0);M=Motes((0,3,3),(6,6,5),50)
    def u(k,t,T): U.walk(T);M(T);c(ease(k),T)
    return u
def rich_():
    S=Top();lounge(.3,.6);p=rich1((.3,.55,.10));glasses_(p);umbrella(1.75,1.6);g=mat('gls',(.9,.95,1),.05,alpha=.25);e=emp((0,-.02,-.60),p.arm[0]);cyl((0,0,0),.07,.24,mat('oj',(1,.50,.05),.2,emit=.35),e,v=20,r2=.085);cyl((0,0,.02),.078,.30,g,e,v=20,r2=.095);tube([(.02,0,.05),(.06,0,.26)],.010,mat('red',(.9,.05,.04),.5),e);light((-2.5,-3.5,3),(.3,.4,1),120,1.5,(1,.94,.84));c=S3(((-1.8,-3.7,1.0),(.3,3,1.7)),((-1.1,-2.7,1.1),(.3,3,1.55)),25,focus=(.3,.3,1.2),f=1.6)
    def u(k,t,T): p.r.location=(.3,.30,.10);p.r.rotation_euler=(-.62,0,0);p.pose((1.5+.25*sin(T*2),.15),(.35,.25),1.35,1.35,head=(.20,0,.08*sin(T*2)));p.face('happy',0,1,'shut' if k<.6 else 'open');c(k,T)
    return u
# ------------------------------------------------------------------ 2
def night_():
    U=Under(people=11,seed=1);light((-1.5,1,4.5),(0,7,.6),260,1.,WARM);c=S3(((-3.0,-7,3.2),(0,12,2.6)),((-1.0,-3.4,1.9),(0,14,3.4)),24,f=0)
    def u(k,t,T): U.walk(T);c(ease(k),T)
    return u
def me_():
    U=Under(people=5);h=hero((0,0,0));key();c=S3(((.55,-3.5,1.0),(0,0,1.35)),((.15,-2.3,1.25),(0,0,1.45)),28,focus=at(h))
    def u(k,t,T): q=ease(k*3);h.pose((.15,.12),(.2+.1*sin(T*9)*q,.3+2.1*q+.25*sin(T*9)*q),head=(0,.08*sin(T*3),0));h.face('happy',0,h.idle(T),'open');U.walk(T);c(k,T)
    return u
def soup():
    U=Under(people=4);m=mama((-.12,.6,0));w=mat('sbdc',(.30,.17,.08),.8);box((0,-.25,.42),(2.4,.7,.84),w,None,.03);po=mat('lpo',(.06,.06,.07),.35,.6);cyl((.50,-.25,1.08),.42,.46,po,None,v=32,bev=.03);tor((.50,-.25,1.31),.42,.03,po);so=mat('sop',(.80,.34,.06),.25);cyl((.50,-.25,1.27),.38,.04,so,None,v=30);[cyl((x,-.35,.93),.15,.12,mat('bow',(.75,.72,.66),.5),None,v=24,r2=.19) for x in(-.65,-1.0)];S_m=[sph((0,0,0),.1,mat('stm',(.6,.62,.7),1.,alpha=.05),None,seg=14) for _ in range(12)];l=emp((0,0,-.62),m.arm[1]);cyl((0,0,-.18),.022,.6,mat('rimS',(.65,.62,.58),.3,.9),l,v=10);b=emp((-.0,0,2.55));box((0,-.1,0),(1.5,.06,.40),mat('sbdf',(.20,.11,.05),.8),b,.02);word('SOUP',(0,-.15,0),.30,mat('sgnl',(1,.70,.25),.5,emit=3.2),b);[cyl((d*.6,-.1,2.95),.012,.5,po,None,v=6) for d in(-1,1)];key((0,.2),.9);light((.15,-.2,1.8),(.1,.5,1.6),10,.3,WARM);c=S3(((-.9,-3.2,1.7),(.0,.3,1.55)),((-.3,-2.5,1.6),(.05,.3,1.55)),27,focus=at(m))
    def u(k,t,T):
        m.pose((.25,.15),(1.25+.12*sin(T*5),.10+.16*cos(T*5)),head=(.14,0,.06*sin(T*2)));m.face('happy',0,m.idle(T),'open');m.look(.3,-1)
        for i,o in enumerate(S_m): q=(T*.45+i/12)%1;o.location=(.50+.20*sin(i*2.4+T)*(.4+q),-.25,1.35+1.0*q);o.scale=((.08+.22*q)*(1-q)**.4,)*3
        c(k,T)
    return u
def lamps():
    U=Under(people=3);h=hero((.55,.25,1.55),pi/2+.75);po=mat('lpo',(.06,.06,.07),.35,.6);cyl((0,0,1.7),.06,3.4,po,None,v=14);L=emp((0,0,3.45));[box((dx*.17,dy*.17,.0),(.03,.03,.5),po,L,0) for dx in(-1,1) for dy in(-1,1)];box((0,0,.29),(.46,.46,.08),po,L,.02);box((0,0,-.27),(.40,.40,.06),po,L,.02);sph((0,0,0),.13,mat('blb',(1,.62,.20),.4,emit=2.2),L,seg=18);light((0,-.1,3.4),(0,0,0),75,.15,WARM,'POINT');w=mat('sbde',(.38,.22,.11),.7)
    for d in(-1,1): cyl((.62+.22*d,.32,1.0),.03,2.3,w,None,(0,0,0),10)
    [cyl((.62,.32,.25+.32*i),.022,.44,w,None,(0,pi/2,0),8) for i in range(6)];cl=box((0,-.05,-.60),(.30,.10,.26),mat('clor',(.70,.64,.52),.95),h.arm[0],.04);light((3,1.6,4),(0,0,2.4),130,.6,BLUE);light((-1.5,-3,3),(.4,0,2.6),40,.8,WARM);c=S3(((-1.4,-3.6,1.5),(.3,.1,2.75)),((-.9,-2.9,1.9),(.25,.1,2.9)),27,focus=(.4,.2,3.0))
    def u(k,t,T): h.pose((2.15+.18*sin(T*9),.15*cos(T*9)),(1.2,.1),head=(-.15,0,.05*sin(T*4)));h.face('neutral',0,h.idle(T));U.walk(T);c(k,T)
    return u
# ------------------------------------------------------------------ 3
def price():
    U=Under();shelf();j=jar((0,-.1,1.12),None,1.7,lt=9);b=emp((.62,-.25,1.42),None,(0,0,-.15));box((0,0,0),(.62,.03,.46),mat('tagp',(.90,.82,.62),.9),b,.01);word('1 JAR',(0,-.025,.10),.13,mat('ktx',INK),b);word('1 MONTH',(0,-.025,-.08),.115,mat('tred',(.75,.05,.03),.7),b);co=GOLD();[cyl((-.75+.13*(i%3),-.25+.05*(i%2),1.14+.03*(i//3)),.10,.028,co,None,v=20) for i in range(15)];light((-1.6,-2.2,2.6),(0,0,1.3),45,.6,WARM);light((1.8,.9,2.6),(0,0,1.4),40,.5,BLUE);c=S3(((-.55,-2.5,1.75),(.10,-.1,1.52)),((-.15,-1.75,1.60),(.14,-.1,1.50)),28,focus=(0,-.3,1.45),f=.9)
    def u(k,t,T): q=1+.05*sin(T*5);[setattr(o,'scale',(a*q,a*q,b_*q)) for o,(a,b_) in zip(j[1],((.095,.115),(.118,.138)))];c(k,T)
    return u
def table(cake=True):
    w=mat('sbde',(.38,.22,.11),.7);box((0,-.55,Z+.72),(1.9,.95,.08),w,None,.02);[box((dx*.82,-.55+dy*.36,Z+.35),(.09,.09,.70),w,None,.01) for dx in(-1,1) for dy in(-1,1)]
    if cake: cyl((-.48,-.55,Z+.86),.25,.18,mat('cak',(.92,.80,.62),.8),None,v=30,bev=.03);cyl((-.48,-.55,Z+.965),.255,.04,mat('ici',(.90,.42,.48),.5),None,v=30,bev=.015);[(cyl((-.48+.12*sin(a),-.55+.12*cos(a),Z+1.05),.013,.14,mat('cnd',(.9,.9,.85),.6),None,v=8),sph((-.48+.12*sin(a),-.55+.12*cos(a),Z+1.145),(.014,.014,.028),mat('flm',(1,.60,.15),.5,emit=10),None,seg=10)) for a in(0,2.1,4.2)]
def dimhome(k=.18):
    for o in lib.S.collection.objects:
        if o.type=='LIGHT': o.data.energy*=k
def bday():
    H=Home3();dimhome(.14);nosun();table();h=hero((-.38,.25,Z));m=mama((.42,.3,Z));j=jar((.12,-.60,Z+.76),None,.95,lt=1.);L=j[2];r_=[ray((.12,-.60,Z+1.),(.12+1.5*sin(a),-.3+.8*cos(a),Z+2.6),.03,.28,(1,.60,.20),.05,16) for a in(-1.1,-.4,.4,1.1)];M=Motes((.1,-.3,Z+1.5),(2.2,1.2,1.4),70);on=tw(3,13,'bday');c=S3(((.55,-3.6,1.65),(.0,0,1.35)),((.2,-2.7,1.55),(.02,0,1.38)),27,focus=at(h))
    def u(k,t,T):
        q=ease((t-on)/.35);L.data.energy=.8+75*q;[setattr(o,'hide_render',q<.3) for o in r_];[setattr(o[0],'hide_render',q<.3) for o in M.P];M(T);[setattr(o,'scale',(a*(1+.5*q),a*(1+.5*q),b*(1+.4*q))) for o,(a,b) in zip(j[1],((.095,.115),(.118,.138)))]
        for i,p in enumerate((h,m)): p.pose((.5+.2*q,.2+.15*q),(.5+.2*q,.2+.15*q),head=(.10*(1-q),0,0));p.face('joy' if q>.5 else 'happy',.2*q,p.idle(T),'open');p.look(.6-1.2*i,-1)
        c(k,T)
    return u
# ------------------------------------------------------------------ 4 5
def aura(p,s_,z=2.0,sz=.34,col=(1,.80,.15)):
    m=mat('aur%.2f'%col[1],col,.4,emit=1.6);k=mat('aurk',(.02,.015,.02),.6);e=emp((0,0,z),p.r);[word(s_,(dx*.018,.02,dz*.018),sz,k,e) for dx in(-1,0,1) for dz in(-1,0,1) if dx or dz];word(s_,(0,0,0),sz,m,e);return e
def greg5():
    U=Under(people=4);g=gregg((0,0,0));J=[jar((-.98+.49*i,-.75,.02),None,1.15,lt=3) for i in range(5)];e=aura(g,'+9999 AURA',2.12,.30);key();fl=tw(4,2,'greg5');W=light((0,-.8,1.5),(0,0,1.2),1,.8,SUNC,'POINT');W.data.energy=0;R_=[ray((-.98+.49*i,-.75,.45),(-2.2+1.1*i,1.2,3.6),.05,.35,(1,.60,.20),.13,16) for i in range(5)];M=Motes((0,-.3,1.3),(2.6,1.2,2.4),90);c=S3(((-.4,-4.6,1.0),(0,0,1.45)),((-.1,-3.5,1.0),(0,0,1.50)),26,focus=at(g))
    def u(k,t,T):
        q=ease((t-fl)/.3);[setattr(o,'hide_render',q<.2) for o in R_];[setattr(o[0],'hide_render',q<.2) for o in M.P];M(T*2);W.data.energy=62*q;e.scale=(max(.001,back((t-tw(4,6,'greg5'))/.3)),)*3
        g.pose((.3,.3+1.5*q),(.3,.3+1.5*q),head=(-.15*q,0,0),z=.12*q+.04*q*sin(T*5));g.face('joy' if q>.3 else 'happy',0,1,'happy' if q>.6 else 'open');U.walk(T);c(k,T)
    return u
RED=(.88,.10,.05)
def redgreg(loc=(0,0,0)): 
    g=gregg(loc,0,skin=RED,dirt=.9,hair=(.05,.035,.03),cut='spike');return g
def smoke(p,n=10):
    S_m=[sph((0,0,0),.1,mat('smk',(.25,.24,.26),1.,alpha=.35),p.r,seg=14) for _ in range(n)]
    def f(T):
        for i,o in enumerate(S_m): q=(T*.6+i/n)%1;o.location=(.20*sin(i*2.4+T)*(.5+q),0,1.75+.9*q);o.scale=((.05+.16*q)*(1-q)**.5,)*3
    return f
def cooked():
    U=Under(people=4);g=redgreg();f=smoke(g);key();c=S3(((.5,-3.8,1.2),(0,0,1.45)),((.1,-2.4,1.4),(0,0,1.5)),28,focus=at(g))
    def u(k,t,T): f(T);g.pose((.1,.35),(.1,.35),head=(0,0,.05*sin(T*20)));g.face('neutral',0,1,'open',1.12);g.look(0,0);c(back(k*2.5),T)
    return u
def worth():
    U=Under(people=4);g=redgreg();f=smoke(g);key();c=S3(((-.2,-1.9,1.45),(0,0,1.55)),((-.05,-1.4,1.5),(0,0,1.58)),28,focus=at(g))
    def u(k,t,T): f(T);g.pose((.3,.2),(1.7,.35+.1*sin(T*14)),head=(0,.12*sin(T*6),0));say(g,'G',T,'joy','open');c(k,T)
    return u
# ------------------------------------------------------------------ 6
def elev():
    U=Under(z=14,sy=11);X=crowd(10,3.0,pi);light((0,-2,4),(0,4,1),150,1.5,WARM);c=S3(((-1.2,-3.4,1.2),(0,11,8.5)),((-.5,-2.4,1.8),(0,11,4.2)),23,f=0);M=Motes((0,8,4),(7,8,7),60)
    def u(k,t,T): U.c.location.z=14.5-12.6*ease(k*1.05);M(T);[p.pose((.15,.1),(.15,.1),head=(-.25,0,0)) for p in X];[p.pose((.2,2.4+.2*sin(T*8)),(.2,.2),head=(-.25,0,0)) for p in X[1::3]];c(ease(k),T)
    return u
def picked():
    U=Under(shaft=False);cg=cage((0,3.4,.02),lt=120);p=rosa3((0,.2,0),0);X=crowd(5,1.2,.0,1.3)+[];[setattr(q.r.location,'x',(-2.4,-1.5,1.5,2.4,3.2)[i]) for i,q in enumerate(X)];R_=ray((0,1.1,8),(0,1.1,0),.6,1.1,(1,.60,.20),.13);light((0,.1,7.5),(0,.2,0),700,.3,SUNC,'SPOT',.34);key((0,.2),.6);C_=[(box((0,0,0),(.05,.05,.015),mat('cf%d'%(i%4),((1,.75,.2),(.9,.2,.2),(.3,.6,1),(.95,.95,.9))[i%4],.6,emit=.5),None,0),random.Random(i)) for i in range(70)];C_=[(o,r.uniform(-2.4,2.4),r.uniform(-1,2.4),r.uniform(0,4),r.uniform(.6,1.2)) for o,r in C_];c=S3(((.7,-4.2,.9),(0,.4,1.6)),((-.3,-3.2,1.1),(0,.4,1.62)),26,focus=at(p))
    def u(k,t,T):
        for o,x,y,z,v in C_: o.location=(x+.2*sin(T*2+z),y,(z-T*v)%4);o.rotation_euler=(T*3+x,T*4+y,0)
        cheers(X,T);p.pose((.3,2.2+.2*sin(T*8)),(.3,2.2-.2*sin(T*8)),z=.12*abs(sin(T*6)));p.face('joy',.3,1,'open');c(ease(k),T)
    return u
def rosa3(loc,rz=0,**k): return P3(loc,rz,.92,**dict(dict(skin=(.48,.25,.13),top=(.72,.48,.08),pants=(.28,.13,.32),shoes=(.40,.14,.20),hair=(.03,.02,.02),cut='pony',girl=True,emblem='star'),**k))
# ------------------------------------------------------------------ 7 8
def luna1():
    U=Under(people=4);l=luna((.32,0,0),-.1);h=hero((-.55,.05,0),.25);key((0,0),1.1);c=S3(((.5,-3.6,1.2),(-.05,0,1.42)),((.12,-2.5,1.35),(-.02,0,1.5)),28,focus=at(l))
    def u(k,t,T): l.pose((.2,.15),(.25,.75),head=(0,.10+.05*sin(T*3),.22));h.pose((.2,.55),(.2,.15),head=(0,-.12,-.25));l.face('joy',.25*abs(sin(T*7)),l.idle(T),'open');h.face('happy',0,h.idle(T),'open');h.look(.9);l.look(-.7,-.3);U.walk(T);c(k,T)
    return u
def wave_():
    U=Under(shaft=False);g=GOLD();cg=cage((0,3.2,.02),lt=170);l=luna((0,-.15,.16),0);l.r.parent=cg;h=hero((-.75,-.9,0),pi+.1);m=mama((.75,-.8,0),pi-.1);ray((0,3.2,18),(0,3.2,0),1.1,2.0,SUNC,.13);key((0,0),.5);light((0,1.2,2),(0,3,1.8),50,.5,SUNC);c=S3(((-.15,-4.2,1.15),(0,3,1.9)),((-.05,-3.6,.95),(0,3,3.2)),26,focus=lambda:(0,2.6,2))
    def u(k,t,T): cg.location.z=.02+3.0*ease((k-.25)/.75);l.pose((.3,.2),(.4,2.35+.3*sin(T*9)),head=(.10,0,0));l.face('joy',.2,1,'open');l.look(0,-.8);h.pose((.2,.2),(.3,2.2+.25*sin(T*8)),head=(-.22,0,0));m.pose((.8,-.3),(.8,-.3),head=(-.20,0,0));c(k,T)
    return u
def never_():
    U=Under(hole=.55);box((0,-.2,.35),(1.3,.6,.12),mat('sbde',(.38,.22,.11),.7),None,.03);[box((d*.5,-.2,.17),(.1,.45,.32),mat('sbdc',(.30,.17,.08),.8),None,.02) for d in(-1,1)];h=hero((0,-.05,0),pi);light((-1.9,-1.6,2.7),(0,0,1.),30,.6,WARM);c=S3(((-.9,-3.0,1.1),(0,14,5.0)),((-.5,-4.6,1.7),(0,18,8.2)),24,focus=(0,0,1.2),f=2.)
    def u(k,t,T): h.sit((.5,.05),(.5,.05),(-.32,0,0));h.r.location.z=.17;c(ease(k),T)
    return u
# ------------------------------------------------------------------ 9 10 11
def finnset(): U=Under(people=3);box((0,.05,.36),(1.7,.6,.12),mat('sbde',(.38,.22,.11),.7),None,.03);[box((d*.7,.05,.17),(.12,.5,.32),mat('sbdc',(.30,.17,.08),.8),None,.02) for d in(-1,1)];f=finn((0,.05,.17));light((-1.7,-1.4,2.4),(0,0,1.),62,.35,WARM);light((1.9,1.5,2.8),(0,0,1.2),110,.5,BLUE);return U,f
def finn1():
    U,f=finnset();c=S3(((1.4,-3.9,1.3),(0,0,1.2)),((.6,-2.8,1.3),(0,0,1.32)),27,focus=(0,-.2,1.5))
    def u(k,t,T): f.sit((.9,-.1),(.9,-.1),(.10,0,.25));f.r.location.z=.17;f.face('angry',0,f.idle(T));f.look(1);U.walk(T);c(k,T)
    return u
def finn2():
    U,f=finnset();c=S3(((.35,-2.3,1.5),(0,0,1.50)),((.15,-1.8,1.52),(0,0,1.54)),28,focus=(0,-.3,1.5))
    def u(k,t,T): f.sit((.9,-.1),(1.5,.0),(.06,0,.05*sin(T*3)),lean=(.12,0,0)) if 0 else f.sit((.9,-.1),(1.5,.0),(.06,0,.05*sin(T*3)));f.r.location.z=.17;say(f,'F',T,'angry','open');f.look(0);c(k,T)
    return u
def finn3():
    U,f=finnset();c=S3(((.05,-1.5,1.54),(0,0,1.55)),((.02,-1.12,1.55),(0,0,1.56)),29,focus=(0,-.3,1.5))
    def u(k,t,T): f.sit((.9,-.1),(.9,.0),(.05,0,0));f.r.location.z=.17;say(f,'F',T,'sad','open');f.look(0);c(k,T)
    return u
def crazy_():
    U=Under(people=3);h=hero((-.45,0,0),.2);g=gregg((.5,.05,0),-.2);key();c=S3(((-.4,-3.3,1.2),(0,0,1.42)),((-.1,-2.6,1.3),(0,0,1.45)),28,focus=at(h))
    def u(k,t,T): h.pose((.3,.2),(1.9,.9+.25*sin(T*12)),head=(0,.12,-.2));g.pose((.6,-.2),(.6,-.2),head=(-.12+.08*sin(T*12),0,.1));h.face('happy',0,1,'open');g.face('joy',.6*abs(sin(T*12)),1,'happy');h.look(.9);U.walk(T);c(k,T)
    return u
# ------------------------------------------------------------------ 12 13 14
def light1():
    U=Under(z=2.);X=crowd(14,1.2,0,1.0);h=hero((0,-.1,0));st=tw(12,5,'light1');L=light((0,20,18),(0,0,0),9000,.2,SUNC,'SPOT',.13);R=[ray((0,20,18),(0,0,0),.2,1.1,SUNC,.30)];light((0,-6,4),(0,1,1),130,2.,(.45,.6,1));sp=cyl((0,0,.012),1.0,.01,mat('spt',(1,.72,.30),.5,emit=1.2,alpha=.35),None,v=36);c=S3(((-1.2,-7.4,4.4),(0,3,1.2)),((-.3,-5.0,3.0),(0,2,1.4)),25,focus=(0,0,1.4),f=2.2)
    def u(k,t,T):
        q=min(1,t/max(.1,st));x=2.6*cos(q*3*pi/2+0)*(1-q)**.5 if q<1 else 0;x=2.6*sin(q*2.5*pi)*(1-q)**.6;aim(L,(x,.2,.6));a,b=Vector((0,20,18)),Vector((x,.1,0));o=R[0];o.location=(a+b)/2;o.rotation_euler=(a-b).to_track_quat('Z','Y').to_euler();sp.location.x=x;sp.location.y=.1
        for p in X: d=max(0,1-abs(p.x0.x-x)/1.0);p.pose((.2,.1+.6*d),(.2,.1+.6*d),head=(-.12,0,0));p.face('shock' if d>.4 else 'happy',0,p.idle(T),'open');p.look((x-p.x0.x)*.6,.6)
        h.pose((.15,.12),(.15,.12));h.face('happy' if q<1 else 'shock',0,1,'open');h.look(x*.6,.6);c(k,T)
    return u
def onme():
    U=Under(z=2.);X=crowd(5,1.4,0,1.0);h=hero((0,0,0));ray((0,5,9),(0,0,.2),.4,1.0,SUNC,.22);light((0,-.3,6),(0,0,1),520,.3,SUNC,'SPOT',.5);light((-.8,-2.4,1.9),(0,0,1.5),42,.5,SUNC);M=Motes((0,-.4,1.6),(1.8,1.2,1.8),80);c=S3(((.1,-3.0,1.35),(0,0,1.45)),((0,-1.45,1.48),(0,0,1.56)),28,focus=at(h))
    def u(k,t,T): M(T);h.pose((.2,.2),(.2,.2),head=(-.06,0,0));h.face('shock',0,1,'open',1.08);h.look(0,.8);[(p.pose((.1,.1),(.1,.1),head=(0,0,-.4*(p.x0.x>0)+.4*(p.x0.x<0))),p.face('shock',0)) for p in X];c(ease(k*1.3),T)
    return u
def cheer_():
    U=Under(z=2.);X=crowd(14,.8,0,1.);h=hero((0,-.4,0));light((0,-.6,7),(0,-.2,1),900,.6,SUNC,'SPOT',.8);key((0,0),1.1);C_=[(box((0,0,0),(.05,.05,.015),mat('cf%d'%(i%4),((1,.75,.2),(.9,.2,.2),(.3,.6,1),(.95,.95,.9))[i%4],.6,emit=.5),None,0),random.Random(i)) for i in range(80)];C_=[(o,r.uniform(-2.6,2.6),r.uniform(-2,3),r.uniform(0,4),r.uniform(.6,1.2)) for o,r in C_];c=S3(((.8,-4.6,1.9),(0,.6,1.5)),((-.5,-4.0,1.6),(0,.6,1.5)),25,focus=at(h),f=1.8)
    def u(k,t,T):
        for o,x,y,z,v in C_: o.location=(x+.2*sin(T*2+z),y,(z-T*v)%4);o.rotation_euler=(T*3+x,T*4+y,0)
        cheers(X,T);h.pose((.3,.8),(.3,.8));h.face('joy',.3,1,'open');c(k,T)
    return u
def hug_():
    U=Under(z=2.);h=hero((-.32,-.12,0),pi*.60);m=mama((.46,.0,0),-pi*.42);light((-2.2,-1.8,2.3),(0,0,1.3),75,.5,WARM);light((1.6,1.9,2.8),(0,0,1.3),130,.5,BLUE);c=S3(((-1.0,-3.3,1.3),(.08,0,1.4)),((-.55,-2.2,1.4),(.10,0,1.48)),28,focus=(.1,-.1,1.5))
    def u(k,t,T): h.pose((1.35,.05),(1.35,.05),head=(.04,.10,-1.25));m.pose((1.30,.0),(1.30,.0),head=(.08,-.14,1.0));h.face('happy',0,1,'shut');m.face('cry',0,1,'shut');m.tear(T,.9);c(k,T)
    return u
def lastjar():
    U=Under(z=2.);h=hero((-.72,.0,0),1.0);m=mama((.72,.0,0),-1.0);j=jar((0,-.25,1.02),None,1.15,lt=22);light((-1.8,-2.6,2.5),(0,0,1.3),42,.6,WARM);light((1.6,1.9,2.8),(0,0,1.3),110,.5,BLUE);c=S3(((.2,-3.4,1.4),(0,0,1.4)),((.05,-2.5,1.35),(0,0,1.38)),28,focus=(0,-.3,1.3))
    def u(k,t,T): q=ease(k*1.6);j[0].location.x=.20*(1-q)-.05;m.pose((1.15,-.10),(1.15,-.25),head=(.16,0,0));h.pose((.3+.8*q,-.15),(.3+.8*q,-.1),head=(.12,0,0));h.face('sad' if k>.3 else 'neutral',0,h.idle(T));h.look(0,-1);m.face('sad',0,m.idle(T));c(k,T)
    return u
def mom2():
    U=Under(z=2.);m=mama((0,0,0),-.15);j=jar((-.1,-.55,.78),None,.9,lt=9);light((-1.6,-2.0,2.2),(0,0,1.5),46,.5,WARM);light((1.5,1.5,2.6),(0,0,1.4),110,.5,BLUE);c=S3(((-.35,-1.95,1.45),(0,0,1.50)),((-.15,-1.45,1.5),(0,0,1.55)),28,focus=at(m))
    def u(k,t,T): m.pose((1.0,-.2),(1.0,-.2),head=(.08,.06*sin(T*2),0));say(m,'M',T,'cry','open');m.tear(T,.9);m.look(-.3,-.3);c(k,T)
    return u
# ------------------------------------------------------------------ 15
def up1():
    U=Under(shaft=False,people=3);cg=cage((0,0,0),lt=70);h=hero((0,-.25,.16));j=jar((0,-.26,-.60),h.arm[0],.6);KL=light((-1.2,-2.6,2.2),(0,0,1.5),60,.5,SUNC);c=S3(((.3,-3.5,1.5),(0,0,1.65)),((.1,-2.9,1.6),(0,0,1.70)),27,focus=at(h))
    def u(k,t,T): z=5*k*k+1.2*k;cg.location.z=z;h.r.location.z=z+.16;h.pose((1.0,-.15),(.2,.15),head=(-.10*k,0,0));j[0].rotation_euler=(1.0,0,0);h.face('neutral',0,h.idle(T));h.look(0,k);c(k,T);lib.S.camera.location.z+=z;d=lib.S.camera.data.dof;d.focus_distance=2.8;KL.location.z=2.2+z
    return u
def up2():
    """through the hole into the light, seen from above"""
    S=Top();cg=cage((0,0,-6),lt=30);h=hero((0,-.25,-6));k0=mat('blk',(.01,.01,.012),1.);cyl((0,0,.03),1.62,.12,k0,None,v=40);tor((0,0,.08),1.75,.16,GOLD());light((-2.5,-4,4),(0,0,1.6),160,1.2,(1,.94,.82));P=tw(15,8,'up2');c=S3(((.8,-6.5,1.3),(0,6,1.4)),((.2,-5.0,1.7),(0,6,3.0)),24,focus=(0,0,1.6),f=2.4)
    def u(k,t,T): z=-4.2+4.25*back(ease(k*1.5));cg.location.z=z;h.r.location.z=z+.16;[setattr(o,'hide_render',False) for o in()];h.pose((.2,.2+.6*k),(.2,.2+.6*k),head=(-.08,0,0));h.face('shock' if k<.7 else 'joy',0,1,'open',1.05);c(k,T)
    return u
# ------------------------------------------------------------------ 16
def pools():
    S=Top();[lounge(-15.8,3+2.6*i,pi/2) for i in range(4)];umbrella(-16.6,4.2);umbrella(-16.6,9.4,(.10,.45,.75));p=rich1((-11.5,5.2,-.62));glasses_(p);fl=tor((-11.5,5.2,.20),.62,.20,mat('flo',(.95,.30,.45),.4));q=one_(1,(-10.2,8.6,-.75),.4);light((-9,-3,4),(-11.5,5,1),260,2,(1,.94,.84));c=S3(((-9.4,-1.6,2.6),(-11.6,7,.7)),((-10.0,-.2,1.9),(-11.6,8,.9)),25,focus=(-11.5,5,1),f=2.4)
    def u(k,t,T): p.r.location.z=-.62+.04*sin(T*2);p.pose((.6,1.2),(.6,1.2),head=(-.1,.05*sin(T*2),0));p.face('joy',0,1,'happy');q.pose((.2,2.2+.3*sin(T*8)),(.2,1.8));q.face('joy',.3,1,'open');c(k,T)
    return u
def palms():
    S=Top();c=S3(((.8,-3.0,.8),(-1.5,9,5.0)),((-.4,-1.2,1.2),(1.0,16,5.6)),22,f=0)
    def u(k,t,T): c(ease(k),T)
    return u
def cone(p,s=1.,loc=(0,-.10,-.58),rot=(1.45,0,0)):
    e=emp(loc,p,rot);e.scale=(s,)*3;cyl((0,0,0),.015,.36,mat('wdc',(.80,.52,.22),.8),e,v=16,r2=.11);[sph((x,y,.22+z),r,mat('icr%d'%i,c,.5),e,seg=18) for i,(x,y,z,r,c) in enumerate(((-.05,0,.02,.12,(.98,.55,.65)),(.07,.02,.04,.11,(.98,.92,.78)),(0,0,.17,.115,(.45,.85,.72))))];return e
def ice():
    S=Top();h=hero((0,0,0));e=cone(h.arm[1],1.15);n=cone(h.arm[0],1.15);light((-2.2,-3,2.8),(0,0,1.5),110,1.,(1,.94,.84));c=S3(((-.5,-3.1,1.1),(0,3,1.8)),((-.1,-2.1,1.35),(0,3,1.75)),27,focus=at(h))
    def u(k,t,T): h.pose((1.65+.1*sin(T*6),.05),(1.65-.1*sin(T*6),.05),head=(0,.10*sin(T*6),0),z=.05*abs(sin(T*6)));h.face('joy',.35*abs(sin(T*9)),1,'open');c(ease(k),T)
    return u
def perfect():
    S=Top();lounge(0,.6);h=hero((0,.3,.1));glasses_(h);umbrella(-1.6,1.5);e=cone(h.arm[1],1.,(0,-.10,-.58));light((-2.2,-3.4,2.8),(0,0,1.2),110,1.,(1,.94,.84));c=S3(((1.3,-3.2,1.0),(0,2.6,1.55)),((.7,-2.7,1.2),(0,2.6,1.6)),25,focus=(0,.2,1.2),f=1.6)
    def u(k,t,T): h.r.location=(0,.30,.10);h.r.rotation_euler=(-.62,0,0);h.pose((.3,.25),(1.5+.1*sin(T*4),.1),1.35,1.35,head=(.18,.08*sin(T*3),0));h.face('joy',0,1,'open');c(k,T)
    return u
# ------------------------------------------------------------------ 17
def swing(x,y):
    e=emp((x,y,0));f=mat('clsw',(.80,.12,.08),.5);[tube([(d*1.3,-.6,0),(d*1.3,0,2.4),(d*1.3,.6,0)],.05,f,e) for d in(-1,1)];cyl((0,0,2.4),.05,2.7,f,e,(0,pi/2,0),12);s=emp((0,0,2.4),e);[cyl((d*.30,0,-.95),.012,1.9,mat('rimS',(.65,.62,.58),.3,.9),s,v=6) for d in(-1,1)];box((0,0,-1.9),(.75,.28,.06),mat('sbde',(.38,.22,.11),.7),s,.02);return s
def nokids():
    S=Top();s=swing(1.5,3.5);q=[swing(-1.6,5.5)];e=emp((3.6,8,0));box((0,0,1.6),(1.,1.,.1),mat('gold3',(1,.62,.14),.28,1),e,.02);box((0,-1.3,.85),(.7,2.4,.06),mat('clsl',(.10,.42,.80),.35),e,.02,(.72,0,0));h=hero((-.3,-.8,0),pi);light((-2.2,-4,3),(0,0,1.2),90,1.,(1,.94,.84));c=S3(((-.9,-4.6,1.4),(.3,4,1.6)),((-.6,-5.8,2.2),(.3,5,1.7)),24,focus=(-.3,-.8,1.3),f=2.)
    def u(k,t,T): s.rotation_euler[0]=.35*sin(T*2);q[0].rotation_euler[0]=.2*sin(T*2+1);h.pose((.15,.12),(.15,.12),head=(0,0,.8*sin(t*2.2)));c(ease(k),T)
    return u
def notone():
    S=Top();s=swing(0,1.);h=hero((-1.1,3.4,0),0);c=S3(((.9,-1.6,.75),(-.1,1,.95)),((.4,-1.1,.8),(-.2,1,1.0)),27,focus=(0,.9,.6),f=.8);T_=emp((0,-.02,-1.80),s);tb=mat('tdb',(.42,.24,.11),.95);sph((0,0,.12),.15,tb,T_,seg=16);sph((0,-.02,.33),.12,tb,T_,seg=16);[sph((.10*d,0,.43),.05,tb,T_,seg=12) for d in(-1,1)];[sph((.045*d,-.13,.35),.016,mat('ktx',INK),T_,seg=10) for d in(-1,1)];[sph((.15*d,-.05,.14),.06,tb,T_,seg=12) for d in(-1,1)]
    def u(k,t,T): s.rotation_euler[0]=.16*sin(T*2.2);h.face('neutral',0);h.pose((.1,.1),(.1,.1));c(k,T)
    return u
# ------------------------------------------------------------------ 18 19
def looksun():
    S=Top();h=hero((-.15,0,0),0);light((-2.2,-3,2.8),(0,0,1.5),100,1.,(1,.94,.84));c=S3(((.5,-2.4,1.2),(-.1,0,1.5)),((.1,-1.7,1.3),(-.1,0,1.58)),28,focus=at(h))
    def u(k,t,T): q=ease((k-.4)/.25);h.arm and h.pose((.15,.12),(.15+2.1*q,.05),head=(-.18*q,0,.0));h.face('neutral',0,1-.35*q);h.look(0,1);c(k,T)
    return u
def screw():
    S=Top(mech=True);c=S3(((0,14,14),(0,64,25)),((3.6,52,29),(4.3,62,31.6)),30,l1=26,f=0)
    def u(k,t,T): c(ease(k*1.5),T)
    return u
def lampsun():
    S=Top(mech=True);h=hero((0,-1.0,0),pi);c=S3(((-.9,-2.9,2.5),(0,64,24)),((-.8,-5.2,1.3),(0,40,11)),30,l1=22,f=0)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(-.30,0,0));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 20
def climb():
    S=Top(mech=True);x,y,z=SUNP;h=hero((x+5.9,y-2.75,12),0+pi);h.r.rotation_euler[2]=pi;light((x+3,y-9,16),(x+5.9,y-2.7,15),420,1.5,(1,.90,.72));c=S3(((x+8.6,y-7.4,12.0),(x+5.6,y-1,15.8)),((x+8.0,y-6.6,13.8),(x+5.4,y-1,17.2)),24,f=0)
    def u(k,t,T): h.r.location.z=12.6+1.6*t*.9;q=sin(T*7);h.pose((2.3+.4*q,.05),(2.3-.4*q,.05),.5+.45*q,.5-.45*q,head=(-.2,0,0));c(k,T);lib.S.camera.location.z+=1.4*t*.8
    return u
def peek():
    """a hatch opens, gold light falls on his face"""
    air((.05,.03,.012),.02);world((.10,.07,.05),.5,(.01,.007,.005));f=mat('rusti',(.17,.11,.08),.5,.6);[box(p,s,f,None,.03) for p,s in(((-1.35,0,1.5),(1.3,.3,4)),((1.35,0,1.5),(1.3,.3,4)),((0,0,2.75),(1.6,.3,1.3)),((0,0,.35),(1.6,.3,1.3)))];[cyl((dx*.92,-.18,1.55+dz*.72),.05,.06,mat('rimS',(.65,.62,.58),.3,.9),None,(pi/2,0,0),12) for dx in(-1,1) for dz in(-1,0,1)];d=emp((-.70,-.15,1.55));box((.70,0,0),(1.38,.10,1.08),mat('rustd',(.30,.20,.13),.45,.6),d,.03);[box((.70,-.06,q),(1.2,.05,.07),f,d,.01) for q in(-.3,.3)];h=hero((0,.75,-.02),0);L=light((0,-1.9,1.9),(0,.7,1.5),70,.5,SUNC);light((0,2.4,2.6),(0,.7,1.5),60,.8,(.55,.75,1));c=S3(((.35,-2.3,1.5),(0,.4,1.52)),((.08,-1.35,1.52),(0,.4,1.54)),28,focus=lambda:(0,.45,1.5))
    def u(k,t,T): q=ease(k*2.);d.rotation_euler[2]=-1.9*q;L.data.energy=8+80*q;h.pose((1.1,.1),(1.1,.1),head=(.05,0,0));h.face('neutral' if k<.62 else 'shock',0,1,'open',1.+.12*ease((k-.6)/.2));h.look(.8*sin(t*4)*(k<.6),0);c(k,T)
    return u
# ------------------------------------------------------------------ 21 22
def winners():
    C=Core(5);h=hero((0,-1.6,0),pi);M=Motes((0,3,2),(6,8,3.6),80);light((1.5,-4,3),(0,-1,1.4),95,.8,(1,.80,.58));c=S3(((-.7,-4.4,1.3),(0,6,2.1)),((-.35,-3.5,1.6),(0,7,2.3)),23,focus=(0,2,1.4),f=2.2)
    def u(k,t,T): M(T);h.r.location.y=-2.0+.5*t;h.walk(T,1.,.25);h.h.rotation_euler=(-.05,0,.4*sin(T*1.5));c(ease(k),T)
    return u
def rows():
    C=Core(6);h=hero((0,3.2,0),pi);M=Motes((0,3,2),(6,8,3.6),60);c=S3(((0,-1.5,4.6),(0,7,1.2)),((0,1.0,5.2),(0,8.4,1.0)),22,f=0)
    def u(k,t,T): M(T);h.pose((.2,.2),(.2,.2),head=(0,0,.8*sin(t*3)));c(ease(k),T)
    return u
def asleepk():
    C=Core(3);p=C.K[0];x,y=p.r.location.x,p.r.location.y;p.r.rotation_euler[2]=.35;light((x+1.3,y-2.2,2.4),(x,y,1.6),34,.5,SUNC);c=S3(((x+1.5,y-2.7,1.55),(x,y,1.65)),((x+1.0,y-2.0,1.7),(x,y,1.75)),28,focus=(x,y-.3,1.7))
    def u(k,t,T): p.h.rotation_euler=(.18,.03*sin(T*1.5),0);p.face('happy',0,1,'shut');c(k,T)
    return u
def sell1():
    C=Core(4);b=mat('lpb',(.05,.05,.055),.6);box((0,1.0,.80),(12,.85,.14),b,None,.05);[cyl((-5+.8*i,1.0,.66),.09,.84,mat('rimS',(.65,.62,.58),.3,.9),None,(pi/2,0,0),14) for i in range(14)];J=[jar((-4+.85*i,1.0,.88),None,1.25,lt=4 if 2<i<8 else 0) for i in range(12)];light((-1.5,-2.5,2.8),(0,1,1),40,.7,WARM);c=S3(((-1.2,-1.6,1.6),(.2,1.2,1.15)),((-.5,-1.2,1.45),(.2,1.2,1.15)),25,focus=(0,.9,1.1))
    def u(k,t,T): [setattr(j[0].location,'x',(-4+.85*i+.9*T+5)%10.2-5) for i,j in enumerate(J)];c(k,T)
    return u
def sell2():
    """inside the jar: two tiny people who hug"""
    C=Core(4);w=mat('sbde',(.38,.22,.11),.7);box((0,0,.9),(3,1.2,.1),w,None,.02);g=mat('jgl2',(.80,.92,1),.05,alpha=.10);cyl((0,0,1.40),.42,.86,g,None,v=36,bev=.06);cyl((0,0,1.90),.34,.12,mat('rustlid',(.50,.30,.14),.4,.8),None,v=30,bev=.02);tor((0,0,1.84),.36,.02,GOLD());a=mama((.075,0,1.0),-1.1);b=one_(4,(-.075,0,1.0),1.1);a.r.scale=(.40,)*3;b.r.scale=(.33,)*3;light((0,-.1,1.86),(0,0,1.1),7,.1,SUNC,'POINT');light((0,-1.6,1.8),(0,0,1.3),12,.4,SUNC);[jar((d*(.85+.42*i),.1*i,.95),None,1.1,lt=3) for d in(-1,1) for i in range(2)];M=Motes((0,-.0,1.4),(.6,.4,.7),40,r=.005);c=S3(((-.3,-2.3,1.55),(0,0,1.42)),((-.05,-1.45,1.45),(0,0,1.36)),28,focus=(0,-.05,1.35),f=.9)
    def u(k,t,T): M(T);a.pose((1.4,-.1),(1.4,-.1),head=(.2,.05*sin(T*2),0));b.pose((1.5,0),(1.5,0),head=(-.1,0,0));a.face('joy',0,1,'shut');b.face('joy',0,1,'shut');c(k,T)
    return u
# ------------------------------------------------------------------ 23 24
def lunatube(face=0.):
    C=Core(4,empty=(1,0));x,y=0,1.6;fm=mat('rusti',(.17,.11,.08),.5,.6);cyl((x,y,.10),.85,.20,fm,None,v=32,bev=.03);tor((x,y,.22),.70,.04,mat('tring',(1,.62,.16),.4,emit=2.));l=luna((x,y,.20),face);return C,l
def found():
    C,l=lunatube();h=hero((-.35,-1.6,0),pi);light((-1.4,-1.0,2.6),(0,1.6,1.5),75,.5,SUNC);light((1.4,-3.8,2.8),(-.3,-1.6,1.3),70,.6,(1,.80,.55));light((1.8,3.4,3),(0,1.6,1.5),70,.6,(.45,.65,1));c=S3(((.9,-3.6,1.4),(0,1.4,1.55)),((.5,-2.5,1.5),(0,1.4,1.62)),26,focus=at(l),f=1.4)
    def u(k,t,T): l.pose((.08,.06),(.08,.06),head=(.24,0,0));l.face('happy',0,1,'shut');h.r.location.y=-1.9+1.1*ease(k);h.walk(T,1.7,.4);h.arm[0].rotation_euler=(-1.1*k,0,0);c(k,T)
    return u
def shake():
    C,l=lunatube(-.55);h=hero((-.62,.95,0),pi-.95);w=tw(23,9,'shake');light((-1.6,-1.6,2.4),(0,1.6,1.5),60,.5,SUNC);light((1.8,3.4,3),(0,1.6,1.5),90,.6,(.45,.65,1));c=S3(((.7,-2.0,1.5),(-.1,1.4,1.55)),((.4,-1.4,1.55),(-.05,1.4,1.6)),27,focus=at(l))
    def u(k,t,T): a=(1-ease((t-w+.2)/.3));s=sin(T*17)*a;h.pose((1.35,.1),(1.35,.1),head=(0,.05*s,0),lean=(.05*s,0,0));l.pose((.1,.06),(.1,.06),head=(.22*a-.04,.14*s,0),lean=(.05*s,.02*s,0));l.face('neutral',0,1,'shut' if t<w else 'open');c(k,T)
    return u
def eyes_():
    C,l=lunatube(-.1);light((-1.2,-.9,2.2),(0,1.6,1.7),40,.4,SUNC);light((1.5,3.,2.8),(0,1.6,1.6),80,.5,(.45,.65,1));c=S3(((-.1,-.5,1.72),(0,1.5,1.74)),((0,.05,1.74),(0,1.5,1.76)),28,focus=lambda:(0,1.32,1.75))
    def u(k,t,T): l.pose((.08,.06),(.08,.06));l.face('neutral',0,ease(k*3) if k<.34 else (.15 if .5<k<.56 else 1),'open' if k>.05 else 'shut');l.look(-.2,0);c(k,T)
    return u
def who_():
    C,l=lunatube(-.05);light((-1.2,-.9,2.2),(0,1.6,1.7),40,.4,SUNC);light((1.5,3.,2.8),(0,1.6,1.6),80,.5,(.45,.65,1));c=S3(((-.25,-.35,1.66),(0,1.5,1.68)),((-.12,-.10,1.68),(0,1.5,1.70)),28,focus=lambda:(0,1.32,1.72))
    def u(k,t,T): l.pose((.08,.06),(.08,.06),head=(0,.20*ease(k*2),0));say(l,'L',T,'neutral','open');l.look(-.1,0);c(k,T)
    return u
# ------------------------------------------------------------------ 25 26 27
def broke():
    C=Core(4);h=hero((0,0,0));light((-1.4,-2.0,2.2),(0,0,1.5),44,.4,SUNC);light((1.7,1.4,2.8),(0,0,1.5),90,.5,(.45,.65,1));c=S3(((.2,-2.1,1.5),(0,0,1.5)),((.05,-1.45,1.52),(0,0,1.55)),28,focus=at(h))
    def u(k,t,T): h.pose((.12,.08),(.12,.08),head=(.10*ease(k*2),0,0),lean=(.03*sin(T*8),0,0));h.face('cry',0,1,'open');h.tear(T,1.);h.look(0,-.4);c(k,T)
    return u
def pocket():
    C=Core(4,k=.6);h=hero((0,0,0));j=jar((0,-.62,.95),None,1.1,lt=14);light((1.7,1.4,2.8),(0,0,1.5),80,.5,(.45,.65,1));light((-1.5,-2.2,2.3),(0,0,1.4),16,.4,SUNC);c=S3(((-.35,-2.7,1.5),(0,-.2,1.35)),((-.1,-1.9,1.55),(0,-.2,1.38)),28,focus=(0,-.5,1.3))
    def u(k,t,T): q=ease(k*2);j[0].location.z=.62+.22*q;h.pose((.6+.5*q,-.22),(.6+.5*q,-.22),head=(.22,0,0));h.face('sad',0,h.idle(T));h.tear(T,.7);h.look(0,-1);c(k,T)
    return u
def opened():
    C=Core(4,k=.35);h=hero((0,.15,0));j=jar((0,-.62,.84),None,1.1,lt=20);h.pose((1.1,-.22),(1.1,-.22));R_=[ray((0,.75,1.35),(3.*sin(a),1.4,1.4+3.*cos(a)),.04,.55,(1,.60,.20),.17,16) for a in(-1.2,-.7,-.2,.3,.8,1.3)];M=Motes((0,-.3,1.7),(3.4,1.6,2.8),150,r=.013);light((1.7,1.4,2.8),(0,0,1.5),50,.5,(.45,.65,1));c=S3(((0,-3.0,1.5),(0,0,1.5)),((0,-2.2,1.5),(0,0,1.55)),27,focus=at(h),f=1.6)
    def u(k,t,T): q=ease(k*2);j[2].data.energy=16+60*q;[setattr(o,'hide_render',k<.12) for o in R_];M(T*1.6);h.pose((1.1,-.22),(1.1,-.22),head=(.05,0,0));h.face('shock',0,1,'open',1.05);h.tear(T,.5);h.look(0,-.6);c(k,T)
    return u
def memhome():
    w3.FOG[0]=((1,.52,.18),.012);H=Home('night');nosun();dimhome(1.05);table();light((-1.5,-3,2.6),(0,0,1.2),150,1.2,(1,.76,.46));light((1.8,1.6,2.6),(0,0,1.4),70,.5,(1,.62,.25));M=Motes((0,-.6,1.6),(3.4,2.,2.2),110,r=.012);[(sph((x,1.2,Z+2.0+.15*(i%2)),(.17,.17,.21),mat('bal%d'%(i%3),((.90,.15,.12),(1,.70,.12),(.12,.42,.85))[i%3],.25),None,seg=20),cyl((x,1.2,Z+1.3),.004,1.2,mat('ktx',INK),None,v=6)) for i,x in enumerate((-2.1,-1.75,1.5,1.85))];return M
def memory():
    M=memhome();h=hero((-.10,.22,Z),0);l=luna((-.90,.20,Z),.25);m=mama((.78,.25,Z),-.2);[(p.hat_('party'),setattr(p.hat.location,'z',.70)) for p in(h,l)];c=S3(((.6,-3.4,1.75),(-.05,0,1.42)),((.15,-2.6,1.7),(-.05,0,1.46)),26,focus=at(h),f=1.5)
    def u(k,t,T):
        M(T)
        for i,p in enumerate((h,l,m)): b=abs(sin(T*6+i));p.pose((1.1,-.2+.35*b),(1.1,-.2+.35*b),head=(0,.08*sin(T*3+i),0),z=.03*b);p.face('joy',.4*abs(sin(T*8+i)),1,'open' if i else 'happy')
        c(k,T)
    return u
def memory2():
    M=memhome();h=hero((-.36,-.0,Z),pi*.55);l=luna((.42,.0,Z),-pi*.45);l.r.scale=(1.05,)*3;[(p.hat_('party'),setattr(p.hat.location,'z',.70)) for p in(h,l)];c=S3(((.5,-3.0,1.6),(.03,0,1.5)),((.15,-2.1,1.55),(.03,0,1.52)),28,focus=(0,-.2,1.6));[setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.type=='MESH' and o.data.materials and o.data.materials[0].name.split('.')[0] in('cak','ici','cnd','flm','sbde')]
    def u(k,t,T): M(T);h.pose((1.35,.05),(1.35,.05),head=(.04,.12,-1.2));l.pose((1.35,.05),(1.35,.05),head=(.06,-.12,1.05));h.face('joy',0,1,'shut');l.face('joy',0,1,'shut');c(k,T)
    return u
def capt():
    C,l=lunatube(-.05);light((-1.2,-.9,2.2),(0,1.6,1.7),52,.4,SUNC);light((1.5,3.,2.8),(0,1.6,1.6),80,.5,(.45,.65,1));M=Motes((0,1.0,1.8),(1.6,.8,1.4),70);c=S3(((-.2,-.5,1.66),(0,1.5,1.68)),((-.08,-.05,1.70),(0,1.5,1.72)),28,focus=lambda:(0,1.32,1.72))
    def u(k,t,T): M(T);l.pose((.3,.1),(.3,.1),head=(-.02,0,0));say(l,'L',T,'cry' if k<.7 else 'joy','open');l.tear(T,1.);l.look(-.1,0);c(k,T)
    return u
# ------------------------------------------------------------------ 28
def hugback():
    C=Core(4);h=hero((-.36,.0,0),pi*.56);l=luna((.42,.0,0),-pi*.44);l.r.scale=(1.05,)*3;light((-1.6,-2.2,2.3),(0,0,1.5),60,.5,SUNC);light((1.7,1.6,2.8),(0,0,1.5),110,.5,(.45,.65,1));M=Motes((0,-.2,1.5),(2.4,1.2,2.),80);c=S3(((-.6,-3.0,1.4),(.03,0,1.42)),((-.1,-2.3,1.45),(.03,0,1.48)),28,focus=(0,-.2,1.6))
    def u(k,t,T): M(T);h.pose((1.35,.05),(1.35,.05),head=(.04,.12,-1.2));l.pose((1.35,.05),(1.35,.05),head=(.06,-.12,1.05));h.face('joy',0,1,'shut');l.face('joy',0,1,'shut');h.tear(T,.8);l.tear(T,.8);c(k,T)
    return u
def sunout():
    S=Top(on=1.);w=tw(28,7,'sunout');ps=[rich1((-1.2,2,0),pi),one_(1,(1.3,3.2,0),pi),one_(2,(-.2,5,0),pi)];sm=S.sun.data.materials[0];SU=[o for o in lib.S.collection.objects if o.type=='LIGHT'];E=[o.data.energy for o in SU];bg=[n for n in lib.S.world.node_tree.nodes if n.type=='BACKGROUND'];B=[n.inputs[1].default_value for n in bg];hm=[m for m in bpy.data.materials if m.name.startswith('sunh')];c=S3(((-.8,-5.2,1.7),(0,40,14)),((-.4,-4.4,1.7),(0,40,15)),23,f=0)
    def u(k,t,T):
        q=1. if t<w else (.25 if t<w+.10 else .85 if t<w+.18 else .1 if t<w+.28 else .5 if t<w+.34 else .035);bs(sm)['Emission Strength'].default_value=1.35*q;[setattr(o.data,'energy',e*q) for o,e in zip(SU,E)];[setattr(n.inputs[1],'default_value',b*max(.03,q)) for n,b in zip(bg,B)];[bs(m)['Emission Strength'].__setattr__('default_value',1.2*q) for m in hm]
        for m in bpy.data.materials:
            if m.get('fog') and m.node_tree:
                for n in m.node_tree.nodes:
                    if n.type=='EMISSION': n.inputs[1].default_value=max(.03,q)
        [p.pose((.2,.3+(1.5 if t>w else 0)),(.2,.3+(1.5 if t>w else 0)),head=(-.25,0,0)) for p in ps];c(k,T)
    return u
def below():
    U=Under(hole=.02,z=None);X=crowd(12,.8,0,1.);D_=[(m,bs(m)['Emission Strength'].default_value) for m in bpy.data.materials if m.use_nodes and any(n.type=='BSDF_PRINCIPLED' for n in m.node_tree.nodes) and bs(m)['Emission Strength'].default_value>.3];LL=[(o,o.data.energy) for o in lib.S.collection.objects if o.type=='LIGHT'];light((2.5,3,5),(0,0,1),260,1.,(.35,.5,1));light((-2,-5,3),(0,0,1.3),70,1.4,(.45,.55,1));c=S3(((.6,-5.6,1.5),(0,3,1.9)),((0,-3.8,1.4),(0,3,1.8)),25,focus=(0,.6,1.5),f=2.)
    def u(k,t,T):
        q=1 if t<.25 else (.5 if int(t*14)%2 else .04) if t<.8 else .02;[setattr(bs(m)['Emission Strength'],'default_value',e*q) for m,e in D_];[setattr(o.data,'energy',e*q) for o,e in LL]
        for i,p in enumerate(X): run(p,T+i*.21,2.4,.55 if i%3 else .9);p.arm[0].rotation_euler=(-2.6+.3*sin(T*9+i),-.2,0);p.arm[1].rotation_euler=(-2.6-.3*sin(T*9+i),.2,0);p.face('shock',.7,1,'open',1.1);p.look(sin(T*4+i),.5)
        c(k,T);shk(.35*sin(T*31))
    return u
# ------------------------------------------------------------------ 29 30 31
def need():
    C=Core(5,k=.22,red=True);h=hero((-.5,-.3,0),.2);l=luna((.45,-.3,0),-.2);R=light((0,-2.2,4),(0,0,1.4),160,.6,(1,.07,.03));light((-1.4,-2.8,1.9),(0,-.3,1.5),26,.5,(1,.75,.5));w=emp((0,3.2,3.6));box((0,0,0),(3.6,.1,.95),mat('rustw',(.05,.03,.03),.5),w,.03);word('NEED NEW LIGHT',(0,-.07,0),.40,mat('nnl',(1,.05,.03),.4,emit=6),w);c=S3(((.4,-4.6,1.2),(0,1,2.0)),((.1,-3.8,1.3),(0,1,2.0)),25,focus=at(h),f=2.)
    def u(k,t,T): q=.5+.5*sin(T*9);R.data.energy=40+230*q;h.pose((.2,.3),(.2,.1),head=(0,0,.5*sin(t*3)));l.pose((.2,.1),(.2,.3),head=(0,0,-.5*sin(t*3)));h.face('shock',0,1,'open',1.05);l.face('shock',0,1,'open',1.05);c(k,T)
    return u
def shaftset():
    """looking down the golden shaft"""
    air((.03,.012,.010),.03);world((.10,.10,.16),.5,(.006,.006,.012));f=mat('rusti',(.17,.11,.08),.5,.6);[box((dx*2.4,dy*2.4,-12),(4.8 if dy else .4,4.8 if dx else .4,40),mat('stws',(.10,.09,.10),.8),None,0) for dx,dy in((-1,0),(1,0),(0,-1),(0,1))]
    for i in range(12): z=-1.5-2.6*i;[box((dx*2.1,dy*2.1,z),(4.2 if dy else .25,4.2 if dx else .25,.25),GOLD(),None,.02) for dx,dy in((-1,0),(1,0),(0,-1),(0,1))];light((1.7,1.7,z+.6),(0,0,z),26,.1,(1,.12,.06) if i%2 else WARM,'POINT')
def coming():
    shaftset();cg=cage((0,0,-15),lt=230);c=S3(((.4,-1.2,3.2),(0,.1,-8)),((.15,-.8,2.6),(0,.1,-8)),22,f=0);R=light((0,-1,3),(0,0,-6),200,.6,(1,.07,.03));light((0,-1.5,2.5),(0,0,-6),900,1.,(1,.55,.30),'SPOT',.8)
    def u(k,t,T): cg.location.z=-15+10.5*k;R.data.energy=120+120*sin(T*9);c(k,T);shk(.1*sin(T*31))
    return u
def momcage(): U=Under(shaft=False,people=0);cg=cage((0,0,0),lt=80);m=mama((0,-.2,.16));L=light((0,0,0),(0,0,-1),60,.5,(1,.74,.44));L.parent=cg;L.location=(-1.2,-2.6,2.2);L.rotation_euler=(Vector((0,0,1.6))-Vector((-1.2,-2.6,2.2))).to_track_quat('-Z','Y').to_euler();return cg,m
def mominside():
    cg,m=momcage();c=S3(((-.4,-3.7,1.3),(0,0,1.65)),((-.1,-2.8,1.5),(0,0,1.7)),27,focus=at(m))
    def u(k,t,T): z=3+2.2*t;cg.location.z=z;m.r.location.z=z+.16;m.pose((.9,-.35),(.9,-.35),head=(-.08,0,0));m.face('happy',0,m.idle(T),'open');m.look(0,.8);c(k,T);lib.S.camera.location.z+=z;lib.S.camera.data.dof.focus_distance=lerp(3.4,2.5,k)
    return u
def smiling():
    cg,m=momcage();c=S3(((-.15,-1.95,1.6),(0,0,1.70)),((0,-1.35,1.66),(0,0,1.74)),28,focus=at(m))
    def u(k,t,T): z=8+2.2*t;cg.location.z=z;m.r.location.z=z+.16;m.pose((.9,-.35),(.9,-.35),head=(-.05,.05*sin(T*2),0));m.face('joy' if k>.3 else 'happy',0,1,'open');m.tear(T,.8);m.look(0,.7);c(k,T);lib.S.camera.location.z+=z;lib.S.camera.data.dof.focus_distance=lerp(1.65,1.05,k)
    return u
def last_():
    """behind the glass: they shout, nobody can hear them"""
    C=Core(4,k=.25,red=True);h=hero((-.60,0,0),.12);l=luna((.60,.05,0),-.12);R=light((0,1.8,4),(0,0,1.4),160,.6,(1,.07,.03));light((-.8,-2.6,2.0),(0,0,1.5),95,.6,(1,.74,.44));g=mat('gls2',(.05,.05,.06),.04,alpha=.05);box((0,-.62,1.5),(5,.03,4),g,None,0);[box((d*1.35,-.62,1.5),(.14,.16,4),mat('rusti',(.17,.11,.08),.5,.6),None,.02) for d in(-1,1)];box((0,-.62,.55),(3,.16,.14),mat('rusti'),None,.02);c=S3(((0,-2.2,1.5),(0,0,1.5)),((0,-4.4,1.6),(0,0,1.6)),27,focus=at(h),f=1.6)
    def u(k,t,T):
        R.data.energy=60+200*(.5+.5*sin(T*9));a=abs(sin(T*8));h.pose((1.35+.35*a,.10),(1.35+.35*(1-a),.10),head=(-.04,0,0));l.pose((1.35+.35*(1-a),.10),(1.35+.35*a,.10));h.face('cry',.8*a,1,'open',1.05);l.face('cry',.8*(1-a),1,'open',1.05);h.tear(T,1.);l.tear(T,1.);c(ease(k),T)
    return u
def _wrap(f):
    def g():
        w3.FOG[0]=None;u=f();finish(.5);return u
    g.__name__=f.__name__;return g
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
