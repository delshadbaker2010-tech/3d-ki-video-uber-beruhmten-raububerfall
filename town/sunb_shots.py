"""shots of "sunb": mom in the lamp, the boss, the town with bored faces, the real sun"""
from sun_shots import *
import sun_shots as S1,w3
KEEP=STILL=()
SH=[(0,0,'open2'),(0,8,'teaser'),(1,0,'arrive'),(1,6,'last_'),(1,8,'silent'),(2,0,'why_'),(3,0,'bosswalk'),(3,5,'bossface'),(3,9,'bossaura'),(4,0,'bosstalk'),(5,0,'tubeon'),(5,4,'forgetb'),(5,10,'forgetf'),(5,13,'forgetn'),(6,0,'bang'),(6,6,'cookd'),(7,0,'dark1'),(8,0,'glow1'),(9,0,'glow2'),(10,0,'finnt'),(11,0,'finnb'),(11,4,'plan_'),(12,0,'finnc'),(13,0,'climbs'),(13,8,'stand_'),(13,14,'bored1'),(14,0,'b1'),(14,2,'b2'),(14,4,'b3'),(14,5,'starve'),(15,0,'almost'),(15,3,'gregl'),(16,0,'crack_'),(17,0,'wake'),(17,5,'runm'),(18,0,'sorry_'),(19,0,'empty_'),(19,5,'hand_'),(19,11,'freez'),(20,0,'jacket'),(21,0,'hugm'),(22,0,'alldark'),(22,7,'touch'),(23,0,'painted'),(24,0,'push_'),(24,3,'realsun'),(24,11,'free_'),(25,0,'bosslook'),(25,6,'bossmom'),(25,11,'maskoff'),(26,0,'nodead'),(27,0,'dad_')]
COLD=(.45,.65,1);RD=(1,.07,.03)
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/sunb/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
def face_l(x=0,y=0,e=1.,c=(1,.76,.46),rim=COLD): light((x-1.4,y-2.4,2.3),(x,y,1.5),75*e,.5,c);light((x+1.7,y+1.5,2.8),(x,y,1.5),95*e,.5,rim)
def boss(loc=(0,0,0),rz=0,mask=True,**k):
    """golden suit, golden mask; under it ... """
    G=(1,.60,.08);p=P3(loc,rz,1.12,**dict(dict(skin=(.93,.64,.45),top=(.05,.04,.05),coat=G,pants=G,shoes=(.05,.04,.04),hair=(.20,.065,.022),cut='side',iris=(.05,.17,.06),dirt=0),**k));g=GOLD()
    for o in (o for L in p.obj.values() for o in L):
        for m in (o.data.materials if hasattr(o.data,'materials') else ()):
            b=bs(m) if m and m.use_nodes else None
            if b and abs(b['Base Color'].default_value[0]-1)<.01 and b['Base Color'].default_value[2]<.15: b['Metallic'].default_value=.85;b['Roughness'].default_value=.32
    p.mk=e=emp((0,0,0),p.f);k_=mat('ktx',INK)
    if mask:
        box((0,-.055,-.005),(.57,.07,.47),g,e,.06);[H_ for H_ in ()];[disc(.078,.052,k_,e,(.135*d,-.094,.040)) for d in(-1,1)];tube([(-.15,-.094,-.075),(-.08,-.100,-.130),(0,-.102,-.148),(.08,-.100,-.130),(.15,-.094,-.075)],.013,k_,e);[box((.20*sin(a),-.05,.20+.14*cos(a)),(.035,.03,.15),g,e,.01,(0,a,0)) for a in(-1.1,-.55,0,.55,1.1)]
    return p
def momtube(on=1.,face=0.,glass=True,red=True):
    C=Core(4,empty=(1,0),k=.4 if red else .9,red=red);x,y=0,1.6;fm=mat('rusti',(.17,.11,.08),.5,.6);em=mat('tring',(1,.62,.16),.4,emit=2.);cyl((x,y,.10),.90,.20,fm,None,v=32,bev=.03);tor((x,y,.22),.76,.04,em)
    if glass: cyl((x,y,1.60),.80,2.7,mat('tgl',(1,.80,.45),.08,alpha=.045),None,v=34).visible_shadow=False;cyl((x,y,3.05),.90,.34,fm,None,v=32,bev=.03);tor((x,y,2.86),.76,.04,em);tube([(x,y,3.2),(x,y+2,4.8),(0,9,5.6),(0,17,5.2)],.09,mat('lpk',(.04,.04,.05),.5))
    m=mama((x,y,.20),face);return C,m
# ------------------------------------------------------------------ 0
def open2():
    S=Top(mech=True);lounge(-.95,1.6,-.2);umbrella(-2.1,2.6);p=rich1((-.95,1.6,0),-.2);p.sit((.4,.4),(.4,.4),(0,0,0));q=one_(1,(.95,1.8,0),.2);r_=one_(2,(.5,5.5,0),pi);sm=S.sun.data.materials[0];c=S3(((.3,-3.6,1.5),(0,30,9.5)),((.10,14,9.),(0,64,24)),24,l1=34,f=0)
    def u(k,t,T): q_=1. if k<.62 else (.25,.9,.15,1.)[int(t*13)%4];bs(sm)['Emission Strength'].default_value=1.35*q_;q.pose((.2,2.3+.3*sin(T*8)),(.2,.3));q.face('joy',0,1,'happy');p.face('happy',0,1,'open');c(ease(k),T)
    return u
def teaser():
    C,m=momtube();face_l(0,1.6,.8);R=light((0,-1.6,4),(0,1.6,1.4),120,.6,RD);c=S3(((.35,-2.3,1.5),(0,1.5,1.72)),((.10,-.9,1.62),(0,1.5,1.78)),28,focus=at(m))
    def u(k,t,T): R.data.energy=30+170*(.5+.5*sin(T*9));a=sin(T*6);m.pose((1.3,.1+.1*a),(1.3,.1-.1*a),head=(0,0,.25*sin(t*3)));m.face('shock',.3,1,'open',1.06);m.look(.6*sin(t*3),.2);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 1 2
def arrive():
    C=Core(5,k=.4,red=True);cg=cage((0,2.6,0),lt=150);m=mama((0,2.2,.16));face_l(0,1.,1.1);c=S3(((.9,-3.2,1.2),(0,2,1.5)),((.35,-2.0,1.4),(0,1.6,1.5)),27,focus=at(m))
    def u(k,t,T): y=2.2-1.4*ease(k);m.r.location=(0,y,.16 if y>1.5 else 0);m.walk(T,1.1,.3);m.r.location.y=y;m.face('joy',0,m.idle(T),'open');m.look(.7*sin(t*2.5),.2);c(k,T)
    return u
