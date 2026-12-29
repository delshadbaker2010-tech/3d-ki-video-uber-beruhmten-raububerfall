"""shots of "black" """
from town import *
import math
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from power_shots import Sea,stormy
KEEP=('m_tung', 'map1', 'map2', 'sorry_', 'pizza', 'doorstep', 'smiles')
STILL=('map1', 'map2', 'm_tung')
SH=[(0,0,'open_'),(1,0,'wears'),(1,3,'hisho'),(1,7,'hiscat'),(2,0,'nightb'),(2,7,'bang'),(3,0,'m_tung'),(4,0,'pizza'),(5,0,'ball'),(5,4,'garden'),(6,0,'byeball'),(7,0,'doorstep'),(8,0,'weird'),(9,0,'missing'),(9,6,'nobed'),(10,0,'knew'),(11,0,'mob'),(12,0,'uphill'),(12,8,'spoon'),(13,0,'kick'),(14,0,'inside'),(15,0,'map1'),(15,7,'map2'),(16,0,'tells'),(17,0,'never'),(18,0,'quake'),(19,0,'moves'),(20,0,'nohouse'),(21,0,'ship'),(22,0,'beds'),(23,0,'gregbed'),(24,0,'wave'),(24,3,'carried'),(25,0,'sorry_'),(26,0,'smiles'),(27,0,'visit'),(28,0,'gohome'),(29,0,'cat1'),(30,0,'cat2')]
def mr(loc=(0,0,0),rz=0,**k): return P(loc,rz,1.18,**dict(dict(skin=(.78,.58,.48),top=(.06,.06,.08),coat=(.035,.03,.05),pants=(.05,.05,.07),shoes=(.03,.03,.035),hair=(.05,.05,.06),cut='long',hat='top',brow=(.03,.03,.035),tall=.22,cheeks=True),**k))
def hatdark(p): bs(p.M('hat','bn',(0,0,0)))['Base Color'].default_value=(.30,.10,.45,1);return p
def cat(loc,rz=0,c=(.05,.05,.06)):
    e=emp(loc,None,(0,0,rz));b=mat('cat%.2f'%c[0],c,.8);box((0,.12,.26),(.28,.50,.26),b,e,.07);[box((.09*x,.12+.17*y,.08),(.08,.09,.18),b,e,.03) for x in(-1,1) for y in(-1,1)];h=emp((0,-.18,.46),e);box((0,0,.05),(.36,.30,.30),b,h,.07);[cyl((.12*d,0,.24),.075,.14,b,h,v=4,r2=.008) for d in(-1,1)];y=mat('cey',(.85,.95,.20),.3,emit=.8);[(sph((.085*d,-.152,.08),(.045,.015,.050),y,h,seg=16),sph((.085*d,-.166,.08),(.014,.01,.040),mat('ktx',INK),h,seg=10)) for d in(-1,1)];sph((0,-.16,.0),(.022,.02,.016),mat('cno',(.95,.45,.50),.5),h);t=emp((0,.36,.34),e);tube([(0,0,0),(0,.16,.10),(0,.18,.34),(0,.10,.46)],.045,b,t);return e,h,t
