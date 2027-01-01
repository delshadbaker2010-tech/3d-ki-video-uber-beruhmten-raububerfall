"""Norway vs. Finland, a friendly debate on the 3D flag map: the mountain top some Norwegians wanted to give Finland for its 100th birthday (the constitution said no), soldiers with reserves, big guns, stealth jets, skis, two best friends on a busy line, and autumn 1944, when homes burned on both sides of the border. The last part is quiet. Generic figures."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nor=_load('swe_nor','swe_nor/scenes.py').nor;_f=_load('fin_swe','fin_swe/scenes.py');fin=_f.fin;child=_f.child;grown=_f.grown;winter=_f.winter;pine=_f.pine;home=_f.home;_g=_load('gbr_ger','gbr_ger/scenes.py');snowy=_g.snowy;fall=_g.fall;puffs=_g.puffs;puff=_g.puff
INK=lambda:mat('ink',(.010,.010,.013),.95);NOT=lambda:mat('not_',(1,.30,.25),.4,emit=2.3);FIT=lambda:mat('fit',(.42,.70,1),.4,emit=2.2)
BDK=lambda:mat('bdk',(.02,.08,.45),.7)
A_=dict(n='Norway',t='NORWAY',h=.44,flag=('no',{'panel':1}),f=nor,at=(8.9,61.4),view=(12.4,62.8,7.8,.80,.08),num=(2.0,64.6),col=NOT,pc='y',tk=(.18,.24,.20),k=.80,win=3.2)
B_=dict(n='Finland',t='FINLAND',h=.42,flag=('fi',{}),f=fin,at=(25.8,65.2),view=(25.6,64.0,7.4,.80,-.05),num=(17.6,61.3),col=FIT,pc='s',tk=(.20,.26,.18),k=.78,win=3.2)
_n=gm.data()['Norway'];_n[:]=[q for q in _n if min(v[1] for v in q)<72]
PK=((8.2,60.4,.28),(9.8,60.3,.22),(7.0,61.9,.24),(12.6,63.9,.26),(13.8,65.6,.28),(16.6,67.6,.30),(21.25,69.25,.34))
D=Duel(A_,B_,(-4,42,53,73),.44,63.5,PK)
def mount(p=None,k=1.,bow=True):
    """snowy mountain, one unit high, with a gift ribbon"""
    e=emp((0,0,0),p);e.scale=(k,)*3;r=mat('mrk',(.27,.25,.26),.95,noise=9);s=mat('msn',(.90,.93,.98),.85);cyl((0,0,.5),.80,1.,r,e,v=9,r2=.05);cyl((0,0,.795),.40,.46,s,e,v=9,r2=.035);[cyl((.52*cos(a),.52*sin(a),.24),.34,.5,r,e,v=7,r2=.04) for a in(.3,2.4,4.2,5.5)]
    if bow:
        m=mat('rbn',(.80,.02,.05),.4);[tube([(.84*cos(a),.84*sin(a),0),(.47*cos(a),.47*sin(a),.5),(.10*cos(a),.10*sin(a),1.0)],.045,m,e) for a in(-pi/2-.5,-pi/2+.5,pi/2)];[tor((d*.17,-.02,1.12),.13,.045,m,e,(pi/2,0,d*.35)) for d in(-1,1)];sph((0,-.03,1.06),(.07,.07,.07),m,e,seg=14)
    return e
def phat(c,col=(.95,.70,.05)): m=mat('pht%d'%int(col[1]*99),col,.6);cyl((0,-.02,1.05),.21,.46,m,c.head,r2=.012);sph((0,-.02,1.29),(.07,)*3,WHT(),c.head,seg=12);[sph((.17*cos(a)*(1-.35*j),-.02+.17*sin(a)*(1-.35*j),.90+.13*j),(.030,)*3,mat('phd',(.85,.03,.05),.6),c.head,seg=8) for j in range(2) for a in[i*pi/3+j*.5 for i in range(6)]]
# ================================================================ HOOK: the birthday mountain
def a_gift():
    winter();[pine(x,y,k) for x,y,k in((-2.3,4.2,1.2),(2.4,4.4,1.3),(-3.2,6,1.5),(3.3,6.2,1.5))];a=nor((-.62,1.15,0),.3,'grin',.88);b=fin((.80,.95,0),-.35,'flat',.84);M_=mount(None,.80);phat(b);DS=puffs(14,.7);C=Conf(60,6,.8);light((-4,-5,6),(0,1,1),850,1.,(1,.94,.84));H=hud(('NORWAY HAS A GIFT',.245,INK(),.05,1.60),('A MOUNTAIN?!',.345,RDK(),1.66,2.60),('HAPPY BIRTHDAY!!',.27,BDK(),2.66,99),y=1.0)
    def u(p,t):
        k=ease((t-1.45)/.28);M_.location=(mix(-.62,.14,k),mix(1.15,.70,k),mix(1.92+.03*sin(t*22),0,k*k));M_.scale=(mix(.62,.72,k)*(1+.14*math.exp(-abs(t-1.76)*9)*(t>1.7)),)*2+(mix(.62,.72,k)*(1-.18*math.exp(-abs(t-1.76)*9)*(t>1.7)),);q=t-1.74
        for i,x in enumerate(DS): f=q*1.2;an=i*.449;x.location=(.14+(.5+.7*f)*cos(an),.7+(.4+.5*f)*sin(an),.10+.2*f) if 0<f<1 else (0,0,-9);x.scale=(.15*(1-f)+.02,)*3
        a.root.location.x=-.62+.04*sin(t*20)*(t<1.45);a.pose(la=(2.9,.10),ra=(2.9,.10),le=.15,re=.15,brow=-.5,lid=.2) if t<1.6 else a.pose(la=(1.3,.8),ra=(1.3,.8),le=.4,re=.4,brow=.4,look=(.6,0));b.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.3,look=(-.8,.5)) if t<1.6 else b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(-.7,-.3));[c.idle(1.) for c in(a,b)];a.mouth('flat' if t<1.5 else 'grin');b.mouth('flat' if t<1.6 else 'open');C(t,2.6) if t>2.6 else C(0,9);titles(H,t);camh(mix((1.0,-2.3,.9),(0,-3.0,1.55),ease(t/1.3)),mix((-.2,1.1,1.6),(.05,.95,1.28),ease(t/1.3)),28,t,.009+.07*math.exp(-abs(t-1.76)*8))
    return u
def a_sock():
    W_((.10,.07,.16),.9,(.40,.28,.46));floor((.20,.13,.26),.4);box((0,2.6,2),(9,.1,6),mat('wl5',(.30,.17,.38),.85),None,bev=0);c=child('k_b',(0,.95,0),0,'flat',1.0,0);c.pose();[sph((x,2.35,2.1+.25*(i%2)),(.24,.24,.30),mat('bal%d'%i,q,.3),None,seg=20) for i,(x,q) in enumerate(((-1.1,(.85,.05,.08)),(-.55,(.95,.65,.05)),(.6,(.05,.35,.75)),(1.15,(.08,.55,.15))))];SK=emp((0,0,0));SK.scale=(.72,)*3
    for d in(-1,1):
        m=mat('skk',(.45,.47,.50),.95,noise=20);e=emp((d*.15,0,0),SK,(0,-d*.06,0));cap((0,0,0),(0,0,-.34),.085,m,e);cap((0,0,-.34),(0,-.19,-.42),.080,m,e);tor((0,0,.02),.085,.025,mat('skr',(.60,.05,.05),.9),e)
    light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.86,.70));light((2.4,-2.2,2.6),(0,.9,1.2),240,.5,(.7,.8,1));H=hud(('ME?',.55,WE(2.),.05,.34),('SOCKS.',.58,Y_(2.3),.40,99),y=1.0)
    def u(p,t): c.pose(la=(1.55,.05),ra=(1.55,.05),le=.15,re=.15,brow=.6,lid=.35,look=(0,-.4) if t<.8 else (0,0));c.idle(.6);c.mouth('flat');SK.location=(0,.20,1.02+.01*sin(t*6));SK.rotation_euler=(.08*sin(t*5),0,0);titles(H,t);camh(mix((0,-2.3,1.35),(0,-1.75,1.25),ease(p)),(0,.9,1.15),28,t,.005)
    return u
def a_move():
    """the border line slides over the top"""
    winter();M_=mount(None,2.3,False);M_.location=(0,3.0,-.05);rd=mat('bln',(1,.06,.04),.4,emit=3.);n=34;DT=[sph((0,0,-9),(.055,)*3,rd,None,seg=10) for _ in range(n)];FN=emp((0,3.0,2.22));cyl((0,0,.36),.025,.72,STEEL(),FN);NF=emp((0,0,0),FN);FF=emp((0,0,0),FN)
    for e,bg,cr,c2 in((NF,(.65,.02,.04),(.92,.92,.92),(.02,.08,.35)),(FF,(.92,.92,.92),(.02,.14,.55),None)):
        box((.36,0,.52),(.66,.02,.40),mat('fl%d'%int(bg[1]*99),bg,.6,emit=.15),e,bev=0);box((.26,0,.52),(.12,.03,.40),mat('fc%d'%int(cr[0]*99),cr,.6,emit=.15),e,bev=0);box((.36,0,.52),(.66,.03,.12),mat('fc%d'%int(cr[0]*99),cr,.6,emit=.15),e,bev=0)
        if c2: box((.26,0,.52),(.055,.04,.40),mat('fi_',c2,.6),e,bev=0);box((.36,0,.52),(.66,.04,.055),mat('fi_',c2,.6),e,bev=0)
    a=nor((-1.0,.95,0),.5,'grin',.74);b=fin((1.0,.95,0),-.4,'grin',.74);light((-4,-5,6),(0,2,1),900,1.,(1,.94,.84));H=hud(('MOVE THE BORDER...',.245,INK(),.25,1.52),('THE TOP IS FINNISH!',.235,BDK(),1.58,99),y=1.0)
    def u(p,t):
        k=ease((t-.45)/1.0);X=mix(.62,-.62,k)
        for i,o in enumerate(DT): z=2.4*i/(n-1);x=X+.10*sin(i*.5);r=max(0,1.84*(1-z/2.25));o.location=(x,3.0-math.sqrt(max(.0,r*r-x*x))*.95-.42,max(.06,z)) if r>abs(x) else (0,0,-9)
        NF.scale=(.001 if t>1.5 else 1,)*3;FF.scale=(pops(t,1.5,8)+.001,)*3;a.root.location.x=mix(-.95,-1.05,k)
        a.pose(la=(.4,.1),ra=(1.5,.10+.5*k),le=.3,re=.1,brow=.1,look=(.5,.4));b.pose(la=(1.2,.6),ra=(1.2,.6),le=1.2,re=1.2,brow=.5,look=(-.5,.5)) if t<1.5 else yes(b);[c.idle(1.) for c in(a,b)];[c.mouth('grin') for c in(a,b)];titles(H,t);camh(mix((.5,-3.0,1.3),(0,-3.5,1.75),ease(t/1.2)),(0,2.2,1.45),30,t,.007)
    return u
def a_no():
    W_((.05,.04,.07),.8,(.30,.20,.22));floor((.15,.09,.09),.4);box((0,2.9,2),(9,.1,6),mat('wl4',(.20,.07,.08),.85),None,bev=0);b=fin((-.50,.95,0),.15,'sad',.88);phat(b);BK=emp((.66,1.35,0));m=mat('lwb',(.30,.03,.04),.5);box((0,0,.90),(.95,.30,1.25),m,BK,bev=.05);box((.03,0,.90),(.93,.24,1.19),PAP(),BK,bev=.01);text('LAW',(0,-.165,1.12),.32,Y_(1.3),BK,ext=.012);tor((0,-.155,.72),.15,.018,G(),BK,(pi/2,0,0));ST=text('NO.',(.66,1.10,.72),.52,RDK(),None,ext=.03);ST.rotation_euler=(pi/2,0,.0);HN=emp((0,-.42,.16),b.head);cone=cyl((0,-.12,0),.022,.26,mat('hrn',(.95,.65,.05),.5),HN,(pi/2,0,0),r2=.07);CK=emp((-.50,.35,0));cyl((0,0,.40),.32,.05,WHT(),CK,bev=.01);cyl((0,0,.20),.05,.40,STEEL(),CK);cyl((0,0,.52),.22,.20,mat('cke',(.75,.35,.45),.8),CK,bev=.03);cyl((0,0,.70),.02,.16,WHT(),CK);FLM=sph((0,0,.81),(.025,.025,.045),mat('cdf',(1,.62,.18),.4,emit=14),CK,seg=10);SM=puffs(5,.5);light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.86,.72));light((2.4,-2.2,2.6),(0,.9,1.2),300,.5,(.75,.8,1));H=hud(('BUT THE LAW...',.31,WE(2.),.05,.94),('SAID NO!!',.44,RG(),1.0,1.40),('WORST BIRTHDAY!',.29,Y_(2.3),1.46,99),y=1.05)
    def u(p,t):
        k=pops(t,1.0,10);ST.scale=(k*(1+1.2*math.exp(-max(0,t-1.0)*12))*1.+.001,)*3;hid(FLM,t>1.45);puff(SM,t-1.4,(-.50,.30,.80),.35,.035,1.) if t>1.5 else [setattr(x,'location',(0,0,-9)) for x in SM]
        b.pose(la=(1.0,.5),ra=(1.0,.5),le=1.2,re=1.2,brow=.6,look=(.8,0)) if t<1.0 else b.pose(la=(.25,.05),ra=(.25,.05),le=.1,re=.1,brow=.95,lid=.3,look=(0,-.5),head=(.2,0,0));b.idle(.8);b.mouth('open' if t<1.0 else 'sad');hid(HN,True) if t<1.5 else hid(HN,False);HN.scale=(1,1+.25*abs(sin(t*6)),1);titles(H,t);z=sm(1.35,1.6,t);camh(mix(mix((.5,-2.3,1.4),(0,-2.9,1.6),ease(t/.9)),(-.3,-2.0,1.45),z),mix((.05,1.0,1.32),(-.42,.9,1.28),z),28,t,.008+.06*math.exp(-abs(t-1.02)*8))
    return u
def b_vs(): return D.vs(.05,1.14,.66)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.05,.72),('JUST A SCENARIO',.29,WE(2.),.78,99)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.00),[dict(i=0,t=0,tt=[('NORWAY',.44,NOT(),1.06,3.54)],kind='pawn',n=12,d=.34,ps=.80,ts=1.5,dt=.06,vals=['25,000','45,000','65,000'],tv=2.72,ns=.42,ne=3.6),dict(i=1,t=3.68,tt=[('FINLAND',.42,FIT(),3.70,6.36)],kind='pawn',n=48,d=.265,ps=.80,ts=3.9,dt=.035,vals=['90,000','180,000','280,000'],tv=5.0,ns=.42,ne=6.38)],(6.44,'1 : 0 FINLAND',.34,1))
def gun_(p,k=1.,m=None):
    """small field gun on two wheels, barrel toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=m or mat('gnm',(.17,.21,.13),.6);[cyl((d*.42,0,.30),.30,.14,BLK(),e,(0,pi/2,0),bev=.03) for d in(-1,1)];box((0,.05,.42),(.5,.5,.24),m,e,bev=.04);cyl((0,-.75,.85),.085,1.7,m,e,(pi/2-.35,0,0));box((0,-.12,.62),(1.0,.06,.62),m,e,rot=(-.15,0,0),bev=.02);[cap((d*.1,.2,.35),(d*.45,1.3,.05),.06,m,e) for d in(-1,1)];return e
