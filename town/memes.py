"""meme guests, all built from the same blocks as the town people: a wooden night drummer, a pig on the phone, a singing head in a toilet"""
from town import *
import town
from forget_shots import tk,say,bounce,S_,crowd_,cheer
def cop(loc,rz=0):
    o=folk(6,loc,rz,top=(.06,.14,.45),pants=(.04,.07,.20),shoes=(.03,.03,.05),hat='cap');bs(o.M('hat','cp',(0,0,0)))['Base Color'].default_value=(.04,.08,.30,1);return o
class Tung:
    """log with a face, thin arms and a bat"""
    def __init__(s,loc=(0,0,0),rz=0,k=1.):
        s.r=emp(loc,None,(0,0,rz));s.r.scale=(k,)*3;w=mat('tlog',(.58,.31,.12),.75);d=mat('tdk',(.36,.17,.06),.8);b=s.b=emp((0,0,0),s.r);s.leg=[];s.arm=[]
        for q in(-1,1):
            L=emp((.13*q,0,.42),b);s.leg.append(L);cyl((0,0,-.18),.055,.36,d,L);box((0,-.05,-.38),(.16,.28,.09),d,L,.03);a=emp((.29*q,0,1.02),b);s.arm.append(a);cyl((0,0,-.22),.050,.46,d,a);sph((0,0,-.47),(.085,.085,.085),w,a,seg=14)
        s.h=emp((0,0,.42),b);cyl((0,0,.55),.29,1.10,w,s.h,v=28,bev=.05);cyl((0,0,1.105),.235,.02,mat('tring',(.80,.55,.28),.8),s.h);cyl((0,0,1.118),.13,.012,d,s.h);[box((.17*sin(a),-.29*cos(a)*.99,z),(.018,.012,h),d,s.h,.004,(0,0,a*.6)) for a,z,h in((-.9,.25,.32),(.95,.30,.38),(-.5,.13,.18),(.45,.12,.16),(1.1,.85,.25),(-1.1,.80,.25))]
        W=mat('twh',(.96,.96,.94),.35);I=mat('tin',INK,.3);s.eye=[]
        for q in(-1,1): e=emp((.115*q,-.255,.78),s.h);s.eye.append(e);sph((0,0,0),(.095,.055,.115),W,e,seg=22);sph((0,-.047,-.005),(.042,.018,.052),I,e,seg=16);sph((.012,-.064,.018),(.012,.006,.014),W,e,seg=10)
        sph((0,-.30,.63),(.05,.05,.07),w,s.h,seg=16);s.mo=emp((0,-.282,.46),s.h);sph((0,0,0),(.13,.03,.06),mat('tmo',(.12,.012,.015),.5),s.mo,seg=22);box((0,-.022,.028),(.17,.02,.028),W,s.mo,.008);s.brow=[box((.115*q,-.285,.925),(.15,.03,.035),d,s.h,.01,(0,.25*q,0)) for q in(-1,1)]
        s.bat=emp((0,0,-.47),s.arm[1],(1.2,0,0));cyl((0,0,.32),.032,.62,mat('bat',(.82,.58,.30),.6),s.bat,r2=.075);sph((0,0,.63),(.075,.075,.05),mat('bat'),s.bat,seg=16)
    def __call__(s,T,hit=1.,walk=0.,talk=.6):
        """swings the bat, stares, talks"""
        q=bounce(T,1.6);s.arm[1].rotation_euler=(-1.0-.9*q*hit,-.15,0);s.arm[0].rotation_euler=(-.5+.5*sin(T*6),.35,0);s.b.location.z=.06*q;s.h.rotation_euler=(.05*sin(T*5),.07*sin(T*5+1),.12*sin(T*2.3));s.mo.scale=(1,1,.35+talk*bounce(T,3.2));[setattr(e,'scale',(1,1,.06 if T%2.3<.09 else 1)) for e in s.eye]
        for i,l in enumerate(s.leg): l.rotation_euler=(.6*walk*sin(T*9+pi*i),0,0)
def pork(loc=(0,0,0),rz=0,**k):
    """pig in a track suit; also the driver of the other town in "gta" """
    p=P(loc,rz,1.04,**dict(dict(skin=(.93,.52,.48),top=(.06,.07,.10),coat=(.30,.70,.08),pants=(.06,.07,.10),shoes=(.92,.92,.90),hair=(.55,.22,.20),cut=None,cheeks=False),**k));f=p.f;m=p.M('head','snout',(.86,.36,.36),.5);d=p.M('head','nos',(.38,.09,.11),.6);A=lambda o:p.A('head',o)
    A(cyl((0,-.055,-.035),.092,.13,m,f,(pi/2,0,0),v=28,bev=.025));[A(sph((.036*q,-.122,-.035),(.017,.008,.028),d,f,seg=12)) for q in(-1,1)];p.mo.location.z-=.055
    for o in(p.smile,p.frown,p.flat): o.location.z-=.055
    for q in(-1,1): A(box((.235*q,-.03,.565),(.20,.07,.21),p.M('head','k',(0,0,0)),p.h,.045,(.35,.35*q,.0)));A(box((.235*q,-.072,.550),(.11,.03,.12),m,p.h,.02,(.35,.35*q,0)))
    return p
