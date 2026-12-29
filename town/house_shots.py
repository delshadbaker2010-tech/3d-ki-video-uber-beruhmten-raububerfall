"""shots of "house": the houses have legs and faces"""
from town import *
import town
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,living
KEEP=('station','m_tung','schoolback','gphouse','bakery','school')
SH=[(0,0,'open_'),(1,0,'bakery'),(1,3,'school'),(1,6,'nocry'),(2,0,'greghouse'),(3,0,'shower'),(4,0,'camera'),(4,7,'station'),(5,0,'awake'),(5,5,'cocoa'),(6,0,'window'),(7,0,'m_tung'),(8,0,'m_worse'),(9,0,'standup'),(9,6,'legs'),(10,0,'walkaway'),(10,4,'tiptoe'),(11,0,'hill'),(11,6,'forest'),(11,9,'beach'),(12,0,'allofthem'),(13,0,'circle'),(14,0,'dark'),(15,0,'crying'),(16,0,'understood'),(17,0,'notalone'),(18,0,'knock'),(18,6,'knock2'),(19,0,'sweep'),(19,4,'roof'),(19,8,'lighton'),(20,0,'smile_'),(21,0,'allback'),(22,0,'plusone'),(23,0,'gphouse'),(24,0,'hiccup'),(26,0,'schoolback'),(27,0,'comeon')]
CO=[(.95,.55,.42),(.98,.80,.45),(.45,.75,.68),(.92,.62,.70),(.55,.70,.92),(.96,.88,.70)]
RO=[(.62,.16,.08),(.14,.28,.42),(.50,.22,.10)]
class H:
    """walking house: body, roof, window eyes, mouth, door, legs; own name plates"""
    n=0
    def __init__(s,loc=(0,0,0),rz=0,c=(.95,.55,.42),roof=(.62,.16,.08),k=1.,sign=None,old=False,w=1.7,h=1.55,door=True):
        H.n+=1;t='H%d'%H.n;s.k=k;s.r=emp(loc,None,(0,0,rz));s.r.scale=(k,)*3;b=s.b=emp((0,0,0),s.r);s.w=w;s.h=h;s.x0=Vector(loc);m=mat(t+'b',c,.8);W=mat('ktw',WHITE,.6);I=mat('ktx',INK);R=mat(t+'r',roof,.8);s.lit=mat(t+'g',(.95,.95,.92) if not old else (.16,.18,.24),.35,emit=.35 if not old else 0)
        box((0,0,h/2),(w,1.3,h),m,b,.08);me=bpy.data.meshes.new('g');a=w/2+.16;g=.72*w/1.7;me.from_pydata([(-a,-.80,0),(a,-.80,0),(0,-.80,g+.1),(-a,.80,0),(a,.80,0),(0,.80,g+.1)],[],[(0,1,2),(4,3,5),(1,4,5,2),(3,0,2,5),(0,3,4,1)]);o=bpy.data.objects.new('g',me);lib.S.collection.objects.link(o);me.materials.append(R);o.location=(0,0,h-.02);o.parent=b;q=o.modifiers.new('b','BEVEL');q.width=.06;q.segments=2;s.roof=o
        box((w*.28,.1,h+.55),(.24,.24,.55),mat('chim',(.50,.25,.18),.9),b,.03);s.eye=[];s.lid=[]
        for d in(-1,1):
            box((.38*d*w/1.7,-.655,h*.64),(.48,.06,.52),W,b,.03);box((.38*d*w/1.7,-.67,h*.64),(.40,.06,.44),s.lit,b,.02);e=emp((.38*d*w/1.7,-.715,h*.64),b);sph((0,0,0),(.085,.03,.12),I,e,seg=20);sph((.03,-.025,.045),(.03,.012,.038),mat('ktwe',(.95,.95,.95),.4,emit=.4),e,seg=12);s.eye.append(e);l=box((.38*d*w/1.7,-.70,h*.64),(.42,.07,.46),m,b,.02);l.hide_render=True;s.lid.append(l)
        s.brow=[box((.38*d*w/1.7,-.70,h*.64+.35),(.36,.05,.07),R,b,.02) for d in(-1,1)]
        s.mo=emp((0,-.67,h*.24),b);s.op=[sph((0,0,0),(.17,.03,.15),mat('hmo',(.13,.012,.018),.5),s.mo,seg=24)];s.sm=[tube([(-.20,0,.07),(-.12,-.01,-.05),(.12,-.01,-.05),(.20,0,.07)],.028,I,s.mo)];s.fr=[tube([(-.17,0,-.06),(-.10,-.01,.05),(.10,-.01,.05),(.17,0,-.06)],.028,I,s.mo)]
        s.leg=[]
        for d in(-1,1): L=emp((.42*d*w/1.7,0,0),s.r);s.leg.append(L);s.cy=cyl((0,0,-.25),.09,.5,mat(t+'l',tuple(.7*q for q in c),.8),L);box((0,-.10,-.50),(.26,.46,.14),mat(t+'s',roof,.5),L,.05)
        s.T_=[];s.old=old
        if sign: box((0,-.84,h+.22),(1.15,.05,.27),mat('sgw',WHITE,.6),b,.03);word(sign,(0,-.875,h+.22),.20 if len(sign)<8 else .15,mat('ktx'),b)
        if old:
            wd=mat('plank',(.32,.20,.12),.9);[box((.34*d,-.75,.42+.06*d),(.50,.03,.09),wd,b,.01,(0,.3*d,0)) for d in()];s.hole=box((-.38,-.42,h+.34),(.34,.10,.26),mat('hol',(.05,.03,.04),.9),b,.02,(0,-.70,0));[tube([(x,-.66,z),(x+.06,-.665,z-.14),(x-.02,-.665,z-.26)],.010,mat('crk',(.10,.07,.06),.9),b) for x,z in((-.72*w/1.7,h*.42),(.70*w/1.7,h*.95))]
        s.face('happy');s.stand(0)
    def face(s,m='happy',talk=0,lid=1,x=0,z=0):
        o=talk>.12 or m=='shock';[setattr(q,'hide_render',not o) for q in s.op];s.mo.scale=(1,1,.8 if m=='shock' else .35+.8*talk);[setattr(q,'hide_render',o or m not in('happy',)) for q in s.sm];[setattr(q,'hide_render',o or m not in('sad','neutral')) for q in s.fr]
        [setattr(l,'hide_render',lid>.5) for l in s.lid];br={'happy':0,'shock':0,'sad':.32,'neutral':0}[m]
        for i,d in enumerate((-1,1)): s.eye[i].location.x=.38*d*s.w/1.7+.09*x;s.eye[i].location.z=s.h*.64+.08*z;s.brow[i].rotation_euler=(0,br*d,0);s.brow[i].location.z=s.h*.64+.35+(.06 if m=='shock' else 0);s.eye[i].scale=(1.15,1,1.15) if m=='shock' else (1,1,1)
    def stand(s,u,a=0,b=0):
        """u 0: sits on the ground without visible legs, 1: on its legs; a, b: angles of the legs"""
        s.b.location.z=.57*u;[(setattr(l,'location',(l.location.x,0,.57*u)),setattr(l,'scale',(1,1,max(.02,u))),setattr(l,'rotation_euler',(q,0,0))) for l,q in zip(s.leg,(a,b))]
    def walk(s,T,v=1.4,tip=False): q=sin(T*2*pi*v);s.stand(1,.5*q,-.5*q);s.b.location.z=.57+.07*abs(cos(T*2*pi*v));s.b.rotation_euler=(0,.07*q,0)
    def tear(s,T,v=1):
        if not s.T_: s.T_=[(sph((0,0,0),1,mat('htear',(.20,.58,.95),.12),s.b,seg=14),d,i) for d in(-1,1) for i in range(4)]
        for o,d,i in s.T_: x=(T*.5+i/4+.13*d)%1;o.location=(.38*d*s.w/1.7+.02*sin(9*x+i),-.74,s.h*.64-.22-.75*x);q=v*min(1,x*6)*(1-.3*x)+1e-4;o.scale=(.05*q,.03*q,.07*q)
