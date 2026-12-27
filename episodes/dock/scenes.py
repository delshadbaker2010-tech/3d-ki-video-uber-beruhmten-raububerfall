"""Episode 9: what if Hitler had been caught alive (scenario). Serious tone. He is never shown: an empty chair, a shadow, a back. No party symbols."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
WE=lambda e=1.6:mat('whe%d'%int(e*10),(1,1,1),.4,emit=e);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);OAK=lambda:mat('oak',(.20,.085,.032),.38,noise=3)
# ---------------------------------------------------------------- cast
def soldier(loc,rz=0,mood='flat',k=0):
    col=((.19,.18,.10),(.24,.20,.11),(.15,.18,.12))[k%3];m=mat('sld%d'%(k%3),col,.9,noise=18);c=Char(loc,rz,'plain',mood,1,suit=m);H=c.head;hair(H,mat('soh%d'%(k%3),[(.10,.045,.02),(.34,.19,.06),(.02,.014,.012)][k%3],.5),1);h=mat('helm',(.11,.13,.07),.55);sph((0,.02,.53),(.42,.44,.30),h,H);cyl((0,.02,.50),.44,.03,h,H,bev=.01);cap((-.20,-.17,1.12),(.20,-.21,.70),.022,LEA(),c.body);tor((0,0,.62),.28,.03,LEA(),c.body).scale=(1,.84,1);return c
def judge_(loc,rz=0,k=0,mood='flat'):
    r=mat('robe',(.012,.012,.016),.85);c=Char(loc,rz,'plain',mood,1.02,suit=r);H=c.head;h=mat('jh%d'%(k%4),[(.55,.54,.52),(.30,.28,.26),(.12,.06,.03),(.68,.66,.62)][k%4],.6);hair(H,h,1);skirt(c,r,.38,.14);cap((0,-.225,1.10),(0,-.275,.86),.055,mat('jab',(.85,.85,.82),.8),c.body)
    if k%2==0: [tor((d*.13,-.36,.40),.085,.012,DST(),H,(pi/2,0,0)) for d in(-1,1)];cap((-.05,-.37,.40),(.05,-.37,.40),.010,DST(),H)
    return c
def churchill(loc,rz=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1.05,suit=mat('csu',(.028,.030,.040),.8));H=c.head;sph((0,.10,.36),(.375,.34,.36),SK(),H);[sph((d*.33,.10,.28),(.07,.16,.14),mat('chh',(.70,.68,.64),.7),H) for d in(-1,1)];w=WHT();cap((0,-.215,.84),(0,-.165,1.1),.075,w,c.body);[sph((d*.06,-.215,1.12),(.06,.025,.035),mat('bow',(.05,.07,.22),.6),c.body,seg=14) for d in(-1,1)];cyl((0,.02,.70),.29,.26,mat('hbg',(.02,.02,.025),.6),H,bev=.05);cyl((0,.02,.60),.45,.03,mat('hbg'),H,bev=.01);return c
def officer_(loc,rz,col,band,k=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1.02,suit=mat('of%d'%k,col,.8));H=c.head;hair(H,mat('ofh%d'%k,[(.12,.05,.02),(.05,.03,.02)][k%2],.5),1);m=mat('of%d'%k);cyl((0,.02,.60),.35,.10,mat('ofb%d'%k,band,.6),H,bev=.02);cyl((0,.02,.70),.46,.09,m,H,r2=.41,bev=.03);sph((0,-.31,.555),(.22,.16,.022),BLK(),H);cap((0,-.268,.80),(0,-.222,1.08),.022,BLK(),c.body);[box((d*.285,0,1.14),(.13,.11,.022),G(),c.body) for d in(-1,1)];return c
def civ(loc,rz=0,k=0,mood='flat',old=False):
    col=((.16,.13,.11),(.10,.14,.18),(.22,.17,.12),(.13,.15,.10),(.20,.11,.10))[k%5];m=mat('cv%d'%(k%5),col,.9,noise=20);c=Char(loc,rz,'plain',mood,.98 if k%2 else 1.0,suit=m);H=c.head;h=mat('cvh%d'%(k%4+4*old),[(.62,.60,.57),(.45,.43,.41),(.70,.69,.66),(.35,.33,.31)][k%4] if old else [(.10,.045,.02),(.25,.12,.04),(.03,.02,.015),(.38,.24,.10)][k%4],.6);hair(H,h,-1 if k%2 else 1)
    if k%2: skirt(c,m,.36,.18);sph((0,.10,.30),(.37,.29,.29),h,H)
    else: cap((0,-.215,.84),(0,-.165,1.1),.055,mat('ysh',(.75,.72,.64),.8),c.body)
    return c
# ---------------------------------------------------------------- sets
def chair_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;w=OAK();box((0,0,.62),(.62,.56,.07),w,e,bev=.02);box((0,.27,1.28),(.62,.06,.34),w,e,bev=.02);[box((x,.27,.95),(.05,.05,.66),w,e,bev=.01) for x in(-.27,-.09,.09,.27)];[box((x,y,.31),(.06,.06,.62),w,e,bev=.01) for x in(-.27,.27) for y in(-.24,.24)];return e
def court(lit=1.,wall=True):
    W_((.012,.013,.018),.5);floor((.10,.045,.02),.30)
    if wall: w=mat('pan',(.16,.065,.025),.45,noise=3);box((0,4.6,3.2),(14,.2,7),w,None,bev=0);bxs([(-6+1.5*i,4.46,3.0,.10,.10,6.4) for i in range(9)]+[(0,4.46,z,13,.08,.10) for z in(1.2,4.6)],OAK())
    light((0,-2.,5.),(0,1.5,1),520*lit,.6,(1,.86,.68));light((-3.5,-2,3),(0,1,1),150*lit,.5,(.6,.7,1))
def rail(y=0,w=5.,z=.95): box((0,y,z),(w,.12,.10),OAK(),None,bev=.02);box((0,y,.10),(w,.10,.12),OAK());bxs([(-w/2+.05+(w-.1)*i/16,y,z/2,.06,.06,z) for i in range(17)],OAK())
def paperp(p=None,s=0):
    e=emp((0,0,0),p);box((0,0,0),(.56,.78,.010),PAP(),e,bev=0);bxs([(-.02*(i%3),.28-.075*i,.007,.42-.05*((i+s)%3),.020,.003) for i in range(8)],mat('lin',(.25,.24,.22),.9),e);return e
def bunkroom():
    W_((.008,.009,.012),.4);m=mat('bcon',(.15,.155,.15),.9,noise=4);floor((.07,.07,.07),.6);box((0,4.0,2.),(8,.2,5),m,None,bev=0);[box((d*2.6,1,2.),(.2,7,5),m,None,bev=0) for d in(-1,1)];box((0,1,3.7),(6,7,.2),m,None,bev=0);bxs([(-2.4+.8*i,3.88,1.8,.03,.03,4) for i in range(7)],mat('bcl',(.09,.095,.09),.9))
def torchray(col=(1,.93,.78)): return light((0,0,0),(0,3,1),0,.05,col,'SPOT',.55)
# ================================================================ HOOK
def a_catch():
    """steel door bursts open, torches sweep across an empty chair"""
    bunkroom();d=emp((-.75,3.86,0));box((.75,0,1.25),(1.5,.10,2.5),mat('sdo',(.16,.19,.16),.4,.5),d,bev=.02);[box((.75,-.06,.5+.6*i),(1.3,.03,.05),DST(),d) for i in range(4)];B=box((0,3.93,1.25),(1.5,.04,2.5),mat('blg',(1,.88,.65),.4,emit=0),None,bev=0);S_=[soldier((x,y,0),0,'flat',i) for i,(x,y) in enumerate(((-.35,3.3),(.45,3.6)))];[c.root.scale.__setattr__('z',1) for c in S_];T=[torch_(c.elb[1]) for c in S_];L=[torchray() for _ in S_];K=light((0,3.7,1.9),(0,0,.6),0,.5,(1,.86,.62));ch=chair_();ch.location=(-.95,1.1,0);ch.rotation_euler=(0,0,.6);light((-1.8,-1.5,2.8),(0,2,1.2),170,.4,(.55,.65,1));D=[sph((0,0,-9),.1,mat('dstm',(.5,.48,.44),1,alpha=.12),seg=12) for _ in range(14)];r=random.Random(3);V=[(r.uniform(-1.4,1.4),r.uniform(-2,-.4),r.uniform(.1,1.4)) for _ in D]
    def u(p,t):
        k=ease(t/.16);d.rotation_euler=(0,0,-1.9*k);emis(mat('blg'),5*k);K.data.energy=420*k
        for i,c in enumerate(S_): q=ease((t-.18-.16*i)/.6);y=(3.6,3.9)[i]-(1.9,1.5)[i]*q;c.root.location=((-.35,.55)[i],y,0);c.root.hide_render=k<.3;hid(c.root,t<.12);c.walk(t,2.2,.6*(1-q*.8),ra=(1.35,.1),re=.2,head=(0,0,.35*sin(t*3+i*2)),brow=-.4);c.idle(1.);x=(-1.)**i;L[i].location=(c.root.location.x-.2,y-.55,1.25);aim(L[i],(x*1.6*sin(t*2.6+i),-1.5,.9));L[i].data.energy=420*ease((t-.2)/.2)
        for o,v in zip(D,V): a=max(0,t-.06);o.location=(v[0]*(.6+a),3.8+v[1]*a*1.5,v[2]+.2*a) if a else (0,0,-9);o.scale=(.05+.16*a,)*3
        camh(mix((.35,-2.9,1.2),(.1,-2.3,1.45),ease(p)),(0,2.2,1.25),23,t,.02+.12*math.exp(-abs(t-.10)*8))
    return u
def b_globe():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(12.6,52.0,hot=(),states=False);P=geo.ll(13.40,52.52,12.6,1.004);q=emp(P,tl);q.rotation_euler=Vector(P).to_track_quat('Z','Y').to_euler();R_=[tor((0,0,.001),.014,.0011,RG(),q) for _ in range(3)];T=text('BERLIN',(0,-1.02,.055),.030,WE(),ext=.0006);T2=text('APRIL 1945',(0,-1.02,-.075),.030,WE(),ext=.0006);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t):
        k=ease(t/1.1);d=2.6*(.34/2.6)**k;e.rotation_euler=(0,0,.5*(1-ease(t/.9)));C.scale=(1+.25*k,)*3;hid(C,k>.6);T.scale=(ease((t-.75)*7) or .001,)*3;T2.scale=(ease((t-.35)*7) or .001,)*3
        for i,o in enumerate(R_): g=((t*1.3+i/3)%1);o.scale=(.4+1.9*g,)*2+(1,)
        camh((0,-1-d,0),(0,-1 if k>.3 else -k/.3,0),25,t,.010*d);lib.S.camera.data.clip_start=.01
    return u
def b_city():
    W_((.05,.045,.05),.8,(.50,.24,.12));floor((.07,.06,.055),.9);r=random.Random(6);m=mat('ruin',(.13,.11,.10),.95,noise=5);w=mat('fg',(1,.42,.12),.4,emit=3);L=[];F=[]
    for i in range(34):
        x=r.uniform(-9,9);y=r.uniform(6,17);h=r.uniform(1.2,4.4);n=r.randint(3,6)
        for j in range(n): hh=h*r.uniform(.45,1.);L.append((x+.34*j,y,hh/2,.34,.5,hh));[F.append((x+.34*j,y-.26,.5+.7*k,.15,.02,.3)) for k in range(int(hh/.75)) if r.random()<.22]
    bxs(L,m);bxs(F,w);[sph((r.uniform(-7,7),r.uniform(3,6),0),(r.uniform(.3,.9),.4,r.uniform(.15,.4)),m,seg=10) for _ in range(20)];s=mat('smk',(.07,.06,.065),1);S_=[(sph((x+.35*sin(i*1.7),13+.3*i,2.5+1.1*i),.6+.22*i,s,seg=14),x) for x in(-4.5,.6,5.2) for i in range(7)];light((3,14,2.5),(0,4,1),1600,1.5,(1,.42,.16));light((-4,-4,5),(0,7,1),320,1,(.6,.65,.9))
    def u(p,t): [setattr(o.location,'x',o.location.x+.004*sin(i)) for i,(o,_) in enumerate(S_)];camh(mix((-.8,-2.6,1.3),(.2,-1.6,1.7),ease(p)),(0,8,2.7),25,t,.03+.03*math.exp(-abs(t-.35)*6))
    return u
def b_bunker():
    W_((.012,.014,.022),.5,(.06,.05,.06));floor((.05,.052,.048),.95);m=mat('bcon',(.15,.155,.15),.9,noise=4);box((0,3.6,1.3),(3.4,2.2,2.6),m,None,bev=.04);box((0,2.46,1.0),(1.15,.08,2.0),mat('sdo',(.16,.19,.16),.4,.5),None,bev=.02);[box((0,2.41,.35+.42*i),(1.0,.03,.05),DST()) for i in range(4)];cyl((2.6,3.9,1.5),.55,3.0,m,v=36);cyl((2.6,3.9,3.3),.85,.8,m,v=36,r2=.02);r=random.Random(3);[sph((r.uniform(-4,4),r.uniform(.5,2.),0),(r.uniform(.15,.5),.3,r.uniform(.08,.2)),m,seg=10) for _ in range(16)];g=mat('blp',(1,.75,.4),.3,emit=6);sph((0,2.36,2.22),(.10,.08,.10),g);K=light((0,1.9,2.1),(0,2.3,.4),60,.15,(1,.72,.38));light((-4,-4,5),(0,3,1),520,.8,(.55,.65,1));T=text('APRIL 30',(0,2.2,3.35),.42,WE(),ext=.01)
    def u(p,t): on=1 if t<1.55 or 1.62<t<1.72 else 0;K.data.energy=60*on;emis(g,6*on+.02);T.scale=(ease((t-1.0)*6) or .001,)*3;camh(mix((.9,-4.0,1.3),(0,-2.9,1.6),ease(p)),(0,3,1.75),25,t,.008)
    return u
def c_lab():
    W_((.025,.032,.045),.6);box((0,3.2,2.5),(10,.1,6),mat('lw',(.20,.27,.30),.8),None,bev=0);box((0,.0,.86),(3.4,.9,.08),mat('ltp',(.55,.58,.58),.35),None,bev=.02);box((0,.1,.42),(3.2,.7,.84),mat('lcb',(.22,.27,.30),.6));c=person('staff',(.35,.85,0),0,'flat',seed=0)
    e=emp((-.45,-.10,.90));w=mat('mic',(.70,.70,.68),.35);k=DST();box((0,.05,.03),(.34,.42,.06),k,e,bev=.02);cap((0,.20,.05),(0,.20,.50),.045,w,e);cyl((0,.02,.52),.055,.34,w,e,(-.35,0,0));cyl((0,.10,.72),.045,.12,k,e,(-.35,0,0));box((0,-.02,.24),(.24,.22,.03),k,e);sph((0,-.02,.28),.03,mat('tth',(.85,.82,.70),.4),e,seg=12)
    X=emp((.72,2.95,2.35));box((0,0,0),(1.5,.06,.95),mat('xr',(.03,.07,.10),.3,emit=.7),X,bev=.02);g=mat('xrt',(.70,.90,1),.4,emit=1.5);[[box((-.48+.16*i,-.05,z*.14),(.12,.02,.22),g,X,bev=.03),box((-.48+.16*i,-.05,z*.30),(.05,.02,.16),g,X,bev=.02)] for i in range(7) for z in(-1,1)];cap((-.36,-.08,.17),(-.02,-.08,.17),.022,G(),X);T=text('MATCH',(.72,2.7,1.62),.30,GG(),ext=.01);Y=text('2018',(-.95,2.7,2.75),.50,WE(),ext=.01);light((-2,-2.6,3.6),(0,.5,1.2),230,.4,(1,.94,.86));light((2.4,-1.6,2.),(0,.8,1.2),70,.4,COOL)
    def u(p,t): a=ease((t-1.9)/.3);c.pose(la=(1.1,.2),ra=(1.1,-.1+.2*a),le=.7,re=.7,lean=.22*(1-a),head=(.25*(1-a),0,-.25*(1-a)),look=(0,-.6*(1-a)));c.live(t);c.mouth('open' if 3.5<t<3.8 or 3.9<t<4.1 else 'flat');T.scale=(ease((t-3.50)*7) or .001,)*3;Y.scale=(ease((t-1.35)*7) or .001,)*3;camh(mix((-.5,-3.2,1.7),(.15,-2.7,1.8),ease(p)),(.08,.8,1.62),25,t,.010)
    return u
def d_globe():
    """the escape myth: dashed line from Germany to Argentina, then a red X"""
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(-25.,8.,hot=('Argentina',),states=False);hid(C,True);y=mat('dsh',(1,.85,.25),.4,emit=3);PT=[]
    W=[(8.,54.5),(1.,50.6),(-8.,47.),(-18.,36.),(-26.,18.),(-31.,0.),(-36.,-18.),(-46.,-32.),(-57.5,-37.5)]
    for i in range(33): a=i/32*(len(W)-1);j=min(int(a),len(W)-2);f=a-j;PT.append(geo.ll(W[j][0]+(W[j+1][0]-W[j][0])*f,W[j][1]+(W[j+1][1]-W[j][1])*f,-25.,1.012))
    D=[sph(q,.0125,y,tl,seg=10) for q in PT];s=emp((0,0,0),tl);b=mat('sub',(.20,.23,.25),.4,.3);sph((0,0,0),(.022,.075,.022),b,s);box((0,.0,.028),(.014,.03,.03),b,s,bev=.004);X=text('X',(0,-1.25,-.10),.95,RG(),ext=.03);T=text('MYTH',(0,-1.25,.98),.34,RG(),ext=.015);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1))
    def u(p,t): k=min(1,max(0,(t-.15)/2.1));i=k*31.99;j=int(i);[hid(o,n>i) for n,o in enumerate(D)];a=Vector(PT[j]);d=Vector(PT[min(j+1,32)])-Vector(PT[max(0,j-1)]);s.location=a*1.012;s.rotation_euler=d.to_track_quat('Y','Z').to_euler();e.rotation_euler=(0,0,.35-.35*ease(t/2.4));X.scale=(ease((t-2.78)*8) or .001,)*3;T.scale=(ease((t-2.98)*8) or .001,)*3;camh(mix((.2,-4.1,.2),(0,-3.6,.05),ease(p)),(0,0,.10),25,t,.02+.04*math.exp(-abs(t-2.8)*8))
    return u
# ================================================================ WHAT IF
def e_what():
    """torches on the wall, only a shadow with raised hands"""
    bunkroom();S_=[soldier((x,-.1+.2*i,0),pi+d,'flat',i) for i,(x,d) in enumerate(((-1.05,.25),(1.05,-.25)))];T=[torch_(c.elb[1]) for c in S_];k=mat('shd',(.012,.012,.014),1);s=emp((0,3.85,0));sph((0,0,1.62),(.36,.02,.40),k,s);sph((0,0,.78),(.42,.02,.66),k,s);[tube([(d*.30,0,1.12),(d*.72,0,1.28),(d*.66,0,1.95)],.10,k,s).scale.__setitem__(1,.2) for d in(-1,1)];[sph((d*.66,0,2.06),(.13,.02,.15),k,s) for d in(-1,1)];[cap((d*.18,0,.3),(d*.18,0,-.1),.13,k,s) for d in(-1,1)];L=[light((0,0,0),(0,3,1),0,.03,(1,.93,.78),'SPOT',.95) for _ in(0,1)];W=text('WHAT IF?',(0,3.6,3.05),.46,Y_(2),ext=.01);light((0,-3,3.4),(0,.5,1.1),210,.5,(.5,.6,.95))
    def u(p,t):
        for i,c in enumerate(S_): c.pose(**{('ra'):(1.45,.0),'re':.1},la=(.3,.1),brow=-.4,head=(0,0,.1*sin(t*2+i)));c.idle(1.);x=(-1.,1.)[i];L[i].location=(x*.8,.4,1.45);aim(L[i],(x*(1.5*(1-ease((t-.4)/.6)))+.12*sin(t*3+i),3.9,1.3));L[i].data.energy=900
        a=ease((t-.75)/.5);s.scale=(1,1,.75+.25*a);hid(s,t<.6);W.scale=(ease((t-.05)*6)*(1-ease((t-1.6)*5)) or .001,)*3;camh(mix((.35,-3.6,1.6),(0,-3.0,1.7),ease(p)),(0,2,1.62),24,t,.012)
    return u
def table3():
    W_((.03,.03,.04),.6);floor((.16,.07,.03),.3);w=mat('hall',(.10,.13,.10),.8);box((0,4.4,3.5),(14,.2,8),w,None,bev=0);bxs([(-3.6+1.8*i,4.26,3.,.12,.1,6) for i in range(5)],G());cyl((0,.9,.66),1.35,.10,OAK(),v=56,bev=.02);cyl((0,.9,.3),.3,.6,OAK());light((0,-2.6,4.2),(0,1.2,1.2),260,.5,WARM);light((0,1,4.6),(0,1,.6),130,.8,WARM);[paperp().__setattr__('location',(x,y,.715+.012*(x>0)+.024*(y>1))) for x,y in((-.5,.7),(.45,.6),(.05,1.2))]
def f_three():
    table3();A=[churchill((-1.02,1.75,0),.45),officer_((0,2.2,0),0,(.20,.17,.09),(.20,.17,.09),0),officer_((1.02,1.75,0),-.45,(.15,.18,.11),(.45,.04,.03),1)]
    def u(p,t): [(c.pose(la=(1.0,.2),ra=(1.0+.5*(i==1),.2),le=.6,re=.6,head=(0,0,(.45,.0,-.45)[i]*(1 if sin(t*5)>0 else .4)),brow=-.45),c.idle(1.),c.talk(t*1.1+i*2)) for i,c in enumerate(A)];camh(mix((.7,-3.2,1.9),(0,-2.8,1.9),ease(p)),(0,1.4,1.42),24,t,.014)
    return u
def f_church():
    table3();c=churchill((0,1.95,0),0);T=text('NO TRIAL',(0,.9,2.62),.36,RG(),ext=.012)
    def u(p,t): b=max(0,math.sin((t-.68)*9)) if .65<t<1.05 else 0;c.pose(ra=(1.55+.5*b,.0),re=.5,la=(1.0,.2),le=.6,brow=-.45,head=(.04,0,.05*sin(t*4)));c.live(t);sp=.05<t<1.65 or 2.05<t<3.0;c.talk(t) if sp else c.mouth('flat');T.scale=(ease((t-.75)*7)*(1-ease((t-2.)*6)) or .001,)*3;camh(mix((.3,-1.9,1.65),(0,-1.1,1.68),ease(p)),(0,1.6,1.72),26,t,.008+.04*math.exp(-abs(t-.8)*9))
    return u
def f_stamp():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,4,.1),OAK());e=paperp();e.scale=(2.2,)*3;s=emp((0,0,1.));cyl((0,0,.05),.24,.10,DST(),s,bev=.02);cyl((0,0,.22),.06,.30,OAK(),s);sph((0,0,.42),.11,OAK(),s);T=text('EXECUTE',(0,-.10,.03),.27,mat('ink',(.62,.02,.015),.7),None,(0,0,.14),.002);R_=tor((0,-.04,.028),.01,.01,mat('ink'));light((-1.4,-1.2,2.2),(0,0,0),80,.2,WARM);light((1.4,.8,1.8),(0,0,0),30,.3,COOL)
    def u(p,t): k=t/.22;s.location=(0,0,1.0-.95*min(1,k)**2 if t<.30 else .05+1.6*ease((t-.30)/.4));s.location.x=0 if t<.3 else .9*ease((t-.3)/.4);hid(T,t<.24);hid(R_,True);camh(mix((.25,-1.9,2.1),(0,-1.5,1.9),ease(p)),(0,0,.05),26,t,.008+.05*math.exp(-abs(t-.22)*9))
    return u
def g_two():
    table3();A=[officer_((-.55,1.9,0),.12,(.20,.17,.09),(.20,.17,.09),0),officer_((.55,1.9,0),-.12,(.15,.18,.11),(.45,.04,.03),1)]
    def u(p,t): a=ease((t-1.35)/.15);[(c.pose(la=(.9,-.25),ra=(.9,-.25),le=1.6,re=1.6,head=(0,0,.32*sin((t-1.35)*13)*a),brow=-.3),c.idle(1.),c.mouth('open' if 1.5<t<1.9 else 'flat')) for c in A];camh(mix((.4,-2.4,1.7),(0,-1.9,1.7),ease(p)),(0,1.7,1.55),25,t,.010)
    return u
def bench(y=3.6,n=3,z=.8):
    box((0,y-.55,z/2+.35),(n*1.05+.6,.5,z+.7),OAK(),None,bev=.03);box((0,y-.55,z+.72),(n*1.05+.8,.62,.08),OAK(),None,bev=.02);return [judge_(((i-(n-1)/2)*1.05,y,z-.05),0,i) for i in range(n)]
def g_court():
    court();J=bench();e=emp((0,1.1,0));box((0,0,.62),(1.5,.7,.06),OAK(),e,bev=.02);box((0,0,.3),(1.2,.5,.6),OAK(),e);P=[paperp() for _ in range(9)];T=text('PROOF',(0,.6,1.55),.30,WE(),ext=.01)
    def u(p,t):
        for i,q in enumerate(P): a=ease((t-.70-.05*i)/.18);q.location=mix((0,1.1,3.0),(0,1.1,.66+.03*i),a);q.rotation_euler=(0,0,.25*sin(i*2.3));hid(q,a<=0)
        T.scale=(ease((t-.95)*7) or .001,)*3;[c.live(t+i) for i,c in enumerate(J)];camh(mix((1.0,-3.6,1.6),(0,-2.9,1.8),ease(p)),(0,2.2,1.72),24,t,.010)
    return u
def doors(y=1.6,dx=.85):
    W_((.02,.024,.04),.6);floor((.05,.06,.09),.25);box((0,y+.5,3),(16,.1,10),mat('szw',(.035,.045,.075),.9),None,bev=0);D=[]
    for d,c,s in((-1,(.05,.30,.60),'TRIAL'),(1,(.60,.05,.04),'NO TRIAL')): e=emp((d*dx,y,0));box((0,.1,1.15),(1.25,.10,2.3),OAK(),e,bev=.02);m=mat('dr%d'%(d>0),c,.4,emit=.25);box((0,.0,1.12),(1.05,.10,2.1),m,e,bev=.02);[box((0,-.06,z),(.80,.03,.80),m,e,bev=.03) for z in(.62,1.58)];sph((.40,-.10,1.08),.05,G(),e);D.append((e,text(s,(d*dx,y-.2,2.62),.27 if d<0 else .24,WE(),ext=.01)))
    light((-2,-3,4),(0,y,1.2),300,.4,(1,.9,.8));light((2.4,-2.2,3),(0,y,1.2),140,.4,COOL);return D
def h_choice():
    D=doors();Q=text('?',(0,1.0,3.25),.80,Y_(2),ext=.03)
    def u(p,t): [(setattr(T,'scale',(ease((t-x)*8) or .001,)*3),setattr(e.location,'z',.08*max(0,sin((t-x)*9))*(0<t-x<.35))) for (e,T),x in zip(D,(1.19,1.69))];Q.scale=(ease((t-2.4)*7) or .001,)*3;Q.rotation_euler=(pi/2,.2*sin(t*5),0);camh(mix((0,-3.9,1.5),(0,-3.2,1.6),ease(p)),(0,1.5,1.75),24,t,.010)
    return u
def i_nurem():
    """Germany in the 2020s' borders as a neutral map, pin on Nuremberg"""
    W_((.03,.035,.05),.6);box((0,0,-.16),(6,6,.06),mat('mapt',(.07,.09,.13),.8),None,bev=0);K=.0030;m=mat('gmap',(.50,.47,.40),.8);[geo.region(n,K,10.6,51.0,m,.08) for n in {s[0] for s in geo.GEO['states']}];x,y=(11.08-10.6)*111.32*cos(math.radians(51))*K,(49.45-51.0)*110.6*K;e=emp((x,y,0));cyl((0,0,.09),.006,.18,WE(),e,r2=.03,v=16);sph((0,0,.20),.055,RG(),e);R_=[tor((x,y,.008),.10,.007,RG()) for _ in range(3)];T=text('NUREMBERG',(x+.02,y,.34),.155,WE(),None,(.75,0,0),.006);L=text('LIKELY SCENARIO',(0,1.05,.35),.13,Y_(2),None,(.75,0,0),.005);light((-2.4,-2.6,4),(0,0,0),300,.5,(1,.88,.72));light((2.6,1,3),(0,0,0),120,.5,(.5,.65,1))
    def u(p,t): a=ease((t-.75)/.18);e.location=(x,y,.9*(1-a));hid(e,t<.72);[(setattr(o,'scale',(.4+1.6*((t*1.2+i/3)%1),)*2+(1,)),hid(o,t<.9)) for i,o in enumerate(R_)];T.scale=(ease((t-1.12)*7) or .001,)*3;L.scale=(ease((t-.1)*7) or .001,)*3;camh(mix((.3,-2.9,3.4),(.05,-2.1,2.4),ease(p)),mix((0,-.05,0),(.05,-.22,0),ease(p)),25,t,.006)
    return u