class Bowl:
    """toilet with a head on a stretchy neck; who = a person whose body is hidden"""
    def __init__(s,loc=(0,0,0),rz=0,p=None,k=1.):
        s.e=emp(loc,None,(0,0,rz));s.e.scale=(k,)*3;w=mat('por',(.93,.94,.95),.12);g=mat('porg',(.70,.76,.80),.3);cyl((0,.02,.17),.20,.34,w,s.e,r2=.25,bev=.03);cyl((0,-.05,.46),.27,.30,w,s.e,r2=.40,v=36,bev=.04);tor((0,-.05,.62),.33,.055,w,s.e);cyl((0,-.05,.60),.30,.03,mat('wat',(.25,.62,.90),.08),s.e);box((0,.42,.86),(.74,.26,.62),w,s.e,.06);box((0,.42,1.19),(.80,.32,.07),w,s.e,.03);cyl((.26,.27,1.02),.035,.06,mat('chr_',(.7,.72,.75),.15,1),s.e,(pi/2,0,0));s.lid=emp((0,.27,.66),s.e,(-.12,0,0));box((0,0,.36),(.62,.05,.72),w,s.lid,.05)
        s.p=p or P((0,0,0),0,1.,skin=(.86,.56,.40),hair=(.10,.06,.03),cut='short');q=s.p;q.fade(0,'torso','arms','legs');q.r.parent=s.e;q.r.location=(0,-.05,0);q.r.rotation_euler=(0,0,0);q.r.scale=(1.05,)*3;sk=q.M('head','k',(0,0,0));s.nk=[cyl((0,-.05,0),.12,.10,sk,s.e,v=20,bev=.03) for _ in range(5)];s.dr=[sph((0,0,0),.03,mat('wat'),s.e,seg=10) for _ in range(8)]
    def __call__(s,T,up=.35,mood='joy',talk=None):
        p=s.p;z=up*(.75+.45*sin(T*7.5));x=.10*sin(T*3.7);base=.52;hz=base+.18+z;p.b.location.z=hz-p.lh-(p.h.location.z);p.b.location.x=x;p.h.rotation_euler=(.10*sin(T*7.5),.22*sin(T*3.7),.35*sin(T*2.9));p.face(mood,talk if talk is not None else .9*bounce(T,3.),1,'open',1.12)
        for i,o in enumerate(s.nk): a=(i+.5)/5;o.location=(x*a,-.05,base+(hz+.08-base)*a);o.scale=(1,1,max(.6,(hz-base)*2.4))
        for i,o in enumerate(s.dr): a=(T*1.4+i/8)%1;o.location=(.45*a*cos(i*2.4),-.05+.45*a*sin(i*2.4),.65+.7*sin(pi*a)-.1*a)
def phone(loc,rot=(0,0,0),p=None,k=1.,name='JOHN PORK'):
    """incoming call; the picture on it is a live pig"""
    e=emp(loc,p,rot);e.scale=(k,)*3;box((0,.05,0),(1.72,.14,3.1),mat('phb',(.03,.03,.04),.25),e,.12);box((0,-.03,0),(1.58,.03,2.94),mat('phs',(.06,.09,.16),.6,emit=.35),e,.05);w=mat('pht',WHITE,.6,emit=.9);word(name,(0,-.06,1.10),.24,w,e);word('is calling...',(0,-.06,.86),.15,w,e);cyl((0,-.045,.10),.58,.02,mat('phc',(.30,.70,.90),.7,emit=.3),e,(pi/2,0,0),v=48);b=[]
    for x,c,n in((-.42,(.90,.08,.06),'g'),(.42,(.08,.70,.18),'r')): q=emp((x,-.06,-1.05),e);b.append(q);cyl((0,0,0),.22,.05,mat('ph'+n,c,.4,emit=.5),q,(pi/2,0,0),v=32);tube([(-.10,-.045,.02 if x>0 else -.03),(-.05,-.045,-.04 if x>0 else .03),(.05,-.045,-.04 if x>0 else .03),(.10,-.045,.02 if x>0 else -.03)],.028,mat('pht'),q)
    return e,b
