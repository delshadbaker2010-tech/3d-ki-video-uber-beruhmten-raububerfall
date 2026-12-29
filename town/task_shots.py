"""shots of "task" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from future_shots import env,paper,Run,runner,kitchen
from house_shots import nite,ground,H,CO,RO
from name_shots import lakeset
KEEP=('chicken', 'm_tungwed', 'same', 'empty', 'kitch', 'funny')
STILL=('clock4', 'redb', 'm_tungwed', 'funny')
SH=[(0,0,'open_'),(0,8,'letters'),(1,0,'secret_'),(2,0,'chicken'),(3,0,'m_tungwed'),(4,0,'same'),(5,0,'redb'),(5,5,'clock4'),(6,0,'every'),(6,6,'nothing'),(7,0,'oldman'),(8,0,'sandw'),(9,0,'thesea'),(10,0,'stupid'),(11,0,'empty'),(12,0,'letter'),(13,0,'alone'),(14,0,'sameday'),(15,0,'irun'),(15,5,'hussr'),(16,0,'cold'),(17,0,'kitch'),(18,0,'who'),(19,0,'hid'),(20,0,'came'),(20,4,'itsgreg'),(21,0,'shh'),(22,0,'youknew'),(23,0,'friend'),(24,0,'whychick'),(25,0,'funny')]
CAPY=dict(redb=1760,alone=240)
def ob(loc=(0,0,0),rz=0): return P(loc,rz,1.08,skin=(.55,.34,.22),top=(.42,.26,.52),pants=(.20,.20,.26),shoes=(.10,.08,.08),hair=(.78,.78,.80),cut='side',beard=(.84,.84,.86),hat='cap')
def hen(p=None,loc=(0,0,0),k=1.):
    e=emp(loc,p);e.scale=(k,)*3;w=mat('henw',(.94,.92,.88),.8);r_=mat('henr',(.90,.10,.08),.6);box((0,.05,.20),(.40,.52,.34),w,e,.12);box((0,.32,.34),(.20,.14,.26),w,e,.05,(-.5,0,0));[box((.21*d,.08,.22),(.06,.32,.20),mat('henw2',(.82,.79,.74),.8),e,.03) for d in(-1,1)];h=emp((0,-.18,.40),e);box((0,0,.08),(.24,.24,.32),w,h,.07);[box((0,-.06+.07*i,.27),(.05,.07,.10-.01*i),r_,h,.02) for i in range(3)];cyl((0,-.16,.08),.05,.11,mat('beak',(1,.55,.05),.5),h,(pi/2,0,0),v=4,r2=.008);sph((0,-.12,-.04),(.04,.03,.06),r_,h,seg=12);[sph((.085*d,-.115,.14),(.022,.012,.028),mat('ktx',INK),h,seg=12) for d in(-1,1)];return e,h
def rbench(x=0,y=.35):
    m=mat('rbn',(.85,.08,.06),.5);box((x,y,.36),(1.9,.46,.07),m,None,.02);[box((x,y+.22,.56+.17*i),(1.9,.05,.13),m,None,.02) for i in(0,1)];[box((x+.8*d,y,.17),(.08,.40,.34),mat('benl',(.10,.12,.14),.5),None,.02) for d in(-1,1)]
def lbox(loc=(0,0,0),k=1.):
    e=emp(loc);e.scale=(k,)*3;m=mat('lbx',(.90,.12,.08),.4);box((0,0,.62),(.62,.50,1.24),m,e,.05);cyl((0,0,1.24),.31,.50,m,e,(pi/2,0,0));box((0,-.26,1.02),(.42,.03,.06),mat('ktx',INK),e,.01);word('TASKS',(0,-.265,.74),.15,mat('ktwe',(.95,.95,.95),.4,emit=.4),e);return e
def open_():
    square();h=captain();X=crowd_();E=[env(None,(0,0,0)) for _ in range(9)];c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34)
    def u(k,t,T): a=back(t/.35);cheer(X,T,'happy',.3);[(setattr(e,'location',(-2.+4.*((i*.37)%1)+.2*sin(T*3+i),1.4+(i%3),4.6-(T*.9+i*.53)%4.6)),setattr(e,'rotation_euler',(.3*sin(T*3+i),.5*sin(T*2.4+i),.3*sin(T+i)))) for i,e in enumerate(E)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),0));say(h,'K',T);c(k,T)
    return u
def letters():
    square();P_=[folk(1,(-.62,.0,0),.2),folk(0,(.62,.0,0),-.2)];E=[env(None,(0,0,0),(0,0,0),1.) for _ in P_];c=S_(((0,-3.9,1.3),(0,0,1.3)),((0,-3.5,1.3),(0,0,1.3)),38)
    def u(k,t,T): x=ease(k*2.2);[(setattr(e,'location',(p.x0.x+.1*sin(T*6+i)*(1-x),-.50,lerp(3.4,1.12,x))),setattr(e,'rotation_euler',(0,.4*sin(T*5)*(1-x),0)),p.pose((1.5,-.25),(1.5,-.25),head=(-.15*(1-x),0,0)),p.face('joy',.3*x,eyes='open'),p.look(0,.8*(1-x)-.6*x)) for i,(p,e) in enumerate(zip(P_,E))];c(k,T)
    return u
def secret_():
    square();h=captain((0,-.1,0));e=env(h.arm[0],(0,-.14,-.50),(1.3,0,0),.8);X=[folk(4,(-.95,.8,0),.5),folk(5,(.95,.8,0),-.5)];c=S_(((0,-3.4,1.25),(0,0,1.18)),((0,-3.0,1.25),(0,0,1.2)),38)
    def u(k,t,T): h.pose((1.3,-.45),(2.05,-.30),head=(0,.03,0));say(h,'K',T,'neutral');h.look(.7*sin(T*2.5));[(p.pose((1.3,-.3),(1.3,-.3)),p.face('neutral',0,p.idle(T)),p.look((1 if p.x0.x<0 else -1)*.8)) for p in X];c(k,T)
    return u
def chicken():
    square();b=folk(0,(0,-.1,0));e,hh=hen(b.h,(0,.02,.60),1.15);X=[folk(4,(-1.05,1.,0),.5),folk(5,(1.05,1.,0),-.5)];c=S_(((.1,-4.0,1.4),(0,0,1.45)),((0,-3.5,1.4),(0,0,1.5)),38)
    def u(k,t,T): b.pose((.1,.1),(.1,.1),head=(0,.03*sin(T*3),0));b.face('neutral',0,b.idle(T));hh.rotation_euler=(.4*max(0,sin(T*7)),0,.6*(sin(T*3)>0)-.3);[(p.pose(),p.face('neutral',0,p.idle(T)),p.look((1 if p.x0.x<0 else -1)*(.8 if k<.5 else -.8))) for p in X];c(k,T)
    return u
def tree_():
    lakeset();tr=emp((.55,.1,0));cyl((0,0,.65),.20,1.3,mat('trk',(.38,.20,.08),.9),tr);[sph(p,r_,mat('lvs',(.16,.48,.14),.9),tr,seg=24) for p,r_ in(((0,0,1.75),.62),((-.36,.05,1.5),.40),((.36,.05,1.5),.40),((0,0,2.2),.42))];[sph((.10*d,-.205,.98),(.03,.02,.045),mat('ktx',INK),tr,seg=14) for d in(-1,1)];tube([(-.07,-.21,.84),(-.03,-.215,.80),(.03,-.215,.80),(.07,-.21,.84)],.012,mat('ktx'),tr);p=folk(1,(-.42,0,0),.5,glasses=True);v=mat('veil',(.96,.95,.95),.8);box((0,.30,.30),(.78,.08,.85),v,p.h,.04);box((0,.05,.60),(.72,.60,.07),v,p.h,.03);[sph((.12*i,-.24,.62),.055,mat('ptl',(.95,.30,.50),.7),p.h,seg=12) for i in range(-2,3)]
    b=emp((0,-.10,-.52),p.arm[0],(1.3,0,0));[sph((.07*cos(i*1.26),.07*sin(i*1.26),.08),.055,mat('ptl',(.95,.30,.50),.7),b,seg=12) for i in range(5)];c=S_(((0,-4.2,1.4),(.05,0,1.35)),((0,-3.7,1.4),(.05,0,1.37)),38)
    def u(k,t,T): p.pose((1.3,-.2),(.5,.9),head=(0,.16,0));p.face('joy',0,1,'happy');tr.rotation_euler=(0,.04*sin(T*3),0);c(k,T)
    return u
def same():
    kitchen(ch=False);h=captain((0,-.35,0));e=env(h.arm[0],(0,-.16,-.50),(1.4,0,0),.9);c=S_(((0,-3.4,1.3),(0,0,1.2)),((0,-3.0,1.3),(0,0,1.2)),38)
    def u(k,t,T): h.pose((1.4,-.40),(1.4,-.40),head=(.12,.03,0));say(h,'K',T,'neutral');h.look(0,-.8);c(k,T)
    return u
def redb():
    kitchen(ch=False);h=captain((0,-.1,0));p=paper(None,['SIT ON THE','RED BENCH.',"AT 4 O'CLOCK."],(0,-.75,.74),(0,0,0),1.05);[box((.50*d,-.74,.68),(.15,.16,.16),mat('hndc',(.86,.52,.33),.55),None,.05) for d in(-1,1)];c=S_(((0,-3.6,1.35),(0,0,1.15)),((0,-3.1,1.35),(0,0,1.12)),38)
    def u(k,t,T): h.pose((1.35,.0),(1.35,.0),head=(.08,0,0));h.face('neutral',tk('K',T),h.idle(T));h.look(.5*sin(T*3),-.8);c(k,T)
    return u
def clock4():
    lakeset();cyl((0,.4,1.2),.06,2.4,mat('ktx2',(.10,.12,.14),.4),None);cyl((0,.30,2.35),.55,.12,mat('ktx2',(.10,.12,.14),.4),None,(pi/2,0,0),v=40);cyl((0,.22,2.35),.48,.03,mat('ktw',WHITE,.6),None,(pi/2,0,0),v=40);[box((.40*sin(i*pi/6),.20,2.35+.40*cos(i*pi/6)),(.03,.02,.07),mat('ktx',INK),None,0,(0,i*pi/6,0)) for i in range(12)];a=emp((0,.18,2.35));box((0,0,.11),(.05,.02,.24),mat('ktx',INK),a,.005);b=emp((0,.16,2.35));box((0,0,.17),(.035,.02,.36),mat('henr',(.90,.10,.08),.6),b,.005);c=S_(((0,-3.2,2.0),(0,0,2.2)),((0,-2.5,2.1),(0,0,2.32)),38)
    def u(k,t,T): x=ease(k*2);a.rotation_euler=(0,lerp(pi/2,2*pi/3,x),0);b.rotation_euler=(0,-2*pi*(1-x),0);c(k,T)
    return u
def bset(mood='day',hx=-.45,ox=None,snow=False):
    lakeset(mood);rbench();h=captain((hx,.26,.30),.05);o=ob((ox,.26,.28),-.05) if ox is not None else None;return h,o
def every():
    h,o=bset();E=[tree(-1.7,2.2,1.)];r1=rain(100);ps=ls=None;c=S_(((0,-4.0,1.3),(0,0,1.15)),((0,-3.8,1.3),(0,0,1.15)),39)
    def u(k,t,T): q=int(k*4);r1(T if q%2 else 1e3) ;h.sit((.5,.05),(.5,.05),head=(.05,.05*(1 if q%2 else -1),.3*(-1)**q));say(h,'K',T,'neutral');h.look(0,.6 if q%2 else 0);c(k,T)
    return u
def nothing():
    h,o=bset('dusk');s=box((-.28,-.02,.02),(.16,.11,.08),mat('snl',(.75,.55,.30),.7),None,.03);c=S_(((0,-3.9,1.3),(0,0,1.1)),((-.2,-3.3,1.3),(-.2,0,1.12)),39)
    def u(k,t,T): h.sit((.5,.05),(1.9,-.55),head=(.10,.14,0));say(h,'K',T,'neutral');h.look(0,-.3);s.location.x=-1.2+1.0*k;s.location.y=-.55;c(k,T)
    return u
def oldman():
    h,o=bset('day',-.50,.48);c=S_(((.2,-4.2,1.4),(.0,0,1.2)),((.05,-3.7,1.4),(0,0,1.2)),39)
    def u(k,t,T): x=k>.4;h.sit((.5,.05),(.5,.05),head=(0,0,.25*x));say(h,'K',T,'neutral');h.look(.8*x);o.sit((.5,.05),(.5,.05) if k<.6 else (.4,1.9+.2*sin(T*8)),head=(.02,0,-.2*x));o.face('happy',0,o.idle(T));o.look(-.7*x);c(k,T)
    return u
def sw(p,loc,rot=(1.4,0,0)): e=emp(loc,p,rot);b=mat('brd',(.80,.55,.25),.9);box((0,0,0),(.24,.20,.05),b,e,.02);box((0,0,.035),(.26,.22,.02),mat('sld',(.35,.70,.20),.8),e,.008);box((0,0,.06),(.24,.20,.025),mat('chs',(1,.72,.15),.6),e,.005);box((0,0,.10),(.24,.20,.05),b,e,.02);return e
def sandw():
    h,o=bset('day',-.42,.42);sw(h.arm[0],(0,-.12,-.52));sw(o.arm[1],(0,-.12,-.52));c=S_(((0,-3.7,1.4),(0,0,1.25)),((0,-3.3,1.4),(0,0,1.25)),39)
    def u(k,t,T): a=1.7+.35*sin(T*5);h.sit((a,-.3),(.5,.05),head=(.03,.05,.1));h.face('joy',.5*bounce(T,3.5),1,'happy');o.sit((.5,.05),(1.7+.35*sin(T*5+1.5),-.3),head=(.03,-.05,-.1));o.face('happy',.4*bounce(T+.1,3),1,'happy');c(k,T)
    return u
def thesea():
    h,o=bset('dusk',-.42,.42);from forget_shots import ENV as _E
    w=emp((-.05,.4,2.45));m=mat('wvw',(.35,.65,.95),.5,emit=.5);[tube([(-.55+.0*i,0,-.14*i),(-.35,0,.10-.14*i),(-.15,0,-.14*i),(.05,0,.10-.14*i),(.25,0,-.14*i),(.45,0,.10-.14*i)],.025,m,w) for i in range(2)];fishtoy(w,(.0,-.05,.28),1.3);c=S_(((.1,-3.9,1.4),(0,0,1.4)),((0,-3.5,1.4),(0,0,1.4)),39)
    def u(k,t,T): o.sit((.4,.05),(.6,1.9-.3*sin(T*4)),head=(-.05,.05*sin(T*3),-.1));o.face('joy',.6*bounce(T,3),1,'open');o.look(-.5);h.sit((.5,.05),(.5,.05),head=(-.05,0,.15));h.face('joy',.2,eyes='open');h.look(.7,.2);w.scale=(back(k*4),)*3;w.rotation_euler=(0,.06*sin(T*3),0);c(k,T)
    return u
def stupid():
    kitchen(ch=False);h=captain((0,-.35,0));e=env(None,(0,0,0));c=S_(((0,-3.5,1.3),(0,0,1.2)),((0,-3.2,1.3),(0,0,1.2)),38)
    def u(k,t,T): x=ease(k*2-.4);h.pose((.3,.3),(1.6-1.2*x,.3+.6*x),head=(0,.06*sin(T*2),0));say(h,'K',T,'angry');h.look(.5,.4);e.location=(lerp(.45,1.2,x),-.6,1.1+.9*sin(pi*x*.8)-.4*x);e.rotation_euler=(0,5*x,0);c(k,T)
    return u
def empty():
    lakeset('dusk');rbench();h=captain((-1.15,-.55,0),2.2);e=env(None,(.35,.30,.44),(-1.3,0,.2),.85);c=S_(((-.1,-4.6,1.5),(0,0,1.05)),((.05,-4.0,1.5),(0,0,1.05)),38)
    def u(k,t,T): x=min(1,k*1.6);h.walk(T,1.6,.4) if x<1 else h.pose(head=(.05,0,0));h.r.location.x=-1.7+.8*x;h.r.rotation_euler=(0,0,1.75+.4*x);h.face('neutral',tk('K',T));c(k,T)
    return u
def letter():
    lakeset('dusk');rbench();h=captain((-.30,-.35,0),.1);e=env(h.arm[1],(0,-.16,-.50),(1.4,0,0),.9);c=S_(((0,-3.6,1.3),(-.1,0,1.15)),((-.1,-3.0,1.3),(-.15,0,1.17)),38)
    def u(k,t,T): h.pose((1.4,-.40),(1.4,-.40),head=(.12,.0,0));say(h,'K',T,'neutral');h.look(0,-.8);c(k,T)
    return u
def alone():
    lakeset('dusk');h=captain((0,-.1,0));p=paper(None,["DON'T BE",'ALONE','TODAY.'],(0,-.75,.74),(0,0,0),1.05);[box((.50*d,-.74,.68),(.15,.16,.16),mat('hndc',(.86,.52,.33),.55),None,.05) for d in(-1,1)];light((0,-3.,2.),(0,-.7,1.3),14,.5,(1,.85,.65));c=S_(((0,-3.6,1.35),(0,0,1.15)),((0,-2.9,1.35),(0,0,1.10)),38)
    def u(k,t,T): h.pose((1.35,.0),(1.35,.0),head=(.08,0,0));h.face('sad' if k>.4 else 'neutral',0,h.idle(T));h.look(.3*sin(T*2),-.8);c(k,T)
    return u
def sameday():
    lakeset('dusk');rbench();h=captain((-.42,.26,.30),.05);r=random.Random(3);E=[env(None,(.05+.24*(i%4)+r.uniform(-.05,.05),.18+.10*(i//4),.43+.05*(i//4)),(-1.4,0,r.uniform(-.5,.5)),.55) for i in range(12)];c=S_(((0,-3.8,1.4),(0,0,1.1)),((-.2,-2.9,1.35),(-.22,0,1.18)),39)
    def u(k,t,T): h.sit((.9,-.1),(.9,-.1),head=(.10*(1-ease(k*2-.8)),0,0));say(h,'K',T,'cry' if k>.4 else 'sad');h.tear(T,ease(k*2-.6));h.look(0,-.7 if k<.5 else .1);c(k,T)
    return u
def irun(): return runner('dusk',face='shock',note=False)
def hussr(): return runner('dusk',face='shock',txt=True,note=False)
def cold():
    room((.62,.52,.72),(.36,.22,.14),low=(.44,.36,.56),win='dusk',key=.95);box((.30,.55,.30),(1.25,1.9,.42),mat('bed',(.55,.28,.10),.6),None,.05);box((.30,1.2,.75),(.95,.45,.25),mat('pil',WHITE,.9),None,.09);box((.30,-.22,.78),(1.1,.75,.50),mat('blkg',(.30,.60,.45),.9),None,.14);o=ob((.30,.35,.46),-.1);n=sph((0,-.07,-.03),(.07,.07,.065),mat('nosr',(.95,.12,.08),.4),o.f,seg=20);box((0,-.02,.02),(.66,.50,.16),mat('scf',(.90,.60,.10),.9),o.h,.06);h=captain((-.85,-.55,0),.8);light((-.6,-1.8,1.9),(0,0,1.1),18,.4,(1,.80,.55));c=S_(((-.1,-3.8,1.45),(0,0,1.4)),((0,-3.2,1.5),(.08,0,1.45)),39)
    def u(k,t,T): x=max(0,sin(pi*min(1,max(0,(k-.72)*4))));o.sit((.3,.05),(1.2+.6*x,-.1-.3*x),head=(.25*x,0,-.15));say(o,'H',T,'happy',eyes='shut' if x>.3 else 'open');o.look(-.7,-.2);h.pose((.9,-.2),(.9,-.2),head=(0,0,0),lean=(.15,0,0),z=.03*bounce(T,4));h.face('cry' if k<.6 else 'happy',0,h.idle(T));h.tear(T,1);h.look(.8,.3);c(k,T)
    return u
def kitch():
    kitchen('dusk',.95,ch=False);[chair(x,.95,0,(.85,.08,.06)) for x in(-.50,.50)];h=captain((-.50,.80,.24),.1);o=ob((.50,.80,.20),-.1);sph((0,-.07,-.03),(.07,.07,.065),mat('nosr',(.95,.12,.08),.4),o.f,seg=20);S1=[(cyl((x,.12,.64),.15,.09,mat('bwl',(.20,.50,.80),.4),None,r2=.19),sph((x,.12,.69),(.165,.165,.02),mat('sop',(.95,.55,.15),.3),None,seg=20)) for x in(-.42,.42)];light((0,-1.8,2.1),(0,.4,1.),22,.5,(1,.78,.48));cyl((0,1.90,2.45),.26,.05,mat('ktw',WHITE,.6),None,(pi/2,0,0),v=30);box((.055,1.86,2.42),(.13,.02,.03),mat('ktx',INK),None,0,(0,.52,0));box((0,1.86,2.53),(.02,.02,.18),mat('ktx',INK),None,0);c=S_(((0,-3.6,1.45),(0,.3,1.3)),((0,-3.0,1.45),(0,.3,1.3)),38)
    def u(k,t,T): h.sit((.8,.05),(1.2,.0),head=(0,.05,.15));say(h,'K',T,'happy');h.look(.6);o.sit((1.2,.0),(.8,.05),head=(.02,-.05,-.15));o.face('happy',0,o.idle(T),'happy' if k>.6 else 'open');o.look(-.6);c(k,T)
    return u
def who():
    nightq=nite(1.);ground((.22,.26,.32));h=captain((0,-.1,0));E=[env(None,(0,0,0),(0,0,0),.7) for _ in range(6)];light((0,-2.6,2.2),(0,0,1.),46,.6,(1,.78,.50));w=word('?',(0,.4,2.45),.6,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.04);c=S_(((0,-3.8,1.4),(0,0,1.4)),((0,-3.4,1.4),(0,0,1.42)),38)
    def u(k,t,T): h.pose((.1,.1),(2.1,-.4),head=(0,.08,0));say(h,'K',T,'neutral');h.look(-.3,.7);[(setattr(e,'location',(1.05*cos(T*1.2+i*1.047),.5+.3*sin(T*1.2+i*1.047),1.75+.4*sin(T*1.2+i*1.047))),setattr(e,'rotation_euler',(0,.2*sin(T*3+i),0))) for i,e in enumerate(E)];w.rotation_euler=(pi/2,.2*sin(T*4),0);c(k,T)
    return u
def nsq(b=(0,.5,0)):
    nite(1.);ground((.22,.26,.32));house(-1.9,4.2,(.30,.52,.50),lit=True);house(1.9,4.4,(.62,.50,.24),lit=True,seed=2);light((0,-2.6,2.4),(0,0,1.),44,.6,(1,.78,.50));return lbox(b,1.)
def hid():
    lb=nsq((.35,-.3,0));h=captain((-.15,.35,0),0);c=S_(((0,-4.2,1.4),(0,0,1.15)),((0,-3.7,1.4),(0,0,1.15)),38)
    def u(k,t,T): x=ease(k*2);h.r.location.x=lerp(.25,-.28,x)+.02*sin(T*3);h.pose((.1,.1),(1.2,.1),head=(0,-.12*x,0),z=-.08);say(h,'K',T,'neutral');h.look(-.7*sin(T*3));c(k,T)
    return u
def hood(p): m=mat('hdy',(.12,.13,.20),.9);L=[box((0,.12,.32),(.76,.56,.70),m,p.h,.10),box((0,-.12,.62),(.72,.40,.14),m,p.h,.05)]+[box((.36*d,-.10,.28),(.08,.40,.62),m,p.h,.03) for d in(-1,1)]+[box((0,.02,.18),(.76,.52,.62),m,p.t,.08)];return L
def came():
    lb=nsq((.45,.2,0));g=greg((-.35,-.2,0),0,top=(.12,.13,.20),pants=(.10,.11,.16));hood(g);bs(g.mats['head','k'])['Base Color'].default_value=(.02,.02,.03,1);s=box((0,.0,-.70),(.46,.36,.46),mat('sck',(.60,.42,.22),.95),g.arm[0],.12);env(g.arm[0],(0,-.18,-.62),(.3,0,0),.5);c=S_(((.1,-4.6,1.0),(0,0,1.2)),((0,-3.9,1.1),(0,0,1.2)),38)
    for o in g.obj['head']: 
        m=o.data.materials[0]
        if m!=g.mats['head','wh'] and m!=g.mats['head','k']: o['z']=1;g.vis(o)
    def u(k,t,T): g.walk(T,1.3,.35);g.r.location.x=-1.3+1.1*k;g.r.rotation_euler=(0,0,.6);g.face('neutral',0);c(k,T)
    return u
def itsgreg():
    lb=nsq((.95,.4,0));g=greg((.05,-.2,0),0,top=(.12,.13,.20),pants=(.10,.11,.16));L=hood(g);h=captain((-.85,-.1,0),.6);c=S_(((0,-3.9,1.3),(0,0,1.2)),((0,-3.4,1.3),(0,0,1.22)),38);[setattr(o,'hide_render',True) for o in L[:4]]
    b=box((0,.30,.0),(.70,.22,.24),mat('hdy'),g.h,.08)
    def u(k,t,T): g.pose((.4,1.2),(.4,1.2),head=(0,0,.04*sin(T*20)));g.face('shock',.5);g.look(-.7);h.pose((.3,.2),(1.5,.0));say(h,'K',T,'shock');h.look(.8);c(k,T)
    return u
def two(cam): lb=nsq((.0,1.0,0));g=greg((.48,-.1,0),-.4,top=(.12,.13,.20),pants=(.10,.11,.16));box((0,.30,.0),(.70,.22,.24),mat('hdy',(.12,.13,.20),.9),g.h,.08);h=captain((-.50,-.1,0),.4);return g,h,S_(*cam,38)
def shh():
    g,h,c=two((((.1,-3.4,1.3),(.1,0,1.2)),((.25,-2.8,1.3),(.28,0,1.22))))
    def u(k,t,T): g.pose((2.05,-.42),(.3,.2),head=(.05,0,0),lean=(.05,0,0));say(g,'R',T,'neutral');g.look(-.6);h.pose();h.face('shock',0,h.idle(T));h.look(.7);c(k,T)
    return u
def youknew():
    g,h,c=two((((-.1,-3.5,1.3),(-.1,0,1.2)),((-.2,-3.0,1.3),(-.22,0,1.22))))
    def u(k,t,T): h.pose((.1,.1),(.9,.1),head=(-.02,.03,0));say(h,'K',T,'neutral' if k<.6 else 'sad');h.look(.7);g.pose((.1,.1),(.1,.1),head=(.08,0,0));g.face('neutral',0,g.idle(T));g.look(-.6,-.5);c(k,T)
    return u
def friend():
    g,h,c=two((((.15,-3.0,1.3),(.2,0,1.2)),((.35,-2.3,1.3),(.38,0,1.22))))
    def u(k,t,T): g.pose((1.2,-.3),(1.2,-.3),head=(.03,.04*sin(T*2),0));say(g,'R',T,'happy');g.look(-.5,.1);h.pose();h.face('happy',0,h.idle(T));h.look(.7);c(k,T)
    return u
def whychick():
    g,h,c=two((((0,-3.5,1.3),(0,0,1.2)),((-.1,-3.2,1.3),(-.1,0,1.2))))
    def u(k,t,T): h.pose((.3,1.2),(.3,1.2),head=(0,.10,0));say(h,'K',T,'neutral');h.look(.7);g.pose((.1,.1),(.1,.1));g.face('neutral',0,g.idle(T));g.look(-.7,.3);c(k,T)
    return u
def funny():
    lb=nsq((1.0,.9,0));g=greg((-.40,-.2,0),.2,top=(.12,.13,.20),pants=(.10,.11,.16));box((0,.30,.0),(.70,.22,.24),mat('hdy',(.12,.13,.20),.9),g.h,.08);b=folk(0,(.62,.35,0),-.1);e,hh=hen(b.h,(0,.02,.60),1.15);c=S_(((0,-4.0,1.4),(.05,0,1.35)),((.05,-3.6,1.4),(.08,0,1.38)),38)
    def u(k,t,T): g.pose((.5,.9),(1.4,.4),head=(0,.08,0),z=.04*bounce(T,4)*(k>.6));say(g,'R',T,'joy',eyes='open' if k<.6 else 'happy');b.walk(T,1.2,.25);b.r.location.x=.9-.35*k;b.face('neutral',0,b.idle(T));hh.rotation_euler=(.4*max(0,sin(T*7)),0,.6*(sin(T*3)>0)-.3);c(k,T)
    return u
# ---- meme guests
import memes as MM
m_tungwed=MM.tungwed
