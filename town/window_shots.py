"""shots of "window" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from house_shots import H,CO,RO,nite,ground,puff
from truth_shots import nightroom
from black_shots import cat
KEEP=('m_skib', 'justsleep', 'found', 'booms')
STILL=('m_skib', 'justsleep', 'smiles', 'teachcat')
SH=[(0,0,'open_'),(1,0,'curtains'),(1,7,'fish'),(2,0,'nobody'),(3,0,'m_skib'),(4,0,'wife'),(5,0,'heard'),(5,6,'booms'),(6,0,'big'),(7,0,'snore'),(8,0,'look1'),(9,0,'moon1'),(10,0,'pajamas'),(11,0,'onschool'),(12,0,'oneeye'),(12,7,'sawme'),(13,0,'aah'),(14,0,'ranaway'),(15,0,'nomoon'),(16,0,'catwall'),(17,0,'teachcat'),(18,0,'fault'),(19,0,'ladder1'),(19,5,'ladder2'),(20,0,'found'),(20,6,'tired'),(21,0,'stares'),(22,0,'gavehat'),(23,0,'nobodysee'),(24,0,'smiles'),(25,0,'lookup'),(26,0,'justsleep'),(27,0,'goodnight'),(28,0,'close_')]
from mathutils import Matrix
class Moon:
    """round moon girl in striped pyjamas with a sleeping cap"""
    def __init__(s,loc=(0,0,0),k=1.,cap=True,glow=60,rz=0,body=True):
        s.r=emp(loc,None,(0,0,rz));s.r.scale=(k,)*3;b=s.b=emp((0,0,0),s.r);s.k=k;m=mat('moonf',(1,.80,.42),.75,emit=.22);d_=mat('mooncr',(.86,.58,.26),.8,emit=.12);z0=1.55 if body else 0
        h=s.h=emp((0,0,z0),b);sph((0,0,0),(1.,.86,1.),m,h,seg=48);[sph((x,y,z),(r_,.05,r_),d_,h,seg=20) for x,y,z,r_ in((-.60,-.60,.42,.13),(.66,-.55,-.34,.15),(-.70,-.48,-.30,.09),(.45,-.66,.52,.08))]
        s.eo=[];s.ec=[]
        for d in(-1,1):
            e=emp((.34*d,-.815,.10),h);sph((0,0,0),(.12,.05,.16),mat('ktx',INK),e,seg=22);sph((.04,-.04,.06),(.042,.02,.05),mat('ktwe',(.95,.95,.95),.4,emit=.4),e,seg=12);s.eo.append(e);s.ec.append(tube([(.34*d-.13,-.83,.10),(.34*d-.06,-.86,.03),(.34*d+.06,-.86,.03),(.34*d+.13,-.83,.10)],.028,mat('ktx'),h));sph((.58*d,-.70,-.16),(.13,.05,.08),mat('mchk',(1,.45,.38),.7,emit=.25),h,seg=18)
        s.mo=sph((0,-.86,-.24),(.09,.04,.06),mat('hmo',(.13,.012,.018),.5),h,seg=20);s.sm=tube([(-.14,-.87,-.20),(-.07,-.885,-.27),(.07,-.885,-.27),(.14,-.87,-.20)],.024,mat('ktx'),h);s.fr=tube([(-.12,-.87,-.29),(-.06,-.885,-.23),(.06,-.885,-.23),(.12,-.87,-.29)],.024,mat('ktx'),h)
        s.arm=[];s.leg=[]
        if body:
            p=mat('mpj',(.30,.42,.85),.85);w=mat('ktw',WHITE,.6);box((0,0,.55),(.86,.60,.66),p,b,.14);[box((0,0,z),(.875,.615,.09),w,b,.03) for z in(.42,.68)]
            for d in(-1,1):
                a=emp((.46*d,0,.80),b);s.arm.append(a);box((0,0,-.22),(.22,.26,.50),p,a,.08);box((0,0,-.30),(.23,.27,.08),w,a,.02);sph((0,0,-.52),.13,m,a,seg=18);l=emp((.22*d,0,.26),b);s.leg.append(l);box((0,0,-.12),(.28,.30,.30),p,l,.07);box((0,-.08,-.24),(.30,.44,.18),mat('mslp',(.95,.45,.60),.9),l,.07)
        s.cap=emp((.12,.05,.74),h,(0,.18,0));c=mat('mcap',(.30,.42,.85),.85);cyl((0,0,.02),.62,.16,mat('ktw',WHITE,.6),s.cap,v=36,bev=.05);cyl((.0,0,.38),.55,.60,c,s.cap,v=36,r2=.22);cyl((.18,0,.76),.22,.46,c,s.cap,(0,.9,0),v=28,r2=.08);s.pom=sph((.46,0,.86),.13,mat('ktw'),s.cap)
        if not cap: [setattr(o,'hide_render',True) for o in s.cap.children]
        s.L=light((loc[0],loc[1]-1.6*k,loc[2]+(z0+.2)*k),(loc[0],loc[1],loc[2]+z0*k),glow*.45,.8*k,(1,.82,.45)) if glow else None;s.face('sleep')
    def face(s,m='sleep',talk=0,x=0,z=0):
        o={'sleep':(0,0),'one':(0,1)}.get(m,(1,1))
        for i in(0,1): s.eo[i].scale=((1.2,1,1.2) if m=='shock' else (1,1,1)) if o[i] else (.001,)*3;s.ec[i].hide_render=bool(o[i]);s.eo[i].location=(.34*(2*i-1)+.06*x,-.815,.10+.05*z)
        a=talk>.12 or m=='shock';s.mo.hide_render=not a;s.mo.scale=(.10,.04,.05+.11*max(talk,.7*(m=='shock')));s.sm.hide_render=a or m in('sad',);s.fr.hide_render=a or m!='sad'
    def breathe(s,T): s.b.scale=(1+.015*sin(T*2),1,1-.03*sin(T*2))
def zz(at,n=3): z=[word('Z',at,.34,mat('zz',WHITE,.6,emit=.5),ext=.03) for _ in range(n)];return lambda T:[(setattr(o,'location',(at[0]+.55*((T*.45+i/n)%1)+.1*sin(T*3+i),at[1],at[2]+1.1*((T*.45+i/n)%1))),setattr(o,'scale',(.4+.9*((T*.45+i/n)%1),)*3)) for i,o in enumerate(z)]
def hills(): nite();ground((.20,.24,.30))
def nomn(): [setattr(o,'hide_render',True) for o in lib.S.objects if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('moon') and o.location.y>20]
def town_(x=0): [H((x_+x,y,0),rz,CO[c],RO[r_],1.05) for x_,y,rz,c,r_ in((-1.9,2.6,.25,0,1),(1.95,2.7,-.25,2,0))]
class Win:
    """wall with a window seen from outside or inside and curtains that can close"""
    def __init__(s,y=.0,inside=True,c=(.85,.25,.12),bars=True):
        s.y=y;w=mat('wwal',(.30,.33,.55) if inside else (.62,.62,.80),.9);fr=mat('ktw',WHITE,.6);W,Hh=1.5,1.7;z=1.55;[box((d*(W/2+1.5),y,z),(3.,.14,6),w,None,0) for d in(-1,1)];box((0,y,z+Hh/2+1.5),(W,.14,3.),w,None,0);box((0,y,z-Hh/2-1.),(W,.14,2.),w,None,0)
        for d in(-1,1): box((d*W/2,y-.06,z),(.10,.16,Hh+.1),fr,None,.02)
        [box((0,y-.06,q),(W+.12,.18,.11),fr,None,.02) for q in(z-Hh/2,z+Hh/2)];bars and(box((0,y-.02,z),(.05,.06,Hh),fr,None,0),box((0,y-.02,z),(W,.05,.05),fr,None,0));box((0,y-.16,z+Hh/2+.18),(W+.7,.10,.08),mat('rodw',(.35,.18,.06),.6),None,.03);cm=mat('cur%.2f'%c[0],c,.9);s.c=[]
        for d in(-1,1): e=emp((d*(W/2+.20),y-.20,z));s.c.append(e);[box((-d*.12*i,.02*(i%2),0),(.13,.07,Hh+.28),cm,e,.03) for i in range(8)]
    def __call__(s,open_):
        for d,e in zip((-1,1),s.c): e.scale=(1-.62*open_,1,1);e.location.x=d*(.95+.28*open_)
def clock(x,z,y=1.9,s=1.): e=emp((x,y,z));e.scale=(s,)*3;cyl((0,0,0),.34,.08,mat('rodw',(.35,.18,.06),.6),e,(pi/2,0,0),v=36);cyl((0,-.03,0),.29,.06,mat('ktw',WHITE,.6),e,(pi/2,0,0),v=36);[box((0,-.075,.09),(.03,.02,.22),mat('ktx',INK),e,0)];box((-.01,-.08,.07),(.022,.02,.17),mat('ktred',(.8,.05,.1),.6),e,0,(0,-.06,0))
def open_():
    hills();[H((x,y,0),r_,CO[c],RO[c%3],1.,None) for x,y,r_,c in((-1.65,1.6,.3,0),(0,3.0,0,4),(1.7,1.7,-.3,2))];h=captain();cl=clock(0,3.05,2.6,1.3);light((0,-1.8,1.9),(0,0,1.1),32,.5,(1,.75,.45));c=S_(((-.5,-3.6,.95),(0,0,1.18)),((.25,-4.6,1.35),(0,0,1.30)),34)
    def u(k,t,T): a=back(t/.35);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def curtains():
    nite();ground((.20,.24,.30));w=Win(0,False);m=mom((-.12,.75,.25));light((0,1.6,2.2),(0,.6,1.4),45,.4,(1,.75,.4));box((0,2.2,1.6),(6,.1,5),mat('inw',(.95,.62,.30),.9,emit=.25),None,0);c=S_(((.3,-3.8,1.5),(0,0,1.55)),((0,-3.4,1.5),(0,0,1.55)),37)
    def u(k,t,T): w(1-ease(k*2.2-.6));q=1-ease(k*2.2-.6);m.pose((1.5,.2+.8*q),(1.5,.2+.8*q));m.face('neutral',0,m.idle(T));m.look(.6*sin(T*4));c(k,T)
    return u
def fish():
    room((.20,.24,.44),(.24,.17,.15),low=(.14,.17,.34),win='night',key=.9,wx=1.4);table(0,.1,1.1,.6,.7);sph((0,.1,1.10),(.40,.36,.40),mat('bowl',(.70,.88,1),.05,alpha=.22),None,seg=40);sph((0,.1,1.06),(.37,.33,.33),mat('bwat',(.30,.65,.95),.1,alpha=.35),None,seg=40);f=fishtoy(None,(0,.05,1.08),.8);cm=mat('cur0.85',(.85,.25,.12),.9);cu=[emp((.44*d,-.32,1.12)) for d in(-1,1)];[box((-d*.09*i,.02*(i%2),0),(.10,.05,.72),cm,e,.02) for d,e in zip((-1,1),cu) for i in range(5)];cyl((0,-.32,1.52),.02,1.15,mat('rodw',(.35,.18,.06),.6),None,(0,pi/2,0));light((0,-1.6,2),(0,0,1.1),16,.4,(1,.7,.4));c=S_(((.1,-2.6,1.4),(0,0,1.12)),((0,-2.2,1.35),(0,0,1.12)),38)
    def u(k,t,T): x=ease(k*2.4-.8);[(setattr(e,'scale',(.30+.72*x,1,1)),setattr(e.location,'x',d*(.52-.06*x))) for d,e in zip((-1,1),cu)];f.location=(.05*sin(T*3),.05,1.08+.03*sin(T*5));c(k,T)
    return u
def nobody():
    hills();town_();X=[folk(0,(-.62,.1,0)),folk(5,(.62,.1,0))];h=captain((0,-.35,0));Q=[word('?',(x,.1,2.15),.36,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.03) for x in(-.62,0,.62)];light((0,-1.8,1.9),(0,0,1.1),30,.5,(1,.75,.45));c=S_(((0,-3.8,1.3),(0,0,1.3)),((0,-3.4,1.3),(0,0,1.32)),38)
    def u(k,t,T): [(p.pose((.5,.9),(.5,.9),head=(0,.12*sin(T*3+i),0)),p.face('neutral',0,p.idle(T))) for i,p in enumerate(X)];h.pose((.5,.9),(.5,.9));say(h,'K',T,'neutral');[setattr(q,'rotation_euler',(pi/2,.2*sin(T*4+i),0)) for i,q in enumerate(Q)];c(k,T)
    return u
def zombies():
    hills();light((0,-1.8,1.9),(0,0,1.1),26,.5,(.7,1,.5));Z=[folk(i,l,0,skin=(.42,.62,.30),top=(.25,.28,.22)) for i,l in((0,(0,0,0)),(1,(-.85,.8,0)),(5,(.85,.9,0)),(4,(0,1.7,0)))];D=Dust((0,.5,.1),60,(1.8,1.,.4),(.55,.75,.5),6);c=S_(((0,-3.9,.9),(0,0,1.2)),((0,-3.1,.9),(0,0,1.25)),37)
    def u(k,t,T): D(T,.8);[(p.walk(T+i*.3,.9,.3),setattr(p.arm[0],'rotation_euler',(-1.5,.1*sin(T*3),0)),setattr(p.arm[1],'rotation_euler',(-1.5,-.1*sin(T*3+1),0)),setattr(p.h,'rotation_euler',(.0,.25*sin(T*2.2+i),0)),p.face('sad',.5+.3*sin(T*4+i),1,'open')) for i,p in enumerate(Z)];c(k,T)
    return u
def wife():
    hills();town_();g=greg((0,0,0));light((0,-1.8,1.9),(0,0,1.1),32,.5,(1,.75,.45));b=box((0,0,.10),(.62,.42,.40),mat('towel2',(.55,.75,.95),.95),g.t,.05);c=S_(((0,-3.0,1.3),(0,0,1.22)),((0,-2.6,1.3),(0,0,1.25)),39)
    def u(k,t,T): g.pose((1.3,-.3),(1.3,-.3),head=(0,.05*sin(T*28),.5*sin(T*3)));say(g,'R',T,'shock');g.look(sin(T*3));c(k,T)
    return u
def heard():
    nightroom();h=captain((0,-.10,.50),0,hat=False);c=S_(((.1,-3.5,1.5),(0,0,1.22)),((0,-3.0,1.5),(0,0,1.24)),38)
    def u(k,t,T): h.sit((.9,-.2),(.9,-.2),head=(0,.04*sin(T*2),.3*sin(T*1.6)));say(h,'K',T,'neutral');h.look(sin(T*1.6));c(k,T)
    return u
def booms():
    nightroom();h=captain((0,-.10,.50),0,hat=False);W=[word('BOOM',(x,.4,z),s,mat('bgw',(1,.62,.10),.5,emit=1.),ext=.03) for x,z,s in((-.55,2.15,.28),(.55,2.35,.32),(0,2.7,.40))];c=S_(((0,-3.3,1.5),(0,0,1.5)),((0,-3.0,1.5),(0,0,1.52)),38)
    def u(k,t,T):
        d=t/max(.1,k)/3 if k else .4;q=max(max(0,1-(t-i*d-.05)*4) if t>=i*d+.05 else 0 for i in range(3));h.sit((1.6,-.3),(1.6,-.3),head=(0,.04*sin(T*40)*q,0));h.r.location.z=.50+.14*q;h.face('shock',0)
        for i,o in enumerate(W): o.scale=(max(.001,back((t-i*d)*7) if t>i*d else .001),)*3
        c(k,T);lib.S.camera.location.z+=.06*q*sin(T*45)
    return u
def big():
    nite();ground((.20,.24,.30));w=Win(0,True);h=captain((0,-.75,.0),pi);sh=box((0,2.,1.6),(6,.02,7),mat('shdw',(.02,.02,.06),.95),None,0);light((0,-2.6,2.),(0,-.7,1.),20,.4,(1,.7,.4));c=S_(((.1,-4.0,1.5),(0,0,1.45)),((0,-3.5,1.5),(0,0,1.5)),38)
    def u(k,t,T): w(.35);sh.location.x=-6+7*k;h.pose((.2,.4),(.2,.4),head=(0,.03*sin(T*30),0));h.face();c(k,T)
    return u
def snore():
    nite();ground((.20,.24,.30));w=Win(0,True);w(.02);h=captain((.25,-.7,0),-.15);z=lambda T:0;light((0,-2.6,2.),(0,-.7,1.),24,.4,(1,.7,.4));W=word('CHRRR',(-.35,-.35,2.45),.30,mat('zz',WHITE,.6,emit=.5),ext=.02);c=S_(((0,-3.9,1.4),(0,0,1.45)),((0,-3.4,1.4),(0,0,1.45)),38)
    def u(k,t,T): z(T);W.rotation_euler=(pi/2,.1*sin(T*20),0);h.pose((.1,.1),(2.2,-.2),head=(0,.1,.2));say(h,'K',T,'shock' if k<.6 else 'neutral');h.look(-.7,.3);c(k,T)
    return u
def look1():
    nite();ground((.20,.24,.30));w=Win(0,False,(.30,.42,.85),False);h=captain((0,.62,.32),0,hat=False);light((0,-1.4,2.2),(0,.4,1.4),38,.5,(1,.85,.5));c=S_(((0,-3.2,1.5),(0,0,1.55)),((0,-2.3,1.55),(0,0,1.58)),38)
    def u(k,t,T): x=ease(k*2-.6);w(x);h.pose((1.6,.1+.8*x),(1.6,.1+.8*x),head=(-.05,0,0));say(h,'K',T,'neutral' if x<.6 else 'shock');h.look(0,.4);c(k,T)
    return u
def msleep(k_=1.): m=Moon((0,1.6,1.62*1.0),k_);return m
def scenemoon(m1='sleep'):
    nite(.9);nomn();ground((.20,.24,.30));p=H((0,2.4,0),0,CO[0],RO[1],1.5,'SCHOOL');[H((x,y,0),r_,CO[c],RO[c%3],.95) for x,y,r_,c in((-3.0,3.2,.3,3),(3.0,3.2,-.3,2))];m=Moon((0,1.95,3.0),1.0);return p,m
def msit(m,T): [setattr(l,'rotation_euler',(-1.3,0,.15*d)) for d,l in zip((-1,1),m.leg)];[setattr(a,'rotation_euler',(-.3,.25*d,0)) for d,a in zip((-1,1),m.arm)];m.breathe(T)
def moon1():
    p,m=scenemoon();z=zz((.9,1.6,5.2));c=S_(((0,-3.2,3.6),(0,1.5,4.0)),((0,-8.4,2.6),(0,1.5,3.15)),34)
    def u(k,t,T): msit(m,T);m.face('sleep',.3*max(0,sin(T*2)));p.face('sad',0,0);z(T);c(k,T)
    return u
def pajamas():
    p,m=scenemoon();c=S_(((1.6,-3.6,3.0),(0,1.5,3.75)),((-.6,-3.8,3.4),(0,1.5,4.1)),38)
    def u(k,t,T): msit(m,T);m.face('sleep',.3*max(0,sin(T*2)));p.face('sad',0,0);c(k,T)
    return u
def onschool():
    p,m=scenemoon();z=zz((.9,1.6,5.2));h=captain((-1.2,-1.6,0),pi-.5);light((-1.2,-3.4,1.6),(-1.2,-1.6,1.),20,.4,(1,.7,.4));c=S_(((-.8,-7.2,1.7),(0,1,2.6)),((-.3,-6.6,1.8),(0,1,2.7)),36)
    def u(k,t,T): msit(m,T);z(T);m.face('sleep',.3*max(0,sin(T*2)));p.face('neutral',0,1,z=1);h.pose((.2,.4),(.2,.4),head=(-.4,0,0));h.face();c(k,T)
    return u
def oneeye():
    p,m=scenemoon();c=S_(((0,-2.2,4.4),(0,1.5,4.55)),((0,-1.6,4.45),(0,1.5,4.60)),37)
    def u(k,t,T): msit(m,T);m.face('sleep' if k<.52 else 'one',0,0,-1);c(k,T)
    return u
def sawme():
    nite();ground((.20,.24,.30));w=Win(0,False,(.30,.42,.85),False);w(1);h=captain((0,.62,.32),0,hat=False);light((0,-1.4,2.2),(0,.4,1.4),50,.5,(1,.85,.5));c=S_(((0,-2.6,1.55),(0,0,1.60)),((0,-2.0,1.55),(0,0,1.62)),38)
    def u(k,t,T): h.pose((1.6,.9),(.6,1.9+.3*sin(T*10)*(k>.4)),head=(0,.05,0));say(h,'K',T,'shock' if k<.5 else 'happy');c(k,T)
    return u
def aah():
    p,m=scenemoon();c=S_(((0,-2.6,3.9),(0,1.5,4.2)),((0,-3.2,3.9),(0,1.5,4.3)),38)
    def u(k,t,T): msit(m,T);j=max(0,1-t*3);m.b.location.z=.35*sin(pi*min(1,t*3));[setattr(a,'rotation_euler',(-2.4+.1*sin(T*20),-.5*d,0)) for d,a in zip((-1,1),m.arm)];m.face('shock',tk('O',T),0,-.5);c(k,T);lib.S.camera.location.x+=.03*sin(T*50)
    return u
def ranaway():
    nite(.9);nomn();ground((.20,.24,.30));m=Moon((0,1.,.42),1.0);[H((x,y,0),0,CO[c],RO[c%3],1.1) for x,y,c in((-2.4,4.4,1),(0,4.8,3),(2.4,4.4,2))];X=[H((9,9,0))][:0];D=Dust((0,1.0,0),60,(1.2,.5,.6),(.75,.70,.80),5);c=S_(((0,-7.0,1.5),(0,1,1.75)),((0,-6.6,1.5),(0,1,1.75)),35)
    def u(k,t,T):
        q=sin(T*2*pi*2.2);m.r.location=(-2.1+4.6*k,1.,.42+.25*abs(cos(T*2*pi*2.2)));m.r.rotation_euler=(0,.10*q,1.0);[setattr(l,'rotation_euler',(1.0*q*d,0,0)) for d,l in zip((-1,1),m.leg)];[setattr(a,'rotation_euler',(-2.4+.3*q,-.4*d,0)) for d,a in zip((-1,1),m.arm)];m.face('shock',.5);m.L.location=(m.r.location.x,-1.4,2.2);D(T*1.6,1.6);c(k,T);lib.S.camera.location.z+=.05*abs(q)*sin(T*40)
    return u
def dark(): nite(.55);nomn()
def nomoon():
    dark();ground((.20,.24,.30));[H((x,y,0),r_,CO[c],RO[c%3],1.) for x,y,r_,c in((-1.65,2.0,.3,0),(1.7,2.1,-.3,2))];h=captain((0,-.2,0));e=emp((0,-.10,-.50),h.arm[1],(-1.0,0,0));cyl((0,0,.1),.06,.3,mat('ktred',(.8,.05,.1),.6),e);L=light((.4,-1.6,.5),(0,0,1.2),20,.2,(1,.85,.55));q=word('?',(0,6,6.2),1.4,mat('bubl',(.80,.80,.86),.8,emit=.4),ext=.05);c=S_(((0,-4.4,1.2),(0,0,1.7)),((0,-4.0,1.2),(0,0,1.75)),38)
    def u(k,t,T): h.pose((.1,.1),(1.2,.0),head=(-.18,.03*sin(T*2),0));say(h,'K',T,'shock' if k<.5 else 'sad');h.look(0,1);c(k,T)
    return u
def catwall():
    dark();ground((.20,.24,.30));light((0,-2.2,1.6),(0,0,.5),26,.4,(.75,.8,1));box((1.05,0,1.),(.5,2.4,2.4),mat('wal2',(.62,.36,.26),.9),None,.03);e,h,tl=cat((0,0,0),pi/2,(.92,.91,.88));st=[word('*',(0,0,0),.3,mat('mmt2',(1,.8,.2),.5,emit=.8)) for _ in range(3)];c=S_(((.1,-3.9,1.),(.1,0,.66)),((.15,-3.5,1.),(.15,0,.66)),38)
    def u(k,t,T):
        x=min(1,k/.72);hit=k>.72;e.location.x=-1.05+1.46*x-(.18*sin(pi*min(1,(k-.72)*5)) if hit else 0);e.location.z=.04*abs(sin(T*12))*(not hit);h.rotation_euler=(0,.3*sin(T*9)*hit,0);[(setattr(o,'hide_render',not hit),setattr(o,'location',(e.location.x+.45+.35*sin(T*6+i*2.1),-.35*cos(T*6+i*2.1),.95))) for i,o in enumerate(st)];c(k,T)
    return u
def teachcat():
    dark();ground((.20,.24,.30));light((0,-2.4,1.8),(0,0,.8),34,.4,(.75,.8,1));e,h,tl=cat((.25,-.1,0),pi/2,(.92,.91,.88));p=folk(1,(-1.2,.1,0),pi/2,glasses=True);c=S_(((0,-3.9,1.2),(0,0,.95)),((0,-3.5,1.2),(0,0,.95)),38)
    def u(k,t,T):
        x=min(1,k/.62);f=ease((k-.62)*3.2);p.r.location.x=-1.7+1.05*x-.25*f;p.walk(T,1.8,.5) if f<=0 else p.pose((2.2,.6),(2.2,.6));p.arm[0].rotation_euler=p.arm[1].rotation_euler=(-1.5-.8*f,0,0);p.r.rotation_euler=(1.25*f,0,pi/2) ;p.r.location.z=.12*sin(pi*f);p.face('neutral' if f<=0 else 'shock',.4*(f>0));e.location=(-.10+.95*f,-.35*f,.5*sin(pi*f));e.rotation_euler=(0,0,pi/2);h.rotation_euler=(-.3*f,0,0);c(k,T)
    return u
def fault():
    dark();ground((.20,.24,.30));h=captain((0,0,0));light((0,-1.8,2.6),(0,0,.8),26,.3,(.8,.85,1));c=S_(((0,-2.8,1.6),(0,0,1.1)),((0,-3.6,2.0),(0,0,1.0)),38)
    def u(k,t,T): h.pose((.05,.06),(.05,.06),head=(.20,.02*sin(T),0));say(h,'K',T,'sad');h.look(0,-1);h.tear(T,.7);c(k,T)
    return u
def lad(x,y,z0,z1,p=None): m=mat('ladd',(.80,.45,.14),.7);[box((x+.24*d,y,(z0+z1)/2),(.07,.07,z1-z0),m,p,.01) for d in(-1,1)];[box((x,y,z0+.28+.34*i),(.46,.06,.06),m,p,.01) for i in range(int((z1-z0)/.34))]
def ladder1():
    dark();ground((.20,.24,.30));light((0,-2.2,2.),(0,0,1.),36,.4,(1,.75,.45));h=captain((0,0,0));e=emp((0,-.32,1.18),None,(0,pi/2,0));lad(0,0,-1.1,3.6,e);g=greg((-1.05,.5,0));c=S_(((.1,-4.2,1.3),(0,0,1.15)),((0,-3.9,1.3),(0,0,1.15)),37)
    def u(k,t,T): h.walk(T,1.6,.4);h.arm[0].rotation_euler=(-1.2,-.5,0);h.arm[1].rotation_euler=(-1.2,.5,0);e.location=(-1.3+1.2*k,-.36,.86+.03*sin(T*10));say(h,'K',T,'angry');x=k>.45;g.pose((2.2,-.3),(2.2,-.3)) if x else g.pose();g.face('shock' if x else 'neutral',0);c(k,T)
    return u
def sky(cl=((-1.5,4,-.3,1.),(1.6,5,1.2,1.1),(-2.2,8,3.,1.5),(2.6,9,4.6,1.6))): dark();[cloud(x,y,z,s,(.62,.62,.85)) for x,y,z,s in cl]
def ladder2():
    sky();lad(0,.4,-12,14);h=captain((0,.0,0),pi);light((0,-2.6,2.2),(0,0,1.),46,.5,(1,.80,.55));E=[cloud]and[emp((0,0,0)) for _ in()];gl=light((0,-1,9),(0,0,0),60,1.,(1,.85,.5));G=sph((0,14,17),2.4,mat('glw',(1,.86,.52),.7,emit=1.2),None,seg=30);c=S_(((.9,-3.6,-.6),(0,0,1.5)),((-.3,-4.2,-.3),(0,0,1.9)),38)
    def u(k,t,T): q=sin(T*2*pi*1.9);h.pose((2.4+.4*q,-.1),(2.4-.4*q,-.1),.3+.5*q,.3-.5*q,head=(-.25,0,0),z=.05*abs(q));h.r.location.z=-.4+.9*k;h.face();c(k,T)
    return u
def cloudfloor(): [sph((x,y,z),(a,b,q),mat('clf',(.62,.62,.88),.95),None,seg=30) for x,y,z,a,b,q in((0,.3,-.55,2.6,1.6,.60),(-1.5,-.2,-.40,.9,.8,.55),(1.5,-.1,-.42,1.,.8,.56),(-.5,-.7,-.50,.9,.7,.50),(.7,-.8,-.52,.9,.7,.50),(-1.9,1.2,-.2,.9,.8,.7),(1.9,1.3,-.2,.9,.8,.7))]
def cl_(cam,h_=(-1.0,-.5,.05),hrz=.75,m_=(.45,.55,.22),k_=.92,cap=True,hat=True): dark();cloudfloor();m=Moon(m_,k_,cap,40,-.22);h=captain(h_,hrz,hat=hat);light((-1.2,-2.4,1.7),(-.6,0,1.),24,.4,(1,.80,.6));return m,h,S_(*cam,38)
def found():
    dark();cloudfloor();m=Moon((.35,.9,.22),.92,True,40,-.15);fr=[sph((x,.05,z),(a,.45,b),mat('clf'),None,seg=30) for x,z,a,b in((.0,.75,.75,.55),(.85,.70,.75,.60),(.45,1.15,.62,.45))];h=captain((-.95,-.6,-.7),.9);lad(-.95,-.25,-4,.15);c=S_(((-.1,-5.0,1.5),(0,0,1.25)),((0,-4.5,1.5),(0,0,1.30)),37)
    def u(k,t,T): x=ease(k*1.6-.3);[setattr(o.location,'x',o.location.x) for o in fr];h.r.location.z=-.9+.95*ease(k*2);h.pose((1.2,.1),(1.2,.1),head=(-.05,0,-.3));say(h,'K',T,'neutral' if k<.4 else 'shock');h.look(.8);m.r.location.z=.10+.30*x;[setattr(a,'rotation_euler',(-.6,0,0)) for a in m.arm];m.face('sad',0,-1,-.4);c(k,T)
    return u
def tired():
    m,h,c=cl_((((.5,-3.2,1.6),(.42,0,1.55)),((.45,-2.8,1.6),(.42,0,1.58))),h_=(-5,0,0));[sph((.34*d,-.80,-.075),(.13,.05,.045),mat('bag',(.62,.42,.55),.8),m.h,seg=16) for d in(-1,1)]
    def u(k,t,T): m.face('sad' if k<.6 else 'sleep',0,0,-.8);m.h.rotation_euler=(.10*ease(k*2),.05*sin(T),0);[setattr(a,'rotation_euler',(-.1,0,0)) for a in m.arm];c(k,T)
    return u
def stares():
    m,h,c=cl_((((-.2,-5.3,1.5),(-.14,0,1.30)),((-.15,-4.7,1.5),(-.12,0,1.36))));[sph((.34*d,-.80,-.075),(.13,.05,.045),mat('bag',(.62,.42,.55),.8),m.h,seg=16) for d in(-1,1)]
    def u(k,t,T): m.h.rotation_euler=(.04,.05*sin(T*2),-.1);m.face('sad',tk('O',T),-.8,-.5);[setattr(a,'rotation_euler',(-.5-.3*sin(T*2.4+d),.15*d,0)) for d,a in zip((-1,1),m.arm)];h.pose((.1,.1),(.1,.1),head=(-.10,0,-.15));h.face('sad',0,h.idle(T));h.look(.8,.5);c(k,T)
    return u
def gavehat():
    m,h,c=cl_((((-.2,-5.6,1.7),(-.14,0,1.45)),((-.2,-5.1,1.7),(-.14,0,1.52))),cap=False,hat=False);import town as W_;e=emp((0,0,0));paperhat(e,mat('hatw',(.93,.92,.88),.8),mat('hatl',(.70,.70,.70),.8),mat('hatf',(.95,.22,.05),.6)) if 0 else None;H_=captain((0,0,-50));hh=mkhat(1.0)
    def u(k,t,T): x=ease(k*1.7-.3);a=Vector((-.95,-.55,1.62));b=Vector((.45,.50,2.40));p=a.lerp(b,x);p.z+=.45*sin(pi*x);hh.location=p;hh.scale=(1+1.4*x,)*3;h.pose((2.2*(1-ease(k*3-2)),-.1),(2.2*(1-ease(k*3-2)),-.1),head=(-.12,0,-.15));say(h,'K',T,'happy');h.look(.8,.7);m.face('open',0,-.7*(1-x),.6);m.h.rotation_euler=(-.05,0,-.1);c(k,T)
    return u
def mkhat(s=1.):
    e=emp((0,0,0));e.scale=(s,)*3;h=captain((0,0,0));q=[o for o in h.obj.get('hat',[])];z=h.r;h.pose();bpy.context.view_layer.update();inv=(h.h.matrix_world @ Matrix.Translation((0,0,.50))).inverted()
    for o in q: w=o.matrix_world.copy();o.parent=e;o.matrix_parent_inverse=Matrix();o.matrix_local=inv@w
    for r_ in h.r.children_recursive: r_.hide_render=True
    return e
def capped(cam,**k):
    m,h,c=cl_(cam,cap=False,hat=False,**k);hh=mkhat(1.75);hh.parent=m.h;hh.scale=(2.75,3.3,2.7);hh.location=(0,-.02,.80);return m,h,c,hh
def nobodysee():
    m,h,c,hh=capped((((-.2,-5.4,1.6),(-.12,0,1.50)),((-.15,-4.9,1.6),(-.12,0,1.52))))
    def u(k,t,T): x=ease(k*2-.6);hh.location=(0,-.10*x,.80-.62*x);m.face('open' if k<.5 else 'sleep',0,-.5,.8);h.pose((.2,.2),(1.4,-.1),head=(-.10,0,-.15));say(h,'K',T,'happy');h.look(.8,.6);c(k,T)
    return u
def smiles():
    m,h,c,hh=capped((((.45,-3.6,1.6),(.42,0,1.6)),((.45,-2.8,1.6),(.42,0,1.62))),h_=(-5,0,0));D=Dust((.45,.0,.4),50,(1.,.4,1.8),(1,.85,.45),7)
    def u(k,t,T): D(T,1);hh.location=(0,-.10,.16);m.face('open' if k<.45 else 'sleep',0,0,0);m.h.rotation_euler=(0,.06*sin(T*2.5),0);m.L.data.energy=30+45*ease(k*2);c(k,T)
    return u
def lookup():
    dark();ground((.20,.24,.30));town_();X=[folk(0,(-.75,.2,0)),grandpa((.72,.2,0))];h=captain((0,-.3,0));light((0,-2.2,1.6),(0,0,1.),36,.4,(1,.75,.45));c=S_(((0,-4.0,1.1),(0,0,1.25)),((0,-4.6,1.0),(0,0,1.9)),38)
    def u(k,t,T): q=.35*ease(k*2-.3);[(p.pose((.1,.1),(.1,.1),head=(-q,0,0)),p.face('neutral',0,p.idle(T)),p.look(0,1)) for p in X];h.pose((.1,.1),(1.2,.6+.6*ease(k*2)),head=(-.6*q,0,0));say(h,'K',T,'happy');h.look(0,.8);c(k,T)
    return u
def justsleep():
    dark();cloudfloor();m=Moon((0,.6,.45),1.0,False,40);hh=mkhat(1.);hh.parent=m.h;hh.scale=(2.7,3.2,2.6);hh.location=(0,-.08,.34);bl=box((0,.05,.62),(1.9,1.2,.75),mat('blk',(.90,.30,.12),.9),None,.2);z=zz((.95,.3,2.4));c=S_(((.3,-5.2,1.9),(0,0,1.35)),((0,-4.4,1.8),(0,0,1.45)),37)
    def u(k,t,T): m.breathe(T);m.face('sleep',.3*max(0,sin(T*2)));z(T);bl.scale=(1,1,1+.03*sin(T*2)) if 0 else bl.scale;c(k,T)
    return u
def goodnight():
    dark();cloudfloor();m=Moon((0,.6,.45),1.0,False,46);hh=mkhat(1.);hh.parent=m.h;hh.scale=(2.7,3.2,2.6);hh.location=(0,-.08,.42);bl=box((0,.05,.62),(1.9,1.2,.75),mat('blk',(.90,.30,.12),.9),None,.2);c=S_(((0,-3.6,1.9),(0,0,1.75)),((0,-3.0,1.9),(0,0,1.82)),37)
    def u(k,t,T): m.face('one' if k<.75 else 'sleep',tk('O',T),0,0);m.h.rotation_euler=(0,.05*sin(T*2),0);c(k,T)
    return u
def close_():
    dark();ground((.20,.24,.30));w=Win(0,False,(.30,.42,.85),False);h=captain((0,.62,.32),0);light((0,1.5,2.4),(0,.6,1.5),40,.4,(1,.75,.4));light((0,-1.4,2.2),(0,.4,1.4),26,.5,(1,.85,.6));box((0,2.2,1.6),(6,.1,5),mat('inw',(.95,.62,.30),.9,emit=.25),None,0);c=S_(((0,-2.8,1.5),(0,0,1.6)),((0,-3.4,1.5),(0,0,1.55)),38)
    def u(k,t,T): x=1-ease(k*2.4-1.2);w(x);h.pose((1.6,.9*x),(1.6 if k>.4 else 1.9,.9*x if k>.4 else -.55),head=(-.03,0,0));say(h,'K',T,'happy');c(k,T)
    return u
# ---- meme guests
import memes as MM
m_skib=lambda:MM.bowlshot('night')