def night(): square('dusk',ox=-.4);tone((.03,.05,.20),.9,(.10,.12,.36));[setattr(o.data,'energy',.7) or setattr(o.data,'color',(.60,.70,1)) for o in lib.S.objects if o.type=='LIGHT' and o.data.type=='SUN'];light((0,-3.,1.),(0,0,1.),46,.9,(1,.70,.42))
# ---- shots used by several stories
def tungnight(big=1.25,who='happy'):
    night();q=Tung((0,0,0),0,big);h=captain((-1.30,.9,0),.5);c=S_(((.5,-3.2,.45),(0,0,1.0)),((-.35,-2.7,.55),(0,0,1.10)),30)
    def u(k,t,T): q(T,1.,.3);q.r.location.y=.9*(1-ease(k*2.5));h.pose((.7,1.2),(.7,1.2),head=(0,0,-.2));say(h,'K',T,'shock');h.look(1);c(k,T)
    return u
def tungbubble():
    """Bob tells about the drummer; the drummer stands giant behind the roofs"""
    square(ox=1.);b=folk(0,(-.52,-.1,0),.1);h=captain((.66,.0,0),-.4);q=Tung((.05,3.2,-.4),0,2.7);light((0,1.,1.),(0,3.2,3.),60,1.,(1,.35,.25));c=S_(((.1,-4.2,1.3),(.05,0,1.45)),((0,-3.6,1.2),(.05,0,1.65)),34)
    def u(k,t,T): q(T);q.r.location.z=-3.2+2.9*back(k*2.2-.25);b.pose((1.5,.1+.1*sin(T*8)),(.6,1.9-.3*sin(T*8)),head=(-.05,.05*sin(T*5),-.15));b.face('shock',.6*bounce(T,2.6));h.pose((.2,.2),(.2,.2),head=(0,0,-.3));say(h,'K',T,'shock');c(k,T)
    return u
def tungwed():
    square(ox=.8);q=Tung((.50,.05,0),-.15,1.05);p=folk(1,(-.42,0,0),.35,glasses=True);v=mat('veil',(.96,.95,.95),.8);box((0,.30,.30),(.78,.08,.85),v,p.h,.04);box((0,.05,.60),(.72,.60,.07),v,p.h,.03);[sph((.12*i,-.24,.62),.055,mat('ptl',(.95,.30,.50),.7),p.h,seg=12) for i in range(-2,3)];b=emp((0,-.10,-.52),p.arm[0],(1.3,0,0));[sph((.07*cos(i*1.26),.07*sin(i*1.26),.08),.055,mat('ptl'),b,seg=12) for i in range(5)]
    box((0,-.30,.60),(.16,.05,.09),mat('fly',(.80,.06,.08),.6),q.h,.02) if 0 else None;f=confetti(60);X=[folk(4,(-1.35,1.5,0),.2),folk(6,(1.45,1.6,0),-.2)];c=S_(((-.5,-4.0,1.3),(.05,0,1.12)),((.3,-3.4,1.3),(.05,0,1.15)),37)
    def u(k,t,T): f(T);q(T,.7,0,.7);q.r.rotation_euler.z=-.35-.1*sin(T*3);p.pose((1.3,-.2),(.5,.9),head=(0,.16,.25),z=.05*bounce(T,2));p.face('joy',0,1,'happy');cheer(X,T);c(k,T)
    return u
def bowlshot(set_='day',who=None,people=True):
    if set_=='night': night()
    elif set_=='jail':
        room((.42,.60,.86),(.36,.30,.28),low=(.16,.28,.55),wx=5);box((-.1,1.95,2.45),(1.9,.06,.50),mat('psg',(.06,.14,.45),.6),None,.03);word('POLICE',(-.1,1.90,2.45),.36,mat('chalk',(.95,.95,.88),.9))
    else: square(ox=-.5)
    B=Bowl((.0,0,0),0,who() if who else None,1.12);h=captain((-1.05,.35,0),.6) if people else None;o=cop((1.05,.4,0),-.5) if set_=='jail' else None;c=S_(((.4,-3.5,.8),(0,0,1.10)),((-.3,-3.0,.9),(0,0,1.25)),33)
    def u(k,t,T):
        B(T,.10+.42*back(k*3));c(k,T)
        if h: h.pose((.4,.9+.2*sin(T*9)),(.4,.9),head=(0,.05*sin(T*4),.1),lean=(-.08,0,0));say(h,'K',T,'shock');h.look(1,.3)
        if o: o.pose((1.3,.5),(.3,.6),head=(0,0,-.1),lean=(-.1,0,0));o.face('shock',.4)
    return u
