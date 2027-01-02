"""Hungary vs. Romania, a friendly debate on the 3D flag map: the 400 football fans who flew to Budapest instead of Bucharest (2012), soldiers, jets, the cube, Dracula and his years in Hungarian custody, the medals of Paris, Moldova and Poland on the phone, goulash or sarmale as the open last round. Generic figures, no logos, no real faces, no disputed borders. The quiet part: the neighbours who held hands around a house in 1989."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;k_fl=_sk.k_fl;_rc=_load('rou_can','rou_can/scenes.py');rou=_rc.rou;vamp=_rc.vamp;bats=_rc.bats;MOON=_rc.MOON;pol=_load('pol_ger','pol_ger/scenes.py').pol;plane_=_load('aus_idn','aus_idn/scenes.py').plane_;wall2=_load('fra_usa','fra_usa/scenes.py').wall2;import people
INK=lambda:mat('ink_',(.010,.010,.013),.95);HUT=lambda:mat('hut',(.30,1,.42),.4,emit=2.1);ROT=lambda:mat('rot_',(1,.80,.12),.4,emit=2.1);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
NAT.update(hun=('rwg',0),mda=('byr',0),fan=('rwr',0),hk=('rrr',0))
def hun(loc,rz=0,mood='smirk',k=1.):
    """Hungary: red, white and green, black herdsman's hat with a feather, moustache"""
    c=nat('hun',loc,rz,mood,k);nohair(c);H=c.head;b=mat('hhb',(.016,.014,.016),.8,noise=14);h=mat('hhr',(.07,.035,.015),.6);cyl((0,.02,.585),.55,.045,b,H,bev=.02);cyl((0,.03,.70),.32,.24,b,H,r2=.27,bev=.05);tor((0,.03,.61),.325,.028,RED(),H);q=emp((.33,.02,.72),H,(0,.35,-.1));sph((0,0,.10),(.03,.05,.20),mat('fth',(.90,.88,.82),.7),q,seg=14);people.moustache(H,h,1.15)
    for d in(-1,1): sph((d*.33,.05,.38),(.06,.14,.15),h,H,seg=14)
    return c
def king(loc,rz=0,mood='flat',k=1.):
    c=nat('hk',loc,rz,mood,k);H=c.head;g=mat('crg',(1,.62,.10),.25,.8);cyl((0,.02,.64),.34,.16,g,H,bev=.01);[cyl((.31*cos(a),.02+.31*sin(a),.78),.07,.18,g,H,r2=.008,v=10) for a in[i*pi/4 for i in range(8)]];[sph((.34*cos(a),.02+.34*sin(a),.64),(.035,.035,.045),RED(),H,seg=10) for a in(-2.2,-1.57,-.94)];people.moustache(H,mat('kgm',(.10,.05,.02),.6),1.2);w=mat('erm',(.93,.92,.88),.95,noise=20);tor((0,0,1.16),.20,.085,w,c.body);return c
def mda(loc,rz=0,mood='grin',k=1.):
    """Moldova: the same three colours, white lambskin hat"""
    c=nat('mda',loc,rz,mood,k);m=mat('lmw',(.80,.76,.68),1.,noise=30);cyl((0,.03,.69),.33,.28,m,c.head,r2=.27,bev=.08);return c
def fan(loc,rz=0,mood='open',k=1.):
    c=nat('fan',loc,rz,mood,k);r,w=RED(),WHT();tor((0,0,1.17),.20,.07,r,c.body);e=emp((.13,-.27,.94),c.body);[box((0,-.02,.10-.11*i),(.14,.05,.11),(w,r)[i%2],e,bev=.01) for i in range(4)];return c
def conf(n=50,s=5):
    r=random.Random(s);J=[(sph((0,0,-9),(.05,.012,.05),mat('cf%d'%(i%4),((1,.75,.05),(.9,.1,.15),(.95,.95,.95),(.1,.3,.9))[i%4],.5),None,seg=6),r.uniform(-1.6,1.6),r.random(),r.random()) for i in range(n)]
    def u(t,on=True):
        for c,x,y,z in J: v=(t*.55+y)%1;c.location=(x,.6+z,3.3-3.3*v) if on else (0,0,-9);c.rotation_euler=(t*6+y*6,t*4,z*6)
    return u
class Cube:
    """a generic 3x3x3 twisting puzzle; .turn(x) twists the layers one after the other"""
    def __init__(s,p=None,k=1.,seed=1,solved=False):
        s.e=e=emp((0,0,0),p);e.scale=(k,)*3;C=[mat('cu%d'%i,c,.35,emit=.12) for i,c in enumerate(((.92,.92,.90),(1,.72,.03),(.80,.03,.05),(1,.28,.02),(.02,.16,.75),(.02,.45,.12)))];bk=mat('cub',(.012,.012,.015),.35);r=random.Random(seed);s.L=[]
        for z in(-1,0,1):
            l=emp((0,0,0),e);s.L.append(l)
            for x in(-1,0,1):
                for y in(-1,0,1):
                    box((x*.335,y*.335,z*.335),(.325,.325,.325),bk,l,bev=.03)
                    for ax,v in((0,x),(1,y),(2,z)):
                        if v: q=[x*.335,y*.335,z*.335];q[ax]+=v*.165;sz=[.27]*3;sz[ax]=.012;box(tuple(q),tuple(sz),C[(ax*2+(v>0)) if solved else r.randrange(6)],l,bev=.004)
    def turn(s,x):
        for i,l in enumerate(s.L): n=(x+i)/3;l.rotation_euler=(0,0,(pi/2)*(math.floor(n)+ease(min(1,(n%1)*3)))*(1 if i%2 else -1))
def board(w=3.0,a='WELCOME TO',b='BUCHAREST',c=None,s=.40,s2=None):
    """welcome board with two sides"""
    e=emp((0,0,0));box((0,0,0),(w,.09,1.16),mat('sgb_',(.015,.05,.16),.5),e,bev=.03);box((0,0,0),(w+.1,.07,1.26),mat('sgw_',(.90,.88,.82),.5),e,bev=.03)
    for d,t_,z in((-1,b,s),(1,c,s2 or s)):
        if t_:
            for q,y,k,m in((a,.27,.21,WE(1.1)),(t_,-.22,z,(Y_(1.3) if d<0 else mat('rdl',(1,.16,.10),.4,emit=1.3)))): o=text(q,(0,d*.055,y),k,m,e,ext=.01);o.rotation_euler=(pi/2,0,0 if d<0 else pi)
    return e
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,*((.30,.07) if n=='Hungary' else (ra,m)));return M
    def panels(s):
        A=super().panels()
        for e,k in zip(A,(.92,1.04)): w=emp(tuple(e.location));w.scale=(k,)*3;e.parent=w;e.location=(0,0,0)
        return A