def pawn(loc,m,p=None): return lathe([(.17,0),(.18,.05),(.11,.12),(.08,.34),(.12,.42),(.06,.46)],m,p,20,loc=loc)
def dock22(y0=1.6):
    """anonymous grey figures in two rows"""
    P=[]
    for i in range(22): r=i//11;x=(i%11-5)*.40;m=mat('pw%d'%i,(.34,.34,.36),.7,emit=.02);e=emp((x,y0+.75*r,.55+.42*r));pawn((0,0,0),m,e);sph((0,0,.56),.135,m,e,seg=18);P.append((e,m))
    box((0,y0-.05,.25),(4.7,.62,.60),OAK(),None,bev=.02);box((0,y0+.75,.46),(4.7,.62,1.02),OAK(),None,bev=.02);return P
def j_dock():
    court(1.2);P=dock22();rail(.95,5.0,.80);G_=[soldier((d*2.25,3.35,.2),0,'flat',i) for i,d in enumerate((-1,1))];N=text('0',(0,1.9,2.55),.62,WE(),ext=.015)
    def u(p,t): n=max(1,min(22,int((t-.1)/1.75*22)));N.data.body=str(n);[hid(e,i>=n) for i,(e,_) in enumerate(P)];[(c.pose(la=(-.2,-.1),ra=(-.2,-.1),le=.9,re=.9),c.idle(1.)) for c in G_];camh(mix((-1.4,-3.8,1.6),(.6,-3.5,1.7),ease(p)),(0,1.7,1.45),24,t,.010)
    return u
