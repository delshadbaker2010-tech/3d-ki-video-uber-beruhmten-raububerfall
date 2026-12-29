"""Australia vs. New Zealand: petty siblings. Friendly generic figures; the 1981 politicians and players are not portrayed as real people, no logos."""
import sys,os,math,importlib.util
_H=os.path.dirname(os.path.abspath(__file__))
_s=importlib.util.spec_from_file_location('cdn',os.path.join(_H,'../can_den/scenes.py'));cd=importlib.util.module_from_spec(_s);_s.loader.exec_module(cd)
globals().update({k:v for k,v in vars(cd).items() if not k.startswith('__')})
AUG=lambda:mat('aug',(1,.70,.06),.4,emit=2.3);NZW=lambda:mat('nzw',(.80,.92,1),.4,emit=2.1);RDK=lambda:mat('rdk',(.85,.02,.02),.5,emit=.35);NVK=lambda:mat('nvk',(.01,.04,.14),.6)
C_['z']=(.95,.62,.03);C_['n']=(.012,.012,.016);C_['v']=(.02,.20,.07)
NAT.update(au=('zzz',0),nz=('nnn',0))
def fern(H,loc,k,rot=(0,0,0)):
    e=emp(loc,H,rot);w=mat('frn',(.93,.95,.97),.5,emit=.3);tube([(-.10*k,0,-.16*k),(0,0,0),(.06*k,0,.18*k)],.010*k,w,e)
    for i in range(6): z=-.10+.05*i;x=-.055+.028*i;L=.10-.013*i;[cap((x*k,0,z*k),((x+d*L)*k,0,(z+.045)*k),.011*k,w,e) for d in(-1,1)]
    return e
def au(loc,rz=0,mood='smirk',k=1.,gl=False,tie=False,hat_=True):
    c=nat('au',loc,rz,mood,k);H=c.head;hair0(H,mat('auh',(.55,.34,.10),.55));g=mat('agr',(.02,.20,.07),.7);tor((0,0,1.17),.14,.04,g,c.body);tor((0,0,.52),.28,.03,g,c.body).scale=(1,.84,1)
    if hat_: m=mat('slo',(.40,.23,.09),.85,noise=16);cyl((0,.02,.585),.56,.035,m,H,bev=.012);cyl((0,.02,.70),.335,.24,m,H,r2=.27,bev=.05);tor((0,.02,.62),.325,.03,mat('slb',(.10,.045,.015),.6),H)
    if tie: tie_(c)
    c.gl=shades(H,gl);return c
def nz(loc,rz=0,mood='smirk',k=1.,gl=False,tie=False):
    c=nat('nz',loc,rz,mood,k);H=c.head;h=mat('nzh',(.025,.012,.007),.45);sph((0,.055,.46),(.365,.32,.31),h,H,seg=36);[sph((-.22+.11*i,-.15,.68+.03*sin(i*.8)),(.10,.17,.085),h,H,rot=(.35,0,.25)) for i in range(5)];tor((0,.0,.56),.355,.035,JM('w',WHC),H);tor((0,0,1.17),.14,.035,JM('w',WHC),c.body);fern(c.body,(.0,-.262,.90),1.15)
    if tie: tie_(c)
    c.gl=shades(H,gl);return c
def flagz(k='au',p=None,s=1.,h=1.5):
    e=emp((0,0,0),p);e.scale=(s,)*3;cyl((0,0,h/2),.028,h,STEEL(),e);sph((0,0,h+.02),.05,G(),e,seg=12);f=emp((0,0,h-.32),e);b=mat('flb',(.01,.03,.28),.7,emit=.10);w=mat('flw',(.93,.93,.93),.7,emit=.10);r=mat('flr',(.80,.02,.03),.7,emit=.12);box((.50,0,0),(1.,.02,.56),b,f,bev=0);j=emp((.25,-.012,.14),f)
    for a in(-.51,.51): box((0,0,0),(.56,.004,.06),w,j,bev=0,rot=(0,a,0));box((0,-.003,0),(.56,.004,.022),r,j,bev=0,rot=(0,a,0))
    box((0,-.006,0),(.50,.004,.10),w,j,bev=0);box((0,-.006,0),(.10,.004,.28),w,j,bev=0);box((0,-.010,0),(.50,.004,.055),r,j,bev=0);box((0,-.010,0),(.055,.004,.28),r,j,bev=0)
    P=((.75,.19,.045),(.65,.03,.04),(.86,.06,.04),(.75,-.18,.048))
    for x,z,q in P:
        if k=='nz': star((x,-.012,z),q*1.5,w,f);star((x,-.022,z),q*1.0,r,f)
        else: star((x,-.012,z),q*1.35,w,f)
    if k=='au': star((.25,-.012,-.15),.095,w,f);star((.80,-.012,-.03),.022,w,f)
    return e,f
