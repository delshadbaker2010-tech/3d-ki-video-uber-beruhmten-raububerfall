"""shots of "luck": a rain cloud for the unlucky ones, a clover for the lucky ones, the hospital, the broken mirrors"""
from words_shots import *
from words_shots import _wrap,_brek
import w3
KEEP=STILL=()
SH=[(0,0,'flyl'),(0,7,'split_'),(1,0,'twin_'),(1,4,'finds10'),(1,8,'loses10'),(2,0,'nobodyk'),(3,0,'gluck'),(3,7,'freep'),(4,0,'wonag'),(5,0,'tlunch'),(6,0,'mezero'),(6,5,'mycloud'),(6,13,'rainbed'),(7,0,'birds'),(7,5,'duckshoe'),(8,0,'somebod'),(8,10,'mad_'),(9,0,'write_'),(9,4,'mud_'),(9,12,'clock3'),(10,0,'askall'),(11,0,'hosp'),(11,7,'lsick'),(12,0,'calend'),(12,9,'calmon'),(13,0,'bikeb'),(13,5,'laughs'),(14,0,'washer'),(14,3,'better_'),(15,0,'nevercom'),(15,5,'sunny'),(15,11,'ten_'),(15,15,'bestl'),(16,0,'underst'),(16,4,'runs_'),(17,0,'docs'),(17,5,'nowake'),(18,0,'needbad'),(18,7,'ladders'),(18,12,'mirrors'),(19,0,'sixm'),(20,0,'still_'),(21,0,'gthrow'),(21,6,'pface'),(22,0,'drop_'),(22,7,'back_'),(23,0,'wetq'),(24,0,'home_'),(24,10,'solucky'),(25,0,'gonec'),(25,7,'ten2'),(25,11,'heart_'),(26,0,'garden'),(26,5,'there_'),(27,0,'turn_'),(28,0,'wouldy'),(28,3,'lastl')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/luck/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
# ------------------------------------------------------------------ things
class Cl:
    """a private rain cloud over one head"""
    def __init__(s,p=None,loc=(0,0,0),k=1.,dz=2.28,n=26,dark=.30):
        s.p=p;s.dz=dz;s.e=emp(loc);s.e.scale=(k,)*3;m=mat('clouo%.2f'%dark,(dark,dark*1.05,dark*1.25),1.);r=random.Random(3);s.C=[sph(l,(a,a*.8,a*.72),m,s.e,seg=20) for l,a in(((0,0,.02),.30),((-.28,.02,-.03),.22),((.29,.02,-.03),.23),((-.13,-.10,.13),.20),((.15,-.06,.15),.22),((.02,-.16,-.05),.22))]
        d=mat('ownd',(.45,.70,1),.3,emit=1.1);s.R=[(box((0,0,0),(.012,.012,.13),d,s.e,0),r.uniform(-.42,.42),r.uniform(-.30,.22),r.random()) for _ in range(n)];s.k=k
    def __call__(s,T,on=1.,h=None):
        if s.p is not None: q=s.p.r;s.e.location=(q.location.x,q.location.y,q.location.z+s.dz*q.scale.x+.03*sin(T*3))
        h=h or s.dz/s.k;v=max(.001,on);[setattr(o,'hide_render',on<.02) for o in s.C];s.e.scale=(s.k*v,)*3
        for o,x,y,p in s.R: o.location=(x,y,-.15-(h-.1)*((T*1.7+p)%1));o.hide_render=on<.6
class Lk:
    """a glowing clover over one head"""
    def __init__(s,p=None,loc=(0,0,0),k=1.,dz=2.32):
        s.p=p;s.dz=dz;s.k=k;s.e=emp(loc);m=flat('clov',(.015,.40,.05),1.);n=flat('clov2',(.20,.85,.15),1.1);s.O=[]
        for i in range(4):
            a=pi/4+i*pi/2;x,z=.125*cos(a),.125*sin(a);t=(-sin(a),cos(a))
            s.O+=[sph((x+d*.055*t[0]+.03*cos(a),0,z+d*.055*t[1]+.03*sin(a)),(.082,.03,.082),m,s.e,seg=18) for d in(-1,1)]+[sph((x*.8,0,z*.8),(.07,.032,.07),m,s.e,seg=14)]
        s.O+=[sph((0,-.02,0),(.03,.025,.03),n,s.e,seg=12),tube([(0,0,-.05),(.03,0,-.20),(.09,0,-.30)],.016,m,s.e)]
        for o in s.O: o.visible_shadow=False
    def __call__(s,T,on=1.):
        if s.p is not None: q=s.p.r;s.e.location=(q.location.x,q.location.y,q.location.z+s.dz*q.scale.x+.03*sin(T*4))
        s.e.scale=(max(.001,s.k*on*(1+.06*sin(T*6))),)*3;s.e.rotation_euler=(0,.12*sin(T*2.3),.35*sin(T*1.7));[setattr(o,'hide_render',on<.02) for o in s.O]
def bill(loc=(0,0,0),s=1.,p=None):
    """ten dollars"""
    e=emp(loc,p);e.scale=(s,)*3;box((0,0,0),(.62,.014,.30),flat('bil',(.20,.56,.26),.75),e,.004);box((0,-.009,0),(.55,.006,.235),flat('bil2',(.52,.80,.50),.75),e,0);word('10',(0,-.014,-.0),.20,flat('bil3',(.04,.22,.08),.6),e,ext=.002);return e
def ladder(x,y,s=1.,rz=0):
    """a big wooden ladder that stands open like an A"""
    e=emp((x,y,0),None,(0,0,rz));e.scale=(s,)*3;m=mat('sbdw',(.62,.38,.16),.6);H_=2.75;a=math.atan2(.72,H_)
    for d in(-1,1):
        [box((d*.37,yy,H_/2),(.08,.07,H_*1.03),m,e,.01,(0,-d*a,0)) for yy in(-.24,.24)]
        [box((d*.72*(1-z/H_),0,z),(.09,.50,.045),m,e,.01) for z in(.35,.75,1.15,1.55,1.95,2.35)]
    box((0,0,H_+.02),(.30,.60,.07),m,e,.01);return e
def mirror(loc,s=1.,rz=0,cr=True):
    """a mirror in a gold frame; the cracks can be switched on"""
    e=emp(loc,None,(0,0,rz));e.scale=(s,)*3;box((0,.02,0),(.82,.06,1.12),mat('gold3',(1,.62,.14),.28,1),e,.03);box((0,-.02,0),(.68,.02,.98),mat('mirr',(.75,.85,.92),.04,1),e,0);r=random.Random(5);k=flat('crk',(.02,.03,.05),1.);C=[]
    if cr:
        for i in range(9): a=i*.70+r.uniform(-.2,.2);L_=r.uniform(.24,.42);C.append(tube([(0,-.034,.05),(.5*L_*cos(a)+.03,-.034,.05+.5*L_*sin(a)),(max(-.33,min(.33,L_*cos(a))),-.034,max(-.47,min(.47,.05+L_*1.1*sin(a))))],.006,k,e))
        C.append(tor((0,-.034,.05),.12,.005,k,e,(pi/2,0,0)))
    return e,C
class Shards:
    """glass that flies out of a broken mirror"""
    def __init__(s,loc,n=22,seed=2):
        r=random.Random(seed);m=mat('shrd',(.80,.90,1),.08,.6,emit=.25);s.loc=loc;s.Q=[]
        for _ in range(n):
            a=r.uniform(.05,.13);me=bpy.data.meshes.new('sh');me.from_pydata([(-a,0,-a*.6),(a*.8,0,-a*.4),(a*.1,0,a),(-a,.012,-a*.6),(a*.8,.012,-a*.4),(a*.1,.012,a)],[],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)]);s.Q.append((w2._obj(me,m,None,(0,0,0),(0,0,0)),r.uniform(-1.9,1.9),r.uniform(-2.2,-.5),r.uniform(.4,2.9),r.uniform(3,11)))
    def __call__(s,t):
        for o,x,y,z,w in s.Q: o.hide_render=t<=0;t_=max(0,t);o.location=(s.loc[0]+x*t_,s.loc[1]+y*t_,max(.03,s.loc[2]+z*t_-4.2*t_*t_));o.rotation_euler=(w*t_,w*.7*t_,w*.4)
