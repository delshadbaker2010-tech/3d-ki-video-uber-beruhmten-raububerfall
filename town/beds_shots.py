"""shots of "beds" """
from door_shots import *
from ten_shots import Dim,torch_,rosie_
from timer_shots import bed
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'vanish'),(0,8,'nobody'),(1,0,'shoes'),(2,0,'alone'),(3,0,'bedroom'),(3,5,'twobeds'),(4,0,'three_'),(4,7,'marks'),(5,0,'names'),(6,0,'askmom'),(7,0,'dontknow'),(8,0,'crying'),(8,5,'tear'),(9,0,'underbed'),(9,8,'note1'),(10,0,'note2'),(11,0,'own'),(12,0,'sneak'),(13,0,'asleep'),(13,5,'walker'),(14,0,'lighthouse'),(15,0,'inside'),(15,5,'everybody'),(16,0,'cameback'),(17,0,'lily1'),(18,0,'lily2'),(19,0,'notthis'),(19,7,'run1'),(20,0,'lightbehind'),(20,5,'faster'),(21,0,'sunrise'),(22,0,'hugs'),(22,5,'knew'),(23,0,'but'),(23,4,'third'),(24,0,'whose')]
def lily(loc,rz=0,k=.80): return P2(loc,rz,k,**dict(skin=(.92,.62,.43),top=(.35,.75,.62),skirt=(.35,.75,.62),pants=(.92,.62,.43),shoes=(.95,.93,.90),hair=(.30,.095,.025),cut='pony',girl=True,freckles=True))
def open_():
    s=Street('dusk',cars=False,people=6);c=S_(((-2,-34,16),(0,20,5)),((-.5,-23,7),(0,10,4.6)),24)
    def u(k,t,T): s(T);c(ease(k),T)
    return u
def vanish():
    s=Street('night',cars=False);p=one_(3,(0,0,0),0);X=[one_(0,(-1.6,1.4,0),.2),one_(6,(1.7,1.2,0),-.2)];D=Dust((0,0,.1),80,(.4,.3,1.8),(.70,.85,1.),5);c=S_(((.3,-5.0,1.3),(0,0,1.7)),((.1,-3.9,1.4),(0,0,1.65)),27)
    def u(k,t,T):
        q=ease((k-.35)/.35);p.pose((.6*q+.2,.3+.5*q),(.6*q+.2,.3+.5*q),head=(-.15*q,0,0),z=.35*q);p.face('shock' if k>.2 else 'happy',0);[p.fade(1-ease((k-.30-.10*i)/.22),g) for i,g in enumerate(('legs','torso','arms','head'))];D(T*1.2,2.4*ease(k*4)*(1-ease((k-.9)/.1)));[(x.walk(T,1.4,.0),x.face('happy',0,x.idle(T))) for x in X];c(k,T)
    return u
def nobody():
    s=Street('day',cars=False,people=4);X=[one_(0,(-.95,.1,0),.25),one_(6,(.95,.1,0),-.25)];m=mat('ktwb',(.95,.95,.92),.5);[(box((.14*d,-.7,.11),(.22,.38,.18),mat('shA',(.90,.88,.85),.5),None,.05)) for d in(-1,1)];c=S_(((.2,-5.3,1.3),(0,0,1.75)),((.05,-4.4,1.4),(0,0,1.6)),26)
    def u(k,t,T): s(T);q=ease((k-.35)/.15);[(p.pose((.7*q,.55*q),(.7*q,.55*q),head=(0,.15*q,0)),p.face('neutral',0,p.idle(T)),p.look(0,-1)) for p in X];c(k,T)
    return u
def shoes():
    s=Street('grey',cars=False,park=False);r=random.Random(3);C_=((.90,.10,.08),(.10,.40,.80),(.95,.93,.90),(.98,.70,.10),(.20,.62,.40),(.85,.40,.65),(.12,.12,.15))
    for i in range(16):
        x,y=(0,-1.) if i==0 else (r.uniform(-2.4,2.4),1.+i*1.5);a=r.uniform(-.5,.5) if i else .1;m=mat('sho%d'%(i%7),C_[i%7],.5);e=emp((x,y,0),None,(0,0,a));[(box((.17*d,0,.13),(.27,.44,.20),m,e,.05,(0,0,.1*d)),box((.17*d,-.01,.03),(.28,.46,.06),mat('ktwb',(.95,.95,.92),.5),e,.02,(0,0,.1*d)),box((.17*d,.08,.235),(.17,.20,.02),mat('shn',(.05,.04,.05),.9),e,.01,(0,0,.1*d))) for d in(-1,1)]
    c=S_(((0,-3.2,1.0),(0,2,.7)),((0,-4.6,1.9),(0,6,1.4)),26)
    def u(k,t,T): c(ease(k),T)
    return u
