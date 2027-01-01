"""Australia vs. UK, a friendly debate on the 3D flag map: the tiny Ashes urn (1882), soldiers, stealth jets, more than ten thousand miles at sea, swooping magpies, one shared American friend, the British submarine that had its check-up in Australia in 2026, submarines as the deciding round. Cartoon figures, no real people, no logos. The quiet part: Gallipoli 1915, where soldiers from both countries landed on the same coast."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_n=_load('aus_nzl','aus_nzl/scenes.py');au0=_n.au;bat=_n.bat;stumps=_n.stumps;cball=_n.cball;oval=_n.oval;_i=_load('aus_idn','aus_idn/scenes.py');AUT=_i.AUT;_u=_load('usa_gbr','usa_gbr/scenes.py');UKT=_u.UKT;dawn=_u.dawn;puffs=_u.puffs;puff=_u.puff;usa_=_u.usa_;beach_=_load('bra_por','bra_por/scenes.py').beach_;sailship=_load('egy_tur','egy_tur/scenes.py').sailship;handset=_load('emu_war','emu_war/scenes.py').handset
submarine=du.submarine
INK=lambda:mat('ink',(.010,.010,.013),.95);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));CRK=lambda:mat('crk',(.28,.55,.20),.5)
def aus(loc,rz=0,mood='smirk',k=1.,hat_=True): return au0(loc,rz,mood,k,hat_=hat_)
def urn(p=None,k=1.):
    """the little terracotta cup, generic"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('urn',(.50,.17,.06),.55,noise=12);lathe([(.01,0),(.20,0),(.21,.05),(.10,.10),(.06,.20),(.09,.28),(.22,.44),(.25,.62),(.20,.74),(.13,.80),(.16,.84),(.16,.88),(.05,.95),(.05,1.0),(.01,1.03)],m,e,40);box((0,-.235,.56),(.22,.03,.16),mat('ulb',(.88,.80,.60),.9),e,bev=.01);[box((0,-.252,.60-.035*i),(.15,.006,.010),INK(),e,bev=0) for i in range(4)];return e
class Mag:
    """Australian magpie: black with white patches, pale beak, flies toward -y"""
    def __init__(s,p=None,k=1.):
        s.r=emp((0,0,0),p);s.r.scale=(k,)*3;b=mat('mgb',(.012,.012,.018),.45);w=mat('mgw',(.92,.92,.90),.8);sph((0,0,0),(.20,.36,.19),b,s.r,seg=26);sph((0,.10,.10),(.16,.20,.11),w,s.r,seg=18);sph((0,-.22,.16),(.13,.14,.12),w,s.r,seg=16);s.h=emp((0,-.36,.17),s.r);sph((0,0,0),(.17,.18,.165),b,s.h,seg=24);cyl((0,-.26,-.03),.055,.24,mat('mgk',(.62,.70,.76),.4),s.h,(pi/2,0,0),v=18,r2=.008);box((0,.52,.0),(.20,.40,.03),b,s.r,bev=.01);box((0,.38,.01),(.21,.10,.032),w,s.r,bev=.01)
        for d in(-1,1): sph((d*.085,-.115,.055),(.062,.05,.066),WHT(),s.h,seg=16);sph((d*.088,-.158,.050),(.026,.014,.032),mat('mge',(.45,.08,.01),.3),s.h,seg=12);cap((d*.03,-.165,.10),(d*.155,-.135,.145),.016,b,s.h)
        s.w=[]
        for d in(-1,1): q=emp((d*.14,-.02,.08),s.r);sph((d*.34,.03,0),(.38,.17,.035),b,q,seg=20);sph((d*.28,-.05,.018),(.20,.07,.028),w,q,seg=14);s.w.append((q,d))
        s.l=[cap((d*.07,.02,-.16),(d*.07,-.04,-.34),.016,INK(),s.r) for d in(-1,1)]
    def flap(s,t,f=14,a=.8,fold=False):
        for q,d in s.w: q.rotation_euler=(0,-d*(a*sin(t*f*2)+.15),0) if not fold else (0,d*1.25,d*-.5)
A_=dict(n='Australia',t='AUSTRALIA',h=.35,flag=('au',{'panel':2}),f=aus,at=(134,-26),view=(133.8,-23.0,13.6,.80,.05),num=(127.5,-41.5),col=AUT,pc='y',tk=(.30,.28,.12),k=1.40,win=6.0)
B_=dict(n='United Kingdom',t='UK',h=.60,flag=('gb',{'panel':2}),f=gbr,at=(-1.3,52.6),view=(-3.4,53.4,3.5,.74,.05),num=(-10.4,57.2),col=UKT,pc='r',tk=(.22,.27,.13),k=.35,win=1.9)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip)
        for o in M.c['United Kingdom'].children:
            if o.data.dimensions=='3D': o.data.bevel_depth=.010     # thin edge, the camera is close here
        return M
