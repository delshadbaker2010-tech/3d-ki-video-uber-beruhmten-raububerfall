"""shots of "invis" """
import math
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from truth_shots import board
from future_shots import kitchen,hugpair,runner
from six_shots import gcake
KEEP=('nose', 'gramps', 'sawit', 'guys')
STILL=('sawit', 'plan')
SH=[(0,0,'open_'),(0,5,'turns'),(1,0,'clothes'),(2,0,'teach'),(3,0,'gramps'),(4,0,'greg1'),(5,0,'cant'),(6,0,'wecan'),(7,0,'mom1'),(8,0,'never'),(9,0,'ask'),(10,0,'dishes'),(11,0,'plan'),(11,5,'flour'),(12,0,'ghosty'),(13,0,'paint'),(14,0,'nopaint'),(15,0,'gaveup'),(15,8,'hug'),(16,0,'sawit'),(17,0,'why_'),(18,0,'beaut'),(19,0,'notold'),(20,0,'nobody'),(21,0,'told'),(21,6,'cameback'),(22,0,'nose'),(23,0,'eighteen'),(24,0,'guys'),(25,0,'huss')]
class Inv:
    """grown-up whose skin and hair are invisible (v=0) or come back (v=1); clothes, hats and glasses stay"""
    def __init__(s,p):
        s.p=p;s.v=None;g=p.mats.get(('head','gl'));s.keep=[o for o in p.obj['head'] if g and o.data.materials and o.data.materials[0]==g]
        sk=[p.mats.get(('arms','h'))]+([p.mats['legs','p']] if tuple(round(x,3) for x in bs(p.mats['legs','p'])['Base Color'].default_value[:3])==tuple(round(x,3) for x in bs(p.mats['head','k'])['Base Color'].default_value[:3]) else []);s.sk=sk;s.so=[o for q in('arms','legs') for o in p.obj[q] if o.data.materials and o.data.materials[0] in sk];s(0)
    def __call__(s,v):
        p=s.p;p.fade(v,'head')
        for o in s.keep: o['z']=0;p.vis(o)
        if s.keep: i=bs(s.keep[0].data.materials[0]);i['Alpha'].default_value=1;i['Emission Strength'].default_value=0
        for m in s.sk: bs(m)['Alpha'].default_value=v
        for o in s.so: o['z']=int(v<.015);p.vis(o)
def bow(p,c=(.85,.10,.20)): e=emp((.16,-.10,.60),p.h);m=mat('bow',c,.7);[box((.12*d,0,0),(.20,.10,.17),m,e,.04,(0,.35*d,0)) for d in(-1,1)];sph((0,-.02,0),.06,m,e,seg=14);return e
def imom(loc=(0,0,0),rz=0,**k): p=mom(loc,rz,**k);bow(p);return p,Inv(p)
def igp(loc=(0,0,0),rz=0,**k): p=grandpa(loc,rz,**k);h=emp((0,0,.55),p.h);m=mat('gcap',(.30,.20,.12),.9);box((0,.02,0),(.64,.58,.12),m,h,.05);box((0,-.30,-.03),(.42,.20,.05),m,h,.02);return p,Inv(p)
def iX(L): 
    R=[]
    for i,l,r_ in L: p=folk(i,l,r_,**(dict(hat='cap') if i==0 else {}));i in(1,4,5,6) and bow(p,((.2,.45,.8),(.95,.6,.1),(.3,.6,.3))[i%3]);R.append((p,Inv(p)))
    return R
