"""Episode 12: what if a dictator like Stalin were alive today (thought experiment, real history). Serious. The dictator is never shown."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
import geo
from shots import tree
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
CON=lambda:mat('cnc',(.36,.35,.33),.9,noise=6);STN=lambda:mat('stn',(.62,.58,.50),.8,noise=5)
def pops(t,x,f=7): return ease((t-x)*f) or .001
def desk_():
    W_((.008,.009,.013),.4);box((0,.4,-.05),(5,4,.1),OAK(),None,bev=0);light((-.9,.5,2.4),(0,.1,0),95,.12,(1,.82,.55),'SPOT',1.1);light((1.6,-1.8,1.6),(0,0,0),22,.4,(.5,.65,1))
def gate(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=STN();bxs([(0,0,2.62,6.2,1.1,.5),(0,0,3.05,5.8,1.,.4),(0,0,3.45,2.6,.9,.45),(0,0,.06,6.4,1.3,.12)]+[(-2.7+1.08*i,0,1.25,.34,.9,2.4) for i in range(6)],m,e);bz=mat('brz',(.14,.36,.28),.5,.4);[(sph((-.55+.37*i,-.1,4.0),(.12,.24,.18),bz,e,seg=12),cap((-.55+.37*i,-.28,4.08),(-.55+.37*i,-.40,4.32),.06,bz,e)) for i in range(4)];cap((0,.2,3.9),(0,.2,4.6),.10,bz,e);return e
def domeb(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('dmw',(.66,.64,.60),.7);g=mat('dmg',(.26,.42,.37),.5);box((0,0,.55),(3.2,3.2,1.1),m,e,bev=.02);cyl((0,0,1.2),1.45,.30,m,e,v=48);o=sph((0,0,1.30),(1.38,1.38,1.25),g,e,seg=48);cyl((0,0,2.62),.20,.24,m,e,v=20);bxs([(-1.4+.2*i,-1.64,.55,.07,.08,1.0) for i in range(15)],m,e);return e
def kid(loc,rz=0,k=0,mood='flat',scale=.74): c=civ(loc,rz,k*2,mood);c.root.scale=(scale,)*3;return c
def teen(loc,rz=0,k=0,mood='flat'):
    m=mat('hd%d'%k,[(.10,.32,.62),(.75,.22,.12),(.16,.45,.26)][k%3],.85,noise=18);c=Char(loc,rz,'plain',mood,.95,suit=m);H=c.head;h=mat('th%d'%k,[(.10,.045,.02),(.03,.02,.015),(.45,.25,.08)][k%3],.6);hair(H,h,1 if k!=1 else -1);tor((0,.05,1.16),.20,.07,m,c.body);tor((0,0,.62),.28,.02,m,c.body)
    if k==1: sph((0,.12,.22),(.40,.28,.42),h,H)
    return c
def phone(p,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,0),(.24,.025,.46),BLK(),e,bev=.02);box((0,-.014,0),(.21,.004,.41),mat('scr',(.35,.55,.9),.2,emit=1.2),e,bev=0);return e
def stone_field(n=9,d=9,step=1.1): 
    m=mat('grs',(.46,.46,.48),.9);L=[]
    for j in range(d):
        for i in range(-n,n+1): L.append(((i+.5*(j%2))*step,1.+j*1.35,.32,.42,.12,.64+.12*((i*3+j)%3)/2))
    bxs(L,m)
def mist(): W_((.16,.18,.21),1.,(.40,.40,.42))

def wroom():
    W_((.012,.014,.02),.5);floor((.13,.08,.045),.8);box((0,3.0,2.),(9,.1,4.4),mat('wrw',(.23,.19,.14),.95,noise=5),None,bev=0);box((1.0,2.93,1.9),(.9,.04,1.0),mat('wng',(.16,.24,.38),.3,emit=.5),None,bev=0);bxs([(1.0,2.9,1.9,.05,.05,1.),(1.0,2.9,1.9,.9,.05,.05)],OAK())
def door_(x=0,y=2.4,col=(.30,.14,.06)):
    """hinged door in a wall, returns pivot (hinge left)"""
    d=emp((x-.55,y,0));m=mat('dr1',col,.55,noise=4);box((.55,0,1.15),(1.08,.08,2.28),m,d,bev=.02);[box((.55,-.045,z),(.78,.02,.86),mat('dr2',tuple(c*.72 for c in col),.55,noise=4),d,bev=.02) for z in(.62,1.68)];sph((.98,-.10,1.08),.05,G(),d,seg=14);return d
def hall_(warm=False):
    W_((.010,.012,.02),.5) if not warm else W_((.10,.09,.08),.6);floor((.16,.09,.05),.45);w=mat('hw%d'%warm,(.20,.22,.28) if not warm else (.78,.62,.42),.9);box((-2.3,2.5,2.4),(3.44,.12,4.8),w,None,bev=0);box((2.3,2.5,2.4),(3.44,.12,4.8),w,None,bev=0);box((0,2.52,3.6),(1.3,.12,2.5),w,None,bev=0);bxs([(-.62,2.42,1.17,.09,.10,2.36),(.62,2.42,1.17,.09,.10,2.36),(0,2.42,2.36,1.33,.10,.09)],OAK())
def officer2(loc,rz=0,k=0,mood='flat'): return officer_(loc,rz,(.13,.15,.10),(.10,.11,.08),k,mood)
def throne(k=1.):
    e=emp();e.scale=(k,)*3;m=mat('thr',(.030,.030,.036),.45);r=mat('thr2',(.20,.02,.02),.7);box((0,0,.55),(1.0,.9,.18),r,e,bev=.05);box((0,.42,1.5),(1.05,.16,2.1),m,e,bev=.05);box((0,.33,1.5),(.80,.05,1.7),r,e,bev=.04);[(box((d*.52,0,.80),(.14,.9,.14),m,e,bev=.04),box((d*.45,0,.28),(.14,.8,.56),m,e,bev=.03)) for d in(-1,1)];return e
def eye_(p,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;sph((0,0,0),(.50,.05,.29),mat('eyw',(.92,.92,.95),.3,emit=.7),e,seg=32);i=emp((0,0,0),e);sph((0,-.045,0),(.21,.03,.21),mat('eyi',(.75,.05,.03),.3,emit=1.2),i,seg=28);sph((0,-.075,0),(.10,.02,.10),BLK(),i,seg=20);return e,i
def screens(nx=5,nz=4,y=3.2,z0=.9,w=.92,h=.62):
    S_=[];F=[]
    for j in range(nz):
        for i in range(nx): x=(i-(nx-1)/2)*(w+.08);z=z0+j*(h+.08);F.append((x,y+.05,z,w,.08,h));S_.append((box((x,y,z),(w-.08,.02,h-.08),mat('sc%d'%((i*3+j)%4),[(.10,.30,.50),(.14,.38,.42),(.10,.22,.46),(.18,.32,.55)][(i*3+j)%4],.3,emit=.8),None,bev=0),x,z))
    bxs(F,BLK());return S_
def bust(p,x,z,k=1.,col=(.70,.85,.95),y=-.02): m=mat('bst%d'%int(col[0]*99),col,.4,emit=.9);e=emp((x,y,z),p);e.scale=(k,)*3;sph((0,0,.06),(.09,.015,.11),m,e,seg=16);sph((0,0,-.13),(.17,.015,.10),m,e,seg=16);return e
def bigphone(w=1.3,h=2.4,col=(.05,.09,.18)):
    f=emp((0,.4,1.55));box((0,0,0),(w,.10,h),BLK(),f,bev=.08);box((0,-.055,0),(w-.12,.01,h-.16),mat('bps',col,.3,emit=.6),f,bev=0);return f
def camlens(p): m=DST();box((0,.10,0),(.20,.36,.20),m,p,bev=.02);cyl((0,-.12,0),.075,.12,m,p,(pi/2,0,0),v=24);cyl((0,-.185,0),.055,.01,mat('lred',(1,.08,.04),.2,emit=2.5),p,(pi/2,0,0),v=20)
# ================================================================ HOOK
def a_post():
    """giant phone, thumb hits POST"""
    W_((.02,.03,.06),.7);f=bigphone();text('MY JOKE',(0,-.07,.62),.21,WE(),f,ext=.003);[box((-.0-.05*i,-.07,.32-.16*i),(.92-.1*i,.006,.06),mat('ln2',(.45,.60,.85),.4,emit=.7),f,bev=0) for i in range(3)];sph((0,-.08,-.32),(.20,.02,.20),mat('smy',(1,.78,.10),.4,emit=.8),f,seg=28);[sph((d*.07,-.10,-.27),(.025,.012,.035),BLK(),f,seg=10) for d in(-1,1)];tube([(.10*sin(a),-.105,-.33-.075*cos(a)) for a in[-1.1+.22*i for i in range(11)]],.013,BLK(),f);b=emp((0,-.09,-.84),f);box((0,0,0),(.80,.07,.27),mat('pst',(.10,.45,.95),.3,emit=1.),b,bev=.04);text('POST',(0,-.045,0),.17,WE(2),b,ext=.003);th=emp((0,-.6,.4));cap((0,0,0),(.35,-.6,-.75),.15,SK(),th);light((-1.6,-2.6,3.2),(0,.4,1.4),150,.4,WARM);light((2,-1.6,2.2),(0,.4,1.4),90,.4,COOL)
    def u(p,t): q=1-abs(t-.38)/.30;q=max(0,q);th.location=(.12+.25*(1-q),-.02-.55*(1-q),.72-.35*(1-q));b.scale=(1,1-.4*(q>.8),1);f.rotation_euler=(0,0,.08*sin(t*2));f.location.z=1.55+(4.2*max(0,t-.72)**2*4);camh(mix((.3,-2.6,1.4),(0,-3.1,1.5),ease(p)),(0,.4,1.45),26,t,.01+.05*math.exp(-abs(t-.38)*12))
    return u
def a_clock():
    W_((.01,.012,.02),.5);box((0,.5,1.5),(9,.1,9),mat('hw0',(.20,.22,.28),.9),None,bev=0);c=emp((0,.36,1.6));cyl((0,0,0),.72,.10,WHT(),c,(pi/2,0,0),v=56);tor((0,-.05,0),.72,.06,DST(),c,(pi/2,0,0));bxs([(.58*sin(a),-.06,.58*cos(a),.05,.02,.05) for a in[i*pi/6 for i in range(12)]],BLK(),c);H=emp((0,-.08,0),c);M=emp((0,-.10,0),c);box((0,0,.17),(.06,.02,.36),BLK(),H,bev=0);box((0,0,.26),(.035,.02,.54),RED(),M,bev=0);light((-1.6,-2.2,3),(0,.4,1.6),130,.3,WARM);light((1.8,-2,1),(0,.4,1.6),40,.3,COOL)
    def u(p,t): k=ease(t/.85);M.rotation_euler=(0,18.85*k,0);H.rotation_euler=(0,1.0+1.571*k,0);camh(mix((.4,-2.0,1.5),(0,-1.7,1.6),p),(0,.4,1.6),27,t,.012)
    return u
def a_knock():
    """night: heavy knocks, light and boots behind the door"""
    hall_();d=door_();K=light((0,4.2,1.0),(0,0,.1),700,.5,(1,.86,.62));box((0,2.46,.0),(1.05,.3,.05),mat('gap',(1,.85,.6),.4,emit=5),None,bev=0);[box((x,2.40,.03),(.20,.30,.07),BLK()) for x in(-.22,.24)];c=teen((.75,.2,0),pi-.5,0);light((-2.4,-1.5,3),(0,2,1.2),130,.5,(.5,.62,1));light((2.4,.5,2.2),(0,2.4,1.2),60,.5,COOL)
    def u(p,t):
        s=sum(math.exp(-abs(t-x)*26) for x in(.34,.62,.90));d.rotation_euler=(0,0,.035*s);d.location.y=2.4-.03*s;c.pose(la=(.5,.2),ra=(.5,.2),le=.9,re=.9,lean=-.12*ease((t-.34)/.1));camh(mix((-.45,-2.0,1.5),(-.2,-.7,1.35),ease(p)),(.0,2.4,1.25),24,t,.006+.05*s)
    return u
def b_throne():
    """an empty throne turns in front of a wall of screens"""
    W_((.008,.009,.014),.5);floor((.05,.05,.065),.2);S_=screens(7,6,3.4,.7);T=throne(1.15);T.location=(0,1.3,0);E=[bust(None,x,z,1.3,y=3.36) for o,x,z in S_[::3]];light((0,2.6,3.6),(0,1.2,.8),200,.4,(.6,.75,1));light((-2.2,-2.4,3.2),(0,1.2,1),230,.4,(1,.45,.30));X=text('?',(0,.75,3.05),.62,RG(),ext=.02)
    def u(p,t): T.rotation_euler=(0,0,pi*(1-ease((t-.1)/1.2)));X.scale=(pops(t,1.35),)*3;[setattr(o,'hide_render',(int(t*9)+i*7)%23==0) for i,(o,x,z) in enumerate(S_)];camh(mix((.7,-3.6,1.0),(0,-3.2,1.3),ease(p)),(0,1.5,1.6),24,t,.008)
    return u
def b_exp():
    desk_();q=[];S_=[('SCENARIO',-.0,.50,(.05,.22,.55),.10),('REAL HISTORY',.0,-.34,(.55,.02,.015),1.55)]
    e=paperp(None,1);e.scale=(1.7,)*3;e.location=(0,.05,.012)
    for s,x,y,c,at in S_: g=emp((x,y,.03));m=mat('st_'+s[:3],c,.7);box((0,0,.0),(.92 if len(s)>8 else .8,.24,.004),m,g,bev=0);box((0,0,.002),(.88 if len(s)>8 else .76,.20,.005),PAP(),g,bev=0);text(s,(0,0,.008),.108,m,g,(0,0,0),.001);g.rotation_euler=(0,0,.12 if y>0 else -.09);q.append((g,at))
    b=emp((0,0,5));cyl((0,0,.10),.30,.10,OAK(),b).scale=(1.5,.6,1);cyl((0,0,.30),.07,.4,OAK(),b);sph((0,0,.55),.13,OAK(),b)
    def u(p,t):
        for i,(g,at) in enumerate(q): g.scale=(1,1,1) if t>at else (.001,)*3
        i=0 if t<.85 else 1;g,at=q[i];d=t-at;b.location=(g.location.x,g.location.y,.03+min(2.,max(0,abs(d)*7-.15)));camh(mix((.2,-1.7,2.0),(0,-1.4,1.8),ease(p)),(0,.08,.05),28,t,.004+.04*math.exp(-abs(d)*12))
    return u
# ================================================================ THEN / NOW
def c_joke():
    wroom();box((0,.55,.74),(1.5,.8,.07),OAK(),None,bev=.02);box((0,.55,.36),(.12,.12,.72),OAK());A=[civ((-.58,.95,0),.55,0,'open'),civ((.58,.95,0),-.55,1,'grin')];[lathe([(.04,0),(.05,.10)],mat('cup',(.7,.68,.62),.4),emp((x,.45,.78)),20) for x in(-.3,.3)];light((0,.3,2.7),(0,.7,.9),130,.15,(1,.76,.44));light((2,-1.8,2.4),(0,.8,1),60,.5,COOL);E=emp((-.05,2.92,2.35));sph((0,0,0),(.17,.05,.24),SK(),E);tor((0,-.05,0),.10,.03,mat('ern',(.62,.34,.24),.7),E,(pi/2,0,0)).scale=(1,1.35,1)
    def u(p,t): A[0].pose(la=(1.2,.2),le=.9+.3*sin(t*8),ra=(.5,.1),head=(.05,0,-.1),brow=.2);A[0].talk(t);A[1].pose(la=(.7,0),ra=(.7,0),le=.9,re=.9,head=(-.12+.08*sin(t*14),0,0));A[1].idle(t);E.scale=(pops(t,.95,5)*(1+.05*sin(t*12)),)*3;q=ease((t-1.2)/.8);camh(mix((.3,-2.2,1.7),(-.15,-1.5,1.75),q),mix((0,.8,1.35),(-.18,2.,1.98),q),25,t,.007)
    return u
def camp(n=1):
    W_((.10,.12,.16),1.,(.30,.32,.36));floor((.66,.68,.72),.95);w=mat('brr',(.20,.14,.09),.95,noise=6);s_=mat('snr',(.74,.76,.80),.95)
    for j in range(n):
        for x in((-2.3,2.3) if n==1 else(-6.9,-2.3,2.3,6.9)): y=5+j*3.4;box((x,y,.75),(3.4,1.6,1.5),w,None,bev=.02);[box((x,y+d*.45,1.72),(3.7,1.05,.10),s_,None,bev=.01,rot=(-d*.45,0,0)) for d in(-1,1)];bxs([(x+.8*i,y-.82,.85,.4,.03,.4) for i in(-1,0,1)],mat('dwn',(.55,.42,.20),.4,emit=.5))
    L=[(-4+.8*i,2.6,.95,.07,.07,1.9) for i in range(11)];bxs(L,OAK());bxs([(0,2.6,.3+.32*i,8.4,.012,.012) for i in range(5)],STEEL())
def snow(n=70):
    r=random.Random(3);S_=[(sph((0,0,-9),.022,WHT(),seg=6),r.uniform(-2.6,2.6),r.uniform(-1.5,5),r.random()) for _ in range(n)]
    return lambda t:[setattr(o,'location',(x+.2*sin(t*2+f*6)+.4*((t*.5+f)%1),y,3.8-((t*.5+f)%1)*3.8)) for o,x,y,f in S_]
def c_camp():
    camp();N=snow();T_=emp((3.1,6.8,0));[cap((a*.5,b*.5,0),(a*.35,b*.35,3.),.05,OAK(),T_) for a in(-1,1) for b in(-1,1)];box((0,0,3.35),(1.2,1.2,.8),OAK(),T_);A=[civ((-.75+.5*i,3.3+.1*(i%2),0),0,i) for i in range(4)];light((-4,-4,6),(0,3,1),620,1.4,(.75,.85,1));K=light((3.1,6.2,3.4),(0,2,0),500,.2,(1,.92,.75),'SPOT',.35)
    def u(p,t): N(t);[c.pose(la=(.8,-.3),ra=(.8,-.3),le=1.3,re=1.3,head=(.25,0,.05*sin(t+i))) for i,c in enumerate(A)];aim(K,(1.6*sin(t*1.2),2.2,0));camh(mix((.5,-2.6,1.3),(0,-1.9,1.35),ease(p)),(0,3,1.3),25,t,.008)
    return u
def d_snitch():
    hall_();door_();c=civ((-.62,1.75,0),pi-.35,2);x=civ((-.0,0,-9),0,1);light((-2.4,-1.5,3),(0,2,1.2),230,.5,WARM);light((2.4,.5,2.2),(0,2.2,1.2),90,.5,COOL);X=text('!',(.1,1.5,2.55),.42,RG(),ext=.02)
    def u(p,t): c.pose(la=(1.4,.1),ra=(1.7,.1),le=1.1,re=1.2,lean=.16,head=(0,0,-1.0 if t<1.1 else 1.9*ease((t-1.1)/.15)-1.));c.idle(1.);X.scale=(pops(t,1.2),)*3;camh(mix((.5,-1.9,1.5),(.1,-1.2,1.55),ease(p)),(-.2,2,1.4),25,t,.007)
    return u
def d_phone():
    W_((.02,.03,.06),.7);floor((.05,.05,.08),.3);f=bigphone(col=(.03,.035,.06));e,i=eye_(f,1.05);e.location=(0,-.08,.25);R_=[tor((0,-.07,.25),.6,.012,RG(),f,(pi/2,0,0)) for _ in range(2)];light((-1.8,-2.6,3.2),(0,.4,1.4),190,.4,WARM);light((2.2,-1.6,2.2),(0,.4,1.4),110,.4,COOL)
    def u(p,t): k=pops(t,.10,9);b=.08 if 1.25<t<1.33 else 1;e.scale=(1.05*k,1.05*k,1.05*k*b);i.location=(.17*(1 if t<.55 else -1 if t<.95 else 0),0,0);f.rotation_euler=(0,0,.14*(1 if t<.55 else -1 if t<.95 else 0));[setattr(o,'scale',(.4+((t*1.2+j*.5)%1)*.45,)*3) for j,o in enumerate(R_)];camh(mix((.3,-3.4,1.5),(0,-2.9,1.55),ease(p)),(0,.4,1.55),26,t,.006)
    return u
def d_loc():
    desk_();box((0,.2,.004),(3,3,.01),mat('ctm',(.60,.66,.60),.9),None,bev=0);bxs([(-1.2+.4*i,.2,.012,.07,3,.006) for i in range(7)]+[(0,-1.1+.42*i,.0145,3,.07,.006) for i in range(7)],WHT());q=emp((.0,.13,0));sph((0,0,.46),.15,RG(),q);cyl((0,0,.20),.012,.40,RG(),q,r2=.12);sph((0,-.10,.48),.05,WHT(),q);R_=tor((0,.13,.02),.2,.01,RG());light((0,-1.4,2),(0,0,0),45,.4,(1,1,1))
    def u(p,t): z=1.6*(1-min(1,t/.16))**2;q.location.z=z;R_.scale=(.3+2.2*((t*1.6)%1),)*3;camh(mix((.4,-1.6,1.1),(0,-1.3,1.05),ease(p)),(0,.1,.2),27,t,.006+.05*math.exp(-abs(t-.17)*10))
    return u
def d_chat():
    W_((.02,.03,.06),.7);B=[]
    for j,(x,z,w,s,c) in enumerate(((-.22,2.15,1.0,'LOL',(.20,.24,.32)),(.22,1.78,1.0,'DELETE IT',(.10,.40,.85)),(-.22,1.41,1.0,'TOO LATE',(.70,.07,.04)))): e=emp((x,.2,z));box((0,.03,0),(w,.05,.29),mat('cb%d'%j,c,.4,emit=.5),e,bev=.02);text(s,(0,-.01,0),.15,WE(),e,ext=.003);B.append(e)
    light((-1.6,-2.2,3),(0,.2,1.7),120,.3,WARM)
    def u(p,t): [setattr(e,'scale',(pops(t,-.05+.16*i,9),)*3) for i,e in enumerate(B)];camh(mix((.2,-2.6,1.8),(0,-2.3,1.78),p),(0,.2,1.78),27,t,.008)
    return u
def d_face():
    W_((.16,.18,.24),.9,(.36,.36,.42));floor((.22,.22,.25),.7);A=[(teen if i%2==0 else civ)(((i-2)*.62,1.4+.55*(i%2),0),0,i) for i in range(5)];B=[]
    for c,k in zip(A,range(5)): e=emp((c.root.location.x,c.root.location.y-.55,1.50));[box((d*.33,0,0),(.022,.02,.72),RG() if k==2 else GG(),e,bev=0) for d in(-1,1)];[box((0,0,d*.35),(.68,.02,.022),RG() if k==2 else GG(),e,bev=0) for d in(-1,1)];B.append(e)
    C_=[emp((x,.6,2.95)) for x in(-.75,.75)];[camlens(q) for q in C_];[cyl((q.location.x,.7,3.4),.03,.9,DST()) for q in C_];light((-3,-3,4.5),(0,1.5,1.2),480,.7,(1,.92,.8))
    def u(p,t): [setattr(e,'scale',(pops(t,.04+.10*i,9),)*3) for i,e in enumerate(B)];[(c.pose(head=(0,0,.15*sin(t*2+i)),look=(0,.6)),c.idle(t+i)) for i,c in enumerate(A)];[setattr(q,'rotation_euler',(.45,0,.5*sin(t*2.4+i*2))) for i,q in enumerate(C_)];camh(mix((.4,-3.0,1.9),(0,-2.6,2.0),ease(p)),(0,1.5,1.85),25,t,.008)
    return u
def d_search():
    W_((.008,.009,.014),.5);floor((.05,.05,.065),.2);S_=screens(7,6,3.4,.7);T=throne(1.1);T.location=(0,1.5,0);T.rotation_euler=(0,0,pi);F=emp((0,.35,2.05));box((0,.03,0),(1.75,.05,.27),WE(.9),F,bev=.03);t_=text('YOUR NAME',(-.12,-.01,0),.15,BLK(),F,ext=.002);tor((.72,-.01,.01),.05,.014,BLK(),F,(pi/2,0,0));cap((.755,-.01,-.03),(.80,-.01,-.075),.014,BLK(),F);R_=[emp((x,.36,1.62-.30*j)) for j,x in enumerate((0,0,0))];[(box((0,.03,0),(1.6,.04,.24),mat('rs',(.07,.13,.25),.4,emit=.5),e,bev=.02),text(s,(0,0,0),.12,WE(),e,ext=.002)) for e,s in zip(R_,('WHERE YOU ARE','WHO YOU KNOW','WHAT YOU THINK'))];light((-2.2,-2.4,3.2),(0,1.2,1),200,.4,(1,.45,.30))
    def u(p,t): t_.data.body='YOUR NAME'[:max(1,int(t*22))];[setattr(e,'scale',(pops(t,.70+.22*i,8),)*3) for i,e in enumerate(R_)];camh(mix((.4,-3.2,1.7),(0,-2.8,1.75),ease(p)),(0,1.,1.72),25,t,.007)
    return u
def photo_(p=None,gap=False,n=4):
    """old photo with four faceless men by a canal; returns (root, third man)"""
    e=emp((0,0,0),p);box((0,.02,0),(2.3,.03,1.75),mat('phf',(.80,.76,.66),.8),e,bev=.01);box((0,0,.03),(2.1,.01,1.5),mat('phs',(.50,.47,.40),.9),e,bev=0);box((0,-.008,-.52),(2.1,.01,.40),mat('phw',(.34,.32,.28),.9),e,bev=0);bxs([(-.8+.32*(i%6)+.1*(i//6),-.016,-.44-.08*(i//6),.18,.004,.012) for i in range(18)],mat('phl',(.46,.44,.38),.9),e);M=[]
    for i in range(n): q=emp((-.72+.48*i,-.02,-.15),e);m=mat('phm%d'%(i%2),[(.13,.12,.10),(.18,.165,.14)][i%2],.9);s=mat('phk',(.62,.57,.48),.9);sph((0,0,.04),(.17,.02,.13),m,q,seg=20);box((0,0,-.20),(.30,.03,.44),m,q,bev=.012);box((0,-.02,-.05),(.035,.02,.24),s,q,bev=0);sph((0,-.012,.28),(.10,.02,.125),s,q,seg=18);box((0,-.025,.375),(.24,.02,.055),m,q,bev=.01);M.append(q)
    return e,M
def e_photo():
    desk_();light((.5,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84));P,M=photo_();P.rotation_euler=(-pi/2,0,0);P.scale=(.72,)*3;P.location=(0,.15,.05)
    def u(p,t): k=1-ease((t-.95)/.5);M[3].scale=(max(k,.001),1,max(k,.001));camh(mix((.35,-1.6,1.9),(.05,-1.05,1.85),ease(p)),(0,.12,.02),27,t,.004)
    return u
def e_brush():
    desk_();light((.5,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84));P,M=photo_();P.rotation_euler=(-pi/2,0,0);P.scale=(1.1,)*3;P.location=(-.35,.15,.05);b=emp();cap((0,0,.10),(.30,-.25,.75),.028,OAK(),b);cyl((.02,-.02,.10),.035,.10,STEEL(),b,(.35,.35,0));cyl((0,0,.03),.004,.09,BLK(),b,r2=.035);W=[box((0,0,0),(.42,.15,.004),mat('phs',(.50,.47,.40),.9),None,bev=0) for _ in range(12)]
    def u(p,t):
        k=min(1,t/1.35);x=.45+.17*sin(t*15);y=.52-.80*k;b.location=(x,y,.08)
        for i,o in enumerate(W): o.location=(.45+.09*(-1)**i,.50-.80*i/12,.085+.0006*i);o.hide_render=k<i/12
        camh(mix((.5,-1.2,1.35),(.35,-1.0,1.25),ease(p)),(.25,.1,.03),28,t,.004)
    return u
def e_delete():
    W_((.02,.03,.06),.7);f=bigphone(col=(.10,.16,.28));A=[bust(f,(i-1)*.36,.40,1.5,[(.75,.86,.95),(1,.75,.30),(.75,.86,.95)][i],-.08) for i in range(3)];b=emp((0,-.09,-.62),f);box((0,0,0),(.92,.07,.28),mat('dlb',(.85,.06,.03),.3,emit=1.),b,bev=.04);text('DELETE',(0,-.045,0),.165,WE(2),b,ext=.003);th=emp((0,0,0));cap((0,0,0),(.35,-.6,-.75),.14,SK(),th);light((-1.6,-2.6,3.2),(0,.4,1.4),150,.4,WARM);light((2,-1.6,2.2),(0,.4,1.4),90,.4,COOL)
    def u(p,t): q=max(0,1-abs(t-.45)/.30);th.location=(.1+.25*(1-q),.22-.55*(1-q),.92-.3*(1-q));b.scale=(1,1-.4*(q>.8),1);k=1-ease((t-.52)/.25);A[1].scale=(1.5*max(k,.001),)*3;camh(mix((.3,-3.0,1.5),(0,-2.6,1.55),ease(p)),(0,.4,1.55),26,t,.006+.04*math.exp(-abs(t-.45)*12))
    return u
def e_fake():
    W_((.02,.025,.045),.6);floor((.05,.05,.08),.3);box((-.0,2.3,1.95),(2.5,.12,2.1),BLK(),None,bev=.04);box((0,2.22,1.95),(2.36,.02,1.96),mat('fks',(.12,.20,.34),.4,emit=.5),None,bev=0);a=teen((-.0,1.95,.75),0,0);a.root.scale=(.86,)*3;a.root.scale[1]=.25;[box((0,1.6,.98+.5*0),(2.36,.02,.30),mat('tck',(.75,.05,.03),.4,emit=.8),None,bev=0)];text('I DID IT',(-.35,1.58,.98),.21,WE(2),ext=.002);c=teen((.72,.25,0),pi-.6,0);c.root.scale=(.82,)*3;F=emp((-.45,.7,2.75));box((0,.03,0),(.95,.05,.32),mat('fkb',(1,.75,.08),.4,emit=.8),F,bev=.02);text('AI FAKE',(0,0,0),.19,BLK(),F,ext=.003);F.rotation_euler=(0,.12,0);light((-2,-2.6,3.4),(0,1.4,1.4),230,.4,WARM);light((2.4,-1.5,2.6),(0,1,1.3),130,.4,COOL)
    def u(p,t): a.pose(la=(.2,.05),ra=(.2,.05),head=(.10+.02*(int(t*8)%2),.04*(int(t*5)%3-1),0),brow=.4);a.idle(1.);a.talk(t*1.3);a.root.location.x=.03*(int(t*11)%7==0);c.pose(la=(2.7,.4),ra=(2.7,.4),le=.6,re=.6,head=(0,0,.12*sin(t*9)));F.scale=(pops(t,1.35),)*3;camh(mix((.5,-3.2,1.6),(0,-2.7,1.7),ease(p)),(0,1.4,1.6),25,t,.008)
    return u
# ================================================================ THE POLICE CHIEF
def f_chief():
    W_((.012,.012,.018),.5);floor((.06,.05,.06),.2);T=throne(1.2);T.location=(-.55,1.8,0);c=officer2((.62,.9,0),-.1,0,'smirk');X=text('LOYAL',(.62,.6,2.35),.24,GG(),ext=.01);X2=text('ERASED',(.62,.6,2.35),.24,RG(),ext=.01);D=[(sph((0,0,-9),1,mat('asd%d'%(i%2),[(.13,.15,.10),(.62,.42,.32)][i%2],.9),seg=8),i) for i in range(60)];r=random.Random(2);V=[(r.uniform(-.35,.35),r.uniform(-.2,.2),r.uniform(.1,1.75),r.random()) for _ in D];light((-2,-2.6,3.6),(0,1,1.2),260,.4,(1,.55,.40));light((.7,-.4,4.4),(.62,.9,.5),220,.2,(1,.95,.85),'SPOT',.45);light((2.4,-1.5,2.4),(0,1,1.2),90,.4,COOL)
    def u(p,t):
        k=ease((t-3.25)/.5);c.pose(ra=(2.6 if t<1.4 else .1,.5 if t<1.4 else .1),re=1.7 if t<1.4 else 0,la=(.05,.05),look=(-.8 if t>2.3 else 0,0),brow=-.2 if t<2.3 else .4);c.idle(1.);c.mouth('smirk' if t<2.3 else 'flat');hid(c.root,k>.35);X.scale=(pops(t,.5) if t<3.3 else .001,)*3;X2.scale=(pops(t,3.45),)*3
        for (o,i),(x,y,z,f) in zip(D,V): a=max(0,t-3.3-.25*f*0);o.location=(.62+x*(1+1.4*a)+.5*a*a,.9+y,z+.9*a*f+.2*a) if a else (0,0,-9);o.scale=(.075*max(0,1-a*1.1)+.0001,)*3
        camh(mix((.4,-3.0,1.3),(.25,-2.2,1.55),ease(p)),(.15,1,1.5),25,t,.007)
    return u
def f_power():
    desk_();light((.5,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84));e=emp((0,.15,0));m=mat('of9',(.20,.24,.15),.8);cyl((0,0,.10),.33,.14,mat('ofb9',(.10,.11,.08),.6),e,bev=.02);cyl((0,0,.24),.44,.12,m,e,r2=.39,bev=.04);sph((0,-.30,.06),(.23,.17,.022),BLK(),e)
    def u(p,t): k=min(1,t/.35);e.location.z=1.5*(1-k*k)+.02;e.rotation_euler=(.35*(1-k),.9*(1-k),.3+.5*t);camh(mix((.3,-1.7,1.0),(.1,-1.4,.95),ease(p)),(0,.12,.12),27,t,.004+.04*math.exp(-abs(t-.35)*10))
    return u
def f_shot():
    """steel door falls shut, dark"""
    W_((.008,.009,.012),.4);m=mat('bcon',(.15,.155,.15),.9,noise=4);floor((.07,.07,.07),.6);box((-2.2,2.4,2.),(3.2,.2,5),m,None,bev=0);box((2.2,2.4,2.),(3.2,.2,5),m,None,bev=0);box((0,2.42,3.6),(1.4,.2,2.4),m,None,bev=0);d=emp((-.58,2.3,0));box((.58,0,1.2),(1.18,.10,2.4),mat('sdo',(.16,.19,.16),.4,.5),d,bev=.02);box((.58,-.06,1.7),(.4,.03,.16),BLK(),d);K=light((0,4,2.),(0,1.5,.2),620,.4,(1,.85,.62));light((-1.6,-1.6,3),(0,2.2,1.2),90,.4,(.55,.65,1))
    def u(p,t): k=min(1,t/.42);d.rotation_euler=(0,0,1.5*(1-k*k));K.data.energy=620*(1-k);camh(mix((.3,-1.4,1.3),(0,-1.0,1.3),p),(0,2.4,1.2),25,t,.004+.08*math.exp(-abs(t-.43)*10))
    return u
def f_gone():
    desk_();light((.5,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84));P,M=photo_(n=3);P.rotation_euler=(-pi/2,0,0);P.scale=(.80,)*3;P.location=(0,.15,.05);tube([(.60+.02*cos(a) if 0 else .575+.22*cos(a),.12+.34*sin(a),.075) for a in[i*.42 for i in range(16)]],.010,mat('rdi',(.60,.02,.015),.7,emit=.4))
    def u(p,t): camh(mix((.3,-1.4,1.85),(.35,-.7,1.35),ease(p)),mix((0,.12,.02),(.35,.12,.02),ease(p)),27,t,.004)
    return u
# ================================================================ NUMBERS
def g_num():
    """endless rows of empty chairs"""
    W_((.010,.012,.018),.5);floor((.07,.07,.085),.35);w=OAK();L=[]
    for j in range(13):
        for i in range(-7,8): x=(i+.5*(j%2))*.85;y=1.+j*1.0;L+=[(x,y,.45,.42,.40,.05),(x,y+.19,.98,.42,.04,.24)]+[(x+a*.18,y+.19,.72,.04,.04,.55) for a in(-1,1)]+[(x+a*.18,y+b*.17,.22,.04,.04,.44) for a in(-1,1) for b in(-1,1)]
    bxs(L,w);light((-1,-4,5),(0,3,.3),900,1.2,(.80,.86,1));T=text('700,000',(0,5,3.35),.85,WE(1.5),ext=.02);light((0,3,6),(0,3.5,0),900,.8,(1,.86,.66),'SPOT',.9);light((-3,-3,4),(0,3,.5),160,1,COOL)
    def u(p,t): T.scale=(pops(t,2.4,4),)*3;camh(mix((0,-.6,1.0),(0,-2.4,2.3),ease(p)),(0,4.5,1.35),24,t,.005)
    return u
def g_camps():
    camp(7);N=snow(60);T=text('18,000,000',(0,5,4.6),.86,WE(1.5),ext=.02);light((-6,-5,9),(0,8,0),1900,2,(.75,.85,1))
    def u(p,t): N(t);T.scale=(pops(t,.6,4),)*3;camh(mix((0,-1.6,2.0),(0,-3.6,4.2),ease(p)),mix((0,5,1.6),(0,8,1.8),ease(p)),23,t,.005)
    return u
def h_guess():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=teen((0,.2,0),0,0,'flat');Q=[text('?',(x,.3,z),.5,Y_(2),ext=.02) for x,z in((-.78,1.95),(.78,2.1),(0,2.62))];light((-1.8,-2.6,3.4),(0,.2,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.2,1.3),110,.4,COOL)
    def u(p,t): a=ease((t-.3)/.25);c.pose(la=(.3+.4*a,.2+.35*a),ra=(.3+.4*a,.2+.35*a),le=.4+1.5*a,re=.4+1.5*a,head=(0,.12*a,.1*sin(t*2)),brow=.3);c.live(t);[(setattr(o,'scale',(pops(t,.45+.2*i),)*3),setattr(o,'rotation_euler',(pi/2,.2*sin(t*4+i),0))) for i,o in enumerate(Q)];camh(mix((.3,-3.0,1.5),(0,-2.4,1.6),ease(p)),(0,.2,1.55),26,t,.008)
    return u
# ================================================================ 1953
def study(lit=1.):
    W_((.010,.012,.02),.5);floor((.12,.06,.03),.4);box((0,3.2,2.2),(9,.1,5),mat('stw',(.14,.10,.07),.7,noise=3),None,bev=0);bxs([(-3.6+.9*i,3.12,2.2,.05,.05,4.6) for i in range(9)],OAK());light((-1.8,-1.6,3.4),(0,1.5,.8),190*lit,.4,WARM);light((2.4,-1,2.6),(0,1.5,1),80*lit,.4,COOL)
def i_fall():
    study();T=throne(1.1);T.location=(-.35,1.9,0);L=emp((.85,1.6,0));cyl((0,0,.36),.32,.05,OAK(),L);cyl((0,0,.18),.05,.36,OAK(),L);g=emp((.85,1.35,.40));lathe([(.05,0),(.055,.16)],mat('gls',(.75,.85,.9),.05,alpha=.45),g,20);h=emp((.12,1.05,1.9));m=mat('sshd',(.02,.02,.025),.9);cp=emp((0,0,0));cyl((0,0,.07),.20,.09,m,cp,bev=.02);cyl((0,0,.15),.27,.08,m,cp,bev=.02);sph((0,-.18,.04),(.14,.10,.015),BLK(),cp);T2=text('1953',(0,1.4,3.05),.52,WE(),ext=.02)
    def u(p,t): k=min(1,max(0,(t-1.55)/.40));cp.location=(-.35+.75*k,1.75-.95*k,.62+.35*math.sin(pi*k)*(1-k)-.60*k*k);cp.rotation_euler=(.2*k,2.6*k,k*2);q=min(1,max(0,(t-1.7)/.3));g.location=(.85-.42*q,1.35-.2*q,.40*(1-q*q)+.03);g.rotation_euler=(0,-1.55*q,0);T2.scale=(pops(t,.12),)*3;camh(mix((.4,-2.6,1.4),(.1,-2.1,1.2),ease(p)),(0,1.6,1.25),25,t,.006+.03*math.exp(-abs(t-1.98)*9))
    return u
def i_guard():
    hall_();door_();A=[soldier((-.92,1.75,0),.15,'flat',0),soldier((.92,1.75,0),-.15,'flat',1)];c=emp((0,2.36,2.95));cyl((0,0,0),.26,.05,WHT(),c,(pi/2,0,0),v=40);tor((0,-.02,0),.26,.03,DST(),c,(pi/2,0,0));H=emp((0,-.05,0),c);M=emp((0,-.06,0),c);box((0,0,.06),(.025,.01,.13),BLK(),H,bev=0);box((0,0,.10),(.016,.01,.20),RED(),M,bev=0);light((0,.2,3.4),(0,2,1),190,.3,WARM);light((2.4,-1.5,2.4),(0,1.5,1),70,.4,COOL);s=mat('swt',(.55,.78,1),.05,emit=.2);D=[(sph((0,0,0),(.022,.02,.034),s,a.head,seg=10),j) for a in A for j in(0,1)]
    def u(p,t): M.rotation_euler=(0,t*14,0);H.rotation_euler=(0,1+t*1.2,0);k=1 if int(t*1.6)%2 else -1;[(a.pose(la=(.1,.1),ra=(.1,.1),head=(0,0,(.7 if i==0 else -.7)*(k>0)),look=((.8 if i==0 else -.8),0),brow=.5),a.idle(1.),a.mouth('sad')) for i,a in enumerate(A)];[setattr(o,'location',((-.30,.30)[j],-.24,.55-.3*((t*.8+j*.4)%1))) for o,j in D];camh(mix((.3,-2.2,1.6),(0,-1.7,1.7),ease(p)),(0,2,1.7),25,t,.006)
    return u
def doctor(loc,rz=0,k=0): m=mat('dcw',(.80,.83,.86),.8);c=Char(loc,rz,'plain','sad',1,suit=m);hair(c.head,mat('dch%d'%k,[(.45,.43,.41),(.12,.06,.03),(.62,.60,.57)][k%3],.6),1);skirt(c,m,.37,.16);tube([(-.13,-.20,1.12),(-.10,-.29,.95),(0,-.30,.86),(.10,-.29,.95),(.13,-.20,1.12)],.016,BLK(),c.body);return c
def i_docs():
    study(1.2);A=[doctor((x,1.2+.25*abs(x),0),-x*.12,i) for i,x in enumerate((-.78,0,.78))];s=mat('swt',(.55,.78,1),.05,emit=.2);D=[(sph((0,0,0),(.022,.02,.034),s,a.head,seg=10),j) for a in A for j in(0,1)]
    def u(p,t): [(a.pose(la=(1.35+.05*sin(t*38+i),.05),ra=(1.35+.05*sin(t*41+i),.05),le=.25,re=.25,lean=-.12,head=(.12,0,.03*sin(t*33+i)),look=(0,-.7),brow=.55),a.idle(1.),a.wide(1.2),a.mouth('sad')) for i,a in enumerate(A)];[setattr(o,'location',((-.30,.30)[j],-.24,.55-.3*((t*.9+j*.4)%1))) for o,j in D];camh(mix((.4,-2.0,1.3),(0,-1.5,1.45),ease(p)),(0,1.2,1.4),25,t,.012)
    return u
def i_fear():
    """the throne's own shadow swallows it"""
    W_((.02,.012,.012),.5);floor((.07,.05,.05),.25);box((0,3.4,3),(12,.1,8),mat('frw',(.30,.09,.06),.9),None,bev=0);T=throne(.85);T.location=(0,1.4,0);L=light((0,-1.6,.25),(0,3.4,2.2),420,.05,(1,.45,.25),'SPOT',1.3);light((-2,-2.4,3),(0,1.4,1),60,.4,COOL)
    def u(p,t): k=ease(p);L.location=(0,-1.6+2.1*k,.35);aim(L,(0,3.4,2.0));L.data.energy=420-240*k;camh(mix((.3,-3.2,1.5),(0,-3.6,1.8),ease(p)),(0,2,1.8),24,t,.006)
    return u
