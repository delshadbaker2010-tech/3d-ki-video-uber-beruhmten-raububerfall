"""shots of "lie": a giant duck, eyes in the back of a head, a sister who is a chicken, and the biggest pot in town"""
from meet_shots import *
from meet_shots import _wrap,_brek
import w3,memes
KEEP=STILL=()
SH=[(0,0,'flyl2'),(0,3,'liar_'),(0,7,'twelve_'),(1,0,'teachs'),(1,6,'boasts'),(2,0,'backeyes'),(3,0,'gsays'),(4,0,'duckcome'),(4,6,'duckeat'),(5,0,'gflex'),(6,0,'gfcome'),(7,0,'mouths'),(7,6,'c1159'),(8,0,'lilyph'),(8,7,'brokeph'),(9,0,'lsorry'),(10,0,'kangry'),(11,0,'notsis'),(11,5,'chickw'),(12,0,'sawclk'),(13,0,'chick_'),(14,0,'momlook'),(15,0,'nolies'),(15,4,'nicech'),(15,9,'soupm'),(16,0,'souph'),(17,0,'grabs'),(17,7,'behind_'),(17,13,'bigpot'),(18,0,'hidbus'),(18,5,'hidsch'),(18,9,'loudch'),(19,0,'fries_'),(19,6,'sings'),(19,11,'holdw'),(20,0,'stillily'),(20,4,'toldher'),(21,0,'finnlie'),(22,0,'waitl2'),(22,4,'logic_'),(23,0,'again59'),(23,3,'runsq'),(23,9,'faster_'),(24,0,'intopot'),(25,0,'stop2'),(25,6,'sisbest'),(26,0,'gcook'),(27,0,'bong_'),(28,0,'inpot'),(29,0,'mean_'),(30,0,'worstl'),(31,0,'family_'),(31,8,'almost_'),(32,0,'egg_'),(33,0,'yourw'),(33,10,'hears_'),(33,15,'sorryto')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/lie/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
# ------------------------------------------------------------------ things
class Hen:
    """a chicken with the face and the hair of a person"""
    def __init__(s,loc=(0,0,0),rz=0,k=.9,who=None):
        s.e=emp(loc,None,(0,0,rz));s.e.scale=(k,)*3;s.k=k;s.g=who is gregg;s.p=p=(who or lily)((0,0,0),0,skin=(.90,.87,.80),**({} if s.g else dict(cut='henny')));p.r.parent=s.e;p.r.location=(0,-.12,-.22)
        for n,L in p.obj.items():
            if n!='head': [setattr(o,'scale',(.0001,)*3) for o in L]
        w=mat('henw',(.90,.87,.80),.85);o=mat('heno',(.95,.42,.04),.5);r=mat('henr',(.85,.04,.03),.5)
        sph((0,.10,.58),(.43,.50,.42),w,s.e,seg=28);sph((0,-.12,.80),(.30,.28,.34),w,s.e,seg=24);[sph((d*.10,.62,.86+.07*(d==0)),(.09,.13,.24),w,s.e,(-.5,d*.35,0),seg=16) for d in(-1,0,1)]
        s.w=[emp((d*.38,.02,.74),s.e) for d in(-1,1)];[(sph((d*.05,.10,-.16),(.08,.30,.24),w,e,seg=18),sph((d*.06,.28,-.24),(.06,.20,.13),w,e,seg=14)) for d,e in zip((-1,1),s.w)]
        s.l=[emp((d*.17,.08,.26),s.e) for d in(-1,1)];[(cyl((0,0,-.13),.035,.28,o,e,v=10),box((0,-.07,-.245),(.20,.24,.035),o,e,.015)) for e in s.l]
        [sph((0,-.06+.12*i,.80-.02*abs(i-1)),(.05,.08,.10),r,p.h,seg=14) for i in range(3)]
        s.bk=emp((0,-.06,-.145),p.f);s.b1=cyl((0,-.10,.02),.085,.22,o,s.bk,(pi/2,0,0),16,.008);s.jaw=cyl((0,-.07,-.045),.06,.14,o,s.bk,(pi/2,0,0),14,.01);sph((0,-.02,-.13),(.04,.03,.07),r,s.bk,seg=12)
        if s.g: word('G',(0,-.435,.60),.34,mat('ltr',(.10,.46,.22),.8),s.e,ext=.01)
        else: pass
    def __call__(s,T,mood='happy',talk=0,flap=0,eyes='open',look=(0,0),head=(0,0,0),hop=0,walk=0):
        p=s.p;p.pose((0,0),(0,0),head=head);p.face(mood,0,1,eyes);p.mo.scale=(.001,)*3;p.look(*look);s.jaw.rotation_euler=(pi/2+.45*talk,0,0);s.jaw.location.z=-.045-.03*talk
        f=.12+flap*(.75+.65*sin(T*26));s.w[0].rotation_euler=(0,f,0);s.w[1].rotation_euler=(0,-f,0)
        a=sin(T*walk*6) if walk else 0;s.l[0].rotation_euler=(.8*a,0,0);s.l[1].rotation_euler=(-.8*a,0,0);s.e.location.z=s.z+hop*abs(sin(T*11)) if hasattr(s,'z') else s.e.location.z
    def at(s): return lambda:tuple(s.e.matrix_world.translation+Vector((0,-.3*s.k,1.2*s.k)))
def bok(T,f=1.): return max(0,sin(T*9*f))*(sin(T*3.1)>-.3)
class Clock:
    """a big clock face in front of the town tower; set(minutes before or after midnight)"""
    def __init__(s,loc=(0,0,0),k=1.):
        s.e=e=emp(loc);e.scale=(k,)*3;g=mat('gold3',(1,.62,.14),.28,1);tor((0,-.02,0),1.06,.10,g,e,(pi/2,0,0));cyl((0,.05,0),1.05,.12,flat('clkf',(.95,.84,.58),.85),e,(pi/2,0,0),48);k_=flat('clkk',(.03,.02,.02),1.)
        [word(str(i),(.83*sin(i*pi/6),-.02,.83*cos(i*pi/6)-.085),.24,k_,e,ext=.01) for i in range(1,13)]
        s.h=emp((0,-.05,0),e);box((0,0,.24),(.09,.03,.52),k_,s.h,.01);s.m=emp((0,-.08,0),e);box((0,0,.38),(.06,.03,.82),k_,s.m,.01);s.s=emp((0,-.11,0),e);box((0,0,.36),(.022,.02,.86),flat('clkr',(.95,.05,.03),1.),s.s,0);sph((0,-.10,0),.06,g,e,seg=14)
    def __call__(s,m,sec=0): s.h.rotation_euler[1]=m/720*2*pi;s.m.rotation_euler[1]=m/60*2*pi;s.s.rotation_euler[1]=sec/60*2*pi
def heartp(k=.16):
    e=emp((0,0,0));m=flat('hrtp',(1,.10,.28),1.);[sph((d*.5*k,0,.30*k),(.62*k,.16*k,.62*k),m,e,seg=14) for d in(-1,1)];box((0,0,0),(1.02*k,.20*k,1.02*k),m,e,.02*k,(0,pi/4,0));return e
def notep(k=.2):
    e=emp((0,0,0));m=flat('ntz',(1,.72,.15),1.2);sph((0,0,0),(.55*k,.2*k,.42*k),m,e,seg=12);box((.45*k,0,.85*k),(.14*k,.1*k,1.7*k),m,e,0);box((.75*k,0,1.5*k),(.6*k,.1*k,.25*k),m,e,0,(0,.5,0));return e
class Puff:
    """white smoke that pops at a moment"""
    def __init__(s,loc,k=1.,n=12):
        s.l=loc;s.k=k;m=mat('vilpuf',(.86,.86,.90),1.,emit=.22);r=random.Random(3);s.P=[(sph((0,0,0),.1,m,None,seg=14),Vector((r.uniform(-1,1),r.uniform(-.8,.2),r.uniform(-.8,1.1))).normalized(),r.uniform(.7,1.2)) for _ in range(n)]
    def __call__(s,t):
        for o,d,q in s.P: a=min(1,max(0,t/.55));o.hide_render=t<0 or a>=1;o.location=tuple(s.l[i]+d[i]*(.15+.75*ease(a**.5))*s.k for i in range(3));o.scale=(max(.001,.36*q*s.k*(1-a)**.7),)*3
class Bub:
    """a speech bubble"""
    def __init__(s,txt,loc,k=.3,side=-1,w=None):
        s.e=emp(loc);L=txt if isinstance(txt,(list,tuple)) else [txt];w=w or k*(.62*max(map(len,L))+.7);h=k*(1.15*len(L)+.55);m=flat('bubw',(.95,.95,.93),1.);d=flat('bubd',(.02,.02,.03),1.);O=[box((0,.03,0),(w+.06,.02,h+.06),d,s.e,.06),box((0,0,0),(w,.03,h),m,s.e,.06),box((side*w*.28,.0,-h*.5),(.16,.028,.16),m,s.e,0,(0,pi/4,0))]+[word(a,(0,-.03,h/2-k*(1.0+1.15*i)),k,d,s.e,ext=.004) for i,a in enumerate(L)]
        for o in O: o.visible_shadow=False
    def __call__(s,t,a=0,b=99): q=back((t-a)/.22) if a<=t<b else 0;s.e.scale=(max(.0001,q),)*3
def pot_(loc=(0,0,0),r=.62,h=.9,p=None):
    e=emp(loc,p);m=mat('potm',(.34,.36,.40),.3,.8);cyl((0,0,h/2),r*.94,h,m,e,v=40,r2=r);tor((0,0,h),r,.035,m,e);cyl((0,0,h-.02),r*.95,.02,flat('potin',(.03,.03,.04),1.),e,v=40);[tor((d*(r+.06),0,h*.72),.12,.03,m,e,(0,pi/2,0) if 0 else (pi/2,0,0)) for d in(-1,1)];return e
def nite(x=0,y=0,e=1.): night(0);light((x-1.4,y-2.5,2.7),(x,y,1.3),66*e,.5,(.62,.74,1));light((x+1.5,y-1.8,2.2),(x,y,1.3),34*e,.4,(1,.66,.28))
def spoon(p): e=emp((0,-.05,-.66),p.arm[1],(.2,0,0));w=mat('sbdw',(.55,.34,.18),.6);cyl((0,0,-.10),.025,.75,w,e,v=10);sph((0,0,-.52),(.10,.04,.14),w,e,seg=14);return e
def fries(loc,p=None,k=1.):
    e=emp(loc,p);e.scale=(k,)*3;box((0,0,0),(.30,.16,.30),mat('frb',(.85,.06,.04),.6),e,.02);y=mat('frf',(1,.66,.12),.6);r=random.Random(5);s_=[box((-.11+.037*i,.03*(-1)**i,.20+.05*(i%3)),(.03,.03,.26),y,e,.004,(0,r.uniform(-.15,.15),0)) for i in range(7)];return e
def carry(h,T,run=2.8):
    """runs and holds the chicken in front of the chest"""
    h.walk(T,run,1.);[setattr(a,'rotation_euler',(-1.25,(1,-1)[j]*.22,0)) for j,a in enumerate(h.arm)]
def ride(hen,h,T,dz=.58,dy=-.52): r=h.r;a=r.rotation_euler[2];hen.e.location=(r.location.x-dy*sin(a),r.location.y+dy*cos(a),r.location.z+dz+.04*abs(sin(T*17)))
# ------------------------------------------------------------------ 0 1 2
def flyl2():
    daystreet();X=[];V=('I AM RICH','I CAN FLY','I LOVE MATH','I AM 7 FEET','I AM FINE','I DID IT')
    for i in range(8): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.7*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);X.append((p,Bub(V[i%6],(x,y,2.45),.29) if i<6 else None))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-6.2,2.7),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,(p,b) in enumerate(X):
            p.walk(T+i*.3,1.1,.4);p.face('joy',.6*abs(sin(T*12+i)),1,'open');p.r.location.y=p.x0.y+(.6 if p.rz else -.6)*T
            if b: b(t,.1+.09*i);b.e.location.y=p.r.location.y-.05
        c(ease(k),T)
    return u
