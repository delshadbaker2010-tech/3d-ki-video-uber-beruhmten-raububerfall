"""South Korea vs. Germany, a friendly debate on the 3D flag map: the empty goal of 2018, kimchi and sauerkraut, soldiers, tanks, money, K-pop stars in the army, the German submarine design, America on two phones, and the Korean nurses and miners who came to Germany in the 1960s. Generic figures, no real players or singers."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_du=_load('duel','duel.py');skr0=_du.skr;taeg=_du.taeg;am=_load('usa_mexico','usa_mexico/scenes.py').am;_ar=_load('arg_eng','arg_eng/scenes.py');ball_=_ar.ball_;goal_=_ar.goal_;stad=_ar.stad
NAT.update(kpa=('www',0),kpb=('kkk',0),nur=('www',0),min_=('bbb',0))
KOT=lambda:mat('kot',(.55,.78,1),.4,emit=2.2)
def sk_(loc,rz=0,mood='smirk',k=1.): return skr0(loc,rz,mood,k)
A_=dict(n='South Korea',t='SOUTH KOREA',h=.31,flag=('kr',{}),f=sk_,at=(127.9,37.3),view=(127.9,36.0,3.9,.74,.06),num=(128.3,32.15),col=KOT,pc='b',tk=(.20,.26,.16),k=.46,win=2.3)
B_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(10.2,51.9),view=(10.4,50.9,5.6,.74,.06),num=(10.3,44.8),col=DEY,pc='y',tk=(.20,.22,.17),k=.68,win=2.8)
D=Duel(A_,B_,(-2,142,28,60),.46,45.,((9.8,47.5,.24),(11.2,47.4,.26),(12.6,47.5,.24),(8.2,46.6,.26)))
# ================================================================ props
def gloves(c):
    for a in c.arm: sph((0,-.02,-.44),(.125,.115,.145),mat('glv',(.95,.45,.05),.6),a,seg=16)
def cabb(p=None,k=1.,face=True,c=(.42,.66,.22)):
    """cabbage with a face"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('cb%d'%int(c[0]*99),c,.6,noise=8);l=mat('cl%d'%int(c[0]*99),tuple(q*.72 for q in c),.65,noise=10);sph((0,0,0),(.42,.40,.40),m,e,seg=28)
    for i in range(7): a=i*.898+.3;sph((.25*cos(a),.25*sin(a)*.9+.04,-.10+.05*(i%2)),(.27,.24,.34),l if i%2 else m,e,rot=(-.35*sin(a),.35*cos(a),a),seg=18)
    if face:
        for d in(-1,1): sph((d*.15,-.42,.06),(.10,.06,.12),WHT(),e,seg=16);sph((d*.14,-.475,.055),(.045,.02,.06),BLK(),e,seg=12)
        sph((0,-.47,-.13),(.075,.03,.05),mat('mth',(.12,.01,.01),.6),e,seg=14)
    return e
