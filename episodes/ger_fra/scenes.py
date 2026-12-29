"""Germany vs. France: rivals who became friends. Two friendly clichés, no real people, no brands, no uniforms or war imagery; the friendship part is sincere."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('use2',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../usa_europe/scenes.py'));ue=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(ue)
globals().update({k:v for k,v in vars(ue).items() if not k.startswith('__')})
FRB=lambda:mat('frb',(.25,.50,1),.4,emit=2.2);DEY=lambda:mat('dey',(1,.62,.05),.4,emit=2.2);GOLD=lambda:mat('gld2',(.95,.62,.14),.22,.9);CRU=lambda:mat('cru',(.62,.32,.09),.7,noise=12)
def fra(loc,rz=0,mood='smirk',k=1.,gl=False): return eu('fra',loc,rz,mood,k,gl)
def ger(loc,rz=0,mood='smirk',k=1.,gl=False): return eu('ger',loc,rz,mood,k,gl)
def hall_m(warm=1.):
    """a golden palace hall with mirrors and chandeliers"""
    W_((.30,.19,.08),.5);box((0,0,-.05),(12,14,.1),mat('prq',(.34,.16,.05),.22,noise=5),None,bev=0);box((0,4.2,2),(9,.1,7),mat('pwl',(.26,.12,.045),.6),None,bev=0);g=GOLD();m=mat('mir',(.62,.72,.80),.06,.95)
    for x in(-1.9,-.95,0,.95,1.9): box((x,4.12,1.5),(.62,.05,2.2),m,None,bev=.01);o=cyl((x,4.12,2.6),.31,.05,m,None,(pi/2,0,0));tor((x,4.10,2.6),.32,.035,g,None,(pi/2,0,0));[box((x+d*.335,4.10,1.5),(.05,.07,2.2),g,None,bev=.01) for d in(-1,1)]
    for x in(-1.75,1.75):
        e=emp((x,3.4,4.0));cap((0,0,0),(0,0,1.6),.015,g,e);tor((0,0,0),.36,.025,g,e);[ (cyl((.36*cos(a),.36*sin(a),.09),.022,.14,WHT(),e),sph((.36*cos(a),.36*sin(a),.20),(.028,.028,.05),mat('cfl',(1,.65,.2),.4,emit=14),e,seg=8)) for a in[i*pi/4 for i in range(8)]]
    light((-2,-2.8,3.4),(0,.6,1.2),330*warm,.6,(1,.82,.55));light((2.4,-2,2.4),(0,.6,1.2),170*warm,.5,(.8,.8,1))
def cake(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;p=mat('ck1',(.95,.80,.72),.6);[cyl((0,0,z),r,.20,p if i%2==0 else mat('ck2',(.55,.10,.14),.5),e,bev=.03) for i,(z,r) in enumerate(((.10,.42),(.30,.32),(.50,.22)))];F=[]
    for a in range(5): x,y=.13*cos(a*1.256),.13*sin(a*1.256);cyl((x,y,.68),.018,.17,mat('cd%d'%(a%2),((.1,.4,.9),(1,.7,.1))[a%2],.5),e);F.append(sph((x,y,.81),(.024,.024,.045),mat('cfl',(1,.65,.2),.4,emit=14),e,seg=8))
    return e,F
def crown(H): tor((0,0,.0),.21,.045,GOLD(),H);[(cap((.21*cos(a),.21*sin(a),0),(.25*cos(a),.25*sin(a),.20),.035,GOLD(),H),sph((.25*cos(a),.25*sin(a),.23),.04,RED(),H,seg=10)) for a in[i*pi/3 for i in range(6)]]
def trn(p=None,k=1.,col=(.05,.16,.55),st=(.90,.92,.95)):
    """generic fast train, nose toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('trb%d'%int(col[0]*90),col,.25,.2);s=mat('trs',st,.3);o=lathe([(.01,-1.5),(.24,-1.38),(.42,-1.05),(.52,-.5),(.56,0),(.56,.3)],m,e,40);o.rotation_euler=(-pi/2,0,0);o.location=(0,0,.62)
    [box((0,1.55+2.45*i,.62),(1.10,2.4,1.10),m if i%2==0 else s,e,bev=.22) for i in range(4)];sph((0,-.72,.90),(.33,.40,.20),mat('cpy',(.05,.09,.14),.05),e,seg=24);[sph((d*.26,-1.12,.55),(.075,.06,.05),mat('hdl',(1,.95,.7),.3,emit=16),e,seg=12) for d in(-1,1)];box((0,4.,.60),(1.12,8.,.12),s,e,bev=.02);[box((d*.56,1.+.62*i,.86),(.02,.36,.24),mat('wng',(.03,.05,.09),.1),e,bev=.01) for d in(-1,1) for i in range(12)];box((0,3.5,.10),(.9,9.,.2),DST(),e);return e