def glasswall(y=0,w=5.): box((0,y,1.5),(w,.03,4),mat('gls2',(.05,.05,.06),.04,alpha=.05),None,0);f=mat('rusti',(.17,.11,.08),.5,.6);[box((d*1.35,y,1.5),(.14,.16,4),f,None,.02) for d in(-1,1)];box((0,y,.55),(3,.16,.14),f,None,.02)
def silent():
    """over mom's shoulder: two small screaming faces behind the glass"""
    C=Core(4,k=.3,red=True);glasswall(.6);h=hero((-.52,1.25,0),.1);l=luna((.52,1.25,0),-.1);m=mama((.62,-1.3,0),pi+.15);light((-.9,-.9,2.3),(0,1.3,1.5),80,.5,(1,.76,.46));light((-1.,-3.2,2.5),(.6,-1.3,1.5),45,.5,WARM);R=light((0,2.8,4),(0,1.3,1.4),150,.6,RD);c=S3(((-.35,-4.0,1.5),(.05,1,1.5)),((-.25,-3.2,1.52),(.05,1,1.52)),27,focus=(0,1.,1.5),f=1.6)
    def u(k,t,T):
        R.data.energy=50+170*(.5+.5*sin(T*9));a=abs(sin(T*7))
        for i,p in enumerate((h,l)): b=a if i else 1-a;p.pose((1.4+.3*b,.10),(1.4+.3*(1-b),.10));p.face('cry',.9*b,1,'open',1.06);p.tear(T+i,1.)
        m.pose((.1,.1),(.1,.1),head=(0,.14*ease(k*2),0));c(k,T)
    return u
def why_():
    C=Core(4,k=.5,red=False);m=mama((0,0,0),-.1);face_l(0,0,.9);light((1.6,-1.5,1.6),(0,0,1.5),18,.5,RD);c=S3(((-.2,-2.0,1.52),(0,0,1.54)),((-.08,-1.5,1.55),(0,0,1.58)),28,focus=at(m))
    def u(k,t,T): m.pose((.2,.1),(.9,-.2),head=(0,.16,0));say(m,'M',T,'sad','open');m.look(.2,0);c(k,T)
    return u
# ------------------------------------------------------------------ 3 4
def bosswalk():
    C=Core(6,k=.9);b=boss((0,7,0));light((0,3,1.2),(0,6,1.5),60,1.,(1,.7,.4));c=S3(((.5,-1.2,.35),(0,6,1.5)),((.2,-.4,.45),(0,4,1.35)),24,focus=at(b),f=1.8);s=smoke(b) if 0 else None;M=Motes((0,3,2),(5,7,3.4),70)
    def u(k,t,T): y=7.5-3.6*k;b.r.location.y=y;b.walk(T,.95,.35);b.r.location.y=y;M(T);c(k,T)
    return u
def bossface():
    C=Core(4);b=boss((0,0,0));face_l(0,0,1.);light((.9,-2.2,1.2),(0,0,1.6),60,.3,(1,.9,.7));c=S3(((.5,-2.9,1.1),(0,0,1.35)),((.12,-1.6,1.55),(0,0,1.66)),28,focus=at(b))
    def u(k,t,T): b.pose((.15,.14),(.15+1.2*ease(k*1.6),.14-.5*ease(k*1.6)),head=(.02,.10*sin(t*2),0));c(ease(k*1.2),T)
    return u
def bossaura():
    C=Core(4,k=.7);b=boss((0,0,0));e=aura(b,'-9000 AURA',2.25,.32,(1,.10,.05));face_l(0,0,1.1);light((0,-3.,1.6),(0,0,1.5),75,.8,(1,.85,.6));l_=light((0,-.6,3.4),(0,0,1.4),30,.5,RD);c=S3(((-.4,-4.0,.9),(0,0,1.55)),((-.15,-3.4,.95),(0,0,1.62)),27,focus=at(b))
    def u(k,t,T): e.scale=(max(.001,back(t/.3)),)*3;b.pose((.35,.9),(.35,.9),head=(-.06,0,0));c(k,T)
    return u
def bosstalk():
    C=Core(4,k=.8);b=boss((.25,.3,0),-.2);m=mama((-1.0,-1.0,0),pi-.5);face_l(.2,.3,1.);light((.9,-2.6,1.7),(.25,.3,1.6),75,.5,(1,.85,.6));light((-2,-2.6,2.3),(-.7,-1.1,1.5),30,.5,WARM);c=S3(((-.25,-3.4,1.6),(.02,.2,1.55)),((-.05,-2.9,1.6),(.06,.2,1.6)),28,focus=at(b))
    def u(k,t,T): b.pose((.2,.1),(1.35+.06*sin(T*5),.0),head=(.10+.03*sin(T*8),.10*sin(T*2),0));m.pose((.1,.1),(.1,.1),head=(-.08,0,0));c(k,T)
    return u
# ------------------------------------------------------------------ 5
def tubeon():
    C,m=momtube(red=False);face_l(0,1.6,.5);L=light((0,1.3,2.8),(0,1.6,1.2),10,.3,SUNC,'POINT');rs=[ray((0,1.6,2.85),(0,1.6,.2),.55,.75,(1,.62,.2),.07)];on=tw(5,2,'tubeon');c=S3(((.9,-2.6,.9),(0,1.5,1.6)),((.4,-1.9,1.1),(0,1.5,1.7)),27,focus=at(m))
    def u(k,t,T): q=ease((t-on)/.25)*(.8+.2*sin(T*23));L.data.energy=4+75*q;rs[0].hide_render=q<.2;m.pose((.3+1.,.1),(.3+1.,.1),head=(-.16*q,0,0));m.face('shock',0,1,'open',1.05);m.look(0,.9);c(k,T)
    return u
def forgetb():
    """the birthday flies away in a jar"""
    C=Core(4);w=mat('sbde',(.38,.22,.11),.7);J=[]
    e=emp((0,0,.95));g=mat('jgl2',(.80,.92,1),.05,alpha=.10);cyl((0,0,.45),.42,.86,g,e,v=36,bev=.06);cyl((0,0,.95),.34,.12,mat('rustlid',(.50,.30,.14),.4,.8),e,v=30,bev=.02);tor((0,0,.89),.36,.02,GOLD(),e);h=hero((-.10,0,.05),.45);m=mama((.10,0,.05),-.45);cyl((0,-.20,.10),.10,.09,mat('cak',(.92,.80,.62),.8),e,v=24,bev=.01);cyl((0,-.20,.15),.102,.02,mat('ici',(.90,.42,.48),.5),e,v=24);[sph((.04*d,-.20,.205),(.008,.008,.016),mat('flm',(1,.60,.15),.5,emit=10),e,seg=8) for d in(-1,0,1)]
    for p,s in((h,.33),(m,.35)): p.r.scale=(s,)*3;p.r.parent=e;p.hat_('party') if p is h else 0
    L=light((0,0,0),(0,0,-1),9,.1,SUNC,'POINT');L.parent=e;L.location=(0,-.1,.85);light((0,-1.7,1.9),(0,0,1.3),14,.4,SUNC);M=Motes((0,-.0,1.4),(1.6,.8,1.4),60,r=.006);c=S3(((-.25,-1.7,1.45),(0,0,1.38)),((0,-2.2,1.5),(0,0,1.45)),28,focus=lambda:(0,-.1,1.4),f=1.)
    def u(k,t,T):
        q=ease((k-.35)/.65);e.location=(.25*q,1.6*q*q,.95+1.1*q*q);e.rotation_euler=(0,.25*q,.3*q);M(T);[p.pose((.9,-.1),(.9,-.1),head=(.1,.06*sin(T*3+i),0)) for i,p in enumerate((h,m))];[p.face('joy',.2,1,'happy') for p in(h,m)];c(k,T)
    return u