def d_gun():
    def ex(M,F):
        G_=[];av=[M.P(*z['at'],M.top) for z in D.S]
        for n,c,d,t0,dt in(('Norway',5,.60,1.5,.09),('Finland',34,.33,3.05,.022)):
            g=M.grid(n,d,av,.42);random.Random(5).shuffle(g)
            for i,v in enumerate(sorted(g[:c],key=lambda q:q[1])): e=emp(v);gun_(e,.26);G_.append((e,t0+dt*i,v,i))
        FL=[sph((0,0,-9),(.06,)*3,mat('flsh',(1,.75,.25),.4,emit=9),None,seg=10) for _ in range(12)];B=[g for g in G_ if g[1]>=3.05]
        def X(t,v):
            for e,d,p_,i in G_: e.scale=(pops(t,d,9)+.001,)*3
            for j,o in enumerate(FL):
                e,d,p_,i=B[(j*7+int(t*6))%len(B)];o.location=p_+Vector((0,-.42,.34)) if 4.0<t<5.9 and sin(t*19+j*2)>.2 else (0,0,-9)
            if 4.6<t<6.4: F[0].pose(la=(1.4,.8),ra=(1.4,.8),le=.6,re=.6,brow=.9,look=(.9,0));F[0].mouth('open')
            return v
        return X
    return D.count(('ROUND 2: BIG GUNS',.24,Y_(2.3),.05,1.30),[dict(i=0,t=0,tt=[('NORWAY',.44,NOT(),1.36,2.60)],vals=['10','30','50'],tv=2.05,ns=.58,ne=2.64),dict(i=1,t=2.68,tt=[('FINLAND',.42,FIT(),2.68,3.44),('800+ ?!',.50,WE(2.),3.50,4.62),('WHO HURT YOU?!',.30,RG(),4.68,6.42)],vals=['200','500','800+'],tv=3.5,ns=.52,ne=6.44)],(6.52,'2 : 0',.70,1),ex)
