"""Episode 10: the Emu War, Australia 1932. Comedy; no hurt animals on screen."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
from people import moustache
import geo
WE=lambda e=1.6:mat('whe%d'%int(e*10),(1,1,1),.4,emit=e);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);DST_=lambda a=.5:mat('dsto%d'%int(a*100),(.78,.50,.28),1,alpha=a);KH=lambda:mat('khk',(.40,.31,.17),.85,noise=16);SKY=(.20,.50,.92)
# ---------------------------------------------------------------- cast
class Emu:
    def __init__(s,loc=(0,0,0),rz=0,k=1.,seed=0,glasses=False,hat_=None):
        r=random.Random(seed);s.root=emp(loc,None,(0,0,rz));s.root.scale=(k,)*3;s.k=k;s.ph=r.random()*6;b=mat('emb%d'%(seed%3),[(.145,.085,.050),(.105,.065,.045),(.19,.115,.065)][seed%3],.95,noise=26);sk=mat('emsk',(.16,.27,.34),.7);lg=mat('emlg',(.20,.17,.14),.6);s.body=emp((0,0,.98),s.root)
        sph((0,.06,0),(.36,.50,.36),b,s.body,seg=28);sph((0,.42,-.04),(.26,.26,.27),b,s.body,seg=18)
        for i in range(12): a=i*pi/6;sph((.30*cos(a),.10+.05*sin(i*3),.02+.26*sin(a)-.06),(.11,.30,.13),b,s.body,rot=(-.25,0,0),seg=12)
        s.leg=[]
        for d in(-1,1):
            h=emp((d*.15,.04,-.22),s.body);sph((0,0,-.04),(.12,.15,.17),b,h,seg=14);kn=emp((0,.03,-.30),h);cap((0,0,.18),(0,0,0),.045,lg,h).location=(0,.02,-.30);cap((0,0,0),(0,-.04,-.42),.036,lg,kn);[cap((0,-.04,-.43),(x*.09,-.20,-.45),.026,lg,kn) for x in(-1,0,1)];s.leg.append((h,kn))
        s.neck=emp((0,-.30,.16),s.body);tube([(0,.10,-.12),(0,-.06,.12),(0,-.05,.40),(0,-.08,.66)],.075,sk,s.neck);tube([(0,.10,-.10),(0,-.03,.12),(0,-.0,.36)],.105,b,s.neck);s.head=emp((0,-.10,.72),s.neck);sph((0,0,.03),(.135,.17,.135),sk,s.head,seg=20);bk=mat('embk',(.055,.05,.05),.4);s.up=cyl((0,-.23,.015),.075,.24,bk,s.head,(pi/2,0,0),v=16,r2=.018);s.lo=emp((0,-.12,-.03),s.head);cyl((0,-.10,-.005),.055,.20,bk,s.lo,(pi/2,0,0),v=14,r2=.014)
        for i in range(7): x=(i-3)*.03;cap((x,.02,.14),(x*2.2,.03,.26+.03*(i%2)),.009,b,s.head)
        s.eye=[];s.lid=[]
        for d in(-1,1): q=emp((d*.105,-.075,.085),s.head);sph((0,0,0),(.082,.082,.092),mat('eyew',(.95,.95,.95),.12),q,seg=18);p=emp((0,0,0),q);sph((d*.012,-.072,0),(.030,.018,.036),BLK(),p,seg=12);s.eye.append(p);l=sph((0,.004,.02),(.090,.090,.095),sk,q,seg=16);s.lid.append(l)
        s.gl=emp((0,0,0),s.head);m=mat('lens',(.006,.006,.008),.06);[sph((d*.105,-.165,.085),(.105,.03,.075),m,s.gl,seg=16) for d in(-1,1)];cap((-.03,-.18,.10),(.03,-.18,.10),.014,m,s.gl);hid(s.gl,not glasses)
        if hat_: m=mat('gnh',(.10,.13,.06),.6);cyl((0,0,.155),.15,.06,m,s.head,bev=.01);cyl((0,0,.21),.20,.05,m,s.head,bev=.015);sph((0,-.15,.135),(.10,.08,.012),BLK(),s.head,seg=14);sph((0,-.165,.19),(.03,.015,.03),G(),s.head,seg=10)
        s.pose()
    def pose(s,neck=0,ny=0,head=0,hz=0,look=(0,0),lid=.0,beak=0,lean=0):
        s.neck.rotation_euler=(neck,0,ny);s.head.rotation_euler=(head-neck*.75,0,hz);s.lo.rotation_euler=(beak,0,0);s.body.rotation_euler=(lean,0,0)
        for d,(p,l) in enumerate(zip(s.eye,s.lid)): p.rotation_euler=(-look[1]*.5,0,look[0]*.6);l.rotation_euler=(-1.5+1.75*lid,0,0);l.location=(0,.030-.030*lid,.045-.045*lid)
    def legs(s,a=(0,0),b=(0,0)): [(setattr(h.rotation_euler,'x',x),setattr(k.rotation_euler,'x',y)) for (h,k),x,y in zip(s.leg,a,b)]
    def run(s,t,f=3.4,amp=.95,**k): w=t*f*2*pi/1.6+s.ph;s.legs((amp*sin(w),-amp*sin(w)),(-.55-.55*cos(w),-.55+.55*cos(w)));s.body.location.z=.98+.07*abs(sin(w));k.setdefault('neck',.20+.10*sin(w*2));k.setdefault('lean',.06);s.pose(**k)
    def idle(s,t,**k): b=(t*.9+s.ph)%2.4;k.setdefault('hz',.35*math.floor(sin(t*1.3+s.ph*2)*2)/2);s.pose(lid=1 if b<.09 else k.pop('lid',0),neck=.05*sin(t*2+s.ph),**k)
    def peck(s,t,f=2.6): a=.5+.5*sin(t*f*2*pi/1.4+s.ph);s.pose(neck=.5+1.75*a,head=.5*a,beak=.35*(a>.8),lean=.12);s.legs((0,0),(0,0))
def digger(loc,rz=0,mood='flat',k=0,scale=1.):
    """Australian soldier with slouch hat"""
    m=KH();c=Char(loc,rz,'plain',mood,scale,suit=m);H=c.head;hair(H,mat('dgh%d'%(k%3),[(.30,.14,.045),(.05,.025,.015),(.45,.26,.09)][k%3],.5),1);f=mat('slh',(.33,.24,.13),.9,noise=20);cyl((0,.0,.55),.62,.035,f,H,bev=.012);cyl((0,.02,.68),.33,.25,f,H,r2=.27,bev=.04);tor((0,.02,.59),.335,.028,mat('slb',(.14,.07,.03),.7),H);sph((-.52,.0,.68),(.05,.24,.16),f,H);sph((-.56,.0,.68),(.02,.05,.05),G(),H,seg=10);cap((-.19,-.17,1.12),(.19,-.21,.70),.022,LEA(),c.body);tor((0,0,.62),.28,.03,LEA(),c.body).scale=(1,.84,1);return c
def major(loc,rz=0,mood='flat',glasses=False,scale=1.03):
    c=digger(loc,rz,mood,0,scale);moustache(c.head,mat('mjm',(.30,.13,.04),.6));[box((d*.285,0,1.145),(.13,.11,.022),mat('sbd',(.55,.05,.03),.6),c.body) for d in(-1,1)];[sph((.10+.055*i,-.235,.98),(.022,.012,.028),G(),c.body,seg=10) for i in range(3)];c.gl=emp((0,0,0),c.head);m=mat('lens',(.006,.006,.008),.06);[sph((.130*d,-.355,.405),(.118,.022,.090),m,c.gl) for d in(-1,1)];cap((-.04,-.37,.425),(.04,-.37,.425),.013,m,c.gl);hid(c.gl,not glasses);return c
def farmer(loc,rz=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1,suit=mat('frm',(.55,.10,.06),.85,noise=22));H=c.head;hair(H,mat('frh',(.42,.22,.07),.5),1);j=mat('jean',(.05,.10,.20),.85,noise=20);lathe([(.285,.36),(.30,.50),(.295,.78),(.28,.80)],j,c.body,sy=.88);[cap((d*.13,-.245,.78),(d*.14,-.12,1.14),.028,j,c.body) for d in(-1,1)];f=mat('strw',(.72,.52,.20),.95,noise=24);cyl((0,0,.55),.62,.03,f,H,bev=.01);cyl((0,.02,.66),.32,.22,f,H,r2=.26,bev=.04);tor((0,.02,.58),.325,.022,RED(),H);return c
# ---------------------------------------------------------------- props + sets
def lewis(p=None,k=1.):
    """1930s machine gun prop with a round pan magazine, points to -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('gnm',(.05,.05,.055),.4,.6);cyl((0,-.55,0),.075,.95,m,e,(pi/2,0,0),bev=.01);cyl((0,-1.06,0),.055,.10,m,e,(pi/2,0,0));cyl((0,-1.05,0),.09,.05,m,e,(pi/2,0,0));box((0,.10,-.01),(.11,.42,.14),m,e,bev=.02);cyl((0,-.02,.115),.21,.07,m,e,bev=.015);[box((.15*cos(a),-.02+.15*sin(a),.155),(.11,.02,.01),DST(),e,bev=0,rot=(0,0,a)) for a in[i*pi/6 for i in range(12)]];box((0,.50,-.05),(.07,.42,.14),WOOD(),e,bev=.03);return e