def pav(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('mrg',(.93,.86,.74),.8,noise=7);c=mat('crm',(.97,.96,.93),.5);cyl((0,0,.03),.62,.05,mat('plt',(.10,.30,.45),.2),e,bev=.02);lathe([(.01,.06),(.46,.06),(.52,.14),(.50,.27),(.44,.33),(.01,.33)],m,e,28);[sph((.36*cos(a),.36*sin(a),.35),(.15,.15,.09),c,e,seg=14) for a in[i*pi/4 for i in range(8)]];sph((0,0,.36),(.34,.34,.09),c,e);r=random.Random(3)
    for i in range(11): a=i*2.4;q=.09+.03*i*.75;x,y=q*cos(a),q*sin(a);(sph((x,y,.47),(.085,.085,.075),mat('stb',(.80,.02,.03),.25),e,seg=12) if i%3 else [cyl((x,y,.46),.09,.03,mat('kwf',(.32,.55,.07),.4),e,(.5,0,a)),cyl((x,y,.478),.03,.02,mat('kwc',(.85,.90,.60),.5),e,(.5,0,a))])
    return e
def horse(p=None,k=1.,bone=False):
    """toy horse facing -x; returns root and four leg pivots"""
    e=emp((0,0,0),p);e.scale=(k,)*3;Lg=[];m=mat('bne',(.92,.90,.82),.5,emit=.05) if bone else mat('hrs',(.42,.13,.035),.5);dk=mat('hrm',(.07,.02,.008),.6)
    if bone:
        cap((-.55,0,1.12),(.55,0,1.12),.045,m,e);[tor((-.36+.15*i,0,.97),.20,.022,m,e,(0,pi/2,0)) for i in range(6)];cap((-.55,0,1.12),(-.86,0,1.55),.04,m,e);[sph((-.60-.055*i,0,1.19+.075*i),.055,m,e,seg=10) for i in range(5)];sph((-1.0,0,1.60),(.24,.11,.12),m,e,rot=(0,-.4,0));[sph((-.95,d*.085,1.65),(.045,.05,.045),BLK(),e,seg=10) for d in(-1,1)];cap((.55,0,1.12),(.85,0,.75),.022,m,e);sph((.45,0,1.05),(.13,.17,.13),m,e,seg=14)
    else:
        sph((0,0,1.0),(.66,.29,.32),m,e,seg=32);sph((-.45,0,1.06),(.28,.26,.30),m,e);cap((-.52,0,1.15),(-.88,0,1.60),.17,m,e);sph((-1.02,0,1.62),(.29,.135,.15),m,e,rot=(0,-.4,0));sph((-1.22,0,1.52),(.11,.115,.10),mat('hrz',(.60,.36,.22),.6),e);[(sph((-1.02,d*.115,1.70),(.05,.04,.06),mat('eyew',(.95,.95,.95),.12),e,seg=14),sph((-1.035,d*.145,1.70),(.028,.022,.036),BLK(),e,seg=10),sph((-.86,d*.08,1.83),(.04,.03,.09),m,e,seg=10)) for d in(-1,1)];[sph((-.80+.075*i,0,1.72-.095*i),(.10,.06,.11),dk,e,seg=12) for i in range(6)];tube([(.62,0,1.12),(.86,0,1.05),(.95,0,.70)],.07,dk,e)
    for x in(-.42,.42):
        for d in(-1,1): L=emp((x,d*.15,.86),e);cap((0,0,0),(0,0,-.72),.035 if bone else .075,m,L);sph((0,0,-.78),(.09,.075,.07),dk if not bone else m,L,seg=12);Lg.append(L)
    return e,Lg
def heart_(p=None,k=1.,m=None):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=m or mat('hrt',(.80,.02,.06),.3);[sph((d*.15,0,.10),(.21,.16,.20),m,e,seg=24) for d in(-1,1)];o=lathe([(.01,-.36),(.12,-.24),(.24,-.08),(.305,.04),(.28,.12),(.01,.14)],m,e,28,sy=.5);return e
def bat(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,.38),(.20,.07,.76),mat('btw',(.80,.60,.32),.5,noise=5),e,bev=.03);cap((0,0,.76),(0,0,1.10),.035,mat('btg',(.10,.10,.12),.8),e);return e
def stumps(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;m=mat('stp',(.80,.62,.36),.5);[cap((x,0,0),(x,0,.72),.028,m,e) for x in(-.12,0,.12)];cap((-.13,0,.76),(.13,0,.76),.02,m,e);return e
def cball(r=.12): b=emp((0,0,-9));sph((0,0,0),r,mat('cbl',(.78,.03,.03),.25),b,seg=28);tor((0,0,0),r*.99,r*.09,WHT(),b);return b
def oval(crowd=60,seed=2): A=Crowd(stad(False,crowd,seed));box((0,1.8,-.035),(1.5,8,.1),mat('ptc',(.62,.50,.28),.95,noise=6),None,bev=0);[box((0,y,.018),(1.5,.04,.004),WHT(),None,bev=0) for y in(-.4,2.6)];return A
# ================================================================ HOOK: THE BALL
def a_ball():
    A=oval();stumps((0,3.2,0),1.2);a=au((0,2.4,0),0,'smirk',.92);b=cball(.20);T=big('1 BALL',(0,.6,2.85),.46,RDK(),.03);U=[sph((0,0,-9),.1,mat('dst2',(.72,.55,.36),1),None,seg=10) for _ in range(6)]
    def u(p,t): A(t,.10);k=ease(p);a.pose(la=(.4,.4),ra=(1.7*k+.1,.05),le=.2,re=.05,lean=.35-.1*k,brow=-.5,lid=.2);a.idle(1.);y=mix(1.9,-.75,k);b.location=(.10*sin(t*2),y,.20);b.rotation_euler=(-t*9,0,.4);[(setattr(o,'location',(.12*sin(i*9)+.10*sin(t*2),y+.25+.5*q,.08+.12*q)),setattr(o,'scale',(.03+.07*q,)*3)) for i,o in enumerate(U) for q in[((t*2+i/6)%1)]];grow(T,t,.35);camh(mix((.5,-2.4,.35),(.1,-2.7,.75),ease(p)),(0,.9,1.38),27,t,.010)
    return u
def a_pm():
    room((.34,.05,.03));a=au((-.48,.7,0),.15,'open',.94,tie=True);n=nz((.48,.7,0),-.15,'open',.94,tie=True);st=[sph((0,0,-9),.1,mat('smk',(.8,.8,.82),1),None,seg=12) for _ in range(12)];T=[big('2 LEADERS',(0,.35,2.96),.32,Y_(2.3),.02),big('LOST IT!!',(0,.35,2.96),.38,RG(),.03)];key3((0,.5,1.5),1.)
    def u(p,t): [(c.pose(la=(.95,.6+.1*sin(t*20+i)),ra=(.95,.6-.1*sin(t*20+i)),le=1.5,re=1.5,brow=-.8,lid=.1),c.idle(1.),setattr(c.root.location,'z',.12*abs(sin(t*11+i))),setattr(c.root.location,'x',(-.48 if i==0 else .48)+.02*sin(t*50))) for i,c in enumerate((a,n))];[(setattr(o,'location',((-.48 if i%4<2 else .48)+(-1 if i%2 else 1)*(.34+.30*k),.6,1.62+.6*k)),setattr(o,'scale',(.04+.09*k,)*3)) for i,o in enumerate(st) for k in[((t*1.6+i/12)%1)]];T[0].scale=(pops(t,.28) if t<1.35 else .001,)*3;grow(T[1],t,1.38);camh(mix((.2,-2.6,1.5),(0,-2.3,1.6),ease(p)),(0,.4,1.76),26,t,.010+.05*math.exp(-abs(t-1.4)*8))
    return u
def b_vs():
    ring_();a=au((-.54,.45,0),.4,'flat',.98);m=nz((.54,.45,0),-.4,'flat',.98);T=[big('AUSTRALIA',(-.50,.3,2.50),.185,AUG()),big('NEW ZEALAND',(.50,.3,2.50),.150,NZW())]
    def u(p,t): [(c.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.55,lid=.2,lean=-.10,look=(d*.7,0)),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.08);grow(T[1],t,.85);camh(mix((-.5,-1.8,1.1),(0,-2.55,1.6),ease(t/1.2)),(0,.4,1.66),26,t,.012)
    return u
def b_sib():
    room((.06,.24,.30));a=au((-.44,.7,0),.5,'grin',1.0);n=nz((.46,.7,0),-.2,'flat',.90);T=big('PETTIEST SIBLINGS',(0,.35,2.90),.215,Y_(2.3));ln=box((0,.4,.01),(.06,2.2,.01),mat('tpe',(1,.75,.02),.5,emit=.5),None,bev=0);key3((0,.5,1.5),1.05)
    def u(p,t): k=max(0,sin(t*11));a.pose(la=(.4,.1),ra=(1.55,-.35),le=.4,re=.5-.45*k,brow=.1,lid=.2);a.idle(1.);n.root.rotation_euler=(0,.06*k,-.2);n.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.7,lid=.35+.1*k,look=(-.8,0));n.idle(1.);grow(T,t,.10);camh(mix((-.3,-2.2,1.4),(0,-2.45,1.55),ease(p)),(0,.5,1.68),26,t,.008)
    return u