def j_twelve():
    court(.8);P=dock22();rail(.95,5.0,.80);N=text('12',(0,1.9,2.55),.70,RG(),ext=.015);ix=[0,2,3,5,6,8,9,11,14,16,17,20]
    def u(p,t): k=ease((t-.12)/.25);[(ecol(m,mix((.34,.34,.36),(.55,.03,.02),k)),emis(m,.02+.25*k)) for i,(e,m) in enumerate(P) if i in ix];N.scale=(ease((t-.05)*7) or .001,)*3;camh(mix((.5,-3.4,1.7),(0,-2.9,1.75),ease(p)),(0,1.7,1.50),24,t,.008)
    return u
def k_chair():
    court(.10);rail(3.2,6,1.1);c=chair_();c.location=(0,1.2,0);cyl((0,1.2,.005),.95,.01,mat('crp',(.10,.05,.03),.9),v=48);L=light((0,.4,5.2),(0,1.2,0),0,.10,(1,.92,.78),'SPOT',.50);K=light((-2.2,-2,2.4),(0,1.2,.8),16,.3,(.5,.65,1))
    def u(p,t): L.data.energy=1500*ease((t-.05)/.12);camh(mix((1.1,-3.8,1.1),(.25,-2.2,1.35),ease(p)),(0,1.2,.98),25,t,.005)
    return u
