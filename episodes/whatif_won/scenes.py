"""Episode 11: what if Nazi Germany had won (thought experiment, real plans). Serious. No leaders shown, no party symbols, victims with dignity."""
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
# ================================================================ HOOK
def a_globe():
    """hit: fast zoom to Germany while a shadow swallows Europe"""
    W_((.003,.004,.012),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2.5);[sph((r.uniform(-14,14),20,r.uniform(-20,20)),r.uniform(.02,.05),m,seg=6) for _ in range(120)];e,tl,C=geo.earth_globe(14.,50.,hot=('Germany',),states=False);L=light((-4,-6,4),(0,0,0),900,.6,(1,.95,.88));L2=light((5,-2,-1),(0,0,0),120,1,(.4,.6,1));T=text('WHAT IF?',(0,-1.03,.155),.052,WE(),ext=.001)
    def u(p,t): k=ease(t/.75);d=4.2*(.62/4.2)**k;e.rotation_euler=(0,0,-1.8*(1-k));C.scale=(1+.25*k,)*3;q=ease((t-.8)/1.1);L.data.energy=900*(1-.80*q);L.data.color=mix((1,.95,.88),(1,.25,.15),q);T.scale=(pops(t,.55),)*3;camh((0,-1-d,.10*(1-k)),(0,-k,0),25,t,.004*d+.02*math.exp(-abs(t-.75)*9)*d)
    return u
def folder(z=0): e=emp((0,.1,z));m=mat('fld',(.34,.23,.11),.85,noise=10);box((0,0,0),(1.0,1.36,.02),m,e,bev=.004);[setattr(paperp(e,i),'location',(.01*i,.0,.02+.008*i)) for i in range(3)];h=emp((-.5,0,.05),e);box((.5,0,0),(1.0,1.36,.018),m,h,bev=.004);return e,h
def a_paper():
    desk_();e,h=folder();x=text('TOP SECRET',(.5,-.0,.013),.115,mat('rdi',(.50,.02,.015),.7),h,(0,0,.18),.002)
    def u(p,t): z=2.*(1-min(1,t/.16))**2;e.location=(0,.1,z+.02);e.rotation_euler=(0,0,.08);h.rotation_euler=(0,-2.7*ease((t-1.15)/.6),0);camh(mix((.35,-1.7,1.9),(.0,-1.0,1.75),ease(p)),(0,.08,.0),27,t,.004+.05*math.exp(-abs(t-.17)*9))
    return u
def a_real():
    desk_();q=[];S_=[('SCENARIO',-.0,.50,(.05,.22,.55),.10),('REAL PLANS',.0,-.34,(.55,.02,.015),1.42)]
    e=paperp(None,1);e.scale=(1.7,)*3;e.location=(0,.05,.012)
    for s,x,y,c,at in S_: g=emp((x,y,.03));m=mat('st_'+s[:3],c,.7);box((0,0,.0),(.92 if len(s)>8 else .8,.24,.004),m,g,bev=0);box((0,0,.002),(.88 if len(s)>8 else .76,.20,.005),PAP(),g,bev=0);text(s,(0,0,.008),.125,m,g,(0,0,0),.001);g.rotation_euler=(0,0,.12 if y>0 else -.09);q.append((g,at))
    b=emp((0,0,5));cyl((0,0,.10),.30,.10,OAK(),b).scale=(1.5,.6,1);cyl((0,0,.30),.07,.4,OAK(),b);sph((0,0,.55),.13,OAK(),b)
    def u(p,t):
        for i,(g,at) in enumerate(q): g.scale=(1,1,1) if t>at else (.001,)*3
        i=0 if t<.75 else 1;g,at=q[i];d=t-at;b.location=(g.location.x,g.location.y,.03+min(2.,max(0,abs(d)*7-.15)));camh(mix((.2,-1.7,2.0),(0,-1.4,1.8),ease(p)),(0,.08,.05),28,t,.004+.04*math.exp(-abs(d)*12))
    return u
# ================================================================ PLAN ONE
def b_model():
    """architect's table: the old city is pushed away, the giant dome rises"""
    W_((.015,.017,.024),.5);floor((.08,.06,.05),.4);box((0,1.6,.72),(4.4,4.4,.10),OAK(),None,bev=.02);box((0,1.6,.78),(4.2,4.2,.03),mat('mdl',(.50,.48,.43),.9),None,bev=0);r=random.Random(4);H=[]
    for i in range(9):
        for j in range(9):
            x=-1.75+.44*i;y=0-.1+.42*j;e=emp((x,y,.80));L=[(r.uniform(-.1,.1),r.uniform(-.1,.1),r.uniform(.05,.10),.15,.16,r.uniform(.10,.20)) for _ in range(3)];bxs(L,mat('mh%d'%(i*j%3),[(.62,.40,.28),(.66,.55,.40),(.52,.46,.42)][i*j%3],.8),e);H.append((e,x,y,abs(x)<.60))
    N=emp((0,0,.80));bxs([(s*(.52+.0*i),-.1+.36*i,.17,.24,.28,.34) for s in(-1,1) for i in range(8)],mat('dmw',(.66,.64,.60),.7),N);D=domeb(None,.42);g=gate(None,.055);g.location=(-1.02,2.3,.80);light((-2,-1.5,4.4),(0,1.6,.8),420,.4,WARM);light((2.8,-.5,3),(0,1.6,.8),160,.5,COOL);T=text('GERMANIA',(0,1.7,2.55),.33,WE(),ext=.01)
    def u(p,t):
        a=ease((t-1.9)/.6);b=ease((t-2.5)/.8)
        for e,x,y,c in H:
            if c: e.location=(x,y,.80-.35*a);e.rotation_euler=(.6*a,0,0)
        N.location.z=.80-.40*(1-b);D.location=(0,3.0,.80-1.3*(1-b));T.scale=(pops(t,3.35,5),)*3;camh(mix((1.3,-2.4,2.0),(-.2,-2.7,2.5),ease(p)),(0,1.7,1.15),25,t,.008+.02*b*(1-b)*4)
    return u