def jar(txt,c,p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;cyl((0,0,.36),.33,.66,mat('jr%d'%int(c[1]*99),c,.35,noise=16),e,bev=.06);cyl((0,0,.36),.36,.74,mat('jgl',(.8,.9,.95),.05,alpha=.16),e,bev=.07);cyl((0,0,.78),.33,.12,G(),e,bev=.03);box((0,-.35,.36),(.62,.04,.24),PAP(),e,bev=.01);text(txt,(0,-.38,.355),.115 if len(txt)<8 else .085,BLK(),e,ext=.002);return e
def helmet_(H): m=mat('hlm',(.17,.22,.10),.7);lathe([(.50,.0),(.50,.05),(.43,.10),(.41,.26),(.30,.40),(.13,.47),(.01,.48)],m,H,36).location=(0,.04,.52)
# ================================================================ HOOK: 2018
def a_keep():
    A=Crowd(stad(True,75,6));goal_(4.6,1.5,1.9);g=ger((0,.8,0),0,'smirk',.96);gloves(g);tw=emp((0,0,-9));r=random.Random(4);[tor((0,0,0),.20,.012,mat('twd',(.55,.38,.16),.9),tw,(r.random()*3,r.random()*3,0)) for _ in range(9)];H=hud(('WORLD CUP 2018',.28,Y_(2.3),.10,1.48),('WHERE ARE YOU GOING?!',.19,WE(2.),1.55,3.08),('EMPTY!!',.60,RG(),3.16,99),y=1.0)
    def u(p,t):
        A(t,.14);k=sm(1.4,3.1,t);g.root.location=(1.1*k,mix(3.6,.35,ease(t/2.6)),.07*abs(sin(t*9)));g.root.rotation_euler=(0,.04*sin(t*9),.12*sin(t*4.5)+.4*k);g.pose(la=(.8*sin(t*9),.1),ra=(-.8*sin(t*9),.1),le=.6,re=.6,brow=.3,lid=.2);g.idle(1.);g.mouth('smirk');z=sm(2.95,3.2,t);tw.location=(mix(-1.3,1.4,(t-2.9)/.9),3.2,.22+.15*abs(sin(t*9))) if t>2.9 else (0,0,-9);tw.rotation_euler=(0,t*7,0)
        titles(H,t);camh(mix(mix((-1.0,-2.6,.7),(-.4,-3.2,1.5),ease(t/2.4)),(-.3,-.4,1.35),z),mix((.1,1.5,1.5),(0,4.2,1.25),z),27,t,.009+.04*math.exp(-abs(t-3.2)*8))
    return u
def a_goal():
    A=Crowd(stad(True,75,6));goal_(3.3,1.5,1.9);s=sk_((-.42,.5,0),0,'grin',.98);g=ger((1.3,-.2,0),0,'flat',.80);gloves(g);bl=ball_(.17);C=Conf(70,3,.8);H=hud(('SOUTH KOREA SAYS...',.215,KOT(),.03,.88),('THANK YOU!!',.38,WE(2.),.92,1.66),('GOOOAL!!',.52,RG(),1.72,99),y=1.0)
    def u(p,t):
        o=t>1.68;A(t,.28 if o else .12);k=min(1,max(0,(t-1.25)/.43));bl.location=(mix(.02,.35,k),mix(-.10,3.6,k),.17+.35*sin(pi*k));bl.rotation_euler=(-t*9 if k<1 else 0,0,0);w=t<1.2
        (s.pose(la=(.4,.1),ra=(2.2,-.35+.1*sin(t*14)),le=.3,re=.4,brow=.5) if w else (yes(s) if o else s.pose(la=(.9,.3),ra=(-.6,.2),le=.5,re=.5,brow=-.3)));s.root.rotation_euler=(0,0,0 if w or t>1.9 else 2.6);s.root.location.z=.20*abs(sin(t*10))*o;s.idle(1.);s.mouth('grin' if t<.6 else 'open')
        g.root.rotation_euler=(0,0,.4 if t<1.3 else 2.6);g.pose(la=(.4,.1),ra=(.4,.1),le=.4,re=.4) if t<1.3 else g.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9);g.idle(1.);g.mouth('flat');C(t,1.7) if o else C(0,9);titles(H,t);camh(mix((-.9,-2.5,.8),(0,-3.0,1.7),ease(t/1.3)),(.05,.9,1.5),27,t,.009+.06*math.exp(-abs(t-1.70)*8))
    return u
def a_out():
    W_((.10,.12,.18),.8);floor((.20,.22,.28),.5);box((0,3.2,2),(12,.1,6),mat('wtl',(.16,.20,.30),.7),None,bev=0);dr=emp((0,3.0,0));box((0,0,1.35),(1.9,.10,2.7),mat('dfr',(.75,.60,.12),.4,.4),dr,bev=.03);box((0,-.03,1.28),(1.55,.10,2.45),mat('dlt',(.85,.92,1),.4,emit=2.6),dr,bev=0);box((0,-.10,2.92),(1.1,.10,.38),mat('exg',(.03,.35,.10),.5),dr,bev=.02);text('EXIT',(0,-.16,2.92),.26,mat('exl',(.5,1,.6),.4,emit=2.6),dr,ext=.004);g=ger((0,.6,0),0,'flat',.96);gloves(g);tr=sweat(g);su=emp((0,0,0));box((0,0,.34),(.56,.24,.50),mat('sui',(.40,.20,.07),.7),su,bev=.05);tor((0,0,.62),.10,.025,BLK(),su,(pi/2,0,0));key3((0,.6,1.4),1.1);H=hud(('THE CHAMPIONS?',.30,Y_(2.3),.03,.68),('OUT!!',.72,RG(),.74,1.20),('BRO...',.50,WE(2.),1.24,99),y=1.0)
    def u(p,t):
        k=sm(.75,1.9,t);g.root.location=(0,.6+1.7*k,.05*abs(sin(t*11))*(k>0));g.root.rotation_euler=(0,0,pi*sm(.68,.86,t));g.pose(la=(.3,.05),ra=(.3,.05),le=.1,re=.1,brow=.9,lid=.35,look=(0,-.6));g.idle(1.);g.mouth('flat');drip(tr,t);su.location=(-.62,.55+1.7*k,.05*abs(sin(t*11+1))*(k>0));titles(H,t);camh(mix((0,-1.7,1.8),(0,-2.9,1.5),sm(.6,.9,t)),(0,.9,1.55),27,t,.006+.06*math.exp(-abs(t-.78)*8))
    return u
