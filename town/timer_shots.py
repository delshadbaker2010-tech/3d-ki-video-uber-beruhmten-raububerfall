"""shots of "timer" """
from door_shots import *
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'heads'),(1,0,'nobody'),(1,6,'zero0'),(2,0,'gp90'),(2,6,'mom60'),(2,9,'greg200'),(3,0,'broccoli'),(4,0,'wake'),(4,6,'onehour'),(5,0,'scream'),(6,0,'doctor'),(6,5,'friends'),(6,9,'dogleft'),(7,0,'stop1'),(7,5,'stop2'),(8,0,'under'),(8,6,'under2'),(9,0,'rocket'),(9,3,'moon'),(10,0,'tenmin'),(10,3,'afraid'),(11,0,'alone'),(11,1,'except_'),(12,0,'moveover'),(12,3,'icecream'),(13,0,'tookhand'),(13,4,'three_'),(14,0,'zero'),(15,0,'nothing'),(16,0,'noanswer'),(16,4,'birds'),(16,10,'frozen'),(17,0,'lookup'),(17,5,'words_'),(18,0,'gameover'),(18,2,'continue_'),(19,0,'never'),(20,0,'howlong'),(20,5,'watching'),(21,0,'yours'),(22,0,'please')]
G_=(.02,.95,.22);R_=(1.,.035,.03);Y_=(1.,.66,.02)
def outline(txt,q,m,e,k=.062):
    """thick dark edge: eight shifted copies that share one text"""
    a=word(txt,(0,.03,0),q,m,e,ext=.02);a.data.offset=.030*q
    for i in range(8): o=a if i==0 else bpy.data.objects.new('ol',a.data);(i and lib.S.collection.objects.link(o));o.parent=e;o.rotation_euler=(pi/2,0,0);o.location=(k*q*cos(i*pi/4),.03,k*q*sin(i*pi/4))
    return a
class Timer:
    """glowing digits over a head; t.set('00:59')"""
    n=0
    def __init__(s,p,txt,col=G_,z=2.42,size=.30):
        Timer.n+=1;s.e=emp((0,0,z),p.r if hasattr(p,'r') else p);s.m=mat('tmr%.2f%.2f'%col[:2],col,.4,emit=.95);q=size*1.38;s.o=word(txt,(0,0,0),q,s.m,s.e,ext=.02);s.o.data.offset=.030*q;s.k=outline(txt,q,mat('tmk%.2f'%col[0],tuple(.07*c for c in col),.8),s.e);s.size=size
    def set(s,x):
        if s.o.data.body!=x: s.o.data.body=s.k.data.body=x
    def face(s,T,k=1): s.e.location.z=s.e.location.z