def l_sit():
    """seen only from behind, small, between two guards"""
    court(.9);J=bench(4.0,3,.9);c=chair_();c.location=(0,.55,0);c.rotation_euler=(0,0,pi);g=mat('anon',(.17,.17,.18),.95,noise=14);b=emp((0,.62,0));lathe([(.02,.62),(.27,.64),(.30,.85),(.25,1.10),(.12,1.22)],g,b,24,sy=.8);sph((0,0,1.52),(.27,.27,.30),mat('anh',(.10,.09,.085),.9),b);[cap((d*.27,0,1.08),(d*.30,.20,.74),.07,g,b) for d in(-1,1)];G_=[soldier((d*1.25,.35,0),pi,'flat',i) for i,d in enumerate((-1,1))];X=[text(s,(0,-.3,2.75),.27,RG(),ext=.01) for s in('NO CROWD','NO MICROPHONE','NO UNIFORM')]
    def u(p,t): [(x.pose(la=(-.2,-.1),ra=(-.2,-.1),le=.9,re=.9),x.idle(1.)) for x in G_];[x.idle(1.) for x in J];b.rotation_euler=(.10,0,.03*sin(t));[hid(o,not a<=t<e_) for o,a,e_ in zip(X,(1.12,1.90,2.68),(1.90,2.68,9))];camh(mix((.8,-3.9,2.3),(0,-3.0,1.9),ease(p)),(0,1.5,1.45),25,t,.006)
    return u
