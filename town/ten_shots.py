"""shots of "ten" """
from door_shots import *
import door_shots as DS
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'goesout'),(0,8,'dark10'),(1,0,'comeback'),(1,7,'onemore'),(2,0,'nobody'),(3,0,'always'),(4,0,'sofa1'),(4,6,'pete1'),(5,0,'unclepete'),(6,0,'nouncle'),(7,0,'klass'),(7,11,'blink'),(8,0,'gregs'),(9,0,'greg1'),(10,0,'greg2'),(11,0,'awake'),(11,6,'torch'),(12,0,'count'),(13,0,'saw'),(13,4,'hundreds'),(13,7,'waiting'),(14,0,'ranhome'),(14,6,'photo0'),(15,0,'photo1'),(16,0,'photo2'),(16,9,'right_'),(17,0,'again'),(18,0,'photo3'),(18,6,'gap'),(19,0,'where'),(20,0,'howlong'),(21,0,'honey'),(21,2,'honey2'),(22,0,'three_'),(23,0,'last')]
class Dim:
    """switches all lamps, windows and the sky of a scene: d(1) on, d(0) out (moonlight stays)"""
    def __init__(s,low=.10):
        s.low=low;s.v=1;s.L=[(o.data,o.data.energy) for o in lib.S.objects if o.type=='LIGHT'];s.M=[]
        for m in bpy.data.materials:
            if m.use_nodes and m.name[:3] not in('thw','phe'):
                b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None)
                if b and b.inputs['Emission Strength'].default_value>.3: s.M.append((b.inputs['Emission Strength'],b.inputs['Emission Strength'].default_value))
        s.B=[(n.inputs[1],n.inputs[1].default_value) for n in lib.S.world.node_tree.nodes if n.type=='BACKGROUND']
    def __call__(s,v):
        if v==s.v: return
        s.v=v
        for l,e in s.L: l.energy=e*(s.low+(1-s.low)*v)
        for i,e in s.M: i.default_value=e*v
        for i,e in s.B: i.default_value=e*(.34+.66*v)
def pete(loc,rz=0): return P2(loc,rz,1.08,skin=(.72,.68,.66),top=(.24,.22,.26),coat=(.12,.11,.15),tie=(.45,.05,.08),pants=(.10,.10,.13),shoes=(.02,.02,.03),hair=(.03,.03,.04),cut='side',beard=None,hat='top')
def newgirl(loc,rz=0): return P2(loc,rz,.92,skin=(.80,.74,.74),top=(.16,.17,.24),skirt=(.10,.10,.15),pants=(.85,.85,.85),shoes=(.02,.02,.03),hair=(.015,.013,.02),cut='bob',girl=False)
def stare(p,T=0,g=.0): p.pose((.08,.08),(.08,.08));p.face('happy',0,1,'open',1.12);grin(p,g)
def flick(t,a): return 0 if t<a else (1 if t>a+.16 or int((t-a)*40)%2==0 else 0)
def open_():
    s=Street('night',cars=True,people=8);c=S_(((2.5,-34,17),(0,20,5)),((.6,-22,8),(0,12,4.5)),24)
    def u(k,t,T): s(T);c(ease(k),T)
    return u
def goesout():
    s=Street('night',cars=True,people=6);d=Dim();c=S_(((-.5,-20,5.5),(0,16,6)),((-.2,-17,4.8),(0,16,6)),24)
    def u(k,t,T): s(T);d(0 if t>.10 else 1);c(k,T)
    return u
def dark10():
    s=Street('night',cars=False);d=Dim();s.hands[1].rotation_euler[1]=0;c=S_(((1.,41,9),(0,58,13.8)),((.4,45,10.5),(0,58,14.0)),30)
    def u(k,t,T): d(0);s.hands[1].rotation_euler[1]=.105*int(T*4);c(k,T)
    return u
def comeback():
    s=Street('night',cars=False);X=[one_(i,(x,0,0),r) for i,x,r in((0,-1.95,.15),(3,-.98,.05),(4,.98,-.05),(6,1.95,-.15))];n=pete((0,.05,0));d=Dim(.05);c=S_(((0,-6.4,1.4),(0,0,1.9)),((0,-5.2,1.4),(0,0,1.75)),26)
    def u(k,t,T):
        v=1 if t<.35 else flick(t,1.05);d(v);n.r.scale=(1.08,)*3 if t>.9 else (.001,)*3;stare(n);[(p.pose((.1,.12),(.1,.12)),p.face('happy' if t<.35 else 'neutral',0,p.idle(T))) for p in X];c(k,T)
    return u
