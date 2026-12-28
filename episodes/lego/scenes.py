"""Episode 17: the one million dollar toy brick heist, Mojave 2026. Comedy; nobody was hurt.
The masked crew is the channel's cartoon crew; the real suspects are only shown as faceless question marks (not proven guilty).
Own generic bricks and heads: no logo, no real figure design."""
import sys,os,math,importlib.util
def _ld(n,p): sp=importlib.util.spec_from_file_location(n,os.path.join(os.path.dirname(os.path.abspath(__file__)),p));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
w2=_ld('usw2','../us_world2/scenes.py');em=_ld('emu','../emu_war/scenes.py')
globals().update({k:v for k,v in vars(w2).items() if not k.startswith('__')})
# ---------------------------------------------------------------- bricks
BC=[(.80,.02,.015),(.95,.58,.02),(.02,.14,.62),(.03,.42,.08),(.95,.25,.02),(.88,.88,.86)]
BM=lambda i:mat('brk%d'%(i%6),BC[i%6],.22)
def brick(loc=(0,0,0),i=0,k=.1,p=None,nx=4,ny=2,rot=(0,0,0),bev=False):
    """studded brick; k = size of one stud cell; origin at the bottom centre"""
    n='bk%d_%d_%d'%(nx,ny,i%6);me=bpy.data.meshes.get(n)
    if not me:
        V=[];F=[];S_=[];x,y,h=nx/2-.02,ny/2-.02,1.15
        V+=[(a*x,b*y,c*h) for c in(0,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];F+=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)];S_+=[False]*6
        for u in range(nx):
            for v in range(ny):
                o=len(V);cx,cy=u-nx/2+.5,v-ny/2+.5;N=14
                V+=[(cx+.31*cos(2*pi*q/N),cy+.31*sin(2*pi*q/N),z) for z in(h,h+.22) for q in range(N)];F+=[(o+q,o+(q+1)%N,o+N+(q+1)%N,o+N+q) for q in range(N)]+[tuple(range(o+N,o+2*N))];S_+=[True]*N+[False]
        me=bpy.data.meshes.new(n);me.from_pydata(V,[],F);[setattr(f,'use_smooth',s) for f,s in zip(me.polygons,S_)];me.materials.append(BM(i))
    o=bpy.data.objects.new('brick',me);lib.S.collection.objects.link(o);o.location=loc;o.scale=(k,)*3;o.rotation_euler=rot;o.parent=p
    if bev: b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=2;b.limit_method='ANGLE'
    return o
def heap(c,R,H,n,seed=1,k=(.07,.11),p=None):
    r=random.Random(seed);O=[];m=mat('hpc',(.35,.10,.03),.9);sph((c[0],c[1],c[2]-.02),(R*.74,R*.74,H*.80),BM(4),p,seg=20)
    for i in range(n):
        a=r.random()*2*pi;q=r.random()**.42;z=H*(1-q)**.8*.95+.02;O.append(brick((c[0]+R*q*cos(a),c[1]+R*q*sin(a),c[2]+z*.97),r.randrange(6),r.uniform(*k),p,r.choice((2,3,4)),2,(r.uniform(-.7,.7),r.uniform(-.7,.7),r.random()*6)))
    return O
class Rain:
    """bricks that fly: start point, velocity, gravity"""
    def __init__(s,n,src,vel,spread=(.8,.3,.5),vs=(1.6,1.2,1.4),k=(.07,.13),t0=0,dt=.8,g=7.,seed=3,z0=.05):
        r=random.Random(seed);s.g=g;s.z0=z0;u=lambda a:r.uniform(-a,a);s.o=[(brick((0,0,-9),r.randrange(6),r.uniform(*k),None,r.choice((2,3,4)),2),t0+r.random()*dt,[a+u(b) for a,b in zip(src,spread)],[a+u(b) for a,b in zip(vel,vs)],[u(9) for _ in range(3)]) for _ in range(n)]
    def __call__(s,t):
        for o,a,x,v,w in s.o:
            q=t-a
            if q<0: o.location=(0,0,-90);continue
            z=x[2]+v[2]*q-s.g*q*q/2
            if z<s.z0: d=v[2]**2+2*s.g*(x[2]-s.z0);q=(v[2]+math.sqrt(max(0,d)))/s.g;z=s.z0
            o.location=(x[0]+v[0]*q,x[1]+v[1]*q,z);o.rotation_euler=[c*q for c in w]
def toybox(loc,i=0,p=None,s=(.62,.34,.46),rz=0):
    e=emp(loc,p,(0,0,rz));box((0,0,s[2]/2),s,mat('tbx%d'%(i%6),tuple(c*.75 for c in BC[(i+2)%6]),.45),e,bev=.012);box((0,-s[1]/2-.003,s[2]*.52),(s[0]*.86,.006,s[2]*.70),mat('tbw',(.94,.92,.84),.5),e,bev=0);brick((0,-s[1]/2-.02,s[2]*.32),i,s[0]*.13,e,4,1);return e
# ---------------------------------------------------------------- cast
def crook(loc,rz=0,cool=True,scale=1.,mood='flat'):
    c=Char(loc,rz,'thief',mood,scale);c.gl=shades(c.head,cool);g=G()
    if cool: tube([(-.17,-.13,1.17),(-.13,-.27,1.0),(0,-.31,.92),(.13,-.27,1.0),(.17,-.13,1.17)],.020,g,c.body);brick((0,-.335,.80),1,.045,c.body,2,1,(0,0,0))
    return c
def cop(loc,rz=0,mood='flat',cool=False,scale=1.03): c=Char(loc,rz,'cop',mood,scale);hair(c.head,mat('coh',(.10,.05,.02),.5),1) if 0 else None;c.gl=shades(c.head,cool);return c
def mystery(loc,rz=0,k=0):
    """unnamed suspect: grey figure with a question mark for a face"""
    c=Char(loc,rz,'plain','flat',1.,suit=mat('mys%d'%k,[(.20,.22,.27),(.27,.22,.20),(.20,.25,.22)][k%3],.8));hid(c.head,True);sph((0,0,.36),(.36,.34,.38),mat('mysh',(.80,.80,.80),.6),c.head,seg=36);text('?',(0,-.345,.36),.42,BLK(),c.head,ext=.012);return c
# ---------------------------------------------------------------- vehicles (front at -y)
def wheel(p,x,y,r=.36,w=.22): e=emp((x,y,r),p);cyl((0,0,0),r,w,mat('tyre',(.025,.025,.028),.85),e,(0,pi/2,0),bev=.03);cyl(((1 if x>0 else -1)*(w/2),0,0),r*.52,.04,mat('hubb',(.65,.66,.70),.35,.6),e,(0,pi/2,0),v=20);return e
def side(p,y,z,k=1.):
    """painted side of a trailer: big studs + letters"""
    for d in(-1,1):
        h=emp((d*.875,y,z),p,(0,0,d*pi/2));text('TOY BRICKS',(0,-.012,.30*k),.44*k,mat('sdt',(.75,.02,.015),.4),h,ext=.008);[brick(((-1.05+.7*i)*k,-.03,-.62*k),(i*2+1)%6,.14*k,h,3,1) for i in range(4)]