def m_pages():
    court(.6);box((0,.9,.62),(2.8,1.2,.08),OAK(),None,bev=.02);r=random.Random(5);P=[]
    for i in range(48): q=paperp(None,i);k=i%3;P.append((q,(k-1)*.82,.86+r.uniform(-.05,.05),.67+.042*(i//3),r.uniform(-.18,.18),.05+i*.052))
    light((0,-1.5,3.2),(0,.9,.8),120,.3,(1,.9,.75))
    def u(p,t):
        for q,x,y,z,a,s in P: k=min(1,max(0,(t-s)/.32));q.location=(x+.5*(1-k)*sin(s*30),y-.3*(1-k),z+2.4*(1-k)**1.5);q.rotation_euler=((1-k)*2.2*sin(s*20),(1-k)*1.6*cos(s*17),a+(1-k)*2);hid(q,k<=0)
        camh(mix((.9,-2.4,1.5),(0,-1.9,1.75),ease(p)),(0,.9,.98),25,t,.006)
    return u
def n_candles():
    W_((.008,.010,.018),.5);floor((.03,.03,.045),.22);w=mat('cndl',(.80,.74,.62),.6,emit=.05);f=mat('flm',(1,.62,.18),.4,emit=12);r=random.Random(6);F=[]
    for i in range(15):
        for j in range(13): x=(j-6)*.44+r.uniform(-.10,.10);y=-.6+i*.60+r.uniform(-.1,.1);h=r.uniform(.10,.26);cyl((x,y,h/2),.045,h,w,v=10);F.append((sph((x,y,h+.05),(.020,.020,.046),f,seg=8),r.random()*6))
    T=text('6,000,000',(0,5.2,3.05),.66,WE(),ext=.012);T2=text('JEWISH PEOPLE MURDERED',(0,5.2,2.48),.225,WE(),ext=.006);T3=text('AND MILLIONS MORE',(0,5.2,2.05),.225,WE(),ext=.006);[light((x,y,.7),(x,y,0),10,.4,(1,.60,.25),'POINT') for x,y in((-1.4,.6),(1.4,.8),(-.8,3.),(1.1,3.4),(0,1.8),(0,5))]
    def u(p,t): [setattr(o,'scale',(.020,.020,.046+.009*sin(t*11+q))) for o,q in F];T.hide_render=t<.05;T2.hide_render=t<.35;T3.hide_render=t<1.65;camh(mix((0,-2.5,.9),(0,-3.1,1.9),p),(0,3,1.42),25,0,0)
    return u
def o_surv():
    court(.9);A=[civ(l,rz,k,'flat',True) for l,rz,k in(((-.92,1.5,0),.14,0),((0,1.25,0),0,1),((.92,1.5,0),-.14,2),((-.48,2.3,0),.06,3),((.50,2.3,0),-.06,4))];light((0,-2.4,2.2),(0,1.4,1.5),90,.4,(1,.88,.72))
    def u(p,t): [(c.pose(la=(.04,.05),ra=(.04,.05),head=(-.02,0,0)),c.idle(1. if not 1.2<t<1.32 else 0)) for c in A];camh(mix((.3,-2.6,1.45),(0,-1.75,1.55),p),(0,1.3,1.52),25,0,0)
    return u
def p_gavel():
    court(1.);J=bench(2.2,1,.8);J[0].head;h=emp((.62,1.55,1.62),None);e=emp((0,0,0),h);cyl((0,-.42,0),.11,.26,OAK(),e,(0,pi/2,0),bev=.02);cap((0,-.36,0),(0,.12,0),.028,OAK(),e);cyl((.62,1.18,1.58),.15,.05,OAK(),bev=.01);T=text('GUILTY',(0,1.0,2.92),.52,RG(),ext=.02);S=text('ALMOST CERTAINLY',(0,1.0,3.38),.19,WE(),ext=.006)
    def u(p,t): a=abs(sin((t-1.24)*9)) if 1.24-.175<t<1.94 else (.6 if t<1.24 else .0);e.rotation_euler=(-.75*a,0,0);J[0].pose(la=(1.0,.1),ra=(1.35,-.05),le=.6,re=.6,brow=-.15);J[0].live(t);J[0].talk(t) if .05<t<1.75 else J[0].mouth('flat');T.scale=(ease((t-1.24)*8) or .001,)*3;S.scale=(ease((t-.55)*7) or .001,)*3;camh(mix((.5,-2.7,1.9),(.1,-2.2,2.1),ease(p)),(.05,1.6,2.25),25,t,.008+.05*math.exp(-abs(t-1.26)*9))
    return u
# ================================================================ MINDS
def rubble():
    W_((.16,.19,.25),.8,(.62,.58,.54));floor((.17,.155,.14),.95);r=random.Random(8);m=mat('ruin2',(.33,.28,.24),.95,noise=5);w=mat('rw',(.03,.03,.035),.9);L=[];F=[]
    for i in range(12):
        x=-7+1.25*i
        for j in range(3): hh=r.uniform(1.4,4.2);L.append((x+.42*j,6.5+r.uniform(0,2),hh/2,.42,.6,hh));[F.append((x+.42*j,6.1,.7+.9*k,.20,.5,.40)) for k in range(int(hh/1.))]
    bxs(L,m);[sph((r.uniform(-5,5),r.uniform(3.6,5.5),0),(r.uniform(.3,.8),.4,r.uniform(.15,.45)),m,seg=10) for _ in range(16)];light((-4,-5,6),(0,1,1),950,.8,(1,.90,.78));light((4,-2,4),(0,1,1),200,1,(.6,.7,1))
def q_people():
    rubble();A=[civ(l,rz,k) for l,rz,k in(((-1.05,1.,0),.15,0),((0,.6,0),0,3),((1.05,1.,0),-.15,2),((-.55,2.1,0),0,1),((.6,2.1,0),0,4))];Q=[text('?',(c.root.location.x,c.root.location.y-.1,2.35),.32,Y_(2),ext=.02) for c in A]
    def u(p,t): [(c.pose(la=(.1,.08),ra=(.1,.08),head=(.05,0,.25*sin(t*1.8+i*1.4)),look=(.6*sin(t*2+i),0),brow=.15),c.idle(1.)) for i,c in enumerate(A)];[setattr(o,'scale',(ease((t-.75-.1*i)*7) or .001,)*3) for i,o in enumerate(Q)];camh(mix((-.7,-3.2,1.5),(.3,-2.8,1.6),ease(p)),(0,1,1.52),25,t,.010)
    return u
def r_poll():
    rubble();a=officer_((-.62,.7,0),.75,(.20,.17,.09),(.20,.17,.09),0);b=civ((.62,.7,0),-.75,2);k=emp((0,-.20,-.36),a.elb[0],(-1.1,0,0));box((0,0,0),(.34,.46,.02),OAK(),k,bev=.01);box((0,-.02,.014),(.29,.38,.006),WHT(),k,bev=0);T=text('1947',(0,.3,2.62),.52,WE(),ext=.015);S=text('AMERICAN ZONE',(0,.3,2.28),.17,WE(),ext=.006)
    def u(p,t): a.pose(la=(1.15,-.1),le=.8,ra=(1.0+.12*sin(t*12),-.35),re=1.1,head=(.10,0,0),look=(0,-.3));a.live(t);a.talk(t) if t<4. else a.mouth('flat');b.pose(la=(.1,.08),ra=(.1,.08),brow=.05,head=(0,.05*sin(t*2),0));b.live(t);T.scale=(ease((t-.12)*7) or .001,)*3;S.scale=(ease((t-1.95)*7) or .001,)*3;camh(mix((.6,-3.0,1.5),(-.1,-2.5,1.65),ease(p)),(0,.7,1.62),25,t,.010)
    return u
def s_bar():
    """100 pawns, 55 of them light up"""
    W_((.012,.014,.024),.5);floor((.035,.04,.06),.3);box((0,7,3),(20,.1,12),mat('szw',(.035,.045,.075),.9),None,bev=0);g=mat('pg',(.32,.34,.40),.6);h=mat('ph',(.75,.08,.04),.5,emit=.8);P=[]
    for i in range(100): x=(i%10-4.5)*.34;y=.2+(i//10)*.48;e=emp((x,y,0));pawn((0,0,0),g,e);sph((0,0,.56),.13,g,e,seg=14);f=emp((x,y,0));pawn((0,0,0),h,f);sph((0,0,.56),.13,h,f,seg=14);P.append((e,f,i))
    T=text('55%',(0,5.2,3.15),1.0,RG(),ext=.03);S=text('SURVEY, AUGUST 1947',(0,5.2,2.55),.24,WE(),ext=.006);light((-3,-4,6),(0,2,.3),520,.6,(1,.9,.8));light((3,1,5),(0,2,.3),220,.6,COOL)
    def u(p,t): n=int(55*ease((t-.02)/.85));[(hid(e,i<n),hid(f,i>=n)) for e,f,i in P];T.scale=(ease((t-.35)*7) or .001,)*3;S.scale=(ease((t-.5)*7) or .001,)*3;camh(mix((.7,-3.6,2.6),(0,-3.2,2.9),ease(p)),(0,2.4,1.35),24,t,.008)
    return u
def t_eyes():
    rubble();c=civ((0,.6,0),0,0);b=emp((0,0,0),c.head);tor((0,.0,.40),.37,.075,mat('bld',(.10,.10,.12),.9),b).scale=(1,1,1.5);light((.8,-2.,2.),(0,.6,1.6),50,.2,(1,.9,.75))
    def u(p,t): a=ease((t-.75)/.35);b.location=(0,-.03*a,.42*a);b.rotation_euler=(-.25*a,0,0);c.pose(la=(2.25,-.12),ra=(2.25,-.12),le=1.35,re=1.35,head=(.02,0,0),brow=.35*a,browz=.05*a);c.idle(1.);c.wide(1+.2*a);c.mouth('open' if a>.8 else 'flat');camh(mix((.15,-1.9,1.6),(0,-1.4,1.62),ease(p)),(0,.5,1.62),27,t,.006)
    return u
def u_stage():
    W_((.008,.008,.012),.4);box((0,2.2,.25),(6,3.4,.5),OAK(),None,bev=.03);cu=mat('curt',(.30,.012,.02),.85);[cyl((-3+.30*i,3.6,3.),.17,5.2,cu,v=14) for i in range(21)];m=emp((0,1.5,.5));cyl((0,0,.02),.20,.04,DST(),m);cyl((0,0,.62),.018,1.2,STEEL(),m,v=10);sph((0,-.04,1.28),(.07,.07,.10),DST(),m);L=light((0,-1.4,6.2),(0,1.5,.5),0,.08,(1,.94,.82),'SPOT',.42);light((-3,-3,3),(0,2,1),22,.5,(.5,.6,1));X=text('?',(0,1.9,2.75),.80,RG(),ext=.03)
    def u(p,t): L.data.energy=2600*ease((t-.35)/.12);X.scale=(ease((t-1.25)*6) or .001,)*3;camh(mix((.9,-3.7,1.1),(0,-3.0,1.4),ease(p)),(0,1.8,1.72),24,t,.006)
    return u
def v_empty():
    court(.10);rail(3.2,6,1.1);c=chair_();c.location=(0,1.2,0);cyl((0,1.2,.005),.95,.01,mat('crp',(.10,.05,.03),.9),v=48);L=light((0,.4,5.2),(0,1.2,0),1500,.10,(1,.92,.78),'SPOT',.50);light((-2.2,-2,2.4),(0,1.2,.8),12,.3,(.5,.65,1));r=random.Random(4);D=[(sph((0,0,0),.008,WE(),seg=6),r.uniform(-.7,.7),r.uniform(.3,1.8),r.uniform(.3,2.8)) for _ in range(26)]
    def u(p,t): L.data.energy=1500*(1-ease((t-2.62)/.10));[setattr(o,'location',(x+.05*sin(t+z*5),y,z-.05*t)) for o,x,y,z in D];camh(mix((0,-2.0,1.3),(0,-3.6,1.75),p),(0,1.2,.98),25,0,0)
    return u
def w_end():
    D=doors(2.2,1.18);c=judge_((0,.25,0),0,2);light((0,-2.4,2.4),(0,.2,1.4),70,.3,WARM)
    def u(p,t): sp=t<.85 or .92<t<1.28 or 1.42<t<1.95;k=-ease((t-.92)/.15)*(1-ease((t-1.32)/.12))+ease((t-1.44)/.15)*(1-ease((t-2.0)/.2));s=ease((t-2.1)/.25);c.pose(la=(.3+1.2*max(0,-k)+.4*s,.35),ra=(.3+1.2*max(0,k)+.4*s,.35),le=.3+1.2*s,re=.3+1.2*s,head=(0,.08*s,.45*k),brow=.2);c.live(t);c.talk(t*1.1) if sp else c.mouth('flat');[setattr(T,'scale',(ease((t-x)*8) or .001,)*3) for (e,T),x in zip(D,(.92,1.44))];camh(mix((0,-3.7,1.5),(0,-3.2,1.55),ease(p)),(0,.8,1.72),24,t,.010)
    return u
CUTS=[(0,a_catch,'cut'),(1.92,b_globe,'zoom'),(3.46,b_city,'flash'),(4.58,b_bunker,'cut'),(7.12,c_lab,'whip'),(11.56,d_globe,'whip'),(15.24,e_what,'black'),(19.04,f_three,'cut'),(20.32,f_church,'cut'),(23.44,f_stamp,'cut'),(25.42,g_two,'cut'),(27.52,g_court,'cut'),(29.30,h_choice,'whip'),(33.30,i_nurem,'cut'),(35.56,j_dock,'cut'),(39.42,j_twelve,'cut'),(41.22,k_chair,'black'),(43.60,l_sit,'cut'),(47.58,m_pages,'cut'),(50.56,n_candles,'black'),(54.50,o_surv,'cut'),(56.82,p_gavel,'cut'),(59.10,q_people,'cut'),(62.85,r_poll,'cut'),(67.85,s_bar,'cut'),(71.30,t_eyes,'cut'),(73.30,u_stage,'black'),(76.04,v_empty,'black'),(79.32,w_end,'whip')]
END=83.8