def puff(at,seed=5,c=(.95,.92,.88)): return Dust(at,60,(.9,.5,1.5),c,seed)
def nite(k=1.): 
    tone((.02,.03,.12),1.0*k,(.12,.10,.34));sun((.9,.3,-.5),1.0*k,(.55,.65,1));light((0,-4.8,3),(0,0,1.),60*k,2.5,(.75,.8,1));r=random.Random(3);sm=mat('star',(1,.95,.8),.5,emit=4);[box((r.uniform(-12,12),26,r.uniform(5,20)),(.09,.09,.09),sm,None,0) for _ in range(80)];sph((3.0,25,14.5),1.2,mat('moon',(1,.93,.75),.8,emit=2.2))
def ground(c,n='gr'): box((0,20,-.06),(120,80,.1),mat(n+'%.2f'%c[0],c,.95),None,0)
def mail(x,y): cyl((x,y,.35),.04,.7,mat('lampm',(.05,.07,.08),.5));box((x,y,.78),(.26,.40,.24),mat('mailb',(.85,.12,.08),.5),None,.08)
def gonescene(sign,c,ro,who,ox=0):
    square(ox=ox);p=H((0,1.0,0),0,c,ro,1.,sign);mail(1.15,.2);D=puff((0,.6,0));X=[who() if who else None];c_=S_(((.25,-5.4,1.3),(0,0,1.30)),((0,-4.7,1.3),(0,0,1.28)),36)
    def u(k,t,T):
        g=k>.45;x=max(0,(k-.45)/.55);p.r.scale=((.0001 if g else 1.),)*3;p.face('happy',0,1);D(T*1.4,(1-x)*2.6 if g else 0)
        if X[0]: X[0].pose((.2,.2) if not g else (2.2,-.2),(.2,.2) if not g else (2.2,-.2));X[0].face('happy' if not g else 'shock',0)
        c_(k,T)
    return u
