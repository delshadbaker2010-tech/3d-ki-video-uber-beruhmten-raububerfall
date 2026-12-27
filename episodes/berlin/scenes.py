"""Episode 6: what if a 20 kiloton bomb hit Berlin (scenario). Serious tone: destruction only on a table-top model, no victims on screen."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
Y_=lambda e=1.6:mat('ttl',(1,.80,.35),.4,emit=e);WE=lambda:mat('whe',(1,1,1),.4,emit=1.6);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.10,.95,.35),.4,emit=2.4);STO=lambda:mat('stone',(.62,.55,.42),.85,noise=5);ASH=lambda:mat('ash',(.42,.42,.44),1.)
# ---------------------------------------------------------------- cast
def lena(loc,rz=0,mood='flat',coat=False):
    b=mat('hood',(.82,.42,.04),.85,noise=26);c=Char(loc,rz,'plain',mood,1,suit=b);H=c.head;h=mat('lnh',(.20,.055,.015),.45);hair(H,h,-1);sph((0,.33,.40),(.14,.12,.13),h,H);tube([(0,.40,.40),(0,.52,.22),(0,.44,-.05)],.075,h,H);tor((0,.33,.40),.10,.03,mat('tieb',(.05,.35,.55),.6),H,(pi/2,0,0));tor((0,.03,1.17),.17,.06,b,c.body);[cap((d*.05,-.225,1.08),(d*.055,-.268,.90),.011,WHT(),c.body) for d in(-1,1)];sph((0,-.215,.66),(.17,.07,.08),mat('hood2',(.70,.34,.03),.85),c.body)
    if coat: lathe([(.33,.42),(.34,.60),(.33,.90),(.27,1.10),(.15,1.21)],mat('coat',(.05,.14,.20),.8),c.body,sy=.88)
    return c
def ben(loc,rz=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1.04,suit=mat('bnj',(.035,.16,.17),.8,noise=26));H=c.head;hair(H,mat('bnh',(.012,.009,.008),.4),1);tor((0,-.0,1.19),.13,.05,mat('bnsc',(.60,.10,.06),.85),c.body)
    m=mat('skinc',(.50,.26,.14),.45)
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,x in enumerate(o.data.materials):
                if x and x.name.startswith('skin'): o.data.materials[i]=m
    return c
def doctor(loc,rz=0,mood='flat'): c=person('staff',loc,rz,mood,seed=0);tube([(-.12,-.12,1.17),(-.13,-.25,1.0),(0,-.29,.86),(.13,-.25,1.0),(.12,-.12,1.17)],.016,DST(),c.body);sph((0,-.30,.84),.035,STEEL(),c.body,seg=12);return c
# ---------------------------------------------------------------- landmarks
def gate_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=STO()
    for x in(-1.25,-.75,-.25,.25,.75,1.25): cyl((x,0,.62),.085,1.1,m,e,v=20,r2=.075);box((x,.32,.60),(.13,.42,1.2),m,e,bev=0);box((x,0,.05),(.24,.24,.10),m,e,bev=0)
    box((0,.12,1.28),(3.0,.70,.20),m,e,bev=.01);box((0,.12,1.45),(2.7,.60,.18),m,e,bev=.01);box((0,.12,1.60),(1.6,.52,.14),m,e,bev=.01);g=mat('quad',(.10,.30,.22),.5,.6)
    for x in(-.27,-.09,.09,.27): sph((x,-.02,1.86),(.055,.17,.075),g,e,seg=14);cap((x,-.15,1.90),(x,-.20,2.03),.032,g,e);[cyl((x,y,1.74),.016,.16,g,e,v=8) for y in(-.12,.08)]
    cap((0,.25,1.74),(0,.25,2.05),.05,g,e);sph((0,.25,2.12),.05,g,e,seg=12);cyl((0,.22,2.20),.012,.5,g,e,v=8);return e
def tower_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;c=mat('twc',(.62,.62,.60),.7);lathe([(.34,0),(.20,.35),(.13,1.2),(.09,3.4),(.085,3.5)],c,e,24);sph((0,0,3.72),(.34,.34,.32),mat('twb',(.55,.60,.66),.2,.8),e);tor((0,0,3.72),.345,.018,DST(),e);cyl((0,0,4.25),.05,.5,c,e,v=14)
    for i in range(5): cyl((0,0,4.6+.22*i),.032-.004*i,.22,[RED(),WHT()][i%2],e,v=12)
    return e
def reich(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=STO();w=mat('rwin',(.06,.08,.11),.2);box((0,.6,.62),(4.0,1.7,1.24),m,e,bev=.02);box((0,-.28,.10),(1.5,.55,.20),m,e,bev=0);[cyl((-.60+.24*i,-.40,.72),.06,1.05,m,e,v=16) for i in range(6)];box((0,-.36,1.30),(1.5,.30,.14),m,e,bev=0)
    me=bpy.data.meshes.new('ped');me.from_pydata([(-.78,-.52,1.37),(.78,-.52,1.37),(0,-.52,1.72),(-.78,-.2,1.37),(.78,-.2,1.37),(0,-.2,1.72)],[],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2)]);me.materials.append(m);o=bpy.data.objects.new('ped',me);lib.S.collection.objects.link(o);o.parent=e
    for x in(-1,1):
        for y in(-.10,1.30): box((x*1.82,y,.95),(.50,.50,1.9),m,e,bev=.02)
        for i in range(4): [box((x*(.95+.20*i),-.262,z),(.10,.02,.30),w,e,bev=0) for z in(.40,.88)]
        cyl((x*1.82,-.10,2.3),.012,.9,STEEL(),e,v=8);[box((x*1.82+.17,-.10,2.66-.075*j),(.32,.01,.075),mat('fl_%d'%j,[(.01,.01,.01),(.75,.02,.02),(1,.62,.02)][j],.7),e,bev=0) for j in range(3)]
    d=lathe([(.52,0),(.52,.16),(.46,.40),(.30,.60),(.06,.70)],mat('dome',(.55,.80,.95),.08,.35,emit=.25),e,24);d.location=(0,.6,1.24);[tor((0,.6,1.24+z),r+.006,.012,STEEL(),e) for r,z in((.52,.14),(.465,.38),(.31,.59))];return e
def boxes(L,m,p=None):
    """many plain blocks in one mesh: (x,y,z0,w,d,h)"""
    V=[];F=[]
    for x,y,z,w,d,h in L:
        n=len(V);V+=[(x+a*w/2,y+b*d/2,z+c*h) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];F+=[tuple(n+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    me=bpy.data.meshes.new('bl');me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new('bl',me);lib.S.collection.objects.link(o);o.parent=p;return o
def model_city(p=None,R=2.2,seed=4,sep=False):
    """table-top Berlin: parliament in the middle, gate, TV tower, river, a park; sep=True returns single blocks"""
    e=emp((0,0,0),p);cyl((0,0,-.06),R+.12,.12,WOOD(),e,v=72,bev=.02);cyl((0,0,.003),R,.01,mat('plate',(.42,.42,.40),.85),e,v=72);r=random.Random(seed);C_=[mat('mb%d'%i,c,.8) for i,c in enumerate(((.74,.60,.40),(.66,.28,.16),(.30,.42,.50)))];G_=[[],[],[]];N=[]
    n=int(R/.19)
    for i in range(-n,n+1):
        for j in range(-n,n+1):
            x,y=i*.19,j*.19;d=math.hypot(x,y);rv=.30+.12*sin(x*2.4)
            if d>R-.10 or d<.33 or abs(y-rv)<.13 or(-1.25<x<-.34 and abs(y+.10)<.24) or math.hypot(x-.95,y+.05)<.13: continue
            h=r.uniform(.07,.17)*(1.6 if r.random()<.10 else 1);b=(x+r.uniform(-.01,.01),y,.0,.135,.135,h);k=r.randrange(3)
            if sep: N.append((box((b[0],b[1],h/2),(.135,.135,h),C_[k],e,bev=0),b[0],b[1],h,d,r.random()))
            else: G_[k].append(b)
    if not sep: [boxes(g,m,e) for g,m in zip(G_,C_)]
    tube([(x*.1*R/2,.30+.12*sin(x*.1*R/2*2.4),.012) for x in range(-19,20)],.055,mat('riv',(.06,.22,.34),.1),e).scale=(1,1,.25);box((-.80,-.10,.01),(.90,.42,.012),mat('park',(.10,.26,.07),.95),e,bev=0);[sph((-1.2+r.random()*.82,-.28+r.random()*.36,.05),.045,mat('ptr',(.05,.17,.04),.9),e,seg=10) for _ in range(34)]
    a=reich(e,.125);a.location=(0,-.02,.01);g=gate_(e,.09);g.location=(-.02,-.42,.01);t=tower_(e,.17);t.location=(.95,-.05,.01);return e,N
def disc(r,m,z=.02,w=None):
    """flat glowing ring (unit radius r, animate with scale)"""
    n=72;w=w or .03;V=[(q*cos(2*pi*i/n),q*sin(2*pi*i/n),0) for q in(r-w,r) for i in range(n)];me=bpy.data.meshes.new('ds');me.from_pydata(V,[],[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);me.materials.append(m);o=bpy.data.objects.new('ds',me);lib.S.collection.objects.link(o);o.location=(0,0,z);o.visible_shadow=False;return o
def lab_():
    W_((.020,.024,.036),.5);box((0,4.4,2),(14,.1,8),mat('lbw',(.055,.07,.10),.9));light((-2.6,-2.6,4.2),(0,0,0),260,.5,(1,.86,.70));light((2.8,1.2,3.2),(0,0,0),150,.5,(.45,.60,1))
def skyday(c=(.42,.58,.80)): W_(c,1.,(.85,.90,.95));clouds(34,11,6,(.95,.95,.97))
def facade(x,y,w,h,col,k,lit=0,rot=0):
    e=emp((x,y,0),None,(0,0,rot));m=mat('fc%d'%k,col,.85);box((0,0,h/2),(w,1.4,h),m,e,bev=0);g=mat('fwin%d'%lit,(1,.75,.40) if lit else (.10,.15,.20),.15,emit=2. if lit else 0);boxes([((i-(int(w/.62)-1)/2)*.62,-.71,.55+j*.85,.32,.03,.5) for i in range(int(w/.62)) for j in range(int(h/.85))],g,e);box((0,-.02,h+.04),(w+.08,1.46,.10),mat('sims',(.55,.52,.48),.8),e,bev=0);return e
def street(day=True):
    if day: skyday()
    box((0,8,-.05),(40,40,.1),mat('asph',(.10,.10,.105),.85,noise=12));[box((d*2.1,8,.02),(1.3,40,.10),mat('pav',(.36,.35,.34),.9),None,bev=0) for d in(-1,1)];[box((0,i*1.6-3,.006),(.10,.7,.01),WHT(),None,bev=0) for i in range(12)];cc=((.72,.55,.35),(.55,.62,.58),(.70,.40,.30),(.66,.64,.58))
    for d in(-1,1): [facade(d*3.5,2.6+i*3.1,3.,4.2+.8*((i*3+d)%3),cc[(i+d)%4],(i+d)%4,rot=-d*pi/2) for i in range(5)]
    t=tower_(None,2.3);t.location=(.2,30,0)
def room(day=True):
    """living room, big window in the back wall"""
    W_((.42,.58,.80) if day else (.02,.03,.06),1. if day else .5,(.85,.90,.95) if day else (.05,.05,.08));w=mat('rmw',(.60,.66,.62),.85);[box((d*2.1,2.2,3.4),(2.2,.12,7.0),w,None,bev=0) for d in(-1,1)];box((0,2.2,.40),(2.0,.12,.90),w,None,bev=0);box((0,2.2,4.7),(2.0,.12,4.46),w,None,bev=0);f=WHT();[box((x,2.16,1.66),(.07,.10,1.66),f,None,bev=.01) for x in(-1.0,0,1.0)];[box((0,2.16,z),(2.07,.10,.07),f,None,bev=.01) for z in(.86,2.46)];box((0,2.05,.82),(2.3,.34,.05),f,None,bev=.01);box((0,0,-.05),(7,6,.1),mat('parq',(.34,.18,.08),.45,noise=3),None,bev=0);box((0,.3,.006),(2.6,1.8,.015),mat('rug',(.10,.24,.34),.95,noise=20),None,bev=0)
    for d in(-1,1): tube([(d*1.18,2.08,2.62),(d*1.22,2.06,1.6),(d*1.16,2.08,.3)],.13,mat('curt',(.70,.32,.10),.9))
    r=random.Random(3);L=[(x*.95,14+r.random()*4,-4,.85,1,4.2+r.uniform(.2,1.7)) for x in range(-8,9)];boxes(L,mat('fars',(.34,.40,.48),.9));t=tower_(None,1.25);t.location=(1.1,16,-1.2)
def cellar():
    W_((.02,.018,.022),.5);b=mat('brk',(.30,.10,.055),.9,noise=7);box((0,2.0,3.),(6,.1,6.2),b,None,bev=0);jo=mat('joint',(.17,.12,.10),1);boxes([(0,1.945,.18+i*.24,6,.012,.018) for i in range(24)]+[(-2.9+.5*j+.25*(i%2),1.945,.18+i*.24,  .018,.012,.24) for i in range(24) for j in range(12)],jo);floor((.16,.15,.15),.8);[box((1.45,1.70,z),(1.3,.44,.05),WOOD()) for z in(.55,1.15,1.75)];[box((x,1.7,1.0),(.05,.42,2.),WOOD()) for x in(.82,2.08)]
    for i in range(6): cyl((.95+.21*i,1.62,.69 if i%2 else .67),.075,.21,mat('can%d'%(i%3),[(.65,.08,.05),(.08,.35,.20),(.80,.55,.08)][i%3],.35,.4),None,v=22,bev=.01)
    for i in range(5): cyl((.98+.25*i,1.62,1.34),.08,.30,mat('btl',(.35,.65,.90),.08,.1,emit=.12),None,v=20,bev=.02);cyl((.98+.25*i,1.62,1.52),.03,.06,WHT(),None,v=12)
    box((1.15,1.62,1.92),(.46,.20,.28),mat('rad',(.50,.09,.05),.5),None,bev=.03);cyl((1.02,1.51,1.92),.085,.02,DST(),None,(pi/2,0,0));tube([(1.33,1.62,2.05),(1.45,1.62,2.55)],.010,STEEL());box((1.27,1.515,1.96),(.14,.01,.05),Y_(2),None,bev=0)
    tube([(0,.6,3.),(0,.6,2.52)],.012,BLK());sph((0,.6,2.42),.09,mat('bulb',(1,.75,.40),.3,emit=9));light((0,.5,2.32),(0,.3,0),70,.12,WARM,'POINT')
def digits(n=1,loc=(0,0,0),size=.5,m=None):
    """text object whose content is changed per frame"""
    return text('0',loc,size,m or Y_(2.),ext=.02)
def umbrella(m,p):
    n=8;P=[(.64,0,.62),(.52,.17,.52),(.30,.31,.30),(.03,.38,.03)];V=[(P[j][0]*cos(a),P[j][0]*sin(a),P[j][1]+(.035 if i%2 and j==0 else 0)) for j in range(4) for i in range(2*n) for a in[i*pi/n]];me=bpy.data.meshes.new('um');me.from_pydata(V,[],[(j*2*n+i,j*2*n+(i+1)%(2*n),(j+1)*2*n+(i+1)%(2*n),(j+1)*2*n+i) for j in range(3) for i in range(2*n)]);me.materials.append(m);o=bpy.data.objects.new('um',me);lib.S.collection.objects.link(o);o.parent=p;[tube([(.62*cos(a),.62*sin(a),.02),(.30*cos(a),.30*sin(a),.28),(0,0,.36)],.008,STEEL(),p) for a in[i*pi/4 for i in range(8)]]
def cross(loc,k=1.,ok=False):
    e=emp(loc);e.scale=(k,)*3;m=GG() if ok else RG()
    if ok: cap((-.30,0,.0),(-.08,0,-.26),.07,m,e);cap((-.08,0,-.26),(.38,0,.34),.07,m,e)
    else: cap((-.34,0,-.34),(.34,0,.34),.075,m,e);cap((-.34,0,.34),(.34,0,-.34),.075,m,e)
    for o in e.children: o.visible_shadow=False
    return e
def snow(n,cx,cy,w,d,h,m,r0=.012,seed=2):
    r=random.Random(seed);P=[(sph((0,0,-60),r.uniform(.6,1.5)*r0,m,seg=8),cx+r.uniform(-w/2,w/2),cy+r.uniform(-d/2,d/2),r.random()*h,r.random()*6) for _ in range(n)]
    def u(t,v=.7):
        for o,x,y,z,f in P: o.location=(x+.14*sin(t*1.6+f),y+.08*sin(t*1.2+f*2),h-(z+t*v)%h)
    return u
# ================================================================ HOOK
def a_hook():
    """the shadow of a bomb races over the model city"""
    lab_();e,_=model_city();b=emp();m=mat('bmb',(.10,.11,.12),.35,.6);lathe([(.02,-.42),(.10,-.38),(.16,-.22),(.16,.20),(.09,.40)],m,b,28);[box((.13*cos(a),.13*sin(a),.36),(.16,.015,.18),m,b,bev=0,rot=(0,0,a)) for a in(.78,2.36,3.93,5.5)];tor((0,0,-.16),.158,.010,RG(),b);R1=[disc(.30+.22*i,RG(),.17+.002*i,.02) for i in range(3)];K=light((0,-1.2,2.4),(0,0,0),60,.2,(1,.15,.06))
    def u(p,t): b.location=(.05,-.05,3.0-2.15*ease(t/1.0)-.12*t);b.rotation_euler=(.10*sin(t*7),.08*sin(t*6),t*2);K.data.energy=150*(.5+.5*sin(t*14));[setattr(o,'scale',(1.4-.9*((t*1.4+i/3)%1),)*2+(1,)) for i,o in enumerate(R1)];camh(mix((.5,-2.9,1.5),(.15,-2.2,.85),ease(p)),mix((0,0,1.0),(0,0,.55),ease(p)),24,t,.03)
    return u
def a_earth():
    """one long dive: planet, Europe, Germany, Berlin"""
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(150)];e,tl,C=geo.earth_globe(12.2,51.9);P=geo.ll(13.40,52.52,12.2,1.004);q=emp(P,tl);q.rotation_euler=Vector(P).to_track_quat('Z','Y').to_euler();R_=[tor((0,0,.001),.010,.0007,mat('prg',(1,1,1),.4,emit=4),q) for _ in range(3)];pin=emp((0,0,0),q);cyl((0,0,.010),.0004,.020,WE(),pin,r2=.0035,v=16);sph((0,0,.022),.0052,RG(),pin,seg=20);T=text('BERLIN',(0,-.004,.0),.022,WE(),ext=.0006);G_=text('GERMANY',(0,-1.02,-.058),.020,WE(),ext=.0004);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t):
        k=ease(t/1.75)**.85;d=5.2*(.262/5.2)**k;e.rotation_euler=(0,0,-1.1*(1-ease(t/1.3)));C.scale=(1+.25*k,)*3;hid(C,k>.72);w=bpy.context;w.view_layer.update();b=q.matrix_world.translation;T.location=(b.x,b.y-.012,b.z+.040);a=ease((t-1.80)*7);T.scale=(a or .001,)*3;pin.scale=(ease((t-1.62)*7) or .001,)*3;G_.scale=(ease((t-1.35)*6) or .001,)*3
        for i,o in enumerate(R_): g=((t*1.3+i/3)%1);o.scale=(.4+1.9*g,)*2+(1,);hid(o,t<1.65)
        o=lib.S.camera;camh((.10*(1-k),-1-d,.25*(1-k)),(0,-1 if k>.3 else -k/.3,0),25,t,.010*d);lib.S.camera.data.clip_start=.01
    return u
def e_map():
    """Berlin outline, true to scale: 2 km and 5 km around parliament"""
    lab_();K=.064;box((0,0,-.16),(5,5,.06),mat('mapt',(.10,.13,.17),.8),None,bev=.02);geo.region('Berlin',K,13.376,52.5186,mat('bmap',(.62,.60,.54),.8),.10);a=disc(2*K,RG(),.012,.012);b=disc(5*K,mat('or5',(1,.62,.10),.4,emit=2.6),.012,.012);sph((0,0,.02),.022,RG());e=emp((5*K*.80,-5*K*.60,0));cyl((0,0,.055),.004,.11,WE(),e,r2=.022,v=16);sph((0,0,.125),.036,GG(),e);T=text('YOU',(5*K*.80+.02,-5*K*.60,.18),.10,GG(),ext=.004);L=text('5 KM',(0,5*K+.03,.05),.12,WE(),ext=.004);N=text('BERLIN',(0,.66,.05),.13,WE(),ext=.005)
    for o in(T,L,N): o.rotation_euler=(.75,0,0)
    def u(p,t): [setattr(o,'scale',(ease((t-x)*7) or .001,)*2+(1,)) for o,x in((a,0),(b,.12))];e.scale=(ease((t-.02)*7) or .001,)*3;[setattr(o,'scale',(ease((t-x)*7) or .001,)*3) for o,x in((T,.08),(L,.18))];camh(mix((.30,-1.9,2.2),(.10,-.98,1.30),ease(p)),(.07,.03,0),25,t,.006)
    return u
def a_berlin():
    W_((.20,.09,.07),.9,(.75,.32,.16));box((0,8,-.05),(60,60,.1),mat('plz',(.24,.20,.18),.7,noise=6));g=gate_(None,1.9);g.location=(0,5,0);t=tower_(None,2.);t.location=(4.3,19,0);r=random.Random(4);boxes([(x*2.,15+r.random()*3,0,1.9,2,r.uniform(2.2,4.)) for x in range(-7,8)],mat('sil',(.12,.07,.075),.9));light((-5,-3,5),(0,5,1.5),900,.5,(1,.55,.30));K=light((4,0,4),(0,5,2),400,.4,(1,.10,.04));T=text('BERLIN?',(0,3.4,4.75),1.0,Y_(2),ext=.05)
    def u(p,t): K.data.energy=700*(.5+.5*sin(t*12));k=ease((t-.42)*7);T.scale=(max(.001,k),)*3;camh(mix((1.3,-5.0,.7),(-.2,-4.2,1.2),ease(p)),(0,5,2.65),25,t,.03)
    return u
def b_study():
    lab_();e,_=model_city();e.location=(0,0,.86);cyl((0,0,.36),.5,.9,DST(),v=40);c=doctor((-.2,2.75,0),0,'flat');c.root.scale=(1.05,)*3
    def u(p,t): c.pose(la=(.9,.35),ra=(1.1+.3*sin(t*4),.30),le=.5,re=.5,head=(.18,0,.1*sin(t*3)),look=(0,-.6),lean=.10);c.live(t);c.talk(t);camh(mix((.9,-3.3,2.5),(-.3,-2.9,2.2),ease(p)),(0,.8,1.18),25,t,.012)
    return u
def b_paper():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,4,.1),WOOD());e=emp((0,0,.02),None,(0,0,-.05));box((0,0,0),(1.5,2.0,.015),mat('pap2',(.85,.85,.82),.8),e,bev=0);T=lambda s,y,z,m=None:text(s,(0,y,.012),z,m or BLK(),e,(0,0,0),.002);T('STUDY, 2020',.72,.17);T('20 KT ON BERLIN',.50,.11);[box((-.05+.04*(i%3),.02-.12*i,.010),(1.1-.16*(i%3),.030,.004),mat('lin',(.25,.24,.22),.9),e,bev=0) for i in range(6)];[tor((0,.27,.012),r,.008,mat('stmp',(.70,.02,.015),.6),e).scale.__setitem__(2,.2) for r in(.05,.10,.15)];g=emp((.3,-.3,.22),None,(.5,0,-.7));tor((0,0,0),.24,.03,G(),g);cyl((0,-.45,0),.03,.45,WOOD(),g,(pi/2,0,0));light((-1.4,-1.2,2.2),(0,0,0),75,.2,WARM);light((1.4,.8,1.8),(0,0,0),30,.3,COOL)
    def u(p,t): g.location=mix((.45,-.45,.22),(-.05,.28,.22),ease(p));camh(mix((.2,-1.4,2.3),(-.05,-.95,2.2),ease(p)),(0,.05,0),25,t,.008)
    return u
def bars():
    W_((.012,.014,.024),.5);floor((.035,.04,.06),.3);box((0,4,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));O=[]
    for x,h,s,c in((-.95,.24,'20 KT',(1,.80,.35)),(.05,1.2,'100 KT',(1,.45,.10)),(1.10,5.46,'455 KT',(1,.12,.04))): cyl((x,.6,h/2),.36,h,mat('br'+s[:3],c,.4,emit=.9),v=44,bev=.03);O.append(text(s,(x,.10,h+.22),.235,WE(),ext=.006))
    light((-2.5,-3,4),(0,.5,1),200,.4,(1,.9,.8));light((3,-2,2.5),(0,.5,1.5),130,.4,(1,.35,.15));return O
def b_size():
    bars()
    def u(p,t): q=ease((t-1.25)/1.3);camh(mix((-.85,-2.3,.75),(.05,-5.9,2.0),q),mix((-.95,.6,.36),(.08,.6,2.35),q),mix(29,24,q),t,.008)
    return u
def l_small():
    bars()
    def u(p,t): q=ease((t-.30)/1.4);camh(mix((-.6,-2.6,.55),(.7,-4.6,1.0),q),mix((-.95,.6,.40),(.75,.6,3.6),q),25,t,.012)
    return u
# ================================================================ THE FIRST MINUTE
def c_parl():
    skyday();box((0,6,-.05),(60,60,.1),mat('grs2',(.16,.30,.09),.95,noise=9));box((0,-1,.0),(3.2,16,.02),mat('pav2',(.55,.53,.50),.9),None,bev=0);r=reich(None,1.45);r.location=(0,7,0);light((6,-6,9),(0,6,1),3000,.4,(1,.93,.80));A=[person('crowd',(-1.0,.9,0),2.6,'flat',.62,seed=3),lena((.95,1.4,0),3.4),ben((1.45,1.7,0),3.0)];A[1].root.scale=(.62,)*3;A[2].root.scale=(.62,)*3;P=[(sph((0,0,-9),.05,mat('dove',(.92,.92,.95),.7),seg=10),i) for i in range(6)]
    def u(p,t):
        for i,c in enumerate(A): c.walk(t,1.2,.30,la=(.2*sin(t*7+i),.15),ra=(-.2*sin(t*7+i),.15));c.root.location.y=(.9,1.4,1.7)[i]+.35*t
        for o,i in P: o.location=(-2.4+.5*i+.9*t,5.,3.9+.25*sin(t*9+i*2)+.10*i)
        camh(mix((.7,-3.4,.75),(-.1,-2.7,1.0),ease(p)),(0,6,1.75),25,t,.015)
    return u
def c_flash():
    """people turn away, everything drowns in light"""
    street();A=[lena((-.55,.6,0),.35,'open'),ben((.55,.9,0),-.35,'open')];K=light((0,-3.4,3.2),(0,1,1),0,1.2,(1,.97,.90));w=lib.S.world.node_tree.nodes;bg=[n for n in w if n.type=='BACKGROUND'][0]
    def u(p,t):
        f=math.exp(-max(0,t-.32)*1.5) if t>.32 else 0;bg.inputs[1].default_value=1+16*f;K.data.energy=5200*f;a=ease((t-.42)/.2)
        for i,c in enumerate(A): s=(1,-1)[i];c.pose(la=(1.2+1.0*a,-.25*a+.1),ra=(1.2+1.0*a,-.25*a+.1) if a else (.2,.15),le=1.5*a+.1,re=1.5*a+.1,head=(.25*a,0,.35*a*s),lid=.95*a,brow=.3,lean=.10*a);c.idle(1.);c.mouth('flat' if t<.35 else 'sad')
        camh(mix((.1,-3.4,1.5),(0,-2.9,1.5),ease(p)),(0,.7,1.42),25,t,.02+.02*f)
    return u
def fireball(k):
    m=mat('fbl',(1,.62,.22),.6,emit=9);m2=mat('fbl2',(1,.25,.04),.6,emit=3.5);e=emp((0,-.02,.0));sph((0,0,0),.15,m,e);r=random.Random(3);[sph((.12*cos(a)*cos(b),.12*sin(a)*cos(b),.12*sin(b)),r.uniform(.045,.075),m2,e,seg=14) for a,b in[(r.random()*6.3,r.uniform(0,1.4)) for _ in range(18)]];return e
def c_fire():
    lab_();dim(.6,.45);e,_=model_city();f=fireball(1);K=light((0,-.3,.8),(0,0,0),0,.15,(1,.60,.25),'POINT');R_=disc(.215,RG(),.17,.022);T=text('260 M',(0,.75,.60),.27,WE(),ext=.012);T.rotation_euler=(1.2,0,0)
    def u(p,t): a=ease((t-.05)/.25);f.scale=(a*(1+.03*sin(t*30)) or .001,)*3;K.data.energy=55*a+160*math.exp(-t*5);k=ease((t-.32)/.3);R_.scale=(k or .001,)*2+(1,);T.scale=(ease((t-.36)*7) or .001,)*3;camh(mix((.35,-1.5,1.05),(-.05,-1.15,.95),ease(p)),(0,.10,.22),25,t,.008+.05*math.exp(-t*4))
    return u
def c_heat():
    lab_();dim(.6,.6);e,_=model_city();f=fireball(1);K=light((0,-.3,1.1),(0,0,0),70,.2,(1,.42,.12),'POINT');m=mat('orng',(1,.42,.05),.4,emit=2.6);R_=[disc(1.45,m,.24,.035)]+[disc(1.45,m,.225,.012) for _ in range(3)];T=text('2 KM',(0,1.75,.62),.48,WE(),ext=.012);T.rotation_euler=(1.0,0,0)
    def u(p,t): k=ease((t-.45)/.9);R_[0].scale=(max(.001,k),)*2+(1,);[setattr(o,'scale',(max(.001,k*((t*.6+i/3)%1)),)*2+(1,)) for i,o in enumerate(R_[1:])];T.scale=(ease((t-.95)*6) or .001,)*3;K.data.energy=70+14*sin(t*19);f.scale=(1+.03*sin(t*25),)*3;camh(mix((.3,-2.4,1.9),(-.1,-3.1,2.9),ease(p)),(0,-.12,.05),25,t,.008)
    return u
def c_blast():
    lab_();dim(.6,.7);e,N=model_city(None,1.75,4,True);f=fireball(1);K=light((0,-.3,1.),(0,0,0),70,.2,(1,.45,.15),'POINT');W=[disc(1.,mat('shk',(.95,.93,.88),.6,emit=1.6),.12+.05*i,.05) for i in range(3)]
    def u(p,t):
        k=1.9*ease(t/1.2)
        for o,x,y,h,d,q in N:
            a=max(0,k-d)
            if d<1.25 and a>0: g=min(1,a*3);v=(1.25-d)*.35*g;o.location=(x+x/d*v,y+y/d*v,h/2*(1-.45*g)+.06*sin(pi*g)*q);o.rotation_euler=(g*(q-.5)*1.4,g*(.5-q)*1.2,q*g)
        [setattr(o,'scale',(max(.001,k-.03*i),)*2+(1,)) for i,o in enumerate(W)];camh(mix((.6,-2.3,1.3),(.2,-2.2,1.5),p),(0,-.05,.05),25,t,.05*(1-p)+.02)
    return u
def c_window():
    room();r=random.Random(5);m=mat('shard',(.70,.88,1),.05,.2,emit=.25);S_=[]
    for i in range(60):
        me=bpy.data.meshes.new('s');a=r.random()*6;q=r.uniform(.05,.14);me.from_pydata([(q*cos(a+j*2.1)*r.uniform(.6,1.2),0,q*sin(a+j*2.1)) for j in range(3)],[],[(0,1,2)]);me.materials.append(m);o=bpy.data.objects.new('s',me);lib.S.collection.objects.link(o);S_.append((o,r.uniform(-.95,.95),r.uniform(.95,2.4),r.uniform(.6,1.4),r.uniform(-7,7)))
    light((0,5,3),(0,0,1),900,.6,(1,.85,.65));light((-1.5,-2,2.6),(0,1.5,1.2),90,.4,WARM)
    def u(p,t):
        for o,x,z,v,w in S_: o.location=(x*(1+1.2*t*v),2.1-7*t*v,z+.6*t-4.9*t*t*.5);o.rotation_euler=(w*t,w*t*.7,w*t*.4)
        camh((.15,-2.6,1.4),(0,2,1.6),23,t,.12*math.exp(-t*3))
    return u
def crash(kind):
    def f():
        W_((.30,.20,.16),.8,(.60,.45,.36));box((0,6,-.05),(40,40,.1),mat('asph',(.10,.10,.105),.85,noise=12));r=random.Random(7);B=[];c=mat('wl0',(.62,.42,.28),.85) if kind=='wall' else mat('wl1',(.55,.54,.52),.85);nx,nz,s,y=((9,8,.42,2.) if kind=='wall' else (6,9,.62,4.2))
        for i in range(nx):
            for j in range(nz):
                hole=kind!='wall' and i%2 and j%2;o=box((0,0,0),(s*.985,s*(.5 if kind=='wall' else 1.6),s*.985),mat('fwin0',(.10,.15,.20),.15) if hole else c,None,bev=.01);B.append((o,(i-(nx-1)/2)*s,s/2+j*s,r.uniform(.6,1.3),r.uniform(-3,3),j))
        dm=mat('dst',(.46,.40,.35),1);D=[(sph((0,0,-60),1,dm,seg=12),r.uniform(-1.8,1.8),r.uniform(.4,1.),r.random()) for _ in range(20)];light((-3,-5,6),(0,3,1.5),900,.5,(1,.75,.5));light((3,-3,2),(0,3,1.5),260,.5,(1,.45,.2))
        def u(p,t):
            a=max(0,t-(.02 if kind=='wall' else .12))
            for o,x,z,v,w,j in B: q=max(0,a-.02*(nz-j)*(kind!='wall'));o.location=(x+(x*.6*q*v),y-(2.6*q*v if kind=='wall' else .8*q*v),max(s*.3,z-4.9*q*q*(1 if kind!='wall' else .6)));o.rotation_euler=(w*q*.6,w*q*.4,w*q*.2)
            for i,(o,x,v,f_) in enumerate(D): k=min(1,a*1.3*v);o.location=(x*(1+k),y-.4-1.2*k,.2+.6*k*f_);o.scale=(.1+.55*k,)*3 if a>0 else (.001,)*3
            camh((.4,-4.0,1.2),(0,y,1.6 if kind=='wall' else 2.4),24,t,.10*math.exp(-a*2))
        return u
    return f
c_wall=crash('wall');c_wall.__name__='c_wall'
c_build=crash('house');c_build.__name__='c_build'
def d_num():
    """quiet: the lights of the city go out"""
    W_((.012,.016,.035),.8,(.04,.05,.09));r=random.Random(8);m=mat('nb',(.030,.036,.055),.9);L=[];B=[]
    for row,(y,n,sx) in enumerate(((9,9,1.0),(12,12,1.05))):
        for i in range(n): h=r.uniform(1.5,3.6)+row*.9;x=(i-(n-1)/2)*sx;B.append((x,y,0,sx*.94,.8,h));L+=[(x+dx,y-.42,z*.42+.35,r.random()) for dx in(-.27,0,.27) for z in range(int(h/.42)-1) if r.random()<.62]
    boxes(B,m);t=tower_(None,1.4);t.location=(1.7,15,0);G_=[[] for _ in range(14)];[G_[min(13,int(q*14))].append((x,y,z,.13,.02,.19)) for x,y,z,q in L];O=[boxes(g,mat('lw%d'%i,(1,.72,.36),.4,emit=2.8)) for i,g in enumerate(G_)];box((0,5,-.05),(40,20,.1),mat('wetn',(.02,.025,.04),.12));T=text('145,000',(0,6,4.9),1.02,WE(),ext=.02);T2=text('PEOPLE',(0,6,4.12),.42,WE(),ext=.01);light((-4,-2,6),(0,9,2),500,.6,MOON)
    def u(p,t): n=14*ease((t-.75)/3.4);[setattr(o,'hide_render',i<n) for i,o in enumerate(O)];h=t<.92;T.hide_render=T2.hide_render=h;camh(mix((.3,-3.6,1.9),(0,-2.8,2.1),p),(0,8,3.05),24,t,.004)
    return u
# ================================================================ YOU, 5 KM AWAY
def e_you():
    room();c=lena((-.15,.95,0),pi+.25,'flat');cup=emp((0,-.07,-.33),c.elb[1]);cyl((0,0,0),.07,.14,RED(),cup,v=24);light((-1.6,-2,2.6),(0,.9,1.2),110,.4,WARM);light((0,4,3),(0,.6,1.3),260,.6,(1,.95,.88));T=text('5 KM AWAY',(0,2.0,2.72),.27,Y_(1.),ext=.008)
    def u(p,t): k=ease((t-1.0)/.4);c.pose(ra=(1.3,-.05),la=(.15,.12),re=1.15,head=(0,0,.15*sin(t*1.6)),look=(0,0));c.live(t);T.scale=(ease((t-1.05)*6) or .001,)*3;camh(mix((.95,-2.6,1.5),(.35,-2.2,1.55),ease(p)),(0,1.4,1.62),24,t,.012)
    return u
def e_see():
    room();c=lena((0,.6,0),.12,'flat');K=light((-.7,-2.2,2.0),(0,.6,1.55),0,.8,(1,.97,.90));light((1.2,-1.6,2.2),(0,.6,1.5),45,.3,WARM)
    def u(p,t): f=math.exp(-max(0,t-.15)*1.7)*(t>.15);K.data.energy=1700*f;a=ease((t-.15)/.1);c.pose(head=(0,0,-.2+.15*a),look=(-.7*a,.2*a),brow=.35*a,browz=.06*a,la=(.2,.15),ra=(.2,.15),lid=.35*f*(t<.35));c.mouth('open' if a>.5 else 'flat');c.idle(1.);c.wide(1.+.28*a);camh(mix((-.2,-1.9,1.58),(-.05,-1.4,1.6),ease(p)),(0,.5,1.58),28,t,.012)
    return u
def e_run():
    """three doors: RUN, DRIVE, HIDE"""
    W_((.03,.035,.06),.6);floor((.05,.06,.09),.25);box((0,4,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));c=lena((0,.2,0),0,'flat');D=[]
    for i,(x,s,col) in enumerate(((-1.18,'RUN?',(.75,.16,.06)),(0,'DRIVE?',(.80,.50,.05)),(1.18,'HIDE?',(.06,.42,.34)))): e=emp((x,1.5,0));m=mat('dr%d'%i,col,.5);box((0,0,1.15),(.96,.10,2.3),m,e,bev=.03);box((0,-.06,1.55),(.70,.03,.95),mat('drp%d'%i,tuple(q*.7 for q in col),.5),e,bev=.02);sph((.36,-.12,1.05),.05,G(),e,seg=14);text(s,(0,-.03,2.62),.265,Y_(2),e,ext=.012);D.append(e)
    light((-2,-3,3.6),(0,.8,1.4),260,.4,(1,.9,.8));light((2.4,-2.2,2.4),(0,.8,1.4),110,.4,COOL)
    def u(p,t):
        for i,(e,x) in enumerate(zip(D,(.0,.24,.62))): e.scale=(ease((t-x)*8) or .001,)*3
        k=-.55*(t>.05)+.55*ease((t-.24)*7)+.55*ease((t-.60)*7)-.55*ease((t-1.1)*6);s=ease((t-1.1)*6);c.pose(head=(0,.08*s,k),look=(k*1.2,.2),browz=.05,brow=.3,la=(.3+.3*s,.2+.55*s),ra=(.3+.3*s,.2+.55*s),le=.5+1.3*s,re=.5+1.3*s);c.live(t);c.wide(1.12);c.mouth('sad' if s>.5 else 'flat');camh(mix((0,-3.9,1.5),(0,-3.45,1.55),ease(p)),(0,.9,1.55),24,t,.010)
    return u
def f_win():
    room();c=lena((0,1.35,0),pi,'open');light((-1.6,-2,2.6),(0,.9,1.2),130,.4,WARM);K=light((0,4,3),(0,.6,1.3),900,.6,(1,.75,.5));X=cross((0,.2,1.62),1.5)
    def u(p,t): a=ease((t-.62)/.35);c.root.location=(-.35*a,1.35-1.5*a,0);c.root.rotation_euler.z=pi-(pi-.2)*a;c.pose(la=(1.6*(1-a)+.6,.2),ra=(1.6*(1-a)+.6,.2),le=.5,re=.5,brow=.35,browz=.05,lean=-.10*sin(pi*a));c.walk(t,2.6,.35*a*(1-a)*3,la=(1.4,.2),ra=(1.4,.2)) if 0<a<1 else None;c.idle(1.);c.wide(1.25);c.mouth('open');X.location=(0,1.7,1.65);X.scale=(1.75*(ease((t-1.12)*8) or .001),)*3;camh(mix((.6,-3.0,1.4),(.15,-2.7,1.5),ease(p)),(0,1.0,1.55),24,t,.02)
    return u
def trip(wave):
    """top-down race between light and blast, model city left, home right"""
    def f():
        lab_();e,_=model_city(None,1.0);e.location=(0,1.55,0);h=emp((0,-1.55,0));cyl((0,0,-.05),.42,.10,WOOD(),h,v=40);box((0,0,.17),(.36,.30,.34),mat('hh',(.72,.55,.35),.8),h);cyl((0,0,.44),.33,.24,mat('hr',(.45,.09,.05),.7),h,(0,0,pi/4),v=4,r2=.02);box((0,-.155,.18),(.12,.01,.12),Y_(2),h,bev=0);f_=fireball(1);f_.location=(0,1.53,0);f_.scale=(.7,)*3;box((0,0,-.02),(.16,2.2,.02),mat('way',(.12,.15,.22),.8),None,bev=0)
        m=mat('lite',(1,.95,.70),.3,emit=6);B=box((0,0,.10),(.07,1.,.05),m,None,bev=0);W=[disc(1.,mat('shk',(.95,.93,.88),.6,emit=1.6),.10+.03*i,.05) for i in range(3)];[setattr(o,'location',(0,1.53,.10+.03*i)) for i,o in enumerate(W)];T=text('LIGHT: INSTANT' if not wave else '14',(0,2.1,1.30) if wave else (0,2.1,1.10),.95 if wave else .40,WE(),ext=.012);T.rotation_euler=(1.1,0,0);T2=text('SECONDS',(0,2.1,.72),.26,WE(),ext=.008) if wave else None
        if T2: T2.rotation_euler=(1.1,0,0)
        def u(p,t):
            if wave: B.hide_render=True;k=ease(t/2.75)*.3+.7*min(1,t/2.75);n=max(0,int(round(14*(1-min(1,t/2.75)))));T.data.body=str(n);[setattr(o,'scale',(max(.001,.35+2.55*k-.03*i),)*2+(1,)) for i,o in enumerate(W)];h.location=(.02*sin(t*60)*(t>2.7),-1.55,0)
            else: k=ease(t/.12);B.scale=(1,max(.001,2.75*k),1);B.location=(0,1.45-1.375*k,.10);[setattr(o,'hide_render',True) for o in W];T.scale=(ease((t-.12)*8) or .001,)*3
            camh(mix((.9,-4.1,2.9),(.35,-3.8,3.1),ease(p)),(.05,.25,.35),30,t,.01)
        return u
    return f
f_light=trip(False);f_light.__name__='f_light'
f_wave=trip(True);f_wave.__name__='f_wave'
def under(up):
    def f():
        room(False);w=WOOD();box((0,.6,1.06),(2.5,1.3,.09),w,None,bev=.02);[box((x,y,.52),(.11,.11,1.04),w) for x in(-1.14,1.14) for y in(.05,1.15)];c=lena((0,.55,-.40),0,'sad');[setattr(l.rotation_euler,'x',-1.5) for l in c.leg];K=light((0,3.4,2.6),(0,.4,.5),500,.6,(1,.55,.28));light((-1.0,-1.8,1.2),(0,.5,.5),50,.2,WARM);light((1.5,-1.2,.9),(0,.5,.5),22,.3,COOL);sn=snow(46,0,-.2,3.4,1.6,2.6,ASH(),.014);cp=emp((.6,.4,1.18));cyl((0,0,0),.08,.15,RED(),cp,v=24)
        def u(p,t):
            if up: a=ease((t-.12)/.2);j=0;K.data.energy=120
            else: a=0;j=math.exp(-max(0,t-1.15)*1.6)*(t>1.15);K.data.energy=420+260*j*sin(t*40)
            c.pose(la=(2.5-1.8*a,-.22),ra=(2.5-1.8*a,-.22),le=1.2,re=1.2,head=(.40-.42*a,0,.35*sin(t*5)*a),lid=.95*(1-a),brow=.35,browz=.04*a,lean=.12*(1-a),look=(sin(t*5)*a,.2*a));c.root.location=(.015*sin(t*70)*j,.55,-.40);c.idle(1.);c.wide(1+.2*a);c.mouth('sad' if not a else 'flat');cp.location=(.6+.5*max(0,t-1.3)*(not up),.4-1.1*max(0,t-1.3)*(not up),1.18-(4.9*max(0,t-1.62)**2)*(not up));cp.rotation_euler=(3*max(0,t-1.3)*(not up),0,0);sn(t,1.1);camh(mix((.35,-2.5,.85),(0,-2.15 if not up else -1.8,.80),ease(p)),(0,.4,.72),25,t,.008+.10*j)
        return u
    return f
f_down=under(False);f_down.__name__='f_down'
g_ok=under(True);g_ok.__name__='g_ok'
# ================================================================ FALLOUT
def greyday(): W_((.20,.20,.21),1.,(.44,.41,.37))
def g_fall():
    greyday();street(False);sn=snow(210,0,2.5,7,8,6,ASH(),.022);sn2=snow(40,0,-1.6,3,1.5,4,ASH(),.012,5);T=text('FALLOUT',(0,4.6,4.0),.95,Y_(2),ext=.04);light((-3,-4,6),(0,3,1),500,.8,(1,.85,.70))
    def u(p,t): sn(t);sn2(t);T.scale=(ease((t-1.40)*7) or .001,)*3;camh(mix((.4,-3.6,1.0),(-.1,-3.1,1.6),ease(p)),(0,5,2.75),24,t,.015)
    return u
def g_dust():
    greyday();w=mat('sill',(.80,.78,.74),.7);box((0,.2,.40),(3.2,.7,.12),w,None,bev=.02);box((0,.62,1.4),(3.2,.06,2.),mat('gls2',(.10,.13,.16),.6),None,bev=0);[box((x,.58,1.4),(.10,.10,2.),w) for x in(-1.2,0,1.2)];pl=emp((-.62,.15,.46));cyl((0,0,.13),.15,.26,mat('pot',(.50,.18,.08),.8),pl,r2=.20);[sph((.16*cos(a),.16*sin(a),.40),(.05,.15,.13),mat('leaf',(.10,.30,.06),.7),pl,rot=(.7,0,a-pi/2),seg=12) for a in[i*1.05 for i in range(6)]];r=random.Random(4);P=[(sph((r.uniform(-1.2,1.3),r.uniform(-.08,.45),.468),r.uniform(.010,.03),mat('ashg',(.50,.56,.42),1,emit=.12),seg=8),r.random()) for _ in range(150)];sn=snow(90,0,.0,3,1.2,2.6,ASH(),.013);light((-1.6,-2.2,2.8),(0,.2,.6),120,.4,(1,.92,.80));light((1.4,-1.2,1.2),(0,.2,.5),30,.3,(.6,1,.4))
    def u(p,t): sn(t);[setattr(o,'hide_render',q>.25+p*.8) for o,q in P];camh(mix((.7,-2.2,1.25),(-.1,-1.75,.95),ease(p)),(-.05,.2,.88),26,t,.008)
    return u
def g_ten():
    greyday();street(False);sn=snow(150,0,1,6,7,5,ASH(),.018);A=[lena((-.42,.0,0),0,'open'),ben((.48,.35,0),0,'sad')];T=text('10:00',(0,3.4,3.35),.95,RG(),ext=.03);light((-3,-4,5),(0,1,1),420,.6,(1,.85,.70));light((2,-3,2),(0,.5,1.2),110,.4,WARM)
    def u(p,t):
        sn(t);s=int(t*24);T.data.body='%d:%02d'%((10,0) if s==0 else (9,60-min(59,s)))
        for i,c in enumerate(A): c.walk(t+.15*i,2.5,.75,le=1.3,re=1.3,lean=.16,brow=.3,browz=.04);c.wide(1.15);c.root.location.y=(3.2,3.6)[i]-1.7*t
        y=3.2-1.7*t;camh((.3,y-3.6,1.25),(0,y+.4,1.75),24,t,.035)
    return u
def shel(kind):
    def f():
        greyday();street(False);sn=snow(120,0,1,6,6,5,ASH(),.018)
        if kind=='car':
            m=mat('car',(.06,.26,.42),.25,.4);e=emp((0,1.0,0));e.rotation_euler=(0,0,.55);box((0,0,.52),(1.5,3.2,.55),m,e,bev=.16);box((0,.25,1.0),(1.30,1.7,.60),m,e,bev=.20);box((0,.25,1.05),(1.33,1.35,.36),mat('cgl',(.03,.045,.06),.06),e,bev=.08);box((0,.25,1.05),(1.1,1.73,.36),mat('cgl'),e,bev=.08);[cyl((x*.72,y,.30),.30,.22,BLK(),e,(0,pi/2,0),bev=.03) for x in(-1,1) for y in(-1.0,1.05)];[sph((x*.5,-1.6,.58),(.14,.05,.09),Y_(3),e) for x in(-1,1)]
        else:
            m=mat('tent',(.80,.34,.04),.8);me=bpy.data.meshes.new('tn');me.from_pydata([(-1.1,0,0),(1.1,0,0),(0,0,1.6),(-1.1,2.2,0),(1.1,2.2,0),(0,2.2,1.6)],[],[(0,2,5,3),(1,4,5,2),(3,5,4),(0,1,2)]);me.materials.append(m);o=bpy.data.objects.new('tn',me);lib.S.collection.objects.link(o);o.location=(0,.6,0);me=bpy.data.meshes.new('td');me.from_pydata([(-.45,-.01,0),(.45,-.01,0),(0,-.01,1.05)],[],[(0,1,2)]);me.materials.append(BLK());q=bpy.data.objects.new('td',me);lib.S.collection.objects.link(q);q.parent=o
        X=cross((0,-.9,1.15),1.75);light((-3,-4,5),(0,1,1),420,.6,(1,.85,.70));light((2,-3,2),(0,1,1),120,.4,WARM)
        def u(p,t): sn(t);X.scale=(1.75*(ease((t-.10)*12) or .001),)*3;camh((.2,-4.1,1.6),(0,.8,.95),25,t,.02+.05*math.exp(-abs(t-.2)*10))
        return u
    return f
h_car=shel('car');h_car.__name__='h_car'
h_tent=shel('tent');h_tent.__name__='h_tent'
def h_house():
    """cross-section of a big building: basement and middle light up green"""
    W_((.10,.11,.14),1.,(.22,.22,.24));w=mat('hsw',(.62,.56,.48),.85);bk=mat('hsb',(.20,.22,.26),.9);g=mat('sfe',(.08,.80,.30),.6,emit=.05);g2=mat('sfe2',(.08,.80,.30),.6,emit=.05);[box(p,q,mat('earth',(.13,.075,.04),.95,noise=5),None,bev=0) for p,q in(((-4.7,1.6,-.95),(6,3,1.9)),((4.7,1.6,-.95),(6,3,1.9)),((0,1.6,-1.95),(3.5,3,2.25)))]
    for i in range(6): box((0,.55,i*.78-.78),(3.3,1.1,.08),w,None,bev=0)
    for j in range(5):
        for i in range(3): box(((i-1)*1.06,1.0,j*.78-.39),(1.0,.08,.70),g if j==0 else g2 if(i==1 and j in(2,)) else bk,None,bev=0)
        [box((x,.55,j*.78-.39),(.08,1.1,.70),w,None,bev=0) for x in(-1.61,-.53,.53,1.61)]
    box((0,.55,3.2),(3.5,1.2,.12),mat('hr',(.45,.09,.05),.7),None);sn=snow(130,0,.0,6,1.6,6,ASH(),.018);A=[lena((-.35,.35,-.74),.1,'smirk'),ben((.30,.35,-.74),-.1,'smirk'),person('crowd',(0,.35,.82),0,'smirk',seed=6)];[c.root.__setattr__('scale',(.36,)*3) for c in A];K1=light((0,-.5,-.35),(0,.6,-.4),0,.3,(.4,1,.5));K2=light((0,-.5,1.2),(0,.6,1.15),0,.2,(.4,1,.5));light((-2.5,-4,4),(0,.5,1.),330,.5,(1,.88,.75));V1=cross((1.05,-.2,-.36),.55,True);V2=cross((.32,-.2,1.32),.45,True)
    def u(p,t): sn(t);a=ease((t-.12)*7);b=ease((t-.95)*7);emis(g,.05+.9*a);emis(g2,.05+.9*b);K1.data.energy=14*a;K2.data.energy=9*b;V1.scale=(.55*a or .001,)*3;V2.scale=(.45*b or .001,)*3;[c.live(t+i) for i,c in enumerate(A)];camh(mix((.3,-3.8,.4),(0,-5.2,1.3),ease(t/.9)),mix((0,.5,-.1),(0,.5,1.05),ease(t/.9)),25,t,.008)
    return u
def bath():
    W_((.03,.035,.04),.6);box((0,1.4,3.),(6,.1,6.2),mat('tile',(.40,.58,.60),.25),None,bev=0);boxes([(0,1.345,.05+i*.32,6,.008,.014) for i in range(19)]+[(-2.9+.32*i,1.345,0,.014,.008,6.2) for i in range(19)],mat('jnt',(.75,.78,.78),.8));floor((.30,.32,.33),.3);light((-1.2,-1.8,2.8),(0,.4,1.2),130,.3,(1,.92,.80));light((1.5,-1.4,1.8),(0,.4,1.2),45,.3,COOL)
def h_coat():
    bath();c=lena((-.35,.5,0),.15,'flat');b=emp((.72,.15,0));lathe([(.30,0),(.36,.10),(.37,.55),(.33,.72)],mat('bag',(.05,.06,.07),.35),b,28);j=emp((0,0,0));m=mat('coat',(.05,.14,.20),.8);lathe([(.30,-.40),(.31,-.1),(.26,.15),(.12,.26)],m,j,24,sy=.5);[cap((d*.24,0,.16),(d*.38,0,-.24),.075,m,j) for d in(-1,1)];r=random.Random(2);D=[(sph((0,0,-9),r.uniform(.008,.018),ASH(),seg=8),r.uniform(-.4,.4),r.random()) for _ in range(26)]
    def u(p,t): a=ease((t-.2)/.45);c.pose(la=(1.5-.3*a,.0),ra=(1.5-.3*a,.0),le=.2,re=.2,head=(.15*a,0,-.35*a),look=(.6,-.4));c.live(t);j.location=mix((-.25,-.20,1.05),(.72,.10,1.05-.55*ease((t-.62)/.25)),a);j.rotation_euler=(0,.3*sin(t*8),0);[setattr(o,'location',(j.location.x+x,j.location.y-.1,j.location.z-.3-((t*1.2+f)%1)*.9)) for o,x,f in D];camh(mix((.4,-3.0,1.3),(.15,-2.7,1.25),ease(p)),(.15,.4,1.08),25,t,.012)
    return u
def h_wash():
    bath();lathe([(.10,0),(.12,.55),(.30,.72),(.42,.86),(.43,.90)],WHT(),None,32,sy=.8,loc=(0,.35,.0));cyl((0,.35,.885),.36,.01,mat('wtr2',(.35,.65,.85),.05,.1),v=32).scale=(1,.8,1);tube([(0,.75,.88),(0,.75,1.22),(0,.60,1.30),(0,.42,1.20)],.035,STEEL());cyl((0,.42,1.04),.022,.30,mat('wtr',(.45,.72,1),.1,emit=.3),v=12);H_=[emp((d*.08,.38,1.0),None,(0,0,0)) for d in(-1,1)];[arm_(h,(d*.45,-1.,.25),mat('hood',(.82,.42,.04),.85)) for h,d in zip(H_,(-1,1))];r=random.Random(3);F=[(sph((0,0,-9),r.uniform(.015,.045),mat('foam',(.92,.95,1),.2),seg=12),r.random()*6.3,r.uniform(.03,.14)) for _ in range(26)]
    def u(p,t): [setattr(h,'location',(d*.075+.03*sin(t*18+d),.38+.05*sin(t*18+d*1.6),1.0)) for h,d in zip(H_,(-1,1))];[setattr(o,'location',(q*cos(a+t*2),.36+q*sin(a+t*2),1.02+.05*sin(a*3+t*9))) for o,a,q in F];camh((.35,-1.1,1.75),(0,.36,1.0),26,t,.01)
    return u
def h_close():
    room(False);greyday();c=lena((0,1.25,0),pi,'flat');L=[]
    for d in(-1,1): h=emp((d*.98,2.08,1.66));f=WHT();[box((-d*x,0,0),(.07,.06,1.56),f,h,bev=.01) for x in(.03,.90)];[box((-d*.46,0,z),(.9,.06,.07),f,h,bev=.01) for z in(-.75,.75)];box((-d*.46,0,0),(.86,.015,1.45),mat('gls3',(.35,.45,.55),.05,.2,alpha=.35),h,bev=0);L.append((h,d))
    sn=snow(110,0,3.2,4,2,4,ASH(),.02);light((-1.5,-2,2.6),(0,1.2,1.3),130,.4,WARM);light((0,4.5,3),(0,1,1.3),260,.6,(.9,.92,1));V=cross((.0,.4,2.42),.6,True)
    def u(p,t): a=ease((t-.12)/.42);[setattr(h.rotation_euler,'z',d*1.5*(1-a)) for h,d in L];c.pose(la=(1.5,.55*(1-a)),ra=(1.5,.55*(1-a)),le=.15,re=.15);c.live(t);sn(t);V.scale=(.6*ease((t-.6)*8) or .001,)*3;camh(mix((.4,-2.7,1.5),(.1,-2.4,1.55),ease(p)),(0,1.5,1.62),24,t,.01+.03*math.exp(-abs(t-.54)*10))
    return u
# ================================================================ 24 HOURS
def i_stay():
    cellar();A=[lena((-.72,.55,-.42),.35,'flat'),ben((.62,.60,-.42),-.35,'flat')]
    for c in A: [setattr(l.rotation_euler,'x',SIT) for l in c.leg]
    [box((x,.68,.05),(.75,.65,.16),mat('mt%d'%i,[(.12,.26,.36),(.40,.12,.08)][i],.95,noise=20),None,bev=.05) for i,x in enumerate((-.72,.62))];box((-.05,-.15,.10),(.62,.45,.20),mat('crate',(.42,.24,.10),.8,noise=4),None,bev=.02);[box((-.20+.13*i,-.15+.05*(i%2),.21),(.10,.15,.008),WHT() if i%2 else RED(),None,bev=0,rot=(0,0,.4*i)) for i in range(4)];cyl((-.6,1.93,2.05),.36,.06,WHT(),None,(pi/2,0,0),v=48);tor((-.6,1.9,2.05),.36,.035,DST(),None,(pi/2,0,0));M=emp((-.6,1.89,2.05));cap((0,0,0),(0,0,.27),.015,BLK(),M);h=emp((-.6,1.885,2.05));cap((0,0,0),(0,0,.17),.022,BLK(),h);T=text('24 H',(-.6,1.9,2.62),.28,Y_(2),ext=.01);light((-1.4,-2.2,1.8),(0,.4,.8),45,.3,(1,.72,.45))
    def u(p,t):
        M.rotation_euler=(0,t*9,0);h.rotation_euler=(0,t*.75,0);T.scale=(ease((t-1.95)*6) or .001,)*3
        for i,c in enumerate(A): s=(1,-1)[i];q=.5+.5*sin(t*2.6+i*pi);c.pose(la=(.9+.4*q*(i==1),.05),ra=(.9+.4*q*(i==0),.05),le=.7,re=.7,head=(.16,.06*s*(t>1.6),.15*s),look=(0,-.5),lid=.25);c.live(t+i)
        camh(mix((.6,-3.1,1.5),(-.1,-2.8,1.35),ease(p)),(-.03,.7,1.18),24,t,.010)
    return u
def i_drop():
    """radiation after 1 hour, 7 hours, 2 days: 1, 1/10, 1/100"""
    W_((.012,.014,.024),.5);floor((.035,.04,.06),.3);box((0,3,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));B=[]
    for x,h,s,l,c in((-1.02,3.,'100%','1 HOUR',(1,.13,.04)),(0,.30,'10%','7 HOURS',(1,.55,.08)),(1.02,.045,'1%','2 DAYS',(.15,.90,.30))): m=mat('rb'+l[:1],c,.4,emit=1.);o=box((x,.6,.5),(.74,.6,1.),m,None,bev=0);B.append((o,h,x,text(s,(x,.25,h+.26),.30,WHT(),ext=.008),text(l,(x,-.95,.10),.20,WE(),ext=.006)))
    light((-2.5,-3,4),(0,.5,1),200,.4,(1,.9,.8));light((3,-2,2.5),(0,.5,1.5),90,.4,COOL)
    def u(p,t):
        for (o,h,x,T,L),t0 in zip(B,(.25,2.45,4.75)): k=ease((t-t0)/.35);H=h if x<-.5 else (3.-(3.-h)*ease((t-t0-.25)/.8));H*=k;o.scale=(1,1,max(.001,H));o.location.z=H/2;T.location.z=H+.28;T.scale=(k or .001,)*3;L.scale=(k or .001,)*3;n=max(1,round(100*H/3.));T.data.body='%d%%'%n
        camh(mix((-.5,-5.4,1.7),(.25,-5.0,1.35),ease(p)),(0,.5,1.35),24,t,.008)
    return u
def j_out():
    greyday();street(False);sn=snow(200,0,2,7,8,6,ASH(),.022);e=emp((.30,.6,.50),None,(-1.25,.35,.4));m=mat('umb',(.62,.05,.04),.7);umbrella(m,e);cap((0,0,.36),(0,0,-.55),.016,DST(),e);tube([(0,0,-.55),(0,.08,-.62),(0,.14,-.52)],.018,WOOD(),e);light((-3,-4,5),(0,1,1),380,.7,(1,.88,.75))
    def u(p,t): sn(t,.55);e.rotation_euler=(-1.25,.35+.10*sin(t*1.3),.4+.15*sin(t*.9));camh(mix((.3,-3.1,.7),(.1,-2.7,.8),p),(.1,2.4,1.25),24,0,0)
    return u
def j_num():
    """a field of candles"""
    W_((.010,.012,.022),.5);floor((.03,.03,.045),.25);w=mat('cndl',(.80,.74,.62),.6,emit=.05);f=mat('flm',(1,.62,.18),.4,emit=12);r=random.Random(6);F=[]
    for i in range(9):
        for j in range(9): x=(j-4)*.46+r.uniform(-.08,.08);y=-.2+i*.62;h=r.uniform(.12,.30);cyl((x,y,h/2),.055,h,w,v=16);F.append((sph((x,y,h+.055),(.022,.022,.05),f,seg=10),r.random()*6))
    T=text('+120,000',(0,3.8,2.55),.72,WE(),ext=.015);T2=text('FROM FALLOUT',(0,3.8,1.98),.27,WE(),ext=.008);[light((x,y,.7),(x,y,0),10,.4,(1,.60,.25),'POINT') for x,y in((-1,.6),(1,.8),(-.6,2.8),(.9,3.))]
    def u(p,t): [setattr(o,'scale',(.022,.022,.05+.010*sin(t*11+q))) for o,q in F];T.hide_render=t<.80;T2.hide_render=t<2.9;camh(mix((.3,-3.0,1.5),(0,-2.6,1.4),p),(0,2,1.25),24,t,.004)
    return u
def k_hosp():
    greyday();dim(.45,1);box((0,8,-.05),(40,40,.1),mat('asph',(.10,.10,.105),.85,noise=12));w=mat('hos',(.66,.68,.68),.8);box((0,5,1.7),(5.0,2,3.4),w,None,bev=.02);boxes([(-2.05+.68*i,3.98,.9+.8*j,.42,.03,.46) for i in range(7) for j in range(3) if not(i==3 and j==0)],mat('fwin0',(.05,.06,.08),.15));box((0,3.95,.6),(.9,.06,1.2),mat('hdr',(.10,.14,.17),.1),None,bev=0);m=mat('hcr',(1,.05,.03),.4,emit=4);[box((0,3.9,4.05),s,m,None,bev=.01) for s in((.95,.14,.32),(.32,.14,.95))];box((0,3.95,3.52),(.08,.1,.2),DST());K=light((0,2.6,4.),(0,4,3.),90,.3,(1,.10,.06));sn=snow(130,0,1.5,6,5,6,ASH(),.022);light((-3,-3,5),(0,4,1.5),420,.6,(.75,.82,1))
    def u(p,t): f=1 if(sin(t*31)+sin(t*17)>.2 and t<1.1) else .04;emis(m,4.5*f);K.data.energy=110*f;sn(t);camh(mix((.8,-3.0,1.2),(.1,-2.4,1.5),ease(p)),(0,4,2.2),24,t,.012)
    return u
def k_full():
    W_((.03,.035,.04),.6);w=mat('hcw',(.50,.62,.60),.7);box((0,5,1.5),(4,.1,3.2),w,None,bev=0);[box((d*1.75,1.5,1.5),(.1,8,3.2),w,None,bev=0) for d in(-1,1)];floor((.32,.36,.36),.2);c=doctor((0,.5,0),0,'sad');[box((d*1.25,1.3+i*1.5,.50),(.62,1.25,.14),WHT(),None,bev=.04) or [cyl((d*1.25+x,1.3+i*1.5+y,.22),.02,.44,STEEL(),v=8) for x in(-.25,.25) for y in(-.5,.5)] for d in(-1,1) for i in range(3)];box((0,2.6,2.72),(1.5,.10,.52),mat('sgr',(.10,.02,.02),.5),None,bev=.02);m=mat('fullm',(1,.08,.04),.4,emit=4);text('FULL',(0,2.53,2.72),.40,m,ext=.008);[box((0,1.0+2*i,3.02),(.9,.5,.03),mat('cl2',(.95,1,1),.4,emit=2.2),None,bev=0) for i in range(2)];light((0,.4,2.9),(0,.4,0),60,.5,(.9,1,1));light((-1.2,-2,2.2),(0,.4,1.4),75,.3,WARM);r=random.Random(3);PH=[box((0,0,0),(.24,.32,.012),PAP(),None,bev=0) for _ in range(5)]
    def u(p,t): c.pose(la=(2.3,-.25),ra=(2.3,-.25),le=1.35,re=1.35,head=(.05,0,.30*sin(t*5)),look=(sin(t*5),0),brow=.35,browz=.05);c.live(t);c.wide(1.18);emis(m,4 if sin(t*16)>-.5 else .3);[(setattr(o,'location',(.55*cos(i*1.3+t*2),.45+.4*sin(i*1.3+t*2),.5+.35*i-.25*t)),setattr(o,'rotation_euler',(t*2+i,i,t))) for i,o in enumerate(PH)];camh(mix((.4,-2.9,1.5),(0,-2.4,1.55),ease(p)),(0,.6,1.60),25,t,.02)
    return u
# ================================================================ TODAY
def dawn(): W_((.30,.45,.75),1.,(1.,.72,.48));clouds(34,11,6,(1.,.80,.70))
def m_since():
    dawn();box((0,8,-.05),(60,60,.1),mat('plz',(.24,.20,.18),.7,noise=6));g=gate_(None,1.9);g.location=(0,6,0);t_=tower_(None,2.);t_.location=(4.3,20,0);r=random.Random(4);boxes([(x*2.,16+r.random()*3,0,1.9,2,r.uniform(2.2,4.)) for x in range(-7,8)],mat('sil2',(.38,.33,.40),.9));T=text('1945',(0,3.8,5.25),1.25,mat('ttw',(1,1,1),.4,emit=1.5),ext=.05);light((-6,-2,4),(0,6,2),1500,.5,(1,.70,.42));light((4,-3,4),(0,5,2),350,.5,(.7,.8,1))
    def u(p,t): T.data.body=str(1945+int(round(81*ease((t-1.35)/2.2))));k=ease((t-.70)*6);T.scale=(max(.001,k),)*3;camh(mix((-1.2,-4.8,.8),(.3,-4.0,1.3),ease(p)),(0,5,2.9),24,t,.015)
    return u
def m_keep():
    dawn();g=gate_(None,1.6);g.location=(0,9,-1.5);w=mat('dove',(.94,.94,.96),.6,emit=.12);e=emp((0,0,2));sph((0,0,0),(.15,.34,.14),w,e);sph((0,-.34,.13),.105,w,e);cap((0,-.42,.12),(0,-.52,.10),.022,mat('beak',(.85,.40,.10),.5),e);[sph((d*.075,-.41,.16),.018,BLK(),e,seg=10) for d in(-1,1)];sph((0,.42,.02),(.13,.20,.03),w,e);WG=[]
    for d in(-1,1): h=emp((d*.10,0,.05),e);sph((d*.42,.05,0),(.42,.19,.028),w,h);sph((d*.85,.12,0),(.26,.13,.02),w,h,rot=(0,0,-d*.4));WG.append((h,d))
    tube([(0,-.52,.09),(.10,-.60,.06),(.24,-.62,.10)],.010,mat('twig',(.12,.25,.05),.8),e);[sph((.10+.06*i,-.60,.08+.03*(-1)**i),(.03,.012,.018),mat('leaf',(.10,.34,.05),.7),e,seg=10) for i in range(4)];light((-3,-4,4),(0,0,2),260,.5,(1,.80,.55))
    def u(p,t): e.location=(.5-.7*t,.6-.8*t,1.75+.25*t+.06*sin(t*13));e.rotation_euler=(.12,0,-.35);[setattr(h.rotation_euler,'y',-d*(.25+.65*sin(t*13))) for h,d in WG];camh((.1,-3.0,1.2),(0,.3,1.98),25,t,.012)
    return u
def n_end():
    dawn();street(False);A=[lena((-.46,.0,0),.08,'flat'),ben((.50,.12,0),-.08,'flat')];T=text('10:00',(0,2.6,3.15),.90,RG(),ext=.03);light((-2.4,-3.4,3.4),(0,0,1.4),260,.4,(1,.80,.58));light((2.2,-2.6,2.),(0,0,1.4),90,.4,COOL)
    def u(p,t):
        s=int(max(0,t-.85)*24);T.data.body='10:00' if s==0 else '9:%02d'%max(0,60-s) if s<60 else '9:00';T.scale=(ease((t-.72)*7) or .001,)*3;sp=.10<t<.75 or .74<t<1.22 or 1.28<t<2.0;k=ease((t-2.0)/.25)
        A[0].pose(la=(.35+.3*k,.2+.5*k),ra=(.35+.3*k,.2+.5*k),le=.5+1.2*k,re=.5+1.2*k,head=(0,.10*k,0),brow=.25,browz=.04);A[0].live(t);A[0].talk(t*1.1) if sp else A[0].mouth('flat');A[1].pose(head=(0,-.06*k,.25*(1-k)),brow=.25,browz=.04,ra=(.2+1.1*k,.1),re=.2+1.5*k);A[1].live(t+1);camh(mix((0,-3.7,1.45),(0,-3.05,1.5),ease(p)),(0,.1,1.55),25,t,.010)
    return u
CUTS=[(0,a_earth,'cut'),(2.60,a_hook,'flash'),(4.08,b_paper,'whip'),(6.18,b_size,'cut'),(9.70,c_parl,'cut'),(12.62,c_flash,'cut'),(14.64,c_fire,'flash'),(17.98,c_heat,'cut'),(21.68,c_blast,'whip'),(22.80,c_window,'cut'),(23.30,c_wall,'cut'),(23.72,c_build,'cut'),(24.88,d_num,'black'),
(30.22,e_you,'cut'),(31.32,e_map,'zoom'),(32.62,e_see,'zoom'),(34.56,e_run,'whip'),(36.86,f_win,'cut'),(39.0,f_light,'whip'),(40.12,f_wave,'cut'),(43.16,f_down,'whip'),(45.56,g_ok,'cut'),(46.28,g_fall,'cut'),(48.44,g_dust,'cut'),(50.86,g_ten,'whip'),(53.14,h_car,'cut'),(53.64,h_tent,'cut'),(54.32,h_house,'zoom'),(56.48,h_coat,'whip'),(57.56,h_wash,'cut'),(58.36,h_close,'cut'),
(59.62,i_stay,'cut'),(62.92,i_drop,'whip'),(69.32,j_out,'cut'),(71.28,j_num,'black'),(75.44,k_hosp,'cut'),(77.10,k_full,'whip'),(78.98,l_small,'cut'),(81.12,m_since,'flash'),(85.46,m_keep,'cut'),(86.98,n_end,'cut')]
END=90.8
