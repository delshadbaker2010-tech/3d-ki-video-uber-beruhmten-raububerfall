"""Episode 16, version 2: could Trump's America conquer the entire world? World map as the main stage (scenario).
Trump is a friendly cartoon caricature: no invented quotes, nobody hurts him, the serious parts (deaths, dictator) are shown without him."""
import sys,os,math,importlib.util
from PIL import Image,ImageDraw
_sp=importlib.util.spec_from_file_location('usw_old',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../us_world/scenes.py'));old=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(old)
globals().update({k:v for k,v in vars(old).items() if not k.startswith('__')})
# ---------------------------------------------------------------- cast
def trump(loc,rz=0,mood='flat',scale=1.03,**_):
    """cartoon caricature: blond swoop, navy suit, long red tie, small flag pin"""
    c=Char(loc,rz,'plain',mood,scale,suit=mat('tsu',(.022,.040,.13),.75));H=c.head;B=c.body;sk=mat('tsk',(.90,.42,.19),.45);hb=mat('tbr',(.72,.50,.20),.6);h=mat('thr_',(.93,.66,.24),.42)
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,q in enumerate(o.data.materials):
                if q and q.name=='skin': o.data.materials[i]=sk
                if q and q.name=='hair': o.data.materials[i]=hb
    for i,(s,z) in enumerate(((.075,.80),(.02,1.1))): pass
    cap((0,-.215,.84),(0,-.165,1.1),.066,WHT(),B);[cap((.08*d,-.215,.76),(.14*d,-.13,1.12),.034,mat('tlp',(.035,.06,.18),.65),B) for d in(-1,1)]
    r=mat('ttie',(.80,.012,.02),.35);cap((0,-.285,.56),(0,-.262,.80),.040,r,B);cap((0,-.265,.80),(0,-.226,1.07),.030,r,B);sph((0,-.225,1.09),(.042,.028,.034),r,B)
    e=emp((.15,-.228,.98),B,(-.12,0,.35));box((0,0,0),(.07,.012,.045),mat('white',(.9,.9,.9),.5),e,bev=.003);box((-.02,-.008,.010),(.03,.006,.025),JM('b',BLU),e,bev=0);[box((0,-.008,-.016+.016*i),(.07,.004,.007),JM('r',REDC),e,bev=0) for i in(0,)]
    sph((0,.07,.44),(.372,.33,.31),h,H,seg=40);[sph((d*.335,.03,.36),(.055,.15,.15),h,H) for d in(-1,1)]
    # the famous swoop: overlapping locks that run from one side over the forehead to the other
    sph((-.02,-.165,.665),(.345,.175,.095),h,H,rot=(.32,.13,.06),seg=40);sph((.03,-.02,.715),(.345,.30,.095),h,H,rot=(.06,.10,0),seg=40);sph((-.27,-.12,.60),(.10,.17,.13),h,H,rot=(.2,-.5,.2));sph((.27,-.10,.60),(.10,.18,.12),h,H,rot=(.2,.4,-.2))
    h2=mat('thr2_',(.70,.43,.12),.5)
    for i in range(6): a=-.20+.075*i;tube([(-.30,-.10-.02*i,.70+.012*i),(a-.06,-.27-.010*(5-abs(i-2.5)),.735),(a+.09,-.325+.01*abs(i-2),.69),(a+.17,-.30,.63)],.0075,h2,H)
    c.gl=emp((0,0,0),H);return c
def usa(loc,rz=0,mood='smirk',gl=False,scale=1.03): return trump(loc,rz,mood,scale)
old.usa=usa                                    # old scenes that are reused now star the new figure
# ---------------------------------------------------------------- the map
US=(42,96,238);RD=(206,38,26);GY=(104,112,104);GD=(236,176,46);DK=(46,48,56);WATER=(13,44,88)
U_='United States of America';NATO='Albania,Belgium,Bulgaria,Canada,Croatia,Czechia,Denmark,Estonia,Finland,France,Germany,Greece,Hungary,Iceland,Italy,Latvia,Lithuania,Luxembourg,Montenegro,Netherlands,North Macedonia,Norway,Poland,Portugal,Romania,Slovakia,Slovenia,Spain,Sweden,Turkey,United Kingdom,Greenland'.split(',')
EUR=NATO+'Ireland,Switzerland,Austria,Bosnia and Herzegovina,Republic of Serbia,Kosovo,Moldova,Ukraine,Belarus,Cyprus'.split(',')
_mc=lambda la:math.log(math.tan(pi/4+math.radians(la)/2))
def hx(names,c,base=None): d=dict(base or {});d.update({n:c for n in names});d[U_]=d['Puerto Rico']=d.get(U_,US);return d
class Map:
    """upright political map (Mercator, as in school) with colour stages [(time,{country:rgb,'*':rgb}),...]"""
    def __init__(s,stages,b=(-170,180,-56,79),w=6.,W=3400,em=.55,y=0,sea=WATER):
        s.b=b;s.w=w;s.y=y;k=W/(b[1]-b[0]);s.k=w/math.radians(b[1]-b[0]);s.y0=_mc(b[2]);s.h=(_mc(b[3])-s.y0)*s.k;H=int(W*s.h/w);s.L=[]
        P=lambda r:[((x-b[0])*k,(_mc(b[3])-_mc(max(-80,min(83,la))))*W/math.radians(b[1]-b[0])) for x,la in r];lw=max(2,int(W/1100));src=[(n,P(r)) for n,r in geo.GEO['world'] if n!='Antarctica']
        for j,(t0,col) in enumerate(stages):
            im=Image.new('RGB',(W,H),sea);d=ImageDraw.Draw(im)
            for n,q in src: d.polygon(q,fill=col.get(n,col.get('*',GY)))
            for n,q in src: d.line(q+[q[0]],fill=(240,234,214),width=lw,joint='curve')
            f='/tmp/keyhole_wm_%d_%d.png'%(j,os.getpid());im.save(f);m=geo._tmat('wm%d'%j,f,em);me=bpy.data.meshes.new('wm');x,z=w/2,s.h/2;me.from_pydata([(-x,y,-z),(x,y,-z),(x,y,z),(-x,y,z)],[],[(0,1,2,3)]);me.materials.append(m);u=me.uv_layers.new()
            for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
            o=bpy.data.objects.new('wm',me);lib.S.collection.objects.link(o);s.L.append((t0,o))
        W_((.010,.014,.028),.6);box((0,y+.06,0),(w+.16,.08,s.h+.16),OAK(),None,bev=.03);light((-1.5,-3.2,2.4),(0,0,0),70,1,(1,.95,.88));light((2.4,-2.5,1.),(0,0,0),40,1,(.7,.8,1))
    def P(s,lo,la,y=-.03): return (math.radians(lo-s.b[0])*s.k-s.w/2,s.y+y,(_mc(la)-s.y0)*s.k-s.h/2)
    def set(s,t):
        i=max([j for j,(a,_) in enumerate(s.L) if t>=a] or [0])
        for j,(_,o) in enumerate(s.L): hid(o,j!=i)
    def bump(s,t): return sum(math.exp(-(t-a)*11) for a,_ in s.L[1:] if t>=a)
    def lab(s,txt,lo,la,size,m=None,y=-.07,ext=.006): return text(txt,s.P(lo,la,y),size,m or WE(1.9),ext=ext)
def mini(M,lo,la,k=.20,rz=0,mood='smirk'):
    """small figure standing on the map like a board-game piece"""
    x,y,z=M.P(lo,la,-.10);e=emp((x,y,z));e.scale=(k,)*3;cyl((0,0,-.05),.42,.08,mat('bss',(.05,.14,.50),.4,emit=.3),e,bev=.02);c=trump((0,0,0),rz,mood,1.);c.root.parent=e;c.e=e;light((x+k*1.5,y-1.1,z+k*3.4),(x,y,z+k),14*k/.26,.15,(1,.94,.86),'SPOT',.9);return c
def pin(p,m=None,k=1.): e=emp(p);e.scale=(k,)*3;q=m or RG();cyl((0,-.06,0),.012,.12,DST(),e,(pi/2,0,0),v=8);sph((0,-.13,0),(.045,.045,.045),q,e,seg=12);return e
def arrow(a,b,m,r=.016,up=.25):
    q=[(a[0]+(b[0]-a[0])*s,a[1]-.05-up*sin(pi*s),a[2]+(b[2]-a[2])*s+.10*sin(pi*s)) for s in[j/10 for j in range(11)]];T=tube(q,r,m);T.data.bevel_factor_mapping_end='SPLINE';h=cyl(b,r*3.2,r*7,m,None,(pi/2,0,0),v=16,r2=0.);h.location=(b[0],b[1]-.03,b[2]);return T,h
def fly(T,h,t,d,k=.45): f=ease((t-d)/k);T.data.bevel_factor_end=max(.001,f);T.hide_render=t<d;h.scale=(pops(t,d+k*.85,9),)*3
def grow(o,t,d,k=1.,f=9): o.scale=(k*pops(t,d,f)*(1+.35*max(0,1-abs(t-d-.12)*7)*(t>d)),)*3
NV=lambda:mat('nvt',(.012,.02,.09),.5)
BL=lambda:mat('bll',(.35,.62,1),.4,emit=2.2)
# ================================================================ HOOK
def a_hook():
    M=Map([(0,{U_:US,'*':RD})],w=8.,W=3000,y=1.6);c=trump((0,.35,-1.42),0,'flat');T=big('VS THE WORLD',(0,.2,1.30),.30,RG());light((0,-2,1.4),(0,.4,.2),110,.4,(1,.93,.82));light((-2,-1,.8),(0,.4,.2),60,.4,(.5,.65,1))
    def u(p,t): a=ease(t/.25);c.pose(la=(1.0+.25*sin(t*9),.30),ra=(1.0-.25*sin(t*9),.30),le=1.0,re=1.0,brow=-.45,lid=.28,head=(.04,0,.10*sin(t*5)));c.idle(1.);c.root.location.z=-1.42;T.scale=(pops(t,.35,9),)*3;camh(mix((.7,-1.5,-.1),(0,-2.15,.25),ease(t/.8)),(0,.35,mix(.22,.28,p)),25,t,.012)
    return u
def a_zoom():
    M=Map([(0,{U_:US,'*':GY}),(.42,{U_:US,'*':RD})]);c=mini(M,-98,33,.26)
    def u(p,t): M.set(t);c.pose(la=(2.4+.3*sin(t*13),.3),ra=(.2,.1),lid=.2,brow=-.3);c.idle(1.);k=ease(t/1.1);x,_,z=M.P(-98,42);camh(mix((x,-1.1,z),(-.2,-6.3,.1),k),mix((x,0,z),(-.2,0,.1),k),25,t,.008+.03*M.bump(t))
    return u
# ================================================================ CAUSE
NA=(-172,-8,12,80)
def c_canada():
    M=Map([(0,{U_:US,'*':GY}),(1.45,{U_:US,'Canada':GD,'*':GY})],NA,4.2,3000);c=mini(M,-98,31,.34,0,'smirk');T=M.lab('CANADA',-108,56,.24,NV());Q=M.lab('51?',-100,65,.62,NV(),-.14,.03)
    def u(p,t): M.set(t);c.pose(ra=(2.55+.12*sin(t*9),.20),re=.1,la=(.3,.1),lid=.25,look=(0,.8));c.idle(1.);c.talk(t,'smirk');grow(T,t,.9);grow(Q,t,2.55);Q.rotation_euler=(pi/2,.12*sin(t*5),0);x,_,z=M.P(-100,50);camh(mix((x-.2,-2.3,z-.4),(x,-2.75,z+.05),ease(p)),(x,0,mix(z-.1,z+.05,p)),25,t,.008+.03*M.bump(t))
    return u
def c_green():
    M=Map([(0,{U_:US,'Canada':GD,'*':GY}),(.42,{U_:US,'Canada':GD,'Greenland':GD,'*':GY})],NA,4.2,3000);T=M.lab('GREENLAND',-41,70.5,.15,NV());Q=M.lab('?',-41,75.6,.55,NV(),-.12,.03);c=mini(M,-98,31,.34,-.3)
    def u(p,t): M.set(t);c.pose(ra=(1.9,.55),re=.1,la=(.3,.1),lid=.25,look=(1,.8));c.idle(1.);grow(T,t,.45);grow(Q,t,.8);a=M.P(-90,52);b=M.P(-52,68);k=ease(t/.55);camh(mix((a[0],-2.7,a[2]),(b[0],-2.4,b[2]),k),mix((a[0],0,a[2]),(b[0],0,b[2]),k),25,t,.008)
    return u
def c_war():
    ring_();c=trump((-.60,.7,0),1.0,'flat',.95);d=nat('can',(.60,.75,0),-1.0,'flat',.95);x=[nat(n,(a,1.7,0),r,'flat',.9) for n,a,r in(('fra',.25,-.5),('ger',1.25,-.6))];T=big('SCENARIO',(0,.4,2.66),.36,Y_(2.2))
    def u(p,t): c.pose(la=(.4,.45),ra=(.4,.45),le=1.5,re=1.5,brow=-.6,lid=.3,lean=.12*ease(t));c.idle(1.);[(q.pose(la=(.4,.45),ra=(.4,.45),le=1.5,re=1.5,brow=-.6,lean=.12*ease(t)),q.idle(1.)) for q in[d]+x];grow(T,t,.18);camh(mix((.3,-2.9,1.4),(0,-2.05,1.55),ease(p)),(0,.7,1.55),25,t,.010)
    return u
# ================================================================ WHO JOINS WHOM
def d_nato():
    N=[n for n in NATO if n not in('Canada','Denmark','Greenland')];b=lambda k:hx(['Canada','Denmark','Greenland']+N[:k],RD,{'*':GY});ts=(2.60,2.72,2.84,2.96,3.08,3.20,3.32,3.44)
    M=Map([(0,{U_:US,'*':GY}),(.40,hx(['Canada'],RD,{'*':GY})),(1.02,hx(['Canada','Denmark','Greenland'],RD,{'*':GY}))]+[(t,b(round((i+1)*len(N)/8))) for i,t in enumerate(ts)],(-140,46,18,79),4.6,2400);c=mini(M,-97,33,.32,.3,'flat');T=big('31 ALLIES FLIP',(-.0,-.12,M.h/2+.22),.30,RG());O=M.lab('NATO',-38,50,.42,BL(),-.10,.02)
    def u(p,t): M.set(t);c.pose(la=(.3,.3),ra=(.3,.3),look=(1,.4),brow=.3 if t>2.6 else -.1,head=(0,0,.2));c.idle(1.);c.mouth('open' if t>2.6 else 'flat');grow(O,t,1.85);grow(T,t,2.7);a=M.P(-92,52);b_=M.P(8,54);k=ease((t-.85)/.45);l=ease((t-2.2)/.6);q=mix((a[0],-2.2,a[2]),(b_[0],-2.0,b_[2]),k);q=mix(q,(0,-3.55,.25),l);camh(q,(q[0],0,q[2]),25,t,.008+.03*M.bump(t))
    return u
def d_red():
    M=Map([(0,hx(NATO,RD,{'*':GY}))],(-26,48,33,72),4.,2800);T=big('RED = AGAINST USA',(0,-.14,M.h/2+.20),.27,RG());L=[M.lab(s,lo,la,.10) for s,lo,la in(('FRANCE',2.5,46.7),('GERMANY',10.4,51.2),('SPAIN',-3.7,40.2),('ITALY',12.6,43.),('POLAND',19.3,52.3),('UK',-1.6,52.8),('SWEDEN',15.2,61.),('NORWAY',8.6,61.),('FINLAND',26.,63.),('TURKEY',34.8,39.),('ROMANIA',25.,46.))]
    def u(p,t): grow(T,t,.05);[grow(o,t,.1+.05*i) for i,o in enumerate(L)];x,_,z=M.P(8,52);camh(mix((x+.3,-2.9,z-.2),(x-.1,-2.6,z+.12),p),(x,0,z+.12),25,t,.006)
    return u
def e_join():
    A=[n for n in sorted({n for n,_ in geo.GEO['world']}) if n not in NATO+[U_,'Puerto Rico','China','Russia']];r=random.Random(2);r.shuffle(A);b=lambda k:hx(NATO+['China','Russia']+A[:k],RD,{'*':GY})
    M=Map([(0,hx(NATO,RD,{'*':GY})),(.20,hx(NATO+['China'],RD,{'*':GY})),(.68,b(0))]+[(1.35+.10*i,b(round((i+1)*len(A)/7))) for i in range(7)]);c=mini(M,-98,33,.26,0,'open');L=[M.lab('CHINA',103,35.5,.22),M.lab('RUSSIA',98,63,.32)]
    def u(p,t): M.set(t);c.pose(la=(2.3,.2),ra=(2.3,.2),le=1.4,re=1.4,brow=.5,look=(sin(t*9),0));c.idle(1.);[grow(o,t,d) for o,d in zip(L,(.20,.68))];a=M.P(100,48);k=ease((t-1.05)/.6);q=mix((a[0],-2.5,a[2]),(0,-6.6,.1),k);camh(q,(q[0],0,q[2]),25,t,.008+.03*M.bump(t))
    return u
def e_count():
    daysky((.42,.40,.52));lawn((.38,.33,.20));c=trump((0,.35,0),0,'open');D=sweat(c);A=[(nat(n,(x,y,0),0,'flat'),x,y) for n,x,y in(('mex',-1.0,1.9),('ind',1.0,1.9),('jpn',-.45,2.5),('bra',.5,2.5),('ger',-1.7,2.7),('can',1.7,2.7),('chn',0,3.3))];r=random.Random(3);B=[(pawn(r.choice('rwgkyos'),(r.uniform(-7,7),r.uniform(4,15),0),2.),r.random()*6) for _ in range(185)];T=big('192 VS 1',(0,.9,2.70),.48,RG())
    def u(p,t): c.pose(la=(.5,.5),ra=(.5,.5),le=1.3,re=1.3,brow=.5,look=(1.*sin(t*6),0),head=(0,0,.35*sin(t*6)));c.idle(1.);drip(D,t);[(a.pose(la=(.3,.5),ra=(.3,.5),le=1.7,re=1.7,brow=-.5,lean=.06),a.idle(1.)) for a,_,_ in A];[setattr(o.location,'z',.10*abs(sin(t*8+f))) for o,f in B];grow(T,t,.08);camh(mix((0,-1.5,1.45),(0,-2.6,2.0),ease(p)),(0,1.1,1.50),25,t,.012)
    return u
# ================================================================ MONEY + BASES
def f_money():
    """true to scale: 954 against 1,933 billion dollars a year"""
    W_((.02,.03,.055),.7);floor((.10,.12,.18),.5);b=mat('bil2',(.12,.42,.20),.7,noise=14);w=mat('bnd',(.85,.82,.70),.8);S_=[]
    for x,n in((-.62,10),(.62,20)):
        for i in range(n): e=emp((x+.02*sin(i*2.3),.9,.055+.105*i),None,(0,0,.05*sin(i*1.7)));box((0,0,0),(.86,.46,.095),b,e,bev=.012);box((0,0,0),(.16,.47,.100),w,e,bev=.004);S_.append((e,.03+.032*i))
    T=[big('USA',(-.62,.6,1.62),.24,BL()),big('$954B',(-.62,.6,1.32),.24,BL()),big('REST',(.62,.6,2.72),.24,RG()),big('$1,933B',(.62,.6,2.42),.24,RG())];X=big('x2',(-.62,.3,2.35),.55,Y_(2.4));light((-1.8,-2.8,3.4),(0,1,1.2),330,.5,WARM);light((2.4,-2,2.4),(.4,1,.8),150,.5,(.5,.7,1))
    def u(p,t): [setattr(e,'scale',(pops(t,d,14),)*3) for e,d in S_];[grow(o,t,d) for o,d in zip(T,(.30,.36,.68,.74))];grow(X,t,.88);camh(mix((.4,-2.2,.7),(0,-2.75,1.45),ease(t/.8)),(0,.8,mix(.7,1.42,ease(t/.8))),25,t,.008)
    return u
BAS=[(10,50),(8,49.4),(11.5,49.6),(12.5,42),(15,37.4),(-1,52.4),(-4.6,55.5),(-6.3,36.6),(35,37),(27,39),(23.5,45),(20,52),(139.4,35.7),(127.8,26.4),(132,34),(141.4,40.7),(127,37),(128.6,35.9),(121,15),(130.9,-12.4),(133.9,-23.8),(43.1,11.5),(51.3,25.1),(50.6,26.1),(48,29.2),(54.6,24.3),(36.6,31.8),(-75.1,19.9),(-79.8,14),(-68.8,76.5),(-22.6,64),(18,59),(26,60),(145,13.5),(72.4,-7.3),(9,56),(5,52),(46,24),(-87.6,14.4),(103.8,1.3)]
def f_bases():
    M=Map([(0,{U_:US,'*':(120,52,44)}),(2.32,{U_:US,'*':RD})]);Q=[(pin(M.P(lo,la,0),BL(),1.25),.10+.035*i) for i,(lo,la) in enumerate(BAS)];rg=[(tor(M.P(lo,la,-.05),.11,.014,RG(),None,(pi/2,0,0)),i) for i,(lo,la) in enumerate(BAS[::2])];T=big('750 BASES',(.1,-.12,M.h/2+.34),.60,BL());X=big('SURROUNDED',(.1,-.12,-M.h/2-.44),.48,RG())
    def u(p,t): M.set(t);[grow(e,t,d,1.25,8) for e,d in Q];[setattr(o,'scale',((pops(t,2.32+.01*i,8)*(1.0+.18*sin(t*16)) if t>2.32 else .001),)*3) for o,i in rg];grow(T,t,1.15);X.scale=(.001,)*3;k=ease(t/1.7);a=M.P(24,44);camh(mix((a[0],-2.0,a[2]),(.1,-6.3,.0),k),mix((a[0],0,a[2]),(.1,0,.0),k),25,t,.008+.04*M.bump(t))
    return u
# ================================================================ STRATEGY
def g_plan():
    M=Map([(0,{U_:US,'*':RD})],w=6.,W=2400,y=1.6);c=trump((-.42,.35,-1.30),.25,'smirk');s=emp((0,-.02,-.30),c.elb[1]);cap((0,0,0),(0,-.10,-.75),.014,OAK(),s);T=big('THE STRATEGY',(0,.3,1.42),.30,Y_(2.2));light((0,-2,1.6),(0,.4,.3),110,.4,(1,.93,.82))
    def u(p,t): c.pose(ra=(1.35+.10*sin(t*14),1.05),re=.15,la=(.3,.3),le=1.0,lid=.3,brow=-.25);c.idle(1.);c.root.location.z=-1.30;grow(T,t,.05);camh((.25,-2.0,.25),(0,.4,.42),25,t,.008)
    return u
def g_neigh():
    S0={U_:US,'*':RD};M=Map([(0,S0),(1.02,hx(['Greenland'],US,S0)),(1.62,hx(['Greenland','Canada'],US,S0)),(2.07,hx(['Greenland','Canada','Mexico'],US,S0))],NA,4.4,3000);m=mat('arw',(.75,.86,1),.4,emit=2.4);a=M.P(-98,40);R=[(arrow(a,M.P(*q),m,.022),d) for q,d in(((-44,71),.55),((-104,57),1.18),((-102,23.5),1.65))];N=[M.lab(s,lo,la,.42,Y_(2.4),-.16,.02) for s,lo,la in(('1',-41,74.5),('2',-112,63),('3',-117,20))];L=[M.lab(s,lo,la,z) for s,lo,la,z in(('GREENLAND',-41,71.5,.14),('CANADA',-104,56.5,.20),('MEXICO',-102,22.5,.11))];c=mini(M,-96,33,.24)
    def u(p,t):
        M.set(t);c.pose(la=(1.4+.3*sin(t*11),.2),ra=(1.4-.3*sin(t*11),.2),le=1.,re=1.,lid=.25);c.idle(1.);[fly(*q,t,d) for q,d in R];[(grow(n,t,d),grow(l,t,d+.05)) for n,l,d in zip(N,L,(1.02,1.62,2.07))]
        k=ease(t/.7);l=ease((t-1.75)/.4);g=M.P(-66,62);h=M.P(-88,50);q=mix((a[0],-1.9,a[2]),(g[0],-3.2,g[2]),k);q=mix(q,(M.P(-80,0)[0],-4.0,h[2]),l);camh(q,(q[0],0,q[2]),25,t,.008+.03*M.bump(t))
    return u
def g_ice():
    W_((.30,.50,.80),1.,(.92,.88,.90));clouds(20,9,6,(.97,.97,.97));box((0,20,-.05),(60,60,.1),mat('snw',(.80,.86,.94),.8,noise=6),None,bev=0);[cyl((x,y,h/2-.1),h*.95,h,mat('mtn',(.30,.34,.42),.9,noise=3),None,v=7,r2=.02) for x,y,h in((-3.4,9,3.2),(0.6,11,4.),(4.2,9,2.8))];[cyl((x,y,h*.80),h*.30,h*.42,mat('snw2',(.92,.95,1),.8),None,v=7,r2=.02) for x,y,h in((-3.4,9,3.2),(0.6,11,4.),(4.2,9,2.8))]
    c=Char((-.42,.7,0),.1,'plain','grin',1.,suit=mat('lop',(.62,.60,.56),.95,noise=26));H=c.head;h=mat('vik',(.80,.56,.22),.6);hair(H,h,1);[sph((x,-.27+.8*x*x,.06-.10*(1-abs(x)*4)),(.075,.07,.13),h,H,seg=14) for x in(-.18,-.09,0,.09,.18)];tor((0,0,1.10),.21,.045,mat('lp2',(.16,.20,.34),.9),c.body)
    s=emp((.62,.85,0));w=mat('wool',(.92,.90,.84),.95);r=random.Random(4);sph((0,0,.52),(.27,.38,.25),w,s);[sph((.25*cos(a)*cos(b),.36*sin(a)*cos(b),.52+.24*sin(b)),(.10,)*3,w,s,seg=10) for a,b in[(r.random()*6.3,r.uniform(-.6,1.5)) for _ in range(42)]];hd=emp((0,-.42,.70),s);sph((0,0,0),(.12,.17,.14),mat('shf',(.05,.045,.045),.7),hd);sph((0,.05,.12),(.11,.10,.08),w,hd,seg=12);[(sph((d*.07,-.13,.05),(.035,.03,.04),WHT(),hd,seg=10),sph((d*.07,-.158,.05),(.016,.012,.02),BLK(),hd,seg=8),sph((d*.16,.02,.03),(.08,.03,.035),mat('shf'),hd,seg=10)) for d in(-1,1)];[cap((x,y,.34),(x,y,.04),.045,mat('shf'),s) for x in(-.13,.13) for y in(-.2,.2)]
    light((-4,-4,6),(0,1,1),750,.7,(1,.92,.80));light((3,-3,3),(0,1,1),160,1,(.6,.8,1));T=[big('ICELAND',(0,.5,2.72),.38,mat('dkb',(.01,.04,.16),.5)),big('ARMY: 0',(0,.5,2.32),.36,mat('dkr',(.55,.01,.01),.5))]
    def u(p,t): c.pose(ra=(2.7+.35*sin(t*12),.15),re=.4,la=(.2,.2),head=(0,.08*sin(t*4),0));c.idle(1.);hd.rotation_euler=(.12*sin(t*5),0,.3*sin(t*2));s.location.z=.05*abs(sin(t*7));grow(T[0],t,.10);grow(T[1],t,1.15);camh(mix((.4,-2.3,1.0),(0,-2.35,1.45),ease(p)),(.05,.8,1.38),25,t,.010)
    return u
# ================================================================ IT GETS UGLY
WON=['Greenland','Canada','Mexico','Iceland']
def h_eur():
    M=Map([(0,hx(['Iceland'],US,{U_:US,'*':RD}))],(-26,48,33,72),4.2,2800);T=big('NUKES',(M.P(3,0)[0],-.16,M.P(0,52)[2]+1.12),.44,Y_(2.4),.03);K=[]
    for lo,la in((2.4,46.8),(-1.8,53.)): e=emp(M.P(lo,la,-.12));cyl((0,0,0),.20,.05,mat('nky2',(1,.75,.05),.5,emit=1.2),e,(pi/2,0,0),v=32);[lathe([(.05,-.001),(.05,.001)],BLK(),e) for _ in()];[cyl((.095*cos(a),-.035,.095*sin(a)),.055,.02,BLK(),e,(pi/2,0,0),v=16) for a in(pi/2,pi/2+2.09,pi/2+4.19)];sph((0,-.035,0),(.025,.02,.025),BLK(),e,seg=10);K.append(e)
    L=[M.lab('FRANCE',2.4,43.9,.13),M.lab('UK',-1.8,56.6,.13)];W2=M.lab('ICELAND',-18.6,66.9,.10)
    def u(p,t): [grow(e,t,1.42+.12*i,1.+.06*sin(t*10)) for i,e in enumerate(K)];[grow(o,t,1.5+.12*i) for i,o in enumerate(L)];grow(T,t,1.42);a=M.P(-14,62);b=M.P(4,52);k=ease(t/1.2);q=mix((a[0],-1.7,a[2]),(b[0],-2.6,b[2]+.08),k);camh(q,(q[0],0,q[2]),25,t,.008+.03*math.exp(-abs(t-1.45)*10))
    return u
def h_ind():
    W_((.20,.24,.40),1.,(1.,.66,.36));box((0,30,-.05),(120,90,.1),mat('gnd2',(.42,.28,.14),.95,noise=2),None,bev=0);A=[(nat('ind',(x,y,0),0,m),x,y) for x,y,m in((0,.55,'grin'),(-.72,1.1,'smirk'),(.72,1.1,'grin'))];r=random.Random(6);B=[(pawn(r.choice('owgyso'),(-14+.62*i+.31*(j%2),2.+.75*j,0),2.1),r.random()*6) for j in range(24) for i in range(46) if abs(-14+.62*i)<2.2+.62*j];T=[big('INDIA',(0,1.2,3.02),.34,WE(1.8)),big('1,400,000,000',(0,1.2,2.66),.30)];light((-5,-3,6),(0,2,1),900,.8,(1,.84,.60));light((4,-3,3),(0,1,1),200,.8,(.5,.65,1))
    def u(p,t): [(a.pose(la=(2.8+.15*sin(t*9+i),.40),ra=(2.8-.15*sin(t*9+i),.40),le=.3,re=.3),a.idle(1.)) for i,(a,_,_) in enumerate(A)];[setattr(o.location,'z',.14*abs(sin(t*7+f))) for o,f in B];grow(T[0],t,.05);grow(T[1],t,.65);camh(mix((0,-1.6,1.4),(0,-2.6,2.5),ease(t/2.)),(0,2.0,1.48),25,t,.010)
    return u
def h_rus():
    M=Map([(0,{U_:US,'*':(110,44,38),'Russia':RD})],(18,190,40,78),6.4,3000);S_=[]
    for i in range(12): x=M.P(27+13.9*i,60)[0];S_.append(box((x,-.03,0),(.014,.02,M.h),WE(1.3),None,bev=0))
    C_k=[]
    for i in range(11):
        x,_,z=M.P(34+13.9*i,64 if i%2 else 57,-.12);e=emp((x,-.12,z));cyl((0,0,0),.15,.05,WE(.7),e,(pi/2,0,0),v=28);tor((0,-.02,0),.15,.02,BLK(),e,(pi/2,0,0));a=2*pi*((i+3)%12)/12;cap((0,-.04,0),(.09*sin(a),-.04,.09*cos(a)),.012,BLK(),e);cap((0,-.04,0),(0,-.04,.12),.008,BLK(),e);C_k.append(e)
    T=big('11 TIME ZONES',(0,-.14,M.h/2+.24),.28,Y_(2.2))
    def u(p,t): [setattr(o,'scale',(1,1,pops(t,.45+.05*i,8))) for i,o in enumerate(S_)];[grow(e,t,.5+.07*i) for i,e in enumerate(C_k)];x=mix(-2.1,2.0,ease(p));T.location.x=x;grow(T,t,.62);camh((x,-3.1,.25),(x,0,.25),25,t,.006)
    return u
# ================================================================ FINAL BOSS
def i_china():
    S0={U_:US,'*':US,'China':RD};M=Map([(0,{U_:US,'*':RD}),(.30,S0)]);L=M.lab('CHINA',103,35.5,.20);bg=emp((0,-.3,0));fr=box((0,0,0),(1.7,.03,.15),BLK(),bg,bev=.02);hb=emp((-.81,-.03,0),bg);box((.81,0,0),(1.62,.03,.10),RG(),hb,bev=0);T=text('FINAL BOSS',(0,-.02,.17),.20,Y_(2.2),bg,ext=.01);r=[tor(M.P(103,36,-.05),.45+.18*i,.012,RG(),None,(pi/2,0,0)) for i in range(2)]
    def u(p,t): M.set(t);grow(L,t,.70);k=ease((t-.45)/.6);a=M.P(103,36);q=mix((0,-6.4,0),(a[0],-2.6,a[2]+.25),k);bg.location=(a[0],-.3,a[2]+1.12);bg.scale=(pops(t,1.27,8),)*3;hb.scale=(max(.001,ease((t-1.4)/.5)),1,1);[setattr(o,'scale',(pops(t,.8)*(1+.10*sin(t*9+i)),)*3) for i,o in enumerate(r)];camh(q,(q[0],0,q[2]),25,t,.008+.04*M.bump(t)+.03*math.exp(-abs(t-1.35)*10))
    return u
def ship(p,k=1.):
    """generic grey warship, bow toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('shg',(.42,.46,.50),.55);d=mat('shd',(.20,.22,.25),.7);me=bpy.data.meshes.new('sh');V=[(-.20,1.5,0),(.20,1.5,0),(.20,-.8,0),(0,-1.5,0),(-.20,-.8,0),(-.30,1.55,.34),(.30,1.55,.34),(.30,-.8,.36),(0,-1.9,.46),(-.30,-.8,.36)];me.from_pydata(V,[],[(4,3,2,1,0),(5,6,7,8,9)][:1]+[(9,8,7,6,5),(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9)]);me.materials.append(m);o=bpy.data.objects.new('sh',me);lib.S.collection.objects.link(o);o.parent=e;bxs([(0,.25,.58,.42,1.0,.46),(0,.0,.92,.30,.42,.26),(0,.75,.86,.24,.34,.22)],m,e);bxs([(0,-.262,.70,.34,.02,.07)],BLK(),e);cap((0,.05,1.0),(0,.05,1.55),.025,d,e);sph((0,.05,1.32),(.10,.10,.07),d,e,seg=12);cyl((0,-.75,.44),.13,.10,d,e);cap((0,-.80,.48),(0,-1.15,.56),.022,d,e);return e
def i_fleet():
    W_((.24,.34,.52),1.,(.95,.62,.42));w=Sea(cy=9,w=44,d=44,amp=.10);F=[(ship(None,.8),x,y) for x,y in[(0,1.6),(-1.1,3.0),(1.1,3.0),(-2.2,4.6),(0,4.6),(2.2,4.6),(-3.4,6.6),(-1.2,6.6),(1.2,6.6),(3.4,6.6),(-4.6,9),(-2.3,9),(0,9),(2.3,9),(4.6,9)]];T=[big('2,000,000',(0,3.2,3.55),.58,WE(1.8)),big('MOST WARSHIPS',(0,3.2,3.55),.42,RG())];light((-5,-4,7),(0,4,1),1100,.8,(1,.84,.64));light((4,-3,3),(0,3,1),260,1,(.5,.7,1))
    def u(p,t): w.set(t);[(setattr(o,'location',(x,y-.45*t,.02+w.h(x,y-.45*t,t))),setattr(o,'rotation_euler',(.03*sin(t*1.8+x),.04*sin(t*1.5+y),0))) for o,x,y in F];grow(T[1],t,.10);T[0].scale=(.001,)*3;camh(mix((.6,-2.0,1.1),(0,-2.4,1.8),ease(p)),(0,3.,1.45),25,t,.02)
    return u
def i_troops():
    W_((.10,.13,.20),1.,(.80,.42,.30));box((0,30,-.05),(120,90,.1),mat('gnd',(.20,.17,.12),.95,noise=2),None,bev=0);A=[soldier((x,y,0),0,'flat',2) for x,y in((-.62,.8),(.62,.8),(0,.45))];[pawn('u',(-14+.62*i+.31*(j%2),2.+.75*j,0),2.1) for j in range(22) for i in range(46) if abs(-14+.62*i)<2.2+.62*j];T=big('2,000,000',(0,1.4,2.62),.40,RG());light((-5,-3,6),(0,2,1),900,.8,(1,.74,.56));light((4,-3,3),(0,1,1),200,.8,(.5,.65,1))
    def u(p,t): [(a.walk(t,1.9,.45,lean=0),setattr(a.root.location,'z',.03*abs(sin(t*12)))) for a in A];grow(T,t,.05);camh(mix((0,-1.7,1.3),(0,-2.4,1.9),ease(p)),(0,1.6,1.42),25,t,.012)
    return u
# ================================================================ HOLD IT, RESULT
def k_army():
    u0=old.j_army()
    return lambda p,t:u0(p,t)
def k_bars(): return old.j_bars()
def k_bruh():
    u0=old.j_math();return u0
def m_guess(): return old.m_guess()
def n_nobody():
    ring_();c=trump((-.62,.7,0),.2,'flat',.95);w=World((.64,.9,0),-.2,.56,'flat');T=big('NOBODY',(0,.4,2.74),.46,RG());D=sweat(c)
    def u(p,t): k=ease((t-.25)/.25);b=.06*sin(t*5);c.pose(la=(.75*k,.65*k),ra=(.75*k,.65*k),le=1.1*k+.1,re=1.1*k+.1,brow=.35,browz=.02*k,head=(0,.14*k+b,0),lid=.2,look=(.7,0));c.idle(1.);c.mouth('sad');drip(D,t);w.pose(la=(1.0*k,.9),ra=(1.0*k,.9),le=.8,re=.8,brow=.35,rot=(0,-.10*k,0),look=(-.9,0));w.mouth('sad');w.bob(t,3);grow(T,t,.04);camh(mix((.2,-2.9,1.5),(0,-2.35,1.55),ease(p)),(0,.5,1.55),25,t,.008)
    return u
def n_ocean():
    u0=old.d_globe()
    return lambda p,t:u0(p,t+.12)
# ================================================================ SERIOUS: WHAT IT WOULD COST
def o_ww2():
    """100 people, three of them fade away: the real share of World War Two"""
    W_((.008,.010,.018),.4);floor((.045,.05,.065),.6);G_=[];X=(23,56,78)
    for i in range(100): x,y=-.99+.22*(i%10),.1+.30*(i//10);G_.append((pawn('w',(x,y,0),.52),i))
    g=mat('gho',(.10,.11,.14),.8);q=[]
    for o,i in G_:
        if i in X: o.data=o.data.copy();o.data.materials.clear();m=mat('fd%d'%i,(1,.62,.25),.5,emit=1.);o.data.materials.append(m);q.append((o,m,light((o.location.x,o.location.y,2.2),tuple(o.location),260,.05,(1,.62,.25),'SPOT',.20)))
    T=[big('3 OUT OF 100',(0,3.6,2.42),.46,WE(1.4)),big('240 MILLION PEOPLE',(0,3.6,1.86),.32,WE(1.4))];S_=light((-1.8,-2.4,4.),(0,1.4,0),260,.6,(.8,.86,1))
    def u(p,t):
        for j,(o,m,l) in enumerate(q): k=ease((t-2.5-.3*j)/.9);emis(m,1.3*ease((t-.9)/.5)*(1-k));l.data.energy=90*ease((t-.9)/.5)*(1-k);o.scale=(.52*(1-.999*k),.52*(1-.999*k),.52*(1-.6*k))
        S_.data.energy=260*(1-.55*ease((t-1.)/1.));T[0].scale=(pops(t,1.15,3),)*3;T[1].scale=(pops(t,2.05,3),)*3;camh(mix((.25,-2.3,2.1),(0,-2.05,2.0),ease(p)),(0,1.6,.55),25,t,.002)
    return u
def o_nuke():
    u0=old.o_dark();return lambda p,t:u0(p,t+.55)
# ================================================================ ONE COUNTRY
def p_one():
    A=sorted({n for n,_ in geo.GEO['world']});r=random.Random(5);r.shuffle(A);PAL=[(206,60,46),(52,110,220),(60,150,80),(226,140,40),(140,80,190),(60,170,180)];b=lambda k:{**{n:PAL[i%6] for i,n in enumerate(A)},**{n:GD for n in A[:k]}}
    M=Map([(0,b(0))]+[(.35+.11*i,b(round((i+1)*len(A)/8))) for i in range(8)]);T=big('1 COUNTRY',(0,-.12,M.h/2+.40),.66,Y_(2.3))
    def u(p,t): M.set(t);grow(T,t,1.28);camh(mix((-.5,-4.0,.1),(0,-6.2,.1),ease(p)),mix((-.5,0,.1),(0,0,.1),ease(p)),25,t,.006+.02*M.bump(t))
    return u
def p_pass():
    desk_();P=[];cl=[(.45,.03,.04),(.03,.09,.32),(.03,.25,.12),(.10,.10,.11),(.35,.10,.30)]
    def pas(col,g,s='PASSPORT'): e=emp();box((0,0,0),(.62,.86,.035),mat('ps%d'%int(sum(col)*100),col,.55),e,bev=.03);text(s,(0,-.24,.022),.085,g,e,(0,0,0),.003);tor((0,.08,.020),.14,.010,g,e);tor((0,.08,.020),.07,.008,g,e);[cap((-.14*cos(a),.08-.14*sin(a),.02),(.14*cos(a),.08+.14*sin(a),.02),.006,g,e) for a in(0,pi/3,2*pi/3)];return e
    for i,c in enumerate(cl): e=pas(c,G());P.append((e,(-.72+.36*i,.55-.25*(i%2),.03+.04*i),.5*(i-2)/2))
    B=pas((.55,.34,.04),WE(1.4),'EARTH');B.scale=(1.35,)*3;light((0,-1.,2.2),(0,.2,0),50,.4,(1,.94,.84))
    def u(p,t):
        k=ease((t-.12)/.2)
        for e,q,a in P: e.location=(q[0]*(1+2.6*k),q[1]+.4*k,q[2]);e.rotation_euler=(0,0,a+k)
        B.location=(0,.15,.12+2.2*(1-k));B.rotation_euler=(0,0,.5*(1-k));camh(mix((.2,-1.5,1.9),(0,-1.25,1.75),p),(0,.18,.05),27,t,.004+.05*math.exp(-abs(t-.32)*12))
    return u
def p_free():
    daysky();lawn();N=[('can',-.95,.9),('jpn',-.33,.6),('nga',.33,.6),('bra',.95,.9),('ger',-1.3,1.9),('ind',0,1.8),('mex',1.35,1.9)];A=[nat(n,(x,y,0),0,'grin') for n,x,y in N];F=Conf(60,3,.6);po=[(cap((x,2.7,0),(x,2.7,1.0),.05,WHT()),) for x in(-2.4,-1.6,1.6,2.4)];g_=mat('dgr',(.01,.13,.03),.5);T=big('NO BORDERS',(0,.6,2.66),.36,g_);T2=big('NO MORE WARS',(0,.6,2.66),.31,g_)
    def u(p,t): F(t);[(a.pose(la=(2.8+.15*sin(t*8),.42),ra=(2.8-.15*sin(t*8),.42),le=.3,re=.3,head=(0,.1*sin(t*8+i),0)),a.idle(1.),setattr(a.root.location,'z',.09*abs(sin(t*8+i*.8)))) for i,a in enumerate(A)];(grow(T,t,.02),setattr(T2,'scale',(.001,)*3)) if t<.75 else (grow(T2,t,.78),setattr(T,'scale',(.001,)*3));camh(mix((.6,-2.4,1.2),(-.2,-2.55,1.5),ease(p)),(0,.9,1.42),25,t,.010)
    return u
def q_evil():
    """a faceless ruler: only an empty throne, a crown and eyes that watch"""
    W_((.005,.005,.008),.3);floor((.05,.045,.05),.35);th=throne(1.05);th.location=(0,1.7,0);cr=emp((0,1.55,.80));g=mat('crg',(1,.62,.16),.22,1);cyl((0,0,.06),.25,.13,g,cr,bev=.01);[(cyl((.235*cos(a),.235*sin(a),.21),.055,.20,g,cr,v=8,r2=.004),sph((.235*cos(a),.235*sin(a),.33),.032,RED(),cr,seg=10)) for a in[2*pi*i/8 for i in range(8)]]
    E_=[eye_(None,.42) for _ in range(6)]
    for (e,i),(x,z) in zip(E_,((-1.05,1.6),(1.05,1.6),(-.9,2.5),(.9,2.5),(-1.15,.8),(1.15,.8))): e.location=(x,3.,z)
    L=light((0,2.9,3.4),(0,1.4,1.),260,.2,(1,.16,.08),'SPOT',1.0);light((-2.5,.6,2.5),(0,1.6,1.2),120,.2,(.5,.6,1));light((0,-2,2.6),(0,3,1.6),130,.6,(1,.5,.4));T=big('EVIL?',(0,.9,3.0),.46,RG())
    def u(p,t): cr.rotation_euler=(0,.03*sin(t*3),.5*t);cr.location.z=.98+.05*sin(t*2);[setattr(i,'location',(.12*sin(t*1.6+j),0,.03*cos(t*2))) for j,(e,i) in enumerate(E_)];L.data.energy=620*(.7+.3*sin(t*5));grow(T,t,1.95);camh(mix((0,-2.6,1.0),(0,-1.1,1.15),ease(p)),(0,1.7,mix(1.55,1.70,p)),25,t,.006)
    return u
def q_run():
    M=Map([(0,{U_:(150,24,18),'*':(150,24,18)})],em=.22,sea=(8,12,22));o=pawn('w',(0,0,0),.36);S_=light((0,-2,0),(0,0,0),60,.05,(1,.95,.8),'SPOT',.30);T=big('NO EXIT',(0,-.14,0),.36,RG());Q=[(-95,42),(-55,-12),(20,8),(38,52),(105,34),(134,-24)];K=[M.P(*q,-.06) for q in Q]
    def u(p,t): f=min(4.999,max(0,t*3.3));i=int(f);k=ease(f-i);x=mix(K[i],K[i+1],k);o.location=(x[0],x[1]-.18*sin(pi*k),x[2]);o.rotation_euler=(0,.35*sin(t*22),0);S_.location=(x[0]*.8,-2.4,x[2]+.4);aim(S_,x);T.location=(0,-.14,M.h/2+.34);grow(T,t,.55,1.7);camh(mix((-1.2,-3.0,.1),(0,-6.0,.12),ease(t/.9)),mix((-1.2,0,.1),(0,0,.12),ease(t/.9)),25,t,.010)
    return u
def r_end():
    W_((.02,.03,.055),.7);floor((.12,.16,.26),.5);w=World((0,1.2,.55),0,.72,'smirk');B=[]
    for x,s,col in((-.52,'YES',(.05,.45,.16)),(.52,'NO',(.62,.04,.04))): e=emp((x,-.05,.30));cyl((0,0,-.12),.42,.14,DST(),e,(0,0,0),bev=.03);b=emp((0,0,0),e);cyl((0,0,.04),.34,.18,mat('b'+s,col,.3,emit=.6),b,bev=.05);tx=text(s,(-x*.17,-.46,.30),.26,WE(2),e,ext=.01);B.append((e,b))
    T=big('WOULD YOU?',(0,.5,2.78),.36);light((-1.8,-2.8,3.6),(0,.6,1.),330,.5,WARM);light((2.4,-2,2.4),(0,.6,1.),170,.5,(.5,.7,1))
    def u(p,t): [setattr(b.location,'z',-.09*max(0,sin(t*7+i*pi))) for i,(e,b) in enumerate(B)];[setattr(e,'scale',(pops(t,.85+.36*i,9) if t<3 else 1,)*3) for i,(e,b) in enumerate(B)];w.pose(la=(.8,.6),ra=(.8,.6),le=.9,re=.9,look=(.9*sin(t*3.4),-.5),brow=.2,rot=(0,.10*sin(t*3.4),0));w.bob(t,4);grow(T,t,.10);k=ease((t-2.6)/.3);camh(mix((.3,-2.9,1.5),(0,-2.5,1.6),ease(p)),(0,.6,1.45),25,t,.008)
    return u
CUTS=[(0,a_hook,'cut'),(1.88,a_zoom,'whip'),(3.36,b_note,'cut'),(6.05,c_canada,'whip'),(9.98,c_green,'cut'),(11.48,c_war,'whip'),(13.94,d_nato,'cut'),(18.14,d_red,'zoom'),(19.98,e_join,'cut'),(22.38,e_count,'whip'),(24.48,f_money,'cut'),(26.62,f_bases,'zoom'),(30.10,g_plan,'whip'),(30.76,g_neigh,'cut'),(33.42,g_ice,'whip'),(36.08,h_eur,'cut'),(38.14,h_ind,'whip'),(40.65,h_rus,'cut'),(42.86,i_china,'zoom'),(45.10,i_troops,'cut'),(46.26,i_fleet,'cut'),(48.10,k_army,'whip'),(51.30,k_bars,'cut'),(53.55,k_bruh,'zoom'),(54.44,m_guess,'cut'),(56.62,n_nobody,'cut'),(58.62,n_ocean,'whip'),(61.14,o_ww2,'black'),(65.42,o_nuke,'cut'),(67.32,p_one,'black'),(69.42,p_pass,'cut'),(70.36,p_free,'whip'),(73.30,q_evil,'black'),(76.00,q_run,'cut'),(77.74,r_end,'whip')]
END=81.0
