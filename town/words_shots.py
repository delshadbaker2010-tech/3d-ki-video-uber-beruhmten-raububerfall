"""shots of "words": a number over every head, the scream of old Finn, the bus in the evening"""
from jars_shots import *
from jars_shots import _wrap
import w3
KEEP=STILL=()
SH=[(0,0,'flyw'),(0,7,'hundred_'),(1,0,'gone1'),(1,6,'silent0'),(2,0,'louder'),(3,0,'mompts'),(3,7,'homew'),(4,0,'gregbed'),(4,6,'brekf'),(5,0,'gregbro'),(6,0,'gsilent'),(6,7,'bestb'),(7,0,'saveg'),(7,10,'nobodyd'),(7,14,'finnst'),(8,0,'nohello'),(8,8,'tenyr'),(8,11,'rude_'),(9,0,'sawnum'),(9,5,'bignum'),(9,10,'whatfor'),(10,0,'showph'),(10,7,'photog'),(11,0,'friday'),(11,3,'twoleft'),(12,0,'sixsev'),(13,0,'lilyrun'),(13,9,'duckst'),(14,0,'truckc'),(14,6,'isaw'),(14,12,'nothing_'),(15,0,'gzero'),(15,3,'izero'),(15,6,'toofast'),(16,0,'stop_'),(17,0,'oneword'),(17,4,'frozen'),(17,8,'tstop'),(18,0,'safe_'),(18,3,'lookup'),(18,9,'zero_'),(19,0,'busc'),(19,7,'getout'),(19,14,'daught'),(20,0,'facing'),(20,9,'silent_'),(21,0,'shethink'),(21,11,'turns'),(22,0,'waitl'),(23,0,'lgive'),(23,6,'mgive'),(23,9,'tgive'),(24,0,'gnoth'),(24,5,'gpizza'),(25,0,'hello_'),(25,2,'missed'),(26,0,'allnight'),(26,4,'notrude'),(27,0,'youhave'),(27,3,'lastone')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/words/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
# ------------------------------------------------------------------ things
NB=lambda:flat('numb',(.16,.62,1),1.25)
NR=lambda:flat('numr',(1,.05,.03),1.25)
NG=lambda:flat('numg',(1,.52,.05),1.3)
class Num:
    """the number over a head; set(i) shows value i, with a small jump at every change"""
    def __init__(s,vals,p=None,loc=(0,0,0),k=.36,dz=2.08,gold=False,yaw=0,plate=True):
        s.p=p;s.dz=dz+.11+.25*(k-.36);s.e=emp(loc,None,(0,0,yaw));s.i=-1;s.t=-9;s.O=[word(str(v),(0,0,0),k,NR() if str(v)=='0' else NG() if gold else NB(),s.e,ext=.012) for v in vals]
        s.B=[]
        for v in vals:
            n=sum(.34 if c in ',. ' else .62 for c in str(v));b=box((0,.035,0),(k*(n+.45),.03,k*.98),flat('nump',(.012,.016,.035),1.),s.e,.014);s.B.append(b);b.hide_render=not plate
        s.pl=plate
        for o in s.O+s.B: o.visible_shadow=False
        s.at=[-9]*len(vals)
    def __call__(s,i,t=0,when=None,bob=0):
        i=max(0,min(len(s.O)-1,int(i)));[setattr(o,'hide_render',j!=i) for j,o in enumerate(s.O)];[setattr(o,'hide_render',j!=i or not s.pl) for j,o in enumerate(s.B)]
        if s.p is not None: r=s.p.r;s.e.location=(r.location.x,r.location.y,r.location.z+s.dz*r.scale.x+bob)
        q=1+.45*max(0,1-abs(t-when)/.16) if when is not None and t>=when else 1;s.e.scale=(q,)*3
def mute(p,T,mood='shock',a=1.):
    """the mouth talks, but no sound comes"""
    p.face(mood,a*(.25+.6*abs(sin(T*13))*(.5+.5*sin(T*4.3))),1,'open')
def anna(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.,**dict(dict(skin=(.90,.62,.46),top=(.78,.12,.10),skirt=(.20,.16,.30),pants=(.90,.62,.46),shoes=(.80,.78,.74),hair=(.90,.62,.20),cut='long',girl=True,iris=(.16,.30,.45)),**k))
def truck(loc,rz=0,s=1.):
    """a big truck, the front looks to -y"""
    e=emp(loc,None,(0,0,rz));e.scale=(s,)*3;r=mat('trkr',(.80,.07,.04),.35);w=mat('trkw',(.90,.88,.84),.6);k=mat('ktx',INK);c=mat('chrm',(.80,.80,.82),.15,1)
    box((0,0,1.35),(1.9,1.5,2.1),r,e,.10);box((0,3.0,1.65),(2.1,4.2,2.7),w,e,.05);box((0,-.76,1.72),(1.62,.05,.74),mat('trkg',(.10,.16,.22),.05),e,.02);box((0,-.80,.86),(1.25,.08,.52),k,e,.02);[box((0,-.85,.68+.12*i),(1.20,.03,.035),c,e,0) for i in range(4)];box((0,-.86,.42),(2.0,.20,.26),c,e,.04)
    [sph((d*.74,-.80,.78),(.15,.08,.15),mat('trkl',(1,.92,.70),.3,emit=5.),e,seg=18) for d in(-1,1)];[cyl((d*.92,y,.40),.40,.26,mat('tyr',(.03,.03,.035),.9),e,(0,pi/2,0),26) for d in(-1,1) for y in(-.15,2.,4.2)];[cyl((d*1.06,y,.40),.18,.03,c,e,(0,pi/2,0),18) for d in(-1,1) for y in(-.15,2.,4.2)];[cyl((d*.80,.60,2.6),.06,.9,c,e,v=12) for d in(-1,1)];[cyl((d*.45,-.45,2.45),.05,.10,mat('numr2',(1,.45,.05),.5,emit=2.),e,v=12) for d in(-1,0,1)]
    return e
def bus(loc,rz=0):
    """an old town bus, its long side with the door looks to -y"""
    e=emp(loc,None,(0,0,rz));b=mat('busb',(.95,.52,.06),.4);w=mat('busw',(.92,.88,.80),.5);g=mat('busg',(1,.62,.26),.2,emit=.62);k=mat('ktx',INK);box((0,1.1,1.0),(7.0,2.0,1.3),b,e,.14);box((0,1.1,1.95),(7.0,1.96,1.1),w,e,.16);[box((x,.11,1.95),(.95,.05,.72),g,e,.02) for x in(-2.75,-1.6,1.6,2.75)];box((0,.09,1.38),(1.24,.06,2.12),k,e,.02);box((0,.06,1.38),(1.10,.06,1.98),g,e,.01)
    [cyl((x,.18,.42),.42,.28,mat('tyr',(.03,.03,.035),.9),e,(pi/2,0,0),26) for x in(-2.3,2.3)];box((0,.06,2.66),(1.5,.06,.36),k,e,.02);word('BUS 67',(0,.01,2.66),.27,NG(),e,ext=.01);box((0,-.05,.28),(1.2,.35,.10),mat('chrm',(.80,.80,.82),.15,1),e,.02);return e
def bench(x=0,y=0,rz=0): e=emp((x,y,0),None,(0,0,rz));m=mat('sbdq',(.45,.20,.08),.6);[box((0,-.14+.15*i,.47),(1.9,.12,.06),m,e,.01) for i in range(3)];[box((0,.26,.72+.17*i),(1.9,.05,.13),m,e,.01) for i in range(2)];[box((d*.80,.04,.23),(.08,.44,.46),mat('lpo',(.06,.06,.07),.35,.6),e,.01) for d in(-1,1)];return e
def litup(x=0,y=0,e=1.): light((x-1.6,y-2.6,2.4),(x,y,1.3),60*e,.5,(1,.82,.55))
def onbench(p,T,a=0): p.sit((.55,-.1),(.55,-.1),(.10,a,0))
def bsit(x=0,y=0): p=finn((x,y-.16,0));return p
class Wave:
    """rings of sound that fly away from a mouth"""
    def __init__(s,loc,n=5,ax=(pi/2,0,0)): s.R=[tor(loc,1.,.030,flat('wavr',(1,.80,.40),1.6),None,ax) for _ in range(n)];[setattr(o,'visible_shadow',False) for o in s.R]
    def __call__(s,t,v=7.,gap=.09):
        for i,o in enumerate(s.R): q=(t-gap*i);o.hide_render=q<=0;r=max(.001,.15+v*q);o.scale=(r,r,r*.5)
def evening():
    """the bus stop in the evening"""
    s=night(0);b=bus((0,1.0,0));light((0,-.1,2.8),(0,-.8,1.0),40,.6,(1,.74,.40));return s,b
def shake(c,a):
    def f(k,T): c(k,T);o=lib.S.camera;o.location.x+=a*sin(T*71);o.location.z+=a*sin(T*59+1)
    return f
# ------------------------------------------------------------------ 0 1 2
def flyw():
    daystreet();X=[];V=(100,74,51,100,12,88,36,97,5,63)
    for i in range(10): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.6*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);X.append((p,Num((V[i],),p,k=.42)))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.9,2.6),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,(p,n) in enumerate(X): p.walk(T+i*.3,1.1,.45);p.face('happy',.5*abs(sin(T*9+i)),1,'open');p.r.location.y=p.x0.y+(.7 if p.rz else -.7)*T;n(0)
        c(ease(k),T)
    return u
