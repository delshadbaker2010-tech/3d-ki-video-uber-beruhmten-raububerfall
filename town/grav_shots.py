"""shots of "grav" """
import math,town
from town import *
from forget_shots import ENV,tk,S_,say,bounce
KEEP=('open_','umb','umbopen','nobody','cars','cowfly','signc','fall','cloudup','letterc','bird','shoe','cowfall','over','townsky','flowers','slow','lands','milk','rule2','milkcloud','dong_','swimcow')
STILL=('letterc','milk')
SH=[(0,0,'open_'),(0,5,'over'),(1,0,'cars'),(1,2,'cowfly'),(1,4,'gregfly'),(2,0,'gregup'),(3,0,'rule'),(4,0,'signc'),(5,0,'fall'),(6,0,'gpwait'),(7,0,'young'),(8,0,'flew'),(8,5,'cloudup'),(9,0,'never'),(10,0,'last'),(11,0,'jump'),(12,0,'swimroof'),(12,5,'swimcow'),(12,8,'teachfly'),(13,0,'homework'),(14,0,'there'),(14,4,'letterc'),
(15,0,'wrong'),(16,0,'bird'),(17,0,'shoe'),(17,3,'cowfall'),(18,0,'early'),(19,0,'townsky'),(20,0,'scream'),(20,2,'nobody'),(21,0,'tobell'),(21,6,'headhit'),(22,0,'dong_'),(23,0,'umb'),(23,1,'umbopen'),(24,0,'flowers'),(25,0,'lands'),(25,2,'except_'),(26,0,'slow'),(26,5,'slow2'),(27,0,'reading'),(28,0,'ask'),(29,0,'says'),(29,5,'milk'),(30,0,'rule2'),(30,6,'bring'),(31,0,'again'),(31,5,'milkcloud')]
CAPY=dict(signc=1560,rule2=1560,letterc=1560,milk=1600)
H=15.;Y=-12.                                                     # the middle of the sky set
def A(x,y,z=0): return (x,Y+y,H+z)
def cow(loc=(0,0,0),rz=0,s=1.):
    e=emp(loc,None,(0,0,rz));e.scale=(s,)*3;w=mat('cow',WHITE,.8);b=mat('cowb',(.06,.05,.06),.8);p=mat('cowp',(.95,.55,.50),.7);box((0,.1,.75),(.62,1.15,.62),w,e,.10);box((.28,.30,.85),(.10,.40,.34),b,e,.04);box((-.28,-.05,.70),(.10,.42,.36),b,e,.04);box((.05,.05,1.05),(.36,.34,.06),b,e,.03)
    [box((.20*d,.1+.40*q,.24),(.17,.17,.48),w,e,.04) for d in(-1,1) for q in(-1,1)];[box((.20*d,.1+.40*q,.05),(.19,.19,.12),b,e,.03) for d in(-1,1) for q in(-1,1)]
    h=emp((0,-.62,1.10),e);box((0,0,0),(.48,.36,.46),w,h,.08);box((0,-.18,-.12),(.42,.14,.20),p,h,.05);[sph((.09*d,-.26,-.10),(.03,.02,.035),b,h,seg=10) for d in(-1,1)];[sph((.13*d,-.19,.08),(.045,.02,.065),mat('cowe',INK),h,seg=14) for d in(-1,1)];[sph((.14*d,-.21,.105),(.014,.008,.02),mat('cowg',(.95,.95,.95),emit=.4),h,seg=8) for d in(-1,1)];[box((.31*d,.04,.10),(.18,.08,.12),b,h,.04,(0,.3*d,0)) for d in(-1,1)];[cyl((.15*d,.04,.29),.045,.16,mat('cowh',(.85,.75,.55)),h,(0,.3*d,0),10,.015) for d in(-1,1)];e['h']=0;e_=(e,h);return e_
def umbrella(p,i=0,z=-.42,on=1.,r=.80):
    """held in a hand; the stick goes on along the arm"""
    c=((.92,.12,.10),(1,.74,.08),(.10,.42,.88),(.16,.66,.34),(.92,.34,.62),(.55,.28,.80))[i%6];e=emp((0,0,z),p);tube([(0,0,.12),(0,0,-.5),(0,0,-1.38)],.018,mat('ust',(.30,.16,.07),.6),e);k=emp((0,0,-1.25),e);cyl((0,0,0),r,.36,mat('um%d'%(i%6),c,.7),k,(pi,0,0),10,.03);cyl((0,0,.17),r*1.01,.05,mat('umr',WHITE,.8),k,(pi,0,0),10,r*.94);sph((0,0,-.20),.05,mat('ust'),k,seg=10);return k
def letter(p=None,loc=(0,0,0),rot=(0,0,0),s=1.,open_=False):
    e=emp(loc,p,rot);e.scale=(s,)*3;w=mat('let2',(.95,.74,.42),.8,emit=.10);box((0,0,0),(.42,.02,.30) if not open_ else (.46,.015,.60),w,e,.005);q=mat('letl',(.72,.62,.48),.8);m=mat('hrt',(.92,.06,.12),.5,emit=.25)
    if not open_:
        for d in(-1,1): box((.10*d,-.012,.055),(.235,.006,.012),q,e,0,(0,.55*d,0))
        sph((-.028,-.02,.01),(.036,.012,.036),m,e,seg=14);sph((.028,-.02,.01),(.036,.012,.036),m,e,seg=14);box((0,-.02,-.014),(.052,.02,.052),m,e,.004,(0,pi/4,0))
    return e
