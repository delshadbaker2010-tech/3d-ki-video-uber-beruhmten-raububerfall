"""Poland vs. Czechia, a friendly debate on the 3D flag map: the chapel guarded by mistake in 2020, soldiers, beer, tanks over the mountains, the (real and the steel) Czech hedgehog, both call the same alliance, the old land debt, tanks as the last round. Poland is clearly ahead in the numbers, so nothing is made closer than it is. No likeness, no logos. The quiet part: the seven days of January 1919."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
pol=_load('pol_ger','pol_ger/scenes.py').pol;beer=_load('gbr_ger','gbr_ger/scenes.py').beer;handset=_load('emu_war','emu_war/scenes.py').handset;nohair=_load('egy_tur','egy_tur/scenes.py').nohair
INK=lambda:mat('ink',(.010,.010,.013),.95);PLT=lambda:mat('plt',(1,.24,.30),.4,emit=2.2);CZT=lambda:mat('czt',(.28,.58,1),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
NAT.update(cze=('bwr',0),vis=('gyb',1))
def cze(loc,rz=0,mood='smirk',k=1.):
    """Czechia: blue, white and red jumper, blue ice hockey helmet"""
    c=nat('cze',loc,rz,mood,k);nohair(c);H=c.head;b=mat('hkb',(.02,.10,.50),.25);w=mat('hkw',(.92,.92,.92),.35);sph((0,.055,.47),(.385,.37,.37),b,H,seg=36);tor((0,-.02,.57),.365,.040,w,H,(.12,0,0)).scale=(1,1.02,1);[sph((d*.365,.0,.33),(.06,.11,.14),b,H,seg=18) for d in(-1,1)];[sph((x,-.10,.79),(.045,.12,.028),INK(),H,(.5,0,0),seg=12) for x in(-.14,0,.14)];return c
A_=dict(n='Poland',t='POLAND',h=.46,flag=('pl',{}),f=pol,at=(20.9,52.0),view=(19.2,51.5,5.2,.74,.05),num=(19.4,47.6),col=PLT,pc='r',tk=(.17,.25,.09),k=.70,win=3.1)
B_=dict(n='Czechia',t='CZECHIA',h=.42,flag=('cz',{}),f=cze,at=(15.2,49.75),view=(15.5,49.2,4.3,.74,-.05),num=(15.5,46.6),col=CZT,pc='b',tk=(.20,.22,.17),k=.58,win=2.8)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,*((.24,.06) if n=='Czechia' else (ra,m)));return M
    def panels(s):
        A=super().panels()
        for e,k in zip(A,(1.04,.86)): w=emp(tuple(e.location));w.scale=(k,)*3;e.parent=w;e.location=(0,0,0)
        return A
PK=((13.2,50.62,.20),(15.55,50.86,.28),(16.35,50.66,.22),(16.95,50.28,.28),(17.75,50.12,.20),(18.6,49.42,.22),(20.0,49.2,.30))
D=Duel_(A_,B_,(5,29,44.8,57.5),.55,50.5,PK)
# ================================================================ HOOK: the wrong chapel
def meadow(): daysky((.30,.58,.92));box((0,20,-.05),(60,90,.1),mat('lwn',(.16,.42,.10),.95,noise=9),None,bev=0);[sph((x,y,-.6),(rx,2.6,h),mat('hll%d'%(i%2),((.13,.36,.10),(.10,.30,.10))[i%2],.95,noise=8),None,seg=36) for i,(x,y,rx,h) in enumerate(((-5,15,6,2.5),(4.5,17,7,3.0),(0,22,9,3.6)))];[fir(x,y,k) for x,y,k in((-3.1,7.5,1.1),(3.2,8.2,1.25),(-4.2,9.5,1.3),(4.4,7.,1.),(-2.3,10.5,1.1))]
def fir(x,y,k=1.):
    e=emp((x,y,0));e.scale=(k,)*3;cyl((0,0,.2),.09,.4,mat('trk',(.18,.09,.04),.9),e);[cyl((0,0,.55+.42*i),.55-.14*i,.62,mat('fir',(.05,.20,.07),.9,noise=10),e,r2=.03,v=18) for i in range(3)];return e
def chapel(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;w=mat('chw',(.93,.90,.82),.85,noise=6);r=mat('chr',(.55,.13,.06),.8,noise=10);box((0,0,.75),(1.5,1.9,1.5),w,e,bev=.03)
    for d in(-1,1): box((d*.44,0,1.80),(1.16,2.1,.07),r,e,bev=.01,rot=(0,d*.72,0))
    box((0,-.93,1.72),(1.02,.05,.55),w,e,bev=0);box((0,-.75,2.35),(.46,.46,.62),w,e,bev=.02);cyl((0,-.75,2.90),.40,.55,r,e,r2=.02,v=4).rotation_euler=(0,0,pi/4);g=G();box((0,-.75,3.32),(.035,.035,.34),g,e,bev=0);box((0,-.75,3.36),(.20,.035,.035),g,e,bev=0);d_=mat('dor',(.22,.10,.04),.7);box((0,-.97,.48),(.50,.06,.90),d_,e,bev=.02);sph((0,-.95,.92),(.25,.055,.26),d_,e,seg=24);[box((d*.52,-.96,.85),(.20,.04,.42),mat('cwn',(.15,.35,.65),.1,emit=.4),e,bev=.04) for d in(-1,1)];return e
def stone(x,y): e=emp((x,y,0));box((0,0,.24),(.24,.20,.50),mat('bst',(.90,.90,.88),.9),e,bev=.03);box((0,0,.47),(.245,.205,.09),RED(),e,bev=.02);return e
def a_chap():
    meadow();chapel((0,3.1,0),.95);A=[pol((d*.98,1.35,0),-d*.12,'smirk',.82) for d in(-1,1)];S2=sweat(A[1]);[stone(x,-.05+.0*x) for x in(-1.35,1.35)];H=hud(('POLAND INVADED...',.225,RDK(),.10,1.95),('CZECHIA?!',.34,INK(),2.02,3.30),('BY ACCIDENT',.27,RDK(),3.42,99),y=.90)
    def u(p,t):
        q=t>3.35
        for i,c in enumerate(A):
            d=1-2*i;k=ease((t-.05-.10*i)/.32);c.root.location.z=1.6*(1-k)+.10*abs(sin(t*9+i))*(t<2.0)
            if not q: c.pose(la=(.3,.10),ra=(2.45,-.30),le=.3,re=1.75,brow=-.5,lid=.15,look=(0,0))
            else: c.pose(la=(.5,.2),ra=(2.5,.10),le=.5,re=1.9,brow=.95,look=(d*.95,-.2),head=(0,0,d*.35))
            c.idle(1.);c.mouth('smirk' if not q else 'flat')
        drip(S2,t if q else -9);titles(H,t);z=sm(3.25,3.5,t);camh(mix(mix((.7,-3.3,.9),(0,-3.4,1.72),ease(t/1.6)),(0,-1.9,1.62),z),mix(mix((0,2,1.75),(0,2,1.50),ease(t/1.6)),(0,1.5,1.42),z),29,t,.008+.05*math.exp(-abs(t-.30)*7))
    return u
def b_out():
    meadow();chapel((-.55,3.2,0),.95);c=pol((-.52,.75,0),.35,'flat',.92);v=cze((.72,.85,0),-.45,'open',.82);cm=emp((0,-.30,.86),v.body);box((0,0,0),(.24,.12,.16),BLK(),cm,bev=.03);cyl((0,-.09,0),.06,.10,mat('lns',(.10,.25,.45),.1),cm,(pi/2,0,0));H=hud(('WRONG CHAPEL!!',.27,RDK(),.25,1.40),('FOR DAYS?!',.34,INK(),1.46,99),y=.88)
    def u(p,t):
        o=t>1.35;v.root.location.x=.72+.28*sm(.5,1.2,t);c.pose(la=(.4,.1),ra=(1.55,-.08),le=.3,re=.05,brow=-.7,lid=.15,look=(.8,0)) if not o else c.pose(la=(1.2,.8),ra=(1.2,.8),le=1.1,re=1.1,brow=.98,look=(-.8,.2));v.pose(la=(.8,.2),ra=(.8,.2),le=.9,re=.9,brow=.8,look=(-.9,.1)) if not o else v.pose(la=(2.6,-.25),ra=(2.6,-.25),le=1.,re=1.,brow=.98,look=(-.5,0))
        for x in(c,v): x.idle(1.);x.mouth('open' if (x is v or o or sin(t*16)>0) else 'flat')
        titles(H,t);camh(mix((-.8,-2.1,1.3),(.1,-2.8,1.62),ease(t/1.2)),(.08,1.1,1.36),29,t,.009+.06*math.exp(-abs(t-1.45)*7))
    return u
def b_vs(): return D.vs(.08,.83,.52)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUND 1
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.75),[dict(i=1,t=0,tt=[('CZECHIA',.37,CZT(),1.86,2.70),('27,000',.48,WE(2.),2.76,3.72)],kind='pawn',n=9,d=.30,ps=.52,ts=2.2,dt=.07),dict(i=0,t=3.84,tt=[('POLAND',.40,PLT(),3.80,4.60),('189,000',.44,WE(2.),4.66,7.00)],kind='pawn',n=62,d=.25,ps=.55,ts=4.3,dt=.032)],(7.06,'1 : 0 POLAND',.27,0))
# ================================================================ ROUND 2: beer
def podium(x,h,c,n):
    e=emp((x,1.55,0));box((0,0,h/2),(1.02,.9,h),mat('pd%d'%n,c,.5),e,bev=.03);text(str(n),(0,-.47,h/2-.10),.34,INK(),e,ext=.01)
def d_beer():
    W_((.16,.08,.03),.8,(.50,.32,.16));floor((.20,.10,.05),.35);box((0,3.4,2),(9,.1,6),mat('wdp',(.30,.14,.05),.8,noise=6),None,bev=0);[box((-4+.62*i,3.33,2),(.03,.02,6),mat('wdd',(.10,.045,.02),.9),None,bev=0) for i in range(14)];[(sph((-2.4+.53*i,2.6,4.6+.16*cos(i*1.6)),(.06,.06,.08),WE(2.6),None,seg=10)) for i in range(10)]
    podium(-.66,.38,(.55,.55,.58),12);podium(.66,.80,(1,.62,.08),1);p=pol((-.66,1.45,.38),.15,'smirk',.66);c=cze((.66,1.45,.80),-.15,'grin',.66);b1=beer(None,.42);b2=beer(None,1.);FO=smoke(14,(1,.98,.92),.9);light((-2.4,-2.8,3.8),(0,1.2,1.3),520,.6,(1,.86,.66));light((2.6,-2.4,2.8),(0,1.2,1.3),280,.6,(1,.75,.5));CF=[box((0,0,-9),(.07,.01,.10),(RED(),WHT(),mat('cfb',(.05,.20,.80),.5))[i%3],None,bev=0) for i in range(34)]
    H=hud(('ROUND 2: BEER!',.265,Y_(2.3),.05,1.16),('PRETTY GOOD',.27,WE(2.),1.64,2.36),('WORLD NO. 1!!',.285,Y_(2.4),3.02,4.70),('32 YEARS!!',.34,CZT(),4.76,6.20),('1 : 1',.60,Y_(2.4),6.28,7.55),('THAT COUNTS!',.28,WE(2.),7.62,99),y=.88)
    def u(t_,t):
        w=t>2.9;n=t>7.5;b1.location=(-.34,.95,1.02+.02*sin(t*5));b1.rotation_euler=(0,.12*sin(t*3),0)
        k=pops(t,2.95,6);b2.scale=(k*(1+.05*sin(t*9)*(t>3)),)*3;b2.location=(.0,.62,.62+.14*abs(sin(t*6))*(3<t<4.6));b2.rotation_euler=(0,.10*sin(t*4),0)
        for i,x in enumerate(FO): f=(t-3.0-.03*i)/.9;x.location=(.02+.5*f*cos(i*2.4),.62+.3*f*sin(i*2.4),1.25+1.5*f-1.5*f*f) if 0<f<1 else (0,0,-9);x.scale=(.05,)*3
        for i,x in enumerate(CF): f=(t-4.7-.035*(i%17));x.location=(((i*.618)%1-.5)*3.2+.1*sin(f*6+i),.4+1.6*((i*.37)%1),3.1-1.15*f) if f>0 and 3.1-1.15*f>.05 else (0,0,-9);x.rotation_euler=(f*5+i,f*3,i)
        p.pose(la=(.4,.1),ra=(1.5,-.05),le=.3,re=.9,brow=.1,look=(.2,0)) if t<2.8 else p.pose(la=(1.0,.8),ra=(1.0,.8),le=1.2,re=1.2,brow=.95,look=(.9,-.1))
        if not w: fists(c,t,1,-1)
        elif n: c.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=-.4,lid=.3,look=(-.6,0),head=(.12*sin(t*11),0,0))
        else: yes(c);c.root.location.z=.80+.12*abs(sin(t*9))
        for x in(p,c): x.idle(1.)
        p.mouth('smirk' if t<2.8 else 'open');c.mouth('smirk' if (not w or n) else 'open');titles(H,t);z=sm(7.35,7.6,t);camh(mix(mix((-.9,-2.0,1.5),(0,-3.0,1.75),ease(t/1.2)),(.35,-1.35,1.85),z),mix((0,1.3,1.46),(.60,1.3,1.68),z),30,t,.008+.05*math.exp(-abs(t-3.05)*7)+.04*math.exp(-abs(t-6.3)*8))
    return u
# ================================================================ STRATEGY: over the mountains on the map
def e_strat():
    M=D.map();F=D.figs(M,1.);T=[]
    for i in range(12): o=emp((0,0,0));tank2(o,mat('tkP',(.17,.25,.09),.6),.135,1);T.append((o,18.3+.95*(i%4)+.35*((i//4)%2),51.75+.48*(i//4),i))
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,.85),('SEND THE TANKS!',.25,PLT(),.92,99));a=(M.P(18.6,51.3,.3),5.2,.72,.05);b=(M.P(17.0,50.4,.3),3.7,.62,-.05)
    def u(p,t):
        f=max(0,t-.85)
        for o,lo,la,i in T: g=min(f*.95,1.15+.0*i);o.location=M.P(lo-1.55*g,la-.72*g,M.top);o.rotation_euler=(.04*sin(t*20+i),0,-.62);k=pops(t,.25+.04*i,9);o.scale=(k,)*3
        yes(F[0]);F[1].pose(la=(2.6,-.25),ra=(2.6,-.25),le=1.,re=1.,brow=.98,look=(.9,.3))
        for c in F: c.idle(1.);c.mouth('open')
        titles(H,t);look(*fly(a,b,(t-1.0)/1.0,1.0),t=t,amt=.008)
    return u
class Igel:
    """a small hedgehog facing -y"""
    def __init__(s,loc,k=1.):
        s.r=emp(loc);s.r.scale=(k,)*3;b=mat('igb',(.20,.10,.05),.9,noise=12);f=mat('igf',(.85,.62,.40),.8);q=mat('igs',(.42,.27,.14),.7);sph((0,.12,.36),(.42,.48,.36),b,s.r,seg=30);r=random.Random(4)
        for i in range(150):
            z=r.uniform(-.25,1);a=r.uniform(0,2*pi);w=math.sqrt(max(0,1-z*z));n=Vector((w*cos(a),w*sin(a),z))
            if n.y<-.55: continue
            P=Vector((.40*n.x,.12+.46*n.y,.36+.34*n.z));E=P+Vector((n.x,n.y+.35,n.z)).normalized()*.19;o=cyl(tuple((P+E)/2),.026,.20,q,s.r,r2=.003,v=7);o.rotation_mode='QUATERNION';o.rotation_quaternion=(E-P).to_track_quat('Z','Y')
        s.h=emp((0,-.30,.34),s.r);sph((0,0,0),(.27,.24,.24),f,s.h,seg=26);cap((0,-.16,-.03),(0,-.32,-.03),.085,f,s.h);sph((0,-.42,-.01),(.06,.05,.05),BLK(),s.h,seg=14);[(sph((d*.115,-.185,.075),(.060,.04,.070),WHT(),s.h,seg=16),sph((d*.110,-.220,.075),(.036,.02,.046),BLK(),s.h,seg=12),sph((d*.20,.02,.20),(.075,.04,.08),f,s.h,seg=14)) for d in(-1,1)];s.L=[sph((d*.20,y,.05),(.09,.12,.06),f,s.r,seg=14) for d in(-1,1) for y in(-.15,.35)]
    def set(s,t): s.h.rotation_euler=(.10*sin(t*9),0,.16*sin(t*3.1));s.r.scale.z=s.r.scale.x*(1+.03*sin(t*9))
def e_igel():
    meadow();I=Igel((0,-9,0),1.0);c=cze((-.72,1.15,0),.25,'smirk',.86);p=pol((.78,1.2,0),-.35,'flat',.84);S2=sweat(p);HT=[heart_(None,.2) for _ in range(5)];H=hud(('A HEDGEHOG?!',.29,INK(),.72,2.06),('NOT THAT ONE!!',.27,RDK(),2.14,99),y=.90)
    def u(pp,t):
        n=t>2.05;k=ease((t-.25)/1.1);I.r.location=(mix(1.9,.05,k) if not n else .05,.25,.05*abs(sin(t*14))*(k<1));I.r.rotation_euler=(0,0,mix(-1.2,0,ease((t-1.1)/.25)));I.set(t)
        for i,o in enumerate(HT): f=(t-1.3)*.9+i*.2;g=f%1;o.location=(.05+.35*sin(i*2.5+t*2),.1,.85+.8*g) if 1.3<t<2.05 else (0,0,-9)
        if not n: c.pose(la=(.5,.1),ra=(1.35,.05),le=.4,re=.2,brow=.2,look=(.5,-.5));p.pose(la=(2.2,-.25),ra=(2.2,-.25),le=1.3,re=1.3,brow=.9,look=(-.6,-.7))
        else: c.pose(la=(2.3,-.2+.35*sin(t*16)),ra=(2.3,-.2+.35*sin(t*16)),le=.3,re=.3,brow=.95,look=(.4,-.4));p.pose(la=(1.1,.8),ra=(1.1,.8),le=1.2,re=1.2,brow=.95,look=(-.9,0))
        c.idle(1.);p.idle(1.);c.mouth('open' if n else 'smirk');p.mouth('open' if n else 'grin');titles(H,t);z=sm(1.0,1.35,t)*(1-sm(2.0,2.25,t));camh(mix(mix((-.8,-2.5,1.1),(0,-3.0,1.5),ease(t/1.)),(.05,-1.9,.95),z),mix((0,.9,1.16),(.03,.4,.72),z),29,t,.008+.05*math.exp(-abs(t-2.15)*8))
    return u
heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
def steelx(loc,k=1.,rz=0):
    """Czech hedgehog: three crossed steel beams"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;m=mat('stx',(.16,.10,.075),.45,.65,noise=12)
    for a in(0,2*pi/3,4*pi/3): d=Vector((cos(a)*.80,sin(a)*.80,.60)).normalized();b=emp((0,0,.60),e);b.rotation_mode='QUATERNION';b.rotation_quaternion=d.to_track_quat('Z','Y');box((.065,0,0),(.03,.17,1.95),m,b,bev=.004);box((0,-.075,0),(.15,.03,1.95),m,b,bev=.004)
    sph((0,0,.60),(.14,.14,.12),m,e,seg=8);return e