def e_jet():
    def ex(M,F):
        BX=emp(M.P(25.6,62.6,1.75));box((0,0,0),(2.0,.06,.30),BLK(),BX,bev=.04);br=box((-.9,-.04,0),(.01,.03,.18),mat('ldb',(.15,1,.35),.4,emit=3.),BX,bev=.01);BX.rotation_euler=(-.55,0,0)
        def X(t,v):
            k=pops(t,4.1,8)*(t<5.7);BX.scale=(k+.001,)*3;f=.06+.10*min(1,max(0,(t-4.2)/1.2));br.scale=(1.8*f/.01,1,1);br.location.x=-.9+.9*f
            if t>3.9 and t<5.75: F[1].pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=.1,lid=.5,look=(.7*sin(t*3),0));F[1].mouth('flat')
            return v
        return X
    return D.count(('ROUND 3: STEALTH',.25,Y_(2.3),.05,1.40),[dict(i=0,t=0,tt=[('NORWAY',.44,NOT(),1.46,2.56),('READY!',.50,WE(2.),2.62,3.24)],kind='jet',n=14,ts=1.6,dt=.06,k=1.0,org=(1.0,67.2,4,2.9,1.6),z=.9,vals=['10','30','52'],tv=2.05,ns=.58,ne=3.28,num=(1.2,60.4)),dict(i=1,t=3.38,tt=[('ORDERED: 64',.35,FIT(),3.40,4.72),('STILL LOADING...',.27,RG(),4.78,5.70)],kind='jet',n=2,ts=3.7,dt=.15,k=1.1,org=(21.3,60.0,2,2.3,1.6),z=.5)],(5.78,'2 : 1',.70,0),ex)
