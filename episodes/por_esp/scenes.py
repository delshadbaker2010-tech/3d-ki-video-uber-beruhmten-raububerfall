"""Portugal vs. Spain, a friendly debate on the 3D flag map: the zip line that lands one hour earlier, the last-minute goal of the 2026 World Cup, soldiers, tanks, the hill and the traps of 1385, NATO on both phones, England as the oldest friend, the line of 1494 and the World Cup they host together in 2030. Generic figures, no real players."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_it=_load('ita_esp','ita_esp/scenes.py');esp=_it.esp;_ar=_load('arg_eng','arg_eng/scenes.py');ball_=_ar.ball_;goal_=_ar.goal_;stad=_ar.stad;Crowd=_ar.Crowd;nohair=_load('egy_tur','egy_tur/scenes.py').nohair;_nb=_load('ned_bel','ned_bel/scenes.py');fries=_nb.fries;_du=_load('duel','duel.py');gbr=_du.gbr;lion=_du.lion;World=_load('us_world','us_world/scenes.py').World
NAT.update(ptg=('grr',0),kas=('yry',0),kpo=('gwg',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);PTT=lambda:mat('ptt',(.22,1,.42),.4,emit=2.1);EST=lambda:mat('est',(1,.76,.10),.4,emit=2.1)
def por(loc,rz=0,mood='smirk',k=1.):
    """Portugal: green and red jumper, long green stocking cap with a red rim"""
    c=nat('ptg',loc,rz,mood,k);nohair(c);H=c.head;h=mat('pth',(.035,.018,.010),.5);hair0(H,h);g=mat('ptc',(.01,.24,.08),.85,noise=14);tor((0,.02,.54),.365,.055,JM('r',REDC),H);sph((0,.03,.62),(.37,.35,.24),g,H);tube([(.02,.05,.80),(.22,.05,.88),(.42,.02,.74),(.47,0,.50)],.105,g,H);sph((.47,0,.42),(.085,.085,.085),JM('r',REDC),H,seg=14);people.moustache(H,h,.9);return c
A_=dict(n='Portugal',t='PORTUGAL',h=.42,flag=('pt',{'panel':1}),f=por,at=(-8.05,40.3),view=(-8.5,39.5,4.3,.76,.05),num=(-11.15,38.7),col=PTT,pc='g',tk=(.16,.26,.13),k=.46,win=2.4)
B_=dict(n='Spain',t='SPAIN',h=.56,flag=('es',{'panel':2}),f=esp,at=(-2.7,40.3),view=(-3.6,39.9,6.3,.76,-.05),num=(-3.9,34.5),col=EST,pc='r',tk=(.42,.34,.14),k=.66,win=3.1)
D=Duel(A_,B_,(-22,14,33.6,50),.44,40.,((-.6,42.8,.24),(.8,42.6,.26),(2.0,42.4,.22),(-3.2,37.1,.22)))
# ================================================================ HOOK: the zip line through time
def clock_(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,0),.62,.12,mat('clr',(.12,.12,.14),.4),e,(pi/2,0,0),bev=.02);cyl((0,-.06,0),.54,.04,mat('clw',(.95,.95,.93),.4,emit=.25),e,(pi/2,0,0));[box((.44*sin(a),-.09,.44*cos(a)),(.04,.02,.11),BLK(),e,bev=0,rot=(0,a,0)) for a in[i*pi/6 for i in range(12)]];h=emp((0,-.11,0),e);box((0,0,.15),(.11,.02,.32),INK(),h,bev=0);m=emp((0,-.13,0),e);box((0,0,.20),(.045,.02,.44),RED(),m,bev=0);return e,h,m
def river():
    W_((.30,.52,.80),1.,(.95,.88,.74));clouds(22,10,6,(.96,.94,.90));s=Sea(cx=0,cy=6,w=60,d=40,amp=.05,col=(.02,.13,.16));g=mat('rvb',(.30,.34,.12),.95,noise=7);h=mat('rvh',(.24,.30,.10),.95,noise=5);r=random.Random(3)
    for d in(-1,1):
        box((d*8.4,4,-.1),(7.6,26,1.0),g,None,bev=.2);[sph((d*r.uniform(7,13),r.uniform(9,18),.2),(r.uniform(2.2,4),r.uniform(2,3),r.uniform(1.2,2.6)),h,None,seg=20) for _ in range(5)];[(cap((d*x,y,.4),(d*x,y,1.0),.07,mat('trk',(.20,.11,.05),.9),None),sph((d*x,y,1.35),(.42,.42,.5),mat('olv',(.16,.24,.09),.95,noise=9),None,seg=16)) for x,y in((6.0,4.6),(7.4,5.6),(8.6,3.9))]
        for x,y,w in((6.9,6.6,1.0),(8.4,7.2,1.1),(9.8,6.4,1.0)): box((d*x,y,.9),(w,.9,1.0),WHT(),None,bev=.02);box((d*x,y,1.45),(w*1.1,1.0,.16),mat('rof',(.62,.20,.07),.8),None,bev=.02)
    cap((-7.2,1.2,3.9),(7.2,1.2,2.85),.022,mat('wir8',(.10,.10,.11),.4),None);[cap((d*7.2,1.2,.3),(d*7.2,1.2,4.1 if d<0 else 3.0),.09,mat('pos',(.35,.20,.09),.8),None) for d in(-1,1)];light((-5,-7,8),(0,1,2),1900,1.2,(1,.93,.78));light((6,-6,5),(0,1,2),800,1.2,(.75,.85,1));return s
def rider(x):
    """height of the wire at x"""
    return 3.9-(x+7.2)/14.4*1.05
def a_zip():
    s=river();e=esp((0,1.2,0),0,'open',.90);hl=emp((0,0,0));cap((0,0,0),(0,0,-.62),.025,BLK(),hl);sph((0,0,0),(.10,.06,.08),RED(),hl);cap((-.28,0,-.62),(.28,0,-.62),.03,STEEL(),hl);c1,h1,m1=clock_((-5.6,1.9,2.35),.80);h1.rotation_euler=(0,0,0);F=[_nb_flag('es',-7.9,1.9,3.0),_nb_flag('pt',6.2,1.9,2.6)];[cap((-5.6,1.95,.3),(-5.6,1.95,2.0),.05,DST(),None)];H=hud(('A TIME MACHINE?!',.255,INK(),.10,1.95),('START: SPAIN',.34,RDK(),2.02,2.90),('LAND: PORTUGAL',.28,mat('dkg',(.0,.20,.06),.5),2.96,99),y=1.02)
    def u(p,t):
        s.set(t);k=ease(max(0,t-.25)/3.5);x=mix(-6.2,4.6,k);z=rider(x);e.root.location=(x,1.2,z-2.42);e.root.rotation_euler=(0,-.38+.08*sin(t*5),.35);e.pose(la=(3.0,-.05),ra=(3.0,-.05),le=.05,re=.05,brow=.8,look=(.6,-.2));[setattr(l,'rotation_euler',(.35*sin(t*8+i*2),.3,0)) for i,l in enumerate(getattr(e,'leg',[]))];e.idle(1.);e.mouth('open');hl.location=(x,1.2,z);titles(H,t);m1.rotation_euler=(0,0,0);camh((x+mix(.9,-.5,ease(t/2.)),mix(-3.0,-4.0,ease(t/2.)),z-.9+.3*sin(t*2)),(x+.15,1.2,z-1.15),27,t,.012)
    return u
def _nb_flag(c,x,y,z,w=.95,h=.62):
    C=dict(pt=((0,.20,.06),(0,.20,.06),(.62,.01,.02),(.62,.01,.02),(.62,.01,.02)),es=((.60,.01,.02),(1,.60,.02),(1,.60,.02),(.60,.01,.02)))[c];n=len(C);e=emp((x,y,z))
    for i,q in enumerate(C): box(((-w/2+w/n*(i+.5),0,0) if c=='pt' else (0,0,h/2-h/n*(i+.5))),((w/n,.03,h) if c=='pt' else (w,.03,h/n)),mat('fq%s%d'%(c,i),q,.6),e,bev=0)
    if c=='pt': cyl((-w*.1,-.02,0),.11,.02,mat('fqy',(1,.62,.03),.5),e,(pi/2,0,0))
    cap((-w/2-.04,0,h/2+.05),(-w/2-.04,0,-z+.3),.03,STEEL(),e);return e
def a_time():
    s=river();e=esp((5.1,1.0,.40),0,'open',.92);b=por((6.55,1.0,.40),-.2,'smirk',.92);c1,h1,m1=clock_((5.85,2.0,2.95),1.0);cap((5.85,2.06,.3),(5.85,2.06,2.4),.05,DST(),None);_nb_flag('pt',7.5,2.2,2.5);SP=[sph((0,0,-9),(.03,)*3,WE(3.),None,seg=8) for _ in range(14)];H=hud(('ONE HOUR EARLIER?!',.235,RDK(),.05,1.90),('BRO...',.52,INK(),1.96,2.34),('JUST THE TIME ZONE',.225,INK(),2.40,99),y=1.02)
    def u(p,t):
        s.set(t);k=ease((t-.35)/.95);m1.rotation_euler=(0,-2*pi*k,0);h1.rotation_euler=(0,-pi/6*k,0);c1.scale=(1+.12*sin(t*20)*(0<k<1),)*3;o=t>1.9
        for i,q in enumerate(SP): a=i*.45+t*3;q.location=(5.85+.78*cos(a),1.85,2.95+.78*sin(a)) if .3<t<1.5 else (0,0,-9)
        (e.pose(la=(1.25,-.42),ra=(1.25,-.42),le=1.6,re=1.6,brow=.95,look=(.5,.7)) if not o else e.pose(la=(.3,.1),ra=(1.95,-.55),le=.3,re=1.75,brow=.2,lid=.6));b.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=.1,lid=.2) if not o else b.pose(la=(1.0,.75),ra=(1.0,.75),le=1.3,re=1.3,brow=.6,look=(-.6,0))
        for c in(e,b): c.idle(1.)
        e.mouth('open' if not o else 'flat');b.mouth('smirk' if not o else 'open' if sin(t*15)>0 else 'grin');b.root.rotation_euler=(0,.05*sin(t*8)*o,-.25);titles(H,t);camh(mix(mix((5.0,-1.8,1.6),(5.85,-3.0,2.0),ease(t/.7)),(5.85,-2.5,2.0),sm(1.85,2.1,t)),(5.85,1.1,2.15),27,t,.009+.04*math.exp(-abs(t-.4)*8))
    return u
def b_vs(): return D.vs(.04,.76,.62)
def b_who(): return D.who()
def b_nei():
    daysky((.34,.56,.90));lawn((.14,.36,.08));[box((-.0,1.4+.0*i,.0),(.01,.01,.01),WHT(),None) for i in range(1)];[(box((0,-.6+.26*i,.45),(.06,.20,.90),WHT(),None,bev=.02),) for i in range(14)];box((0,1.1,.62),(.04,3.6,.08),WHT(),None,bev=0)
    for d,c in((-1,(.95,.92,.85)),(1,(.96,.80,.48))): box((d*2.1,5.0,1.1),(2.4,1.6,2.2),mat('hsx%d'%d,c,.8),None,bev=.03);o=cyl((d*2.1,5.0,2.55),1.95,.8,mat('rof',(.62,.20,.07),.8),None,(0,0,.785),v=4,r2=.3);box((d*2.1,4.18,.75),(.5,.06,1.3),mat('hd%d'%d,(.05,.25,.12) if d<0 else (.5,.05,.04),.5),None,bev=.02)
    a=por((-.68,.75,0),.3,'grin',.95);b=esp((.68,.75,0),-.3,'grin',.95);light((-3,-4,5),(0,1,1.2),620,.8,(1,.93,.78));light((3,-3,3),(0,1,1.2),240,.8,(.7,.82,1));H=hud(('JUST A SCENARIO',.27,INK(),.04,.98),('NEIGHBORS!',.38,RDK(),1.04,99),y=1.0)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d<0 else 'la'):(2.3+.25*sin(t*13+d),.2),('la' if d<0 else 'ra'):(1.1,-.2)},le=.5,re=.5,brow=.4,look=(d*.8,0));c.idle(1.);c.mouth('grin')
        titles(H,t);camh(mix((-1.1,-2.2,1.2),(0,-2.9,1.7),ease(t/1.4)),(0,.8,1.5),27,t,.008)
    return u
def b_foot():
    A=Crowd(stad(True,75,6));goal_(2.4,1.45,2.05);g=por((0,2.15,0),0,'flat',.92);gm=mat('glv',(.95,.45,.05),.6);[sph((0,-.02,-.44),(.125,.115,.145),gm,q,seg=16) for q in g.arm];s=esp((-.55,.1,0),2.6,'grin',.96);bl=ball_(.17);C=Conf(70,3,.9);dr=sweat(g);H=hud(('WORLD CUP 2026',.28,Y_(2.3),.10,1.20),('HOLDING ON...',.33,PTT(),1.26,2.62),("90'",.62,WE(2.),2.68,3.28),('GOOOAL!!',.52,RG(),3.34,3.95),('SPAIN!',.56,EST(),4.0,4.36),('BYE, NEIGHBOR!',.29,WE(2.),4.42,99),y=1.0)
    def u(p,t):
        o=t>3.34;A(t,.28 if o else .10);k=min(1,max(0,(t-3.02)/.32));bl.location=(mix(-.25,.75,k),mix(-.35,2.7,k),.17+1.0*sin(k*1.5));bl.rotation_euler=(-t*9 if 0<k<1 else 0,0,0)
        sw=.10*sin(t*7)*(t>1.2);g.root.location=(-.1+.10*sin(t*4),2.15,0 if t<1.2 else mix(.34,0,ease((t-3.4)/.2)));g.root.rotation_euler=(0,sw*(not o),0 if t<4.4 else -.3);(fists(g,t,0,0) if t<1.2 else g.pose(la=(3.05,.02),ra=(3.05,.02),le=.02,re=.02,brow=.9,look=(.3*sin(t*9),-.4)) if not o else g.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.95));g.idle(1.);g.mouth('flat' if not o else 'open');drip(dr,t if not o else -1)
        s.root.location=(mix(-.75,-.78,ease((t-2.7)/.3)),mix(-.2,.15,ease((t-2.7)/.3)),.20*abs(sin(t*10))*o);s.root.rotation_euler=(0,0,2.6 if t<3.5 else 0);(s.pose(la=(.6,.3),ra=(-.5,.2),le=.5,re=.5) if not o else yes(s) if t<4.35 else s.pose(la=(.5,.1),ra=(2.5+.35*sin(t*15),.1),le=.3,re=.3,brow=.4));s.idle(1.);s.mouth('open' if o and sin(t*13)>-.4 else 'grin');C(t,3.36) if o else C(0,9)
        z=sm(1.0,1.4,t)*(1-sm(3.38,3.7,t));titles(H,t);camh(mix(mix((-.9,-3.2,1.2),(.1,-3.6,1.8),ease(t/2.)),(.30,-.55,1.9),z),mix((0,1.0,1.5),(0,2.2,1.72),z),27,t,.009+.06*math.exp(-abs(t-3.36)*8))
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.10),[dict(i=0,t=0,tt=[('PORTUGAL',.42,PTT(),1.16,3.00)],kind='pawn',n=8,d=.30,ps=.36,ts=1.3,dt=.08,vals=['10,000','20,000','25,000'],tv=2.35,nz=.25,ns=.25,ne=3.05),dict(i=1,t=3.14,tt=[('SPAIN',.56,EST(),3.14,5.35)],kind='pawn',n=24,d=.40,ps=.55,ts=3.4,dt=.06,vals=['40,000','80,000','120,000'],tv=4.40,ns=.46,ne=5.4)],(5.48,'1 : 0',.70,1))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,.95),[dict(i=0,t=0,tt=[('PORTUGAL',.42,PTT(),1.0,2.10)],kind='tank',n=4,d=.40,k=.46,ts=1.1,dt=.12,vals=['10','20','34'],tv=1.55,nz=.25,ns=.42,ne=2.15),dict(i=1,t=2.25,tt=[('SPAIN',.56,EST(),2.25,2.90),('ABOUT 300!',.38,WE(2.),2.96,4.08)],kind='tank',n=22,d=.46,k=.80,ts=2.4,dt=.05,vals=['100','200','300'],tv=2.98,ns=.54,ne=4.1)],(4.18,'2 : 0',.70,1))
def d_cook():
    W_((.05,.03,.03),.6);floor((.14,.07,.05),.6);box((0,3.0,2),(9,.1,6),mat('kwl',(.34,.13,.06),.8,noise=5),None,bev=0);pt=mat('ptb',(.10,.10,.12),.35,.6);lathe([(.01,.18),(.62,.20),(.84,.45),(.88,.95),(.94,1.0),(.84,1.0),(.80,.9)],pt,None,40,loc=(0,.9,0));cyl((0,.9,.86),.80,.05,mat('sup',(.62,.22,.04),.25),None);[tor((d*.95,.9,.80),.12,.03,pt,None,(0,pi/2,0)) for d in(-1,1)];FL=[sph((.75*cos(a),.9+.5*sin(a),.10),(.11,.11,.22),mat('flm',(1,.35,.03),.4,emit=6),None,seg=12) for a in[i*.52 for i in range(12)]];ST=[sph((0,0,-9),(.12,.12,.12),mat('stm',(.9,.9,.9),.9,alpha=.30),None,seg=12) for _ in range(9)];CR=[cyl((x,y,.92),.10,.05,mat('car',(1,.30,.02),.5),None) for x,y in((-.55,.5),(.5,.45),(.1,.25))];a=por((0,.95,.42),0,'flat',.92);sg=emp((0,0,0),a.head);m=mat('lens',(.006,.006,.008),.06);[box((d*.15,-.42,.30),(.24,.05,.16),m,sg,bev=.03) for d in(-1,1)];box((0,-.42,.34),(.14,.04,.03),m,sg,bev=0);light((0,-.9,.25),(0,.9,.9),90,.5,(1,.4,.1));key3((0,.9,1.5),1.2);H=hud(('PORTUGAL IS COOKED',.225,RG(),.05,1.50),('OR IS IT?!',.46,Y_(2.3),1.58,99),y=1.0)
    def u(p,t):
        o=t>1.52
        for i,f in enumerate(FL): f.scale=(.11,.11,.20+.09*sin(t*15+i*2))
        for i,q in enumerate(ST): f=(t*.7+i/9)%1;q.location=(.6*sin(i*2.4),.9+.4*cos(i*2.4),1.0+1.4*f);q.scale=(.05+.07*f,)*3
        for i,q in enumerate(CR): q.location.z=.93+.03*sin(t*5+i*2);q.rotation_euler=(.2*sin(t*4+i),.2*cos(t*3+i),0)
        (a.pose(la=(.7,.9),ra=(.7,.9),le=1.0,re=1.0,brow=.9,look=(.3*sin(t*5),-.2)) if not o else cross_(a,brow=-.3,lid=.1));a.root.location.z=.42+.02*sin(t*6)+.22*ease((t-1.5)/.25);sg.location.z=mix(1.6,0,ease((t-1.85)/.25));hid(sg,t<1.85);a.idle(1.);a.mouth('open' if not o else 'smirk');z=sm(1.5,1.8,t);titles(H,t);camh(mix(mix((-.9,-2.2,2.2),(.2,-2.6,1.9),ease(t/1.3)),(0,-1.45,1.95),z),(0,.9,mix(1.45,1.80,z)),27,t,.008)
    return u
# ================================================================ STRATEGY: 1385, a hill and many holes
def knight(kind,loc,rz=0,mood='flat',k=1.):
    c=nat(kind,loc,rz,mood,k);nohair(c);H=c.head;st=mat('arm',(.52,.54,.58),.3,.8);lathe([(.45,.0),(.445,.10),(.41,.23),(.28,.37),(.01,.46)],st,H,32).location=(0,.05,.50);tor((0,.05,.50),.44,.035,st,H);sph((0,.05,1.02),(.07,.07,.12),RED() if kind=='kas' else mat('ptc',(.01,.24,.08),.85),H,seg=12);return c
def hill():
    W_((.38,.50,.66),1.,(.96,.86,.64));clouds(20,10,6,(.97,.92,.84));box((0,10,-.06),(50,44,.1),mat('fld5',(.32,.33,.11),.95,noise=7),None,bev=0);r=random.Random(5);[(cap((x,y,0),(x,y,.8),.07,mat('trk',(.20,.11,.05),.9),None),sph((x,y,1.35),(.55,.55,.75),mat('tre',(.10,.20,.06),.95,noise=7),None,seg=16)) for x,y in((-5.2,8.5),(5.4,9.),(-4.4,12.),(4.6,13.),(-6.5,15.),(6.8,15.5))];light((-4,-5,7),(0,2,1.2),1000,1.,(1,.92,.74));light((4,-4,4),(0,2,1.2),420,1.,(.75,.85,1))
def f_hill():
    hill();AR=[];r=random.Random(2)
    for i in range(11): x,y=((i%4)-1.5)*1.05+.5*(i//4%2),8.5+1.3*(i//4);AR.append((knight('kas',(x,y,0),0,'open',.92),x,y,r.random()*6))
    sph((0,.9,-1.05),(2.6,1.6,1.25),mat('hll',(.24,.34,.10),.95,noise=8),None,seg=40);a=por((0,.75,.19),pi,'smirk',.92);sh=emp((0,0,0),a.arm[1]);cap((0,-.05,-.9),(0,-.05,.25),.025,mat('wdd',(.45,.24,.09),.7),sh);box((0,-.05,-1.0),(.22,.04,.28),STEEL(),sh,bev=.02);DI=[sph((0,0,-9),(.06,.06,.06),mat('drt',(.22,.12,.05),.95),None,seg=8) for _ in range(12)];H=hud(('1385',.62,INK(),.10,.98),('A HUGE ARMY!!',.31,RDK(),1.06,2.46),('ONE HILL...',.38,INK(),2.52,3.60),('DIG HOLES!!',.40,RDK(),3.66,99),y=1.0)
    def u(p,t):
        for c,x,y,f in AR: c.root.location=(x,y-1.35*max(0,t-.3),.12*abs(sin(t*11+f)));w=sin(t*11+f);c.pose(la=(1.1*w,.1),ra=(2.6+.2*w,.15),le=.5,re=.2,brow=-.7);c.root.rotation_euler=(.08,.05*w,0);c.idle(1.);c.mouth('open')
        o=t>3.55;tu=sm(2.35,2.6,t);a.root.rotation_euler=(0,0,pi*(1-tu)+.3*tu);g=sin(t*13);a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.6,re=1.6,brow=-.2,lid=.25) if not o else a.pose(la=(1.0+.4*g,-.35),ra=(1.1+.4*g,-.30),le=.5,re=.4,brow=-.3,look=(0,-.6),lean=.18);hid(sh,not o);a.idle(1.);a.mouth('smirk' if sin(t*3)>-.6 else 'grin')
        for i,q in enumerate(DI): f=(t*1.9+i/12)%1;q.location=(.3+.9*f+.1*sin(i*3),.45+.2*sin(i),.35+1.3*f*(1.25-f)*1.6) if o else (0,0,-9)
        titles(H,t);z=sm(2.3,2.65,t);camh(mix(mix((1.0,-2.6,2.5),(.2,-3.0,2.35),ease(t/2.)),(.1,-2.3,1.75),z),mix((0,3.2,1.35),(0,.9,1.70),z),27,t,.008+.01*(t<2.4))
    return u
def f_trap():
    hill();hm=mat('hol',(.012,.008,.005),.95);P=((-.72,.7),(.74,1.0),(-.02,1.9));HO=[]
    for x,y in P: HO.append((cyl((x,y,.004),.46,.02,hm,None),tor((x,y,.02),.47,.06,mat('drt',(.22,.12,.05),.95),None)))
    K_=[knight('kas',(x,y,0),0,'open',.90) for x,y in P];DU=[[sph((0,0,-9),(.12,.12,.10),mat('dst7',(.70,.58,.42),.95,alpha=.6),None,seg=10) for _ in range(6)] for _ in P];a=por((0,.2,-9),0,'grin',.98);C=Conf(60,6,.8);TR=(.30,.72,1.18);H=hud(('TRAP!',.48,RDK(),.34,.74),('TRAP!!',.56,RDK(),.78,1.18),('TRAP!!!',.64,RDK(),1.22,1.95),('LITTLE PORTUGAL...',.25,INK(),2.02,2.80),('WINS!!',.60,RDK(),2.86,3.42),('2 : 1',.70,INK(),3.48,99),y=1.0)
    def u(p,t):
        for c,(x,y),t0,ds in zip(K_,P,TR,DU):
            k=max(0,t-t0);z=-1.55*ease(k/.20) if k>0 else .10*abs(sin(t*12+x));z=mix(z,-.62,ease((k-.45)/.25)) if k>.45 else z;c.root.location=(x,y+2.2*max(0,t0-t),z);w=sin(t*12+x);(c.pose(la=(1.1*w,.1),ra=(2.6,.15),le=.5,re=.2,brow=-.7) if k<=0 else c.pose(la=(2.7,.3),ra=(2.7,.3),le=.1,re=.1,brow=.95,look=(.5*sin(t*6+x),.2)));c.idle(1.);c.mouth('open' if k<.9 else 'flat')
            for i,q in enumerate(ds): f=k/.7;q.location=(x+(.3+.6*f)*cos(i*1.05),y+(.3+.5*f)*sin(i*1.05),.1+.5*f) if 0<f<1 else (0,0,-9);q.scale=(.10+.14*f,)*3
        for (h1,h2),t0 in zip(HO,TR): hid(h1,t<t0-.03);hid(h2,t<t0-.03)
        o=t>1.95;j=ease((t-1.95)/.22);a.root.location=(0,.05,mix(3.5,0,j)+.14*abs(sin(t*9))*(j>=1)) if o else (0,0,-9);yes(a);a.idle(1.);a.mouth('open' if sin(t*12)>-.3 else 'grin');C(t,2.86) if t>2.84 else C(0,9);titles(H,t);z=sm(1.9,2.2,t);camh(mix(mix((-.6,-2.5,2.4),(.3,-2.9,2.5),ease(t/1.5)),(0,-3.0,1.9),z),mix((0,1.2,.95),(0,.6,1.45),z),27,t,.008+sum(.05*math.exp(-abs(t-x-.1)*10) for x in TR)+.05*math.exp(-abs(t-2.17)*8))
    return u
# ================================================================ PARTNERS
CLUB=('France','Belgium','Netherlands','Luxembourg','Germany','Italy','United Kingdom','Denmark','Slovenia','Croatia','Czechia','Poland')
def h_nato():
    M=D.map(CLUB);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(CLUB): R=[M._r(r) for r in ga[n] if min(p[0] for p in r)>-12 and max(p[0] for p in r)<33 and max(p[1] for p in r)>33];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.13,nb,None,wl,.014),1.28+.05*i))
    pb=gm._poly([M._r(ga['Portugal'][0])],M.top-.01,M.top+.03,nb,None,wl,.016);a=por(M.P(-8.05,39.6,M.top+.02),0,'smirk',.62);b=esp(M.P(-3.2,40.9,M.top),0,'open',.86);handset(b,1,False);[lean(c,-.26) for c in(a,b)];ba=emp((0,-.30,.86),a.body);box((0,0,0),(.30,.03,.15),PAP(),ba,bev=.01);text('NATO',(0,-.02,0),.10,mat('ntx',(.01,.07,.45),.5),ba,ext=.003);H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.84),('SPAIN CALLS NATO!',.25,EST(),.90,2.12),('PORTUGAL IS IN NATO',.22,PTT(),2.18,3.56),('AWKWARD!!',.42,RG(),3.62,99))
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        hid(pb,t<2.85);q=t>2.2;o=t>3.6;hid(ba,t<2.85);(b.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3) if not o else b.pose(la=(1.2,-.3),ra=(2.05,-.30),le=1.5,re=1.95,brow=.95,look=(-.9,0)));(cross_(a) if not q else a.pose(la=(2.4+.3*sin(t*13),.15),ra=(.8,-.2),le=.3,re=1.0,brow=.4,look=(.6,0)));[c.idle(1.) for c in(a,b)];b.mouth('open' if not q and sin(t*15)>-.2 else 'flat');a.mouth('grin' if q else 'flat');titles(H,t);v0=(M.P(-3.4,41.5,.5),8.4,.80,-.10);v1=(M.P(-5.9,39.8,.55),5.3,.62,.05);z=sm(2.0,2.6,t);look(v0[0].lerp(v1[0],z),mix(v0[1]*(1.15-.15*ease(t/.8)),v1[1],z),mix(v0[2],v1[2],z),mix(v0[3],v1[3],z),t=t,amt=.007+.04*math.exp(-abs(t-3.64)*8))
    return u
def h_eng():
    room((.10,.16,.34));box((0,.35,.30),(1.2,.6,.60),mat('ktb',(.45,.24,.09),.6,noise=5),None,bev=.03);a=por((-.56,1.0,0),.3,'grin',.94);b=gbr((.56,1.0,0),-.3,'grin',.94);f=fries(None,.72);by=emp((0,0,0),f);[sph((d*.07,-.22,.40),(.035,.02,.045),BLK(),by,seg=10) for d in(-1,1)];tor((0,-.24,.30),.05,.016,mat('pac',(.3,.7,1),.4),by,(pi/2,0,0));HT=[heart_(None,.34) for _ in range(6)];cn=[(box((0,0,-9),(.05,.05,.16),mat('cnd',(.95,.93,.85),.5),None,bev=0)) for _ in(0,)];key3((0,.9,1.5),1.25);H=hud(('THE OLDEST FRIEND...',.215,Y_(2.3),.10,1.76),('ENGLAND!!',.42,WE(2.),1.82,2.40),('600+ YEARS!!',.33,Y_(2.3),2.46,4.28),('OLDER THAN FRIES!!',.235,RG(),4.36,99),y=1.0)
    def u(p,t):
        o=t>1.78;k=ease((t-1.5)/.35);b.root.location=(mix(2.6,.50 if t<4.3 else .62,k),1.0,.10*abs(sin(t*9))*(1.8<t<2.6));h=2.5<t<4.3
        a.root.location.x=-.50 if t<4.3 else -.62
        (a.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(.6,0)) if not o else a.pose(la=(1.45,-.75),ra=(1.5,.1),le=.3,re=.5,brow=.4,look=(.7,0)) if t<4.3 else a.pose(la=(.9,-.3),ra=(1.3,-.1),le=1.,re=.2,brow=.7,look=(.4,-.7)));b.pose(la=(2.4+.2*sin(t*12),.2),ra=(1.1,-.2),le=.3,re=.4,brow=.4,look=(-.7,0)) if t<2.5 else b.pose(la=(1.5,.1),ra=(1.45,-.75),le=.5,re=.3,brow=.4,look=(-.7,0)) if h else b.pose(la=(1.3,-.1),ra=(.9,-.3),le=.2,re=1.,brow=.7,look=(-.4,-.7))
        for i,(c,d) in enumerate(((a,1),(b,-1))): c.root.rotation_euler=(0,d*.06*sin(t*6)*h,d*(.3 if not h else .55));c.idle(1.);c.mouth('open' if (i==0 and t<1.3 and sin(t*15)>0) or (t>4.4 and sin(t*13+i)>0) else 'grin')
        for i,q in enumerate(HT): g=(t*.8+i/6)%1;q.location=(.7*sin(i*2.4),.8,2.05+.7*g) if h else (0,0,-9)
        kf=ease((t-4.36)/.18);f.location=(0,.30,.60+1.8*(1-kf)) if t>4.36 else (0,0,-9);f.rotation_euler=(0,.10*sin(t*14),0);titles(H,t);camh(mix(mix((-.9,-2.0,1.4),(0,-2.7,1.7),ease(t/2.)),(0,-2.3,1.6),sm(4.2,4.5,t)),(0,.8,1.48),27,t,.007+.05*math.exp(-abs(t-1.86)*8)+.05*math.exp(-abs(t-4.5)*8))
    return u
# ================================================================ PLOT TWIST: 1494
def i_split():
    W_((.03,.03,.07),.7);floor((.09,.07,.12),.35);w=World((0,1.5,.10),0,.80,'grin',lon=-32);a=por((-1.02,.75,0),.45,'smirk',.80);b=esp((1.02,.75,0),-.45,'smirk',.80);pn=emp((0,-.05,-.44),a.arm[0]);cap((0,0,-.05),(0,-.02,-.34),.035,RED(),pn);L=[tor((0,0,0),.80*1.05,.030,mat('lin',(1,.10,.05),.4,emit=5),None,(0,pi/2,0))];T=[sph((0,0,-9),(.05,.05,.065),mat('swt',(.55,.78,1),.05,emit=.2),None,seg=10) for _ in range(4)];F=[_nb_flag2('pt'),_nb_flag2('es')];key3((0,1.,1.4),1.5);H=hud(('PLOT TWIST...',.33,Y_(2.3),.05,.66),('1494',.62,WE(2.),.72,1.72),('ONE LINE...',.40,RG(),1.80,3.78),('SPLIT THE WORLD!!',.25,Y_(2.3),3.86,4.86),('NOBODY ASKED ME!!',.245,RG(),4.92,99),y=1.0)
    def u(p,t):
        k=sm(2.2,3.3,t);o=t>3.85;q=t>4.9
        w.pose(la=(1.0,.3),ra=(1.0,.3),le=1.5,re=1.5,brow=0 if t<2. else .5,look=((0,0) if t<2. else (-.4*(1-k)+.5*sin(t*12)*o,.1))) if not q else w.pose(la=(1.2,1.0),ra=(1.2,1.0),le=.8,re=.8,brow=.55,look=(.4*sin(t*9),0),rot=(0,.07*sin(t*16),0))
        w.mouth('grin' if t<2.1 else ('flat' if not o else ('open' if sin(t*14)>-.4 or not q else 'sad')));w.root.location=(0,1.5,.10+.03*abs(sin(t*6)))
        L[0].location=(0,1.5,.10+.80+.42+.0);L[0].scale=(k+.001,)*3 if 0 else (1,1,1);hid(L[0],t<2.2);L[0].location.z=w.root.location.z+1.22+(1-k)*.0;L[0].rotation_euler=(0,pi/2,0);L[0].scale=(max(.01,k),max(.01,k),1)
        s_=sin(t*9);(a.pose(la=(1.6+.35*s_,-.2),ra=(.5,.1),le=.2,re=.5,brow=-.1,look=(.8,0)) if 1.7<t<3.4 else a.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=.2,look=(.8,0)) if not o else yes(a));cross_(b,brow=.1) if not o else yes(b)
        for c in(a,b): c.idle(1.);c.mouth('grin' if o else 'smirk')
        for i,f in enumerate(F): kk=pops(t,3.92+.10*i,8);f.scale=(kk,)*3;f.location=((-.62,.62)[i],.95,2.28);f.rotation_euler=(0,0,.15*sin(t*5+i))
        for i,x in enumerate(T): g=(t*1.1+i/4)%1;x.location=((-1)**i*.62,.85,1.9-.5*g) if t>2.2 else (0,0,-9)
        titles(H,t);camh(mix(mix((-.8,-2.4,1.3),(0,-3.1,1.6),ease(t/1.8)),(0,-2.5,1.6),sm(4.7,5.1,t)),(0,1.0,1.42),27,t,.007+.05*math.exp(-abs(t-3.9)*8)+.03*math.exp(-abs(t-4.95)*8))
    return u
def _nb_flag2(c):
    e=emp((0,0,-9));w,h=.56,.38;C=dict(pt=((0,.20,.06),(0,.20,.06),(.62,.01,.02),(.62,.01,.02),(.62,.01,.02)),es=((.60,.01,.02),(1,.60,.02),(1,.60,.02),(.60,.01,.02)))[c];n=len(C);[box(((-w/2+w/n*(i+.5),0,0) if c=='pt' else (0,0,h/2-h/n*(i+.5))),((w/n,.03,h) if c=='pt' else (w,.03,h/n)),mat('fq%s%d'%(c,i),q,.6),e,bev=0) for i,q in enumerate(C)];cyl((-w*.1,-.02,0),.07,.02,mat('fqy',(1,.62,.03),.5),e,(pi/2,0,0)) if c=='pt' else None;cap((-w/2-.02,0,h/2),(-w/2-.02,0,-.6),.02,STEEL(),e);return e
# ================================================================ SERIOUS PART: 2030
def j_cup():
    stad(True,45,9);W_((.10,.09,.20),.85,(.95,.50,.28));sph((0,30,3.2),(2.2,.1,2.2),mat('snn',(1,.50,.16),.5,emit=3.),None);a=por((-.58,.85,0),.35,'smirk',.94);b=esp((.58,.85,0),-.35,'smirk',.94);li=lion((1.55,2.3,0),-.25,'smirk',.80);bl=ball_(.20);light((-2.4,-2.4,3.2),(0,.8,1.2),340,.6,(1,.76,.50));light((2.4,-1.8,2.8),(0,.8,1.2),220,.7,(.65,.72,1));H=hud(('2030',.52,WE(1.7),.30,1.12),('TOGETHER',.36,WE(1.7),2.46,3.52),('NOBODY NEEDS THIS WAR',.20,WE(1.7),3.60,99),y=.96)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d<0 else 'la'):(.3,.08),('la' if d<0 else 'ra'):(1.42,-.22)},le=.5,re=.5,brow=.3,look=(d*.5,-.1));c.idle(1.);c.mouth('smirk')
        li.pose(la=(.4,.1),ra=(2.2+.2*sin(t*6),.1),le=.3,re=.3,brow=.3);li.idle(1.);li.mouth('smirk');bl.location=(0,.42,1.22);bl.rotation_euler=(0,0,t*.5);titles(H,t);camh(mix((-.5,-2.2,1.2),(.1,-3.0,1.55),ease(p)),(.05,.85,1.5),27,t,.003)
    return u
def m_end(): return D.end(.48,1.25,1.74,2.26)
CUTS=[(0,a_zip,'cut'),(3.74,a_time,'cut'),(7.64,b_vs,'whip'),(8.63,b_who,'cut'),(10.34,b_nei,'cut'),(12.00,b_foot,'whip'),(17.32,c_sold,'whip'),(24.06,d_tank,'whip'),(29.02,d_cook,'cut'),(32.06,f_hill,'whip'),(36.95,f_trap,'cut'),(41.22,h_nato,'whip'),(45.90,h_eng,'cut'),(51.78,i_split,'cut'),(57.74,j_cup,'black'),(62.46,m_end,'whip')]
END=65.9