def b_vs(): return D.vs(.05,1.06,.86)
def b_who(): return D.who()
def b_cab():
    room((.30,.22,.10));box((0,.45,.42),(2.9,.8,.84),mat('ktb',(.45,.24,.09),.6,noise=5),None,bev=.04);a=sk_((-.72,1.05,0),.25,'grin',.96);b=ger((.72,1.05,0),-.25,'grin',.96);j=jar('KIMCHI',(.80,.16,.05),None,.86);q=jar('SAUERKRAUT',(.86,.80,.48),None,.86);cb=cabb(None,1.15);C=Conf(40,5,.8);key3((0,.9,1.5),1.25);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.84),('BESTIES!',.46,Y_(2.3),.92,1.74),('KIMCHI',.54,RG(),2.10,2.50),('VS. SAUERKRAUT',.28,Y_(2.3),2.54,3.30),('WAIT...',.50,WE(2.),3.36,4.18),("BOTH CABBAGE?!",.285,GG(),4.24,99),y=1.0)
    def u(p,t):
        o=t>4.15;f=t<1.85
        for c,d in((a,1),(b,-1)):
            (c.pose(**{('ra' if d>0 else 'la'):(1.5,-.10+.05*sin(t*12)),('la' if d>0 else 'ra'):(1.0,-.1)},le=.3,re=.3,brow=.4,look=(d*.8,0)) if f else (c.pose(la=(1.3,-.4),ra=(1.3,-.4),le=1.3,re=1.3,brow=-.7,lid=.2,look=(d*.9,0)) if t<3.3 else c.pose(la=(.9,-.35),ra=(.9,-.35),le=1.7,re=1.7,brow=.9,look=(d*.6,-.7))));c.root.location.z=.34;c.idle(1.);c.mouth('grin' if f else ('flat' if t<3.3 or not o else 'open'));c.root.rotation_euler=(0,0,d*(.5 if f else .2))
        k1,k2=ease((t-2.05)/.16),ease((t-2.45)/.16);h=1.6*sm(3.95,4.15,t);j.location=(-.60-h,.35,.84+2.4*(1-k1)) if t>2.05 else (0,0,-9);q.location=(.60+h,.35,.84+2.4*(1-k2)) if t>2.45 else (0,0,-9);j.rotation_euler=(0,.05*sin(t*14)*(t<3.3),.15);q.rotation_euler=(0,-.05*sin(t*14)*(t<3.3),-.15);z=pops(t,4.15,8);cb.scale=(1.15*z,)*3;cb.location=(0,.25,1.30+.10*abs(sin(t*9)));cb.rotation_euler=(0,.10*sin(t*11),.2*sin(t*5));C(t,4.2) if o else C(0,9)
        titles(H,t);camh(mix(mix((-1.0,-2.1,1.4),(0,-2.9,1.7),ease(t/1.6)),(0,-2.45,1.75),sm(3.2,4.2,t)),(0,.7,1.68),27,t,.008+.05*math.exp(-abs(t-4.2)*8)+.03*math.exp(-abs(t-2.2)*8)+.03*math.exp(-abs(t-2.6)*8))
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.44),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.50,3.95)],kind='pawn',n=13,d=.50,ps=.62,ts=1.5,dt=.08,vals=['60,000','120,000','185,000'],tv=3.0,ns=.38,ne=4.1),dict(i=0,t=4.15,tt=[('SOUTH KOREA',.31,KOT(),4.18,7.50)],kind='pawn',n=32,d=.21,ps=.36,ts=4.5,dt=.06,vals=['150,000','300,000','450,000'],tv=6.35,nz=.25,ns=.25,ne=7.6)],(7.65,'1 : 0 KOREA!',.38,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.28),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.36,2.70)],kind='tank',n=5,d=.60,k=.85,ts=1.5,dt=.10,vals=['100','200','300'],tv=2.20,ns=.52,ne=2.8),dict(i=0,t=2.90,tt=[('SOUTH KOREA',.31,KOT(),2.94,3.90),('ABOUT 2,000!!',.33,WE(2.),3.98,5.25)],kind='tank',n=26,d=.25,k=.42,ts=3.1,dt=.05,vals=['500','1,000','2,000'],tv=4.05,nz=.25,ns=.34,ne=5.3)],(5.38,'2 : 0',.70,0))
def e_money(): return D.count(('ROUND 3: MONEY',.27,Y_(2.3),.05,1.55),[dict(i=0,t=0,tt=[('SOUTH KOREA',.31,KOT(),1.62,2.70),('$50 BILLION',.37,Y_(2.4),2.76,3.95)],kind='coin',n=20,cols=4,org=(128.0,35.6),ts=1.8,dt=.05,k=.34),dict(i=1,t=4.05,tt=[('GERMANY',.42,DEY(),4.10,4.85),('$100 BILLION+',.33,Y_(2.4),4.92,6.25)],kind='coin',n=54,cols=6,org=(11.6,50.2),ts=4.2,dt=.03,k=.56)],(6.38,'2 : 1',.70,1))
# ================================================================ STRATEGY
def g_serve():
    M=D.map();a=sk_(M.P(127.9,37.35,M.top),0,'smirk',.50);lean(a);helmet_(a.head);V=M.grid('South Korea',.16,[M.P(127.9,37.3,M.top)],.26);R=[(pawn('b',v,.20),v,1.25+.9*i/len(V)) for i,v in enumerate(V)];H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.12),('ALMOST EVERY MAN',.25,KOT(),1.20,3.05),('HAS TO SERVE!!',.31,WE(2.),3.12,99));T=M.P(127.9,36.2,.25)
    def u(p,t):
        for q,v,d in R: q.scale=(.20*pops(t,d,9),)*3;q.location=v+Vector((0,0,.05*abs(sin(t*8+v[1]*3))))
        a.pose(la=(.1,.03),ra=(2.1,-.62),le=.1,re=1.6,brow=-.2) if t>1.2 else fists(a,t,0,1);a.idle(1.);a.mouth('flat');titles(H,t);k=ease(t/3.6);look(T,mix(9.5,3.5,ease(t/1.3))-.3*k,mix(.95,.66,ease(t/1.3)),mix(-.5,.25,k),t=t,amt=.008)
    return u
