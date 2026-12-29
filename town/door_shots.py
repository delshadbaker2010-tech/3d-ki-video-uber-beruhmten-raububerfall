"""shots of "door" """
from w2 import *
from forget_shots import ENV,tk,S_
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'slam'),(0,7,'locks'),(1,0,'friend'),(1,4,'family'),(1,7,'thing_'),(2,0,'gregopen'),(2,6,'gregarm'),(2,7,'missing'),(3,0,'home'),(3,8,'knocks'),(4,0,'pane1'),(4,4,'porch1'),(5,0,'froze'),(5,2,'behind'),(6,0,'mom1'),(7,0,'two'),(8,0,'porch2'),(8,5,'porch3'),(9,0,'lying'),(9,3,'come'),(10,0,'midnight'),(10,7,'minute'),(11,0,'asked'),(12,0,'light_off'),(13,0,'night1'),(14,0,'night2'),(15,0,'both'),(16,0,'tenleft'),(16,3,'idea'),(17,0,'vase'),(18,0,'okay'),(19,0,'what'),(20,0,'thatmom'),(21,0,'opens'),(21,8,'smiled'),(21,14,'dark'),(22,0,'hug'),(22,6,'safe'),(23,0,'pancakes'),(23,7,'back_'),(24,0,'morning'),(25,0,'never'),(25,4,'fork'),(26,0,'who')]
Z=.10;DX=-1.05                                                      # floor height at home, middle of the front door
def say(p,w,T,mood='happy',eyes=None): p.face(mood,tk(w,T),1 if mood=='shock' else p.idle(T,0),eyes)
def shiver(p,T,a=1.): p.pose((1.0,-.35),(1.0,-.35),head=(.02*sin(T*40)*a,0,.02*sin(T*47)*a),lean=(.05,.012*sin(T*43)*a,0))
def warm(p,T): p.pose((.35,.12+.03*sin(T*2)),(.35,.12),head=(0,.10*sin(T*1.6),0))
def shk(q): lib.S.camera.location.z+=.06*q;lib.S.camera.rotation_euler.rotate_axis('X',.010*q)
def porch(who=None,lit=True,mood='night',door_open=0.):
    """outside, in front of a house at night; the door of the house is at x=0"""
    s=Street(mood,cars=False,park=False,bunt=False);i=3;w=4.6;dx=w/2-.85;box((0,2.2,.04),(12,7,.14),mat('pv',(.80,.77,.74),.9) if mood=='night' else mat('pvd',(.52,.50,.48),.9),None,0);put(one(lambda:front(i,lit and mood=='night')),-dx,2.,.1);emis(mat('shg1',(1,.76,.42)),.75);light((0,-.4,3.1),(0,.6,.6),32 if mood=='night' else .1,.5,(1,.72,.40));box((0,1.62,2.72),(.22,.22,.26),mat('lpg1',(1,.80,.45),.4,emit=9),None,.03);box((0,1.35,.14),(1.3,.9,.08),mat('mt',(.45,.22,.12),.95),None,.02);return s
# ------------------------------------------------------------------ 0
def open_():
    s=Street('night',cars=False);X=[(one_(i,(x,y,.08),0),x) for i,x,y in((0,-1.4,-9,),(3,1.3,-12),(6,.4,-6))];c=S_(((1.5,-33,14),(0,20,6)),((-.3,-19,2.4),(0,6,5.0)),24)
    def u(k,t,T):
        for p,x in X: p.r.rotation_euler[2]=pi/2 if x>0 else -pi/2;p.r.location.x=x+(1 if x>0 else -1)*2.8*t;run(p,T,2.8,.9);p.face('shock',0)
        c(ease(k),T)
    return u
def slam():
    s=porch();d=emp((-.44,1.86,.1));box((.44,0,1.0),(.88,.08,1.98),mat('dr3',(.40,.20,.09),.6),d,.02);p=one_(5,(.05,1.2,.1),0);c=S_(((.7,-3.6,1.5),(0,2,2.3)),((.3,-2.8,1.4),(0,2,1.9)),26)
    def u(k,t,T): q=ease((k-.30)/.18);d.rotation_euler[2]=-1.7*(1-q);p.r.location.y=1.2+2.2*ease(k/.35);p.face('shock',0);p.look(sin(T*6));p.pose((.4,.2),(1.4,.1));p.r.hide_render=False;[setattr(o,'hide_render',k>.42 or o.hide_render) for L in p.obj.values() for o in L];c(k,T)
    return u