def open_():
    square(houses=True);h=captain();L=[H((x,2.1,0),0,CO[i],RO[i%3],.92) for i,x in enumerate((-1.95,0,1.95))];D=puff((0,1.7,0));c=S_(((-.5,-3.7,.95),(0,0,1.15)),((.25,-4.8,1.35),(0,0,1.25)),34)
    def u(k,t,T):
        a=back(t/.35);g=k>.80;[q.face('happy',0,.1 if (T*.8+i*.4)%2.2<.12 else 1,x=.6*sin(T+i)) for i,q in enumerate(L)];L[1].r.scale=((.0001 if g else .92),)*3;D(T*1.4,(1-(k-.8)*3)*2.6 if g else 0);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def bakery(): return gonescene('BAKERY',CO[1],RO[2],lambda:folk(1,(-1.15,.1,0)),0)
def school(): return gonescene('SCHOOL',CO[0],RO[1],lambda:folk(4,(-1.15,.1,0)),1.)
def nocry():
    square(ox=1.);mail(1.55,.9);X=crowd_(((4,(-.75,.2,0)),(5,(.75,.25,0)),(3,(-1.5,1.3,0))));h=captain((0,-.15,0));f=confetti(80);w=word('NO SCHOOL!',(0,1.7,2.55),.40,mat('hs0',(1,.75,.10),.5,emit=.6),ext=.04);c=S_(((0,-3.9,1.2),(0,0,1.30)),((0,-3.4,1.2),(0,0,1.32)),37)
    def u(k,t,T): f(T);cheer(X,T,'joy',1.);b=bounce(T,2.4);h.pose((.3,2.0+.3*b),(.3,2.0+.3*b),z=.14*b);say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def greghouse(): return gonescene("GREG",CO[4],RO[0],None,-.6)
def shower():
    square(ox=-.6);g=greg((0,0,0));mail(1.1,.6);cyl((-.55,.35,1.2),.035,2.4,mat('steel',(.6,.62,.66),.2,1));tube([(-.55,.35,2.4),(-.3,.2,2.5),(0,.05,2.42)],.035,mat('steel'));cyl((0,.05,2.36),.16,.06,mat('steel'));tw=box((0,0,.10),(.64,.42,.42),mat('towel',(.95,.45,.60),.95),g.t,.06);fo=mat('foam',(.93,.95,1),.7);r=random.Random(2);[sph((r.uniform(-.28,.28),r.uniform(-.24,.2),.56+r.uniform(0,.16)),r.uniform(.08,.15),fo,g.h,seg=14) for _ in range(16)];dr=[sph((0,0,0),(.016,.016,.05),mat('drp',(.45,.75,1),.2),None,seg=8) for _ in range(26)];dk=emp((0,-.42,-.42),g.arm[0]);yl=mat('duck',(1,.75,.05),.5);dk.location=(0,-.12,-.52);sph((0,0,0),(.12,.15,.10),yl,dk);sph((0,-.10,.13),.08,yl,dk);box((0,-.19,.12),(.07,.07,.03),mat('beak',(1,.35,.05),.5),dk,.01);c=S_(((.2,-3.9,1.3),(0,0,1.32)),((0,-3.2,1.3),(0,0,1.32)),38)
    def u(k,t,T): g.pose((1.2,.05),(.6,1.6+.3*sin(T*14)),head=(0,.05*sin(T*7),0),z=.03*bounce(T,3));say(g,'R',T,'shock');[setattr(o,'location',(.14*cos(i*2.4),.05+.14*sin(i*2.4)-.1,2.35-1.0*((T*2.2+i/26)%1))) for i,o in enumerate(dr)];c(k,T)
    return u
def pol(loc,rz=0): o=folk(6,loc,rz,top=(.06,.14,.45),pants=(.04,.07,.20),shoes=(.03,.03,.05),hat='cap');bs(o.M('hat','cp',(0,0,0)))['Base Color'].default_value=(.04,.08,.30,1);return o
def camobj(x,y,z): e=emp((x,y,z));box((0,-.1,0),(.26,.50,.24),mat('ktw',WHITE,.6),e,.04);cyl((0,-.37,0),.09,.06,mat('ktx',INK),e,(pi/2,0,0));L=sph((.08,-.36,.09),.03,mat('rled',(1,.05,.03),.3,emit=6),e,seg=10);return e,L
def camera():
    square(ox=.6);H((.35,1.5,0),0,(.30,.48,.85),(.10,.16,.38),1.,'POLICE');cyl((-.85,.6,1.3),.05,2.6,mat('lampm',(.05,.07,.08),.5));e,L=camobj(-.85,.55,2.55);o=pol((-.15,-.1,0));c=S_(((.2,-4.8,1.3),(-.05,0,1.40)),((0,-4.0,1.3),(-.05,0,1.42)),37)
    def u(k,t,T): e.rotation_euler=(.25,0,.5*sin(T*2.5));L.hide_render=(T*2)%1>.5;o.pose((1.5,-.45),(1.5,-.45),head=(0,0,.15*sin(T*3)));o.face('happy',0,o.idle(T));c(k,T)
    return u