D=Duel_(A_,B_,(-30,160,-50,64),.22,30.,())
# ================================================================ HOOK
def a_fight():
    oval(60,4);a=aus((-.66,.95,0),.45,'flat',.96);b=gbr((.66,.95,0),-.45,'flat',.96);BT=[]
    for c,d in((a,1),(b,-1)): q=emp((0,-.05,-.50),c.arm[1 if d>0 else 0]);bt=bat(q,.80);bt.rotation_euler=(pi,0,0);bt.location=(0,0,.25);BT.append(q)
    B=cball(.10);U=urn(None,.20);U.location=(0,.12,0);pd=cyl((0,.12,-.3),.17,.62,WHT(),None,v=40,bev=.02);SP=[star((0,0,-9),.10,Y_(2.),None) for _ in range(6)];H=hud(('140+ YEARS!!',.33,INK(),1.55,3.25),('OVER THIS?!',.34,RDK(),3.32,99),y=.92)
    def u(p,t):
        o=t>3.3;q=sin(t*9);hit=max(0,q)**6
        for c,d in((a,1),(b,-1)):
            s_='r' if d>0 else 'l';z='l' if d>0 else 'r'
            if not o: c.pose(**{s_+'a':(2.0+.55*q*d,-.25),z+'a':(1.2,.2),s_+'e':.5,z+'e':.9},brow=-.95,lid=.2,look=(.7*d,0),lean=.10*hit)
            else: c.pose(**{s_+'a':(.6,.2),z+'a':(1.35,-.15),s_+'e':.3,z+'e':.3},brow=.2,look=(.55*d,-.9),head=(.18,0,0))
            c.root.location.x=-d*(.66-.10*hit*(not o));c.root.location.y=.95+.75*sm(3.3,3.7,t);c.root.location.z=.05*abs(q)*(not o);c.idle(1.);c.mouth('open' if (not o and sin(t*13+d)>0) or o else 'flat')
        B.location=(.25*sin(t*9),.45,1.55+.30*abs(sin(t*9))) if not o else (0,0,-9);B.rotation_euler=(t*9,t*5,0)
        for i,x in enumerate(SP): f=(t*1.43+.25)%1;x.location=(.5*f*cos(i*pi/3),.42,1.75+.5*f*sin(i*pi/3)) if (f<.35 and not o) else (0,0,-9)
        k=ease((t-3.15)/.3);U.location.z=mix(-.6,.01,k);pd.location.z=mix(-.9,-.30,k);titles(H,t);z=sm(3.3,3.75,t);camh(mix(mix((.9,-1.9,.9),(0,-2.9,1.55),ease(t/1.3)),(.05,-1.9,.62),z),mix((0,.9,1.42),(0,.5,.68),z),28,t,.012+.05*math.exp(-abs(t-3.35)*8))
    return u
def a_cup():
    W_((.04,.02,.05),.8,(.30,.20,.28));box((0,3,2),(9,.1,6),mat('cwl',(.16,.03,.06),.9,noise=6),None,bev=0);floor((.10,.05,.05),.4);cyl((0,.6,.30),.52,.60,WHT(),None,v=60,bev=.04);sph((0,.6,.64),(.42,.42,.11),mat('vlv',(.20,.02,.22),.95,noise=18),None,seg=36);U=urn(None,.50);U.location=(0,.6,.70);a=aus((-.86,1.15,0),.45,'open',.92);b=gbr((.86,1.15,0),-.45,'open',.92);PF=puffs(9,.5);rl=emp((.42,.55,.70));box((0,0,.27),(.10,.03,.54),mat('rul',(.95,.80,.30),.6),rl,bev=.01);[box((-.02,-.018,.03+.053*i),(.045,.006,.008),INK(),rl,bev=0) for i in range(10)];light((0,-1.2,3.6),(0,.6,.9),420,.3,(1,.90,.72));light((-2.4,-2.6,2.6),(0,.9,1.2),300,.6,(1,.86,.76));light((2.4,-2.4,2.6),(0,.9,1.2),240,.6,(.8,.84,1))
    H=hud(('A TINY CUP?!',.34,Y_(2.3),.10,.94),('WITH BURNT WOOD!',.255,WE(2.),1.0,1.82),('BRO, WHAT?!',.36,RG(),1.88,99),y=.92)
    def u(p,t):
        o=t>1.85;U.rotation_euler=(0,0,.7*sin(t*2.2));U.scale=(.50*(1+.06*abs(sin(t*9))),)*3;rl.scale=(pops(t,.35),)*3;[puff([x],max(0,t-.95),(0,.55,1.25),.6,.16,.9,.9) for x in PF[:1]]
        for i,x in enumerate(PF): f=(t*.9+i/9)%1;x.location=(.16*sin(i*2.4+t),.58,1.22+.55*f) if t>.95 else (0,0,-9);x.scale=(.03+.09*f,)*3
        for c,d in((a,1),(b,-1)): (c.pose(la=(.7,.1),ra=(.7,.1),le=.5,re=.5,brow=.5,look=(.7*d,-.7),head=(.12,0,0),lean=.10) if not o else c.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.98,look=(.9*d*sin(t*8),0)));c.idle(1.);c.mouth('open' if o else 'smirk')
        titles(H,t);camh(mix((.3,-1.1,1.15),(0,-2.9,1.6),ease(t/1.9)),mix((0,.6,1.05),(0,.9,1.28),ease(t/1.9)),28,t,.008+.05*math.exp(-abs(t-1.95)*8))
    return u
