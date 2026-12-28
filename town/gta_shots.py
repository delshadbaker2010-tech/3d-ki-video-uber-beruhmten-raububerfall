"""shots of "gta" (Captain in the race)"""
from town import *
import lib,forget_shots as _F
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
SH=[(0,0,'open_'),(0,7,'notme'),(1,0,'teach'),(2,0,'police'),(3,0,'gramps'),(3,5,'redlight'),(4,0,'momno'),(6,0,'alone'),(6,7,'soap'),(7,0,'message'),(8,0,'rival1'),(9,0,'laugh'),(10,0,'gregking'),(11,0,'nopads'),(12,0,'realcars'),(13,0,'bobkart'),(14,0,'backwards'),(15,0,'loading'),(17,0,'looks'),(18,0,'drive1'),(18,4,'drive2'),(18,6,'drive3'),(19,0,'rainy'),(20,0,'passing'),(21,0,'finish'),(22,0,'wheel'),(22,7,'water'),(23,0,'choice'),(24,0,'stopped'),(25,0,'rival2'),(26,0,'respawn'),(27,0,'night'),(28,0,'cameback'),(29,0,'allout'),(30,0,'oneday'),(31,0,'update'),(32,0,'nevermind')]
SHOE=(.88,.14,.06)
def pad(p,c=(.10,.55,.95)):
    """hand-held console with a glowing screen, held in front of the chest"""
    e=emp((0,-.43,.22),p.t,(.45,0,0));box((0,0,0),(.40,.06,.20),mat('pad%.2f'%c[0],c,.4),e,.035);box((0,.034,0),(.22,.01,.14),mat('padscr',(.5,.9,1),.4,emit=2.),e,0);box((0,-.034,0),(.12,.01,.05),mat('padlogo',WHITE,.5),e,.01);return e
def play(p,T,s=0): p.pose((1.05+.05*sin(T*15+s),-.30),(1.05+.05*sin(T*17+s+1),-.30),head=(.24,.03*sin(T*3+s),0));p.look(.6*sin(T*5+s),-1.3)
def rival(loc=(0,0,0),rz=0,**k):
    p=P(loc,rz,1.02,**dict(dict(skin=(.70,.40,.24),top=(.04,.045,.05),coat=(.35,.75,.08),pants=(.05,.05,.07),shoes=(.35,.75,.08),hair=(.92,.90,.86),cut='spike',brow=(.05,.04,.03)),**k));return p
def goggles(p): m=mat('gog',(.05,.05,.06),.35);g=mat('gogl',(.35,.95,.25),.15,emit=.25);box((0,.02,.41),(.65,.58,.055),m,p.h,.02);[box((.14*d,-.29,.41),(.21,.05,.13),m,p.h,.03) or box((.14*d,-.318,.41),(.16,.015,.085),g,p.h,.02) for d in(-1,1)]
def goggled(*a,**k): p=rival(*a,**k);goggles(p);return p
class Kart:
    def __init__(s,loc=(0,0,0),rz=0,c=(.60,.30,.10),driver=None,num=None,wood=False,k=1.):
        e=s.e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;b=s.b=emp((0,0,0),e);m=mat('kt%.2f%.2f%.2f'%c,c,.45);d=mat('ktd',(.05,.05,.06),.7);w=mat('ktw',WHITE,.6)
        box((0,.05,.30),(.80,1.50,.14),m,b,.05);box((0,-.62,.47),(.66,.42,.34),m,b,.09);[box((.37*q,.12,.46),(.09,.95,.24),m,b,.04) for q in(-1,1)];box((0,.70,.62),(.74,.12,.62),m,b,.06);box((0,-.86,.30),(.92,.10,.14),w,b,.04)
        if wood: [box((0,-.62+.30*i,.385),(.82,.03,.16),mat('ktn',(.32,.14,.05),.8),b,.01) for i in(1,3)];fl=mat('flagr',(.90,.14,.06),.8);cyl((.30,.72,1.25),.014,.9,mat('stick',(.45,.22,.08),.8),b);box((.30,.90,1.58),(.02,.36,.22),fl,b,.01)
        [sph((.21*q,-.835,.50),(.075,.04,.075),mat('ktl',(1,.92,.65),.3,emit=1.2),b,seg=18) for q in(-1,1)]
        if num: cyl((0,-.84,.50),.13,.02,w,b,(pi/2,0,0));word(num,(0,-.855,.50),.19,mat('ktx',INK),b)
        s.st=emp((0,-.36,.74),b,(-.5,0,0));tor((0,0,0),.16,.026,d,s.st,(pi/2,0,0));cyl((0,.0,0),.035,.05,d,s.st,(pi/2,0,0));s.w=[]
        for x,y in((-.50,-.52),(.50,-.52),(-.50,.60),(.50,.60)): q=emp((x,y,.22),e);s.w.append(q);cyl((0,0,0),.22,.15,d,q,(0,pi/2,0),v=26,bev=.03);cyl((0,0,0),.11,.165,w,q,(0,pi/2,0),v=20);[box((0,.06*cos(a),.06*sin(a)),(.175,.03,.03),d,q,.005) for a in(0,2.1,4.2)]
        s.p=driver
        if driver: driver.r.parent=b;driver.r.location=(0,.22,.30);driver.r.rotation_euler=(0,0,0)
    def drive(s,T,v=1.,steer=0.,b=1.):
        for i,q in enumerate(s.w): q.rotation_euler=(T*14*v,0,.45*steer if i<2 else 0)
        s.b.location.z=.025*b*abs(sin(T*17))+.012*b*sin(T*31);s.b.rotation_euler=(.012*b*sin(T*13),.05*steer,0);s.st.rotation_euler=(-.5,-1.2*steer,0)
        if s.p: s.p.sit((1.22,-.18+.10*steer),(1.22,-.18-.10*steer),head=(.02*sin(T*17),-.10*steer,.18*steer),lean=(0,-.10*steer,0))
