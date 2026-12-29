"""Who would win, part 3: America vs. China (scenario), as a comedy about a toxic relationship.
China is a cartoon panda (no real leader); Trump is the friendly caricature of the series, without quotes; the nuclear part is short, quiet and without figures."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('rusu',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../rus_usa/scenes.py'));ru=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(ru)
globals().update({k:v for k,v in vars(ru).items() if not k.startswith('__')})
CN='China';PB2=(65,300,2,72);BK=lambda:mat('pbk',(.012,.012,.015),.92,noise=22);FW=lambda:mat('pwh',(.84,.82,.78),.95,noise=22)
def panda(loc,rz=0,mood='smirk',scale=1.05,gl=False):
    """China: panda with a red scarf and a gold star"""
    k=BK();w=FW();c=Char(loc,rz,'plain',mood,scale,suit=k);H=c.head
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            up=o.parent in c.elb or o in c.lids
            for i,q in enumerate(o.data.materials):
                if q and q.name=='skin': o.data.materials[i]=k if up else w
    band(c,.52,1.00,w)
    for o in list(H.children):
        if o.type=='MESH' and ((Vector(o.location)-Vector((0,-.35,.29))).length<.01 or abs(abs(o.location.x)-.345)<.002): o.hide_render=True;o.scale=(.001,)*3
    [sph((d*.140,-.215,.385),(.135,.105,.150),k,H,rot=(0,d*.45,0),seg=28) for d in(-1,1)]
    sph((0,-.25,.195),(.205,.165,.145),w,H,seg=32);sph((0,-.405,.268),(.070,.045,.045),BLK(),H,seg=20);sph((.022,-.442,.285),(.018,.009,.010),mat('glint',(1,1,1),.2,emit=1.5),H,seg=8)
    for v in c.mo.values():
        for o in v: o.location.y-=.115
    for q in c.brow:
        for o in q.children: o.data.materials.clear();o.data.materials.append(k)
        q.location.z+=.055
    [sph((d*.275,.02,.68),(.125,.075,.125),k,H,seg=24) for d in(-1,1)]
    r=JM('r',REDC);tor((0,-.01,1.17),.155,.050,r,c.body);cap((.09,-.20,1.13),(.13,-.285,.86),.048,r,c.body);star((.130,-.345,.93),.050,mat('sty',(1,.72,.05),.5,emit=.4),c.body,(-.25,0,0));c.gl=shades(H,gl);c.gl.location.y=-.035;return c
NAT.update(kor=('wwb',0),aus=('gyg',0),nzl=('kwk',0),prk=('brb',0))
def room(c=(.05,.10,.26)): W_((.03,.035,.06),.6);box((0,3.2,2),(16,.1,9),mat('rw%d'%int(c[0]*99+c[1]*9+c[2]*700),c,.85),None,bev=0);box((0,0,-.05),(16,16,.1),mat('rf%d'%int(c[0]*99+c[1]*9+c[2]*700),tuple(x*.7 for x in c),.6),None,bev=0)
def key3(p=(0,.5,1.2),k=1.): light((-1.9,-2.8,3.4),p,330*k,.5,WARM);light((2.4,-2,2.4),p,170*k,.5,(.5,.7,1));light((0,2.2,3.6),p,150*k,.5,(1,.9,.8))
def tag(s,p,k=1.,loc=(0,0,0),w=1.25):
    e=emp(loc,p);e.scale=(k,)*3;box((0,0,0),(w,.03,.34),PAP(),e,bev=.03);text(s,(0,-.022,-.01),.155,RED(),e,ext=.004);return e
rc=lambda n=1:mat('shr%d'%n,(.70,.06,.04),.5)
# ================================================================ HOOK
def a_face():
    M=PMap([(0,{CN:RD,U_:US,'*':DK})],PB2,w=7.,W=2600,y=1.8);c=trump((.60,.4,-1.35),-1.0,'flat');b=panda((-.60,.4,-1.35),1.0,'flat');T=big('USA VS CHINA',(0,.2,1.36),.255,Y_(2.2));light((0,-2,1.6),(0,.4,.3),130,.4,(1,.93,.82))
    def u(p,t): k=ease(t/.3);[(q.pose(la=(.6,.45),ra=(.6,.45),le=1.5,re=1.5,brow=-.6,lid=.25,lean=.16*k),q.idle(1.),setattr(q.root.location,'x',s*(1.3-.70*k))) for q,s in((c,1),(b,-1))];grow(T,t,.22);camh(mix((.25,-2.3,.2),(0,-1.85,.36),ease(p)),(0,.4,mix(.38,.46,p)),25,t,.012+.05*math.exp(-abs(t-.3)*12))
    return u
def a_ring():
    ring_();c=trump((.62,.7,0),-.35,'open',.95);b=panda((-.62,.7,0),.35,'open',.95);T=big('WHO WINS?!',(0,.4,2.62),.40,RG())
    def u(p,t): [(q.pose(la=(2.7,.2+.1*sin(t*20)),ra=(2.7,.2+.1*sin(t*20)),le=.3,re=.3,brow=-.4),q.idle(1.)) for q in(c,b)];grow(T,t,.05);camh(mix((.3,-2.2,1.2),(0,-2.7,1.5),ease(p)),(0,.5,1.5),25,t,.02)
    return u
def a_bro():
    room((.16,.04,.10));b=panda((0,.4,0),0,'smirk',1.05,True);G_=b.gl;key3((0,.4,1.5),.85)
    def u(p,t): k=ease((t-.35)/.5);G_.location=(0,-.035-.02*k,-.10*k);G_.rotation_euler=(.12*k,0,0);b.pose(ra=(1.55,-.42),re=1.75,la=(.2,.1),head=(.10*k,0,.05*sin(t*3)),brow=.35 if t>.5 else 0,look=(0,.25));b.idle(1.);b.mouth('smirk' if t<.42 else ('open' if sin(t*17)>.1 else 'smirk'));camh((mix(.25,.05,p),mix(-1.7,-1.05,ease(p)),1.60),(0,.4,1.64),25,t,.006)
    return u
# ================================================================ FLEX
def c_flex():
    room((.05,.10,.26));c=trump((0,.55,0),0,'grin');S_=shades(c.head);m=DST();q=emp((0,.25,2.35));cap((-.95,0,0),(.95,0,0),.03,m,q);[cyl((d*x,0,0),r,.10,mat('plt%d'%i,((.02,.02,.025),(.55,.04,.03))[i%2],.5),q,(0,pi/2,0),bev=.02) for d in(-1,1) for i,(x,r) in enumerate(((.74,.30),(.86,.24)))];T=big('DAY 1',(0,.5,2.95),.42,WE(1.7));key3((0,.5,1.3),1.05)
    def u(p,t):
        a=ease((t-.75)/.25);b_=.10*sin(t*11);q.location=(0,.32,mix(2.18+.08*abs(sin(t*8)),-1.,ease((t-.55)/.25)))
        if t<.62: c.pose(la=(2.95,.42),ra=(2.95,.42),le=.15,re=.15,brow=-.4)
        else: c.pose(la=(1.55*a,-1.35*a+b_*a),ra=(1.55*a,-1.35*a-b_*a),le=2.1*a,re=2.1*a,brow=-.3,head=(0,.05*sin(t*7),.12*sin(t*5)))
        c.idle(1.);grow(T,t,.03);camh(mix((.7,-2.4,.9),(-.25,-2.1,1.4),ease(p)),(0,.5,1.55),25,t,.012+.05*math.exp(-abs(t-.8)*10))
    return u
def c_car(): return w2.old.e_carrier()
def c_three():
    """panda in a bath tub with its three carriers"""
    room((.10,.30,.34));wh=mat('tubw',(.88,.88,.86),.2);b=panda((0,1.0,-.28),0,'smirk',1.05);e=emp((0,.55,0));lathe([(.80,.02),(.98,.10),(1.05,.45),(1.10,.72),(1.14,.76),(1.10,.79),(1.02,.76),(1.00,.70)],wh,e,48,sy=.72);cyl((0,0,.62),1.0,.02,mat('bwat',(.12,.45,.62),.05),e,v=48).scale=(1,.72,1);r=random.Random(4);[sph((x,y,.66),(q,q,q*.8),mat('foam',(.94,.96,1),.6),e,seg=12) for x,y,q in((r.uniform(-.85,.85),r.uniform(-.1,.45),r.uniform(.07,.15)) for _ in range(26)) if x*x+(y/.72)**2<.80];A=[]
    for i in range(3): o=carrier(None,.105,(.62,.07,.05),False,False);A.append(o)
    T=big('3',(0,1.6,2.62),.62,RG(),.03);key3((0,.6,1.1),1.05)
    def u(p,t):
        for i,o in enumerate(A): o.location=(-.56+.56*i+.03*sin(t*2+i),.20-.12*(i%2),.72+.015*sin(t*4+i));o.rotation_euler=(.06*sin(t*3+i),0,-.75);o.scale=(.125*pops(t,.12+.14*i),)*3
        aw=ease((t-1.35)/.2);b.pose(la=(.9,.25),ra=(.9,.25),le=1.2,re=1.2,brow=.35*aw,look=(-.9*aw+.6*sin(t*2)*(1-aw),0),head=(.05,0,.10*aw));b.idle(1.);b.mouth('smirk' if t<1.35 else 'flat');T.scale=(pops(t,.85,9),)*3;camh(mix((.35,-2.4,1.9),(0,-2.1,1.75),ease(p)),(0,.7,1.25),25,t,.008)
    return u
# ================================================================ BUT WAIT
def d_sold():
    """one pawn = 100,000 active soldiers: 13 against 20"""
    W_((.02,.03,.055),.7);floor((.12,.15,.22),.5);A=[]
    for i in range(13): A.append((pawn('b',(-.98+.22*(i%4),.2+.30*(i//4),0),.72),.05+.03*i))
    for i in range(20): A.append((pawn('r',(.16+.20*(i%5),.2+.30*(i//5),0),.72),.90+.035*i))
    T=[big('USA',(-.62,1.6,2.10),.25,BL()),big('1.3 M',(-.62,1.6,1.76),.30,BL()),big('CHINA',(.60,1.6,2.10),.25,RG()),big('2 M',(.60,1.6,1.76),.32,RG())];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.72*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];[grow(o,t,d) for o,d in zip(T,(.1,.35,.75,1.2))];camh(mix((.3,-2.6,1.9),(0,-2.25,1.75),ease(p)),(0,.9,.98),25,t,.007)
    return u
def d_ships():
    W_((.02,.03,.055),.7);box((0,3,-.05),(14,16,.1),mat('tbl2',(.035,.13,.24),.25),None,bev=0);r=random.Random(6);A=[]
    for i in range(37): x=-1.25+.42*(i%7);y=.1+.52*(i//7);o=carrier(None,.082,(.70,.07,.05),False,False);A.append((o,x+r.uniform(-.05,.05),y,r.random()*6))
    T=big('BIGGEST NAVY',(0,3.4,2.62),.36,RG());Q=big('BY NUMBER OF SHIPS',(0,3.4,2.24),.19,WE(1.6));light((-2,-2.4,4.4),(0,1.4,0),420,.6,WARM);light((3,-1,3),(0,1.4,0),200,.6,(.5,.7,1))
    def u(p,t): [(setattr(o,'location',(x-1.6*(1-ease((t-.012*i)/.5)),y,.05+.015*sin(t*4+f))),setattr(o,'rotation_euler',(.05*sin(t*3+f),0,-.30))) for i,(o,x,y,f) in enumerate(A)];grow(T,t,.25);grow(Q,t,.85);camh(mix((.5,-1.6,1.3),(0,-2.2,2.0),ease(p)),(0,1.7,.98),25,t,.010)
    return u
def d_mhm():
    room((.16,.04,.10));b=panda((0,.4,0),0,'smirk',1.05,True);key3((0,.4,1.5),.85)
    def u(p,t): b.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,head=(.17*abs(sin(t*10)),0,0));b.idle(1.);camh((0,mix(-1.35,-1.2,p),1.60),(0,.4,1.66),25,t,.004)
    return u
def splash(n=16):
    m=mat('spl',(.72,.86,.95),.2);r=random.Random(2);D=[(sph((0,0,-9),(r.uniform(.03,.07),)*3,m,None,seg=8),r.random()*6.28,r.uniform(.5,1.2),r.uniform(1.6,3.)) for _ in range(n)]
    def u(t,x,y,z=.05):
        for o,a,v,h in D: o.location=(x+v*t*cos(a),y+.6*v*t*sin(a),z+h*t-4.6*t*t) if 0<t<.8 else (0,0,-9)
    return u
def e_sink():
    W_((.26,.42,.66),1.,(.95,.76,.56));w=Sea(cy=9,w=40,d=40,amp=.08);clouds(28,8,5,(.95,.92,.92));o=carrier(None,.36,(.70,.07,.05),False);n=carrier(None,.36,(.70,.07,.05),False);T=big('NEW!',(.75,1.9,2.25),.36,Y_(2.2),.03);S1=splash();S2=splash();light((-5,-5,7),(0,3,1),1000,.8,(1,.89,.70));light((4,-3,3),(0,3,1),240,1,(.5,.7,1))
    def u(p,t):
        w.set(t);k=ease((t-.10)/.75);o.location=(-.05,2.3,.10-1.5*k*k);o.rotation_euler=(0,-1.15*k,-.35);f=min(1,max(0,(t-.98)/.30));z=mix(3.6,.12,f*f);n.location=(0,2.3,z+(.08*sin((t-1.28)*16)*math.exp(-(t-1.28)*5) if t>1.28 else 0));n.rotation_euler=(0,.10*math.exp(-max(0,t-1.28)*4)*sin(t*14),-.35);S1(t-.45,-.2,2.0);S2(t-1.28,0,2.0);grow(T,t,1.42);camh(mix((.5,-2.2,1.2),(0,-2.0,1.35),ease(p)),(0,2.3,1.05),25,t,.012+.05*math.exp(-abs(t-1.3)*12))
    return u
def e_yard():
    """shipyard as a conveyor belt that never stops"""
    room((.24,.11,.05));g=mat('blt',(.05,.05,.055),.8);box((0,.75,.62),(9,.95,.12),g,None,bev=.02);R=[cyl((-3.6+.36*i,.28,.62),.10,.06,DST(),None,(pi/2,0,0),v=16) for i in range(21)];A=[carrier(None,.155,(.70,.07,.05),False,False) for _ in range(7)];b=panda((-.0,1.75,0),0,'grin',1.0,True);cyl((0,1.77,2.04),.335,.10,mat('hlm',(1,.62,.04),.4),None,bev=.03);H=[o for o in lib.S.collection.objects][-1];H.parent=b.head;H.location=(0,.02,.66);X=sph((0,.02,.68),(.33,.32,.20),mat('hlm'),b.head);T=big('SHIPYARDS',(0,2.9,2.95),.30,WE(1.6));Q=big('200x+',(0,.2,2.62),.62,RG(),.03);key3((0,.8,1.1),1.1)
    def u(p,t):
        for i,o in enumerate(A): x=((i*1.05+t*2.3)%7.35)-3.6;o.location=(x,.75,.72);o.rotation_euler=(0,0,.0)
        [setattr(o,'rotation_euler',(pi/2,t*20,0)) for o in R];b.pose(la=(1.2+.5*sin(t*13),.1),ra=(1.2-.5*sin(t*13),.1),le=1.2,re=1.2,head=(0,.12*sin(t*6),0));b.idle(1.);T.scale=(pops(t,.15) if t<1.25 else .001,)*3;grow(Q,t,1.25);camh(mix((.7,-2.7,1.6),(-.1,-2.5,1.6),ease(p)),(0,.9,1.50),25,t,.010)
    return u
def e_200():
    room((.05,.10,.26));c=trump((0,.45,0),0,'open');D=sweat(c);T=big('200?!',(0,.3,2.62),.52,RG(),.03);key3((0,.4,1.5),.9)
    def u(p,t): c.pose(la=(2.3,-.45),ra=(2.3,-.45),le=1.75,re=1.75,brow=.6,head=(0,.05*sin(t*40),0),look=(0,.1));c.idle(1.);drip(D,t);grow(T,t,.03);camh((0,mix(-1.9,-1.5,ease(p)),1.60),(0,.4,1.72),25,t,.012+.04*math.exp(-t*5))
    return u
# ================================================================ FRIENDS
def f_chat():
    room((.05,.16,.14));f=ru.w2.old.bigphone(1.75,2.75,(.04,.08,.07));f.rotation_euler=(-.04,0,0);text('THE GROUP CHAT',(0,-.075,1.16),.125,WE(1.5),f,ext=.003);B=[]
    for i,(s,side,cc,dl) in enumerate((('USA: need backup',1,(.05,.20,.62),.55),('JAPAN: on my way',-1,(.72,.05,.08),1.75),('S. KOREA: same',-1,(.10,.28,.55),2.30),('AUSTRALIA: oi',-1,(.05,.42,.18),2.98))):
        w=min(.14+.098*len(s),1.56);e=emp((side*(.79-w/2),-.09,.78-.46*i),f);box((0,0,0),(w,.03,.30),mat('bb%d'%i,tuple(x*.45 for x in cc),.6),e,bev=.012);text(s,(0,-.025,-.02),.135,WE(1.5),e,ext=.002);B.append((e,dl))
    c=None;key3((0,.4,1.5),.9)
    def u(p,t): [(grow(e,t,d)) for e,d in B];f.rotation_euler=(-.04,.03*sin(t*3)+.05*sum(math.exp(-(t-d)*14)*sin((t-d)*60) for _,d in B if t>d),0);camh(mix((.45,-2.9,1.5),(0,-2.55,1.56),ease(p)),(0,.4,1.55),25,t,.008)
    return u
def f_squad():
    daysky((.34,.46,.70));lawn((.20,.40,.14));c=trump((0,.2,0),0,'grin');S_=shades(c.head);A=[nat(n,(x,y,0),0,'smirk') for n,x,y in(('jpn',-.78,.95),('kor',.78,.95),('aus',-1.35,1.75),('can',1.35,1.75),('fra',0,1.95))];h=mat('akb',(.42,.24,.09),.9,noise=20);H=A[2].head;cyl((0,0,.57),.60,.03,h,H,bev=.01);sph((0,.02,.60),(.34,.32,.24),h,H);T=big('THE SQUAD',(0,.9,2.75),.38,BL())
    def u(p,t): c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3);c.idle(1.);[(a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.4,lid=.25),a.idle(1.)) for a in A];grow(T,t,.12);camh(mix((-.5,-1.7,.8),(.1,-2.5,1.5),ease(p)),(0,.8,mix(1.3,1.55,p)),25,t,.015)
    return u
def g_alone():
    W_((.006,.007,.012),.4);floor((.10,.10,.13),.5);b=panda((0,.7,0),0,'flat',.95);light((0,-.6,5),(0,.7,0),900,.2,(1,.94,.82),'SPOT',.42);light((-2,-2.5,2),(0,.7,1.2),45,.5,(.5,.7,1));T=big('ALLIES?',(0,.9,2.55),.40,WE(1.4))
    def u(p,t): b.pose(la=(.2,.12),ra=(.2,.12),look=(sin(t*5),0),head=(0,0,.45*sin(t*5)),brow=.3);b.idle(1.);grow(T,t,.6);camh(mix((.3,-2.6,1.3),(0,-3.0,1.4),ease(p)),(0,.7,1.40),25,t,.006)
    return u
def g_nk():
    room((.12,.05,.22));b=panda((-.52,.65,0),.25,'flat',.98);n=nat('prk',(.62,.55,0),-.15,'grin',.80);cyl((0,0,.76),.17,.42,mat('pty',(1,.72,.05),.5),n.head,r2=.01);sph((0,0,.99),.055,RED(),n.head,seg=12);C=Conf(40,3,.3);T=big('NORTH KOREA',(0,.9,2.55),.34,Y_(2.2));key3((0,.5,1.2),1.)
    def u(p,t): n.pose(la=(2.6+.3*sin(t*14),.3),ra=(2.6-.3*sin(t*14),.3),le=.3,re=.3);n.idle(1.);n.root.location.z=.12*abs(sin(t*9));b.pose(la=(.2,.1),ra=(.2,.1),look=(.9,-.1),lid=.35);b.idle(1.);C(t,.1);grow(T,t,.05);camh(mix((.3,-2.3,1.2),(0,-2.35,1.45),ease(p)),(0,.6,1.45),25,t,.010)
    return u
def g_list():
    desk_();e=emp((0,.10,.02));box((0,0,0),(1.20,1.50,.012),PAP(),e,bev=0);k=mat('ink',(.03,.04,.10),.6);[text(s,(x,y,.012),z,k,e,(0,0,0),.002) for s,x,y,z in(("CHINA'S ALLIES",0,.52,.115),('1. NORTH KOREA',0,.22,.115),('2.',-.46,-.06,.115),('3.',-.46,-.34,.115))];X=text('THE END',(0,-.22,.016),.20,RED(),e,(0,0,.18),.003);light((.3,-1.2,2.4),(0,.1,0),60,.5,(1,.94,.84))
    def u(p,t): X.scale=(1+1.8*max(0,1-(t-.45)*9),)*3 if t>.45 else (.001,)*3;camh(mix((.25,-1.6,2.1),(0,-1.25,1.95),ease(p)),(0,.12,.05),27,t,.004+.03*math.exp(-abs(t-.55)*14))
    return u
# ================================================================ SO AMERICA WINS?
def h_win():
    daysky((.30,.52,.90));lawn();[cyl((x,.7,h/2),.52,h,mat('pod%d'%i,cc,.5),None,v=36,bev=.02) for i,(x,h,cc) in enumerate(((0,.55,(.85,.55,.08)),))];c=trump((0,.7,.55),0,'grin',.95);S_=shades(c.head);g=mat('gold',(1,.6,.15),.2,1);tr=emp((0,0,0));lathe([(.02,0),(.12,.0),(.12,.04),(.03,.08),(.03,.16),(.15,.26),(.18,.44),(.17,.44),(.13,.28),(.01,.20)],g,tr,28);C=Conf(60,5,.6);T=big('WINNER?',(0,1.2,3.42),.36,Y_(2.2))
    def u(p,t): c.pose(ra=(2.85,.15+.1*sin(t*12)),re=.2,la=(2.6,.3-.1*sin(t*12)),le=.3,head=(0,.1*sin(t*8),0));c.idle(1.);c.root.location.z=.55+.10*abs(sin(t*8));tr.location=(-.44+.03*sin(t*12),.58,2.36+.10*abs(sin(t*8)));tr.rotation_euler=(0,.12*sin(t*12),0);C(t);grow(T,t,.10);camh(mix((.5,-2.7,1.2),(0,-2.8,1.8),ease(p)),(0,.7,2.0),25,t,.015)
    return u
def h_hmm():
    room((.16,.04,.10));b=panda((0,.4,0),0,'smirk',1.05,True);key3((0,.4,1.5),.85);T=big('NOT SO FAST',(0,.35,2.50),.225,RG())
    def u(p,t): b.pose(ra=(1.55,.05),re=1.30,la=(.95,-.55),le=1.7,head=(0,.16*sin(t*7),0));b.arm[1].rotation_euler.z=.25*sin(t*13);b.idle(1.);b.mouth('smirk' if t<.2 or sin(t*16)<0 else 'open');grow(T,t,.24);camh((mix(-.2,.05,p),mix(-2.0,-1.7,p),1.58),(0,.4,1.68),25,t,.006)
    return u
# ================================================================ SHOPPING
def i_toys():
    room((.30,.12,.22));box((0,.55,.42),(2.4,.75,.84),OAK(),None,bev=.03);R=emp((-.60,.5,.84));D=emp((0,.45,.84));B=emp((.60,.5,.84));m=mat('rob',(.10,.45,.75),.3,.3)
    box((0,0,.28),(.36,.24,.34),m,R,bev=.03);box((0,0,.60),(.28,.24,.24),mat('rob2',(.75,.78,.82),.3,.3),R,bev=.03);[sph((d*.07,-.125,.62),.038,Y_(2),R,seg=12) for d in(-1,1)];[cap((d*.23,0,.38),(d*.27,-.06,.16),.045,m,R) for d in(-1,1)];[box((d*.09,0,.06),(.12,.18,.12),BLK(),R,bev=.02) for d in(-1,1)]
    y=mat('dky',(1,.66,.03),.35);sph((0,0,.18),(.27,.31,.19),y,D);sph((0,-.17,.45),.165,y,D);sph((0,-.35,.43),(.09,.09,.035),mat('dko',(1,.28,.02),.4),D);[sph((d*.075,-.30,.50),.030,BLK(),D,seg=12) for d in(-1,1)]
    f=mat('tdb',(.42,.20,.07),.95,noise=22);sph((0,0,.22),(.22,.18,.22),f,B);sph((0,-.02,.52),.18,f,B);[sph((d*.14,0,.67),.065,f,B,seg=14) for d in(-1,1)];[sph((d*.06,-.185,.56),.022,BLK(),B,seg=10) for d in(-1,1)];sph((0,-.17,.47),(.08,.07,.06),mat('bmz',(.80,.58,.34),.9),B,seg=14);sph((0,-.24,.49),.022,BLK(),B,seg=10)
    L=[tag('MADE IN CHINA',None,.52,(x,-.02+.2*(i%2),1.86+.24*(i%2)),1.25) for i,x in enumerate((-.52,0,.52))];T=big('3 OF 4 IMPORTED TOYS',(0,.9,2.62),.20,Y_(2.2));key3((0,.5,1.2),1.1)
    def u(p,t): [(setattr(o.location,'z',.84+.12*abs(sin(t*7+i))),setattr(o,'rotation_euler',(0,0,.35*sin(t*5+i)))) for i,o in enumerate((R,D,B))];[setattr(e,'scale',(.62*pops(t,1.55+.16*i)*(1+.9*max(0,1-abs(t-1.67-.16*i)*8)),)*3) for i,e in enumerate(L)];grow(T,t,.75);camh(mix((.4,-2.5,1.4),(0,-2.25,1.6),ease(p)),(0,.5,1.52),25,t,.008)
    return u
def i_flag():
    W_((.30,.52,.86),1.,(1,.88,.72));clouds(26,8,6,(.97,.96,.95));cap((-.98,1.0,-1),(-.98,1.0,3.3),.045,DST());sph((-.98,1.0,3.35),.085,mat('gold',(1,.6,.15),.2,1));im=Image.new('RGB',(1900,1000),(214,30,45));d=ImageDraw.Draw(im);[d.rectangle((0,int(1000*(2*i+1)/13),1900,int(1000*(2*i+2)/13)),fill=(240,240,240)) for i in range(6)];d.rectangle((0,0,760,538),fill=(28,42,108))
    for row in range(9):
        for col in range(6 if row%2==0 else 5):
            cx=63+126.7*col+(63 if row%2 else 0);cy=54+53.8*row;P=[(cx+(30 if i%2==0 else 12)*sin(i*pi/5),cy-(30 if i%2==0 else 12)*cos(i*pi/5)) for i in range(10)];d.polygon(P,fill=(245,245,245))
    f='/tmp/keyhole_flag_%d.png'%os.getpid();im.save(f);m=geo._tmat('usfl',f,.15);nx,ny=44,16;V=[(-.94+1.95*i/nx,1.0,1.30+1.03*j/ny+.55) for j in range(ny+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)];me=bpy.data.meshes.new('fl');me.from_pydata(V,[],F);me.materials.append(m);U=me.uv_layers.new()
    for l in me.loops: v=l.vertex_index;U.data[l.index].uv=((v%(nx+1))/nx,(v//(nx+1))/ny)
    [setattr(q,'use_smooth',True) for q in me.polygons];o=bpy.data.objects.new('fl',me);lib.S.collection.objects.link(o);G=tag('MADE IN CHINA',None,1.15,(.05,.35,1.42),1.25);light((-4,-5,6),(0,1,2),800,.7,(1,.91,.76));light((4,-3,3),(0,1,2),200,1,(.6,.8,1))
    def u(p,t):
        for i,v in enumerate(me.vertices): x=V[i][0]+.94;v.co.y=1.0+.10*x*sin(x*4.2-t*7);v.co.z=V[i][2]+.035*x*sin(x*3-t*6)
        me.update();G.scale=(1.15*pops(t,1.98,9)*(1+.8*max(0,1-abs(t-2.1)*8)*(t>1.98)),)*3;G.rotation_euler=(0,-.10+.04*sin(t*9),0);k=ease((t-1.75)/.3);camh(mix(mix((.6,-2.9,1.2),(.2,-2.7,1.6),ease(p)),(.05,-2.3,1.75),k),(0,1.0,mix(2.15,1.98,k)),25,t,.010+.04*math.exp(-abs(t-2.05)*10))
    return u
def i_face():
    room((.05,.10,.26));c=trump((0,.45,0),0,'flat');T=big('BRUH.',(0,.4,2.62),.46,Y_(2.2));key3((0,.4,1.5),.85)
    def u(p,t): k=ease(t/.18);c.pose(ra=(2.15*k,-.42*k),re=1.85*k,la=(.2,.1),head=(.22*k,0,.14*sin(t*9)),brow=.4,lid=.6);c.idle(1.);c.mouth('sad');grow(T,t,.22);camh((0,mix(-1.75,-1.5,p),1.60),(0,.4,1.70),25,t,.005)
    return u
# ================================================================ TOXIC RELATIONSHIP
def j_trade():
    M=PMap([(0,{CN:RD,U_:US,'*':DK})],PB2,w=6.);a=M.P(104,35);b=M.P(261,39);r=random.Random(3);bx=[(box((0,0,-9),(.22,.10,.13),mat('ct%d'%(i%4),((.75,.25,.05),(.10,.35,.70),(.10,.50,.25),(.70,.60,.10))[i%4],.5,emit=.35),None,bev=.01),i/9) for i in range(9)];bl=[(box((0,0,-9),(.22,.02,.11),mat('bilg',(.12,.55,.22),.6,emit=.5),None,bev=0),i/9) for i in range(9)];L=[M.lab('CHINA',104,31.5,.27),M.lab('USA',261,35.,.30)];T=big('$400,000,000,000',(0,-.14,M.h/2+.38),.44,Y_(2.4),.03)
    def u(p,t):
        for S,A,B,s in((bx,a,b,1),(bl,b,a,-1)):
            for i,(o,f) in enumerate(S): q=(f+t*.42)%1;o.location=(A[0]+(B[0]-A[0])*q,-.25,mix(A[2],B[2],q)+s*(.22+.75*sin(pi*q)));o.rotation_euler=(0,t*2+f*6 if s<0 else .2*sin(t*5+f*9),0);o.scale=(max(.001,min(1,8*q,8*(1-q))),)*3
        [grow(o,t,d) for o,d in zip(L,(.03,.10))];grow(T,t,.45);camh(mix((.2,-5.2,.1),(0,-6.1,.18),ease(p)),(0,0,.15),25,t,.008)
    return u
def j_toxic():
    room((.26,.05,.10));s=mat('sofa',(.42,.05,.09),.85);box((0,1.02,.34),(2.3,.80,.44),s,None,bev=.08);box((0,1.42,.80),(2.3,.24,.95),s,None,bev=.10);[box((d*1.12,1.0,.55),(.22,.85,.75),s,None,bev=.09) for d in(-1,1)];c=trump((.55,.80,.12),.62,'flat',.92);b=panda((-.55,.80,.12),-.62,'flat',.92);[setattr(l.rotation_euler,'x',-1.45) for q in(c,b) for l in q.leg]
    H=[];hm=mat('hrt',(.95,.03,.08),.3,emit=1.3)
    for d in(-1,1):
        e=emp((0,.75,2.42));P=[(0,-.36),(0,-.16),(-.05*1,-.05),(.04,.06),(0,.17)];Q=[(.17,.30),(.33,.27),(.40,.12),(.33,-.05)];V=[(x,z) for x,z in P]+[(x*d,z) for x,z in Q];me=bpy.data.meshes.new('hh');n=len(V);me.from_pydata([(x,-.05,z) for x,z in V]+[(x,.05,z) for x,z in V],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);me.materials.append(hm);o=bpy.data.objects.new('hh',me);lib.S.collection.objects.link(o);o.parent=e;H.append(e)
    T=big('TOXIC',(0,.55,2.98),.36,RG());key3((0,.7,1.2),1.)
    def u(p,t):
        k=ease((t-.85)/.22);[(setattr(e,'rotation_euler',(0,d*.34*k,0)),setattr(e.location,'x',d*.10*k),setattr(e,'scale',((1+.10*sin(t*12)*(1-k)),)*3)) for e,d in zip(H,(-1,1))]
        g=ease((t-1.9)/.2)*(1 if t<2.45 else 0);[(q.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.3,look=(sd*.95*g,0),head=(0,0,sd*.30*g)),q.idle(1.),[setattr(l.rotation_euler,'x',-1.45) for l in q.leg]) for q,sd in((c,-1),(b,1))];grow(T,t,1.35);camh(mix((.3,-2.7,1.6),(0,-2.35,1.75),ease(p)),(0,.8,1.72),25,t,.008)
    return u
# ================================================================ OCEAN
def k_ocean():
    W_((.26,.42,.66),1.,(.95,.76,.56));w=Sea(cy=9,w=40,d=40,amp=.10);clouds(28,8,5,(.95,.92,.92));e=emp((0,1.9,.12));tor((0,0,0),.52,.17,mat('rng',(.95,.30,.06),.4),e).scale=(1,.85,1);[tor((.52*cos(a),.44*sin(a),0),.165,.035,WHT(),e,(pi/2,0,a+pi/2)) for a in(.6,2.5,3.9,5.5)];c=trump((0,1.95,-.42),0,'open',.92);D=sweat(c,3);O=emp((0,0,0));cap((-.75,0,-.35),(.75,0,.35),.022,OAK(),O);[sph((d*.86,0,d*.40),(.17,.03,.10),OAK(),O,rot=(0,-.43,0)) for d in(-1,1)];S_=emp((1.0,3.2,0));cap((0,0,-.5),(0,0,1.75),.04,OAK(),S_);box((0,-.06,1.75),(1.30,.05,.62),mat('sgn',(.05,.30,.13),.5),S_,bev=.03);[text(s,(0,-.095,z),k,WE(1.4),S_,ext=.003) for s,z,k in(('CHINA',1.83,.20),('6,500 MILES',1.57,.155))];T=big('GOOD LUCK',(0,2.2,2.62),.38,Y_(2.2));light((-5,-5,7),(0,3,1),1000,.8,(1,.89,.70));light((4,-3,3),(0,2,1),240,1,(.5,.7,1))
    def u(p,t):
        w.set(t);z=.10+.05*sin(t*3);e.location.z=z;e.rotation_euler=(.06*sin(t*2.5),.08*sin(t*3),0);c.root.location.z=-.42+.05*sin(t*3);a=sin(t*9);O.location=(0,1.55,.98+.05*sin(t*3));O.rotation_euler=(.0,.55*a,.25*sin(t*9+1.2));c.pose(la=(1.15+.35*a,.05),ra=(1.15-.35*a,.05),le=.75,re=.75,brow=.5,head=(0,.08*a,0));c.idle(1.);c.root.location.z=-.42+.05*sin(t*3);drip(D,t);grow(T,t,1.33);k=ease((t-1.9)/1.3);camh(mix(mix((.3,-1.0,1.1),(0,-1.25,1.3),ease(t/1.9)),(.1,-3.4,2.1),k),mix((0,1.9,1.35),(.1,2.2,1.30),k),25,t,.012)
    return u
# ================================================================ QUIET PART
def l_nukes():
    W_((.008,.010,.018),.4);floor((.05,.06,.08),.4);A=[]
    for d in(-1,1): e=w2.old.rocket();e.location=(d*.55,.9,0);e.scale=(.92,)*3;A.append(e)
    T=[big('CHINA',(-.55,.8,2.02),.21,RG()),big('USA',(.55,.8,2.02),.21,BL())];L=[light((d*.55,-.2,4.2),(d*.55,.9,.6),420,.12,(1,.30,.18) if d<0 else (.45,.62,1),'SPOT',.34) for d in(-1,1)];light((0,-2.6,1.6),(0,.9,.8),28,.8,(.7,.8,1))
    def u(p,t): [setattr(o,'scale',(pops(t,.15+.2*i,4),)*3) for i,o in enumerate(T)];camh(mix((.3,-2.9,1.3),(0,-2.35,1.25),ease(p)),(0,.9,1.18),25,t,.003)
    return u
def l_lose():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.2);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(130)];e,tl,C=geo.earth_globe(150.,20.,hot=(),states=False,em=.05);hid(C,True);S_=light((6,-3,2),(0,0,0),500,.6,(1,.55,.35));T=big('EVERYBODY LOSES',(0,-.6,1.40),.215,WE(1.6))
    def u(p,t): S_.data.energy=mix(650,120,ease(t/1.0));e.rotation_euler=(0,0,.2-.15*t);T.scale=(pops(t,.05,5),)*3;camh((0,mix(-4.2,-4.5,p),.15),(0,0,.12),25,t,.002)
    return u
# ================================================================ ONE ON ONE
def m_ring():
    ring_();c=trump((.62,.9,0),-.55,'flat',.92);b=panda((-.62,.9,0),.55,'flat',.92);k=[]
    e=w2.old.rocket();e.scale=(.42,)*3;f=emp((0,0,0));[pawn(q,(x,0,0),1.15).__setattr__('parent',f) for q,x in(('w',-.24),('b',0),('g',.24))];X=cross((0,-.35,1.12),.42);T=big('1 VS 1',(0,.3,2.62),.56,Y_(2.4),.03)
    def u(p,t):
        s1=pops(t,.05,9) if t<.86 else .001;s2=pops(t,.92,9) if t<1.52 else .001;e.location=(0,-.05,.72);e.scale=(.55*s1,)*3;f.location=(0,-.05,.78);f.scale=(1.15*s2,)*3;X.scale=((pops(t,.42,11) if t<.86 else pops(t,1.10,11) if .92<t<1.52 else .001),)*3
        [(q.pose(la=(1.35+.15*sin(t*9+i*pi),.02),ra=(1.35-.15*sin(t*9+i*pi),.02),le=1.5,re=1.5,brow=-.55,lid=.2),q.idle(1.),setattr(q.root.location,'z',.05*abs(sin(t*7+i)))) for i,q in enumerate((c,b))];grow(T,t,1.58);camh(mix((.3,-2.9,1.4),(0,-2.55,1.5),ease(p)),(0,.6,1.45),25,t,.010+.05*(math.exp(-abs(t-.45)*12)+math.exp(-abs(t-1.15)*12)))
    return u
def n_end():
    ring_();c=trump((.62,.6,0),-.15,'smirk',.98);b=panda((-.62,.6,0),.15,'smirk',.98);T=big('WHO YOU GOT?',(0,.4,2.86),.33,Y_(2.3));N=[big('USA',(.60,.2,2.22),.22,BL()),big('CHINA',(-.60,.2,2.22),.22,RG())];Lc=light((.62,-.8,4.6),(.62,.6,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((-.62,-.8,4.6),(-.62,.6,.6),0,.15,(1,.5,.4),'SPOT',.36)
    def u(p,t):
        A=1 if .65<t<1.55 else .5*(t>2.3);B=1 if t>=1.60 and t<2.35 else .5*(t>2.3);Lc.data.energy=1100*A;Lb.data.energy=1100*B
        for q,on,i in((c,A,0),(b,B,1)): q.pose(la=(mix(1.3,2.75,ease(on)),.2),ra=(mix(1.3,2.75,ease(on)),.2),le=mix(1.5,.3,ease(on)),re=mix(1.5,.3,ease(on)),brow=-.3,head=(0,.08*sin(t*6+i*pi),0));q.idle(1.);q.root.location.z=.08*on*abs(sin(t*9));q.mouth('open' if on==1 else 'smirk')
        grow(T,t,.05);grow(N[0],t,.66);grow(N[1],t,1.60);camh(mix((.3,-2.95,1.5),(0,-2.6,1.55),ease(p)),(0,.5,1.52),25,t,.010)
    return u
CUTS=[(0,a_face,'cut'),(2.00,a_ring,'cut'),(2.76,a_bro,'cut'),(4.80,b_note,'whip'),(6.90,c_flex,'cut'),(8.86,c_car,'whip'),(11.25,c_three,'cut'),(13.25,d_sold,'whip'),(16.05,d_ships,'cut'),(17.98,d_mhm,'cut'),(18.62,e_sink,'cut'),(20.90,e_yard,'whip'),(24.68,e_200,'cut'),(25.88,f_chat,'whip'),(29.52,f_squad,'cut'),(31.02,g_alone,'cut'),(32.52,g_nk,'cut'),(33.86,g_list,'cut'),(34.96,h_win,'whip'),(36.66,h_hmm,'cut'),(37.96,i_toys,'whip'),(40.42,i_flag,'cut'),(43.55,i_face,'cut'),(44.74,j_trade,'whip'),(47.36,j_toxic,'cut'),(50.22,k_ocean,'whip'),(53.80,l_nukes,'black'),(56.14,l_lose,'cut'),(57.22,m_ring,'black'),(59.86,n_end,'whip')]
END=63.4