def bhouse(loc=(0,0,0),k=1.,lit=True,rz=0):
    """tall crooked black house; under the fence hides a hull"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;m=mat('bh',(.17,.14,.24),.8);r_=mat('bhr',(.32,.11,.46),.7);g=mat('bhg',(1,.62,.15),.4,emit=2.4 if lit else .1);t=mat('bht',(.20,.17,.26),.7)
    box((0,0,1.1),(1.9,1.4,2.2),m,e,.05);box((.25,0,2.75),(1.2,1.1,1.3),m,e,.05,(0,.06,0));cyl((.28,0,4.0),.98,1.3,r_,e,v=4,r2=.02);e.children[-1].rotation_euler=(0,.06,pi/4);cyl((-.62,0,2.6),.48,.9,r_,e,v=4,r2=.02);e.children[-1].rotation_euler=(0,0,pi/4)
    for x,z,w,h in((-.55,1.45,.42,.55),(.55,1.45,.42,.55),(.27,2.85,.46,.60)): box((x,-.70 if z<2 else -.55,z),(w+.12,.08,h+.12),t,e,.02);box((x,-.72 if z<2 else -.57,z),(w,.08,h),g,e,.01);box((x,-.765 if z<2 else -.615,z),(.04,.02,h),t,e,0);box((x,-.765 if z<2 else -.615,z),(w,.02,.04),t,e,0)
    d=emp((-.27,-.70,0),e);box((.27,0,.50),(.54,.08,1.0),mat('bdr',(.14,.05,.05),.6),d,.03);sph((.44,-.06,.5),.035,mat('gold',(1,.72,.25),.25,1),d,seg=10);return e,d
def hillset(mood='night'):
    if mood=='night': tone((.03,.03,.12),1.,(.22,.12,.36));sun((.9,.3,-.5),1.0,(.6,.6,1));light((0,-4.8,3),(0,0,1.),110,2.5,(.8,.78,1));light((-3,-1,5),(0,6,2.5),160,1.5,(.75,.72,1));r=random.Random(3);sm=mat('star',(1,.95,.8),.5,emit=4);[box((r.uniform(-12,12),26,r.uniform(6,20)),(.09,)*3,sm,None,0) for _ in range(70)];sph((-3.2,25,14.),1.8,mat('moon',(1,.93,.75),.8,emit=1.8))
    else: tone((.10,.42,.95),.62,(.62,.85,1));sun(e=4.3,col=(1,.90,.74));light((0,-4.5,2.4),(0,0,1),60,2.5,(1,.86,.72));[cloud(x,24,z,2.) for x,z in((-4,10),(5,12))]
    n=mood=='night';g=mat('hilb%d'%n,(.17,.27,.24) if n else (.25,.46,.14),.95);box((0,20,-.06),(120,80,.1),g,None,0);sph((0,7,-6.9),(9,7,8.4),g,None,seg=60);f=mat('fen',(.05,.045,.06),.7);[box((x,2.4,.35),(.09,.06,.8),f,None,.01) for x in [-2.4+.3*i for i in range(17)] if abs(x)>.5];[box((1.45*d,2.4,.45),(1.8,.05,.06),f,None,0) for d in(-1,1)]
    def dead(x,y,s): tube([(x,y,0),(x+.05,y,.8*s),(x-.1,y,1.5*s)],.07*s,mat('trd',(.10,.07,.08),.9));[tube([(x,y,z*s),(x+a*s,y,(z+.45)*s),(x+a*1.5*s,y,(z+.5)*s)],.03*s,mat('trd')) for z,a in((.8,.4),(1.0,-.45),(1.3,.3))]
    dead(-2.0,3.0,1.2);dead(2.3,3.3,1.4)
def workshop(key=.8,win='night'):
    room((.26,.20,.34),(.22,.13,.10),win=win,key=key,wx=1.35);light((-.6,-.6,2.4),(0,.4,.9),40,.5,(1,.70,.35));[box((-1.9+.18*i,1.85,2.3-.05*(i%2)),(.05,.05,.5),mat('tool%d'%(i%2),((.45,.25,.10),(.55,.57,.60))[i%2],.5),None,.01) for i in range(5)]
def torch(p,i=1): e=emp((0,-.10,-.52),p.arm[i],(1.7,0,0));cyl((0,0,.0),.035,.6,mat('stick',(.45,.22,.08),.8),e);f=[sph((0,0,.36+.09*j),(.10-.025*j,.10-.025*j,.13),mat('fla%d'%j,((1,.35,.05),(1,.65,.12),(1,.90,.45))[j],.5,emit=4),e,seg=14) for j in range(3)];return lambda T:[setattr(o,'scale',((.10-.025*j)*(1+.2*sin(T*17+j*2)),)*2+(.13*(1+.25*sin(T*21+j)),)) for j,o in enumerate(f)]
def open_():
    square();h=captain();X=crowd_();b=hatdark(mr((.62,3.1,0),-.1));c=S_(((-.5,-3.6,.95),(0,0,1.10)),((.25,-4.5,1.35),(0,0,1.18)),34);c.__class__
    def u(k,t,T):
        a=back(t/.35);y=k>.45
        for i,p in enumerate(X): j=.03*sin(T*38+i)*y;x=p.x0.x;p.r.location.x=x*(1+.45*ease(k*3-1.2));p.pose((.2,.3) if not y else (2.3,-.3),(.2,.3) if not y else (2.3,-.3),head=(0,j,0));p.face('happy' if not y else 'shock',0)
        b.r.location.y=3.4-2.5*ease(k*2-.6);b.pose((.05,.08),(.05,.08),head=(.08,0,0));b.face('neutral',0,b.idle(T));h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def wears():
    square('dusk',ox=1.5);b=hatdark(mr());c=S_(((.3,-3.8,.5),(0,0,1.25)),((0,-3.2,.7),(0,0,1.40)),36)
    def u(k,t,T): b.walk(T,1.1,.3);b.h.rotation_euler=(.08,0,0);b.face('neutral',0,b.idle(T));c(k,T)
    return u
def hisho():
    hillset();bhouse((0,6.3,1.35),1.05);c=S_(((-.6,-3.8,.9),(0,2,2.9)),((.4,-3.0,1.0),(0,2,3.0)),30)
    def u(k,t,T): c(k,T)
    return u
def hiscat():
    hillset();e,h,tl=cat((0,.0,.0));c=S_(((.2,-2.6,.7),(0,0,.50)),((0,-2.0,.6),(0,0,.50)),39)
    def u(k,t,T): tl.rotation_euler=(0,.5*sin(T*4),0);h.rotation_euler=(0,.12*sin(T*2),0);c(k,T)
    return u
def nightb():
    room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.7);box((0,.55,.30),(1.25,1.9,.42),mat('bed',(.55,.28,.10),.6),None,.05);h=captain((0,-.1,.50));bl=box((0,-.28,.80),(1.1,.7,.55),mat('blk',(.90,.30,.12),.9),None,.14);box((0,1.2,.75),(.95,.45,.25),mat('pil',WHITE,.9),None,.09);c=S_(((0,-3.2,1.5),(0,0,1.25)),((0,-2.7,1.45),(0,0,1.28)),38)
    def u(k,t,T): h.sit((.9,-.2),(.9,-.2),head=(0,.02*sin(T*30),.3*sin(T*2)));say(h,'K',T,'shock');h.look(sin(T*2.4));c(k,T)
    return u
def bang():
    hillset();bhouse((0,6.3,1.35),1.05,lit=False);L=light((0,4,2.6),(0,5.5,2.6),0,.8,(1,.65,.2));W=[word('BANG!',(x,1.2,z),.50,mat('bgw',(1,.62,.10),.5,emit=1.),ext=.04) for x,z in((-.75,2.2),(.75,2.75),(0,3.6))];g=mat('bhg',(1,.62,.15),.4,emit=2.4);i=bs(g);c=S_(((0,-4.2,1.),(0,2,2.8)),((0,-3.4,1.),(0,2,2.8)),31)
    def u(k,t,T):
        q=[max(0,1-abs(t-.12-.36*j)*6) if t<.12+.36*j else max(0,1-(t-.12-.36*j)*3.4) for j in range(3)];i['Emission Strength'].default_value=.3+5*max(q);L.data.energy=260*max(q);i['Emission Color'].default_value=(1,.62,.15,1)
        for j,o in enumerate(W): o.scale=(max(.001,back((t-.05-.36*j)*7) if t>.05+.36*j else .001),)*3
        c(k,T);lib.S.camera.location.x+=.03*max(q)*sin(T*60)
    return u
def monsters():
    square(ox=1.);b=folk(0,(-.35,-.1,0),.1);h=captain((.75,.1,0),-.4);m=mat('bubl',(.96,.96,.98),.8,emit=.15);[sph((x,.05,z),(a,.10,q),m,None,seg=22) for x,z,a,q in((0,2.55,.70,.42),(-.45,2.5,.36,.30),(.45,2.55,.36,.32),(.1,2.12,.10,.08),(-.05,1.98,.06,.05))];mo=mat('mons',(.40,.12,.60),.7);box((0,-.10,2.52),(.52,.08,.50),mo,None,.05);[cyl((.2*d,-.10,2.85),.07,.20,mo,None,v=4,r2=.01) for d in(-1,1)];[sph((.12*d,-.15,2.60),(.08,.03,.09),mat('ktwe',(.95,.95,.95),.4,emit=.4),None,seg=14) for d in(-1,1)];[sph((.12*d,-.18,2.59),(.035,.02,.045),mat('ktx',INK),None,seg=10) for d in(-1,1)];[cyl((-.15+.1*i,-.16,2.42),.045,.10,mat('ktw',WHITE,.6),None,(pi,0,0),v=4,r2=.004) for i in range(4)];c=S_(((.1,-4.2,1.4),(.02,0,1.55)),((0,-3.7,1.4),(.02,0,1.58)),37)
    def u(k,t,T): b.pose((.6,1.7+.2*sin(T*8)),(.6,1.7-.2*sin(T*8)),head=(-.05,.05*sin(T*5),-.15));b.face('shock',.6*bounce(T,2.6));h.pose((.2,.2),(.2,.2));say(h,'K',T,'shock');h.look(-.8);c(k,T)
    return u
def pizza():
    square(ox=-.6);g=greg((0,0,0));e=emp((0,-.55,.62),None,(.95,0,0));cyl((0,0,0),.40,.04,mat('crust',(.85,.52,.20),.8),e,v=40,bev=.015);cyl((0,0,.025),.35,.02,mat('chs',(1,.78,.25),.6),e);[box((.2*cos(i*1.26),.2*sin(i*1.26),.045),(.12,.10,.03),mat('pine',(1,.95,.15),.5,emit=.2),e,.015,(0,0,i)) for i in range(5)];X=[folk(1,(-1.1,1.0,0)),folk(5,(1.1,1.1,0))];c=S_(((.1,-3.4,1.4),(0,0,1.15)),((0,-2.8,1.4),(0,0,1.18)),38)
    def u(k,t,T): g.pose((1.1,-.1),(1.1,-.1),head=(0,.05*sin(T*8),0));say(g,'R',T,'shock');[(p.pose((2.3,-.3),(2.3,-.3)),p.face('shock',.5)) for p in X];c(k,T)
    return u
def mkball(k=.24): 
    e=emp((0,0,0));sph((0,0,0),k,mat('ball',(.92,.20,.08),.5),e,seg=30);[tor((0,0,0),k*1.002,.02,mat('ktw',WHITE,.6),e,r_) for r_ in((0,0,0),(pi/2,0,0))];return e
def ball():
    square(ox=1.4);h=captain((-.2,0,0),-.3);b=mkball();c=S_(((.2,-4.2,1.2),(.05,0,1.2)),((0,-4.6,1.3),(.1,0,1.45)),36)
    def u(k,t,T): x=ease((k-.35)*5);h.pose((.4,.8),(.4,.8),-.6*(1-x)+.0,-.8+2.2*x if k>.3 else -.8,head=(0,0,0),lean=(-.12*x,0,0));say(h,'K',T,'happy');f=max(0,t-.62);b.location=(.10+1.3*f,-.40+3.*f,.24+4.2*f-1.*f*f);b.rotation_euler=(-T*8,T*3,0);c(k,T)
    return u
def garden():
    hillset();bhouse((0,6.3,1.35),1.05);b=mkball();c=S_(((.4,-3.6,1.2),(0,2,2.1)),((0,-2.8,1.1),(0,2,1.8)),31)
    def u(k,t,T): x=min(1,k*1.15);b.location=(-1.4+1.8*x,.4+3.4*x,1.2+3.6*x-3.7*x*x);b.rotation_euler=(-T*9,T*3,0);c(k,T)
    return u
def byeball():
    square('dusk',ox=1.4);h=captain();c=S_(((0,-3.0,1.2),(0,0,1.15)),((0,-2.6,1.2),(0,0,1.18)),38)
    def u(k,t,T): h.pose((.1,.1),(.4,2.2+.35*sin(T*8)),head=(.05,.10,0));say(h,'K',T,'sad');c(k,T)
    return u
def doorstep():
    square(ox=-2.2,houses=True);house(0,1.6,PAL[1],3.0,3.,seed=1);box((-.66,.42,.05),(1.2,.7,.10),mat('step',(.70,.66,.60),.9),None,.02);b=mkball(.26);b.location=(-.55,.35,.36);pt=box((0,-.262,.05),(.18,.02,.14),mat('patch',(.55,.25,.75),.7),b,.02);h=captain((.45,-.05,0),.35);D=Dust((-.55,.3,.2),24,(.35,.2,.5),(1,.85,.4),7);c=S_(((.2,-4.0,1.2),(-.05,0,1.05)),((-.05,-3.1,1.1),(-.08,0,.95)),38)
    def u(k,t,T): D(T,1);b.rotation_euler=(0,0,.15*sin(T*2));h.pose((1.4*ease(k*2-.5),.3),(.3,.4),head=(.12,0,-.75));say(h,'K',T,'shock' if k<.5 else 'neutral');h.look(-.9,-.6);c(k,T)
    return u
def weird():
    square(ox=-1.2);h=captain();b=mkball(.24);b.parent=h.t;b.location=(0,-.45,.18);pt=box((0,-.242,.05),(.18,.02,.14),mat('patch',(.55,.25,.75),.7),b,.02);c=S_(((0,-2.4,1.2),(0,0,1.15)),((0,-2.1,1.2),(0,0,1.18)),39)
    def u(k,t,T): h.pose((1.2,-.15),(1.2,-.15),head=(0,.16,0));say(h,'K',T,'neutral');h.brow[0].location.z+=.04;c(k,T)
    return u
def missing():
    square(ox=.5);X=[folk(1,(-.95,.4,0)),folk(5,(.95,.5,0))];h=captain((0,-.4,0));R_=[tor((0,0,.12*i),.26,.055,mat('rope',(.70,.50,.25),.9),None) for i in range(3)];[setattr(o,'location',(-.7,-.5,.07+.11*i)) for i,o in enumerate(R_)];W=[box((.72,-.5,.08+.13*i),(.7,.22,.11),mat('plank2',(.80,.50,.22),.8),None,.02,(0,0,.1*i)) for i in range(3)];D=[Dust((x,-.5,0),30,(.4,.3,.5),(.95,.92,.88),30+i) for i,x in enumerate((-.7,.7))];q=[word('?',(x,-.4,.8),.4,mat('qm',(.95,.06,.03),.5,emit=.5)) for x in(-.7,.7)];c=S_(((.1,-4.0,1.3),(0,0,1.05)),((0,-3.6,1.3),(0,0,1.05)),37)
    def u(k,t,T):
        a,b=k>.50,k>.76;[setattr(o,'hide_render',a) for o in R_];[setattr(o,'hide_render',b) for o in W];D[0](T*1.5,2.*a*(1-(k-.5)*2));D[1](T*1.5,2.*b*(1-(k-.76)*3));q[0].hide_render=not a;q[1].hide_render=not b;[(p.pose((.4,.5),(.4,.5)),p.face('shock' if a else 'neutral',0,p.idle(T))) for p in X];h.pose(head=(.1,0,-.5 if k<.7 else .5));say(h,'K',T,'neutral' if not a else 'shock');h.look(-.8 if k<.7 else .8,-.6);c(k,T)
    return u
def nobed():
    room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.9);b=folk(0,(0,-.1,0));p=box((0,0,0),(.9,.45,.2),mat('pil',WHITE,.9),None,.09);z=[word('z',(.45+.2*i,.2,1.3+.25*i),.2+.08*i,mat('zz',WHITE,.6,emit=.4)) for i in range(2)];p.location=(0,-.35,.14);D=Dust((0,.2,0),50,(.8,.7,.5),(.95,.92,.88),5);c=S_(((0,-3.6,1.6),(0,0,.85)),((0,-3.2,1.5),(0,0,.85)),38)
    def u(k,t,T): b.r.location=(0,.35,.26);b.b.rotation_euler=(1.35,0,0);b.pose((2.6,.7),(2.6,.7),head=(-.75,.05,0));b.face('shock' if k>.5 else 'neutral',0,1,'open' if k>.45 else 'shut');[setattr(o,'hide_render',k>.45) for o in z];D(T*1.5,1.6*(1-k));c(k,T)
    return u
def knew():
    square('dusk',ox=.4);X=crowd_(((0,(-.72,0,0)),(1,(.72,.05,0)),(4,(0,.6,0)),(5,(1.4,1.1,0)),(3,(-1.4,1.1,0))));c=S_(((0,-4.0,1.2),(0,0,1.25)),((0,-3.2,1.2),(0,0,1.3)),37)
    def u(k,t,T): x=ease(k*3-1);[(p.pose((.2,.2),(.2,.2),head=(.05,0,(.7 if p.x0.x<0 else -.7)*(1-x)+.5*x)),p.face('angry' if x>.5 else 'neutral',0,p.idle(T)),p.look(.8*x)) for p in X];c(k,T)
    return u
def mob():
    square('dusk',ox=.4);X=crowd_(((0,(-.72,-.1,0)),(1,(.72,-.05,0)),(4,(0,.5,0)),(5,(1.4,1.1,0)),(3,(-1.4,1.1,0))));F=[torch(p) for p in X[:3]];c=S_(((0,-4.2,1.),(0,0,1.35)),((0,-3.6,1.),(0,0,1.4)),37)
    def u(k,t,T): [(p.pose((.4,1.8),(1.9+.4*bounce(T+i*.1,3),.25),z=.08*bounce(T+i*.1,3)),p.face('angry',max(.5,tk('C',T)))) for i,p in enumerate(X)];[f(T) for f in F];c(k,T)
    return u
def uphill():
    hillset();bhouse((.6,7.2,1.35),.95);X=[folk(0,(-.8,1.6,0),pi),folk(1,(.5,1.4,0),pi),folk(4,(-.2,.5,0),pi),folk(6,(1.1,.6,0),pi)];h=captain((-.75,-.5,0),pi);F=[torch(p) for p in X[:3]];light((0,0,2.4),(0,1,1.),50,1.,(1,.6,.25));c=S_(((-.3,-4.8,1.7),(0,2,2.)),((.2,-4.4,1.8),(0,2,2.1)),32)
    def u(k,t,T): [f(T) for f in F];[(p.walk(T+i*.17,1.8,.5),setattr(p.r.location,'y',p.x0.y+1.0*k),setattr(p.arm[1],'rotation_euler',(-2.0-.2*sin(T*8+i),0,0)),p.face()) for i,p in enumerate(X+[h])];c(k,T)
    return u
def spoon():
    hillset();g=greg();e=emp((0,-.10,-.52),g.arm[1],(1.25,0,0));cyl((0,0,.16),.03,.5,mat('steel',(.6,.62,.66),.2,1),e);sph((0,0,.50),(.14,.05,.18),mat('steel'),e);light((-.6,-1.8,1.6),(0,0,1.),40,.6,(1,.6,.25));c=S_(((0,-3.0,1.1),(0,0,1.25)),((0,-2.4,1.1),(0,0,1.28)),38)
    def u(k,t,T): g.pose((.35,.75),(1.25+.12*sin(T*9),.30),head=(-.05,0,0),z=.03*bounce(T,2.5));g.face('angry',0);c(k,T)
    return u
def kick():
    workshop(.8);D=Dust((0,1.2,0),70,(.6,.4,.8),(.9,.86,.8),5);dw=mat('skirt');box((0,1.98,1.05),(1.3,.08,2.2),mat('nigh',(.10,.10,.30),.9,emit=.5),None,0);[box((.68*s,1.93,1.05),(.12,.1,2.2),dw,None,.02) for s in(-1,1)];d=emp((0,1.85,0));box((0,0,1.0),(1.2,.08,2.0),mat('bdr',(.14,.05,.05),.6),d,.03);h=captain((0,1.45,0));g=greg((.75,1.9,0));L=light((0,2.4,1.8),(0,0,.5),60,.8,(.6,.65,1));c=S_(((.2,-3.6,1.4),(0,0,1.1)),((0,-3.0,1.4),(0,0,1.05)),36)
    def u(k,t,T): x=min(1,max(0,t-.42)/.28);d.rotation_euler=(1.5*x*x,0,0);d.location.y=1.85-.5*x;D(T*1.6,2.*(x>=1)*(1-ease(k-.3)));h.r.location.y=1.75-.9*ease((k-.55)*2);h.r.location.z=.0;h.pose((.4,.8),(.4,.8),0,1.3*(1-ease(k*2-.6)));say(h,'K',T,'angry');g.pose();g.face('angry');c(k,T)
    return u
def inside():
    workshop(.9);b=hatdark(mr((.55,.7,0),-.25));h=captain((-.6,-.35,0),.7);table(.55,-.05,1.1,.5,.62,(.30,.16,.10));lamp_=box((.8,-.05,.78),(.14,.14,.22),mat('lampg1',(1,.80,.45),.4,emit=6),None,.03);c=S_(((-.2,-4.0,1.4),(0,0,1.25)),((.05,-3.3,1.4),(.05,0,1.28)),37)
    def u(k,t,T): b.pose((.4,.3),(.4,.3),head=(.05,0,-.1));b.face('sad',0,b.idle(T));b.look(-.8,-.4);h.pose((.2,.3),(.2,.3),head=(0,0,-.2));say(h,'K',T,'shock');h.look(.8*(k>.5));c(k,T)
    return u
def mapset():
    workshop(1.,None);box((0,1.9,1.75),(1.9,.05,1.5),mat('mapp',(.88,.78,.55),.9),None,.02);w=mat('mps',(.20,.45,.70),.8);l=mat('mpl',(.35,.55,.25),.8);box((0,1.86,1.35),(1.8,.02,.55),w,None,.02);box((-.35,1.855,1.72),(1.0,.02,.42),l,None,.08);
    for i in range(6): x=-.72+.17*i;z=1.68+.10*(i%2);box((x,1.84,z),(.11,.02,.10),mat('mph%d'%(i%3),((.8,.3,.2),(.9,.7,.3),(.4,.5,.7))[i%3],.8),None,.01);cyl((x,1.84,z+.08),.075,.02,mat('mpr',(.35,.12,.08),.8),None,(pi/2,0,0),v=3)
    W=emp((.55,1.83,1.15));q=mat('mpw',(.06,.18,.55),.7);tube([(-.35,0,0),(-.15,0,.35),(.10,0,.75),(.30,0,.85),(.22,0,.62),(.08,0,.60)],.055,q,W);[tube([(-.25+.12*i,0,-.02),(-.05+.10*i,0,.28),(.12+.07*i,0,.55)],.03,q,W) for i in range(3)];r=mat('ktred',(.80,.05,.10),.6);ar=emp((.18,1.82,1.98));box((0,0,0),(.55,.02,.06),r,ar,0,(0,.3,0));cyl((-.30,0,.10),.10,.02,r,ar,(pi/2,0,0),v=3);word('TONIGHT',(.35,1.82,2.28),.20,r);return W
def map1():
    W=mapset();h=captain((-.45,-.2,0),pi+.2);c=S_(((-.2,-2.6,1.6),(0,1,1.65)),((.05,-1.6,1.7),(0,1,1.72)),36)
    def u(k,t,T): h.pose((.2,.2),(.2,.2));h.face();c(k,T)
    return u
def map2():
    W=mapset();c=S_(((.2,-.9,1.7),(.35,1.8,1.7)),((.3,-.35,1.7),(.40,1.8,1.7)),38)
    def u(k,t,T): W.location.x=.70-.25*k;W.scale=(1+.15*k,)*3;c(k,T)
    return u
def tells():
    workshop(.9);b=hatdark(mr((.15,.1,0),-.1));h=captain((-.85,-.1,0),.6);c=S_(((.1,-3.4,1.5),(-.02,0,1.40)),((.1,-2.5,1.5),(.10,0,1.45)),38)
    def u(k,t,T): b.pose((.2,.2),(1.4*ease(k*3),.1+.1*sin(T*3)),head=(.08,.04*sin(T*2),.25));say(b,'B',T,'neutral' if k<.4 else 'sad');b.look(-.5,-.4);h.pose(head=(-.12,0,.1));h.face('shock' if k<.4 else 'sad',0,h.idle(T));h.look(.7,.8);c(k,T)
    return u
def never():
    workshop(.7);b=hatdark(mr((0,.1,0)));c=S_(((0,-2.7,1.5),(0,0,1.45)),((0,-2.0,1.5),(0,0,1.50)),39)
    def u(k,t,T): b.pose((.05,.08),(.05,.08),head=(.14,.03*sin(T*1.5),0));say(b,'B',T,'sad');b.look(0,-.6 if k<.6 else 0);b.tear(T,ease(k*2-.8)*.8);c(k,T)
    return u
def quake():
    workshop(.8);X=[captain((-.62,-.1,0)),greg((.42,.0,0)),folk(1,(1.0,.5,0)),folk(0,(-1.2,.6,0))];D=Dust((0,0,1.6),60,(1.2,.8,.8),(.7,.66,.60),5);c=S_(((0,-3.8,1.4),(0,0,1.15)),((0,-3.5,1.4),(0,0,1.15)),37)
    def u(k,t,T): [(p.pose((.4,1.3+.4*sin(T*15+i)),(.4,1.3-.4*sin(T*15+i)),head=(0,.12*sin(T*13+i),0),lean=(0,.10*sin(T*11),0)),p.face('shock',.4)) for i,p in enumerate(X)];say(X[0],'K',T,'shock');D(T*1.2,1.4);c(k,T);cc=lib.S.camera;cc.location.x+=.035*sin(T*61);cc.location.z+=.03*sin(T*47);cc.rotation_euler.rotate_axis('Z',.025*sin(T*13))
    return u
def shipobj(loc=(0,0,0),k=1.):
    e,d=bhouse(loc,k);w=mat('hull',(.16,.08,.07),.7);g=mat('hulg',(.95,.65,.12),.5)
    for i in range(5): a=1-.10*(4-i);box((0,-.05,-.28-.30*(4-i)+.0),(3.0*a,2.3,.31),w,e,.05)
    [cyl((d_*1.52,-.05,-.40),.55,2.2,w,e,(pi/2,0,0),v=3) for d_ in()];box((0,-.05,-.08),(3.25,2.45,.12),g,e,.03);[cyl((-1.1+.55*i,-1.22,-.55),.13,.06,g,e,(pi/2,0,0),v=20) for i in range(5)];[cyl((-1.1+.55*i,-1.25,-.55),.09,.05,mat('bhg'),e,(pi/2,0,0),v=20) for i in range(5)]
    [box((-1.5+.25*i,-1.2,.22),(.05,.05,.5),g,e,.01) for i in range(13)];box((0,-1.2,.48),(3.1,.07,.07),g,e,.01);return e
def moves():
    hillset();e=shipobj((0,6.3,.5),1.0);D=Dust((0,4.6,.8),90,(2.2,.6,1.4),(.75,.70,.68),5);sph((0,5.2,-2.4),(3.6,1.6,3.6),mat('hilb1'),None,seg=40);c=S_(((-.4,-3.6,1.),(0,2,2.7)),((.3,-3.2,1.1),(0,2,2.9)),30)
    def u(k,t,T): e.rotation_euler=(0,.05*sin(T*16),0);e.location=(.05*sin(T*31),6.3,.4+1.1*ease(k));D(T*1.4,2.4);c(k,T);lib.S.camera.location.x+=.02*sin(T*50)
    return u
def nohouse():
    hillset();h=captain((-.45,-.2,0));g=greg((.45,0,0));X=[folk(1,(1.2,.8,0)),folk(0,(-1.2,.8,0))];light((0,-2,2.6),(0,0,1.2),40,.6,(1,.65,.3));c=S_(((0,-3.2,1.1),(0,0,1.2)),((0,-2.6,.9),(0,0,1.25)),37)
    def u(k,t,T): [(p.pose((.3,.4),(.3,.4),head=(-.05-.30*ease(k*2),0,0)),p.face('shock',0,1),p.look(0,1)) for p in [g]+X];h.pose((.3,.4),(.3,.4),head=(-.05-.28*ease(k*2),0,0));say(h,'K',T,'shock');h.look(0,1);c(k,T)
    return u
class Sea2(Sea): pass
def ship():
    s=Sea2();e=shipobj((0,4.4,1.75),.95);r=rain(80,c=(.75,.7,1));L=light((0,0,4),(0,4,2.4),240,2.,(1,.8,.6));c=S_(((-1.4,-4.6,1.4),(0,2,2.7)),((.6,-6.0,2.),(0,2,2.8)),32)
    def u(k,t,T): s(T);r(T);y=s.h(0,4.4,T);e.location=(0,4.4,1.15+.35*ease(k*2)+.6*y);e.rotation_euler=(.03*sin(T*2),.07*sin(T*1.8),.10);c(k,T)
    return u
def bunk(x,y,z,c,p=None):
    box((x,y,z),(.92,.80,.10),mat('bkw',(.45,.24,.10),.7),None,.02);box((x,y,z+.11),(.86,.74,.14),mat('bkm%.2f'%c[0],c,.9),None,.05);box((x-.0,y+.22,z+.23),(.5,.28,.12),mat('pil',WHITE,.9),None,.05)
def cabin():
    room((.34,.20,.14),(.28,.15,.08),win=None,key=.95);[box((x,1.9,1.5),(.10,.12,3.2),mat('bkw',(.45,.24,.10),.7),None,.02) for x in(-1.5,-.5,.5,1.5)];[(cyl((x,1.97,2.65),.20,.05,mat('gold',(1,.72,.25),.25,1),None,(pi/2,0,0)),cyl((x,1.94,2.65),.15,.05,mat('nigw',(.12,.12,.35),.3,emit=.6),None,(pi/2,0,0))) for x in(-1.,0,1.)]
    C_=[(.85,.25,.15),(.15,.45,.75),(.95,.70,.15),(.25,.60,.35),(.60,.30,.70),(.95,.50,.55)];[bunk(x,1.35,z,C_[(i+3*j)%6]) for i,x in enumerate((-1.,0,1.)) for j,z in enumerate((.35,1.45))];light((0,-.8,2.6),(0,1.2,1.),70,.8,(1,.75,.45))
def beds():
    cabin();P_=[folk(1,(-1.,1.25,1.62)),folk(0,(0,1.25,1.62)),mom((1.,1.25,1.62)),folk(5,(-1.,1.15,.52)),grandpa((1.,1.15,.52)),folk(4,(0,1.15,.52))];[p.r.__setattr__('scale',(.72,)*3) for p in P_];h=captain((0,-.5,0));c=S_(((.4,-4.6,1.6),(0,.6,1.5)),((-.1,-4.0,1.6),(0,.6,1.5)),36)
    def u(k,t,T): [(p.sit((.6,.4),(.6,.4) if i%2 else (.4,2.2+.3*sin(T*8+i)),head=(0,.05*sin(T*2+i),0)),p.face('happy' if i%2 else 'joy',.2)) for i,p in enumerate(P_)];h.pose((.35,.8),(.35,.8),head=(-.05,0,.3*sin(T*2)));say(h,'K',T,'happy');c(k,T);lib.S.camera.rotation_euler.rotate_axis('Z',.03*sin(T*1.8))
    return u
def gregbed():
    cabin();g=greg((0,-.05,0));b=emp((0,.42,1.95));box((0,0,0),(.95,.06,.34),mat('bkw'),b,.03);word('GREG',(0,-.045,0),.24,mat('ktx',INK),b);e=emp((0,-.10,-.52),g.arm[1],(1.25,0,0));cyl((0,0,.16),.03,.5,mat('steel',(.6,.62,.66),.2,1),e);sph((0,0,.50),(.14,.05,.18),mat('steel'),e);c=S_(((0,-3.0,1.4),(0,0,1.32)),((0,-2.5,1.4),(0,0,1.34)),38)
    def u(k,t,T): g.pose((.2,.2),(1.15,.15),head=(-.05,.10,0));g.face('sad' if k<.4 else 'cry',0,g.idle(T));g.tear(T,1);g.look(0,.5);c(k,T)
    return u
def wave():
    s=Sea2();m=mat('gwav',(.10,.16,.46),.25);W=emp((0,0,0));[box((-5+.62*i,.12*sin(i*1.3),0),(.66,1.6,6.+.5*sin(i*.9)),m,W,.06) for i in range(17)];[box((-5+.62*i,-.7+.1*sin(i*2.),3.0+.25*sin(i*.9)),(.66,1.2,.55),mat('foam2',(.75,.80,1),.6,emit=.25),W,.12) for i in range(17)];e=shipobj((0,3.,1.5),.52);r=rain(90,c=(.75,.7,1));light((0,-3,4),(0,4,3),150,2.,(1,.85,.7));c=S_(((.3,-5.0,1.8),(0,2,2.6)),((0,-5.6,1.7),(0,2,3.0)),32)
    def u(k,t,T): s(T);r(T);W.location=(0,11-4.5*k,-.4+1.6*ease(k*1.3));W.rotation_euler=(.10,0,0);e.location=(0,3.,1.2+.6*s.h(0,3,T));e.rotation_euler=(.10*sin(T*3),.12*sin(T*2.2),.1);c(k,T)
    return u
def carried():
    s=Sea2();e=shipobj((0,3.4,1.5),.72);r=rain(60,c=(.75,.7,1));D=Dust((0,2.4,.4),70,(2.2,.8,.8),(.8,.85,1),5);light((0,-1,4),(0,3,2),180,2.,(1,.85,.65));c=S_(((-.8,-5.0,2.),(0,2,2.4)),((.5,-5.0,2.6),(0,2,2.9)),32)
    def u(k,t,T): s(T*1.3);r(T);D(T*1.5,1.6);e.location=(0,3.4,1.05+.55*sin(pi*min(1,k*1.1))+.5*s.h(0,3,T));e.rotation_euler=(.12*sin(T*2.5),.14*sin(T*2.),.1);c(k,T)
    return u
def sorry_():
    square(ox=.4);b=hatdark(mr((0,.35,0)));X=[folk(0,(-.95,-.2,0),.9),folk(1,(.95,-.2,0),-.9),folk(5,(-1.4,1.0,0),.6),folk(6,(1.4,1.0,0),-.6)];w=[word('SORRY',(x,-.1,z),.22,mat('awt2',(1,.72,.08),.5,emit=.6),ext=.02) for x,z in((-.85,2.0),(.85,2.1),(0,2.75))];c=S_(((.1,-4.6,1.4),(0,0,1.4)),((0,-3.9,1.4),(0,0,1.45)),37)
    def u(k,t,T): b.pose((.05,.1),(.05,.1),head=(.05,0,.2*sin(T*2)));b.face('shock' if k<.5 else 'neutral',0,b.idle(T));[(p.pose((.9,-.3),(.9,-.3),head=(.35,0,0),lean=(.25,0,0)),p.face('sad',0,1,'shut')) for p in X];[setattr(o,'rotation_euler',(pi/2,.1*sin(T*4+i),0)) for i,o in enumerate(w)];c(k,T)
    return u
def smiles():
    square(ox=.4);b=hatdark(mr((.25,.1,0),-.1));h=captain((-.62,-.1,0),.3);D=Dust((.25,0,.4),50,(.6,.3,1.6),(1,.85,.45),7);c=S_(((.1,-3.2,1.5),(0,0,1.42)),((.2,-2.3,1.55),(.18,0,1.52)),39)
    def u(k,t,T): x=k>.48;D(T,ease(k*3-1.4));b.pose((.1,.1),(.1,.1),head=(.03,.05*x,.15));b.face('neutral' if not x else 'happy',0,b.idle(T),'open' if k<.7 else 'happy');b.look(-.5,-.4);h.pose((.2,1.2),(.2,.3),head=(-.12,0,.1));say(h,'K',T,'joy',eyes='open');h.look(.7,.8);c(k,T)
    return u
def visit():
    hillset('day');bhouse((0,3.6,.0),.95,lit=False);b=hatdark(mr((0,.55,0)));X=[folk(0,(-.95,.0,0)),folk(1,(.95,.0,0)),folk(4,(-.6,1.6,0)),greg((.7,1.5,0)),folk(5,(1.6,1.,0)),mom((-1.7,1.,0))];h=captain((0,-.45,0));f=confetti(50);c=S_(((.2,-5.0,1.5),(0,0,1.5)),((0,-4.3,1.5),(0,0,1.45)),36)
    def u(k,t,T): f(T);cheer(X,T,'joy',.8);b.pose((.1,.1),(.1,.1),head=(0,0,.4*sin(T*3)));b.face('neutral',0,b.idle(T));h.pose((.3,2.0),(.3,2.0),z=.06*bounce(T,2.4));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def gohome():
    hillset('day');b=hatdark(mr());X=[folk(0,(-.75,.55,0)),greg((.75,.55,0))];ph=party_=None;c=S_(((0,-3.0,1.5),(0,0,1.45)),((0,-2.4,1.5),(0,0,1.5)),39)
    def u(k,t,T): cheer(X,T,'joy',.5);b.pose((.1,.1),(.1,.1),head=(.03,0,0));say(b,'B',T,'neutral' if k<.72 else 'happy');b.look(0 if k<.6 else .5);c(k,T)
    return u
def cat1():
    room((.50,.75,.78),(.70,.72,.72),win='day');box((0,.0,.32),(1.3,.8,.62),mat('tub',(.93,.93,.92),.3),None,.12);w=box((0,0,.60),(1.12,.62,.06),mat('wat',(.35,.70,.95),.1),None,.02);r=random.Random(2);fo=[sph((r.uniform(-.5,.5),r.uniform(-.28,.25),.66+r.uniform(0,.05)),r.uniform(.06,.13),mat('foam',(.93,.95,1),.7),None,seg=14) for _ in range(24)];e,hd,tl=cat((0,.02,.48));e2,h2,t2=cat((0,.02,.48),0,(.92,.91,.88));h=captain((-.95,.35,0),.5);br=box((0,-.1,-.55),(.12,.22,.10),mat('bru',(.95,.55,.15),.8),h.arm[1],.03);D=Dust((0,-.2,.7),60,(.6,.3,.6),(.9,.95,1),5);c=S_(((.1,-3.5,1.4),(-.05,0,.98)),((0,-2.7,1.3),(0,0,.98)),38)
    def u(k,t,T): x=k>.62;[setattr(o,'hide_render',x) for o in rec(e)];[setattr(o,'hide_render',not x) for o in rec(e2)];hd.rotation_euler=h2.rotation_euler=(0,.1*sin(T*9),0);h.pose((1.2+.3*sin(T*14),-.4),(1.5+.35*sin(T*16),.5),head=(.1,0,-.1));say(h,'K',T,'happy');h.look(.8,-.4);D(T*1.5,1.5);c(k,T)
    return u
def rec(e): return [o for o in e.children_recursive if o.type=='MESH']
def cat2():
    square(ox=.6);e,hd,tl=cat((0,-.55,.0),0,(.92,.91,.88));h=captain((-.55,.05,0),.15);b=hatdark(mr((.55,.25,0),-.15));D=Dust((0,-.5,.2),40,(.5,.3,.8),(1,.9,.5),7);c=S_(((.1,-4.0,1.2),(0,0,1.10)),((0,-3.4,1.1),(0,0,1.05)),37)
    def u(k,t,T): D(T,1);tl.rotation_euler=(0,.5*sin(T*4),0);hd.rotation_euler=(0,.12*sin(T*2.5),0);h.pose((.3,.6),(.3,.6),head=(0,.05*sin(T*4),0));say(h,'K',T,'happy');b.pose((.1,.1),(.1,.1),head=(.12,0,.1));b.face('happy',0,b.idle(T));b.look(-.4,-1);c(k,T)
    return u
# ---- meme guests
import memes as MM
m_tung=MM.tungbubble