def track(x=0): [box((x+d*.36,4,.05),(.06,30,.09),STEEL(),None,bev=.01) for d in(-1,1)];return [box((x,0,.0),(1.15,.17,.07),mat('slp',(.20,.13,.08),.9),None,bev=.01) for i in range(26)]
def bag(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;cap((0,0,-.62),(0,0,.62),.10,CRU(),e);[box((0,-.085,-.5+.2*i),(.13,.05,.045),mat('crl',(.92,.72,.42),.8),e,bev=.015,rot=(0,.5,0)) for i in range(6)];return e
def pretz(p=None,k=1.,r=.075,m=None):
    e=emp((0,0,0),p);e.scale=(k,)*3;tube([(-.24,-.10,-.30),(-.04,-.09,.02),(.13,-.02,.26),(.34,0,.25),(.42,0,-.04),(.27,0,-.30),(0,0,-.39),(-.27,0,-.30),(-.42,0,-.04),(-.34,0,.25),(-.13,.02,.26),(.04,-.02,.02),(.24,-.10,-.30)],r,m or mat('prz',(.42,.17,.04),.35,noise=6),e)
    q=random.Random(2);[box((x,-r*.95,z),(.03,.03,.03),WHT(),e,bev=.004) for x,z in((-.34,.25),(.34,.25),(.42,-.04),(-.42,-.04),(-.10,-.37),(.12,-.37),(.27,.27))];return e
def cup(p=None,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.02,0),(.20,0),(.20,.08),(.06,.12),(.05,.28),(.18,.40),(.25,.62),(.26,.72),(.22,.70),(.02,.42)],GOLD(),e,32);[tor((d*.27,0,.56),.10,.022,GOLD(),e,(pi/2,0,0)) for d in(-1,1)];return e
def cop(k,c,t): pass
# ================================================================ PALACE
def a_party():
    hall_m();c=ger((0,.75,0),0,'grin',1.0);h=emp((0,0,1.03),c.head);crown(h);e,F=cake((0,.0,.62),.72);cyl((0,0,.31),.42,.62,WHT(),None,bev=.03);C=Conf(60,5,.6);T=big('PARTY!',(0,.5,2.72),.46,Y_(2.3))
    def u(p,t): c.pose(la=(2.6,.2+.2*sin(t*12)),ra=(2.6,.2-.2*sin(t*12)),le=.35,re=.35,brow=.4,head=(0,.14*sin(t*10),0));c.idle(1.);c.root.location.z=.12*abs(sin(t*10));C(t);[setattr(o,'scale',(.024,.024,.045*(1+.25*sin(t*19+i)))) for i,o in enumerate(F)];grow(T,t,.15);camh(mix((.5,-1.7,.9),(0,-2.35,1.45),ease(p)),(0,.5,1.50),26,t,.014)
    return u
def a_pal():
    hall_m(.9);c=ger((-.52,1.5,0),.2,'grin',.86);crown(emp((0,0,1.03),c.head));f=fra((.48,.55,0),-.35,'open',.98);e,F=cake((-.42,.75,.0),.72);C=Conf(40,5,.6);D=sweat(f);T=big("FRANCE'S PALACE",(0,.8,2.98),.225,RG(),.03)
    def u(p,t): c.pose(la=(2.6,.2+.2*sin(t*12)),ra=(2.6,.2-.2*sin(t*12)),le=.35,re=.35,brow=.4);c.idle(1.);c.root.location.z=.10*abs(sin(t*10));f.pose(la=(2.3,-.45),ra=(2.3,-.45),le=1.75,re=1.75,brow=.6,head=(0,.05*sin(t*40),.25));f.idle(1.);drip(D,t);C(t);grow(T,t,.25);camh(mix((-.3,-2.0,1.3),(0,-2.75,1.6),ease(p)),(0,.8,1.60),26,t,.010)
    return u
def a_dia():
    c=ger((0,.75,0),0,'smirk',1.12);W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);S_=shades(c.head);crown(emp((0,0,1.03),c.head));light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=[big('UNINVITED',(0,.4,2.95),.33,Y_(2.3)),big('DIABOLICAL',(0,.4,2.95),.32,RG(),.03)]
    def u(p,t): c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,head=(-.06,0,.08*sin(t*3)));c.idle(1.);T[0].scale=(pops(t,.06) if t<1.05 else .001,)*3;grow(T[1],t,1.05);camh(mix((.6,-1.9,.6),(0,-2.2,1.2),ease(p)),(0,.7,1.68),26,t,.010+.04*math.exp(-abs(t-1.08)*10))
    return u
def b_wait():
    room((.05,.10,.30));f=fra((0,.75,0),0,'flat',1.0);box((0,.30,.36),(1.5,.55,.72),OAK(),None,bev=.03);ck=emp((-.62,1.9,1.9));cyl((0,0,0),.36,.06,PAP(),ck,(pi/2,0,0),v=40);tor((0,-.03,0),.36,.03,GOLD(),ck,(pi/2,0,0));H=[emp((0,-.05,0),ck) for _ in range(2)];cap((0,0,0),(0,0,.27),.018,BLK(),H[0]);cap((0,0,0),(0,0,.18),.025,BLK(),H[1]);w=big('YEARS',(0,.4,2.48),.22,WE(1.5));N=[big('%d'%n,(0,.4,2.74),.42,Y_(2.3)) for n in(1,7,13,19,25,31,37,43,48)];bd=[sph((0,-.24+.0*i,-.06-.075*i),(.20-.02*i,.09,.08),mat('gbe',(.75,.75,.76),.8),f.head,seg=14) for i in range(4)];key3((0,.5,1.5),1.05)
    def u(p,t):
        k=min(8,int(max(0,(t-.35))/.13));[hid(o,i!=k) for i,o in enumerate(N)];N[8].scale=(1+.15*max(0,1-(t-1.4)*4),)*3 if k==8 else (1,)*3
        for i,o in enumerate(bd): hid(o,t<.5+.22*i)
        H[0].rotation_euler=(0,t*22,0);H[1].rotation_euler=(0,t*4,0);f.pose(la=(.9,-.1+.05*sin(t*22)),ra=(.9,-.1),le=1.7,re=1.7,brow=-.5,lid=.35,look=(.3*sin(t*2),0));f.idle(1.);camh(mix((-.3,-2.3,1.5),(0,-2.05,1.6),ease(p)),(0,.5,1.72),26,t,.006)
    return u
