"""shots of "battery": a phone battery over every head, the hand in the night, the long line of hands"""
from luck_shots import *
from luck_shots import _wrap,_brek
import w3
KEEP=STILL=()
SH=[(0,0,'flyb'),(0,4,'hbat'),(1,0,'runc'),(1,4,'mathc'),(1,7,'shutd'),(2,0,'gnever'),(2,4,'gone_'),(3,0,'gfine'),(4,0,'nocable'),(4,7,'holdh'),(5,0,'notell'),(6,0,'nokia_'),(6,8,'once98'),(7,0,'secr_'),(7,5,'poor_'),(7,11,'bed5'),(8,0,'wake100'),(8,8,'nobexp'),(9,0,'mom1'),(9,7,'momjobs'),(9,11,'mom100'),(10,0,'built_'),(11,0,'wantk'),(11,9,'eyesc'),(12,0,'midn'),(12,4,'handin'),(13,0,'wasmom'),(13,8,'goesup'),(14,0,'nomove'),(14,8,'how_'),(15,0,'touch_'),(15,8,'sticker_'),(16,0,'two_'),(17,0,'every_'),(17,7,'nevert'),(18,0,'pancak'),(18,7,'fell_'),(19,0,'lzero'),(20,0,'gaveall'),(20,9,'notenough'),(21,0,'lilyh'),(21,7,'greg1'),(22,0,'takeit'),(23,0,'street_'),(23,7,'count_'),(24,0,'lineend'),(25,0,'n99'),(25,3,'flash_'),(26,0,'opens'),(26,5,'looksall'),(27,0,'breakf_'),(28,0,'nowev'),(29,0,'lookm'),(29,7,'reall'),(29,13,'lastst')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/battery/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
def up(t,a,b=.3): return ease((t-a)/b)
# ------------------------------------------------------------------ things
GR,YE,RE=(.03,.62,.10),(1,.50,.03),(.95,.03,.03)
def _bc(v): return GR if v>50 else YE if v>20 else RE
class Bat:
    """a phone battery that floats over a head; b(v) sets the charge in percent, at=(t,when) makes it jump"""
    def __init__(s,p=None,vals=(100,),loc=(0,0,0),k=1.,dz=2.26,yaw=0,txt=True):
        s.p=p;s.dz=dz;s.k=k;s.e=emp(loc,None,(0,0,yaw));s.vals=list(vals);w=flat('batw',(.92,.94,.96),1.);d=flat('batd',(.012,.016,.035),1.)
        s.O=[box((0,.02,0),(.84,.03,.40),w,s.e,.05),box((.455,.02,0),(.07,.03,.17),w,s.e,.015),box((0,.0,0),(.765,.03,.325),d,s.e,.03)];s.F={}
        for n,c in(('g',GR),('y',YE),('r',RE)): h=emp((-.36,-.02,0),s.e);s.F[n]=(h,box((.36,0,0),(.72,.014,.28),flat('batf'+n,c,1.05),h,0))
        s.N=[word(str(v)+'%',(-.01,-.045,-.072),.235,flat('batn',(1,1,1),1.15),s.e,ext=.004) for v in s.vals] if txt else []
        for o in s.O+s.N+[f[1] for f in s.F.values()]: o.visible_shadow=False
        s.txt=txt
    def __call__(s,i=0,T=0,t=0,when=None,v=None,on=1.):
        i=max(0,min(len(s.vals)-1,int(i)));v=s.vals[i] if v is None else v;v=float(v) if not isinstance(v,str) else 100.;c='g' if v>50 else 'y' if v>20 else 'r'
        bl=v<=5 and sin(T*11)<-.2
        for n,(h,o) in s.F.items(): o.hide_render=n!=c or v<=0 or bl or on<.02;h.scale=(max(.03,v/100),1,1)
        for j,o in enumerate(s.N): o.hide_render=j!=i or on<.02
        for o in s.O: o.hide_render=on<.02
        if s.p is not None: q=s.p.r;s.e.location=(q.location.x,q.location.y,q.location.z+s.p.b.location.z*q.scale.z+s.dz*q.scale.x+.02*sin(T*3))
        q=1+.35*max(0,1-abs(t-when)/.16) if when is not None and t>=when else 1;s.e.scale=(s.k*q*max(.001,on),)*3
def off(p,T=0,side=.22):
    """shut down: arms hang, head down, eyes closed"""
    p.pose((.05,.05),(.05,.05),head=(.34,0,side),lean=(.06,0,0));p.face('neutral',0,1,'shut')
def cable(a,b,m=None):
    q=[tuple(lerp(a[i],b[i],u)-(0 if i<2 else .30*sin(pi*u)) for i in range(3)) for u in(0,.2,.4,.6,.8,1)];return tube(q,.018,m or mat('cbl',(.90,.90,.92),.5))
def nightroom(k=1.,pics=True):
    """his room at night: blue moon light, a little warm light from the door"""
    room((.13,.19,.36),.14,pics);world((.10,.14,.34),.55);light((2.2,-2.6,3.4),(0,.2,1.),95*k,.6,(.45,.60,1));box((-1.9,1.27,2.2),(1.0,.06,1.15),mat('vils',(.80,.76,.68),.7),None,.02);box((-1.9,1.235,2.2),(.88,.03,1.02),flat('hwin',(.05,.10,.30),.8),None,0);sph((-1.72,1.21,2.42),(.13,.01,.13),flat('hmoon',(1,.95,.78),1.1),None,seg=20)
def doorlight():
    """an open door on the right side with warm light behind it"""
    box((1.75,1.25,1.25),(1.15,.08,2.5),mat('vils',(.80,.76,.68),.7),None,.02);box((1.75,1.20,1.22),(.95,.06,2.35),flat('dwarm',(1,.62,.22),1.25),None,0);d=emp((1.27,1.15,0));box((.47,0,1.20),(.94,.06,2.32),mat('sbdq',(.45,.20,.08),.6),d,.01);sph((.84,-.06,1.1),.045,GOLD(),d,seg=12);return d
def links(P_):
    """hands of a row of people that hold each other: everybody raises both arms to the side"""
    for i,p in enumerate(P_): p.pose((.25,.62 if i else .62),(.25,.62))
def halo(p,T,z=0): p
# ------------------------------------------------------------------ 0 1
def flyb():
    daystreet();X=[];V=(88,12,54,100,3,67,35,92,21,70)
    for i in range(10): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.6*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);X.append((p,Bat(p,(V[i],),k=.95)))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.9,2.6),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,(p,n) in enumerate(X): p.walk(T+i*.3,1.1,.45);p.face('happy' if V[i]>20 else 'sad',0,1,'open');p.r.location.y=p.x0.y+(.7 if p.rz else -.7)*T;n(0,T)
        c(ease(k),T)
    return u
def hbat():
    daystreet();h=hero((0,0,0));litup();b=Bat(h,(67,),k=1.1);w=tw(0,7,'hbat');c=S3(((.5,-3.4,1.3),(0,0,1.5)),((.05,-2.8,1.45),(0,0,1.68)),27,focus=at(h))
    def u(k,t,T): q=ease(t*4);b(0,T,t,w);h.pose((.2,.15),(.3,.1+2.3*q),head=(-.05,.06*sin(T*4),0));h.face('happy',0,1,'open');h.look(.1,.9);c(k,T)
    return u
def runc():
    daystreet();h=hero((0,3.2,0));b=Bat(h,(90,80),k=1.1);w=tw(1,2,'runc');light((0,-1.,2.4),(0,1.4,1.2),90,.6,(1,.84,.6));c=shake(S3(((.3,-2.8,1.1),(0,2,1.45)),((-.1,-2.6,1.2),(0,1,1.60)),26,focus=at(h),f=3.),.012)
    def u(k,t,T): h.walk(T,2.5,1.);h.r.location.y=3.2-2.9*k;b(int(t>w),T,t,w);h.face('shock',.3,1,'open');c(k,T)
    return u