def banner(t,y=2.0,w=3.4,h=3.2,c=(.90,.14,.06)):
    e=emp((0,y,0));p=mat('bpole',WHITE,.6);[cyl((d*w/2,0,h/2+.2),.06,h+.4,p,e) for d in(-1,1)];box((0,0,h),(w,.08,.62),mat('ban%.2f'%c[0],c,.7),e,.02);word(t,(0,-.05,h),.42,mat('bnt',WHITE,.7),e)
    for i in range(16):
        for j in(0,1): box((-w/2+.11+i*(w-.02)/16,-.03,h-.40-.1*j),(w/16,.06,.10),mat('chk%d'%((i+j)%2),((.03,.03,.035),WHITE)[(i+j)%2],.7),e,0)
    return e
class Street:
    """road whose sides roll past; the cart stays in the middle of the picture"""
    def __init__(s,mood='day',L=26,sea=False):
        if mood=='day': tone((.10,.42,.95),.62,(.62,.85,1));sun((.95,.25,-.55),4.2,(1,.90,.74));light((0,-4.8,2.2),(0,0,.9),70,2.5,(1,.87,.74))
        elif mood=='rain': tone((.16,.20,.28),.8,(.34,.38,.45));sun(e=1.0,col=(.72,.80,.95));light((0,-4,2.4),(0,0,.9),60,2.2,(.9,.95,1))
        else: tone((.28,.12,.38),.8,(1,.42,.18));sun((1.15,.2,.7),3.,(1,.58,.30))
        lit=mood!='day';s.L=L;box((0,20,-.06),(80,80,.1),mat('gras',(.25,.46,.12) if mood=='day' else (.12,.22,.12),.95),None,0);box((0,20,-.03),(4.6,80,.08),mat('road',(.17,.17,.19),.9),None,0);[box((2.45*d,20,.03),(.40,80,.12),mat('kerb',(.82,.78,.70),.8),None,.02) for d in(-1,1)];s.g=[]
        def grp(y,f): a=set(lib.S.objects);e=emp((0,0,0));f();[setattr(o,'parent',e) for o in lib.S.objects if o not in a and o is not e and o.parent is None];s.g.append((e,y))
        for i in range(13): grp(i*2.,lambda:box((0,0,.015),(.14,1.0,.012),mat('dash',WHITE,.8),None,0))
        for i in range(6):
            y=i*L/6
            grp(y,lambda:house(-4.35,0,PAL[i],2.2,2.5+.45*(i%3),((.62,.16,.08),(.14,.28,.42),(.50,.22,.10))[i%3],i,lit))
            grp(y+1.2,lambda:house(4.35,0,PAL[(i+3)%6],2.2,2.7+.4*((i+1)%3),((.14,.28,.42),(.50,.22,.10),(.62,.16,.08))[i%3],i+1,lit))
            grp(y+2.2,lambda:(tree(-3.05,0,.75),lamp(3.0,.3,lit)) if i%2 else(tree(3.1,0,.8,(.20,.48,.10)),lamp(-3.0,.3,lit)))
        cc=(.97,.97,.98) if mood=='day' else(1,.55,.45)
        if mood!='rain': cloud(-5,34,11,2.2,cc);cloud(6,36,14,2.6,cc);cloud(1,38,17,1.8,cc)
        s(0)
    def __call__(s,d):
        for e,y in s.g: e.location.y=(y+d)%s.L-5.2
def cap_kart(loc=(0,0,0),rz=0): h=captain();return Kart(loc,rz,(.62,.30,.09),h,'1',True),h
def lines3(T,k=1.):
    m=mat('spd',(.95,.97,1),.5,emit=1.)
    if not hasattr(lines3,'o') or lines3.s!=id(lib.S.camera): lines3.o=[box((0,0,-9),(.012,.9,.012),m,None,0) for _ in range(14)];lines3.s=id(lib.S.camera)