# ================================================================ STRATEGY: skis
def g_snow():
    M=D.map();F=D.figs(M);R=random.Random(6);c0=M.P(18.5,65.);FL=[(sph((0,0,-9),(.026,)*3,mat('flk',(1,1,1),.6,emit=1.2),None,seg=6),R.uniform(-4,4),R.uniform(-4.5,4),R.random(),R.uniform(.5,1.)) for _ in range(170)];w=mat('snp',(.93,.95,1),.9);CP=[]
    for n,c in(('Norway',26),('Finland',30)):
        g=M.grid(n,.33,[M.P(*q['at'],M.top) for q in D.S],.40);R.shuffle(g);CP+=[(sph(v,(.24,.22,.09),w,None,seg=14),R.random()) for v in g[:c]]
    H=hud(('THE STRATEGY',.31,Y_(2.3),.05,.90),('SNOW...',.50,WE(2.),.96,1.38),('EVERYWHERE!!',.37,WE(2.),1.44,99))
    def u(p,t):
        for o,f in CP: k=pops(t,.9+.6*f,6);o.scale=(.24*k+.001,.22*k+.001,.09*k+.001)
        for o,x,y,f,s in FL: g=(f+t*.45*s)%1;o.location=c0+Vector((x+.2*sin(t*2+f*9),y,2.9-2.9*g)) if t>.7+f*.5 else (0,0,-9)
        for c in F: c.pose(la=(.9,-.55),ra=(.9,-.55),le=1.75,re=1.75,brow=.5);c.idle(1.);c.root.rotation_euler.z=.06*sin(t*42);c.mouth('flat')
        titles(H,t);look(c0+Vector((0,-.1,.3)),mix(11.5,9.0,ease(t/1.6)),mix(.72,.84,ease(t/2.)),mix(-.25,.10,ease(p)),t=t,amt=.007)
    return u