def b_sign():
    hall_m();f=fra((.50,1.05,0),-.15,'grin',1.02,True);g=ger((-.50,.80,0),.3,'flat',.90);box((-.32,.20,.36),(1.15,.55,.72),OAK(),None,bev=.03);pp=box((-.32,.12,.735),(.46,.34,.012),PAP(),None,bev=0);[box((-.32,.22-.05*i,.745),(.32,.015,.003),BLK(),None,bev=0) for i in range(4)];pn=cap((0,0,0),(.05,.03,.24),.014,BLK());T=big('SAME ROOM',(0,.9,2.92),.36,RG(),.03);Y=[big('1871',(-.45,.9,2.56),.21,DEY()),big('1919',(.45,.9,2.56),.21,FRB())]
    def u(p,t): f.pose(la=(1.55,-.9),ra=(1.45,.35+.1*sin(t*9)),le=1.6,re=.1,brow=-.4,head=(-.06,.05*sin(t*12),.15));f.idle(1.);g.pose(la=(.8,-.1),ra=(.9,-.05+.08*sin(t*17)),le=1.2,re=1.2,brow=.5,lid=.3,look=(.2,-.9),head=(.2,0,0));g.idle(1.);pn.location=(-.36+.10*((t*.7)%1),.10+.012*sin(t*30),.0+.0);grow(T,t,1.80);grow(Y[0],t,.45);grow(Y[1],t,.95);camh(mix((.4,-2.1,1.3),(0,-2.75,1.6),ease(t/1.8)),(0,.7,1.62),26,t,.008+.04*math.exp(-abs(t-1.85)*8))
    return u