def locks():
    H=Home();m=mat('gold2');h=hero((DX+.1,1.15,Z),pi-.15);B=[(box((DX+.36,2.33,1.40+.26*i),(.34,.07,.09),m,None,.02),.12+.16*i) for i in range(4)];c=S_(((.9,-3.0,1.5),(-.8,2,1.6)),((.3,-1.7,1.6),(-.85,2,1.6)),26)
    def u(k,t,T):
        for o,a in B: q=ease((k-a)/.10);o.location.x=DX+.10+.34*q
        h.pose((.3,.1),(1.75+.2*sin(T*16),.05),head=(-.05,0,0));c(k,T)
    return u
# ------------------------------------------------------------------ 1, 2
def friend():
    H=Home();g=gregg((DX,3.3,Z));H.pane.hide_render=True;h=hero((.5,-.2,Z),pi+.5);c=S_(((1.3,-4.0,1.5),(-.6,2,1.6)),((.4,-2.4,1.5),(-.85,2,1.6)),26)
    def u(k,t,T): g.pose((.2,.2),(.1,2.6+.35*sin(T*10)));g.face('joy',0,1,'open');g.r.location.z=Z+.03;h.pose((.2,.2),(.2,.2));c(k,T)
    return u
def family():
    H=Home();g=gramps((1.30,3.3,Z));g.r.location.z=.0;h=hero((-.6,.2,Z),pi-.6);c=S_(((-.7,-3.6,1.6),(.8,2,1.7)),((-.3,-2.4,1.6),(1.0,2,1.7)),27)
    def u(k,t,T): g.pose((1.9,.2),(1.9+.3*sin(T*9),.2));g.face('happy',0,1);h.pose((.2,.2),(.2,.2),head=(0,0,.10*sin(T*3)));c(k,T)
    return u
def thing_():
    s=Street('night',cars=False,park=False,bunt=False);t_=thing((.3,8,0));sp=light((.3,7.4,5.2),(.3,8,0),260,.4,(1,.78,.45),'SPOT',.9);c=S_(((-.5,-4.4,.8),(0,9,3.2)),((-.3,-.2,1.0),(.2,9,2.9)),26);fl=[.0,.12,.2,.5,.58,.8]
    def u(k,t,T):
        on=int(t*7+.3)%5!=1;sp.data.energy=320 if on else 20;q=ease((k-.55)/.25);t_.pose((.2,.12),(.2,.12+2.3*q+.25*q*sin(T*5)),head=(0,.42*ease((k-.35)/.3),0));c(k,T)
    return u
def arm_box():
    e=emp();sp=mat('spi2',(.012,.010,.020),.6);b=mat('pzb',(.86,.68,.44),.8);box((0,0,0),(1.0,1.0,.13),b,e,.01);word('PIZZA',(0,-.05,.07),.24,mat('pzt',(.80,.10,.06),.6),e,(0,0,0));tube([(.2,.55,.0),(.9,1.0,.5),(1.7,1.4,.1),(3.4,2.0,-.6)],.085,sp,e);[tube([(.2+.1*i,.60,.02),(.12+.12*i,.35,.10),(.10+.12*i,.12,.07)],.035,sp,e) for i in range(4)];return e
