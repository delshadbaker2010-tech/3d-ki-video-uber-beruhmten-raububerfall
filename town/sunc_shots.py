"""shots of "sunc": dad without the mask, the sun that is an eye, the smile, the sun on the street"""
from sunb_shots import *
import sunb_shots as B1,w3
from sunb_shots import _wrap
KEEP=STILL=()
SH=[(0,0,'town0'),(0,3,'boss0'),(0,8,'dad0'),(1,0,'photo'),(1,5,'storm'),(2,0,'whyc'),(3,0,'notin'),(3,5,'itout'),(4,0,'what_'),(4,3,'point_'),(5,0,'sunclose'),(6,0,'eye1'),(6,5,'eye2'),(6,7,'cooked3'),(7,0,'feeds'),(7,8,'bigger'),(8,0,'guess'),(8,3,'panic'),(9,0,'build_'),(9,7,'lampc'),(9,11,'hates'),(10,0,'first1'),(10,6,'first2'),(11,0,'maskh'),(11,5,'forgot'),(12,0,'looks'),(12,6,'noname'),(13,0,'hole_'),(13,7,'comes'),(14,0,'finnup'),(14,6,'finnf'),(15,0,'finnsm'),(16,0,'bro_'),(16,2,'try1'),(16,6,'try2'),(16,10,'pupil'),(17,0,'nobody'),(17,5,'gregw'),(18,0,'drops'),(19,0,'lone'),(19,3,'lten'),(19,5,'lall'),(20,0,'shrink'),(20,5,'notclose'),(20,10,'notl'),(21,0,'pocketd'),(21,8,'dusty'),(21,12,'myname'),(22,0,'never1'),(23,0,'born'),(24,0,'captd'),(25,0,'smiled'),(25,4,'real_'),(25,7,'beam'),(25,14,'closed'),(26,0,'roofoff'),(26,8,'street1'),(26,14,'face1'),(27,0,'gregaura'),(28,0,'sign1'),(28,7,'sign2'),(29,0,'walk1'),(29,8,'ever')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/sunc/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
def dad(loc=(0,0,0),rz=0,hold=False,**k):
    b=boss(loc,rz,mask=False,**dict(dict(cut='mess',freckles=True),**k))
    if hold: g=boss((0,300,0),0);g.mk.parent=b.arm[1];g.mk.location=(0,-.16,-.66);g.mk.rotation_euler=(.9,0,0)
    return b
def family(hz=0): return hero((-.9,0,0),.2,coat=None),luna((-1.7,.3,0),.3),mama((1.0,.1,0),-.2)
class Eye:
    """the sun: closed it is a yellow ball, open it is an eye"""
    def __init__(s,loc,R,fire=True):
        s.e=e=emp(loc);s.R=R;lm=s.lm=mat('rsunl',(1,.80,.30),.4,emit=1.25);W=mat('eyw',(.96,.88,.78),.5,emit=.50);I=mat('eyi',(.85,.07,.02),.4,emit=.9);I2=mat('eyj',(1,.42,.05),.4,emit=1.3);K=mat('eyk',(.01,.004,.004),.3);V_=mat('eyv',(.70,.04,.03),.5,emit=.35);H=mat('eyh',(1,1,1),.3,emit=2.)
        s.g=g=emp((0,0,0),e);sph((0,0,0),(.95*R,)*3,W,g,seg=56);sph((0,-.875*R,0),(.45*R,.065*R,.45*R),K,g,seg=40);sph((0,-.885*R,0),(.42*R,.065*R,.42*R),I,g,seg=40);sph((0,-.905*R,0),(.27*R,.060*R,.27*R),I2,g,seg=36);s.p=sph((0,-.93*R,0),(.10*R,.050*R,.23*R),K,g,seg=30);sph((.15*R,-.95*R,.17*R),(.07*R,.03*R,.07*R),H,g,seg=16);sph((-.13*R,-.95*R,-.15*R),(.03*R,.02*R,.03*R),H,g,seg=12);r=random.Random(5)
        for i in range(15):
            a=2*pi*i/15+.1;P=[]
            for j in range(6): q=.90-.07*j;a_=a+r.uniform(-.07,.07);x,z=q*cos(a_),q*sin(a_);P.append((.955*R*x,-.955*R*max(0,1-x*x-z*z)**.5,.955*R*z))
            tube(P,.011*R,V_,g)
        s.l=[]
        for d in(0,1):
            V=[];F=[];n,m=48,12
            for j in range(m+1):
                t=pi/2*j/m
                for i in range(n): a=2*pi*i/n;V.append((R*cos(t)*cos(a),R*cos(t)*sin(a),R*sin(t)))
            F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m) for i in range(n)];me=bpy.data.meshes.new('lid');me.from_pydata(V,[],F);[setattr(f,'use_smooth',True) for f in me.polygons];q=emp((0,0,0),e);w2._obj(me,lm,q,(0,0,0),(pi if d else 0,0,0));rg=tor((0,0,0),R*1.0,.022*R,mat('rsunr',(1,.48,.08),.5,emit=.9),q);s.l.append((q,rg))
        s.f=[]
        if fire:
            fm=mat('rsunf',(1,.50,.08),.5,emit=1.2)
            for i in range(18): a=2*pi*i/18;f=emp((0,.1*R,0),e,(0,a,0));cyl((0,0,1.20*R),.13*R,.34*R,fm,f,v=10,r2=.002);s.f.append(f)
        s.open(0)
    def open(s,q,fire=None):
        for i,(o,rg) in enumerate(s.l): o.rotation_euler=((-1 if i==0 else 1)*.92*q,0,0);rg.hide_render=q<.02
        fq=q if fire is None else fire
        for f in s.f: f.scale=(max(.001,fq),1,.80+.20*fq);[setattr(c,'hide_render',fq<.03) for c in f.children]
    def burn(s,T):
        for i,f in enumerate(s.f): f.children[0].scale.z=1+.35*sin(T*7+i*2.1)
    def look(s,x,z,big=1.): s.g.rotation_euler=(-z,0,x);s.p.scale=(s.p_[0]*big,s.p_[1],s.p_[2]*big) if hasattr(s,'p_') else s.p.scale;s.p_=getattr(s,'p_',tuple(s.p.scale))
def redsky(k=1.):
    """the sky when the eye is open"""
    S=Top();nosun();S.sun.hide_render=True;sky((.05,.006,.030),(.62,.085,.03),(.55,.13,.10),.55*k,None,cover=.50);w3.FOG[0]=((.50,.07,.04),.006);light((0,14,16),(0,-2,0),5200*k,5.,(1,.16,.05));return S
def rkey(x=0,y=0,e=1.): light((x-1.5,y-2.4,2.3),(x,y,1.5),90*e,.5,(1,.76,.50));light((x+1.8,y+1.4,2.8),(x,y,1.5),170*e,.5,(1,.12,.05))
# ------------------------------------------------------------------ 0 1 2 3
def town0():
    U=Under(people=9,seed=1);light((-1.5,1,4.5),(0,7,.6),260,1.,WARM);c=S3(((-1.6,-5,2.2),(0,20,5.)),((-.6,-2.4,2.6),(0,26,10.5)),23,f=0);M=Motes((0,3,3),(6,6,5),50)
    def u(k,t,T): U.walk(T);M(T);c(ease(k),T)
    return u
def boss0():
    C=Core(5,k=1.);b=boss((0,1.,0));light((0,-2.2,1.5),(0,1,1.5),80,.7,(1,.85,.6));c=S3(((.5,-3.2,.5),(0,1,1.6)),((.1,-1.5,.9),(0,1,1.62)),25,focus=at(b));M=Motes((0,1,2),(4,3,3.),60)
    def u(k,t,T): M(T);b.pose((.3,.5+.5*ease(k)),(.3,.5+.5*ease(k)),head=(-.05,0,0));c(ease(k),T)
    return u