def semi(loc=(0,0,0),rz=0,col=(.05,.20,.62),cab=True,open_=0.,load=True):
    e=emp(loc,None,(0,0,rz));m=mat('cabm%d'%int(col[0]*99+col[2]*9),col,.28,.2);w=mat('trw',(.90,.90,.88),.45);W=[]
    # trailer: floor, walls, roof, back doors
    box((0,1.6,.92),(1.70,4.9,.14),DST(),e,bev=.01);[box((d*.84,1.6,2.05),(.05,4.9,2.2),w,e,bev=.01) for d in(-1,1)];box((0,1.6,3.15),(1.72,4.9,.05),w,e,bev=.01);box((0,-.84,2.05),(1.7,.05,2.2),w,e,bev=.01)
    D=[emp((d*.85,4.05,2.05),e,(0,0,d*-open_)) for d in(-1,1)];[box((-d*.425,0,0),(.83,.05,2.18),mat('trd',(.74,.75,.76),.45),q,bev=.01) for d,q in zip((-1,1),D)];side(e,1.6,2.05);[W.append(wheel(e,d*.68,y)) for d in(-1,1) for y in(2.7,3.5)]
    if cab:
        box((0,-1.75,1.45),(1.55,1.15,1.75),m,e,bev=.12);box((0,-2.62,1.02),(1.35,.80,.85),m,e,bev=.12);box((0,-2.34,1.86),(1.30,.06,.62),mat('wsd',(.05,.09,.14),.06),e,bev=.02,rot=(-.12,0,0));box((0,-3.03,.98),(.95,.05,.55),STEEL(),e,bev=.02);[sph((d*.55,-3.02,.86),(.12,.05,.12),mat('hdl',(1,.92,.7),.3,emit=5),e,seg=16) for d in(-1,1)];[cyl((d*.86,-1.35,2.0),.07,2.0,STEEL(),e) for d in(-1,1)];[W.append(wheel(e,d*.68,y)) for d in(-1,1) for y in(-2.55,-1.25)];box((0,-3.05,.52),(1.5,.12,.22),STEEL(),e,bev=.04)
    else: [box((d*.5,-.3,.45),(.10,.12,.9),DST(),e) for d in(-1,1)]
    if load:
        r=random.Random(4);[toybox((-.52+.52*i,3.75-.4*j,1.0+.47*k),r.randrange(6),e,(.50,.36,.45),pi) for i in range(3) for j in range(2) for k in range(3) if not(j==0 and k==2)]
    e_=e;return e,W,D
def boxtruck(loc=(0,0,0),rz=0,eyes=False,open_=0.,col=(.86,.86,.84)):
    """rental style box truck; returns pivot, wheels, back doors, eyes"""
    e=emp(loc,None,(0,0,rz));m=mat('btb',col,.45);c=mat('btc',(.95,.42,.03),.35);W=[wheel(e,d*.66,y,.33) for d in(-1,1) for y in(-1.35,1.25)]
    box((0,.75,.62),(1.62,2.8,.12),DST(),e,bev=.01);[box((d*.80,.75,1.62),(.05,2.8,1.95),m,e,bev=.01) for d in(-1,1)];box((0,.75,2.60),(1.65,2.8,.05),m,e,bev=.01);box((0,-.64,1.62),(1.62,.05,1.95),m,e,bev=.01);[box((d*.832,.75,1.0),(.012,2.8,.20),c,e,bev=0) for d in(-1,1)]
    box((0,-1.15,1.22),(1.42,.95,1.15),c,e,bev=.12);box((0,-1.78,.88),(1.35,.55,.58),c,e,bev=.12);box((0,-1.60,1.42),(1.18,.06,.55),mat('wsd',(.05,.09,.14),.06),e,bev=.02,rot=(-.16,0,0));[sph((d*.50,-2.05,.86),(.13,.05,.11),mat('hdl',(1,.92,.7),.3,emit=5),e,seg=16) for d in(-1,1)];box((0,-2.05,.86),(.62,.05,.20),DST(),e,bev=.02);box((0,-2.06,.52),(1.40,.12,.18),STEEL(),e,bev=.04)
    D=[emp((d*.81,2.15,1.62),e,(0,0,-d*open_)) for d in(-1,1)];[box((-d*.40,0,0),(.79,.05,1.93),mat('trd',(.74,.75,.76),.45),q,bev=.01) for d,q in zip((-1,1),D)];[box((-d*.70,.04,0),(.05,.05,1.3),STEEL(),q,bev=.01) for d,q in zip((-1,1),D)];E=[]
    if eyes:
        for d in(-1,1): q=emp((d*.29,-1.66,1.46),e);sph((0,0,0),(.25,.10,.27),mat('eyew',(.95,.95,.95),.12),q,seg=28);p=emp((0,0,0),q);sph((0,-.09,0),(.10,.04,.12),BLK(),p,seg=20);l=box((0,-.05,.20),(.56,.16,.13),c,q,bev=.05);E.append((q,p,l))
    return e,W,D,E
def spin(W,t,v=9): [setattr(w.rotation_euler,'x',t*v) for w in W]
def policecar(loc=(0,0,0),rz=0):
    e=emp(loc,None,(0,0,rz));b=mat('pcb',(.02,.022,.03),.25,.2);w=mat('pcw',(.90,.90,.90),.3);box((0,0,.62),(1.45,3.4,.52),b,e,bev=.16);box((0,.05,.64),(1.47,1.35,.46),w,e,bev=.03);box((0,.15,1.08),(1.22,1.65,.56),w,e,bev=.20);box((0,-.64,1.07),(1.05,.10,.36),mat('wsd',(.05,.09,.14),.06),e,bev=.02,rot=(-.35,0,0));[text('POLICE',(d*.745,.05,.66),.26,b,e,(pi/2,0,d*pi/2),ext=.006) for d in(-1,1)];[sph((d*.50,-1.68,.66),(.14,.06,.10),mat('hdl',(1,.92,.7),.3,emit=5),e,seg=16) for d in(-1,1)];box((0,-1.70,.45),(1.35,.10,.16),STEEL(),e,bev=.04)
    W=[wheel(e,d*.64,y,.30) for d in(-1,1) for y in(-1.05,1.08)];R=mat('lbr',(1,.02,.02),.3,emit=8);B=mat('lbb',(.03,.10,1),.3,emit=8);box((0,.12,1.38),(.95,.22,.05),DST(),e,bev=.01);box((-.24,.12,1.46),(.44,.20,.12),R,e,bev=.03);box((.24,.12,1.46),(.44,.20,.12),B,e,bev=.03)
    LR=light((0,0,0),(0,0,-1),0,.2,(1,.05,.03),'POINT');LB=light((0,0,0),(0,0,-1),0,.2,(.05,.15,1),'POINT')
    for L,x in((LR,-.6),(LB,.6)): L.parent=e;L.location=(x,-.3,1.8)
    def u(t,k=160): on=int(t*7)%2;emis(R,14*on+.3);emis(B,14*(1-on)+.3);LR.data.energy=k*on;LB.data.energy=k*(1-on);spin(W,t)
    return e,u
# ---------------------------------------------------------------- places
def desert(sun=1.,late=False):
    W_((.36,.62,.95) if not late else (.95,.45,.22),1.,(1,.86,.66));clouds(30,8,5,(.97,.95,.92));box((0,0,-.05),(120,120,.1),mat('snd',(.78,.50,.26),.95,noise=2.5),None,bev=0);light((-5,-7,8),(0,1,1),2300*sun,1.,(1,.90,.74));light((5,-4,4),(0,1,1),330*sun,2,(.55,.70,1));m=mat('msa2',(.55,.27,.15),.95,noise=2);[cyl((x,34,h/2),w,h,m,None,v=9,r2=w*.45) for x,w,h in((-15,7,5.),(-5,6,3.4),(6,8,5.6),(16,6,4.))]
def joshua(x,y,k=1.,s=0):
    t=mat('jst',(.30,.20,.12),.95,noise=14);g=mat('jsg',(.20,.32,.10),.8);r=random.Random(s);tube([(x,y,0),(x+.05*k,y,.7*k),(x,y,1.5*k)],.13*k,t);T=[(x,y,1.5*k)]
    for a in(-1,1): q=(x+a*.65*k,y+r.uniform(-.2,.2),(1.9+r.uniform(-.2,.4))*k);tube([(x,y,1.1*k),(x+a*.45*k,y,1.3*k),q],.09*k,t);T.append(q)
    for c in T:
        for i in range(16): a=i*2.4;b=r.uniform(-.1,1.3);v=(cos(a)*cos(b),sin(a)*cos(b),sin(b));cyl((c[0]+v[0]*.22*k,c[1]+v[1]*.22*k,c[2]+v[2]*.22*k),.045*k,.48*k,g,None,Vector(v).to_track_quat('Z','Y').to_euler(),v=5,r2=.003)