def gregopen():
    s=porch();b=mat('dkh',(1,.72,.34),.8,emit=.9);box((0,1.90,1.12),(.92,.10,1.96),b,None,0);d=emp((-.46,1.82,.1));box((.44,0,1.0),(.88,.08,1.98),mat('dr3',(.40,.20,.09),.6),d,.02);d.rotation_euler[2]=-2.0;g=gregg((0,1.45,.14));e=emp((0,.1,1.0));bb=mat('pzb',(.86,.68,.44),.8);z=box((0,0,0),(1.0,1.0,.13),bb,e,.01);word('PIZZA',(0,-.05,.07),.24,mat('pzt',(.80,.10,.06),.6),e,(0,0,0));c=S_(((1.0,-4.2,2.0),(0,1.5,1.7)),((.6,-3.2,1.9),(0,1.5,1.5)),27);wd=word('FREE',(0,-.52,.0),.12,mat('pzt'),e)
    def u(k,t,T): g.pose((1.3+.1*sin(T*9),.2),(1.3-.1*sin(T*9),.2),z=.08*abs(sin(T*8)));g.face('joy',.4,1,'open');g.look(0,-1);e.location=(0,.20,1.02+.02*sin(T*6));c(k,T)
    return u
def gregarm():
    s=porch();g=gregg((0,1.3,.14));e=arm_box();c=S_(((-1.0,-3.0,1.4),(.6,1.4,1.5)),((-.7,-2.6,1.4),(.8,1.4,1.5)),25)
    def u(k,t,T): e.location=(.1+2.2*k,.1+.4*k,1.02);g.pose((1.2,.1),(1.2,.1),head=(0,0,.5*ease(k*2)));g.face('shock',0,1,'open',1.15);g.look(1.5,0);g.r.location.x=1.0*ease((k-.6)/.4);c(k,T)
    return u
def missing():
    s=Street('night',cars=False);e=emp((0,0,0));cyl((0,0,1.4),.09,2.8,mat('lp2',(.03,.05,.07),.4),e,v=14);box((0,-.12,1.62),(1.02,.03,1.34),mat('papr',(.95,.92,.82),.9),e,.0,(0,.05,0));r=mat('mst',(.80,.06,.05),.7);word('MISSING',(.0,-.15,2.14),.21,r,e,(pi/2,-.05*0,0));g=gregg((0,0,0));g.r.parent=e;g.r.location=(0,-.20,.62);g.r.scale=(.62,.10,.62);[setattr(o,'hide_render',True) for k_ in('torso','arms','legs') for o in g.obj[k_]];word('last seen: PIZZA',(0,-.15,1.10),.105,mat('ktx',INK),e);light((.6,-1.6,3.2),(0,0,1.6),45,.5,(1,.8,.5));c=S_(((.5,-3.8,1.4),(0,0,1.75)),((.15,-2.5,1.6),(0,0,1.62)),28)
    def u(k,t,T): g.face('joy',0,1,'open');c(k,T)
    return u
# ------------------------------------------------------------------ 3
def sofa(x=0,y=.45,rz=0):
    e=emp((x,y,Z),None,(0,0,rz));m=mat('sof',(.12,.36,.52),.85);n=mat('sof2',(.16,.44,.62),.85);box((0,0,.24),(2.1,.85,.34),m,e,.06);box((0,.36,.62),(2.1,.24,.80),m,e,.08);[box((1.0*d,-.02,.42),(.24,.88,.52),m,e,.07) for d in(-1,1)];[box((.44*d,-.05,.46),(.84,.72,.16),n,e,.06) for d in(-1,1)];return e
def home():
    H=Home();sofa(.35,.25);m=mama((.75,.10,Z));h=hero((-.10,.05,Z));bw=emp((.33,-.42,Z+.62));lathe([(.09,0),(.17,.05),(.20,.17),(.18,.17)],mat('bwl2',(.95,.20,.15),.4),bw,20);[sph((.13*cos(i*2.4)*((i%5)/5+.2),.13*sin(i*2.4)*((i%5)/5+.2),.18+.02*(i%3)),.045,mat('pcn',(1,.93,.72),.9),bw,seg=8) for i in range(16)];c=S_(((-.9,-4.6,1.9),(0,.6,1.39)),((.5,-4.0,1.5),(0,.6,1.32)),26)
    def u(k,t,T):
        for p,o in((m,0),(h,2)): p.sit((1.0,.0),(1.0+.45*abs(sin(T*2.6+o)),-.1));p.r.location.z=Z+.36;p.face('happy',.18*abs(sin(T*8+o)),1);p.look(0,-.3)
        c(k,T)
    return u