def f_steel():
    meadow();box((0,6,.0),(3.0,26,.02),mat('pth',(.34,.24,.13),.95,noise=9),None,bev=0);X=[steelx((x,y,-9),k,r) for x,y,k,r in((.10,1.3,.78,.3),(-1.15,2.0,.72,1.),(1.25,2.0,.72,.1))];T=emp((0,9,0));tank2(T,mat('tkP',(.17,.25,.09),.6),.86,1);ST=emp((0,0,-9));[star((.36*cos(a),.36*sin(a),0),.10,Y_(2.),ST,(pi/2,0,0)) for a in[i*2*pi/5 for i in range(5)]];c=cze((-.92,.35,0),.3,'grin',.78);SK=smoke(12,(.70,.62,.50),.7);H=hud(('CZECH HEDGEHOG!!',.235,INK(),.10,1.14),('SOLID STEEL',.28,RDK(),1.20,2.36),('STOPS TANKS!!',.28,INK(),2.44,99),y=.88)
    def u(p,t):
        for i,o in enumerate(X): k=ease((t-.10-.12*i)/.20);o.location.z=3*(1-k)+.0;hid(o,False);o.rotation_euler.x=0
        q=ease((t-.9)/1.55) if t>.9 else 0;h=max(0,t-2.44);y=mix(10.5,3.05,min(1,max(0,(t-.9)/1.54)))+.5*ease(h/.25);T.location=(0,y,.03*abs(sin(t*22))*(t<2.44));T.rotation_euler=(-.30*math.exp(-h*3)*(h>0)*abs(cos(h*7)),0,0);ST.location=(.0,y-.1,1.75) if h>.1 else (0,0,-9);ST.rotation_euler=(0,0,t*5)
        for i,x in enumerate(SK): f=(t-2.44-.01*i)/.8;x.location=(1.0*f*cos(i*.9)*1.2,1.9+.3*sin(i*2),.2+.7*f*abs(sin(i*1.3))) if 0<f<1 else (0,0,-9);x.scale=(.08+.14*max(0,f),)*3
        yes(c) if t>2.4 else c.pose(la=(.5,.1),ra=(1.5,.7),le=.4,re=.2,brow=-.1,look=(.8,.1));c.idle(1.);c.mouth('open' if t>2.4 or t<1. else 'smirk');titles(H,t);camh(mix((.9,-1.9,1.2),(.1,-2.8,2.35),ease(t/1.1)),mix((.1,1.5,1.0),(0,1.9,1.05),ease(t/1.1)),30,t,.008+.06*math.exp(-abs(t-.30)*7)+.10*math.exp(-abs(t-2.46)*6))
    return u
