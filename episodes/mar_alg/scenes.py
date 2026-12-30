"""Morocco vs. Algeria, a 'who would win?' scenario with the animals from the football teams' nicknames. No leaders, no map of the disputed territory, no religion; the shirt shows no design from the real case."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
def _mod(n):
    s=importlib.util.spec_from_file_location(n,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../%s/scenes.py'%n));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
_ae=_mod('arg_eng');_um=_mod('usa_mexico');ball_=_ae.ball_;goal_=_ae.goal_;stad=_ae.stad
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
def shirt(p=None,k=1.,m=None):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=m or mat('shq',(.95,.55,.05),.8);box((0,0,0),(.52,.10,.66),m,e,bev=.04);[box((d*.34,0,.20),(.26,.10,.22),m,e,bev=.04,rot=(0,d*.35,0)) for d in(-1,1)];tor((0,0,.33),.10,.025,WHT(),e);text('10',(0,-.055,-.02),.26,WHT(),e,ext=.003);return e
def dunes(): daysky((.42,.60,.86));box((0,20,-.05),(70,60,.1),mat('snd',(.72,.46,.20),.95,noise=7),None,bev=0);[sph((x,y,-.25),(3.0,1.6,z),mat('snd2',(.66,.40,.16),.95,noise=5),None,seg=28) for x,y,z in((-4.2,9,2.),(-.6,11,1.7),(3.6,9.5,2.2),(6.5,12,2.6),(-7,13,2.4))]
# ================================================================ HOOK
def a_shirt():
    P=stad(False,60,3);a=lion((-.72,.9,0),.55,'flat',.92);b=fennec((.72,.9,0),-.55,'flat',.92);S_=shirt(None,.72);B=ball_(.14);T=[(big('SO MAD',(0,.3,3.05),.40,RDK(),.03),1.70,3.38),(big('CANCELLED!',(0,.2,3.05),.33,RDK(),.04),3.42,4.42),(big('OVER A SHIRT?!',(0,.3,2.50),.170,RDK(),.03),4.48,99)]
    def u(p,t):
        [setattr(o.location,'z',o.location.z*0+z0+.14*abs(sin(t*8+f))) for (o,f),z0 in zip(P,Z0)];pl=.14*sin(t*7);S_.location=(pl,.50,1.12+.03*sin(t*21));S_.rotation_euler=(0,.18*sin(t*7),0);S_.scale=(.72*(1+.10*abs(sin(t*7))),.72,.72)
        for c,d in((a,1),(b,-1)): c.root.location.x=-.72*d+pl*.8;c.pose(la=(1.35,-.35*d),ra=(1.35,-.35*d),le=.15,re=.15,brow=-.9,lid=.25,lean=.22*d*sin(t*7),head=(0,0,.12*sin(t*9)),look=(d*.7,0));c.idle(1.);c.mouth('open' if (sin(t*6)*d)>0 else 'flat')
        B.location=(.9-.8*t,.0,.14+.25*abs(sin(t*4)));B.rotation_euler=(0,-t*8,0);titles(T,t);k=ease(t/1.5);z=ease((t-4.3)/.25);camh(mix(mix((-2.2,-1.0,.35),(0,-2.75,1.55),k),(0,-1.75,1.35),z),mix(mix((0,.7,1.2),(0,.7,1.66),k),(0,.6,1.62),z),mix(24,26,k),t,.012+.06*math.exp(-abs(t-3.55)*8))
    Z0=[o.location.z for o,_ in P];return u
def b_vs():
    ring_();a=lion((-.56,.45,0),.4,'flat',1.0);m=fennec((.56,.45,0),-.4,'flat',1.0);T=[(big('MOROCCO',(-.50,.3,2.82),.205,MAT_()),.15,99),(big('ALGERIA',(.50,.3,2.82),.215,DZT()),.95,99),(big('WHO WINS?!',(0,.3,3.14),.34,Y_(2.3),.03),2.62,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];titles(T,t);a_=mix(1.0,0,ease(t/2.4));camh((3.0*sin(a_),.45-3.15*cos(a_),mix(.6,1.7,ease(t/2.4))),(0,.4,1.80),26,t,.012+.05*math.exp(-abs(t-2.8)*8))
    return u
def b_beef():
    room((.24,.05,.05));a=lion((-.50,.7,0),.5,'flat',.98);m=fennec((.50,.7,0),-.5,'flat',.98);bk=mat('stm_',(.92,.92,.94),1,alpha=.6);S_=[sph((0,0,-9),.1,bk,None,seg=12) for _ in range(20)];T=[(big('JUST A SCENARIO',(0,.3,2.98),.215,WE(1.9),.02),.08,1.55),(big('BEEF: REAL',(0,.3,2.98),.33,RG(),.03),1.60,99)];key3((0,.5,1.5),1.05)
    def u(p,t):
        z=.35*ease((t-1.5)/.3);[(c.pose(la=(.3,.25),ra=(.3,.25),le=.9,re=.9,brow=-.9,lid=.3,lean=.10*z,look=(d*.7,0)),c.idle(1.),setattr(c.root.location,'x',-d*(.50-.10*z)+.012*sin(t*40)*(t>1.5))) for c,d in((a,1),(m,-1))]
        for i,o in enumerate(S_): d=-1 if i%2 else 1;s=1 if i%4<2 else -1;k=(t*1.5+i/20)%1;o.location=(d*.45+s*(.36+.5*k),.55,1.72+.25*k);o.scale=(.03+.10*k,)*3
        titles(T,t);camh(mix((0,-3.0,2.6),(0,-2.15,1.45),ease(p)),(0,.5,1.78),26,t,.008+.05*math.exp(-abs(t-1.7)*8))
    return u
# ================================================================ BORDER
def c_gate():
    W_((.45,.50,.60),1.,(.85,.80,.72));light((-3,-4,5),(0,1.,1),620,.8,(1,.88,.70));light((3,-3,3),(0,1,1),240,.8,(.7,.8,1));box((0,20,-.05),(60,60,.1),mat('dirt',(.42,.30,.18),.95,noise=8),None,bev=0);[box((d*1.18,1.4,1.05),(.34,.4,2.1),mat('pil',(.62,.56,.48),.85,noise=6),None,bev=.03) for d in(-1,1)];gm=mat('gt',(.10,.13,.15),.5)
    for d in(-1,1): [cap((d*(.10+.18*i),1.3,.1),(d*(.10+.18*i),1.3,1.9),.026,gm) for i in range(6)];[cap((d*.06,1.3,z),(d*1.02,1.3,z),.03,gm) for z in(.25,1.0,1.75)]
    lk=emp((0,1.16,1.0));box((0,0,0),(.30,.12,.26),mat('lck',(.85,.60,.12),.3,.8),lk,bev=.03);tor((0,0,.15),.10,.03,STEEL(),lk,(pi/2,0,0));tube([(-.7+1.4*i/24,-.03,.05+.14*cos(i/24*2*pi*1.0)) for i in range(25)],.028,STEEL(),lk);cb=emp((.55,1.0,1.55));[cap((0,0,0),(.42*cos(a),0,.42*sin(a)),.004,WHT(),cb) for a in[i*pi/6 for i in range(12)]];[tor((0,0,0),q,.003,WHT(),cb,(pi/2,0,0)) for q in(.13,.24,.35)];sp=emp((.55,.95,1.55));sph((0,0,0),(.05,.04,.06),BLK(),sp,seg=12);[cap((0,0,0),(d*.10,-.01,.05-.05*j),.007,BLK(),sp) for d in(-1,1) for j in range(3)]
    T=[(big('BORDER: CLOSED',(0,.8,2.92),.235,RDK(),.03),.50,1.55),(big('SINCE',(0,.8,3.10),.22,BLK(),.02),1.56,99)];N=[big(str(y),(0,.8,2.72),.42,RDK(),.03) for y in(2026,2020,2014,2008,2002,1998,1994)]
    def u(p,t): titles(T,t);k=min(6,int(max(0,t-1.58)/.13));[setattr(o,'scale',((1.12 if i==6 else 1.) if (t>1.58 and i==k) else .001,)*3) for i,o in enumerate(N)];lk.location.z=1.0+.25*math.exp(-max(0,t-.05)*7)*abs(cos(t*14));lk.rotation_euler=(0,.08*sin(t*9)*math.exp(-t),0);sp.location.z=1.55-.25*abs(sin(t*2));camh(mix((.35,.35,1.0),(0,-2.9,1.35),ease(t/1.3)),mix((0,1.3,1.02),(0,1.0,1.72),ease(t/1.3)),26,t,.007+.05*math.exp(-abs(t-2.45)*8))
    return u
def c_born():
    room((.10,.20,.34));cr=emp((0,.7,0));wd=mat('crb_',(.75,.52,.28),.6);[box((0,y,.62),(1.5,.06,.08),wd,cr,bev=.02) for y in(-.42,.42)];[cap((-.70+.20*i,y,.05),(-.70+.20*i,y,.62),.025,wd,cr) for i in range(8) for y in(-.42,.42)];box((0,0,.28),(1.4,.8,.18),WHT(),cr,bev=.05);A=[lion((-.33,.72,.30),.15,'flat',.52),fennec((.33,.72,.30),-.15,'flat',.52)];pc=[]
    for c in A: e=emp((0,-.52,.10),c.head);tor((0,-.02,0),.085,.026,mat('pcf',(.2,.7,1),.4),e,(pi/2,0,0));sph((0,.0,0),(.12,.03,.09),mat('pcg',(1,.45,.65),.4),e,seg=16);pc.append(e)
    T=[(big('YOU?',(0,.3,2.42),.42,Y_(2.3),.02),.55,1.12),(big('NOT EVEN BORN!',(0,.3,2.42),.180,RG(),.03),1.16,99)];key3((0,.6,1.2),1.05)
    def u(p,t): cr.rotation_euler=(0,.05*sin(t*5),0);[(c.pose(la=(1.7+.5*sin(t*11+i),.5),ra=(1.7-.5*sin(t*11+i),.5),le=.5,re=.5,brow=.8,look=(0,.3)),c.idle(1.),setattr(c.root,'rotation_euler',(0,.05*sin(t*5),.15*(1-2*i)))) for i,c in enumerate(A)];[setattr(e,'scale',(1+.10*sin(t*16+i),)*3) for i,e in enumerate(pc)];titles(T,t);camh(mix((.4,-1.3,2.7),(0,-2.1,1.45),ease(p)),(0,.6,1.32),26,t,.008)
    return u
def c_silent():
    W_((.02,.03,.08),.6);floor((.08,.09,.16),.3);a=lion((-.42,.7,0),-1.05,'flat',.98);m=fennec((.42,.7,0),1.05,'flat',.98);light((-2,-2.6,3),(-.4,.7,1.3),260,.5,(1,.8,.7));light((2,-2.6,3),(.4,.7,1.3),260,.5,(.7,.85,1));bb=[]
    for x in(-.62,.62): e=emp((x,.2,2.32));box((0,0,0),(.62,.05,.34),WHT(),e,bev=.10);[sph((-.16+.16*i,-.035,0),(.04,.02,.04),DST(),e,seg=12) for i in range(3)];bb.append(e)
    T=[(big('SILENT TREATMENT',(0,.2,2.92),.20,WE(1.9),.02),.45,1.12),(big('LONGEST EVER!',(0,.2,2.92),.255,RG(),.03),1.16,99)]
    def u(p,t): [(cross_(c,head=(-.10,0,0),look=(0,.2)),c.idle(1.)) for c in(a,m)];[setattr(e,'scale',(pops(t,.15+.2*i)*(1+.03*sin(t*8+i)),)*3) for i,e in enumerate(bb)];titles(T,t);camh(mix((0,-1.6,.55),(0,-2.7,1.5),ease(t/1.2)),(0,.6,1.76),26,t,.007)
    return u
# ================================================================ TANKS
def d_tank():
    dunes();A=tanks(mat('tka',(.05,.30,.12),.5),45,5,0,2.6,.20,.46,.74);B=tanks(mat('tkm',(.55,.03,.05),.5),27,3,0,2.6,.20,.46,.74);b=fennec((.62,.25,0),0,'smirk',.60);a=lion((-.72,.25,0),0,'open',.60);T=[(big('ROUND 1',(0,.6,3.02),.36,RDK(),.02),.05,1.12),(big('ALGERIA: ~1,500',(.62,.8,2.40),.165,mat('gdk2',(.0,.30,.08),.5,emit=.3),.03),1.18,3.32),(big('MOROCCO: <1,000',(-.42,.8,2.55),.165,RDK(),.03),3.36,4.85),(big('YIKES.',(0,.6,3.02),.42,BLK(),.03),4.90,99)]
    def u(p,t):
        [setattr(e,'location',(.95+.46*(i%5-2),2.4+.74*(i//5)+5*(1-ease((t-1.0-.02*(i//5))/.6)),.012*abs(sin(t*25+f)))) for e,f,i in A];[setattr(e,'location',(-1.05+.46*(i%3-1),2.4+.74*(i//3)+7*(1-ease((t-3.2-.02*(i//3))/.6)),.012*abs(sin(t*25+f)))) for e,f,i in B]
        cross_(b,look=(-.7*(t>3.5),0));b.idle(1.);a.pose(la=(.4,.2),ra=(.4,.2) if t<4.8 else (2.2,.3),le=.5,re=.5,brow=.6,look=(.8,0));a.idle(1.);a.mouth('flat' if t<3.4 else 'open');titles(T,t);k=ease((t-3.0)/.4);z=ease((t-4.3)/.4);camh(mix(mix(mix((2.2,-1.2,.4),(1.0,-2.0,1.3),ease(t/1.8)),(-1.5,-1.8,.8),k),(0,-3.0,2.1),z),mix(mix((.7,1.5,1.25),(-.5,1.4,1.42),k),(0,1.4,1.45),z),27,t,.012)
    return u
# ================================================================ SKY
def _cl(n=9): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(n)]
def _cm(C,t,v=9): [(setattr(o,'location',((-1.9 if i%2 else 1.9)+.5*sin(i*3),9-((i*1.7+t*v)%13),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def _sky(): W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1))
NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
def e_su():
    _sky();C=_cl();J=jet(None,.92);b=fennec((0,.10,.16),0,'smirk',.60,True);b.root.parent=J;b.root.location=(0,.10,.16);K=jet(None,.42);T=[(big('ROUND 2',(0,.6,3.02),.36,RDK(),.02),.05,1.35),(big('STEALTH JETS',(0,.6,3.02),.27,NV2(),.03),2.55,3.45),(big('FIRST IN AFRICA!',(0,.6,3.02),.225,RDK(),.03),3.50,5.00),(big('+1000 AURA',(0,.6,3.02),.31,mat('gdk',(.75,.38,.0),.4,emit=.5),.03),5.04,99)]
    def u(p,t):
        _cm(C,t,11);r=2*pi*ease((t-2.6)/.8);J.location=(.08*sin(t*2),1.5+4*(1-ease(t/.8)),1.05);J.rotation_euler=(-.08,.14*sin(t*2.2)+r,.12*sin(t));K.location=(1.15,2.9,1.75+.08*sin(t*3));K.rotation_euler=(-.08,-.2,0);(b.pose(la=(1.4,.8),ra=(1.4,.8),le=.2,re=.2,brow=-.2) if t<5 else cross_(b));b.idle(1.);titles(T,t);q=ease((t-1.2)/2.);w=ease((t-4.9)/.25);a_=mix(-1.7,.1,q);camh(mix((3.5*sin(a_),1.4-3.9*cos(a_),mix(1.9,1.3,q)),(0,-1.6,1.5),w),mix((0,1.2,1.74),(0,1.3,1.98),w),mix(28,27,w),t,.014)
    return u
def e_f16():
    room((.30,.07,.05));a=lion((-.62,.7,0),.35,'open',.92);bx=emp((.42,.95,0));m=mat('crd',(.62,.42,.20),.85,noise=8);[box(p_,s_,m,bx,bev=.01) for p_,s_ in(((0,-.45,.38),(1.1,.04,.76)),((0,.45,.38),(1.1,.04,.76)),((-.55,0,.38),(.04,.9,.76)),((.55,0,.38),(.04,.9,.76)))];text('ON ORDER',(0,-.48,.46),.17,RDK(),bx,ext=.003);text('F-16',(0,-.48,.22),.20,BLK(),bx,ext=.003);J=jet(None,.42);C=Conf(40,3,.8);T=[(big('MOROCCO?',(0,.3,3.02),.33,MAT_(),.02),.05,1.60),(big('BRAND NEW F-16s!',(0,.3,3.02),.215,SKT(),.03),1.66,3.02),(big('RESPECT.',(0,.3,3.02),.36,Y_(2.3),.03),3.06,99)];key3((0,.6,1.3),1.05)
    def u(p,t): o=ease((t-1.45)/.5);J.location=(.42,.95,mix(.35,1.85,o)+.05*sin(t*4)*o);J.rotation_euler=(-.25*o,.15*sin(t*3)*o,.45);J.scale=(.42*mix(.4,1,o),)*3;bx.rotation_euler=(0,.05*sin(t*30)*(1-o)*(t>.6),0);a.pose(la=(2.4,.5) if t>1.5 else (.9,.3),ra=(2.4,.5) if t>1.5 else (.9,.3),le=.2,re=.2,brow=.5 if t<3 else -.2,look=(.7,.3));a.idle(1.);a.mouth('open' if t<3 else 'smirk');(C(t-1.5) if t>1.5 else C(-9));titles(T,t);camh(mix((1.5,-1.7,.6),(0,-2.7,1.5),ease(t/2.)),(-.05,.7,1.72),26,t,.009+.05*math.exp(-abs(t-1.6)*8))
    return u
# ================================================================ MONEY
def f_money():
    W_((.02,.06,.05),.6);floor((.05,.12,.09),.3);g=mat('cng_',(1,.66,.12),.22,.9);cn=lambda x,y,z,r=.17:cyl((x,y,z),r,.055,g,None,bev=.012,v=28);A=[]
    for q,(x0,n) in enumerate(((-.86,1),(.22,4))):
        for j in range(n):
            for i in range(14): A.append((cn(x0+((j%2)*.42-.21*(n>1)),1.0+.40*(j//2),-9),.03+.080*i,(.2 if q else .2)+1.95*(j>0)*0+(.32*j if q else 0)+.02*i+1.55))
    a=lion((-.52,.15,0),.0,'flat',.62);b=fennec((.88,.15,0),0,'grin',.62,True);T=[(big('ROUND 3',(0,.6,2.88),.36,Y_(2.3),.02),.05,1.45),(big('ARMY BUDGET',(0,.6,2.88),.27,WE(1.9),.02),1.50,2.44),(big('4X MORE!',(0,.6,2.88),.42,DZT(),.03),2.50,99)];key3((0,.7,1.1),1.15)
    def u(p,t): [setattr(o.location,'z',z+2.5*max(0,1-(t-d)/.22)**2 if t>d else -9) for o,z,d in A];cross_(b);b.idle(1.);b.mouth('grin');a.pose(la=(.3,.1),ra=(1.2,.7),le=.4,re=1.2,brow=.7,look=(.8,.2));a.idle(1.);titles(T,t);camh(mix((-.9,-1.6,.5),(0,-2.7,1.6),ease(t/2.4)),(0,.7,mix(1.15,1.50,ease(t/2.4))),26,t,.009+.04*math.exp(-abs(t-2.6)*8))
    return u
def f_cook():
    room((.34,.10,.03));P=emp((0,.7,.55));lathe([(.02,0),(.66,0),(.76,.10),(.78,.62),(.84,.66),(.74,.66),(.70,.12),(.02,.08)],mat('pot',(.10,.11,.13),.3,.6),P,44);cyl((0,0,.52),.72,.03,mat('sup',(.85,.30,.05),.25),P);a=lion((0,.7,.30),0,'open',.90);D=sweat(a);sg=shades(a.head,True);sg.location.y=-.04;box((0,.7,.20),(1.5,1.1,.40),DST(),None,bev=.03);key3((0,.5,1.4),1.05);T=[(big('COOKED?',(0,.4,3.04),.38,RG(),.02),.55,1.55),(big('NOT SO FAST!',(0,.4,3.04),.29,Y_(2.3),.03),1.60,99)]
    def u(p,t): n=t>1.45;k=ease((t-1.45)/.25);sg.scale=(1 if n else .001,)*3;sg.location.z=1.0*(1-k);a.root.location.z=.30+.05*sin(t*11)*(not n)+.10*k;(cross_(a,head=(-.1,0,0)) if n else a.pose(la=(2.6,.5+.2*sin(t*15)),ra=(2.6,.5-.2*sin(t*15)),le=.3,re=.3,brow=.7));a.idle(1.);a.mouth('smirk' if n else 'open');drip(D,t if not n else -9);titles(T,t);camh(mix(mix((-.9,-1.9,2.5),(-.3,-2.4,1.8),ease(t/1.4)),(0,-1.85,1.35),k),(0,.5,mix(1.74,1.80,k)),26,t,.009+.05*math.exp(-abs(t-1.6)*8))
    return u
# ================================================================ TERRAIN
def g_map():
    dunes();[peak((-3.+1.0*i,3.6+.5*(i%2),-.15),1.15,2.0+.5*((i*3)%4)/3,60+i,.70) for i in range(7)];[peak((-3.4+1.1*i,5.0,-.15),1.4,2.6+.4*(i%3),80+i,.66) for i in range(7)];S_=mat('snd');T=[(big('MOUNTAINS!',(0,2.4,3.75),.46,NV2(),.03),.62,1.75),(big('THE SAHARA!',(0,8.0,5.35),.62,RDK(),.04),2.0,99)];a=lion((0,1.1,0),pi,'smirk',.62)
    def u(p,t): cross_(a);a.idle(1.);titles(T,t);k=ease((t-1.35)/.75);camh(mix(mix((-.5,-2.4,1.2),(0,-2.0,2.0),ease(t/1.3)),(0,1.2,5.0),k),mix((0,2.4,1.9),(0,8.6,2.9),k),mix(26,27,k),t,.012)
    return u
def g_sand():
    dunes();e=emp((0,1.1,0));tk=emp((0,0,0),e);tank2(tk,mat('tka',(.05,.30,.12),.5),.50,1);b=fennec((0,0,.60),0,'open',.70);b.root.parent=e;b.root.location=(0,.05,.60);D=sweat(b);r=random.Random(3);g=mat('snd');Q=[(sph((0,0,-9),(.03,.03,.03),g,None,seg=8),r.uniform(-1.5,1.5),r.uniform(-.4,1.6),r.random(),r.uniform(.8,1.5)) for _ in range(90)];hp=sph((0,1.1,-.30),(1.6,1.6,.42),mat('snd2'),None,seg=30);T=[(big('TANKS HATE SAND',(0,.4,3.02),.225,RDK(),.02),.08,1.18),(big("IT'S EVERYWHERE!",(0,.4,3.02),.215,BLK(),.03),1.60,99)]
    def u(p,t): k=min(1,t/2.6);e.location=(.02*sin(t*38),1.1,-.16*k);e.rotation_euler=(.10*k,.16*k+.02*sin(t*30),.55);hp.scale=(1.6,1.6,.30+.16*k);b.root.rotation_euler=(0,0,-.55);b.pose(la=(2.3,.4+.3*sin(t*17)),ra=(2.3,.4-.3*sin(t*17)),le=.3,re=.3,brow=.7);b.idle(1.);drip(D,t);[setattr(o,'location',(((x+3.0*t*v+9)%3.4)-1.7,y,.1+2.6*f+.1*sin(t*9+f*9))) for o,x,y,f,v in Q];titles(T,t);camh(mix((1.5,-1.7,.55),(.1,-2.8,1.6),ease(p)),(0,.9,1.70),27,t,.014)
    return u
# ================================================================ FRIENDS
def h_squad():
    W_((.02,.025,.06),.6);floor((.12,.12,.2),.3);a=lion((-.92,.50,0),.35,'smirk',.84);u_=am((-.42,1.30,0),.15,'smirk',.98,True);f_=fra((-1.45,1.35,0),.3,'smirk',.90);n=fennec((.72,.50,0),-.35,'smirk',.86);b=bear_((1.20,1.35,0),-.15,'flat',1.06);cr=emp((.98,.0,0));box((0,0,.22),(.62,.42,.44),mat('crt',(.30,.34,.12),.8),cr,bev=.03);text('BIG ORDER',(0,-.22,.24),.095,WHT(),cr,ext=.003);light((-2.2,-2.6,3.4),(-.5,.9,1.2),420,.5,(1,.65,.55));light((2.4,-2.4,3.),(.5,.9,1.2),420,.5,(.55,1,.65));light((0,3.8,3),(0,1,1.4),420,.6,(.8,.8,1));T=[(big('BESTIES',(-.4,.4,3.02),.34,Y_(2.3),.02),1.0,1.56),(big('AMERICA!',(-.4,.4,3.02),.29,SKT(),.02),1.62,2.12),(big('FRANCE!',(-.5,.4,3.02),.30,FRB(),.02),2.16,2.66),(big('RUSSIA!',(.55,.4,3.02),.32,NKT(),.02),4.36,4.80),(big('UH OH.',(0,.4,3.10),.42,RG(),.03),4.84,99)]
    def u(p,t):
        for c,d in((u_,1.60),(f_,2.12),(b,4.34)): k=ease((t-d)/.18);hid(c.root,t<d-.02);c.root.location.z=1.6*(1-k);cross_(c,brow=-.6);c.idle(1.)
        cr.scale=(pops(t,3.5,9),)*3;e=t>4.7;a.pose(la=(.4,.1),ra=(.95,.6),le=.4,re=.9,brow=-.3 if not e else .7,look=(0,0) if not e else (.9,0));n.pose(ra=(.4,.1),la=(.95,.6),re=.4,le=.9,brow=-.3,look=(0,0));[(c.idle(1.),c.mouth('smirk' if not(e and c is a) else 'open')) for c in(a,n)]
        titles(T,t);k=ease((t-2.6)/.3);z=ease((t-4.65)/.3);camh(mix(mix(mix((.3,-2.4,.7),(-.6,-2.6,1.4),ease(t/1.6)),(1.3,-2.2,.8),k),(0,-3.6,1.75),z),mix(mix((-.75,.8,1.70),(.75,.8,1.70),k),(0,.8,1.72),z),27,t,.010+.07*sum(math.exp(-abs(t-x)*10) for x in(1.78,2.30,4.52)))
    return u
def bear_(*a,**k): return _mod('rus_usa').bear(*a,**k)
def j_quiet():
    """serious part: a closed fence at night with a lantern on each side, no jokes"""
    W_((.012,.016,.036),.5,(.05,.05,.10));box((0,20,-.05),(60,60,.1),mat('drt2',(.10,.09,.09),.95,noise=8),None,bev=0);m=STEEL();ys=[.35+.9*i for i in range(10)];[cap((0,y,0),(0,y,1.25),.028,m) for y in ys];[cap((0,.35,z),(0,8.3,z),.010,m) for z in(.25,.5,.75,1.,1.2)];L=[]
    for d in(-1,1):
        e=emp((d*.48,.75,0));box((0,0,.03),(.26,.26,.06),DST(),e,bev=.01);box((0,0,.44),(.28,.28,.05),DST(),e,bev=.02);[cap((dx*.10,dy*.10,.05),(dx*.10,dy*.10,.43),.012,DST(),e) for dx in(-1,1) for dy in(-1,1)];tor((0,0,.52),.07,.012,DST(),e,(pi/2,0,0));f=sph((0,0,.20),(.045,.045,.10),mat('flm',(1,.52,.12),.4,emit=9),e,seg=12);L.append((f,light((d*.48,.55,.35),(d*.48,.8,.1),34,.08,(1,.58,.22)),d));light((d*.48,.95,.8),(d*.3,1.6,.3),20,.2,(1,.58,.22))
    light((0,-2.6,3.),(0,2,.5),34,.8,(.55,.65,1));T=big('NOBODY WINS',(0,.2,1.80),.235,WE(1.4))
    def u(p,t): [(setattr(f,'scale',(.045*(1+.1*sin(t*13+d)),.045,.10*(1+.14*sin(t*11+d*2)))),setattr(l.data,'energy',34*(1+.15*sin(t*12+d*2)))) for f,l,d in L];T.scale=(pops(t,5.12,5),)*3;camh(mix((-.65,-1.7,.80),(0,-2.5,1.05),ease(p)),mix((.05,.8,.55),(0,1.,.95),ease(p)),26,t,.003)
    return u
def m_end():
    ring_();a=lion((-.56,.55,0),.35,'smirk',1.0);n=fennec((.56,.55,0),-.35,'smirk',1.0);T=[(big('NO FRIENDS.',(0,.3,3.24),.30,WE(1.9),.02),.70,1.30),(big('1 VS 1',(0,.3,3.24),.46,Y_(2.3),.03),1.34,3.05),(big('WHO YOU GOT?',(0,.3,3.24),.275,Y_(2.3),.02),3.10,99),(big('MOROCCO?',(-.50,.3,2.86),.19,MAT_()),1.92,99),(big('ALGERIA?',(.50,.3,2.86),.20,DZT()),2.62,99)];La=light((-.56,-.8,4.6),(-.56,.6,.6),0,.15,(1,.6,.5),'SPOT',.36);Lb=light((.56,-.8,4.6),(.56,.6,.6),0,.15,(.6,1,.7),'SPOT',.36)
    def u(p,t):
        A=1.88<t<2.56;B=2.56<=t<3.08;La.data.energy=900*A+450*(t>3.08);Lb.data.energy=900*B+450*(t>3.08)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((0,-1.3,3.9),(0,-2.85,1.7),ease(t/1.7)),(0,.5,mix(1.2,1.84,ease(t/1.7))),26,t,.010)
    return u
CUTS=[(0,a_shirt,'cut'),(5.82,b_vs,'whip'),(9.34,b_beef,'cut'),(12.38,c_gate,'whip'),(14.74,c_born,'cut'),(16.96,c_silent,'cut'),(18.64,d_tank,'whip'),(24.42,e_su,'whip'),(31.30,e_f16,'cut'),(35.02,f_money,'whip'),(39.32,f_cook,'cut'),(42.12,g_map,'whip'),(45.08,g_sand,'cut'),(47.92,h_squad,'whip'),(53.50,j_quiet,'black'),(59.30,m_end,'whip')]
END=63.75
