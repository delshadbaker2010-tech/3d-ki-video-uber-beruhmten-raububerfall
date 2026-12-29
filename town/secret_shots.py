"""shots of "secret" """
from town import *
from forget_shots import ENV,tk,S_,say,bounce,crowd_,cheer,CROWD,living
from future_shots import Run,hugpair
from truth_shots import nightroom,board
from house_shots import nite
from house_shots import ground
KEEP=('greg1', 'cakesit', 'flat', 'pack', 'thatship')
STILL=('cakesit', 'alltown', 'thatship')
SH=[(0,0,'open_'),(0,7,'except_'),(1,0,'stoptalk'),(2,0,'greg1'),(3,0,'paper_'),(3,5,'bucket'),(4,0,'cakesit'),(5,0,'whatcake'),(6,0,'bday'),(7,0,'july'),(8,0,'listen'),(9,0,'momsays'),(10,0,'sendaway'),(11,0,'pack'),(12,0,'myhat'),(12,5,'dadmade'),(12,11,'tosea'),(13,0,'threey'),(14,0,'walkharb'),(15,0,'alltown'),(16,0,'lights_'),(16,4,'shrimp'),(17,0,'momcry'),(18,0,'turnar'),(19,0,'thatship'),(20,0,'aman'),(20,8,'samehat'),(21,0,'permis'),(22,0,'silent'),(22,4,'justran'),(23,0,'hussrun'),(23,2,'hugdad'),(24,0,'wassec'),(25,0,'flat'),(26,0,'best')]
def dad(loc=(0,0,0),rz=0,**k): return P(loc,rz,1.16,**dict(dict(skin=(.86,.52,.33),top=(.05,.12,.32),stripe=(.93,.92,.88),pants=(.18,.20,.28),shoes=(.10,.06,.04),hair=(.36,.10,.03),cut='mop',hat='paper',beard=(.40,.12,.03),tall=.16),**k))
def cake(p=None,loc=(0,0,0),k=1.,fl_=1.):
    e=emp(loc,p);e.scale=(k,k,k*fl_);cyl((0,0,.10),.32,.20,mat('cak1',(.98,.82,.55),.8),e,bev=.03);cyl((0,0,.21),.33,.06,mat('cak2',(.95,.35,.42),.5),e,bev=.025);[sph((.24*cos(i*.9),.24*sin(i*.9),.27),.045,mat('cher',(.85,.04,.06),.3),e,seg=12) for i in range(7)];return e
def flags(y=1.5,z=2.7,w=2.4,n=9):
    C_=[(.95,.25,.15),(1,.72,.08),(.15,.50,.90),(.25,.70,.35)];P_=[(-w+2*w*i/n,y,z-.35*(1-(2*i/n-1)**2)) for i in range(n+1)];tube(P_,.015,mat('rope',(.70,.50,.25),.9));F=[]
    for i in range(n): x=(P_[i][0]+P_[i+1][0])/2;q=(P_[i][2]+P_[i+1][2])/2;e=emp((x,y,q));cyl((0,0,-.17),.19,.03,mat('flg%d'%(i%4),C_[i%4],.8),e,(pi/2,0,0),v=3);e.children[0].rotation_euler=(pi/2,pi,0);F.append(e)
    return lambda T:[setattr(e,'rotation_euler',(.15*sin(T*4+i),0,0)) for i,e in enumerate(F)]
def bulbs(y=1.3,z=3.1,w=2.4,n=11): [sph((-w+2*w*i/n,y,z-.4*(1-(2*i/n-1)**2)),.06,mat('blb',(1,.80,.40),.4,emit=5),None,seg=12) for i in range(n+1)]
def ship2(loc=(0,0,0),k=1.):
    """friendly white and red sailing ship"""
    e=emp(loc);e.scale=(k,)*3;r=mat('shr',(.80,.12,.08),.5);w=mat('ktw',WHITE,.6);d=mat('shd2',(.50,.26,.10),.7)
    for i in range(4): a=1-.09*(3-i);box((0,0,.15+.30*i),(3.4*a,1.5*a,.32),r if i<3 else w,e,.06)
    box((0,0,1.33),(3.3,1.45,.06),d,e,.02);[box((-1.6+.32*i,-.70,1.58),(.05,.05,.45),w,e,.01) for i in range(11)];box((0,-.70,1.80),(3.35,.06,.06),w,e,.01);cyl((0,.1,3.0),.08,3.6,d,e);cyl((0,.1,4.1),.05,2.2,d,e,(0,pi/2,0));sa=mat('sail',(.93,.88,.76),.9);box((0,.04,3.15),(2.1,.05,1.8),sa,e,.05);fishtoy(emp((0,-.02,3.15),e),(0,0,0),2.0);box((.9,.1,1.75),(.9,.8,.8),w,e,.05);[cyl((-1.1+.7*i,-.76,.80),.13,.05,mat('blb'if 0 else 'prt',(1,.80,.40),.4,emit=2),e,(pi/2,0,0),v=20) for i in range(4)];return e