def b_vs(): return D.vs(.08,1.20,.80)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.24),[dict(i=0,t=0,tt=[('AUSTRALIA',.33,AUT(),1.32,3.02),(SC[0],.15,SC[2](),.05,3.02,.56)],kind='pawn',n=7,d=1.35,ps=1.40,ts=1.4,dt=.09,vals=['20,000','40,000','60,000'],tv=2.30,ns=.80,ne=3.05,nz=1.),dict(i=1,t=3.16,tt=[('UK',.60,UKT(),3.18,4.30),('140,000!!',.40,WE(2.),4.36,5.18)],kind='pawn',n=17,d=.20,ps=.44,ts=3.4,dt=.06)],(5.24,'1 : 0 UK',.42,1))
def d_jet(): return D.count(('ROUND 2: STEALTH JETS',.195,Y_(2.3),.05,1.46),[dict(i=1,t=0,tt=[('UK',.60,UKT(),1.52,2.22),('47',.62,WE(2.),2.28,2.86)],kind='jet',n=7,ts=1.2,dt=.10,k=.50,org=(-8.4,57.0,4,3.4,2.5),z=.62),dict(i=0,t=2.98,tt=[('AUSTRALIA?',.32,AUT(),2.94,3.62),('72!!',.64,WE(2.),3.68,4.62)],kind='jet',n=11,ts=3.2,dt=.07,k=1.75,org=(117,-17.5,4,9.4,6.0),z=1.7)],(4.68,'1 : 1',.66,0))
def d_bush():
    """the Brit looks everywhere, the stealth jet sneaks past behind them"""
    daysky((.34,.60,.92));lawn((.16,.36,.10));b=gbr((0,.7,0),0,'flat',1.0);J=jet(None,1.0);dk=mat('stl',(.035,.040,.050),.5)
    for q in J.children_recursive:
        if q.type=='MESH' and q.data.materials and q.data.materials[0].name.startswith('jgr'): q.data.materials[0]=dk
    a=aus((0,.10,.20),0,'grin',.62);a.root.parent=J;gr=mat('bsg',(.05,.20,.04),.95,noise=14);BS=[[sph((x+.34*cos(i*1.05),y+.10*sin(i*2),.20+.15*(i%3)),(.27,.24,.25),gr,None,seg=14) for i in range(7)] for x,y in((-1.35,2.3),(1.35,2.3))];S2=sweat(b);H=hud(('NOBODY SAW...',.27,INK(),.05,.95),('...THAT COMING!!',.235,RDK(),1.0,99),y=.94)
    def u(p,t):
        x=mix(-2.3,1.9,ease(t/1.9));J.location=(x,2.0,1.15+.10*sin(t*5));J.rotation_euler=(0,.14*sin(t*4),1.15);d=-1 if x>0 else 1;a.pose(la=(1.3,-.35),ra=(.4,.1),le=2.0,re=.3,brow=-.1,look=(0,0));a.idle(1.);a.mouth('grin')
        b.pose(la=(.4,.1),ra=(1.95,-.45),le=.3,re=1.7,brow=.3,look=(.95*d,.1),head=(0,0,-.55*d));b.idle(1.);b.mouth('flat' if t<1. else 'open');drip(S2,t if t>.9 else -9);titles(H,t);camh(mix((.7,-2.1,1.3),(0,-2.95,1.55),ease(t/1.)),(0,1.,1.45),29,t,.008)
    return u
# ================================================================ STRATEGY
def g_sail():
    M=D.map();a=aus(M.P(134,-26,M.top),0,'smirk',1.4);lean(a);b=gbr(M.P(-1.3,52.6,M.top),0,'grin',.35);lean(b);W=[(-6,49),(-13,43),(-20,22),(-19,6),(-4,-14),(10,-36),(22,-40),(60,-38),(95,-36),(111,-33)];PT=[M.P(*w) for w in W];L=[0]
    for x,y in zip(PT,PT[1:]): L.append(L[-1]+(y-x).length)
    def at(k):
        s=k*L[-1]
        for i in range(len(L)-1):
            if s<=L[i+1]: return PT[i].lerp(PT[i+1],(s-L[i])/(L[i+1]-L[i]))
        return PT[-1].copy()
    bt,F=sailship(None,.62);wr=emp((0,0,0));bt.parent=wr;dm=mat('dsh',(1,.8,.1),.5,emit=1.6);n=54;DS=[(sph(at((i+.4)/n)+Vector((0,0,.05)),(.13,.13,.05),dm,None,seg=8),i/n) for i in range(n)];H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,.84),('10,000+ MILES?!',.29,WE(2.),1.55,99),y=.92)
    def u(p,t):
        k=sm(.75,3.25,t);q=at(k);r=at(min(1,k+.02))-at(max(0,k-.02));wr.location=q+Vector((0,0,.04+.05*sin(t*7)));wr.rotation_euler=(.10*sin(t*5),.12*sin(t*6),math.atan2(r.y,r.x)+pi/2);wr.scale=(mix(.55,1.5,sm(.8,1.5,t)),)*3;[hid(o,x>k) for o,x in DS];cross_(a);a.idle(1.);a.mouth('smirk');fists(b,t);b.idle(1.);b.mouth('grin');titles(H,t)
        v=fly((M.P(-5,51,.3),4.4,.66,.1),(M.P(48,-2,.3),35.,1.0,0),(t-.72)/.75,1.);look(*v,t=t,amt=.008)
    return u