def g_kpop():
    W_((.03,.01,.07),.6);floor((.10,.05,.18),.15);LB=[]
    for i in range(5): m=mat('ld%d'%i,((1,.1,.5),(.2,.6,1),(1,.8,.1),(.3,1,.5),(.7,.3,1))[i],.4,emit=5);LB.append(box((-2.+1.*i,3.0,1.9),(.10,.05,3.4),m,None,bev=.02))
    st=box((0,1.5,.10),(4.2,3.0,.20),mat('stg2',(.06,.05,.10),.2),None,bev=.03);hc=((.95,.35,.60),(.25,.55,.95),(.92,.90,.86));K_=[]
    for i,(x,y,kk) in enumerate(((0,.45,.98),(-.82,1.15,.92),(.82,1.15,.92))):
        c=nat('kpb' if i==0 else 'kpa',(x,y,.2),0,'smirk',kk);H=c.head;h=mat('kh%d'%i,hc[i],.30);_hr=[o for o in list(H.children_recursive) if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('nh')];[bpy.data.objects.remove(o) for o in _hr];sph((0,.06,.46),(.385,.34,.34),h,H,seg=36);F=emp((0,-.10,.66),H);[sph((-.22+.11*j,-.10,-.02+.03*sin(j)),(.095,.20,.12),h,F,rot=(.5,.18*(j-2),.3)) for j in range(5)];w=emp((0,0,0),H);helmet_(w);tor((0,0,1.17),.15,.028,G(),c.body);K_.append((c,F,w,i,x,y))
    S_=[sph((0,0,-9),(.035,)*3,WE(3.),None,seg=8) for _ in range(16)];L=[light((x,-2.2,3.4),(0,.8,1.3),300,.5,c) for x,c in((-2.2,(1,.35,.75)),(2.2,(.35,.65,1)))];light((0,-3,2.6),(0,.8,1.4),260,.6,(1,.95,.9));H=hud(('EVEN K-POP STARS!',.245,mat('kpt',(1,.45,.75),.4,emit=2.2),.05,1.48),('BEATEN BY...',.36,WE(2.),1.54,3.12),('A BOY BAND?!',.34,RG(),3.20,3.90),('WITH PERFECT HAIR!!',.215,Y_(2.3),3.96,99),y=1.0)
    def u(p,t):
        o=t>3.85
        for i,b in enumerate(LB): b.scale=(1,1,.55+.45*abs(sin(t*7+i*1.3)))
        for c,F,w,i,x,y in K_:
            hid(w,t>1.5);s=sin(t*8.5);(c.pose(la=(.1,.03),ra=(2.1,-.62),le=.1,re=1.6,brow=-.2) if t<1.45 else (c.pose(la=(1.3+.9*s,.35),ra=(1.3-.9*s,.35),le=.7,re=.7,brow=.3,lid=.15) if not o else c.pose(la=(.5,.35),ra=(2.35,-.50),le=.9,re=1.1,brow=.4,lid=.25)));c.root.location=(x+.10*s*(1.45<t<3.85),y,.2+.07*abs(s)*(t>1.45));c.root.rotation_euler=(0,.10*s*(1.45<t<3.85),0 if not o else .25*sin(t*3));F.rotation_euler=(.35*sin(t*9+i)*o,0,.15*sin(t*7)*o);c.idle(1.);c.mouth('flat' if t<1.45 else ('open' if sin(t*10+i)>.2 and not o else 'smirk'))
        for i,q in enumerate(S_): f=(t*1.3+i/16)%1;q.location=(1.3*sin(i*2.4),.3+.4*cos(i),1.5+.9*((i*5%16)/16)) if o else (0,0,-9);q.scale=(.035*sin(pi*f)+.001,)*3
        titles(H,t);k=sm(3.8,4.05,t);camh(mix(mix((-1.3,-2.3,.8),(.5,-3.0,1.5),ease(t/3.4)),(0,-1.55,1.95),k),mix((0,.8,1.5),(0,.5,1.85),k),27,t,.010+.04*math.exp(-abs(t-1.5)*8)+.04*math.exp(-abs(t-3.9)*8))
    return u
