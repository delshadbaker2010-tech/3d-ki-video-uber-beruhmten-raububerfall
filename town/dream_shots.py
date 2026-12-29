"""shots of "dream" """
import math
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from truth_shots import board,nightroom
from thought_shots import tb
from secret_shots import cake
from six_shots import h67
from future_shots import Run
from window_shots import mkhat
KEEP=('school', 'wants', 'day3')
STILL=('gregsleep', 'lamp_', 'shark1', 'hi')
SH=[(0,0,'open_'),(1,0,'bobd'),(1,4,'donuts'),(2,0,'homework'),(3,0,'m_skibjail'),(4,0,'banana1'),(5,0,'notbad'),(6,0,'problem'),(7,0,'shark1'),(8,0,'chase1'),(9,0,'nosleep'),(10,0,'day1'),(11,0,'day2'),(12,0,'day3'),(13,0,'lamp_'),(14,0,'wants'),(15,0,'neverask'),(16,0,'sleep1'),(16,5,'there'),(17,0,'iran'),(17,3,'stopped'),(18,0,'askhim'),(19,0,'losthat'),(20,0,'three'),(21,0,'knock'),(22,0,'hi'),(23,0,'friend'),(23,6,'school'),(24,0,'gregsleep'),(24,5,'more'),(25,0,'hicap'),(26,0,'ohno')]
def shark(loc=(0,0,0),rz=0,k=1.):
    """friendly-ugly shark on two legs"""
    r=emp(loc,None,(0,0,rz));r.scale=(k,)*3;b=emp((0,0,.42),r);m=mat('shk',(.20,.36,.55),.5);w=mat('shw',(.90,.92,.94),.6);lm=mat('shl',(.92,.62,.15),.6);L=[];A=[]
    for d in(-1,1): l=emp((.17*d,0,.0),b);box((0,0,-.18),(.13,.13,.36),lm,l,.03);box((0,-.08,-.38),(.24,.34,.08),mat('shs',(.90,.16,.12),.4),l,.03);L.append(l)
    box((0,0,.55),(.80,.62,1.20),m,b,.20);box((0,-.10,.36),(.62,.50,.78),w,b,.16);h=emp((0,-.05,1.05),b);box((0,-.06,.18),(.78,.78,.50),m,h,.17);box((0,-.13,-.03),(.66,.68,.24),w,h,.10);jaw=emp((0,.10,-.14),h);box((0,-.26,-.03),(.56,.52,.12),w,jaw,.05);mo=box((0,-.47,.0),(.50,.05,.16),mat('mthd',(.30,.03,.05),.6),h,.02)
    [cyl((-.21+.07*i,-.505,.075),.034,.09,mat('ktw',WHITE,.5),h,(pi,0,0),v=4,r2=.004) for i in range(7)];[cyl((-.18+.09*i,-.50,.05),.03,.07,mat('ktw',WHITE,.5),jaw,(0,0,0),v=4,r2=.004) for i in range(5)]
    for d in(-1,1): sph((.21*d,-.42,.30),(.075,.045,.10),mat('ktx',INK),h,seg=18);sph((.235*d,-.460,.335),(.025,.012,.032),mat('ktwe',(.95,.95,.95),.4,emit=.4),h,seg=10);sph((.31*d,-.42,.14),(.06,.03,.035),mat('shc',(.95,.45,.50),.7),h,seg=14);a=emp((.42*d,0,.72),b);box((0,0,-.20),(.12,.30,.48),m,a,.05);A.append(a)
    fn=cyl((0,.22,1.66),.34,.50,m,b,(-.35,0,0),v=4,r2=.03);fn.scale=(.35,1,1);tl=emp((0,.32,.20),b);box((0,.22,.05),(.12,.55,.22),m,tl,.05);box((0,.48,.22),(.09,.22,.46),m,tl,.04,(-.4,0,0))
    class Q: pass
    q=Q();q.r=r;q.b=b;q.h=h;q.j=jaw;q.A=A;q.L=L;q.t=tl;q.mo=mo;return q