A_=dict(n='Hungary',t='HUNGARY',h=.40,flag=('hu',{}),f=hun,at=(19.3,47.35),view=(19.4,46.75,4.3,.74,.05),num=(18.5,44.3),col=HUT,pc='g',tk=(.20,.22,.17),k=.58,win=2.9)
B_=dict(n='Romania',t='ROMANIA',h=.40,flag=('ro',{}),f=rou,at=(25.0,46.3),view=(24.9,45.6,5.0,.74,-.05),num=(25.0,42.5),col=ROT,pc='y',tk=(.16,.20,.08),k=.66,win=3.1)
PK=((23.6,45.5,.24),(24.8,45.5,.26),(25.9,45.9,.22),(25.3,47.3,.22),(20.0,49.2,.28),(14.0,47.2,.30),(12.2,47.0,.30))
D=Duel_(A_,B_,(9,32.4,40.5,54.5),.55,47.5,PK);BUD=(19.05,47.5);BUC=(26.1,44.43)
# ================================================================ HOOK: the wrong city
def a_fans():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));box((0,8,-.05),(40,40,.1),mat('tmc',(.14,.15,.17),.85,noise=10),None,bev=0);[box((-4.2+1.4*i,3.4,.004),(.8,.10,.01),mat('tml',(.85,.83,.76),.8),None,bev=0) for i in range(7)];sun_l();P=plane_(None,1.);F=[fan((x,y,0),0,'open',k) for x,y,k in((0,1.15,.92),(-.80,1.65,.88),(.80,1.65,.88),(-1.5,2.5,.88),(1.5,2.5,.88),(-.02,2.35,.86))];B=board(3.0,'WELCOME TO','BUCHAREST?','BUDAPEST',.38,.44);PO=[cyl((d*1.15,3.3,1.3),.05,2.6,mat('pst',(.35,.36,.38),.5,.4),None) for d in(-1,1)];h=hun((1.05,1.0,0),-.35,'grin',.90);b=_load('arg_eng','arg_eng/scenes.py').ball_(.15);S1=sweat(F[0]);J=conf(44)
    H=hud(('400 FANS',.46,INK(),.30,1.18),('FLEW TO THE...',.29,INK(),1.24,2.14),('WRONG COUNTRY!!',.27,RDK(),2.20,3.20),('THE FINAL:',.34,INK(),3.28,3.90),('BUCHAREST',.35,INK(),3.95,4.60),('THEY FLEW TO...',.265,INK(),4.64,5.06),('BUDAPEST!!',.35,RDK(),5.12,6.0),('NOT JOKING',.33,INK(),6.08,99),y=.91)
    def u(p,t):
        q=t-5.10;o=q>0;v=max(0,t);a=ease(t/.95);P.location=mix((.5,-1.2,2.3),(-.3,7.2,1.15),a);P.scale=(mix(.75,1.15,a),)*3;P.rotation_euler=(.12*(1-a),.20*(1-a)*sin(t*6),pi);J(t,.35<t<3.2)
        [hid(o_,t<3.1) for o_ in PO];B.location=(0,3.22,mix(7.5,2.62,ease((t-3.1)/.35))+.05*math.exp(-max(0,t-3.45)*5)*sin(max(0,t-3.45)*22));B.rotation_euler=(0,0,3*pi*ease((t-4.72)/.48))
        for i,f in enumerate(F):
            x,y,_=f.loc;k=ease((t-.10-.05*i)/.35);z=t>2.2;f.root.location=(x*(1+.10*(t>3)),y+(1-k)*3.,1.2*(1-k)+.26*abs(sin(t*9+i*1.3))*(not o)*(t>.4))
            if not o: yes(f) if (int(t*3)+i)%3 else f.pose(la=(2.5,.45+.25*sin(t*14+i)),ra=(2.5,.45-.25*sin(t*14+i)),le=.3,re=.3,brow=.3);f.mouth('open')
            else: f.pose(la=(2.5,.35),ra=(2.5,.35),le=.2,re=1.9 if i==0 else .2,brow=.98,lid=0,look=((.5,.1) if i!=0 or t>6.2 else (0,.9)));f.mouth('open' if q<1.3 or i%2 else 'flat')
            f.root.rotation_euler=(0,0,(.5*sin(t*6+i) if not o else .9*ease(q/.2)*(1 if x<.3 else -1)*(t<6.2)*(i!=0)));f.idle(1.)
        drip(S1,t if o else -9);b.location=(.42,.75,.17+1.5*abs(sin(t*3.2))) if t<4.6 else (.55,.55,.15);b.rotation_euler=(t*6*(t<4.6),0,0);n=ease((t-5.72)/.25);h.root.location=(mix(3.2,1.02,n),.85,.05*abs(sin(t*10)));h.pose(la=(.5,.3),ra=(2.5,-.30+.25*sin(t*15)),le=.3,re=.4,brow=.3,look=(-.6,0));h.idle(1.);h.mouth('grin')
        titles(H,t);z=sm(3.05,3.4,t);w=sm(5.6,5.9,t);e=t-.55;camh(mix(mix(mix((.9,-1.9,.55),(0,-2.7,1.35),ease(t/1.3)),(0,-3.1,1.5),z),(.25,-2.35,1.55),w),mix(mix(mix((.2,2.,1.8),(0,1.5,1.45),ease(t/1.3)),(0,2.,1.72),z),(.30,1.4,1.66),w),30,t,.010+.05*math.exp(-abs(e)*5)+.09*math.exp(-abs(q)*7))
    return u