def whisper(T,ps,on=1): 
    for i,p in enumerate(ps): p.face('neutral',.55*on*bounce(T+i*.27,3.6))
def open_():
    square();h=captain();X=crowd_();c=S_(((-.5,-3.6,.95),(0,0,1.15)),((.1,-4.3,1.25),(0,0,1.22)),34)
    def u(k,t,T):
        a=back(t/.35);whisper(T,X);[p.pose((.1,.1),(2.2,-.45),head=(0,0,(-.5 if i%2 else .5))) for i,p in enumerate(X)];h.pose((.35,.2+1.75*a+.12*sin(T*9)),(.35,.2+1.75*a-.12*sin(T*9)),z=.05*bounce(T,1.6),head=(0,.06*sin(T*4),.10*sin(T*3)));say(h,'K',T);c(k,T)
    return u
def except_():
    square();h=captain();X=crowd_();c=S_(((0,-3.4,1.2),(0,0,1.18)),((0,-2.5,1.2),(0,0,1.2)),38)
    def u(k,t,T): [(p.pose((.1,.1),(.1,.1)),p.face('shock' if k<.5 else 'neutral',0,p.idle(T)),p.look((-1 if p.x0.x>0 else 1)*.9)) for p in X];h.pose((.1,.1),(.1,.1),head=(0,0,.35*sin(T*2.4)));say(h,'K',T,'neutral');h.look(sin(T*2.4));c(k,T)
    return u
def stoptalk():
    square(ox=1.);A=folk(0,(.05,.35,0),.6);B=folk(1,(.95,.35,0),-.6);h=captain((-1.6,-.3,0),.6);c=S_(((0,-4.2,1.3),(.05,0,1.2)),((.05,-3.7,1.3),(.05,0,1.2)),37)
    def u(k,t,T):
        x=k>.52;h.r.location.x=-1.9+1.15*ease(k*1.9);h.walk(T,1.8,.45*(k<.52));say(h,'K',T,'happy' if not x else 'neutral');h.look(.8)
        for i,p in enumerate((A,B)): p.pose((.2,.2),(1.8 if not x else .1,-.5 if not x else .1),head=(0,0,0 if not x else (-.9 if i==0 else .1)));p.face('joy' if not x else 'neutral',.6*bounce(T+i*.3,3.3)*(not x),1,'open');p.look(0 if not x else -.9,.7*(x and i==1))
        c(k,T)
    return u
def greg1():
    square(ox=-.6);g=greg((.25,0,0));h=captain((-.72,.1,0),.5);W=[word('BLA',(0,0,0),.22,mat('zz',(.12,.10,.16),.6)) for _ in range(6)];tp=box((0,-.29,.13),(.34,.03,.13),mat('tapee',(.70,.72,.76),.4,.3),g.h,.01);c=S_(((0,-3.6,1.3),(.0,0,1.25)),((.1,-3.0,1.3),(.08,0,1.28)),38)
    def u(k,t,T):
        x=k>.55;tp.hide_render=not x;g.pose((.5,.7+.3*sin(T*9)) if not x else (.1,.1),(.5,.7-.3*sin(T*9)) if not x else (.1,.1));g.face('joy' if not x else 'neutral',.8*bounce(T,4)*(not x),1,'open');[(setattr(o,'hide_render',x),setattr(o,'location',(.55+.35*sin(i*2.),-.1,1.5+1.1*((T*.8+i/6)%1)))) for i,o in enumerate(W)];h.pose(head=(0,0,-.1));say(h,'K',T,'neutral' if not x else 'shock');h.look(.8);c(k,T)
    return u
