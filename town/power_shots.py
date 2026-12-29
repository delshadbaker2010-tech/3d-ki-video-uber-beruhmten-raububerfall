"""shots of "power" (Captain in cape)"""
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living,half
KEEP=('offday',)
SH=[(0,0,'open_'),(0,7,'notme'),(1,0,'bobfly'),(1,3,'bus'),(2,0,'momear'),(2,8,'cookie'),(3,0,'greginv'),(5,0,'m_skib'),(6,0,'birthday'),(7,0,'cape'),(8,0,'waiting'),(9,0,'doc1'),(10,0,'nice'),(10,6,'worst'),(11,0,'slow1'),(11,10,'climb'),(11,12,'fell'),(12,0,'huss_'),(13,0,'storm'),(13,8,'eaten'),(14,0,'bobfall'),(15,0,'pencil'),(16,0,'gboat'),(17,0,'panic'),(18,0,'normal1'),(19,0,'normal2'),(20,0,'show1'),(21,0,'rope1'),(21,7,'getup'),(22,0,'alonepull'),(23,0,'townpull'),(24,0,'back2'),(25,0,'doc2'),(27,0,'gpproud'),(28,0,'offday'),(29,0,'favorite'),(30,0,'gregend')]
def capecloth(p,c=(.88,.10,.06)):
    e=emp((0,.18,p.lh*0+.50),p.t);m=mat('cape%.2f'%c[0],c,.7);A=[]
    par=e
    for i in range(4): q=emp((0,0 if i==0 else 0,0 if i==0 else -.17),par);box((0,0,-.085),(.86+.07*i,.035,.20),m,q,.012);A.append(q);par=q
    box((0,-.20,.02),(.42,.40,.06),m,e,.02)
    def u(T,v=.3): [setattr(q,'rotation_euler',(v*(.55 if i else 1.)+.10*sin(T*8-i*1.1)*min(1,v*3+.2),0,0)) for i,q in enumerate(A)]
    return u
def aura(p,c,s=1.):
    m=mat('aura%.2f%.2f'%c[:2],c,.5,emit=2.2);O=[box((0,0,0),(.03,.03,.12),m,p.r,0) for _ in range(16)]
    def u(T,v=1.):
        for i,o in enumerate(O): a=i*2.4;q=(T*1.3+i*.37)%1;o.location=(.55*s*cos(a),.40*s*sin(a),.1+1.6*q);o.scale=(v*(1-q)+1e-4,)*3
    return u
def fly(p,T,z,x=0,y=None,ph=0): p.r.location.z=z+.10*sin(T*3+ph);p.r.location.x=p.x0.x+x;p.pose((.2,1.5+.15*sin(T*3)),(.2,1.5-.15*sin(T*3)),-.2+.15*sin(T*5),.2+.15*sin(T*5+1),head=(0,.05*sin(T*3),0),lean=(.12,.08*sin(T*2),0))
def stormy(k=1.):
    tone((.10,.03,.20),.8,(.34,.10,.42));sun((.9,.3,-.5),1.6,(.80,.55,1));light((0,-4.4,2.4),(0,0,1),60,2.4,(.92,.80,1))
def sqstorm(ox=0):
    stormy();box((0,6,-.05),(60,40,.1),mat('pave',(.42,.30,.36),.9),None,0);[house(ox+x,y,tuple(.6*q for q in PAL[i]),2.1,2.5+.45*(i%3),((.40,.12,.10),(.10,.18,.32),(.32,.15,.10))[i%3],i,True) for i,(x,y) in enumerate(((-4.5,6.6),(-2.2,7.4),(2.35,7.4),(4.7,6.6)))]
    m=mat('scl',(.34,.10,.50),.9,emit=.25);O=[(sph((0,0,0),(1,.6,.6),m,None,seg=18),i) for i in range(15)]
    fl=light((0,3,8),(0,0,0),0,3,(.85,.65,1))
    def u(T):
        for o,i in O: a=i*.42+T*.7;q=1.6+.42*i;o.location=(ox+q*cos(a),15+q*.5*sin(a),9.+.32*i+.6*sin(a));z=1.0+.13*i;o.scale=(z,)*3
        fl.data.energy=1500*max(0,sin(T*5.3))**30
    return u
def open_():
    square();h=captain();L=((1,(-1.15,1.5,0)),(0,(1.0,1.7,0)),(5,(-.35,2.3,0)),(6,(1.9,2.5,0)),(4,(-1.9,2.6,0)));X=[folk(i,x) for i,x in L];A=[aura(p,c) for p,c in zip(X,((1,.75,.1),(.2,.6,1),(1,.3,.6),(.3,1,.4),(1,.4,.1)))];rock=box((0,0,0),(1.2,.9,.7),mat('rock',(.45,.43,.42),.95),None,.18);c=S_(((-.5,-3.6,.95),(0,0,1.10)),((.25,-4.9,1.35),(0,0,1.35)),34)
    def u(k,t,T):
        a=back(t/.35);[q(T) for q in A];[p.face('joy',.3) for p in X];X[0].pose((.1,2.9),(.1,2.9),z=.03*bounce(T,2));rock.location=(-1.15,1.5,2.45+.06*bounce(T,2));fly(X[1],T,1.05);fly(X[2],T,1.75,ph=2);X[3].pose((.4,2.3),(.4,2.3),z=.5*bounce(T,1.4));fly(X[4],T,.9,ph=1);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def notme():
    square();h=captain((0,-.2,0));X=[folk(0,(-.95,1.1,0)),folk(5,(.95,1.2,0))];c=S_(((.2,-3.6,1.2),(0,0,1.20)),((0,-2.8,1.2),(0,0,1.16)),38);fl=[box((.9,.6,.02),(.3,.3,.02),mat('w0',WHITE),None,0)]
    def u(k,t,T): [(fly(p,T,1.0+.5*i,ph=i),p.face('joy',.3)) for i,p in enumerate(X)];q=max(0,sin(T*7));h.pose((.2,.6+1.2*q),(.2,.6+1.2*q),z=.10*q,head=(-.15,.06*sin(T*5),0));say(h,'K',T,'sad');h.look(sin(T*3),1);c(k,T)
    return u