def liar_():
    daystreet();h=hero((-.10,0,0),.1);litup(0,0,1.2);a=one_(1,(1.15,.9,0),-.5);w=tw(0,4,'liar_');b=Bub(['I CLEANED','MY ROOM'],(.02,-.05,2.55),.21);c=S3(((.5,-3.9,1.4),(.1,0,1.55)),((0,-3.0,1.5),(0,0,1.78)),27,focus=at(h),f=2.6)
    def u(k,t,T): b(t,.05);h.pose((.9,.5),(.9,.5),head=(-.02,.12*sin(T*5),0));h.face('joy',.6*abs(sin(T*12)),1,'open');h.look(.8*sin(T*4),0);a.pose((.3,.2),(1.85,-.5),head=(0,.1,0));a.face('neutral',0,1,'open');a.look(-.7,0);c(ease(k),T)
    return u
def twelve_():
    nite(0,0,1.);K=Clock((0,1.2,2.2),1.5);light((0,-2.6,3.2),(0,1,2.2),90,.5,(1,.84,.55));c=shake(S3(((.3,-4.4,1.3),(0,1,1.9)),((0,-2.6,1.9),(0,1,2.2)),27,focus=(0,1.1,2.2),f=5.),.015)
    def u(k,t,T): K(-1+min(1,t/.45),t*60);c(ease(k),T)
    return u
def teachs():
    klass('TEST TODAY',2.30,.34);p=prof((.1,.15,0));h=hero((-1.0,-.75,0),pi*.75);c=S3(((.5,-3.9,1.5),(0,0,1.45)),((.1,-3.0,1.5),(0,0,1.55)),27,focus=at(p),f=2.8)
    def u(k,t,T): p.pose((.3,.2),(1.4+.15*sin(T*9),.1),head=(0,.06*sin(T*4),0));p.face('happy',.6*abs(sin(T*12)),1,'open');h.pose((1.2,-.3),(1.2,-.3),head=(.25,0,0));c(ease(k),T)
    return u
def boasts():
    klass('TEST TODAY',2.30,.34);p=prof((0,.05,0));w=tw(1,12,'boasts');b=Bub(['I HAVE EYES IN THE','BACK OF MY HEAD'],(0,-.25,2.52),.155);c=S3(((-.3,-3.0,1.5),(0,0,1.65)),((.0,-2.5,1.55),(0,0,1.80)),27,focus=at(p),f=2.4)
    def u(k,t,T): b(t,.05);p.pose((.3,.2),(1.9,-.75),head=(.03,.08*sin(T*6),0));p.face('angry' if t<w else 'joy',.7*abs(sin(T*12)),1,'open');c(ease(k),T)
    return u
def backeyes():
    """he writes on the board, and the back of his head looks at us"""
    klass('NO PHONES!',2.30,.34);p=prof((.15,.15,0),pi);h=hero((-.85,-.95,0),pi*.86);K=flat('beyk',(.02,.015,.02),1.);W=mat('beyw',(.93,.93,.92),.3);I=mat('beyi',(.35,.16,.03),.3);E=[]
    for d in(-1,1):
        e=emp((d*.15,.40,.30),p.h);E.append(e);disc(.125,.118,K,e,(0,.05,0));disc(.110,.104,W,e,(0,.058,0));g=emp((0,0,0),e);disc(.066,.072,K,g,(0,.064,0));disc(.054,.060,I,g,(0,.069,0));disc(.032,.038,K,g,(0,.074,0));disc(.018,.018,W,g,(.02,.079,.025))
        E[-1]=(e,g)
    f=emp((0,-.08,-.60),h.arm[0],(1.4,0,0));box((0,0,0),(.22,.04,.36),mat('ktx',INK),f,.02);w=tw(2,1,'backeyes');q_=tw(2,4,'backeyes');kl(0,-1.0,.6);c=S3(((-.15,-3.6,1.5),(-.1,0,1.5)),((.15,-2.1,1.6),(.10,0,1.68)),28,focus=lambda:(.15,-.3,1.6),f=2.4)
    def u(k,t,T):
        o=back((t-w+.1)/.3) if t>w-.1 else .03;bl=.1 if (t*1.1)%1>.92 else 1
        for e,g in E: e.scale=(1,1,max(.03,o*bl));g.location=(.035*(sin(T*3) if t<q_ else .9),0,-.02)
        p.pose((.2,.1),(1.5+.1*sin(T*9),.3+.2*sin(T*5)),head=(0,0,0));s=ease((t-w)*4);h.pose((1.2-.9*s,-.2),(1.2-.9*s,-.2),head=(.3-.35*s,0,0),lean=(-.06*s,0,0));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 3 4: the duck