def brit(loc,k=1.): c=gbr(loc,0,'flat',k);return c
def g_beach():
    se=beach_();b=gbr((0,1.0,0),0,'flat',.95);S2=sweat(b);m=Mag(None,.9);sh=sph((0,0,-9),(.55,.22,.004),mat('shd',(.20,.14,.08),1),None,seg=24);H=hud(('THEY LAND...',.33,INK(),.05,.78),("IT'S QUIET...",.32,INK(),.84,1.40),('TOO QUIET.',.37,RDK(),1.45,99),y=.92)
    def u(p,t):
        se.set(t);f=(t-.9)/.7;sh.location=(mix(2.2,-2.2,f),.35,.012) if 0<f<1 else (0,0,-9);g=(t-1.35)/.8;m.r.location=(mix(-1.9,1.9,g),3.4,2.75) if 0<g<1 else (0,0,-9);m.r.rotation_euler=(0,0,pi/2);m.flap(t,5)
        w=t*7;b.root.location=(0,mix(2.2,.9,ease(t/1.1)),.03*abs(sin(w))*(t<1.1));b.pose(la=(1.2,.3),ra=(1.2,.3),le=1.2,re=1.2,brow=.9,look=(.95*(1 if sin(t*4.5)>0 else -1),.1+.5*(t>1.4)),head=(-.08*(t>1.4),0,.4*sin(t*4.5)));b.idle(.8);b.mouth('flat');drip(S2,t if t>.9 else -9);titles(H,t);camh(mix((.5,-1.7,1.3),(0,-2.1,1.62),ease(t/2.2)),mix((0,1.2,1.35),(0,.9,1.55),ease(t/2.2)),mix(31,27,ease(t/2.2)),t,.004)
    return u
def helmet(H):
    """bike helmet with cable ties sticking out"""
    e=emp((0,0,0),H);m=mat('bhm',(.85,.75,.04),.35);sph((0,.05,.66),(.42,.44,.23),m,e,seg=32);[box((x,-.06,.82-.3*abs(x)),(.05,.60,.14),INK(),e,bev=.02) for x in(-.16,0,.16)];r=random.Random(2)
    for i in range(17): a=i*2.4;z=.25+.75*((i*.37)%1);d=Vector((cos(a)*math.sqrt(1-z*z*.8),sin(a)*math.sqrt(1-z*z*.8),z)).normalized();p=Vector((.40*d.x,.05+.42*d.y,.66+.21*d.z));cap(tuple(p),tuple(p+d*(.40+.10*(i%2))),.016,WHT(),e)
    return e
def g_bird():
    se=beach_();b=gbr((0,1.0,0),0,'open',.95);hm=helmet(b.head);HT=[o for o in b.head.children_recursive if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('bwl')];fh=emp((0,0,-9));h=mat('bwl',(.02,.02,.025),.6);sph((0,0,.06),(.34,.34,.26),h,fh);cyl((0,0,0),.50,.04,h,fh,bev=.01);S2=sweat(b);r=random.Random(4);M=[Mag(None,1.05 if i==0 else .78) for i in range(7)];FT=[sph((0,0,-9),(.05,.015,.11),INK() if i%2 else WHT(),None,seg=8) for i in range(12)]
    H=hud(('BIRD ATTACK!!',.30,RDK(),.05,.94),('REAL THING!!',.30,INK(),1.02,2.90),('SPIKY HELMET!!',.25,INK(),2.98,4.52),('ZERO CHILL!!',.33,RDK(),4.58,99),y=.94)
    def u(p,t):
        se.set(t);o=t>2.95;z=t>4.55;hid(hm,not o);[hid(q,t>.28) for q in HT];f=(t-.28)/.9;fh.location=(1.5*f,.9+.6*f,2.15+1.9*f-2.6*f*f) if 0<f<1 else (0,0,-9);fh.rotation_euler=(f*6,f*9,0)
        for i,m in enumerate(M):
            q=(t*1.15+i/7)%1;s=-1 if i%2 else 1
            if i==0 and t<.75: k=t/.30;m.r.location=(0,mix(4.2,1.25,min(1,k))-.5*max(0,k-1),mix(3.5,2.18,min(1,k))+.45*max(0,k-1));m.r.rotation_euler=(.35,0,0)
            elif i==0 and z: m.r.location=(0,.92,2.52+.05*abs(sin(t*9)));m.r.rotation_euler=(0,0,.25*sin(t*3))
            elif z or (o and i>3): m.r.location=(0,0,-9)
            elif t>.4:
                rr=1.15+.25*(i%3);a=s*t*3.2+i*.9;y=1.15+.8*sin(a);m.r.location=(rr*cos(a),y,1.95+.25*(i%2)+.45*sin(t*4.5+i*2)-.25*o*0);m.r.rotation_euler=(.25*sin(t*4.5+i*2),0,a+(pi if s>0 else 0))
            else: m.r.location=(0,0,-9)
            m.flap(t+i,3.2,.8,fold=(i==0 and z))
        for i,x in enumerate(FT): g=(t-.30-.02*i)/1.1;x.location=(.7*sin(i*2.3)*g,.7,2.1+.5*g-.9*g*g+.2*cos(i)) if 0<g<1 else (0,0,-9);x.rotation_euler=(t*5+i,0,t*3)
        if not o: b.pose(la=(2.55,.15+.35*sin(t*22)),ra=(2.55,.15-.35*sin(t*22)),le=.5,re=.5,brow=.98,look=(.9*sin(t*9),.5),lean=.05);b.root.location.x=.10*sin(t*13)
        elif not z: b.pose(la=(1.3,-.35),ra=(1.3,-.35),le=1.9,re=1.9,brow=-.5,lid=.1,look=(0,.1));b.root.location.x=0
        else: b.pose(la=(.3,.05),ra=(.3,.05),le=.2,re=.2,brow=.9,look=(0,.95))
        b.idle(1.);b.mouth('open' if not o else ('grin' if not z else 'flat'));drip(S2,t if (not o or z) else -9);titles(H,t);camh(mix((.3,-1.9,1.9),(0,-2.75,1.75),ease((t-.3)/.5)),mix((0,1.,1.75),(0,1.,1.56),ease(t/.8)),29,t,.010+.07*math.exp(-abs(t-.32)*8)+.03*math.exp(-abs(t-3.)*8))
    return u
