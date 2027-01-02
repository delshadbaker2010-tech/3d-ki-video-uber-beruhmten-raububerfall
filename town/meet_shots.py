"""shots of "meet": a number over every head, the truck, the hug that never ends, two old friends"""
from battery_shots import *
from battery_shots import _wrap,_brek
import w3,memes
KEEP=STILL=()
SH=[(0,0,'flyn'),(0,4,'numhi'),(0,8,'waveby'),(1,0,'mom10'),(1,4,'teach9'),(2,0,'pizzam'),(2,8,'problem_'),(3,0,'gbest'),(3,5,'ghuge'),(4,0,'grid'),(5,0,'morn_'),(5,7,'itsone'),(6,0,'hshock'),(6,8,'vanish'),(7,0,'gwhy'),(8,0,'smart_'),(8,7,'eyesrun'),(9,0,'plan_'),(10,0,'trash_'),(10,6,'duckh'),(10,11,'plant_'),(11,0,'knock_'),(11,5,'days_'),(12,0,'wrong_'),(13,0,'metf'),(13,6,'photob'),(14,0,'young1'),(14,4,'younghid'),(14,9,'fifty_'),(15,0,'askf'),(16,0,'still1'),(16,6,'alonef'),(17,0,'momcalls'),(18,0,'runn'),(18,6,'truckgo'),(19,0,'gregst'),(20,0,'tstops'),(20,3,'gout'),(20,6,'blink_'),(21,0,'face2'),(22,0,'idea_'),(22,4,'counts_'),(22,13,'howlong'),(23,0,'hug_'),(23,4,'hugc'),(24,0,'letgo'),(25,0,'no_'),(26,0,'hour_'),(26,2,'night_'),(26,4,'week_'),(27,0,'fine_'),(28,0,'three_'),(28,12,'sleeps_'),(28,17,'eats_'),(28,21,'toil_'),(29,0,'donebro'),(30,0,'busf'),(30,7,'kdoor'),(31,0,'late_'),(32,0,'nonum'),(32,8,'somebody_'),(32,15,'whohug')]
def tw(l,w,sh):
    import json
    try: J=json.load(open(D+'/out/meet/time.json'))['lines'];s=next(x for x in SH if x[2]==sh);return J[l]['w'][w][1]-J[s[0]]['w'][s[1]][1]+.08
    except Exception: return 1.
# ------------------------------------------------------------------ things
class N1(Num):
    """the number of meetings that are left; a one is red, on=0 hides it"""
    def __init__(s,vals,p=None,loc=(0,0,0),k=.46,dz=2.08,warm=False,**kw):
        Num.__init__(s,vals,p,loc,k,dz,**kw)
        for o,v in zip(s.O,vals):
            if str(v)=='1': o.data.materials.clear();o.data.materials.append(NG() if warm else NR())
    def __call__(s,i,t=0,when=None,bob=0,on=1.):
        Num.__call__(s,i,t,when,bob)
        if on<.02: [setattr(o,'hide_render',True) for o in s.O+s.B]
        s.e.scale=tuple(max(.001,x*on) for x in s.e.scale)
def bob(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.,**dict(dict(skin=(.50,.28,.16),top=(.10,.28,.50),coat=(.34,.10,.08),pants=(.16,.14,.12),shoes=(.06,.04,.03),hair=(.78,.78,.80),cut='short',beard=(.80,.80,.82),iris=(.10,.045,.02)),**k))
def bobk(loc=(0,0,0),rz=0,**k): return P3(loc,rz,.90,**dict(dict(skin=(.50,.28,.16),top=(.10,.28,.50),pants=(.30,.20,.12),shoes=(.10,.06,.04),hair=(.03,.02,.02),cut='short',iris=(.10,.045,.02)),**k))
def finnk(loc=(0,0,0),rz=0,**k): return P3(loc,rz,.90,**dict(dict(skin=(.90,.62,.46),top=(.42,.36,.27),pants=(.14,.13,.12),shoes=(.10,.06,.04),hair=(.42,.24,.09),cut='side',iris=(.16,.30,.45)),**k))
def clasp(a,b,T=0,sq=1.,hd=.10):
    """two people hold each other tight"""
    for p,s in((a,1),(b,-1)): p.pose((1.45,-.30*sq),(1.45,-.30*sq),head=(hd,-s*.10+.03*sin(T*2),-s*.42),lean=(.03,0,0))
def pairhug(x=0,y=0,d=.38,who=(None,None)):
    a=(who[0] or hero)((x-d,y,0),.80);b=(who[1] or gregg)((x+d,y,0),-.80);return a,b
def door_(loc=(0,1.2,0),c=(.50,.12,.08),num=None):
    """a front door with a frame, hinge on the left"""
    x,y,z=loc;box((x,y,z+1.27),(1.36,.10,2.60),mat('vils',(.80,.76,.68),.7),None,.02);box((x,y-.03,z+1.24),(1.10,.08,2.42),flat('dwarm',(1,.62,.22),1.05),None,0);d=emp((x-.55,y-.09,z));box((.55,0,1.24),(1.08,.07,2.40),mat('fdoor%.2f'%c[0],c,.55),d,.01);[box((.55+a*.24,-.045,zz),(.34,.03,.72),mat('fdoor2%.2f'%c[0],tuple(q*.7 for q in c),.55),d,.015) for a in(-1,1) for zz in(.62,1.72)];sph((.98,-.09,1.15),.05,GOLD(),d,seg=14)
    if num: word(str(num),(.55,-.055,2.17),.17,GOLD(),d,ext=.01)
    return d
def frontwall(c=(.62,.44,.28)):
    """the outside of a house in the sun, only the wall, the door and two lamps"""
    daystreet();box((0,1.45,2.6),(9,.3,5.4),mat('hwall%.2f'%c[0],c,.9),None,0);box((0,1.20,.06),(2.2,.9,.12),mat('vils',(.80,.76,.68),.7),None,.02)
    for d in(-1,1): box((d*1.05,1.22,2.0),(.16,.12,.30),flat('lampq',(1,.80,.45),1.5),None,.03);box((d*2.2,1.27,1.7),(1.1,.06,1.3),mat('vils'),None,.02);box((d*2.2,1.23,1.7),(.94,.03,1.14),mat('trkg',(.10,.16,.22),.05),None,0)
def trucky(y,rz=0): return truck((.15,y,0),rz,1.2)
def back_boxes(e):
    """the open back of the truck with the boxes of Greg"""
    k=flat('trin',(.03,.025,.03),1.);box((0,5.12,1.62),(1.86,.04,2.4),k,e,0);d=mat('crt',(.60,.40,.18),.8)
    for x,z,w in((-.55,.75,.62),(.12,.70,.55),(.62,.82,.5),(-.45,1.35,.5),(.15,1.22,.48)): box((x,5.14,z),(w,.30,w*.9),d,e,.015);box((x,5.30,z),(.10,.01,w*.9),mat('tpe',(.85,.72,.45),.5),e,0)
def sepia(k=1.): light((1.,-2.5,2.8),(0,0,1.),60*k,.6,(1,.66,.30))
# ------------------------------------------------------------------ 0 1 2
def flyn():
    daystreet();X=[];V=(12,'67',3,480,5,1,90,2,33,8)
    for i in range(10): x,y=((-1)**i)*(.55+.72*(i%3)),-1.8+1.6*i;p=one_(i*3+1,(x,y,0),0 if i%2 else pi);X.append((p,N1((V[i],),p,k=.58)))
    c=S3(((1.9,-9.5,8.2),(0,9,.5)),((.4,-5.9,2.6),(0,9,1.7)),24,f=0)
    def u(k,t,T):
        for i,(p,n) in enumerate(X): p.walk(T+i*.3,1.1,.45);p.face('happy',0,1,'open');p.r.location.y=p.x0.y+(.7 if p.rz else -.7)*T;n(0)
        c(ease(k),T)
    return u
def numhi():
    daystreet();h=hero((-.55,-.2,0),.5);a=one_(1,(.75,.5,0),-.25);b=rosa3((1.75,1.9,0),-.3);d=one_(6,(-1.5,2.2,0),.2);litup(0,0,1.2);A=[N1((v,),p,k=.50) for v,p in((12,a),(67,b),(340,d))];w=tw(0,5,'numhi');c=S3(((-.5,-4.2,1.4),(.1,0,1.45)),((.15,-3.4,1.45),(.15,0,1.55)),27,focus=at(a),f=3.)
    def u(k,t,T): [n(0,t,w+.12*i) for i,n in enumerate(A)];h.pose((.2,.1),(1.5,.1),head=(-.05,0,0));h.face('happy',0,1,'open');h.look(.6,.3);[(p.pose((.2,.1),(.3,.2),head=(0,.05*sin(T*4+i),0)),p.face('happy',0,p.idle(T+i),'open')) for i,p in enumerate((a,b,d))];c(ease(k),T)
    return u
