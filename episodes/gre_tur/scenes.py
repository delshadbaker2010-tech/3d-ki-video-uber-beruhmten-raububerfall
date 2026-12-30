"""Greece vs. Turkey, a 'who would win?' scenario. Generic fighters, no leaders, no map of the disputed waters. The 1996 deaths are one short, quiet line without figures."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
RK=(.42,.36,.28)
# ================================================================ HOOK
def a_rock():
    s=night_();rock((0,1.2,-.1),.82,RK);g=gre((-.50,1.0,.48),.8,'flat',.86);u_=tur((.50,1.0,.48),-.8,'flat',.86);T=[big('ALMOST WAR',(0,.4,3.02),.30,RG(),.03),big('OVER A ROCK?!',(0,.4,3.02),.25,Y_(2.3),.02)];L=light((0,-3,4.),(0,1.2,1.2),0,.5,(.75,.85,1))
    def u(p,t):
        s.set(t);L.data.energy=1300*((t%.95)<.06 or .11<(t%.95)<.16);[(cross_(c,brow=-.75,lid=.3,lean=-.14,look=(0,0)),c.idle(1.)) for c in(g,u_)];T[0].scale=(pops(t,.35) if t<1.86 else .001,)*3;grow(T[1],t,1.90);k=ease((t-1.86)/.3);camh(mix(mix((.7,-1.5,1.3),(.2,-1.9,1.5),ease(p)),(0,-3.6,1.7),k),mix((0,1.0,1.85),(0,1.0,1.55),k),27,t,.012+.05*math.exp(-abs(t-2.28)*8))
    return u
def a_goat():
    s=seaday();rock((0,1.0,-.1),.8,RK);e,H,J=goat(None,1.35);e.location=(-.10,.85,.45);e2,H2,J2=goat(None,.8);e2.location=(.78,1.35,.45);e2.rotation_euler=(0,0,.6);T=big('MEHHH',(0,.4,2.62),.40,RDK(),.03)
    def u(p,t): s.set(t);[setattr(j,'location',(.025*sin(t*14+i),-.17,-.13-.02*abs(sin(t*14)))) for i,j in enumerate((J,J2))];H.rotation_euler=(0,.12*sin(t*3),.15*sin(t*2));H2.rotation_euler=(.1*sin(t*4),0,.4*sin(t*3));grow(T,t,.40);camh(mix((.3,-1.9,1.3),(0,-1.45,1.6),ease(p)),(-.05,.7,1.66),27,t,.008)
    return u
def b_vs():
    ring_();a=gre((-.54,.45,0),.4,'flat',.98);m=tur((.54,.45,0),-.4,'flat',.98);T=[big('GREECE',(-.50,.3,2.66),.235,GRT()),big('TURKEY',(.50,.3,2.66),.235,TRT()),big('WHO WINS?!',(0,.3,3.02),.34,Y_(2.3),.03)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.05);grow(T[1],t,.65);grow(T[2],t,2.06);camh(mix((-.6,-1.7,1.1),(0,-2.65,1.65),ease(t/1.6)),(0,.4,1.72),26,t,.012+.05*math.exp(-abs(t-2.12)*8))
    return u
def b_note():
    room((.06,.18,.26));a=gre((-.52,.95,0),.15,'smirk',.90);m=tur((.52,.95,0),-.15,'smirk',.90);e=emp((0,.42,1.02));box((0,0,0),(1.62,.04,.72),PAP(),e,bev=.03);Q=[text('JUST A SCENARIO',(0,-.03,.17),.150,BLK(),e,ext=.004),text('THE FACTS: REAL',(0,-.03,-.14),.150,REDM(),e,ext=.004)];T=big('NO CAP',(0,.4,2.86),.40,Y_(2.3),.03);key3((0,.5,1.5),1.05)
    def u(p,t): [(c.pose(la=(1.05,.0),ra=(1.05,.0),le=.7,re=.7,brow=.1,lid=.15,look=(0,-.1),head=(.10*max(0,sin(t*8))*(t>1.9),0,0)),c.idle(1.)) for c in(a,m)];e.rotation_euler=(0,.03*sin(t*4),0);[setattr(o,'scale',(pops(t,d),)*3) for o,d in zip(Q,(.10,1.1))];grow(T,t,2.0);camh(mix((.3,-2.1,1.4),(0,-2.35,1.55),ease(p)),(0,.6,1.62),26,t,.006)
    return u
# ================================================================ SOLDIERS
def c_sold():
    W_((.02,.03,.055),.7);floor((.12,.15,.22),.5);A=[(pawn('b',(-.98+.23*(i%3),.3+.32*(i//3),0),.74),.72+.03*i) for i in range(6)]+[(pawn('r',(.10+.23*(i%4),.2+.32*(i//4),0),.74),1.35+.045*i) for i in range(14)];T=[big('ROUND 1',(0,.95,.02),.34,Y_(2.3),.02),big('GREECE',(-.62,1.5,1.95),.20,GRT()),big('TURKEY',(.50,1.5,1.95),.20,TRT()),big('MORE THAN 2X',(0,1.5,2.46),.29,RG(),.03)];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.74*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];T[0].rotation_euler=(0,0,0);T[0].scale=(pops(t,.05) if t<.70 else .001,)*3;grow(T[1],t,1.5);grow(T[2],t,1.5);grow(T[3],t,1.80);k=ease((t-1.45)/.35);camh(mix((0,.25,3.4),(0,-2.35,1.55),k),mix((0,.75,.1),(0,.9,1.22),k),mix(24,26,k),t,.007+.05*math.exp(-abs(t-1.85)*8))
    return u
def c_cook():
    room((.34,.10,.03));P=emp((0,.7,.62));lathe([(.02,0),(.62,0),(.72,.10),(.74,.62),(.80,.66),(.70,.66),(.66,.12),(.02,.08)],mat('pot',(.10,.11,.13),.3,.6),P,44);cyl((0,0,.52),.68,.03,mat('sup',(.85,.30,.05),.25),P);e=gre((0,.7,.42),0,'open',.92);D=sweat(e);F=[sph((0,0,0),(.09,.09,.16),mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10) for _ in range(9)];T=big('COOKED?',(0,.4,3.02),.38,RG(),.03);box((0,.7,.22),(1.5,1.1,.44),DST(),None,bev=.03);key3((0,.5,1.4),1.05)
    def u(p,t): e.pose(la=(2.6,.45+.2*sin(t*15)),ra=(2.6,.45-.2*sin(t*15)),le=.3,re=.3,brow=.6);e.idle(1.);e.root.location.z=.42+.05*sin(t*11);drip(D,t);[(setattr(o,'location',(-.60+.15*i,.12,.50+.02*sin(t*20+i))),setattr(o,'scale',(.08,.08,.13+.05*sin(t*23+i*2)))) for i,o in enumerate(F)];grow(T,t,.40);k=ease((t-.45)/.35);camh(mix((.5,-.9,3.5),(0,-2.4,1.5),k),mix((0,.6,1.2),(0,.5,1.72),k),26,t,.010)
    return u
# ================================================================ TANKS
def d_hold():
    room((.04,.12,.34));g=gre((0,.7,0),0,'smirk',1.05);T=[big('HOLD UP.',(0,.3,3.10),.36,WE(1.9),.02),big('ROUND 2',(0,.3,3.10),.40,Y_(2.3),.03)];key3((0,.5,1.5),1.)
    def u(p,t): g.pose(la=(.4,.1),ra=(1.6,.0),le=.4,re=.2,brow=-.4,lid=.25);g.idle(1.);T[0].scale=(pops(t,.04) if t<.62 else .001,)*3;grow(T[1],t,.66);k=ease((t-.60)/.18);camh(mix((0,-1.15,1.75),(.75,-2.1,.55),k),mix((0,.5,1.70),(0,.5,1.86),k),26,t,.006+.05*math.exp(-abs(t-.68)*9))
    return u
def _dust(n=14): return [sph((0,0,-9),.1,mat('dst2',(.72,.55,.36),1),None,seg=10) for _ in range(n)]
def d_tanks():
    daysky();lawn((.42,.36,.18));A=tanks(mat('tkb',(.05,.20,.55),.5),24,4,0,1.2,.25,.66,1.0);D=_dust();T=[big('GREECE',(0,.6,2.90),.30,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('1,000+ TANKS',(0,.6,2.52),.245,RDK(),.02)]
    def u(p,t): y=-.55*t;[setattr(e,'location',(.66*(i%4-1.5),1.9+1.0*(i//4)+y+.02*sin(t*20+f),.012*abs(sin(t*25+f)))) for e,f,i in A];[(setattr(o,'location',(.66*(i%4-1.5)+.2*sin(i),2.4+i//4+y+.5*k,.1+.25*k)),setattr(o,'scale',(.05+.13*k,)*3)) for i,o in enumerate(D) for k in[((t*1.4+i*.37)%1)]];grow(T[0],t,.72);grow(T[1],t,1.40);camh(mix((-.9,-1.4,.6),(0,-2.5,1.9),ease(t/1.9)),(0,1.5,mix(.9,1.25,ease(t/1.9))),28,t,.016)
    return u
def d_why():
    daysky();lawn((.42,.36,.18));e=emp((0,1.2,0));tank2(e,mat('tkb',(.05,.20,.55),.5),.72,1);g=gre((0,1.25,.62),0,'grin',.80);B=tanks(mat('tkb'),10,5,0,3.2,.30,.95,1.2);T=[big('FOR 10M PEOPLE',(0,.5,2.92),.225,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('BRO, WHY?!',(0,.5,2.92),.33,RDK(),.03)]
    def u(p,t): w=ease((t-1.0)/.15);g.pose(la=(mix(.5,1.25,w),mix(.3,.95,w)),ra=(mix(2.4,1.25,w),mix(.2,.95,w)),le=mix(.4,.9,w),re=mix(.4,.9,w),brow=.4,look=(.7*sin(t*4),0));g.idle(1.);T[0].scale=(pops(t,.05) if t<.98 else .001,)*3;grow(T[1],t,1.04);camh(mix((.9,-2.4,1.0),(0,-2.8,1.6),ease(p)),(0,.9,1.58),27,t,.010+.05*math.exp(-abs(t-1.35)*8))
    return u
def d_tt():
    W_((.60,.28,.12),.9,(.95,.66,.36));lawn((.40,.30,.16));A=tanks(mat('tkr',(.60,.03,.03),.5),55,5,0,1.2,.25,.62,.95);m=tur((0,-.10,0),0,'smirk',.62,True);D=_dust();light((-3,-4,5),(0,1.5,.5),650,.8,(1,.85,.65));light((3,-2,3),(0,1.5,.5),200,.8,(.7,.7,1));T=[big('TURKEY',(0,.6,3.10),.33,RDK(),.02),big('AROUND 2,000',(0,.6,2.74),.245,RDK(),.02),big('OKAY. DANG.',(0,.6,2.38),.20,BLK(),.02)]
    def u(p,t): y=-.28*t;[setattr(e,'location',(.62*(i%5-2),1.6+.95*(i//5)+y+.02*sin(t*20+f),.012*abs(sin(t*25+f)))) for e,f,i in A];[(setattr(o,'location',(.62*(i%5-2)+.2*sin(i),2.2+i//5+y+.5*k,.1+.25*k)),setattr(o,'scale',(.05+.13*k,)*3)) for i,o in enumerate(D) for k in[((t*1.4+i*.37)%1)]];cross_(m,brow=-.5);m.idle(1.);grow(T[0],t,.08);grow(T[1],t,1.05);grow(T[2],t,1.93);k=ease((t-1.0)/.9);camh(mix((.9,-1.4-.2*t,.35),(0,-3.0,2.3),k),mix((-.05,.4,.95),(0,1.2,1.30),k),28,t,.012)
    return u
# ================================================================ SKY
def e_sky():
    W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1));C=[sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(9)];J=jet(None,.86);g=gre((0,.10,.16),0,'grin',.62);g.root.parent=J;g.loc=(0,.10,.16);B=[jet(None,.45) for _ in range(2)];T=[big('ROUND 3',(0,.6,3.02),.36,RDK(),.02),big('RAFALE JETS',(0,.6,3.02),.27,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('CLEAN.',(0,.6,3.02),.42,RDK(),.03)];gl=g.gl
    def u(p,t): J.location=(.08*sin(t*2),1.5,1.05+.06*sin(t*3));J.rotation_euler=(-.10+.05*sin(t*2),.20*sin(t*2.4),.30*sin(t*.9));[(setattr(b,'location',(d*1.35,4.2,1.8+.10*sin(t*3+d))),setattr(b,'rotation_euler',(0,.2*sin(t*2+d),0))) for b,d in zip(B,(-1,1))];[(setattr(o,'location',((-1.9 if i%2 else 1.9)+.5*sin(i*3),9-((i*1.7+t*9)%13),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)];g.pose(la=(1.2,.4),ra=(2.6,.2) if t<3.8 else (1.5,-.3),le=.3,re=.2 if t<3.8 else 1.5,brow=-.2);g.idle(1.);gl.scale=(1,1,1) if t>3.9 else (.001,)*3;T[0].scale=(pops(t,.05) if t<1.75 else .001,)*3;T[1].scale=(pops(t,3.0) if 2.98<t<3.88 else .001,)*3;grow(T[2],t,3.93);k=ease((t-3.8)/.3);camh(mix(mix((-1.6,-2.2,.9),(.6,-2.6,1.7),ease(p)),(0,-1.9,1.75),k),(0,.9,mix(1.62,1.86,k)),28,t,.014)
    return u
def e_miss():
    daysky();lawn((.40,.34,.18));e=sam(None,.92);e.location=(.15,1.9,0);m=tur((-.45,.45,0),.2,'grin',.92);T=[big('BOUGHT',(0,.4,3.02),.30,BLK(),.02),big('RUSSIAN MISSILES',(0,.4,2.70),.195,RDK(),.02)]
    def u(p,t): m.pose(la=(1.0,.75),ra=(1.55,.35),le=.6,re=.2,brow=.1,lid=.2,look=(.4,0));m.idle(1.);grow(T[0],t,.42);grow(T[1],t,.78);camh(mix((.7,-2.2,1.0),(0,-2.75,1.55),ease(p)),(0,.8,1.62),27,t,.008)
    return u
def e_kick():
    W_((.03,.02,.07),.6);floor((.10,.08,.16),.25);box((0,2.6,2),(8,.1,6),mat('clw',(.10,.05,.18),.6),None,bev=0);box((-.55,2.52,1.0),(1.05,.05,2.0),BLK(),None,bev=.02);[box((-.55+d*.55,2.5,1.02),(.05,.06,2.05),mat('nep',(1,.1,.6),.4,emit=2.5),None,bev=0) for d in(-1,1)];S_=big('F-35 CLUB',(-.0,1.6,2.92),.27,mat('nep'),.02);a=am((-.55,1.5,0),.5,'flat',.94,True);m=tur((.2,.8,0),.6,'open',.88);T=big('KICKED OUT!',(0,.3,2.92),.27,Y_(2.3),.03);light((-2,-2.4,3),(0,1,1.2),340,.5,(1,.85,.75));light((2.4,-2,2),(0,1,1.2),240,.5,(.7,.5,1))
    def u(p,t): k=max(0,t-.58);a.pose(la=(.4,.4),ra=(mix(.6,1.6,ease((t-.4)/.15)),-.2),le=.5,re=.1,brow=-.6);a.idle(1.);a.leg[0].rotation_euler.x=-1.3*math.exp(-abs(t-.60)*5);m.root.location=(.05+.75*min(1,k*1.6),1.05-.6*min(1,k*1.4),max(0,1.7*k-2.4*k*k));m.root.rotation_euler=(-.5*min(1,k*2)*(k<.75),.5*sin(min(k,.7)*4),.6);m.pose(la=(2.5,.4),ra=(2.5,.4),le=.3,re=.3,brow=.7);m.idle(1.);grow(T,t,.62);camh(mix((-.3,-2.4,1.4),(0,-2.65,1.55),ease(p)),(0,1.0,1.70),27,t,.008+.07*math.exp(-abs(t-.60)*9))
    return u
def e_dmg():
    room((.36,.03,.03));a=tur((0,.6,0),0,'open',1.08);D=sweat(a);T=big('EMOTIONAL',(0,.35,3.10),.30,RG(),.03);Q=big('DAMAGE!',(0,.35,2.74),.38,RG(),.03);hb=emp((0,.3,2.44));box((0,.02,0),(1.1,.04,.12),BLK(),hb,bev=.02);h=box((-.0,-.01,0),(1.04,.04,.08),GG(),hb,bev=.01);key3((0,.5,1.5),1.)
    def u(p,t): k=math.exp(-max(0,t-.08)*3);a.root.rotation_euler=(0,.25*k*sin(t*25),0);a.pose(la=(1.55,-.95),ra=(1.55,-.95),le=1.1,re=1.1,brow=.7,head=(-.15,0,.1*sin(t*20)));a.idle(1.);drip(D,t);j=mix(1,.12,ease((t-.4)/.5));h.scale=(j,1,1);h.location.x=-.52*(1-j);grow(T,t,.05);grow(Q,t,.58);camh(mix((.1,-1.7,1.6),(0,-2.25,1.6),ease(t/.4)),(0,.4,1.82),26,t,.008+.08*math.exp(-t*6))
    return u
# ================================================================ DRONES
def f_secret():
    W_((.006,.007,.014),.4);floor((.10,.10,.14),.4);b=emp((0,.9,0));box((0,0,.42),(1.05,.8,.84),mat('crt',(.30,.18,.07),.8,noise=5),b,bev=.02);[box((0,-.41,z),(1.09,.03,.09),mat('crd',(.18,.10,.04),.8),b,bev=0) for z in(.08,.76)];text('?',(0,-.42,.44),.46,Y_(2.4),b,ext=.01);m=tur((-.0,1.65,0),0,'smirk',1.);light((0,-.2,4.6),(0,1.1,.8),900,.2,(1,.90,.75),'SPOT',.5);light((-2,-2.2,1.6),(0,1,1.2),70,.4,(1,.3,.25));T=big('SECRET WEAPON',(0,.5,2.80),.235,TRT(),.02)
    def u(p,t): m.pose(la=(1.2,-.2),ra=(1.2,-.2),le=1.6+.15*sin(t*12),re=1.6-.15*sin(t*12),brow=-.5,lid=.3);m.idle(1.);j=max(0,t-.9);b.rotation_euler=(0,.04*sin(t*30)*(j>0),.03*sin(t*37)*(j>0));grow(T,t,.62);camh(mix((-.6,-2.4,.9),(0,-2.5,1.4),ease(p)),(0,.9,1.52),26,t,.008)
    return u
def f_drone():
    W_((.50,.20,.16),.9,(.98,.62,.36));clouds(18,9,6,(.98,.80,.70));light((-4,-5,6),(0,2,1),800,.8,(1,.86,.68));light((3,-3,1),(0,2,1),240,1,(.8,.6,1));r=random.Random(3);D=[(drone_(None,.66),-1.05+1.05*(i%3),3+1.7*(i//3),1.0+.42*((i*2)%3)+.12*(i//3),r.random()*6) for i in range(12)];m=tur((0,.35,-.35),0,'grin',.80,True);T=[big('DRONES!',(0,.6,3.10),.44,RDK(),.03),big('NO. 1 SELLER',(0,.6,2.74),.24,BLK(),.02)]
    def u(p,t): [(setattr(e,'location',(x+.06*sin(t*3+f),y-1.1*t,z+.07*sin(t*4+f))),setattr(e,'rotation_euler',(.42,.22*sin(t*3+f),.25*sin(f))),setattr(q,'rotation_euler',(0,t*40,0))) for (e,q),x,y,z,f in D];m.pose(la=(1.5,.95),ra=(1.5,.95),le=.1,re=.1,brow=-.3,head=(-.12,0,0));m.idle(1.);grow(T[0],t,.03);grow(T[1],t,1.30);camh(mix((-.7,-2.6,.5),(0,-2.9,1.0),ease(p)),(0,1.2,1.52),28,t,.012)
    return u
def f_aura():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);m=tur((0,.9,.2),0,'smirk',1.08,True);r=random.Random(5);F=[(sph((0,0,-9),r.uniform(.012,.03),mat('emb',(1,.32,.05),.4,emit=7),None,seg=6),r.uniform(-1.6,1.6),r.uniform(-.2,2.2),r.random(),r.uniform(.5,1.1)) for _ in range(60)];light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));T=big('+1000 AURA',(0,.4,3.16),.30,Y_(2.4),.03)
    def u(p,t): cross_(m,head=(-.10,0,0));m.idle(1.);m.root.location.z=.20+.05*sin(t*5);[setattr(o,'location',(x+.12*sin(t*3+f*9),y,3.2*((f+t*v*.5)%1))) for o,x,y,f,v in F];grow(T,t,.05);camh(mix((.6,-2.1,.5),(0,-2.4,1.1),ease(p)),(0,.8,1.84),27,t,.010)
    return u
# ================================================================ ISLANDS
def g_win():
    W_((.02,.03,.09),.6);floor((.10,.08,.16),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(-.74,.36,(.5,.5,.55))))];m=tur((0,.9,.62),0,'grin',.88);g=gre((-.74,.9,.36),.3,'sad',.70);c=cup(None,.62);C=Conf(60,3,.9);T=[big('TURKEY WINS?',(0,.4,3.06),.27,Y_(2.3),.02),big('NAH!',(0,.4,3.06),.62,RG(),.04)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.92;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));m.pose(la=(2.85,-.12),ra=(2.85,-.12),le=.1,re=.1,brow=.2 if not n else .7);m.idle(1.);m.mouth('open' if n else 'grin');c.location=(0,.80,2.36+.08*abs(sin(t*9))) if not n else (0,.80,-9);j=ease((t-1.90)/.15);g.pose(la=(mix(.2,.95,j),mix(.1,-.55,j)),ra=(mix(.2,1.7,j),mix(.1,0,j)),le=mix(.2,1.7,j),re=mix(.2,1.4,j),brow=mix(.6,-.5,j),look=(.6,.2) if not n else (0,0));g.idle(1.);g.mouth('smirk' if n else 'sad');T[0].scale=(pops(t,.20) if not n else .001,)*3;grow(T[1],t,1.95);camh(mix(mix((.4,-2.3,1.4),(0,-2.7,1.7),ease(t/1.8)),(-.25,-2.35,1.7),j),(mix(0,-.12,j),.7,1.80),27,t,.008+.06*math.exp(-abs(t-1.98)*8))
    return u
def g_isl():
    s=seaday(.05);r=random.Random(8);A=[]
    for i in range(34):
        x=(i%5-2)*1.05+r.uniform(-.25,.25);y=1.2+1.15*(i//5)+r.uniform(-.25,.25);k=r.uniform(.5,.95);e=islet((x,y,0),k,i)
        if i%2==0: h=hut(e,1.15);h.location=(.05,-.05,.20)
        f,q=flg('gr',e,.62,1.0);f.location=(-.12,.05,.20);A.append((e,q,.05+.045*i,k,r.random()*6))
    T=[big('1000s OF ISLANDS',(0,.6,3.50),.225,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('GOOD LUCK',(0,.6,3.50),.33,RDK(),.03)]
    def u(p,t): s.set(t);[(setattr(e,'scale',(k*pops(t,d,8),)*3),setattr(q,'rotation_euler',(0,0,.22*sin(t*7+f)))) for e,q,d,k,f in A];T[0].scale=(pops(t,.45) if t<1.55 else .001,)*3;grow(T[1],t,1.60);camh(mix((-.5,-2.2,1.5),(0,-2.6,3.6),ease(t/2.4)),mix((0,1.6,1.4),(0,2.0,1.62),ease(t/2.4)),30,t,.010)
    return u
def g_boss():
    s=seaday(.08);islet((0,1.2,0),1.7,4,False);g=gre((0,1.1,.36),0,'smirk',.98,True);f,q=flg('gr',None,1.0,2.4);f.location=(.62,1.5,.2);hb=emp((0,.4,2.72));box((0,.02,0),(1.5,.04,.15),BLK(),hb,bev=.02);b=box((0,-.01,0),(1.42,.04,.10),RG(),hb,bev=.01);T=big('FINAL BOSS',(0,.4,3.02),.32,RDK(),.03)
    def u(p,t): s.set(t);cross_(g);g.idle(1.);q.rotation_euler=(0,0,.2*sin(t*8));k=max(.001,ease((t-.1)/.7));b.scale=(k,1,1);b.location.x=-.71*(1-k);grow(T,t,.22);camh(mix((.8,-2.0,.6),(0,-2.5,1.2),ease(p)),(0,.9,1.72),27,t,.010)
    return u
def h_best():
    room((.05,.16,.40));g=gre((-.42,.7,0),.1,'grin',.96);f=fra((.44,.7,0),-.1,'grin',.96);H=heart_(None,.40,mat('hrt2',(1,.08,.14),.35,emit=.8));C=emp((0,.16,.98));box((0,0,0),(.86,.03,.58),PAP(),C,bev=.01);text('THE DEAL',(0,-.022,.17),.105,BLK(),C,ext=.003);[text(a,(0,-.022,z),.082,m,C,ext=.003) for a,z,m in(('ATTACK ONE =',.01,BLK()),('FIGHT BOTH',-.13,REDM()))];T=[big('FRANCE!',(0,.35,3.06),.40,FRB(),.03)];key3((0,.5,1.5),1.05)
    def u(p,t): [(c.pose(la=(.4,.1) if d>0 else (1.35,-1.0),ra=(1.35,-1.0) if d>0 else (.4,.1),le=.3,re=.3,brow=.2,lid=.15,head=(0,.05*sin(t*5),d*.12)),c.idle(1.)) for c,d in((g,1),(f,-1))];H.location=(0,.45,2.50+.04*sin(t*5));H.scale=(.40*pops(t,.45)*(1+.08*sin(t*10)),)*3;C.scale=(pops(t,1.80,9),)*3;C.rotation_euler=(0,.05,0);grow(T[0],t,1.14);camh(mix((-.4,-2.3,1.4),(0,-2.35,1.55),ease(p)),(0,.5,1.76),26,t,.007)
    return u
def h_both():
    W_((.03,.03,.06),.6);floor((.12,.12,.18),.4);m=tur((0,.05,0),pi,'open',.90);g=gre((-.80,1.6,0),.35,'smirk',1.05,True);f=fra((.82,1.6,0),-.15,'smirk',1.05,True);T=big('1 VS 2?!',(0,1.2,3.02),.42,RG(),.03);light((-2,-2.6,3.4),(0,1.4,1.4),420,.5,WARM);light((2.4,-2,2.4),(0,1.4,1.4),240,.5,(.5,.7,1));light((0,3.6,2.4),(0,1,1.2),500,.6,(.3,.5,1))
    def u(p,t): m.root.location=(.0,.05-.30*ease((t-.7)/.4),0);m.pose(la=(.9,.6),ra=(.9,.6),le=.9,re=.9,brow=.6,lean=.10);m.idle(1.);[(cross_(c,brow=-.6),c.idle(1.)) for c in(g,f)];grow(T,t,.72);camh(mix((.3,-2.9,1.5),(0,-3.1,1.75),ease(p)),(0,1.2,1.72),27,t,.010)
    return u
# ================================================================ TWIST
def i_team():
    room((.04,.10,.32));g=gre((-.46,.75,0),.12,'flat',.96);m=tur((.46,.75,0),-.12,'flat',.96);bn=emp((0,1.7,2.1));T=[big('PLOT TWIST',(0,.35,3.12),.34,Y_(2.3),.02),big('SAME TEAM?!',(0,.35,3.12),.31,RG(),.03),big('NATO',(0,.35,3.12),.52,WE(1.9),.03),big('MAKE IT MAKE SENSE',(0,.35,3.12),.190,Y_(2.3),.02)];key3((0,.5,1.5),1.);b=[sph((0,0,-9),.1,mat('smk',(.8,.8,.82),1),None,seg=12) for _ in range(8)]
    def u(p,t):
        h=ease((t-1.55)/.2);x=.05*sin(t*22)*h
        g.pose(ra=(mix(.95,1.35,h),mix(-.55,-.55,h)),re=mix(1.7,.1,h),la=(.95,-.55) if t<1.5 else (.4,.1),le=1.7 if t<1.5 else .3,brow=-.6,lid=.35,look=(.8,0),head=(0,0,.35*ease(t/.4)));m.pose(la=(mix(.95,1.35,h),-.55),le=mix(1.7,.1,h),ra=(.95,-.55) if t<1.5 else (.4,.1),re=1.7 if t<1.5 else .3,brow=-.6,lid=.35,look=(-.8,0),head=(0,0,-.35*ease(t/.4)))
        [(c.idle(1.),setattr(c.root.location,'z',abs(x))) for c in(g,m)];[(setattr(o,'location',((-.46 if i%2 else .46)+.3*(1 if i%4<2 else -1)*(.8+k),.6,1.75+.5*k)),setattr(o,'scale',(.04+.08*k,)*3)) for i,o in enumerate(b) for k in[((t*1.5+i/8)%1)]]
        T[0].scale=(pops(t,.05) if t<1.55 else .001,)*3;T[1].scale=(pops(t,1.70) if 1.68<t<2.85 else .001,)*3;T[2].scale=(pops(t,2.95) if 2.93<t<3.60 else .001,)*3;grow(T[3],t,3.64);camh(mix((.4,-2.2,1.4),(0,-2.5,1.6),ease(p)),(0,.6,1.80),26,t,.007+.05*math.exp(-abs(t-1.75)*8))
    return u
def j_quiet():
    """serious part: three candles on the rock, no jokes"""
    W_((.012,.018,.04),.5,(.03,.035,.07));s=Sea(cy=10,w=46,d=44,amp=.04,col=(.01,.03,.06));rock((0,1.2,-.1),.8,RK);A=[]
    for i,(x,h) in enumerate(((-.36,.34),(0,.46),(.36,.30))):
        z=.46;cyl((x,1.0,z+h/2),.085,h,mat('cdl',(.88,.84,.74),.6),None,bev=.015);A.append((sph((x,1.0,z+h+.10),(.030,.030,.075),mat('flm',(1,.52,.12),.4,emit=9),None,seg=12),light((x,.92,z+h+.16),(x,1.0,0),22,.06,(1,.58,.22)),x,z+h+.10,i))
    light((0,-2.6,2.4),(0,1,.6),36,.8,(.6,.7,1));T=big('NOBODY WINS',(0,.8,1.90),.225,WE(1.4))
    def u(p,t): s.set(t*.6);[(setattr(f,'scale',(.030*(1+.1*sin(t*13+i)),.030,.075*(1+.14*sin(t*11+i*2)))),setattr(l.data,'energy',22*(1+.18*sin(t*12+i*2)))) for f,l,x,z,i in A];T.scale=(pops(t,2.86,5),)*3;camh(mix((.35,-2.4,1.3),(0,-2.0,1.25),ease(p)),(0,1.,1.18),26,t,.003)
    return u
def k_quake():
    W_((.55,.48,.42),1.,(.92,.84,.74));box((0,8,-.05),(30,30,.1),mat('rbg',(.42,.37,.32),.95,noise=5),None,bev=0);r=random.Random(6);cm=mat('cnc',(.52,.50,.47),.9,noise=6);[box((r.uniform(-3,3),r.uniform(2.4,5),r.uniform(.1,.5)),(r.uniform(.4,1.1),r.uniform(.3,.8),r.uniform(.2,.5)),cm,None,bev=.02,rot=(r.uniform(-.5,.5),r.uniform(-.5,.5),r.random()*3)) for _ in range(26)];g=gre((-.62,.8,0),.35,'flat',.94);m=tur((.62,.8,0),-.35,'flat',.94);o_=mat('hvs',(1,.42,.03),.5,emit=.15);[(tor((0,0,z),q,.045,o_,c.body)) for c in(g,m) for z,q in((.62,.285),(.80,.275))];B=box((0,.55,1.05),(1.9,.24,.20),cm,None,bev=.02);light((-3,-4,5),(0,1,1),620,.8,(1,.90,.76));light((3,-3,3),(0,1,1),220,.8,(.7,.8,1));T=[big('THEY HELPED',(0,.4,3.02),.27,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('RESPECT.',(0,.4,3.02),.38,RDK(),.02)]
    def u(p,t): k=ease((t-.5)/1.3);z=mix(.45,1.0,k)+.012*sin(t*25)*(k<1);B.location.z=z;[(c.pose(la=(mix(.45,1.35,k),.0),ra=(mix(.45,1.35,k),.0),le=.5,re=.5,brow=-.25 if t<2.5 else .15,lean=mix(-.12,0,k),look=(d*.4,-.2)),c.idle(1.),c.mouth('flat' if t<2.4 else 'smirk')) for c,d in((g,1),(m,-1))];T[0].scale=(pops(t,1.15) if t<2.50 else .001,)*3;grow(T[1],t,2.60);camh(mix((.4,-2.6,1.2),(0,-2.75,1.55),ease(p)),(0,.7,1.72),27,t,.006)
    return u
def m_end():
    ring_();a=gre((-.54,.55,0),.35,'smirk',.98);n=tur((.54,.55,0),-.35,'smirk',.98);T=[big('NO ALLIES.',(0,.3,3.10),.32,WE(1.9),.02),big('1 VS 1',(0,.3,3.10),.46,Y_(2.3),.03),big('WHO YOU GOT?',(0,.3,3.10),.275,Y_(2.3),.02)];N=[big('GREECE?',(-.52,.3,2.70),.215,GRT()),big('TURKEY?',(.52,.3,2.70),.215,TRT())];La=light((-.54,-.8,4.6),(-.54,.6,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((.54,-.8,4.6),(.54,.6,.6),0,.15,(1,.6,.5),'SPOT',.36)
    def u(p,t):
        A=2.1<t<2.62;B=2.62<=t<3.2;La.data.energy=900*A+450*(t>3.2);Lb.data.energy=900*B+450*(t>3.2)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        T[0].scale=(pops(t,.80) if .78<t<1.45 else .001,)*3;T[1].scale=(pops(t,1.50) if 1.48<t<3.2 else .001,)*3;grow(T[2],t,3.24);grow(N[0],t,2.12);grow(N[1],t,2.64);camh(mix((-.5,-2.0,1.2),(0,-2.7,1.65),ease(t/2)),(0,.5,1.74),26,t,.010)
    return u
CUTS=[(0,a_rock,'cut'),(2.80,a_goat,'cut'),(4.15,b_vs,'whip'),(6.92,b_note,'cut'),(9.62,c_sold,'whip'),(12.34,c_cook,'cut'),(13.95,d_hold,'cut'),(15.16,d_tanks,'whip'),(17.52,d_why,'cut'),(19.62,d_tt,'cut'),(23.55,e_sky,'whip'),(28.42,e_miss,'cut'),(30.05,e_kick,'cut'),(32.32,e_dmg,'cut'),(33.95,f_secret,'cut'),(35.50,f_drone,'whip'),(38.24,f_aura,'cut'),(39.58,g_win,'whip'),(42.74,g_isl,'whip'),(45.56,g_boss,'cut'),(47.02,h_best,'cut'),(49.74,h_both,'cut'),(51.12,i_team,'whip'),(56.02,j_quiet,'black'),(59.88,k_quake,'cut'),(63.22,m_end,'whip')]
END=67.8
