"""shot library. A (artists.py) holds look, words and palette of the current video. Every shot: build() -> update(k 0..1, t in shot, T song time)"""
import hero as H;from hero import *
BT=.7;FPS=24;A={}
def star(loc=(0,0,0),rz=0,scale=1,**k): q=dict(A["look"]);q.update(k);q.setdefault("pend",A["pend"]);return Hero(loc,rz,scale,seed=0,**q)
def mate(i,loc,rz=0,scale=.96,**k): q=dict(A["crew"][i%4]);q.update(k);return Hero(loc,rz,scale,seed=i+1,**q)
def glasses(h): return h.shades() if A.get("shades",1) else None
def pulse(T,k=7): x=(T/BT)%1;return math.exp(-x*k)*min(1,x*20)
def rap(h,T,on=True):
    """generic rap mouth on 16th notes (no lyrics, so it fits every part of the song)"""
    q=T/BT*4;i=int(q);r=random.Random(i*7+3);x=q-i;o=[0,.95,.55,.8,.35,.7][r.randrange(6)] if i%16<14 else 0;o2=random.Random(i*7+10).choice((.2,.6,.9));h.lips((o*(1-x)+o2*x*.6)*(1 if on else 0),r.choice((.75,.95,1.1)))
def C(a,b,k,l0=50,l1=None,T=0,dof=None,focus=None,roll=0,amt=.012):
    """camera move from a=(loc,target) to b, with a small zoom kick on every beat"""
    e=k*.45+ease(k)*.55;l1=l1 or l0;camh(mix(a[0],b[0],e),mix(a[1],b[1],e),mix(l0,l1,e)*(1+.035*pulse(T)),T,amt,dof,roll,focus)
gold=lambda:mat('goldc',(1,.62,.16),.18,1)
def cross(h,t=0): h.pose(la=(.21,-.30,.33),ra=(-.21,-.36,.27),lh='fist',rh='fist',lp=(-1,-.7,-.45),rp=(1,-.7,-.45),brow=.16,rest='flat',lid=.16,head=(.02,0,0))
def confetti(n=60,c=(1,.62,.16),seed=1,box_=((-2,2),(-1.5,1.5),(0,3.5)),s=.02):
    r=random.Random(seed);m=mat('conf%.1f'%c[1],c,.3,.6,emit=.8);o=[]
    for i in range(n): b=mesh([(-s,0,-s*.6),(s,0,-s*.6),(s,0,s*.6),(-s,0,s*.6)],[(0,1,2,3)],m);b['p']=[r.uniform(*q) for q in box_];b['w']=r.uniform(2,8);o.append(b)
    def u(t,v=.7,z0=0,H_=3.5):
        for b in o: p=b['p'];b.location=(p[0]+.12*sin(t*b['w']+p[1]),p[1],z0+(p[2]-v*t)%H_);b.rotation_euler=(t*b['w'],t*2,p[0]*9+t*b['w']*.7)
    return u
def crown(p=None,loc=(0,0,0)):
    r=emp(loc,p);n=40;V=[];F=[]
    for i in range(n): a=2*pi*i/n;z=.12+.15*abs(((i*5/n)%1)*2-1);V+=[(.27*cos(a),.27*sin(a),0),((.31+.05*z)*cos(a),(.31+.05*z)*sin(a),z)]
    for i in range(n): j=(i+1)%n;F.append((2*i,2*j,2*j+1,2*i+1))
    o=mesh(V,F,gold(),r,False);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.025;tor((0,0,.01),.275,.025,gold(),r);tor((0,0,.07),.285,.012,gold(),r)
    for i in range(5): a=2*pi*i/5;sph((.325*cos(a),.325*sin(a),.285),.033,gold(),r,seg=16);a+=pi/5;sph((.295*cos(a),.295*sin(a),.06),(.03,.03,.035),mat('ruby',(.75,.005,.02),.08),r,seg=14)
    return r
def throne():
    r=mat('velv',TH['velvet'],.65);g=gold();box((0,.35,.32),(1.0,.8,.24),r,bev=.09);box((0,.72,1.15),(1.0,.18,1.7),r,bev=.08);box((0,.80,1.15),(1.14,.12,1.86),g,bev=.05)
    for i in range(3):
        for j in range(4): sph((-.3+.3*i,.62,.65+.33*j),.028,g,seg=14)
    for d in(-1,1): box((.56*d,.35,.58),(.16,.85,.12),g,bev=.04);box((.56*d,-.02,.28),(.12,.12,.52),g,bev=.03);sph((.56*d,-.08,.62),.10,g);cap((.52*d,.8,1.9),(.52*d,.8,2.25),.05,g);sph((.52*d,.8,2.36),.09,g)
    box((0,.1,-.05),(3.4,2.6,.1),mat('dais',(.02,.012,.016),.18),bev=.02);box((0,-.4,-.15),(4.6,3.6,.1),mat('dais'),bev=.02);box((0,-1.6,-.02),(1.0,3.6,.02),r,bev=0)
def sithero(h,z=.40): h.sit(1.42);h.r.location=(0,.17,z-.44)
# ------------------------------------------------------------------ shots: build and return update(k 0..1, t in the shot, T song time)
def chain():
    city();h=star()
    def u(k,t,T):
        h.pose(lh='fist',la=(-.34,-.10,.02),ra=(.30,-.34,.30),rh='grip',brow=.14,rest='flat',lid=.12,head=(.10-.12*k,0,0));h.alive(T,BT,.6);h.pd.rotation_euler=(.1*sin(t*7),.25*sin(t*5)*math.exp(-t),0);h.lips(0)
        C(((.10,-1.10,.86),(0,-.2,.72)),((.10,-1.55,1.42),(0,-.1,1.42)),k,62,56,T,2.2)
    return u
def shades():
    city(5);h=star();g=h.shades()
    def u(k,t,T):
        x=back(t/.42);y=max(0,1-x);g.location=(0,-.03,.75*(1-x));g.rotation_euler=(.9*y,0,.5*y);h.pose(la=(-.36,-.05,-.02),ra=(.36,-.30,.20),lh='fist',rh='point',brow=.10,rest='flat',browz=.02*pulse(T),head=(.12*math.exp(-abs(t-.42)*9),0,0));h.alive(T,BT,.8);rap(h,T,t>.75);C(((-.35,-1.75,1.62),(0,0,1.50)),((.15,-1.55,1.58),(0,0,1.52)),k,50,54,T,2.2)
    return u
def throne_(k0=0):
    city(7);throne();h=star();g=glasses(h);c=crown(h.h,(0,0,.62));f=confetti(70,box_=((-2.2,2.2),(-1,1.8),(0,3.5)));light((0,-1.2,3.6),(0,.2,1.),260,.6,(1,.8,.5));H_=[mate(0,(-1.35,.55,0),.25),mate(2,(1.35,.55,0),-.25)]
    def u(k,t,T):
        x=ease(t/1.5);s=math.exp(-max(0,t-1.5)*6)*(t>1.5) if not k0 else 0;c.location.z=(.63+.95*(1-x)-.03*s) if not k0 else .63;c.rotation_euler=(-.08,0,(1-x)*2.5 if not k0 else 0)
        h.pose(la=(-.50,-.28,.13),ra=(.50,-.28,.13) if not k0 else (.30+.1*pulse(T),-.42,.42+.05*pulse(T)),lh='grip',rh='grip' if not k0 else 'open',lp=(-1,.6,-.3),rp=(1,.6,-.3),brow=.12,rest='flat',head=(.10*s,0,0));sithero(h);h.alive(T,BT,.7);rap(h,T,t>1.6 or k0);f(T)
        for i,m in enumerate(H_): cross(m);m.alive(T,BT);m.lips(0)
        if k0: C(((.0,-2.1,1.45),(0,.3,1.38)),((0,-4.2,1.5),(0,.3,1.22)),k,50,46,T,3.5)
        else: C(((-1.4,-3.4,.75),(0,.3,1.30)),((.45,-2.7,1.25),(0,.3,1.40)),k,44,50,T,3.5)
    return u
def landmark(k):
    a=mat('glas',tuple(x*1.2 for x in TH['sky']),.15,.6);y=11;L=mat('pyr',TH['accent'],.4,emit=1.2)
    if k=='ffm':         # Messeturm with pyramid, twin glass towers, antenna tower
        box((-4.6,y,2.0),(1.3,1.3,9),a);cyl((-4.6,y,7.3),.95,1.7,L,None,(0,0,pi/4),4,r2=.02);[box((4.2+1.35*i,y+.6*i,1.8),(1.0,1.0,9.4),a) for i in(0,1)];box((1.7,y+2,2.4),(1.5,1.1,11),a);cyl((1.7,y+2,9.),.05,3.,L,v=10)
        windows([(-4.6,y,-2.5,1.3,1.3,9),(4.2,y,-2.9,1,1,9.4),(5.55,y+.6,-2.9,1,1,9.4),(1.7,y+2,-3.1,1.5,1.1,11)],4,.5)
    if k=='berlin':      # TV tower
        c=mat('conc',(.32,.30,.34),.6);cyl((-1.1,y,2.4),.42,11,c,r2=.16);sph((-1.1,y,7.6),.85,mat('ball',(.55,.55,.62),.18,.9));tor((-1.1,y,7.6),.86,.05,L);cyl((-1.1,y,9.3),.13,1.8,mat('rw',(.8,.05,.05),.5),r2=.09);cyl((-1.1,y,10.9),.07,1.6,mat('wh2',(.85,.85,.85),.5));cyl((-1.1,y,12.),.03,1.2,mat('rw'));light((-1.1,y-3,3),(-1.1,y,6),900,2,TH['key'])
    if k=='paris': eiffel((-.9,y,-2.),1.15)
    if k=='essen':       # winding tower
        m=mat('steel',(.40,.05,.03),.45);x=-.9
        for d in(-1,1):
            for e in(-.6,.6): cap((x+1.0*d,y+e,-2),(x+.45*d,y+e,6.4),.10,m)
            cap((x+.4,y+.6*d,6.),(x+4.4,y+.6*d,-2),.10,m);tor((x+.75*d,y,7.0),.72,.07,L,None,(pi/2,0,0));[cap((x+.75*d,y,7.0),(x+.75*d+.7*cos(q),y,7.0+.7*sin(q)),.03,m) for q in[pi*i/3 for i in range(6)]]
        for i in range(6): w=1.0-.55*(i/5.);z=-1.2+1.5*i;[cap((x-w,y+e,z),(x+w,y+e,z),.06,m) for e in(-.6,.6)];cap((x-w,y-.6,z),(x+w*.8,y-.6,z+1.4),.05,m)
        box((x,y,6.35),(2.6,1.5,.14),m);light((x,y-4,3),(x,y,4),1400,2,TH['key'])
    if k=='ny':
        for x,w,h in((-1.0,1.7,10.5),(4.9,1.4,8)): box((x,y,h/2-3),(w,w,h),a);box((x,y,h-2.5),(w*.7,w*.7,1.4),a);box((x,y,h-1.4),(w*.4,w*.4,1.2),a);cyl((x,y,h+.3),.07,2.6,L,v=10,r2=.02);windows([(x,y,-3,w,w,h),(x,y,h-3.1,w*.7,w*.7,1.3)],int(h),.62)
    if k=='toronto':
        c=mat('conc',(.32,.30,.34),.6);cyl((-1.1,y,2.6),.5,11.5,c,r2=.15);cyl((-1.1,y,7.2),.55,.34,c,r2=.95);cyl((-1.1,y,7.55),.95,.35,mat('ball',(.55,.55,.62),.18,.9));tor((-1.1,y,7.5),.96,.05,L);cyl((-1.1,y,8.0),.6,.5,c,r2=.2);cyl((-1.1,y,10),.10,4,mat('wh2',(.85,.85,.85),.5),r2=.02);light((-1.1,y-3,3),(-1.1,y,6),900,2,TH['key'])
