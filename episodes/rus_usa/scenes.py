"""Who would win, part 2: Russia attacks the USA (scenario). World map as the main stage.
Russia is a cartoon bear (no real leader, because of the ongoing war); Trump as a friendly caricature without quotes; the nuclear part is serious and without figures."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('usw2',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../us_world2/scenes.py'));w2=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(w2)
globals().update({k:v for k,v in vars(w2).items() if not k.startswith('__')})
RU='Russia';OR=(240,140,40);NN=[n for n in NATO if n!='Greenland']
def bear(loc,rz=0,mood='flat',scale=1.05):
    """Russia: brown bear with fur hat and white-blue-red stripes"""
    f=mat('bfu',(.42,.205,.075),.95,noise=22);c=Char(loc,rz,'plain',mood,scale,suit=f);H=c.head;m2=mat('bmz',(.80,.58,.34),.9,noise=18)
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,q in enumerate(o.data.materials):
                if q and q.name=='skin': o.data.materials[i]=f
    [band(c,a,b,JM(k,C_[k])) for (a,b),k in zip(((.92,1.13),(.71,.92),(.50,.71)),'wbr')]
    for o in list(H.children):                                   # no human nose and ears under the fur
        if o.type=='MESH' and ((Vector(o.location)-Vector((0,-.35,.29))).length<.01 or abs(abs(o.location.x)-.345)<.002): o.hide_render=True;o.scale=(.001,)*3
    sph((0,-.25,.195),(.225,.185,.165),m2,H,seg=32);sph((0,-.425,.285),(.088,.052,.060),BLK(),H,seg=20);sph((.025,-.468,.305),(.022,.010,.012),mat('glint',(1,1,1),.2,emit=1.5),H,seg=8)
    for v in c.mo.values():
        for o in v: o.location.y-=.135
    sph((0,-.10,.78),(.23,.165,.27),m2,c.body,seg=8) if 0 else None
    [(sph((d*.285,.02,.79),(.135,.075,.135),f,H,seg=24),sph((d*.285,-.045,.79),(.080,.030,.080),m2,H,seg=18)) for d in(-1,1)]
    h=mat('ush_',(.075,.070,.075),.98,noise=30);cyl((0,.03,.69),.265,.22,h,H,r2=.235,bev=.07);box((0,-.255,.690),(.40,.11,.20),h,H,bev=.05,rot=(-.12,0,0));star((0,-.322,.70),.07,JM('r',REDC),H,(-.12,0,0));return c
def PMap(stages,b,**k):
    """map whose window may cross the date line (longitudes beyond 180)"""
    o=geo.GEO['world'];geo.GEO['world']=[(n,[(x+360 if max(q[0] for q in r)<b[0] else x,y) for x,y in r]) for n,r in o]
    try: return Map(stages,b,**k)
    finally: geo.GEO['world']=o
def cross(p,k=.5):
    e=emp(p);m=mat('xrd',(.95,.03,.02),.35,emit=1.6);[cap((-k*d,0,k),(k*d,0,-k),k*.16,m,e) for d in(-1,1)];return e
PB=(55,305,8,78)
# ================================================================ HOOK
def a_face():
    M=PMap([(0,{RU:RD,U_:US,'*':DK})],PB,w=7.,W=2600,y=1.8);c=trump((.60,.4,-1.35),-1.0,'flat');b=bear((-.60,.4,-1.35),1.0,'flat');T=big('RUSSIA VS USA',(0,.2,1.36),.235,Y_(2.2));light((0,-2,1.6),(0,.4,.3),130,.4,(1,.93,.82))
    def u(p,t): k=ease(t/.3);[(q.pose(la=(.6,.45),ra=(.6,.45),le=1.5,re=1.5,brow=-.6,lid=.25,lean=.16*k),q.idle(1.),setattr(q.root.location,'x',s*(1.3-.70*k))) for q,s in((c,1),(b,-1))];grow(T,t,.22);camh(mix((.25,-2.3,.2),(0,-1.95,.36),ease(p)),(0,.4,mix(.38,.46,p)),25,t,.012+.05*math.exp(-abs(t-.3)*12))
    return u
def a_map():
    M=PMap([(0,{RU:RD,U_:US,'*':DK})],PB,w=6.);L=[M.lab('RUSSIA',105,63,.42),M.lab('USA',259,39.5,.38)]
    def u(p,t): [grow(o,t,d) for o,d in zip(L,(.05,.18))];x,_,z=M.P(190,60);k=ease(t/.8);camh(mix((x,-2.0,z),(0,-7.0,.05),k),mix((x,0,z),(0,0,.05),k),25,t,.010)
    return u
# ================================================================ NEIGHBOURS + CAUSE
def c_neigh():
    M=PMap([(0,{RU:RD,U_:US,'*':DK})],(150,235,48,76),w=5.,W=3400);L=[M.lab('RUSSIA',176,66.6,.17),M.lab('ALASKA',205,65.2,.17)];r=tor(M.P(191.1,65.8,-.05),.13,.014,Y_(2.4),None,(pi/2,0,0))
    def u(p,t): [grow(o,t,d) for o,d in zip(L,(.35,.60))];r.scale=(pops(t,1.0)*(1+.15*sin(t*14)),)*3;x,_,z=M.P(191,64);camh(mix((x,-4.4,z-.3),(x,-2.9,z),ease(p)),(x,0,mix(z-.2,z+.05,ease(p))),25,t,.008)
    return u
def isle(p,k=1.,seed=1):
    e=emp(p);e.scale=(k,)*3;r=random.Random(seed);m=mat('rck',(.24,.23,.22),.95,noise=5);s=mat('snw',(.80,.86,.94),.8,noise=6);sph((0,0,-.10),(.62,.50,.42),m,e,seg=20);[sph((r.uniform(-.45,.45),r.uniform(-.3,.3),r.uniform(-.1,.12)),(r.uniform(.15,.28),)*3,m,e,seg=9) for _ in range(9)];sph((0,0,.16),(.52,.42,.19),s,e,seg=28);return e
def c_isl():
    W_((.22,.34,.52),1.,(.86,.76,.68));w=Sea(cy=9,w=40,d=40,amp=.08);clouds(22,9,6,(.9,.88,.9));isle((-.66,1.6,0),1.,1);isle((.66,1.6,0),.95,4);b=bear((-.66,1.5,.32),.25,'smirk',.62);c=trump((.66,1.5,.30),-.25,'smirk',.62);T=[big('RUSSIA',(-.60,1.4,2.02),.22,RG()),big('USA',(.62,1.4,2.02),.22,BL()),big('UNDER 3 MILES',(0,1.4,2.44),.27,Y_(2.2))];light((-4,-4,6),(0,2,1),850,.8,(1,.88,.74));light((3,-3,2.5),(0,2,1),170,1,(.6,.75,1))
    def u(p,t): w.set(t);[(q.pose(**{a:(2.6+.35*sin(t*11+i),.15),o:(.2,.15)},head=(0,.06*sin(t*4+i),0)),q.idle(1.)) for i,(q,a,o) in enumerate(((b,'ra','la'),(c,'la','ra')))];[grow(o,t,d) for o,d in zip(T,(.05,.20,.85))];camh(mix((.4,-1.6,1.0),(0,-1.75,1.35),ease(p)),(0,1.6,1.38),25,t,.018)
    return u
def d_jets():
    W_((.20,.32,.55),1.,(.95,.74,.58));box((0,20,-1.2),(70,70,.1),mat('snw',(.80,.86,.94),.8,noise=6),None,bev=0);clouds(20,9,7,(.95,.90,.90));[cyl((x,y,h/2-1.2),h,h,mat('mtn',(.34,.38,.46),.9,noise=3),None,v=7,r2=.02) for x,y,h in((-4.6,13,3.6),(-1.,15,4.4),(3.6,13,3.8))];A=jet(None,.75);B=jet(None,.75);pf=[(sph((0,0,-9),(1,1,1),mat('puf',(.92,.90,.88),1),None,seg=14),random.Random(i)) for i in range(16)];T=big('OOPS.',(0,2.4,2.55),.46,Y_(2.2));light((-4,-5,7),(0,3,1),950,.8,(1,.88,.70));light((3,-3,1),(0,3,1),180,1,(.6,.8,1))
    def u(p,t):
        k=min(1,t/1.72);d=1.75*(1-k)+.42;A.location=(-d,3,1.5+.05*sin(t*5));A.rotation_euler=(0,.25*sin(t*2),pi/2);B.location=(d,3,1.5-.05*sin(t*5));B.rotation_euler=(0,-.25*sin(t*2),-pi/2);j=max(0,t-1.72);[hid(q,j>.10) for q in(A,B)]
        for o,r in pf: r.seed(id(o)%97+1);a,q,s=r.random()*6.3,r.uniform(.1,.7),r.uniform(.25,.5);o.location=(q*cos(a)*ease(j*4),2.6+q*.3,1.5+q*sin(a)*ease(j*4)+.12*j) if j>0 else (0,0,-9);o.scale=(max(.001,s*ease(j*7)*(1-.35*ease(j-.4))),)*3
        T.scale=(pops(t,2.35) if t>2.3 else .001,)*3;camh(mix((.5,-2.2,1.2),(0,-1.9,1.5),ease(p)),(0,3,1.55),25,t,.012+.07*math.exp(-abs(t-1.75)*9))
    return u
def d_fault():
    W_((.02,.03,.055),.7);floor((.12,.14,.20),.5);c=trump((.58,.7,0),-1.05,'open',1.);b=bear((-.58,.7,0),1.05,'open',1.);T=big('YOUR FAULT!',(0,.4,2.62),.34,RG());light((-1.8,-2.8,3.4),(0,.7,1.2),330,.5,WARM);light((2.4,-2,2.4),(0,.7,1.2),170,.5,(.5,.7,1))
    def u(p,t):
        a=1 if (t%.9)<.45 else 0
        for q,on in((b,a),(c,1-a)): q.pose(ra=(1.5+.10*sin(t*20)*on,-.05),re=.05,la=(.4,.4),le=1.4,brow=-.65,lean=.14*on,head=(.05*on,0,0));q.idle(1.);q.talk(t) if on else q.mouth('flat')
        grow(T,t,.85);camh(mix((.3,-2.8,1.5),(0,-2.1,1.55),ease(p)),(0,.6,1.56),25,t,.012)
    return u
# ================================================================ DAY ONE
def e_alaska():
    M=PMap([(0,{RU:RD,U_:US,'*':DK})],(140,250,40,76),w=5.4,W=3400);m=mat('arr',(1,.25,.12),.4,emit=2.6);R=[(arrow(M.P(*a),M.P(*b),m,.022),d) for a,b,d in(((165,64),(203,65),.35),((160,56),(204,60.5),.60))];L=[M.lab('RUSSIA',157,66.5,.24),M.lab('ALASKA',208,71.6,.20)];r=[tor(M.P(207,64.5,-.05),.34+.12*i,.014,Y_(2.4),None,(pi/2,0,0)) for i in range(2)]
    def u(p,t): [fly(*q,t,d) for q,d in R];[grow(o,t,d) for o,d in zip(L,(.05,1.0))];[setattr(o,'scale',(pops(t,1.05)*(1+.12*sin(t*13+i)),)*3) for i,o in enumerate(r)];a=M.P(180,61);b=M.P(200,63);camh(mix((a[0],-3.3,a[2]),(b[0],-2.7,b[2]),ease(p)),mix((a[0],0,a[2]),(b[0],0,b[2]),ease(p)),25,t,.010)
    return u
def snow(n=90,seed=2):
    r=random.Random(seed);m=mat('flk',(1,1,1),.8,emit=.6);A=[(sph((0,0,-9),(r.uniform(.012,.030),)*3,m,None,seg=6),r.uniform(-1.8,1.8),r.uniform(-1.0,3.),r.random(),r.uniform(.5,1.)) for _ in range(n)]
    def u(t,w=1.): [setattr(o,'location',(((x+w*t*s+1.8)%3.6)-1.8,y,3.4-3.6*((f+t*.55*s)%1))) for o,x,y,f,s in A]
    return u
def tundra():
    W_((.26,.34,.48),1.,(.72,.76,.84));box((0,20,-.05),(60,60,.1),mat('snw',(.80,.86,.94),.8,noise=6),None,bev=0);[cyl((x,y,h/2-.1),h,h,mat('mtn',(.34,.38,.46),.9,noise=3),None,v=7,r2=.02) for x,y,h in((-4.6,11,3.4),(0.6,13,4.6),(4.6,11,3.2))];light((-4,-4,6),(0,1,1),600,.8,(.86,.92,1));light((3,-3,3),(0,1,1),160,1,(1,.85,.7))
def e_cold():
    tundra();b=bear((-.25,.7,0),0,'sad');S_=snow();g=emp((.86,1.0,0));cap((0,0,0),(0,0,1.25),.035,OAK(),g);box((0,-.05,1.28),(.78,.05,.46),mat('sgn',(.05,.30,.13),.5),g,bev=.03);[text(s,(0,-.085,z),k,WE(1.3),g,ext=.003) for s,z,k in(('ROADS',1.36,.15),('ALMOST 0',1.16,.115))];T=big('FREEZING',(0,.5,2.72),.38,mat('ice',(.02,.12,.36),.4))
    def u(p,t): S_(t);j=.02*sin(t*46);b.pose(la=(1.25,-.38),ra=(1.25,-.38),le=1.6,re=1.6,brow=.5,head=(.06,j*2,0),look=(.8,0));b.idle(1.);b.root.location=(-.25+j,.7,0);b.mouth('grin' if sin(t*30)>0 else 'flat');grow(T,t,.35);camh(mix((.4,-2.2,1.2),(.08,-1.95,1.45),ease(p)),(.08,.8,1.50),25,t,.012)
    return u
# ================================================================ NATO
def f_nato():
    r=random.Random(3);N=[n for n in NN if n!='Canada'];r.shuffle(N);b=lambda k:hx(['Canada','Greenland']+N[:k],US,{'*':DK,RU:RD})
    M=Map([(0,{U_:US,RU:RD,'*':DK})]+[(1.55+.11*i,b(round((i+1)*len(N)/7))) for i in range(7)],(-140,75,18,79),5.,3000);T=big('NATO',(0,-.14,M.h/2+.34),.60,BL(),.03)
    def u(p,t): M.set(t);grow(T,t,1.6);k=ease(t/1.5);camh(mix((-.8,-3.2,.1),(0,-5.1,.15),k),mix((-.8,0,.1),(0,0,.15),k),25,t,.008+.03*M.bump(t))
    return u
def f_crowd():
    daysky((.42,.40,.52));lawn((.38,.33,.20));b=bear((0,.35,0),0,'open');D=sweat(b);t0=trump((-.72,1.35,0),.1,'flat');A=[t0]+[nat(n,(x,y,0),0,'flat') for n,x,y in(('can',.72,1.35),('ger',-1.4,2.1),('fra',1.4,2.1),('ita',0,2.3))];r=random.Random(3);B=[(pawn(r.choice('wbs'),(-2.6+.75*(i%8)+.2*(i//8),3.6+.9*(i//8),0),2.),r.random()*6) for i in range(27)];T=big('1 VS 32',(0,.9,2.74),.48,RG())
    def u(p,t): b.pose(la=(.5,.5),ra=(.5,.5),le=1.3,re=1.3,brow=.5,look=(sin(t*7),0),head=(0,0,.35*sin(t*7)));b.idle(1.);drip(D,t);[(a.pose(la=(.3,.5),ra=(.3,.5),le=1.7,re=1.7,brow=-.5),a.idle(1.)) for a in A];grow(T,t,.10);camh(mix((0,-1.45,1.5),(0,-2.5,1.9),ease(p)),(0,1.1,1.50),25,t,.012)
    return u
# ================================================================ WHO JOINS RUSSIA
def g_bel():
    M=Map([(0,hx(NN,US,{'*':DK,RU:RD})),(1.42,hx(NN,US,{'*':DK,RU:RD,'Belarus':OR}))],(2,62,42,66),4.6,3000);L=[M.lab('RUSSIA',47,57,.26),M.lab('BELARUS',28,53.4,.12)];Q=M.lab('MAYBE',28,59.8,.24,NV());Q.scale=(.001,)*3;q=big('WHO JOINS RUSSIA?',(M.P(32,54)[0],-.14,M.h/2-.32),.215,Y_(2.2))
    def u(p,t): M.set(t);grow(L[0],t,.1);grow(L[1],t,1.45);grow(q,t,.15);x,_,z=M.P(32,54);camh(mix((x+.3,-3.3,z+.2),(x-.1,-2.5,z+.22),ease(p)),(x,0,z+.22),25,t,.008+.03*M.bump(t))
    return u
def g_nk():
    M=Map([(0,{RU:RD,U_:US,'*':DK}),(.25,{RU:RD,'North Korea':OR,'*':DK})],(108,148,30,54),4.4,3000);L=[M.lab('NORTH KOREA',118.2,38.4,.125),M.lab('RUSSIA',134,49.5,.22)];x,_,z=M.P(127,40);e=emp((x,-.45,z+.68));box((0,0,0),(1.10,.02,.58),PAP(),e,bev=0,rot=(0,0,0));[text(s,(0,-.02,h),k,m,e,ext=.003) for s,h,k,m in(('DEAL 2024',.17,.12,BLK()),('ONLY IF RUSSIA',.0,.095,RED()),('IS ATTACKED',-.14,.095,RED()))]
    def u(p,t): M.set(t);[grow(o,t,d) for o,d in zip(L,(.3,.1))];e.scale=(pops(t,1.0,7),)*3;e.rotation_euler=(0,.05*sin(t*3),0);camh(mix((x,-3.0,z+.3),(x,-2.3,z+.22),ease(p)),(x,0,mix(z+.25,z+.22,p)),25,t,.008+.03*M.bump(t))
    return u
def g_chn():
    W_((.05,.07,.13),.8);floor((.18,.13,.10),.6);c=nat('chn',(0,1.15,0),0,'grin');G_=shades(c.head);k=emp((0,.45,0));box((0,0,.42),(1.9,.55,.84),OAK(),k,bev=.03);[box((-.95+.27*i+.135,-.12,2.02),(.27,.95,.05),mat('aw%d'%(i%2),(.75,.04,.03) if i%2 else (.92,.90,.86),.7),k,bev=.01,rot=(.28,0,0)) for i in range(7)];[cap((d*.92,.15,.8),(d*.92,.15,2.1),.03,OAK(),k) for d in(-1,1)];text('SALE',(0,-.30,.42),.30,WE(1.6),k,ext=.006);r=random.Random(3);[box((x,-.05,.94),(.22,.22,.2),mat('gd%d'%i,cc,.5),k,bev=.03) for i,(x,cc) in enumerate(((-.72,(.1,.3,.7)),(-.45,(.8,.5,.1)),(.48,(.1,.5,.25)),(.74,(.6,.1,.4))))]
    B=[(box((0,0,-9),(.20,.012,.09),BILL(),None,bev=0),r.uniform(-1.2,1.2),r.random(),r.uniform(2,6)) for _ in range(26)];L=[text(s,(d*.60,.35,2.52),.17,m,ext=.01) for s,d,m in(('RUSSIA',-1,RG()),('USA',1,BL()))];light((-1.8,-2.8,3.4),(0,.8,1.2),330,.5,WARM);light((2.4,-2,2.4),(0,.8,1.2),150,.5,(.6,.75,1));light((0,-1.6,1.3),(0,1.1,1.6),70,.4,(1,.92,.82))
    def u(p,t): G_.location=(0,0,.9*(1-ease((t-.9)/.3)));c.pose(la=(1.2+.3*sin(t*10),.15),ra=(1.2-.3*sin(t*10),.15),le=1.,re=1.,head=(0,.10*sin(t*5),0));c.idle(1.);[(setattr(o,'location',(x,.3,3.2-3.*((f+t*.4)%1)) if t>1.6 else (0,0,-9)),setattr(o,'rotation_euler',(t*w,f*6,t*w*.6))) for o,x,f,w in B];[grow(o,t,1.7+.15*i) for i,o in enumerate(L)];camh(mix((.4,-2.5,1.3),(0,-2.25,1.5),ease(p)),(0,.8,1.45),25,t,.010)
    return u
# ================================================================ NUMBERS
def h_sold():
    """one pawn = 100,000 soldiers: 13 against 33"""
    W_((.02,.03,.055),.7);floor((.12,.15,.22),.5);A=[]
    for i in range(13): A.append((pawn('r',(-.98+.22*(i%4),.2+.30*(i//4),0),.72),.55+.04*i))
    for i in range(33): A.append((pawn('b',(.16+.20*(i%5),.2+.30*(i//5),0),.72),2.2+.025*i))
    T=[big('RUSSIA',(-.62,1.6,2.10),.25,RG()),big('1.3 M',(-.62,1.6,1.76),.30,RG()),big('NATO',(.60,1.6,2.10),.25,BL()),big('3.3 M',(.60,1.6,1.76),.30,BL())];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.72*pops(t,d,9),)*3) for o,d in A];[grow(o,t,d) for o,d in zip(T,(.5,1.0,2.15,2.7))];camh(mix((.3,-2.6,1.9),(0,-2.3,1.75),ease(p)),(0,.9,.98),25,t,.007)
    return u
def h_money():
    """true to scale: 190 against 1,581 billion dollars a year"""
    W_((.02,.03,.055),.7);floor((.10,.12,.18),.5);b=mat('bil2',(.12,.42,.20),.7,noise=14);w=mat('bnd',(.85,.82,.70),.8);S_=[]
    for x,n in((-.60,2),(.60,17)):
        for i in range(n): e=emp((x+.02*sin(i*2.3),.9,.06+.115*i),None,(0,0,.05*sin(i*1.7)));box((0,0,0),(.86,.46,.105),b,e,bev=.012);box((0,0,0),(.16,.47,.110),w,e,bev=.004);S_.append((e,.05+.05*i))
    T=[big('RUSSIA',(-.60,.6,.86),.22,RG()),big('$190B',(-.60,.6,.56),.24,RG()),big('NATO',(.60,.6,2.62),.24,BL()),big('$1,581B',(.60,.6,2.32),.24,BL())];X=big('x8',(-.60,.4,1.75),.70,Y_(2.4));light((-1.8,-2.8,3.4),(0,1,1.2),330,.5,WARM);light((2.4,-2,2.4),(.4,1,.8),150,.5,(.5,.7,1))
    def u(p,t): [setattr(e,'scale',(pops(t,d,14),)*3) for e,d in S_];[grow(o,t,d) for o,d in zip(T,(.15,.2,.75,.8))];grow(X,t,.90);camh(mix((.4,-2.2,.7),(0,-2.75,1.4),ease(t/.9)),(0,.8,mix(.6,1.36,ease(t/.9))),25,t,.008)
    return u
def i_car(): return w2.old.e_carrier()
def i_broken():
    W_((.30,.33,.38),1.,(.72,.68,.62));w=Sea(cy=9,w=40,d=40,amp=.06);clouds(26,7,5,(.6,.6,.62));e=carrier(None,1.05,(.30,.27,.24),False,False);k=mat('smk2',(.03,.03,.032),1,alpha=.55);P_=[(sph((0,0,0),(1,)*3,k,None,seg=12),i/22) for i in range(22)];bx=box((0,.26,2.60),(1.86,.02,.92),mat('brd',(.93,.90,.82),.8),None,bev=.03);w_=mat('bdg',(.88,.80,.66),.8);[box((-1.2+d*.0,-.80,.40),(.50,.03,.14),w_,e,bev=.01,rot=(0,a,0)) for d,a in((0,.7),(0,-.7))];T=[big('1',(0,.2,2.78),.62,mat('dkr2',(.60,.006,.006),.5,emit=.25),.03),big('BROKEN SINCE 2017',(0,.2,2.40),.205,mat('dkr2'))];light((-5,-5,7),(0,3,1),800,.8,(1,.90,.78));light((4,-3,3),(0,3,1),200,1,(.6,.7,1))
    def u(p,t):
        w.set(t);e.location=(.0,3.1,-.10+.03*sin(t*1.6));e.rotation_euler=(.10+.02*sin(t*1.7),.055,-.62)
        for o,f in P_: a=(f+t*.30)%1;o.location=(-.05+.9*a+.12*sin(f*40),3.5,1.5+2.1*a);o.scale=(.10+.42*a,)*3
        grow(T[0],t,.62);grow(T[1],t,1.45);bx.scale=(pops(t,.55,9),1,pops(t,.55,9));camh(mix((1.4,-2.4,1.1),(.1,-3.2,2.0),ease(p)),(0,3.,1.50),25,t,.015)
    return u
def i_bruh():
    W_((.02,.03,.055),.7);floor((.12,.14,.20),.5);b=bear((0,.4,0),0,'flat');T=big('BRUH.',(0,.5,2.60),.46,Y_(2.2));light((-1.6,-2.4,3),(0,.4,1.5),210,.4,WARM);light((2,-1.8,2.4),(0,.4,1.5),110,.4,(.5,.7,1))
    def u(p,t): b.pose(ra=(2.15,-.42),re=1.85,la=(.2,.1),head=(.22,0,.16*sin(t*8)),brow=.4,lid=.6);b.idle(1.);b.mouth('sad');grow(T,t,.02);camh((0,mix(-1.7,-1.45,p),1.62),(0,.4,1.70),25,t,.004)
    return u
# ================================================================ CONQUER?
def j_q():
    M=PMap([(0,{RU:RD,U_:US,'*':DK})],PB,w=6.);a=M.P(110,58);b=M.P(258,42);R=[arrow(a,b,mat('arr',(1,.25,.12),.4,emit=2.6),.03,.45),arrow((b[0],b[1],b[2]+.12),(a[0],a[1],a[2]+.12),mat('arb',(.25,.5,1),.4,emit=2.6),.03,.45)];X=[cross((b[0],-.35,b[2]),.32),cross((a[0],-.35,a[2]),.32)];L=[M.lab('RUSSIA',100,68,.30),M.lab('USA',261,33.5,.26)];T=big('NO',(0,-.14,M.h/2+.44),.72,RG(),.03);T2=big('ALSO NO',(0,-.14,M.h/2+.44),.60,RG(),.03)
    def u(p,t):
        fly(*R[0],t,.50,.7);fly(*R[1],t,2.45,.7);[hid(o,t>=2.2) for o in R[0]];grow(X[0],t,1.72);grow(X[1],t,3.55)
        if t>=2.2: X[0].scale=(.001,)*3
        T.scale=(.001,)*3;T2.scale=(.001,)*3;grow(T,t,1.72) if t<2.2 else grow(T2,t,3.55);camh(mix((.25,-6.3,.1),(-.05,-6.9,.12),ease(p)),mix((.25,0,.1),(-.05,0,.12),ease(p)),25,t,.008+.05*(math.exp(-abs(t-1.75)*11)+math.exp(-abs(t-3.58)*11)))
    return u
def j_big():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(110)];e,tl,C=geo.earth_globe(95.,48.,hot={RU:(225,44,30)},states=False,em=.25);hid(C,True);q=emp(geo.ll(97,62,95.,1.01),tl);q.rotation_euler=(-math.radians(62),0,math.radians(2));L=text('RUSSIA',(0,-.03,0),.20,WE(1.8),q,ext=.004);T=big('#1 BIGGEST',(0,-.6,1.40),.27,Y_(2.2));light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),160,1,(.4,.6,1))
    def u(p,t): e.rotation_euler=(0,0,.45-.75*ease(p));grow(L,t,.05);grow(T,t,.40);camh(mix((0,-4.4,.2),(0,-3.6,.15),ease(p)),(0,0,.12),25,t,.006)
    return u
def j_nap():
    tundra();u_=mat('nap',(.03,.05,.20),.8);c=Char((0,.6,0),0,'plain','sad',.80,suit=u_);H=c.head;hair0(H,mat('nph',(.05,.025,.012),.6));w=WHT();cap((0,-.215,.70),(0,-.165,1.1),.085,w,c.body);h=mat('bic',(.012,.012,.016),.6);sph((0,.02,.66),(.52,.17,.21),h,H,seg=36);sph((0,-.10,.64),(.50,.06,.17),h,H,seg=30);sph((0,-.17,.70),(.06,.02,.06),JM('r',REDC),H,seg=14);sph((0,-.185,.70),(.03,.02,.03),w,H,seg=10);[(sph((d*.285,0,1.13),(.09,.09,.03),G(),c.body),) for d in(-1,1)];S_=snow(120,5);T=big('1812',(0,.4,2.42),.52,mat('ice',(.02,.12,.36),.4))
    def u(p,t): S_(t,2.2);j=.018*sin(t*46);c.pose(ra=(1.0,-.42),re=1.45,la=(.15,.1),brow=.5,head=(.05,j*2,.12*sin(t*3)),look=(.6*sin(t*5),0));c.idle(1.);c.root.location=(j,.6,0);grow(T,t,.08);camh(mix((.3,-1.9,1.1),(0,-1.65,1.25),ease(p)),(0,.6,1.36),25,t,.012)
    return u
# ================================================================ RESULT
def k_guess():
    ring_();c=trump((.60,.75,0),-.25,'flat',.92);b=bear((-.60,.75,0),.25,'flat',.92);B=[]
    for x,s,col in((-.62,'RUSSIA',(.62,.05,.04)),(.62,'USA',(.06,.16,.62))): e=emp((x*.74,-.35,.30));box((0,0,0),(.80,.16,.40),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.18,WE(2),e,ext=.006);B.append(e)
    Q=big('?',(0,.4,2.55),.60)
    def u(p,t): [setattr(q,'scale',(pops(t,.25+.18*i)*(1+.06*sin(t*8+i*pi)),)*3) for i,q in enumerate(B)];grow(Q,t,.05);Q.rotation_euler=(pi/2,.18*sin(t*5),0);[(q.pose(la=(1.3,.1),ra=(1.3,.1),le=1.5,re=1.5,brow=-.3,look=(s*.8,0)),q.idle(1.)) for q,s in((c,-1),(b,1))];camh(mix((.2,-3.1,1.5),(0,-2.65,1.45),ease(p)),(0,.4,1.45),25,t,.007)
    return u
def l_nobody():
    ring_();c=trump((.60,.7,0),-.2,'sad',.95);b=bear((-.60,.7,0),.2,'sad',.95);T=big('NOBODY',(0,.4,2.72),.46,RG())
    def u(p,t): k=ease((t-.15)/.25);[(q.pose(la=(.75*k,.65*k),ra=(.75*k,.65*k),le=1.1*k+.1,re=1.1*k+.1,brow=.35,head=(0,s*.14*k,0),look=(s*.6,0)),q.idle(1.)) for q,s in((c,-1),(b,1))];grow(T,t,.04);camh(mix((.2,-2.7,1.5),(0,-2.3,1.55),ease(p)),(0,.5,1.55),25,t,.008)
    return u
def l_nukes():
    """ten rockets stand for all nuclear warheads: almost nine belong to these two"""
    W_((.010,.012,.020),.5);floor((.05,.06,.08),.4);A=[]
    for i in range(10): e=w2.old.rocket();e.location=(-.88+.44*(i%5),.5+.85*(i//5),0);e.scale=(.52,)*3;A.append(e)
    L=[light((-.88+.44*(i%5),.1+.85*(i//5),2.4),(-.88+.44*(i%5),.5+.85*(i//5),.3),0,.06,(1,.16,.08) ,'SPOT',.36) for i in range(9)];T=[big('9 OF 10',(0,1.8,2.40),.46,RG()),big('RUSSIA + USA',(0,1.8,1.98),.27,WE(1.5))];S_=light((-1.8,-2.4,4.),(0,1,0),240,.6,(.8,.86,1));light((2.4,-2,2.4),(0,.8,.5),70,.5,(.6,.7,1))
    def u(p,t): [setattr(l.data,'energy',190*ease((t-.35-.07*i)/.1)) for i,l in enumerate(L)];S_.data.energy=240*(1-.5*ease((t-.3)/.6));T[0].scale=(pops(t,.95,4),)*3;T[1].scale=(pops(t,1.35,4),)*3;camh(mix((.4,-2.6,1.7),(0,-2.35,1.8),ease(p)),(0,.9,.98),25,t,.004)
    return u
# ================================================================ SERIOUS
def m_die():
    """100 people = everyone on Earth: 4 die at once, 61 more would starve"""
    W_((.008,.010,.018),.4);floor((.045,.05,.065),.6);o_=list(range(100));random.Random(8).shuffle(o_);A=[]
    for i in range(100):
        x,y=-.99+.22*(i%10),.1+.30*(i//10);o=pawn('w',(x,y,0),.52);o.data=o.data.copy();o.data.materials.clear();m=mat('pp%d'%i,(1,.80,.52),.5,emit=.55);o.data.materials.append(m);k=o_[i];A.append((o,m,1.75+.12*k if k<4 else 4.35+.022*(k-4) if k<65 else 99))
    T=[big('360 MILLION',(0,3.6,2.42),.46,WE(1.4)),big('+ 5 BILLION',(0,3.6,1.86),.46,WE(1.4))];S_=light((-1.8,-2.4,4.),(0,1.4,0),150,.6,(.8,.86,1))
    def u(p,t):
        for o,m,d in A: k=ease((t-d)/.35);emis(m,.55*(1-k));z=1-.45*k;o.scale=(.52*z,)*3;n=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');n.inputs['Base Color'].default_value=(1-.95*k,.80-.75*k,.52-.46*k,1)
        S_.data.energy=150*(1-.5*ease((t-4.2)/1.5));T[0].scale=(pops(t,.95,3),)*3;T[1].scale=(pops(t,4.0,3),)*3;camh(mix((.25,-2.3,2.1),(0,-2.05,2.0),ease(p)),(0,1.6,.55),25,t,.002)
    return u
def n_doc():
    desk_();e=emp((0,.10,.02));box((0,0,0),(1.20,1.50,.012),PAP(),e,bev=0);k=mat('ink',(.03,.04,.10),.6);L=[text(s,(0,y,.012),z,k,e,(0,0,0),.002) for s,y,z in(('JOINT STATEMENT',.56,.095),('JANUARY 2022',.42,.070),('A NUCLEAR WAR',.18,.115),('CANNOT BE WON',.02,.115),('AND MUST NEVER',-.18,.115),('BE FOUGHT.',-.34,.115))];[box((x,-.60,.010),(.26,.045,.004),mat('sg%d'%i,cc,.5),e,bev=0) for i,(x,cc) in enumerate(((-.36,(.60,.04,.03)),(.36,(.04,.12,.50))))];light((.3,-1.2,2.4),(0,.1,0),60,.5,(1,.94,.84))
    def u(p,t): [setattr(o,'scale',(1,1,1) if t>d else (.001,)*3) for o,d in zip(L,(0,0,.35,.75,1.15,1.55))];camh(mix((.3,-1.7,2.1),(0,-1.35,2.0),ease(p)),(0,.10,.05),27,t,.004)
    return u
def n_earth():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.2);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(130)];e,tl,C=geo.earth_globe(20.,25.,hot=(),states=False,em=.10);hid(C,True);S_=light((6,-3,2),(0,0,0),200,.6,(1,.80,.55));T=big('NEVER.',(0,-.6,1.36),.36,WE(1.6))
    def u(p,t): a=ease(t/3.);S_.location=(mix(6,-3,a),mix(1.,-6,a),2.5);aim(S_,(0,0,0));S_.data.energy=mix(250,950,a);e.rotation_euler=(0,0,.5-.18*t);T.scale=(pops(t,2.05,4),)*3;camh(mix((0,-4.5,.2),(0,-4.0,.1),p),(0,0,.08),25,t,.003)
    return u
def o_end(): return w2.old.p_end()
CUTS=[(0,a_face,'cut'),(1.36,a_map,'whip'),(2.70,b_note,'cut'),(5.06,c_neigh,'whip'),(6.86,c_isl,'cut'),(9.28,d_jets,'whip'),(12.56,d_fault,'cut'),(15.70,e_alaska,'zoom'),(17.55,e_cold,'cut'),(20.48,f_nato,'whip'),(22.74,f_crowd,'cut'),(25.10,g_bel,'zoom'),(27.32,g_nk,'cut'),(30.58,g_chn,'whip'),(34.18,h_sold,'cut'),(38.18,h_money,'whip'),(40.20,i_car,'cut'),(42.50,i_broken,'whip'),(45.70,i_bruh,'cut'),(46.46,j_q,'zoom'),(50.66,j_big,'cut'),(52.06,j_nap,'whip'),(53.56,k_guess,'cut'),(55.74,l_nobody,'cut'),(57.00,l_nukes,'black'),(59.76,m_die,'black'),(66.08,n_doc,'cut'),(68.30,n_earth,'black'),(71.80,o_end,'whip')]
END=75.2