def gsays():
    klass('HOMEWORK?',2.30,.36);g=gregg((-.15,-.15,0),.05);p=prof((1.25,.2,0),-.45);w=tw(3,5,'gsays');b=Bub(['A GIANT DUCK','ATE IT'],(-.15,-.35,2.42),.19);c=S3(((-.5,-3.7,1.5),(.2,0,1.5)),((.0,-2.9,1.5),(.05,0,1.68)),27,focus=at(g),f=2.8)
    def u(k,t,T): b(t,w-.5);s=.15*sin(T*8);g.pose((.9,1.1+s),(.9,1.1-s),head=(-.03,.08*sin(T*5),0));g.face('joy',.7*abs(sin(T*12)),1,'open');g.look(.7*sin(T*3),0);p.pose((.9,-.35),(.9,-.35),head=(.06,0,0));p.face('angry',0,1,'open');p.look(-.7,0);c(ease(k),T)
    return u
def duckcome():
    """the duck is as high as the houses"""
    nite(0,-1,1.1);light((-2.2,-3.5,5),(0,5,3.),420,.8,(1,.80,.5));d=memes.duck((.0,9,0),0,15.);g=gregg((-.45,-1.1,0),pi-.3);c=shake(S3(((.9,-4.6,1.0),(0,4,2.1)),((.5,-3.9,1.1),(0,3,2.2)),24,focus=(0,2.,2),f=8.),.018)
    def u(k,t,T): a=T*5;d.location=(0,8.5-4.5*k,.15*abs(sin(a)));d.rotation_euler=(0,.07*sin(a),.06*sin(a));g.pose((.6,.8*k+.3),(.6,.8*k+.3),head=(-.18,0,0),lean=(-.06,0,0));c(k,T)
    return u
