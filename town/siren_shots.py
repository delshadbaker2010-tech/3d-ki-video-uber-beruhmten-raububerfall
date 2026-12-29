"""shots of "siren". Every shot sets its own scene and camera and returns u(k,t,T)"""
from w2 import *
from forget_shots import ENV,tk,S_,FOCUS
import json
KEEP=STILL=()
SH=[(0,0,'open_'),(0,3,'horns'),(0,7,'freeze'),(1,0,'clock1'),(1,2,'nowalk'),(1,4,'notalk'),(1,6,'nosneeze'),(2,0,'comes'),(2,6,'eyes'),(3,0,'bob'),(3,5,'shoes'),(4,0,'hop'),(4,5,'horns2'),(5,0,'oneleg'),(5,6,'soup'),(5,10,'toilet'),(6,0,'toilet2'),(7,0,'boom'),(8,0,'infront'),(9,0,'fly1'),(9,4,'fly2'),(10,0,'shaking'),(10,6,'nobreath'),(11,0,'clock2'),(11,2,'almost'),(12,0,'ball'),(12,6,'rosie_'),(13,0,'myball'),(14,0,'turned'),(14,5,'sawher'),(15,0,'sixyears'),(15,6,'dumbest'),(16,0,'hey'),(17,0,'run1'),(17,3,'run2'),(18,0,'outrun'),(19,0,'hand'),(20,0,'lifted'),(20,4,'higher'),(20,8,'whisper'),(21,0,'tag'),(22,0,'what'),(23,0,'ate'),(23,4,'kid'),(23,8,'play'),(24,0,'bobwin'),(25,0,'evening'),(26,0,'morning'),(26,7,'points'),(27,0,'brother'),(27,6,'monster'),(28,0,'again'),(28,5,'empty'),(29,0,'dontmove')]
G=8.4                                                     # size of the giant
RY=9.5                                                    # road centre is x=0; the story happens around y=2..10
def say(p,w,T,mood='happy',eyes=None): p.face(mood,tk(w,T),1 if mood in('shock',) else p.idle(T,0),eyes)
def giant(loc=(0,30,0),rz=0,s=G,cap=True):
    g=P2(loc,rz,s,skin=(.44,.56,.66),top=(.30,.23,.18),stripe=(.42,.33,.24),sleeve=(.44,.56,.66),pants=(.20,.25,.33),shoes=(.44,.56,.66),hair=(.20,.32,.14),cut='mess',girl=False,freckles=True)
    for d in(-1,1): m=mat('geye',(1,.86,.25),.4,emit=2.2);e=sph((0,.004,0),(.062,.012,.078),m,g.eye[(d+1)//2],seg=22)
    if cap:                                               # a little propeller cap: a hint nobody notices at first
        c=emp((0,0,.62),g.h);r=mat('cpr',(.90,.14,.10),.6);y=mat('cpy',(1,.78,.10),.6);b=mat('cpb',(.10,.38,.85),.6);sph((0,.02,0),(.33,.31,.24),r,c,seg=24);box((0,-.30,-.02),(.38,.24,.05),b,c,.02);cyl((0,.02,.27),.025,.12,y,c);g.prop=emp((0,.02,.33),c);[box((.15*d,0,0),(.28,.09,.02),y if d>0 else b,g.prop,.008,(.3*d,0,0)) for d in(-1,1)]
    g.stomp=lambda T,v=.55,a=.42:(g.pose((.5*a*sin(T*2*pi*v),.12),(-.5*a*sin(T*2*pi*v),.12),-a*sin(T*2*pi*v),a*sin(T*2*pi*v),(.05,0,.05*sin(T*2*pi*v)),(0,.05*sin(T*2*pi*v),0),.03*abs(cos(T*2*pi*v))))
    return g
def gface(g,m='neutral',talk=0,lid=1,x=0,z=0): g.face(m,talk,lid);g.look(x*1.6,z);g.prop.rotation_euler[2]+=.35
def quake(t,at,a=1.):
    """shaking of the camera after heavy steps"""
    return a*sum(math.exp(-(t-q)*7)*sin((t-q)*46) for q in at if t>=q)
def shk(q): lib.S.camera.location.z+=.06*q;lib.S.camera.rotation_euler.rotate_axis('X',.010*q)
def W(mood,**k): return Street(mood,**dict(dict(cars=False,bunt=mood!='red'),**k))
FP=((.9,-.5),(-.25,.8),(.6,.4),(1.6,-.3),(.2,.25),(.5,-.2))
def crowd(L,frozen=True,dz=.0):
    X=[]
    for j,(i,x,y,r) in enumerate(L):
        p=one_(i,(x,y,.08 if abs(x)>3 else 0),r);X.append(p);a,b=FP[j%6]
        if frozen: p.pose((a,.15),(b,.15+.3*(j%2)),.45*(-1)**j,-.45*(-1)**j,(0,0,.2*sin(j*3)),(.05,0,0));p.face('shock',0)
    return X
HORN={}
def horn(x,y,z=0,h=5.2,rz=0):
    e=emp((x,y,z),None,(0,0,rz));m=mat('hp',(.10,.12,.15),.5);r=mat('hr',(.90,.07,.05),.4);cyl((0,0,h/2),.09,h,m,e,v=14)
    for a in(0,pi): q=emp((0,0,h),e,(0,0,a));cyl((0,-.62,.0),.16,.9,r,q,(pi/2,0,0),28,.50);cyl((0,-1.08,0),.42,.02,mat('hin',(.12,.02,.02),.8),q,(pi/2,0,0),28);cyl((0,-.10,0),.24,.35,m,q,(pi/2,0,0),24)
    l=sph((0,0,h+.42),(.20,.20,.26),mat('hl',(1,.10,.05),.3,emit=1.),e,seg=20);box((0,0,h+.2),(.34,.34,.12),m,e,.03);return mat('hl')
def blink(T): emis(mat('hl'),9 if (T*2.6)%1<.5 else .6)
def hero_(loc=(0,0,0),rz=0): return hero(loc,rz)
def bobp(loc,rz=0,shoes=True): return P2(loc,rz,1.02,skin=(.92,.64,.47),top=(.55,.24,.62),pants=(.30,.33,.40),shoes=(.95,.52,.06) if shoes else (.92,.64,.47),hair=(.10,.06,.04),cut='mop',hat='cap')
def rosie(loc,rz=0): return rosa(loc,rz,scale_=1) if 0 else P2(loc,rz,.72,skin=(.48,.25,.14),top=(1,.42,.62),skirt=(1,.42,.62),pants=(.48,.25,.14),shoes=(.98,.95,.95),hair=(.04,.025,.02),cut='pony',girl=True)
def bball(r=.30):
    o=emp();sph((0,0,0),r,mat('bb1',(.95,.10,.12),.35),o,seg=30);tor((0,0,0),r*.99,.035,mat('ktwb',(.95,.95,.92),.5),o);tor((0,0,0),r*.99,.035,mat('ktwb'),o,(pi/2,0,0));return o
OLEG=dict(la=(.25,1.15),ra=(.25,1.15))
def leg1(p,T=0,w=0): p.pose((.25+w*sin(T*17)*.05,1.2+w*.10*sin(T*13)),(.25,1.2-w*.10*sin(T*13)),1.15,0,(0,.03*w*sin(T*21),0),(0,.05+.02*w*sin(T*15),0));p.b.rotation_euler=(0,.03+.012*w*sin(T*27),0)
# ---------------------------------------------------------------- 0
def open_():
    s=W('day',cars=True,people=10);s.cars[2][0].hide_render=True;X=crowd(((0,-1.7,-13,0),(4,1.6,-10,0)));h=hero((0,-14.5,0));c=S_(((-1.5,-34,15),(0,20,5)),((.4,-20,2.3),(0,6,4.2)),24,eas=False)
    def u(k,t,T): s(T);[(p.pose((.2,1.6+.6*sin(T*9+i)),(.2,.2)),p.face('happy',0,1)) for i,p in enumerate(X)];h.pose((.2,.15),(.2,2.5+.3*sin(T*11)));h.face('joy',0,1);c(ease(k),T)
    return u
def horns():
    s=W('day');horn(1.2,-8,h=5.2,rz=.5);c=S_(((-1.2,-13.6,1.2),(.9,-6,5.2)),((-.6,-12.4,1.8),(1.1,-7,5.5)),30)
    def u(k,t,T): s(T);blink(T);c(k,T);lib.S.camera.rotation_euler.rotate_axis('Z',.10*sin(T*24)*.12)
    return u
def freeze():
    s=W('red');X=crowd(((0,-1.6,-3.5,.3),(1,1.8,-2.5,-.4),(2,-2.4,.5,.9),(3,2.5,1.2,-1.2),(4,.6,2.6,.2),(6,-4.3,-1,0),(7,4.4,-3,3.1),(5,-.9,5,0)));h=hero((0,-5.2,0));h.pose((1.1,.1),(-.6,.2),.6,-.5,(0,0,-.25),(.1,0,0));h.face('shock',0);horn(3.4,-1.5,.1);c=S_(((0,-13.5,3.0),(0,0,3.6)),((0,-10.6,1.8),(0,0,3.1)),24)
    def u(k,t,T): blink(T);h.look(sin(T*5)*1.2);c(k,T)
    return u
# ---------------------------------------------------------------- 1
def clock1():
    s=W('red');c=S_(((0,40,9),(0,58,13.5)),((0,43,10),(0,58,13.7)),32)
    def u(k,t,T): s.hands[1].rotation_euler[1]=.105*int(T*4);s.hands[0].rotation_euler[1]=-1.2;c(k,T)
    return u
def nowalk():
    s=W('red');X=crowd(((0,-1.3,-2,1.57),(3,.7,-1.6,1.57),(7,2.6,-1.2,1.57)));c=S_(((-1.6,-6.6,.5),(.2,0,1.5)),((-.6,-6.2,.5),(.4,0,1.5)),26)
    def u(k,t,T): c(k,T)
    return u
def notalk():
    s=W('red');a,b=crowd(((5,-.75,0,.95),(6,.75,0,-.95)));a.pose((1.4,.3),(.3,.1));b.pose((.3,.1),(.4,.9));a.face('shock',.8);b.face('shock',.8);c=S_(((0,-4.8,1.35),(0,0,1.65)),((0,-3.9,1.3),(0,0,1.55)),27)
    def u(k,t,T): x=1.6*sin(T*4);a.look(x);b.look(-x);c(k,T)
    return u
def nosneeze():
    s=W('red');p=one_(4,(0,0,0),.1);D=sph((0,0,0),.05,mat('snot',(.55,.85,.25),.2),p.f,seg=14);c=S_(((.2,-4.4,1.2),(0,0,1.6)),((.05,-2.2,1.5),(0,0,1.62)),28)
    def u(k,t,T): q=ease(k);p.pose((1.2,.9),(1.2,.9),head=(-.35*q,0,0),lean=(-.12*q,0,0),z=0);p.face('shock',.25+.5*q,1,'shut');D.location=(.0,-.05,-.06);D.scale=(.05+.09*q*abs(sin(T*3)),)*3;c(k,T);lib.S.camera.location.x+=.012*q*sin(T*50)
    return u
# ---------------------------------------------------------------- 2
def comes():
    s=W('red',park=False);g=giant((0,40,0));X=crowd(((0,-1.6,-3.5,2.6),(1,1.6,-2.5,3.6),(6,-4.3,-1,3.1),(7,4.4,-3,3.1)));c=S_(((.4,-9,1.0),(0,20,7.5)),((.2,-8,.8),(0,20,8.6)),25)
    def u(k,t,T): g.r.location.y=40-13*k;g.stomp(t+.2,.75);gface(g,'angry',0,1,sin(T*3));c(k,T);shk(quake(t,(.15,.8,1.45),1.4))
    return u
def eyes():
    s=W('red');g=giant((0,20,0));c=S_(((0,1.5,10.5),(0,20,14.3)),((0,5.5,12.2),(0,20,14.4)),27)
    def u(k,t,T): x=1.9*sin(T*4.2);g.pose((.2,.15),(.2,.15),head=(.12,0,.22*sin(T*4.2-.6)),lean=(.12,0,0));gface(g,'angry',0,1,x);c(k,T)
    return u
# ---------------------------------------------------------------- 3
def bob():
    s=W('red');g=giant((0,24,0));b=bobp((0,-1,0));c=S_(((.7,-6.3,.7),(0,2,3.1)),((.5,-5.2,.7),(0,2,2.9)),25)
    def u(k,t,T): q=ease((k-.25)/.2);b.pose((.15,.15),(.15,.15));b.arm[1].rotation_euler=(-.15-1.95*q,0,-.92*q);b.arm[1].location.x=.468-.06*q;b.h.rotation_euler=(.03*q*sin(T*30),0,0);b.face('neutral',0,1,'shut' if k>.45 and k<.8 else 'open');b.look(0,.5);g.pose((.2,.15),(.2,.15),head=(.45*ease((k-.55)/.3),0,0),lean=(.16*ease((k-.55)/.3),0,0));gface(g,'angry',0,1,0,-1);c(k,T)
    return u
def shoes():
    s=W('red');m=mat('bsh',(.95,.52,.06),.45);[(box((.20*d,-1,.13),(.32,.48,.22),m,None,.05,(0,0,.12*d)),box((.20*d,-1.02,.03),(.33,.50,.06),mat('ktwb',(.95,.95,.92),.5),None,.02,(0,0,.12*d)),box((.20*d,-.92,.245),(.20,.22,.02),mat('shn',(.05,.04,.05),.9),None,.01,(0,0,.12*d))) for d in(-1,1)];D=Dust((0,-1,.1),50,(.35,.3,1.6),(.80,.72,.70),4);cp=emp((0,0,0));q=box((0,0,0),(.6,.5,.14),mat('bcap',(.75,.10,.05),.6),cp,.05);box((0,-.32,-.05),(.45,.22,.05),mat('bcap'),cp,.02);c=S_(((0,-4.2,1.7),(0,1.5,1.0)),((0,-3.0,1.2),(0,1.5,.95)),27)
    def u(k,t,T): f=min(1,t/.75);cp.location=(.55+.12*sin(t*6),-1.2,2.6-2.5*f);cp.rotation_euler=(.3*sin(t*5),.3*sin(t*7),t);D(T*1.2,(1-k)*2.);c(k,T)
    return u
# ---------------------------------------------------------------- 4, 5, 6
def hop():
    s=W('day',cars=False,people=6);[setattr(p.r,'hide_render',False) for p,_,_ in s.walk];h=hero((-1.8,-1,0),1.0);ic=emp((0,-.05,-.62),h.arm[1]);cyl((0,-.18,0),.012,.24,mat('cone',(.80,.50,.20),.8),ic,(pi/2,0,0),14,.075);sph((0,-.34,0),.11,mat('ice',(1,.55,.70),.5),ic,seg=18);c=S_(((-.2,-7.4,1.4),(-.6,3,2.7)),((.3,-6.2,1.2),(.1,3,2.6)),25)
    def u(k,t,T): s(T);n=3;q=min(.999,k*1.05)*n;i=int(q);f=q-i;x=-1.8+.70*(i+ease(f));h.r.location=(x,-1,.55*sin(pi*f));h.pose((.3,1.1),(1.5,.2),1.1 if i%2==0 else 0,0 if i%2==0 else 1.1,(0,.1*sin(T*8),0));h.face('joy',0,1);c(k,T)
    return u
def horns2():
    s=W('red');horn(.4,-8,h=5.2,rz=-.5);c=S_(((.9,-12.6,2.2),(.4,-7,5.2)),((.7,-10.6,4.2),(.4,-8,5.35)),27)
    def u(k,t,T): blink(T);c(k,T);lib.S.camera.rotation_euler.rotate_axis('Z',.16*(k-.5))
    return u
def oneleg():
    s=W('red');X=crowd(((0,-2.4,2,.3),(3,2.6,3,-1.2),(7,4.4,0,3.1),(6,-4.3,3,0)));h=hero((0,-1,0));c=S_(((.2,-7.6,2.3),(0,2,3.0)),((-.1,-4.9,1.0),(0,1,1.9)),25)
    def u(k,t,T): leg1(h,T,.7);h.face('shock',0);h.look(sin(T*4));c(k,T)
    return u
def soup():
    s=W('red');g=gramps((.1,-.6,0),-.12);g.sit((1.25,.0),(2.0,-.25));g.r.location.z=.0;e=emp((0,-1.25,0),None);cyl((0,0,.36),.05,.72,mat('lp2',(.03,.05,.07),.4),e);cyl((0,0,.72),.46,.05,mat('ctb',(.95,.95,.92),.5),e);b=lathe([(.10,0),(.20,.05),(.24,.13),(.22,.13),(.18,.07)],mat('bwl',(.20,.45,.85),.3),e,24,True,1,(0,.05,.75));cyl((0,.05,.855),.20,.01,mat('sou',(.95,.42,.08),.2),e)
    box((.1,-.45,.30),(.6,.55,.08),mat('chs',(.55,.28,.12),.7),None,.02);dr=[sph((0,0,0),.03,mat('sou'),None,seg=12) for _ in range(6)];c=S_(((.7,-5.6,1.5),(0,-.5,1.6)),((.35,-4.3,1.4),(0,-.5,1.35)),28)
    def u(k,t,T):
        g.face('shock',.3);g.look(sin(T*4));p=Vector((-.02,-1.18,1.0))
        for i,o in enumerate(dr): f=(T*1.3+i/6)%1;o.location=p+Vector((.02*sin(i*4),0,-.32*f*f));o.scale=(.035*(1-.4*f),)*3
        c(k,T)
    return u
def loo(op=0.):
    e=emp((-1.2,0,0));m=mat('loo',(.08,.42,.80),.5);w=mat('ktwb',(.95,.95,.92),.5);i_=mat('lin',(.45,.62,.82),.8)
    box((0,.62,1.2),(1.5,.08,2.4),i_,e,.02);[box((.74*d,0,1.2),(.08,1.3,2.4),m,e,.02) for d in(-1,1)];box((0,0,2.46),(1.66,1.5,.14),w,e,.04);box((0,0,.06),(1.5,1.3,.12),w,e,.02);box((0,-.66,2.28),(1.5,.08,.26),m,e,.02);word('WC',(0,-.72,2.28),.22,w,e);cyl((0,.30,.36),.28,.5,w,e,v=24)
    d=emp((-.70,-.66,0),e);box((.70,0,1.12),(1.36,.07,2.0),m,d,.02);cyl((.70,-.05,1.65),.13,.03,w,d,(pi/2,0,0),24);sph((1.22,-.06,1.1),.05,w,d,seg=12);return e,d
def gloo(e): g=gregg((-1.2,.15,.10));g.sit((1.1,.1),(1.1,.1));r=box((0,-.02,-.62),(.36,.012,.42),mat('news',(.92,.90,.82),.9),g.arm[0],.0);return g
def toilet():
    s=W('red');e,d=loo();g=gloo(e);c=S_(((-.6,-5.6,1.3),(-1.0,0,1.7)),((-.9,-4.6,1.2),(-1.1,0,1.5)),27)
    def u(k,t,T): d.rotation_euler[2]=-1.9*ease((k-.15)/.6);g.face('shock',0);g.look(sin(T*3));c(k,T)
    return u
def toilet2():
    s=W('red');e,d=loo();d.rotation_euler[2]=-1.9;g=gloo(e);c=S_(((-1.1,-3.7,1.25),(-1.2,0,1.32)),((-1.15,-3.0,1.25),(-1.2,0,1.30)),27)
    def u(k,t,T): say(g,'R',T,'angry');g.h.rotation_euler=(0,.05*sin(T*30),0);c(k,T)
    return u
# ---------------------------------------------------------------- 7..11
def boom():
    s=W('red',park=False);g=giant((0,34,0));h=hero((-.9,-2,0));CR=[put(s.CM[i],x,y,0,r) for i,(x,y,r) in enumerate(((2.1,2,0),(-2.2,8,pi),(2.1,9,0)))];X=crowd(((3,3.9,-1,0),(7,-4.2,2,0)));c=S_(((.5,-6.8,.45),(0,6,4.6)),((.3,-6.4,.45),(0,6,5.4)),24);J=json.load(open(D+'/out/siren/time.json'))['lines'][7];at=[w[1]-J['t0']+.10 for w in J['w']]
    def u(k,t,T):
        i=sum(t>=a for a in at);f=0 if i==0 else ease(min(1,(t-at[i-1])/.35));n=i-1+f if i else 0;g.r.location.y=34-4.6*n;d=1 if i%2 else -1;q=sin(pi*min(1,(t-(at[i-1] if i else 0))/.6));g.pose((.3*d,.15),(-.3*d,.15),-.40*d,.40*d,(.12,0,0),(0,.05*d,0));gface(g,'angry',0,1,sin(T*3));leg1(h,T,.8);h.face('shock',0);h.r.rotation_euler[2]=.35
        b=quake(t,at,1.);j=sum(max(0,sin(pi*min(1,(t-a)/.30)))*.30 for a in at if a<=t<a+.30)
        for o in CR: o.location.z=j;o.rotation_euler[0]=.10*j
        for p in X: p.b.location.z=.4*j
        h.b.location.z=.3*j;c(k,T);shk(b*2.2)
    return u
def infront():
    s=W('red',park=False);g=giant((0,11.5,0));h=hero((0,-1,0),pi);X=crowd(((2,-4.2,3,0),(5,4.2,2,0)));c=S_(((.9,-4.6,.6),(0,6,4.6)),((.5,-5.2,.5),(0,7,8.6)),24)
    def u(k,t,T): leg1(h,T,1.);g.pose((.15,.2),(.15,.2),head=(.42,0,0),lean=(.10,0,0));gface(g,'angry',0,1,.5*sin(T*2),-1);c(ease(k*1.3),T);shk(quake(t,(.05,.35),1.6))
    return u
def fly_():
    e=emp();sph((0,0,0),(.035,.05,.03),mat('flb',(.05,.05,.07),.3),e,seg=14);[sph((.026*d,-.045,.012),.020,mat('fle',(.75,.08,.06),.3),e,seg=12) for d in(-1,1)];w=[sph((.05*d,.02,.03),(.05,.028,.006),mat('flw',(.80,.90,1),.2),e,seg=12) for d in(-1,1)];return e,w
def fly1():
    s=W('red',park=False);g=giant((0,16,0));g.pose((.2,.2),(.2,.2),head=(.3,0,0));gface(g,'angry',0,1,0,-1);h=hero((0,-1,0));e,w=fly_();c=S_(((.35,-4.2,1.25),(0,0,1.75)),((.12,-3.1,1.5),(0,0,1.72)),28);N_=Vector((0,-1.30,1.45))
    def u(k,t,T):
        leg1(h,T,.7);q=ease(k*1.05);r=1.0*(1-q);e.location=N_+Vector((r*cos(t*7),-.10*r,r*.7*sin(t*9)+.02));e.scale=(1.3,)*3
        for i,o in enumerate(w): o.rotation_euler[1]=(1,-1)[i]*.8*sin(T*90)
        h.face('shock',0);h.look(max(-1.5,min(1.5,2.4*r*cos(t*7))),r*sin(t*9));c(k,T)
    return u
def fly2():
    s=W('red',park=False);h=hero((0,-1,0));e,w=fly_();e.scale=(1.3,)*3;c=S_(((.10,-2.75,1.52),(0,0,1.54)),((.03,-2.35,1.52),(0,0,1.54)),30)
    def u(k,t,T):
        leg1(h,T,.6);e.location=(.012*sin(T*5),-1.315,1.45);[setattr(o,'rotation_euler',(0,(1,-1)[i]*.3*sin(T*60),0)) for i,o in enumerate(w)]
        h.face('shock',0,big=1.1);[setattr(h.eye[i],'location',(.135*(-1,1)[i]+(.030,-.030)[i],0,.020)) for i in(0,1)];c(k,T)
    return u
def shaking():
    s=W('red',park=False);g=giant((0,14,0));h=hero((0,-1,0));c=S_(((.9,-3.6,.35),(0,0,1.0)),((.5,-3.9,.30),(0,3,2.6)),25)
    def u(k,t,T): leg1(h,T,2.6);h.leg[1].rotation_euler=(.05*sin(T*47),.04*sin(T*53),0);h.face('shock',0);g.pose((.2,.2),(.2,.2),head=(.4,0,.25*sin(T*1.5)));gface(g,'angry',0,1,sin(T*2),-1);c(k,T)
    return u
def nobreath():
    s=W('red');X=crowd(((0,-1.5,0,.2),(1,-.05,.4,0),(6,1.4,0,-.2)));M_=[]
    for p in X: p.pose((.1,.25),(.1,.25));m=next(iter([p.mats['head','k']]));M_.append((m,tuple(bs(m)['Base Color'].default_value)))
    c=S_(((0,-5.6,1.3),(0,0,1.75)),((0,-4.4,1.3),(0,0,1.65)),27)
    def u(k,t,T):
        for i,(p,(m,c0)) in enumerate(zip(X,M_)): q=ease(k*1.2);bs(m)['Base Color'].default_value=(lerp(c0[0],.35,q*.8),lerp(c0[1],.42,q*.8),lerp(c0[2],.95,q*.8),1);p.h.scale=(P2.HK*(1+.12*q),P2.HK*(1+.12*q),P2.HK);p.face('neutral',0,1,'open',1.05+.25*q);p.look(sin(T*4+i))
        c(k,T)
    return u
def clock2():
    s=W('red');c=S_(((1.5,45,11),(0,58,13.8)),((.6,49,12.4),(0,58,13.9)),32)
    def u(k,t,T): s.hands[1].rotation_euler[1]=-1.05+.105*int(T*4%10);c(k,T)
    return u
def almost():
    s=W('red',park=False);g=giant((0,13,0),pi);h=hero((-.6,-1,0));X=crowd(((4,1.7,1,0),(2,-3.9,2,.4)));c=S_(((.4,-6.4,.8),(0,6,5.0)),((.3,-6.0,.8),(0,6,5.2)),24)
    def u(k,t,T): g.r.location.y=13+5*k;g.stomp(t,.7);leg1(h,T,.8);h.face('happy' if k>.4 else 'shock',0);c(k,T);shk(quake(t,(.1,.75),1.))
    return u
# ---------------------------------------------------------------- 12..15
def ball():
    s=W('red',park=False);g=giant((0,24,0),pi);b=bball();h=hero((.9,3.2,0));leg1(h);h.face('shock',0);c=S_(((-1.3,-4.4,.35),(.3,4,2.6)),((-.5,-4.2,.35),(.2,4,2.8)),25)
    def u(k,t,T): x=-3.4+4.2*k;f=(t*1.9)%1;b.location=(x,-1.2,.30+.5*(1-k*.7)*4*f*(1-f));b.rotation_euler=(0,x*3,0);h.look(-1.5+2*k,-1);g.pose((.2,.2),(.2,.2));c(k,T)
    return u
def rosie_():
    s=W('red',park=False);g=giant((0,26,0),pi);b=bball();r=rosie((-4.,-.8,0),pi/2);h=hero((1.6,3.6,0));leg1(h);c=S_(((-1.7,-6.2,.8),(-.6,4,3.2)),((-.6,-5.6,.8),(-.1,4,3.4)),25)
    def u(k,t,T): x=-4.4+4.3*k;r.r.location.x=x;run(r,T,3.2,.8);r.pose((1.7,.2),(1.7,.2),1.*sin(T*20),-1.*sin(T*20),z=.09*abs(cos(T*20)));r.face('joy',0,1,'open');b.location=(x+1.4,-1.1,.30+.10*abs(sin(t*8)));b.rotation_euler=(0,x*3,0);h.face('shock',0);h.look(-1.5);c(k,T)
    return u
rosie__=rosie_
def myball():
    s=W('red',park=False);g=giant((0,20,0),pi);r=rosie((0,-1,0));b=bball();c=S_(((.2,-4.3,.75),(0,2,2.2)),((.1,-3.9,.75),(0,2,2.3)),26)
    def u(k,t,T): q=back(t/.3);r.pose((1.35*q,.0),(1.35*q,.0),z=.10*abs(sin(T*9)));b.location=(0,-1.52,.62+.10*abs(sin(T*9)));b.scale=(.8,)*3;say(r,'T',T,'joy','open');g.pose((.2,.2),(.2,.2));c(k,T)
    return u
def turned():
    s=W('red',park=False);g=giant((0,21,0),pi);r=rosie((-.6,0,0),pi);b=bball();b.location=(-.6,-.55,.3);c=S_(((.8,-5.2,.7),(0,8,6.0)),((.7,-4.8,.7),(0,8,7.4)),25)
    def u(k,t,T): q=ease((k-.2)/.55);g.r.rotation_euler[2]=pi-.7*q;g.pose((.2,.2),(.2,.2),head=(.10*q,0,-2.1*q));gface(g,'angry',0,1,0,-1);c(k,T)
    return u
def sawher():
    s=W('red',park=False);g=giant((0,13.5,0));r=rosie((0,.5,0),pi);b=bball();b.location=(.7,.2,.3);c=S_(((.8,-4.0,.55),(0,6,5.0)),((.6,-3.4,.6),(0,6,6.4)),24)
    def u(k,t,T): g.pose((.35,.25),(.35,.25),head=(.50,0,0),lean=(.10+.12*k,0,0));gface(g,'angry',0,1,0,-1);r.pose((.1,.1),(.1,.1),head=(-.35,0,0));c(k,T)
    return u
def sixyears():
    s=W('red',park=False);r=rosie((0,0,0));b=bball();c=S_(((.4,-1.6,6.6),(0,.1,.6)),((.2,-1.0,5.4),(0,.1,.8)),30);sh=box((0,3,14),(9,7,.5),mat('hp',(.10,.12,.15),.5),None,0);sh.visible_camera=False
    def u(k,t,T): r.pose((1.2,.1),(1.2,.1),head=(-.95,0,0));b.location=(0,-.5,.62);b.scale=(.8,)*3;r.face('shock',0,1,'open',1.15);sh.location.y=3-3*k;c(k,T)
    return u
def dumbest():
    s=W('red',park=False);X=crowd(((2,-2.2,2.5,.3),(5,2.4,3,-.3)));h=hero((0,-1,0));c=S_(((.6,-6.2,1.1),(0,1,2.2)),((.15,-3.6,1.35),(0,0,1.7)),27)
    def u(k,t,T): q=ease((k-.45)/.2);leg1(h,T,1.-q);
    def u(k,t,T):
        q=ease((k-.40)/.15)
        if q<.5: leg1(h,T,.8);h.face('shock',0)
        else: h.b.rotation_euler=(0,0,0);h.pose((.35,.25),(.35,.25),head=(.06,0,.0));h.face('angry',0,1)
        h.look(-1.4 if k<.7 else 0,0);c(k,T)
    return u
# ---------------------------------------------------------------- 16..19
def hey():
    s=W('red',park=False);g=giant((0,17,0));h=hero((0,-1,0),pi);r=rosie((-2.6,3,0),2.6);r.face('shock',0);c=S_(((1.3,-5.4,.6),(0,5,3.9)),((.9,-5.0,.6),(0,5,5.0)),24)
    def u(k,t,T): f=abs(sin(T*9));h.pose((.1,2.6+.4*sin(T*19)),(.1,2.6-.4*sin(T*19)),.3*f,.3*f,z=.42*f);q=ease((k-.45)/.4);g.pose((.2,.2),(.2,.2),head=(.45*q,0,.8*(1-q)));gface(g,'angry',0,1,0,-1);c(k,T)
    return u
def run1():
    s=W('red',park=False);g=giant((0,18,0));h=hero((0,0,0));c0=S_(((.5,-4.6,.7),(0,6,4.0)),((.3,-5.0,.6),(0,6,4.6)),24)
    def u(k,t,T): y=6-9*t;h.r.location.y=y;run(h,T,3.4,1.);h.face('shock',.8);g.r.location.y=y+15;g.stomp(t,1.05,.5);g.t.rotation_euler=(.22,0,0);g.arm[1].rotation_euler=(-1.2,-.2,0);gface(g,'angry',0,1,0,-1);c0(k,T);lib.S.camera.location.y+=y;shk(quake(t,(.2,.68,1.15),1.6))
    return u
def run2():
    s=W('red',park=False);g=giant((0,18,0));h=hero((0,0,0));c0=S_(((-2.6,-3.6,.6),(.2,2.4,3.0)),((-2.2,-4.8,.5),(.2,2.4,3.4)),24)
    def u(k,t,T): y=30-9*t;h.r.location.y=y;run(h,T,3.6,1.15);h.face('shock',.5+.5*abs(sin(T*12)));g.r.location.y=y+12.5;g.stomp(t+.2,1.05,.5);g.t.rotation_euler=(.25,0,0);g.arm[0].rotation_euler=(-1.3,.2,0);gface(g,'angry',0,1,0,-1);c0(k,T);lib.S.camera.location.y+=y;shk(quake(t,(.1,.55,1.),1.8))
    return u
def outrun():
    s=W('red',park=False);g=giant((0,18,0));h=hero((0,0,0));c0=S_(((0,-3,23),(0,3.5,0)),((0,-2,19),(0,3.2,0)),26)
    def u(k,t,T): y=0-7*t;h.r.location.y=y;run(h,T,3.4,1.);g.r.location.y=y+13-2*k;g.pose((1.9*ease(k*1.3),.1),(.2,.2),.4*sin(t*6),-.4*sin(t*6),(.4,0,0),(.55*ease(k),0,0));gface(g,'angry');c0(k,T);lib.S.camera.location.y+=y;shk(quake(t,(.25,.9),1.6))
    return u
def ghand(e):
    """open hand of the giant: palm down, fingers like bricks"""
    m=mat('gha',(.44,.56,.66),.55);n=mat('ghn',(.70,.78,.82),.4);box((0,0,0),(2.5,2.4,.9),m,e,.25);[box((-.90+.60*i,-1.9,-.05),(.52,1.7,.62),m,e,.18) for i in range(4)];[box((-.90+.60*i,-2.66,.25),(.36,.30,.12),n,e,.05) for i in range(4)];box((1.55,-.5,-.05),(.55,1.6,.6),m,e,.18,(0,0,-.6));box((0,3.2,.2),(2.0,4.6,1.4),m,e,.25)
def hand():
    s=W('red',park=False);h=hero((0,0,0));e=emp((0,1,9));ghand(e);bk=box((0,-6,3),(30,.1,30),mat('blk',(0,0,0),1.),None,0);bk.hide_render=True;c=S_(((.5,-4.6,.5),(0,.6,3.2)),((.3,-4.0,.4),(0,.6,1.7)),24)
    def u(k,t,T):
        q=min(1,(k/.62))**2.2;e.location=(0,.9,8.5-7.0*q);h.pose((.6,2.0),(.6,2.0),.3,-.2,(-.5,0,0),(-.15,0,0),0,.25*ease((k-.45)/.15));h.face('shock',.9);c(k,T)
        if k>.62: bk.hide_render=False;bk.location=Vector(lib.S.camera.location)+Vector((0,.5,0));bk.rotation_euler=(0,0,0)
        else: bk.hide_render=True
    return u
# ---------------------------------------------------------------- 20..25
def palm(): e=emp((0,0,0));ghand(e);return e
def lifted():
    s=W('dusk',park=False);e=palm();h=hero((0,0,0));h.r.parent=e;h.r.location=(0,-.5,.45);c=S_(((1.5,-9.5,6.0),(0,2,7.6)),((.9,-8.6,11.),(0,2,12.4)),25)
    def u(k,t,T): z=3+9.5*ease(k);e.location=(0,0,z);e.rotation_euler=(.03*sin(T*3),.04*sin(T*2.2),0);h.sit((.3,1.),(.3,1.));h.face('shock',.5);h.look(0,-1.5);c(ease(k),T)
    return u
def higher():
    s=W('dusk',park=False);e=palm();h=hero((0,0,0));h.r.parent=e;h.r.location=(0,-.5,.45);h.r.rotation_euler[2]=.4;e.location=(-3.5,30,25);c=S_(((-1,19,29.5),(-1.5,45,22)),((-2.4,21.5,28.5),(-2,45,23)),25)
    def u(k,t,T): e.location.z=23+3.5*ease(k);h.sit((.3,1.1),(.3,1.1));h.face('shock',.3);h.look(1.4,-1);c(k,T)
    return u
def whisper():
    s=W('dusk',park=False);g=giant((0,20,0));e=palm();e.location=(2.6,13.2,11.6);h=hero((0,0,0));h.r.parent=e;h.r.location=(0,-.4,.45);h.r.rotation_euler[2]=2.2;c=S_(((.4,.5,13.4),(.6,20,14.0)),((.5,2.5,13.6),(.5,20,14.1)),27)
    def u(k,t,T): g.pose((.2,.2),(1.2,.1),head=(.10+.10*k,0,-.12),lean=(.08,0,0));gface(g,'neutral',0,1,.7,-.4);h.sit((.4,.9),(.4,.9),(-.25,0,0));h.face('shock');c(k,T)
    return u
def tag():
    s=W('dusk',park=False);g=giant((-1.,20,0));e=palm();e.location=(1.5,13.0,11.6);h=hero((0,0,0));h.r.parent=e;h.r.location=(0,-.4,.45);h.r.rotation_euler[2]=1.8;f=emp((6,12.2,13.0));m=mat('gha');box((1.4,0,0),(2.6,.62,.62),m,f,.18);box((3.4,.2,0),(1.9,1.9,1.7),m,f,.3);c=S_(((.2,3.0,13.4),(.5,20,13.9)),((.3,4.2,13.4),(.5,20,13.9)),27)
    def u(k,t,T): q=ease(t/.22);w=max(0,1-abs(t-.24)/.16);f.location.x=lerp(4.6,1.95,q)+1.1*ease((t-.4)/.3);h.sit((.4,.9),(.4,.9),(0,-.35*w,0),(0,-.30*w,0));h.face('shock');g.pose((.2,.2),(.2,.2),head=(.10,.10*sin(T*4),-.10),lean=(.08,0,0));say(g,'D',T,'joy','open');g.look(.8,-.4);g.prop.rotation_euler[2]=T*14;c(k,T)
    return u
def what():
    s=W('dusk',park=False);e=palm();e.location=(0,0,14);h=hero((0,0,0));h.r.parent=e;h.r.location=(0,-.4,.45);c=S_(((.2,-4.6,15.4),(0,2,16.0)),((.05,-3.2,15.6),(0,2,15.8)),27)
    def u(k,t,T): h.sit((.3,.35),(.3,.35),(0,.22*ease(k*2),0));say(h,'K',T,'neutral');c(k,T)
    return u
def ate():
    s=W('dusk',park=False);g=giant((0,17,0));X=[one_(i,(x,y,0),r) for i,x,y,r in((0,-2.2,4,.4),(5,2.2,3.4,-.4),(6,-1.2,1.5,.2),(7,1.5,.8,-.3))];c=S_(((.6,-7.2,1.5),(0,8,6.2)),((.3,-6.2,1.5),(0,8,6.8)),24)
    def u(k,t,T):
        g.pose((.3,.6+.3*sin(T*5)),(.3,1.9+.35*sin(T*7)),head=(.22,.10*sin(T*4),0));g.face('joy',0,1,'open');g.look(0,-1);g.prop.rotation_euler[2]=T*14
        for i,p in enumerate(X): b=abs(sin(T*5+i));p.pose((.2,1.2+1.1*b),(.2,1.2+1.1*b),z=.12*b);p.face('joy',0,1)
        c(k,T)
    return u
def kid():
    s=W('dusk',park=False);g=giant((0,20,0));c=S_(((.8,2,17.6),(0,20,15.4)),((.4,5.5,16.8),(0,20,15.0)),27)
    def u(k,t,T): g.pose((.2,.3),(.2,.3),head=(-.05,.16*sin(T*3.4),0));g.face('joy' if k>.4 else 'happy',0,g.idle(T),'happy' if k>.5 else 'open');g.prop.rotation_euler[2]=T*16;c(k,T)
    return u
def play():
    s=W('dusk',park=False);g=giant((0,20,0));b=bball(1.5);r=rosie((-1.5,2,0),pi);h=hero((1.4,1.4,0),pi);c=S_(((0,-7.4,1.9),(0,8,5.8)),((0,-6.4,1.6),(0,8,6.4)),24)
    def u(k,t,T): f=(t*.85)%1;q=f if int(t*.85)%2==0 else 1-f;b.location=(0,3+12*q,1.6+9*q+7*4*f*(1-f)*.6);b.rotation_euler=(T*4,0,0);a=1-ease(abs(q-1)*4);g.pose((1.3,.1),(1.3,.1),z=.04*abs(sin(T*5)));g.face('joy',0,1);g.prop.rotation_euler[2]=T*16;[p.pose((2.4+.3*sin(T*9),.2),(2.4,.2),z=.16*abs(sin(T*7+i))) for i,p in enumerate((r,h))];c(k,T)
    return u
def bobwin():
    s=W('dusk',park=False);g=giant((0,20,0));b=bobp((0,0,0),shoes=False);b.r.parent=g.t;b.r.scale=(1/G,)*3;b.r.location=(.30,-.06,.66);tr=emp((0,-.05,-.68),b.arm[1]);y=mat('gold2',(1,.72,.12),.25,1);lathe([(.05,-.02),(.10,0),(.04,.05),(.04,.12),(.13,.2),(.15,.34),(.13,.34)],y,tr,20);c=S_(((4.2,8.0,16.2),(1.4,20,14.4)),((3.7,10.0,15.9),(1.7,20,14.4)),27)
    def u(k,t,T): g.pose((.2,.2),(.2,.2),head=(0,0,.35));g.face('happy',0,1);g.look(1.2,.2);g.prop.rotation_euler[2]=T*14;b.sit((.2,2.3+.3*sin(T*8)),(.2,2.7+.2*sin(T*9)));b.face('joy',.2+.2*sin(T*9),1);c(k,T)
    return u
def evening():
    s=W('dusk',park=False);g=giant((0,30,0));P_=[one_(i,(x,y,0)) for i,x,y in((0,-1.6,0),(3,1.4,1.5),(4,-.4,3.),(7,2.3,4.),(6,-2.4,4.6))];h=hero((.3,-1.6,0));r=rosie((-1.1,-2.6,0));A=[h,r]+P_;c=S_(((-2.2,-12.5,2.4),(0,6,5.0)),((.6,-11.0,1.8),(0,6,5.2)),24)
    def u(k,t,T):
        for i,p in enumerate(A): p.r.location.y=p.x0.y-2.2*t+1.5;run(p,T+i*.21,2.7,.9);p.face('joy',.4*abs(sin(T*7+i)),1)
        g.r.location.y=27-2.2*t;g.stomp(t,.8,.4);g.arm[0].rotation_euler=(-2.2,.2,0);g.arm[1].rotation_euler=(-2.2,-.2,0);g.face('joy',.5,1);g.prop.rotation_euler[2]=T*16;c(k,T)
    return u
# ---------------------------------------------------------------- 26..29
def morning():
    s=W('grey',park=True);g=giant((0,22,0));h=hero((-.8,-1,0),2.7);c=S_(((.8,-6.6,1.1),(0,7,5.6)),((.6,-5.6,1.1),(0,7,6.2)),24)
    def u(k,t,T): j=.018*sin(T*43);g.pose((1.7,-.55),(1.7,-.55),head=(.20+j,j,0),lean=(j,0,j));g.r.location.x=.10*sin(T*47);g.face('sad',0,1);g.look(1.5*sin(T*3));h.pose((.2,.2),(.2,.2),head=(-.3,0,0));c(k,T);shk(.12*sin(T*40))
    return u
def points():
    s=W('grey',park=False,bunt=False);g=giant((-3.2,22,0),pi+.25);h=hero((.8,-1,0),pi);c=S_(((1.6,-8.5,2.0),(1.0,30,13)),((1.4,-7.5,2.0),(1.2,30,14)),24)
    def u(k,t,T): q=back((k-.05)/.3);j=.02*sin(T*43);g.pose((.2,.2),(1.75*q,.1),head=(j,0,j));g.prop.rotation_euler[2]=T*2;h.pose((.2,.15),(.2,.15),head=(-.12,0,0));c(k,T)
    return u
def brother():
    s=W('grey',park=False,bunt=False);g=giant((0,20,0));c=S_(((.6,4.0,13.2),(0,20,14.7)),((.3,7.4,14.0),(0,20,14.9)),27)
    def u(k,t,T): j=.014*sin(T*45);g.pose((1.9,-.60),(1.9,-.60),head=(.08+j,j,0));say(g,'D',T,'sad','open');g.look(sin(T*2.4));g.prop.rotation_euler[2]=T*3;c(k,T)
    return u
def monster():
    s=W('red',park=False,bunt=False);m=mat('big',(.045,.018,.03),1.);e=emp((14,190,0));box((0,0,62),(74,30,70),m,e,8);box((0,0,118),(46,30,46),m,e,9);[box((58*d,0,58),(26,28,80),m,e,7) for d in(-1,1)];y=mat('bige',(1,.12,.03),.5,emit=14);E_=[box((10.5*d,-16.5,121),(9,3,6.5),y,e,2,(0,.32*d,0)) for d in(-1,1)];[cyl((17*d,0,146),6,26,m,e,(0,.35*d,0),10,.5) for d in(-1,1)];h=hero((-.6,-1,0),pi);c=S_(((.8,-9,1.2),(4,60,19)),((.6,-7.6,1.0),(4.5,60,27)),24)
    def u(k,t,T): e.location.z=-95+92*ease(k*1.15);emis(y,14 if k>.35 else 14*ease((k-.2)/.15));h.pose((.2,.3),(.2,.3),head=(-.25,0,0));c(ease(k),T);shk(quake(t,(.3,1.0,1.6),1.8))
    return u
def again():
    s=W('red');horn(0,-8,h=5.2,rz=.15);c=S_(((-.9,-11.8,3.6),(0,-7,5.3)),((-.4,-10.4,4.8),(0,-8,5.4)),27)
    def u(k,t,T): blink(T);c(k,T);lib.S.camera.rotation_euler.rotate_axis('Z',-.18*(k-.5))
    return u
def empty():
    s=W('red');X=crowd(((0,-1.6,3,.3),(1,1.8,4,-.4),(2,-2.4,7,.9),(3,2.5,7.6,-1.2),(6,-4.3,1,0),(7,4.4,0,3.1)));h=hero((0,-1,0));c=S_(((0,-12,2.0),(0,2,3.6)),((0,-5.8,1.4),(0,1,2.1)),25)
    def u(k,t,T): h.pose((.15,.15),(.15,.15));h.face('shock',0);h.look(1.3*sin(T*3));c(k,T)
    return u
def dontmove():
    s=W('red',park=False,bunt=False);h=hero((0,-1,0));h.pose((.1,.12),(.1,.12));e=emp((0,9,6.6));m=mat('big',(.045,.018,.03),1.);box((0,2,0),(16,2,18),m,e,1.);sph((1.8,.6,1.0),(3.6,1.2,2.9),mat('ey1',(1,.62,.10),.3,emit=2.4),e,seg=40);pu=sph((1.8,-.35,1.0),(.7,.5,2.3),mat('ey2',(.01,.005,.01),.3),e,seg=30);li=box((1.8,-.9,7.0),(9,1.2,6),m,e,.6);c=S_(((.15,-4.0,1.35),(0,2,2.6)),((.05,-3.3,1.35),(0,2,2.6)),26)
    def u(k,t,T): q=ease((k-.35)/.12);li.location.z=lerp(1.4,7.2,q);pu.location.x=1.8-.9*ease((k-.6)/.15);say(h,'K',T,'neutral','open');h.look(0);c(k,T)
    return u