def sunlit(x=0,y=0,e=1.): litup(x,y,e);light((x+.3,y-1.,3.6),(x,y,1.3),55*e,.5,(1,.90,.55))
def grey(p):
    """wet hair and clothes: everything a bit darker and shinier"""
    for (a,n),m in p.mats.items():
        i=next((q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED'),None)
        if i and n not in('ink','iris','ey','te','teeth','mo'): i.inputs['Coat Weight'].default_value=.8;i.inputs['Coat Roughness'].default_value=.08
def doc(loc,rz=0,i=4): return one_(i,loc,rz,glasses=(i==4),top=(.55,.78,.84),coat=(.90,.92,.94),pants=(.30,.50,.58))
def wardroom(k=1.):
    """the hospital: a clean pale room, one bed, one window"""
    WL[0]=1;air(None,0);world((.24,.32,.44),.5*k);box((0,-2,-.05),(12,8,.1),mat('vilpnf',(.46,.56,.58),.25),None,0);box((0,1.40,2.6),(12,.2,5.4),mat('vilwh2',(.58,.72,.74),.8),None,0);box((0,1.28,1.02),(12,.05,.10),mat('vilst',(.22,.50,.56),.6),None,.01);box((0,1.28,.10),(12,.06,.20),mat('vilst'),None,.01)
    box((1.55,1.27,2.25),(1.15,.06,1.25),mat('vils',(.86,.86,.82),.6),None,.02);box((1.55,1.235,2.25),(1.0,.03,1.1),flat('hwin',(.05,.10,.30),.8),None,0);sph((1.78,1.21,2.5),(.13,.01,.13),flat('hmoon',(1,.95,.78),1.1),None,seg=20);box((1.55,1.21,2.25),(.05,.03,1.1),mat('vils'),None,0);box((1.55,1.21,2.25),(1.0,.03,.05),mat('vils'),None,0)
def ward(lz=.42,hx=-1.02,hy=-.30,k=1.,warm=.5,h=True):
    wardroom(k);bed(0,.25,1.5,(.36,.62,.70));[setattr(m,'name','vil'+m.name) for m in bpy.data.materials if m.name.startswith(('clob','clow','clop'))];l=lily((0,lz,.28),0);q=hero((hx,hy,0),1.10) if h else None;light((1.6,-2.2,2.7),(0,.1,1.2),75*k,.6,(.66,.82,1));light((-1.0,-1.9,2.1),(0,.3,1.2),70*warm*k,.4,GLOW);return l,q
def cal(loc,s=1.,rz=0):
    """Lily's calendar: three days, every one with a little drawing"""
    e=emp(loc,None,(0,0,rz));e.scale=(s,)*3;k=flat('cki',(.05,.06,.12),.6);box((0,.02,0),(1.30,.03,1.00),mat('sbdw',(.55,.34,.18),.6),e,.02);box((0,0,0),(1.20,.02,.90),flat('cpa',(.93,.90,.80),.72),e,0);box((0,-.012,.36),(1.20,.01,.18),flat('cre',(.80,.12,.12),.8),e,0);word("LILY'S CALENDAR",(0,-.022,.335),.105,flat('cwh',(1,1,1),.9),e,ext=.002)
    for i,(a,b,c_) in enumerate((('MONDAY','3:00 no fever!',(.10,.60,.20)),('TUESDAY','4:00 I laughed!',(.85,.45,.03)),('FRIDAY','?',(.35,.35,.40)))): z=.17-.22*i;word(a,(-.54,-.014,z),.085,k,e,ext=.002,align='LEFT');word(b,(-.06,-.014,z),.085,flat('cc%d'%i,c_,.75),e,ext=.002,align='LEFT');box((0,-.012,z-.07),(1.12,.006,.008),k,e,0)
    return e
def sunny_(h,T,a=1): pass
# ------------------------------------------------------------------ 0 1 2
def flyl():
    daystreet();X=[]
    for i in range(10): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.6*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);X.append((p,Lk(p,k=1.25) if i%3==1 or i==6 else Cl(p,k=.9,n=12)))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.9,2.6),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,(p,n) in enumerate(X): p.walk(T+i*.3,1.1,.45);g=isinstance(n,Lk);p.face('joy' if g else 'sad',0,1,'open');p.r.location.y=p.x0.y+(.7 if p.rz else -.7)*T;n(T)
        c(ease(k),T)
    return u
def split_():
    daystreet();a=rosa3((-.62,0,0),.15);b=one_(6,(.62,0,0),-.15);litup(0,0,1.1);A,B=Lk(a,k=1.1),Cl(b);c=S3(((.2,-4.1,1.4),(0,0,1.5)),((.0,-3.5,1.45),(0,0,1.55)),27,focus=at(a),f=3.)
    def u(k,t,T): A(T);B(T);a.pose((.2,2.3),(.2,2.3),z=.08*abs(sin(T*8)));a.face('joy',.3,1,'happy');b.pose((.3,.1),(.3,.1),head=(.16,.06*sin(T*5),0));b.face('sad',0,1,'open');b.look(-.5,.2);c(k,T)
    return u
def twin_():
    daystreet();a=one_(1,(-.72,0,0),.2);b=one_(4,(.72,0,0),-.2);litup(0,0,1.2);P_=[sph((lerp(-.62,.62,i/14),-.1,2.02+.38*sin(pi*i/14)),.045,flat('twl',(1,.04,.16),1.2),None,seg=10) for i in range(15)];c=S3(((-.3,-4.0,1.4),(0,0,1.45)),((0,-3.4,1.45),(0,0,1.6)),27,focus=at(a),f=3.)
    def u(k,t,T): n=ease(t*1.8)*15;[setattr(o,'hide_render',i>n) for i,o in enumerate(P_)];a.pose((.2,.1),(.9,.2));b.pose((.9,.2),(.2,.1));a.face('happy',0,a.idle(T),'open');b.face('happy',0,b.idle(T),'open');a.look(.7,0);b.look(-.7,0);c(k,T)
    return u
def finds10():
    daystreet();a=one_(1,(0,0,0));litup();m=bill((0,-.5,0),.95);L_=Lk(a,k=1.1);c=S3(((-.3,-3.2,1.1),(0,0,1.3)),((.1,-3.2,1.4),(.08,0,1.6)),27,focus=at(a),f=2.4)
    def u(k,t,T): e=back(min(1,t/.35));m.location=(.60*e,-.42,lerp(.1,1.62,e));m.rotation_euler=(-.1,.12*sin(T*6),0);a.pose((.3,.2),(.5,2.1*e),head=(-.05,.06*sin(T*5),0));a.face('joy',.4,1,'open');a.look(.6,.3);L_(T,back(min(1,t/.3)));c(k,T)
    return u
def loses10():
    daystreet();b=one_(4,(0,0,0));litup(0,0,.8);m=bill((.4,-.45,1.3),1.);C_=Cl(b);w=tw(1,11,'loses10');c=S3(((.3,-3.0,1.4),(0,0,1.5)),((-.05,-2.6,1.45),(0,0,1.6)),27,focus=at(b),f=2.4)
    def u(k,t,T): q=max(0,t-w+.35);m.location=(.4+1.6*q*q,-.45-.3*q,1.3+1.9*q);m.rotation_euler=(.6*sin(T*9)*min(1,q*5),T*3*min(1,q*4),.5*sin(T*7)*min(1,q*4));b.pose((.3,.2),(.8+.9*ease(q*4),.3+.6*ease(q*4)),head=(-.16*ease(q*4),0,0));b.face('happy' if q<=0 else 'shock',.3*(q>0),1,'open');b.look(.5,.6*(q>0));C_(T,ease(q*3));c(k,T)
    return u
def nobodyk():
    daystreet();X=[one_(i*3+2,(-1.35+.9*i,.4*(i%2),0),0) for i in range(4)];litup(0,0,1.2);Q=[Num(('?',),p,k=.38) for p in X];c=S3(((-.6,-4.6,1.3),(0,0,1.45)),((.4,-4.2,1.4),(0,0,1.5)),26,focus=(0,0,1.4),f=3.)
    def u(k,t,T):
        for i,(p,o) in enumerate(zip(X,Q)): s=sin(T*4+i*1.6);p.pose((.3,.2),(.3,.2),head=(0,0,.55*s));p.face('neutral',0,p.idle(T+i),'open');p.look(.9*s,0);o(0);o.e.scale=(max(.001,back((t-.12*i)/.25)),)*3
        c(k,T)
    return u
# ------------------------------------------------------------------ 3 4 5
def gluck():
    daystreet();g=gregg((0,0,0));sunlit();L_=Lk(g,k=1.3);F=confetti(60,2,(0,0,0),1.8);c=S3(((.5,-3.6,1.0),(0,0,1.4)),((-.1,-2.9,1.2),(0,0,1.58)),27,focus=at(g),f=2.6)
    def u(k,t,T): F(T);L_(T);a=T*7;g.pose((.9,.9+.3*sin(a)),(.9,.9-.3*sin(a)),.3*max(0,sin(a)),.3*max(0,-sin(a)),head=(-.05,.12*sin(a),0),z=.06*abs(sin(a)));g.face('joy',.3,1,'happy' if int(t*1.5)%2 else 'open');c(ease(k),T)
    return u