def c_petty():
    room((.24,.03,.10));f=fra((-.42,.7,0),.15,'smirk',.98,True);tb=emp((.62,.6,.55));cyl((0,0,.75),.17,1.5,mat('tgl',(.10,.11,.14),.3),tb,bev=.03);L=[cyl((0,-.09,.12+.14*i),.125,.12,mat('lv%d'%i,((.1,.9,.3),(.5,.9,.1),(1,.8,.05),(1,.45,.03),(1,.10,.04))[min(4,i//2)],.4,emit=2.2),tb) for i in range(10)];T=big('PETTY LEVEL',(0,.4,2.72),.30,WE(1.6));M=big('MAX!',(.62,.35,2.28),.24,RG());key3((0,.5,1.4),1.)
    def u(p,t): [hid(o,t<.12+.065*i) for i,o in enumerate(L)];tb.rotation_euler=(0,.03*sin(t*50)*(t>.75),0);f.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3);f.idle(1.);grow(T,t,.05);grow(M,t,.78);camh(mix((.3,-2.3,1.4),(0,-2.5,1.55),ease(p)),(.05,.5,1.58),26,t,.010)
    return u
def d_vs():
    ring_();g=ger((-.52,.45,0),.4,'flat',1.02);f=fra((.52,.45,0),-.4,'flat',1.02);T=[big('GERMANY',(-.50,.3,2.42),.20,DEY()),big('FRANCE',(.50,.3,2.42),.22,FRB())];Q=big("WHO'S BETTER?!",(0,.3,2.88),.255,RG())
    def u(p,t):
        [(a.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.5,lid=.2,lean=-.10),a.idle(1.),setattr(a.root.location,'z',.05*abs(sin(t*7+i)))) for i,a in enumerate((g,f))];grow(T[0],t,.65);grow(T[1],t,1.40);grow(Q,t,2.0);camh(mix((-.4,-1.9,1.2),(0,-2.55,1.6),ease(t/1.9)),(0,.4,1.62),26,t,.012)
    return u
# ================================================================ TRAINS
def land(c=(.16,.34,.10)):
    daysky((.34,.55,.90));box((0,0,-.10),(80,80,.1),mat('lnd',c,.95,noise=5),None,bev=0)
def e_round():
    land();S_=track();e=trn(None,.72);T=big('ROUND 1',(0,.0,2.62),.36,RG());Q=big('TRAINS',(0,.0,2.20),.36,Y_(2.3))
    def u(p,t): [setattr(o,'location',(0,-3+((i*.55-t*9)%14.3),.0)) for i,o in enumerate(S_)];e.location=(0,9-11*ease(t/1.0)*.72,0);grow(T,t,.02);grow(Q,t,.62);camh((.75,-3.4,.55),(0,.6,1.35),26,t,.012+.03*ease(t))
    return u
def e_speed():
    land();S_=track();e=trn(None,.80);f=fra((0,.55,1.02),0,'open',.66);r=random.Random(3);W=[(cap((0,0,0),(0,1.6,0),.008,mat('wsl',(1,1,1),.5,emit=1.5)),r.uniform(-1.6,1.6),r.uniform(.3,2.8),r.random()) for _ in range(34)];P=[(emp(),(-1 if i%2 else 1)*(1.9+.3*(i%3)),i) for i in range(12)]
    for a,_,_ in P: cyl((0,0,.4),.06,.8,mat('trk',(.2,.1,.05),.9),a);sph((0,0,1.1),(.42,.42,.55),mat('lf',(.08,.26,.06),.9,noise=14),a,seg=16)
    N=[big('%d'%n,(0,-.2,2.62),.52,RG(),.03) for n in(120,210,300,380,450,510,550,574)];K=big('KM/H',(0,-.2,2.30),.20,WE(1.6))
    def u(p,t):
        [setattr(o,'location',(0,-3+((i*.55-t*13)%14.3),.0)) for i,o in enumerate(S_)];[setattr(a,'location',(x,-3+((i*1.6-t*13)%19),0)) for a,x,i in P];[setattr(o,'location',(x,-3+9*((f_-t*2.1)%1),z)) for o,x,z,f_ in W]
        k=min(7,int(max(0,t-.15)/.30));[hid(o,i!=k) for i,o in enumerate(N)];e.location=(.012*sin(t*60),0,.01*sin(t*47));f.pose(la=(2.7,.4+.3*sin(t*24)),ra=(2.7,.4-.3*sin(t*24)),le=.3,re=.3,brow=.6,head=(-.12,.07*sin(t*31),0),lean=.12);f.idle(1.);camh(mix((1.5,-3.0,.7),(.35,-3.7,1.4),ease(t/2.6)),(0,.0,1.35),27,t,.02+.02*p)
    return u
def e_rail():
    land((.30,.34,.10));S_=track();e=trn(None,.70);T=big('ON RAILS?!',(0,-.6,2.32),.32,Y_(2.3));r=random.Random(5);W=[(cap((0,0,0),(0,1.6,0),.008,mat('wsl',(1,1,1),.5,emit=1.5)),r.uniform(-1.6,1.6),r.uniform(.3,2.4),r.random()) for _ in range(20)]
    def u(p,t): [setattr(o,'location',(0,-3+((i*.55-t*13)%14.3),.0)) for i,o in enumerate(S_)];[setattr(o,'location',(x,-3+9*((f_-t*2.1)%1),z)) for o,x,z,f_ in W];e.location=(0,mix(3.6,-.3,ease(t/1.0)),0);grow(T,t,.12);camh((-1.2,-3.5,.42),(-.05,-.3,1.15),27,t,.02)
    return u
def e_aura():
    room((.03,.12,.42));f=fra((0,.5,0),0,'smirk',1.05,True);r=random.Random(6);A=[(star((0,0,-9),.07,FRB()),r.uniform(-1,1),r.random()) for _ in range(16)];T=big('+1000 AURA',(0,.35,2.62),.27,GG(),.03);b=bag(None,.85);key3((0,.4,1.5),1.)
    def u(p,t): f.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,head=(-.06,0,.08*sin(t*3)));f.idle(1.);b.location=(.62,.62,1.35);b.rotation_euler=(0,.5+.06*sin(t*5),0);[(setattr(o,'location',(x,.9,2.9*((k+t*.45)%1))),setattr(o,'rotation_euler',(0,t*3+k*6,0))) for o,x,k in A];grow(T,t,.40);camh((mix(-.3,0,p),mix(-2.2,-1.8,ease(p)),1.55),(0,.4,1.72),26,t,.006)
    return u
def f_late():
    W_((.10,.13,.20),.8);floor((.24,.25,.28),.7);box((0,3.2,2),(16,.1,9),mat('stw2',(.20,.24,.30),.8),None,bev=0);g=ger((0,.55,0),0,'flat',.98);sc=box((-.52,.38,.26),(.34,.22,.50),mat('kof',(.62,.12,.06),.5),None,bev=.05);tor((-.52,.38,.56),.08,.018,BLK(),None,(pi/2,0,0));b=emp((0,.95,2.52));box((0,0,0),(1.95,.08,.86),mat('brd',(.015,.025,.09),.4),b,bev=.02);text('DEPARTURES',(0,-.05,.30),.115,WE(1.4),b,ext=.002);R_=[]
    for i,(s,k) in enumerate((('09:00   + 15 MIN',0),('10:00   + 40 MIN',1),('11:00   ???',2))): R_.append((text(s,(0,-.05,.11-.17*i),.115,mat('ld%d'%i,(1,.55-.2*i,.05),.4,emit=2),b,ext=.002),.05+.30*i))
    T=big('40% LATE',(0,.2,3.15),.34,RG(),.03);key3((0,.5,1.4),1.05)
    def u(p,t): [grow(o,t,d) for o,d in R_];g.pose(la=(.35,.12),ra=(1.9 if 1.<t<2.2 else .35,-.35 if 1.<t<2.2 else .12),le=.4,re=1.7 if 1.<t<2.2 else .4,brow=-.4,lid=.45,look=(.5*sin(t*2.4),-.3),head=(.05,0,.2*sin(t*1.6)));g.idle(1.);grow(T,t,1.15);camh(mix((-.4,-2.2,1.4),(0,-2.75,1.7),ease(t/1.4)),(0,.5,mix(1.55,1.82,ease(t/1.4))),26,t,.006)
    return u
def snail(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('snb',(.72,.60,.38),.5);cap((-.5,0,.10),(.42,0,.10),.11,m,e);cap((.42,0,.12),(.58,0,.42),.09,m,e);s=mat('sns',(.55,.22,.08),.4);cyl((-.08,0,.46),.36,.24,s,e,(pi/2,0,0),v=32,bev=.10);tor((-.08,-.12,.46),.22,.035,mat('sn2',(.85,.50,.20),.4),e,(pi/2,0,0));tor((-.08,-.13,.46),.09,.03,mat('sn2'),e,(pi/2,0,0));[(cap((.58,d*.05,.45),(.66,d*.10,.68),.02,m,e),sph((.66,d*.10,.72),.06,WHT(),e,seg=12),sph((.70,d*.10-.03,.73),.03,BLK(),e,seg=8)) for d in(-1,1)];return e
def f_cook():
    land((.18,.34,.10));e=trn(None,.62,(.70,.06,.04));e.rotation_euler=(0,0,-1.25);e.location=(.25,1.6,0);s=snail(None,.80);T=big('COOKED',(0,.6,2.42),.40,RG(),.03);Z=[big('Z',(0,0,-9),.2,WE(1.5)) for _ in range(3)]
    def u(p,t): s.location=(-1.0+1.55*t,.05,.05);s.rotation_euler=(0,.05*sin(t*14),0);[setattr(o,'location',(-.62+.13*i+.05*sin(t*4+i),.7,1.15+.75*((t*.8+i/3)%1))) for i,o in enumerate(Z)];grow(T,t,.48);camh(mix((-.4,-2.6,.7),(0,-2.9,1.1),ease(p)),(0,.6,1.25),26,t,.008)
    return u
# ================================================================ BREAD
def g_round():
    room((.42,.20,.05));T=big('ROUND 2',(0,.4,2.62),.36,RG());Q=big('BREAD',(0,.4,2.18),.42,Y_(2.3));r=random.Random(4);B=[(bag(None,.55) if i%2 else pretz(None,.62),r.uniform(-1.,1.),r.uniform(.2,1.4),r.random(),r.uniform(2,5)) for i in range(12)];key3((0,.5,1.2),1.1)
    def u(p,t): [(setattr(o,'location',(x,y,3.4-3.6*((k+t*.6)%1))),setattr(o,'rotation_euler',(t*w*.4,t*w,0))) for o,x,y,k,w in B];grow(T,t,.02);grow(Q,t,.42);camh(mix((.3,-2.3,1.4),(0,-2.5,1.6),ease(p)),(0,.5,1.72),26,t,.012)
    return u
def g_bag():
    W_((.02,.03,.08),.5);floor((.08,.10,.18),.4);f=fra((0,.75,0),0,'grin',1.0);b=bag(None,1.15);light((0,-.8,5.2),(0,.6,1.4),900,.2,(1,.90,.65),'SPOT',.36);light((-2,-2.4,2.4),(0,.7,1.3),130,.5,(.6,.75,1));tr=[tor((0,.95,1.9),.55,.012,mat('hal',(1,.82,.35),.4,emit=5),None,(pi/2,0,0)) for _ in range(2)];T=big('UNESCO',(0,.4,2.92),.36,FRB())
    def u(p,t): f.pose(la=(2.75,.05),ra=(2.75,.05),le=.15,re=.15,brow=.5,head=(-.16,0,0));f.idle(1.);b.location=(0,.55,2.12+.04*sin(t*5));b.rotation_euler=(0,pi/2+.05*sin(t*4),0);[setattr(o,'scale',(1+.25*((t*.8+.5*i)%1),)*3) for i,o in enumerate(tr)];grow(T,t,1.15);camh(mix((.4,-2.0,.8),(0,-2.65,1.45),ease(p)),(0,.6,1.68),26,t,.006)
    return u
def g_wall():
    W_((.05,.03,.02),.7);floor((.26,.14,.07),.5);w=mat('shl',(.30,.16,.07),.7,noise=8);box((0,2.9,2),(8,.1,7),mat('bkw',(.22,.10,.05),.9),None,bev=0);r=random.Random(8);cs=[mat('br%d'%i,c,.75,noise=12) for i,c in enumerate(((.62,.32,.09),(.42,.19,.06),(.22,.10,.04),(.76,.50,.20)))];A=[]
    for j in range(6):
        box((0,2.3,.45+.46*j),(3.4,.6,.05),w,None,bev=.01)
        for i in range(9):
            x=-1.36+.34*i;z=.45+.46*j+.15;k=(i+j*2)%5
            if k==0: o=pretz(None,.34);o.location=(x,2.05,z+.02)
            elif k==1: o=sph((x,2.1,z),(.155,.15,.12),cs[(i+j)%4],None,seg=20)
            elif k==2: o=box((x,2.1,z-.01),(.27,.30,.21),cs[(i*3+j)%4],None,bev=.06)
            elif k==3: o=bag(None,.30);o.location=(x,2.05,z+.03);o.rotation_euler=(0,.35,0)
            else: o=emp((x,2.1,z-.04));[sph((d*.09,0,0),(.09,.10,.08),cs[(j+2)%4],o,seg=14) for d in(-1,0,1)]
            A.append((o,tuple(o.scale),.03*i+.05*j))
    g=ger((0,.75,0),0,'smirk',.92,True);T=big('3,000+',(0,.4,2.90),.46,RG(),.03);key3((0,1.2,1.4),1.5)
    def u(p,t): [setattr(o,'scale',tuple(v*pops(t,d,9) for v in s)) for o,s,d in A];g.pose(la=(1.55,.75),ra=(1.55,.75),le=.1,re=.1,brow=-.3,head=(-.06,0,.1*sin(t*3)));g.idle(1.);grow(T,t,.72);camh(mix((.3,-1.9,1.4),(0,-2.7,1.65),ease(p)),(0,.8,1.68),27,t,.008)
    return u
def g_boss():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);b=pretz(None,2.1,.085);b.location=(0,1.7,1.45);[(sph((d*.52,1.40,1.98),(.17,.10,.19),mat('eyew',(.95,.95,.95),.12),None,seg=20),sph((d*.48,1.30,1.96),(.07,.05,.09),BLK(),None,seg=12),cap((d*.30,1.28,2.14),(d*.70,1.28,2.32),.045,BLK())) for d in(-1,1)];f=fra((0,.15,0),pi-.35,'open',.52);s=bag(f.root,.55);s.location=(.36,-.30,.95);hb=box((0,.9,2.62),(1.5,.03,.14),mat('hb0',(.12,.02,.02),.5),None);hp=box((0,.87,2.62),(1.46,.03,.10),mat('hb1',(1,.10,.04),.4,emit=2.5),None);T=big('PRETZEL BOSS',(0,.85,2.86),.235,WE(1.6));light((0,3.2,1.2),(0,1.4,1.4),900,.8,(1,.20,.05));light((-2,-2.4,3),(0,1.2,1.4),380,.5,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.2),160,.4,(1,.35,.15))
    def u(p,t): b.rotation_euler=(0,.05*sin(t*6),0);f.pose(la=(1.4,.1),ra=(1.9,.1+.2*sin(t*16)),le=.4,re=.4,brow=.6);f.idle(1.);f.root.location=(.05*sin(t*22),.15,0);grow(T,t,.35);hp.scale=(pops(t,.25,6),1,1);camh(mix((.6,-2.3,.55),(0,-2.7,.95),ease(p)),(0,.9,1.55),27,t,.014)
    return u
# ================================================================ FOOTBALL
def h_cups():
    lw=daysky((.30,.52,.90));lawn((.10,.36,.10));[box((x,.8,.0),(.9,.7,.5+.0),mat('pd%d'%(x>0),((.03,.03,.03),(.04,.12,.50))[x>0],.4),None,bev=.03) for x in(-.55,.55)];g=ger((-.55,1.55,0),.1,'grin',.94);f=fra((.55,1.55,0),-.1,'flat',.94);A=[]
    for x,y,d in((-.76,.68,.45),(-.34,.68,.60),(-.76,.98,.75),(-.34,.98,.90)): o=cup(None,.44);o.location=(x,y,.25);A.append((o,d))
    for x,d in((.36,2.30),(.76,2.45)): o=cup(None,.44);o.location=(x,.75,.25);A.append((o,d))
    T=[big('4',(-.55,.6,2.55),.62,DEY(),.03),big('2',(.55,.6,2.55),.62,FRB(),.03)];ba=sph((0,0,0),.13,WHT(),None);[sph((.115*cos(a)*cos(b),.115*sin(a)*cos(b),.115*sin(b)),.034,BLK(),ba,seg=8) for a,b in((0,0),(1.26,.4),(2.5,-.4),(3.8,.4),(5,-.4),(0,1.4),(0,-1.4))]
    def u(p,t): [setattr(o,'scale',(.44*pops(t,d,10),)*3) for o,d in A];g.pose(la=(2.7,.2),ra=(2.7,.2),le=.3,re=.3,brow=.2,head=(0,.08*sin(t*8),0));g.idle(1.);g.root.location.z=.10*abs(sin(t*8));f.pose(la=(.9,-.55),ra=(.9,-.55),le=1.6,re=1.6,brow=-.4,lid=.3,look=(-.8,0));f.idle(1.);f.mouth('flat');grow(T[0],t,.55);grow(T[1],t,2.38);ba.location=(.0,.35,.15+.55*abs(sin(t*5)));ba.rotation_euler=(t*4,0,t*2);camh(mix((-.6,-2.1,1.1),(0,-2.75,1.45),ease(t/1.6)),(mix(-.25,0,ease(t/1.6)),.8,1.50),26,t,.010)
    return u
def h_awk():
    room((.10,.12,.18));f=fra((0,.5,0),0,'flat',1.1);D=sweat(f);T=big('AWKWARD',(0,.35,2.62),.23,WE(1.6));key3((0,.4,1.5),1.)
    def u(p,t): f.pose(la=(.35,.1),ra=(.35,.1),le=.3,re=.3,brow=.3,lid=.2,look=(.9 if (t*2.2)%2<1 else -.9,.1),head=(0,0,.10*sin(t*4)));f.idle(1.);drip(D,t);grow(T,t,.10);camh(mix((0,-1.9,1.6),(0,-1.55,1.66),p),(0,.4,1.78),27,t,.003)
    return u
def i_nuke():
    W_((.010,.013,.022),.5);floor((.06,.07,.10),.4);r=w2.old.rocket();r.location=(.55,1.0,0);r.scale=(.80,)*3;g=ger((-.55,.9,0),.1,'flat',.94);T=[big('GERMANY',(-.52,.6,2.40),.17,DEY()),big('0',(-.52,.6,2.66),.42,DEY()),big('FRANCE',(.52,.6,2.40),.19,FRB()),big('YES',(.52,.6,2.68),.32,FRB())];[light((d*.55,-.4,4.4),(d*.55,.95,.7),520,.14,(1,.80,.50) if d<0 else (.55,.70,1),'SPOT',.34) for d in(-1,1)];light((0,-2.6,1.8),(0,.9,1.1),60,.8,(.8,.85,1))
    def u(p,t): g.pose(la=(1.0,.75),ra=(1.0,.75),le=1.2,re=1.2,brow=.5,look=(.7,0),head=(0,.12*sin(t*3),-.2));g.idle(1.);grow(T[2],t,1.3);grow(T[3],t,1.5);grow(T[0],t,2.15);grow(T[1],t,2.85);camh(mix((.4,-2.5,1.3),(0,-2.75,1.5),ease(p)),(0,.8,1.55),26,t,.006)
    return u
# ================================================================ THE JET
def j_build():
    hall();e=jet(None,.92);e.location=(0,1.45,2.20);e.rotation_euler=(.30,0,.30);g=ger((-.66,.45,0),.5,'grin',.80);f=fra((.68,.45,0),-.5,'grin',.80);sp=random.Random(2);K=[(sph((0,0,-9),.014,mat('spk',(1,.7,.2),.4,emit=12),None,seg=6),sp.uniform(-1,1),sp.uniform(.3,1),sp.random(),sp.choice((-1,1))) for _ in range(26)];T=big('ONE JET',(0,.6,2.98),.36,Y_(2.3));Q=[emp() for _ in range(2)];key3((0,.9,1.1),1.25)
    def u(p,t):
        [(a.pose(la=(2.3,.1),ra=(2.3+.5*sin(t*15+i),.05),le=.5,re=.4,brow=-.1,look=(0,.5),head=(-.14,0,0)),a.idle(1.)) for i,a in enumerate((g,f))];[(setattr(o,'location',(d*.42,9,-3)),setattr(o,'rotation_euler',(0,d*.9+.5*sin(t*15+i),0))) for i,(o,d) in enumerate(zip(Q,(-1,1)))]
        for o,vx,vz,k,d in K: a=(t*2.2+k)%1;o.location=(d*.32+vx*.5*a,.90,2.0+vz*.6*a-1.4*a*a)
        grow(T,t,1.30);camh(mix((-.8,-2.5,1.),(0,-2.7,1.5),ease(p)),(0,.8,1.35),27,t,.010)
    return u
def j_money():
    W_((.02,.03,.055),.7);floor((.10,.12,.18),.5);b=mat('eub2',(.62,.40,.10),.7,noise=14);w=mat('bnd',(.85,.82,.70),.8);S_=[]
    r=random.Random(4)
    for i in range(5):
        for j in range(5):
            for k in range(3+((i*j)%4)+3*(i==2)): e=emp((-.92+.46*i,.7+.34*j,.06+.115*k),None,(0,0,r.uniform(-.1,.1)));box((0,0,0),(.40,.26,.105),b,e,bev=.012);box((0,0,0),(.09,.265,.110),w,e,bev=.004);S_.append((e,.012*len(S_)))
    T=big('€100 BILLION',(0,.5,2.32),.285,Y_(2.3),.03);light((-1.8,-2.8,3.4),(0,1,.8),380,.5,WARM);light((2.4,-2,2.4),(.4,1,.6),190,.5,(.5,.7,1))
    def u(p,t): [setattr(e,'scale',(pops(t,min(d,1.5),14),)*3) for e,d in S_];grow(T,t,.35);camh(mix((.4,-2.2,.7),(0,-2.7,1.5),ease(p)),(0,.9,1.05),26,t,.012)
    return u
def j_guess():
    room((.20,.05,.36));T=big('?',(0,.6,2.1),1.5,Y_(2.4),.05);key3((0,.5,1.5),1.)
    def u(p,t): T.rotation_euler=(pi/2 if 0 else T.rotation_euler[0],.18*sin(t*11),0);k=pops(t,.02,9);T.scale=(k,)*3;camh((0,-2.5,1.6),(0,.5,1.68),26,t,.012)
    return u
def j_broke():
    W_((.03,.02,.05),.6);floor((.14,.12,.18),.4);h=emp((0,1.1,1.35));m=mat('hrt',(1,.05,.12),.35,emit=.7);P=[emp((0,0,0),h) for _ in range(2)]
    for d,q in zip((-1,1),P): sph((d*.27,0,.18),(.34,.20,.32),m,q);[sph((d*(.27-.045*i),0,.10-.10*i),(.30-.045*i,.18-.02*i,.16),m,q,seg=20) for i in range(6)];[box((d*(.03+.05*(i%2)),-.01,.34-.13*i),(.10,.36,.10),mat('hrd',(.35,.0,.03),.6),q,bev=0,rot=(0,.78,0)) for i in range(7)]
    e=[emp((0,.6,.35)),emp((0,.6,.35))];j=jet(None,.0001);g=ger((-.74,.5,0),-.9,'flat',.80);f=fra((.74,.5,0),.9,'flat',.80);T=big('THEY BROKE UP',(0,.4,2.62),.28,RG(),.03);key3((0,.8,1.3),1.15)
    def u(p,t): k=ease((t-.28)/.25);[(setattr(q,'location',(d*.26*k,0,-.10*k)),setattr(q,'rotation_euler',(0,d*.32*k,0))) for d,q in zip((-1,1),P)];h.scale=(1+.06*sin(t*20)*(1-k),)*3;[(a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.6,lid=.4,head=(-.12,0,0)),a.idle(1.)) for a in(g,f)];grow(T,t,.30);camh(mix((.3,-2.2,1.3),(0,-2.6,1.5),ease(p)),(0,.7,1.55),26,t,.010+.05*math.exp(-abs(t-.32)*10))
    return u
