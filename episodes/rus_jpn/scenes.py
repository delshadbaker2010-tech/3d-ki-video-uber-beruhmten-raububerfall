"""Russia vs. Japan, a 'who would win?' scenario (a viewer's wish). Russia is the cartoon bear, no leaders, no close map of the disputed islands, no jokes about running wars; the line about the bombs is quiet, with paper cranes."""
import sys,os,importlib.util
def _load(n,p): s=importlib.util.spec_from_file_location(n,os.path.join(os.path.dirname(os.path.abspath(__file__)),p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
du=_load('duel','../duel.py');globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
ru_=_load('rus_usa','../rus_usa/scenes.py');bear=ru_.bear;handset=_load('emu_war','../emu_war/scenes.py').handset
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
JPT=lambda:mat('jpt',(1,.16,.22),.4,emit=2.4);RUT=lambda:mat('rut',(.35,.62,1),.4,emit=2.2);NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
def sm(a,b,t): return ease((t-a)/(b-a))
# ================================================================ HOOK
def a_sign():
    room((.05,.09,.16));box((0,.35,.72),(2.3,.95,.09),OAK(),None,bev=.03);[cyl((x,y,.35),.05,.70,OAK()) for x in(-1.0,1.0) for y in(0,.7)]
    b=bear((-.72,1.15,0),.25,'flat',.92);j=jpn((.72,1.15,0),-.25,'flat',.90);pp=emp((0,.16,1.12));pp.rotation_euler=(-.25,0,0);box((0,0,0),(.86,.02,.92),PAP(),pp,bev=0);text('PEACE',(0,-.016,.25),.17,BLK(),pp,ext=.002);text('TREATY',(0,-.016,.09),.15,BLK(),pp,ext=.002);[box((0,-.014,-.03-.06*i),(.62,.004,.012),mat('ink',(.03,.04,.10),.6),pp,bev=0) for i in range(3)];[box((d*.21,-.014,-.34),(.30,.004,.012),BLK(),pp,bev=0) for d in(-1,1)];[text('X',(d*.21-.12,-.016,-.32),.10,RED(),pp,ext=.002) for d in(-1,1)]
    wb=mat('web',(.80,.82,.86),.8,emit=.12)
    for cx,cz,s in((-.43,.46,1),(.43,.46,-1),(.43,-.46,-1)):
        q=1 if cz<0 else -1;[tube([(cx+s*r_*cos(a),-.03,cz+q*r_*sin(a)) for a in[i*pi/2/6 for i in range(7)]],.004,wb,pp) for r_ in(.10,.18,.27)];[cap((cx,-.03,cz),(cx+s*.30*cos(a),-.03,cz+q*.30*sin(a)),.004,wb,pp) for a in(.05,.55,1.05,1.5)]
    pen=emp((.62,.05,.80));cap((0,0,0),(.05,0,.34),.022,mat('pnn',(.02,.05,.30),.3),pen);cap((0,0,0),(-.012,0,-.07),.010,G(),pen);key3((0,.6,1.4),1.1);D=[(sph((0,0,-9),(.012,)*3,wb,None,seg=6),i*1.7) for i in range(24)]
    T=[(big('80 YEARS AGO...',(0,.3,2.86),.225,WE(1.9),.02),.25,2.45),(big('STILL NOT SIGNED!',(0,.3,2.86),.205,RG(),.03),2.55,4.50),(big('BRO, WHAT?!',(0,.3,2.86),.29,Y_(2.4),.03),4.54,99)]
    def u(p,t):
        o=t>4.5;n=2.5<t<=4.5
        for c,d in((b,1),(j,-1)):
            cross_(c,head=(0,0,(-d*.6 if t<2.5 else (d*.45 if n else 0))),look=((-d*.8 if t<2.5 else d*.8) if not o else 0,0),brow=-.6 if not o else .9);c.idle(1.);c.mouth('flat' if not o else 'open')
            if o: c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9)
        [setattr(e,'location',(.55*sin(f*2.1)+.08*sin(t+f),-.1+.2*sin(f),.75+((f*.37+t*.10)%1)*1.3)) for e,f in D];pen.rotation_euler=(0,.5*n*abs(sin(t*8)),0);pp.location=(0,.16-.05*n,1.12+.02*sin(t*3)+.05*n*abs(sin((t-2.55)*8)))
        titles(T,t);k=sm(0,2.0,t);z=sm(2.45,2.75,t);q=sm(4.45,4.65,t);camh(mix(mix(mix((-.5,-1.0,1.05),(0,-2.45,1.65),k),(0,-1.45,1.35),z),(0,-2.55,1.75),q),mix(mix(mix((0,.2,1.1),(0,.6,1.62),k),(0,.3,1.42),z),(0,.6,1.72),q),27,t,.008+.05*math.exp(-abs(t-2.62)*8)+.04*math.exp(-abs(t-4.6)*8));T[1][0].location=(0,.1,1.88);T[1][0].scale=tuple(.62*x for x in T[1][0].scale)
    return u
def b_vs():
    ring_();a=bear((-.58,.45,0),.4,'flat',.98);m=jpn((.56,.45,0),-.4,'flat',.98);T=[(big('RUSSIA',(-.52,.3,2.90),.27,RUT()),.05,99),(big('JAPAN',(.52,.3,2.90),.28,JPT()),.68,99),(big('WHO WINS?!',(0,.3,3.24),.34,Y_(2.3),.03),2.24,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];titles(T,t);a_=mix(1.1,0,ease(t/2.0));camh((3.1*sin(a_),.45-3.2*cos(a_),mix(.5,1.7,ease(t/2.0))),(0,.4,1.82),26,t,.012+.05*math.exp(-abs(t-2.4)*8))
    return u
def b_stare():
    W_((.03,.02,.05),.7,(.22,.05,.05));floor((.16,.07,.05),.3);a=bear((-.60,.7,0),pi/2-.75,'flat',.95);m=jpn((.60,.7,0),-pi/2+.75,'flat',.95);z=mat('zap',(1,.75,.15),.4,emit=8);Z=[tube([(-.20+.10*i,.36,1.74+.05*((-1)**i)*(1+k*.4)) for i in range(5)],.012,z) for k in range(3)];light((-2,-2.6,3),(0,.6,1.4),330,.5,WARM);light((2.4,-2,2.4),(0,.6,1.3),240,.5,(1,.45,.35));light((0,3,2.4),(0,.7,1.4),300,.6,(1,.35,.2));T=[(big('JUST A SCENARIO',(0,.3,2.86),.205,WE(1.9),.02),.05,1.10),(big('THE BEEF: REAL!',(0,.3,2.86),.225,RG(),.03),1.28,99)]
    def u(p,t):
        o=t>1.25;[(c.pose(la=(.3,.15),ra=(.3,.15),le=1.3,re=1.3,brow=-.9,lid=.35,lean=.10+.06*sin(t*13)*o,look=(d*.9,0)),c.idle(1.)) for c,d in((a,1),(m,-1))];[hid(x,not(o and int(t*14+i*1.3)%3==0)) for i,x in enumerate(Z)];titles(T,t);camh(mix((-.8,-2.0,1.1),(0,-1.9,1.72),ease(t/1.2)),mix((0,.5,1.5),(0,.5,1.80),ease(t/1.2)),27-2*sm(1.2,1.5,t),t,.008+.04*math.exp(-abs(t-1.35)*7))
    return u
def b_isl():
    s=seaday(.06);L=[islet((x,y,-.02),k,i+2) for i,(x,y,k) in enumerate(((-1.02,1.35,.62),(-.50,1.75,.80),(-1.15,2.25,.72),(-.45,2.65,.60)))];b=bear((-.76,2.05,.16),.35,'smirk',.86);rock((1.12,1.75,-.2),1.,(.30,.34,.16),4,.8,.8,.55);j=jpn((.86,1.7,.28),-.55,'open',.80);F=[(big('MINE',(x,y,z),.13,RDK(),.02),0) for x,y,z in((-1.04,1.0,.42),(-.40,1.15,.50))];g=emp((.62,1.35,1.02));cap((0,0,0),(-.62,-.05,-.12),.022,STEEL(),g);[cap((-.62,-.05,-.12),(-.74,-.05,-.12+d*.10),.018,RED(),g) for d in(-1,1)]
    T=[(big(q,(x,.6,z),h,m,.03),d,e) for q,x,z,h,m,d,e in(('LITTLE ISLANDS',-.42,2.02,.195,BLK(),.12,1.16),('RUSSIA HAS THEM',-.33,2.20,.185,NV2(),1.20,1.96),('GIVE THEM BACK!',0,2.66,.225,RDK(),2.02,99))]
    def u(p,t):
        s.set(t);o=t>1.98;b.pose(la=(1.0,.9) if not o else (1.25,-.45),ra=(1.0,.9) if not o else (1.25,-.45),le=.7 if not o else 1.5,re=.7 if not o else 1.5,brow=-.3,look=(.7*o,0));b.idle(1.);b.mouth('smirk');h=abs(sin(t*10))*o;j.pose(la=(1.55,.1),ra=(1.55,.1) if o else (.4,.1),le=.1,re=.1,brow=.5 if not o else -.6,look=(-.8,0));j.root.location.z=.28+.10*h;j.idle(1.);j.mouth('open' if sin(t*15)>-.3 else 'flat');g.location=(.62-.18*sm(1.9,2.3,t)+.05*sin(t*14)*o,1.35,1.02+.10*h);hid(g,not o);[setattr(q,'scale',(pops(t,1.22+.12*i),)*3) for i,(q,_) in enumerate(F)]
        titles(T,t);k=sm(0,1.2,t);camh(mix(mix((-1.3,-1.1,.7),(-.35,-2.0,1.35),k),(0,-2.55,1.5),sm(1.85,2.2,t)),mix(mix((-.7,1.8,.6),(-.35,1.6,1.15),k),(0,1.5,1.42),sm(1.85,2.2,t)),27,t,.010)
    return u
# ================================================================ ROUNDS
def c_sold():
    W_((.03,.03,.06),.7);floor((.12,.13,.20),.5);A=[(pawn('b',(-1.12+.125*(i%9),.0+.21*(i//9),0),.50),.05+.010*i) for i in range(117)]+[(pawn('w',(.42+.19*(i%5),.1+.28*(i//5),0),.50),2.65+.03*i) for i in range(20)];T=[(big('ROUND 1',(0,1.5,2.50),.34,Y_(2.3),.02),.05,1.30),(big('1 MILLION+',(0,1.5,2.50),.32,RUT(),.03),1.60,2.70),(big('220,000',(0,1.5,2.50),.36,JPT(),.03),3.15,4.55),(big('YIKES.',(0,1.5,2.50),.42,RG(),.03),4.62,99),(big('RUSSIA',(-.55,1.5,2.02),.20,RUT()),1.05,99),(big('JAPAN',(.68,1.5,2.02),.20,JPT()),2.65,99)];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),220,.5,(.8,.85,1))
    def u(p,t): [setattr(o,'scale',(.50*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];titles(T,t);k=sm(2.5,2.9,t);z=sm(4.4,4.75,t);camh(mix(mix(mix((-1.7,-.9,.4),(-1.0,-1.7,1.15),ease(t/2.)),(1.1,-1.8,.8),k),(0,-2.45,1.8),z),mix(mix((-.35,.8,1.05),(.35,.7,1.28),k),(0,.9,1.22),z),27,t,.008+.05*math.exp(-abs(t-1.75)*8))
    return u
def d_tanks():
    W_((.34,.42,.56),1.,(.90,.80,.68));clouds(22,9,6,(.95,.93,.92));lawn((.26,.34,.12));light((-4,-5,6),(0,1,1),800,.8,(1,.90,.74));light((4,-3,3),(0,1,1),200,1,(.6,.8,1));A=tanks(mat('tkr',(.10,.16,.07),.75,noise=8),30,5,-.62,.9,.17,.44,.72)
    B=tanks(mat('tkj',(.36,.33,.22),.75,noise=8),3,1,.92,.9,.17,.44,.80,3);b=bear((-.62,.25,0),0,'smirk',.62);j=jpn((.92,.25,0),0,'flat',.60);D=sweat(j);T=[(big('ROUND 2',(-.42,.6,1.80),.27,RDK(),.02),.05,1.50),(big('THOUSANDS!',(-.42,.6,2.20),.25,NV2(),.03),2.02,2.92),(big('A FEW HUNDRED',(.14,.6,2.36),.24,RDK(),.02),3.45,4.20),(big('COOKED?',(.14,.6,2.36),.40,BLK(),.03),4.24,99)]
    def u(p,t):
        [(setattr(e.location,'y',.9+.72*(i//5)+3.5*(1-sm(.0+.015*i,.7+.02*i,t))+.03*sin(t*9+f)),setattr(e.location,'z',.012*abs(sin(t*23+f)))) for e,f,i in A];[setattr(e,'scale',(pops(t,2.85+.18*i),)*3) for e,f,i in B];cross_(b);b.idle(1.);b.mouth('grin' if t>2 else 'smirk');j.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.7,look=(-.8,0) if t<4.2 else (0,0));j.idle(1.);drip(D,t);titles(T,t);k=sm(.5,2.0,t);camh(mix(mix((-1.5,-1.3,.35),(-.45,-2.0,1.7),k),(.14,-2.85,1.55),sm(2.7,3.1,t)),mix(mix((-.62,1.2,.95),(-.42,1.3,1.10),k),(.14,1.0,1.14),sm(2.7,3.1,t)),27,t,.010+.03*math.exp(-abs(t-2.1)*6))
    return u
def d_swim():
    s=seaday(.09);e=emp((0,1.0,0));tk=emp((0,0,0),e);tank2(tk,mat('tkr',(.10,.16,.07),.75,noise=8),.36,1);b=bear((0,.05,.46),0,'open',.72);b.root.parent=e;R=tor((0,.0,.26),.68,.17,mat('rbr',(1,.70,.05),.35),e);dk=emp((0,-.86,.42),e);sph((0,0,0),(.15,.15,.15),mat('rbr'),dk,seg=22);lathe([(.0,-.10),(.05,-.04),(.06,.01)],mat('dko',(1,.33,.04),.4),dk,14).location=(0,-.13,-.02);dk.children[-1].rotation_euler=(-pi/2,0,0);[sph((d*.07,-.12,.05),(.025,.02,.03),BLK(),dk,seg=10) for d in(-1,1)]
    P=[sph((0,0,-9),(.05,)*3,mat('bbl',(.85,.95,1),.1,alpha=.7),None,seg=12) for _ in range(18)];S_=splash(20);D=sweat(b);T=[(big('NAH!',(0,.5,2.62),.58,RDK(),.04),.06,.95),(big("TANKS CAN'T SWIM",(0,.5,2.62),.205,RDK(),.03),1.0,99)]
    def u(p,t):
        s.set(t);k=sm(1.0,2.6,t);e.location=(0,1.0,.02+.05*sin(t*5)-.92*k*k);e.rotation_euler=(.10*sin(t*4),.10*sin(t*3)+.28*k,.12);b.pose(la=(2.6,.4+.3*sin(t*20)),ra=(2.6,.4-.3*sin(t*20)),le=.3,re=.3,brow=.8,look=(.6*sin(t*9),-.4));b.idle(1.);b.mouth('open');drip(D,t);r=random.Random(4)
        for i,q in enumerate(P): f=((t*1.3+i/18)%1);a=r.random()*6.28;q.location=(.75*cos(a),1.0+.6*sin(a),.02+.22*f) if t>.8 else (0,0,-9);q.scale=(.03+.06*f,)*3
        S_(t-.02,0,.6);titles(T,t);camh(mix((1.1,-1.9,.9),(0,-2.5,1.25),ease(t/1.2)),(0,.9,1.36),27,t,.012+.05*math.exp(-abs(t-.12)*8))
    return u
# ================================================================ STRATEGY
def g_plan():
    room((.10,.07,.04));box((.10,1.6,1.60),(2.3,.08,1.75),OAK(),None,bev=.03);box((.10,1.55,1.60),(2.14,.04,1.58),mat('brdg',(.015,.075,.050),.8),None,bev=0);w=mat('chk',(.92,.92,.88),.9,emit=.5);rd=mat('chr',(1,.35,.25),.9,emit=.9);y=1.515
    def ln(P,m=w,r=.014): return tube([(x,y,z) for x,z in P],r,m)
    ln([(-.90,1.20),(-.42,1.25),(-.38,1.6),(-.50,2.05),(-.90,2.10)]);text('RUSSIA',(-.655,y,1.66),.115,w,ext=.002);ln([(.62,1.10),(.98,1.25),(1.08,1.75),(.92,2.05),(.68,1.80),(.58,1.40),(.62,1.10)]);text('JAPAN',(.83,y,1.52),.10,w,ext=.002);[ln([(-.30+.085*i,z+.028*((-1)**i)) for i in range(10)],mat('chb',(.35,.70,1),.9,emit=.7),.010) for z in(1.12,1.98,2.12)];text('THE SEA',(.09,y,1.80),.105,mat('chb'),ext=.002)
    AR=[box((-.28+.115*i,y,1.50),(.075,.012,.030),rd,None,bev=0) for i in range(7)];hd=[ln([(.42,1.60),(.54,1.50),(.42,1.40)],rd,.016)];Q=text('???',(.10,y,1.24),.17,rd,ext=.002);b=bear((-.80,.62,0),.5,'smirk',.88);st=emp((0,0,0));cap((0,0,0),(.62,.18,.42),.016,OAK(),st);key3((0,.8,1.5),1.25);T=[(big('THE STRATEGY',(-.12,.5,2.70),.215,Y_(2.3),.02),.08,1.05),(big('CROSS THE SEA',(0,.5,2.92),.255,RUT(),.03),1.30,99)]
    def u(p,t): [setattr(o,'scale',(1 if t>1.35+.10*i else .001,)*3) for i,o in enumerate(AR)];hd[0].scale=(1 if t>2.05 else .001,)*3;Q.scale=(pops(t,2.25),)*3;b.pose(la=(1.55,.9+.12*sin(t*6)),ra=(.4,.15),le=.1,re=.4,brow=-.3 if t<2.2 else .6,look=(.8,.1));b.idle(1.);b.mouth('smirk' if t<2.2 else 'flat');st.location=(-.34,.47,1.10);st.rotation_euler=(0,.08*sin(t*6),0);titles(T,t);camh(mix((-1.0,-1.1,1.9),(0,-2.5,1.75),ease(t/1.1)),mix((-.4,1.2,1.7),(0,1.,1.86),ease(t/1.1)),27,t,.007)
    return u
def g_wait():
    s=seaday(.05);sph((0,1.6,-1.32),(2.6,1.9,1.5),mat('snd',(.78,.62,.38),.95,noise=10),None,seg=40);c=emp((0,1.1,.14));st=mat('dck',(.85,.10,.12),.7);[box((0,.30,.18),(.62,.62,.05),st,c,bev=.02),box((0,.72,.55),(.62,.05,.80),st,c,bev=.02,rot=(-.35,0,0))];[cap((d*.30,-.02,0),(d*.30,.62,.42),.022,WHT(),c) for d in(-1,1)];j=jpn((0,1.36,.10),0,'smirk',.88,False);j.gl=shades(j.head,True);um=emp((.88,1.8,.1));cap((0,0,0),(0,0,2.05),.03,OAK(),um);lathe([(.95,0),(.62,.20),(.25,.33),(.01,.37)],mat('umb',(.92,.92,.90),.7),um,24).location=(0,0,1.75)
    cu=emp((0,0,0));lathe([(.02,0),(.05,0),(.085,.05),(.09,.14),(.07,.14),(.02,.04)],mat('tcp',(.10,.30,.22),.3),cu,20);cyl((0,0,.115),.075,.01,mat('mtc',(.25,.50,.08),.4),cu);W=[sph((0,0,-9),(.03,)*3,mat('stm',(1,1,1),1,alpha=.35),None,seg=8) for _ in range(6)];T=[(big('JAPAN: *WAITS*',(0,.5,2.66),.235,RDK(),.03),.60,99)]
    def u(p,t): s.set(t);z=1.02+.12*sm(.9,1.3,t);j.pose(la=(.85,-.30),ra=(1.3+.35*sm(.9,1.3,t),-.18),le=1.2,re=1.35,brow=-.1,lid=.4,head=(-.06,.04*sin(t*3),0));j.idle(1.);j.mouth('smirk');cu.location=(-.10,.64,z);[(setattr(o,'location',(-.10+.03*sin(t*4+i),.64,z+.16+.30*f)),setattr(o,'scale',(.015+.035*f,)*3)) for i,o in enumerate(W) for f in[((t*.8+i/6)%1)]];titles(T,t);camh(mix((1.2,-1.5,.8),(0,-2.2,1.45),ease(t/1.2)),(0,1.1,mix(1.2,1.46,ease(t/1.2))),27,t,.007)
    return u
def g_boo():
    s=night_();bt=boat_(None,.62);b=bear((0,.05,.12),0,'flat',.86);b.root.parent=bt;q=submarine(None,.55);q.rotation_euler=(0,0,-.10);j=jpn((0,-.25,1.02),0,'open',1.05);j.root.parent=q;D=sweat(b);S_=splash(26);l=light((0,-2.0,3.0),(0,1.4,1.5),0,.4,(1,.92,.80));T=[(big('SUPER QUIET...',(-.32,.5,2.10),.19,WE(1.6),.02),.18,1.52),(big('BOO!',(0,.3,2.96),.62,Y_(2.5),.04),1.64,99)]
    def u(p,t):
        s.set(t);o=t>1.62;k=sm(1.55,1.80,t);bt.location=(-.42,.75,.05+.05*sin(t*3)+.14*math.exp(-abs(t-1.8)*5)*o);bt.rotation_euler=(.05*sin(t*3),.07*sin(t*2.3),0);b.pose(la=(.8,.5) if not o else (2.7,.4),ra=(.8,.5) if not o else (2.7,.4),le=.8 if not o else .2,re=.8 if not o else .2,brow=-.1 if not o else .9,look=(.9*sin(t*4),0) if not o else (0,.5),head=(0,0,.35*sin(t*4)) if not o else (0,0,0));b.idle(1.);b.mouth('flat' if not o else 'open');q.location=(.42,1.75,mix(-.95,.30,k));j.pose(la=(2.4,.6),ra=(2.4,.6),le=.3,re=.3,brow=-.3);j.idle(1.);hid(j.root,t<1.5);drip(D,t) if o else drip(D,-9);l.data.energy=420*k;S_(t-1.62,.42,1.2);titles(T,t)
        camh(mix((-1.2,-1.4,.9),(-.3,-2.0,1.2),ease(t/1.5)) if not o else mix((-.3,-2.0,1.2),(0,-2.75,1.35),k),mix((-.36,.8,1.22),(0,1.2,1.62),k),27,t,.006+.09*math.exp(-abs(t-1.68)*7)*o)
    return u
_sp=_load('uk_arg','../uk_arg/scenes.py');_cl=_sp._cl;_cm=_sp._cm;_sky=_sp._sky
def e_jet():
    _sky();C=_cl();dk=mat('stl',(.035,.040,.050),.5);J=[(jet(None,.86 if i==0 else .42),((0,1.3,1.05),(-1.0,2.7,1.6),(1.0,2.7,1.6),(-.55,3.8,2.2),(.55,3.8,2.2))[i],i) for i in range(5)]
    for o,_,_ in J:
        for q in o.children_recursive:
            if q.type=='MESH' and q.data.materials and q.data.materials[0].name.startswith('jgr'): q.data.materials[0]=dk
    a=jpn((0,.10,.16),0,'grin',.70);sg=shades(a.head,True);a.root.parent=J[0][0];T=[(big('STEALTH JETS!',(0,.6,2.96),.265,RDK(),.03),.40,1.52),(big('+1000 AURA',(0,.6,3.02),.31,mat('gdk',(.75,.38,.0),.4,emit=.5),.03),1.58,99)]
    def u(p,t):
        _cm(C,t,11);r_=2*pi*sm(.75,1.5,t)
        for o,(x,y,q),i in J: k=ease((t-(0 if i==0 else .25)-.10*i+.25)/.35);o.location=(x+.06*sin(t*3+i),mix(-4,y,k) if i else y,q+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i)+(r_ if i==0 else 0),0)
        cross_(a) if t>1.55 else a.pose(la=(1.4,.8),ra=(1.4,.8),le=.2,re=.2,brow=-.2);a.idle(1.);sg.scale=(1 if t>1.5 else .001,)*3;titles(T,t);y=sm(1.5,1.85,t);camh(mix(mix((1.7,-2.0,1.0),(0,-2.9,1.8),ease(t/1.2)),(-.2,-2.1,1.6),y),mix((0,1.2,1.68),(0,1.2,1.98),y),27,t,.014)
    return u
# ================================================================ PARTNERS
def h_usa():
    room((.05,.10,.26));j=jpn((-.55,.7,0),.15,'grin',.94);handset(j);a=am((.62,.80,0),-.2,'smirk',1.0,True);pp=emp((.02,-.10,1.05));box((0,0,0),(.58,.02,.66),PAP(),pp,bev=0);text('DEAL',(0,-.016,.14),.17,BLK(),pp,ext=.002);[box((0,-.014,.06-.07*i),(.42,.004,.012),mat('ink',(.03,.04,.10),.6),pp,bev=0) for i in range(3)];sc=tube([(-.18+.03*i,-.02,-.22+.035*sin(i*1.9)) for i in range(13)],.010,mat('sgb',(.02,.08,.55),.4),pp);key3((0,.7,1.5),1.15);S_=[light((d*1.6,2.6,3.4),(d*.5,.8,1.2),240,.4,c) for d,c in((-1,(1,.4,.4)),(1,(.4,.6,1)))]
    T=[(big('THE PARTNERS',(-.45,.3,2.62),.185,Y_(2.3),.02),.10,1.05),(big('AMERICA!',(0,.3,2.98),.38,SKT(),.03),1.82,2.60),(big('DEAL: SIGNED',(0,.3,2.98),.27,WE(2.),.03),2.68,99)]
    def u(p,t):
        o=t>1.75;k=sm(1.72,1.95,t);a.root.location=(mix(2.6,.62,k),.80,.10*abs(sin(t*9))*(o and t<2.6));hid(a.root,not o);j.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(.7*o,0),head=(0,0,.12));j.idle(1.);j.mouth('open' if sin(t*17)>0 and t<1.7 else 'grin');cross_(a) if t<2.6 else yes(a);a.idle(1.);pp.scale=(pops(t,2.62),)*3;pp.rotation_euler=(0,.06*sin(t*4),0);titles(T,t);camh(mix(mix((-1.1,-1.5,1.4),(-.45,-1.9,1.7),ease(t/1.2)),(0,-2.6,1.6),sm(1.6,1.95,t)),mix((-.5,.6,1.72),(0,.6,1.75),sm(1.6,1.95,t)),27,t,.008+.05*math.exp(-abs(t-1.9)*8))
    return u
def h_nk():
    W_((.05,.01,.01),.7);floor((.26,.05,.03),.3);b=bear((-.55,.7,0),.15,'flat',.96);handset(b);n=nkr((.60,.80,0),-.2,'grin',.94);C=[]
    r=random.Random(3);cm=mat('chl',(.90,.02,.01),.25);cg=mat('chg',(.05,.35,.03),.6)
    for i in range(16): e=emp((0,0,-9));tube([(0,0,.16),(.01,0,.05),(.035,0,-.06),(.09,0,-.15)],.034,cm,e);cap((0,0,.15),(-.02,0,.24),.012,cg,e);sph((0,0,.16),(.042,.042,.025),cg,e,seg=10);C.append((e,r.uniform(-1.2,1.2),r.uniform(.1,1.9),r.random(),r.random()*6))
    F=[(sph((0,0,-9),(.1,)*3,mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10),-1.5+.23*i,i*1.3) for i in range(14)];light((-1.8,-2.8,3.4),(0,.8,1.3),340,.5,WARM);light((2.4,-2,2.4),(0,.8,1.3),200,.5,(1,.5,.4));l=light((0,2.8,2.2),(0,.8,1.3),60,.5,(1,.35,.10));T=[(big('RUSSIA CALLS...',(-.45,.3,2.60),.175,RUT(),.02),.15,1.14),(big('NORTH KOREA',(0,.3,2.98),.265,NKT(),.03),1.20,2.05),(big('UH OH...',(0,.3,2.98),.34,WE(1.9),.03),2.10,2.84),(big('SPICY!!',(0,.3,2.98),.46,RG(),.04),2.90,99)]
    def u(p,t):
        o=t>1.16;k=sm(1.14,1.30,t);z=t>2.88;n.root.location=(.60,.80,mix(-2.2,0,k)+.07*abs(sin(t*9))*z);hid(n.root,not o);b.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=-.2 if not z else .3,look=(.7*o,0),head=(0,0,.10));b.idle(1.);b.mouth('open' if sin(t*17)>0 and not o else 'smirk');(yes(n) if t<2.1 else cross_(n));n.idle(1.)
        for e,x,y,f,a in C: q=(f+t*.9)%1;e.location=(x,y,3.4-3.6*q) if t>2.8+.3*f else (0,0,-9);e.rotation_euler=(t*3+a,.6*sin(t*4+a),a)
        [(setattr(o_,'location',(x,2.1,.12+.10*sin(t*9+f)) if z else (0,0,-9)),setattr(o_,'scale',(.12,.10,.34+.14*sin(t*15+f)))) for o_,x,f in F];l.data.energy=60 if not z else 420+120*sin(t*18);titles(T,t);camh(mix(mix((-1.1,-1.5,1.4),(-.45,-1.9,1.7),ease(t/1.0)),(0,-2.6,1.6),sm(1.0,1.3,t)),mix((-.5,.6,1.74),(0,.6,1.77),sm(1.0,1.3,t)),27,t,.008+.05*math.exp(-abs(t-1.25)*8)+.05*math.exp(-abs(t-2.95)*7))
    return u
# ================================================================ 1905
def oldship(p=None,k=1.):
    """generic old steamship, bow toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;h=mat('osh',(.045,.05,.06),.6);y=mat('osy',(.80,.55,.18),.6);V=[(-.30,1.5,0),(.30,1.5,0),(.34,-.8,0),(0,-1.6,0),(-.34,-.8,0),(-.36,1.65,.42),(.36,1.65,.42),(.40,-.8,.42),(0,-1.75,.52),(-.40,-.8,.42)];me=bpy.data.meshes.new('os');me.from_pydata(V,[],[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9),(5,6,7,8,9),(4,3,2,1,0)]);me.materials.append(h);o=bpy.data.objects.new('os',me);lib.S.collection.objects.link(o);o.parent=e
    box((0,.05,.58),(.50,1.5,.26),y,e,bev=.03);box((0,-.62,.80),(.40,.32,.26),y,e,bev=.03);[cyl((0,y_,1.05),.12,.80,y,e,bev=.01) for y_ in(-.10,.42)];[cyl((0,y_,1.42),.125,.12,BLK(),e) for y_ in(-.10,.42)];[cap((0,y_,.5),(0,y_,1.75),.022,OAK(),e) for y_ in(-.95,1.15)];return e
def i_guess():
    W_((.045,.030,.015),.7);floor((.24,.15,.07),.4);box((0,3.0,2),(16,.1,9),mat('swl',(.30,.20,.10),.9,noise=6),None,bev=0);b=bear((-.66,.9,0),.1,'smirk',.94);j=jpn((.66,.9,0),-.1,'smirk',.92);g=mat('frm',(.85,.55,.14),.25,.9)
    for x in(-.66,.66): [box((x+d*.60,.45,1.22),(.07,.10,2.2),g,None,bev=.02) for d in(-1,1)];[box((x,.45,z),(1.27,.10,.07),g,None,bev=.02) for z in(.12,2.32)]
    Q=big('?',(0,.1,1.10),.75,Y_(2.4),.05);La=light((-.66,-1.2,4.4),(-.66,.9,1.),0,.15,(1,.90,.7),'SPOT',.42);Lb=light((.66,-1.2,4.4),(.66,.9,1.),0,.15,(1,.90,.7),'SPOT',.42);light((0,-3,2.6),(0,.8,1.2),150,.8,(1,.85,.62));T=[(big('GUESS WHO WON?',(0,.2,2.86),.235,WE(1.9),.02),.30,1.12),(big('1905',(0,.2,2.86),.50,Y_(2.3),.03),1.18,99)]
    def u(p,t): s_=int(t*5)%2;La.data.energy=1100*(1-s_)+60;Lb.data.energy=1100*s_+60;cross_(b,look=(.8,0));cross_(j,look=(-.8,0));b.idle(1.);j.idle(1.);Q.scale=(pops(t,.25)*(1+.08*sin(t*9)),)*3;Q.rotation_euler=(pi/2,0,.35*sin(t*3));titles(T,t);camh(mix((-.8,-1.8,.9),(0,-2.75,1.55),ease(t/1.1)),(0,.6,1.70),27,t,.008+.04*math.exp(-abs(t-1.25)*8))
    return u
def i_ship():
    W_((.50,.36,.20),1.,(1.,.78,.48));clouds(24,9,6,(1,.86,.68));light((-4,-5,6),(0,1,1),760,.8,(1,.84,.58));light((4,-3,3),(0,1,1),220,1,(1,.75,.55));s=Sea(cy=10,w=46,d=44,amp=.10,col=(.05,.15,.18));A=[(oldship(None,.62),0,1.5,0),(oldship(None,.44),-1.0,3.3,1),(oldship(None,.44),1.05,3.6,2),(oldship(None,.40),0,5.2,3)];b=bear((0,-.45,.60),0,'grin',.72);b.root.parent=A[0][0];b.root.scale=tuple(x*1.25 for x in b.root.scale);k_=mat('smk3',(.05,.045,.04),1,alpha=.55);P=[(sph((0,0,-9),(.1,)*3,k_,None,seg=10),i) for i in range(16)]
    wf=emp((.30,.75,.60));cap((0,0,0),(0,0,1.25),.02,OAK(),wf);fl=box((.27,0,1.05),(.52,.015,.36),WHT(),wf,bev=0);M=[big('MONTH %d'%(i+1),(0,.6,2.58),.30,RDK(),.02) for i in range(7)];T=[(big('7 MONTHS!!',(0,.6,2.58),.34,RDK(),.03),1.32,2.20),(big('LOST...',(0,.6,2.58),.40,BLK(),.03),2.42,2.98),(big('IN 2 DAYS!',(0,.6,2.58),.32,RDK(),.03),3.02,99)]
    def u(p,t):
        s.set(t);o=t>2.38
        for e,x,y,i in A: e.location=(x+.04*sin(t+i),y-.05*t,.02+.05*sin(t*2+i));e.rotation_euler=(.04*sin(t*2+i),.05*sin(t*1.6+i),0)
        for q,i in P: f=(t*.7+i/16)%1;e=A[i%4][0];r=e.scale[0];q.location=(e.location.x+.5*f*(1 if not o else .2),e.location.y+.2+1.2*f,e.location.z+r*1.5+.7*f);q.scale=(.06+.20*f,)*3
        b.pose(la=(.95,-.55) if not o else (1.3,.2),ra=(2.2,-.5) if not o else (1.3,.2),le=1.7 if not o else 1.5,re=1.5,brow=-.2 if not o else .8,lid=.3*o,look=(0,0));b.idle(1.);b.mouth('grin' if not o else 'flat');wf.location=(.26,.72,mix(-1.3,.55,sm(2.35,2.65,t)));wf.rotation_euler=(0,.12*sin(t*6),0);[setattr(m,'scale',(pops(t,.16+.155*i,12) if .16+.155*i<=t<.16+.155*(i+1) else .001,)*3) for i,m in enumerate(M)];titles(T,t)
        camh(mix(mix((-1.6,-1.4,.5),(0,-2.6,1.7),sm(0,1.5,t)),(0,-2.0,1.45),sm(2.3,2.6,t)),mix((0,1.5,1.0),(0,1.3,1.42),sm(0,1.5,t)),27,t,.012)
    return u
def i_win():
    W_((.10,.01,.015),.7);floor((.30,.04,.05),.3);sph((0,3.4,1.7),(1.5,.05,1.5),mat('sun3',(.85,.02,.03),.6,emit=.35),None,seg=48);box((0,.8,.16),(1.1,.8,.32),mat('pd0',(.85,.55,.05),.4),None,bev=.03);j=jpn((0,.8,.32),0,'open',1.0);C=Conf(50,3,.9);key3((0,.7,1.6),1.2);T=[(big('JAPAN!!',(0,.3,3.02),.44,Y_(2.4),.04),.06,99)]
    def u(p,t): C(t+.4);yes(j);j.root.location.z=.32+.16*abs(sin(t*10));j.idle(1.);j.mouth('open');titles(T,t);camh(mix((0,-1.6,.8),(0,-2.7,1.6),ease(t/.35)),(0,.7,1.86),27,t,.010+.06*math.exp(-t*6))
    return u
# ================================================================ SERIOUS + END
def crane(p=None,k=1.,c=(.90,.88,.84)):
    """folded paper crane, beak toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;V=[(0,0,-.10),(-.10,0,.10),(.10,0,.10),(0,-.07,.04),(0,.07,.04),(-.02,-.42,.26),(-.02,.42,.26),(-.30,0,.34),(-.42,0,.27),(.36,0,.36),(-.07,0,0),(.07,0,0)];F=[(1,3,0),(2,0,3),(1,0,4),(2,4,0),(1,5,3),(3,5,2),(1,4,6),(4,2,6),(1,10,7),(7,8,1),(2,9,11)];me=bpy.data.meshes.new('cn');me.from_pydata(V,[],F);me.materials.append(mat('org%d'%int(c[1]*99+c[2]*9),c,.85));o=bpy.data.objects.new('cn',me);lib.S.collection.objects.link(o);o.parent=e;return e
def j_quiet():
    """serious part: paper cranes hanging in a dark, quiet room; no jokes, nothing of the event itself is shown"""
    W_((.008,.010,.022),.5,(.03,.035,.07));floor((.05,.05,.07),.35);r=random.Random(8);A=[];pal=((.90,.88,.84),(.80,.42,.36),(.86,.68,.38),(.50,.62,.74),(.74,.56,.66))
    for i in range(26):
        x=r.uniform(-1.5,1.5);y=r.uniform(.6,3.4);z=r.uniform(.45,2.5);k=r.uniform(.55,.80)
        if i<4: x,y,z,k=((-.52,.45,1.15),(.50,.60,1.45),(-.10,.85,.75),(.10,1.1,1.95))[i]+(.85,)
        e=emp((x,y,z));c=crane(e,k,pal[i%5]);cap((0,0,.08),(0,0,4.),.0022,mat('thr',(.6,.6,.65),.8),e);A.append((e,x,z,r.random()*6))
    light((-1.6,-1.8,3.0),(0,1,1.3),85,.5,(1,.80,.55));light((2.,-1.,2.4),(0,1.4,1.3),36,.6,(.55,.7,1));light((0,4.6,3.4),(0,1,1.3),90,.8,(1,.72,.45));T=[(big('NOBODY WINS',(0,.4,1.36),.235,WE(1.4)),5.95,99)]
    def u(p,t): [(setattr(e,'location',(x+.02*sin(t*.7+f),e.location.y,z+.012*sin(t*.9+f))),setattr(e,'rotation_euler',(0,.03*sin(t*.8+f),.7*sin(t*.35+f)))) for e,x,z,f in A];titles(T,t);camh(mix((-.45,-1.4,1.0),(.05,-2.3,1.35),ease(p)),mix((-.1,.8,1.05),(0,1.,1.35),ease(p)),27,t,.003)
    return u
def m_end():
    ring_();a=bear((-.58,.55,0),.35,'smirk',.98);n=jpn((.56,.55,0),-.35,'smirk',.98);T=[(big('NO NUKES.',(0,.3,3.30),.34,WE(1.9),.02),.80,1.62),(big('1 VS 1',(0,.3,3.30),.46,Y_(2.3),.03),1.66,3.18),(big('WHO YOU GOT?',(0,.3,3.30),.275,Y_(2.3),.02),3.22,99),(big('RUSSIA?',(-.52,.3,2.92),.23,RUT()),2.24,99),(big('JAPAN?',(.52,.3,2.92),.25,JPT()),2.82,99)];La=light((-.56,-.8,4.6),(-.56,.6,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((.56,-.8,4.6),(.56,.6,.6),0,.15,(1,.7,.7),'SPOT',.36)
    def u(p,t):
        A=2.22<t<2.72;B=2.8<=t<3.18;La.data.energy=900*A+450*(t>3.2);Lb.data.energy=900*B+450*(t>3.2)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((1.3,-1.6,.5),(0,-2.95,1.7),ease(t/1.8)),(0,.5,mix(1.5,1.88,ease(t/1.8))),26,t,.010)
    return u
CUTS=[(0,a_sign,'cut'),(5.62,b_vs,'whip'),(8.78,b_stare,'cut'),(11.62,b_isl,'whip'),(15.30,c_sold,'whip'),(20.58,d_tanks,'whip'),(25.98,d_swim,'cut'),(28.60,g_plan,'whip'),(31.38,g_wait,'cut'),(32.76,g_boo,'cut'),(35.28,e_jet,'whip'),(38.30,h_usa,'whip'),(41.72,h_nk,'whip'),(45.72,i_guess,'cut'),(48.10,i_ship,'whip'),(52.00,i_win,'flash'),(52.90,j_quiet,'black'),(59.28,m_end,'whip')]
END=63.3