def _forget(f0,d0,d1,mood):
    C,m=momtube(red=False);face_l(0,1.6,.8);ray((0,1.6,2.85),(0,1.6,.2),.55,.75,(1,.62,.2),.018);M=Motes((0,1.1,2.1),(.9,.5,1.2),30,r=.006);c=S3(((.15,d0,1.75),(0,1.5,1.78)),((.03,d1,1.78),(0,1.5,1.80)),28,focus=at(m))
    def u(k,t,T): M(T*3);m.pose((.1,.06),(.1,.06),head=(.02+.10*k*f0,.05*sin(T*1.5),0));m.face(mood if k<.5 else 'neutral',0,1-.30*k*f0,'open');m.tear(T,.9);m.look(-.3+.3*k,-.2*k);c(k,T)
    return u
def forgetf(): return _forget(0,-.55,-.1,'cry')
def forgetn(): return _forget(1,-.1,.35,'sad')
# ------------------------------------------------------------------ 6
def coatheap(x,y): e=emp((x,y,.03),None,(0,0,.5));m=mat('cloj',(.90,.50,.03),.9);box((0,0,.05),(.62,.42,.10),m,e,.04);box((.30,.10,.07),(.42,.18,.13),m,e,.05,(0,.1,.6));box((-.28,-.14,.06),(.40,.17,.12),m,e,.05,(0,0,-.5))
def bang():
    C=Core(4,k=.35,red=True);glasswall(-.55);h=hero((-.55,0,0),.1);l=luna((.58,.05,0),-.1);R=light((0,1.8,4),(0,0,1.4),160,.6,RD);light((-.8,-2.6,2.0),(0,0,1.5),100,.6,(1,.74,.44));k_=mat('crk',(.75,.85,.95),.3,emit=.6);r=random.Random(3);[tube([(0,-.575,1.02)]+[(0+cos(a)*q+r.uniform(-.03,.03),-.575,1.02+sin(a)*q+r.uniform(-.03,.03)) for q in(.08,.17,.27)],.0035,k_) for a in [i*pi/4+.2 for i in range(8)]];c=S3(((.4,-2.9,1.3),(0,0,1.45)),((-.1,-2.3,1.5),(0,0,1.5)),27,focus=at(h),f=1.6)
    def u(k,t,T):
        R.data.energy=60+200*(.5+.5*sin(T*9));a=abs(sin(T*9));h.pose((1.2+.55*a,.05),(1.75-.55*a,.05),lean=(.10*a,0,0));l.pose((1.75-.55*a,.05),(1.2+.55*a,.05),lean=(.10*(1-a),0,0));h.face('angry',.8*a,1,'open');l.face('shock',.8*(1-a),1,'open',1.05);c(k,T);shk(.12*a)
    return u
def cookd():
    C=Core(4,k=.35,red=True);h=hero((-.36,0,0),.25,coat=None);l=luna((.40,.05,0),-.25);coatheap(-.9,-.55);light((-1.2,-2.4,2.0),(0,0,1.),75,.6,(1,.74,.44));light((1.5,1.8,2.6),(0,0,1.),120,.6,RD);c=S3(((.3,-3.0,1.3),(0,0,1.)),((.1,-2.3,1.2),(0,0,1.08)),28,focus=(0,-.2,1.2))
    def u(k,t,T):
        for p,d in((h,1),(l,-1)): p.sit((.9,-.2),(.9,-.2),(.20,.10*d,-.15*d));p.r.location.z=-.28;p.face('cry',0,p.idle(T),'open');p.look(.5*d,-.4)
        h.tear(T,.9);c(k,T)
    return u
# ------------------------------------------------------------------ 7 8 9
def nightdark():
    """lamps of the town are dead"""
    U=Under(hole=.02)
    for m in bpy.data.materials:
        if m.use_nodes and m.node_tree and any(n.type=='BSDF_PRINCIPLED' for n in m.node_tree.nodes) and bs(m)['Emission Strength'].default_value>.3: bs(m)['Emission Strength'].default_value*=.03
    for o in lib.S.collection.objects:
        if o.type=='LIGHT': o.data.energy*=.04
    light((3,6,9),(0,4,0),700,2.,(.30,.45,1));return U
def shine(g,e=1.):
    """he glows: skin and clothes give light"""
    for o in (o for L in g.obj.values() for o in L):
        for m in (o.data.materials if hasattr(o.data,'materials') else ()):
            if m and m.use_nodes and not any(x in m.name for x in('ink','iris','ey')):
                b=bs(m);c=b['Base Color'].default_value;b['Emission Color'].default_value=(min(1,c[0]*.6+.4),min(1,c[1]*.6+.22),c[2]*.4,1);b['Emission Strength'].default_value=.55*e
    L=light((0,0,0),(0,0,-1),140*e,.4,SUNC,'POINT');L.parent=g.r;L.location=(0,-.9,1.5);K=light((0,0,0),(0,0,-1),120*e,.4,SUNC,'POINT');K.parent=g.r;K.location=(0,.8,2.3);return L
def halo(p,z=1.2,n=10): e=emp((p.r.location.x,p.r.location.y+.35,z));R=[ray((e.location.x+.45*sin(a),e.location.y,z+.45*cos(a)),(e.location.x+2.3*sin(a),e.location.y+.3,z+2.3*cos(a)),.10,.50,(1,.62,.2),.13,12) for a in [2*pi*i/n for i in range(n)]];return R
def dark1():
    U=nightdark();g=gregg((0,16,0));shine(g,2.2);halo(g);X=crowd(4,6,pi);c=S3(((-1.8,-3.6,2.3),(0,16,2.)),((-.8,1.0,1.8),(0,16,1.6)),25,f=0)
    def u(k,t,T): g.pose((.2,.6+.2*sin(T*4)),(.2,.6+.2*sin(T*4)));g.face('joy',0,1,'happy');[p.pose((.1,.1),(.1,.1)) for p in X];c(ease(k),T)
    return u
def glow1():
    U=nightdark();g=gregg((0,0,0));shine(g,.5);halo(g,1.25);X=crowd(9,1.9,0,1.05);M=Motes((0,0,1.5),(3,1.4,2.4),80);c=S3(((.6,-4.4,1.1),(0,0,1.4)),((.15,-3.2,1.2),(0,0,1.45)),27,focus=at(g),f=1.8)
    def u(k,t,T): M(T);g.pose((.4,.5+.15*sin(T*3)),(.4,.5-.15*sin(T*3)),head=(0,.1*sin(T*3),0),z=.10+.03*sin(T*3));g.face('happy',0,g.idle(T),'open');[(p.pose((.1,.1),(1.9,.3) if i%2 else (.1,.1)),p.face('shock',0,1,'open'),p.look(-p.x0.x*.5,0)) for i,p in enumerate(X)];c(k,T)
    return u
