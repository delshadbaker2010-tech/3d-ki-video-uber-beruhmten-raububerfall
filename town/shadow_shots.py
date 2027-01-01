"""shots of "shadow": living shadows on walls and streets, the sister without a shadow, one second of dark"""
from sunc_shots import *
import w3
KEEP=STILL=()
SH=[(0,0,'flys'),(0,3,'yoursh'),(0,5,'alive'),(1,0,'copies'),(1,5,'secret_'),(1,10,'beyou'),(2,0,'rule_'),(2,5,'neverl'),(2,9,'gout'),(3,0,'chill'),(3,4,'shakeh'),(4,0,'gregsh'),(5,0,'notfun'),(6,0,'waved'),(6,5,'notback'),(7,0,'pointing'),(7,3,'sister_'),(8,0,'lookfl'),(8,6,'noshad'),(9,0,'cooked4'),(9,5,'onething'),(10,0,'notlily'),(10,6,'wearing'),(11,0,'blinks'),(11,8,'hatesl'),(11,12,'pizza_'),(12,0,'captq'),(13,0,'nicef'),(14,0,'ranroom'),(14,5,'tiny_'),(15,0,'knock_'),(16,0,'inside_'),(16,9,'scream_'),(16,10,'pastm'),(17,0,'showed'),(17,9,'onedark'),(17,13,'holdh'),(18,0,'grabf'),(18,6,'gregrun'),(19,0,'dontwant'),(20,0,'wide_'),(20,6,'waywide'),(21,0,'gregnow'),(22,0,'lightso'),(23,0,'pulled'),(23,3,'screamed'),(23,5,'letgo'),(24,0,'lback'),(25,0,'foundme'),(26,0,'hadsh'),(26,8,'hugall'),(27,0,'whereq'),(28,0,'floorq'),(28,4,'fortwo'),(29,0,'thatboy'),(29,7,'notme_'),(30,0,'onwall'),(30,6,'lastw')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/shadow/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
DARK=(.010,.010,.030);MOON=(.45,.60,1)
def lily(loc=(0,0,0),rz=0,**k): p=luna(loc,rz,**k);p.r.scale=(.86,)*3;return p
def allo(p): return [o for L in p.obj.values() for o in L]
def nosh(*P):
    """throws no shadow"""
    for p in P:
        for o in allo(p): o.visible_shadow=False
def flat(n,c,e=1.):
    m=mat(n,c,1.,emit=e);b=bs(m);b['Specular IOR Level'].default_value=0;b['Base Color'].default_value=(0,0,0,1);b['Emission Color'].default_value=(*c,1);m['rich']=m['fog']=1;return m
class Pup:
    """a living shadow: a flat dark person on a wall (rot 0) or on the floor (rot -pi/2, falls to +y; yaw turns it)"""
    def __init__(s,who,loc,k=1.15,rot=0,yaw=0,rz=0,eyes=True,col=DARK,**kw):
        p=s.p=who((0,0,0),rz,**kw);s.e=emp(loc,None,(rot,0,yaw));s.e.scale=(k,.012,k);p.r.parent=s.e;m=flat('shadw%.3f'%col[2],col);s.k=k
        for o in allo(p):
            if hasattr(o.data,'materials'): [o.data.materials.__setitem__(i,m) for i in range(len(o.data.materials))]
            o.visible_shadow=o.visible_diffuse=o.visible_glossy=False
        w=flat('shadeye',(.90,.95,1),1.5);s.E=[]
        for d in(-1,1): g=emp((.135*d,-.25,.035),p.f);s.E.append(g);disc(.062,.085,w,g,(0,0,0)).visible_shadow=False
        g=s.M=emp((0,-.25,-.12),p.f);disc(.085,.05,w,g,(0,0,0)).visible_shadow=False;s.eye(1 if eyes else 0);s.mouth(0)
    def eye(s,q,tilt=0,x=0):
        for i,g in enumerate(s.E): g.scale=(1 if q>.02 else 1e-4,1,max(1e-4,q));g.rotation_euler=(0,(-1,1)[i]*tilt,0);g.location.x=.135*(-1,1)[i]+.03*x
    def mouth(s,q,w=1.): s.M.scale=(w if q>.02 else 1e-4,1,max(1e-4,q))
def grin(p,w=.21,b=.10):
    """a smile that is too wide"""
    g=emp((0,-.012,-.085),p.f);n=18;V=[];F=[]
    X=[-w+2*w*i/n for i in range(n+1)]
    for x in X: u=x/w;V+=[(x,0,b*u*u+.006),(x,0,b*u*u-.055*max(0,1-u*u)**.6-.004)]
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)];me=bpy.data.meshes.new('gr');me.from_pydata(V,[],F);w2._obj(me,flat('grw',(.95,.94,.86),.9),g,(0,-.006,0),(0,0,0))
    k=flat('grk',(.02,.01,.015),1.);tube([(V[2*i][0],-.008,V[2*i][2]) for i in range(n+1)],.008,k,g);tube([(V[2*i+1][0],-.008,V[2*i+1][2]) for i in range(n+1)],.008,k,g)
    for i in range(2,n-1,2): box((X[i],-.009,(V[2*i][2]+V[2*i+1][2])/2),(.006,.004,max(.004,V[2*i][2]-V[2*i+1][2])),k,g,0)
    for o in g.children: o.visible_shadow=False
    return g