def freep():
    daystreet();g=gregg((0,0,0));sunlit();L_=Lk(g,k=1.1);W_=[tw(3,i,'freep') for i in(7,9,10)];Z_=[pz((0,0,0),.72) for _ in W_];c=S3(((.2,-3.4,1.5),(0,0,1.45)),((0,-3.0,1.5),(0,0,1.5)),27,focus=at(g),f=2.8)
    def u(k,t,T):
        L_(T);g.pose((1.35,-.15),(1.35,-.15),head=(-.10,.07*sin(T*6),0));g.face('joy',.4,1,'open');g.look(0,.7)
        for i,(w,z) in enumerate(zip(W_,Z_)): q=(t-w+.28)/.28;z.hide_render=q<0;[setattr(o,'hide_render',q<0) for o in z.children];z.location=(.03*sin(i*3),-.66,.98+.085*i+2.2*max(0,1-q)**1.);z.rotation_euler=(.14,0,i*.6)
        c(k,T)
    return u
def wonag():
    daystreet();g=gregg((0,0,0),.05);sunlit();L_=Lk(g,k=1.);e=emp((0,-.05,0),g.b);cu=mat('gold3',(1,.62,.14),.28,1);t_=emp((.56,-.35,1.55));cyl((0,0,.16),.17,.26,cu,t_,v=24,r2=.11);cyl((0,0,-.02),.03,.14,cu,t_,v=12);box((0,0,-.12),(.22,.16,.08),mat('sbdw',(.55,.34,.18),.6),t_,.01);[tor((d*.19,0,.17),.07,.018,cu,t_,(pi/2,0,0)) for d in(-1,1)];word('1',(0,-.16,.10),.16,flat('ktq',(.2,.08,.0),.6),t_,ext=.01);c=S3(((.3,-2.6,1.4),(.06,0,1.55)),((.08,-2.0,1.5),(.06,0,1.62)),28,focus=at(g),f=2.)
    def u(k,t,T): L_(T);t_.location.z=1.55+.05*sin(T*11);g.pose((.6,.5),(.9,1.9+.1*sin(T*11)),head=(-.06,.07*sin(T*8),0));say(g,'G',T,'joy','open');c(k,T)
    return u
def tlunch():
    klass('LUNCH',2.30,.34);p=prof((0,.45,0),0);box((0,-.35,.42),(1.7,.62,.84),mat('sbdw',(.55,.34,.18),.6),None,.02);z=pz((0,-.40,.85),.62);C_=Cl(p,k=.85,dz=2.25);w=tw(5,6,'tlunch');c=S3(((-.4,-4.0,1.7),(0,.2,1.45)),((.05,-3.2,1.65),(0,.2,1.5)),27,focus=at(p),f=3.)
    def u(k,t,T):
        q=max(0,t-w+.12);z.location=(1.9*q,-.40-.2*q,.85+2.6*q);z.rotation_euler=(0,2.5*q,T*2*(q>0));C_(T,ease(q*4));s=q>0;p.pose((1.0-.3*s,-.2+1.1*s),(1.0-.3*s,-.2+1.1*s),head=(.12-.25*ease(q*4),0,0));p.face('shock' if s else 'joy',.5*s,1,'open' if s else 'happy');p.look(.5*s,.5*s);c(k,T)
    return u
# ------------------------------------------------------------------ 6 7
def mezero():
    daystreet();h=hero((0,0,0));litup(0,0,.8);N_=Num((0,),h,k=.62,dz=2.04);w=tw(6,2,'mezero');c=S3(((.3,-3.1,1.4),(0,0,1.5)),((0,-2.5,1.45),(0,0,1.66)),27,focus=at(h),f=2.)
    def u(k,t,T): N_(0,t,w);N_.e.scale=(max(.001,back((t-w)/.2)),)*3;h.pose((.5,.5),(.5,.5),head=(.03,.10*sin(T*4),0));h.face('sad' if t>w else 'neutral',0,h.idle(T),'open');c(ease(k),T)
    return u
def mycloud():
    """everybody has sun, only he has rain"""
    daystreet();h=hero((0,-.4,0));grey(h);X=[(one_(1,(-1.25,.5,0),.2)),(rosa3((1.25,.6,0),-.2)),one_(6,(-1.9,2.4,0),.2)];litup(0,-.3,1.);C_=Cl(h,k=1.15,n=46);U=[sph((.0,-.4,.012),(.55,.40,.012),mat('pudl',(.10,.20,.34),.04),None,seg=24)];c=S3(((.7,-4.6,1.1),(0,-.2,1.35)),((-.3,-3.6,1.25),(0,-.3,1.5)),26,focus=at(h),f=3.)
    def u(k,t,T):
        C_(T);h.walk(T,1.2,.5);h.b.rotation_euler[0]=.10;h.h.rotation_euler=(.15,0,0);h.face('angry',0,1,'open')
        for i,p in enumerate(X): p.walk(T+i*.4,1.2,.5);p.face('joy',.2,1,'happy' if i%2 else 'open')
        c(ease(k),T)
    return u
def rainbed():
    room((.18,.30,.50),.55);bed(0,.25,1.55,(.90,.50,.05));h=hero((0,.45,.30));grey(h);C_=Cl(h,k=1.1,n=40,dz=2.05);light((1.3,-2.2,2.5),(0,.2,1.2),50,.5,(1,.84,.6));e=emp((0,-.06,.62),h.h,(.0,.0,0));c=S3(((.5,-3.7,1.6),(0,.2,1.5)),((.0,-2.9,1.6),(0,.3,1.68)),27,focus=at(h),f=2.4)
    def u(k,t,T): C_(T,1,1.45);h.pose((.9,-.35),(.9,-.35),head=(.02,0,0));h.face('neutral',0,.55,'open');h.look(0,.2);c(k,T)
    return u
def bird_():
    e=emp();m=mat('brd',(.16,.18,.24),.7);o=mat('dko',(.95,.35,.04),.5);sph((0,0,0),(.14,.20,.13),m,e,seg=18);sph((0,-.20,.10),.10,m,e,seg=18);box((0,-.32,.09),(.05,.12,.04),o,e,.01);[sph((d*.07,-.27,.13),(.03,.02,.035),mat('ey9',(.95,.95,.95),.3),e,seg=10) for d in(-1,1)];[sph((d*.078,-.288,.13),.014,mat('ktx',INK),e,seg=8) for d in(-1,1)];W=[emp((d*.10,0,.05),e) for d in(-1,1)];[box((d*.20,.02,0),(.40,.22,.03),m,w,.01) for d,w in zip((-1,1),W)];box((0,.26,.0),(.14,.20,.03),m,e,.01);return e,W
def birds():
    daystreet();h=hero((0,0,0));litup(0,0,.9);C_=Cl(h,k=.9,n=18);b,W=bird_();s=emp();br=mat('brdd',(.80,.50,.20),.8);[box((0,0,z),(.30,.24,.05),br,s,.015) for z in(-.05,.07)];box((0,-.01,.01),(.33,.26,.04),mat('sal',(.25,.65,.15),.7),s,.01);w=tw(7,2,'birds');c=S3(((-.3,-3.3,1.4),(0,0,1.5)),((.15,-2.8,1.45),(.1,0,1.62)),27,focus=at(h),f=2.6)
    def u(k,t,T):
        q=t-w;C_(T)
        if q<0: p=(lerp(-1.6,.30,ease(t/w)),-.42,lerp(2.6,1.50,ease(t/w)));s.location=(.34,-.56,1.28)
        else: p=(.30+1.7*q,-.42,1.50+1.5*q);s.location=(p[0]+.02,p[1]-.06,p[2]-.24)
        b.location=p;b.rotation_euler=(0,0,pi/2);[setattr(x,'rotation_euler',(0,(-1,1)[i]*.8*sin(T*24),0)) for i,x in enumerate(W)];h.pose((.3,.2),(1.15+.7*max(0,min(1,q*4)),.05),head=(-.10*(q>0),0,0));h.face('happy' if q<0 else 'shock',.3*(q>0),1,'open');h.look(.5,.5 if q>0 else -.1);c(k,T)
    return u
