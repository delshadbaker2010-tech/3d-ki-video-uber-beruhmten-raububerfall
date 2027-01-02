"""Philippines vs. Indonesia, a friendly debate on the 3D flag map: the boxer whose fights bring a city's crime to zero, soldiers, submarines, karaoke at 3 a.m., the village that used people dressed as ghosts in lockdown (2020), four Miss Universe crowns, the boss of Southeast Asia on the phone, adobo or rendang as the open last round. Generic figures, no logos, no disputed borders. The quiet part: the peace deal of 1996 that Indonesia helped with."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_hr=_load('hun_rou','hun_rou/scenes.py');conf=_hr.conf;_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;k_fl=_sk.k_fl;_ai=_load('aus_idn','aus_idn/scenes.py');idn0=_ai.idn;sea_=_ai.sea_;palm_=_ai.palm_;wall2=_load('fra_usa','fra_usa/scenes.py').wall2;_bp=_load('bra_por','bra_por/scenes.py');hs=_bp.hs;am=_load('usa_mexico','usa_mexico/scenes.py').am;crown=_load('ger_fra','ger_fra/scenes.py').crown;MOON=_load('rou_can','rou_can/scenes.py').MOON;import people
INK=lambda:mat('ink_',(.010,.010,.013),.95);PHT=lambda:mat('pht',(.30,.62,1),.4,emit=2.2);IDT=lambda:mat('idt',(1,.27,.24),.4,emit=2.3);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
NAT.update(phl=('bwr',3),pac=('wrw',3),cop=('hhh',3),rb1=('kwk',3),rb2=('wkw',3),vl1=('yoo',3),vl2=('ggw',3),vl3=('sws',3),vl4=('rrk',3),md1=('uuu',3),md2=('www',3))
def phl(loc,rz=0,mood='smirk',k=1.):
    """Philippines: blue, white and red shirt with a little golden sun, woven dome hat (salakot)"""
    c=nat('phl',loc,rz,mood,k);H=c.head;hair0(H,mat('idh',(.014,.010,.009),.45));w=mat('slk',(.62,.40,.16),.85,noise=22);d=mat('sld',(.36,.20,.07),.85,noise=18);e=emp((0,.02,.60),H);lathe([(.58,-.02),(.60,0),(.46,.14),(.28,.25),(.10,.31),(.04,.33),(.03,.42),(.005,.46)],w,e,44);[tor((0,0,z),r,.012,d,e) for z,r in((.0,.59),(.10,.51),(.20,.37),(.285,.19))];g=mat('psn',(1,.66,.05),.4,emit=.3);cyl((0,-.285,.84),.065,.03,g,c.body,(pi/2,0,0),v=24)
    for i in range(8): a=i*pi/4;cap((.085*cos(a),-.285,.84+.085*sin(a)),(.13*cos(a),-.28,.84+.13*sin(a)),.011,g,c.body)
    return c
def idn(loc,rz=0,mood='smirk',k=1.): c=idn0(loc,rz,mood,k);nohair(c);hair0(c.head,mat('idh',(.014,.010,.009),.45));return c
def pac(loc,rz=0,mood='smirk',k=1.):
    """friendly cartoon of the boxer: dark hair, small moustache and goatee, red gloves, gold belt"""
    c=nat('pac',loc,rz,mood,k);H=c.head;h=mat('idh',(.014,.010,.009),.45);hair0(H,h);people.moustache(H,h,.62);sph((0,-.325,.055),(.055,.035,.045),h,H,seg=14);r=mat('bxg',(.75,.02,.03),.3);w=mat('bxw',(.92,.91,.88),.6)
    for a in c.arm: sph((0,-.03,-.47),(.185,.175,.20),r,a,seg=22);cyl((0,0,-.28),.11,.10,w,a,bev=.02)
    o=tor((0,0,.60),.335,.045,mat('blt2',(.05,.03,.02),.5),c.body);o.scale=(1,.90,1.3);cyl((0,-.33,.60),.14,.05,G(),c.body,(pi/2,0,0),bev=.015);star((0,-.365,.60),.07,WHT(),c.body);return c
def cop(loc,rz=0,mood='flat',k=1.):
    c=nat('cop',loc,rz,mood,k);nohair(c);H=c.head;b=mat('cpb',(.015,.03,.10),.7);cyl((0,.02,.62),.36,.14,b,H,bev=.02);cyl((0,.02,.73),.44,.10,b,H,r2=.42,bev=.03);sph((0,-.33,.565),(.24,.16,.022),BLK(),H);star((0,-.37,.66),.06,G(),H);star((-.13,-.27,.90),.06,G(),c.body);return c
def thief(n,loc,rz=0,mood='open',k=1.):
    """cartoon burglar: striped shirt, black beanie and eye mask"""
    c=nat(n,loc,rz,mood,k);nohair(c);H=c.head;b=mat('bnk',(.012,.012,.016),.95,noise=20);sph((0,.04,.48),(.385,.38,.30),b,H,seg=28);tor((0,0,.54),.36,.05,b,H);return c
def gho(k=1.,p=None):
    """a person under a white sheet"""
    gh=emp((0,0,0),p);w=mat('gst',(.94,.95,1.),.85,emit=.10);g=emp((0,0,0),gh);g.scale=(k,)*3;lathe([(.50,0),(.46,.45),(.40,.95),(.36,1.35),(.25,1.60),(.01,1.70)],w,g,40);[sph((.47*cos(a),.47*sin(a),.03),(.11,.11,.07),w,g,seg=12) for a in[i*pi/5 for i in range(10)]];[sph((d*.13,-.345,1.28),(.065,.05,.10),BLK(),g,seg=14) for d in(-1,1)];sph((0,-.375,1.02),(.06,.05,.08),BLK(),g,seg=12);gh_A=[sph((d*.46,-.10,1.0),(.13,.13,.17),w,g,seg=14) for d in(-1,1)];return gh,gh_A
def mic(p,loc=(0,-.04,-.48),rot=(0,0,0),k=1.): e=emp(loc,p,rot);e.scale=(k,)*3;cap((0,0,0),(0,0,-.22),.032,BLK(),e);sph((0,0,.06),(.070,.070,.080),mat('mcg',(.55,.57,.60),.35,.8,noise=30),e,seg=18);return e
def note_(k,m,i=0):
    e=emp((0,0,-9));e.scale=(k,)*3;sph((0,0,0),(.12,.03,.085),m,e,seg=16);cap((.105,0,.02),(.105,0,.44),.020,m,e);cap((.105,0,.44),(.26,0,.30),.026,m,e);return e
def phonem(p,loc,rot=(0,0,0)): e=emp(loc,p,rot);box((0,0,0),(.17,.03,.30),BLK(),e,bev=.02);return e
A_=dict(n='Philippines',t='PHILIPPINES',h=.31,flag=('ph',{'main':21,'panel':21}),f=phl,at=(121.2,16.6),view=(122.0,11.8,8.1,.80,.05),num=(122.,2.),col=PHT,pc='y',tk=(.20,.22,.17),k=.88,win=4.4)
B_=dict(n='Indonesia',t='INDONESIA',h=.35,flag=('id',{'main':60,'panel':60}),f=idn,at=(114,0.3),view=(115.5,-2.6,10.6,.80,-.05),num=(107,-13.5),col=IDT,pc='y',tk=(.20,.30,.14),k=1.12,win=5.0)
class Duel_(Duel):
    def map(s,skip=()): M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,.34,.035);return M
    def panels(s):
        A=super().panels()
        for e,k in zip(A,(.88,1.0)): w=emp(tuple(e.location));w.scale=(k,)*3;e.parent=w;e.location=(0,0,0)
        return A
D=Duel_(A_,B_,(84,156,-26,36),.26,3.,())
# ================================================================ HOOK: the boxer and the city without crime
def a_ring():
    ring_();c=pac((0,.8,0),0,'flat',1.0);FL=smoke(12,(1,1,1),.4);H=hud(('PSSST...',.40,WE(2.),.08,.60),('THIS GUY!!',.38,Y_(2.3),.64,99),y=.91)
    def u(p,t):
        o=t>.66;q=t-.66;w=t*17
        if not o: c.pose(la=(1.55,-.15),ra=(1.55,-.15),le=1.55,re=1.55,brow=-.6,lid=.25,look=(0,0),head=(.10,0,0));c.root.location=(.06*sin(t*9),.8,.04*abs(sin(t*9)))
        else: a,b=max(0,sin(w)),max(0,-sin(w));c.pose(la=(1.60,-.10),ra=(1.60,-.10),le=1.5*(1-a),re=1.5*(1-b),brow=-.7,lid=.1,lean=.08);c.root.location=(.10*sin(t*8),.8-.10*max(a,b),.08*abs(sin(t*11)));c.root.rotation_euler=(0,0,.25*(a-b))
        c.idle(1.);c.mouth('flat' if not o else 'open');titles(H,t)
        for i,f in enumerate(FL): a=i*pi/6;f.location=(.5*cos(a)*(1+4*q),.1,1.3+.5*sin(a)*(1+4*q)) if 0<q<.22 else (0,0,-9);f.scale=(.035,)*3
        camh(mix((.5,-.95,1.5),(0,-1.75,1.25),ease((t-.5)/.35)),mix((0,.8,1.62),(0,.8,1.42),ease((t-.5)/.35)),28,t,.010+.10*math.exp(-abs(q)*7)*o)
    return u
def a_city():
    W_((.035,.05,.13),.9,(.14,.13,.26));clouds(12,9,4,(.20,.20,.34));MOON(-1.5,3.9,.45);box((0,8,-.06),(40,40,.1),mat('ast',(.09,.095,.11),.8,noise=10),None,bev=0);[box((0,.2+1.6*i,.0),(.10,.8,.01),WHT(),None,bev=0) for i in range(4)];col=((.55,.50,.42),(.42,.48,.55),(.58,.42,.36),(.48,.52,.40));[hs(d*2.15,3.0+2.1*i,1.02,(i+d)%2==0,col[(i*2+(d>0))%4]) for i in range(4) for d in(-1,1)];LP=mat('lpl',(1,.78,.40),.4,emit=6)
    for d in(-1,1): cap((d*1.05,2.3,0),(d*1.05,2.3,2.3),.035,STEEL(),None);sph((d*1.05,2.3,2.36),(.10,.10,.12),LP,None,seg=14);light((d*1.0,2.1,2.3),(0,1.3,0),60,.3,(1,.78,.45))
    c=cop((0,1.05,0),0,'flat',.96);light((-2.2,-2.8,3.4),(0,1,1.2),330,.6,(.75,.82,1));light((2.4,-2.4,2.6),(0,1,1.2),190,.6,(1,.80,.60));TW=[emp((0,0,-9)) for _ in range(2)];[[tor((0,0,0),.16,.016,mat('twd',(.55,.38,.16),.9),e,(r_*2.,r_*3.,0)) for r_ in(.1,.4,.7,1.,1.3,1.6)] for e in TW];Z=[text('Z',(0,0,-9),.26,WE(1.5),None) for _ in range(3)]
    H=hud(('A WHOLE CITY...',.28,WE(2.),.05,.90),('ZERO',.70,Y_(2.4),.95,1.24),('ZERO CRIME!!',.33,Y_(2.4),1.27,99),y=.91)
    def u(p,t):
        o=t>.93;(c.pose(la=(.3,.1),ra=(1.3,-.4),le=.2,re=1.6,brow=.3,lid=.75,head=(.15,0,.12)) if not o else c.pose(la=(.9,.85),ra=(.9,.85),le=.9,re=.9,brow=.95,look=(.9*sin(t*12),0)));c.idle(1.);c.mouth('flat' if not o else 'open')
        for i,e in enumerate(TW): x=(-2.6+3.1*((t*.62+i*.5)%1.2));e.location=(x,1.7+.5*i,.18+.10*abs(sin(t*9+i)));e.rotation_euler=(0,x*5,0)
        for i,z in enumerate(Z): f=(t*.9+i/3)%1;z.location=(.35+.35*f,1.0,1.75+.55*f) if not o else (0,0,-9);z.scale=(.4+.7*f,)*3
        titles(H,t);camh(mix((.9,-2.2,2.6),(0,-2.9,1.5),ease(t/1.)),mix((0,2.4,.9),(0,1.6,1.50),ease(t/1.)),30,t,.008+.08*math.exp(-abs(t-.95)*7)*o)
    return u
def a_tv():
    """burglars forget their job and watch the fight"""
    W_((.03,.03,.06),.6,(.10,.09,.16));floor((.10,.07,.06),.6);box((0,3.0,2),(12,.1,8),mat('tvw',(.11,.14,.24),.9),None,bev=0);box((-1.15,2.93,2.25),(.9,.04,.6),mat('pcf',(.45,.28,.10),.5),None,bev=.01);box((-1.15,2.90,2.25),(.78,.03,.48),mat('pcp',(.10,.30,.34),.7),None,bev=0);sf=mat('sof',(.40,.08,.07),.9,noise=14);box((0,1.3,.34),(2.7,.9,.62),sf,None,bev=.08);box((0,1.85,.80),(2.7,.30,1.2),sf,None,bev=.10);[box((d*1.42,1.3,.48),(.26,.95,.86),sf,None,bev=.08) for d in(-1,1)]
    F=[thief('rb1',(-.84,1.30,.05),.1,'open',.84),thief('rb2',(0,1.24,.05),0,'open',.88),thief('rb1',(.84,1.30,.05),-.1,'open',.84)];bg=emp((1.12,.55,0));bm=mat('sck',(.50,.38,.20),.95,noise=14);sph((0,0,.26),(.30,.26,.30),bm,bg,seg=24);cyl((0,0,.58),.10,.14,bm,bg,r2=.17);text('$',(0,-.265,.17),.26,INK(),bg);pc=emp((0,-.50,.84),F[1].root);cyl((0,0,0),.11,.24,mat('ppb',(.85,.05,.05),.6),pc,r2=.15);[sph((.10*cos(i*2.1)*(i%3)/2,.10*sin(i*2.1)*(i%3)/2,.14+.02*(i%2)),(.045,)*3,mat('ppc',(.96,.88,.62),.8),pc,seg=8) for i in range(12)]
    PC=[sph((0,0,-9),(.03,)*3,mat('ppc',(.96,.88,.62),.8),None,seg=8) for _ in range(20)];T_=light((0,-1.6,.9),(0,1.3,1.1),300,1.0,(.55,.75,1));light((0,-2.6,3.6),(0,1.3,1.1),200,.8,(1,.85,.70));H=hud(('THE CRIMINALS...',.26,WE(2.),.06,.94),('ARE WATCHING TOO!!',.215,RDG(),.99,99),y=.91)
    def u(p,t):
        o=t>.95;T_.data.energy=260+130*sin(t*23)*sin(t*9)
        for i,c in enumerate(F):
            if o and i!=1: yes(c)
            elif o: c.pose(la=(1.15,-.3),ra=(2.85,-.12),le=.9,re=.1,brow=.3)
            else: c.pose(la=(1.1,-.3),ra=(1.1,-.3),le=.9,re=.9,brow=.9,look=(0,-.3),lean=.14)
            c.root.location.z=.05+.14*abs(sin(t*11+i))*o;c.idle(1.);c.mouth('open' if o or i==1 else 'flat')
        for i,q in enumerate(PC): v=max(0,t-.95-.02*i);q.location=(.9*sin(i*2.4)*v*1.5,.7+.2*cos(i),1.1+2.9*v-4.2*v*v) if 0<v<.95 else (0,0,-9)
        titles(H,t);camh(mix((1.5,-1.1,1.1),(0,-2.7,1.5),ease(t/1.)),mix((0,1.3,1.2),(0,1.3,1.38),ease(t/1.)),29,t,.010+.05*math.exp(-abs(t-.98)*7))
    return u
def a_pac():
    ring_();c=pac((0,.95,0),0,'grin',1.0);J=conf(60);B=emp((0,0,0));gm_=G();o=box((0,0,0),(1.25,.07,.24),mat('blk2',(.03,.025,.03),.5),B,bev=.05);cyl((0,-.05,0),.24,.06,gm_,B,(pi/2,0,0),bev=.02);star((0,-.095,0),.14,WHT(),B);[cyl((d*.42,-.05,0),.11,.05,gm_,B,(pi/2,0,0),bev=.02) for d in(-1,1)];H=hud(('MANNY PACQUIAO!!',.235,Y_(2.4),.03,.94),('FROM THE PHILIPPINES',.190,PHT(),.99,99),y=.96)
    def u(p,t):
        J(t);j=.16*abs(sin(t*9));c.root.location=(0,.95,j);c.pose(la=(2.75,.02),ra=(2.75,.02),le=.12,re=.12,brow=.2);c.root.rotation_euler=(0,0,.25*sin(t*4));c.idle(1.);c.mouth('open');B.location=(0,.62,2.16+j);B.rotation_euler=(.1,.06*sin(t*9),.25*sin(t*4));titles(H,t);camh(mix((-1.3,-1.7,.55),(0,-3.0,1.6),ease(t/1.1)),mix((0,.9,1.6),(0,.9,1.62),ease(t/1.1)),29,t,.010+.06*math.exp(-t*6))
    return u
def b_vs(): return D.vs(.08,.60,.40)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.05,99),(SC[0],SC[1],SC[2](),.07,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.45),[dict(i=0,t=0,tt=[('PHILIPPINES',.31,PHT(),1.52,2.24),('150,000',.44,WE(2.),2.30,3.76)],kind='pawn',n=16,d=.24,ps=.50,ts=2.3,dt=.05),dict(i=1,t=3.84,tt=[('INDONESIA',.35,IDT(),3.84,4.40),('400,000+ !!',.34,WE(2.2),4.46,5.98)],kind='pawn',n=70,d=.34,ps=.60,ts=4.1,dt=.02)],(6.04,'1 : 0 INDONESIA',.235,1))
def d_sub(): return D.count(('ROUND 2: SUBMARINES',.215,Y_(2.3),.05,1.30),[dict(i=1,t=0,tt=[('INDONESIA',.35,IDT(),1.36,1.96),('FOUR!',.60,WE(2.2),2.02,99)],kind='sub',n=4,ts=1.5,dt=.16,k=2.5,org=(102,-12.4,4,6.4,3))])
def e_zero():
    """no submarine at all, and then four of them come up around the swim ring"""
    W_((.30,.54,.86),1.,(.85,.90,.92));clouds(20,10,5,(.97,.96,.95));s=sea_(.05,10);c=phl((0,.9,-.55),0,'flat',.96);r=emp((0,0,0));y=mat('ry',(1,.72,.05),.35);tor((0,0,0),.44,.15,y,r);[sph((.44*cos(a),.44*sin(a),.07),(.075,.075,.09),WHT(),r,seg=10) for a in(.4,1.97,3.54,5.11)];g=emp((0,-.30,.42),c.head);[tor((d*.14,-.06,0),.13,.030,mat('gog',(.05,.35,.75),.3),g,(pi/2,0,0)) for d in(-1,1)];tube([(.34,.0,-.18),(.43,.02,.0),(.44,.03,.62)],.030,mat('snk',(1,.25,.05),.4),g);S1=sweat(c);SB=[];PX=((-.95,1.8,.62),(.95,1.8,.62),(-.76,.30,.32),(.76,.30,.32))
    for x,y_,k in PX: e=emp((0,0,-9));submarine(e,k);SB.append(e)
    I=[idn((x,y_,0),0,'grin',.46) for x,y_,k in PX[:2]];FO=smoke(24,(.95,.97,1),.6);H=hud(('PHILIPPINES?',.30,INK(),.05,1.00),('ZERO.',.62,RDK(),1.06,1.90),('2 : 0',.62,INK(),1.96,2.78),('BRO...',.46,INK(),2.84,3.40),('SO COOKED!!',.34,RDK(),3.84,99),y=.93)
    def u(p,t):
        s.set(t);b=.05*sin(t*3);o=t>2.84;c.root.location=(0,.9,-.55+b);r.location=(0,.88,.10+b);r.rotation_euler=(.06*sin(t*2.6),.05*sin(t*2),0);a=ease((t-2.80)/.45)
        if t<1.04: c.pose(la=(1.2,.8),ra=(1.2,.8),le=.6,re=.6,brow=.3,look=(.9*sin(t*7),0),head=(0,0,.45*sin(t*7)))
        elif not o: c.pose(la=(1.2,1.0),ra=(1.2,1.0),le=1.1,re=1.1,brow=.9,lid=.35,look=(0,0))
        else: c.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.98,look=(.9*sin(t*15),.1),head=(0,0,.3*sin(t*15)))
        c.idle(1.);c.mouth('flat' if not o else 'open');drip(S1,t if o else -9)
        for i,(e,(x,y_,k)) in enumerate(zip(SB,PX)): e.location=(x,y_,mix(-1.6,.06 if k>.5 else .02,a)+.03*sin(t*3+i));e.rotation_euler=(-.4*(1-a),0,-.35*(1 if x<0 else -1)*(-1))
        for i,h in enumerate(I): h.root.location=(PX[i][0],PX[i][1]-.15,mix(-1.6,.48,a)+.03*sin(t*3+i));cross_(h,look=(.6*(1-2*i),0));h.idle(1.);h.mouth('grin')
        for i,f in enumerate(FO): x,y_,k=PX[i%4];q=t-2.9;f.location=(x+.5*sin(i*2.4),y_-.3+.4*cos(i*1.7),.1+1.6*q-2.4*q*q+.1*sin(i)) if 0<q<.7 else (0,0,-9);f.scale=(.05,)*3
        titles(H,t);z=sm(2.7,3.0,t);w=sm(1.0,1.2,t)*(1-z);camh(mix(mix(mix((-.9,-2.3,1.2),(0,-2.4,1.2),ease(t/1.)),(0,-1.7,1.15),w),(0,-3.2,1.9),z),mix(mix((0,.9,1.12),(0,.9,1.14),w),(0,1.3,1.28),z),29,t,.008+.07*math.exp(-abs(t-2.9)*7))
    return u
# ================================================================ STRATEGY: karaoke at 3 a.m.
NEO=lambda n,c,e=3.2:mat('ne'+n,c,.4,emit=e)
def f_kara():
    W_((.03,.01,.05),.6);floor((.10,.05,.14),.2);pk=NEO('p',(1,.12,.50));bu=NEO('b',(.15,.55,1));[box((-2.6+.52*i,3.6,1.9),(.08,.05,3.6),(pk,bu)[i%2],None,bev=.02) for i in range(11)];c=phl((0,1.0,0),0,'smirk',1.0);M_=mic(c.arm[1]);N=[note_(.8,(Y_(2.),pk,bu,WE(2.))[i%4]) for i in range(14)];L=[light((d*2.4,-2.6,3.4),(0,1,1.2),420,.5,q) for d,q in((-1,(1,.45,.75)),(1,(.45,.70,1)))];light((0,-3,2.6),(0,1,1.3),260,.6,(1,.94,.86))
    for d in(-1,1): box((d*1.25,2.0,.62),(.62,.5,1.24),mat('spk',(.02,.02,.025),.6),None,bev=.04);[cyl((d*1.25,1.74,z),r,.04,mat('spc',(.14,.14,.16),.4,.3),None,(pi/2,0,0)) for z,r in((.38,.23),(.92,.16))]
    H=hud(('PSSST...',.40,WE(2.),.05,.62),('SECRET WEAPON',.265,Y_(2.3),.67,1.80),('KARAOKE!!!',.37,NEO('q',(1,.35,.70),2.6),1.90,99),y=.91)
    def u(p,t):
        o=t>1.86;q=t-1.86
        if not o: c.pose(la=(.5,.1),ra=(2.05,-.35),le=.4,re=1.45,brow=-.35,lid=.35,look=(.8*sin(t*5),0),lean=.12)
        else: c.pose(la=(2.4,-.55+.12*sin(t*13)),ra=(1.70,-.34),le=.1,re=1.15,brow=.85,lid=.9,head=(-.28,0,.10*sin(t*13)),lean=-.05)
        hid(M_,not o);c.idle(1.);c.mouth('smirk' if not o else 'open')
        for i,n in enumerate(N): f=(q*1.1+i/14)%1;a=i*2.4;n.location=((.35+1.5*f)*cos(a),1.0+.5*sin(a*1.3)+.5*f,1.25+1.0*f+.25*sin(a)) if o else (0,0,-9);n.rotation_euler=(0,.3*sin(t*9+i),0)
        for i,l in enumerate(L): l.data.energy=160 if not o else 420+260*sin(t*18+i*pi)
        titles(H,t);z=sm(1.80,1.92,t);camh(mix(mix((.35,-.9,1.55),(0,-.75,1.62),ease(t/1.7)),(0,-2.5,1.35),z),mix((0,1.,1.56),(0,1.,1.45),z),29,t,.008+(.018*o)+.13*math.exp(-abs(q)*7)*o)
    return u
def f_bed():
    """3 a.m.: nobody can sleep"""
    W_((.03,.035,.09),.8,(.08,.08,.18));floor((.12,.09,.08),.6);box((0,3.0,2),(12,.1,8),mat('bdw',(.13,.15,.30),.9),None,bev=0);wd=mat('bdd',(.30,.16,.07),.6,noise=8);wn=emp((.80,2.92,2.02));box((0,0,0),(1.06,.05,.98),wd,wn,bev=.02);box((0,-.02,0),(.92,.05,.84),mat('wng',(.05,.08,.26),.5,emit=.5),wn,bev=0);s_=phl((.80,2.66,.72),0,'open',.68);M_=mic(s_.arm[1]);box((.80,2.45,1.50),(1.10,.10,.10),wd,None,bev=.02)
    box((-.05,1.2,.28),(1.7,1.3,.34),wd,None,bev=.04);box((-.05,1.2,.50),(1.6,1.25,.22),mat('mtr',(.88,.86,.80),.9),None,bev=.07);box((-.05,1.98,.85),(1.8,.10,1.1),wd,None,bev=.04);a=idn((-.05,1.55,.05),0,'flat',.96);S1=sweat(a);bl=mat('blk_',(.55,.06,.07),.95,noise=14);sph((-.05,1.05,.60),(.82,.62,.20),bl,None,seg=34);pl=[box((0,0,0),(.44,.20,.34),WHT(),None,bev=.09) for _ in(0,1)]
    ck=emp((-.50,2.88,2.50));box((0,0,0),(1.02,.10,.48),BLK(),ck,bev=.04);tx=text('3:00',(0,-.06,-.12),.36,mat('clk',(1,.12,.06),.4,emit=4),ck,ext=.003);N=[note_(.55,(Y_(2.),NEO('p',(1,.12,.50)),NEO('b',(.15,.55,1)))[i%3]) for i in range(11)]
    light((1.9,1.6,2.8),(0,1.2,1),170,.5,(1,.55,.80));light((-2.4,-2.6,3.2),(0,1.2,1),280,.6,(.60,.70,1));light((1.8,-2.6,2.2),(0,1.2,1),130,.6,(1,.82,.66));light((.8,1.5,2.5),(.8,2.7,1.7),60,.3,(1,.8,.7))
    H=hud(('3 A.M.!!',.46,RDG(),.05,.76),('NOBODY CAN SLEEP!!',.220,WE(2.),.82,99),y=.91)
    def u(p,t):
        a.pose(la=(2.30,.18),ra=(2.30,.18),le=1.0,re=1.0,brow=.85 if t<1.7 else -.7,look=(.5*sin(t*9),.1),lid=.28,head=(0,0,.10*sin(t*17)));a.root.location.x=-.05+.012*sin(t*50);a.idle(1.);a.mouth('open' if t>1.7 else 'flat');drip(S1,t)
        for d,q in zip((-1,1),pl): q.location=(-.05+d*.46,1.42,1.42+.02*sin(t*30));q.rotation_euler=(0,d*.18,-d*.2)
        s_.pose(la=(2.3,-.45+.1*sin(t*13)),ra=(1.70,-.34),le=.1,re=1.15,brow=.85,lid=.9,head=(-.2,0,.12*sin(t*13)));s_.idle(1.);s_.mouth('open');ck.rotation_euler=(0,.05*sin(t*40),0)
        for i,n in enumerate(N): f=(t*.8+i/11)%1;n.location=mix((.8,2.5,1.9),(-1.3+.26*i,.5,1.2+.13*(i%7)),f);n.rotation_euler=(0,.4*sin(t*8+i),0);n.scale=(.20+.40*f*(1-f)*4,)*3
        titles(H,t);z=sm(1.55,1.75,t);camh(mix(mix((-1.3,-1.5,1.3),(0,-2.7,1.6),ease(t/1.)),(-.03,-1.35,1.5),z),mix(mix((0,1.5,1.3),(.06,1.5,1.46),ease(t/1.)),(-.04,1.5,1.46),z),29,t,.018)
    return u
# ================================================================ the ghosts
def vill_(e=1.):
    W_((.03,.04,.10),.9,(.10,.12,.22));clouds(14,9,4,(.18,.20,.32));MOON(1.25,4.0,.55);box((0,8,-.06),(40,40,.1),mat('vlg',(.10,.12,.07),.95,noise=10),None,bev=0);box((0,4,-.005),(1.9,16,.01),mat('vlp',(.24,.18,.12),.95,noise=8),None,bev=0);col=((.50,.46,.36),(.40,.46,.42),(.52,.40,.30),(.46,.44,.50));[hs(d*2.25,3.1+2.2*i,.98,(i+(d>0))%2==0,col[(i*2+(d>0))%4]) for i in range(3) for d in(-1,1)];[palm_(x,y,.9,i) for i,(x,y) in enumerate(((-1.35,7.2),(1.5,8.0),(-3.4,5.4),(3.6,5.2)))];light((-2.4,-2.8,3.4),(0,1,1.2),330*e,.6,(.68,.78,1));light((2.6,-2.4,2.6),(0,1,1.2),170*e,.6,(1,.78,.55));light((1.2,3.4,3.6),(0,1.2,1.2),200,.6,(.6,.75,1))
def g_ghost():
    vill_();c=idn((0,.95,0),0,'smirk',.98);G_=[gho(k) for k in(.98,.88,.88)];P=((0,1.15),(-.86,1.75),(.86,1.75));FG=smoke(22,(.75,.80,.95),.30);H=hud(('INDONESIA SENDS...',.235,IDT(),.10,1.34),('GHOSTS!!',.46,WE(2.3),1.42,2.02),('NO CAP!',.44,Y_(2.3),2.08,99),y=.91)
    def u(p,t):
        o=t>1.38;q=t-1.38;c.pose(la=(.5,.1),ra=(2.05,-.35),le=.4,re=1.45,brow=-.35,lid=.35,look=(.8*sin(t*5),0),lean=.12);c.root.location=(mix(0,-2.6,ease((t-1.18)/.2)),.95,0);c.idle(1.);c.mouth('smirk')
        for i,((g,A),(x,y)) in enumerate(zip(G_,P)): k=ease((q-.05*i)/.16);g.location=(x+.05*sin(t*7+i),y-.25*math.exp(-max(0,q)*4),mix(-2.,.08,k)+.07*sin(t*6+i*2));g.rotation_euler=(0,.09*sin(t*7+i),.15*sin(t*5+i));[setattr(a.location,'z',1.0+.22*abs(sin(t*9+j*2+i))) for j,a in enumerate(A)]
        for i,f in enumerate(FG): f.location=(-1.8+3.6*((i*.37+t*.10)%1),.6+2.4*((i*.61)%1),.08);f.scale=(.06,.06,.03)
        titles(H,t);z=sm(1.30,1.42,t);camh(mix(mix((-.35,-.9,1.55),(0,-.75,1.62),ease(t/1.3)),(0,-2.7,1.35),z),mix((0,1.,1.56),(0,1.2,1.30),z),29,t,.008+.14*math.exp(-abs(q)*6)*o)
    return u
def villager(n,loc,rz=0,mood='flat',k=1.): return nat(n,loc,rz,mood,k)
def g_vil():
    vill_();bn=mat('bnc',(.30,.16,.07),.7,noise=8);box((.58,1.75,.44),(1.1,.40,.07),bn,None,bev=.02);[box((.58+d*.42,1.75,.21),(.08,.34,.42),bn,None,bev=.01) for d in(-1,1)];g,A=gho(.90);a=villager('vl1',(-.5,.9,0),0,'grin',.92);S1=sweat(a);ph=phonem(a.arm[1],(0,-.05,-.48),(.3,0,0));DU=smoke(14,(.42,.38,.32),.5);H=hud(('LOCKDOWN 2020',.265,WE(2.),.10,.66),('A REAL VILLAGE',.255,WE(2.),.72,1.66),('FAKE GHOSTS!!',.275,Y_(2.3),1.72,2.66),('GO HOME!!',.38,RDG(),2.74,99),y=.91)
    def u(p,t):
        o=t>2.05;r=t>2.68;q=t-2.05;k=ease((t-1.95)/.22);g.location=(mix(.55,.50,k),mix(1.72,1.35,k),mix(.28,.05,k)+.16*abs(sin(t*10))*o);g.rotation_euler=(0,.10*sin(t*9)*o,-.45*k);[setattr(x.location,'z',1.0+(.35*k+.12*sin(t*11+j))) for j,x in enumerate(A)]
        if not o: x=mix(-2.3,-.46,ease(t/1.7));w=t*10*(t<1.7);a.root.location=(x,.95,.04*abs(sin(w)));a.root.rotation_euler=(0,0,.9*(t<1.7) if t<1.7 else .25);a.pose(la=(.35*sin(w),.1),ra=(1.35,-.15),le=.3,re=.9,brow=.1,look=(.1,-.6),head=(.12,0,0));a.mouth('grin')
        elif not r: a.root.location=(-.46+.015*sin(t*50),.95,.22*abs(sin(q*9)));a.root.rotation_euler=(0,0,0);a.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.98,look=(.7,0));a.mouth('open')
        else: v=t-2.68;a.root.location=(-.46-.35*v,.95-.9*v,.10*abs(sin(t*16)));a.root.rotation_euler=(.10,0,.2*sin(t*12));a.pose(la=(2.7,-.25+.2*sin(t*20)),ra=(2.7,-.25-.2*sin(t*20)),le=.2,re=.2,brow=.98,look=(.3*sin(t*12),.2));a.mouth('open')
        hid(ph,o);a.idle(1.);drip(S1,t if o else -9)
        for i,f in enumerate(DU): v=t-2.68;f.location=(-.46+.4*sin(i*2.4)*(1+2*v),1.1+.3*cos(i),.06+.35*v*(i%3)/2) if 0<v<.6 else (0,0,-9);f.scale=(.04+.05*max(0,v),)*3
        titles(H,t);z=sm(2.6,2.8,t);camh(mix(mix((-1.0,-1.9,1.1),(0,-2.8,1.45),ease(t/1.6)),(-.2,-3.3,1.5),z),mix(mix((-.2,1.2,1.2),(0,1.2,1.38),ease(t/1.6)),(-.05,1.0,1.38),z),30,t,.008+.10*math.exp(-abs(q)*7)*o)
    return u
def g_see():
    """the real twist: people came out to look at them"""
    vill_(1.1);g,A=gho(.92);P=[];V=('vl1','vl2','vl3','vl4');XY=((-.78,1.0),(.78,1.0),(-1.15,1.85),(1.15,1.85),(-.55,2.45),(.55,2.45),(0,2.9))
    for i,(x,y) in enumerate(XY): c=villager(V[i%4],(x,y,0),0,'grin',.88);ph=phonem(c.arm[1 if x>=0 else 0],(0,-.06,-.50),(1.4,0,0));P.append((c,x,y,i))
    FL=mat('flsh',(1,1,1),.4,emit=14);F=[sph((0,0,-9),(.05,)*3,FL,None,seg=10) for _ in range(7)];LF=light((0,-1.2,1.6),(0,1.2,1.2),1,.6,(1,1,1));H=hud(('PLOT TWIST?',.34,RDG(),.05,.92),('EVERYBODY CAME...',.24,WE(2.),.97,1.68),('TO SEE THE GHOST!!',.220,Y_(2.3),1.73,99),y=.91)
    def u(p,t):
        o=t>.95;g.location=(0,1.15,.05+.05*sin(t*5));g.rotation_euler=(0,.05*sin(t*6),(.6*sin(t*7) if o else .25*sin(t*3)));[setattr(x.location,'z',1.0+(.30*abs(sin(t*9+j)) if not o else .02)) for j,x in enumerate(A)];fl=0
        for c,x,y,i in P:
            k=ease((t-.90-.05*i)/.40);w=t*14+i;s=1 if x>=0 else -1;c.root.location=(mix(s*3.4,x,k),y,.10*abs(sin(w)) if k<1 else .05*abs(sin(w*.6)));c.root.rotation_euler=(0,0,(1-k)*-s*1.2-s*.25*k)
            arm=dict(le=.3,re=.3,brow=.3,look=(-s*.7,0));up=(2.05,.20);ot=(2.6,-.35+.2*sin(t*12+i));c.pose(la=ot if s>0 else up,ra=up if s>0 else ot,**arm);c.idle(1.);c.mouth('open' if (int(t*7)+i)%3 else 'grin')
            on=k>=1 and (t*3.1+i*.37)%1<.10;fl+=on;F[i].location=(x+s*.12,y-.62,1.66) if on else (0,0,-9)
        LF.data.energy=1+160*min(fl,2);titles(H,t);camh(mix(mix((0,-1.3,1.2),(0,-1.5,1.25),ease(t/.9)),(0,-3.1,1.7),sm(.85,1.25,t)),mix((0,1.1,1.28),(0,1.5,1.42),sm(.85,1.25,t)),29,t,.010+.05*math.exp(-abs(t-.95)*7))
    return u
# ================================================================ ROUND 3: Miss Universe
def h_miss():
    W_((.03,.015,.06),.7);floor((.16,.06,.22),.15);cu=mat('crt2',(.34,.03,.20),.9,noise=10);[cyl((-3.2+.32*i,3.4,2.2),.18,5.,cu,None,v=14) for i in range(21)];bb=NEO('k',(1,.80,.40),5.);[sph((1.55*cos(a),3.0,1.35+1.55*sin(a)),(.055,)*3,bb,None,seg=8) for a in[pi*i/18 for i in range(19)]];[cyl((d*.64,1.35,.12),.52,.24,mat('pds',(.80,.62,.28),.3,.5),None,bev=.03,v=44) for d in(-1,1)];a=phl((-.64,1.35,.24),.12,'flat',.80);b=idn((.64,1.35,.24),-.12,'grin',.80)
    a.hat=[o for o in a.head.children if o.type=='EMPTY' and abs(o.location.z-.60)<.01] if False else None;CR=[]
    for i in range(4): e=emp((0,0,1.07+.20*i),a.head);e.scale=(1.25-.10*i,)*3;crown(e);CR.append(e)
    for c,m in((a,mat('ssh',(.95,.92,.85),.6)),(b,mat('ssh',(.95,.92,.85),.6))): [cap((-.20+.05*i,-.27-.02*sin(pi*i/8),1.06-.055*i),(-.15+.05*i,-.27-.02*sin(pi*(i+1)/8),1.005-.055*i),.040,m,c.body) for i in range(8)]
    S1=sweat(b);J=conf(60);light((-2.4,-2.8,3.6),(0,1.2,1.3),460,.6,(1,.86,.72));light((2.4,-2.6,3.0),(0,1.2,1.3),330,.6,(.85,.70,1));light((0,1.,5),(0,1.4,1),260,.4,(1,.9,.8));H=hud(('ROUND 3: MISS UNIVERSE',.180,Y_(2.3),.05,1.34),('INDONESIA?',.33,IDT(),1.40,2.14),('ZERO CROWNS',.29,WE(2.),2.20,3.02),('PHILIPPINES?',.29,PHT(),3.08,3.74),('FOUR!!',.56,Y_(2.4),3.80,4.38),('2 : 1',.62,WE(2.3),4.44,99),y=.93)
    def u(p,t):
        o=t>3.80;q=t-3.80;J(t,o)
        for i,e in enumerate(CR): k=ease((t-3.66-.13*i)/.13);hid(e,k<=0);e.location.z=1.07+.20*i+1.1*(1-k)
        (fists(a,t,0,1) if t<1.36 else a.pose(la=(.4,.1),ra=(1.9,-.10),le=.3,re=1.6,brow=.3,lid=.4,look=(.5,.2)) if t<3.05 else a.pose(la=(.9,.9),ra=(.9,.9),le=.9,re=.9,brow=.2,look=(0,.7)) if not o else a.pose(la=(2.5,-.35+.2*sin(t*12)),ra=(1.1,.75),le=.3,re=1.7,brow=.3));a.idle(1.);a.mouth('open' if o else 'smirk');a.root.location.z=.24+.05*abs(sin(q*9))*o;a.root.rotation_euler=(0,0,.12+.25*sin(t*6)*o)
        (b.pose(la=(.3,.1),ra=(2.5,-.30+.25*sin(t*13)),le=.2,re=.3,brow=.3) if t<2.16 else b.pose(la=(.25,.1),ra=(.25,.1),le=.2,re=.2,brow=.98,look=(0,.9) if t<3.05 else (-.9,.4),head=(-.12,0,0) if t<3.05 else (0,0,0)));b.idle(1.);b.mouth('grin' if t<2.16 else 'flat' if not o else 'open');drip(S1,t if t>2.2 else -9)
        titles(H,t);z=sm(1.3,1.5,t)*(1-sm(3.0,3.2,t));w=sm(3.0,3.2,t);camh(mix(mix(mix((1.3,-2.0,.9),(0,-3.1,1.55),ease(t/1.2)),(.40,-1.6,1.60),z),(-.10,-3.15,1.65),w),mix(mix((0,1.3,1.45),(.56,1.35,1.58),z),(0,1.35,1.66),w),30,t,.009+.08*math.exp(-abs(q)*7)*o)
    return u
# ================================================================ PARTNERS
def i_usa():
    wall2((.03,.10,.42),(.42,.03,.06),'u');a=phl((-.74,.9,0),.2,'grin',.86);b=am((.72,.9,0),-.2,'grin',.86);b.gl=shades(b.head,True);handset(a,-1,False);handset(b,1,False);J=conf(30,8);H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,1.12),('CALL AMERICA!',.285,WE(2.),1.18,99),y=.90)
    def u(p,t):
        o=t>1.92;J(t,o);a.pose(la=(2.2,-.1),le=1.7,ra=(.9,0) if not o else (2.85,-.12),re=.6 if not o else .1,brow=.25,look=(.9,.1));b.pose(ra=(2.2,-.1),re=1.7,la=(.3,.1) if not o else (2.5,-.30+.25*sin(t*16)),le=.3,brow=.25,look=(-.9,.1))
        for c,s in((a,1),(b,-1)): c.root.rotation_euler=(0,0,s*.35*(not o));c.root.location.z=.14*abs(sin(t*9))*o;c.idle(1.);c.mouth('open' if o or (c is a and t>1.1 and sin(t*15)>-.2) else 'grin')
        titles(H,t);camh(mix((1.2,-1.8,1.3),(0,-2.75,1.6),ease(t/1.)),(0,.9,1.42),30,t,.008)
    return u
def i_boss():
    """the boss sits with the back to us, then the chair turns"""
    W_((.05,.04,.05),.7,(.16,.11,.08));floor((.12,.06,.04),.35);box((0,3.6,2),(12,.1,8),mat('ofw',(.20,.10,.06),.8,noise=6),None,bev=0);box((.25,3.5,2.05),(2.2,.06,1.5),mat('ofn',(.55,.34,.10),.5),None,bev=.02);box((.25,3.46,2.05),(2.04,.04,1.34),mat('ofg',(.05,.10,.24),.4,emit=.7),None,bev=0);r=random.Random(3);[box((-.65+.16*i,3.43,1.45+.5*r.random()*.9),(.12,.02,.20+.9*r.random()*.6),mat('ofb',(1,.75,.35),.5,emit=1.4),None,bev=0) for i in range(12)]
    wd=mat('dsk9',(.28,.12,.05),.35,noise=6);box((.40,1.25,.40),(1.6,.60,.80),wd,None,bev=.03);box((.40,.93,.46),(.60,.03,.20),G(),None,bev=.01);text('THE BOSS',(.40,.905,.425),.115,INK(),None,ext=.002);ch=emp((.40,2.05,0));lt=mat('lth',(.20,.03,.03),.45);box((0,.36,1.02),(.98,.18,1.75),lt,ch,bev=.09);box((0,0,.48),(.90,.75,.20),lt,ch,bev=.07);[box((d*.48,0,.74),(.13,.66,.12),lt,ch,bev=.04) for d in(-1,1)];cyl((0,0,.22),.07,.42,STEEL(),ch);c=phl((0,.02,.12),0,'grin',.94);c.root.parent=ch;c.gl=shades(c.head,True);ph=emp((-.10,1.15,.84));box((0,0,.04),(.34,.24,.10),RED(),ph,bev=.03);cap((-.13,0,.14),(.13,0,.14),.035,RED(),ph);[sph((d*.15,0,.13),(.055,.06,.05),RED(),ph,seg=12) for d in(-1,1)]
    a=idn((-.86,.55,0),.25,'grin',.86);handset(a,-1,False);S1=sweat(a);light((-2.4,-2.8,3.5),(0,1.2,1.2),420,.6,(1,.84,.66));light((2.6,-2.4,2.8),(.2,1.4,1.2),300,.6,(.72,.80,1));light((.4,1.0,4.2),(.4,2,1.2),170,.4,(1,.85,.62));H=hud(('INDONESIA CALLS...',.225,IDT(),.05,.94),('THE BOSS',.40,Y_(2.3),1.0,1.56),('OF SOUTHEAST ASIA',.220,Y_(2.3),1.60,2.68),('LAST YEAR...',.33,WE(2.),2.82,3.96),('THE PHILIPPINES!!',.225,PHT(),4.04,4.88),('AWKWARD...',.34,RDG(),4.96,99),y=.91)
    def u(p,t):
        o=t>4.0;q=t-4.0;ch.rotation_euler=(0,0,pi*(1-ease((t-3.74)/.34)));ph.rotation_euler=(0,.10*sin(t*50)*(t<3.6),0);ph.location.z=.84+.03*abs(sin(t*24))*(t<3.6)
        (c.pose(la=(1.1,-.5),ra=(1.1,-.5),le=1.0,re=1.0,brow=-.2) if t<4.5 else c.pose(la=(.9,.1),ra=(2.5,-.30+.25*sin(t*13)),le=.9,re=.3,brow=.3));c.idle(1.);c.mouth('grin')
        if not o: a.pose(la=(2.2,-.1),le=1.7,ra=(.9+.2*sin(t*6),.1),re=.7,brow=.25,look=(.7,.1));a.root.rotation_euler=(0,0,.45)
        elif t<4.95: a.pose(la=(2.2,-.1),le=1.7,ra=(2.5,.35),re=.15,brow=.98,look=(.9,0));a.root.rotation_euler=(0,0,.55)
        else: a.pose(la=(2.2,-.1),le=1.7,ra=(.3,.1),re=.2,brow=.9,lid=.2,look=(0,0),head=(0,0,.05*sin(t*3)));a.root.rotation_euler=(0,0,-.05)
        a.root.location.z=.10*math.exp(-max(0,q)*4)*abs(sin(q*14))*o;a.idle(1.);a.mouth(('open' if sin(t*15)>-.2 else 'grin') if not o else 'open' if t<4.95 else 'flat');drip(S1,t if o else -9)
        titles(H,t);z=sm(3.5,3.95,t);w=sm(4.90,5.05,t);camh(mix(mix(mix((-1.3,-1.9,1.3),(-.05,-2.9,1.6),ease(t/1.3)),(.18,-1.9,1.55),z),(-.72,-1.55,1.50),w),mix(mix(mix((-.4,1.2,1.3),(-.05,1.3,1.42),ease(t/1.3)),(.14,1.8,1.45),z),(-.70,.6,1.42),w),29,t,.008+.08*math.exp(-abs(q)*7)*o)
    return u
# ================================================================ 1996 (quiet): a table, two sides, and a friend in the middle
def j_96():
    W_((.05,.05,.09),.8,(.18,.14,.18));floor((.12,.10,.11),.6);box((0,3.2,2),(12,.1,8),mat('pcw',(.17,.16,.22),.9),None,bev=0);box((0,3.12,2.0),(1.7,.05,1.35),mat('pcn',(.30,.22,.16),.6),None,bev=.02);box((0,3.09,2.0),(1.56,.04,1.21),mat('pcs',(1,.62,.34),.5,emit=.9),None,bev=0);[box((x,3.05,2.0),(w,.03,h),mat('pcn',(.30,.22,.16),.6),None,bev=0) for x,w,h in((0,.05,1.25),)];wd=mat('pct',(.30,.17,.09),.45,noise=7);box((0,.95,.74),(2.3,.62,.08),wd,None,bev=.02);box((0,1.05,.38),(2.1,.05,.66),wd,None,bev=.01);PP=box((0,.84,.79),(.46,.34,.012),PAP(),None,bev=0);[cap((-.16,.94-.06*i,.80),(.16,.94-.06*i,.80),.005,INK(),None) for i in range(4)];PN=emp((.30,.80,.80));cap((0,0,0),(.05,.10,.01),.014,INK(),PN)
    a=nat('md1',(-.66,1.45,0),.55,'flat',.92);b=nat('md2',(.66,1.45,0),-.55,'flat',.92);c=idn((0,1.95,0),0,'flat',.96);L=light((0,.4,3.2),(0,1.2,1),1,.9,(1,.74,.44));light((-2.4,-2.8,3.4),(0,1.2,1),230,.9,(.70,.76,1));light((2.4,-2.6,2.8),(0,1.2,1),170,.9,(1,.84,.70))
    H=hud(('1996',.50,WE(1.6),1.05,2.0),('A WAR AT HOME',.27,WE(1.6),2.12,3.36),('OVER 20 YEARS',.28,WE(1.6),3.46,4.56),('WHO HELPED?',.31,WE(1.6),4.80,5.46),('A PEACE DEAL',.30,WE(1.6),5.52,6.14),('INDONESIA',.37,WE(1.6),6.20,99),y=.90)
    def u(p,t):
        g=ease((t-5.3)/.7);h=ease((t-6.1)/.5)
        for q,d in((a,1),(b,-1)): up=(mix(.25,1.28,g),mix(.10,-.52,g));dn=(.25,.10);q.pose(la=dn if d>0 else up,ra=up if d>0 else dn,le=.25,re=.25,brow=.35,lid=.2,look=(mix(-d*.3,d*.7,g),mix(-.5,0,g)),head=(mix(.14,0,g),0,mix(-d*.25,0,g)));q.root.location.x=-d*mix(.72,.60,g);q.root.rotation_euler=(0,0,d*.62);q.idle(t*.3);q.mouth('flat' if t<6.3 else 'smirk')
        c.pose(la=(mix(.1,.95,h),mix(.05,.75,h)),ra=(mix(.1,.95,h),mix(.05,.75,h)),le=.3,re=.3,brow=.25,lid=.1);c.idle(t*.3);c.mouth('flat' if t<6.3 else 'smirk');L.data.energy=20+230*g;titles(H,t);k=sm(0,7.,t);camh(mix((.6,-3.0,1.75),(0,-1.9,1.55),k),mix((0,1.3,1.35),(0,1.3,1.42),k),29,t,.002)
    return u
# ================================================================ the open last round
def adobo(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,0),(.18,.01),(.32,.09),(.40,.21),(.41,.23),(.37,.22),(.30,.16),(.01,.15)],mat('abw',(.88,.90,.93),.3),e,44);tor((0,0,.215),.395,.016,mat('abl',(.03,.12,.50),.35),e);cyl((0,0,.165),.335,.03,mat('abs',(.16,.055,.012),.12),e,v=40);m=mat('abc',(.42,.15,.035),.28,noise=8);lf=mat('bay',(.10,.17,.04),.6);bo=mat('bne',(.92,.86,.74),.5)
    for i,(x,y,a) in enumerate(((-.14,-.08,.5),(.13,-.10,-.4),(0,.10,1.4),(-.02,-.14,2.6))): q=emp((x,y,.25+.03*(i==2)),e,(.15,0,a));sph((0,0,0),(.135,.095,.085),m,q,seg=20);cap((.10,0,0),(.24,0,.03),.024,bo,q);sph((.255,0,.035),(.034,)*3,bo,q,seg=10)
    [sph((x,y,.30),(.085,.030,.008),lf,e,(.2,.1,a),seg=12) for x,y,a in((-.05,-.04,.4),(.10,.05,-.9))];r=random.Random(2);[sph((.25*r.uniform(-1,1),.25*r.uniform(-1,1),.30),(.013,)*3,INK(),e,seg=6) for _ in range(9)];return e
def rendang(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.01,0),(.22,0),(.42,.06),(.43,.075),(.22,.03),(.01,.03)],mat('rpl',(.20,.10,.05),.4,noise=8),e,44);lf=mat('bnl',(.06,.30,.05),.45);[sph((0,0,.055),(.40,.15,.010),lf,e,(0,0,a),seg=24) for a in(.3,1.5,2.5)];m=mat('rnm',(.15,.045,.015),.55,noise=26);r=random.Random(6)
    for i in range(15): a=r.random()*6.28;d=.23*r.random()**.5*(1 if i<10 else .5);q=emp((d*cos(a),d*sin(a),.13+(.10 if i>=10 else 0)),e,(r.random(),r.random(),a));box((0,0,0),(.15,.12,.10),m,q,bev=.035)
    rd=mat('chl',(.85,.03,.02),.25);[tube([(x,y,.28),(x+.07*cos(a),y+.07*sin(a),.31),(x+.16*cos(a),y+.16*sin(a),.28)],.016,rd,e) for x,y,a in((-.06,-.10,.3),(.05,-.02,-.8))];return e
def l_last():
    W_((.02,.02,.05),.6);floor((.07,.07,.12),.2);[box((-2.4+.5*i,3.6,1.9),(.08,.05,3.4),NEO('lb',(.15,.45,1),2.4),None,bev=.02) for i in range(5)];[box((.4+.5*i,3.6,1.9),(.08,.05,3.4),NEO('lr',(1,.12,.10),2.4),None,bev=.02) for i in range(5)];a=phl((-.72,1.25,0),.2,'grin',.92);b=idn((.72,1.25,0),-.2,'grin',.92);box((0,.35,.36),(2.5,.7,.72),mat('dsk_',(.10,.14,.30),.4),None,bev=.05);P1=adobo(None,1.05);P2=rendang(None,1.0);S_=smoke(16,(.95,.95,.95),.35)
    light((-2.2,-2.4,3.2),(-.5,.9,1.3),360,.5,(.9,.95,1));light((2.2,-2.4,3.2),(.5,.9,1.3),360,.5,(1,.88,.78));light((0,-3,2.6),(0,.9,1.2),280,.6,(1,.95,.9));H=hud(('THE LAST ROUND!',.265,Y_(2.3),.08,1.08),('ADOBO...',.42,PHT(),1.14,1.86),('OR RENDANG?!',.30,IDT(),1.94,99),y=.91)
    def u(p,t):
        j=ease((t-.10)/.3);o1=1.10<t<1.88;o2=t>1.92;P1.location=(-.52,.20,.73+1.2*(1-j)+.12*abs(sin(t*9))*o1);P2.location=(.52,.20,.73+1.2*(1-j)+.12*abs(sin(t*9))*o2);P1.rotation_euler=(.34,0,t*.6);P2.rotation_euler=(.42,0,.15*sin(t*3))
        for i,(c,d) in enumerate(((a,1),(b,-1))): on=(o1,o2)[i];(fists(c,t,i,d) if not on else yes(c));c.idle(1.);c.root.location.z=.07*abs(sin(t*9+i));c.mouth('open' if on else 'grin')
        for i,f in enumerate(S_): v=(t*.8+i*.137)%1;s=-1 if i%2 else 1;f.location=(s*.52+.16*sin(i*2+t*3),.10,1.02+.30*v);f.scale=(.010+.018*v,)*3
        titles(H,t);camh(mix((0,-1.0,1.25),(0,-2.9,1.75),ease(t/1.)),mix((0,.4,.85),(0,1.0,1.36),ease(t/1.)),30,t,.009+.05*math.exp(-abs(t-1.96)*7))
    return u
def m_end(): return D.end(-1,.05,.90,1.74)
CUTS=[(0,a_ring,'cut'),(1.38,a_city,'whip'),(3.03,a_tv,'cut'),(4.91,a_pac,'whip'),(6.98,b_vs,'whip'),(8.09,b_who,'cut'),(8.82,c_sold,'whip'),(15.72,d_sub,'whip'),(18.34,e_zero,'cut'),(23.20,f_kara,'whip'),(25.94,f_bed,'cut'),(28.58,g_ghost,'whip'),(31.27,g_vil,'cut'),(35.35,g_see,'cut'),(38.13,h_miss,'whip'),(43.74,i_usa,'whip'),(46.44,i_boss,'whip'),(52.80,j_96,'black'),(59.90,k_fl,'cut'),(61.48,l_last,'whip'),(64.24,m_end,'whip')]
END=67.6