def hundred_():
    daystreet();h=hero((0,0,0));litup();n=Num((100,),h,k=.55,dz=2.02);c=S3(((.5,-3.5,1.3),(0,0,1.5)),((.05,-2.7,1.45),(0,0,1.62)),27,focus=at(h))
    def u(k,t,T): a=ease(t*4);h.pose((.2,.15),(.3,.1+2.3*a),head=(-.05,.06*sin(T*4),0));h.face('happy',.0,1,'open');h.look(.1,.9);n(0,t,.05);c(k,T)
    return u
def gone1():
    daystreet();h=hero((-.25,0,0),.15);g=gregg((.85,.5,0),-.35);litup();W_=[tw(1,i,'gone1') for i in range(6)];n=Num([100-i for i in range(7)],h,k=.50,dz=2.02);c=S3(((-.4,-3.1,1.4),(.05,0,1.55)),((-.1,-2.3,1.5),(0,0,1.62)),27,focus=at(h))
    def u(k,t,T):
        i=sum(t>=w for w in W_);h.pose((.8,.35+.15*sin(T*9)),(.8,.35-.15*sin(T*9)),head=(0,.08*sin(T*5),0));say(h,'K',T,'happy','open');g.pose(*CALM);g.face('happy',0,g.idle(T),'open');n(i,t,W_[max(0,i-1)]);c(k,T)
    return u
def silent0():
    daystreet();p=one_(1,(0,0,0));litup();w=tw(1,7,'silent0');n=Num((1,0),p,k=.6,dz=2.02);c=S3(((.3,-2.8,1.45),(0,0,1.55)),((0,-1.9,1.5),(0,0,1.62)),28,focus=at(p))
    def u(k,t,T):
        z=t>w;n(int(z),t,w);p.pose((.9,.3) if z else (.4,.3),(1.2+.5*sin(T*9),-.1) if z else (.4,.3),head=(0,.14*sin(T*7)*z,0));mute(p,T,'shock' if z else 'happy');c(ease(k),T)
    return u
def louder():
    daystreet();p=one_(6,(0,0,0));litup();w=tw(2,5,'louder');n=Num((90,70,40,15,0),p,k=.6,dz=2.02);v=Wave((0,-.45,1.45),4);c=S3(((-.3,-3.0,1.1),(0,0,1.5)),((.05,-2.2,1.2),(0,0,1.62)),27,focus=at(p));c2=shake(c,.02)
    def u(k,t,T):
        on=t>.35;i=max(0,int((t-.5)/.28)+1) if t>.5 else 0;i=min(4,i);n(i,t,.5+.28*(i-1) if i else None);p.pose((.4,1.9),(.4,1.9),head=(-.18,.03*sin(T*40),0),lean=(-.08,0,0));p.face('angry' if on else 'neutral',1. if on and i<4 else 0,1,'shut' if on and i<4 else 'open');v((t-.45)%.7 if on and i<4 else 0,4.);(c2 if on and i<4 else c)(k,T)
    return u
# ------------------------------------------------------------------ 3 4 5 6
def mompts():
    room();kl(0,0,.7);m=mama((-.55,0,0),.35);h=hero((.70,.05,0),-.5);n=Num((98,),m,k=.34);n2=Num((61,),h,k=.34);S_=emp((.05,-.62,0));box((0,0,.10),(.34,.60,.12),mat('tred',(.75,.1,.06),.6),S_,.05,(0,0,.5));box((.36,.1,.08),(.30,.5,.10),mat('clob2',(.2,.35,.7),.9),S_,.04,(.1,0,-.6));box((-.28,.2,.07),(.3,.3,.08),mat('cloj',(.90,.50,.03),.9),S_,.03,(0,.1,.9));c=S3(((.3,-4.1,1.5),(0,0,1.15)),((.05,-3.3,1.4),(0,0,1.25)),27,focus=at(m),f=3.)
    def u(k,t,T): j=int(t*3)%2;m.pose((.9,-.4),(1.15-.5*j,-.25+.1*sin(T*16)),head=(.10,.10,0),z=.02*abs(sin(T*9)));m.face('angry',0,1,'open');m.look(.6,-.4);h.pose((.3,.2),(.3,.2),head=(.18,.1*sin(T*3),0));h.face('sad',0,h.idle(T),'open');h.look(-.4,-.6);n(0);n2(0);c(k,T)
    return u
def homew():
    klass('HOMEWORK',1.95,.34);p=prof((-.72,.25,0),.25);w=tw(3,13,'homew');n=Num((100,99),p,k=.36);P_=[gregg((.92,-.35,0),pi-.3)];c=S3(((.6,-4.1,1.7),(.1,.5,1.55)),((-.25,-3.0,1.75),(-.25,.6,1.66)),27,focus=at(p),f=3.)
    def u(k,t,T):
        b=t>w;n(int(b),t,w);p.pose((.1,.1),(.5,2.2+.1*sin(T*9)),head=(0,.08*sin(T*5),0));p.face('joy',.6*b*abs(sin((t-w)*9)),1,'open');e=ease((t-w-.1)*4)
        for i,q in enumerate(P_): q.pose((.1+1.5*e,-.4*e),(.1+1.5*e,-.4*e),head=(.35*e,0,0))
        c(ease(k),T)
    return u
def gregbed():
    room((.24,.34,.50),.9);bed(0,.25,1.7,(.12,.46,.24));g=gregg((0,.45,.30));light((1.4,-2.2,2.6),(0,.2,1.2),60,.5,(1,.84,.6));n=Num((100,),g,k=.55,dz=1.98);w=tw(4,4,'gregbed');c=S3(((.5,-4.0,1.7),(0,.2,1.35)),((.05,-3.0,1.6),(0,.3,1.55)),27,focus=at(g),f=2.6)
    def u(k,t,T): e=back(t/.35);g.pose((.3,.3+2.1*e),(.3,.3+2.1*e),head=(-.10,.10*sin(T*5),0),z=.04*abs(sin(T*7)));g.face('joy',.6*abs(sin(T*15)),1,'open');n(0,t,w);c(ease(k),T)
    return u