def road(): box((0,0,.005),(5.4,120,.02),mat('asp',(.11,.11,.125),.9,noise=30),None,bev=0);return [box((0,-30+2.6*i,.02),(.14,1.3,.012),mat('ryl',(.95,.70,.10),.7),None,bev=0) for i in range(26)]
def studio(c=(.05,.10,.26)): W_((.03,.035,.06),.6);box((0,3.2,2),(16,.1,9),mat('stw%d'%int(c[0]*99+c[1]*9),c,.85),None,bev=0);box((0,0,-.05),(16,16,.1),mat('stf%d'%int(c[0]*99+c[1]*9),tuple(q*.7 for q in c),.35),None,bev=0)
def key3(t=(0,0,1.3),k=1.): light((-1.9,-2.6,2.9),t,190*k,.4,(1,.90,.76));light((2.2,-1.6,2.2),t,85*k,.6,(.55,.70,1));light((1.4,1.8,3.),t,150*k,.4,COOL)
def cash(loc,p=None,rz=0,k=1.): e=emp(loc,p,(0,0,rz));e.scale=(k,)*3;box((0,0,.05),(.34,.15,.10),mat('bill',(.22,.46,.20),.8,noise=14),e,bev=.008);box((0,0,.05),(.08,.153,.103),mat('band_',(.85,.80,.62),.8),e,bev=0);return e
def goldbar(loc,p=None,k=1.,rz=0):
    e=emp(loc,p,(0,0,rz));e.scale=(k,)*3;V=[(-.30,-.13,0),(.30,-.13,0),(.30,.13,0),(-.30,.13,0),(-.24,-.08,.16),(.24,-.08,.16),(.24,.08,.16),(-.24,.08,.16)];me=bpy.data.meshes.new('gb');me.from_pydata(V,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);me.materials.append(G());o=bpy.data.objects.new('gb',me);lib.S.collection.objects.link(o);o.parent=e;b=o.modifiers.new('b','BEVEL');b.width=.015;b.segments=3;return e
def alien(loc,p=None,k=1.):
    e=emp(loc,p);e.scale=(k,)*3;m=mat('aln',(.25,.80,.22),.4);sph((0,0,.42),(.27,.24,.32),m,e);sph((0,0,.05),(.14,.12,.20),m,e);[sph((d*.115,-.20,.42),(.085,.05,.12),BLK(),e,rot=(0,d*.45,0)) for d in(-1,1)];[(cap((d*.08,0,.70),(d*.17,0,.90),.014,m,e),sph((d*.17,0,.92),.04,m,e,seg=14)) for d in(-1,1)];[cap((d*.12,0,.12),(d*.30,-.05,.28),.03,m,e) for d in(-1,1)];return e