def onemore():
    s=Street('night',cars=False);X=[one_(i,(x,.1,0),r) for i,x,r in((3,-1.05,.05),(4,1.05,-.05))];n=pete((0,.0,0));c=S_(((.1,-3.2,1.55),(0,0,1.75)),((.05,-2.2,1.65),(0,0,1.75)),28)
    def u(k,t,T): stare(n,T,.5*ease(k));[p.face('happy',0,p.idle(T)) for p in X];c(k,T)
    return u
def nobody():
    s=Street('day',cars=True,people=6);n=pete((.05,1.2,0));h=hero((-.2,-1,0),0);X=[one_(1,(-1.6,.4,0),.3),one_(7,(1.5,.3,0),-.3)];c=S_(((.4,-5.4,1.4),(0,0,1.9)),((.1,-4.6,1.4),(0,0,1.85)),26)
    def u(k,t,T): s(T);q=ease((k-.35)/.2);[(p.pose((.7*q,.5*q),(.7*q,.5*q),head=(0,.15*q,0)),p.face('happy',0,1)) for p in X];stare(n);h.pose((.2,.15),(.2,.15),head=(0,0,.5*sin(T*3)));h.face('shock',0);c(k,T)
    return u
def always():
    s=Street('day',cars=True);g=gramps((-.45,-.4,0),.15);n=pete((.62,.1,0),0);c=S_(((0,-3.9,1.4),(.05,0,1.75)),((.1,-3.0,1.5),(.08,0,1.72)),27)
    def u(k,t,T): s(T);g.pose((.2,.15),(.9,.5),head=(0,.05,0));say(g,'G',T,'happy');stare(n,T,.3*k);c(k,T)
    return u
def sofa1():
    H=Home();d=Dim(.05);sofa(.25,.45);n=pete((.25,.30,Z));h=hero((-.95,-1.6,Z),pi-.5);c=S_(((-1.35,-4.3,1.7),(.0,.6,1.45)),((-1.1,-3.9,1.6),(.1,.6,1.45)),26)
    def u(k,t,T): d(flick(t,.45));n.sit((1.2,.0),(1.2,.0));n.r.location.z=Z+.36;n.face('happy',0,1,'open',1.1);h.pose((.2,.2),(.2,.2),z=.12*max(0,1-abs(t-.7)/.12));c(k,T)
    return u
def pete1():
    H=Home();sofa(.25,.45);n=pete((.25,.30,Z));c=S_(((.4,-2.7,1.5),(.25,.4,1.55)),((.28,-1.9,1.6),(.25,.4,1.62)),27)
    def u(k,t,T): n.sit((1.2,.0),(1.2,.0),(0,.18*ease(k*1.5),0));n.r.location.z=Z+.36;n.face('happy',0,1,'open',1.12);grin(n,.35);c(k,T)
    return u
def unclepete():
    H=Home('day');n=pete((.75,.5,Z),-.1);m=mama((-.35,.35,Z),.2);c=S_(((.0,-3.9,1.4),(.15,.4,1.45)),((.15,-3.1,1.45),(.15,.4,1.5)),27)
    def u(k,t,T): m.pose((.2,.15),(.6,.9),head=(0,.08*sin(T*4),0));say(m,'M',T,'happy');stare(n,T,.25);c(k,T)
    return u
def nouncle():
    H=Home('day');h=hero((0,-.6,Z),0);n=pete((1.05,1.1,Z),-.2);c=S_(((.2,-3.4,1.2),(0,-.4,1.5)),((.05,-2.6,1.25),(0,-.5,1.55)),25)
    def u(k,t,T): h.pose((.5,1.3+.15*sin(T*30)),(.5,1.3),head=(-.05,0,.05*sin(T*35)));say(h,'K',T,'angry');stare(n);c(k,T);shk(.3*tk('K',T)*sin(T*55))
    return u