def alone():
    H=Home('day');breakfast();h=hero((-.45,.35,Z));m=mama((.55,.35,Z));c=S_(((.4,-4.4,1.7),(.05,.4,1.35)),((.15,-3.7,1.6),(.05,.4,1.35)),27)
    def u(k,t,T):
        for i,p in enumerate((h,m)): p.sit((1.3+.25*sin(T*6+i*2),.0),(1.3,.0));p.r.location.z=Z+.36;p.face('happy',.2*abs(sin(T*8)) if i==0 else 0,p.idle(T))
        c(k,T)
    return u
def _beds(mood='night',n=2):
    H=Home(mood,door=False,k=.8);bed(-1.45,1.05,(.16,.40,.78));bed(1.45 if n==3 else 1.35,1.05,(.95,.42,.62));tb=mat('tdb',(.55,.32,.14),.95);e=emp((1.45 if n==3 else 1.35,1.62,Z+.72));sph((0,0,.12),.15,tb,e,seg=16);sph((0,-.02,.33),.12,tb,e,seg=16);[sph((.10*d,0,.43),.05,tb,e,seg=12) for d in(-1,1)];[sph((.045*d,-.13,.35),.016,mat('ktx',INK),e,seg=10) for d in(-1,1)];[sph((.15*d,-.05,.14),.06,tb,e,seg=12) for d in(-1,1)]
    if n==3: bed(0,1.05,(.30,.22,.42))
    return H