# ================================================================ PARTNERS: both call the same office
def i_part():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,3,2),(9,.1,6),mat('wl8',(.07,.08,.28),.85),None,bev=0);p=pol((-.80,.55,0),.35,'smirk',.78);c=cze((.80,.55,0),-.35,'smirk',.78);handset(p,1,False);handset(c,-1,False);NAT['nt']=('bwb',0);n=nat('nt',(0,1.75,.55),0,'flat',.80);handset(n,1,False);handset(n,-1,False);S2=sweat(n);box((0,1.35,.55),(1.25,.55,1.1),OAK(),None,bev=.03);box((0,1.05,.86),(.80,.04,.34),mat('npl',(.02,.08,.35),.4),None,bev=.02);text('NATO',(0,1.02,.79),.20,WE(1.6),None,ext=.006);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));light((0,-.6,3.8),(0,1.8,1.8),260,.8,(1,.95,.88))
    H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,1.10),('NATO!',.44,PLT(),1.80,2.34),('ALSO NATO...',.28,CZT(),3.26,4.14),('SAME TEAM, BRO!',.25,Y_(2.3),4.22,99),y=.88)
    def u(q,t):
        o=t>4.15;a=1.15<t<2.4;b=2.4<=t<4.15
        for x,on,s,d in((p,a,1,1),(c,b,0,-1)):
            k=dict(la=(2.2,-.1),le=1.7,ra=(.9,.3),re=.5) if s==0 else dict(ra=(2.2,-.1),re=1.7,la=(.9,.3),le=.5);x.pose(**k,brow=(.3 if on else -.1) if not o else .97,look=(d*(.2 if not o else .95),.1),head=(0,0,0));x.idle(1.);x.mouth(('open' if sin(t*15)>0 else 'grin') if on else ('smirk' if not o else 'open'))
        n.pose(la=(2.2,-.1),ra=(2.2,-.1),le=1.7,re=1.7,brow=.3 if t<3.2 else .98,look=(-.9 if a else (.9 if b else .9*sin(t*13)),0),head=(0,0,(-.3 if a else (.3 if b else .35*sin(t*9)))));n.idle(1.);n.mouth('flat' if t<3.2 else 'open');drip(S2,t if t>3.2 else -9);titles(H,t);z=sm(3.0,3.3,t)*(1-sm(4.1,4.4,t));camh(mix(mix((-.9,-2.1,1.3),(0,-3.0,1.68),ease(t/1.)),(0,-1.5,1.75),z),mix((0,1.1,1.40),(0,1.6,1.62),z),30,t,.008+.05*math.exp(-abs(t-4.25)*8))
    return u