def duckeat():
    nite(0,0,1.25);light((-2.,-3.4,3.5),(0,1.,1.4),170,.7,(1,.82,.55));d=memes.duck((.15,1.7,0),0,9.);g=gregg((1.25,-.45,0),-.55);a=emp((-.15,-.55,.72));box((0,0,0),(.46,.62,.03),mat('ktwb',(.95,.95,.92),.5),a,.004);word('MATH',(0,-.10,.02),.15,NR(),a,(0,0,0),.004);dk=emp((-.15,-.45,0));w_=mat('sbdw',(.55,.34,.18),.6);box((0,0,.66),(.95,.60,.07),w_,dk,.02);[box((x*.42,y*.24,.32),(.06,.06,.62),w_,dk,.01) for x in(-1,1) for y in(-1,1)];bk=emp((-1.15,-.1,0),None,(0,0,.5));bike_(bk);W=[tw(4,i,'duckeat')-.05 for i in(9,12,15)];P_=[Puff((-.15,-.55,.9),.5,8),Puff((-.15,-.45,.5),.8,10),Puff((-1.1,-.1,.5),.8,10)];c=S3(((.5,-5.0,1.6),(0,.5,1.35)),((.0,-4.5,1.5),(0,.5,1.35)),25,focus=(0,-.2,1.2),f=5.)
    def u(k,t,T):
        n=sum(t>x for x in W)
        for i,(o,x,p) in enumerate(zip((a,dk,bk),W,P_)): o.scale=((.001 if t>x else 1),)*3;p(t-x)
        if i and n<1: pass
        q=max([0]+[math.exp(-((t-x)/.13)**2) for x in W]);d.rotation_euler=(.50*q,0,(-.25 if n>=2 else -.05)*(1 if t>W[1]+.3 else 0));d.location.y=1.9-.5*q
        g.pose((.5,1.9),(.5,1.9),head=(-.08,.08*sin(T*12),0));g.face('shock',.5,1,'open');g.look(-.8,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 5 6 7
def gflex():
    daystreet();g=gregg((.15,0,0),-.05);h=hero((-.95,.25,0),.5);sunlit(0,0,1.1);gl=emp((0,-.04,.02),g.f);[box((d*.16,-.03,0),(.25,.03,.15),mat('ktx',INK),gl,.03) for d in(-1,1)];box((0,-.03,.03),(.12,.02,.03),mat('ktx'),gl,0);w=tw(5,7,'gflex');H_=[heartp() for _ in range(5)];c=S3(((.4,-3.4,1.2),(0,0,1.4)),((.1,-2.6,1.4),(.05,0,1.58)),27,focus=at(g),f=2.4)
    def u(k,t,T):
        gl.scale=(1,)*3;g.pose((.9,-.35),(1.6,-.45),head=(-.08,.05*sin(T*4),.08));say(g,'G',T,'joy','open');h.pose((.2,.1),(.3,.2),head=(0,.08,0));h.face('neutral',0,h.idle(T),'open');h.look(.7,0)
        for i,o in enumerate(H_): q=(T*.7+i/5)%1;o.location=(.15+.75*cos(i*2.4),-.1,1.5+1.1*q);o.scale=(max(.001,sin(pi*q)) if t>w-.3 else .001,)*3
        c(ease(k),T)
    return u
def gfcome():
    """67 missed calls"""
    daystreet();g=gregg((-.62,-.15,0),.75);a=anna((.45,.15,0),-.35);litup(0,0,1.2);f=emp((0,-.10,-.62),a.arm[1],(1.5,0,0));n=Num(('67 MISSED CALLS',),None,(.05,-.0,2.45),.20);w=tw(6,4,'gfcome');c=shake(S3(((.3,-3.8,1.4),(0,0,1.5)),((.15,-2.8,1.5),(.05,0,1.68)),27,focus=at(a),f=2.6),.008)
    box((0,0,0),(.20,.04,.34),mat('ktx',INK),f,.02);box((0,-.022,0),(.17,.01,.30),flat('phgl',(.3,.7,1),1.),f,0)
    def u(k,t,T): n(0,t,w);[setattr(o,'hide_render',t<w-.1) for o in n.O+n.B];a.pose((.5,.7),(1.45+.1*sin(T*14),.15),head=(.05,.05*sin(T*9),0),lean=(.06,0,0));say(a,'T',T,'angry','open');a.look(-.5,0);g.pose((.9,.5),(.9,.5),head=(-.10,0,0),lean=(-.09,0,0));g.face('shock',0,1,'open');g.look(.6,.2);c(ease(k),T)
    return u
def mouths():
    """everybody keeps the mouth shut with both hands"""
    nite(0,0,1.1);P_=[one_(1,(-1.05,.5,0),.15),hero((0,-.15,0)),one_(6,(1.05,.5,0),-.15),prof((-.55,1.9,0)),rosa3((.65,1.9,0))];tp=mat('viltape',(.80,.80,.78),.5);TP=[(box((0,-.055,-.155),(.30,.03,.09),tp,p.f,.005,(0,.5,0)),box((0,-.065,-.155),(.30,.03,.09),tp,p.f,.005,(0,-.5,0))) for p in P_];c=S3(((-.9,-4.3,1.4),(0,0,1.45)),((.3,-3.6,1.45),(0,0,1.5)),26,focus=(0,-.3,1.5),f=3.4)
    def u(k,t,T):
        e=ease((t-.25)*4)
        for i,p in enumerate(P_): [setattr(o,'hide_render',t<.3+.07*i) for o in TP[i]];p.pose((.3+.5*e,.1+.5*e),(.3+.5*e,.1+.5*e),head=(.02,0,.10*sin(T*3+i)));p.face('shock' if e>.3 else 'neutral',.5*(1-e),1,'open');p.look(.9*sin(T*3+i*1.3),0)
        c(ease(k),T)
    return u
def c1159():
    nite(0,0,.9);K=Clock((0,1.2,2.0),1.10);n=Num(('11:59',),None,(0,1.0,3.42),.50);light((0,-2.4,3.),(0,1,2.),80,.5,(1,.84,.55));c=S3(((-.3,-3.9,1.5),(0,1,1.75)),((0,-3.2,1.6),(0,1,1.78)),27,focus=(0,1.1,2.2),f=5.);w=tw(7,10,'c1159')
    def u(k,t,T): K(-1,int(t*2)*1. +40);n(0,t,w);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 8 9 10 11: the phone
def _nroom(k=1.): nightroom(k);light((-1.1,-2.1,2.4),(0,0,1.4),52,.4,GLOW);light((1.3,-2.2,2.4),(0,0,1.3),22,.4,(.6,.72,1))
def phone_(p,loc,rot=(0,0,0),k=1.,crack=False):
    e=emp(loc,p,rot);e.scale=(k,)*3;box((0,0,0),(.30,.05,.56),mat('ktx',INK),e,.03);box((0,-.028,0),(.26,.01,.50),flat('phgl',(.3,.7,1),1.),e,.01)
    if crack: [tube([(0.02,-.036,.05),(.06*a,-.036,.05+.09*b),(.13*a,-.036,.05+.20*b)],.005,flat('crk',(.02,.02,.03),1.),e) for a,b in((1,1),(-1,.9),(.9,-1),(-.9,-1.2),(1,.1))]
    return e
def lilyph():
    _nroom();l=lily((.05,-.1,0));bed(-1.2,.45,1.1,(.90,.50,.05));f=phone_(None,(.05,-.66,.80),(-.45,0,0),.72);L=light((.05,-1.0,1.0),(.05,0,1.3),2.5,.2,(.5,.75,1));w=tw(8,6,'lilyph');c=S3(((.6,-3.6,1.5),(0,0,1.2)),((.1,-2.6,1.4),(.03,0,1.22)),27,focus=at(l),f=2.4)
    def u(k,t,T): s=sin(T*16);l.pose((.95+.05*s,-.25),(.95-.05*s,-.25),head=(.14,.10*sin(T*4),0));l.face('joy',.3,1,'open');l.look(.4*sin(T*6),-.6);f.rotation_euler=(-.35,.25*sin(T*4),0);f.location.z=.80+.02*s;c(ease(k),T)
    return u
def brokeph():
    _nroom(.9);l=lily((.45,.55,0),-.2);f=phone_(None,(0,-.2,1.6),(0,0,0),1.5);f2=phone_(None,(-.1,-.55,.10),(-pi/2+.28,.25,.2),1.7,True);f2.scale=(.001,)*3;w=tw(8,7,'brokeph')+.12;S_=[sph((0,0,0),.025,flat('gls',(.6,.85,1),1.3),None,seg=6) for _ in range(14)];c=shake(S3(((.2,-3.0,1.3),(0,0,.95)),((-.05,-2.1,1.25),(-.03,-.3,.45)),27,focus=(0,-.5,.5),f=3.),.006)
    def u(k,t,T):
        q=min(1,t/w);f.location=(-.1,-.5,1.55-1.45*q*q);f.rotation_euler=(-.4-4.*q,.8*q,0);z=t>=w;f.scale=((.001 if z else 1.5),)*3;f2.scale=((1.7 if z else .001),)*3
        for i,o in enumerate(S_): r=max(0,t-w);a=i*2.4;o.hide_render=not z or r>.6;o.location=(-.1+1.2*r*cos(a),-.55+1.0*r*sin(a),.12+1.9*r*(.6+.4*(i%3))-4.5*r*r)
        l.pose((.9,.3),(.9,.3),head=(.16,0,0),lean=(.05,0,0));l.face('shock',0,1,'open');l.look(-.3,-.9);c(ease(k),T)
    return u
def lsorry():
    _nroom();l=lily((0,0,0));f=phone_(None,(.0,-.60,.72),(-.35,0,.0),.66,True);c=S3(((.3,-2.9,1.4),(0,0,1.25)),((.05,-2.1,1.35),(0,0,1.32)),28,focus=at(l),f=2.2)
    def u(k,t,T): l.pose((.85,-.2),(.85,-.2),head=(.06,.06*sin(T*6),0));say(l,'L',T,'cry','open');l.tear(T,1);l.look(0,.5);c(ease(k),T)
    return u
def kangry():
    """he gets red, steam comes out of the ears"""
    _nroom(.9);h=hero((0,0,0));R_=light((0,-1.6,1.3),(0,0,1.5),0,.4,(1,.10,.04));w=tw(10,7,'kangry');m=flat('puf',(.80,.80,.86),.85);P_=[sph((0,0,0),.1,m,None,seg=12) for _ in range(12)];c=shake(S3(((.3,-3.0,1.4),(0,0,1.5)),((0,-1.7,1.5),(0,0,1.58)),28,focus=at(h),f=2.),.006)
    def u(k,t,T):
        e=ease(k*1.3);R_.data.energy=60*e;h.pose((.3+.4*e,.3),(.3+.4*e,.3),head=(.08*(1-e),.02*sin(T*40)*e,0),sq=0);h.face('angry',.5*e*abs(sin(T*9)),1,'open',1+.1*e)
        for i,o in enumerate(P_): d=(-1,1)[i%2];q=(T*1.8+i/12)%1;o.hide_render=e<.35;o.location=(d*(.36+.55*q),.0,1.62+.35*q);o.scale=(.02+.11*q*(1.2-q),)*3
        c(ease(k),T)
    return u
def _shout(): _nroom(1.);h=hero((-.62,-.05,0),.75);l=lily((.66,.1,0),-.75);light((-.9,-1.7,1.6),(-.4,0,1.5),26,.4,(1,.22,.10));return h,l
def notsis():
    h,l=_shout();v=Wave((-.15,-.35,1.45),5);c=shake(S3(((-.1,-3.5,1.4),(0,0,1.4)),((-.25,-2.7,1.5),(-.12,0,1.48)),27,focus=at(h),f=2.8),.02)
    def u(k,t,T): h.pose((.3,.3),(1.5+.08*sin(T*16),-.1),head=(.04,0,0),lean=(.10,0,0));say(h,'K',T,'angry','open');h.look(.6,-.2);l.pose((.7,-.2),(.7,-.2),head=(-.10,0,0),lean=(-.06,0,0));l.face('shock',0,1,'open');l.look(-.6,.4);v(t,5.,.12);c(ease(k),T)
    return u
def chickw():
    h,l=_shout();w=tw(11,8,'chickw');b=Bub('CHICKEN!',(.48,.1,2.12),.19,-1);c=shake(S3(((.5,-2.9,1.4),(.3,0,1.35)),((.55,-2.2,1.35),(.45,0,1.32)),28,focus=at(l),f=2.4),.015)
    def u(k,t,T): b(t,w-.15);h.pose((.3,.3),(1.5+.08*sin(T*16),-.1),head=(.04,0,0),lean=(.10,0,0));say(h,'K',T,'angry','open');h.look(.6,-.2);l.pose((.7,-.2),(.7,-.2),head=(.05*k,0,0),lean=(-.06,0,0));l.face('shock' if t<w else 'cry',0,1,'open');l.tear(T,1 if t>w else 0);l.look(-.6,.4);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 12 13: midnight
def sawclk():
    _nroom(.8);K=Clock((.55,1.10,2.05),.62);h=hero((-.55,.0,0),pi-.75);n=Num(('11:59',),None,(.55,.95,2.84),.30);w=tw(12,5,'sawclk');light((.4,-1.2,2.7),(.5,1,2.),30,.4,(1,.84,.55));c=S3(((-.5,-3.5,1.5),(0,.4,1.55)),((.1,-1.9,1.75),(.42,.8,1.83)),28,focus=lambda:(.5,1.,2.),f=2.6)
    def u(k,t,T): K(-1,int(T*2)*6%60);n(0,t,w);h.pose((.3,.15),(.3,.15),head=(-.10,0,0));c(ease(k),T)
    return u
def chick_():
    """a puff of smoke, and there stands a chicken with her hair"""
    _nroom(1.);l=lily((.10,0,0));H=Hen((.10,-.05,0),0,.98);w=tw(13,3,'chick_');P_=Puff((.10,-.35,.9),1.15,18);h=hero((-1.05,.2,0),.9);L=light((.1,-1.5,2.2),(.1,0,1.),22,.4,(1,.84,.55));c=S3(((.3,-3.6,1.3),(0,0,1.15)),((.08,-2.5,1.25),(.06,0,1.12)),27,focus=(.1,-.3,1.2),f=2.6)
    def u(k,t,T): z=t>w+.10;l.r.scale=((.001 if z else .86),)*3;H.e.scale=((.98*back((t-w)/.35) if z else .001),)*3;P_(t-w);l.pose((.3,.2),(.3,.2),head=(-.05,0,0));l.face('cry',0,1,'open');H(T,'shock' if t<w+1. else 'neutral',bok(T)*(t>w+.8),.0 if t<w+.9 else .8,look=(0,-.4 if t<w+.9 else .2),head=(.12 if t<w+.9 else 0,.1*sin(T*3),0));h.pose((.9,.5),(.9,.5),head=(-.08,0,0));h.face('shock',.3,1,'open');h.look(.6,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 14 15 16: mom
def _mroom(): room();kl(0,0,.9);light((-1.2,-2.4,2.5),(0,0,1.4),30,.5,(1,.84,.6))
def momlook():
    _mroom();h=hero((-.25,-.15,0),.1);m=mama((1.05,.45,0),-.5);H=Hen((0,0,0),0,.62);c=shake(S3(((.1,-3.9,1.4),(.15,0,1.4)),((-.05,-3.0,1.45),(.1,0,1.42)),27,focus=at(h),f=2.8),.01)
    def u(k,t,T): h.pose((1.3,-.12),(1.3,-.12),head=(-.04,.06*sin(T*9),0));say(h,'K',T,'shock','open');H.e.location=(-.25,-.72,.66+.04*abs(sin(T*9)));H(T,'neutral',bok(T),.35,look=(.5*sin(T*3),0));m.pose((.5,.7),(.5,.7),head=(.02,.06,0));m.face('neutral',0,m.idle(T),'open');m.look(-.7,0);c(ease(k),T)
    return u
def nolies():
    _mroom();m=mama((.2,0,0),-.15);h=hero((-.95,-.1,0),.85);c=S3(((.2,-3.1,1.5),(0,0,1.5)),((.15,-2.5,1.52),(.08,0,1.58)),27,focus=at(m),f=2.4)
    def u(k,t,T): m.pose((.5,.9),(1.7+.15*sin(T*11),.05),head=(.06,.06*sin(T*5),0));say(m,'M',T,'angry','open');m.look(-.5,-.2);h.pose((.3,.2),(.3,.2),head=(-.05,0,0));h.face('sad',0,1,'open');h.look(.6,.3);c(ease(k),T)
    return u
def nicech():
    """mom looks at the chicken, very interested"""
    _mroom();m=mama((.42,.25,0),-.35);H=Hen((-.42,-.1,0),.45,.92);c=S3(((-.4,-3.3,1.3),(0,0,1.3)),((-.1,-2.6,1.35),(0,0,1.35)),27,focus=at(m),f=3.)
    def u(k,t,T): m.pose((1.0,-.3),(1.0,-.3),head=(.20,0,.2),lean=(.10,0,0));say(m,'M',T,'joy','open');m.look(-.7,-.6);H(T,'happy',bok(T),.4,look=(.7,.5),head=(-.10,.12*sin(T*4),0));c(ease(k),T)
    return u
def soupm():
    _mroom();m=mama((0,0,0));p=pot_((0,-.72,.52),.46,.50);box((0,-.75,.26),(1.5,.8,.52),mat('sbdw',(.55,.34,.18),.6),None,.03);spoon(m);w=tw(15,12,'soupm');b=Bub(['CHICKEN','SOUP'],(.62,.1,2.30),.17,-1);L=light((0,-1.7,.9),(0,0,1.6),24,.3,(1,.45,.12));c=S3(((-.3,-3.3,1.5),(0,0,1.45)),((0,-2.5,1.55),(.03,0,1.62)),27,focus=at(m),f=2.4)
    def u(k,t,T): b(t,w-.35);m.pose((.9,.7),(1.1+.12*sin(T*7),.5),head=(.02,.08*sin(T*5),0));say(m,'M',T,'joy','open');L.data.energy=20+6*sin(T*13);c(ease(k),T)
    return u
def souph():
    _mroom();h=hero((0,.05,0));H=Hen((0,-.72,.5),0,.66);c=shake(S3(((.2,-2.9,1.4),(0,0,1.45)),((0,-2.0,1.45),(0,0,1.45)),28,focus=at(h),f=2.4),.018)
    def u(k,t,T): h.pose((1.25,-.15),(1.25,-.15),head=(-.04,0,.30*sin(T*13)*(t>.5)));say(h,'K',T,'shock','open');H.e.location=(0,-.58,.50);H(T,'shock',bok(T,1.4),.9,head=(0,0,.25*sin(T*13)*(t>.5)));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 17 18: the chase
def grabs():
    daystreet();h=hero((0,4,0));H=Hen((0,0,0),0,.66);light((0,-1.,2.4),(0,1.4,1.2),95,.6,(1,.84,.6));c=shake(S3(((.5,-3.1,1.1),(0,2,1.35)),((-.1,-2.9,1.2),(0,1,1.4)),25,focus=at(h),f=3.),.02)
    def u(k,t,T): carry(h,T);h.r.location.y=2.9-2.7*k;h.face('shock',.5,1,'open');ride(H,h,T,.50);H(T,'shock',bok(T,1.5),.9,head=(0,.1*sin(T*8),0));c(k,T)
    return u
def behind_():
    daystreet();h=hero((-.35,1,0),.0);H=Hen((0,0,0),0,.66);m=mama((.55,4,0));pt=pot_((0,0,0),.48,.60);sp=spoon(m);light((0,-1.6,2.6),(0,1.,1.2),110,.6,(1,.84,.6));c=shake(S3(((1.3,-4.2,1.2),(.1,1,1.35)),((.9,-3.6,1.25),(.1,1,1.4)),25,focus=at(h),f=4.5),.02)
    def u(k,t,T): carry(h,T);h.r.location.y=.9-.7*k;h.face('shock',.5,1,'open');h.look(.8,0);ride(H,h,T,.50);H(T,'shock',bok(T,1.5),.9);m.walk(T+.2,2.6,.9);m.r.location.y=4.2-1.9*k;m.arm[0].rotation_euler=(-1.3,-.1,0);m.arm[1].rotation_euler=(-.3,-(2.1+.2*sin(T*9)),0);m.face('joy',.6,1,'open');pt.location=(m.r.location.x-.12,m.r.location.y-.72,.62+.05*abs(sin(T*16)));c(ease(k),T)
    return u
def bigpot():
    """mom lifts a pot as big as a car"""
    daystreet();m=mama((0,0,0));pt=pot_((0,0,2.05),1.15,1.25);sunlit(0,0,1.3);w=tw(17,15,'bigpot');c=S3(((.3,-3.2,1.2),(0,0,1.5)),((-.3,-5.6,.9),(0,0,1.95)),25,focus=at(m),f=4.)
    def u(k,t,T): s=.04*sin(T*9);m.pose((.1,2.75+s),(.1,2.75+s),head=(0,.05*sin(T*6),0));m.face('joy',.4,1,'open');pt.location=(s*.5,0,2.0);pt.rotation_euler=(0,s,0);c(ease(k*1.2),T)
    return u
def hidbus():
    daystreet();b=bus((0,1.6,0));h=hero((-.35,.35,0),.1);H=Hen((.5,.15,0),-.15,.85);hat=emp((0,-.0,.74),H.p.h);k_=mat('hatb',(.10,.13,.28),.8);cyl((0,0,.14),.24,.26,k_,hat,v=24);cyl((0,0,.01),.38,.03,k_,hat,v=28);light((-1.6,-3.2,2.6),(0,.4,1.2),110,.6,(1,.82,.55));m=mama((2.6,-.6,0),pi/2);c=S3(((.9,-5.0,1.4),(0,.5,1.35)),((.1,-4.0,1.35),(.05,.4,1.25)),26,focus=at(h),f=4.)
    def u(k,t,T): h.pose((.2,.1),(.2,.1),head=(0,0,0));h.face('neutral',0,1,'open');h.look(.9*sin(T*5),.6);H(T,'neutral',0,.0,look=(.9*sin(T*5+1),0));m.walk(T,2.2,.7);m.r.location.x=2.6-4.4*k;m.r.location.y=-1.0 if 0 else -.95;m.r.rotation_euler[2]=-pi/2;m.face('neutral',0,1,'open');c(ease(k),T)
    return u
def hidsch():
    """she sits in class like a normal girl, she has the best answer"""
    klass('WHO KNOWS 6 + 1?',2.30,.24);p=prof((1.35,.35,0),-.55);H=Hen((-.15,-.1,.16),.1,.85);h=hero((-1.05,-.15,0),.3);w_=mat('sbdw',(.55,.34,.18),.6);box((-.15,-.62,.66),(1.0,.45,.07),w_,None,.02);[box((-.15+x*.42,-.62,.32),(.06,.06,.62),w_,None,.01) for x in(-1,1)];[box((-.15+d*.17,-.10,.865+.48),(.10,.02,.16),mat('bowp',(1,.25,.5),.6),None,.02) for d in()];c=S3(((.5,-4.0,1.5),(.05,0,1.35)),((.0,-3.1,1.5),(0,0,1.4)),27,focus=H.at(),f=3.2)
    def u(k,t,T): H(T,'joy',.3*bok(T),0);f=2.0+.3*sin(T*12);H.w[1].rotation_euler=(0,-f,0);h.pose((1.6,-.6),(.2,.1),head=(.20,0,.2));h.face('neutral',0,1,'shut');p.pose((.2,.1),(1.4,.1),head=(0,.1,0));p.face('happy',0,p.idle(T),'open');p.look(-.7,0);c(ease(k),T)
    return u
def loudch():
    daystreet();H=Hen((.28,0,0),-.05,.92);h=hero((-.55,.1,0),.35);litup(0,0,1.2);w=tw(18,13,'loudch');v=Wave((.28,-.75,1.15),6);b=Bub('BOK BOK BOOOK!',(.15,-.1,2.28),.19,1);m=mama((1.9,4.8,0),-.35);c=shake(S3(((.2,-3.6,1.4),(0,0,1.35)),((.05,-3.0,1.45),(0,0,1.45)),27,focus=H.at(),f=3.),.010)
    def u(k,t,T): z=t>w;b(t,w);v(t-w if z else -9,6.,.14) if z else [None];H(T,'neutral' if not z else 'joy',(1 if sin(T*14)>-.4 else .2)*z,1.*z,look=(.8*sin(T*4)*(not z),0),head=(-.18*z,0,0));h.pose((.3,.2),(1.5,-.5) if z else (1.9,-.7),head=(0,0,0));h.face('shock' if z else 'neutral',.3*z,1,'open');h.look(.7,-.3);m.pose((.3,.2),(.3,2.2+.2*sin(T*9)));m.face('joy',0,1,'open');c(ease(k),T)
    return u
# ------------------------------------------------------------------ 19 20: still Lily
def _bench(hx=-.45,x=.48):
    daystreet();bench(0,.45);light((-1.5,-2.2,2.4),(0,.2,1.2),70,.5,(1,.80,.50));h=hero((hx,.44,0),.15);H=Hen((x,.25,.36),-.2,.72);return h,H
def fries_():
    h,H=_bench(-.50,.42);F=fries((-.62,-.28,.66),None,.85);o=box((0,0,0),(.03,.03,.28),mat('frf',(1,.66,.12),.6),H.bk,.004,(pi/2,0,0));w=tw(19,3,'fries_');c=S3(((.4,-3.4,1.4),(0,.3,1.2)),((.0,-2.7,1.4),(0,.3,1.22)),27,focus=at(h),f=3.)
    def u(k,t,T):
        q=math.exp(-((t-w)/.16)**2);z=t>w;o.location=(0,-.28,0);o.hide_render=not z;h.sit((1.05,-.1),(1.05,-.1),(.05,0,-.25*ease((t-w-.2)*5)));h.face('angry' if t>w+.25 else 'happy',0,1,'open');h.look(.8 if z else 0,-.3)
        H(T,'joy' if z else 'neutral',.4*abs(sin(T*9)) if z else 0,.0,look=(-.8,-.1),head=(.30*q,0,-.6*q));H.e.location.x=.42-.32*q;H.e.rotation_euler=(0,-.25*q,-.25-.2*q);c(ease(k),T)
    return u
def sings():
    """she sings at night with a brush as a microphone"""
    _nroom(1.);bed(-.75,.35,1.2,(.90,.50,.05));h=hero((-.75,.55,.30));H=Hen((.55,-.05,0),-.15,.92);n_=[notep(.16) for _ in range(5)];c=S3(((.5,-3.7,1.5),(0,0,1.35)),((.05,-3.1,1.45),(0,0,1.38)),27,focus=H.at(),f=3.)
    def u(k,t,T):
        H(T,'joy',bok(T,1.3),.7,'happy',head=(-.14,.16*sin(T*6),0));h.pose((2.4,.05),(2.4,.05),head=(.06,0,0));h.pose((1.9,-.95),(1.9,-.95),head=(.05,.05*sin(T*9),0));h.face('angry',0,1,'open');h.look(.8,0)
        for i,o in enumerate(n_): q=(T*.8+i/5)%1;o.location=(.55+.9*(q-.3)*(-1)**i,-.3,1.6+.9*q);o.scale=(max(.01,sin(pi*q)),)*3
        c(ease(k),T)
    return u
def holdw():
    """seen from behind: a boy and a chicken, hand in wing, down the street"""
    daystreet();h=hero((-.36,0,0),pi);H=Hen((.42,0,0),pi,.88);litup(0,0,1.3);light((0,-2.6,2.2),(0,0,1),60,.5,(1,.76,.42));c=S3(((.2,-2.9,1.2),(0,1,1.2)),((0,-3.8,1.5),(0,2,1.3)),27,focus=lambda:tuple(h.r.location+Vector((0,0,1.2))),f=3.4)
    def u(k,t,T): h.walk(T,1.1,.35);h.r.location.y=H.e.location.y=.9*k;h.arm[1].rotation_euler=(0,-.62,0);H(T,'happy',0,0,walk=1.2,head=(0,0,.30));H.w[0].rotation_euler=(0,1.05,0);H.e.location.z=.03*abs(sin(T*7));h.h.rotation_euler=(.05,0,-.30);c(ease(k),T)
    return u
def stillily():
    h,H=_bench(-.45,.40);c=S3(((.5,-2.7,1.3),(.25,.3,1.2)),((.35,-2.0,1.3),(.30,.3,1.20)),28,focus=H.at(),f=2.2)
    def u(k,t,T): h.sit((.55,-.1),(.55,-.1),(.08,0,-.4));h.face('sad',0,1,'open');h.look(.7,0);H(T,'happy',0,0,look=(-.6,.4),head=(-.05,.10*sin(T*2),0));c(ease(k),T)
    return u
def toldher():
    h,H=_bench(-.45,.48);w=tw(20,12,'toldher');c=S3(((-.1,-2.9,1.35),(-.15,.3,1.25)),((-.3,-2.1,1.4),(-.25,.3,1.32)),28,focus=at(h),f=2.2)
    def u(k,t,T): h.sit((.9,-.35),(.9,-.35),(.14,0,-.15));h.face('cry',0,1,'open');h.tear(T,1);h.look(.2,-.5);H(T,'sad',0,0,look=(-.7,0) if t<w else (0,-.9),head=(.02+.20*ease((t-w)*3),0,0));H.e.location.x=.48-.16*ease((t-w)*2);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 21 22
def finnlie():
    daystreet();p=finn((0,.05,0));light((-1.4,-2.0,2.3),(0,0,1.4),60,.5,(1,.78,.5));h=hero((-.95,-.35,0),pi*.72);st=cyl((.42,-.42,.62),.03,1.25,mat('sbdw',(.55,.34,.18),.6),None,v=10);w=tw(21,4,'finnlie');c=S3(((.5,-3.1,1.4),(0,0,1.5)),((.05,-1.9,1.55),(.02,0,1.62)),28,focus=at(p),f=2.)
    def u(k,t,T): p.pose((.3,.2),(.95,-.05),head=(.05,.04*sin(T*2),0),lean=(.04,0,0));say(p,'F',T,'neutral','open');p.look(-.2,0);h.pose(*CALM,head=(-.05,0,0));c(ease(k),T)
    return u
def waitl2():
    daystreet();h=hero((0,0,0));H=Hen((.85,.35,0),-.4,.80);litup(0,0,1.1);w=tw(22,3,'waitl2');c=S3(((.3,-2.8,1.45),(.1,0,1.5)),((.05,-1.7,1.55),(.03,0,1.60)),28,focus=at(h),f=2.)
    def u(k,t,T): z=ease((t-w+.1)*5);h.pose((.3,.2),(1.9*(1-z)+.4*z,-.55*(1-z)+.5*z),head=(.06-.12*z,0,0));h.face('shock' if z>.4 else 'neutral',.3*z,1,'open',1+.14*z);h.look(.5*(1-z),.5*(1-z));H(T,'neutral',0,0,look=(-.6,.5),head=(0,.25,0));c(ease(k),T)
    return u
def logic_():
    """on the blackboard: girl = lie = girl at midnight"""
    klass('NEW PLAN',2.44,.22);r_=flat('chkr',(1,.20,.12),1.);g_=flat('chkg',(.25,1,.35),1.);A=word('NOT A CHICKEN',(.25,1.19,2.17),.19,mat('chk',(.95,.95,.90),.8,emit=.5));B=word('= LIE!',(.25,1.19,1.90),.23,r_);C_=word('= LILY!',(.25,1.19,1.62),.23,g_);h=hero((-1.02,-.05,0),.4);H=Hen((1.10,.10,0),-.45,.85);W=[tw(22,i,'logic_') for i in(10,13,16)];c=S3(((-.5,-3.9,1.5),(0,.4,1.55)),((.0,-3.0,1.6),(.03,.5,1.62)),27,focus=at(h),f=4.)
    def u(k,t,T): [setattr(o,'hide_render',t<w-.1) for o,w in zip((A,B,C_),W)];z=t>W[2];h.pose((.3,.2),(1.2,.75+.05*sin(T*6)) if not z else (.5,2.1),head=(-.03,.06*sin(T*5),0),z=.06*abs(sin(T*9))*z);h.face('joy',.5*abs(sin(T*12)),1,'open');h.look(.3,0);H(T,'joy' if z else 'neutral',bok(T)*z,1.*z,look=(-.6,.5),head=(-.05,.1*sin(T*3),0));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 23 24 25 26: the square
def again59():
    nite(0,0,.9);K=Clock((0,1.2,2.0),1.10);n=Num(('11:59',),None,(0,1.0,3.42),.50);light((0,-2.4,3.),(0,1,2.),80,.5,(1,.84,.55));w=tw(23,2,'again59');c=shake(S3(((.5,-3.6,1.2),(0,1,1.7)),((0,-3.0,1.6),(0,1,1.80)),27,focus=(0,1.1,2.2),f=5.),.008)
    def u(k,t,T): K(-1,(t*6)%60+8);n(0,t,w);c(ease(k),T)
    return u
def runsq():
    nite(0,0,1.3);h=hero((0,4,0));H=Hen((0,0,0),0,.66);light((0,-1.,2.4),(0,1.4,1.2),80,.6,(1,.80,.5));c=shake(S3(((-.5,-3.1,1.1),(0,2,1.35)),((.1,-2.9,1.2),(0,1,1.4)),25,focus=at(h),f=3.),.02)
    def u(k,t,T): carry(h,T,3.1);h.r.location.y=3.0-2.7*k;h.face('angry',.5,1,'open');ride(H,h,T,.50);H(T,'shock',bok(T,1.5),.9);c(k,T)
    return u
def faster_():
    """she already waits there, with the pot"""
    nite(0,0,1.2);m=mama((.15,.3,0));p=pot_((.15,-.65,0),.72,.82);spoon(m);h=hero((-1.1,-1.5,0),pi*.8);w=tw(23,10,'faster_');R_=light((.2,-1.6,.6),(.2,.2,1.6),40,.4,(1,.45,.12));c=shake(S3(((-.7,-4.4,1.3),(0,0,1.4)),((.0,-3.3,1.35),(.08,0,1.45)),26,focus=at(m),f=3.),.012)
    def u(k,t,T): m.pose((.5,.9),(.5,1.9+.15*sin(T*6)),head=(.10,0,.05*sin(T*3)));m.face('joy',.2,1,'open');m.look(-.3,0);h.pose((.9,.4),(.9,.4),head=(-.05,0,0),lean=(-.10,0,0));c(ease(k),T)
    return u
def _pot(k=.95,hen=True,z=.34):
    nite(0,0,1.15);p=pot_((0,-.35,0),.74,.80);H=Hen((0,-.35,z),0,k) if hen else None;light((-.9,-2.6,1.9),(0,-.2,1.3),46,.5,(1,.80,.5));return H
def intopot():
    H=_pot(.95);m=mama((.78,.45,0),-.45);h=hero((-1.15,.35,0),.6);w=tw(24,2,'intopot');P_=[sph((0,0,0),.05,mat('wtr',(.35,.60,.85),.1,emit=.3),None,seg=10) for _ in range(12)];c=shake(S3(((.4,-4.0,1.5),(.1,0,1.3)),((.1,-3.3,1.5),(.05,0,1.25)),27,focus=at(m),f=3.4),.01)
    def u(k,t,T):
        q=min(1,max(0,(t-.25)/max(.3,w-.1)));H.e.location=(lerp(.45,0,q),-.35,lerp(1.0,.34,q*q)+.45*sin(pi*q));H(T,'shock',bok(T,1.5),1.,head=(0,.15*sin(T*9),0));m.pose((1.3*(1-q)+.5,-.1+.7*q),(1.3*(1-q)+.5,-.1+.7*q),head=(.08,0,0));say(m,'M',T,'joy','open');m.look(-.5,-.3)
        for i,o in enumerate(P_): r=t-w-.15;a=i*2.4;o.hide_render=not 0<r<.55;o.location=(.5*cos(a)*(1+1.2*r),-.35+.5*sin(a)*(1+r),.85+2.4*r-5*r*r)
        h.pose((1.2,.3),(1.2,.3),lean=(.06,0,0));h.face('shock',.4,1,'open');h.look(.7,-.2);c(ease(k),T)
    return u
def stop2():
    nite(0,0,1.1);h=hero((0,0,0));light((.8,-2.,2.2),(0,0,1.4),32,.4,(1,.5,.2));v=Wave((0,-.42,1.42),6);X=word('STOP!',(0,.5,2.50),.62,NR(),ext=.05);w=tw(25,1,'stop2');b=Bub(['SHE IS NOT','A CHICKEN!'],(0,.1,2.45),.20);c=shake(S3(((0,-1.9,1.45),(0,0,1.6)),((0,-3.0,1.3),(0,0,1.68)),27,focus=at(h),f=2.4),.02)
    def u(k,t,T): z=t<w-.05;h.pose((1.5,.25) if z else (.9,.7),(1.5,.25) if z else (.9,.7),head=(-.06,.02*sin(T*30),0),lean=(.05,0,0));say(h,'K',T,'angry','open');v(t,7.,.14);X.scale=(max(.001,back(t/.18)) if z else .0001,)*3;b(t,w-.05);c(ease(k),T)
    return u
def sisbest():
    H=_pot(.95);h=hero((-.98,.05,0),.85);w=tw(25,11,'sisbest');c=S3(((-.3,-3.6,1.5),(-.3,0,1.35)),((-.15,-2.7,1.5),(-.35,0,1.42)),27,focus=at(h),f=2.8)
    def u(k,t,T): s=sin(T*6);h.pose((.6,.5),(1.45,-.15) if t<w else (.5,2.0),head=(-.02,.05*s,0),lean=(.07,0,0));say(h,'K',T,'cry','open');h.tear(T,1);h.look(.7,-.1);H(T,'shock' if t<w else 'sad',0,0,look=(-.8,.3),head=(-.08,.08*sin(T*2),0));c(ease(k),T)
    return u
def gcook():
    """Greg jumps in front of the pot, with a red rubber glove on his head"""
    H=_pot(.80,True,.30);H.e.location.y=.35;H.e.location.x=0;g=gregg((0,-1.25,0));r_=mat('henr',(.85,.04,.03),.5);gl=emp((0,.02,.70),g.h);box((0,0,.05),(.26,.14,.16),r_,gl,.05);[sph((-.11+.055*i,0,.20-.02*abs(i-2)),(.030,.04,.12),r_,gl,seg=10) for i in range(5)];m=mama((1.15,.55,0),-.5);light((-.6,-3.2,2.1),(0,-1,1.4),30,.4,(1,.84,.55));w=tw(26,8,'gcook');c=shake(S3(((.4,-5.0,1.4),(0,-.7,1.4)),((.0,-4.1,1.5),(0,-.9,1.5)),27,focus=at(g),f=3.4),.012)
    def u(k,t,T):
        q=min(1,t/.35);g.r.location=(lerp(-2.,0,q),-1.25,.35*sin(pi*q));z=t>w-.5;f=sin(T*16)
        g.pose((.3,1.55) if not z else (-.1,1.0+.45*f),(.3,1.55) if not z else (-.1,1.0+.45*f),.3*f*z,-.3*f*z,head=(-.04,.05*sin(T*9),0),z=.06*abs(f)*z);say(g,'G',T,'shock' if not z else 'joy','open')
        H(T,'shock',0,0,look=(0,0));m.pose((.6,.7),(.6,.7),head=(-.06,0,0));m.face('shock',0,1,'open');m.look(-.6,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 27 28 29 30
def bong_():
    nite(0,0,.9);K=Clock((0,1.2,2.25),1.55);light((0,-2.4,3.),(0,1,2.),90,.5,(1,.84,.55));w=tw(27,4,'bong_');c=S3(((0,-4.2,1.5),(0,1,2.0)),((0,-2.2,2.1),(0,1,2.25)),27,focus=(0,1.1,2.2),f=5.);X=emp((0,0,0))
    def u(k,t,T):
        z=t>=w;K(-1+min(1,max(0,t/max(.2,w)))**3 if not z else 0,min(0,(t-w)*6));c(ease(k),T)
        if z: shk(.9*math.exp(-(t-w)*5)*sin((t-w)*50))
    return u
def inpot():
    """the smoke goes away: Lily sits in the pot, a carrot on her head"""
    _pot(hen=False);l=lily((0,-.30,.28));o=mat('crtt',(1,.36,.03),.6);ca=emp((.10,-.10,.86),l.h,(.3,.55,0));cyl((0,0,0),.09,.50,o,ca,v=14,r2=.01);[sph((.03*d,0,-.25),(.02,.02,.09),mat('leaf9',(.06,.42,.06),.6),ca,(0,d*.4,0),seg=8) for d in(-1,0,1)];P_=Puff((0,-.55,1.2),1.25,20);h=hero((-1.10,.15,0),.8);m=mama((1.10,.35,0),-.7);c=S3(((.3,-3.7,1.5),(0,0,1.35)),((.03,-2.7,1.5),(0,0,1.38)),27,focus=at(l),f=2.8)
    def u(k,t,T): P_(t+.05);l.pose((.9,.3),(.9,.3),head=(.02,.10*sin(T*3),0));say(l,'L',T,'shock','open');l.look(-.5*(k<.5),-.6*(k>.5));[(p.pose((.8,.6),(.8,.6),head=(-.06,0,0)),p.face('shock',0,1,'open')) for p in(h,m)];h.look(.7,0);m.look(-.7,0);c(ease(k),T)
    return u
def mean_():
    _pot(hen=False);l=lily((.12,-.30,.28),-.30);h=hero((-.95,-.25,0),.95);c=S3(((-.1,-2.8,1.5),(.05,-.1,1.4)),((.05,-1.95,1.5),(.10,-.2,1.46)),28,focus=at(l),f=2.)
    def u(k,t,T): l.pose((1.0,-.15),(1.0,-.15),head=(.05,0,.0));say(l,'L',T,'sad','open');l.look(-.7,.2);h.pose(*CALM,head=(.10,0,0));h.face('sad',0,1,'open');h.look(.7,0);c(ease(k),T)
    return u
def worstl():
    nite(0,0,1.15);l=lily((.34,-.02,0),-.80);h=hero((-.36,0,0),.80);w=tw(30,1,'worstl');F=dust_((0,-.1,.9),(0,.1,2.6),34,(1,.66,.15),.02);light((-1.2,-2.4,2.2),(0,0,1.3),44,.5,(1,.72,.38));c=S3(((-.5,-3.4,1.4),(0,0,1.35)),((-.05,-2.3,1.5),(0,0,1.45)),28,focus=at(h),f=2.4)
    def u(k,t,T):
        F(T);clasp(h,l,T,hd=.06);h.h.rotation_euler[0]=.16;h.h.rotation_euler[2]=-.30;h.face('cry',.8*tk('K',T),1,'shut');h.tear(T,1);l.face('joy' if k>.45 else 'sad',0,1,'happy' if k>.45 else 'open');l.look(-.3,.3);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 31 32
def family_():
    daystreet();m=mama((.05,.55,0));h=hero((-.72,0,0),.12);l=lily((.62,-.1,0),-.12);sunlit(0,0,1.2);w=tw(31,2,'family_');c=S3(((-.5,-4.3,1.5),(0,0,1.4)),((.2,-3.3,1.5),(0,0,1.45)),26,focus=at(m),f=3.4)
    def u(k,t,T): s=sin(T*9);m.pose((.5,.85),(.5,.85),head=(.06,.04*sin(T*7),0));m.face('cry',0,1,'shut' if k<.5 else 'open');m.tear(T,1);l.pose((.5,1.9+.2*s),(.5,1.9-.2*s),z=.07*abs(s)*(t>w));l.face('joy',.4*abs(sin(T*12)),1,'open');h.pose((.2,.1),(1.1,.1));h.face('joy',0,1,'happy');c(ease(k),T)
    return u
def almost_():
    """the heads turn, slowly"""
    daystreet();h=hero((-.45,0,0),.05);l=lily((.45,-.05,0),-.05);litup(0,0,1.1);w=tw(31,9,'almost_');c=S3(((0,-3.1,1.45),(0,0,1.4)),((.05,-2.5,1.45),(0,0,1.42)),27,focus=at(h),f=2.6)
    def u(k,t,T): z=ease((t-w+.15)*3);[(p.pose(*CALM,head=(0,0,.75*z)),p.face('joy' if z<.4 else 'neutral',0,1,'open'),p.look(.9*z,0)) for p in(h,l)];c(ease(k),T)
    return u
def egg_():
    daystreet();H=Hen((0,.0,0),0,1.0,gregg);H.z=0.;litup(0,0,1.25);e=sph((.62,-.42,.17),(.13,.13,.17),mat('eggm',(.95,.86,.72),.4),None,seg=24);w=tw(32,6,'egg_');c=S3(((.3,-3.2,1.3),(0,0,1.1)),((.1,-2.5,1.2),(.08,0,1.05)),27,focus=H.at(),f=3.)
    def u(k,t,T): q=back((t-w+.1)/.25) if t>w-.1 else 0;e.scale=(max(.001,.13*q),max(.001,.13*q),max(.001,.17*q));e.location.z=.17+.25*max(0,sin(min(pi,(t-w+.1)*9)))*(t>w-.1);e.rotation_euler=(0,.2*sin(T*6),0);H(T,'neutral' if t<w else 'shock',1.3*tk('G',T),.5 if t>w else 0,look=(0,0) if t<w-.1 else (.7,-.9),head=(.0 if t<w else .12,.08*sin(T*3),.30*(t>w)));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 33
def yourw():
    """a normal street at night, the clock strikes, nothing happens"""
    nite(0,0,1.);K=Clock((0,3.4,3.1),1.25);light((0,-.6,3.8),(0,3,3.),90,.5,(1,.84,.55));P_=[one_(1,(-.95,.3,0),.1),one_(6,(.95,.5,0),-.1),rosa3((0,-.3,0))];c=S3(((.4,-5.2,1.5),(0,1,1.8)),((0,-4.4,1.5),(0,1,1.85)),25,focus=(0,.2,1.6),f=5.)
    def u(k,t,T): K(-1+min(1,t/2.) if t<2 else 0,t*6);[(p.walk(T+i*.3,1.,.2),p.face('happy',0,p.idle(T+i),'open')) for i,p in enumerate(P_)];c(ease(k),T)
    return u
def hears_():
    """she stands alone, she heard it"""
    _nroom(.9);l=lily((.10,0,0),-.05);b=Bub(['YOU ARE NOT','MY SISTER'],(-.15,.35,2.05),.15,-1);c=S3(((.3,-2.9,1.35),(.02,0,1.35)),((.1,-2.1,1.35),(.03,0,1.40)),28,focus=at(l),f=2.2)
    def u(k,t,T): b(t,.05);l.pose((.7,-.35),(.7,-.35),head=(.14,0,.12));l.face('sad',0,l.idle(T),'open');l.look(0,-.5);l.tear(T,1);c(ease(k),T)
    return u
def sorryto():
    daystreet();h=hero((-.40,0,0),.10);l=lily((.42,-.05,0),-.10);H=Hen((1.35,1.3,0),-.3,.85,gregg);sunlit(0,0,1.2);F=fries((.0,-.50,1.02),None,1.0);w=tw(33,22,'sorryto');c=S3(((0,-3.9,1.5),(.1,0,1.35)),((0,-2.9,1.5),(.03,0,1.40)),27,focus=at(h),f=3.4)
    def u(k,t,T): h.pose((.2,.1),(1.15,-.15),head=(0,.06*sin(T*3),0));h.face('happy' if t<w else 'joy',0,h.idle(T),'open');h.look(0 if t>1. else .7,0);l.pose((1.25,-.2),(.2,.1),head=(0,.07*sin(T*3+1),0));l.face('joy',0,1,'open' if t<w else 'happy');l.look(0,0);H(T,'neutral',bok(T),.25,walk=.6,look=(-.4,0));c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