def puff(x,y,z,s=1.,c=(.97,.97,.98)): m=mat('cloud'+str(c[0]),c,.9,emit=.25);[box((x+dx*s,y+dy*s,z+dz*s),(w*s,d*s,h*s),m,None,.20*s) for dx,dy,dz,w,d,h in((0,0,-.30,2.6,1.5,.60),(-.9,.2,-.12,.9,.9,.62),(.95,.25,-.10,.8,.8,.58),(0,.65,.10,1.4,.6,.70))]
def belltower(x,y,z=0,h=3.):
    st=mat('bst',(.56,.44,.34),.9);wd=mat('bwd',(.42,.20,.09),.8);box((x,y,z+h/2),(1.5,1.5,h),st,None,.06);[box((x+.62*a,y+.62*b,z+h+.75),(.18,.18,1.5),wd,None,.02) for a in(-1,1) for b in(-1,1)];cyl((x,y,z+h+1.95),1.35,.95,mat('brf',(.86,.20,.10),.8),None,(0,0,pi/4),4,.04);box((x,y,z+h+1.42),(1.4,.14,.14),wd,None,.02)
    e=emp((x,y,z+h+1.36));g=mat('bgold',(1,.60,.10),.22,1);cyl((0,0,-.42),.46,.60,g,e,r2=.24);cyl((0,0,-.74),.55,.10,g,e,r2=.47);sph((0,0,-.14),.25,g,e,seg=20);sph((0,0,-.84),.11,mat('bcl',(.20,.12,.06),.5),e,seg=16);return e
def board_(l,x=0,y=.25,z=0,w=2.2,h=1.45,s=.27,e=None):
    e=e or emp((x,y,z));wd=mat('sgw',(.62,.32,.12),.8);fr=mat('sgf',(.36,.17,.06),.8);[box((d*(w/2-.12),.06,.55),(.13,.13,1.9),fr,e,.02) for d in(-1,1)];box((0,0,1.35),(w,.10,h),wd,e,.03);[box((0,-.055,1.35-h/2+h*(i+.5)/3),(w-.06,.01,.012),fr,e,0) for i in(0,1)]
    for i,t in enumerate(l): word(t,(0,-.075,1.35+(len(l)-1)*s*.62-i*s*1.24),s,mat('sgt',(1,.93,.72),.7,emit=.35),e)
    return e
def swim(p,T,lean=.75,ph=0.):
    q=T*5+ph;a=.5+.5*sin(q);p.pose((2.5*a+.2,.3+1.0*(1-a)),(2.5*a+.2,.3+1.0*(1-a)),.45*sin(q*1.3),-.45*sin(q*1.3),head=(-lean*.75,0,0));p.r.rotation_euler=(lean,.06*sin(T*1.7+ph),p.rz)
def hover(p,T,i=0,a=1.,m='joy'):
    x=p.x0;p.r.location=(x.x+.10*a*sin(T*.9+i),x.y,x.z+.20*a*sin(T*1.3+i*1.7));p.r.rotation_euler=(.25*a*sin(T*.8+i*2),.35*a*sin(T*.7+i*1.3),p.rz+.3*a*sin(T*.5+i));p.pose((.5+.4*sin(T*3+i),1.2+.5*sin(T*2.6+i)),(.5+.4*sin(T*3.1+i),1.2-.5*sin(T*2.3+i)),.4*sin(T*2.2+i),-.4*sin(T*2.2+i));p.face(m,.35*bounce(T+i*.3,1.5),p.idle(T))
def sky(mood='day',front=True):
    """high above the town; everything floats"""
    square(mood,front=front);light((A(0,-4.5,2.2)),A(0,0,1.),70,2.6,(1,.88,.76) if mood=='day' else (1,.72,.55));puff(-3.4,Y+4.5,H-.6,.8,CL(mood));puff(4.0,Y+6.5,H+1.8,1.,CL(mood));puff(-5.5,Y+10,H+3.4,1.3,CL(mood))
