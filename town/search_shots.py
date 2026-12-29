"""shots of "search" """
from door_shots import *
from ten_shots import Dim,newgirl,rosie_,desk,torch_
from timer_shots import folkt,quake
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'heads'),(0,9,'mine'),(1,0,'hide_'),(2,0,'gpa'),(3,0,'sixseven'),(4,0,'teacher'),(5,0,'glue'),(6,0,'friend_'),(7,0,'gym'),(8,0,'popular'),(9,0,'noah'),(9,8,'clock_'),(10,0,'cool'),(10,7,'aura1'),(11,0,'coolpill'),(11,6,'aura2'),(12,0,'mom1_'),(12,5,'mompill'),(13,0,'tired'),(14,0,'emma1'),(14,5,'suit_'),(14,8,'mycrush'),(14,10,'above'),(15,0,'human'),(16,0,'silent'),(16,2,'wave'),(17,0,'nextday'),(17,5,'teeth'),(18,0,'behind_'),(18,5,'toomany'),(19,0,'spy'),(19,3,'fixher'),(20,0,'ranhome'),(20,9,'typed'),(21,0,'screen'),(22,0,'remember'),(22,4,'mypill'),(23,0,'turned'),(23,3,'indoor'),(23,9,'lookup_'),(24,0,'gave'),(25,0,'changed'),(26,0,'onefriend'),(27,0,'pizza_'),(27,5,'everyday'),(27,11,'wrizz'),(28,0,'asleep_'),(28,9,'eyes_'),(28,15,'there_'),(29,0,'cheese'),(30,0,'careful')]
from timer_shots import Timer,G_,R_
class Pill:
    """a search bar that floats over a head"""
    def __init__(s,p,txt,z=2.18,q=.17,w=None):
        L=txt.split('\n');n=len(L);q=q*1.22;w=w or max(.9,.50*q*max(len(l) for l in L)+q*2.3);h=q*(1.10*n+.62);s.e=emp((0,0,z+h/2),p.r if hasattr(p,'r') else p);s.txt=txt;s.h=h
        box((0,.05,0),(w+.09,.04,h+.09),mat('plb',(.05,.10,.28),.6),s.e,.02 if n>3 else (h+.09)*.0+.045);box((0,.02,0),(w,.06,h),mat('plw_',(.97,.98,1.),.5,emit=.42),s.e,.028);b=mat('plm',(.04,.30,.95),.4,emit=.5);x=-w/2+q*.95;tor((x,-.03,.03),q*.34,q*.085,b,s.e,(pi/2,0,0));box((x+q*.36,-.03,.03-q*.42),(q*.13,.03,q*.42),b,s.e,.005,(0,-.75,0));s.o=word(txt,(q*.75,-.02,-q*.10+ (n-1)*q*.0),q,mat('pli',(.01,.012,.03),.6),s.e,ext=.006);s.o.data.offset=.034*q;s.o.data.align_y='CENTER';s.o.data.space_line=1.05
    def set(s,x):
        if s.o.data.body!=x: s.o.data.body=x
    def type(s,q): s.set(s.txt[:max(0,int(round(q*len(s.txt))))] or ' ')
    def pop(s,t,a=.28): s.e.scale=(max(.001,back(t/a)),)*3
    def face(s,p): s.e.rotation_euler[2]=-p.r.rotation_euler[2]
QS=('am i cringe','how to get\nmore aura','what is\na sigma','why did she\nsay k','how to be\nless awkward','what is\nskibidi','is 4 hours of\nsleep enough','do i have\nrizz (quiz)')
def crowd(L):
    X=[]
    for i,x,y,r in L: p=one_(i,(x,y,0),r);p.pl=Pill(p,QS[i],q=.155);p.pl.face(p);X.append(p)
    return X
def smith(loc,rz=0):
    """Emma, the new girl: sweet, pale green, two little buns"""
    p=P2(loc,rz,1.03,skin=(.74,.86,.68),top=(.52,.30,.86),skirt=(.98,.52,.72),pants=(.74,.86,.68),shoes=(.95,.93,.96),hair=(.30,.12,.48),cut='bob',girl=True,emblem='star');m=p.M('head','hr');[p.A('head',sph((.21*d,.06,.70),.135,m,p.h,seg=18)) for d in(-1,1)];return p
def heart(loc,s=.12,p=None,c=(1.,.10,.34)):
    V=[(.0625*16*sin(a)**3,0,.0625*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))) for a in(2*pi*i/28 for i in range(28))];n=len(V);me=bpy.data.meshes.new('ht');me.from_pydata([(x,-.18,z) for x,_,z in V]+[(x,.18,z) for x,_,z in V],[],[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]);me.materials.append(mat('hrt%.2f'%c[1],c,.4,emit=.5));o=bpy.data.objects.new('ht',me);lib.S.collection.objects.link(o);o.parent=p;o.location=loc;o.scale=(s,)*3;return o
class Hearts:
    """hearts that rise around somebody"""
    def __init__(s,p,n=10,w=.9): s.H=[heart((0,0,0),.1,p.r) for _ in range(n)];s.w=w
    def __call__(s,T,q=1):
        for i,o in enumerate(s.H): f=(T*.55+i*.618)%1;a=i*2.4;o.location=(s.w*cos(a)+.10*sin(T*3+i),-.25+.35*sin(a),.9+1.7*f);o.scale=(max(.001,.13*q*min(1,f*6)*(1-f**4)),)*3;o.rotation_euler[2]=.4*sin(T*2+i)
def teeth_(p,n=9,w=.40,h=.15,rows=2):
    """far too many teeth"""
    [setattr(o,'scale',(0,0,0)) for o in(p.smile,p.frown,p.flat,p.mo)];e=emp((0,-.012,-.115),p.f);box((0,.012,0),(w,.03,h),mat('tth0',(.10,.01,.02),.6),e,.03);m=mat('tth',(.98,.97,.90),.3)
    for r in range(rows):
        for i in range(n): box((-w/2+w*(i+.5)/n,-.008,h*((r+.5)/rows-.5)),(w/n*.86,.02,h/rows*.88),m,e,.006)
    return e