def _brek():
    """breakfast: Greg in the middle, a mountain of pizza"""
    H=Home3('night');table(False);g=gregg((.10,.20,Z));h=hero((-.72,.22,Z),.2);l=lily((.92,.22,Z),-.2);pz((.05,-.62,Z+.77),.85);light((0,-2.6,2.5),(0,.2,1.3),85,.8,(1,.84,.62));return g,h,l
def brekf():
    g,h,l=_brek();w=tw(4,10,'brekf');V=(52,31,17,9,3);n=Num(V,g,k=.50,dz=1.98);a=w/4.;c=S3(((-.5,-3.9,1.8),(.05,0,1.5)),((.1,-2.9,1.75),(.1,0,1.62)),27,focus=at(g),f=3.)
    def u(k,t,T): i=min(4,int(t/a));n(i,t,a*i);g.pose((1.1+.3*sin(T*15),.2),(1.1-.3*sin(T*15),.2),head=(0,.16*sin(T*9),0));g.face('joy',.7*abs(sin(T*17)),1,'open');[(p.pose((.8,-.1),(.8,-.1),head=(.05,0,(.35,-.35)[j])),p.face('neutral',0,.5,'open'),p.look((.8,-.8)[j],0)) for j,p in enumerate((h,l))];c(ease(k),T)
    return u
def gregbro():
    g,h,l=_brek();W_=[tw(5,i,'gregbro') for i in range(3)];n=Num((3,2,1,0),g,k=.62,dz=1.98);c=S3(((.15,-2.6,1.75),(.10,0,1.58)),((.10,-1.9,1.75),(.10,0,1.62)),28,focus=at(g),f=2.)
    def u(k,t,T): i=sum(t>=w+.04 for w in W_);n(i,t,W_[max(0,i-1)]+.04 if i else None);g.pose((.9,.5),(.9,.5),head=(-.04,.06*sin(T*9),0));say(g,'G',T,'joy' if i<3 else 'shock','open');c(k,T)
    return u
def gsilent():
    g,h,l=_brek();n=Num((0,),g,k=.62,dz=1.98);w=tw(6,3,'gsilent');c=S3(((-.15,-2.0,1.75),(.10,0,1.60)),((.10,-2.7,1.75),(.10,0,1.56)),28,focus=at(g),f=2.)
    def u(k,t,T):
        n(0);s=t>w-.1
        if s: g.pose((1.3+.6*sin(T*14),.3),(1.3-.6*sin(T*14),.3),head=(0,.2*sin(T*9),0));mute(g,T,'angry')
        else: g.pose((.5,.3),(.5,.3),head=(.05,0,0));g.face('shock',.5,1,'open',1.1)
        c(k,T)
    return u
def bestb():
    g,h,l=_brek();s=pslice();s.parent=h.f;n=Num((0,),g,k=.45,dz=1.98);light((-.9,-1.6,2.2),(-.7,.2,1.5),18,.3,(1,.84,.6));c=S3(((-.3,-2.9,1.7),(-.45,0,1.5)),((-.62,-2.0,1.7),(-.55,0,1.53)),28,focus=at(h),f=2.)
    def u(k,t,T): b=abs(sin(T*8));h.pose((1.15,-.25),(1.15,-.25),head=(-.08+.05*b,.10*sin(T*3),0));h.face('joy',.4*b,1,'happy');s.location=(0,-.06,-.25);s.rotation_euler=(0,pi,0);s.scale=(.7,)*3;n(0);g.pose((1.3+.6*sin(T*12),.3),(1.3-.6*sin(T*12),.3));mute(g,T,'angry');c(k,T)
    return u
# ------------------------------------------------------------------ 7 8
def saveg():
    daystreet();a=rosa3((-.75,0,0),.5);b=one_(1,(.75,0,0),-.5);litup();na=Num((80,60),a,k=.42);nb=Num((15,35),b,k=.42);f_=Num(('20',),None,(0,0,0),.34,gold=True,plate=False);w=tw(7,6,'saveg');c=S3(((.3,-4.3,1.4),(0,0,1.45)),((0,-3.4,1.5),(0,0,1.6)),27,focus=at(a),f=2.6)
    def u(k,t,T):
        q=max(0,min(1,(t-w+.1)/.6));na(int(q>0),t,w-.1);nb(int(q>=1),t,w+.5);e=ease(q);f_.O[0].hide_render=not(0<q<1);f_.e.location=(lerp(-.75,.75,e),-.1,2.0+.55*sin(pi*q));a.pose((.2,.1),(1.3*ease(t*2),-.1),head=(0,0,.1));a.face('happy',0,1,'open');a.look(.7,.2);b.pose((.2,.2+1.8*(q>=1)),(.2,.2+1.8*(q>=1)));b.face('joy' if q>=1 else 'happy',0,1,'happy' if q>=1 else 'open');c(k,T)
    return u
def nobodyd():
    daystreet();X=[(one_(i*3+2,(-1.35+.9*i,.5*(i%2),0),(.5,-.5)[i%2])) for i in range(4)];N_=[Num([90-i*20-j*3 for j in range(5)],p,k=.38) for i,p in enumerate(X)];litup();c=S3(((-1.0,-4.4,1.3),(-.2,0,1.5)),((.6,-3.8,1.4),(.1,0,1.5)),26,focus=(0,0,1.4),f=3.)
    def u(k,t,T):
        for i,(p,n) in enumerate(zip(X,N_)): j=int((t+.1*i)/.24);n(min(4,j),t,.24*j-.1*i);p.pose((.9+.4*sin(T*11+i),.2),(.9-.4*sin(T*11+i),.2),head=(0,.1*sin(T*7+i),0));p.face('joy',.8*abs(sin(T*14+i)),1,'open')
        c(k,T)
    return u
def finnst():
    daystreet();bench(0,.4);p=bsit(0,.55);light((-1.5,-1.8,2.2),(0,.3,1.1),45,.5,(1,.78,.5));c=S3(((.5,-3.9,1.1),(0,.3,1.05)),((.1,-2.6,1.15),(0,.3,1.12)),27,focus=at(p),f=2.)
    def u(k,t,T): onbench(p,T);p.face('neutral',0,p.idle(T),'open');p.look(.3*sin(T),0);c(ease(k),T)
    return u
def nohello():
    daystreet();bench(.55,.5);p=bsit(.55,.65);h=hero((-.95,-.1,0),.75);light((-1.5,-2.2,2.4),(0,.3,1.2),60,.5,(1,.82,.55));Q=[Num((s_,),None,(.45,.35,z),.24) for s_,z in(('NO HELLO',2.26),('NO THANK YOU',1.92))];a,b=tw(8,3,'nohello'),tw(8,5,'nohello');c=S3(((-.3,-4.6,1.4),(0,.1,1.25)),((.1,-3.6,1.45),(.05,.1,1.35)),27,focus=at(p),f=3.)
    def u(k,t,T):
        h.pose((.2,.1),(.3,2.2+.35*sin(T*11)),head=(0,0,0),z=.03*abs(sin(T*8)));h.face('happy',0,1,'open');h.look(.7,0);onbench(p,T);p.face('neutral',0,p.idle(T),'open');p.look(-.4,0)
        for o,w in zip(Q,(a,b)): o(0);o.e.scale=(max(.001,back((t-w)/.2)),)*3
        c(k,T)
    return u