# ================================================================ 1981
def c_final():
    A=oval(75,3);a=au((-.62,.8,0),.5,'smirk',.92);n=nz((.60,.9,0),-.5,'flat',.92);bt=bat(None,.9);stumps((.95,1.7,0),1.);T=[big('1981',(0,.6,2.85),.48,RDK(),.03),big('LAST BALL!',(0,.6,2.85),.34,RDK(),.03)];b=cball(.10)
    def u(p,t): A(t,.20);a.pose(la=(.4,.1),ra=(1.5,-.1),le=.4,re=1.0,brow=-.5,lid=.25,look=(.7,0));a.idle(1.);b.location=(-.12,.40,1.30+.45*abs(sin(t*5)));b.rotation_euler=(t*8,0,0);n.pose(la=(1.0,-.25),ra=(1.0,-.25),le=.6,re=.6,brow=-.4,look=(-.7,0));n.idle(1.);bt.location=(.42,.45,.62);bt.rotation_euler=(.1,.35+.08*sin(t*9),0);T[0].scale=(pops(t,.10) if t<1.4 else .001,)*3;grow(T[1],t,1.43);camh(mix((-.8,-2.4,.7),(0,-2.7,1.5),ease(p)),(0,.8,1.48),26,t,.010)
    return u
def c_needs():
    A=oval(60,3);n=nz((0,.8,0),0,'open',1.05);bt=bat(None,1.05);T=big('1 GIANT HIT',(0,.5,2.92),.31,RDK(),.03);D=sweat(n)
    def u(p,t): A(t,.14);k=ease((t-.65)/.22);s=mix(-1.1,1.4,k);n.root.rotation_euler=(0,0,.35*(k-.5));n.pose(la=(2.7,-.2),ra=(2.8,-.1),le=.2,re=.2,brow=-.2,lean=-.1);n.idle(1.);bt.location=(.20*cos(s*.8),.32,2.05);bt.rotation_euler=(0,pi+s,0);drip(D,t);grow(T,t,.66);camh(mix((.4,-2.2,1.1),(0,-2.65,1.5),ease(p)),(0,.6,1.66),26,t,.008+.04*math.exp(-abs(t-.8)*8))
    return u
def c_roll():
    A=oval(60,3);a=au((-.35,1.9,0),.1,'smirk',.95);n=nz((.70,.35,0),2.4,'open',.72);b=cball(.17);T=[big('AND AUSTRALIA?',(0,.6,2.82),.25,RDK(),.02),big('ROLLS IT!!',(0,.6,2.82),.36,RDK(),.03)]
    def u(p,t): A(t,.10);k=ease((t-.95)/1.6);w=ease((t-.75)/.35);a.pose(la=(.4,.4),ra=(mix(-.7,1.5,w),.05),le=.2,re=.05,lean=mix(.05,.45,w),brow=-.5,lid=.25);a.idle(1.);b.location=(mix(-.15,.05,k),mix(1.55,-.95,k),.17) if t>.95 else (-.12,1.75,.42);b.rotation_euler=(-k*14,0,.3);n.pose(la=(2.4,.3),ra=(2.4,.3),le=.4,re=.4,brow=.6);n.idle(1.);T[0].scale=(pops(t,.12) if t<1.15 else .001,)*3;grow(T[1],t,1.20);camh(mix((-.9,-2.5,.45),(0,-2.75,1.0),ease(p)),(0,.9,1.42),27,t,.010)
    return u
