"""shots of "deed" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from six_shots import h67,big67
from name_shots import duck,qk,lakeset
from black_shots import cat
from future_shots import kitchen,hugpair
KEEP=('bob', 'again', 'stops', 'hospital')
STILL=('just1', 'mirror', 'bob')
SH=[(0,0,'open_'),(1,0,'number'),(2,0,'nice'),(3,0,'bob'),(4,0,'bob2'),(5,0,'greg1'),(6,0,'greg2'),(7,0,'onlyone'),(7,8,'just1'),(8,0,'please'),(9,0,'fine_'),(10,0,'scared'),(10,4,'follow'),(11,0,'cats'),(11,4,'bikes'),(11,8,'helped'),(12,0,'hundred'),(13,0,'why'),(14,0,'sawit'),(15,0,'gaves'),(15,5,'hospital'),(16,0,'oldman'),(17,0,'mirror'),(18,0,'never'),(19,0,'told'),(19,4,'nightcame'),(20,0,'told2'),(21,0,'gave1'),(22,0,'upup'),(23,0,'stops'),(24,0,'six7'),(25,0,'again'),(26,0,'grandpa_')]
class Num:
    """glowing number with a little heart; follows a person"""
    def __init__(s,v,p=None,h=.62,k=1.,c=(.10,.80,.22)):
        s.e=emp((0,0,0));s.p=p;s.h=h;s.k=k;s.m=mat('num%.2f'%c[0],c,.5,emit=.45);s.b=mat('numb',(.05,.12,.08),.6);s.w={};s.v=None;s.set(v)
    def set(s,v):
        if v==s.v: return
        t='{:,}'.format(v) if isinstance(v,int) else v
        if v not in s.w: a=word(t,(0,0,0),.34,s.m,s.e,ext=.03);a.data.offset=.012;b=word(t,(.02,.04,-.02),.34,s.b,s.e,ext=.02);b.data.offset=.03;s.w[v]=(a,b)
        [[setattr(o,'hide_render',q!=v) for o in x] for q,x in s.w.items()];s.v=v
    def __call__(s,T,pop=1.):
        if s.p: bpy.context.view_layer.update();s.e.location=s.p.h.matrix_world.translation+Vector((0,-.05,(s.h+.03*sin(T*3))*s.p.r.scale.z+.10))
        s.e.scale=(max(.001,s.k*pop),)*3
def star5(v): return v
def open_():
    square();h=captain();X=crowd_();N=[Num(v,p,.72,.8) for v,p in zip((412,8030,2611,95,1204,777),X)];n=Num(365,h,1.0,.95);c=S_(((-.5,-3.7,1.0),(0,0,1.3)),((.1,-4.4,1.35),(0,0,1.4)),35)
    def u(k,t,T): a=back(t/.35);cheer(X,T,'happy',.4);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),0));say(h,'K',T);[q(T) for q in N];n.set(365 if k<.78 else 366);n(T,1+.4*max(0,1-abs(k-.80)*12));c(k,T)
    return u
def number():
    square(ox=1.);h=captain();n=Num(366,h,1.0,1.2);c=S_(((0,-3.6,1.3),(0,0,1.45)),((0,-3.0,1.35),(0,0,1.55)),38)
    def u(k,t,T): h.pose((.2,.3),(.4,2.5*ease(k*3)+.1),head=(-.05,0,0));say(h,'K',T,'happy');h.look(0,.9);n(T,back(k*4));c(k,T)
    return u
def nice():
    square();P1=folk(2,(-.55,0,0),.5);P2=folk(1,(.55,0,0),-.5);X=[folk(0,(-1.2,1.3,0)),folk(5,(1.3,1.4,0)),folk(4,(0,2.,0))];N=[Num(v,p,.72,.75) for v,p in((2611,P1),(8030,P2),(412,X[0]),(1204,X[1]))];F=[]
    for p in(P1,P2): e=emp((0,-.10,-.55),p.arm[1 if p is P1 else 0],(1.2,0,0));cyl((0,0,.12),.015,.35,mat('stem',(.15,.5,.12),.8),e);[sph((.07*cos(i*1.26),.07*sin(i*1.26),.30),.05,mat('ptl',(.95,.30,.50),.7),e,seg=12) for i in range(5)];sph((0,0,.31),.045,mat('yel',(.95,.75,.1),.8),e,seg=12)
    c=S_(((.1,-4.2,1.4),(0,0,1.4)),((0,-3.7,1.4),(0,0,1.42)),38)
    def u(k,t,T): q=bounce(T,1.6);P1.pose((.1,.1),(1.2,.0),lean=(.25*q,0,0));P2.pose((1.2,.0),(.1,.1),lean=(.25*(1-q),0,0));[p.face('joy',.4*bounce(T+i*.3,2.4)) for i,p in enumerate((P1,P2))];cheer(X,T,'joy',.5);[n(T) for n in N];c(k,T)
    return u
def granny(loc=(0,0,0),rz=0,i=0): return P(loc,rz,.88,**dict(dict(skin=(.88,.62,.46),top=((.60,.40,.70),(.35,.60,.65),(.85,.50,.50))[i%3],skirt=((.45,.28,.55),(.22,.42,.48),(.60,.30,.32))[i%3],pants=(.88,.62,.46),shoes=(.2,.15,.15),hair=(.80,.80,.84),cut='bun',glasses=True)))
def bob():
    import gta_shots as G
    st=G.Street('day');b=folk(0,(0,0,0));GG=[granny((0,0,0),0,i) for i in range(3)];c=S_(((.4,-7.0,1.4),(0,0,2.0)),((0,-6.6,1.4),(0,0,2.05)),37)
    def u(k,t,T): st(0);b.walk(T,2.,.5);b.arm[0].rotation_euler=(-2.9,0,0);b.arm[1].rotation_euler=(-2.9,0,0);b.r.location.x=-.9+1.7*k;b.r.rotation_euler=(0,0,.5);b.face('joy',.3,eyes='open');[(setattr(g.r,'location',(b.r.location.x+.05*sin(T*7+i),.0,1.75+.62*i)),g.sit((2.2,-.2),(2.2,-.2),head=(0,.08*sin(T*9+i),0)),g.face('shock',.4)) for i,g in enumerate(GG)];c(k,T)
    return u
def bob2():
    import gta_shots as G
    st=G.Street('day');GG=[granny((-.62+.62*i,.1*i,0),.1-.1*i,i) for i in range(3)];c=S_(((0,-3.4,1.2),(0,0,1.05)),((0,-3.0,1.2),(0,0,1.05)),38);q=[box((0,-.05,-.62),(.30,.12,.24),mat('hbg%d'%i,((.7,.2,.2),(.2,.3,.6),(.3,.5,.2))[i],.6),g.arm[1],.04) for i,g in enumerate(GG)]
    def u(k,t,T): st(0);[(g.pose((.6,-.3),(.3,1.4+.5*sin(T*12+i)),head=(0,.05*sin(T*8+i),0)),g.face('angry',.6*bounce(T+i*.2,3.3))) for i,g in enumerate(GG)];c(k,T)
    return u
def greg1():
    lakeset();g=greg((-.35,0,0),.4);d=duck((.50,-.2,0),-.5,1.1);n=Num(3,g,.72,1.);c=S_(((.1,-3.6,1.2),(0,0,1.15)),((0,-3.2,1.2),(0,0,1.15)),38);e=box((0,-.10,-.58),(.10,.10,.30),mat('brd',(.80,.55,.25),.9),g.arm[1],.04)
    def u(k,t,T): g.pose((.4,.2),(1.0,.0),head=(.10,0,0),lean=(.15,0,0));g.face('happy',0,g.idle(T));g.look(.6,-.8);qk(d,T,float(k>.6));n(T);c(k,T)
    return u
def greg2():
    lakeset();g=greg((0,0,0),0);d=duck((0,0,0),0,.95);n=Num(2,g,1.25,1.);c=S_(((0,-3.6,1.2),(0,0,1.25)),((0,-3.2,1.2),(0,0,1.3)),38)
    def u(k,t,T): q=sin(T*14);g.pose((.6,2.+.4*q),(.6,2.-.4*q),.5*max(0,q),.5*max(0,-q),head=(0,.12*q,0),z=.05*abs(q));g.face('shock',.6);d[0].location=(g.r.location.x+.06*q,-.02,1.52+.05*abs(q));d[0].rotation_euler=(0,.15*q,.4*sin(T*5));qk(d,T,1);n(T);c(k,T)
    return u
def onlyone():
    p=living();h=captain((-.80,-.25,0),.55);n=Num(1,p,.68,1.25,(.95,.10,.05));m=Num(366,h,1.0,.7);c=S_(((-.1,-4.0,1.4),(.05,0,1.35)),((.15,-3.2,1.45),(.25,0,1.5)),38)
    def u(k,t,T): p.sit((.8,.05),(1.2,-.1),head=(.03,.05*sin(T*2),0));p.face('joy',.0,eyes='open');h.pose(head=(-.05,0,0));say(h,'K',T,'neutral' if k<.5 else 'sad');h.look(.7,.7);n(T,back(k*4-.6));m(T);c(k,T)
    return u
def just1():
    p=living();n=Num(1,p,.68,1.25,(.95,.10,.05));c=S_(((.35,-3.0,2.0),(.35,0,1.95)),((.35,-2.0,2.1),(.35,0,2.05)),38)
    def u(k,t,T): p.sit((.8,.05),(.8,.05));p.face('happy',0,p.idle(T));n(T,1+.12*abs(sin(T*5)));c(k,T)
    return u
def please():
    p=living();h=captain((-.62,-.35,0),.6);n=Num(1,p,.68,1.1,(.95,.10,.05));c=S_(((-.2,-3.6,1.3),(-.12,0,1.2)),((-.15,-3.1,1.3),(-.1,0,1.22)),38)
    def u(k,t,T): h.pose((1.2+.15*sin(T*12),-.25),(1.2+.15*sin(T*12),-.25),head=(-.08,.05*sin(T*8),-.1));say(h,'K',T,'sad');h.look(.7,.5);p.sit((.8,.05),(.8,.05),head=(.05,0,.2));p.face('happy',0,p.idle(T));p.look(-.7);n(T);c(k,T)
    return u
def fine_():
    p=living();n=Num(1,p,.68,1.1,(.95,.10,.05));c=S_(((.15,-3.2,1.5),(.30,0,1.40)),((.3,-2.6,1.5),(.34,0,1.45)),38)
    def u(k,t,T): p.sit((.8,.05),(1.2,.1),head=(.03,.04*sin(T*2),.2));say(p,'G',T,'happy');p.look(-.6);n(T);c(k,T)
    return u
def scared():
    square('dusk',ox=.6);h=captain((0,-.1,0));light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((0,-3.0,1.25),(0,0,1.2)),((0,-2.6,1.25),(0,0,1.22)),39)
    def u(k,t,T): h.pose((1.2,-.3),(1.2,-.3),head=(.05,.02*sin(T*30),0));say(h,'K',T,'sad');c(k,T)
    return u
def follow():
    square('day',ox=.6);g=grandpa((.6,1.6,0),pi/2);n=Num(1,g,.68,.9,(.95,.10,.05));b=box((-.85,-.1,.42),(.9,.5,.84),mat('crate',(.60,.36,.15),.85),None,.04);h=captain((-.95,.30,0),1.0);c=S_(((0,-4.6,1.4),(0,0,1.2)),((.1,-4.2,1.4),(.05,0,1.2)),38)
    def u(k,t,T): g.walk(T,1.3,.35);g.r.location.x=-.2+1.2*k;g.face('happy');h.pose((.3,.3),(.3,.3),sq=0,z=-.12+.10*sin(T*4),head=(0,0,0));say(h,'K',T,'neutral');h.look(.8);n(T);c(k,T)
    return u
def deedshot(f,cam=None):
    c=S_(*(cam or (((.1,-4.0,1.3),(0,0,1.15)),((0,-3.6,1.3),(0,0,1.15)))),38);return f,c
def cats():
    square(ox=-.6);g=grandpa((-.35,.1,0),.3);C_=[cat((x,y,0),r_,cc) for x,y,r_,cc in((.45,-.35,-.8,(.92,.91,.88)),(.95,.1,-.9,(.80,.45,.15)),(.15,-.75,-.4,(.30,.28,.30)))];b=emp((0,-.12,-.55),g.arm[1]);sph((0,0,0),(.14,.14,.06),mat('mug0.12',(.12,.45,.70),.35),b);n=Num(1,g,.68,.9,(.95,.10,.05));pl=word('+1',(-.9,.1,1.9),.34,mat('num0.10',(.10,.80,.22),.5,emit=.45),ext=.03);c=S_(((.1,-4.0,1.3),(0,0,1.1)),((0,-3.6,1.3),(0,0,1.12)),38)
    def u(k,t,T): g.pose((.3,.2),(1.0,.1),head=(.10,0,.1),lean=(.10,0,0));g.face('joy',.2);[(setattr(q[1],'rotation_euler',(.2*max(0,sin(T*6+i)),0,.1*sin(T*2+i))),setattr(q[2],'rotation_euler',(0,.5*sin(T*5+i),0))) for i,q in enumerate(C_)];n(T);pl.location.z=1.5+.9*k;pl.scale=(max(.001,back(k*5-.5)),)*3;c(k,T)
    return u
def bike(loc,rz=0):
    e=emp(loc,None,(0,0,rz));m=mat('bik',(.85,.15,.10),.4);k=mat('tyre',(.08,.08,.09),.9);W=[]
    for x in(-.42,.42): w=emp((x,0,.32),e);tor((0,0,0),.29,.04,k,w,(pi/2,0,0));[box((0,0,0),(.55,.015,.015),mat('steel',(.6,.62,.66),.2,1),w,0,(0,i*pi/3,0)) for i in range(3)];W.append(w)
    tube([(-.42,0,.32),(-.12,0,.72),(.30,0,.76),(.42,0,.32)],.03,m,e);tube([(-.12,0,.72),(.02,0,.32),(.30,0,.76)],.03,m,e);tube([(-.42,0,.32),(.02,0,.32)],.03,m,e);box((-.14,0,.84),(.24,.13,.06),mat('ktx',INK),e,.02);tube([(.30,0,.76),(.27,0,.95),(.27,-.22,.97)],.025,k,e);return e,W
def bikes():
    square(ox=1.2);g=grandpa((-.55,.35,0),.6);e,W=bike((.35,-.1,.12),.1);k_=folk(4,(1.0,.6,0),-.4);w=box((0,-.10,-.60),(.05,.05,.34),mat('steel',(.6,.62,.66),.2,1),g.arm[1],.02);n=Num(1,g,.68,.9,(.95,.10,.05));pl=word('+1',(-1.0,.2,1.9),.34,mat('num0.10',(.10,.80,.22),.5,emit=.45),ext=.03);c=S_(((.1,-4.2,1.3),(0,0,1.1)),((0,-3.8,1.3),(0,0,1.12)),38)
    def u(k,t,T): g.pose((.7,-.1),(.9+.2*sin(T*12),-.2),head=(.14,0,.1),lean=(.15,0,0));g.face('happy');[setattr(x,'rotation_euler',(0,T*9,0)) for x in W];k_.pose((.4,2.),(.4,2.));k_.face('joy',.3,eyes='open');n(T);pl.location.z=1.5+.9*k;pl.scale=(max(.001,back(k*5-.5)),)*3;c(k,T)
    return u
def helped():
    square(ox=0);g=grandpa((0,.1,0));X=crowd_(((0,(-.95,.8,0)),(1,(.95,.8,0)),(4,(-.45,1.7,0)),(5,(.55,1.7,0))));Pl=[word('+1',(x,.0,1.9),.30,mat('num0.10',(.10,.80,.22),.5,emit=.45),ext=.03) for x in(-.8,-.3,.35,.85)];B_=[box((0,-.42,.12+.26*i),(.52-.08*i,.34,.25),mat('pk%d'%i,((.85,.25,.15),(.15,.45,.75),(.95,.70,.15))[i],.8),g.t,.03) for i in range(2)];c=S_(((0,-4.0,1.4),(0,0,1.4)),((0,-3.6,1.4),(0,0,1.4)),38)
    def u(k,t,T): g.pose((1.1,-.1),(1.1,-.1),lean=(-.05,.06*sin(T*5),0));g.face('joy',.2,eyes='open');cheer(X,T,'joy',.6);[(setattr(w.location,'z',1.7+1.1*((k*1.3+i*.27)%1)),setattr(w,'scale',(max(.001,sin(pi*((k*1.3+i*.27)%1))),)*3)) for i,w in enumerate(Pl)];c(k,T)
    return u
def hundred():
    square('dusk',ox=.6);g=grandpa((0,0,0));n=Num(1,g,.68,1.2);vals=[1,7,19,34,52,71,88,101];[n.set(v) for v in vals];light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((0,-3.8,1.4),(0,0,1.45)),((0,-3.4,1.4),(0,0,1.5)),38)
    def u(k,t,T): n.set(vals[min(7,int(k*9))]);g.pose((.1,.1),(2.0,-.35),head=(.05,.04*sin(T*2),0));g.face('joy',.0);n(T,1+.08*abs(sin(T*12)));c(k,T)
    return u
def why():
    square('dusk',ox=.6);h=captain((0,-.1,0));q=word('?',(.55,0,1.95),.5,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.03);light((0,-2.,2.),(0,0,1.),26,.5,(1,.85,.65));c=S_(((0,-3.0,1.25),(0,0,1.25)),((0,-2.5,1.25),(0,0,1.27)),39)
    def u(k,t,T): h.pose((.1,.1),(2.2,-.2),head=(0,.14,0));say(h,'K',T,'neutral');h.look(-.6,.5);q.rotation_euler=(pi/2,.25*sin(T*4),0);c(k,T)
    return u
def hosp(win='night'): room((.72,.82,.84),(.62,.66,.68),win=win,key=.85);
def ill(x=.35):
    box((x,.6,.32),(1.1,1.8,.30),mat('ktw',WHITE,.6),None,.05);box((x,1.25,.62),(.85,.35,.28),mat('pil',WHITE,.9),None,.09);r=folk(5,(x,.35,.46),0,top=(.75,.85,.92),skirt=(.75,.85,.92));box((x,-.0,.72),(1.0,.75,.42),mat('hbl',(.45,.70,.82),.9),None,.12);box((x,-.30,.45),(1.14,.05,.6),mat('steel',(.6,.62,.66),.2,1),None,.02);return r
def sawit():
    hosp();dw=mat('ddr',(.45,.24,.12),.7);box((.75,-.9,1.4),(1.7,.10,3.2),dw,None,.02);h=captain((-.42,-1.15,0),.75);light((-.6,-2.6,1.7),(-.3,-1.1,1.1),14,.4,(1,.85,.65));c=S_(((-.2,-4.6,1.35),(-.15,0,1.25)),((-.25,-3.9,1.35),(-.22,0,1.25)),38)
    def u(k,t,T): h.pose((.1,.1),(1.5,.3),lean=(0,-.10*ease(k*3),0),head=(0,0,.15));say(h,'K',T,'shock');h.look(.8);c(k,T)
    return u
def give(p,q,T,k,a,b,D=None):
    pass
def gaves():
    hosp();r=ill();g=grandpa((-.60,.0,0),.6);n=Num(101,g,.68,1.);n.set(51);n.set(1);m=Num(2,r,.72,1.,(.10,.80,.22));m.set(52);m.set(102);B_=[sph((0,0,0),.06,mat('orb',(.35,1,.45),.4,emit=4),None,seg=12) for _ in range(9)];light((-.2,-1.6,1.8),(0,0,1.2),20,.4,(1,.80,.55));c=S_(((-.2,-4.0,1.5),(-.05,0,1.4)),((-.05,-3.5,1.5),(-.05,0,1.42)),38)
    def u(k,t,T):
        r.sit((.5,.05),(.5,.05),head=(.05,0,-.3));r.face('sad' if k<.5 else 'shock',0,r.idle(T));r.look(-.7);g.pose((.2,.1),(1.4,-.1),head=(.08,0,.05));g.face('happy',0,g.idle(T));n.set(101 if k<.35 else 51 if k<.7 else 1);m.set(2 if k<.45 else 52 if k<.8 else 102);n(T);m(T)
        for i,o in enumerate(B_): x=(k*1.6+i/9)%1;o.location=(-.55+.95*x,-.15,2.05+.45*sin(pi*x)-.25*x);o.scale=(.06*sin(pi*x),)*3
        c(k,T)
    return u
def hospital():
    hosp();r=ill(.0);m=Num(102,r,.72,1.2);D=Dust((0,0,.8),50,(.9,.4,1.4),(.45,1,.55),7);c=S_(((0,-3.6,1.5),(0,0,1.45)),((0,-3.0,1.5),(0,0,1.45)),38)
    def u(k,t,T): D(T,1);r.sit((.6,1.2+.4*ease(k*2)),(.6,1.2+.4*ease(k*2)),head=(-.05,.05*sin(T*4),0));r.face('joy',.3,eyes='open');r.tear(T,.5);m(T);c(k,T)
    return u
def oldman():
    pier('dusk');bench();g=grandpa((-.40,.26,.28),.35);o=P((.42,.26,.28),-.35,1.02,skin=(.55,.34,.22),top=(.35,.30,.42),pants=(.2,.2,.26),shoes=(.1,.08,.08),hair=(.75,.75,.78),cut='side',beard=(.80,.80,.82));n=Num(80,g,.68,.9);n.set(1);m=Num(1,o,.72,.9,(.95,.10,.05));m2=Num(80,o,.72,.9);B_=[sph((0,0,0),.05,mat('orb',(.35,1,.45),.4,emit=4),None,seg=12) for _ in range(7)];c=S_(((.2,-4.2,1.4),(0,0,1.25)),((0,-3.7,1.4),(0,0,1.28)),39)
    def u(k,t,T):
        g.sit((.4,.05),(1.2,-.1),head=(0,.03,0));g.face('happy',0,g.idle(T));g.look(.7);o.sit((.4,.05),(.4,.05),head=(.06,0,0));o.face('sad' if k<.5 else 'happy',0,o.idle(T));o.tear(T,.7*(k>.4));o.look(-.7);n.set(80 if k<.5 else 1);n(T);m(T,float(k<.5));m2(T,float(k>=.5))
        for i,b in enumerate(B_): x=(k*1.6+i/7)%1;b.location=(-.35+.75*x,-.0,2.15+.35*sin(pi*x));b.scale=(.05*sin(pi*x),)*3
        c(k,T)
    return u
def mirset():
    room((.40,.42,.62),(.24,.17,.15),low=(.28,.30,.48),win=None,key=.8);box((0,1.90,1.45),(1.6,.10,2.5),mat('mfr',(.80,.55,.18),.35,.6),None,.04);box((0,1.85,1.45),(1.4,.06,2.3),mat('mir',(.55,.68,.80),.6,emit=.12),None,.01);light((0,-1.4,2.2),(0,.6,1.3),34,.5,(1,.80,.55))
def mirror():
    mirset();h=captain((-.5,-.55,0),pi-.15);m=captain((.05,1.35,.12),.0);m.r.scale=(.92,.35,.92);n=Num(24367,None,0,.85);c=S_(((-.1,-3.8,1.6),(0,0,1.5)),((.05,-3.0,1.65),(.05,0,1.6)),38)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(-.05,0,0));h.face();m.pose((.1,.1),(.1,.1),head=(-.05,0,0));m.face('neutral' if k<.6 else 'shock',tk('K',T),m.idle(T));m.look(0,1);n.e.location=(.05,1.1,2.42);n(T,back(k*3-1.2));c(k,T)
    return u
def never():
    mirset();m=captain((0,1.2,.12));m.r.scale=(.95,.35,.95);n=Num(24367,None,0,1.);c=S_(((0,-2.2,1.7),(0,1,1.60)),((0,-1.4,1.7),(0,1,1.65)),38)
    def u(k,t,T): m.pose((.1,.1),(.1,.1),head=(.03,0,0));m.face('cry',tk('K',T),m.idle(T));m.tear(T,ease(k*2));n.e.location=(0,.95,2.38);n(T);c(k,T)
    return u
def told():
    square('dusk',ox=.6);h=captain((0,-.6,.30));box((0,-.6,.15),(.7,.5,.30),mat('crate',(.60,.36,.15),.85),None,.04);X=crowd_(((0,(-.95,.5,0)),(1,(.95,.5,0)),(4,(-.45,1.4,0)),(5,(.5,1.4,0)),(2,(0,2.3,0))));light((0,-2.6,2.),(0,0,1.),36,.6,(1,.85,.65));c=S_(((0,-4.2,1.3),(0,0,1.4)),((0,-3.8,1.3),(0,0,1.4)),38)
    def u(k,t,T): h.pose((.5,1.6+.3*sin(T*8)),(.5,1.6-.3*sin(T*8)));say(h,'K',T,'shock');[(p.pose((.1,.1),(.1,.1)),p.face('shock',0,p.idle(T))) for p in X];c(k,T)
    return u
def nightsq():
    from house_shots import nite,ground,H,CO,RO
    nite(1.);ground((.22,.26,.32));[house(x,y,c,w=w_,lit=True,seed=i) for i,(x,y,c,w_) in enumerate(((0,3.6,(.62,.50,.24),2.3),(-2.6,4.6,(.30,.52,.50),2.),(2.6,4.6,(.55,.28,.24),2.)))]
def nightcame():
    nightsq();X=[folk(0,(-.9,-.4,0),pi-.3),folk(1,(.9,-.4,0),pi+.3),folk(4,(-.3,-.9,0),pi),folk(5,(.4,-1.0,0),pi),greg((-1.4,-1.1,0),pi),mom((1.4,-1.1,0),pi)];C_=[]
    for p in X: e=emp((0,-.12,-.55),p.arm[1],(1.3,0,0));cyl((0,0,.08),.035,.2,mat('cdl',(.92,.88,.75),.6),e);sph((0,0,.23),(.035,.035,.07),mat('fla2',(1,.75,.30),.5,emit=6),e,seg=10)
    L=light((0,-1.4,1.7),(0,1,1.),60,1.2,(1,.68,.32));c=S_(((.2,-6.2,2.),(0,0,1.5)),((0,-5.4,2.1),(0,0,1.6)),37)
    def u(k,t,T): [(p.walk(T+i*.2,1.3,.25),setattr(p.r.location,'y',p.x0.y-.4+.5*k),setattr(p.arm[1],'rotation_euler',(-1.3,0,0)),p.face()) for i,p in enumerate(X)];c(k,T)
    return u
def gave1():
    nightsq();g=grandpa((0,.3,0));X=[folk(0,(-.95,-.2,0),.8),folk(1,(.95,-.2,0),-.8),mom((-1.25,.9,0),.6),folk(6,(1.3,.9,0),-.6)];n=Num(1,g,.68,1.2,(.95,.10,.05));B_=[sph((0,0,0),.05,mat('orb',(.35,1,.45),.4,emit=4),None,seg=12) for _ in range(16)];L=light((0,-1.8,1.9),(0,0,1.2),46,.7,(1,.72,.40));c=S_(((0,-4.2,1.5),(0,0,1.45)),((0,-3.7,1.5),(0,0,1.5)),38)
    def u(k,t,T):
        g.pose((.1,.2),(.1,.2),head=(0,0,.3*sin(T*2)));g.face('shock',0,g.idle(T));[(p.pose((1.4,.0),(1.4,.0)),p.face('happy',0,p.idle(T))) for p in X];n(T)
        for i,b in enumerate(B_): x=(k*1.3+i/16*1.7)%1;s=(-1.0,1.0,-1.25,1.3)[i%4];b.location=(s*(1-x),-.1,1.2+1.35*x+.2*sin(pi*x));b.scale=(.055*sin(pi*x)+.001,)*3
        c(k,T)
    return u
def upup():
    nightsq();g=grandpa((0,.1,0));n=Num(1,g,.68,1.3);V=[1,12,67,140,365,800,1500,2400,3300,4100,4900,5600,6200,6500,6700];[n.set(v) for v in V];X=[folk(0,(-1.0,.8,0),.4),folk(1,(1.0,.8,0),-.4)];D=Dust((0,0,.6),70,(1.,.4,2.),(.45,1,.55),5);light((0,-1.8,1.9),(0,0,1.2),46,.7,(1,.72,.40));c=S_(((0,-3.8,1.2),(0,0,1.5)),((0,-3.2,1.1),(0,0,1.65)),38)
    def u(k,t,T): D(T*1.6,1.3);n.set(V[min(14,int(k*15.5))]);n(T,1.+.10*abs(sin(T*14)));g.pose((.3,.6+.6*k),(.3,.6+.6*k),head=(-.12,0,0));g.face('shock' if k<.6 else 'joy',.2,eyes='open');g.look(0,1);cheer(X,T,'joy',1.);c(k,T)
    return u
def stops():
    nightsq();g=grandpa((0,.1,0));n=Num('6767',g,.68,1.7,(1,.78,.15));h=captain((-.82,-.2,0),.4);light((0,-1.8,1.9),(0,0,1.2),46,.7,(1,.72,.40));c=S_(((0,-3.8,1.4),(0,0,1.6)),((0,-3.0,1.5),(0,0,1.75)),38)
    def u(k,t,T): n(T,1+.25*max(0,1-k*5));g.pose((.1,.1),(.1,.1),head=(-.10,0,0));g.face('shock',0);g.look(0,1);h.pose(head=(-.1,0,0));say(h,'K',T,'shock');h.look(.5,1);c(k,T)
    return u
def six7():
    nightsq();g=grandpa((0,-.1,0));X=[captain((-.80,.2,0)),folk(5,(.80,.2,0)),folk(0,(-1.3,1.1,0)),folk(1,(1.3,1.1,0)),mom((-.4,1.3,0)),greg((.5,1.4,0))];n=Num('6767',g,.68,1.6,(1,.78,.15));f=confetti(80);light((0,-1.8,1.9),(0,0,1.2),50,.7,(1,.72,.40));c=S_(((0,-4.0,1.4),(0,0,1.5)),((0,-3.6,1.4),(0,0,1.5)),38)
    def u(k,t,T): f(T);[(h67(p,T),p.face('joy',.4,eyes='open')) for p in X+[g]];say(g,'G',T,'joy',eyes='open');n(T,1+.1*abs(sin(T*11)));c(k,T)
    return u
def again():
    p=living();n=Num(1,p,.68,1.25,(.95,.10,.05));h=captain((-.80,-.25,0),.55);m=mug(p.arm[1],(0,-.17,-.5));c=S_(((-.1,-4.0,1.4),(.05,0,1.35)),((.05,-3.4,1.45),(.15,0,1.42)),38)
    def u(k,t,T): p.sit((.8,.05),(1.5+.1*sin(T*3),-.1),head=(.03,.05*sin(T*2),.1));p.face('happy',0,p.idle(T),'happy');n(T,back(k*4-1));h.pose((.1,.1),(.1,.1),head=(-.05,0,0));say(h,'K',T,'neutral');h.look(.7,.7);c(k,T)
    return u
def grandpa_():
    p=living();n=Num(1,p,.68,1.1,(.95,.10,.05));h=captain((-.62,-.35,0),.45);c=S_(((-.2,-3.2,1.3),(-.12,0,1.22)),((-.2,-2.7,1.3),(-.14,0,1.24)),38)
    def u(k,t,T): h.pose((.6,1.5+.4*sin(T*16)),(.6,1.5-.4*sin(T*16)),head=(-.12,.06*sin(T*14),0));say(h,'K',T,'angry');p.sit((.8,.05),(.8,1.),head=(0,.10,.15));p.face('joy',.5*bounce(T,3));n(T);c(k,T)
    return u
# ---- meme guests
import memes as MM
told2=MM.dilemma