def shk(q,T,talk=0,run=0,la=0,ra=0,lz=0,rz_=0):
    s=sin(T*2*pi*2.3);q.j.rotation_euler=(.55*talk+.12*run,0,0);q.h.rotation_euler=(-.10*talk,.03*sin(T*3),.05*sin(T*2));q.t.rotation_euler=(0,0,.4*sin(T*5));q.b.rotation_euler=(.18*run,.05*s*run,0);q.b.location.z=.42+.10*abs(cos(T*2*pi*2.3))*run+.015*sin(T*3)
    q.L[0].rotation_euler=(-1.*s*run,0,0);q.L[1].rotation_euler=(1.*s*run,0,0);q.A[0].rotation_euler=(-la-(1.4+.3*s)*run,lz+.15,0);q.A[1].rotation_euler=(-ra-(1.4-.3*s)*run,-rz_-.15,0)
def hatin(q,i=1): h=mkhat(1.);h.parent=q.A[i];h.location=(0,-.12,-.52);h.rotation_euler=(pi/2,0,0);h.scale=(.75,)*3;return h
def donut(p=None,loc=(0,0,0),k=1.,c=0): e=emp(loc,p);e.scale=(k,)*3;tor((0,0,0),.17,.09,mat('dnt',(.80,.50,.22),.8),e,(pi/2,0,0));tor((0,-.03,0),.17,.082,mat('dni%d'%c,((.98,.45,.65),(.35,.16,.08),(.95,.90,.80))[c],.4),e,(pi/2,0,0));return e
def bedman(p,k,T,sq=True): p.pose((.1,.1),(.1,.1),head=(0,0,0))
def inbed(p,x=0): p.r.location=(x,.75,.42)
def open_():
    square();h=captain();X=crowd_();c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34);Dn=[donut(None,(0,0,0),1.,i%3) for i in range(8)]
    def u(k,t,T): a=back(t/.35);cheer(X,T,'happy',.3);[(setattr(e,'location',(-2.1+4.2*((i*.37)%1),1.8+(i%3),4.6-(T*1.2+i*.61)%4.6)),setattr(e,'rotation_euler',(.3*sin(T*3+i),.5*sin(T*2+i),0))) for i,e in enumerate(Dn)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def bobd():
    nightroom();b=folk(0,(0,.35,.46));B=tb(.45,2.35,.75);[donut(B,(-.25+.25*i,-.35,.02),.75,i) for i in range(3)];c=S_(((0,-3.6,1.6),(.1,0,1.55)),((0,-3.2,1.6),(.1,0,1.6)),39)
    def u(k,t,T): b.sit((.2,.05),(.2,.05),head=(.05,.12,0));b.face('happy',0,1,'shut');B.scale=(.75*back(k*4),)*3;c(k,T)
    return u
def donuts():
    square();b=folk(0,(0,-.1,0));Dn=[donut(None,(0,0,0),1.15,i%3) for i in range(20)];on=[donut(b.arm[0],(0,-.05,-.40),1.1,0),donut(b.arm[1],(0,-.05,-.40),1.1,1)];gr=[donut(None,(x,y,.08),1.1,i%3) for i,(x,y) in enumerate(((-.9,.2),(.8,-.2),(-.6,-.6),(1.2,.7),(-1.4,.9),(.4,-.8)))];[setattr(g,'rotation_euler',(-pi/2,0,0)) for g in gr];c=S_(((0,-4.0,1.3),(0,0,1.3)),((0,-3.6,1.3),(0,0,1.32)),38)
    def u(k,t,T): b.pose((.4,2.1),(.4,2.1),z=.06*bounce(T,2.4));b.face('joy',.5*bounce(T,4),eyes='open');[(setattr(e,'location',((-1.9+3.8*((i*.37)%1)),(-.5 if abs(-1.9+3.8*((i*.37)%1))>.75 else .7)+.8*(i%4),4.4-(T*2.2+i*.61)%4.4)),setattr(e,'rotation_euler',(.5*sin(T*3+i),T+i,0))) for i,e in enumerate(Dn)];c(k,T)
    return u
def homework():
    b=board('HOMEWORK');b.scale=(.62,)*3;p=folk(1,(0,.0,0),0,glasses=True);r=random.Random(2);m=mat('envw',(.80,.68,.46),.9);m2=mat('pap2',(.90,.88,.82),.9);S1=[box((r.uniform(-1.5,1.5),r.uniform(-.9,.7),.03+.0*i),(.42,.30,.02),(m,m2)[i%2],None,0,(r.uniform(-.2,.2),r.uniform(-.2,.2),r.uniform(0,3))) for i in range(46)];z=[r.uniform(0,3) for _ in S1];c=S_(((0,-3.9,1.4),(0,0,1.35)),((0,-3.4,1.4),(0,0,1.38)),38)
    def u(k,t,T):
        for i,o in enumerate(S1): o.location.z=max(.04+.80*ease(k*1.4)*(i%5)/5*(abs(o.location.x)<1.3),3.6+z[i]-T*0-t*3.2-0.)
        p.pose((1.4,.2+.3*sin(T*9)),(1.4,.2-.3*sin(T*9)),head=(0,.08*sin(T*9),0));p.face('shock',.5);c(k,T)
    return u
def ban(loc=(0,0,0),rz=0):
    g=greg(loc,rz,top=(.98,.80,.10),cut='none');y=mat('ban',(.98,.80,.10),.6);bn=mat('ban2',(.35,.22,.06),.8);e=g.h;box((0,.17,.34),(.74,.40,.78),y,e,.12);box((0,.12,.80),(.44,.36,.34),y,e,.10,(-.15,0,0));box((0,.10,1.04),(.16,.16,.24),bn,e,.03,(-.2,0,0));[box((.37*d,-.02,.28),(.10,.36,.56),y,e,.04) for d in(-1,1)];box((0,-.03,-.04),(.70,.44,.52),y,g.t,.10,(0,0,0));g.t.children[-1].location.z=.24
    [box((.52*d,.05,.10),(.34,.07,.20),y,g.t,.03,(0,.7*d,0)) for d in(-1,1)];return g
def banana1():
    square();g=ban();c=S_(((.1,-3.9,1.3),(0,0,1.25)),((0,-3.4,1.3),(0,0,1.28)),38)
    def u(k,t,T): g.pose((.3,.5),(.3,.5),head=(0,.05*sin(T*3),0));g.r.rotation_euler=(0,0,3.6*(1-ease(k*2.2)));g.face('neutral',0,g.idle(T));c(k,T)
    return u
def notbad():
    square();g=ban();c=S_(((0,-3.1,1.3),(0,0,1.3)),((0,-2.7,1.3),(0,0,1.32)),38)
    def u(k,t,T): g.pose((.3,.6),(.3,.6),head=(0,.10*sin(T*5),0));say(g,'R',T,'happy');g.look(.4*sin(T*2));c(k,T)
    return u
def problem():
    nightroom();h=captain((0,.35,.46),0,hat=False);c=S_(((0,-3.5,1.5),(0,0,1.45)),((0,-3.0,1.5),(0,0,1.47)),39)
    def u(k,t,T): h.sit((1.5,-.35),(1.5,-.35),head=(.04,.02*sin(T*20),0));say(h,'K',T,'sad');h.look(.5*sin(T*3));c(k,T)
    return u
def deep(): 
    tone((.05,.10,.28),.8,(.16,.10,.36));sun((.7,.3,-.4),1.6,(.6,.72,1));light((0,-4.4,2.6),(0,0,1.),120,2.5,(.95,.90,.95));box((0,20,-.05),(120,80,.1),mat('dsea',(.12,.16,.36),.6),None,0);r=random.Random(7);O=[sph((r.uniform(-4,4),r.uniform(3,12),r.uniform(.3,6)),r.uniform(.05,.18),mat('bubb',(.45,.65,1),.2,emit=.5),None,seg=12) for _ in range(34)];Z=[o.location.z for o in O]
    return lambda T:[setattr(o.location,'z',(z+T*.5)%6.5) for o,z in zip(O,Z)]
def shark1():
    f=deep();q=shark((0,.3,0));c=S_(((.3,-3.0,.35),(0,0,.5)),((0,-4.6,1.3),(0,0,1.25)),38)
    def u(k,t,T): f(T);shk(q,T,.5*bounce(T,2)*(k>.4),0,.3,.3,.5,.5);q.L[1].rotation_euler=(-.7*max(0,sin(T*7))*(k>.65),0,0);c(k,T)
    return u
def chase(hatv=False,cam=None,face='shock'):
    f=deep();h=captain((-.42,-.3,0),0,hat=False);q=shark((.62,1.7,0),-.1,1.1);hh=hatin(q) if hatv else None;G=[box((x,y*1.4,.012),(.16,.6,.02),mat('dash',(.30,.36,.62),.8),None,.01) for x in(-1.1,1.1) for y in range(-2,8)];Y=[g.location.y for g in G];c=S_(*(cam or (((.3,-4.2,1.1),(0,0,1.15)),((0,-3.7,1.1),(0,0,1.2)))),37)
    def u(k,t,T): f(T);s=sin(T*2*pi*2.3);[setattr(g.location,'y',(y+3+T*6)%14-3) for g,y in zip(G,Y)];h.pose((1.3*s,.15),(-1.3*s,.15),-1.0*s,1.0*s,head=(-.05,.05*s,0),lean=(.28,.05*s,0),z=.10*abs(cos(T*2*pi*2.3)));say(h,'K',T,face);shk(q,T+.1,0,1);q.r.location.y=1.7-.45*k;c(k,T)
    return u
def chase1():
    u0=chase();W=[word('HUSS!',(x_,.2,z),.25,mat('hs%d'%i,(1,.80,.15),.5,emit=.9)) for i,(x_,z) in enumerate(((-.50,2.35),(.0,2.62),(.50,2.32)))]
    def u(k,t,T): u0(k,t,T);[setattr(w,'scale',(max(.001,back((k-.42-.15*i)*7)),)*3) for i,w in enumerate(W)]
    return u
def nosleep():
    nightroom();h=captain((0,.35,.46),0);c=S_(((0,-3.5,1.5),(0,0,1.45)),((0,-3.1,1.5),(0,0,1.47)),39)
    def u(k,t,T): h.sit((.9,-.55),(.9,-.55),head=(-.03,.0,0));say(h,'K',T,'angry');c(k,T)
    return u
def day(n,mood,bag=0,hat=1):
    room((.45,.46,.66),(.24,.17,.15),low=(.30,.32,.50),win='day' if n<3 else 'dusk',key=.95-.1*n);w=word('DAY %d'%n,(0,1.2,2.55),.42,mat('dayw',(1,.78,.15),.5,emit=.8),ext=.04);h=captain((0,-.1,0));[box((.135*d,-.275,.185),(.12,.015,.030+.010*bag),mat('bagm',(.45,.25,.45),.8),h.h,.008) for d in(-1,1) if bag];return h
def day1():
    h=day(1,'joy');c=S_(((0,-3.5,1.4),(0,0,1.45)),((0,-3.3,1.4),(0,0,1.45)),38)
    def u(k,t,T): h.pose((.3,1.5+.4*sin(T*10)),(.3,1.5-.4*sin(T*10)),z=.08*bounce(T,3));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def day2():
    h=day(2,'neutral',1);c=S_(((0,-3.5,1.4),(0,0,1.45)),((0,-3.3,1.4),(0,0,1.45)),38);mg=mug(h.arm[1],(0,-.17,-.5))
    def u(k,t,T): h.pose((.1,.1),(1.3,-.2),head=(.08*sin(T*2),.10,0));say(h,'K',T,'neutral');c(k,T)
    return u
def lampobj(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,.03),.16,.05,mat('ktred',(.8,.05,.1),.6),e,bev=.01);cyl((0,0,.40),.022,.75,mat('steel',(.6,.62,.66),.2,1),e);cyl((0,0,.88),.24,.30,mat('shade',(1,.80,.45),.7,emit=.9),e,r2=.14);return e
def day3():
    h=day(3,'neutral',2);h.r.location.x=-.45;h.r.rotation_euler=(0,0,.6);e=lampobj((.55,-.15,.0),1.25);c=S_(((0,-3.6,1.3),(0,0,1.4)),((.05,-3.2,1.3),(.03,0,1.35)),38);hat=h.hat
    def u(k,t,T): h.pose((.1,.1),(1.4,-.1+.15*sin(T*4)),head=(.10,.16+.05*sin(T*1.5),0),lean=(.05,.05*sin(T*1.5),0));h.face('happy',tk('K',T),.55);h.look(.7,-.2);hat.rotation_euler=(0,-.25,.2);c(k,T)
    return u