def tenyr():
    """ten years: the year changes, he stays"""
    daystreet();bench(0,.4);p=bsit(0,.55);light((-1.5,-1.8,2.2),(0,.3,1.1),45,.5,(1,.78,.5));n=Num(['YEAR %d'%i for i in(1,2,4,6,8,10)],None,(0,.5,2.0),.34,gold=True);sn=[sph((-.8+.2*i,.35,.52),(.13,.10,.05),mat('snw',(.95,.97,1),.9),None,seg=10) for i in range(9)];c=S3(((-.1,-3.6,1.3),(0,.3,1.25)),((.1,-3.2,1.3),(0,.3,1.30)),27,focus=at(p),f=2.6);S_=max(.5,tw(8,11,'tenyr')-.25)
    def u(k,t,T): i=min(5,int(6*t/S_));n(i,t,S_*i/6);[setattr(o,'hide_render',i not in(1,3)) for o in sn];onbench(p,T,(0,.08,-.06,.1,-.05,0)[i]);p.face('neutral',0,1,'open');p.look((0,.5,-.5,.3,-.3,0)[i],0);c(k,T)
    return u
def rude_():
    daystreet();bench(0,2.2);p=bsit(0,2.35);a=mama((-.55,0,0),.85,top=(.30,.20,.45),hair=(.10,.06,.04));b=one_(4,(.55,0,0),-.85);litup();c=S3(((.3,-3.4,1.5),(0,0,1.5)),((0,-2.9,1.5),(0,0,1.45)),27,focus=at(a),f=3.)
    def u(k,t,T):
        onbench(p,T);p.face('sad',0,1,'open')
        for i,q in enumerate((a,b)): q.pose((.2,.1),(1.9,-.5) if i else (.2,.1),head=(.04,.07*sin(T*6+i),0));q.face('angry',.6*abs(sin(T*13+i*2))*(1-i*.7),1,'open');q.look((.6,-.6)[i],0)
        a.pose((1.9,-.5),(.3,.1),head=(.04,.07*sin(T*6),0));c(k,T)
    return u
# ------------------------------------------------------------------ 9 10
BIG='365,000'
def sawnum():
    daystreet();h=hero((0,0,0));litup();light((.3,-1.3,2.6),(0,0,1.5),14,.3,GLOW);c=S3(((-.3,-2.5,1.4),(0,0,1.5)),((0,-1.5,1.5),(0,0,1.56)),28,focus=at(h))
    def u(k,t,T): e=ease(t*3);h.pose((.3,.2),(.3,.2),head=(-.22*e,0,0));h.face('shock',.8*e,1,'open',1+.14*e);h.look(0,1.2*e);c(ease(k),T)
    return u
def bignum():
    daystreet();bench(0,.4);p=bsit(0,.55);light((-1.5,-1.8,2.2),(0,.3,1.1),45,.5,(1,.78,.5));n=Num((BIG,),None,(0,.45,2.12),.62,gold=True);light((0,-.3,2.2),(0,.5,1.3),16,.4,GLOW);c=S3(((.0,-2.3,1.0),(0,.3,1.15)),((.15,-3.6,.9),(0,.3,1.60)),27,focus=at(p),f=3.)
    def u(k,t,T): n(0,t,.05,0);onbench(p,T);p.face('neutral',0,p.idle(T),'open');c(back(min(1,k*1.5)) if k<.67 else 1,T)
    return u
def whatfor():
    daystreet();bench(.45,.45);p=bsit(.45,.6);h=hero((-.72,.0,0),.7);light((-1.5,-2.2,2.4),(0,.2,1.3),60,.5,(1,.82,.55));n=Num((BIG,),None,(.45,.5,1.98),.36,gold=True);c=S3(((.5,-3.8,1.4),(0,.1,1.3)),((.05,-2.9,1.45),(-.05,.1,1.42)),27,focus=at(h),f=2.6)
    def u(k,t,T): n(0);h.pose((.9,.45),(.9,.45),head=(0,.10*sin(T*5),0),lean=(.05,0,0));h.face('shock',0,1,'open');h.look(.8,.1);onbench(p,T);p.b.rotation_euler[2]=0;p.face('neutral',0,p.idle(T),'open');p.look(-.8,0);c(k,T)
    return u
def _photo(e,s=1.):
    """the old photo: a little girl in a red dress, waving"""
    box((0,.012,0),(.66,.02,.80),mat('phw',(.93,.88,.76),.8),e,.006);box((0,-.002,.05),(.56,.012,.60),flat('phk',(.86,.66,.38),.55),e,0);box((0,-.010,-.19),(.56,.008,.12),flat('phl',(.40,.50,.22),.45),e,0);sph((.18,-.010,.24),(.055,.005,.055),flat('phm',(1,.85,.45),.9),e,seg=18);q=minip(anna,-.02,-.02,-.22,e,.255);q.pose((.1,.2),(.2,2.5));q.face('joy',.3,1,'happy');return q
def showph():
    daystreet();bench(.35,.45);p=bsit(.35,.6);h=hero((-.75,.0,0),.75);light((-1.5,-2.2,2.4),(0,.2,1.3),60,.5,(1,.82,.55));e=emp((-.02,-.05,1.15),None,(-.15,0,-.35));e.scale=(.55,)*3;_photo(e);c=S3(((.9,-3.3,1.5),(.1,.2,1.2)),((.35,-2.3,1.45),(.08,.2,1.2)),28,focus=at(p),f=2.4)
    def u(k,t,T): a=ease(t*2);p.sit((.55,-.1),(1.35*a+.3,.25),(.10,0,-.25));p.face('sad',0,p.idle(T),'open');p.look(-.5,-.4);e.location=(lerp(.15,-.02,a),-.10,lerp(.8,1.15,a));h.pose(*CALM,head=(.16,0,0));h.face('sad',0,1,'open');h.look(.4,-.6);c(k,T)
    return u
def photog():
    room((.30,.22,.16),.5,False);e=emp((0,-.2,1.5),None,(-.04,0,.03));q=_photo(e);[box((d*.37,-.24,1.14),(.17,.13,.24),mat('fnh',(.86,.56,.40),.6),None,.035) for d in(-1,1)];light((-.6,-1.9,2.3),(0,-.2,1.5),16,.4,(1,.84,.60));w=tw(10,10,'photog');c=S3(((.12,-1.75,1.52),(0,-.2,1.5)),((0,-1.15,1.54),(0,-.2,1.53)),30,f=0)
    def u(k,t,T): q.pose((.1,.2),(.2,2.4+.35*sin(T*9)*ease((t-.5)*3)));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 11 12 13
def friday():
    s=daystreet();P_=[one_(i*3+1,(((-1)**i)*(1.5+.6*(i%3)),1+1.8*i,0),pi if i%3 else 0) for i in range(8)];n=Num(('FRIDAY',),None,(0,3.,2.9),.95,gold=True);c=S3(((-1.3,-5.8,1.1),(0,6,2.4)),((.5,-4.6,1.9),(0,6,2.5)),24,f=0)
    def u(k,t,T): walkers(P_,T);n(0,t,.05);c(ease(k),T)
    return u
def _pair(ng=0):
    daystreet();h=hero((-.50,0,0),.2);g=gregg((.50,0,0),-.2);litup(0,0,1.3);return h,g,Num((ng,),g,k=.42)
def twoleft():
    h,g,ng=_pair();n=Num((2,),h,k=.62);c=S3(((.5,-4.0,1.3),(0,0,1.4)),((-.15,-2.8,1.45),(-.15,0,1.58)),27,focus=at(h),f=2.4);w=tw(11,5,'twoleft')
    def u(k,t,T): n(0,t,w);ng(0);h.pose((.2,.1),(.7,.3),head=(0,.05*sin(T*4),0));h.face('joy',0,1,'open');h.look(.5*sin(T*3),.1);g.pose((.3,.15),(.3,.15),z=.04*abs(sin(T*8)));g.face('joy',0,1,'happy');c(ease(k),T)
    return u