def knocks():
    H=Home();h=hero((.55,-1.2,Z),pi+.45);c=S_(((1.35,-4.1,1.5),(-.5,2,1.59)),((-.35,-1.2,1.35),(-1.02,2.4,1.32)),25)
    def u(k,t,T):
        a=max((math.exp(-(t-q)*16) for q in KN if t>=q),default=0);H.door.rotation_euler[2]=0;H.door.location.y=2.44-.05*a;H.pane.rotation_euler=(0,0,0);h.pose((.2,.2),(.2,.2),z=.10*a);c(ease((t-.35)/1.1),T);shk(.5*a*sin(T*60))
    return u
import json,os as _o
try: _J=json.load(open(D+'/out/door/time.json'))['lines'][3];_q=_J['w'][8][1]-.06;KN=[_J['w'][10][1]+.55-_q+.24*i for i in range(3)]
except Exception: KN=[1.1,1.34,1.58]
# ------------------------------------------------------------------ 4 .. 9
def pane1():
    H=Home();m=mama((DX,3.0,Z));h=hero((.15,.9,Z),pi-.75);c=S_(((-.55,-2.6,1.5),(-.65,2.4,1.34)),((-.9,-.7,1.55),(-.95,2.4,1.45)),28)
    def u(k,t,T): m.r.location.z=Z+.08;m.pose((.2,.2),(1.9,.1));say(m,'N',T,'sad','open');h.pose((.2,.2),(.2,.2));c(k,T)
    return u
def porch1():
    s=porch();m=mama((0,.7,.18),pi+.65);c=S_(((-1.2,3.0,1.6),(.3,-1,1.6)),((-1.0,2.6,1.6),(.2,-1,1.6)),27)
    s2=None;m.r.rotation_euler[2]=.35;c=S_(((.9,-3.4,1.3),(0,1,1.65)),((.35,-2.3,1.4),(0,1,1.6)),27)
    def u(k,t,T): shiver(m,T);say(m,'N',T,'sad','open');c(k,T)
    return u
def froze():
    H=Home();h=hero((0,-.9,Z),.0);c=S_(((.3,-4.2,1.4),(0,0,1.49)),((.1,-3.4,1.5),(0,0,1.55)),29)
    def u(k,t,T): h.pose((.12,.12),(.12,.12));h.face('shock',0);h.look(sin(T*3));c(k,T)
    return u
def behind():
    H=Home();h=hero((-.35,-1.1,Z),0);m=mama((.62,.9,Z),-.25);lib.S.camera or lib.cam((0,-5,1.5),(0,0,1.5));c=S_(((-.2,-3.6,1.45),(.05,0,1.44)),((-.9,-3.5,1.45),(.25,0,1.49)),28)
    def u(k,t,T): h.pose((.12,.12),(.12,.12),head=(0,0,.45*ease((k-.45)/.35)));h.face('shock',0);h.look(1.6*ease(k*2));m.pose((.15,.12),(.15,.12),head=(.06,.10,0));m.face('happy',0,1,'open');c(k,T)
    return u
def mom1():
    H=Home();m=mama((.2,.5,Z),0);c=S_(((.2,-2.9,.75),(.2,.4,1.39)),((.2,-1.9,.95),(.2,.4,1.49)),27)
    def u(k,t,T): m.pose((.15,.1),(.15,.1),head=(.04,.26*ease(k*1.5),0));say(m,'M',T,'happy','open');c(k,T)
    return u
def two():
    H=Home();a=mama((DX,3.0,Z));b=mama((1.35,.7,Z),-.3);h=hero((.32,-.5,Z),pi);c=S_(((.55,-4.7,1.9),(.05,1.4,1.19)),((.5,-4.0,1.8),(.05,1.4,1.22)),25)
    def u(k,t,T): a.r.location.z=Z+.08;a.pose((.2,.2),(1.9,.1));a.face('sad',0,1);b.pose((.15,.12),(.15,.12),head=(.04,.12,0));b.face('happy',0,1,'open');h.pose((.15,.15),(.15,.15),head=(0,0,.75*sin(t*4.2)));c(k,T)
    return u
