"""shots of "laugh": a serious clown, a duck on a teacher, empty shoes, the worst joke in the world, and a father in his socks"""
from lie_shots import *
from lie_shots import _wrap,_mroom,_nroom,_bench
import w3,memes
KEEP=STILL=()
SH=[(0,0,'flyg'),(0,3,'oneha'),(1,0,'grim_'),(1,4,'clown_'),(2,0,'fartt'),(2,6,'holdit'),(3,0,'dinner_'),(3,10,'dadlol'),(4,0,'dadpoof'),(4,1,'dshoes'),(5,0,'plate_'),(5,13,'momsad'),(6,0,'gfunny'),(6,12,'tapem'),(7,0,'whisp'),(7,5,'duckhead'),(8,0,'bite_'),(8,4,'think_'),(8,13,'safe_'),(9,0,'gshake'),(10,0,'glol'),(11,0,'gpoof'),(11,4,'gshoes'),(12,0,'nosleep'),(12,6,'ring_'),(13,0,'itsg'),(14,0,'gcall'),(15,0,'where_'),(16,0,'party_'),(16,8,'pizza_'),(16,13,'dadhere'),(17,0,'htear'),(17,5,'dadwait'),(18,0,'easy_'),(19,0,'vids_'),(19,5,'tickle_'),(19,10,'duckme'),(20,0,'trysm'),(20,8,'forgot_'),(21,0,'lasks'),(22,0,'askmom'),(22,4,'hermem'),(23,0,'why_'),(24,0,'bq_'),(25,0,'quiet_'),(25,3,'worstj'),(26,0,'corner_'),(27,0,'momlol'),(28,0,'alllol'),(28,4,'allpoof'),(29,0,'there_'),(29,4,'socks_'),(30,0,'dadsay'),(30,4,'hugall'),(31,0,'send_'),(31,8,'poofall'),(31,13,'shoesall'),(32,0,'mayor_'),(32,6,'mayor2'),(33,0,'yw_'),(33,8,'sadgo'),(33,12,'whom_')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/laugh/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
# ------------------------------------------------------------------ things
def pa(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.10,**dict(dict(skin=(.90,.60,.42),top=(.12,.34,.36),sleeve=(.12,.34,.36),pants=(.20,.14,.10),shoes=(.34,.15,.06),hair=(.16,.05,.018),cut='side',beard=(.16,.05,.018),iris=(.05,.17,.06)),**k))
def socks(p,c=(.85,.10,.08)):
    """no shoes: white socks with a coloured toe and a coloured ring"""
    for n in('s','so'):
        b=bs(p.mats['legs',n]);b['Base Color'].default_value=(.90,.88,.82,1);b['Roughness'].default_value=.95
    m=mat('sock%.2f%.2f'%c[:2],c,.95)
    for L in p.leg: box((0,-.185,-.55),(.326,.10,.116),m,L,.03);box((0,0,-.40),(.322,.342,.035),m,L,.01);box((0,0,-.46),(.318,.338,.07),mat('sockw',(.90,.88,.82),.95),L,.01)
    return p
def shoes_(x,y,c=(.34,.15,.06),rz=0,k=1.,z=0,p=None):
    """a pair of shoes, nobody in them"""
    e=emp((x,y,z),p,(0,0,rz));e.scale=(k,)*3;m=mat('sho%.2f%.2f%.2f'%c,c,.5)
    for d in(-1,1): f=emp((d*.18,0,0),e,(0,0,-d*.12));box((0,0,.10),(.30,.42,.15),m,f,.045);box((0,.07,.19),(.28,.26,.10),m,f,.04);box((0,-.002,.02),(.315,.435,.04),mat('shw',(.85,.84,.80),.6),f,.01);box((0,.08,.240),(.20,.18,.012),flat('shk',(.02,.015,.015),1.),f,.004);[box((0,-.07+.05*i,.182),(.16,.014,.014),mat('shw'),f,.003) for i in range(2)]
    return e
def clown(loc=(0,0,0),rz=0):
    """a clown who works in an office"""
    p=P3(loc,rz,1.0,skin=(.92,.88,.84),top=(.88,.87,.84),coat=(.05,.06,.09),tie=(.65,.05,.05),pants=(.05,.06,.09),shoes=(.75,.06,.04),hair=(.85,.08,.03),cut='mop',iris=(.05,.20,.40));r=mat('cnose',(.95,.04,.03),.25);sph((0,-.10,-.045),(.085,.085,.085),r,p.f,seg=22);[disc(.045,.045,flat('cchk',(.95,.35,.35),1.),p.f,(d*.20,-.012,-.10)) for d in(-1,1)];return p
def mayor(loc=(0,0,0),rz=0):
    p=P3(loc,rz,1.04,skin=(.90,.62,.50),top=(.86,.85,.80),coat=(.07,.06,.10),pants=(.06,.06,.08),shoes=(.04,.03,.03),hair=(.55,.55,.57),cut='side',beard=(.60,.60,.62),belly=.12,iris=(.16,.30,.45));k=mat('tophat',(.03,.03,.04),.5);e=emp((0,.02,.66),p.h);cyl((0,0,.0),.42,.035,k,e,v=36);cyl((0,0,.22),.27,.42,k,e,v=36,r2=.30);cyl((0,0,.07),.275,.09,mat('hband',(.60,.05,.05),.6),e,v=36)
    g=GOLD();[sph((.24*sin(a),-.245,.50-.20*cos(a*.9)),(.034,.02,.034),g,p.t,seg=10) for a in[-1.3+.26*i for i in range(11)]];cyl((0,-.25,.27),.085,.03,g,p.t,(pi/2,0,0),24);return p
class Poofer:
    """a person who goes up in smoke at a moment and leaves only the shoes"""
    def __init__(s,p,c,when,k=1.):
        s.p=p;s.w=when;r=p.r;s.s=r.scale.x;s.sh=shoes_(r.location.x,r.location.y,c,r.rotation_euler[2],s.s*1.02);s.pf=Puff((r.location.x,r.location.y-.35,1.0),1.2*k,16)
    def __call__(s,t):
        z=t>=s.w;s.p.r.scale=((.001 if z else s.s),)*3;s.pf(t-s.w+.06);q=t-s.w;s.sh.scale=((s.s*1.02 if z else .001),)*3;s.sh.location.z=.28*abs(sin(min(pi,max(0,q)*9))) if z else 0;return z
def serious(p,T,i=0): p.face('neutral',0,p.idle(T+i),'open');p.look(.5*sin(T*1.3+i*2),0)
def duckhat(p,k=2.6,z=.60): d=memes.duck((0,.02,z),0,k);d.parent=p.h;return d
def joyw(x=0,y=0,e=1.25,n=46):
    """the other side: the same town, but everybody laughs"""
    daystreet();sunlit(x,y,e);F=confetti(n,2,(x,y+.6,0),2.2);B=[];C=((.95,.15,.12),(1,.66,.05),(.10,.50,.90),(.15,.70,.35),(.95,.35,.62))
    for i in range(9): e_=emp(((-1)**i*(1.0+.33*i),2.2+1.1*(i%4),2.6+.5*(i%3)));sph((0,0,0),(.27,.27,.33),mat('vilbal%d'%(i%5),C[i%5],.25),e_,seg=22);cyl((0,0,-.75),.007,.9,mat('shw',(.85,.84,.80),.6),e_,v=6);B.append(e_)
    def u(T):
        F(T)
        for i,b in enumerate(B): b.location.z=2.7+.5*(i%3)+.10*sin(T*1.6+i);b.rotation_euler=(0,.10*sin(T*1.3+i),0)
    return u
def cloudt(rows,loc,s=.17):
    """a thought cloud with words"""
    e=emp(loc);w=flat('bubw',(.95,.95,.93),1.);n=max(map(len,rows));W=s*(.36*n+.55);H=s*(.62*len(rows)+.55);O=[sph((W*.72*cos(a),.04,H*.72*sin(a)),(W*.48,.03,H*.60),w,e,seg=20) for a in[i*pi/4 for i in range(8)]]+[sph((0,.03,0),(W,.03,H),w,e,seg=24)]+[sph((-W*.55-.11*i,0,-H-.14-.14*i),(.085-.025*i,.02,.075-.022*i),w,e,seg=14) for i in range(3)]+[word(a,(0,-.03,s*(.58*(len(rows)-1)-1.16*i-.36)),s,flat('bubd',(.02,.02,.03),1.),e,ext=.004) for i,a in enumerate(rows)]
    for o in O: o.visible_shadow=False
    def u(t,a=0,b=99): q=back((t-a)/.22) if a<=t<b else 0;e.scale=(max(.0001,q),)*3
    return u
def gphone(p,side=1,k=.62): return phone_(p.arm[side],(0,-.14,-.60),(1.2,0,0),k)
# ------------------------------------------------------------------ 0 1
def flyg():
    daystreet();X=[]
    for i in range(10): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.6*i;X.append(one_(i*3+1,(x,y,0),0 if i%2 else pi))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.9,2.5),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,p in enumerate(X): p.walk(T+i*.3,1.,.4);p.face('neutral',0,1,'open');p.h.rotation_euler=(.10,0,0);p.r.location.y=p.x0.y+(.6 if p.rz else -.6)*T
        c(ease(k),T)
    return u
