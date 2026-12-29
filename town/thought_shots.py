"""shots of "thought" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from six_shots import h67,big67,police6
from truth_shots import board
from black_shots import cat
KEEP=('teach1', 'loud', 'coco3', 'stayed')
STILL=('coco2', 'games')
SH=[(0,0,'open_'),(0,8,'except_'),(1,0,'coco1'),(1,6,'coco2'),(2,0,'loud'),(3,0,'teach1'),(5,0,'cat1'),(7,0,'greg1'),(8,0,'gregin'),(9,0,'m_skibhead'),(10,0,'games'),(10,7,'answers'),(11,0,'sixty'),(12,0,'tiny'),(13,0,'wish'),(14,0,'around'),(15,0,'search'),(15,6,'notteach'),(15,10,'notpol'),(16,0,'rosa1'),(17,0,'rlaugh'),(18,0,'rinside'),(19,0,'sitnext'),(19,8,'areyou'),(20,0,'sure'),(21,0,'said'),(22,0,'no_'),(23,0,'stayed'),(23,6,'sea'),(24,0,'coco3'),(25,0,'quiet'),(26,0,'ask'),(27,0,'okay'),(28,0,'hungry'),(29,0,'notgreg')]
def tb(x,z,k=1.,y=.1,tail=1,col=(.90,.90,.94)):
    """thought bubble; things can be parented to it"""
    e=emp((x,y,z));e.scale=(k,)*3;m=mat('bubl%.2f'%col[2],col,.9);[sph((a,.10,b),(p,.12,q),m,e,seg=26) for a,b,p,q in((0,0,.62,.36),(-.42,.02,.34,.26),(.42,.02,.34,.26),(-.18,.20,.36,.26),(.22,.20,.36,.24),(0,-.18,.45,.24))];[sph((.28*tail*(1+i*.12),.05,-.48-.15*i),(.09-.025*i,)*3,m,e,seg=16) for i in range(2)];return e
def slice_(p,loc,k=1.): e=emp(loc,p);e.scale=(k,)*3;cyl((0,0,0),.26,.06,mat('chs',(1,.72,.15),.6),e,(pi/2,0,0),v=3);e.children[0].rotation_euler=(pi/2,pi,0);box((0,0,.15),(.48,.09,.08),mat('crust',(.70,.38,.12),.8),e,.03);[cyl((a,-.04,b),.045,.02,mat('sal',(.75,.10,.05),.6),e,(pi/2,0,0),v=16) for a,b in((-.09,.06),(.10,.05),(0,-.08))];return e
def coconut(p=None): e=emp((0,0,0),p);sph((0,0,0),.20,mat('coco',(.28,.13,.05),.95),e,seg=26);[sph((x,-.18,z),(.03,.02,.03),mat('ktx',INK),e,seg=10) for x,z in((-.06,.04),(.06,.04),(0,-.05))];return e
def palm(x,y): tube([(x,y,0),(x+.10,y,1.2),(x+.02,y,2.4),(x-.15,y,3.3)],.11,mat('plmt',(.50,.30,.13),.9));m=mat('plml',(.12,.45,.12),.8);[tube([(x-.15,y,3.3),(x-.15+.6*cos(i*1.05),y+.6*sin(i*1.05),3.55),(x-.15+1.2*cos(i*1.05),y+1.2*sin(i*1.05),3.0)],.09,m) for i in range(6)];[sph((x-.15+.2*cos(i*2.1),y-.15+.1*sin(i*2.1),3.12),.14,mat('coco',(.28,.13,.05),.95),None,seg=20) for i in range(3)]
def boxt(e,o,k): e.scale=(max(.001,back(k)),)*3
def open_():
    square();h=captain();X=crowd_();c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34)
    def u(k,t,T): a=back(t/.35);cheer(X,T,'happy',.3);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def except_():
    square();h=captain();X=crowd_();B=[tb(x,z,s,y) for x,z,s,y in((-.80,2.35,.55,.9),(.80,2.40,.55,.9),(0,2.95,.6,1.4))];slice_(B[0],(0,-.1,.02),1.2);fishtoy(B[1],(0,-.1,.02),1.2);setattr(word('?',(0,-.1,-.12),.6,mat('qm',(.95,.06,.03),.5,emit=.5),B[2]).data,'offset',.01);c=S_(((0,-3.6,1.3),(0,0,1.45)),((0,-3.2,1.3),(0,0,1.5)),38)
    def u(k,t,T): [setattr(b,'scale',(max(.001,s*back(k*5-.4*i)),)*3) for i,(b,s) in enumerate(zip(B,(.55,.55,.6)))];cheer(X,T,'neutral',0);h.pose((.1,.1),(2.2,-.15),head=(0,.08,0));say(h,'K',T,'happy');c(k,T)
    return u
def coco1():
    square(ox=1.6);palm(.75,.7);h=captain((-.1,0,0));c=S_(((.2,-4.2,1.2),(.1,0,1.5)),((.1,-4.6,1.3),(.1,0,1.75)),38)
    def u(k,t,T): h.walk(T,1.5,.4);say(h,'K',T,'happy');c(k,T)
    return u
def coco2():
    square(ox=1.6);palm(.75,.7);h=captain((0,-.1,0));co=coconut();st=[word('*',(0,0,0),.28,mat('mmt2',(1,.8,.2),.5,emit=.8)) for _ in range(4)];c=S_(((.1,-3.6,1.2),(.03,0,1.45)),((.05,-3.0,1.2),(.02,0,1.35)),38);z0=1.86
    def u(k,t,T):
        a=.72;f=min(1,k/a);hit=k>a;q=(k-a)/(1-a) if hit else 0;co.location=(.05+.7*q,-.15-.3*q,(3.3-(3.3-z0)*f*f) if not hit else z0+.6*q-1.3*q*q);co.rotation_euler=(T*5,T*3,0);h.pose((.2,.3) if not hit else (.5,1.2),(.2,.3) if not hit else (.5,1.2),head=(.18*hit*(1-q),.10*hit*sin(T*20),0),z=-.05*hit*(1-q));say(h,'K',T,'happy' if not hit else 'shock');[(setattr(o,'hide_render',not hit),setattr(o,'location',(.5*sin(T*6+i*1.6),-.1-.4*cos(T*6+i*1.6),2.05))) for i,o in enumerate(st)];c(k,T)
    return u
def loud():
    square();h=captain((0,-.35,0));X=crowd_(((0,(-.95,.6,0)),(1,(.95,.6,0)),(4,(-.4,1.6,0)),(5,(.5,1.6,0))));W=[word(s,(x,.0,z),q,mat('lw%d'%i,cc,.6)) for i,(s,x,z,q,cc) in enumerate((('PIZZA',-.62,2.05,.24,(.85,.1,.05)),('SHOES',.65,2.15,.22,(.05,.2,.6)),('MONEY',-.45,2.45,.22,(.05,.4,.1)),('67',.55,2.55,.34,(.6,.2,.0)),('BLA BLA',0,2.85,.24,(.3,.1,.5))))];[setattr(w.data,'offset',.012) for w in W];c=S_(((0,-3.9,1.3),(0,0,1.45)),((0,-3.4,1.3),(0,0,1.5)),38)
    def u(k,t,T): [(p.pose((.1,.1),(.1,.1)),p.face('happy',0,p.idle(T))) for p in X];h.pose((2.5,-.35),(2.5,-.35),head=(.05,.06*sin(T*20),0));say(h,'K',T,'shock');[(setattr(w,'scale',(max(.001,back(k*6-.5*i)*(1+.10*sin(T*11+i))),)*3),setattr(w,'rotation_euler',(pi/2,.15*sin(T*7+i*2),0))) for i,w in enumerate(W)];c(k,T)
    return u
def think(p,things,kk=.9,x=0,z=2.55,mood='neutral',lab='T',cam=None):
    b=tb(x,z,kk);things(b);c=S_(*(cam or (((.1,-4.0,1.45),(0,0,1.62)),((0,-3.5,1.45),(0,0,1.66)),38)))
    def u(k,t,T): b.scale=(max(.001,kk*back(k*4-.6)),)*3;b.rotation_euler=(0,.04*sin(T*3),0);p.pose((.1,.1),(.1,.1),head=(0,.04*sin(T*2),0));p.face(mood,0,p.idle(T));p.look(.3,.9);c(k,T)
    return u
def teach1(): board('= 4');return think(folk(1,(0,.3,0),glasses=True),lambda b:[slice_(b,(x,-.10,.04),.95) for x in(-.45,0,.45)],1.,z=2.75)
def cat1():
    living('day',g=False);e,h,tl=cat((0,-.3,0),0,(.92,.91,.88));cr=emp((0,.02,.36),h);g=mat('gold',(1,.72,.25),.25,1);cyl((0,0,0),.12,.08,g,cr,v=20);[cyl((.10*cos(i*1.26),.10*sin(i*1.26),.08),.03,.10,g,cr,v=4,r2=.004) for i in range(5)];b=tb(.45,1.55,.75);r=mat('hsr',(.62,.16,.08),.8);box((0,-.10,-.05),(.40,.06,.28),mat('hsb',(.98,.80,.45),.8),b,.02);cyl((0,-.10,.18),.30,.06,r,b,(pi/2,0,0),v=3);box((0,-.14,-.10),(.10,.03,.18),r,b,.01);c=S_(((.2,-3.0,.9),(.15,0,.85)),((.05,-2.5,.85),(.12,0,.85)),38)
    def u(k,t,T): b.scale=(max(.001,.75*back(k*4-1.)),)*3;tl.rotation_euler=(0,.5*sin(T*3),0);h.rotation_euler=(-.05,.06*sin(T*1.5),0);c(k,T)
    return u
def greg1():
    square(ox=-.6);g=greg((0,0,0));h=captain((-1.0,-.05,0),.7);c=S_(((-.1,-3.8,1.3),(-.12,0,1.25)),((0,-2.7,1.4),(-.05,0,1.40)),38)
    def u(k,t,T): g.pose((.1,.1),(.1,.1));g.face('neutral',0,g.idle(T));h.pose((.1,.1),(1.5,-.2),head=(0,.15,0));say(h,'K',T,'neutral');h.look(.8);c(k,T)
    return u
def gregin():
    room((.96,.72,.55),(.88,.60,.45),win=None,key=1.1);w=mat('ktw',WHITE,.6);tw=emp((.9,1.2,.35),None,(0,.2,.5));tor((0,0,0),.32,.13,mat('tyre',(.08,.08,.09),.9),tw);N=[(lambda e:(sph((0,0,0),(.13,.09,.10),mat('ktx',INK),e,seg=16),cyl((.11,0,.28),.022,.55,mat('ktx'),e),e)[-1])(emp((0,0,0))) for _ in range(3)];g=greg((0,.2,0));g.r.scale=(.5,)*3;c=S_(((0,-4.2,1.5),(0,0,1.1)),((0,-3.8,1.4),(0,0,1.05)),38)
    def u(k,t,T): q=sin(T*4);g.r.location.x=.5*sin(T*1.6);g.pose((.5,1.2+.5*q),(.5,1.2-.5*q),lean=(0,.15*q,0),z=.06*abs(q));g.face('joy',.4*bounce(T,2.4),eyes='open');[(setattr(e,'location',(-.8+.8*i+.15*sin(T*2+i),.1,1.5+.25*sin(T*2.6+i*2))),setattr(e,'rotation_euler',(0,.2*sin(T*3+i),0))) for i,e in enumerate(N)];c(k,T)
    return u
def games():
    square(ox=1.);table(0,-.25,1.3,.7,.66);A=folk(0,(-.62,.45,0),.3);h=captain((.60,.40,0),-.3);cw=[box((x,-.30,.75),(.26,.03,.18*1.0),mat('card%d'%i,((.85,.1,.1),(.1,.3,.8),(1,.75,.1),(.2,.6,.3))[i],.6),None,.02,(-.4,0,0)) for i,x in enumerate((-.45,-.15,.15,.45))];tr=emp((.60,.05,1.95));g=mat('gold',(1,.72,.25),.25,1);cyl((0,0,.15),.16,.24,g,tr,r2=.10);cyl((0,0,-.05),.04,.18,g,tr);box((0,0,-.15),(.24,.24,.08),mat('ktx',INK),tr,.02);[tor((.17*d,0,.15),.08,.02,g,tr,(pi/2,0,0)) for d in(-1,1)];f=confetti(50);c=S_(((0,-3.8,1.4),(0,0,1.25)),((0,-3.4,1.4),(0,0,1.25)),38)
    def u(k,t,T): f(T);A.pose((2.3,-.3),(2.3,-.3),head=(.05,0,0));A.face('shock',0);h.pose((.4,2.6),(.4,2.6),z=.05*bounce(T,2.6));say(h,'K',T,'joy',eyes='open');tr.location.z=2.0+.05*bounce(T,2.6);c(k,T)
    return u
def answers():
    board('= ?');h=captain((-.35,.3,0));p=folk(1,(.72,.6,0),-.2,glasses=True);b=tb(.55,2.75,.62);setattr(word('67',(0,-.10,-.12),.55,mat('ktx',INK),b).data,'offset',.02);c=S_(((.1,-3.9,1.5),(.05,.3,1.62)),((.05,-3.5,1.5),(.05,.3,1.66)),38)
    def u(k,t,T): b.scale=(max(.001,.62*back(k*5-1)),)*3;h.pose((.1,.1),(2.9,.05),z=.05*bounce(T,3));say(h,'K',T,'joy',eyes='open');p.pose((.1,.1),(.1,.1));p.face('happy',0,p.idle(T));c(k,T)
    return u
def sixty():
    room((.60,.80,.66),(.52,.32,.16),wx=5);X=[folk(4,(-.75,.35,0)),captain((0,-.15,0)),folk(1,(.78,.45,0),glasses=True)];N=big67(0,1.2,2.45,.75);f=confetti(50);c=S_(((0,-3.9,1.4),(0,0,1.45)),((0,-3.4,1.4),(0,0,1.45)),37)
    def u(k,t,T): f(T);[(h67(p,T),p.face('joy',.4,eyes='open')) for p in X];say(X[1],'K',T,'joy',eyes='open');c(k,T)
    return u
def yard(ox=.8): square(ox=ox)
def tiny():
    yard();h=captain((0,0,0));X=crowd_(((0,(-1.0,1.6,0)),(1,(1.05,1.7,0)),(4,(-.35,2.4,0))));c=S_(((0,-3.4,1.25),(0,0,1.2)),((0,-2.5,1.25),(0,0,1.24)),38)
    def u(k,t,T): [(p.pose((.2,.3),(.2,.3)),p.face('happy',.0,p.idle(T))) for p in X];x=ease(k*3-1);h.pose((.1,.1),(2.0*x,.25),head=(0,.12*x,-.2*x));say(h,'K',T,'neutral');h.look(.9*x,.2);c(k,T)
    return u
def wish():
    yard();X=crowd_(((0,(-.9,.5,0)),(1,(.95,.6,0)),(4,(-.35,1.4,0)),(3,(.45,1.5,0)),(2,(0,2.6,0))));b=tb(0,2.55,.95,-.2,0,(.98,.72,.84));m=mat('ktx',INK);bn=mat('benm',(.60,.32,.12),.7);box((0,-.10,-.10),(.80,.05,.07),bn,b,.02);[box((.32*d,-.10,-.19),(.06,.05,.14),bn,b,.01) for d in(-1,1)];q=emp((-.20,-.12,.07),b);sph((0,0,.10),.10,mat('sk5',(.42,.24,.14),.7),q,seg=16);box((0,0,-.06),(.16,.08,.16),mat('yel',(.95,.75,.1),.8),q,.03);c=S_(((0,-3.9,1.4),(0,0,1.6)),((0,-3.4,1.4),(0,0,1.66)),38)
    def u(k,t,T): b.scale=(.95*(1+.03*sin(T*3)),)*3;[(p.pose((.2,.3),(.2,.3)),p.face('happy',0,p.idle(T))) for p in X];c(k,T)
    return u
def around():
    yard();h=captain((0,-.4,0));X=crowd_(((0,(-.85,.5,0)),(1,(.9,.5,0)),(4,(-.35,1.4,0)),(5,(.45,1.3,0))));c=S_(((.6,-3.9,1.3),(0,0,1.2)),((-.6,-3.9,1.3),(0,0,1.2)),38)
    def u(k,t,T): [(p.pose((.3,.4),(.3,.4)),p.face('joy',.3*bounce(T+i*.2,2.4))) for i,p in enumerate(X)];h.pose((.2,.2),(.2,.2),head=(0,0,.7*sin(T*2)));say(h,'K',T,'neutral');h.look(sin(T*2));c(k,T)
    return u
def search():
    yard(1.2);h=captain((0,0,0));g=mat('gold',(1,.72,.25),.25,1);e=emp((0,-.12,-.55),h.arm[1],(1.4,0,0));cyl((0,0,.10),.03,.3,mat('stick',(.45,.22,.08),.8),e);tor((0,0,.42),.18,.03,g,e,(pi/2,0,0));cyl((0,0,.42),.17,.02,mat('bowl',(.70,.88,1),.05,alpha=.3),e,(pi/2,0,0),v=30);c=S_(((.2,-3.7,1.2),(0,0,1.15)),((-.1,-3.3,1.2),(0,0,1.15)),38)
    def u(k,t,T): h.walk(T,1.8,.45);h.arm[1].rotation_euler=(-1.5,0,-.2);h.h.rotation_euler=(.05,0,.35*sin(T*3));say(h,'K',T,'neutral');h.look(.8*sin(T*3));c(k,T)
    return u
def notteach(): board('= 4');return think(folk(1,(0,.3,0),glasses=True),lambda b:[slice_(b,(x,-.10,.04),.95) for x in(-.45,0,.45)],1.,z=2.75)
def notpol():
    yard(-.4);p=police6((0,0,0));return think(p,lambda b:(tor((0,-.1,.02),.18,.10,mat('dnt',(.90,.55,.25),.7),b,(pi/2,0,0)),tor((0,-.14,.02),.18,.085,mat('dnt2',(.95,.40,.62),.5),b,(pi/2,0,0))),.85,z=2.45)
def rosa(loc=(0,0,0),rz=0): return folk(5,loc,rz)
def rosa1():
    yard(1.4);r=rosa((0,0,0));X=[folk(4,(-.95,.5,0),.4),folk(0,(.95,.5,0),-.4)];c=S_(((0,-4.0,1.3),(0,0,1.2)),((0,-2.7,1.3),(0,0,1.24)),38)
    def u(k,t,T): r.pose((.3,1.8+.2*sin(T*8)),(.3,1.8-.2*sin(T*8)),head=(0,.10*sin(T*5),0),z=.04*bounce(T,2.4));r.face('joy',.4*bounce(T,2.6));[(p.pose((.9,-.2),(.9,-.2),lean=(-.06*bounce(T,3),0,0)),p.face('joy',.6*bounce(T,3))) for p in X];c(k,T)
    return u
def rlaugh():
    yard(1.4);r=rosa((0,.1,0));nose=sph((0,-.33,.18),.085,mat('nose',(.95,.05,.04),.3),r.h,seg=18);X=[folk(4,(-.80,-.3,0),.9),folk(0,(.85,-.3,0),-.9),folk(1,(-1.2,.9,0),.5),police6((1.25,.9,0),-.5)];c=S_(((.2,-4.4,1.4),(0,0,1.2)),((0,-3.9,1.4),(0,0,1.2)),38)
    def u(k,t,T): q=sin(T*9);r.pose((.4,1.5+.6*q),(.4,1.5-.6*q),.4*max(0,q),.4*max(0,-q),head=(0,.18*q,0),z=.08*abs(q));r.face('joy',.5);[(p.pose((1.,-.2),(1.,-.2),lean=(-.10*bounce(T+i*.1,3),0,0)),p.face('joy',.7*bounce(T+i*.1,3))) for i,p in enumerate(X)];c(k,T)
    return u
def rinside():
    tone((.10,.12,.24),.9,(.24,.26,.42));sun((.6,.2,-.4),1.1,(.70,.78,1));light((0,-3.,2.6),(0,0,.8),50,1.,(.75,.82,1));box((0,20,-.06),(120,80,.1),mat('ins',(.22,.24,.38),.95),None,0);r=rosa((0,.3,0));s=rain(50,(.6,.7,1));c=S_(((0,-3.6,1.5),(0,0,1.1)),((0,-5.4,2.2),(0,0,1.0)),38)
    def u(k,t,T): s(T);r.pose((.05,.06),(.05,.06),head=(.20,.02*sin(T),0));r.face('sad',0,r.idle(T));r.look(0,-1);c(k,T)
    return u
def benchset(mood='dusk'): pier(mood);bench();light((0,-2.,2.2),(0,0,1.2),24,.6,(1,.85,.65))
def sitnext():
    benchset();r=rosa((.36,.26,.28),-.1);h=captain((-.36,.24,.30),.1);c=S_(((.2,-4.6,1.4),(0,0,1.05)),((0,-3.9,1.3),(0,0,1.08)),39)
    def u(k,t,T): x=ease(k*2.2-.2);h.r.location.x=-1.5+1.14*x;h.r.location.z=.30*x;(h.walk(T,1.7,.4) if x<.95 else h.sit((.3,.1),(.3,.1),head=(0,0,.2)));say(h,'K',T,'neutral');r.sit((.6,.05),(.6,.05),head=(.12,0,0));r.face('sad' if k<.7 else 'shock',0,r.idle(T));r.look(-.7*(k>.7),-.6*(k<.7));c(k,T)
    return u
def two(cam,f):
    benchset();r=rosa((.36,.26,.28),-.35);h=captain((-.36,.24,.30),.40);c=S_(*cam,39)
    def u(k,t,T): f(r,h,k,t,T);c(k,T)
    return u
def areyou():
    def f(r,h,k,t,T): h.sit((.3,.1),(.3,.1),head=(0,.08,.1));say(h,'K',T,'happy');h.look(.8);r.sit((.6,.05),(.6,.05),head=(0,0,-.1));r.face('shock',0,r.idle(T));r.look(-.8)
    return two((((-.1,-3.3,1.4),(-.05,0,1.22)),((-.12,-2.9,1.4),(-.08,0,1.24))),f)
def sure():
    def f(r,h,k,t,T): r.sit((.6,.9+.3*sin(T*10)),(.6,.9-.3*sin(T*10)),head=(0,.06*sin(T*8),0));say(r,'O',T,'joy');h.sit((.3,.1),(.3,.1),head=(0,.05,.15));h.face('happy',0,h.idle(T));h.look(.8)
    return two((((.2,-3.2,1.4),(.12,0,1.22)),((.25,-2.8,1.4),(.18,0,1.24))),f)
def said():
    def f(r,h,k,t,T): r.sit((.5,.05),(.5,.05),head=(.05,0,.1));r.face('happy',0,r.idle(T),'open');r.look(.4,-.3);h.sit((.3,.1),(.3,.1),head=(0,.05,.15));say(h,'K',T,'neutral');h.look(.8)
    return two((((.2,-3.0,1.4),(.15,0,1.22)),((.3,-2.3,1.4),(.30,0,1.28))),f)
def no_():
    benchset();r=rosa((0,.26,.28),0);b=tb(.0,2.35,.62,.2,0,(.98,.72,.84));setattr(word('NO.',(0,-.10,-.10),.42,mat('ktx',INK),b).data,'offset',.014);c=S_(((0,-3.2,1.45),(0,0,1.45)),((0,-2.7,1.45),(0,0,1.45)),39)
    def u(k,t,T): b.scale=(max(.001,.62*back(k*5-.6)),)*3;r.sit((.5,.05),(.5,.05),head=(.10,0,0));r.face('happy' if k<.45 else 'cry',0,r.idle(T),'open');r.tear(T,ease(k*3-1.2));r.look(0,-.4);c(k,T)
    return u
def stayed():
    def f(r,h,k,t,T): r.sit((.5,.05),(.5,.05),head=(.05,-.25*ease(k*2),0),lean=(0,-.06,0));r.face('sad' if k<.5 else 'happy',0,r.idle(T));r.tear(T,.6);r.look(-.2,-.3);h.sit((.4,.05),(.9,.45),head=(0,.10,0));say(h,'K',T,'happy');h.look(.3)
    return two((((.1,-3.8,1.4),(0,0,1.15)),((0,-3.4,1.4),(0,0,1.18))),f)
def sea():
    pier('dusk');bench(1.4);r=rosa((.34,1.42,.28),pi);h=captain((-.34,1.42,.30),pi);bs_=[ [box((.12*d,0,0),(.26,.02,.05),mat('gull',(.95,.92,.92),.8),e,0,(0,.35*d,0)) for d in(-1,1)] for e in [emp((-1.6+.8*i,12,4.4+.4*(i%2))) for i in range(4)]];c=S_(((.3,-3.4,1.7),(0,2,1.5)),((0,-4.2,1.9),(0,2,1.55)),38)
    def u(k,t,T): r.pose((.2,.1),(.2,.1),1.3,1.3,head=(0,.22,0),lean=(0,.04,0),z=-r.lh+.14);h.pose((.2,.1),(.8,.4),1.3,1.3,head=(0,-.12,0),z=-h.lh+.14);r.face();h.face();c(k,T)
    return u
def coco3():
    u=None;square(ox=1.6);palm(.75,.7);h=captain((-.42,-.1,0));r=rosa((.50,.15,0),-.2);co=coconut();c=S_(((.1,-3.9,1.2),(.03,0,1.45)),((.05,-3.4,1.2),(.02,0,1.35)),38);z0=1.86
    def u(k,t,T):
        a=.42;f=min(1,k/a);hit=k>a;q=(k-a)/(1-a) if hit else 0;co.location=(-.40-.9*q,-.15-.3*q,(3.3-(3.3-z0)*f*f) if not hit else max(.2,z0+.8*q-4*q*q));co.rotation_euler=(T*5,T*3,0);h.pose((.2,.3) if not hit else (.4,.6),(.2,.3) if not hit else (.4,.6),head=(.18*hit*(1-q),.12*hit*sin(T*18)*(1-q),0));say(h,'K',T,'happy' if not hit else 'neutral');r.pose((.2,.2),(.2,.2) if not hit else (2.2,-.3));r.face('happy' if not hit else 'shock',0,r.idle(T));r.look(-.7);c(k,T)
    return u
def quiet():
    square();h=captain((0,-.35,0));X=crowd_(((0,(-.95,.6,0)),(1,(.95,.6,0)),(4,(-.4,1.6,0)),(5,(.5,1.6,0))));c=S_(((0,-3.4,1.3),(0,0,1.3)),((0,-4.0,1.3),(0,0,1.35)),38)
    def u(k,t,T): [(p.pose((.1,.1),(.1,.1)),p.face('happy',0,p.idle(T))) for p in X];h.pose((.1,.1),(2.1*(k<.5),.2),head=(0,.10*(k<.5),0));say(h,'K',T,'shock' if k<.5 else 'neutral');c(k,T)
    return u
def ask():
    square('dusk',ox=.6);h=captain((0,-.2,0));light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((0,-3.2,1.25),(0,0,1.2)),((0,-2.6,1.25),(0,0,1.22)),39)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(0,.05*sin(T*2),0));say(h,'K',T,'happy');c(k,T)
    return u
def okay():
    square('dusk',ox=.6);h=captain((0,-.2,0));light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((0,-2.5,1.25),(0,0,1.22)),((0,-1.8,1.27),(0,0,1.27)),39)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(0,.12*ease(k*2),0));say(h,'K',T,'happy');c(k,T)
    return u
def hungry():
    square('dusk',ox=.6);h=captain((-.45,-.2,0),.1);g=greg((.35,.0,0),-.1);light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((.1,-3.7,1.3),(.0,0,1.2)),((.1,-3.4,1.3),(.0,0,1.2)),39)
    def u(k,t,T): x=ease(k*4);g.r.location.x=1.3-.9*x;g.pose((.1,.1),(.9,-.4),head=(0,.05,0));say(g,'R',T,'sad');h.pose(head=(0,0,.35));h.face('neutral',0,h.idle(T));h.look(.9);c(k,T)
    return u
def notgreg():
    square('dusk',ox=.6);h=captain((-.45,-.2,0),.1);g=greg((.40,.0,0),-.1);light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((.0,-3.5,1.3),(0,0,1.2)),((0,-3.1,1.3),(0,0,1.22)),39)
    def u(k,t,T): g.pose((.1,.1),(.1,.1),head=(.1,0,.1));g.face('sad',0,g.idle(T));g.look(-.6);h.pose((.1,.1),(2.1,-.35),head=(.06,.04,0));say(h,'K',T,'neutral','shut' if k>.5 else None);h.look(.5);c(k,T)
    return u
# ---- meme guests
import memes as MM
m_skibhead=MM.minibowls