def cross(loc,k=1.,m=None): e=emp(loc);e.scale=(k,)*3;[box((0,0,0),(1.,.07,.17),m or RG(),e,bev=.03,rot=(0,a,0)) for a in(.75,-.75)];return e
HC=[(.10,.62,.55),(.95,.36,.30),(.50,.30,.80),(.98,.62,.45),(.20,.50,.90),(.55,.75,.20)]
_hn=[0]
def tiny(loc,kind=0,k=1.,p=None,rz=0,c=None):
    """little round toy head (own design): 0 happy, 1 angry, 2 dead inside"""
    _hn[0]+=1;c=(_hn[0]*5+_hn[0]//6)%6 if c is None else c;m=mat('hd%d'%c,HC[c],.35);e=emp(loc,p,(0,0,rz));e.scale=(k,)*3;b=BLK();w=WHT();sph((0,0,.19),(.195,.175,.19),m,e,seg=20);[cap((d*.02,0,.36),(d*.06,-.02,.44),.018,b,e) for d in(-1,0,1)];[sph((d*.195,0,.19),(.03,.04,.045),m,e,seg=10) for d in(-1,1)]
    for d in(-1,1):
        if kind<2: sph((d*.072,-.150,.225),(.050,.025,.056),w,e,seg=12);sph((d*.066,-.172,.220),(.022,.012,.028),b,e,seg=10)
        else: cap((d*.108,-.150,.225),(d*.042,-.170,.225),.011,b,e)
        if kind==1: cap((d*.125,-.150,.305),(d*.030,-.180,.255),.013,b,e)
    if kind==0: tube([(-.090,-.150,.135),(-.04,-.180,.070),(.04,-.180,.070),(.090,-.150,.135)],.013,b,e)
    if kind==1: tube([(-.07,-.152,.075),(-.03,-.172,.122),(.03,-.172,.122),(.07,-.152,.075)],.013,b,e)
    if kind==2: tube([(-.06,-.160,.105),(0,-.176,.105),(.06,-.160,.105)],.012,b,e)
    return e
def rack(rows,cols,x0=-1.0,dx=.33,z0=.55,dz=.52,y=.6,kind=lambda r,c:(r*5+c*3)%3,k=.78):
    H=[];w=OAK()
    for r in range(rows): box((0,y+.05,z0+dz*r-.03),(dx*cols+.3,.42,.05),w,None,bev=.01);H+=[(tiny((x0+dx*c,y,z0+dz*r),kind(r,c),k),r,c) for c in range(cols)]
    box((0,y+.32,z0+dz*(rows-1)/2),(dx*cols+.4,.06,dz*rows+.5),mat('rkb',(.10,.055,.03),.8),None,bev=0);return H
# ================================================================ HOOK
def a_loot():
    studio((.30,.05,.07));key3((0,0,1.3),1.2);c=crook((0,.6,0),0);b=brick((0,.0,0),0,.42,None,4,2,bev=True);S_=[crook((d*1.15,2.0,0),0,False,.95) for d in(-1,1)];B=[brick((0,0,0),2+i,.26,None,4,2) for i in range(2)];R=Rain(46,(0,2.4,3.6),(0,-1.6,.6),(2.,.6,.8),(1.2,1.2,1.),t0=-.6,dt=1.9,g=5);light((0,-3,1),(0,.6,1.4),80,.5,(1,.95,.9))
    def u(p,t):
        t+=.4;c.walk(t,2.6,.75,la=(2.75,.32),ra=(2.75,.32),le=.15,re=.15);y=1.0-1.1*(t-.4);c.root.location.y=y;b.location=(0,y-.02,2.28+.05*abs(sin(t*16)));b.rotation_euler=(.10*sin(t*8),.08*sin(t*16),.12*sin(t*5));R(t)
        for s,q,d in zip(S_,B,(-1,1)): s.walk(t+.2*d,2.6,.7,la=(2.75,.32),ra=(2.75,.32));s.root.location.y=2.5-1.1*(t-.4);q.location=(d*1.15,s.root.location.y,2.12);q.rotation_euler=(0,.1*sin(t*15+d),.1)
        camh((.25,mix(-3.0,-4.2,ease(p)),.95),(0,.4,1.60),25,t,.05)
    return u
def a_face():
    studio((.30,.05,.07));key3((0,0,1.6),1.);c=crook((0,0,0),0);b=brick((.0,-.55,0),0,.17,None,4,2,bev=True);T=big('$1,000,000',(0,.7,2.42),.33,Y_(2.4));R=Rain(24,(0,1.,3.6),(0,0,0),(1.6,.5,.8),(.3,.2,.3),t0=-.5,dt=1.2,g=5)
    def u(p,t): q=ease((t-.12)*6);c.pose(la=(1.2,.0),ra=(1.2,.0),le=1.15,re=1.15,head=(.04,0,.10*sin(t*6)));c.idle(1.);b.location=(0,-.58,.92+.10*q);b.rotation_euler=(.35,0,.25*sin(t*3));T.scale=(pops(t,.02,9),)*3;R(t);camh(mix((-.5,-2.7,1.5),(.1,-2.35,1.62),ease(p)),(0,0,1.60),27,t,.015)
    return u
# ================================================================ REAL
def b_cap():
    studio((.04,.20,.24));key3((0,0,1.2));h=emp((0,0,1.35));h.scale=(1.5,)*3;k=mat('bcp',(.05,.12,.60),.6);lathe([(.52,0),(.53,.12),(.47,.33),(.28,.48),(.05,.53)],k,h,36);sph((0,-.55,.03),(.42,.42,.05),mat('bcp2',(.03,.08,.42),.6),h);sph((0,0,.54),.05,k,h,seg=14);text('CAP',(0,-.55,.24),.22,WHT(),h,(1.35,0,0),ext=.02);X=cross((0,-1.35,1.50),1.7,mat('xth',(1,.06,.03),.4,emit=1.6));[setattr(o,'scale',(1,1,.55)) for o in X.children];T=big('REAL HEIST',(0,-.2,2.45),.36,WE(2.2))
    def u(p,t): h.rotation_euler=(.12,0,.35*sin(t*2.4)-.15);h.location.z=1.15+.05*sin(t*4);X.scale=(1.6*(1+1.2*(1-ease((t-.18)*7))) if t>.18 else .001,)*3;T.scale=(pops(t,.72,9),)*3;camh(mix((.5,-4.2,1.9),(-.1,-3.7,1.7),ease(p)),(0,0,1.72),27,t,.012+.05*math.exp(-abs(t-.32)*12)*(t>.3))
    return u
def b_cal():
    studio((.24,.14,.03));key3((0,0,1.4));e=emp((0,0,1.55));box((0,.05,0),(1.75,.08,1.95),WHT(),e,bev=.03);box((0,0,.72),(1.75,.08,.52),RED(),e,bev=.03);text('APRIL',(0,-.05,.72),.38,WHT(),e);text('2026',(0,-.02,-.05),.62,BLK(),e);[tor((d*.5,-.02,1.0),.09,.022,STEEL(),e,(0,pi/2,0)) for d in(-1,1)];[brick((-.62+.31*i,-.04,-.78),i,.055,e,4,2) for i in range(5)]
    pg=[emp((0,-.10-.02*i,0),e) for i in range(3)];[(box((0,0,-.27),(1.70,.012,1.32),WHT(),q,bev=0),text(s,(0,-.015,-.10),.42,BLK(),q)) for q,s in zip(pg,('MARCH','FEB','JAN'))]
    def u(p,t):
        for i,q in enumerate(pg): a=max(0,t-.05-.13*(2-i));q.location=(1.6*a*(1 if i%2 else -1)*2,-.10-.02*i-2.2*a,2.2*a-5*a*a);q.rotation_euler=(-3*a,1.6*a,2*a);hid(q,a>1.1)
        e.rotation_euler=(0,.04*sin(t*3),.10*sin(t*2));camh(mix((-.6,-3.9,1.6),(.1,-3.2,1.75),ease(p)),(0,0,1.68),27,t,.012)
    return u
# ================================================================ THE TRIP
def c_truck():
    desert();L=road();A=semi((-.95,0,.0),0,(.05,.20,.62));B=semi((-.95,9.5,0),0,(.62,.04,.04));[joshua(x,y,1.2,i) for i,(x,y) in enumerate(((-5,7),(-6.5,13),(6,10),(7,17),(-5.5,20)))]
    def u(p,t):
        [setattr(o.location,'y',-30+2.6*i+(9*t)%2.6) for i,o in enumerate(L)]
        for (e,W,D),y,j in((A,0,0),(B,9.2,1)): spin(W,t,22);e.location=(-.95+.05*sin(t*3+j),y-1.6*t,.03*abs(sin(t*11+j)));e.rotation_euler=(0,.012*sin(t*7+j),0)
        camh(mix((3.9,-7.2,1.0),(3.0,-9.4,2.3),ease(p)),mix((-.3,-.3,1.7),(-.7,.0,1.75),ease(p)),25,t,.03)
    return u
def c_map():
    U_=w2.U_;M=Map([(0,{U_:US,'*':GY})],(-128,-86,19,50),4.4,2600);a,b=(-97.3,32.75),(-117.2,33.9);TX=M.lab('TEXAS',-96.5,28.9,.26);CA=M.lab('CALIFORNIA',-115.6,38.2,.23);[pin(M.P(*q),None,1.3) for q in(a,b)];T,h=arrow(M.P(*a),M.P(*b),Y_(2.6),.026,.3);s=brick((0,0,0),0,.045,None,4,2)
    def u(p,t): grow(TX,t,.02);grow(CA,t,.55);fly(T,h,t,.12,.62);q=ease((t-.12)/.62);x,y,z=(m+(n-m)*q for m,n in zip(M.P(*a),M.P(*b)));s.location=(x,y-.10-.3*sin(pi*q),z+.10*sin(pi*q)+.03);s.rotation_euler=(.6,0,3*t);x0=M.P(-107,34);camh(mix((x0[0]+.3,-5.6,x0[2]-.1),(x0[0]-.05,-5.0,x0[2]),ease(p)),(x0[0],0,x0[2]-.05),25,t,.01)
    return u
def d_ghost():
    W_((.03,.04,.07),.6);floor((.16,.16,.18),.6);w=mat('whw',(.22,.27,.36),.8);box((0,3.2,2.4),(9,.1,5),w,None,bev=0);box((0,3.1,1.4),(2.6,.08,2.8),mat('dkd',(.02,.025,.04),.8),None,bev=0);[box((d*1.38,3.05,1.45),(.14,.12,2.9),mat('ylw',(.95,.62,.03),.5),None) for d in(-1,1)];text('DELIVERIES',(0,3.0,3.25),.42,WE(1.8));ck=emp((0,3.0,3.95));cyl((0,0,0),.34,.06,WHT(),ck,(pi/2,0,0));H=[emp((0,-.05,0),ck) for _ in(0,1)];box((0,0,.11),(.035,.02,.22),BLK(),H[0],bev=0);box((0,0,.14),(.025,.02,.28),BLK(),H[1],bev=0)
    c=Char((-.62,.3,0),.25,'plain','flat',1.,suit=mat('vst',(.95,.35,.02),.7));cyl((0,.02,.66),.36,.22,mat('hhat',(1,.72,.05),.4),c.head,r2=.22,bev=.05);cyl((0,-.03,.56),.44,.03,mat('hhat'),c.head,bev=.01);key3((0,.4,1.4),.9);g=emp((0,0,0));m=mat('gst',(.80,.88,1),.6,emit=.55);lathe([(.62,0),(.55,.12),(.50,.8),(.44,1.2),(.28,1.5),(.05,1.6)],m,g,32);[sph((d*.17,-.42,1.12),(.075,.06,.12),BLK(),g) for d in(-1,1)];sph((0,-.46,.86),(.09,.05,.12),BLK(),g);[sph((d*.52,-.12,.75),(.14,.12,.22),m,g,rot=(0,d*.7,0)) for d in(-1,1)];cyl((0,0,1.62),.30,.18,mat('gcp',(.70,.03,.03),.6),g,r2=.24,bev=.03);sph((0,-.30,1.56),(.24,.18,.02),mat('gcp'),g);gl=light((0,0,0),(0,0,-1),0,.3,(.6,.75,1),'POINT')
    def u(p,t):
        H[0].rotation_euler.y=t*2;H[1].rotation_euler.y=t*14;q=ease((t-.85)/.45);x=mix(3.2,.62,q)-.0+.5*max(0,t-1.7);g.location=(x,.95,.30+.12*sin(t*5));g.rotation_euler=(0,.10*sin(t*4),.25*sin(t*3));gl.location=(x,.1,1.2);gl.data.energy=30*q;c.pose(la=(1.3,-.15),le=1.2,ra=(.2,.12),head=(.22*(1-q),0,-.15+.75*q),look=(.7*q,0),browz=.06*q,brow=.35*q);c.live(t);c.wide(1+.25*q);c.mouth('open' if q>.5 else 'flat');camh(mix((.3,-3.6,1.5),(.05,-3.0,1.6),ease(p)),(0,.6,1.75),25,t,.012)
    return u
# ================================================================ THE DESERT
def e_desert():
    desert();[boxtruck((x,y,0),rz) for x,y,rz in((-.9,8.,.9),(1.7,9.,-.7))];[joshua(x,y,k,i) for i,(x,y,k) in enumerate(((-2.7,6.5,1.3),(3.6,7.5,1.5),(.5,13,1.2),(-5,12,1.4)))];c=civ((.55,.2,0),pi-.15,0);b=emp((0,-.42,.41),c.head);[cyl((d*.10,-.05,0),.085,.26,BLK(),b,(pi/2,0,0),bev=.02) for d in(-1,1)];box((0,.0,0),(.12,.12,.08),BLK(),b);f=em.Dust(8,2,.18) if hasattr(em,'Dust') else None
    T=big('?',(.55,.2,2.55),.6,Y_(2.4))
    def u(p,t): c.pose(la=(1.75,-.30),ra=(1.75,-.30),le=1.25,re=1.25,head=(.02,0,.10*sin(t*2)));c.live(t);T.scale=(pops(t,1.55,9),)*3;T.rotation_euler.y=.2*sin(t*7);camh(mix((-1.6,-3.6,3.3),(-.35,-2.6,2.0),ease(p)),mix((0,6,.8),(.2,6,1.35),ease(p)),25,t,.015)
    return u
def e_sus():
    desert(late=False);A=[boxtruck((d*.98,1.2+.3*(d>0),0),-.10*d,True) for d in(-1,1)];T=big('SUS',(0,1.0,3.35),.75,RG());[joshua(x,6,1.4,i) for i,x in enumerate((-3.4,3.4))];D=[sph((0,0,0),(.05,.04,.08),mat('swt',(.55,.78,1),.05,emit=.2),e[0],seg=12) for e in A]
    def u(p,t):
        for j,((e,W,Dd,E),s) in enumerate(zip(A,D)):
            x=(1 if sin(t*7)>0 else -1)*(-1)**0;e.location.z=.03*abs(sin(t*13+j));s.location=(.55*(1 if j else -1),-1.75,1.9-.7*((t*1.1+j*.4)%1))
            for q,pp,l in E: pp.location=(x*.11,0,-.03);l.location.z=.17
        T.scale=(pops(t,.98,10)*(1+.06*sin(t*20)),)*3;camh(mix((0,-5.2,1.5),(0,-3.9,1.7),ease(p)),(0,1,1.95),25,t,.02)
    return u
def f_cops():
    desert();e,L=policecar((0,0,0));[joshua(x,y,1.3,i) for i,(x,y) in enumerate(((-3.4,7),(3.6,9)))];D=em.Dust(20,2,.5) if hasattr(em,'Dust') else None
    def u(p,t): L(t,260);q=ease(t/.42);e.location=(mix(2.6,.1,q),mix(9,1.1,q),0);e.rotation_euler=(.05*(1-q),0,mix(.25,-.55,ease((t-.12)/.4)));D and D(t,e.location.x,e.location.y+1.6,.5);camh((-.6,-2.9,.55),(.1,1.,1.35),25,t,.04)
    return u
def f_dip():
    desert();L=road();A=[boxtruck((x,y,0),0,True,2.2) for x,y in((-.85,0),(1.05,2.6))];e,PL=policecar((-.2,8.5,0));R=Rain(40,(0,3.0,1.4),(0,7,1.6),(1.3,1.2,.5),(1.4,2.,1.),(.09,.15),t0=-.8,dt=2.2,g=8);[joshua(x,y,1.3,i) for i,(x,y) in enumerate(((-4.6,8),(5,11),(-6,17)))]
    def u(p,t):
        PL(t,300);[setattr(o.location,'y',-30+2.6*i+(13*t)%2.6) for i,o in enumerate(L)];R(t)
        for j,(b,W,Dd,E) in enumerate(A): spin(W,t,28);b.location.x=(-.85,1.05)[j]+.12*sin(t*6+j*2);b.location.y=(0,2.6)[j]-.8*t;b.rotation_euler=(-.03,.05*sin(t*9+j),.05*sin(t*6+j*2));[setattr(q,'location',(.10*sin(t*9),0,.05)) for _,q,l in E];[setattr(l.location,'z',.30) for _,q,l in E]
        e.location=(-.2+.5*sin(t*4),8.3-1.4*t,0);e.rotation_euler=(0,.04*sin(t*8),.10*cos(t*4));camh(mix((.9,-6.6,1.1),(-.2,-6.2,2.1),ease(p)),(0,1,1.55),25,t,.05)
    return u
def f_nope():
    desert();e,L=policecar((1.0,2.6,0),-.9);c=cop((-.05,0,0),0,'flat',True);T=big('NOPE.',(0,.5,2.52),.50,RG());light((-1.5,-2,2.2),(0,0,1.6),90,.4,(1,.92,.8))
    def u(p,t): L(t,200);q=ease(t/.25);w=ease((t-.62)*8);c.pose(ra=(1.55*q,.05),re=.15,la=(.3,.55),le=1.5,head=(-.05,.16*sin(t*10)*(t>.12),.22*sin(t*10)*(t>.12)));c.idle(1.);T.scale=(pops(t,.10,10),)*3;camh(mix((.4,-2.6,1.15),(.1,-2.2,1.35),ease(p)),(0,0,1.72),25,t,.015)
    return u
# ================================================================ REVEAL
def back(open_=0.,fill=False):
    """box truck seen from behind, back doors face the camera"""
    b=boxtruck((0,2.4,0),pi,False,open_);b[0].scale=(1.25,1.25,1.25);return b
def g_guess():
    desert();b=back();c=cop((-.92,-.75,0),-.5,'flat',False,.92);I=[emp((x,-.55,z)) for x,z in((-.62,2.65),(.12,2.95),(.80,2.55))];[cash((-.02+.05*(i%2),0,.11*i-.1),I[0],0,1.3) for i in range(3)];goldbar((0,0,-.05),I[1],1.15);alien((0,0,-.3),I[2],.80);A=[.98,1.42,1.82]
    def u(p,t):
        for i,(o,a) in enumerate(zip(I,A)): o.scale=(pops(t,a-.02,9)*(1+.3*max(0,1-abs(t-a-.12)*7)),)*3;o.rotation_euler=(0,.12*sin(t*4+i),.5*sin(t*2.6+i))
        s=.02*sin(t*40)*(t>2.2);b[0].rotation_euler=(0,s*.6,pi);c.pose(ra=(1.25,.0),re=.35,la=(.2,.2),head=(-.06,0,-.35+.55*ease((t-.6)*3)),look=(.3,.2),browz=.03,brow=.2);c.live(t);camh(mix((.5,-5.2,1.45),(.0,-4.5,1.75),ease(p)),(0,1,mix(1.75,1.85,p)),25,t,.012+.02*(t>2.2))
    return u
def g_lego():
    desert();b=back();c=cop((-.95,-1.1,0),.5,'open');R=Rain(170,(0,1.3,1.9),(0,-4.2,1.8),(.8,.5,.75),(1.5,2.,1.6),(.09,.17),t0=.10,dt=.95,g=8.5);P=heap((0,1.6,.8),1.0,1.5,60,4,(.10,.15));T=big('BRICKS!!',(0,.4,3.35),.55,Y_(2.6))
    def u(p,t): q=ease((t-.04)/.18);[setattr(d.rotation_euler,'z',s*2.3*q) for d,s in zip(b[2],(1,-1))];R(t);c.pose(la=(2.3,.6),ra=(2.3,.6),le=.3,re=.3,browz=.08,brow=.5,head=(-.10,0,.15*sin(t*13)));c.root.location=(-.95-.35*ease((t-.25)*2),-1.1-.5*ease((t-.25)*2),.25*abs(sin(t*9)));c.live(t);c.wide(1.4);T.scale=(pops(t,.95,9),)*3;camh(mix((.2,-4.9,1.3),(.0,-5.4,1.7),ease(p)),(0,0,1.75),25,t,.04)
    return u
def h_sand():
    desert();A=[semi((x,y,0),rz,cab=False,open_=2.3) for x,y,rz in((-1.7,3.6,pi+.35),(1.9,5.0,pi-.25))];r=random.Random(3);[toybox((r.uniform(-2.2,2.2),r.uniform(-2.6,-.9),0),i,None,rz=r.uniform(-1,1)) for i in range(9)];[brick((r.uniform(-2.4,2.4),r.uniform(-3.6,-.8),0),i,.10,None,4,2,(0,0,r.random()*6)) for i in range(26)];[joshua(x,y,1.3,i) for i,(x,y) in enumerate(((-5,9),(5.4,11)))]
    def u(p,t): q=ease(p);camh(mix((-3.4,-8.6,7.2),(.4,-7.4,2.6),q),mix((0,1,.4),(0,1.4,1.55),q),25,t,.02)
    return u
def h_aura():
    studio((.12,.03,.05));c=crook((0,0,0),0);k=light((-1.3,-2,2.6),(0,0,1.6),230,.4,(1,.85,.7));r=light((1.6,-1.2,2.),(0,0,1.6),0,.4,(1,.05,.03));rim(170);T=big('-1,000,000',(0,.5,2.55),.35,RG());ar=[(sph((0,0,0),.05,mat('aup',(1,.75,.2),.4,emit=4),None,seg=10),i) for i in range(22)]
    def u(p,t): q=ease((t-.22)*4);c.gl.location=(0,-.10*q,-.30*q-2.2*max(0,t-.45)**2);c.gl.rotation_euler=(.6*q,.25*q,0);c.pose(la=(.1,.05),ra=(.1,.05),le=.05,re=.05,head=(.22*q,0,.05*sin(t*3)),lid=.35*q,brow=.6*q,browz=.02,look=(0,-.3*q));c.idle(1.);k.data.energy=mix(230,130,q);r.data.energy=90*q;T.scale=(pops(t,.35,9),)*3;T.location.x=.03*sin(t*30)*(t<.7);[setattr(o,'location',(.75*cos(i*2.4+t),.1+.4*sin(i*2.4+t),(.3+i*.1)-3.2*max(0,t-.2)**2)) for o,i in ar];camh((0,mix(-2.5,-2.9,ease(p)),1.55),(0,0,1.72),25,t,.012)
    return u
a_=lambda p:-.45+.7*ease(p)
def h_big():
    studio((.05,.10,.26));key3((0,0,1.4),1.3);heap((0,.8,0),2.0,1.55,190,7,(.10,.17));c=cop((0,.75,1.45),0,'grin',True,.95);T=big('BIGGEST EVER?',(0,.8,4.05),.34,Y_(2.4));f=emp((.03,-.05,-.28),c.elb[1]);cap((0,0,-.35),(0,0,.95),.022,STEEL(),f);box((.36,0,.72),(.70,.02,.42),RED(),f,bev=0);text('L',(.36,-.02,.72),.001,WHT(),f,ext=.004);C=Rain(30,(0,.4,4.6),(0,0,-.5),(1.8,.6,1.),(.3,.2,.3),(.05,.08),t0=-1.,dt=2.4,g=2)
    hid(f,True)
    def u(p,t): c.pose(ra=(2.5,.25),re=.2,la=(.3,.55),le=1.5,head=(-.05,0,.12*sin(t*5)));c.live(t);f.rotation_euler=(2.6,.08*sin(t*7),0);C(t);T.scale=(pops(t,.35,9),)*3;T.rotation_euler.z=a_(p);a=-.45+.7*ease(p);camh((4.9*sin(a),.8-5.1*cos(a),1.7),(0,.7,2.25),25,t,.012)
    return u
def i_susp():
    W_((.03,.035,.05),.5);floor((.10,.11,.13),.5);box((0,1.2,1.8),(6,.1,4),mat('lnw',(.62,.64,.60),.8),None,bev=0);bxs([(0,1.13,.4+.4*i,6,.01,.022) for i in range(8)],BLK());C=[mystery((x,.5,0),0,i) for i,x in enumerate((-.86,0,.86))];H=[]
    for c in C: q=emp((0,-.36,.80),c.body);box((0,0,0),(.42,.02,.26),WHT(),q,bev=.005);text('SUSPECT',(0,-.015,0),.075,BLK(),q,ext=.002)
    light((0,-3,3.4),(0,.5,1.2),260,.3,(1,.95,.85));fl=light((.3,-3.4,1.7),(0,.5,1.3),0,.1,(.9,.95,1));T=big('NOT PROVEN GUILTY',(0,.2,2.62),.225,WE(2.4))
    def u(p,t):
        for i,c in enumerate(C): c.pose(la=(.62,-.25),ra=(.62,-.25),le=1.25,re=1.25,head=(.05*sin(t*2+i),0,.25*sin(t*1.4+i*2)));c.live(t+i)
        fl.data.energy=900*max(math.exp(-abs(t-a)*22) for a in(.12,.62,1.1));T.scale=(pops(t,1.65,8),)*3;camh(mix((-.9,-3.5,1.45),(.15,-3.15,1.5),ease(p)),(0,.5,1.55),25,t,.012)
    return u
# ================================================================ WHY
def j_scale():
    studio((.03,.17,.13));key3((0,0,1.5),1.1);cyl((0,.1,.08),.55,.14,DST(),bev=.03);cyl((0,.1,1.0),.05,1.8,G());b=emp((0,.1,1.9));cap((-.95,0,0),(.95,0,0),.035,G(),b);sph((0,0,0),.10,G(),b);P=[]
    for d in(-1,1): q=emp((d*.95,0,0));q.parent=b;cyl((0,0,-.62),.40,.04,G(),q,bev=.01);[cap((0,0,0),(.36*cos(a),.36*sin(a),-.61),.008,G(),q) for a in(.5,2.6,4.7)];P.append(q)
    g=goldbar((0,0,-.60),P[0],1.05);k=brick((0,0,0),0,.13,None,4,2,bev=True);k.parent=P[1];TG=big('GOLD',(-.95,.5,2.55),.24,Y_(2));TB=big('BRICKS',(.95,.5,2.55),.24,RG())
    def u(p,t): q=ease((t-1.42)/.16);z=max(0,1-q);k.location=(0,0,-.60+2.6*z*(t>.2)+9*(t<=.2)*0);s=.05*sin(t*3)*(q<1)-.0;w=ease((t-1.56)/.22);o=math.exp(-max(0,t-1.78)*3)*sin(max(0,t-1.78)*16)*.12;a=-.28*(1-w)+.30*w+o;b.rotation_euler=(0,a,0);[setattr(q_.rotation_euler,'y',-a) for q_ in P];f=max(0,t-1.72);g.location=(-.9*f,-.3*f,-.60+5.2*f-6.*f*f if f>0 else -.60);g.rotation_euler=(5*f,7*f,0);grow(TG,t,.12);grow(TB,t,.45);camh(mix((.7,-4.7,1.35),(-.05,-4.1,1.7),ease(p)),(0,.1,1.62),25,t,.012)
    return u
def j_study():
    studio((.05,.10,.26));key3((0,0,1.4),1.1);H=[2,3,4,6,8,11];B=[[brick((-1.10+.44*i,.4,.10+.115*j*1.15),i,.10,None,4,3) for j in range(h)] for i,h in enumerate(H)];tb=toybox((-.80,-.75,0),0,None,(.50,.28,.38),.2);lk=emp((-.62,-.55,.22));T=big('+10% / YEAR',(0,.3,2.42),.40,GG());N=big('AVERAGE, ONE STUDY',(0,.3,2.05),.17,WE(1.6))
    Tb,h=arrow((-1.2,.2,.65),(1.25,.2,1.75),Y_(2.6),.025,.05)
    def u(p,t):
        for i,(S_,n) in enumerate(zip(B,H)):
            for j,o in enumerate(S_): a=.35+.22*i+.05*j;f=max(0,1-(t-a)/.16);o.location.z=.0+.115*j+(2.6*f*f if t>a else 9)
        fly(Tb,h,t,1.9,.5);grow(T,t,2.25);grow(N,t,2.65);tb.rotation_euler.z=.2+.3*sin(t*2);camh(mix((-1.2,-4.1,1.1),(.25,-3.7,1.5),ease(p)),(0,.3,1.42),25,t,.012)
    return u
def j_bank():
    W_((.10,.09,.12),.7);box((0,0,-.05),(9,9,.1),mat('crp',(.10,.20,.42),.95,noise=30),None,bev=0);box((0,2.6,2),(9,.1,5),mat('rmw',(.40,.62,.80),.85),None,bev=0);box((1.35,1.5,.35),(1.3,2.0,.42),WOOD(),None,bev=.05);box((1.35,1.4,.62),(1.24,1.7,.20),RED(),None,bev=.08);box((1.35,2.2,.78),(.9,.4,.18),WHT(),None,bev=.08);[star((x,2.52,z),r,mat('strw',(1,.85,.2),.4,emit=1.2)) for x,z,r in((-1.6,3.2,.16),(-.5,3.7,.12),(.9,3.2,.15),(1.7,3.8,.1))];heap((0,.5,0),1.15,.62,110,5,(.07,.11));key3((0,.3,1.2),1.05)
    c=Char((0,.35,.50),0,'plain','grin',.80,suit=mat('kid',(.03,.42,.20),.8));hair(c.head,mat('kdh',(.30,.13,.03),.5),1);s=shades(c.head,True);[setattr(l.rotation_euler,'x',-1.35) for l in c.leg];M=[(box((0,0,0),(.26,.006,.12),mat('bill',(.22,.46,.20),.8,noise=14),None,bev=0),i) for i in range(26)];T=big('BANK',(0,2.2,2.95),.62,GG())
    def u(p,t):
        q=ease((t-.75)/.3);c.pose(la=(.4+1.0*q,.9*q+.1),ra=(.4+1.0*q,.9*q+.1),le=.6,re=.6,head=(-.08*q,0,.12*sin(t*6)));c.live(t);s.location.z=.55*(1-q);s.rotation_euler.x=0;grow(T,t,1.28)
        for o,i in M: z=3.9-((t-1.15)*1.9+i*.23)%4. if t>1.15 else 9;o.location=(-1.5+.62*((i*1.7)%5)+.1*sin(t*3+i),.0+.25*(i%4)-.3,z);o.rotation_euler=(t*3+i,t*2+i,i)
        camh(mix((-.8,-3.7,1.2),(.1,-3.2,1.45),ease(p)),(0,.5,1.55),25,t,.012)
    return u
# ================================================================ THE HOUSE OF HEADS
def k_house():
    W_((.014,.022,.055),1.,(.03,.045,.10));box((0,0,-.05),(60,60,.1),mat('ngr',(.035,.06,.035),.95,noise=6),None,bev=0);w=mat('hsw',(.55,.50,.42),.85);box((0,5,1.2),(4.2,2.6,2.4),w,None,bev=.02);r=mat('hsr',(.22,.06,.045),.8)
    me=bpy.data.meshes.new('rf');me.from_pydata([(-2.4,3.4,2.4),(2.4,3.4,2.4),(2.4,6.6,2.4),(-2.4,6.6,2.4),(-2.4,5,3.8),(2.4,5,3.8)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5)]);me.materials.append(r);o=bpy.data.objects.new('rf',me);lib.S.collection.objects.link(o);box((0,3.66,.95),(.85,.08,1.9),WOOD(),None,bev=.02);y=mat('wyl',(1,.72,.25),.4,emit=2.6);[box((x,3.67,1.4),(.85,.06,.8),y,None,bev=.02) for x in(-1.35,1.35)];[bxs([(x,3.62,1.4,.04,.04,.8),(x,3.62,1.4,.85,.04,.04)],WHT()) for x in(-1.35,1.35)];[brick((x+.15*i-.3,3.6,1.0+.13*(i%3)),i,.05,None,4,2) for x in(-1.35,1.35) for i in range(5)]
    sph((-6.5,24,14.5),1.,mat('moonm',(.95,.93,.82),.9,emit=2.2));e,L=policecar((1.6,.9,0),-1.0);C=[cop((x,.3,0),pi+a,'flat') for x,a in((-1.15,-.25),(-.10,.15))];light((-4,-4,6),(0,3,1),420,.8,MOON);T=big('2025',(0,3.0,4.35),.75,WE(2.2))
    def u(p,t): L(t,330);[c.walk(t+i*.2,1.6,.4) for i,c in enumerate(C)];[setattr(c.root.location,'y',.3+.55*t) for c in C];grow(T,t,1.0);camh(mix((-1.1,-5.2,.9),(.1,-4.4,1.9),ease(p)),mix((0,3,1.7),(0,3,2.0),ease(p)),25,t,.02)
    return u
