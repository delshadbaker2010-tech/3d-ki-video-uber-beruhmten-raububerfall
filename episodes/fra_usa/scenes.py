"""France vs. USA, a friendly debate on the 3D flag map: the freedom fries of 2003, soldiers, carriers, the Statue of Liberty asked back in 2025, the World Cup of 2026, the French fleet of 1781, Britain and Canada on the phone, burger or croissant as the open last round. Generic figures, no logos, no real faces. The quiet part: the American graves in Normandy and the flowers of French families."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;k_fl=_sk.k_fl;_ae=_load('arg_eng','arg_eng/scenes.py');_ug=_load('usa_gbr','usa_gbr/scenes.py');usa_=_ug.usa_;carrier=_ug.carrier;gbr=_load('duel','duel.py').gbr;fries=_load('ned_bel','ned_bel/scenes.py').fries;_et=_load('egy_tur','egy_tur/scenes.py');sailship=_et.sailship;_fs=_load('fin_swe','fin_swe/scenes.py');rowboat=_load('aus_gbr','aus_gbr/scenes.py').rowboat;stick=_fs.stick;scase=_fs.scase
INK=lambda:mat('ink_',(.010,.010,.013),.95);UST=lambda:mat('ust',(.35,.62,1),.4,emit=2.3);FRT=lambda:mat('frt2',(1,.42,.40),.4,emit=2.2);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));FRY=lambda:mat('fry',(1,.66,.16),.5)
def can(loc,rz=0,mood='smirk',k=1.): return nat('can',loc,rz,mood,k)
A_=dict(n='France',t='FRANCE',h=.46,flag=('fr',{'panel':1}),f=fra,at=(2.4,47.2),view=(2.2,46.0,4.5,.76,-.05),num=(-4.4,44.9),col=FRT,pc='b',tk=(.18,.24,.30),k=.50,win=2.5)
B_=dict(n='United States of America',t='USA',h=.58,flag=('us',{'panel':1}),f=usa_,at=(-94,40.0),view=(-95,39.5,13.6,.84,-.04),num=(-97,23.5),col=UST,pc='b',tk=(.30,.27,.17),k=1.30,win=5.6)
D=Duel(A_,B_,(-134,14,16,63),.28,48.,((-113,44,.5),(-110,41,.5),(-107,38.5,.55),(-119,37.5,.45)))
# ================================================================ pieces
def eyes_(p,y,z,dx,r):
    """simple cartoon eyes; returns the pupils and the brows"""
    P=[];B=[];k=mat('bwx',(.03,.10,.08),.7)
    for d in(-1,1): sph((d*dx,y,z),(r,r*.55,r*1.15),WHT(),p,seg=20);q=emp((d*dx,y-r*.50,z),p);sph((0,0,0),(r*.45,r*.20,r*.55),BLK(),q,seg=14);P.append(q);b=emp((d*dx,y-r*.45,z+r*1.5),p);cap((-r*.9,0,0),(r*.9,0,0),r*.17,k,b);B.append(b)
    return P,B
class Lady:
    """a generic big green statue with crown and torch, cartoon eyes"""
    def __init__(s,p=None,k=1.):
        s.e=e=emp((0,0,0),p);e.scale=(k,)*3;g=mat('cop',(.16,.50,.40),.65,noise=10);g2=mat('cop2',(.10,.38,.30),.7);st=mat('pds',(.52,.47,.40),.9,noise=10);box((0,0,.20),(1.15,1.15,.40),st,e,bev=.03);box((0,0,.50),(.86,.86,.24),st,e,bev=.03);s.b=b=emp((0,0,.62),e);o=lathe([(.01,0),(.42,0),(.40,.25),(.31,.85),(.29,1.15),(.25,1.35),(.10,1.48),(.01,1.5)],g,b,40)
        for i in range(13): a=i*2*pi/13;cap((.405*cos(a),.405*sin(a),.03),(.285*cos(a+.35),.285*sin(a+.35),1.02),.030,g2,b)
        tube([(-.27,-.10,1.30),(-.10,-.30,1.02),(.16,-.32,.72),(.33,-.14,.50)],.055,g2,b);s.h=H=emp((0,-.02,1.66),b);sph((0,0,0),(.235,.225,.265),g,H,seg=32);sph((0,.05,.03),(.25,.23,.25),g2,H,seg=28);tor((0,.0,.13),.235,.040,g,H)
        for i in range(7): a=pi*i/6;cyl((.33*cos(a),.01,.17+.28*sin(a)),.030,.30,g,H,(0,pi/2-a,0),r2=.004,v=8)
        s.P,s.B=eyes_(H,-.185,.02,.095,.066);cyl((0,-.235,-.06),.020,.06,g,H,(pi/2,0,0),r2=.012);s.m=emp((0,-.205,-.145),H);sph((0,0,0),(.055,.03,.02),mat('mth',(.03,.05,.05),.9),s.m,seg=18)
        s.ar=A=emp((-.24,0,1.34),b);cap((0,0,0),(-.10,0,.42),.072,g,A);cap((-.10,0,.42),(-.07,-.03,.80),.055,g,A);sph((-.07,-.03,.83),.075,g,A,seg=16);cyl((-.07,-.03,.98),.045,.26,mat('gld',(1,.66,.12),.3,.7),A,r2=.11);s.f=emp((-.07,-.03,1.18),A);sph((0,0,0),(.085,.085,.15),mat('flm',(1,.50,.06),.5,emit=5.),s.f,seg=18)
        s.al=A=emp((.25,0,1.28),b);cap((0,0,0),(.13,-.06,-.30),.072,g,A);cap((.13,-.06,-.30),(.04,-.24,-.36),.055,g,A);q=emp((.06,-.27,-.26),A);box((0,0,0),(.24,.06,.34),g2,q,bev=.015,rot=(-.2,0,.15))
    def face(s,t,shock=0.,look=(0,0),op=.02):
        for q in s.P: q.location.x=(-.095 if q.location.x<0 else .095)+.022*look[0];q.location.z=.02+.022*look[1];q.scale=(1-.35*shock,)*3
        for q,d in zip(s.B,(-1,1)): q.location.z=.12+.05*shock;q.rotation_euler=(0,d*(.12+.28*shock),0)
        s.m.scale=(1,1,max(.5,op/.02));s.f.scale=(1+.08*sin(t*17),1,1+.15*sin(t*23))
def burger(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;b=mat('bun',(.66,.30,.07),.5);cyl((0,0,.05),.29,.10,b,e,bev=.04);cyl((0,0,.135),.31,.075,mat('pat',(.13,.045,.02),.9,noise=30),e,bev=.03);box((0,0,.185),(.47,.47,.02),mat('chz',(1,.52,.03),.4),e,bev=.005,rot=(0,0,.6));cyl((0,0,.21),.30,.035,mat('tom',(.75,.04,.03),.35),e,bev=.012);[sph((.27*cos(a),.27*sin(a),.235),(.085,.085,.022),mat('sal',(.16,.55,.05),.6),e,seg=10) for a in[i*2*pi/11 for i in range(11)]]
    lathe([(.30*cos(i*pi/20)+.001,.245+.22*sin(i*pi/20)) for i in range(11)],b,e,40);r=random.Random(3);[sph((.27*cos(w)*cos(a),.27*cos(w)*sin(a),.25+.215*sin(w)),(.018,.012,.009),mat('ses',(.95,.84,.60),.6),e,rot=(0,pi/2-w,a),seg=8) for w,a in[(r.uniform(.5,1.5),r.random()*6.28) for _ in range(34)]];return e
def croissant(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;c=mat('crs',(.62,.28,.06),.42,noise=8);d=mat('crd',(.36,.13,.025),.5);n=13
    for i in range(n): u=-1+2*i/(n-1);a=pi/2+u*1.35;r=.155*(1-.72*abs(u)**1.6);x,y=.27*cos(a),.27*sin(a)-.10;tor_=sph((x,y,.13*(1-.35*abs(u))),(r,r*.62,r*.95),c if i%2==0 else d,e,rot=(0,0,a+pi/2),seg=18)
    return e
def signb(p,a,b):
    """a hanging board with two sides"""
    e=emp((0,0,0),p);box((0,0,0),(2.5,.09,1.0),mat('sgb',(.05,.10,.30),.5),e,bev=.03);box((0,0,0),(2.58,.07,1.08),mat('sgw',(.92,.88,.78),.5),e,bev=.03)
    for (q1,q2),s in((a,-1),(b,1)):
        for q,z in((q1,.09),(q2,-.36)): o=text(q,(0,s*.055,z),.37,(Y_(1.6) if s<0 else RDG()),e,ext=.01);o.rotation_euler=(pi/2,0,0 if s<0 else pi)
    return e
# ================================================================ HOOK: freedom fries
def a_fry():
    W_((.10,.05,.03),.9,(.50,.30,.16));floor((.16,.06,.04),.35);box((0,3.4,2),(12,.1,8),mat('dnw',(.42,.10,.07),.8),None,bev=0);[box((-3.6+.6*i,3.33,1.0),(.28,.02,2.0),mat('dns',(.80,.72,.58),.8),None,bev=0) for i in range(13)];box((0,.55,.36),(3.0,.9,.72),mat('ctr',(.50,.06,.05),.3),None,bev=.05);box((0,.55,.74),(3.1,1.0,.05),mat('ctt',(.82,.80,.76),.2),None,bev=.02)
    light((-2.4,-3,3.6),(0,1,1.4),520,.6,(1,.88,.72));light((2.6,-2.6,2.8),(0,1,1.4),300,.6,(.8,.86,1));light((0,1.0,4.2),(0,2.6,2.2),260,.8,(1,.9,.75));a=usa_((0,1.5,.15),0,'flat',.98);f=fra((1.02,1.55,.15),-.35,'flat',.90);S1=sweat(f);B=signb(None,('FRENCH','FRIES'),('FREEDOM','FRIES'));[cap((d*1.0,2.5,3.0),(d*1.0,2.5,4.6),.015,BLK()) for d in(-1,1)]
    Fb=[fries(None,.80) for _ in range(3)];r=random.Random(8);G=[(box((0,0,-9),(.055,.055,.38),FRY(),None,bev=.008),r.uniform(-1,1),r.random(),r.random(),r.random()) for _ in range(80)];PF=puffs_()
    H=hud(('SO MAD...',.42,RDG(),.05,1.18),('AT FRANCE!',.38,RDG(),1.24,2.50),('100% REAL',.34,Y_(2.3),5.60,99),y=.96)
    def u(p,t):
        q=t-.42;b=q>0;s2=t-4.02;y=ease((t-2.55)/.30);B.location=(0,2.5,mix(4.9,2.98,y)+.05*math.exp(-max(0,t-2.85)*5)*sin(max(0,t-2.85)*22));B.rotation_euler=(pi*5*ease(s2/.62)+.0,0,0) if 0 else (0,0,pi*5*ease(s2/.62))
        m=t<2.6;a.root.location=(-.28 if t>2.6 else 0,1.5,.15+(.35*math.exp(-abs(q)*6)))
        if m: w=1. if t<.42 else .5+.5*sin(t*15);a.pose(la=(mix(.9,2.7,w if t<.42 else w*.6),.15),ra=(mix(.9,2.7,w if t<.42 else w*.6),.15),le=.5,re=.5,brow=-1.,lid=.12,look=(0,-.1),head=(.06,0,.10*sin(t*21)*b))
        elif t<5.5: a.pose(la=(.5,.2),ra=(2.5,.35) if t<4.9 else (.95,-.55),le=.3,re=.2 if t<4.9 else 1.7,brow=-.6,lid=.3,look=(.2,.5))
        else: cross_(a,look=(.9,0))
        a.idle(1.);a.mouth('open' if m or (4.0<t<5.2) else 'smirk')
        k=ease((t-5.55)/.22);f.root.location=(mix(3.2,.92,k),1.55,.15+.05*abs(sin(t*12))*(t<6));f.root.rotation_euler=(0,0,-.35);o=t>6.0;f.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.98,look=(-.2,.6));f.idle(1.);f.mouth('open');drip(S1,t)
        for i,o in enumerate(Fb): x=(-.95,0,.95)[i];v=max(0,q);o.location=(x+(x*.5-.1*(i==1))*min(v,.6),.40-.3*min(v,.4),.765+.0) if not b else (x*(1+1.2*v),.4-1.5*v,max(-9,.77+2.6*v-5.5*v*v)) if v<1.4 else (0,0,-9);o.rotation_euler=(v*7,v*5*(i-1),0)
        for o,x,c,d,e in G:
            v=q-.06*e
            if 0<v<1.7: o.location=(x*(.4+2.0*v),.5-(.6+1.9*c)*v,.9+(2.2+1.9*d)*v-3.1*v*v);o.rotation_euler=(v*9*(e+.3),v*7*c+e*3,v*5)
            else: o.location=(0,0,-9)
        for i,o in enumerate(PF): h=(t*1.5+i/len(PF))%1;d=1 if i%2 else -1;o.location=(a.root.location.x+d*(.42+.55*h),1.5,1.78+.12*h) if m else (0,0,-9);o.scale=(.04+.10*h,)*3
        titles(H,t);z=sm(2.5,2.85,t);w=sm(5.45,5.75,t);camh(mix(mix(mix((0,-.35,1.55),(0,-2.35,1.55),ease((t-.35)/.5)),(0,-3.0,1.5),z),(.25,-2.3,1.55),w),mix(mix((0,1.5,1.60),(0,1.9,1.98),z),(.36,1.5,1.74),w),30,t,.010+.12*math.exp(-abs(q)*6)*b+.07*math.exp(-abs(t-2.85)*9)+.08*math.exp(-abs(s2-.5)*8))
    return u
def puffs_(n=10): return smoke(n,(.95,.95,.96),.55)
def b_vs(): return D.vs(.10,.62,.46)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.08,1.40),[dict(i=0,t=0,tt=[('FRANCE',.46,FRT(),1.46,1.92),('200,000',.44,WE(2.),1.98,2.94)],kind='pawn',n=10,d=.34,ps=.56,ts=1.9,dt=.06),dict(i=1,t=3.06,tt=[('USA',.58,UST(),3.02,3.68),('1.3 MILLION!!',.34,WE(2.2),3.74,5.46)],kind='pawn',n=64,d=.46,ps=.95,ts=3.4,dt=.022)],(5.53,'1 : 0 USA',.42,1))
def d_car():
    def ex(M,F):
        Q=((-121.5,31.0),(-119.0,26.5),(-115.5,22.0),(-110.0,18.0),(-91.0,25.8),(-76,27.5),(-73.0,32.5),(-67.5,36.5),(-62.5,40.0),(-84.5,21.0),(-97,20.0));S_=[(carrier(None,.135,(.50,.55,.62),True,False),M.P(-5.2,45.4,-.02),2.1,.35)]
        for i,(lo,la) in enumerate(Q): S_.append((carrier(None,.24,(.50,.55,.62),i%3==0,False),M.P(lo,la,-.02),3.75+.045*i,-1.25 if lo<-110 else 1.05 if lo>-80 else .2))
        def X(t,v):
            for i,(e,w,t0,rz) in enumerate(S_): a=ease((t-t0)/.3);e.location=w+Vector((0,0,-.6+.6*a+.02*sin(t*3+i)));e.rotation_euler=(.2*(1-a),0,rz);hid(e,t<t0)
            if 2.6<t<3.2: F[0].pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.95,look=(0,.2));F[0].mouth('flat')
            return v
        return X
    return D.count(('ROUND 2: CARRIERS',.24,Y_(2.3),.10,1.68),[dict(i=0,t=0,tt=[('FRANCE',.46,FRT(),1.74,2.10),('1',.80,WE(2.),2.15,2.60),('JUST 1...',.38,WE(1.6),2.66,3.28)]),dict(i=1,t=3.44,tt=[('USA',.58,UST(),3.46,3.98),('11 !!',.66,WE(2.2),4.05,4.68)])],(4.72,'2 : 0',.60,1),ex)
def d_cook():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));w=Sea(cy=9,w=40,d=40,amp=.06);sun_l();bt=emp((0,.9,0));o=rowboat(bt,.62,0);o.rotation_euler=(0,0,pi/2);f=fra((0,0,0),0,'flat',.84);f.root.parent=bt;S1=sweat(f);bg=emp((0,-.05,-.52),f.arm[1]);cap((0,0,.28),(0,0,-.55),.065,mat('bgt',(.72,.40,.12),.6,noise=10),bg);C=[carrier(None,.62,(.46,.51,.58),True,False) for _ in range(3)];H=hud(('FRANCE IS...',.34,INK(),.05,.78),('SO COOKED!!',.33,RDK(),.84,99),y=.91)
    def u(p,t):
        w.set(t);bt.location=(0,.9,.05+.05*sin(t*4));bt.rotation_euler=(.05*sin(t*3.1),.10*sin(t*2.7),0)
        for i,e in enumerate(C): x,y=((-1.75,7.4),(1.8,7.8),(0,10.6))[i];e.location=(x,y-.9*t,.0);e.rotation_euler=(0,0,-pi/2+(.35,-.35,0)[i])
        o=t>.85;f.root.location=(0,0,.10);f.pose(la=(.6,.3) if not o else (2.4,.3),ra=(2.3+.3*sin(t*(9 if not o else 24)),.25),le=.3,re=.1,brow=-.5 if not o else .98,look=(.1,.1) if not o else (.4*sin(t*11),.7));f.idle(1.);f.root.rotation_euler=(0,0,.06*sin(t*34)*o);f.mouth('flat' if not o else 'open');drip(S1,t if o else -9);titles(H,t);camh(mix((.8,-1.3,1.0),(0,-2.9,1.35),ease(t/1.2)),mix((0,.9,1.35),(0,1.6,1.52),ease(t/1.2)),29,t,.010+.04*o)
    return u
# ================================================================ STRATEGY: the gift goes back
def isle():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));w=Sea(cy=12,w=46,d=40,amp=.05);w.o.location.z=-.20;sun_l();lathe([(.01,-.3),(3.1,-.3),(2.9,.02),(.01,.05)],mat('isg',(.16,.36,.09),.95,noise=10),None,48).location=(0,1.6,0);b=mat('sky0',(.30,.36,.46),.9);[box((x,15,h/2),(wd,.8,h),b,None,bev=.02) for x,wd,h in((-6,1,2.6),(-4.8,.9,3.6),(-3.7,.8,2.2),(-2.7,.7,3.0),(3.1,.8,2.4),(4.2,1,3.9),(5.4,.9,2.8),(6.6,1,3.3))];return w
def e_stat():
    w=isle();L=Lady(None,1.);L.e.location=(0,2.35,.04);f=fra((-.85,.9,.05),.3,'grin',.80);bx=emp((0,2.35,.04));r_=mat('gfx',(.80,.08,.12),.5);y=mat('gfr',(1,.72,.10),.35);SD=[]
    for i in range(4): a=i*pi/2;e=emp((.72*cos(a),.72*sin(a),0),bx);e.rotation_euler=(0,0,a);q=emp((0,0,0),e);box((0,0,.72),(.06,1.48,1.44),r_,q,bev=.01);box((.01,0,.72),(.07,.22,1.45),y,q,bev=0);SD.append(q)
    ld=emp((0,0,1.5),bx);box((0,0,0),(1.58,1.58,.18),r_,ld,bev=.02);box((0,0,.005),(1.6,.24,.19),y,ld,bev=0);box((0,0,.005),(.24,1.6,.19),y,ld,bev=0);[tor((d*.22,0,.24),.17,.055,y,ld,(pi/2,0,0)) for d in(-1,1)];sph((0,0,.17),.09,y,ld,seg=14);J=[sph((0,0,-9),(.05,.012,.05),mat('cf%d'%(i%4),((1,.75,.05),(.9,.1,.15),(.95,.95,.95),(.1,.3,.9))[i%4],.5),None,seg=6) for i in range(44)];rp=[tor((0,0,0),.36,.028,mat('rop',(.62,.46,.22),.9),None),emp((0,0,-9))];cap((0,0,-.5),(0,0,.5),.024,mat('rop',(.62,.46,.22),.9),rp[1])
    H=hud(('FRANCE...',.42,INK(),.10,1.02),('HAS A STRATEGY!',.27,INK(),1.08,1.86),('TAKE BACK...',.35,RDK(),1.92,2.72),('THE GIFT!',.42,RDK(),2.76,3.36),('STATUE OF LIBERTY!!',.215,RDK(),3.56,99),y=.91);r=random.Random(6);U=[(r.random()*6.28,r.uniform(.4,1.6),r.uniform(1.6,3.4),r.random()) for _ in J]
    def u(p,t):
        w.set(t);q=t-3.42;o=q>0;v=max(0,q);k=ease(q/.28);g=q>.95
        for s_ in SD: s_.rotation_euler=(0,1.52*ease(q/.25),0)
        ld.location=(.6*v,.5*v,1.5+5.2*v-4.*v*v) if v<1.9 else (0,0,-9);ld.rotation_euler=(v*5,v*3,0);bx.rotation_euler=(0,.03*sin(t*26)*(1.9<t<3.42),0);hid(L.e,not o);L.e.scale=(1+.10*sin(v*16)*math.exp(-v*4),)*2+((.35+.65*k)*(1+.12*sin(v*16)*math.exp(-v*4)),)
        L.b.rotation_euler=(0,-.13*ease((q-1.0)/.25)*(1+.35*sin(t*19)),0);L.face(t,1. if q>.3 else .2,(-.9 if g else 0,-.3),.02+.05*(q>.3));L.ar.rotation_euler=(0,.25*sin(t*9)*g,0)
        for i,(c,(a,d,h,e)) in enumerate(zip(J,U)): c.location=(d*cos(a)*v*1.2,2.1+d*sin(a)*v*.9,1.5+h*v*1.5-2.4*v*v) if 0<v<1.6 else (0,0,-9);c.rotation_euler=(v*9*e,v*7,a)
        f.root.rotation_euler=(0,0,.30+(.45 if 1.9<t<3.4 else 0)+(1.7*ease((q-.9)/.2)));f.root.location=(-.85-.32*ease((q-.9)/.3)-.05*abs(sin(t*19))*g,.9+.55*ease((q-.9)/.3),.05+.10*abs(sin(t*9))*(t<1.9));(yes(f) if t<1.0 else f.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7+.15*sin(t*22),re=1.7+.15*sin(t*22),brow=-.35,lid=.35,look=(.5,0)) if t<1.95 else f.pose(la=(.5,.1),ra=(1.6,.1),le=.3,re=.1,brow=.2,look=(.8,.1)) if not o else yes(f) if not g else f.pose(la=(1.5,-.05),ra=(1.5,-.05),le=.5+.2*sin(t*19),re=.5+.2*sin(t*19),brow=-.8,lid=.2,lean=-.2));f.idle(1.);f.mouth('open' if t<1.0 or o else 'grin')
        rp[0].location=(-.10,2.35,1.62) if g else (0,0,-9);a=Vector((-.92,1.50,1.02));b_=Vector((-.44,2.3,1.62));rp[1].location=a if 0 else ((a+b_)/2 if g else Vector((0,0,-9)));rp[1].rotation_euler=(b_-a).to_track_quat('Z','Y').to_euler()
        titles(H,t);z=sm(3.3,3.55,t);camh(mix(mix((-2.0,-1.3,.7),(0,-2.7,1.35),ease(t/1.9)),(0,-3.25,1.55),z),mix(mix((-.7,.9,1.25),(0,1.9,1.12),ease(t/1.9)),(0,2.3,1.78),z),30,t,.009+.12*math.exp(-abs(q)*6)*(q>-.05)+.03*g)
    return u
def e_nope():
    w=isle();L=Lady(None,1.);L.e.location=(0,2.35,.04);f=fra((-.88,.85,.05),.35,'flat',.84);a=usa_((.60,1.45,.05),-.1,'flat',.84);mg=emp((0,-.05,-.46),f.arm[1]);cyl((0,-.18,0),.06,.42,mat('mgp',(.92,.90,.86),.4),mg,(pi/2,0,0),r2=.17);tor((0,-.39,0),.17,.018,RED(),mg,(pi/2,0,0))
    H=hud(('A POLITICIAN...',.28,INK(),.10,.90),('REALLY ASKED!',.30,RDK(),.96,1.90),('AMERICA SAID:',.29,INK(),1.95,2.66),('NOPE.',.66,RDK(),2.72,99),y=.91)
    def u(p,t):
        w.set(t);k=ease((t-1.80)/.22);n=t>2.70;q=t-2.7;L.face(t,.5 if not n else 0,(-.9 if t<1.8 else .9*sin(t*4),-.6),.02+.03*(t<1.8));f.root.rotation_euler=(0,0,mix(pi*.70,.30,sm(1.9,2.2,t)));f.pose(la=(.7,.2),ra=(1.55+.1*sin(t*15),-.05),le=.5,re=.35,brow=-.3,look=(.4,.3),head=(-.15,0,0)) if t<1.95 else f.pose(la=(.3,.4),ra=(.4,.3),le=.3,re=.3,brow=.95,lid=.3*n,look=(.8,-.1),head=(.15*n,0,0));f.idle(1.);f.mouth('open' if t<1.9 and sin(t*16)>-.4 else 'flat')
        a.root.location=(mix(3.2,.62,k),1.40,.05);a.root.rotation_euler=(0,0,-.15+.0*t);cross_(a,brow=-.9,lid=.2,look=(-.5*(not n),0),head=(0,0,.38*sin(q*13)*n*math.exp(-max(0,q)*1.2)));a.idle(1.);a.mouth('open' if n and q<.4 else 'flat')
        titles(H,t);z=sm(1.75,2.0,t);y=sm(2.62,2.78,t);camh(mix(mix(mix((-1.9,-1.5,1.0),(-.5,-2.9,1.4),ease(t/1.2)),(.1,-2.9,1.5),z),(.45,-1.75,1.6),y),mix(mix(mix((-.5,1.3,1.5),(-.1,2.1,1.72),ease(t/1.2)),(0,2.1,1.72),z),(.52,1.4,1.52),y),30,t,.008+.09*math.exp(-abs(q)*7)*n)
    return u
# ================================================================ ROUND 3: football
def g_out():
    A=_ae.stad(False,75,6);C=_ae.Crowd(A);_ae.goal_(3.4);a=usa_((0,0,0),0,'flat',.92);S1=sweat(a);sc=scase(None,1.1);b=_ae.ball_(.17);H=hud(('ROUND 3: FOOTBALL',.225,INK(),.05,2.30),('LAST WORLD CUP',.255,INK(),2.38,3.08),('USA: OUT EARLY!',.255,RDK(),3.14,99),y=.91)
    def u(p,t):
        C(t,.12);o=t>2.95;q=t-2.95;h=t%.62/.62
        if not o: a.root.location=(-.15,1.0,.04*abs(sin(t*10)));a.root.rotation_euler=(0,0,0);a.pose(la=(.5,.7),ra=(.5,.7),le=.4,re=.4,brow=.3,look=(.7,.6),head=(-.16*(1-h),0,0));b.location=(.38+.06*sin(t*5),.55,1.25+1.05*4*h*(1-h));sc.location=(0,0,-9)
        else: x=-.25+.62*q;a.root.location=(x,.9,.05*abs(sin(q*13)));a.root.rotation_euler=(0,.07*sin(q*13),.95);a.pose(la=(.35*sin(q*13),.05),ra=(.25,.05),le=.2,re=.1,brow=.98,lid=.3,head=(.25,0,0),look=(0,-.7));sc.location=(x-.44,.72,.10+.05*abs(sin(q*13)));sc.rotation_euler=(0,0,.9);b.location=(-1.0,1.2,.17)
        b.rotation_euler=(t*7*(not o),0,t*3*(not o));a.idle(1.);a.mouth('grin' if not o else 'flat');drip(S1,t if o else -9);titles(H,t);camh(mix((1.3,-1.6,.6),(0,-2.9,1.4),ease(t/1.6)),mix((0,1.,1.55),(.1,1.2,1.45),ease(t/1.6)),30,t,.009)
    return u
def g_semi():
    A=_ae.stad(False,75,9);C=_ae.Crowd(A);f=fra((0,1.0,0),0,'grin',.95);b=_ae.ball_(.17);r=random.Random(5);J=[(sph((0,0,-9),(.05,.012,.05),mat('cf%d'%(i%4),((1,.75,.05),(.9,.1,.15),(.95,.95,.95),(.1,.3,.9))[i%4],.5),None,seg=6),r.uniform(-1.5,1.5),r.random(),r.random()) for i in range(50)];H=hud(('FRANCE?',.46,INK(),.04,.56),('SEMIFINAL!!',.34,RDK(),.62,1.40),('2 : 1',.62,INK(),1.46,99),y=.91)
    def u(p,t):
        C(t,.40);o=t>.58
        if not o: cross_(f)
        else: yes(f)
        f.root.location=(0,1.0,.30*abs(sin((t-.58)*7))*o);f.root.rotation_euler=(0,0,2*pi*ease((t-1.42)/.45));f.idle(1.);f.mouth('open' if o else 'smirk');b.location=(.75,.9,.17+.5*abs(sin(t*6)));b.rotation_euler=(t*5,0,0)
        for c,x,y,z in J: v=(t*.55+y)%1;c.location=(x,.6+z,3.2-3.2*v) if o else (0,0,-9);c.rotation_euler=(t*6+y*6,t*4,z*6)
        titles(H,t);camh(mix((0,-1.6,1.1),(0,-2.9,1.45),ease(t/.8)),mix((0,1.,1.65),(0,1.1,1.55),ease(t/.8)),30,t,.010+.06*math.exp(-abs(t-.62)*8))
    return u
# ================================================================ PLOT TWIST: 1781
def h_ships():
    W_((.30,.46,.72),1.,(.95,.80,.62));clouds(20,8,5,(.96,.93,.92));w=Sea(cy=10,w=44,d=44,amp=.08);sun_l();R,F1=sailship(None,1.0);b=gbr((0,0,0),0,'smirk',.62);b.root.parent=R;S1=sweat(b);FS=[]
    for i in range(6): s,f=sailship(None,.92);FS.append(s);[setattr(q.children[0].data.materials,'x',0) if 0 else q.children[0].data.materials.__setitem__(0,mat('ffl',(.06,.14,.55),.6)) for q in f]
    f=fra((0,0,0),0,'grin',.62);f.root.parent=FS[0];a=usa_((0,0,0),0,'flat',.80);rf=emp((0,0,0));[cyl((-.45+.18*i,0,.06),.09,1.1,OAK(),rf,(pi/2,0,0)) for i in range(6)];a.root.parent=rf
    H=hud(('PLOT TWIST!',.35,RDK(),.10,.90),('1781',.60,INK(),.98,2.02),('WHO HELPED?',.36,INK(),2.10,3.30),('FRANCE!!',.48,RDK(),3.38,4.18),('NO FRANCE...',.35,INK(),4.24,4.80),('NO AMERICA!',.36,RDK(),4.84,5.50),('AWKWARD...',.38,INK(),5.56,99),y=.91)
    def u(p,t):
        w.set(t);o=t>3.32;q=t-3.32;z=t>5.5
        R.location=(mix(1.3,.95,t/3.3) if not o else .95+.9*max(0,q)*.9,2.6+.25*max(0,q),.02+.06*sin(t*2.3));R.rotation_euler=(.03*sin(t*2),.06*sin(t*1.9)+.14*(q>0)*math.exp(-max(0,q)*2)*sin(q*14),-.25 if not o else -.25-.9*ease(q/1.2));b.root.location=(0,-.85,.52);(b.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.3,look=(-.8,-.3)) if not o else b.pose(la=(2.6,.3),ra=(2.6,.3),le=.3,re=.3,brow=.98,look=(-.9,.2)));b.idle(1.);b.mouth('smirk' if not o else 'open');drip(S1,t if o else -9)
        for i,s in enumerate(FS): x,y=((-.95,1.75),(-2.0,3.4),(-3.1,4.6),(.3,5.2),(-1.2,6.4),(2.4,7.2))[i];k=ease((q+.15-.06*i)/.55);s.location=(x-5.5*(1-k),y,.02+.06*sin(t*2.2+i));s.rotation_euler=(.03*sin(t*2+i),.06*sin(t*1.8+i*2),.30);hid(s,k<=.001)
        f.root.location=(0,-.85,.52);(yes(f) if not z else cross_(f,look=(.9,-.4)));f.idle(1.);f.mouth('open' if o and not z else 'smirk')
        rf.location=(mix(-.55,.10,ease(q/.5)),.55,.04+.05*sin(t*2.6));rf.rotation_euler=(.04*sin(t*2.1),.05*sin(t*2.4),0);a.root.location=(0,0,.10)
        (a.pose(la=(2.45,.65+.2*sin(t*11)),ra=(2.45,.65-.2*sin(t*11)),le=.3,re=.3,brow=.95,look=(.6,.3)) if not o else yes(a) if t<4.2 else a.pose(la=(.4,.3),ra=(2.3,.25),le=.3,re=1.9,brow=.9,lid=.1 if not z else .35,look=(-.8 if z else .2,-.2)));a.idle(1.);a.mouth('open' if t<4.2 else 'flat');titles(H,t)
        k=sm(3.2,3.55,t);y=sm(5.35,5.6,t);camh(mix(mix(mix((1.8,-1.2,.9),(.2,-2.9,1.25),ease(t/1.6)),(-.1,-3.2,1.75),k),(.05,-1.7,1.55),y),mix(mix(mix((.9,2.6,1.3),(.15,1.5,1.42),ease(t/1.6)),(0,1.8,1.45),k),(-.05,.9,1.42),y),30,t,.010+.09*math.exp(-abs(q)*6)*(q>-.05))
    return u
# ================================================================ PARTNERS
def wall2(a,b,n):
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((-2.5,3.6,2),(5,.1,8),mat('wl%sa'%n,a,.85),None,bev=0);box((2.5,3.6,2),(5,.1,8),mat('wl%sb'%n,b,.85),None,bev=0);light((-2.6,-3,3.6),(0,.9,1.3),520,.6,(1,.90,.78));light((2.6,-2.6,2.8),(0,.9,1.3),330,.6,(.85,.85,1));light((0,-.6,3.8),(0,2.2,1.6),260,.8,(1,.95,.88))
def i_gbr():
    wall2((.05,.12,.42),(.42,.05,.06),'u');a=usa_((-.74,.9,0),.2,'grin',.88);b=gbr((.74,.9,0),-.2,'flat',.88);handset(a,-1,False);handset(b,1,False);J=[sph((0,0,-9),(.05,.012,.05),mat('cf%d'%(i%4),((1,.75,.05),(.9,.1,.15),(.95,.95,.95),(.1,.3,.9))[i%4],.5),None,seg=6) for i in range(50)];r=random.Random(5);U=[(r.uniform(-1.6,1.6),r.random(),r.random()) for _ in J];SP=[box((0,3.5,0),(.06,.03,1.2),Y_(1.6),None,bev=0) for _ in range(18)]
    H=hud(('THE PARTNERS!',.28,Y_(2.3),.06,.84),('CALL BRITAIN!',.28,UST(),.90,2.18),('FIGHT FRANCE?',.28,WE(2.),2.26,3.40),('HIS WHOLE LIFE!!',.25,RDG(),3.46,99),y=.90)
    def u(p,t):
        o=t>3.42;q=t-3.42;a.pose(la=(2.2,-.1),le=1.7,ra=(.9,.0) if not o else (.5,.5),re=.6,brow=.2 if not o else .95,look=(.9,.1));a.root.rotation_euler=(0,0,.35);a.idle(1.);a.mouth('open' if t<3.3 and sin(t*15)>-.2 else 'flat' if not o else 'open')
        b.pose(ra=(2.2,-.1),re=1.7,la=(.3,.1),le=.3,brow=.1 if t<2.9 else .98,lid=.35*(t<2.3),look=(-.8,.0)) if not o else yes(b);b.root.location=(.74-.20*ease(q/.3),.9-.35*ease(q/.3),.42*abs(sin(q*8))*o);b.root.rotation_euler=(0,0,-.35*(not o)+2*pi*ease((q-.9)/.6)*o);b.idle(1.);b.mouth('flat' if t<2.9 else 'open')
        for c,(x,y,z) in zip(J,U): v=(t*.55+y)%1;c.location=(x,.5+z,3.2-3.2*v) if o else (0,0,-9);c.rotation_euler=(t*6+y*6,t*4,z*6)
        for i,s in enumerate(SP): an=i*2*pi/18+.5*t;s.location=(.5+1.35*cos(an),3.5,1.5+1.35*sin(an)) if o else (0,0,-9);s.rotation_euler=(0,pi/2-an,0)
        titles(H,t);z=sm(2.8,3.05,t)*(1-sm(3.38,3.5,t));camh(mix(mix((-1.3,-1.8,1.3),(0,-2.75,1.6),ease(t/1.)),(.55,-1.0,1.62),z),mix((0,.9,1.42),(.70,.9,1.56),z),30,t,.008+.10*math.exp(-abs(q)*6)*o)
    return u
def i_can():
    wall2((.42,.44,.50),(.50,.05,.05),'c');f=fra((-.76,.9,0),.2,'grin',.88);c=can((.72,.9,0),-.1,'grin',.90);handset(f,-1,False);handset(c,1,False);e=stick(c,-1,mat('stk',(.60,.36,.12),.6));a=usa_((0,2.3,0),0,'flat',.74);S1=sweat(a);H=hud(('CALLS CANADA...',.27,FRT(),.06,1.18),('BONJOUR!',.42,WE(2.2),1.26,2.10),('HE IS READY!!',.31,RDG(),2.18,99),y=.90)
    def u(p,t):
        o=t>2.15;q=t-2.15;b=1.22<t<2.15;f.pose(la=(2.2,-.1),le=1.7,ra=(.9,0) if not o else (2.85,-.12),re=.6 if not o else .1,brow=.25,look=(.9,0));f.root.rotation_euler=(0,0,.35*(t<2.15));f.root.location.z=.14*abs(sin(t*9))*o;f.idle(1.);f.mouth('open' if (t<1. and sin(t*15)>-.2) or o else 'grin')
        c.pose(ra=(2.2,-.1),re=1.7,la=(.35,.15),le=.1,brow=.4,look=(-.6,.1),head=(0,0,.12*sin(t*11)*b)) if not o else c.pose(ra=(.7,.3),re=.5,la=(1.75+.75*sin(q*11),.10),le=.2,brow=-.85,lid=.15,look=(0,0),lean=.10);c.root.rotation_euler=(0,0,-.3*(not o)+.25*sin(q*11)*o);c.root.location=(mix(.72,.34,ease(q/.25)),mix(.9,.55,ease(q/.25)),.05*abs(sin(t*10))*(b or o));c.idle(1.);c.mouth('open' if b or o else 'grin')
        k=ease((t-2.6)/.25);a.root.location=(1.05,2.1,mix(-2.4,.15,k));a.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.98,look=(-.5,-.2));a.idle(1.);a.mouth('open');drip(S1,t if t>2.7 else -9);titles(H,t);z=sm(1.1,1.35,t)*(1-sm(2.1,2.3,t));camh(mix(mix((1.3,-1.8,1.3),(0,-2.75,1.6),ease(t/1.)),(.55,-1.1,1.62),z),mix((0,.9,1.42),(.68,.9,1.56),z),30,t,.008+.10*math.exp(-abs(q)*6)*o)
    return u
# ================================================================ Normandy (quiet: white markers, flowers, nobody is shown)
def j_norm():
    dusk_();lawn((.06,.13,.045));w=mat('mrb',(.80,.79,.77),.45);r=random.Random(3);box((0,46,.02),(90,40,.04),mat('sea_',(.10,.16,.24),.3),None,bev=0)
    def cr(x,y):
        e=emp((x,y,0))
        if (int(x*10)*7+int(y*10)*3)%17==0 and y>2.5: box((0,0,.20),(.07,.05,.40),w,e,bev=.01);[cyl((0,0,.56),.17,q_,w,e,(pi/2,a,0),v=3) for a,q_ in((0,.05),(pi,.042))]
        else: box((0,0,.38),(.085,.055,.76),w,e,bev=.01);box((0,0,.53),(.42,.047,.085),w,e,bev=.01)
        return e
    for j in range(15):
        for i in range(-7,8): (cr(.95*i+.475,1.6+1.15*j) if abs(.95*i+.475)<1.2+.75*(1.6+1.15*j) else None)
    C=[mat('fa%d'%i,c,.7,emit=.06) for i,c in enumerate(((.86,.10,.12),(.93,.92,.90),(.16,.26,.80)))];st=mat('stm_',(.06,.16,.05),.9);FL=[]
    for k,(x,y) in enumerate([(.95*i+.475,1.6+1.15*j) for j in range(5) for i in range(-3,3)]):
        e=emp((x+.04,y-.20,.03))
        for i in range(7): a=-.5+i/6;cap((0,0,0),(.20*a,-.06,.20+.03*(i%2)),.007,st,e);sph((.20*a,-.06,.22+.03*(i%2)),(.040,.040,.032),C[(i+k)%3],e,seg=12)
        FL.append((e,abs(x)*.25+y*.22))
    light((-1.8,-1.6,2.8),(0,1.8,.4),110,1.,(1,.82,.62));H=hud(('1944',.50,WE(1.6),.18,1.08),('THOUSANDS DIED',.27,WE(1.6),1.28,2.64),('TO FREE FRANCE',.27,WE(1.6),2.68,3.48),('9,000+ GRAVES',.28,WE(1.6),3.56,4.66),('NORMANDY',.38,WE(1.6),4.72,5.50),('FRENCH FAMILIES...',.225,WE(1.6),5.58,6.44),('BRING THEM FLOWERS',.205,WE(1.6),6.50,99),y=.88)
    def u(p,t):
        for e,d in FL: k=ease((t-5.55-d)/.6);e.scale=(max(.001,k),)*3
        titles(H,t);k=sm(0,7.6,t);camh(mix((.35,-2.4,1.9),(.0,-.95,1.05),k),mix((0,6.,1.35),(.0,2.4,.78),k),29,t,.002)
    return u
# ================================================================ the open last round
def l_last():
    W_((.02,.02,.06),.6);floor((.07,.06,.14),.2);[box((-2.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgu',(.12,.35,1),.4,emit=2.8),None,bev=.02) for i in range(5)];[box((.4+.5*i,3.6,1.9),(.08,.05,3.4),mat('lgf',(1,.20,.18),.4,emit=2.6),None,bev=.02) for i in range(5)];a=usa_((-.72,1.25,0),.2,'grin',.94);b=fra((.72,1.25,0),-.2,'grin',.94);box((0,.35,.36),(2.5,.7,.72),mat('dsk_',(.10,.14,.30),.4),None,bev=.05);P1=burger(None,1.0);P2=croissant(None,1.15);[lathe([(.01,0),(.20,0),(.38,.06),(.39,.075),(.20,.03),(.01,.03)],mat('plw',(.90,.90,.88),.3),None,40).__setattr__('location',(x,.20,.72)) for x in(-.52,.52)]
    light((-2.2,-2.4,3.2),(-.5,.9,1.3),360,.5,(.8,.88,1));light((2.2,-2.4,3.2),(.5,.9,1.3),360,.5,(1,.85,.78));light((0,-3,2.6),(0,.9,1.2),280,.6,(1,.95,.9));H=hud(('THE LAST ROUND!',.265,Y_(2.3),.08,1.28),('BURGER...',.42,UST(),1.34,1.76),('OR CROISSANT?!',.285,Y_(2.3),1.82,99),y=.91)
    def u(p,t):
        j=ease((t-.15)/.3);x1=.14*abs(sin(t*9))*(1.3<t<1.9);x2=.14*abs(sin(t*9))*(t>1.95);P1.location=(-.52,.20,.76+1.2*(1-j)+x1);P2.location=(.52,.20,.76+1.2*(1-j)+x2);P1.rotation_euler=(.25,0,t*1.2);P2.rotation_euler=(.35,0,.25*sin(t*3))
        for i,(c,d) in enumerate(((a,1),(b,-1))): on=(1.3<t<1.9) if i==0 else t>1.95;(fists(c,t,i,d) if not on else yes(c));c.idle(1.);c.root.location.z=.07*abs(sin(t*9+i));c.mouth('open' if on else 'grin')
        titles(H,t);camh(mix((0,-1.0,1.25),(0,-2.9,1.75),ease(t/1.2)),mix((0,.4,.85),(0,1.0,1.36),ease(t/1.2)),30,t,.009+.05*math.exp(-abs(t-1.85)*7))
    return u
def m_end(): D2=Duel(B_,A_,(-134,14,16,63),.28,48.);return D2.end(-1,.06,1.02,1.66)
CUTS=[(0,a_fry,'cut'),(7.27,b_vs,'whip'),(8.41,b_who,'cut'),(9.42,c_sold,'whip'),(15.76,d_car,'whip'),(21.50,d_cook,'cut'),(23.10,e_stat,'whip'),(28.14,e_nope,'cut'),(31.72,g_out,'whip'),(35.82,g_semi,'cut'),(37.93,h_ships,'whip'),(44.20,i_gbr,'whip'),(49.38,i_can,'whip'),(53.42,j_norm,'black'),(61.05,k_fl,'cut'),(62.52,l_last,'whip'),(65.28,m_end,'whip')]
END=68.1
