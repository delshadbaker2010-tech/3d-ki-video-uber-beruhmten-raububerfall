"""shots of "forget". SH: (line, word index, function name); every function returns u(k,t,T): k 0..1 in the shot, t seconds in the shot, T film time"""
from town import *
import town
ENV={}                                                          # who -> loudness curve (24 fps), filled by render.py
def tk(w,T):
    e=ENV.get(w,[0]);i=T*24;a=int(i);return 0 if a+1>=len(e) or a<0 else e[a]+(e[a+1]-e[a])*(i-a)
def S_(a,b,l0,l1=None,**k): return lambda q,T:C(a,b,q,l0,l1,T,**k)
FOCUS=[]                                                        # who speaks in the picture right now, read by direct.py
def say(p,w,T,mood='happy',eyes=None): FOCUS.append((p,w));p.face(mood,tk(w,T),p.idle(T),eyes)
def bounce(T,f=2.2): return abs(sin(T*pi*f))
KEEP=('m_tung','photos','vanish','dentist','feet','gone','greg_','hand')
STILL=('photos',)
SH=[(0,0,'open_'),(0,7,'vanish'),(2,0,'school'),(3,0,'dentist'),(4,0,'askgreg'),(5,0,'greg_'),(6,0,'crazy'),(6,6,'crazy2'),(7,0,'m_tung'),(8,0,'gp_intro'),(9,0,'joke1'),(9,7,'joke2'),(10,0,'hatgift'),(10,4,'salute'),(11,0,'morning'),(11,5,'hand'),(12,0,'party'),(13,0,'crate'),(14,0,'crowd'),(15,0,'back_'),(16,0,'feet'),(17,0,'m_mom'),(17,7,'m_friends'),(17,11,'m_greg'),(18,0,'who'),(19,0,'gp_hello'),(19,5,'react'),(20,0,'oneperson'),(21,0,'doctor'),(22,0,'photos'),(23,0,'pier_day'),(23,7,'pier_rain'),(23,9,'pier_snow'),(24,0,'ask'),(25,0,'sorry'),(26,0,'gone'),(27,0,'pickup'),(28,0,'love'),(29,0,'return_'),(29,5,'hug'),(30,0,'breakfast'),(31,0,'hello2'),(32,0,'loop_')]
CROWD=((0,(-1.0,1.35,0)),(1,(.98,1.30,0)),(2,(-.10,2.3,0)),(4,(1.75,2.4,0)),(3,(-1.8,2.6,0)),(6,(.75,3.2,0)))
def crowd_(L=CROWD): return [folk(i,x,-.18*x[0]) for i,x in L]
def cheer(X,T,m='joy',a=1.):
    for i,p in enumerate(X): b=bounce(T+i*.13,1.9);p.pose((.2,1.2+1.1*b*a),(.2,1.2+1.1*bounce(T+i*.13+.2,1.9)*a),z=.10*b*a,sq=-.03*b);p.face(m,.35*b,p.idle(T))
def open_():
    square();h=captain();X=crowd_();c=S_(((-.5,-3.6,.95),(0,0,1.05)),((.25,-4.5,1.35),(0,0,1.10)),34)
    def u(k,t,T):
        a=back(t/.35);cheer(X,T,a=.6);h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def vanish():
    square(ox=0);p=folk(2,(0,0,0));h=captain((-1.05,.55,0),.45);D=Dust((0,0,0),60,(.35,.25,1.7));c=S_(((.45,-4.6,1.25),(-.12,0,1.12)),((.25,-3.9,1.15),(-.12,0,1.05)),38);hz=[1.0]
    def u(k,t,T):
        q=k*1.18
        for i,g in enumerate(('legs','torso','arms','head')): p.fade(1-ease((q-.05-.20*i)/.24),g)
        gone=ease((q-.86)/.01);f=max(0,k-.80)/.20;p.pose((.9+.3*sin(T*14),.3),(.9-.3*sin(T*14),.3),head=(.12*sin(T*8),0,.2*sin(T*6)));p.face('shock',.2);p.look(sin(T*6),-1);D(T,min(1,6*k)*(1-ease((k-.85)/.15)));p.hat.location.z=.56-1.95*min(1,f)**2*1.0;p.hat.rotation_euler=(0,.35*sin(f*9)*(1-f),0);h.pose((.2,.15),(1.2,.35+.1*sin(T*5)),head=(0,0,-.35));say(h,'K',T,'neutral');h.look(1.);c(k,T)
    return u
def school():
    room((.60,.80,.66),(.52,.32,.16),wx=5);box((-.1,1.96,2.02),(2.9,.08,1.65),mat('bfr',(.45,.22,.08),.6),None,.02);box((-.1,1.91,2.02),(2.7,.05,1.47),mat('bb',(.035,.16,.10),.9),None,0);w=mat('chalk',(.95,.95,.88),.9);word('SUMMER',(-.1,1.87,2.52),.40,w);word('BREAK!',(-.1,1.87,2.14),.40,w);sph((1.85,1.9,2.2),.2,mat('sunx',(1,.75,.1),.6,emit=.5))
    p=folk(1,(.0,.75,0),glasses=True);D=Dust((0,.7,0),60,(.35,.25,1.7));table(0,-.45,1.5,.6,.60);[box((-.45+.03*i,-.45,.67+.07*i),(.42,.30,.065),mat('bk%d'%i,c,.6),None,.01,(0,0,.2*i)) for i,c in enumerate(((.8,.15,.1),(.1,.35,.7),(.95,.65,.1)))];ap=sph((.42,-.45,.73),.09,mat('apple',(.80,.05,.03),.3));c=S_(((.35,-4.5,1.5),(0,.4,1.48)),((0,-4.0,1.45),(0,.4,1.48)),40)
    def u(k,t,T): p.pose((.4,1.9+.35*sin(T*11)),(.2,.15),head=(0,.08*sin(T*5),0));p.face('joy',0);p.fade(1-ease((k-.22)/.55));D(T,ease(k*4)*(1-ease((k-.85)/.15)));c(k,T)
    return u