def skier(c,col):
    """skis and poles on a figure"""
    S_=[];m=mat('ski%d'%int(col[0]*99),col,.35)
    for d in(-1,1): e=emp((d*.17,0,.02),c.root);box((0,-.10,0),(.13,1.75,.035),m,e,bev=.01);box((0,-1.02,.07),(.13,.26,.035),m,e,rot=(-.6,0,0),bev=.01);S_.append(e)
    P_=[]
    for i in(0,1): e=emp((0,-.02,-.50),c.arm[i]);cap((0,0,.10),(0,.15,-.85),.020,STEEL(),e);tor((0,.13,-.76),.07,.014,BLK(),e);P_.append(e)
    return S_
def g_ski():
    winter();sl=mat('snw2',(.84,.89,.96),.95,noise=5);T_=[emp((0,0,0)) for _ in range(12)]
    for i,e in enumerate(T_): pine(0,0,1.1+.1*(i%4),e)
    L=[];r=random.Random(3)
    for i in range(7): c=(nor if i%2==0 else fin)((0,0,0),0,'grin',.84 if i<2 else .76);S_=skier(c,((.75,.05,.05),(.05,.15,.60))[i%2]);L.append((c,S_,(-.62,.62,-1.5,1.5,-.45,.5,0)[i],(.85,1.0,2.6,2.7,3.4,3.6,5.0)[i],i))
    SP=[sph((0,0,-9),(.04,)*3,mat('spr',(.97,.98,1),.9),None,seg=6) for _ in range(40)];light((-4,-5,6),(0,1,1),850,1.,(1,.94,.84));H=hud(('BOTH ON SKIS?!',.32,INK(),.05,1.62),('CONGRATS!!',.43,RDK(),1.68,99),y=1.0)
    def u(p,t):
        for i,e in enumerate(T_): d=-1 if i%2 else 1;y=(i*1.5-t*6)%18-1.5;e.location=(d*(2.6+.5*(i%3)),y,0)
        for c,S_,x,y,i in L:
            q=t*7.5+i*.9;c.root.location=(x+.06*sin(q*.5),y+.15*sin(t*2+i),.03*abs(sin(q)));c.pose(la=(.55+.65*sin(q),.16),ra=(.55-.65*sin(q),.16),le=.35,re=.35,brow=-.35 if i<2 else .2,look=(((.8,-.8)[i] if i<2 and sin(t*3)>0 else 0),0),lean=.12);[setattr(s_,'location',(s_.location.x,.24*sin(q)*(1 if j else -1),.02)) for j,s_ in enumerate(S_)];c.idle(1.);c.mouth('grin' if i%2 else 'open')
        for i,o in enumerate(SP): f=(t*1.7+i/40)%1;o.location=(-1.4+2.8*((i*.37)%1),.3+2.4*f,.08+.45*f*(1-f)*4*((i*.61)%1))
        titles(H,t);camh(mix((1.6,-2.3,.75),(-.2,-3.1,1.6),ease(t/1.8)),(0,1.3,1.18),30,t,.014)
    return u
