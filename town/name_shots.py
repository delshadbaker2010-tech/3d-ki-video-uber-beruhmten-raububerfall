"""shots of "name" """
from town import *
import math
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from truth_shots import board
from window_shots import mkhat
KEEP=('hi', 'tells', 'must', 'newgirl')
STILL=('points', 'lakeducks')
SH=[(0,0,'open_'),(1,0,'rule'),(2,0,'ducks'),(3,0,'greg1'),(4,0,'hi'),(5,0,'ohno'),(6,0,'oneway'),(7,0,'must'),(8,0,'back_g'),(9,0,'captain_'),(9,5,'notreal'),(10,0,'newgirl'),(11,0,'noname'),(12,0,'alone'),(13,0,'wanted'),(14,0,'gmoon'),(14,3,'gpizza'),(14,6,'m_gpork'),(15,0,'points'),(16,0,'star1'),(17,0,'yes_'),(18,0,'lake'),(19,0,'lakeducks'),(20,0,'peter'),(21,0,'anna'),(22,0,'miller'),(23,0,'weeks'),(23,5,'allback'),(24,0,'asks'),(25,0,'around'),(25,3,'tells'),(26,0,'quack')]
def duck(loc=(0,0,0),rz=0,k=1.,c=(1,.76,.10),hair=None):
    """toy duck; returns root, head, beak"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;m=mat('dk%.2f'%c[2],c,.6);o=mat('beak',(1,.35,.05),.5);b=emp((0,0,0),e);box((0,.10,.34),(.46,.66,.36),m,b,.12);box((0,.46,.46),(.26,.20,.22),m,b,.07,(.6,0,0));[box((.25*d,.12,.36),(.09,.42,.24),mat('dkw%.2f'%c[2],tuple(q*.86 for q in c),.6),b,.04) for d in(-1,1)];h=emp((0,-.14,.56),b);box((0,0,.16),(.42,.40,.38),m,h,.10);bk=emp((0,-.20,.12),h);up=box((0,-.09,.02),(.26,.20,.06),o,bk,.025);lo=box((0,-.08,-.03),(.22,.17,.05),o,bk,.02)
    for d in(-1,1): sph((.11*d,-.195,.24),(.042,.02,.055),mat('ktx',INK),h,seg=14);sph((.125*d,-.212,.262),(.014,.01,.018),mat('ktwe',(.95,.95,.95),.4,emit=.4),h,seg=8);box((.12*d,-.02,.10),(.07,.07,.20),o,e,.02);box((.12*d,-.10,.03),(.18,.24,.05),o,e,.02)
    if hair: hm=mat('dkh%.2f'%hair[0],hair,.75);box((0,.02,.37),(.42,.38,.09),hm,h,.04)
    e['z']=0;return e,h,bk,lo,b
def qk(d,T,on=1.,s=0): e,h,bk,lo,b=d;q=max(0,sin(T*13+s))*on;lo.rotation_euler=(.55*q,0,0);h.rotation_euler=(-.12*q,.10*sin(T*3+s),.22*sin(T*1.7+s))
def vis(e,on): [setattr(o,'hide_render',not on) for o in e.children_recursive if o.type=='MESH']
def pvis(p,on): p.r.location.z=0 if on else -50
def pool(): box((0,8,-.02),(60,13,.04),mat('lak',(.10,.42,.62),.12),None,0)
def lakeset(mood='day'):
    if mood=='day': tone((.10,.42,.95),.62,(.62,.85,1));sun(e=4.3,col=(1,.90,.74));light((0,-4.5,2.4),(0,0,1),60,2.5,(1,.86,.72));cc=(.97,.97,.98)
    else: tone((.28,.12,.38),.8,(1,.42,.18));sun((1.15,.2,.7),3.,(1,.58,.30));light((0,-4,2.4),(0,0,1),60,2.5,(1,.85,.72));cc=(1,.55,.45)
    g=mat('gras'+mood,(.30,.58,.16) if mood=='day' else (.34,.36,.14),.95);box((0,20,-.06),(120,80,.1),g,None,0);sph((0,7.5,-.30),(7.5,5.8,.32),mat('lak'+mood,(.10,.45,.68) if mood=='day' else (.22,.28,.55),.10),None,seg=60);[tree(x,y,s) for x,y,s in((-4.2,13.5,1.5),(-1.6,14.5,1.2),(1.7,14.2,1.4),(4.4,13.2,1.6))];[cyl((x,y,.35),.025,.8,mat('reed',(.35,.50,.15),.9)) or 0 for x,y in((-2.4,2.6),(-2.2,2.7),(2.4,2.7),(2.55,2.5))];cloud(-4,24,9.5,2.,cc);cloud(4.5,26,11.5,2.4,cc)
def swap(p,d,D,k0): 
    def f(k,t,T,rev=False): on=(k>=k0)!=rev;vis(d[0],on);pvis(p,not on);D(max(0,t-0)*1.4,2.4*max(0,1-abs(k-k0)*5));return on
    return f
def open_():
    square();h=captain();X=crowd_();c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34);Dk=[duck((x,y,0),r_,.8) for x,y,r_ in((-.75,-.6,.5),(.8,-.5,-.6))]
    def u(k,t,T): a=back(t/.35);cheer(X,T,'happy',.3);[qk(d,T,.5,i*2) for i,d in enumerate(Dk)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def rule():
    square(ox=1.);p=folk(2,(0,0,0));d=duck((0,-.1,0),0,1.5);ht=cyl((0,.0,.62),.17,.34,mat('tht',(.05,.05,.06),.6),d[1],v=30);br=cyl((0,0,.44),.27,.04,mat('tht'),d[1],v=30);D=Dust((0,-.2,.7),70,(.6,.4,1.2),(.95,.93,.90),9);sw=swap(p,d,D,.70);c=S_(((.1,-3.9,1.3),(0,0,1.2)),((0,-3.4,1.2),(0,0,1.05)),38)
    def u(k,t,T): on=sw(k,t,T);qk(d,T,1);p.pose((.3,.4),(1.2,.1+.2*sin(T*7)));on or p.face('joy',.7*bounce(T,3.3),1,'open');p.r.location.z=0 if not on else -50;c(k,T)
    return u
def ducks():
    square(ox=1.);r=random.Random(4);Dk=[duck((-1.5+.62*(i%6)+.2*(i//6%2),-.7+.75*(i//6),0),r.uniform(-.9,.9),r.uniform(.75,1.05)) for i in range(18)];h=captain((0,-1.25,0));c=S_(((.2,-5.4,1.7),(0,0,.95)),((0,-5.0,1.8),(0,0,.95)),37)
    def u(k,t,T): [qk(d,T,float(sin(T*2+i*1.3)>.2),i) for i,d in enumerate(Dk)];h.pose((.3,.6),(.3,.6),head=(0,0,.3*sin(T*2)));say(h,'K',T,'neutral');c(k,T)
    return u
def gset(cam): square(ox=-.6);g=greg((0,0,0));return g,S_(*cam,38)
def greg1():
    g,c=gset((((.1,-3.8,1.2),(0,0,1.1)),((0,-3.4,1.2),(0,0,1.15))))
    def u(k,t,T): g.walk(T,1.6,.4);g.r.location.y=.8-.8*k;g.face('happy',0,g.idle(T));c(k,T)
    return u
def hi():
    square(ox=-.6);g=greg((0,0,0));d=duck((0,-.1,0),0,1.3,hair=(.62,.42,.14));D=Dust((0,-.2,.7),70,(.6,.4,1.2),(.95,.93,.90),9);sw=swap(g,d,D,.88);c=S_(((0,-3.2,1.2),(0,0,1.15)),((0,-2.9,1.2),(0,0,1.12)),38)
    def u(k,t,T): on=sw(k,t,T);qk(d,T,0);g.pose((.3,.3),(.3,2.2+.35*sin(T*12)));say(g,'R',T,'joy',eyes='open');on and setattr(g.r.location,'z',-50);c(k,T)
    return u
def ohno():
    square(ox=-.6);d=duck((0,-.1,0),0,1.3,hair=(.62,.42,.14));D=Dust((0,-.2,.7),70,(.6,.4,1.2),(.95,.93,.90),9);c=S_(((0,-2.9,1.1),(0,0,.95)),((0,-2.3,1.),(0,0,.90)),38)
    def u(k,t,T): D(t*1.4+.2,2.*(1-k*2) if k<.5 else 0);d[3].rotation_euler=(.6*max(tk('R',T),float(k>.62)*max(0,sin(T*13))),0,0);d[1].rotation_euler=(0,.05*sin(T*3),.4*sin(T*2.5));c(k,T)
    return u
def oneway():
    square(ox=-.6);h=captain((-.45,-.1,0),.1);d=duck((.50,-.3,0),-.3,1.1,hair=(.62,.42,.14));c=S_(((0,-3.6,1.2),(0,0,1.05)),((0,-3.1,1.2),(0,0,1.08)),38)
    def u(k,t,T): qk(d,T,float(k>.5));h.pose((.1,.1),(.4,1.9*ease(k*3)),head=(0,.05,0));say(h,'K',T,'neutral');c(k,T)
    return u
def must():
    square(ox=-.6);h=captain((-.45,-.1,0),.5);d=duck((.50,-.3,0),-.6,1.1,hair=(.62,.42,.14));c=S_(((.1,-3.0,1.2),(0,0,.95)),((.05,-2.7,1.2),(0,0,.95)),38)
    def u(k,t,T): qk(d,T,0);h.pose((.4,.1),(.4,.1),head=(.14,0,.05),lean=(.12,0,0));say(h,'K',T,'happy');h.look(.7,-.8);c(k,T)
    return u
def back_g():
    square(ox=-.6);h=captain((-.62,-.1,0),.4);g=greg((.50,-.1,0),-.1);d=duck((.50,-.3,0),-.6,1.1,hair=(.62,.42,.14));D=Dust((.5,-.2,.7),70,(.6,.4,1.2),(.95,.93,.90),9);sw=swap(g,d,D,.45);c=S_(((.05,-3.5,1.2),(0,0,1.1)),((0,-3.2,1.2),(0,0,1.12)),38)
    def u(k,t,T): on=sw(k,t,T,True);qk(d,T,0);h.pose((.4,.1),(1.3,.1));say(h,'K',T,'joy',eyes='open');g.pose((.4,2.1),(.4,2.1));g.face('joy',.5);g.r.location.z=0 if k>=.45 else -50;c(k,T)
    return u
def captain_():
    square();h=captain((0,-.2,0));X=crowd_();W=[word('CAPTAIN!',(x,.2,z),s,mat('cpw',(1,.80,.15),.5,emit=.8),ext=.03) for x,z,s in((-.30,2.25,.28),(.30,2.6,.24))];c=S_(((0,-4.0,1.3),(0,0,1.4)),((0,-3.6,1.3),(0,0,1.42)),38)
    def u(k,t,T): cheer(X,T,'joy',.6);h.pose((.2,.3),(2.35,-.4),head=(0,.05,0));say(h,'K',T,'happy');[setattr(w,'scale',(max(.001,back(k*5-.9*i)),)*3) for i,w in enumerate(W)];c(k,T)
    return u
def notreal():
    square();h=captain((0,-.2,0));c=S_(((0,-2.8,1.25),(0,0,1.22)),((0,-2.1,1.25),(0,0,1.26)),39)
    def u(k,t,T): h.pose((.1,.1),(2.25*ease(k*3),-.45),head=(.03,.12,0));say(h,'K',T,'neutral');h.look(-.7 if k<.5 else 0,0);c(k,T)
    return u
def star(loc=(0,0,0),rz=0,**k): return folk(5,loc,rz,**dict(dict(skin=(.80,.55,.40),hair=(.10,.07,.16),top=(.55,.35,.85),skirt=(.30,.18,.55),cut='long'),**k))
def newgirl():
    b=board('= 4');s=star((.35,-.05,0));p=folk(1,(-.55,.4,0),.3,glasses=True);c=S_(((.2,-4.2,1.4),(0,0,1.35)),((.1,-3.6,1.4),(0,0,1.35)),38)
    def u(k,t,T): x=ease(k*2.2);s.r.location.x=1.6-1.3*x;s.walk(T,1.6,.4) if x<.98 else s.pose((.1,.1),(.4,1.9+.2*sin(T*8)));s.face('happy',0,s.idle(T));p.pose((.2,.2),(1.0,.3));p.face('joy',.3*bounce(T,2.6),eyes='open');p.look(.6);c(k,T)
    return u
def noname():
    square();s=star((0,-.1,0));X=[folk(4,(-.85,.5,0),.4),folk(0,(.85,.5,0),-.4)];w=word('???',(0,.1,2.10),.40,mat('qm',(.95,.06,.03),.5,emit=.5),ext=.03);c=S_(((0,-3.6,1.3),(0,0,1.25)),((0,-3.1,1.3),(0,0,1.28)),38)
    def u(k,t,T): s.pose((.5,.4),(.5,.4),head=(0,.05*sin(T*4),0));s.face('sad' if k>.6 else 'neutral',0,s.idle(T));w.rotation_euler=(pi/2,.1*sin(T*5),0);[(p.pose((.1,.1),(2.1,-.2)),p.face('neutral',.0,p.idle(T)),p.look(.6*(1 if p.x0.x<0 else -1))) for p in X];c(k,T)
    return u
def alone():
    pier('dusk');bench();s=star((.45,.26,.28));c=S_(((0,-3.8,1.4),(.2,0,1.1)),((0,-5.4,1.6),(0,0,1.15)),39)
    def u(k,t,T): s.sit((.5,.05),(.5,.05),head=(.16,0,0));s.face('sad',0,s.idle(T));s.look(0,-1);c(k,T)
    return u
def pair(mood='day',h_=(-.42,-.1,0),s_=(.42,-.05,0)): lakeset(mood);return captain(h_,.45),star(s_,-.45)
def wanted():
    h,s=pair();c=S_(((.1,-3.8,1.3),(0,0,1.15)),((0,-3.3,1.3),(0,0,1.18)),38)
    def u(k,t,T): h.pose((.4,.8+.2*sin(T*6)),(.4,.6));say(h,'K',T,'joy',eyes='open');h.look(.7);s.pose((.1,.1),(.1,.1),head=(-.04,.05,0));s.face('happy' if k>.5 else 'shock',0,s.idle(T));s.look(-.7);c(k,T)
    return u
def guess(mk,no):
    h,s=pair();h.r.location.x=-.62;e=emp((-.15,.1,2.30));mk(e);c=S_(((.0,-3.7,1.3),(0,0,1.45)),((0,-3.4,1.3),(0,0,1.45)),38)
    def u(k,t,T): e.scale=(max(.001,back(k*5)),)*3;e.rotation_euler=(0,.2*sin(T*4),0);h.pose((.5,.4),(.5,2.3));say(h,'K',T,'joy',eyes='open');s.pose((.1,.1),(.1,.1),head=(0,0,.45*sin(T*11)));s.face(no,0,1);c(k,T)
    return u
def gmoon(): return guess(lambda e:(sph((0,0,0),.34,mat('moon2',(1,.86,.45),.8,emit=.4),e,seg=30),[sph((x,-.30,z),(r_,.06,r_),mat('moon3',(.85,.62,.22),.9),e,seg=16) for x,z,r_ in((-.12,.10,.07),(.10,-.08,.09),(.08,.17,.04))]),'neutral')
def gpizza():
    from thought_shots import slice_
    return guess(lambda e:slice_(e,(0,0,0),1.5),'happy')
def gpotato(): return guess(lambda e:(sph((0,0,0),(.38,.24,.28),mat('ptt',(.62,.42,.20),.9),e,seg=24),[sph((x,-.22,z),(.03,.02,.03),mat('ptt2',(.35,.20,.08),.9),e,seg=10) for x,z in((-.15,.08),(.12,-.05),(.02,.14))]),'joy')
def starsky():
    tone((.03,.03,.14),1.,(.30,.16,.44));sun((.9,.3,-.5),1.0,(.6,.65,1));light((0,-4.6,2.6),(0,0,1.),150,2.5,(1,.88,.86));g=mat('grn',(.10,.20,.14),.95);box((0,20,-.06),(120,80,.1),g,None,0);r=random.Random(3);sm=mat('star',(1,.95,.8),.5,emit=4);[box((r.uniform(-12,12),26,r.uniform(3,20)),(.09,)*3,sm,None,0) for _ in range(90)];bg=emp((.6,24,12.2));m=mat('bst',(1,.85,.35),.5,emit=5)
    [cyl((0,0,0),.42,1.7,m,bg,(0,i*2*pi/5,0),v=4,r2=.02) for i in range(0)];pts=[]
    for i in range(10): a=pi/2+i*pi/5;q=.95 if i%2==0 else .40;pts.append((q*math.cos(a),0,q*math.sin(a)))
    me=bpy.data.meshes.new('st');me.from_pydata([(0,-.2,0)]+pts,[],[(0,1+i,1+(i+1)%10) for i in range(10)]);o=bpy.data.objects.new('st',me);lib.S.collection.objects.link(o);me.materials.append(m);o.parent=bg;return bg
def points():
    bg=starsky();h=captain((-.42,-.1,0),.3);s=star((.42,-.05,0),-.2);c=S_(((0,-4.2,1.1),(0,0,1.3)),((0,-4.4,.9),(0,0,2.1)),38)
    def u(k,t,T): x=ease(k*2.4);s.pose((.1,.1),(.1,.1+2.6*x),head=(-.22*x,0,0));s.face('happy',0,s.idle(T));s.look(0,1);h.pose((.1,.1),(.1,.1),head=(-.22*ease(k*2-.5),0,0));say(h,'K',T,'neutral');h.look(.4,1);bg.scale=(1+.15*sin(T*5),)*3;c(k,T)
    return u
def star1():
    bg=starsky();h=captain((-.42,-.1,0),.45);s=star((.42,-.05,0),-.45);c=S_(((.05,-3.4,1.3),(0,0,1.2)),((0,-2.9,1.3),(0,0,1.22)),38)
    def u(k,t,T): h.pose((.3,.2),(.5,.2),head=(-.03,0,0));say(h,'K',T,'shock' if k<.4 else 'happy');h.look(.8);s.pose((.1,.1),(.1,.1));s.face('shock',0,s.idle(T));s.look(-.8);c(k,T)
    return u
def yes_():
    bg=starsky();h=captain((-.45,-.1,0),.3);s=star((.38,-.1,0),-.2);D=Dust((.3,0,.5),60,(1.,.4,1.7),(1,.85,.35),7);c=S_(((.1,-3.4,1.3),(0,0,1.25)),((.1,-3.0,1.3),(.02,0,1.28)),38)
    def u(k,t,T): D(T,1);s.pose((.3,2.2),(.3,2.2),z=.16*bounce(T,2.6));say(s,'O',T,'joy');s.tear(T,.4);h.pose((.3,2.),(.3,2.),z=.10*bounce(T+.2,2.6));h.face('joy',.3);c(k,T)
    return u
def lake():
    lakeset();h=captain((-.45,0,0),pi-.2);s=star((.45,0,0),pi+.2);Dk=[duck((x,y,.0),r_,.9) for x,y,r_ in((-1.6,5.5,.4),(-.5,6.5,-.5),(.8,5.6,.7),(1.9,6.8,-.3),(.1,8.2,0))];c=S_(((.3,-4.6,1.7),(0,2,1.3)),((-.1,-4.2,1.9),(0,2,1.35)),37)
    def u(k,t,T): [(p.walk(T+i*.2,1.6,.4),setattr(p.r.location,'y',-1.+1.8*k),p.face()) for i,p in enumerate((h,s))];[qk(d,T,float(sin(T*2+i)>.4),i) for i,d in enumerate(Dk)];c(k,T)
    return u
def lakeducks():
    lakeset();Dk=[duck((x,y,-.18),r_,1.0,hair=q) for x,y,r_,q in((-.75,2.9,.2,(.10,.05,.03)),(.05,3.3,0,None),(.85,2.9,-.2,(.62,.42,.14)),(-1.5,4.3,.2,None),(1.6,4.4,-.2,None),(-.3,4.9,0,(.4,.12,.03)),(.7,5.2,0,None))];c=S_(((.2,-1.8,1.1),(0,2.5,.65)),((0,-1.0,1.0),(0,2.5,.65)),37)
    def u(k,t,T): [(qk(d,T,0,i),setattr(d[0].location,'z',-.20+.03*sin(T*1.6+i)),setattr(d[1],'rotation_euler',(.18,0,.1*sin(T+i)))) for i,d in enumerate(Dk)];c(k,T)
    return u
def call(mk,hc,side=0):
    lakeset();h=captain((-.75,-.35,0),.7);s=star((.95,-.25,0),-.7);p=mk((.08,.35,0));d=duck((.08,.25,0),0,1.2,hair=hc);D=Dust((.08,.1,.7),70,(.6,.4,1.2),(.95,.93,.90),9);sw=swap(p,d,D,.42);c=S_(((0,-3.9,1.3),(0,0,1.15)),((0,-3.6,1.3),(0,0,1.18)),38)
    def u(k,t,T): sw(k,t,T,True);p.pose((.4,2.1),(.4,2.1));p.face('joy',.5,eyes='open');p.r.location.z=.05*bounce(T,3) if k>=.42 else -50;[(q.pose((.3,1.8),(.3,1.8)),q.look(.5*(1 if i==0 else -1))) for i,q in enumerate((h,s))];say(h,'K',T,'joy',eyes='open');s.face('joy',.4);qk(d,T,0);c(k,T)
    return u
def peter(): return call(lambda l:folk(6,l),(.10,.05,.03))
def anna(): return call(lambda l:folk(1,l),(.80,.55,.15))
def miller(): return call(lambda l:folk(2,l),(.06,.06,.07))
def weeks():
    lakeset();h=captain((-.45,-.1,0),.35);s=star((.50,-.05,0),-.35);b=box((0,-.38,.06),(.62,.05,.48),mat('lst',(.92,.90,.82),.8),h.t,.01);[box((-.02,-.41,.20-.075*i),(.42-.06*(i%3),.012,.03),mat('ktx',INK),h.t,0) for i in range(5)];c=S_(((.1,-3.6,1.3),(0,0,1.12)),((0,-3.2,1.3),(0,0,1.15)),38)
    def u(k,t,T): h.pose((1.1,-.2),(1.1,-.2),head=(.12,0,0));say(h,'K',T,'neutral');h.look(0,-.8);s.pose((.1,.1),(2.1,-.4),head=(0,.08,0));s.face('neutral',0,s.idle(T));s.look(-.5,-.4);c(k,T)
    return u
def allback():
    lakeset();h=captain((-.42,-.4,0),.1);s=star((.42,-.4,0),-.1);X=crowd_()+[grandpa((-1.0,.35,0),.2),mom((1.0,.35,0),-.2)];f=confetti(80);c=S_(((0,-4.8,1.4),(0,0,1.35)),((0,-4.2,1.4),(0,0,1.35)),38)
    def u(k,t,T): f(T);cheer(X,T,'joy',1.);[p.pose((.3,2.),(.3,2.),z=.08*bounce(T,2.4)) for p in(h,s)];say(h,'K',T,'joy',eyes='open');s.face('joy',.3);c(k,T)
    return u
def asks():
    pier('dusk');bench();h=captain((-.36,.26,.30),.35);s=star((.36,.26,.28),-.35);c=S_(((.2,-3.8,1.4),(0,0,1.15)),((.15,-3.1,1.4),(.05,0,1.2)),39)
    def u(k,t,T): s.sit((.5,.1),(.9,-.1),head=(0,-.06,0));say(s,'O',T,'happy');s.look(-.8);h.sit((.5,.1),(.5,.1),head=(0,0,-.1));h.face('shock' if k>.6 else 'happy',0,h.idle(T));h.look(.7);c(k,T)
    return u
def around():
    pier('dusk');bench();h=captain((-.36,.26,.30),.35);s=star((.36,.26,.28),-.35);c=S_(((-.1,-3.2,1.4),(-.1,0,1.2)),((-.1,-2.9,1.4),(-.12,0,1.2)),39)
    def u(k,t,T): h.sit((.5,.1),(.5,.1),head=(0,0,-1.3+1.7*(.5+.5*sin(T*5))));say(h,'K',T,'neutral');h.look(sin(T*5));s.sit((.5,.05),(.5,.05));s.face('happy',0,s.idle(T));s.look(-.7);c(k,T)
    return u
def tells():
    pier('dusk');bench();h=captain((-.36,.26,.30),.35);s=star((.40,.26,.28),-.35);d=duck((-.36,.20,.40),.2,1.0);hh=mkhat(1.);hh.parent=d[1];hh.location=(0,.02,.30);hh.scale=(.75,)*3;D=Dust((-.36,.0,.9),70,(.6,.4,1.2),(.95,.93,.90),9);c=S_(((0,-3.0,1.4),(-.05,0,1.2)),((0,-2.7,1.35),(-.03,0,1.12)),39);k0=.62
    def u(k,t,T): on=k>=k0;vis(d[0],on);D(t*1.4,2.4*max(0,1-abs(k-k0)*5));x=ease(k*4);h.sit((.4,.05),(1.7*x,-.55*x),head=(0,.12*x,.4*x),lean=(0,.10*x,0));h.face('happy',.5*bounce(T,4)*(.2<k<.6),h.idle(T));h.look(.8);h.r.location.z=.30 if not on else -50;qk(d,T,float(k>.78));s.sit((.5,.05),(.5,.05),head=(0,-.05,0));s.face('happy' if not on else 'shock',0,s.idle(T));s.look(-.8,0 if not on else -.6);c(k,T)
    return u
def quack():
    pier('dusk');bench();s=star((.40,.26,.28),-.40);d=duck((-.36,.20,.40),.15,1.0);hh=mkhat(1.);hh.parent=d[1];hh.location=(0,.02,.30);hh.scale=(.75,)*3;c=S_(((.05,-3.0,1.35),(0,0,1.12)),((-.1,-2.6,1.3),(-.08,0,1.10)),39)
    def u(k,t,T): qk(d,T,float(k>.72));k<.72 and setattr(d[1],'rotation_euler',(0,0,.5*ease(k*3-1)*(k<.6)));s.sit((1.4,-.1),(1.4,-.1),head=(0,.05*sin(T*10),0));say(s,'O',T,'shock');s.look(-.8,-.6);c(k,T)
    return u
# ---- meme guests
import memes as MM
def m_gpork():
    def b(e): p=MM.pork();p.fade(0,'torso','arms','legs');p.r.parent=e;p.r.location=(0,0,-1.05);p.face('joy',0)
    return guess(b,'joy')