def porch2():
    s=porch();m=mama((0,1.35,.18),pi);b=mat('dkh',(1,.72,.34),.8,emit=.9);c=S_(((1.6,-2.6,1.1),(0,1.6,1.9)),((1.3,-2.2,1.1),(0,1.6,1.9)),26)
    def u(k,t,T): a=abs(sin(T*9));m.pose((2.0+.5*a,.05),(2.0+.5*(1-a),.05),head=(-.12,0,0));c(k,T);shk(.25*a*sin(T*50))
    return u
def porch3():
    s=porch();m=mama((0,.7,.18),0);L=[box((0,0,0),(.24,.02,.16),mat('mlt%d'%i,((.95,.94,.88),(1,.85,.50),(.75,.88,1))[i],.8),m.arm[1],.0,(0,0,.3*i)) for i in range(3)];[setattr(o,'location',(.04*(i-1),-.20,-.55-.04*i)) for i,o in enumerate(L)];c=S_(((-.7,-2.7,1.3),(0,.7,1.62)),((-.35,-2.0,1.4),(0,.7,1.6)),27)
    def u(k,t,T): m.pose((.4,.2),(1.5+.2*sin(T*10),.1),head=(0,.04*sin(T*15),0));say(m,'N',T,'cry','open');m.tear(T,.8);c(k,T)
    return u
def lying():
    H=Home();m=mama((.5,.6,Z),.0);h=hero((-.7,-1.0,Z),pi+.5);c=S_(((-1.3,-3.6,1.4),(.2,.5,1.49)),((-.9,-2.9,1.4),(.3,.5,1.52)),27)
    def u(k,t,T): m.pose((.15,.1),(.15,.1),head=(.05,-.16,0));say(m,'M',T,'neutral','open');h.pose((.15,.15),(.15,.15));c(k,T)
    return u
def come():
    H=Home();m=mama((.1,.6,Z),.0);c=S_(((.0,-2.7,1.1),(.1,.6,1.44)),((.05,-1.9,1.25),(.1,.6,1.49)),25)
    def u(k,t,T): q=ease(k*1.6);m.pose((1.45*q,-.08),(1.45*q,-.08),head=(.08,.0,.0),lean=(.10*q,0,0));say(m,'M',T,'happy','open');m.r.location.y=.6-.35*k;c(k,T)
    return u
# ------------------------------------------------------------------ 10 .. 16
def midnight():
    H=Home();c=S_(((-1.7,-.6,2.0),(-2.1,2.4,2.20)),((-2.0,1.05,2.2),(-2.15,2.4,2.25)),28)
    def u(k,t,T): H.time(11.985);H.sec.rotation_euler[1]=int(t*2)*.105;c(k,T)
    return u
def minute():
    H=Home();a=mama((DX,3.0,Z));b=mama((1.5,.6,Z),-.4);h=hero((.1,-1.3,Z),0);c=S_(((0,-4.6,1.7),(0,.6,1.69)),((0,-3.9,1.6),(0,.6,1.62)),25)
    def u(k,t,T): H.time(11.985);H.sec.rotation_euler[1]=int(t*3)*.105;a.r.location.z=Z+.08;a.pose((.2,.2),(1.9,.1));a.face('sad',0,1);b.pose((1.2,-.05),(1.2,-.05));b.face('happy',0,1,'open');h.pose((2.45,-.35),(2.45,-.35),head=(0,.08*sin(T*22),0));h.arm[0].rotation_euler=(-2.5,0,.75);h.arm[1].rotation_euler=(-2.5,0,-.75);h.face('shock',0);c(k,T)
    return u
def asked():
    H=Home();h=hero((0,-1.0,Z),0);c=S_(((.6,-3.6,1.5),(0,-.6,1.44)),((.3,-3.0,1.5),(0,-.6,1.49)),28)
    def u(k,t,T): h.pose((.2,.15),(.2,.15));h.arm[1].rotation_euler=(-2.05,0,-.70);h.h.rotation_euler=(0,.12,0);h.face('neutral',0,1);h.look(sin(T*2.2),.7);c(k,T)
    return u