def duckshoe():
    daystreet();h=hero((-.55,.5,0),.35);litup(0,0,1.);d=lduck(0,-.6,2.3,.9);sh_=emp((0,-.27,.20),d);m=mat('shoeR',(.80,.07,.05),.5);box((0,0,0),(.12,.20,.06),m,sh_,.02);box((0,.05,.05),(.11,.10,.07),m,sh_,.02);box((0,0,-.035),(.13,.21,.02),mat('shoeW',(.9,.9,.88),.6),sh_,.005);w=tw(7,10,'duckshoe');c=S3(((.5,-3.4,.75),(.0,-.2,.85)),((.3,-2.9,.9),(.0,-.1,.95)),26,focus=lambda:(.1,-.4,.8),f=3.)
    def u(k,t,T): q=max(0,t-w*.55);d.location=(-.10+.95*q,-.75-.10*q,.03+.07*abs(sin(T*15)));d.rotation_euler=(0,.12*sin(T*15),.85+.35*sin(T*3));h.pose((.4,.5),(1.35,.1),0,.5+.1*sin(T*9),head=(.10,0,0),z=.04*abs(sin(T*7)));h.face('shock',tk('K',T) if t>w-.1 else .2,1,'open');h.look(.6,-.7);c(k,T)
    return u
# ------------------------------------------------------------------ 8 9 10
def somebod():
    """a dark shape in a deck chair, clover over the head"""
    daystreet();m=mat('shd',(.010,.010,.018),.9);e=emp((0,.9,0));[box(*a,m,e,.02) for a in(((0,.0,.55),(.72,.60,.10)),((0,.38,1.05),(.72,.10,1.0)),((0,-.55,.55),(.60,.60,.10)),((-.28,-.1,.26),(.08,.08,.52)),((.28,-.1,.26),(.08,.08,.52)))];p=one_(4,(0,.80,.45))
    for L_ in p.obj.values():
        for o in L_:
            if o.data and getattr(o.data,'materials',None):
                for i in range(len(o.data.materials)): o.data.materials[i]=m
    S_=Lk(p,k=1.5);light((0,3.,2.2),(0,.9,1.3),260,.5,(1,.80,.35));Q=word('?',(0,.50,1.62),.5,NG(),ext=.02);B=[bill((0,0,0),.6) for _ in range(9)];c=S3(((.6,-3.6,1.3),(0,.8,1.4)),((.0,-2.5,1.4),(0,.8,1.68)),27,focus=(0,.7,1.5),f=2.6)
    def u(k,t,T):
        S_(T);p.sit((.5,.5),(.5,.5),(-.05,.05*sin(T*3),0));p.face('neutral',0,1,'open')
        for i,b in enumerate(B): q=(T*.33+i/9)%1;b.location=((-1)**i*(.65+.1*i),.6+.1*(i%3),3.4-3.4*q);b.rotation_euler=(.7*sin(T*3+i),.5*sin(T*2+i*2),.6*sin(T+i))
        c(ease(k),T)
    return u
def mad_():
    daystreet();h=hero((0,0,0));grey(h);litup(0,0,.8);C_=Cl(h,k=1.,n=34,dark=.16);c=S3(((-.3,-2.7,1.4),(0,0,1.6)),((.03,-1.8,1.45),(0,0,1.66)),28,focus=at(h))
    def u(k,t,T): C_(T);h.pose((1.5,-.25+.05*sin(T*14)),(1.5,-.25-.05*sin(T*14)),head=(.06,0,0));say(h,'K',T,'angry','open');c(ease(k),T)
    return u
def write_():
    room((.24,.34,.40),.8);h=hero((0,.25,0));table_=box((0,-.42,.84),(1.9,.75,.08),mat('sbdw',(.55,.34,.18),.6),None,.02);e=emp((0,-.50,1.0),None,(.72,0,0));e.scale=(1.15,)*3;box((0,0,0),(.84,.60,.03),mat('ntc',(.60,.10,.10),.7),e,.01);box((0,0,.022),(.78,.55,.02),flat('ntp',(.90,.87,.76),1.),e,0);K_=flat('nti',(.05,.08,.30),.5);[word(a,(-.36,.16-.135*i,.036),.105,K_,e,rot=(0,0,0),ext=.001,align='LEFT') for i,a in enumerate(('BAD LUCK LIST','MON 3:00 mud','TUE 4:00 bike','WED duck (!)'))];pn=emp((0,0,0));cyl((0,0,.16),.018,.32,mat('penn',(1,.70,.05),.4),pn,v=10);light((0,-1.6,2.6),(0,-.2,1.),42,.5,(1,.84,.6));c=S3(((.4,-2.6,2.0),(0,-.1,1.25)),((.05,-1.9,2.05),(0,-.15,1.22)),27,focus=(0,-.3,1.1),f=3.)
    def u(k,t,T): s=sin(T*13);pn.location=(.40+.05*s,-.50,1.05);pn.rotation_euler=(.3,.4+.1*s,0);h.pose((.95,-.15),(1.05,-.25+.05*s),head=(.30,0,0));h.face('angry',0,1,'open');h.look(.2,-.9);c(k,T)
    return u
def mud_():
    daystreet();h=hero((0,0,0));litup(0,0,.9);m=mat('mudd',(.10,.055,.025),.25);sph((0,-.75,.0),(1.15,.60,.035),m,None,seg=30);r=random.Random(6);Q=[(sph((0,0,0),r.uniform(.03,.08),m,None,seg=8),r.uniform(-1.6,1.6),r.uniform(-1.2,.3),r.uniform(1.5,3.4)) for _ in range(26)];sp=[sph(l,(a,.02,a),m,h.f,seg=10) for l,a in(((-.20,-.02,.10),.06),((.22,-.02,-.10),.07),((.05,-.02,.20),.05),((-.10,-.02,-.16),.05))];T3=word('3:00',(0,1.2,2.6),.8,NR(),ext=.03);w=tw(9,11,'mud_');f0=tw(9,8,'mud_');c=S3(((.9,-4.0,1.1),(0,-.1,1.25)),((.4,-3.2,.9),(0,-.2,1.1)),26,focus=(0,-.4,.9),f=3.)
    def u(k,t,T):
        q=max(0,min(1,(t-f0)/max(.2,w-f0)));e=q*q;z=t-w
        h.pose((1.2+1.4*e,.5),(1.2+1.4*e,.5),lean=(0,0,0),head=(-.3*e,0,0)) if t>f0 else h.walk(T,1.6,.6)
        h.r.rotation_euler[0]=1.35*e;h.r.location=(0,.15-.25*e,.10*e);h.face('shock',.8*(t>f0),1,'open');[setattr(o,'hide_render',z<0) for o in sp];T3.scale=(max(.001,back(t/.25)),)*3
        for o,x,y,v in Q: o.hide_render=z<0;zz=max(0,z);o.location=(x*zz,-1.1+y*zz,max(.03,.05+v*zz-4.5*zz*zz))
        c(k,T)
    return u
def clock3():
    daystreet();h=hero((0,0,0));litup();T3=Num(('WHO?',),h,k=.50,dz=2.08);w=tw(9,14,'clock3');sph_=[sph(l,(a,.02,a),mat('mudd',(.10,.055,.025),.25),h.f,seg=10) for l,a in(((-.20,-.02,.10),.06),((.22,-.02,-.10),.07),((.05,-.02,.20),.05))];c=S3(((.2,-2.9,1.4),(0,0,1.55)),((-.05,-2.2,1.5),(0,0,1.68)),28,focus=at(h))
    def u(k,t,T): T3(0);T3.e.scale=(max(.001,back((t-w+.1)/.25)),)*3;h.pose((.1,.1),(1.85,-.5),head=(.02,.12*sin(T*2),0));h.face('neutral',0,1,'open');h.look(.9*sin(T*2.6),.4);c(ease(k),T)
    return u
def askall():
    daystreet();h=hero((0,-.3,0),0);X=[one_(1,(-.95,.25,0),.55),rosa3((.95,.25,0),-.55),one_(4,(-1.75,1.3,0),.45),one_(2,(1.75,1.3,0),-.45)];litup(0,0,1.2);e=emp((0,-.56,1.02),None,(-.15,0,0));box((0,0,0),(.80,.02,.50),flat('ntp',(.90,.87,.76),1.),e,0);word('MON 3:00?',(0,-.014,.06),.135,flat('nti',(.05,.08,.30),.6),e,ext=.002);word('was it YOU?',(0,-.014,-.14),.095,mat('nti',INK),e,ext=.002);C_=Cl(h,k=.9,n=18);c=S3(((-.9,-4.6,1.4),(0,0,1.4)),((.5,-3.8,1.5),(0,0,1.55)),26,focus=at(h),f=3.)
    def u(k,t,T):
        C_(T);h.pose((1.35,-.1),(1.35,-.1),head=(.0,.05*sin(T*5),.5*sin(T*2.5)));h.face('neutral',0,1,'open')
        for i,p in enumerate(X): p.pose((.3,.35),(.3,.35),head=(.04,0,.35*sin(T*7+i)));p.face('neutral',0,p.idle(T+i),'open')
        c(k,T)
    return u