def desk(x,y): e=emp((x,y,Z));w=mat('sbd2',(.55,.29,.13),.6);box((0,0,.62),(.95,.5,.06),w,e,.02);[box((.40*a,.18*b,.30),(.06,.06,.6),mat('lp2',(.03,.05,.07),.4),e,.01) for a in(-1,1) for b in(-1,1)];return e
def klass():
    H=Home('day',door=False);[setattr(o,'hide_render',True) for o in H.clock.children_recursive];b=box((-.75,2.33,1.65),(2.5,.06,1.25),mat('bb2',(.05,.22,.14),.9),None,.02);word('SCHOOL',(-.75,2.28,1.95),.32,mat('chk',(.92,.94,.90),.9));word('2 + 2 = 5',(-.75,2.28,1.45),.26,mat('chk'))
    X=[one_(4,(-1.35,.9,Z)),newgirl((0,.9,Z)),rosie_((1.35,.9,Z)),hero((-.72,-.7,Z),0)];[desk(p.x0.x,p.x0.y-.55) for p in X];c=S_(((.8,-4.7,1.9),(0,.3,1.25)),((.4,-4.1,1.8),(0,.3,1.25)),26)
    def u(k,t,T):
        for i,p in enumerate(X):
            if i==1: p.sit((1.2,.0),(1.2,.0));p.face('happy',0,1,'open',1.12)
            else: p.sit((1.2,.0),(1.2,.0),(0,0,.12*sin(T*2+i)));p.face('happy' if i<3 else 'shock',0,p.idle(T*1.7))
            p.r.location.z=Z+.30
        X[3].h.rotation_euler[2]=-1.2*ease((k-.4)/.3);c(k,T)
    return u
def rosie_(loc,rz=0): return P2(loc,rz,.86,skin=(.48,.25,.14),top=(1,.42,.62),skirt=(1,.42,.62),pants=(.48,.25,.14),shoes=(.98,.95,.95),hair=(.04,.025,.02),cut='pony',girl=True)
def blink():
    H=Home('day',door=False);n=newgirl((0,.9,Z));desk(0,.35);c=S_(((0,-2.3,1.35),(0,.9,1.42)),((0,-.75,1.45),(0,.9,1.50)),27)
    def u(k,t,T): n.sit((1.2,.0),(1.2,.0),(0,.22*ease(k),0));n.r.location.z=Z+.30;n.face('happy',0,1,'open',1.15+.15*k);grin(n,.3*k);c(k,T)
    return u
def gregs():
    s=Street('day',cars=False,people=4);a=gregg((-.62,0,0),.1);b=gregg((.62,0,0),-.1);h=hero((0,1.5,0));c=S_(((.6,-5.6,1.3),(0,0,1.9)),((.1,-4.4,1.4),(0,0,1.8)),26)
    def u(k,t,T): s(T);q=ease((k-.45)/.2);a.pose((.2,.15),(.2,.15),head=(0,0,.85*q));b.pose((.2,.15),(.2,.15),head=(0,0,-.85*q));[p.face('shock' if q>.5 else 'happy',0) for p in(a,b)];h.face('shock',0);c(k,T)
    return u
def _greg(d,w):
    s=Street('day',cars=False);a=gregg((-.62,0,0),.45);b=gregg((.62,0,0),-.45);p=a if d<0 else b;o=b if d<0 else a;c=S_(((.5*d,-3.8,1.4),(.15*d,0,1.7)),((.3*d,-3.1,1.45),(.2*d,0,1.68)),27)
    def u(k,t,T):
        s(T);p.pose((.2,.2),(.2,.2));p.arm[1 if d<0 else 0].rotation_euler=(-1.5-.12*sin(T*20),0,-.25*d);say(p,'R',T,'angry');o.pose((.4,.3),(.4,.3),head=(0,0,.3*d));o.face('angry',0);c(k,T);shk(.2*tk('R',T)*sin(T*50))
    return u
def greg1(): return _greg(-1,0)
def greg2(): return _greg(1,0)
def torch_(p,on=True):
    e=emp((0,-.02,-.58),p.arm[1]);cyl((0,-.15,0),.055,.34,mat('lp2',(.03,.05,.07),.4),e,(pi/2,0,0),16);cyl((0,-.36,0),.09,.10,mat('red',(.9,.05,.04),.5),e,(pi/2,0,0),16);cyl((0,-.42,0),.075,.02,mat('phe',(1,.95,.75),.3,emit=14 if on else 0),e,(pi/2,0,0),16);return e