def glow2():
    U=nightdark();g=gregg((0,0,0));shine(g,.5);halo(g,1.45);glasses_(g);c=S3(((-.2,-2.2,1.35),(0,0,1.5)),((-.05,-1.6,1.45),(0,0,1.55)),28,focus=at(g))
    def u(k,t,T): g.pose((.5,1.5),(.5,1.5),head=(-.06,.14*sin(T*8),0),z=.05*abs(sin(T*8)));say(g,'G',T,'joy','open');c(back(k*2),T)
    return u
# ------------------------------------------------------------------ 10 11 12
def finnn(x=.35):
    U=nightdark();f=finn((0,0,0),-.15);g=gregg((1.35,.9,0),-.5);shine(g,.5);light((-1.5,-2.3,2.1),(0,0,1.5),42,.5,WARM);return U,f,g
def finnt():
    U,f,g=finnn();X=crowd(4,2.2,0);c=S3(((-.9,-3.6,1.4),(.3,0,1.45)),((-.4,-2.8,1.45),(.25,0,1.48)),27,focus=at(f))
    def u(k,t,T): f.pose((.2,.1),(.2,.1),head=(.16*(1-k),0,0));f.face('sad',0,f.idle(T),'open');f.look(0,-.6+.6*k);g.pose((.3,.4),(.3,.4),z=.05);g.face('neutral',0,1,'open');g.look(-1,0);c(k,T)
    return u
def finnb():
    U,f,g=finnn();c=S3(((-.15,-1.9,1.5),(0,0,1.55)),((-.05,-1.45,1.53),(0,0,1.57)),28,focus=at(f))
    def u(k,t,T): f.pose((.3,.1),(1.2,-.2),head=(.05,0,0));say(f,'F',T,'sad','open');c(k,T)
    return u
def plan_():
    """his old drawing: a lamp that eats a smile"""
    U,f,g=finnn();e=emp((0,-.75,1.38),None,(-.10,.03,0));box((0,0,0),(.98,.02,1.10),mat('ppb',(.06,.17,.42),.9),e,0);w=mat('ppw',(.85,.92,1),.8,emit=.35);y=mat('ppy',(1,.72,.15),.8,emit=.5);tor((0,-.02,.18),.20,.012,w,e,(pi/2,0,0));[box((.30*sin(a),-.02,.18+.30*cos(a)),(.014,.01,.11),w,e,0,(0,a,0)) for a in [i*pi/5 for i in range(10)]];[disc(.022,.034,y,e,(.07*d,-.02,.22)) for d in(-1,1)];tube([(-.10,-.02,.14),(-.05,-.02,.10),(0,-.02,.088),(.05,-.02,.10),(.10,-.02,.14)],.012,y,e);word('FOOD: SMILES',(0,-.02,-.30),.115,w,e);[box((0,-.02,-.40-.045*i),(.7-.2*i,.01,.010),w,e,0) for i in range(3)];light((-.8,-2.2,1.9),(0,-.7,1.4),16,.5,WARM);c=S3(((.25,-2.5,1.5),(0,-.6,1.45)),((.05,-1.95,1.45),(0,-.7,1.42)),28,focus=(0,-.78,1.4),f=1.6)
    def u(k,t,T): f.pose((1.15,.15),(1.15,.15),head=(.02,0,0));f.face('sad',0,1,'open');f.look(0,0);c(k,T)
    return u
def finnc():
    U,f,g=finnn();c=S3(((.10,-1.7,1.5),(0,0,1.55)),((.0,-1.15,1.54),(0,0,1.58)),28,focus=at(f));w=tw(12,5,'finnc')
    def u(k,t,T): q=ease((t-w+.1)/.2);f.pose((.2,.1),(.3+1.6*q,-.25*q),head=(.03,0,0));f.face('angry' if t>w-.1 else 'neutral',0,1,'open',1+.08*q);f.look(0,0);c(back(k*1.4) if t>w else k*.3,T)
    return u
# ------------------------------------------------------------------ 13 14 15
def climbs():
    S1.shaftset();P_=[worker(i*3+1,((-1.7,1.7,-.6,.9,1.75)[i%5],(.9,-.2,1.75,1.75,1.1)[i%5],0),(-pi/2,pi/2,0,0,pi/2)[i%5]+pi*0) for i in range(9)];g=gregg((-.2,.2,0),.2);shine(g,1.2);r=mat('rimS',(.65,.62,.58),.3,.9);[cyl((x+d*.2,y,-12),.03,40,r,None,v=8) for x,y in((-1.95,.9),(1.95,-.2),(-.6,1.95),(.9,1.95)) for d in(-1,1)];[cyl((x,y,-.5-.45*i),.022,.42,r,None,(0,pi/2,0),8) for x,y in((-.6,1.95),(.9,1.95)) for i in range(40)];light((0,-1,3),(0,0,-6),500,1.,(1,.66,.35),'SPOT',.9);c=S3(((.5,-1.3,3.4),(0,.3,-7)),((-.2,-.9,2.9),(0,.3,-7)),24,f=0)
    def u(k,t,T):
        for i,p in enumerate(P_): s=sin(T*7+i*1.4);p.r.location.z=-2.6-1.25*i+1.5*t;p.pose((2.4+.4*s,.05),(2.4-.4*s,.05),.5+.4*s,.5-.4*s,head=(-.5,0,0));p.face('neutral',0,1,'open');p.look(0,.8)
        s=sin(T*6);g.r.location.z=-5.2+1.5*t;g.pose((2.4+.4*s,.2),(2.4-.4*s,.2),.5+.4*s,.5-.4*s,head=(-.5,0,0));g.face('joy',0,1,'open');c(k,T)
    return u
def stand_():
    C=Core(5,rows=False);X=crowd(15,2.5,pi,1.15);light((0,-2,3.5),(0,3,1.3),420,1.2,(1,.7,.4));c=S3(((-1.0,-4.0,1.2),(0,10,2.7)),((-.3,-2.2,1.9),(0,12,2.9)),24,f=0)
    def u(k,t,T): [p.pose((.08,.08),(.08,.08),head=(-.10,0,0)) for p in X];c(ease(k),T)
    return u
def bcrowd(sp=.95,n=10): 
    C=Core(4,rows=False,k=.6);X=crowd(n,.3,0,sp,seed=2);light((0,-4,3.4),(0,0,1.4),190,1.,SUNC);light((2.4,2.5,3),(0,0,1.4),110,.6,COLD);return C,X