def lamp_():
    p=living();h=captain((-1.0,-.25,0),.3);e=lampobj((-.42,-.45,.0),.95);c=S_(((-.1,-4.4,1.3),(-.28,0,1.2)),((-.1,-4.0,1.3),(-.28,0,1.2)),38);[box((.135*d,-.275,.185),(.12,.015,.05),mat('bagm',(.45,.25,.45),.8),h.h,.008) for d in(-1,1)]
    def u(k,t,T): p.sit((.8,.05),(1.3,.0),head=(.03,.04,.2));say(p,'G',T,'neutral');p.look(-.8,-.2);h.pose((.9,-.6),(1.2,-.5),head=(.05,.16,0));h.face('happy',0,1,'happy');c(k,T)
    return u
def wants():
    p=living();h=captain((-.65,-.35,0),.6);c=S_(((0,-3.9,1.4),(-.12,0,1.4)),((0,-3.6,1.4),(-.10,0,1.42)),38);B=tb(-.55,2.45,.62)
    qs=None
    def u(k,t,T): p.sit((.8,.05),(1.4,.1),head=(.05,.03,.2));say(p,'G',T,'happy');p.look(-.7,-.2);h.pose((.1,.1),(.1,.1),head=(-.06,0,0));h.face('neutral',0,h.idle(T));h.look(.8,.6);B.location.x=-.62;c(k,T)
    [box((0,-.38,.02),(.40,.04,.20),mat('shk',(.20,.36,.55),.5),B,.05),cyl((0,-.38,.17),.10,.16,mat('shk',(.20,.36,.55),.5),B,v=4,r2=.01)];word('?',(.32,-.42,.0),.3,mat('ktx',INK),B);return u