def tripod(p): m=DST();[cap((0,0,0),(x,y,-.62),.022,m,p) for x,y in((-.38,-.28),(.38,-.28),(0,.42))]
def outback(sun=1.,h=True,grd=True):
    W_(SKY,1.,(1,.86,.66));clouds(26,6,5,(.97,.95,.92))
    if grd: box((0,0,-.05),(90,90,.1),mat('ogr',(.62,.26,.10),.95,noise=3),None,bev=0)
    light((-5,-7,8),(0,1,1),2100*sun,1.,(1,.90,.74));light((5,-4,4),(0,1,1),300*sun,2,(.55,.70,1))
    if h: r=random.Random(5);m=mat('msa',(.48,.17,.08),.95,noise=2);[cyl((x,24+abs(x)*.3,1.0),w,2.2+.4*(i%2),m,None,v=28,r2=w*.72) for i,(x,w) in enumerate(((-11,4.),(8,5.),(16,3.4)))]
def bush(x,y,k=1.): m=mat('bsh',(.20,.24,.09),.95,noise=14);[sph((x+.22*k*cos(i*2.1),y+.2*k*sin(i*2.1),.18*k+.1*k*(i%2)),(.26*k,.24*k,.22*k),m,seg=12) for i in range(5)]
def gum(x,y,k=1.):
    t=mat('gmt',(.70,.62,.52),.8);l=mat('gml_',(.22,.30,.13),.95,noise=8);tube([(x,y,0),(x+.12*k,y,1.1*k),(x-.05*k,y,2.2*k),(x+.2*k,y,3.0*k)],.11*k,t);cap((x-.0*k,y,1.7*k),(x-.7*k,y,2.6*k),.06*k,t);[sph((x+a*k,y+.1*i,b*k),(c*k,c*.8*k,c*.55*k),l,seg=16) for i,(a,b,c) in enumerate(((.25,3.2,.85),(-.7,2.8,.65),(.9,2.9,.6),(-.1,3.6,.6)))]
def wheat(x0,x1,y0,y1,n=420,s=2,h=.62):
    r=random.Random(s);st=[];hd=[]
    for i in range(n): x,y=r.uniform(x0,x1),r.uniform(y0,y1);z=h*r.uniform(.8,1.15);st.append((x,y,z/2,.018,.018,z));hd.append((x,y,z+.05,.055,.055,.17))
    bxs(st,mat('wst',(.72,.50,.16),.9));bxs(hd,mat('whd',(.90,.62,.17),.85))
def truck(p=None):
    """1930s army truck, front at -y; returns pivot + wheels"""
    e=emp((0,0,0),p);m=mat('trk',(.20,.21,.10),.55);b=mat('trb',(.27,.17,.08),.8,noise=8);box((0,-1.35,.88),(.95,1.0,.58),m,e,bev=.08);box((0,-1.87,.86),(.80,.06,.52),DST(),e,bev=.02);box((0,-.50,1.12),(1.35,.85,1.0),m,e,bev=.06);box((0,-.95,1.52),(1.10,.04,.42),mat('wsh',(.55,.72,.78),.05,emit=.1),e,bev=.01);box((0,-.50,1.98),(1.42,1.05,.08),m,e,bev=.03);box((0,.95,.86),(1.6,2.1,.12),b,e,bev=.02);[box((d*.78,.95,1.08),(.06,2.1,.34),b,e,bev=.01) for d in(-1,1)];box((0,2.0,1.08),(1.6,.06,.34),b,e,bev=.01);W=[]
    for x in(-.72,.72):
        for y in(-1.35,1.2): w=emp((x,y,.42),e);cyl((0,0,0),.42,.22,mat('tyre',(.03,.03,.03),.85),w,(0,pi/2,0),bev=.04);cyl((x*.16,0,0),.20,.05,mat('hub',(.60,.55,.42),.5),w,(0,pi/2,0));[box((x*.20,.12*cos(a),.12*sin(a)),(.03,.05,.05),DST(),w,bev=0) for a in(0,2.1,4.2)];W.append(w)
        sph((x*.52,-1.92,1.02),(.13,.10,.13),mat('hlm',(1,.88,.6),.2,emit=1.4),e,seg=16);tube([(x,-1.85,.62),(x,-1.35,.95),(x,-.85,.62)],.06,m,e)
    return e,W
class Dust:
    def __init__(s,n=16,seed=1,a=.30): r=random.Random(seed);s.o=[(sph((0,0,-9),1,DST_(a),seg=12),r.random(),r.uniform(-1,1),r.uniform(-1,1),r.uniform(.6,1.2)) for _ in range(n)]
    def __call__(s,t,x,y,k=.35,v=1.6,sx=.6,on=True):
        for o,f,a,b,c in s.o: q=(t*v+f)%1;o.location=(x+a*sx,y+b*.3+q*1.1,.08+.55*q*k*2) if on else (0,0,-9);o.scale=(k*c*(.25+q)*(1-.5*q),)*3
