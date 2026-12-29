"""shots of "future" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
KEEP=('post','teachget','gregget','m_pol67','nothing','rule','broken','letter','hug1','words2')
SH=[(0,0,'open_'),(1,0,'post'),(2,0,'bobget'),(2,4,'socks'),(3,0,'teachget'),(4,0,'fishate'),(5,0,'m_pol67'),(6,0,'gregget'),(7,0,'oops'),(8,0,'myturn'),(9,0,'space'),(9,5,'rich'),(9,9,'dog'),(10,0,'four'),(11,0,'words1'),(11,2,'words2'),(12,0,'puzzled'),(12,6,'soup'),(13,0,'run1'),(14,0,'run2'),(15,0,'rainrun'),(15,3,'schoolrun'),(15,6,'hillrun'),(16,0,'hug1'),(17,0,'askwrong'),(18,0,'missed'),(19,0,'stories'),(20,0,'nothing'),(21,0,'broken'),(22,0,'old1'),(23,0,'letter'),(23,6,'rule'),(24,0,'lotto'),(24,5,'warngreg'),(25,0,'chair_'),(26,0,'onething'),(26,6,'evening'),(27,0,'write'),(28,0,'ifyou'),(29,0,'rightnow')]
CAPY=dict(bobget=1700,teachget=1700,gregget=1760,words1=1200,words2=1200,broken=1700,rule=1010)
def env(p=None,loc=(0,0,0),rot=(0,0,0),s=1.,txt=None):
    """envelope with a glowing blue edge and a clock seal"""
    e=emp(loc,p,rot);e.scale=(s,)*3;w=mat('envw',(.80,.68,.46),.9);b=mat('envb',(.20,.60,1),.4,emit=1.4);box((0,0,0),(.56,.05,.38),w,e,.02);box((0,.012,0),(.60,.035,.42),b,e,.02);[box((.135*d,-.028,.06),(.33,.012,.02),mat('envl',(.42,.32,.18),.9),e,0,(0,.62*d,0)) for d in(-1,1)];cyl((0,-.035,-.03),.065,.02,mat('seal',(.85,.08,.06),.5),e,(pi/2,0,0),v=18);return e
def paper(p,lines,loc=(0,0,0),rot=(0,0,0),s=1.,c=(.10,.09,.12)):
    e=emp(loc,p,rot);e.scale=(s,)*3;box((0,0,0),(.92,.025,.70),mat('envw',(.80,.68,.46),.9),e,.01);n=len(lines)
    for i,t in enumerate(lines): setattr(word(t,(0,-.02,(n-1)*.10-.20*i),min(.17,1.45/max(6,len(t))),mat('pt%.2f'%c[0],c,.8),e,ext=.003).data,'offset',.006)
    return e
def hold(p,d=0): p.pose((1.15,-.28),(1.15,-.28),head=(.12,.03*d,0))
def pap(p,lines,**k): return paper(p.t,lines,(0,-.62,.22),(-.12,0,0),**k)
def oldcap(loc=(0,0,0),rz=0,**k): return captain(loc,rz,**dict(dict(hair=(.80,.80,.82),beard=(.86,.86,.88),glasses=True,tall=.12),**k))
def kitchen(win='day',key=1.,ch=True,x=.55):
    room((.96,.80,.52),(.50,.27,.12),low=(.36,.56,.42),win=win,key=key);frame(-1.3,2.05,.6,.6);fishtoy(emp((-1.3,1.88,2.05)),(0,0,0),.9);table(0,.30,1.5,.75,.56);
    if ch: return chair(x,.95,0,(.10,.38,.20))
def gpsit(x=.5,**k): g=grandpa((x,.92,.18),**k);return g
def open_():
    square();h=captain();X=crowd_();E=[env(None,(0,0,0),s=.9) for _ in range(9)];c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.25,-4.6,1.35),(0,0,1.25)),34)
    def u(k,t,T):
        a=back(t/.35);cheer(X,T,'joy',.7)
        for i,e in enumerate(E): q=(T*.33+i*.31)%1;e.location=((-1.7+.43*i)+.25*sin(T*2+i*2),.9+.35*(i%3),3.3-2.6*q);e.rotation_euler=(.4*sin(T*2.2+i),.5*sin(T*1.7+i*2),.5*sin(T+i))
        h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def post():
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='day');table(0,-.35,1.3,.7,.60);cyl((0,-.35,.72),.28,.20,mat('cake',(.98,.80,.82),.7),bev=.03);cyl((0,-.35,.83),.285,.05,mat('ice',(.75,.20,.25),.5),bev=.02);word('10',(0,-.645,.72),.17,mat('ktred',(.80,.05,.10),.6));p=folk(4,(0,.35,.12),hat='party');e=env(None,(0,-.3,2.4),s=1.3);f=confetti(50);D=Dust((0,-.3,1.),40,(.4,.2,1.),(.3,.7,1),6);c=S_(((.2,-3.9,1.4),(0,0,1.28)),((0,-3.4,1.4),(0,0,1.28)),38)
    def u(k,t,T): f(T);D(T,1);q=back(k*1.5);e.location=(0,-.45,3.1-1.55*q);e.rotation_euler=(0,.15*sin(T*4),6.28*(1-q));p.pose((.4,2.1),(.4,2.1),z=.05*bounce(T,2.4),head=(-.12,0,0));p.face('joy',.4,eyes='open');p.look(0,1.2);c(k,T)
    return u
def got(p,lines,ox=0,mood='neutral',m2='shock',cam=None):
    square(ox=ox);q=p();e=pap(q,lines);c=S_(*(cam or (((.2,-3.8,1.25),(0,0,1.15)),((0,-3.1,1.25),(0,0,1.15)),38)))
    def u(k,t,T): hold(q,sin(T*3));q.face(mood if k<.5 else m2,0,q.idle(T));q.look(0,-1);c(k,T)
    return u
def bobget(): return got(lambda:folk(0),['BUY MORE','SOCKS'],.6)
def socks():
    square(ox=.6);b=folk(0,(0,.0,0));O=[]
    r=random.Random(4);C_=[(.95,.25,.15),(.15,.50,.90),(1,.72,.08),(.25,.70,.35),(.90,.40,.65)]
    for i in range(26): e=emp((r.uniform(-1.1,1.1),r.uniform(-.7,.5),.12+.05*(i%4)),None,(r.uniform(-.4,.4),r.uniform(-.5,.5),r.uniform(0,6)));m=mat('sock%d'%(i%5),C_[i%5],.9);box((0,0,.10),(.14,.14,.30),m,e,.05);box((0,-.09,-.04),(.14,.30,.13),m,e,.05);box((0,0,.22),(.15,.15,.05),mat('ktw',WHITE,.6),e,.02);O.append((e,Vector(e.location)))
    for d,a in((-1,b.arm[0]),(1,b.arm[1])): box((0,0,-.45),(.23,.26,.26),mat('sock%d'%(d+1),C_[d+1],.9),a,.06)
    c=S_(((.2,-4.0,1.2),(0,0,1.1)),((0,-3.4,1.2),(0,0,1.1)),38)
    def u(k,t,T): b.pose((.4,1.9+.2*sin(T*8)),(.4,1.9-.2*sin(T*8)),z=.05*bounce(T,2.4));b.face('joy',.4*bounce(T,2.4),eyes='open');[setattr(e,'location',l+Vector((0,0,max(0,1.8-(t*5.-i*.07)*1.)*(i%2)))) for i,(e,l) in enumerate(O)];c(k,T)
    return u
def teachget(): return got(lambda:folk(1,glasses=True),["DON'T EAT",'THE FISH'],-.6,'neutral','neutral')
def fishate():
    room((.60,.80,.66),(.52,.32,.16),wx=5);table(0,-.35,1.4,.7,.60);cyl((0,-.4,.65),.32,.03,mat('ktw',WHITE,.5));p=folk(1,(0,.35,.0),glasses=True,skin=(.55,.72,.40));bn=mat('bone',(.93,.92,.86),.7);box((0,-.42,.70),(.44,.02,.02),bn,None,0);[box((-.12+.07*i,-.42,.70),(.015,.02,.13),bn,None,0,(0,.2,0)) for i in range(5)];sph((-.25,-.42,.70),(.07,.04,.06),bn);[box((.24,-.42,.70+.04*d),(.09,.02,.04),bn,None,0,(0,-.6*d,0)) for d in(-1,1)];B=[sph((0,0,0),.05,mat('bub',(.55,.85,.30),.3,emit=.3),None,seg=12) for _ in range(7)];c=S_(((.2,-3.2,1.4),(0,0,1.15)),((0,-2.7,1.35),(0,0,1.18)),38)
    def u(k,t,T): j=.03*sin(T*35);p.pose((1.0,-.35),(1.0,-.35),head=(.08+.10*max(0,sin(T*8)),.12*sin(T*3)+j,0));p.face('sad',.5*max(0,sin(T*8)),eyes='open');[setattr(o,'location',(.42*sin(i*2.2),-.1,1.55+.7*((T*.7+i/7)%1))) for i,o in enumerate(B)];c(k,T)
    return u
def gregget(): return got(greg,["DON'T OPEN",'THIS MESSAGE'],-.6,'neutral','neutral')
def oops():
    square(ox=-.6);g=greg();e=pap(g,["DON'T OPEN",'THIS MESSAGE']);D=Dust((0,-.3,.8),70,(.7,.4,.9),(.25,.22,.22),9);so=[sph((x,-.275,z),(s,.012,s),mat('soot',(.05,.045,.05),.95),g.h,seg=14) for x,z,s in((-.2,.42,.07),(.18,.12,.08),(.05,.45,.05),(-.22,.10,.05))];L=light((0,-1.2,1.2),(0,0,1),0,.5,(1,.6,.2));c=S_(((0,-3.2,1.2),(0,0,1.15)),((0,-2.7,1.2),(0,0,1.18)),38)
    def u(k,t,T): L.data.energy=500*math.exp(-((t-.08)/.08)**2);D(T*1.6,2.2*(1-.5*k));e.scale=(.001,)*3 if t>.1 else (1,)*3;g.pose((.4,.6),(.4,.6),head=(0,.05,0));say(g,'R',T,'shock' if k<.5 else 'neutral');c(k,T)
    return u
def myturn():
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='day');h=captain();e=env(None,(0,-.5,2.),s=1.2);D=Dust((0,-.5,.9),50,(.4,.2,1.),(.3,.7,1),6);L=light((0,-1.0,1.7),(0,0,1.2),9,.5,(.45,.75,1));c=S_(((0,-3.4,1.25),(0,0,1.25)),((0,-2.7,1.25),(0,0,1.22)),38)
    def u(k,t,T): D(T,1.);q=ease(k*1.3);e.location=(0,-.62,2.45-1.80*q);e.rotation_euler=(0,.12*sin(T*4),0);h.pose((1.2,-.1),(1.2,-.1),head=(-.15+.2*q,0,0));say(h,'K',T,'joy',eyes='open');h.look(0,1.2-2*q);c(k,T)
    return u
def space():
    tone((.01,.01,.05),1.,(.06,.03,.16));sun((.9,.2,-.7),3.5,(1,.95,.88));light((0,-4,1.5),(0,0,1),60,2.5,(.8,.85,1));m=mat('moonm',(.62,.62,.68),.95);sph((0,3,-9.0),9.4,m,None,seg=60);[tor((x,y,z),r_,r_*.28,mat('crat',(.48,.48,.55),.95)) for x,y,z,r_ in((-1.1,.6,.05,.28),(1.2,1.4,.24,.36),(-.5,2.6,.40,.4))];r=random.Random(3);sm=mat('star',(1,.95,.8),.5,emit=4);[box((r.uniform(-12,12),26,r.uniform(1,18)),(.09,)*3,sm,None,0) for _ in range(90)];sph((-3.0,16,7.5),1.7,mat('erth',(.10,.38,.85),.6,emit=.25));[sph((-3.0+x,14.6,7.5+z),(a,.4,b),mat('erl',(.20,.62,.25),.8,emit=.2)) for x,z,a,b in((-.4,.4,.7,.4),(.5,-.5,.5,.35))];h=captain((0,-.2,.2));g=sph((0,.0,.36),(.60,.56,.60),mat('dome',(.75,.90,1),.05,alpha=.14),h.h,seg=40);tk_=[cyl((.15*d,.28,.28),.11,.5,mat('ktw',WHITE,.6),h.t) for d in(-1,1)];cyl((.75,.1,.85),.02,1.5,mat('steel',(.6,.62,.66),.2,1));box((1.02,.1,1.42),(.52,.02,.34),mat('flg',(.07,.24,.62),.7),None,.01);fishtoy(None,(1.02,.06,1.42),.7);c=S_(((-.3,-4.4,1.2),(.1,0,1.25)),((.2,-3.8,1.2),(.1,0,1.25)),37)
    def u(k,t,T): h.pose((.3,1.9+.2*sin(T*3)),(.3,1.9-.2*sin(T*3)),z=.35*abs(sin(T*2.2)));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def rich():
    room((.55,.20,.45),(.30,.12,.22),win=None,key=1.1);r=random.Random(5);go=mat('gold',(1,.72,.25),.25,1);[cyl((r.uniform(-1.2,1.2),r.uniform(-.6,.9),.05+.05*r.random()+.35*max(0,1-abs(r.uniform(-1.2,1.2)))),.13,.04,go,None,(r.uniform(-.6,.6),r.uniform(-.6,.6),0),v=18) for _ in range(120)];h=captain((0,.0,.32));[box((.135*d,-.285,.285),(.23,.03,.15),mat('shd',(.02,.02,.025),.12),h.h,.03) for d in(-1,1)];box((0,-.285,.33),(.5,.02,.03),mat('shd'),h.h,0);ch=tor((0,-.10,.42),.20,.028,go,h.t,(1.2,0,0));CO=[cyl((0,0,0),.10,.03,go,None,v=16) for _ in range(20)];c=S_(((.2,-3.8,1.2),(0,0,1.2)),((0,-3.2,1.2),(0,0,1.2)),38)
    def u(k,t,T): h.pose((1.2,-.45),(1.2,-.45),head=(-.10,.06*sin(T*5),0));say(h,'K',T,'happy');[(setattr(o,'location',(-1.2+.13*i,-.2+.4*sin(i),3.-2.9*((T*.9+i*.37)%1))),setattr(o,'rotation_euler',(T*6+i,T*4,0))) for i,o in enumerate(CO)];c(k,T)
    return u
def dogm(loc,rz=0):
    e=emp(loc,None,(0,0,rz));b=mat('dog',(.72,.42,.18),.8);w=mat('ktw',WHITE,.6);box((0,.15,.34),(.34,.62,.30),b,e,.07);[box((.11*x,.15+.22*y,.11),(.11,.12,.24),b,e,.03) for x in(-1,1) for y in(-1,1)];h=emp((0,-.22,.56),e);box((0,0,.06),(.42,.36,.36),b,h,.08);box((0,-.20,-.02),(.22,.16,.16),w,h,.05);sph((0,-.29,.03),(.05,.04,.035),mat('ktx',INK),h);[sph((.11*d,-.185,.12),(.032,.015,.045),mat('ktx'),h) for d in(-1,1)];[box((.23*d,.02,.06),(.07,.16,.28),mat('dog2',(.42,.22,.09),.8),h,.03) for d in(-1,1)];box((.02,-.27,-.12),(.09,.03,.11),mat('tng',(.95,.35,.40),.5),h,.02);tl=emp((0,.45,.46),e);box((0,.04,.12),(.08,.08,.28),b,tl,.03);return e,h,tl
def dog():
    square(ox=1.4);h=captain((-.30,.1,0),.1);e,hd,tl=dogm((.50,-.25,0),-.15);D=[fishtoy(None,(0,0,0),.001)];c=S_(((.2,-3.8,1.1),(.05,0,.98)),((0,-3.2,1.1),(.05,0,.98)),38)
    def u(k,t,T): j=bounce(T,3);e.location.z=.14*j;tl.rotation_euler=(0,.8*sin(T*22),0);hd.rotation_euler=(-.15*j,.12*sin(T*6),0);h.pose((.4,2.1),(.4,2.1),z=.10*bounce(T+.2,2.6));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def homer(): room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='day')
def four():
    homer();h=captain();e=pap(h,['','']);c=S_(((0,-3.2,1.25),(0,0,1.12)),((0,-2.3,1.25),(0,0,1.16)),38);bl=box((0,-.03,0),(.70,.01,.5),mat('envw'),e,0)
    def u(k,t,T): hold(h,sin(T*2));say(h,'K',T,'happy' if k<.4 else 'neutral');h.look(.4*sin(T*5),-1.2);c(k,T)
    return u
def words_(l,l2,z=1.):
    homer();h=captain();e=pap(h,l);c=S_(((0,-2.9*z,1.4),(0,-.3,1.0)),((0,-2.5*z,1.4),(0,-.3,.98)),40)
    def u(k,t,T): hold(h);e.rotation_euler=(-.35,0,.02*sin(T*3));say(h,'K',T,'neutral');h.look(0,-1.3);c(k,T)
    return u
def words1(): return words_(['HUG GRANDPA.'],0)
def words2(): return words_(['HUG GRANDPA.','RIGHT NOW.'],0,.92)
def puzzled():
    homer();h=captain((0,0,0));q=word('?',(.55,0,1.95),.5,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.03);e=paper(h.arm[1],['HUG GRANDPA.','RIGHT NOW.'],(0,-.1,-.6),(1.2,0,0),.6);c=S_(((.1,-3.3,1.25),(.05,0,1.22)),((0,-2.8,1.25),(.03,0,1.22)),38)
    def u(k,t,T): h.pose((2.2,-.15),(.2,.3),head=(0,.16*sin(T*2),.2*sin(T*1.4)));say(h,'K',T,'neutral');h.look(.8*sin(T*2),.8);q.rotation_euler=(pi/2,.2*sin(T*4),0);c(k,T)
    return u
def soup():
    kitchen(ch=False);g=grandpa((0,.95,0));pt=cyl((0,.25,.76),.34,.34,mat('pot',(.80,.14,.08),.35),None);cyl((0,.25,.925),.31,.02,mat('soupm',(.95,.45,.08),.3));lad=emp((0,.25,.95));cyl((0,0,.22),.022,.6,mat('stick',(.45,.22,.08),.8),lad);hz=mat('note',(.10,.09,.12),.6);N=[word('♪' if 0 else 'la',(0,0,0),.2,mat('mmt2',WHITE,.5,emit=.4)) for _ in range(4)];S1=[sph((0,0,0),.10,mat('steam',(.95,.95,.97),1.,alpha=.35),None,seg=14) for _ in range(8)];c=S_(((.2,-3.6,1.5),(0,0,1.25)),((0,-3.2,1.45),(0,0,1.28)),38)
    def u(k,t,T): a=T*5;lad.location=(.12*cos(a),.25+.08*sin(a),.93);lad.rotation_euler=(.15*sin(a),.2*cos(a),0);g.pose((.5,.3),(1.35+.1*sin(a),-.25),head=(.05,.12*sin(T*4),0));g.face('joy',.4*bounce(T,2));[(setattr(o,'location',(.2*sin(i*2+T),.2,1.0+1.1*((T*.5+i/8)%1))),setattr(o,'scale',(.10*(.5+1.0*((T*.5+i/8)%1)),)*3)) for i,o in enumerate(S1)];[(setattr(o,'location',(.6+.15*sin(T*2+i*2),.3,1.5+.9*((T*.6+i/4)%1))),setattr(o,'rotation_euler',(pi/2,.3*sin(T*3+i),0))) for i,o in enumerate(N)];c(k,T)
    return u
class Run:
    """the boy runs towards the camera while the town rolls by"""
    def __init__(s,mood='day',extra=None,z=1.):
        import gta_shots as G;s.s=G.Street(mood);s.h=captain((0,-.1,0));s.D=Dust((0,.4,0),30,(.4,.4,.2),(.85,.8,.75),4);s.e=paper(s.h.arm[1],['HUG GRANDPA.','RIGHT NOW.'],(0,-.1,-.6),(1.2,0,0),.5)
    def __call__(s,T,v=6.5):
        s.s(T*v);h=s.h;q=sin(T*2*pi*2.3);h.pose((1.3*q,.15),(-1.3*q,.15),-1.0*q,1.0*q,head=(-.05,.05*q,0),lean=(.28,.05*q,0),z=.10*abs(cos(T*2*pi*2.3)));s.D(T*1.6,1.3)
def runner(mood='day',cam=None,rn=0,face='neutral',txt=False,mk=None,note=True):
    r_=Run(mood);mood=='dusk' and light((0,-3.4,2.2),(0,0,1.),42,.8,(1,.84,.66));note or [setattr(o,'hide_render',True) for o in r_.e.children_recursive];ra=rain(110) if mood=='rain' else None;x=mk() if mk else None;W=[word('HUSS!',(x_,.2,z),.25,mat('hs%d'%i,(1,.80,.15),.5,emit=.9)) for i,(x_,z) in enumerate(((-.46,1.98),(.05,2.25),(.48,1.95)))] if txt else [];c=S_(*(cam or (((.3,-4.0,1.1),(0,0,1.0)),((-.1,-3.4,1.1),(0,0,1.05)),36)))
    def u(k,t,T):
        r_(T);say(r_.h,'K',T,face)
        if ra: ra(T)
        if x: x(k,t,T)
        for i,o in enumerate(W): q=back((k-.02-.33*i)*7);o.scale=(max(.001,q),)*3;o.rotation_euler=(pi/2,.12*sin(T*8+i),0)
        c(k,T)
    return u
def run1(): return runner(cam=(((.9,-3.4,.5),(0,0,.95)),((.6,-3.2,.7),(0,0,1.0)),34))
def run2(): return runner(cam=(((0,-3.8,1.2),(0,0,1.25)),((0,-3.2,1.2),(0,0,1.25)),37),txt=True,face='angry')
def rainrun(): return runner('rain',cam=(((-.8,-3.6,.9),(0,0,1.05)),((-.4,-3.4,1.0),(0,0,1.05)),35),face='angry')
def schoolrun():
    def mk():
        from house_shots import H,CO,RO
        b=H((-2.1,3.0,0),.5,CO[0],RO[1],1.,'SCHOOL')
        def u(k,t,T): b.r.location.y=.8+5.*k;b.face('shock',0,1,x=.8)
        return u
    return runner(mk=mk,cam=(((.4,-4.4,1.2),(-.2,0,1.2)),((.2,-4.2,1.2),(-.2,0,1.2)),36),face='angry')
def hillrun():
    tone((.28,.12,.38),.8,(1,.42,.18));sun((1.15,.2,.7),3.,(1,.58,.30));light((0,-4,2.),(0,0,1.),60,2,(1,.85,.7));m=mat('hilg',(.25,.36,.12),.95);sph((3.5,6,-6.6),(12,9,9),m,None,seg=60);house(1.9,7.2,PAL[1],2.,1.9,seed=1,lit=True);[setattr(o,'location',o.location+Vector((0,0,1.75))) for o in lib.S.objects if o.type=='MESH' and 5.6<o.location.y<9 and o.name[0]!='S' and abs(o.location.x-1.9)<1.6 and o.location.z<4 and o.location.z>-1];h=captain((-.3,1.0,1.7),pi-.45);c=S_(((-.3,-3.8,2.9),(.35,1.5,2.75)),((-.1,-3.2,3.0),(.35,1.5,2.85)),36)
    def u(k,t,T): q=sin(T*2*pi*2.3);x=-.5+1.0*k;y=.6+1.8*k;z=-6.6+9*math.sqrt(max(0,1-((x-3.5)/12)**2-((y-6)/9)**2));h.r.location=(x,y,z);h.pose((1.3*q,.15),(-1.3*q,.15),-1.*q,1.*q,lean=(.3,0,0),z=.08*abs(cos(T*14)));c(k,T)
    return u
def hugpair(g,h,T,x=1.,dx=.30): h.pose((1.55,-.35*x),(1.55,-.25*x),head=(0,.16*x+.02*sin(T*4),-.1));g.pose((1.35,-.45*x),(1.25,-.55*x),head=(.16,-.14*x,.1),lean=(.08*x,0,0))
def hug1():
    kitchen(ch=False);g=grandpa((.24,-.55,0),-.5);h=captain((-.30,-.67,0),.75);w=[sph((0,0,0),(.02,.02,.04),mat('drp',(.45,.75,1),.2),None,seg=8) for _ in range(10)];c=S_(((.1,-4.2,1.3),(0,-.4,1.12)),((0,-3.4,1.3),(0,-.4,1.16)),38)
    def u(k,t,T): x=ease(t/.4);h.r.location.x=-1.2+.94*x;hugpair(g,h,T,x);say(h,'K',T,'cry' if k<.6 else 'happy',eyes='shut' if k>.45 else 'open');g.face('shock' if k<.45 else 'happy',0,g.idle(T));[setattr(o,'location',(h.r.location.x+.35*sin(i*2.3),-.95,1.3-1.3*((T*.9+i/10)%1))) for i,o in enumerate(w)];c(k,T)
    return u
def askwrong():
    kitchen(ch=False);g=grandpa((.36,-.40,0),-.35);h=captain((-.46,-.55,0),.60);c=S_(((-.1,-3.7,1.35),(-.03,-.4,1.18)),((-.05,-3.2,1.35),(-.03,-.4,1.22)),39)
    def u(k,t,T): g.pose((1.2,-.2),(1.2,-.35),head=(.18,.06*sin(T*3),.05));say(g,'G',T,'shock' if k<.4 else 'sad');g.look(-.8,-.6);h.pose((1.2,-.2),(1.2,-.2),head=(-.12,.05,0));h.face('cry',0,h.idle(T));h.look(.8,.8);h.tear(T,.8);c(k,T)
    return u
def missed():
    kitchen(ch=False);g=grandpa((.40,-.45,0),-.45);h=captain((-.25,-.55,0),.35);c=S_(((-.1,-3.0,1.3),(-.05,-.4,1.15)),((-.2,-2.3,1.25),(-.15,-.4,1.18)),39)
    def u(k,t,T): hugpair(g,h,T,.6);h.pose((.9,-.3),(.75,-.2));h.h.rotation_euler=(-.05,.10,-.05);say(h,'K',T,'happy' if k>.35 else 'cry');h.tear(T,.7);g.face('happy',0,g.idle(T));c(k,T)
    return u
def stories():
    p=living('night',.75);h=captain((-.62,-.15,.02),.45);h2=box((-.62,-.15,.02),(.6,.6,.10),mat('cush',(.85,.25,.12),.95),None,.05);light((-.2,-1.0,.9),(0,0,.9),20,.4,(1,.65,.3));f=fishtoy(None,(0,0,0),1.1,(1,.70,.08));D=Dust((-.1,-.3,1.4),40,(.9,.3,.8),(1,.80,.35),8);m=mug(h.arm[1],(0,-.17,-.45));c=S_(((.3,-4.0,1.5),(-.10,0,1.12)),((-.1,-3.4,1.4),(-.08,0,1.12)),39)
    def u(k,t,T): D(T,1);p.sit((1.0+.5*sin(T*2.5),.5),(1.3+.5*sin(T*2.1),.4),head=(.05,.08*sin(T*2),.25));p.face('joy',.45*bounce(T,2.2),eyes='open');p.look(-.6);h.sit((.8,-.1),(1.1,-.1),head=(-.10,.05,.10));say(h,'K',T,'joy',eyes='open');h.look(.7,.8);f.location=(-.1+.6*sin(T*1.5),-.2,2.2+.12*sin(T*3));f.rotation_euler=(0,.2*sin(T*4),0);c(k,T)
    return u
def nothing():
    room((.62,.72,.80),(.46,.26,.14),win=None,key=1.);cal=emp((0,1.85,2.62));box((0,.05,0),(1.5,.06,1.5),mat('ktw',WHITE,.6),cal,.03);box((0,.02,.60),(1.5,.06,.32),mat('cred',(.85,.10,.08),.6),cal,.03);N=[[word(x,(0,-.02,-.10),z_,mat('ktx',INK),cal),word(y,(0,-.03,.60),.22,mat('bnt',WHITE,.7),cal)] for x,y,z_ in(('OK','TODAY',.7),('OK','TOMORROW',.7),('STILL OK','NEXT YEAR',.32))];h=captain((-.45,-.1,0),.1);g=grandpa((.50,.1,0),-.1);c=S_(((0,-4.6,1.5),(0,0,1.62)),((0,-4.2,1.5),(0,0,1.62)),37)
    def u(k,t,T): i=0 if k<.40 else(1 if k<.70 else 2);[[setattr(o,'hide_render',j!=i) for o in q] for j,q in enumerate(N)];h.pose((.2,.2),(.2,.2),head=(0,0,.15*sin(T*2)));say(h,'K',T,'neutral');g.pose((.2,.2),(.4,2.2+.2*sin(T*9)));g.face('joy',.2);c(k,T)
    return u
def broken():
    homer();h=captain((0,0,0));e=pap(h,['HUG GRANDPA.','RIGHT NOW.']);c=S_(((0,-3.0,1.25),(0,0,1.10)),((0,-3.6,1.3),(0,0,1.10)),38)
    def u(k,t,T): j=.25*sin(T*22)*(k<.5);hold(h,0);e.rotation_euler=(-.12,j,0);say(h,'K',T,'neutral');h.look(0,-1);c(k,T)
    return u
def old1():
    kitchen('dusk',.75);h=captain((0,-.6,0));o=oldcap((0,-.6,0));D=Dust((0,-.6,0),90,(.45,.3,1.6),(1,.80,.40),4);c=S_(((0,-3.6,1.3),(0,-.4,1.15)),((0,-3.2,1.3),(0,-.4,1.2)),38)
    def u(k,t,T): x=ease((k-.10)*2.6);D(T,2.*sin(pi*min(1,k*1.4)));h.fade(1-x);h.fade(1-x,'hat');o.fade(max(.02,x));o.fade(max(.02,x),'hat');[p.pose((.05,.10),(.05,.10),head=(.05,0,0)) for p in(h,o)];say(h,'K',T,'neutral');say(o,'K',T,'neutral');c(k,T)
    return u
def old(f,win='dusk',key=.75,cam=None,**k): kitchen(win,key,**k)
def letter():
    kitchen('dusk',.75);o=oldcap((-.15,-.55,0),.1);e=env(None,(.5,-.9,1.9),s=1.2);D=Dust((.4,-.8,.6),50,(.4,.2,1.),(.3,.7,1),6);light((.4,-1.6,1.4),(0,-.5,1.1),6,.5,(.45,.75,1));c=S_(((.1,-3.9,1.35),(.03,-.4,1.22)),((0,-3.3,1.35),(.03,-.4,1.22)),38)
    def u(k,t,T): q=ease(k*1.3);D(T,1);e.location=(.78-.38*q,-1.0,2.5-1.68*q);e.rotation_euler=(0,.2*sin(T*3),.2);o.pose((.1,.1),(1.1*q,.05),head=(-.08,0,.15));say(o,'K',T,'neutral');o.look(.7,.6*(1-q));c(k,T)
    return u
def rule():
    kitchen('dusk',.8);o=oldcap((0,-.5,0));e=pap(o,['ONE MESSAGE','TO YOUR PAST']);c=S_(((0,-2.9,1.4),(0,-.5,1.0)),((0,-2.5,1.4),(0,-.5,1.0)),39)
    def u(k,t,T): hold(o);e.rotation_euler=(-.25,0,0);say(o,'K',T,'neutral');o.look(0,-1.2);c(k,T)
    return u
def thought(o,mk,z=2.3):
    """thought bubble above the head"""
    m=mat('bubl',(.96,.96,.98),.8,emit=.15);[sph((x,-.05,q),(r_,.10,r_),m,None,seg=20) for x,q,r_ in((.34,1.80,.05),(.42,1.93,.075))];[sph((.10+x,.10,z+q),(a,.12,b),m,None,seg=26) for x,q,a,b in((0,0,.62,.36),(-.42,.02,.34,.26),(.42,.02,.34,.26),(-.18,.20,.36,.26),(.22,.20,.36,.24),(0,-.18,.45,.24))]
def lotto():
    kitchen('dusk',.8);o=oldcap((0,-.5,0));thought(o,0);[(sph((-.32+.21*i,-.08,2.36),(.095,.05,.095),mat('lb%d'%i,cc,.3)),word(n,(-.32+.21*i,-.14,2.36),.10,mat('ktx',INK))) for i,(n,cc) in enumerate((('6',(1,.75,.1)),('7',(1,.75,.1)),('21',(.95,.3,.2)),('42',(.3,.65,1)),('9',(.4,.8,.4))))];c=S_(((.1,-4.0,1.5),(.05,-.3,1.50)),((0,-3.7,1.5),(.05,-.3,1.50)),37)
    def u(k,t,T): o.pose((2.2,-.15),(.1,.1),head=(-.05,.08*sin(T*2),0));say(o,'K',T,'happy');o.look(.5,1);c(k,T)
    return u
def warngreg():
    kitchen('dusk',.8);o=oldcap((0,-.5,0));thought(o,0);g=greg((.10,-.10,2.06));g.r.scale=(.34,.10,.34);c=S_(((.1,-4.0,1.5),(.05,-.3,1.50)),((0,-3.7,1.5),(.05,-.3,1.50)),37)
    def u(k,t,T): o.pose((.1,.1),(2.2,-.15),head=(-.05,.08*sin(T*2),0));say(o,'K',T,'happy');o.look(.3,1);g.pose((.3,1.9+.4*sin(T*12)),(.3,1.9-.4*sin(T*12)));g.face('joy',.5);c(k,T)
    return u
def chair_():
    kitchen('dusk',.7,ch=False);chair(.42,-.55,-.75,(.10,.38,.20)).scale=(1.25,)*3;cp=mug(None,(.10,.10,.67),(.85,.25,.12));pt=cyl((-.45,.3,.70),.17,.18,mat('pot',(.80,.14,.08),.35));light((0,.2,2.6),(0,.9,.6),25,.5,(1,.75,.45));c=S_(((.1,-4.2,1.6),(.05,0,.85)),((.25,-3.2,1.4),(.22,0,.75)),38)
    def u(k,t,T): c(k,T)
    return u
def onething():
    kitchen('dusk',.75);o=oldcap((0,-.5,0));c=S_(((0,-3.0,1.4),(0,-.4,1.25)),((0,-2.2,1.4),(0,-.4,1.30)),39)
    def u(k,t,T): o.pose((.1,.1),(.1,.1),head=(.10,.04*sin(T*1.5),.1));say(o,'K',T,'cry');o.tear(T,ease(k*2));o.look(.4,-.4);c(k,T)
    return u
def evening():
    kitchen('dusk',.75,ch=True,x=.42);o=oldcap((-.45,.85,.14),.12);g=grandpa((.42,.90,.18),-.12);g.fade(.30);D=Dust((.42,.7,.4),50,(.35,.25,1.3),(1,.80,.40),4);[mug(None,(x,.12,.67),q) for x,q in((-.40,(.12,.45,.70)),(.40,(.85,.25,.12)))];c=S_(((.1,-3.9,1.5),(0,.4,1.20)),((0,-3.3,1.45),(0,.4,1.20)),38)
    def u(k,t,T): D(T,1);g.sit((.9,.0),(.9,.0),head=(.02,.04*sin(T*2),.25));g.face('joy',.2*bounce(T,1.6),eyes='open');g.look(-.7);o.sit((.9,.0),(.9,.0),head=(0,0,.30));say(o,'K',T,'cry');o.look(.8);o.tear(T,.8);c(k,T)
    return u
def write():
    kitchen('dusk',.8,ch=False);o=oldcap((0,.85,.14));e=paper(None,['HUG GRANDPA.','RIGHT NOW.'],(0,.14,.615),(-pi/2+.0,0,0),.8);pe=emp((0,-.05,-.50),o.arm[1]);cyl((0,0,-.05),.018,.32,mat('pcy',(1,.70,.10),.5),pe,(.4,0,0),v=8);light((-.5,-.2,1.7),(0,.2,.6),18,.3,(1,.75,.45));c=S_(((.1,-1.9,2.1),(0,.35,.90)),((0,-1.4,2.0),(0,.3,.82)),36)
    def u(k,t,T): o.pose((.9,-.15),(1.05+.05*sin(T*13),-.30+.08*sin(T*4)),head=(.28,0,0),lean=(.10,0,0));say(o,'K',T,'happy');o.look(0,-1.2);o.tear(T,.5);c(k,T)
    return u
def ifyou():
    pier('dusk');bench();g=grandpa((.30,.26,.28),-.25);h=captain((-.30,.24,.30),.35);D=Dust((0,0,.3),60,(.9,.4,1.4),(1,.82,.45),8);c=S_(((.2,-4.4,1.4),(0,0,1.08)),((0,-3.4,1.3),(0,0,1.10)),39)
    def u(k,t,T): D(T,1);g.sit((.8,.05),(1.2,-.5),head=(.10,-.10,.05),lean=(0,-.05,0));g.face('happy',0,g.idle(T));h.sit((1.2,-.3),(.8,0),head=(0,.20,-.25));say(h,'K',T,'happy');h.look(-.2);c(k,T)
    return u
def rightnow():
    pier('dusk');h=captain((0,-.1,0));D=Dust((0,0,.3),60,(.9,.4,1.4),(1,.82,.45),8);e=env(None,(0,-1.0,1.0),s=1.1);c=S_(((0,-3.2,1.25),(0,0,1.18)),((0,-2.7,1.25),(0,0,1.18)),39)
    def u(k,t,T): D(T,1);x=ease(k*1.2);h.pose((1.2,-.1),(1.2,-.1),head=(-.02,0,0));say(h,'K',T,'happy');e.location=(0,-.70-.5*x,.80);e.rotation_euler=(-.1,.05*sin(T*3),0);e.scale=(1.1,)*3;c(k,T)
    return u
# ---- meme guests
import memes as MM
m_pol67=MM.police67