def stiff(p,T,g=0): p.pose((.0,.05),(.0,.05),head=(0,0,.0));p.face('happy',0,1,'open',1.12);p.smile and grin(p,g)
# ------------------------------------------------------------------
def open_():
    s=Street('day',cars=True);X=crowd(((0,-1.6,-15,0),(1,1.4,-13,0),(4,-.3,-9,0),(6,1.5,-6,0),(3,-1.7,-4,0),(7,.4,1,0)));c=S_(((1.6,-33,12),(0,14,5)),((-.2,-22,2.6),(0,4,3.9)),24);[setattr(o,'hide_render',True) for o,_,_ in s.cars]
    def u(k,t,T): [p.walk(T+i*.2,1.5,.5) for i,p in enumerate(X)];[setattr(p.r.location,'y',p.x0.y-t) for p in X];c(ease(k),T)
    return u
def heads():
    s=Street('day',cars=False,people=4);X=crowd(((0,-1.35,0,0),(5,1.35,.3,0),(6,-.2,2.4,0),(3,2.5,3.6,0),(4,-2.6,3.8,0)));c=S_(((.4,-7.0,1.2),(0,0,2.1)),((-.1,-5.6,1.3),(0,0,2.1)),25)
    def u(k,t,T): s(T);[(p.walk(T+i*.2,1.6,.5),p.face('happy',0,p.idle(T)),p.pl.pop(t-.10*i)) for i,p in enumerate(X)];[setattr(p.r.location,'y',p.x0.y-.4*t) for p in X];c(k,T)
    return u
def _p(mk,txt,act=None,mood='day',l=27,a=((.5,-5.2,1.1),(0,0,1.85)),b=((.12,-4.2,1.2),(0,0,1.85)),q=.18,typ=.55,z=2.18):
    s=Street(mood,cars=False,people=4);p=mk((0,0,0));pl=Pill(p,txt,q=q,z=z);c=S_(a,b,l)
    def u(k,t,T): s(T);p.pose((.2,.15),(.2,.15));p.face('happy',0,p.idle(T));pl.pop(t);pl.type(max(.0,min(1,(t-.08)/typ)));act and act(p,k,t,T);c(k,T)
    return u
def mine():
    def a(p,k,t,T): p.pose((.2,.15),(2.6,.35));p.face('shock',0);p.look(0,1)
    return _p(hero,'does my crush\nlike me',a)
def hide_():
    s=Street('day',cars=False,people=4);p=one_(2,(0,0,0));pl=Pill(p,'how to hide\nmy cringe',q=.18,z=2.45);bk=box((0,-.12,-.72),(.75,.75,.6),mat('crt',(.66,.42,.20),.9),p.arm[0],.02);bk.hide_render=True;bx=box((0,0,2.75),(1.9,.5,.9),mat('crt',(.66,.42,.20),.9),p.r,.02);c=S_(((.4,-5.4,1.2),(0,0,2.0)),((.1,-4.6,1.3),(0,0,2.05)),27)
    def u(k,t,T): q=k>.55;p.pose((2.9,.25),(2.9,.25));p.face('happy' if not q else 'shock',0);p.look(0,1);bx.location.z=2.86 if not q else 2.86+4*(t-.0)*(k-.55);bx.rotation_euler[1]=0 if not q else 5*(k-.55);bx.location.y=-.05;pl.e.scale=((1,)*3 if not q else (1+.35*max(0,1-(k-.55)/.2),)*3);c(k,T)
    return u
def gpa():
    def a(p,k,t,T): p.pose((.2,.15),(1.5,-.15));p.face('neutral',0,p.idle(T));p.h.rotation_euler=(.15,0,.12*sin(T*4));p.look(.5,-1)
    f=_p(gramps,'what does\nsix seven mean',a,typ=1.1)
    return f
def phone_(p): e=emp((0,-.04,-.62),p.arm[1]);box((0,-.12,0),(.20,.34,.03),mat('phk',(.02,.02,.03),.3),e,.02);sph((0,-.30,0),(.05,.02,.05),mat('phe',(1,.97,.88),.3,emit=14),e,seg=14);return e
def sixseven():
    s=Street('day',cars=False);g=gramps((0,0,0));a=Timer(g,'6',G_,1.9,.42);b=Timer(g,'7',G_,1.9,.42);h=hero((-1.35,.6,0),.4);m=mama((1.35,.6,0),-.4);c=S_(((.4,-4.6,1.2),(0,0,1.7)),((.1,-3.8,1.3),(0,0,1.7)),27)
    def u(k,t,T):
        q=sin(T*9);g.pose((.2,.1),(.2,.1),z=.04*abs(q));g.arm[0].rotation_euler=(-1.45-.35*q,0,-.25);g.arm[1].rotation_euler=(-1.45+.35*q,0,.25);g.face('joy',.3*abs(q));g.h.rotation_euler=(0,.18*q,0);a.e.location=(-.72,-.35,1.62+.24*q);b.e.location=(.72,-.35,1.62-.24*q)
        for p,z in((h,-1),(m,1)): p.pose((.05,.05),(.05,.05));p.arm[0 if z>0 else 1].rotation_euler=(-2.2,0,-.5*z*-1);p.face('neutral',0,.4);p.look(-z*1.2)
        c(k,T)
    return u
def teacher():
    H=Home('day',door=False);[setattr(o,'hide_render',True) for o in H.clock.children_recursive];box((-.55,2.33,1.65),(2.6,.06,1.25),mat('bb2',(.05,.22,.14),.9),None,.02);w=mat('chk',(.92,.94,.90),.9);W_=[word(x,(-.55,2.28,z),.27,w) for x,z in(('MATH TEST',2.02),('AURA = 6 X 7',1.66),('NO CAP',1.30))];[box((-.55,2.26,z),(.001,.001,.001),mat('mst',(.80,.06,.05),.7),None,0) for z in(2.02,1.66,1.30)]
    [setattr(o,'hide_render',True) for o in (H.lamp.children_recursive if hasattr(H.lamp,'children_recursive') else [])]
    p=P2((.45,-.35,Z),0,1.04,skin=(.62,.36,.22),top=(.96,.93,.86),coat=(.55,.32,.16),tie=(.10,.40,.30),pants=(.25,.20,.18),hair=(.10,.06,.04),cut='side',glasses=True);pl=Pill(p,'am i giving\nsigma',q=.155,z=2.12);pl.e.location.x=-.25;c=S_(((.5,-4.5,1.4),(.05,-.35,1.62)),((.3,-3.9,1.5),(.05,-.35,1.70)),27)
    def u(k,t,T): p.pose((.2,.2),(.2,.2));p.arm[0].rotation_euler=(-1.5+.1*sin(T*8),.0,-.75);p.arm[1].rotation_euler=(-.3,-.75,0);p.face('neutral' if k<.6 else 'happy',0,p.idle(T));p.look(sin(T*3),0);pl.pop(t-.15);pl.type((t-.2)/.9);c(k,T)
    return u