def bobfly():
    tone((.10,.42,.95),.62,(.62,.85,1));sun(e=4.3,col=(1,.90,.74));light((0,-4.5,1),(0,0,.6),70,2.5,(1,.86,.72));p=folk(0,(0,0,0));cu=capecloth(p,(.10,.35,.85));O=[(cloud(x,y,z,s),x) for x,y,z,s in((-3,8,3,1.),(2.5,10,-1.5,1.2),(-1,12,-4,1.6),(4,14,5,1.4),(-5,9,-2,.9))];[house(-3+2.1*i,16,PAL[i],1.8,2.4,seed=i) for i in range(4)];[setattr(o,'location',o.location+Vector((0,0,-7))) for o in lib.S.objects if o.location.y>14.5 and o.type=='MESH'];c=S_(((-.8,-3.6,.3),(0,0,.95)),((.6,-3.9,1.4),(0,0,.95)),36)
    def u(k,t,T): p.b.rotation_euler=(.55,.15*sin(T*3),0);p.pose((2.9,.15),(.3,.2),-.3,-.1,head=(-.35,0,0));cu(T,1.0);p.face('joy',.4);[[setattr(o,'location',(o.location.x,o.location.y,o.location.z-.0)) for o in q] for q,_ in O];c(k,T)
    return u
def bus():
    square(ox=1.2);m=mat('busm',(1,.62,.05),.4);b=emp((.0,1.3,0));box((0,0,1.15),(4.6,1.3,1.7),m,b,.14);box((0,-.66,1.45),(3.9,.05,.66),mat('busg',(.35,.62,.80),.15,emit=.1),b,.03);[cyl((x,-.55,.30),.32,.25,mat('ktd',(.05,.05,.06),.7),b,(pi/2,0,0),v=26,bev=.03) for x in(-1.4,1.4)];word('BUS',(0,-.68,.80),.34,mat('ktx',INK),b);cyl((-1.05,-.1,1.05),.04,2.1,mat('lampm',(.05,.07,.08),.5));cyl((-1.05,-.13,2.1),.27,.04,mat('bst',(.10,.45,.20),.5),None,(pi/2,0,0));word('H',(-1.05,-.17,2.1),.34,mat('bnt',WHITE,.7));p=folk(0,(0,-.2,0));cu=capecloth(p,(.10,.35,.85));c=S_(((.2,-4.2,1.2),(-.05,0,1.18)),((-.1,-3.7,1.2),(-.05,0,1.20)),38)
    def u(k,t,T): b.location.x=5*(1-ease(k*1.4));cu(T,.12);p.pose((.1,.1),(1.6,-.35) if k<.6 else (.4,2.3),head=(.12*(k<.6),0,-.2),z=.03*bounce(T,1.5));p.face('neutral' if k<.6 else 'happy',0,p.idle(T));p.look(.6,-.5*(k<.6));c(k,T)
    return u