def dentist():
    room((.35,.72,.72),(.62,.62,.60),wx=5);m=mat('dch',(.10,.45,.55),.4);w=mat('dw',WHITE,.4);cyl((-.35,.55,.2),.16,.4,w);box((-.35,.40,.48),(.62,1.15,.16),m,None,.07);box((-.35,1.05,.92),(.60,.18,.95),m,None,.07,(-.35,0,0));tube([(.75,1.2,0),(.75,1.2,1.8),(.2,.7,2.2)],.035,w);box((.1,.62,2.12),(.42,.42,.10),mat('dl',(1,.95,.8),.4,emit=3),None,.04)
    box((-.30,1.95,2.62),(1.25,.06,.62),mat('dsg',WHITE,.6),None,.03);tm=mat('dst',(.08,.35,.45),.6);word('DR. TOOTH',(-.30,1.90,2.72),.20,tm);word('back in 5 min',(-.30,1.90,2.49),.13,tm);wb=mat('web',(.82,.84,.88),.9)
    for x,z,s in((-1.75,2.75,1),(1.55,2.75,1)):
        for i in range(5): a=-pi/2+(pi/2)*i/4*(1 if x<0 else -1);tube([(x,1.80,z),(x+1.1*cos(a),1.80,z+1.1*sin(a))],.006,wb)
        for q in(.3,.55,.8,1.05): tube([(x+q*cos(-pi/2+(pi/2)*i/4*(1 if x<0 else -1)),1.80,z+q*sin(-pi/2+(pi/2)*i/4*(1 if x<0 else -1))) for i in range(5)],.006,wb)
    e=emp((.62,.1,1.15));cw=mat('coat',(.70,.76,.82),.8);box((0,0,-.05),(.62,.36,.72),cw,e,.07);aL=emp((-.40,0,.22),e);aR=emp((.40,0,.22),e);box((0,0,-.2),(.20,.24,.46),cw,aL,.05);box((0,0,-.2),(.20,.24,.46),cw,aR,.05);box((0,-.02,.62),(.34,.06,.17),mat('mask',(.45,.78,.88),.8),e,.03);g=mat('gg',(.05,.05,.06),.3);[tor((.12*d,-.02,.80),.085,.012,g,e,(pi/2,0,0)) for d in(-1,1)];[box((.10*d,-.19,.16),(.10,.02,.30),mat('lap',WHITE,.8),e,.01,(0,.35*d,0)) for d in(-1,1)];[sph((0,-.19,-.05-.12*i),(.022,.012,.022),mat('mask'),e,seg=12) for i in range(3)];dr=emp((0,-.15,-.5),aR);cyl((0,0,0),.025,.36,mat('steel',(.6,.62,.66),.2,1),dr,(pi/2,0,0));sph((.05,.55,.62),.05,mat('spi',INK),None);c=S_(((-.2,-4.6,1.6),(.12,.5,1.42)),((.25,-4.0,1.5),(.14,.5,1.40)),39);h=captain((-.35,.42,.50),0);h.sit((.2,.2),(.2,.2))
    def u(k,t,T): e.location.z=1.12+.05*sin(T*3);aR.rotation_euler=(-1.5+.2*sin(T*18),0,0);aL.rotation_euler=(-.2,.5+.3*sin(T*4),0);h.face('shock',0,big=1.1);h.look(1);h.h.rotation_euler=(0,0,.35+.05*sin(T*30));c(k,T)
    return u
def askgreg():
    square(ox=-.6);h=captain((-.42,0,0),.12);X=[folk(3,(-1.5,2.4,0)),folk(6,(1.5,2.8,0))];c=S_(((.1,-3.6,1.2),(.12,0,1.12)),((.15,-3.1,1.2),(.12,0,1.14)),40)
    def u(k,t,T): cheer(X,T,'happy',.3);h.pose((.2,.2),(.5,1.25+.12*sin(T*12)),head=(0,.10,.15));say(h,'K',T,'neutral');h.look(-.6+1.4*(sin(T*3)>0));c(k,T)
    return u
def greg_():
    square(ox=-.6);h=captain((-.42,0,0),.12);g=greg((.45,-.35,0),-.10);c=S_(((.15,-3.1,1.2),(.12,0,1.14)),((.25,-2.4,1.2),(.22,0,1.17)),40)
    def u(k,t,T): x=back(t/.25);g.fade(.42);g.pose((.6,.3+1.9*x+.15*sin(T*22)),(.6,.3+1.9*x-.15*sin(T*22)),z=-.9*(1-x)+.06*bounce(T,3));say(g,'R',T,'angry');h.pose((.6,1.4),(.6,.9),head=(0,-.12,.2),z=.05*(t<.2));h.face('shock',0);h.look(1);c(k,T)
    return u
def crazy():
    square(ox=1.2);b=folk(0,(0,0,0),hat='mega');X=[folk(1,(-1.3,1.7,0)),folk(4,(1.3,1.9,0))];c=S_(((-.3,-4.6,.8),(0,0,1.35)),((.4,-5.4,1.2),(0,0,1.70)),36)
    def u(k,t,T):
        cheer(X,T,'happy',.3);q=bounce(T,1.8);b.pose((.3,2.2+.2*sin(T*9)),(.3,2.2-.2*sin(T*9)),z=.16*q,sq=-.05*q,lean=(0,.07*sin(T*5.6),0));b.hat.rotation_euler=(.03*sin(T*7),.08*sin(T*5.6+1),0);b.face('joy',.4*q);c(k,T)
    return u