class Dim:
    """all lamps of the scene together; (q) 1 = as built, 0 = out"""
    def __init__(s,floor=.03): s.L=None;s.f=floor
    def __call__(s,q):
        if s.L is None:
            s.L=[(o.data,'energy',o.data.energy) for o in lib.S.collection.objects if o.type=='LIGHT'];s.M=[]
            for m in bpy.data.materials:
                if m.use_nodes and not m.name.startswith(('shad','gr')):
                    for n in m.node_tree.nodes:
                        if n.type=='BSDF_PRINCIPLED' and n.inputs['Emission Strength'].default_value>.05: s.M.append((n.inputs['Emission Strength'],n.inputs['Emission Strength'].default_value))
            s.S=[(n.inputs['Emission Strength']) for m in bpy.data.materials if m.name.startswith('shadw') for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
            s.W=[(n.inputs[1],n.inputs[1].default_value) for n in lib.S.world.node_tree.nodes if n.type=='BACKGROUND']
        q=s.f+(1-s.f)*q;[setattr(d,a,e*q) for d,a,e in s.L];[setattr(i,'default_value',e*q) for i,e in s.M];[setattr(i,'default_value',e*(.12+.88*q)) for i,e in s.W];[setattr(i,'default_value',.18+.82*q) for i in s.S]
# ------------------------------------------------------------------ places
W=1.28;WL=[0]
def room(c=(.20,.37,.41),k=1.,pics=True,lamp=True):
    """a wall with a warm lamp: the best stage for shadows"""
    WL[0]=1;air(None,0);world((.20,.20,.34),.55);box((0,-2,-.05),(10,7,.1),mat('hf',(.40,.21,.10),.6),None,0);box((0,1.40,4.9),(12,.2,10),mat('vilw%.2f'%c[0],c,.9),None,0);box((0,1.28,.10),(10,.05,.20),mat('vils',(.80,.76,.68),.7),None,.01);box((0,1.28,3.75),(10,.08,.16),mat('vils'),None,.01);light((-1.4,-4.2,3.3),(0,1.3,1.3),330*k,.5,(1,.74,.44));light((2.6,-.6,2.9),(0,0,1.2),55*k,.6,MOON)
    if pics:
        for x,z,a in((-2.3,2.35,(.9,.6,.2)),(2.35,2.2,(.3,.6,.8))): box((x,1.27,z),(.72,.05,.86),mat('sbdp',(.28,.14,.06),.6),None,.02);box((x,1.24,z),(.58,.03,.72),mat('vilp%.1f'%a[0],a,.9),None,0);sph((x,1.225,z-.05),(.14,.01,.16),mat('pfa',(.92,.62,.43),.8),None,seg=16)
def lilyroom(k=1.):
    room((.50,.24,.34),k,False);w=mat('sbdw',(.86,.80,.74),.6);box((2.55,.45,.34),(1.5,1.6,.46),w,None,.04);box((2.55,.40,.64),(1.42,1.5,.24),mat('clob',(.30,.52,.72),.95),None,.08);box((2.55,1.0,.84),(1.0,.40,.20),mat('clow',(.94,.92,.88),.95),None,.08);tube([(-3.4+.75*i,1.2,3.2-.22*(i%2==0)) for i in range(10)],.012,mat('lpc',(.03,.03,.03),.6));[sph((-3.4+.75*i,1.18,3.15-.22*(i%2==0)),.07,mat('blbr%d'%(i%3),((1,.62,.20),(1,.35,.45),(.45,.75,1))[i%3],.4,emit=2.),None,seg=12) for i in range(10)]
    for i,(x,z,c) in enumerate(((-2.0,2.2,(1,.85,.3)),(-2.75,1.75,(.5,.8,.5)),(1.95,2.3,(.6,.75,1)))): box((x,1.28,z),(.52,.02,.64),mat('vilpp',(.94,.92,.86),.9),None,0,(0,.06*(-1)**i,0));sph((x,1.262,z+.08),(.14,.008,.14),mat('vilq%d'%i,c,.9),None,seg=18);box((x,1.262,z-.17),(.30,.008,.04),mat('vilq%d'%i),None,0)
    # teddy
    b=mat('cloted',(.45,.25,.11),.95);[sph((-2.25+dx,.55,z),r,b,None,seg=20) for dx,z,r in((0,.28,.27),(0,.68,.21),(-.17,.85,.08),(.17,.85,.08),(-.25,.36,.10),(.25,.36,.10))];[sph((-2.25+dx,.36,.73),.028,mat('ktx',INK),None,seg=10) for dx in(-.08,.08)]
def brick(k=1.):
    """a house wall on the street at night, lit by a street lamp"""
    WL[0]=1;air(None,0);world((.12,.16,.34),.7,(.010,.016,.045));box((0,-3,-.05),(14,9,.1),mat('pv',(.34,.34,.38),.9),None,0);box((0,1.40,3),(14,.2,7),mat('hw0b',(.42,.24,.18),.9),None,0);box((0,1.25,.16),(14,.10,.32),mat('stwq',(.30,.29,.32),.8),None,.02);light((-1.2,-4.6,3.6),(0,1.3,1.2),430*k,.5,(1,.70,.38));light((3,-1,3.4),(0,0,1.2),90*k,.6,MOON)
    for x in(-3.3,3.3): box((x,1.28,2.5),(1.2,.10,1.6),mat('vils',(.80,.76,.68),.7),None,.02);box((x,1.24,2.5),(1.0,.08,1.4),mat('gl21',(1,.70,.30),.1,emit=1.5),None,0);box((x,1.19,2.5),(.06,.04,1.4),mat('vils'),None,0)
def night(people=0,seed=2):
    air((.030,.045,.11),.010);s=Street('night',cars=False,park=False,bunt=True)
    for d in(-1,1): light((d*4.4,4,3.4),(d*1.5,4,0),190,.3,WARM,'POINT');light((d*4.4,13,3.6),(d*2,13,0),260,.3,WARM,'POINT');light((d*4.4,24,3.6),(d*2,20,0),320,.3,WARM,'POINT')
    s.P=[one_(i*3+seed,(((-1)**i)*(1.5+.62*(i%3)),4.5+2.2*i,0),pi if i%3 else 0) for i in range(people)];return s
def walkers(P,T):
    for i,p in enumerate(P): p.walk(T+i*.3,1.1,.3);p.r.location.y=p.x0.y+(.6 if p.rz else -.6)*T%3;p.face('happy',0,p.idle(T),'open')
def switch(x=0,y=1.2,z=1.5):
    """the big switch of the town"""
    box((x,y,z),(.95,.18,1.25),mat('rimb',(.42,.40,.38),.4,.7),None,.04);box((x,y-.10,z),(.70,.06,.98),mat('rustg',(.10,.11,.12),.5,.5),None,.02);word('TOWN LIGHTS',(x,y-.12,z+.76),.17,mat('sgnl',(1,.70,.25),.5,emit=3.2));[box((x,y-.14,z+d*.30),(.34,.06,.07),mat('gold3',(1,.62,.14),.28,1),None,.01) for d in(-1,1)];e=emp((x,y-.16,z));box((0,-.03,.20),(.07,.07,.42),mat('rimS',(.65,.62,.58),.3,.9),e,.01);sph((0,-.05,.42),.085,mat('vilred',(.85,.05,.03),.35),e,seg=20);return e
def kl(x=0,y=0,e=1.,z=1.5): light((x-1.5,y-2.2,2.5),(x,y,z),60*e,.5,(1,.78,.50));light((x+1.9,y-1.5,2.4) if WL[0] else (x+1.7,y+1.,2.6),(x,y,z),(26 if WL[0] else 60)*e,.5,MOON)
# ------------------------------------------------------------------ 0
def flys():
    s=daystreet();X=[];Q=[]
    for i in range(7):
        x,y=((-1)**i)*(.7+.75*(i%3)),-1+1.9*i;p=one_(i*3+1,(x,y,0),pi if i%2 else 0);nosh(p);q=Pup(lambda l,r,**k:one_(i*3+1,l,r),(x,y,.024+.002*i),1.9,-pi/2,-.45,eyes=False,col=(.030,.026,.060));X.append((p,q))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.5,-6.2,3.0),(0,9,1.5)),24,f=0)
    def u(k,t,T):
        for i,(p,q) in enumerate(X):
            for a in(p,q.p): a.walk(T+i*.3,1.1,.45)
            p.face('happy',0,1,'open');y=p.x0.y+(.7 if p.rz else -.7)*T;p.r.location.y=y;q.e.location.y=y
        c(ease(k),T)
    return u
def _back(cam,rise=0,l=26):
    daystreet();h=hero((0,0,0));nosh(h);q=Pup(hero,(.05,.10,.026),1.25,-pi/2,-1.1,eyes=False,col=(.022,.018,.045));light((-1.7,-2.6,2.4),(0,0,1.4),55,.5,(1,.84,.58));c=S3(*cam,l,focus=at(h),f=2.4);return h,q,c
def yoursh():
    h,q,c=_back((((.7,-3.7,2.9),(.45,.3,.85)),((.5,-3.3,2.5),(.5,.3,.85))))
    def u(k,t,T): [(p.pose((.15,.12),(.3+.1*sin(T*9),2.3+.3*sin(T*9)),head=(0,0,.1*sin(T*3)))) for p in(h,q.p)];h.face('happy',0,1,'open');c(k,T)
    return u
def alive():
    h,q,c=_back((((.5,-3.5,2.2),(.4,.3,1.05)),((.25,-2.9,1.45),(.22,.4,1.45))))
    def u(k,t,T):
        e=back(t/.55);q.e.rotation_euler=(-pi/2*(1-min(1.03,e)),0,-1.1*(1-ease(t/.5)));q.e.location=(.05+.60*ease(t/.5),.10+.35*ease(t/.5),.026);h.pose((.15,.12),(.2,.15),head=(0,0,.0));q.p.pose((1.1*ease(t*1.6),.5),(1.1*ease(t*1.6),.5),head=(0,.12*sin(T*3),0));q.eye(ease((t-.35)/.15),.35);q.mouth(ease((t-.5)/.2)*.5,1.2);h.face('happy',0,h.idle(T),'open');c(k,T)
    return u
# ------------------------------------------------------------------ 1
def duo(cam,l=26,hx=-.55,sx=.62,set_=room,rz=0,k=1.15,f=1.6,eyes=False,**kw):
    set_(**kw);h=hero((hx,-.1,0),rz);nosh(h);q=Pup(hero,(sx,W,0),k,eyes=eyes,rz=rz);c=S3(*cam,l,focus=at(h),f=f);return h,q,c