# ------------------------------------------------------------------ 11 - 14: the hospital
def hosp():
    brick(.8);box((0,1.25,1.20),(1.9,.14,2.4),mat('vils',(.80,.76,.68),.7),None,.02);[box((d*.44,1.16,1.10),(.80,.06,2.05),flat('hdr',(.50,.82,.90),.95),None,.01) for d in(-1,1)];box((0,1.14,3.20),(2.6,.10,.56),mat('hsb',(.05,.16,.30),.5),None,.02);word('HOSPITAL',(0,1.07,3.06),.40,flat('hsw',(.70,.94,1),1.5),ext=.01);light((0,.2,2.6),(0,-.8,.8),60,.6,(.60,.85,1));h=hero((-.62,-2.0,0),pi);grey(h);C_=Cl(h,k=1.,n=44);c=S3(((1.1,-6.4,1.3),(0,0,1.75)),((.5,-5.2,1.6),(0,.6,1.95)),25,focus=(0,0,1.6),f=4.)
    def u(k,t,T): h.walk(T,1.1,.45);h.r.location.y=-2.0+1.3*k;h.h.rotation_euler=(.18,0,0);C_(T);c(ease(k),T)
    return u
def lsick():
    l,h=ward(warm=.35);c=S3(((.4,-4.1,1.8),(0,.1,1.2)),((.0,-2.9,1.65),(0,.2,1.25)),27,focus=at(l),f=2.4)
    def u(k,t,T): l.pose((.4,.2),(.4,.2),head=(.10,.10,0));l.face('sad',0,.35,'open');h.pose((1.0,-.1),(1.0,-.1),head=(.15,0,0));h.face('sad',0,h.idle(T),'open');h.look(.6,-.2);c(k,T)
    return u
def calend():
    l,h=ward(warm=.5,hx=-1.0,hy=-.1);h.r.location=(-1.05,.10,0);h.r.rotation_euler[2]=pi-.15;cal((-.62,1.22,2.55),1.05);light((-.8,-.6,3.0),(-.62,1.2,2.5),26,.3,GLOW);c=S3(((.4,-4.1,1.7),(-.35,.3,1.55)),((-.3,-2.9,1.8),(-.60,.8,2.12)),27,focus=(-.62,1.1,2.4),f=4.)
    def u(k,t,T): l.pose((.3,.1),(.3,.1),head=(.15,.12,0));l.face('sad',0,1,'shut');h.pose(*CALM,head=(-.14*ease(t),0,0));c(ease(k),T)
    return u
def calmon():
    wardroom(.9);cal((0,1.22,1.95),1.3);light((-.8,-1.4,2.6),(0,1.2,1.95),45,.4,GLOW);R_=tor((.17,1.17,2.19),.50,.016,flat('crg',(1,.05,.03),1.2),None,(pi/2,0,0));w=tw(12,12,'calmon');c=S3(((-.3,-1.1,1.9),(0,1.2,1.98)),((.08,-.85,2.0),(.02,1.2,2.06)),28,f=0)
    def u(k,t,T): q=max(.001,back((t-w+.05)/.22));R_.scale=(q*1.02,q*.20,q);c(ease(k),T)
    return u
def bike_(e):
    k=mat('tyr',(.03,.03,.035),.9);r=mat('bkr',(.10,.55,.80),.35);W=[emp((x,0,.34),e) for x in(-.50,.50)];[tor((0,0,0),.31,.035,k,w,(pi/2,0,0)) for w in W];[cyl((0,0,0),.012,.60,mat('chrm',(.80,.80,.82),.15,1),w,(0,a,0),8) for w in W for a in(0,pi/3,2*pi/3)];[tube(p,.028,r,e) for p in([(-.50,0,.34),(-.12,0,.74),(.36,0,.74),(.50,0,.34)],[(-.12,0,.80),(0,0,.34),(.36,0,.74)],[(-.50,0,.34),(0,0,.34)],[(.36,0,.72),(.33,0,.98)])];box((-.14,0,.84),(.26,.14,.06),k,e,.02);tube([(.33,-.22,1.0),(.33,.22,1.0)],.020,k,e);return W
def bikeb():
    daystreet();h=hero((-.55,.35,0),.3);grey(h);litup(0,0,.8);C_=Cl(h,k=1.,n=30);e=emp((.30,-.45,0),None,(0,0,.1));W=bike_(e);w=tw(13,3,'bikeb')*.75;c=S3(((.5,-4.0,1.2),(0,0,1.1)),((.1,-3.4,1.2),(0,0,1.2)),26,focus=(0,0,1.1),f=3.)
    def u(k,t,T): q=max(0,t-w);C_(T);W[1].location=(.50+1.1*q,0,.34);W[1].rotation_euler=(0,7*q,0);e.rotation_euler=(0,.38*min(1,q*5),.1);h.pose((.9,.3) if q==0 else (.6,1.9),(.9,.3) if q==0 else (.6,1.9),head=(.08,0,0));h.face('neutral' if q==0 else 'shock',.3*(q>0),1,'open');h.look(.6,-.6);c(k,T)
    return u
def laughs():
    l,h=ward(warm=1.5,h=False);L_=Lk(l,k=1.1,dz=2.28);M=Motes((0,-.3,1.5),(3,1.4,2),40);c=S3(((.3,-3.2,1.5),(0,.2,1.35)),((0,-2.4,1.6),(0,.2,1.5)),27,focus=at(l),f=2.)
    def u(k,t,T): M(T);L_(T,back(min(1,t/.4)));l.pose((.6,.4),(.6,.4),z=.03*abs(sin(T*11)),head=(-.10,.10*sin(T*5),0));l.face('joy',.5*abs(sin(T*12)),1,'happy' if t>.5 else 'open');c(k,T)
    return u
def washer():
    wardroom(.8);h=hero((0,0,0));grey(h);light((-1.,-2.3,1.9),(0,0,1.5),42,.3,GLOW);light((1.5,-1.4,2.4),(0,0,1.5),35,.5,COLD_);C_=Cl(h,k=.8,n=14,dz=2.2);c=S3(((.2,-2.6,1.5),(0,0,1.55)),((0,-1.7,1.52),(0,0,1.58)),28,focus=at(h),f=1.5)
    def u(k,t,T): C_(T);h.pose(*CALM,head=(.02,0,0));h.face('shock',0,1,'open',1.05);h.look(.1,0);h.tear(T,.5*ease(t-.3));c(ease(k),T)
    return u
def better_():
    """his rain flies over to her and turns into light"""
    l,h=ward(warm=.8);grey(h);C_=Cl(h,k=.95,n=24,dz=2.2,dark=.13);s=dust_((-.95,-.45,2.05),(0,-.05,1.55),46,(1,.42,.02),.024);Y=light((0,-.4,2.0),(0,.3,1.4),4,.3,GLOW);L_=Lk(l,k=.9,dz=2.26);w=tw(14,9,'better_');c=S3(((-.5,-4.0,1.6),(-.35,.1,1.4)),((.05,-3.1,1.65),(-.35,.1,1.5)),27,focus=at(l),f=3.)
    def u(k,t,T): C_(T);s(T,min(1,t/1.2));Y.data.energy=4+26*ease(k);L_(T,back(min(1,max(0,t-w)/.4)));l.pose((.5,.3),(.5,.3),head=(-.08*ease(k),.06*sin(T*3),0));l.face('sad' if t<w*.6 else 'happy',0,1,'open' if t>w*.3 else 'shut');h.pose((1.1,-.1),(1.1,-.1),head=(.08,0,0));h.face('sad' if t<w else 'happy',0,1,'open');h.tear(T,.6);h.look(.6,0);c(k,T)
    return u
# ------------------------------------------------------------------ 15 16
def nevercom():
    daystreet();h=hero((0,0,0));grey(h);litup(0,0,1.);C_=Cl(h,k=1.1,n=44);c=S3(((-.4,-3.6,1.1),(0,0,1.45)),((.1,-2.9,1.3),(0,0,1.6)),27,focus=at(h),f=2.4)
    def u(k,t,T): C_(T);a=T*8;h.pose((.3,2.0+.15*sin(a)),(.3,2.0-.15*sin(a)),.3*max(0,sin(a)),.3*max(0,-sin(a)),head=(-.16,.08*sin(a),0),z=.05*abs(sin(a)));h.face('joy',.3,1,'happy' if k>.55 else 'open');c(k,T)
    return u