def dad0():
    lastset();b=dad((0,0,0),0,True);light((-1.6,-2.4,2.3),(0,0,1.6),95,.5,(1,.74,.44));light((1.7,1.2,2.6),(0,0,1.6),80,.5,(1,.6,.3));c=S3(((.2,-2.1,1.5),(0,0,1.60)),((.03,-1.35,1.62),(0,0,1.68)),28,focus=at(b))
    def u(k,t,T): b.pose((.05,.10),(.75,.10),head=(.05,0,0));b.face('sad',0,b.idle(T),'open');b.look(0,0);c(back(k*1.6),T)
    return u
def photo():
    H=Home3();dimhome(.10);nosun();fr=mat('hf2',(.34,.19,.09),.6);e=emp((0,-.02,Z+1.55));box((0,.05,0),(1.55,.05,1.25),fr,e,.03);box((0,.01,0),(1.35,.03,1.05),mat('phb',(.55,.66,.74),.9),e,0);P_=[dad((-.28,0,0)),mama((.28,0,0)),hero((-.10,-.10,0)),luna((.16,-.10,0))]
    for p,s,x in zip(P_,(.50,.48,.34,.36),(-.30,.30,-.10,.17)): p.r.parent=e;p.r.scale=(s*1.05,s*.16,s*1.05);p.r.location=(x,-.06 if s<.4 else .0,-.50);p.pose((.1,.15),(.1,.15));p.face('joy',0,1,'happy')
    rb=mat('rbn',(.015,.015,.02),.5);box((.60,-.05,.46),(.60,.02,.09),rb,e,0,(0,.72,0));[(cyl((x,-.55,Z+.86),.05,.24,mat('cnd',(.9,.9,.85),.6),None,v=16),sph((x,-.55,Z+1.03),(.018,.018,.045),mat('flm',(1,.60,.15),.5,emit=10),None,seg=10),light((x,-.62,Z+1.1),(0,0,Z+1.6),7,.1,WARM,'POINT')) for x in(-.62,.62)];box((0,-.45,Z+.70),(2.2,.6,.08),fr,None,.02);light((-.8,-2.,Z+2.2),(0,0,Z+1.5),16,.5,WARM);c=S3(((.35,-2.3,Z+1.45),(0,0,Z+1.50)),((.05,-1.65,Z+1.52),(0,0,Z+1.54)),28,focus=(0,-.05,Z+1.5),f=1.4)
    def u(k,t,T): c(k,T)
    return u
def storm():
    """he walks away into the rain"""
    U=Under(hole=.02,shaft=False,roof=False);b=dad((0,1,0),pi,coat=(.16,.13,.10),pants=(.10,.09,.09));L=light((0,26,14),(0,2,1),0,2.,(.65,.78,1));F_=light((-3,-5,7),(0,3,0),0,2.,(.65,.78,1));m=mat('rn',(.62,.74,.95),.4,emit=.45);r=random.Random(4);R=[(box((0,0,0),(.008,.008,.42),m,None,0,(0,.10,0)),r.uniform(-3.2,3.2),r.uniform(-2.5,7),r.uniform(0,6)) for _ in range(170)];V=[[(.0,20,18),(-.9,20,14.5),(.5,20,12),(-.5,20,8.5),(.3,20,5),(-.2,20,1)],[(.5,20,12),(1.8,20,10),(2.2,20,7.5)]];bo=[tube(v,.07,mat('blt',(.75,.86,1),.3,emit=9)) for v in V];light((-1.2,-2.,3.),(0,1,1.2),70,.7,(.45,.60,1));c=S3(((.6,-3.2,1.0),(0,6,2.3)),((.25,-3.8,1.2),(0,6,2.5)),24,focus=(0,3,1.3),f=2.4)
    def u(k,t,T):
        y=.6+1.9*t;b.r.location.y=y;b.walk(T,1.1,.35);b.r.location.y=y;q=1. if .05<t<.13 or .20<t<.34 or (k>.62 and k<.70) else max(0,1-(t-.34)/.5) if t>.34 else 0;L.data.energy=14000*q+200;F_.data.energy=2600*q;[setattr(o,'hide_render',q<.6) for o in bo]
        for o,x,y_,z in R: o.location=(x-.10*((z-T*9)%6),y_,(z-T*9)%6)
        c(k,T)
    return u
def whyc():
    lastset();m=mama((0,0,0),.1);light((-1.6,-2.2,2.3),(0,0,1.5),80,.5,(1,.74,.44));light((1.6,-1.,1.6),(0,0,1.5),20,.5,COLD);c=S3(((.35,-1.9,1.5),(0,0,1.55)),((.15,-1.35,1.52),(0,0,1.57)),28,focus=at(m))
    def u(k,t,T): m.pose((.9,-.2),(.9,.25),head=(.03*sin(T*9),.05*sin(T*5),0));say(m,'M',T,'cry','open');m.tear(T,1.);c(k,T)
    return u
def _dad(d0,d1,mood,hx=.12,bg=True):
    lastset();b=dad((0,0,0),0,True);light((-1.6,-2.4,2.3),(0,0,1.6),95,.5,(1,.74,.44));light((1.7,1.2,2.6),(0,0,1.6),80,.5,(1,.6,.3));c=S3(((hx,-d0,1.55),(0,0,1.62)),((hx*.4,-d1,1.60),(0,0,1.68)),28,focus=at(b));return b,c
def notin():
    b,c=_dad(2.6,2.1,'sad',.5)
    def u(k,t,T): b.pose((.9,.35),(.75,.10),head=(.04,.10*sin(T*4),0));say(b,'B',T,'sad','open');b.look(.1,0);c(k,T)
    return u
def itout():
    b,c=_dad(1.55,1.15,'shock',-.1)
    def u(k,t,T): b.pose((.3,.2),(.75,.10),head=(.06,0,0));say(b,'B',T,'shock','open');b.look(0,.9*ease((k-.55)/.2));c(ease(k*1.3),T)
    return u
# ------------------------------------------------------------------ 4 5 6
def what_():
    lastset();h=hero((-.35,0,0),.1,coat=None);l=luna((.50,.1,0),-.1);light((-1.6,-2.4,2.3),(0,0,1.5),90,.5,(1,.74,.44));c=S3(((.2,-2.9,1.35),(.05,0,1.42)),((.05,-2.3,1.42),(.05,0,1.48)),28,focus=at(h))
    def u(k,t,T): h.pose((.5,.5),(.5,.5),head=(0,.18*ease(k*2),.0));l.pose((.1,.1),(.1,.1));h.face('shock',0,1,'open');l.face('sad',0,l.idle(T),'open');h.look(.3,.2);c(k,T)
    return u
def point_():
    S=Top();nosun();S.sun.hide_render=True;sky((.16,.34,.78),(1,.58,.26),(1,.84,.66),.75,None,cover=.50);w3.FOG[0]=((1,.66,.40),.003);sun((.75,.55,-.42),3.,(1,.66,.34),.05);E=Eye((1.6,74,19),8.5);b=dad((-.75,0,0),pi-.30);light((-1.9,-2.8,2.6),(-.5,0,1.4),110,.7,(1,.74,.44));c=S3(((-.35,-3.1,1.35),(0,10,2.9)),((.25,-3.3,1.45),(.8,20,4.9)),25,focus=(0,6,2.),f=2.6)
    def u(k,t,T): q=ease(k*2.4);b.pose((.3+1.35*q,.62*q),(.1,.1),head=(-.2*q,0,-.1));c(ease(k),T)
    return u