# ================================================================ TODAY
def j_world():
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(20.,15.,hot=(),states=False);light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));light((5,-2,-1),(0,0,0),120,1,(.4,.6,1));A=[];X=[]
    for i in range(4): x=(i-1.5)*.42;c=teen((x,-1.75,-.98),0,i,'flat');c.root.scale=(.36,)*3;A.append(c);X.append((box((x,-1.93,-.44),(.34,.012,.34),mat('xfr',(1,.10,.03),.4,emit=2,alpha=.45),None,bev=0),i))
    T=text('3 OUT OF 4',(0,-1.3,1.12),.27,WE(),ext=.005)
    def u(p,t): e.rotation_euler=(0,0,-.9+.25*t);[(c.live(t+i),c.pose(la=(.1,.1),ra=(.1,.1)),c.idle(t+i)) for i,c in enumerate(A)];[setattr(o,'hide_render',i==3 or t<1.55+.18*i) for o,i in X];T.scale=(pops(t,1.55),)*3;camh(mix((.3,-5.4,.2),(0,-4.9,.1),ease(p)),(0,-1,.02),25,t,.008)
    return u
def j_real():
    W_((.03,.035,.05),.6);floor((.06,.06,.09),.3);A=[teen(((i-1.5)*.62,1.2,0),0,i) for i in range(4)];g=mat('tpe',(.72,.74,.78),.4);[box((0,-.375,.20),(.26,.03,.08),g,c.head,bev=.01) for c in A[:3]];light((-2,-2.6,3.6),(0,1.2,1.2),190,.4,COOL);light((.95,-.6,4.2),(.93,1.2,.6),300,.2,(1,.92,.75),'SPOT',.35)
    def u(p,t): [(c.pose(la=(.05,.05),ra=(.05,.05),head=(.12,0,0),brow=.3),c.idle(t+i)) for i,c in enumerate(A[:3])];A[3].pose(la=(.3,.1),ra=(.3,.1),head=(0,0,.5*sin(t*2)-.3));A[3].idle(t);A[3].mouth('flat');camh(mix((-.8,-2.4,1.5),(.35,-2.4,1.5),ease(p)),mix((-.5,1.2,1.4),(.3,1.2,1.4),ease(p)),25,t,.006)
    return u