def sunny():
    daystreet();h=hero((0,0,0));sunlit(0,0,1.1);C_=Cl(h,k=1.1,n=30);n=Num(('FRIDAY',),None,(0,1.6,2.9),.66,gold=True);w=tw(15,7,'sunny');M=Motes((0,-.4,1.6),(3,1.6,2.4),40);c=S3(((.3,-3.0,1.3),(0,0,1.6)),((-.1,-4.0,1.5),(0,0,1.75)),27,focus=at(h),f=3.)
    def u(k,t,T): M(T);n(0,t,.05);q=ease((t-w+.35)*1.8);C_(T,1-q);h.pose((.3,.2+.5*q),(.3,.2+.5*q),head=(-.22*q,0,0));h.face('neutral' if q<.5 else 'happy',0,1,'open' if q<.9 else 'happy');h.look(0,.9);c(ease(k),T)
    return u
def ten_():
    daystreet();h=hero((0,0,0));sunlit();m=bill((0,-.55,0),.95);c=S3(((.2,-3.3,1.2),(0,0,1.4)),((.1,-2.8,1.45),(.10,0,1.58)),28,focus=at(h),f=2.)
    def u(k,t,T): e=back(min(1,t/.32));m.location=(.60*e,-.46,lerp(.2,1.56,e));m.rotation_euler=(-.1,.10*sin(T*7),0);h.pose((.3,.2),(.7,1.9*e),head=(-.03,.05*sin(T*6),0));h.face('joy',.5,1,'open');h.look(.7,.2);c(k,T)
    return u
def bestl():
    daystreet();h=hero((0,0,0));sunlit(0,0,1.1);L_=Lk(h,k=1.35);F=confetti(70,2,(0,0,0),1.9);c=S3(((-.3,-3.9,.9),(0,0,1.45)),((.2,-3.2,1.1),(0,0,1.6)),26,focus=at(h),f=3.)
    def u(k,t,T): F(T);L_(T,back(min(1,t/.35)));q=sin(T*11);h.pose((1.15+.45*q,-.05),(1.15-.45*q,-.05),.25*max(0,q),.25*max(0,-q),z=.10*abs(q),head=(-.05,.10*q,0));h.face('joy',.4,1,'happy' if int(t*2)%2 else 'open');c(ease(k),T)
    return u
def underst():
    daystreet();h=hero((0,0,0));litup(0,0,.9);L_=Lk(h,k=.9,dz=2.28);w=tw(16,3,'underst');c=S3(((.0,-3.0,1.5),(0,0,1.62)),((0,-1.45,1.52),(0,0,1.62)),27,focus=at(h))
    def u(k,t,T): L_(T);s=t>w*.45;h.pose((.3,.2),(.3,.2),head=(.02,0,0));h.face('shock' if s else 'happy',.3*(t>w),1,'open',1.+.15*s);h.look(0,.2);c(ease(k*1.2),T)
    return u
def _run(who,cam,f=3.,v=2.4):
    c=S3(*cam,26,focus=at(who),f=f)
    def u(k,t,T): who.walk(T,v,.95);who.b.rotation_euler[0]=.16;who.face('shock',.3,1,'open');c(k,T)
    return u
def runs_():
    daystreet();h=hero((0,4.2,0));L_=Lk(h,k=.9);light((0,-.8,2.4),(0,1.6,1.2),90,.6,(1,.84,.6));c=shake(S3(((.3,-2.6,1.1),(0,2,1.3)),((-.1,-2.3,1.2),(0,1,1.45)),26,focus=at(h),f=3.),.02)
    def u(k,t,T): L_(T);h.walk(T,2.6,1.0);h.r.location.y=4.2-3.6*k;h.face('shock',.4,1,'open');c(k,T)
    return u
# ------------------------------------------------------------------ 17
def docs():
    wardroom(.9);light((0,-3.0,2.9),(0,0,1.2),150,.8,(.75,.88,1));R_=light((1.9,.4,2.6),(0,0,1.2),0,.4,(1,.10,.06));X=[doc((-1.9,.25,0),pi/2-.5,4),doc((-3.0,-.35,0),pi/2-.5,6)];box((-2.0,1.27,1.25),(1.1,.05,2.3),mat('hsb',(.16,.36,.46),.5),None,.02);c=S3(((-.5,-4.2,1.3),(-.1,0,1.4)),((.5,-3.9,1.3),(.3,0,1.4)),26,focus=(0,0,1.4),f=4.)
    def u(k,t,T):
        R_.data.energy=90*max(0,sin(T*9))
        for i,p in enumerate(X): p.walk(T+i*.2,2.5,.95);p.r.location.x=p.x0.x+3.1*t;p.face('shock',.3,1,'open')
        c(k,T)
    return u
def nowake():
    l,h=ward(warm=.25,k=.85);a=doc((.95,.0,0),-.9,4);c=S3(((-.3,-3.4,1.6),(0,.1,1.3)),((0,-2.3,1.65),(0,.3,1.38)),27,focus=at(l),f=2.4)
    def u(k,t,T): l.pose((.1,.1),(.1,.1),head=(.20,.16,0));l.face('neutral',0,1,'shut');h.pose((1.4,-.1),(1.4,-.1),head=(.05,0,0),lean=(.08,0,0));h.face('cry',.5,1,'open');h.tear(T,1);a.pose((.3,.1),(.3,.1),head=(.2,0,0));a.face('sad',0,1,'open');a.look(-.5,-.5);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 18 19 20
def needbad():
    daystreet();h=hero((0,0,0));sunlit(0,0,.9);L_=Lk(h,k=1.,dz=2.26);w=tw(18,3,'needbad');c=S3(((.2,-2.7,1.45),(0,0,1.58)),((0,-1.8,1.5),(0,0,1.64)),28,focus=at(h))
    def u(k,t,T): L_(T);s=t>w;h.pose((1.1,.5) if not s else (1.5,-.25),(1.1,.5) if not s else (1.5,-.25),head=(-.10*(not s),.03*sin(T*25),0));say(h,'K',T,'cry' if not s else 'angry','open');h.tear(T,.8);c(ease(k),T)
    return u
def ladders():
    daystreet();[ladder(0,1.2+1.7*i) for i in range(6)];h=hero((0,6.5,0));L_=Lk(h,k=.8,dz=2.2);light((0,-1.5,2.6),(0,1.4,1.2),110,.6,(1,.84,.6));c=shake(S3(((.25,-3.4,1.0),(0,2,1.45)),((-.05,-2.7,1.2),(0,2,1.5)),25,focus=at(h),f=4.),.012)
    def u(k,t,T): L_(T);h.walk(T,2.6,1.);h.r.location.y=6.5-6.0*k;h.face('angry',.3,1,'open');c(k,T)
    return u
def _smash(x=0,i=0):
    """one mirror on a shop wall; he hits it with a broom"""
    daystreet();e,C=mirror((.55,-.10,1.35),1.15,-.25);S_=Shards((.5,-.2,1.4),30,2+i);h=hero((-.55,-.05,0),.75);sunlit(0,0,1.);L_=Lk(h,k=.8,dz=2.2);b=emp((0,-.10,-.62),h.arm[1],(1.5,0,0));cyl((0,0,.15),.025,1.1,mat('sbdw',(.55,.34,.18),.6),b,v=10);box((0,0,.78),(.30,.10,.26),mat('brm',(.85,.62,.22),.9),b,.02);box((.55,.05,.38),(.10,.10,.80),mat('sbdw'),None,.01);return e,C,S_,h,L_
def mirrors():
    e,C,S_,h,L_=_smash();W_=[tw(18,13,'mirrors'),tw(18,15,'mirrors')];c=shake(S3(((-.3,-3.6,1.4),(0,0,1.35)),((.15,-3.0,1.4),(.05,0,1.4)),27,focus=at(h),f=3.),.012);w=min(W_)
    def u(k,t,T): L_(T);q=t-w;[setattr(o,'hide_render',q<0) for o in C];S_(q);a=ease(t/w) if q<0 else max(0,1-q*5);h.pose((.6,.2),(1.0+1.5*a,-.2),lean=(.10*(1-a),0,0));h.face('angry',.8,1,'open');h.look(.6,0);e.rotation_euler[1]=.05*sin(max(0,q)*40)*max(0,1-q*2)*(q>0);c(k,T)
    return u