def crazy2():
    square(ox=-1.4);p=folk(5,(-.38,0,0),.1);e=emp((.62,-.25,1.25));box((0,0,.25),(.95,.05,1.0),mat('sgn',WHITE,.7),e,.03);cyl((0,.02,-.75),.03,1.2,mat('stick',(.45,.22,.08),.8),e);t_=mat('stx',(.80,.08,.10),.6);word("DON'T",(0,-.035,.56),.22,t_);word("FORGET",(0,-.035,.36),.20,t_);word("ROSA!",(0,-.035,.10),.30,mat('stx2',(.08,.18,.60),.6),e)
    for o in lib.S.objects:
        if o.type=='FONT' and o.data.body in("DON'T","FORGET"): o.parent=e
    q_=folk(6,(-1.7,1.3,0),.2);m=mat('bal',(.95,.18,.12),.25);bl=[sph((0,0,0),(.24,.24,.29),mat('bal%d'%i,cc,.25),None,seg=24) for i,cc in enumerate(((.95,.15,.10),(1,.70,.05),(.10,.50,.90),(.20,.70,.30)))];c=S_(((.2,-4.5,1.2),(.18,0,1.25)),((.2,-4.0,1.2),(.18,0,1.28)),38)
    def u(k,t,T):
        a=bounce(T,2.);p.pose((.6,.2),(1.7,.55),z=.08*a,head=(0,.1*sin(T*6),0));p.face('joy',.5*a);e.location.z=1.22+.10*a;e.rotation_euler.y=.12*sin(T*7);z=.55+.18*sin(T*2);q_.pose((.2,2.6),(.2,2.6),z=z);q_.face('shock',.3);[setattr(o,'location',(-1.7+.30*(i-1.5),1.3,2.55+z+.12*(i%2))) for i,o in enumerate(bl)];c(k,T)
    return u
def living(win='day',key=1.,g=True,ch=True):
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win=win,key=key);frame(-1.35,2.0,.62,.74);e=emp((-1.35,1.88,2.0));fishtoy(e,(0,0,0),.9);frame(-.55,2.2,.42,.42,back_=(.55,.75,.85));box((0,0,-.0),(2.5,2.0,.02),mat('rug',(.70,.16,.10),.95),None,.005);box((0,0,.005),(2.2,1.7,.02),mat('rug2',(.95,.78,.50),.95),None,.005)
    if ch: armchair(.35,.55)
    if not g: return None
    p=grandpa((.35,.38,.33));return p
def gp_intro():
    p=living();h=captain((-.80,-.25,0),.55);c=S_(((-.5,-4.4,1.5),(-.12,0,1.0)),((-.1,-3.7,1.3),(-.12,0,1.05)),38)
    def u(k,t,T): p.sit((.9,.35+.2*sin(T*6)),(.9,.35-.2*sin(T*6)),head=(.10*sin(T*7),0,.25));p.face('joy',.4*bounce(T,2.6));say(h,'K',T,'happy' if k<.55 else 'neutral',None if k<.6 else 'shut');h.pose((.1,.25),(1.0 if k<.55 else 2.3,.30 if k<.55 else -.25),head=(0,.0,-.3 if k<.55 else .1));c(k,T)
    return u
def joke1():
    p=living();h=captain((-.85,-.15,0),.9);c=S_(((.10,-2.9,1.35),(.22,0,1.22)),((.22,-2.4,1.3),(.30,0,1.26)),40)
    def u(k,t,T): p.sit((.7,.1),(2.2+.12*sin(T*8),.30),head=(-.04+.05*sin(T*4),.06*sin(T*3),.12));say(p,'G',T);h.pose(head=(0,0,.4));h.face('happy');c(k,T)
    return u
def joke2():
    p=living();h=captain((-.62,-.45,0),.35);f=fishtoy(None,(0,0,0),1.6);c=S_(((0,-3.8,1.3),(-.05,0,1.22)),((0,-3.5,1.3),(-.05,0,1.25)),39)
    def u(k,t,T):
        x=back((k-.52)/.12);b=bounce(T,3);p.sit((.8+.4*x,.35),(1.0+1.5*x,.35),head=(-.12*b*x,0,.10),lean=(-.06*b*x,0,0));say(p,'G',T,'joy');h.pose((.8,.0),(.8,.0),head=(-.25*x*b,.08*b,0),z=.05*b*x,lean=(.12*x,0,0));h.face('joy' if k>.5 else 'happy',.7*b*x,eyes='happy' if k>.5 else None);f.location=(-.02,.1,2.10+.05*b-2.4*(1-x));f.rotation_euler=(0,.3*sin(T*14),.2);c(k,T)
    return u
def hatgift():
    p=living(ch=True);h=captain((-.55,-.35,0),.35);c=S_(((.55,-3.4,1.5),(-.22,0,1.12)),((.35,-2.9,1.45),(-.30,0,1.16)),38)
    def u(k,t,T): x=ease((k-.15)/.6);p.sit((1.35+.35*(1-x),-.30),(1.0,-.2),head=(.10,0,.5),lean=(.12,0,.25));p.face('happy');h.hat.location=(.45*(1-x),.05*(1-x),.56+.62*(1-x));h.hat.rotation_euler=(0,.5*(1-x),0);h.pose(head=(-.05,0,0));say(h,'K',T,'joy' if x>.9 else 'happy');h.look(.5,.8);c(k,T)
    return u
def salute():
    square(ox=2.2);h=captain();X=[folk(4,(-1.5,2.4,0)),folk(5,(1.4,2.6,0))];c=S_(((-.35,-2.7,1.05),(0,0,1.22)),((.25,-2.3,1.15),(0,0,1.27)),38)
    def u(k,t,T): x=back(t/.22);cheer(X,T,'joy',.5);h.pose((.1,.12),(.4+1.9*x,.40-.95*x),head=(0,-.05,-.08));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def morning():
    p=living('day');h=captain((-.95,.30,0),.75);m=mug(p.arm[1],(0,-.16,-.46));D=Dust((.85,.1,1.0),24,(.15,.15,.3));c=S_(((-.2,-3.9,1.35),(.12,0,1.10)),((.35,-2.9,1.25),(.42,0,1.08)),39)
    def u(k,t,T): p.sit((.7,.05),(1.35,.10),head=(0,0,.15));p.face('happy',0,p.idle(T));p.fade(lerp(1,.30,ease(k*1.3)),'arms');D(T,ease(k*2));h.pose(head=(0,0,.25));say(h,'K',T,'happy' if k<.6 else 'neutral');c(k,T)
    return u