def gluebottle(p,i=1):
    """a red rose and far too much hair gel"""
    e=emp((0,-.05,-.62),p.arm[i]);cyl((0,-.22,0),.018,.50,mat('brg',(.12,.45,.12),.95),e,(pi/2,0,0),10);[sph((.05*cos(k*2.1),-.50-.02*k,.05*sin(k*2.1)),.075,mat('red',(.9,.05,.04),.5),e,seg=14) for k in range(4)];box((.06,-.28,0),(.12,.05,.02),mat('brg'),e,.01,(0,0,.6));g=mat('gel',(.95,.72,.25),.05);[cyl((.09*k,-.12,.72+.03*(k%2)),.07,.34,g,p.h,(-.9,.4*k,0),8,.012) for k in(-2,-1,0,1,2)];return e
def glue():
    def mk(l): p=gregg(l);gluebottle(p);return p
    def a(p,k,t,T): p.pose((.2,.15),(1.75,-.1));p.face('happy',0,p.idle(T));p.look(.7,.2)
    return _p(mk,'how to get rizz\nin 5 minutes',a)
def friend_():
    s=Street('day',cars=False,people=4);p=gregg((0,0,0));gluebottle(p);Pill(p,'how to get rizz\nin 5 minutes',q=.17);c=S_(((.2,-3.6,1.4),(0,0,1.75)),((.05,-2.9,1.5),(0,0,1.75)),27)
    def u(k,t,T): p.pose((.9,.5+.2*sin(T*16)),(.9,.5));say(p,'R',T,'angry','open');c(k,T)
    return u
def gym():
    s=Street('day',cars=False,people=4);sk=(.80,.50,.33);p=P2((0,0,0),0,1.08,skin=sk,top=(.95,.25,.05),sleeve=sk,pants=(.05,.05,.08),shoes=(.95,.95,.95),hair=(.10,.05,.03),cut='short',belly=.10);[(setattr(a,'scale',(1.28,1.28,1.05)),setattr(a.location,'x',a.location.x*1.18)) for a in p.arm];tor((0,-.02,.47),.31,.04,mat('red',(.9,.05,.04),.5),p.h);b=emp((0,-.30,.36),p.t);cyl((0,0,0),.075,.30,mat('wtr',(.25,.62,.98),.1),b,v=20);cyl((0,0,.19),.045,.07,mat('ktwb',(.95,.95,.92),.5),b,v=16);pl=Pill(p,'how to open\na water bottle',q=.18);c=S_(((.4,-4.8,1.1),(0,0,1.85)),((.1,-3.7,1.2),(0,0,1.85)),27)
    def u(k,t,T): s(T);q=.03*sin(T*42);p.pose((.1,.1),(.1,.1),head=(.18,.04*sin(T*40),0));p.arm[0].rotation_euler=(-1.25+q,0,.52);p.arm[1].rotation_euler=(-1.42-q,0,-.52);p.face('angry',0,1);p.look(0,-1);b.rotation_euler=(0,.15*sin(T*42),0);p.tear(T,.5);pl.pop(t);pl.type((t-.1)/1.1);c(k,T)
    return u
def popular():
    s=Street('day',cars=False,people=4);p=P2((0,0,0),0,.98,skin=(.95,.68,.52),top=(.98,.35,.62),skirt=(.96,.96,.98),pants=(.95,.68,.52),shoes=(.98,.95,.98),hair=(.95,.72,.25),cut='pony',girl=True);phone_(p);pl=Pill(p,'how long do i wait\nbefore i text back',q=.165);t_=Timer(p,'0:03',G_,1.1,.22);t_.e.location=(-.95,-.1,1.35);c=S_(((.4,-4.8,1.1),(0,0,1.85)),((.1,-3.7,1.2),(0,0,1.85)),27)
    def u(k,t,T): s(T);p.pose((.12,.1),(1.35,-.1),head=(.16,0,-.10));p.face('neutral' if k<.6 else 'shock',0,1);p.look(.4,-1);p.leg[0].rotation_euler=(-.25*abs(sin(T*9)),0,0);pl.pop(t);pl.type((t-.1)/1.5);t_.set('0:%02d'%(3+int(t*4)));c(k,T)
    return u
NO=dict(skin=(.60,.36,.22),top=(.15,.70,.45),pants=(.20,.22,.30),hair=(.05,.03,.02),cut='curl',glasses=True)
def _class():
    H=Home('day',door=False);n=P2((-.55,-.55,Z),0,.96,**NO);g=P2((.75,.75,Z),0,.95,skin=(.95,.68,.52),top=(.98,.75,.20),pants=(.25,.35,.60),hair=(.45,.18,.06),cut='pony',girl=True);desk(-.55,-1.15);desk(.75,.15);return H,n,g
def noah():
    H,n,g=_class();pl=Pill(n,'why does she\nstare at me',q=.14,z=1.98);H_=Hearts(n,6,.6);c=S_(((.5,-4.3,1.7),(.05,0,1.65)),((.2,-3.7,1.7),(.0,0,1.68)),27)
    def u(k,t,T):
        for p in(n,g): p.sit((1.2,.0),(1.2,.0));p.r.location.z=Z+.30
        g.face('neutral',0,1);g.look(-.5,.7);n.face('happy',0,n.idle(T));n.look(1.2,0);n.h.rotation_euler=(0,.10,.30);H_(T,.7);pl.pop(t);pl.type((t-.1)/1.1);c(k,T)
    return u
