"""Canada vs. Australia as a friendly debate (no quarrel at all): the Emu War of 1932 as the hook, cold against dangerous animals, one king for both (only a generic crowned figure). The serious line shows poppies."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('kit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit.py'));K=importlib.util.module_from_spec(_s);_s.loader.exec_module(K)
globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
ew=K._ew;Emu=ew.Emu;outback=ew.outback;bush=ew.bush;gum=ew.gum
crown=_load('ger_fra','ger_fra/scenes.py').crown;RUs=_load('rus_usa','rus_usa/scenes.py');tundra=RUs.tundra;snow=RUs.snow
NAT.update(kng=('rrr',0))
# ================================================================ HOOK
def a_emu():
    outback();r=random.Random(3);a=au((0,.35,0),0,'flat',.92);[sph((x,-.18+.05*(i%2),z),(.20,.12,.10),mat('sbg',(.62,.50,.32),.95,noise=14),None,seg=14) for i,(x,z) in enumerate([(-.75+.30*j,.08) for j in range(6)]+[(-.60+.30*j,.24) for j in range(5)]+[(-.45+.30*j,.40) for j in range(4)])];E=[Emu((x,y,0),.0,k,i) for i,(x,y,k) in enumerate(((-.78,1.7,1.0),(.80,1.8,1.05),(0,2.2,1.15),(-1.5,2.9,1.0),(1.5,3.0,1.05),(.5,3.4,1.1),(-.6,3.5,1.1)))];D=sweat(a);wf=emp((0,0,0),a.arm[1]);wf.location=(0,-.05,-.40);wf.rotation_euler=(pi,0,0);cap((0,0,-.1),(0,0,.95),.018,OAK(),wf);box((.24,0,.78),(.46,.012,.30),WHT(),wf,bev=0);T=TT(('WAR WITH...',.27,RDK(),1.10,1.92),('BIRDS?!',.44,BLK(),1.98,3.12),('THEY LOST!!',.31,RDK(),3.20,99),z=2.96)
    def u(p,t):
        b=t>1.92;l=t>3.14;a.root.rotation_euler=(0,0,0 if not b or l else pi*.0);a.pose(la=(.6,.2) if not b else (2.6,.4),ra=(.6,.2) if not b else ((2.6,.4) if not l else (2.85,-.1+.25*sin(t*9))),le=.9 if not b else .2,re=.9 if not b else .15,brow=-.5 if not b else .9,look=(.8*sin(t*3),0) if not b else (0,.5));a.idle(1.);a.mouth('flat' if not b else 'open');hid(wf,not l);drip(D,t if b else -9);j=sm(1.80,2.05,t)
        for i,e in enumerate(E): e.root.location.z=-2.7*(1-j)*(1 if i<3 else .0)+(.16*abs(sin(t*9+i)) if l else 0);e.root.location.y=e.root.location.y;(e.idle(t,head=-.1) if not l else (e.pose(neck=.25*sin(t*12+i),head=-.3,beak=.4*(sin(t*13+i)>0)),e.legs((.4*sin(t*12+i),-.4*sin(t*12+i)),(-.3,-.3))))
        titles(T,t);camh(mix(mix((-.7,-1.5,.8),(0,-2.1,1.45),ease(t/1.7)),(0,-3.0,1.55),j),mix((0,.4,1.35),(0,1.0,1.66),j),27,t,.009+.06*math.exp(-abs(t-2.02)*8))
    return u
def a_chase():
    outback();c=au((0,-.1,0),0,'open',.86);r=random.Random(5);E=[Emu((0,0,0),0,r.uniform(.85,1.05),i) for i in range(16)];P=[(-1.0+.66*(i%4)+.33*((i//4)%2)+r.uniform(-.1,.1),1.7+1.15*(i//4)+r.uniform(-.2,.2)) for i in range(16)];D=ew.Dust(30,6,.30);bs=[emp((0,0,0)) for _ in range(6)];m=mat('bsh',(.20,.24,.09),.95,noise=14)
    for b in bs: [sph((.2*cos(j*2.1),.2*sin(j*2.1),.16+.08*(j%2)),(.24,.22,.20),m,b,seg=10) for j in range(5)]
    T=TT(('20,000 EMUS!',.285,BLK(),.10,2.36),('ZERO CHILL.',.32,RDK(),2.42,99),z=3.0)
    def u(p,t):
        q=t*13;c.pose(la=(1.4+.9*sin(q),.1),ra=(1.4-.9*sin(q),.1),le=1.2,re=1.2,brow=.9,lean=-.12,look=(0,0));c.idle(1.);c.root.location=(.15*sin(t*2.6),-.1,.13*abs(sin(q)));c.leg[0].rotation_euler.x=.9*sin(q) if hasattr(c,'leg') else 0
        if hasattr(c,'leg'): c.leg[1].rotation_euler.x=-.9*sin(q)
        for e,(x,y) in zip(E,P): e.root.location=(x+.08*sin(t*2+y),y+.15*sin(t*1.7+x*3),0);e.run(t,4.2,1.,neck=.30,lean=.10,beak=.4*(sin(t*11+x*5)>0))
        for i,b in enumerate(bs): b.location=((-1.9 if i%2 else 1.9)+.4*sin(i*2),((i*2.3+t*7)%14)-2.5,0)
        for o,f,a,b,k in D.o: z=(t*1.9+f)%1;o.location=(-1.4+2.8*((f*7.3)%1),1.+4*((f*3.1)%1)+1.2*z,.12+.4*z);o.scale=(.30*k*(.3+z)*(1-.6*z),)*3
        titles(T,t);w=sm(2.3,2.5,t);camh(mix(mix((-1.1,-2.4,.55),(0,-3.2,1.7),ease(t/1.8)),(.0,-2.4,1.35),w),mix((0,1.0,1.35),(0,.6,1.65),w),28,t,.022+.05*math.exp(-abs(t-2.46)*8))
    return u
def b_vs(): return vs(au,ca,'AUSTRALIA','CANADA',AUG(),CAR(),.05,1.12,2.62,1,(.205,.255))
def b_chat():
    room((.05,.13,.14));a=au((-.48,.7,0),.15,'grin',.92);c=ca((.48,.7,0),-.15,'grin',.92);r=random.Random(3);B=[]
    for i,(x,z,s_) in enumerate(((-.62,.42,'WHO WINS??'),(.52,.62,'CANADA BRO'),(-.50,.86,'AUSTRALIA W'),(.55,1.08,'ANSWER US'),(-.10,.20,'???'))): e=emp((x*.60,-.35,z));box((0,0,0),(.74,.03,.19),mat('bub%d'%(i%2),((.92,.93,.95),(.10,.55,.25))[i%2],.5),e,bev=.02);text(s_,(0,-.022,-.03),.085,BLK(),e,ext=.002);B.append((e,1.35+.20*i))
    key3((0,.7,1.4),1.15);T=TT(('JUST A SCENARIO',.205,WE(1.9),.05,.80),('NO BEEF.',.38,Y_(2.3),.86,1.36),('CHAT NEEDS ANSWERS',.175,RG(),1.42,99))
    def u(p,t): o=t>1.38;[(c_.pose(**{n:(1.5,.95) if not o else (1.45,.9),m_:(2.5,.3+.3*sin(t*12)) if not o else (1.45,.9)},le=.4,re=.4,brow=.3 if not o else .8,look=(0,0) if not o else (0,-.6)),c_.idle(1.),c_.mouth('grin' if not o else 'open')) for c_,n,m_ in((a,'la','ra'),(c,'ra','la'))];[setattr(e,'scale',(pops(t,d,9),)*3) for e,d in B];titles(T,t);camh(mix((-.7,-1.9,1.3),(0,-2.6,1.6),ease(t/1.1)),(0,.6,mix(1.7,1.62,ease(t/1.1))),27,t,.007)
    return u
# ================================================================ ROUNDS
def c_sold(): return soldiers(('r',34,5),('y',30,5),'CANADA','AUSTRALIA',CAR(),AUG(),(('ROUND 1',.36,Y_(2.3),.05,1.10),('68,000',.42,CAR(),2.05,3.0),('60,000',.42,AUG(),3.90,4.50),('MHM. A TIE.',.31,WE(1.9),4.58,99)),3.05,4.48)
def d_park():
    W_((.30,.40,.56),1.,(.90,.82,.72));clouds(22,9,6,(.95,.93,.92));box((0,20,-.05),(60,60,.1),mat('asp',(.055,.058,.065),.9,noise=16),None,bev=0);light((-4,-5,6),(0,1,1),800,.8,(1,.90,.74));light((4,-3,3),(0,1,1),200,1,(.6,.8,1));w=mat('lnw',(.85,.85,.82),.8);[box((-1.35+.54*i,2.0+1.3*j,.005),(.035,1.0,.012),w,None,bev=0) for i in range(6) for j in range(3)];A=[];m1=mat('tkc',(.62,.06,.05),.6);m2=mat('tka',(.75,.48,.06),.6)
    for j in range(3):
        for i in range(5): e=emp((-1.08+.54*i,2.0+1.3*j,0));tank2(e,(m1,m2)[(i+j)%2],.20,1);A.append((e,.10+.07*(i+5*j)))
    sg=emp((1.0,1.25,0));cap((0,0,0),(0,0,1.45),.03,STEEL(),sg);box((0,-.03,1.62),(.50,.04,.50),mat('psg',(.02,.12,.55),.5),sg,bev=.03);text('P',(0,-.06,1.60),.38,WE(1.5),sg,ext=.004);a=au((-.62,.55,0),.2,'flat',.72);c=ca((.38,.55,0),-.2,'flat',.72);tk=emp((-.12,.10,.95));box((0,0,0),(.36,.012,.42),mat('tkt',(1,.80,.35),.6),tk,bev=.005);text('PARKING',(0,-.010,.10),.058,RED(),tk,ext=.002);text('TICKET',(0,-.010,.0),.065,RED(),tk,ext=.002);T=TT(('ROUND 2',.32,RDK(),.05,1.12),('UNDER 100 EACH',.225,BLK(),1.90,2.98),("NOT AN ARMY.",.265,RDK(),3.05,4.05),('PARKING LOT!',.27,BLK(),4.12,99),y=.6,z=2.52)
    def u(p,t):
        [(setattr(e,'scale',(pops(t,d,9),)*3)) for e,d in A];o=t>4.05;hid(sg,not o);sg.scale=(pops(t,4.06,9),)*3;tk.scale=(pops(t,4.35,9),)*3;[(cross_(q,look=(d*.6,0)) if t<2.5 else q.pose(la=(1.45,.9),ra=(1.45,.9),le=1.2,re=1.2,brow=.6)) for q,d in((a,1),(c,-1))];[(q.idle(1.),q.mouth('flat' if t<4 else 'open')) for q in(a,c)];titles(T,t);k=sm(.3,1.7,t);camh(mix(mix((-1.4,-1.6,.6),(0,-2.7,1.6),k),(0,-2.9,2.3),sm(3.85,4.2,t)),mix((-.3,1.2,1.1),(0,1.1,1.20),k),28,t,.009+.04*math.exp(-abs(t-4.15)*8))
    return u
def e_72(): return stealth(au,[(big('ROUND 3',(0,.6,2.96),.34,RDK(),.02),.05,1.40),(big('72 STEALTH JETS!',(0,.6,3.02),.215,RDK(),.03),2.22,99)],26,2.1,s=-1)
def e_2():
    hall();e=jet(None,.80);e.location=(.25,2.3,.95);dk=mat('stl',(.035,.040,.050),.5);e2=jet(None,.80);e2.location=(-.95,3.3,.95)
    for x in(e,e2):
        for q in x.children_recursive:
            if q.type=='MESH' and q.data.materials and q.data.materials[0].name.startswith('jgr'): q.data.materials[0]=dk
    bw=mat('bow',(.90,.03,.05),.4);B=[]
    for x in(e,e2): b=emp((0,-.25,.32),x);[sph((d*.20,0,.05),(.20,.09,.12),bw,b,seg=16) for d in(-1,1)];sph((0,-.03,.05),(.075,.075,.075),bw,b,seg=12);B.append(b)
    c=ca((-.02,.55,0),0,'grin',.94);D=sweat(c);C=Conf(40,5,.8);key3((0,.9,1.1),1.35);a=au((.95,.95,0),-.4,'smirk',.90,True);T=TT(('CANADA: 2.',.34,CAR(),.05,1.72),z=2.94)+TT(('COOKED!',.38,RG(),1.84,99),x=.22,z=2.94)
    def u(p,t):
        o=t>1.78;C(t+.4 if not o else -1);(yes(c) if not o else c.pose(la=(1.4,.9),ra=(1.4,.9),le=.4,re=.4,brow=.9,look=(.7,0)));c.idle(1.);c.mouth('grin' if not o else 'open');drip(D,t if o else -9);[setattr(b,'scale',(1+.06*sin(t*8),)*3) for b in B];a.root.location=(mix(2.2,.72,sm(1.75,2.0,t)),.85,0);cross_(a,look=(-.6,0));a.idle(1.);a.mouth('grin');titles(T,t);camh(mix(mix((-1.2,-2.0,.9),(0,-2.7,1.55),ease(t/1.1)),(.25,-2.5,1.6),sm(1.7,2.,t)),mix((0,1.,1.3),(.25*sm(1.7,2.,t),.7,1.72),ease(t/1.1)),27,t,.009+.05*math.exp(-abs(t-1.9)*8))
    return u
# ================================================================ STRATEGY
def g_inv():
    s=seaday(.07);B=[boat_(None,.60) for _ in range(2)];a=au((0,.05,.12),0,'flat',.88);c=ca((0,.05,.12),0,'flat',.88);a.root.parent=B[0];c.root.parent=B[1];bg=[]
    for b in B: q=emp((0,-.62,.34),b);box((0,0,0),(.42,.20,.32),mat('scs',(.45,.16,.05),.6),q,bev=.04);tor((0,0,.18),.08,.018,BLK(),q,(pi/2,0,0));bg.append(q)
    T=TT(('THE STRATEGY',.25,BLK(),.05,1.02),('YOU HAVE TO INVADE',.175,RDK(),1.08,99),z=2.72)
    def u(p,t):
        s.set(t);[(setattr(b,'location',(d*(.62-.0*t),1.0+.12*sin(t*2+d),.06+.05*sin(t*3+d))),setattr(b,'rotation_euler',(.06*sin(t*3+d),.07*sin(t*2.4+d),-d*.12))) for b,d in zip(B,(-1,1))];[(q.pose(la=(.8+.8*sin(t*8+i),.15),ra=(.8-.8*sin(t*8+i),.15),le=.9,re=.9,brow=-.5,look=(d*.7,0)),q.idle(1.)) for i,(q,d) in enumerate(((a,1),(c,-1)))];titles(T,t);camh(mix((-1.2,-1.5,.7),(0,-2.7,1.55),ease(t/1.2)),(0,.9,mix(1.15,1.46,ease(t/1.2))),27,t,.012)
    return u
def g_cold():
    tundra();S_=snow(120,4);a=au((0,.6,0),0,'open',1.0);ic=mat('icb',(.62,.86,1),.08,alpha=.42);B=emp((0,.6,1.02));box((0,0,0),(1.28,.95,2.20),ic,B,bev=.10);th=emp((.92,.75,0));cyl((0,0,1.),.075,1.7,WHT(),th);sph((0,0,.16),(.13,.13,.13),mat('rdt',(.85,.02,.02),.3),th);md=cyl((0,-.066,.55),.030,.9,mat('rdt'),th);il=[];[(il.append(emp((d*.13+.035*i,-.44,.47),a.head)),cap((0,0,0),(0,-.02,.09),.010,mat('icw',(.90,.97,1),.2,emit=.6),il[-1])) for d in(-1,1) for i in(-1,0,1)]
    T=TT(('CANADA...',.28,CAR(),.05,.62),('-63 DEGREES!!',.27,mat('icet',(.02,.12,.46),.4,emit=.2),.86,2.40),('EYELASHES: FROZEN',.185,RDK(),2.46,99),z=2.98)
    def u(p,t):
        S_(t,2.4);j=.022*sin(t*52)*(t<3.05);f=t>3.05;a.root.location=(j,.6,0);a.pose(la=(1.25,-.38),ra=(1.25,-.38),le=1.6,re=1.6,brow=.7,head=(.04,j*2,0),look=(.7*(t<1.6),0));a.idle(1.);a.mouth('grin' if sin(t*34)>0 and not f else ('flat' if not f else 'open'));B.scale=(1,1,1) if f else (.001,)*3;[setattr(q,'scale',(pops(t,2.4),)*3) for q in il];md.scale=(1,1,max(.05,1-.9*sm(.3,1.5,t)));md.location.z=.25+.35*max(.05,1-.9*sm(.3,1.5,t));titles(T,t)
        z=sm(2.35,2.6,t);y=sm(2.98,3.15,t);camh(mix(mix(mix((-1.0,-1.7,1.0),(.08,-2.6,1.55),ease(t/1.2)),(0,-.95,1.75),z),(0,-2.7,1.6),y),mix(mix((.1,.7,1.5),(0,.6,1.77),z),(0,.6,1.70),y),27,t,.007+.05*math.exp(-abs(t-3.08)*9));T[2][0].location=(0,.3,2.98) if y>.3 else (0,.1,2.16);T[2][0].scale=tuple(v*(1 if y>.3 else .45) for v in T[2][0].scale)
    return u
def snake(k=1.):
    e=emp((0,0,0));e.scale=(k,)*3;m=mat('snk',(.32,.42,.06),.4,noise=8);tube([(.55,.5,.07),(.15,.62,.07),(-.35,.45,.07),(-.30,.05,.07),(.20,.02,.08),(.24,-.25,.20),(.05,-.30,.55),(0,-.30,.95)],.075,m,e);h=emp((0,-.33,1.02),e);sph((0,-.06,0),(.12,.18,.09),m,h);[(sph((d*.065,-.13,.07),(.040,.040,.045),mat('eyew',(.95,.95,.95),.12),h,seg=14),sph((d*.068,-.165,.07),(.016,.012,.032),BLK(),h,seg=8)) for d in(-1,1)];tg=emp((0,-.22,-.02),h);[tube([(0,0,0),(0,-.10,0),(d*.03,-.17,.01)],.008,mat('tng',(.9,.03,.08),.4),tg) for d in(-1,1)];return e,h,tg
def spider(k=1.):
    e=emp((0,0,0));e.scale=(k,)*3;m=mat('spd',(.040,.030,.028),.7,noise=20);sph((0,.28,.36),(.30,.34,.27),m,e);sph((0,-.10,.32),(.20,.20,.17),m,e);[sph((x,-.27,.36+z),(r_,)*3,mat('eyr',(1,.10,.05),.2,emit=1.6),e,seg=10) for x,z,r_ in((-.07,.03,.035),(.07,.03,.035),(-.14,.0,.022),(.14,.0,.022),(-.03,.09,.02),(.03,.09,.02))];L=[]
    for d in(-1,1):
        for i in range(4): q=emp((d*.14,-.12+.09*i,.32),e);a=-.75+.5*i;tube([(0,0,0),(d*.32*cos(a),.32*sin(a),.34),(d*.62*cos(a),.62*sin(a),.10),(d*.72*cos(a),.72*sin(a),-.30)],.028,m,q);L.append((q,i,d))
    return e,L
def croc(k=1.):
    e=emp((0,0,0));e.scale=(k,)*3;m=mat('crc',(.10,.22,.07),.75,noise=12);w=WHT();sph((0,.9,.26),(.36,.95,.24),m,e);o=lathe([(.22,0),(.14,.6),(.03,1.2)],m,e,16);o.rotation_euler=(-pi/2,0,0);o.location=(0,1.6,.24);[sph((d*.12,.4+.22*i,.47),(.05,.08,.06),m,e,seg=8) for d in(-1,1) for i in range(6)];[cap((d*.30,y,.2),(d*.46,y-.05,.03),.07,m,e) for d in(-1,1) for y in(.45,1.35)];U_=emp((0,.05,.30),e);box((0,-.50,.06),(.40,1.0,.12),m,U_,bev=.05);sph((0,-.98,.11),(.15,.10,.08),m,U_,seg=14);[(sph((d*.15,-.06,.17),(.095,.095,.10),m,U_,seg=14),sph((d*.15,-.13,.19),(.060,.040,.065),mat('eyy',(1,.80,.10),.2),U_,seg=12),sph((d*.15,-.168,.19),(.016,.012,.045),BLK(),U_,seg=8)) for d in(-1,1)];J=emp((0,.05,.24),e);box((0,-.48,-.03),(.36,.96,.09),m,J,bev=.04)
    for d in(-1,1): [(cyl((d*.17,-.18-.13*i,-.02),.028,.09,w,U_,(pi,0,0),v=8,r2=.002),cyl((d*.155,-.24-.13*i,.05),.026,.08,w,J,v=8,r2=.002)) for i in range(6)]
    return e,U_,J
def g_zoo():
    outback();gum(1.6,3.4,.8);c=ca((0,1.0,0),0,'flat',.96);D=sweat(c);sn,sh,tg=snake(.82);sp,L=spider(.85);cr,U_,J=croc(.80);sn.location=(-.92,.55,0);T=TT(('AUSTRALIA...',.215,AUG(),.05,.80),x=.12,z=2.62)+TT(('EVERYTHING BITES!',.195,RDK(),1.05,2.15),('SNAKES!',.40,RDK(),2.22,2.95),('SPIDERS!!',.40,BLK(),3.0,3.55),('CROCODILES!!!',.30,RDK(),3.60,99),z=2.98)
    def u(p,t):
        o=t>2.18;c.root.location=(0,1.0,.05*abs(sin(t*14))*o);c.pose(la=(.4,.1) if t<1. else ((1.25,-.38) if not o else (2.6,.4)),ra=(.4,.1) if t<1. else ((1.25,-.38) if not o else (2.6,.4)),le=.4 if t<1. else (1.6 if not o else .2),re=.4 if t<1. else (1.6 if not o else .2),brow=.2 if t<1. else .9,look=(.9*sin(t*4),0) if not o else ((-.9,-.2) if t<2.98 else ((0,.8) if t<3.56 else (.7,-.6))));c.idle(1.);c.mouth('grin' if t<.9 else ('flat' if not o else 'open'));drip(D,t if t>1. else -9)
        k=sm(2.15,2.32,t);sn.location=(-.80,.55,-1.3*(1-k));sh.rotation_euler=(0,.2*sin(t*6),.3+.2*sin(t*4));tg.scale=(1,1 if sin(t*20)>0 else .1,1);q=sm(2.95,3.15,t);sp.location=(.46,.80,mix(3.9,1.75,q)+.05*sin(t*5));hid(sp,t<2.93);[setattr(l.rotation_euler,'y',.22*sin(t*16+i*1.7+d)) for l,i,d in L];w=sm(3.52,3.70,t);cr.location=(.62,.15,-.9*(1-w));cr.rotation_euler=(0,0,.35);a=.38+.33*sin(t*15);U_.rotation_euler=(-a,0,0);J.rotation_euler=(a*.35,0,0)
        titles(T,t);camh(mix(mix((1.0,-1.6,1.0),(0,-2.4,1.6),ease(t/1.2)),(0,-3.0,1.55),sm(2.1,2.4,t)),mix((0,1.,1.55),(0,.9,1.55),ease(t/1.2)),28,t,.009+.05*math.exp(-abs(t-2.25)*8)+.05*math.exp(-abs(t-3.05)*8)+.07*math.exp(-abs(t-3.65)*8))
    return u
def g_nope():
    outback();c=ca((0,.8,0),0,'flat',.96);D=ew.Dust(20,6,.28);T=TT(('NOPE.',.27,BLK(),.05,.48),('NOPE.',.32,RDK(),.52,.95),z=2.50)+TT(('NOPE!!!',.54,RDK(),.99,99),z=2.92)
    def u(p,t):
        o=t>.97;x=max(0,t-.97);c.root.rotation_euler=(0,0,.45*sin(t*13)*(not o)+(pi*.86*sm(.95,1.08,t)));c.root.location=(.3*x,.8+4.2*x*x+1.2*x,.14*abs(sin(t*14))*o);(cross_(c,brow=-.7,lid=.4) if not o else c.pose(la=(2.7,.4+.3*sin(t*22)),ra=(2.7,.4-.3*sin(t*22)),le=.2,re=.2,brow=.9));c.idle(1.);c.mouth('flat')
        for q,f,a,b,k in D.o: z=(t*2.2+f)%1;q.location=(c.root.location.x+a*.5,c.root.location.y-.3-.5*z,.12+.4*z) if o else (0,0,-9);q.scale=(.26*k*(.3+z)*(1-.6*z),)*3
        titles(T,t);camh(mix((0,-1.5,1.75),(0,-2.4,1.6),sm(.9,1.2,t)),(0,.8,1.74),27,t,.006+.05*math.exp(-abs(t-1.02)*8))
    return u
# ================================================================ PARTNERS
def h_call():
    room((.06,.09,.24));a=au((-.88,.55,0),.35,'open',.84);c=ca((.88,.55,0),-.35,'open',.84);[handset(q) for q in(a,c)];m=am((0,1.05,0),0,'flat',.98);P=[emp((d*.0,0,0),m.arm[i]) for i,d in enumerate((-1,1))]
    for q in P: q.location=(0,-.07,-.38);box((0,0,-.06),(.14,.03,.28),BLK(),q,bev=.02);box((0,-.017,-.06),(.11,.004,.22),mat('scr',(.25,.75,1),.3,emit=1.6),q,bev=0)
    D=sweat(m);key3((0,.8,1.4),1.3);T=TT(('THE PARTNERS!',.255,Y_(2.3),.05,1.05),('BOTH CALL...',.28,WE(1.9),1.10,1.78),('AMERICA!',.38,SKT(),1.84,2.50),z=3.0)+TT(('AWKWARD...',.23,RG(),2.56,99),z=2.62)
    def u(p,t):
        o=t>2.5;[(q.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.4 if not o else -.6,look=(d*.6,0) if not o else (d*.95,0)),q.idle(1.),q.mouth('open' if (not o and sin(t*15+i*pi)>0) else 'flat')) for i,(q,d) in enumerate(((a,1),(c,-1)))];m.pose(la=(2.05,.1),ra=(2.05,.1),le=1.1,re=1.1,brow=.8 if o else .2,look=(.9*(1 if sin(t*6)>0 else -1),0));m.idle(1.);m.mouth('grin' if o else 'open');m.root.location.z=mix(-2.3,0,sm(1.70,1.90,t));hid(m.root,t<1.65);drip(D,t if o else -9);[setattr(q.root.location,'x',d*mix(.55,.88,sm(1.55,1.85,t))) for q,d in((a,-1),(c,1))];titles(T,t);camh(mix(mix((-1.2,-1.7,1.2),(0,-2.9,1.6),ease(t/1.5)),(0,-1.9,1.72),sm(2.45,2.7,t)),(0,.8,1.72),28,t,.007+.04*math.exp(-abs(t-1.9)*8))
    return u
def king(loc,rz=0,mood='flat',k=1.):
    """generic crowned figure in a red robe; no likeness of a real person"""
    c=nat('kng',loc,rz,mood,k);H=c.head;hair0(H,mat('kgh',(.62,.62,.64),.6));q=emp((0,.02,.66),H);q.scale=(1.25,)*3;crown(q);rb=lathe([(.46,.04),(.42,.35),(.34,.75),(.28,1.05),(.16,1.16)],mat('rob',(.55,.015,.03),.75,noise=10),c.body,32);rb.location=(0,.045,0);tor((0,.02,1.10),.21,.07,mat('erm',(.93,.92,.88),.95,noise=24),c.body);cap((0,-.36,.06),(0,-.27,1.02),.05,mat('erm'),c.body);return c
def h_king():
    W_((.05,.01,.03),.7);floor((.34,.03,.05),.4);box((0,3.0,2),(16,.1,9),mat('kwl',(.20,.02,.05),.85),None,bev=0);A=[king((d*x,.75,0),-d*.35,'flat',.96) for d,x in((-1,.0),(1,.0))];fa=flagz('au',None,.75,1.6);fb=flag2('ca',None,.75,1.6);fa[0].location=(-1.30,1.4,0);fb[0].location=(.78,1.4,0);stage_l(1.15);T=TT(('PLOT TWIST.',.30,RG(),.05,1.12),('SAME KING!!',.30,Y_(2.3),1.50,2.44),('KING CHARLES!',.255,Y_(2.4),2.50,3.36),('BRO VS HIMSELF',.225,RG(),3.42,99),z=3.06)
    def u(p,t):
        o=t>3.36;k=sm(3.32,3.55,t)
        for i,(c,d) in enumerate(zip(A,(-1,1))):
            c.root.location=(d*.50*k,.75,.06*abs(sin(t*8+i))*o);c.root.rotation_euler=(0,0,-d*.0+(-d)*-.55*k);(fists(c,t,i,-d) if o else c.pose(la=(1.2,.3),ra=(2.3+.12*sin(t*9),.3) if t>1.5 else (.4,.1),le=.6,re=.4,brow=.1,look=(.8*sin(t*2.4),0)));c.idle(1.);c.mouth('smirk' if not o else 'open')
        hid(A[1].root,not o);[setattr(f.rotation_euler,'z',.2*sin(t*6+i)) for i,(_,f) in enumerate((fa,fb))];titles(T,t);camh(mix(mix((-.9,-1.6,.9),(0,-2.3,1.65),ease(t/1.4)),(0,-2.75,1.65),k),(0,.7,1.78),27,t,.008+.05*math.exp(-abs(t-1.55)*8)+.05*math.exp(-abs(t-3.45)*8))
    return u
def j_quiet(): return flowers(5.78,((.62,.02,.02),(.55,.015,.02)),-1)
def m_end(): return ending(au,ca,'AUSTRALIA?','CANADA?',AUG(),CAR(),.62,1.27,2.12,2.68,-1,(.19,.235))
CUTS=[(0,a_emu,'cut'),(4.18,a_chase,'whip'),(7.30,b_vs,'whip'),(10.86,b_chat,'cut'),(13.65,c_sold,'whip'),(19.44,d_park,'whip'),(25.30,e_72,'whip'),(28.92,e_2,'cut'),(32.12,g_inv,'whip'),(34.15,g_cold,'cut'),(37.95,g_zoo,'whip'),(42.20,g_nope,'cut'),(43.85,h_call,'whip'),(47.50,h_king,'whip'),(52.05,j_quiet,'black'),(58.68,m_end,'whip')]
END=62.4