def b_vs(): return D.vs(.09,.62,.42)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.20),[dict(i=0,t=0,tt=[('HUNGARY',.39,HUT(),1.26,1.92),('40,000',.48,WE(2.),1.98,2.74)],kind='pawn',n=16,d=.20,ps=.44,ts=1.6,dt=.05),dict(i=1,t=2.88,tt=[('ROMANIA',.39,ROT(),2.84,3.60),('70,000!!',.43,WE(2.2),3.66,4.80)],kind='pawn',n=28,d=.27,ps=.50,ts=3.2,dt=.035)],(4.87,'1 : 0 ROMANIA',.255,1))
def d_jet(): return D.count(('ROUND 2: JETS',.29,Y_(2.3),.05,1.28),[dict(i=0,t=0,tt=[('HUNGARY',.39,HUT(),1.33,1.76),('18',.78,WE(2.),1.82,2.34)],kind='jet',n=18,k=.60,ts=1.45,dt=.03,org=(16.6,48.5,6,.95,.85),z=.85),dict(i=1,t=2.46,tt=[('ROMANIA',.39,ROT(),2.43,3.02),('60+ !!',.60,WE(2.2),3.32,4.18)],kind='jet',n=62,k=.52,ts=2.6,dt=.014,org=(20.6,48.0,11,.90,.80),z=.85)],(4.24,'2 : 0',.60,1))
def e_cook():
    """a thermal bath that gets too hot"""
    W_((.30,.42,.55),.9,(.70,.62,.52));wl=mat('bth',(.62,.50,.24),.7);box((0,4.2,2),(12,.2,8),wl,None,bev=0);[(box((-2.6+1.3*i,4.06,1.3),(.72,.06,1.7),mat('btd',(.30,.22,.10),.8),None,bev=.02),sph((-2.6+1.3*i,4.06,2.15),(.36,.03,.36),mat('btd',(.30,.22,.10),.8),None)) for i in range(5)];st=mat('bts',(.74,.68,.56),.6,noise=10);tor((0,1.3,.36),1.55,.20,st,None);cyl((0,1.3,.15),1.55,.36,st,None,v=60);wt=mat('btw',(.05,.38,.48),.08);w=cyl((0,1.3,.40),1.42,.05,wt,None,v=60);light((-2.6,-2.8,3.8),(0,1.2,1),480,.6,(1,.90,.76));light((2.6,-2.4,3),(0,1.2,1),280,.6,(.85,.9,1))
    h=hun((0,1.35,-.34),0,'grin',.98);S1=sweat(h);FM=smoke(26,(.96,.96,.97),.5);r=random.Random(4);BB=[(sph((0,0,-9),(.05,.05,.05),mat('bub',(.80,.94,1),.05),None,seg=10),r.uniform(0,6.28),r.uniform(.45,1.3),r.random()) for _ in range(40)];JT=[_load('us_world','us_world/scenes.py').jet(None,.34) for _ in range(5)];H=hud(('HUNGARY IS...',.29,INK(),.05,1.55),('SO COOKED!!',.33,RDK(),1.62,99),y=.91)
    def u(p,t):
        o=t>1.05;q=t-1.05;[(setattr(j,'location',(-5+7.5*(t-.25-.10*i)+(0 if i else .2),3.2+.2*i,2.55+.20*(i%3))),setattr(j,'rotation_euler',(0,.2,pi/2))) for i,j in enumerate(JT)]
        h.root.location=(0,1.35,-.34+.05*sin(t*4)+.10*abs(sin(t*22))*o)
        if not o: h.pose(la=(1.5,1.1),ra=(1.5,1.1),le=.3,re=.3,brow=.1,lid=.55,look=(0,.3),head=(-.10,0,0))
        else: h.pose(la=(2.5,-.25+.2*sin(t*20)),ra=(2.5,-.25-.2*sin(t*20)),le=.3,re=.3,brow=.98,look=(.3*sin(t*12),.3))
        h.idle(1.);h.mouth('grin' if not o else 'open');drip(S1,t if o else -9)
        for i,f in enumerate(FM): v=(t*(.5+.5*o)+i*.137)%1;a=i*2.4;f.location=(1.25*cos(a),1.3+1.1*sin(a),.45+1.4*v);f.scale=((.03+.07*v)*(1 if o else .6),)*3
        for b,a,d,y in BB: v=(t*2.6+y)%1;b.location=(d*cos(a),1.3+d*sin(a),.42+.10*sin(pi*v)) if o else (0,0,-9);b.scale=(.030+.035*v,)*3
        titles(H,t);camh(mix((.9,-1.5,1.9),(0,-2.9,1.55),ease(t/1.5)),mix((0,1.3,1.0),(0,1.5,1.42),ease(t/1.5)),29,t,.009+.05*o*math.exp(-max(0,q)*2))
    return u
# ================================================================ STRATEGY: the cube, then Dracula
def f_cube():
    W_((.05,.07,.06),.7,(.14,.20,.18));floor((.09,.11,.10),.35);box((0,4.2,2),(12,.1,8),mat('cwl',(.05,.16,.11),.85),None,bev=0);light((-2.4,-2.8,3.6),(0,1.2,1.2),420,.6,(1,.90,.76));light((2.6,-2.4,2.8),(0,1.2,1.2),260,.6,(.75,.9,1));light((0,3.2,4.2),(0,1.4,1.2),220,.6,(.6,1,.8));h=hun((0,1.1,0),0,'smirk',.96);C=Cube(None,1.35,3);SP=[box((0,3.9,0),(.07,.03,1.5),Y_(1.5),None,bev=0) for _ in range(18)];DS=smoke(16,(.80,.78,.72),.5);H=hud(('PSSST...',.44,WE(2.),.08,.78),('A STRATEGY',.33,HUT(),.84,1.72),('THE CUBE!!',.38,Y_(2.3),1.90,3.12),('INVENTED IN HUNGARY',.205,HUT(),3.20,99),y=.91)
    def u(p,t):
        q=t-2.38;o=q>0;C.e.location=(.66,1.75,mix(5.2,.90,min(1,max(0,(t-2.10)/.28))**2)+.16*abs(sin(max(0,q)*12))*math.exp(-max(0,q)*5));C.e.rotation_euler=(0,0,.55+.5*max(0,q));C.turn(t*3.2);h.root.location=(mix(0,-.56,ease((t-1.95)/.25)),1.1,.05*abs(sin(t*10))*(t>3.2))
        if t<1.85: h.pose(la=(.5,.1),ra=(2.05,-.35),le=.4,re=1.45,brow=-.35,lid=.35,look=(.8*sin(t*5),0),lean=.12)
        elif t<3.15: h.pose(la=(.9,.9),ra=(.8,1.1),le=.2,re=.1,brow=.3,look=(.8,.2))
        else: cross_(h,look=(0,0),head=(0,0,.06*sin(t*10)))
        h.idle(1.);h.mouth('smirk' if t<1.85 else 'open' if t<3.15 else 'grin')
        for i,s in enumerate(SP): an=i*2*pi/18+.5*t;s.location=(.30+1.9*cos(an),3.9,1.25+1.9*sin(an)) if o else (0,0,-9);s.rotation_euler=(0,pi/2-an,0)
        for i,f in enumerate(DS): a=i*2*pi/16;f.location=(.66+(.5+1.6*q)*cos(a),1.7+(.4+1.2*q)*sin(a),.10+.3*q) if 0<q<.6 else (0,0,-9);f.scale=(.03+.10*max(0,q),)*3
        titles(H,t);z=sm(1.85,2.1,t);camh(mix(mix((.35,-.9,1.55),(0,-.75,1.62),ease(t/1.6)),(0,-3.0,1.4),z),mix((0,1.1,1.56),(.06,1.4,1.34),z),30,t,.008+.13*math.exp(-abs(q)*7)*(q>-.05))
    return u