def k_in():
    W_((.012,.014,.022),.5);floor((.10,.07,.05),.7);box((0,3.4,2.2),(9,.1,5),mat('inw',(.18,.17,.20),.9),None,bev=0);r=random.Random(8)
    for x in range(-4,5):
        n=3+int(3.4*abs(sin(x*1.9+1)))+(abs(x)>1)*2
        for z in range(n): toybox((x*.66+r.uniform(-.04,.04),2.6+r.uniform(-.1,.1),.47*z),r.randrange(6),None,(.62,.42,.46),r.uniform(-.10,.10))
    [toybox((d*1.35,1.3,.47*z),z+d,None,(.62,.42,.46),d*.4) for d in(-1,1) for z in range(4)];c=cop((-.15,0,0),pi-.3,'flat');t_=emp((0,-.05,-.33),c.elb[1]);cyl((0,0,-.08),.04,.24,DST(),t_);cyl((0,0,-.22),.065,.08,DST(),t_,r2=.045);S_=light((.2,.3,1.3),(0,3,1.5),900,.05,(1,.93,.75),'SPOT',.75);light((-2,-2,3),(0,1,1.2),55,.6,COOL);light((2,-1.5,2.5),(0,.5,1.4),45,.5,(1,.7,.45))
    def u(p,t): a=mix(-1.5,1.3,ease(p*1.05));aim(S_,(a,2.6,1.5+.5*sin(t*2.6)));c.pose(ra=(1.45,.05),re=.1,la=(.2,.15),head=(-.08,0,-.25*a));c.live(t);camh(mix((1.1,-3.1,1.7),(.5,-2.7,1.9),ease(p)),(0,1.6,1.55),25,t,.014)
    return u