def momear():
    room((.96,.80,.52),(.50,.27,.12),low=(.52,.72,.66),win='day');m=mom((0,0,0));W=[tor((0,0,0),.2,.018,mat('snd',(.95,.30,.10),.5,emit=1.2),None,(pi/2,0,0)) for _ in range(6)];c=S_(((.1,-3.6,1.3),(0,0,1.22)),((0,-2.2,1.35),(0,0,1.34)),38)
    def u(k,t,T):
        x=ease(k*3-.5);m.pose((.2,.2),(2.0*x,.55*x),head=(0,.18*x,-.1*x));m.face('neutral' if k<.5 else 'angry',0,1);m.look(.9*x)
        for i,o in enumerate(W): q=(T*.9+(i%3)/3)%1;o.location=((-1,1)[i//3]*(1.35-.95*q),-.05,1.42);o.scale=(max(.01,1.5*(1-q)*x+.01),)*3
        c(k,T)
    return u
def cookie():
    room((.30,.34,.55),(.30,.20,.16),low=(.22,.24,.40),win='night',key=.6);h=captain((0,-.1,0));e=emp((0,-.52,.36),h.t);cyl((0,0,0),.15,.05,mat('ck',(.62,.34,.12),.8),e,(pi/2,0,0),v=20,bev=.01);[sph((.08*cos(i*1.9),-.03,.08*sin(i*1.9)),.022,mat('cch',(.12,.05,.02)),e,seg=10) for i in range(5)];ph=emp((.95,1.2,1.9));c=S_(((0,-2.8,1.25),(0,0,1.10)),((0,-2.1,1.25),(0,0,1.15)),38);w=word('MOM: PUT IT BACK.',(0,.9,2.30),.155,mat('mmt',(1,.45,.62),.5,emit=1.2))
    def u(k,t,T): h.pose((1.25,-.32),(1.25,-.32),head=(.05,0,.1*sin(T*20)));h.face('shock',0,big=1.12);h.look(sin(T*9));z=back((k-.35)*4);w.scale=(max(.001,z),)*3;c(k,T)
    return u
def greginv():
    square(ox=-.6);g=greg((0,0,0));X=[folk(1,(-1.35,1.3,0)),folk(4,(1.35,1.4,0))];D=Dust((0,0,0),50,(.35,.25,1.6));gl=emp((0,-.33,.30),g.h);w=word('INVISIBLE GREG',(0,-.1,2.05),.22,mat('mmt2',WHITE,.5,emit=.4));ar=tube([(0,-.1,1.92),(0,-.1,1.72)],.02,mat('mmt2'));c=S_(((.2,-3.8,1.25),(0,0,1.18)),((0,-3.2,1.25),(0,0,1.18)),38)
    def u(k,t,T):
        x=ease((k-.25)*4);g.fade(lerp(1,.16,x));D(T,x*(1-ease(k*2-1)));on=k>.45;w.hide_render=ar.hide_render=not on;[(p.pose(head=(0,.05*sin(T*2),.6*sin(T*1.5+i))),p.face('neutral',0,p.idle(T))) for i,p in enumerate(X)];g.pose((.3,.3+1.4*x+.2*sin(T*12)),(.3,.3+1.4*x-.2*sin(T*12)),z=.05*bounce(T,2.6));say(g,'R',T,'joy' if k<.5 else 'angry',eyes='open');c(k,T)
    return u
def cake10():
    table(0,-.35,1.3,.7,.60,(.50,.26,.10));cyl((0,-.35,.72),.28,.20,mat('cake',(.98,.80,.82),.7),bev=.03);cyl((0,-.35,.83),.285,.05,mat('ice',(.75,.20,.25),.5),bev=.02);word('10',(0,-.645,.72),.17,mat('ktred',(.80,.05,.10),.6));F=[]
    for x in(-.12,0,.12): cyl((x,-.35,.93),.016,.14,mat('cndl',(.4,.7,.95),.5));F.append(sph((x,-.35,1.03),(.02,.02,.04),mat('fl',(1,.65,.15),.5,emit=9),seg=12))
    return F
def birthday():
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='day');F=cake10();h=captain((0,.35,.12),hat=True);m=mom((-.85,.75,0),.2);g=grandpa((.85,.75,0),-.2);[box((-1.5+.5*i,1.88,2.62-.10*(i%2)),(.26,.02,.26),mat('flag%d'%(i%3),((.90,.25,.2),(1,.70,.1),(.15,.5,.85))[i%3],.8),None,.0,(0,pi/4,0)) for i in range(7)];f=confetti(50);c=S_(((.3,-3.9,1.5),(0,0,1.18)),((0,-3.3,1.45),(0,0,1.20)),38)
    def u(k,t,T): cheer([m,g],T,'joy',.4);h.pose((.4,2.2),(.4,2.2),z=.05*bounce(T,2));say(h,'K',T,'joy',eyes='open');[setattr(o,'scale',(.02,.02,.04+.008*sin(T*20+i))) for i,o in enumerate(F)];f(T);c(k,T)
    return u
def cape():
    square(ox=1.8);h=captain((0,0,.45));cu=capecloth(h);box((0,0,.225),(.9,.8,.45),mat('crt',(.60,.32,.12),.8),None,.03);c=S_(((-.5,-3.4,.55),(0,0,1.30)),((.4,-3.0,.9),(0,0,1.42)),36)
    def u(k,t,T): cu(T,1.1);x=back((k-.42)*5);h.pose((.35,.75) if k<.42 else (2.9*x,.15),(.35,.75),head=(-.10,0,.05*sin(T*3)));say(h,'K',T,'happy');c(k,T)
    return u
def waiting():
    room((.30,.34,.55),(.30,.20,.16),low=(.22,.24,.40),win='night',key=.8);F=cake10();h=captain((0,.35,.12));cu=capecloth(h);ck=cyl((-.8,1.95,2.25),.30,.05,mat('clk',WHITE,.6),None,(pi/2,0,0));a=emp((-.8,1.90,2.25));box((0,0,.10),(.03,.02,.22),mat('ktx',INK),a,0);b=emp((-.8,1.89,2.25));box((0,0,.07),(.04,.02,.14),mat('ktx',INK),b,0);c=S_(((.1,-3.6,1.4),(0,0,1.25)),((0,-2.8,1.35),(0,0,1.22)),38)
    def u(k,t,T): cu(T,.05);a.rotation_euler=(0,T*9,0);b.rotation_euler=(0,T*1.2,0);h.pose((.7,-.1),(.7,-.1),head=(.05+.2*k,.12*k,0));say(h,'K',T,'happy' if k<.3 else ('neutral' if k<.65 else 'sad'));[setattr(o,'scale',(.02*(1-.8*k),.02*(1-.8*k),.04*(1-.8*k))) for o in F];c(k,T)
    return u
def clinic(win='day'):
    room((.80,.90,.92),(.70,.72,.72),low=(.45,.70,.74),win=win,wx=1.2);d=P((.52,.25,0),-.25,1.14,skin=(.46,.24,.13),top=(.45,.70,.85),coat=(.93,.94,.95),pants=(.20,.26,.34),shoes=(.9,.9,.9),hair=(.03,.02,.015),cut='bun',tall=.14,glasses=True)
    s=emp((-.55,1.90,2.42));box((0,.03,0),(1.15,.08,.85),mat('bsf',(.05,.05,.07),.5),s,.04);box((0,-.02,0),(1.05,.03,.75),mat('scrd',(.03,.12,.12),.5,emit=.2),s,0);return d,s
def doc1():
    d,s=clinic();h=captain((-.45,-.1,0),.25);cu=capecloth(h);w=word('POWER',(0,-.05,.18),.22,mat('gt',(.25,.95,.45),.5,emit=1.),s);w2=word('0 %',(0,-.05,-.12),.34,mat('rt',(1,.12,.06),.5,emit=1.),s);c=S_(((-.3,-4.4,1.5),(-.05,0,1.25)),((.05,-3.5,1.4),(-.02,0,1.22)),38)
    def u(k,t,T): cu(T,.05);d.pose((.1,.12),(.4,.3),head=(.10,.06*sin(T*2),.30));say(d,'D',T,'sad');h.pose(head=(-.10+.35*ease(k*3-1.6),0,-.15));h.face('neutral' if k<.55 else 'sad',0,h.idle(T));h.look(.8*(k<.55),.8 if k<.55 else -1);c(k,T)
    return u
def nice():
    square(ox=.4);h=captain((0,-.25,0));cu=capecloth(h);X=[folk(1,(-.80,.10,0),.5),folk(0,(.85,.10,0),-.5),folk(5,(0,1.1,0)),folk(6,(-1.4,1.3,0),.3)];w=[word('aww',(x,.1,z),.24,mat('awt',(1,.40,.60),.5,emit=.6)) for x,z in((-.8,1.95),(.85,2.05),(0,2.25))];c=S_(((.2,-3.9,1.25),(0,0,1.22)),((0,-3.3,1.25),(0,0,1.22)),38)
    def u(k,t,T): cu(T,.05);[(p.pose((.9,-.1),(1.5,-.30 if i==0 else .1),head=(.12,.12*sin(T*2+i),0)),p.face('happy',0,p.idle(T))) for i,p in enumerate(X)];h.pose(head=(.05,0,.3*sin(T*2)));say(h,'K',T,'neutral');[setattr(o,'rotation_euler',(pi/2,.15*sin(T*4+i),0)) for i,o in enumerate(w)];c(k,T)
    return u
def worst():
    square('dusk',ox=.4);h=captain();cu=capecloth(h);c=S_(((0,-2.6,1.25),(0,0,1.18)),((0,-3.8,1.4),(0,0,1.12)),38)
    def u(k,t,T): cu(T,.25);h.pose((.05,.1),(.05,.1),head=(.20,.04*sin(T),0));say(h,'K',T,'sad');h.look(0,-.8);c(k,T)
    return u
def slow1():
    square(ox=1.);h=captain();O=[box((0,0,0),(.62-.06*i,.5,.34),mat('pk%d'%i,q,.8),None,.03) for i,q in enumerate(((.62,.36,.16),(.85,.25,.12),(.15,.45,.70),(.95,.70,.15)))];X=[folk(5,(1.0,2.0,0)),folk(0,(-1.,2.4,0))];c=S_(((-.3,-3.8,1.2),(0,0,1.35)),((.2,-4.4,1.3),(0,0,1.40)),37)
    def u(k,t,T):
        x=.9*sin(T*.9);[(fly(p,T,1.2,x=.5*sin(T*2+i),ph=i),p.face('joy',.2)) for i,p in enumerate(X)];h.r.location.x=x*.4;h.walk(T,1.6);[setattr(a,'rotation_euler',(-2.95,.0,0)) for a in h.arm];say(h,'K',T,'angry')
        for i,o in enumerate(O): o.location=(x*.4+.05*(i+1)*sin(T*5),-.05,2.02+.34*i);o.rotation_euler=(0,.05*(i+1)*sin(T*5+.4),.1*i)
        c(k,T)
    return u
def climb():
    square(ox=-2);house(0,1.2,PAL[1],3.4,5.,seed=1);h=captain((0,.12,1.0),pi);r=mat('rope',(.70,.50,.25),.9);cyl((0,-.02,2.6),.03,5.2,r);c=S_(((1.3,-3.8,2.2),(0,0,1.75)),((1.0,-3.4,2.0),(0,0,2.05)),38)
    def u(k,t,T): q=T*9;h.r.location.z=.75+.8*k;h.pose((2.6+.35*sin(q),-.2),(2.6-.35*sin(q),-.2),.7+.5*sin(q),.7-.5*sin(q));c(k,T)
    return u
def fell():
    square(ox=-1);h=captain();D=Dust((0,0,0),50,(.7,.4,.2),(.9,.8,.65),3);S=[box((0,0,0),(.09,.09,.09),mat('star5',(1,.80,.10),.4,emit=1.2),None,.02) for _ in range(5)];c=S_(((.2,-3.2,1.1),(0,0,.72)),((0,-2.8,1.0),(0,0,.72)),38)
    def u(k,t,T): x=min(1,t/.14);h.r.location=(0,.6,lerp(2.2,.22,x));h.b.rotation_euler=(1.35,0,0);h.pose((2.6,.7),(2.6,.7),.1,-.1,head=(-.75,0,0));say(h,'K',T,'neutral');D(T,max(0,1-t)*x);[setattr(o,'location',(.42*cos(T*4+i*1.26),-.65+.3*sin(T*4+i*1.26),1.05)) for i,o in enumerate(S)];c(k,T)
    return u
def huss_():
    square('dusk',ox=.6);h=captain((-.62,-.1,0),.95);cu=capecloth(h);rk=sph((.42,-.15,.78),(.78,.70,.78),mat('rock',(.45,.43,.42),.95),None,seg=9);[setattr(p,'use_smooth',False) for p in rk.data.polygons];D=Dust((.4,-.2,0),40,(.7,.4,.2),(.9,.8,.65),3);w=[word('HUSS!',(x,-.3,z),.30,mat('hs%d'%i,(1,.80,.15),.5,emit=.9)) for i,(x,z) in enumerate(((-.62,1.95),(.12,2.15),(.72,1.9)))];c=S_(((-.3,-4.3,1.2),(-.05,0,1.15)),((.1,-3.6,1.1),(-.03,0,1.12)),38)
    def u(k,t,T):
        cu(T,.5);e=tk('K',T);D(T,1);rk.rotation_euler=(0,T*1.2,0);rk.location.x=.42+.04*e;q=T*7;h.pose((1.75,-.05),(1.75,-.05),.55*sin(q),-.55*sin(q),head=(-.10-.12*e,0,-.35),lean=(.50+.08*e,0,0));say(h,'K',T,'angry')
        for i,o in enumerate(w): x=back((k-.02-.33*i)*7);o.scale=(max(.001,x),)*3;o.rotation_euler=(pi/2,.12*sin(T*8+i),0)
        c(k,T)
    return u
def storm():
    s=sqstorm();h=captain((-.45,-.1,0),pi-.2);m=mom((.45,0,0),pi+.15);r=rain(110,c=(.75,.55,1));c=S_(((.2,-5.0,1.2),(0,2,1.9)),((0,-5.8,1.4),(0,2,2.4)),32)
    def u(k,t,T): s(T);r(T);h.pose((.3,.3),(.3,.3),head=(-.3,0,0));m.pose((.3,.3),(2.2,.2),head=(-.3,0,0));h.face();m.face();c(k,T)
    return u
def eaten():
    s=sqstorm(.5);X=[folk(1,(-.75,.2,0)),folk(5,(.75,.2,0)),folk(4,(0,1.2,0))];O=[box((0,0,0),(.05,.05,.05),mat('pw%d'%(i%3),((1,.75,.1),(.2,.6,1),(1,.3,.6))[i%3],.5,emit=4),None,0) for i in range(60)];r=rain(70,c=(.75,.55,1));c=S_(((0,-4.0,1.1),(0,0,1.35)),((0,-4.5,1.2),(0,0,1.45)),36)
    def u(k,t,T):
        s(T);r(T)
        for i,p in enumerate(X): p.pose((.3,1.3+.3*sin(T*12)),(.3,1.3-.3*sin(T*12)),z=.12*sin(T*7+i)*(1-k),head=(-.2,0,.2*sin(T*6)));p.face('shock',.5)
        for i,o in enumerate(O): p=X[i%3];q=(T*.9+i*.137)%1;a=i*2.1+q*9;o.location=(p.x0.x*(1-q)+.45*cos(a)*(1-q*.6),p.x0.y+2*q+.3*sin(a),.4+(i%7)*.18+3.6*q*q);o.scale=(1.4-q,)*3
        c(k,T)
    return u
def bobfall():
    s=sqstorm(1.);p=folk(0);cu=capecloth(p,(.10,.35,.85));b=emp((0,.4,0));[sph((x,y,.28),(.55,.5,.42),mat('hay',(.90,.65,.15),.95),b,seg=16) for x,y in((-.35,0),(.35,0),(0,-.25),(0,.3))];D=Dust((0,0,.3),50,(.8,.4,.3),(1,.85,.4),3);r=rain(70,c=(.75,.55,1));c=S_(((.4,-4.6,1.1),(0,0,1.35)),((-.2,-3.9,1.2),(0,0,.95)),37)
    def u(k,t,T): s(T);r(T);x=min(1,t/.85);cu(T,1.4*(1-x)+.1);p.r.location=(0,-.05,lerp(3.6,.42,x*x));p.pose((.5,2.2+.5*sin(T*18)*(x<1)),(.5,2.2-.5*sin(T*18)*(x<1)),1.1*(x>=1)+.3*sin(T*15)*(x<1),1.1*(x>=1)-.3*sin(T*15)*(x<1),head=(0,0,.2*sin(T*8)));p.face('shock' if x<1 else 'neutral',.6*(x<1),big=1.1);D(T,(x>=1)*max(0,1.4-(t-.85)));c(k,T)
    return u
def pencil():
    room((.60,.80,.66),(.52,.32,.16),wx=5,key=.8);box((-.1,1.96,2.02),(2.9,.08,1.65),mat('bfr',(.45,.22,.08),.6),None,.02);box((-.1,1.91,2.02),(2.7,.05,1.47),mat('bb',(.035,.16,.10),.9),None,0);w=mat('chalk',(.95,.95,.88),.9);word('GYM CLASS',(-.1,1.87,2.45),.32,w);p=folk(1,(0,.05,0),glasses=True);e=emp((0,-.52,.12));cyl((0,0,0),.05,.75,mat('pcy',(1,.70,.10),.5),e,(0,pi/2,0),v=6);cyl((.43,0,0),.05,.12,mat('pcw',(.90,.72,.50),.8),e,(0,pi/2,0),v=6,r2=.008);cyl((-.40,0,0),.052,.07,mat('pce',(.95,.45,.50),.8),e,(0,pi/2,0),v=12);dr=[sph((0,0,0),(.025,.02,.04),mat('sw',(.25,.6,.95),.15),None,seg=10) for _ in range(6)];c=S_(((.2,-3.6,1.2),(0,0,.95)),((0,-3.0,1.1),(0,0,.90)),38)
    def u(k,t,T): j=.025*sin(T*40);p.pose((1.05,-.1),(1.05,-.1),head=(.25,0,j*2),lean=(.55,0,j));p.face('angry',.5+.3*sin(T*9),eyes='shut' if sin(T*3)>.3 else 'open');e.location.z=.12+.03*max(0,sin(T*9));e.rotation_euler=(0,j,0);[setattr(o,'location',(.5*cos(i*1.05)*(1+.5*((T+i*.17)%1)),-.3,1.45+.35*sin(i*1.05)+.25*((T+i*.17)%1))) for i,o in enumerate(dr)];c(k,T)
    return u
class Sea:
    """night storm sea made of moving blocks, and a little boat"""
    def __init__(s):
        stormy();s.o=[];r=random.Random(5)
        for j in range(15):
            for i in range(-9,10): s.o.append((box((0,0,0),(.62,.62,1.),mat('wv%d'%((i+j)%3),((.10,.08,.32),(.13,.11,.40),(.08,.07,.27))[(i+j)%3],.25),None,.03),i*.6,-1.8+j*.62))
        m=mat('scl',(.34,.10,.50),.9,emit=.25);[sph((r.uniform(-9,9),16,r.uniform(5,11)),(r.uniform(1,2.4),.8,r.uniform(.5,.9)),m,None,seg=18) for _ in range(16)];s.fl=light((0,3,8),(0,0,0),0,3,(.85,.65,1))
    def h(s,x,y,T): return .20*sin(x*1.5+T*3.1)+.16*sin(y*1.9-T*2.6+x)
    def __call__(s,T):
        for o,x,y in s.o: o.location=(x,y,s.h(x,y,T)-.62)
        s.fl.data.energy=1500*max(0,sin(T*4.3))**30
def boat(p=None): e=emp((0,0,0));m=mat('btm',(.70,.20,.10),.6);w=mat('ktw',WHITE,.6);box((0,0,.10),(.95,1.5,.10),mat('btf',(.55,.30,.12),.8),e,.02);[box((.50*d,0,.28),(.10,1.6,.42),m,e,.04) for d in(-1,1)];[box((0,.80*d,.28),(1.05,.10,.42),m,e,.04) for d in(-1,1)];[box((.505*d,0,.47),(.13,1.66,.06),w,e,.02) for d in(-1,1)];box((0,.25,.24),(.85,.3,.06),w,e,.02);return e
def gboat():
    s=Sea();b=boat();g=grandpa((0,.15,.12));g.r.parent=b;r=rain(110,c=(.75,.55,1));lm=emp((.33,-.6,.75),b);box((0,0,0),(.14,.14,.2),mat('lampg1',(1,.80,.45),.4,emit=6),lm,.03);light((.2,-1.2,1.6),(0,0,1),22,.4,(1,.7,.4));c=S_(((.5,-4.2,1.6),(0,0,.85)),((-.2,-3.4,1.4),(0,0,.95)),38)
    def u(k,t,T): s(T);r(T);b.location=(0,0,s.h(0,0,T)-.05);b.rotation_euler=(.16*sin(T*2.6),.20*sin(T*3.1),0);g.sit((.5,1.2),(.5,1.2),head=(-.05,.15*sin(T*3),0));g.face('shock',.25*bounce(T,1.2));c(k,T)
    return u
def panic():
    s=sqstorm(-.6);g=greg((.35,-.1,0));h=captain((-.62,.0,0),.4);X=[folk(1,(-1.3,1.3,0)),folk(0,(1.4,1.2,0)),folk(5,(0,1.7,0))];r=rain(70,c=(.75,.55,1));c=S_(((.2,-3.8,1.2),(0,0,1.15)),((.1,-3.1,1.25),(.08,0,1.18)),38)
    def u(k,t,T): s(T);r(T);g.pose((.6,2.0+.3*sin(T*14)),(.6,2.0-.3*sin(T*14)),z=.05*bounce(T,3));say(g,'R',T,'cry');[(p.pose((2.2,-.2),(2.2,-.2),head=(.1,.15*sin(T*9+i),0)),p.face('cry',.3)) for i,p in enumerate(X)];h.pose(head=(0,0,.2));h.face('neutral',0,h.idle(T));h.look(.8);c(k,T)
    return u
def normal1():
    s=sqstorm(-.6);h=captain();r=rain(50,c=(.75,.55,1));c=S_(((0,-2.2,1.3),(0,0,1.26)),((0,-1.7,1.3),(0,0,1.28)),42)
    def u(k,t,T): s(T);r(T);h.pose(head=(0,.10*ease(k*2),0));say(h,'K',T,'neutral');h.brow[0].location.z+=.05*ease(k*3);c(k,T)
    return u
def normal2():
    s=sqstorm(-.6);h=captain();cu=capecloth(h);r=rain(90,c=(.75,.55,1));X=[folk(1,(-1.3,1.5,0)),greg((1.25,1.4,0)),folk(5,(0,2.1,0))];c=S_(((-.9,-3.0,.45),(0,0,1.05)),((.5,-3.2,.75),(0,0,1.12)),34)
    def u(k,t,T): s(T);r(T);cu(T,.9);x=back((k-.5)*5);h.pose((.35,.75),(.35+1.6*x,.75-.6*x),head=(-.08,0,0));say(h,'K',T,'angry' if k<.45 else 'happy');[(p.pose(),p.face('shock',0)) for p in X];c(k,T)
    return u
def rp(P_,r=.035): return tube(P_,r,mat('rope',(.70,.50,.25),.9))
def show1():
    s=sqstorm(1.);h=captain((0,-.3,0));cu=capecloth(h);X=[folk(0,(-.95,.7,0)),folk(1,(.95,.8,0)),greg((0,1.5,0))];rl=[tor((0,0,0),.24+.02*i,.035,mat('rope',(.70,.50,.25),.9),h.arm[1],(0,pi/2,0)) for i in range(2)];[setattr(o,'location',(0,-.08+.05*i,-.55)) for i,o in enumerate(rl)];r=rain(70,c=(.75,.55,1));c=S_(((.3,-4.2,1.2),(0,0,1.2)),((0,-3.4,1.2),(0,0,1.2)),37)
    def u(k,t,T): s(T);r(T);cu(T,.6);h.pose((.4,1.7+.3*sin(T*8)),(1.7,.4),z=.04*bounce(T,2));say(h,'K',T,'happy');[(p.pose((.3,.2),(.3,.2),head=(.1*bounce(T,2),0,0)),p.face('neutral',0,p.idle(T))) for p in X];c(k,T)
    return u
def line_(X,T,pull,y0=0):
    for i,p in enumerate(X): q=.5+.5*sin(T*4.2);p.pose((1.35,-.30),(1.35,-.10),-.25-.2*q*pull,.35,head=(-.05,0,.12*sin(T*3+i)),lean=(-.30*pull*q-.05,0,0))
def rope1():
    s=sqstorm(.4);h=captain((-.55,-.2,0));cu=capecloth(h);X=[greg((.30,.15,0)),folk(5,(1.0,.75,0))];rp([(-1.6,-.95,.62),(-.55,-.72,.66),(.3,-.38,.72),(1.,.2,.76),(2.0,.9,.7)]);r=rain(70,c=(.75,.55,1));c=S_(((-.4,-4.2,1.2),(0,0,1.0)),((.1,-3.6,1.2),(.05,0,1.02)),38)
    def u(k,t,T): s(T);r(T);cu(T,.5);line_([h]+X,T,.3);h.h.rotation_euler=(0,0,.45);say(h,'K',T,'happy');[p.face('neutral' if k<.6 else 'happy',0,p.idle(T)) for p in X];c(k,T)
    return u
def getup():
    s=sqstorm(-.8);g=greg((.35,.05,0));h=captain((-.50,-.05,0),.6);cu=capecloth(h);D=Dust((.3,0,0),40,(.5,.3,.2),(.8,.7,.9),3);r=rain(70,c=(.75,.55,1));c=S_(((.2,-3.8,1.1),(0,0,.85)),((0,-3.3,1.2),(0,0,1.0)),38)
    def u(k,t,T): s(T);r(T);cu(T,.5);x=ease((k-.45)*3);D(T,1-ease(k*3));g.b.rotation_euler=(1.35*(1-x) if 0 else 0,0,0);g.sit((.4,1.0),(1.2,.6)) if x<.05 else g.pose((1.2*(1-x)+.1,.3),(1.4*(1-x)+.2,.6*(1-x)+.1),1.5*(1-x),1.5*(1-x),z=(-g.lh+.14)*(1-x));g.face('cry' if x<.4 else 'happy',0,g.idle(T));h.pose((1.35*(1-.3*x),-.1),(1.5*(1-.3*x),.35),head=(.18*(1-x),0,0),lean=(.25*(1-x),0,0));say(h,'K',T,'happy');h.look(.8,-.6*(1-x));c(k,T)
    return u
def alonepull():
    s=Sea();[box((0,-2.4+.30*j,.42),(2.9,.28,.07),mat('pls%d'%(j%3),tuple(q*(1,.86,1.10)[j%3] for q in(.36,.20,.16)),.8),None,.012) for j in range(8)];h=captain((-.42,-1.0,.46));cu=capecloth(h);b=boat();g=grandpa((0,.15,.12));g.r.parent=b;ro=rp([(-.42,-1.35,1.12),(-.3,-.9,1.02),(.5,.6,.85),(.9,1.8,.6)]);r=rain(100,c=(.75,.55,1));c=S_(((-.5,-4.8,3.1),(.22,0,1.05)),((-.2,-5.2,3.3),(.25,0,1.10)),36)
    def u(k,t,T): s(T);r(T);cu(T,1.);b.location=(.95,2.6,s.h(.95,2.6,T)+.15);b.rotation_euler=(.14*sin(T*2.6),.16*sin(T*3.1),0);g.sit((.5,1.6),(.5,1.6));g.face('shock');q=bounce(T,1.3);h.pose((1.6,-.35),(1.6,-.35),.4,-.35,head=(-.05,0,0),lean=(.35+.12*q,0,0));h.r.location.y=-1.0+.15*sin(T*4);say(h,'K',T,'angry');c(k,T)
    return u
def townpull():
    s=Sea();[box((0,-3.0+.30*j,.42),(3.4,.28,.07),mat('pls%d'%(j%3),tuple(q*(1,.86,1.10)[j%3] for q in(.36,.20,.16)),.8),None,.012) for j in range(12)];X=[captain((-.50,-1.7,.46)),greg((.50,-1.6,.46)),folk(0,(-1.0,-.6,.46)),folk(1,(1.0,-.5,.46)),folk(4,(-1.5,-1.3,.46))];cu=capecloth(X[0]);b=boat();g=grandpa((0,.15,.12));g.r.parent=b;ro=rp([(0,-2.2,1.08),(0,0,1.05),(0,2.0,.75)]);r=rain(100,c=(.75,.55,1));L=light((0,1,3.5),(0,1,0),0,2,(1,.85,.5));c=S_(((-.4,-6.0,3.3),(0,0,1.0)),((.1,-5.3,3.1),(0,0,1.10)),36)
    def u(k,t,T):
        s(T);r(T);cu(T,1.);y=lerp(4.0,1.6,ease(k*1.15));b.location=(0,y,s.h(0,y,T)+.35*ease(k*1.3)+.1);b.rotation_euler=(.12*sin(T*2.6),.12*sin(T*3.1),0);x=ease(k*4-3);g.sit((.5,1.6+.6*x),(.5,1.6+.6*x));g.face('shock' if x<.3 else 'joy',.3*x);L.data.energy=260*x
        for i,p in enumerate(X): q=bounce(T,1.3);p.pose((1.6-.2*(p.x0.x>0),-.35),(1.6,-.35),.4,-.35,lean=(.30+.14*q,0,0)) if x<.4 else p.pose((.4,2.3),(.4,2.3),z=.12*bounce(T+i*.1,2.4));p.face('angry' if x<.4 else 'joy',.35*q)
        say(X[0],'K',T,'angry' if x<.4 else 'joy',eyes='open');c(k,T)
    return u
def back2():
    square();X=[folk(1,(-1.0,.5,0)),folk(5,(.1,1.4,0)),folk(0,(.95,.6,0)),folk(4,(1.7,2.0,0))];A=[aura(p,q) for p,q in zip(X,((1,.75,.1),(1,.3,.6),(.2,.6,1),(.3,1,.4)))];rock=box((0,0,0),(1.2,.9,.7),mat('rock',(.45,.43,.42),.95),None,.18);c=S_(((-.3,-4.4,1.0),(0,0,1.45)),((.2,-5.0,1.3),(0,0,1.65)),35)
    def u(k,t,T): x=back(k*3);[a(T,x) for a in A];X[0].pose((.1,2.9),(.1,2.9));rock.location=(-1.0,.5,2.45+3*(1-x));[fly(X[i],T,(1.6,1.0,1.9)[i-1]*x,ph=i) for i in(1,2,3)];[p.face('joy',.4*bounce(T+i*.2,2)) for i,p in enumerate(X)];c(k,T)
    return u
def doc2():
    d,s=clinic();h=captain((-.45,-.1,0),.25);cu=capecloth(h);g=grandpa((-1.05,.75,0),.25);w=word('POWER',(0,-.05,.18),.22,mat('gt',(.25,.95,.45),.5,emit=1.),s);w2=word('0 %',(0,-.05,-.12),.34,mat('rt',(1,.12,.06),.5,emit=1.),s);c=S_(((-.2,-4.4,1.5),(-.10,0,1.25)),((.1,-3.7,1.4),(-.05,0,1.24)),38)
    def u(k,t,T): cu(T,.05);d.pose((.1,.12),(1.2+.1*sin(T*6),.1),head=(.08,0,.30+.15*sin(T*6)*(k>.6)));say(d,'D',T,'neutral');h.pose(head=(-.08,0,.1));say(h,'K',T,'neutral' if k<.8 else 'happy');h.look(.6,.4);g.pose((.3,.2),(.3,.2));g.face('happy',0,g.idle(T));z=1+.15*max(0,sin(T*6))*(k>.6);w2.scale=(z,)*3;c(k,T)
    return u
def gpproud():
    d,s=clinic();d.r.location=(1.05,.95,0);h=captain((-.48,-.2,0),.15);cu=capecloth(h);g=grandpa((.32,.0,0),-.15);c=S_(((.1,-3.6,1.4),(-.05,0,1.22)),((-.05,-2.7,1.35),(-.08,0,1.26)),38)
    def u(k,t,T): cu(T,.05);q=bounce(T,2.4);g.pose((.95,.25),(.4,1.7+.3*sin(T*7)) if k<.45 else (.2,.3),head=(-.12*q*(k<.3),.05*sin(T*3),.25*(k>.45)));say(g,'G',T,'joy',eyes='open');g.look(-.7*(k>.45),-.3);h.pose(head=(-.06,.0,.1+.25*(k>.4)));h.face('neutral' if k<.4 else 'joy',0,h.idle(T));h.look(.7,.6);d.pose();d.face('shock' if k>.3 else 'neutral',0,d.idle(T));c(k,T)
    return u
def offday():
    square(ox=.8);X=[folk(0,(-.95,.1,0)),folk(1,(.0,.55,0)),folk(5,(.98,.2,0))];e=emp((0,-.45,1.));sw=emp((0,2.3,2.75));box((0,0,0),(2.6,.12,.75),mat('swb',(.10,.12,.16),.5),sw,.06);word('POWER',(-.55,-.07,0),.34,mat('bnt',WHITE,.7),sw);box((.72,-.07,0),(.75,.06,.36),mat('swt',(.35,.36,.40),.5),sw,.17);kn=sph((0,-.12,0),(.16,.07,.16),mat('ktw',WHITE,.6),sw);[cyl((1.1*d,2.35,1.2),.05,2.4,mat('lampm',(.05,.07,.08),.5)) for d in(-1,1)];O=[box((0,-.42,.32),(.50,.42,.34),mat('pk%d'%i,q,.8),p.t,.03) for i,(p,q) in enumerate(zip(X,((.62,.36,.16),(.85,.25,.12),(.15,.45,.70))))];c=S_(((-.3,-4.9,1.3),(0,0,1.45)),((.2,-4.2,1.3),(0,0,1.45)),37)
    def u(k,t,T):
        x=ease(k*4-1.);kn.location.x=.72+.18*(1-2*x)
        for i,p in enumerate(X): p.walk(T+i*.2,1.4,.3);p.r.location.x=p.x0.x+.1*sin(T*2+i);[setattr(a,'rotation_euler',(-1.2,-.1*d,0)) for a,d in zip(p.arm,(1,-1))];p.r.location.z=1.0*(1-ease(k*4-1.));p.face('happy' if k>.5 else 'neutral',.4*bounce(T+i*.3,2)*(k>.5))
        c(k,T)
    return u
def favorite():
    square(ox=.8);h=captain((0,-.2,0));cu=capecloth(h);X=[folk(0,(-.9,.5,0)),folk(1,(.9,.6,0)),grandpa((0,1.3,0)),folk(5,(-1.6,1.7,0)),folk(4,(1.6,1.7,0))];f=confetti(60);c=S_(((0,-4.0,1.2),(0,0,1.25)),((0,-3.1,1.2),(0,0,1.22)),37)
    def u(k,t,T): cu(T,.3);cheer(X,T,'joy',.7);h.pose((.35,.75),(.35,.75),head=(0,.06*sin(T*3),0));say(h,'K',T,'joy',eyes='open');f(T);c(k,T)
    return u
def gregend():
    square(ox=.8);h=captain((-.42,0,0),.1);cu=capecloth(h);g=greg((.45,.05,0),-.1);g.fade(.13);D=Dust((.45,0,0),24,(.35,.25,1.4));w=word('GREG ?',(.30,-.05,1.95),.22,mat('mmt2',WHITE,.5,emit=.4));c=S_(((.1,-3.4,1.25),(0,0,1.18)),((0,-2.9,1.25),(0,0,1.18)),38)
    def u(k,t,T): cu(T,.2);D(T,.5);g.pose((.4,1.6+.4*sin(T*11)),(.4,1.6-.4*sin(T*11)),head=(0,.1*sin(T*6),.3*sin(T*4)));say(g,'R',T,'shock');h.pose((.1,.15),(.1,.15),head=(0,0,.55 if k<.62 else 0));h.face('neutral' if k<.62 else 'happy',0,h.idle(T));h.look(.7*(k<.62)+.0);w.rotation_euler=(pi/2,.12*sin(T*5),0);c(k,T)
    return u
# ---- meme guests
import memes as MM
m_skib=lambda:MM.bowlshot('day')