def paper_():
    board();p=folk(1,(.1,.4,0),0,glasses=True);pp=box((0,-.10,-.52),(.42,.03,.55),mat('envw',(.80,.68,.46),.9),p.arm[1],.01);c=S_(((.2,-3.6,1.4),(0,0,1.3)),((0,-3.2,1.4),(0,0,1.3)),38)
    def u(k,t,T): x=ease(k*4-1.2);p.pose((.1,.1),(1.4-1.9*x,.1+.1*x),head=(0,0,-.2*x));p.face('shock' if k<.4 else 'happy',0,p.idle(T));p.look(-.8);c(k,T)
    return u
def bucket():
    square(ox=1.);b=folk(0,(0,0,0));e=emp((0,-.05,-.58),b.arm[1]);cyl((0,0,-.12),.15,.28,mat('steel',(.6,.62,.66),.2,1),e,r2=.19);cyl((0,0,.02),.17,.02,mat('pnt',(.95,.30,.15),.4),e);sp=[sph((x,-.18,z),(.06,.02,.05),mat('pnt'),b.t,seg=12) for x,z in((-.1,.3),(.12,.15),(.05,.42))];c=S_(((.1,-3.6,1.2),(0,0,1.1)),((0,-3.2,1.2),(0,0,1.1)),38)
    def u(k,t,T): x=ease(k*4-1.2);b.pose((.1,.1),(.9-1.5*x,.2),head=(0,.05,.2*x),lean=(0,0,.3*x));b.face('shock' if k<.4 else 'joy',.3*(k>.4),1,'open');b.look(.8);c(k,T)
    return u
def cakesit():
    p=living(g=False);g=grandpa((.35,-.05,0),-.1);e=cake(None,(.35,.42,.52),.85);D=Dust((.35,.3,.7),40,(.4,.3,.5),(.98,.60,.62),5);c=S_(((-.1,-3.9,1.4),(.2,0,1.12)),((.1,-3.4,1.4),(.25,0,1.12)),38)
    def u(k,t,T): x=ease(k*3.4-1.5);g.r.location.y=-.05+.40*x;g.r.location.x=-.55+.90*ease(k*3.4-.6);(g.pose((.3,.4),(.3,.4),head=(0,0,.5*sin(T*7))) if x<.6 else (g.sit((.7,.1),(.7,.1)),setattr(g.r.location,'z',.36)));x>=.6 or setattr(g.r.location,'z',0);e.scale=(.85*(1+.3*x),.85*(1+.3*x),.85*(1-.85*x));D(T*1.5,1.6*(x>.6)*(1-k));g.face('shock' if x<.6 else 'neutral',0,g.idle(T));g.look(-.8);c(k,T)
    return u
def whatcake():
    p=living();h=captain((-.80,-.25,0),.55);e=cake(None,(.35,.34,.44),1.35,.25);c=S_(((0,-3.6,1.4),(.12,0,1.15)),((.2,-2.7,1.4),(.28,0,1.22)),38)
    def u(k,t,T): p.sit((.7,.1),(.7,.1),head=(0,.05,.2));p.r.location.z=.36;say(p,'G',T,'neutral');p.look(-.8*(k<.5),.6*(k>=.5));h.pose(head=(0,.12,0));h.face('neutral',0,h.idle(T));h.look(.7);c(k,T)
    return u
def bday():
    p=living('day',g=False,ch=False);h=captain((0,-.1,0),hat=False);cone=cyl((0,0,.72),.22,.45,mat('pty',(1,.75,.05),.6),h.h,v=24,r2=.02);b=[(sph((x,.3,z),(.22,.22,.27),mat('bal%d'%i,cc,.25),None,seg=24)) for i,(x,z,cc) in enumerate(((-.75,2.0,(.95,.25,.2)),(.78,2.2,(.2,.5,.95)),(-.45,2.45,(1,.75,.1))))];f=confetti(60);c=S_(((0,-3.7,1.3),(0,0,1.35)),((0,-3.3,1.3),(0,0,1.35)),38)
    def u(k,t,T): f(T);[setattr(o.location,'z',o.location.z+.004*sin(T*3+i)) for i,o in enumerate(b)];h.pose((.3,2.),(.3,2.),z=.07*bounce(T,2.4));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