def sunclose():
    S=Top();nosun();S.sun.hide_render=True;sky((.16,.34,.78),(1,.58,.26),(1,.84,.66),.75,None,cover=.50);w3.FOG[0]=((1,.66,.40),.002);E=Eye((0,70,24),9.);w=tw(5,3,'sunclose')-.10;c=S3(((0,4,10),(0,70,22)),((0,26,16),(0,70,23.6)),27,f=0)
    def u(k,t,T):
        d=t-w;q=ease(d/.16) if d<.45 else 1-ease((d-.45)/.10) if d<.60 else ease((d-.60)/.14);q=max(0,q);E.open(q,0 if d<.6 else q);E.burn(T);E.look(.0,0,.55+.0*q);c(ease(min(1,t/max(.1,w))),T);shk(.10*(d>0)*sin(T*30))
    return u
def eye1():
    redsky();E=Eye((0,70,24),12.);E.open(1);h=hero((-.62,0,0),pi,coat=None);l=luna((.0,.1,0),pi);b=dad((.75,.1,0),pi);rkey(0,-.5,.7);c=S3(((.4,-3.6,1.1),(0,30,9.0)),((.1,-5.2,1.2),(0,30,10.)),24,focus=(0,10,3),f=3.)
    def u(k,t,T): E.burn(T);s=.42*sin(t*3.4);E.look(s,-.16,1.);[p.pose((.15,.2),(.15,.2),head=(-.25,0,0)) for p in(h,l,b)];c(ease(k),T);shk(.10*sin(T*27))
    return u
def eye2():
    redsky();E=Eye((0,70,24),12.);E.open(1);c=S3(((0,24,17),(0,70,24)),((0,42,21),(0,70,24)),27,f=0)
    def u(k,t,T): E.burn(T);q=ease((k-.35)/.2);E.look(.45*(1-2*q)*(k<.8)+0,-.20*(1-q),1.-.35*q);c(ease(k),T);shk(.08*sin(T*29))
    return u
def cooked3():
    redsky();h=hero((-.64,0,0),.1,coat=None);g=gregg((.0,.15,0));l=luna((.64,0,0),-.1);light((0,-2.6,2.0),(0,0,1.5),85,.6,(1,.52,.34));light((-1.5,1.5,2.8),(0,0,1.5),150,.5,(1,.12,.05));c=S3(((.2,-3.9,1.35),(0,0,1.45)),((0,-3.1,1.45),(0,0,1.5)),28,focus=at(h))
    def u(k,t,T):
        for i,p in enumerate((h,g,l)): a=.02*sin(T*31+i*2);p.pose((.1,.1),(.1,.1),lean=(a,0,0),head=(-.05,a,0));p.face('shock',0,1,'open',1.10);p.look(.5*sin(t*5)*(k<.5),.5)
        c(back(k*1.5),T)
    return u
# ------------------------------------------------------------------ 7 8
def feeds():
    redsky();E=Eye((3.2,70,23),10.);E.open(1);b=dad((-.45,0,0),.25);rkey(-.4,0,1.);c=S3(((-.2,-2.7,1.2),(.05,0,1.60)),((.0,-2.2,1.25),(.08,0,1.68)),27,focus=at(b),f=1.8)
    def u(k,t,T): E.burn(T);E.look(-.25,-.2);b.pose((1.2+.1*sin(T*5),.35),(.1,.1),head=(.05,.06*sin(T*3),0));b.face('sad',0,b.idle(T),'open');b.look(.3,0);c(k,T)
    return u
def bigger():
    redsky();E=Eye((0,70,20),8.);E.open(1);X=crowd(10,2.5,pi,1.1);rkey(0,1.5,1.2);c=S3(((.5,-3.6,1.5),(0,30,7.5)),((.1,-4.2,1.5),(0,30,9.)),25,focus=(0,10,3),f=3.)
    def u(k,t,T):
        s=1+.28*(ease(k*3-.2)+ease(k*3-1.1)+ease(k*3-2.));E.e.scale=(s,)*3;E.e.location.z=20+7*(s-1);E.burn(T);E.look(.1*sin(T*3),-.2);[p.pose((.3,2.2+.3*sin(T*13+i)),(.3,2.2+.3*sin(T*13+i+1)),z=.05*abs(sin(T*9+i))) for i,p in enumerate(X)];c(k,T);shk(.08*sin(T*27))
    return u
def guess():
    redsky();h=hero((0,0,0),0,coat=None);rkey(0,0,1.);c=S3(((.2,-1.9,1.5),(0,0,1.54)),((.05,-1.35,1.52),(0,0,1.57)),28,focus=at(h))
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(.03,.10*ease(k*2),0));h.face('neutral',0,.62,'open');h.look(0,0);c(k,T)
    return u
def panic():
    redsky();E=Eye((0,70,23),13.);E.open(1);X=[worker(i+2,((-2.,-.9,.3,1.3,2.3,-1.4,.9)[i],(1.4,.2,1.2,.4,1.5,3,3.3)[i],0),0) for i in range(7)];g=gregg((-.3,-1.2,0),0);rkey(0,-.5,1.3);c=S3(((.6,-5.0,1.0),(0,8,2.3)),((-.3,-4.4,1.1),(0,8,2.5)),24,focus=(0,0,1.5),f=3.)
    def u(k,t,T):
        E.burn(T);E.look(.3*sin(T*5),-.25)
        for i,p in enumerate(X+[g]): d=(-1)**i;run(p,T+i*.21,2.8,1.);p.r.location.x=p.x0.x+d*1.1*sin(T*3.2+i);p.r.rotation_euler[2]=d*.9*(1 if cos(T*3.2+i)>0 else -1);q=p.arm;[setattr(a,'rotation_euler',(-2.7+.3*sin(T*15+i),0,0)) for a in q];p.face('shock',.9+.1*sin(T*20+i),1,'open',1.1)
        c(k,T);shk(.16*sin(T*31))
    return u
# ------------------------------------------------------------------ 9 10 11 12
def build_():
    """two rusty plates close over the eye, seen from the street; he welds"""
    U=Under(roof=False,shaft=False,hole=.02);E=Eye((0,62,46),15.);E.open(1);st=mat('rustr',(.16,.13,.12),.7,.3);b=mat('rustb',(.10,.08,.075),.7,.3);P_=[]
    for d in(-1,1): e=emp((0,0,0));box((d*30,40,22),(60,150,1.),st,e,0);[box((d*30,y,21.2),(60,.9,.9),b,e,0) for y in range(-20,100,9)];box((d*.5,40,21.3),(1.,150,1.3),b,e,0);P_.append((e,d))
    light((0,40,24),(0,8,0),9000,4.,(1,.20,.07));dd=dad((-.30,0,0),pi-.25,coat=(.16,.13,.10),pants=(.1,.09,.09));light((-1.8,-2.6,2.4),(-.7,0,1.4),70,.5,WARM);c=S3(((.5,-3.2,.8),(0,20,9.)),((.2,-3.9,.7),(0,20,10.)),21,focus=(0,10,6),f=3.)
    def u(k,t,T):
        E.burn(T);E.look(.2*sin(T*2),-.55);q=ease(k*1.15)
        for e,d in P_: e.location.x=d*15*(1-q)
        dd.pose((2.5+.3*sin(T*8),.1),(2.5-.3*sin(T*8),.1),head=(-.35,0,0));c(k,T);shk(.10*sin(T*25))
    return u
def lampc():
    C=Core(6,k=1.1);M=Motes((0,4,2),(6,8,3.6),90);c=S3(((0,1.0,1.4),(0,14,3.2)),((0,5.5,2.6),(0,16,3.4)),25,f=0)
    def u(k,t,T): M(T);C.core.scale=(2.3*(1+.03*sin(T*6)),)*3 if 0 else C.core.scale;c(ease(k),T)
    return u