def b_inside():
    """inside the hall: tiny people, endless dome"""
    W_((.02,.022,.028),.6);floor((.22,.20,.18),.35);m=mat('dmi',(.40,.38,.35),.85);n=24;R=16
    bxs([(R*sin(a),6+R*cos(a),4,.9,.9,8) for a in[2*pi*i/36 for i in range(36)] if 6+R*cos(a)>1],m)
    for j in range(1,9): f=j*pi/2/9.5;tor((0,6,8+11*sin(f)),R*cos(f),.22,m)
    for i in range(24): a=2*pi*i/24;tube([(R*cos(f)*sin(a),6+R*cos(f)*cos(a),8+11*sin(f)) for f in[pi/2*k/8 for k in range(8)]],.18,m)
    cyl((0,6,8.1+11),2.0,.1,mat('ocl',(1,.95,.85),.4,emit=7),None,v=40);r=random.Random(2);bxs([(x,y,.10,.05,.05,.20) for x,y in[(r.uniform(-11,11),r.uniform(1.5,18)) for _ in range(2600)]],mat('ppl',(.05,.05,.07),.9));sp=light((0,6,18),(0,6,0),5200,1.2,(1,.93,.8),'SPOT',.7);light((-6,-3,6),(0,8,8),1500,3,(.55,.65,1));c=civ((-.0,-1.4,0),pi,0);c.root.scale=(.42,)*3
    def u(p,t): c.pose(head=(-.35*ease(t/1.2),0,0));camh(mix((.3,-3.4,.55),(0,-3.9,1.1),ease(p)),mix((0,3,1.6),(0,6,6.2),ease(t/2.4)),19,t,.008)
    return u
def b_size():
    mist();floor((.30,.30,.28),.9);d=domeb(None,2.6);d.location=(0,14,0);g=gate(None,.27);g.location=(-1.15,4.2,0);T=text('180,000 PEOPLE',(0,3,4.25),.50,WE(),ext=.015);A=text('BRANDENBURG GATE',(-.62,2.6,.16),.19,Y_(1.6),ext=.003);light((-6,-5,9),(0,10,3),2600,1.5,(1,.90,.76))
    def u(p,t): T.scale=(pops(t,.08),)*3;camh(mix((.5,-3.6,.9),(0,-4.4,1.3),ease(p)),(0,6,2.6),24,t,.006)
    return u
def blk(z=0):
    e=emp((0,3.2,z));m=CON();cyl((0,0,1.9),1.55,2.4,m,e,v=56,bev=.03);cyl((0,0,.3),.85,1.2,m,e,v=40);[tor((0,0,.9+.48*i),1.552,.012,mat('cnl',(.22,.21,.20),.9),e) for i in range(5)];return e
def d_block():
    mist();floor((.30,.24,.17),.95);e=blk();S_=[box((x,2.1,1.6),(.05,.05,3.4),OAK(),None,bev=0) for x in(-1.9,1.9)];bxs([(0,2.1,z,3.9,.35,.05) for z in(1.0,2.2,3.2)],OAK());c=civ((-.8,.6,0),pi+.3,0);c.root.scale=(.42,)*3;k=civ((.75,.8,0),pi-.4,2);k.root.scale=(.42,)*3;T=text('12,000+ TONS',(0,1.4,4.15),.38,WE(),ext=.015);light((-5,-5,7),(0,3,1.5),1500,1,(1,.90,.76));light((5,-3,4),(0,3,1.5),350,1,COOL)
    def u(p,t): z=3.4*(1-min(1,t/.35))**2;e.location=(0,3.2,z);[x.pose(head=(-.35,0,0)) for x in(c,k)];T.scale=(pops(t,1.75),)*3;camh(mix((1.0,-3.6,.8),(-.2,-3.9,1.5),ease(p)),(0,2.6,1.95),24,t,.008+.07*math.exp(-abs(t-.36)*8))
    return u
def d_sink():
    mist();floor((.30,.24,.17),.95);e=blk();D=[(sph((0,0,-9),1,mat('dsi',(.45,.38,.29),1,alpha=.35),seg=12),i*pi/8) for i in range(16)];light((-5,-5,7),(0,3,1.5),1500,1,(1,.90,.76));light((5,-3,4),(0,3,1.5),350,1,COOL);R_=emp((2.1,2.1,0));box((0,0,1.7),(.16,.04,3.4),mat('rul',(.95,.80,.30),.6),R_);bxs([(0,-.025,.2*i,.10,.01,.02) for i in range(1,17)],BLK(),R_)
    def u(p,t):
        k=ease((t-.15)/.6);e.location=(.02*sin(t*50)*(k*(1-k)*4),3.2,-.55*k)
        for o,a in D: o.location=(1.75*cos(a)*(1+.3*k),3.2+1.75*sin(a)*(1+.3*k),.15+.3*k) if k else (0,0,-9);o.scale=(.12+.32*k,)*3
        camh(mix((.3,-3.0,1.4),(0,-2.6,1.3),ease(p)),(.2,2.6,1.55),24,t,.01+.06*k*(1-k)*4)
    return u
def d_today():
    W_((.30,.52,.85),1.,(1,.88,.72));clouds(24,6,5,(.97,.95,.92));floor((.16,.26,.10),.95);e=blk(-.5);[tree(x,y,s,random.Random(i)) for i,(x,y,s) in enumerate(((-3.2,6,1.3),(3.3,6.5,1.4)))];c=teen((-.55,.3,0),pi+.5,0,'open');b=teen((.55,.2,0),.1,1,'smirk');f=phone(b.elb[1]);f.location=(0,-.12,-.36);T=text('BERLIN, TODAY',(0,1.6,3.75),.34,WE(),ext=.012);light((-4,-6,7),(0,1,1),1300,.8,(1,.92,.78));light((4,-3,4),(0,1,1),250,1,COOL)
    def u(p,t): c.pose(ra=(1.8,.25),re=.2,head=(-.2,0,.6));b.pose(ra=(1.4,-.05),re=.9,head=(.1,0,.1*sin(t*3)));b.live(t);T.scale=(pops(t,.1),)*3;camh(mix((.5,-3.9,1.4),(0,-3.5,1.6),ease(p)),(0,1.4,1.7),24,t,.010)
    return u
# ================================================================ PLAN TWO
def e_two():
    W_((.003,.004,.012),.5);e,tl,C=geo.earth_globe(26.,51.,hot=('Poland','Ukraine','Belarus','Lithuania','Latvia','Estonia'),states=False);T=text('PLAN 2',(0,-1.03,.17),.055,WE(),ext=.001);L=light((-4,-6,4),(0,0,0),800,.6,(1,.80,.66));light((5,-2,-1),(0,0,0),140,1,(.4,.6,1));C.scale=(1.25,)*3
    def u(p,t): e.rotation_euler=(0,0,-.35*(1-ease(t/.9)));d=mix((.95,0,0),(.62,0,0),ease(p))[0];T.scale=(pops(t,.12),)*3;camh((0,-1-d,.02),(0,-1,.02),25,t,.003)
    return u
