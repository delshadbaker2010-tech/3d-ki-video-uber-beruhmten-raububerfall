"""shots of "six" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
KEEP=('curse','shock67','alldance','happy67','hundred','newrule')
SH=[(0,0,'open_'),(1,0,'curse'),(1,11,'forever'),(2,0,'bob_'),(3,0,'soup'),(4,0,'teach4'),(5,0,'teach5'),(6,0,'busafter'),(7,0,'gregask'),(8,0,'nicetry'),(9,0,'bday'),(10,0,'shock67'),(11,0,'noparty'),(12,0,'stay66'),(13,0,'notmine'),(14,0,'bake'),(14,5,'bigcake'),(15,0,'walk'),(15,9,'mic'),(16,0,'happy67'),(17,0,'uhoh'),(18,0,'moving'),(18,5,'runaway'),(19,0,'gstays'),(20,0,'gsays'),(21,0,'momdance'),(21,5,'teachdance'),(21,8,'policedance'),(22,0,'alldance'),(23,0,'nocurse'),(24,0,'dance2'),(25,0,'hundred'),(25,7,'together'),(26,0,'momstop'),(27,0,'newrule'),(28,0,'whathuss'),(29,0,'gregno')]
def h67(p,T,v=1.,s=0,f=1.75,**k): q=sin(T*2*pi*f+s);p.pose((1.05+.55*q*v,.10),(1.05-.55*q*v,.10),head=(0,.10*q*v,0),lean=(0,-.04*q*v,0),z=.03*abs(q)*v,**k)
def big67(x=0,y=1.2,z=2.5,s=.8,c=(1,.72,.08),e=.5):
    m=mat('n67%.2f'%c[1],c,.5,emit=e);b=mat('n67b',(.10,.08,.35),.6);O=[]
    for d,t in((-1,'6'),(1,'7')): q=emp((x+.34*s*d,y,z));setattr(word(t,(0,0,0),s,m,q,ext=.05).data,'offset',.035*s);setattr(word(t,(.03*s,.09,-.03*s),s,b,q,ext=.03).data,'offset',.05*s);O.append((q,d,z))
    def u(T,v=1.,f=1.75):
        for q,d,z0 in O: q.location.z=z0+.13*s*v*sin(T*2*pi*f+(pi if d>0 else 0))
    u.o=O;return u
def police6(loc,rz=0): o=folk(6,loc,rz,top=(.06,.14,.45),pants=(.04,.07,.20),shoes=(.03,.03,.05),hat='cap');bs(o.M('hat','cp',(0,0,0)))['Base Color'].default_value=(.04,.08,.30,1);return o
def gcake(p=None,loc=(0,0,0),k=1.,tiers=1,num=True):
    e=emp(loc,p);e.scale=(k,)*3;z=0
    for i in range(tiers): r_=.32*(1-.22*i)+.05*(tiers-1);cyl((0,0,z+.10),r_,.20,mat('cake%d'%(i%2),((.98,.80,.82),(.98,.92,.70))[i%2],.7),e,bev=.03);cyl((0,0,z+.21),r_+.005,.05,mat('ice',(.80,.12,.22),.5),e,bev=.02);z+=.24
    if num: [word(t,(.09*d,-.02,z+.13),.26,mat('cn',(1,.62,.05),.5,emit=.5),e,ext=.03) for d,t in((-1,'6'),(1,'7'))]
    return e
def open_():
    square();h=captain();X=crowd_();b=emp((0,3.3,2.95));box((0,0,0),(1.9,.10,1.15),mat('ban_',WHITE,.7),b,.05);word('6 7',(0,-.07,-.02),.78,mat('ktx',INK),b);tor((0,-.12,0),.62,.075,mat('proh',(.88,.05,.04),.5),b,(pi/2,0,0));box((0,-.12,0),(1.2,.05,.12),mat('proh'),b,0,(0,.75,0));[cyl((.7*d,3.35,1.2),.05,2.4,mat('lampm',(.05,.07,.08),.5)) for d in(-1,1)];c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.25,-4.6,1.35),(0,0,1.30)),34)
    def u(k,t,T):
        a=back(t/.35);sh=k>.80
        for i,p in enumerate(X): b_=bounce(T+i*.13,1.9);p.pose((.2,.3+.2*b_) if not sh else (2.3,-.3),(.2,.3+.2*b_) if not sh else (2.3,-.3),z=.04*b_);p.face('happy' if not sh else 'shock',0,p.idle(T))
        h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def curse():
    square(ox=.6);p=folk(4);n=big67(0,.9,2.35,.75);X=[folk(1,(-1.25,1.4,0)),folk(6,(1.3,1.5,0))];c=S_(((.2,-3.9,1.25),(0,0,1.32)),((0,-3.2,1.25),(0,0,1.32)),38)
    def u(k,t,T): on=k>.42;[setattr(q,'scale',(back((k-.18)*7) if k>.18 else .001,)*3) for q,_,_ in n.o];n(T,1. if on else 0);h67(p,T,1.) if on else p.pose((.2,.2),(.2,.2));p.face('joy' if k<.42 else 'shock',.6*(k<.42),eyes='open');[(q.pose((2.2,-.2),(2.2,-.2)) if k>.3 else q.pose(),q.face('shock' if k>.3 else 'neutral',.4*(k>.3))) for q in X];c(k,T)
    return u
def forever():
    tone((.02,.03,.12),.9,(.10,.08,.30));room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.7);box((0,.55,.30),(1.25,1.9,.42),mat('bed',(.55,.28,.10),.6),None,.05);p=folk(4,(0,-.35,.50));p.b.rotation_euler=(0,0,0);z=[word('z',(.45+.2*i,.6,1.9+.25*i),.2+.08*i,mat('zz',WHITE,.6,emit=.4)) for i in range(3)];box((0,.9,.70),(.95,.45,.22),mat('pil',WHITE,.9),None,.09);c=S_(((0,-3.4,1.6),(0,0,1.15)),((0,-3.1,1.55),(0,0,1.15)),38)
    def u(k,t,T): p.sit();q=sin(T*2*pi*1.75);p.arm[0].rotation_euler=(-1.05-.55*q,.1,0);p.arm[1].rotation_euler=(-1.05+.55*q,-.1,0);p.h.rotation_euler=(-.05,.22,0);p.face('neutral',.3*bounce(T,.6),eyes='shut');c(k,T)
    return u
def bob_():
    square(ox=1.);b=folk(0);n=big67(0,.7,2.35,.5);X=[folk(1,(-1.1,.9,0),.6),folk(5,(1.15,1.0,0),-.6)];c=S_(((-.3,-3.9,1.2),(0,0,1.28)),((.1,-3.3,1.2),(0,0,1.28)),38)
    def u(k,t,T): n(T);h67(b,T,1.);b.face('neutral',0,b.idle(T));[(p.pose(head=(.05,.05*sin(T*3),0)),p.face('sad',0,p.idle(T))) for p in X];c(k,T)
    return u
def soup():
    room((.96,.80,.52),(.50,.27,.12),low=(.52,.72,.66),win='day');b=folk(0,(0,.35,.0));table(0,-.35,1.5,.7,.62);cyl((0,-.40,.70),.26,.12,mat('ktw',WHITE,.5),None,r2=.32,bev=.01);cyl((0,-.40,.765),.29,.01,mat('soupm',(.95,.40,.08),.25));sp=emp((0,-.20,-.45),b.arm[1]);tube([(0,.15,0),(0,-.25,0)],.018,mat('steel',(.6,.62,.66),.2,1),sp);sph((0,-.30,0),(.06,.08,.03),mat('steel'),sp,seg=14);D=[sph((0,0,0),1,mat('soupm'),None,seg=12) for _ in range(18)];St=[sph((x,-.285,z),(.045,.012,.045),mat('soupm'),b.h,seg=14) for x,z in((-.2,.40),(.16,.12),(.05,.45),(-.1,.05))];c=S_(((.2,-3.4,1.5),(0,0,1.12)),((0,-2.9,1.4),(0,0,1.15)),38)
    def u(k,t,T):
        h67(b,T,1.1);b.face('sad' if k>.4 else 'neutral',0,b.idle(T))
        for i,o in enumerate(D): q=(T*1.75+i/18)%1;o.location=((.15+.55*q)*cos(i*2.4),-.40+.3*q*sin(i*2.4),.76+1.5*q*(1-q)*(1+.5*sin(i)));o.scale=(.035*(1-.5*q),)*3
        c(k,T)
    return u
def klass(t2): 
    room((.60,.80,.66),(.52,.32,.16),wx=5);box((-.1,1.96,2.02),(2.9,.08,1.65),mat('bfr',(.45,.22,.08),.6),None,.02);box((-.1,1.91,2.02),(2.7,.05,1.47),mat('bb',(.035,.16,.10),.9),None,0);w=mat('chalk',(.95,.95,.88),.9);[word(a,(-.85+.375*i,1.87,2.40),.36,w) for i,a in enumerate('12345')];o=[word('6 7',(.0,1.87,1.0+.92),.40,w)];r=mat('chr_',(.95,.25,.15),.8);x=[box((0,1.86,1.92),(.75,.02,.05),r,None,0,(0,.5*d,0)) for d in(-1,1)];return folk(1,(.62,.85,0),-.15,glasses=True)
def teach4():
    p=klass(0);c=S_(((.3,-3.9,1.5),(.05,.4,1.55)),((0,-3.4,1.5),(.05,.4,1.55)),38)
    def u(k,t,T): p.pose((.2,.2),(.2,.2),head=(0,.08*sin(T*5),.2*sin(T*2)));p.face('shock',0);p.look(sin(T*8));c(k,T)
    return u
LW=[[0,.5,1.]]
def teach5():
    p=klass(0);m=mat('cn2',(1,.62,.05),.5,emit=.5);W=[word(a,(-.62,.6,1.62),.95,m,ext=.04) for a in '458'];c=S_(((.1,-3.3,1.45),(.05,.4,1.45)),((.05,-2.9,1.4),(.05,.4,1.45)),38)
    def u(k,t,T): i=0 if k<.32 else(1 if k<.62 else 2);[setattr(o,'hide_render',j!=i) for j,o in enumerate(W)];q=(k-(0,.32,.62)[i])/.3;W[i].scale=(.7+.3*back(q*2.5),)*3;p.pose((.3,.4),(.4+1.8*back(q*3),.3),z=.06*sin(pi*min(1,q*1.5)));say(p,'T',T,'joy',eyes='open');c(k,T)
    return u
def busafter():
    square(ox=1.2);m=mat('busm',(1,.62,.05),.4);b=emp((0,.9,0));box((0,0,1.25),(2.6,1.3,1.9),m,b,.16);box((0,-.66,1.62),(2.2,.05,.62),mat('busg',(.35,.62,.80),.15,emit=.1),b,.03);[sph((.45*d,-.70,1.62),(.10,.04,.15),mat('ktx',INK),b) for d in(-1,1)];[sph((.45*d+.03,-.74,1.68),(.035,.02,.045),mat('ktw',WHITE),b) for d in(-1,1)];BR=[box((.45*d,-.70,1.86),(.24,.03,.05),mat('ktx'),b,.01,(0,.35*d,0)) for d in(-1,1)];box((0,-.68,2.05),(1.9,.06,.32),mat('bsf',(.05,.05,.07),.5),b,.03);word('5 AND A HALF',(0,-.72,2.05),.22,mat('cn2',(1,.62,.05),.5,emit=.9),b);sph((0,-.70,1.02),(.14,.04,.10),mat('ktx'),b);[sph((.95*d,-.67,.80),(.13,.05,.13),mat('ktl',(1,.92,.65),.3,emit=1.2),b) for d in(-1,1)];[cyl((x,-.45,.30),.32,.25,mat('ktd',(.05,.05,.06),.7),b,(0,pi/2,0),v=26,bev=.03) for x in(-1.0,1.0)];c=S_(((-.4,-5.0,1.2),(0,0,1.35)),((.2,-4.2,1.4),(0,0,1.40)),37)
    def u(k,t,T): b.rotation_euler=(0,.025*sin(T*45),0);b.location=(.02*sin(T*51),.9+2.0*(1-ease(k*2)),0);c(k,T)
    return u
def gregask():
    square(ox=-.6);g=greg((.30,-.05,0),-.1);h=captain((-.60,.0,0),.3);c=S_(((.2,-3.7,1.2),(-.05,0,1.15)),((.1,-2.9,1.25),(.05,0,1.18)),39)
    def u(k,t,T): x=back(t/.25);g.pose((.3,.3),(1.8*x+.2*sin(T*9),-.1),head=(.05,.10*sin(T*4),.25));say(g,'R',T,'joy',eyes='open');g.look(-.8);h.pose(head=(0,0,.2));h.face('neutral',0,h.idle(T));h.look(.8);c(k,T)
    return u
def nicetry():
    square(ox=-.6);g=greg((.55,.1,0),-.5);h=captain((-.30,-.1,0),.1);c=S_(((0,-3.0,1.25),(-.05,0,1.18)),((-.1,-2.4,1.25),(-.10,0,1.20)),39)
    def u(k,t,T): h.pose((1.2,-.45),(1.2,-.45),head=(0,.06,.25*sin(T*7)*(k<.6)));say(h,'K',T,'neutral');g.pose(head=(.15,0,0));g.face('sad',0,g.idle(T));c(k,T)
    return u
def bday():
    p=living();h=captain((-.80,-.25,0),.4);b=emp((-1.05,1.86,1.35));f=[box((-1.5+.5*i,1.88,2.68-.10*(i%2)),(.26,.02,.26),mat('flag%d'%(i%3),((.90,.25,.2),(1,.70,.1),(.15,.5,.85))[i%3],.8),None,.0,(0,pi/4,0)) for i in range(7)];p.hat_('party');c=S_(((-.4,-4.0,1.4),(-.12,0,1.15)),((0,-3.5,1.35),(-.08,0,1.17)),39)
    def u(k,t,T): p.sit((.9,.4+.2*sin(T*6)),(.9,.4-.2*sin(T*6)),head=(0,.06*sin(T*4),0));p.face('joy',.3*bounce(T,2));h.pose((.3,2.0),(.3,2.0),z=.05*bounce(T,2));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def shock67():
    p=living();p.hat_('party');h=captain((-.75,-.30,0),.2);n=big67(-.05,-.2,2.25,.62,(.95,.06,.03),.5);c=S_(((0,-4.2,1.4),(-.08,0,1.30)),((0,-3.0,1.4),(-.08,0,1.35)),38)
    def u(k,t,T): x=back((k-.45)*7) if k>.45 else .001;[setattr(q,'scale',(max(.001,x),)*3) for q,_,_ in n.o];n(T,.4);p.sit((.7,.05),(.7,.05),head=(.05,0,.2));p.face('happy' if k<.5 else 'neutral',0,p.idle(T));h.pose((.2,.2) if k<.45 else (2.3,-.3),(.2,.2) if k<.45 else (2.3,-.3));say(h,'K',T,'happy' if k<.45 else 'shock');c(k,T)
    return u
def noparty():
    room((.42,.50,.66),(.38,.22,.14),low=(.28,.34,.46),win='dusk',key=.6);table(0,.05,1.9,.75,.60,(.42,.22,.10));p=grandpa((0,.72,.12),hat='party');[chair(x,y,r) for x,y,r in((-1.25,.15,1.3),(1.25,.15,-1.3),(-.75,-.75,3.0),(.75,-.75,3.3))];[cyl((x,-.05,.67),.07,.09,mat('cup%d'%i,q,.5)) for i,(x,q) in enumerate(((-.7,(.9,.25,.2)),(-.3,(.15,.5,.85)),(.3,(1,.7,.1)),(.7,(.2,.6,.3))))];b=[sph((x,1.2,2.2),(.20,.20,.25),mat('bal%d'%i,q,.25),None,seg=20) for i,(x,q) in enumerate(((-1.2,(.95,.15,.10)),(1.1,(1,.70,.05))))];c=S_(((0,-3.6,1.4),(0,0,1.05)),((0,-4.7,1.75),(0,0,1.05)),38)
    def u(k,t,T): p.sit((.8,0),(.8,0),head=(.12,0,.25*sin(T*.9)));p.look(sin(T*1.8));p.face('sad',0,p.idle(T));[setattr(o,'location',(o.location.x,1.2,2.2-.5*k+.02*sin(T+i))) for i,o in enumerate(b)];c(k,T)
    return u
def stay66():
    room((.42,.50,.66),(.38,.22,.14),low=(.28,.34,.46),win='dusk',key=.75);p=grandpa((.22,.0,0),-.08,hat='party');h=captain((-.62,-.05,0),.45);c=S_(((.1,-3.0,1.4),(.05,0,1.25)),((.15,-2.3,1.4),(.12,0,1.30)),40)
    def u(k,t,T): p.pose((.3,.35+.2*ease(k*3)),(.3,.35+.2*ease(k*3)),head=(.12,.04*sin(T*2),.12));say(p,'G',T,'sad' if k>.35 else 'happy');h.pose(head=(-.05,0,.25));h.face('sad',0,h.idle(T));h.look(.7,.6);c(k,T)
    return u
def notmine():
    room((.42,.50,.66),(.38,.22,.14),low=(.28,.34,.46),win='dusk',key=.8);h=captain();c=S_(((0,-2.6,1.2),(0,0,1.20)),((0,-1.8,1.2),(0,0,1.23)),40)
    def u(k,t,T): h.pose((.35,.7),(.35,.7),head=(.06,0,.35*sin(T*9)*(k<.35)));say(h,'K',T,'angry');c(k,T)
    return u
def bake():
    room((.96,.80,.52),(.50,.27,.12),low=(.52,.72,.66),win='day');table(0,-.35,1.7,.7,.60);h=captain((0,.30,.10));cyl((0,-.38,.74),.27,.22,mat('steel2',(.75,.77,.80),.3,.6),None,r2=.34);cyl((0,-.38,.835),.31,.02,mat('dough',(.98,.86,.62),.8));s=emp((0,-.38,.9));cyl((0,0,.22),.025,.6,mat('stick',(.45,.22,.08),.8),s);[sph((x,-.45,.68),(.05,.05,.065),mat('egg',(.95,.86,.76),.5)) for x in(-.65,-.52)];D=Dust((0,-.4,.8),60,(.6,.3,.4),(.95,.93,.88),4);fl=[sph((x,-.27,z),(.05,.012,.04),mat('flour',(.98,.97,.94),1.),h.h) for x,z in((.18,.15),(-.2,.3),(.05,.42))];c=S_(((.3,-3.4,1.6),(0,0,1.12)),((-.1,-2.9,1.5),(0,0,1.14)),38)
    def u(k,t,T): a=T*13;s.location=(.13*cos(a),-.38+.10*sin(a),.86);s.rotation_euler=(.25*sin(a),.25*cos(a),0);h.pose((1.3+.2*sin(a),-.30+.15*cos(a)),(1.3+.2*sin(a),-.30-.15*cos(a)),head=(.12,.05*cos(a),0));say(h,'K',T,'happy');h.look(0,-.6);D(T*1.6,1.5);c(k,T)
    return u
def bigcake():
    square(ox=.6);h=captain((0,-.45,0));e=gcake(None,(0,.9,0),1.9,6);c=S_(((0,-3.4,1.1),(0,0,1.0)),((.2,-5.6,1.2),(0,0,1.95)),36);f=confetti(40)
    def u(k,t,T): x=back(k*2.2);e.scale=(1.9,1.9,max(.02,1.9*x));h.pose((.3,2.2),(.3,2.2),z=.06*bounce(T,2.4),head=(0,.06*sin(T*5),0));say(h,'K',T,'joy',eyes='open');f(T);c(k,T)
    return u
def walk():
    square(ox=.2);h=captain();e=gcake(None,(0,0,0),.62,2);X=[folk(0,(-1.0,1.2,0)),folk(1,(1.0,1.3,0)),folk(4,(-1.6,2.3,0)),folk(5,(1.7,2.4,0))];c=S_(((.4,-4.3,1.2),(0,0,1.15)),((-.1,-3.4,1.2),(0,0,1.15)),37)
    def u(k,t,T): y=1.0-1.2*k;h.r.location.y=y;h.walk(T,1.5);[setattr(a,'rotation_euler',(-1.25,-.22*d,0)) for a,d in zip(h.arm,(1,-1))];e.location=(0,y-.52,.42+.02*sin(T*18));say(h,'K',T,'neutral');[(p.pose(head=(0,0,-.8*(1 if p.x0.x>0 else -1)*ease(k*2))),p.face('shock' if k>.4 else 'neutral',0,p.idle(T))) for p in X];c(k,T)
    return u
def mic():
    square(ox=.2);h=captain((0,-.1,0));m=emp((0,-.42,0));cyl((0,0,.44),.02,.88,mat('steel',(.6,.62,.66),.2,1),m);cyl((0,0,.02),.2,.04,mat('ktd',(.05,.05,.06),.7),m);sph((0,0,.93),(.075,.075,.09),mat('ktd'),m);c=S_(((0,-3.0,1.2),(0,0,1.15)),((0,-1.9,1.2),(0,0,1.22)),39)
    def u(k,t,T): h.pose((1.1,-.25),(1.1,-.25),head=(-.06,0,0));say(h,'K',T,'neutral');c(k,T)
    return u
def happy67():
    square(ox=.2);h=captain((-.45,-.2,0),.1);g=grandpa((.52,.05,0),-.15,hat='party');n=big67(0,.9,2.55,.72);e=gcake(None,(-.45,-.70,.42),.7,1);f=confetti(80);c=S_(((.1,-4.6,1.3),(0,0,1.38)),((-.05,-3.6,1.3),(0,0,1.38)),37)
    def u(k,t,T): f(T);n(T,.7);[setattr(q,'scale',(max(.001,back((k-.12)*6) if k>.12 else 0),)*3) for q,_,_ in n.o];h.pose((1.2,-.15),(1.2,-.15),z=.05*bounce(T,2.4),head=(-.08,.05*sin(T*5),0));e.location.z=.55+.05*bounce(T,2.4);say(h,'K',T,'joy',eyes='open');g.pose((.4,.5),(.4,.5));g.face('shock' if k<.6 else 'happy',0);g.look(-.8);c(k,T)
    return u
def uhoh():
    square(ox=.2);h=captain((0,-.1,0));c=S_(((0,-2.3,1.2),(0,0,1.12)),((0,-2.0,1.15),(0,0,1.08)),38)
    def u(k,t,T): j=.25*sin(T*40)*(k>.15);h.pose((1.05+j,.1),(1.05-j,.1),head=(.25 if k<.6 else 0,0,0));say(h,'K',T,'shock');h.look(.6*sin(T*5),-1.3 if k<.6 else 0);c(k,T)
    return u
def moving():
    square(ox=.2);h=captain((0,-.1,0));n=big67(0,.8,2.35,.6);X=[folk(0,(-1.0,1.0,0)),folk(5,(1.0,1.1,0))];c=S_(((.3,-3.8,1.2),(0,0,1.25)),((0,-3.1,1.2),(0,0,1.25)),38)
    def u(k,t,T): n(T);h67(h,T,1.1);say(h,'K',T,'shock');[(p.pose((2.3,-.3),(2.3,-.3)),p.face('shock',.5)) for p in X];c(k,T)
    return u
def runaway():
    square(ox=.2);h=captain((0,-.6,0));X=[folk(i,x) for i,x in((0,(-.8,.6,0)),(1,(.8,.7,0)),(4,(-.3,1.3,0)),(5,(.5,1.6,0)),(3,(-1.4,1.6,0)))]+[police6((1.5,1.8,0))];D=[Dust((0,0,0),12,(.3,.3,.2),(.9,.8,.65),30+i) for i in range(6)];c=S_(((0,-4.6,1.3),(0,0,1.15)),((0,-4.2,1.3),(0,0,1.15)),37)
    def u(k,t,T):
        h67(h,T,1.1);h.face('sad',0,h.idle(T))
        for i,p in enumerate(X): d=max(0,t-.06*i)*3.6;s=1 if p.x0.x>0 else -1;p.r.location=(p.x0.x+s*d,p.x0.y+.3*d,0);p.r.rotation_euler=(0,0,s*1.2);p.walk(T+i*.1,3.4,.9);[setattr(a,'rotation_euler',(-2.7+.3*sin(T*20+i),.3*w,0)) for a,w in zip(p.arm,(1,-1))];p.face('shock',.8);D[i].at=Vector(p.r.location);D[i](T*2,1)
        c(k,T)
    return u
def gstays():
    square('dusk',ox=.2);h=captain((-.55,-.1,0),.25);g=grandpa((.42,.05,0),-.25,hat='party');c=S_(((0,-4.4,1.35),(0,0,1.15)),((.05,-3.4,1.35),(0,0,1.2)),38)
    def u(k,t,T): h67(h,T,.8);h.h.rotation_euler=(0,0,.3);say(h,'K',T,'sad');h.look(.7,.4);g.pose((.2,.2),(.2,.2),head=(.08,0,-.15));g.face('happy',0,g.idle(T));g.look(-.8,-.2);c(k,T)
    return u
def gsays():
    square('dusk',ox=.2);h=captain((-.62,.0,0),.25);g=grandpa((.32,-.1,0),-.05,hat='party');n=big67(0,.9,2.55,.7);c=S_(((0,-3.6,1.35),(0,0,1.32)),((0,-3.0,1.35),(.05,0,1.36)),38)
    def u(k,t,T): n(T,1.);[setattr(q,'scale',(max(.001,back(k*4)),)*3) for q,_,_ in n.o];h67(g,T,1.1);say(g,'G',T,'joy',eyes='open');h67(h,T,1.);h.face('shock' if k<.5 else 'joy',0);c(k,T)
    return u
def solo(mk,mood='day',ox=0,s=0,bg=()):
    square(mood,ox=ox);p=mk();n=big67(0,.8,2.55,.6);c=S_(((.2,-3.6,1.25),(0,0,1.32)),((0,-3.0,1.25),(0,0,1.32)),38)
    def u(k,t,T): n(T);h67(p,T,1.1,s);p.face('joy',.5*bounce(T,1.75),eyes='open' if k<.5 else 'happy');c(k,T)
    return u
def momdance(): return solo(lambda:mom((0,0,0)),ox=1.)
def teachdance(): return solo(lambda:folk(1,(0,0,0),glasses=True),ox=-1.)
def policedance(): return solo(lambda:police6((0,0,0)),ox=.6)
def group(): return [captain((0,-.35,0)),grandpa((-.80,.10,0),hat='party'),mom((.80,.10,0)),folk(0,(-.35,1.1,0)),folk(1,(.42,1.1,0),glasses=True),police6((1.45,1.2,0)),folk(4,(-1.45,1.2,0)),folk(5,(0,2.1,0)),greg((-1.0,2.2,0)),folk(2,(1.9,2.6,0))]
def alldance():
    square();X=group();n=big67(0,3.2,3.4,1.1);f=confetti(80);c=S_(((-.4,-5.0,1.3),(0,0,1.45)),((.3,-4.4,1.5),(0,0,1.50)),36)
    def u(k,t,T): n(T);f(T);[(h67(p,T,1.1),p.face('joy',max(.3*bounce(T,1.75),tk('C',T)),eyes='open' if i%2 else 'happy')) for i,p in enumerate(X)];c(k,T)
    return u
def nocurse():
    square();X=group()[:5];h=X[0];c=S_(((.1,-3.6,1.25),(0,0,1.18)),((0,-2.7,1.25),(0,0,1.2)),38)
    def u(k,t,T): [(h67(p,T,.8),p.face('joy',.2)) for p in X[1:]];h.pose((.5,.7),(1.6*back(k*3),.35),head=(0,.06*sin(T*4),0));say(h,'K',T,'happy');c(k,T)
    return u
def dance2():
    square('dusk');X=group()[:7];n=big67(0,3.0,3.2,.9);L=[light((x,-1,3),(x*.4,0,.5),90,.6,q) for x,q in((-2,(1,.3,.6)),(2,(.3,.6,1)))];c=S_(((.4,-4.4,.8),(0,0,1.25)),((-.3,-4.2,1.2),(0,0,1.3)),36)
    def u(k,t,T): n(T);[(h67(p,T,1.2,0 if i%2 else pi),p.face('joy',.4*bounce(T,1.75))) for i,p in enumerate(X)];[setattr(l.data,'energy',60+120*max(0,sin(T*11+i*pi))) for i,l in enumerate(L)];say(X[0],'K',T,'joy',eyes='open');c(k,T)
    return u
def hundred():
    room((.62,.50,.34),(.34,.17,.08),win=None,key=.85);J=[]
    for i,(x,z,h_) in enumerate(((-.78,2.05,'top'),(.0,2.05,None),(.78,2.05,None))):
        frame(x,z,.68,.86,1.95,(.70,.45,.14),(.80,.72,.55));p=[lambda q:folk(2,q),lambda q:grandpa(q),lambda q:folk(3,q)][i]((x,1.86,z-.40));p.r.scale=(.40,.10,.40);p.face('shock',0);p.pose((2.3,-.2),(2.3,-.2));J.append(p)
        word(('1926','1960','1998')[i],(x,1.88,z-.55),.15,mat('chalk',(.95,.95,.88),.9))
    h=captain((0,.0,0));c=S_(((-.7,-2.6,1.75),(-.35,0,1.55)),((.5,-2.9,1.7),(.2,0,1.50)),37)
    def u(k,t,T): h.pose((.1,.1),(1.9,.9),head=(-.05,0,.5*sin(T*2)));say(h,'K',T,'neutral');c(k,T)
    return u
def together():
    square('dusk');h=captain((-.42,-.2,0),.12);g=grandpa((.42,-.1,0),-.12,hat='party');X=[mom((-1.25,.8,0)),folk(0,(1.3,.9,0)),greg((0,1.3,0))];c=S_(((0,-4.0,1.3),(0,0,1.2)),((0,-3.0,1.3),(0,0,1.22)),38)
    def u(k,t,T): [(h67(p,T,.7,f=1.2),p.face('joy',.1)) for p in X];h67(h,T,.7,f=1.2);h.h.rotation_euler=(0,0,.25);say(h,'K',T,'joy',eyes='open');h67(g,T,.7,f=1.2);g.h.rotation_euler=(.05,0,-.25);g.face('joy',.2);c(k,T)
    return u
def momstop():
    room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.9);m=mom((.35,-.05,0),-.05);h=captain((-.62,.15,0),.1);g=greg((1.2,.7,0),-.1);c=S_(((.1,-3.6,1.35),(.03,0,1.2)),((.2,-2.8,1.35),(.15,0,1.25)),38)
    def u(k,t,T): m.pose((2.35,-.32),(2.35,-.32),head=(.05,.05*sin(T*3),0));say(m,'M',T,'sad',eyes='shut' if sin(T*2)>.5 else 'open');[(h67(p,T,1.1),p.face('joy',.4*bounce(T,1.75))) for p in(h,g)];c(k,T)
    return u
def newrule():
    square();b=emp((.55,.9,1.95));box((0,0,0),(1.25,.10,.95),mat('ban_',WHITE,.7),b,.05);word('NEVER SAY',(0,-.07,.24),.18,mat('ktx',INK),b);word('HUSS',(0,-.07,-.12),.42,mat('proh',(.88,.05,.04),.5),b);cyl((.55,.95,.75),.05,1.5,mat('lampm',(.05,.07,.08),.5));h=captain((-.42,-.1,0),.12);c=S_(((.1,-4.0,1.3),(.02,0,1.32)),((0,-3.3,1.3),(.02,0,1.32)),38)
    def u(k,t,T): h.pose((.2,.2),(1.7,.55+.1*sin(T*8)),head=(0,.05*sin(T*4),-.1));say(h,'K',T,'happy' if k<.6 else 'neutral');c(k,T)
    return u
def whathuss():
    square(ox=-.6);g=greg((0,0,0));c=S_(((0,-2.8,1.2),(0,0,1.15)),((0,-2.2,1.2),(0,0,1.18)),39)
    def u(k,t,T): g.pose((.4,.7),(.4,.7),head=(0,.15,0));say(g,'R',T,'neutral');g.brow[0].location.z+=.04;c(k,T)
    return u
def gregno():
    square(ox=-.6);g=greg((.40,.35,0),-.1);h=captain((-.45,-.35,0),.0);c=S_(((0,-3.4,1.2),(0,0,1.25)),((0,-2.2,1.2),(-.15,0,1.2)),38)
    def u(k,t,T): x=1+.7*ease((k-.15)*1.8);g.h.scale=(x,)*3;j=.04*sin(T*40);g.pose((.6,1.2),(.6,1.2),head=(0,j,0));g.face('shock',0);h.pose((2.6,.35),(2.6,.35),head=(-.05,j,0),z=.05*bounce(T,4));say(h,'K',T,'shock');c(k,T)
    return u