def sixm():
    """five, six, seven: with every number one more mirror breaks"""
    daystreet();PX=((-1.08,1.95),(0,2.85),(1.08,1.95));M=[mirror((x,.55,z),1.05) for x,z in PX];S_=[Shards((x,.40,z),20,i+3) for i,(x,z) in enumerate(PX)];N_=[Num((s,),None,(x,.30,z+.62),.50) for (x,z),s in zip(PX,'567')];[box((x,.62,z/2),(.10,.10,z),mat('sbdw',(.55,.34,.18),.6),None,.01) for x,z in PX];h=hero((0,-.65,0));sunlit(0,-.4,1.1);W_=[tw(19,i,'sixm') for i in range(3)];c=shake(S3(((.0,-5.2,1.5),(0,0,1.85)),((0,-4.6,1.5),(0,0,1.90)),26,focus=at(h),f=4.),.03)
    def u(k,t,T):
        for (e,C),s,o,w in zip(M,S_,N_,W_): q=t-w+.05;[setattr(x,'hide_render',q<0) for x in C];s(q);o(0);o.e.scale=(max(.001,back(q/.16)),)*3
        a=sin(T*11);h.pose((1.15+.45*a,-.05),(1.15-.45*a,-.05),head=(-.05,0,0));say(h,'K',T,'angry','open');c(k,T)
    return u
def still_():
    daystreet();h=hero((0,0,0));sunlit(0,0,.6);L_=Lk(h,k=1.35,dz=2.34);r=random.Random(4);S_=Shards((0,-.3,.4),26,9);M=Motes((0,-.4,1.8),(3,1.6,2.4),40);c=S3(((.0,-2.4,1.3),(0,0,1.55)),((.1,-4.2,1.2),(0,0,1.75)),27,focus=at(h),f=3.)
    def u(k,t,T): M(T);S_(1.2);L_(T);h.pose(*CALM,head=(-.20,0,0));h.face('cry',0,1,'open');h.look(0,.9);h.tear(T,1);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 21 22 23
def gthrow():
    daystreet();h=hero((-.72,.0,0),.75);g=gregg((.72,.0,0),-.75);sunlit(0,0,1.1);z=pz((.35,-.50,1.02),.70);c=S3(((.5,-4.0,1.4),(0,0,1.4)),((.1,-3.1,1.45),(0,0,1.5)),27,focus=at(g),f=3.)
    def u(k,t,T): z.location.z=1.02+.01*sin(T*4);h.pose((1.1,.3),(1.1,.3),lean=(.06,0,0));h.face('cry',.3*abs(sin(T*9))*(k<.5),1,'open');h.look(.7,0);h.tear(T,.7);g.pose((1.2,-.1),(1.2,-.1),head=(.06+.14*(k>.45),0,0));g.face('sad' if k<.7 else 'angry',0,1,'open');g.look(-.7 if k<.45 or k>.7 else -.2,-.9 if .45<k<.7 else 0);c(k,T)
    return u
def pface():
    daystreet();h=hero((0,0,0));sunlit(0,0,1.);z=pz((0,0,0),.78);w=tw(21,11,'pface');q0=tw(21,7,'pface');F=[sph((0,0,0),(.05,.03,.05),mat('chs',(.98,.72,.20),.5),None,seg=10) for _ in range(16)];r=random.Random(3);V=[(r.uniform(-2,2),r.uniform(-1.6,-.2),r.uniform(0,2.6)) for _ in F];c=S3(((.5,-2.9,1.5),(0,0,1.55)),((.1,-2.2,1.5),(0,-.1,1.6)),28,focus=at(h),f=2.)
    def u(k,t,T):
        q=max(0,min(1,(t-q0)/max(.1,w-q0)));s=t-w;e=lerp(-3.4,-.44,q);z.location=(.9*(1-q),e,1.53+.5*sin(pi*q)-.32*max(0,s-.45)**2*3);z.rotation_euler=(pi/2*(.4+.6*q),0,7*(1-q));z.scale=(.78,)*3;h.pose((.4,.3+1.*(s>0)),(.4,.3+1.*(s>0)),head=(-.16*max(0,1-abs(s-.08)*6) if s>0 else 0,0,0));h.face('shock' if s<.9 else 'happy',.3,1,'open');h.look(.2,0)
        for o,(x,y,v) in zip(F,V): o.hide_render=s<0;s_=max(0,s);o.location=(x*s_,-.45+y*s_,max(.03,1.55+v*s_-4.*s_*s_))
        c(k,T)
    return u
def sauce(h):
    r=mat('sau',(.72,.07,.03),.3);y=mat('chs',(.98,.72,.20),.5);[sph(l,(a,.022,a*1.1),m,h.f,seg=12) for l,a,m in(((-.17,-.015,.13),.07,r),((.19,-.015,-.10),.08,y),((.06,-.015,.21),.06,y),((-.20,-.015,-.13),.05,r))];cyl((.13,-.03,.16),.05,.018,mat('pep',(.70,.10,.05),.5),h.f,(pi/2,0,0),14)
def drop_():
    daystreet();h=hero((0,0,0));sauce(h);litup(0,0,.9);d=sph((0,0,0),(.035,.035,.055),mat('ownd',(.45,.70,1),.1,emit=1.1),None,seg=14);w=tw(22,5,'drop_');S_=[sph((0,0,0),.014,mat('ownd'),None,seg=8) for _ in range(8)];c=S3(((.1,-2.3,1.55),(0,0,1.62)),((0,-1.6,1.55),(0,0,1.66)),28,focus=lambda:(0,-.3,1.6),f=2.)
    def u(k,t,T):
        q=(t-w+.35)/.35;d.hide_render=not 0<q<1;d.location=(.06,-.33,lerp(2.7,1.80,max(0,min(1,q))**1.6));s=t-w
        for i,o in enumerate(S_): o.hide_render=not 0<s<.4;s_=max(0,s);o.location=(.06+.7*s_*cos(i*.8),-.36-.3*s_*abs(sin(i*.8)),1.80+1.1*s_-4*s_*s_)
        h.pose(*CALM,head=(-.10*ease(s*4) if s>0 else .05,0,0));h.face('sad' if s<0 else 'shock',0,1,'open' if s>-.9 else 'shut');h.look(.1,.9 if s>0 else -.4);c(ease(k),T)
    return u
def back_():
    daystreet();h=hero((-.35,0,0));sauce(h);grey(h);g=gregg((1.0,.55,0),-.5);litup(0,0,1.1);C_=Cl(h,k=1.35,n=70,dz=2.36);c=S3(((.2,-3.0,1.2),(-.2,0,1.5)),((.1,-4.0,1.0),(.05,0,1.65)),27,focus=at(h),f=3.)
    def u(k,t,T): C_(T,back(min(1,t/.3)));a=T*8;h.pose((.3,2.2+.15*sin(a)),(.3,2.2-.15*sin(a)),.25*max(0,sin(a)),.25*max(0,-sin(a)),head=(-.22,0,0),z=.10*abs(sin(a)));h.face('joy',.7,1,'happy' if k>.5 else 'open');h.tear(T,.6);g.pose((.4,2.2),(.4,2.2),z=.08*abs(sin(T*8+1)));g.face('joy',.4,1,'open');c(ease(k),T)
    return u
def wetq():
    l,h=ward(warm=1.5);grey(h);sauce(h);C_=Cl(h,k=.95,n=30,dz=2.2,dark=.13);M=Motes((0,-.3,1.5),(3,1.4,2),40);h.r.location=(-1.0,-.15,0);c=S3(((-.2,-3.5,1.6),(-.35,.1,1.4)),((.0,-2.6,1.6),(-.2,.2,1.45)),27,focus=at(l),f=2.8)
    def u(k,t,T): M(T);C_(T);l.pose((.5,.25),(.5,.25),head=(0,.16,0));say(l,'L',T,'happy','open');l.look(-.7,0);h.pose((1.3,.3),(1.3,.3),head=(.02,0,0));h.face('cry',0,1,'open');h.tear(T,1);h.look(.7,.1);c(k,T)
    return u
# ------------------------------------------------------------------ 24 25
def home_():
    daystreet();l=lily((-.50,0,0),.1);h=hero((.52,0,0),-.1);grey(h);sunlit(-.3,0,1.1);L_=Lk(l,k=1.,dz=2.36);C_=Cl(h,k=1.1,n=44);c=S3(((-.5,-4.2,1.2),(0,0,1.4)),((.1,-3.4,1.35),(0,0,1.55)),27,focus=at(h),f=3.)
    def u(k,t,T): L_(T);C_(T);l.walk(T,1.3,.5);l.face('joy',.2,1,'happy' if int(t)%2 else 'open');h.walk(T+.4,1.3,.5);h.face('joy',.2,1,'open');h.look(-.7,-.1);c(k,T)
    return u
