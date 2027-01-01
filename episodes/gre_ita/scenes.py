"""Greece vs. Italy, a friendly debate on the 3D flag map: the claw of Archimedes against the Roman fleet, soldiers, tanks, six thousand islands, Emperor Nero who 'won' an Olympic race he never finished, two deals with France, stealth jets as the deciding round. Cartoon figures without any likeness, no logos. The quiet part: the winter war of 1940 in the mountains."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
gre=du.gre;_e=_load('ita_esp','ita_esp/scenes.py');ita=_e.ita;ITT=_e.ITT;FRT=_e.FRT;sailship=_load('egy_tur','egy_tur/scenes.py').sailship;handset=_load('emu_war','emu_war/scenes.py').handset;bigphone=_load('us_world','us_world/scenes.py').bigphone;_n=_load('aus_nzl','aus_nzl/scenes.py');horse=_n.horse;_f=_load('fin_swe','fin_swe/scenes.py');pine=_f.pine;_r=_load('rus_usa','rus_usa/scenes.py');tundra=_r.tundra;snow=_r.snow;nohair=_load('egy_tur','egy_tur/scenes.py').nohair;beach_=_load('bra_por','bra_por/scenes.py').beach_;sea_=_load('aus_idn','aus_idn/scenes.py').sea_
INK=lambda:mat('ink',(.010,.010,.013),.95);GRT=lambda:mat('grt3',(.40,.68,1),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));MRB=lambda:mat('mrb',(.86,.83,.76),.5,noise=4)
NAT.update(rom=('rrr',0),ner=('www',0),s40=('ggg',0),s41=('sss',0))
def rom(loc,rz=0,mood='flat',k=.9):
    """Roman soldier: bronze helmet with a red crest"""
    c=nat('rom',loc,rz,mood,k);H=c.head;m=mat('brz',(.78,.45,.13),.26,.85);b=mat('rcr',(.62,.02,.02),.8,noise=18);lathe([(.44,.0),(.435,.10),(.40,.21),(.30,.31),(.14,.37),(.01,.38)],m,H,40).location=(0,.05,.52);[sph((0,.05-.40*cos(a),.60+.46*sin(a)),(.055,.12,.12),b,H,seg=12) for a in[.55+.235*i for i in range(12)]];return c
def nerd(loc,rz=0,mood='grin',k=1.):
    """the Greek maths fan: big round glasses, grey curls, white cloth"""
    c=nat('ner',loc,rz,mood,k);nohair(c);H=c.head;h=mat('nrh',(.55,.53,.50),.8);[sph((.36*cos(a),.08+.34*sin(a),.44+.10*(i%2)),(.13,.13,.14),h,H,seg=14) for i,a in enumerate([.2+.34*i for i in range(9)])];[sph((-.24+.12*i,-.16,.68),(.10,.10,.09),h,H,seg=14) for i in range(5)];sph((0,.06,.58),(.36,.32,.22),h,H,seg=24);[tor((d*.15,-.36,.30),.125,.018,BLK(),H,(pi/2,0,0)) for d in(-1,1)];cap((-.03,-.38,.30),(.03,-.38,.30),.014,BLK(),H);cap((-.24,-.20,1.12),(.22,-.24,.60),.05,mat('tgb',(.05,.25,.70),.8),c.body);return c
def emperor(loc,rz=0,mood='grin',k=1.):
    """Roman emperor: purple cloak, golden laurel"""
    c=nat('ner',loc,rz,mood,k);H=c.head;p=mat('pur',(.26,.02,.30),.7,noise=8);hair0(H,mat('neh',(.35,.14,.03),.6));[sph((.37*cos(a),.03+.36*sin(a),.56),(.045,.09,.06),G(),H,rot=(0,0,a),seg=10) for a in[.3*i for i in range(21)] if not(4.3<a<5.1)];cap((-.26,-.16,1.14),(.20,-.26,.56),.085,p,c.body);box((0,.30,.72),(.52,.06,.86),p,c.body,bev=.03);return c
class Claw:
    """wooden crane with an iron grab"""
    def __init__(s,loc):
        w=mat('clw',(.34,.19,.08),.9,noise=8);i=mat('cli',(.20,.21,.23),.35,.7);s.r=emp(loc);[cap((d*.42,0,0),(0,0,1.9),.085,w,s.r) for d in(-1,1)];cap((-.3,0,.9),(.3,0,.9),.06,w,s.r);s.a=emp((0,0,1.9),s.r);cap((.95,0,-.20),(-2.25,0,.55),.095,w,s.a);box((.95,0,-.30),(.42,.42,.42),mat('stw',(.42,.40,.37),.95,noise=6),s.a,bev=.05);s.h=emp((-2.25,0,.55),s.a);s.rope=cyl((0,0,-.35),.025,.7,mat('rop',(.55,.42,.22),.95),s.h);s.g=emp((0,0,-.70),s.h);sph((0,0,0),(.13,.13,.13),i,s.g,seg=16);s.f=[]
        for k in range(4): q=emp((0,0,0),s.g,(0,0,k*pi/2+.4));e=emp((0,0,0),q);tube([(.04,0,0),(.30,0,-.10),(.40,0,-.34),(.26,0,-.58),(.10,0,-.66)],.045,i,e);s.f.append(e)
    def grip(s,a): [setattr(e,'rotation_euler',(0,a,0)) for e in s.f]
A_=dict(n='Greece',t='GREECE',h=.44,flag=('gr',{'panel':10}),f=gre,at=(22.0,39.6),view=(23.6,38.1,4.5,.78,.05),num=(18.3,35.4),col=GRT,pc='b',tk=(.20,.28,.16),k=.50,win=2.5)
B_=dict(n='Italy',t='ITALY',h=.56,flag=('it',{'panel':3}),f=ita,at=(11.6,43.5),view=(12.2,42.2,6.8,.76,.08),num=(7.2,38.6),col=ITT,pc='g',tk=(.16,.30,.14),k=.74,win=3.3)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip)
        for n,w in(('Greece',.009),('Italy',.016)):
            for o in M.c[n].children:
                if o.data.dimensions=='3D': o.data.bevel_depth=w
        return M
D=Duel_(A_,B_,(-2,36,31,50),.44,41.,((7.5,45.8,.34),(9.5,46.4,.36),(11.5,46.6,.34),(21.0,42.3,.20)))
# ================================================================ HOOK
def coast():
    daysky((.30,.58,.92));S=Sea(cy=12,w=46,d=34,amp=.06,col=(.02,.20,.34));light((-4,-4,6),(0,1,1),780,.9,(1,.92,.80));light((3,-3,3),(0,1,1),250,.9,(.75,.85,1));return S
def a_nerd():
    S=coast();box((0,-.1,-.10),(9,2.7,.40),mat('wal',(.66,.56,.40),.95,noise=6),None,bev=.04);[box((-3.2+.8*i,1.1,.32),(.46,.30,.44),mat('wal',(.66,.56,.40),.95,noise=6),None,bev=.03) for i in range(9) if abs(-3.2+.8*i)>.9];c=nerd((-.30,.45,.10),0,'grin',.96);bd=emp((.62,.72,1.0),None,(0,0,-.3));box((0,0,0),(.80,.05,.95),mat('brd',(.02,.10,.07),.8),bd,bev=.02);w=WE(1.1);[cap(a,b,.012,w,bd) for a,b in(((-.28,-.04,-.28),(.28,-.04,-.28)),((-.28,-.04,-.28),(.28,-.04,.28)),((.28,-.04,-.28),(.28,-.04,.28)))];tor((-.16,-.04,.20),.11,.010,w,bd,(pi/2,0,0));[cap((.72+d*.25,.72,.55),(.72+d*.32,.78,.08),.025,OAK(),None) for d in(-1,1)]
    SH=[(sailship(None,k)[0],x,y) for x,y,k in((-1.9,8.0,.62),(.2,9.6,.62),(2.4,8.4,.62),(-3.6,11.5,.6),(4.2,12,.6))];H=hud(('MATH NERD...',.33,INK(),.20,1.42),('VS. ROMAN NAVY?!',.235,RDK(),1.48,99),y=.92)
    def u(p,t):
        S.set(t);z=sm(1.35,1.75,t)
        for o,x,y in SH: o.location=(x,y-1.0*t,.02+.05*sin(t*2+x));o.rotation_euler=(.03*sin(t*2+x),.05*sin(t*1.7+x),0)
        (c.pose(la=(.5,.1),ra=(1.5,.75+.15*sin(t*12)),le=.4,re=.5,brow=.3,look=(.7,0)) if t<1.5 else c.pose(la=(2.4,.3),ra=(2.4,.3),le=.4,re=.4,brow=.95,look=(.6*sin(t*6),.3)));c.idle(1.);c.mouth('grin' if t<1.5 or sin(t*13)>0 else 'open');titles(H,t);camh(mix(mix((.6,-1.6,1.5),(0,-2.3,1.62),ease(t/1.3)),(0,-2.8,2.35),z),mix((-.1,.7,1.45),(0,2.6,1.20),z),28,t,.008+.04*math.exp(-abs(t-1.55)*8))
    return u
def a_claw():
    S=coast();wl=mat('wal',(.66,.56,.40),.95,noise=6);box((1.95,2.6,.55),(1.5,2.2,1.3),wl,None,bev=.04);[box((1.35+.45*i,1.6,1.32),(.28,.22,.26),wl,None,bev=.03) for i in range(4)];C=Claw((1.75,2.5,1.18));c=nerd((1.32,1.95,1.20),-.25,'grin',.52);bt,F=sailship(None,.62);P=emp((0,0,0));bt.parent=P;rs=[rom((x,y,.33),0,'open',.46) for x,y in((-.13,-.42),(.14,.16))];[setattr(q.root,'parent',bt) for q in rs];fl=rom((0,0,-9),0,'open',.34);SP=smoke(12,(.80,.90,.97),.7);B2=sailship(None,.5)[0];B2.location=(-3.0,8,0);H=hud(('A GIANT CLAW!!',.29,RDK(),.95,1.52),('IT GRABBED SHIPS!',.235,INK(),1.58,2.72),('2,000+ YEARS AGO',.235,INK(),2.78,4.60),('BRO, WHAT?!',.36,RDK(),4.66,99),y=.92)
    def u(p,t):
        S.set(t);dn=sm(.55,1.0,t);up=sm(1.55,2.3,t);C.a.rotation_euler=(0,mix(.10,-.34,dn)+.46*up,0);C.h.rotation_euler=(0,-C.a.rotation_euler.y,0);C.grip(mix(-.55,.10,sm(1.0,1.25,t)))
        bpy.context.view_layer.update();g=C.g.matrix_world.translation;sw=.10*sin(t*3)*up
        P.location=(mix(-1.3,g.x,sm(.3,1.0,t)),2.5-.42*up,mix(.02+.04*sin(t*2),g.z-1.16,up));P.rotation_euler=(1.0*up,sw,.5-.1*up)
        for i,q in enumerate(rs): q.pose(la=(2.5,.3*sin(t*16+i)),ra=(2.5,-.3*sin(t*16+i)),le=.3,re=.3,brow=.98,look=(.9*sin(t*7+i),.3)) if t>1.1 else q.pose(la=(.6,.1),ra=(.6,.1),le=.5,re=.5,brow=.5,look=(.3,.9));q.idle(1.);q.mouth('open' if t>1.1 else 'flat')
        f=(t-2.35)/.75;fl.root.location=(mix(-.55,-1.25,f),2.0,1.5+.9*f-2.6*f*f) if 0<f<1 else (0,0,-9);fl.root.rotation_euler=(f*5,f*3,0);fl.pose(la=(2.6,.4),ra=(2.6,.4),le=.2,re=.2,brow=.98);fl.mouth('open')
        for i,x in enumerate(SP): q=(t-2.98-.015*i)/.7;x.location=(-1.2+.5*q*cos(i*2.1),2.0+.3*q*sin(i*2.1),.1+1.0*q-1.1*q*q) if 0<q<1 else (0,0,-9);x.scale=(.07*(1-q*.6),)*3 if 0<q<1 else (.01,)*3
        c.pose(la=(2.4+.2*sin(t*14),.3),ra=(2.4-.2*sin(t*14),.3),le=.4,re=.4,brow=-.2,look=(-.7,0));c.idle(1.);c.mouth('grin');titles(H,t);z=sm(4.5,4.8,t);camh(mix(mix((-.5,-2.4,1.2),(.1,-3.1,1.7),ease((t-.9)/1.)),(-.2,-.9,1.65),z),mix((0,2.4,1.45),(-.45,2.5,1.75),z),30,t,.010+.06*math.exp(-abs(t-1.15)*8)+.03*math.exp(-abs(t-4.7)*8))
    return u
def b_vs(): return D.vs(.36,.86,.52)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.50),[dict(i=0,t=0,tt=[('GREECE',.44,GRT(),1.58,2.28),('140,000',.44,WE(2.),2.34,3.18),(SC[0],.15,SC[2](),.05,3.18,.56)],kind='pawn',n=14,d=.27,ps=.55,ts=1.6,dt=.06),dict(i=1,t=3.24,tt=[('ITALY',.56,ITT(),3.26,3.90),('160,000',.44,WE(2.),3.96,4.50),('CLOSE!!',.46,RG(),4.56,5.04)],kind='pawn',n=16,d=.40,ps=.75,ts=3.4,dt=.05)],(5.10,'1 : 0 ITALY',.36,1))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.30),[dict(i=1,t=0,tt=[('ITALY',.56,ITT(),1.36,1.92),('200',.60,WE(2.),1.98,2.54)],kind='tank',n=5,d=.62,k=1.2,ts=1.3,dt=.08),dict(i=0,t=2.64,tt=[('GREECE?',.40,GRT(),2.60,3.34),('1,000+!!',.46,WE(2.),3.40,4.12)],kind='tank',n=26,d=.25,k=1.05,ts=2.9,dt=.03)],(4.18,'1 : 1',.66,0))
def d_park():
    """tanks everywhere, even on the balcony and the sunbed"""
    daysky((.30,.58,.94));box((0,6,-.05),(30,20,.1),mat('pv',(.74,.70,.62),.95,noise=6),None,bev=0);w=mat('hsw',(.92,.92,.90),.9);b=mat('hsb',(.03,.16,.55),.6);[(box((x,4.2,h/2),(1.7,1.6,h),w,None,bev=.04),box((x,3.38,.52),(.42,.05,1.0),b,None,bev=.02),[box((x+d*.52,3.38,h-.55),(.34,.05,.42),b,None,bev=.02) for d in(-1,1)]) for x,h in((-1.75,2.0),(.15,2.5),(2.0,1.8))];sph((.15,4.2,2.5),(.62,.62,.52),b,None,seg=32);T=[]
    for x,y,z,k,r in((-1.75,3.9,2.02,.26,.5),(2.0,3.9,1.82,.26,-.5),(-1.35,2.3,0,.34,.5),(1.35,2.4,0,.34,-.5),(-1.1,1.0,0,.30,.7),(1.12,1.0,0,.30,-.7),(0,3.0,0,.30,0)): o=emp((x,y,z));tank2(o,mat('tkp',(.20,.28,.14),.6),k,1);o.rotation_euler=(0,0,r);T.append((o,z))
    c=gre((0,1.0,0),0,'grin',.90);S2=sweat(c);light((-3,-4,5),(0,1,1),780,.8,(1,.92,.80));light((3,-3,3),(0,1,1),260,.8,(.8,.88,1));H=hud(('PARK THEM WHERE?!',.235,INK(),.05,99),y=.94)
    def u(p,t):
        for i,(o,z) in enumerate(T): k=ease((t-.04*i)/.2);o.location.z=z+1.6*(1-k)
        c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.9*sin(t*6),0));c.idle(1.);c.mouth('grin');drip(S2,t);titles(H,t);camh(mix((.5,-1.9,1.3),(0,-2.95,1.7),ease(t/.8)),(0,1.5,1.45),30,t,.009)
    return u
# ================================================================ STRATEGY
ISL=[(20.5,38.3),(20.75,37.8),(23.0,36.2),(24.4,36.75),(24.9,37.45),(25.4,37.05),(25.4,36.4),(25.0,35.2),(27.1,35.6),(28.0,36.2),(27.2,36.85),(26.9,37.75),(26.1,38.4),(26.3,39.15),(25.3,39.9),(24.6,40.7),(24.6,38.9),(24.0,38.4),(19.9,39.6)]
def g_isl():
    M=D.map();g=gre(M.P(22.0,39.6,M.top),0,'smirk',.50);lean(g);a=ita(M.P(16.3,40.3,M.top),0,'grin',.42);lean(a,-.15);bt,F=sailship(None,.20);wr=emp((0,0,0));bt.parent=wr;W=[M.P(18.6,39.6),M.P(19.0,37.6),M.P(21.5,35.9),M.P(24.2,36.0),M.P(25.9,37.1),M.P(26.0,38.9)];FL=[]
    for i,(x,y) in enumerate(ISL): e=emp(M.P(x,y,.10));cap((0,0,0),(0,0,.34),.012,WHT(),e);[box((.045+.06*j,0,.28),(.06,.008,.12),m_,e,bev=0) for j,m_ in enumerate((mat('flgn',(.01,.30,.09),.7,emit=.12),WHT(),RED()))];FL.append((e,1.5+.085*i))
    RN=[(tor(tuple(M.P(x,y,.12)),.10,.014,Y_(2.4)),i) for i,(x,y) in enumerate(ISL)];H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,1.22),('THE GREEK ISLANDS',.225,WE(2.),1.28,3.28),('HOW MANY?',.36,Y_(2.3),3.34,3.78),('6,000!!',.56,WE(2.),3.84,99),y=.90)
    def u(p,t):
        k=sm(.9,3.3,t)*(len(W)-1);i=min(int(k),len(W)-2);q=W[i].lerp(W[i+1],k-i);d=W[i+1]-W[i];wr.location=q+Vector((0,0,.03+.02*sin(t*7)));wr.rotation_euler=(.08*sin(t*5),.10*sin(t*6),math.atan2(d.y,d.x)+pi/2)
        for e,d_ in FL: e.scale=(pops(t,d_,9),)*3
        for o,i in RN: f=(t*1.4+i*.13)%1;o.scale=((.6+1.1*f)*(t>3.8)+.001,)*3
        cross_(g);g.idle(1.);g.mouth('smirk' if t<3.8 else 'grin');(fists(a,t) if t<3.8 else a.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.98));a.idle(1.);a.mouth('grin' if t<3.8 else 'open');titles(H,t);v=fly((M.P(17.5,39.8,.3),4.2,.70,-.1),(M.P(23.4,38.0,.2),5.6,.92,.05),(t-.8)/.6,1.);z=sm(3.7,4.0,t);look(v[0],v[1]*(1-.12*z),v[2],v[3],t=t,amt=.008+.03*math.exp(-abs(t-3.9)*8))
    return u
def islet(loc,k=1.,tree=True):
    e=emp(loc);e.scale=(k,)*3;sph((0,0,-.10),(.62,.50,.32),mat('isd',(.78,.66,.42),.95,noise=8),e,seg=28);sph((0,.05,.03),(.44,.36,.25),mat('isg',(.16,.36,.10),.95,noise=10),e,seg=24)
    if tree: box((.20,.10,.34),(.26,.24,.24),WHT(),e,bev=.02);sph((.20,.10,.46),(.12,.12,.10),mat('hsb',(.03,.16,.55),.6),e,seg=18)
    return e
def g_miss():
    S=coast();I0=islet((-.45,1.2,0),1.15,False);a=ita((-.45,1.15,.28),.2,'grin',.74);IS=[(islet((x,y,-1.),k),x,y,d) for x,y,k,d in((.88,1.7,.80,.05),(-1.6,3.0,.9,.95),(1.9,3.4,.9,1.02),(.2,4.0,1.0,1.09),(-3.0,5.2,1.,1.16),(3.2,5.6,1.,1.2),(1.1,6.2,1.,1.25),(-1.1,6.6,1.,1.3))];g=gre((.80,1.55,0),-.35,'grin',.50);f_=emp((.34,-.05,-.1),I0);cap((0,0,0),(0,0,1.25),.02,WHT(),f_);[box((.09+.15*j,0,1.08),(.15,.015,.30),m_,f_,bev=0) for j,m_ in enumerate((mat('flgn',(.01,.30,.09),.7,emit=.12),WHT(),RED()))];S2=sweat(a);H=hud(('MISSED ONE!',.31,RDK(),.10,.92),('AND ANOTHER ONE!',.215,INK(),1.10,99),y=.86)
    def u(p,t):
        S.set(t);o=t>.95
        for e,x,y,d in IS: k=ease((t-d)/.22);e.location.z=mix(-1.2,0,k)+.06*max(0,sin((t-d)*14))*math.exp(-(t-d)*4)*(t>d)
        g.root.location.z=mix(-1.6,.24,ease((t-.05)/.22));g.pose(la=(.6,.1),ra=(2.4,.3+.3*sin(t*16)),le=.3,re=.4,brow=.2,look=(-.7,.1));g.idle(1.);g.mouth('grin');a.pose(la=(1.1,.3),ra=(1.1,.3),le=.9,re=.9,brow=.9,look=(.9,0)) if not o else a.pose(la=(2.55,.25),ra=(2.55,.25),le=1.0,re=1.0,brow=.98,look=(.9*sin(t*10),0));a.idle(1.);a.mouth('flat' if t<.3 else 'open');drip(S2,t);titles(H,t);z=sm(.9,1.25,t);camh(mix((.4,-1.7,1.5),(0,-2.9,2.2),z),mix((0,1.3,1.12),(0,1.9,1.10),z),30,t,.008)
    return u
# ================================================================ PLOT TWIST: Nero at the Olympics
def track():
    daysky((.34,.60,.92));box((0,8,-.05),(60,40,.1),mat('trk',(.72,.52,.30),.95,noise=6),None,bev=0);m=MRB();[box((-9+6*i,6.2+.1*j,.2+.34*j),(5.9,.9,.36),m,None,bev=.03) for i in range(4) for j in range(3)];r=random.Random(4);P=[(pawn(r.choice('swbsyr'),(-5+.42*i,6.2+.45*(i%3),.42+.34*(i%3)),1.5),r.random()*6) for i in range(25)];light((-4,-4,6),(0,1,1),800,.9,(1,.90,.74));light((3,-3,3),(0,1,1),260,.9,(.8,.88,1));return P
class Chariot:
    def __init__(s,p=None,k=1.):
        s.r=emp((0,0,0),p);s.r.scale=(k,)*3;g=mat('chg',(.80,.50,.10),.35,.6);r=mat('chr',(.52,.03,.05),.5);box((0,0,.42),(.80,.78,.07),OAK(),s.r,bev=.02);[box((-.06,d*.40,.72),(.72,.05,.56),r,s.r,bev=.03) for d in(-1,1)];box((-.42,0,.78),(.06,.82,.70),r,s.r,bev=.03);tor((-.42,0,1.14),.02,.02,g,s.r);cap((-.42,-.42,1.13),(-.42,.42,1.13),.04,g,s.r);cap((-.4,0,.42),(-1.5,0,.62),.04,OAK(),s.r);s.w=[]
        for d in(-1,1): q=emp((.05,d*.52,.36),s.r);tor((0,0,0),.34,.05,g,q,(pi/2,0,0));[cap((-.32*cos(a),0,-.32*sin(a)),(.32*cos(a),0,.32*sin(a)),.025,g,q) for a in(0,pi/3,2*pi/3)];s.w.append(q)
def h_race():
    P=track();R=emp((0,0,0));Ct=Chariot(R,.86);Ct.r.location=(.55,1.0,0);HS=[horse(R,.60) for _ in range(3)];[setattr(h[0],'location',(-.98-.05*i,.72+.42*i,0)) for i,h in enumerate(HS)];n=emperor((.55,.98,.42),-.25,'grin',.74);n.root.parent=R;DU=smoke(12,(.74,.60,.42),.5);L=[box((0,0,-9),(1.4,.01,.02),WHT(),None,bev=0) for _ in range(8)];sg=[box((0,0,-9),(.10,.10,1.1),MRB(),None,bev=.02) for _ in range(3)];H=hud(('PLOT TWIST!',.33,RDK(),.10,1.02),('ROME CHEATED?!',.235,INK(),1.08,2.50),('EMPEROR NERO',.29,INK(),2.56,3.68),('AT THE OLYMPICS!',.245,RDK(),3.74,99),y=.92)
    def u(p,t):
        R.location=(.10*sin(t*2)+mix(1.6,.12,ease(t/.7)),0,.03*abs(sin(t*13)))
        for i,(h,Lg) in enumerate(HS): h.location.z=.06*abs(sin(t*12+i));[setattr(q,'rotation_euler',(0,.75*sin(t*24+i*1.3+(j in(0,3))*pi),0)) for j,q in enumerate(Lg)]
        [setattr(q,'rotation_euler',(0,-t*15,0)) for q in Ct.w]
        for j,(o,f) in enumerate(P): o.location.z=.42+.34*(j%3)+.06*abs(sin(t*9+f))
        for i,o in enumerate(sg): o.location=(-6+((i*4.5+t*7)%13.5),4.2,.55)
        for i,o in enumerate(L): o.location=(-5+((i*1.7+t*13)%11),.1+.5*(i%4),.3+.35*(i%5))
        for i,x in enumerate(DU): f=(t*2+i/12)%1;x.location=(1.0+1.6*f,.9+.35*sin(i*2),.10+.4*f);x.scale=(.06+.20*f,)*3
        n.pose(la=(1.35,-.15),ra=(2.5,.25+.2*sin(t*14)),le=.5,re=.3,brow=-.2,look=(-.3,0)) if t>1. else n.pose(la=(1.35,-.15),ra=(1.35,-.15),le=.5,re=.5,brow=-.4,look=(-.7,0));n.idle(1.);n.mouth('grin' if sin(t*9)>-.3 else 'open');titles(H,t);z=sm(2.45,2.8,t);camh(mix(mix((-1.0,-2.3,1.0),(.22,-3.3,1.5),ease(t/.8)),(.35,-1.55,1.75),z),mix((mix(-.1,.22,ease(t/.8)),1.,1.12),(.55,1.,1.62),z),30,t,.012)
    return u
def h_fall():
    P=track();R=emp((0,0,0));Ct=Chariot(R,.86);Ct.r.location=(.55,1.5,0);HS=[horse(R,.60) for _ in range(3)];[setattr(h[0],'location',(-.98-.05*i,1.22+.42*i,0)) for i,h in enumerate(HS)];n=emperor((.35,.80,.5),0,'open',.90);DU=smoke(16,(.74,.60,.42),.55);ST=[star((0,0,-9),.07,Y_(2.),None) for _ in range(5)];fn=emp((-1.55,3.6,0));[cap((x,0,0),(x,0,2.1),.05,MRB(),fn) for x in(-.7,.7)];bn=box((0,0,2.0),(1.5,.05,.36),mat('fns',(.03,.16,.55),.6),fn,bev=.02);text('FINISH',(0,-.04,1.91),.24,WHT(),fn,ext=.004);H=hud(('HE FELL OFF!!',.31,RDK(),.08,.78),('NEVER FINISHED',.265,INK(),.84,99),y=.92)
    def u(p,t):
        R.location.x=-4.2*t*t-.6*t
        for i,(h,Lg) in enumerate(HS): [setattr(q,'rotation_euler',(0,.75*sin(t*24+i*1.3+(j in(0,3))*pi),0)) for j,q in enumerate(Lg)]
        for j,(o,f) in enumerate(P): o.location.z=.42+.34*(j%3)+.05*abs(sin(t*7+f))
        k=min(1,t/.42);n.root.location=(mix(.5,.10,k),.80,.55+1.2*k-1.75*k*k);n.root.rotation_euler=(-1.35*ease((t-.15)/.3)+1.15*ease((t-.75)/.25),.0,2*pi*ease(t/.42)*0+.3*sin(t*2)*(t>1));n.pose(la=(2.6,.5),ra=(2.6,.5),le=.3,re=.3,brow=.98,look=(.8*sin(t*9),.3)) if t<.8 else n.pose(la=(.9,.35),ra=(.9,.35),le=.4,re=.4,brow=.8,look=(.9*sin(t*9),.5),head=(0,0,.25*sin(t*6)));n.idle(.5);n.mouth('open' if t<.8 else 'sad')
        for i,x in enumerate(DU): f=(t-.40-.01*i)/.9;x.location=(.10+1.1*f*cos(i*.8),.8+.5*f*sin(i*.8),.10+.45*f) if 0<f<1 else (0,0,-9);x.scale=(.05+.13*max(0,f),)*3
        for i,o in enumerate(ST): a=t*5+i*2*pi/5;o.location=(n.root.location.x+.42*cos(a),.75+.30*sin(a),1.72) if t>.95 else (0,0,-9)
        titles(H,t);camh(mix((.5,-2.0,1.1),(0,-2.6,1.45),ease(t/.8)),(0,1.0,mix(1.1,1.22,ease(t/.8))),29,t,.010+.08*math.exp(-abs(t-.45)*8))
    return u
def h_won():
    P=track();pd=[box((x,1.3,h/2),(.86,.8,h),MRB(),None,bev=.03) for x,h in((0,.62),(-.90,.40),(.90,.28))];text('1',(0,.88,.18),.36,INK(),None,ext=.005);text('2',(-.90,.88,.08),.28,INK(),None,ext=.005);n=emperor((0,1.25,.62),0,'grin',.92);g=gre((-.98,1.25,.40),.3,'flat',.72);r_=rom((.98,1.25,.28),-.3,'flat',.72);sg=shades(n.head,True);CF=Conf(50,6,.8);H=hud(('HE STILL WON?!',.28,RDK(),.10,1.66),('MAIN CHARACTER!!',.24,INK(),1.72,99),y=.94)
    def u(p,t):
        o=t>1.7
        for j,(q,f) in enumerate(P): q.location.z=.42+.34*(j%3)+.05*abs(sin(t*5+f))
        yes(n) if not o else cross_(n);n.idle(1.);n.mouth('grin' if sin(t*9)>-.4 else 'open');n.root.location.z=.62+.12*abs(sin(t*9))*(not o);sg.scale=(1 if t>.45 else .001,)*3
        for c,d in((g,1),(r_,-1)): c.pose(la=(1.4,.85),ra=(1.4,.85),le=.4,re=.4,brow=.7,lid=.2,look=(.9*d,.3)) if t<1.7 else c.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.6,lid=.35,look=(.9*d*(sin(t*3)>0),0));c.idle(1.);c.mouth('open' if t<1.7 else 'flat')
        CF(t,.10);titles(H,t);z=sm(1.65,2.0,t);camh(mix(mix((-.7,-1.7,1.0),(0,-2.9,1.6),ease(t/.9)),(0,-1.35,1.95),z),mix((0,1.2,1.42),(0,1.2,1.92),z),29,t,.009)
    return u
# ================================================================ PARTNERS
def i_call():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,3,2),(9,.1,6),mat('wl8',(.07,.08,.28),.85),None,bev=0);f=fra((0,1.35,0),0,'grin',.96);g=gre((-.86,.75,0),.35,'grin',.80);a=ita((.86,.75,0),-.35,'grin',.80);hg=handset(g,-1,False);ha=handset(a,1,False);S2=sweat(f);pp=[]
    for d in(-1,1):
        e=emp((d*.36,.78,1.02));box((0,0,0),(.42,.02,.54),mat('ppr',(.95,.93,.86),.9),e,bev=.01);text('DEAL',(0,-.014,.13),.13,INK(),e,ext=.002);[box((0,-.012,.05-.07*i),(.28,.004,.014),DST(),e,bev=0) for i in range(3)];sph((.10,-.014,-.19),(.05,.01,.05),RED(),e,seg=14);pp.append((e,1.35 if d<0 else 3.9))
    R=[(tor((0,0,0),.10,.014,Y_(2.),None,(pi/2,0,0)),d,i) for d in(-1,1) for i in range(3)];BL=emp((0,.15,1.38));tor((0,0,0),.50,.075,RED(),BL,(pi/2,0,0));cap((-.34,0,.34),(.34,0,-.34),.075,RED(),BL);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.90),('GREECE + FRANCE',.235,GRT(),.96,2.80),('ITALY + FRANCE?!',.235,ITT(),2.88,5.12),('BLOCK BOTH!!',.33,RG(),5.18,99),y=.92)
    def u(p,t):
        x=.9<t<2.85;y=2.85<=t<5.15;o=t>=5.15
        for c,on,h,s_ in((g,x,hg,-1),(a,y,ha,1)):
            hid(h,not(on or (o) or (s_<0 and y)))
            if on or (s_<0 and y): c.pose(**{('ra' if s_>0 else 'la'):(2.05,-.30),('la' if s_>0 else 'ra'):(.9+.3*sin(t*12),.2),('re' if s_>0 else 'le'):1.95,('le' if s_>0 else 're'):.6},brow=.3,look=(-.6*s_,.2))
            elif o: c.pose(la=(1.4,.85),ra=(1.4,.85),le=.4,re=.4,brow=.95,look=(-.8*s_,0))
            else: fists(c,t,0,s_)
            c.idle(1.);c.mouth('open' if o or (on and sin(t*14)>0) else 'grin')
        if x: f.pose(la=(1.4,.75),ra=(.5,.1),le=.2,re=.4,brow=.1,look=(-.8,0))
        elif y: f.pose(la=(2.4,-.1),ra=(1.4,.75),le=1.5,re=.2,brow=.95,look=(.8*(1 if int(t*3)%2 else -1),0))
        elif o: f.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.4,lid=.25,look=(0,0))
        else: fists(f,t)
        f.idle(1.);f.mouth('grin' if not y else 'open');[setattr(e,'scale',(pops(t,d)*(t<5.15)+.001,)*3) for e,d in pp];BL.scale=(pops(t,5.55,9)+.001,)*3
        for q,d,i in R: w=(t*1.6+i/3)%1;on=(x and d<0) or (y and d>0);q.location=(d*(.62-.35*w),.72,1.78+.10*w) if on else (0,0,-9);q.scale=(.5+1.3*w,)*3
        drip(S2,t if y else -9);titles(H,t);camh(mix((-.9,-2.1,1.1),(0,-3.0,1.62),ease(t/.9)),(0,1.,1.38),28,t,.007+.04*math.exp(-abs(t-2.95)*8)+.05*math.exp(-abs(t-5.25)*8))
    return u
# ================================================================ FINAL ROUND
def k_jet(): return D.count(('LAST ROUND!',.37,Y_(2.4),.08,.78),[dict(i=1,t=0,tt=[('STEALTH JETS!',.32,Y_(2.4),.84,1.56),('ITALY',.56,ITT(),1.62,2.04),('30+!!',.60,WE(2.),2.10,99)],kind='jet',n=10,ts=1.2,dt=.08,k=.85,org=(7.2,45.6,4,3.2,2.6),z=.9)])
def k_pack():
    W_((.07,.04,.13),.8,(.34,.24,.48));floor((.16,.11,.24),.4);box((0,3.2,2),(9,.1,6),mat('wl5',(.20,.14,.38),.85),None,bev=0);f=bigphone(1.25,1.95,(.05,.07,.12));f.location=(.28,1.25,1.34);hd=mat('chd',(.04,.20,.62),.5,emit=.3);box((0,-.07,.76),(1.12,.02,.30),hd,f,bev=.02);text('MY ORDER',(0,-.09,.71),.145,WHT(),f,ext=.003);j=jet(None,.30);j.parent=f;j.location=(0,-.22,.26);j.rotation_euler=(.9,0,.5);text('20 STEALTH JETS',(0,-.08,-.16),.105,WHT(),f,ext=.003);box((0,-.07,-.36),(.96,.02,.07),DST(),f,bev=.03);br=box((-.40,-.085,-.36),(.14,.02,.07),mat('brg',(.1,.9,.25),.4,emit=1.5),f,bev=.03);dl=emp((0,-.08,-.64),f);text('ARRIVES: 2028',(0,0,-.04),.125,Y_(1.8),dl,ext=.003)
    c=gre((-.72,.55,0),.35,'open',.80);S2=sweat(c);light((-2.2,-2.6,3.4),(0,.9,1.2),420,.5,(1,.86,.72));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(.8,.7,1));H=hud(('GREECE: 20 ORDERED',.215,GRT(),.05,1.16),('DELIVERY: 2028?!',.245,RG(),1.22,2.42),('TRACK MY PACKAGE!',.225,Y_(2.4),2.48,99),y=.96)
    def u(p,t):
        o=t>1.95;dl.scale=(pops(t,1.65,9)+.001,)*3;j.rotation_euler=(.9,0,.5+t);br.scale=(1+.15*sin(t*8),1,1);f.rotation_euler=(0,.02*sin(t*5),-.08);c.pose(la=(.4,.1),ra=(1.5,.85),le=.3,re=.2,brow=.2,look=(.8,.3)) if not o else c.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.98,look=(.7*sin(t*5),.1));c.root.location.z=.05*abs(sin(t*11))*(t>2.4);c.idle(1.);c.mouth('open' if sin(t*15)>0 or 1.9<t<2.4 else 'grin');drip(S2,t if o else -9);titles(H,t);camh(mix((-.9,-1.6,1.5),(0,-2.8,1.50),ease(t/.8)),(mix(-.4,.02,ease(t/.8)),1.,1.42),28,t,.008+.05*math.exp(-abs(t-1.7)*8))
    return u
def k_win(): return D.faceoff((('2 : 1 ITALY',.36,Y_(2.4),.05,99),),(9,9),(.05,9))
# ================================================================ WINTER 1940 (quiet)
def w_sold(n,loc,k=.9):
    """soldier of 1940 in a winter coat: round helmet, scarf"""
    c=nat(n,loc,0,'flat',k);h=mat('hm'+n,((.13,.15,.10) if n=='s40' else (.15,.16,.17)),.6);hair0(c.head,mat('soh0',(.05,.03,.015),.6));sph((0,.02,.53),(.42,.44,.28),h,c.head,seg=28);cyl((0,.02,.50),.47,.03,h,c.head,bev=.01);tor((0,0,1.14),.19,.07,mat('scf'+n,((.24,.22,.16) if n=='s40' else (.22,.25,.28)),.95,noise=12),c.body);return c
def night():
    W_((.10,.13,.20),.9,(.36,.40,.50));sn=mat('snn',(.52,.58,.70),.95,noise=5);box((0,15,-.05),(60,60,.1),sn,None,bev=0);m=mat('mtd',(.20,.23,.30),.95,noise=3);[(cyl((x,y,h/2-.2),h*.95,h,m,None,v=7,r2=.02),cyl((x,y,h*.84-.2),h*.34,h*.36,sn,None,v=7,r2=.01)) for x,y,h in((-5.2,11,4.6),(-.4,14,6.4),(5.0,11.5,5.0))];[pine(x,y,k) for x,y,k in((-2.0,4.4,.9),(2.2,4.9,1.),(-3.4,6.5,1.1),(3.6,7.,1.1))];light((-3,-4,5),(0,1,1),300,1.1,(.70,.80,1));light((3,-2,2.5),(0,1,1),90,.9,(1,.80,.60))
def l_march():
    night();S_=snow(130,4);A=[(w_sold('s40',(0,0,0),.84),-.62,1.0),(w_sold('s40',(0,0,0),.80),.05,2.0),(w_sold('s41',(0,0,0),.84),.66,1.1),(w_sold('s41',(0,0,0),.78),1.15,2.6),(w_sold('s40',(0,0,0),.76),-1.25,2.7)];H=hud(('WINTER, 1940',.29,WE(1.6),.10,1.9),('FROZEN MOUNTAINS',.225,WE(1.6),2.3,99),y=.92)
    def u(p,t):
        S_(t,1.4)
        for i,(c,x,y) in enumerate(A): w=t*4.2+i*1.1;c.root.location=(x,y+.55-.20*t,.025*abs(sin(w))-.06);c.root.rotation_euler=(.06,.03*sin(w),0);c.pose(la=(1.1,-.55),ra=(1.1,-.55),le=1.7,re=1.7,brow=.7,lid=.35,look=(0,-.3),lean=.12,head=(.14,0,.03*sin(w)));c.idle(.3);c.mouth('flat')
        titles(H,t);camh(mix((.3,-2.3,1.5),(0,-2.8,1.65),ease(p)),(0,1.3,1.42),28,t,.003)
    return u
def l_helm():
    night();S_=snow(90,7);sn=mat('snn',(.52,.58,.70),.95,noise=5)
    for x,n,c_ in((-.44,'a',(.13,.15,.10)),(.44,'b',(.15,.16,.17))):
        e=emp((x,.80,.10));h=mat('hl'+n,c_,.6);sph((0,0,.0),(.28,.30,.24),h,e,seg=28);cyl((0,0,-.01),.32,.03,h,e,bev=.01);sph((0,.02,.15),(.20,.21,.10),sn,e,seg=20);e.rotation_euler=(.12,.10 if x<0 else -.08,0)
    fl=mat('wfl',(.90,.90,.94),.7,emit=.1);r=random.Random(3)
    for i in range(14): x,y=r.uniform(-1.4,1.4),r.uniform(.1,1.4);z=r.uniform(.14,.26);cap((x,y,0),(x+.01,y,z),.008,mat('stmg',(.06,.22,.05),.9),None);[sph((x+.035*cos(q),y+.035*sin(q),z),(.04,.04,.018),fl,None,seg=10) for q in(0,2.1,4.2)];sph((x,y-.01,z+.012),(.016,)*3,mat('wfy',(.85,.6,.1),.7),None,seg=8)
    H=hud(('THOUSANDS NEVER CAME HOME',.150,WE(1.7),.12,2.62),('NOBODY NEEDS THIS WAR',.180,WE(1.7),2.70,99),y=.90)
    def u(p,t): S_(t,.6);titles(H,t);camh(mix((.1,-1.7,.95),(0,-2.1,1.15),ease(p)),(0,1.3,.68),28,t,.003)
    return u
def m_end(): return D.end(.38,1.42,2.00,2.78)
CUTS=[(0,a_nerd,'cut'),(3.45,a_claw,'whip'),(8.98,b_vs,'whip'),(10.14,b_who,'cut'),(10.88,c_sold,'whip'),(17.0,d_tank,'whip'),(21.85,d_park,'cut'),(23.30,g_isl,'whip'),(28.06,g_miss,'cut'),(30.18,h_race,'whip'),(34.92,h_fall,'cut'),(36.50,h_won,'cut'),(39.50,i_call,'whip'),(46.20,k_jet,'whip'),(49.05,k_pack,'cut'),(52.80,k_win,'whip'),(53.90,l_march,'black'),(58.02,l_helm,'cut'),(61.95,m_end,'whip')]
END=65.8