# ================================================================ PARTNERS
def h_call():
    W_((.04,.06,.14),.8,(.25,.28,.48));floor((.08,.10,.18),.4);box((0,3,2),(9,.1,6),mat('wl9',(.05,.10,.26),.85),None,bev=0);us=usa_((0,1.35,0),0,'grin',.98);a=aus((-.84,.75,0),.35,'grin',.82);b=gbr((.84,.75,0),-.35,'grin',.82);ha=handset(a,-1,False);hb=handset(b,1,False);S2=sweat(us);R=[(tor((0,0,0),.10,.014,Y_(2.),None,(pi/2,0,0)),d,i) for d in(-1,1) for i in range(3)];light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.62),('BOTH CALL AMERICA',.215,WE(2.),.68,1.64),('AWKWARD...',.36,RG(),1.70,99),y=.92)
    def u(p,t):
        o=t>.6;w=t>1.68
        for c,s_ in((a,-1),(b,1)):
            if not o: fists(c,t,0,s_)
            elif not w: c.pose(**{('ra' if s_>0 else 'la'):(2.05,-.30),('la' if s_>0 else 'ra'):(.9+.3*sin(t*12),.2),('re' if s_>0 else 'le'):1.95,('le' if s_>0 else 're'):.6},brow=.4,look=(-.6*s_,.2))
            else: c.pose(**{('ra' if s_>0 else 'la'):(2.05,-.30),('la' if s_>0 else 'ra'):(.3,.05),('re' if s_>0 else 'le'):1.95,('le' if s_>0 else 're'):.2},brow=-.5,lid=.25,look=(-.95*s_,0))
            c.idle(1.);c.mouth('open' if (o and not w and sin(t*15+s_)>0) else 'flat' if w else 'smirk')
        [hid(h,not o) for h in(ha,hb)];(us.pose(la=(2.5,-.15),ra=(2.5,-.15),le=1.4,re=1.4,brow=.95,look=(.9*(1 if int(t*4)%2 else -1),0)) if o else fists(us,t));us.idle(1.);us.mouth('open' if o else 'grin')
        for q,d,i in R: f=(t*1.6+i/3)%1;q.location=(d*(.62-.35*f),.72,1.75+.10*f) if (o and not w) else (0,0,-9);q.scale=(.5+1.3*f,)*3
        drip(S2,t if o else -9);titles(H,t);camh(mix((-.9,-2.1,1.1),(0,-3.0,1.62),ease(t/.9)),(0,1.,1.38),28,t,.007+.04*math.exp(-abs(t-.75)*8))
    return u
def sickface(S_):
    """two worried eyes, a mouth and a thermometer for a submarine seen from the bow"""
    E=[]
    for d in(-1,1): q=emp((d*.17,-1.93,.16),S_);sph((0,0,0),(.13,.07,.15),WHT(),q,seg=20);p=sph((0,-.065,-.02),(.05,.02,.06),BLK(),q,seg=12);cap((d*-.10,-.05,.24),(d*.12,-.03,.15),.022,INK(),q);E.append(p)
    tube([(-.13,-2.03,-.13),(0,-2.05,-.08),(.13,-2.03,-.13)],.024,INK(),S_);cap((.07,-2.0,-.11),(.44,-2.35,.02),.030,WHT(),S_);sph((.46,-2.37,.03),(.045,)*3,RED(),S_,seg=12);return E