def hand():
    living('day',g=False);h=captain((0,.05,0));e=emp((-.02,-.72,1.16));sk=mat('ghand',(.84,.50,.34),.5);i=bs(sk);i['Emission Color'].default_value=(.35,.70,.95,1);i['Emission Strength'].default_value=.30;box((0,0,-.02),(.44,.13,.42),sk,e,.06);[box((-.165+.11*j,0,.30),(.095,.12,.26),sk,e,.04) for j in range(4)];box((.29,0,.02),(.12,.12,.28),sk,e,.045,(0,.6,0));sl=mat('gsl',(.10,.38,.20),.7);box((0,.02,-.45),(.40,.20,.40),sl,e,.06);D=Dust((0,-.75,1.0),36,(.35,.1,.4));c=S_(((0,-2.45,1.25),(0,0,1.18)),((0,-2.05,1.25),(0,0,1.18)),40)
    def u(k,t,T): i['Alpha'].default_value=lerp(.72,.24,ease(k*1.6));e.rotation_euler=(0,.05*sin(T*3),.06*sin(T*2));D(T,1);h.pose(head=(0,0,0));h.face('shock',tk('K',T)*.7,big=1+.22*ease((k-.3)*4));c(k,T)
    return u
def party():
    room((.42,.50,.66),(.38,.22,.14),low=(.28,.34,.46),win='dusk',key=.55);table(0,.05,1.9,.75,.60,(.42,.22,.10));p=grandpa((0,.72,.12),hat='party');[chair(x,y,r) for x,y,r in((-1.25,.15,1.3),(1.25,.15,-1.3),(-.75,-.75,3.0),(.75,-.75,3.3))];cyl((0,-.02,.72),.24,.18,mat('cake',(.98,.80,.82),.7),bev=.03);cyl((0,-.02,.82),.245,.05,mat('ice',(.75,.20,.25),.5),bev=.02);cyl((0,-.02,.92),.018,.15,mat('cndl',(.4,.7,.95),.5));fl=sph((0,-.02,1.02),(.022,.022,.045),mat('fl',(1,.65,.15),.5,emit=9),seg=14);light((0,-.12,1.12),(0,.6,1.2),7,.1,(1,.6,.25),'POINT')
    [box((-1.5+.5*i,1.88,2.62-.10*(i%2)),(.26,.02,.26),mat('flag%d'%(i%3),((.75,.25,.2),(.85,.65,.2),(.25,.5,.7))[i%3],.8),None,.0,(0,pi/4,0)) for i in range(7)];D=Dust((0,.5,.4),40,(.4,.25,1.1));p.fade(.42);p.fade(.25,'arms','legs');c=S_(((0,-3.3,1.4),(0,0,1.02)),((0,-4.6,1.75),(0,0,1.0)),38)
    def u(k,t,T): p.sit((.8,.0),(.8,.0),head=(.16,0,.22*sin(T*.9)));p.look(sin(T*1.8));p.face('sad',0,p.idle(T));fl.scale=(.022,.022,.045+.008*sin(T*21));D(T,.7);c(k,T)
    return u
def crate():
    square(ox=.8);box((0,0,.24),(.85,.70,.48),mat('crt',(.60,.32,.12),.8),None,.03);[box((0,-.36,.12+.24*i),(.87,.03,.05),mat('crt2',(.42,.20,.07),.8),None,.01) for i in(0,1)];h=captain((0,0,.48));e=emp((.02,-.24,-.47),h.arm[1],(0,0,0));cyl((0,-.18,0),.05,.34,mat('meg',(.95,.95,.92),.4),e,(-pi/2,0,0),r2=.22);X=[folk(i,x,pi+a) for i,x,a in((0,(-1.0,-1.35,-.2),.3),(4,(1.0,-1.45,-.1),-.3))]+[folk(6,(-1.6,1.5,0)),folk(5,(1.6,1.6,0))];c=S_(((-1.0,-5.4,1.7),(0,0,1.40)),((.6,-4.9,1.5),(0,0,1.45)),40)
    def u(k,t,T): h.pose((.4,1.7+.4*sin(T*8)),(1.75,-.30),z=.05*bounce(T,2.4),head=(-.05,.06*sin(T*5),.15*sin(T*2.5)));say(h,'K',T,'joy',eyes='open');cheer(X,T,'happy',.35);c(k,T)
    return u
def crowd():
    square(ox=.3);X=crowd_(((0,(-.72,0,0)),(1,(.70,.05,0)),(2,(0,.95,0)),(4,(1.35,1.1,0)),(3,(-1.35,1.1,0)),(6,(.65,2.0,0)),(5,(-.6,2.0,0))));f=[fishtoy(None,(0,0,0),1.1,cc) for cc in((.95,.28,.06),(.12,.50,.85),(1,.70,.08))];c=S_(((-.2,-4.2,1.1),(0,0,1.25)),((.1,-3.4,1.2),(0,0,1.25)),36)
    def u(k,t,T):
        for i,p in enumerate(X): b=bounce(T+i*.11,2.6);p.pose((.4,2.3+.3*b),(.4,2.3-.3*b),z=.14*b,sq=-.04*b,head=(-.18*b,.08*sin(T*9+i),0));p.face('joy',max(.35*b,tk('C',T)))
        for i,o in enumerate(f): q=(t*.8+i*.23)%1;o.location=((-.8,.1,.9)[i],-.2,1.5+1.5*q*(1-q)*4*.45);o.rotation_euler=(0,T*5+i,0)
        c(k,T)
    return u
def back_():
    square(ox=-.4);p=grandpa((.32,0,0),-.1);h=captain((-.55,-.05,0),.35);D=Dust((.32,0,.1),50,(.4,.25,1.6),(1,.80,.35),3);f=confetti(80,at=(0,0,0));X=[folk(0,(-1.5,2.0,0)),folk(1,(1.6,2.0,0)),folk(4,(.3,2.8,0))];c=S_(((.2,-4.4,1.3),(-.05,0,1.18)),((-.1,-3.5,1.25),(-.05,0,1.2)),38)
    def u(k,t,T):
        x=ease(t/.55);p.fade(lerp(.3,1,x));D(T,1-ease((t-.6)*2));cheer(X,T,'joy',.7);b=bounce(T,2.);p.pose((.3,2.2+.2*b),(.3,2.2-.2*b),z=.07*b,sq=.10*(1-x));p.face('joy',.5*b);h.pose((.6,1.9),(.6,1.9),z=.14*bounce(T+.2,2.),head=(0,0,.15));say(h,'K',T,'joy');f(T);c(k,T)
    return u