def hates():
    redsky();E=Eye((0,70,24),12.);E.open(1);J=[jar((-.55+.55*i,0,1.0),None,1.5,lt=14) for i in range(3)];R=[ray((-.55+.55*i,.1,1.5),(-.5+.5*i,9,6.),.08,.75,(1,.62,.2),.12,16) for i in range(3)];light((-1.5,-2.5,2.4),(0,0,1.3),40,.5,WARM);c=S3(((.5,-2.9,1.2),(0,10,4.0)),((.2,-3.2,1.2),(0,10,4.2)),25,focus=(0,4,1.6),f=3.)
    def u(k,t,T): q=ease(k*2);E.open(1-.55*q+.05*sin(T*17)*q,1);E.burn(T);E.look(.35*q*sin(T*6),-.25);[j[0].__setattr__('location',(j[0].location.x,0,1.0+.04*sin(T*3+i))) for i,j in enumerate(J)];c(k,T);shk(.07*sin(T*29))
    return u
def tubedad(glass=True):
    C=Core(4,empty=(1,0),k=.7);x,y=0,1.6;fm=mat('rusti',(.17,.11,.08),.5,.6);em=mat('tring',(1,.62,.16),.4,emit=2.);cyl((x,y,.10),.90,.20,fm,None,v=32,bev=.03);tor((x,y,.22),.76,.04,em);cyl((x,y,1.70),.82,2.9,mat('tgl',(1,.80,.45),.08,alpha=.045),None,v=34).visible_shadow=False;cyl((x,y,3.25),.90,.34,fm,None,v=32,bev=.03);tor((x,y,3.06),.76,.04,em);return C,dad((x,y,.20),0,coat=(.20,.16,.12),pants=(.12,.11,.11))
def first1():
    C,b=tubedad();face_l(0,1.6,1.);light((0,1.3,3.),(0,1.6,1.2),45,.3,SUNC,'POINT');ray((0,1.6,3.05),(0,1.6,.2),.55,.75,(1,.62,.2),.012);M=Motes((0,1.2,1.9),(1.4,.8,2.),60);c=S3(((.7,-2.7,1.0),(0,1.5,1.65)),((.25,-1.8,1.3),(0,1.5,1.70)),27,focus=at(b))
    def u(k,t,T): M(T*1.5);b.pose((.2+1.0*ease(k*2),.1),(.2+1.0*ease(k*2),.1),head=(-.05,0,0));b.face('sad',0,b.idle(T),'open');b.tear(T,.8);b.look(0,-.2);c(k,T)
    return u
def first2():
    """his memories fly away: the family in a jar"""
    C=Core(4);g=mat('jgl2',(.80,.92,1),.05,alpha=.10);E=[]
    for n,(x,s) in enumerate(((0,1.),(-.95,.62),(.95,.62))):
        e=emp((x,.5*(n>0),.95));e.scale=(s,)*3;cyl((0,0,.45),.42,.86,g,e,v=36,bev=.06);cyl((0,0,.95),.34,.12,mat('rustlid',(.50,.30,.14),.4,.8),e,v=30,bev=.02);tor((0,0,.89),.36,.02,GOLD(),e);P_=[dad((-.14,0,.05),.3),mama((.14,0,.05),-.3)] if n==0 else [hero((0,0,.05))] if n==1 else [luna((0,0,.05))]
        for p in P_: p.r.scale=(.33,)*3;p.r.parent=e;p.pose((.9,.1),(.9,.1));p.face('joy',.2,1,'happy')
        L=light((0,0,0),(0,0,-1),9,.1,SUNC,'POINT');L.parent=e;L.location=(0,-.1,.85);E.append((e,x))
    light((0,-1.9,1.9),(0,0,1.3),20,.5,SUNC);M=Motes((0,0,1.5),(2.6,.8,1.6),80,r=.006);c=S3(((-.25,-2.2,1.45),(0,0,1.45)),((0,-2.3,1.5),(0,0,1.62)),27,focus=lambda:(0,-.1,1.4),f=1.2)
    def u(k,t,T):
        M(T)
        for i,(e,x) in enumerate(E): q=ease((k-.12*i)/.8);e.location=(x*(1+.5*q),.5*(i>0)+1.0*q*q,.95+1.0*q*q);e.rotation_euler=(0,.25*q*(-1)**i,.3*q)
        c(k,T)
    return u
def maskh():
    C=Core(4,k=.8);b=dad((0,0,0),0);g=boss((0,300,0),0);g.mk.parent=None;g.mk.location=(0,-.62,.96);g.mk.rotation_euler=(-.15,0,0);g.mk.scale=(1.1,)*3;face_l(0,0,1.);light((0,-2.2,1.5),(0,-.6,1.2),22,.4,(1,.85,.6));c=S3(((.35,-2.4,1.5),(0,-.3,1.38)),((.1,-1.9,1.5),(0,-.3,1.40)),28,focus=(0,-.5,1.4),f=1.8)
    def u(k,t,T): g.mk.rotation_euler=(-.15,.06*sin(T*2),0);b.pose((1.15,-.15),(1.15,-.15),head=(.20,0,0));b.face('sad',0,b.idle(T),'open');b.look(0,-.9);c(k,T)
    return u
def forgot():
    C=Core(4,k=.8);b=dad((0,0,0),0);face_l(0,0,1.);c=S3(((.1,-1.75,1.58),(0,0,1.64)),((.03,-1.3,1.62),(0,0,1.68)),28,focus=at(b))
    def u(k,t,T): q=ease((k-.15)/.3)*(1-ease((k-.62)/.2));b.pose((1.9*q,-.35*q),(1.9*q,-.35*q),head=(.03,0,0));b.face('joy' if .25<k<.60 else 'sad',0,1,'open');b.tear(T,.9 if k>.6 else 0);b.look(0,0);c(k,T)
    return u
def looks():
    redsky(.8);h=hero((-.72,-.9,0),pi-.35,coat=None);b=dad((.15,.9,0),-.15);light((-1.5,-1.6,2.3),(0,.9,1.6),110,.5,(1,.72,.46));light((1.,-3.,2.4),(-.6,-.9,1.4),40,.5,(1,.74,.5));c=S3(((.25,-3.1,1.62),(.05,.9,1.55)),((.2,-2.5,1.62),(.06,.9,1.58)),28,focus=at(b),f=1.6)
    def u(k,t,T): h.pose((.2+.9*ease(k*1.5),.1),(.1,.1),head=(-.08,0,0));b.pose((.1,.1),(.1,.1),head=(.08,0,0));b.face('neutral',0,b.idle(T),'open');b.look(-.6,-.3);c(k,T)
    return u
def noname():
    redsky(.8);h=hero((0,0,0),.1,coat=None);light((-1.5,-2.4,2.2),(0,0,1.5),75,.5,(1,.74,.5));light((1.8,1.4,2.8),(0,0,1.5),150,.5,(1,.12,.05));c=S3(((.15,-1.7,1.5),(0,0,1.54)),((.05,-1.25,1.52),(0,0,1.57)),28,focus=at(h))
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(.02+.10*k,0,0));h.face('cry',0,h.idle(T),'open');h.tear(T,1.);h.look(.2,.3-.9*k);c(k,T)
    return u
# ------------------------------------------------------------------ 13 14 15
def hole_():
    """from the dark street: the hole in the roof and behind it the eye"""
    U=Under(roof=True,shaft=False,hole=.02);X=crowd(5,5.5,pi);bpy.data.objects
    G=mat('holr',(.95,.16,.05),.5,emit=1.);cyl((0,30,21.55),7.2,.25,G,None,v=48);tor((0,30,21.4),7.3,.45,mat('rustb',(.10,.08,.075),.7,.3));E=Eye((0,30,23.5),6.2,False);E.e.rotation_euler=(.95,0,0);E.open(1);light((0,30,19),(0,20,0),9000,3.,(1,.18,.06),'SPOT',1.1);light((-1,-1,4),(0,5,1),130,1.,WARM);c=S3(((-1.2,-3.6,1.2),(0,24,10.)),((-.5,-1.8,1.4),(0,28,13.5)),22,f=0)
    def u(k,t,T): E.look(.35*sin(T*3),0);[p.pose((.15,.2),(.15,.2),head=(-.3,0,0)) for p in X];c(ease(k),T)
    return u