def july():
    square('day',ox=.8);tone((.52,.62,.78),.85,(.82,.88,.96));s=rain(90,(.95,.97,1),snow=True);h=captain((0,-.1,0),hat=False);cyl((0,0,.72),.22,.45,mat('pty',(1,.75,.05),.6),h.h,(0,.35,0),v=24,r2=.02);box((0,30,.005),(160,90,.1),mat('snw',(.88,.92,.98),.9),None,0);c=S_(((0,-3.5,1.3),(0,0,1.2)),((0,-3.0,1.3),(0,0,1.2)),38)
    def u(k,t,T): s(T);h.pose((1.,-.35),(1.,-.35),head=(.05,.03*sin(T*45),0));say(h,'K',T,'neutral');c(k,T)
    return u
def listen():
    room((.30,.32,.52),(.24,.17,.15),low=(.20,.24,.42),win=None,key=.6);d=mat('ddr',(.45,.24,.12),.7);box((.55,.8,1.15),(1.1,.10,2.3),d,None,.03);[box((.55,.74,z),(.8,.03,.75),mat('ddr2',(.52,.29,.15),.7),None,.02) for z in(.65,1.6)];sph((.12,.68,1.05),.055,mat('gold',(1,.72,.25),.25,1));box((.55,.80,.02),(1.05,.12,.05),mat('lne',(1,.75,.35),.5,emit=5),None,0);h=captain((-.22,.12,0),.5,hat=False);light((.5,-.4,.3),(.0,.2,.8),14,.3,(1,.72,.35));c=S_(((.1,-3.8,1.4),(.05,0,1.15)),((.05,-3.2,1.3),(.03,0,1.15)),38)
    def u(k,t,T): h.pose((.1,.1),(1.6,.2),head=(0,.18,.25),lean=(0,.10,0));say(h,'K',T,'neutral');h.look(.8);c(k,T)
    return u
def momsays():
    room((.95,.60,.30),(.46,.22,.09),low=(.30,.46,.36),win='night',key=.75);table(0,-.2,1.5,.7,.66);m=mom((0,.40,0));A=folk(0,(-.85,.35,0),.4);G=grandpa((.85,.38,0),-.4);box((0,-.2,.67),(.12,.12,.2),mat('lampg1',(1,.80,.45),.4,emit=6),None,.03);light((0,-.4,1.3),(0,.4,1.2),4,.5,(1,.70,.35));c=S_(((0,-3.8,1.5),(0,0,1.30)),((0,-3.1,1.5),(0,0,1.35)),38)
    def u(k,t,T): m.pose((.9,-.1),(1.9,-.3),head=(.08,.04*sin(T*4),0));say(m,'M',T,'neutral');m.look(.7*sin(T*2));[(p.pose((.8,-.1),(.8,-.1),head=(.08+.10*bounce(T,1.5)*(k>.6),0,0)),p.face('neutral',0,p.idle(T))) for p in(A,G)];c(k,T)
    return u
def sendaway():
    nightroom();h=captain((0,-.10,.50),0,hat=False);c=S_(((0,-3.2,1.5),(0,0,1.24)),((0,-2.5,1.5),(0,0,1.28)),38)
    def u(k,t,T): h.sit((1.0,-.25),(1.0,-.25),head=(.12,.03*sin(T*1.5),0));say(h,'K',T,'sad');h.look(0,-.5);h.tear(T,ease(k*2));c(k,T)
    return u