def bright(): W_((.45,.62,.95),.9,(1,.90,.76));floor((.52,.44,.36),.8);light((-2.4,-3,4.4),(0,1.4,1.2),420,.5,(1,.92,.78));light((3,-2,3),(0,1.4,1.2),170,.5,(.8,.9,1))
def k_vote():
    bright();box((0,.9,.75),(.85,.6,.85),mat('blx',(.14,.32,.65),.5),None,bev=.03);box((0,.9,1.185),(.36,.05,.01),BLK(),None,bev=0);text('VOTE',(0,.585,.78),.24,WE(),ext=.004);box((0,.9,.16),(1.2,.8,.32),mat('bls',(.55,.42,.28),.8));c=teen((-.85,1.1,0),.45,1,'smirk');P=emp((0,.9,1.6));box((0,0,0),(.30,.02,.36),PAP(),P,bev=0);cap((-.08,-.015,.0),(-.02,-.015,-.07),.012,RED(),P);cap((-.02,-.015,-.07),(.10,-.015,.09),.012,RED(),P)
    def u(p,t): P.location.z=1.62-.62*ease((t-.35)/.45);c.pose(la=(1.7-.3*ease((t-.3)/.4),-.55),le=.1,ra=(.2,.1));c.live(t);camh(mix((.5,-2.6,1.6),(.0,-2.1,1.55),ease(p)),(-.15,1,1.25),25,t,.008)
    return u