def feet():
    room((.36,.58,.86),(.50,.28,.14),low=(.86,.84,.78),win='day',wx=1.15);box((-1.35,.85,.30),(1.1,1.9,.42),mat('bed',(.55,.28,.10),.6),None,.05);box((-1.35,.75,.56),(1.0,1.7,.18),mat('blk',(.90,.30,.12),.9),None,.08);box((-1.35,1.5,.68),(.75,.42,.18),mat('pil',WHITE,.9),None,.08);frame(-1.2,2.0,.7,.55);fishtoy(emp((-1.2,1.88,2.0)),(0,0,0),1.)
    h=captain((.12,-.1,0));D=Dust((.12,-.1,0),60,(.3,.2,.35));c=S_(((.1,-2.5,1.35),(.12,0,1.20)),((.25,-3.9,.95),(.12,0,.72)),40)
    def u(k,t,T): h.fade(lerp(1,.13,ease((k-.1)*2)),'legs');D(T,ease(k*3));h.pose((.35,.9+.1*sin(T*20)*(k>.4)),(.35,.9-.1*sin(T*20)*(k>.4)),head=(.38*ease((k-.25)*3),0,0),z=.05*ease(k*2)+.02*sin(T*3));say(h,'K',T,'neutral' if k<.4 else 'shock');h.look(0,-1.5*(k>.25));c(k,T)
    return u
def half(h,l=.15,t=1.,a=1.): h.fade(l,'legs');h.fade(t,'torso');h.fade(a,'arms')
def m_mom():
    room((.96,.80,.52),(.50,.27,.12),low=(.52,.72,.66),win='day');h=captain((-.40,-.22,0),.25);m=mom((.36,.0,0),-.30);table(-1.55,1.2,.9,.6);mug(None,(-1.5,1.1,.73));half(h);D=Dust((-.4,-.22,0),30,(.3,.2,.4));c=S_(((.2,-3.6,1.25),(0,0,1.10)),((-.1,-3.0,1.2),(-.02,0,1.14)),39)
    def u(k,t,T): x=ease((k-.35)*3);m.pose((1.25*x,.05-.3*x),(1.1*x,-.45*x),head=(.12*x,-.10*x,.35),lean=(.08*x,0,.1));m.face('joy' if x>.5 else 'happy');h.pose((.2,.3+.5*(1-x)),(.2,.3+.5*(1-x)),head=(0,.10*x,.1));say(h,'K',T,'neutral');D(T,.8);c(k,T)
    return u
def m_friends():
    square(ox=-1.);h=captain((0,-.1,0));X=[folk(4,(-.80,.25,0),.2),folk(5,(.80,.25,0),-.2),folk(3,(.1,1.3,0))];half(h);D=Dust((0,-.1,0),30,(.3,.2,.4));c=S_(((-.3,-5.0,1.25),(0,0,1.08)),((.2,-4.4,1.25),(0,0,1.10)),38)
    def u(k,t,T): cheer(X,T,'joy',.8);h.pose((.1,.5),(.1,.5),head=(0,0,.5*sin(T*4)));say(h,'K',T,'neutral');h.look(sin(T*4));D(T,.8);c(k,T)
    return u
def m_greg():
    square(ox=-.6);h=captain((-.45,0,0),.2);g=greg((.42,-.05,0),-.12);half(h);g.fade(.42);D=Dust((-.45,0,0),30,(.3,.2,.4));e=box((0,-.02,-.56),(.07,.07,.14),g.M('arms','h',(.9,.62,.46)),g.arm[1],.025);g.A('arms',e);c=S_(((.2,-3.3,1.2),(0,0,1.10)),((.05,-2.9,1.2),(.02,0,1.13)),39)
    def u(k,t,T): x=back(t/.25);g.pose((.1,.15),(2.6*x,.15),head=(0,.10,.05));g.face('joy',0,eyes='open');h.pose((.1,.4),(.1,.4),head=(0,0,.25));say(h,'K',T,'neutral');h.look(.9);D(T,.8);c(k,T)
    return u
def who():
    square('dusk',ox=.9);h=captain();h.fade(.12,'legs');D=Dust((0,0,0),36,(.3,.2,.6));X=[folk(6,(-1.5,2.8,0)),folk(3,(1.6,3.1,0))];c=S_(((0,-3.6,1.15),(0,0,1.05)),((0,-2.0,1.2),(0,0,1.22)),38)
    def u(k,t,T): h.fade(lerp(1,.45,k),'arms');[p.pose() or p.face('happy',0,p.idle(T)) for p in X];h.pose((1.7*ease(k*3-.3),.0),(.1,.12),head=(.10,.06,0));say(h,'K',T,'sad');h.look(.8*sin(T*2),.2);D(T,1);c(k,T)
    return u
def doorway(win='dusk'):
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win=win,wx=-1.25);box((.55,1.96,1.12),(1.25,.10,2.3),mat('skirt'),None,.02);box((.55,1.90,1.10),(1.05,.05,2.15),mat('dr',(.16,.34,.42),.6),None,.02);sph((.95,1.84,1.05),.05,gold_(),seg=16)
def gold_(): return mat('gold',(1,.72,.25),.25,1)
def gp_hello():
    doorway();p=grandpa((.0,.15,0));h=captain((-.62,-1.05,0),pi-.25);c=S_(((.42,-3.6,1.35),(-.05,0,1.30)),((.25,-3.2,1.38),(.0,0,1.36)),39);half(h,.12,1,.5)
    def u(k,t,T): p.pose((.1,.10),(.5+.5*sin(T*4)*0,.95+.35*sin(T*7)*(k<.5)),head=(.10,.05*sin(T*2),.18));say(p,'G',T);h.pose((.9,-.1),(.9,-.1));h.face();c(k,T)
    return u