def pack():
    nightroom(.9);b=emp((0,-.55,.0));m=mat('bag2',(.55,.28,.10),.7);box((0,0,.22),(1.0,.50,.36),m,b,.05);box((0,.26,.60),(1.0,.08,.42),m,b,.04);h=captain((0,.12,0),0,hat=False);tb=emp((0,0,0));box((0,0,0),(.05,.05,.42),mat('tbb',(.2,.6,.95),.4),tb,.02);box((0,-.05,.17),(.05,.08,.12),mat('ktw',WHITE,.6),tb,.01);bo=emp((0,0,0));sph((0,0,0),(.20,.20,.20),mat('bowl',(.70,.88,1),.05,alpha=.22),bo,seg=30);fishtoy(bo,(0,0,0),.45);c=S_(((0,-3.8,1.6),(0,0,.95)),((0,-3.4,1.6),(0,0,.95)),38)
    def u(k,t,T):
        for o,a,x in((tb,.38,-.25),(bo,.70,.2)): f=ease((k-a)*5);o.location=(x,-.50,1.9-1.42*f);o.scale=(max(.001,ease((k-a+.12)*8)),)*3;o.rotation_euler=(0,.4*sin(T*4)*(1-f),0)
        h.pose((.9,-.1),(.9,-.1),head=(.18,0,0));say(h,'K',T,'sad');h.look(0,-1);c(k,T)
    return u
def myhat():
    nightroom(.9);h=captain((0,-.1,0));light((.4,-1.6,1.7),(0,0,1.2),16,.4,(1,.72,.38));c=S_(((0,-3.0,1.3),(0,0,1.3)),((0,-2.5,1.35),(0,0,1.35)),38)
    def u(k,t,T): x=1-ease(k*2);[setattr(o.location,'z',o.location.z) for o in()];h.pose((2.6 if k<.6 else .2,-.1),(2.6 if k<.6 else .2,-.1),head=(.05,0,0));say(h,'K',T,'sad' if k<.5 else 'happy');h.look(0,.8*(k<.6));c(k,T)
    return u
def dadmade():
    pier('day');bench();d=dad((.36,.28,.28),-.25);h=captain((-.36,.26,.30),.3,hair=(.42,.13,.035));h.r.scale=(.82,)*3;D=Dust((0,0,.3),50,(.9,.4,1.4),(1,.92,.65),8);c=S_(((.2,-4.2,1.4),(0,0,1.12)),((0,-3.6,1.3),(0,0,1.14)),39)
    def u(k,t,T): D(T,1);d.sit((.6,.0),(2.0*(1-ease(k*2-1))+.5,-.7),head=(.08,-.08,.15));d.face('joy',0);d.look(-.8,-.5);h.sit((.8,.2),(.8,.2),head=(-.08,.06*sin(T*4),-.2));h.face('joy',.3,eyes='open');h.look(.7,.6);c(k,T)
    return u
def tosea():
    pier('dusk');h=captain((-.45,-.2,0),pi-.2);h.r.scale=(.85,)*3;s=ship2((.4,14,-1.0),1.);c=S_(((0,-4.6,1.5),(0,0,1.5)),((-.05,-4.2,1.5),(0,0,1.5)),37)
    def u(k,t,T): s.location=(.5+1.2*k,14+9*k,-1.0+.08*sin(T*2));s.rotation_euler=(0,.03*sin(T*1.7),0);h.pose((.1,.1),(.4,2.3+.35*sin(T*6)));h.face();c(k,T)
    return u
def threey():
    nightroom(.9);h=captain((0,-.1,0));light((.4,-1.6,1.7),(0,0,1.2),12,.4,(1,.72,.38));c=S_(((0,-2.3,1.35),(0,0,1.32)),((0,-1.9,1.35),(0,0,1.35)),38)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(.08,0,0));say(h,'K',T,'cry');h.tear(T,1);c(k,T)
    return u
def walkharb():
    pier('dusk');h=captain((0,-.3,0),pi);b=box((0,-.05,-.68),(.42,.24,.34),mat('bag2',(.55,.28,.10),.7),h.arm[0],.04);c=S_(((.6,-4.6,1.5),(0,0,1.1)),((.2,-5.4,1.8),(0,0,1.2)),37)
    def u(k,t,T): h.r.location.y=-1.2+1.5*k;h.walk(T,1.2,.35);h.h.rotation_euler=(.14,0,0);h.face();c(k,T)
    return u