def k_judge():
    court(1.3);j=judge_((0,1.5,.35),0,0);box((0,1.02,.62),(1.7,.4,1.24),OAK(),None,bev=.04);bxs([(x,.81,.62,.42,.03,.8) for x in(-.52,0,.52)],mat('pan',(.16,.065,.025),.45));h=emp((0,-.05,-.40),j.elb[1]);cap((0,0,0),(0,-.32,0),.02,OAK(),h);cyl((0,-.34,0),.07,.20,OAK(),h);T=emp((0,.62,2.55));text('NO.',(0,0,0),.50,RG(),T,ext=.02)
    def u(p,t): k=max(0,1-abs(t-1.05)/.14);j.pose(ra=(1.9-.75*k,.05),re=.35,la=(1.1,.1),le=.6,head=(0,0,.12*sin(t*9)),brow=-.4);j.idle(1.);j.mouth('open' if t>.95 else 'flat');T.scale=(pops(t,1.05,9),)*3;camh(mix((.4,-2.3,1.6),(0,-1.8,1.75),ease(p)),(0,1.3,1.75),25,t,.006+.04*math.exp(-abs(t-1.05)*10))
    return u
def mic_(p): cyl((0,0,0),.03,.22,DST(),p);sph((0,0,.15),.06,mat('mch',(.25,.25,.27),.5,.4),p,seg=16)
def k_press():
    bright();A=[teen((-.78,1.3,0),.45,1,'open'),civ((.0,1.7,0),0,1,'open'),teen((.80,1.3,0),-.45,2,'open')];[mic_(emp((0,-.06,-.40),a.elb[1])) for a in A];Q=[text('?',(x,.9,z),.34,Y_(2),ext=.015) for x,z in((-.8,2.25),(0,2.55),(.8,2.25))]
    def u(p,t): [(a.pose(ra=(1.6+.05*sin(t*8+i),-.05),re=.15,la=(.3,.1),brow=-.1),a.live(t+i),a.talk(t+i*.37)) for i,a in enumerate(A)];[(setattr(o,'scale',(pops(t,.25+.2*i),)*3),setattr(o,'rotation_euler',(pi/2,.2*sin(t*5+i),0))) for i,o in enumerate(Q)];camh(mix((.4,-2.6,1.5),(0,-2.1,1.65),ease(p)),(0,1.4,1.6),25,t,.010)
    return u