def l_heads():
    W_((.008,.010,.018),.5);floor((.06,.04,.03),.7);H=rack(7,11,-1.65,.33,.25,.44,.9);S_=light((-.3,-2.6,2.2),(0,.9,1.4),650,.05,(1,.93,.75),'SPOT',.40);light((-2,-3,2),(0,.9,1.6),34,.8,COOL);W=light((0,-2.6,2.6),(0,.9,1.8),0,1.2,(1,.9,.8));T=big('HEADS.',(0,.6,3.42),.5,RG())
    def u(p,t):
        aim(S_,(mix(-1.2,.9,ease(t/1.0)),.9,mix(.7,2.2,ease(t/1.0))));q=ease((t-.95)/.25);W.data.energy=230*q;[setattr(e.rotation_euler,'z',.0+.55*sin(t*1.2+r*.4)*(1-q)) for e,r,c in H];grow(T,t,.52);camh(mix((-.5,-1.35,1.45),(0,-4.0,1.65),ease((t-.5)/1.2)),mix((-.3,.9,1.35),(0,.9,1.72),ease((t-.5)/1.2)),25,t,.012)
    return u
def l_sort():
    W_((.03,.03,.04),.5);floor((.10,.07,.05),.7);H=rack(3,6,-.90,.36,.90,.78,.6,lambda r,c:2-r,1.10);key3((0,.6,1.7),.9);L=[text(s,(0,.36,z),.17,m,ext=.012) for s,z,m in(('HAPPY',2.98,GG()),('ANGRY',2.20,RG()),('DEAD INSIDE',1.42,WE(1.8)))];A=[1.60,1.95,2.32]
    def u(p,t):
        for o,a in zip(L,A): grow(o,t,a)
        for e,r,c in H: k=2-r;e.location.z=.90+.78*r+.10*abs(sin((t-A[k])*10))*(A[k]<t<A[k]+.33);e.rotation_euler.z=.10*sin(t*3+c)
        q=ease((t-1.5)/.3);w=mix(2.60,1.35,ease((t-1.75)/.95));camh(mix((-.7,-2.4,1.5),(.0,-2.05,mix(2.2,1.55,ease((t-1.75)/.8))),q),mix((0,.6,1.75),(0,.6,mix(2.0,1.45,ease((t-1.75)/.8))),q),25,t,.010)
    return u