def open_():
    square();h=captain();X=iX([(0,(-.95,1.,0),.2),(1,(.95,1.,0),-.2),(2,(0,1.9,0),0),(4,(-1.5,2.3,0),.2),(5,(1.5,2.3,0),-.2)]);c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34)
    def u(k,t,T): a=back(t/.35);[p.pose((.3,.8+.5*sin(T*8+i)),(.3,.8-.5*sin(T*8+i)),z=.05*bounce(T+i*.2,2)) for i,(p,_) in enumerate(X)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def turns():
    kitchen(ch=False);p=folk(2,(0,-.35,0));i=Inv(p);i(1);gc=gcake('18') if 0 else None;w=word('18',(0,.5,2.55),.5,mat('w18',(1,.78,.15),.5,emit=.8),ext=.04);D=Dust((0,-.4,1.2),60,(.4,.3,.8),(.6,.85,1),9);c=S_(((0,-3.9,1.4),(0,-.3,1.4)),((0,-3.5,1.4),(0,-.3,1.4)),38)
    def u(k,t,T): v=1-ease((k-.45)*3.2);i(round(v,2));D(T,2.*max(0,1-abs(k-.6)*4));p.pose((.3,.3),(.3,1.9 if k<.5 else .3+.8*ease(k*3-1.6)));p.face('joy' if k<.45 else 'shock',.4);c(k,T)
    return u
def clothes():
    square(ox=.5);X=iX([(0,(-.75,-.2,0),1.2),(1,(.8,.3,0),-1.2),(5,(-.2,1.2,0),1.3),(4,(.6,2.,0),-1.3)]);c=S_(((.2,-4.4,1.4),(0,0,1.15)),((0,-4.0,1.4),(0,0,1.15)),38);d=[1,-1,1,-1]
    def u(k,t,T): [(p.walk(T+i*.23,1.6,.45),setattr(p.r.location,'x',p.x0.x+d[i]*(k-.5)*1.2)) for i,(p,_) in enumerate(X)];c(k,T)
    return u
def teach():
    board('= 4');p=folk(1,(0,-.1,0),0,glasses=True);Inv(p);st=box((0,-.12,-.75),(.03,.03,.7),mat('stk',(.70,.45,.2),.7),p.arm[1],0);c=S_(((.1,-3.8,1.4),(0,0,1.3)),((0,-3.4,1.4),(0,0,1.32)),38)
    def u(k,t,T): p.pose((.3,.5),(.4,2.2+.15*sin(T*8)),head=(0,.10*sin(T*5),.2*sin(T*3)));c(k,T)
    return u
def gramps():
    p=living();h=emp((0,0,.55),p.h);m=mat('gcap',(.30,.20,.12),.9);box((0,.02,0),(.64,.58,.12),m,h,.05);box((0,-.30,-.03),(.42,.20,.05),m,h,.02);Inv(p);b=captain((-.75,-.30,0),.5);g=mug(p.arm[1],(0,-.17,-.5));c=S_(((-.1,-3.9,1.3),(0,0,1.2)),((-.05,-3.4,1.3),(-.02,0,1.22)),38)
    def u(k,t,T): p.sit((.8,.05),(1.5+.1*sin(T*3),-.1),head=(.03,.06*sin(T*2),.2*sin(T*1.5)));b.pose((.1,.1),(1.1,.3) if k<.6 else (2.1,-.3),head=(0,.10*ease(k*3-1.8),.0));say(b,'K',T,'happy' if k<.6 else 'neutral');b.look(.7,.1);c(k,T)
    return u
def greg1():
    square();g=greg((0,0,0));c=S_(((.1,-3.7,1.2),(0,0,1.12)),((0,-3.3,1.2),(0,0,1.15)),38)
    def u(k,t,T): g.pose((.9,-.55),(.9,-.55),head=(-.08,.05*sin(T*4),0));g.face('happy',0,g.idle(T));g.look(-.5,.3);c(k,T)
    return u
def cant():
    square();g=greg((0,0,0));c=S_(((0,-3.2,1.2),(0,0,1.18)),((0,-2.6,1.2),(0,0,1.2)),38)
    def u(k,t,T): g.pose((.4,.2),(1.9,-.1),head=(0,0,.35*sin(T*8)));g.arm[1].rotation_euler=(-2.1,0,.5*sin(T*12));say(g,'R',T,'joy',eyes='shut' if k>.5 else 'open');c(k,T)
    return u
def wecan():
    square();g=greg((.05,.1,0));h=captain((-.85,-.1,0),.6);X=[folk(6,(.95,.2,0),-.5)];c=S_(((0,-3.9,1.3),(0,0,1.15)),((0,-3.5,1.3),(0,0,1.17)),38)
    def u(k,t,T): g.pose((.4,.3),(.4,.3),head=(.1*ease(k*2-.8),0,0));g.face('joy' if k<.45 else 'sad',0,1,'shut' if k<.45 else 'open');h.pose((.1,.1),(.1,.1),head=(0,.05,0));say(h,'K',T,'neutral');h.look(.8);X[0].pose((.9,-.5),(.9,-.5));X[0].face('neutral',0,X[0].idle(T));X[0].look(-.8);c(k,T)
    return u
def mk(loc=(.35,-.4,0),rz=-.15,win='day',key=1.): kitchen(win,key,ch=False);return imom(loc,rz)
def mom1():
    m,i=mk((.15,-.4,0),0);pl=emp((0,-.14,-.52),m.arm[1],(1.4,0,0));cyl((0,0,0),.18,.03,mat('ktw',WHITE,.5),pl);h=captain((-.80,-.55,0),.4);c=S_(((0,-4.1,1.4),(-.1,0,1.3)),((0,-3.7,1.4),(-.1,0,1.3)),38)
    def u(k,t,T): m.pose((1.3,-.2+.2*sin(T*7)),(1.3,-.2),head=(.06,.05*sin(T*3),0));h.pose((.1,.1),(1.2,.3));say(h,'K',T,'happy');h.look(.6,.4);c(k,T)
    return u
def never():
    m,i=mk((.55,.1,0),-.2,'dusk');h=captain((-.35,-.55,0),.35);c=S_(((-.1,-3.6,1.3),(-.1,0,1.2)),((-.25,-2.8,1.3),(-.25,0,1.2)),38)
    def u(k,t,T): m.pose((.3,.2),(.3,.2),head=(.05,0,0));h.pose(head=(-.06,.04,.25));say(h,'K',T,'sad');h.look(.7,.6);c(k,T)
    return u
def ask():
    m,i=mk((.45,-.35,0),-.45);h=captain((-.45,-.5,0),.55);c=S_(((0,-3.7,1.3),(0,0,1.2)),((-.05,-3.3,1.3),(-.03,0,1.22)),38)
    def u(k,t,T): h.pose((.1,.1),(1.3,-.1),head=(-.10,.05,0));say(h,'K',T,'neutral');h.look(.8,.7);m.pose((1.2,-.2),(1.2,-.2),head=(.10,0,.1));c(k,T)
    return u
def dishes():
    m,i=mk((0,-.45,0),0);P_=[(emp((.0,-.15,-.50+.0),m.arm[0],(1.45,0,0)))];[cyl((0,0,.05*j),.20-.004*j,.035,mat('ktw' if j%2 else 'dsh',WHITE if j%2 else (.35,.60,.80),.5),P_[0],bev=.01) for j in range(9)];c=S_(((0,-3.7,1.4),(0,0,1.4)),((0,-3.2,1.4),(0,0,1.42)),38)
    def u(k,t,T): m.pose((1.45,-.25),(1.45,-.25),head=(.04,.12*sin(T*6),.1*sin(T*4)),z=.02*bounce(T,3));P_[0].rotation_euler=(1.45,.08*sin(T*5),0);c(k,T)
    return u
def plan():
    from truth_shots import nightroom
    room((.40,.42,.62),(.24,.17,.15),low=(.28,.30,.48),win=None,key=.9);b=box((0,1.9,2.55),(1.7,.05,1.2),mat('envw',(.80,.68,.46),.9),None,.01);T_=['PLAN','1. FLOUR','2. PAINT'];[setattr(word(q,(0,1.86,2.90-.33*i),.24,mat('ktx',INK),None,ext=.004).data,'offset',.006) for i,q in enumerate(T_)];h=captain((-.2,-.1,0),.2);c=S_(((0,-4.0,1.4),(0,0,1.5)),((0,-3.6,1.4),(0,0,1.5)),38)
    def u(k,t,T): h.pose((.9,-.6),(.9,-.6),head=(.06,.04*sin(T*4),0));say(h,'K',T,'angry' if k<.5 else 'happy');h.look(.4*sin(T*3));c(k,T)
    return u
def flour():
    m,i=mk((.40,-.35,0),-.35);h=captain((-.55,-.5,0),.6);b=box((0,-.12,-.60),(.26,.20,.34),mat('bagf',(.92,.90,.84),.9),h.arm[1],.05);D=Dust((.30,-.45,1.2),90,(.8,.4,1.4),(.97,.96,.92),12);c=S_(((0,-3.8,1.3),(0,0,1.25)),((0,-3.4,1.3),(0,0,1.25)),38)
    def u(k,t,T): x=ease(k*2.4);h.pose((.5,.3),(-.8+2.6*x,.1),lean=(.2*x,0,0));say(h,'K',T,'joy',eyes='open');D(t*1.2,3.*(k>.35));m.pose((.4,1.4*(k>.4)),(.4,1.4*(k>.4)));c(k,T)
    return u
def white(m,i,c=(.93,.92,.88)):
    i(1)
    for (q,n),a in m.mats.items():
        if n not in('ink','wh','mo','to','gl'): bs(a)['Base Color'].default_value=(*c,1)
def ghosty():
    m,i=mk((.10,-.40,0),0);white(m,i);D=Dust((.1,-.4,.8),40,(.7,.4,1.6),(.97,.96,.92),7);h=captain((-.85,-.1,0),.5);c=S_(((0,-3.6,1.4),(0,0,1.35)),((.05,-3.0,1.4),(.05,0,1.4)),38)
    def u(k,t,T): D(T,1);x=k>.55;m.pose((.6,.5) if not x else (.5,.7),(.6,.5) if not x else (.5,.7),head=(.06,0,.06*sin(T*20)*x));m.face('angry' if x else 'shock',0);h.pose((1.6,-.4),(1.6,-.4),z=-.10);h.face('shock',tk('K',T));h.look(.7,.4);c(k,T)
    return u
def paint():
    m,i=mk((.40,-.35,0),-.35);h=captain((-.55,-.5,0),.6);b=emp((0,-.14,-.58),h.arm[1],(-1.2,0,0));cyl((0,0,0),.15,.26,mat('buck',(.15,.40,.75),.4),b,r2=.18);col=((.95,.15,.25),(.15,.65,.90),(1,.75,.10),(.25,.75,.35),(.65,.25,.80));O=[sph((0,0,0),.07+.02*(j%3),mat('pnt%d'%(j%5),col[j%5],.3),None,seg=14) for j in range(18)];c=S_(((0,-3.8,1.3),(0,0,1.25)),((0,-3.4,1.3),(0,0,1.25)),38)
    def u(k,t,T):
        x=ease(k*2.4-.3);h.pose((.5,.3),(-.6+2.4*x,.1),lean=(.2*x,0,0));say(h,'K',T,'joy',eyes='open');m.pose((.4,1.5*(k>.5)),(.4,1.5*(k>.5)))
        for j,o in enumerate(O): q=max(0,min(1,k*2.4-.8-.02*j));o.location=(lerp(-.4,.40+.35*sin(j*2.1),q),-.6,lerp(1.3,1.2+.55*cos(j*1.7),q)+.4*sin(pi*q));o.scale=(.08*(q>0)+.02*(j%3)*(q>0)+.001,)*3
        c(k,T)
    return u
def nopaint():
    kitchen(ch=False);col=((.95,.15,.25),(.15,.65,.90),(1,.75,.10),(.25,.75,.35),(.65,.25,.80));h=captain((-.05,-.45,0));r=random.Random(5);[sph((r.uniform(-1.6,1.6),1.92,r.uniform(.4,2.8)),(r.uniform(.06,.20),.02,r.uniform(.06,.20)),mat('pnt%d'%(j%5),col[j%5],.3),None,seg=16) for j in range(38)];[sph((r.uniform(-.27,.27),-.175-.0,r.uniform(.05,.45)),(.06,.03,.06),mat('pnt%d'%(j%5),col[j%5],.3),h.t,seg=12) for j in range(7)];[sph((x,-.28,z),(.06,.02,.05),mat('pnt%d'%j,col[j],.3),h.h,seg=12) for j,(x,z) in enumerate(((-.22,.42),(.24,.10),(.05,.05)))];br=emp((0,-.15,-.52),h.arm[1],(1.0,0,0));cyl((0,0,0),.02,.4,mat('stk',(.70,.45,.2),.7),br);c=S_(((0,-3.4,1.35),(0,0,1.25)),((0,-2.9,1.35),(0,0,1.25)),38)
    def u(k,t,T): h.pose((.1,.1),(.9,.0));say(h,'K',T,'neutral');h.look(.7*sin(T*2.2),0);c(k,T)
    return u
def gaveup():
    m,i=mk((.55,.0,0),-.3,'night',.7);h=captain((-.35,-.5,0),.2);light((-.6,-2.2,1.9),(0,0,1.1),20,.4,(1,.75,.45));c=S_(((0,-3.8,1.3),(0,0,1.15)),((-.1,-3.2,1.3),(-.1,0,1.15)),38)
    def u(k,t,T): h.pose((.05,.05),(.05,.05),head=(.18,0,0));say(h,'K',T,'sad');h.look(0,-.8);h.tear(T,.8*(k>.4));m.pose((.4,.1),(.8,.0),head=(.10,0,.1));c(k,T)
    return u
def hugs(v0,v1): 
    m,i=mk((.40,-.30,0),-.45,'night',.7);h=captain((-.34,-.52,0),.70);light((-.6,-2.2,1.9),(0,0,1.1),20,.4,(1,.75,.45));return m,i,h
def hug():
    m,i,h=hugs(0,0);c=S_(((0,-3.6,1.3),(0,0,1.15)),((0,-3.1,1.3),(0,0,1.18)),38)
    def u(k,t,T): x=ease(t/.4);h.r.location.x=-.99+.65*x;hugpair(m,h,T,x);say(h,'K',T,'cry',eyes='shut');h.tear(T,1);c(k,T)
    return u
def sawit():
    m,i,h=hugs(0,1);D=Dust((.2,-.4,1.),70,(.7,.4,1.6),(1,.82,.45),6);c=S_(((0,-3.1,1.3),(.05,0,1.25)),((.05,-2.5,1.45),(.10,0,1.42)),38)
    def u(k,t,T): i(round(ease(k*1.5-.1),2));D(T,1.5);hugpair(m,h,T);h.face('shock' if k>.35 else 'cry',tk('K',T));h.h.rotation_euler=(-.2*ease(k*2),.05,-.1);h.look(.7,.9);m.face('happy',0,1);m.look(-.5,-.5);c(k,T)
    return u
def why_():
    m,i,h=hugs(1,1);i(1);c=S_(((.05,-2.9,1.5),(.12,0,1.45)),((.12,-2.4,1.5),(.18,0,1.48)),38)
    def u(k,t,T): hugpair(m,h,T);say(m,'M',T,'neutral');m.look(-.6,-.5);h.face('shock',0);h.look(.7,.9);c(k,T)
    return u
def beaut():
    m,i,h=hugs(1,1);i(1);D=Dust((0,-.4,1.),50,(.9,.4,1.6),(1,.82,.45),6);c=S_(((0,-3.3,1.3),(0,0,1.25)),((0,-2.7,1.35),(0,0,1.3)),38)
    def u(k,t,T): D(T,1);hugpair(m,h,T);say(h,'K',T,'happy');h.look(.7,.8);h.tear(T,.8);m.face('happy',0,m.idle(T),'happy' if k>.6 else 'open');m.tear(T,ease(k*2-.5));c(k,T)
    return u
def notold():
    pier('dusk');bench();X=iX([(2,(-.45,.26,.28),.1)]);p=grandpa((.42,.26,.28),-.1);Inv(p);c=S_(((.2,-4.0,1.4),(0,0,1.15)),((0,-3.6,1.4),(0,0,1.17)),39)
    def u(k,t,T): X[0][0].sit((.5,.05),(.5,.05),head=(.12,0,0));p.sit((.5,.05),(.5,.05),head=(.12,.03*sin(T),0));c(k,T)
    return u
def nobody():
    square('dusk',ox=.5);X=iX([(1,(0,0,0),0)]);K_=[captain((-1.0,-.4,0),1.4),folk(6,(1.0,-.5,0),-1.4)];Q=[box((0,-.12,-.52),(.14,.04,.24),mat('ktx',INK),p.arm[1],.02) for p in K_];[box((0,-.145,-.52),(.12,.01,.20),mat('scr',(.5,.8,1),.4,emit=1.5),p.arm[1],0) for p in K_];light((0,-2.4,2.),(0,0,1.),30,.6,(1,.85,.65));c=S_(((0,-4.3,1.4),(0,0,1.15)),((0,-3.8,1.4),(0,0,1.17)),38)
    def u(k,t,T): a=ease(k*2)-ease(k*2-1);X[0][0].pose((1.3*a,.3+.4*a),(1.3*a,.3+.4*a),head=(.14*ease(k*2-1),0,0));[(p.walk(T+i*.3,1.4,.35),setattr(p.r.location,'x',p.x0.x+(1 if i==0 else -1)*(-.15-.5*k)),setattr(p.arm[1],'rotation_euler',(-1.4,.2,0)),p.face('neutral',0,p.idle(T)),p.look(0,-.9)) for i,p in enumerate(K_)];c(k,T)
    return u
def told():
    square('dusk',ox=.6);h=captain((0,-.2,.30));box((0,-.2,.15),(.7,.5,.30),mat('crate',(.60,.36,.15),.85),None,.04);X=[folk(6,(-.95,-.5,0),2.2),folk(4,(.95,-.5,0),-2.2,scale=.8) if 0 else folk(4,(.95,-.5,0),-2.2)];light((0,-2.6,2.),(0,0,1.),36,.6,(1,.85,.65));c=S_(((0,-4.6,1.5),(0,0,1.3)),((0,-4.1,1.5),(0,0,1.32)),38)
    def u(k,t,T): h.pose((.5,1.6+.3*sin(T*8)),(.5,1.6-.3*sin(T*8)));say(h,'K',T,'joy',eyes='open');[p.face() for p in X];c(k,T)
    return u
def cameback():
    square('dusk',ox=.6);L=[(folk(0,(-.34,.05,0),-.4),captain((-1.0,-.12,0),.7)),(folk(1,(1.02,.05,0),-.4),folk(5,(.40,-.12,0),.7)),(folk(2,(.40,1.5,0),-.4),folk(4,(-.25,1.3,0),.7))];V=[Inv(p) for p,_ in L];D=Dust((0,0,1.),90,(2.2,1.,1.8),(1,.82,.45),6);light((0,-2.6,2.2),(0,0,1.),40,.7,(1,.80,.55));c=S_(((.1,-4.8,1.5),(-.05,0,1.2)),((0,-4.3,1.5),(-.05,0,1.22)),38)
    def u(k,t,T): D(T,1.4);[v(round(ease(k*2.2-.25*i),2)) for i,v in enumerate(V)];[(hugpair(p,q,T),p.face('happy',0,1,'happy'),q.face('happy',0,1,'happy')) for p,q in L];say(L[0][1],'K',T,'happy',eyes='shut') if 0 else None;c(k,T)
    return u
def nose():
    p=living();h=captain((-.62,-.35,0),.45);n=sph((0,-.10,-.02),(.10,.13,.10),mat('nos',(.90,.42,.30),.5),p.f,seg=24);c=S_(((-.05,-3.5,1.3),(-.02,0,1.25)),((.05,-2.9,1.35),(.08,0,1.32)),38)
    def u(k,t,T): x=k>.55;n.scale=tuple(q*(1+.25*bounce(T,3)*x) for q in(.10,.13,.10));p.sit((.8,.05),(.8,.05) if not x else (2.0,-.45),head=(.03,.05*sin(T*3),.1));p.face('joy',.0,eyes='open');p.look(-.6,-.3);h.pose((.1,.1),(1.4,.2),head=(-.08,0,0));say(h,'K',T,'joy',eyes='open');h.look(.7,.6);c(k,T)
    return u
def gparty():
    kitchen(ch=False);g=greg((0,.75,0) if 0 else (0,-.35,0),0,hat='party');i=Inv(g);w=word('18',(0,.6,2.65),.5,mat('w18',(1,.78,.15),.5,emit=.8),ext=.04);return g,i
def eighteen():
    g,i=gparty();i(1);f=confetti(60);D=Dust((0,-.4,1.2),60,(.4,.3,.8),(.6,.85,1),9);c=S_(((0,-3.9,1.4),(0,-.3,1.4)),((0,-3.4,1.4),(0,-.3,1.4)),38)
    def u(k,t,T): f(T);i(round(1-ease(k*3.2-2.),2));D(T,2.*max(0,1-abs(k-.8)*4));g.pose((.3,2.1),(.3,2.1),z=.06*bounce(T,2.4));g.face('joy' if k<.75 else 'shock',.4);c(k,T)
    return u
def guys():
    g,i=gparty();X=[captain((-.85,-.1,0),.4),folk(6,(.9,.0,0),-.4),folk(4,(-1.25,.5,0),.4)];c=S_(((0,-4.0,1.4),(0,-.2,1.25)),((0,-3.5,1.4),(0,-.2,1.25)),38)
    def u(k,t,T): x=ease(k*3-.8);g.pose((1.5*x,.4),(1.5*x,.4),head=(0,0,.4*sin(T*5)),z=.04*bounce(T,3));[(p.pose((.1,.1),(.1,.1)),p.face('neutral' if k<.5 else 'shock',0,p.idle(T)),p.look((1 if p.x0.x<0 else -1)*(.6 if k<.5 else -.7))) for p in X];c(k,T)
    return u
def huss():
    from future_shots import Run
    r_=Run('day');[setattr(o,'hide_render',True) for o in r_.e.children_recursive];g=greg((.35,2.6,0),0,hat='party');Inv(g);X=[folk(6,(-.78,.55,0)),folk(4,(.80,.7,0))];W=[word('HUSS!',(x_,.2,z),.25,mat('hs%d'%i,(1,.80,.15),.5,emit=.9)) for i,(x_,z) in enumerate(((-.46,2.05),(.05,2.32),(.48,2.02)))];ws=[w for a,w in ENV['J'][25]['w']] if 0 else None;c=S_(((.2,-4.4,1.2),(0,0,1.12)),((0,-3.9,1.2),(0,0,1.15)),38)
    def u(k,t,T):
        r_(T);say(r_.h,'K',T,'shock');q0=T*2*pi*2.3
        for i,p in enumerate(X+[g]): q=sin(q0+1.3*i+1);p.pose((1.3*q,.15),(-1.3*q,.15),-1.0*q,1.0*q,lean=(.28,.05*q,0),z=.10*abs(cos(q0+1.3*i)));p.face('shock',.3)
        g.pose((1.7,.5),(1.7,.5),-sin(q0),sin(q0),lean=(.2,0,0),z=.1*abs(cos(q0)));g.r.location.y=2.8-.9*k
        [setattr(w,'scale',(max(.001,back((k-.05-.24*i)*6)),)*3) for i,w in enumerate(W)];c(k,T)
    return u
