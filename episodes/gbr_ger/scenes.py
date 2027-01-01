"""UK vs. Germany, a friendly debate on the 3D flag map: the tea maker in British tanks, the 1986 demonstration with a beer on a tank gun, the royal family's German name until 1917, soldiers, tanks, aircraft carriers, the island problem, the treaty of 2025 in which both promise to help each other, and the Christmas truce of 1914. The war part is quiet. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;gbr=_load('duel','duel.py').gbr;crown=_load('ger_fra','ger_fra/scenes.py').crown;carrier=_load('us_world','us_world/scenes.py').carrier
heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
NAT.update(roy=('bbb',0),tmy=('kkk',0),jry=('kkk',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);UKT=lambda:mat('ukt',(.42,.66,1),.4,emit=2.2);DEY=lambda:mat('dey',(1,.72,.10),.4,emit=2.2)
A_=dict(n='United Kingdom',t='UK',h=.66,flag=('gb',{}),f=gbr,at=(-1.3,52.5),view=(-2.9,53.7,5.5,.76,.05),num=(-9.6,57.6),col=UKT,pc='b',tk=(.22,.27,.13),k=.62,win=2.9)
B_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(10.2,51.9),view=(10.4,50.9,5.4,.74,-.05),num=(10.3,45.9),col=DEY,pc='y',tk=(.20,.22,.17),k=.64,win=2.9)
D=Duel(A_,B_,(-13,25,43,61.5),.44,52.,((9.8,47.4,.24),(11.2,47.3,.26),(12.6,47.4,.24)))
def puffs(n=9,a=.45): m=mat('stm',(.96,.96,.97),.95,alpha=a);return [sph((0,0,-9),(.1,)*3,m,None,seg=12) for _ in range(n)]
def puff(S_,t,o,h=.7,w=.14,k=1.,sp=.8):
    for i,x in enumerate(S_): f=(t*sp+i/len(S_))%1;x.location=(o[0]+w*sin(i*2.4+t)*f,o[1],o[2]+h*f);x.scale=(k*(.04+.13*f),)*3
def teapot(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('tpt',(.93,.92,.88),.2);b=mat('tpb',(.05,.16,.50),.3);lathe([(.01,0),(.16,0),(.27,.10),(.30,.22),(.24,.36),(.10,.42),(.01,.43)],m,e,32);tor((0,0,.22),.300,.022,b,e);sph((0,0,.47),(.05,)*3,b,e,seg=14);tube([(.27,0,.16),(.40,0,.22),(.46,0,.36),(.54,0,.42)],.045,m,e);tube([(-.27,0,.32),(-.44,0,.34),(-.46,0,.18),(-.28,0,.11)],.030,m,e);return e
def tcup(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('tpt',(.93,.92,.88),.2);cyl((0,0,.012),.19,.024,m,e,bev=.01);lathe([(.01,.03),(.07,.03),(.13,.12),(.15,.22),(.135,.22),(.12,.18),(.01,.18)],m,e,28);cyl((0,0,.185),.125,.012,mat('tea',(.30,.10,.02),.15),e);tor((.165,0,.14),.045,.014,m,e,(pi/2,0,0));return e
def beer(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;cyl((0,0,.24),.17,.46,mat('ber',(.95,.52,.05),.12,emit=.25),e,bev=.03);[box((.172*cos(a),.172*sin(a),.24),(.022,.05,.38),mat('bgl',(.95,.75,.35),.1,emit=.15),e,rot=(0,0,a),bev=.008) for a in[i*pi/4 for i in range(8)]];f=mat('bfm',(.97,.96,.92),.9);cyl((0,0,.50),.185,.10,f,e,bev=.04);[sph((.12*cos(a),.12*sin(a),.56),(.085,)*3,f,e,seg=14) for a in[i*pi/3 for i in range(6)]];tor((.24,0,.26),.11,.030,mat('bgl',(.95,.75,.35),.1,emit=.15),e,(pi/2,0,0));return e
def field(c=(.24,.34,.12)): daysky((.30,.55,.90));lawn(c)
def duck(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;y=mat('dky',(1,.66,.03),.35,emit=.15);sph((0,0,.16),(.34,.26,.20),y,e,seg=24);sph((-.22,0,.44),(.18,.17,.17),y,e,seg=22);sph((-.41,0,.41),(.09,.08,.035),mat('dkb',(1,.28,.02),.4),e,seg=14);[sph((-.33,d*.10,.50),(.035,.03,.04),BLK(),e,seg=10) for d in(-1,1)];cap((.28,0,.20),(.42,0,.36),.07,y,e);return e
# ================================================================ HOOK
def a_tea():
    field();T=emp((.12,1.75,0));tank2(T,mat('tuk',(.22,.27,.13),.6),.74,1);z=.93;cyl((0,.10,z),.36,.06,mat('tuk2',(.16,.20,.09),.6),T,bev=.02);P=teapot(T,1.25);P.location=(0,.05,z-.3);c=gbr((-.78,.72,0),.3,'grin',.90);cu=tcup(c.arm[1],.95);cu.location=(0,-.10,-.42);cu.rotation_euler=(-1.55,0,0);S_=puffs(10);C=Conf(26,5,.9);H=hud(('TEA IN A TANK?!',.285,RDK(),.05,2.50),('NOT A JOKE',.40,INK(),2.56,99),y=1.0)
    def u(p,t):
        k=ease(t/.35);P.location=(0,.05,z-.35+.38*k+.03*abs(sin(t*11)));P.rotation_euler=(0,.10*sin(t*11),0);w=T.location+Vector((0,0,1.72));puff(S_,t,(w.x+.05,w.y,w.z-.1),.9,.22,1.25)
        if t<2.5: c.pose(la=(1.9+.3*sin(t*8),.35),ra=(1.35,-.10),le=.3,re=1.2,brow=.5,look=(.5,.4))
        else: c.pose(la=(.5,.2),ra=(1.5,-.30),le=.3,re=1.5,brow=-.1,lid=.45)
        c.idle(1.);c.mouth('grin' if t<2.5 else 'flat');C(t,.3);titles(H,t);camh(mix((.5,-.9,2.2),(0,-2.95,1.70),ease((t-.35)/.9)),mix((.15,1.6,1.75),(0,1.2,1.48),ease((t-.35)/.9)),27,t,.010)
    return u
def a_beer():
    field((.30,.33,.13));G_=mat('bmp',(.28,.19,.10),.95,noise=7);[sph((x,2.0,-.08),(.55,.9,.22),G_,None,seg=20) for x in(-3.4,-2.2,-1.0,.2,1.4,2.6,3.8)];T=emp((0,2.0,0));B=emp((0,0,0),T);B.rotation_euler=(0,0,pi/2);m=mat('tde',(.20,.22,.17),.6);tank2(B,m,.80,1);GN=emp((0,2.0,0));g=mat('tde2',(.15,.165,.125),.55);cyl((.68,0,1.06),.105,1.1,g,GN,(0,pi/2,0));cyl((1.30,0,1.06),.15,.28,g,GN,(0,pi/2,0),bev=.03);M_=beer(GN,.78);M_.location=(1.30,0,1.19);c=ger((.80,.70,0),-.35,'open',.84);H=hud(('GERMAN TANK...',.30,INK(),.05,1.02),('BEER ON THE GUN!!',.255,RDK(),1.08,2.78),('BRO, WHAT?!',.38,RDK(),2.84,99),y=1.0)
    def u(p,t):
        x=mix(-3.2,-.98,ease(t/1.1))+.03*max(0,t-1.1);h=.09*abs(sin(t*6.2));T.location=(x,2.0,h);B.rotation_euler=(.12*sin(t*6.2),0,pi/2);GN.location=(x,2.0,-.235)
        M_.rotation_euler=(0,.03*sin(t*9),0);o=t>2.78;c.pose(la=(2.5+.2*sin(t*12),.2),ra=(2.5-.2*sin(t*12),.2),le=.3,re=.3,brow=.5,look=(-.7,.0)) if not o else c.pose(la=(1.5,.6),ra=(1.5,.6),le=1.4,re=1.4,brow=.95)
        c.idle(1.);c.mouth('open');titles(H,t);k=sm(.85,1.15,t)*(1-sm(2.0,2.3,t));camh(mix((0,-2.95,1.6),(x+1.22,.62,1.28),k),mix((.05,1.4,1.42),(x+1.26,2.0,1.10),k),27,t,.008+.02*(o and t<3.1))
    return u
def b_vs(): return D.vs(.10,.80,.46)
def b_who(): return D.who()
def b_royal():
    W_((.10,.03,.05),.8,(.55,.22,.12));floor((.20,.05,.05),.35);box((0,3.2,2),(9,.1,6),mat('wlr',(.30,.04,.06),.85),None,bev=0);[(box((x,3.05,2),(.20,.12,5),GOLD(),None,bev=.03)) for x in(-2.2,2.2)];box((0,1.0,.02),(1.5,6,.03),mat('crp',(.45,.02,.03),.95),None,bev=0);c=nat('roy',(-.42,.75,0),.2,'flat',.96);nohair(c);hair0(c.head,mat('rhr',(.16,.08,.035),.5));cr=emp((0,.02,.62),c.head);cr.scale=(1.45,)*3;crown(cr);tor((0,0,1.14),.24,.08,mat('erm',(.95,.94,.90),.95,noise=14),c.body);P=emp((.62,1.25,1.02));F_=box((0,0,0),(1.24,.07,1.06),GOLD(),P,bev=.04);pl=[]
    for a,b,cc in(('NAME:','GERMAN',(.95,.94,.90)),('NAME:','WINDSOR',(.05,.22,.52))): e=emp((0,-.045,0),P);box((0,0,0),(1.08,.02,.90),mat('pn%d'%int(cc[0]*9),cc,.7),e,bev=.01);q=INK() if cc[0]>.5 else WE(1.5);text(a,(0,-.02,.16),.17,q,e,ext=.003);text(b,(0,-.02,-.20),.235 if b=='GERMAN' else .205,RDK() if cc[0]>.5 else q,e,ext=.004);pl.append(e)
    light((-2.4,-3,3.8),(0,.9,1.4),520,.6,(1,.86,.70));light((2.6,-2.6,2.8),(0,.9,1.3),260,.6,(.75,.80,1));sg=shades(c.head,True);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,1.0),('THE ROYALS...',.33,Y_(2.3),1.10,2.5),('A GERMAN NAME?!',.265,RG(),2.56,3.54),('1917',.58,WE(2.),3.66,4.68),('NEW NAME, WHO DIS?',.225,Y_(2.3),4.74,99),y=1.0)
    def u(p,t):
        o=t>4.95;f=ease((t-4.72)/.32);P.rotation_euler=(0,0,2*pi*f);hid(pl[0],f>.5);hid(pl[1],f<=.5);hid(sg,not o)
        if t<1.0: c.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.1)
        elif t<2.55: c.pose(la=(.3,.1),ra=(1.5,.55),le=.2,re=.3,brow=.1,look=(.5,0))
        elif not o: c.pose(la=(1.5,.3),ra=(1.5,.3),le=1.5,re=1.5,brow=.95,look=(.8*sin(t*5),0))
        else: cross_(c,brow=-.2)
        c.idle(1.);c.mouth('flat' if t<2.55 else 'open' if not o else 'smirk');titles(H,t);k=sm(2.5,2.75,t)*(1-sm(4.5,4.8,t));camh(mix((.1,-2.9,1.65),(-.2,-1.9,1.75),k),mix((.06,.9,1.48),(-.12,.9,1.62),k),27,t,.007)
    return u
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.18),[dict(i=0,t=0,tt=[('UK',.66,UKT(),1.24,2.98)],kind='pawn',n=18,d=.30,ps=.55,ts=1.3,dt=.05,vals=['50,000','90,000','140,000'],tv=2.10,num=(-10.4,58.4),ns=.34,ne=3.02),dict(i=1,t=3.06,tt=[('GERMANY',.42,DEY(),3.06,4.84)],kind='pawn',n=25,d=.30,ps=.55,ts=3.2,dt=.045,vals=['60,000','120,000','190,000'],tv=3.85,num=(4.2,57.2),ns=.30,ne=4.86)],(4.90,'0 : 1',.70,1))
def d_tank(): return D.count(('ROUND 2: TANKS',.285,Y_(2.3),.05,.86),[dict(i=0,t=0,tt=[('UK',.66,UKT(),.90,2.52)],kind='tank',n=9,d=.42,k=1.,ts=1.0,dt=.07,vals=['50','120','200+'],tv=1.80,num=(-10.4,58.4),ns=.50,ne=2.56),dict(i=1,t=2.60,tt=[('GERMANY',.42,DEY(),2.60,4.14)],kind='tank',n=13,d=.42,k=1.,ts=2.75,dt=.06,vals=['100','200','300'],tv=3.40,num=(2.6,56.0),ns=.54,ne=4.16)],(4.20,'0 : 2',.70,1))
def d_cook():
    field();PT=emp((0,1.0,0));m=mat('pot',(.10,.10,.115),.35,.5);lathe([(.01,.42),(.62,.42),(.80,.56),(.84,1.02),(.90,1.06),(.86,1.08),(.76,1.03),(.74,.96),(.01,.96)],m,PT,44);cyl((0,0,.965),.745,.02,mat('wtr',(.20,.55,.62),.08),PT);[tor((d*.90,0,.86),.10,.03,m,PT,(pi/2,0,0)) for d in(-1,1)];[cap((.55*cos(a),.55*sin(a),.07),(-.1*cos(a),-.1*sin(a),.16),.07,OAK(),PT) for a in[i*pi/3 for i in range(6)]];FL=[sph((.42*cos(a),.42*sin(a),.25),(.11,.11,.22),mat('flm',(1,.38,.04),.5,emit=5),PT,seg=12) for a in[i*pi/4 for i in range(8)]];c=gbr((0,1.0,.48),0,'open',.90);SA=sweat(c);S_=puffs(14,.35);sg=shades(c.head,True);H=hud(('THE UK IS COOKED',.25,RDK(),.05,1.0),('WAIT FOR IT...',.33,INK(),1.06,99),y=1.0)
    def u(p,t):
        o=t>1.35;[setattr(f,'scale',(.11,.11,.20+.06*sin(t*14+i*2))) for i,f in enumerate(FL)];hid(sg,not o)
        for i,x in enumerate(S_): f=(t*.8+i/14)%1;x.location=(-.7+1.4*((i*.37)%1),.5+.9*((i*.61)%1),1.05+1.2*f);x.scale=(.05+.13*f,)*3
        (c.pose(la=(2.6+.3*sin(t*15),.3),ra=(2.6-.3*sin(t*15),.3),le=.3,re=.3,brow=.9) if t<1.0 else cross_(c,brow=-.3));c.idle(1.);c.mouth('open' if t<1.0 else 'smirk');drip(SA,t);titles(H,t);z=sm(1.0,1.5,t);camh(mix((0,-2.9,1.75),(0,-1.5,1.95),z),mix((0,1.0,1.40),(0,1.0,1.88),z),27,t,.006)
    return u
def e_sea():
    def ex(M,F):
        C_=[(carrier(None,.155,jets=True,det=True),M.P(lo,la,0)) for lo,la in((2.1,57.9),(3.4,55.9))];d=duck(None,.62);dp=M.P(6.6,55.0,0);N=num(tuple(M.P(-10.2,58.5,.62)),['1','2'],1.0,WE(1.9),1.40,end=2.52);Z=num(tuple(M.P(3.0,56.9,.62)),['0'],1.0,WE(1.9),3.28,end=4.5)
        def X(t,v):
            for i,(o,q) in enumerate(C_): a=ease((t-1.35-.3*i)/.40);o.location=q+Vector((0,0,-.45+.47*a+.012*sin(t*3+i)));o.rotation_euler=(0,0,2.6+.04*sin(t*2+i));hid(o,2.72<t<4.45)
            a=ease((t-3.45)/.25);d.location=dp+Vector((.10*sin(t*2),0,-.6+.6*a+.03*sin(t*6)));d.rotation_euler=(0,.10*sin(t*6),.5);N(t);Z(t)
        return X
    return D.count(('ROUND 3: THE SEA',.265,Y_(2.3),.05,1.0),[dict(i=0,t=0,tt=[('UK',.66,UKT(),1.06,2.50)],tv=1.45,zoom=1.06),dict(i=1,t=2.62,tt=[('GERMANY',.42,DEY(),2.62,3.28),('ZERO?!',.52,RG(),3.32,4.50)],zoom=1.06)],(4.58,'1 : 2',.70,0),extra=ex)
# ================================================================ STRATEGY
def g_isl():
    M=D.map();F=D.figs(M,1.1);R=[(7.0+(1.9-7.0)*i/8,54.1-1.3*i/8+.5*sin(i/8*pi)) for i in range(9)];dm=mat('dts',(1,.20,.10),.4,emit=1.6);DT=[sph(tuple(M.P(lo,la,.05)),(.055,)*3,dm,None,seg=12) for lo,la in R];Q=text('?',tuple(M.P(4.3,54.9,.55)),.95,RG(),ext=.02);a=D.V(M,0,.92);b=D.V(M,1,.98);c=(M.P(4.2,52.9,.2),5.7,.80,.0);H=hud(('ONE PROBLEM...',.31,Y_(2.3),.05,1.10),('AN ISLAND!!',.38,UKT(),1.18,2.44),('GERMANY, HOW?!',.30,DEY(),2.50,99),y=1.0)
    def u(p,t):
        for i,o in enumerate(DT): o.scale=(.055*pops(t,2.55+.09*i,9)+.0005,)*3
        Q.scale=(pops(t,3.3,8)+.001,)*3;F[0].pose(la=(2.5,.2),ra=(1.3,.9+.2*sin(t*10)),le=.2,re=.3,brow=.3) if t<2.4 else cross_(F[0],brow=-.2);F[1].pose(la=(.4,.1),ra=(2.2,-.35),le=.4,re=1.9,brow=.7,look=(-.7,.1));[x.idle(1.) for x in F];F[0].mouth('grin');F[1].mouth('flat');titles(H,t);v=fly((a[0],a[1]*(1.35-.35*ease(t/.9)),a[2],a[3]+.25*sin(t*.9)),b,(t-2.3)/.45,3.);v=fly(v,c,(t-3.0)/.45,1.) if t>3.0 else v;look(*v,t=t,amt=.008)
    return u
def ferry(k=1.):
    e=emp((0,0,0));e.scale=(k,)*3;w=mat('fry',(.93,.93,.92),.4);b=mat('fry2',(.05,.20,.50),.5);box((0,0,.25),(4.6,1.3,.75),b,e,bev=.14);box((0,0,.80),(4.3,1.24,.45),w,e,bev=.06);box((.25,0,1.25),(3.0,1.05,.45),w,e,bev=.06);box((.7,0,1.65),(1.3,.9,.36),w,e,bev=.06);bxs([(-1.9+.32*i,-.63,.85,.18,.02,.14) for i in range(13)]+[(-1.1+.32*i,-.535,1.28,.18,.02,.14) for i in range(9)],mat('fwn',(.05,.12,.20),.1),e);cyl((-.35,0,1.85),.20,.70,mat('fnl',(.80,.05,.05),.4),e,bev=.03);return e
def g_ferry():
    daysky((.35,.60,.92));s=Sea(cy=11.5,w=46,d=14,amp=.05,col=(.03,.22,.34));box((0,1.0,-.10),(30,7.,.20),mat('pier',(.42,.42,.43),.9,noise=6),None,bev=0);FE=ferry(.95);BO=emp((.80,1.5,0));r=mat('bth',(.75,.05,.06),.5);box((0,0,.52),(1.0,.8,1.04),r,BO,bev=.03);box((0,-.05,2.12),(1.16,.95,.16),r,BO,bev=.04);[cap((d*.44,-.32,1.0),(d*.44,-.32,2.1),.04,WHT(),BO) for d in(-1,1)];box((0,.34,1.55),(.95,.05,1.1),mat('bthi',(.90,.85,.72),.8),BO,bev=0);text('TICKETS',(0,-.55,2.06),.185,WE(1.5),BO,ext=.004);k=gbr((.80,1.62,.30),-.1,'flat',.80);g=ger((-.38,.80,0),.45,'grin',.92);tk=emp((0,-.05,-.50),g.arm[1]);box((0,0,-.05),(.34,.02,.20),mat('tkk',(1,.85,.25),.7,emit=.2),tk,bev=.01);TS=[]
    for i in range(5): e=emp((-1.35-.55*i,2.3+1.1*i,0));tank2(e,mat('tde',(.20,.22,.17),.6),.40,1);e.rotation_euler=(0,0,.9);TS.append(e)
    H=hud(('BY FERRY?!',.40,RDK(),.05,.86),('1 TICKET...',.38,INK(),.92,1.50),('300 TANKS PLEASE',.255,RDK(),1.55,99),y=1.0)
    def u(p,t):
        s.set(t);FE.location=(mix(2.4,.2,ease(t/1.3)),8.2,-.1+.04*sin(t*2));[setattr(e,'location',(e.location.x,e.location.y,.03*abs(sin(t*13+i)))) for i,e in enumerate(TS)];g.pose(la=(.4,.15),ra=(1.75+.12*sin(t*10),.05),le=.3,re=.3,brow=.4,look=(.5,.1));g.idle(1.);g.mouth('open' if t>.9 and sin(t*15)>-.3 else 'grin');k.pose(la=(.9,.2),ra=(.9,.2),le=1.2,re=1.2,brow=.95 if t>1.5 else .1,look=(-.5,0) if t<1.5 else (-.9,.1));k.idle(1.);k.mouth('flat' if t<1.5 else 'open');titles(H,t);camh(mix((.3,-2.4,1.5),(-.05,-3.0,1.75),ease(t/1.2)),(0,1.3,1.50),27,t,.008)
    return u
# ================================================================ PARTNERS
def h_deal():
    W_((.04,.08,.18),.8,(.20,.25,.45));floor((.08,.10,.18),.35);box((0,3.0,2),(9,.1,6),mat('wl9',(.05,.10,.24),.85),None,bev=0);a=gbr((-.66,.95,0),.35,'grin',.90);b=ger((.66,.95,0),-.35,'grin',.90);box((0,.50,.62),(1.5,.62,.08),OAK(),None,bev=.02);[cap((d*.65,.55,.0),(d*.65,.55,.6),.05,OAK(),None) for d in(-1,1)];PP=emp((0,.45,.67));PP.rotation_euler=(.25,0,0);box((0,0,0),(.72,.46,.02),PAP(),PP,bev=.005);te=emp((0,-.02,.012),PP);te.rotation_euler=(-pi/2,0,0);t1=text('THE DEAL',(0,0,.06),.115,INK(),te,ext=.002);SG=[cap((-.28,-.14,.02),(-.06,-.12,.02),.012,mat('snk',(.05,.15,.7),.6),PP),cap((.06,-.14,.02),(.28,-.12,.02),.012,mat('snr',(.7,.05,.05),.6),PP)];HT=heart_(None,.34);light((-2.6,-3,3.6),(0,.8,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.8,1.3),270,.6,(.75,.80,1));C=Conf(40,6,.8);H=hud(('THE PARTNERS!',.29,WE(2.),.05,.90),('PLOT TWIST!!',.34,RG(),.95,1.66),('2025',.58,Y_(2.3),1.72,3.50),('ATTACK ONE...',.33,RG(),3.56,4.46),('...THE OTHER HELPS!',.215,Y_(2.3),4.52,99),y=1.0)
    def u(p,t):
        w=2.3<t<3.5;q=t>4.5
        for c,d,sh in((a,1,0),(b,-1,1)):
            ar='ra' if d>0 else 'la';ot='la' if d>0 else 'ra';ae='re' if d>0 else 'le';oe='le' if d>0 else 're'
            if q: c.pose(**{ar:(1.45+.16*sin(t*14),-.25),ot:(.3,.1),ae:.15,oe:.2},brow=.3,look=(d*.7,0))
            elif w: c.pose(**{ar:(1.0+.08*sin(t*22+sh),-.22),ot:(.4,.1),ae:.5,oe:.3},brow=.0,look=(d*.5,-.6),lean=.12)
            else: c.pose(**{ar:(1.3,.2),ot:(1.3,.2),ae:1.,oe:1.},brow=.4,look=(0,0))
            c.idle(1.);c.mouth('grin' if not w else 'smirk')
        hid(SG[0],t<2.8);hid(SG[1],t<3.1);HT.location=(0,.95,2.25+.03*sin(t*6));HT.scale=(.34*pops(t,4.75,8)*(1+.07*sin(t*9))+.001,)*3;C(t,4.9) if t>4.9 else C(0,9);titles(H,t);k=sm(2.2,2.5,t)*(1-sm(3.3,3.55,t));camh(mix((0,-2.95,1.65),(0,-1.35,1.95),k),mix((0,.8,1.45),(0,.6,1.05),k),27,t,.007)
    return u
def h_self():
    ring_();a=gbr((.70,.95,0),-.4,'flat',.86);g1=ger((-.72,.70,0),.45,'flat',.92);g2=ger((.05,.60,-9),-.6,'flat',.92);cu=tcup(a.arm[1],1.0);cu.location=(0,-.10,-.42);cu.rotation_euler=(-1.5,0,0);S_=puffs(5);SA=sweat(g1);H=hud(('GERMANY ATTACKS...',.235,DEY(),.05,1.34),('GERMANY HELPS?!',.265,Y_(2.3),1.42,3.50),('GERMANY VS GERMANY',.215,RG(),3.60,99),y=1.0)
    def u(p,t):
        o=t>1.55;f=t>3.55;k=ease((t-1.5)/.3);z=sm(1.5,1.9,t);a.root.location=(mix(.70,.10,z),mix(.95,1.95,z),.34*z);g1.root.location=(-.70,.70,0);g2.root.location=(mix(2.6,.70,k),.70,.25*sin(k*pi)) if t>1.48 else (0,0,-9)
        if f: [c.pose(**{('ra' if d>0 else 'la'):(1.55,-.05),('la' if d>0 else 'ra'):(.4,.2),('re' if d>0 else 'le'):.05,('le' if d>0 else 're'):.3},brow=.95,look=(d*.8,0)) for c,d in((g1,1),(g2,-1))]
        else: fists(g1,t,0,1);fists(g2,t,1,-1)
        (a.pose(la=(2.0,.3),ra=(2.0,.3),le=1.2,re=1.2,brow=.9,look=(-.8,0)) if not o else a.pose(la=(.4,.15),ra=(1.5+.1*sin(t*2),-.28),le=.3,re=1.45,brow=.2 if not f else .5,look=(.8*sin(t*4),-.2)));[c.idle(1.) for c in(a,g1,g2)];a.mouth('open' if not o else 'smirk');g1.mouth('flat' if not f else 'open');g2.mouth('flat' if not f else 'open');drip(SA,t if f else -9);hid(cu,not o);puff(S_,t,(.30,1.4,1.75),.4,.08,.6) if o else [setattr(x,'location',(0,0,-9)) for x in S_];titles(H,t);q=ease((t-3.5)/.25);camh(mix((-.3,-2.9,1.35),(0,-3.0,1.7),sm(1.3,1.7,t)),(0,.9,1.50),mix(28,26,q),t,.008)
    return u
# ================================================================ CHRISTMAS 1914 (quiet)
def snowy():
    W_((.03,.045,.12),.9,(.16,.18,.34));box((0,10,-.05),(60,60,.1),mat('snw',(.72,.78,.90),.95,noise=5),None,bev=0);[sph((x,y,-.2),(1.8,1.1,z),mat('snw',(.72,.78,.90),.95,noise=5),None,seg=22) for x,y,z in((-3.4,8,.9),(-.4,10,.8),(2.8,8.6,1.0))];light((-3.5,-2.5,4.5),(0,1,1),430,1.4,(.62,.72,1));light((3,4.5,2.4),(0,1,1.1),220,.8,(1,.62,.30));r=random.Random(9);m=mat('flk',(.95,.97,1),.9,emit=.5);return [(sph((0,0,-9),r.uniform(.010,.020),m,None,seg=6),r.uniform(-2.2,2.2),r.uniform(-1,5),r.random()) for _ in range(70)]
def fall(S_,t): [setattr(o,'location',(x+.08*sin(t+f*9),y,3.6-3.6*((f+t*.11)%1))) for o,x,y,f in S_]
def xtree(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;g=mat('xtg',(.03,.14,.06),.95,noise=12);cyl((0,0,.10),.05,.2,OAK(),e);[cyl((0,0,.36+.24*i),.36-.08*i,.38,g,e,r2=.02) for i in range(4)];C_=mat('cnd',(.95,.92,.80),.7);F=mat('cdf',(1,.62,.18),.4,emit=14)
    for i in range(10): a=i*2.4;z=.28+.085*i;R=max(.06,.33-.030*i);cyl((R*cos(a),R*sin(a),z+.03),.012,.08,C_,e);sph((R*cos(a),R*sin(a),z+.09),(.016,.016,.028),F,e,seg=8)
    return e
def sold(loc,rz,side,mood='flat',k=.90):
    """soldiers of 1914: khaki with a peaked cap, grey with a round field cap"""
    c=nat('tmy' if side==0 else 'jry',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('sh%d'%side,((.16,.07,.025),(.30,.18,.07))[side],.5));m=mat('un%d'%side,((.26,.21,.11),(.20,.24,.25))[side],.95,noise=14)
    for o in c.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(KN): o.data.materials[0]=m
    cyl((0,.02,.63),.355,.17,m,H,bev=.03)
    if side==0: sph((0,-.30,.56),(.23,.16,.028),BLK(),H)
    else: tor((0,.02,.59),.352,.024,mat('rdb',(.45,.04,.04),.9),H);sph((0,-.34,.65),(.03,.02,.03),WHT(),H,seg=10)
    tor((0,0,1.14),.23,.075,mat('scf%d'%side,((.40,.08,.06),(.10,.20,.34))[side],.95,noise=12),c.body);return c
KN='j_k'
def i_truce():
    s=snowy();a=sold((-1.0,1.3,0),.5,0);b=sold((1.0,1.3,0),-.5,1);X=[xtree((-1.9,4.2,0),1.0),xtree((1.7,4.6,0),1.15),xtree((0,6.2,0),1.2)];H=hud(('CHRISTMAS 1914',.285,WE(1.8),.05,1.16),('A REAL WAR',.36,WE(1.6),1.22,2.26),('THEY STOP.',.38,WE(1.6),3.95,99),y=1.0)
    def u(p,t):
        fall(s,t);k=sm(3.4,4.3,t);lo=mix(.95,0,k)
        for c,d in((a,1),(b,-1)): c.pose(la=(.35,.10),ra=(.35,.10),le=.3,re=.3,brow=.5,lid=.15,look=(d*.7,0),head=(.10*(1-k),0,0));c.root.location=(-d*mix(.98,.80,k),1.3,0);c.idle(.5);c.mouth('flat')
        titles(H,t);camh(mix((.0,-2.1,1.9),(0,-2.8,1.60),ease(p)),(0,1.4,1.42),27,t,.003)
    return u
def i_hand():
    s=snowy();a=sold((-1.2,1.0,0),.6,0,'flat');b=sold((1.2,1.0,0),-.6,1,'flat');xtree((0,3.9,0),1.5);ch=emp((0,0,-9));box((0,0,0),(.26,.05,.15),mat('chc',(.16,.06,.02),.4),ch,bev=.015);box((.05,0,0),(.17,.058,.158),mat('chw',(.80,.72,.50),.5),ch,bev=.01);H=hud(('THEY SHAKE HANDS',.245,WE(1.7),.90,1.90),('THEY SHARE CHOCOLATE',.195,WE(1.7),1.96,3.10),('FOR ONE DAY.',.33,Y_(2.1),3.20,99),y=1.0)
    def u(p,t):
        fall(s,t+5);k=sm(0,.8,t);h=.85<t<1.9;g=t>1.95;q=sm(2.0,2.5,t)
        for c,d in((a,1),(b,-1)):
            c.root.location=(-d*mix(1.25,.60,k),1.0,.03*abs(sin(t*8))*(k<1));ar='ra' if d>0 else 'la';ot='la' if d>0 else 'ra';ae='re' if d>0 else 'le'
            c.pose(**{ar:(1.45+(.10*sin(t*9) if h else 0),-.22) if t>.7 else (.4,.1),ot:(.3,.1),ae:.15},brow=.35,look=(d*.7,0));c.idle(.6);c.mouth('flat' if t<1.0 else 'smirk')
        ch.location=(0,.60,1.00) if g else (0,0,-9);ch.scale=(pops(t,1.96,6)+.001,)*3;ch.rotation_euler=(0,.1*sin(t*2),0);titles(H,t);camh(mix((.5,-2.5,1.5),(0,-2.6,1.55),ease(p)),(0,1.0,1.38),27,t,.003)
    return u
def j_end():
    s=snowy();xtree((0,1.3,0),1.15);H=hud(('NEVER AGAIN',.34,WE(1.7),.25,99),y=.96)
    def u(p,t): fall(s,t+9);titles(H,t);camh(mix((.1,-1.9,1.3),(0,-2.3,1.45),ease(p)),(0,1.3,1.02),27,t,.003)
    return u
def m_end(): return D.end(.46,1.04,1.72,2.17)
CUTS=[(0,a_tea,'cut'),(3.13,a_beer,'whip'),(7.25,b_vs,'whip'),(8.58,b_who,'cut'),(10.35,b_royal,'cut'),(16.55,c_sold,'whip'),(22.60,d_tank,'whip'),(27.56,d_cook,'cut'),(29.35,e_sea,'whip'),(34.92,g_isl,'whip'),(38.87,g_ferry,'cut'),(41.70,h_deal,'whip'),(47.20,h_self,'whip'),(52.00,i_truce,'black'),(56.64,i_hand,'cut'),(60.72,j_end,'cut'),(62.28,m_end,'whip')]
END=65.5