def comes():
    redsky();E=Eye((0,46,40),13.);E.open(1);X=crowd(9,2.,pi,1.15);rkey(0,1,1.);L=light((0,20,14),(0,0,0),3000,3.,(1,.14,.05));c=S3(((.6,-5.4,1.0),(0,30,11)),((.2,-6.2,.8),(0,30,9.)),22,focus=(0,10,3),f=3.)
    def u(k,t,T):
        q=ease(k*1.15);E.e.location=(0,46-6*q,40-23*q);E.burn(T);E.look(.0,-.1-.25*q,1.-.3*q);L.data.energy=2500+6000*q;[p.pose((.2,.3),(.2,.3),.25*q,-.1,head=(-.35+.15*q,0,0),lean=(-.12*q,0,0)) for p in X];c(k,T);shk(.18*q*sin(T*29))
    return u
def finnup():
    redsky();X=crowd(6,1.6,0,1.2);f=finn((0,0,0));rkey(0,0,1.2);light((0,-3.4,2),(0,1,1.3),60,.8,(1,.6,.4));c=S3(((.9,-4.0,1.1),(0,0,1.15)),((.35,-3.0,1.2),(0,0,1.38)),27,focus=at(f))
    def u(k,t,T):
        q=ease((k-.08)/.42);f.sit((.9*(1-q)+.1,0),(.9*(1-q)+.1,0),(.25*(1-q),0,0)) if q<.5 else f.pose((.2,.15),(.2,.15),lean=(.3*(1-q)*2,0,0),head=(.05,0,0));f.r.location.z=-.28*(1-min(1,q*2)) ;f.face('neutral',0,1,'open')
        for i,p in enumerate(X): a=.02*sin(T*29+i*2);p.pose((1.,-.35),(1.,-.35),lean=(a,0,0),head=(.12,a,0));p.face('shock',0,1,'open');p.look(0,.6)
        c(k,T)
    return u
def _finn(d0,d1,hx=.15):
    redsky();f=finn((0,0,0));rkey(0,0,1.2);c=S3(((hx,-d0,1.48),(0,0,1.54)),((hx*.3,-d1,1.52),(0,0,1.58)),28,focus=at(f));return f,c
def finnf():
    f,c=_finn(2.0,1.45)
    def u(k,t,T): f.pose((.15,.1),(.15,.1),head=(.10*(1-ease(k*2)),0,0));f.face('angry',0,f.idle(T),'open');f.look(.5*sin(t*3)*(k<.5),0);c(k,T)
    return u
def finnsm():
    f,c=_finn(1.5,1.15,0)
    def u(k,t,T): q=ease(k*3);f.pose((.3,.3+1.6*q),(.3,.3+1.6*q),head=(-.06,.05*sin(T*12),0),z=.05*q);say(f,'F',T,'joy','open');c(back(k*2.2),T);shk(.10*sin(T*33)*(k<.5))
    return u
# ------------------------------------------------------------------ 16 17 18
def bro_():
    redsky();h=hero((-.42,0,0),.15,coat=None);g=gregg((.42,.05,0),-.15);rkey(0,0,1.1);c=S3(((0,-2.7,1.45),(0,0,1.5)),((0,-2.2,1.48),(0,0,1.52)),28,focus=at(h))
    def u(k,t,T): q=ease(k*3);[(p.pose((.1,.1),(.1,.1),head=(0,0,0)),p.face('neutral',0,1 if not .55<k<.68 else .05,'open',1.05),p.look(0,0)) for p in(h,g)];h.h.rotation_euler=(0,.18*q,0);g.h.rotation_euler=(0,-.18*q,0);c(back(k*2),T)
    return u
def forced(p,T,i=0):
    """a smile that is only in the mouth"""
    a=.022*sin(T*37+i*2);p.pose((.1,.1),(.1,.1),lean=(a,0,0),head=(.02,a,0));p.face('joy',.36+.10*sin(T*23+i),1,'open',1.12);p.tear(T+i,.35);p.look(.15*sin(T*9+i),.15);[setattr(p.brow[j],'rotation_euler',(0,.42*(-1,1)[j],0)) for j in(0,1)]
def _try(mk,mk2=None):
    redsky();P_=[mk((-.42,0,0),.1),mk2((.45,.05,0),-.1)] if mk2 else [mk((0,0,0),0)];light((0,-2.4,1.9),(0,0,1.5),80,.5,(1,.60,.42));light((1.8,1.4,2.8),(0,0,1.5),150,.5,(1,.12,.05));d=2.4 if mk2 else 1.6;c=S3(((.15,-d,1.48),(0,0,1.52)),((.02,-d+.45,1.50),(0,0,1.54)),28,focus=at(P_[0]))
    def u(k,t,T): [forced(p,T,i) for i,p in enumerate(P_)];c(k,T)
    return u
def try1(): return _try(lambda l,r:hero(l,r,coat=None),luna)
def try2(): return _try(gregg)
def pupil():
    redsky();E=Eye((0,30,9),8.);E.open(1);X=crowd(5,1.,pi,.95);rkey(0,.5,1.);c=S3(((.3,-3.6,1.7),(0,20,5.6)),((.1,-2.8,1.9),(0,20,6.)),25,focus=(0,9,3),f=3.)
    def u(k,t,T): E.burn(T);q=1. if not .42<k<.50 else .15;E.open(q,1);E.look(.30*(-1 if k<.46 else 1)*ease(abs(k-.46)*6),-.22,.8);[p.pose((.1,.1),(.1,.1),head=(-.15,0,0),lean=(.02*sin(T*31+i),0,0)) for i,p in enumerate(X)];c(k,T);shk(.06*sin(T*29))
    return u
def nobody():
    redsky();P_=[hero((-.95,0,0),.1,coat=None),luna((-.30,.15,0)),finn((.40,.1,0)),mama((1.05,0,0),-.1)];X=crowd(5,1.4,0,1.15);rkey(0,0,1.3);light((0,-3.4,1.8),(0,0,1.4),60,.7,(1,.6,.42));c=S3(((-1.1,-3.2,1.4),(-.5,0,1.45)),((1.0,-3.2,1.4),(.45,0,1.45)),27,focus=(0,0,1.5),f=2.2)
    def u(k,t,T): [forced(p,T,i) for i,p in enumerate(P_+X)] if k<.6 else [(p.pose((.1,.1),(.1,.1),head=(.14,0,0)),p.face('sad',0,1,'open'),p.look(0,-.5)) for p in P_+X];c(ease(k),T)
    return u
def gregw():
    redsky();E=Eye((0,34,11.5),9.5);E.open(1);g=gregg((0,0,0),pi);light((-1.4,-3,2.8),(0,1,1.3),90,.6,(1,.74,.5));c=S3(((.5,-3.0,.7),(0,18,5.0)),((.2,-3.8,.6),(0,18,5.6)),23,focus=(0,6,2),f=3.)
    def u(k,t,T): y=-.6+1.1*t;g.r.location.y=y;g.walk(T,1.0,.4);g.r.location.y=y;E.burn(T);E.look(0,-.35-.08*k,.7);c(k,T);shk(.07*sin(T*8))
    return u
def drops():
    redsky();g=gregg((0,0,0));rkey(0,0,1.2);b=emp((0,-.10,-.66),g.arm[1],(-1.9,0,0));W=mat('edb',(.86,.94,1),.25,emit=.15);cyl((0,0,0),.085,.24,W,b,v=24,bev=.02);cyl((0,0,.17),.035,.10,mat('edc',(.10,.42,.85),.4),b,v=18,r2=.015);cyl((0,0,0),.088,.09,mat('edc'),b,v=24);c=S3(((-.15,-2.5,1.4),(.16,0,1.55)),((-.05,-1.9,1.45),(.16,0,1.58)),28,focus=at(g))
    def u(k,t,T): g.pose((.3,.2),(1.9,.12+.08*sin(T*14)),head=(-.05,.12*sin(T*7),0));say(g,'G',T,'joy','open');c(back(k*2),T)
    return u