def f_stuck():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass();sun_l();R=[];qm=[]
    for i,(x,y) in enumerate(((0,.95),(-.86,1.55),(.86,1.55),(-1.5,2.6),(1.5,2.6),(-.5,2.8),(.5,2.8),(-2.2,3.8),(-1.1,3.9),(0,3.9),(1.1,3.9),(2.2,3.8))): c=rou((x,y,0),0,'flat',.84);R.append((c,Cube(c.root,.34,i+2),x,y,i))
    for i,(x,y,z) in enumerate(((-.55,1.5,2.05),(.55,1.5,2.05),(0,2.7,2.35),(-1.25,2.5,2.1),(1.25,2.5,2.1))): qm.append((text('?',(x,y,z),.42,RDK(),None),z,i))
    H=hud(('THE WHOLE ARMY',.255,INK(),.10,1.24),('IS STUCK!!',.38,RDK(),1.30,99),y=.91)
    def u(p,t):
        for c,K,x,y,i in R:
            a=t*(7+i%3)+i;o=t>1.3;K.e.location=(0,-.50,.86+.02*sin(a*2));K.e.rotation_euler=(.35,.1*sin(a),.5+.3*sin(a*.7));K.turn(t*5+i);c.pose(la=(1.15+.12*sin(a*1.7),-.22),ra=(1.15-.12*sin(a*1.7),-.22),le=.75,re=.75,brow=(-.7 if i%2 else .9),look=(.3*sin(a),-.9 if not(o and i==0) else .0),head=(.20*(not(o and i==0)),0,.08*sin(a*.5)+(.10*sin(t*26))*(o and i in(1,2))));c.idle(1.);c.mouth('open' if (i%3==0 and o) else 'flat')
        for o_,z,i in qm: k=pops(t,1.3+.07*i,7);o_.scale=(max(.001,k),)*3;o_.location.z=z+.05*sin(t*7+i)
        titles(H,t);camh(mix((-.5,-1.0,1.5),(0,-2.9,2.0),ease(t/1.5)),mix((0,.9,1.05),(0,1.7,1.35),ease(t/1.5)),30,t,.009)
    return u
def f_drac():
    W_((.03,.035,.09),.9,(.10,.08,.20));clouds(14,9,4,(.20,.20,.32));MOON(1.5,5.4,.75);hl=mat('hil',(.03,.07,.035),.95,noise=8);box((0,8,-.06),(40,24,.1),hl,None,bev=0);v=vamp((0,1.,0),0,'grin',.98);U_=bats(12);FG=smoke(16,(.55,.55,.70),.35);light((-2.2,-2.6,3.0),(0,.9,1.2),360,.6,(.75,.8,1));light((2.6,1.6,3.2),(-.1,.9,1.2),300,.6,(1,.55,.30));H=hud(('ROMANIA SENDS...',.25,ROT(),.05,.88),('DRACULA!!',.42,RDG(),.94,99),y=.91)
    def u(p,t):
        o=sm(.80,.98,t);v.pose(la=(mix(1.15,2.2,o),mix(-.75,-.75,o)),ra=(mix(1.15,2.2,o),mix(-.75,-.75,o)),le=mix(1.5,.1,o),re=mix(1.5,.1,o),brow=-.6,lid=.2*(1-o),look=(0,0),head=(mix(.25,-.08,o),0,0));v.root.location.z=mix(-1.2,0,ease(t/.5))+.04*sin(t*3)+.12*o;v.idle(1.);v.mouth('grin' if t<.9 else 'open');U_(t+1);titles(H,t)
        for i,f in enumerate(FG): f.location=(-2+4*((i*.37+t*.10)%1),.5+1.8*((i*.61)%1),.08);f.scale=(.001,)*3
        camh(mix((-.4,-1.1,.9),(0,-2.7,1.2),ease((t-.3)/.7)),mix((0,1,1.5),(0,1,1.60),ease((t-.3)/.7)),28,t,.010+.08*math.exp(-abs(t-.92)*7))
    return u