def j_boss():
    room((.30,.10,.05));g=ger((-.60,.75,0),.7,'open',.98);f=fra((.60,.75,0),-.7,'open',.98);h=emp((0,.45,1.25));cyl((0,0,0),.24,.16,WHT(),h,r2=.30,bev=.03);cyl((0,0,-.09),.25,.07,mat('hb_',(.02,.03,.10),.5),h);box((0,-.22,-.12),(.32,.18,.03),BLK(),h,bev=.03);star((0,-.27,.0),.07,GOLD(),h);T=[big('ME!',(-.55,.4,2.55),.34,DEY()),big('MOI!',(.55,.4,2.55),.34,FRB())];key3((0,.5,1.4),1.1)
    def u(p,t):
        s=.12*sin(t*9);h.location.x=s;h.rotation_euler=(0,.25*sin(t*9),0);[(a.pose(la=(1.45,-.12),ra=(1.45,-.12),le=.35,re=.35,brow=-.6,lean=-.18,head=(0,.06*sin(t*26+i),0)),a.idle(1.),a.mouth('open' if sin(t*13+i*3.1)>-.2 else 'flat')) for i,a in enumerate((g,f))];g.root.location.x=-.60+s;f.root.location.x=.60+s
        T[0].scale=(pops(t,.15)*(1.12 if sin(t*13)>0 else .92),)*3;T[1].scale=(pops(t,.65)*(1.12 if sin(t*13)<0 else .92),)*3;camh(mix((.3,-2.2,1.3),(0,-2.45,1.5),ease(p)),(0,.5,1.60),26,t,.012)
    return u