# ------------------------------------------------------------------ 19 20
def lol(p,T,i=0,a=1.): b=abs(sin(T*9+i*1.3));p.pose((.55,-.15+.1*b),(.55,-.15+.1*b),lean=(-.10+.16*b*a,0,0),head=(-.12+.10*b,.05*sin(T*4+i),0),z=.05*b);p.face('joy',.35+.55*b,1,'happy')
def lone():
    redsky();r=rosa3((0,-.1,0),0);X=crowd(5,1.2,0,1.);rkey(0,0,1.3);c=S3(((.2,-2.6,1.2),(0,0,1.35)),((.05,-1.8,1.3),(0,0,1.42)),28,focus=at(r))
    def u(k,t,T): lol(r,T);[(p.pose((.1,.1),(.1,.1),head=(.1,0,.3 if p.x0.x<0 else -.3)),p.face('shock',0,1,'open'),p.look(.9 if p.x0.x<0 else -.9,-.5)) for p in X];c(k,T)
    return u
def lten():
    redsky(.85);P_=[one_(1,(-.75,0,0),.1),luna((0,.1,0)),hero((.75,0,0),-.1,coat=None)];X=crowd(5,1.1,0,1.);rkey(0,0,1.3);light((0,-3.2,2),(0,0,1.4),60,.6,(1,.74,.5));c=S3(((-.4,-3.2,1.3),(0,0,1.42)),((.1,-2.5,1.4),(0,0,1.46)),27,focus=at(P_[1]),f=2.)
    def u(k,t,T): [lol(p,T,i) for i,p in enumerate(P_+X)];c(k,T)
    return u
def lall():
    redsky(.9);X=crowd(20,.5,0,1.1);g=gregg((0,-.5,0));light((-2,-4,3.5),(0,1,1.3),330,1.2,(1,.76,.50));c=S3(((0,-3.2,1.5),(0,0,1.5)),((.3,-5.4,2.8),(0,1.5,1.3)),25,focus=at(g),f=3.)
    def u(k,t,T): [lol(p,T,i) for i,p in enumerate(X+[g])];c(ease(k),T)
    return u
def shrink():
    redsky();E=Eye((0,46,16),13.);E.open(1);X=crowd(8,1.5,pi,1.1);light((-2,-3.4,3),(0,1,1.3),190,.8,(1,.76,.50));c=S3(((.4,-4.0,1.5),(0,30,8.)),((.1,-3.2,1.6),(0,30,8.)),24,focus=(0,10,3),f=3.)
    def u(k,t,T): q=ease(k*1.3);s=1-.58*q+.02*sin(T*24);E.e.scale=(s*(1+.05*sin(T*19)),s,s*(1-.05*sin(T*19)));E.e.location.z=16+2*q;E.burn(T);E.look(.3*sin(T*9),-.1,1.2);[lol(p,T,i) for i,p in enumerate(X)];c(k,T)
    return u
def notclose():
    redsky();E=Eye((0,46,17),6.);c=S3(((0,16,12),(0,46,17)),((0,27,14.5),(0,46,17)),28,f=0)
    def u(k,t,T): q=ease((k-.05)/.35);r=ease((k-.55)/.16);o=1-.80*q+.80*r+.04*sin(T*21)*(k<.55);E.open(o,1);E.burn(T);E.look(-.45*r,-.30*r,1.-.3*r);c(ease(k),T);shk(.05*sin(T*27))
    return u
def notl():
    redsky(.9);b=dad((0,0,0),0,False);X=crowd(10,1.0,0,1.25);light((-1.6,-2.6,2.4),(0,0,1.6),100,.5,(1,.72,.48));light((0,-1,5),(0,1.5,1.3),170,1.,(1,.7,.45));c=S3(((0,-4.2,1.5),(0,0,1.5)),((0,-2.1,1.58),(0,0,1.64)),27,focus=at(b),f=1.5)
    def u(k,t,T): [lol(p,T,i) for i,p in enumerate(X)];b.pose((.05,.06),(.05,.06),head=(.10,0,0));b.face('sad',0,b.idle(T),'open');b.look(0,-.4);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 21 22 23 24
def pocketd():
    redsky(.8);h=hero((-.9,-1.0,0),pi-.45,coat=None);b=dad((.1,0,0),0);j=jar((.33,-.30,.86),None,.72,lt=9);light((-1.4,-2.0,2.2),(0,0,1.4),75,.5,(1,.74,.48));c=S3(((-.15,-3.1,1.5),(.0,0,1.45)),((.12,-1.75,1.15),(.20,0,1.08)),28,focus=(.15,-.25,1.2),f=1.8)
    def u(k,t,T): j[2].data.energy=7+4*sin(T*6);h.pose((.1,.1),(.1,.1),head=(.06,0,0));b.pose((.05,.10),(.05,.22),head=(.08,0,0));b.face('sad',0,1,'open');c(ease(k*1.2),T)
    return u
def _jarhand(d0,d1,s=1.9,z=.92):
    redsky(.7);b=dad((0,.25,0),0);j=jar((0,-.55,z),None,s,lt=11);q=emp((0,-.158,.17),j[0],(-.05,0,.03));box((0,0,0),(.27,.012,.13),mat('vilt',(.90,.82,.62),.9),q,.0);word('CAPTAIN',(0,-.008,0),.060,mat('ktx',INK),q,ext=.001);ds=mat('dstj',(.42,.34,.24),1.,alpha=.28);r=random.Random(8);[sph((r.uniform(-.24,.24),-.55-.25*s/1.9-.01,z+.03+r.uniform(0,.45)*s/1.9),(.05*r.random()+.01,.006,.03*r.random()+.008),ds,None,seg=8) for _ in range(34)];light((-1.2,-2.2,2.),(0,-.5,1.2),34,.4,(1,.76,.5));c=S3(((.25,-d0,1.55),(0,-.4,z+.16)),((.03,-d1,1.42),(0,-.5,z+.06)),28,focus=(0,-.55-.15*s,z+.17*s),f=2.2);return b,j,c
def dusty():
    b,j,c=_jarhand(2.6,2.2,1.5,.66)
    def u(k,t,T): b.pose((1.15,-.20),(1.15,-.20),head=(.24,0,0));b.face('sad',0,b.idle(T),'open');b.look(0,-1);c(k,T)
    return u
def myname():
    b,j,c=_jarhand(2.1,1.75,1.7,.74)
    def u(k,t,T): b.pose((1.15,-.20),(1.15,-.20),head=(.24,0,0));b.face('sad',0,1,'open');b.look(0,-1);q=1+.05*sin(T*5);[setattr(o,'scale',(a*q,a*q,b_*q)) for o,(a,b_) in zip(j[1],((.095,.115),(.118,.138)))];c(ease(k),T)
    return u
def never1():
    redsky(.7);b=dad((0,0,0),0);j=jar((0,-.52,.70),None,1.25,lt=13);light((-1.5,-2.3,2.2),(0,0,1.6),60,.5,(1,.74,.48));c=S3(((-.2,-2.2,1.55),(0,0,1.54)),((-.05,-1.7,1.58),(0,0,1.57)),28,focus=at(b),f=1.6)
    def u(k,t,T): b.pose((.85,-.24),(.85,-.24),head=(.16*(1-.6*ease(k*1.4)),.04*sin(T*2),0));say(b,'B',T,'cry','open');b.tear(T,.9);b.look(0,-.9+1.*ease((k-.3)*2));c(k,T)
    return u