def neverask():
    p=living();h=captain((-.45,-.55,0),.1);c=S_(((-.3,-3.2,1.3),(-.35,0,1.15)),((-.38,-2.5,1.3),(-.42,0,1.17)),38)
    def u(k,t,T): p.sit((.8,.05),(.8,.05));p.face('happy',0,p.idle(T));p.look(-.7);h.pose((.1,.1),(2.1,-.4),head=(0,.08,0));say(h,'K',T,'neutral' if k<.6 else 'shock');h.look(-.4,.6);c(k,T)
    return u
def sleep1():
    nightroom();h=captain((0,.35,.46),0,hat=False);hh=mkhat(1.);hh.location=(.95,.3,.05);z_=[word('Z',(.3+.2*i,.2,1.9+.2*i),.14+.05*i,mat('zz',(.75,.80,1),.5,emit=.5)) for i in range(3)];c=S_(((0,-3.5,1.5),(0,0,1.45)),((0,-2.9,1.5),(0,0,1.45)),39)
    def u(k,t,T): h.sit((.1,.05),(.1,.05),head=(.05,.14,0));say(h,'K',T,'neutral',eyes='shut') if k<.7 else h.face('neutral',0,1,'shut');[setattr(w,'scale',(.6+.4*sin(T*3-i),)*3) for i,w in enumerate(z_)];c(k,T)
    return u