def mathc():
    klass('2x + 6 = 7',2.30,.34);h=hero((-.62,-.3,0),.15);p=prof((1.05,.35,0),-.3);b=Bat(h,(80,60,40,30),k=.95);w=tw(1,6,'mathc');c=S3(((-.4,-3.7,1.5),(.1,.2,1.45)),((.05,-3.0,1.5),(.05,.2,1.62)),27,focus=at(h),f=3.)
    def u(k,t,T): i=min(3,int(4*t/max(.3,w+.1)));b(i,T,t,(w+.1)*i/4 if i else None);h.pose((.2,.1),(.2,.1),head=(.05+.16*k,.14*k,0));h.face('neutral',0,1-.55*k,'open');p.pose((.2,.1),(.4,2.2+.15*sin(T*9)));p.face('joy',.6*abs(sin(T*13)),1,'open');c(k,T)
    return u
def shutd():
    """three people shut down in the middle of the street"""
    daystreet();a=one_(1,(-.95,.5,0),.3);d=one_(6,(0,-.1,0));e=rosa3((.98,.6,0),-.3);litup(0,0,1.2);W_=[tw(1,9,'shutd'),tw(1,13,'shutd'),tw(1,14,'shutd')];P_=[d,a,e];B=[Bat(p,(1,0),k=.95) for p in P_];c=S3(((.4,-4.6,1.4),(0,0,1.45)),((-.05,-3.5,1.45),(0,.1,1.5)),26,focus=at(d),f=3.)
    def u(k,t,T):
        for i,(p,b,w) in enumerate(zip(P_,B,W_)):
            z=t>w;b(int(z),T,t,w);q=up(t,w,.25)
            if z: off(p,T,(.2,-.3,.3)[i]);p.h.rotation_euler=(.40*q,0,(.2,-.3,.3)[i]*q);p.r.rotation_euler[0]=(.0,.0,.0)[i]
            else: p.pose((.9+.3*sin(T*9+i),.2),(.9-.3*sin(T*9+i),.2));p.face('happy',.6*abs(sin(T*13+i)),1,'open')
        c(ease(k),T)
    return u
# ------------------------------------------------------------------ 2 3 4 5: Greg
def gnever():
    daystreet();g=gregg((0,0,0));sunlit();b=Bat(g,(18,9),k=1.1);w=tw(2,3,'gnever');c=S3(((-.5,-3.6,1.1),(0,0,1.4)),((.1,-3.0,1.3),(0,0,1.62)),27,focus=at(g),f=2.6)
    def u(k,t,T): b(int(t>w),T,t,w);a=T*7;g.pose((.9,.9+.3*sin(a)),(.9,.9-.3*sin(a)),.3*max(0,sin(a)),.3*max(0,-sin(a)),head=(-.05,.12*sin(a),0),z=.06*abs(sin(a)));g.face('joy',.3,1,'happy' if int(t*1.5)%2 else 'open');c(ease(k),T)
    return u
def gone_():
    daystreet();g=gregg((0,0,0));litup();b=Bat(g,(1,),k=1.35,dz=2.34);R_=light((0,-.8,2.5),(0,0,1.6),0,.3,(1,.08,.05));c=S3(((.1,-2.8,1.5),(0,0,1.75)),((0,-2.1,1.55),(0,0,1.90)),28,focus=at(g))
    def u(k,t,T): b(0,T,t,.05);R_.data.energy=34*max(0,sin(T*11));g.pose((.3,.2),(.3,.2),head=(-.10,0,0));g.face('neutral',0,g.idle(T),'open');g.look(0,1.);c(ease(k),T)
    return u
def gfine():
    """he says that he is fine and shuts down with his face in the pizza"""
    room();kl(0,0,.7);g=gregg((0,.30,0));box((0,-.42,.84),(1.9,.75,.08),mat('sbdw',(.55,.34,.18),.6),None,.02);z=pz((0,-.42,.89),.80);b=Bat(g,(1,0),k=1.05);import json
    try: L_=json.load(open(D+'/out/battery/time.json'))['lines'][3];w=L_['t1']-L_['t0']+.12
    except Exception: w=1.1
    c=S3(((.3,-3.3,1.6),(0,0,1.45)),((0,-2.8,1.65),(0,0,1.42)),27,focus=at(g),f=2.8)
    def u(k,t,T):
        q=max(0,min(1,(t-w)/.24))**2;b(int(t>w-.05),T,t,w-.05)
        if t<w: g.pose((.9,.7),(.9,.7),head=(-.04,.08*sin(T*9),0));say(g,'G',T,'joy','open')
        else: g.pose((.9-.5*q,.7),(.9-.5*q,.7),head=(.62*q,0,0),lean=(.75*q,0,0),z=-.16*q);g.face('neutral',0,1,'shut')
        b.e.location.y-=.35*q;b.e.location.z-=.22*q;c(k,T)
    return u
def nocable():
    """a cable in his mouth does not help"""
    daystreet();g=gregg((.35,0,0),-.1);h=hero((-.72,-.1,0),.8);litup(0,0,1.1);b=Bat(g,(0,),k=1.05);cb=mat('cbl',(.90,.90,.92),.5);e=emp((0,-.05,-.155),g.f);box((0,-.03,0),(.07,.10,.045),cb,e,.01);q=cable((.33,-.42,1.37),(-.35,-.62,1.10));w=tw(4,4,'nocable');c=S3(((.5,-3.7,1.4),(0,0,1.45)),((.05,-3.0,1.45),(0,0,1.55)),27,focus=at(g),f=2.8)
    def u(k,t,T): off(g,T,0);g.h.rotation_euler=(.12,.10,0);g.face('neutral',0,1,'shut');b(0,T,t,.1);h.pose((.9,.2),(1.45+.08*sin(T*16),-.30),head=(.04,.08*sin(T*7),0));h.face('angry' if t>w else 'neutral',0,1,'open');h.look(.7,0);c(k,T)
    return u
def spark(T,p,S_,n0=0):
    for i,o in enumerate(S_): q=(T*1.5+i/len(S_))%1;a=i*2.4;o.location=(p[0]+.30*q*cos(a),p[1]-.12,p[2]+.30*q*sin(a));o.scale=(max(.0001,.026*(1-q)),)*3
def holdh():
    """two boys hold hands and both look away"""
    daystreet();h=hero((-.50,0,0),.05);g=gregg((.50,0,0),-.05);litup(0,0,1.2);B=Bat(h,(67,60,50),k=.9);b=Bat(g,(0,10,20),k=.9);S_=[sph((0,0,0),.022,flat('spk',(1,.75,.15),1.6),None,seg=8) for _ in range(10)];w=tw(4,10,'holdh');c=S3(((-.4,-4.2,1.3),(0,0,1.4)),((.05,-3.2,1.4),(0,0,1.55)),27,focus=at(h),f=3.)
    def u(k,t,T): i=min(2,int(max(0,t-.3)/.45));B(i,T,t,.3+.45*i if i else None);b(i,T,t,.3+.45*i if i else None);h.pose((.15,.1),(.35,.50),head=(0,0,-.35*ease(t*2)));g.pose((.35,.50),(.15,.1),head=(.2*(i==0),0,.35*ease(t*2)*(i>0)));h.face('neutral',0,1,'open');h.look(-.9,.2);g.face('neutral',0,1,'shut' if i==0 else 'open');g.look(.9,.2);spark(T,(0,-.25,.80),S_);c(k,T)
    return u