def awake():
    H=Home();sofa(.35,.55);h=hero((.35,.35,Z));torch_(h,False);c=S_(((-.9,-4.0,1.7),(.2,.6,1.4)),((-.2,-3.0,1.5),(.3,.6,1.42)),27);e=mat('eyb',(.45,.20,.35),.8);[sph((.135*d,.002,-.045),(.050,.008,.018),e,h.f,seg=14) for d in(-1,1)]
    def u(k,t,T): h.sit((1.0,.0),(1.2,-.1),(.05,.03*sin(T*2),0));h.r.location.z=Z+.36;h.face('neutral',0,1,'open',1.18);h.look(sin(T*2.4));c(k,T)
    return u
def torch():
    H=Home();d=Dim(.04);h=hero((0,-.8,Z));tl=light((0,-1.25,.95),(0,-.95,1.75),14,.10,(1,.94,.75),'SPOT',1.3);c=S_(((.15,-3.1,1.3),(0,-.8,1.55)),((.05,-2.5,1.35),(0,-.8,1.55)),28);torch_(h)
    def u(k,t,T): d(0);h.pose((.2,.1),(1.0,-.45),head=(.05,0,0));h.arm[1].rotation_euler=(-1.0,0,-.55);tl.data.energy=0 if t<.25 else 30;h.face('neutral',0,1,'open',1.1);h.look(sin(T*3));c(k,T)
    return u
def _t(l,w):
    try: J=json.load(open(D+'/out/ten/time.json'))['lines'][l];return J['w'][w][1]-max(0,J['w'][0][1]-.10)
    except Exception: return 1.
def count():
    s=Street('night',cars=False,bunt=False);d=Dim(.06);h=hero((0,-6,0),pi);torch_(h,False);a=_t(12,2)+.42;c=S_(((.5,-10.6,1.4),(0,4,4.2)),((.3,-9.4,1.3),(0,4,4.0)),25)
    def u(k,t,T): d(1 if t<a else 0);h.pose((.25,.2),(1.3,.05),head=(0,0,.4*sin(T*2)));c(k,T)
    return u