def minibowls():
    """three little toilets in Greg's empty head, one bigger with Greg himself"""
    room((.96,.72,.55),(.88,.60,.45),win=None,key=1.1);B=[Bowl((-1.0,.9,0),.25,folk(4),.70),Bowl((1.0,.9,0),-.25,folk(2,hat=None),.70),Bowl((0,-.1,0),0,greg(),1.05)];c=S_(((-.5,-3.7,1.),(0,0,1.0)),((.4,-3.1,1.),(0,0,1.15)),35)
    def u(k,t,T): [b(T+i*.13,.35) for i,b in enumerate(B)];say(B[2].p,'R',T,'joy',eyes='open');c(k,T)
    return u
def porkcall():
    square(ox=.5);e,b=phone((0,1.25,2.05),(-.05,0,0),None,1.12);p=pork();p.fade(0,'torso','arms','legs');p.r.parent=e;p.r.location=(0,-.16,-1.30);p.r.scale=(1.3,)*3;X=[folk(0,(-1.15,.1,0),pi+.45),folk(1,(1.15,.1,0),pi-.45)];h=captain((-.48,-.7,0),pi);c=S_(((.7,-5.0,1.0),(0,0,1.7)),((-.2,-4.2,1.3),(0,0,1.95)),36)
    def u(k,t,T):
        r=sin(T*42)*(sin(T*5)>-.2);e.rotation_euler=(-.05,.025*r,.0);e.location.x=.02*r;b[1].scale=b[0].scale=(1+.12*bounce(T,3),)*3;p.h.rotation_euler=(0,.05*sin(T*4),.15*sin(T*2.4));p.face('happy',0,p.idle(T),big=1.05);cheer(X,T,'shock',.25);x=ease((k-.35)*4);h.r.rotation_euler.z=pi*(1-x);h.pose((.3,1.2*x+.2),(.3,1.2*x+.2),head=(-.25*(1-x),0,0));say(h,'K',T,'shock');c(k,T)
    return u
def police67():
    square(ox=-1.1);O=[cop((x,y,0),r_) for x,y,r_ in((-.45,0,.1),(.48,.12,-.1))];e=emp((0,-.35,2.32));box((0,0,0),(1.5,.05,.72),mat('ltr',(.96,.92,.82),.8),e,.03);w=[word(s,(x,-.04,0),.58,mat('ltx',(.80,.08,.10),.6),e) for s,x in(('6',-.32),('7',.32))];c=S_(((-.4,-4.0,1.1),(0,0,1.40)),((.25,-3.3,1.2),(0,0,1.45)),36)
    def u(k,t,T):
        a=sin(T*8.5);x=ease((k-.35)*4);w[0].location.z=.10*a*x;w[1].location.z=-.10*a*x;e.rotation_euler=(0,.04*sin(T*4),0)
        for i,o in enumerate(O): o.pose((1.25+.45*a*x,.15),(1.25-.45*a*x,.15),head=(-.2*(1-x),.10*a*x,0),z=.03*abs(a)*x);o.face('shock' if x<.5 else 'joy',.3*bounce(T,2),eyes='open')
        c(k,T)
    return u
def dilemma():
    """he asks the viewer, straight into the camera; behind him everybody waits"""
    square('dusk',ox=.6);h=captain((0,-.3,0));X=crowd_(((0,(-.95,.8,0)),(1,(.95,.8,0)),(4,(-.45,1.7,0)),(5,(.5,1.7,0))));light((0,-2.6,2.),(0,0,1.),36,.6,(1,.85,.65));c=S_(((0,-4.0,1.2),(0,0,1.2)),((0,-3.0,1.2),(0,0,1.2)),38)
    def u(k,t,T): h.pose((.3,.3),(1.35*ease(k*3-.8),.05));say(h,'K',T,'neutral');[(p.pose((.1,.1),(.1,.1)),p.face('neutral',0,p.idle(T))) for p in X];c(k,T)
    return u
def worse():
    night();h=captain((0,0,0),0);c=S_(((0,-3.0,1.1),(0,0,1.18)),((0,-1.7,1.25),(0,0,1.26)),34)
    def u(k,t,T): h.pose((.2+.6*k,.2),(.2+.6*k,.2),head=(-.10*k,0,.5*sin(T*2.)*(1-k)));say(h,'K',T,'shock');h.look(1.*sin(T*3)*(1-k),.6*k);c(k,T)
    return u
def duck(loc,rz=0,k=1.):
    """tiny yellow duck, hidden in one shot of every story for viewers to find"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;y=mat('dky',(1,.72,.05),.4);o=mat('dko',(.95,.35,.04),.5);sph((0,.02,.09),(.10,.13,.09),y,e,seg=18);sph((0,-.06,.21),.072,y,e,seg=18);box((0,-.14,.20),(.06,.07,.025),o,e,.01);sph((0,.14,.13),(.04,.05,.04),y,e,seg=12);[sph((.035*d,-.115,.235),(.012,.008,.014),mat('ktx',INK),e,seg=8) for d in(-1,1)];return e