def CL(mood): return (.97,.97,.98) if mood=='day' else (1,.62,.50)
def red(): tone((.40,.06,.10),.85,(1,.36,.12))
def junk(L,seed=5):
    """floating things: car, cow, chair ... L: positions"""
    r=random.Random(seed);O=[]
    for i,(x,y,z) in enumerate(L):
        if i%4==0: e=emp((x,y,z));me=one(lambda:car(i//4));o=put(me,0,0,-.4);o.parent=e
        elif i%4==1: e=emp((x,y,z));c=cow((0,0,-.7))[0];c.parent=e
        elif i%4==2: e=emp((x,y,z));c=chair(0,0);c.parent=e;c.location.z=-.4
        else: e=emp((x,y,z));mug_=mug(e,(0,0,0));mug_.scale=(2.2,)*3
        e.rotation_euler=(r.uniform(-.5,.5),r.uniform(-.5,.5),r.uniform(-1.5,1.5));O.append((e,Vector((x,y,z)),Vector(e.rotation_euler),r.random()*6))
    def u(T,fall=0.):
        for e,p,q,h in O: e.location=p+Vector((.12*sin(T*.7+h),0,.22*sin(T*1.1+h)-fall));e.rotation_euler=(q.x+.3*sin(T*.6+h),q.y+.3*sin(T*.5+h),q.z+.35*T)
    return u
def open_():
    square();h=captain();X=[folk(0,(-1.05,1.1,0),.1),folk(1,(1.05,1.1,0),-.1),folk(4,(-1.9,2.2,0),.2),folk(2,(1.7,2.3,0),-.2)];J=junk([(-2.4,3.2,.45),(2.0,3.4,.7),(-.6,2.4,.4),(.7,1.5,.8)]);c=S_(((-.4,-3.7,.8),(0,0,1.15)),((.1,-4.6,.6),(0,0,1.95)),32)
    def u(k,t,T):
        a=ease((T-.95)/.8);J(T,-1.7*a);h.r.location.z=1.05*a;h.r.rotation_euler=(.12*a*sin(T*2),.22*a*sin(T*1.8),0);h.pose((.4,1.5+.4*sin(T*6)),(.4,1.5-.4*sin(T*6)),.4*a*sin(T*4),-.4*a*sin(T*4));say(h,'K',T,'shock' if a<.6 else 'joy')
        for i,p in enumerate(X): hover(p,T,i,a,'shock' if a<.5 else 'joy');p.r.location.z=(.7+.45*(i%3))*a*1.4+.15*a*sin(T*1.3+i)
        c(k,T)
    return u
def over():
    square(front=True);r=random.Random(9);X=[folk(i%7,(r.uniform(-2.2,2.2),-14.+1.7*i,3.+r.uniform(0,5)),r.uniform(-1,1)) for i in range(10)];J=junk([(r.uniform(-3,3),-17+1.6*i,2.5+r.uniform(0,5.5)) for i in range(13)]);c=S_(((0,-27,12.5),(0,-6,3.4)),((1.2,-21,9.5),(0,-3,4.6)),32)
    def u(k,t,T): J(T,-1.2*k);[hover(p,T,i) for i,p in enumerate(X)];c(k,T)
    return u
def cars():
    square();e=[emp((x,y,z),None,(.15*(-1)**i,.2,-pi/2+.25*i)) for i,(x,y,z) in enumerate(((.05,.8,1.3),(1.7,3.0,2.9),(-1.7,3.4,3.3)))];[setattr(put(one(lambda:car(i)),0,0,-.4,0,1.15),'parent',q) for i,q in enumerate(e)];p=folk(2,(0,0,-.1));p.r.parent=e[0];p.r.location=(0,-.15,.25);p.r.rotation_euler=(0,0,pi/2);c=S_(((.2,-4.6,.5),(0,0,1.75)),((-.2,-4.2,.6),(0,0,1.85)),28)
    def u(k,t,T): 
        for i,q in enumerate(e): q.location.x+=0;q.location.z=(1.3,2.9,3.3)[i]+.15*sin(T*2+i);q.rotation_euler=(.14*sin(T*1.8+i),.16*sin(T*1.4+i),-pi/2+.3*k-.2*i)
        p.sit((1.4,.1),(1.4,.1));p.face('shock',.6);c(k,T)
    return u
def cowfly():
    square();e,h=cow((0,.2,.9),.5,1.);h2=cow((-1.4,2.6,2.4),-.6,1.)[0];c=S_(((.2,-4.2,.7),(.05,0,1.6)),((-.1,-3.7,.8),(.08,0,1.75)),30)
    def u(k,t,T): e.location.z=.8+.4*k+.08*sin(T*3);e.rotation_euler=(.25*sin(T*2),.35*sin(T*1.7),.45+.25*k);h.rotation_euler=(.2*sin(T*7),0,.2*sin(T*4));h2.rotation_euler=(.4*T,.3,-.6);c(k,T)
    return u
def gregfly():
    square();g=greg((0,0,1.1));c=S_(((.2,-3.8,.9),(0,0,1.9)),((0,-3.2,1.0),(0,0,2.05)),36)
    def u(k,t,T): hover(g,T);g.r.location.z=2.9;g.r.rotation_euler=(0,pi+.35*sin(T*2.4),0);g.face('shock',.3);c(k,T)
    return u
def gregup():
    sky();g=greg(A(0,0,2.2));c=S_((A(.2,-3.2,1.6),A(0,0,1.45)),(A(0,-2.6,1.5),A(0,0,1.45)),36)
    def u(k,t,T): g.pose((.3,1.+.6*sin(T*7)),(.3,1.-.6*sin(T*7)),.5*sin(T*6),-.5*sin(T*6));g.r.rotation_euler=(.1*sin(T*3),pi+.25*sin(T*3),0);say(g,'R',T,'shock');g.look(sin(T*5));c(k,T)
    return u
def rule():
    square();b=belltower(1.35,2.0,0,2.2);h=captain((-.45,0,0),.1);J=junk([(-2.,2.6,2.6),(-.6,3.0,3.4)]);c=S_(((-.3,-3.9,.9),(.15,.3,1.75)),((-.2,-3.5,1.0),(.05,.3,1.6)),32)
    def u(k,t,T): J(T);h.pose((.1,.1),(1.0+.3*sin(T*6),.2),head=(0,0,.05*sin(T*3)));say(h,'K',T,'neutral');b.rotation_euler=(.1*sin(T*3),0,0);c(k,T)
    return u
def signc():
    square();b=belltower(0,2.6,0,1.9);board_(['WHEN THE BELL','RINGS:','GET DOWN!'],0,-.1,-.25,2.35,1.35,.225);c=S_(((0,-4.4,1.2),(0,0,1.75)),((0,-3.8,1.2),(0,0,1.62)),32)
    def u(k,t,T): b.rotation_euler=(.55*sin(T*7),0,0);c(k,T)
    return u
def fall():
    square();p=folk(2,(-.55,.1,0),.1);g=greg((.75,.4,0),-.1);J=junk([(-1.7,2.4,.45),(1.9,2.2,.7),(0,2.9,.4),(.1,1.5,.2)]);D=[Dust((x,y,0),26,(.7,.4,.3),(.85,.72,.55),4+i) for i,(x,y) in enumerate(((-.55,.1),(.75,.4),(0,2.4)))];c=S_(((0,-4.4,.7),(0,0,1.6)),((0,-3.9,.8),(0,0,1.0)),34)
    def u(k,t,T):
        f=max(0,(k-.34)/.24);z=2.6*max(0,1-f*f);J(T*(f<1) ,-z)
        for i,q in enumerate((p,g)): hover(q,T,i,1. if f<1 else 0,'shock');q.r.location.z=q.r.location.z+z if f<1 else -.05;q.r.rotation_euler=(0,0,q.rz) if f>=1 and i==0 else (pi/2*(f>=1)*.95,0,q.rz) if f>=1 else tuple(q.r.rotation_euler)
        if f>=1: g.r.location=(.75,.9,.18);p.sit((.3,1.),(.3,1.));p.face('shock',.5);g.pose((0,1.5),(0,1.5));g.face('sad')
        [d(T,2.4*max(0,1-abs(f-1.35)*1.1)) for d in D];c(k,T)
    return u
def gpwait():
    square();bench(.35);g=grandpa((.35,.22,.02),.05);h=captain((-.45,.22,.02),-.1);c=S_(((-.6,-3.9,1.0),(0,0,1.10)),((-.1,-3.5,1.1),(0,0,1.15)),34)
    def u(k,t,T): g.sit((.6,.05),(.6,.05),head=(-.30,0,.05*sin(T)));g.face('happy',0,g.idle(T));g.look(0,1);h.sit((.5,.05),(.5,.05),head=(-.1,0,-.35));say(h,'K',T,'happy');c(k,T)
    return u
def yg(loc,rz=0): return grandpa(loc,rz,hair=(.16,.08,.04),beard=None,glasses=False,cut='mop')
def ygm(loc,rz=0): return mom(loc,rz,top=(.92,.30,.42),hair=(.75,.45,.12),skirt=(.95,.92,.86))
def young():
    square('dusk');a=yg((-.55,0,0),.85);b=ygm((.55,0,0),-.85);l=letter(b.arm[0],(0,-.10,-.52),(1.5,0,0),.9);D=Dust((0,0,.3),30,(1.2,.4,1.2),(1,.55,.65),6);c=S_(((.6,-4.0,1.2),(0,0,1.18)),((-.2,-3.4,1.2),(0,0,1.22)),36)
    def u(k,t,T): b.pose((1.45,-.05),(.1,.1),head=(.04,0,0));b.face('happy',0,b.idle(T));a.pose((.1,.1),(1.4*ease(k*2.5-.8),-.05),head=(.05,0,0));a.face('joy' if k>.45 else 'happy',0,a.idle(T));D(T,.8);c(k,T)
    return u
def flew():
    square('dusk');a=yg((-.1,0,0),0);l=letter(None,(.3,-.3,1.4),(0,0,0),1.5);c=S_(((0,-4.3,.8),(0,0,1.5)),((.1,-4.6,.6),(0,0,2.3)),34)
    def u(k,t,T): z=1.5+2.0*k**1.4;l.location=(.35+.35*sin(T*2.6),-.3,z);l.rotation_euler=(.3*sin(T*5),.6*sin(T*3.3),.5*sin(T*4));a.pose((.2,2.7+.2*sin(T*9)),(.2,2.7-.2*sin(T*9)),head=(-.45,0,0),z=.22*bounce(T,1.8));a.face('shock',.5);a.look(0,1);c(k,T)
    return u
def cloudup():
    sky('dusk');puff(0,Y+.4,H+1.0,.75,CL('dusk'));l=letter(None,A(0,0,1.6),(0,0,0),1.2);c=S_((A(-.6,-4.6,-.3),A(0,0,.9)),(A(.2,-3.6,.7),A(0,0,1.2)),34)
    def u(k,t,T): q=ease(k*1.5);l.location=A(.9*(1-q),-.5,-.6+2.10*back(q)-.20);l.rotation_euler=(-.1,.8*(1-q)+.1,.6*(1-q));c(k,T)
    return u
def never():
    square('dusk');bench(.35);g=grandpa((0,.22,.02));c=S_(((0,-3.4,1.05),(0,0,1.18)),((0,-2.6,1.1),(0,0,1.25)),36)
    def u(k,t,T): g.sit((.5,.05),(.5,.05),head=(-.25+.45*ease(k*2.2-.8),0,0));g.face('sad',0,.7);g.look(0,1-2*ease(k*2.2-.8));c(k,T)
    return u
def last():
    square();g=grandpa((.42,0,0),-.45);h=captain((-.55,-.05,0),.5);J=junk([(-1.6,2.8,2.4),(1.7,3.0,2.9),(.1,3.4,3.3)]);c=S_(((-.5,-3.7,1.1),(0,0,1.18)),((-.2,-3.1,1.15),(.1,0,1.25)),36)
    def u(k,t,T): J(T);say(g,'G',T,'sad');g.pose((.9 if k>.45 else .2,-.1),(.1,.1),head=(.05,0,.05*sin(T*2)));h.pose((.1,.1),(1.0*ease(k*3-1.6),-.1),head=(-.1,0,0));h.face('sad' if k<.7 else 'happy',0,h.idle(T));c(k,T)
    return u
def jump():
    square();g=grandpa((.5,.1,0));h=captain((-.45,0,0));D=Dust((0,0,0),40,(.8,.4,.3),(.9,.8,.6),3);c=S_(((0,-3.6,.45),(0,0,1.1)),((0,-3.9,.35),(0,0,2.7)),30)
    def u(k,t,T):
        c0=ease(k*4);f=ease((k-.25)/.75);z=2.6*f**1.2
        for i,p in enumerate((g,h)): p.pose((.4*(1-f)+2.6*f,.3),(.4*(1-f)+2.6*f,.3),-.3*f,.35*f,z=0,sq=.22*c0*(1-min(1,f*5)));p.r.location.z=z*(1-.1*i)
        g.face('joy',.7);say(h,'K',T,'joy');D(T,2*max(0,1-abs(k-.35)*3));c(k,T)
    return u
def swimroof():
    sky();g=grandpa(A(.62,.5,-.2),-.1);h=captain(A(-.45,0,-.1),.1);J=junk([A(-2.2,3.4,-.6),A(2.3,3.2,1.6)]);c=S_((A(.5,-4.4,2.6),A(0,.2,.6)),(A(-.2,-3.9,2.0),A(0,.2,.75)),34)
    def u(k,t,T): J(T);swim(g,T,.8,1.);swim(h,T,.8);g.face('joy',.3,g.idle(T));say(h,'K',T,'joy');[setattr(p.r.location,'z',p.x0.z+.25*k+.06*sin(T*5+i)) for i,p in enumerate((g,h))];c(k,T)
    return u
def swimcow():
    sky();e,hh=cow(A(.75,.3,.15),-.5,1.);h=captain(A(-.55,0,0),.5);c=S_((A(.1,-3.9,1.5),A(0,0,.9)),(A(-.2,-3.4,1.4),A(0,0,.95)),36)
    def u(k,t,T): swim(h,T,.55);say(h,'K',T,'shock');h.look(.8);e.rotation_euler=(.2*sin(T*2),.25*sin(T*1.5),-.5+.3*k);hh.rotation_euler=(0,0,-.4+.2*sin(T*5));c(k,T)
    return u
def tch(loc,rz=0): return folk(1,loc,rz,glasses=True)
def book(p,loc,rot=(0,0,0)): e=emp(loc,p,rot);box((0,0,0),(.40,.10,.52),mat('bk',(.10,.35,.70),.7),e,.02);box((0,-.055,.0),(.34,.01,.46),mat('bkl',(.95,.90,.75),.8),e,0);word('2+2',(0,-.065,.03),.16,mat('bkt',(.80,.10,.10),.6),e);return e
def teachfly():
    sky();t=tch(A(.1,0,0));b=book(t.arm[1],(0,-.12,-.56),(1.4,0,0));B=[book(None,A(x,y,z)) for x,y,z in((-1.1,.4,1.7),(1.0,.6,.4),(-.9,.8,.2))];c=S_((A(.3,-3.8,1.6),A(0,0,1.1)),(A(0,-3.4,1.5),A(0,0,1.15)),36)
    def u(k,t_,T): hover(t,T,0,.5,'neutral');t.pose((.3,.6),(1.5,.0));t.look(sin(T*3));[setattr(q,'rotation_euler',(.4*sin(T+i),.5*sin(T*1.2+i*2),.4*T+i)) for i,q in enumerate(B)];c(k,T)
    return u
def homework():
    sky();t=tch(A(0,0,0));b=book(t.arm[1],(0,-.12,-.56),(1.4,0,0));c=S_((A(.1,-3.3,1.2),A(0,0,1.2)),(A(0,-2.6,1.3),A(0,0,1.3)),36)
    def u(k,t_,T): t.r.rotation_euler=(.08*sin(T*2),.12*sin(T*1.6),0);t.pose((.3,.8),(1.7+.35*sin(T*10),.1),.2*sin(T*2),-.2*sin(T*2));say(t,'T',T,'angry');c(k,T)
    return u
def hicloud(mood='day'): sky(mood);puff(0,Y+.6,H+.15,1.05,CL(mood))
def there():
    hicloud();l=letter(None,A(.15,-.1,.95),(-.12,.05,.1),2.0);g=grandpa(A(1.05,-1.2,-.6),2.5);h=captain(A(-.75,-1.6,-.5),pi+.45);c=S_((A(-.2,-6.0,2.0),A(0,0,.65)),(A(0,-5.4,1.7),A(.05,0,.7)),28)
    def u(k,t,T):
        for i,p in enumerate((g,h)): swim(p,T,.5,i);p.r.location=Vector(p.x0)+Vector((0,.5*k,.3*k+.05*sin(T*4+i)))
        l.rotation_euler=(-.12,.05+.12*sin(T*3),.1);c(k,T)
    return u
def letterc():
    hicloud();l=letter(None,A(0,-.1,.92),(-.12,.05,.0),2.4);D=Dust(A(0,-.2,.5),36,(.8,.2,.8),(1,.85,.45),7);c=S_((A(.3,-3.0,1.2),A(0,0,.95)),(A(0,-2.3,1.1),A(0,0,.95)),40)
    def u(k,t,T): l.rotation_euler=(-.12,.10*sin(T*2.4),.06*sin(T*3));D(T,1.4);c(k,T)
    return u
def wrong():
    hicloud();h=captain(A(-.35,-.55,.45),.05);g=grandpa(A(.75,.35,.45),-.1);l=letter(g.arm[0],(0,-.12,-.5),(1.5,0,0),1.);c=S_((A(-.2,-4.2,1.6),A(0,0,1.5)),(A(-.3,-3.4,1.6),A(-.2,0,1.6)),36)
    def u(k,t,T): g.pose((1.6,-.2),(1.4,-.2),head=(.25,0,0));g.face('happy');h.pose((.1,.1),(.1,.1),head=(-.15*ease(k*3-1),0,.5*sin(T*2.4)));say(h,'K',T,'neutral');h.look(sin(T*3),.5);c(k,T)
    return u
def birdy(loc): e=emp(loc);b=mat('brd',(.12,.36,.85),.7);sph((0,0,0),(.16,.24,.15),b,e,seg=18);sph((0,-.22,.10),.12,b,e,seg=16);cyl((0,-.36,.09),.04,.12,mat('bbk',(1,.6,.05)),e,(pi/2,0,0),8,.005);[sph((.07*d,-.30,.14),.022,mat('cowe',INK),e,seg=8) for d in(-1,1)];w=[emp((.13*d,0,.05),e) for d in(-1,1)];[box((.20*d,.02,0),(.40,.20,.03),b,q,.01) for d,q in zip((-1,1),w)];return e,w
def bird():
    sky();h=captain(A(-.45,.3,.1),.25);b,w=birdy(A(.45,-.3,3.));c=S_((A(.1,-3.7,1.3),A(0,0,1.4)),(A(0,-3.5,1.2),A(0,0,1.1)),36)
    def u(k,t,T): z=1.75-4.2*max(0,k-.35)**1.7;b.location=A(.50,-.3,z);b.rotation_euler=(.4*sin(T*20)*(k<.35)-2.2*max(0,k-.35),0,.6);[setattr(q,'rotation_euler',(0,d*(.6*sin(T*30) if k<.35 else -1.1),0)) for d,q in zip((-1,1),w)];h.pose((.2,.8),(.2,.8),.2*sin(T*3),-.2*sin(T*3),head=(.35*ease(k*3-1.2),0,.25));say(h,'K',T,'shock');h.look(.8,1-2*ease(k*3-1.2));c(k,T)
    return u
def shoe():
    sky();h=captain(A(-.45,.3,.1),.25);e=emp(A(.5,-.2,2.6));m=mat('sho',(.90,.12,.08),.5);box((0,0,0),(.30,.62,.20),m,e,.07);box((0,.16,.16),(.28,.30,.24),m,e,.06);box((0,-.02,-.12),(.32,.66,.07),mat('shw',WHITE),e,.02);c=S_((A(.2,-3.4,1.3),A(0,0,1.25)),(A(.1,-3.2,1.2),A(0,0,1.2)),36)
    def u(k,t,T): e.location=A(.5,-.2,2.5-2.7*k);e.rotation_euler=(T*7,T*3,0);h.pose((.2,1.4),(.2,1.4),head=(.3*(k-.5),0,.2));h.face('shock',.5);h.look(.8,1-2*k);c(k,T)
    return u
def cowfall():
    sky();h=captain(A(-.75,.5,.1),.35);e,q=cow(A(.35,-.1,3.),.3,1.15);c=S_((A(.1,-4.2,1.5),A(0,0,1.4)),(A(0,-3.9,1.1),A(0,0,.8)),34)
    def u(k,t,T): e.location=A(.4,-.1,2.7-4.4*k);e.rotation_euler=(.5*sin(T*6),.6*k,.3+1.2*k);q.rotation_euler=(-.3,0,.5*sin(T*18));h.pose((.2,2.2),(.2,2.2),head=(.4*(k-.5),0,.2));h.face('shock',.8);h.look(.8,1-2*k);c(k,T)
    return u
def early():
    sky('dusk');red();h=captain(A(0,0,0));J=junk([A(-1.8,3.0,1.5),A(1.9,3.3,1.9),A(-1.0,2.6,2.8),A(1.2,2.,2.6)]);c=S_((A(0,-3.6,1.),A(0,0,1.2)),(A(0,-2.5,1.1),A(0,0,1.25)),36)
    def u(k,t,T): J(T*2,3.6*max(0,k-.2)**1.5);h.r.location.z=H+.1*sin(T*21)*.3-.2*k;h.r.rotation_euler=(0,.12*sin(T*13),0);h.pose((.4,1.9+.5*sin(T*17)),(.4,1.9-.5*sin(T*17)),.4*sin(T*12),-.4*sin(T*12));say(h,'K',T,'shock');c(k,T)
    return u
def swarm(n=12,seed=4,z=9.):
    r=random.Random(seed);return [folk(i%7,(r.uniform(-2.8,2.8)*(1+.12*i),-19.+1.75*i,z+r.uniform(-1.5,2.2)),r.uniform(-.7,.7)) for i in range(n)]
def townsky():
    square('dusk',front=True);red();X=swarm();r=random.Random(2);J=junk([(r.uniform(-4,4),-17+2.2*i,8.5+r.uniform(-1,2.5)) for i in range(9)],7);c=S_(((0,-26.5,15.5),(0,-8,7.2)),((0,-23.5,13.),(0,-7,8.)),30)
    def u(k,t,T): J(T,.4*k);[hover(p,T,i) for i,p in enumerate(X)];c(k,T)
    return u
def scream():
    sky('dusk');red();h=captain(A(0,0,0));c=S_((A(.2,-3.0,1.),A(0,0,1.2)),(A(0,-2.3,1.1),A(0,0,1.3)),36)
    def u(k,t,T): h.r.rotation_euler=(0,.12*sin(T*13),0);h.pose((1.9,-.45),(1.9,-.45),.3*sin(T*9),-.3*sin(T*9),head=(-.1,0,0));say(h,'K',T,'shock');c(k,T)
    return u
def nobody():
    sky('dusk');red();X=[folk(2,A(-.75,.2,.2),.4),folk(4,A(.75,.2,.3),-.4),folk(0,A(0,1.4,1.3),0),folk(5,A(-1.4,1.8,1.6),.2)];b=sph(A(0,-.1,1.3),.22,mat('ball',(1,.75,.08),.5),None);h=captain(A(1.5,5.5,2.6),0,);h.r.scale=(.9,)*3;c=S_((A(-.3,-4.4,1.4),A(0,0,1.45)),(A(0,-3.9,1.4),A(.1,0,1.5)),28)
    def u(k,t,T): [hover(p,T,i,.8) for i,p in enumerate(X)];b.location=A(.65*sin(T*4.4),-.15,1.1+.35*abs(cos(T*4.4)));h.pose((.2,2.4+.4*sin(T*14)),(.2,2.4-.4*sin(T*14)));h.face('shock',.7);c(k,T)
    return u
def bellsky(dx=0):
    sky('dusk');red();puff(dx,Y+.8,H-1.6,1.2,CL('dusk'));return belltower(dx,Y+.8,H-1.7,.8)
def tobell():
    b=bellsky(.55);h=captain(A(-1.0,-.6,-.1),1.1);c=S_((A(-.5,-4.6,1.3),A(-.1,0,.7)),(A(-.1,-4.0,1.2),A(.1,0,.75)),34)
    def u(k,t,T): swim(h,T*1.6,.9);h.r.location=Vector(h.x0)+Vector((.65*k,.25*k,.25*k));say(h,'K',T,'angry');b.rotation_euler=(0,.05*sin(T*2),0);c(k,T)
    return u
def headhit():
    b=bellsky(.45);h=captain(A(-.9,-.45,-.25),.95);D=Dust(A(.0,-.2,.0),40,(.5,.3,.6),(1,.85,.25),12);c=S_((A(-.2,-3.9,.7),A(0,0,.5)),(A(0,-3.0,.6),A(.1,0,.5)),36)
    def u(k,t,T):
        q=max(0,(k-.42)/.30);x=-.55*ease(k*3.2)*(k<.42)-.55*(k>=.42)+1.25*min(1,q)**2-.55*max(0,min(1,(q-1)*1.4));h.r.location=Vector(h.x0)+Vector((x,.45,.10));h.r.rotation_euler=(1.15,0,h.rz);h.pose((-.4,.2),(-.4,.2),.2,-.2,head=(-.45 if q<.8 else .1,0,0));h.face('angry' if q<1 else 'shock',.4);v=max(0,q-1);b.rotation_euler=(0,-.75*sin(v*3.4)*(v>0),0);D(T,3*(v>0)*max(0,1-v));c(k,T)
    return u
def dong_():
    b=bellsky(0);h=captain(A(-.98,-.5,-.1),.35);R=[tor(A(0,.3,.35),1,.035,mat('ringm',(1,.85,.30),.5,emit=1.4),None,(pi/2,0,0)) for _ in range(3)];c=S_((A(.3,-4.4,-.3),A(0,0,.45)),(A(0,-4.0,-.1),A(0,0,.45)),28)
    def u(k,t,T): b.rotation_euler=(0,.80*sin(k*3*2*pi),0);[setattr(o,'scale',(.35+3.0*((k*3+i/3)%1),)*3) for i,o in enumerate(R)];h.pose((.2,1.2),(.2,1.2),head=(0,0,.4*sin(T*16)));h.r.rotation_euler=(0,.2*sin(T*10),h.rz);h.face('shock',.6);h.look(sin(T*14),cos(T*14));c(k,T)
    return u
def umb():
    sky('dusk');red();g=grandpa(A(0,0,0));um=umbrella(g.arm[1],0);c=S_((A(.1,-4.3,1.1),A(.15,0,1.85)),(A(.1,-3.7,1.1),A(.15,0,1.85)),28)
    def u(k,t,T): g.pose((.3,1.),(.2,2.75),.2*sin(T*6),-.2*sin(T*6));q=.15+.85*back(ease(k*3));um.scale=(q,q,1);say(g,'G',T,'angry');c(k,T)
    return u
def umbopen():
    sky('dusk');red();r=random.Random(5);L=[(0,-.1,-.1),(-1.15,.7,.4),(1.15,.8,.2),(-.5,2.2,1.6),(.9,2.8,2.),(-1.9,3.0,1.8),(2.3,3.6,.9),(0,4.2,-.4)];X=[folk((4,0,1,2,5,6,3,1)[i],A(*p)) for i,p in enumerate(L)];g=grandpa(A(-2.0,1.6,-.4));U=[umbrella(p.arm[1],i+1) for i,p in enumerate(X)]+[umbrella(g.arm[1],0)];c=S_((A(0,-3.6,1.),A(0,0,1.4)),(A(0,-5.2,1.6),A(0,0,1.5)),30)
    def u(k,t,T):
        for i,(p,m) in enumerate(zip(X+[g],U)): q=.12+.88*back(ease((k-.22-.05*i)*7));m.scale=(q,q,1);d=-.9*max(0,k-.2)*(q<.6);p.pose((.3,.8+.5*sin(T*9+i)),(.2,2.75),.4*sin(T*7+i),-.4*sin(T*7+i));p.r.location.z=p.x0.z+.08*sin(T*5+i);p.r.rotation_euler=(0,.12*sin(T*2.4+i),0);p.face('shock' if q<.6 else 'joy',.5)
        say(g,'G',T,'angry');c(k,T)
    return u
def flowers():
    square('dusk',front=True);X=swarm(15,8,6.);U=[umbrella(p.arm[1],i,r=.95) for i,p in enumerate(X)];r=random.Random(3);V=[]
    for i in range(16): e=emp((r.uniform(-9,9),-13+1.6*i,4+r.uniform(0,6)));umbrella(e,i,0,r=.95).parent.rotation_euler=(pi,0,0);V.append((e,e.location.z,r.random()*6))
    c=S_(((-2.5,-25,13),(0,-6,5.2)),((1.5,-22,8.5),(0,-5,4.2)),30)
    def u(k,t,T):
        for i,p in enumerate(X): p.pose((.3,.6+.2*sin(T*3+i)),(.2,2.8),.2*sin(T*2+i),-.2*sin(T*2+i));p.r.location.z=p.x0.z-1.9*k;p.r.rotation_euler=(0,.16*sin(T*1.5+i),p.rz);p.face('joy')
        for e,z,h in V: e.location.z=z-1.9*k;e.rotation_euler=(.12*sin(T+h),.14*sin(T*1.3+h),0)
        c(k,T)
    return u
def lands():
    square('dusk');X=[folk(i,p,-.15*p[0]) for i,p in((0,(-1.0,.9,0)),(1,(1.0,.9,0)),(4,(-.45,.1,0)),(5,(.55,.05,0)),(2,(0,1.8,0)))];U=[umbrella(p.arm[1],i+1,r=.62) for i,p in enumerate(X)];D=Dust((0,.5,0),40,(1.4,.6,.2),(.95,.75,.55),3);c=S_(((0,-4.8,1.1),(0,0,1.7)),((0,-4.3,1.),(0,0,1.45)),34)
    def u(k,t,T):
        for i,p in enumerate(X): z=max(0,2.1*(1-k*(1.9+.12*(i%3))));s=max(0,1-abs(z-.0)*6) if z<.17 and k<.75 else 0;p.pose((.3,.5),(.2,2.75),.2*sin(T*8)*(z>0),-.2*sin(T*8)*(z>0),sq=.10*s);p.r.location.z=z;p.face('joy',.3)
        D(T,1.5*max(0,1-abs(k-.55)*3));c(k,T)
    return u
def except_():
    square('dusk');h=captain((0,0,0));X=[mom((-1.05,.8,0),.2),folk(0,(1.05,.9,0),-.2)];c=S_(((0,-3.3,1.9),(0,0,1.2)),((0,-2.7,2.2),(0,0,1.25)),36)
    def u(k,t,T): h.pose((.1,.1),(1.9,-.2),head=(-.42,0,.35*sin(T*2.2)));say(h,'K',T,'sad');h.look(sin(T*2.4),1);[(p.pose(),p.face('sad')) for p in X];c(k,T)
    return u
def slow():
    square('dusk');g=grandpa((0,1.2,2.),0);um=umbrella(g.arm[1],0,r=.95);l=letter(g.arm[0],(0,-.12,-.5),(1.5,0,0),1.,True);h=captain((-.9,-.7,0),pi-.35);c=S_(((-.6,-5.0,.7),(0,0,2.5)),((-.4,-4.6,.8),(0,0,2.3)),30)
    def u(k,t,T): g.pose((1.3,-.25),(.2,2.75),.1*sin(T*2),-.1*sin(T*2),head=(.22,0,-.1));g.r.location=(.25*sin(T*1.1),1.2,2.4-.7*k);g.r.rotation_euler=(0,.10*sin(T*1.1),0);g.face('happy');h.pose((.1,.1),(.2,2.2+.3*sin(T*8)),head=(-.3,0,0));c(k,T)
    return u
def slow2():
    sky('dusk',front=False);g=grandpa(A(0,0,0));um=umbrella(g.arm[1],0,r=.95);l=letter(g.arm[0],(0,-.12,-.5),(1.5,0,0),1.,True);c=S_((A(-.8,-4.9,1.4),A(0,0,1.45)),(A(.3,-4.1,1.2),A(0,0,1.4)),34)
    def u(k,t,T): g.pose((1.4,-.25),(.2,2.75),.12*sin(T*2),-.12*sin(T*2),head=(.25,0,-.1));g.r.location=A(.18*sin(T*1.1),0,.35-.5*k);g.r.rotation_euler=(0,.10*sin(T*1.1),0);g.face('sad',0,.8);g.look(-.4,-1);c(k,T)
    return u
def reading():
    sky('dusk',front=False);g=grandpa(A(0,0,0));um=umbrella(g.arm[1],0,r=.95);l=letter(g.arm[0],(0,-.12,-.5),(1.5,0,0),1.,True);c=S_((A(0,-3.0,1.3),A(0,0,1.35)),(A(0,-2.2,1.35),A(0,0,1.4)),38)
    def u(k,t,T): g.pose((1.5,-.3),(.2,2.75),head=(.18,0,-.08));g.r.rotation_euler=(0,.06*sin(T*1.1),0);g.face('cry',0,.8);g.tear(T);g.look(-.4,-1);c(k,T)
    return u
def GC():
    square('dusk');bench(.35);g=grandpa((.42,.22,.02),-.2);h=captain((-.48,.22,.02),.3);l=letter(g.arm[1],(0,-.12,-.5),(1.5,0,0),1.,True);return g,h
def ask():
    g,h=GC();c=S_(((-.2,-3.8,1.2),(0,0,1.10)),((-.3,-3.2,1.2),(-.1,0,1.12)),36)
    def u(k,t,T): g.sit((.6,.05),(1.3,-.2),head=(.2,0,0));g.face('happy',0,.8);h.sit((.5,.05),(.5,.05),head=(-.05,0,.25));say(h,'K',T,'happy');h.look(.8);c(k,T)
    return u
def says():
    g,h=GC();c=S_(((.3,-3.6,1.2),(.1,0,1.14)),((.3,-3.0,1.25),(.2,0,1.2)),36)
    def u(k,t,T): g.sit((.6,.05),(1.35,-.2),head=(.14,0,0));say(g,'G',T,'sad');g.tear(T,.8);h.sit((.5,.05),(1.2*ease(k*2),-.2),head=(0,.1,.3));h.face('happy');h.look(.8);c(k,T)
    return u
def milk():
    square('dusk');e=emp((0,-.6,1.35),None,(-.10,0,0));w=mat('let',(.98,.95,.86),.8,emit=.12);box((0,0,0),(1.5,.03,1.75),w,e,.01);i=mat('inkb',(.10,.12,.40),.7);word('I love you.',(0,-.03,.48),.25,i,e,ext=.004);word('P.S.',(-.42,-.03,-.02),.17,i,e,ext=.004);word('Please buy milk!',(0,-.03,-.36),.185,i,e,ext=.004);m=mat('hrt',(.92,.06,.12),.5,emit=.25);[sph((.065*d,-.03,.14),(.085,.02,.085),m,e,seg=18) for d in(-1,1)];box((0,-.03,.085),(.122,.03,.122),m,e,.01,(0,pi/4,0));c=S_(((.15,-4.0,1.35),(0,0,1.35)),((0,-3.6,1.35),(0,0,1.35)),38)
    def u(k,t,T): e.rotation_euler=(-.08,.03*sin(T*2),.03*sin(T*1.6));c(k,T)
    return u
def rule2():
    square();belltower(1.6,2.8,0,2.0);board_(['NEW RULE:','ALWAYS BRING','AN UMBRELLA!'],0,-.1,-.25,2.35,1.35,.225);c=S_(((.3,-4.5,1.2),(0,0,1.45)),((0,-3.8,1.2),(0,0,1.3)),32)
    def u(k,t,T): c(k,T)
    return u
def bring():
    square();X=[folk(0,(-1.0,.9,0),.1),folk(1,(1.0,.9,0),-.1),mom((.05,1.8,0))];h=captain((0,0,0));g=greg((.95,-.05,0),-.2);U=[umbrella(p.arm[1],i+1,r=.66) for i,p in enumerate(X+[h])];u5=umbrella(g.arm[1],5,r=.22);c=S_(((0,-4.2,1.),(0,0,1.45)),((.2,-4.7,1.1),(0,0,1.45)),34)
    def u(k,t,T): [(p.pose((.2,.5),(.2,2.75+.1*sin(T*5+i)),z=.05*bounce(T+i*.2,2)),p.face('joy')) for i,p in enumerate(X)];h.pose((.2,.8),(.2,2.75),z=.06*bounce(T,2));say(h,'K',T,'joy');g.pose((.1,.1),(.2,2.75),head=(-.3,0,.2));g.face('sad');g.look(-.6,1);c(k,T)
    return u
def bottle(p,loc,rot=(0,0,0),s=1.): e=emp(loc,p,rot);e.scale=(s,)*3;w=mat('mlk',(.97,.97,.95),.25);cyl((0,0,0),.13,.34,w,e,bev=.03);cyl((0,0,.23),.12,.14,w,e,r2=.06);cyl((0,0,.33),.065,.08,mat('mcap',(.10,.40,.85),.5),e);box((0,-.125,.0),(.17,.03,.15),mat('mlb',(.10,.40,.85),.6),e,.01);return e
def again():
    sky('dusk',front=True);g=grandpa(A(.1,0,-.2),.05);b=bottle(g.arm[1],(0,-.05,-.56),(pi-.4,0,0),1.);h=captain(A(-.95,1.2,-.4),.1);J=junk([A(2.0,3.0,.8),A(-2.2,4.,1.6)]);c=S_((A(.6,-4.4,2.4),A(0,0,.8)),(A(-.1,-3.8,1.8),A(0,0,.95)),34)
    def u(k,t,T): J(T);swim(h,T,.75,1.);h.face('joy');swim(g,T,.55);g.arm[1].rotation_euler=(-1.5,.1,0);g.face('happy',0,g.idle(T));g.r.location.z=g.x0.z+.3*k+.05*sin(T*4);c(k,T)
    return u
def milkcloud():
    sky('dusk');puff(0,Y+.6,H+.15,1.05,CL('dusk'));r=random.Random(6);B=[bottle(None,A(x,y,.78),(0,0,.3*i),1.) for i,(x,y) in enumerate(((-.85,.35),(-.45,.15),(-.05,.35),(.35,.12)))];n=bottle(None,A(.78,.05,1.6),(0,0,0),1.25);g=grandpa(A(.95,-1.05,-.35),pi*.92);D=Dust(A(.3,0,.6),40,(1.2,.4,.9),(1,.75,.45),7);c=S_((A(.2,-4.0,1.7),A(.1,0,.95)),(A(-.2,-7.4,2.9),A(0,0,.6)),36)
    def u(k,t,T): q=ease(k*2.6);n.location=A(.78,.05,1.35-.55*q);g.pose((.3,.3),(1.9-.7*ease(k*2.6-.7),.0),.1*sin(T*2),-.1*sin(T*2),head=(0,0,0));g.r.location=A(.95,-1.05-.3*ease(k*2-.8),-.35+.05*sin(T*2));D(T,1.2);c(k,T)
    return u