def sixsev():
    h,g,ng=_pair();W_=[tw(12,0,'sixsev'),tw(12,1,'sixsev')];n=Num((2,1,0),h,k=.72);c=S3(((-.15,-2.8,1.35),(-.05,0,1.5)),((0,-2.9,1.35),(0,0,1.52)),27,focus=at(h),f=2.4)
    def u(k,t,T):
        i=sum(t>=w+.02 for w in W_);n(i,t,W_[max(0,i-1)]+.02 if i else None);ng(0)
        for j,p in enumerate((h,g)): q=sin(T*11+j*.3);p.pose((1.15+.45*q,-.05),(1.15-.45*q,-.05),z=.05*abs(sin(T*11)))
        say(h,'K',T,'joy' if i<2 or t<.75 else 'shock','open');g.face('joy',0,1,'happy');c(k,T)
    return u
def lduck(x,y,s=1.25,rz=0):
    import memes
    return memes.duck((x,y,.03),rz,s)
def lilyrun():
    daystreet();l=lily((-1.9,2.6,0),.9);h=hero((-1.55,-.3,0),pi+.1);d=lduck(.35,1.1,1.5,-1.);light((-.6,-1.6,2.6),(0,1.2,.8),60,.5,(1,.84,.6));c=S3(((-1.0,-3.6,1.9),(-.3,1.6,.9)),((-.2,-2.6,1.5),(.0,1.4,.75)),26,focus=at(l),f=3.)
    def u(k,t,T): q=min(1,k*1.15);l.walk(T,2.6,.9);l.r.location.x=lerp(-1.9,-.15,q);l.r.location.y=lerp(2.6,1.25,q);l.face('happy',0,1,'open');l.look(.4,-.6);d.location.z=.03+.03*abs(sin(T*14));h.pose(*CALM,head=(0,0,-.3));c(ease(k),T)
    return u
def duckst():
    daystreet();l=lily((-.22,0,0),.55);d=lduck(.30,-.42,2.2,-.7);light((-1.4,-2.2,2.0),(0,0,.6),55,.5,(1,.84,.6));c=S3(((.6,-2.7,.75),(.05,-.1,.62)),((.2,-1.9,.55),(.05,-.2,.52)),28,focus=lambda:(.05,-.3,.6),f=2.4)
    def u(k,t,T): a=ease(t*2);l.sit((1.0*a,-.2),(1.0*a,-.2),(.30*a,0,0));l.r.location.z=-.28*a;l.face('joy',0,1,'happy' if k>.6 else 'open');l.look(.3,-.9);d.rotation_euler=(0,.10*sin(T*10),-.7+.25*sin(T*3));c(k,T)
    return u
# ------------------------------------------------------------------ 14 15 16
def truckc():
    daystreet();l=lily((-.15,0,0),.25);d=lduck(.28,-.32,1.5,-.5);b=truck((.1,26,0),0,1.25);light((-1.4,-2.4,2.0),(0,0,.6),50,.5,(1,.84,.6));c=S3(((.55,-2.9,.75),(.05,2,1.0)),((.25,-2.3,.65),(.05,2,1.15)),27,focus=(0,1.,.9),f=5.)
    def u(k,t,T): b.location.y=21-9*t;b.location.z=.02*abs(sin(T*23));l.sit((1.0,-.2),(1.0,-.2),(.25,0,0));l.r.location.z=-.28;l.face('joy',0,1,'happy');d.rotation_euler=(0,.10*sin(T*10),-.5);c(k,T)
    return u
def isaw():
    daystreet();h=hero((0,0,0));litup(0,0,.8);n=Num((0,),h,k=.5,dz=2.02);c=S3(((.2,-3.0,1.45),(0,0,1.5)),((0,-1.5,1.5),(0,0,1.56)),28,focus=at(h))
    def u(k,t,T): e=ease(t*5);h.pose((.4,.3+.6*e),(.4,.3+.6*e),head=(-.06*e,0,0));h.face('shock',ease((t-.7)*5),1,'open',1+.15*e);h.look(-.3,0);n(0);c(ease(k),T)
    return u
def nothing_():
    daystreet();h=hero((0,0,0));litup(0,0,.7);n=Num((0,),None,(0,-.05,2.06),.46);c=S3(((.0,-1.5,1.6),(0,0,1.68)),((0,-1.25,1.58),(0,0,1.66)),27,focus=at(h))
    def u(k,t,T): h.pose((1.0+.3*sin(T*16),.6),(1.0-.3*sin(T*16),.6),head=(-.12,.03*sin(T*30),0));h.face('cry',.95+.05*sin(T*25),1,'open',1.15);h.tear(T,.7);n(0,t,.05);c(k,T)
    return u
def _zero(who,cam=1):
    daystreet();p=who((0,0,0));litup(0,0,.8);n=Num((0,),p,k=.7,dz=2.04);c=S3(((.25*cam,-2.6,1.5),(0,0,1.55)),((0,-1.9,1.5),(0,0,1.64)),27,focus=at(p))
    def u(k,t,T): p.pose((1.2+.6*sin(T*17),.5),(1.2-.6*sin(T*17),.5),head=(-.05,.12*sin(T*12),0));p.face('shock',.7+.3*sin(T*15),1,'open',1.1);n(0,t,.25);c(ease(k*1.4),T)
    return u
def gzero(): return _zero(gregg,1)
def izero(): return _zero(hero,-1)
def toofast():
    daystreet();l=lily((0,-.2,0),pi);b=truck((.05,16,0),0,1.3);d=lduck(.0,-.55,1.3,0);light((0,-3.,2.),(0,0,.9),45,.5,(1,.84,.6));c=shake(S3(((.3,-3.2,1.2),(0,2,1.4)),((.05,-2.6,1.0),(0,2,1.5)),25,focus=at(l),f=5.),.02);H_=light((0,8,1.2),(0,0,1.),260,.5,(1,.92,.70))
    def u(k,t,T): y=16-11*ease(k)*1.0;b.location.y=y;b.location.z=.03*abs(sin(T*25));H_.location.y=y-1.6;l.pose((.5,1.2),(.5,1.2),head=(-.1,0,0),lean=(-.06,0,0));l.face('shock',1,1);c(k,T)
    return u
def stop_():
    daystreet();bench(0,1.1);p=finn((0,0,0));litup(0,0,1.1);v=Wave((0,-.42,1.42),6);n=Num((BIG,'211,480','67,067',0),p,k=.50,dz=2.05,gold=True);X=word('STOP!',(0,.5,3.10),.9,NR(),ext=.05);c=S3(((0,-1.5,1.40),(0,0,1.45)),((0,-4.4,1.1),(0,0,1.75)),27,focus=at(p),f=2.4);c2=shake(c,.05)
    def u(k,t,T):
        e=back(min(1,t/.25));p.pose((.5,2.0*e),(.5,2.0*e),head=(-.22,.02*sin(T*50),0),lean=(-.10,0,0));p.face('angry',1 if t<.95 else .2,1,'shut' if t<.95 else 'open');v(t,8.,.10);X.scale=(max(.001,back(t/.18))*(1+.05*sin(T*60)),)*3;i=0 if t<.35 else 1 if t<.6 else 2 if t<.85 else 3;n(i,t,(0,.35,.6,.85)[i]);(c2 if t<.95 else c)(back(min(1,t/.40)) if t<.4 else 1,T)
    return u
# ------------------------------------------------------------------ 17 18
def oneword():
    s=daystreet();v=Wave((0,1,.35),7,(0,0,0));P_=[one_(i*3+1,(((-1)**i)*(1.2+.6*(i%3)),-1+1.7*i,0),pi if i%3 else 0) for i in range(8)];c=shake(S3(((.5,-7,5.2),(0,7,1.)),((.0,-10,7.5),(0,9,1.5)),24,f=0),.03)
    def u(k,t,T): v(t,11.,.11);[(p.pose((.4,1.0),(.4,1.0),lean=(.06,0,0)),p.face('shock',.6,1)) for p in P_];c(k,T)
    return u