def g_sub():
    W_((.34,.50,.68),1.,(.90,.84,.72));clouds(18,10,5,(.95,.93,.90));s=Sea(cy=15.5,w=44,d=28,amp=.05);box((0,-.6,-.05),(20,4.6,.30),mat('qay',(.33,.31,.29),.95,noise=6),None,bev=.02);M=emp((0,0,0));submarine(M,1.05);N=[]
    for i,(x,y) in enumerate(((-1.5,5.4),(1.5,5.8),(-3.0,8.),(0,8.6),(3.1,8.4),(-1.6,11.),(1.8,11.4))): e=emp((0,0,0));submarine(e,.95);N.append((e,x,y,i))
    g=ger((.72,.55,.10),-.25,'grin',.92);k_=sk_((-.72,.55,.10),.25,'smirk',.92);bp=emp((0,.10,1.20));box((0,0,0),(.92,.03,.62),mat('blp',(.03,.16,.45),.7),bp,bev=.01);sph((0,-.025,0),(.32,.01,.085),WE(1.1),bp,seg=20);box((.05,-.025,.11),(.13,.012,.11),WE(1.1),bp,bev=0);[box((-.38+.19*i,-.02,-.22),(.10,.01,.015),WE(1.),bp,bev=0) for i in range(5)];BL=[box((0,0,-9),(.24,.01,.12),mat('bll',(.20,.55,.22),.7),None,bev=0) for _ in range(9)];light((-3,-4,5),(0,1,1.2),720,.8,(1,.93,.78));light((3,-3,3),(0,1,1.2),260,.8,(.7,.82,1));H=hud(('GERMAN SUBMARINES!',.225,BLK(),.10,2.00),('SO GOOD...',.44,BLK(),2.06,2.56),('KOREA BOUGHT THE DESIGN',.175,RDK(),2.62,3.88),('AWKWARD!!',.43,RDK(),3.95,99),y=1.0)
    def u(p,t):
        s.set(t);o=t>2.55;M.location=(0,3.7,mix(-.9,.12,ease((t-.2)/.9))+.03*sin(t*3));M.rotation_euler=(0,0,.5)
        for e,x,y,i in N: e.location=(x,y,mix(-1.6,.10,ease((t-2.9-.07*i)/.3))+.03*sin(t*3+i));e.rotation_euler=(0,0,.5)
        k=sm(2.6,3.0,t);bp.location=(mix(.42,-.42,k),.08,1.28);bp.rotation_euler=(0,.06*sin(t*6),0);hid(bp,t<1.95)
        (g.pose(la=(1.15,.55),ra=(.4,.1),le=.3,re=.3,brow=.4) if t<1.95 else (g.pose(la=(1.2,-.25),ra=(1.2,-.25),le=1.,re=1.,brow=.3,look=(-.4,-.4)) if t<3.9 else g.pose(la=(.4,.1),ra=(2.3,-.5),le=.4,re=1.5,brow=.9,look=(-.9,0))));(cross_(k_,brow=.2) if t<2.6 else k_.pose(la=(1.2,-.25),ra=(1.2,-.25),le=1.,re=1.,brow=.4))
        for c in(g,k_): c.idle(1.)
        g.mouth('open' if t<1.9 and sin(t*12)>0 else ('grin' if t<3.9 else 'flat'));k_.mouth('smirk' if t<2.6 else 'grin')
        for i,q in enumerate(BL): f=(t*1.1+i/9)%1;q.location=(mix(-.5,.6,f),.25,1.05+.6*sin(pi*f)) if 2.6<t<3.9 else (0,0,-9);q.rotation_euler=(t*5+i,t*3+i,i)
        titles(H,t);camh(mix(mix((1.2,-2.2,1.0),(0,-3.0,1.8),ease(t/2.)),(0,-2.9,2.15),sm(2.5,3.1,t)),(0,.9,1.55),27,t,.008+.04*math.exp(-abs(t-3.98)*8))
    return u