def there():
    f=deep();q=shark((0,2.4,0),0,1.15);h=captain((-.55,-.9,0),pi-.3,hat=False);c=S_(((.2,-4.4,1.4),(0,0,1.3)),((.1,-4.0,1.3),(0,0,1.35)),37)
    def u(k,t,T): f(T);shk(q,T,.4*bounce(T,2),0,.4,.4,.4,.4);h.pose((.1,.1),(.1,.1),head=(0,0,.05*sin(T*25)));h.face();c(k,T)
    return u
def iran(): return chase(True,(((.5,-4.4,1.2),(0,0,1.15)),((.2,-4.0,1.2),(0,0,1.2))))
def stopped():
    f=deep();h=captain((-.28,-.4,0),0,hat=False);q=shark((.72,2.6,0),-.1,1.1);hatin(q);c=S_(((0,-3.6,1.2),(0,0,1.15)),((0,-2.9,1.2),(0,0,1.2)),38)
    def u(k,t,T): f(T);x=ease(k*3);s=sin(T*2*pi*2.3)*(1-x);h.pose((1.3*s,.15),(-1.3*s,.15),-1.*s,1.*s,lean=(.28*(1-x),0,0),head=(.10*x,0,0));say(h,'K',T,'angry' if k>.6 else 'neutral');shk(q,T,0,1-x);q.r.location.y=2.6-1.2*x;c(k,T)
    return u