def bigscreen(y=2.6,z=2.9,w=3.3,h=2.2): e=emp((0,y,z));box((0,.06,0),(w+.24,.16,h+.24),mat('bsf',(.05,.05,.07),.5),e,.05);[cyl((d*w*.35,.1,-z/2-h/4),.08,z,mat('bsf'),e) for d in(-1,1)];box((0,-.02,0),(w,.04,h),mat('bss',(.10,.30,.08),.6,emit=.6),e,0);return e
# ---- the shots
def open_():
    square();h=captain();X=crowd_();[pad(p,c) for p,c in zip(X,((.10,.55,.95),(.95,.35,.10),(.55,.20,.85),(.95,.75,.1),(.1,.7,.4),(.9,.15,.3)))];c=S_(((-.5,-3.6,.95),(0,0,1.05)),((.25,-4.5,1.35),(0,0,1.10)),34)
    def u(k,t,T):
        a=back(t/.35);[(play(p,T,i),p.face('neutral',0,p.idle(T))) for i,p in enumerate(X)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def notme():
    square();h=captain((0,-.2,0));X=crowd_(((0,(-.85,.25,0)),(5,(.85,.25,0)),(2,(0,1.2,0)),(4,(1.4,1.3,0))));[pad(p) for p in X];c=S_(((.2,-3.6,1.2),(0,0,1.10)),((0,-2.7,1.2),(0,0,1.16)),38)
    def u(k,t,T): [(play(p,T,i),p.face('happy',0,p.idle(T))) for i,p in enumerate(X)];h.pose((.5,.55),(.5,.55),head=(.03,.10,.4*sin(T*3)));say(h,'K',T,'sad');h.look(sin(T*3));c(k,T)
    return u
def teach():
    room((.60,.80,.66),(.52,.32,.16),wx=5);box((-.1,1.96,2.02),(2.9,.08,1.65),mat('bfr',(.45,.22,.08),.6),None,.02);box((-.1,1.91,2.02),(2.7,.05,1.47),mat('bb',(.035,.16,.10),.9),None,0);w=mat('chalk',(.95,.95,.88),.9);word('1 + 1 =',(-.1,1.87,2.58),.32,w);word('ASK YOUR DAD',(-.1,1.87,2.27),.29,w)
    p=folk(1,(0,.45,0),glasses=True);pad(p,(.95,.35,.10));table(0,-.45,1.5,.6,.60);[box((-.45+.03*i,-.45,.67+.07*i),(.42,.30,.065),mat('bk%d'%i,q,.6),None,.01,(0,0,.2*i)) for i,q in enumerate(((.8,.15,.1),(.1,.35,.7),(.95,.65,.1)))];c=S_(((.3,-4.7,1.75),(0,.4,1.42)),((0,-4.1,1.75),(0,.4,1.42)),40)
    def u(k,t,T): play(p,T);p.b.location.z=.05*bounce(T,3);p.face('joy',.4*bounce(T,2),eyes='open');p.look(sin(T*6),-1.2);c(k,T)
    return u
def police():
    room((.42,.60,.86),(.36,.30,.28),low=(.16,.28,.55),wx=5);box((-.1,1.95,2.45),(1.9,.06,.50),mat('psg',(.06,.14,.45),.6),None,.03);word('POLICE',(-.1,1.90,2.45),.36,mat('chalk',(.95,.95,.88),.9));armchair(-.55,.35,.12,(.45,.16,.07));o=folk(6,(-.55,.18,.33),.12,top=(.06,.14,.45),pants=(.04,.07,.20),hat='cap');[m.__getitem__(0) for m in ()];bs(o.M('hat','cp',(0,0,0)))['Base Color'].default_value=(.04,.08,.30,1);o.A('torso',cyl((.14,-.175,.36),.06,.02,mat('gold',(1,.72,.25),.25,1),o.t,(pi/2,0,0),6));pad(o)
    th=P((1.2,.95,0),0,1.05,skin=(.80,.48,.30),top=(.90,.88,.84),stripe=(.05,.05,.06),pants=(.06,.06,.07),shoes=(.05,.05,.05),hair=(.05,.05,.06),cut='short');th.A('head',box((0,-.255,.285),(.60,.05,.17),mat('mask_',(.03,.03,.035),.8),th.h,.02));th.f.location.y-=.015;sf=emp((0,-.55,.40),th.t);box((0,0,0),(.62,.46,.62),mat('safe',(.35,.38,.42),.35,.6),sf,.04);cyl((0,-.25,.02),.13,.05,mat('steel',(.6,.62,.66),.2,1),sf,(pi/2,0,0));word('$',(-.2,-.24,.20),.14,mat('gold'),sf);c=S_(((-.2,-4.4,1.4),(.02,.3,1.22)),((.15,-4.0,1.4),(.10,.3,1.22)),39)
    def u(k,t,T): o.sit((1.05+.05*sin(T*15),-.30),(1.05,-.30),head=(.24,.04*sin(T*3),0));o.face('happy',0,o.idle(T));o.look(.5*sin(T*5),-1.3);x=lerp(1.75,.72,ease(k*1.2));th.r.location.x=x;th.walk(T,1.3,.0);[setattr(q,'rotation_euler',(-1.35,-.15*d,0)) for q,d in zip(th.arm,(1,-1))];th.leg[0].rotation_euler.x=.45*sin(T*8);th.leg[1].rotation_euler.x=-.45*sin(T*8);th.face('happy');th.look(-1);c(k,T)
    return u
def gramps():
    p=living();pad(p,(.95,.35,.10));h=captain((-.85,-.15,0),.7);c=S_(((-.4,-4.0,1.4),(-.12,0,1.10)),((-.05,-3.4,1.3),(-.08,0,1.12)),39)
    def u(k,t,T): p.sit((1.05+.06*sin(T*11),-.32),(1.05,-.32),head=(.10,.10*sin(T*3),0),lean=(0,.06*sin(T*3),0));p.face('joy',.3*bounce(T,2),eyes='open');p.look(sin(T*3),-.6);h.pose((.1,.2),(.1,.2),head=(0,0,.2));say(h,'K',T,'happy');h.look(.8,-.3);c(k,T)
    return u
def redlight():
    """inside the game: a slow car waits, all the others honk"""
    s=Street();g=grandpa();K=Kart((0,-.3,0),0,(.10,.42,.22),g,'80');X=[Kart((x,y,0),0,cc,folk(i)) for i,x,y,cc in((4,-.95,2.0,(.95,.35,.10)),(5,.75,1.9,(.95,.75,.10)),(0,-.1,3.8,(.85,.15,.35)))];cyl((1.35,-.75,1.15),.05,2.3,mat('lampm',(.05,.07,.08),.5));box((1.35,-.75,2.35),(.34,.26,.86),mat('lampm'),None,.05);[sph((1.35,-.89,2.62-.26*i),(.10,.05,.10),mat('tl%d'%i,cc,.3,emit=e),None) for i,(cc,e) in enumerate((((1,.06,.03),5),((.35,.25,.02),0),((.02,.25,.06),0)))];w=[word('HONK!',(x,1.6,z),.34,mat('hk',WHITE,.5,emit=.5)) for x,z in((-1.05,2.15),(.62,2.55),(-.2,3.05))];c=S_(((.55,-5.0,1.7),(.12,0,1.30)),((-.2,-4.5,1.6),(.12,0,1.32)),39)
    def u(k,t,T):
        s(0);K.drive(0,0,0,.2);g.sit((1.22,-.18),(1.22,-.18),head=(0,.05*sin(T*2),0));g.face('happy',0,g.idle(T))
        for i,q in enumerate(X): q.drive(0,0,0,0);q.p.sit((1.1,-.1),(2.4+.4*sin(T*16+i),.3),head=(0,0,.15*sin(T*9+i)));q.p.face('angry',.7*bounce(T+i*.2,3))
        for i,o in enumerate(w): z=.6+.55*bounce(T+i*.21,2.4);o.scale=(z,)*3;o.rotation_euler=(pi/2,.15*sin(T*9+i),0)
        c(k,T)
    return u
def momno():
    room((.96,.80,.52),(.50,.27,.12),low=(.52,.72,.66),win='day');m=mom((.30,.05,0),-.15);h=captain((-.55,-.25,0),.55);b=emp((0,-.60,.26),m.t);box((0,0,0),(.50,.08,.66),mat('gbox',(.10,.12,.35),.5),b,.02);word('GTA 6',(0,-.045,.12),.17,mat('gb1',(1,.62,.10),.5,emit=.4),b);cyl((.0,-.045,-.16),.11,.012,mat('gb2',(.88,.06,.05),.5),b,(pi/2,0,0));word('18',(0,-.056,-.16),.13,mat('bnt',WHITE,.7),b);c=S_(((-.2,-3.9,1.35),(-.06,0,1.15)),((.1,-3.0,1.3),(.02,0,1.20)),39)
    def u(k,t,T): q=1 if tk('M',T)>.08 else 0;x=ease(k*3);m.pose((1.30*x,-.12),(1.30*x,-.12),head=(.10,.06*sin(T*9)*q,.10));say(m,'M',T,'angry' if k>.35 else 'neutral');h.pose((2.0+.2*sin(T*8),-.1),(2.0-.2*sin(T*8),-.1) if k<.45 else (.1,.1),head=(-.18 if k<.45 else .15,0,-.2));say(h,'K',T,'happy' if k<.45 else 'sad');h.look(.6,1);c(k,T)
    return u
def alone():
    square('dusk');h=captain((0,-.1,0));b=sph((.7,-.3,.16),.16,mat('ball',(.92,.20,.08),.5));wd=[box((x,6.0,z),(.62,.04,.6),mat('tvglow%d'%i,(.25,.65,1),.5,emit=2.6),None,.02) for i,(x,z) in enumerate(((-1.7,2.0),(2.85,2.0)))] and [];c=S_(((.2,-3.0,1.15),(0,0,1.05)),((0,-5.2,1.6),(0,0,1.15)),37)
    def u(k,t,T): h.pose((.05,.10),(.05,.10),.0,.5*max(0,sin(T*3)),head=(.14,0,.4*sin(T*1.2)));say(h,'K',T,'sad');h.look(sin(T*1.2),-.4);b.location=(.45+.25*k,-.45,.16);b.rotation_euler=(0,T,0);c(k,T)
    return u
def soap():
    s=Street('day');K,h=cap_kart();c=S_(((-1.2,-4.4,1.4),(0,0,.95)),((.9,-3.9,1.2),(0,0,1.0)),38)
    def u(k,t,T): s(T*3.2);K.drive(T,.5,.5*sin(T*2.2));say(h,'K',T,'happy');c(k,T)
    return u
def message():
    square();e=bigscreen();w=mat('bnt',WHITE,.7);r=word('INCOMING',(0,-.06,.45),.42,w,e);q=word('MESSAGE!',(0,-.06,-.05),.42,w,e);X=[folk(0,(-.95,.0,0),pi+.15),folk(1,(.95,.1,0),pi-.15)];h=captain((0,-.35,0),.0);c=S_(((.3,-4.6,1.2),(0,0,1.65)),((-.2,-5.2,1.4),(0,0,1.85)),37)
    def u(k,t,T): z=1+.08*sin(T*12);r.scale=q.scale=(z,)*3;cheer(X,T,'shock',.2);x=ease(k*2.5-.6);h.pose((.2,.3),(.2,.3),head=(-.2*x,0,1.2*x));say(h,'K',T,'neutral');c(k,T)
    return u
def rival1():
    square();e=bigscreen(1.0,1.75,3.6,4.2);bs(mat('bss',(.10,.30,.08),.6,emit=.6))['Base Color'].default_value=(.06,.22,.05,1);p=goggled((0,.25,.02));p.r.scale=(1.55,)*3;light((0,-2.6,1.9),(0,.4,1.5),60,1.2,(.8,1,.75));w=word('YOUR TOWN  vs  US',(0,.90,3.42),.27,mat('bnt',WHITE,.7));c=S_(((.2,-4.9,1.7),(0,0,1.85)),((-.05,-3.9,1.7),(0,0,1.80)),36)
    def u(k,t,T): q=.12*sin(T*9);on=k>.80;p.pose((.3,.25) if not on else (1.0,1.7),(1.65+q,-.25) if not on else (1.0,1.7),head=(.05,.08*sin(T*4),.1*sin(T*3)),lean=(.05,0,0),z=.03*bounce(T,2));say(p,'S',T,'angry' if on else 'happy');c(k,T,)
    return u
def laugh():
    square(ox=.3);X=crowd_(((0,(-.72,0,0)),(1,(.70,.05,0)),(2,(0,.95,0)),(4,(1.35,1.1,0)),(3,(-1.35,1.1,0))));[pad(p) for p in X[:2]];c=S_(((-.2,-3.9,1.1),(0,0,1.2)),((.1,-3.3,1.2),(0,0,1.25)),37)
    def u(k,t,T):
        for i,p in enumerate(X): b=bounce(T+i*.11,3);p.pose((1.0,-.25),(1.0,-.25) if i<2 else (2.4,.3),z=.08*b,head=(-.25*b,.05*sin(T*9+i),0));p.face('joy',.6*b)
        c(k,T)
    return u
def gregking():
    square(ox=-.6);g=greg((0,0,.62));X=[folk(6,(-.36,.12,0)),folk(2,(.40,.12,0),hat=None)];cy=[pad(X[0])];pd=emp((0,-.17,-.52),g.arm[1]);box((0,0,0),(.40,.06,.20),mat('pad0.10',(.10,.55,.95),.4),pd,.035);c=S_(((.2,-4.2,1.2),(0,0,1.55)),((-.05,-3.2,1.4),(0,0,1.62)),38);tr=mat('goldc',(1,.70,.12),.3,.6);cr=emp((0,0,.60),g.h);cyl((0,0,0),.27,.13,tr,cr);[cyl((.23*cos(a),.23*sin(a),.12),.055,.14,tr,cr,(0,0,0),4,.005) for a in [i*2*pi/7 for i in range(7)]]
    def u(k,t,T): b=bounce(T,2.4);g.pose((.3,1.9+.2*sin(T*8)),(.3,2.5+.2*sin(T*9)),z=.05*b,head=(-.05,.08*sin(T*5),0));say(g,'R',T,'joy',eyes='open');[(p.pose((.4,2.5),(.4,2.5),z=.05*b),p.face('joy',.4*b)) for p in X];c(k,T)
    return u
def nopads():
    square(ox=.5);banner('START',1.9);X=crowd_(((0,(-.72,0,0)),(1,(.72,.05,0)),(4,(0,.55,0))));q=[word('?',(x,0,z),.42,mat('qm',(.95,.06,.03),.5,emit=.5)) for x,z in((-.72,2.12),(.72,2.05),(0,1.95))];c=S_(((-.2,-4.6,1.2),(0,0,1.40)),((.15,-3.9,1.25),(0,0,1.42)),37)
    def u(k,t,T):
        for i,(p,o) in enumerate(zip(X,q)): p.pose((.8+.1*sin(T*5+i),.35),(.8,.35),head=(.12,.10*sin(T*3+i),.5*sin(T*2.2+i*2)));p.face('shock' if k>.5 else 'neutral',0,p.idle(T));p.look(sin(T*3+i),-.6);z=back((t-.35-.15*i)/.25);o.scale=(max(.001,z),)*3;o.rotation_euler=(pi/2,.2*sin(T*5+i),0)
        c(k,T)
    return u
KC=((.95,.35,.10),(.95,.75,.10),(.85,.15,.35),(.12,.50,.88))
def realcars():
    square(ox=.5);banner('START',1.9);K=[Kart((x,y,0),0,cc,None,n) for x,y,cc,n in((-.62,-.1,KC[0],'7'),(.62,-.1,KC[3],'3'),(0,1.1,KC[1],'5'))];c=S_(((-1.3,-3.0,.5),(-.3,0,.6)),((.4,-4.5,1.5),(0,0,1.2)),35)
    def u(k,t,T): [q.drive(0,0,.4*sin(T*4+i),.3) for i,q in enumerate(K)];c(k,T)
    return u
def bobkart():
    square(ox=1.1);p=folk(0);K=Kart((0,0,0),-.1,KC[0],p,'7');w=word('PRESS START',(0,-.1,2.05),.26,mat('qm',(.95,.06,.03),.5,emit=.5));c=S_(((.6,-3.6,1.4),(0,0,1.15)),((.2,-3.0,1.35),(0,0,1.15)),39)
    def u(k,t,T): K.drive(0,0,0,.5);b=bounce(T,4);p.sit((1.15,-.1),(1.0+.45*b,-.45),head=(.22,0,.2*sin(T*4)));p.face('neutral' if k<.6 else 'angry',.3*b);p.look(sin(T*6),-1.2);w.hide_render=(t*3)%1>.6;c(k,T)
    return u
def backwards():
    s=Street();p=folk(1,glasses=True);K=Kart((0,0,0),0,KC[2],p,'5');c=S_(((-.6,-4.6,1.5),(0,0,1.0)),((.4,-4.2,1.4),(0,0,1.0)),38);X=[folk(4,(-1.75,1.2,0),.5),folk(6,(1.85,.5,0),-.6)]
    def u(k,t,T):
        d=t*5.5;s(-d);K.e.location=(.35*sin(T*5),-1.0+4.2*k,0);K.e.rotation_euler=(0,0,.22*sin(T*5+1));K.drive(-T,.9,sin(T*5));p.face('shock',.6+.4*bounce(T,3),big=1.1);p.sit((2.2+.3*sin(T*14),.4),(2.2-.3*sin(T*14),.4))
        for i,q in enumerate(X): q.r.location.y=(1.2,.5)[i]+3-d;q.pose((.4,2.2),(.4,2.2),z=.3*bounce(T,3));q.face('shock',.5)
        c(k,T)
    return u
def loading():
    square(ox=-.8);g=greg();K=Kart((0,0,0),.1,KC[3],g,'3');e=emp((0,-.25,2.10));box((0,0,0),(1.24,.05,.20),mat('lb0',(.05,.05,.07),.5),e,.03);b=box((0,-.03,0),(1.,.03,.12),mat('lb1',(.20,.95,.30),.4,emit=1.4),e,.01);w=word('LOADING...',(0,-.03,.26),.22,mat('bnt',WHITE,.7),e);n=word('99%',(0,-.06,0),.15,mat('ktx',INK),e);X=[folk(5,(-1.4,1.6,0)),folk(3,(1.4,1.7,0))];c=S_(((.4,-4.0,1.4),(0,0,1.30)),((-.1,-2.9,1.4),(0,0,1.36)),39)
    def u(k,t,T): K.drive(0,0,0,.4);g.sit((1.2,-.15),(1.2,-.15) if tk('R',T)<.05 else (2.3,.3),head=(-.12,0,.06*sin(T*3)));say(g,'R',T,'neutral');g.look(0,1.4);x=min(.99,.75+.24*ease(k*1.5));b.scale=(x*1.16,1,1);b.location.x=-.58+.58*x;w.hide_render=(t*2)%1>.7;[(p.pose(head=(0,.1,0)),p.face('neutral',0,p.idle(T))) for p in X];c(k,T)
    return u
def looks():
    square(ox=.3);X=crowd_(((0,(-.92,.15,0)),(1,(.92,.15,0)),(4,(-.55,1.1,0)),(5,(.55,1.1,0)),(2,(0,1.9,0))));h=captain((0,-.35,0));c=S_(((0,-4.4,1.4),(0,0,1.20)),((0,-2.1,1.25),(0,0,1.22)),38)
    def u(k,t,T): x=ease((k-.22)*4);[(p.pose(head=(.12*x,0,-math.atan2(p.x0.x,p.x0.y+.35)*.9*x if p.x0.y>.5 else -1.1*x*(1 if p.x0.x>0 else -1))),p.face('neutral',0,p.idle(T))) for p in X];h.pose((.05,.10),(1.7*ease((k-.6)*4),-.35),head=(0,0,.5*sin(T*4)*(k>.4)));say(h,'K',T,'neutral' if k<.5 else 'shock');h.look(sin(T*4)*(k>.4));c(k,T)
    return u
def dr(cam,mood='day',v=11,rz=0,st=lambda T:.9*sin(T*4.5),jump=False,face='happy'):
    s=Street(mood);K,h=cap_kart((0,0,0),rz);D=Dust((0,1.0,.05),40,(.6,.5,.3),(.85,.72,.55),4);c=S_(*cam)
    def u(k,t,T):
        a=st(T);s(T*v);K.drive(T,1.6,a);K.e.location=(.20*sin(T*4.5+1.2),0,.55*max(0,sin(pi*(k-.25)/.45)) if jump and .25<k<.70 else 0);K.e.rotation_euler=(-.12*(K.e.location.z>.01),.05*a,rz+.22*a);say(h,'K',T,face);D(T,1);c(k,T)
    return u
def drive1(): return dr((((1.4,-3.6,.6),(.1,0,.85)),((-1.2,-4.2,1.2),(0,0,.95)),32))
def drive2(): return dr((((-1.7,-3.4,.45),(0,0,1.0)),((-1.2,-3.6,.6),(0,0,1.1)),32),jump=True,st=lambda T:.2,face='joy')
def drive3(): return dr((((.2,-2.8,1.3),(0,0,1.10)),((-.1,-2.3,1.25),(0,0,1.15)),35))
def rainy():
    s=Street('rain');K,h=cap_kart((0,0,0),.15);r=rain(120);c=S_(((.3,-3.6,1.2),(0,0,1.0)),((-.2,-5.4,2.0),(0,0,1.2)),38);[box((x,.6+y,1.9),(.05,.5,.54),mat('tvg',(.25,.65,1),.5,emit=3),None,.01) for x,y in()]
    def u(k,t,T): s(T*1.8);K.drive(T,.3,.3*sin(T*1.5));h.h.rotation_euler=(.10,0,.5*sin(T*1.6));say(h,'K',T,'sad');h.look(sin(T*1.6));r(T);c(k,T)
    return u
def passing():
    s=Street();K,h=cap_kart();X=[Kart((x,0,0),0,cc,folk(i),n) for i,x,cc,n in((0,-1.35,KC[0],'7'),(4,1.35,KC[1],'5'),(2,-1.35,KC[2],'8'))];c=S_(((.9,-4.8,1.5),(0,0,.95)),((-.7,-4.4,1.3),(0,0,1.0)),36)
    def u(k,t,T):
        s(T*12);K.drive(T,1.7,.5*sin(T*5));K.e.location.x=.15*sin(T*5);say(h,'K',T,'joy',eyes='open')
        for i,q in enumerate(X): y=-3.2+8.5*(t-.05-.55*i);q.e.location.y=y;q.drive(T,1.,.6*sin(T*7+i));q.p.face('shock',.6,big=1.1);[setattr(o,'hide_render',y<-2.6 or bool(o.get('off',0)) or bool(o.get('z',0))) for o in [z for l in q.p.obj.values() for z in l]];q.e.scale=(1,)*3 if y>-2.6 else (1e-4,)*3
        c(k,T)
    return u
def finish():
    s=Street();K,h=cap_kart((0,0,0),pi);b=banner('FINISH',9,4.4,3.1);X=[folk(i,(x,y,0)) for i,x,y in((5,-2.0,0),(3,2.0,.4),(6,-2.0,1.6),(0,2.0,2.0))];c=S_(((.4,-3.9,1.9),(0,2,1.45)),((-.3,-3.3,1.75),(0,2,1.55)),35)
    def u(k,t,T):
        y=17-6.5*t;s(-T*9);b.location.y=y;K.drive(T,1.5,.3*sin(T*4));h.h.rotation_euler=(0,0,.2*sin(T*2));[(setattr(p.r,'location',(p.x0.x,y+p.x0.y-.4,0)),p.pose((.3,2.4+.3*sin(T*12+i)),(.3,2.4-.3*sin(T*12+i)),z=.1*bounce(T+i*.2,2.4)),p.face('joy',.6)) for i,p in enumerate(X)];c(k,T)
    return u
def wheel():
    s=Street();r_=goggled();K=Kart((.62,-.35,0),0,(.35,.75,.08),r_,'X');H,h=cap_kart((-.75,1.7,0));W=K.w[0];c=S_(((-.5,-4.4,1.2),(.12,0,1.0)),((.3,-3.7,1.0),(.28,0,.95)),37);sp=Dust((.15,-.8,.02),40,(.2,.2,.2),(1,.65,.15),9)
    def u(k,t,T):
        x=max(0,t-.95);s(T*11);H.drive(T,1.6,.4*sin(T*5));say(h,'K',T,'neutral' if x<=0 else 'shock');K.drive(T,1.5,.4*sin(T*5) if not x else 1.2*sin(T*16));q=min(1,x*5);K.e.rotation_euler=(.05*q,-.13*q,.25*sin(T*9)*q);sp(T,q)
        if x: W.location=(-.5-.75*x,-.52-.5*x,.22+abs(1.3*sin(x*5))*math.exp(-x));W.rotation_euler=(T*14,0,x*6)
        r_.face('happy' if not x else 'shock',.7*q,big=1+.15*q);c(k,T)
    return u
def edge():
    pier('day');r_=goggled();K=Kart((.25,-1.2,0),0,(.35,.75,.08),r_,'X');K.w[0].scale=(1e-4,)*3;return K,r_
def water():
    tone((.12,.45,.95),.85,(.66,.86,1));pier('day');r_=goggled();K=Kart((0,0,0),pi+.0,(.35,.75,.08),r_,'X');K.w[1].scale=(1e-4,)*3;c=S_(((1.6,-4.2,2.3),(0,1.4,.7)),((1.1,-3.2,1.9),(0,2.2,.7)),36);D=Dust((0,0,0),50,(.5,.4,.3),(1,.75,.4),4)
    def u(k,t,T): y=-1.8+4.7*(1-(1-k)**2);K.e.location=(.12*sin(T*8),y,0);K.e.rotation_euler=(0,.10,pi+.30*sin(T*9));K.drive(T,1.2,sin(T*12));r_.sit((2.4+.3*sin(T*15),.4),(2.4,.4),head=(0,0,.5*sin(T*7)));D.at=Vector((0,y-.8,0));D(T,1);c(k,T)
    return u
def choice():
    s=Street();K,h=cap_kart();a=mat('sA',(.90,.14,.06),.7);e=emp((-.60,.9,2.42));box((0,0,0),(1.0,.06,.42),a,e,.03);word('FINISH',(0,-.04,0),.24,mat('bnt',WHITE,.7),e);f=emp((.60,.9,2.42));box((0,0,0),(1.0,.06,.42),mat('sB',(.05,.35,.80),.7),f,.03);word('HELP!',(0,-.04,0),.27,mat('bnt',WHITE,.7),f);c=S_(((0,-4.4,1.35),(0,0,1.45)),((0,-3.5,1.3),(0,0,1.45)),36)
    def u(k,t,T): x=-1 if k<.44 else 1;s(T*(9-4*k));K.drive(T,1.2,.15*x);h.h.rotation_euler=(0,0,-.55*x if 0 else .5*x);say(h,'K',T,'neutral' if k<.44 else 'sad');h.look(x);e.scale=(1+.18*bounce(T,2.5)*(x<0),)*3;f.scale=(1+.18*bounce(T,2.5)*(x>0),)*3;c(k,T)
    return u
def stopped():
    pier('day');r_=goggled((.52,-.55,-.62),-.2);h=captain((-.38,-.35,0),.6);K=Kart((.95,1.5,0),.4,(.62,.30,.09),None,'1',True);sp=[sph((.5+.35*cos(i),-1.0+.2*sin(i),-.5),.06,mat('spl',(.6,.85,1),.2),None,seg=12) for i in range(9)];c=S_(((-.6,-4.0,1.3),(.02,0,.80)),((-.1,-3.3,1.1),(.05,0,.80)),37);r_.r.location=(.62,-3.0,-1.0) if 0 else r_.r.location
    def u(k,t,T): x=ease(t/.35);z=lerp(-.95,-.45,ease(k));r_.r.location.z=z;r_.pose((.3,.9+.4*sin(T*13)),(2.3,.75),head=(-.1,.05*sin(T*12),-.3));r_.face('shock',.6,big=1.1);h.pose((1.35*x,.1),(1.5*x,.55),head=(.25,0,.1),lean=(.35*x,0,.0));say(h,'K',T,'angry' if k<.6 else 'neutral');h.look(.8,-1);[setattr(o,'location',(.62+(.25+.6*((T*1.2+i*.11)%1))*cos(i*2.1),-.9+.2*sin(i),-.5+.9*sin(pi*((T*1.2+i*.11)%1)))) for i,o in enumerate(sp)];c(k,T)
    return u
def rival2():
    pier('dusk');r_=goggled((.30,0,0),-.2);h=captain((-.55,-.1,0),.4);c=S_(((.0,-3.4,1.3),(-.02,0,1.15)),((.15,-2.6,1.3),(.12,0,1.20)),39);dp=mat('dropw',(.35,.70,.95),.15);D_=[sph((0,0,0),.022,dp,None,seg=10) for _ in range(12)]
    def u(k,t,T): q=.25*sin(T*8);r_.pose((.6,.9+q),(.6,.9-q),head=(.05,.05*sin(T*5),.25));say(r_,'S',T,'shock' if k<.45 else 'angry');h.pose(head=(0,0,.15));h.face('neutral',0,h.idle(T));h.look(.8);[setattr(o,'location',(.30+.36*sin(i*2.3),-.35,1.5-1.4*((T*.8+i/12)%1))) for i,o in enumerate(D_)];c(k,T)
    return u
def respawn():
    pier('dusk');r_=goggled((.62,.15,0),-.5);h=captain((-.18,0,0),.1);c=S_(((-.1,-3.0,1.25),(.0,0,1.15)),((-.12,-1.95,1.25),(-.10,0,1.20)),40)
    def u(k,t,T): x=ease((k-.35)*3);h.pose((.1,.1),(1.2*x,.55*x+.1),head=(0,.05,.18*(1-x)));say(h,'K',T,'neutral' if k<.35 else 'happy');r_.pose(head=(.14*x,0,-.1));r_.face('sad' if k>.4 else 'neutral',0,r_.idle(T));r_.look(-.9);c(k,T)
    return u
def night():
    tone((.02,.03,.12),.9,(.10,.08,.30));sun((.9,.3,-.5),.8,(.55,.65,1));light((0,-4.5,3),(0,0,1.),45,2.5,(.75,.8,1));box((0,6,-.05),(60,40,.1),mat('pave',(.30,.26,.30),.9),None,0);[house(x,y,PAL[i],2.1,2.5+.45*(i%3),((.40,.12,.10),(.10,.18,.32),(.32,.15,.10))[i%3],i,True) for i,(x,y) in enumerate(((-1.35,3.),(1.35,3.2),(-3.8,2.6),(3.9,2.6)))];tree(0,2.3,.7);lamp(-.15,1.2,True);r=random.Random(3);sm=mat('star',(1,.95,.8),.5,emit=4);[box((r.uniform(-9,9),20,r.uniform(5,16)),(.07,.07,.07),sm,None,0) for _ in range(60)];sph((2.4,19,11.5),.9,mat('moon',(1,.93,.75),.8,emit=2.2));e=emp((-1.35,2.0,4.55));m=mat('wifi',(.25,.95,.45),.5,emit=2.4);sph((0,0,0),.07,m,e);A=[tube([(q*cos(pi*.25+pi*.5*i/8),0,q*sin(pi*.25+pi*.5*i/8)) for i in range(9)],.04,m,e) for q in(.22,.42,.62)];h=captain((.45,-.3,0),-.1);c=S_(((.3,-5.8,1.3),(.05,0,2.15)),((0,-5.2,1.5),(.0,0,2.25)),36)
    def u(k,t,T): [setattr(o,'hide_render',(t*2.2)%4<i+1) for i,o in enumerate(A)];h.pose(head=(-.15,0,.2));say(h,'K',T,'neutral');h.look(-.6,1);c(k,T)
    return u
def cameback():
    square(ox=-.2);r_=goggled();K=Kart((0,-.1,0),0,(.35,.75,.08),r_,'X');X=[Kart((x,y,0),0,cc,rival(top=cc,coat=None,hair=hh,cut=cu,shoes=cc)) for x,y,cc,hh,cu in((-1.15,1.2,KC[0],(.05,.03,.02),'curl'),(1.15,1.3,KC[1],(.45,.14,.04),'long'),(0,2.5,KC[3],(.8,.55,.18),'short'))];c=S_(((-.5,-5.0,1.5),(0,0,1.10)),((.3,-4.0,1.4),(0,0,1.15)),37)
    def u(k,t,T): y=3.*(1-ease(k*1.6));[(setattr(q.e.location,'y',b+y),q.drive(T,.8*(k<.6),0,.7),q.p.sit((1.2,-.15),(.4,2.4+.35*sin(T*11+i)),head=(0,.08*sin(T*4+i),0)),q.p.face('joy',.3*bounce(T+i*.2,2),eyes='open')) for i,(q,b) in enumerate(zip([K]+X,(-.1,1.2,1.3,2.5)))];c(k,T)
    return u
def party_():
    f=confetti(90);H,h=cap_kart((0,-.3,0));r_=goggled((-1.02,.05,0),.3);g=grandpa((1.0,.2,0),-.2);X=[folk(0,(-.55,1.4,0)),folk(5,(.45,1.5,0)),mom((1.65,1.6,0),-.2),folk(2,(-1.6,1.7,0)),greg((0,2.4,0))];return f,H,h,[r_,g]+X
def allout():
    square(ox=.4);banner('PLAY OUTSIDE',3.4,3.9,3.1,(.10,.42,.22));f,H,h,X=party_();c=S_(((-.4,-5.4,1.4),(0,0,1.35)),((.3,-4.6,1.5),(0,0,1.35)),36)
    def u(k,t,T): cheer(X,T,'joy',.9);H.drive(0,0,0,.6);h.sit((.4,2.2+.3*sin(T*9)),(.4,2.2-.3*sin(T*9)),head=(0,.08*sin(T*5),0));say(h,'K',T,'joy',eyes='open');f(T);c(k,T)
    return u
def oneday():
    square(ox=.4);f,H,h,X=party_();c=S_(((.2,-4.2,1.35),(0,0,1.20)),((0,-2.9,1.3),(0,0,1.15)),37)
    def u(k,t,T): cheer(X,T,'joy',.8);H.drive(0,0,0,.5);h.sit((1.2,-.1),(1.2,-.1),head=(0,.05,0));say(h,'K',T,'happy' if k<.5 else 'neutral',eyes='open');h.look(sin(T*3)*(k>.5));f(T);c(k,T)
    return u
def update():
    square(ox=.4);H,h=cap_kart((0,-.3,0));X=[folk(0,(-.95,.5,0)),folk(5,(.95,.6,0)),grandpa((-.35,1.6,0)),goggled((.75,1.8,0)),mom((-1.6,1.7,0))];g=greg((.70,-.65,0),-.3);p=pad(g,(.95,.35,.10));Z=[Dust(q.x0,14,(.35,.25,.9),(.9,.85,.75),20+i) for i,q in enumerate(X+[g])];c=S_(((.2,-4.6,1.35),(.1,0,1.15)),((0,-4.2,1.3),(0,0,1.15)),37);t_=[None]
    def u(k,t,T):
        end=k>.70;x=max(0,(k-.70)/.30);g.pose((1.5,-.2),(1.6,.5+.3*sin(T*14)),z=.08*bounce(T,3));say(g,'R',T,'joy',eyes='open')
        for i,q in enumerate(X+[g]):
            if q is not g: a=ease((k-.45)*6);q.pose((.2+.9*a,.2),(.2+.9*a,.2),head=(0,0,.35*(1 if q.x0.x<.5 else -.6)));q.face('happy' if k<.45 else 'shock',0)
            q.r.scale=((0.0001 if end else (1.12 if q.x0.x==-.35 else 1.)),)*3;Z[i](T*2,(1-x)*3 if end else 0)
        H.drive(0,0,0,.2);h.sit((1.2,-.1),(1.2,-.1),head=(0,0,-.35 if k<.7 else .3*sin(T*5)));h.face('neutral',0,h.idle(T));h.look(.8 if k<.7 else 0);c(k,T)
    return u
def nevermind():
    square(ox=.4);H,h=cap_kart((0,-.3,0));b=emp((0,.7,.3));r=random.Random(4);[tor((0,0,0),.26,.018,mat('tumb',(.55,.36,.14),.9),b,(r.random()*3,r.random()*3,0)) for _ in range(9)];c=S_(((0,-4.2,1.3),(0,0,1.15)),((0,-2.7,1.3),(0,0,1.18)),37)
    def u(k,t,T): H.drive(0,0,0,.0);h.sit((1.2,-.1),(1.2,-.1),head=(.05,0,0));say(h,'K',T,'neutral');b.location=(-2.4+4.6*k,.75,.30+.12*bounce(T,2));b.rotation_euler=(0,T*5,0);c(k,T)
    return u