def k_speak():
    bright();A=[(teen if i%3 else civ)(((i%4-1.5)*.68+.2*(i//4),1.1+.75*(i//4),0),0,i,'open') for i in range(8)];S_=[]
    for i,s in((0,'NO FEAR'),(2,'SPEAK UP'),(5,'FREE'),(7,'WE VOTE')): e=emp((0,-.02,-.36),A[i].elb[1]);cyl((0,0,.0),.018,1.3,OAK(),e);box((0,-.03,-.85) if 0 else (0,.03,-.80),(.74,.03,.34),PAP(),e,bev=.01);q=text(s,(0,.075,-.80),.13,BLK(),e,(-pi/2,0,0),.002);S_.append(q)
    def u(p,t): [(a.pose(ra=(3.05+.10*sin(t*6+i),.05),la=(.3,.1)),a.live(t+i),a.talk(t+i*.31)) for i,a in enumerate(A)];camh(mix((.5,-2.9,1.5),(0,-2.7,1.8),ease(p)),(0,1.6,1.75),24,t,.012)
    return u
def l_joke():
    bright();A=[teen((-.75,1.1,0),.4,1,'grin'),teen((.0,1.0,0),0,0,'grin'),teen((.75,1.1,0),-.4,2,'grin')];f=phone(A[1].elb[1]);f.location=(0,-.12,-.36);H=[text('HAHA',(x,.7,z),.20,Y_(2),ext=.008) for x,z in((-.62,2.15),(.62,2.35))]
    def u(p,t): [(a.pose(la=(.6,.1),ra=(1.3,-.05) if i==1 else (.6,.1),re=.9,le=.9,head=(-.16+.10*sin(t*15+i),0,0)),a.idle(1.),a.mouth('grin')) for i,a in enumerate(A)];[setattr(a.root.location,'z',.03*abs(sin(t*15+i))) for i,a in enumerate(A)];[setattr(o,'scale',(pops(t,.35+.4*i),)*3) for i,o in enumerate(H)];camh(mix((.4,-2.6,1.5),(0,-2.1,1.6),ease(p)),(0,1,1.55),25,t,.010)
    return u
def l_door():
    """same door, warm light, quiet: only a sleeping cat"""
    hall_(True);door_(col=(.42,.20,.08));m=mat('cat',(.75,.40,.12),.9,noise=16);c=emp((-.05,1.55,0));B=sph((0,0,.16),(.36,.25,.18),m,c);sph((-.33,-.12,.16),.14,m,c);[cyl((-.33+d*.08,-.10,.30),.045,.09,m,c,r2=.005,v=10) for d in(-1,1)];tube([(.32,.05,.12),(.42,-.15,.08),(.20,-.28,.06),(-.05,-.27,.06)],.05,m,c);[tube([(-.38+.1*i,-.255,.18),(-.355+.1*i,-.26,.165),(-.33+.1*i,-.255,.18)],.008,BLK(),c) for i in(0,1)];Z=[text('z',(0,0,0),.16+.05*i,WE(1.2),ext=.004) for i in range(3)];light((-1.8,-1.6,3.2),(0,2,1),260,.4,(1,.80,.52));light((2.4,-1,2.4),(0,2,1),90,.4,(1,.9,.8))
    def u(p,t): B.scale=(.36,.25,.18*(1+.06*sin(t*3.5)));[setattr(z,'location',(-.45-.12*i-.05*sin(t*3+i),1.2,.50+.25*i+.05*sin(t*2+i))) for i,z in enumerate(Z)];camh(mix((.3,-1.7,1.3),(0,-1.1,1.1),ease(p)),(0,2,.98),25,t,.004)
    return u
def m_end():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=teen((0,.5,0),0,0,'flat');B=[]
    for x,s,col in((-.68,'PHONE',(.10,.30,.75)),(.68,'VOICE',(.70,.34,.05))): e=emp((x,-.25,.62));box((0,0,0),(.98,.16,.46),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.24,WE(2),e,ext=.006);B.append(e)
    light((-1.8,-2.6,3.4),(0,.4,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.4,1.3),120,.4,COOL)
    def u(p,t): k=[ease((t-1.4)/.12),ease((t-2.05)/.12)];[setattr(b,'scale',((pops(t,.10)*(1+.10*k[i]*(.5+.5*sin(t*9+i*3)))),)*3) for i,b in enumerate(B)];c.pose(ra=(1.35,-.05+.3*sin(t*2)) if t<1.3 else (.4,.35),re=.1 if t<1.3 else 1.5,la=(.3,.1) if t<1.3 else (.4,.35),le=.4 if t<1.3 else 1.5,head=(0,.05*sin(t*3),0),brow=.2);c.live(t);c.talk(t) if .1<t<2.6 else c.mouth('smirk');camh(mix((.2,-3.9,1.5),(0,-3.5,1.5),ease(p)),(0,.3,1.30),26,t,.007)
    return u
CUTS=[(0,a_post,'cut'),(1.16,a_clock,'cut'),(2.12,a_knock,'cut'),(3.86,b_throne,'zoom'),(6.46,b_exp,'cut'),(9.80,c_joke,'cut'),(12.20,c_camp,'cut'),(14.72,d_snitch,'cut'),(16.56,d_phone,'cut'),(18.36,d_loc,'cut'),(19.12,d_chat,'cut'),(19.74,d_face,'cut'),(21.26,d_search,'cut'),(23.42,e_photo,'cut'),(25.46,e_brush,'cut'),(26.96,e_delete,'whip'),(28.62,e_fake,'cut'),(31.92,f_chief,'cut'),(36.34,f_power,'cut'),(37.60,f_shot,'cut'),(38.56,f_gone,'cut'),(40.64,g_num,'cut'),(45.80,g_camps,'cut'),(49.05,h_guess,'cut'),(51.26,i_fall,'cut'),(53.78,i_guard,'cut'),(55.98,i_docs,'cut'),(58.46,i_fear,'cut'),(60.78,j_world,'zoom'),(65.52,j_real,'cut'),(67.58,k_vote,'whip'),(69.30,k_judge,'cut'),(70.98,k_press,'cut'),(72.68,k_speak,'cut'),(74.42,l_joke,'cut'),(76.42,l_door,'cut'),(78.06,m_end,'cut')]
END=81.8