def clock_():
    H,n,g=_class();k0=mat('ktx',INK);e=emp((-.55,-.10,Z+2.02));cyl((0,0,0),.36,.08,mat('red',(.9,.05,.04),.5),e,(pi/2,0,0),36);cyl((0,-.035,0),.31,.05,mat('ktwb',(.95,.95,.92),.5),e,(pi/2,0,0),36);[box((.25*sin(i*pi/6),-.065,.25*cos(i*pi/6)),(.02,.01,.05),k0,e,0,(0,i*pi/6,0)) for i in range(12)];h1=emp((0,-.075,0),e);box((0,0,.10),(.03,.01,.20),k0,h1,0);h2=emp((0,-.08,0),e);box((0,0,.07),(.035,.01,.14),mat('red'),h2,0,(0,0,0));h2.rotation_euler=(0,1.3,0);c=S_(((.2,-3.7,1.7),(0,0,1.65)),((-.4,-2.9,1.8),(-.5,0,1.85)),28)
    def u(k,t,T):
        for p in(n,g): p.sit((1.2,.0),(1.2,.0));p.r.location.z=Z+.30
        g.face('neutral',0,1);g.look(-.5,.7);q=ease((k-.3)/.2);n.face('happy' if k<.5 else 'cry',0,1);n.h.rotation_euler=(-.35*q,0,.0);n.look(1.2*(1-q),q);h1.rotation_euler=(0,int(t*2)*.52,0);c(k,T)
    return u
def cool_(l,rz=0): p=P2(l,rz,1.02,skin=(.80,.52,.35),top=(.90,.90,.90),coat=(.05,.05,.07),pants=(.07,.07,.10),shoes=(.92,.92,.92),hair=(.02,.015,.02),cut='mess');box((0,-.012,.0),(.50,.05,.13),mat('ktg',(.01,.01,.015),.15),p.f,.02);return p
def cool():
    s=Street('day',cars=False);p=cool_((0,2,0));X=[one_(3,(-1.7,1.4,0),.8),one_(4,(1.75,1.2,0),-.8),gregg((-1.9,-.6,0),1.1),rosie_((1.9,-.8,0),-1.1)];c=S_(((.5,-5.4,.8),(0,0,1.7)),((.2,-5.0,.8),(0,0,1.7)),26)
    def u(k,t,T): p.r.location.y=2-1.3*t;p.walk(T,1.05,.6);p.face('neutral',0,1);[(x.pose((1.8,-.2),(1.8,-.2)),x.face('joy',0)) for x in X];[setattr(x.h.rotation_euler,'z',.3*(-1 if x.x0.x<0 else 1)*k) for x in X];c(k,T)
    return u
def nosmile():
    s=Street('day',cars=False);p=cool_((0,0,0));c=S_(((.3,-2.6,1.45),(0,0,1.6)),((.1,-1.7,1.5),(0,0,1.62)),28)
    def u(k,t,T): p.pose((.1,.06),(.1,.06),head=(-.06,0,.0));p.face('neutral',0,1);c(k,T)
    return u
def _aura(a,b,mood,num,l=27):
    s=Street('day',cars=False);p=cool_((0,0,0));t_=Timer(p,num(0),G_ if mood=='neutral' else R_,2.35,.30);au=Timer(t_.e,'AURA',G_ if mood=='neutral' else R_,.46,.24);c=S_(a,b,l);D=Dust((0,0,.1),60,(.5,.4,1.8),(1.,.85,.30) if mood=='neutral' else (.5,.5,.55),5)
    def u(k,t,T): p.pose((.1,.06),(.1,.06));p.face(mood,0,1);t_.set(num(k));D(T*1.4,1.6);c(k,T)
    u.p=p;return u
def aura1(): return _aura(((.3,-3.6,1.2),(0,0,1.95)),((.1,-2.9,1.2),(0,0,2.0)),'neutral',lambda k:'+'+format(int(100000*ease(k*1.3)),','))
def aura2():
    f=_aura(((.1,-2.9,1.5),(0,0,2.0)),((.0,-3.6,1.4),(0,0,1.95)),'cry',lambda k:format(int(100000-1100000*ease(k*1.4)),','))
    def u(k,t,T): f(k,t,T);p=f.p;p.h.rotation_euler=(.3*ease(k*2),0,0);p.t.rotation_euler=(.12*ease(k*2),0,0)
    return u
def coolpill():
    def a(p,k,t,T): p.pose((.1,.06),(.1,.06));p.face('neutral',0,1)
    return _p(cool_,'she said hi\nare we dating',a,typ=1.0)
def socks():
    s=Street('day',cars=False);p=cool_((0,0,0));w=mat('pud',(.25,.50,.75),.05);[sph((x,y,.005),(r,r*.7,.012),w,None,seg=26) for x,y,r in((0,-.15,.62),(.55,.3,.25),(-.6,.2,.3))];[sph((.163*d,-.02,.20),(.18,.20,.10),mat('sck',(.96,.96,.96),.9),p.r,seg=16) for d in(-1,1)];D=[sph((0,0,0),.035,w,None,seg=10) for _ in range(14)];c=S_(((.6,-3.0,.65),(0,0,.32)),((.3,-2.6,.5),(0,0,.30)),62)
    def u(k,t,T):
        q=abs(sin(T*5));p.leg[0].rotation_euler=(-.35*q,0,0)
        for i,o in enumerate(D): f=(t*1.8+i*.37)%1;a=i*2.4;o.location=(-.16+.5*f*cos(a),-.2+.4*f*sin(a),.05+.9*f*(1-f))
        c(k,T)
    return u
def mom1_():
    H=Home('day');breakfast();m=mama((.10,.5,Z));h=hero((-.95,-1.7,Z),pi-.35);c=S_(((-.3,-3.9,1.7),(.05,.3,1.45)),((-.1,-3.5,1.6),(.05,.3,1.5)),27)
    def u(k,t,T): m.pose((.9,-.1),(.9,-.1));m.face('neutral',0,1,'open',1.1);m.look(-.7,-.2);m.h.rotation_euler=(.05,.22*k,-.2);h.pose((.15,.12),(.15,.12));c(k,T)
    return u
def mompill():
    H=Home('day');m=mama((.05,.5,Z));pl=Pill(m,'is my son cooked\nor just tired',q=.155,z=2.10);c=S_(((.3,-3.2,1.5),(.05,.5,1.72)),((.1,-2.6,1.6),(.05,.5,1.78)),27)
    def u(k,t,T): m.pose((.15,.12),(1.9,-.2),head=(.05,.2,-.05));m.face('neutral',0,m.idle(T));m.look(-.4,-.3);pl.pop(t);pl.type(t/1.3);c(k,T)
    return u