def frozen():
    """the town stands still: people, ball and ice cream in the air"""
    daystreet();X=[one_(1,(-1.25,.6,0),.5),one_(6,(1.2,.9,0),-.6),rosa3((.25,1.7,0),.2),one_(4,(-.35,2.7,0),-.2)];litup(0,.5,1.3);b=sph((.05,.1,1.35),.17,mat('ballr',(.95,.15,.10),.4),None,seg=24);e=emp((-.62,-.05,1.0),None,(.4,.9,0));cyl((0,0,0),.07,.22,mat('sbdw',(.55,.34,.18),.6),e,v=14);sph((0,0,.15),.10,mat('ici',(.90,.42,.48),.5),e,seg=18);[sph((-.42+.1*i,.0+.07*sin(i*2),1.12-.07*i),.02,mat('ici'),None,seg=8) for i in range(5)];c=S3(((-1.2,-4.6,1.3),(0,.8,1.35)),((1.0,-4.2,1.35),(0,.8,1.35)),25,focus=(0,.4,1.3),f=4.)
    for i,p in enumerate(X): p.pose(((1.2,.3),(.4,1.9),(.9,.6),(-.7,.1))[i],((-.6,.1),(.4,1.9),(.9,.6),(.9,.1))[i],((.5,0),(0,0),(0,0),(.6,0))[i][0],head=(-.05,0,0));p.face('shock',.7,1,'open',1.1)
    def u(k,t,T): c(k,T)
    return u
def tstop():
    daystreet();l=lily((-.1,-.95,0),pi-.5);d=lduck(.30,-1.35,1.3,0);b=truck((.1,5,0),0,1.25);light((-1.,-3.4,2.),(0,-.8,.9),55,.5,(1,.84,.6));SM=[sph((0,0,0),.2,mat('smk',(.85,.85,.85),1.,alpha=.25),None,seg=14) for _ in range(12)];c=S3(((1.9,-3.9,.9),(.0,0,1.1)),((1.3,-3.3,.95),(0,-.2,1.1)),25,focus=at(l),f=4.)
    def u(k,t,T):
        e=1-(1-min(1,t/.9))**3;b.location.y=5-4.6*e;b.rotation_euler[0]=.05*sin(pi*min(1,t/1.0));l.pose((1.7,-.3),(1.7,-.3),head=(.2,0,0),lean=(.06,0,0));l.face('shock',.3,1,'shut')
        for i,o in enumerate(SM): q=(t*1.1+i*.13)%1;o.location=((-1,1)[i%2]*(1.2+.3*q)+.1,b.location.y+.4*i%3+.3,.15+.5*q);o.scale=(.5+2.2*q,)*3
        c(ease(k),T)
    return u
def safe_():
    daystreet();l=lily((.12,-.15,0),-.2);h=hero((-.45,.0,0),.85);d=lduck(0,0,1.25,0);d.parent=l.b;d.location=(-.02,-.40,.62);litup();c=S3(((.5,-3.0,1.3),(-.1,0,1.2)),((.05,-2.3,1.3),(-.1,0,1.25)),28,focus=at(l),f=2.)
    def u(k,t,T): h.pose((1.3,-.3),(1.3,-.1),head=(.16,0,0));h.face('cry',0,1,'shut');h.tear(T,.9);l.pose((1.0,-.35),(1.0,-.35),head=(.05,-.10,0));l.face('sad',0,l.idle(T),'open');c(k,T)
    return u
def lookup():
    daystreet();h=hero((.98,-.55,0),pi+.5);p=finn((-.15,1.0,0));litup(-.1,1.,.9);n=Num((BIG,'120,000','9,000','67',0),p,k=.5,dz=2.06,gold=True);w=tw(18,8,'lookup');c=S3(((.3,-4.3,1.5),(.15,.6,1.5)),((-.1,-2.2,1.6),(-.05,1.,1.72)),27,focus=at(p),f=2.8)
    def u(k,t,T): i=0 if t<w*.35 else min(4,1+int((t-w*.35)/(w*.65)*4));n(i,t,w*.35+(i-1)*w*.65/4 if i else None);h.pose(*CALM,head=(-.15,0,0));p.pose(*CALM,head=(.12,0,0));p.face('sad',0,p.idle(T),'open');c(ease(k),T)
    return u
def zero_():
    """every saved word falls to the ground and goes out"""
    daystreet();p=finn((0,0,0));litup(0,0,.7);n=Num((0,),p,k=.85,dz=2.08);r=random.Random(4);Q=[(word(r.choice(('hello','love','sorry','home','you','day','sun','miss','again')),(0,0,0),.13,NG(),ext=.006),r.uniform(-1.3,1.3),r.uniform(-.5,.9),r.uniform(0,2.4),r.uniform(.7,1.2)) for _ in range(34)];c=S3(((.3,-2.5,1.4),(0,0,1.45)),((.0,-3.9,1.5),(0,0,1.55)),27,focus=at(p),f=3.)
    def u(k,t,T):
        for o,x,y,z,v in Q: o.location=(x,y-.3,max(.04,2.6+z*.6-v*t*1.15));o.rotation_euler=(pi/2 if o.location.z>.05 else .05,.5*sin(T*2+x*9)*(o.location.z>.05),0)
        n(0,t,.05);p.pose((.5,.35),(.5,.35),head=(.28,0,0));p.face('sad',0,1,'open');p.look(0,-.9);p.tear(T,.5);c(k,T)
    return u
# ------------------------------------------------------------------ 19 20 21 22
def busc():
    night(0);b=bus((-9,2.2,0));light((0,-.6,2.8),(0,1.,1.2),90,.6,(1,.74,.40));p=finn((1.25,-.6,0),pi-.5);c=S3(((1.2,-6.2,1.3),(-.6,2,1.6)),((.3,-5.4,1.5),(0,2,1.6)),25,focus=(0,1.8,1.4),f=4.)
    def u(k,t,T): e=1-(1-min(1,t/1.5))**3;b.location.x=-9*(1-e);b.location.z=.02*abs(sin(T*19))*(1-e);p.pose(*CALM,head=(0,0,.3));c(k,T)
    return u
def getout():
    evening();a=anna((0,.70,.16));L=light((0,.9,2.2),(0,-.6,.9),60,.3,GLOW);s=emp((0,0,0),a.arm[0]);box((0,0,-.78),(.16,.50,.36),mat('sbdq',(.45,.20,.08),.6),s,.03);c=S3(((.5,-4.0,1.1),(0,.8,1.3)),((.0,-2.9,1.35),(0,.4,1.4)),27,focus=at(a),f=3.)
    def u(k,t,T): q=ease(k*1.2);a.walk(T,1.1,.35);a.r.location.y=.70-.95*q;a.r.location.z=.33*(1-ease(k*1.8));a.face('happy',0,a.idle(T),'open');a.look(.5*sin(T*2),0);c(ease(k),T)
    return u
def daught():
    evening();a=anna((.50,-.4,0),-.1);light((-.5,-2.2,1.9),(.3,-.4,1.4),34,.3,(1,.80,.55));e=emp((-.34,-.75,1.45),None,(-.05,0,.12));e.scale=(.72,)*3;_photo(e);c=S3(((.15,-3.0,1.5),(.08,-.5,1.45)),((.05,-2.5,1.5),(.08,-.5,1.47)),28,focus=lambda:(.2,-.7,1.45),f=4.)
    def u(k,t,T): a.pose((.1,.2),(.2,.15+2.3*ease(t*2.5)+.2*sin(T*9)),head=(0,.04*sin(T*3),0));a.face('joy',.2,1,'open');c(k,T)
    return u
def _two(cam,l=27,f=3.,fx=-.75,ax=.75):
    evening();p=finn((fx,-.5,0),1.05);a=anna((ax,-.5,0),-1.05);light((-.9,-3.0,2.2),(0,-.5,1.4),60,.4,(1,.80,.55));return p,a,S3(*cam,l,focus=at(p),f=f)