def shades(n=150,y0=2.5,y1=34,seed=4,x=2.6):
    """a crowd of the black people, one joined mesh placed many times"""
    def mk(q):
        p=thing((0,0,0),0,1.0);p.r.scale=(1,)*3;p.pose((.05,.06),(.05,.06),head=(0,.22*q,0))
        for l in list(p.obj.values()):
            for o in l:
                if max(o.scale)<.001: bpy.data.objects.remove(o)
        bpy.context.view_layer.update();return p
    M=[]
    for q in(-1,0,1):
        a=set(lib.S.collection.objects);p=mk(q);N=[o for o in lib.S.collection.objects if o not in a and o.type in('MESH','CURVE')];bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in N];bpy.context.view_layer.objects.active=N[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.view_layer.objects.active;bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM');bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);M.append(o.data);bpy.data.objects.remove(o)
    r=random.Random(seed);O=[]
    for i in range(n): y=y0+(y1-y0)*(i/n)**1.15;o=put(M[i%3],r.uniform(-x,x)*(1 if i%5 else 1.7),y,.02);z=r.uniform(.95,1.55);o.scale=(r.uniform(.85,1.),1,z);O.append(o)
    return O
def saw():
    s=Street('night',cars=False,park=False,bunt=False);O=shades(140);d=Dim(.06);d(0);h=hero((0,-3.2,0),pi);torch_(h);tl=light((.35,-3.4,1.4),(0,8,1.4),0,.12,(1,.95,.78),'SPOT',.75);c=S_(((.75,-6.4,1.4),(0,5,2.4)),((.6,-5.9,1.4),(0,5,2.5)),25)
    def u(k,t,T): on=t>.22;tl.data.energy=1500 if on else 0;h.pose((.2,.2),(1.5,.0),z=.10*max(0,1-abs(t-.34)/.10));[setattr(o,'hide_render',not on) for o in O];c(k,T)
    return u
def hundreds():
    s=Street('night',cars=False,park=False,bunt=False);O=shades(230,-2,46,5,2.9);d=Dim(.16);d(0);h=hero((0,-5.4,0),pi);torch_(h);light((0,-5.5,1.6),(0,8,1.2),1800,.12,(1,.95,.78),'SPOT',.9);c=S_(((0,-9.5,2.6),(0,10,1.6)),((0,-12.5,8.0),(0,12,1.0)),25)
    def u(k,t,T): h.pose((.2,.2),(1.5,.0));c(ease(k),T)
    return u
def waiting():
    s=Street('night',cars=False,park=False,bunt=False);O=shades(120,3.2,30,6);d=Dim(.06);d(0);light((.2,-3.0,1.6),(0,6,1.7),900,.12,(1,.95,.78),'SPOT',.9);p=thing((0,1.6,0),0,1.12);c=S_(((0,-3.6,1.4),(0,3,2.0)),((0,-.9,1.7),(0,3,2.0)),26)
    def u(k,t,T): p.pose((.05,.06),(.05,.06),head=(0,.45*ease((k-.5)/.3),0));c(k,T)
    return u
def ranhome():
    s=Street('night',cars=False,park=False,bunt=False);O=shades(60,5,30,6);h=hero((0,0,0));c0=S_(((.7,-4.6,.8),(0,3,2.4)),((.3,-4.2,.8),(0,3,2.5)),25)
    def u(k,t,T): y=4-8*t;h.r.location.y=y;run(h,T,3.4,1.1);h.face('shock',.8);c0(k,T);lib.S.camera.location.y+=y
    return u
def photo(gap=False,greg1=True):
    """framed summer photo made of flat figures. The place where Captain should be stays empty"""
    e=emp((0,0,1.5));w=mat('sbd',(.42,.21,.09),.6);box((0,.03,0),(2.5,.06,1.9),w,e,.03);box((0,-.005,0),(2.24,.02,1.64),mat('phsk',(.42,.74,.95),.9),e,0);box((0,-.02,-.56),(2.24,.012,.52),mat('phsa',(.95,.82,.55),.9),e,0);box((0,-.018,-.22),(2.24,.010,.20),mat('phse',(.10,.45,.72),.9),e,0);cyl((.85,-.02,.58),.16,.012,mat('phsu',(1,.85,.30),.9),e,(pi/2,0,0),30)
    for x,mk in((-.76,gramps),(-.32,mama),(.78,gregg)): p=mk((0,0,0));p.r.parent=e;p.r.location=(x,-.05,-.72);p.r.scale=(.52,.05,.52);p.pose((.0,.12),(.0,.12));p.face('joy',0,1,'open')
    return e
def _photo(a,b,l=28,tilt=0,extra=None):
    H=Home();e=photo();e.location=(0,-1.0,1.5);light((0,-3.2,2.5),(0,-1,1.5),34,1.,(1,.92,.8));c=S_(a,b,l)
    def u(k,t,T): e.rotation_euler=(0,.02*sin(T*1.7),0);c(k,T)
    return u
def photo0(): return _photo(((.5,-6.,1.9),(0,-1,1.5)),((.2,-4.9,1.6),(0,-1,1.5)))
def photo1(): return _photo(((-.1,-4.5,1.5),(0,-1,1.45)),((.05,-3.9,1.5),(0,-1,1.45)))
def photo2(): return _photo(((-.75,-2.6,1.45),(-.70,-1,1.42)),((.75,-2.6,1.45),(.72,-1,1.42)))
def photo3(): return _photo(((-.80,-2.5,1.45),(-.76,-1,1.40)),((-.30,-2.5,1.45),(-.30,-1,1.40)))
def gap(): return _photo(((-.05,-3.1,1.45),(.05,-1,1.42)),((.22,-2.6,1.4),(.22,-1,1.34)))
def right_():
    H=Home();h=hero((0,-.6,Z),0);c=S_(((.2,-4.,1.4),(0,-.4,1.6)),((.1,-3.3,1.4),(0,-.4,1.6)),27)
    def u(k,t,T): b=abs(sin(T*8));h.pose((.2,2.3+.3*b),(.2,2.3+.3*b),z=.14*b);say(h,'K',T,'joy','open');c(k,T)
    return u
def again():
    H=Home();h=hero((0,-.6,Z),0);e=photo();e.scale=(.34,)*3;e.location=(0,-1.32,1.02);e.rotation_euler=(-.35,0,pi);c=S_(((.2,-3.5,1.6),(0,-.6,1.5)),((.05,-2.5,1.65),(0,-.6,1.55)),28)
    def u(k,t,T): h.pose((1.25,-.12),(1.25,-.12),head=(.16,0,0));h.face('happy' if k<.4 else 'neutral' if k<.7 else 'shock',0,1,'open',1.+.1*k);h.look(0,-1);c(k,T)
    return u
def where():
    H=Home();h=hero((0,-.6,Z),0);X=[pete((-1.3,1.3,Z),.25),newgirl((1.25,1.2,Z),-.25)];c=S_(((0,-3.3,1.45),(0,-.4,1.55)),((0,-1.75,1.58),(0,-.4,1.62)),27)
    def u(k,t,T): h.pose((.12,.1),(.12,.1));h.face('shock',0,1,'open',1.1+.15*k);[stare(p,T,.4*k) for p in X];c(k,T);lib.S.camera.data.lens=27+7*k
    return u
def howlong():
    H=Home();h=hero((-.85,-1.0,Z),pi-.5);m=mama((.45,.7,Z),-.2);c=S_(((.15,-4.2,1.6),(-.05,.4,1.45)),((.2,-3.6,1.55),(.0,.4,1.5)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(-.06,0,0));m.pose((.15,.12),(.15,.12));m.face('happy',0,m.idle(T),'open');c(k,T)
    return u
def honey():
    H=Home();m=mama((.1,.8,Z),0);c=S_(((.1,-2.4,1.3),(.1,.8,1.5)),((.1,-1.7,1.35),(.1,.8,1.55)),27)
    def u(k,t,T): m.pose((.15,.12),(.15,.12),head=(0,.18*k,0));say(m,'M',T,'happy','open');c(k,T)
    return u
def honey2():
    H=Home();m=mama((0,.6,Z),0);X=[pete((-1.05,1.0,Z),.12),newgirl((1.0,.9,Z),-.12),gregg((-.62,1.6,Z),.1),gregg((.62,1.6,Z),-.1)];d=Dim(.04);c=S_(((0,-3.6,1.35),(0,.6,1.5)),((0,-1.9,1.45),(0,.6,1.55)),25)
    def u(k,t,T):
        m.pose((.12,.1),(.12,.1),head=(0,.30*ease(k),0));say(m,'M',T,'happy','open')
        if tk('M',T)<.1: grin(m,.8*ease(k))
        [(stare(p,T,.7*ease((k-.3)/.5)),setattr(p.h,'rotation_euler',(0,.30*ease((k-.3)/.4),0))) for p in X];d(0 if k>.62 and int(t*17)%5==0 else 1);c(k,T)
    return u
def three_():
    s=Street('night',cars=False,people=0);d=Dim(.06);X=[one_(i,(x,y,0),0) for i,x,y in((0,-1.6,0),(3,1.5,.6),(6,-.5,2.),(5,1.,3.),(1,-1.9,3.4))];c=S_(((.5,-7.5,2.0),(0,2,2.8)),((.2,-6.4,1.7),(0,2,2.6)),25)
    def u(k,t,T): d(0 if int(t*13)%6==0 else 1);[(p.pose((.1,.1),(.1,.1),head=(0,0,.4*sin(T*2+i))),p.face('neutral',0)) for i,p in enumerate(X)];c(k,T)
    return u
def last():
    H=Home();d=Dim(.02);h=hero((0,-.8,Z),0);a=_t(23,5)+.42;w=mat('thw',(1,.97,.88),.5,emit=6);G=[sph((.135*q,-.012,.035),(.048,.02,.066),w,h.f,seg=18) for q in(-1,1)]+[tube([(-.20,-.012,-.05),(-.12,-.016,-.125),(0,-.018,-.145),(.12,-.016,-.125),(.20,-.012,-.05)],.016,w,h.f)];c=S_(((0,-3.5,1.4),(0,-.8,1.55)),((0,-2.6,1.45),(0,-.8,1.58)),28)
    def u(k,t,T): off=t>a;d(0 if off else 1);[setattr(o,'hide_render',not off) for o in G];h.pose((.12,.1),(.12,.1),head=(0,.22*off,0));say(h,'K',T,'neutral','open');c(k,T)
    return u