def waveby():
    """they meet, and the number goes down by one"""
    daystreet();h=hero((-.62,0,0),.45);a=one_(1,(.62,0,0),-.45);litup(0,0,1.2);n=N1((12,11),a,k=.72);w=tw(0,11,'waveby');c=S3(((.3,-3.9,1.4),(0,0,1.45)),((.25,-3.0,1.5),(.2,0,1.65)),27,focus=at(a),f=2.8)
    def u(k,t,T): n(int(t>w),t,w);s=sin(T*9);h.pose((.2,.1),(.5,2.1+.25*s));a.pose((.5,2.1-.25*s),(.2,.1));h.face('joy',0,1,'open');a.face('joy',.2,1,'happy' if t>w else 'open');h.look(.7,0);a.look(-.7,0);c(k,T)
    return u
def mom10():
    room();kl(0,0,.9);m=mama((0,0,0));n=N1(('10,000',),m,k=.48,dz=2.16);w=tw(1,2,'mom10');c=S3(((.4,-3.6,1.4),(0,0,1.5)),((0,-2.8,1.45),(0,0,1.68)),27,focus=at(m),f=2.4)
    def u(k,t,T): n(0,t,w,on=back((t-w+.1)/.25) if t>w-.1 else 0);m.pose((.6,.9),(.6,.9),head=(-.02,.06*sin(T*3),0));m.face('joy',0,1,'happy' if k>.6 else 'open');c(ease(k),T)
    return u
def teach9():
    klass('TEST TODAY',2.30,.30);p=prof((0,.1,0));n=N1((900,),p,k=.66,dz=2.14);h=hero((-1.05,-.75,0),pi*.72);w=tw(1,6,'teach9');q_=tw(1,8,'teach9');c=S3(((.5,-3.9,1.5),(0,0,1.45)),((.05,-3.0,1.5),(-.08,0,1.62)),27,focus=at(p),f=2.8)
    def u(k,t,T): n(0,t,w,on=back((t-w+.1)/.25) if t>w-.1 else 0);p.pose((.9,.1),(1.5+.12*sin(T*13),.05),head=(.05,.06*sin(T*6),0));p.face('angry',.6*abs(sin(T*12)),1,'open');q=ease((t-q_)*5);h.pose((.3,.4+1.6*q),(.3,.4+1.6*q),head=(-.1*q,.1*sin(T*14)*q,0));h.face('shock',0,1,'open');c(ease(k),T)
    return u
def pizzam():
    daystreet();p=one_(3,(0,0,0),0,top=(.80,.07,.05),pants=(.12,.10,.10));litup();n=N1(('20,000',),p,k=.48,dz=2.14);w=tw(2,6,'pizzam');B=[box((0,-.58,1.02+.09*i),(.66,.66,.08),mat('pbx%d'%(i%2),((.86,.80,.68),(.78,.70,.56))[i%2],.8),None,.008,(0,0,.10*(-1)**i)) for i in range(3)];c=S3(((-.4,-3.7,1.3),(0,0,1.45)),((.05,-3.0,1.4),(0,0,1.62)),27,focus=at(p),f=2.6)
    def u(k,t,T): n(0,t,w,on=back((t-w+.1)/.25) if t>w-.1 else 0);p.pose((1.25,-.1),(1.25,-.1),head=(-.03,.07*sin(T*6),0));p.face('joy',.3,1,'open');c(ease(k),T)
    return u