def tired():
    H=Home('day');m=mama((.45,.35,Z),-.25);pl=Pill(m,'is my son cooked\nor just tired',q=.13,z=2.08);h=hero((-.62,.2,Z),.15);[sph((.13*d,.004,-.055),(.055,.010,.022),mat('bag_',(.45,.25,.42),.8),h.f,seg=14) for d in(-1,1)];c=S_(((-.2,-3.7,1.5),(0,.2,1.55)),((-.1,-3.1,1.5),(0,.2,1.55)),27)
    def u(k,t,T): m.pose((1.3,.3+.4*sin(T*14)),(1.3,.3-.4*sin(T*14)));say(m,'M',T,'joy','open');h.pose((.06,.05),(.06,.05),head=(.05,.05,0));h.face('sad',0,.45);c(k,T)
    return u
def _smith(a,b,l=27,pill=None,act=None,mood='day',z=2.18,cr=()):
    s=Street(mood,cars=False);p=smith((0,0,0));pl=Pill(p,pill,q=.17,z=z) if pill else None;X=[one_(i,(x,y,0),r) for i,x,y,r in cr];c=S_(a,b,l)
    def u(k,t,T): stiff(p,T,.0);act and act(p,pl,X,k,t,T);c(k,T)
    return u
def emma1():
    s=Street('day',cars=False);p=smith((0,2.6,0));H_=Hearts(p,12,.9);h=hero((-1.35,-.9,0),pi-.55);r=random.Random(4);P_=[sph((r.uniform(-2.2,2.2),r.uniform(-1.5,4),0),(.05,.03,.045),mat('ptl',(1.,.55,.72),.6),None,seg=8) for _ in range(40)];z=[r.uniform(0,4) for _ in P_];c=S_(((.8,-4.6,1.0),(0,1,1.8)),((.5,-4.0,1.1),(0,1,1.8)),25)
    def u(k,t,T):
        p.r.location.y=2.6-.8*t;p.walk(T,1.0,.4);p.face('happy',0,1);p.h.rotation_euler=(0,.10*sin(T*3),.12*sin(T*2));H_(T);h.pose((.3,.2),(.3,.2));h.h.rotation_euler=(0,0,-.2)
        for o,q in zip(P_,z): o.location.z=(q-t*.8)%4;o.location.x+=.004*sin(T*3+q)
        c(k,T)
    return u
def mycrush():
    s=Street('day',cars=False);h=hero((0,0,0));H_=Hearts(h,14,.8);E_=[heart((0,-.045,0),.092,e_) for e_ in h.eye];c=S_(((.15,-2.6,1.5),(0,0,1.65)),((.0,-1.9,1.55),(0,0,1.65)),28)
    def u(k,t,T): h.pose((1.2,-.35),(1.2,-.35),head=(0,.16*sin(T*3),0),z=.05*abs(sin(T*4)));h.face('joy',0,1,'open',1.);[setattr(o,'scale',(.085+.016*sin(T*12),)*3) for o in E_];H_(T);c(k,T)
    return u
def fixher():
    s=Street('day',cars=False);h=hero((0,0,0));[box((.0,0,0),(.0,.0,.0),mat('red',(.9,.05,.04),.5),None,0)];w=emp((0,-.05,-.62),h.arm[1]);cyl((0,-.22,0),.035,.5,mat('wrn',(.62,.66,.72),.25,.8),w,(pi/2,0,0),12);tor((0,-.50,0),.08,.035,mat('wrn'),w,(0,0,0));cp=box((0,.05,.68),(.66,.60,.16),mat('hlm',(1.,.72,.05),.4),h.h,.06);box((0,-.30,.62),(.60,.22,.05),mat('hlm'),h.h,.02);H_=Hearts(h,8,.9);c=S_(((.4,-3.9,1.1),(0,0,1.7)),((.1,-3.0,1.2),(0,0,1.7)),27)
    def u(k,t,T): h.pose((.6,.5),(.2,.2));h.arm[1].rotation_euler=(-2.3-.2*sin(T*8),0,-.3);h.face('happy',0,h.idle(T));h.h.rotation_euler=(0,.10*sin(T*4),0);H_(T,.8);c(k,T)
    return u
def wrizz():
    s=Street('day',cars=False);h=hero((-.02,0,0));box((0,-.012,.0),(.50,.05,.13),mat('ktg',(.01,.01,.015),.15),h.f,.02);t_=Timer(h,'+999,999',G_,2.35,.32);Timer(t_.e,'RIZZ',G_,.48,.28);c=S_(((.3,-3.4,.9),(0,0,1.9)),((.0,-2.7,1.),(0,0,1.95)),27)
    def u(k,t,T): h.pose((.9,-.55),(.9,-.55),head=(-.08,0,0));h.face('happy',0,1);t_.e.scale=(back(t/.25),)*3;c(k,T)
    return u
def suit_(): return _smith(((.35,-1.9,.6),(0,0,.7)),((.2,-1.9,1.3),(0,0,1.25)),28)
def bigsmile(): return _smith(((.15,-1.9,1.7),(0,0,1.75)),((.0,-1.25,1.72),(0,0,1.74)),28,act=lambda p,pl,X,k,t,T:(stiff(p,T,ease(k*1.6)),p.h.rotation_euler.__setattr__('y',.22*ease(k))))
def above(): return _smith(((0,-2.6,1.6),(0,0,1.75)),((0,-3.3,1.1),(0,0,2.75)),27,pill=' \n ',act=lambda p,pl,X,k,t,T:(pl.set('|' if int(T*3)%2 else ' '),pl.pop(t-.35),stiff(p,T,.8)),z=2.35)
def human():
    f=_smith(((.0,-4.6,1.2),(0,0,1.95)),((0,-3.7,1.3),(0,0,1.98)),27,pill='how to act\nlike a human',act=lambda p,pl,X,k,t,T:(pl.type(t/.9),stiff(p,T,.8),p.arm[1].__setattr__('rotation_euler',(-2.7*ease((k-.5)/.1),0,-.35))))
    return f
CR=((0,-1.9,-1.4,pi-.75),(1,-1.1,-2.5,pi-.35),(6,1.9,-1.5,pi+.75),(3,1.15,-2.6,pi+.35))
def silent():
    def a(p,pl,X,k,t,T): stiff(p,T,.8);[x.pose((.05,.05),(.05,.05)) for x in X]
    return _smith(((.4,-6.4,1.7),(0,0,1.9)),((.15,-5.8,1.7),(0,0,1.95)),26,pill='how to act\nlike a human',act=a,cr=CR)
