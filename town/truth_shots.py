"""shots of "truth" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from six_shots import h67,big67,police6
KEEP=('kids', 'still67', 'liars', 'aww')
STILL=()
SH=[(0,0,'open_'),(1,0,'siren'),(2,0,'liars'),(3,0,'teach'),(4,0,'kids'),(5,0,'weather'),(6,0,'bobgreg'),(6,8,'bobbeep'),(7,0,'bedtime'),(8,0,'mlove'),(9,0,'smiled'),(10,0,'bobwait'),(11,0,'ohno'),(12,0,'noeat'),(12,3,'nosleep'),(12,6,'nolaugh'),(13,0,'ask'),(14,0,'looks'),(14,4,'looks2'),(15,0,'runs'),(16,0,'square_'),(16,7,'mic'),(17,0,'loves'),(18,0,'loud'),(18,7,'bald'),(19,0,'remember'),(20,0,'beeps'),(21,0,'fridge'),(22,0,'gpjoke'),(23,0,'sandwich'),(24,0,'gregsay'),(25,0,'silent'),(26,0,'aww'),(27,0,'allnight'),(27,6,'broken'),(28,0,'nowtruth'),(29,0,'still67'),(30,0,'comeon')]
class Al:
    """alarm on a pole: a grumpy red lamp with eyes and two horns"""
    n=0
    def __init__(s,loc=(0,0,0),k=1.,p=None,pole=2.0):
        Al.n+=1;s.e=emp(loc,p);s.e.scale=(k,)*3;b=s.b=emp((0,0,pole),s.e)
        if pole: cyl((0,.05,pole/2),.06,pole,mat('lampm',(.05,.07,.08),.5),s.e)
        g=mat('algr',(.20,.21,.25),.5);cyl((0,0,.05),.36,.14,g,b,bev=.03);s.m=mat('alr%d'%Al.n,(.80,.03,.02),.3,emit=.2);cyl((0,0,.30),.28,.36,s.m,b,v=40);sph((0,0,.48),(.28,.28,.20),s.m,b);[(sph((.11*d,-.27,.36),(.075,.03,.09),mat('ktwe',(.95,.95,.95),.4,emit=.4),b,seg=16),sph((.11*d,-.295,.35),(.035,.02,.045),mat('ktx',INK),b,seg=12)) for d in(-1,1)]
        s.br=[box((.11*d,-.29,.48),(.15,.03,.035),mat('ktx'),b,.01,(0,.35*d,0)) for d in(-1,1)];s.mo=sph((0,-.275,.20),(.07,.02,.03),mat('ktx'),b,seg=16)
        for d in(-1,1): cyl((.44*d,0,.12),.07,.22,g,b,(0,pi/2,0));cyl((.62*d,0,.12),.08,.24,mat('alh',(.95,.72,.10),.4,.6),b,(0,(pi/2)*d,0),r2=.24)
        s.L=light((loc[0],loc[1]-.7,loc[2]+pole*k+.5),(loc[0],loc[1]-3,0),0,.4,(1,.10,.05));s.w=[word('BEEP!',(.42*d,-.1,.88+.42*j),.27,mat('beept',(1,.80,.10),.5,emit=1.),b,ext=.03) for d,j in((-1,0),(1,.6))]
    def __call__(s,on,T,pw=260):
        q=on*(.5+.5*(1 if sin(T*2*pi*3)>0 else 0));bs(s.m)['Emission Color'].default_value=(1,.06,.03,1);bs(s.m)['Emission Strength'].default_value=.15+3.2*q;s.L.data.energy=pw*q;s.b.rotation_euler=(0,.10*on*sin(T*50),0);s.b.scale=(1+.08*on*sin(T*38),)*2+(1+.10*on*sin(T*38+1),);s.mo.scale=(.07+.05*on,.02,.03+.07*on)
        for i,w in enumerate(s.w): w.hide_render=on<.5;w.rotation_euler=(pi/2,(.2 if i else -.2)+.1*sin(T*30+i),0);w.scale=(1+.15*sin(T*2*pi*3),)*3
def bub(t,x,z,w=1.5,h=.5,sz=.24,y=.2): b=mat('bubt',(.88,.88,.90),.9,emit=.22);e=emp((x,y,z));box((0,.03,0),(w,.05,h),b,e,.10);cyl((.0,.03,-h/2-.05),.09,.05,b,e,(pi/2,0,0),v=3);setattr(word(t,(0,-.01,0),sz,mat('ktx',INK),e).data,'offset',.006 if sz>=.2 else .0025);return e
def nightroom(x=0):
    room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.8);box((x,.55,.30),(1.25,1.9,.42),mat('bed',(.55,.28,.10),.6),None,.05);box((x,1.2,.75),(.95,.45,.25),mat('pil',WHITE,.9),None,.09);box((x,-.22,.78),(1.1,.75,.50),mat('blk',(.90,.30,.12),.9),None,.14);light((-.9,-1.2,1.9),(0,0,1.1),16,.4,(1,.70,.35))
def open_():
    square();h=captain();X=crowd_();a_=Al((1.15,2.6,0),1.1);c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.25,-4.6,1.35),(0,0,1.28)),34)
    def u(k,t,T):
        a=back(t/.35);cheer(X,T,'happy',.5);a_(0,T);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def siren():
    square();a_=Al((0,.4,0),1.25,pole=1.5);X=[folk(0,(-.95,1.0,0)),folk(1,(.95,1.0,0))];c=S_(((.2,-3.8,1.3),(0,0,2.0)),((0,-3.2,1.5),(0,0,2.15)),37)
    def u(k,t,T): on=float(t>1.75);a_(on,T);[(p.pose((2.4,-.4) if on else (.1,.1),(2.4,-.4) if on else (.1,.1)),p.face('shock' if on else 'neutral',0,p.idle(T))) for p in X];c(k,T);lib.S.camera.location.x+=.02*on*sin(T*60)
    return u
def liars():
    square(ox=1.);A=folk(2,(-.62,.0,0),.35);B_=folk(5,(.62,.0,0),-.35);b=[bub("I'm 7 years old",-.45,2.55,1.35,.36,.17),bub('I love work',.50,2.12,1.10,.36,.17)];c=S_(((.1,-4.2,1.4),(0,0,1.5)),((0,-3.8,1.4),(0,0,1.5)),37)
    def u(k,t,T): A.pose((.5,.5+.2*sin(T*8)),(.4,.2));A.face('joy',.5*bounce(T,3),eyes='open');B_.pose((.3,.2),(.7,.6+.2*sin(T*7)));B_.face('joy',.5*bounce(T+.2,3),eyes='open');[setattr(e,'scale',(max(.001,back((k-.05-.35*i)*6)),)*3) for i,e in enumerate(b)];c(k,T)
    return u
def board(l2='= 67'):
    room((.60,.80,.66),(.52,.32,.16),wx=5);box((0,1.96,2.02),(2.3,.08,1.65),mat('bfr',(.45,.22,.08),.6),None,.02);box((0,1.91,2.02),(2.1,.05,1.47),mat('bb',(.035,.16,.10),.9),None,0);w=mat('chalk',(.95,.95,.88),.9);a=setattr(word('2 + 2',(0,1.87,2.42),.42,w).data,'offset',.008);b=word(l2,(0,1.87,1.98),.55,mat('chy',(1,.78,.15),.8));b.data.offset=.012;return b
def teach():
    b=board();p=folk(1,(.55,.6,0),-.15,glasses=True);c=S_(((.3,-4.1,1.5),(.0,.4,1.60)),((0,-3.6,1.5),(.0,.4,1.62)),38)
    def u(k,t,T): p.pose((.2,.2),(1.7,-.5 ),head=(0,.05*sin(T*4),.1));p.face('joy',.5*bounce(T,3),eyes='open');b.scale=(max(.001,back((k-.62)*7)),)*3;c(k,T)
    return u
def kids():
    room((.60,.80,.66),(.52,.32,.16),wx=5);X=[folk(4,(-.75,.2,0)),captain((0,-.15,0)),folk(5,(.75,.2,0))];N=big67(0,1.2,2.45,.75);c=S_(((0,-3.9,1.4),(0,0,1.45)),((0,-3.5,1.4),(0,0,1.45)),37)
    def u(k,t,T): [(h67(p,T,1.,0),p.face('joy',max(.3,tk('C',T)),eyes='open')) for p in X];c(k,T)
    return u
def weather():
    square('day',ox=.5);tone((.30,.34,.42),.7,(.45,.50,.58));p=folk(6,(0,0,0),top=(.12,.14,.30),hat=None,cut='side',hair=(.5,.3,.1));r=rain(140);D=Dust((0,0,.6),80,(1.2,.6,1.6),(.75,.85,1),3);um=emp((.50,-.30,1.45),None,(0,.12,0));cyl((0,0,.35),.02,.8,mat('steel',(.6,.62,.66),.2,1),um);cyl((0,0,.70),.52,.26,mat('umb',(.85,.12,.10),.6),um,v=8,r2=.02);b=bub("SUNNY!",-.25,2.72,1.1,.42,.26);c=S_(((.1,-3.9,1.3),(0,0,1.35)),((0,-3.3,1.3),(0,0,1.38)),38)
    def u(k,t,T): r(T);D(T*2,.8);j=.05*sin(T*13);um.rotation_euler=(0,.12+j*2,0);p.pose((.6,.9+.3*sin(T*11)),(2.2,.45),head=(0,j,0),lean=(.05,-.14+j,0));p.face('joy',.5*bounce(T,3),eyes='open');c(k,T)
    return u
def bobgreg():
    square(ox=-.6);b=folk(0,(-.52,-.1,0),.35);g=greg((.55,0,0),-.3);G=[sph((0,0,0),.05,mat('stk',(.45,.75,.15),.6,emit=.3,alpha=.6),None,seg=12) for _ in range(9)];f=fishtoy(g.h,(0,-.05,.62),.6,(.35,.55,.75));c=S_(((.1,-3.9,1.35),(0,0,1.25)),((0,-3.3,1.35),(0,0,1.28)),38)
    def u(k,t,T): b.pose((.3,.2),(1.4,-.1+.1*sin(T*6)),head=(0,.05*sin(T*5),0));b.face('neutral',.6*bounce(T,3)*(k>.35));g.pose((.3,.3),(.3,.3));g.face('neutral',0,g.idle(T));g.look(-.6);[setattr(o,'location',(.55+.45*sin(i*2.3+T),.1,1.1+1.2*((T*.5+i/9)%1))) for i,o in enumerate(G)];c(k,T)
    return u
def bobbeep():
    square(ox=-.6);b=folk(0,(-.62,-.2,0),.2);g=greg((.68,-.1,0),-.2);a_=Al((0,1.3,0),1.1,pole=1.55);c=S_(((0,-3.8,1.3),(0,0,1.62)),((0,-3.4,1.3),(0,0,1.65)),38)
    def u(k,t,T): on=float(t>.40);a_(on,T);b.pose((2.3,-.3),(2.3,-.3));b.face('shock',0);g.pose((.3,.8),(.3,.8));g.face('angry',0);c(k,T);lib.S.camera.location.x+=.025*on*sin(T*60)
    return u
def bedtime():
    nightroom();h=captain((0,-.10,.50),0,hat=False);m=mom((-.85,-.35,0),.7);c=S_(((.2,-4.0,1.5),(-.12,0,1.22)),((0,-3.4,1.45),(-.12,0,1.25)),38)
    def u(k,t,T): h.sit((.9,-.2),(.9,-.2),head=(0,.05,-.35));h.face('happy',0,h.idle(T));h.look(-.7);m.pose((.2,.2),(1.3,-.2),head=(.08,.05*sin(T*2),0));m.face('happy',0,m.idle(T));m.look(.6);c(k,T)
    return u
def mlove():
    nightroom();h=captain((.30,-.12,.50),-.3,hat=False);m=mom((-.62,-.40,0),.45);D=Dust((0,-.3,1.),40,(.7,.3,.8),(1,.45,.45),7);c=S_(((-.2,-3.7,1.5),(-.10,0,1.34)),((-.2,-3.1,1.5),(-.12,0,1.38)),39)
    def u(k,t,T): D(T,1);h.sit((.8,-.2),(.8,-.2),head=(0,-.05,-.45));h.face('happy',0,1,'happy');m.pose((.2,.2),(1.2,-.3),head=(.06,.05*sin(T*2),0));say(m,'M',T,'happy');m.look(.5);c(k,T)
    return u
def smiled():
    square(ox=.9);b=folk(0,(.55,.0,0),-.35);h=captain((-.45,-.05,0),.25);c=S_(((0,-3.9,1.3),(.02,0,1.2)),((0,-3.3,1.3),(.02,0,1.22)),38)
    def u(k,t,T): h.pose((.3,.5),(.3,.5),z=.03*bounce(T,2)*(k<.5));say(h,'K',T,'joy' if k<.5 else 'neutral');b.pose((.1,.1),(2.2*ease(k*3-1),-.2),head=(0,.12*ease(k*3-1),0));b.face('neutral',0,b.idle(T));b.look(.3,.8);c(k,T)
    return u
def bobwait():
    square(ox=.9);b=folk(0,(.32,.0,0),-.15);h=captain((-.75,.1,0),.5);q=word('?',(.80,.1,2.2),.5,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.03);c=S_(((.1,-3.6,1.35),(.02,0,1.32)),((.2,-2.6,1.35),(.18,0,1.35)),38)
    def u(k,t,T): b.pose((.4,.3+.3*sin(T*6)),(1.5,.0+.2*sin(T*5)),head=(0,.08*sin(T*3),0));b.face('neutral',.7*bounce(T,3.3)*(k<.92));q.rotation_euler=(pi/2,.25*sin(T*4),0);h.pose((.1,.1),(.1,.1),head=(0,0,.2));say(h,'K',T,'neutral' if k<.6 else 'shock');h.face('neutral' if k<.6 else 'shock',0);h.look(.7);c(k,T)
    return u
def ohno():
    square('dusk',ox=.9);h=captain();c=S_(((0,-2.6,1.25),(0,0,1.2)),((0,-1.9,1.25),(0,0,1.25)),40,34)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(.03,0,0));say(h,'K',T,'shock');c(k,T);lib.S.camera.rotation_euler.rotate_axis('Z',.10*k)
    return u
def noeat():
    room((.96,.80,.52),(.50,.27,.12),low=(.36,.56,.42),win='dusk',key=.8);table(0,-.35,1.3,.7,.62);h=captain((0,.35,.0));e=emp((0,-.42,.68));cyl((0,0,0),.34,.04,mat('crust',(.85,.52,.20),.8),e,v=40,bev=.015);cyl((0,0,.02),.30,.02,mat('chs',(1,.78,.25),.6),e);[cyl((.18*cos(i*1.26),.18*sin(i*1.26),.035),.055,.012,mat('sal',(.75,.10,.05),.6),e,v=20) for i in range(5)];c=S_(((.1,-3.6,1.7),(0,0,1.1)),((0,-3.2,1.7),(0,0,1.1)),38)
    def u(k,t,T): h.pose((.1,.1),(1.2,-.3),head=(.18,.06,0));say(h,'K',T,'sad');h.look(0,-1);c(k,T)
    return u
def nosleep():
    nightroom();h=captain((0,-.10,.50),0,hat=False);c=S_(((0,-3.4,1.5),(0,0,1.22)),((0,-3.0,1.5),(0,0,1.24)),38)
    def u(k,t,T): h.sit((.9,-.2),(.9,-.2),head=(.05,.03*sin(T*2),0));say(h,'K',T,'cry');h.tear(T,.8);c(k,T)
    return u
def nolaugh():
    room((.60,.80,.66),(.52,.32,.16),wx=5);X=[folk(4,(-.72,.35,0)),folk(5,(.72,.35,0))];h=captain((0,-.15,0));N=big67(0,1.2,2.45,.75);c=S_(((0,-3.9,1.4),(0,0,1.45)),((0,-3.1,1.35),(0,0,1.35)),37)
    def u(k,t,T): [(h67(p,T,1.,0),p.face('joy',.5,eyes='open')) for p in X];h.pose((.05,.08),(.05,.08),head=(.16,0,0));say(h,'K',T,'sad');h.look(0,-.8);c(k,T)
    return u
def eve(): room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='dusk',key=.85);frame(-1.35,2.0,.6,.7);fishtoy(emp((-1.35,1.88,2.0)),(0,0,0),.9);light((.6,-1.2,2.),(0,0,1.),22,.4,(1,.70,.35))
def pj(loc,rz=0): return mom(loc,rz,top=(.55,.70,.92),skirt=(.55,.70,.92),stripe=(.93,.93,.95))
def ask():
    eve();m=pj((.45,.05,0),-.35);h=captain((-.48,-.20,0),.55);c=S_(((-.1,-3.7,1.3),(0,0,1.22)),((-.15,-3.0,1.3),(-.05,0,1.24)),39)
    def u(k,t,T): h.pose((.15,.1),(.15,.1),head=(-.08,.03*sin(T*2),0));say(h,'K',T,'sad');h.tear(T,ease(k*3-1));h.look(.7,.8);m.pose((.1,.15),(.1,.15),head=(.10,0,0));m.face('shock' if k>.62 else 'happy',0,m.idle(T));m.look(-.7,-.5);c(k,T)
    return u
def looks():
    eve();m=pj((.05,.0,0),-.15);c=S_(((0,-2.8,1.45),(.03,0,1.42)),((0,-2.4,1.45),(.03,0,1.44)),39)
    def u(k,t,T): m.pose((.1,.1),(.1,.1),head=(.08,0,.15));m.face('sad',0,m.idle(T));m.look(-.8,-.8);c(k,T)
    return u
def looks2():
    eve();m=pj((-.40,.0,0),.30);a_=Al((.62,1.7,2.15),.75,pole=0);c=S_(((0,-3.4,1.5),(.05,0,1.65)),((0,-3.1,1.5),(.05,0,1.68)),38)
    def u(k,t,T): a_(0,T);m.pose((.1,.1),(.1,.1),head=(-.18,0,.35 ));m.face('neutral' if k<.6 else 'angry',0,m.idle(T));m.look(.8,1);c(k,T)
    return u
def runs():
    square('dusk',ox=.6);m=pj((0,0,0));sl=[box((0,-.12,-.28),(.26,.36,.14),mat('slp',(.95,.45,.60),.9),q,.05) for q in m.leg] if hasattr(m,'leg') else 0;D=Dust((0,.5,.1),40,(.6,.4,.3),(.95,.85,.75),6);c=S_(((.6,-4.0,.9),(0,0,1.2)),((.2,-3.4,1.0),(0,0,1.25)),36)
    def u(k,t,T): q=sin(T*2*pi*2.4);D(T*1.5,1.2);m.r.location.y=1.8-1.7*k;m.pose((1.3*q,.2),(-1.3*q,.2),-1.*q,1.*q,lean=(.25,0,0),z=.09*abs(cos(T*2*pi*2.4)));m.face('angry',0);c(k,T)
    return u
def stage(x=0,y=0): box((x,y,.14),(1.6,1.1,.28),mat('stg',(.55,.28,.10),.7),None,.03);cyl((x,y-.38,.68),.02,.83,mat('steel',(.6,.62,.66),.2,1));return sph((x,y-.40,1.10),(.06,.06,.075),mat('micb',(.05,.05,.06),.4))
def square_():
    square('dusk',ox=.6);stage(0,.4);m=pj((0,.6,.28));a_=Al((1.0,1.9,0),1.05);X=[folk(0,(-1.2,-.6,0),pi-.5),folk(1,(1.2,-.7,0),pi+.5)];c=S_(((-.6,-5.6,1.6),(0,0,1.5)),((.2,-4.8,1.5),(0,0,1.55)),36)
    def u(k,t,T): a_(0,T);m.r.location=(-1.6+1.6*ease(k*1.6),.6,.28*(k>.32));m.walk(T,2.4,.6);m.face('angry',0);[p.face() for p in X];c(k,T)
    return u
def mic():
    square('dusk',ox=.6);stage(0,-.05);m=pj((0,.1,.28));L=light((0,-1.6,2.4),(0,0,1.6),30,.5,(1,.8,.55));c=S_(((0,-3.0,1.4),(0,0,1.55)),((0,-2.5,1.45),(0,0,1.60)),39)
    def u(k,t,T): m.pose((1.1,-.25),(1.1,-.25),head=(-.04,0,0));m.face('neutral' if k<.6 else 'angry',0,m.idle(T));c(k,T)
    return u
def loves():
    square('dusk',ox=.6);stage(0,.0);m=pj((0,.15,.28));a_=Al((1.15,2.2,0),1.15,pole=2.0);W=word('I LOVE MY SON!',(0,.3,2.75),.30,mat('lvs',(1,.30,.35),.5,emit=.8),ext=.04);W.data.offset=.01;L=light((0,-1.6,2.4),(0,0,1.6),30,.5,(1,.8,.55));H_=[P for P in()];c=S_(((0,-3.6,1.3),(0,0,1.75)),((0,-4.4,1.4),(0,0,1.85)),38)
    def u(k,t,T): on=float(t>1.15);a_(on,T);m.pose((.4,2.0),(.4,2.0),head=(-.10,.05*sin(T*8),0),z=.05*bounce(T,3));say(m,'M',T,'joy',eyes='open');W.scale=(max(.001,back(k*6)),)*3;W.hide_render=on>0;c(k,T);lib.S.camera.location.x+=.04*on*sin(T*60);lib.S.camera.location.z+=.03*on*sin(T*47)
    return u
def loud():
    square('dusk',ox=.6);a_=Al((0,.3,0),1.7,pole=.9);X=[folk(0,(-1.0,-.1,0)),folk(5,(1.0,-.1,0))];D=Dust((0,.2,1.2),70,(1.4,.6,1.4),(1,.75,.4),7);c=S_(((0,-4.4,1.2),(0,0,1.65)),((0,-3.6,1.2),(0,0,1.75)),36)
    def u(k,t,T): a_(1,T,420);D(T*2,1.4);[(p.pose((2.4,-.4),(2.4,-.4),head=(0,.05*sin(T*40+i),0),lean=(-.15,0,0)),p.face('shock',.5)) for i,p in enumerate(X)];c(k,T);lib.S.camera.location.x+=.05*sin(T*61);lib.S.camera.location.z+=.04*sin(T*47)
    return u
def wig(c=(.62,.42,.14)): e=emp((0,0,0));m=mat('wigm',c,.8);box((0,0,.06),(.66,.62,.16),m,e,.06);box((0,.26,-.12),(.66,.12,.36),m,e,.05);[box((.29*d,.05,-.06),(.10,.46,.24),m,e,.04) for d in(-1,1)];return e
def bgreg(loc=(0,0,0),rz=0): g=greg(loc,rz,cut='none');return g
def bald():
    square('dusk',ox=.6);g=greg(cut=None) if 0 else bgreg();w=wig();sh=sph((.14,-.20,.60),(.06,.02,.03),mat('shi',WHITE,.3,emit=1.),g.h,seg=12);c=S_(((0,-3.2,1.2),(0,0,1.45)),((0,-2.8,1.2),(0,0,1.5)),38)
    def u(k,t,T): f=ease(t/.6);w.location=(.25*f,.1,1.70+.95*f);w.rotation_euler=(.3*sin(T*7),2.5*f,.4);g.pose((.3+1.9*(k>.4),.4),(.3+1.9*(k>.4),.4),head=(0,.06*sin(T*30)*(k<.4),0));g.face('shock',.3);g.look(0,1);c(k,T)
    return u
def remember():
    square('dusk',ox=.6);h=captain();c=S_(((0,-3.0,1.25),(0,0,1.2)),((0,-2.1,1.25),(0,0,1.25)),39);L=light((0,-1.5,1.8),(0,0,1.2),14,.4,(1,.7,.4))
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(-.03,.06,0));say(h,'K',T,'neutral' if k<.6 else 'shock');h.look(.3,1);c(k,T)
    return u
def beeps():
    nightroom();h=captain((-.12,-.10,.50),0,hat=False);m=mom((-.95,-.35,0),.7);a_=Al((.95,1.75,1.75),.60,pole=0);c=S_(((-.1,-4.2,1.5),(0,0,1.4)),((.1,-3.6,1.5),(.05,0,1.45)),38)
    def u(k,t,T): on=float(k>.22);a_(on*(sin(T*2*pi*3)>-2),T,40);h.sit((.9,-.2),(.9,-.2),head=(0,.05,-.3));h.face('happy',0,1,'happy');m.pose((.2,.2),(1.3,-.2),head=(.08,0,0));m.face('happy',.5*(k<.3));c(k,T)
    return u
def fridge():
    room((.96,.80,.52),(.50,.27,.12),low=(.36,.56,.42),win='night',key=.75,wx=-1.3);w=mat('fdg',(.70,.80,.82),.35);box((.55,1.1,1.0),(1.0,.8,2.0),w,None,.08);box((.55,.69,1.25),(.96,.02,.03),mat('ktx',INK),None,0);[box((.18,.66,z),(.05,.06,.36),mat('steel',(.6,.62,.66),.2,1),None,.02) for z in(.95,1.55)];fishtoy(emp((.72,.67,1.65)),(0,0,0),.6);h=captain((-.45,-.1,0),.15);q=word('BEEP?',(.6,.3,2.30),.24,mat('beept',(1,.80,.10),.5,emit=1.),ext=.02);c=S_(((.1,-3.9,1.4),(.02,0,1.35)),((0,-3.4,1.4),(.02,0,1.38)),38)
    def u(k,t,T): h.pose((.1,.1),(2.2,-.15),head=(0,.10,.1));say(h,'K',T,'neutral' if k<.6 else 'sad');h.look(.8*(k<.5),.4);q.rotation_euler=(pi/2,.12*sin(T*9),0);c(k,T)
    return u
def truther(mk,sgn,face,pose_,at=1.1):
    square('dusk',ox=.6);stage(0,.0);p=mk((0,.15,.28));a_=Al((.95,1.4,0),1.05,pole=2.0);b=bub(sgn,-.12,2.78,1.62,.36,.145,.5);L=light((0,-1.6,2.4),(0,0,1.6),24,.5,(1,.8,.55));c=S_(((0,-3.9,1.4),(.05,0,1.62)),((0,-3.3,1.4),(.05,0,1.68)),38)
    def u(k,t,T): on=float(k>at);a_(on,T);pose_(p,T,on);p.face(face if not on else 'shock' if at<1 else face,.6*bounce(T,3)*(not on));b.scale=(max(.001,back((k-.25)*6)),)*3;c(k,T);lib.S.camera.location.x+=.025*on*sin(T*60)
    return u
def gpjoke(): return truther(grandpa,'MY JOKES ARE TERRIBLE!','sad',lambda p,T,o:p.pose((.9,-.1),(2.3,.1),head=(0,.05*sin(T*5),0)),.78)
def sandwich(): return truther(lambda l:folk(0,l),'I ATE YOUR SANDWICH!','sad',lambda p,T,o:p.pose((1.2,-.2),(1.2,-.2),head=(.08,.05*sin(T*5),0)),.74)
def gregsay():
    square('dusk',ox=.6);stage(0,.0);g=bgreg((0,.15,.28));a_=Al((.95,1.4,0),1.05,pole=2.0);L=light((0,-1.6,2.4),(0,0,1.6),24,.5,(1,.8,.55));c=S_(((0,-3.6,1.4),(.05,0,1.58)),((0,-2.9,1.4),(.05,0,1.62)),38)
    def u(k,t,T): a_(0,T);g.pose((.9,-.1),(.9,-.1),head=(.06,0,0));say(g,'R',T,'sad');g.look(0,-.4);c(k,T)
    return u
def silent():
    square('dusk',ox=.6);a_=Al((0,.4,0),1.5,pole=.8);c=S_(((0,-3.4,1.3),(0,0,1.55)),((0,-2.7,1.3),(0,0,1.6)),38);cr=[sph((0,0,0),.03,mat('star',(1,.95,.8),.5,emit=4),None,seg=8) for _ in range(4)]
    def u(k,t,T): a_(0,T);a_.b.rotation_euler=(0,.18*ease(k*2),0);[setattr(o,'location',(.7*sin(i*2+T*.6),-.2,1.3+.4*sin(i+T))) for i,o in enumerate(cr)];c(k,T)
    return u
def aww():
    square('dusk',ox=.6);g=bgreg((.12,-.1,0));X=[folk(0,(-.65,.45,0),.5),folk(1,(.85,.35,0),-.5)];light((0,-2.2,2.),(0,0,1.),30,.6,(1,.85,.65));h=captain((-.78,-.60,0),.4);D=Dust((0,0,.6),50,(1.,.3,1.4),(1,.45,.45),7);c=S_(((0,-3.8,1.35),(0,0,1.2)),((0,-3.2,1.35),(0,0,1.22)),38)
    def u(k,t,T): D(T,1);g.pose((.2,.2),(.2,.2),head=(0,.06*sin(T*3),0));g.face('cry',0,1,'happy');g.tear(T,1);[(p.pose((1.2,-.2),(1.2,-.2),lean=(0,.12*(1 if p.x0.x<0 else -1),0)),p.face('happy',0,1,'happy')) for p in X];h.pose((.3,.4),(.3,.4),head=(0,.1,0));say(h,'K',T,'happy');c(k,T)
    return u
def allnight():
    square('dusk',ox=.6);a_=Al((0,1.6,0),1.3,pole=1.7);X=[folk(0,(-1.0,.1,0)),folk(1,(1.0,.1,0)),folk(5,(-.45,.5,0)),folk(2,(.55,.6,0)),grandpa((-1.35,1.0,0)),greg((1.4,1.0,0))];B_=[bub(s,x,z,w,.30,.14,-.2) for s,x,z,w in(('I LIKE ONIONS',-.52,1.98,1.05),("I'M SCARED OF DUCKS",.32,2.32,1.5))];c=S_(((0,-4.6,1.5),(0,0,1.65)),((0,-4.2,1.5),(0,0,1.7)),37)
    def u(k,t,T): a_(1,T);cheer(X,T,'joy',.8);[setattr(b,'scale',(max(.001,back((k-.3*i)*5)),)*3) for i,b in enumerate(B_)];c(k,T)
    return u
def broken():
    square(ox=.6);a_=Al((0,.4,0),1.5,pole=.8);D=Dust((0,.2,1.),80,(.6,.5,1.6),(.35,.33,.36),6);c=S_(((0,-3.8,1.3),(0,0,1.55)),((0,-3.2,1.3),(0,0,1.5)),38);sp=tube([(0,0,.6),(.12,0,.72),(-.08,0,.84),(.14,0,.96)],.02,mat('steel',(.6,.62,.66),.2,1),a_.b)
    def u(k,t,T): x=ease(k*4-1.4);a_(float(k<.35),T);D(T*1.3,2.*(k>.33)*(1-.5*k));a_.b.rotation_euler=(.1,.55*x,.1*x);sp.hide_render=k<.35;c(k,T)
    return u
def nowtruth():
    square();h=captain((-.42,-.2,0));m=mom((.45,.05,0),-.1);X=crowd_();D=Dust((0,0,.6),50,(1.4,.4,1.6),(1,.45,.45),7);c=S_(((.1,-4.0,1.3),(0,0,1.2)),((0,-3.4,1.3),(0,0,1.22)),38)
    def u(k,t,T): D(T,1);cheer(X,T,'joy',.6);m.pose((.9,.1),(.3,.3),head=(0,-.12,0));m.face('happy',0,m.idle(T),'happy');m.look(-.5);h.pose((.3,1.4),(.6,-.1),head=(0,.14,0));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def still67():
    b=board();p=folk(1,(.62,.6,0),-.15,glasses=True);h=captain((-.60,-.1,0),.5);c=S_(((.1,-4.2,1.5),(.0,.3,1.60)),((0,-3.7,1.5),(.0,.3,1.60)),38)
    def u(k,t,T): h67(p,T,ease(k*3-1));p.face('joy',.4,eyes='open');h.pose((.1,.1),(.1,.1),head=(0,0,.15 if k<.6 else -.45));say(h,'K',T,'neutral');h.look(.8 if k<.6 else 0);c(k,T)
    return u
def comeon():
    b=board();h=captain((0,-.4,0));p=folk(1,(.75,.6,0),-.1,glasses=True);c=S_(((0,-3.3,1.4),(0,0,1.35)),((0,-2.4,1.3),(0,0,1.28)),38)
    def u(k,t,T): h67(p,T);p.face('joy',.4,eyes='open');h.pose((.6,1.5+.4*sin(T*16)),(.6,1.5-.4*sin(T*16)),head=(-.12,.06*sin(T*14),0));say(h,'K',T,'angry');c(k,T)
    return u