# ================================================================ PLOT TWIST: locked up by the king
def g_jail():
    W_((.05,.045,.05),.7,(.16,.12,.10));floor((.15,.13,.12),.6);st=mat('jst',(.34,.30,.27),.9,noise=12);box((0,3.0,2),(9,.2,8),st,None,bev=0);r=random.Random(7);ln=mat('jln',(.17,.15,.14),.95)
    for j in range(8): box((0,2.89,.5*j+.25),(8,.02,.03),ln,None,bev=0);[box((-3.6+1.1*i+.55*(j%2),2.89,.5*j+.5),(.03,.02,.5),ln,None,bev=0) for i in range(8)]
    ir=mat('irn',(.07,.07,.08),.4,.7);G_=emp((0,.45,0));[cyl((-1.05+.30*i,0,1.35),.032,2.7,ir,G_,v=12) for i in range(8)];[box((0,0,z),(2.3,.06,.08),ir,G_,bev=.01) for z in(.15,1.05,2.62)];lk=emp((.60,-.08,1.05),G_);box((0,0,0),(.22,.08,.20),G(),lk,bev=.02);tor((0,0,.12),.07,.02,ir,lk,(pi/2,0,0))
    v=vamp((0,1.25,0),0,'grin',.94);kg=king((.86,.0,0),-.45,'flat',.82);bd=emp((0,-.34,.02),v.head);wm=mat('brd_',(.86,.85,.82),.95,noise=20);[sph((x,0,z),(.10,.07,l),wm,bd,seg=12) for x,z,l in((0,-.16,.30),(-.12,-.10,.22),(.12,-.10,.22),(-.22,-.02,.15),(.22,-.02,.15))];TL=[]
    for g in range(4):
        for i in range(3): TL.append(box((-1.35+.14*i+.0*g,2.87,2.25-.33*g),(.035,.02,.24),WE(1.2),None,bev=0))
    light((-2.2,-2.8,3.4),(0,1,1.2),420,.5,(1,.82,.60));light((2.6,-2.4,2.6),(.4,.6,1.2),240,.5,(.65,.75,1));light((0,1.4,4.0),(0,1.3,1),160,.5,(1,.8,.6));rt=mat('rat',(.16,.14,.14),.9);ra_=emp((0,0,-9));sph((0,0,.07),(.13,.08,.08),rt,ra_,seg=14);sph((-.13,0,.08),(.06,.05,.05),rt,ra_,seg=12);tube([(.12,0,.06),(.22,.03,.05),(.32,-.02,.04)],.010,rt,ra_)
    H=hud(('PLOT TWIST!',.34,RDG(),.08,.92),('THE REAL DRACULA?',.235,WE(2.),.98,1.96),('A HUNGARIAN KING...',.215,HUT(),2.02,2.80),('LOCKED HIM UP!!',.27,RDG(),2.86,4.10),('12 YEARS!',.40,Y_(2.3),4.46,5.56),('AWKWARD...',.34,WE(2.),5.64,99),y=.91)
    def u(p,t):
        q=t-2.86;o=q>0;G_.location=(0,.45,mix(3.3,0,min(1,max(0,(t-2.64)/.22))**2));G_.rotation_euler=(.03*math.exp(-max(0,q)*5)*sin(max(0,q)*40)*o,0,0);n=t>4.44;z=t>5.60
        if t<1.9: v.pose(la=(2.1,.95),ra=(2.1,.95),le=.4,re=.4,brow=-.6,look=(.6*sin(t*3),0))
        elif not o: v.pose(la=(.9,.4),ra=(.9,.4),le=.8,re=.8,brow=.6,look=(.9,0))
        elif not n: v.pose(la=(1.55,.02+.05*sin(t*30)),ra=(1.55,.02+.05*sin(t*30)),le=.35,re=.35,brow=.98,look=(.6,0))
        else: v.pose(la=(.35,.1),ra=(1.5,.05) if z else (.35,.1),le=.3,re=.3,brow=.55,lid=.45,look=(0,0) if z else (-.3,-.4),head=(0,0,.08*sin(t*2)))
        v.root.location=(.012*sin(t*40)*(o and not n),mix(1.25,.95,ease(q/.2)),0);v.idle(1.);v.mouth('grin' if t<1.9 else 'flat' if (not o or n) else 'open');hid(bd,not n);bd.scale=(1,1,max(.05,ease((t-4.44)/.9)))
        for i,b in enumerate(TL): hid(b,t<4.44+.07*i)
        k=ease((t-1.95)/.3);kg.root.location=(mix(3.2,.86,k),.0,.04*abs(sin(t*9))*(t<2.3));(kg.pose(la=(.5,.2),ra=(1.5,.35),le=.3,re=.2,brow=-.6,look=(-.8,0)) if t<2.6 else kg.pose(la=(.5,.2),ra=(mix(2.8,.9,ease(q/.15)),.2),le=.3,re=.3,brow=-.7,look=(-.8,0)) if t<3.4 else cross_(kg,look=(-.7,0) if not z else (0,0)));kg.idle(1.);kg.mouth('open' if 2.0<t<3.9 else 'smirk');kg.root.rotation_euler=(0,0,-.45+.45*z)
        ra_.location=(2.2-.9*(t-4.6),.25,0) if t>4.6 else (0,0,-9);titles(H,t);a=sm(1.9,2.2,t);b=sm(4.3,4.6,t);w=sm(5.5,5.7,t);camh(mix(mix(mix((0,-1.5,1.3),(.25,-2.9,1.45),a),(-.1,-2.75,1.55),b),(.10,-2.25,1.55),w),mix(mix(mix((0,1.2,1.62),(.18,.9,1.42),a),(-.05,1.2,1.50),b),(.20,.7,1.54),w),30,t,.008+.12*math.exp(-abs(q)*7)*(q>-.05))
    return u
# ================================================================ ROUND 3: the medals of Paris
def h_oly():
    A=_load('arg_eng','arg_eng/scenes.py');S_=A.stad(False,75,6);C=A.Crowd(S_);gd=mat('gmd',(1,.60,.08),.25,.8,emit=.15);rb=[RED(),WHT()]
    for x,h,n in((-.64,.70,'1'),(.64,.36,'2')): box((x,1.3,h/2),(1.16,1.0,h),mat('pdw',(.88,.88,.86),.5),None,bev=.03);text(n,(x,.79,h/2-.08),.24,INK(),None,ext=.01)
    a=hun((-.64,1.3,.70),.10,'flat',.76);b=rou((.64,1.3,.36),-.10,'grin',.76);S1=sweat(b)
    def med(c,i,n):
        e=emp((0,-.30-.018*i,0),c.body);x=(i-(n-1)/2)*(.15 if n>3 else .17);[cap((x*.35+d*.10,.06,1.10),(x,-.03,.80-.07*(i%2)),.014,rb[i%2],e) for d in(-1,1)];cyl((x,-.04,.73-.07*(i%2)),.085,.03,gd,e,(pi/2,0,0),v=28,bev=.006);return e
    MB=[med(b,i,3) for i in range(3)];MA=[med(a,i,6) for i in range(6)];J=conf(60)
    H=hud(('ROUND 3: OLYMPICS',.225,INK(),.05,1.26),('PARIS 2024',.33,INK(),1.32,2.10),('3 GOLD MEDALS',.265,RDK(),2.16,3.44),('HUNGARY?',.37,INK(),3.50,3.86),('SIX!!',.62,RDK(),3.92,4.62),('2 : 1',.62,INK(),4.68,99),y=.91)
    def u(p,t):
        o=t>3.90;q=t-3.90;C(t,.12+.28*o);J(t,o)
        for i,m in enumerate(MB): k=ease((t-2.20-.18*i)/.16);hid(m,k<=0);m.location.z=.9*(1-k)
        for i,m in enumerate(MA): k=ease((t-3.60-.09*i)/.12);hid(m,k<=0);m.location.z=.9*(1-k)
        (fists(a,t,0,1) if t<2.1 else a.pose(la=(.4,.1),ra=(1.9,-.10),le=.3,re=1.6,brow=.3,lid=.4,look=(.5,.2)) if not o else yes(a));a.root.location.z=.70+.16*abs(sin(q*9))*o;a.root.rotation_euler=(0,0,.10+2*pi*ease((t-4.68)/.5));a.idle(1.);a.mouth('open' if o else 'smirk')
        (fists(b,t,1,-1) if t<2.1 else yes(b) if t<3.45 else b.pose(la=(.3,.2),ra=(.3,.2),le=.3,re=.3,brow=.98,look=(-.9,.3)));b.idle(1.);b.mouth('open' if t<3.45 and t>2.1 else 'flat');drip(S1,t if o else -9);titles(H,t)
        camh(mix((1.3,-2.0,.8),(0,-3.1,1.5),ease(t/1.3)),mix((0,1.3,1.3),(0,1.4,1.52),ease(t/1.3)),30,t,.009+.08*math.exp(-abs(q)*7)*(q>-.05))
    return u