TOWN=((0,(-.95,.9,0)),(1,(.95,.9,0)),(2,(-.45,1.7,0)),(5,(.45,1.7,0)),(6,(-1.35,2.2,0)),(4,(1.35,2.2,0)))
def alltown():
    pier('dusk');X=crowd_(TOWN);m=mom((0,.75,0));g=grandpa((-.0,2.4,0));f=flags(2.8,3.0);bulbs(2.6,3.4);h=captain((-.35,-1.2,0),pi-.2);L=light((0,-.5,3.),(0,1.2,1.),0,1.,(1,.80,.45));c=S_(((.4,-4.4,1.5),(0,0,1.25)),((.3,-4.8,1.6),(0,0,1.35)),37)
    def u(k,t,T): f(T);L.data.energy=70*ease(k*4);[(p.pose((.2,.3),(.2,.3)),p.face('happy',0,p.idle(T))) for p in X+[m,g]];h.pose((.4,.6),(.4,.6),z=.05*max(0,1-t*4));h.face();c(k,T)
    return u
def lights_():
    pier('dusk');X=crowd_(TOWN);f=flags(1.3,2.75);bulbs(1.1,3.15);L=light((0,-.5,3.),(0,1.2,1.),70,1.,(1,.80,.45));c=S_(((-.5,-3.6,1.1),(0,1,2.0)),((.5,-3.8,1.2),(0,1,1.9)),38)
    def u(k,t,T): f(T);cheer(X,T,'joy',.6);c(k,T)
    return u
def shrimp():
    pier('dusk');bulbs(1.3,2.9);g=greg((0,0,0),skin=(.90,.62,.46),top=(.95,.24,.12));s=mat('shrm',(.95,.24,.12),.6);sd=mat('shrm2',(.75,.13,.07),.6);box((0,.05,.56),(.78,.70,.18),s,g.h,.08);[box((.38*d,.05,.28),(.10,.66,.55),s,g.h,.04) for d in(-1,1)];[tube([(.15*d,-.25,.64),(.35*d,-.45,.95),(.60*d,-.35,1.15)],.022,sd,g.h) for d in(-1,1)];[box((0,.02,.02+.14*i),(.62-.02*i,.52,.10),sd if i%2 else s,g.t,.04) for i in range(3)];[tube([(.30*d,-.15,.05+.13*i),(.48*d,-.28,-.02+.13*i)],.03,sd,g.t) for d in(-1,1) for i in range(3)];L=light((0,-2.,2.2),(0,0,1.),12,.6,(1,.85,.65));c=S_(((0,-3.6,1.3),(0,0,1.3)),((0,-3.0,1.3),(0,0,1.32)),38)
    def u(k,t,T): g.pose((.3,1.4+.4*sin(T*8)),(.3,1.4-.4*sin(T*8)),z=.05*bounce(T,2.6),lean=(0,.08*sin(T*8),0));g.face('neutral' if k<.7 else 'joy',0,g.idle(T));c(k,T)
    return u
def momcry():
    pier('dusk');bulbs(1.6,3.0);m=mom((0,0,0));X=[folk(0,(-1.0,1.2,0)),grandpa((.95,1.1,0))];light((0,-2.,2.2),(0,0,1.3),30,.6,(1,.85,.65));c=S_(((0,-3.2,1.45),(0,0,1.38)),((0,-2.6,1.45),(0,0,1.42)),39)
    def u(k,t,T): m.pose((1.5,-.45),(1.5,-.45),head=(.05,.03*sin(T*2),0));m.face('happy',0,m.idle(T));m.tear(T,1);[(p.pose(),p.face('happy',0,p.idle(T))) for p in X];c(k,T)
    return u
def turnar():
    pier('dusk');m=mom((.42,.15,0),-.35);h=captain((-.42,-.15,0),.6);light((0,-2.,2.2),(0,0,1.3),30,.6,(1,.85,.65));c=S_(((0,-3.5,1.4),(0,0,1.28)),((-.1,-2.9,1.4),(-.06,0,1.28)),39)
    def u(k,t,T): x=t>1.35;m.pose((.2,.2),(1.4*ease(k*3-.3),-.1),head=(.08,.04,0));say(m,'M',T,'happy');m.tear(T,1);m.look(-.7,-.5);h.pose((.1,.1),(.1,.1),head=(-.06,0,-.2 if not x else .1));h.face('sad' if not x else 'shock',0,h.idle(T));h.look(.7 if not x else 0,.6);c(k,T)
    return u