# ================================================================ PARTNERS
def h_call():
    room((.06,.09,.24));a=sk_((-.86,.45,0),.35,'open',.84);c=ger((.86,.45,0),-.35,'open',.84);[handset(q,1,False) for q in(a,c)];m=am((0,1.15,0),0,'flat',1.0);P=[emp((0,-.07,-.38),m.arm[i]) for i in(0,1)];PS=[]
    for q in P: box((0,0,-.06),(.15,.03,.30),BLK(),q,bev=.02);PS.append((box((0,-.017,-.06),(.12,.004,.24),mat('scr',(.25,.75,1),.3,emit=1.6),q,bev=0),box((0,-.019,-.06),(.12,.004,.24),mat('scr2',(1,.15,.08),.3,emit=2.),q,bev=0)))
    HD=[text('HOLD',(x,.7,2.45),.17,RG(),None,ext=.01) for x in(-.62,.62)];NT=[emp((0,0,-9)) for _ in range(6)];[(sph((0,0,0),(.05,.03,.04),Y_(2.),q,seg=12),cap((.045,0,0),(.045,0,.18),.010,Y_(2.),q)) for q in NT];key3((0,.8,1.5),1.25);H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.66),('KOREA CALLS...',.30,KOT(),.72,1.48),('AMERICA!',.46,WE(2.),1.54,2.08),('GERMANY CALLS...',.26,DEY(),2.14,2.84),('ALSO AMERICA?!',.285,RG(),2.90,3.62),('BOTH ON HOLD!!',.30,WE(2.),3.70,99),y=1.05)
    def u(p,t):
        o=t>4.15
        for q,d,on in((a,1,.7<t<2.1),(c,-1,t>2.1)): q.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if not o else .9,look=(d*.8,0));q.idle(1.);q.mouth('open' if on and not o and sin(t*15)>-.2 else 'flat')
        l,r=t>1.5,t>2.85;m.pose(la=(1.9 if l else .3,-.05 if l else .1),ra=(1.9 if r else .3,-.05 if r else .1),le=1.0 if l else .1,re=1.0 if r else .1,brow=.2 if not o else -.1,lid=0 if not o else .45,look=((0 if not r else .8*(1 if sin(t*7)>0 else -1)) if not o else 0,0));m.idle(1.);m.mouth('flat' if not o else 'smirk')
        for i,(g1,g2) in enumerate(PS): hid(g1,o);hid(g2,not o)
        for i,x in enumerate(HD): x.scale=(pops(t,4.2+.12*i,9),)*3
        for i,q in enumerate(NT): f=(t*.8+i/6)%1;q.location=(.95*sin(i*2.6),.6,1.5+1.0*f) if o else (0,0,-9);q.rotation_euler=(0,.3*sin(t*6+i),0)
        titles(H,t);camh(mix(mix((-1.2,-2.1,1.3),(.3,-2.8,1.6),ease(t/2.6)),(0,-2.5,1.65),sm(3.4,3.8,t)),(0,.8,1.5),27,t,.008+.04*math.exp(-abs(t-1.56)*8)+.05*math.exp(-abs(t-2.95)*8)+.04*math.exp(-abs(t-4.2)*8))
    return u