def facing():
    p,a,c=_two((((-.9,-4.7,1.3),(0,-.3,1.35)),((.2,-3.9,1.4),(0,-.3,1.42))));r=random.Random(3);Q=[(word(s_,(0,0,0),.16,NG(),ext=.006),r.random()) for s_ in('hello','love','sorry','home','miss you','every day')]
    def u(k,t,T):
        for i,(o,z) in enumerate(Q): q=(t*.38+i/6)%1;o.location=(-.75+.25*sin(i*2.4),-.55,1.95+.85*q);o.scale=(max(.001,sin(pi*q)),)*3
        p.pose((.8,-.1),(.8,-.1),head=(.03,0,0));p.face('joy',0,p.idle(T),'open');p.look(.6,0);p.tear(T,.4);a.pose((.3,.2),(.3,.2));a.face('happy',0,a.idle(T),'open');a.look(-.6,0);c(k,T)
    return u
def silent_():
    evening();p=finn((0,-.5,0),.25);light((-.8,-2.6,1.9),(0,-.5,1.5),30,.3,(1,.80,.55));n=Num((0,),p,k=.62,dz=2.04);w=tw(20,12,'silent_');c=S3(((.5,-3.0,1.4),(.1,-.5,1.45)),((.08,-2.2,1.45),(0,-.5,1.56)),28,focus=at(p),f=2.)
    def u(k,t,T): n(0,t,w);p.pose((1.1+.3*sin(T*5),.1),(1.1-.3*sin(T*5),.1),head=(-.02,.08*sin(T*6),0));mute(p,T,'cry',.8);p.tear(T,.9);c(ease(k),T)
    return u
def shethink():
    evening();a=anna((0,-.5,0),-.3);light((.8,-2.6,1.9),(0,-.5,1.5),30,.3,(1,.80,.55));p=finn((-1.0,-1.3,0),pi-.7);c=S3(((-.1,-3.5,1.5),(-.1,-.5,1.45)),((.05,-2.3,1.5),(0,-.5,1.52)),28,focus=at(a),f=2.)
    def u(k,t,T): e=ease(k*1.6);p.pose((.9,.2),(.9,.2));a.pose(*CALM,head=(.05+.17*e,.04,0));a.face('happy' if k<.25 else 'sad',0,a.idle(T),'open');a.look(-.5,-.8*e);c(k,T)
    return u
def turns():
    p,a,c=_two((((-.1,-4.2,1.5),(.1,-.3,1.4)),((.25,-3.3,1.5),(.0,0,1.45))),27,2.6);w=tw(21,13,'turns')
    def u(k,t,T):
        e=ease((t-.1)*2.2);a.r.rotation_euler[2]=-1.05+(pi-.35+1.05)*e;q=max(0,t-.55);a.walk(T,1.,.35*(q>0)+.001);a.r.location=(.75-.45*min(1,q),-.5+.55*min(1.6,q),0);a.face('sad',0,1,'shut');p.pose((1.5*ease(t*2),-.1),(1.5*ease(t*2),-.1),head=(0,0,0),lean=(.10*e,0,0));p.face('cry',.5,1,'open');p.tear(T,1);p.look(.7,0);c(k,T)
    return u
def waitl():
    evening();l=lily((0,-1.2,0));light((-.9,-3.3,1.9),(0,-1.2,1.2),40,.3,(1,.82,.58));w=tw(22,2,'waitl');V=(74,);n=Num(V,l,k=.5,dz=2.12);c=S3(((.3,-4.6,1.1),(0,-1.,1.15)),((0,-3.0,1.2),(0,-1.1,1.38)),28,focus=at(l),f=2.)
    def u(k,t,T): e=back(min(1,t/.25));n(0,t,w);l.pose((.3,2.2*e),(.9,.3),head=(-.05,0,0),z=.10*max(0,sin(t*12))*(t<.3));say(l,'L',T,'angry' if t<w else 'happy','open');c(back(min(1,t/.3)) if t<.3 else 1,T)
    return u
# ------------------------------------------------------------------ 23 24
def orbs(src,dst,n=18,sz=.15,seed=5):
    """words fly from the heads of src to the head of dst"""
    r=random.Random(seed);T_=('hello','love','home','you','sun','miss','again','we','ok','hey','bro','yes','day','good');Q=[(word(T_[i%14],(0,0,0),sz*r.uniform(.8,1.2),NB() if i%3 else NG(),ext=.006),src[i%len(src)],r.random(),r.uniform(-.25,.25)) for i in range(n)]
    def f(t,on=.0,sp=.9):
        for o,a,w,j in Q: q=t*sp-w*.9-on;v=0<q<1;o.hide_render=not v;e=ease(min(1,max(0,q)));o.location=(lerp(a[0],dst[0],e)+j*sin(pi*e),lerp(a[1],dst[1],e)-.1,lerp(a[2],dst[2],e)+.6*sin(pi*e)+j);z=max(.001,1-.5*e);o.scale=(z,)*3
    return f
def lgive():
    evening();l=lily((-.62,-.6,0),.55);p=finn((.62,-.5,0),-.4);light((-.6,-3.,2.),(0,-.5,1.4),60,.4,(1,.80,.55));a=Num((74,40,12,0),l,k=.40,dz=2.12);b=Num((0,34,62,74),p,k=.46,dz=2.05);f=orbs([(-.62,-.7,1.75)],(.62,-.7,1.95),16);S_=max(1.,tw(23,6,'lgive')-.2);c=S3(((.4,-4.1,1.4),(0,-.4,1.35)),((0,-3.2,1.45),(0,-.4,1.5)),27,focus=at(l),f=2.6)
    def u(k,t,T): i=min(3,int(4*t/S_));a(i,t,S_*i/4);b(i,t,S_*i/4);f(t,-.25,1.1);l.pose((.3,.2),(1.5,.0),head=(-.12,0,0));l.face('joy',0,1,'open');l.look(.7,.5);p.pose((.5,.3),(.5,.3),head=(.10,0,0));p.face('shock',0,1,'open');p.look(-.7,-.1);c(k,T)
    return u
def mgive():
    evening();m=mama((-.62,-.6,0),.5);p=finn((.62,-.5,0),-.4);light((-.6,-3.,2.),(0,-.5,1.4),60,.4,(1,.80,.55));a=Num((92,45,0),m,k=.40);b=Num((74,120,166),p,k=.46,dz=2.05);f=orbs([(-.62,-.7,1.9)],(.62,-.7,1.95),14,seed=8);S_=max(.8,tw(23,9,'mgive')-.1);c=S3(((-.4,-3.6,1.5),(0,-.4,1.5)),((-.1,-3.0,1.5),(0,-.4,1.55)),27,focus=at(m),f=2.6)
    def u(k,t,T): i=min(2,int(3*t/S_));a(i,t,S_*i/3);b(i,t,S_*i/3);f(t,-.35,1.4);m.pose((.3,.15),(1.5,-.05),head=(0,0,0));m.face('happy',0,1,'happy');p.pose((1.6,-.35),(.5,.2),head=(.06,0,0));p.face('joy',0,1,'shut');p.tear(T,.7);c(k,T)
    return u
