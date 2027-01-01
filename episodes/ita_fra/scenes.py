"""Italy vs. France, a friendly debate on the 3D flag map: the Mona Lisa theft of 1911, soldiers, carriers, jets, the Alps and the tunnel with the toll booth, the Quirinal Treaty (a minister sits in the other country's cabinet meeting), Napoleon and Corsica, June 1940 in the snow and the Mont Blanc tunnel where both teams met. The war part is quiet. Generic figures."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;ita=_load('ita_esp','ita_esp/scenes.py').ita;_g=_load('gbr_ger','gbr_ger/scenes.py');snowy=_g.snowy;fall=_g.fall;puffs=_g.puffs;puff=_g.puff;sold=_g.sold;carrier=_load('us_world','us_world/scenes.py').carrier;alps=_load('che_aut','che_aut/scenes.py').alps
_ml=_load('mona_lisa','mona_lisa/scenes.py');Mona=_ml.Mona;salon=_ml.salon
NAT.update(per=('www',0),nap=('bbb',0),mn1=('kkk',0),mn2=('bbb',0),wk1=('ggg',0),wk2=('bbb',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);ITT=lambda:mat('itt',(.25,1,.40),.4,emit=2.);FRT=lambda:mat('frt',(.42,.66,1),.4,emit=2.3)
A_=dict(n='Italy',t='ITALY',h=.56,flag=('it',{'panel':3}),f=ita,at=(11.6,43.5),view=(12.2,42.2,6.6,.76,.08),num=(17.6,45.4),col=ITT,pc='g',tk=(.16,.30,.14),k=.72,win=3.2)
B_=dict(n='France',t='FRANCE',h=.46,flag=('fr',{'panel':1}),f=fra,at=(2.4,47.0),view=(2.8,45.4,6.4,.76,-.05),num=(-4.4,44.9),col=FRT,pc='b',tk=(.18,.24,.30),k=.74,win=3.2)
PK=((6.9,44.4,.30),(7.0,45.1,.34),(7.2,45.8,.42),(8.2,46.2,.36),(9.4,46.5,.34),(10.6,46.7,.32),(11.8,46.8,.30),(.2,42.7,.24),(1.6,42.5,.22))
D=Duel(A_,B_,(-9,23,34,54),.42,44.,PK)
def thief(loc,rz=0,mood='smirk',k=.92):
    """a painter in a white smock with a moustache and a flat cap"""
    c=nat('per',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('ph',(.05,.025,.012),.5));people.moustache(H,mat('msd',(.05,.025,.012),.5),1.1);m=mat('fcp',(.20,.17,.14),.95,noise=14);cyl((0,.02,.64),.37,.12,m,H,bev=.03);sph((0,-.30,.60),(.24,.17,.028),m,H);return c
# ================================================================ HOOK: the Mona Lisa under the smock
def a_heist():
    salon(3.0);light((-2,-2.6,3.6),(0,.9,1.4),420,.5,(1,.88,.68));light((2.3,-2,2.8),(0,.9,1.4),240,.5,(.70,.80,1));c=thief((0,0,0));M=Mona((0,2.86,2.28),None,1.0);BU=box((0,-.24,.80),(.40,.16,.56),mat('smo',(.86,.86,.86),.9),c.body,bev=.07);N=Mona((0,-.34,.80),c.body,.62);H=hud(("HE STOLE THE",.27,WE(2.),.05,2.05),('MONA LISA!!',.42,Y_(2.3),2.10,3.50),('UNDER HIS SHIRT',.29,RG(),3.56,99),y=1.0)
    def u(p,t):
        o=t>1.15;k=ease((t-1.15)/2.6);hid(M.e,o);hid(N.e,not o or t>3.72);hid(BU,t<3.72);c.root.location=(mix(-.10,.25,k),mix(2.05,.55,k) if o else 2.05,.05*abs(sin(t*9))*o*(t<3.6));c.root.rotation_euler=(0,0,(pi-2.9*ease((t-.95)/.25))+.10*sin(t*9)*o*(t<3.6));z=sm(3.5,3.8,t)
        N.e.scale=(.62*(1-.30*z),)*3;N.e.location=(0,mix(-.38,-.20,z),mix(.84,.72,z))
        c.pose(la=(2.2,.1),ra=(2.2,.1),le=.3,re=.3) if not o else (c.pose(la=(1.0,-.22),ra=(1.0,-.22),le=1.2,re=1.2,brow=.3,look=(.9*sin(t*6),.1)) if t<3.5 else c.pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.5,re=1.5,brow=.5,look=(.9*sin(t*8),0)));c.idle(1.);c.mouth('grin' if t<3.5 else 'flat');titles(H,t);camh(mix((.8,-1.2,1.5),(0,-2.9,1.55),ease(t/1.4)),mix((0,2.6,1.9),(0,.9,1.45),ease(t/1.4)),27,t,.010+.05*math.exp(-abs(t-2.15)*9))
    return u
def a_room():
    W_((.07,.05,.04),.7,(.34,.22,.13));w=mat('rmw',(.30,.38,.32),.9,noise=4);box((0,2.9,1.8),(8,.1,4),w,None,bev=0);floor((.24,.12,.05),.6);bw=mat('bdw',(.32,.15,.06),.6);box((-.10,1.75,.30),(2.7,1.1,.28),bw,None,bev=.04);box((-.10,1.75,.52),(2.6,1.0,.22),WHT(),None,bev=.09);box((.45,1.55,.66),(1.5,1.1,.10),mat('blk',(.45,.07,.07),.95,noise=12),None,bev=.05);box((-1.48,1.75,.70),(.10,1.1,1.1),bw,None,bev=.03);c=thief((.62,1.35,.18),-.35,'grin',.84);M=Mona((-.55,1.55,1.16),None,1.05);M.e.rotation_euler=(-.10,0,.22);light((-1.6,-2.2,3.2),(0,1.3,1.1),330,.4,(1,.80,.52));light((2.3,-2,2.4),(0,1.3,1.2),150,.5,(.55,.68,1));cal=emp((1.02,2.82,2.18));box((0,0,0),(.62,.03,.66),WHT(),cal,bev=.01);box((0,-.02,.25),(.62,.02,.16),RED(),cal,bev=0);Yr=[text(s,(0,-.03,-.20),.24,INK(),cal,ext=.004) for s in('1911','1912','1913')];H=hud(('IN HIS ROOM',.34,WE(2.),.10,1.22),('FOR 2 YEARS!!',.36,Y_(2.3),1.28,2.14),('BRO, WHAT?!',.38,RG(),2.18,99),y=1.0)
    def u(p,t):
        o=t>2.2;i=0 if t<1.2 else 1 if t<1.55 else 2;[hid(y,j!=i) for j,y in enumerate(Yr)];cal.scale=(1+.25*math.exp(-abs(t-1.2)*12)+.25*math.exp(-abs(t-1.55)*12),)*3
        if t<2.1: c.pose(la=(1.35,-.10),ra=(1.2,-.35),le=.5,re=1.3,brow=.4,look=(-.9,0),lean=.05)
        else: c.pose(la=(.4,.1),ra=(1.9,-.45),le=.3,re=1.75,brow=.9,look=(0,0))
        c.idle(1.);c.mouth('grin' if not o else 'smirk');M.set('r' if 1.0<t<2.15 else 'o' if o else 'l');M.e.location.z=1.16+.03*abs(sin(t*6));titles(H,t);k=sm(2.05,2.25,t);camh(mix(mix((.9,-2.1,1.3),(.05,-2.5,1.6),ease(t/1.2)),(-.42,-1.25,1.45),k),mix((0,1.4,1.38),(-.45,1.5,1.36),k),28,t,.008+.05*math.exp(-abs(t-2.2)*8))
    return u
def b_vs(): return D.vs(.10,.66,.42)
def b_who(): return D.who()
def b_salty():
    ring_();a=ita((-.66,.85,0),.4,'flat',.92);b=fra((.66,.85,0),-.4,'grin',.92);M=Mona((0,.55,1.30),None,.60);SL=emp((0,0,0));g=mat('slg',(.75,.85,.92),.05,alpha=.35);cyl((0,0,.16),.12,.32,g,SL,bev=.02);cyl((0,0,.13),.105,.22,WHT(),SL);cyl((0,0,.37),.125,.10,STEEL(),SL,bev=.02);text('SALT',(0,-.125,.10),.10,INK(),SL,ext=.003);GR=[sph((0,0,-9),(.016,)*3,WHT(),None,seg=6) for _ in range(26)];H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.84),('FRANCE GOT HER BACK',.215,FRT(),.90,1.90),('ITALY: SALTY',.33,ITT(),1.98,99),y=1.0)
    def u(p,t):
        o=t>.95;s=t>2.0;k=ease((t-.95)/.25);M.e.location=(mix(0,.52,k),.42,mix(1.05,.98,k)+.03*sin(t*6));M.e.rotation_euler=(0,0,.05*sin(t*25)*(not o));M.set('l' if o else 'o')
        a.pose(la=(.4,.1),ra=(1.45,-.05),le=.2,re=.1,brow=-.6,look=(.8,0)) if not o else (a.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.8,0)) if not s else cross_(a,look=(-.7,.1)));b.pose(la=(1.45,-.05),ra=(.4,.1),le=.1,re=.2,brow=-.6,look=(-.8,0)) if not o else b.pose(la=(1.25,.25),ra=(1.35,-.35),le=.9,re=.9,brow=.3,look=(-.5,0));[c.idle(1.) for c in(a,b)];a.mouth('flat' if not(o and not s) else 'open');b.mouth('grin');q=ease((t-2.05)/.2);SL.location=(-.62,.45,mix(3.6,2.38,q)+.05*sin(t*22)*s);SL.rotation_euler=(pi-.35,0,0) if s else (0,0,0);hid(SL,not s)
        for i,x in enumerate(GR): f=(t*1.6+i/26)%1;x.location=(-.62+.16*sin(i*2.4)*(.3+f),.45+.1*cos(i*1.7),2.28-.55*f) if t>2.25 else (0,0,-9)
        titles(H,t);camh(mix((.5,-2.7,1.1),(0,-3.0,1.65),ease(t/1.)),(0,.8,1.58),27,t,.008)
    return u
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.08),[dict(i=0,t=0,tt=[('ITALY',.56,ITT(),1.12,2.92)],kind='pawn',n=16,d=.40,ps=.70,ts=1.2,dt=.05,vals=['50,000','100,000','160,000'],tv=2.0,ns=.40,ne=2.95),dict(i=1,t=3.0,tt=[('FRANCE',.46,FRT(),3.0,5.60)],kind='pawn',n=20,d=.44,ps=.70,ts=3.1,dt=.05,vals=['70,000','140,000','200,000'],tv=4.05,num=(-2.6,51.1),ns=.40,ne=5.6)],(5.66,'1 : 0 FRANCE',.32,1))
def d_sea():
    def ex(M,F):
        S_=[]
        for lo,la,k,t0 in((5.6,41.5,.25,1.45),(12.3,39.9,.19,3.45),(18.6,38.3,.19,3.70)):
            e=carrier(None,k);v=M.P(lo,la,-.02);S_.append((e,v,t0))
        def X(t,v):
            for i,(e,w,t0) in enumerate(S_): a=ease((t-t0)/.35);e.location=w+Vector((0,0,-.9+.9*a+.02*sin(t*3+i)));e.rotation_euler=(.25*(1-a),0,-.35 if i==0 else .5);hid(e,t<t0-.02)
            return v
        return X
    return D.count(('ROUND 2: THE SEA',.25,Y_(2.3),.05,1.14),[dict(i=1,t=0,tt=[('FRANCE: 1 BIG ONE',.25,FRT(),1.20,2.92)],zoom=1.0),dict(i=0,t=3.0,tt=[('ITALY: 2 SHIPS!!',.28,ITT(),3.0,4.28),('STEALTH JETS!',.33,WE(2.),4.34,5.18)])],(5.24,'1 : 1',.70,0),ex)
def e_sky(): return D.count(('ROUND 3: THE SKY',.25,Y_(2.3),.05,1.34),[dict(i=0,t=0,tt=[('ITALY',.56,ITT(),1.40,3.04)],kind='jet',n=19,k=.60,ts=1.5,dt=.04,org=(14.4,41.6,4,1.9,1.7),z=.6,vals=['60','120','190'],tv=2.3,num=(18.2,46.2),ns=.56,ne=3.06),dict(i=1,t=3.12,tt=[('FRANCE',.46,FRT(),3.12,5.02)],kind='jet',n=29,k=.60,ts=3.25,dt=.035,org=(-6.8,47.6,5,1.7,1.5),z=.6,vals=['100','200','300'],tv=4.1,num=(-2.2,51.2),ns=.56,ne=5.0)],(5.08,'2 : 1',.70,1))
# ================================================================ STRATEGY
def g_alps():
    M=D.map();F=D.figs(M);M.peaks(((6.5,44.7,.34),(6.8,45.5,.40),(7.9,45.9,.38),(7.6,44.9,.28),(8.8,46.3,.34)));A=M.P(8.6,45.0,M.top+.03);B=M.P(5.4,45.9,M.top+.03);n=15;DT=[sph(A.lerp(B,i/(n-1))+Vector((0,0,.62*sin(pi*i/(n-1)) if i%2<9 else 0)),(.045,)*3,mat('dt1',(1,.08,.05),.4,emit=2.6),None,seg=10) for i in range(n)];TN=[sph(A.lerp(B,i/(n-1))+Vector((0,-.28,.10)),(.055,)*3,Y_(3.),None,seg=10) for i in range(n)];a=D.V(M,0,1.05);b=(M.P(7.2,45.2,.3),4.9,.70,.15);H=hud(('THE STRATEGY',.31,Y_(2.3),.05,.72),('THE ALPS...',.40,WE(2.),.78,1.70),('A TUNNEL!',.42,Y_(2.3),1.76,99),y=1.0)
    def u(p,t):
        for i,o in enumerate(DT): o.scale=(.045*(pops(t,.75+.03*i,9) if t<1.7 else max(0,1-(t-1.7)/.2))+.0003,)*3
        for i,o in enumerate(TN): o.scale=(.055*pops(t,1.75+.025*i,9)+.0003,)*3
        F[0].pose(la=(.4,.1),ra=(1.9,-.45),le=.4,re=1.7,brow=-.2,look=(-.8,0));cross_(F[1]);[c.idle(1.) for c in F];F[0].mouth('smirk');titles(H,t);v=fly((a[0],a[1]*(1.3-.3*ease(t/.7)),a[2],a[3]),b,(t-.72)/.45,1.);look(*v,t=t,amt=.008)
    return u
def g_toll():
    alps();rk=mat('rkw',(.34,.33,.33),.95,noise=7);cy=mat('cnc',(.58,.57,.54),.85,noise=5);box((0,0,-.02),(2.5,16,.06),mat('asp',(.07,.07,.08),.9,noise=12),None,bev=0);[box((0,-1+1.1*i,.016),(.08,.5,.01),WHT(),None,bev=0) for i in range(6)];[sph((x,7.4,y),(z,1.6,z*.9),rk,None,seg=22) for x,y,z in((-2.5,.9,1.9),(2.5,.9,1.9),(0,3.7,2.2),(-1.9,2.8,1.5),(1.9,2.8,1.5))];tor((0,5.75,1.15),1.22,.17,cy,None,(pi/2,0,0));cyl((0,5.85,1.15),1.14,.10,mat('hol',(.008,.007,.006),.95),None,(pi/2,0,0));BT=emp((1.02,2.35,0));box((0,0,.45),(.72,.8,.90),WHT(),BT,bev=.03);box((0,0,1.98),(.92,1.0,.10),RED(),BT,bev=.03);[cap((x*.31,y*.34,.9),(x*.31,y*.34,1.95),.03,STEEL(),BT) for x in(-1,1) for y in(-1,1)];SG=emp((1.02,1.80,2.16));box((0,0,.06),(.80,.05,.30),mat('sgb',(.02,.10,.45),.5),SG,bev=.02);text('TOLL',(0,-.035,-.03),.24,WE(1.5),SG,ext=.006);f=fra((1.02,2.40,.55),-.2,'smirk',.70)
    T=emp((-.42,1.9,0));tank2(T,mat('tki',(.16,.30,.14),.6),.66,1);c=ita((0,0,0),0,'grin',.62);c.root.parent=T;c.root.location=(0,.10,.62);AR=emp((.62,1.15,.92));cyl((.62,1.15,.45),.07,.9,STEEL(),None);B=emp((0,0,0),AR);[box((-.10-.22*i,0,0),(.22,.05,.09),RED() if i%2 else WHT(),B,bev=0) for i in range(8)];D_=sweat(c);CO=[cyl((0,0,-9),.07,.02,mat('coi',(1,.66,.12),.25,.6),None,(pi/2,0,0),v=18,bev=.004) for _ in range(5)];C=Conf(0) if 0 else None;H=hud(('A TOLL BOOTH?!',.285,RDK(),.10,.96),('STOP THE WAR!',.30,INK(),1.02,2.28),('TO PAY FOR PARKING',.225,RDK(),2.34,99),y=1.0)
    def u(p,t):
        k=ease((t-.02)/.55);T.location=(-.42,mix(5.2,2.15,k)+.04*math.sin(t*30)*math.exp(-max(0,t-.5)*5),0);o=t>.55;B.rotation_euler=(0,mix(1.25,0,ease((t-.3)/.2))+.06*sin(t*26)*math.exp(-max(0,t-.5)*6),0);f.pose(la=(.3,.1),ra=(1.5,.35),le=.1,re=.1+.25*sin(t*7),brow=.1,lid=.3,look=(-.8,-.1)) if t>.5 else cross_(f)
        if not o: c.pose(la=(1.4,.1),ra=(1.4,.1),le=.3,re=.3,brow=-.6)
        elif t<2.3: c.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.8,0))
        else: c.pose(la=(.9+.2*sin(t*13),-.1),ra=(.9-.2*sin(t*13),-.1),le=1.3,re=1.3,brow=.9,look=(.2,-.7),head=(.15,0,0))
        [x.idle(1.) for x in(c,f)];c.mouth('open' if o and t<2.6 else 'flat');f.mouth('smirk');drip(D_,t if t>2.2 else -9)
        for i,x in enumerate(CO): g=(t-2.45-.18*i)/.4;x.location=(mix(-.3,.80,g),1.35,1.35+.55*sin(pi*g)) if 0<g<1 else (0,0,-9);x.rotation_euler=(pi/2,0,t*9)
        titles(H,t);z=sm(2.15,2.5,t);camh(mix(mix((-.9,-2.6,1.0),(0,-2.9,1.55),ease(t/.9)),(.15,-1.9,1.60),z),mix((.10,2.0,1.35),(.25,2.1,1.40),z),27,t,.008+.05*math.exp(-abs(t-.5)*9))
    return u
# ================================================================ PARTNERS: the cabinet meeting
def minister(n,loc,rz,mood,k,h=0):
    c=nat(n,loc,rz,mood,k);nohair(c);hair0(c.head,mat('mh%d'%h,((.42,.40,.38),(.07,.035,.02))[h],.5));cap((0,-.235,1.06),(0,-.285,.72),.045,RED(),c.body);return c
def meet(part):
    W_((.07,.05,.04),.7,(.34,.26,.18));wl=mat('elw',(.60,.50,.34),.85);box((0,3.2,2),(9,.1,5),wl,None,bev=0);[box((x,3.13,1.7),(1.1,.03,2.5),mat('elp',(.70,.60,.42),.8),None,bev=.02) for x in(-2.6,-1.3,0,1.3,2.6)];floor((.22,.06,.05),.8);tb=mat('tbl',(.24,.10,.035),.25);box((0,1.0,.66),(3.0,.95,.10),tb,None,bev=.03);box((0,1.0,.33),(2.6,.7,.62),tb,None,bev=.02);MP=emp((0,3.08,2.15));box((0,0,0),(1.3,.03,.72),PAP(),MP,bev=.01);text('TOP SECRET',(0,-.03,.17),.17,RED(),MP,ext=.006);[box((-.35+.10*i,-.03,-.05-.035*i),(.07,.02,.035),RED(),MP,bev=0) for i in range(6)];star((.38,-.04,-.20),.10,RED(),MP,(0,0,0))
    a=fra((-.86,1.75,.12),.15,'flat',.88);b=minister('mn2',(.88,1.75,.12),-.15,'flat',.86,0);c=ita((0,1.72,.16),0,'grin',.88);nb=emp((0,.98,.735));box((-.13,0,0),(.25,.34,.02),PAP(),nb,bev=.004,rot=(0,.10,0));box((.13,0,0),(.25,.34,.02),PAP(),nb,bev=.004,rot=(0,-.10,0));LN=[box((-.13 if i<5 else .13,.11-.055*(i%5),.018),(.18,.012,.006),INK(),nb,bev=0) for i in range(10)];PN=emp((0,-.06,-.48),c.arm[1]);cap((0,0,.06),(0,-.10,-.16),.020,mat('pen',(.60,.03,.03),.3),PN);[box((x,.95,.725),(.28,.36,.02),PAP(),None,bev=.004) for x in(-.9,.9)];light((-2.4,-2.6,3.6),(0,1.3,1.3),420,.5,(1,.84,.60));light((2.5,-2.2,2.8),(0,1.3,1.3),240,.5,(.72,.82,1))
    H=hud(('THE PARTNERS!',.29,WE(2.),.05,.96),("FRANCE'S MEETING",.245,FRT(),1.02,2.62),('+ 1 ITALIAN?!',.33,ITT(),2.68,99),y=1.0) if part==0 else hud(("WHO PLANS THIS WAR?",.215,WE(2.),.05,1.50),('HE TAKES NOTES!!',.27,RG(),1.56,99),y=1.0)
    def u(p,t):
        T_=t+part*5.1
        if part==0:
            k=ease((t-2.5)/.25);c.root.location=(0,1.72,mix(-1.5,.16,k)+.12*math.exp(-max(0,t-2.75)*6)*sin(t*14)*(t>2.7));g=t>2.8
            for x,d in((a,1),(b,-1)): x.pose(**{('ra' if d>0 else 'la'):((1.35+.15*sin(t*8+d),-.25)),('la' if d>0 else 'ra'):(1.1,-.1)},le=.8,re=.8,brow=-.4 if not g else .9,look=(d*.8,-.1 if not g else .1));x.idle(1.);x.mouth('open' if sin(t*13+d*1.5)>0 else 'flat')
            c.pose(la=(2.3+.3*sin(t*12),.3),ra=(1.1,-.1),le=.4,re=.9,brow=.5);c.mouth('grin');hid(nb,t<2.6);cm=(mix((.9,-2.4,1.5),(0,-2.55,1.85),ease(t/1.2)),(0,1.5,1.55))
        else:
            hid(nb,False);o=t>1.5;q=.5+.5*sin(t*16)
            for x,d in((a,1),(b,-1)): x.pose(la=(1.0,.0),ra=(1.0,.0),le=.9,re=.9,brow=.2 if not o else .95,lid=.25 if not o else 0,look=(d*.95*(1 if o else sin(t*5)),0 if not o else -.3));x.idle(1.);x.mouth('flat' if not o else 'open')
            c.pose(la=(1.15,-.25),ra=(1.20+.06*q,-.20+.10*sin(t*9)),le=.7,re=.7,brow=.2 if t<2.3 else .6,look=(.3*sin(t*9),-.9) if t<2.3 else (0,.1),head=(.20 if t<2.3 else 0,0,0));c.mouth('smirk' if t<2.3 else 'grin');k=sm(1.3,1.6,t);cm=(mix((0,-2.55,1.85),(.10,-1.25,1.85),k),mix((0,1.5,1.55),(0,1.5,1.42),k))
        c.idle(1.);[x.__setattr__('scale',(1,1,1)) or hid(x,part==0 or t<.25*i) for i,x in enumerate(LN)];titles(H,t);camh(cm[0],cm[1],28,t,.008)
    return u
def h_meet(): return meet(0)
def h_notes(): return meet(1)
# ================================================================ PLOT TWIST: Napoleon
def nap(loc,rz=0,mood='smirk',k=.9):
    """small general with the sideways hat, dark blue coat and golden epaulettes"""
    c=nat('nap',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('nh_',(.07,.03,.015),.5));bk=mat('bic',(.018,.018,.024),.85);sph((0,.0,.66),(.62,.16,.26),bk,H,seg=32);sph((0,.02,.60),(.40,.36,.16),bk,H);sph((0,-.16,.72),(.07,.025,.07),RED(),H,seg=14);sph((0,-.175,.72),(.045,.025,.045),WHT(),H,seg=12);sph((0,-.19,.72),(.022,.02,.022),FB_(),H,seg=10);m=mat('ncoat',(.015,.035,.16),.9,noise=14);KN_=getattr(_g,'KN','j_')
    for o in c.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(KN_): o.data.materials[0]=m
    [(sph((d*.30,0,1.08),(.12,.13,.045),GOLD(),c.body,seg=16)) for d in(-1,1)];box((0,-.262,.78),(.20,.05,.46),WHT(),c.body,bev=.02);[sph((d*.13,-.27,.64+.13*i),(.022,)*3,GOLD(),c.body,seg=10) for d in(-1,1) for i in range(3)];return c
def i_nap():
    ring_();c=nap((0,.75,0));FL=[]
    for k_,x in(('it',-1.32),('fr',.52)):
        e,f=flg(k_ if k_=='fr' else 'fr',None,1.05,2.15)
        if k_=='it': [box((.14+.28*i,-.016,0),(.28,.03,.57),m_,f,bev=0) for i,m_ in enumerate((mat('flgn',(.01,.30,.09),.7,emit=.12),FW_(),FR_()))]
        e.location=(x,1.9,0);FL.append((e,f))
    Cn=Conf(30,5,.8);H=hud(('PLOT TWIST!',.38,Y_(2.3),.05,.80),('NAPOLEON?',.42,WE(2.),.86,1.38),('ALMOST ITALIAN!!',.28,ITT(),1.44,99),y=1.0)
    def u(p,t):
        o=t>1.42;c.pose(la=(.35,.1),ra=(1.15,-.62),le=.2,re=1.55,brow=-.4,lid=.25,look=(0,.2)) if not o else c.pose(la=(1.5,.75),ra=(1.5,.75),le=1.3,re=1.3,brow=.95,look=(-.9,.2));c.idle(1.);c.mouth('smirk' if not o else 'open');c.root.location.z=.16*abs(sin((t-1.42)*9))*(1.42<t<1.77)
        for i,(e,f) in enumerate(FL): f.rotation_euler=(0,0,.14*sin(t*5+i));q=ease((t-1.42)/.25);e.scale=(1.05*(1+(.28 if i==0 else -.25)*q),)*3
        titles(H,t);k=sm(1.3,1.55,t);camh(mix(mix((-.5,-2.3,.7),(0,-2.9,1.35),ease(t/.9)),(0,-2.3,1.6),k),(0,.9,1.52),27,t,.009+.05*math.exp(-abs(t-1.45)*8))
    return u
def i_map():
    M=D.map(skip=());c=nap(M.P(9.1,42.1,-2),0,'smirk',.34);lean(c);a=(M.P(9.0,43.2,.2),6.2,.80,.10);b=(M.P(9.1,42.1,.35),3.3,.62,.0);N=emp(M.P(9.1,42.05,M.top+.02));rg=tor((0,0,.02),.46,.035,Y_(2.8),N);H=hud(("1768: FRANCE GETS IT",.20,FRT(),.10,1.02),('1769: HE IS BORN!',.24,Y_(2.3),1.08,99),y=1.0)
    def u(p,t):
        N.scale=(1+.12*sin(t*9),)*3;k=pops(t,1.35,8);c.root.location=M.P(9.1,42.05,M.top-.9*(1-min(1,k))+.04*abs(sin(t*10))*(k>=1));hid(c.root,t<1.3);yes(c);c.idle(1.);c.mouth('open');titles(H,t);v=fly(a,b,(t-.25)/.6,.6);look(*v,t=t,amt=.007)
    return u
# ================================================================ JUNE 1940 (quiet), the tunnel
def mtns():
    rk=mat('dmt',(.12,.14,.20),.95,noise=6);w=mat('snw',(.72,.78,.90),.95,noise=5);[(cyl((x,y,h/2-.4),h*.74,h,rk,None,v=7,r2=.05),cyl((x,y,h*.78-.4),h*.74*.46,h*.46,w,None,v=7,r2=.02)) for x,y,h in((-4.6,13,5.6),(-1.2,16,7.2),(2.4,14,5.9),(5.4,16,6.4))]
def j_war():
    s=snowy();mtns();a=sold((-.62,1.15,0),.55,0,'flat',.90);b=sold((.66,1.30,0),-.55,1,'flat',.90);S_=puffs(6,.35);R_=mat('rkd',(.16,.17,.21),.95,noise=7);[sph((x,y,.05),(z,.5,z*.8),R_,None,seg=18) for x,y,z in((-1.5,2.2,.7),(1.6,2.4,.8))];[sph((x,.95,-.02),(.50,.34,.17),mat('snw',(.72,.78,.90),.95,noise=5),None,seg=18) for x in(-.62,.66)];sw=mat('snw',(.72,.78,.90),.95,noise=5);[(sph((0,.02,.76),(.34,.34,.07),sw,c.head,seg=18),[sph((d*.33,0,1.10),(.13,.15,.045),sw,c.body,seg=12) for d in(-1,1)]) for c in(a,b)];H=hud(('JUNE 1940',.38,WE(1.7),.10,.98),('A REAL WAR',.34,WE(1.7),1.05,1.80),('IN THESE MOUNTAINS',.22,WE(1.7),1.88,3.72),('SOLDIERS FREEZE',.27,WE(1.7),3.80,99),y=1.0)
    def u(p,t):
        fall(s,t*2.2);[(c.pose(la=(1.05,-.50),ra=(1.05,-.50),le=1.65,re=1.65,brow=.8,lid=.30,look=(d*.3,-.5),head=(.20,0,0),lean=.10),c.idle(.5),c.mouth('flat'),setattr(c.root.location,'x',-d*.64+.006*sin(t*34+d))) for c,d in((a,1),(b,-1))];puff(S_[:3],t,(-.50,.72,1.38),.25,.05,.7,.5);puff(S_[3:],t+.5,(.52,.85,1.38),.25,.05,.7,.5);titles(H,t);k=ease(t/5.4);camh(mix((0,-3.3,1.9),(0,-2.5,1.5),k),mix((0,1.6,1.65),(0,1.1,1.38),k),27,t,.003)
    return u
def miner(n,loc,rz,col,k=.78):
    c=nat(n,loc,rz,'flat',k);nohair(c);H=c.head;hair0(H,mat('wh',(.10,.05,.02),.6));h=mat('hm%d'%int(col[2]*99),col,.35);sph((0,.02,.56),(.41,.42,.30),h,H);cyl((0,-.02,.52),.45,.035,h,H,bev=.01);sph((0,-.40,.66),(.07,.05,.07),mat('hlp',(1,.92,.65),.3,emit=9),H,seg=14);pk=emp((0,-.05,-.46),c.arm[1 if rz>0 else 0]);cap((0,0,.20),(0,0,-.55),.026,OAK(),pk);tube([(-.24,0,-.44),(0,0,-.54),(.24,0,-.44)],.030,STEEL(),pk);return c,pk
def j_tun():
    W_((.02,.025,.05),.6,(.05,.06,.10));rk=mat('tnk',(.20,.18,.18),.95,noise=8);sn=mat('snw',(.72,.78,.90),.95,noise=5);r=random.Random(4);box((0,2.6,1.2),(12,.2,5),rk,None,bev=0);box((0,1.2,-.10),(12,3,.2),mat('tfl',(.15,.13,.12),.95,noise=10),None,bev=0)
    for i in range(16): x=-3.6+.48*i;sph((x,1.9,2.52+.10*r.random()),(.42,.8,.30),rk,None,seg=14)
    [(cap((x,2.2,0),(x,2.2,2.25),.06,OAK(),None),cap((x-.45,2.2,2.25),(x+.45,2.2,2.25),.06,OAK(),None)) for x in(-1.5,1.5)];WL=[(sph((0,0,0),(r.uniform(.17,.24),r.uniform(.2,.3),r.uniform(.14,.19)),rk,None,seg=12),(-.06+.16*(i%2),.95+.35*(i%3)/2,.14+.20*(i//2)*1.0),r.uniform(-1,1),r.uniform(.4,1.)) for i in range(22)]
    a,pa=miner('wk1',(-.86,1.0,0),.75,(.10,.45,.14));b,pb=miner('wk2',(.86,1.0,0),-.75,(.05,.14,.62));DS=puffs(14,.5);light((-2.4,-2.4,2.9),(-.2,1,1.1),300,.5,(1,.78,.48));light((2.4,-2.4,2.9),(.2,1,1.1),300,.5,(1,.84,.62));G_=light((0,1.8,1.3),(0,.6,1.1),10,.5,(1,.85,.55));H=hud(('22 YEARS LATER',.27,WE(1.8),.10,1.40),('THE SAME MOUNTAINS',.21,WE(1.8),1.48,2.36),('THEY MEET!',.40,Y_(2.3),2.60,99),y=1.0)
    def u(p,t):
        o=t>2.35;g=max(0,t-2.35)
        for x,(px,py,pz),vx,vz in WL: x.location=(px+vx*1.1*min(g,.45)*2,py+.25*min(g,.5),max(.06,pz+(.5*vz*g-9*g*g) if o else pz)) if g<1. or 1 else 0;x.rotation_euler=(g*3*vz,g*2*vx,0)
        for c,d,pk in((a,1,pa),(b,-1,pb)):
            hid(pk,o);h_=.5+.5*sin(t*11+(0 if d>0 else 1.5))
            if not o: c.pose(**{('ra' if d>0 else 'la'):(1.0+1.2*h_,-.05),('la' if d>0 else 'ra'):(1.0,-.1)},le=.4,re=.4,brow=-.3,look=(d*.5,0),lean=.10);c.mouth('flat')
            else: k=sm(2.55,2.9,t);c.root.location.x=-d*mix(.86,.52,k);c.pose(**{('ra' if d>0 else 'la'):(1.42+.10*sin(t*11),-.10),('la' if d>0 else 'ra'):(mix(1.0,2.5,k),.25)},le=.1,re=.1,brow=.5,look=(d*.6,.1));c.mouth('grin')
            c.idle(1.)
        for i,x in enumerate(DS): f=g*1.7-.02*i;x.location=(.7*sin(i*2.4)*(.4+f),.7+.3*cos(i*1.7),.4+1.3*((i*.37)%1)+.3*f) if 0<f<1 else (0,0,-9);x.scale=(.05+.16*f*(1-f)*2,)*3
        titles(H,t);camh(mix((.3,-2.4,1.25),(0,-2.9,1.5),ease(t/2.)),(0,1.0,1.35),28,t,.005+.03*math.exp(-abs(t-2.4)*7))
    return u
def j_end():
    s=snowy();mtns();rk=mat('dmt',(.12,.14,.20),.95,noise=6);[sph((x,4.2,y),(z,1.0,z*.9),rk,None,seg=20) for x,y,z in((-1.9,.6,1.3),(1.9,.6,1.3),(0,2.5,1.5))];tor((0,3.2,.85),.92,.13,mat('cnc',(.58,.57,.54),.85),None,(pi/2,0,0));cyl((0,3.3,.85),.86,.06,mat('tgl',(1,.66,.26),.4,emit=3.),None,(pi/2,0,0));light((0,2.9,1.0),(0,.4,0),90,.6,(1,.62,.28));box((0,1.0,.005),(1.5,5,.02),mat('asp',(.07,.07,.08),.9),None,bev=0);H=hud(('NEVER AGAIN',.34,WE(1.7),.15,99),y=.96)
    def u(p,t): fall(s,t+12);titles(H,t);camh(mix((.1,-2.3,1.2),(0,-2.7,1.3),ease(p)),(0,1.8,1.15),27,t,.003)
    return u
def m_end(): return D.end(.62,1.26,1.76,2.34)
CUTS=[(0,a_heist,'cut'),(4.72,a_room,'whip'),(8.25,b_vs,'whip'),(9.48,b_who,'cut'),(10.90,b_salty,'cut'),(14.35,c_sold,'whip'),(21.02,d_sea,'whip'),(26.76,e_sky,'whip'),(32.40,g_alps,'whip'),(34.82,g_toll,'cut'),(38.68,h_meet,'whip'),(43.76,h_notes,'cut'),(46.66,i_nap,'whip'),(49.04,i_map,'cut'),(51.16,j_war,'black'),(56.52,j_tun,'cut'),(60.10,j_end,'cut'),(61.60,m_end,'whip')]
END=64.9