def bedroom():
    H=_beds();h=hero((-.35,-.9,Z),0);c=S_(((-.6,-3.6,1.5),(-.4,-.3,1.5)),((-.3,-3.1,1.5),(-.3,-.3,1.5)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(0,0,.5*sin(T*2)));h.face('neutral',0,h.idle(T));h.look(sin(T*2));c(k,T)
    return u
def twobeds():
    H=_beds();h=hero((-.10,-.7,Z),pi);c=S_(((.5,-3.4,1.9),(0,.6,1.35)),((0,-4.8,2.0),(0,.8,1.25)),25)
    def u(k,t,T): h.pose((.15,.12),(.15,.12),head=(0,0,.7*sin(t*3)));c(ease(k),T)
    return u
def three_():
    H=Home('day');breakfast();m=mama((.1,.45,Z));w=mat('ktwb',(.95,.95,.92),.5);P_=[]
    for i,x in enumerate((-.62,.0,.62)): e=emp((x,-.78,Z+.79));cyl((0,0,0),.19,.02,w,e);sph((0,0,.05),(.09,.09,.05),mat('egg',(1,.76,.10),.4),e,seg=14);cyl((0,0,.015),.13,.02,w,e);P_.append(e)
    c=S_(((.4,-4.2,2.2),(.05,.0,1.2)),((.1,-3.3,2.1),(.05,-.1,1.15)),27)
    def u(k,t,T): m.pose((1.2,.25+.2*sin(T*5)),(1.2,.25-.2*sin(T*5)),head=(.2,0,.15*sin(T*2)));m.face('happy',0,m.idle(T));m.look(0,-1);[setattr(e,'scale',(max(.001,back((k-.10-.16*i)/.12)),)*3) for i,e in enumerate(P_)];c(k,T)
    return u
def _marks(a,b,l=28):
    H=Home('night',door=False);w=mat('sbd2',(.55,.29,.13),.6);e=emp((-.95,2.26,Z));box((0,0,1.35),(1.5,.06,2.5),mat('mrk',(.94,.88,.74),.9),e,.02);k=mat('ktx',INK);r=mat('mst',(.80,.06,.05),.7);g=mat('mgr',(.10,.50,.42),.7)
    for i,z in enumerate((.85,1.10,1.32,1.55)): box((-.36,-.035,z),(.42,.01,.022),k,e,0);word(str(4+i*2),(-.66,-.04,z),.12,k,e)
    for i,z in enumerate((.62,.86,1.06,1.24)): box((.36,-.035,z),(.42,.01,.022),r,e,0);word(str(2+i*2),(.66,-.04,z),.12,r,e)
    word('CAPTAIN',(-.36,-.04,2.05),.17,k,e);word('LILY',(.36,-.04,2.05),.21,r,e);light((-.9,-.6,2.3),(-.95,2.3,1.5),13,.8,(1,.88,.70));c=S_(a,b,l)
    def u(k,t,T): c(k,T)
    return u
def marks(): return _marks(((-.3,-2.4,1.5),(-.7,2.2,1.5)),((-.8,-1.2,1.6),(-.95,2.2,1.5)))
def names():
    n=_t(5,2)
    f=_marks(((-1.31,.55,1.9),(-1.31,2.2,2.08)),((-1.31,.55,1.9),(-1.31,2.2,2.08)),27)
    def u(k,t,T): f(k,t,T);x=lerp(-1.31,-.59,ease((t-n+.12)/.22));lib.cam((x,.60-.12*k,2.0),(x,2.2,2.12),27)
    return u
def _t(l,w):
    import json
    try: J=json.load(open(D+'/out/beds/time.json'))['lines'][l]['w'];return J[w][1]-J[0][1]+(.08 if J[0][1] else 0)
    except Exception: return .5
def askmom():
    H=Home();h=hero((-.45,-.9,Z),pi-.4);m=mama((.4,.8,Z),pi-.2);c=S_(((-1.0,-3.9,1.5),(.05,.3,1.45)),((-.8,-3.4,1.5),(.05,.3,1.45)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12));q=ease((k-.45)/.3);m.r.rotation_euler[2]=pi-.2-2.9*q;m.face('neutral',0);m.pose((.15,.1),(.15,.1));c(k,T)
    return u
def dontknow():
    H=Home();m=mama((.1,.6,Z),0);c=S_(((.3,-2.6,1.4),(.1,.6,1.5)),((.15,-2.0,1.4),(.1,.6,1.52)),27)
    def u(k,t,T): m.pose((.15,.1),(.15,.1),head=(.04,0,.06*sin(T*3)));say(m,'M',T,'sad','open');m.look(.8*sin(T*2),-.3);c(k,T)
    return u
def crying():
    H=Home();m=mama((.1,.6,Z),0);h=hero((-.85,-.6,Z),pi+.6);c=S_(((-.2,-3.7,1.5),(-.05,.4,1.5)),((-.05,-3.0,1.5),(-.0,.4,1.5)),27)
    def u(k,t,T): m.pose((.2,.1),(.2,.1),head=(.12,0,0));m.face('cry',0,1,'open');m.tear(T,.9);h.pose((.15,.12),(.15,.12));c(k,T)
    return u
def tear():
    H=Home();m=mama((.1,.6,Z),0);c=S_(((.1,-1.7,1.5),(.1,.6,1.56)),((.1,-1.1,1.5),(.1,.6,1.58)),29)
    def u(k,t,T): m.pose((.2,.1),(.2,.1),head=(.08,.08*sin(T),0));m.arm[1].rotation_euler=(-2.05*ease((k-.4)/.3),0,-.62);m.face('cry',0,1,'open');m.tear(T,1.);c(k,T)
    return u
def paper(p=None,loc=(0,0,0),s=1.):
    e=emp(loc,p);e.scale=(s,)*3;box((0,0,0),(1.5,.02,1.8),mat('papr',(.95,.92,.82),.9),e,0);k=mat('ktx',INK);r=mat('mst',(.80,.06,.05),.7);word('FIND HER.',(0,-.02,.55),.27,r,e);word('MIDNIGHT.',(0,-.02,.10),.21,k,e);word('LIGHTHOUSE.',(0,-.02,-.28),.185,k,e);tube([(-.35,-.02,-.66),(-.1,-.02,-.58),(.1,-.02,-.72),(.38,-.02,-.60)],.012,r,e);return e
def underbed():
    H=_beds();d=Dim(.10);d(0);p=paper(None,(1.35,1.15,Z+.03),.26);p.location.z=Z+.17;p.rotation_euler=(-.75,0,.2);h=hero((1.30,-.75,Z),pi);tl=light((1.3,-1.2,.42),(1.35,1.3,.22),40,.08,(1,.93,.72),'SPOT',.9);c=S_(((1.0,-1.9,.50),(1.33,1.0,.34)),((1.28,-.35,.26),(1.35,1.2,.26)),25);[setattr(o,'hide_render',True) for l in h.obj.values() for o in l]
    def u(k,t,T): tl.data.energy=34;tl.rotation_euler.rotate_axis('Y',0);c(k,T)
    return u
def note1():
    H=_beds();d=Dim(.10);d(0);h=hero((.9,-.6,Z),-.2);p=paper(None,(.83,-1.13,1.05),.30);p.rotation_euler=(-.45,0,pi-.2);light((.6,-3,2.6),(.9,-.6,1.7),24,.5,(.75,.82,1));light((.8,-1.6,.6),(.9,-.6,1.6),6,.12,(1,.93,.72));c=S_(((.2,-3.5,1.5),(.8,-.6,1.35)),((.5,-2.8,1.5),(.85,-.6,1.4)),27)
    def u(k,t,T): h.pose((1.25,-.12),(1.25,-.12),head=(.18,0,0));h.face('shock',0);h.look(0,-1);c(k,T)
    return u
def note2():
    H=_beds();d=Dim(.10);d(0);p=paper(None,(0,-1.0,1.5));light((.2,-2.8,2.0),(0,-1,1.5),20,.3,(1,.92,.72));c=S_(((0,-4.3,1.5),(0,-1,1.5)),((0,-3.3,1.55),(0,-1,1.55)),28)
    def u(k,t,T): p.rotation_euler=(0,.03*sin(T*2),.05*sin(T*1.4));c(k,T)
    return u
def own():
    H=_beds();d=Dim(.10);d(0);h=hero((0,-.6,Z),0);light((0,-3,2.6),(0,-.6,1.7),24,.5,(.75,.82,1));light((0,-1.7,.7),(0,-.6,1.6),6,.12,(1,.93,.72));p=paper(None,(0,-1.13,1.02),.30);p.rotation_euler=(-.45,0,pi);c=S_(((0,-3.0,1.45),(0,-.6,1.5)),((0,-1.95,1.6),(0,-.6,1.62)),28)
    def u(k,t,T): h.pose((1.25,-.12),(1.25,-.12),head=(.16-.2*ease((k-.5)/.2),0,0));h.face('shock',0,1,'open',1.+.15*k);h.look(0,-1 if k<.5 else 0);c(k,T)
    return u
def sneak():
    s=Street('night',cars=False);h=hero((0,0,0),pi);torch_(h);light((.3,-2.2,1.3),(0,8,.6),260,.12,(1,.93,.72),'SPOT',.7);c=S_(((-.9,-6.2,1.4),(0,3,2.6)),((-.7,-5.6,1.4),(0,4,2.7)),25)
    def u(k,t,T): h.r.location.y=-2.4+1.5*t;h.walk(T,1.5,.4);h.arm[1].rotation_euler=(-1.35,0,0);h.h.rotation_euler=(0,0,.4*sin(T*2));c(k,T)
    return u
def asleep():
    s=Street('night',cars=False);d=Dim(.30);d(.25);c=S_(((-1.5,-24,11),(0,20,6)),((1.0,-22,10),(0,20,6.2)),25)
    def u(k,t,T): c(k,T)
    return u
def walker():
    s=Street('night',cars=False);p=one_(6,(.5,4,0),0);h=hero((-1.6,-1.5,0),pi);cap_=emp((0,0,.62),p.h);cyl((.12,.05,.12),.30,.42,mat('nca',(.30,.45,.85),.9),cap_,(0,.35,0),20,.04);sph((.22,.05,.32),.07,mat('ktwb',(.95,.95,.92),.5),cap_,seg=12);c=S_(((-.9,-5.4,1.4),(.1,1,1.8)),((-.7,-4.8,1.4),(.1,1,1.75)),26)
    def u(k,t,T): p.r.location.y=4-1.6*t;p.walk(T,1.1,.35);p.arm[0].rotation_euler=(-1.5,0,0);p.arm[1].rotation_euler=(-1.5,0,0);p.face('neutral',0,1,'shut');h.pose((.2,.2),(.2,.2),head=(0,0,-.3));c(k,T)
    return u
def lh(beam=True):
    """lighthouse on a cliff by the sea at night"""
    light_('night');box((0,120,-.6),(500,300,.1),mat('sea',(.02,.09,.22),.12),None,0);g=mat('clf',(.10,.17,.12),1.);sph((2.5,28,-3.2),(13,9,6.6),g,seg=40);sph((0,-4,-7.05),(16,22,7.1),mat('gr2night',(.04,.10,.06),.95),None,seg=48);w=mat('ktwb',(.95,.95,.92),.5);r=mat('red',(.9,.05,.04),.5);e=emp((2.4,26,2.6))
    for i in range(6): cyl((0,0,1.1+2.2*i),2.0-.16*i,2.2,w if i%2==0 else r,e,v=36,r2=2.0-.16*(i+1))
    cyl((0,0,13.4),1.7,.3,mat('lp2',(.03,.05,.07),.4),e,v=30);cyl((0,0,14.5),.95,2.0,mat('phe',(1,.86,.50),.3,emit=9),e,v=24);cyl((0,0,16.2),1.5,1.5,r,e,v=30,r2=.05);box((0,-1.95,1.0),(1.1,.4,2.0),mat('dkh2',(1,.72,.34),.8,emit=2.5),e,.05);b=emp((0,0,14.5),e);B=[]
    for a in(0,pi):
        m=beam_mat();me=bpy.data.meshes.new('bm');me.from_pydata([(-.5,0,-.4),(.5,0,-.4),(.5,0,.4),(-.5,0,.4),(-5,-46,-4),(5,-46,-4),(5,-46,4),(-5,-46,4)],[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(m);o=bpy.data.objects.new('bm',me);lib.S.collection.objects.link(o);o.parent=b;o.rotation_euler[2]=a;o.visible_shadow=False
    [cyl((x,y,.05),.03,.0+.8,mat('fnc',(.42,.30,.20),.9),None,v=8) for x,y in()];return b
def beam_mat():
    m=bpy.data.materials.get('bmm')
    if m: return m
    m=bpy.data.materials.new('bmm');m.use_nodes=True;n=m.node_tree;n.nodes.clear();N=n.nodes.new;o=N('ShaderNodeOutputMaterial');x=N('ShaderNodeMixShader');t=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(1,.88,.55,1);e.inputs[1].default_value=1.;x.inputs[0].default_value=.20;n.links.new(t.outputs[0],x.inputs[1]);n.links.new(e.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0]);return m
def lighthouse():
    b=lh();p=one_(6,(.9,6,.2),pi);h=hero((-.7,-2.2,.02),pi);c=S_(((-1.4,-7.4,1.4),(.6,14,5.6)),((-1.0,-6.4,1.4),(.8,14,6.2)),25)
    def u(k,t,T): b.rotation_euler[2]=.6+T*.9;p.r.location.y=7+2.2*t;p.walk(T,1.2,.35);p.arm[0].rotation_euler=p.arm[1].rotation_euler=(-1.5,0,0);h.walk(T,1.3,.2);c(k,T)
    return u
def hall():
    """inside the lighthouse: round stone room, light from above, sleeping people everywhere"""
    light_('night',cover=.95);st=mat('stw2',(.34,.36,.46),.95);fl=mat('stf',(.24,.25,.32),.95);cyl((0,4,-.05),9,.1,fl,None,v=48);n=22
    for r_ in range(9):
        me=one(lambda:box((0,0,0),(2.42,.5,1.12),st,None,.06)) if r_==0 else me
        for i in range(n): a=2*pi*(i+.5*(r_%2))/n;o=put(me,8.4*sin(a),4+8.4*cos(a),.55+1.16*r_);o.rotation_euler[2]=-a;o.hide_render=cos(a)<-.35
    light((0,4,11),(0,4,0),900,1.2,(1,.86,.55),'SPOT',1.3);light((0,-3.5,4),(0,3,1.),150,2.5,(.62,.72,1));o=cyl((0,4,5.2),1.2,10.6,beam_mat(),None,v=30,r2=.5);o.visible_shadow=False
def sleepers(n=22):
    r=random.Random(7);X=[]
    for i in range(n):
        a=i*2.399;q=2.0+4.6*((i+1)/n)**.6;x,y=q*sin(a),4.6+.75*q*cos(a)
        if abs(x)<1.0 and y<3: x+=1.7
        p=one_(i%8,(x,y,0),r.uniform(-.3,.3));p.pose((.08,.08),(.08,.08),head=(.30,0,0));p.face('neutral',0,1,'shut');X.append(p)
    return X
def inside():
    hall();X=sleepers(16);h=hero((0,-1.6,0),pi);c=S_(((.4,-6.0,1.5),(0,4,2.6)),((.1,-5.2,1.6),(0,4,2.5)),25)
    def u(k,t,T): h.r.location.y=-2.2+.6*t;h.walk(T,1.1,.3);c(k,T)
    return u
def everybody():
    hall();X=sleepers(26);h=hero((0,-.6,0),pi);c=S_(((0,-5.0,2.2),(0,4,1.8)),((0,-6.0,6.4),(0,4,1.0)),25)
    def u(k,t,T): h.pose((.2,.3),(.2,.3),head=(0,0,.7*sin(t*3)));[setattr(p.t.rotation_euler,'y',.03*sin(T*1.5+i)) for i,p in enumerate(X)];c(ease(k),T)
    return u
def cameback():
    hall();X=sleepers(12);l=lily((0,1.6,0),0);c=S_(((.3,-3.2,1.2),(0,1,1.45)),((.1,-2.4,1.15),(0,.6,1.35)),26)
    def u(k,t,T): l.r.location.y=2.2-1.6*k;run(l,T,3.,.8);l.arm[0].rotation_euler=(-1.6,.3,0);l.arm[1].rotation_euler=(-1.6,-.3,0);say(l,'T',T,'joy','open');c(k,T)
    return u
def lily1():
    hall();X=sleepers(12);h=hero((-.36,0,0),1.15);l=lily((.38,0,0),-1.15);c=S_(((.5,-4.0,1.4),(0,0,1.35)),((.1,-3.0,1.35),(0,0,1.32)),27)
    def u(k,t,T): h.pose((1.25,-.1),(1.25,-.1),head=(.18,0,0));l.pose((1.4,-.1),(1.4,-.1),head=(-.10,0,0));h.face('cry',0,1,'shut');l.face('happy',0,1,'shut');h.tear(T,.9);c(k,T)
    return u
def lily2():
    hall();X=sleepers(12);l=lily((.1,0,0),-.1);h=hero((-.85,-.7,0),pi+.7);c=S_(((-.35,-3.2,1.35),(.0,0,1.3)),((-.05,-2.3,1.3),(.08,0,1.28)),27)
    def u(k,t,T): l.pose((.15,.1),(.15,.1),head=(-.08,.06*sin(T*2),0));say(l,'T',T,'cry','open');l.tear(T,.8 if k>.4 else 0);h.pose((.15,.12),(.15,.12));c(k,T)
    return u
def notthis():
    hall();X=sleepers(12);h=hero((-.45,0,0),.25);l=lily((.50,0,0),-.2);c=S_(((.3,-3.8,1.0),(0,0,1.4)),((.1,-3.1,1.0),(0,0,1.4)),26)
    def u(k,t,T): q=ease((k-.4)/.2);h.pose((.2,.2),(.2+.35*q,.25*q),head=(-.05,0,0));l.pose((.2+.35*q,.45*q),(.2,.2));h.face('angry',0);l.face('happy' if k>.5 else 'sad',0,1,'open');c(k,T)
    return u
def _run(mk,a,b,l=25,v=8.,y0=6):
    s=mk();h=hero((-.5,0,0));y_=lily((.5,.4,0));c=S_(a,b,l)
    def u(k,t,T):
        y=y0-v*t;h.r.location=(-.5,y,0);y_.r.location=(.5,y+.35,0);run(h,T,3.4,1.);run(y_,T+.1,4.,1.);h.arm[1].rotation_euler=(.5,-.3,0);y_.arm[0].rotation_euler=(-.7,.4,0);h.face('shock',.5);y_.face('shock',.4);s and s(k,t,T,y);c(k,T);lib.S.camera.location.y+=y
    return u
def run1():
    def mk():
        hall()
        for p in sleepers(16):
            if abs(p.r.location.x)<2.1: p.r.location.x+=2.4*(1 if p.r.location.x>0 else -1)
    def f(): mk();return None
    return _run(f,((.5,-4.4,.9),(0,4,2.2)),((.3,-4.0,.8),(0,4,2.2)),25,3.,2.3)
def glow():
    s=Street('night',cars=False,park=False,bunt=False);m=mat('glo',(1,.90,.62),.5,emit=7);w=emp((0,0,0));sph((0,0,3.6),(3.7,.8,3.9),m,w,seg=40);m2=beam_mat();[sph((0,-.3*i,3.6),(3.7+.45*i,.8,3.9+.45*i),m2,w,seg=40) for i in range(1,7)];L=light((0,0,4),(0,-10,1),1300,4,(1,.88,.60));return s,w,L
def lightbehind():
    def f():
        s,w,L=glow()
        def g(k,t,T,y): w.location.y=y+11-4*k;L.location.y=y+10-4*k
        return g
    return _run(f,((.6,-4.8,.8),(0,4,2.6)),((.4,-4.4,.7),(0,4,2.6)),25,9.)
def faster():
    def f():
        s,w,L=glow()
        def g(k,t,T,y): w.location.y=y+7-3.6*k;L.location.y=y+6.4-3.6*k
        return g
    return _run(f,((-2.4,-3.4,.7),(0,1.4,2.2)),((-2.0,-4.0,.6),(0,1.2,2.1)),24,9.5)
def sunrise():
    s=Street('dusk',cars=False,bunt=True);h=hero((-.45,-1,0),pi);l=lily((.48,-1,0),pi);c=S_(((.2,-6.0,1.0),(0,6,3.6)),((.0,-8.0,2.4),(0,8,4.2)),25)
    def u(k,t,T): h.pose((.15,.15),(.5,.30),head=(-.10,.0,-.12));l.pose((.5,.55),(.15,.15),head=(-.10,.0,.12));c(ease(k),T)
    return u
def hugs():
    H=Home('day');sofa(.05,.5);m=mama((.05,.25,Z));h=hero((-.80,.15,Z),.3);l=lily((.85,.15,Z),-.3);c=S_(((.5,-4.0,1.7),(.05,.4,1.35)),((.15,-3.3,1.55),(.05,.4,1.35)),27)
    def u(k,t,T):
        m.sit((1.0,.0),(1.0,.0),(.05,.0,0));m.arm[0].rotation_euler=(-.5,.75,0);m.arm[1].rotation_euler=(-.5,-.75,0);h.sit((1.0,.0),(1.0,.0),(0,.22,0));l.sit((1.0,.0),(1.0,.0),(0,-.22,0));[setattr(p.r.location,'z',Z+.36) for p in(m,h,l)];[p.face('happy',0,1,'shut') for p in(h,l)];m.face('happy',0,1,'shut' if k>.4 else 'open');c(k,T)
    return u
def knew():
    H=Home('day');m=mama((.05,.4,Z));h=hero((-.95,.35,Z),.3);l=lily((1.0,.35,Z),-.3);c=S_(((.1,-2.4,1.5),(.05,.4,1.52)),((.05,-1.6,1.5),(.05,.4,1.56)),27)
    def u(k,t,T): m.pose((.3,.5),(.3,.5),head=(.03,.06*sin(T*2),0));m.face('happy',0,1,'open');m.tear(T,.9);[p.face('joy',0) for p in(h,l)];c(k,T)
    return u
def but():
    H=_beds('dusk',2);h=hero((-.4,-1.0,Z),.15);l=lily((.5,-1.0,Z),-.15);c=S_(((0,-3.9,1.4),(0,-.6,1.4)),((0,-3.3,1.4),(0,-.6,1.4)),27)
    def u(k,t,T): h.pose((.15,.12),(.15,.12));l.pose((.15,.12),(.15,.12));q=ease((k-.45)/.25);h.face('happy' if k<.5 else 'neutral',0);l.face('happy' if k<.5 else 'neutral',0);h.h.rotation_euler=(0,0,.9*q);l.h.rotation_euler=(0,0,-.9*q);c(k,T)
    return u
def third():
    H=_beds('dusk',3);h=hero((-.78,-1.1,Z),pi);l=lily((.72,-1.1,Z),pi);c=S_(((0,-2.9,2.0),(0,.8,.9)),((0,-4.7,2.7),(0,.6,.8)),25)
    def u(k,t,T): h.pose((.15,.12),(.15,.12));l.pose((.15,.12),(.15,.12));c(ease(k),T)
    return u
def whose():
    H=_beds('night',3);d=Dim(.10);d(0);w=mat('thw',(1,.97,.88),.5,emit=6);G=[sph((.09*q,.55,Z+.17),(.05,.02,.07),w,None,seg=16) for q in(-1,1)];light((0,-2.,1.2),(0,.6,.3),26,.3,(.6,.72,1));c=S_(((0,-3.6,1.5),(0,.8,.95)),((0,-1.5,.36),(0,.8,.36)),26)
    def u(k,t,T): on=k>.55 and not(.78<k<.81);[(setattr(o,'hide_render',not on)) for o in G];c(ease(k),T)
    return u