def tgive():
    night(0);p=finn((0,-.4,0));X=[one_(i*3+1,(((-1)**i)*(1.0+.52*(i//2)),.5+.75*(i//2),0),((-1)**i)*-.5) for i in range(10)];light((0,-3.2,2.4),(0,0,1.3),90,.6,(1,.80,.55));L=light((0,-.6,2.6),(0,-.3,1.2),20,.3,GLOW);f=orbs([(q.r.location.x,q.r.location.y,1.9) for q in X],(0,-.5,2.05),44,.17,11);V=(166,900,'3,400','12,067');n=Num(V,p,k=.62,dz=2.12,gold=True);S_=max(1.,tw(23,11,'tgive')+.7);c=S3(((.3,-3.4,1.4),(0,0,1.5)),((0,-5.2,2.1),(0,1,1.6)),25,focus=at(p),f=4.)
    def u(k,t,T):
        i=min(3,int(4*t/S_));n(i,t,S_*i/4);f(t,-.5,1.0);L.data.energy=20+50*ease(k);p.pose((.6,.7),(.6,.7),head=(-.16,0,0));p.face('joy',.2,1,'open');p.look(0,.9);p.tear(T,.7)
        for j,q in enumerate(X): q.pose((.3,.2),(.5,2.2+.2*sin(T*6+j)),head=(-.05,0,0));q.face('joy',0,1,'happy' if j%2 else 'open')
        c(ease(k),T)
    return u
def gnoth():
    evening();g=gregg((0,-.8,0));light((-.8,-2.9,1.9),(0,-.8,1.4),36,.3,(1,.80,.55));n=Num((0,),g,k=.6,dz=2.04);c=S3(((.3,-3.4,1.4),(0,-.8,1.45)),((0,-2.7,1.45),(0,-.8,1.56)),28,focus=at(g),f=2.)
    def u(k,t,T): n(0,t,.3);a=ease(t*2.5);g.pose((.8*a,.55*a),(.8*a,.55*a),head=(.10,.14*sin(T*2.5),0));g.face('sad',0,g.idle(T),'open');g.look(0,.8 if k<.5 else -.6);c(k,T)
    return u
def gpizza():
    evening();g=gregg((-.60,-.7,0),.85);p=finn((.62,-.6,0),-.75);light((-.5,-3.1,2.),(0,-.6,1.3),60,.4,(1,.80,.55));z=pz((0,0,0),.72);n=Num((0,),g,k=.36);c=S3(((.5,-3.9,1.6),(0,-.5,1.25)),((.05,-3.0,1.55),(0,-.5,1.32)),27,focus=at(g),f=2.8)
    def u(k,t,T): e=back(min(1,t/.5));z.location=(lerp(-.45,.02,e),-.95,lerp(.75,1.06,e));z.rotation_euler=(.22,0,0);n(0);g.pose((.7+.75*e,-.15),(.7+.75*e,-.15),head=(-.04,0,0));g.face('joy',0,1,'open');g.look(.6,.2);p.pose((1.3*e,-.1),(1.3*e,-.1),head=(.10,.05*sin(T*4),0));p.face('joy',.2,1,'happy');c(k,T)
    return u
# ------------------------------------------------------------------ 25 26 27
def hello_():
    evening();p=finn((0,-.5,0),.25);light((-.8,-2.6,1.9),(0,-.5,1.5),32,.3,(1,.80,.55));W_=[tw(25,i,'hello_') for i in(0,1)];n=Num(('12,067','12,066','12,065'),p,k=.34,dz=2.06,gold=True);c=S3(((.35,-2.7,1.45),(.03,-.5,1.5)),((.1,-2.0,1.5),(0,-.5,1.56)),28,focus=at(p),f=1.8)
    def u(k,t,T): i=sum(t>=w for w in W_);n(i,t,W_[max(0,i-1)]);p.pose((.9,.1),(.9,.1),head=(.03,.05,0));say(p,'F',T,'cry','open');p.tear(T,.9);p.look(.4,0);c(k,T)
    return u
def missed():
    evening();a=anna((.24,-.55,0),-.95);p=finn((-.24,-.5,0),.95);light((0,-2.9,2.2),(0,-.5,1.4),50,.4,(1,.80,.55));M=Motes((0,-.6,1.6),(3,1.4,2),50);c=S3(((.7,-3.9,1.4),(0,-.5,1.35)),((0,-2.5,1.5),(0,-.5,1.45)),27,focus=at(p),f=2.2)
    def u(k,t,T): M(T);e=ease(t*2.5);a.r.location.x=.24+.55*(1-e);a.pose((1.3*e,-.35),(1.3*e,.0),head=(.06,-.10,0));p.pose((1.3*e,.0),(1.3*e,-.35),head=(.10,.10,0));p.face('cry',tk('F',T),1,'shut');p.tear(T,.8);a.face('cry',0,1,'shut');a.tear(T+.3,.9);c(ease(k),T)
    return u
def allnight():
    """on his bench, all night: the moon walks over the town"""
    s=night(0);bench(0,.4);p=finn((-.48,.39,0),.3);a=anna((.48,.39,0),-.3);light((-1.2,-2.4,2.2),(0,.3,1.1),60,.5,(1,.78,.5));V=('11,400','9,800','7,200','4,067');n=Num(V,None,(-.48,.4,1.98),.34,gold=True);z=pz((0,.25,.51),.45);c=S3(((-.7,-4.0,1.5),(0,.5,1.35)),((.5,-3.8,1.5),(0,.5,1.38)),26,focus=at(p),f=3.)
    def u(k,t,T):
        i=min(3,int(4*k));n(i)
        for j,q in enumerate((p,a)): q.sit((.8+.3*sin(T*(7+j)),.1),(.8-.3*sin(T*(7+j)),.1),(.0,.06*sin(T*5+j),0));q.face('joy',.7*abs(sin(T*12+j*2)),1,'happy' if int(T*1.1+j)%2 else 'open')
        c(k,T)
    return u
def notrude():
    daystreet();p=finn((0,-.3,0));a=anna((.95,.25,0),-.3);X=[one_(1,(-1.2,.5,0),.5),rosa3((-1.9,1.3,0),.4),one_(4,(1.9,1.3,0),-.4),mama((-.6,1.5,0),.1)];litup(0,-.3,1.4);n=Num((100,),p,k=.46,dz=2.05);c=S3(((-.4,-4.4,1.3),(0,0,1.4)),((.05,-3.3,1.4),(0,0,1.5)),26,focus=at(p),f=3.)
    def u(k,t,T):
        n(0);p.pose((.2,.15),(.3,2.2+.3*sin(T*9)),head=(-.04,.06*sin(T*4),0));p.face('joy',.3,1,'open')
        for i,q in enumerate([a]+X): q.pose((.3,.2),(.4,2.2+.3*sin(T*9+i)));q.face('joy',0,1,'happy' if i%2 else 'open')
        c(k,T)
    return u
def youhave():
    night(0);h=hero((0,0,0));light((-.9,-2.3,2.0),(0,0,1.5),34,.3,(1,.82,.58));c=S3(((.35,-2.7,1.45),(0,0,1.5)),((.1,-2.0,1.5),(0,0,1.55)),28,focus=at(h),f=2.)
    def u(k,t,T): h.pose((.15,.1),(.15,.1),head=(.03,.06,0));h.face('neutral',0,h.idle(T),'open');c(k,T)
    return u
def lastone():
    """one word left"""
    night(0);h=hero((0,0,0));light((-.9,-2.3,2.0),(0,0,1.5),24,.3,(1,.82,.58));n=Num((1,),h,k=.95,dz=2.14);L=light((0,-.5,2.4),(0,0,1.5),12,.3,(.35,.85,1));w=tw(27,4,'lastone');q_=tw(27,8,'lastone');c=S3(((0,-3.1,1.5),(0,0,1.62)),((0,-2.2,1.5),(0,0,1.72)),28,focus=at(h),f=2.)
    def u(k,t,T): n(0,t,w);L.data.energy=12+6*sin(T*5);e=ease((t-q_)*3);h.pose((.15,.1),(.15+1.3*e,.1-.1*e),head=(-.10*(1-e),0,0));h.face('happy' if e>.5 else 'neutral',0,h.idle(T),'open');h.look(0,1.-e);c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