def react():
    doorway();h=captain((0,-.1,0));half(h,.12,1,.5);a=mug(h.arm[0],(0,-.17,-.45));b=mug(h.arm[1],(0,-.17,-.45),(.85,.25,.12));D=Dust((0,-.1,.3),50,(.35,.2,.9));c=S_(((0,-2.9,1.25),(0,0,1.16)),((0,-1.75,1.25),(0,0,1.26)),39)
    def u(k,t,T):
        h.fade(lerp(1,.55,ease((k-.5)*2)),'torso');x=ease((k-.30)*4);h.pose((.95-.6*x,.0),(.95-.6*x,.0),head=(.08*x,.04*x,0));h.face('happy' if k<.28 else('shock' if k<.62 else 'sad'),0,h.idle(T),big=1+.18*x);h.tear(T,ease((k-.62)*4));D(T,x)
        for m,y in((a,0),(b,.12)): q=max(0,t-.34*3-y*.6);m.location.z=-.45-4.9*q*q
        c(k,T)
    return u
def oneperson():
    pier('dusk');h=captain((0,.1,0),.0);h.fade(.10,'legs');h.fade(.45,'torso');h.fade(.30,'arms');D=Dust((0,.1,0),70,(.35,.25,1.2));c=S_(((.3,-3.0,1.3),(0,0,1.05)),((-.2,-4.4,1.5),(0,0,1.02)),38)
    def u(k,t,T): h.pose((.05,.10),(.05,.10),head=(.22,0,.05*sin(T)));say(h,'K',T,'cry');h.tear(T);D(T,1);c(k,T)
    return u
def doctor():
    room((.80,.90,.92),(.70,.72,.72),low=(.45,.70,.74),win='dusk',wx=1.2);box((-1.15,1.95,2.0),(1.0,.05,1.05),mat('pst',WHITE,.8),None,.02);b=mat('brn',(.92,.50,.52),.7);[sph((-1.15+.17*x,1.90,2.05+.13*z),(.17,.06,.15),b,None,seg=20) for x,z in((-1,.5),(0,1),(1,.5),(-1.2,-.4),(0,0),(1.1,-.5),(-.2,-.9))]
    d=P((.50,.35,0),-.25,1.14,skin=(.46,.24,.13),top=(.45,.70,.85),coat=(.93,.94,.95),pants=(.20,.26,.34),shoes=(.9,.9,.9),hair=(.03,.02,.015),cut='bun',tall=.14,glasses=True);cl=box((0,-.16,-.40),(.36,.04,.46),mat('clip',(.55,.30,.12),.6),d.arm[0],.02);box((0,-.225,-.37),(.30,.02,.38),mat('clp',WHITE,.8),d.arm[0],.01);h=captain((-.55,-.15,0),.35);h.fade(.12,'legs');h.fade(.6,'torso');h.fade(.35,'arms');m=mom((-1.05,.55,0),.3);D=Dust((-.55,-.15,0),30,(.3,.2,.8));c=S_(((-.2,-5.2,1.5),(-.16,0,1.10)),((.1,-4.6,1.45),(-.14,0,1.12)),39)
    def u(k,t,T): d.pose((1.05,-.15),(.1,.12),head=(.10,.03*sin(T*2),.30));d.face('sad',.32*bounce(T,2.1));h.pose(head=(-.10,0,-.15));say(h,'K',T,'sad');h.look(.8,.8);m.pose((.6,-.2),(.6,-.2),head=(.10,0,-.1));m.face('sad',0,m.idle(T));D(T,.8);c(k,T)
    return u
W21=[.0,1.0,2.0]                                               # word times inside the line, set by render.py
def photos():
    """one picture frame, three photos; the boy fades out of each"""
    room((.62,.36,.24),(.34,.17,.08),win=None,key=.85);z=1.30;g=mat('gfr',(.85,.52,.12),.4,.2);[box((x,1.70,z+y),(w,.14,h),g,None,.03) for x,y,w,h in((0,.72,1.42,.12),(0,-.72,1.42,.12),(-.65,0,.12,1.5),(.65,0,.12,1.5))];cyl((0,1.72,2.35),.02,.5,mat('nail',(.2,.12,.08)));G=[];X=[]
    for i,c in enumerate(((.98,.72,.40),(.45,.72,.92),(.98,.58,.50))):
        o=[box((0,1.76,z),(1.25,.04,1.42),mat('sk%d'%i,c,.9),None,0),box((0,1.70,z-.62),(1.22,.16,.10),mat('gd%d'%i,((.70,.30,.16),(.20,.50,.22),(.55,.28,.18))[i],.9),None,0)];n0=len(lib.S.objects);b0=set(lib.S.objects)
        h=captain((-.27 if i<2 else 0,1.62,z-.57),.12 if i<2 else 0);h.r.scale=(.52,.16,.52) if i<2 else (.70,.18,.70);X.append(h);p=None
        if i<2: p=grandpa((.27,1.62,z-.57),-.12,hat='party' if i==0 else None);p.r.scale=(.56,.16,.56);p.face('joy');p.pose((.1,.3),(.1,.3))
        if i==0: cyl((.0,1.56,z-.50),.09,.10,mat('cake',(.98,.80,.82),.7));cyl((0,1.56,z-.42),.01,.08,mat('cndl',(.4,.7,.95)))
        if i==1: fishtoy(None,(-.02,1.56,z-.30),.5)
        h.face('joy' if i==0 else 'happy');h.pose((.1,.3),(.1,.3));G.append((o+[q for q in lib.S.objects if q not in b0],h,p))
    D=Dust((-.2,1.45,z-.4),50,(.25,.03,.7),seed=11);c=S_(((0,-1.25,z),(0,1.6,z)),((0,-.75,z),(0,1.6,z)),44)
    def u(k,t,T):
        i=max([j for j in range(3) if t>=W21[j]-.12] or [0])
        for j,(o,h,p) in enumerate(G):
            for q in o: q.hide_render=j!=i or bool(q.get('off',0)) or bool(q.get('z',0))
        h=X[i];x=ease((t-W21[i]-.18)/.62);h.fade(1-x);h.fade(1-x,'hat');D(T,.7*x)
        if i: [setattr(q,'hide_render',True) for j,(o,_,_) in enumerate(G) if j!=i for q in o]
        c(k,T)
    return u