def g_olym():
    winter();[pine(x,y,k) for x,y,k in((-2.6,5.2,1.5),(2.7,5.4,1.6),(-3.8,7,1.8),(3.8,7,1.8))];PD=[]
    for x,h,n in((-.62,.52,'1'),(.62,.52,'1')): box((x,1.2,h/2),(1.05,.85,h),WHT(),None,bev=.03);text(n,(x,.765,.10),.34,RDK(),None,ext=.01)
    a=nor((-.62,1.2,.52),.12,'grin',.84);b=fin((.62,1.2,.52),-.12,'grin',.84);ML=[]
    for c in(a,b): e=emp((0,-.33,.80),c.body);cyl((0,0,0),.12,.035,G(),e,(pi/2,0,0),bev=.01);star((0,-.022,0),.065,WHT(),e);tube([(-.02,.0,.10),(-.20,.16,.36),(.20,.16,.36),(.02,0,.10)],.022,mat('mrb',(.05,.20,.65),.7),c.body).location=(0,-.33,.80)
    C=Conf(70,6,.9);light((-4,-5,6),(0,1,1),850,1.,(1,.94,.84));H=hud(('BRO, THAT IS JUST...',.225,INK(),.05,.72),('THE OLYMPICS!!',.315,RDK(),.78,99),y=1.05)
    def u(p,t):
        o=t>.75
        for c,i,d in((a,0,1),(b,1,-1)): (yes(c) if o else cross_(c));c.root.location.z=.52+.10*abs(sin(t*9+i*1.5))*o;c.idle(1.);c.mouth('open' if o else 'smirk')
        C(t,.78) if t>.78 else C(0,9);titles(H,t);camh(mix((-.9,-2.0,.9),(0,-3.2,1.75),ease(t/.95)),(0,1.1,1.50),29,t,.009)
    return u
# ================================================================ PARTNERS: the busy line
def h_call():
    W_((.04,.08,.18),.8,(.20,.25,.45));box((-2.0,3.0,2),(4,.1,6),mat('wl_r',(.32,.06,.07),.9),None,bev=0);box((2.0,3.0,2),(4,.1,6),mat('wl_b',(.05,.14,.38),.9),None,bev=0);floor((.10,.11,.18),.4);a=nor((-.66,.95,0),.1,'grin',.88);b=fin((.66,.95,0),-.1,'grin',.88);handset(a,-1,False);handset(b,1,False);cb=mat('cbl',(.02,.02,.025),.6);pts=[(-1.02,.85,.9),(-.8,.55,.28),(-.3,.45,.12),(.0,.45,.34),(.18,.45,.52),(0,.45,.66),(-.18,.45,.52),(.0,.45,.34),(.3,.45,.12),(.8,.55,.28),(1.02,.85,.9)];tube(pts,.022,cb,None);SP=[]
    for d,s in((-1,'FINLAND?'),(1,'NORWAY?')): e=emp((d*.60,1.7,2.30));box((0,0,0),(1.02,.05,.32),WHT(),e,bev=.10);text(s,(0,-.035,-.055),.17,INK(),e,ext=.003);SP.append(e)
    light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),290,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,WE(2.),.05,.78),('FINLAND CALLS NORWAY',.205,FIT(),.84,2.72),('NORWAY CALLS FINLAND',.205,NOT(),2.78,4.56),('LINE BUSY...',.37,Y_(2.3),4.64,99),y=1.05)
    def u(p,t):
        tb=.8<t<2.7;ta=2.75<t<4.6;w=t>4.6;SP[1].scale=((pops(t,1.9,8)+.001)*(1 if t<4.6 else .001),)*3;SP[0].scale=((pops(t,3.6,8)+.001)*(1 if t<4.6 else .001),)*3
        a.pose(la=(2.05,-.30),ra=(.5,.1) if not w else (1.3,.6),le=1.95,re=.4,brow=.2 if not w else .8,lid=.0 if not w else .2,look=(0,0) if not w else (.9,0));b.pose(la=(.5,.1) if not w else (1.3,.6),ra=(2.05,-.30),le=.4,re=1.95,brow=.2 if not w else .8,look=(0,0) if not w else (-.9,0));[c.idle(1.) for c in(a,b)];a.mouth('open' if ta and sin(t*15)>-.2 else 'flat' if w or tb else 'grin');b.mouth('open' if tb and sin(t*15)>-.2 else 'flat' if w else 'grin');titles(H,t);k=sm(.8,1.1,t)*(1-sm(4.45,4.7,t));x=mix(.55,-.55,sm(2.65,2.9,t));camh(mix((0,-3.0,1.65),(x*.8,-2.15,1.75),k),mix((0,.95,1.40),(x*.9,.95,1.62),k),28,t,.007)
    return u