def c_bowl():
    W_((.03,.02,.07),.6);box((0,3,-.05),(2.6,14,.1),mat('aly',(.52,.28,.10),.12,noise=4),None,bev=0);[box((d*1.45,3,-.02),(.3,14,.1),BLK(),None,bev=0) for d in(-1,1)];b=cball(.27);P=[]
    for i,(x,y) in enumerate(((0,1.2),(-.28,1.6),(.28,1.6),(-.56,2.0),(0,2.0),(.56,2.0))): e=emp((x,y,0));lathe([(.01,0),(.09,0),(.14,.22),(.10,.42),(.055,.55),(.075,.66),(.05,.74),(.01,.76)],WHT(),e,20);tor((0,0,.53),.062,.018,RED(),e);P.append((e,x,y,i))
    n=nz((0,2.9,0),0,'open',1.0);T=[big('LIKE BOWLING',(0,.6,2.86),.28,Y_(2.3),.02),big("CAN'T HIT THAT",(0,.6,2.86),.25,RG(),.02)];light((-2,-2,3.4),(0,1.5,.8),380,.5,(1,.85,.65));light((2,0,3),(0,2,1),260,.5,(.4,.6,1));light((0,5,3),(0,3,1),260,.6,(1,.3,.6))
    def u(p,t):
        k=min(1,t/.62);b.location=(.05,mix(-1.6,1.0,k)+max(0,t-.62)*2.6,.27);b.rotation_euler=(-t*12,0,.4);h=max(0,t-.62)
        for e,x,y,i in P: g=max(0,h-.05*(i>0)-.04*(i>2));e.location=(x+(x+.10*(-1)**i)*2.2*g,y+1.2*g,max(0,2.6*g-4.5*g*g));e.rotation_euler=(-min(1.5,5*g) ,min(1.5,4*g)*(-1)**i,0)
        n.pose(la=(2.6,.4+.2*sin(t*18)),ra=(2.6,.4-.2*sin(t*18)),le=.2,re=.2,brow=.6);n.idle(1.);n.root.location.z=.18*abs(sin(t*8))*(h>0);T[0].scale=(pops(t,.12) if t<.95 else .001,)*3;grow(T[1],t,1.);camh(mix((.4,-2.8,.8),(0,-2.7,1.35),ease(p)),(0,1.4,1.48),27,t,.010+.05*math.exp(-abs(t-.66)*8))
    return u
def c_legal():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);a=au((0,.75,0),0,'smirk',1.06,True);b=cball(.13);light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=[big('100% LEGAL',(0,.4,2.98),.31,GG(),.02),big('DIABOLICAL',(0,.4,2.98),.31,RG(),.03)]
    def u(p,t): a.pose(la=(.95,-.55),ra=(1.4,.1),le=1.7,re=1.1,brow=-.5,head=(-.06,0,.08*sin(t*3)));a.idle(1.);b.location=(.66,.35,1.42+.25*abs(sin(t*6)));b.rotation_euler=(t*5,t,0);T[0].scale=(pops(t,.12) if t<1.48 else .001,)*3;grow(T[1],t,1.52);camh(mix((.6,-1.9,.6),(0,-2.25,1.2),ease(p)),(0,.7,1.74),26,t,.010)
    return u
def c_cow():
    room((.05,.09,.22));n=nz((0,.85,0),0,'open',1.05,tie=True);box((0,.20,.42),(1.7,.6,.84),OAK(),None,bev=.03);M=[]
    for x in(-.35,.35): cap((x,.0,.84),(x*.7,.05,1.12),.02,BLK());M.append(sph((x*.7,.05,1.15),(.05,.05,.07),mat('mc0',(.05,.05,.06),.8),None,seg=12))
    T=big('ACT OF COWARDICE!',(0,.35,2.92),.215,RG(),.03);fl=light((-1,-2.4,2.4),(0,.7,1.4),0,.2);key3((0,.6,1.5),1.)
    def u(p,t): k=abs(sin(t*7));n.pose(la=(.8,.1),ra=(1.1+1.3*k,-.1),le=.8,re=.3,brow=-.8,lid=.1,lean=-.08,head=(.06*k,0,0));n.idle(1.);n.mouth('open' if sin(t*17)>-.3 else 'flat');fl.data.energy=1100 if (t*2.6)%1<.10 else 0;grow(T,t,1.35);camh(mix((-.4,-2.2,1.4),(0,-2.2,1.58),ease(p)),(0,.5,1.70),26,t,.008+.05*math.exp(-abs(t-1.88)*8))
    return u
def book(p=None,k=1.,col=(.10,.03,.02),t1='RULES'):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bk%d'%int(col[2]*99+col[0]*999),col,.6);box((0,.08,0),(1.25,.20,1.60),PAP(),e,bev=.01);[box((0,y,0),(1.32,.04,1.68),m,e,bev=.02) for y in(-.04,.20)];box((-.66,.08,0),(.05,.27,1.68),m,e,bev=.02);text(t1,(0,-.07,.38),.22,GOLD(),e,ext=.005);[box((0,-.063,z),(1.05,.008,.02),GOLD(),e,bev=0) for z in(.66,.12,-.70)];return e
def c_rule():
    room((.24,.10,.03));B=book(None,1.,(.02,.10,.05),'RULES');B.location=(0,.8,1.35);st=emp((0,.4,1.15));box((0,0,0),(1.18,.03,.36),mat('stmp',(.85,.02,.02),.5,emit=.5),st,bev=.03);text('BANNED',(0,-.02,0),.235,WHT(),st,ext=.004);T=big('NEW RULE, BRO',(0,.4,2.72),.215,Y_(2.3));key3((0,.6,1.4),1.15)
    def u(p,t): B.rotation_euler=(0,0,.12*sin(t*2));k=ease((t-.45)/.13);st.scale=(mix(4,1,k) if t>.42 else .001,)*3;st.rotation_euler=(0,-.22,0);grow(T,t,.15);camh(mix((.3,-2.0,1.3),(0,-2.2,1.45),ease(p)),(0,.6,1.60),26,t,.008+.07*math.exp(-abs(t-.58)*10))
    return u
# ================================================================ DESSERT WAR
def d_war():
    room((.32,.06,.16));P=pav(None,1.05);cyl((0,.6,.38),.40,.76,WHT(),None,bev=.03);T=big('DESSERT WAR',(0,.4,2.42),.235,Y_(2.3),.02);key3((0,.6,1.1),1.25);S_=[(star((0,0,-9),.06,Y_(2.6)),i*1.05) for i in range(6)]
    def u(p,t): P.location=(0,.6,.76+max(0,1.6*(1-t*4)));P.rotation_euler=(0,0,t*1.2);[(setattr(o,'location',(.85*cos(a+t),.6+.3*sin(a+t),1.3+.35*sin(a*2+t*2))),setattr(o,'scale',(.6+.4*sin(t*8+a),)*3)) for o,a in S_];grow(T,t,.45);camh(mix((-.4,-1.5,1.9),(0,-1.9,1.75),ease(p)),(0,.6,1.35),26,t,.008)
    return u