def h_sick():
    daysky((.34,.60,.92));S=_i.sea_(.06,9);s_=submarine(None,.95);m=mat('sbk',(.16,.20,.25),.42)
    for q in s_.children_recursive:
        if q.type=='MESH' and q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('sbm'): q.data.materials[0]=m
    E=sickface(s_);b=gbr((0,-.30,.86),0,'sad',.56);b.root.parent=s_;S2=sweat(b);DR=[sph((0,0,-9),(.05,.05,.08),mat('drp',(.25,.60,1),.15,emit=.3),None,seg=12) for _ in range(4)];H=hud(('LAST YEAR...',.33,INK(),.05,.92),('NEEDS A CHECK-UP!',.23,INK(),1.70,2.62),('GUESS WHERE?',.31,RDK(),2.68,99),y=.94)
    def u(p,t):
        S.set(t);s_.location=(0,2.6,.20+.06*sin(t*2.4));s_.rotation_euler=(.03*sin(t*2),.06*sin(t*3.1),.34+.05*sin(t*1.4));[setattr(q,'location',(.03*sin(t*2+1),-.065,-.03+.03*sin(t*3))) for q in E];b.pose(la=(1.1,-.3),ra=(2.3,.1),le=1.3,re=.9,brow=.95,look=(0,-.7)) if t<2.6 else b.pose(la=(1.3,.75),ra=(1.3,.75),le=.4,re=.4,brow=.7,look=(0,0));b.idle(1.);b.mouth('sad' if t<2.6 else 'open');drip(S2,t)
        for i,x in enumerate(DR): f=(t*.9+i/4)%1;x.location=(.75*(1 if i%2 else -1)*(.5+.3*f),.95,1.0+.5*sin(pi*f)) if t>.5 else (0,0,-9)
        titles(H,t);camh(mix((1.4,-1.9,1.3),(.15,-3.3,1.55),ease(t/1.2)),mix((0,1.4,.9),(0,1.6,1.08),ease(t/1.2)),29,t,.006)
    return u
def h_shop():
    W_((.10,.09,.08),.9,(.42,.36,.28));floor((.24,.22,.20),.5);box((0,4.2,2.),(11,.1,6),mat('shw',(.10,.26,.20),.9,noise=5),None,bev=0);sg=emp((0,4.1,2.98));box((0,0,0),(2.9,.06,.56),mat('sgy',(.95,.62,.04),.6,emit=.2),sg,bev=.03);text('AUSSIE SUB REPAIR',(0,-.045,-.075),.235,INK(),sg,ext=.005);[cyl((x,3.0,.80),.10,1.6,RED(),None,bev=.01) for x in(-.55,.55)];box((0,3.0,1.62),(1.9,.5,.08),DST(),None,bev=.01)
    s_=submarine(None,.60);m=mat('sbk',(.16,.20,.25),.42)
    for q in s_.children_recursive:
        if q.type=='MESH' and q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('sbm'): q.data.materials[0]=m
    s_.location=(0,3.0,1.92);s_.rotation_euler=(0,0,.62);E=sickface(s_);a=aus((-.74,1.0,0),.30,'grin',.80);b=gbr((.78,1.05,0),-.35,'grin',.78);wr=emp((0,-.04,-.50),a.arm[0]);cap((0,0,-.25),(0,-.0,.20),.04,DST(),wr);tor((0,0,-.33),.10,.040,DST(),wr,(0,pi/2,0));FL=mat('ukf',(.005,.03,.22),.7);S2=sweat(a);SPK=[sph((0,0,-9),(.03,)*3,Y_(5.),None,seg=8) for _ in range(12)];[light((d*2.4,-2.8,3.3),(0,1.1,1.2),450 if d<0 else 290,.6,(1,.90,.76) if d<0 else (.8,.88,1)) for d in(-1,1)];light((0,1.5,3.6),(0,3.,1.3),170,.5,(1,.95,.85))
    H=hud(('AUSTRALIA!!',.37,AUT(),.05,.82),('BRO...',.50,WE(2.),.88,1.22),("THE ENEMY'S SUB?!",.215,RG(),1.72,99),y=.92)
    def u(p,t):
        o=t>1.65;[setattr(q,'location',(.05*sin(t*5),-.065,-.01)) for q in E]
        a.pose(la=(1.9+.6*sin(t*13),.25),ra=(.8,.1),le=.5,re=.6,brow=.1,look=(.1,.2)) if not o else a.pose(la=(.9,.2),ra=(1.5,-.2),le=.4,re=1.6,brow=.95,look=(.8,0),head=(0,0,.15))
        b.pose(la=(.5,.1),ra=(2.3+.15*sin(t*14),.4),le=.5,re=.4,brow=.3,look=(-.5,0)) if not o else b.pose(la=(1.4,-.35),ra=(.5,.1),le=2.,re=.3,brow=-.2,look=(-.7,0))
        a.root.location.z=.05*abs(sin(t*11))*(not o);b.root.location.z=.06*abs(sin(t*9))*o;[c.idle(1.) for c in(a,b)];a.mouth('grin' if not o else 'open');b.mouth('grin' if not o or sin(t*13)>0 else 'open');drip(S2,t if o else -9)
        for i,x in enumerate(SPK): f=(t*2.2+i/12)%1;x.location=(-.55+.7*f*cos(i*2.1),2.0,1.75+.5*f*sin(i*2.1)-.3*f*f) if not o else (0,0,-9)
        titles(H,t);camh(mix((-.9,-1.9,1.1),(.05,-3.0,1.58),ease(t/.9)),mix((-.2,1.2,1.5),(.05,1.2,1.42),ease(t/.9)),29,t,.008+.05*math.exp(-abs(t-.1)*8)+.04*math.exp(-abs(t-1.75)*8))
    return u