def askhim():
    f=deep();h=captain((-.55,-.15,0),.75,hat=False);q=shark((.52,.45,0),-.55,1.1);hatin(q,1);c=S_(((0,-4.1,1.3),(0,0,1.3)),((0,-3.7,1.3),(0,0,1.32)),38)
    def u(k,t,T): f(T);h.pose((.5,1.1),(.5,1.1),head=(-.12,0,0),lean=(-.03,0,0));say(h,'K',T,'angry');h.look(.8,.6);shk(q,T,0,0,.2,.2);c(k,T)
    return u
def losthat():
    f=deep();h=captain((-.62,-.25,0),.75,hat=False);q=shark((.48,.30,0),-.50,1.1);hatin(q,0);D=Dust((0,-.2,.8),40,(.7,.4,1.2),(1,.82,.45),6);c=S_(((0,-4.0,1.3),(0,0,1.3)),((-.05,-3.4,1.3),(-.03,0,1.3)),38)
    def u(k,t,T): f(T);x=ease(k*2);D(T,x);shk(q,T,.8*tk('S',T),0,1.5*x,.2);h.pose((.1,.1),(.1,.1),head=(-.10,0,0));h.face('shock',0);h.look(.7,.1 if k>.4 else .7);c(k,T)
    return u
def three():
    f=deep();h=captain((-.55,-.2,0),.45);q=shark((.50,.25,0),-.30,1.1);D=Dust((0,-.2,.8),40,(.9,.4,1.4),(1,.82,.45),6);c=S_(((0,-3.9,1.3),(0,0,1.3)),((-.05,-3.3,1.3),(-.05,0,1.3)),38)
    def u(k,t,T): f(T);D(T,1);shk(q,T,0,0,.3,1.6+.2*sin(T*6),0,1.3);h.pose((2.1,-.25),(2.1,-.25),head=(-.05,0,0));say(h,'K',T,'happy');h.look(.5,.4);h.tear(T,.7*(k>.3));c(k,T)
    return u
def door(op=0):
    room((.95,.62,.34),(.45,.22,.09),low=(.10,.34,.30),win=None,key=.95);box((.35,1.96,1.25),(1.35,.08,2.6),mat('frd',(.92,.88,.78),.7),None,.02);box((.35,1.93,1.22),(1.15,.08,2.45),mat('skyd',(.45,.72,.98),.9,emit=.5),None,0);e=emp((-.22,1.86,1.22));d=box((.575,0,0),(1.13,.08,2.43),mat('ddr',(.45,.24,.12),.7),e,.02);sph((1.0,-.07,0),.05,mat('yel',(.95,.75,.1),.3),e,seg=14);e.rotation_euler=(0,0,-op);return e
def knock():
    e=door();h=captain((-.55,-.3,0),pi-.7);W=[word('KNOCK!',(x,1.2,z),.22,mat('knw',(1,.80,.15),.5,emit=.9),rot=(pi/2,.15*s,0)) for x,z,s in((.1,2.35,1),(.72,1.95,-1))];c=S_(((0,-3.8,1.4),(.05,0,1.35)),((.05,-3.4,1.4),(.08,0,1.35)),38)
    def u(k,t,T): j=.02*sin(T*50)*(sin(T*8)>0);e.location.x=-.22+j;h.pose((.1,.1),(.1,.1),head=(0,0,-.1));h.face('shock',tk('K',T));[setattr(w,'scale',(max(.001,back((k-.35-.2*i)*7)),)*3) for i,w in enumerate(W)];c(k,T)
    return u
def hi():
    e=door(1.9);q=shark((.35,1.05,0),0,1.0);cake(q.A[1],(0,-.45,-.52),.85).rotation_euler=(1.5,0,0);h=captain((-.75,-.1,0),.9);c=S_(((0,-3.6,1.4),(.05,0,1.3)),((.05,-3.1,1.4),(.1,0,1.32)),38)
    def u(k,t,T): shk(q,T,.8*tk('S',T),0,.3+.0,1.5,2.1+.3*sin(T*12),-.3);h.pose((.3,.8),(.3,.8),head=(-.05,0,0));h.face('shock' if k<.5 else 'joy',.3,eyes='open');h.look(.8,.3);c(k,T)
    return u