# ================================================================ AUTUMN 1944 (quiet)
def glow_(n=10,x0=-1.,x1=1.,y=4.,z=1.6,s=1.):
    r=random.Random(5);F=[]
    for i in range(n):
        e=emp((mix(x0,x1,(i+.5)/n),y+.3*r.random(),z));h=r.uniform(.4,.8)*s;[lathe([(.01,0),(.16*q*s,.10*h),(.18*q*s,.28*h),(.09*q*s,.66*h),(.01,h*(1 if q>.9 else .72))],mat(nm,c,.5,emit=v),e,12) for q,nm,c,v in((1.,'fl1',(1,.20,.02),3.2),(.6,'fl2',(1,.62,.08),5.))];F.append((e,r.random()*6))
    return F
def flick(F,t): [(setattr(e,'scale',(1,1,.85+.3*sin(t*9+f))),setattr(e,'rotation_euler',(.08*sin(t*6+f),.12*sin(t*7+f*2),0))) for e,f in F]
def i_north():
    s=snowy();[pine(x,y,k) for x,y,k in((-2.1,4.4,1.1),(2.2,4.8,1.2),(-3.2,6.5,1.4),(3.0,6.8,1.4))];home(-.2,6.2,1.0);R_=[]
    for i in range(9): c=emp((0,0,0));k_=mat('sil',(.018,.020,.028),.95);sph((0,0,.68),(.17,.13,.30),k_,c,seg=14);[cap((d*.07,d*.12,.03),(d*.06,0,.5),.06,k_,c) for d in(-1,1)];sph((0,0,1.06),(.13,.13,.14),k_,c,seg=14);sph((0,.01,1.13),(.17,.17,.10),k_,c,seg=14);cap((.14,-.05,.45),(.10,.02,1.25),.016,k_,c);R_.append((c,i))
    H=hud(('THE REAL STORY',.28,WE(1.7),.10,.92),('AUTUMN 1944',.37,WE(1.7),.98,2.40),('THE ARMY PULLS BACK',.215,WE(1.7),2.48,99),y=1.0)
    def u(p,t):
        fall(s,t)
        for c,i in R_: c.location=(-3.4+.62*i+.42*t-2.6*.5,3.6+.12*(i%2),.03*abs(sin(t*5+i)));c.rotation_euler=(.08,0,pi/2)
        titles(H,t);camh(mix((.3,-2.6,1.35),(0,-2.3,1.45),ease(p)),(0,3.4,1.10),27,t,.003)
    return u
def i_burn():
    s=snowy();home(-1.55,5.2,.95,False);home(1.55,5.2,.95,False);FA=glow_(7,-2.4,-.7,4.15,1.75,1.05)+glow_(7,.7,2.4,4.15,1.75,1.05);SM=puffs(0) if False else [sph((0,0,-9),(.2,)*3,mat('smk2',(.10,.09,.10),.95,alpha=.5),None,seg=14) for _ in range(14)];LG=light((0,3.6,2.2),(0,.5,.6),300,1.2,(1,.42,.12));st=mat('bst',(.55,.50,.40),.9,noise=8);box((0,2.6,.42),(.30,.24,.84),st,None,bev=.05);box((0,2.47,.62),(.22,.02,.10),mat('bsy',(.80,.55,.05),.7),None,bev=0)
    for d,c_ in((-1,(.60,.03,.04)),(1,(.03,.14,.50))): box((d*.42,2.6,.46),(.10,.10,.92),mat('bp%d'%d,c_,.7),None,bev=.02)
    H=hud(('HOMES BURN',.37,WE(1.7),.10,1.10),('ON BOTH SIDES',.30,WE(1.7),1.18,99),y=1.0)
    def u(p,t):
        fall(s,t+4);flick(FA,t);LG.data.energy=280+90*sin(t*11)*sin(t*7.3)
        for i,x in enumerate(SM): f=(t*.35+i/14)%1;x.location=((-1.55 if i%2 else 1.55)+.5*f*(1 if i%4<2 else -1),5.5,2.4+2.0*f);x.scale=(.22+.45*f,)*3
        titles(H,t);camh(mix((0,-2.0,1.1),(0,-2.8,1.45),ease(p)),(0,3.4,1.30),29,t,.003)
    return u