def light_off():
    H=Home();h=hero((.0,-1.2,Z),0);a=mama((DX,3.0,Z));b=mama((1.35,.8,Z),-.35);c=S_(((-.25,-4.5,1.45),(-.05,0,1.29)),((-.1,-3.8,1.5),(-.05,0,1.32)),27)
    def u(k,t,T): h.pose((.3,.2),(1.3,.3+.2*sin(T*6)),head=(0,0,.35*sin(T*2.4)));say(h,'K',T,'neutral');h.look(1.4*sin(T*2.4));a.r.location.z=Z+.08;a.face('sad',0,1);b.pose((.15,.1),(.15,.1));b.face('happy',0,1,'open');c(k,T)
    return u
def night1():
    s=porch();m=mama((0,.7,.18),.1);c=S_(((.5,-2.5,1.4),(0,.7,1.62)),((.25,-1.9,1.45),(0,.7,1.62)),27)
    def u(k,t,T): m.pose((1.0,-.3),(1.0,-.3),head=(0,.08,0));say(m,'N',T,'sad','open');c(k,T)
    return u
def night2():
    H=Home();m=mama((.2,.5,Z),-.1);c=S_(((-.5,-2.7,1.35),(.2,.5,1.46)),((-.2,-1.9,1.45),(.2,.5,1.49)),27)
    def u(k,t,T): m.pose((.15,.1),(.15,.1),head=(0,-.08,0));say(m,'M',T,'happy','open');c(k,T)
    return u
def both():
    H=Home();h=hero((0,-1.0,Z),0);c=S_(((0,-3.7,1.5),(0,-.6,1.49)),((0,-2.9,1.55),(0,-.6,1.55)),28)
    def u(k,t,T): h.pose((.12,.12),(.12,.12));h.face('shock',0,1,'open',1.1);c(k,T)
    return u
def tenleft():
    H=Home();c=S_(((-1.2,-1.6,1.4),(-1.85,2.4,2.05)),((-1.9,.4,2.0),(-2.12,2.4,2.22)),28)
    def u(k,t,T): H.time(11.995);H.sec.rotation_euler[1]=-1.05+int(t*3)*.105;c(k,T)
    return u
def idea():
    H=Home();h=hero((0,-1.0,Z),0);b=emp((0,-1.0,2.62));g=mat('blb',(1,.85,.25),.3,emit=5);sph((0,0,.1),.16,g,b,seg=20);cyl((0,0,-.08),.075,.14,mat('lp2',(.03,.05,.07),.4),b,v=14);c=S_(((.2,-3.9,1.5),(0,-.6,1.74)),((.05,-3.0,1.5),(0,-.6,1.72)),27)
    def u(k,t,T): q=back((k-.35)/.2);b.scale=(max(.001,q),)*3;h.pose((.2,.2),(.2+2.3*max(0,q),.1));h.face('joy' if k>.35 else 'neutral',0,1,'open');h.look(0,1);c(k,T)
    return u
# ------------------------------------------------------------------ 17 .. 22
def vase():
    H=Home();h=hero((.35,.75,Z),-.25);c=S_(((.2,-2.7,1.5),(.75,1.2,1.39)),((.45,-1.9,1.5),(.7,1.2,1.37)),27)
    def u(k,t,T): h.pose((.15,.15),(.6,1.1),head=(0,-.08,0));say(h,'K',T,'happy','open');h.look(1.2*(1 if k<.6 else -1));c(k,T)
    return u
def okay():
    H=Home();m=mama((.2,.5,Z),0);h=hero((-.95,-.9,Z),pi+.6);c=S_(((.1,-3.3,1.2),(.1,.5,1.49)),((.15,-2.0,1.35),(.2,.5,1.52)),26)
    def u(k,t,T): m.pose((.5,.25),(.5,.25),head=(.0,.20*ease(k*1.3),0));say(m,'M',T,'happy','open');h.pose((.15,.15),(.15,.15));c(k,T)
    return u
def what():
    s=porch();m=mama((0,.8,.18),0);c=S_(((.2,-2.3,1.1),(0,.8,1.55)),((.05,-1.5,1.2),(0,.8,1.62)),24)
    def u(k,t,T): e=tk('N',T);m.pose((.2,1.0),(.2,1.0),head=(.10,.05*sin(T*50),0),lean=(.14,0,0));m.face('angry',max(.3,e),1);c(ease(k*3),T);shk(.5*e*sin(T*55))
    return u