def copies():
    h,q,c=duo((((.5,-4.6,1.3),(0,0,1.35)),((-.2,-3.9,1.3),(0,0,1.38))))
    def u(k,t,T):
        j=int(T*3.2)%4;a=((.1,2.5),(2.8,.1),(.1,1.5),(1.5,.3))[j];b=((2.8,.1),(.1,2.5),(.1,1.5),(.2,.8))[j]
        for p in(h,q.p): p.pose(a,b,head=(0,0,(.15,-.15,0,.1)[j]),z=.05*abs(sin(T*10)))
        h.face('joy',.2,1,'open');c(k,T)
    return u
def secret_():
    h,q,c=duo((((.0,-4.0,1.4),(.0,0,1.45)),((.05,-3.1,1.5),(.0,0,1.55))),27,-.62,.66,k=1.25)
    def u(k,t,T): h.pose((.15,.1),(.15,.1),head=(0,0,-.25));h.face('happy',0,h.idle(T),'open');h.look(-.8);e=ease(t*2.5);q.e.location.x=.66-.22*ease(k);q.p.pose((.2,.1),(.2,.1),head=(0,.25*e,.0),lean=(0,-.14*e,0));q.eye(e*.55,.45,-.8);c(k,T)
    return u
def beyou():
    h,q,c=duo((((0,-3.4,1.0),(.0,0,1.65)),((.0,-2.9,1.0),(.0,0,1.80))),26,0,.0,k=1.85,eyes=True)
    def u(k,t,T): e=ease(t*2.2);h.pose((.12,.1),(.12,.1));h.face('happy',0,1,'open');q.p.pose((1.5,-.1+1.6*e),(1.5,-.1+1.6*e),head=(0,.1*sin(T*6),0));[setattr(a,'rotation_euler',(0,(1,-1)[i]*(2.0*e+.15*sin(T*14+i)),0)) for i,a in enumerate(q.p.arm)];q.eye(1.1,.5);q.mouth(.3+.9*e,1.5);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 2
def rule_():
    s=night(8);c=S3(((-1.6,-9,6.5),(0,12,2.0)),((-.3,-5,3.2),(0,14,3.0)),24,f=0)
    def u(k,t,T): walkers(s.P,T);c(ease(k),T)
    return u
def neverl():
    brick(.5);po=mat('lpo',(.06,.06,.07),.35,.6);L=emp((0,.2,2.3));cyl((0,0,-1.3),.05,2.1,po,L,v=14);box((0,0,.36),(.56,.56,.08),po,L,.02);box((0,0,-.30),(.46,.46,.08),po,L,.02);[box((dx*.22,dy*.22,.02),(.035,.035,.62),po,L,0) for dx in(-1,1) for dy in(-1,1)];b=sph((0,0,0),.15,mat('blbx',(1,.66,.25),.4,emit=3.),L,seg=24);l=light((0,-.1,2.3),(0,0,0),90,.15,WARM,'POINT');m=bs(b.data.materials[0])['Emission Strength'];c=S3(((.3,-2.6,1.7),(0,0,2.3)),((.1,-1.7,1.95),(0,0,2.34)),30,focus=(0,.1,2.3),f=1.2)
    def u(k,t,T): q=1 if k<.45 else (.15 if sin(T*41)+sin(T*67)>.2 else .9);m.default_value=3*q;l.data.energy=90*q;c(k,T)
    return u