def oneha():
    """a man reads something funny, laughs, and is gone"""
    daystreet();a=one_(1,(0,0,0),.05);n_=[one_(6,(-1.15,.9,0),.5),rosa3((1.15,.8,0),-.5)];litup(0,0,1.25);P_=Poofer(a,(.07,.05,.04),tw(0,7,'oneha'),1.);g=gphone(a);c=S3(((.4,-4.0,1.3),(0,0,1.35)),((.05,-3.3,1.35),(0,0,1.25)),27,focus=(0,0,1.3),f=3.)
    def u(k,t,T):
        z=P_(t);q=t>tw(0,4,'oneha')-.15
        if q: lol(a,T)
        else: a.face('happy',0,1,'open')
        a.arm[1].rotation_euler=(-1.35,.25,0);[(p.pose((.3,.2) if not z else (.9,.5),(.3,.2) if not z else (.9,.5),head=(-.04*z,0,0)),p.face('shock' if q else 'neutral',.3*z,1,'open'),p.look((.7,-.7)[i],-.5*z)) for i,p in enumerate(n_)];c(ease(k),T)
    return u
def grim_():
    daystreet();P_=[one_(1,(-1.2,.55,0),.12),mama((-.42,.1,0),.05),one_(6,(.42,.1,0),-.05),prof((1.2,.55,0),-.12),finn((0,1.5,0))];litup(0,0,1.2);c=S3(((-1.3,-3.6,1.45),(-.5,0,1.45)),((1.0,-3.4,1.45),(.35,0,1.45)),27,focus=(0,0,1.5),f=3.4)
    def u(k,t,T): [(p.pose(*CALM,head=(.02,0,0)),serious(p,T,i)) for i,p in enumerate(P_)];c(k,T)
    return u
