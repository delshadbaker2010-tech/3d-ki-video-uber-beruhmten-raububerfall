"""UK vs. Argentina, a 'who would win?' scenario about the islands both claim. No leaders, neutral wording ("the islands"), both countries in the same colour on the map; the part about 1982 is serious."""
import sys,os,importlib.util
def _load(n,p): s=importlib.util.spec_from_file_location(n,os.path.join(os.path.dirname(os.path.abspath(__file__)),p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
du=_load('duel','../duel.py');globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
import geo
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
def isle():
    s=seaday(.05);g=mat('ilg',(.16,.34,.09),.95,noise=8);r=mat('ilr',(.42,.38,.32),.95,noise=6);sph((0,4.2,-.72),(3.6,3.9,1.05),r,None,seg=48);sph((0,4.4,-.60),(3.3,3.55,1.02),g,None,seg=48);return s
def zi(x,y): q=1-(x/3.3)**2-((y-4.4)/3.55)**2;return -.60+1.02*math.sqrt(max(0,q))
def pcrowd(n,seed,x=2.0,y0=2.0,y1=4.2,k=.42):
    r=random.Random(seed);P=[]
    while len(P)<n:
        a,b=r.uniform(-x,x),r.uniform(y0,y1)
        if zi(a,b)>.12 and all((p.loc.x-a)**2+(p.loc.y-b)**2>.10 for p in P): P.append(Pingu((a,b,zi(a,b)-.02),k*r.uniform(.9,1.1),r.uniform(-.5,.5),f=r.random()*6))
    return P
# ================================================================ HOOK
def a_peng():
    s=isle();P=pcrowd(30,4);z0=zi(0,1.75);hero=Pingu((0,1.55,z0-.04),.62);u_=gbr((-1.0,1.75,.02),.5,'grin',.60);a_=agn((1.0,1.75,.02),-.5,'grin',.60);T=[(big('PENGUINS!',(0,.8,2.55),.32,BLK(),.03),1.54,2.95),(big('WANT THEM!',(0,.8,2.55),.32,RDK(),.03),3.60,5.10),(big('BRO, WHAT?!',(0,.8,2.55),.255,RDK(),.03),5.16,99)]
    def u(p,t):
        s.set(t);o=t>2.95;z=t>5.12;[q.go(t,.10 if t<3 else .03,1.,.5 if t<3 else .2,abs(sin(t*8+q.f))*(t<3)) for q in P];hero.go(t if not z else 5.12,.08 if not o else 0,1.4 if not z else 0,.6 if not z else 0,1 if z else abs(sin(t*7))*(not o),(.7*sin(t*7) if o and not z else 0));hero.root.location.x=.10*sin(t*15)*(o and not z);hero.root.scale=(.62*(1+.12*abs(sin(t*15))*(o and not z)),.62,.62)
        k=ease((t-2.95)/.3)
        for c,d in((u_,-1),(a_,1)): c.root.location=(d*mix(3.4,.72,k),1.60,mix(-.5,zi(.72,1.62)-.03,k));c.root.rotation_euler=(0,0,-d*1.1);c.pose(la=(1.45,.0),ra=(1.45,.0),le=.15,re=.15,brow=-.3+.3*sin(t*12),head=(.1*sin(t*15),0,0));c.idle(1.);c.mouth('open' if sin(t*12+d)>0 else 'grin')
        titles(T,t);w=ease((t-5.05)/.18);camh(mix(mix(mix((.35,-.1,.95),(0,-2.6,1.55),ease((t-.5)/1.3)),(0,-2.0,1.45),ease((t-2.9)/.4)),(0,-.10,1.05),w),mix(mix((0,1.6,.90),(0,1.8,1.12),ease((t-.5)/1.3)),(0,1.55,1.13),w),27+3*w,t,.009+.04*math.exp(-abs(t-3.2)*7))
        T[2][0].location=(0,.8,1.47);T[2][0].scale=(T[2][0].scale[0]*.35,)*3
    return u
def b_vs():
    ring_();a=gbr((-.56,.45,0),.4,'flat',.98);m=agn((.56,.45,0),-.4,'flat',.98);T=[(big('THE UK',(-.52,.3,2.90),.28,GBT()),.10,99),(big('ARGENTINA',(.50,.3,2.90),.20,AGT()),1.02,99),(big('WHO WINS?!',(0,.3,3.24),.34,Y_(2.3),.03),3.05,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];titles(T,t);a_=mix(-1.1,0,ease(t/2.6));camh((3.1*sin(a_),.45-3.2*cos(a_),mix(.5,1.7,ease(t/2.6))),(0,.4,1.82),26,t,.012+.05*math.exp(-abs(t-3.2)*8))
    return u
def b_again():
    room((.05,.10,.09));box((0,.30,.80),(2.7,1.0,.08),OAK(),None,bev=.03);[cyl((x,y,.38),.05,.76,OAK()) for x in(-1.2,1.2) for y in(-.1,.7)];a=gbr((-.62,1.15,0),.25,'flat',.92);b=agn((.62,1.15,0),-.25,'smirk',.92);cu=emp((-.45,.35,.88));lathe([(.02,0),(.06,0),(.12,.05),(.135,.15),(.12,.15),(.10,.05)],WHT(),cu,24);tor((.15,0,.08),.045,.014,WHT(),cu,(pi/2,0,0));cyl((0,0,.12),.115,.01,mat('tea',(.30,.10,.02),.1),cu);F=[]
    for i in range(6): e=emp((.42,.22,.86+.062*i));box((0,0,0),(.72,.50,.055),mat('fdr%d'%(i%2),((.75,.52,.20),(.62,.40,.14))[i%2],.8),e,bev=.012);F.append(e)
    text('AGAIN',(0,-.258,-.022),.052,BLK(),F[5],ext=.002);[text('AGAIN',(0,-.258,-.022),.05,BLK(),F[i],ext=.002) for i in range(5)];T=[(big('JUST A SCENARIO',(0,.3,2.92),.20,WE(1.9),.02),.08,.95),(big('BUT ARGENTINA...',(0,.3,2.92),.21,AGT(),.02),1.12,2.55),(big('AGAIN!',(0,.3,2.92),.46,RG(),.03),2.62,3.70),(big('BEEF UNLOCKED!',(0,.3,2.92),.25,RG(),.03),3.76,99)];key3((0,.8,1.5),1.1);St=[sph((0,0,-9),(.022,.022,.03),mat('tea'),None,seg=8) for _ in range(14)]
    def u(p,t):
        for i,e in enumerate(F): d=1.15+.28*i;e.location.z=.86+.062*i+1.8*max(0,1-(t-d)/.18)**2 if t>d else -9
        o=t>2.62;w=t>3.72;a.pose(la=(.6,.1) if not w else (1.35,.1),ra=(1.75,.05) if not o else (1.2,.6),le=.5 if not w else 1.5,re=1.5 if not o else 1.,brow=-.2 if not o else (.9 if not w else -.9),lid=.5*(not o),look=(.8*o,.2));a.idle(1.);a.mouth('flat' if not o else ('open' if not w else 'flat'));cu.location=(-.45,.72,1.40+.02*sin(t*4)) if not o else mix((-.45,.72,1.40),(-.45,.25,.84),min(1,((t-2.62)/.3)**2));cu.rotation_euler=(0,0,0) if not o else (0,1.5*ease((t-2.62)/.3),0)
        c=t-2.62;r=random.Random(5);[setattr(q,'location',(-.45+r.uniform(-.4,.4)*c*2,.6-r.uniform(.2,1.4)*c,1.35+r.uniform(.3,1.2)*c-3*c*c) if c>0 else (0,0,-9)) for q in St]
        b.pose(la=(1.2+.7*abs(sin((t-1.15)*11)),.1) if 1.1<t<2.9 else ((.95,-.55) if not w else (1.35,.1)),ra=(1.2+.7*abs(cos((t-1.15)*11)),.1) if 1.1<t<2.9 else ((.95,-.55) if not w else (1.35,.1)),le=.7 if t<2.9 else 1.6,re=.7 if t<2.9 else 1.6,brow=-.4,look=(-.7,.1));b.idle(1.);b.mouth('grin' if not w else 'flat');titles(T,t);camh(mix(mix((-.75,-1.2,1.75),(0,-2.7,1.9),ease((t-.9)/.5)),(0,-2.35,1.8),ease((t-3.7)/.25)),mix((-.55,1.,1.50),(0,.8,1.82),ease((t-.9)/.5)),27,t,.008+.05*math.exp(-abs(t-2.65)*8))
    return u
# ================================================================ ROUNDS
def c_money():
    W_((.02,.05,.07),.6);floor((.05,.09,.13),.3);g=mat('cng_',(1,.66,.12),.22,.9);cn=lambda x,y,z,r=.13:cyl((x,y,z),r,.045,g,None,bev=.010,v=24);A=[]
    for j in range(20):
        for i in range(9): A.append((cn(-1.00+.30*(j%5),1.0+.32*(j//5),-9),.03+.062*i,1.62+.045*j+.012*i))
    A+=[(cn(.58,1.0,-9),.03+.062*i,1.62+.01*i) for i in range(9)];a=gbr((-.72,.10,0),0,'smirk',.62);sg=shades(a.head,True);b=agn((.80,.10,0),0,'flat',.60);r=random.Random(5);N=[(box((0,0,-9),(.24,.01,.12),mat('nte',(.10,.45,.16),.7),None,bev=0),r.uniform(-1.3,.4),r.random()*6,r.uniform(0,.5)) for _ in range(20)];key3((0,.7,1.1),1.15);T=[(big('ROUND 1',(0,.6,2.80),.36,Y_(2.3),.02),.05,1.60),(big('20X MORE!',(0,.6,2.80),.38,GBT(),.03),2.30,3.62),(big('RICH KID!',(0,.6,2.80),.36,Y_(2.4),.03),3.68,99)]
    def u(p,t):
        [setattr(o.location,'z',z+2.5*max(0,1-(t-d)/.2)**2 if t>d else -9) for o,z,d in A];c=t-3.5;[(setattr(o,'location',(x+.12*sin(t*4+f),1.2+.25*sin(f),3.4-1.7*(c-d)) if c>d else (0,0,-9)),setattr(o,'rotation_euler',(t*3+f,.6*sin(t*4+f),f))) for o,x,f,d in N]
        cross_(a);a.idle(1.);a.mouth('grin' if t>2.3 else 'smirk');sg.scale=(1 if t>3.65 else .001,)*3;b.pose(la=(.3,.1),ra=(1.2,.7),le=.4,re=1.2,brow=.7,look=(-.8,.2));b.idle(1.);titles(T,t);camh(mix(mix((1.0,-1.5,.45),(0,-2.7,1.6),ease(t/1.8)),(0,-2.55,2.15),ease((t-2.2)/.6)),(0,.8,mix(1.15,1.46,ease(t/1.8))),26,t,.009+.04*math.exp(-abs(t-2.4)*8))
    return u
def d_sea():
    s=seaday(.07);A=[carrier(None,.62),carrier(None,.62)];a=gbr((.1,-.25,.62),0,'smirk',.62);a.root.parent=A[0];T=[(big('ROUND 2',(-.50,.5,1.80),.22,RDK(),.02),.05,1.60),(big('2 GIANT CARRIERS!',(0,.5,2.90),.215,RDK(),.03),2.55,99)]
    def u(p,t):
        s.set(t)
        for i,(o,x,y) in enumerate(zip(A,(-.62,.92),(2.0,3.2))): o.location=(x,y+7*(1-ease((t-.7-.9*i)/1.2))-.12*t,.05+.03*sin(t*2+i));o.rotation_euler=(.015*sin(t*2+i),.02*sin(t*1.6+i),0)
        cross_(a) if t<2.6 else a.pose(la=(.4,.1),ra=(2.35,-.55),le=.4,re=1.6,brow=-.2);a.idle(1.);titles(T,t);k=ease((t-1.2)/1.6);camh(mix((-1.5,-1.2,.32),(0,-2.7,2.2),k),mix((-.4,2.2,1.05),(.05,2.4,1.25),k),27,t,.014)
    return u
def d_zero():
    s=seaday(.05);D=emp((0,.9,0));y=mat('dky',(1,.70,.05),.3);sph((0,.05,.14),(.62,.85,.36),y,D,seg=36);sph((0,-.72,.56),(.30,.30,.29),y,D,seg=28);lathe([(.0,-.16),(.10,-.06),(.12,.02)],mat('dko',(1,.33,.04),.4),D,18).location=(0,-1.02,.52);D.children[-1].rotation_euler=(-pi/2,0,0);[sph((d*.13,-.97,.64),(.045,.03,.055),BLK(),D,seg=12) for d in(-1,1)];b=agn((0,.10,.42),0,'flat',.66);b.root.parent=D;T=[(big('ARGENTINA: 0',(0,.4,2.35),.255,RDK(),.03),.82,1.22),(big('COOKED.',(0,.4,2.35),.40,BLK(),.03),1.26,99)]
    def u(p,t): s.set(t);D.location=(0,1.0,.04*sin(t*3));D.rotation_euler=(.05*sin(t*3),.09*sin(t*2.3),.15*sin(t*1.5));b.pose(la=(.8,.6),ra=(.8,.6),le=.6,re=.6,brow=.6);b.idle(1.);b.mouth('flat');titles(T,t);camh(mix((.9,-1.7,1.5),(0,-2.4,1.1),ease(p)),(0,.8,1.18),27,t,.007)
    return u
def _cl(n=9): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(n)]
def _cm(C,t,v=9): [(setattr(o,'location',((-2.2 if i%2 else 2.2)+.5*sin(i*3),9.5-((i*1.7+t*v)%8.5),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def _sky(): W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1))
def e_f16():
    _sky();C=_cl();J=[(jet(None,.86 if i==0 else .42),((0,1.3,1.05),(-1.0,2.7,1.5),(1.0,2.7,1.5),(-.75,3.6,2.1),(.75,3.6,2.1))[i],i) for i in range(5)];a=agn((0,.10,.16),0,'grin',.68);a.root.parent=J[0][0];T=[(big('ROUND 3',(0,.6,2.96),.36,RDK(),.02),.05,2.10),(big('NEW F-16s!',(0,.6,2.96),.32,NV2(),.03),3.10,4.10),(big('RESPECT!',(0,.6,2.96),.34,RDK(),.03),4.62,99)]
    def u(p,t):
        _cm(C,t)
        for o,(x,y,q),i in J: k=ease((t-(.10 if i==0 else 2.6)-.12*i)/.6);o.location=(x+.06*sin(t*3+i),mix(-4.5,y,k),q+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i),0)
        (yes(a) if t>3.0 and t<4.5 else a.pose(la=(.8,.3),ra=(2.3,-.5) if t>4.5 else (.8,.3),le=.5,re=1.5 if t>4.5 else .5,brow=.1));a.idle(1.);a.mouth('grin');titles(T,t);q=ease((t-.2)/1.4);camh(mix((0,-2.7,.9),(0,-2.9,1.8),q),mix((0,2.0,1.9),(0,1.2,1.68),q),27,t,.014)
    return u
def e_stealth():
    W_((.03,.05,.14),.8,(.20,.20,.34));clouds(26,8,5,(.20,.22,.32));light((-4,-5,7),(0,2,1),600,.8,(.7,.82,1));light((3,-3,1),(0,2,1),260,1,(1,.6,.4));C=_cl();J=[(jet(None,.86 if i==0 else .42),((0,1.3,1.05),(-1.0,2.7,1.6),(1.0,2.7,1.6))[i],i) for i in range(3)];dk=mat('stl',(.035,.040,.050),.5)
    for o,_,_ in J:
        for q in o.children_recursive:
            if q.type=='MESH' and q.data.materials: q.data.materials.clear();q.data.materials.append(dk)
    a=gbr((0,.10,.16),0,'smirk',.70);sg=shades(a.head,True);a.root.parent=J[0][0];T=[(big('BUT THE UK...',(0,.6,2.96),.26,GBT(),.02),.06,1.0),(big('STEALTH!',(0,.6,2.96),.38,WE(2.),.03),1.06,2.1),(big('+1000 AURA',(0,.6,2.96),.31,Y_(2.4),.03),2.18,99)]
    def u(p,t):
        _cm(C,t);r_=2*pi*ease((t-1.35)/.7)
        for o,(x,y,q),i in J: k=ease((t-(.05 if i==0 else .85)-.12*i)/.25);o.location=(x+.06*sin(t*3+i),y,mix(-5,q,k)+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i)+(r_ if i==0 else 0),0)
        cross_(a);a.idle(1.);sg.scale=(1 if t>2.1 else .001,)*3;titles(T,t);y=ease((t-2.0)/.3);camh(mix(mix((1.6,-2.0,1.0),(0,-2.9,1.8),ease((t-.5)/1.)),(-.2,-1.9,1.55),y),mix((0,1.2,1.66),(0,1.2,1.92),y),27,t,.014)
    return u
# ================================================================ PLOT TWISTS
def g_win():
    W_((.03,.02,.06),.6);floor((.12,.08,.14),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(.76,.36,(.5,.5,.55))))];m=gbr((0,.9,.62),0,'grin',.84);g=agn((.78,.9,.36),-.3,'flat',.78);c=cup(None,.62);C=Conf(60,3,.9);T=[(big('EASY WIN?',(0,.4,3.14),.32,Y_(2.3),.02),.12,1.62),(big('PLOT TWIST.',(.68,.55,2.66),.150,RG(),.02),2.14,99)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.62;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));yes(m);m.idle(1.);m.mouth('flat' if n else 'grin');c.location=(0,.80,2.42+(0 if n else .08*abs(sin(t*9))));(g.pose(la=(.95,-.55),ra=(1.9,-.35),le=1.7,re=2.1,brow=-.3,lid=.4,look=(0,.5)) if n else cross_(g,look=(-.6,.2),lid=.4));g.idle(1.);g.mouth('smirk' if n else 'flat');titles(T,t);k=ease((t-1.5)/.22);camh(mix(mix((.6,-2.2,.6),(0,-2.7,1.6),ease(t/1.2)),(.78,-1.35,1.62),k),mix((0,.7,1.84),(.68,.7,1.94),k),27,t,.008)
    return u
def g_map():
    W_((.03,.05,.10),.7);w=5.6;o,pos=geo.world_map('ukar',('United Kingdom','Argentina','Falkland Islands'),.45,w,3400,(-95,25,-60,68));sc=[(c/255)**2.2 for c in geo.SEA];box((0,.014,0),(30,.02,30),mat('seab',sc,.6,emit=.45),None,bev=0);o.location=(0,0,0);A=Vector(pos(-68.5,-52.0,-.05));F=Vector(pos(-59.3,-51.7,-.05));U_=Vector(pos(-2.,52.,-.05));light((-2,-5,3),(0,0,0),420,1.2);0
    q_=Pingu((F.x,F.y-.05,F.z+.03),.20);P=[U_.lerp(Vector(pos(-27,8,-.06)),i/13) for i in range(13)]+[Vector(pos(-27,8,-.06)).lerp(Vector(pos(-42,-38,-.06)),i/16) for i in range(16)]+[Vector(pos(-42,-38,-.06)).lerp(F,i/8) for i in range(9)];D=[sph(p,.040,Y_(2.4),None,seg=10) for p in P];d2=[sph(A.lerp(F,(i+.5)/5),.022,AGT(),None,seg=10) for i in range(5)]
    T=[(big('THE ISLANDS',(F.x+.02,-.12,F.z-.26),.105,WE(2.),.01),.35,1.10),(big('300 MILES',(F.x+.30,-.14,F.z+.42),.17,AGT(),.02),1.72,2.90),(big('8000 MILES!!',(0,-.16,3.35),.46,Y_(2.4),.04),3.36,99),(big('UK',(U_.x-.50,-.12,U_.z+.02),.30,WE(2.),.03),3.02,99)]
    def u(p,t):
        q_.go(t,.02);[setattr(x,'scale',(.022 if t>1.35+.09*i else .0001,)*3) for i,x in enumerate(d2)];[setattr(x,'scale',(.040 if t>3.02+.026*i else .0001,)*3) for i,x in enumerate(D)];titles(T,t);k=ease((t-2.88)/.45);q=ease(t/1.0);C0=Vector((F.x-.05,0,F.z+.12));camh(mix(mix((0,-6.2,.2),(C0.x+.25,-2.7,C0.z+.05),q),(0,-6.6,.35),k),mix(mix((0,0,.2),C0,q),(0,0,.35),k),24,t,.008+.05*math.exp(-abs(t-3.4)*6))
    return u
def g_snack():
    s=seaday(.08);bt=boat_(None,.85);a=gbr((0,.05,.12),0,'flat',.86);a.root.parent=bt;S_=emp((0,0,0));br=mat('brd',(.80,.52,.22),.85);[box((0,0,z),(.30,.24,h),m,S_,bev=.02) for z,h,m in((0,.06,br),(.05,.03,mat('let',(.15,.55,.08),.7)),(.08,.03,mat('chs',(1,.70,.10),.5)),(.12,.06,br))];D=sweat(a);T=[(big('SNACK BREAK!',(0,.5,2.72),.255,RDK(),.03),.45,99)]
    def u(p,t): s.set(t);bt.location=(0,1.,.07+.05*sin(t*3));bt.rotation_euler=(.06*sin(t*3),.08*sin(t*2.2),.2);z=.10*abs(sin(t*9));a.pose(la=(.9,.5),ra=(1.95,-.12),le=.5,re=1.45,brow=.5,lid=.35,head=(.06*sin(t*9),0,0));a.idle(1.);a.mouth('open' if sin(t*18)>0 else 'flat');S_.location=(.13,.50,1.04+.04*sin(t*9));S_.rotation_euler=(.3,0,.3);drip(D,t);titles(T,t);camh(mix((1.,-1.5,2.0),(0,-2.2,1.45),ease(p)),(0,.9,1.52),27,t,.008)
    return u
def h_vote():
    s=isle();r=random.Random(3);B=emp((0,1.55,zi(0,1.55)));box((0,0,.36),(.62,.46,.72),mat('bbx',(.93,.93,.95),.5),B,bev=.03);box((0,-.02,.73),(.34,.05,.02),BLK(),B,bev=0);text('VOTE',(0,-.24,.32),.20,BLK(),B,ext=.004);A=[]
    for i in range(46):
        x,y=r.uniform(-2.0,2.0),r.uniform(2.1,4.0);A.append((pawn(r.choice('swrbygo'),(x,y,zi(x,y)-.02),.78),zi(x,y)-.02,r.random()*6))
    V=[box((0,0,-9),(.26,.01,.18),PAP(),None,bev=0) for _ in range(7)];P=Pingu((.72,1.50,zi(.72,1.5)-.02),.52,-.3);P2=Pingu((-.72,1.50,zi(.72,1.5)-.02),.52,.3,f=2);T=[(big('THEY VOTED!',(0,.6,2.62),.285,BLK(),.03),1.58,2.28),(big('99.8%',(0,.6,2.62),.52,RDK(),.04),2.34,4.50),(big('UK!!',(0,.6,2.62),.56,NV2(),.04),4.56,99)]
    def u(p,t):
        s.set(t);j=.16 if t>4.5 else .03;[setattr(o.location,'z',z+j*abs(sin(t*8+f))) for o,z,f in A];P.go(t,.10*(t>4.5),1.,.5*(t>4.5),0);P2.go(t,.10*(t>4.5),1.,.5*(t>4.5),0)
        for i,v in enumerate(V): q=(t-1.3-.35*i)/.45;v.location=(.06*sin(i*2),1.52,B.location.z+.72+1.3*(1-q)) if 0<q<1.05 else (0,0,-9);v.rotation_euler=(.2,.5*(1-q),0)
        titles(T,t);camh(mix(mix((1.7,-.6,2.6),(0,-2.5,1.5),ease(t/1.7)),(0,-2.75,1.6),ease((t-4.4)/.3)),mix((0,2.2,.7),(0,1.8,1.28),ease(t/1.7)),27,t,.008+.04*math.exp(-abs(t-4.6)*8))
    return u
def h_three():
    s=isle();A=[];z=zi(0,1.6);[A.append((pawn(c,(x,1.6,z),1.25),i)) for i,(c,x) in enumerate((('y',-.52),('g',0),('o',.52)))];S_=[]
    for i,x in enumerate((-.52,0,.52)): e=emp((x,1.42,z+.62));cap((0,0,0),(0,0,.42),.018,OAK(),e);box((0,-.01,.52),(.40,.03,.24),WHT(),e,bev=.02);text('NO',(0,-.03,.46),.14,mat('rdn',(.65,.02,.02),.5),e,ext=.003);S_.append(e)
    P=[Pingu((x,2.35,zi(x,2.35)-.02),.50,-.4*x,f=i) for i,x in enumerate((-1.2,-.62,0,.62,1.2))];T=[(big('ONLY 3!',(0,.6,2.42),.29,RDK(),.03),.38,1.50),(big('...NO.',(0,.6,2.52),.36,BLK(),.02),1.54,99)]
    def u(p,t): s.set(t);[setattr(e.location,'z',z+.62+.05*sin(t*6+i)) for i,e in enumerate(S_)];[q.go(t,0,.3,0,0,-.5*q.loc.x) for q in P];titles(T,t);camh(mix((-1.,-1.2,1.3),(0,-2.0,1.35),ease(p)),(0,1.6,1.30),27,t,.007)
    return u
def h_arg():
    daysky((.30,.55,.90));lawn((.22,.46,.10));a=agn((0,.8,0),0,'flat',.98);F,f=flg('ar',None,1.,2.0);F.location=(-1.25,1.5,0);T=[(big('ARGENTINA:',(0,.4,3.02),.24,BLK(),.02),.05,.80),(big("DOESN'T COUNT!",(0,.4,3.02),.235,RDK(),.03),.84,99)]
    def u(p,t): cross_(a,head=(0,0,.35*sin(t*11)),look=(0,0));a.idle(1.);a.mouth('open' if sin(t*15)>0 else 'flat');f.rotation_euler.z=.2*sin(t*7);titles(T,t);camh(mix((.8,-1.6,.8),(0,-2.3,1.7),ease(p)),(0,.8,1.85),27,t,.007+.03*math.exp(-abs(t-.9)*8))
    return u
def j_quiet():
    """serious part: many small candles on a dark shore, quiet sea behind them, no figures, no jokes"""
    W_((.008,.012,.028),.55,(.03,.045,.09));s=Sea(cy=14,w=46,d=20,amp=.05,col=(.01,.03,.06));box((0,.5,-.06),(30,8,.2),mat('shd',(.030,.034,.038),.95,noise=8),None,bev=0);r=random.Random(6);w=mat('wax',(.80,.74,.62),.6,emit=.10);f=mat('flm',(1,.62,.20),.4,emit=9);C=[]
    for j in range(8):
        for i in range(9): x=(i-4)*.42+.21*(j%2)+r.uniform(-.06,.06);y=.2+.46*j+r.uniform(-.06,.06);h=r.uniform(.12,.22);cyl((x,y,.04+h/2),.040,h,w,None,v=14);C.append((sph((x,y,.09+h),(.019,.019,.038),f,None,seg=10),r.random()*6))
    [light((x,y,.55),(x,y,0),5,.25,(1,.60,.28)) for x in(-1.2,0,1.2) for y in(.6,1.9,3.2)];T=[(big('1982',(0,1.6,1.85),.42,WE(1.3),.02),.55,2.55),(big('NOBODY WINS',(0,1.6,1.85),.25,WE(1.4),.02),5.0,99)]
    def u(p,t): s.set(t*.5);[setattr(o,'scale',(.019,.019,.038*(1+.18*sin(t*7+q)))) for o,q in C];titles(T,t);camh(mix((-.5,-1.5,.75),(.0,-2.3,1.45),ease(p)),mix((0,1.8,.75),(0,1.8,1.10),ease(p)),27,t,.003)
    return u
def m_end():
    ring_();a=gbr((-.56,.55,0),.35,'smirk',.98);n=agn((.56,.55,0),-.35,'smirk',.98);T=[(big('1 VS 1',(0,.3,3.30),.46,Y_(2.3),.03),.50,2.20),(big('WHO YOU GOT?',(0,.3,3.30),.275,Y_(2.3),.02),2.26,99),(big('THE UK?',(-.52,.3,2.92),.24,GBT()),1.24,99),(big('ARGENTINA?',(.50,.3,2.92),.18,AGT()),1.66,99)];La=light((-.56,-.8,4.6),(-.56,.6,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((.56,-.8,4.6),(.56,.6,.6),0,.15,(.6,.95,1),'SPOT',.36);P=Pingu((0,.10,0),.42)
    def u(p,t):
        A=1.20<t<1.62;B=1.62<=t<2.20;La.data.energy=900*A+450*(t>2.2);Lb.data.energy=900*B+450*(t>2.2);P.go(t,.05,1.,.3,abs(sin(t*9)),-.6 if A else (.6 if B else 0))
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((-1.3,-1.6,.5),(0,-2.95,1.7),ease(t/1.)),(0,.5,mix(1.5,1.88,ease(t/1.))),26,t,.010)
    return u
CUTS=[(0,a_peng,'cut'),(6.38,b_vs,'whip'),(10.52,b_again,'cut'),(15.25,c_money,'whip'),(19.82,d_sea,'whip'),(24.80,d_zero,'cut'),(26.52,e_f16,'whip'),(31.68,e_stealth,'flash'),(35.80,g_win,'whip'),(38.86,g_map,'zoom'),(43.76,g_snack,'cut'),(45.28,h_vote,'whip'),(50.42,h_three,'cut'),(52.42,h_arg,'whip'),(53.94,j_quiet,'black'),(59.98,m_end,'whip')]
END=63.8