def station():
    square(ox=.6);p=H((.35,1.2,0),0,(.30,.48,.85),(.10,.16,.38),1.,'POLICE');cyl((-.85,.6,1.3),.05,2.6,mat('lampm',(.05,.07,.08),.5));e,L=camobj(-.85,.55,2.55);D=puff((.35,.8,0));o=pol((-.15,-.35,0));c=S_(((0,-4.6,1.3),(0,0,1.35)),((.05,-3.9,1.3),(0,0,1.30)),37)
    def u(k,t,T):
        g=k>.62;p.r.scale=((.0001 if g else 1),)*3;D(T*1.4,(1-(k-.62)*2.)*2.6 if g else 0);p.face('happy',0,1,x=-.8);e.rotation_euler=(.25,0,.9);o.pose((.3,.2) if not g else (.5,.6),(1.9,.0) if not g else (.5,.6),head=(0,0,0 if not g else pi*.42*ease((k-.7)*5)));o.face('happy' if not g else 'shock',0);c(k,T)
    return u
def awake():
    nite();square_=None;ground((.20,.24,.30));p=H((-1.1,3.2,0),.0,CO[2],RO[0],1.);q=H((1.2,3.4,0),0,CO[3],RO[1],1.);h=captain((0,-.2,0));b=mat('blk2',(.75,.22,.14),.95);box((0,.12,.32),(.86,.34,.72),b,h.t,.12);[p_.face('happy',0,0) for p_ in(p,q)];lt=box((.55,-.45,.14),(.16,.16,.26),mat('lampg1',(1,.80,.45),.4,emit=6),None,.03);light((.5,-1.2,.7),(0,0,.9),22,.3,(1,.65,.3));c=S_(((.3,-4.0,1.2),(0,0,1.15)),((0,-3.3,1.2),(0,0,1.15)),38)
    def u(k,t,T): h.pose((.8,-.1),(.8,-.1),head=(.05+.12*max(0,sin(T*3)),0,.1*sin(T*2)));say(h,'K',T,'neutral');c(k,T)
    return u
def cocoa():
    nite();ground((.20,.24,.30));h=captain((0,-.0,0));light((.5,-1.6,.9),(0,0,.9),26,.3,(1,.65,.3));M=[mug(None,(-.72+.18*(i%9)*1.0,-.42-.14*(i%2),.075),((.12,.45,.70),(.85,.25,.12),(1,.7,.1))[i%3]) for i in range(8)];m=mug(h.arm[1],(0,-.17,-.45),(.85,.25,.12));c=S_(((0,-3.6,1.35),(0,0,.98)),((0,-3.2,1.3),(0,0,.98)),39)
    def u(k,t,T): j=.03*sin(T*55);h.pose((.6,.2),(1.7+j,-.25),head=(j,.5*j,0));say(h,'K',T,'shock');[(setattr(e,'scale',(1.25,1,1.25))) for e in h.eye];c(k,T)
    return u
def window():
    nite();ground((.20,.24,.30));h=captain((0,-.1,0));light((.5,-1.6,.9),(0,0,.9),22,.3,(1,.65,.3));p=H((-.9,2.6,0),.1,CO[2],RO[0],1.1);c=S_(((0,-3.6,1.25),(0,0,1.18)),((0,-2.3,1.25),(0,0,1.2)),39)
    def u(k,t,T): p.face('happy',0,0 if k<.55 else 1,x=.8);h.pose((.2,.2),(.2,.2));say(h,'K',T,'neutral' if k<.5 else 'shock');h.look(-1*(k>.5));h.h.rotation_euler=(0,0,-.35*ease(k*4-2.2));c(k,T)
    return u
def standup():
    nite();ground((.20,.24,.30));p=H((0,1.2,0),0,CO[2],RO[0],1.15);h=captain((-1.05,-.75,0),pi+.5-1.0);D=Dust((0,1.0,0),60,(1.1,.6,.3),(.7,.68,.75),5);light((0,-1.5,1.4),(0,1,1.2),45,.6,(1,.75,.45));c=S_(((.4,-5.2,1.0),(0,0,1.25)),((-.1,-5.6,1.1),(0,0,1.6)),35)
    def u(k,t,T): x=back((k-.25)*2.2) if k>.25 else 0;p.stand(x);p.b.rotation_euler=(0,.04*sin(T*30)*(k>.1)*(k<.6),0);p.face('neutral' if k<.6 else 'happy',0,0 if k<.15 else 1,x=.8*sin(T*4));D(T*1.5,ease(k*4)*2);h.pose((.4,1.2*(k>.3)),(.4,1.2*(k>.3)));h.face('shock',0);c(k,T)
    return u
def legs():
    nite();ground((.20,.24,.30));p=H((0,.4,0),0,CO[2],RO[0],1.15);h=captain((-.98,-.4,0),.5);light((0,-1.8,1.4),(0,.4,1.),45,.6,(1,.75,.45));c=S_(((.3,-3.4,.6),(-.1,0,.62)),((0,-4.6,1.0),(0,0,1.2)),36)
    def u(k,t,T): p.stand(1,.35*sin(T*9),0);p.face('happy',0,1,x=-.6,z=-.8);h.pose((2.3,-.3),(2.3,-.3),head=(-.25,0,0));h.face('shock',tk('K',T),big=1.15);c(k,T)
    return u