# ================================================================ PARTNERS
def i_mda():
    wall2((.55,.38,.03),(.04,.08,.34),'m');a=rou((-.72,.9,0),.2,'grin',.86);b=mda((.72,.9,0),-.2,'grin',.86);handset(a,-1,False);handset(b,1,False);J=conf(30,8);H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,1.08),('CALL MOLDOVA!',.275,ROT(),1.14,99),y=.90)
    def u(p,t):
        o=t>1.95;J(t,o);a.pose(la=(2.2,-.1),le=1.7,ra=(.9,0) if not o else (2.85,-.12),re=.6 if not o else .1,brow=.25,look=(.9,.1));b.pose(ra=(2.2,-.1),re=1.7,la=(.3,.1) if not o else (2.85,-.12),le=.3 if not o else .1,brow=.25,look=(-.9,.1))
        for c,s in((a,1),(b,-1)): c.root.rotation_euler=(0,0,s*.35*(not o));c.root.location.z=.14*abs(sin(t*9))*o;c.idle(1.);c.mouth('open' if o or (c is a and t>1.1 and sin(t*15)>-.2) else 'grin')
        titles(H,t);camh(mix((1.2,-1.8,1.3),(0,-2.75,1.6),ease(t/1.)),(0,.9,1.42),30,t,.008)
    return u
def i_pol():
    wall2((.03,.20,.08),(.45,.05,.07),'p');a=hun((-.74,.9,0),.2,'grin',.86);b=pol((.72,.9,0),-.2,'flat',.86);handset(a,-1,False);handset(b,1,False);H=hud(('CALL POLAND!',.30,HUT(),.06,99),y=.90)
    def u(p,t):
        o=t>.75;a.pose(la=(2.2,-.1),le=1.7,ra=(.9,0),re=.6,brow=.25,look=(.9,.1));a.root.rotation_euler=(0,0,.35);a.idle(1.);a.mouth('open' if sin(t*15)>-.2 else 'flat');b.pose(ra=(2.2,-.1),re=1.7,la=(.3,.1) if not o else (2.5,-.30+.25*sin(t*16)),le=.3,brow=.5 if o else 0,look=(-.8,.1) if not o else (0,0));b.root.rotation_euler=(0,0,-.35*(not o));b.root.location.z=.14*abs(sin(t*10))*o;b.idle(1.);b.mouth('open' if o else 'flat');titles(H,t);camh(mix((-1.2,-1.8,1.3),(0,-2.75,1.6),ease(t/.8)),(0,.9,1.42),30,t,.008)
    return u
def i_fly():
    """Poland takes off for Budapest, and turns to the wrong capital"""
    M=D.map();F=D.figs(M,.72);P=plane_(None,.55);T=[M.P(21,52.2,M.top),M.P(*BUD,M.top),M.P(*BUC,M.top)];N=[]
    for s,w,m,dx in(('BUDAPEST',T[1],HUT(),-.05),('BUCHAREST',T[2],ROT(),-.10)): e=emp(w);cap((0,0,0),(0,0,.50),.026,WHT(),e);sph((0,0,.56),(.12,)*3,m,e);q=emp((dx,0,.86),e,(-.35,0,0));box((0,.03,0),(.19*len(s)+.15,.03,.36),mat('lbl',(.01,.02,.06),.6),q,bev=.01);text(s,(0,-.01,-.085),.27,m,q,ext=.01);N.append(e)
    for c,(lo,la) in zip(F,((17.6,46.6),(23.4,46.2))): c.root.location=M.P(lo,la,M.top)
    H=hud(('POLAND IS...',.32,WE(2.),.05,.58),('ON THE WAY!!',.32,Y_(2.3),.62,1.46),('AND LANDS IN...',.27,WE(2.),1.52,2.0),('BUCHAREST?!',.34,RDG(),2.06,99));pa,pb,pc=T[0]+Vector((0,0,.5)),T[1]+Vector((.55,.55,1.0)),T[2]+Vector((-.25,0,.28))
    def pos(x): x=min(max(x,0),1);return pa*(1-x)**2+(T[1]+Vector((-.4,-.3,2.6)))*2*x*(1-x)+pc*x*x
    def u(p,t):
        x=ease((t-.15)/2.0)*.97+.03*ease((t-2.0)/.2);a=pos(x);v=pos(x+.03)-pos(x-.03);P.location=a+Vector((0,0,.03*sin(t*9)));P.rotation_euler=(0,.30*sin(x*pi)*(t<2.1),math.atan2(v[0],-v[1]))
        for i,e in enumerate(N): e.scale=(pops(t,.25+.25*i,7)*(1+.25*(i==1)*math.exp(-abs(t-2.15)*5)),)*3
        for i,c in enumerate(F): (c.pose(la=(.6,.4),ra=(2.5,-.30+.25*sin(t*14)),le=.2,re=.3,brow=.3,look=(.3,.8)) if t<1.6 else c.pose(la=(2.5,.35),ra=(2.5,.35),le=.2,re=.2,brow=.98,look=(.9,.2)) if i==0 else c.pose(la=(2.5,.4),ra=(2.5,.4),le=.2,re=.2,brow=.5,look=(.8,.3)));c.idle(1.);c.mouth('open' if t>1.6 or i==0 else 'flat')
        titles(H,t);k=sm(.5,2.0,t);look(M.P(22.6,48.7,.3).lerp(M.P(23.3,46.0,.4),k),mix(8.8,7.4,k),.76,0,t=t,amt=.008)
    return u