def eiffel(loc,s=1.):
    r=emp(loc);r.scale=(s,)*3;m=mat('eif',(.42,.24,.09),.4,.3,emit=.10);L=mat('eifl',(1,.72,.30),.4,emit=6);f=lambda z:1.75*math.exp(-z*.36)+.05
    Z=[.0,.7,1.4,2.2,3.0,3.9,4.8,5.8,6.8,7.8,8.8]
    for a in(-1,1):
        for b in(-1,1):
            for z,q in zip(Z,Z[1:]):
                cap((a*f(z),b*f(z),z),(a*f(q),b*f(q),q),.075-.004*z,m,r);cap((a*f(z)*.55,b*f(z),z),(a*f(q),b*f(q),q),.032,m,r) if z<4 else 0;sph((a*f(z),b*f(z),z),.055,L,r,seg=8)
    for z,q in zip(Z,Z[1:]):
        for b in(-1,1): cap((-f(z),b*f(z),z),(f(q),b*f(q),q),.030,m,r);cap((f(z),b*f(z),z),(-f(q),b*f(q),q),.030,m,r)
    for z in(1.4,3.9,8.8): box((0,0,z),(2*f(z)+.3,2*f(z)+.3,.14),m,r,bev=.02);tor((0,0,z),f(z)*1.1+.1,.03,L,r)
    cyl((0,0,9.6),.05,1.6,m,r,v=10);sph((0,0,10.4),.09,L,r);return r
def sat(c): return tuple(x**1.9 for x in c)
def cityslam():
    city(11);m=mat('n069',A.get('codec',TH['neon']),.3,emit=.55);c_=A['code'];n_=len(c_);S_=BT if n_<4 else BT*.5;W=[word(c,(-.45+(i-(n_-1)/2)*(1.3 if n_<4 else 3.75/n_),.6,.95),2.6 if n_<4 else 8.2/n_,m,ext=.18) for i,c in enumerate(c_)];h=star((1.8,-1.0,0),-.12);s=[]
    landmark(A['land'])
    def u(k,t,T):
        for i,o in enumerate(W): x=t-i*S_;o.location.z=1.12+3.6*(1-min(1,max(0,x+.22)/.22))**1.0+.10*math.exp(-max(0,x)*8)*sin(max(0,x)*30)*-1;o.rotation_euler.y=.06*math.exp(-max(0,x)*5)*sin(x*22)*(x>0)
        h.pose(la=(-.42,-.25,.50-.04*pulse(T)),ra=(.42,-.25,.50-.04*pulse(T)),lh='point',rh='point',brow=.1,lt=2.6,rt=-2.6);h.alive(T,BT);rap(h,T);q=sum(math.exp(-(t-i*S_)*9)*(t>i*S_) for i in range(len(W)))*.03
        C(((-1.3,-5.4,.65),(.10,0,1.32)),((.9,-4.9,1.35),(.15,0,1.28)),k,42,45,T,None,amt=.012+q)
    return u
def mic1():
    studio();h=star();micro((-.05,-.66,1.20),None,(.35,0,0));hp=emp((0,0,0),h.h);m=mat('hpm',(.02,.02,.024),.3);tube([(-.40,0,.42),(-.36,0,.72),(0,0,.86),(.36,0,.72),(.40,0,.42)],.030,m,hp);[(cyl((.405*d,0,.38),.125,.09,m,hp,(0,pi/2,0),bev=.02),tor((.445*d,0,.38),.075,.010,gold(),hp,(0,pi/2,0))) for d in(-1,1)]
    def u(k,t,T): a=pulse(T);h.pose(la=(-.40,-.32,.45+.10*a),ra=(.40,-.32,.55),lh='open',rh='claw',brow=.2,browz=.01,head=(0,0,.12),lid=.1 if a<.3 else .5);h.alive(T,BT,1.3);rap(h,T);C(((1.15,-1.75,1.40),(.0,-.15,1.42)),((.60,-1.60,1.62),(.0,-.15,1.44)),k,44,47,T,2.4)
    return u
def speaker():
    studio();b=emp((0,-.2,.85));m=mat('spk',(.018,.018,.022),.45);box((0,.3,0),(1.5,.7,1.9),m,b,bev=.05);R=[]
    for z,q in((-.32,.50),(.50,.26)): tor((0,-.06,z),q,.035,gold(),b,(pi/2,0,0));e=emp((0,-.05,z),b);R.append(e);cyl((0,.10,0),q*.96,.18,mat('cone',(.05,.05,.06),.5),e,(pi/2,0,0),r2=q*.35);tor((0,0,0),q*.88,.045,mat('mblk',(.02,.02,.025),.4),e,(pi/2,0,0));sph((0,.10,0),(q*.36,.12,q*.36),mat('capg',(.75,.45,.10),.2,1),e)
    [sph((x,-.06,z),.028,gold(),b,seg=12) for x in(-.68,.68) for z in(-.86,.86)];f=confetti(50,(1,.10,.05),3,((-1.6,1.6),(-1.4,-.4),(0,3)),.012);T3=[tor((0,-.4,.53),1,.008,mat('ringm%d'%i,(1,.25,.05),.4,emit=6),None,(pi/2,0,0)) for i in range(2)]
    def u(k,t,T):
        a=pulse(T,5)
        for e in R:e.location.y=-.05-.10*a+.012*sin(T*90)*a
        b.scale=(1+.03*a,1,1+.03*a)
        for i,o in enumerate(T3): x=((T/BT)+i*.5)%1;o.scale=(.5+1.3*x,)*3;o.location.y=-.4-.8*x;o.data.materials[0];emis(o.data.materials[0],7*(1-x)**2)
        f(T,-.9);C(((-.5,-2.6,.8),(0,0,.9)),((.35,-2.1,1.05),(0,0,.9)),k,40,44,T,None,amt=.012+.03*a)
    return u
def crew(night=9):
    city(night);h=star();M=[mate(0,(-.95,.65,0),.16),mate(1,(.95,.65,0),-.16),mate(2,(-1.85,1.15,0),.25),mate(3,(1.85,1.15,0),-.25)]
    def u(k,t,T):
        up=ease((t-.05)/.35);cross(h);h.alive(T,BT,.8);rap(h,T)
        for i,m in enumerate(M):
            cross(m) if t>BT*(1+.0*i) else m.pose(brow=.12,rest='flat',look=(0,0));m.alive(T,BT,1.);m.lips(0)
        C(((-.2,-2.3,.95),(0,0,1.40)),((.25,-4.3,1.15),(0,.3,1.08)),k,42,46,T,4)
    return u
def car_(p=None):
    """black sports saloon, front to -y"""
    r=emp((0,0,0),p);b=mat('lack',A.get('carc',(.006,.006,.009)),.10,.3);gl=mat('cgl',(.01,.012,.02),.05);ch=mat('chrom',(.7,.7,.75),.12,1);L=mat('hled',(.85,.93,1),.3,emit=22);ty=mat('tyre',(.012,.012,.013),.8)
    prof=[(-2.25,.32),(-2.28,.62),(-2.1,.80),(-1.0,.95),(-.35,1.36),(.75,1.40),(1.55,1.02),(2.15,.98),(2.22,.40),(1.9,.28)];n=len(prof);V=[];F=[]
    def wd(z,y): return (.93 if z<.96 else .93-.62*(z-.96))*(1-.05*max(0,abs(y)-1.7))
    for sx in(-1,-.55,.55,1): V+=[(sx*wd(z,y),y+(.10 if abs(sx)==1 and y<-2 else 0),z) for y,z in prof]
    for a in range(3): F+=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for i in range(n)]
    F+=[tuple(range(n))[::-1],tuple(3*n+i for i in range(n))];o=mesh(V,F,b,r,False);x=o.modifiers.new('b','BEVEL');x.width=.05;x.segments=3
    mesh([(-.72,-.98,.985),(.72,-.98,.985),(.60,-.40,1.345),(-.60,-.40,1.345)],[(0,1,2,3)],gl,r);[mesh([(.955*d,-.72,.97),(.955*d,1.15,.98),(.70*d,.62,1.35),(.70*d,-.26,1.33)],[(0,1,2,3)],gl,r) for d in(-1,1)]
    for d in(-1,1):
        box((.66*d,-2.24,.70),(.36,.10,.07),L,r,bev=.02);box((.70*d,-2.27,.43),(.30,.06,.13),mat('mblk',(.02,.02,.025),.4),r);sph((1.02*d,-.62,1.0),(.11,.08,.07),b,r)
        for y in(-1.42,1.38): cyl((.86*d,y,.34),.345,.24,ty,r,(0,pi/2,0),bev=.03);cyl((.965*d,y,.34),.24,.05,ch,r,(0,pi/2,0),v=10);cyl((.985*d,y,.34),.07,.05,b,r,(0,pi/2,0));tor((.90*d,y,.36),.40,.065,b,r,(0,pi/2,0))
    box((0,-2.29,.60),(.80,.05,.26),mat('mblk'),r,bev=.03);[box((-.32+.08*i,-2.32,.60),(.016,.02,.23),ch,r,bev=0) for i in range(9)];box((0,-2.32,.36),(.52,.02,.115),mat('whp',(.9,.9,.9),.4),r,bev=.008);word(A['plate'],(0,-2.335,.36),.095,mat('mblk'),r,ext=.002)
    return r