# ================================================================ PLOT TWIST: the land debt
def j_debt():
    meadow();p=pol((-.68,.75,0),.30,'smirk',.90);c=cze((.72,.80,0),-.30,'grin',.86);S2=sweat(c);B=emp((0,-9,0));pa=mat('pap',(.95,.93,.86),.9);N=11
    SG=[box((0,0,0),(.54,.02,.20),pa,B,bev=0) for _ in range(N)];tx=[text(s,(0,0,0),z,m,B,ext=.003) for s,z,m in(('BILL',.17,INK()),('LAND',.12,INK()),('1958',.15,RDK()))]
    gr=emp((0,0,-9));cyl((0,0,.10),.30,.20,mat('ert',(.20,.10,.05),.95,noise=10),gr,r2=.34,v=28);cyl((0,0,.215),.345,.04,mat('grs',(.14,.45,.08),.95,noise=14),gr,v=28);[cap((.2*cos(i*2.4)*(i%3)/2,.2*sin(i*2.4)*(i%3)/2,.22),(.24*cos(i*2.4)*(i%3)/2,.22*sin(i*2.4)*(i%3)/2,.36),.012,mat('grt',(.12,.50,.06),.9),gr) for i in range(14)]
    H=hud(('PLOT TWIST!',.33,RDK(),.08,.98),('YOU OWE US LAND!',.235,INK(),1.05,3.05),('SINCE 1958?!',.29,RDK(),3.20,4.96),('PAY UP!!',.38,INK(),5.04,99),y=.90)
    def u(q,t):
        k=sm(1.1,3.9,t);B.location=(-.02,.18,1.44) if t>1.0 else (0,0,-9);n=2+k*(N-2)
        for i,o in enumerate(SG): f=min(i,n);o.location=(0,.03*sin(i*.9+t*5)*k-.0*f,-.19*f);o.rotation_euler=(.18*cos(i*.9+t*5)*k,0,0)
        for o,z in zip(tx,(-.05,-.24,-.44)): o.location=(0,-.05,z)
        g=t>4.95;gr.location=(.62,.20,1.02+.03*sin(t*9)) if g else (0,0,-9)
        p.pose(la=(.5,.1),ra=(1.75,-.02),le=.4,re=.35,brow=-.3,lid=.2,look=(.8,0)) if not g else p.pose(la=(.9,.1),ra=(1.7,-.05),le=.5,re=.1+.25*sin(t*18),brow=-.8,lid=.2,look=(.8,0))
        if t<1.1: fists(c,t,1,-1)
        elif not g: c.pose(la=(.55,.75),ra=(.55,.75),le=.3,re=.3,brow=.97,look=(-.8,-.2+.6*(t>3.2)),head=(0,0,.12*sin(t*9)*(t>3.2)))
        else: c.pose(la=(1.35,-.15),ra=(1.35,-.15),le=.6,re=.6,brow=.8,look=(-.5,0))
        for x in(p,c): x.idle(1.)
        p.mouth('open' if sin(t*15)>-.2 else 'grin');c.mouth('grin' if t<1.1 else ('open' if not g else 'grin'));drip(S2,t if t>1.2 else -9);titles(H,t);z=sm(3.1,3.4,t)*(1-sm(4.8,5.0,t));camh(mix(mix((.9,-2.1,1.2),(0,-2.9,1.62),ease(t/1.)),(.15,-2.1,1.5),z),mix((0,1.,1.34),(.10,.8,1.34),z),29,t,.008+.05*math.exp(-abs(t-5.05)*8))
    return u