def walkaway():
    nite();ground((.20,.24,.30));p=H((0,.6,0),-1.0,CO[2],RO[0],1.1);[H((x,5.2,0),0,CO[i],RO[i%3],1.).face('happy',0,0) for i,x in((0,-2.4),(3,2.4))];light((0,-1.8,1.4),(0,.4,1.),45,.6,(1,.75,.45));c=S_(((0,-5.4,1.3),(0,0,1.5)),((.2,-5.4,1.3),(.1,0,1.5)),36)
    def u(k,t,T): p.r.location.x=-.9+1.8*k;p.r.rotation_euler=(0,0,.9);p.walk(T,1.5);p.face('happy',0,1,x=.9*sin(T*3));c(k,T)
    return u
def tiptoe():
    nite();ground((.20,.24,.30));p=H((0,1.6,0),.9,CO[2],RO[0],1.1);h=captain((-1.0,-.35,0),.9);tree(-1.25,.15,.55,(.10,.26,.16));light((0,-1.8,1.4),(0,.4,1.),45,.6,(1,.75,.45));c=S_(((0,-5.0,1.2),(0,0,1.45)),((.1,-4.7,1.2),(.05,0,1.45)),36)
    def u(k,t,T): p.r.location.x=.1+1.1*k;p.walk(T,2.4);p.r.location.z=.04;p.face('neutral',0,1,x=1.);h.r.location.x=-.95+.75*k;h.walk(T,2.4,sw=.35);h.arm[0].rotation_euler=(-1.0,.2,0);h.arm[1].rotation_euler=(-1.0,-.2,0);say(h,'K',T,'neutral');c(k,T)
    return u
def trek(setf,lo,hz=0):
    setf();p=H((.75,2.6,0),.9,CO[2],RO[0],1.05);h=captain((-.7,.1,0),1.0);light((0,-2.2,1.6),(0,.6,1.),50,.8,(1,.80,.55));c=S_(((-.2,-5.6,1.4),(0,0,1.45)),((.2,-5.2,1.4),(0,0,1.45)),36)
    def u(k,t,T): p.r.location.x=.1+1.3*k;p.r.location.z=hz*sin(pi*min(1,.25+.6*k));p.walk(T,2.);p.face('happy',0,1,x=.8);h.r.location.x=-1.0+1.1*k;h.r.location.z=hz*.5*k;h.walk(T,2.2,.7);say(h,'K',T,'neutral');h.look(.7);c(k,T)
    return u
def hill():
    def f(): nite();ground((.10,.26,.16));[sph((x,y,-r_*.62),(r_*1.6,r_,r_),mat('hil%d'%i,(.10+.02*i,.30-.03*i,.17),.95),None,seg=40) for i,(x,y,r_) in enumerate(((-4.5,12,5),(4.5,14,6),(0,19,8)))]
    return trek(f,0,.25)
def forest():
    def f(): nite(.9);ground((.08,.20,.12));r=random.Random(6);[tree(x,y,r.uniform(.95,1.5),(.07+.03*r.random(),.26,.16)) for x,y in((-2.0,3.6),(-3.3,5.5),(-1.2,5.6),(.9,5.9),(2.4,4.7),(3.9,6.2),(2.0,-1.7),(-1.9,-1.9))];[sph((r.uniform(-2,2),r.uniform(-1,3),r.uniform(.5,2.2)),.022,mat('ffly',(.85,1,.35),.5,emit=8),None,seg=8) for _ in range(16)]
    return trek(f,0)
def shore(k=1.):
    nite(k);ground((.62,.52,.38),'snd');box((0,28,-.02),(120,40,.05),mat('nsea',(.05,.10,.30),.12),None,0);[box((3.0+.2*sin(i*2),12+2.2*i,.02),(1.7-.15*i,.18,.01),mat('gls',(1,.93,.75),.6,emit=.9),None,0) for i in range(7)]
def beach(): return trek(shore,0)
LOL=[(-1.75,1.0,.75),(1.75,1.1,-.75),(-1.25,3.3,.35),(1.3,3.4,-.35),(-2.9,2.6,.6),(2.9,2.7,-.6)]
def ring(k_=.8,sg=('BAKERY','SCHOOL','GREG','POLICE',None,None)): 
    return [H((x,y,0),a,CO[(1,0,4,4,2,3)[i]] if i!=3 else (.30,.48,.85),RO[i%3],k_,sg[i]) for i,(x,y,a) in enumerate(LOL)]
OLD=(.52,.44,.36);OR=(.30,.18,.14)
def tiny(loc=(0,1.9,0),rz=0,k=.62): return H(loc,rz,OLD,OR,k,None,True,1.5,1.35)
def allofthem():
    shore();X=ring();t_=tiny((0,2.0,0));h=captain((0,-1.2,0),pi);light((0,-1.5,2.6),(0,2,.8),70,1.5,(1,.85,.65));c=S_(((.3,-4.6,1.3),(0,0,1.15)),((0,-6.6,2.5),(0,0,1.25)),35)
    def u(k,t,T): [q.face('sad' if i%2 else 'neutral',0,.1 if (T*.7+i*.4)%2.6<.12 else 1,x=(-.7 if q.x0.x>0 else .7),z=-.5) for i,q in enumerate(X)];t_.face('sad',0,1,z=-.6);h.pose((.3,.4),(.3,.4));h.face();c(k,T)
    return u