def i_wrong():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));box((0,8,-.05),(40,40,.1),mat('tmc',(.14,.15,.17),.85,noise=10),None,bev=0);sun_l();B=board(3.0,'WELCOME TO','BUCHAREST',None,.41);B.location=(0,3.2,2.55);[cyl((d*1.15,3.3,1.3),.05,2.6,mat('pst',(.35,.36,.38),.5,.4),None) for d in(-1,1)];P=plane_(None,1.1);P.location=(-.3,7.4,1.0);a=pol((-.42,1.1,0),0,'open',.90);b=rou((.66,1.35,0),-.3,'grin',.90);S1=sweat(a);R=[pol((x,y,0),0,'flat',.80) for x,y in((-1.3,2.1),(-.62,2.3),(1.35,2.3))]
    H=hud(('BRO...',.50,INK(),.05,.50),('WRONG CITY!!',.33,RDK(),.56,99),y=.91)
    def u(p,t):
        q=t-.55;o=q>0;(a.pose(la=(.5,.6),ra=(2.3,.25),le=.3,re=1.9,brow=.6,look=(0,.9),head=(-.15,0,0)) if not o else a.pose(la=(2.5,.35),ra=(2.5,.35),le=.1,re=.1,brow=.98,look=(.2*sin(t*9),0)));a.root.location.x=-.42+.012*sin(t*44)*o;a.idle(1.);a.mouth('open' if o else 'flat');drip(S1,t if o else -9);b.pose(la=(.5,.3),ra=(2.5,-.30+.25*sin(t*14)),le=.3,re=.4,brow=.3,look=(-.6,0));b.root.location.z=.08*abs(sin(t*10));b.idle(1.);b.mouth('open' if int(t*6)%2 else 'grin')
        for i,c in enumerate(R): c.pose(la=(.4,.2),ra=(2.1,.1),le=.3,re=1.8,brow=.9,look=((-.8,.8)[int(t*3+i)%2],.3));c.root.rotation_euler=(0,0,.5*sin(t*3+i));c.idle(1.);c.mouth('flat')
        titles(H,t);w=sm(.95,1.25,t);camh(mix(mix((0,-1.6,1.1),(0,-3.0,1.5),ease(t/.5)),(-.35,-1.6,1.6),w),mix(mix((0,2.,1.9),(0,1.8,1.62),ease(t/.5)),(-.28,1.1,1.58),w),30,t,.010+.09*math.exp(-abs(q)*7)*o)
    return u
# ================================================================ 1989 (quiet: neighbours hand in hand around a house, candles)
def j_89():
    W_((.04,.05,.10),.8,(.16,.15,.22));clouds(14,9,5,(.16,.17,.25));box((0,8,-.06),(50,40,.1),mat('snw',(.55,.60,.70),.9,noise=12),None,bev=0);w=mat('hsw',(.46,.38,.30),.9,noise=10);rf=mat('hsr',(.16,.07,.05),.9);yl=mat('hyl',(1,.66,.25),.5,emit=3.0);E=emp((0,5.0,0));box((0,0,1.1),(2.9,1.8,2.2),w,E,bev=.02);V=[(-1.65,-1.05,2.15),(1.65,-1.05,2.15),(1.65,1.05,2.15),(-1.65,1.05,2.15),(-1.65,0,3.15),(1.65,0,3.15)];m=bpy.data.meshes.new('rf');m.from_pydata(V,[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)]);m.materials.append(rf);o=bpy.data.objects.new('rf',m);lib.S.collection.objects.link(o);o.parent=E
    for x in(-.85,.85): box((x,-.91,1.25),(.56,.03,.72),yl,E,bev=0);box((x,-.935,1.25),(.04,.02,.72),rf,E,bev=0);box((x,-.935,1.25),(.56,.02,.04),rf,E,bev=0)
    box((0,-.91,.75),(.58,.04,1.5),mat('hdr',(.14,.07,.03),.8),E,bev=.01);light((0,3.2,1.6),(0,1.,.6),90,.8,(1,.62,.30));light((-3,-3.2,4.2),(0,2,1),300,1.4,(.60,.70,1));light((3.4,-1,3.2),(0,2,1),120,1.2,(.8,.75,.9))
    CL=((.24,.08,.07),(.10,.16,.28),(.13,.21,.12),(.34,.25,.13),(.22,.14,.24),(.11,.11,.13));P=[];n=9;cn=mat('cnd',(.95,.90,.78),.6,emit=.3);fl=mat('cfl',(1,.55,.12),.4,emit=9.)
    for i in range(n):
        a=-pi/2+(i-(n-1)/2)*.285;x,y=2.05*cos(a)*1.0,4.0+2.35*sin(a);c=Char((x,y,0),(a+pi/2)*.75,'plain','flat',.84,suit=mat('ct%d'%(i%6),CL[i%6],.9,noise=14));k=CL[(i+2)%6];H=c.head;hm=mat('bn%d'%(i%6),tuple(min(1,q*1.5) for q in k),.95,noise=20);sph((0,.04,.46),(.385,.38,.32),hm,H,seg=28);tor((0,.0,.50),.365,.055,hm,H);sph((0,.03,.80),(.08,.08,.08),hm,H,seg=14);tor((0,0,1.15),.19,.07,hm,c.body);P.append((c,i))
    CN=[]
    for i in range(16): x=-1.9+.25*i;y=.72+.35*abs(x)*.5+.10*(i%2);e=emp((x,y,0));cyl((0,0,.07),.030,.14,cn,e,v=14);f=sph((0,0,.185),(.018,.018,.040),fl,e,seg=10);CN.append((e,f,i))
    L=light((0,.55,.5),(0,1.9,.9),1,1.2,(1,.60,.28));r=random.Random(9);SN=[(sph((0,0,-9),(.016,)*3,mat('snf',(.95,.97,1),.6,emit=.5),None,seg=6),r.uniform(-3,3),r.uniform(-.5,6),r.random()) for _ in range(110)]
    H=hud(('1989',.50,WE(1.6),.20,1.06),('A DICTATOR...',.28,WE(1.6),1.22,2.86),('VS ONE PASTOR',.27,WE(1.6),2.94,4.10),('HIS NEIGHBORS',.27,WE(1.6),4.28,5.0),('HELD HANDS',.33,WE(1.6),5.06,6.26),('HUNGARIANS...',.28,WE(1.6),6.38,7.22),('+ ROMANIANS',.30,WE(1.6),7.30,7.82),('TOGETHER',.36,WE(1.6),7.88,8.98),('A REVOLUTION',.29,WE(1.6),9.10,99),y=.88)
    def u(p,t):
        for c,i in P: g=ease((t-4.3-.12*abs(i-4))/.6);c.pose(la=(.08,mix(.12,1.16,g)),ra=(.08,mix(.12,1.16,g)),le=.10,re=.10,brow=.25,lid=.15,look=(.25*sin(t*.8+i),0),head=(.04,0,.05*sin(t*.7+i)));c.idle(t*.3)
        for e,f,i in CN: k=ease((t-7.6-.05*i)/.5);f.scale=(.018*max(.01,k)*(1+.10*sin(t*13+i)),.018*max(.01,k),.042*max(.01,k)*(1+.15*sin(t*17+i)))
        L.data.energy=1+95*ease((t-7.6)/1.2)
        for o,x,y,z in SN: v=(t*.10+z)%1;o.location=(x+.15*sin(t+z*9),y,4.-4.*v)
        titles(H,t);k=sm(0,10.4,t);camh(mix((.7,-3.3,1.55),(-.15,-2.0,1.35),k),mix((0,3.2,1.72),(0,2.4,1.42),k),29,t,.002)
    return u