def problem_():
    """a mountain of pizza boxes around him"""
    room((.50,.30,.16),1.);kl(0,0,.9);h=hero((0,-.05,0));r=random.Random(4);z_=pz((0,-.46,1.12),.56);z_.rotation_euler=(.5,0,0)
    for x,y,n_ in((-1.05,.25,17),(1.02,.30,20),(-1.72,.7,11),(1.72,.7,13),(-.55,.85,21),(.45,.9,18)): [box((x+r.uniform(-.05,.05),y,.05+.095*i),(.66,.66,.085),mat('pbx%d'%(i%2),((.86,.80,.68),(.78,.70,.56))[i%2],.8),None,.008,(0,0,r.uniform(-.25,.25))) for i in range(n_)]
    c=S3(((0,-2.2,1.5),(0,0,1.5)),((.1,-4.0,1.45),(0,.1,1.25)),26,focus=at(h),f=3.)
    def u(k,t,T): s=abs(sin(T*9));h.pose((1.35,-.15),(1.35,-.15),head=(.10+.06*s,0,0));h.face('neutral' if k>.5 else 'joy',.5*s,1,'open');h.look(.5*sin(T*2),0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 3 4: Greg
def _two(d=.50,rz=.2,e=1.2): daystreet();h=hero((-d,0,0),rz);g=gregg((d,0,0),-rz);litup(0,0,e);return h,g
def gbest():
    """a fist bump"""
    h,g=_two(.66,.95);c=S3(((-.4,-3.9,1.2),(0,0,1.35)),((.1,-3.1,1.3),(0,0,1.45)),27,focus=at(g),f=2.8);w=tw(3,3,'gbest')
    def u(k,t,T): q=ease((t-w+.25)*4);r=max(0,1-abs(t-w-.05)*5);h.pose((.2,.1),(1.5*q,.0));g.pose((1.5*q,.0),(.2,.1));h.r.location.x=-.66+.10*q;g.r.location.x=.66-.10*q;[(p.face('joy',.3*r,1,'happy' if t>w else 'open')) for p in(h,g)];h.look(.6,0);g.look(-.6,0);c(ease(k),T)
    return u
def ghuge():
    """the biggest number in town, higher than the roofs"""
    daystreet();g=gregg((0,0,0));sunlit(0,0,1.1);n=N1(('67,000',),None,(0,3.5,4.1),1.7);w=tw(3,10,'ghuge');c=S3(((.2,-3.0,1.3),(0,0,1.6)),((-.2,-5.4,.75),(0,1,2.35)),24,focus=at(g),f=5.)
    def u(k,t,T): n(0,t,w,on=back(min(1,(t-.1)/.4)) if t>.1 else 0);n.e.location.z=4.1+.06*sin(T*2);g.pose((.6,1.0),(.6,1.0),head=(-.08,.05*sin(T*4),0));g.face('joy',.2,1,'open');c(ease(k*1.2),T)
    return u
def grid():
    daystreet();h=hero((-.30,0,0),.10);g=gregg((.38,-.02,0),-.20);litup(0,0,1.2);n=N1(('67,000',),g,k=.34);c=S3(((.3,-3.0,1.45),(0,0,1.5)),((.05,-2.3,1.5),(.05,0,1.60)),28,focus=at(g),f=2.2)
    def u(k,t,T): n(0);s=sin(T*10);g.pose((1.35,-.35),(.5,1.7+.2*s),head=(-.04,.05*s,.12));say(g,'G',T,'joy','open');h.pose((.2,.1),(.2,.1),head=(.03,.10+.03*s,0));h.face('happy',0,1,'happy');c(k,T)
    return u
# ------------------------------------------------------------------ 5 6 7: the one
def morn_():
    daystreet();h=hero((-.55,-1.3,0),pi-.25);g=gregg((.35,2.6,0),-.1);sunlit(0,1.5,1.2);n=N1(('66,999','1'),g,k=.55);w=tw(5,6,'morn_');c=S3(((.55,-4.6,1.7),(.1,1,1.4)),((.25,-3.2,1.7),(.2,1.5,1.5)),27,focus=at(g),f=4.)
    def u(k,t,T): g.walk(T,1.5,.6);g.r.location.y=2.6-1.5*k;g.arm[0].rotation_euler=(-.4,2.1+.2*sin(T*9),0);g.face('joy',.2,1,'open');n(0,on=1. if t<w else .0);h.pose((.2,.1),(.4,2.0+.2*sin(T*8)),head=(0,0,0));c(ease(k),T)
    return u
def itsone():
    """the number runs down, down, down"""
    daystreet();g=gregg((0,0,0));litup(0,0,.9);V=('66,999','31,480','8,067','512','41','1');n=N1(V,g,k=.66,dz=2.14);w=tw(5,11,'itsone');c=S3(((.2,-3.2,1.45),(0,0,1.6)),((0,-2.0,1.6),(0,0,1.84)),28,focus=at(g),f=2.2)
    def u(k,t,T): i=5 if t>=w-.02 else min(4,int(5*t/max(.2,w)));n(i,t,w-.02 if i==5 else max(.2,w)*i/5);g.pose((.3,.15),(.3,.15),head=(0,.04*sin(T*4),0));g.face('happy',0,g.idle(T),'open');c(ease(k),T)
    return u
def hshock():
    daystreet();h=hero((0,0,0));litup(0,0,.8);light((.9,-1.8,2.2),(0,0,1.5),18,.3,(1,.25,.15));c=S3(((.15,-2.6,1.5),(0,0,1.56)),((0,-1.35,1.55),(0,0,1.62)),28,focus=at(h),f=1.8);w=tw(6,4,'hshock')
    def u(k,t,T): e=ease(t*6);h.pose((.3,.2),(.3,.2),head=(-.05*e,0,.02*sin(T*30)*(t>w)));h.face('shock' if t<w else 'sad',.3*(t<.5),1,'open',1.12);h.look(.1,.3);c(ease(k),T)
    return u
def vanish():
    """he sees the same place without Greg: only the zero is left"""
    daystreet();bench(0,.55);h=hero((-.45,.54,0),.1);g=gregg((.45,.54,0),-.1);light((-1.5,-2.2,2.4),(0,.3,1.1),55,.5,(.75,.85,1));n=N1(('1','0'),None,(.45,.5,1.98),.62);w=tw(6,10,'vanish');P_=dust_((.45,.3,.9),(.75,.1,2.6),60,(1,.62,.20),.022);c=S3(((.3,-3.8,1.3),(0,.4,1.2)),((.1,-3.2,1.35),(.05,.4,1.3)),27,focus=at(h),f=2.8)
    def u(k,t,T): z=t>w;n(int(z),t,w);g.r.scale=(.001 if z else .98*(1-.0*k),)*3;[setattr(o,'hide_render',False) for o in []];P_(T);h.sit((.55,-.1),(.55,-.1),(.05+.18*z,0,.35*(1-z)));h.face('sad',0,1,'open');h.look(.8 if not z else .5,-.3*z);g.sit((.55,-.1),(.5,1.8),(0,.05*sin(T*5),0));g.face('joy',0,1,'happy');c(ease(k),T)
    return u
def gwhy():
    """Greg very close, far too close"""
    daystreet();g=gregg((.05,0,0));h=hero((-.95,.35,0),.9);litup(0,0,1.);n=N1(('1',),g,k=.50);c=S3(((.2,-2.0,1.45),(0,0,1.55)),((0,-1.55,1.48),(0,0,1.66)),25,focus=at(g),f=2.)
    def u(k,t,T): n(0,bob=.02*sin(T*9));g.pose((.5,.5),(.5,.5),head=(.02,.24*ease(t*3),0),lean=(.10,0,0));say(g,'G',T,'neutral','open');h.pose((.9,.3),(.9,.3),head=(-.1,0,0),lean=(-.08,0,0));h.face('shock',.4,1,'open');h.look(.7,.5);c(k,T)
    return u
# ------------------------------------------------------------------ 8 9 10: the plan
def smart_():
    daystreet();h=hero((0,0,0));litup();c=S3(((.3,-2.9,1.4),(0,0,1.5)),((.05,-2.1,1.5),(0,0,1.6)),28,focus=at(h),f=2.);w=tw(8,5,'smart_');b=sph((-.46,-.1,2.12),.14,flat('bulb',(1,.55,.02),1.5),None,seg=20);b2=cyl((-.46,-.1,1.96),.06,.10,mat('chrm',(.80,.80,.82),.15,1),None,v=12)
    def u(k,t,T): q=back((t-w+.08)/.22) if t>w-.08 else .001;b.scale=(max(.001,q*.14),)*3;b2.hide_render=q<.1;h.pose((.2,.1),(1.9,-.55),head=(-.04,.06*sin(T*4),0));h.face('joy' if t>w else 'neutral',0,1,'open');h.look(.3,.8);c(ease(k),T)
    return u
def eyesrun():
    """he runs with closed eyes and meets a lamp post"""
    daystreet();h=hero((-1.7,0,0),pi/2-.75);g=gregg((-2.2,2.6,0),.5);n=N1(('1',),g,k=.44);litup(.2,0,1.2);k_=mat('lpo',(.06,.06,.07),.35,.6);p=emp((.72,-.05,0));cyl((0,0,1.9),.07,3.8,k_,p,v=16);cyl((0,0,.15),.14,.3,k_,p,v=16);w=tw(8,13,'eyesrun')+.15;S_=[sph((0,0,0),.05,flat('star9',(1,.80,.15),1.4),None,seg=8) for _ in range(6)];c=shake(S3(((-.3,-4.4,1.2),(-.3,0,1.3)),((.35,-3.4,1.35),(.25,0,1.45)),26,focus=at(h),f=3.),.01)
    def u(k,t,T):
        n(0);z=t>w;g.pose((.9,.5),(.9,.5));g.face('shock',0,1,'open')
        if not z: q=t/max(.3,w);h.walk(T,3.0,1.1);h.r.location.x=lerp(-1.9,.36,q);h.face('joy' if q<.6 else 'happy',0,1,'shut')
        else: r=t-w;h.r.location.x=.36-.25*ease(r*4);h.pose((1.2-.9*min(1,r*3),.5),(1.2-.9*min(1,r*3),.5),head=(-.22,.1*sin(T*9),0),lean=(-.10,0,0));h.face('shock',.3,1,'shut');p.rotation_euler=(0,.05*sin(r*40)*math.exp(-r*4),0)
        for i,o in enumerate(S_): a=T*6+i*pi/3;o.hide_render=not z;o.location=(h.r.location.x-.08+.42*cos(a),.36*sin(a),2.12+.03*sin(T*9+i));o.scale=(.045,)*3
        c(k,T)
    return u
def plan_():
    """the genius plan on the blackboard"""
    klass('MY PLAN',2.42,.24);ck=mat('chk',(.95,.95,.90),.8,emit=.5);r_=flat('chkr',(1,.20,.12),1.);g_=flat('chkg',(.25,1,.35),1.);word('1 - 1 = 0',(.25,1.19,2.08),.27,r_);word('1 - HIDE = 1',(.25,1.19,1.68),.27,g_);U=tube([(-.55,1.17,1.60),(.2,1.17,1.57),(1.05,1.17,1.61)],.014,g_);h=hero((-.95,.25,0),.35);st=cyl((-.0,.0,0),.014,.9,mat('sbdw',(.55,.34,.18),.6),h.arm[1],(.0,0,0),10);st.location=(0,-.10,-.95);w=tw(9,13,'plan_');c=S3(((-.5,-3.5,1.6),(-.1,.5,1.65)),((.0,-2.6,1.7),(-.15,.5,1.78)),27,focus=(-.3,.5,1.7),f=3.2)
    def u(k,t,T): z=t>w;h.pose((.3,.2),(1.3,1.05+.05*sin(T*6)) if not z else (.5,.9),head=(-.03,.06*sin(T*5),0));h.face('joy' if z else 'happy',0,1,'open');h.look(0 if z else .4*sin(T*2),.1);U.hide_render=t<w-.9;c(ease(k),T)
    return u
def trash_():
    daystreet();m=mat('tcan',(.20,.26,.24),.35,.7);cyl((0,0,.50),.46,1.0,m,None,v=32,r2=.52);[tor((0,0,z),.50,.022,m,None) for z in(.25,.60,1.0)];cyl((0,0,.985),.47,.02,flat('tcin',(.02,.02,.025),1.),None,v=32);h=hero((0,0,-.28));L_=cyl((0,0,2.05),.54,.07,m,None,v=32);H_=cyl((0,0,2.11),.07,.07,m,None,v=12);b=tube([(.10,-.33,1.93),(.20,-.38,1.80),(.14,-.42,1.66)],.045,mat('ban',(.95,.75,.10),.6),None);litup(0,0,1.1);g=gregg((1.7,2.8,0),-.9);n=N1(('1',),g,k=.40);F_=[sph((0,0,0),.016,mat('ktx',INK),None,seg=6) for _ in range(5)];c=S3(((.5,-3.5,1.1),(0,0,1.25)),((.05,-2.5,1.45),(0,0,1.50)),27,focus=at(h),f=2.4)
    def u(k,t,T):
        q=ease(t*3);h.r.location.z=-.95+.67*q;L_.location.z=1.05+.96*q;H_.location.z=1.11+.96*q;b.hide_render=q<.95;h.pose((2.6,.3),(2.6,.3));h.pose((.2,.0),(.2,.0),head=(0,0,.35*sin(T*3)));h.face('neutral',0,1,'open');h.look(.9*sin(T*3),0);n(0);g.walk(T,1.3,.5);g.r.location.x=1.9-1.2*k;g.face('sad',0,1,'open')
        for i,o in enumerate(F_): a=T*(5+i)+i*2;o.location=(.5*cos(a),-.15+.3*sin(a),1.9+.18*sin(a*1.3+i))
        c(ease(k),T)
    return u
def duckh():
    """a duck as big as a car"""
    daystreet();d=memes.duck((.1,0,.03),-.35,6.2);h=hero((1.35,.75,0),-.35);light((-2.0,-3.4,3.),(0,0,1.1),170,.7,(1,.84,.6));g=gregg((-1.55,.9,0),.6);n=N1(('1',),g,k=.50);c=S3(((-.9,-5.6,1.5),(0,0,1.25)),((.3,-5.0,1.4),(.10,0,1.25)),26,focus=(0,-.6,1.2),f=5.)
    def u(k,t,T): n(0);d.rotation_euler=(0,.03*sin(T*5),-.35);h.r.location.x=.95+.45*back(min(1,t/.5));h.pose((.6,.3),(.6,.3),head=(0,.25,0));h.face('happy',0,1,'open');h.look(-.8,0);g.pose((.3,.2),(1.9,-.5),head=(0,.15*sin(T*2),0));g.face('neutral',0,1,'open');g.look(.7,.2);c(ease(k),T)
    return u
def plant_():
    """in class: he stands in a flower pot with leaves on his head"""
    klass('BIOLOGY',2.30,.34);cyl((.15,.2,.28),.36,.56,mat('pot9',(.62,.22,.08),.7),None,v=30,r2=.46);h=hero((.15,.2,.02));le=mat('leaf9',(.06,.42,.06),.6);r=random.Random(3);p=prof((1.42,.25,0),-.55);g=gregg((-1.0,-.05,0),.60);n=N1(('1',),g,k=.44);e=emp((0,0,0),h.h)
    for i in range(16): a=2.4*i;sph((.26*cos(a),.02+.26*sin(a),.68+.10*(i%3)),(.20,.06,.11),le,e,(r.uniform(-.5,.5),r.uniform(-.8,.8),a),seg=14)
    [sph((d*.17,-.10,1.0),(.09,.05,.09),mat('flw',(1,.30,.45),.5),e,seg=14) for d in(-1,1)];Lh=[sph((0,-.02,-.66),(.16,.06,.22),le,h.arm[i],seg=14) for i in(0,1)];c=S3(((-.3,-4.3,1.4),(.05,.1,1.35)),((.15,-3.2,1.5),(.12,.1,1.55)),27,focus=at(h),f=3.)
    def u(k,t,T): n(0);h.pose((.3,2.35+.05*sin(T*3)),(.3,2.35-.05*sin(T*3)),head=(0,.05*sin(T*2),0));h.face('neutral',0,1,'open');h.look(.9*sin(T*2.4),0);p.pose((.9,.1),(.3,.9+.5*abs(sin(T*3))),head=(.04,0,0));p.face('happy',0,1,'open');p.look(-.6,0);g.pose((.3,.2),(1.85,-.5),head=(0,.12,0));g.face('neutral',0,1,'open');g.look(.7,.2);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 11 12: the door
def knock_():
    frontwall();door_((0,1.24,.0),num=67);g=gregg((.05,.38,0),pi-.55);sunlit(0,0,1.1);n=N1(('1',),g,k=.50);c=S3(((-1.0,-3.4,1.4),(0,.5,1.4)),((-.5,-2.6,1.5),(.02,.5,1.5)),27,focus=at(g),f=2.8)
    def u(k,t,T): n(0);s=abs(sin(T*11));g.pose((.2,.1),(1.75-.28*s,-.1),head=(-.03,0,.25));g.face('happy',0,1,'open');c(ease(k),T)
    return u
def days_():
    """day after day he stands there, in the sun, in the rain, with pizza"""
    frontwall();door_((0,1.24,.0),num=67);g=gregg((0,.30,0),0);sunlit(0,0,1.);V=['DAY 1','DAY 9','DAY 23','DAY 41','DAY 58','DAY 67'];n=Num(V,None,(0,.1,2.62),.40,gold=True);o=N1(('1',),g,k=.40,dz=2.02);z=pz((.42,-.30,1.02),.45);d=mat('ownd',(.45,.70,1),.3,emit=1.1);r=random.Random(2);R_=[(box((0,0,0),(.010,.010,.16),d,None,0),r.uniform(-1.6,1.6),r.uniform(-1.,.2),r.random()) for _ in range(46)];w=tw(11,9,'days_');c=S3(((.3,-3.5,1.45),(0,.2,1.6)),((0,-3.0,1.5),(0,.2,1.66)),27,focus=at(g),f=2.8)
    def u(k,t,T):
        i=5 if t>=w else min(4,int(5*t/max(.3,w)));n(i,t,w if i==5 else max(.3,w)*i/5);o(0);z.hide_render=i not in(1,4);[setattr(q,'hide_render',i not in(1,4)) for q in z.children]
        for b,x,y,p in R_: b.hide_render=i not in(2,3);b.location=(x,y,3.2-3.2*((T*1.9+p)%1))
        g.pose(*(((.3,.15),(.4,2.1+.2*sin(T*9))),((.3,.15),(1.3,-.1)),((.9,-.3),(.9,-.3)),((.9,-.3),(.9,-.3)),((.3,.15),(1.3,-.1)),CALM)[i],head=((0,0,0),(0,.1,0),(.1,0,.03*sin(T*30)),(.12,0,.03*sin(T*30)),(.05,-.1,0),(.20,0,0))[i]);g.face(('joy','happy','neutral','sad','neutral','sad')[i],0,1,'open');c(ease(k),T)
    return u
def wrong_():
    """he sits in front of the door"""
    frontwall();door_((0,1.24,.0),num=67);g=gregg((0,.55,.0));light((.9,-1.9,2.1),(0,.4,1.),45,.4,(.70,.82,1));n=N1(('1',),None,(0,.35,1.72),.36);p=box((.72,.35,.14),(.60,.60,.08),mat('pbx0',(.86,.80,.68),.8),None,.008,(0,0,.2));c=S3(((.3,-3.2,1.1),(.05,.4,1.1)),((.02,-2.0,1.12),(.02,.4,1.18)),28,focus=lambda:(0,.3,1.1),f=2.)
    def u(k,t,T): n(0);g.sit((.95,-.30),(.95,-.30),(.10,.08*sin(T*1.5),0),(.05,0,0));say(g,'G',T,'sad','open');g.look(.1,.3);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 13 - 16: old Finn
def _fb(): daystreet();bench(.35,.45);p=bsit(.35,.6);h=hero((-.80,.0,0),.75);light((-1.5,-2.2,2.4),(0,.2,1.3),60,.5,(1,.82,.55));return p,h
def _ph2(e):
    """the old photo: two boys, arm in arm"""
    box((0,.012,0),(.80,.02,.80),mat('phw',(.93,.88,.76),.8),e,.006);box((0,-.002,.05),(.70,.012,.60),flat('phk',(.86,.66,.38),.55),e,0);box((0,-.010,-.19),(.70,.008,.12),flat('phl',(.40,.50,.22),.45),e,0);a=minip(finnk,-.13,-.02,-.22,e,.27);b=minip(bobk,.13,-.02,-.22,e,.27);return a,b
def metf():
    p,h=_fb();e=emp((-.10,-.42,.80),None,(-.45,0,-.10));e.scale=(.55,)*3;a,b=_ph2(e);[(q.pose(*CALM),q.face('joy',0,1,'happy')) for q in(a,b)];c=S3(((-.9,-4.0,1.5),(0,.2,1.25)),((.2,-2.7,1.45),(.05,.2,1.2)),27,focus=at(p),f=2.6)
    def u(k,t,T): p.sit((.55,-.1),(1.05,.15),(.22,0,-.25));p.face('sad',0,p.idle(T),'open');p.look(-.4,-.7);h.walk(T,1.3,.4*(k<.4));h.r.location.x=-1.25+.5*ease(k*2.5);h.h.rotation_euler=(.10,0,0);h.face('neutral',0,1,'open');h.look(.5,-.3);c(ease(k),T)
    return u
def photob():
    room((.30,.22,.16),.5,False);e=emp((0,-.2,1.5),None,(-.04,0,.03));a,b=_ph2(e);[box((d*.44,-.24,1.14),(.17,.13,.24),mat('fnh',(.86,.56,.40),.6),None,.035) for d in(-1,1)];light((-.6,-1.9,2.3),(0,-.2,1.5),16,.4,(1,.84,.60));w=tw(13,12,'photob');X=word('BOB',(.13,-.06,-.29),.085,flat('bobw',(.75,.05,.03),.9),e,ext=.002);c=S3(((.14,-1.85,1.52),(0,-.2,1.5)),((.04,-1.15,1.52),(.03,-.2,1.51)),30,f=0)
    def u(k,t,T): s=sin(T*8);X.hide_render=t<w;a.pose((.2,1.2),(1.2,-.1));b.pose((1.2,-.1),(.2,2.3+.3*s));a.face('joy',0,1,'happy');b.face('joy',.3,1,'open');c(ease(k),T)
    return u
def _old(): daystreet();sepia(1.3)
def young1():
    _old();a=finnk((-.58,0,0),.35);b=bobk((.58,0,0),-.35);n=N1(('1',),b,k=.66);w=tw(14,3,'young1');c=S3(((-.3,-3.8,1.3),(0,0,1.35)),((.15,-2.9,1.35),(.1,0,1.48)),27,focus=at(b),f=2.6)
    def u(k,t,T): n(0,t,w);b.pose((.3,.15),(.4,2.1+.2*sin(T*9)),z=.04*abs(sin(T*8)));b.face('joy',.3,1,'open');b.look(-.6,0);e=ease((t-.25)*4);a.pose((.3+.5*e,.3),(.3+.5*e,.3),head=(-.06*e,0,0),lean=(-.05*e,0,0));a.face('shock' if e>.3 else 'happy',.3*e,1,'open');a.look(.7,.5*e);c(ease(k),T)
    return u
def younghid():
    """he hides behind a tree while his friend looks for him"""
    _old();cyl((-.62,.25,1.2),.24,2.4,mat('bark9',(.20,.11,.05),.95),None,v=18);[sph((-.62+x,.25+y,z),s_,mat('leafo',(.50,.34,.06),.8),None,seg=20) for x,y,z,s_ in((0,0,2.95),(.5,.1,2.7),(-.55,0,2.7)) for s_ in(.62,)] if 0 else [sph((-.62+x,.35+y,z),s_,mat('leafo',(.50,.34,.06),.8),None,seg=20) for x,y,z,s_ in((0,0,2.95,.66),(.5,.1,2.72,.5),(-.55,0,2.75,.52))];a=finnk((-1.02,-.15,0),.3);b=bobk((1.15,1.5,0),-.5);n=N1(('1',),b,k=.52);c=S3(((.2,-4.0,1.2),(0,.3,1.3)),((-.3,-3.0,1.3),(-.25,.3,1.38)),27,focus=at(a),f=3.2)
    def u(k,t,T): n(0);b.pose((1.9,-.35),(.2,.1),head=(0,0,.5*sin(T*2)));b.face('neutral',0,1,'open');b.look(.7*sin(T*2),0);a.pose((.9,-.35),(.9,-.35),head=(.08,0,0));a.face('sad',0,1,'open');a.look(.8*(k<.5),0);c(ease(k),T)
    return u
def fifty_():
    """the same bench, fifty years"""
    daystreet();bench(0,.45);p=finn((0,.44,0));light((-1.5,-2.0,2.3),(0,.3,1.1),55,.5,(1,.78,.5));V=('1 YEAR','8 YEARS','20 YEARS','34 YEARS','50 YEARS');n=Num(V,None,(0,.5,2.35),.40,gold=True);w=tw(14,10,'fifty_');c=S3(((0,-2.9,1.35),(0,.4,1.55)),((.1,-4.6,1.3),(0,.4,1.55)),27,focus=at(p),f=3.)
    def u(k,t,T): i=min(4,int(5*t/max(.3,w+.05)));n(i,t,(w+.05)*i/5 if i else None);p.sit((.55,-.1),(.55,-.1),(.16,0,.05*sin(T*2)));p.face('sad',0,p.idle(T),'open');p.look(0,-.3);c(ease(k),T)
    return u
def askf():
    p,h=_fb();c=S3(((-.1,-2.7,1.45),(-.45,.1,1.4)),((-.45,-2.0,1.5),(-.55,.1,1.5)),28,focus=at(h),f=2.)
    def u(k,t,T): h.pose((.5,.4),(.5,.4),head=(-.02,.05*sin(T*4),0),lean=(.06,0,0));h.face('shock',0,1,'open');h.look(.5,0);p.sit((.55,-.1),(.9,-.1),(.10,0,-.2));p.face('sad',0,p.idle(T),'open');p.look(-.5,0);c(ease(k),T)
    return u
def still1():
    daystreet();bench(0,.45);p=finn((0,.44,0));light((-1.3,-2.0,2.2),(0,.3,1.1),50,.5,(1,.78,.5));n=N1(('1',),None,(.0,.45,2.02),.62);w=tw(16,1,'still1');c=S3(((.3,-3.0,1.3),(0,.4,1.35)),((.0,-1.9,1.35),(0,.4,1.50)),28,focus=at(p),f=2.)
    def u(k,t,T): n(0,t,w);p.sit((.55,-.1),(.55,-.1),(.06,.03*sin(T*2),0));say(p,'F',T,'sad','open');p.look(0,.2);c(ease(k),T)
    return u
def alonef():
    """next to him is an empty place"""
    daystreet();bench(0,.45);p=finn((-.48,.44,0),.1);light((-1.5,-2.2,2.3),(-.2,.3,1.1),45,.5,(1,.74,.45));b=bob((.48,.44,0),-.1);P_=dust_((.48,.25,.7),(.62,.1,2.2),40,(1,.62,.20),.02);w=tw(16,8,'alonef');c=S3(((.25,-2.9,1.3),(-.1,.4,1.2)),((.0,-4.3,1.35),(0,.4,1.25)),27,focus=at(p),f=2.8)
    def u(k,t,T): z=t>w;b.r.scale=(.001 if z else 1.,)*3;P_(T);b.sit((.55,-.1),(.55,-.1),(0,0,-.3));b.face('joy',0,1,'happy');p.sit((.55,-.1),(.55,-.1),(.06+.14*z,0,.40));say(p,'F',T,'sad','open');p.look(.8,-.1);p.tear(T,.6 if z else 0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 17 18 19: the truck
def momcalls():
    daystreet();m=mama((.45,1.8,0),-.1);h=hero((-.72,-.35,0),pi*.78);litup(0,.4,1.3);w=tw(17,4,'momcalls');c=shake(S3(((.3,-3.6,1.5),(.1,.5,1.4)),((.25,-2.5,1.55),(.2,.5,1.52)),27,focus=at(m),f=2.8),.008)
    def u(k,t,T): m.walk(T,2.6,.9);m.r.location.y=2.0-1.9*ease(k*1.3);say(m,'M',T,'shock','open');(m.pose((.4,1.9+.2*sin(T*12)),(1.5,.1),lean=(.05,0,0)) if t>w else None);h.pose((.3,.2),(.3,.2));h.face('shock',0,1);c(ease(k),T)
    return u
def runn():
    daystreet();h=hero((0,4.5,0));light((0,-1.,2.4),(0,1.4,1.2),90,.6,(1,.84,.6));c=shake(S3(((.3,-2.8,1.1),(0,2,1.45)),((-.1,-2.6,1.2),(0,1,1.50)),25,focus=at(h),f=3.),.02)
    def u(k,t,T): h.walk(T,3.1,1.15);h.b.rotation_euler[0]=.14;h.r.location.y=4.8-4.6*k;h.face('angry',.5,1,'open');c(k,T)
    return u
def truckgo():
    """the truck from behind, it gets smaller; he runs after it"""
    daystreet();e=trucky(0,pi);e.location=(.3,6,0);back_boxes(e) if 0 else None;h=hero((-.75,-1.2,0),pi-.15);light((.5,-4.,2.6),(0,0,1.2),110,.6,(1,.84,.6));g=gregg((0,0,0));n=N1(('1',),None,(0,0,0),.62);SM=[sph((0,0,0),.2,mat('smk',(.85,.85,.85),1.,alpha=.25),None,seg=12) for _ in range(6)];k_=flat('trin',(.03,.025,.03),1.);c=shake(S3(((1.0,-5.0,1.9),(.15,2,1.45)),((.6,-3.9,1.9),(.15,4,1.55)),26,focus=(.3,2.,1.5),f=6.),.02)
    hole=box((0,5.16,1.60),(1.75,.06,2.2),k_,e,0);d=mat('crt',(.60,.40,.18),.8);[box((x,5.30,z),(w_,.34,w_*.9),d,e,.015) for x,z,w_ in((-.55,.82,.60),(.62,.80,.55),(.60,1.30,.46))]
    def u(k,t,T):
        y=4.5+6.5*k;e.location.y=y+6.2 if 0 else y+1.;yb=e.location.y-5.2*1.2;yb=max(yb,-.2+4.2*k);e.location.y=yb+5.2*1.2;e.location.z=.02*abs(sin(T*23));g.r.location=(.3,yb-.25,.58);g.sit((.5,.2),(.5,2.0+.25*sin(T*8)),(0,0,0));g.face('sad',0,1,'open');n.e.location=(.3,yb-.30,2.30);Num.__call__(n,0)
        h.walk(T,3.,1.1);h.r.location.y=-1.6+1.7*k
        for i,o in enumerate(SM): q=(T*1.2+i*.1)%1;o.location=(.3+(-1)**i*(.9+.3*q),yb-.2-.9*q,.15+.25*q);o.scale=(.2+.75*q,)*3
        c(ease(k),T)
    return u
def gregst():
    daystreet();h=hero((0,0,0));litup(0,0,1.1);v=Wave((0,-.42,1.42),6);X=word('GREG!',(0,.5,2.75),.72,NR(),ext=.05);c=shake(S3(((0,-1.6,1.45),(0,0,1.5)),((0,-3.3,1.2),(0,0,1.65)),27,focus=at(h),f=2.4),.03)
    def u(k,t,T): h.pose((1.9,-.55),(1.9,-.55),head=(-.16,.02*sin(T*40),0),lean=(-.04,0,0));say(h,'K',T,'shock','open');v(t,7.,.14);X.scale=(max(.001,back(t/.18))*(1+.04*sin(T*50)),)*3;c(ease(k*1.3),T)
    return u
# ------------------------------------------------------------------ 20 21
def tstops():
    daystreet();e=trucky(0,0);SM=[sph((0,0,0),.2,mat('smk',(.85,.85,.85),1.,alpha=.25),None,seg=12) for _ in range(12)];light((-1.2,-4.,2.4),(0,0,1.1),90,.6,(1,.84,.6));w=tw(20,2,'tstops');c=shake(S3(((1.9,-5.2,.8),(.1,0,1.3)),((1.3,-4.5,.9),(.1,0,1.4)),25,focus=(0,0,1.3),f=5.),.01)
    def u(k,t,T):
        q=1-(1-min(1,t/max(.4,w+.15)))**3;e.location.y=6-5.2*q;e.rotation_euler[0]=.05*sin(pi*min(1,t/max(.4,w+.3)))
        for i,o in enumerate(SM): a=(t*1.1+i*.13)%1;o.location=((-1,1)[i%2]*(1.2+.3*a)+.15,e.location.y+.4*(i%3)+.3,.15+.5*a);o.scale=(.3+1.1*a,)*3
        c(ease(k),T)
    return u
def gout():
    daystreet();e=trucky(2.4,0);g=gregg((-.55,.3,0),-.05);litup(0,0,1.2);n=N1(('1',),g,k=.56);b=box((0,0,0),(.52,.40,.40),mat('crt',(.60,.40,.18),.8),None,.015);c=S3(((.5,-4.2,1.2),(-.1,.5,1.4)),((-.2,-3.1,1.4),(-.35,.3,1.5)),27,focus=at(g),f=3.)
    def u(k,t,T): n(0);q=min(1,t/.35);g.r.location=(-.55,lerp(.9,.3,q),.5*(1-q)+.25*sin(pi*q));g.pose((1.2,-.1),(1.2,-.1),head=(0,0,0));b.location=(-.55,g.r.location.y-.58,g.r.location.z+.98);g.face('shock',.2,1,'open');c(ease(k),T)
    return u
def blink_():
    daystreet();e=trucky(3.2,0);g=gregg((0,0,0));litup(0,0,.8);n=N1(('1',),g,k=.95,dz=2.2);R_=light((0,-.8,2.9),(0,0,1.6),0,.3,(1,.08,.05));w=tw(20,8,'blink_');c=S3(((.2,-3.2,1.5),(0,0,1.75)),((0,-2.1,1.7),(0,0,2.02)),28,focus=at(g),f=2.4)
    def u(k,t,T): z=t>w-.3 and sin(T*13)<-.1;n(0);[setattr(o,'hide_render',z) for o in n.O];R_.data.energy=40*max(0,sin(T*13))*(t>w-.3);g.pose((.3,.15),(.3,.15),head=(.04,.05*sin(T*3),0));g.face('sad',0,g.idle(T),'open');c(ease(k),T)
    return u
def face2():
    """both look at each other, nobody says anything"""
    daystreet();e=trucky(4.2,0);h=hero((-.62,0,0),.62);g=gregg((.62,0,0),-.62);litup(0,0,.8);light((1.3,-2.2,2.2),(0,0,1.4),26,.4,(.6,.72,1));n=N1(('1','0'),g,k=.60);w=tw(21,4,'face2');z_=tw(21,6,'face2');c=S3(((.0,-4.0,1.4),(0,0,1.45)),((0,-2.9,1.5),(.05,0,1.6)),27,focus=at(g),f=3.)
    def u(k,t,T): fl=w<t<w+.75;n(int(fl),t,w if fl else w+.75);[(p.pose(*CALM,head=(.08,0,0)),p.face('cry',0,1,'open'),p.tear(T+i*.4,1)) for i,p in enumerate((h,g))];h.look(.7,0);g.look(-.7,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 22: the idea
def idea_():
    daystreet();h=hero((0,0,0));litup(0,0,1.);c=S3(((.2,-2.3,1.5),(0,0,1.56)),((0,-1.4,1.56),(0,0,1.64)),28,focus=at(h),f=1.8);w=tw(22,3,'idea_')
    def u(k,t,T): z=ease((t-w+.35)*5);h.pose((.3,.2),(.3,.2),head=(.12-.18*z,0,0));h.face('shock' if z>.4 else 'sad',.25*z,1,'open',1+.15*z);h.look(0,.5*z-.3);c(ease(k),T)
    return u
def counts_():
    """two little figures: meet, goodbye, meet, goodbye; the number goes down"""
    room((.10,.13,.24),.5,False);world((.10,.14,.30),.6);light((-1.2,-2.6,3.),(0,0,1.),90,.5,(1,.84,.6));a=hero((-1.0,0,0),pi/2-.3);b=gregg((1.0,0,0),-pi/2+.3);V=('4','3','2','1');n=N1(V,None,(0,.3,2.30),.95);S_=max(1.,tw(22,13,'counts_'));c=S3(((.3,-4.6,1.5),(0,0,1.45)),((0,-4.1,1.5),(0,0,1.5)),26,focus=(0,0,1.4),f=3.)
    def u(k,t,T):
        q=min(3.999,4*t/S_);i=int(q);f=q-i;d=.48+.75*abs(cos(pi*f))**2;a.r.location.x=-d;b.r.location.x=d;n(i,t,S_*(i-.0)/4 if i else None);[(p.walk(T,3.,.6),p.face('joy',0,1,'happy' if .3<f<.7 else 'open')) for p in(a,b)]
        if .3<f<.7: a.pose((.2,.1),(1.6,.1));b.pose((1.6,.1),(.2,.1))
        c(k,T)
    return u
def howlong():
    daystreet();h=hero((-.62,0,0),.35);g=gregg((.50,.25,0),-.4);litup(0,0,1.3);n=N1(('1',),g,k=.60);w=tw(22,18,'howlong');F=dust_((-.62,-.2,1.6),(.1,-.1,2.9),36,(1,.66,.15),.02);c=S3(((-.3,-3.5,1.4),(-.10,0,1.5)),((-.1,-2.9,1.5),(-.06,0,1.62)),28,focus=at(h),f=2.2)
    def u(k,t,T): n(0);F(T);e=ease((t-w+.5)*4);h.pose((.4,.3+1.9*e),(.4,.3+1.9*e),head=(-.06*e,.05*sin(T*8),0),z=.05*abs(sin(T*9))*e);h.face('joy',0,1,'open');h.look(.4,.2);g.pose(*CALM);g.face('neutral',0,g.idle(T),'open');g.look(-.7,0);c(ease(k),T)
    return u
# ------------------------------------------------------------------ 23 - 27: the hug
def _hug(d=.38,e=1.2,tr=True):
    daystreet();tr and trucky(4.4,0);h,g=pairhug(0,0,d);litup(0,0,e);return h,g
def hug_():
    h,g=_hug(1.5,1.2);g.r.location.x=.38;n=N1(('1',),g,k=.56);w=tw(23,2,'hug_');c=shake(S3(((-.4,-4.2,1.3),(-.1,0,1.35)),((.05,-3.1,1.4),(0,0,1.48)),27,focus=at(g),f=2.8),.008)
    def u(k,t,T):
        n(0,bob=.0);q=min(1,t/max(.2,w));h.r.location.x=lerp(-2.0,-.38,q)
        if q<1: h.walk(T,3.,1.1);h.arm[0].rotation_euler=(-1.4,-.2,0);h.arm[1].rotation_euler=(-1.4,.2,0);g.pose(*CALM);g.face('shock',0,1,'open')
        else: r=t-w;clasp(h,g,T);g.r.location.x=.38+.10*math.exp(-r*5)*abs(sin(r*14));g.pose((.9,.5),(.9,.5),head=(-.06,0,0));g.face('shock',.3,1,'open')
        h.face('cry',0,1,'shut' if q>=1 else 'open');c(ease(k),T)
    return u
def hugc():
    h,g=_hug(.38,1.);n=N1(('1',),g,k=.50,warm=True);c=S3(((-.7,-2.9,1.5),(0,0,1.5)),((-.10,-2.35,1.55),(.02,0,1.62)),28,focus=at(h),f=2.)
    def u(k,t,T): n(0);clasp(h,g,T);h.face('cry',0,1,'shut');h.tear(T,1);g.face('sad',0,g.idle(T),'open');g.look(-.3,-.1);c(ease(k),T)
    return u
def letgo():
    h,g=_hug(.38,1.1);n=N1(('1',),g,k=.44,warm=True);c=S3(((.7,-2.5,1.5),(.1,0,1.52)),((.45,-2.1,1.52),(.1,0,1.56)),28,focus=at(g),f=2.)
    def u(k,t,T): n(0);clasp(h,g,T);s=.04*sin(T*11);g.pose((.3,.5+.3*abs(sin(T*9))),(.3,.5+.3*abs(sin(T*9))),head=(-.05,s,.55));say(g,'G',T,'neutral','open');g.look(.5,0);h.face('happy',0,1,'shut');c(k,T)
    return u
def no_():
    h,g=_hug(.38,1.1);c=S3(((-.35,-2.1,1.5),(-.30,0,1.55)),((-.32,-1.55,1.55),(-.34,0,1.6)),28,focus=at(h),f=1.8)
    def u(k,t,T): clasp(h,g,T);h.h.rotation_euler=(.02,.08,-.62);say(h,'K',T,'angry','open');h.look(0,0);g.face('neutral',0,1,'open');c(ease(k*2),T)
    return u
def hour_():
    """everybody waits: the driver looks at the clock"""
    h,g=_hug(.38,1.2);p=one_(6,(1.45,.7,0),-.45);m=mama((-1.45,.8,0),.4);n=Num(('1 HOUR',),None,(0,.2,2.65),.50,gold=True);c=S3(((.4,-4.6,1.3),(0,.2,1.5)),((.1,-4.0,1.4),(0,.2,1.6)),26,focus=at(h),f=3.4)
    def u(k,t,T): n(0,t,.05);clasp(h,g,T);h.face('happy',0,1,'shut');g.face('neutral',0,1,'open');p.pose((1.3,-.35),(.2,.1),head=(.2,0,0));p.face('angry',0,1,'open');p.look(-.5,-.6);m.pose((.5,.9),(.5,.9),head=(0,.1,0));m.face('shock',0,1,'open');c(k,T)
    return u
def night_():
    night(0);h,g=pairhug(0,0,.38);light((-1.4,-2.4,2.6),(0,0,1.3),62,.5,(.60,.74,1));light((1.5,-1.7,2.1),(0,0,1.3),30,.4,(1,.66,.28));p=one_(6,(1.35,.55,0),-.3);n=Num(('1 NIGHT',),None,(0,.2,2.65),.50,gold=True);c=S3(((-.4,-4.4,1.4),(0,.1,1.5)),((-.1,-3.9,1.45),(0,.1,1.6)),26,focus=at(h),f=3.2)
    def u(k,t,T): n(0,t,.05);clasp(h,g,T,hd=.2);h.face('happy',0,1,'shut');g.face('neutral',.3,1,'shut');p.pose(*CALM,head=(.4,.05*sin(T*2),0),lean=(.08,0,0));p.face('neutral',.2,1,'shut');c(k,T)
    return u
def week_():
    """spider webs, leaves and a duck on the head"""
    h,g=_hug(.38,1.2);n=Num(('1 WEEK',),None,(0,.2,3.12),.54,gold=True);le=mat('leaf9',(.06,.42,.06),.6);r=random.Random(6)
    for i in range(34): a=i*.55;z=.06+1.35*i/34;sph((.72*cos(a),.46*sin(a)-.06,z),(.11,.045,.08),le,None,(r.uniform(-1,1),r.uniform(-1,1),a),seg=10)
    tube([(.72*cos(i*.55),.46*sin(i*.55)-.06,.04+1.35*i/34) for i in range(34)],.018,mat('stem9',(.05,.25,.04),.8),None);d=lduck(0,0,2.3,.2);d.parent=None;d.location=(-.40,.02,1.98);w_=mat('web9',(.85,.88,.92),.6);p=one_(6,(1.25,.75,0),-.3);bd=sph((0,-.24,-.02),(.20,.10,.30),mat('brd9',(.35,.20,.08),.9),p.h,seg=16);c=S3(((.3,-3.3,1.3),(0,0,1.55)),((.05,-4.4,1.4),(0,.1,1.7)),26,focus=at(h),f=3.2)
    def u(k,t,T): n(0,t,.05);clasp(h,g,T);h.face('happy',0,1,'open');h.look(.3,0);g.face('neutral',0,.6,'open');d.rotation_euler=(0,.08*sin(T*7),.2+.2*sin(T*2));p.pose((.3,.15),(.3,.15),head=(.1,0,0));p.face('neutral',0,.5,'open');c(k,T)
    return u
def fine_():
    h,g=_hug(.38,1.);h.r.location.y=g.r.location.y=.55;h.r.location.x+=.62;g.r.location.x+=.62;m=mama((-.62,-.1,0),.10);litup(-.4,0,1.);c=S3(((.1,-4.0,1.4),(0,0,1.5)),((.05,-3.3,1.5),(.02,0,1.55)),27,focus=at(m),f=2.4)
    def u(k,t,T): clasp(h,g,T);z=k>.45;h.face('joy' if z else 'happy',0,1,'open');h.look(-.6,0);g.face('joy' if z else 'neutral',.3*z,1,'open');s=abs(sin(T*8));m.pose((.5,1.0+.5*s),(.5,1.0+.5*s),head=(-.08,.08*sin(T*9),0));say(m,'M',T,'shock','open');c(ease(k),T)
    return u
# ------------------------------------------------------------------ 28 29: three years
def three_():
    daystreet();h=hero((-.44,0,0),.08);g=gregg((.44,0,0),-.08);sunlit(0,0,1.1);n=N1(('1',),g,k=.60,warm=True);V=('1 YEAR','2 YEARS','3 YEARS');Y=Num(V,None,(0,.4,2.95),.44,gold=True);w=tw(28,3,'three_');q_=tw(28,8,'three_');c=S3(((-.5,-4.6,1.3),(0,0,1.65)),((.15,-3.4,1.4),(.1,0,1.68)),27,focus=at(g),f=2.8)
    def u(k,t,T): i=min(2,int(3*t/max(.3,w+.1)));Y(i,t,(w+.1)*i/3 if i else None);[setattr(o,'hide_render',True) for o in Y.O+Y.B] if t>q_-.1 else None;n(0,t,q_);s=sin(T*7);h.pose((.2,.1),(1.2,-.1+.0*s),z=.03*abs(s));g.pose((1.2,-.1),(.4,1.8+.2*s),z=.03*abs(s));h.face('joy',0,1,'open');g.face('joy',.2,1,'happy' if k>.5 else 'open');c(ease(k),T)
    return u
def sleeps_():
    """his bed: Greg takes all the space"""
    nightroom(1.);bed(0,.25,1.75,(.90,.50,.05));h=hero((-.62,.45,.30));g=gregg((.28,.45,.30));light((-.9,-2.1,2.3),(0,.2,1.4),40,.3,GLOW);Z_=[word('Z',(0,0,0),.20,flat('zz',(.6,.8,1),1.1),None,ext=.01) for _ in range(3)];c=S3(((.4,-3.8,1.7),(-.1,.2,1.5)),((-.1,-2.9,1.65),(-.12,.3,1.62)),27,focus=at(h),f=2.6)
    def u(k,t,T):
        g.pose((.5,1.45),(.5,1.5),head=(-.10,.35+.03*sin(T*2),0));g.face('neutral',.35+.3*abs(sin(T*3)),1,'shut');h.pose(*CALM,head=(.02,-.20,0));h.face('neutral',0,.55,'open');h.look(.6,0)
        for i,o in enumerate(Z_): q=(T*.6+i/3)%1;o.location=(.5+.35*q,.1,1.95+.6*q);o.scale=(max(.01,sin(pi*q)),)*3
        c(ease(k),T)
    return u
def eats_():
    room((.50,.30,.16),1.);kl(0,0,.9);box((0,-.35,.80),(2.1,.75,.08),mat('sbdw',(.55,.34,.18),.6),None,.02);h=hero((-.52,.30,0),.35);g=gregg((.48,.30,0),-.05);z=pz((.48,-.45,1.1),.62);p=cyl((-.52,-.38,.85),.28,.02,mat('vilpl',(.90,.90,.92),.3),None,v=26);c=S3(((-.4,-3.7,1.6),(0,0,1.4)),((.05,-2.9,1.6),(0,0,1.45)),27,focus=at(g),f=2.8)
    def u(k,t,T): s=abs(sin(T*9));g.pose((1.4,-.15),(1.4,-.15),head=(.10+.08*s,0,0));g.face('joy',.7*s,1,'happy');z.rotation_euler=(.6,0,0);z.location.z=1.13+.03*s;h.pose((.9,.3),(.9,.3),head=(.02,0,0));h.face('angry',0,1,'open');h.look(.8,0);c(ease(k),T)
    return u
def _bath():
    """cut through the house: the toilet on the left, a wall with a door, Greg on the right"""
    WL[0]=1;air(None,0);world((.24,.30,.40),.6);box((0,-2,-.05),(10,7,.1),mat('hf',(.40,.21,.10),.6),None,0);box((-3.,1.40,2.6),(6,.2,5.4),mat('vilwb',(.30,.56,.60),.8),None,0);box((3.,1.40,2.6),(6,.2,5.4),mat('vilwo',(.60,.38,.20),.9),None,0);[box((-2.9+.42*i,1.29,z),(.40,.02,.40),mat('tile9',(.70,.86,.88),.25),None,.01) for i in range(7) for z in(.22,.64,1.06)];box((0,.35,1.5),(.12,2.0,3.0),mat('vils',(.80,.76,.68),.7),None,.01);box((0,-.66,1.2),(.16,.06,2.4),mat('sbdq',(.45,.20,.08),.6),None,.01)
    w=mat('wcw',(.92,.92,.94),.2);cyl((-.85,.55,.24),.20,.48,w,None,v=28,r2=.30);cyl((-.85,.50,.50),.36,.08,w,None,v=32);box((-.85,1.05,.85),(.72,.30,.62),w,None,.05);light((-1.,-2.6,2.9),(-.8,.3,1.1),75,.5,(.85,.94,1));light((1.2,-2.6,2.8),(.8,.2,1.2),75,.5,(1,.80,.5))
def _seat(h): h.sit((1.05,-.25),(1.05,-.25),(.08,0,0));h.r.location.z=.02
def toil_():
    _bath();h=hero((-.85,.42,.0),.05);g=gregg((.72,.10,0),-.20);n=N1(('1',),g,k=.46,warm=True);c=S3(((1.9,-3.6,1.5),(.9,.2,1.35)),((.0,-4.3,1.4),(-.05,.2,1.35)),26,focus=at(g),f=3.6)
    def u(k,t,T): n(0);h.sit((1.05,-.25),(1.05,-.25),(.10,0,0));h.face('neutral',0,1,'open');h.look(0,-.3);g.pose((.3,.15),(.9,-.3),.0,.25*abs(sin(T*7)),head=(0,.06*sin(T*3),.0));g.face('happy',0,g.idle(T),'open');g.look(-.5,0);c(ease(k*1.2),T)
    return u
def donebro():
    _bath();h=hero((-.85,.42,.0),.25);g=gregg((.62,.10,0),-.75);n=N1(('1',),g,k=.46,warm=True);c=S3(((.0,-4.0,1.4),(-.05,.2,1.35)),((-.05,-3.4,1.45),(-.1,.2,1.38)),27,focus=at(h),f=3.4)
    def u(k,t,T): n(0);g.r.rotation_euler[2]=-.9;s=abs(sin(T*11))*(t<.35);g.pose((1.6-.3*s,.1),(.3,.15),head=(0,.18,0));say(g,'G',T,'happy','open');g.look(-.8,0);h.sit((1.05,-.25),(1.05,-.25),(.02,0,.1));h.face('angry',0,1,'open');h.look(.9,0);c(k,T)
    return u
# ------------------------------------------------------------------ 30 31: the door of Bob
def busf():
    daystreet();e=emp((0,1.6,0));b=bus((0,1.6,0));p=finn((-.30,.60,0),.1);light((-1.6,-3.2,2.6),(0,.5,1.2),110,.6,(1,.82,.55));ph=emp((.02,-.05,-.60),p.arm[1],(1.4,0,0));box((0,0,0),(.24,.02,.24),mat('phw',(.93,.88,.76),.8),ph,.004);c=S3(((.9,-5.4,1.4),(0,1,1.45)),((.1,-4.3,1.4),(-.1,1,1.45)),26,focus=at(p),f=4.)
    def u(k,t,T): p.r.location=(-1.5+1.4*min(1,k*1.2),.55,0);p.walk(T,1.3,.4);p.r.rotation_euler[2]=.9*(1-ease((k-.7)*4))+.1;p.face('happy' if k>.6 else 'neutral',0,p.idle(T),'open');p.look(.3,.1);c(ease(k),T)
    return u
def kdoor():
    frontwall((.40,.30,.44));door_((0,1.24,.0),(.10,.26,.36),num=1);p=finn((.15,.35,0),pi-.6);light((-1.4,-2.3,2.5),(0,.4,1.3),60,.5,(1,.82,.55));w=tw(30,8,'kdoor');c=S3(((-1.1,-3.2,1.4),(.05,.5,1.4)),((-.7,-2.3,1.5),(.08,.5,1.5)),28,focus=at(p),f=2.6)
    def u(k,t,T): s=abs(sin((t-w)*12))*(w<t<w+.8);p.pose((.2,.1),(1.75-.28*s if t>w-.3 else .3+1.45*ease(t*3),-.1),head=(.10,0,.15));p.face('sad',0,1,'open');c(ease(k),T)
    return u
def late_():
    """the door opens"""
    frontwall((.40,.30,.44));d=door_((0,1.24,.0),(.10,.26,.36),num=1);d.rotation_euler[2]=-1.9;b=bob((.05,.72,0),-.10);p=finn((-.85,-.30,0),pi*.72);L=light((.6,-1.9,2.4),(0,.6,1.4),55,.5,(1,.82,.55));n=N1(('1',),b,k=.56,warm=True);c=S3(((.5,-3.4,1.5),(-.05,.4,1.45)),((.15,-2.2,1.55),(.02,.5,1.62)),28,focus=at(b),f=2.4)
    def u(k,t,T): n(0,t,.1);b.pose((.3,.35),(.3,.35),head=(-.02,.05*sin(T*2),0));say(b,'B',T,'happy','open');b.look(-.6,0);b.tear(T,.8);p.pose(*CALM,head=(.06,0,0));c(ease(k),T)
    return u
# ------------------------------------------------------------------ 32
def nonum():
    """the numbers go out, one after the other"""
    daystreet();P_=[one_(i*3+1,(-1.6+1.05*i,.5*(i%2),0),0) for i in range(4)]+[rosa3((-.6,2.2,0)),one_(5,(1.0,2.4,0))];litup(0,0,1.3);V=(12,340,1,67,5,80);X=[N1((v,),p,k=.50) for v,p in zip(V,P_)];w=tw(32,5,'nonum');c=S3(((-.5,-4.8,1.5),(0,.5,1.5)),((.2,-4.2,1.5),(0,.5,1.55)),26,focus=(0,0,1.4),f=3.6)
    def u(k,t,T): [n(0,on=1-ease((t-w+.35-.10*i)*6)) for i,n in enumerate(X)];[(p.walk(T+i*.3,1.1,.3),p.face('neutral' if i%2 else 'happy',0,p.idle(T+i),'open')) for i,p in enumerate(P_)];c(ease(k),T)
    return u
def somebody_():
    """two old men who do not let go either"""
    daystreet();a=finn((-.39,0,0),.80);b=bob((.39,0,0),-.80);light((-1.5,-2.5,2.4),(0,0,1.3),75,.5,(1,.72,.38));n=N1(('1',),b,k=.60,warm=True);w=tw(32,13,'somebody_');F=dust_((0,-.1,.9),(0,.1,2.9),40,(1,.66,.15),.02);c=S3(((.5,-3.8,1.3),(0,0,1.4)),((.1,-2.9,1.45),(0,0,1.58)),27,focus=at(a),f=2.6)
    def u(k,t,T): F(T);n(0,t,w);clasp(a,b,T);a.face('cry',0,1,'shut');a.tear(T,1);b.face('joy',0,1,'happy');c(ease(k),T)
    return u
def whohug():
    """they open their arms for the viewer"""
    daystreet();h=hero((-.74,.1,0),.08);g=gregg((.74,.1,0),-.08);l=lily((.0,-.40,0));m=mama((.02,.95,0));sunlit(0,0,1.2);w=tw(32,18,'whohug');c=S3(((0,-4.6,1.6),(0,0,1.4)),((0,-3.6,1.65),(0,0,1.45)),25,focus=at(h),f=4.)
    def u(k,t,T): e=ease((t-.15)*3);[(p.pose((.2,.1) if i==1 else (.7*e+.1,(.55 if i<2 else 1.05)*e+.1),(.2,.1) if i==0 else (.7*e+.1,(.55 if i<2 else 1.05)*e+.1),head=(-.03,.06*sin(T*3+i),0)),p.face('joy',0,1,'happy' if (t>w and i%2) else 'open')) for i,p in enumerate((h,g,l,m))];c(ease(k),T)
    return u
for _s in SH: globals()[_s[2]]=_wrap(globals()[_s[2]])