def circle():
    shore();X=ring();t_=tiny((0,1.7,0));light((0,-1.5,2.6),(0,2,.8),70,1.5,(1,.85,.65));c=S_(((-.5,-5.4,2.4),(0,0,1.15)),((.2,-3.2,1.3),(0,0,.80)),36)
    def u(k,t,T): [q.face('sad' if i%2 else 'neutral',0,.1 if (T*.7+i*.4)%2.6<.12 else 1,x=(-.7 if q.x0.x>0 else .7),z=-.6) for i,q in enumerate(X)];t_.face('sad',0,1,x=.4*sin(T),z=-.6);c(k,T)
    return u
def closeold(cry=0,cam=None,hero=False):
    shore(.9);t_=tiny((0,.6,0),0,1.);light((-.4,-2.0,1.7),(0,.5,.8),38,1.,(.85,.85,1));web=mat('web',(.82,.84,.88),.9);[tube([(.80,-.14,1.33),(.80-.4*cos(a),-.14,1.33-.4*sin(a))],.005,web) for a in(.1,.5,.9,1.4)];h=captain((-1.0,-.7,0),.7) if hero else None;c=S_(*(cam or (((.3,-4.2,1.2),(0,0,1.0)),((0,-3.4,1.1),(0,0,.95)),38)))
    def u(k,t,T):
        t_.face('sad',0,.1 if (T*.7)%2.2<.14 else 1,x=.5*sin(T*1.1),z=-.7);t_.b.scale=(1,1,1+.012*sin(T*3))
        if cry: t_.tear(T,1);t_.b.rotation_euler=(0,.015*sin(T*14),0)
        if h: h.pose((.1,.1),(.9*ease(k*2),-.1),head=(-.05,.08,0));say(h,'K',T,'sad');h.look(.8)
        c(k,T)
    return u
def dark(): return closeold(0)
def crying(): return closeold(1,(((0,-3.2,1.15),(0,0,1.0)),((0,-2.6,1.1),(0,0,.98)),38))
def understood():
    shore();h=captain((0,-.6,0));X=ring()[:4];light((0,-2.6,1.8),(0,0,1.),40,1.,(1,.85,.65));c=S_(((0,-4.0,1.25),(0,0,1.15)),((0,-2.9,1.2),(0,0,1.18)),38)
    def u(k,t,T): [q.face('neutral',0,1,x=(-.7 if q.x0.x>0 else .7),z=-.3) for q in X];h.pose((.1,.1),(1.3*ease(k*3-1),-.2),head=(-.03,0,.45*sin(T*1.5)));say(h,'K',T,'neutral' if k<.4 else 'sad');h.look(sin(T*1.5));c(k,T)
    return u
def notalone():
    shore();t_=tiny((0,.9,0),0,.72);a=H((-1.35,1.1,0),.35,CO[1],RO[2],.80,'BAKERY');b=H((1.35,1.1,0),-.35,CO[2],RO[0],.80);light((0,-2.4,2.2),(0,1,.9),55,1.2,(1,.80,.55));c=S_(((0,-5.6,1.4),(0,0,1.05)),((0,-4.6,1.3),(0,0,1.0)),37)
    def u(k,t,T): x=ease(k*1.6);a.r.location.x=-1.45+.22*x;b.r.location.x=1.45-.22*x;a.b.rotation_euler=(0,.12*x,0);b.b.rotation_euler=(0,-.12*x,0);a.face('happy',0,1 if k<.6 else 0,x=.8,z=-.4);b.face('happy',0,1 if k<.6 else 0,x=-.8,z=-.4);t_.face('sad',0,1,x=.9*sin(T*2),z=.2);t_.tear(T,1-.6*k);c(k,T)
    return u
def knock():
    shore();t_=tiny((.35,.6,0),-.1,1.);h=captain((-.75,-.45,0),1.15);light((-.2,-2.4,1.8),(0,.3,.9),48,1.,(1,.85,.65));c=S_(((.1,-4.0,1.3),(-.05,0,1.0)),((.0,-3.5,1.25),(-.05,0,1.0)),38)
    def u(k,t,T): q=max(0,sin(T*16))*(k>.25)*(k<.75);h.pose((.1,.15),(1.45+.25*q,.2),head=(-.05,0,-.35));say(h,'K',T,'neutral');h.look(.6);t_.face('sad' if k<.5 else 'shock',0,1,x=-.9,z=-.4);t_.r.location.z=.01*q;c(k,T)
    return u
def knock2(): 
    shore(.9);t_=tiny((0,.6,0),0,1.);light((-.3,-2.2,1.7),(0,.5,.8),45,1.,(1,.85,.75));c=S_(((0,-3.3,1.1),(0,0,1.0)),((0,-2.7,1.1),(0,0,1.02)),38)
    def u(k,t,T): x=back(k*4);t_.b.scale=(1,1,1+.05*x*(1-k));t_.face('shock' if k<.6 else 'neutral',0,.1 if .30<k<.36 or .44<k<.50 else 1,x=-.6,z=-.2);t_.brow[0].location.z+=.05;c(k,T)
    return u