def wave():
    s=Street('day',cars=False);X=[hero((0,0,0)),gramps((-1.1,.5,0),.1),mama((1.1,.5,0),-.1),gregg((-1.95,1.5,0),.15),rosie_((1.95,1.5,0),-.15),one_(0,(-.5,1.9,0)),one_(5,(.7,2.0,0))];H_=Hearts(X[0],10,.8);c=S_(((.4,-5.6,1.3),(0,.5,1.75)),((.1,-4.9,1.3),(0,.5,1.75)),26)
    def u(k,t,T): [(p.pose((.05,.05),(.05,.05)),p.face('shock',0,1)) for p in X[1:]];X[0].pose((.1,.1),(.1,.1),z=.10*abs(sin(T*8)));X[0].arm[1].rotation_euler=(-2.7,0,-.35+.3*sin(T*9));X[0].face('joy',0);H_(T);c(k,T)
    return u
def nextday():
    s=Street('day',cars=False,people=5);p=smith((0,0,0));c=S_(((-2.2,-5.2,1.0),(0,0,1.9)),((-1.2,-5.4,1.1),(0,0,1.95)),26);X=[one_(0,(-1.9,1.2,0),1.),one_(4,(1.8,1.,0),-1.)]
    def u(k,t,T): s(T);stiff(p,T,.6);p.arm[1].rotation_euler=(-2.7,0,-.35+.12*sin(T*2));[(x.pose((.1,.1),(.1,.1)),x.face('shock',0)) for x in X];c(k,T)
    return u
def teeth():
    def a(p,pl,X,k,t,T): pl.pop(t);pl.type(t/1.5);p.pose((1.5,-.25),(.1,.05));p.face('neutral',0,1,'open',1.1);p.h.rotation_euler=(.22,0,.18);p.look(.6,-1);p.arm[1].rotation_euler=(-1.4-.25*abs(sin(T*6)),0,-.5)
    return _smith(((.3,-4.6,1.2),(0,0,1.95)),((.1,-3.7,1.3),(0,0,1.95)),27,pill='how many teeth\ndo humans have',act=a)
def behind_():
    s=Street('day',cars=False);p=smith((0,0,0),pi);h=hero((1.05,-1.5,0),pi+.45);c=S_(((.3,-4.6,1.5),(0,0,1.7)),((.1,-3.7,1.55),(0,0,1.72)),27)
    def u(k,t,T): stiff(p,T);p.r.rotation_euler[2]=pi+.5*k;h.pose((.15,.12),(.6*k,.12));c(k,T)
    return u
def toomany():
    s=Street('day',cars=False);p=smith((0,0,0));teeth_(p);c=S_(((.2,-2.5,1.65),(0,0,1.72)),((.0,-1.35,1.70),(0,0,1.70)),28)
    def u(k,t,T): p.pose((.0,.05),(.0,.05),head=(.0,.18*ease(k*2),0));p.face('happy',0,1,'open',1.25);[setattr(o,'scale',(0,0,0)) for o in(p.smile,p.frown,p.flat,p.mo)];c(k,T)
    return u
def spy():
    s=Street('dusk',cars=False);p=smith((.5,3.6,0),0);teeth_(p);Pill(p,'how many teeth\ndo humans have',q=.17);cyl((.92,2.6,1.3),.03,2.6,mat('lp2',(.03,.05,.07),.4));box((1.35,2.6,2.0),(.85,.03,.55),mat('red',(.9,.05,.04),.5),None,.01);box((-.95,.15,.55),(1.5,.9,1.1),mat('hdg',(.10,.42,.14),.95),None,.18);h=hero((-.85,1.05,0),0);c=S_(((-.7,-3.2,1.2),(-.2,1.5,1.75)),((-.5,-2.6,1.2),(-.15,1.5,1.75)),27)
    def u(k,t,T): stiff(p,T);[setattr(o,'scale',(0,0,0)) for o in(p.smile,p.frown,p.flat,p.mo)];h.pose((1.2,-.1),(1.2,-.1),z=-.20+.18*ease(k*3));h.face('shock',0);h.h.rotation_euler=(0,0,.5*sin(t*4));c(k,T)
    return u
def ranhome():
    s=Street('dusk',cars=False);h=hero((0,0,0));p=smith((.7,9,0));teeth_(p);c=S_(((.4,-4.2,.8),(0,1,1.9)),((.2,-3.9,.7),(0,1,1.9)),24)
    def u(k,t,T): y=-8*t;h.r.location.y=y;run(h,T,3.4,1.);h.face('shock',.4);stiff(p,T);[setattr(o,'scale',(0,0,0)) for o in(p.smile,p.frown,p.flat,p.mo)];c(k,T);lib.S.camera.location.y+=y
    return u
def laptop(y=-.35,x=0,txt=None):
    desk(x,y);e=emp((x,y,Z+.66));k=mat('lpt',(.30,.32,.38),.4);box((0,-.02,.02),(.62,.40,.04),k,e,.01);sc=emp((0,-.20,.04),e,(.18,0,0));box((0,0,.24),(.66,.03,.46),k,sc,.01);return e,sc
def _desk(a,b,l=27,mood='night'):
    H=Home(mood);h=hero((0,.35,Z));e,sc=laptop(-.30);L=light((0,-.45,1.15),(0,.4,1.55),16,.25,(.62,.80,1));c=S_(a,b,l);h.r.location.z=Z+.30
    return H,h,e,sc,c
def typed():
    H,h,e,sc,c=_desk(((-.9,-3.0,1.75),(0,.2,1.45)),((-.6,-2.5,1.8),(0,.2,1.5)))
    def u(k,t,T): h.sit((1.25+.18*sin(T*34),-.1),(1.25-.18*sin(T*34),-.1),(.12,0,0));h.r.location.z=Z+.30;h.face('shock',0,1);h.look(0,-1);c(k,T)
    return u