def born():
    M=memhome();b=dad((-.34,.1,Z),.28,coat=(.42,.20,.10),pants=(.13,.16,.28));m=mama((.48,.1,Z),-.35);[setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('cak','ici','cnd','flm','sbde')]
    a=hero((0,0,0),0,coat=None);a.r.scale=(.40,)*3;a.r.location=(.06,-.50,Z+.68);a.r.rotation_euler=(-.18,.28,0);bl=mat('vilb',(.80,.86,.95),.95);sph((0,-.02,.55),(.47,.40,.72),bl,a.r,seg=28);c=S3(((.35,-2.7,1.75),(.05,0,1.52)),((.08,-1.9,1.70),(.05,0,1.50)),28,focus=(.05,-.3,1.5),f=1.8)
    def u(k,t,T):
        M(T);b.pose((1.05,-.30),(1.05,-.30),head=(.18,.05*sin(T*2),-.15));m.pose((.9,-.1),(1.2,-.35),head=(.16,0,.15));b.face('joy',0,1,'happy' if k>.5 else 'open');m.face('joy',0,1,'shut');b.look(.4,-1);a.h.rotation_euler=(0,.08*sin(T*3),0);a.face('joy',.2*abs(sin(T*5)),1,'open',1.08);a.look(-.4,.5);c(k,T)
    return u
def captd():
    redsky(.7);b=dad((0,0,0),0);light((0,-1.2,1.0),(0,0,1.6),13,.3,SUNC);light((-1.5,-2.3,2.2),(0,0,1.6),50,.5,(1,.74,.48));M=Motes((0,-.5,1.5),(1.8,.8,1.6),80);c=S3(((.1,-1.5,1.6),(0,0,1.66)),((.03,-1.15,1.64),(0,0,1.69)),28,focus=at(b))
    def u(k,t,T): M(T*1.5);b.pose((.4,0),(.4,0),head=(0,0,0));say(b,'B',T,'cry','open');b.tear(T,1.);b.look(-.1,-.15);c(k,T)
    return u
# ------------------------------------------------------------------ 25
def smiled():
    redsky(.8);b=dad((.42,.05,0),-pi*.44);h=hero((-.36,-.05,0),pi*.56,coat=None);light((-1.6,-2.4,2.3),(0,0,1.5),100,.5,SUNC);light((.05,-.6,1.),(0,0,1.5),16,.3,SUNC,'POINT');M=Motes((0,-.2,1.5),(2.4,1.2,2.),100);c=S3(((-.5,-3.0,1.4),(.05,0,1.5)),((-.1,-2.2,1.5),(.05,0,1.56)),28,focus=(0,-.1,1.6),f=1.8)
    def u(k,t,T): M(T*1.5);h.pose((1.35,.05),(1.35,.05),head=(-.06,.10,-1.2));b.pose((1.30,.0),(1.30,.0),head=(.10,-.14,1.0));h.face('joy',0,1,'shut');b.face('joy',0,1,'shut' if k<.5 else 'open');h.tear(T,.9);b.tear(T,.9);c(k,T)
    return u
def real_():
    redsky(.8);b=dad((0,0,0),0);light((0,-1.4,1.2),(0,0,1.6),24,.3,SUNC);light((-1.5,-2.3,2.2),(0,0,1.6),60,.5,(1,.74,.48));R=[ray((0,.5,1.4),(3.2*sin(a),1.3,1.4+3.2*cos(a)),.06,.60,(1,.66,.24),.20,16) for a in [2*pi*i/9 for i in range(9)]];c=S3(((0,-1.45,1.6),(0,0,1.68)),((0,-1.2,1.62),(0,0,1.70)),28,focus=at(b))
    def u(k,t,T): b.pose((.4,.6),(.4,.6),head=(-.03,0,0));b.face('joy',.5,1,'open');b.tear(T,.9);c(k,T)
    return u
def beam():
    """the light of the jar goes up and hits the eye"""
    redsky();E=Eye((0,46,17),8.);E.open(1);b=dad((-.68,0,0),pi);h=hero((.74,-.1,0),pi,coat=None);j=jar((.06,.45,1.5),None,1.3,lt=40);w=tw(25,9,'beam');a,b_=Vector((.06,.5,1.75)),Vector((0,37.5,16));R=[cyl((a+b_)/2,q1,(b_-a).length,mat('bm%d'%i,c_,.5,emit=e_,alpha=al),None,(b_-a).to_track_quat('Z','Y').to_euler(),24,q2) for i,(q1,q2,c_,e_,al) in enumerate(((.10,3.4,(1,.66,.24),1.6,.30),(.05,1.5,(1,.92,.66),3.,.75)))];[setattr(o,'visible_shadow',False) for o in R];L=light((0,30,14),(0,0,1),0,2.,(1,.80,.45));light((-2.,-3,2.6),(0,0,1.4),110,.6,(1,.76,.5));c=S3(((.5,-3.4,1.0),(0,26,7.6)),((.1,-4.4,1.1),(0,26,8.2)),24,focus=(0,8,3),f=3.)
    def u(k,t,T): d=t-w+.25;[setattr(o,'hide_render',d<0) for o in R];q=ease((d-.1)/.25);E.burn(T);E.open(1-.55*q+.07*q*sin(T*23),1);E.look(.2*q*sin(T*15),-.3,1-.5*q);L.data.energy=5000*q;b.pose((2.2,.05),(2.2,.05),head=(-.2,0,0));h.pose((2.0,.1),(.3,.4),head=(-.2,0,0));c(k,T);shk(.22*q*sin(T*33))
    return u
def closed():
    """it closes, bursts, and behind it there is the true sun"""
    S=Top();nosun();S.sun.hide_render=True;sky((.16,.36,.80),(1,.62,.30),(1,.86,.68),.80,None,cover=.50);w3.FOG[0]=((1,.66,.40),.003);E=Eye((0,46,17),8.);sph((0,90,31),(8,1,8),mat('rsun',(1,.84,.36),.4,emit=1.6),None,seg=44);sun((.2,.62,-.42),3.4,(1,.72,.40),.05);f=shards((0,40,17),110,seed=6,sp=15.,col=(1,.62,.14),e=1.2,sz=.9);X=crowd(9,1.5,pi,1.1);light((-2.,-3.6,2.8),(0,1,1.3),190,1.,(1,.80,.52));w=.62;c=S3(((.4,-4.2,1.2),(0,30,9.2)),((.1,-4.9,1.3),(0,30,9.4)),24,focus=(0,10,3),f=3.)
    def u(k,t,T):
        q=ease(t/.30);E.open(.45*(1-q),1-q);s=1-.25*ease((t-.3)/.3)+.05*sin(T*40)*(t>.3);E.e.scale=(s,)*3
        if t>w: 
            for o in E.e.children_recursive: o.hide_render=True
        f(t-w);cheers(X,T,a=1. if t>w+.1 else .2);c(k,T);shk(.3*max(0,1-abs(t-w)/.3)*sin(T*33))
    return u
# ------------------------------------------------------------------ 26
def roofoff():
    """the plates slide apart, light falls on the dark street"""
    U=Under(roof=False,shaft=False,hole=.02,people=0);X=crowd(7,4.,pi,1.2);box((0,70,70),(400,1,300),mat('skyo',(.34,.66,1),1.,emit=1.1),None,0);sph((4,66,50),(8,1,8),mat('rsun',(1,.84,.36),.4,emit=1.6),None,seg=44);[m.__setitem__('fog',1) for m in(mat('skyo'),mat('rsun'))];st=mat('rustr',(.16,.13,.12),.7,.3);b=mat('rustb',(.10,.08,.075),.7,.3);P_=[]
    for d in(-1,1): e=emp((0,0,0));box((d*35,40,22),(70,150,1.),st,e,0);[box((d*35,y,21.2),(70,.9,.9),b,e,0) for y in range(-20,100,9)];box((d*.5,40,21.3),(1.,150,1.3),b,e,0);P_.append((e,d))
    Y_=light((0,26,21),(0,6,0),0,4.,(1,.80,.50));Y2=light((1,-5,15),(0,4,1),0,3.,(1,.84,.58));R=[ray((x*1.2,34,24),(x*2.2,4+2*i,0),.5,2.6,(1,.74,.36),.12,20) for i,x in enumerate((-2.2,0,2.2))];c=S3(((-.9,-4.6,1.0),(0,20,7.4)),((-.3,-3.4,1.2),(0,20,8.6)),21,f=0)
    def u(k,t,T):
        q=ease((k-.10)/.75)
        for e,d in P_: e.location.x=d*17*q
        Y_.data.energy=42000*q;Y2.data.energy=15000*q;[setattr(o,'hide_render',q<.25) for o in R];[p.pose((.2,.3+1.9*ease(q*2-1+.1*i)),(.2,.3+1.9*ease(q*2-1+.1*i)),head=(-.3,0,0)) for i,p in enumerate(X)];c(k,T);shk(.08*(1-k)*sin(T*25))
    return u