def friend():
    pier('day');bench();h=captain((-.45,.26,.30),.25);q=shark((.48,.30,.0),-.2,.95);c=S_(((.1,-4.0,1.4),(0,0,1.2)),((0,-3.6,1.4),(0,0,1.22)),39);[setattr(l,'rotation_euler',(-1.5,0,0)) for l in q.L]
    def u(k,t,T): shk(q,T,.3*bounce(T,2),0,.4,.4);q.b.location.z=.52;q.L[0].rotation_euler=q.L[1].rotation_euler=(-1.45,0,0);h.sit((.5,.1),(.5,.1+1.3*ease(k*2)),head=(0,.06,0));say(h,'K',T,'joy',eyes='open');h.look(.5);c(k,T)
    return u
def school():
    board('= 4');h=captain((-.42,-.2,0),.1);q=shark((.45,.15,0),-.1,1.0);X=[greg((-1.15,.6,0),.4),folk(6,(1.35,.8,0),-.4)];c=S_(((0,-4.2,1.4),(0,0,1.3)),((0,-3.7,1.4),(0,0,1.3)),38)
    def u(k,t,T): shk(q,T,.0,0,.9,.9,-.5,-.5);h.pose((.9,-.5),(.9,-.5),head=(-.05,0,0));say(h,'K',T,'happy');[(p.pose((1.4,-.4),(1.4,-.4),head=(0,0,.06*sin(T*30)),z=0),p.face('shock',0),p.look(.8*(1 if p.x0.x<0 else -1),.3)) for p in X];c(k,T)
    return u
def gregsleep():
    nightroom();g=greg((0,.35,.46));B=tb(.35,2.45,.95);G=[greg((0,0,0),0) for _ in range(3)];c=S_(((0,-3.8,1.7),(.1,0,1.65)),((0,-3.4,1.7),(.1,0,1.68)),39)
    for i,p in enumerate(G): p.r.parent=B;p.r.location=(-.34+.34*i,-.42,-.30);p.r.scale=(.32,.12,.32)
    def u(k,t,T): g.sit((.2,.05),(.2,.05),head=(.05,.12,0));g.face('joy',0,1,'shut');B.scale=(.95*back(k*4),)*3;[(p.pose((.3,1.8+.3*sin(T*9+i)),(.3,1.8-.3*sin(T*9+i))),p.face()) for i,p in enumerate(G)];c(k,T)
    return u
def gregs(n=9):
    square();return [greg((-1.25+.62*(i%5)+.3*(i//5),1.6-.9*(1-i//5)+0.*i,0) if 0 else (-1.2+.60*(i%5)+(.3 if i>=5 else 0),.6+.95*(i//5),.42*(i//5)),0) for i in range(n)]
def more():
    G=gregs();h=captain((0,-.75,0),pi);c=S_(((.2,-4.8,1.6),(0,0,1.2)),((0,-4.4,1.6),(0,0,1.2)),38)
    def u(k,t,T): [(p.pose((.1,.1),(.1,.1),head=(0,0,.2*sin(T*3+i)),z=.05*bounce(T+i*.13,2)),p.face('happy',0,p.idle(T+i))) for i,p in enumerate(G)];[setattr(p.r,'scale',(.98*max(.001,back(k*4-.22*i)),)*3) for i,p in enumerate(G)];h.pose((.1,.4),(.1,.4));h.face();c(k,T)
    return u
def hicap():
    G=gregs();c=S_(((0,-3.6,1.4),(0,0,1.25)),((0,-3.1,1.4),(0,0,1.25)),38)
    def u(k,t,T): [(p.pose((.3,.3),(.3,2.3+.3*sin(T*12+i))),p.face('joy',tk('C',T)*(.8+.2*sin(i)),1,'open')) for i,p in enumerate(G)];c(k,T)
    return u
def ohno():
    G=gregs();h=captain((0,-.75,0));c=S_(((0,-3.8,1.25),(0,-.3,1.15)),((0,-3.2,1.25),(0,-.5,1.12)),38)
    def u(k,t,T): [(h67(p,T+i*.11),p.face('joy',.3,eyes='open')) for i,p in enumerate(G)];h.pose((2.2,-.25),(2.2,-.25),head=(.05,0,0));say(h,'K',T,'shock');c(k,T)
    return u
# ---- meme guests
import memes as MM
m_skibjail=lambda:MM.bowlshot('jail',people=False)