def bored(p,T,i=0): p.pose((.05,.05),(.05,.05),head=(.05,0,0));p.face('neutral',0,.50 if (T*.5+i*.37)%1>.06 else .05,'open');p.look(0,.25)
def bored1():
    C,X=bcrowd();f=finn((-.5,-.55,0),0);m=gregg((.55,-.5,0),0);c=S3(((1.9,-3.1,1.35),(.9,0,1.45)),((-1.5,-3.1,1.35),(-.7,0,1.45)),27,focus=(0,-.5,1.5),f=2.2)
    def u(k,t,T): [bored(p,T,i) for i,p in enumerate(X+[f])];bored(m,T,3);m.face('neutral',0,.5,'open');c(ease(k),T)
    return u
def _b(mk,d=1.45,hx=0.):
    C=Core(4,rows=False,k=.6);p=mk((0,0,0),0);face_l(0,0,1.1);c=S3(((hx,-d,1.5),(0,0,1.55)),((hx*.6,-d+.15,1.53),(0,0,1.56)),28,focus=at(p))
    def u(k,t,T): bored(p,T);p.face('neutral',0,.48,'open');c(k,T)
    return u
def b1(): return _b(lambda l,r:worker(2,l,r),1.4,.2)
def b2(): return _b(lambda l,r:rosa3(l,r,top=(.30,.20,.12)),1.3,-.2)
def b3(): return _b(finn,1.15,0.)
def starve():
    C=Core(4,rows=False);m=C.core.data.materials[0];L=light((0,13,3.4),(0,4,1),900,2.,SUNC);X=crowd(5,5.5,pi,1.2);light((0,2,4),(0,5.5,1.3),200,1.,(1,.5,.3));z0=C.core.scale.copy();w=emp((0,10,5.9));box((0,0,0),(3.2,.1,.8),mat('rustw',(.05,.03,.03),.5),w,.03);word('ENERGY 1%',(0,-.07,0),.44,mat('nnl',(1,.05,.03),.4,emit=6),w);c=S3(((.6,.6,1.9),(0,12,3.9)),((.2,1.9,2.3),(0,12,4.1)),25,f=0)
    def u(k,t,T): q=max(.05,(1-k)*(.6+.4*sin(T*21)));bs(m)['Emission Strength'].default_value=1.5*q;L.data.energy=900*q;C.core.scale=z0*(1-.03*sin(T*20)*k);c(k,T);shk(.15*k*sin(T*31))
    return u
def almost():
    C,X=bcrowd();g=gregg((0,-.75,0),0);c=S3(((0,-4.2,1.5),(0,0,1.5)),((0,-3.0,1.5),(0,-.2,1.5)),26,focus=(0,-.5,1.5),f=2.)
    def u(k,t,T):
        q=ease((k-.35)/.3)
        for i,p in enumerate(X): bored(p,T,i);p.h.rotation_euler=(.03,0,(-.8 if p.x0.x<0 else .8)*-q*-1 if 0 else (.8 if p.x0.x<0 else -.8)*q);p.look((1 if p.x0.x<0 else -1)*q,-.3)
        a=sin(T*26)*.04*q;g.pose((.05,.05),(.05,.05),lean=(a,0,0),head=(.1*q,a,0));g.face('neutral',0,.6+.5*q,'open');c(k,T)
    return u
def gregl():
    C=Core(4,rows=False,k=.6);g=gregg((0,0,0));face_l(0,0,1.1);[g.A('head',sph((.20*d,.0,-.10),(.085,.05,.075),g.M('head','k'),g.f,seg=18)) for d in(-1,1)];c=S3(((-.15,-1.75,1.45),(0,0,1.53)),((0,-1.15,1.5),(0,0,1.57)),28,focus=at(g))
    def u(k,t,T): a=sin(T*30)*.05;g.pose((.1,.05),(.1,.05),lean=(a*.5,0,0),head=(.06,a,0),z=.02*abs(sin(T*15)));g.face('neutral',0,1,'open',1.12+.03*sin(T*30));g.look(.9*sin(t*6),0);c(k,T)
    return u
# ------------------------------------------------------------------ 16 17
def shards(c0,n=60,seed=4,sp=7.,col=(1,.80,.40),e=.9,sz=.5):
    r=random.Random(seed);m=mat('shd',col,.15,emit=e);P=[]
    for i in range(n):
        me=bpy.data.meshes.new('sh');a=[(r.uniform(-1,1)*sz,r.uniform(-.1,.1)*sz,r.uniform(-1,1)*sz) for _ in range(3)];me.from_pydata(a,[],[(0,1,2)]);o=w2._obj(me,m,None,(0,0,0),(0,0,0)) ;o=o or lib.S.collection.objects[-1];th,ph=r.uniform(0,2*pi),r.uniform(-.5,1.1);P.append((o,Vector((cos(th)*cos(ph),-abs(sin(th))*cos(ph)-.25,sin(ph)))*sp*r.uniform(.4,1.2),r.uniform(-6,6)))
    def f(t):
        for o,v,a in P: o.hide_render=t<=0;t_=max(0,t);o.location=Vector(c0)+v*t_+Vector((0,0,-3.2*t_*t_));o.rotation_euler=(a*t_,a*1.3*t_,a*.7*t_)
    return f
def crack_():
    C=Core(4,rows=False);m=C.core.data.materials[0];X=crowd(5,4.5,pi,1.2);L=light((0,12,3.6),(0,3,1),1100,2.,SUNC);r=random.Random(7);K=mat('crk2',(.02,.012,.01),.9);B=[];R=2.33
    for i in range(9):
        a=2*pi*i/9+.2;x=z=0.;P=[]
        for j in range(7): q=.33*j;x=q*cos(a+r.uniform(-.25,.25));z=q*sin(a+r.uniform(-.25,.25));P.append((x,17-max(0,R*R-x*x-z*z)**.5-.02,3.4+z))
        B.append(tube(P,.045,K))
    w=tw(16,3,'crack_');f=shards((0,15.2,3.6),80,sp=8.5);light((0,1.5,4),(0,4.5,1.3),150,1.,(1,.6,.35));c=S3(((.4,-.4,2.1),(0,14,3.1)),((.1,1.2,2.7),(0,14,3.2)),25,f=0)
    def u(k,t,T):
        q=min(1,t/w);[setattr(o,'hide_render',i>q*9 or t>w+.06) for i,o in enumerate(B)];b=t>w;C.core.hide_render=t>w+.08;fl=max(0,1-(t-w)/.35) if b else 0;bs(m)['Emission Strength'].default_value=(1.1+.5*sin(T*25)) if not b else 9.;L.data.energy=1100*(.7+.3*sin(T*25)) if not b else 260+14000*fl;f(t-w);[(p.pose((.1+1.9*b,.3),(.1+1.9*b,.3),lean=(0,0,0))) for p in X];c(k,T);shk((.25*q if not b else 1.1*fl+.1)*sin(T*33))
    return u
def glassoff():
    for o in lib.S.collection.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('tgl'): o.hide_render=True