def pierduo(mood,l,t_,a,hd=1.,x0=.0):
    pier(mood);bench();g=grandpa((.42,.26,.28),-.12);h=captain((-.48,.26,.30),.18);h.fade(l,'legs');h.fade(t_,'torso');h.fade(a,'arms');h.fade(hd,'head');D=Dust((-.48,.15,.3),40,(.3,.2,.9));return g,h,D
def pier_day():
    g,h,D=pierduo('day',.12,.6,.4);r1=rod(g.arm[1],(0,-.05,-.45),(1.0,0,0));c=S_(((-.5,-4.5,1.5),(0,0,1.0)),((-.1,-4.0,1.35),(0,0,1.02)),39);f=fishtoy(None,(0,0,0),1.)
    def u(k,t,T): g.sit((.8,0),(1.15+.05*sin(T*3),.05),head=(0,0,-.12));g.face('neutral',0,g.idle(T));h.sit((1.5+.2*sin(T*6),.3),(1.2,.2),head=(0,0,.35));say(h,'K',T,'happy');f.location=(-.80,-.35,.80+.08*bounce(T,2));f.rotation_euler=(0,.3*sin(T*9),0);D(T,.6);c(k,T)
    return u
def pier_rain():
    g,h,D=pierduo('rain',.10,.45,.28,.8);ra=rain(120);m=mat('umb',(.80,.14,.08),.6);cyl((-.05,.15,2.25),1.15,.42,m,None,v=8,r2=.04);cyl((-.05,.15,1.55),.02,1.4,mat('rodm',(.25,.12,.05)));c=S_(((-.1,-4.0,1.35),(0,0,1.15)),((0,-3.8,1.3),(0,0,1.16)),39)
    def u(k,t,T): g.sit((.8,-.1),(.8,0),head=(.06,0,-.2));g.face('neutral',0,g.idle(T));h.sit((.9,-.2),(1.1,.0),head=(0,0,.35));say(h,'K',T,'neutral');ra(T);D(T,.6);c(k,T)
    return u
def pier_snow():
    g,h,D=pierduo('snow',.07,.32,.20,.62);ra=rain(130,snow=True);[box((x,.20,1.86),(.5,.4,.05),mat('snw',(.95,.97,1),.9),None,.02) for x in()];sc=mat('scarf',(.80,.12,.10),.9);box((0,0,.0),(.60,.50,.14),sc,g.h,.05);c=S_(((0,-3.8,1.3),(0,0,1.05)),((.1,-3.6,1.3),(0,0,1.06)),39)
    def u(k,t,T): g.sit((.9,-.2),(.9,-.2),head=(.10,.02*sin(T*20),-.15));g.face('sad',0,g.idle(T));h.sit((.8,-.2),(1.0,0),head=(0,.10,.35));say(h,'K',T,'sad');ra(T);D(T,.7);c(k,T)
    return u
def ask():
    g,h,D=pierduo('dusk',.04,.20,.13,.42);c=S_(((0,-3.7,1.25),(-.02,0,1.05)),((-.18,-3.0,1.2),(-.08,0,1.10)),40)
    def u(k,t,T): g.sit((.7,0),(.7,0),head=(.10,0,-.10));g.face('neutral',0,g.idle(T));h.sit((.8,-.1),(.6,0),head=(.02,0,.42));say(h,'K',T,'cry');h.look(.7);h.tear(T);D(T,.9);c(k,T)
    return u
def sorry():
    g,h,D=pierduo('dusk',.03,.14,.09,.30);c=S_(((.05,-2.6,1.32),(.28,0,1.20)),((.2,-2.1,1.32),(.36,0,1.25)),41)
    def u(k,t,T): g.sit((.7,0),(.7,0),head=(.12,.05*sin(T*2.2),-.40));say(g,'G',T,'sad');g.look(-.7,-.3);h.sit((.6,0),(.5,0),head=(.20,0,.2));h.face('cry');h.tear(T);D(T,.8);c(k,T)
    return u
def gone():
    g,h,D=pierduo('dusk',.0,.10,.06,.26);c=S_(((-.2,-2.9,1.2),(-.30,0,1.02)),((-.1,-4.2,1.35),(-.05,0,.85)),40);z0=h.h
    def u(k,t,T):
        x=ease(t/1.0);h.fade(.10*(1-x),'torso');h.fade(.06*(1-x),'arms');h.fade(.26*(1-x),'head');D(T,1-ease((t-1.5)));h.sit((.4,0),(.4,0),head=(.15,0,.1));h.face('cry',0,1,'shut');f=min(1,max(0,t-1.05)/.55);y=1-(1-f)**2 if 0 else f*f;h.hat.location=(0,-.05*y,.56-.80*y-(.05*sin(f*pi)));h.hat.rotation_euler=(.1*f,.5*sin(f*7)*(1-f),.3*f);g.sit((.7,0),(.7,0),head=(.16,0,-.15-.45*ease((t-1.5)*2)));g.face('sad',0,g.idle(T));c(k,T)
    return u
def lonehat(p,loc,rot=(0,0,0)): e=emp(loc,p,rot);paperhat(e,mat('pa1',(.92,.90,.84),.8),mat('ln1',(.45,.46,.50),.8),mat('fi1',(.90,.16,.05),.6));return e
def pickup():
    pier('dusk');bench();g=grandpa((0,.26,.28));e=lonehat(None,(0,-.42,.95));D=Dust((0,-.4,.9),30,(.5,.2,.4),(1,.8,.4),5);c=S_(((0,-2.6,1.25),(0,0,1.02)),((0,-2.2,1.25),(0,0,1.14)),40)
    def u(k,t,T): x=ease(t/.9);z=lerp(.52,.74,x);e.scale=(.82,)*3;e.location=(0,-.42,z);e.rotation_euler=(-.20,0,.10*sin(T*1.4));g.sit((.75+.22*x,-.12),(.75+.22*x,-.12),head=(.32-.10*x,.04*sin(T*1.6),0));say(g,'G',T,'sad');g.look(0,-1.2);D(T,.5*x);c(k,T)
    return u