def d_me():
    room((.32,.06,.16));P=pav(None,.72);a=au((-.62,.85,0),.35,'open',.96);n=nz((.62,.85,0),-.35,'open',.96);cyl((0,.35,.44),.34,.88,WHT(),None,bev=.03);T=[big('WHO MADE IT?',(0,.35,2.90),.28,Y_(2.3),.02),big('ME!',(-.55,.35,2.62),.44,AUG(),.03),big('ME!',(.55,.35,2.62),.44,NZW(),.03)];key3((0,.6,1.4),1.05)
    def u(p,t): q=t>2.18;s=.10*sin(t*12)*(t>1.4);P.location=(s,.35,.88);[(c.pose(la=(1.1,-.25) if not q else (2.8,.1),ra=(1.1,-.25) if not q else (2.8,.1),le=.3 if not q else .1,re=.3 if not q else .1,brow=-.7,lean=-.12,look=(d*.7,-.3 if not q else 0)),c.idle(1.),c.mouth('open' if t>1.4 and sin(t*18+d)>-.4 else 'flat'),setattr(c.root.location,'z',.10*abs(sin(t*12+d))*q)) for c,d in((a,1),(n,-1))];T[0].scale=(pops(t,.10) if t<2.1 else .001,)*3;grow(T[1],t,2.18);grow(T[2],t,2.26);camh(mix((.3,-2.2,1.4),(0,-2.55,1.58),ease(p)),(0,.6,1.66),26,t,.010+.05*math.exp(-abs(t-2.25)*7))
    return u
def d_dict():
    room((.08,.06,.20));e=emp((0,.7,1.35));e.rotation_euler=(.12,0,0);[box((d*.56,.03,0),(1.10,.06,1.45),PAP(),e,bev=.01,rot=(0,0,-d*.10)) for d in(-1,1)];box((0,.09,0),(2.36,.05,1.56),mat('dcv',(.03,.05,.25),.6),e,bev=.02);text('PAVLOVA',(-.56,-.08,.46),.17,BLK(),e,(pi/2,0,.10),.004);[box((-.56,-.075,.24-.13*i),(.80-.16*(i%2),.01,.03),mat('lin',(.25,.24,.22),.9),e,bev=0,rot=(0,0,.10)) for i in range(6)];Q=[text('NEW',(.56,-.08,.30),.25,REDM(),e,(pi/2,0,-.10),.005),text('ZEALAND',(.56,-.08,.02),.20,REDM(),e,(pi/2,0,-.10),.005),text('1927',(.56,-.08,-.34),.26,BLK(),e,(pi/2,0,-.10),.005)];T=big('THE DICTIONARY:',(0,.4,2.62),.18,Y_(2.3));key3((0,.6,1.4),1.1)
    def u(p,t): [setattr(o,'scale',(pops(t,d),)*3) for o,d in zip(Q,(1.02,1.18,1.42))];grow(T,t,.10);camh(mix(mix((-.45,-1.9,1.5),(-.2,-2.2,1.5),ease(p)),(.10,-2.45,1.5),ease((t-.9)/.4)),(0,.6,1.55),26,t,.005)
    return u
def d_dmg():
    room((.36,.03,.03));a=au((0,.6,0),0,'open',1.08);D=sweat(a);T=big('EMOTIONAL',(0,.35,3.06),.30,RG(),.03);Q=big('DAMAGE!',(0,.35,2.70),.38,RG(),.03);hb=emp((0,.3,2.42));box((0,.02,0),(1.1,.04,.12),BLK(),hb,bev=.02);h=box((-.0,-.01,0),(1.04,.04,.08),GG(),hb,bev=.01);key3((0,.5,1.5),1.)
    def u(p,t): k=math.exp(-max(0,t-.08)*3);a.root.rotation_euler=(0,.25*k*sin(t*25),0);a.pose(la=(1.55,-.95),ra=(1.55,-.95),le=1.1,re=1.1,brow=.7,head=(-.15,0,.1*sin(t*20)));a.idle(1.);drip(D,t);j=mix(1,.12,ease((t-.4)/.5));h.scale=(j,1,1);h.location.x=-.52*(1-j);grow(T,t,.03);grow(Q,t,.48);camh(mix((.1,-1.7,1.6),(0,-2.2,1.6),ease(t/.4)),(0,.4,1.80),26,t,.008+.08*math.exp(-t*6))
    return u
def d_ger():
    room((.05,.20,.10));g=ger((0,.7,0),0,'smirk',1.02);P=pav(None,.50);T=[big('ACTUALLY...',(0,.35,3.02),.30,WE(1.9)),big('GERMAN?!',(0,.35,3.02),.38,DEY(),.03),big('BRUH.',(0,.35,3.02),.42,RG(),.03)];key3((0,.5,1.5),1.05);C=Conf(30,3,.8)
    def u(p,t): g.pose(la=(1.5,-.1),ra=(2.2,.25) if t<1.7 else (1.0,.8),le=.5,re=.3 if t<1.7 else 1.2,brow=-.2,lid=.3,head=(-.04,0,.12*sin(t*3)));g.idle(1.);g.mouth('smirk' if t<1.7 else 'grin');P.location=(-.18,.14,1.18+.02*sin(t*6));C(max(0,t-1.7));T[0].scale=(pops(t,.12) if t<1.72 else .001,)*3;T[1].scale=(pops(t,1.78) if 1.72<t<2.32 else .001,)*3;grow(T[2],t,2.36);camh(mix((.4,-2.1,1.5),(0,-2.35,1.6),ease(p)),(0,.5,1.80),26,t,.007)
    return u