def sweep():
    room((.55,.46,.38),(.34,.22,.14),win='night',key=.75);h=captain();e=emp((.1,-.45,.55));cyl((0,0,.25),.025,1.3,mat('stick',(.45,.22,.08),.8),e);box((0,0,-.42),(.34,.12,.22),mat('broom',(.90,.65,.20),.95),e,.03);D=Dust((0,-.4,0),80,(.9,.4,.3),(.80,.74,.66),5);web=mat('web',(.82,.84,.88),.9);[tube([(-1.6,1.9,2.9),(-1.6+1.1*cos(a),1.9,2.9-1.1*sin(a))],.006,web) for a in(.05,.4,.8,1.2,1.5)];c=S_(((.3,-3.7,1.4),(0,0,1.05)),((-.1,-3.2,1.3),(0,0,1.05)),38)
    def u(k,t,T): q=sin(T*11);e.location=(.32*q,-.48,.62);e.rotation_euler=(0,.35*q,0);h.pose((1.2,-.2+.25*q),(1.2,-.2-.25*q),head=(.12,.05*q,0));say(h,'K',T,'happy');D(T*1.5,1.6);c(k,T)
    return u
def roof():
    nite(1.2);t_=tiny((0,.6,-1.0),0,1.35);h=captain((-.15,.10,1.55),.4);pl=box((.55,-.55,1.42),(.75,.06,.22),mat('plank2',(.80,.50,.22),.8),None,.02,(-.1,.72,0));hm=emp((0,-.10,-.50),h.arm[1]);cyl((0,-.12,0),.025,.45,mat('stick',(.45,.22,.08),.8),hm,(pi/2,0,0));box((0,-.34,0),(.12,.12,.28),mat('steel',(.6,.62,.66),.2,1),hm,.02);light((0,-2.6,2.6),(0,0,1.8),48,1.,(1,.85,.65));c=S_(((.4,-4.6,2.4),(0,0,1.65)),((.1,-4.0,2.3),(0,0,1.75)),38)
    def u(k,t,T): q=abs(sin(T*9));h.sit((.6,.3),(1.0+1.3*q,.0),head=(.05,0,-.1));say(h,'K',T,'happy');t_.face('neutral',0,1-.9*(q<.12),x=.2,z=1.);c(k,T)
    return u
def lighton():
    shore(.8);t_=tiny((.30,.6,0),-.08,1.);t_.hole.hide_render=True;box((-.08,.18,1.68),(.62,.08,.26),mat('plank2',(.80,.50,.22),.8),None,.02,(0,-.70,0));h=captain((-.80,-.35,0),.9);L=light((.3,-1.0,1.0),(-.3,-.2,.8),0,.6,(1,.72,.30));i=bs(t_.lit);c=S_(((-.2,-4.4,1.3),(0,0,1.05)),((.1,-3.6,1.25),(.05,0,1.05)),38)
    def u(k,t,T): x=ease((k-.62)*12);i['Base Color'].default_value=(*mix((.16,.18,.24),(1,.80,.40),x),1);i['Emission Color'].default_value=(1,.72,.28,1);i['Emission Strength'].default_value=2.0*x;L.data.energy=50*x;t_.face('sad' if x<.5 else 'shock',0,1,z=-.2);h.pose((.2,.2),(1.6,.1) if k<.7 else (.2,.6),head=(-.05,0,-.2));say(h,'K',T,'neutral' if x<.5 else 'happy');h.look(.7);c(k,T)
    return u
def lit(t_): i=bs(t_.lit);i['Base Color'].default_value=(1,.80,.40,1);i['Emission Color'].default_value=(1,.72,.28,1);i['Emission Strength'].default_value=1.6;t_.hole.hide_render=True
def smile_():
    shore();t_=tiny((0,.6,0),0,1.);lit(t_);L=light((0,-1.6,1.2),(0,.5,.8),70,.8,(1,.75,.40));D=Dust((0,.2,.2),70,(1.2,.5,1.6),(1,.80,.35),7);X=ring()[2:4];c=S_(((0,-2.9,1.05),(0,0,.98)),((0,-4.2,1.3),(0,0,1.1)),38)
    def u(k,t,T): D(T,ease(k*2));m='neutral' if k<.30 else 'happy';t_.face(m,0,1 if k<.6 else (0 if k<.72 else 1),z=.2);t_.b.scale=(1,1,1+.04*bounce(T,1.8)*(k>.3));[q.face('happy',.5*(k>.4),1) for q in X];c(k,T)
    return u