def wfig(x,y,k,p=None): m=mat('wfg',(.55,.38,.20),.6,noise=6);e=emp((x,y,0),p);e.scale=(k,)*3;lathe([(.20,0),(.17,.08),(.12,.42),(.07,.52)],m,e,24);sph((0,0,.62),.13,m,e,seg=18);return e
def e_fig():
    """little wooden people on a map, a hand-shaped shadow falls on them"""
    desk_();p_=mat('mpp',(.62,.52,.34),.9,noise=4);box((0,.4,.004),(3.4,3.,.01),p_,None,bev=0);tube([(-1.5,-.4,.012),(-.6,.0,.012),(0,.5,.012),(.7,.7,.012),(1.6,1.5,.012)],.008,mat('rvr',(.20,.35,.48),.7));r=random.Random(6);F=[wfig(-.95+.38*i+.1*(j%2),-.25+.36*j,.62+.25*((i+j)%2)) for i in range(6) for j in range(4)];S_=light((-.2,-1.2,1.3),(0,.4,0),40,.1,(1,.4,.25),'SPOT',1.)
    def u(p,t): q=ease((t-.7)/1.2);S_.data.energy=60*q;[setattr(f.rotation_euler,'y',.05*sin(t*22+i)*q) for i,f in enumerate(F)];camh(mix((.7,-1.9,.95),(.1,-1.6,1.05),ease(p)),(0,.25,.18),27,t,.004)
    return u
def wroom():
    W_((.012,.014,.02),.5);floor((.13,.08,.045),.8);box((0,3.0,2.),(9,.1,4.4),mat('wrw',(.23,.19,.14),.95,noise=5),None,bev=0);box((1.0,2.93,1.9),(.9,.04,1.0),mat('wng',(.16,.24,.38),.3,emit=.5),None,bev=0);bxs([(1.0,2.9,1.9,.05,.05,1.),(1.0,2.9,1.9,.9,.05,.05)],OAK())
def e_plate():
    wroom();box((0,.55,.74),(2.0,.9,.07),OAK(),None,bev=.02);[box((x,y,.36),(.08,.08,.72),OAK()) for x in(-.9,.9) for y in(.2,.9)];W=[(lathe([(.05,0),(.16,.03),(.21,.09)],mat('plt',(.62,.60,.55),.5),e,32)) for e in[emp((x,.40,.79)) for x in(-.6,0,.6)]];A=[civ((-.62,1.25,0),.12,1,'sad'),kid((.0,1.2,.10),0,1,'sad'),civ((.64,1.25,0),-.12,2,'sad')];light((0,.4,2.7),(0,.7,.8),120,.15,(1,.75,.42));light((2,-1.8,2.4),(0,.8,1),60,.5,COOL)
    def u(p,t): [c.pose(la=(.6,-.1),ra=(.6,-.1),le=.8,re=.8,head=(.28,0,.05*sin(t+i)),look=(0,-.7),brow=.45) for i,c in enumerate(A)];[c.idle(t) for c in A];camh(mix((.4,-2.3,1.75),(0,-1.9,1.7),ease(p)),(0,.8,1.15),25,t,.006)
    return u
def e_out():
    mist();floor((.62,.64,.68),.95);A=[civ((-.55,2.2,0),pi,1),kid((.05,2.1,0),pi,1),civ((.62,2.3,0),pi,0),civ((-.2,4.2,0),pi,2),civ((.6,4.6,0),pi,3)]
    for c in(A[0],A[2],A[4]): b=emp((0,-.05,-.50),c.elb[1]);box((0,0,-.14),(.16,.46,.32),mat('sui',(.24,.12,.05),.7),b,bev=.03);cap((0,-.08,.03),(0,.08,.03),.015,LEA(),b)
    r=random.Random(3);S_=[(sph((0,0,-9),.022,WHT(),seg=6),r.uniform(-2.5,2.5),r.uniform(-1,5),r.random()) for _ in range(60)];[tree(x,y,1.3,random.Random(i)) for i,(x,y) in enumerate(((-4,9),(4.2,10)))];light((-4,-4,6),(0,3,1),700,1.4,(.80,.88,1))
    def u(p,t): [(c.walk(t,1.4,.45),setattr(c.root.location,'y',c.root.location.y),) for c in A];[setattr(o,'location',(x+.15*sin(t*2+f*6),y,3.6-((t*.5+f)%1)*3.6)) for o,x,y,f in S_];camh(mix((.3,-1.9,1.2),(0,-2.6,1.5),ease(p)),(0,3,1.2),25,t,.012)
    return u
def e_home():
    W_((.010,.014,.030),.7);floor((.40,.44,.54),.95);w=mat('hsw',(.36,.25,.15),.9,noise=6);box((0,3.4,1.2),(3.2,2.,2.4),w,None,bev=.02);R_=mat('hsr',(.40,.42,.48),.9);[box((d*.92,3.4,2.85),(2.25,2.4,.10),R_,None,bev=.01,rot=(0,d*.62,0)) for d in(-1,1)];me=mat('wnl',(1,.72,.32),.4,emit=3.);[(box((x,2.38,1.35),(.55,.03,.62),me,None,bev=0),bxs([(x,2.36,1.35,.05,.04,.62),(x,2.36,1.35,.55,.04,.05)],OAK())) for x in(-.95,.95)];d=emp((-.27,2.38,0));box((.27,0,.75),(.54,.05,1.5),OAK(),d,bev=.01);box((0,2.40,.75),(.54,.02,1.5),BLK(),None,bev=0);K=light((0,1.6,1.4),(0,0,0),60,.4,(1,.7,.35),'POINT');b=emp((.55,.9,.0));lathe([(.13,0),(.15,.12),(.10,.3),(.02,.34)],mat('ted',(.42,.25,.11),.95),b,20);sph((0,0,.42),.13,mat('ted'),b);[sph((x*.10,0,.53),.05,mat('ted'),b) for x in(-1,1)];[sph((x*.05,-.12,.44),.017,BLK(),b) for x in(-1,1)];light((-4,-4,5),(0,2,1),260,1.2,(.55,.68,1))
    def u(p,t): a=ease((t-1.05)/.12);emis(me,3*(1-a)+.02);K.data.energy=60*(1-a);d.rotation_euler=(0,0,-1.2+.05*sin(t*3));camh(mix((.9,-3.0,1.0),(.45,-2.0,.85),ease(p)),mix((0,2.6,1.4),(.35,1.4,.85),ease(p)),25,t,.006)
    return u