# ================================================================ FINAL ROUND
def k_sub(): return D.count(('LAST ROUND!',.37,Y_(2.4),.05,.64),[dict(i=0,t=0,tt=[('SUBMARINES!',.34,Y_(2.4),.70,1.38),('AUSTRALIA?',.32,AUT(),1.44,2.10),('SIX!',.60,WE(2.),2.16,2.66)],kind='sub',n=6,ts=.9,dt=.12,k=2.2,org=(114,-38.5,6,7.2,3)),dict(i=1,t=2.78,tt=[('UK?',.56,UKT(),2.72,3.34),('NINE!!',.52,WE(2.),3.40,3.84)],kind='sub',n=9,ts=2.95,dt=.06,k=.62,org=(-15.5,58.6,3,3.1,2.2))],(3.90,'2 : 1 UK?',.42,1))
def k_port():
    """all five attack subs asleep at the pier"""
    W_((.03,.05,.12),.8,(.18,.22,.36));S=Sea(cy=12,w=50,d=44,amp=.05,col=(.02,.07,.13));m=mat('sbk',(.13,.17,.22),.42);X=[]
    for i,x in enumerate((-1.20,-.60,0,.60,1.20)):
        s_=submarine(None,.56);s_.location=(x,2.75,.12);s_.rotation_euler=(0,0,0);X.append(s_)
        for q in s_.children_recursive:
            if q.type=='MESH' and q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('sbm'): q.data.materials[0]=m
        [tube([(d*.17-.09,-1.98,.14),(d*.17,-2.03,.10),(d*.17+.09,-1.98,.14)],.022,WHT(),s_) for d in(-1,1)];sph((0,-2.05,-.08),(.05,.03,.045),WHT(),s_,seg=12)
    w_=mat('pir',(.26,.16,.08),.9,noise=8);box((0,.55,.16),(9,1.1,.12),w_,None,bev=.02);[cyl((x,1.08,.28),.07,.34,INK(),None,bev=.02) for x in(-1.20,-.60,0,.60,1.20)];ZZ=[(text('Z',(0,0,-9),.20,WE(2.)),i) for i in range(15)];b=gbr((.56,.62,.22),-.25,'flat',.84);a=aus((-.56,.62,.22),.25,'smirk',.84);S2=sweat(b);light((-2.6,-3,4),(0,.9,1.2),420,.6,(1,.86,.70));light((2.6,-2.6,3),(0,.9,1.2),240,.6,(.72,.80,1));light((0,0,5),(0,3,.2),330,.8,(.62,.74,1))
    H=hud(('BUT WAIT...',.36,WE(2.),.05,1.10),('LAST JUNE:',.36,Y_(2.3),1.0+.12,1.56),('ALL 5 IN PORT?!',.285,RG(),1.62,3.84),('DOES THAT COUNT?!',.215,Y_(2.4),3.92,99),y=.92)
    def u(p,t):
        S.set(t);g=t>.95;o=t>3.85
        for i,s_ in enumerate(X): s_.location.z=.12+.03*sin(t*1.8+i);s_.rotation_euler=(0,.05*sin(t*1.5+i),0)
        for z,i in ZZ: f=(t*.45+i/3)%1;z.location=(X[i%5].location.x+.14+.16*f,1.55,.62+.62*f);z.scale=(.35+.75*f,)*3
        w=sm(.95,1.3,t)*(1-sm(3.75,4.0,t));b.root.location.x=.56+2.6*w;a.root.location.x=-.56-2.6*w
        if not g: b.pose(la=(1.3,.6),ra=(1.3,.6),le=.3,re=.3,brow=.8,look=(-.3,0));a.pose(la=(2.1,-.35),ra=(.4,.1),le=1.6,re=.3,brow=.3,look=(0,0))
        elif not o: b.pose(la=(2.4,-.1),ra=(2.4,-.1),le=1.5,re=1.5,brow=.98,look=(-.9*sin(t*3),.1));a.pose(la=(.4,.1),ra=(1.55,.55),le=.3,re=.2,brow=.1,look=(.7,0))
        else: b.pose(la=(1.4,.85),ra=(1.4,.85),le=.4,re=.4,brow=.8,look=(-.7,0));a.pose(la=(1.4,.85),ra=(1.4,.85),le=.4,re=.4,brow=.6,look=(.7,0));
        a.root.location.z=.22+.05*abs(sin(t*9))*(g);[c.idle(1.) for c in(a,b)];a.mouth('smirk' if not g else ('open' if sin(t*14)>0 else 'grin'));b.mouth('flat' if not o else ('open' if sin(t*13)<0 else 'sad'));drip(S2,t);titles(H,t);c_=sm(.9,1.6,t);z_=sm(3.7,4.1,t);camh(mix(mix((0,-2.2,1.55),(.20*sin(t),-1.95,2.15),c_),(0,-3.0,1.9),z_),mix(mix((0,.7,1.42),(0,2.0,1.02),c_),(0,1.2,1.25),z_),29,t,.007+.04*math.exp(-abs(t-1.65)*8))
    return u