def allback():
    square(houses=False);X=[H((x,y,0),0,cc,r_,.86,sg) for x,y,cc,r_,sg in((-1.65,2.0,CO[1],RO[2],'BAKERY'),(1.65,2.0,(.30,.48,.85),(.10,.16,.38),'POLICE'),(-3.3,3.6,CO[3],RO[1],None),(3.3,3.6,CO[2],RO[0],None),(0,4.0,CO[4],RO[0],'GREG'))];h=captain((0,-.4,0));c=S_(((-.3,-4.6,1.2),(0,0,1.25)),((.2,-5.4,1.4),(0,0,1.35)),35)
    def u(k,t,T): [(q.face('happy',.5*bounce(T+i*.2,2),1),q.stand(.25*bounce(T+i*.17,1.8))) for i,q in enumerate(X)];h.pose((.3,2.1),(.3,2.1),z=.08*bounce(T,2.2));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def plusone():
    square(houses=False);a=H((-1.55,1.4,0),.25,CO[1],RO[2],.86,'BAKERY');b=H((1.55,1.4,0),-.25,(.30,.48,.85),(.10,.16,.38),.86,'POLICE');t_=tiny((0,1.0,0),0,.72);lit(t_);c=S_(((0,-4.8,1.2),(0,0,1.0)),((0,-3.6,1.1),(0,0,.90)),37)
    def u(k,t,T): x=back(k*3);t_.r.scale=(.72*x,.72*x,.72*x);t_.stand(.4*bounce(T,2));t_.face('happy',0,1,x=.6*sin(T*4));a.face('happy',0,1,x=.9,z=-.4);b.face('happy',0,1,x=-.9,z=-.4);c(k,T)
    return u
def gphouse():
    square(ox=.8,houses=True);t_=tiny((.05,1.0,0),0,1.05);lit(t_);g=grandpa((-.95,-.1,0),.2);h=captain((.95,-.25,0),-.2);[sph((-.6+.15*i,.05,.08),.08,mat('flw%d'%(i%2),((.95,.25,.30),(1,.75,.15))[i%2],.8),None,seg=12) for i in range(9)];mail(1.45,.5);c=S_(((.2,-5.0,1.4),(0,0,1.15)),((0,-4.3,1.3),(0,0,1.15)),37)
    def u(k,t,T): t_.face('happy',0,.1 if (T*.7)%2.2<.12 else 1,x=-.7);t_.b.scale=(1,1,1+.03*bounce(T,1.5));g.pose((.3,.2),(.2,.2) if k<.3 else (.9,.7+.15*sin(T*8)),head=(0,0,.1));g.face('joy',.2*bounce(T,2));h.pose((.2,.3),(.2,.3));say(h,'K',T,'happy');c(k,T)
    return u
def hiccup():
    square(ox=.8);t_=tiny((.30,1.0,0),0,1.1);lit(t_);g=grandpa((-.80,-.35,0),.2);f=fishtoy(None,(0,0,0),1.3);w=word('HIC!',(.75,.1,2.3),.36,mat('hk',WHITE,.5,emit=.5),ext=.03);c=S_(((.2,-4.6,1.4),(0,0,1.2)),((.05,-4.0,1.35),(0,0,1.22)),37)
    def u(k,t,T): j=max(0,sin(T*7.0))**8;t_.b.location.z=.22*j;t_.b.scale=(1,1,1+.10*j);t_.face('happy',.9*j,1 if j<.4 else 0,x=-.7);w.hide_render=j<.25;w.scale=(.6+.5*j,)*3;g.pose((.3,.6),(2.2,.2+.2*sin(T*7)),head=(-.05,.05*sin(T*4),.15));say(g,'G',T,'joy',eyes='open');f.location=(-1.02+.0,-.55,2.35+.05*sin(T*7));f.rotation_euler=(0,.2*sin(T*9),0);c(k,T)
    return u
def schoolback():
    square(ox=1.);p=H((0,1.4,0),0,CO[0],RO[1],1.15,'SCHOOL');X=crowd_(((4,(-.95,-.3,0)),(5,(.95,-.3,0))));h=captain((0,-.6,0));D=Dust((0,1.0,0),60,(1.1,.6,.3),(.9,.85,.75),5);c=S_(((0,-5.4,1.2),(0,0,1.5)),((0,-4.6,1.2),(0,0,1.45)),36)
    def u(k,t,T): x=min(1,t/.75);p.r.location.z=3.2*(1-x*x);D(T*1.6,(x>=1)*max(0,1.6-(t-.75)*1.4)*1.6);p.stand(.0 if x>=1 else 1);p.face('happy',.7*(x>=1),1);[(q.pose((.2,.2),(.2,.2)),q.face('shock' if x>=1 else 'happy',0)) for q in X];h.pose((.2,.2),(.2,.2));say(h,'K',T,'happy' if x<1 else 'neutral');c(k,T)
    return u
def comeon():
    square(ox=1.);p=H((0,1.6,0),0,CO[0],RO[1],1.1,'SCHOOL');h=captain((0,-.5,0));c=S_(((0,-3.6,1.25),(0,0,1.3)),((0,-2.7,1.2),(0,0,1.25)),38)
    def u(k,t,T): p.face('happy',0,1,z=-.5);h.pose((.6,1.5+.4*sin(T*16)),(.6,1.5-.4*sin(T*16)),head=(-.12,.06*sin(T*14),0));say(h,'K',T,'angry');c(k,T)
    return u
# ---- meme guests
import memes as MM
m_tung=lambda:MM.tungnight(1.35)
m_worse=lambda:MM.worse()