def thatship():
    pier('dusk');s=ship2((0,13,-1.),1.1);h=captain((-.85,-.6,0),pi-.3);X=[mom((.95,-.4,0),pi+.2)];gl=light((0,8,6),(0,13,2),500,2.,(1,.80,.55));c=S_(((.1,-4.8,1.6),(0,3,2.4)),((0,-4.4,1.7),(0,3,2.5)),36)
    def u(k,t,T): s.location=(-1.2+1.2*ease(k),17-5.0*ease(k),-1.0+.08*sin(T*2));s.rotation_euler=(0,.03*sin(T*1.7),0);[(p.pose((.1,.1),(.1,.1),head=(-.1,0,0)),p.face()) for p in X+[h]];c(k,T)
    return u
def deck():
    tone((.36,.14,.42),.85,(1,.40,.14));sun((1.05,.25,-.55),2.6,(1,.62,.34));light((0,-3.6,2.4),(0,0,1.),80,2.2,(1,.85,.75));sph((-2.4,60,6.),4.6,mat('sunb',(1,.70,.25),.9,emit=3.4),seg=40);box((0,40,-2.),(200,90,.1),mat('seadusk',(.55,.18,.20),.12),None,0);[box((0,-.9+.24*j,-.03),(3.6,.23,.07),mat('dk%d'%(j%2),((.50,.26,.10),(.56,.30,.13))[j%2],.7),None,.01) for j in range(10)];w=mat('ktw',WHITE,.6);[box((-1.8+.4*i,1.3,.35),(.06,.06,.7),w,None,.01) for i in range(10)];box((0,1.3,.72),(3.8,.08,.08),w,None,.02);cyl((1.0,.9,2.),.10,4.,mat('shd2',(.50,.26,.10),.7));box((1.0,.75,2.9),(2.6,.05,1.8),mat('sail',(.93,.88,.76),.9),None,.05);cloud(4,45,13,2.6,(1,.55,.45))
def aman():
    deck();d=dad((0,0,0),pi);c=S_(((-.5,-4.2,.7),(0,0,1.2)),((0,-3.6,1.2),(0,0,1.35)),37)
    def u(k,t,T): d.r.rotation_euler=(0,0,pi*(1-ease(k*1.6-.45)));d.pose((.1,.15),(.1,.15),head=(0,0,0));d.face('neutral',0,d.idle(T));c(k,T)
    return u
def samehat():
    deck();d=dad((0,0,0));c=S_(((0,-2.8,1.7),(0,0,1.62)),((0,-2.2,1.75),(0,0,1.72)),38)
    def u(k,t,T): d.pose((.1,.15),(2.5 if k<.75 else 2.3,-.25),head=(.03,.05*sin(T*2),0));d.face('happy',0,d.idle(T));c(k,T)
    return u
def permis():
    deck();d=dad((0,0,0));c=S_(((0,-3.2,1.5),(0,0,1.45)),((0,-2.4,1.55),(0,0,1.55)),39)
    def u(k,t,T): d.pose((.1,.10),(2.45,-.45),head=(.03,.03*sin(T*2),0));say(d,'D',T,'happy');d.tear(T,ease(k*2-.8));c(k,T)
    return u
def silent():
    pier('dusk');h=captain((0,-.1,0));light((0,-2.,2.2),(0,0,1.3),30,.6,(1,.85,.65));c=S_(((0,-2.8,1.25),(0,0,1.22)),((0,-2.0,1.25),(0,0,1.27)),39)
    def u(k,t,T): h.pose((.1,.1),(.1,.1),head=(-.05,.02*sin(T*20),0));say(h,'K',T,'cry');h.tear(T,1);h.look(0,.4);c(k,T)
    return u