# ================================================================ PLOT TWIST: the 1960s
def i_60():
    W_((.22,.20,.26),.9,(.95,.66,.42));clouds(16,10,5,(.96,.74,.58));box((0,8,-.05),(30,30,.1),mat('pfl',(.24,.20,.17),.95,noise=9),None,bev=0);br=mat('brk6',(.42,.16,.09),.9,noise=9);wn=mat('win6',(1,.78,.40),.4,emit=1.8);r=random.Random(3)
    for x,y,w,h in((-2.5,5.2,1.7,1.9),(2.7,5.0,1.8,2.1),(-4.6,6.4,1.7,2.3),(4.7,6.6,1.6,1.9)): box((x,y,h/2),(w,1.4,h),br,None,bev=.02);[box((x-w*.28+w*.28*i,y-.72,.55+.62*j),(.24,.03,.34),wn,None,bev=0) for i in range(3) for j in range(int(h/.75))]
    hs=emp((-1.15,3.6,0));box((0,0,.85),(1.3,1.0,1.7),WHT(),hs,bev=.02);box((0,-.52,1.35),(.34,.03,.10),RED(),hs,bev=0);box((0,-.52,1.35),(.10,.03,.34),RED(),hs,bev=0);[box((d*.38,-.52,.75),(.26,.03,.34),wn,hs,bev=0) for d in(-1,1)];tw=emp((1.25,3.9,0));st=mat('stl6',(.16,.18,.20),.6,.5)
    for d in(-1,1): cap((d*.42,0,0),(d*.12,0,2.3),.045,st,tw);cap((d*.42,0,.7),(-d*.24,0,1.5),.025,st,tw)
    wh=emp((0,-.05,2.35),tw);tor((0,0,0),.34,.04,st,wh,(pi/2,0,0));[cap((-.33*cos(a),0,-.33*sin(a)),(.33*cos(a),0,.33*sin(a)),.018,st,wh) for a in(0,1.05,2.1)]
    g=ger((0,1.1,0),0,'flat',.94);n=nat('nur',(-1.0,.45,0),.3,'smirk',.90);m=nat('min_',(1.0,.45,0),-.3,'smirk',.90)
    for c in(n,m):
        for o in list(c.head.children_recursive):
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('nh'): bpy.data.objects.remove(o)
        sph((0,.07,.44),(.385,.35,.35),mat('khb',(.015,.011,.010),.4),c.head,seg=32)
    sph((0,.18,.20),(.39,.27,.34),mat('khb',(.015,.011,.010),.4),n.head,seg=28);box((0,-.10,.78),(.46,.18,.17),WHT(),n.head,bev=.05);box((0,-.20,.79),(.12,.02,.04),RED(),n.head,bev=0);box((0,-.20,.79),(.04,.02,.12),RED(),n.head,bev=0);hm=mat('mhl',(.90,.66,.10),.5);lathe([(.50,.0),(.44,.06),(.41,.22),(.28,.36),(.01,.40)],hm,m.head,32).location=(0,.03,.55);cyl((0,-.42,.70),.075,.07,mat('mlp',(1,.95,.75),.3,emit=5),m.head,(pi/2,0,0));SC=[]
    for d in(-1,1): e=emp((0,0,0));box((0,0,.20),(.40,.18,.34),mat('kf6',(.36,.19,.08),.8),e,bev=.04);tor((0,0,.40),.07,.018,BLK(),e,(pi/2,0,0));SC.append((e,d))
    dr=sweat(g);light((-3,-4,4.5),(0,.9,1.3),560,.7,(1,.82,.58));light((3,-3,3),(0,.9,1.3),260,.8,(.75,.8,1));H=hud(('PLOT TWIST...',.33,Y_(2.3),.35,1.10),('THE 1960s',.42,WE(2.),1.16,2.10),('GERMANY NEEDS HELP',.225,WE(2.),2.16,3.28),('KOREAN NURSES',.29,KOT(),3.36,4.62),('AND MINERS',.36,Y_(2.3),4.68,5.28),('HELP BUILD IT UP',.25,WE(2.),5.34,99),y=1.0)
    def u(p,t):
        k=ease((t-3.2)/1.1);k2=ease((t-4.2)/.8);o=t>5.2;wh.rotation_euler=(0,t*1.2*(t>4.6),0)
        n.root.location=(mix(-3.2,-.86,k),.45,.06*abs(sin(t*10))*(0<k<1));m.root.location=(mix(3.2,.86,k2),.45,.06*abs(sin(t*10))*(0<k2<1))
        for (e,d),c in zip(SC,(n,m)): e.location=(c.root.location.x+d*.46,.30,0)
        g.pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.5,re=1.5,brow=.9,look=(0,-.3)) if t<3.5 else g.pose(la=(2.2+.15*sin(t*9),.45),ra=(2.2-.15*sin(t*9),.45),le=.3,re=.3,brow=.4)
        for c,d in((n,1),(m,-1)): c.pose(**{('ra' if d>0 else 'la'):(.2,.05),('la' if d>0 else 'ra'):(2.2+.2*sin(t*9),.2)},le=.3,re=.3,brow=.3,look=(d*.5,0)) if not o else c.pose(la=(1.0,-.35),ra=(1.0,-.35),le=1.4,re=1.4,brow=.3)
        for c in(g,n,m): c.idle(1.)
        g.mouth('flat' if t<3.5 else 'grin');n.mouth('smirk');m.mouth('smirk');drip(dr,t-2.3) if t<3.4 else drip(dr,-1);titles(H,t);camh(mix(mix((-.8,-1.8,1.5),(0,-2.3,1.6),ease(t/2.2)),(0,-3.1,1.65),sm(3.1,3.9,t)),(0,.9,1.55),27,t,.005)
    return u