def wake():
    C=Core(4,k=.5);glassoff();light((0,-3,4),(0,3,1),230,1.,(1,.80,.55));light((0,8,5),(0,2,1),300,1.,COLD);M=Motes((0,3,2),(6,7,3.6),90);light((.5,-.6,2.6),(2.9,1.8,1.5),150,.6,(1,.80,.55));c=S3(((-.9,-1.9,1.5),(2.3,2.6,1.5)),((-.3,-1.6,1.6),(1.9,4.2,1.55)),27,focus=(2.9,1.2,1.6),f=2.4)
    def u(k,t,T):
        M(T)
        for i,p in enumerate(C.K): q=ease((t-.10*i)/.4);b=abs(sin(T*6+i));p.pose((.1+.2*q,.1+(1.7+.5*b)*q),(.1+.2*q,.1+(1.7+.5*b)*q),head=(.22*(1-q),0,0),z=.10*b*q);p.face('joy' if q>.6 else 'happy',.5*b*q,1,'open' if q>.25 else 'shut')
        c(k,T)
    return u
def runm():
    C=Core(5,k=.5);glassoff();h=hero((0,4,0),0,coat=None);light((-1,-1,3),(0,3,1.4),170,.8,(1,.80,.55));light((1.5,6,3),(0,3,1.4),200,.6,COLD);c=S3(((.5,-1.6,1.1),(0,4,1.3)),((.2,-1.9,1.1),(0,2,1.35)),26,focus=at(h),f=2.)
    def u(k,t,T): y=5.-3.6*k;run(h,T,2.4,.9);h.r.location.y=y;h.face('shock',.3,1,'open');h.tear(T,.6);c(k,T)
    return u
# ------------------------------------------------------------------ 18 19 20 21
def sorry_():
    C,m=momtube(red=False,glass=False);glassoff();face_l(0,1.6,1.);h=hero((-.72,.25,0),pi-.35,coat=None);light((.9,-1.6,2.3),(0,1.6,1.5),70,.5,(1,.80,.55));c=S3(((.10,-1.45,1.66),(-.06,1.5,1.66)),((.14,-1.05,1.70),(-.04,1.5,1.70)),28,focus=at(m))
    def u(k,t,T): h.pose((.2,.1),(.2,.1),head=(-.10,0,0));m.pose((.1,.08),(.1,.08),head=(.04,.14*ease(k*2),0));say(m,'M',T,'neutral','open');m.look(-.5,-.3);c(k,T)
    return u
def empty_():
    C=Core(4,k=.5);h=hero((0,0,0),0,coat=None);e=emp((0,-.62,.78),None,(0,0,0));g=mat('jglx',(.70,.82,.92),.05,alpha=.30);cyl((0,0,.17),.15,.33,g,e,v=28,bev=.03);tor((0,0,.345),.13,.016,mat('jrm',(.85,.93,1),.1),e);tor((0,0,.02),.13,.014,mat('jrm'),e);face_l(0,0,.9);c=S3(((-.3,-2.6,1.6),(0,-.2,1.35)),((-.1,-1.9,1.6),(0,-.2,1.38)),28,focus=(0,-.4,1.3))
    def u(k,t,T): e.rotation_euler=(.25*ease(k*1.5),.18*sin(T*3),0);h.pose((1.05,-.22),(1.05,-.22),head=(.20,0,0));h.face('cry',0,h.idle(T),'open');h.tear(T,1.);h.look(0,-.9);c(k,T)
    return u
def hand_():
    C=Core(4,k=.5);h=hero((-.60,0,0),pi*.5,coat=None);m=mama((.64,0,0),-pi*.5);light((-.6,-2.,2.1),(0,0,1.1),55,.4,(1,.76,.46));light((.9,1.6,2.4),(0,0,1.1),90,.5,COLD);M=Motes((0,-.2,1.1),(1.2,.6,.8),40);c=S3(((-.15,-3.1,1.5),(0,0,1.38)),((0,-2.5,1.45),(0,0,1.36)),29,focus=(0,-.1,1.05))
    def u(k,t,T): q=ease(k*1.8);M(T);h.pose((1.35,.05),(1.35,.05),head=(-.05,0,-.5));m.pose((.3+1.0*q,.05),(.3+1.0*q,.05),head=(.10,0,.4));h.face('sad',0,1,'open');m.face('neutral',0,1,'open');c(k,T)
    return u
def freez():
    C=Core(4,k=.35);h=hero((0,0,0),0,coat=None);light((-1.4,-2.4,2.3),(0,0,1.5),60,.5,(.70,.82,1));light((1.7,1.5,2.8),(0,0,1.5),150,.5,COLD);P_=[sph((0,0,0),.1,mat('stm',(.6,.62,.7),1.,alpha=.07),None,seg=14) for _ in range(6)];c=S3(((.3,-2.6,1.35),(0,0,1.38)),((.1,-2.1,1.4),(0,0,1.42)),28,focus=at(h));M=Motes((0,-.3,1.5),(2.6,1.4,2.4),70,(.8,.9,1),r=.008,e=.6)
    def u(k,t,T):
        a=sin(T*34)*.03;M(T*.7);h.pose((1.15,-.55),(1.15,-.55),lean=(a,0,0),head=(.06,a,0));h.face('sad',0,h.idle(T),'open')
        for i,o in enumerate(P_): q=(T*.7+i/6)%1;o.location=(.10*sin(i*2),-.45-.45*q,1.42+.20*q);o.scale=((.03+.10*q)*(1-q)**.5,)*3
        c(k,T)
    return u
def jacket():
    C,m=momtube(red=False,glass=False);glassoff();face_l(0,1.6,1.15);M=Motes((0,1.0,1.9),(1.8,.8,1.6),90);c=S3(((-.15,-.55,1.70),(0,1.5,1.74)),((-.05,-.05,1.74),(0,1.5,1.78)),28,focus=at(m))
    def u(k,t,T): q=ease(k*3);M(T*1.5);m.pose((.9*q,.9*q-.5*q),(.9*q,.9*q-.5*q),head=(.04,.10*sin(T*5),0));say(m,'M',T,'shock' if k<.35 else 'angry' if k<.8 else 'joy','open');m.tear(T,.7);m.look(0,-.3);c(back(k*1.6),T)
    return u
def hugm():
    C=Core(4,k=.8);h=hero((-.34,-.1,0),pi*.58,coat=None);m=mama((.46,.0,0),-pi*.43);l=luna((.05,.62,0),0);light((-1.6,-2.4,2.3),(0,0,1.5),80,.5,(1,.76,.46));light((1.7,1.6,2.8),(0,0,1.5),110,.5,COLD);M=Motes((0,-.2,1.5),(2.4,1.2,2.),90);c=S3(((-.6,-3.0,1.4),(.03,0,1.42)),((-.2,-2.3,1.45),(.05,0,1.48)),28,focus=(0,-.1,1.5),f=1.8)
    def u(k,t,T): M(T);h.pose((1.35,.05),(1.35,.05),head=(.04,.10,-1.2));m.pose((1.30,.0),(1.30,.0),head=(.08,-.14,1.0));l.pose((.6,1.1),(.6,1.1),z=.04*abs(sin(T*6)));h.face('joy',0,1,'shut');m.face('joy',0,1,'shut');l.face('joy',.3,1,'open');h.tear(T,.9);m.tear(T,.9);c(k,T)
    return u