def gout():
    s=night(0);Q=[Pup(lambda l,r,**k:one_(i,l,r),(((-1)**i)*(.45+.72*(i%4)),1.5+1.1*(i//2),.0),1.0+.05*(i%3),eyes=False,col=(.006,.006,.016)) for i in range(10)];D_=Dim(.02);c=S3(((.2,-4.2,1.4),(0,5,1.7)),((0,-3.2,1.35),(0,5,1.7)),25,f=0)
    def u(k,t,T):
        D_(1 if t<.12 else 0)
        for i,q in enumerate(Q): q.e.hide_render=False;[setattr(o,'hide_render',t<.12) for o in allo(q.p)];q.eye(ease((t-.25-.05*i)/.1),.4);q.p.pose((.2,.2),(.2,.2),head=(0,.15*sin(T*2+i),0))
        c(k,T)
    return u
# ------------------------------------------------------------------ 3
def chill():
    h,q,c=duo((((-.5,-4.0,1.2),(0,0,1.4)),((0,-3.3,1.3),(.05,0,1.45))),27,-.62,.60,eyes=True)
    def u(k,t,T): a=ease(t*3);h.pose((.1,.1),(.9*a,-.5*a),lean=(0,.10*a,0),head=(-.1,0,.2));h.face('happy',0,1,'open');h.look(.8);q.p.pose((.9*a,-.5*a),(.1,.1),lean=(0,-.10*a,0),head=(-.10*a+.08*sin(T*8),0,0));q.eye(.55,0,-.6);q.mouth(.35,1.1);c(k,T)
    return u
def shakeh():
    h,q,c=duo((((.25,-3.8,1.35),(.05,0,1.35)),((.05,-3.1,1.35),(.05,0,1.35))),28,-.72,.80,eyes=True,rz=0);h.r.rotation_euler[2]=pi/2+.35;h.r.location.y=.55;q.p.r.rotation_euler[2]=-pi/2+.25;S_=tw(3,8,'shakeh')
    def u(k,t,T):
        d=t-S_;b=1 if d>0 else 0;f=1.55+.35*sin(T*14)*(1-b);x=.10*abs(sin(T*14))*(1-b)
        for p in(h,q.p): p.pose((f,-.05),(f if not b else 2.9,.2),z=.10*b*abs(sin(d*9)),head=(-.1*b,0,0))
        h.face('joy',.3,1,'happy' if b else 'open');q.eye(0);q.mouth(0);h.r.location.x=-.72+x;q.e.location.x=.80-x;c(k,T)
    return u
# ------------------------------------------------------------------ 4 5
def _greg(cam,l=27):
    brick();g=gregg((-.72,-.1,0),.1);nosh(g);q=Pup(gregg,(.68,W,0),1.3,eyes=False);w=flat('shadgl',(.92,.95,1),1.4);e=emp((0,-.3,.035),q.p.f);[setattr(box((.135*d,0,0),(.21,.02,.12),w,e,0),'visible_shadow',False) for d in(-1,1)];setattr(box((0,0,.03),(.1,.02,.03),w,e,0),'visible_shadow',False);M_=mat('aurs',(1,.80,.15),.4,emit=1.6);a=emp((.62,1.2,2.70));word('+9999 AURA',(0,0,0),.30,M_,a);b=emp((-.72,-.1,1.98));word('-9999 AURA',(0,0,0),.20,mat('aurr',(1,.10,.06),.4,emit=1.5),b);return g,q,a,b,S3(*cam,l,focus=at(g),f=2.2)
def flex(q,T):
    q.p.pose((.1,.1),(.1,.1),head=(-.08,.10*sin(T*4),0),lean=(0,.08*sin(T*4),0),z=.03*abs(sin(T*8)))
    for i,a in enumerate(q.p.arm): a.rotation_euler=(0,(1,-1)[i]*(1.9+.5*sin(T*4+i*1.6)),0)
def gregsh():
    g,q,a,b,c=_greg((((-.4,-4.9,1.3),(0,0,1.5)),((.1,-4.0,1.4),(.05,0,1.62))));A=tw(4,5,'gregsh')
    def u(k,t,T): flex(q,T);g.pose((.1,.05),(.1,.05),head=(.12,0,-.2));g.face('neutral',0,g.idle(T),'open');g.look(.8,.3);a.scale=(max(.001,back(t/.3)),)*3;b.scale=(max(.001,back((t-A)/.3)),)*3;c(k,T)
    return u
def notfun():
    g,q,a,b,c=_greg((((.1,-3.0,1.4),(-.35,0,1.5)),((-.2,-2.5,1.45),(-.45,0,1.55))),28);b.scale=(.001,)*3;a.scale=(.001,)*3
    def u(k,t,T): flex(q,T);g.r.rotation_euler[2]=.35;g.pose((.9+.2*sin(T*12),.3),(.9-.2*sin(T*12),.3),head=(.02,0,.1*sin(T*8)));say(g,'G',T,'angry','open');c(k,T)
    return u
# ------------------------------------------------------------------ 6 7
def waved():
    h,q,c=duo((((.4,-4.3,1.3),(0,0,1.4)),((.1,-3.6,1.35),(0,0,1.45))),27,-.62,.60,k=1.2);w=tw(6,4,'waved')
    def u(k,t,T): e=ease((t-w+.15)/.2);h.r.rotation_euler[2]=.9;h.pose((.1,.1),(.3*e,.1+2.4*e+.3*sin(T*11)*e),head=(0,0,.0));h.face('happy',0,1,'open');h.look(.7);q.p.pose((.1,.1),(.1,.1));c(k,T)
    return u
def notback():
    h,q,c=duo((((.1,-3.9,1.4),(.05,0,1.45)),((.2,-3.0,1.5),(.15,0,1.58))),27,-.52,.62,k=1.2,eyes=True);w=tw(6,8,'notback')
    def u(k,t,T): a=1-ease((t-w)/.4);h.r.rotation_euler[2]=1.1;h.pose((.1,.1),(.3*a,.1+2.4*a+.3*sin(T*11)*a));h.face('neutral' if t<w else 'shock',0,1,'open');h.look(.8);q.p.pose((.1,.1),(.1,.1),head=(0,.0,0));q.eye(ease((t-w)/.12),0,0);c(k,T)
    return u
def pointing():
    h,q,c=duo((((-.1,-4.0,1.4),(.12,0,1.45)),((.2,-3.7,1.45),(.25,0,1.5))),27,-.65,.50,k=1.2,eyes=True)
    def u(k,t,T): e=back(t/.35);h.r.rotation_euler[2]=1.0;h.pose((.1,.1),(.1,.1));h.face('shock',.2,1,'open');h.look(.9);q.p.pose((.1,.1),(.1,.1),head=(0,0,0));q.p.arm[1].rotation_euler=(0,-1.55*e+.04*sin(T*20),0);q.eye(1.1,-.3,.8);c(k,T)
    return u
def sister_():
    room(pics=False);l=lily((1.25,-.3,0),0);nosh(l);h=hero((-1.0,-.2,0),.9);nosh(h);q=Pup(hero,(-.25,W,0),1.2);w=mat('sbde',(.38,.22,.11),.7);box((1.25,-.95,.58),(1.5,.7,.08),w,None,.02);[box((1.25+.62*d,-.95,.28),(.09,.5,.56),w,None,.01) for d in(-1,1)];c=S3(((-.9,-4.3,1.4),(-.1,0,1.35)),((.9,-3.3,1.3),(1.1,0,1.2)),27,focus=at(l),f=1.8);pz((1.25,-.95,.63))
    def u(k,t,T): q.p.pose((.1,.1),(.1,.1));q.p.arm[1].rotation_euler=(0,-1.55,0);q.eye(1.,-.3,.8);h.pose((.1,.1),(.1,.1));h.face('shock',0,1,'open');h.look(.9);l.pose((.8,-.2),(.8,-.2));l.face('happy',0,1,'open');c(ease(k*1.3),T)
    return u
def pz(loc,s=1.):
    e=emp(loc);e.scale=(s,)*3;cyl((0,0,.015),.42,.02,mat('vilpl',(.90,.90,.92),.3),e,v=36);cyl((0,0,.045),.36,.045,mat('cru',(.72,.40,.14),.8),e,v=36,bev=.015);cyl((0,0,.068),.32,.02,mat('chs',(.98,.72,.20),.5),e,v=36);[cyl((.20*cos(a),.20*sin(a),.082),.058,.014,mat('pep',(.70,.10,.05),.5),e,v=16) for a in(0,1.05,2.1,3.14,4.2,5.25)];return e
# ------------------------------------------------------------------ 8 9 10
def lookfl():
    room();h=hero((0,0,0));nosh(h);q=Pup(hero,(.55,W,0),1.2,eyes=False);kl(0,0,.6);c=S3(((.2,-2.1,1.3),(0,0,1.5)),((.05,-1.6,1.4),(0,0,1.56)),28,focus=at(h))
    def u(k,t,T): e=ease(t*2.);h.pose((.1,.1),(.1,.1),head=(.34*e,0,0));h.face('shock' if k>.5 else 'neutral',0,1,'open');h.look(.3,-1.2*e);c(k,T)
    return u
def noshad():
    room();P_=[(hero,-1.0),(mama,1.0)];X=[]
    for f_,x in P_: p=f_((x,.1,0));nosh(p);X.append(p);Pup(f_,(x,-.02,.026),1.0,-pi/2,-2.75,eyes=False)
    l=lily((0,-.1,0));nosh(l);light((0,-1.5,4.2),(0,.2,0),60,.35,(1,.86,.62));c=S3(((0,-5.0,3.7),(.1,-.5,.5)),((0,-4.0,3.0),(.05,-.45,.5)),26,f=0);w=tw(8,9,'noshad')
    def u(k,t,T):
        for p in X: p.pose((.1,.1),(.1,.1));p.face('neutral',0,p.idle(T),'open')
        l.pose((.1,.1),(.1,.1),head=(-.25*ease((t-w)*3),0,0));l.face('happy',0,1,'open');c(ease(k*1.3),T)
    return u
def cooked4():
    room();h=hero((0,0,0));nosh(h);kl();Pup(hero,(.55,W,0),1.2,eyes=True).p.pose((2.7,.3),(2.7,.3));c=S3(((-.3,-2.3,1.4),(0,0,1.52)),((-.05,-1.35,1.5),(0,0,1.58)),28,focus=at(h))
    def u(k,t,T): h.pose((1.9,-.45),(1.9,-.45),head=(0,.06*sin(T*22),.05*sin(T*18)));h.face('shock',.5+.3*sin(T*20),1,'open',1.1);c(ease(k*1.5),T)
    return u
def onething():
    lilyroom(.8);l=lily((0,0,0));nosh(l);q=Pup(lily,(.0,W,0),1.55,eyes=True);D_=Dim(.02);c=S3(((.2,-3.8,1.3),(0,0,1.35)),((0,-2.9,1.3),(0,0,1.45)),27,focus=at(l),f=2.);n=tw(9,9,'onething')
    def u(k,t,T): D_(1 if k<.45 or k>.72 else 0);l.pose((.1,.1),(.1,.1));l.face('happy',0,1,'open');f=k>.6;q.p.pose((.1,.1),(.1,.1));q.eye(1.1,.4);[setattr(o,'hide_render',False) for o in allo(q.p)];[a.__setattr__('rotation_euler',(0,(1,-1)[i]*(.3+2.0*ease(k*2)),0)) for i,a in enumerate(q.p.arm)];c(k,T)
    return u
def notlily():
    room(k=.75);l=lily((0,0,0));nosh(l);light((.9,-2.0,.5),(0,0,1.25),16,.4,(1,.5,.35));c=S3(((.4,-2.9,1.1),(0,0,1.25)),((.05,-1.5,1.25),(0,0,1.33)),28,focus=lambda:(0,-.25,1.3))
    def u(k,t,T): l.pose((.08,.08),(.08,.08),head=(.08,.20*ease(k*1.2),0));l.face('happy',0,1,'open');l.look(0,.2);c(ease(k),T)
    return u
def wearing():
    room(k=.6);l=lily((0,0,0));nosh(l);q=Pup(lily,(0,-.48,0),1.0,eyes=True,col=(.012,.008,.030));g=grin(l,.20,.10);light((.9,-2.0,.5),(0,0,1.25),14,.4,(1,.3,.2));c=S3(((.05,-1.6,1.25),(0,0,1.30)),((0,-1.15,1.28),(0,0,1.33)),28,focus=lambda:(0,-.3,1.3))
    def u(k,t,T):
        on=(.30<k<.40) or (.50<k<.86);[setattr(o,'hide_render',not on) for o in allo(q.p)];q.eye(1.15 if on else 0,.45);q.mouth(.9 if on else 0,1.5)
        for p in(l,q.p): p.pose((.08,.08),(.08,.08),head=(0,.12*sin(T*3),0))
        l.face('happy',0,1,'open',1.05);l.mo.scale=(1e-4,)*3;c(k,T)
    return u
# ------------------------------------------------------------------ 11
def blinks():
    room();l=lily((.35,0,0));m=mama((-.55,.25,0));nosh(l,m);Pup(mama,(-.35,W,0),1.2,eyes=False);kl(.1,0,.5);c=S3(((.1,-3.2,1.3),(0,0,1.35)),((.35,-1.5,1.28),(.33,0,1.33)),28,focus=lambda:(.35,-.25,1.3))
    def u(k,t,T): m.pose((.1,.1),(.1,.1),head=(0,0,.2));m.face('happy',0,.1 if (T*1.6)%1<.25 else 1,'open');l.pose((.1,.1),(.1,.1));l.face('happy',0,1,'open',1+.14*ease(k));c(ease(k*1.2),T)
    return u
def hatesl():
    room(pics=False);e=emp((.55,-.2,.0));w=mat('sbde',(.38,.22,.11),.7);box((0,0,.40),(.8,.6,.80),w,e,.03);cyl((0,0,1.0),.05,.36,GOLD(),e,v=14);sm_=bs(cyl((0,0,1.30),.27,.38,mat('lshx',(1,.78,.42),.7,emit=2.6),e,v=30,r2=.16).data.materials[0])['Emission Strength'];L=light((.55,-.35,1.4),(0,0,0),42,.2,WARM,'POINT');l=lily((-.35,-.1,0),.9);nosh(l);b=emp((0,0,-.58),l.arm[1]);box((0,0,0),(.10,.10,.40),mat('rimS',(.65,.62,.58),.3,.9),b,.02);H_=box((0,0,-.26),(.40,.24,.22),mat('vilham',(.90,.18,.20),.5),b,.04);c=S3(((-.3,-3.5,1.4),(.1,0,1.15)),((.05,-2.8,1.35),(.15,0,1.2)),28,focus=at(l),f=1.8);D_=Dim(.25)
    def u(k,t,T):
        q=ease((k-.35)/.12);l.pose((.2,.1),(2.8-1.55*q,0),head=(.05,0,0));l.face('angry',0,1,'open');z=1-.55*q;e.scale=(1,1,1);D_(1 if k<.47 else 0);e.rotation_euler=(0,.5*q*(k>.45),0);c(k,T)
        if .47<k<.6: shk(.10*sin(T*60)*(1-k))
    return u
def pizza_():
    room();l=lily((0,0,0));nosh(l);w=mat('sbde',(.38,.22,.11),.7);box((0,-.62,.74),(2.2,.8,.08),w,None,.02);pz((-.05,-.62,.79),.95);fo=emp((0,-.06,-.60),l.arm[1],(.9,0,0));s=mat('rimS',(.65,.62,.58),.3,.9);cyl((0,0,0),.020,.50,s,fo,v=10);box((0,0,-.30),(.16,.02,.12),s,fo,.01);[box((-.06+.04*i,0,-.41),(.016,.018,.16),s,fo,0) for i in range(4)];g=gregg((1.15,.35,0),-.5);nosh(g);Pup(gregg,(1.5,W,0),1.2,eyes=False);kl(0,0,.5);c=S3(((-.3,-2.9,1.6),(.2,0,1.2)),((.1,-2.2,1.5),(.15,0,1.25)),28,focus=at(l),f=1.8)
    def u(k,t,T): z=.5+.5*sin(T*6);l.pose((.9,-.1),(1.0+.35*z,-.15),head=(.15,0,0));l.face('happy',0,1,'open');l.look(0,-.6);g.pose((1.9,-.4),(1.9,-.4),head=(0,.1*sin(T*15),0));g.face('shock',.4,1,'open');g.look(-.8,-.5);c(k,T)
    return u
# ------------------------------------------------------------------ 12 13
def captq():
    room(k=.6);l=lily((0,0,0));nosh(l);light((.5,-2.,.5),(0,0,1.25),12,.4,(1,.45,.3));c=S3(((-.5,-2.7,1.0),(0,0,1.22)),((-.1,-1.7,1.2),(0,0,1.30)),28,focus=lambda:(0,-.25,1.3))
    def u(k,t,T): l.pose((.08,.08),(.08,.08),head=(0,.32*ease((k-.1)*2.5),0));say(l,'L',T,'neutral','open');l.look(0,.1);c(k,T)
    return u
def nicef():
    room();h=hero((0,0,0));nosh(h);q=Pup(hero,(.75,W,0),1.2,eyes=True);kl();c=S3(((.35,-2.8,1.4),(.15,0,1.48)),((.3,-2.4,1.45),(.15,0,1.52)),28,focus=at(h));b=tw(13,1,'nicef')
    def u(k,t,T): e=back((t-b)/.3);h.pose((.1,.1),(1.2*e,.5*e),head=(0,0,.05*sin(T*9)));h.face('joy' if t>b else 'neutral',.3*(t>b),1,'open');h.look(.5*sin(T*9));q.p.pose((1.9,-.4),(.1,.1),head=(.1,.1*sin(T*3),0));q.p.arm[0].rotation_euler=(0,2.35,0);q.eye(.5,-.3);c(k,T)
    return u
# ------------------------------------------------------------------ 14 15 16
def ranroom():
    room();h=hero((-2.4,-.2,0),pi/2);nosh(h);q=Pup(hero,(-2.1,W,0),1.2,rz=pi/2,eyes=False);c=S3(((.2,-4.2,1.3),(-.6,0,1.3)),((.6,-3.8,1.3),(1.,0,1.3)),27,f=0)
    def u(k,t,T):
        x=-2.4+4.6*k;[run(p,T,2.8) for p in(h,q.p)];h.r.location.x=x;q.e.location.x=x+.25;h.face('shock',.3,1,'open');c(k,T)
    return u
def tiny_():
    lilyroom();q=Pup(lily,(.1,W,.25),.72,eyes=True);h=hero((-.95,-1.0,0),pi-.6);nosh(h);c=S3(((-.5,-4.9,1.9),(0,1.2,1.3)),((.25,-3.1,1.5),(.1,1.2,1.05)),26,focus=(0,1.2,1.1),f=2.)
    def u(k,t,T): h.pose((.15,.12),(.15,.12));q.p.pose((.1,.1),(.1,.1),head=(0,.08*sin(T*2),0));q.eye(.9,-.45);c(ease(k),T)
    return u
def knock_():
    lilyroom(.9);q=Pup(lily,(.1,W,.25),.95,eyes=True);c=S3(((.3,-1.6,1.25),(.1,1.2,1.1)),((.15,-.9,1.2),(.1,1.2,1.15)),28,focus=(.1,1.2,1.1),f=2.);w=tw(15,2,'knock_')-.1
    def u(k,t,T): b=max(0,sin((t-w)*2*pi/.35)) if t>w-.1 else 0;q.p.pose((.1,.1),(.1,.1),head=(0,.08,0));q.p.arm[0].rotation_euler=(0,2.5,0);q.p.arm[1].rotation_euler=(0,-2.3-.5*b,0);q.eye(1,-.5);q.mouth(.0);c(k,T);shk(.02*b)
    return u
def inside_():
    lilyroom();q=Pup(lily,(.42,W,.1),1.0,eyes=True);h=hero((-.72,.60,0),pi-.75);nosh(h);c=S3(((.9,-2.6,1.45),(-.10,1.,1.2)),((.6,-1.9,1.4),(-.10,1.1,1.25)),27,focus=(-.2,1.,1.3),f=1.8)
    def u(k,t,T): e=ease(t*2);h.r.rotation_euler[2]=pi-1.15;h.pose((.1,.1),(1.35*e,.05),head=(0,0,.35));h.face('cry',0,h.idle(T),'open');h.tear(T,1);q.p.pose((.1,.1),(.1,.1),head=(0,-.15,0));q.p.arm[0].rotation_euler=(0,1.55*e,0);q.eye(1,-.5,-.6);c(k,T)
    return u
def scream_():
    lilyroom(.6);q=Pup(lily,(.0,W,.25),1.25,eyes=True);c=S3(((.1,-1.2,1.5),(0,1.2,1.35)),((0,-.5,1.45),(0,1.2,1.42)),28,f=0)
    def u(k,t,T): q.p.pose((.1,.1),(.1,.1),head=(0,.2*sin(T*22),0));[setattr(a,'rotation_euler',(0,(1,-1)[i]*(2.4+.35*sin(T*26+i*2)),0)) for i,a in enumerate(q.p.arm)];q.eye(1.2,-.55);q.mouth(1.7+.4*sin(T*30),.9);c(ease(k*2),T);shk(.03*sin(T*50))
    return u
def pastm():
    lilyroom();q=Pup(lily,(.1,W,.25),.95,eyes=True);m=mama((1.9,.1,0),-pi/2);nosh(m);b=box((0,-.55,1.0),(.62,.46,.34),mat('clobk',(.80,.62,.36),.9),m.r,.04);[box((.1*i-.1,-.55,1.2),(.2,.3,.12),mat('cloq%d'%i,((.8,.3,.3),(.3,.5,.8),(.9,.9,.85))[i],.95),m.r,.05) for i in range(3)];c=S3(((.2,-3.6,1.4),(.1,1.2,1.2)),((.1,-3.2,1.4),(.0,1.2,1.25)),27,focus=(0,.8,1.2),f=2.4)
    def u(k,t,T): x=2.1-3.9*k;m.walk(T,1.,.5);m.r.location.x=x;m.arm[0].rotation_euler=m.arm[1].rotation_euler=(-1.2,0,0);m.face('joy',.2*abs(sin(T*6)),1,'happy');q.p.pose((.1,.1),(.1,.1),head=(0,0,0));[setattr(a,'rotation_euler',(0,(1,-1)[i]*(2.4+.4*sin(T*18+i*2)),0)) for i,a in enumerate(q.p.arm)];q.eye(1,-.5,max(-1,min(1,x)));q.mouth(1.3,.9);c(k,T)
    return u
# ------------------------------------------------------------------ 17
def showed():
    lilyroom();h=hero((-.9,-.3,0),pi-.6);nosh(h);q=Pup(hero,(.10,W,0),1.15,eyes=True);r=Pup(lily,(1.15,W,.0),1.0,eyes=True);c=S3(((-.3,-4.1,1.5),(.1,1.,1.35)),((.25,-3.1,1.45),(.35,1.,1.35)),27,focus=(.3,1.2,1.3),f=2.2)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(0,0,.3));q.p.pose((.1,.1),(.1,.1),head=(0,.1*sin(T*5),0));e=ease(t*1.6);q.p.arm[0].rotation_euler=(0,(1.0+.4*sin(T*8))*e+.1,0);q.p.arm[1].rotation_euler=(0,-.1-2.1*e,0);q.eye(1,0,.4);r.p.pose((.1,.1),(.1,.1),z=.06*abs(sin(T*7)));r.eye(1,-.2,-.6);c(k,T)
    return u
def onedark():
    lilyroom();q=Pup(hero,(-.55,W,0),1.2,eyes=True);r=Pup(lily,(.60,W,.0),1.1,eyes=True);D_=Dim(.02);w=tw(17,12,'onedark');c=S3(((.1,-3.0,1.4),(0,1.2,1.35)),((0,-2.5,1.4),(0,1.2,1.35)),27,f=0)
    def u(k,t,T): D_(1 if t<w-.05 else 0);q.p.pose((.1,.1),(.1,.1));r.p.pose((.1,.1),(.1,.1));q.p.arm[0].rotation_euler=(0,2.9,0);q.eye(1);r.eye(1);c(k,T)
    return u
def holdh():
    lilyroom();q=Pup(hero,(-.60,W,0),1.15,eyes=True);r=Pup(lily,(.62,W,.0),1.15,eyes=True);c=S3(((.1,-2.6,1.3),(0,1.2,1.25)),((0,-1.5,1.15),(0,1.2,1.15)),27,f=0);w=tw(17,16,'holdh')
    def u(k,t,T): e=ease(t*2.4);b=.03*sin(T*26)*(t>w);q.p.pose((.1,.1),(.1,.1));r.p.pose((.1,.1),(.1,.1));q.p.arm[1].rotation_euler=(0,-.1-1.15*e+b,0);r.p.arm[0].rotation_euler=(0,.1+1.15*e+b,0);q.e.location.x=-.60+.02*e;q.eye(1,0,.6);r.eye(1,0,-.6);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 18 - 22
def _pair(cam,l=27,g=False,people=0,dark=False,f=1.8,hz=pi/2-.2,lz=-pi/2+.2,sh=True,x=.52):
    """Captain and the false Lily in the middle of the street, hand in hand"""
    s=night(people);h=hero((-x,0,0),hz);a=lily((x-.02,0,0),lz);nosh(h,a);q=Pup(hero,(-x,.15,.026),1.15,-pi/2,.35,eyes=False) if sh else None;G=grin(a,.20,.10) if g else None;kl(0,0,.9,1.3);c=S3(*cam,l,focus=(0,0,1.3),f=f);h.q=q;return s,h,a,G,c
def hands(h,a,T,v=0):
    b=v*sin(T*31);h.pose((1.28+b*.1,-.02),(1.28-b*.1,-.02));a.pose((1.38+b*.1,-.02),(1.38-b*.1,-.02))
    if h.q: h.q.p.pose((.1,.1),(.1,.1));h.q.p.arm[0].rotation_euler=(0,1.4,0)
def grabf():
    s,h,a,G,c=_pair((((-1.6,-3.9,1.6),(0,0,1.1)),((-.6,-3.1,1.3),(0,0,1.2))),people=4)
    def u(k,t,T): e=back(t/.35);h.r.location.x=-1.3+.78*min(1,e);hands(h,a,T,.3);h.face('angry',0,1,'open');a.face('shock' if k<.6 else 'neutral',0,1,'open');walkers(s.P,T);c(k,T)
    return u
def gregrun():
    s=night(0);g=gregg((0,2,0));nosh(g);q=Pup(gregg,(0,2,.026),1.1,-pi/2,.5,eyes=False);c=S3(((.5,-3.5,.7),(0,2,1.2)),((.2,-2.6,.8),(0,1.,1.2)),25,focus=at(g),f=2.);light((-1.5,-3,2.6),(0,0,1.3),90,.5,(1,.78,.50))
    def u(k,t,T): y=3.4-3.6*k;[run(p,T,2.9) for p in(g,q.p)];g.r.location.y=y;q.e.location.y=y;g.face('shock',.4,1,'open');c(k,T)
    return u
def dontwant():
    s,h,a,G,c=_pair((((-.35,-2.1,1.45),(.42,0,1.25)),((.0,-1.45,1.42),(.45,0,1.30))),28,hz=pi/2+.2,lz=-pi/2+.95,f=1.4);light((.5,-1.6,.3),(.5,0,1.3),10,.3,(1,.35,.2))
    def u(k,t,T): hands(h,a,T);a.h.rotation_euler=(.10,.16*ease(k*1.5),0);say(a,'L',T,'neutral','open');a.look(-.5,.2);c(k,T)
    return u
def _wide(z0,z1,l):
    s=night(0);a=lily((0,0,0),0);nosh(a);G=grin(a,.24,.14);light((.5,-1.8,.4),(0,0,1.3),22,.3,(1,.40,.22));light((-1.3,-1.8,2.2),(0,0,1.3),22,.4,MOON);light((1.2,1.2,2.4),(0,0,1.3),60,.4,MOON);c=S3(((.25,-z0,1.15),(0,0,1.27)),((.0,-z1,1.27),(0,0,1.32)),l,focus=lambda:(0,-.25,1.3),f=1.4);return a,G,c
def wide_():
    a,G,c=_wide(2.3,1.5,28);w=tw(20,2,'wide_')
    def u(k,t,T): e=ease((t-.1)/max(.4,w+.5));a.pose((.1,.1),(.1,.1),head=(.06,.10*e,0));a.face('neutral',0,1,'open');a.mo.scale=(1e-4,)*3;G.scale=(.35+.55*e,1,.25+.6*e);c(k,T)
    return u
def waywide():
    a,G,c=_wide(1.4,.98,29);e_=flat('shadeye2',(1,.55,.25),1.6);[disc(.034,.045,e_,g,(0,-.03,0)) for g in a.ir]
    def u(k,t,T): e=back(t/.3);a.pose((.1,.1),(.1,.1),head=(.10,.10+.30*ease(k*1.6),0));a.face('neutral',0,1,'open',1.05);a.mo.scale=(1e-4,)*3;G.scale=(.9+.35*e,1,.9+.45*e);c(k,T)
    return u
def gregnow():
    s,h,a,G,c=_pair((((-.1,-2.4,1.4),(-.45,0,1.5)),((-.35,-1.6,1.45),(-.5,0,1.55))),28,hz=.35,f=1.4,sh=False)
    def u(k,t,T): hands(h,a,T,.6);h.h.rotation_euler=(-.1,0,-.2);h.pose((.9,.35),(.5,.2),head=(-.12,0,-.1));say(h,'K',T,'angry','open');h.mo.scale=(1.2,1,1.5) if t<1.1 else h.mo.scale;c(ease(k*2),T)
    return u
def lightso():
    brick();e=switch(.45,1.22,1.5);g=gregg((-.35,.15,0),pi-.75);nosh(g);q=Pup(gregg,(-1.25,W,0),1.2,eyes=False);D_=Dim(.03);w=tw(22,2,'lightso')+.22;c=S3(((1.4,-3.0,1.5),(.0,.6,1.5)),((.95,-2.4,1.5),(.05,.6,1.5)),27,focus=(0,.3,1.5),f=2.2)
    def u(k,t,T): p=ease((t-w+.14)/.14);e.rotation_euler=(pi*p*.88+.25,0,0);g.r.rotation_euler[2]=pi-1.55+.55;g.pose((.2,.2),(2.3-1.15*p,-.35),head=(0,0,.75));say(g,'G',T,'joy','open');D_(1 if t<w else 0);q.p.pose((.1,.1),(2.3-1.1*p,.1));c(k,T)
    return u
# ------------------------------------------------------------------ 23
def dark_(k=.14,kk=1.):
    """the second without light: only eyes, cold edge light and black hands"""
    air((.006,.008,.022),.05);world((.03,.04,.12),.5*k*4,(.004,.005,.015));box((0,2,-.05),(40,40,.1),mat('asp',(.115,.12,.15),.9),None,0);light((1.6,2.2,2.8),(0,0,1.2),85*kk,.5,(.35,.50,1));light((-1.8,1.6,2.2),(0,0,1.2),60*kk,.5,(.55,.25,1));light((0,-3.,1.),(0,0,1.3),5*kk,1.,(.4,.5,1))
def _eyesb(n=9,y=2.2):
    Q=[]
    for i in range(n): a=-1.5+3.0*i/(n-1);Q.append(Pup(lambda l,r,**k:one_(i,l,r),(2.6*sin(a),y+.4*cos(a)+.05*i,.0),1.2+.25*(i%3),col=(.008,.008,.022)))
    return Q
def pulled():
    dark_();h=hero((-.50,0,0),pi/2-.3);a=lily((.50,0,0),-pi/2+.3);h.q=None;Q=_eyesb();c=S3(((.1,-4.4,1.3),(0,0,1.3)),((-.3,-3.6,1.2),(0,0,1.25)),26,f=0)
    def u(k,t,T):
        hands(h,a,T,1);h.t.rotation_euler=(.25*sin(T*9),0,.1);h.face('shock',.5,1,'open');a.face('shock',.4,1,'open');x=.10*sin(T*17);h.r.location.x=-.50+x;a.r.location.x=.50+x
        for i,q in enumerate(Q): q.eye(1,.45);q.p.pose((.1,.1),(.1,.1));[setattr(b,'rotation_euler',(0,(1,-1)[j]*(1.5+.5*sin(T*9+i+j)),0)) for j,b in enumerate(q.p.arm)]
        c(k,T);shk(.05*sin(T*37))
    return u
def screamed():
    dark_(kk=.8);q=Pup(lily,(0,0,0),1.05,eyes=True,col=(.016,.010,.040));a=None;c=S3(((.1,-2.4,1.3),(0,0,1.10)),((0,-1.15,1.3),(0,0,1.10)),28,f=0);r=random.Random(3);S_=[sph((0,0,0),.05,flat('shadsm',(.03,.02,.07)),None,seg=10) for _ in range(40)];R=[(r.uniform(0,6.3),r.uniform(.5,1.),r.uniform(.2,2.),r.random()) for _ in S_]
    def u(k,t,T):
        q.p.pose((.1,.1),(.1,.1),head=(0,.25*sin(T*25),0));[setattr(b,'rotation_euler',(0,(1,-1)[i]*(2.2+.5*sin(T*30+i*2)),0)) for i,b in enumerate(q.p.arm)];q.M.location.z=-.20;q.eye(1.15,.55);q.mouth(1.9+.3*sin(T*34),.85);q.e.scale.x=1.05*(1+.10*sin(T*44))
        for o,(b,d,z,f) in zip(S_,R): w=(T*1.4+f)%1;o.location=((.4+1.3*w)*cos(b)*d,.35,z+.6*w);o.scale=(.07*(1-w),)*3
        c(ease(k*1.3),T);shk(.06*sin(T*53))
    return u
def letgo():
    dark_();h=hero((-.40,0,0),pi/2-.35);a=lily((.42,0,0),-pi/2+.35);h.q=None;c=S3(((.1,-2.5,1.5),(0,0,1.25)),((0,-1.6,1.3),(0,-.05,1.12)),28,focus=(0,-.1,1.15),f=1.6);H_=[Pup(hero,(.02,1.0,0),1.5,eyes=True,col=(.008,.008,.022))]
    def u(k,t,T): hands(h,a,T,.8);h.face('cry',0,1,'shut');a.face('cry',0,1,'shut');h.t.rotation_euler=(.08,0,0);q=H_[0];q.eye(1,.45,0);q.p.pose((.1,.1),(.1,.1));[setattr(b,'rotation_euler',(0,(1,-1)[i]*(1.3+.15*sin(T*9+i)),0)) for i,b in enumerate(q.p.arm)];c(k,T);shk(.02*sin(T*31))
    return u
# ------------------------------------------------------------------ 24 - 30: Captain throws no shadow any more
def lback():
    s=night(6);h=hero((-.40,0,0),pi/2-.3);a=lily((.42,0,0),-pi/2+.3);nosh(h,a);h.q=None;Pup(lily,(.42,.15,.026),1.0,-pi/2,-.4,eyes=False);kl(0,0,.9);D_=Dim(.03);w=tw(24,2,'lback');c=S3(((.9,-5.4,2.4),(0,4,1.6)),((.2,-3.7,1.5),(0,2,1.5)),25,f=0)
    def u(k,t,T): D_(ease((t-w+.1)/.12)*(1 if t>w+.35 or sin(T*60)>-.3 else .3));hands(h,a,T);h.face('neutral',0,1,'shut' if t<w+.5 else 'open');a.face('neutral',0,1,'shut' if t<w+.4 else 'open');walkers(s.P,T);c(ease(k),T)
    return u
def foundme():
    s=night(0);a=lily((0,0,0),-.25);nosh(a);Pup(lily,(0,.15,.026),1.0,-pi/2,-.4,eyes=False);kl(0,0,.9,1.3);c=S3(((-.5,-2.5,1.3),(0,0,1.25)),((-.2,-1.6,1.28),(0,0,1.3)),28,focus=lambda:(0,-.25,1.3))
    def u(k,t,T): a.pose((.8,-.2),(.8,-.2),head=(-.08,.05*sin(T*3),0));say(a,'L',T,'cry','open');a.tear(T,1);a.look(-.2,.5);c(k,T)
    return u
def hadsh():
    s=night(3);a=lily((0,0,0),.1);nosh(a);q=Pup(lily,(0,-.05,.026),1.1,-pi/2,-2.5,eyes=False);light((0,-1.5,4.4),(0,.5,0),170,.35,(1,.86,.62));kl(0,0,.5);w=tw(26,5,'hadsh');c1=S3(((.3,-2.4,1.5),(0,0,1.3)),((.2,-2.4,1.7),(0,0,1.3)),28,f=0);c2=S3(((.2,-2.4,1.7),(0,0,1.3)),((.1,-3.4,3.0),(.25,-.25,.55)),27,f=0)
    def u(k,t,T):
        e=ease((t-w+.5)/.6)
        for p in(a,q.p): p.pose((.2,.15+.45*e),(.2,.15+.7*e+.2*sin(T*9)*e))
        a.face('cry' if t<w else 'joy',.2,1,'open');a.tear(T,1);walkers(s.P,T);c1(t/max(.1,w-.5),T) if t<w-.5 else c2(e,T)
    return u
def hug_(cam,l=27,look=True,set_=brick,f=1.8,extra=True,**k):
    """the family in one hug; the one with Captain's face has no shadow"""
    set_(**k);h=hero((-.28,-.05,0),.75);a=lily((.24,-.12,0),-.85);m=mama((-.05,.42,0),0);X=[h,a,m]
    if extra: g=gregg((1.0,.35,0),-.5);X.append(g)
    nosh(*X);Pup(lily,(.36,.10,.026),.95,-pi/2,-.5,eyes=False);Pup(mama,(.15,.5,.024),.9,-pi/2,-.5,eyes=False);kl(0,0,.5);c=S3(*cam,l,focus=at(h),f=f);h.X=X;return h,a,m,c
def hugp(h,T):
    a,m=h.X[1:3];h.pose((1.2,-.45),(1.35,.0));a.pose((1.35,.0),(1.2,-.45),head=(0,0,.1));m.pose((.9,.55),(.9,.55),head=(.18,0,0));a.face('joy',0,1,'happy');a.tear(T,.7);m.face('cry',0,1,'happy');m.tear(T+.4,.7)
    if len(h.X)>3: g=h.X[3];g.pose((.3,2.5+.2*sin(T*9)),(.3,2.5+.2*sin(T*9+1)),z=.08*abs(sin(T*8)));g.face('joy',.5,1,'happy')
def hugall():
    h,a,m,c=hug_((((.4,-4.0,1.3),(.1,0,1.4)),((.1,-3.1,1.35),(.1,0,1.42))))
    def u(k,t,T): hugp(h,T);h.face('happy',0,1,'open');h.look(0,0);c(k,T)
    return u
def whereq():
    brick();a=lily((0,0,0),-.35);nosh(a);h=hero((-1.05,-.50,0),pi-.9);nosh(h);kl(0,0,.7,1.2);c=S3(((-.1,-2.9,1.45),(-.25,0,1.25)),((.1,-1.9,1.4),(-.1,0,1.28)),28,focus=lambda:(0,-.25,1.3));w=tw(27,3,'whereq')
    def u(k,t,T): e=ease((t-.5)*2);h.pose((.1,.1),(.1,.1));a.pose((.2,.1),(.2,.1),head=(.30*e*(1 if t<w else .2),.0,0));say(a,'L',T,'sad' if t<w else 'shock','open');a.look(-.5,-1.2*e if t<w else .4);c(k,T)
    return u
def floorq():
    brick();h=hero((-.55,0,0));a=lily((.55,0,0));nosh(h,a);q=Pup(lily,(.55,-.05,.026),1.05,-pi/2,-2.75,eyes=False);light((0,-1.5,4.2),(0,.3,0),110,.35,(1,.86,.62));c=S3(((.1,-4.4,3.0),(.15,-.3,.65)),((0,-3.6,2.9),(.0,-.4,.45)),27,f=0)
    def u(k,t,T): h.pose((.1,.1),(.1,.1));h.face('happy',0,1,'open');a.pose((.1,.1),(.1,.1),head=(.15,0,.4));a.face('shock',0,1,'open');a.look(-.8,-.5);c(ease(k*1.3),T)
    return u
def fortwo():
    h,a,m,c0=hug_((((0,0,0),(0,0,0)),((0,0,0),(0,0,0))),extra=False);q=Pup(hero,(1.05,W,.35),1.3,eyes=True);c=S3(((0,-3.3,1.4),(0,0,1.25)),((.75,-2.7,1.7),(.95,1.,1.75)),27,focus=(.9,1.1,1.7),f=3.)
    def u(k,t,T): hugp(h,T);h.face('happy',0,1,'open');q.p.pose((.1,.1),(.1,.1),head=(0,.1*sin(T*3),0));[setattr(b,'rotation_euler',(0,(1,-1)[i]*(2.4+.4*max(0,sin(T*15+i*3))),0)) for i,b in enumerate(q.p.arm)];q.eye(1.1,-.5,-.5);q.mouth(1.,.8);c(ease((k-.1)*1.4),T)
    return u
def thatboy():
    h,a,m,c=hug_((((.5,-3.0,1.3),(0,0,1.35)),((-.1,-1.9,1.45),(-.25,0,1.48))),28,extra=False)
    def u(k,t,T): hugp(h,T);h.r.rotation_euler[2]=.55;h.h.rotation_euler=(.05,0,-.35);h.face('happy',0,1,'shut' if k<.55 else 'open');h.look(0,0);c(ease(k),T)
    return u
def notme_():
    brick(.7);h=hero((0,0,0),.1);nosh(h);G=grin(h,.24,.14);light((.5,-1.8,.4),(0,0,1.5),20,.3,(1,.40,.22));light((-1.3,-1.8,2.4),(0,0,1.5),20,.4,MOON);a=lily((.66,-.24,0),pi+.5);nosh(a);c=S3(((-.1,-1.7,1.52),(0,0,1.50)),((-.03,-1.15,1.52),(0,0,1.55)),28,focus=at(h),f=1.5)
    def u(k,t,T): e=ease(t/.7);h.pose((1.1,-.3),(1.1,-.3),head=(.06,.22*ease(k*1.5),0));h.face('neutral',0,1,'open',1.05);h.mo.scale=(1e-4,)*3;G.scale=(.35+.75*e,1,.25+.85*e);a.pose((1.2,-.3),(1.2,-.3));c(k,T)
    return u
def onwall():
    brick(.8);q=Pup(hero,(0,W,.1),1.25,eyes=True);c=S3(((.5,-2.6,1.4),(0,1.2,1.55)),((.05,-1.0,1.6),(0,1.2,1.75)),28,f=0)
    def u(k,t,T): q.p.pose((.1,.1),(.1,.1),head=(0,.10*sin(T*2),0));[setattr(b,'rotation_euler',(0,(1,-1)[i]*2.45,0)) for i,b in enumerate(q.p.arm)];q.eye(1,-.5);q.mouth(.4+.5*tk('K',T),.7);c(ease(k),T)
    return u
def lastw():
    brick();q=Pup(hero,(.55,W,.1),1.2,eyes=True);X=[hero((-.9,-1.6,0),pi+.15),lily((-.25,-1.7,0),pi),mama((-1.6,-1.5,0),pi)];nosh(*X);D_=Dim(.04);w=tw(30,13,'lastw')-.1;c=S3(((.2,-3.6,1.5),(.3,1.2,1.5)),((.35,-3.0,1.6),(.5,1.2,1.6)),26,f=0)
    def u(k,t,T):
        for i,p in enumerate(X): p.walk(T+i*.2,1.1,.4);p.r.location.x=p.x0.x-1.3*t*.7;p.r.rotation_euler[2]=-pi/2-.1
        b=max(0,sin((t-w)*2*pi/.35)) if t>w else .5*max(0,sin(T*9));q.p.pose((.1,.1),(.1,.1),head=(0,-.1,0));q.p.arm[0].rotation_euler=(0,2.4+.5*b,0);q.p.arm[1].rotation_euler=(0,-2.4,0);q.eye(1,-.5,-.6);q.mouth(.9 if t<w else 0,.8);D_(1 if t<w+.95 else 0);c(k,T)
    return u
def _wrap(f):
    def g():
        WL[0]=0;w3.FOG[0]=None;u=f();finish(.5);return u
    g.__name__=f.__name__;return g
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
