"""Nigeria vs. Ghana, a friendly debate on the 3D flag map: the jollof rice record, soldiers, planes, two countries in between, Lagos traffic, the World Cup, the onion stop of 2026, a chef from Senegal, the jollof question as the open last round. Generic figures, no logos, no real faces. The quiet part: the expulsions of 1969 and 1983, shown only as checked bags on an empty road."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;k_fl=_sk.k_fl;auto=_load('mys_sgp','mys_sgp/scenes.py').auto;_ae=_load('arg_eng','arg_eng/scenes.py')
INK=lambda:mat('ink_',(.010,.010,.013),.95);NGT=lambda:mat('ngt',(.30,1,.48),.4,emit=2.0);GHT=lambda:mat('ght',(1,.78,.10),.4,emit=2.2);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));JOL=lambda:mat('jol',(.82,.20,.025),.55,noise=30)
NAT.update(gha=('ryg',2),sen=('gyr',2))
def ng_(loc,rz=0,mood='smirk',k=1.):
    """Nigeria: green and white with a green cap"""
    c=nat('nga',loc,rz,mood,k);nohair(c);hh_=sph((0,.08,.30),(.405,.33,.34),mat('ghh',(.012,.010,.010),.95,noise=30),c.head);m=mat('fil',(.02,.26,.09),.7,noise=18);e=emp((0,.03,.60),c.head);e.rotation_euler=(-.10,.10,0);cyl((0,0,.03),.365,.20,m,e,r2=.33,bev=.05);cyl((0,0,-.045),.372,.045,mat('fib',(.93,.93,.90),.6),e,bev=.01);return c
def gh_(loc,rz=0,mood='smirk',k=1.):
    """Ghana: red, gold and green with the black star and a woven headband"""
    c=nat('gha',loc,rz,mood,k);H=c.head;nohair(c);sph((0,.06,.30),(.415,.34,.37),mat('ghh',(.012,.010,.010),.95,noise=30),H);sph((0,.055,.46),(.385,.345,.34),mat('ghh',(.012,.010,.010),.95,noise=30),H,seg=36);star((0,-.285,.85),.13,BLK(),c.body);tor((0,.02,.50),.392,.040,mat('kt0',(.95,.60,.03),.6),H)
    for i in range(18): a=i*pi/9;box((.392*cos(a),.02+.392*sin(a),.50),(.095,.05,.087),mat('kt%d'%(1+i%3),((.02,.38,.14),(.80,.03,.04),(.02,.02,.03))[i%3],.6),H,bev=.008,rot=(0,0,a)) if i%2==0 else None
    return c
def sn_(loc,rz=0,mood='smirk',k=1.):
    """Senegal: a proud chef"""
    c=nat('sen',loc,rz,mood,k);H=c.head;nohair(c);sph((0,.08,.30),(.405,.33,.34),mat('ghh',(.012,.010,.010),.95,noise=30),H);w=mat('chf',(.94,.94,.92),.7);star((0,-.285,.85),.11,mat('sgr',(.02,.40,.12),.5),c.body);cyl((0,.03,.66),.36,.26,w,H,bev=.03);[sph((.24*cos(a),.03+.24*sin(a),.90),(.20,.20,.17),w,H,seg=18) for a in[i*pi/3 for i in range(6)]];sph((0,.03,.98),(.25,.25,.16),w,H,seg=20);return c
A_=dict(n='Nigeria',t='NIGERIA',h=.46,flag=('ng',{}),f=ng_,at=(8.1,10.6),view=(8.3,9.1,6.1,.80,.05),num=(8.2,2.2),col=NGT,pc='o',tk=(.05,.30,.12),k=.66,win=2.9)
B_=dict(n='Ghana',t='GHANA',h=.56,flag=('gh',{}),f=gh_,at=(-1.1,9.6),view=(-1.1,8.2,4.1,.78,-.05),num=(-1.1,3.1),col=GHT,pc='s',tk=(.45,.32,.05),k=.46,win=2.3)
D=Duel(A_,B_,(-13,24,-3,22),.40,8.)
# ================================================================ pieces
def pot(p=None,k=1.,full=True):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('pot',(.13,.14,.16),.32,.6);lathe([(.01,0),(.55,.0),(.72,.10),(.80,.40),(.78,.72),(.84,.76),(.84,.80),(.74,.80),(.72,.60),(.01,.58)],m,e,48);[tor((d*.88,0,.58),.13,.035,m,e,(pi/2,0,0)) for d in(-1,1)]
    if full: o=emp((0,0,.70),e);sph((0,0,0),(.735,.735,.17),JOL(),o,seg=40);r=random.Random(3);g=mat('gr1',(.98,.50,.10),.5);[sph((q*cos(a),q*sin(a),.165*math.sqrt(max(0,1-(q/.735)**2))),(.013,.013,.034),g,o,rot=(r.uniform(0,3),r.uniform(0,3),0),seg=6) for q,a in[(.70*math.sqrt(r.random()),r.random()*6.28) for _ in range(170)]];[sph((.5*cos(i*2.1)*r.random(),.5*sin(i*2.1)*r.random(),.165),(.05,.05,.02),mat('pps',(.05,.42,.06),.4),o,seg=8) for i in range(9)];return e,o
    return e,None
def plate(p=None,k=1.,col=(.93,.93,.90)):
    """a plate with a dome of jollof"""
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,0),(.20,0),(.36,.07),(.37,.085),(.20,.03),(.01,.03)],mat('pl%d'%int(col[0]*99+col[1]*9),col,.3),e,40);lathe([(.24*cos(i*pi/20)+.001,.05+.17*sin(i*pi/20)) for i in range(11)],JOL(),e,40);r=random.Random(5);g=mat('gr1',(.98,.50,.10),.5)
    for _ in range(80): b=r.uniform(.1,1.5);a=r.random()*6.28;sph((.235*cos(b)*cos(a),.235*cos(b)*sin(a),.05+.168*sin(b)),(.008,.008,.022),g,e,rot=(r.uniform(0,3),r.uniform(0,3),0),seg=6)
    sph((.02,-.02,.235),(.045,.045,.03),mat('pps',(.05,.42,.06),.4),e,seg=10);return e
def onion(p=None,k=1.,face=False):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,-.26),(.10,-.25),(.24,-.14),(.29,.0),(.24,.14),(.11,.23),(.05,.30),(.035,.40),(.005,.42)],mat('oni',(.30,.03,.11),.30,noise=6),e,28);return e
def bag(loc,rz=0,k=1.,s=0):
    """the checked carrying bag"""
    e=emp(loc);e.rotation_euler=(0,0,rz);e.scale=(k,)*3;w=mat('bgw',(.78,.76,.70),.8);R=mat('bgr',(.50,.05,.05),.8);B=mat('bgb',(.05,.10,.36),.8);box((0,0,.30),(.80,.36,.60),w,e,bev=.05)
    for i in range(7): x=-.33+.11*i;box((x,0,.30),(.034,.368,.606),(R,B)[(i+s)%2],e,bev=0)
    for i in range(5): z=.08+.11*i;box((0,0,z),(.806,.372,.028),(B,R)[(i+s)%2],e,bev=0)
    for y in(-.12,.12): tube([(-.18,y,.58),(-.15,y*1.1,.74),(0,y*1.15,.80),(.15,y*1.1,.74),(.18,y,.58)],.018,B,e)
    box((0,0,.606),(.72,.02,.012),BLK(),e,bev=0);return e
def bus(k=1.):
    """plain yellow minibus"""
    e=emp((0,0,0));e.scale=(k,)*3;y=mat('bsy',(.95,.58,.02),.4);box((0,0,.55),(.80,1.55,.80),y,e,bev=.09);[box((0,0,z),(.812,1.50,.04),BLK(),e,bev=0) for z in(.42,.52)];box((0,-.70,.74),(.66,.18,.28),mat('agl',(.05,.08,.12),.1),e,bev=.03);[box((0,yy,.76),(.815,.30,.22),mat('agl',(.05,.08,.12),.1),e,bev=.02) for yy in(-.28,.10,.48)];[cyl((d*.38,yy,.17),.17,.10,BLK(),e,(0,pi/2,0)) for d in(-1,1) for yy in(-.48,.48)];[sph((d*.28,-.775,.36),(.07,.03,.06),WE(1.5),e,seg=10) for d in(-1,1)];return e
def drops(n=22,c=(.55,.78,1),nm='tr_'): m=mat(nm,c,.05,emit=.2);return [sph((0,0,-9),(.03,.03,.045),m,None,seg=8) for _ in range(n)]
# ================================================================ HOOK: nine tons of rice
def a_rice():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass((.20,.42,.12));sun_l();P,R=pot(None,1.45);P.location=(0,1.9,0);n=ng_((0,0,0),0,'grin',.80);pd=emp((0,0,0));cap((0,0,-.2),(0,0,1.5),.035,OAK(),pd);sph((0,0,-.35),(.14,.05,.24),OAK(),pd);g=gh_((.98,.35,0),-.45,'flat',.78);S1=sweat(g);St=smoke(12,(1,.98,.95),.30);r=random.Random(7);gm=mat('gr2',(.95,.34,.05),.5);G2=[(sph((0,0,-9),(.030,.030,.075),gm,None,seg=7),r.random(),r.random(),r.random()) for _ in range(150)];hp=emp((.98,.33,0));sph((0,0,0),(.62,.52,.50),JOL(),hp,seg=36);[sph((.60*cos(a)*cos(b),.50*sin(a)*cos(b),.49*sin(b)),(.014,.014,.036),mat('gr1',(.98,.50,.10),.5),hp,rot=(a,b,0),seg=6) for a,b in[(r.random()*6.28,r.random()*1.4) for _ in range(420)]]
    H=hud(('NIGERIA COOKED...',.245,INK(),.06,1.14),('9 TONS',.50,RDK(),1.20,2.40),('OF RICE?!',.40,INK(),2.48,2.92),('JUST TO FLEX',.31,INK(),2.96,3.66),('ON GHANA!',.38,RDK(),3.70,99),y=.91)
    def u(p,t):
        b=t>2.50;q=t-2.50;a=t*5.;w=.02*sin(t*23)*(t<2.5)+.05*math.exp(-max(0,q)*4)*b;P.rotation_euler=(0,w,0);R.scale=(1,1,1+.25*abs(sin(t*6))+.9*math.exp(-max(0,q)*3)*b)
        n.root.location=(-.30,2.75,.55+.06*abs(sin(t*5)));n.root.rotation_euler=(0,0,.12*sin(a));(n.pose(la=(1.25+.25*sin(a),-.25),ra=(1.25+.25*sin(a),-.25),le=.45,re=.45,brow=.3) if t<2.9 else n.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,lid=.35,look=(.8,-.2)));n.idle(1.);n.mouth('open' if t<2.9 and sin(t*12)>-.2 else 'smirk' if t>2.9 else 'grin');pd.location=(-.15+.35*cos(a),1.95+.25*sin(a),1.35);pd.rotation_euler=(-.20+.1*sin(a),.28*cos(a),0)
        f=t>3.45;(cross_(g,look=(-.8,.5)) if t<2.5 else g.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.95,look=(-.3,.95)) if not f else g.pose(la=(.3,.5),ra=(.3,.5),le=.3,re=.3,brow=-.9,lid=.45,look=(-.8,.3)));g.idle(1.);g.mouth('flat' if t<2.5 or f else 'open');drip(S1,t if t>2.7 else -9);k=ease((t-3.15)/.35);hp.location=(.98,.33,mix(-.60,.02,k));hp.scale=(1.12,1.05,1.15+.05*sin(t*20)*(t<3.7))
        for o,x,y,z in G2:
            d=.55*x*x;v=q-d
            if 0<v<1.15: s=ease(v/1.0);o.location=(mix(.5*(y-.5),.98+.9*(y-.5),s),mix(1.9+.4*(z-.5),.33+.6*(z-.5),s),1.35+2.6*v*(1.05+.35*y)-2.75*v*v);o.rotation_euler=(v*9+x*6,v*7+y*6,0)
            else: o.location=(0,0,-9)
        for i,o in enumerate(St): h=(t*.6+i/12)%1;o.location=(.55*sin(i*2.4)+.1*sin(t*2+i),1.5,1.45+.75*h);o.scale=(.025+.045*h,)*3
        titles(H,t);z=sm(2.35,2.75,t);y=sm(3.35,3.75,t);camh(mix(mix(mix((-.5,-.6,2.9),(-.4,-2.9,1.9),ease(t/1.3)),(.1,-3.2,1.9),z),(.55,-2.7,1.55),y),mix(mix(mix((0,1.9,1.1),(0,1.6,1.45),ease(t/1.3)),(.15,1.5,1.62),z),(.55,.9,1.42),y),30,t,.009+.11*math.exp(-abs(q)*5)*b)
    return u
def b_vs(): return D.vs(.06,.78,.62)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.30),[dict(i=1,t=0,tt=[('GHANA',.52,GHT(),1.34,1.84),('16,000',.50,WE(2.),1.90,2.84)],kind='pawn',n=6,d=.34,ps=.42,ts=1.9,dt=.09),dict(i=0,t=2.96,tt=[('NIGERIA',.44,NGT(),2.92,3.50),('140,000+ !!',.37,WE(2.),3.56,5.30)],kind='pawn',n=54,d=.30,ps=.46,ts=3.5,dt=.026)],(5.38,'1 : 0 NIGERIA',.27,0))
def d_air(): return D.count(('ROUND 2: PLANES',.255,Y_(2.3),.05,1.42),[dict(i=1,t=0,tt=[('GHANA',.52,GHT(),1.46,1.76),('4',.80,WE(2.),1.82,2.48),('JUST 4...',.38,WE(1.6),2.54,3.70)],kind='jet',n=4,k=.95,ts=1.82,dt=.10,org=(-2.4,9.0,2,2.0,2.6),z=.95),dict(i=0,t=3.80,tt=[('NIGERIA',.44,NGT(),3.86,4.34),('24 !!',.70,WE(2.2),4.40,5.42)],kind='jet',n=24,k=.95,ts=4.1,dt=.04,org=(3.9,12.2,6,1.55,1.75),z=.95)],(5.49,'2 : 0',.60,0))
def d_sky():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass((.24,.42,.12));sun_l();g=gh_((0,.9,0),0,'flat',.95);S1=sweat(g);J=[]
    for i in range(24): e=emp((0,0,0));jet(e,.42);J.append((e,(-2.6+1.05*(i%6))+.5*((i//6)%2),i//6,i))
    H=hud(('GHANA IS...',.35,INK(),.05,.62),('SO COOKED!!',.33,RDK(),.68,99),y=.91)
    def u(p,t):
        for e,x,j,i in J: y=17.-10.5*t+1.7*j;e.location=(x,y,2.75+.28*j+.05*sin(t*5+i));e.rotation_euler=(.06,.10*sin(t*4+i),0)
        o=t>.45;g.pose(la=(2.55,.30),ra=(2.55,.30),le=1.5,re=1.5,brow=.98,look=(.3*sin(t*9),.9),head=(-.22,0,0)) if o else g.pose(la=(.3,.15),ra=(.3,.15),le=.3,re=.3,brow=.3,look=(0,.6));g.idle(1.);g.root.rotation_euler=(0,0,.06*sin(t*34)*o);g.mouth('open' if o else 'flat');drip(S1,t if o else -9);titles(H,t);camh(mix((.9,-1.6,.55),(0,-2.7,1.05),ease(t/1.2)),mix((0,1.3,1.75),(0,1.3,1.72),ease(t/1.2)),29,t,.012+.05*(.4<t<1.6))
    return u
# ================================================================ STRATEGY
def e_drive():
    M=D.map();F=D.figs(M,1.);[q.data.materials.__setitem__(0,mat('nb'+n,cc,.6,emit=.12)) for n,cc in(('Benin',(.85,.30,.04)),('Togo',(.42,.12,.60))) for q in M.c[n].children];c=auto((.80,.04,.04));c.scale=(.42,)*3;S1=sweat(F[0]);Dst=smoke(8,(.80,.70,.55),.4);ex=text('!?',(0,0,0),.55,RDG(),None,ext=.03);ex.rotation_euler=(pi/2-.6,0,0)
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,.92),('JUST DRIVE!',.37,NGT(),.98,2.30),('WAIT...',.48,WE(2.),2.38,3.04),('2 COUNTRIES',.33,RDG(),3.10,4.04),('IN BETWEEN!',.335,RDG(),4.08,99),y=.84);a=(M.P(7.2,8.6,.3),5.6,.78,-.05);b=(M.P(3.4,7.9,.25),3.5,.70,.10);d=(M.P(1.7,8.0,.25),3.6,.84,0.)
    def u(p,t):
        k=ease((t-.95)/1.35);x=mix(8.6,3.55,k);s=.10*abs(sin(t*18))*(.95<t<2.3);c.location=M.P(x,8.0-.35*sin(k*3),M.top+.02+s*.35);c.rotation_euler=(.28*math.exp(-max(0,t-2.3)*6)*(t>2.3),0,-pi/2+.10*sin(k*6))
        for i,o in enumerate(Dst): h=(t*2+i/8)%1;o.location=M.P(x+.6+1.1*h,8.0+.15*sin(i*3),M.top+.05+.12*h) if 1.<t<2.5 else (0,0,-9);o.scale=(.03+.05*h,)*3
        for i,n in enumerate(('Benin','Togo')): v=t-3.12-.14*i;M.c[n].location.z=.26*ease(v/.14)+.20*abs(sin(v*9))*math.exp(-max(0,v)*2.) if v>0 else 0
        ex.location=M.P(2.55,9.6,1.0);ex.scale=(pops(t,2.38,9)*(1+.1*sin(t*14)) if 2.38<t<3.1 else .001,)*3
        (yes(F[0]) if t<2.3 else F[0].pose(la=(.5,.5),ra=(.5,.5),le=.4,re=.4,brow=.95,look=(-.9,-.3)));cross_(F[1]) if t<2.4 else yes(F[1]);[q.idle(1.) for q in F];F[0].mouth('open' if t<2.3 else 'flat');F[1].mouth('smirk' if t<2.4 else 'grin');drip(S1,t if t>2.5 else -9);titles(H,t)
        v=fly(a,b,(t-1.0)/1.1,.6) if t<2.9 else fly(b,d,(t-2.9)/.35,.4);look(*v,t=t,amt=.008+.05*math.exp(-abs(t-2.35)*8)+.05*math.exp(-abs(t-3.2)*8))
    return u
def f_jam():
    daysky((.50,.52,.58));box((0,20,-.05),(60,60,.1),mat('asp',(.07,.07,.075),.95,noise=14),None,bev=0);sun_l();[box((x,1+2.2*i,.006),(.07,1.1,.01),WHT(),None,bev=0) for x in(-.62,.62) for i in range(8)];C=((.75,.05,.04),(.10,.30,.70),(.85,.85,.85),(.10,.42,.20),(.15,.15,.17));A=[];r=random.Random(4)
    for i in range(21):
        l,j=i%3,i//3
        if l==1 and j==0: continue
        e=bus(.92) if (i*7)%4==1 else auto(C[(i*3)%5]);e.location=(-1.25+1.25*l+r.uniform(-.06,.06),.6+1.75*j+.5*(l!=1)*r.random(),0);A.append((e,e.location.x,r.random()*6,i))
    B=bus(1.0);n=ng_((0,0,0),0,'flat',.60);n.root.parent=B;S1=sweat(n);HK=[text('HONK!',(0,0,0),.26,Y_(2.),None,ext=.02) for _ in range(4)];[setattr(q,'rotation_euler',(pi/2,0,0)) for q in HK];[box((x,7.5+1.5*i,1.6+.3*(i%3)),(1.6,1.,3.4+.7*(i%3)),mat('hs%d'%(i%3),((.62,.44,.28),(.70,.62,.50),(.45,.50,.52))[i%3],.9),None,bev=.02) for i,x in enumerate((-3.0,3.0,-3.3,3.3,-3.6,3.6,-4,4))]
    H=hud(('MEANWHILE...',.32,INK(),.05,.74),('STUCK IN...',.37,RDK(),.80,1.44),('LAGOS TRAFFIC',.28,RDK(),1.50,99),y=.91)
    def u(p,t):
        B.location=(0,.75,.02*abs(sin(t*14)));B.rotation_euler=(0,.012*sin(t*31),0);n.root.location=(0,.05,.62);o=t>.8;(n.pose(la=(.95,-.5),ra=(.95,-.5),le=1.7,re=1.7,brow=-.2,lid=.4,look=(.8*sin(t*3),0)) if not o else n.pose(la=(2.6,.35),ra=(2.6,.35),le=.3+.3*abs(sin(t*9)),re=.3+.3*abs(sin(t*9)),brow=-.95,head=(-.15,0,0),look=(0,.3)));n.idle(1.);n.mouth('open' if o else 'flat');drip(S1,t)
        for e,x,f,i in A: e.location.z=.02*abs(sin(t*13+f));e.rotation_euler=(0,.015*sin(t*27+f),0)
        for i,q in enumerate(HK): v=(t*1.3+i*.25)%1;q.location=((-1.05,1.05,-.85,.9)[i],1.4,1.35+.5*v);q.scale=(ease(v*5)*(1-.6*v),)*3
        titles(H,t);camh(mix((0,-1.9,1.25),(0,-2.7,2.9),ease((t-.5)/1.5)),mix((0,.9,1.45),(0,2.0,1.15),ease((t-.5)/1.5)),30,t,.009)
    return u
# ================================================================ ROUND 3: football
def g_foot():
    A=_ae.stad(False,75,6);C=_ae.Crowd(A);_ae.goal_(3.4);g=gh_((0,0,0),0,'grin',.95);b=_ae.ball_(.17);H=hud(('ROUND 3: FOOTBALL',.225,INK(),.05,1.56),('LAST WORLD CUP',.255,INK(),1.64,2.50),('GHANA: PLAYING',.255,RDK(),2.56,99),y=.91)
    def u(p,t):
        C(t,.22);k=t>2.05;q=t-2.05;h=t%.62/.62
        if not k: b.location=(.50+.06*sin(t*5),.55,1.25+1.05*4*h*(1-h));g.pose(la=(.5,.7),ra=(.5,.7),le=.4,re=.4,brow=.3,look=(.7,.6),head=(-.16*(1-h),0,0))
        else: b.location=(mix(.5,.9,min(1,q/.45)),mix(.45,3.7,min(1,q/.45)),1.2+.55*sin(pi*min(1,q/.45))-(1.0*ease((q-.45)/.4)));yes(g)
        b.rotation_euler=(t*7,0,t*3);g.root.location=(-.15*k*ease(q/.3),1.0,.04*abs(sin(t*10))+(.35*abs(sin(q*7)) if k else 0));g.root.rotation_euler=(0,0,0);g.idle(1.);g.mouth('grin' if not k else 'open');titles(H,t);camh(mix(mix((1.3,-1.6,.6),(0,-2.7,1.3),ease(t/1.4)),(-.3,-3.0,1.5),sm(2.,2.4,t)),mix((0,1.,1.55),(0,1.3,1.55),sm(2.,2.4,t)),30,t,.009+.06*math.exp(-abs(q)*7)*k)
    return u
def g_tv():
    room((.20,.07,.03));box((0,1.55,.42),(2.1,.8,.5),mat('sof',(.06,.20,.34),.9,noise=12),None,bev=.10);box((0,1.95,.95),(2.1,.30,.9),mat('sof',(.06,.20,.34),.9,noise=12),None,bev=.12);[box((d*1.05,1.5,.66),(.28,.8,.45),mat('sof',(.06,.20,.34),.9,noise=12),None,bev=.10) for d in(-1,1)];n=ng_((0,1.35,.16),0,'flat',.92);S1=sweat(n);pc=emp((.0,.72,.86));lathe([(.13,-.17),(.19,.15),(.17,.15),(.11,-.15)],mat('pcb',(.85,.05,.05),.6),pc,8);r=random.Random(2);[sph((r.uniform(-.13,.13),r.uniform(-.13,.13),.15+r.uniform(0,.06)),.045,mat('pcn',(.98,.88,.55),.8),pc,seg=8) for _ in range(26)]
    tv=emp((0,-.95,.20));box((0,0,0),(1.55,.08,.95),BLK(),tv,bev=.03);tl=light((0,-1.5,1.5),(0,1.4,1.3),260,.9,(.55,1,.65));key3((0,1.,1.4),.75);H=hud(('NIGERIA?',.43,NGT(),.08,.94),('ON TV!!',.52,RDG(),1.00,2.18),('2 : 1',.62,Y_(2.3),2.28,99),y=.90)
    def u(p,t):
        o=t>1.55;n.pose(la=(.75,-.30),ra=(.75+.9*abs(sin(t*6))*(not o),-.30),le=1.0,re=1.0+.5*abs(sin(t*6))*(not o),brow=.2 if not o else .9,lid=.35 if not o else 0,look=(0,-.5)) if t<2.2 else n.pose(la=(2.3,.1),ra=(2.3,.1),le=1.8,re=1.8,brow=.95,look=(0,-.5));n.idle(1.);n.mouth('flat' if t<2.2 else 'open');drip(S1,t if o else -9);tl.data.energy=230+90*sin(t*19)+60*sin(t*31);pc.rotation_euler=(0,.05*sin(t*12),0);titles(H,t);camh(mix((1.5,-1.9,1.9),(0,-2.6,1.55),ease(t/1.4)),mix((0,1.1,1.2),(0,1.1,1.36),ease(t/1.4)),30,t,.008+.05*math.exp(-abs(t-2.3)*8))
    return u
# ================================================================ PLOT TWIST: the onions
def h_stop():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass((.26,.40,.12));sun_l();box((0,20,-.02),(2.9,60,.06),mat('asp',(.07,.07,.075),.95,noise=14),None,bev=0);[box((0,1+2.0*i,.014),(.08,1.0,.01),WHT(),None,bev=0) for i in range(9)];T=emp((0,0,0));g=mat('trg',(.03,.30,.14),.45);box((0,-.05,.95),(1.15,.85,1.05),g,T,bev=.10);box((0,-.49,1.12),(.92,.04,.42),mat('agl',(.05,.08,.12),.1),T,bev=.02);box((0,1.5,.55),(1.25,2.2,.16),OAK(),T,bev=.02);[box((d*.60,1.5,.85),(.06,2.2,.5),OAK(),T,bev=.02) for d in(-1,1)];[cyl((d*.52,y,.27),.27,.18,BLK(),T,(0,pi/2,0)) for d in(-1,1) for y in(.0,1.1,2.1)];[sph((d*.40,-.50,.68),(.09,.04,.08),WE(1.8),T,seg=12) for d in(-1,1)];r=random.Random(5)
    for i in range(48): z=.80+.24*(i//16);o=onion(T,.95-.1*(i//16));o.location=(r.uniform(-.42,.42)*(1-.15*(i//16)),.62+.115*(i%16),z+.05*r.random());o.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.5,.5),0)
    Q=[onion(None,.62) for _ in range(12)];n=ng_((0,0,0),pi,'flat',.84);sg=emp((0,-.05,-.52),n.arm[1]);cap((0,0,.1),(0,0,-.55),.022,OAK(),sg);cyl((0,0,-.80),.30,.05,mat('stp',(.85,.03,.03),.4),sg,(pi/2,0,0),v=8);st_=text('STOP',(0,.03,-.80),.185,WE(1.2),sg,ext=.004);st_.rotation_euler=(-pi/2,0,0)
    H=hud(('PLOT TWIST!',.35,RDK(),.05,1.06),('LAST YEAR...',.35,INK(),1.14,2.24),('NO MORE...',.38,RDK(),2.62,3.46),('ONIONS!!',.46,RDK(),3.52,99),y=.91)
    def u(p,t):
        k=min(1,t/2.68);y=mix(9.,1.9,1-(1-k)**1.5);h=t-2.68;T.location=(0,y,.03*abs(sin(t*17))*(h<0));T.rotation_euler=(.10*math.exp(-max(0,h)*4)*sin(max(0,h)*14)*(h>0),0,0)
        for i,o in enumerate(Q): v=h-.05*i;a=1.0+.9*((i*.37)%1);d=(1 if i%2 else -1);o.location=(d*(.3+a*.75*v),2.1-1.15*v*a,max(.13,1.7+1.5*v-4.6*v*v)) if 0<v<1.5 else ((0,0,-9) if v<=0 else (d*(.3+a*1.12),2.1-1.72*a,.13));o.rotation_euler=(v*6,v*3*d,0)
        q=ease((t-2.25)/.25);n.root.location=(mix(-2.6,0,q),.55,0);n.root.rotation_euler=(0,0,mix(-pi/2,0,ease((t-3.0)/.3)) if t>3. else (-pi/2 if q<1 else pi));o=t>3.0
        n.root.rotation_euler=(0,0,0) if t>2.95 else (0,0,pi if q>=1 else pi/2);n.pose(la=(.5,.7),ra=(2.75,.15),le=.3,re=.05,brow=-.8,lid=.15);n.idle(1.);n.mouth('open' if t>2.6 else 'flat');titles(H,t);camh(mix(mix((1.9,-1.2,.6),(.7,-2.6,1.2),ease(t/1.8)),(0,-2.9,1.5),sm(2.5,2.9,t)),mix((0,3.5,1.0),(0,1.2,1.55),sm(1.6,2.7,t)),30,t,.009+.13*math.exp(-abs(h)*6)*(h>-.1))
    return u
def h_cry():
    room((.05,.16,.20));key3((0,.8,1.4),1.1);box((0,.35,.35),(2.6,.9,.70),OAK(),None,bev=.04);P,R=pot(None,.48,False);P.location=(0,.30,.70);g=gh_((0,1.15,.24),0,'sad' if 0 else 'flat',.95);L=drops(40);H=hud(('GHANA: CRYING',.27,GHT(),.06,1.38),('WITHOUT ONIONS!',.245,RDG(),1.46,99),y=.91)
    def u(p,t):
        o=t>1.45;g.pose(la=(2.25,-.15),ra=(2.25,-.15),le=2.0,re=2.0,brow=.98,lid=.3,head=(-.10,0,.10*sin(t*9))) if not o else g.pose(la=(.9,.9),ra=(.9,.9),le=.9,re=.9,brow=.98,look=(0,-.7),head=(.05,0,.06*sin(t*12)));g.idle(1.);g.mouth('open')
        for i,w in enumerate(L): v=(t*1.5+i/40*3)%1;d=1 if i%2 else -1;a=.5+.9*((i*.37)%1);w.location=(d*(.14+.75*a*v),.82-.55*v*a,1.78+1.0*v*a-2.6*v*v) if t>.25 else (0,0,-9);w.scale=(.03,.03,.045)
        P.rotation_euler=(.10*o,0,0);titles(H,t);camh(mix((.6,-1.7,2.2),(0,-2.35,1.85),ease(t/1.0)),(0,.9,1.52),30,t,.009+.04*math.exp(-abs(t-1.5)*8))
    return u
# ================================================================ PARTNERS: the chef from Senegal
def i_call():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((-2.5,4.2,2),(5,.1,8),mat('wgn',(.03,.24,.10),.85),None,bev=0);box((2.5,4.2,2),(5,.1,8),mat('wgo',(.44,.24,.03),.85),None,bev=0);a=ng_((-.90,.55,0),.3,'grin',.84);b=gh_((.90,.55,0),-.3,'grin',.84);ha=[handset(a,-1,False),handset(b,1,False)];s=sn_((0,1.9,0),0,'smirk',1.02);pa=plate(None,.80,(.05,.40,.15));pb=plate(None,.80,(.92,.62,.05));PO,_=pot(None,.50);SP=[box((0,3.9,0),(.06,.03,1.3),Y_(1.6),None,bev=0) for _ in range(18)];CR=[text('CRACK',(0,0,-9),.18,RDG(),None,ext=.01) for _ in range(0)];S1=sweat(a);S2=sweat(b);C=Conf(40,3,.8) if 'Conf' in globals() else None
    light((-2.6,-3,3.6),(0,.9,1.3),520,.6,(1,.90,.78));light((2.6,-2.6,2.8),(0,.9,1.3),330,.6,(.85,.85,1));light((0,-.6,3.8),(0,2.2,1.6),260,.8,(1,.95,.88));H=hud(('THE PARTNERS!',.28,Y_(2.3),.06,.78),('CALL SENEGAL!',.28,WE(2.),.85,2.02),('BEST JOLLOF?!',.285,Y_(2.3),2.10,3.80),('SENEGAL?',.42,WE(2.),3.88,4.60),('I INVENTED IT!',.285,GHT(),5.10,6.40),('EMOTIONAL DAMAGE',.225,RDG(),6.46,99),y=.90)
    def u(p,t):
        o=t>5.15;w=t>6.45;k=ease((t-1.30)/.35);f=2.0<t<4.7
        for c,d,S_ in((a,-1,S1),(b,1,S2)):
            r='ra' if d>0 else 'la';l='la' if d>0 else 'ra';e_='re' if d>0 else 'le';q='le' if d>0 else 're'
            if w: c.pose(la=(.25,.1),ra=(.25,.1),le=.2,re=.2,brow=.98,lid=.35,head=(.22,0,0),look=(0,-.6))
            else: c.pose(**{r:(2.2,-.1),e_:1.7,l:(1.45 if f else .9,.0),q:.2 if f else .6},brow=(.3 if not o else .98) if not f else -.4,look=(-d*.9*(t>1.4),.1))
            c.idle(1.);c.root.rotation_euler=(0,0,-d*(.25+.35*k*(not w)));c.root.location.z=.07*abs(sin(t*10+d))*(t<4.6);c.root.location.x=d*mix(.66,.90,k);c.mouth('open' if (t<1.2 and sin(t*15+d)>-.2) or (f and sin(t*14+d*2)>0) or (o and not w) else ('flat' if w or o else 'grin'));drip(S_,t if o else -9)
        for e,d in((pa,-1),(pb,1)): j=ease((t-2.0)/.25);h=t-6.5;e.location=(d*.36,.75,1.0+.05*sin(t*12+d)) if t<6.5 else (d*(.36+.3*h),.75-.3*h,max(.05,1.0+.5*h-5*h*h));e.scale=(.80*j+.001,)*3;e.rotation_euler=(0,d*2.2*ease(h/.5)*(h>0),0)
        s.root.location=(0,1.9,mix(-3.2,.12,k)+.06*abs(sin(t*6))*(t<4)+(.18*abs(sin((t-5.1)*8))*(5.1<t<6.2)));PO.location=(0,1.35,mix(-1.6,.92,ease((t-5.0)/.22)));PO.scale=(.50*(1 if t>4.95 else .002),)*3
        (s.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.1,lid=.25,look=(.8*(1 if sin(t*5)>0 else -1)*(t>2.),0)) if t<4.6 else s.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.45) if not o else s.pose(la=(1.1,.30),ra=(1.1,.30),le=.9,re=.9,brow=.3,lid=.15));s.idle(1.);s.mouth('smirk' if t<4.6 else ('flat' if not o else ('open' if t<6.2 and sin(t*14)>-.4 else 'grin')))
        for i,q in enumerate(SP): an=i*2*pi/18+.4*t;q.location=(1.55*cos(an),3.9,1.9+1.55*sin(an)) if o else (0,0,-9);q.rotation_euler=(0,pi/2-an,0)
        titles(H,t);z=sm(1.2,1.5,t);y=sm(4.55,4.85,t)*(1-sm(5.1,5.3,t));camh(mix(mix(mix((-1.3,-1.8,1.3),(0,-2.6,1.6),ease(t/1.)),(0,-2.95,1.65),z),(0,-1.0,1.85),y),mix(mix((0,.9,1.35),(0,1.1,1.42),z),(0,1.9,1.72),y),30,t,.008+.10*math.exp(-abs(t-5.25)*6)+.05*math.exp(-abs(t-6.5)*7))
    return u
# ================================================================ 1969 and 1983 (quiet: checked bags on an empty road, nobody is shown)
def j_bag():
    dusk_();lawn((.13,.10,.05));box((0,20,-.02),(3.0,70,.06),mat('drt',(.20,.11,.055),.98,noise=9),None,bev=0);r=random.Random(9)
    for i in range(40): x=(1 if i%2 else -1)*r.uniform(1.8,5.5);y=r.uniform(2.,16);[cap((x,y,0),(x+r.uniform(-.14,.14),y+r.uniform(-.1,.1),r.uniform(.15,.42)),.010,mat('grd',(.20,.17,.06),.95)) for _ in range(5)]
    bag((-.10,1.55,0),.16,1.,0)
    for i in range(20): d=1 if i%2 else -1;bag((d*(.98+.16*r.random()),2.5+.85*i*.95,0),r.uniform(-.4,.4),r.uniform(.72,.95),i%2)
    [box((d*3.1,9+.0*i,0),(.01,.01,.01),BLK()) for i,d in enumerate((-1,1))];light((-1.8,-1.6,2.6),(0,1.6,.3),90,1.,(1,.78,.55));H=hud(('1969',.50,WE(1.6),.12,1.12),('GHANA THROWS OUT',.225,WE(1.6),1.20,2.60),('MANY NIGERIANS',.25,WE(1.6),2.68,3.80),('1983',.50,WE(1.6),3.98,5.06),('NIGERIA THROWS OUT',.21,WE(1.6),5.14,6.20),('1 MILLION GHANAIANS',.200,WE(1.6),6.28,7.46),('2 WEEKS',.40,WE(1.6),7.56,8.36),('A WHOLE LIFE',.30,WE(1.6),8.42,9.30),('1 BAG',.46,WE(1.6),9.36,99),y=.88)
    def u(p,t): titles(H,t);k=sm(0,10.,t);camh(mix((.5,-3.3,1.9),(.05,-.95,.95),k),mix((0,5.,1.35),(-.04,2.2,.86),k),29,t,.002)
    return u
# ================================================================ the open last round
def l_last():
    W_((.02,.02,.06),.6);floor((.07,.06,.14),.2);[box((-2.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgn',(.10,1,.35),.4,emit=2.6),None,bev=.02) for i in range(5)];[box((.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgo',(1,.62,.05),.4,emit=2.8),None,bev=.02) for i in range(5)];a=ng_((-.72,1.25,0),.2,'grin',.94);b=gh_((.72,1.25,0),-.2,'grin',.94);box((0,.35,.36),(2.5,.7,.72),mat('dsk_',(.10,.14,.30),.4),None,bev=.05);P1=plate(None,1.05,(.05,.40,.15));P2=plate(None,1.05,(.92,.62,.05));St=smoke(16,(1,.98,.95),.30)
    light((-2.2,-2.4,3.2),(-.5,.9,1.3),360,.5,(.75,1,.8));light((2.2,-2.4,3.2),(.5,.9,1.3),360,.5,(1,.85,.55));light((0,-3,2.6),(0,.9,1.2),280,.6,(1,.95,.9));H=hud(('THE LAST ROUND!',.265,Y_(2.3),.08,1.30),('WHOSE JOLLOF...',.265,WE(2.),1.38,2.06),('IS BETTER?!',.36,Y_(2.3),2.12,99),y=.91)
    def u(p,t):
        o=t>1.38;j=ease((t-.15)/.3);P1.location=(-.50,.20,.72+1.2*(1-j));P2.location=(.50,.20,.72+1.2*(1-j));[setattr(q,'rotation_euler',(0,0,t*1.2*d)) for q,d in((P1,1),(P2,-1))]
        for i,(c,d) in enumerate(((a,1),(b,-1))): (fists(c,t,i,d) if not o else c.pose(la=(1.2+.25*sin(t*13+i),.05),ra=(1.2+.25*sin(t*13+i),.05),le=.2,re=.2,brow=-.5,look=(d*.8,0)));c.idle(1.);c.root.location.z=.07*abs(sin(t*9+i));c.mouth('open' if o and sin(t*13+i*3)>-.2 else 'grin')
        for i,q in enumerate(St): f=(t*.7+i/16)%1;q.location=((-.5 if i%2 else .5)+.07*sin(i*2+t*3)+(.16 if i%4<2 else -.16),.10,1.0+.30*f);q.scale=(.02+.03*f,)*3
        titles(H,t);camh(mix(mix((0,-1.0,1.05),(0,-2.9,1.75),ease(t/1.2)),(0,-2.7,1.7),sm(1.3,1.6,t)),mix((0,.4,.85),(0,1.0,1.36),ease(t/1.2)),30,t,.009+.05*math.exp(-abs(t-2.15)*7))
    return u
def m_end(): return D.end(-1,.04,.80,1.46)
CUTS=[(0,a_rice,'cut'),(4.34,b_vs,'whip'),(5.60,b_who,'cut'),(6.34,c_sold,'whip'),(12.55,d_air,'whip'),(19.02,d_sky,'cut'),(20.95,e_drive,'whip'),(25.65,f_jam,'cut'),(28.58,g_foot,'whip'),(32.15,g_tv,'cut'),(35.20,h_stop,'whip'),(39.45,h_cry,'cut'),(41.82,i_call,'whip'),(49.85,j_bag,'black'),(60.20,k_fl,'cut'),(61.72,l_last,'whip'),(64.30,m_end,'whip')]
END=67.2