def classroom(old=True):
    W_((.02,.025,.035),.6) if old else W_((.55,.70,.95),.8);floor((.20,.11,.055),.6);box((0,3.6,2.4),(9,.1,5),mat('clw%d'%old,(.25,.24,.20) if old else (.88,.78,.56),.9),None,bev=0);box((0,3.5,2.0),(3.0,.06,1.6),mat('bbd',(.03,.085,.055),.9),None,bev=.01);[box(l,s,WOOD()) for l,s in(((0,3.46,2.84),(3.2,.1,.09)),((0,3.46,1.16),(3.2,.1,.09)))]
def dsk(x,y): box((x,y,.62),(.80,.48,.05),WOOD(),None,bev=.01);[box((x+a*.35,y,.31),(.05,.4,.6),DST()) for a in(-1,1)]
def f_school():
    classroom();ck=mat('chk',(.9,.9,.85),.9,emit=.7);N=[text(s,(-.98+.50*(i%5),3.45,2.52-.40*(i//5)),.20,ck,ext=.002) for i,s in enumerate(('1','2','3','4','5','6','7','8','9','10','...','498','499','500','STOP'))];K=[kid((x,1.75+.0*i,.05),pi,i,'flat') for i,x in enumerate((-.75,.75))];[dsk(x,2.1) for x in(-.75,.75)];light((-2.4,-1.5,4),(0,2,1.4),330,.5,(1,.82,.58));light((3,-1,3),(0,2.5,1.5),130,.5,COOL)
    def u(p,t): [setattr(o,'hide_render',t<.35+i*.14) for i,o in enumerate(N)];[c.pose(head=(-.12,0,.08*sin(t*2+i))) for i,c in enumerate(K)];camh(mix((.4,-2.2,1.5),(0,-.9,1.7),ease(p)),(0,3,1.75),25,t,.006)
    return u
def f_book():
    desk_();b=emp((0,.1,.03));c=mat('bkc',(.10,.20,.42),.6);box((.0,0,.03),(.9,1.2,.06),PAP(),b,bev=.01);h=emp((-.45,0,.07),b);box((.45,0,0),(.94,1.26,.03),c,h,bev=.01);text('BOOK',(.45,.15,.02),.20,G(),h,(0,0,0),.002);bxs([(0,.45-.1*i,.062,.6-.1*(i%3),.02,.003) for i in range(9)],mat('lin',(.25,.24,.22),.9),b);T=emp((0,-.05,.20),None,(0,0,.16));box((0,0,-.01),(1.10,.24,.01),PAP(),T,bev=0);text('NOT NECESSARY',(0,0,.0),.115,mat('rdi',(.50,.02,.015),.7,emit=.4),T,(0,0,0),.002)
    def u(p,t): k=min(1,max(0,(t-.12)/.22));h.rotation_euler=(0,-2.6*(1-k*k),0);T.scale=(pops(t,.62,10),)*3;camh(mix((.3,-1.7,1.9),(0,-1.2,1.75),ease(p)),(0,.08,.05),27,t,.004+.05*math.exp(-abs(t-.34)*9))
    return u
# ================================================================ MEMORY
def g_paper():
    desk_();P=[paperp(None,i) for i in range(12)];b=emp((.95,.75,0));lathe([(.05,0),(.12,.02),(.13,.24)],DST(),b,20);K=light((-.9,.5,2.4),(0,.1,0),0,.1)
    def u(p,t):
        for i,e in enumerate(P): q=ease((t-.13*i)/.3);e.location=mix((.0,-1.5,1.5),(.06*sin(i*2.3),.1+.05*cos(i*1.7),.012*i+.01),q);e.rotation_euler=(1.*(1-q),0,.25*sin(i*1.9));e.hide_render=t<.13*i;hid(e,t<.13*i)
        camh(mix((.3,-1.9,1.5),(0,-1.4,1.7),ease(p)),(0,.1,.05),27,t,.005)
    return u
def candles(n,wide,seed):
    W_((.004,.005,.010),.4);floor((.05,.05,.06),.18);r=random.Random(seed);wx=mat('wax',(.80,.74,.62),.6);fl_=mat('flm',(1,.62,.20),.4,emit=9);F=[];pts=[(0,0)]
    while len(pts)<n:
        x,y=r.uniform(-wide,wide),r.uniform(.3,14)
        if abs(x)<.28*(y+3.6) and all((x-a)**2+(y-b)**2>.10 for a,b in pts): pts.append((x,y))
    bxs([(x,y,.10+.05*((i*7)%3),.075,.075,.20+.10*((i*7)%3)) for i,(x,y) in enumerate(pts)],wx)
    for i,(x,y) in enumerate(pts): F.append((sph((x,y,.27+.10*((i*7)%3)),(.028,.028,.06),fl_,seg=8),i,.27+.10*((i*7)%3)))
    K=[light((x,y,.7),(0,0,0),e,.3,(1,.62,.28),'POINT') for x,y,e in((0,.6,16),(-1.2,3,35),(1.3,4.,40),(0,8,90))];return F,K
def g_six():
    F,K=candles(150,3.2,4);T=text('6,000,000',(0,3.6,2.7),.62,WE(1.5),ext=.02)
    def u(p,t): [(setattr(o,'scale',(.028,.028,.06*(1+.25*sin(t*11+i*1.7))))) for o,i,z in F];T.scale=(1,1,1);T.location.y=3.6;camh(mix((0,-1.7,.55),(0,-2.7,1.25),ease(p)),(0,3,1.25),24,t,.004)
    return u
def g_lost():
    """morning after: ruins, white cloths at the windows"""
    W_((.55,.42,.40),1.,(1,.72,.45));floor((.28,.24,.21),.95);r=random.Random(8);L=[]
    for x,y,w,h in((-2.6,6,2.,3.4),(-.4,8,1.8,2.4),(1.9,6.5,2.1,3.8),(-4.4,9,2,4),(4.4,9,2.,3.)):
        for i in range(5): L.append((x-w/2+w*(i+.5)/5,y,(h*(.55+.45*r.random()))/2,w/5,1.,h*(.55+.45*r.random())))
    bxs(L,mat('rui',(.34,.27,.23),.95,noise=5));bxs([(x+.4*i,y-.52,z,.22,.03,.36) for x,y,z in((-3.,6,1.1),(1.4,6.5,1.2),(1.4,6.5,2.0)) for i in range(3)],BLK());F=[(box((x,y,z),(.5,.02,.6),WHT(),None,bev=0),i) for i,(x,y,z) in enumerate(((-2.6,5.4,1.75),(1.5,5.9,2.65),(2.3,5.9,1.75)))];bxs([(r.uniform(-3,3),r.uniform(1.5,5),.08,r.uniform(.1,.35),r.uniform(.1,.3),.2) for _ in range(70)],mat('rbb',(.40,.32,.27),.95));T=text('1945',(0,3,3.6),.6,WE(),ext=.02);light((5,4,5),(0,5,1),1600,1.5,(1,.68,.38));light((-4,-4,4),(0,4,1),260,1.5,COOL)
    def u(p,t): [setattr(o,'rotation_euler',(.15*sin(t*3+i),0,.06*sin(t*2+i))) for o,i in F];T.scale=(pops(t,.12),)*3;camh(mix((.5,-2.8,1.2),(0,-2.3,1.5),ease(p)),(0,4,1.9),24,t,.008)
    return u
def h_guess():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=teen((0,.2,0),0,0,'flat');Q=[text('?',(x,.3,z),.5,Y_(2),ext=.02) for x,z in((-.78,1.95),(.78,2.1),(0,2.62))];light((-1.8,-2.6,3.4),(0,.2,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.2,1.3),110,.4,COOL)
    def u(p,t): a=ease((t-.3)/.25);c.pose(la=(.3+.4*a,.2+.35*a),ra=(.3+.4*a,.2+.35*a),le=.4+1.5*a,re=.4+1.5*a,head=(0,.12*a,.1*sin(t*2)),brow=.3);c.live(t);[(setattr(o,'scale',(pops(t,.45+.2*i),)*3),setattr(o,'rotation_euler',(pi/2,.2*sin(t*4+i),0))) for i,o in enumerate(Q)];camh(mix((.3,-3.0,1.5),(0,-2.4,1.6),ease(p)),(0,.2,1.55),26,t,.008)
    return u
# ================================================================ OIL
def tank_(p=None):
    m=mat('tkg',(.17,.18,.16),.6);e=emp((0,0,0),p);box((0,0,.72),(1.7,2.5,.52),m,e,bev=.08);[box((d*.92,0,.42),(.42,2.8,.72),DST(),e,bev=.18) for d in(-1,1)];[[cyl((d*1.14,-1.0+.5*i,.38),.22,.05,m,e,(0,pi/2,0),v=20) for i in range(5)] for d in(-1,1)];cyl((0,.1,1.15),.62,.40,m,e,v=36,bev=.05);cyl((0,-1.05,1.18),.085,1.7,m,e,(pi/2,0,0));return e
def i_tank():
    mist();floor((.42,.40,.38),.95);e=tank_();e.rotation_euler=(0,0,.75);e.location=(0,1.6,0);G_=emp((0,.0,2.75));cyl((0,.03,0),.58,.05,BLK(),G_,(pi/2,0,0),v=48);tor((0,0,0),.58,.04,STEEL(),G_,(pi/2,0,0));text('E',(-.36,-.02,-.02),.22,RG(),G_,ext=.003);text('F',(.36,-.02,-.02),.22,WE(),G_,ext=.003);text('FUEL',(0,-.02,-.30),.13,WE(),G_,ext=.003);n=emp((0,-.03,-.12),G_);box((0,0,.20),(.03,.02,.42),RG(),n,bev=0);light((-4,-5,6),(0,1,1),1000,1,(1,.90,.78))
    def u(p,t): k=ease((t-.4)/1.1);n.rotation_euler=(0,.85-1.75*k+.05*sin(t*20)*(1-k),0);e.location=(.0,1.6+.0*t,.03*abs(sin(t*24))*(1-k));camh(mix((.7,-4.2,1.4),(0,-3.8,1.7),ease(p)),(0,.9,1.55),25,t,.008)
    return u
def derrick(x,y,k,p=None): e=emp((x,y,0),p);e.scale=(k,)*3;m=OAK();[cap((a*.42,b*.42,0),(a*.09,b*.09,2.2),.032,m,e) for a in(-1,1) for b in(-1,1)];[[cap((a*(.42-.33*z/2.2),-(.42-.33*z/2.2),z),(-a*(.42-.33*(z+.55)/2.2),-(.42-.33*(z+.55)/2.2),z+.55),.018,m,e) for a in(-1,1)] for z in(0,.55,1.1,1.6)];box((0,0,2.25),(.30,.30,.10),m,e);return e
def i_bar():
    W_((.02,.025,.04),.6);floor((.06,.06,.09),.3);B=[];X=[('USA',-.62,2.55,(.10,.32,.75)),('REST OF\nTHE WORLD',.62,1.50,(.34,.34,.38))]
    for s,x,h,c in X: b=emp((x,1.,0));cyl((0,0,.5),.42,1.,mat('oil'+s[:2],c,.35),b,v=40,bev=.004);B.append((b,h));[text(q,(x,.40,.14+.16*(len(s.split('\n'))-1-i)-.02),.15,WE(),ext=.003) for i,q in enumerate(s.split('\n'))]
    P=text('0%',(-.62,.5,2.8),.40,Y_(2),ext=.01);[derrick(x,3.6,k) for x,k in((-1.9,1.3),(-.5,1.5),(1.1,1.2),(2.2,1.4))];T=text('OIL, 1941',(0,.9,3.55),.32,WE(),ext=.01);light((-2.4,-3,4.4),(0,1,1.2),420,.5,WARM);light((3,-2,3),(0,1,1.2),180,.5,COOL)
    def u(p,t): k=ease((t-1.3)/1.4);[setattr(b,'scale',(1,1,max(.02,h*k))) for b,h in B];P.data.body='%d%%'%round(63*k);P.location.z=.25+2.55*k;camh(mix((.7,-4.2,1.2),(0,-3.8,1.8),ease(p)),(0,1,1.75),25,t,.008)
    return u
def i_none():
    W_((.02,.025,.04),.6);floor((.06,.06,.09),.3);b=emp((0,.4,0));m=mat('brl',(.24,.25,.24),.5,.3);cyl((0,0,.55),.36,1.1,m,b,v=40,bev=.02);[tor((0,0,z),.365,.02,m,b) for z in(.2,.55,.9)];tap=cyl((0,-.42,.32),.045,.16,STEEL(),b,(pi/2,0,0));d=sph((0,-.50,.3),(.035,.035,.05),mat('oild',(.01,.01,.012),.05));text('GERMANY',(0,-.375,.72),.15,WE(),b,ext=.003);lathe([(.12,0),(.20,.16)],STEEL(),emp((0,-.10,0)),28);T=text('ALMOST NONE',(0,.2,1.75),.27,RG(),ext=.01);light((-1.6,-2.4,3),(0,.3,.6),330,.3,WARM);light((2,-1.4,2),(0,.3,.6),70,.3,COOL)
    def u(p,t): q=(t*1.1)%1;d.location=(0,-.10,.27-.24*q*q) if q<.9 else (0,0,-9);T.scale=(pops(t,1.05),)*3;camh(mix((.4,-3.2,1.1),(0,-2.7,1.15),ease(p)),(0,.3,.95),26,t,.006)
    return u
def j_three():
    """map table: three big blocks slide in around one small one"""
    W_((.015,.017,.024),.5);box((0,1.2,.35),(4.6,4.6,.1),OAK(),None,bev=.02);box((0,1.2,.41),(4.3,4.3,.02),mat('mpp',(.62,.52,.34),.9,noise=4),None,bev=0);c=box((0,1.2,.56),(.55,.55,.28),mat('sml',(.12,.12,.13),.5),None,bev=.03);A=[]
    for s,to,fr,col,at in(('AMERICA',(-1.02,.75),(-4,-1),(.10,.30,.70),.68),('SOVIET UNION',(1.05,1.15),(4.5,1.8),(.62,.10,.06),1.32),('BRITISH EMPIRE',(-.65,2.15),(-3.,5.),(.10,.42,.24),2.35)):
        e=emp((0,0,.42));w=1.25 if len(s)>8 else 1.1;box((0,0,.32),(w,.75,.64),mat('bk'+s[:2],col,.5),e,bev=.04);[text(q,(0,-.39,.42-.17*i if ' ' in s else .32),.155,WE(),e,ext=.004) for i,q in enumerate(s.split(' '))];A.append((e,to,fr,at))
    light((-2,-2,4.6),(0,1.2,.4),420,.4,WARM);light((3,-.5,3),(0,1.2,.4),160,.5,COOL)
    def u(p,t):
        s=0
        for e,to,fr,at in A: q=ease((t-at+.2)/.35);e.location=(*mix((*fr,0),(*to,0),q)[:2],.42);s+=math.exp(-abs(t-at-.12)*10)
        c.location=(.03*sin(t*40)*min(1,s),1.2,.56);camh(mix((.6,-4.0,3.3),(0,-3.7,3.7),ease(p)),(0,1.25,.55),25,t,.006+.03*s)
    return u
def j_same():
    W_((.02,.022,.03),.5);floor((.10,.09,.08),.6);c=box((0,1.0,.3),(.6,.6,.6),mat('sml',(.12,.12,.13),.5),None,bev=.04);B=[box((x,y,1.3),(1.7,1.7,2.6),mat('bk'+k,col,.5),None,bev=.06) for x,y,k,col in((-1.75,1.6,'AM',(.10,.30,.70)),(1.75,1.6,'SO',(.62,.10,.06)),(0,3.2,'BR',(.10,.42,.24)))];light((-2,-3,4.6),(0,1.2,.6),480,.5,WARM);light((3,-2,3),(0,1.2,.6),180,.5,COOL)
    def u(p,t): k=.30*ease(t/1.0);B[0].location.x=-1.75+k;B[1].location.x=1.75-k;B[2].location.y=3.2-k;c.location.x=.02*sin(t*45);camh(mix((0,-2.4,.6),(0,-2.9,.75),ease(p)),(0,1.4,1.15),22,t,.008)
    return u
# ================================================================ RESISTANCE
def res_(kind):
    W_((.05,.075,.14),.9,(.16,.17,.24));floor((.10,.09,.085),.5);br=mat('brk',(.26,.11,.07),.9,noise=9)
    if kind=='w': r=random.Random(4);bxs([(-3+.62*i,3.4,.7+1.1*r.random(),.60,.5,1.4+2.2*r.random()) for i in range(11)],br);bxs([(r.uniform(-2,2),1.6+.3*r.random(),.2+.25*(i%3),.5,.35,.26) for i in range(20)],mat('brd',(.36,.28,.22),.95));s='WARSAW'
    if kind=='p': m=mat('eif',(.05,.05,.06),.8);e=emp((1.0,12,0));[tube([(a*2.2,b*2.2,0),(a*1.1,b*1.1,2.4),(a*.42,b*.42,5.4),(0,0,9)],.13,m,e) for a in(-1,1) for b in(-1,1)];[box((0,0,z),(w,w,.2),m,e) for z,w in((2.4,2.7),(4.6,1.4))];bxs([(x,6.,1.1,1.6,1,2.2) for x in(-3.4,3.4)],mat('par',(.32,.29,.26),.9));s='PARIS'
    if kind=='g': box((0,3.2,2.2),(9,.2,5),br,None,bev=0);box((1.0,3.08,1.7),(.8,.03,.9),mat('wng2',(1,.70,.32),.4,emit=1.6),None,bev=0);s='GERMANY'
    A=[civ((-.75,.8,0),.35,0),civ((0,.45,0),0,(1,3,2)['wpg'.index(kind)]),civ((.78,.85,0),-.35,2)];L=emp((0,-.05,-.40),A[1].elb[1]);cyl((0,0,-.06),.08,.16,mat('lmp',(1,.72,.32),.4,emit=5),L);[cyl((0,0,z),.095,.03,DST(),L) for z in(.03,-.15)];K=light((.35,-.2,1.2),(0,0,0),34,.12,(1,.68,.32),'POINT');light((-3,-3,4),(0,1.4,1.2),420,.6,(.55,.68,1));light((3,5,5),(0,9,3),900 if kind=='p' else 200,1.,(.6,.7,1));T=text(s,(0,.6,2.55),.40,WE(),ext=.012)
    def u(p,t): A[1].pose(ra=(1.3+.03*sin(t*2),.10),re=.5,brow=-.35);[a.pose(la=(.3,.1),ra=(.3,.1),brow=-.35,head=(0,0,(.25,0,-.25)[i])) for i,a in enumerate(A) if i!=1];[a.idle(t+i) for i,a in enumerate(A)];K.data.energy=34*(1+.12*sin(t*17));T.scale=(pops(t,.06),)*3;camh(mix((.4,-3.0,1.4),(0,-2.6,1.55),ease(p)),(0,.8,1.5),25,t,.008)
    return u
def k_war(): return res_('w')
def k_par(): return res_('p')
def k_ger(): return res_('g')
def leaf(p=None): e=emp((0,0,0),p);box((0,0,0),(.26,.36,.006),PAP(),e,bev=0);bxs([(0,.13-.04*i,.005,.19-.03*(i%3),.010,.002) for i in range(7)],mat('lin',(.25,.24,.22),.9),e);return e
def l_print():
    wroom();box((0,.75,.80),(2.2,.9,.07),OAK(),None,bev=.02);m=DST();cyl((0,.75,1.10),.20,.62,m,None,(0,pi/2,0),v=36);[box((x,.75,1.0),(.05,.4,.4),m,None,bev=.02) for x in(-.36,.36)];cr=emp((.46,.75,1.10));cap((0,0,0),(0,0,.24),.02,STEEL(),cr);cap((0,0,.24),(.14,0,.24),.03,OAK(),cr);S_=[leaf() for _ in range(9)];[setattr(e,'location',(-.75,.62,.84+.006*i)) for i,e in enumerate(S_[:5])];A=[civ((-.72,1.45,0),.2,1),civ((.72,1.45,0),-.2,0)];light((0,.5,2.8),(0,.8,.9),130,.15,(1,.76,.44));light((2,-1.8,2.4),(0,.8,1),60,.5,COOL)
    def u(p,t):
        w=t*7;cr.rotation_euler=(w,0,0);A[1].pose(ra=(1.2+.2*sin(w),-.15),re=.4,la=(1.,.0),head=(.25,0,0),brow=-.2);A[0].pose(la=(1.1,.05),ra=(1.1,-.05),le=.3,re=.3,head=(.28,0,.1*sin(t*2)));[a.idle(t+i) for i,a in enumerate(A)]
        for i,e in enumerate(S_[5:]): q=(t*1.2+i/4)%1;e.location=(-.0-.25*q,.55-.55*q,1.02-.18*q*q);e.rotation_euler=(.4*(1-q),0,.2*i)
        camh(mix((.5,-2.2,1.8),(.1,-1.6,1.75),ease(p)),(0,.9,1.2),25,t,.006)
    return u
def l_fall():
    """leaflets drift through an empty university hall, a white rose on the steps"""
    W_((.05,.06,.08),.7);floor((.34,.32,.29),.35);m=mat('uni',(.55,.52,.46),.85);bxs([(0,2.4+.42*i,.10+.18*i,4.,.42,.18+.0*i) for i in range(6)],m);bxs([(x,4.6,2.8,.42,.42,5.6) for x in(-2.4,-1.5,1.5,2.4)],m);box((0,5.6,3.),(9,.1,7),mat('unw',(.42,.40,.36),.9),None,bev=0);light((1.8,3.8,6.5),(0,1.5,0),620,.35,(1,.92,.78),'SPOT',.7);light((-2,-3,4),(0,1,1),620,.8,(.95,.95,1));r=random.Random(3);L=[(leaf(),r.uniform(-1.7,1.7),r.uniform(.4,3.4),r.random()) for _ in range(26)];R_=emp((.0,-.35,.06));g=mat('stm',(.10,.28,.08),.8);tube([(.02,.0,.0),(.25,.02,.03),(.62,.0,.0)],.018,g,R_);[sph((-.05+.035*cos(i*2.4),.045*sin(i*2.4),.03+.012*(i%3)),(.075-.004*i,.07-.004*i,.055),WHT(),R_,seg=14) for i in range(9)];sph((.30,.07,.02),(.09,.04,.012),g,R_)
    def u(p,t):
        for o,x,y,f in L: z=max(.02+.18*max(0,int((y-2.2)/.42)+1)*(y>2.2),4.6*f+1.-1.5*t);o.location=(x+.22*sin(t*2+f*9)*(z>.3),y,z);o.rotation_euler=(.6*sin(t*2.4+f*7)*(z>.3),.5*sin(t*2+f*5)*(z>.3),f*6)
        camh(mix((.3,-2.7,1.6),(.1,-2.1,.75),ease(p)),mix((0,2,1.7),(.1,.4,.45),ease(p)),25,t,.005)
    return u
# ================================================================ ANSWER
def m_no():
    W_((.02,.022,.035),.5);floor((.05,.05,.08),.3);f=emp((0,.4,1.62));box((0,0,0),(1.42,.10,2.62),BLK(),f,bev=.08);s=mat('scc',(.09,.16,.30),.3,emit=.6);box((0,-.055,0),(1.28,.01,2.44),s,f,bev=0);[text(q,(0,-.07,.75-.24*i),.20,WE(),f,ext=.002) for i,q in enumerate(('COOL','ALTERNATE','TIMELINE'))];[box((0,-.07,-.35-.26*i),(1.0-.2*i,.006,.10),mat('sbr',(.30,.42,.62),.4,emit=.6),f,bev=0) for i in range(3)];X=emp((0,-.10,.5),f);[box((0,0,0),(1.5,.03,.11),RG(),X,bev=.02,rot=(0,d*.75,0)) for d in(-1,1)];light((-2,-2.6,3.4),(0,.4,1.5),170,.4,WARM);light((2.2,-1.6,2.5),(0,.4,1.5),120,.4,COOL)
    def u(p,t): X.scale=(pops(t,.52,9),)*3;f.rotation_euler=(0,0,.10*sin(t*1.3));camh(mix((.4,-3.4,1.6),(0,-3.0,1.65),ease(p)),(0,.4,1.65),26,t,.006+.04*math.exp(-abs(t-.60)*9))
    return u
def m_grave():
    mist();floor((.24,.25,.23),.95);stone_field();[tree(x,16,2.,random.Random(i)) for i,x in enumerate((-6,6.5))];light((-5,-4,7),(0,5,0),900,2,(.85,.90,1));f=emp((.35,.55,.0));cap((0,-.1,.04),(.05,-.3,.05),.015,mat('stm',(.10,.28,.08),.8),f);[sph((.05+.03*cos(i*2.4),-.32+.03*sin(i*2.4),.07),(.06,.055,.045),WHT(),f,seg=12) for i in range(6)]
    def u(p,t): camh(mix((0,-1.9,.75),(0,-2.7,2.6),ease(p)),mix((0,3,.45),(0,5.5,.5),ease(p)),23,t,.005)
    return u
def n_school():
    classroom(False);ck=mat('chk',(.9,.9,.85),.9,emit=.7);text('ASK QUESTIONS',(0,3.45,2.58),.26,ck,ext=.002);text('THINK FOR YOURSELF',(0,3.45,2.28),.17,ck,ext=.002);A=[teen((-.72,1.7,0),.12,0,'grin'),teen((.08,1.35,0),0,1,'smirk'),teen((.85,1.75,0),-.12,2,'open')];light((-2.4,-2,4),(0,2,1.4),480,.5,(1,.92,.76));light((3,-1.5,3),(0,2,1.4),200,.5,(.8,.9,1))
    def u(p,t): A[2].pose(ra=(2.9,.1),re=.05);A[1].pose(la=(.4,.1),ra=(.9,.1),re=1.1);A[0].pose(la=(.3,.1),ra=(.3,.1),head=(0,0,-.3));[a.live(t+i) for i,a in enumerate(A)];A[2].talk(t);camh(mix((.5,-2.6,1.6),(0,-2.1,1.65),ease(p)),(0,1.6,1.62),25,t,.010)
    return u
def n_comm():
    W_((.03,.05,.10),.7);floor((.05,.06,.10),.3);c=teen((0,.5,0),0,1,'grin');f=phone(c.elb[0]);f.location=(0,-.12,-.36);B=[]
    for i,(x,z,w,s,col) in enumerate(((-.40,2.52,.80,'I AGREE',(.12,.40,.85)),(.36,2.22,.98,'I DISAGREE',(.85,.30,.12)),(-.55,1.92,.55,'WHY?',(.16,.60,.32)))): e=emp((x,-.1,z));box((0,.03,0),(w,.05,.27),mat('bb%d'%i,col,.4,emit=.5),e,bev=.02);text(s,(0,-.01,0),.14,WE(),e,ext=.003);B.append(e)
    light((-1.8,-2.6,3.4),(0,.4,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.4,1.3),130,.4,COOL)
    def u(p,t): c.pose(la=(1.3,-.05),le=.9,ra=(1.2,-.2),re=1.+.1*sin(t*14),head=(.16,0,0),look=(0,-.6));c.live(t);[(setattr(e,'scale',(pops(t,.05+.22*i),)*3),setattr(e.location,'z',e.location.z)) for i,e in enumerate(B)];camh(mix((.3,-3.6,1.5),(0,-3.2,1.65),ease(p)),(0,.3,1.60),26,t,.008)
    return u
def n_sun():
    W_((.35,.45,.72),1.,(1,.62,.36));clouds(26,6,6,(1,.74,.56));floor((.36,.33,.30),.8);g=gate(None,.95);g.location=(0,7.5,0);sph((1.0,30,5.0),2.4,mat('snn',(1,.72,.34),.4,emit=5));A=[teen((x,1.2,0),pi+r_,i) for i,(x,r_) in enumerate(((-.85,.15),(0,0),(.85,-.15)))];light((-4,-4,6),(0,2,1),620,1,(1,.86,.70));light((2,12,6),(0,2,1),1300,2,(1,.66,.34))
    def u(p,t): [a.walk(t+i*.2,1.3,.4) for i,a in enumerate(A)];[setattr(a.root.location,'y',.8+.45*t) for a in A];camh(mix((.4,-3.3,1.9),(0,-4.0,2.7),ease(p)),(0,4,1.85),24,t,.008)
    return u
def q_end():
    W_((.03,.04,.07),.6);floor((.07,.07,.10),.3);c=teen((0,.5,0),0,0,'flat');B=[]
    for x,s,col in((-.68,'YES',(.10,.50,.22)),(.68,'NO',(.62,.10,.07))): e=emp((x,-.25,.62));box((0,0,0),(.98,.16,.46),mat('bt'+s,col,.35,emit=.5),e,bev=.05);text(s,(0,-.09,0),.29,WE(2),e,ext=.006);B.append(e)
    light((-1.8,-2.6,3.4),(0,.4,1.3),240,.4,WARM);light((2.2,-1.5,2.4),(0,.4,1.3),120,.4,COOL)
    def u(p,t): k=[ease((t-1.2)/.12),ease((t-1.55)/.12)];[setattr(b,'scale',((pops(t,.10)*(1+.10*k[i]*(.5+.5*sin(t*9+i*3)))),)*3) for i,b in enumerate(B)];c.pose(ra=(1.35,-.05+.3*sin(t*2)) if t<1.1 else (.4,.35),re=.1 if t<1.1 else 1.5,la=(.3,.1) if t<1.1 else (.4,.35),le=.4 if t<1.1 else 1.5,head=(0,.05*sin(t*3),0),brow=.2);c.live(t);c.talk(t) if .1<t<1.9 else c.mouth('smirk');camh(mix((.2,-3.9,1.5),(0,-3.5,1.5),ease(p)),(0,.3,1.30),26,t,.007)
    return u
CUTS=[(0,a_globe,'cut'),(2.12,a_paper,'cut'),(4.60,a_real,'cut'),(7.58,b_model,'zoom'),(11.88,b_inside,'cut'),(14.90,b_size,'cut'),(16.38,d_block,'cut'),(20.06,d_sink,'cut'),(21.30,d_today,'whip'),(23.70,e_two,'zoom'),(24.98,e_fig,'cut'),(26.88,e_plate,'cut'),(29.40,e_out,'cut'),(30.56,e_home,'cut'),(32.92,f_school,'cut'),(37.28,f_book,'cut'),(39.45,g_paper,'cut'),(42.10,g_six,'cut'),(45.38,g_lost,'cut'),(47.68,h_guess,'cut'),(50.0,i_tank,'cut'),(52.66,i_bar,'cut'),(57.50,i_none,'cut'),(59.42,j_three,'cut'),(63.08,j_same,'cut'),(64.60,k_war,'cut'),(66.92,k_par,'cut'),(67.64,k_ger,'cut'),(69.26,l_print,'cut'),(71.80,l_fall,'cut'),(73.66,m_no,'cut'),(76.70,m_grave,'cut'),(79.20,n_school,'whip'),(80.56,n_comm,'cut'),(81.80,n_sun,'cut'),(84.04,q_end,'cut')]
END=87.0