# ================================================================ FRIENDS
def k_back():
    W_((.03,.045,.09),.6);floor((.10,.12,.18),.6);g=ger((-.42,.8,0),-1.1,'flat',.96);f=fra((.42,.8,0),1.1,'flat',.96);r=random.Random(7);F=[(sph((0,0,-9),r.uniform(.010,.022),mat('snw',(.9,.95,1),.5,emit=.8),None,seg=6),r.uniform(-1.5,1.5),r.uniform(-.8,2.4),r.random()) for _ in range(80)];light((0,2.6,3.2),(0,.8,1.2),260,1.,(.55,.70,1));light((-1.6,-2.8,2.6),(0,.8,1.2),70,.8,(.7,.8,1))
    def u(p,t): [(a.pose(la=(.25,.10),ra=(.25,.10),le=.3,re=.3,brow=.5,lid=.4,look=(0,-.7),head=(.22,0,0)),a.idle(.6)) for a in(g,f)];[setattr(o,'location',(x+.08*sin(t+k*9),y,3.0*(1-((k+t*.12)%1)))) for o,x,y,k in F];camh(mix((0,-3.1,1.5),(0,-2.6,1.45),ease(p)),(0,.7,1.30),26,t,.002)
    return u
def k_deal():
    W_((.50,.34,.22),.8);floor((.46,.28,.16),.6);box((0,3.2,2),(16,.1,9),mat('wmw',(.72,.50,.32),.8),None,bev=0);g=ger((-.52,.8,0),.95,'smirk',.98);f=fra((.52,.8,0),-.95,'smirk',.98);d=emp((0,1.7,2.35));box((0,0,0),(1.25,.03,.62),PAP(),d,bev=.01);text('FRIENDSHIP',(0,-.025,.10),.155,mat('nvy',(.03,.08,.30),.5),d,ext=.002);text('1963',(0,-.025,-.17),.20,RED(),d,ext=.002);T=big('60+ YEARS',(0,.6,2.92),.30,Y_(2.));light((-2,-2.8,3.4),(0,.7,1.2),340,.7,(1,.80,.55));light((2.4,-2,2.4),(0,.7,1.2),170,.6,(1,.85,.70))
    def u(p,t): k=ease((t-.55)/.6);s=.05*sin(t*9)*(1.2<t<2.6);[(a.pose(la=(.25,.08),ra=(mix(.3,1.25,k)+s,.02),le=.3,re=mix(.4,.15,k),brow=.2,look=(0,0),lean=-.05*k),a.idle(.8)) if q else (a.pose(ra=(.25,.08),la=(mix(.3,1.25,k)+s,.02),re=.3,le=mix(.4,.15,k),brow=.2,lean=-.05*k),a.idle(.8)) for q,a in((0,g),(1,f))];g.root.location.x=mix(-.75,-.52,k);f.root.location.x=mix(.75,.52,k);d.scale=(pops(t,.45,7),)*3;grow(T,t,2.65,1.);camh(mix((.3,-2.8,1.5),(0,-2.45,1.6),ease(p)),(0,.8,1.68),26,t,.003)
    return u