# ------------------------------------------------------------------ 22 23 24
def alldark():
    S=Top(on=.0);ps=[rich1((-1.1,1,0),.3),one_(1,(1.2,1.6,0),-.3),one_(2,(.1,3,0),0)];light((-1.5,-3.4,2.6),(0,1,1.4),110,1.,(.5,.66,1));light((2,4,4),(0,1,1.4),160,.8,COLD);X=[]
    c=S3(((.7,-4.4,1.3),(0,3,2.0)),((.2,-3.4,1.4),(0,3,1.9)),25,focus=(0,1.5,1.5),f=2.4)
    def u(k,t,T): [(p.pose((1.2+.3*sin(T*4+i),.3),(1.2-.3*sin(T*4+i),.3),head=(0,0,.5*sin(T*2+i))),p.face('shock',.3,1,'open',1.1),p.look(sin(T*3+i),.4)) for i,p in enumerate(ps)];c(k,T)
    return u
class Wall:
    """the sky is a wall: blue plates with painted clouds; the middle plate can fall out"""
    def __init__(s,y=1.2,sun_=False):
        air((.03,.045,.08) if not sun_ else (.9,.50,.22),.012 if not sun_ else .0025);world((.14,.20,.36),.65,(.02,.03,.06));box((0,0,-.05),(40,40,.1),mat('pvt',(.66,.56,.42),.7),None,0);box((0,y-.5,.10),(30,.35,.20),GOLD(),None,.03);b=mat('skyp',(.13,.42,.86),.75);w=mat('skyw',(.90,.94,.98),.85);rv=mat('rimS',(.65,.62,.58),.3,.9);s.y=y;s.e=emp((0,y,0));W=2.6;Hh=3.1
        for i in range(-3,4):
            for j in range(4):
                if i==0 and j<2: par=s.e;oy=0
                else: par=None;oy=y
                x=i*W;z=(j+.5)*Hh;e=emp((x,oy,z),par);box((0,0,0),(W-.025,.12,Hh-.025),b,e,.01);r=random.Random(i*7+j);[cyl((dx*(W/2-.12),-.07,dz*(Hh/2-.12)),.035,.04,rv,e,(pi/2,0,0),10) for dx in(-1,1) for dz in(-1,1)]
                if r.random()<.55 or (i==0 and j==0):
                    cx,cz=r.uniform(-.25,.25),r.uniform(.1,.6);[cyl((cx+dx,-.064-.003*q,cz+dz),rr,.012,w,e,(pi/2,0,0),28) for q,(dx,dz,rr) in enumerate(((-.50,0,.22),(-.18,.14,.32),(.20,.08,.28),(.52,-.02,.20),(.05,-.06,.26)))]
        if sun_: 
            sky((.20,.46,.95),(.95,.80,.55),(1,.96,.88),1.,None,cover=.45) if 0 else None;sph((0,60,13.5),(6.5,2,6.5),mat('rsun',(1,.84,.36),.4,emit=1.5),None,seg=40);s.bd=box((0,90,20),(260,.3,160),mat('dawn',(1,.56,.20),1.,emit=1.25),None,0)
def touch():
    W=Wall();l=luna((.15,.35,0),pi-.35);h=hero((-1.0,-.7,0),pi-.4,coat=None);light((-1.6,-2.6,2.6),(0,.5,1.5),85,.7,(1,.80,.55));light((2.4,-1.2,3),(0,1,1.6),60,.6,COLD);c=S3(((2.2,-2.9,1.5),(.15,.8,1.7)),((1.7,-2.0,1.6),(.2,.9,1.8)),27,focus=(.1,.4,1.6),f=2.2)
    def u(k,t,T): q=ease(k*1.5);l.pose((.3+1.6*q,.25),(.1,.1),head=(-.15*q,0,0));h.pose((.1,.1),(.1,.1),head=(-.1,0,0));c(k,T)
    return u
def painted():
    W=Wall();l=luna((-.38,.15,0),.35);hd=mat('skyh',(.13,.42,.86),.6);box((0,0,-.60),(.245,.245,.10),hd,l.arm[1],.03);[sph((.03+.04*i,-.10+.05*i,-.70-.05*i),(.018,.018,.03),hd,l.arm[1],seg=10) for i in range(3)];[tube([(.35+.10*i,1.125,1.75+.03*i),(.38+.10*i,1.12,1.2-.1*(i%2))],.026,mat('skyd',(.05,.07,.13),.9)) for i in range(4)];light((-1.5,-2.5,2.4),(0,.2,1.5),75,.5,(1,.80,.55));light((1.9,-.8,2.8),(0,.6,1.5),60,.5,COLD);c=S3(((.5,-2.5,1.45),(0,.2,1.52)),((.25,-1.9,1.5),(0,.2,1.55)),28,focus=at(l),f=1.5)
    def u(k,t,T): l.pose((.1,.1),(1.85,.10),head=(0,0,0));l.face('shock',0,1,'open',1.08);l.look(.9,.2);c(k,T)
    return u
def push_():
    W=Wall(sun_=True);P_=[hero((-.55,.35,0),pi,coat=None),luna((.55,.35,0),pi),finn((-1.45,.2,0),pi),gregg((1.45,.2,0),pi),rich1((2.35,.1,0),pi),mama((-2.35,.1,0),pi)];light((-1.8,-3.,2.8),(0,.5,1.4),100,.8,(1,.80,.55));E=[box((x,1.14,3.1),(.05,.02,6.2),mat('gap',(1,.62,.18),.5,emit=1.7),None,0) for x in(-1.3,1.3)]+[box((0,1.14,6.2),(2.6,.02,.05),mat('gap'),None,0)];L=light((0,-.5,5.4),(0,-.5,0),60,.9,SUNC);c=S3(((-.9,-4.0,1.3),(0,1,1.6)),((-.3,-3.2,1.5),(0,1,1.7)),27,focus=(0,.3,1.4),f=2.4)
    def u(k,t,T):
        a=sin(T*7);W.e.rotation_euler=(-.03*k-.006*a,0,0);L.data.energy=5+30*k;[setattr(o,'scale',(1+2*k,1,1)) for o in E]
        for i,p in enumerate(P_): p.pose((1.5,.05),(1.5,.05),.25*(1 if i%2 else -1),-.25*(1 if i%2 else -1),lean=(.20+.04*sin(T*7+i*.4),0,0))
        c(k,T);shk(.12*k*sin(T*29))
    return u