def chim(x,y):
    e=emp((x,y,0));b=mat('chb2',(.16,.09,.07),.95,noise=8);box((0,0,1.0),(.42,.42,2.0),b,e,bev=.03);box((0,0,2.0),(.52,.52,.14),b,e,bev=.02);k_=mat('asc',(.03,.03,.035),.97,noise=8);sph((0,-.1,-.05),(1.5,.9,.22),k_,e,seg=24);[cap((d*a,-.3+.2*i,.06),(d*(a+.35),-.1+.1*i,.42+.1*i),.055,k_,e) for d in(-1,1) for i,a in enumerate((.35,.7))];return e
def i_ash():
    s=snowy();chim(.05,2.9);m=grown('mum',(-.74,1.25,0),pi-.35,'flat',.90,1);f=grown('pap',(.74,1.30,0),pi+.35,'flat',.94);c=child('k_a',(0,1.05,0),pi,'flat',.62,0);H=hud(('ASHES...',.44,WE(1.7),.45,99),y=1.0)
    def u(p,t):
        fall(s,t+8)
        for x in(m,f): x.pose(la=(.3,.06),ra=(.3,.06),le=.1,re=.1,brow=.8,lid=.15)
        c.pose(la=(1.2,.5),ra=(1.2,.5),le=.1,re=.1);[x.idle(.4) for x in(m,f,c)];titles(H,t);camh(mix((.2,-2.2,1.35),(0,-2.5,1.45),ease(p)),(0,1.8,1.18),27,t,.003)
    return u
def i_build():
    s=snowy();hm=home(0,3.3,1.15,True,True);P_=[o for o in hm.children_recursive];m=grown('mum',(-.80,1.15,0),.3,'smirk',.88,1);f=grown('pap',(.82,1.2,0),-.35,'smirk',.92);c=child('k_a',(0,.95,0),0,'smirk',.62,0);HM=emp((0,-.04,-.52),f.arm[1]);cap((0,0,-.18),(0,0,.20),.025,OAK(),HM);box((0,0,.22),(.10,.26,.10),STEEL(),HM,bev=.01);H=hud(('THEY BUILD IT AGAIN',.215,WE(1.7),.10,99),y=1.0)
    def u(p,t):
        fall(s,t+10);k=ease(t/.9);hm.scale=(1.15,1.15,1.15*(.15+.85*k));f.pose(la=(.4,.1),ra=(1.5+.5*sin(t*9)*(t<1.1),.1),le=.3,re=.6,brow=.2);m.pose(la=(.5,.1),ra=(1.2,-.1),le=.4,re=.3,brow=.3,look=(.4,-.3));c.pose(la=(.4,.1),ra=(2.5+.25*sin(t*8),.25),le=.2,re=.2,brow=.4);[x.idle(.6) for x in(m,f,c)];[x.mouth('grin') for x in(c,)];titles(H,t);camh(mix((.2,-2.5,1.4),(0,-2.8,1.5),ease(p)),(0,1.6,1.28),28,t,.003)
    return u
def j_end():
    s=snowy();home(-1.45,4.6,.95);home(1.45,4.6,.95);st=mat('bst',(.55,.50,.40),.9,noise=8);box((0,2.6,.42),(.30,.24,.84),st,None,bev=.05);[box((d*.42,2.6,.46),(.10,.10,.92),mat('bp%d'%d,c_,.7),None,bev=.02) for d,c_ in((-1,(.60,.03,.04)),(1,(.03,.14,.50)))];H=hud(('NEVER AGAIN',.34,WE(1.7),.08,99),y=1.0)
    def u(p,t): fall(s,t+14);titles(H,t);camh(mix((.1,-2.4,1.25),(0,-2.8,1.45),ease(p)),(0,3.2,1.25),28,t,.003)
    return u
def m_end(): return D.end(.72,1.42,2.06,2.58)
CUTS=[(0,a_gift,'cut'),(3.42,a_sock,'cut'),(4.82,a_move,'whip'),(7.62,a_no,'whip'),(10.02,b_vs,'whip'),(12.56,b_who,'cut'),(14.02,c_sold,'whip'),(21.34,d_gun,'whip'),(28.76,e_jet,'whip'),(35.16,g_snow,'whip'),(37.38,g_ski,'whip'),(40.22,g_olym,'cut'),(42.27,h_call,'whip'),(47.92,i_north,'black'),(52.46,i_burn,'cut'),(55.26,i_ash,'cut'),(56.62,i_build,'cut'),(58.34,j_end,'cut'),(59.45,m_end,'whip')]
END=62.95