def k_dub():
    W_((.60,.40,.26),.9);floor((.50,.32,.18),.6);box((0,3.2,2),(16,.1,9),mat('wmw',(.72,.50,.32),.8),None,bev=0);g=ger((-.36,.7,0),.15,'grin',1.0);f=fra((.36,.7,0),-.15,'grin',1.0);T=big('THE REAL DUB',(0,.4,2.75),.285,Y_(2.3));C=Conf(40,5,.6);light((-2,-2.8,3.4),(0,.7,1.2),340,.7,(1,.80,.55));light((2.4,-2,2.4),(0,.7,1.2),170,.6,(1,.85,.70))
    def u(p,t): g.pose(la=(1.5,1.0),ra=(2.7,.2),le=.3,re=.3,brow=.2,head=(0,.10*sin(t*6),0));f.pose(ra=(1.5,1.0),la=(2.7,.2),le=.3,re=.3,brow=.2,head=(0,-.10*sin(t*6),0));[a.idle(1.) for a in(g,f)];C(t);grow(T,t,.10);camh(mix((0,-2.3,1.5),(0,-2.55,1.6),ease(p)),(0,.5,1.66),26,t,.005)
    return u
def l_end():
    ring_();g=ger((.52,.45,0),-.2,'smirk',1.02);f=fra((-.52,.45,0),.2,'smirk',1.02);b=bag(None,.9);z=pretz(None,.95);r=random.Random(4);B=[(pawn('bywrg'[i%5],(-1.4+.4*(i%8)+.2*((i//8)%2),2.3+.35*(i//8),0),1.7),r.random()*6) for i in range(24)];T=big('WHO YOU GOT?',(0,.3,3.06),.29,Y_(2.3));N=[big('BAGUETTE',(-.50,.1,2.66),.18,FRB()),big('PRETZEL',(.50,.1,2.66),.19,DEY())];La=light((-.55,-.8,4.6),(-.55,.5,.6),0,.15,(.6,.75,1),'SPOT',.38);Lb=light((.55,-.8,4.6),(.55,.5,.6),0,.15,(1,.85,.45),'SPOT',.38)
    def u(p,t):
        a_=1 if .60<t<1.45 else .5*(t>2.3);b_=1 if 1.5<=t<2.3 else .5*(t>2.3);La.data.energy=1000*a_;Lb.data.energy=1000*b_
        for i,(q,on) in enumerate(((f,a_),(g,b_))): q.pose(la=(mix(1.3,2.75,ease(on)),.2),ra=(mix(1.3,2.75,ease(on)),.2),le=mix(1.5,.3,ease(on)),re=mix(1.5,.3,ease(on)),brow=-.3,head=(0,.08*sin(t*6+i*pi),0));q.idle(1.);q.root.location.z=.08*on*abs(sin(t*9+i));q.mouth('open' if on==1 else 'smirk')
        b.location=(-.52,.25,2.36+.08*a_*abs(sin(t*9)));b.rotation_euler=(0,pi/2+.1*sin(t*5),0);b.scale=(.62*pops(t,.62),)*3;z.location=(.52,.25,2.36+.08*b_*abs(sin(t*9)));z.scale=(.42*pops(t,1.5),)*3
        [setattr(o.location,'z',.10*abs(sin(t*8+k))) for o,k in B];grow(N[0],t,.65);grow(N[1],t,1.55);grow(T,t,2.30);camh(mix((-.3,-2.4,1.4),(0,-2.75,1.65),ease(p*1.5)),(0,.5,1.72),26,t,.010)
    return u
CUTS=[(0,a_party,'cut'),(2.25,a_pal,'cut'),(3.82,a_dia,'cut'),(6.22,b_wait,'cut'),(8.45,b_sign,'whip'),(11.72,c_petty,'cut'),(13.32,d_vs,'whip'),(16.38,e_round,'whip'),(17.55,e_speed,'cut'),(21.05,e_rail,'cut'),(22.12,e_aura,'cut'),(23.58,f_late,'whip'),(26.98,f_cook,'cut'),(28.08,g_round,'whip'),(29.10,g_bag,'cut'),(31.65,g_wall,'cut'),(33.95,g_boss,'cut'),(36.18,h_cups,'whip'),(39.92,h_awk,'cut'),(41.22,i_nuke,'cut'),(44.70,j_build,'whip'),(47.02,j_money,'cut'),(49.08,j_guess,'cut'),(49.75,j_broke,'cut'),(51.05,j_boss,'cut'),(53.10,k_back,'black'),(55.08,k_deal,'cut'),(59.05,k_dub,'cut'),(60.42,l_end,'whip')]
END=64.5