def realsun():
    W=Wall(sun_=True);P_=[hero((-.62,-.9,0),pi,coat=None),luna((.62,-.9,0),pi),finn((-2.0,-.8,0),pi),gregg((1.95,-.8,0),pi),mama((-1.3,-1.0,0),pi)];[setattr(p.r.location,'y',p.r.location.y) for p in P_];R_=[ray((x*.3,3.,2.6),(x,-4.,z),1.1,1.7,(1,.66,.24),.10,20) for x,z in((-1.6,.2),(0,.3),(1.6,.2))];L=light((0,6,3.6),(0,-1,.8),10,1.2,(1,.74,.38));G=box((0,40,-.3),(160,70,.1),mat('gr3',(.20,.52,.10),.95),None,0);light((-1.8,-4.5,2.8),(0,-1,1.4),60,1.,(1,.8,.6));c=S3(((.4,-4.8,1.3),(0,4,2.6)),((.1,-6.8,1.5),(0,4,3.0)),25,f=0);M=Motes((0,-1,1.8),(4,3,3.),90)
    def u(k,t,T):
        q=ease((t-.15)/.55);W.e.rotation_euler=(-1.62*q*q,0,0);W.e.location.z=-.35*q;L.data.energy=50+2600*q;[setattr(o,'hide_render',q<.35) for o in R_];M(T);[p.pose((.3+1.2*q,.3+.3*q),(.3+1.2*q,.3+.3*q),head=(-.10*q,0,0)) if i in(0,3) else p.pose((.2,.2),(.2,.2),head=(-.12*q,0,0)) for i,p in enumerate(P_)];c(ease(k),T);shk(.5*max(0,1-abs(t-.75)/.25)*sin(T*31))
    return u
def free_():
    realsky();sun((.75,.55,-.42),4.2,(1,.72,.38),.05);P_=[hero((-.62,-.2,0),.12,coat=None),luna((.0,.05,0),0),mama((.72,-.1,0),-.15),gregg((-1.45,.6,0),.2),finn((1.55,.6,0),-.2)];X=crowd(8,2.2,0,1.1);light((-2.,-3.5,2.4),(0,0,1.4),150,1.,(1,.78,.48));M=Motes((0,-.5,1.6),(4,2,2.6),80);c=S3(((.7,-3.0,1.3),(0,0,1.5)),((-.3,-4.0,1.5),(0,0,1.55)),26,focus=at(P_[1]),f=2.2)
    def u(k,t,T):
        M(T);cheers(X,T)
        for i,p in enumerate(P_): a=.06*sin(T*2+i);p.pose((.3,.45),(.3,.45),head=(-.14,a,0));p.face('joy',0,1,'happy' if i in(0,3) else 'shut' if i==2 else 'open')
        c(ease(k),T)
    return u
# ------------------------------------------------------------------ 25 26 27
def realsky():
    """after the fake sky: morning, the real sun low over the land"""
    S=Top();nosun();S.sun.hide_render=True;sky((.16,.34,.78),(1,.58,.26),(1,.84,.66),.75,None,cover=.50);w3.FOG[0]=((1,.66,.40),.004);sph((4.5,90,17),(7,1,7),mat('rsun',(1,.84,.36),.4,emit=1.5),None,seg=44)
def lastset():
    realsky();sun((.75,.55,-.42),3.,(1,.66,.34),.05)
def bosslook():
    lastset();b=boss((0,0,0),0);X=crowd(6,2.6,pi,1.2);light((-2.,-3.,2.4),(0,0,1.5),110,.8,(1,.74,.44));c=S3(((.9,-4.2,1.1),(0,0,1.5)),((.3,-2.9,1.3),(0,0,1.6)),27,focus=at(b))
    def u(k,t,T): cheers(X,T);b.pose((.05,.08),(.05,.08),head=(.05,0,0));c(k,T)
    return u
def bossmom():
    lastset();b=boss((.60,-1.1,0),pi+.25);m=mama((-.25,1.2,0),.15);light((-2.,-1.6,2.4),(-.2,1.2,1.5),100,.6,(1,.74,.44));light((2.2,-3.,2.4),(.6,-1.1,1.5),60,.6,(1,.74,.44));c=S3(((.10,-3.7,1.65),(-.05,1,1.55)),((-.02,-3.1,1.62),(-.08,1,1.55)),28,focus=at(m),f=1.5)
    def u(k,t,T): b.pose((.05,.08),(.05,.08));m.pose((.15,.1),(.15+.9*ease(k*1.5),-.3*ease(k*1.5)),head=(0,0,0));m.face('happy' if k<.35 else 'shock',0,1,'open',1.05);m.look(.4,.1);c(k,T)
    return u
def maskoff():
    lastset();b=boss((0,0,0),0);light((-1.6,-2.4,2.3),(0,0,1.6),90,.5,(1,.74,.44));light((1.7,-1.2,1.4),(0,0,1.6),14,.5,COLD);c=S3(((.25,-2.1,1.5),(0,0,1.60)),((.05,-1.25,1.6),(0,0,1.68)),28,focus=at(b))
    def u(k,t,T): q=ease((k-.10)/.5);z=ease((k-.72)/.28);b.pose((.05+2.0*q,.0-.45*q),(.05+2.0*q,.0-.45*q),head=(.10+.16*z,0,0));b.mk.location=(0,-.05*z,-.05*z);b.mk.rotation_euler=(.18*z,0,0);b.face('sad',0,1,'shut');c(ease(k),T)
    return u
def nodead():
    lastset();m=mama((0,0,0),.05);light((-1.6,-2.2,2.3),(0,0,1.5),80,.5,(1,.74,.44));light((1.6,-1.,1.6),(0,0,1.5),20,.5,COLD);c=S3(((-.12,-1.75,1.52),(0,0,1.56)),((-.03,-1.2,1.54),(0,0,1.58)),28,focus=at(m))
    def u(k,t,T): a=.015*sin(T*28);m.pose((1.5,-.45),(1.5,-.45),head=(0,a,0),lean=(a*.6,0,0));say(m,'M',T,'cry','open');m.tear(T,1.);c(k,T)
    return u
def dad_():
    """the same hair, the same eyes as Captain"""
    lastset();b=boss((0,0,0),0,mask=False,cut='mess',freckles=True,beard=None);g=boss((0,40,0),0);g.mk.parent=b.arm[1];g.mk.location=(0,-.16,-.66);g.mk.rotation_euler=(.9,0,0);light((-1.6,-2.4,2.3),(0,0,1.6),95,.5,(1,.74,.44));light((1.7,1.2,2.6),(0,0,1.6),80,.5,(1,.6,.3));c=S3(((.35,-2.7,1.45),(0,0,1.55)),((.03,-1.35,1.64),(0,0,1.70)),28,focus=at(b))
    def u(k,t,T): b.pose((.05,.10),(.75,.10),head=(.16*(1-ease(k*2.5)),0,0));b.face('sad',0,1 if k>.2 else .3,'open');b.tear(T,.8);b.look(0,0);c(ease(k),T)
    return u
def _wrap(f):
    def g():
        w3.FOG[0]=None;u=f();finish(.5);return u
    g.__name__=f.__name__;return g
for _s in SH:
    if _s[2]!='last_': globals()[_s[2]]=_wrap(globals()[_s[2]])