def thatmom():
    H=Home();h=hero((-.2,-.7,Z),0);a=mama((DX,3.0,Z));c=S_(((.2,-3.9,1.4),(-.3,.4,1.54)),((.1,-3.2,1.4),(-.3,.4,1.62)),26)
    def u(k,t,T): a.r.location.z=Z+.08;a.face('angry',0,1);b=abs(sin(T*8));h.pose((.2,2.2+.3*b),(.2,2.2+.3*b),z=.14*b);say(h,'K',T,'joy','open');c(k,T)
    return u
def opens():
    H=Home();h=hero((-.10,1.55,Z),pi/2-.2);m=mama((DX,4.4,Z));b=mama((1.75,-.1,Z),pi-.6);c=S_(((.9,-3.6,1.7),(-.7,2,1.54)),((.5,-3.2,1.6),(-.5,1,1.52)),26);light((-1.05,4.2,2.6),(-1,2,.3),70,.6,(.55,.72,1))
    def u(k,t,T): H.door.rotation_euler[2]=-1.75*ease((t-.15)/.45);q=ease((t-.65)/.9);m.r.location=(lerp(DX,-.95,q),lerp(4.4,-.1,q),Z);run(m,T,3.,.8) if q<.98 else m.pose((.3,.5),(.3,.5));m.face('cry',.3,1,'open');h.pose((.3,.3),(1.2,.2));h.face('shock',0);b.pose((.12,.1),(.12,.1));c(k,T)
    return u
def smiled():
    H=Home();H.door.rotation_euler[2]=-1.75;m=mama((DX+.1,1.7,Z),0);c=S_(((-.4,-2.2,1.35),(-.9,1.7,1.44)),((-.75,-.75,1.5),(-.95,1.7,1.52)),28)
    def u(k,t,T):
        m.pose((.10,.08),(.10,.08),head=(.06,.34*ease((k-.3)/.4),0));m.face('happy',0,1,'open',1.0+.16*ease((k-.3)/.3));grin(m,ease((k-.35)/.35));c(k,T)
    return u
def dark():
    s=Street('night',cars=False,park=False,bunt=False);m=mama((0,0,0),pi);t_=thing((0,0,0),pi,1.75);c=S_(((.6,-5.0,1.4),(0,6,2.4)),((.3,-4.4,1.4),(0,8,2.6)),26);L=light((0,7,6),(0,7,0),420,.5,(1,.78,.45),'SPOT',.8)
    def u(k,t,T):
        y=1+5.2*t;q=k>.52;[setattr(p.r,'location',(0,y,0)) for p in(m,t_)];m.r.scale=((.001,)*3 if q else (1.03,1.03,1.03+.9*ease((k-.35)/.17)));t_.r.scale=(.72,.72,1.9) if q else (.001,)*3;m.walk(T,1.1,.4);t_.walk(T,.9,.35);c(k,T);L.data.energy=420 if int(T*9)%6 else 60
    return u
def hug():
    H=Home();sofa(.2,.5);m=mama((.52,.28,Z),-.35);h=hero((-.12,.20,Z),.45);c=S_(((-.8,-3.9,1.7),(.2,.4,1.24)),((.1,-3.1,1.5),(.2,.4,1.22)),27)
    def u(k,t,T): m.sit((1.0,-.2),(1.0,.1),(0,.16,.1));m.arm[0].rotation_euler=(-1.2,0,-.5);h.sit((1.0,.0),(.6,.1),(0,-.22,0));[setattr(p.r.location,'z',Z+.36) for p in(m,h)];m.face('happy',0,1,'shut');h.face('happy',0,1,'shut');c(k,T)
    return u
def safe():
    s=Street('dusk',cars=True,people=4,bunt=True);c=S_(((-3,-26,8),(0,20,7)),((-1.5,-24,9.5),(0,20,7.6)),25)
    def u(k,t,T): s(T);c(k,T)
    return u