def prun(txt=0):
    pier('dusk');h=captain((0,0,0));bulbs(3.4,3.2);X=crowd_(((0,(-1.05,3.2,0)),(1,(1.05,3.0,0)),(5,(-1.1,4.6,0)),(2,(1.1,4.6,0))));W=[word('HUSS!',(x_,.2,z),.25,mat('hs%d'%i,(1,.80,.15),.5,emit=.9)) for i,(x_,z) in enumerate(((-.40,1.98),(.40,2.2)))] if txt else [];light((0,-2.6,1.8),(0,0,1.),30,.6,(1,.85,.65));c=S_(((.4,-4.2,1.0),(0,0,1.1)),((0,-3.5,1.1),(0,0,1.15)),37)
    def u(k,t,T):
        q=sin(T*2*pi*2.3);h.r.location.y=1.4-1.5*k;h.pose((1.3*q,.15),(-1.3*q,.15),-1.0*q,1.0*q,head=(-.05,.05*q,0),lean=(.28,.05*q,0),z=.10*abs(cos(T*2*pi*2.3)));say(h,'K',T,'cry');h.tear(T,1);cheer(X,T,'joy',.7)
        for i,o in enumerate(W): s=back((k-.02-.45*i)*7);o.scale=(max(.001,s),)*3
        c(k,T)
    return u
def justran(): return prun()
def hussrun(): return prun(1)
def hugdad():
    pier('dusk');d=dad((.26,0,0),-.5);h=captain((-.30,-.12,0),.75);f=confetti(60);c=S_(((.1,-4.0,1.3),(0,0,1.18)),((0,-3.1,1.35),(0,0,1.25)),38);D=Dust((0,0,.3),60,(.9,.4,1.6),(1,.82,.45),8)
    def u(k,t,T): x=ease(t/.35);D(T,1);f(T);h.r.location.x=-.95+.67*x;hugpair(d,h,T,x);h.face('cry' if k<.5 else 'happy',0,1,'open' if k<.4 else 'shut');h.tear(T,1);d.face('happy',0,1,'happy');d.tear(T,1);c(k,T)
    return u
def wassec():
    pier('dusk');bulbs(2.2,3.2);f=flags(2.4,2.8);d=dad((.42,.1,0),-.15);h=captain((-.40,-.1,0),.1);m=mom((-1.05,.45,0),.4);g=grandpa((1.15,.6,0),-.3);light((0,-2.,2.2),(0,0,1.3),30,.6,(1,.85,.65));c=S_(((0,-4.2,1.4),(0,0,1.25)),((0,-3.8,1.4),(0,0,1.28)),38)
    def u(k,t,T): f(T);d.pose((.45,.02),(.1,.1),head=(.06,-.05,.2));d.face('happy',0,d.idle(T));d.look(-.6,-.4);h.pose((.2,.2),(.3,.5),head=(-.03,.08,0));say(h,'K',T,'happy');[(p.pose((.9,-.2),(.9,-.2)),p.face('joy',.2)) for p in(m,g)];c(k,T)
    return u
def flat():
    p=living('dusk',ch=False,g=False);table(0,-.3,1.3,.7,.62);e=cake(None,(0,-.35,.64),1.25,.16);g=grandpa((.42,.45,0),-.1);h=captain((-.48,.35,0),.1);c=S_(((0,-3.4,2.0),(0,0,1.0)),((0,-2.8,1.9),(0,0,.98)),38)
    def u(k,t,T): g.pose((.1,.1),(2.3,.0),head=(.10,.05,0));g.face('sad' if k<.5 else 'joy',0,g.idle(T));g.look(-.5,-.8);h.pose((.1,.1),(1.,-.1),head=(.12,-.06,0));say(h,'K',T,'happy');h.look(.2,-1);c(k,T)
    return u
def best():
    p=living('dusk',ch=False,g=False);bulbs(1.6,2.75,1.8);table(0,-.45,1.7,.6,.60);[cake(None,(x,-.5,.62),.5,.4) for x in(-.55,0,.55)];d=dad((.30,.45,0));g=grandpa((1.02,.55,0),-.2);m=mom((-1.02,.45,0),.2);h=captain((-.36,.05,.0));c=S_(((0,-4.2,1.5),(0,0,1.28)),((0,-3.6,1.5),(0,0,1.28)),38)
    def u(k,t,T): [(p_.pose((.5,.1),(.5,.1),head=(0,.06*sin(T*3+i),0)),p_.face('joy',.3*bounce(T+i*.2,2.4))) for i,p_ in enumerate((d,g,m))];h.pose((.3,1.9),(.3,1.9),z=.03*bounce(T,2.4));say(h,'K',T,'joy',eyes='open');c(k,T)
    return u