def screen():
    light_('night',cover=.95);e=emp((0,0,1.5));box((0,.1,0),(3.4,.1,5.2),mat('scr',(.90,.94,1.),.5,emit=.55),e,.02);L=[word(x,(q,0,1.05),.62,mat('sl%d'%i,cl,.5,emit=.3),e) for i,(x,q,cl) in enumerate((('S',-.92,(.05,.30,.95)),('e',-.52,(.95,.10,.08)),('a',-.14,(.05,.30,.95)),('r',.18,(.30,.18,.90)),('c',.50,(.05,.30,.95)),('h',.88,(.30,.18,.90))))];pl=Pill(e,'is my crush\nan alien',z=-.35,q=.21);c=S_(((0,-5.4,1.9),(0,0,1.85)),((0,-4.0,1.7),(0,0,1.65)),28)
    def u(k,t,T): pl.type(t/1.15);c(k,T)
    return u
def remember():
    H,h,e,sc,c=_desk(((.0,-2.3,1.7),(0,.3,1.72)),((.0,-1.6,1.75),(0,.3,1.78)))
    def u(k,t,T): h.sit((1.25,-.1),(1.25,-.1),(.05-.08*ease(k*2),0,0));h.r.location.z=Z+.30;h.face('happy' if k<.3 else 'shock',0,1);h.look(0,-.6 if k<.3 else 0);c(k,T)
    return u
def mypill(back_=False):
    H,h,e,sc,c=_desk(((.2,-2.7,1.6),(0,.3,1.75)),((.0,-3.0,1.75),(0,.3,2.10)));pl=Pill(h,'is my crush\nan alien',z=1.98,q=.15)
    def u(k,t,T): h.sit((1.25,-.1),(1.25,-.1),(-.30*ease(k*2),0,0));h.r.location.z=Z+.30;h.face('shock',0,1);h.look(0,1);pl.pop(t-.05);c(k,T)
    return u
def turned():
    H,h,e,sc,c=_desk(((.7,-2.9,1.6),(0,.4,1.6)),((.4,-2.6,1.6),(-.1,.5,1.62)));pl=Pill(h,'is my crush\nan alien',z=1.95,q=.14);H.door.rotation_euler[2]=-1.5;p=smith((-1.05,2.75,Z));light((-1.05,1.6,2.3),(-1.05,2.7,1.5),12,.3,(.6,.75,1))
    def u(k,t,T): stiff(p,T,.8);h.sit((1.0,-.1),(1.0,-.1),(0,0,1.9*ease((k-.2)/.4)));h.r.location.z=Z+.30;h.face('shock',0,1);c(k,T)
    return u
def _door(a,b,l=27,act=None,pill=None):
    H=Home('night');H.door.rotation_euler[2]=-1.5;p=smith((-1.05,2.55,Z));light((-.9,.9,2.3),(-1.05,2.5,1.6),9,.4,(.70,.80,1));pl=Pill(p,pill,z=2.12,q=.13) if pill else None;c=S_(a,b,l)
    def u(k,t,T): stiff(p,T,.8);act and act(p,pl,k,t,T);c(k,T)
    return u
def indoor(): return _door(((-.6,-2.6,1.5),(-1.0,2.4,1.6)),((-.9,-.9,1.5),(-1.05,2.5,1.6)),27)
def lookup_(): return _door(((-1.0,.6,1.55),(-1.05,2.5,1.72)),((-1.05,1.1,1.6),(-1.05,2.5,1.76)),28,act=lambda p,pl,k,t,T:(p.face('neutral' if k>.3 else 'happy',0,1,'open',1.15),p.look(0,1.),p.h.rotation_euler.__setattr__('x',-.32*ease(k*2.2))))
def gave():
    H=Home('night');light((.6,-2.2,2.2),(.2,.5,1.6),16,.6,(1,.90,.78));p=smith((.25,.5,Z),-.2);h=hero((-.85,-.5,Z),pi+.7);Pill(h,'is my crush\nan alien',z=2.02,q=.11).e.rotation_euler[2]=-(pi+.7);c=S_(((-.25,-3.6,1.6),(0,.2,1.65)),((-.05,-3.1,1.6),(.05,.2,1.68)),27)
    def u(k,t,T): stiff(p,T);p.t.rotation_euler=(.22,0,0);say(p,'Q',T,'sad','open');p.look(-.8,.1);h.pose((.2+.03*sin(T*40),.1),(.2,.1),lean=(-.12,0,0));c(k,T)
    return u
def _sm(txt,a,b,act,mood='night'):
    H=Home(mood);light((.4,-2.2,2.2),(.1,.6,1.6),16,.6,(1,.90,.78));p=smith((.1,.6,Z),0);pl=Pill(p,txt,q=.16,z=2.14);c=S_(a,b,27)
    def u(k,t,T): p.pose((.05,.05),(.05,.05));act(p,pl,k,t,T);c(k,T)
    return u
def changed():
    def a(p,pl,k,t,T): x='how many teeth\ndo humans have';n=int(len(x)*(1-ease(k*1.5)));pl.set((x[:n]+('|' if int(T*4)%2 else '')) or ' ');p.face('neutral',0,1,'open',1.05);p.look(0,1)
    return _sm('how many teeth\ndo humans have',((.3,-2.9,1.6),(.1,.6,1.85)),((.1,-2.4,1.8),(.1,.6,2.05)),a)
def onefriend():
    def a(p,pl,k,t,T): pl.type(t/1.2);p.face('sad',0,p.idle(T));p.h.rotation_euler=(.18,0,0);p.look(0,-.6)
    return _sm('do i like him\nor am i hungry',((.1,-3.0,1.6),(.1,.6,1.80)),((.0,-3.9,1.5),(.1,.6,1.70)),a)
def pizzabox(loc,rz=0):
    e=emp(loc,None,(0,0,rz));box((0,0,.03),(.86,.86,.05),mat('crt',(.66,.42,.20),.9),e,.01);cyl((0,0,.07),.38,.04,mat('pzc',(.86,.55,.22),.9),e,v=30);cyl((0,0,.085),.33,.03,mat('pzs',(1.,.74,.20),.6),e,v=30);[cyl((.20*cos(i*1.26)*(i<5),.20*sin(i*1.26)*(i<5),.10),.06,.02,mat('pzr',(.80,.10,.05),.6),e,v=16) for i in range(6)];return e