def solucky():
    daystreet();h=hero((0,0,0));grey(h);litup(0,0,1.1);C_=Cl(h,k=1.05,n=46,dz=2.24);c=S3(((.3,-2.9,1.4),(0,0,1.55)),((.0,-2.1,1.5),(0,0,1.66)),28,focus=at(h))
    def u(k,t,T): C_(T);h.pose((.4,1.2*ease(t*2)),(.4,1.2*ease(t*2)),head=(-.14,.05*sin(T*3),0));h.face('joy',.15,1,'happy' if t>.5 else 'open');c(ease(k),T)
    return u
def gonec():
    room((.20,.37,.41),1.1);bed(0,.25,1.55,(.90,.50,.05));h=hero((0,.45,.30));light((1.5,-2.4,2.9),(0,.2,1.3),45,.5,(1,.90,.62));ray((2.4,-.6,3.6),(.1,.3,.8),.12,.6,(1,.86,.5),.10);c=S3(((.5,-3.7,1.7),(0,.2,1.5)),((.0,-2.8,1.65),(0,.3,1.62)),27,focus=at(h),f=2.4);w=tw(25,5,'gonec')
    def u(k,t,T): s=t>w*.8;e=ease(t*2);h.pose((.3,.3+1.9*e*(not s)),(.3,.3+1.9*e*(not s)),head=(-.20*s,0,.3*sin(T*4)*s));h.face('happy' if not s else 'shock',0,1,'shut' if t<.4 else 'open');h.look(.6*sin(T*4)*s,.9*s);c(ease(k),T)
    return u
def ten2():
    room((.20,.37,.41),1.);box((0,-.20,.78),(1.9,.75,.08),mat('sbdw',(.55,.34,.18),.6),None,.02);m=bill((0,-.28,1.02),1.1);h=hero((0,.42,0));light((0,-1.9,2.6),(0,-.1,1.1),55,.5,(1,.84,.6));c=S3(((.3,-2.6,1.6),(0,0,1.3)),((.05,-1.8,1.45),(0,0,1.28)),28,focus=lambda:(0,-.25,1.1),f=3.)
    def u(k,t,T): m.location.z=1.02+.03*sin(T*4);m.rotation_euler=(-.15,0,.2*sin(T*2));h.pose((.6,.2),(.6,.2),head=(.14,0,0));h.face('shock',.2*ease(t*3),1,'open',1.06);h.look(0,-.8);c(k,T)
    return u
def heart_():
    room((.12,.16,.26),.6);h=hero((0,0,0));light((-.7,-2.2,1.9),(0,0,1.5),30,.3,COLD_);light((1.0,-1.9,1.9),(0,0,1.5),14,.3,GLOW);c=S3(((0,-2.2,1.5),(0,0,1.56)),((0,-1.1,1.52),(0,0,1.58)),29,focus=at(h))
    def u(k,t,T): h.pose(*CALM,head=(0,0,0));h.face('shock',.15,1,'open',1.12);c(ease(k*1.3),T)
    return u
# ------------------------------------------------------------------ 26 27 28: the garden
def garden_(k=1.):
    """behind the house: grass, a white fence, flowers"""
    daystreet();g=mat('gr3',(.16,.42,.08),.95);box((0,6,.02),(24,24,.06),g,None,0);r=random.Random(5);w=mat('fnc',(.88,.86,.80),.7);[box((-5.4+.36*i,3.4,.52),(.20,.06,.95),w,None,.03) for i in range(31)];[box((0,3.45,z),(11.2,.05,.09),w,None,.01) for z in(.32,.74)]
    for i in range(46):
        x,y=r.uniform(-3.6,3.6),r.uniform(.4,3.1)
        if abs(x)<1.0 and y<1.6: continue
        c_=((1,.25,.30),(1,.80,.10),(.95,.95,.95),(.60,.35,.95))[i%4];cyl((x,y,.14),.012,.20,mat('flwst',(.10,.35,.08),.8),None,v=6);sph((x,y,.26),(.055,.055,.035),mat('flw%d'%(i%4),c_,.6),None,seg=10)
    [tube([(x:=r.uniform(-3.5,3.5),y:=r.uniform(-1.6,3),.04),(x+.03,y,.16)],.010,mat('grb',(.20,.52,.10),.9),None) for _ in range(90)]
def garden():
    garden_();h=hero((-.2,2.6,0));light((0,-1.2,2.4),(0,1.,1.2),40,.6,(1,.84,.6));c=shake(S3(((.4,-3.0,1.1),(0,2,1.2)),((-.1,-2.6,1.2),(0,1,1.4)),26,focus=at(h),f=3.),.02)
    def u(k,t,T): h.walk(T,2.5,.95);h.r.location.y=2.6-2.2*k;h.face('shock',.4,1,'open');c(k,T)
    return u
def _under(wl=True):
    garden_();ladder(0,.35,1.0);l=lily((0,.30,0));grey(l);litup(0,0,1.1);C_=Cl(l,k=.85,n=36,dz=2.20);return l,C_
def there_():
    l,C_=_under();W_=[tw(26,i,'there_') for i in(9,12)];e,K_=mirror((.0,0,0),.60);e.parent=l.b;h=hero((-1.35,-.9,0),pi-.55);S_=Shards((.1,-.3,.1),14,7);c=S3(((.5,-4.9,1.3),(0,.2,1.35)),((.1,-3.3,1.4),(0,.3,1.42)),26,focus=at(l),f=3.4)
    def u(k,t,T): C_(T);S_(.9);l.pose((1.25,-.30),(1.25,-.30),head=(0,.06*sin(T*3),0));e.location=(0,-.62,.92);l.face('happy',0,l.idle(T),'open');h.pose(*CALM,head=(0,0,-.1));c(ease(k*1.15),T)
    return u
def turn_():
    l,C_=_under();c=S3(((.2,-2.6,1.2),(0,.3,1.35)),((0,-1.8,1.35),(0,.3,1.46)),28,focus=at(l),f=1.8)
    def u(k,t,T): C_(T);l.pose((.3,.2),(1.3,.1+.1*sin(T*9)),head=(-.03,.10*sin(T*3),0));say(l,'L',T,'happy','open');c(ease(k),T)
    return u
def wouldy():
    """both under one cloud, brother and sister hug"""
    garden_();h=hero((-.25,0,0),.95);l=lily((.25,-.06,0),-.95);grey(h);grey(l);light((-.3,-2.9,2.3),(0,0,1.4),60,.4,(1,.80,.55));C_=Cl(None,(0,0,2.25),1.4,60);c=S3(((-.5,-3.9,1.3),(0,0,1.45)),((0,-2.9,1.4),(0,0,1.55)),27,focus=at(h),f=2.6)
    def u(k,t,T): C_(T,1,1.55);l.pose((1.3,-.3),(1.3,0),head=(.02,-.1,0));h.pose((1.3,0),(1.3,-.35),head=(.14,.08,0));h.face('cry',0,1,'shut');h.tear(T,.9);l.face('joy',0,1,'happy');c(k,T)
    return u
def lastl():
    """sun and rain together: a rainbow over the two"""
    garden_();h=hero((-.40,0,0),.10);l=lily((.42,-.05,0),-.10);grey(h);grey(l);litup(0,0,1.3);C_=Cl(None,(0,.05,2.35),1.5,64);R_=[tor((0,3.2,1.2),2.1-.085*i,.045,flat('rbw%d'%i,c_,.95),None,(pi/2,0,0)) for i,c_ in enumerate(((1,.12,.08),(1,.50,.05),(1,.88,.10),(.15,.80,.20),(.12,.45,1),(.50,.20,.90)))];w=tw(28,11,'lastl');c=S3(((.3,-4.4,1.3),(0,0,1.65)),((0,-3.3,1.4),(0,0,1.66)),27,focus=at(h),f=3.2)
    def u(k,t,T):
        C_(T,1,1.55);h.pose((.2,.1),(.9,.35),head=(-.02,.04*sin(T*2),0));l.pose((.9,.35),(.3,.1+2.1*ease((t-w)*2)+.2*sin(T*8)*(t>w)),head=(-.02,-.04*sin(T*2),0));say(h,'K',T,'happy','open') if t<w+1.2 else h.face('happy',0,h.idle(T),'open');l.face('joy',0,1,'open' if t<w else 'happy');q=max(.001,ease(t*.9));[setattr(o,'scale',(q,q,q)) for o in R_];c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