def street():
    city(13,False);box((0,10,-.05),(12,50,.1),mat('asph',(.018,.016,.024),.13,noise=14),bev=0);m=mat('mark',(.8,.7,.6),.5,emit=.4);L=[box((x,i*3.2,.005),(.12,1.5,.01),m,bev=0) for i in range(-1,8) for x in(-2,2)]
    P=[]
    for i in range(8):
        for d in(-1,1): e=emp((3.7*d,i*4.,0));P.append(e);cyl((0,0,1.7),.05,3.4,mat('post',(.02,.012,.02),.4),e);o=neon((-.05*d,0,.3),(-.05*d,0,3.2),TH['neon'] if d>0 else TH['neon2'],10);o.parent=e
    def u(v): 
        for i,o in enumerate(L): o.location.y=(((i//2)*3.2+v)%28.8)-3.2
        for i,o in enumerate(P): o.location.y=((i//2)*4.+v)%32-3
    return u
def ride():
    s=street();c=(sport if A.get('car')=='sport' else car_)();light((-3,-5,3),(0,-1,.6),500,2.5,(.6,.7,1));light((3,-4,1.5),(0,-1,.6),350,1.5,(1,.10,.10))
    for d in(-1,1): beam((.66*d,-2.35,.70),(.95*d,-6.5,.05),.75,(.8,.9,1),.10,.05)
    def u(k,t,T): s(14*T);a=pulse(T);c.location=(.10*sin(T*2),0,.012*sin(T*31));c.rotation_euler=(-.012*a,.012*sin(T*2),.05*sin(T*2+1));C(((2.7,-5.6,.45),(0,-.7,.75)),((-2.0,-4.9,1.15),(0,-.5,.7)),k,38,44,T,None,roll=.05*(1-2*k),amt=.03)
    return u
def wheel():
    s=street();h=star((0,0,-.35));glasses(h);m=mat('mblk',(.02,.02,.025),.4);w=emp((0,-.60,.70),None,(-.45,0,0));tor((0,0,0),.27,.030,m,w,(pi/2,0,0));cyl((0,0,0),.085,.05,m,w,(pi/2,0,0));[cap((0,0,0),(.25*cos(a),0,.25*sin(a)),.022,m,w) for a in(0,pi,-pi/2)];sph((0,-.03,0),(.045,.012,.045),gold(),w);box((0,.42,.72),(1.0,.22,1.5),mat('lea',(.10,.005,.01),.35),bev=.10);box((0,.45,1.48),(.5,.18,.32),mat('lea'),bev=.08)
    for d in(-1,1): tube([(1.05*d,-1.0,.9),(.98*d,-.5,1.75),(.85*d,.4,2.05),(.80*d,1.4,2.0)],.055,m)
    light((0,-1.6,1.0),(0,0,1.2),70,.8,(1,.35,.2));b=light((1.4,-.8,1.8),(0,0,1.2),0,.5,(1,.2,.25))
    def u(k,t,T): s(-14*T);b.data.energy=170*(.5+.5*sin(T*13))**4;a=.18*sin(t*2.6);w.rotation_euler.y=a;h.pose(la=(-.25*cos(a),-.58,.52+.20*a),ra=(.25*cos(a),-.58,.52-.20*a),lh='grip',rh='grip',brow=.12,rest='flat',look=(.4*sin(t*2),0),head=(0,0,.10*sin(t*2.2)));h.alive(T,BT,1.2);rap(h,T);C(((-.75,-1.75,1.32),(.02,0,1.13)),((.45,-1.65,1.22),(0,0,1.13)),k,44,46,T,2.8,amt=.02)
    return u
def boxing():
    city(15);h=star((-.45,0,0),.95);R=mat('glov',(.55,.006,.012),.28)
    for i in(0,1): sph((0,-.01,-.075),(.115,.12,.135),R,h.hand[i]);sph(((.09,-.09)[i],-.04,-.04),(.05,.055,.08),R,h.hand[i]);tor((0,0,.05),.075,.035,mat('whp',(.9,.9,.9),.4),h.hand[i])
    P=emp((.46,-.60,2.75));B=emp((0,0,0),P);lm=mat('bagm',(.035,.03,.04),.35);cyl((0,0,-1.42),.30,1.15,lm,B,bev=.05);[tor((0,0,z),.303,.020,mat('bagr',(.6,.01,.02),.4),B) for z in(-.95,-1.9)];o=word(A['code'],(-.02,-.315,-1.42),.36 if len(A['code'])<4 else .28,mat('whp'),B,ext=.006);[tube([(.24*cos(a),.24*sin(a),-.86),(0,0,-.35)],.012,mat('chrom',(.7,.7,.75),.12,1),B) for a in(.3,1.9,3.4,5.)];cap((0,0,-.35),(0,0,.6),.016,mat('chrom'),B)
    for z in(.65,1.05,1.45): cyl((0,1.6,z),.026,9,mat('whp') if z!=1.05 else mat('bagr'),None,(0,pi/2,0),12)
    r=random.Random(3);sp=[(sph((0,0,0),r.uniform(.010,.022),mat('sprk',(1,.6,.25),.4,emit=9),seg=8),Vector((r.uniform(-1,.4),r.uniform(-1.4,-.2),r.uniform(-.3,1.3)))*1.6) for _ in range(26)]
    for o,_ in sp:o['r']=o.scale[0]
    def u(k,t,T):
        q=t/BT;i=int(q);x=q-i;j=i%2;hit=math.exp(-((x-.03)*9)**2) if x<.6 else math.exp(-((x-1.03)*9)**2);nx=x>.6
        jj=(1-j) if nx else j;g=[(-.17,-.36,.62),(.17,-.36,.62)];g[jj]=mix(g[jj],(0,-.62,.56),hit);h.pose(la=g[0],ra=g[1],lh='fist',rh='fist',lp=(-1,.1,-1),rp=(1,.1,-1),brow=.32,rest='flat',turn=(.28 if jj==0 else -.28)*hit*-1,lean=.10*hit,look=(.2,0));h.alive(T,None,.5);h.lips(.5*hit,1.1);sw=math.exp(-x*2.6)*sin(x*7);P.rotation_euler=(-.10*sw,-.16*sw,0);P.rotation_euler.z=.1*sw
        for o,v in sp: tt=x*BT;o.location=Vector((.14,-.42,1.15))+v*tt+Vector((0,0,-2.6*tt*tt));o.scale=(o['r']*max(.001,1-x*1.7),)*3
        C(((-.8,-3.0,1.05),(.05,-.2,1.25)),((.75,-2.75,1.45),(.05,-.2,1.28)),k,44,48,T,3.2,amt=.012+.05*hit*(x<.3))
    return u
def phone():
    city(25);p=emp((0,0,1.3),None,(-.10,0,0));box((0,0,0),(1.02,.085,2.0),mat('pbod',(.012,.012,.016),.2,.6),p,bev=.09);box((0,-.045,0),(.94,.01,1.92),mat('scr',(.05,.018,.07),.5,emit=.5),p,bev=.0)
    h=star((0,0,0),0,.62);h.r.parent=p;h.r.location=(0,-.20,-.92);w=mat('uiw',(1,1,1),.5,emit=1.);rd=mat('uir',(1,.03,.13),.4,emit=1.4)
    def heart(loc,s,par,m):
        e=emp(loc,par);e.scale=(s,)*3;V=[(16*sin(a)**3/17,0,(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a))/17) for a in[2*pi*i/40 for i in range(40)]];o=mesh(V,[tuple(range(40))],m,e);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.35;y=o.modifiers.new('b','BEVEL');y.width=.08;y.segments=2;return e
    H0=heart((.36,-.09,.10),.062,p,rd);cn=word('0',(.36,-.09,-.03),.075,w,p,ext=.002);[word(x,(.36,-.09,z),.06,w,p,ext=.002) for x,z in(('9.241',-.30),('6.987',-.52))]
    sph((.36,-.09,-.19),(.052,.015,.044),w,p,seg=20);mesh([(.32,-.09,-.46),(.32,-.09,-.35),(.40,-.09,-.35),(.40,-.09,-.46),(.36,-.09,-.42)],[(4,3,2,1,0)],w,p);word(A['handle'],(-.42,-.09,-.76),.075,w,p,ext=.002,ax='LEFT');word('Für dich',(0,-.09,.84),.075,w,p,ext=.002);r=random.Random(4);HH=[(heart((0,0,0),r.uniform(.04,.10),None,rd),r.uniform(-.9,.9),r.uniform(0,1),r.uniform(.8,1.4)) for _ in range(26)]
    def u(k,t,T):
        cn.data.body='{:,}'.format(int(1000000*ease(t/1.7)**2)).replace(',','.') if t<1.7 else '1 MIO.';H0.scale=(.062*(1+.35*pulse(T)),)*3;p.rotation_euler=(-.08,0,.35*(1-ease(t/1.2))-.18+.05*sin(T*2))
        h.pose(la=(-.38,-.28,.40+.08*pulse(T)),ra=(.34,-.30,.55),lh='open',rh='point',brow=.1);h.alive(T,BT,1.4);rap(h,T)
        for e,x,o,v in HH: z=(o*3+t*v*1.6)%3;e.location=(x+.10*sin(z*4+o*9)+.0,-.5-.3*o,z);e.rotation_euler=(0,.3*sin(z*3+o*5),.5*sin(z*2));show(e,z<3*ease(t/.8+.15))
        C(((-.45,-3.1,1.40),(0,0,1.36)),((.25,-2.5,1.38),(.02,0,1.36)),k,44,43,T,4)
    return u
def chess():
    world(tuple(x*.6 for x in TH['sky']),1.2,tuple(x*.7 for x in TH['sky2']));rig(230,380,60,at=(0,0,.6));A,Bm=mat('sqw',(.55,.48,.42),.15),mat('sqb',(.02,.012,.02),.12);[box((-3.5+i,-2.5+j,-.05),(1,1,.1),A if (i+j)%2 else Bm,bev=.008) for i in range(8) for j in range(7)]
    wh=mat('pcw',(.72,.66,.58),.25);bl=mat('pcb',(.03,.022,.03),.2)
    def pawn(x,y,m,s=1.): e=emp((x,y,0));e.scale=(s,)*3;lathe([(.30,0),(.31,.06),(.24,.13),(.13,.24),(.10,.50),(.17,.56),(.10,.60),(.09,.62)],m,e,28);sph((0,0,.76),.165,m,e);return e
    K=emp((-.5,-.5,0));g=gold();lathe([(.42,0),(.43,.10),(.34,.18),(.30,.24),(.29,.30)],g,K,40);h=star((0,0,.30),0,.72);h.r.parent=K;c=crown(h.h,(0,0,.63));P=[pawn(x,y,wh) for x,y in((.5,-1.5),(1.5,-.5),(-1.5,-1.5),(-.5,-1.5+0),(2.5,.5))];[pawn(x,2.5,bl) for x in(-2.5,-1.5,-.5,.5,1.5)];[pawn(x,1.5,bl) for x in(-1.5,.5)]
    P=[P[3],P[0],P[1]];stars(120,40);[beam((x,5,7),(x*.5,0,0),1.3,c,.35,.06) for x,c in((-4.5,(1,.08,.10)),(0,(1,.5,.15)),(4.5,(.2,.35,1)))];f=confetti(60,box_=((-3,3),(-3,3),(0,4)),s=.025)
    def u(k,t,T):
        q=clamp(t/BT,0,3.99);st=[(-.5,1.5),(-.5,.5),(-.5,-1.35),(-.5,-1.35),(-.5,-1.35)];i=int(q);x=ease((q-i)/.45);a,b=st[i],st[i+1];z=.55*sin(pi*x)*(a!=b);K.location=(a[0]+(b[0]-a[0])*x,a[1]+(b[1]-a[1])*x,z)
        land=q-1.42;f1=clamp(land/.55);P[0].rotation_euler=(1.5*f1*f1,.4*f1,0);P[0].location.y=-1.5-1.0*ease(land/.8) if land>0 else -1.5
        for j,o in enumerate(P[1:]): f2=clamp((land-.12-.1*j)/.5);o.rotation_euler=(.3*f2,1.5*f2*f2,0);o.location.x=(.5,1.5)[j]+.45*f2
        cross(h) if q>1.8 else h.pose(la=(-.42,-.1,.3),ra=(.42,-.1,.3),lh='fist',rh='fist',brow=.2);h.alive(T,BT,.6);rap(h,T,q>2);f(T);C(((1.6,-4.0,.75),(-.3,-.2,.95)),((-1.2,-3.7,1.30),(-.4,-1.0,1.12)),k,40,42,T,5)
    return u
def stairs():
    city(17,False);g=gold();n=16;S_=[box((0,.42*i,.24*i-.12),(1.9 if i%1==0 else 1,.44,.24),mat('stp',(.03,.016,.026),.2)) for i in range(n)];[box((0,.42*i-.215,.24*i-.012),(1.9,.02,.03),mat('stl',TH['accent'],.4,emit=3.5),bev=0) for i in range(n)]
    for d in(-1,1): tube([(1.05*d,-.2,.75),(1.05*d,.42*n-.2,.24*n+.75)],.035,g);[cyl((1.05*d,.42*i,.24*i+.38),.022,.76,g,v=14) for i in range(0,n,2)]
    h=star((0,0,0),pi*0);L=light((0,8,7),(0,2,1),700,2,(1,.7,.35));f=confetti(60,box_=((-1.8,1.8),(-1,5),(0,4)))
    def u(k,t,T):
        q=t/BT*2;i=int(q);x=q-i;y=.42*(8-i-ease(x*1.3));z=.24*(8-i-ease(x*1.3));y=.42*(i+ease(x*1.2));z=.24*(i+ease(x*1.2));h.r.location=(0,y,z);h.r.rotation_euler.z=pi-.0+(.0)
        h.pose(la=(-.38,-.28*sin(q*pi/1),.12+.1*sin(q*pi)),ra=(.38,.28*sin(q*pi),.12-.1*sin(q*pi)),lh='fist',rh='fist',brow=.1,head=(0,0,pi*.32*seg(t,1.0,1.7)),turn=.45*seg(t,1.0,1.7));h.alive(T,BT,.5);rap(h,T)
        for j in(0,1): a=sin(q*pi+j*pi);h.leg[j].rotation_euler.x=-.75*max(0,a)+.12*max(0,-a);h.knee[j].rotation_euler.x=.95*max(0,a)
        f(T);C(((1.5,-3.3,1.0),(0,.5,1.2)),((-1.35,.2+.42*7-3.4,.24*7+1.7),(0,.42*7+.2,.24*7+1.45)),k,42,44,T,None)
    return u
def top():
    peak();h=star();r,up=flag(A['flag'],(.52,-.10,0));f=confetti(50,(.95,.92,.95),6,((-3,3),(-2.5,2),(0,4)),.012)
    def u(k,t,T): up(T);x=back(t/.4);r.location.z=.55*(1-x);h.pose(la=(-.42,-.12,.50+.06*pulse(T)),ra=(.42,-.12,.38),lh='fist',rh='grip',brow=.12,rest='flat');h.alive(T,BT);rap(h,T);f(T,.25);C(((.5,-1.9,1.55),(.05,0,1.45)),((-1.1,-5.6,1.25),(.1,0,.95)),k,44,40,T,4)
    return u
def wall():
    world(tuple(x*.6 for x in TH['sky']),1.2,tuple(x*.7 for x in TH['sky2']));rig(230,300,60);box((0,0,-.05),(12,10,.1),mat('asph',(.018,.016,.024),.13,noise=14),bev=0);L=light((0,4.5,1.6),(0,-2,1.2),0,2.6,(1,.55,.20));bk=[mat('bk%d'%i,c,.85,noise=8) for i,c in enumerate(((.24,.055,.040),(.19,.042,.035),(.28,.075,.050)))];r=random.Random(2);BR=[]
    for j in range(15):
        for i in range(17):
            x=-3.35+.42*i+(.21 if j%2 else 0);z=.10+.205*j;o=box((x,.4,z),(.40,.20,.19),r.choice(bk),bev=.012);d=math.hypot(x,z-1.15);BR.append((o,Vector((x,.4,z)),d,Vector((x*1.7+r.uniform(-.5,.5),-r.uniform(1.2,3.3),(z-.8)*1.8+r.uniform(.5,2.))),Vector((r.uniform(-7,7),r.uniform(-7,7),r.uniform(-7,7)))))
    G=word(A['wall'],(0,.29,1.35),1.05,mat('paint',(.85,.80,.74),.7),ext=.004);h=star((0,2.6,0));gl=box((0,6,2),(14,.1,8),mat('glow',TH['accent'],.5,emit=1.4),bev=0);t0=2*BT
    def u(k,t,T):
        tt=t-t0;L.data.energy=1500*(tt>0);gl.hide_render=tt<0;show(h.r,tt>0);G.hide_render=tt>0
        sh=.03*pulse(T)*(tt<0)
        for o,p,d,v,w in BR:
            q=max(0,tt-d*.05)
            if d>1.75: q=0
            pos=p+v*q+Vector((0,0,-4.4*q*q));pos.z=max(.1,pos.z);o.location=pos+Vector((0,-sh*(1.8-min(1.8,d)),0));o.rotation_euler=w*min(q,.9)
        a=ease(tt/2.2);h.r.location=(0,2.6-2.3*a,0);h.pose(la=(-.40,-.05,.05+.2*a),ra=(.40,-.05,.05+.2*a),lh='fist',rh='fist',brow=.25,rest='flat');h.walk(max(0,tt),1/BT,.55*(1-a*.6));h.alive(T,None,.5);rap(h,T,tt>1.4)
        C(((0,-3.6,1.2),(0,0,1.3)),((.35,-3.2,1.25),(0,.2,1.2)),k,40,44,T,None,amt=.012+.12*math.exp(-max(0,tt)*4)*(tt>0)+.03*pulse(T)*(tt<0))
    return u
def record():
    studio();h=star((-.45,.15,0),.10);F=emp((.52,-.15,1.42));box((0,.03,0),(1.25,.08,1.35),mat('frm',(.02,.012,.012),.25),F,bev=.03);box((0,-.012,0),(1.10,.02,1.20),mat('pas',(.09,.005,.010),.8),F,bev=0);D=emp((0,-.05,.09),F);cyl((0,0,0),.47,.03,gold(),D,(pi/2,0,0),v=72);[tor((0,-.017,0),q,.0045,mat('goldd',(.75,.40,.08),.25,1),D,(pi/2,0,0)) for q in(.20,.25,.30,.35,.40,.44)];cyl((0,-.012,0),.145,.03,mat('lbl',(.45,.01,.02),.5),D,(pi/2,0,0));word(A['pend'],(0,-.032,.03),.085,gold(),D,ext=.003);word(A['flag'],(0,-.032,-.06),.06,mat('whp',(.9,.9,.9),.4),D,ext=.003);box((0,-.03,-.49),(.62,.02,.14),gold(),F,bev=.01);word(A['title'],(0,-.045,-.49),min(.095,1.15/len(A['title'])),mat('mblk',(.02,.02,.025),.4),F,ext=.002)
    f=confetti(70,box_=((-1.8,1.8),(-1.2,1),(0,3)));l=light((-.6,-2.2,2.4),(.5,0,1.4),160,.5,(1,.85,.6))
    def u(k,t,T): x=back(t/.5);F.location=(.52+1.8*(1-x),-.15,1.42);F.rotation_euler=(-.06,0,-.22+.10*sin(T*2)+(1-x));D.rotation_euler=(0,t*2.2,0);l.location.x=-1.6+2.6*k;h.pose(la=(-.38,-.24,.36+.10*pulse(T)),ra=(.48,-.25,.30),lh='thumb',rh='open',lt=0,brow=.05,browz=.02,look=(.5 if t<1. else 0,0),head=(0,0,.25 if t<1. else 0));h.alive(T,BT);rap(h,T,t>1.);f(T,1.);C(((.1,-3.3,1.40),(.08,0,1.40)),((.05,-2.55,1.42),(.10,0,1.42)),k,44,46,T,4)
    return u
def globe():
    city(19);h=star((0,.1,0));G=emp((0,-.62,.80));G.scale=(.88,)*3;sph((0,0,0),.40,mat('sea',(.008,.045,.33),.18,emit=.25),G,seg=64)
    import json;g=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../geo.json')));mm=mat('land',(.05,.36,.16),.55,emit=.12);V=[];FF=[]
    def poly(o):
        if isinstance(o,dict): [poly(v) for v in o.values()]
        elif isinstance(o,list):
            if len(o)>2 and isinstance(o[0],list) and len(o[0])==2 and isinstance(o[0][0],(int,float)): POL.append(o)
            else: [poly(v) for v in o]
    POL=[];poly(g)
    from mathutils.geometry import tessellate_polygon as tp
    def on(lo,la,r): a,b=rad(lo),rad(la);return (r*cos(b)*sin(a),-r*cos(b)*cos(a),r*sin(b))
    for P_ in POL:
        P_=[p for i,p in enumerate(P_) if p!=P_[i-1]]
        if len(P_)<4 or max(p[0] for p in P_)-min(p[0] for p in P_)>300: continue
        tr=[tuple(P_[i] for i in t_) for t_ in tp([[Vector((x,y,0)) for x,y in P_]])]
        while tr:                                            # split big triangles so that they follow the sphere
            a,b,c=tr.pop();e=max(((abs(p[0]-q[0])+abs(p[1]-q[1]),i) for i,(p,q) in enumerate(((a,b),(b,c),(c,a)))))
            if e[0]>14: a,b,c=((a,b,c),(b,c,a),(c,a,b))[e[1]];m_=((a[0]+b[0])/2,(a[1]+b[1])/2);tr+=[(a,m_,c),(m_,b,c)]
            else: n=len(V);V+=[on(*p,.4045) for p in(a,b,c)];FF.append((n,n+1,n+2))
    mesh(V,FF,mm,G,False);fp=on(*A['pin'],.40);pin=emp(fp,G);pin.rotation_mode='QUATERNION';pin.rotation_quaternion=Vector(fp).to_track_quat('Z','Y');cyl((0,0,.07),.006,.14,gold(),pin,v=10);sph((0,0,.16),.032,mat('pinr',(1,.02,.03),.3,emit=3),pin,seg=20);R=[tor((0,0,.01),.05,.004,mat('pr%d'%i,(1,.25,.1),.4,emit=6),pin) for i in range(2)];O=[tor((0,0,0),.44+.05*i,.005,mat('orb',(1,.55,.12),.4,emit=5),emp((0,-.62,.86),None,(.35+.5*i,.3-.7*i,0))) for i in range(2)];light((-.9,-2.2,1.9),(0,-.7,1.),70,.6,(.7,.85,1))
    def u(k,t,T):
        a=1-ease(t/1.9);G.rotation_euler=(rad(A['pin'][1]*.56)*(1-a*.6),0,-rad(A['pin'][0])+a*7.5);G.location.z=.86+.02*sin(T*3)
        for i,o in enumerate(R): x=((T/BT)+i*.5)%1;o.scale=(.4+2.4*x,)*3;emis(o.data.materials[0],7*(1-x)**2)
        h.pose(la=(-.40,-.50,.22),ra=(.40,-.50,.22),lh='open',rh='open',lt=-1.3,rt=1.3,brow=.05,browz=.015,look=(0,-.5 if t<1.6 else 0),head=(.14 if t<1.6 else 0,0,0));h.alive(T,BT,.8);rap(h,T,t>1.6);C(((-.5,-3.1,1.35),(0,-.3,1.24)),((.15,-2.6,1.38),(0,-.3,1.22)),k,44,46,T,3.6)
    return u
def stage(b=0):
    world((.012,.006,.022),1.);box((0,1.6,.35),(9,4.4,.7),mat('stg',(.02,.014,.022),.14),bev=.02);cs=(TH['neon'],TH['neon2'],TH['accent'])*2;BM=[beam((-3+1.2*i,2.6,4.6),(-3+1.2*i,0,.7),.65,c,.45,.04) for i,c in enumerate(cs)];LS=[light((-3+1.2*i,2.4,4.5),(-1+.4*i,.3,1),260,.4,c) for i,c in enumerate(cs)]
    box((0,3.6,2.7),(7.6,.1,4.0),mat('led0',(.03,.006,.012),.4),bev=0);B_=word(A['stage'],(0,3.48,3.98),min(2.1,8.4/len(A['stage'])),mat('ledw',TH['neon'],.4,emit=3),ext=.02);[cyl((0,2.6,z+.3),.05,8,mat('chrom',(.7,.7,.75),.12,1),None,(0,pi/2,0),14) for z in(4.6,4.9)]
    h=star((0,.2,.7));mc=emp((0,0,0),h.hand[1]);cyl((0,-.02,-.05),.022,.22,mat('mblk',(.02,.02,.025),.4),mc,(pi/2,0,0));sph((0,.13,-.05),.050,mat('chrom'),mc,seg=20);S2=[mat('sil',(.018,.010,.020),.6)];r=random.Random(9);CR=[]
    for i in range(46):
        y=-.9-.52*(i//11);x=-2.9+.58*(i%11)+r.uniform(-.12,.12)+.25*((i//11)%2)
        e=emp((x,y,r.uniform(-.12,.10)));sph((0,0,.62),(.17,.17,.19),S2[0],e,seg=16);sph((0,0,.22),(.27,.17,.30),S2[0],e,seg=16);sd=r.choice((-1,1));AM=emp((.20*sd,0,.35),e);cap((0,0,0),(.03*sd,0,.52),.050,S2[0],AM);sph((.03*sd,0,.60),(.06,.045,.08),S2[0],AM,seg=10)
        if i%5==0: box((.03*sd,.03,.70),(.10,.012,.17),mat('phs',(.55,.75,1),.4,emit=2.5),AM,bev=0)
        CR.append((e,AM,r.uniform(0,.25),e.location.z))
    f=confetti(110,box_=((-3,3),(-2.5,2),(0,4.5)),s=.03);light((0,-2.6,2.9),(0,.2,1.7),420,.8,(1,.80,.6))
    def u(k,t,T):
        a=pulse(T,5)
        for i,o in enumerate(BM): aim(o,(-3+1.2*i+1.6*sin(T*2+i*1.1),-.6,.0));bset(o,.45+.9*a);LS[i].data.energy=160+330*a
        emis(B_.data.materials[0],2+4*a);B_.scale=(1+.04*a,)*3
        for e,AM,d,z in CR: q=pulse(T-d*.4,4);e.location.z=z+.13*sin(pi*(((T-d*.3)/BT)%1));AM.rotation_euler=(.15-.5*q,.25*sin(T*2+d*20),0)
        up=pulse(T,4);h.pose(la=(-.32,-.20,.72+.20*up),ra=(.13,-.40,.60),lh='open',rh='grip',rp=(1,-.2,-.8),brow=.22,lean=.05,head=(.04,0,0),lt=0);h.alive(T,BT,1.6);h.r.location.z=.7+.07*abs(sin(pi*T/BT));rap(h,T);f(T,1.1)
        if not b: C(((-1.5,-5.0,1.05),(0,0,1.95)),((1.1,-4.3,1.5),(0,.2,2.05)),k,34,37,T,None,amt=.02)
        else: C(((.95,-1.65,1.55),(0,.2,2.0)),((-.8,-1.75,1.75),(0,.2,2.02)),k,38,40,T,3.5,roll=-.06+.12*k,amt=.02)
    return u
def stage2(): return stage(1)
def watch():
    world(tuple(x*.6 for x in TH['sky']),1.2,tuple(x*.7 for x in TH['sky2']));rig(150,420,60,at=(0,0,1.));a=emp((0,0,1.),None,(0,.32,0));L_=A['look'];J=mat('jkw',L_.get('jacket',(.012,.012,.016)) if L_.get('body')!='tank' else L_['skin'],.36);sk=mat('skw',L_.get('skin',(.58,.33,.20)),.48)
    for i in range(5): sph((-.95-.42*i,.35,0),(.34,.52,.60),J,a,seg=40)
    cap((-.7,.35,0),(1.1,.35,0),.42,sk,a);sph((1.6,.33,0),(.52,.40,.46),sk,a,seg=40);[cap((1.75,.26,.30-.20*i),(2.6,.0,.27-.18*i),.135,sk,a) for i in range(4)];g=gold();[(tor((x,.35,0),.455,.052,g if i%2 else mat('goldd',(.75,.40,.08),.25,1),a,(0,pi/2,0))) for i,x in enumerate((-.18,-.09,0,.09,.18))];F=emp((0,-.12,0),a);cyl((0,.03,0),.56,.16,g,F,(pi/2,0,0),v=64,bev=.03);cyl((0,-.055,0),.485,.03,mat('dial',(.012,.012,.02),.2),F,(pi/2,0,0),v=64);r=random.Random(1);[dia((.525*cos(q*pi/18),-.075,.525*sin(q*pi/18)),.032,F,(pi/2,0,r.random()*6)) for q in range(36)]
    for i in range(12): b=pi*i/6;box((.41*sin(b),-.078,.41*cos(b)),(.022,.012,.085 if i%3==0 else .045),g,F,bev=.004,rot=(0,b,0))
    word(A['pend'],(0,-.08,.17),.13,mat('goldt',(1,.70,.25),.4,emit=1.3),F,ext=.003);Z=[]
    for L_,w,m in((.24,.030,mat('whp',(.9,.9,.9),.4)),(.36,.022,mat('whp')),(.42,.009,mat('zr',(1,.04,.04),.4,emit=2))): e=emp((0,-.09-.012*len(Z),0),F);box((0,0,L_/2-.03),(w,.008,L_),m,e,bev=.003);Z.append(e)
    sph((0,-.12,0),.022,g,F,seg=16);l=light((-1,-2,2),(0,-.1,1),120,.3,(1,.9,.8))
    def u(k,t,T):
        q=T/BT;s=int(q)+back((q-int(q))/.3);Z[2].rotation_euler=(0,s*pi/6,0);Z[1].rotation_euler=(0,2.0+t*2.4,0);Z[0].rotation_euler=(0,.55+t*.2,0);l.location.x=-1.5+3*k;a.rotation_euler=(.12*sin(T*1.5),.30-.10*k,.0);C(((.45,-2.7,1.05),(-.05,0,1.08)),((-.25,-2.1,1.1),(0,0,1.07)),k,42,45,T,4)
    return u
def bigmic():
    city(21);h=star((-.10,.2,0));M=emp((0,0,0));g=gold();q=emp((0,-.55,.90),M);cyl((-.35,0,0),.125,1.25,mat('mblk2',(.02,.016,.02),.3),q,(0,pi/2,0),bev=.02,r2=.165);[tor((x,0,0),R,.022,g,q,(0,pi/2,0)) for x,R in((-.97,.126),(.27,.165))];word(A['mic'],(-.34,-.158,0),min(.25,2.3/len(A['mic'])),mat('goldt',(1,.70,.25),.4,emit=1.3),q,ext=.010);S_=emp((.62,0,0),q);sph((0,0,0),(.285,.285,.285),mat('grl',(.30,.15,.03),.5,.7),S_);tor((0,0,0),.30,.026,g,S_,(0,pi/2,0))
    for i in range(12): tor((0,0,0),.292,.0085,g,S_,(pi*i/12,0,0) if 0 else (pi/2,0,0) if 0 else (pi*i/12+pi/2,0,0))
    for x in(-.22,-.15,-.075,.075,.15,.22): tor((x,0,0),math.sqrt(.292**2-x*x),.0085,g,S_,(0,pi/2,0))
    f=confetti(60)
    def u(k,t,T): x=back(t/.45);q.location=(.0,-.62,.98+.05*pulse(T));q.rotation_euler=(.0,-.10+1.4*(1-x),.18*sin(T*1.6));h.pose(la=(-.36,-.60,.40+.05*pulse(T)),ra=(.34,-.60,.46+.05*pulse(T)),lh='grip',rh='grip',brow=.16,lp=(-1,.2,-.4),rp=(1,.2,-.4));h.alive(T,BT);rap(h,T);f(T);C(((.8,-2.9,1.15),(.08,0,1.36)),((-.45,-2.45,1.35),(.08,0,1.34)),k,42,42,T,4)
    return u
def walk():
    s=city(23,True);box((0,1.0,.012),(1.3,9.5,.01),mat('velv2',TH['velvet'],.75),bev=0);h=star((0,3,0));glasses(h);M=[mate(0,(-.9,3.8,0)),mate(1,(.9,3.8,0)),mate(2,(-1.75,4.4,0)),mate(3,(1.75,4.4,0))];L=[light((x,-1.5,3.2),(x*.3,1,1),0,.4,(1,.95,.9)) for x in(-2.2,2.2,-1,1)]
    def u(k,t,T):
        y=-2.6*k
        for i,(m,x,y0,sc) in enumerate(((h,0,2.6,1),(M[0],-.9,3.3,0),(M[1],.9,3.3,0),(M[2],-1.75,3.9,0),(M[3],1.75,3.9,0))):
            m.r.location=(x,y0+y,0);a=sin(pi*T/BT);m.pose(la=(-.36,.26*a,.02+.05*abs(a)),ra=(.36,-.26*a,.02+.05*abs(a)),lh='fist',rh='fist',brow=.15,rest='flat',lid=.1,turn=.07*a);m.walk(T,.5/BT,.42);m.alive(T,BT,.7);rap(m,T) if i==0 else m.lips(0)
        for i,l in enumerate(L): l.data.energy=900 if random.Random(int(T*12)*5+i).random()<.13 else 0
        C(((-.6,-1.9,.55),(0,2.2,1.25)),((.35,-3.2,1.15),(0,0,1.18)),k,40,44,T,3.2,focus=(0,2.6+y,1.4))
    return u
def finale(): return throne_(1)

# ------------------------------------------------------------------ special shots
def rain(n=130,box_=((-3,3),(-1.6,3.5),(0,5))):
    r=random.Random(3);m=mat('rain',(.55,.65,.9),.2,emit=.9);V=[];F=[];o=[]
    for g in range(3):
        V=[];F=[]
        for i in range(n//3): x,y,z=(r.uniform(*q) for q in box_);k=len(V);V+=[(x-.004,y,z),(x+.004,y,z),(x+.012,y,z+.26),(x+.004,y,z+.26)];F.append((k,k+1,k+2,k+3))
        a=[mesh(V,F,m) for _ in(0,1)];o.append(a)
    def u(t):
        for g,a in enumerate(o): z=(-(t*7.5+g*1.7))%5;a[0].location.z=z;a[1].location.z=z-5
    return u
def sport(p=None):
    """low red sports car, front to -y"""
    r=emp((0,0,0),p);b=mat('slack',A.get('carc',(.62,.004,.006)),.08,.25);gl=mat('cgl',(.01,.012,.02),.04);ch=mat('chrom',(.7,.7,.75),.12,1);L=mat('hled',(.85,.93,1),.3,emit=22);ty=mat('tyre',(.012,.012,.013),.8);dk=mat('mblk',(.02,.02,.025),.4)
    prof=[(-2.25,.16),(-2.32,.36),(-2.05,.52),(-1.05,.76),(-.05,1.13),(.55,1.12),(1.45,.88),(2.15,.86),(2.22,.40),(2.05,.18)];n=len(prof);V=[];F=[]
    def wd(z,y): return (.98 if z<.80 else .98-1.0*(z-.80))*(1-.16*max(0,-y-1.6))
    for sx in(-1,-.5,.5,1): V+=[(sx*wd(z,y),y+(.22 if abs(sx)==1 and y<-1.9 else 0),z) for y,z in prof]
    for a in range(3): F+=[(a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i) for i in range(n)]
    F+=[tuple(range(n))[::-1],tuple(3*n+i for i in range(n))];o=mesh(V,F,b,r,False);x=o.modifiers.new('b','BEVEL');x.width=.09;x.segments=4
    mesh([(-.66,-.98,.80),(.66,-.98,.80),(.56,-.14,1.125),(-.56,-.14,1.125)],[(0,1,2,3)],gl,r);[mesh([(.95*d,-.55,.86),(.93*d,.85,.90),(.70*d,.52,1.10),(.70*d,-.02,1.11)],[(0,1,2,3)],gl,r) for d in(-1,1)]
    for d in(-1,1):
        mesh([(.42*d,-2.06,.545),(.86*d,-1.80,.60),(.88*d,-1.52,.68),(.62*d,-1.84,.615)],[(0,1,2,3)],L,r);box((.62*d,-2.24,.27),(.46,.08,.15),dk,r);sph((1.04*d,-.62,.92),(.12,.08,.06),b,r)
        for y in(-1.38,1.42): cyl((.88*d,y,.36),.365,.28,ty,r,(0,pi/2,0),bev=.03);cyl((1.005*d,y,.36),.27,.05,ch,r,(0,pi/2,0),v=10);[cap((1.03*d,y,.36),(1.03*d,y+.24*cos(q),.36+.24*sin(q)),.022,dk,r) for q in[2*pi*i/5 for i in range(5)]];sph((1.04*d,y,.36),.05,mat('capy',(1,.75,.05),.3),r,seg=14);tor((.93*d,y,.38),.42,.065,b,r,(0,pi/2,0))
        cap((.80*d,1.95,.86),(.80*d,2.02,1.18),.025,dk,r);sph((.72*d,2.2,.68),(.12,.05,.12),mat('tail',(1,.02,.02),.3,emit=5),r)
    box((0,2.05,1.20),(1.9,.34,.04),b,r);box((0,-2.36,.30),(.52,.03,.12),mat('whp',(.9,.9,.9),.4),r,bev=.008);word(A['plate'],(0,-2.38,.30),.095,dk,r,ext=.002);return r
def garage():
    world(tuple(x*.4 for x in TH['sky']),1.);box((0,0,-.05),(16,14,.1),mat('gfl',(.03,.03,.035),.10),bev=0);box((0,5,2.5),(16,.1,6),mat('gw',tuple(x*.8 for x in TH['wall']),.6),bev=0);m=mat('hexl',(1,.96,.92),.4,emit=9)
    for i in range(-2,3):
        for j in range(2): tube([(1.7*i+.85*(j%2)+.88*cos(a),4.9,1.5+1.52*j+.88*sin(a)) for a in[pi/6+pi*q/3 for q in range(7)]],.026,m).data.splines[0].order_u=2
    c=sport();h=star((-1.55,-1.2,0),.15);g=glasses(h);rig(260,420,60);light((0,-1,5),(0,0,0),900,3,(1,.95,.9));light((2.5,-4,1.5),(0,-1,.6),350,1.2,TH['key'])
    def u(k,t,T): c.rotation_euler=(0,0,.35+.16*sin(t*.8));c.location.x=.75;c.rotation_euler.x=-.008*pulse(T);cross(h);h.alive(T,BT);rap(h,T);C(((2.3,-6.0,.55),(-.1,0,.85)),((-1.4,-5.0,1.45),(-.15,0,.92)),k,38,42,T,None)
    return u
def sign():
    """big neon sign on a wet wall"""
    world(tuple(x*.5 for x in TH['sky']),1.);bricks((0,1.4,2),(12,.2,6),c=tuple(.10+x*.35 for x in TH['neon']));box((0,-1,-.05),(12,8,.1),mat('asph',(.018,.016,.024),.10,noise=14),bev=0);L=A.get('sign',(A['stage'],));N_=[];cs=(TH['neon'],TH['neon2'])
    for i,x in enumerate(L):
        m=mat('nsg%d'%i,cs[i%2],.4,emit=8);z=2.55-.98*i;sz=min(1.5,5.6/len(x));N_.append(m);word(x,(.35,1.18,z),sz,m,ext=.012);o=word(x,(.35,1.26,z),sz,mat('nback',(.015,.01,.02),.5),ext=.03);o.data.offset=.03;light((.35,.5,z),(.35,-1.5,.6),260,1.6,cs[i%2])
    tube([(-2.6,1.2,3.35),(3.3,1.2,3.35)],.022,mat('nsg0'));tube([(-2.6,1.2,2.80-.98*len(L)),(3.3,1.2,2.80-.98*len(L))],.022,mat('nsg0'))
    h=star((-1.05,-.2,0),.12);ra=rain();rig(190,260,50)
    def u(k,t,T):
        ra(T)
        for i,m in enumerate(N_): emis(m,9*(.15+.85*(t>i*BT*.5 and not(.10<t-i*BT*.5<.15 or .22<t-i*BT*.5<.25))))
        h.pose(la=(-.36,-.12,.03),ra=(.36,-.36,.42+.08*pulse(T)),lh='fist',rh='open',brow=.12,rest='flat',look=(.15,0));h.alive(T,BT);rap(h,T);C(((1.1,-4.1,1.0),(-.1,0,1.62)),((-.75,-3.4,1.25),(-.2,0,1.62)),k,40,42,T,None)
    return u
def money():
    city(27);h=star();c=A.get('note',(.33,.10,.50));m=mat('note',c,.6);w=mat('notew',tuple(min(1,.45+x*.7) for x in c),.6);tx=A.get('notet','500');D_=emp((0,0,0),h.hand[1])
    def note(p,s=1.):
        e=emp((0,0,0),p);e.scale=(s,)*3;box((0,0,0),(.42,.006,.21),m,e,bev=0);box((0,-.004,0),(.38,.003,.17),w,e,bev=0);word(tx,(-.09,-.007,0),.11,m,e,ext=.001);cyl((.11,-.007,0),.05,.002,m,e,(pi/2,0,0),24);return e
    for i in range(9): q=emp((0,-.05-.006*i,-.06),D_,(pi-.25,(i-4)*.17,pi/2*0));e=note(q,.85);e.location=(0,0,.22);e.rotation_euler=(0,pi/2,0)
    r=random.Random(5);N_=[(note(None,.75),[r.uniform(-2.2,2.2),r.uniform(-1.4,1.8),r.uniform(0,4)],r.uniform(1,3)) for _ in range(34)]
    def u(k,t,T):
        for e,p,w_ in N_: z=(p[2]-1.1*t)%4;e.location=(p[0]+.18*sin(z*2+p[1]*4),p[1],z);e.rotation_euler=(sin(z*w_+p[0])*1.1,z*w_,sin(z*2)*.7)
        h.pose(la=(-.38,-.28,.30+.10*pulse(T)),ra=(.30,-.36,.42+.03*pulse(T)),lh='open',rh='fist',brow=.12);h.alive(T,BT);rap(h,T);C(((.7,-3.1,1.3),(.05,0,1.28)),((-.5,-2.4,1.42),(.06,0,1.30)),k,42,44,T,3.6)
    return u
def bear():
    city(29);h=star((-.55,-.1,0),.08);b=emp((.72,.35,0),None,(0,0,-.14));F_=mat('fell',(.20,.095,.04),.9,noise=22);S_=mat('snz',(.50,.32,.17),.8);D_=mat('mblk',(.02,.02,.025),.4);T_=mat('bshirt',TH['neon'],.7)
    sph((0,0,.88),(.52,.44,.58),F_,b,seg=40);sph((0,-.03,.92),(.535,.45,.40),T_,b,seg=40);HD=emp((0,-.05,1.50),b);sph((0,0,.22),(.42,.38,.38),F_,HD,seg=40);sph((0,-.33,.12),(.19,.16,.14),S_,HD);sph((0,-.48,.18),(.07,.045,.05),D_,HD);[(sph((.31*d,.02,.53),(.13,.08,.13),F_,HD),sph((.31*d,-.05,.53),(.075,.04,.075),S_,HD)) for d in(-1,1)]
    for d in(-1,1): box((.145*d,-.375,.30),(.24,.03,.15),mat('shd',(.004,.004,.006),.06),HD,bev=.05)
    cap((-.05,-.385,.33),(.05,-.385,.33),.013,gold(),HD);AR=[]
    for d in(-1,1): q=emp((.47*d,-.02,1.18),b);AR.append(q);cap((0,0,0),(.05*d,-.03,-.42),.145,F_,q);sph((.05*d,-.05,-.52),(.15,.15,.14),F_,q);cap((.22*d,0,.42),(.24*d,-.02,.18),.18,F_,b);sph((.24*d,-.10,.09),(.18,.26,.10),F_,b)
    word(A['pend'],(0,-.485,.92),.24,mat('whp',(.9,.9,.9),.4),b,ext=.006);f=confetti(50)
    def u(k,t,T):
        a=sin(pi*T/BT);h.pose(la=(-.38,-.26,.30+.22*max(0,a)),ra=(.38,-.26,.30+.22*max(0,-a)),lh='fist',rh='fist',brow=.05,side=.10*a);h.alive(T,BT);rap(h,T);b.rotation_euler=(0,.09*a,-.14);b.location.z=.07*abs(a);HD.rotation_euler=(.10*pulse(T),-.12*a,.1*a)
        for i,q in enumerate(AR): d=(-1,1)[i];q.rotation_euler=(-1.5-.5*a*d,-.25*d,0)
        f(T);C(((1.0,-4.2,1.0),(.08,0,1.15)),((-.7,-3.5,1.3),(.08,0,1.20)),k,42,44,T,None)
    return u
def cloud(loc,s=1.,seed=1,n=11,p=None):
    r=random.Random(seed);e=emp(loc,p);e.scale=(s,)*3;m=mat('cld',(.86,.78,.84),.95)
    for i in range(n): x=(i/(n-1)-.5)*2;sph((x*1.25,r.uniform(-.25,.25),(1-x*x)*.24+r.uniform(-.05,.06)),r.uniform(.30,.46)*(1.12-.45*abs(x)),m,e,seg=28)
    return e
def clouds():
    world(TH['peak'][0],1.15,sat(TH['peak'][1]));sph((2.6,30,7.5),3.6,mat('sun',TH['accent'],.9,emit=2.2),seg=48);K=cloud((0,0,.25),1.15,3);h=star((-.62,-.18,.60));r=random.Random(2);CL=[cloud((r.uniform(-9,9),r.uniform(3,14),r.uniform(-2.2,5)),r.uniform(.7,1.9),i+5,8) for i in range(15)];stars(90,45);B_=word(A['big'],(.62,.05,1.42),min(1.35,2.6/len(A['big'])),mat('bigm',sat(TH['neon']),.25,emit=.55),ext=.14)
    light((5,6,5),(0,0,1),1500,3,TH['accent']);rig(260,360,80);light((0,-3,-1),(0,0,1),150,3,TH['neon2'])
    def u(k,t,T):
        a=.05*sin(T*1.7);K.location.z=.25+a;h.sit(1.35);h.r.location.z=.44+a;B_.location.z=1.42+a+.05*pulse(T);B_.rotation_euler.z=.14*sin(T*1.3);h.pose(la=(-.44,-.20,.25),ra=(.38,-.28,.46+.10*pulse(T)),lh='relax',rh='open',browz=.01);h.alive(T,BT);rap(h,T)
        for i in(0,1): h.leg[i].rotation_euler.x=-1.25+.12*sin(T*3+i*2);h.knee[i].rotation_euler.x=1.1+.3*sin(T*3+i*2)
        for i,c in enumerate(CL): c.location.x+=.004*(1+i%3)
        C(((-1.3,-4.6,1.0),(0,0,1.25)),((.8,-3.8,1.6),(0,0,1.28)),k,40,42,T,None)
    return u
def dunes():
    r=random.Random(4);m=mat('sand',(.62,.30,.10),.95,noise=30);n=60;V=[];F=[]
    for j in range(n+1):
        for i in range(n+1): x=-14+28*i/n;y=-3+30*j/n;V.append((x,y,-1.4+.55*sin(x*.55+y*.25)+.45*sin(y*.6-x*.2)+.10*max(0,y-6)))
    for j in range(n):
        for i in range(n): a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    mesh(V,F,m,None,True)
def desert():
    world(TH['peak'][0],1.15,sat(TH['peak'][1]));dunes();stars(200,45);moon((-6.5,32,12),1.9,(1,.86,.62),2.);W_=mat('pal',(.62,.42,.24),.7);G=gold();L=mat('pwin',(1,.55,.15),.5,emit=5)
    for x,w,h_ in((3.0,1.5,2.6),(5.2,2.0,3.4),(7.4,1.5,2.6)):
        box((x,13,h_/2-.4),(w,1.4,h_),W_,bev=.03);lathe([(w*.40,0),(w*.55,.35),(w*.50,.8),(w*.22,1.25),(.03,1.7)],G,loc=(x,13,h_-.4));cyl((x,13,h_+1.45),.03,.5,G,v=8)
        for i in range(3): box((x+(i-1)*w*.28,12.28,h_*.55-.4),(w*.14,.05,h_*.32),L,bev=.02)
    for x in(1.9,8.6): cyl((x,12.6,2.0),.20,5.4,W_,r2=.15);sph((x,12.6,4.9),(.30,.30,.36),G);sph((x,12.6,4.3),(.32,.32,.10),L)
    cp=emp((0,0,.55));n=20;c1=mat('carp',TH['neon'],.85);o=mesh([(-.95+1.9*i/n,-.62+1.24*j/8,0) for j in range(9) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(8) for i in range(n)],[c1,mat('carg',(1,.55,.10),.6)],cp,True);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.05
    for i,f in enumerate(o.data.polygons): a,b=i%n,i//n;f.material_index=int(a in(1,n-2) or b in(1,6) or(b in(3,4) and a%4 in(1,2)))
    h=star((0,.12,.62));glasses(h) if A.get('shades',1) else 0;sp=confetti(60,(1,.6,.2),4,((-2.5,2.5),(-1,3),(0,4)),.012);light((-5,4,6),(0,0,1),1200,2,(1,.8,.6));rig(240,360,70)
    def u(k,t,T):
        for v in o.data.vertices: v.co.z=.07*sin(v.co.x*4.5-T*6)
        o.data.update();z=.12*sin(T*1.8);cp.location=(0,0,.62+z);cp.rotation_euler=(.04*sin(T*2),.10*sin(T*1.4),0);h.sit(1.45)
        for i,d in((0,-1),(1,1)): h.leg[i].rotation_euler=(-1.42,0,.55*d*-1*-1);h.knee[i].rotation_euler.x=1.9
        h.r.location=(0,.12,.28+z);h.pose(la=(-.42,-.28,.30+.06*pulse(T)),ra=(.42,-.28,.30+.06*pulse(T)),lh='open',rh='open',brow=.06);h.alive(T,BT);rap(h,T);sp(T,.2);C(((-1.6,-4.4,1.0),(.2,0,1.2)),((1.3,-4.0,1.7),(.3,0,1.22)),k,40,42,T,None,roll=.05*sin(T))
    return u
def kid():
    city(31);h=star((-.42,0,0),.35);l=star((.55,-.15,0),-.35,.62);c=l.chain
    def u(k,t,T):
        x=ease((t-.5)/.5);c.location.z=.75*(1-x);c.scale=(1+.25*(1-x),)*3;h.pose(la=(-.38,-.10,.02),ra=(.34,-.40,.18),lh='fist',rh='open',brow=.04,look=(.3,-.5 if t<1.6 else 0),head=(.10 if t<1.6 else 0,0,.1));h.alive(T,BT);rap(h,T,t>1.5)
        l.pose(la=(-.34,-.26,.55 if t>1.1 else .1),ra=(.34,-.26,.55 if t>1.1 else .1),lh='fist',rh='fist',brow=.0,browz=.03,look=(-.2,.6 if t<1.1 else .1),head=(-.16 if t<1.1 else 0,0,0));l.alive(T,BT,1.3);l.wide(1.12);l.lips(.6*(1.0<t<1.7),1.1);C(((.8,-3.4,.9),(.02,0,1.05)),((-.5,-2.7,1.15),(.02,0,1.12)),k,42,44,T,3.6)
    return u
RB=[(1,.10,.12),(1,.42,.05),(1,.85,.08),(.10,.80,.35),(.08,.45,1),(.55,.12,1)]
def tunnel():
    """rainbow rings rushing past"""
    world((.02,.004,.05),1.,(.10,.02,.16));R_=[]
    for i in range(30): o=tor((0,0,0),2.1,.10,mat('rb%d'%(i%6),RB[i%6],.4,emit=2.6),None,(pi/2,0,0));o.scale=(1,1,.8);R_.append(o)
    h=star();sp=confetti(80,(1,.8,.9),2,((-1.8,1.8),(-2,8),(0,3)),.014);rig(200,260,120);light((0,9,1.3),(0,0,1.3),900,2,(1,.6,.9))
    def u(k,t,T):
        v=(T*4.5)%30
        for i,o in enumerate(R_): y=17-((i+v*1.)%30)*.72;o.location=(.55*sin(y*.45+T*1.2),y,1.35+.35*cos(y*.38+T));q=1+.10*pulse(T);o.scale=(q,q,.8);o.rotation_euler=(pi/2,.0,.3*sin(y*.5))
        a=.12*sin(T*1.6);h.r.location=(.1*sin(T),0,.12+a);h.r.rotation_euler=(-.25+.1*sin(T),.25*sin(T*.9),.0);h.pose(la=(-.52,-.10,.48+.06*sin(T*3)),ra=(.52,-.10,.48+.06*cos(T*3)),lh='open',rh='open',browz=.03,head=(-.1,0,0));[setattr(h.leg[i],'rotation_euler',(.25+.25*sin(T*2+i*2),0,0)) for i in(0,1)];h.alive(T,None,1.3);h.lips(.25+.2*sin(T*2),.7);sp(T,.5);C(((-.5,-3.9,1.2),(0,0,1.35)),((.4,-2.9,1.4),(0,0,1.38)),k,36,38,T,None,roll=.18*sin(T*.7))
    return u
def letgo():
    """falling through the clouds and enjoying it"""
    world(TH['peak'][0],1.15,sat(TH['peak'][1]));h=star();r=random.Random(7);CL=[(cloud((0,0,0),r.uniform(.5,1.3),i,8),r.uniform(-5,5),r.uniform(1.8,9),r.uniform(0,12)) for i in range(18)];stars(80,45);W_=[]
    for i in range(6 if A.pop('rainbow',1) else 0): W_.append(mesh([(0,0,0)]*82,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(40)],mat('rw%d'%i,RB[i],.5,emit=1.5),None,True))
    rig(260,380,110);light((0,-2,-1.5),(0,0,1),200,2,TH['accent'])
    def u(k,t,T):
        for c,x,y,z in CL: c.location=(x if abs(x)>1.2 or y>3 else x+2,y,-5+(z+T*5)%12)
        for i,o in enumerate(W_):
            for j in range(41):
                z=1.2+j*.16;x=(i-2.5)*.13+.22*sin(z*2.2+T*5)*min(1,j/9);y=.55+.12*cos(z*1.7+T*4)
                for q in(0,1): o.data.vertices[2*j+q].co=(x+.13*q,y,z)
            o.data.update()
        h.r.location=(.12*sin(T*1.3),.1,.35);h.r.rotation_euler=(.75+.12*sin(T*1.7),.15*sin(T*1.1),.12*sin(T));h.pose(la=(-.55,-.02,.50+.05*sin(T*7)),ra=(.55,-.02,.50+.05*cos(T*7)),lh='open',rh='open',browz=.03,head=(-.45,0,.1*sin(T*2)));[setattr(h.leg[i],'rotation_euler',(.5+.15*sin(T*5+i*3),(-.2,.2)[i],0)) for i in(0,1)];h.alive(T,None,1.);h.lips(.45+.3*sin(T*3),1.);C(((-1.0,-3.6,1.6),(0,0,1.15)),((.8,-3.0,.9),(0,0,1.25)),k,38,40,T,None,roll=.15*sin(T*.8))
    return u
def synth():
    studio();h=star((0,.25,0));K=emp((0,-.55,.86),None,(.16,0,0));box((0,0,0),(1.75,.55,.13),mat('synb',(.20,.10,.04),.4),K);box((0,.12,.07),(1.68,.24,.03),mat('mblk',(.02,.02,.025),.4),K,bev=.005);r=random.Random(3);KN=[(cyl((-.76+.10*i,.13,.10),.026,.05,gold(),K,v=16),i) for i in range(16)];W_=[]
    for i in range(21): m=bpy.data.materials.new('kk%d'%i);m=mat('key%d'%i,(.88,.86,.82),.3);W_.append((box((-.80+.08*i,-.14,.085),(.074,.24,.03),m,K,bev=.004),i))
    [box((-.76+.08*i,-.09,.11),(.045,.14,.03),mat('mblk'),K,bev=.004) for i in range(20) if i%7 in(0,1,3,4,5)];[cap((.75*d,0,-.05),(.55*d,0,-.86),.025,mat('chrom',(.7,.7,.75),.12,1),K) for d in(-1,1)]
    WV=[mesh([(0,0,0)]*122,[(2*j,2*j+1,2*j+3,2*j+2) for j in range(60)],mat('rw%d'%i,RB[i],.5,emit=2.2),None,True) for i in range(6)]
    def u(k,t,T):
        q=int(T/BT*4);on={(q*5+3)%21,(q*3+9)%21,(q//2*4)%21}
        for o,i in W_: o.location.z=.085-.012*(i in on);m=o.data.materials[0];ecol(m,RB[i%6] if i in on else (.88,.86,.82));emis(m,2. if i in on else 0)
        for i,o in enumerate(WV):
            for j in range(61):
                x=-3+j*.1;z=2.35+(i-2.5)*.075+.22*sin(x*2+T*4+i*.12)*(.6+.6*pulse(T))
                for w in(0,1): o.data.vertices[2*j+w].co=(x,1.5,z+.055*w)
            o.data.update()
        a=sin(T/BT*pi);h.pose(la=(-.28+.10*a,-.52,.30+.03*abs(a)),ra=(.28+.10*a,-.52,.30+.03*abs(1-abs(a))),lh='claw',rh='claw',look=(.2*a,-.5),head=(.16,0,.1*a),rest='smile');h.alive(T,BT,1.4);h.lips(.35*(sin(T*2)>0),.8);C(((1.2,-3.0,1.9),(0,0,1.22)),((-.9,-2.7,1.5),(0,0,1.30)),k,40,42,T,3.6)
    return u
def box_dance():
    """dance inside a room made of one coloured light"""
    world((.05,.05,.05),1.);cs=[TH['neon'],TH['neon2'],TH['accent'],(.55,.25,1),(1,.35,.55)];m=mat('boxl',(1,1,1),.9,emit=1.1);m2=mat('boxf',(1,1,1),.35,emit=.35);box((0,2.2,1.9),(6.4,.1,4.2),m,bev=0);[box((3.0*d,-.6,1.9),(.1,5.8,4.2),m,bev=0) for d in(-1,1)];box((0,-.6,-.05),(6.2,5.8,.1),m2,bev=0);box((0,-.6,4.05),(6.2,5.8,.1),m,bev=0);G=mat('seam',(.9,.9,.9),.5,emit=1.6)
    [box((-2.4+1.2*i,2.13,1.9),(.03,.02,4.2),G,bev=0) for i in range(5)];[box((0,2.13,.9+1.1*i),(6.2,.02,.03),G,bev=0) for i in range(3)];h=star();light((-1.5,-3,3),(0,0,1.2),260,1.8,(1,.95,.9))
    def u(k,t,T):
        q=int(T/BT/2+1e-6)%5;c=cs[q];d=cs[(q-1)%5];e=ease(((T/BT/2)%1)*5);c=mix(d,c,e)
        for w,s in((m,1.),(m2,.5)): ecol(w,tuple(.02+.8*x**1.5 for x in c))
        a=sin(pi*T/BT);b=sin(pi*T/BT*.5);h.pose(la=(-.36+.16*a,-.34,.18+.16*b),ra=(.36+.16*a,-.34,.18-.16*b),lh='relax',rh='point' if b>0 else 'relax',side=.13*a,turn=.28*b,brow=.02,browz=.015,head=(.04,-.10*a,-.2*b));h.r.location.x=.16*a;h.alive(T,BT,1.2)
        for i in(0,1): h.leg[i].rotation_euler=(-.18*max(0,a*(-1,1)[i]),.10*a,0);h.knee[i].rotation_euler.x=.35*max(0,a*(-1,1)[i])
        rap(h,T);C(((-.9,-4.0,1.1),(0,0,1.18)),((.7,-3.2,1.35),(0,0,1.26)),k,40,42,T,None)
    return u
def club():
    world(tuple(x*.4 for x in TH['sky']),1.);cs=[TH['neon'],TH['neon2'],TH['accent'],(.6,.1,1)];TL=[(box((-3+.75*i,-2+.75*j,-.05),(.72,.72,.1),mat('tl%d'%((i*3+j*5)%8),(.5,.5,.5),.15,emit=1.),bev=.01),0) for i in range(9) for j in range(8)];M_=[mat('tl%d'%i) for i in range(8)];box((0,4,2),(10,.1,5),mat('wallst',TH['wall'],.8),bev=0);BL=emp((0,.6,3.0));r=random.Random(1);sm=mat('mir',(.85,.85,.9),.06,1)
    sph((0,0,0),.42,mat('mblk',(.02,.02,.025),.4),BL)
    for i in range(9):
        for j in range(20): p,a=pi*(i+.5)/9,2*pi*j/20;o=box((.43*sin(p)*cos(a),.43*sin(p)*sin(a),.43*cos(p)),(.115*sin(p)+.01,.02,.12),sm,BL,bev=0,rot=(pi/2-p,0,a+pi/2))
    cyl((0,.6,3.9),.012,1.4,mat('mblk'),v=8);h=star((0,-.2,0));g=glasses(h);M=[mate(i,(x,y,0),z) for i,(x,y,z) in enumerate(((-1.35,.5,.3),(1.35,.5,-.3),(-2.3,1.4,.3),(2.3,1.4,-.3)))];BM=[beam((x,3,4.4),(x*.6,0,0),.7,cs[i%4],.40,.04) for i,x in enumerate((-3,-1.5,0,1.5,3))];rig(250,380,60);f=confetti(70)
    def u(k,t,T):
        q=int(T/BT*2)
        for i,m in enumerate(M_): c=cs[(i*3+q)%4];ecol(m,c);emis(m,.4+1.8*((i+q)%3==0)*(.5+.5*pulse(T)))
        BL.rotation_euler.z=T*1.2
        for i,b in enumerate(BM): aim(b,(-3+1.5*i+1.8*sin(T*2+i),-1,.0));bset(b,.5+.8*pulse(T))
        for i,m in enumerate([h]+M): a=sin(pi*T/BT+i*1.6);b=pulse(T-.03*i,4);m.pose(la=(-.34,-.24,.35+.28*max(0,a)),ra=(.34,-.24,.35+.28*max(0,-a)),lh='open',rh='fist',side=.12*a,turn=.18*a,brow=.05);m.alive(T,BT,1.5);m.r.location.z=.06*abs(a);rap(m,T) if i==0 else m.lips(0)
        f(T);C(((-1.2,-4.6,.8),(0,0,1.45)),((1.0,-3.7,1.4),(0,0,1.42)),k,38,40,T,None)
    return u
def hang():
    """hanging upside down from the gym bar"""
    studio();m=mat('chrom',(.7,.7,.75),.12,1);[cyl((x,.1,1.6),.05,3.2,mat('mblk',(.02,.02,.025),.4)) for x in(-1.2,1.2)];cyl((0,.1,2.62),.032,2.5,m,None,(0,pi/2,0));[box((x,1.2,.25),(.9,.35,.12),mat('mblk'),None) for x in(-1.9,1.9)];[(cyl((x+d*.32,1.2,.40),.17,.12,mat('mblk'),None,(0,pi/2,0),6),cyl((x,1.2,.40),.03,.7,m,None,(0,pi/2,0))) for x in(-1.9,1.9) for d in(-1,1)];P=emp((0,.1,2.62));h=star((0,0,0));h.r.parent=P;h.r.rotation_euler=(pi,0,pi)
    def u(k,t,T): x=ease(t/.5);P.rotation_euler.x=.16*sin(T*2.4);h.r.location=(0,0,.34);h.pose(la=(-.40,-.20,.60+.05*pulse(T)),ra=(.40,-.20,.60+.05*pulse(T)),lh='open',rh='point',brow=.1,head=(-.1,0,.1*sin(T*2)));h.alive(T,BT,1.);[setattr(h.leg[i],'rotation_euler',(-.7,0,0)) or setattr(h.knee[i],'rotation_euler',(1.5,0,0)) for i in(0,1)];rap(h,T);C(((.8,-3.2,1.2),(0,0,1.42)),((-.5,-2.5,1.35),(0,0,1.38)),k,42,44,T,3.6,roll=pi*(1-ease(t/.9)) if 0 else 0)
    return u
def palm(x,y,h_=4.,p=None,seed=1):
    r=random.Random(seed);e=emp((x,y,0),p);b=mat('ptr',(.16,.08,.05),.9);g=mat('plf',(.015,.09,.05),.7);bx=r.uniform(-.5,.5);tube([(0,0,0),(bx*.3,0,h_*.4),(bx,0,h_)],.10,b,e)
    for i in range(9):
        a=2*pi*i/9+r.uniform(-.2,.2);V=[];F=[]
        for j in range(9): u=j/8;R_=1.55*u;z=h_+.55*sin(u*2.4)-1.05*u*u;w=.20*sin(pi*(.08+.92*u))+.01;V+=[(bx+R_*cos(a)-w*sin(a),R_*sin(a)+w*cos(a),z-.10),(bx+R_*cos(a),R_*sin(a),z),(bx+R_*cos(a)+w*sin(a),R_*sin(a)-w*cos(a),z-.10)]
        for j in range(8): k=3*j;F+=[(k,k+1,k+4,k+3),(k+1,k+2,k+5,k+4)]
        mesh(V,F,g,e)
    return e
def palms():
    world(TH['peak'][0],1.2,sat(TH['peak'][1]));sph((0,40,4.6),6.0,mat('sun',(1,.42,.14),.9,emit=2.4),seg=64);sm=mat('sst',TH['peak'][1],.9,emit=1.);[box((0,33.5,.2+.85*i),(14,.1,.10+.10*(5-i)),sm,bev=0) for i in range(6)];box((0,14,-.05),(9,50,.1),mat('asph',(.03,.022,.035),.16,noise=14),bev=0);box((0,14,-.10),(60,50,.1),mat('sand2',(.35,.17,.12),.95),bev=0);m=mat('mark',(.9,.75,.3),.5,emit=.5);L=[box((0,i*3.2,.005),(.12,1.5,.01),m,bev=0) for i in range(10)];P=[palm(d*(5.2+(i%2)*.8),i*3.6,4.+(i%3)*.5,None,i*2+(d>0)) for i in range(8) for d in(-1,1)]
    c=car_();h=star((0,0,0),0,.72);h.r.parent=c;h.r.location=(.32,.10,.98);light((-4,-5,4),(0,-1,.6),900,2.5,TH['key']);light((0,6,4),(0,0,1),900,3,(1,.35,.25));light((3,-4,1.5),(0,-1,.8),400,1.5,TH['neon2'])
    def u(k,t,T):
        for i,o in enumerate(L): o.location.y=(i*3.2-5*T)%32-3
        for i,o in enumerate(P): o.location.y=((i//2)*3.6-5*T)%28.8-1
        a=max(0,sin(2*pi*T/BT/2));b=max(0,-sin(2*pi*T/BT/2));c.rotation_euler=(-.11*a+.06*b,.035*(a-b),.12*sin(T*.6));c.location.z=.12*a+.09*b;h.pose(la=(-.36,-.24,.30),ra=(.42,-.10,.62+.06*pulse(T)),lh='grip',rh='open',brow=.04);h.alive(T,BT,1.2);rap(h,T);C(((2.6,-5.3,1.5),(0,-.3,1.25)),((-2.0,-4.7,1.9),(0,-.2,1.32)),k,38,41,T,None)
    return u
def letgo_c(): A['rainbow']=0;return letgo()
def paris():
    world(TH['sky'],1.3,TH['sky2']);box((0,6,-.05),(40,30,.1),mat('asph',(.03,.025,.028),.12,noise=14),bev=0);eiffel((1.5,13,0),1.0);stars(120,45);r=random.Random(3);bx=[(x,17+abs(x)*.2,-1,2.6,1.6,r.uniform(3,5)) for x in range(-20,21,3)];m=mat('hsm',tuple(x*.8 for x in TH['sky']),.8);[box((x,y,z+h/2),(w,d,h),m,bev=0) for x,y,z,w,d,h in bx];windows(bx,2,.4)
    for i in range(6):
        for d in(-1,1): cyl((3.*d,1+2.6*i,1.3),.035,2.6,mat('mblk',(.02,.02,.025),.4),v=10);sph((3.*d,1+2.6*i,2.7),.15,mat('lamp',(1,.72,.35),.4,emit=7),seg=16)
    h=star((-.55,0,0),.05);B_=emp((0,-.02,-.02),h.hand[1]);RD=mat('rose',(.65,.005,.02),.5);G_=mat('stem',(.02,.18,.04),.6);q=random.Random(4);lathe([(.02,.10),(.05,.0),(.13,-.22)],mat('wrap',(.85,.80,.72),.6),B_,20)
    for i in range(11): a=q.random()*6.28;d=.11*q.random()**.5;sph((d*cos(a),d*sin(a),-.27-.03*q.random()),.050,RD,B_,seg=14);cap((0,0,.05),(d*cos(a),d*sin(a),-.25),.007,G_,B_)
    light((1.5,8,2),(1.5,13,5),1800,3,(1,.65,.3));rig(250,360,70);pt=confetti(50,(.75,.02,.05),7,((-2.5,2.5),(-1.5,2),(0,4)),.03)
    def u(k,t,T): h.pose(la=(-.36,-.14,.04),ra=(.22,-.44,.32+.03*pulse(T)),lh='fist',rh='grip',rt=pi*0,rw=1.9,brow=.02,browz=.01);h.alive(T,BT);rap(h,T);pt(T,.5);C(((-1.3,-4.0,.75),(.15,0,1.45)),((.7,-3.5,1.15),(.15,0,1.42)),k,34,37,T,None)
    return u
def desert_d():
    """sunny desert highway: palms without the city, the hero on foot"""
    world(TH['peak'][0],1.2,sat(TH['peak'][1]));dunes();sph((-5,38,8),4.2,mat('sun',(1,.42,.14),.9,emit=2.4),seg=48);[palm(x,y,h_,None,i) for i,(x,y,h_) in enumerate(((-3.4,4,4.),(3.6,3.5,4.6),(-6,8,4.4),(6.5,9,5),(2.4,8,4.)))];h=star((0,-.6,-1.05));light((-5,4,6),(0,0,0),1500,2,(1,.65,.4));rig(280,360,90,at=(0,-.6,.3));T_=word(A['stage'],(1.5,1.2,.1),1.5,mat('wht',(.88,.84,.80),.35),ext=.12)
    def u(k,t,T): h.pose(la=(-.38,-.24,.36+.06*pulse(T)),ra=(.40,-.22,.40+.06*pulse(T)),lh='open',rh='fist',brow=.05);h.alive(T,BT,1.3);rap(h,T);C(((-1.4,-4.2,-.2),(.3,0,.25)),((.8,-3.9,.6),(.35,0,.25)),k,40,42,T,None)
    return u