def love():
    pier('dusk');bench();g=grandpa((.30,.26,.28),-.05);e=lonehat(None,(-.1,-.42,.98));h=captain((-.50,.26,.30),.18,hat=False);h.fade(0);D=Dust((-.50,.1,.3),80,(.35,.25,1.2),(1,.82,.40),6);c=S_(((.15,-2.1,1.32),(.26,0,1.28)),((-.05,-3.1,1.28),(-.05,0,1.14)),41)
    def u(k,t,T):
        q=ease((k-.60)/.22);e.scale=(lerp(.82,1,q),)*3;a=Vector((.28,-.42,.74));b=Vector((-.50,.20,1.52));o=a.lerp(b,q);o.z+=.25*sin(q*pi);e.location=o;e.rotation_euler=(-.2*(1-q),0,.18*q);g.sit((.97+.2*q,-.1),(.97,-.15),head=(.12,.03*sin(T*2),-.05-.5*q),lean=(0,0,-.25*q));say(g,'G',T,'cry' if q<.5 else 'happy');g.look(-.5*q,-.6*(1-q));g.tear(T,1);v=ease((k-.80)/.20);h.fade(.30*v);h.sit((.4,0),(.4,0),head=(0,0,.2));h.face('neutral',0,1,'shut');D(T,q);c(k,T)
    return u
def return_():
    g,h,_=pierduo('dawn',.3,.3,.3,.3);D=Dust((-.48,.1,.3),110,(.45,.3,1.3),(1,.82,.40),7);L=light((-.48,-.9,1.1),(-.48,.2,1.),0,.5,(1,.80,.45));c=S_(((-.45,-3.2,1.2),(-.30,0,1.10)),((-.25,-2.5,1.25),(-.22,0,1.15)),40)
    def u(k,t,T):
        for i,p in enumerate(('legs','torso','arms','head')): h.fade(lerp(.3,1,ease((t-.10-.16*i)/.35)),p)
        L.data.energy=42*math.exp(-((t-.55)/.30)**2);D(T,1-ease((t-1.)*1.2));x=ease((t-.5)*2.5);h.sit((.3+1.0*x,.5*x),(.3+1.0*x,.5*x),head=(.25*(1-x),0,.1+.25*x*sin(T*4)));say(h,'K',T,'joy' if x>.6 else 'neutral',eyes='open');h.look(.3*sin(T*4),-1*(1-x));g.sit((.7,.3*x),(.7,.3*x),head=(0,0,-.4));g.face('joy',.3*x);g.tear(T,1);c(k,T)
    return u
def hug():
    pier('dawn');bench();g=grandpa((.24,.10,0),-.55);h=captain((-.30,-.02,0),.75);D=Dust((0,0,.2),60,(.8,.4,1.4),(1,.85,.45),8);c=S_(((0,-3.0,1.25),(0,0,1.12)),((0,-3.9,1.5),(0,0,1.15)),40)
    def u(k,t,T): x=ease(t/.35);w=.03*sin(T*4);h.r.location.x=-.62+.36*x;h.pose((1.55,-.35*x),(1.55,-.25*x),head=(0,.16*x+w,-.1));h.face('joy',tk('K',T),eyes='happy');h.tear(T,.7);g.pose((1.35,-.45*x),(1.25,-.55*x),head=(.18,-.14*x+w,.1),lean=(.10*x,0,0));g.face('joy',0,eyes='shut');g.tear(T,.8);D(T,1-.5*k);c(k,T)
    return u
def breakfast():
    p=living('day',1.15);h=captain((-1.25,-.55,0),.8);tr=box((0,-.42,-.42),(.72,.42,.04),mat('tray',(.55,.28,.10),.6),None,.015);c=S_(((-.6,-4.2,1.5),(-.10,0,1.05)),((-.3,-3.7,1.35),(-.12,0,1.08)),39);e=emp();tr.parent=e;tr.location=(0,0,0);mug(e,(-.18,0,.10));mug(e,(.18,0,.10),(.85,.25,.12));cyl((0,.02,.035),.10,.02,mat('plt',WHITE,.3),e);cyl((0,.02,.07),.075,.05,mat('panc',(.80,.45,.12),.7),e)
    def u(k,t,T): x=lerp(-1.55,-.72,ease(k*1.15));h.r.location=(x,-.42,0);h.walk(T,1.7,.0);h.leg[0].rotation_euler.x=.5*sin(T*10);h.leg[1].rotation_euler.x=-.5*sin(T*10);[setattr(a,'rotation_euler',(-1.25,-.18*d,0)) for a,d in zip(h.arm,(1,-1))];say(h,'K',T);e.location=(x+.42,-.86,.62+.02*sin(T*20));e.rotation_euler=(0,0,.8);p.sit((.7,.05),(.7,.05),head=(0,0,.30*ease(k*2)));p.face('neutral' if k<.5 else 'happy',0,p.idle(T));c(k,T)
    return u
def hello2():
    p=living('day',1.15);h=captain((-.78,-.30,0),.7);c=S_(((-.10,-4.0,1.35),(-.12,0,1.12)),((-.05,-3.5,1.32),(-.10,0,1.14)),39)
    def u(k,t,T): p.sit((.7,.05),(1.0,.55+.35*sin(T*7)*(k<.4)),head=(.05,.04*sin(T*2),.28));say(p,'G',T);h.pose((.1,.15),(.1,.15),head=(0,.05,-.05));h.face('happy' if k<.85 else 'joy',0,h.idle(T));h.look(.7,.3);c(k,T)
    return u
def loop_():
    p=living('day',1.15);h=captain((-.55,-.30,0),.25);c=S_(((.1,-3.6,1.35),(-.10,0,1.10)),((-.45,-2.4,1.12),(-.50,0,1.18)),38)
    def u(k,t,T): x=back((t-.9)/.3);p.sit((.7,.05),(.7,.05),head=(.05,0,.45));p.face('happy',0,p.idle(T));h.pose((.2+.3*x,.2+1.2*x),(.2+.3*x,.2+1.2*x),head=(0,.05*sin(T*4),-.15));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
# ---- meme guest
def m_tung():
    import memes;return memes.tungnight()