# ================================================================ FINAL ROUND
def k_tank(): return D.count(('LAST ROUND: TANKS!',.225,Y_(2.4),.05,1.36),[dict(i=1,t=0,tt=[('CZECHIA?',.35,CZT(),1.42,1.84),('42',.62,WE(2.),1.90,2.62)],kind='tank',n=5,d=.42,k=.95,ts=1.5,dt=.07),dict(i=0,t=2.76,tt=[('POLAND?',.37,PLT(),2.68,3.66),('600!!',.58,WE(2.),3.72,4.76)],kind='tank',n=42,d=.30,k=.80,ts=3.1,dt=.032)],(4.84,'2 : 1 POLAND',.27,0))
# ================================================================ January 1919 (quiet)
def winter():
    W_((.02,.03,.07),.8,(.12,.14,.24));sw=mat('snw',(.62,.68,.82),.9,noise=6);box((0,20,-.05),(60,60,.1),sw,None,bev=0);[sph((x,y,-.5),(rx,3.,h),sw,None,seg=36) for x,y,rx,h in((-4,12,6,2.1),(4.5,14,7,2.8),(0,20,10,3.6))];light((-3,-3.4,5),(0,1,1),260,1.2,(.62,.74,1));sph((2.6,24,6.0),(.7,.2,.7),mat('mon',(.90,.92,1),.5,emit=1.6),None,seg=28);f=mat('flk',(.9,.94,1),.8,emit=.8);r=random.Random(3);return [(sph((0,0,-9),(.014,)*3,f,None,seg=6),r.uniform(-2.4,2.4),r.uniform(-.8,6),r.random()*4) for _ in range(110)]
