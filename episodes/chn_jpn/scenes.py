"""China vs. Japan, a 'who would win?' scenario. No leaders, no maps; the line about the atomic bombings is quiet, without jokes and without showing them."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
JPT=lambda:mat('jpt',(1,.16,.22),.4,emit=2.4)
# ================================================================ HOOK
def a_panda():
    daysky();lawn((.24,.42,.14));j=jpn((.42,1.2,0),-.2,'open',.95);bg=emp((0,0,0));[sph((x,y,.10),(.16,.16,.16),mat('bmb',(.30,.55,.08),.6),bg,seg=10) if 0 else cap((x,y,0),(x+.05,y,2.2+.3*(i%3)),.045,mat('bmb',(.30,.55,.08),.5),bg) for i,(x,y) in enumerate(((-1.5,2.6),(-1.1,3.0),(-.7,2.7),(.2,3.1),(1.1,2.8),(1.5,3.0)))];a=[panda((0,0,0),.6,'grin',.46),panda((0,0,0),.6,'open',.46)];b=panda((0,0,0),pi/2,'flat',.92);sc=[]
    for c in a: e=emp((.30,.05,.22),c.root);box((0,0,0),(.30,.16,.38),mat('stc',(.10,.35,.65),.5),e,bev=.04);tor((0,0,.24),.07,.018,BLK(),e,(pi/2,0,0));sc.append(e)
    T=[big('CHINA IS MAD',(0,.3,2.86),.29,RDK(),.02),big('PANDAS: GONE!',(0,.3,2.86),.26,RDK(),.03)]
    def u(p,t):
        k=ease((t-1.9)/.5);x=-.62-1.5*max(0,t-2.6);b.root.location=(-.95-1.2*max(0,t-2.6),.85,.05*abs(sin(t*9)));b.root.rotation_euler=(0,0,.5 if t<2.5 else -pi/2);b.pose(la=(.4+.6*sin(t*9)*(t>2.5),.1),ra=(.4-.6*sin(t*9)*(t>2.5),.1),le=.6,re=.6,brow=-.9,lid=.35);b.idle(1.)
        for i,c in enumerate(a): c.root.location=(-.15+.52*i-1.35*max(0,t-2.35),.30,.10*abs(sin(t*11+i)));c.root.rotation_euler=(0,.08*sin(t*11+i),0 if t<2.35 else -pi/2+.5);c.pose(la=(2.6,.3),ra=(.3,.1),le=.2+.3*sin(t*14),re=.2,brow=.2);c.idle(1.)
        o=t>2.2;j.pose(la=(1.5,.2) if o else (.5,.2),ra=(1.5,.2) if o else (.5,.2),le=.1 if o else .4,re=.1 if o else .4,brow=.8,look=(-.8,-.3));j.idle(1.);j.mouth('open' if o else 'flat');T[0].scale=(pops(t,1.05) if t<2.55 else .001,)*3;grow(T[1],t,2.62);camh(mix((-1.3,-1.5,.35),(.0,-2.75,1.35),ease(t/2.3)),mix((-.8,.8,1.35),(-.05,.8,1.45),ease(t/2.3)),mix(23,27,ease(t/2.3)),t,.010+.05*math.exp(-abs(t-2.85)*8))
    return u
def b_vs():
    ring_();a=panda((-.54,.45,0),.4,'flat',1.0);m=jpn((.54,.45,0),-.4,'flat',.98);T=[big('CHINA',(-.50,.3,2.70),.27,CHT()),big('JAPAN',(.50,.3,2.70),.27,JPT()),big('WHO WINS?!',(0,.3,3.06),.34,Y_(2.3),.03)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.08);grow(T[1],t,.60);grow(T[2],t,2.32);a_=mix(-1.0,0,ease(t/2.2));camh((3.0*sin(a_),.45-3.1*cos(a_),mix(3.0,1.65,ease(t/2.2))),(0,.4,1.74),26,t,.012+.05*math.exp(-abs(t-2.5)*8))
    return u
def b_beef():
    W_((.03,.012,.01),.7);floor((.20,.07,.03),.3);g=emp((0,.7,0));lathe([(.02,.62),(.62,.62),(.70,.80),(.72,.92),(.66,.92),(.60,.74),(.02,.70)],DST(),g,40);[cap((.45*cos(a),.45*sin(a),.65),(.62*cos(a),.62*sin(a),0),.03,DST(),g) for a in(.5,2.6,4.7)];r=random.Random(2);[sph((r.uniform(-.45,.45),.7+r.uniform(-.45,.45),.78),(.10,.10,.07),mat('coal',(1,.18,.02),.6,emit=5),None,seg=10) for _ in range(22)];[cap((-.60,.7+y,.93),(.60,.7+y,.93),.012,STEEL()) for y in[-.36+.12*i for i in range(7)]]
    s=emp((0,.7,1.02));sph((0,0,0),(.46,.34,.10),mat('stk',(.36,.07,.04),.5,noise=9),s,seg=30);sph((0,0,.0),(.50,.38,.08),mat('stf',(.90,.72,.55),.6),s,seg=30);[box((x,0,.095),(.03,.42,.02),BLK(),s,bev=0,rot=(0,0,.5)) for x in(-.24,0,.24)];P=[sph((0,0,-9),.1,mat('smk2',(.35,.35,.36),1,alpha=.35),None,seg=12) for _ in range(9)];l=light((0,.4,1.),(0,.7,1.6),160,.4,(1,.35,.08),'POINT');light((-1.6,-2,3),(0,.7,1),240,.5,WARM);T=[big('JUST A SCENARIO',(0,.5,2.50),.165,WE(1.9),.02),big('BEEF: REAL',(0,.5,2.50),.24,RG(),.03)]
    def u(p,t): s.location.z=1.02+max(0,.55*sin(min(pi,max(0,(t-.8)/.5*pi))));s.rotation_euler=(2*pi*ease((t-.8)/.5),0,.3);l.data.energy=160*(1+.3*sin(t*17));[(setattr(o,'location',(.3*sin(i*4)+.1*sin(t*3+i),.8,1.1+1.2*k)),setattr(o,'scale',(.06+.16*k,)*3)) for i,o in enumerate(P) for k in[((t*.7+i/9)%1)]];T[0].scale=(pops(t,.10) if t<.80 else .001,)*3;grow(T[1],t,.98);camh(mix((.9,-1.3,2.5),(0,-1.9,1.75),ease(p)),(0,.6,mix(1.2,1.62,ease(p))),26,t,.008+.03*math.exp(-abs(t-1.32)*10))
    return u
def b_ghost():
    room((.05,.14,.30));bl=box((0,1.6,.74),(3.4,.62,.10),mat('blt',(.05,.05,.06),.5),None,bev=.03);box((0,1.6,.35),(3.4,.55,.70),mat('blf',(.32,.10,.05),.6),None,bev=.02);S_=[(sushi(None,.42),i) for i in range(6)];a=panda((-.45,.7,0),.2,'flat',.98);q=mat('gst',(.94,.95,1),.6,alpha=.55);G_=emp((.62,.35,1.35));sph((0,0,0),(.0001,)*3,q,G_);gs=sushi(G_,.78);H=tor((0,0,.82),.24,.03,Y_(2.5),G_);pl=emp((.72,1.5,2.35));lathe([(.01,-.9),(.13,-.75),(.17,-.3),(.17,.5),(.08,.9),(.01,1.)],WHT(),pl,20).rotation_euler=(-pi/2,0,0);box((0,0,0),(1.7,.28,.03),WHT(),pl,bev=.01);box((0,.85,.12),(.6,.18,.03),WHT(),pl,bev=.01);X=emp((.72,1.3,2.35));[box((0,0,0),(1.0,.06,.12),RG(),X,bev=.02,rot=(0,d*.8,0)) for d in(-1,1)];T=[big("DON'T GO!",(0,.3,2.98),.33,RG(),.02),big('NO MORE FISH!',(0,.3,2.98),.26,RG(),.02),big('GHOSTED BY SUSHI',(0,.3,2.98),.205,WE(1.9),.03)];key3((0,.6,1.3),1.05)
    def u(p,t):
        [setattr(e,'location',(-1.7+((i*.62+t*.55)%3.7),1.6,.80)) for e,i in S_];f=t<1.75;[hid(e,not f) for e in(pl,)];pl.rotation_euler=(.25,.15*sin(t*5),.9);hid(X,not(f and t>.85));X.scale=(pops(t,.85,9),)*3;g=t>3.35
        k=ease((t-3.4)/.5);G_.location=(mix(1.7,.50,k)+1.2*max(0,t-4.35),.35,1.42+.10*sin(t*5));G_.rotation_euler=(0,.12*sin(t*4),-.3);hid(G_,not g)
        a.pose(la=(1.5,.2) if g else (.95,-.55),ra=(1.5,.2) if g else (.95,-.55),le=.1 if g else 1.7,re=.1 if g else 1.7,brow=.8 if g else -.7,look=(.9,0) if g else (0,0),lid=0 if g else .3);a.idle(1.);a.mouth('open' if g else 'flat');[setattr(o,'scale',(pops(t,d) if d-.02<t<e else .001,)*3) for o,d,e in zip(T,(.80,1.90,3.70),(1.82,3.36,99))]
        z=ease((t-3.35)/.3);camh(mix(mix((1.2,-2.0,2.2),(.1,-2.6,1.5),ease(t/2.5)),(.1,-2.2,1.5),z),(.02,.6,1.72),26,t,.008)
    return u
# ================================================================ SOLDIERS
def c_sold():
    W_((.05,.02,.03),.7);floor((.20,.12,.12),.5);r=random.Random(1);A=[(pawn('r',(-1.02+.135*(i%8),.0+.24*(i//8),0),.52),1.15+.012*i) for i in range(80)]+[(pawn('w',(.34+.19*(i%4),.1+.3*(i//4),0),.52),3.45+.07*i) for i in range(8)];T=[big('ROUND 1',(0,1.5,2.50),.34,Y_(2.3),.02),big('CHINA',(-.52,1.5,1.98),.22,CHT()),big('JAPAN',(.62,1.5,1.98),.22,JPT()),big('2 MILLION',(0,1.5,2.50),.34,CHT(),.03),big('UH... 200,000',(0,1.5,2.50),.27,WE(1.9),.03),big('YIKES.',(0,1.5,2.50),.40,RG(),.03)];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),220,.5,(.8,.85,1))
    def u(p,t): [setattr(o,'scale',(.52*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];[setattr(o,'scale',(pops(t,d) if d-.02<t<e else .001,)*3) for o,d,e in((T[0],.05,1.5),(T[3],1.60,3.3),(T[4],3.36,5.02),(T[5],5.08,99))];grow(T[1],t,1.2);grow(T[2],t,2.45);k=ease((t-2.35)/.4);z=ease((t-4.6)/.4);camh(mix(mix(mix((-1.6,-.9,.4),(-1.0,-1.6,1.0),ease(t/2.2)),(1.1,-1.9,.75),k),(0,-2.4,1.75),z),mix(mix((-.25,.8,1.10),(.35,.7,1.25),k),(0,.9,1.20),z),27,t,.008+.05*math.exp(-abs(t-1.75)*8))
    return u
# ================================================================ SEA
def d_fleet():
    s=seaday(.07);A=[(warship(None,.42),(-1.35+.90*(i%4)+.45*((i//4)%2),1.4+1.25*(i//4)),i) for i in range(16)];a=panda((0,0,.0),0,'smirk',.52);a.root.parent=A[1][0];A[1][0].scale=(.62,)*3;a.loc=(0,.95,.50);a.root.location=(0,.95,.50);T=[big('ROUND 2',(0,.5,2.90),.36,RDK(),.02),big('MOST WARSHIPS',(0,.5,2.90),.27,RDK(),.03),big('ON EARTH',(0,.5,2.56),.24,RDK(),.02)]
    def u(p,t): s.set(t);[(setattr(o,'location',(x,y-.30*t+.4,.03*sin(t*2+i))),setattr(o,'rotation_euler',(.02*sin(t*2+i),.03*sin(t*1.6+i),0))) for o,(x,y),i in A];cross_(a);a.idle(1.);T[0].scale=(pops(t,.08) if t<1.85 else .001,)*3;grow(T[1],t,1.92);grow(T[2],t,2.75);k=ease(t/2.);camh(mix((-1.2,-1.4,.40),(0,-2.7,2.3),k),mix((-.2,2.2,.75),(0,2.6,1.12),k),27,t,.014)
    return u
def d_quiet():
    deep_();j=jpn((0,-.1,.40),0,'smirk',.50);e,r=subm(None,.42);[setattr(o,'hide_render',True) for o in e.children if o.type=='FONT'];j.root.parent=None;B=Bub_(24,1,1.8,.8,3.6);a=panda((.62,.0,-9),0,'flat',.55);T=[big('SO QUIET...',(0,.3,2.76),.29,WE(1.6),.02),big('BOO!',(0,.0,2.80),.66,Y_(2.5),.04),big('LEVEL: NINJA',(0,.3,2.86),.27,JPT(),.03)];light((0,-1.6,1.8),(0,.6,1.2),130,.5,(.6,.85,1));g=mat('msh',(.03,.03,.05),.6);M=box((0,-.40,.24),(.60,.04,.22),g,j.head,bev=.02)
    def u(p,t):
        B(t);b=t>2.98;x=mix(-2.6,.2,ease(t/2.8));e.location=(x if not b else 0,1.4 if not b else 1.1,1.25 if not b else .75);e.rotation_euler=(0,.03*sin(t*2),0 if not b else -pi/2);e.scale=(.42 if not b else .55,)*3;r.rotation_euler=(t*9,0,0);k=ease((t-2.98)/.12);hid(j.root,not b);j.root.location=(0,.25,mix(-.3,.42,k));j.pose(la=(2.6,.4) if t<3.7 else (.95,-.55),ra=(2.6,.4) if t<3.7 else (.95,-.55),le=.3 if t<3.7 else 1.7,re=.3 if t<3.7 else 1.7,brow=-.3);j.idle(1.)
        [setattr(o,'scale',(pops(t,d) if d-.02<t<q else .001,)*3) for o,d,q in zip(T,(1.75,2.98,3.70),(2.9,3.62,99))];camh((0,-2.6,1.5) if b else mix((.9,-2.4,1.0),(-.2,-2.5,1.5),ease(t/2.9)),(0,.6,1.62),26,t,.006+.10*math.exp(-abs(t-3.02)*8)*(t>2.95))
    return u
def deep_(): W_((.004,.030,.055),1.,(.02,.10,.16));light((-1,-3,7),(0,1,0),520,2.2,(.35,.75,1));light((3,-3,1),(0,1,1),120,1.,(.25,.55,.9))
_sb=importlib.util.spec_from_file_location('subep',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../sub/scenes.py'));_sm=importlib.util.module_from_spec(_sb);_sb.loader.exec_module(_sm);subm=_sm.subm;Bub_=_sm.Bub
# ================================================================ SKY
def _cl(n=9): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(n)]
def _cm(C,t,v=9): [(setattr(o,'location',((-1.9 if i%2 else 1.9)+.5*sin(i*3),9-((i*1.7+t*v)%13),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def _sky(): W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1))
def e_swarm():
    _sky();C=_cl();J=[(jet(None,.40),(-1.25+.62*(i%5)+.3*((i//5)%2),1.6+1.1*(i//5),.8+.42*((i*3)%4)),i) for i in range(15)];T=[big('ROUND 3',(0,.6,2.98),.36,RDK(),.02),big('CHINA: WAY MORE',(0,.6,2.98),.225,RDK(),.03)]
    def u(p,t): _cm(C,t);[(setattr(o,'location',(x+.06*sin(t*3+i),y+3.5*(1-ease(t/1.3)),z+.05*sin(t*4+i))),setattr(o,'rotation_euler',(-.08,.12*sin(t*2+i),0))) for o,(x,y,z),i in J];T[0].scale=(pops(t,.05) if t<1.50 else .001,)*3;grow(T[1],t,1.60);camh(mix((1.5,-1.3,.35),(0,-2.8,1.9),ease(t/2.2)),(0,1.8,mix(1.7,1.55,ease(p))),28,t,.016)
    return u
def e_f35():
    _sky();C=_cl();K=[(jet(None,.62 if i==0 else .46),(0,1.5,1.0) if i==0 else ((-1.0 if i%2 else 1.0)*(.75+.35*((i-1)//2)),2.5+.8*((i-1)//2),1.25+.25*((i-1)//2)),i) for i in range(5)];j=jpn((0,.10,.16),0,'grin',.60,True);j.root.parent=K[0][0];K[0][0].scale=(.90,)*3;j.root.location=(0,.10,.16);T=[big('F-35 FLEET',(0,.6,3.02),.34,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('2ND BIGGEST PLAN',(0,.6,3.02),.215,RDK(),.03),big('+1000 AURA',(0,.6,3.02),.30,mat('gdk',(.75,.38,.0),.4,emit=.5),.03)]
    def u(p,t): _cm(C,t,11);r=2*pi*ease((t-3.7)/.7);[(setattr(o,'location',(x+.06*sin(t*3+i),y,z+.06*sin(t*2.6+i))),setattr(o,'rotation_euler',(-.08,.14*sin(t*2.2)+(r if i else 0),0))) for o,(x,y,z),i in K];j.pose(la=(1.4,.8) if t<3.7 else (.95,-.55),ra=(1.4,.8) if t<3.7 else (.95,-.55),le=.2 if t<3.7 else 1.7,re=.2 if t<3.7 else 1.7,brow=-.2);j.idle(1.);[setattr(o,'scale',(pops(t,d) if d-.02<t<q else .001,)*3) for o,d,q in zip(T,(1.52,2.55,4.25),(2.0+.45,4.15,99))];a_=mix(1.3,-.15,ease(t/3.2));camh((3.6*sin(a_),1.4-4.0*cos(a_),mix(.7,1.9,ease(t/3.2))),(0,1.2,1.75),28,t,.014)
    return u
# ================================================================ NOT SO FAST: OCEAN
def f_win():
    W_((.03,.02,.06),.6);floor((.12,.08,.14),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(.74,.36,(.5,.5,.55))))];m=panda((0,.9,.62),0,'grin',.88);g=jpn((.74,.9,.36),-.3,'flat',.72);c=cup(None,.62);C=Conf(60,3,.9);T=[big('CHINA WINS?',(0,.4,3.10),.29,Y_(2.3),.02),big('NOT SO FAST',(.64,.55,2.56),.150,RG(),.02)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.62;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));yes(m);m.idle(1.);m.mouth('flat' if n else 'grin');c.location=(0,.80,2.42+(0 if n else .08*abs(sin(t*9))));cross_(g,look=(-.6,.2) if not n else (0,0),lid=.4);g.idle(1.);g.mouth('smirk' if n else 'flat');T[0].scale=(pops(t,.20) if not n else .001,)*3;grow(T[1],t,1.98);k=ease((t-1.55)/.22);camh(mix(mix((-.6,-2.2,.6),(0,-2.7,1.6),ease(t/1.3)),(.70,-1.25,1.55),k),mix((0,.7,1.82),(.62,.7,1.86),k),27,t,.008)
    return u
def f_ocean():
    s=seaday(.10);b=boat_(None,.62);p_=panda((0,0,.10),pi,'open',.52);p_.root.parent=b;L=[islet((x,y,-.02),k,i+2) for i,(x,y,k) in enumerate(((-.95,3.4,.75),(.85,4.0,.9),(-.2,5.6,1.),(1.5,6.2,.8),(-1.6,6.4,.95),(.45,2.5,.45)))];F=[flg('jp',None,.62,1.1) for _ in range(5)];[setattr(f[0],'location',(x,y,.22*k+.10)) for f,(x,y,k) in zip(F,((-.95,3.4,.75),(.85,4.0,.9),(-.2,5.6,1.),(1.5,6.2,.8),(-1.6,6.4,.95)))];T=[big('A WHOLE OCEAN',(0,1.,3.02),.27,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('ISLANDS! EVERYWHERE!',(0,1.,3.02),.205,RDK(),.03)]
    def u(p,t): s.set(t);b.location=(.10*sin(t*2),1.0+.25*t,.08+.06*sin(t*3));b.rotation_euler=(.06*sin(t*3+1),.10*sin(t*2.4),0);p_.root.location=(0,0,.10);p_.root.rotation_euler=(0,0,pi+.5*sin(t*3));p_.pose(la=(1.2,.8),ra=(1.2,.8),le=.4,re=.4,brow=.7);p_.idle(1.);[(setattr(o,'scale',(pops(t,2.1+.17*i,9),)*3)) for i,o in enumerate(L)];[setattr(f[0],'scale',(.62*pops(t,2.3+.17*i,9),)*3) for i,f in enumerate(F)];[setattr(f[1],'rotation_euler',(0,0,.25*sin(t*7+i))) for i,f in enumerate(F)];T[0].scale=(pops(t,.65) if t<2.10 else .001,)*3;grow(T[1],t,2.18);k=ease(t/2.);z=ease((t-1.9)/.8);camh(mix(mix((-1.1,-.6,.5),(-.3,-1.8,1.1),k),(0,-2.0,3.0),z),mix((0,1.6,.95),(0,2.8,1.15),z),27,t,.012)
    return u
def f_boss():
    W_((.03,.01,.05),.8,(.30,.08,.16));s=Sea(.12);[light(a,b,e,z,c) for a,b,e,z,c in(((-3,-3,5),(0,1,1),420,.6,(1,.55,.45)),((3,-2,3),(0,1,1),220,.6,(.5,.5,1)))];islet((0,2.2,-.05),1.7,3);j=jpn((0,2.0,.36),0,'smirk',1.05,True);b=boat_(None,.42);a=panda((0,0,.08),pi,'open',.42);a.root.parent=b;hb=emp((0,1.0,2.92));box((0,.02,0),(1.7,.04,.16),BLK(),hb,bev=.02);box((0,-.01,0),(1.62,.04,.11),RG(),hb,bev=.01);T=big('FINAL BOSS LEVEL',(0,.9,3.16),.235,Y_(2.4),.03);[tor((0,1.95,.42+.02*i),.62+.12*i,.012,Y_(2.2)) for i in range(2)]
    def u(p,t): s.set(t);b.location=(.25*sin(t*2),.35,.10+.08*sin(t*4));b.rotation_euler=(.10*sin(t*4),.14*sin(t*3),0);a.root.location=(0,0,.08);a.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2,head=(-.3,0,0));a.idle(1.);cross_(j,head=(.12,0,0));j.idle(1.);hb.scale=(pops(t,.55),)*3;grow(T,t,.92);camh(mix((-.9,-1.5,.55),(0,-2.5,1.35),ease(p)),(0,1.4,mix(1.5,1.78,ease(p))),26,t,.012+.05*math.exp(-abs(t-1.1)*8))
    return u
# ================================================================ BESTIE
def g_who():
    W_((.004,.005,.012),.4);floor((.10,.10,.14),.4);j=jpn((-.55,.6,0),.3,'smirk',.98);u_=am((.50,.95,0),-.1,'smirk',1.05,True);light((-1.2,-2.2,2.6),(-.5,.6,1.3),190,.4,WARM);S_=light((.5,-.6,4.8),(.5,.9,.8),0,.2,(1,.95,.85),'SPOT',.40);bk=light((.5,3.6,2.2),(.5,.9,1.4),420,.5,(.5,.65,1));T=[big('BESTIE...?',(-.34,.3,2.92),.22,WE(1.9),.02),big('AMERICA!',(0,.3,3.04),.36,SKT(),.03)];pp=paper_()
    P2=[big('ATTACK JAPAN?',(0,.3,3.04),.24,WE(1.9),.02),big('YOU GET BOTH!',(0,.3,3.04),.27,RG(),.03)]
    def u(p,t):
        o=t>2.02;hid(u_.root,not o);S_.data.energy=1300 if o else 0;bk.data.energy=420 if not o else 160;j.pose(la=(.6,.2),ra=(1.4,.75) if t<3.0 else (1.35,-1.0),le=.5,re=.3,brow=.2 if o else -.2,look=(.8,0),lid=.2);j.idle(1.);(u_.pose(la=(1.0,.8),ra=(1.0,.8),le=1.6,re=1.6,brow=-.3) if t<3.1 else cross_(u_));u_.idle(1.);q=3.05<t<3.95;hid(pp,not q);pp.scale=(pops(t,3.08,9),)*3;pp.rotation_euler=(0,.05*sin(t*5),0)
        if t>=3.95: fists(j,t,0,0);fists(u_,t,1,0);pass
        [setattr(x,'scale',(pops(t,d) if d-.02<t<e else .001,)*3) for x,d,e in((T[0],.75,1.95),(T[1],2.06,3.95),(P2[0],4.00,4.72),(P2[1],4.76,99))];k=ease((t-3.95)/.3);z=ease((t-1.9)/.2);camh(mix(mix(mix((-1.1,-1.6,1.4),(-.8,-1.9,1.5),ease(t/2)),(.15,-2.6,1.3),z),(0,-2.9,.75),k),mix(mix((-.35,.6,1.72),(.05,.7,1.74),z),(0,.7,1.70),k),26,t,.008+.08*math.exp(-abs(t-2.06)*8)+.05*math.exp(-abs(t-4.9)*8))
    return u
def paper_(): e=emp((0,.0,1.05));box((0,0,0),(.62,.02,.74),PAP(),e,bev=0);text('THE DEAL',(0,-.016,.24),.10,BLK(),e,ext=.002);[box((0,-.014,.12-.09*i),(.46,.004,.014),mat('ink',(.03,.04,.10),.6),e,bev=0) for i in range(3)];[heart_(e,.10,RED()) for _ in range(1)];return e
def j_quiet():
    """serious part: paper lanterns floating on dark water, no jokes"""
    W_((.008,.012,.030),.5,(.03,.035,.08));s=Sea(.025);r=random.Random(5);A=[]
    for i in range(13):
        x,y=((-.42,.9),(.02,.55),(.44,1.05))[i] if i<3 else (r.uniform(-2.2,2.2),r.uniform(1.8,7));e=emp((x,y,.05));k=.85 if i<3 else .8;e.scale=(k,)*3;box((0,0,.02),(.30,.30,.04),OAK(),e,bev=.01);box((0,0,.20),(.24,.24,.30),mat('lnt',(1,.55,.20),.7,emit=1.5),e,bev=.01);[box((dx*.125,dy*.125,.20),(.02,.02,.32),OAK(),e,bev=0) for dx in(-1,1) for dy in(-1,1)];A.append((e,x,y,r.random()*6))
        if i<5: light((x,y-.25,.32),(x,y,.1),10,.08,(1,.55,.2))
    light((0,-2.6,2.4),(0,2,1),24,.8,(.6,.7,1));T=big('NOBODY WINS',(0,.8,1.90),.235,WE(1.4))
    def u(p,t): s.set(t*.35);[(setattr(e,'location',(x+.03*sin(t*.6+f),y+.05*t,.05+.012*sin(t*1.3+f))),setattr(e,'rotation_euler',(.03*sin(t+f),.03*sin(t*.8+f),.2*sin(f)))) for e,x,y,f in A];T.scale=(pops(t,4.62,5),)*3;camh(mix((.40,-1.5,.75),(0,-2.3,1.05),ease(p)),mix((0,.9,.40),(0,1.,.95),ease(p)),26,t,.003)
    return u
def m_end():
    ring_();a=panda((-.54,.55,0),.35,'smirk',1.0);n=jpn((.54,.55,0),-.35,'smirk',.98);T=[big('NO NUKES.',(0,.3,3.10),.34,WE(1.9),.02),big('NO AMERICA.',(0,.3,3.10),.30,WE(1.9),.02),big('1 VS 1',(0,.3,3.10),.46,Y_(2.3),.03),big('WHO YOU GOT?',(0,.3,3.10),.275,Y_(2.3),.02)];N=[big('CHINA?',(-.52,.3,2.72),.25,CHT()),big('JAPAN?',(.52,.3,2.72),.25,JPT())];La=light((-.54,-.8,4.6),(-.54,.6,.6),0,.15,(1,.6,.5),'SPOT',.36);Lb=light((.54,-.8,4.6),(.54,.6,.6),0,.15,(1,.85,.85),'SPOT',.36)
    def u(p,t):
        A=3.35<t<4.12;B=4.12<=t<4.68;La.data.energy=900*A+450*(t>4.68);Lb.data.energy=900*B+450*(t>4.68)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        [setattr(o,'scale',(pops(t,x) if x-.02<t<y else .001,)*3) for o,x,y in((T[0],.70,1.42),(T[1],1.46,2.50),(T[2],2.54,4.68))];grow(T[3],t,4.74);grow(N[0],t,3.42);grow(N[1],t,4.26);camh(mix((-.9,-1.5,.45),(0,-2.75,1.65),ease(t/2.4)),(0,.5,mix(1.5,1.76,ease(t/2.4))),26,t,.010)
    return u
CUTS=[(0,a_panda,'cut'),(4.88,b_vs,'whip'),(8.12,b_beef,'cut'),(10.62,b_ghost,'whip'),(16.10,c_sold,'whip'),(22.06,d_fleet,'whip'),(25.50,d_quiet,'cut'),(30.00,e_swarm,'whip'),(32.95,e_f35,'cut'),(38.44,f_win,'whip'),(41.42,f_ocean,'cut'),(45.28,f_boss,'cut'),(47.82,g_who,'whip'),(53.42,j_quiet,'black'),(58.86,m_end,'whip')]
END=64.85