def clown_():
    """he has a red nose, a briefcase and a tax paper"""
    daystreet();p=clown((0,0,0),.05);litup(0,0,1.25);b=emp((0,0,-.78),p.arm[0]);box((0,0,-.06),(.14,.56,.36),mat('brief',(.25,.11,.04),.5),b,.03);tor((0,0,.14),.07,.014,mat('ktx',INK),b,(0,pi/2,0));w=tw(1,7,'clown_');B=Bub(['I DO','TAXES'],(.72,.15,2.28),.19,-1);c=S3(((.5,-3.8,1.3),(.05,0,1.3)),((.1,-2.6,1.5),(.10,0,1.58)),27,focus=at(p),f=2.6)
    def u(k,t,T): B(t,w-.1);p.pose((.1,.08),(.1,.1),head=(.02,0,0));serious(p,T);p.look(0,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 2
def _class(t='QUIET!',s=.40): klass(t,2.24,s)
def fartt():
    """he writes on the board, and then"""
    _class('QUIET!');p=prof((.10,.25,0),pi);w=tw(2,3,'fartt');gm=mat('fartm',(.42,.50,.10),1.,emit=.18);r=random.Random(4);G_=[(sph((0,0,0),.1,gm,None,seg=14),r.uniform(-.5,.5),r.uniform(-.1,.5),r.uniform(0,.35)) for _ in range(12)];h=hero((-.95,-.75,0),pi*.84);g=gregg((1.25,-.7,0),-pi*.84);c=shake(S3(((.4,-4.2,1.5),(.05,0,1.3)),((.10,-3.0,1.35),(.08,0,1.2)),27,focus=at(p),f=3.),.006)
    def u(k,t,T):
        z=t>w;v=.03*sin(T*55)*max(0,1-(t-w)/.9)*z;p.pose((.2,.1),(1.5+.1*sin(T*9)*(not z),.3),lean=(-.05*z,0,v));p.h.rotation_euler=(0,0,.5*ease((t-w-1.)*4))
        for o,dx,dz,d in G_: q=(t-w-d)/1.1;o.hide_render=not 0<q<1;o.location=(.10+dx*q*1.4,-.15-.55*max(0,q),.72+dz*q*1.1);o.scale=(max(.001,.10+.20*q)*(1-max(0,q))**.5 if 0<q<1 else .001,)*3
        [x.pose((.3+.9*z,.2),(.3+.9*z,.2),head=(-.06*z,0,0)) for x in(h,g)];c(ease(k),T)
    return u
def holdit():
    """three red faces that must not laugh"""
    _class('QUIET!');P_=[lily((-.92,.25,0),.14,skirt=None) if 0 else rosa3((-.92,.25,0),.14),hero((0,-.12,0)),gregg((.90,.2,0),-.14)];ck=mat('vilchk',(.95,.16,.10),.6);CH=[[sph((d*.20,-.02,-.115),(.10,.07,.085),ck,p.f,seg=18) for d in(-1,1)] for p in P_];T_=[[sph((0,0,0),.02,mat('swt',(.55,.80,1),.1,emit=.5),p.h,seg=8) for _ in range(3)] for p in P_];R_=light((0,-1.9,1.5),(0,0,1.5),22,.5,(1,.25,.12));c=shake(S3(((-.5,-3.5,1.5),(-.2,0,1.55)),((.15,-2.5,1.55),(0,0,1.60)),27,focus=at(P_[1]),f=3.),.006)
    def u(k,t,T):
        for i,p in enumerate(P_):
            b=.022*sin(T*48+i*2);s=1+.10*sin(T*9+i);p.pose((.6,-.15),(.6,-.15),head=(.02,b,b),z=.012*abs(sin(T*30+i)));p.face('shock',0,1,('shut','open','shut')[(i+int(t*1.5))%3],1.1);p.mo.scale=(.35,1,.14);p.look(.6*sin(T*4+i),.2);[setattr(o,'scale',(.11*s,.08*s,.095*s)) for o in CH[i]]
            for j,o in enumerate(T_[i]): q=(T*1.3+j/3+i*.2)%1;o.location=((-.34,.34,-.30)[j],-.26,.56-.45*q)
        c(ease(k),T)
    return u
# ------------------------------------------------------------------ 3 4 5: dad
TB=.78
def _din(k=1.):
    """the table at home: mom, dad, the kids"""
    _mroom();w=mat('sbde',(.38,.22,.11),.7);box((0,-.55,TB),(2.7,.85,.08),w,None,.02);[box((x*1.2,-.55+y*.32,TB/2),(.09,.09,TB),w,None,.01) for x in(-1,1) for y in(-1,1)];pl=mat('vilpl',(.90,.90,.92),.3);[(cyl((x,-.62,TB+.05),.17,.02,pl,None,v=26),sph((x,-.62,TB+.07),(.11,.11,.035),mat('pasta',(.95,.62,.16),.6),None,seg=14)) for x in(-.95,-.32,.95)];light((0,-2.4,2.6),(0,0,1.3),52*k,.7,(1,.80,.55))
def _plate(x=.32): cyl((x,-.62,TB+.05),.17,.02,mat('vilpl',(.90,.90,.92),.3),None,v=26);[box((x+d*.24,-.62,TB+.046),(.022,.20,.01),mat('chrm',(.80,.80,.82),.15,1),None,.003) for d in(-1,1)]
def _fam(): return lily((-.95,.12,.12),.2),hero((-.32,.12,0),.05),mama((.95,.12,0),-.25)
def dinner_():
    _din();_plate();l,h,m=_fam();d=pa((.32,.12,0),-.05);w=tw(3,7,'dinner_');c=S3(((-.5,-4.2,1.6),(0,0,1.35)),((.25,-3.3,1.6),(.12,0,1.42)),27,focus=at(d),f=3.)
    def u(k,t,T):
        d.pose((.8,.6),(1.2+.2*sin(T*8),.35),head=(0,.10*sin(T*5),0));d.face('joy',.6*abs(sin(T*12)),1,'open');d.look(.7*sin(T*3),0)
        for i,p in enumerate((l,h,m)): p.pose((.7,-.1),(.7,-.1),head=(0,0,(.45,.35,-.4)[i]));p.face('neutral',0,p.idle(T+i),'open');p.look((.7,.7,-.7)[i],0)
        c(ease(k),T)
    return u
def dadlol():
    _din();_plate();l,h,m=_fam();d=pa((.32,.05,0),0);c=shake(S3(((.25,-2.9,1.55),(.25,0,1.55)),((.34,-2.0,1.6),(.32,0,1.66)),28,focus=at(d),f=2.2),.008)
    def u(k,t,T):
        lol(d,T);[(p.pose((.5,-.15),(.5,-.15),head=(0,0,(.4,.35,-.4)[i])),p.face('shock',.3,1,'open',1.1),p.look((.7,.7,-.7)[i],.1)) for i,p in enumerate((l,h,m))];c(ease(k),T)
    return u
def dadpoof():
    _din();_plate();l,h,m=_fam();d=pa((.32,.12,0));P_=Poofer(d,(.34,.15,.06),.06,1.1);c=S3(((.1,-3.6,1.5),(.15,0,1.4)),((.2,-3.3,1.5),(.2,0,1.4)),27,focus=(0,0,1.5),f=3.)
    def u(k,t,T): lol(d,T);P_(t);[(p.pose((1.2,.3),(1.2,.3),head=(-.06,0,(.4,.35,-.4)[i]),lean=(-.05,0,0)),p.face('shock',.3,1,'open',1.12),p.look((.7,.7,-.7)[i],0)) for i,p in enumerate((l,h,m))];c(ease(k),T)
    return u
def dshoes():
    """the floor, two brown shoes, a little smoke"""
    _mroom();s=shoes_(0,0,rz=.12,k=1.25);h=hero((-.80,.75,0),.45);m=mama((.85,.85,0),-.45);F=dust_((0,0,.2),(.1,.1,1.9),26,(.9,.9,1),.018);light((0,-1.3,2.4),(0,0,.1),40,.4,(1,.86,.62));c=S3(((.5,-2.6,1.25),(0,.1,.35)),((.1,-1.7,.75),(0,.05,.28)),27,focus=(0,-.1,.2),f=1.8)
    def u(k,t,T): F(T);[(p.pose((.3,.1),(.3,.1),head=(.35,0,0)),p.face('sad',0,1,'open'),p.look(0,-.9)) for p in(h,m)];c(ease(k),T)
    return u
def plate_():
    """his shoes stand on his chair, mom brings the plate"""
    _din(.7);chair3(.32,.20,0,1.15);shoes_(.32,-.34,rz=.05,k=.66,z=TB+.04);m=mama((1.02,.42,0),-.55);h=hero((-.35,.12,0),.1);l=lily((-.98,.12,.12),.2);pl=mat('vilpl',(.90,.90,.92),.3);P_=emp((.9,-.3,1.3));cyl((0,0,0),.17,.02,pl,P_,v=26);sph((0,0,.02),(.11,.11,.035),mat('pasta',(.95,.62,.16),.6),P_,seg=14);w=tw(5,7,'plate_');c=S3(((-.6,-3.8,1.7),(.1,0,1.2)),((.15,-2.8,1.65),(.25,0,1.10)),27,focus=(.3,0,1.),f=3.)
    def u(k,t,T): q=ease(t/max(.5,w+.3));P_.location=(lerp(.80,.32,q),lerp(-.25,-.62,q),lerp(1.35,TB+.05,q));m.pose((1.25-.2*q,-.35),(1.25-.2*q,.1),head=(.18,0,0),lean=(.08,0,0));m.face('sad',0,m.idle(T),'open');m.look(-.5,-.7);[(p.pose((.55,-.1),(.55,-.1),head=(.16,0,.3)),p.face('sad',0,p.idle(T+i),'open'),p.look(.6,-.5)) for i,p in enumerate((h,l))];c(ease(k),T)
    return u
def momsad():
    _din(.55);shoes_(.50,-.42,rz=-.2,k=.62,z=TB+.04);m=mama((0,.10,0),.05);c=S3(((.2,-2.6,1.55),(.02,0,1.45)),((.08,-1.9,1.6),(.03,0,1.55)),28,focus=at(m),f=2.)
    def u(k,t,T): m.pose((.8,-.3),(.8,-.3),head=(.16,0,-.10));m.face('sad',0,m.idle(T),'open');m.look(.6,-.7);m.tear(T,.8);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 6 7 8 9 10 11: Greg and the duck
def gfunny():
    """a bucket on his head, a banana as a phone, a dance"""
    daystreet();g=gregg((.05,0,0));litup(0,0,1.3);b=emp((0,.0,.66),g.h);m_=mat('bck',(.10,.45,.80),.4);cyl((0,0,.14),.50,.46,m_,b,v=32,r2=.36);tor((0,0,-.09),.50,.03,m_,b);n=tube([(.0,-.10,.20),(.0,-.22,.05),(.0,-.20,-.14)],.05,mat('ban',(.95,.75,.10),.6),None);n.parent=g.arm[1];n.location=(0,.02,-.70);X=[one_(1,(-1.25,1.0,0),.5),one_(6,(1.3,1.,0),-.5)];w=tw(6,8,'gfunny');c=S3(((-.5,-4.0,1.3),(0,0,1.3)),((.15,-2.9,1.4),(.03,0,1.5)),27,focus=at(g),f=2.8)
    def u(k,t,T): s=sin(T*10);g.pose((.3,1.2+.5*s),(1.9,-.55),head=(0,.18*s,0),lean=(0,.10*s,0),z=.07*abs(s));g.face('joy',.5*abs(sin(T*13)),1,'open');g.look(.6*s,0);b.rotation_euler=(0,.18,0);[(p.pose((.9,-.35),(.9,-.35)),p.face('neutral',0,1,'open'),p.look((.7,-.7)[i],0)) for i,p in enumerate(X)];c(ease(k),T)
    return u
def tapem():
    daystreet();g=gregg((.42,0,0),-.35);h=hero((-.48,.0,0),.55);litup(0,0,1.2);tp=mat('viltape',(.80,.80,.78),.5);w=tw(6,14,'tapem')-.25;X=[box((0,-.058,-.155),(.36,.03,.12),tp,g.f,.005),box((0,-.066,-.155),(.30,.03,.09),tp,g.f,.005,(0,.35,0))];c=S3(((.3,-3.0,1.5),(.05,0,1.5)),((.15,-2.3,1.5),(.12,0,1.55)),28,focus=at(g),f=2.4)
    def u(k,t,T): z=t>w;[setattr(o,'hide_render',not z) for o in X];q=math.exp(-((t-w)/.14)**2);h.pose((.3,.2),(.5+1.1*q+.2*z,-.1-.2*q),head=(0,0,.25),lean=(.10*q,0,0));h.face('angry' if z else 'neutral',0,1,'open');h.look(.7,0);g.pose((.4,.3),(.4,.3),head=(-.10*q,0,0));g.face('joy' if not z else 'neutral',.5*abs(sin(T*13))*(not z),1,'open');g.look(-.7,0);c(ease(k),T)
    return u
def whisp():
    _class('MATH TEST',.36);h=hero((-.50,0,0),.05);g=gregg((.40,-.05,0),-.45);c=S3(((.4,-3.0,1.5),(0,0,1.5)),((.12,-2.2,1.52),(.02,0,1.56)),28,focus=at(g),f=2.4)
    def u(k,t,T): g.pose((.3,.2),(1.9,-.75),head=(0,-.10,.1),lean=(0,-.10,0));say(g,'G',T,'joy','open');g.look(-.7,0);h.pose(*CALM,head=(0,.05,0));h.face('neutral',0,h.idle(T),'open');h.look(.8 if t>.5 else 0,0);c(ease(k),T)
    return u
def duckhead():
    """he does not know it"""
    _class('MATH TEST',.36);p=prof((0,.1,0));d=duckhat(p,3.1,.58);d.rotation_euler=(0,0,.35);w=tw(7,8,'duckhead');c=S3(((.3,-3.4,1.5),(0,0,1.5)),((.02,-2.2,1.65),(0,0,1.80)),27,focus=at(p),f=2.4)
    def u(k,t,T): s=sin(T*4);p.pose((.9,-.35),(.9,-.35),head=(.02,.05*s,.15*sin(T*1.7)));serious(p,T);p.brow[0].location.z=.13;d.rotation_euler=(0,-.06*s,.35);c(ease(k*1.2),T)
    return u
def bite_():
    _class('MATH TEST',.36);h=hero((0,0,0));R_=light((0,-1.7,1.4),(0,0,1.5),16,.4,(1,.22,.10));ck=mat('vilchk',(.95,.16,.10),.6);X=[sph((d*.20,-.02,-.115),(.10,.07,.085),ck,h.f,seg=18) for d in(-1,1)];to=box((0,-.055,-.20),(.10,.05,.07),mat('tong',(.95,.25,.30),.4),h.f,.02);c=shake(S3(((.15,-2.1,1.55),(0,0,1.6)),((0,-1.5,1.58),(0,0,1.64)),28,focus=at(h),f=1.9),.008)
    def u(k,t,T): b=.025*sin(T*50);h.pose((.7,-.3),(.7,-.3),head=(.02,b,b));h.face('shock',0,1,'shut' if t>.35 else 'open',1.1);h.mo.scale=(.5,1,.20);c(ease(k),T)
    return u
def think_():
    """boring thoughts against the laugh"""
    _class('MATH TEST',.36);h=hero((-.25,0,0),.05);g=gregg((.95,.45,0),-.35);A=cloudt(['HOMEWORK'],(.20,.1,2.42),.19);B=cloudt(['COLD SOUP'],(.20,.1,2.42),.19);w=tw(8,7,'think_')-.1;v=tw(8,11,'think_')-.1;c=S3(((-.3,-3.3,1.5),(0,0,1.65)),((.05,-2.7,1.55),(0,0,1.78)),27,focus=at(h),f=2.6)
    def u(k,t,T): A(t,w-.3,v);B(t,v);b=.016*sin(T*44);h.pose((1.9,-.75),(1.9,-.75),head=(.05,b,0));h.face('shock',0,1,'shut',1);h.mo.scale=(.45,1,.16);g.pose((.6,-.2),(.6,-.2),head=(0,2*b,0),z=.02*abs(sin(T*20)));g.face('joy',0,1,'happy');c(ease(k),T)
    return u
def safe_():
    _class('MATH TEST',.36);h=hero((0,0,0));c=S3(((-.1,-2.3,1.5),(0,0,1.55)),((0,-1.8,1.55),(0,0,1.6)),28,focus=at(h),f=2.)
    def u(k,t,T): q=ease(t*2);h.pose((.4,.1),(1.9-.6*abs(sin(T*4)),-.9),head=(.06*(1-q),0,0));h.face('neutral',0,1,'open');h.look(0,0);c(ease(k),T)
    return u
def gshake():
    """his cheeks get bigger and bigger"""
    _class('MATH TEST',.36);g=gregg((0,0,0));R_=light((0,-1.6,1.4),(0,0,1.5),26,.4,(1,.20,.08));ck=mat('vilchk',(.95,.16,.10),.6);X=[sph((0,0,0),.1,ck,g.f,seg=18) for _ in(0,1)];c=shake(S3(((.05,-2.2,1.5),(0,0,1.55)),((0,-1.3,1.55),(0,0,1.60)),28,focus=at(g),f=1.9),.012)
    def u(k,t,T):
        s=.7+.9*ease(k*1.3);b=.03*sin(T*55)*(.4+k)
        for d,o in zip((-1,1),X): o.location=(d*(.19+.02*s),-.03,-.115);o.scale=(.11*s,.08*s,.095*s)
        g.pose((.5,-.1),(.5,-.1),head=(0,b,b),z=.02*abs(sin(T*40)));g.face('joy',0,1,'open',1.1+.15*k);g.mo.scale=(.4,1,.2);g.look(0,.2);c(k,T)
    return u
def glol():
    _class('MATH TEST',.36);g=gregg((-.25,-.15,0));p=prof((1.05,.55,0),-.35);d=duckhat(p,2.8,.58);h=hero((-1.15,.35,0),.5);w=tw(10,3,'glol');v=tw(10,8,'glol');c=shake(S3(((-.2,-3.4,1.4),(0,0,1.45)),((.05,-2.5,1.5),(.0,0,1.55)),27,focus=at(g),f=2.6),.014)
    def u(k,t,T):
        if w<t<v: g.pose((.5,.3),(1.5+.1*sin(T*14),.55),head=(-.05,.06*sin(T*9),0),z=.04*abs(sin(T*12)));g.face('joy',tk('G',T),1,'open');g.look(.7,.3)
        else: lol(g,T)
        serious(p,T);p.pose((.9,-.35),(.9,-.35),head=(0,0,-.25));p.look(-.7,0);h.pose((1.3,.2),(1.5,.0),head=(-.05,0,0),lean=(.06,0,0));h.face('shock',.5,1,'open',1.12);h.look(.7,0);c(ease(k),T)
    return u
def gpoof():
    _class('MATH TEST',.36);g=gregg((0,-.10,0));P_=Poofer(g,(.80,.78,.74),.05,1.15);h=hero((-1.05,.25,0),.65);p=prof((1.05,.55,0),-.35);duckhat(p,2.8,.58);c=S3(((.0,-3.3,1.4),(0,0,1.35)),((.0,-2.9,1.3),(0,0,1.15)),27,focus=(0,0,1.3),f=3.)
    def u(k,t,T): lol(g,T);P_(t);h.pose((1.3,-.05),(1.3,-.05),lean=(.08,0,0));h.face('shock',.4,1,'open',1.12);h.look(.7,-.2);p.pose((.9,-.35),(.9,-.35));serious(p,T);p.look(-.7,-.3);c(ease(k),T)
    return u
def gshoes():
    _class('MATH TEST',.36);shoes_(.22,-.45,(.80,.78,.74),.15,1.15);h=hero((-.35,.25,-.0),.35);light((.3,-1.6,2.2),(.1,0,.5),28,.4,(.70,.82,1));c=S3(((.4,-3.2,1.5),(0,0,.9)),((.15,-2.3,1.1),(0,0,.80)),27,focus=(.1,-.2,.7),f=2.6)
    def u(k,t,T): h.pose((.5,-.1),(.5,-.1),head=(.30,0,-.1),lean=(.10,0,0));h.face('cry',0,1,'open');h.look(.3,-.9);h.tear(T,1);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 12 13 14 15
def nosleep():
    _nroom(.8);bed(0,.25,1.7);h=hero((0,.15,.28),0);shoes_(1.15,-.2,(.80,.78,.74),-.3,1.);c=S3(((.7,-3.5,1.7),(.1,0,1.2)),((.2,-2.6,1.7),(.05,0,1.35)),27,focus=at(h),f=2.6)
    def u(k,t,T): h.sit((.55,-.15),(.55,-.15),(.12,0,-.25)) if 0 else h.pose((.8,-.35),(.8,-.35),head=(.10,0,-.3*ease(t)));h.face('sad',0,h.idle(T),'open');h.look(-.4,-.3);c(ease(k),T)
    return u
def ring_():
    """midnight, the phone lights up"""
    _nroom(.45);box((0,-.1,.55),(1.0,.6,1.1),mat('sbdw',(.55,.34,.18),.6),None,.03);f=phone_(None,(0,-.15,1.14),(-pi/2+.45,0,.1),1.1);h=hero((-.95,.35,0),.7);K=Clock((.62,1.1,2.45),.42);L=light((0,-.5,1.6),(-.5,.2,1.5),0,.3,(.4,.75,1));w=tw(12,11,'ring_');V=[tor((0,-.2,1.25),.3,.012,flat('wv',(.5,.85,1),1.2),None) for _ in range(3)];c=S3(((.5,-2.9,1.9),(.05,0,1.5)),((.1,-2.0,1.75),(-.05,0,1.40)),28,focus=(0,-.1,1.2),f=2.6)
    def u(k,t,T):
        z=t>w-.25;K(0 if t>.5 else -1,int(t*2)*6);f.rotation_euler=(-pi/2+.45,0,.1+.06*sin(T*60)*z);L.data.energy=26*z*(.7+.3*sin(T*14));h.pose((.3,.2),(.3+.9*ease((t-w)*3)*z,.0),head=(.12,0,0));h.face('shock' if z else 'sad',0,1,'open',1.05);h.look(.6,-.5)
        for i,o in enumerate(V): q=(T*1.5+i/3)%1;o.hide_render=not z;o.scale=(.4+.9*q,)*3;o.location=(0,-.15,1.2+.05*q)
        c(ease(k),T)
    return u
def _gtxt(e,nm='GREG'): word(nm,(0,-.040,.10),.085,flat('phw8',(.98,.98,1),1.),e,ext=.002)
def itsg():
    """his name on the screen"""
    _nroom(.35);e=phone_(None,(0,-.3,1.5),(0,0,.0),2.2);_gtxt(e);g=minip(gregg,0,-.042,-.175,e,.13);[disc(.032,.032,flat('ph%d'%i,((.9,.1,.1),(.1,.8,.25))[i],1.),e,(d*.07,-.036,-.205)) for i,d in enumerate((-1,1))];h=box((.0,-.15,1.02),(.34,.22,.34),mat('fnh',(.86,.56,.40),.6),None,.07);L=light((0,-1.5,1.6),(0,0,1.5),10,.3,(.45,.75,1));c=shake(S3(((.25,-2.6,1.55),(0,-.3,1.48)),((.03,-1.75,1.52),(0,-.3,1.50)),28,focus=(0,-.35,1.5),f=2.4),.006)
    def u(k,t,T): e.rotation_euler=(0,.02*sin(T*50),0);g.pose((.3,.2),(.4,2.1+.2*sin(T*9)));g.face('joy',0,1,'open');c(ease(k),T)
    return u
def gcall():
    """a place full of light, and Greg in his socks"""
    F=joyw();g=socks(gregg((0,0,0)));f=phone_(None,(.0,0,0),(0,0,0),.62);X=[socks(one_(1,(-1.3,1.3,0),.4),(.10,.50,.90)),socks(rosa3((1.3,1.2,0),-.4),(.15,.70,.35)),socks(one_(6,(.55,2.9,0),-.2),(1,.66,.05))];c=S3(((.2,-2.3,1.5),(0,0,1.5)),((-.1,-4.0,1.3),(0,0,1.15)),26,focus=at(g),f=3.)
    f.parent=g.arm[1];f.location=(.02,-.15,-.58);f.rotation_euler=(1.2,0,0)
    def u(k,t,T): F(T);s=sin(T*8);g.pose((.5,1.6+.4*s),(1.9,-.62),head=(0,.08*s,0),z=.06*abs(s));say(g,'G',T,'joy','open');g.look(.3*s,0);[lol(p,T,i) for i,p in enumerate(X)];c(ease(k),T)
    return u
def where_():
    _nroom(.7);h=hero((0,0,0));f=phone_(h.arm[1],(.02,-.15,-.58),(1.2,0,0),.62);L=light((.5,-.9,1.7),(0,0,1.6),7,.2,(.45,.75,1));c=shake(S3(((-.3,-2.5,1.5),(0,0,1.5)),((-.05,-1.7,1.55),(0,0,1.60)),28,focus=at(h),f=2.),.006)
    def u(k,t,T): h.pose((.9,.4),(1.95,-.62),head=(0,-.04,0));say(h,'K',T,'shock','open');h.look(.5,.2);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 16 17
def party_():
    F=joyw(0,0,1.3,60);C=((.85,.10,.08),(.10,.50,.90),(.15,.70,.35),(1,.66,.05),(.95,.35,.62));X=[socks(one_((0,1,3,4,5,6,7)[i],(x,y,0),-x*.25),C[i%5]) for i,(x,y) in enumerate(((-1.35,.6),(-.5,1.5),(.55,1.3),(1.4,.5),(-1.9,2.4),(1.9,2.3),(0,3.2)))]+[socks(finn((0,-.15,0)),C[0])];c=S3(((1.2,-5.2,2.2),(0,.5,1.3)),((-.6,-4.0,1.4),(0,.4,1.3)),26,focus=(0,0,1.4),f=4.)
    def u(k,t,T):
        F(T)
        for i,p in enumerate(X): lol(p,T,i);i%3==1 and p.pose((.3,2.1+.4*sin(T*10+i)),(.3,2.1-.4*sin(T*10+i)),z=.14*abs(sin(T*8+i)),head=(-.1,0,0))
        c(ease(k),T)
    return u
def pizza_():
    """a tower of pizza as high as a house"""
    F=joyw();n=17;Z_=[];r=random.Random(3)
    for i in range(n): p=pz((.55+r.uniform(-.06,.06),.9+r.uniform(-.05,.05),.08+.17*i),1.45);Z_.append(p)
    g=socks(gregg((-.62,-.1,0),.35));s=pz((-.55,-.62,1.18),.52);s.rotation_euler=(.5,0,0);c=S3(((-.3,-3.4,1.2),(-.1,.2,1.1)),((.1,-4.6,1.2),(.0,.4,1.55)),26,focus=at(g),f=3.6)
    def u(k,t,T): F(T);b=abs(sin(T*9));g.pose((1.35,-.15),(1.35,-.15),head=(.12-.12*b,0,0));g.face('joy',.7*b,1,'happy');[setattr(p,'rotation_euler',(0,.02*sin(T*2+i*.3),i)) for i,p in enumerate(Z_)];c(ease(k),T)
    return u
def dadhere():
    """behind Greg stands a man nobody has seen for three years"""
    F=joyw(0,0,1.15,30);g=socks(gregg((-.55,-.35,0),.15));f=phone_(g.arm[0],(.02,-.15,-.58),(1.2,0,0),.62);d=socks(pa((.52,.9,0),-.08));w=tw(16,15,'dadhere');c=S3(((-.5,-2.9,1.5),(-.35,0,1.55)),((.25,-2.5,1.5),(.30,.4,1.55)),28,focus=lambda:(.5,.7,1.7),f=3.2)
    def u(k,t,T): F(T);q=ease((t-w+.3)*3);g.pose((1.95,-.62),(.3+.2*q,.2+.6*q),head=(0,0,.5*q));say(g,'G',T,'happy','open');g.look(.7*q,0);d.pose((.2,.1),(.4,1.9*ease((t-w)*3)+.15*sin(T*8)*(t>w)));d.face('happy',0,d.idle(T),'open');d.look(-.2,0);c(ease(k),T)
    return u
def htear():
    _nroom(.7);h=hero((0,0,0));f=phone_(h.arm[1],(.02,-.15,-.58),(1.2,0,0),.62);L=light((.6,-1.3,1.7),(0,0,1.6),16,.3,(1,.74,.40));c=S3(((.2,-2.2,1.55),(0,0,1.56)),((.02,-1.35,1.58),(0,0,1.63)),28,focus=at(h),f=1.9)
    def u(k,t,T): h.pose((.3,.1),(1.95-1.1*ease(t*.9),-.62+.3*ease(t*.9)),head=(.02,0,0));h.face('cry',0,1,'open',1.05);h.look(.1,.2);h.tear(T,1);c(ease(k),T)
    return u
def dadwait():
    """a bench, three places free beside him"""
    daystreet();bench(.0,.5);d=socks(pa((-.55,.48,0),.12));light((-1.5,-2.2,2.4),(0,.3,1.1),75,.5,(1,.78,.48));V=('DAY 1','DAY 99','DAY 364','DAY 730','DAY 1,095');n=Num(V,None,(.15,.6,2.28),.36,gold=True);w=tw(17,10,'dadwait');fr=emp((-.60,-.24,.80),None,(-.7,0,.1));box((0,0,0),(.46,.03,.36),mat('sbdp',(.28,.14,.06),.6),fr,.015);box((0,-.02,0),(.38,.012,.28),flat('phk',(.86,.66,.38),.55),fr,0);[minip(f_,x,-.03,-.13,fr,.125) for f_,x in((hero,-.10),(mama,0.),(lily,.10))];c=S3(((.2,-3.0,1.4),(-.2,.4,1.25)),((.1,-4.0,1.35),(0,.4,1.35)),27,focus=at(d),f=3.)
    def u(k,t,T): i=min(4,int(5*t/max(.3,w+.1)));n(i,t,(w+.1)*i/5 if i else None);d.sit((.95,-.25),(.95,-.25),(.20,0,0));d.face('sad',0,d.idle(T),'open');d.look(0,-.7);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 18 19 20
def easy_():
    _nroom(1.1);h=hero((0,0,0));w=tw(18,6,'easy_');c=S3(((.3,-3.0,1.45),(0,0,1.5)),((.03,-1.9,1.55),(0,0,1.60)),28,focus=at(h),f=2.)
    def u(k,t,T):
        z=t>w
        if not z: h.pose((.9,.5),(.9,.5),head=(-.04,.06*sin(T*6),0));say(h,'K',T,'joy','open')
        else: h.pose((.3,.15),(.5,2.0),head=(0,.10,0));h.face('joy',.30*(t<w+.5),1,'open',1.1)
        c(ease(k),T)
    return u
def vids_():
    _nroom(.55);h=hero((-.10,.15,0),.05);e=phone_(None,(.45,-.95,1.05),(0,0,-.35),1.15);e.rotation_euler=(0,0,pi-.35) if 0 else (0,0,-.25);word('LOL',(0,-.040,.06),.13,flat('phw8',(.98,.98,1),1.),e,ext=.002);d=memes.duck((0,-.06,-.17),0,.62);d.parent=e;L=light((.3,-1.1,1.4),(-.1,.1,1.6),14,.3,(.45,.75,1));w=tw(19,4,'vids_');B=Bub('NOT FUNNY',(.10,.2,2.22),.16,-1);c=S3(((.1,-3.2,1.5),(.1,0,1.4)),((.05,-2.6,1.5),(.08,0,1.45)),27,focus=at(h),f=3.4)
    def u(k,t,T): B(t,w-.05);d.rotation_euler=(0,.5*sin(T*9),T*5);h.pose((.3,.1),(.3,.1),head=(.08,0,-.10));h.face('neutral',0,h.idle(T),'open');h.look(.5,-.5);c(ease(k),T)
    return u
def tickle_():
    """his sister and a big feather, he does not move"""
    _nroom(1.);bed(-.25,.55,1.5);h=hero((-.25,.10,.30),.1);l=lily((.88,-.45,0),-1.15);fe=emp((0,-.05,-.66),l.arm[0],(.9,0,0));[sph((0,0,-.10-.10*i),(.075-.008*abs(i-2),.02,.11),mat('fthr',(.95,.90,.80) if 0 else (.98,.62,.10),.9),fe,seg=12) for i in range(6)];w=tw(19,9,'tickle_');B=Bub('NOPE',(.02,.0,2.52),.20,-1);c=S3(((.5,-3.5,1.4),(.15,0,1.15)),((.2,-2.9,1.45),(.15,0,1.25)),27,focus=at(h),f=3.4)
    def u(k,t,T): B(t,w-.05);s=sin(T*18);l.pose((1.75+.12*s,.1+.15*s),(.6,.2),head=(.10,.06*s,0),lean=(.14,0,0));l.face('joy',.4*abs(s),1,'open');l.look(-.4,-.3);h.pose((.9,-.35),(.9,-.35),head=(0,0,0));h.face('neutral',0,h.idle(T),'open');h.look(0,0);c(ease(k),T)
    return u
def duckme():
    _nroom(1.);h=hero((0,0,0));d=duckhat(h,3.1,.60);w=tw(19,13,'duckme');v=tw(19,18,'duckme');m=mirror((1.15,.9,1.5),.8) if 0 else None;c=S3(((-.3,-3.1,1.45),(0,0,1.55)),((0,-2.0,1.6),(0,0,1.78)),27,focus=at(h),f=2.2)
    def u(k,t,T): q=min(1,max(0,t/max(.2,w)));d.location.z=.60+1.1*(1-q*q);z=t>w;d.rotation_euler=(0,.25*math.exp(-(t-w)*4)*sin((t-w)*22) if z else 0,.0);h.pose((.3,2.5) if not z else (.2,.1),(.3,2.5) if not z else (.2,.1),head=(.0,0,0));h.face('neutral',0,h.idle(T),'open');h.look(0,.9 if not z else 0);c(ease(k),T)
    return u
def trysm():
    """he pulls the corners of his mouth up with two fingers"""
    _nroom(.75);h=hero((0,0,0));H_=[box((0,0,0),(.13,.13,.15),mat('fnh2',(.93,.64,.45),.6),h.f,.03) for _ in(0,1)];fg=[box((0,0,0),(.045,.05,.16),mat('fnh2'),h.f,.015,(0,d*.7,0)) for d in(-1,1)];c=S3(((.15,-2.1,1.55),(0,0,1.58)),((.02,-1.55,1.57),(0,0,1.60)),28,focus=at(h),f=1.9)
    def u(k,t,T):
        p_=.02*sin(T*3)
        for d,o,f_ in zip((-1,1),H_,fg): o.location=(d*(.29),-.10,-.20+p_);f_.location=(d*.185,-.09,-.145+p_)
        h.pose((.35,.1),(.35,.1),head=(0,.03*sin(T*2),0));h.face('happy',0,1,'open');h.look(.0,.1);[setattr(h.brow[j],'rotation_euler',(0,-.42*(-1,1)[j],0)) for j in(0,1)];c(ease(k),T)
    return u
def forgot_():
    _nroom(.6);h=hero((-.25,.0,0),.12);shoes_(.62,-.25,rz=-.2,k=1.);c=S3(((.5,-3.3,1.4),(.1,0,1.0)),((.25,-2.6,1.4),(.08,0,1.05)),27,focus=at(h),f=3.)
    def u(k,t,T): h.pose((.3,.1),(.3,.1),head=(.22,0,.25));h.face('sad',0,1,'open');h.look(.6,-.8);h.tear(T,.7);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 21 22 23 24 25: the last joke
def lasks():
    _nroom(.9);l=lily((.10,0,0),-.10);h=hero((-.80,.25,0),.75);c=S3(((.3,-2.7,1.3),(.05,0,1.28)),((.12,-2.0,1.35),(.08,0,1.36)),28,focus=at(l),f=2.2)
    def u(k,t,T): l.pose((.7,-.15),(.7,-.15),head=(-.03,.10,0));say(l,'L',T,'neutral','open');l.look(-.5,.4);h.pose(*CALM,head=(.05,0,0));h.face('neutral' if t<1. else 'shock',0,1,'open');h.look(.7,-.2);c(ease(k),T)
    return u
def askmom():
    _mroom();m=mama((.55,.15,0),-.35);h=hero((-.55,-.15,0),.85);l=lily((-1.15,.2,0),.7);c=S3(((-.5,-3.7,1.5),(0,0,1.4)),((-.1,-3.0,1.5),(.05,0,1.45)),27,focus=at(m),f=3.)
    def u(k,t,T): h.pose((.8,.3),(.8,.3),head=(-.06,0,0),lean=(.05,0,0));h.face('shock',0,1,'open');h.look(.7,.3);l.pose((.3,.1),(.3,.1));l.face('neutral',0,1,'open');l.look(.7,.3);q=ease(t*2);m.pose((.3+.3*q,.1),(.3+.3*q,.1),head=(-.04*q,0,0));m.face('shock' if q>.5 else 'neutral',0,1,'open');m.look(-.6,0);c(ease(k),T)
    return u
def hermem():
    """she holds his shoes very tight"""
    _mroom();m=mama((0,0,0));s=shoes_(0,-.34,rz=0,k=.72,z=.92);c=S3(((.25,-2.6,1.5),(0,0,1.4)),((.04,-1.8,1.55),(0,0,1.50)),28,focus=at(m),f=2.)
    def u(k,t,T): a=.01*sin(T*2);s.location.z=.92+a;m.pose((1.0,-.42),(1.0,-.42),head=(.18,0,.06));m.face('sad',0,m.idle(T),'open');m.look(.0,-.8);m.tear(T,.8);c(ease(k),T)
    return u
def _three(e=1.):
    _mroom();light((0,-1.9,1.0),(0,0,1.3),16*e,.4,(1,.62,.28));m=mama((0,.25,0));h=hero((-.85,-.05,0),.40);l=lily((.85,-.05,0),-.40);return m,h,l
def why_():
    m,h,l=_three();c=S3(((.5,-3.7,1.5),(0,0,1.4)),((.05,-2.8,1.5),(0,0,1.48)),27,focus=at(m),f=3.)
    def u(k,t,T): m.pose((.6,.1),(.9+.1*sin(T*5),.3),head=(.04,.05*sin(T*3),0));say(m,'M',T,'sad','open');m.look(.5*sin(T*2),0);[(p.pose(*CALM,head=(0,0,(.2,-.2)[i])),p.face('neutral',0,p.idle(T+i),'open'),p.look((.6,-.6)[i],.2)) for i,p in enumerate((h,l))];c(ease(k),T)
    return u
def bq_():
    m,h,l=_three(1.2);w=tw(24,3,'bq_');c=S3(((.1,-2.2,1.55),(0,0,1.58)),((0,-1.45,1.6),(0,.1,1.68)),28,focus=at(m),f=1.9)
    def u(k,t,T): m.pose((.4,.1),(.4,.1),head=(.03,0,0));say(m,'M',T,'neutral','open');m.look(0,0);c(ease(k),T)
    return u
def quiet_():
    """nobody moves, only the crow outside"""
    m,h,l=_three();c=S3(((0,-3.4,1.45),(0,0,1.4)),((0,-3.0,1.45),(0,0,1.42)),27,focus=at(m),f=3.4,sh=.002)
    def u(k,t,T): [(p.pose((.1,.06),(.1,.06),head=(0,0,0)),p.face('neutral',0,.1 if .35<t<.47 else 1,'open'),p.look(0,0)) for p in(m,h,l)];c(k*.5,T)
    return u
def worstj():
    _mroom();h=hero((-.45,0,0),.15);l=lily((.42,-.05,.10),-.15);w=tw(25,7,'worstj');c=S3(((-.15,-2.9,1.5),(0,0,1.5)),((0,-2.2,1.52),(0,0,1.52)),28,focus=at(h),f=2.4)
    def u(k,t,T): q=ease((t-.3)*3);h.pose((1.9*q+.2,-.95*q),(.3,.1),head=(.14*q,.05*sin(T*3)*q,0));h.face('sad',0,1,'shut' if q>.5 else 'open');l.pose((.9,-.35),(.9,-.35),head=(-.05,0,.10*sin(T*4)));l.face('angry',0,1,'open');l.look(0,.9*(t<1.2));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 26 27 28
def corner_():
    """very close: the corner of her mouth goes up"""
    _mroom();m=mama((0,0,0));light((-.5,-1.4,1.6),(0,0,1.6),14,.3,(1,.72,.38));w=tw(26,5,'corner_');c=S3(((.10,-1.55,1.62),(0,0,1.66)),((.02,-1.02,1.60),(0,0,1.64)),30,focus=at(m),f=1.8)
    def u(k,t,T): q=ease((t-w)/1.1);b=.02*sin(T*42)*q*(t>w+.5);m.pose((.3,.1),(.3,.1),head=(.03,b,b));m.face('neutral' if q<.25 else 'happy',0,1,'open',1+.05*q);[setattr(m.brow[j],'rotation_euler',(0,-.30*(-1,1)[j]*(q>.2),0)) for j in(0,1)];m.look(.3*(1-q),-.5*(1-q));m.tear(T,.6*q);c(ease(k),T)
    return u
def momlol():
    m,h,l=_three(1.3);c=shake(S3(((-.2,-2.9,1.45),(0,0,1.5)),((.08,-2.2,1.5),(0,0,1.55)),28,focus=at(m),f=2.4),.008)
    def u(k,t,T): lol(m,T);m.tear(T,1);q=ease((t-.8)*2);[(p.pose((.5,-.1),(.5,-.1),head=(0,0,(.3,-.3)[i])),p.face('shock' if q<.5 else 'happy',0,1,'open'),p.look((.7,-.7)[i],.2)) for i,p in enumerate((h,l))];c(ease(k),T)
    return u
def alllol():
    m,h,l=_three(1.3);a=tw(28,1,'alllol')-.1;b=tw(28,3,'alllol')-.1;c=shake(S3(((.3,-3.4,1.4),(.15,0,1.4)),((-.1,-2.9,1.45),(-.05,0,1.42)),27,focus=at(h),f=3.2),.008)
    def u(k,t,T):
        lol(m,T)
        for p,w,i in((l,a,1),(h,b,2)):
            if t>w: lol(p,T,i)
            else: p.pose((.5,-.1),(.5,-.1));p.face('happy',0,1,'open')
        c(ease(k),T)
    return u
def allpoof():
    """three times smoke, three pairs of shoes"""
    m,h,l=_three(1.3);w=tw(28,6,'allpoof');P_=[Poofer(l,(.80,.78,.74),w,.9),Poofer(h,(.62,.07,.05),w+.10,1.),Poofer(m,(.30,.18,.10),w+.20,1.)];c=shake(S3(((0,-3.3,1.45),(0,0,1.35)),((0,-3.7,1.4),(0,0,1.0)),27,focus=(0,0,1.2),f=3.4),.008)
    def u(k,t,T): [lol(p,T,i) for i,p in enumerate((m,l,h))];[P(t) for P in P_];c(ease(k),T)
    return u
# ------------------------------------------------------------------ 29 30: the other side
def there_():
    F=joyw(0,1.,1.3,34);d=socks(pa((0,2.3,0)));X=[socks(hero((-.98,-1.3,0),pi-.25),(.10,.50,.90)),socks(lily((.72,-1.7,0),pi+.2),(.95,.35,.62)),socks(mama((1.25,-1.0,0),pi+.25),(.15,.70,.35))];light((0,0,2.6),(0,2.3,1.3),60,.5,(1,.80,.45));w=tw(29,2,'there_');c=S3(((.35,-5.2,1.6),(0,1,1.4)),((.1,-4.0,1.65),(.0,2,1.45)),27,focus=at(d),f=3.)
    def u(k,t,T): F(T);d.pose((.4,1.0+.5*ease(t*1.5)),(.4,1.0+.5*ease(t*1.5)),head=(-.02,0,0));d.face('joy',0,1,'open');[p.pose((.3+.3*k,.15),(.3+.3*k,.15),head=(-.02,0,0)) for p in X];c(ease(k),T)
    return u
def socks_():
    """the camera goes down: his toes move"""
    daystreet();d=socks(pa((0,0,0)));sunlit(0,0,1.2);light((0,-1.6,.9),(0,0,.1),22,.4,(1,.84,.6));c=S3(((.2,-2.3,1.3),(0,0,1.15)),((.1,-1.6,.50),(0,-.1,.16)),28,focus=(0,-.15,.2),f=2.2)
    def u(k,t,T): d.pose((.2,.1),(.2,.1));d.face('joy',0,1,'happy');[setattr(L,'rotation_euler',(-.16*abs(sin(T*7+i*1.6)),0,0)) for i,L in enumerate(d.leg)];c(ease(k*1.6),T)
    return u
def dadsay():
    F=joyw(0,0,1.15,26);d=socks(pa((.05,0,0)));light((-.9,-2.,2.),(0,0,1.6),26,.4,(1,.78,.45));c=S3(((-.2,-2.6,1.55),(0,0,1.62)),((.02,-1.85,1.62),(.02,0,1.72)),28,focus=at(d),f=2.)
    def u(k,t,T): F(T);d.pose((.5,.5),(.5,.5),head=(0,.06*sin(T*3),0));say(d,'D',T,'joy','open');d.tear(T,1);c(ease(k),T)
    return u
def hugall():
    F=joyw(0,0,1.25,40);d=socks(pa((0,.10,0)));h=socks(hero((-.74,.02,0),pi/2+.15),(.10,.50,.90));l=socks(lily((.64,-.16,0),-pi/2-.1),(.95,.35,.62));m=socks(mama((.80,.62,0),-.95),(.15,.70,.35));g=socks(gregg((-1.15,1.2,0),.45));s=shoes_(0,-.95,rz=.1,k=1.);w=tw(30,8,'hugall');c=S3(((-.4,-3.4,1.5),(0,0,1.45)),((.15,-3.9,1.6),(0,0,1.18)),27,focus=at(d),f=3.4)
    def u(k,t,T):
        F(T);e=ease(t*3);d.pose((1.05*e,.20),(1.05*e,.20),head=(.10,0,0));say(d,'D',T,'joy','open' if k<.6 else 'happy');d.tear(T,1)
        for p,a in((h,1),(l,-1)): p.pose((1.3*e,-.25),(1.3*e,-.25),head=(-.06,0,0),lean=(.06,0,0))
        m.pose((1.25*e,-.1),(1.25*e,-.1),head=(.05,.16,0),lean=(.05,0,0));m.face('cry',0,1,'happy');m.tear(T,1);lol(g,T);s.location.z=.25*max(0,1-t*2.5) if t<.4 else 0;c(ease(k),T)
    return u
# ------------------------------------------------------------------ 31 32
def send_():
    """a phone, and the joke flies to everybody"""
    nite(0,0,.9) if 0 else daystreet();e=phone_(None,(0,-.2,1.5),(0,0,0),2.3);[(box((x,-.040,z),(w_,.008,.075),flat('msg%d'%(x>0),((.94,.94,.96),(.15,.75,.30))[x>0],1.),e,.012),word(t_,(x,-.048,z-.010),.0245,flat('bubd',(.02,.02,.03),1.),e,ext=.001)) for x,z,w_,t_ in((.0,.14,.235,'WHY DO DUCKS'),(.0,.055,.235,'HAVE FEATHERS?'),(.01,-.05,.235,'BUTT QUACKS!'))];litup(0,-.2,.5);O=[box((0,0,0),(.20,.02,.13),flat('env',(.97,.97,.95),1.),None,.01) for _ in range(12)];w=tw(31,1,'send_');c=S3(((.2,-2.0,1.5),(0,-.2,1.5)),((.05,-3.0,1.6),(0,0,1.7)),27,focus=(0,-.3,1.5),f=3.4)
    def u(k,t,T):
        e.rotation_euler=(0,.03*sin(T*6),.05*sin(T*3))
        for i,o in enumerate(O): q=((t-w)*.9-i*.07);o.hide_render=not 0<q<1.2;a=i*2.4;o.location=(1.9*q*cos(a),-.25+3*q,1.6+.5*sin(a)*q+1.5*q);o.rotation_euler=(.3*sin(T*8+i),.5*sin(T*6+i),.4*cos(a))
        c(ease(k),T)
    return u
def poofall():
    """the whole street laughs, and one after the other is gone"""
    daystreet();W=[tw(31,i,'poofall') for i in(8,10,12)];P_=[];SC=((.07,.05,.04),(.60,.10,.06),(.15,.25,.50))
    for i,(x,y) in enumerate(((-.95,0),(.15,.6),(1.05,.1),(-.55,1.9),(.9,2.3),(-1.5,1.2))): p=one_((1,5,3,6,7,4)[i],(x,y,0),-x*.2);P_.append((p,Poofer(p,SC[i%3],W[i%3]+.06*i,.9)))
    litup(0,0,1.3);c=shake(S3(((.6,-4.6,1.6),(0,.4,1.3)),((-.2,-3.9,1.5),(0,.4,1.15)),26,focus=(0,.3,1.3),f=4.),.01)
    def u(k,t,T): [(lol(p,T,i),q(t)) for i,(p,q) in enumerate(P_)];c(ease(k),T)
    return u
def shoesall():
    """an empty town, a street full of shoes"""
    daystreet();r=random.Random(8);C=((.07,.05,.04),(.62,.07,.05),(.80,.78,.74),(.34,.15,.06),(.10,.35,.60),(.85,.55,.08),(.15,.45,.20),(.75,.25,.45))
    for i in range(54): y=-1.9+.62*(i//3)+r.uniform(-.15,.15);x=((i%3)-1)*1.15+r.uniform(-.35,.35);shoes_(x,y,C[r.randrange(8)],r.uniform(-.8,.8),r.uniform(.7,1.05))
    litup(0,-1,1.);c=S3(((.1,-4.0,.55),(0,2,.5)),((.3,-5.4,2.6),(0,5,.4)),25,focus=(0,0,.3),f=5.)
    def u(k,t,T): c(ease(k),T)
    return u
def mayor_():
    daystreet();m=mayor((0,0,0));r=random.Random(5);C=((.62,.07,.05),(.80,.78,.74),(.10,.35,.60),(.85,.55,.08),(.34,.15,.06));[shoes_(r.uniform(-2.3,2.3),y,C[i%5],r.uniform(-.8,.8),r.uniform(.7,1.)) for i,y in enumerate((1.,1.5,2.1,2.8,.7,3.5,4.2,-.5,-.35,5.,5.8,6.5)) ];litup(0,0,1.2);c=S3(((.3,-5.4,1.9),(0,.5,1.2)),((.1,-3.9,1.5),(0,0,1.45)),26,focus=at(m),f=3.4)
    def u(k,t,T): m.pose((.3,.15),(.3,.15),head=(0,0,.7*sin(T*1.8)));m.face('neutral',0,1,'open');m.look(.8*sin(T*1.8),0);c(ease(k),T)
    return u
def mayor2():
    """he reads it again. and again"""
    daystreet();m=mayor((0,0,0));shoes_(-1.1,.6,(.62,.07,.05),.3);shoes_(1.1,.9,(.10,.35,.60),-.4);litup(0,0,1.2);f=phone_(None,(.22,-.60,1.06),(-.5,0,0),.62);B=Bub(['BUTT','QUACKS?'],(.78,.2,2.62),.17,-1);w=tw(32,7,'mayor2');c=S3(((-.2,-3.2,1.5),(.10,0,1.65)),((.05,-2.5,1.6),(.14,0,1.80)),27,focus=at(m),f=2.4)
    def u(k,t,T): B(t,w-.1);z=t>w+.9;m.pose((1.9,-.85) if 0 else (.6,.2),(1.15,-.15),head=(.14-.14*z,.16*(not z)*sin(T*2),0));m.face('neutral',0,m.idle(T),'open');m.look(.3*(not z),-.6*(not z));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 33
def yw_():
    """two friends on a bench laugh until they cry"""
    daystreet();bench(0,.45);h=hero((-.45,.44,0),.20);g=gregg((.45,.44,0),-.20);light((-1.5,-2.2,2.4),(0,.2,1.2),80,.5,(1,.80,.50));c=S3(((-.6,-3.6,1.3),(0,.3,1.2)),((.1,-2.9,1.35),(0,.3,1.28)),27,focus=at(h),f=3.)
    def u(k,t,T):
        for i,p in enumerate((h,g)): b=abs(sin(T*9+i*1.3));p.sit((.9,-.35),(.9 if i==0 else 1.1+.3*b,-.35 if i==0 else -.1),(-.10+.14*b,.06*sin(T*4+i),0));p.face('joy',.35+.5*b,1,'happy');p.tear(T+i,.8)
        c(ease(k),T)
    return u
def sadgo():
    """a rain cloud over her head, he makes a silly face, the cloud is gone"""
    daystreet();l=lily((.32,0,0),-.25);h=hero((-.62,-.05,0),.65);litup(0,0,1.2);q_=Cl(l,k=.85,dz=2.42);w=tw(33,10,'sadgo');c=S3(((.1,-3.9,1.5),(0,0,1.5)),((.05,-3.2,1.5),(0,0,1.5)),27,focus=at(l),f=3.)
    def u(k,t,T):
        z=ease((t-w+.15)*3);q_(T,1-z);b=sin(T*13);h.pose((.6,2.0+.2*b),(.6,2.0-.2*b),head=(0,.18*b,0));h.face('joy',.5,1,'open',1.15);h.look(.6*b,0)
        if z>.5: lol(l,T)
        else: l.pose(*CALM,head=(.14,0,0));l.face('sad',0,1,'open');l.look(-.6,0);l.tear(T,1)
        c(ease(k),T)
    return u
def whom_():
    """everybody together, the mayor too: now he gets it"""
    F=joyw(0,0,1.3,40);C=((.85,.10,.08),(.10,.50,.90),(.15,.70,.35),(1,.66,.05),(.95,.35,.62));X=[hero((-.50,-.30,0),.05),gregg((.95,-.05,0),-.12),lily((.24,-.42,0)),mama((.62,.75,.12),-.1),pa((-1.15,.35,0),.2),mayor((-.18,1.0,.34))];[socks(p,C[i%5]) for i,p in enumerate(X)];d=duckhat(X[0],2.3,.60);w=tw(33,14,'whom_');c=S3(((.3,-3.9,1.5),(0,0,1.45)),((0,-3.7,1.6),(0,0,1.50)),26,focus=at(X[0]),f=4.)
    def u(k,t,T):
        F(T);[lol(p,T,i) for i,p in enumerate(X)];h=X[0]
        if t>w-.1: h.pose((1.3,.45),(.3,.1),head=(0,0,0));h.face('joy',.25*abs(sin(T*8)),1,'open')
        c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