# ================================================================ GALLIPOLI 1915 (quiet)
def rowboat(p=None,k=1.,n=5):
    """wooden rowing boat with silhouettes of soldiers, bow toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('rwb',(.16,.11,.07),.85,noise=8);N=12
    for s_ in(-1,1):
        for j in range(3): tube([(-1.7+3.4*i/N,s_*(.05+(.28+.07*j)*math.sin(pi*(i+.3)/(N+.6))**.6),.06+.12*j+.16*abs(2*i/N-1)**3) for i in range(N+1)],.07,m,e)
    box((0,0,.06),(2.6,.5,.06),m,e,bev=.02)
    for i in range(n):
        x=-1.0+.5*i;u_=mat('rs%d'%(i%2),((.17,.16,.10),(.20,.18,.12))[i%2],.95);sph((x,0,.48),(.15,.17,.24),u_,e,seg=12);sph((x,0,.80),(.105,.105,.12),mat('rsk',(.30,.20,.14),.9),e,seg=12);cyl((x,0,.90),.19 if i%2 else .15,.03,u_,e,bev=.005);sph((x,0,.92),(.115,.115,.08),u_,e,seg=12)
        cap((x+.1,.2,.42),(x+.35,1.0,.08),.018,m,e);cap((x+.1,-.2,.42),(x+.35,-1.0,.08),.018,m,e)
    return e
def l_coast():
    S=dawn();r=random.Random(7);hm=mat('hil',(.085,.09,.10),.97,noise=3);[sph((x,30+2*(i%2),-.6),(w,4,h),hm,None,seg=26) for i,(x,w,h) in enumerate(((-13,8,4.2),(-5,6,5.4),(3,7,4.6),(11,8,5.8),(20,8,4.)))];B=[(rowboat(None,.62 if i else .78),x,y,i*1.3) for i,(x,y) in enumerate(((.35,2.0),(-2.0,4.4),(2.3,5.2),(-.5,7.6),(-4.,9.),(3.6,9.6)))];H=hud(('GALLIPOLI, 1915',.245,WE(1.6),.15,1.72),('BOTH COUNTRIES',.26,WE(1.6),2.05,3.02),('THE SAME COAST',.26,WE(1.6),3.08,99),y=.92)
    def u(p,t):
        S.set(t)
        for e,x,y,f in B: e.location=(x,y+.20*t,.04*sin(t*1.5+f));e.rotation_euler=(.03*sin(t*1.3+f),.03*sin(t*1.6+f),-pi/2+.10*sin(f))
        titles(H,t);camh(mix((.2,-2.5,1.5),(0,-2.0,1.75),ease(p)),(0,4.0,1.45),28,t,.003)
    return u
def l_hats():
    S=dawn();box((0,-.4,.02),(16,5.2,.16),mat('snd2',(.42,.33,.22),.97,noise=10),None,bev=.04);sl=mat('slo',(.40,.23,.09),.85,noise=16);a=emp((-.44,.75,.12));cyl((0,0,0),.44,.03,sl,a,bev=.012);cyl((0,0,.13),.25,.24,sl,a,r2=.20,bev=.05);tor((0,0,.05),.25,.022,mat('slb',(.10,.045,.015),.6),a);a.rotation_euler=(.10,.10,0);kh=mat('kha',(.25,.21,.12),.9,noise=16);b=emp((.44,.80,.12));cyl((0,0,.10),.25,.18,kh,b,bev=.03);cyl((0,0,.20),.33,.07,kh,b,bev=.03);cyl((0,-.20,.02),.20,.025,mat('slb',(.10,.045,.015),.6),b,bev=.01);b.rotation_euler=(.12,-.08,0);r=random.Random(3);pr=mat('pop_',(.72,.03,.03),.7)
    for i in range(17): x,y=r.uniform(-1.5,1.5),r.uniform(.15,1.35);z=r.uniform(.16,.28);cap((x,y,.04),(x+.01,y,z),.008,mat('stmg',(.06,.22,.05),.9),None);[sph((x+.035*cos(q),y+.035*sin(q),z),(.045,.045,.018),pr,None,seg=10) for q in(0,2.1,4.2)];sph((x,y-.01,z+.012),(.016,)*3,BLK(),None,seg=8)
    H=hud(('THOUSANDS NEVER CAME HOME',.150,WE(1.7),.10,1.32),('NOBODY NEEDS THIS WAR',.180,WE(1.7),1.40,99),y=.90)
    def u(p,t): S.set(t+8);titles(H,t);camh(mix((.1,-1.7,.95),(0,-2.1,1.15),ease(p)),(0,1.3,.68),28,t,.003)
    return u
def m_end(): return D.end(.44,1.22,2.02,2.64)
CUTS=[(0,a_fight,'cut'),(4.36,a_cup,'whip'),(7.08,b_vs,'whip'),(8.68,b_who,'cut'),(9.48,c_sold,'whip'),(15.42,d_jet,'whip'),(20.82,d_bush,'cut'),(22.72,g_sail,'whip'),(26.12,g_beach,'whip'),(28.34,g_bird,'cut'),(33.88,h_call,'whip'),(36.68,h_sick,'whip'),(39.82,h_shop,'cut'),(43.15,k_sub,'whip'),(48.42,k_port,'whip'),(53.64,l_coast,'black'),(57.92,l_hats,'cut'),(60.80,m_end,'whip')]
END=64.6