def slice_(p,i=0): e=emp((0,-.10,-.62),p.arm[i]);me=bpy.data.meshes.new('sl');me.from_pydata([(-.15,-.05,0),(.15,-.05,0),(0,-.46,0),(-.15,-.05,.04),(.15,-.05,.04),(0,-.46,.04)],[],[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)]);me.materials.append(mat('pzs',(1.,.74,.20),.6));o=bpy.data.objects.new('sl',me);lib.S.collection.objects.link(o);o.parent=e;box((0,-.03,.02),(.34,.07,.07),mat('pzc',(.86,.55,.22),.9),e,.02);sph((0,-.18,.04),(.05,.05,.015),mat('pzr',(.80,.10,.05),.6),e,seg=14);return e
def pizza_():
    H=Home('night');[(box((0,0,0),(0.01,.01,.01),WHITE_m(),None,0))];desk(0,-.55);pizzabox((0,-.55,Z+.65));h=hero((-.62,.25,Z),.15);p=smith((.62,.3,Z),-.15);slice_(p);pl=Pill(p,'what is this\nbeautiful circle',q=.115,z=2.10);pl.e.location.x=-.42;pl.e.rotation_euler[2]=.15;c=S_(((.4,-4.0,1.9),(0,.1,1.5)),((.1,-3.3,1.8),(0,.1,1.52)),27)
    def u(k,t,T): h.pose((1.2,-.1),(1.0,.3));h.face('joy',0);h.h.rotation_euler=(0,0,.5);stiff(p,T);p.arm[0].rotation_euler=(-1.75,0,.15);p.face('shock' if k<.5 else 'joy',0,1,'open',1.2);p.look(-.2,-.8);pl.pop(t-.3);c(k,T)
    return u
def WHITE_m(): return mat('ktwb',(.95,.95,.92),.5)
def everyday():
    H=Home('day');sofa(.05,.5);h=hero((-.50,.20,Z));p=smith((.60,.20,Z));slice_(p,1);slice_(h,0);pl=Pill(p,'what is\na crush',q=.115,z=1.80);pl.e.location.x=-.40;pl.e.location.y=-.35;c=S_(((.2,-3.9,1.5),(.05,.3,1.5)),((.05,-3.4,1.5),(.05,.3,1.5)),27)
    def u(k,t,T):
        for q,w in((h,0),(p,1)): q.sit((1.0+.6*(1-w),.0),(1.0+.6*w,.0),(-.05,.12*sin(T*7+w),0));q.r.location.z=Z+.36+.05*abs(sin(T*7+w));q.face('joy',.3*abs(sin(T*9+w)))
        c(k,T)
    return u
def _sofa(a,b,act,l=27,smith_=False):
    H=Home('night');d=Dim(.22);d(0);sofa(.05,.5);h=hero((.05,.25,Z));light((.3,-2.4,2.4),(0,.3,1.2),20,.5,(.60,.74,1));c=S_(a,b,l)
    def u(k,t,T): h.sit((.5,.05),(.5,.05),(.25,.18,0));h.r.location.z=Z+.36;act(h,k,t,T);c(k,T)
    return u
def asleep_(): return _sofa(((.6,-3.8,1.6),(.05,.3,1.45)),((.3,-3.2,1.5),(.05,.3,1.45)),lambda h,k,t,T:(h.face('happy',0,1,'shut'),h.t.scale.__setattr__('z',1+.02*sin(T*3))))
def eyes_():
    def a(h,k,t,T): q=ease((k-.35)/.12);h.h.rotation_euler=(.25-.35*q,.18*(1-q),0);h.face('shock' if q>.5 else 'neutral',0,.02+.98*q,None if q>.5 else 'shut')
    return _sofa(((.1,-1.9,1.55),(.05,.2,1.62)),((.05,-1.1,1.6),(.05,.2,1.66)),a,28)
def _loom(a,b,txt,act,l=26):
    H=Home('night');d=Dim(.20);d(0);p=smith((.05,.3,Z));pl=Pill(p,txt,q=.155,z=2.10);light((0,-1.3,.5),(.05,.3,1.7),26,.4,(.55,.72,1));sb=mat('chs',(1.,.72,.10),.5);e=emp((0,-.08,-.62),p.arm[1]);o=box((0,-.18,0),(.30,.30,.22),sb,e,.02);[sph((.15*x,-.18+.09*y,.04*z),.045,mat('chh',(.80,.48,.04),.7),e,seg=12) for x,y,z in((1,.6,1),(1,-.7,-.8),(-1,.2,0),(.3,-1.6,.5))];c=S_(a,b,l)
    def u(k,t,T): stiff(p,T,.5);p.arm[1].rotation_euler=(0,0,0);p.t.rotation_euler=(.10,0,0);p.look(0,-.5);act(p,pl,e,k,t,T);c(k,T)
    return u
def there_():
    def a(p,pl,e,k,t,T): e.scale=(.001,)*3;pl.set('|' if int(T*4)%2 else ' ')
    return _loom(((.1,-2.4,.7),(.05,.3,1.5)),((.05,-2.5,.7),(.05,.3,1.75)),'do humans taste\nbetter with cheese',a)
def cheese():
    def a(p,pl,e,k,t,T): pl.type(t/1.5);q=ease((k-.62)/.12);p.arm[1].rotation_euler=(-1.5*q,0,-.2);grin(p,.5+.5*q);p.h.rotation_euler=(.1,.2*q,0)
    return _loom(((.05,-2.6,.75),(.05,.3,1.75)),((.05,-2.9,.9),(.05,.3,1.72)),'do humans taste\nbetter with cheese',a)
def careful():
    s=Street('day',cars=False,people=4);h=hero((0,0,0));e=emp((0,0,0));pl=Pill(h,'your crush ?\nreally ?',q=.19);n=_t26();c=S_(((.3,-4.0,1.4),(0,0,1.85)),((.1,-3.3,1.5),(0,0,1.85)),27)
    def u(k,t,T): s(T);h.pose((.15,.12),(.15,.12));h.arm[1].rotation_euler=(-1.45*ease((k-.35)/.15),0,-.42);h.face('neutral',0,1);c(k,T);q=ease((t-n)/.75);cm=lib.S.camera;cm.location.z+=7*q*q;cm.rotation_euler.rotate_axis('X',.45*q)
    return u
def _t26():
    import json
    try: J=json.load(open(D+'/out/search/time.json'))['lines'][30]['w'];return J[7][1]-J[0][1]
    except Exception: return 2.