def daystreet(bunt=True):
    w3.FOG[0]=((1,.74,.46),.0035);s=Street('day',cars=False,park=False,bunt=bunt);nosun();sky((.14,.36,.84),(1,.66,.36),(1,.88,.70),.62,None,cover=.50);sun((.75,.55,-.42),2.5,(1,.74,.42),.05);sph((5.5,110,40),(8,1,8),mat('rsun',(1,.84,.36),.4,emit=1.6),None,seg=44);return s
def street1():
    daystreet();X=crowd(13,1.5,0,1.15);C_=[(box((0,0,0),(.05,.05,.015),mat('cf%d'%(i%4),((1,.75,.2),(.9,.2,.2),(.3,.6,1),(.95,.95,.9))[i%4],.6,emit=.3),None,0),random.Random(i)) for i in range(90)];C_=[(o,r.uniform(-2.8,2.8),r.uniform(-2,3),r.uniform(0,5),r.uniform(.6,1.2)) for o,r in C_];c=S3(((.9,-4.8,1.3),(0,3,2.0)),((-.4,-5.6,2.3),(0,6,2.4)),23,focus=(0,1.5,1.4),f=3.)
    def u(k,t,T):
        for o,x,y,z,v in C_: o.location=(x+.2*sin(T*2+z),y,(z-T*v)%5);o.rotation_euler=(T*3+x,T*4+y,0)
        cheers(X,T);c(ease(k),T)
    return u
def face1():
    daystreet();h=hero((0,0,0),.1);light((-1.6,-2.2,2.6),(0,0,1.5),42,.5,(1,.82,.55));M=Motes((0,-.3,1.6),(2.2,1.,2.),50);c=S3(((.2,-1.9,1.45),(0,0,1.52)),((.05,-1.4,1.5),(0,0,1.56)),28,focus=at(h))
    def u(k,t,T): M(T);h.pose((.2,.3),(.2,.3),head=(-.20,.05*sin(T*2),0));h.face('joy',0,1,'shut');h.tear(T,.5);c(k,T)
    return u
# ------------------------------------------------------------------ 27 28 29
def gregaura():
    daystreet();g=gregg((0,0,0));shine(g,.35);glasses_(g);e=aura(g,'+9999 AURA',2.12,.30);w=tw(27,5,'gregaura');X=crowd(5,2.2,0,1.3);c=S3(((-.3,-3.9,1.0),(0,0,1.5)),((-.05,-3.3,1.05),(0,0,1.55)),26,focus=at(g))
    def u(k,t,T): e.scale=(max(.001,back((t-w+.1)/.3)),)*3;g.pose((.5,1.2+.1*sin(T*7)),(.5,1.2-.1*sin(T*7)),head=(-.08,.12*sin(T*7),0),z=.04*abs(sin(T*7)));g.face('joy',0,1,'open');[(p.pose((.1,.1),(1.9,.3) if i%2 else (.1,.1)),p.face('joy',0,1,'happy')) for i,p in enumerate(X)];c(k,T)
    return u
def sign_(a,b,l=28):
    daystreet();f=finn((.72,0,0),-.2);w=mat('sbde',(.38,.22,.11),.7);y=mat('vily',(1,.74,.16),.8);e=emp((-.45,-.10,0),None,(0,0,.08));cyl((0,.03,.75),.045,1.5,w,e,v=12);box((0,0,1.55),(1.15,.06,.92),mat('vilw',(.95,.91,.80),.8),e,.02);[box(p,s,w,e,.01) for p,s in(((0,0,2.03),(1.25,.09,.07)),((0,0,1.07),(1.25,.09,.07)),((-.60,0,1.55),(.07,.09,1.0)),((.60,0,1.55),(.07,.09,1.0)))];k_=mat('ktx',INK);word('PLEASE',(0,-.04,1.82),.20,k_,e);word('SMILE',(0,-.04,1.60),.27,mat('tred',(.75,.05,.03),.7),e);cyl((0,-.04,1.29),.155,.02,y,e,(pi/2,0,0),32);[disc(.018,.030,k_,e,(.05*d,-.058,1.325)) for d in(-1,1)];tube([(-.08,-.056,1.27),(-.04,-.056,1.225),(0,-.056,1.212),(.04,-.056,1.225),(.08,-.056,1.27)],.010,k_,e);light((-1.6,-2.6,2.6),(0,0,1.5),60,.5,(1,.84,.60));c=S3(a,b,l,focus=(-.2,-.1,1.55),f=1.8);return f,c
def sign1():
    f,c=sign_(((.9,-3.4,1.3),(.15,0,1.42)),((.4,-2.9,1.4),(.12,0,1.48)))
    def u(k,t,T): f.pose((.2,.15),(1.3+.12*sin(T*10)*(k<.6),.1),head=(0,0,.25));f.face('happy',0,f.idle(T),'open');f.look(-.8,0);c(k,T)
    return u
def sign2():
    f,c=sign_(((.2,-2.9,1.45),(.10,0,1.50)),((.15,-2.6,1.48),(.10,0,1.52)))
    def u(k,t,T): f.pose((.2,.15),(.3,.2),head=(-.04,.08*sin(T*5),0));f.face('joy',0,1,'happy');c(back(k*2),T)
    return u
def walk1():
    daystreet();P_=[dad((-.38,0,0),0,coat=(.42,.20,.10),pants=(.13,.16,.28)),mama((.42,0,0)),hero((-1.15,-.1,0)),luna((1.2,-.1,0))];g=gregg((-.2,2.2,0));f=finn((1.5,2.6,0));light((-2,-3.6,2.8),(0,0,1.4),110,.8,(1,.84,.60));c=S3(((.5,-4.4,1.2),(0,0,1.42)),((.1,-4.0,1.2),(0,0,1.46)),26,focus=at(P_[0]),f=2.2)
    def u(k,t,T):
        for i,p in enumerate(P_+[g,f]): y=p.x0.y+1.0-.5*t;p.r.location.y=y;p.walk(T+i*.13,1.0,.35);p.r.location.y=y;p.face('joy',.3*abs(sin(T*5+i)) if i in(2,3) else 0,p.idle(T),'open' if i%2==0 else 'happy');p.look((.8,-.8,.8,-.8,0,0)[i],0)
        c(k,T)
    return u
def ever():
    """camera goes up over the town into the free sky"""
    daystreet();P_=[dad((-.38,0,0),pi,coat=(.42,.20,.10),pants=(.13,.16,.28)),mama((.42,0,0),pi),hero((-1.05,-.1,0),pi),luna((1.1,-.1,0),pi)];light((-2,-3.6,2.8),(0,0,1.4),110,.8,(1,.84,.60));c=S3(((0,-3.8,1.6),(0,12,2.6)),((0,-6.8,4.6),(0,30,12.6)),23,f=0)
    def u(k,t,T): [p.pose((.25,.5),(.25,.5),head=(-.12,0,0)) for p in P_];c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