# ================================================================ SERIOUS PART
def j_end():
    W_((.08,.07,.17),.8,(.90,.45,.22));clouds(16,9,4,(.92,.52,.40));lawn((.13,.19,.08));sph((1.0,26,1.8),(1.8,.1,1.8),mat('snn',(1,.50,.16),.5,emit=3.),None);a=sk_((-.44,.75,0),.3,'smirk',.95);b=ger((.44,.75,0),-.3,'smirk',.95);light((-2.4,-2.4,3.2),(0,.8,1.2),320,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.8,1.2),200,.7,(.65,.72,1));H=hud(('REAL STRENGTH',.29,WE(1.7),.10,1.02),('NOBODY NEEDS THIS WAR',.20,WE(1.7),1.08,99),y=.96)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(1.22+.05*sin(t*6),-.16),('la' if d>0 else 'ra'):(.3,.08)},le=.8,re=.8,brow=.3,look=(d*.7,0));c.idle(1.);c.mouth('smirk')
        titles(H,t);camh(mix((-.4,-2.5,1.4),(.2,-2.8,1.5),ease(p)),(0,.75,1.58),27,t,.003)
    return u
def m_end(): return D.end(.48,1.23,2.04,2.54)
CUTS=[(0,a_keep,'cut'),(3.64,a_goal,'cut'),(5.86,a_out,'cut'),(7.80,b_vs,'whip'),(10.05,b_who,'cut'),(10.84,b_cab,'cut'),(15.92,c_sold,'whip'),(25.00,d_tank,'whip'),(31.52,e_money,'whip'),(39.00,g_serve,'whip'),(42.72,g_kpop,'cut'),(47.88,g_sub,'cut'),(52.44,h_call,'whip'),(57.56,i_60,'cut'),(63.90,j_end,'black'),(66.08,m_end,'whip')]
END=69.7
