"""Argentina vs. England, football only (no politics, no war). The 1986 player is a plain cartoon with curls and the number 10; no logos, no federation crests."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('gf',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ger_fra/scenes.py'));gf=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(gf)
globals().update({k:v for k,v in vars(gf).items() if not k.startswith('__')})
SK=lambda:mat('sky_',(.30,.72,1),.4,emit=2.);ENG=lambda:mat('enr',(1,.16,.14),.4,emit=2.4)
NAT.update(ag=('sws',0),en=('wwb',0))
def curls(H):
    m=mat('crl_',(.018,.012,.010),.6);r=random.Random(3)
    for i in range(46):
        a=r.uniform(0,6.28);e=r.uniform(.05,1.45);x,y,z=.36*cos(a)*cos(e),.05+.34*sin(a)*cos(e),.50+.27*sin(e)
        if y<-.12 and z<.60: continue
        sph((x,y,z),r.uniform(.085,.12),m,H,seg=12)
def arg(loc,rz=0,mood='smirk',k=1.,gl=False,mask=False):
    c=nat('ag',loc,rz,mood,k);curls(c.head);text('10',(0,.262,.90),.24,BLK(),c.body,(pi/2,0,pi),.004)
    if mask: [tor((d*.15,-.30,.40 if 0 else .33),.135,.030,BLK(),c.head,(pi/2,0,0)) for d in(-1,1)];tor((0,.02,.33),.345,.045,BLK(),c.head)
    c.gl=shades(c.head,gl);return c
def eng(loc,rz=0,mood='smirk',k=1.,gl=False,hat_=False):
    c=nat('en',loc,rz,mood,k);tor((0,0,1.17),.14,.04,JM('r',REDC),c.body);H=c.head
    if hat_: people.hat(H,mat('bwl',(.02,.02,.025),.6),kind='bowler')
    c.gl=shades(H,gl);return c
def refr(loc,rz=0,mood='flat',k=1.):
    NAT['rf']=('kkk',0);c=nat('rf',loc,rz,mood,k);box((-.10,-.235,.98),(.12,.03,.13),WHT(),c.body);cyl((.05,-.27,1.08),.035,.05,STEEL(),c.body,(pi/2,0,0));return c
def ball_(r=.15):
    b=emp((0,0,-9));sph((0,0,0),r,WHT(),b,seg=28);[sph((r*.90*cos(a)*cos(e),r*.90*sin(a)*cos(e),r*.90*sin(e)),r*.24,BLK(),b,seg=10) for a,e in((0,0),(1.26,.4),(2.5,-.4),(3.8,.4),(5,-.4),(0,1.4),(0,-1.4),(.63,-.9),(3.1,.95),(4.4,-1.))];return b
def goal_(y=2.6,w=1.35,h=1.9):
    m=mat('pst',(.93,.93,.95),.35);n=mat('nt_',(.80,.84,.90),.6);[cap((d*w,y,0),(d*w,y,h),.05,m) for d in(-1,1)];cap((-w,y,h),(w,y,h),.05,m);[cap((-w+.27*i,y+.7,0),(-w+.27*i,y+.35,h),.008,n) for i in range(int(2*w/.27)+1)];[cap((-w,y+.7-.05*i,.27*i),(w,y+.7-.05*i,.27*i),.008,n) for i in range(8)]
def stad(night=False,crowd=60,seed=1):
    if night: W_((.015,.03,.08),.7);light((-3,-4,6),(0,1,1),900,.8,(.9,.95,1));light((4,-3,4),(0,1,1),380,.8,(.75,.85,1))
    else: daysky((.30,.55,.92))
    lawn((.09,.36,.08));[box((0,3.2+1.6*i,-.045),(60,.8,.1),mat('lw2',(.12,.44,.10),.95,noise=9),None,bev=0) for i in range(6)];box((0,8.2,1.0),(30,.4,2.2),mat('stn',(.16,.18,.24),.8),None,bev=0);r=random.Random(seed);return [(pawn(r.choice('swrbwsy'),(-4.4+.62*(i%15)+.2*r.random(),8.0+.5*(i//15),1.6+.55*(i//15)),1.9),r.random()*6) for i in range(crowd)]
def wave(A,t,b=.14): [setattr(o.location,'z',o['z0'] if 'z0' in o else o.location.z) for o,_ in A] if 0 else None
class Crowd:
    def __init__(s,A): s.A=[(o,o.location.z,f) for o,f in A]
    def __call__(s,t,k=.16): [setattr(o.location,'z',z+k*abs(sin(t*8+f))) for o,z,f in s.A]
def fist(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('fsk',(.86,.50,.32),.5);cap((0,0,-1.6),(0,0,-.30),.20,mat('slv_',(.30,.62,.92),.8,noise=14),e);tor((0,0,-.32),.20,.045,WHT(),e);sph((0,0,0),(.33,.27,.32),m,e);[sph((-.21+.14*i,-.20,.10),(.085,.10,.15),m,e,seg=18) for i in range(4)];cap((.26,-.16,-.12),(.02,-.29,-.06),.075,m,e);return e
def card_(loc,col='r',p=None,k=1.): return box(loc,(.26*k,.03,.36*k),mat('cr'+col,(1,.03,.03) if col=='r' else (1,.75,.05),.4,emit=.9),p,bev=.012)
def board(y=1.0,z=2.6):
    b=emp((0,y,z));box((0,.03,0),(2.0,.08,.78),mat('brd',(.015,.025,.06),.4),b,bev=.03);text('ENG',(-.68,-.03,.14),.21,WE(1.7),b,ext=.003);text('ARG',(.68,-.03,.14),.21,SK(),b,ext=.003);text("85'",(0,-.03,-.24),.17,Y_(2.),b,ext=.003);return b
# ================================================================ HOOK
def a_rob():
    W_((.012,.018,.045),.5);floor((.05,.16,.06),.8);c=arg((0,.8,0),0,'smirk',1.05,mask=True);b=ball_(.20);L=light((0,-.5,5.2),(0,.8,.9),1000,.16,(1,.94,.75),'SPOT',.36);light((-2,-2.4,2.2),(0,.8,1.2),120,.5,(.5,.7,1));light((2.2,2.4,2.4),(0,.8,1.3),300,.4,(.4,.6,1));T=big('ROBBERY',(0,.4,2.75),.42,RG(),.03)
    def u(p,t): x=mix(-.55,.12,ease(p));c.root.location=(x,.8,.05*abs(sin(t*7)));c.root.rotation_euler=(0,.07*sin(t*7),.25*sin(t*3.5));c.pose(la=(1.25,.45),ra=(1.25,.45),le=1.0,re=1.0,brow=-.4,look=(.9*sin(t*5),0),lean=-.1);c.idle(1.);b.location=(x,.28,.98+.05*abs(sin(t*7)));b.rotation_euler=(t,0,.4);grow(T,t,.45);camh(mix((.5,-1.7,.8),(0,-2.3,1.35),ease(p)),(0,.6,1.50),26,t,.010)
    return u
def a_hand():
    W_((.05,.12,.30),.7);floor((.10,.36,.08),.9);f=fist(None,.95);b=ball_(.28);T=big('1 HAND',(0,.6,2.92),.44,Y_(2.3),.03);r=random.Random(3);S_=[(box((0,0,0),(.03,.02,.42),mat('wsl',(1,1,1),.5,emit=3),None,bev=0),i*pi/8) for i in range(16)];key3((0,.4,1.5),1.4);light((0,2.6,1.6),(0,.4,1.6),300,.5,(.5,.75,1))
    def u(p,t):
        k=ease(t/.55);h=max(0,t-.62);f.location=(0,.45,mix(-.3,1.45,k)+.04*math.exp(-h*5)*sin(h*40));f.rotation_euler=(.12,0,.12*sin(t*3));b.location=(1.5*h,.35-.4*h,mix(1.98,1.98,k)+2.2*h if t>.55 else 2.02+.02*sin(t*20));b.rotation_euler=(t*3+h*16,0,t);q=min(1,h/.35)
        for o,a in S_: d=.45+.8*q;o.location=(d*cos(a),.5,1.95+d*sin(a) if t>.60 and q<1 else -9);o.rotation_euler=(0,pi/2-a,0);o.scale=(1,1,max(.001,(1-q) if t>.60 else .001))
        grow(T,t,.62);camh(mix((.4,-2.3,1.2),(0,-2.5,1.6),ease(p)),(0,.4,1.72),27,t,.012+.05*math.exp(-abs(t-.64)*9))
    return u
def a_tv():
    room((.20,.07,.03));tv=emp((0,1.0,1.45));box((0,.2,0),(1.95,.5,1.45),mat('tvw',(.28,.12,.04),.5,noise=5),tv,bev=.08);box((-.18,-.06,.02),(1.42,.03,1.14),mat('tvs',(.10,.42,.14),.4,emit=.8),tv,bev=.05);[cyl((.76,-.07,.36-.3*i),.09,.05,G(),tv,(pi/2,0,0)) for i in range(2)];[cap((0,.2,.72),(d*.55,.2,1.35),.018,STEEL(),tv) for d in(-1,1)];f=fist(tv,.42);f.location=(-.35,-.25,-.10);b=ball_(.13);b.parent=tv;lv=emp((-.62,-.12,.44),tv);box((0,0,0),(.42,.02,.17),mat('lvb',(1,.04,.04),.4,emit=1.6),lv,bev=.01);text('LIVE',(0,-.015,-.0),.12,WE(1.8),lv,ext=.002);T=big('ON LIVE TV',(0,.4,2.95),.30,RG());key3((0,.7,1.4),1.);box((0,1.2,.35),(1.4,.6,.7),OAK(),None,bev=.03)
    def u(p,t): k=(t*1.5)%1;f.location.z=-.35+.35*min(1,k*2.2);b.location=(-.35+.55*max(0,k-.42)*1.6,-.25,.18+.5*max(0,k-.42));b.rotation_euler=(t*6,0,0);lv.scale=(1 if t%.6<.4 else .001,)*3;tv.rotation_euler=(0,.02*sin(t*40),0);grow(T,t,.25);camh(mix((.4,-2.5,1.6),(0,-2.3,1.65),ease(p)),(0,.8,1.72),26,t,.008)
    return u
def b_vs():
    A=Crowd(stad(True));a=arg((-.52,.45,0),.4,'flat',1.02);e=eng((.52,.45,0),-.4,'flat',1.02);b=ball_(.16);T=[big('ARGENTINA',(-.50,.3,2.42),.185,SK()),big('ENGLAND',(.52,.3,2.42),.20,ENG())];Q=big('MOST TOXIC EVER',(0,.3,2.86),.235,GG())
    def u(p,t):
        A(t);[(q.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.6,lid=.3,lean=-.14,look=(d*.8,0)),q.idle(1.),q.mouth('flat')) for q,d in((a,1),(e,-1))];s=.06*sin(t*10)*(t>1.2);a.root.location.x=-.52+s;e.root.location.x=.52+s;b.location=(0,.12,.17+.5*abs(sin(t*5)));b.rotation_euler=(t*4,0,0);grow(T[0],t,.10);grow(T[1],t,.75);grow(Q,t,1.3);camh(mix((-.4,-1.9,1.2),(0,-2.55,1.6),ease(t/1.6)),(0,.4,1.62),26,t,.012)
    return u
# ================================================================ PLOT TWIST
def ship():
    e=emp();m=mat('shp',(.30,.10,.04),.6,noise=5);box((0,0,.25),(1.9,.62,.5),m,e,bev=.16);box((0,0,.55),(1.4,.5,.14),WHT(),e,bev=.03);[(cyl((x,0,.95),.12,.65,mat('fnl',(.75,.06,.05),.5),e),tor((x,0,1.12),.125,.03,BLK(),e)) for x in(-.4,.1)];return e
def c_ship():
    W_((.30,.50,.78),1.,(.95,.82,.66));w=Sea(cy=9,w=40,d=40,amp=.07);clouds(24,8,5,(.95,.95,.97));s=ship();s.scale=(.95,)*3;e=eng((.62,0,.55),0,'grin',.62,hat_=True);e.root.parent=s;b=ball_(.15);SM=[sph((0,0,-9),.1,mat('smk',(.6,.6,.62),1),None,seg=12) for _ in range(8)];T=big('PLOT TWIST',(0,1.2,2.75),.30,Y_(2.3));light((-4,-5,6),(0,1,1),850,.8,(1,.91,.78));light((4,-3,3),(0,1,1),240,1,(.6,.8,1))
    def u(p,t):
        w.set(t);x=mix(-1.4,-.10,ease(p));s.location=(x,1.4,.02+.05*sin(t*3));s.rotation_euler=(0,.05*sin(t*2.4),0);e.pose(la=(2.6,.2),ra=(2.6,.2+.3*sin(t*12)),le=.2,re=.3,brow=.3);e.idle(1.);b.location=(x+.60,1.30,1.95+.18*abs(sin(t*7)));b.rotation_euler=(t*3,t,0);[(setattr(o,'location',(x-.4+.5*(i%2)-.5*k,1.4,1.4+.9*k)),setattr(o,'scale',(.07+.16*k,)*3)) for i,o in enumerate(SM) for k in[((t*.7+i/8)%1)]];grow(T,t,.06);camh(mix((.5,-2.3,1.2),(0,-2.75,1.5),ease(p)),(0,1.2,1.42),26,t,.010)
    return u
def c_give():
    stad(False,30);e=eng((-.50,.6,0),.8,'grin',1.0,hat_=True);a=arg((.52,.6,0),-.8,'open',.86);b=ball_(.19);T=big('THE BRITISH',(0,.5,2.72),.28,ENG())
    def u(p,t): k=ease((t-.25)/.7);e.pose(la=(1.5,-.05),ra=(1.5,-.05),le=.25,re=.25,brow=.2,lean=-.1);e.idle(1.);a.pose(la=(1.5,.0),ra=(1.5,.0),le=.35,re=.35,brow=.5);a.idle(1.);a.root.location.z=.10*abs(sin(t*9))*(t>.9);b.location=(mix(-.10,.14,k),.45,1.12+.25*sin(pi*k));b.rotation_euler=(0,k*4,0);grow(T,t,.42);camh(mix((-.3,-2.1,1.3),(0,-2.5,1.5),ease(p)),(0,.5,1.55),26,t,.008)
    return u
def c_boss():
    W_((.02,.008,.035),.6);floor((.06,.05,.14),.3);a=arg((0,1.7,0),0,'smirk',1.75,True);e=eng((-.10,.0,0),pi,'open',.50,hat_=True);b=ball_(.24);light((0,3.6,1.6),(0,1.6,1.8),1100,.8,(.15,.55,1));light((-2,-2.2,3),(0,1.2,1.6),380,.4,(1,.86,.70));light((2.2,-1.8,1.4),(0,1.2,1.4),170,.4,(.3,.6,1));T=big('FINAL BOSS',(0,.2,2.98),.29,RG(),.03)
    def u(p,t): k=mix(.45,1.75,ease(t/.55));a.root.scale=(k,)*3;a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,head=(-.02,0,0));a.idle(1.);e.pose(la=(2.4,.3),ra=(2.4,.3),le=.5,re=.5,brow=.6);e.idle(1.);e.root.location.x=-.10+.03*sin(t*40);b.location=(.72,.55,.25);T.scale=(pops(t,.52),)*3;camh(mix((.4,-2.6,.5),(0,-2.9,.75),ease(p)),(0,.9,1.42),27,t,.014)
    return u
# ================================================================ 1966
def d_66():
    A=Crowd(stad(False,45,4));r_=refr((-.55,.7,0),.75,'open',.98);a=arg((.55,.75,0),-.35,'flat',1.02);wh=big('OFF!',(-.50,.4,2.35),.28,RG());T=big('1966',(0,.6,2.85),.46,Y_(2.3))
    def u(p,t): A(t,.08);r_.pose(la=(.5,.1),ra=(1.55,-.55) if t<9 else 0,re=.05,le=.9,brow=-.6,head=(0,0,.1),lean=-.08);r_.idle(1.);r_.mouth('open' if sin(t*15)>0 else 'flat');a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.75,re=1.75,brow=-.5,lid=.35,look=(-.7,0));a.idle(1.);a.mouth('flat');grow(T,t,.45);grow(wh,t,1.45);camh(mix((.4,-2.1,1.4),(0,-2.6,1.6),ease(p)),(0,.5,1.62),26,t,.008)
    return u
def d_nope():
    stad(False,30,4);a=arg((0,.5,0),0,'smirk',1.1);T=big('NOPE.',(0,.3,2.72),.46,RG(),.03)
    def u(p,t): a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.75,re=1.75,brow=-.4,lid=.25,head=(0,0,.32*sin(t*9)*(t>.5)));a.idle(1.);T.scale=(pops(t,.62),)*3;camh(mix((.2,-1.9,1.6),(0,-1.65,1.66),ease(p)),(0,.4,1.76),26,t,.004+.04*math.exp(-abs(t-.66)*9))
    return u
def e_carp():
    A=Crowd(stad(False,45,4));m=mat('cpt',(.62,.01,.02),.9,noise=22);box((0,1.2,.03),(1.15,6,.05),m,None,bev=0);[box((d*.55,1.2,.035),(.05,6,.05),GOLD(),None,bev=0) for d in(-1,1)];th=emp((0,2.6,0));box((0,0,.55),(.9,.6,.18),RED(),th,bev=.05);box((0,.28,1.25),(.95,.12,1.4),RED(),th,bev=.08);[cap((d*.46,.28,0),(d*.46,.28,2.05),.05,GOLD(),th) for d in(-1,1)];crown(emp((0,.28,2.10),th));a=arg((0,.65,-.42),0,'smirk',1.05);g=[sph((d*.17,.20,.14),(.14,.40,.13),mat('j_s'),None,seg=20) for d in(-1,1)];[sph((d*.17,-.18,.13),(.10,.15,.11),BLK(),None,seg=16) for d in(-1,1)];r_=refr((.95,1.6,0),-.6,'open',.80);T=big("THE QUEEN'S CARPET",(0,.6,2.86),.205,RG(),.02)
    def u(p,t): A(t,.10);z=mix(.5,-.42,ease(t/.35));a.root.location.z=z;a.pose(la=(.3,.75),ra=(.3,.75),le=.2,re=.2,brow=-.3,lid=.35,head=(-.05,0,.12*sin(t*3)));a.idle(.6);r_.pose(la=(2.4,.3+.2*sin(t*20)),ra=(2.4,.3-.2*sin(t*20)),le=.4,re=.4,brow=.6);r_.idle(1.);grow(T,t,.85);camh(mix((.5,-2.0,.8),(0,-2.6,1.4),ease(p)),(0,.8,1.45),26,t,.008)
    return u
def e_aura():
    room((.02,.20,.42));a=arg((0,.5,0),0,'smirk',1.05,True);r=random.Random(6);A=[(star((0,0,-9),.07,SK()),r.uniform(-1,1),r.random()) for _ in range(16)];T=big('+1000 AURA',(0,.35,2.66),.26,GG(),.03);key3((0,.4,1.5),1.)
    def u(p,t): a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,head=(-.06,0,.08*sin(t*3)));a.idle(1.);[(setattr(o,'location',(x,.9,2.9*((f+t*.45)%1))),setattr(o,'rotation_euler',(0,t*3+f*6,0))) for o,x,f in A];grow(T,t,.45);camh((mix(.3,0,p),mix(-2.2,-1.8,ease(p)),1.55),(0,.4,1.74),26,t,.006)
    return u
def f_light():
    W_((.10,.14,.24),.8);floor((.10,.10,.12),.6);tl=emp((0,.9,1.55));box((0,0,0),(.62,.34,1.55),BLK(),tl,bev=.08);cyl((0,0,-1.2),.07,1.0,DST(),tl);Ls=[]
    for i,(n,c) in enumerate((('a',(1,.03,.03)),('b',(1,.70,.05)),('c',(.05,.9,.2)))): z=.48-.48*i;sph((0,-.17,z),(.19,.05,.19),mat('tl0'+n,tuple(v*.15 for v in c),.4),tl);Ls.append(sph((0,-.19,z),(.18,.05,.18),mat('tl1'+n,c,.4,emit=5),tl));tor((0,-.18,z),.20,.025,DST(),tl,(pi/2,0,0))
    cd=[card_((0,.35,1.4),'y',None,2.3),card_((0,.30,1.4),'r',None,2.6)];T=big('RED CARD INVENTED',(0,.4,2.82),.215,RG(),.02);key3((0,.8,1.4),1.05)
    def u(p,t): on=0 if t>1.45 else (1 if t>.9 else 2);[hid(o,i!=on) for i,o in enumerate(Ls)];[setattr(o,'scale',(pops(t,d,8),)*3) for o,d in zip(cd,(1.05,1.85))];cd[0].location=(-.62,.35,1.30);cd[0].rotation_euler=(0,-.25,0);cd[1].location=(.60,.30,1.45);cd[1].rotation_euler=(0,.22+.05*sin(t*8),0);grow(T,t,1.95);camh(mix((-.4,-2.2,1.5),(0,-2.7,1.6),ease(p)),(0,.6,1.62),26,t,.007)
    return u
def f_card():
    room((.30,.02,.03));r_=refr((0,.7,0),0,'smirk',1.05);cd=card_((0,0,0),'r',None,1.3);T=big('NO CAP',(-.0,.4,2.92),.34,WE(1.8));key3((0,.5,1.5),1.)
    def u(p,t): k=ease(t/.25);r_.pose(la=(.35,.1),ra=(mix(.6,2.9,k),.08),re=.05,le=.4,brow=-.4,lid=.2);r_.idle(1.);cd.location=(.36,.58,mix(1.2,2.30,k));cd.rotation_euler=(0,.08*sin(t*9),0);grow(T,t,.25);camh(mix((-.3,-2.0,1.3),(0,-2.3,1.55),ease(p)),(.05,.5,1.72),26,t,.008)
    return u
# ================================================================ 1986
def g_86():
    A=Crowd(stad(False,75,6));goal_(3.4);a=arg((-.2,1.0,0),0,'smirk',.98);b=ball_(.16);C=Conf(50,3,1.2);T=big('1986',(0,.6,2.85),.52,Y_(2.3),.03)
    def u(p,t): A(t,.22);C(t);a.pose(la=(.8*sin(t*11),.15),ra=(-.8*sin(t*11),.15),le=1.2,re=1.2,brow=-.3,lean=.1);a.idle(1.);a.root.location=(0,2.2-1.5*p,.08*abs(sin(t*11)));b.location=(.30+.05*sin(t*9),1.7-1.5*p,.17+.10*abs(sin(t*9)));b.rotation_euler=(t*10,0,0);grow(T,t,.30);camh(mix((1.0,-2.4,.6),(0,-2.7,1.4),ease(p)),(0,1.0,1.42),26,t,.014)
    return u
def g_jump():
    A=Crowd(stad(False,60,6));goal_(3.0);a=arg((-.32,.9,0),.35,'open',.95);k_=eng((.46,1.15,0),-.35,'open',1.08);[sph((d*.33,0,0),.001,WHT()) for d in(-1,1)];b=ball_(.17);T=big('PUNCH!',(0,.4,2.98),.38,RG(),.03);S_=[(box((0,0,0),(.026,.02,.32),mat('wsl',(1,1,1),.5,emit=3),None,bev=0),i*pi/6) for i in range(12)]
    def u(p,t):
        j=ease(t/.9);H=1.28;z=.62*j-(.25*max(0,t-1.7));A(t,.10);a.root.location=(-.32,.9,z);k_.root.location=(.46,1.15,.40*j-(.2*max(0,t-1.7)));a.pose(la=(.6,.5),ra=(mix(1.2,3.0,ease((t-.6)/.55)),.02),le=.5,re=.05,brow=.3,look=(.5,.8),head=(-.15,0,-.1));a.idle(1.);k_.pose(la=(2.9,.12),ra=(2.9,.12),le=.1,re=.1,brow=.6,look=(-.6,.8),head=(-.15,0,.1));k_.idle(1.);h=max(0,t-H);b.location=(mix(.65,.02,min(1,t/H))+.10*h,mix(.5,.80,min(1,t/H))+2.4*h,mix(3.4,2.52,min(1,t/H))+.5*h-1.9*h*h);b.location.z=max(.17,b.location.z);b.rotation_euler=(t*3+h*12,t,0);q=min(1,h/.4)
        for o,g in S_: d=.22+.55*q;o.location=(.02+d*cos(g),.7,2.52+d*sin(g) if 0<h and q<1 else -9);o.rotation_euler=(0,pi/2-g,0);o.scale=(1,1,max(.001,(1-q) if h>0 else .001))
        grow(T,t,H+.02);camh(mix((-.5,-2.0,.9),(.05,-2.5,1.7),ease(p)),(0,.9,1.80),27,t,.010+.05*math.exp(-abs(t-H)*9))
    return u
def g_ref():
    stad(False,30,6);r_=refr((0,.6,0),0,'flat',1.06);bf=box((0,-.33,.34),(.62,.10,.19),mat('bld',(.65,.05,.08),.8),r_.head,bev=.03);tor((0,.02,.34),.35,.05,mat('bld'),r_.head);cn=cap((.5,.35,1.15),(.72,.05,.05),.022,WHT());Q=[big('?',(x,.5,z),.26,Y_(2.3)) for x,z in((-.55,2.15),(.55,2.2))];T=big('SAW NOTHING',(0,.35,2.75),.285,WE(1.8))
    def u(p,t): r_.pose(la=(1.0,.75),ra=(1.4,.25),le=1.2,re=.2,brow=.3,head=(0,.12*sin(t*4),.25*sin(t*3)));r_.idle(1.);[(grow(o,t,.15+.15*i),setattr(o,'rotation_euler',(0 if 0 else o.rotation_euler[0],.2*sin(t*7+i),0))) for i,o in enumerate(Q)];grow(T,t,.62);camh(mix((.3,-2.3,1.5),(0,-2.05,1.62),ease(p)),(0,.5,1.70),26,t,.006)
    return u
def g_goal():
    A=Crowd(stad(False,60,6));goal_(2.4,1.2,1.75);b=ball_(.18);a=arg((0,.6,0),0,'grin',.98,mask=True);C=Conf(60,3,.8);T=[big('GOAL!!!',(0,.4,2.82),.42,GG(),.03),big('DIABOLICAL',(0,.4,2.82),.28,RG(),.03)]
    def u(p,t): A(t,.26);C(t);q=t>.50;a.pose(la=(2.7,.4) if not q else (.95,-.55),ra=(2.7,.4) if not q else (.95,-.55),le=.1 if not q else 1.7,re=.1 if not q else 1.7,brow=.2 if not q else -.6);a.idle(1.);a.mouth('open' if not q else 'smirk');a.root.location.z=.16*abs(sin(t*10))*(not q);b.location=(.75,2.7-.2*math.exp(-t*3),.9*math.exp(-t*2)+.18);b.rotation_euler=(t*6,0,0);T[0].scale=(pops(t,.04) if t<.50 else .001,)*3;grow(T[1],t,.50);camh(mix((-.5,-2.2,.8),(0,-2.35,1.5),ease(p)),(0,.6,1.60),26,t,.012)
    return u
# ================================================================ HAND OF GOD
def h_mic():
    room((.06,.09,.24));a=arg((0,.75,0),0,'smirk',1.02);M=[]
    for i,(x,z,c) in enumerate(((-.62,1.0,(.7,.05,.05)),(-.25,.86,(.05,.2,.7)),(.18,.84,(.9,.6,.05)),(.58,.98,(.1,.5,.15)))): e=emp((x,.05,z));cap((0,0,0),(x*.5,-.7,-.7),.035,BLK(),e);sph((0,.02,.05),(.085,.085,.11),mat('mc%d'%i,c,.9,noise=24),e,seg=16);M.append((e,x,z))
    T=big('HOW??',(0,.4,2.72),.42,Y_(2.3));fl=light((-1,-2.4,2.4),(0,.7,1.4),0,.2);key3((0,.5,1.5),.9)
    def u(p,t): a.pose(la=(1.0,.75),ra=(1.0,.75),le=1.2,re=1.2,brow=.4,look=(.6*sin(t*3),.2),head=(0,.10*sin(t*4),0));a.idle(1.);[setattr(e,'location',(x+.02*sin(t*9+i),.05,z+.03*sin(t*11+i*2))) for i,(e,x,z) in enumerate(M)];fl.data.energy=1300 if (t*3.1)%1<.12 else 0;grow(T,t,.35);camh(mix((.3,-2.3,1.4),(0,-2.05,1.6),ease(p)),(0,.5,1.65),26,t,.006)
    return u
def h_god():
    W_((.42,.55,.80),1.,(1,.86,.62));clouds(40,6,5,(1,.97,.94));a=arg((0,.9,0),0,'smirk',1.05);[sph((x,.9+.3*(i%2),-.02),(.55,.4,.26),mat('cld_',(.95,.95,.98),1),None,seg=20) for i,x in enumerate((-1.2,-.6,0,.6,1.2))];ha=tor((0,.05,.98),.28,.03,mat('hal',(1,.82,.35),.4,emit=5),a.head);f=fist(None,.62);R_=[emp() for i in range(10)];[box((0,0,1.9),(.05,.01,2.6),mat('ray',(1,.88,.5),.5,emit=1.3),q,bev=0) for q in R_];light((-3,-4,5),(0,.8,1.2),620,.8,(1,.90,.70));light((3,-3,3),(0,.8,1.2),220,.8,(.8,.88,1));T=[big('HEAD: 1%',(0,.3,2.98),.26,WE(1.9)),big('HAND OF GOD: 99%',(0,.3,2.98),.215,RG(),.02)]
    def u(p,t): k=ease((t-1.2)/.4);a.pose(la=(.4,.12),ra=(mix(1.6,2.9,k),.12),le=.5,re=mix(1.9,.05,k),brow=.2,head=(0,0,.1*sin(t*3)));a.idle(1.);ha.location.z=.98+.03*sin(t*5);f.location=(.52,.70,mix(-1.5,2.02,k));f.rotation_euler=(0,.05*sin(t*8),0);[(setattr(o,'location',(.52,1.8,2.0)),setattr(o,'rotation_euler',(0,i*.628+t*.4,0)),setattr(o,'scale',(1,1,max(.001,k)))) for i,o in enumerate(R_)];T[0].scale=(pops(t,.35) if t<1.3 else .001,)*3;grow(T[1],t,1.45);camh(mix((-.3,-2.2,1.4),(0,-2.55,1.6),ease(p)),(.05,.6,1.68),26,t,.006)
    return u
def h_bruh():
    room((.32,.04,.05));e=eng((0,.5,0),0,'flat',1.12,hat_=True);D=sweat(e);T=big('BRUH.',(0,.3,2.78),.42,WE(1.8));key3((0,.4,1.5),1.)
    def u(p,t): e.pose(la=(.35,.1),ra=(2.35,-.42),le=.3,re=1.9,brow=.5,lid=.45);e.idle(1.);drip(D,t);grow(T,t,.05);camh(mix((0,-1.9,1.6),(0,-1.6,1.66),p),(0,.4,1.78),26,t,.004)
    return u
def i_run():
    A=Crowd(stad(False,60,8));a=arg((0,.4,0),0,'grin',.98);b=ball_(.16);E_=[eng((0,0,-9),0,'open',.94) for _ in range(5)];T=big('HALF OF ENGLAND',(0,.3,2.85),.24,ENG(),.02);r=random.Random(3);W=[(box((0,0,0),(.012,1.2,.012),mat('wsl',(1,1,1),.5,emit=1.5),None,bev=0),r.uniform(-1.6,1.6),r.uniform(.3,2.6),r.random()) for _ in range(22)]
    def u(p,t):
        A(t,.24);x=.42*sin(t*4.4);a.root.location=(x,.3,.10*abs(sin(t*12)));a.root.rotation_euler=(0,-.18*cos(t*4.4),.35*cos(t*4.4));a.pose(la=(1.1*sin(t*12),.12),ra=(-1.1*sin(t*12),.12),le=1.3,re=1.3,brow=-.3,lean=.16);a.idle(1.);b.location=(x+.12*sin(t*9),-.15,.17+.10*abs(sin(t*10)));b.rotation_euler=(t*12,0,0)
        for i,e in enumerate(E_): s=(t-.15-.50*i);y=-0.9+3.4*0+ (1.6-3.6*0) ;q=s*3.4-1.7;e.root.location=((.88 if i%2 else -.88),-q+ -.0 if 0 else q+.6,.0 if q<-.1 else .25*abs(sin((q+.1)*4))) if -1.9<q<4.5 else (0,0,-9);e.root.rotation_euler=(0,0,pi*0+(0 if q<-.1 else (q+.1)*7));e.pose(la=(2.4,.6),ra=(2.4,.6),le=.2,re=.2,brow=.6);e.idle(1.)
        [setattr(o,'location',(x_*1.3,.2+8*((f+t*1.7)%1),z)) for o,x_,z,f in W];grow(T,t,1.35);camh(mix((.5,-2.7,1.),(0,-3.0,1.5),ease(p)),(0,.4,1.45),27,t,.018)
    return u
def i_goal():
    A=Crowd(stad(False,60,8));goal_(3.0,1.3,1.9);a=arg((0,.7,0),0,'open',1.05);C=Conf(80,3,.8);T=[big('GOAL OF THE',(0,.4,3.02),.27,Y_(2.3)),big('CENTURY',(0,.4,2.66),.38,Y_(2.3),.03)]
    def u(p,t): A(t,.32);C(t);a.root.location=(0,.7,.40*abs(sin(t*6)));a.pose(la=(2.75,.35),ra=(2.75,.35),le=.05,re=.05,brow=.3,head=(-.1,0,0));a.idle(1.);grow(T[0],t,.04);grow(T[1],t,.40);camh(mix((.7,-2.0,.5),(-.1,-2.5,1.1),ease(p)),(0,.6,1.62),27,t,.014)
    return u
def j_split():
    W_((.02,.02,.04),.5);floor((.10,.10,.14),.4);v=arg((-.50,.7,0),.15,'smirk',1.0,mask=True);h=arg((.50,.7,0),-.15,'grin',1.0);cp=box((.50,1.02,.72),(.75,.05,1.0),mat('cap_',(.85,.05,.06),.7),None,bev=.04);[cap((-.50+d*.20,.68,1.72),(-.50+d*.27,.66,1.98),.05,mat('hrn_',(.8,.02,.02),.4,emit=.6)) for d in(-1,1)];tor((.50,.74,2.02),.24,.028,mat('hal',(1,.82,.35),.4,emit=5));La=light((-.50,2.4,1.6),(-.50,.7,1.2),700,.5,(1,.08,.05));Lb=light((.50,2.4,2.2),(.50,.7,1.2),600,.5,(.35,.7,1));light((-1.4,-2.4,2.6),(-.5,.7,1.2),170,.4,(1,.55,.45));light((1.4,-2.4,2.6),(.5,.7,1.2),200,.4,(.85,.93,1));T=[big('VILLAIN',(-.50,.4,2.46),.215,RG()),big('HERO',(.50,.4,2.46),.25,SK())];Q=big('SAME GUY',(0,.4,2.90),.34,Y_(2.3))
    def u(p,t): v.pose(la=(.95,-.55),ra=(.95,-.55),le=1.75,re=1.75,brow=-.6,lid=.2);v.idle(1.);h.pose(la=(1.55,.75),ra=(1.55,.75),le=.1,re=.1,brow=.2,head=(-.06,0,0));h.idle(1.);cp.rotation_euler=(.15+.08*sin(t*6),0,0);grow(T[0],t,.05);grow(T[1],t,.78);grow(Q,t,1.28);camh(mix((-.6,-2.1,1.4),(0,-2.6,1.6),ease(t/1.2)),(mix(-.4,0,ease(t/1.2)),.5,1.64),26,t,.006)
    return u
def k_shirt():
    W_((.03,.02,.04),.6);floor((.14,.08,.05),.4);box((0,2.6,2),(8,.1,7),mat('auw',(.16,.03,.05),.8),None,bev=0);f=emp((0,1.6,1.72));box((0,.05,0),(1.35,.08,1.55),GOLD(),f,bev=.05);box((0,0,0),(1.15,.05,1.35),mat('frb_',(.88,.86,.80),.8),f,bev=.01);m=mat('shr',(.04,.10,.42),.8,noise=14);box((0,-.05,-.08),(.56,.07,.82),m,f,bev=.05);[box((d*.36,-.05,.22),(.34,.07,.24),m,f,bev=.05,rot=(0,d*.55,0)) for d in(-1,1)];text('10',(0,-.095,-.05),.36,WHT(),f,ext=.003);gv=emp((.62,.15,.95));cap((0,0,0),(0,0,.42),.035,OAK(),gv);cyl((0,0,.46),.10,.30,OAK(),gv,(0,pi/2,0),bev=.02);box((.62,.2,.42),(.7,.5,.84),OAK(),None,bev=.03);L=light((0,-.6,5.),(0,1.6,1.6),900,.15,(1,.92,.75),'SPOT',.34);light((-2,-2.4,2.4),(0,1,1.2),170,.5,(1,.85,.7));T=big('$9 MILLION',(0,.6,2.92),.34,GG(),.03)
    def u(p,t): s=ease((t-1.95)/.12) if t<2.2 else math.exp(-(t-2.2)*4);gv.rotation_euler=(0,-1.1+1.0*s if 0 else -.9+.85*s,0);grow(T,t,1.20);camh(mix((-.4,-1.6,1.6),(0,-2.35,1.6),ease(p)),(0,1.2,1.68),26,t,.006+.03*math.exp(-abs(t-2.07)*10))
    return u
# ================================================================ THIS YEAR
def l_lead():
    A=Crowd(stad(True,60,9));b=board(1.6,2.62);N=text('1 - 0',(0,-.03,.14),.27,WE(2.2),b,ext=.003);P=((0,.4),(-.68,.9),(.68,.9));E_=[eng((x,y,0),0,'grin',.95,i==0) for i,(x,y) in enumerate(P)];C=Conf(40,3,.8);T=big('2026',(0,.4,3.12),.24,Y_(2.3))
    def u(p,t):
        A(t);C(t);[(e.pose(la=(1.55,-.9+.25*sin(t*14+i)),ra=(1.55,-.9-.25*sin(t*14+i)),le=1.6,re=1.6,head=(0,.14*sin(t*10+i),0)),e.idle(1.),setattr(e.root.location,'z',.12*abs(sin(t*10+i*.5))),setattr(e.root.rotation_euler,'z',.25*sin(t*7+i))) for i,e in enumerate(E_)];k=pops(t,2.45) if t>2.3 else 1;b.scale=(1+.12*math.exp(-max(0,t-2.45)*4)*(t>2.45),)*3;grow(T,t,.35);camh(mix((-.5,-2.2,1.1),(0,-2.75,1.6),ease(t/2.)),(0,.7,1.72),26,t,.010)
    return u
def l_know():
    W_((.004,.006,.014),.3);a=arg((0,.5,0),0,'smirk',1.12);light((0,-1.6,1.75),(0,.4,1.72),30,.12,(.55,.8,1));light((1.6,1.8,2.),(0,.5,1.5),130,.3,(.25,.55,1));light((-1.6,1.8,2.),(0,.5,1.5),130,.3,(.25,.55,1))
    def u(p,t): a.pose(la=(.35,.1),ra=(.35,.1),brow=-.6,lid=.35,head=(.12-.12*ease(t/.6),0,0));a.idle(.2);camh(mix((0,-1.8,1.7),(0,-1.25,1.74),p),(0,.4,1.76),27,t,.002)
    return u
def l_two():
    A=Crowd(stad(True,60,9));goal_(2.2,1.25,1.75);b=board(1.9,2.62);N=[text(s,(0,-.03,.14),.27,WE(2.2),b,ext=.003) for s in('1 - 0','1 - 1','1 - 2')];B=[ball_(.17) for _ in range(2)];e=eng((.55,.7,0),-.2,'open',.94);a=arg((-.60,.55,0),.2,'open',.98);C=Conf(60,3,.8)
    def u(p,t):
        A(t,.26);n=0 if t<.80 else (1 if t<1.45 else 2);[hid(o,i!=n) for i,o in enumerate(N)]
        for i,(o,d) in enumerate(zip(B,(.45,1.10))): k=max(0,min(1,(t-d)/.32));o.location=(mix(.0,(-.55,.75)[i],k),mix(-2.2,2.45,k),max(.17,.4+1.4*k-1.0*k*k-1.2*max(0,t-d-.32))) if t>d else (0,0,-9);o.rotation_euler=(t*14,0,0)
        if t>.75: C(t,.75)
        b.scale=(1+.15*(math.exp(-abs(t-.82)*7)+math.exp(-abs(t-1.47)*7)),)*3;a.root.location.z=.22*abs(sin(t*8))*(t>.7);a.pose(la=(2.7,.3),ra=(2.7,.3),le=.1,re=.1,brow=.2);a.idle(1.);e.pose(la=(2.3,-.45),ra=(2.3,-.45),le=1.75,re=1.75,brow=.6,head=(0,.05*sin(t*40),0));e.idle(1.);camh(mix((-.2,-2.6,1.3),(0,-2.75,1.6),ease(p)),(0,.9,1.70),26,t,.012+.05*(math.exp(-abs(t-.8)*9)+math.exp(-abs(t-1.45)*9)))
    return u
def l_cook():
    room((.34,.10,.03));P=emp((0,.7,.62));lathe([(.02,0),(.62,0),(.72,.10),(.74,.62),(.80,.66),(.70,.66),(.66,.12),(.02,.08)],mat('pot',(.10,.11,.13),.3,.6),P,44);cyl((0,0,.52),.68,.03,mat('sup',(.85,.30,.05),.25),P);e=eng((0,.7,.42),0,'open',.95,hat_=True);D=sweat(e);F=[sph((0,0,0),(.09,.09,.16),mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10) for _ in range(9)];B=[sph((0,0,-9),.06,mat('bub_',(1,.55,.2),.2),None,seg=12) for _ in range(12)];T=big('COOKED',(0,.4,2.92),.36,RG(),.03);Q=big('AGAIN!',(0,.4,2.56),.28,Y_(2.3));box((0,.7,.22),(1.5,1.1,.44),DST(),None,bev=.03);key3((0,.5,1.4),1.05)
    def u(p,t): e.pose(la=(2.6,.35+.2*sin(t*15)),ra=(2.6,.35-.2*sin(t*15)),le=.3,re=.3,brow=.6);e.idle(1.);e.root.location.z=.42+.05*sin(t*11);drip(D,t);[(setattr(o,'location',(-.60+.15*i,.12,.50+.02*sin(t*20+i))),setattr(o,'scale',(.08,.08,.13+.05*sin(t*23+i*2)))) for i,o in enumerate(F)];[setattr(o,'location',(.52*cos(i*2.4)*(.7+.3*(i%2)),.7+.5*sin(i*2.4),1.16+.10*abs(sin(t*7+i)))) for i,o in enumerate(B)];grow(T,t,.40);grow(Q,t,.95);camh(mix((.4,-2.2,1.6),(0,-2.35,1.55),ease(p)),(0,.5,1.68),26,t,.010)
    return u
def m_end():
    A=Crowd(stad(True,60,9));a=arg((0,1.0,0),0,'smirk',1.08);b=ball_(.17);T=big('BE HONEST...',(0,.3,3.02),.29,Y_(2.3));N=[big('GENIUS?',(-.55,.2,2.60),.20,SK()),big('ROBBERY?',(.55,.2,2.60),.19,RG())];W=big('HAND OF GOD',(0,.3,3.02),.29,WE(1.8));M=[tor((d*.15,-.30,.33),.135,.030,BLK(),a.head,(pi/2,0,0)) for d in(-1,1)]+[tor((0,.02,.33),.345,.045,BLK(),a.head)];ha=tor((0,.05,.98),.28,.03,mat('hal',(1,.82,.35),.4,emit=5),a.head);La=light((-1.6,-.8,3.6),(0,.9,1.3),0,.3,(.35,.7,1));Lb=light((1.6,-.8,3.6),(0,.9,1.3),0,.3,(1,.15,.10))
    def u(p,t):
        A(t);g=1.50<t<2.25 or t>4.2 and (t*2)%2<1;r_=t>=2.25 and not(t>4.2 and (t*2)%2<1);[hid(o,not r_) for o in M];hid(ha,not g);La.data.energy=260*g;Lb.data.energy=420*r_;a.pose(la=(1.0,.75),ra=(1.7,.25),le=1.2,re=.6,brow=-.2,head=(0,.10*sin(t*4),.12*sin(t*2.6)));a.idle(1.);b.location=(.40,.45,1.62+.35*abs(sin(t*5)));b.rotation_euler=(t*4,t,0);W.scale=(pops(t,.75) if t<3.65 else .001,)*3;grow(N[0],t,1.55);grow(N[1],t,2.30);grow(T,t,3.65);camh(mix((-.3,-2.4,1.4),(0,-2.65,1.65),ease(p*1.5)),(0,.6,1.74),26,t,.008)
    return u
CUTS=[(0,a_rob,'cut'),(2.90,a_hand,'cut'),(4.25,a_tv,'cut'),(6.20,b_vs,'whip'),(8.95,c_ship,'whip'),(11.02,c_give,'cut'),(12.00,c_boss,'cut'),(13.55,d_66,'whip'),(16.48,d_nope,'cut'),(17.92,e_carp,'cut'),(20.22,e_aura,'cut'),(22.22,f_light,'cut'),(25.00,f_card,'cut'),(26.15,g_86,'whip'),(27.50,g_jump,'cut'),(30.12,g_ref,'cut'),(31.78,g_goal,'cut'),(33.30,h_mic,'whip'),(34.90,h_god,'cut'),(37.65,h_bruh,'cut'),(38.25,i_run,'whip'),(41.18,i_goal,'cut'),(42.72,j_split,'cut'),(45.25,k_shirt,'cut'),(48.30,l_lead,'whip'),(51.90,l_know,'cut'),(52.95,l_two,'whip'),(55.20,l_cook,'cut'),(57.32,m_end,'whip')]
END=62.6