def l_who():
    W_((.03,.03,.04),.5);rack(4,9,-1.45,.36,.6,.55,1.6);c=cop((0,0,0),0,'flat');h=tiny((0,-.62,1.05),2,.95);key3((0,0,1.6),1.);
    def u(p,t): q=ease((t-.42)*5);c.pose(ra=(1.15,-.05),re=.95,la=(.2,.15),head=(mix(.25,-.03,q),0,mix(.12,0,q)),look=(0,mix(-.8,0,q)),browz=.07*q,brow=.35*q);c.live(t);c.wide(1+.35*q);c.mouth('open' if .2<t<1.05 and sin(t*20)>-.2 else 'flat');bpy.context.view_layer.update();h.location=c.elb[1].matrix_world@Vector((0,-.05,-.42));h.rotation_euler=(0,0,.2*sin(t*2));camh((0,mix(-2.5,-1.95,ease(p)),1.55),(0,0,1.60),25,t,.010)
    return u
# ================================================================ MORAL
def m_step():
    W_((.05,.06,.09),.6);box((0,0,-.05),(12,12,.1),mat('wdf',(.40,.22,.10),.5,noise=3),None,bev=0);box((0,3,2),(12,.1,6),mat('rmw2',(.18,.30,.45),.85),None,bev=0);b=brick((0,0,0),0,.17,None,4,2,bev=True);[brick((x,y,0),i,.12,None,4,2,(0,0,i*1.3)) for i,(x,y) in enumerate(((-1.1,.7),(1.0,.9),(.8,-.5),(-.9,-.4)))];f=emp((0,.1,0));s=SK();sph((0,.05,.20),(.34,.72,.20),s,f);sph((0,.45,.30),(.29,.36,.32),s,f);cap((0,.52,.35),(0,.62,2.6),.24,s,f);[sph((-.24+.125*i,-.66+.05*abs(i-1),.18),(.085 if i else .115,.12,.10 if i else .13),s,f,seg=20) for i in range(5)];key3((0,0,.8),1.);T=[star((0,0,0),.12,mat('sty',(1,.85,.1),.4,emit=3)) for _ in range(9)]
    def u(p,t):
        h=1.22;q=ease((t-.15)/(h-.15));z=mix(1.9,.19,q**1.6) if t<h else .19+3.4*(t-h)**.8;j=.03*sin(t*70)*(t>h);f.location=(j,.1,z);f.rotation_euler=(-.10*(t<h)-.30*(t>h),j,-1.15);k=max(0,t-h);b.scale=(.17,.17,.17*(1-.25*math.exp(-k*9)*(t>h)))
        for i,o in enumerate(T): a=i*.7;o.location=(2.6*k*cos(a),-.4,.35+2.6*k*abs(sin(a))) if k>0 else (0,0,-9)
        camh((mix(.5,.15,p),-3.3,1.0),(0,0,mix(1.05,.95,p)),25,t,.012+.06*math.exp(-k*8)*(t>h))
    return u