# ================================================================ PHAR LAP
def e_horse():
    daysky();lawn((.16,.42,.10));h,L=horse(None,1.0);[(cap((-6+1.1*i,3.2,0),(-6+1.1*i,3.2,.8),.045,WHT()),) for i in range(12)];cap((-7,3.2,.8),(7,3.2,.8),.05,WHT());r=random.Random(2);A=Crowd([(pawn(r.choice('rwgkybs'),(-4+.55*i,5+r.random(),.1),1.7),r.random()*6) for i in range(15)]);PO=[(emp(),i) for i in range(5)];[(cyl((0,0,.7),.05,1.4,RED(),e),sph((0,0,1.45),.10,WHT(),e)) for e,_ in PO];T=[big('PHAR LAP',(0,.2,2.95),.36,RDK(),.03),big('LEGEND',(0,.2,2.95),.42,RDK(),.03)]
    def u(p,t): A(t,.26);b=.12*abs(sin(t*9));h.location=(.10+.15*sin(t*2),1.2,b);h.rotation_euler=(0,.07*sin(t*18),.35);[setattr(o,'rotation_euler',(0,.8*sin(t*18+(0 if i<2 else 2.2)+.5*(i%2)),0)) for i,o in enumerate(L)];[setattr(e,'location',(-4+((i*2+t*9)%10),2.7,0)) for e,i in PO];T[0].scale=(pops(t,1.0) if t<1.62 else .001,)*3;grow(T[1],t,1.72);camh(mix((-1.0,-2.6,.7),(0,-3.3,1.3),ease(p)),(-.1,1.0,1.48),27,t,.016)
    return u
def e_split():
    daysky();lawn((.16,.42,.10));h,L=horse(None,.78);a=au((-.98,.55,0),.7,'open',.80);n=nz((.98,.55,0),-.7,'open',.80);T=[big('MINE!',(-.55,.3,2.66),.29,mat('augd',(.75,.36,.0),.5,emit=.3),.02),big('MINE!',(.55,.3,2.66),.29,BLK(),.02)]
    def u(p,t): s=.12*sin(t*12);h.location=(.08+s,1.1,0);h.rotation_euler=(0,.05*sin(t*12),0);[(c.pose(la=(1.5,-.05),ra=(1.5,-.05),le=.15,re=.15,brow=-.6,lean=.14),c.idle(1.),setattr(c.root.location,'x',d*-.98+s*.6)) for c,d in((a,1),(n,-1))];grow(T[0],t,.08);grow(T[1],t,.25);camh(mix((.3,-2.6,1.1),(0,-3.1,1.4),ease(p)),(0,.9,1.42),27,t,.012)
    return u
def e_three():
    W_((.02,.03,.06),.6);floor((.14,.12,.12),.3);box((0,3.6,4),(16,.1,14),mat('msw2',(.05,.12,.20),.8),None,bev=0);X=(-2.2,0,2.2);[cyl((x,1.4,.25),.80,.5,WHT(),None,bev=.04) for x in X];h,_=horse(None,.78);h.location=(X[0]+.10,1.4,.50);h.rotation_euler=(0,0,.35);H=heart_(None,1.35);H.location=(X[1],1.4,1.35);s,_2=horse(None,.78,True);s.location=(X[2]+.10,1.4,.50);s.rotation_euler=(0,0,.35);g=mat('gls_',(.85,.95,1),.02,trans=1,alpha=.16);T=[big(a,(x,.8,z),q,m,.02) for x,a,z,q,m in((X[0],'SKIN',2.95,.34,Y_(2.3)),(X[1],'HEART',2.95,.34,RG()),(X[2],'SKELETON',2.95,.29,WE(1.9)))];Q=[big(a,(x,.8,2.60),q,NZW()) for x,a,q in((X[0],'MELBOURNE',.20),(X[1],'CANBERRA',.20),(X[2],'NEW ZEALAND',.19))]
    for x in X: light((x,-.4,4.6),(x,1.4,1.2),620,.2,(1,.94,.82),'SPOT',.5);light((x-1.,-1.8,2.),(x,1.2,1.2),110,.5,(.6,.8,1))
    def u(p,t): k=ease((t-.92)/.28)+ease((t-1.92)/.28);x=mix(X[0],X[2],k/2);H.scale=(1.35*(1+.10*max(0,sin(t*11))),)*3;[setattr(o,'scale',(pops(t,d),)*3) for o,d in zip(T,(.02,1.0,1.98))];[setattr(o,'scale',(pops(t,d),)*3) for o,d in zip(Q,(.35,1.3,2.55))];s.rotation_euler=(0,0,.35+.08*sin(t*8));camh((x,-2.75,1.45),(x,1.0,1.70),26,t,.008)
    return u
def e_who():
    room((.28,.05,.04));a=au((-.42,.6,0),.35,'flat',.98);n=nz((.44,.6,0),-.35,'flat',.98);T=big('WHO DOES THAT?!',(0,.3,2.88),.215,WE(1.9));key3((0,.5,1.5),1.)
    def u(p,t): [(c.pose(la=(1.25,.95),ra=(1.25,.95),le=.9,re=.9,brow=.5,look=(d*.9,0),head=(0,0,-d*.15)),c.idle(1.)) for c,d in((a,1),(n,-1))];grow(T,t,.05);camh(mix((0,-2.5,1.5),(0,-2.05,1.6),ease(p)),(0,.4,1.74),26,t,.006)
    return u
# ================================================================ FLAGS + CONSTITUTION
def f_flags():
    daysky();lawn((.14,.38,.09));F=[flagz('au',None,1.0,2.45),flagz('nz',None,1.0,2.45)];F[0][0].location=(-1.02,.9,0);F[1][0].location=(.06,.9,0);a=au((-.62,.55,0),.2,'smirk',.66);n=nz((.52,.55,0),-.2,'smirk',.66);T=[big('THE FLAGS...',(0,.5,3.02),.27,RDK(),.02),big('SAME PICTURE?',(0,.5,3.02),.255,RDK(),.02)]
    def u(p,t): [setattr(q,'rotation_euler',(0,0,.16*sin(t*6+i))) for i,(_,q) in enumerate(F)];[(c.pose(la=(.4,.1),ra=(1.9,-.42),le=.3,re=1.7,brow=-.2,lid=.2,look=(d*.6,.8),head=(-.1,0,.15*sin(t*3))),c.idle(1.)) for c,d in((a,1),(n,-1))];T[0].scale=(pops(t,.12) if t<.98 else .001,)*3;grow(T[1],t,1.03);camh(mix((-.3,-2.2,1.7),(0,-2.75,1.7),ease(p)),(0,.7,1.76),26,t,.006)
    return u