def fall(F,t): [setattr(o,'location',(x+.12*sin(t*.9+z*4),y,4-(z+t*.45)%4)) for o,x,y,z in F]
def haus(loc,k,lit):
    e=emp(loc);e.scale=(k,)*3;box((0,0,.5),(1.3,1.,1.),mat('hsw',(.20,.17,.16),.95,noise=8),e,bev=.02)
    for d in(-1,1): box((d*.40,0,1.22),(1.02,1.16,.08),mat('sn2',(.75,.80,.92),.9),e,bev=.03,rot=(0,d*.72,0))
    box((0,-.48,1.16),(.80,.03,.50),mat('hsw'),e,bev=0);[box((d*.32,-.51,.55),(.26,.02,.32),lit,e,bev=0) for d in(-1,1)];return e
def l_snow():
    F=winter();L=[mat('lw%d'%i,(1,.60,.22),.5,emit=2.2) for i in range(4)];[haus(l,k,L[i]) for i,(l,k) in enumerate((((-1.05,3.6,0),.80),((-2.2,6.2,0),.9),((1.05,3.9,0),.80),((2.3,6.4,0),.9)))];[fir(x,y,k) for x,y,k in((-.1,7.,1.),(3.,4.4,.9),(-3.,4.6,1.))];N=[[q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'][0] for m in L];H=hud(('JANUARY 1919',.28,WE(1.6),.08,1.46),('SEVEN DAYS OF WAR',.215,WE(1.6),1.54,99),y=.88)
    def u(p,t):
        fall(F,t)
        for i,b in enumerate(N): b.inputs['Emission Strength'].default_value=mix(2.2,.0,sm(1.5+.28*i,1.75+.28*i,t))
        titles(H,t);camh(mix((.1,-2.5,1.5),(0,-3.0,1.7),ease(p)),(0,2.6,1.40),28,t,.002)
    return u
def l_cand():
    F=winter();r=random.Random(7);wx=mat('lnp',(1,.70,.34),.6,emit=1.9);rd=mat('glr',(.55,.03,.02),.2,emit=.5);A=[]
    for i in range(34): y=.5+7.5*(i/34);x=r.uniform(-1,1)*(.50+.33*y);e=emp((x,y,0));k=.9+.3*r.random();e.scale=(k,)*3;cyl((0,0,.10),.065,.20,rd,e,bev=.01,v=18);o=sph((0,0,.25),(.030,.030,.060),wx,e,seg=12);A.append((o,r.random()*6))
    light((0,-.2,1.2),(0,2,0),55,1.2,(1,.60,.30));H=hud(('100+ SOLDIERS DEAD',.20,WE(1.7),.10,1.50),('NOBODY NEEDS THIS WAR',.180,WE(1.7),1.58,99),y=.88)
    def u(p,t):
        fall(F,t+3);[setattr(o,'scale',(.030*(1+.1*sin(t*9+f)),.030,.062*(1+.18*sin(t*11+f)))) for o,f in A];titles(H,t);camh(mix((.1,-1.8,1.15),(0,-2.2,1.35),ease(p)),(0,2.2,.60),28,t,.002)
    return u
# ================================================================ the open question
def n_hedge():
    daysky((.30,.58,.92));box((0,20,-.05),(60,90,.1),mat('lwn',(.16,.42,.10),.95,noise=9),None,bev=0);rk=mat('gpk',(.30,.27,.25),.95,noise=8);sn=mat('gsn',(.92,.94,.97),.8)
    for x,y,h in((-3.2,13,5.2),(0,16,6.6),(3.4,13.5,5.6),(-6,17,6),(6.4,17,6.2)): cyl((x,y,h/2-.2),h*.60,h,rk,None,v=7,r2=.05);cyl((x,y,h*.80-.19),h*.60*.50,h*.41,sn,None,v=7,r2=.02)
    X=[steelx((x,y,0),.62,r) for x,y,r in((-.95,2.1,.3),(0,2.35,1.),(.95,2.1,.1))];I=Igel((0,.75,0),.95);T=[]
    for i in range(9): o=emp((0,0,0));tank2(o,mat('tkP',(.17,.25,.09),.6),.36,1);T.append((o,(i%3-1)*1.15,5.2+1.5*(i//3)))
    H=hud(('600 TANKS...',.29,RDK(),.05,1.24),('VS MOUNTAINS',.27,INK(),1.30,2.06),('AND HEDGEHOGS?!',.25,RDK(),2.12,99),y=.88)
    def u(p,t):
        for i,(o,x,y) in enumerate(T): o.location=(x,y-.55*min(t,2.2),.02*abs(sin(t*20+i)));o.rotation_euler=(0,0,0)
        q=ease((t-1.95)/.3);I.r.location.z=mix(-1.1,0,q)+.16*max(0,sin((t-2.2)*9))*(t>2.2);I.set(t);titles(H,t);z=sm(1.9,2.3,t);camh(mix(mix((.9,-1.2,2.4),(0,-2.4,2.0),ease(t/1.3)),(0,-2.0,1.25),z),mix((0,4.0,1.5),(0,2.0,1.02),z),29,t,.008+.02*(t<1.9))
    return u
def m_end(): return D.end(-1,.04,.62,1.28)
CUTS=[(0,a_chap,'cut'),(4.58,b_out,'cut'),(6.86,b_vs,'whip'),(8.20,b_who,'cut'),(8.96,c_sold,'whip'),(17.14,d_beer,'whip'),(26.66,e_strat,'whip'),(29.14,e_igel,'cut'),(32.72,f_steel,'whip'),(35.88,i_part,'whip'),(41.20,j_debt,'whip'),(47.66,k_tank,'whip'),(53.88,l_snow,'black'),(56.90,l_cand,'cut'),(59.60,n_hedge,'whip'),(62.44,m_end,'whip')]
END=65.2