def fmt(x): x=max(0,int(x));return '%02d:%02d'%(x//60,x%60)
def folkt(L,s0=0):
    X=[]
    for j,(i,x,y,r) in enumerate(L): p=one_(i,(x,y,.08 if abs(x)>3.05 else 0),r);X.append(p);p.tm=Timer(p,('41 Y','73 Y','12 Y','88 Y','55 Y','30 Y','66 Y')[(j+s0)%7],(G_,G_,Y_,G_,G_,Y_,G_)[(j+s0)%7],size=.32)
    return X
def cap(h,txt='60:00',c=R_): return Timer(h,txt,c,2.45,.40)
def turnt(X):
    """the digits always look at the camera"""
    for p in X: p.tm.e.rotation_euler[2]=-p.r.rotation_euler[2]
def dog(loc=(0,0,0),rz=0):
    e=emp(loc,None,(0,0,rz));m=mat('dg1',(.80,.48,.20),.8);w=mat('dg2',(.96,.92,.85),.8);k=mat('ktx',INK);b=emp((0,0,0),e);box((0,0,.42),(.34,.66,.32),m,b,.07);h=emp((0,-.36,.66),b);box((0,-.06,.06),(.36,.34,.34),m,h,.08);box((0,-.26,-.02),(.20,.16,.15),w,h,.05);sph((0,-.35,.02),.035,k,h,seg=12);[sph((.09*d,-.235,.12),(.026,.012,.036),k,h,seg=12) for d in(-1,1)];[box((.19*d,-.02,.10),(.05,.14,.24),mat('dg3',(.45,.24,.10),.8),h,.02,(0,.2*d,0)) for d in(-1,1)]
    L=[]
    for x,y in((-.11,-.24),(.11,-.24),(-.11,.24),(.11,.24)): l=emp((x,y,.30),b);box((0,0,-.15),(.11,.12,.30),m,l,.02);L.append(l)
    t=emp((0,.33,.52),b);box((0,.10,.10),(.07,.24,.07),m,t,.03,(.7,0,0));return e,b,L,h,t
# ------------------------------------------------------------------
def open_():
    s=Street('day',cars=True);X=folkt(((0,-1.6,-14,0),(1,1.5,-12,0),(4,-.4,-9,0),(6,1.2,-5,0),(3,-1.7,-4,0),(7,.4,1,0),(5,-1.2,4,0),(2,1.6,6,0)));c=S_(((1.6,-33,12),(0,14,5)),((-.3,-21,2.6),(0,4,4.0)),24);[setattr(o,'hide_render',True) for o,_,_ in s.cars]
    def u(k,t,T): [p.walk(T+i*.2,1.5,.5) for i,p in enumerate(X)];[setattr(p.r.location,'y',p.x0.y-1.0*t) for p in X];c(ease(k),T)
    return u
def heads():
    s=Street('day',cars=False);X=folkt(((0,-1.5,-1,0),(3,.1,.6,0),(6,1.6,-.4,0),(5,-2.6,3.,0),(7,1.1,3.6,0),(4,-.9,4.6,0)));c=S_(((.5,-7.2,1.2),(0,0,2.3)),((-.2,-6.2,1.3),(0,0,2.3)),25)
    def u(k,t,T): s(T);[(p.walk(T+i*.2,1.6,.5),p.face('happy',0,p.idle(T))) for i,p in enumerate(X)];[setattr(p.r.location,'y',p.x0.y-.9*t) for p in X];c(k,T)
    return u
def nobody():
    s=Street('day',cars=False);X=folkt(((1,-.95,0,.35),(7,.95,0,-.35)));c=S_(((.1,-4.9,1.3),(0,0,2.0)),((0,-4.1,1.4),(0,0,2.05)),27)
    def u(k,t,T): s(T);turnt(X);[(p.pose((.8*ease(k*2),.5*ease(k*2)),(.8*ease(k*2),.5*ease(k*2)),head=(-.30,0,0)),p.face('neutral',0),p.look(0,1)) for p in X];c(k,T)
    return u
def zero0():
    s=Street('dusk',cars=False);p=one_(2,(0,0,0));t_=Timer(p,'00:03',R_,2.5,.44);c=S_(((.2,-3.4,1.9),(0,0,2.2)),((.05,-2.5,2.2),(0,0,2.38)),28)
    def u(k,t,T): t_.set(fmt(3.99-t*3.));p.pose((.2,.2),(.2,.2),head=(-.25,0,0));p.face('shock',0);p.look(0,1);c(k,T)
    return u
def _one(mk,txt,col=G_,act=None,cars=False,mood='day'):
    s=Street(mood,cars=cars,people=4);p=mk((0,0,0));t_=Timer(p,txt,col,2.52,.36);c=S_(((.5,-5.4,1.1),(0,0,1.95)),((.15,-4.4,1.2),(0,0,1.95)),27)
    def u(k,t,T): s(T);p.pose((.2,.15),(.3,2.2+.3*sin(T*10)));p.face('happy',0,p.idle(T));t_.e.location.z=2.50+.03*sin(T*4);act and act(p,k,t,T);c(k,T)
    return u
def gp90(): return _one(gramps,'90 YEARS')
def mom60(): return _one(mama,'60 YEARS')
def greg200(): return _one(gregg,'200 YEARS',(.15,.75,1.))
def broccoli():
    s=Street('day',cars=False,people=4);p=gregg((0,0,0));t_=Timer(p,'200 YEARS',(.15,.75,1.),2.52,.36);br=emp((0,-.05,-.62),p.arm[1]);cyl((0,-.18,0),.05,.30,mat('brs',(.55,.80,.35),.8),br,(pi/2,0,0),12);[sph((.10*cos(i*2.1)*(i>0),-.38-.05*(i==0),.10*sin(i*2.1)*(i>0)),.11,mat('brg',(.12,.45,.12),.95),br,seg=10) for i in range(6)];c=S_(((.4,-3.9,1.3),(0,0,1.75)),((.1,-3.0,1.4),(0,0,1.72)),27)
    def u(k,t,T): s(T);p.pose((.3,.2),(1.9+.1*sin(T*9),.0));say(p,'R',T,'joy','open');c(k,T)
    return u
def bed(x,y,c=(.16,.40,.78),rz=0):
    e=emp((x,y,Z),None,(0,0,rz));w=mat('sbd2',(.55,.29,.13),.6);box((0,0,.38),(1.05,2.0,.14),w,e,.03);[box((.47*a,.95*b,.17),(.12,.12,.34),w,e,.02) for a in(-1,1) for b in(-1,1)];box((0,1.0,.72),(1.12,.10,.78),w,e,.04);box((0,-1.0,.51),(1.12,.10,.36),w,e,.04);box((0,0,.46),(.98,1.9,.22),mat('mtr',(.95,.94,.90),.9),e,.06);box((0,.66,.62),(.70,.40,.16),mat('plw',(.98,.97,.94),.9),e,.07);b=box((0,-.32,.60),(1.04,1.28,.14),mat('blk%.2f'%c[0],c,.9),e,.05);return e
def wake():
    H=Home('day');bed(.2,.6);h=hero((.2,.75,Z));t_=cap(h);c=S_(((-.9,-3.7,1.9),(.2,.7,1.35)),((-.2,-3.0,1.8),(.2,.7,1.45)),27)
    def u(k,t,T): q=ease((t-.25)/.35);h.r.location.z=Z+.55;h.sit((.3,.2+.9*q),(.3,.2+.9*q),(-.1+.1*q,0,0));h.face('neutral' if q<.5 else 'shock',0,.15 if t<.3 else 1);h.look(0,1);t_.e.location.z=1.95;t_.e.scale=(back(t/.3),)*3;t_.set(fmt(3600.9-t));c(k,T)
    return u
def onehour():
    H=Home('day');h=hero((0,.3,Z));t_=cap(h);c=S_(((0,-2.4,1.7),(0,.3,1.95)),((0,-1.5,2.0),(0,.3,2.2)),27)
    def u(k,t,T): h.pose((.2,.2),(.2,.2),head=(-.35,0,0));h.face('shock',0);h.look(0,1);t_.e.location.z=2.15+.02*sin(T*20);t_.set(fmt(3599-t));c(k,T)
    return u
def scream():
    H=Home('day');h=hero((0,-.6,Z));t_=cap(h);c=S_(((0,-3.3,1.2),(0,-.5,1.55)),((0,-2.3,1.3),(0,-.5,1.62)),24)
    def u(k,t,T): h.pose((0,0),(0,0));h.arm[0].rotation_euler=(-2.5,0,.75);h.arm[1].rotation_euler=(-2.5,0,-.75);h.h.rotation_euler=(-.05,.05*sin(T*50),0);say(h,'K',T,'shock');t_.e.location.z=2.25;t_.set(fmt(3598-t));c(k,T);shk(.5*tk('K',T)*sin(T*55))
    return u
def doctor():
    s=porch(mood='day');d=emp((-.46,1.86,.1));box((.44,0,1.0),(.88,.08,1.98),mat('dr3',(.40,.20,.09),.6),d,.02);p=P2((0,1.42,.12),0,1.03,skin=(.42,.22,.12),top=(.95,.96,.98),coat=(.95,.96,.98),pants=(.25,.45,.60),shoes=(.9,.9,.9),hair=(.02,.015,.012),cut='short',hat='nurse',glasses=True);h=hero((-.75,-.3,.10),pi-.45);t_=cap(h);t_.e.rotation_euler[2]=pi+.45;c=S_(((1.0,-4.3,1.6),(-.1,1.4,1.75)),((.7,-3.8,1.6),(-.05,1.4,1.75)),26)
    def u(k,t,T): q=ease((k-.45)/.13);d.rotation_euler[2]=-1.8*(1-q);p.r.location.y=1.42+1.5*ease((k-.34)/.14);p.face('shock',0);p.look(0,.5);p.pose((1.2,.1),(.3,.2));t_.set(fmt(3300-t));h.pose((.2,.2),(1.2,.2),head=(0,0,.15*sin(T*3)));c(k,T);shk(.8*quake(t,(k and .58*t/max(k,1e-3),)))
    return u
def quake(t,at,a=1.): return a*sum(math.exp(-(t-q)*7)*sin((t-q)*46) for q in at if t>=q)
def friends():
    s=Street('day',cars=False);h=hero((0,-2.2,0),pi);t_=cap(h);t_.e.rotation_euler[2]=pi;X=folkt(((0,-1.2,0,pi),(4,.4,.4,pi),(3,1.7,.0,pi)));c=S_(((.8,-6.4,1.5),(0,2,2.2)),((.6,-6.0,1.5),(0,3,2.3)),26)
    def u(k,t,T): turnt(X);[(setattr(p.r.location,'y',p.x0.y+7*max(0,t-.05*i)),run(p,T+i*.1,3.2,1.),p.arm[0].__setattr__('rotation_euler',(-2.8,.3,0)),p.arm[1].__setattr__('rotation_euler',(-2.8,-.3,0))) for i,p in enumerate(X)];h.pose((1.2,.1),(1.2,.1));t_.set(fmt(3000-t));c(k,T)
    return u
def dogleft():
    s=Street('day',cars=False);h=hero((-1.0,.4,0),-.8);t_=cap(h);t_.e.rotation_euler[2]=.8;e,b,L,hd,tl=dog((.6,-.6,0),-pi/2*-1);sc=emp((0,-.30,.12),hd);box((0,0,-.12),(.10,.34,.24),mat('suit2',(.62,.20,.12),.6),sc,.03);tor((0,0,.02),.05,.012,mat('gold2',(1,.72,.12),.25,1),sc,(0,pi/2,0));c=S_(((.3,-4.6,.8),(0,0,1.35)),((.6,-4.2,.8),(.2,0,1.35)),26)
    def u(k,t,T): e.location.x=-.05+1.5*k;a=.42*sin(T*16);[setattr(l,'rotation_euler',(a*(1 if i in(0,3) else -1),0,0)) for i,l in enumerate(L)];b.location.z=.04*abs(sin(T*16));tl.rotation_euler=(0,0,.5*sin(T*18));h.pose((.2,.2),(1.4,.1));h.face('cry',0);h.look(1.2,-1);t_.set(fmt(2900-t));c(k,T)
    return u
def stop1():
    s=Street('day',cars=False);p=one_(6,(-.35,0,0),-.2);t_=Timer(p,'05:12',Y_,2.45,.40);hm=emp((0,-.1,-.62),p.arm[1]);cyl((0,-.35,0),.035,.8,mat('trunk',(.28,.14,.06),.9),hm,(pi/2,0,0),12);box((0,-.75,0),(.22,.22,.44),mat('lp2',(.03,.05,.07),.4),hm,.03);c=S_(((.6,-5.2,1.2),(0,0,1.9)),((.3,-4.4,1.3),(0,0,1.95)),26);t_.e.rotation_euler[2]=.2
    def u(k,t,T): f=(t*1.9)%1;a=2.0+1.0*(f if f<.7 else (1-f)/.3*.7);p.pose((.3,.2),(a,-.1),head=(-.3,0,0),z=.05*abs(sin(T*9)));p.face('angry',0);p.look(0,1);w=.10*max(0,1-abs(f-.98)/.12)*sin(T*60);t_.e.rotation_euler[1]=w;t_.set(fmt(312-t));c(k,T)
    return u
def stop2():
    s=Street('day',cars=False);p=one_(6,(0,0,0),0);t_=Timer(p,'05:10',R_,2.45,.40);hm=emp((0,-.1,-.62),p.arm[1]);cyl((0,-.35,0),.035,.8,mat('trunk'),hm,(pi/2,0,0),12);bh=[box((.5*i-.5,-.9,.08),(.16,.2,.16),mat('lp2',(.03,.05,.07),.4),None,.03,(.3*i,.4,i)) for i in range(3)];c=S_(((0,-3.9,1.3),(0,0,1.9)),((0,-3.2,1.4),(0,0,1.95)),27)
    def u(k,t,T): p.pose((.3,.2),(.9,.2),head=(0,.1*sin(T*6),0));p.face('neutral',0);t_.set(fmt(310-t));c(k,T)
    return u
def under():
    q=light_('day');gr=mat('gr2day',(.30,.62,.16),.95);d1=mat('drt',(.42,.24,.12),1.);d2=mat('drt2',(.30,.16,.08),1.);box((0,3,2.0),(14,6,.24),gr,None,.04);[box((d*3.9,3,-.9),(5.,6,5.7),d1,None,.05) for d in(-1,1)];box((0,3,-2.6),(3.,6,2.3),d1,None,.05);box((0,3.2,1.4),(3.,4.,1.0),d1,None,.05);box((0,3.0,.1),(3.2,.2,3.2),d2,None,0);r=random.Random(3);[sph((r.uniform(1.6,3.4)*r.choice((-1,1)),.02,r.uniform(-3,1.6)),(r.uniform(.10,.24),.08,r.uniform(.08,.18)),mat('stn',(.58,.52,.46),.95),None,seg=10) for _ in range(16)]
    T_=one(lambda:tree2());[put(T_,x,2.6,2.1,0,.9) for x in(-2.6,2.7)];p=one_(7,(0,1.2,-1.42),0);t_=Timer(p,'03:20',Y_,1.98,.34);cd=emp((-1.0,1.6,-1.42));box((0,0,.3),(.6,.5,.6),mat('sbd2',(.55,.29,.13),.6),cd,.02);cyl((0,0,.72),.05,.24,WHITE_(),cd,v=12);sph((0,0,.90),(.04,.04,.08),mat('phe',(1,.75,.25),.3,emit=8),cd,seg=12);light((-.9,.2,-.4),(0,1.4,-.6),18,.3,(1,.75,.45));tube([(.5,.9,2.1),(.5,.9,3.0),(.15,.9,3.1)],.07,mat('lp2',(.03,.05,.07),.4));c=S_(((.2,-7.0,1.6),(0,1,1.0)),((.05,-4.4,-.2),(0,1,-.25)),27)
    def u(k,t,T): p.sit((2.0,-.2),(2.0,-.2),(.2,0,0));p.face('shock',0);p.r.location.z=-1.42;t_.set(fmt(200-t));c(ease(k*1.2),T)
    return u
def WHITE_(): return mat('ktwb',(.95,.95,.92),.5)
def under2():
    f=under();c=S_(((.05,-2.6,-.1),(0,1.2,-.05)),((0,-1.7,.1),(0,1.2,.15)),27)
    def u(k,t,T): f(1,t+3,T);c(k,T)
    return u
def rocket_(e):
    w=mat('rkw',(.94,.94,.96),.35);r=mat('red',(.9,.05,.04),.5);lathe([(.30,0),(.46,.5),(.50,1.2),(.42,2.0),(.22,2.6),(.02,2.95)],w,e,28);lathe([(.24,2.52),(.13,2.74),(.02,2.97)],r,e,24);sph((0,-.46,1.5),(.20,.08,.20),mat('wnd',(.25,.60,.95),.1),e,seg=20);[box((.52*cos(a),.52*sin(a),.25),(.30,.08,.70),r,e,.03,(0,0,a)) for a in(0,pi/2,pi,-pi/2)]
def rocket():
    s=Street('day',cars=False,park=False);e=emp((0,5,0));rocket_(e);e.scale=(1.6,)*3;f=[sph((0,0,0),1,mat('phe%d'%i,((1,.65,.15),(1,.35,.08))[i%2],.4,emit=5),None,seg=14) for i in range(7)];D_=Dust((0,5,.2),70,(1.2,1.,1.8),(.95,.93,.92),5);c=S_(((.6,-6.5,.8),(0,5,2.8)),((.4,-6.5,.8),(0,5,8.5)),24)
    def u(k,t,T):
        z=.1+7.5*max(0,t-.12)**2*2.2;e.location=(.03*sin(T*60),5,z);D_(T*1.4,2.2);[(setattr(o,'location',(.12*sin(i*3+T*30),5,z-.25-.28*i)),setattr(o,'scale',(.42*(1-i*.11),)*3)) for i,o in enumerate(f)];c(ease(k),T);shk(.25*sin(T*50))
    return u
def moon():
    q=light_('night',cover=.95);g=mat('mng',(.62,.62,.66),.95);sph((0,16,-20),(40,40,20.2),g,seg=64);r=random.Random(5);cr=mat('mnc',(.42,.42,.47),1.);[cyl((x,y,.24-.012*0),R,.03,cr,None,v=26) for x,y,R in((-1.6,3.5,.7),(1.9,5.,1.0),(-.6,8.,1.2),(1.3,1.6,.35))];sph((2.6,60,24),(7,7,7),mat('ert',(.08,.32,.80),.6,emit=.25),None,seg=40);[sph((2.6+dx,54.0+.35*abs(dx),24+dz),(a,1.2,b),mat('erl',(.18,.58,.20),.8,emit=.15),None,seg=20) for dx,dz,a,b in((-2,2.2,2.2,1.6),(1.8,-1,1.7,2.4),(-2.6,-3.4,1.5,1.1))]
    e=emp((-2.3,6,.2));rocket_(e);p=one_(0,(.1,1.0,.22),0);t_=Timer(p,'02:41',Y_,2.60,.38);gl=mat('gls2',(.75,.90,1),.05,alpha=.14);sph((0,0,.30),(.56,.54,.52),gl,p.h,seg=28);tor((0,0,.0),.34,.06,WHITE_(),p.h);light((2,-4,5),(0,1,1),420,2.,(1,.97,.92));c=S_(((-.4,-5.0,1.4),(.2,3,3.0)),((.2,-3.6,1.5),(.2,3,2.8)),26)
    def u(k,t,T): f=(t*.7)%1;p.r.location.z=.22+.9*4*f*(1-f)*.5;p.pose((.4,.9),(.4,.9),.3,-.2,(-.25,0,0));p.face('shock' if k>.5 else 'joy',0,1,'open');p.look(0,1);t_.set(fmt(161-t));c(k,T)
    return u
def tenmin():
    s=Street('dusk',cars=False);h=hero((0,0,0));t_=cap(h);c=S_(((.2,-3.2,1.8),(0,0,2.15)),((.05,-2.6,1.9),(0,0,2.15)),27)
    def u(k,t,T): h.pose((.12,.1),(.12,.1),head=(.12,0,0));h.face('sad',0,h.idle(T));t_.set(fmt(600.9-t));c(k,T)
    return u
def afraid():
    s=Street('dusk',cars=False);h=hero((0,0,0));t_=cap(h);a=[(0,-2.2,1.2),(3,2.2,1.4),(6,-1.6,3.4),(7,1.7,3.8),(5,.1,5.2),(4,-2.6,-1.),(1,2.6,-.6)];X=folkt([(i,x,y,math.atan2(x,-(y))+0*pi) for i,x,y in a]);c=S_(((0,-7.4,4.6),(0,1,1.4)),((0,-6.6,5.2),(0,1,1.1)),26)
    for p in X: p.r.rotation_euler[2]=math.atan2(-p.x0.x,p.x0.y)
    def u(k,t,T):
        turnt(X)
        for i,p in enumerate(X): d=Vector((p.x0.x,p.x0.y,0)).normalized();q=ease(k*1.1)*1.5;p.r.location=p.x0+d*q;p.walk(-T+i*.2,1.6,.35);p.arm[0].rotation_euler=(-1.2,.1,0);p.arm[1].rotation_euler=(-1.2,-.1,0);p.face('shock',0)
        h.pose((.12,.1),(.12,.1),head=(.15,0,.3*sin(T*2)));h.face('sad',0);t_.set(fmt(590-t));c(k,T)
    return u
def bench2(): m=mat('sbd2',(.55,.29,.13),.6);k=mat('lp2',(.03,.05,.07),.4);e=emp((0,.12,0));box((0,0,.48),(2.3,.55,.09),m,e,.02);[box((0,.27,.72+.20*i),(2.3,.07,.15),m,e,.02) for i in(0,1)];[box((.95*d,0,.24),(.10,.5,.46),k,e,.02) for d in(-1,1)];return e
def alone():
    s=Street('dusk',cars=False);bench2();h=hero((-.5,.05,0));t_=cap(h);c=S_(((0,-5.6,1.4),(0,1,2.0)),((0,-5.2,1.4),(0,1,2.0)),26)
    def u(k,t,T): h.sit((.9,.0),(.9,.0),(.35,0,0));h.r.location.z=.36;h.face('sad',0,1);t_.e.location.z=2.45;t_.set(fmt(300-t));c(k,T)
    return u
def except_():
    s=Street('dusk',cars=False);bench2();h=hero((-.5,.05,0));t_=cap(h);g=gramps((2.2,5,0));gt=Timer(g,'90 YEARS',G_,2.55,.30);X=folkt(((0,-2.4,6,0),(6,-1.4,7.5,0),(3,.2,8,0)));c=S_(((-.9,-4.6,1.4),(.4,2,1.9)),((-.6,-4.2,1.4),(.3,2,1.85)),26)
    def u(k,t,T): g.r.location=(lerp(2.0,1.2,k),lerp(4.6,1.0,k),0);g.walk(T,1.5,.45);g.face('happy',0,g.idle(T));h.sit((.9,.0),(.9,.0),(.1,0,.6*ease(k*2)));h.r.location.z=.36;h.face('sad',0,1);h.look(1.4);t_.e.location.z=2.45;t_.set(fmt(240-t));c(k,T)
    return u
def cone(p,i,c): e=emp((0,-.05,-.62),p.arm[i]);cyl((0,-.18,0),.012,.24,mat('cone',(.80,.50,.20),.8),e,(pi/2,0,0),14,.075);sph((0,-.34,0),.11,mat('ice%.2f'%c[1],c,.5),e,seg=18)
def _bench(a,b,act,l=27,txt=180):
    s=Street('dusk',cars=False);bench2();h=hero((-.52,.05,0));g=gramps((.55,.05,0));t_=cap(h);gt=Timer(g,'90 Y',G_,2.02,.20);c=S_(a,b,l)
    def u(k,t,T): h.sit((.9,.0),(.9,.0));g.sit((.9,.0),(.9,.0));h.r.location.z=g.r.location.z=.36;h.face('sad',0,h.idle(T));g.face('happy',0,g.idle(T));t_.e.location.z=2.45;t_.set(fmt(txt-t));act(h,g,k,t,T,t_);c(k,T)
    u.o=(h,g,t_);return u
def moveover():
    def act(h,g,k,t,T,t_): h.h.rotation_euler=(0,0,.6);h.look(1.2);say(g,'G',T,'happy');g.h.rotation_euler=(0,0,-.5);g.r.location.z=.36+.7*(1-ease(t/.3));g.arm[0].rotation_euler=(-1.5,0,.2)
    return _bench(((.4,-4.6,1.5),(0,0,1.6)),((.2,-4.0,1.5),(0,0,1.6)),act)
def icecream():
    s=Street('dusk',cars=False);bench2();h=hero((-.52,.05,0));g=gramps((.55,.05,0));t_=cap(h);Timer(g,'90 Y',G_,2.02,.20);cone(g,0,(1,.55,.70));cone(g,1,(.55,.90,.75));c=S_(((.0,-3.6,1.5),(0,0,1.55)),((.0,-3.0,1.5),(0,0,1.55)),27)
    def u(k,t,T): h.sit((.9,.0),(1.2,.0),(0,0,.5));g.sit((1.5,-.15),(1.6,.0),(0,0,-.45));h.r.location.z=g.r.location.z=.36;h.face('happy',0,1);h.look(1.2,-.5);say(g,'G',T,'joy','open');t_.e.location.z=2.45;t_.set(fmt(120-t));c(k,T)
    return u
def tookhand():
    def act(h,g,k,t,T,t_): q=ease(k*2);h.arm[1].rotation_euler=(-.75,0,-.18*q);g.arm[0].rotation_euler=(-.75,0,.18*q);h.h.rotation_euler=(.1,.12*q,0);g.h.rotation_euler=(.1,-.14*q,0);h.face('happy',0,1);t_.set(fmt(9.9-t))
    return _bench(((0,-3.2,1.1),(0,0,1.0)),((0,-3.9,1.4),(0,0,1.45)),act)
def _w(l,w):
    import json
    try: J=json.load(open(D+'/out/timer/time.json'))['lines'][l]['w'];return J[w][1]
    except Exception: return 0.
def three_():
    a=[_w(13,i)-_w(13,4)+.06 for i in(4,5,6)]
    def act(h,g,k,t,T,t_): n=3-sum(t>=x for x in a[1:]);t_.set('00:0%d'%n);h.face('cry',0,1,'shut' if k>.5 else 'open');h.h.rotation_euler=(0,.2,0);g.h.rotation_euler=(0,-.2,0);f=max(0,1-min(abs(t-x) for x in a)/.18);t_.e.scale=(1+.35*f,)*3
    return _bench(((-.3,-3.8,1.8),(-.25,0,1.9)),((-.5,-2.5,2.0),(-.5,0,2.1)),act)
def zero():
    def act(h,g,k,t,T,t_): t_.set('00:00');h.face('shock',0,1,'shut');t_.e.scale=(1.2+.1*k,)*3;h.h.rotation_euler=(.05,0,0)
    f=_bench(((-.45,-3.0,2.0),(-.5,0,2.1)),((-.5,-2.4,2.1),(-.5,0,2.2)),act)
    b=[n for n in lib.S.world.node_tree.nodes if n.type=='BACKGROUND']
    def u(k,t,T): f(k,t,T);v=1+5*max(0,1-t/.35);[setattr(n.inputs[1],'default_value',v*(1 if i==0 else .8)) for i,n in enumerate(b)]
    return u
def nothing():
    def act(h,g,k,t,T,t_): t_.set('00:00');h.face('neutral',0,1);h.pose((.9,.1),(.9,.1),1.5,1.5,(0,0,.4*sin(T*2.4)),z=-h.lh+.14);h.look(sin(T*3));g.pose((.9,0),(.9,0),1.5,1.5,z=-g.lh+.14);g.face('happy',0,1);g.t.scale=(1,1,1)
    return _bench(((.1,-4.2,1.5),(0,0,1.6)),((-.1,-3.4,1.5),(-.2,0,1.6)),act)
def noanswer():
    def act(h,g,k,t,T,t_): t_.set('00:00');h.h.rotation_euler=(0,0,.9);h.arm[1].rotation_euler=(-1.45,0,.45+.15*sin(T*14));h.face('shock',0);h.look(1.4);g.t.rotation_euler=(0,.02*sin(T*14),0);g.face('happy',0,1);g.h.rotation_euler=(0,0,-.5)
    return _bench(((.6,-3.2,1.5),(.1,0,1.55)),((.7,-2.5,1.5),(.25,0,1.6)),act)
def bird(x,y,z,rz=0,a=.6): e=emp((x,y,z),None,(0,0,rz));w=WHITE_();sph((0,0,0),(.12,.28,.11),w,e,seg=16);sph((0,-.28,.07),.09,w,e,seg=14);cyl((0,-.40,.06),.03,.12,mat('bk',(1,.60,.08),.5),e,(pi/2,0,0),8,.004);[box((.30*d,0,.08),(.55,.24,.03),w,e,.01,(0,-a*d,0)) for d in(-1,1)];return e
def birds():
    s=Street('dusk',cars=False);[bird(x,y,z,r,a) for x,y,z,r,a in((.2,-2.5,3.1,.6,.7),(-1.1,-.5,3.9,.7,-.4),(1.3,0,4.4,.5,.5),(-.2,2.5,5.4,.8,-.5),(1.6,-1.8,2.7,.6,-.6))];h=hero((-.3,-1.0,0),pi);c=S_(((.6,-5.8,1.1),(0,0,3.2)),((-.2,-5.4,1.2),(.1,0,3.3)),25)
    def u(k,t,T): h.pose((.2,.2),(.2,.2),head=(-.35,0,.2*sin(T*2)));c(k,T)
    return u
def frozen(L=None):
    s=Street('dusk',cars=False);X=folkt(((0,-1.6,1,.4),(3,1.7,2,-.5),(6,-2.2,4.,.2),(7,1.0,5.,.1),(4,-.3,7,0),(1,2.3,-1.,-.8)));[p.tm.set('00:00') for p in X];[(p.pose((.9*sin(i+1),.3),(-.9*sin(i+1),.5),.5*(-1)**i,-.5*(-1)**i),p.face('joy',0,1,'open')) for i,p in enumerate(X)];turnt(X);b=bball_(X);put(s.CM[1],-1.9,-2.6,.0,.1);h=hero((.2,-2.2,0),pi);c=S_(((.6,-8.0,1.3),(0,2,2.4)),((-.2,-6.6,1.5),(0,2,2.5)),25)
    def u(k,t,T): h.pose((.3,.4),(.3,.4),head=(0,0,.8*sin(t*2.6)));c(k,T)
    return u
def bball_(X): return sph((.6,-.2,2.6),.28,mat('bb1',(.95,.10,.12),.35),None,seg=24)
def lookup():
    s=Street('dusk',cars=False);h=hero((0,0,0));t_=cap(h,'00:00');c=S_(((.2,-3.4,1.0),(0,0,1.7)),((.05,-2.6,.9),(0,0,1.75)),27)
    def u(k,t,T): h.pose((.2,.25),(.2,.25),head=(-.45*ease(k*2),0,0));h.face('shock',0);h.look(0,1);c(k,T)
    return u
def skyw():
    """huge glowing words in the sky, each with a dark shadow behind it"""
    w=mat('skw',(1,1,1),.4,emit=1.3);r=mat('skr',(1.,.06,.05),.4,emit=1.15);y_=mat('sky_',(1.,.80,.08),.4,emit=1.2);k=mat('skk',(.05,.02,.09),.9);e=emp((0,70,8));O=[]
    for t,x,z,q,m in(('GAME OVER',0,43,10.2,r),('CONTINUE?',0,32.5,7.6,w),('YES',-10,22,7.,w),('NO',11.5,22,7.,w),('>',-20.5,22.3,7.,y_)): a=word(t,(x,0,z),q,m,e,ext=.5);b=word(t,(.07*q,1.2,-.07*q),q,k,a,(0,0,0),.4);b.location=(.06*q,-.05*q,-1.4);O.append(a)
    return O
def _sky(a,b,f,l=25):
    s=Street('dusk',cars=False,bunt=False,tw=False) if 0 else Street('dusk',cars=False,bunt=False);W_=skyw();h=hero((0,-3,0),pi);c=S_(a,b,l)
    def u(k,t,T): h.pose((.2,.3),(.2,.3),head=(-.45,0,0));f(W_,k,t,T);W_[4].hide_render=W_[4].hide_render or (T*2.4)%1>.6;[setattr(q,'hide_render',o.hide_render) for o in W_ for q in o.children];c(k,T)
    return u
def _on(W_,v): [setattr(o,'hide_render',not x) for o,x in zip(W_,v)]
def words_(): return _sky(((.4,-8.5,1.1),(0,20,7)),((.2,-8.0,1.0),(0,20,11.5)),lambda W_,k,t,T:_on(W_,(k>.35 and int(t*20)%4!=1 or k>.7,0,0,0,0)))
def gameover(): return _sky(((.2,-8.0,1.0),(0,20,11.5)),((.1,-7.4,1.0),(0,20,12.0)),lambda W_,k,t,T:_on(W_,(1,0,0,0,0)))
def continue_():
    a=[_w(18,i)-_w(18,2)+.06 for i in(3,5)]
    def f(W_,k,t,T): _on(W_,(1,1,t>a[0],t>a[1],t>a[1]));W_[4].location.x=-20.5 if int(T*1.1)%2==0 else 3.
    return _sky(((.1,-7.4,1.0),(0,20,12.0)),((0,-6.4,1.0),(0,20,12.4)),f)
def never():
    s=Street('dusk',cars=False);h=hero((0,0,0));t_=cap(h,'00:00');c=S_(((.4,-3.4,3.6),(0,0,1.7)),((.1,-2.6,3.0),(0,0,1.8)),27)
    def u(k,t,T): h.pose((.15,.12),(1.9*ease(k*1.6),-.1),head=(-.2,0,0));h.face('neutral',0);h.look(0,1);c(k,T)
    return u
def howlong():
    s=Street('dusk',cars=False);X=folkt(((0,-1.7,4,.4),(3,1.7,5,-.5),(6,-1.0,8.,.2)));[p.tm.set('00:00') for p in X];h=hero((0,3,0));c=S_(((0,-4.6,1.5),(0,2,1.9)),((0,-4.2,1.5),(0,2,1.8)),26)
    def u(k,t,T): h.r.location.y=3-4.5*k;h.walk(T,1.5,.45);h.face('neutral',0,h.idle(T));c(k,T)
    return u
def watching():
    s=Street('dusk',cars=False);h=hero((0,0,0));c=S_(((0,-3.6,1.5),(0,0,1.62)),((0,-2.5,1.6),(0,0,1.66)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12));h.r.location.y=.3-.5*k;h.arm[1].rotation_euler=(-1.5*ease((k-.3)/.3),0,-.42);h.face('neutral',0,1);c(k,T)
    return u
def yours():
    s=Street('dusk',cars=False);h=hero((0,0,0));e=emp((0,-1.75,2.05));t_=Timer(e,'00:05',R_,0,.26);c=S_(((0,-3.6,1.65),(0,0,1.72)),((0,-3.2,1.68),(0,0,1.75)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(-.1,0,0));h.face('sad',0,1);h.look(0,1);t_.e.scale=(back(t/.25),)*3;t_.set(fmt(5.9-t));c(k,T)
    return u
def please():
    s=Street('dusk',cars=False);h=hero((0,0,0));e=emp((0,-1.75,2.05));t_=Timer(e,'00:03',R_,0,.26);c=S_(((0,-3.2,1.68),(0,0,1.75)),((0,-2.75,1.72),(0,0,1.78)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(.03,0,0));q=ease(t/.4);h.arm[0].rotation_euler=(-1.35*q,0,.30);h.arm[1].rotation_euler=(-1.35*q,0,-.30);say(h,'K',T,'cry','open');h.tear(T,.9);t_.set(fmt(max(0,3.6-t*3.4/max(.5,t/max(k,.01)))));c(k,T)
    return u
def nearme(): return afraid()