def pops(t,x,f=7): return ease((t-x)*f) or .001
# ================================================================ HOOK
def a_war():
    """a wall of emus storms the machine gun"""
    outback();gum(-3.6,9,1.4);M=major((-.92,-.3,0),pi+.25,'open',False,.88);c=digger((.95,-.15,0),pi-.2,'open',1,.85);g=emp((.02,-.15,.62));tripod(g);lw=lewis(g,.9);lw.rotation_euler=(0,0,pi);E=[Emu(((i%5-2)*.95+.3*(i//5%2),4.6+1.25*(i//5),0),0,1.12,i) for i in range(15)];D=Dust(22,2,.22)
    def u(p,t):
        for i,e in enumerate(E): e.run(t+i*.13,4.2,1.0,beak=.45*(sin(t*17+i)>0),head=-.1);e.root.location.y=4.6+1.25*(i//5)-2.5*t;e.eye[0].rotation_euler=(0,0,.5*sin(t*9+i))
        D(t,0,3.6-2.*t,.5,2.,2.4);M.pose(la=(2.7,.4),ra=(2.7,.4),le=.3*sin(t*22),re=.3*sin(t*22+1),head=(0,0,2.6*ease((t-.7)/.25)),brow=.4);c.pose(la=(1.3,-.1),ra=(1.3,-.1),le=.4,re=.4,head=(0,.06*sin(t*30),0));M.idle(1.);M.wide(1.25);M.mouth('open');camh(mix((.6,-4.0,2.0),(.1,-3.5,2.25),ease(p)),(0,1.8,1.35),24,t,.05)
    return u
def a_lost():
    """slow-mo walk away from an explosion"""
    outback(.8);E=[Emu((x,y,0),0,k,i,True) for i,(x,y,k) in enumerate(((0,0,1.25),(-1.,1.0,1.1),(1.,1.0,1.1)))];r=random.Random(3);F=mat('exf',(1,.45,.08),.5,emit=4);S=mat('exs',(.28,.24,.22),1);B=[(sph((0,0,-9),1,F if i%2 else S,seg=14),r.uniform(-1.6,1.6),r.uniform(0,2.2),r.uniform(.5,1.0)) for i in range(22)];K=light((0,7,2),(0,0,1),0,1,(1,.5,.15),'POINT')
    def u(p,t):
        a=ease((t-.10)/.35);K.data.energy=5000*a*math.exp(-t*1.2)
        for o,x,z,k in B: o.location=(x*a*1.6,8.5,.3+z*a*1.3+.6*t) if a else (0,0,-9);o.scale=(k*a+.001,)*3
        [(e.run(t*.55+i*.2,1.6,.55,neck=.02,lean=0,head=0,hz=0),setattr(e.root.location,'y',(0,1.,1.)[i]-.9*t)) for i,e in enumerate(E)];camh(mix((.4,-4.1,.8),(0,-3.9,.95),ease(p)),(0,0,1.35),25,t,.01+.05*math.exp(-abs(t-.15)*8))
    return u
def b_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(131.,-25.,hot=('Australia',),states=False);T=text('AUSTRALIA',(0,-1.10,.0),.105,WE(),ext=.003);T2=text('1932',(0,-1.10,-.52),.17,Y_(2),ext=.004);H=emp((0,-1.02,.30));k=Emu((0,-1.15,.115),0,.17,1);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t): q=ease(t/1.0);d=4.6*(1.55/4.6)**q;e.rotation_euler=(0,0,-2.2*(1-ease(t/.95)));C.scale=(1+.2*q,)*3;T.scale=(pops(t,.55),)*3;T2.scale=(pops(t,.70),)*3;k.root.scale=(.17*pops(t,.95),)*3;k.idle(t,look=(0,0));camh((.1*(1-q),-1-d,.3*(1-q)),(0,-1 if q>.3 else -q/.3,0),25,t,.008*d)
    return u
def b_emu():
    outback();gum(2.6,7,1.2);bush(-1.6,3);e=Emu((0,0,0),0,1.25,0)
    def u(p,t): e.pose(hz=(.7 if t<.35 else 0),head=-.02,look=((-.6,.4) if t<.8 else (.9,-.6)),lid=1 if .55<t<.63 else 0,beak=.0 if t<1.1 else .3);camh(mix((.35,-3.2,1.5),(0,-1.75,2.05),ease(t/.9)),mix((0,0,1.55),(0,-.4,2.10),ease(t/.9)),27,t,.006)
    return u
def b_tall():
    outback();e=Emu((.45,.2,0),.12,1.22,0);c=digger((-.72,.2,0),-.15,'flat',2,.86);w=box((1.22,.3,1.15),(.16,.05,2.3),mat('rul',(.95,.80,.30),.6),None,bev=.01);bxs([(1.18,.26,.23*i,.10 if i%5 else .15,.02,.018) for i in range(1,11)],BLK());T=text('2 METERS',(0,-.1,2.95),.28,Y_(2),ext=.01)
    def u(p,t): e.pose(hz=.25,look=(-.7,-.7));c.pose(head=(-.32,0,-.2),look=(.4,.9),brow=.3);c.idle(1.);c.mouth('open');T.scale=(pops(t,.10),)*3;camh(mix((.5,-4.2,1.0),(0,-3.9,1.3),ease(p)),(.1,.2,1.42),25,t,.010)
    return u
def b_fast():
    outback();r=random.Random(3);[bush(r.uniform(-7,7),r.uniform(3,9),r.uniform(.8,1.4)) for _ in range(9)];e=Emu((0,0,0),-pi/2,1.1,1);P=emp((0,1.6,0));cyl((0,0,.9),.04,1.8,DST(),P);cyl((0,-.04,1.85),.42,.05,WHT(),P,(pi/2,0,0),v=48);tor((0,-.07,1.85),.38,.05,RED(),P,(pi/2,0,0));text('50',(0,-.09,1.85),.40,BLK(),P,ext=.004);D=Dust(18,4,.28);L=[box((0,0,-9),(1.6,.01,.018),WE(1.),None,bev=0) for _ in range(12)];V=[(r.random(),r.uniform(-.5,1.),r.uniform(.3,2.4)) for _ in L]
    def u(p,t):
        e.run(t,5.,1.05,neck=.55,lean=.10,head=-.3,look=(0,0));P.location.x=2.6-4.2*t;[setattr(o,'location',(3.5-((f*4+t*13)%7),y,z)) for o,(f,y,z) in zip(L,V)]
        for o,f,a,b,c in D.o: q=(t*2.4+f)%1;o.location=(-.5-2.2*q,a*.25,.10+.3*q);o.scale=(.30*c*(.3+q)*(1-.6*q),)*3
        camh(mix((.3,-4.0,1.2),(.1,-3.6,1.3),ease(p)),(.05,0,1.30),25,t,.03)
    return u
def b_zero():
    outback();e=Emu((0,0,0),0,1.25,0);R_=emp((0,.1,2.95));[sph((.16*cos(i*pi/4),0,.16*sin(i*pi/4)),.030*(.4+.6*i/8),WE(2.),R_,seg=10) for i in range(8)];T=text('LOADING...',(0,.1,3.22),.15,WE(2.),ext=.004)
    def u(p,t): e.pose(look=((.9,-.8) if t<1.2 else (-.8,.7)),lid=(1 if .5<t<.6 else .35 if t>1.5 else 0),hz=0,head=0,beak=.15,ny=.02);e.eye[0].rotation_euler=(.3,0,-.5);R_.rotation_euler=(0,math.floor(t*8)*pi/4,0);on=t>.55;hid(R_,not on);hid(T,not on);e.lid[0].rotation_euler=(-1.5 if not .5<t<.6 else .25,0,0);camh(mix((.1,-2.4,2.1),(0,-1.55,2.5),ease(t/2.)),(0,-.4,2.60),28,t,.004)
    return u
# ================================================================ THE PROBLEM
def c_walk():
    outback();wheat(-3.2,3.2,-1.2,1.8,520,2);gum(3.4,8,1.3);E=[Emu(((i%6-2.5)*.92+.4*(i//6%2),3.0+1.15*(i//6),0),0,1.0+.05*(i%3),i) for i in range(24)];T=text('20,000',(0,3.,3.35),.70,WE(),ext=.03);D=Dust(16,3,.18)
    def u(p,t): [(e.run(t+i*.17,1.7,.55,neck=.06*sin(t*6+i),lean=0,hz=.2*sin(t*2+i)),setattr(e.root.location,'y',3.0+1.15*(i//6)-.75*t)) for i,e in enumerate(E)];D(t,0,3.5-.7*t,.45,.8,3.);T.scale=(pops(t,.15),)*3;camh(mix((1.0,-3.6,1.0),(-.3,-3.3,2.0),ease(p)),(0,2.0,1.45),24,t,.012)
    return u
def c_eat():
    outback();wheat(-2.6,2.6,-1.3,-.35,150,4,.55);E=[Emu(((i-2)*.82,.75+.4*(i%2),0),0,1.05,i) for i in range(5)];r=random.Random(5);m=mat('whd',(.90,.62,.17),.85);C=[(sph((0,0,-9),(.03,.03,.05),m,seg=8),r.randrange(5),r.random(),r.uniform(-1,1),r.uniform(1.4,2.8)) for _ in range(45)];T=text('NOM NOM NOM',(0,.4,2.75),.33,Y_(2),ext=.012)
    def u(p,t): [e.peck(t*1.15+i*.2,3.6) for i,e in enumerate(E)];[setattr(o,'location',((i-2)*.82+v*q*.6,.0-.1*q,.35+w*q-3.6*q*q)) for o,i,f,v,w in C for q in[(t*1.6+f)%1]];T.scale=(pops(t,.15),)*3;T.rotation_euler=(pi/2,.05*sin(t*18),0);camh(mix((.6,-3.9,.9),(0,-3.4,1.2),ease(p)),(0,.4,1.15),25,t,.02)
    return u
def handset(c,side=1,wire=True):
    m=BLK();e=emp((side*.40,-.10,.27),c.head,(0,0,side*.35));cap((0,0,.13),(0,-.02,-.15),.030,m,e);sph((-side*.03,0,.17),(.06,.06,.06),m,e);sph((-side*.03,-.06,-.19),(.06,.06,.06),m,e);tube([(0,-.03,-.24),(.03,-.10,-.6),(0,-.2,-1.1)],.012,m,e);return e
def d_farm():
    outback();wheat(-3,3,1.6,2.6,120,6,.30);E=[Emu((x,1.7,0),rz,1.05,i) for i,(x,rz) in enumerate(((-1.25,.4),(1.3,-.5)))];c=farmer((0,.1,0),0,'open');handset(c)
    def u(p,t): c.pose(ra=(2.05,-.02),re=1.55,la=(1.5+.5*sin(t*13),.4),le=.4,head=(0,.05*sin(t*14),.1*sin(t*5)),brow=.38,browz=.05);c.idle(1.);c.wide(1.2);c.talk(t*1.5);[e.peck(t+i,2.6) for i,e in enumerate(E)];camh(mix((.4,-2.9,1.5),(.05,-2.4,1.6),ease(p)),(.0,.3,1.52),25,t,.018)
    return u
def d_less():
    W_((.03,.04,.03),.6);floor((.16,.08,.04),.3);w=mat('ofw',(.22,.27,.17),.8);box((0,2.6,2.5),(10,.1,6),w,None,bev=0);box((-1.0,2.52,2.2),(1.2,.04,.85),WHT(),None,bev=.02);geo_=mat('mpg',(.55,.42,.20),.8);sph((-1.0,2.49,2.2),(.42,.02,.28),geo_);c=major((0,.3,0),0,'smirk');handset(c);T=text('SAY LESS.',(0,.0,2.52),.25,Y_(2),ext=.012);light((-1.4,-2.6,3.2),(0,.3,1.5),210,.3,WARM);light((1.8,-2,2),(0,.3,1.5),70,.3,COOL)
    def u(p,t): a=ease((t-.92)/.16);hid(c.gl,t<.85);c.gl.location=(0,-.02,.62*(1-a));c.pose(ra=(2.05,-.02),re=1.55,la=(.4,.1),le=.5,head=(.04*a,0,-.04),brow=-.1,browz=.03,lid=.15);c.live(t);c.mouth('open' if .95<t<1.45 else 'smirk');T.scale=(pops(t,.96),)*3;camh(mix((.2,-2.5,1.62),(0,-1.75,1.70),ease(p)),(0,.2,1.75),27,t,.006+.03*math.exp(-abs(t-1.05)*8))
    return u
def e_mere():
    outback();c=major((0,.2,0),0,'flat');f=emp((-1.15,1.2,0));cyl((0,0,1.6),.03,3.2,STEEL(),f);T=text('MAJOR MEREDITH',(0,-.5,.52),.20,WE(),ext=.01);A=[digger((x,1.5,0),0,'flat',i) for i,x in enumerate((-.95,.95))]
    def u(p,t): a=ease((t-.15)/.12);c.pose(ra=(2.6*a,.55*a),re=1.75*a,la=(.05,.05),head=(-.06,0,0),brow=-.35);c.idle(1.);[(x.pose(ra=(2.6*a,.55*a),re=1.75*a,la=(.05,.05)),x.idle(1.)) for x in A];T.scale=(pops(t,.42),)*3;camh(mix((.4,-2.9,.9),(0,-2.5,1.35),ease(p)),(0,.1,1.32),26,t,.010)
    return u
def e_guns():
    W_((.03,.03,.035),.5);floor((.12,.09,.06),.4);box((0,3,3),(14,.1,8),mat('dbk',(.13,.11,.07),.9));G_=[]
    for i,x in enumerate((-.62,.62)): e=emp((x,0,.85));tripod(e);G_.append((e,lewis(e,.95)))
    T=text('x2',(0,.6,2.25),.62,Y_(2),ext=.02);light((-2,-2.8,3.6),(0,0,.8),620,.3,WARM);light((2.4,-1.6,2.2),(0,0,.8),260,.3,COOL)
    def u(p,t): [setattr(l,'rotation_euler',(0,0,(.55 if i else -.55)+.6*sin(t*2.2+i))) for i,(e,l) in enumerate(G_)];T.scale=(pops(t,.12),)*3;camh(mix((.9,-4.3,1.6),(0,-3.8,1.6),ease(p)),(0,0,1.25),25,t,.012)
    return u
def e_bull():
    outback();r=random.Random(2);m=G();cr=mat('crt_',(.33,.21,.09),.85,noise=8);[box(((i%3-1)*1.0,1.6,.36+.72*(i//3)),(.94,.7,.68),cr,None,bev=.02) for i in range(6)];[text('AMMO',((i%3-1)*1.0,1.24,.36+.72*(i//3)),.20,BLK(),ext=.003) for i in range(6)];B=[(emp((r.uniform(-1.3,1.3),r.uniform(-.5,1.),0)),r.uniform(0,.55),r.uniform(0,6),.04+.12*r.random()) for i in range(70)]
    for e,_,_,_ in B: cyl((0,0,0),.035,.16,m,e,v=10);cyl((0,0,.12),.033,.09,mat('cop',(.62,.25,.10),.35,.7),e,v=10,r2=.006)
    T=text('10,000',(0,.9,2.35),.62,Y_(2),ext=.02)
    def u(p,t): [(setattr(e,'location',(e.location.x,e.location.y,max(z,3.4-9*max(0,t-s)**2-1.5*max(0,t-s)))),setattr(e,'rotation_euler',(1.4+(t*9 if e.location.z>z+.01 else 0),a,a))) for e,s,a,z in B];T.scale=(pops(t,.12),)*3;camh(mix((.6,-3.4,1.2),(0,-3.0,1.5),ease(p)),(0,.8,1.15),25,t,.015)
    return u
def e_bro():
    outback();g=emp((-1.05,.6,1.15));tripod(g);l=lewis(g,1.7);l.rotation_euler=(0,0,pi/2+.35);e=Emu((1.05,.4,0),-.4,1.0,2);fl=mat('flw',(.98,.85,.15),.6);f=emp((0,-.30,-.02),e.head);[sph((.10+.05*cos(a),0,.05*sin(a)),(.035,.015,.035),WHT(),f,seg=10) for a in[i*1.05 for i in range(6)]];sph((.10,-.01,0),.028,fl,f,seg=10);cap((.08,.01,0),(-.14,.01,.0),.012,mat('stem',(.10,.35,.07),.8),f)
    def u(p,t): e.pose(hz=.35 if t<.75 else 0,look=(-.8 if t<.75 else 0,0),lid=1 if .8<t<.9 else 0,neck=.04*sin(t*3));camh(mix((.4,-4.0,1.4),(.35,-3.2,1.5),ease(p)),mix((0,.4,1.3),(.45,.4,1.45),ease(p)),25,t,.010)
    return u
# ================================================================ DAY ONE
def nest(y=0):
    """sandbags + gun, crew looks to +y or -y"""
    s=mat('sbg',(.55,.44,.27),.95,noise=14);[sph((-1.05+.35*i+.17*(j%2),y,.12+.21*j),(.21,.17,.13),s,seg=14) for j in range(3) for i in range(7)];g=emp((0,y-.02,.86));return g,lewis(g,1.0)
def f_aim():
    outback();g,l=nest(-.2);M=major((-.72,.45,0),0,'flat');c=digger((.10,.62,0),0,'flat',1);T=text('DAY 1',(0,.2,2.65),.45,WE(),ext=.015)
    def u(p,t): c.pose(la=(1.35,-.10),ra=(1.35,-.10),le=.25,re=.25,lean=.10,head=(.05,.12,0),brow=-.4);c.idle(1.);[setattr(o,'hide_render',False) for o in c.lids];M.pose(la=(1.55,.05) if t>.7 else (.3,.1),ra=(.4,.1),brow=-.4,head=(0,0,0));M.idle(1.);M.mouth('open' if .85<t<1.3 else 'flat');T.scale=(pops(t,.05),)*3;camh(mix((.6,-3.2,.95),(.0,-2.5,1.25),ease(p)),(-.15,.2,1.30),25,t,.012)
    return u
def f_split():
    """drone view: the group bursts into all directions"""
    outback(h=False);g,l=nest(-3.);l.rotation_euler=(0,0,pi);c=digger((.25,-3.6,0),pi,'open',1);E=[Emu((.45*(i%5-2)+.2*(i//5%2),.6*(i//5)+.2,0),0,.95,i) for i in range(15)];D=Dust(26,7,.25)
    def u(p,t):
        a=max(0,t-.42)
        for i,e in enumerate(E): an=i*2.4+.3;x0,y0=.45*(i%5-2)+.2*(i//5%2),.6*(i//5)+.2;e.root.location=(x0+3.0*a*sin(an),y0-3.0*a*cos(an)*(1 if cos(an)<0 else .55),0);e.root.rotation_euler=(0,0,an if a else 0);e.run(t,4.4 if a else 1.5,1.0 if a else .4,neck=.45 if a else 0,beak=.4 if a else 0)
        D(t,0,.6,.5,1.5,2.5,on=a>0);c.pose(la=(1.4,.4),ra=(1.4,.4),le=1.2,re=1.2,head=(0,0,.8*sin(t*8)));camh(mix((.6,-6.2,4.6),(-.2,-6.8,5.4),ease(p)),(0,-.2,.35),25,t,.02)
    return u
# ================================================================ PLAN B
def g_plan():
    W_((.03,.04,.03),.6);floor((.16,.08,.04),.3);box((0,1.7,1.75),(2.8,.08,1.8),mat('bbd',(.03,.085,.055),.9),None,bev=.01);[box(l,s,WOOD()) for l,s in(((0,1.66,2.70),(3.0,.10,.10)),((0,1.66,.82),(3.0,.10,.10)),((-1.45,1.66,1.75),(.10,.10,1.9)),((1.45,1.66,1.75),(.10,.10,1.9)))];box((0,2.8,2.5),(10,.1,6),mat('ofw',(.22,.27,.17),.8),None,bev=0);ck=mat('chk',(.9,.9,.85),.9,emit=.8);text('PLAN B',(0,1.60,2.42),.30,ck,ext=.002);tube([(.35+.36*cos(a),1.62,1.75+.17*sin(a)) for a in[i*.42 for i in range(16)]],.012,ck);text('DAM',(.35,1.60,1.75),.14,ck,ext=.002);[text('v',(1.05+.10*i,1.6,1.95-.12*i),.13,ck,ext=.002) for i in range(3)];A=[text('>',(-.75+.22*i,1.6,1.62),.20,ck,ext=.002) for i in range(3)];text('US',(-1.08,1.6,1.62),.15,ck,ext=.002);c=major((-1.0,.35,0),.45,'smirk');p_=cap((0,0,0),(0,-.55,.32),.012,WOOD(),c.elb[0]);light((-1.4,-2.6,3.4),(0,1.2,1.5),260,.3,WARM);light((1.8,-2,2),(0,1,1.5),90,.3,COOL)
    def u(p,t): c.pose(la=(1.75+.10*sin(t*9),.30),le=.1,ra=(.2,.5),re=1.3,head=(0,0,-.2+.25*sin(t*2)),brow=-.1,browz=.03);c.live(t);c.talk(t);[setattr(o,'hide_render',t<1.1+.15*i) for i,o in enumerate(A)];camh(mix((.4,-3.0,1.6),(.05,-2.5,1.7),ease(p)),(.05,1,1.68),25,t,.010)
    return u
def dam():
    outback();w=mat('wtr',(.10,.33,.42),.05);cyl((0,3.0,.01),2.5,.03,w,v=56).scale=(1,.55,1);tor((0,3.0,.02),2.5,.14,mat('bnk_',(.42,.18,.07),.95,noise=6)).scale=(1,.55,1);gum(-3.2,5.4,1.3);gum(3.4,6.4,1.5)
def g_dam():
    dam();E=[Emu(((i%7-3)*.75+.3*(i//7%2),5.6+1.0*(i//7),0),0,1.0,i) for i in range(28)];bush(-1.,-.6,1.6);bush(.75,-.7,1.5);H=[c for c in(major((-.62,-1.2,-.62),pi,'flat'),digger((.55,-1.2,-.62),pi,'flat',1))];T=text('1,000 EMUS',(0,4.,3.4),.50,WE(),ext=.02)
    def u(p,t): [(e.run(t+i*.2,1.5,.45,neck=.05*sin(t*5+i),lean=0,hz=.25*sin(t*2+i)),setattr(e.root.location,'y',5.6+1.0*(i//7)-.62*t)) for i,e in enumerate(E)];[c.pose(head=(0,0,.12*sin(t*3+i))) for i,c in enumerate(H)];T.scale=(pops(t,.12),)*3;camh(mix((.4,-4.0,1.5),(0,-3.5,1.7),ease(p)),(0,3,1.45),24,t,.010)
    return u
def g_wait():
    dam();bush(-.75,-.45,1.5);bush(.8,-.4,1.4);g=emp((.10,-.55,.95));l=lewis(g,.9);c=major((0,.1,-.25),0,'flat');s=mat('swt',(.55,.78,1),.05,emit=.2);D=[sph((0,0,0),(.022,.02,.034),s,c.head,seg=12) for _ in range(3)];light((-1,-2.4,2.2),(0,.1,1.3),60,.2,(1,.9,.7))
    def u(p,t): k=max(0,(t-1.0)/1.2);c.pose(la=(1.2,-.12),ra=(1.2,-.12),le=.3,re=.3,head=(.04,0,.02*sin(t*30)*k),look=(.7*sin(t*(2.5 if t<1 else 6)),0),brow=-.45,lid=.25);c.idle(1.);c.mouth('flat');[setattr(o,'location',((-.30,.30,.24)[i],-.24,.62-.36*((t*.7+i*.37)%1))) for i,o in enumerate(D)];camh(mix((.15,-2.6,1.35),(0,-1.45,1.40),ease(p)),(0,0,1.36),28,t,.004)
    return u
def g_jam():
    W_(SKY,1.,(1,.86,.66));box((0,3,0),(30,.1,20),mat('bgs',(.80,.52,.28),.9),None,bev=0);g=emp((0,0,1.2));l=lewis(g,1.7);l.rotation_euler=(0,0,-.95);P=[(sph((0,0,-9),1,mat('pfs',(.55,.53,.50),1,alpha=.6),seg=14),i) for i in range(6)];s=tube([(.0,0,0)]+[(.05*(i%2),.0,.05+.045*i) for i in range(5)],.014,STEEL());T=text('JAMMED',(.0,-.5,2.35),.36,RG(),ext=.02);light((-2,-3,4),(0,0,1.2),330,.4,(1,.92,.8));light((2,-2,1.5),(0,0,1.2),90,.4,COOL)
    def u(p,t):
        k=max(0,t-.36);l.rotation_euler=(.10*sin(t*70)*(.30<t<.46),0,-.95);a=k if t>.36 else 0;s.location=(-.1+.35*a,-.3,1.45+2.2*a-3.4*a*a);s.rotation_euler=(t*9,0,t*7);hid(s,t<.36 or s.location.z<0)
        for o,i in P: o.location=(-.75+.05*i-.15*a,-.55-.08*i,1.22+.30*a*(1+.2*i)) if a else (0,0,-9);o.scale=(.06+.16*min(a,1)+.02*i,)*3
        T.scale=(pops(t,.42,9),)*3;T.rotation_euler=(pi/2,-.08+.03*sin(t*8),0);camh(mix((.3,-3.4,1.5),(0,-2.9,1.55),ease(p)),(0,0,1.55),25,t,.008+.05*math.exp(-abs(t-.38)*9))
    return u
def h_gone():
    dam();D=Dust(26,3,.35);F=[(emp(),i) for i in range(9)];m=mat('emb0');[sph((0,0,0),(.03,.10,.008),mat('fth',(.20,.12,.07),.9),e,seg=10) for e,_ in F];T=text('0 EMUS',(0,3,3.),.55,WE(),ext=.02)
    def u(p,t): D(t,0,3.,.8,.45,2.4);[(setattr(e,'location',(-1.6+.42*i+.2*sin(t*2+i),1.+.2*i,2.3-.55*t+.12*sin(i*2))),setattr(e,'rotation_euler',(sin(t*2+i),.8*sin(t*2.5+i),i))) for e,i in F];T.scale=(pops(t,.12),)*3;camh(mix((.4,-3.6,1.5),(0,-3.4,1.6),ease(p)),(0,3,1.45),24,t,.008)
    return u
def h_guess():
    outback();c=major((0,.2,0),0,'flat');E=[Emu((x,3.2,0),0,1.0,i) for i,x in enumerate((-1.5,1.6))];Q=[text('?',(x,.1,z),.42,Y_(2),ext=.02) for x,z in((-.72,2.15),(.74,2.25))]
    def u(p,t): a=ease((t-.45)/.2);c.pose(la=(.3+.4*a,.2+.35*a),ra=(.3+.4*a,.2+.35*a),le=.4+1.5*a,re=.4+1.5*a,head=(0,.12*a,0),brow=.3,browz=.05);c.idle(1.);c.wide(1.1);c.mouth('sad' if a>.5 else 'flat');[e.idle(t,look=(0,0)) for e in E];[(setattr(o,'scale',(pops(t,.7+.12*i),)*3),setattr(o,'rotation_euler',(pi/2,.25*sin(t*5+i),0))) for i,o in enumerate(Q)];camh(mix((.2,-2.9,1.6),(0,-2.3,1.65),ease(p)),(0,.2,1.62),26,t,.008)
    return u
# ================================================================ THE TRUCK
def i_idea():
    outback();c=major((0,.2,0),0,'grin');b=emp((0,.1,2.62));m=mat('blb',(1,.85,.35),.2,emit=0);sph((0,0,.05),(.17,.17,.19),m,b);cyl((0,0,-.17),.075,.12,DST(),b);K=light((0,-.3,2.6),(0,.2,1.5),0,.1,(1,.85,.4),'POINT')
    def u(p,t): a=ease((t-.78)/.08);emis(m,9*a);K.data.energy=70*a;c.pose(ra=(2.9*a+.3,.1),re=.1,la=(.2,.5),le=1.3,head=(-.10*a,0,0),brow=.2,browz=.06*a,look=(0,.7*(1-a)));c.idle(1.);c.wide(1+.2*a);c.mouth('grin' if a>.5 else 'flat');b.scale=(pops(t,.35),)*3;camh(mix((.2,-2.7,1.6),(0,-2.2,1.75),ease(p)),(0,.1,1.85),26,t,.008)
    return u
def i_truck():
    outback();e,W=truck();e.rotation_euler=(0,0,.55);g=emp((0,.9,1.55),e);tripod(g);l=lewis(g,1.1);T=text('BIG BRAIN',(0,.4,3.35),.42,Y_(2),ext=.02);D=Dust(20,5,.3)
    def u(p,t): k=min(1,t/.32);z=3.2*(1-k*k) if t<.32 else .22*abs(sin((t-.32)*13))*math.exp(-(t-.32)*5);e.location=(0,.6,z);e.rotation_euler=(0,0,1.05);D(t,0,0,.6,1.1,1.8,on=t>.32);T.scale=(pops(t,.55),)*3;camh(mix((.8,-5.6,1.9),(0,-5.1,2.1),ease(p)),(0,.3,1.5),24,t,.012+.10*math.exp(-abs(t-.34)*8))
    return u
def scroll_bg(seed=3):
    r=random.Random(seed);L=[]
    for i in range(9): e=emp();x0=r.uniform(-9,9);y=r.uniform(3.4,8);m=mat('bsh',(.20,.24,.09),.95,noise=14);k=r.uniform(.8,1.5);[sph((.22*k*cos(j*2.1),.2*k*sin(j*2.1),.18*k+.1*k*(j%2)),(.26*k,.24*k,.22*k),m,e,seg=12) for j in range(5)];L.append((e,x0,y))
    return lambda t,v=6:[setattr(e,'location',((x0+v*t+9)%18-9,y,0)) for e,x0,y in L]
def i_race():
    outback();bg=scroll_bg();e,W=truck();e.rotation_euler=(0,0,-pi/2);g=emp((0,.9,1.55),e);tripod(g);l=lewis(g,.95);d=digger((0,1.25,.92),0,'open',1,.92);d.root.parent=e;q=Emu((0,0,0),-pi/2,1.05,0);D=Dust(24,6,.28)
    def u(p,t):
        bg(t,-7);e.location=(-.55-.35*t,1.5,.05*abs(sin(t*17)));e.rotation_euler=(.03*sin(t*19),.025*sin(t*23),pi/2);[setattr(w,'rotation_euler',(t*14,0,0)) for w in W];d.pose(la=(1.3,.0),ra=(1.3,.0),le=.4,re=.4,head=(0,.1*sin(t*20),0));d.idle(1.)
        x=-2.3+1.75*t;q.root.location=(x,-.55,0);lk=1 if .9<t<1.75 else 0;q.root.rotation_euler=(0,0,pi/2);q.run(t,4.6,1.05,neck=.35,lean=.08,head=-.1,hz=-1.3*lk)
        for o,f,a,b,c in D.o: z=(t*2.2+f)%1;s=1 if f>.5 else 0;o.location=((x-.4 if s else -2.4)-1.8*z,(-.5 if s else 1.5)+a*.3,.1+.35*z);o.scale=((.24 if s else .4)*c*(.3+z)*(1-.6*z),)*3
        camh(mix((.3,-4.9,1.4),(.1,-4.3,1.4),ease(p)),(.1,.5,1.35),24,t,.03)
    return u
def i_shake():
    outback();bg=scroll_bg(5);e,W=truck();e.location=(0,.0,0);e.rotation_euler=(0,0,0);g=emp((0,.35,2.20),e);l=lewis(g,.95);d=digger((0,1.15,.92),0,'open',1,.95);d.root.parent=e;T=text("CAN'T AIM",(0,-.8,3.75),.36,RG(),ext=.015);S=[emp() for _ in range(5)];[[sph((.05*cos(a),0,.05*sin(a)),(.02,.01,.02),Y_(3),s_,seg=8) for a in(0,1.26,2.5,3.77,5.)] for s_ in S]
    def u(p,t):
        z=.16*abs(sin(t*15));e.location=(.05*sin(t*21),0,z);e.rotation_euler=(.04*sin(t*17),.05*sin(t*13),0);[setattr(w,'rotation_euler',(t*14,0,0)) for w in W];l.rotation_euler=(.35*sin(t*19),0,.55*sin(t*16));d.root.location.z=.92+.22*abs(sin(t*15+.8));d.pose(la=(1.5+.4*sin(t*19),.1),ra=(1.5-.4*sin(t*18),.1),le=.3,re=.3,head=(.2*sin(t*17),.22*sin(t*14),.2*sin(t*11)),look=(sin(t*20),cos(t*17)));d.idle(1.);d.wide(1.25);d.mouth('open')
        [setattr(s_,'location',(.55*cos(t*6+i*1.26),1.1+.45*sin(t*6+i*1.26),3.30+z)) for i,s_ in enumerate(S)];T.scale=(pops(t,.95),)*3;camh(mix((.7,-4.4,1.9),(.1,-3.7,2.3),ease(p)),(0,.3,2.25),25,t,.05)
    return u
# ================================================================ TACTICS
def j_bino():
    outback();c=digger((0,.2,0),0,'flat',2);b=emp((0,-.42,.40),c.head);[cyl((d*.12,-.05,0),.085,.26,DST(),b,(pi/2,0,0),v=24,r2=.065) for d in(-1,1)];[cyl((d*.12,-.185,0),.075,.01,mat('bgl',(.08,.20,.35),.05,emit=.3),b,(pi/2,0,0),v=24) for d in(-1,1)];box((0,-.02,0),(.12,.06,.04),DST(),b)
    def u(p,t): a=ease((t-.95)/.18);b.location=(0,-.42-.05*a,.40-.42*a);c.pose(la=(2.05-.55*a,-.22),ra=(2.05-.55*a,-.22),le=1.45-.2*a,re=1.45-.2*a,head=(0,0,.25*sin(t*2.2)*(1-a)),brow=.4*a,browz=.05*a);c.idle(1.);c.wide(1+.25*a);c.mouth('open' if a>.5 else 'flat');camh(mix((.2,-2.4,1.6),(0,-1.75,1.62),ease(p)),(0,.1,1.58),27,t,.008)
    return u
def j_leader():
    outback();gum(3.,8,1.3);h=mat('hil',(.55,.22,.09),.95,noise=3);sph((0,2.6,-.3),(1.5,1.2,1.1),h);L=Emu((0,2.4,.76),0,1.38,1,hat_=True);wheat(-3,3,-.9,.1,170,5,.5);E=[Emu((x,y,0),rz,.95,i) for i,(x,y,rz) in enumerate(((-1.55,.95,.1),(-.75,.7,0),(.75,.7,0),(1.55,.95,-.1)))];T=text('LEADER',(0,2.0,4.05),.42,Y_(2),ext=.02);T2=text('SNACK SQUAD',(0,-.6,.22),.26,WE(),ext=.012)
    def u(p,t): L.pose(hz=1.0*sin(t*1.5) if t<3.6 else 0,neck=-.05,head=-.05,look=(0,0),lid=1 if 2.2<t<2.3 else .3);[e.peck(t+i*.3,2.4) for i,e in enumerate(E)];T.scale=(pops(t,.80),)*3;T2.scale=(pops(t,3.35),)*3;q=ease((t-3.2)/.6);camh(mix(mix((.8,-2.4,1.3),(.2,-1.6,2.0),ease(t/2.6)),(0,-4.4,1.6),q),mix((0,2.4,2.75),(0,1.2,1.75),q),mix(25,24,q),t,.010)
    return u
def k_tac():
    W_((.02,.025,.03),.6);floor((.14,.07,.04),.3);box((0,3.4,3),(14,.1,8),mat('dbk2',(.10,.12,.09),.9));box((0,.7,.80),(2.3,1.1,.08),WOOD(),None,bev=.02);box((0,.7,.4),(1.9,.7,.8),mat('dbk3',(.10,.07,.05),.8));box((0,.7,.85),(1.9,.85,.012),PAP(),None,bev=0);[text('X',(x,y,.862),.16,RED(),None,(0,0,0),.002) for x,y in((-.5,.8),(.1,.55))];tube([(-.7,.45,.862),(-.2,.9,.862),(.3,.75,.862),(.7,1.,.862)],.012,RED());A=[Emu((x,y,0),rz,1.05,i,hat_=(i==1)) for i,(x,y,rz) in enumerate(((-1.05,1.45,.35),(0,1.65,0),(1.05,1.45,-.35)))];b=box((0,.7,2.95),(.5,.3,.10),DST());light((0,.3,2.9),(0,.9,.8),130,.2,(1,.85,.55));light((-2,-3,3),(0,1,1.4),150,.4,WARM)
    def u(p,t): A[0].pose(neck=.45,head=.35,look=(0,-.8),beak=.35*(sin(t*13)>0));A[1].pose(neck=1.05+.35*max(0,sin(t*12)),head=.3,lean=.04);A[2].pose(neck=.15+.12*sin(t*9),head=.25,look=(0,-.6));camh(mix((.6,-2.9,1.9),(0,-2.4,2.0),ease(p)),(0,1.1,1.55),25,t,.012)
    return u
def k_truck():
    outback();e,W=truck();e.rotation_euler=(.0,.09,.75);e.location=(0,.8,-.04);W[0].rotation_euler=(0,0,.5);w=W[1];w.parent=None;w.location=(.75,-1.9,.12);w.rotation_euler=(0,pi/2,0);S=[(sph((0,0,-9),1,mat('ssm',(.32,.30,.29),1,alpha=.55),seg=14),i/9) for i in range(9)];c=digger((-.55,-1.7,0),.1,'sad',1,.9)
    def u(p,t): [(setattr(o,'location',(-.85+.25*sin(f*20+t),-.45,1.2+1.7*q)),setattr(o,'scale',(.12+.32*q,)*3)) for o,f in S for q in[(t*.8+f)%1]];c.pose(ra=(2.5,-.25),re=1.9,la=(.1,.1),head=(.12,0,0));c.idle(1.);camh(mix((.7,-5.9,1.7),(.2,-5.4,1.8),ease(p)),(.1,.2,1.25),24,t,.010)
    return u
def k_bruh():
    outback();c=major((0,.2,0),0,'flat');e=Emu((.95,1.0,0),-.45,1.15,0)
    def u(p,t): c.pose(la=(.1,.1),ra=(.1,.1),lid=.42,brow=.02);c.idle(1.);e.pose(hz=-.0,neck=.25,look=(-.6,-.2));camh(mix((0,-2.0,1.62),(0,-1.45,1.62),p),(.08,.1,1.62),29,0,0)
    return u
def l_home():
    W_((.55,.24,.16),1.,(1,.62,.26));clouds(26,5,5,(1,.55,.32));box((0,0,-.05),(90,90,.1),mat('ogr',(.62,.26,.10),.95,noise=3),None,bev=0);sph((0,40,5.5),3.4,mat('snn',(1,.60,.18),.4,emit=5));e,W=truck();e.rotation_euler=(0,0,pi);g=emp((0,.9,1.55),e);A=[digger((x,1.3,.92),pi,'sad',i,.88) for i,x in enumerate((-.38,.38))];[setattr(c.root,'parent',e) for c in A];E=[Emu((x,-.2+.2*abs(x),0),pi,1.05,i,hat_=(i==1)) for i,x in enumerate((-1.05,0,1.05))];wf=[]
    light((-4,-5,5),(0,2,1),520,1,(1,.72,.5));light((0,16,5),(0,2,1),1500,2,(1,.55,.25))
    def u(p,t): e.location=(0,4.6+1.5*t,.03*abs(sin(t*14)));[c.pose(head=(.3,0,0),la=(.3,-.2),ra=(.3,-.2)) for c in A];[e_.pose(neck=-.02,hz=.10*sin(t*2+i),head=0) for i,e_ in enumerate(E)];camh(mix((.5,-3.7,1.3),(0,-4.1,1.7),ease(p)),(0,2.5,1.62),24,t,.008)
    return u
def m_parl():
    W_((.03,.035,.03),.6);floor((.07,.13,.07),.5);w=mat('ppn',(.22,.10,.04),.4,noise=3);box((0,3.8,3),(14,.2,7),w,None,bev=0);bxs([(-6+1.2*i,3.66,3,.09,.08,6) for i in range(11)],mat('ppl',(.30,.15,.06),.4));gr=mat('ben',(.05,.20,.09),.6);S=[]
    for r in range(2): box((0,1.55+1.05*r,.30+.40*r),(4.8,.55,.60),gr,None,bev=.05);[S.append(person('crowd',((i-1.5)*.95+.2*r,1.7+1.05*r,.10+.40*r),0,'flat',.95,seed=i+4*r)) for i in range(4)]
    c=person('dealer',(0,.25,0),0,'smirk') if False else person('crowd',(0,.2,0),.1,'smirk',1.05,seed=9);T=text('MEDALS?',(0,-.1,2.72),.40,Y_(2),ext=.015);light((-2,-3,4.4),(0,1,1.4),420,.5,WARM);light((2.6,-2,3),(0,1,1.4),150,.5,COOL)
    def u(p,t): c.pose(ra=(2.6 if t<.9 else 1.0+.4*sin(t*6),.15),re=.2 if t<.9 else .9,la=(.3,.2),head=(0,0,.10*sin(t*3)));c.live(t);c.talk(t) if .1<t<3.1 else c.mouth('smirk');[x.live(t+i) for i,x in enumerate(S)];T.scale=(pops(t,1.95),)*3;camh(mix((.8,-3.1,1.4),(0,-2.6,1.65),ease(p)),(0,.8,1.65),25,t,.010)
    return u
def m_medal():
    outback();P=[];[box((x,.6,h/2),(.9,.8,h),mat('pod%d'%i,((.85,.65,.12),(.62,.64,.68),(.55,.28,.10))[i],.4,.4),None,bev=.03) for i,(x,h) in enumerate(((0,.75),(-.95,.45),(.95,.30)))];[text(s,(x,.18,h*.55),.26,WHT(),ext=.005) for s,x,h in(('1',0,.75),('2',-.95,.45),('3',.95,.30))];E=Emu((0,.6,.75),0,1.12,1);c=digger((-.95,.6,.45),.2,'sad',1,.80);k=Emu((.95,.6,.30),-.1,.85,2);M=emp((0,-.17,.30),E.neck);tube([(-.10,.12,.20),(-.05,.0,.02),(0,-.03,-.08),(.05,.0,.02),(.10,.12,.20)],.018,RED(),M);cyl((0,-.05,-.17),.12,.03,G(),M,(pi/2,0,0),v=36,bev=.008);text('1',(0,-.075,-.17),.13,BLK(),M,ext=.002);r=random.Random(4);C=[(box((0,0,-9),(.05,.012,.07),mat('cf%d'%(i%4),[(.9,.2,.1),(.95,.75,.1),(.2,.6,.9),(.2,.75,.3)][i%4],.6),None,bev=0),r.uniform(-1.7,1.7),r.uniform(-.6,1.),r.random()) for i in range(46)]
    def u(p,t):
        E.pose(neck=-.06,head=-.08,hz=.25*sin(t*3),lid=.35,beak=.0 if t<1.6 else .4);k.pose(neck=.05*sin(t*8),beak=.4*(sin(t*10)>0));c.pose(la=(.1,.1),ra=(.1,.1),head=(.18,0,-.2),brow=.3);c.idle(1.)
        for o,x,y,f in C: q=(t-.55);o.location=(x+.1*sin(t*5+f*6),y,4.0-q*1.6-f*1.4) if q>0 else (0,0,-9);o.rotation_euler=(t*6+f*6,t*5,f*6)
        camh(mix((.4,-3.8,1.4),(0,-3.2,1.8),ease(p)),(0,.5,1.75),25,t,.010)
    return u
# ================================================================ SCORE
def n_second():
    outback();E=[Emu((x,3.4,0),rz,1.05,i) for i,(x,rz) in enumerate(((-1.2,.2),(.1,0),(1.3,-.2)))];B=[]
    for i,x in enumerate((-.62,.62)): c=digger((x,.2,-.55),0,'flat',i+1);b=emp((x,.0,0));m=mat('bsh',(.20,.24,.09),.95,noise=14);[sph((.34*cos(j*1.05),.16*sin(j*1.05)-.05,.22+.14*(j%2)),(.26,.22,.24),m,b,seg=12) for j in range(6)];[sph((.18*cos(j*2.1),.04,.66+.08*(j%2)),(.17,.16,.13),m,c.head,seg=12) for j in range(3)];B.append((c,b))
    T=text('ROUND 2',(0,1.4,2.75),.48,RG(),ext=.02)
    def u(p,t): q=.35*math.floor(t*3.2)/3.2;[(setattr(c.root.location,'y',.2-q),setattr(b.location,'y',-q),setattr(b.location,'z',.07*abs(sin(t*10))),c.pose(la=(1.,-.2),ra=(1.,-.2),le=1.2,re=1.2,look=(.8*sin(t*5+i),0),brow=-.3),c.idle(1.)) for i,(c,b) in enumerate(B)];[e.idle(t+i,look=(0,-.4)) for i,e in enumerate(E)];T.scale=(pops(t,.20),)*3;camh(mix((.3,-3.4,1.2),(0,-2.9,1.35),ease(p)),(0,.8,1.35),25,t,.010)
    return u
def n_score():
    outback();box((0,1.2,2.05),(3.1,.16,2.1),mat('scb',(.02,.045,.03),.6),None,bev=.04);[box((x,1.25,.5),(.14,.14,1.1),DST()) for x in(-1.1,1.1)];text('FINAL SCORE',(0,1.09,2.82),.26,WE(),ext=.005);text('BIRDS HIT',(-.02,1.09,2.38),.16,WE(),ext=.004);N=text('0',(0,1.09,1.98),.50,RG(),ext=.008);T2=text('OUT OF 20,000',(0,1.09,1.42),.23,GG(),ext=.006);E=[Emu((x,.35,0),0,.80,i,True) for i,x in enumerate((-1.02,1.02))]
    def u(p,t): N.data.body=str(int(986*ease((t-1.85)/1.35)));T2.scale=(pops(t,3.55),)*3;[e.pose(ny=.12*sin(t*7.5),neck=.10+.10*sin(t*15),beak=0) for e in E];camh(mix((.7,-3.9,1.3),(0,-3.4,1.6),ease(p)),(0,1,1.72),25,t,.008+.04*math.exp(-abs(t-3.2)*8))
    return u
def o_tank():
    outback();m=mat('tnk',(.23,.25,.12),.6);e=emp((0,1.1,0),None,(0,0,.35));box((0,0,.72),(1.7,2.5,.52),m,e,bev=.08);[box((d*.92,0,.42),(.42,2.8,.72),DST(),e,bev=.18) for d in(-1,1)];[[cyl((d*1.14,-1.0+.5*i,.38),.22,.05,m,e,(0,pi/2,0),v=20) for i in range(5)] for d in(-1,1)];cyl((0,.1,1.15),.62,.40,m,e,v=36,bev=.05);cyl((0,-1.05,1.18),.085,1.7,m,e,(pi/2,0,0));cyl((0,-1.9,1.18),.12,.16,m,e,(pi/2,0,0));q=Emu((0,.1,.45),0,1.25,0,hat_=True);q.root.parent=e;[hid(h,True) for h,_ in q.leg];T=text('EMU MK 1',(0,.3,3.55),.40,Y_(2),ext=.02);C=[sph((0,0,-9),(.05,.05,.07),mat('cork',(.62,.42,.22),.9),seg=10) for _ in range(7)];M=major((-1.45,-.7,0),-.8,'open',False,.85)
    def u(p,t):
        e.location=(.15,1.4-.18*t,.02*abs(sin(t*20)));q.pose(neck=-.03,hz=-.30+.15*sin(t*2),lid=.35)
        for i,o in enumerate(C): a=(t*1.25+i/7)%1;o.location=mix((-1.1,-1.1,1.2),(-.35,.4,1.35),a/.5) if a<.5 else (-.35-1.7*(a-.5),.4-1.9*(a-.5),1.35+1.7*(a-.5)-6*(a-.5)**2);o.rotation_euler=(t*15,i,0)
        M.pose(la=(1.2,.0),ra=(1.2+.8*(t%.5<.15),.0),head=(-.15,0,0),brow=.35);M.idle(1.);M.wide(1.15);T.scale=(pops(t,2.45),)*3;camh(mix((.9,-5.0,1.4),(0,-4.5,1.8),ease(p)),(0,.6,1.75),24,t,.012)
    return u
def p_today():
    outback();rd=mat('rod',(.13,.13,.14),.8);box((0,6,.01),(1.9,30,.02),rd,None,bev=0);bxs([(0,-3+1.6*i,.025,.09,.8,.01) for i in range(16)],WHT());s=emp((1.25,1.3,0));cyl((0,0,.7),.035,1.4,DST(),s);b=box((0,-.03,1.62),(.78,.04,.78),mat('ysg',(.98,.72,.05),.5),s,bev=.03,rot=(0,pi/4,0));text('EMUS',(0,-.07,1.70),.20,BLK(),s,ext=.003);text('AHEAD',(0,-.07,1.50),.155,BLK(),s,ext=.003);gum(-3.3,8,1.3);E=[Emu((x,y,0),rz,1.0,i) for i,(x,y,rz) in enumerate(((-.55,1.6,.3),(.35,3.,-.5),(-1.7,3.6,.9),(-.2,5.2,0),(1.6,5.5,-1),(-2.6,6.,.4),(.7,7.5,.3)))];T=text('TODAY',(0,2,3.35),.55,WE(),ext=.02)
    def u(p,t): [e.idle(t+i*.7) if i%2 else e.peck(t+i,1.8) for i,e in enumerate(E)];T.scale=(pops(t,.08),)*3;camh(mix((.4,-3.4,1.4),(0,-2.9,1.6),ease(p)),(0,2,1.45),24,t,.010)
    return u
def roo(loc,rz=0):
    m=mat('roo',(.50,.25,.11),.9,noise=20);l=mat('rol',(.70,.48,.30),.9);e=emp(loc,None,(0,0,rz));lathe([(.05,.25),(.36,.42),(.38,.70),(.24,1.15),(.13,1.42)],m,e,26,sy=.95);sph((0,-.24,.72),(.24,.16,.34),l,e);[(sph((d*.28,-.05,.38),(.16,.30,.24),m,e),cap((d*.30,.05,.08),(d*.30,-.48,.06),.075,m,e)) for d in(-1,1)];tube([(0,.25,.40),(0,.65,.16),(0,1.1,.10)],.10,m,e);h=emp((0,-.06,1.58),e);sph((0,0,0),(.17,.20,.17),m,h);sph((0,-.19,-.05),(.10,.14,.09),l,h);sph((0,-.31,-.02),(.04,.03,.03),BLK(),h);[(sph((d*.10,.03,.27),(.055,.035,.19),m,h,rot=(0,d*.25,0)),sph((d*.10,-.12,.06),(.06,.05,.07),mat('eyew',(.95,.95,.95),.12),h),sph((d*.10,-.165,.06),(.026,.016,.032),BLK(),h)) for d in(-1,1)];[cap((d*.18,-.10,1.12),(d*.16,-.42,.98),.05,m,e) for d in(-1,1)];return e,h
def p_arms():
    W_((.03,.06,.16),.7);floor((.35,.26,.08),.3);box((0,3,3),(14,.1,8),mat('crb',(.05,.12,.32),.8),None,bev=0);bl=mat('shg',(.75,.55,.12),.35,.7);me=bpy.data.meshes.new('sh');n=24;pts=[(-.5,.62),(.5,.62)]+[(.5*math.copysign(abs(cos(a))**.8,cos(a)),-.05-.72*sin(a)) for a in[pi*i/n for i in range(n+1)]];V=[(x,y_,z) for y_ in(-.06,.06) for x,z in[pts[0],pts[1]]+pts[2:]];N=len(pts);me.from_pydata(V,[],[tuple(range(N)),tuple(range(2*N-1,N-1,-1))]+[(i,(i+1)%N,(i+1)%N+N,i+N) for i in range(N)]);me.materials.append(bl);o=bpy.data.objects.new('sh',me);lib.S.collection.objects.link(o);o.location=(0,.6,1.45);box((0,.50,1.62),(.10,.04,.75),RED(),None,bev=.01);box((0,.50,1.62),(.75,.04,.10),RED(),None,bev=.01)
    st=emp((0,.6,2.45));[cap((0,0,0),(.26*sin(a),0,.26*cos(a)),.05,G(),st) for a in[i*2*pi/7 for i in range(7)]];K,h=roo((-.98,.6,0),-.55);E=Emu((1.0,.6,0),.5,.98,0);light((-2,-3,4),(0,.6,1.4),330,.4,(1,.92,.8));light((2.4,-2.2,2.6),(0,.6,1.4),140,.4,COOL)
    def u(p,t): st.rotation_euler=(0,t*.8,0);E.pose(neck=-.04,hz=-.5*ease((t-.9)/.2),lid=1 if 1.35<t<1.45 else .15);h.rotation_euler=(0,0,.55*ease((t-1.2)/.2));camh(mix((.4,-3.9,1.4),(0,-3.4,1.5),ease(p)),(0,.6,1.42),25,t,.008)
    return u
def q_end():
    outback();c=digger((-.78,.3,0),.35,'smirk',2);e=Emu((.80,.3,0),-.35,1.12,0,hat_=True);V=text('VS',(0,.0,1.35),.42,RG(),ext=.03);A=text('ARMY',(-.72,-.1,2.55),.30,WE(),ext=.012);B=text('EMUS',(.76,-.1,2.55),.30,Y_(2),ext=.012)
    def u(p,t): c.pose(la=(1.3+.25*sin(t*11),.1),ra=(1.3-.25*sin(t*11),.1),le=1.6,re=1.6,head=(0,.05*sin(t*11),0),brow=-.35);c.root.location.z=.05*abs(sin(t*11));c.live(t);e.root.location.z=.08*abs(sin(t*9));e.pose(neck=.15*sin(t*9),hz=.1,beak=.4*(sin(t*9)>.2),lid=1 if 1.5<t<1.6 else 0);V.scale=(pops(t,.15)*(1+.06*sin(t*10)),)*3;A.scale=(pops(t,.74),)*3;B.scale=(pops(t,1.12),)*3;camh(mix((0,-3.9,1.4),(0,-3.4,1.5),ease(p)),(0,.3,1.42),25,t,.010)
    return u
CUTS=[(0,a_war,'cut'),(1.72,a_lost,'cut'),(2.76,b_globe,'zoom'),(4.42,b_emu,'cut'),(6.04,b_tall,'cut'),(6.98,b_fast,'whip'),(8.50,b_zero,'cut'),(10.84,c_walk,'whip'),(13.13,c_eat,'cut'),(14.48,d_farm,'cut'),(15.87,d_less,'cut'),(17.87,e_mere,'whip'),(19.19,e_guns,'cut'),(20.22,e_bull,'cut'),(21.52,e_bro,'cut'),(23.07,f_aim,'cut'),(24.60,f_split,'whip'),(26.74,g_plan,'cut'),(28.88,g_dam,'cut'),(30.98,g_wait,'cut'),(33.20,g_jam,'cut'),(34.79,h_gone,'whip'),(35.73,h_guess,'cut'),
(38.08,i_idea,'cut'),(39.83,i_truck,'cut'),(41.30,i_race,'whip'),(43.51,i_shake,'cut'),(45.96,j_bino,'cut'),(47.77,j_leader,'zoom'),(52.39,k_tac,'cut'),(53.46,k_truck,'cut'),(54.42,k_bruh,'cut'),(55.30,l_home,'cut'),(57.43,m_parl,'whip'),(60.68,m_medal,'cut'),(63.20,n_second,'whip'),(64.75,n_score,'cut'),(69.68,o_tank,'cut'),(74.04,p_today,'whip'),(76.65,p_arms,'cut'),(78.84,q_end,'whip')]
END=84.0