def f_change():
    room((.05,.10,.30));n=nz((.42,.75,0),-.55,'open',1.0);a=au((-.52,.75,0),.55,'flat',.96);f,q=flagz('au',None,.62,2.0);T=[big('CHANGE',(0,.35,3.06),.36,NZW(),.03),big('YOURS!',(0,.35,2.70),.36,RG(),.03)];key3((0,.5,1.4),1.05)
    def u(p,t): n.pose(la=(1.6,-.15),ra=(.8,.4),le=.05,re=1.6,brow=-.6,lean=-.10);n.idle(1.);n.mouth('open' if sin(t*16)>-.3 else 'flat');a.pose(la=(1.4,.05),ra=(1.4,.35),le=.9,re=.9,brow=.5,head=(0,0,.10*sin(t*20)),look=(.8,0));a.idle(1.);f.location=(-1.02,.75,1.22);q.rotation_euler=(0,0,.2*sin(t*8));grow(T[0],t,1.52);grow(T[1],t,1.92);camh(mix((-.4,-2.2,1.4),(0,-2.55,1.6),ease(p)),(0,.5,1.72),26,t,.008+.05*math.exp(-abs(t-1.98)*8))
    return u
def g_const():
    room((.14,.09,.04));B=book(None,.95,(.03,.06,.22),'');B.location=(0,.8,1.42);[text(s,(0,.8-.075,z),q,Y_(1.6),None,ext=.005) for s,z,q in(('AUSTRALIA',2.0,.165),('CONSTITUTION',1.82,.125))];pg=emp((0,.42,1.32));box((0,.02,0),(1.42,.03,1.5),PAP(),pg,bev=.01);R=[]
    for i,(s,m) in enumerate((('STATES',BLK()),('VICTORIA',BLK()),('QUEENSLAND',BLK()),('TASMANIA',BLK()),('NEW ZEALAND?!',REDM()))): R.append(text(s,(0,-.02,.52-.25*i),.17 if i==0 else (.12 if i<4 else .152),m,pg,ext=.004))
    T=[big('PLOT TWIST',(0,.4,2.78),.33,Y_(2.3),.02),big('STILL IN THERE',(0,.4,2.78),.27,RG(),.02)];key3((0,.6,1.4),1.1);ar=box((0,.413,.84),(1.30,.006,.25),mat('hlg',(1,.85,.05),.6,emit=.5,alpha=1),None,bev=0)
    def u(p,t): k=ease((t-1.75)/.4);B.location=(0,.8,1.42);pg.location=(0,.42,mix(-1.2,1.32,k));[setattr(o,'scale',(pops(t,2.05+.22*i if i<4 else 3.12),)*3) for i,o in enumerate(R)];ar.scale=(1,1,1) if t>3.12 else (.001,)*3;T[0].scale=(pops(t,.22) if t<2.4 else .001,)*3;grow(T[1],t,2.45);z=ease((t-3.0)/.5);camh(mix(mix((-.4,-2.2,1.5),(0,-2.4,1.55),ease(p)),(0,-1.9,1.40),z),mix((0,.6,1.68),(0,.5,1.62),z),26,t,.006+.03*math.exp(-abs(t-3.2)*8))
    return u
def g_go():
    room((.30,.06,.05));n=nz((.42,.75,0),.0,'flat',1.0);a=au((-.38,.75,0),.9,'open',.96);T=big('LET IT GO!',(0,.35,2.92),.36,RG(),.03);key3((0,.5,1.4),1.05);TE=[sph((0,0,-9),(.035,.03,.05),mat('swt',(.55,.78,1),.05,emit=.2),None,seg=10) for _ in range(6)]
    def u(p,t): s=.07*sin(t*10);n.root.location.x=.42+s;n.pose(la=(.95,-.4),ra=(.95,-.4),le=1.6,re=1.6,brow=-.4,lid=.45,look=(-.7,0));n.idle(1.);a.root.location=(-.30+s,.62,-.18);a.pose(la=(1.5,-.35),ra=(1.5,-.35),le=.35,re=.35,brow=.7,lean=-.22,look=(.5,.6));a.idle(1.);[(setattr(o,'location',(-.30+(.35 if i%2 else -.35)*(1+k),.35,1.45+.35*k-.9*k*k))) for i,o in enumerate(TE) for k in[((t*1.6+i/6)%1)]];grow(T,t,.40);camh(mix((-.3,-2.2,1.4),(0,-2.4,1.55),ease(p)),(0,.5,1.68),26,t,.008+.04*math.exp(-abs(t-.95)*8))
    return u
# ================================================================ RUGBY + TRUTH
def h_rugby():
    A=Crowd(stad(True,75,9));n=nz((.30,.7,0),-.05,'grin',1.02);a=au((-.72,1.1,0),.35,'sad',.86);c=cup(None,.92);C=Conf(60,3,.8);bl=sph((0,0,0),(.24,.15,.15),mat('rgb_',(.90,.88,.80),.5),None,seg=24);N=[big('%d'%y,(0,.4,3.02),.42,Y_(2.3),.03) for y in(2002,2006,2010,2014,2018,2022,2026)];w=big('0 CUPS SINCE',(0,.4,3.42),.0001)
    def u(p,t): A(t,.24);C(t);h=.14*abs(sin(t*9));n.root.location.z=h;n.pose(la=(2.85,-.12),ra=(2.85,-.12),le=.1,re=.1,brow=.2,look=(0,.3));n.idle(1.);c.location=(.30,.56,1.94+h);a.pose(la=(.4,.1),ra=(2.0,-.42),le=.3,re=1.9,brow=.6,lid=.3,look=(.7,.3));a.idle(1.);bl.location=(-.62,.35,.16);bl.rotation_euler=(0,.4,t);k=min(6,int(max(0,t-.70)/.21));[setattr(o,'scale',((1+.15*math.exp(-((t-.7)%.21)*14)*(k<6) if (i==k and t>.35) else .001),)*3) for i,o in enumerate(N)];camh(mix((.5,-2.2,1.2),(0,-2.75,1.65),ease(p)),(0,.7,1.76),26,t,.010)
    return u