def notell():
    daystreet();g=gregg((.10,0,0),-.15);h=hero((-.95,.35,0),.4);litup(0,0,1.);b=Bat(g,(20,),k=.9);c=S3(((.1,-2.8,1.5),(0,0,1.55)),((.08,-2.0,1.52),(.05,0,1.64)),28,focus=at(g),f=2.)
    def u(k,t,T): b(0,T);g.pose((.2,.1),(1.9,-.55),head=(.06,0,.22*sin(T*3.5)));say(g,'G',T,'neutral','open');g.look(.9*sin(T*3.5),0);h.pose(*CALM);h.face('happy',0,h.idle(T),'open');h.look(.6,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 6: old Finn
def phone98(p=None,loc=(0,0,0),s=1.):
    """an old grey phone with buttons"""
    e=emp(loc,p);e.scale=(s,)*3;k=mat('oldp',(.10,.14,.24),.45);box((0,0,0),(.30,.10,.66),k,e,.05);cyl((.09,0,.40),.022,.16,k,e,v=12);box((0,-.052,.15),(.22,.012,.20),flat('olds',(.45,.62,.18),.9),e,.004);[box((-.07+.07*(i%3),-.054,-.04-.065*(i//3)),(.05,.014,.04),flat('oldk',(.75,.78,.80),.8),e,.005) for i in range(12)];return e
def nokia_():
    daystreet();bench(0,.4);p=finn((0,.39,0));light((-1.5,-1.8,2.2),(0,.3,1.1),45,.5,(1,.78,.5));b=Bat(None,(99,),(0,.45,1.95),.95);f=phone98(None,(.42,-.25,1.02),1.);w=tw(6,7,'nokia_');c=S3(((-.5,-3.7,1.2),(0,.3,1.2)),((.1,-2.8,1.25),(.05,.3,1.32)),27,focus=at(p),f=2.6)
    def u(k,t,T): q=back((t-w+.1)/.3) if t>w-.1 else 0;f.scale=(max(.001,q),)*3;f.rotation_euler=(-.1,.15*sin(T*3),.2*sin(T*2));b(0,T);p.sit((.55,-.1),(1.1,-.1),(.0,.04*sin(T*2),0));p.face('happy' if t>w else 'neutral',0,p.idle(T),'open');p.look(.3,-.1);c(k,T)
    return u
def once98():
    """the year flies backwards to 1998"""
    daystreet();bench(0,.4);p=finn((0,.39,0));light((-1.5,-1.8,2.2),(0,.3,1.1),45,.5,(1,.78,.5));V=('2026','2019','2010','2004','1998');n=Num(V,None,(0,.5,2.50),.62,gold=True);S_=max(.6,tw(6,12,'once98')+.2);b=Bat(None,('100',),(0,.3,1.86),.62);c=S3(((.2,-3.2,1.3),(0,.3,1.5)),((.0,-3.9,1.2),(0,.3,1.68)),27,focus=at(p),f=3.)
    def u(k,t,T): i=min(4,int(5*t/S_));n(i,t,S_*i/5);b(0,T,v=100,on=back((t-S_*.8)/.25) if t>S_*.8 else 0);p.sit((.55,-.1),(.6,1.9*up(t,S_*.8)),(.0,.05*sin(T*4),0));p.face('joy' if i==4 else 'neutral',0,1,'happy' if i==4 else 'open');c(k,T)
    return u
# ------------------------------------------------------------------ 7 8: the secret
def secr_():
    daystreet();h=hero((0,0,0));litup(0,0,.9);b=Bat(h,(40,),k=.85);c=S3(((.3,-2.5,1.5),(0,0,1.56)),((.0,-1.75,1.5),(0,0,1.62)),28,focus=at(h))
    def u(k,t,T): b(0,T);h.pose((.2,.1),(1.85,-.55),head=(.04,0,.1*sin(T*2)));h.face('neutral',0,1,'open');h.look(.8*sin(T*3),0);c(ease(k),T)
    return u
def charger(loc,s=1.,tag=True):
    e=emp(loc);e.scale=(s,)*3;w=mat('chw',(.90,.90,.92),.35);box((0,0,.34),(.56,.30,.66),w,e,.06);box((0,-.16,.42),(.34,.02,.22),flat('chl',(.05,.65,.15),1.),e,.01);word('100%',(0,-.175,.375),.11,flat('batn',(1,1,1),1.1),e,ext=.002);tube([(.28,0,.15),(.45,-.1,.05),(.42,-.25,.04),(.2,-.3,.04)],.02,w,e)
    if tag: box((0,-.24,.06),(.62,.02,.20),flat('tagy',(1,.80,.10),.9),e,0);word('$1,000',(0,-.255,.02),.15,flat('tagk',(.10,.02,.02),.6),e,ext=.002)
    return e
def poor_():
    """a charger in the shop window, far too expensive"""
    room((.34,.26,.16),.6,False);kl(0,0,.25);box((0,.35,.40),(1.3,.7,.80),mat('sbdw',(.55,.34,.18),.6),None,.03);charger((0,.15,.80),1.5);light((0,-1.2,2.8),(0,.2,1.1),22,.3,GLOW);h=hero((-.95,-.30,0),pi/2+.45);m=mama((1.0,-.1,0),-pi/2+.2);c=S3(((.35,-3.9,1.5),(0,.1,1.35)),((.0,-2.9,1.45),(0,.1,1.28)),27,focus=(0,.2,1.2),f=3.)
    def u(k,t,T): h.pose((1.2,-.1),(1.2,-.1),head=(.02,0,0));h.face('sad',0,1,'open');m.pose((.2,.1),(.2,.1),head=(.16,0,.2*sin(T*2)));m.face('sad',0,m.idle(T),'open');c(k,T)
    return u
def bed5():
    nightroom(1.1);bed(0,.25,1.55,(.90,.50,.05));h=hero((0,.45,.30));light((-1.1,-2.0,2.3),(0,.2,1.4),42,.3,GLOW);b=Bat(h,(5,),k=1.1);w=tw(7,18,'bed5');c=S3(((.5,-3.9,1.7),(0,.2,1.55)),((.0,-2.9,1.65),(0,.3,1.75)),27,focus=at(h),f=2.4)
    def u(k,t,T): b(0,T,t,w);q=.5+.5*sin(T*2);h.pose((.7,-.2),(.7,-.2),head=(.10+.08*q,.06*sin(T),0));h.face('neutral',.7*(.3<k<.6),.55-.25*k,'open');h.look(0,-.3);c(ease(k),T)
    return u
def wake100():
    room((.24,.40,.46),1.1);bed(0,.25,1.55,(.90,.50,.05));h=hero((0,.45,.30));light((1.5,-2.4,2.9),(0,.2,1.3),48,.5,(1,.90,.62));ray((2.4,-.6,3.6),(.1,.3,.8),.12,.6,(1,.86,.5),.10);b=Bat(h,(5,40,80,100),k=1.1);w=tw(8,7,'wake100');F=confetti(40,3,(0,0,.6),1.4);c=S3(((-.4,-3.7,1.7),(0,.2,1.55)),((.0,-2.8,1.65),(0,.3,1.76)),27,focus=at(h),f=2.4)
    def u(k,t,T): F(T);i=min(3,max(0,int((t-w+.45)/.15)));b(i,T,t,w);e=ease((t-.2)*3);h.pose((.3,.3+1.9*e),(.3,.3+1.9*e),head=(-.05,.06*sin(T*8),0),z=.04*abs(sin(T*8))*e);h.face('joy',.3*e,1,'shut' if t<.25 else 'open');c(ease(k),T)
    return u
def nobexp():
    daystreet();h=hero((0,-.4,0));X=[gregg((-1.05,.15,0),.55),one_(1,(1.02,.15,0),-.55),prof((1.75,1.3,0),-.4),rosa3((-1.8,1.3,0),.4)];litup(0,-.2,1.2);b=Bat(h,(100,),k=1.);B=[Bat(p,(v,),k=.7) for p,v in zip(X,(4,31,22,45))];c=S3(((-.5,-4.5,1.4),(0,0,1.45)),((.2,-3.6,1.45),(0,0,1.6)),26,focus=at(h),f=3.)
    def u(k,t,T):
        b(0,T);h.pose((.9,.6),(.9,.6),head=(0,.10*sin(T*4),0));h.face('joy',0,1,'open')
        for i,(p,q) in enumerate(zip(X,B)): q(0,T);p.pose((.3,.2),(1.85,-.5) if i%2 else (.3,.2),head=(.05,.08*sin(T*3+i),0));p.face('shock' if i<2 else 'neutral',0,1,'open');p.look((.7,-.7,-.7,.7)[i],.5)
        c(k,T)
    return u
# ------------------------------------------------------------------ 9 10: mom
def mom1():
    room();kl(0,0,.9);m=mama((0,0,0));b=Bat(m,(100,),k=1.05);ap=box((0,-.02,0),(.01,.01,.01),mat('apr',(.9,.88,.82),.8),None,0);M_=Motes((0,-.4,1.6),(3,1.6,2.4),40);c=S3(((.5,-3.9,1.3),(0,0,1.35)),((.0,-2.8,1.45),(0,0,1.66)),27,focus=at(m),f=2.4)
    def u(k,t,T): M_(T);b(0,T);m.pose((1.15,-.3),(1.15,-.3),head=(.02,.06*sin(T*3),0));m.face('joy',0,1,'happy' if k>.55 else 'open');c(ease(k),T)
    return u
def momjobs():
    """she cleans, she carries, she never sits down"""
    daystreet();m=mama((0,0,0));litup(0,0,1.2);b=Bat(m,(100,),k=1.);d=mat('crt',(.60,.40,.18),.8);X=[box((.02*(-1)**i,-.55,1.02+.34*i),(.62-.05*i,.42,.32),d,None,.015,(0,0,.08*(-1)**i)) for i in range(2)];[box((.02,-.77,1.02+.34*i),(.14,.01,.32),mat('tpe',(.85,.72,.45),.5),None,0) for i in range(2)];c=S3(((.7,-4.4,1.2),(0,0,1.4)),((-.2,-3.5,1.3),(0,0,1.55)),26,focus=at(m),f=3.)
    def u(k,t,T): m.walk(T,2.2,.9);[setattr(a,'rotation_euler',(-1.35,(1,-1)[j]*-.05,0)) for j,a in enumerate(m.arm)];b(0,T);[setattr(o,'location',(o.location.x,o.location.y,1.02+.34*i+.03*abs(sin(T*14)))) for i,o in enumerate(X)];m.face('happy',.2,1,'open');c(k,T)
    return u
def mom100():
    daystreet();m=mama((0,0,0));litup(0,0,1.1);b=Bat(m,(100,),k=1.5,dz=2.42);w=tw(9,15,'mom100');c=S3(((.2,-3.4,1.2),(0,0,1.6)),((0,-2.7,1.3),(0,0,1.92)),28,focus=at(m),f=3.)
    def u(k,t,T): b(0,T,t,w);m.pose((.6,.95),(.6,.95),head=(-.03,0,0));m.face('happy',0,m.idle(T),'open');c(ease(k),T)
    return u
def built_():
    room();kl(0,0,.7);h=hero((-.55,.1,0),.3);m=mama((.62,.25,0),-.2);b=Bat(m,(100,),k=.85);B=Bat(h,(38,),k=.75);br=emp((0,-.05,-.62),m.arm[1],(1.5,0,0));cyl((0,0,.10),.022,1.3,mat('sbdw',(.55,.34,.18),.6),br,v=10);c=S3(((-.5,-3.6,1.45),(0,0,1.4)),((-.2,-2.9,1.5),(-.1,0,1.55)),27,focus=at(h),f=2.6)
    def u(k,t,T): b(0,T);B(0,T);h.pose((.2,.1),(.2,.1),head=(-.05,0,.1));h.face('happy',0,h.idle(T),'open');h.look(.8,.4);s=sin(T*6);m.pose((.9,-.2+.2*s),(.9,-.3+.2*s),head=(.12,0,0),lean=(.05,0,.10*s));m.face('happy',0,1,'happy');c(k,T)
    return u
# ------------------------------------------------------------------ 11 - 17: the night
def _bedn(k=1.,door=False):
    nightroom(k);bed(0,.25,1.55,(.90,.50,.05));h=hero((0,.45,.30));return h
def wantk():
    h=_bedn(1.1);light((-1.0,-2.0,2.2),(0,.2,1.4),30,.3,(.60,.72,1));b=Bat(h,(5,),k=.95);c=S3(((.4,-3.3,1.6),(0,.2,1.6)),((.0,-2.3,1.6),(0,.3,1.72)),28,focus=at(h),f=2.)
    def u(k,t,T): b(0,T);h.pose((.9,-.35),(.9,-.35),head=(.02,0,.06*sin(T*2)));h.face('neutral',0,1,'open');h.look(.5*sin(T*1.6),.1);c(ease(k),T)
    return u
def eyesc():
    h=_bedn(1.);light((-1.0,-2.0,2.2),(0,.2,1.4),26,.3,(.60,.72,1));w=tw(11,12,'eyesc');q_=tw(11,17,'eyesc');c=S3(((.1,-2.2,1.65),(0,.3,1.66)),((.0,-1.45,1.66),(0,.3,1.70)),28,focus=at(h))
    def u(k,t,T): s=t>w;h.pose((.3,.1),(.3,.1),head=(.08*s,0,0));h.face('neutral',0,1,'shut' if s and not(q_-.15<t<q_+.5) else 'open');h.look(.5,0);c(ease(k),T)
    return u
def midn():
    nightroom(.9,False);d=doorlight();L=light((1.75,.9,1.8),(0,-.6,.6),0,.3,(1,.66,.28));bed(-.45,.25,1.35,(.90,.50,.05));h=hero((-.45,.45,.30));m=mama((1.85,1.0,0),-.35);w=tw(12,1,'midn');c=S3(((-.2,-4.6,1.5),(.55,.5,1.35)),((.4,-4.0,1.5),(.75,.5,1.38)),26,focus=(1.2,.8,1.3),f=3.)
    for q in {x for (a,n),x in m.mats.items()}: 
        i=bs_(q)
        if i: i['Base Color'].default_value=(.008,.008,.016,1);[q.node_tree.links.remove(l) for l in list(i['Base Color'].links)]
    def u(k,t,T): e=up(t,w-.1,.9);d.rotation_euler[2]=-1.75*e;L.data.energy=70*e;m.r.location=(1.80,.92-.25*e,0);m.r.scale=(1.03 if e>.25 else .001,)*3;m.pose(*CALM);m.face('neutral',0,1,'shut');h.pose((.1,.1),(.1,.1),head=(.12,0,0));h.face('neutral',0,1,'shut');c(k,T)
    return u
def bs_(m): return next((n.inputs for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'),None) if m.use_nodes else None
def hand3(p,x,c=(.93,.66,.48),sl=(.62,.13,.20),d=1):
    """a big simple arm with a hand for close-ups"""
    e=emp((x,0,0),p);k=mat('hnd%.2f'%c[1],c,.5);box((0,0,0),(.34,.26,.24),k,e,.07);[box((-d*.20,-.085+.085*i,-.02),(.16,.07,.14),k,e,.03) for i in range(3)];box((d*.52,0,0),(.76,.34,.32),mat('hsl%.2f'%sl[0],sl,.9),e,.07);return e
def handin():
    """only the two hands on the blanket"""
    nightroom(.9);b=mat('clob0.90',(.90,.50,.05),.95);box((0,.3,.50),(4,2.2,.5),b,None,.15);e=emp((0,-.1,.90));a=hand3(e,-.24,(.93,.64,.45),(.90,.50,.03),-1);m=hand3(e,.26);light((-.5,-1.6,2.2),(0,-.1,.9),22,.3,(.6,.72,1));L=light((.6,-.9,1.9),(0,-.1,.9),8,.3,GLOW);S_=[sph((0,0,0),.016,flat('spk',(1,.75,.15),1.6),None,seg=8) for _ in range(12)];w=tw(12,7,'handin');c=S3(((.5,-2.2,1.9),(0,-.1,.95)),((.1,-1.6,1.7),(0,-.1,.95)),29,focus=(0,-.15,.95),f=2.)
    def u(k,t,T): q=up(t,w-.35,.5);m.location=(lerp(1.3,.16,q),0,lerp(.5,.12,q));m.rotation_euler=(0,.18*(1-q),0);spark(T,(0,-.15,1.05),S_) if q>=1 else [setattr(o,'scale',(.0001,)*3) for o in S_];L.data.energy=8+16*(q>=1)*(.7+.3*sin(T*7));c(ease(k),T)
    return u
def _momnight(hx=-.42,mx=.52,k=1.,my=-.30):
    nightroom(k);bed(hx,.25,1.3,(.90,.50,.05));h=hero((hx,.45,.30));m=mama((mx,my+.35,0),-.75,top=(.50,.22,.30));L=light((.3,-1.9,2.1),(0,.1,1.4),30,.3,GLOW);return h,m,L
def wasmom():
    h,m,L=_momnight(-.55,.50);B=Bat(h,(5,8),k=.80);b=Bat(m,(100,),k=.80);w=tw(13,2,'wasmom');S_=[sph((0,0,0),.02,flat('spk',(1,.75,.15),1.6),None,seg=8) for _ in range(10)];c=S3(((.9,-3.5,1.5),(.3,.1,1.4)),((.1,-3.3,1.6),(-.02,.1,1.6)),27,focus=at(m),f=2.6)
    def u(k,t,T): B(int(k>.75),T);b(0,T);m.pose((1.2,-.1),(.3,.1),head=(.12,0,0));m.face('happy',0,m.idle(T),'open');m.look(-.6,-.3);h.pose((.3,.1),(1.0,.35),head=(.06,0,0));h.face('neutral',0,1,'shut' if t<w else 'open');h.look(.9,.1);spark(T,(-.02,-.30,1.15),S_);c(ease(k),T)
    return u
def goesup():
    h,m,L=_momnight(-.55,.50);V=(8,20,50,100);B=Bat(h,V,k=1.15,dz=2.3);W_=[tw(13,i,'goesup') for i in(8,9,10)];S_=dust_((.25,-.30,1.3),(-.45,-.05,1.75),40,(1,.42,.02),.020);light((-.8,-1.8,2.3),(-.5,.3,1.6),22,.3,GLOW);c=S3(((-.2,-3.0,1.6),(-.25,.2,1.75)),((-.25,-2.8,1.65),(-.30,.3,1.90)),28,focus=at(h),f=2.)
    def u(k,t,T): S_(T);i=sum(t>=w-.03 for w in W_);B(i,T,t,W_[max(0,i-1)]-.03 if i else None);h.pose((.3,.1),(1.0,.35),head=(-.14,0,0));h.face('shock',0,1,'open');h.look(.1,1.);m.pose((1.2,-.1),(.3,.1),head=(.12,0,0));m.face('happy',0,1,'happy');c(ease(k),T)
    return u
def nomove():
    h,m,L=_momnight(-.60,.35);b=Bat(m,(100,),k=1.15,dz=2.32);light((.9,-2.0,2.4),(.4,.1,1.7),22,.3,GLOW);w=tw(14,7,'nomove');c=S3(((.1,-3.1,1.5),(.2,.1,1.6)),((.35,-2.3,1.6),(.35,.1,1.92)),28,focus=at(m),f=2.4)
    def u(k,t,T): b(0,T,t,w);m.pose((1.2,-.1),(.3,.1),head=(.16,0,0));m.face('sad' if k>.6 else 'happy',0,1,'open');m.look(-.5,-.5);h.pose((.3,.1),(1.0,.35),head=(-.10,0,.2));h.face('neutral',0,1,'open');h.look(.9,.8);c(ease(k),T)
    return u
def how_():
    h=_bedn(1.);light((.9,-2.0,2.2),(0,.2,1.5),26,.3,GLOW);c=S3(((.1,-1.9,1.66),(0,.3,1.68)),((.0,-1.35,1.66),(0,.3,1.70)),28,focus=at(h))
    def u(k,t,T): h.pose((.3,.1),(.3,.1),head=(-.04,0,.14*ease(t*3)));h.face('angry',0,1,'open');h.look(.7,.6);c(k,T)
    return u
def bigbat(v,loc=(0,0,1.5),s=2.2):
    b=Bat(None,(v,),loc,s);b(0,1.);return b
def stick_(s=2.2,loc=(0,-.16,1.5)):
    """the sticker: a printed green battery on paper, one corner is loose. It bends when it is pulled off"""
    W,H_,nx=.80*s,.36*s,30;me=bpy.data.meshes.new('stk');V=[(W*(i/nx-.5),0,H_*(j-.5)) for i in range(nx+1) for j in(0,1)];me.from_pydata(V,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(nx)])
    m=bpy.data.materials.new('stkg');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;K=t.links.new;g=N('ShaderNodeNewGeometry');A=N('ShaderNodeEmission');A.inputs[0].default_value=(.06,.62,.14,1);B=N('ShaderNodeBsdfDiffuse');B.inputs[0].default_value=(.95,.94,.88,1);X=N('ShaderNodeMixShader');O=N('ShaderNodeOutputMaterial');K(g.outputs['Backfacing'],X.inputs[0]);K(A.outputs[0],X.inputs[1]);K(B.outputs[0],X.inputs[2]);K(X.outputs[0],O.inputs[0]);m['rich']=m['fog']=1
    o=w2._obj(me,m,None,loc,(0,0,0));x=[(word(c_,(loc[0]+q*s,loc[1]-.02,loc[2]-.072*s),.235*s,flat('batn',(1,1,1),1.15),None,ext=.002),q*s) for c_,q in(('1',-.20),('0',-.085),('0',.055),('%',.22))];T_=[box((loc[0]+d*W*.47,loc[1]-.012,loc[2]+.14*s),(.16*s,.006,.06*s),flat('tape',(.90,.84,.60),.9),None,0,(0,d*.6,0)) for d in(-1,1)]
    def f(q):
        """q 0..1: how much of it is peeled off, from the right side"""
        a=W*(.5-q);R=.13*s
        for i in range(nx+1):
            px=W*(i/nx-.5);d=max(0,px-a);th=min(pi*.80,d/R);ex=d-th*R;xx=a+R*sin(th)+ex*cos(th) if d>0 else px;yy=-(R*(1-cos(th))+ex*sin(th)) if d>0 else 0
            for j in(0,1): me.vertices[2*i+j].co=(xx,yy,H_*(j-.5))
        me.update();[setattr(w_,'hide_render',a<q_+.07*s) for w_,q_ in x];T_[1].hide_render=q>.02
    return o,f,x,T_
def _stk():
    """mom stands in the dark, her big battery with the sticker over her head"""
    nightroom(1.);m=mama((0,.35,0),0,top=(.50,.22,.30));b=bigbat(2,(0,.0,2.55),1.9);o,f,x,T_=stick_(1.9,(0,-.16,2.55));light((-.6,-2.4,2.9),(0,0,2.2),30,.3,GLOW);h=hand3(None,0,(.93,.64,.45),(.90,.50,.03),1);h.scale=(1.25,)*3;return m,b,o,f,x,T_,h
def touch_():
    """a finger goes to the corner"""
    m,b,o,f,x,T_,h=_stk();w=tw(15,2,'touch_');w2_=tw(15,5,'touch_');c=S3(((.2,-3.6,2.1),(.05,0,2.15)),((.15,-2.9,2.2),(.15,0,2.28)),28,focus=(0,-.2,2.5),f=3.)
    def u(k,t,T): q=up(t,w-.5,.5);p=ease((t-w2_)*1.3)*.34;f(p+.004);h.location=(lerp(2.0,1.02,q)-1.0*p,-.50-.35*p,lerp(1.9,2.36,q));h.rotation_euler=(0,-.35,0);m.pose(*CALM,head=(.14,0,0));m.face('happy',0,1,'shut');c(k,T)
    return u
def sticker_():
    m,b,o,f,x,T_,h=_stk();w=tw(15,11,'sticker_');c=S3(((.15,-2.9,2.2),(.15,0,2.28)),((-.05,-3.3,2.15),(0,0,2.20)),28,focus=(0,-.1,2.5),f=3.)
    def u(k,t,T):
        q=.34+.68*ease(t/max(.35,w+.05));f(min(1.,q));r=max(0,t-w-.05);o.location=(-1.6*r,-.16-.8*r,2.55-2.2*r*r);o.rotation_euler=(0,-2.*r,0);h.location=(1.02-1.0*q+2.2*r,-.85-.2*r,2.36-1.6*r);h.rotation_euler=(0,-.35,0);T_[0].hide_render=q>.95;b(0,T,t,w+.1);m.pose(*CALM,head=(.14,0,0));m.face('happy',0,1,'shut');c(ease(k),T)
    return u
def two_():
    nightroom(.7);m=mama((0,0,0),.0,top=(.50,.22,.30));b=Bat(m,(2,),k=1.35,dz=2.36);light((.8,-2.0,2.1),(0,0,1.6),20,.3,GLOW);R_=light((0,-.7,2.6),(0,0,1.6),0,.3,(1,.08,.05));w=tw(16,4,'two_');c=S3(((.0,-3.0,1.5),(0,0,1.7)),((0,-2.1,1.52),(0,0,1.86)),28,focus=at(m),f=2.4)
    def u(k,t,T): b(0,T,t,w);R_.data.energy=20*max(0,sin(T*11));m.pose((.5,-.1),(.5,-.1),head=(.16,.05,0));m.face('sad',0,m.idle(T),'open');m.look(0,-.5);c(ease(k),T)
    return u
def every_():
    """her light runs over to the children, night after night"""
    nightroom(.9);bed(-.62,.35,1.15,(.90,.50,.05));h=hero((-.62,.55,.30));l=lily((.98,.55,.30),-.1);bed(.98,.35,1.0,(.30,.52,.72));m=mama((.20,-.15,0),0,top=(.50,.22,.30));B=Bat(h,(30,60,100),k=.72);A=Bat(l,(30,60,100),k=.72,dz=2.3);b=Bat(m,(60,30,2),k=.80);s1=dust_((.05,-.3,1.5),(-.55,.2,1.75),26,(1,.42,.02),.018);s2=dust_((.35,-.3,1.5),(.95,.2,1.6),26,(1,.42,.02),.018);light((.2,-2.4,2.2),(.1,0,1.4),38,.3,GLOW);c=S3(((.5,-4.6,1.7),(.15,.2,1.5)),((.15,-3.8,1.6),(.18,.2,1.58)),27,focus=at(m),f=3.)
    def u(k,t,T):
        s1(T);s2(T+.3);i=min(2,int(3*k*1.1));S_=max(.1,t/max(k,.01)/3.3);[q(i,T,t,S_*i if i else None) for q in(B,A,b)];m.pose((1.1,.35),(1.1,.35),head=(.05+.12*k,0,0));m.face('happy' if i<2 else 'sad',0,1,'open')
        for p in(h,l): p.pose((.2,.1),(.2,.1),head=(.14,0,0));p.face('happy',0,1,'shut')
        c(k,T)
    return u
def nevert():
    h=_bedn(1.);light((-.8,-2.0,2.0),(0,.2,1.5),28,.3,GLOW);c=S3(((.1,-2.3,1.62),(0,.3,1.64)),((.0,-1.55,1.64),(0,.3,1.68)),28,focus=at(h),f=1.6)
    def u(k,t,T): h.pose((1.0,-.35),(1.0,-.35),head=(.06,0,0));h.face('cry',0,1,'open');h.tear(T,1);h.look(.2,-.3);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 18 19 20
def pancak():
    H=Home3('day');table(False);m=mama((0,.25,Z));cm=mat('pcake',(.85,.52,.18),.6);[cyl((.02*(-1)**i,-.58,Z+.80+.045*i),.26-.006*(i%3),.04,cm,None,v=26,bev=.012) for i in range(6)];cyl((0,-.58,Z+.775),.36,.02,mat('vilpl',(.90,.90,.92),.3),None,v=26);box((.03,-.60,Z+1.07),(.10,.10,.05),mat('btr',(1,.85,.30),.4),None,.01);light((0,-2.6,2.5),(0,.2,1.3),80,.8,(1,.84,.62));b=Bat(m,(1,),k=1.,dz=2.2);c=S3(((-.4,-3.4,1.75),(0,0,1.45)),((.05,-2.8,1.75),(0,0,1.62)),27,focus=at(m),f=2.8)
    def u(k,t,T): b(0,T);s=.08*sin(T*2.3);m.pose((.9,-.05),(.9,-.05),head=(.06,s,0),lean=(0,s*.6,0));m.face('happy',0,m.idle(T),'open');c(k,T)
    return u
def fell_():
    room((.50,.40,.28),1.);kl(0,0,.6);m=mama((.1,.1,0));b=Bat(m,(1,0),k=1.,dz=2.3);h=hero((-1.15,.35,0),.7);w=tw(18,10,'fell_');c=S3(((.3,-4.3,1.3),(0,0,1.3)),((.05,-3.7,1.0),(0,0,1.05)),26,focus=at(m),f=3.4)
    def u(k,t,T):
        q=max(0,min(1,(t-w)/.42))**2;z=t>w-.25;b(int(z),T,t,w-.25);m.pose((.2+.5*q,.15),(.2+.5*q,.15),1.5*q,1.5*q,head=(.35*q,0,.25*q),lean=(.18*q,0,0),z=(-m.lh+.14)*q);m.face('neutral',0,1,'shut' if z else 'open');b.e.location.z=max(1.85,b.e.location.z);h.pose((.3+.8*q,.3),(.3+.8*q,.3),lean=(.10*q,0,0));h.face('happy' if not z else 'shock',.8*q,1,'open');h.look(.8,-.5*q);c(k,T)
    return u
def _floor(k=.8):
    """mom sits on the kitchen floor, leaning on the cupboard, switched off"""
    room((.50,.40,.28),.85);box((0,1.05,.45),(2.6,.5,.90),mat('sbdk2',(.42,.26,.14),.7),None,.03);[box((d*.62,.79,.45),(1.1,.03,.72),mat('sbdw',(.55,.34,.18),.6),None,.02) for d in(-1,1)];m=mama((0,.42,0));m.sit((.15,.15),(.15,.15),(.36,0,.12),(.03,0,0));m.face('neutral',0,1,'shut');light((-1.2,-2.5,2.4),(0,.2,1.),60*k,.4,GLOW);return m
def msit(m,x=.15,hd=.36): m.sit((x,.30),(x,.30),(hd,0,.10),(.03,0,0))
def lzero():
    m=_floor(.8);l=lily((.95,-.25,0),-.15);b=Bat(m,(0,),k=.9,dz=1.66);b.p=None;b.e.location=(-.10,.3,1.66);R_=light((0,-.6,2.4),(0,.2,1.),0,.3,(1,.08,.05));c=S3(((.5,-3.5,1.3),(.42,0,1.2)),((.48,-2.8,1.3),(.48,0,1.3)),28,focus=at(l),f=2.4);c=shake(c,.008)
    def u(k,t,T): R_.data.energy=26*max(0,sin(T*10));b(0,T);msit(m);a=sin(T*16);l.pose((2.75+.12*a,.05),(2.75-.12*a,.05),head=(-.04,0,0));say(l,'L',T,'cry','open');l.tear(T,1);c(ease(k),T)
    return u
def gaveall():
    m=_floor(.9);h=hero((-.78,-.10,0),.75);b=Bat(None,(0,3,7,10),(.12,.3,1.66),.85);B=Bat(h,(100,60,30,1),k=.85,dz=1.66);S_=dust_((-.55,-.25,1.05),(-.05,.05,1.1),36,(1,.42,.02),.02);W_=[tw(20,8,'gaveall')*x for x in(.45,.75,1.)];c=S3(((.5,-3.7,1.3),(-.2,0,1.15)),((-.1,-2.9,1.3),(-.2,0,1.25)),27,focus=at(h),f=2.8)
    def u(k,t,T): i=sum(t>w for w in W_);S_(T);msit(m,.3);h.sit((.5,.1),(1.25,-.15),(.10,0,0));B.dz=1.55;B(i,T,t,W_[max(0,i-1)] if i else None);B.e.location.z=1.72;b(i,T,t,W_[max(0,i-1)] if i else None);h.face('cry',.2,1,'open');h.tear(T,1);h.look(.8,0);c(k,T)
    return u
def notenough():
    m=_floor(.6);h=hero((-.78,-.10,0),.55);b=Bat(None,(10,),(.12,.3,1.66),.95);light((-.9,-2.0,1.8),(-.6,0,1.1),26,.3,(.7,.82,1));w=tw(20,13,'notenough');c=S3(((-.5,-2.6,1.25),(-.5,0,1.2)),((-.25,-2.2,1.25),(-.35,0,1.25)),28,focus=at(h),f=2.2)
    def u(k,t,T): b(0,T,t,w);msit(m,.3);h.sit((.5,.1),(1.25,-.15),(.22,0,.05));h.face('cry',0,1,'open');h.tear(T,1);h.look(.4,-.4);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 21 - 24: the line of hands
def _row(P_,T,up_=.0,off_=()):
    for i,p in enumerate(P_):
        if i in off_: continue
        p.pose((.30,.58+up_),(.30,.58+up_),z=0)
def lilyh():
    m=_floor(.9);h=hero((-.92,-.15,0),.10);l=lily((-1.84,-.25,0),.25);b=Bat(None,(10,25),(.25,.3,1.62),.85);S_=[sph((0,0,0),.022,flat('spk',(1,.75,.15),1.6),None,seg=8) for _ in range(10)];w=tw(21,4,'lilyh');light((-1.6,-2.4,2.0),(-1.,0,1.2),30,.3,GLOW);c=S3(((-1.3,-4.3,1.3),(-.98,0,1.2)),((-1.1,-3.7,1.3),(-.95,0,1.25)),26,focus=at(l),f=3.)
    def u(k,t,T): z=t>w;b(int(z),T,t,w);msit(m,.3);h.pose((.3,.55),(.55,.35),head=(0,0,.2-.5*z));h.face('cry' if not z else 'shock',0,1,'open');h.look(-.8 if z else .6,-.2);l.pose((.2,.15),(.3+.15*ease(t*2),.75*ease(t*2)),head=(-.05,0,0));l.face('sad',0,1,'open');l.look(.7,.3);l.tear(T,.6);spark(T,(-1.40,-.45,.82),S_) if z else None;c(k,T)
    return u
def greg1():
    daystreet();g=gregg((0,0,0));litup(0,0,1.);b=Bat(g,(1,),k=1.3,dz=2.34);w=tw(21,11,'greg1');c=S3(((.3,-3.3,1.3),(0,0,1.6)),((0,-2.5,1.45),(0,0,1.85)),28,focus=at(g),f=2.4)
    def u(k,t,T): b(0,T,t,w);g.pose((.3,.2),(.3,.2),head=(-.08*ease(t*2),0,0));g.face('sad',0,g.idle(T),'open');g.look(0,.9 if k<.7 else .1);c(ease(k),T)
    return u
def takeit():
    m=_floor(.8);h=hero((-.62,-.15,0),-.3);l=lily((.95,.15,0),-.4);g=gregg((-1.52,-.30,0),.55);b=Bat(g,(1,),k=.9);light((-1.5,-2.4,2.0),(-1.2,0,1.4),42,.3,GLOW);c=S3(((-1.1,-3.1,1.45),(-1.15,0,1.45)),((-1.2,-2.5,1.5),(-1.22,0,1.55)),28,focus=at(g),f=2.4)
    def u(k,t,T): b(0,T);msit(m);e=ease(t*2);g.pose((.2,.1),(.4+.3*e,.45*e),head=(.02,0,0));say(g,'G',T,'happy','open');g.look(.6,0);g.tear(T,.5);h.pose((.55*e+.2,.45*e),(.5,.3),head=(0,0,-.2));h.face('cry',0,1,'open');h.look(-.7,0);h.tear(T,.8);l.pose(*CALM);l.face('sad',0,1,'open');c(k,T)
    return u
LINE_=lambda n,x0,y0,dx,dy:[(one_(i*3+1) if i%4 else prof((0,0,0)),(x0+dx*i,y0+dy*i)) for i in range(n)]
def _chain(n=9,z=0):
    """a line of people hand in hand that runs down the street"""
    X=[prof((0,0,0))]+[one_((1,2,6,3,5,7,0,1,2,6,3,5)[i%12]) for i in range(n-1)];
    for i,p in enumerate(X): p.r.location=(-1.25+1.02*i*.72 if 0 else .95*sin(i*1.05)*.9,-.6+1.05*i,0)
    return X
def street_():
    """all the people of the street stand in a line, hand in hand"""
    daystreet();P_=[prof((-1.45,0,0),.0),one_(1,(-.50,0,0)),one_(6,(.46,0,0)),rosa3((1.40,0,0))];Q=[one_(i,((i%5-2)*.95+(.3 if i>4 else 0),2.2+1.7*(i//5),0),0) for i in range(10)];litup(0,0,1.4);S_=[Bat(p,(v,),k=.72) for p,v in zip(P_,(22,64,80,35))];w=tw(23,2,'street_');c=S3(((-1.8,-3.6,1.5),(-1.2,0,1.35)),((.0,-5.0,2.3),(0,1.,1.5)),25,focus=at(P_[1]),f=4.)
    def u(k,t,T):
        for i,p in enumerate(P_): e=ease((t-.18*i)*2.5);p.pose((.25,.60*e),(.25,.60*e),z=.03*abs(sin(T*5+i))*e);p.face('happy',0,1,'open');S_[i](0,T)
        for i,p in enumerate(Q): e=ease((t-w*.6-.05*i)*2.5);p.pose((.25,.60*e),(.25,.60*e));p.face('happy',0,1,'happy' if i%3==0 else 'open')
        c(ease(k),T)
    return u
def count_():
    """mom's battery climbs; the children do the six seven"""
    m=_floor(1.1);V=(25,40,50,60,67);b=Bat(None,V,(0,.3,2.02),1.45);W_=[tw(23,i,'count_') for i in(7,8,9,10)];h=hero((-.95,-.20,0),.15);g=gregg((.95,-.20,0),-.15);R_=light((0,-.8,2.6),(0,.2,1.5),10,.3,(.3,1,.4));c=S3(((.2,-4.3,1.4),(0,0,1.45)),((0,-3.5,1.4),(0,0,1.52)),27,focus=at(h),f=3.4)
    def u(k,t,T):
        i=sum(t>=w-.03 for w in W_);b(i,T,t,W_[max(0,i-1)]-.03 if i else None);R_.data.energy=8+5*i;msit(m);z=i>=4;q=sin(T*11)
        for j,p in enumerate((h,g)): p.pose((1.15+.45*q,-.05),(1.15-.45*q,-.05),z=.05*abs(q)) if z else p.pose((.9,.5),(.9,.5),lean=(.05,0,0));p.face('joy' if z else 'shock',.6*z,1,'open');p.look((.6,-.6)[j]*(not z),.8*(not z))
        c(ease(k),T)
    return u
def lineend():
    """along the whole line, to the last man"""
    daystreet();P_=[one_((1,6,2,5,3)[i],(-3.9+.95*i,0,0)) for i in range(5)];f=finn((1.05,0,0),-.15);litup(.4,0,1.2);light((1.,-2.0,2.2),(1.05,0,1.5),22,.3,GLOW);b=Bat(f,(99,),k=1.1);w=tw(24,9,'lineend');c=S3(((-2.3,-3.3,1.4),(-2.2,0,1.4)),((.95,-2.9,1.45),(1.0,0,1.68)),27,focus=lambda:(lib.S.camera.location.x,-.2,1.5),f=3.)
    def u(k,t,T):
        for i,p in enumerate(P_): p.pose((.25,.60),(.25,.60),head=(0,0,.35*ease(k*2-.2)));p.face('shock' if k>.5 else 'happy',0,1,'open');p.look(.7,0)
        b(0,T,t,w,on=back((t-w+.1)/.25) if t>w-.1 else 0);f.pose((.25,.60),(.2,.1),head=(.02,0,0));f.face('neutral' if t<w else 'happy',0,f.idle(T),'open');c(ease(k*1.25),T)
    return u
def n99():
    daystreet();p=one_(3,(-.95,0,0));f=finn((0,0,0),0);litup(0,0,1.);b=Bat(f,(99,),k=1.1);c=S3(((.2,-2.9,1.45),(0,0,1.6)),((0,-2.3,1.5),(0,0,1.72)),28,focus=at(f),f=2.)
    def u(k,t,T): b(0,T);p.pose((.25,.6),(.25,.6));p.face('shock',0,1,'open');p.look(.8,0);f.pose((.25,.60),(.2,.1),head=(.0,.03*sin(T*4),0));say(f,'F',T,'happy','open');c(k,T)
    return u
def flash_():
    """the charge runs as light from hand to hand"""
    daystreet();P_=[prof((-2.75,0,0)),one_(1,(-1.80,0,0)),one_(6,(-.85,0,0)),one_(3,(.10,0,0)),finn((1.10,0,0))];litup(0,0,1.);o=sph((0,0,0),.15,flat('chg',(1,.80,.25),2.2),None,seg=20);o.visible_shadow=False;L=light((0,-.5,1.),(0,0,1.),9,.2,GLOW);tr=[sph((0,0,0),.10-.012*i,flat('chg',(1,.80,.25),2.2),None,seg=14) for i in range(6)];b=Bat(P_[-1],(99,50,9),k=.9);c=S3(((.9,-4.3,1.3),(.6,0,1.35)),((-1.5,-4.0,1.35),(-1.4,0,1.35)),26,focus=(0,-.2,1.3),f=3.4)
    def pt(s): x=1.10-4.4*s;return(x,-.38,.92+.16*abs(sin((x-1.1)*pi/.95)))
    def u(k,t,T):
        s=ease(k*1.05);o.location=pt(s);L.location=pt(s);L.location.y=-.9;[setattr(a,'location',pt(max(0,s-.022*(i+1)))) for i,a in enumerate(tr)];b(min(2,int(3*k)),T)
        for i,p in enumerate(P_): h_=abs(p.r.location.x-o.location.x)<.6;p.pose((.25,.60),(.25,.60),z=.07*h_);p.face('joy' if p.r.location.x>o.location.x-.5 else 'shock',0,1,'open')
        c(ease(k),T)
    return u
# ------------------------------------------------------------------ 26 27
def opens():
    m=_floor(1.1);b=Bat(None,(67,100),(0,.3,1.72),1.1);L=light((0,-1.2,2.2),(0,.3,1.1),10,.3,GLOW);M_=Motes((0,-.3,1.3),(3,1.4,2),50);w=tw(26,2,'opens');c=S3(((.2,-3.0,1.2),(0,.3,1.15)),((0,-2.0,1.2),(0,.3,1.25)),28,focus=lambda:(0,.15,1.1),f=2.)
    def u(k,t,T): M_(T);b(1,T,t,.05);e=up(t,w-.1,.5);L.data.energy=8+24*e;m.sit((.15,.15),(.15,.15),(.36*(1-e),0,.12*(1-e)),(0,0,0));m.face('happy' if e>.6 else 'neutral',0,1 if e>.8 else .6,'shut' if e<.3 else 'open');m.look(0,0);c(ease(k),T)
    return u
def looksall():
    """all faces look down at her"""
    room((.50,.40,.28),.9);kl(0,0,.9);X=[hero((-.52,-.05,0),.1),lily((.02,-.50,0)),gregg((.56,-.05,0),-.1),finn((-1.30,.5,0),.2),prof((1.30,.5,0),-.2),one_(1,(-.45,.85,0)),one_(6,(.48,.85,0))];light((0,-2.4,1.6),(0,0,1.4),40,.4,GLOW);w=tw(26,13,'looksall');c=S3(((-.5,-3.3,.85),(-.1,0,1.3)),((.3,-3.2,.85),(.1,0,1.38)),27,focus=at(X[0]),f=3.4)
    def u(k,t,T):
        for i,p in enumerate(X): p.pose((.9,-.25) if i<3 else (.3,.15),(.9,-.25) if i<3 else (.3,.15),head=(.10,.05*sin(T*2+i),0),lean=(.05,0,0));p.face('cry' if i<2 else 'happy' if i<4 else 'shock',0,p.idle(T+i),'open');p.look(0,-.4)
        X[0].tear(T,.9);X[1].tear(T+.3,.9);c(k,T)
    return u
def breakf_():
    m=_floor(1.1);b=Bat(None,(100,),(0,.3,1.72),.9);L=light((0,-1.6,1.9),(0,.3,1.1),26,.3,GLOW);c=S3(((.1,-2.3,1.2),(0,.3,1.22)),((0,-1.8,1.2),(0,.3,1.22)),28,focus=lambda:(0,.15,1.15),f=2.)
    def u(k,t,T): b(0,T);m.sit((.9,.35),(.9,.35),(-.02,.10*sin(T*5),0));say(m,'M',T,'happy','open');m.look(.5*sin(T*3),.1);c(k,T)
    return u
# ------------------------------------------------------------------ 28 29
def nowev():
    """now it is the other way round"""
    nightroom(1.);bed(.45,.25,1.35,(.62,.16,.24));m=mama((.45,.45,.30),0,top=(.50,.22,.30));h=hero((-.62,-.10,0),.75);b=Bat(m,(30,60,100),k=.85);B=Bat(h,(90,70,50),k=.80);S_=dust_((-.40,-.35,1.3),(.35,.0,1.72),36,(1,.42,.02),.018);light((-.4,-2.2,2.1),(0,.1,1.4),36,.3,GLOW);W_=[tw(28,5,'nowev'),tw(28,7,'nowev')+.2];c=S3(((-.7,-4.0,1.5),(0,.1,1.4)),((.05,-3.2,1.6),(0,.1,1.6)),27,focus=at(h),f=2.8)
    def u(k,t,T): i=sum(t>w for w in W_);S_(T);b(i,T,t,W_[max(0,i-1)] if i else None);B(i,T,t,W_[max(0,i-1)] if i else None);m.pose((.8,.35),(.3,.1),head=(.10,0,0));m.face('happy',0,1,'shut');h.pose((.3,.1),(1.2,-.1),head=(.06,0,0));h.face('happy',0,h.idle(T),'open');h.look(.7,0);c(ease(k),T)
    return u
def lookm():
    daystreet();h=hero((0,0,0));litup();b=Bat(h,(67,),k=.85);w=tw(29,6,'lookm');c=S3(((.3,-2.8,1.45),(0,0,1.55)),((.0,-2.2,1.5),(0,0,1.64)),28,focus=at(h),f=2.)
    def u(k,t,T): b(0,T);e=ease(t*3);h.pose((.2,.1),(1.45*e,-.12),head=(.02,0,0));h.face('neutral',0,h.idle(T),'open');h.look(0,0);c(ease(k),T)
    return u
def reall():
    daystreet();m=mama((0,0,0));litup(0,0,1.1);b=Bat(m,(100,),k=1.25,dz=2.34);w=tw(29,12,'reall');c=S3(((-.2,-3.4,1.3),(0,0,1.6)),((.0,-2.8,1.4),(0,0,1.82)),28,focus=at(m),f=2.6)
    def u(k,t,T): b(0,T,t,w);m.pose((1.0,-.25),(1.0,-.25),head=(.03,.05*sin(T*2),0));m.face('happy',0,m.idle(T),'open');c(ease(k),T)
    return u
def lastst():
    """the corner of the battery is loose ..."""
    daystreet();m=mama((0,.30,0));litup(0,0,1.);b=bigbat(2,(0,.0,2.52),1.75);o,f,x,T_=stick_(1.75,(0,-.14,2.52));w=tw(29,18,'lastst');c=S3(((0,-4.1,1.7),(0,0,1.92)),((0,-3.2,1.95),(0,0,2.12)),28,focus=(0,-.1,2.4),f=5.)
    def u(k,t,T): f(.004+.30*ease((t-w+.1)*1.4)+.02*sin(T*5)*(t>w));m.pose((.6,.3),(.6,.3),head=(-.03,0,0));m.face('happy',0,m.idle(T),'open');m.look(0,.5 if t>w else 0);c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