def m_dmg():
    W_((.02,.03,.06),.6);floor((.05,.07,.12),.12);box((0,3,2),(12,.1,7),mat('rnw',(.05,.08,.16),.8),None,bev=0);c=crook((0,0,-.36),0,True);c.gl.location=(0,0,.26);[setattr(l.rotation_euler,'x',1.45) for l in c.leg];cl=emp((0,0,2.02));m=mat('rcl',(.30,.34,.44),.95);[sph((x,0,z),(r,r*.8,r*.75),m,cl,seg=20) for x,z,r in((-.42,0,.30),(0,.10,.42),(.42,0,.30),(.2,-.05,.3),(-.2,-.05,.3))];D=[(cyl((0,0,0),.010,.14,mat('swt',(.55,.78,1),.05,emit=.5),None,v=6),i) for i in range(30)];light((-1.5,-2.2,2.6),(0,0,1.),110,.4,(.75,.85,1));light((1.8,-1.6,1.4),(0,0,1.),50,.4,(1,.6,.35));rim(150);T=[big('EMOTIONAL',(0,.1,3.12),.34,RG()),big('DAMAGE',(0,.1,2.74),.34,RG())]
    def u(p,t):
        c.pose(la=(2.2,.5),ra=(2.2,.5),le=.5,re=.5,head=(-.42,0,.06*sin(t*4)),brow=.6,browz=.03,look=(0,.6),lid=.15);c.idle(1.);[setattr(o,'location',(-.7+.36*((i*1.7)%4),-.35+.2*(i%4),1.9-((t*3.4+i*.21)%2.1))) for o,i in D];cl.location.x=.04*sin(t*3);[grow(o,t,.62+.45*i,1.,9) for i,o in enumerate(T)];a=.7-.9*ease(p);camh((4.*sin(a),-4.*cos(a),.95),(0,0,1.75),25,t,.014)
    return u
def n_q():
    studio((.13,.05,.24));key3((0,0,1.3),1.25);r=random.Random(5);[cash((-1.02+.36*(i%3)-.36+.36*0,.55+.17*(i//3%3),.105*(i//9)),None,r.uniform(-.08,.08),1.) for i in range(63)];heap((.98,.75,0),.72,.80,85,6,(.07,.11));c=crook((0,.1,0),0);A=big('A',(-.92,-.1,2.45),.62,GG());B=big('B',(.92,-.1,2.45),.62,RG());TA=big('CASH',(-.86,-.1,1.28),.24,GG());TB=big('BRICKS',(.86,-.1,1.28),.20,RG());Q=[(cash((0,0,-9),None,0,.8),brick((0,0,-9),i,.08,None,4,2),i) for i in range(12)]
    def u(p,t):
        a=ease((t-.75)/.2)*(1-ease((t-1.65)/.2));b=ease((t-1.75)/.2)*(1-ease((t-2.55)/.2));e=ease((t-2.55)/.25);c.pose(la=(.3+1.1*a+1.1*e,.75*a+.5*e+.1),ra=(.3+1.1*b+1.1*e,.75*b+.5*e+.1),le=.25+.5*e,re=.25+.5*e,head=(-.03,.10*(b-a),.60*(b-a)+.08*sin(t*7)*e));c.idle(1.);grow(A,t,.80);grow(TA,t,1.0);grow(B,t,1.85);grow(TB,t,2.05)
        for x,y,i in Q: q=((t*.7+i/12)%1);x.location=(-1.05+.25*sin(i*2),1.5,3.6-3.*q);x.rotation_euler=(q*6,q*4,i);y.location=(1.05+.25*sin(i*3),1.5,3.6-3.*q);y.rotation_euler=(q*5,q*7,i)
        camh(mix((.0,-4.2,1.3),(0,-3.55,1.5),ease(t/3.)),(0,.2,1.62),25,t,.012)
    return u
CUTS=[(0,a_loot,'cut'),(2.7500,a_face,'cut'),(3.5417,b_cap,'whip'),(5.7083,b_cal,'cut'),(6.7083,c_truck,'whip'),(9.9583,c_map,'zoom'),(11.1250,d_ghost,'cut'),(13.5833,e_desert,'whip'),(16.0000,e_sus,'zoom'),(18.9167,f_cops,'whip'),(20.3333,f_dip,'cut'),(22.0417,f_nope,'cut'),(23.4583,g_guess,'cut'),(27.3333,g_lego,'cut'),(29.8750,h_sand,'whip'),(32.2917,h_aura,'zoom'),(33.7083,h_big,'whip'),(35.6667,i_susp,'cut'),(39.0000,j_scale,'whip'),(43.5417,j_study,'cut'),(47.3750,j_bank,'whip'),(50.5417,k_house,'black'),(52.7083,k_in,'cut'),(54.6667,l_heads,'cut'),(57.9167,l_sort,'whip'),(61.1667,l_who,'cut'),(63.2083,m_step,'cut'),(65.0417,m_dmg,'cut'),(67.2917,n_q,'whip')]
END=71.5833