def h_cook():
    room((.34,.10,.03));P=emp((0,.7,.62));lathe([(.02,0),(.62,0),(.72,.10),(.74,.62),(.80,.66),(.70,.66),(.66,.12),(.02,.08)],mat('pot',(.10,.11,.13),.3,.6),P,44);cyl((0,0,.52),.68,.03,mat('sup',(.85,.30,.05),.25),P);e=au((0,.7,.42),0,'open',.92);D=sweat(e);F=[sph((0,0,0),(.09,.09,.16),mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10) for _ in range(9)];T=big('COOKED.',(0,.4,2.96),.38,RG(),.03);box((0,.7,.22),(1.5,1.1,.44),DST(),None,bev=.03);key3((0,.5,1.4),1.05)
    def u(p,t): e.pose(la=(2.6,.35+.2*sin(t*15)),ra=(2.6,.35-.2*sin(t*15)),le=.3,re=.3,brow=.6);e.idle(1.);e.root.location.z=.42+.05*sin(t*11);drip(D,t);[(setattr(o,'location',(-.60+.15*i,.12,.50+.02*sin(t*20+i))),setattr(o,'scale',(.08,.08,.13+.05*sin(t*23+i*2)))) for i,o in enumerate(F)];grow(T,t,.05);camh(mix((.3,-2.1,1.6),(0,-2.3,1.55),ease(p)),(0,.5,1.70),26,t,.010)
    return u
def i_back():
    W_((.90,.42,.20),.9,(.30,.22,.50));s=Sea(cy=16,w=60,d=40,amp=.05,col=(.03,.07,.14));sph((0,24,1.6),(2.2,.2,2.2),mat('sun',(1,.55,.15),.5,emit=4),None);box((0,-2.6,-.02),(24,9.4,.24),mat('snd',(.70,.50,.28),.95,noise=8),None,bev=0);a=au((-.32,.75,.03),.10,'smirk',.96);n=nz((.36,.75,.03),-.10,'smirk',.96);light((-2.4,-2.6,2.8),(0,.7,1.2),260,.7,(1,.78,.55));light((2.4,-2,2.),(0,.7,1.2),130,.6,(.7,.6,1));light((0,4,2.4),(0,.7,1.4),420,.6,(1,.5,.2));H=heart_(None,.42,mat('hrt2',(1,.08,.14),.35,emit=.8));T=big('SIBLINGS. NO CAP.',(0,.35,2.98),.215,WE(1.9))
    def u(p,t): s.set(t);[(c.pose(la=(.4,.1) if d>0 else (1.35,-1.0),ra=(1.35,-1.0) if d>0 else (.4,.1),le=.3,re=.3,brow=.15,lid=.2,head=(0,.06*sin(t*3),d*.10)),c.idle(1.),c.mouth('grin' if t>2.4 else 'smirk')) for c,d in((a,1),(n,-1))];H.location=(0,.5,2.42+.04*sin(t*4));H.scale=(.42*pops(t,1.55)*(1+.08*sin(t*9)),)*3;grow(T,t,2.60);camh(mix((-.3,-3.0,1.3),(0,-2.45,1.55),ease(p)),(0,.6,1.70),26,t,.004)
    return u
def m_end():
    ring_();a=au((-.54,.7,0),.35,'smirk',.98);n=nz((.54,.7,0),-.35,'smirk',.98);P=pav(None,.46);T=big('COOLER SIBLING?',(0,.3,3.02),.245,Y_(2.3),.02);N=[big('AUSTRALIA?',(-.52,.3,2.60),.165,AUG()),big('NEW ZEALAND?',(.52,.3,2.60),.140,NZW())];M=big('MHM...',(0,.3,2.28),.0001)
    def u(p,t): g=t>3.9;[(c.pose(la=(.95,-.55) if (t>2.75 and i==0 and t<3.45) or (i==1 and t>3.6) else (1.2,-.15),ra=(.95,-.55) if (t>2.75 and i==0 and t<3.45) or (i==1 and t>3.6) else (1.2,-.15),le=1.6,re=1.6,brow=-.4,lid=.2,look=(d*.8,0) if t<4.3 else (0,0),head=(-.04+.12*max(0,sin((t-4.4)*9))*(t>4.4),0,.05*sin(t*4+i))),c.idle(1.),setattr(c.root.location,'z',.14*abs(sin(t*9))*((2.80<t<3.45) if i==0 else (3.6<t<4.3)))) for i,(c,d) in enumerate(((a,1),(n,-1)))];P.location=(0,.25,.95+.04*sin(t*5));P.rotation_euler=(.25,0,t);grow(T,t,1.25);grow(N[0],t,2.82);grow(N[1],t,3.62);camh(mix((-.3,-2.3,1.3),(0,-2.7,1.6),ease(p*1.4)),(0,.5,1.70),26,t,.009)
    return u
CUTS=[(0,a_ball,'cut'),(1.66,a_pm,'cut'),(3.92,b_vs,'whip'),(5.34,b_sib,'cut'),(7.46,c_final,'whip'),(9.60,c_needs,'cut'),(11.38,c_roll,'cut'),(14.32,c_bowl,'cut'),(16.42,c_legal,'cut'),(18.58,c_cow,'cut'),(21.18,c_rule,'cut'),(22.72,d_war,'whip'),(24.10,d_me,'cut'),(27.00,d_dict,'cut'),(28.78,d_dmg,'cut'),(30.10,d_ger,'cut'),(33.04,e_horse,'whip'),(35.68,e_split,'cut'),(37.62,e_three,'cut'),(41.18,e_who,'cut'),(42.56,f_flags,'whip'),(44.48,f_change,'cut'),(47.16,g_const,'whip'),(52.22,g_go,'cut'),(53.88,h_rugby,'whip'),(56.70,h_cook,'cut'),(57.42,i_back,'whip'),(61.04,m_end,'whip')]
END=66.3