# ------------------------------------------------------------------ 23 .. 26
def breakfast(rz=0):
    e=emp((0,-.55,Z));w=mat('sbd2',(.55,.29,.13),.6);box((0,0,.74),(1.9,.85,.07),w,e,.03);[box((.82*a,.32*b,.36),(.09,.09,.72),w,e,.01) for a in(-1,1) for b in(-1,1)];cyl((-.35,-.05,.79),.24,.02,mat('ktwb',(.95,.95,.92),.5),e);pk=mat('pck',(.92,.60,.24),.8);[cyl((-.35+.01*(i%2),-.05,.82+.045*i),.185,.04,pk,e,bev=.012) for i in range(5)];box((-.35,-.05,1.05),(.08,.08,.04),mat('but',(1,.86,.35),.5),e,.01);cyl((.40,.0,.86),.07,.18,mat('gls',(1,.60,.12),.2),e);return e
def pancakes():
    H=Home('day');breakfast();h=hero((-.35,.35,Z));m=mama((.85,1.35,Z),pi-.2);H.time(8.2);c=S_(((.9,-4.2,1.8),(.1,.6,1.29)),((.3,-3.5,1.6),(.1,.6,1.27)),26);pn=emp((0,-.24,-.60),m.arm[1])
    def u(k,t,T): h.sit((1.3,.0),(1.4+.3*sin(T*8),-.1));h.r.location.z=Z+.36;h.face('joy',.25*abs(sin(T*8)),1,'open');h.look(0,-1);m.pose((.4,.1),(1.2+.2*sin(T*5),.1),head=(0,.08*sin(T*3),0));c(k,T)
    return u
def back_():
    H=Home('day');m=mama((.2,1.2,Z),pi);c=S_(((.6,-1.8,1.5),(.2,1.2,1.49)),((.3,-1.1,1.55),(.2,1.2,1.55)),27)
    def u(k,t,T): m.r.rotation_euler[2]=pi-1.2*ease((k-.4)/.6);m.pose((.2,.1),(.2,.1));m.face('happy',0,1,'open');c(k,T)
    return u
def morning():
    H=Home('day');m=mama((.2,1.2,Z),0);c=S_(((.2,-1.7,1.5),(.2,1.2,1.49)),((.2,-.75,1.6),(.2,1.2,1.57)),27)
    def u(k,t,T): m.pose((.12,.08),(.12,.08),head=(.04,.24*ease(k*1.2),0));say(m,'N',T,'happy','open');c(k,T)
    return u
def never():
    H=Home('day');breakfast();h=hero((-.35,.35,Z));m=mama((.55,1.45,Z),.1);c=S_(((-.6,-3.2,1.35),(-.15,.4,1.29)),((-.45,-2.4,1.4),(-.1,.4,1.37)),27)
    def u(k,t,T): h.sit((1.2,.0),(1.2,.0));h.r.location.z=Z+.36;h.face('shock' if k>.4 else 'happy',0,1,'open',1.+.12*ease((k-.4)/.1));h.look(1.5*ease((k-.6)/.2));m.pose((.12,.08),(.12,.08),head=(.05,.20,0));m.face('happy',0,1,'open');c(k,T)
    return u
def fork():
    H=Home('day');m=mama((.2,.9,Z),0);i=mat('shw',(.02,.015,.03),1.);t_=thing((1.75,2.30,Z),0,1.55);t_.r.scale=(.95,.02,1.55);c=S_(((-.3,-2.9,1.3),(.55,1.2,1.59)),((-.1,-2.3,1.3),(.65,1.2,1.67)),26)
    def u(k,t,T): q=ease((k-.25)/.4);t_.r.location.z=Z-2.9*(1-q);t_.pose((.1,.5),(.1,.5),head=(0,.24,0));m.pose((.12,.08),(.12,.08),head=(.05,.24,0));m.face('happy',0,1,'open');grin(m,.5*q);c(k,T)
    return u
def who():
    H=Home('day');m=mama((.0,.6,Z),0);c=S_(((0,-2.0,1.45),(0,.6,1.50)),((0,-.62,1.60),(0,.6,1.57)),27)
    def u(k,t,T): q=ease((k-.35)/.35);m.pose((.10,.08),(.10,.08),head=(.05,.38*q,0));m.face('happy',0,1,'open',1.+.20*q);grin(m,q);c(k,T)
    return u