# ================================================================ the open last round
def goulash(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;c=mat('ket',(.05,.05,.055),.45,.5);lathe([(.01,0),(.20,.01),(.33,.10),(.37,.24),(.38,.27),(.35,.27),(.33,.22),(.01,.22)],c,e,44);cyl((0,0,.235),.335,.03,mat('gls',(.60,.10,.015),.18),e,v=40);r=random.Random(4);bf=mat('gbf',(.17,.05,.02),.7,noise=12);pt=mat('gpt',(.90,.66,.22),.6);ct=mat('gct',(.95,.34,.03),.5);gn=mat('gpn',(.16,.50,.06),.6)
    for i in range(15): a=r.random()*6.28;d=.27*r.random()**.5;q=emp((d*cos(a),d*sin(a),.262),e,(r.random(),r.random(),a));box((0,0,0),(.10,.09,.07),(bf,bf,pt,ct)[i%4],q,bev=.018)
    [sph((.28*r.uniform(-1,1)*.8,.28*r.uniform(-1,1)*.8,.285),(.018,.012,.006),gn,e,seg=8) for _ in range(12)];return e
def sarmale(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,0),(.22,0),(.42,.06),(.43,.075),(.22,.03),(.01,.03)],mat('plw_',(.90,.90,.88),.3),e,44);g=mat('sar',(.36,.42,.08),.45,noise=10);g2=mat('sav',(.55,.58,.20),.5)
    for i,(x,y,z,a) in enumerate(((-.17,-.10,.12,.15),(.0,-.14,.12,.05),(.17,-.10,.12,-.1),(-.09,.02,.13,.1),(.10,.02,.13,-.05),(0,-.05,.27,.3))): q=emp((x,y,z),e,(0,0,a));sph((0,0,0),(.082,.155,.078),g,q,seg=22);[tor((0,-.10+.05*j,0),.060+.014*(1-abs(j-2)/2),.010,g2,q,(pi/2,.25,0)) for j in range(5)]
    sph((.03,-.07,.35),(.085,.075,.035),mat('smt',(.97,.96,.93),.4),e,seg=18);sph((-.03,.20,.10),(.20,.13,.11),mat('mml',(1,.66,.08),.7,noise=14),e,seg=22);return e
def l_last():
    W_((.02,.02,.05),.6);floor((.07,.07,.12),.2);[box((-2.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgh',(.10,.85,.28),.4,emit=2.2),None,bev=.02) for i in range(5)];[box((.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgr',(1,.70,.06),.4,emit=2.4),None,bev=.02) for i in range(5)];a=hun((-.72,1.25,0),.2,'grin',.92);b=rou((.72,1.25,0),-.2,'grin',.92);box((0,.35,.36),(2.5,.7,.72),mat('dsk_',(.10,.14,.30),.4),None,bev=.05);P1=goulash(None,1.05);P2=sarmale(None,.98);S_=smoke(16,(.95,.95,.95),.35)
    light((-2.2,-2.4,3.2),(-.5,.9,1.3),360,.5,(.85,1,.9));light((2.2,-2.4,3.2),(.5,.9,1.3),360,.5,(1,.88,.72));light((0,-3,2.6),(0,.9,1.2),280,.6,(1,.95,.9));H=hud(('THE LAST ROUND!',.265,Y_(2.3),.08,1.0),('GOULASH...',.36,HUT(),1.06,1.62),('OR SARMALE?!',.30,ROT(),1.70,99),y=.91)
    def u(p,t):
        j=ease((t-.10)/.3);o1=1.02<t<1.64;o2=t>1.68;P1.location=(-.52,.20,.73+1.2*(1-j)+.12*abs(sin(t*9))*o1);P2.location=(.52,.20,.73+1.2*(1-j)+.12*abs(sin(t*9))*o2);P1.rotation_euler=(.30,0,t*.6);P2.rotation_euler=(.42,0,.15*sin(t*3))
        for i,(c,d) in enumerate(((a,1),(b,-1))): on=(o1,o2)[i];(fists(c,t,i,d) if not on else yes(c));c.idle(1.);c.root.location.z=.07*abs(sin(t*9+i));c.mouth('open' if on else 'grin')
        for i,f in enumerate(S_): v=(t*.8+i*.137)%1;s=-1 if i%2 else 1;f.location=(s*.52+.16*sin(i*2+t*3),.10,1.02+.30*v);f.scale=(.010+.018*v,)*3
        titles(H,t);camh(mix((0,-1.0,1.25),(0,-2.9,1.75),ease(t/1.)),mix((0,.4,.85),(0,1.0,1.36),ease(t/1.)),30,t,.009+.05*math.exp(-abs(t-1.72)*7))
    return u
def m_end(): return D.end(-1,.06,.82,2.14)
CUTS=[(0,a_fans,'cut'),(7.17,b_vs,'whip'),(8.35,b_who,'cut'),(9.04,c_sold,'whip'),(14.60,d_jet,'whip'),(19.79,e_cook,'cut'),(22.14,f_cube,'whip'),(26.69,f_stuck,'cut'),(28.75,f_drac,'whip'),(30.22,g_jail,'cut'),(36.60,h_oly,'whip'),(41.92,i_mda,'whip'),(44.60,i_pol,'whip'),(46.08,i_fly,'whip'),(48.76,i_wrong,'cut'),(50.75,j_89,'black'),(61.30,k_fl,'cut'),(62.38,l_last,'whip'),(64.75,m_end,'whip')]
END=68.1
