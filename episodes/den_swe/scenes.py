"""Denmark vs. Sweden, a friendly debate on the 3D flag map: the five moose of the 2016 Twitter joke war, tanks, submarines, stealth jets, the march over the frozen sea in 1658, around eleven wars and one bridge, and October 1943, when fishing boats carried around 7,000 people to safety. The last part is quiet. Generic figures, no logos."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
swe=_load('swe_nor','swe_nor/scenes.py').swe;_f=_load('fin_swe','fin_swe/scenes.py');child=_f.child;grown=_f.grown;winter=_f.winter;pine=_f.pine;home=_f.home;_g=_load('gbr_ger','gbr_ger/scenes.py');snowy=_g.snowy;fall=_g.fall;puffs=_g.puffs;puff=_g.puff;nohair=_load('egy_tur','egy_tur/scenes.py').nohair
NAT.update(dne=('rwr',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);DNT=lambda:mat('dnt',(1,.30,.25),.4,emit=2.3);SWT=lambda:mat('swt_',(1,.80,.14),.4,emit=2.1);BDK=lambda:mat('bdk',(.02,.08,.45),.7)
def den(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Denmark: red and white jumper, red cap with a white cross, blond moustache"""
    c=nat('dne',loc,rz,mood,k);nohair(c);H=c.head;b=mat('dbl',(.72,.46,.12),.55);hair0(H,b);r=mat('dcp',(.62,.02,.03),.85,noise=18);w=mat('dcw',(.93,.93,.91),.9,noise=18);sph((0,.02,.62),(.40,.385,.26),r,H);tor((0,.0,.53),.375,.05,w,H);tube([(0,.02-.395*cos(a),.62+.268*sin(a)) for a in[.05+.27*i for i in range(9)]],.042,w,H);tube([(.40*cos(a),-.13,.62+.245*sin(a)) for a in[.05+.27*i for i in range(12)]],.042,w,H);people.moustache(H,b,1.0);c.gl=shades(H,gl);return c
A_=dict(n='Denmark',t='DENMARK',h=.43,flag=('dk',{'panel':4}),f=den,at=(9.35,56.35),view=(10.0,57.5,5.0,.90,.05),num=(5.6,55.4),col=DNT,pc='r',tk=(.20,.25,.15),k=.50,win=2.5)
B_=dict(n='Sweden',t='SWEDEN',h=.46,flag=('se',{'panel':1}),f=swe,at=(14.9,60.0),view=(15.4,63.0,8.0,.80,-.05),num=(20.6,57.2),col=SWT,pc='y',tk=(.24,.28,.18),k=.66,win=3.2)
D=Duel(A_,B_,(-6,36,49,73),.44,60.,((8.2,60.4,.28),(9.8,60.3,.22),(7.0,61.9,.24),(12.6,63.9,.26),(13.8,65.6,.28),(16.6,67.6,.30)))
def moose(p=None,k=1.):
    """friendly moose, head toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;b=mat('mos',(.17,.085,.035),.95,noise=14);l=mat('mol',(.42,.30,.20),.95,noise=14);a=mat('ant',(.62,.47,.28),.7);sph((0,.15,1.05),(.34,.62,.36),b,e,seg=26);sph((0,-.22,1.18),(.28,.34,.34),b,e,seg=22);[cap((x,y,.9),(x,y,.08),.075,l,e) for x in(-.18,.18) for y in(-.22,.52)];[sph((x,y-.03,.05),(.09,.11,.06),BLK(),e,seg=10) for x in(-.18,.18) for y in(-.22,.52)]
    h=emp((0,-.55,1.42),e);sph((0,0,.02),(.19,.24,.19),b,h,seg=22);sph((0,-.27,-.10),(.145,.25,.14),b,h,seg=22);sph((0,-.45,-.13),(.15,.11,.13),l,h,seg=18);[sph((d*.06,-.545,-.10),(.022,.015,.026),BLK(),h,seg=8) for d in(-1,1)];[(sph((d*.12,-.16,.10),(.075,.06,.085),WHT(),h,seg=16),sph((d*.125,-.212,.10),(.034,.02,.045),BLK(),h,seg=12),sph((d*.24,.06,.14),(.13,.05,.06),b,h,seg=12)) for d in(-1,1)]
    for d in(-1,1):
        cap((d*.08,.02,.18),(d*.32,.04,.34),.035,a,h);sph((d*.52,.05,.46),(.25,.05,.17),a,h,seg=20).rotation_euler=(0,-d*.45,0);[cap((d*(.38+.12*i),.05,.48+.05*i),(d*(.42+.15*i),.02,.70+.05*i),.03,a,h) for i in range(4)]
    return e,h
# ================================================================ HOOK: five moose
def a_moose():
    winter();[pine(x,y,k) for x,y,k in((-2.4,5.2,1.3),(2.5,5.4,1.4),(-3.6,7,1.6),(3.5,7.2,1.6))];a=den((0,.72,0),0,'flat',.80);b=swe((1.35,2.2,0),-.5,'grin',.72);MS=[]
    for i,(x,y,k,d) in enumerate(((-.88,1.25,.72,.55),(.90,1.20,.72,.95),(-.50,2.55,.84,1.35),(.52,2.65,.84,1.72),(0,3.6,1.0,2.10))): m=emp((x,y,0),None,(0,0,-x*.35));r,h=moose(m,k);MS.append((m,h,d,i))
    DS=puffs(10,.7);light((-4,-5,6),(0,1,1),850,1.,(1,.94,.84));H=hud(('A GIFT FROM SWEDEN?',.235,INK(),.05,1.54),('5 MOOSE?!',.48,RDK(),1.60,2.60),('AS A DISS!!',.40,BDK(),2.66,99),y=1.0)
    def u(p,t):
        L=None
        for m,h,d,i in MS:
            k=min(1,max(0,(t-d+.34)/.34));z=3.6*(1-k*k);q=t-d;sq=1-.25*math.exp(-q*9)*(q>0);m.location.z=z if t>d-.34 else -9;m.scale=(1+(1-sq)*.6,)*2+(sq,);h.rotation_euler=(.10*sin(t*3+i),.14*sin(t*4+i*2),.25*sin(t*2+i));L=(m,q) if q>0 else L
        for j,x in enumerate(DS):
            if L and L[1]<.5: f=L[1]*2;an=j*.63;x.location=(L[0].location.x+(.3+.5*f)*cos(an),L[0].location.y+(.3+.4*f)*sin(an),.10+.1*f);x.scale=(.13*(1-f)+.01,)*3
            else: x.location=(0,0,-9)
        sh=sum(math.exp(-(t-d)*10)*(t>d) for _,_,d,_ in MS);a.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.3,look=(.7*sin(t*4),.5)) if t<.5 else a.pose(la=(1.5,.7),ra=(1.5,.7),le=1.3,re=1.3,brow=.95,look=(.9*sin(t*6),0));a.root.location.z=.10*sh;a.idle(1.);a.mouth('flat' if t<.5 else 'open');b.root.location.x=mix(2.9,1.30,ease((t-2.5)/.3));b.pose(la=(1.5,-.35),ra=(.9,-.2),le=.5,re=1.6,brow=.2,look=(-.8,0));b.root.location.z=.06*abs(sin(t*15))*(t>2.6);b.idle(1.);b.mouth('grin');titles(H,t);camh(mix((.2,-1.9,1.2),(0,-3.1,1.85),ease((t-.4)/1.5)),mix((0,.8,1.25),(0,1.3,1.35),ease((t-.4)/1.5)),31,t,.008+.05*min(1,sh))
    return u
def phone2(k=1.,c=(.015,.03,.06)):
    e=emp((0,0,0));e.scale=(k,)*3;box((0,0,0),(.92,.09,1.66),BLK(),e,bev=.08);box((0,-.05,0),(.84,.02,1.50),mat('ph%d'%int(c[2]*99),c,.3,emit=.3),e,bev=.03);return e
def a_tweet():
    W_((.04,.08,.18),.8,(.20,.25,.45));box((-2.0,3.0,2),(4,.1,6),mat('wl_r',(.32,.05,.07),.9),None,bev=0);box((2.0,3.0,2),(4,.1,6),mat('wl_b',(.05,.16,.40),.9),None,bev=0);floor((.10,.11,.18),.4);a=den((-.64,.95,0),.15,'flat',.88);b=swe((.64,.95,0),-.15,'flat',.88);PS=[]
    for c in(a,b): q=emp((0,0,0),c.body);q.location=(0,-.54,.93);q.rotation_euler=(-.5,0,0);box((0,0,0),(.20,.03,.36),BLK(),q,bev=.02);box((0,.018,0),(.17,.01,.31),mat('scw',(.6,.8,1),.4,emit=1.6),q,bev=0);PS.append(q)
    BB=[]
    for i,(s,d) in enumerate((('LOL',-1),('NICE TRY',1),('COPE',-1),('BYE FLAT LAND',1),('L + RATIO',-1))): e=emp((0,0,0));w=.34+.115*len(s);box((0,0,0),(w,.05,.27),WHT() if d<0 else mat('bby',(1,.78,.15),.5),e,bev=.09);text(s,(0,-.035,-.05),.15,INK(),e,ext=.003);BB.append((e,d,.05+.30*i,i))
    light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),290,.6,(.75,.80,1));H=hud(('TWITTER BEEF!!',.33,Y_(2.3),.05,99),y=1.05)
    def u(p,t):
        for i,c in enumerate((a,b)): c.pose(la=(.85+.07*sin(t*34+i),-.28),ra=(.85-.07*sin(t*34+i),-.28),le=1.0,re=1.0,brow=-.8,lid=.2,look=((.8,-.8)[i] if sin(t*5+i*3)>.3 else 0,-.5));c.root.location.z=.02*abs(sin(t*18+i));c.idle(1.);c.mouth('grin' if sin(t*5+i*3)>.3 else 'flat')
        for e,d,s,i in BB: k=pops(t,s,9);f=ease((t-s)/.35);e.location=(d*mix(.62,.36,f)*(1 if i<3 else .8),1.3-.05*i,1.80+.25*i*f);e.scale=(k+.001,)*3
        titles(H,t);camh(mix((-.5,-2.2,1.3),(.1,-3.0,1.75),ease(p)),(0,.95,1.55),29,t,.010)
    return u
def a_cens():
    W_((.10,.07,.16),.8,(.35,.24,.44));floor((.17,.11,.24),.4);box((0,3,2),(9,.1,6),mat('wl5',(.26,.14,.36),.85),None,bev=0);ph=phone2(1.0);ph.location=(.20,1.5,1.18);R=random.Random(4);px=[]
    for i in range(7):
        for j in range(8): q=box((-.34+.113*i,-.075,.38-.113*j),(.112,.03,.112),mat('px%d'%R.randrange(7),((.75,.50,.40),(.55,.35,.30),(.85,.65,.55),(.35,.25,.3),(.9,.8,.75),(.6,.2,.25),(.3,.35,.6))[R.randrange(7)],.6,emit=.2),ph,bev=0);px.append(q)
    sg=emp((.20,1.30,1.16),None,(0,-.22,0));box((0,0,0),(1.30,.05,.32),mat('cnr',(.75,.02,.02),.5,emit=.4),sg,bev=.03);text('CENSORED',(0,-.035,-.07),.20,WHT(),sg,ext=.004);a=den((-.80,.85,0),.45,'smirk',.84);b=swe((1.15,1.0,0),-.5,'open',.80);light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.86,.72));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(.75,.8,1));H=hud(("DENMARK'S ANSWER?",.255,DNT(),.05,1.26),('NOPE. NOT HERE.',.28,WE(2.),1.32,2.88),('LOOK IT UP, BRO!',.28,Y_(2.3),2.94,99),y=1.05)
    def u(p,t):
        sg.scale=(pops(t,1.28,9)*(1+.5*math.exp(-max(0,t-1.28)*10))+.001,)*3;ph.scale=(.9+.1*ease(t/.3),)*3;o=t>1.25
        a.pose(la=(.4,.1),ra=(1.55,.10),le=.3,re=.4,brow=.1,look=(.8,.2)) if not o else a.pose(la=(.4,.1),ra=(1.35,-.60),le=.3,re=1.95,brow=.4,lid=.1,look=(.5*sin(t*3),0));b.pose(la=(1.5,.6),ra=(1.5,.6),le=1.5,re=1.5,brow=.95,look=(-.8,.2));[c.idle(1.) for c in(a,b)];a.mouth('grin');b.mouth('open');titles(H,t);k=ease((t-1.15)/.35);camh(mix((.2,-2.9,1.6),(-.05,-2.5,1.5),k),(.1,1.1,1.38),29,t,.006+.05*math.exp(-abs(t-1.3)*9))
    return u
def b_vs(): return D.vs(.05,.78,.38)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.05,.90),('JUST A SCENARIO',.29,WE(2.),.96,99)),s_=-1)
# ================================================================ ROUNDS
def c_tank(): return D.count(('ROUND 1: TANKS',.27,Y_(2.3),.05,.88),[dict(i=0,t=0,tt=[('DENMARK',.43,DNT(),.94,2.42)],kind='tank',n=7,d=.26,k=.62,ts=1.1,dt=.07,vals=['10','25','44'],tv=1.8,ns=.46,ne=2.45),dict(i=1,t=2.54,tt=[('SWEDEN',.46,SWT(),2.56,4.62)],kind='tank',n=30,d=.40,k=1.,ts=2.8,dt=.035,vals=['40','80','110'],tv=3.75,ns=.62,ne=4.66)],(4.72,'1 : 0 SWEDEN',.34,1))
def d_sub():
    def ex(M,F):
        def X(t,v):
            if t>3.7: F[0].pose(la=(1.4,.9),ra=(1.4,.9),le=.5,re=.5,brow=.9,lid=.2,look=(.5*sin(t*4),0));F[0].mouth('flat')
            return v
        return X
    return D.count(('ROUND 2: SUBMARINES',.225,Y_(2.3),.05,1.30),[dict(i=1,t=0,tt=[('SWEDEN',.46,SWT(),1.36,2.72)],kind='sub',n=5,k=1.35,ts=1.45,dt=.13,org=(20.2,60.2,1,2.2,1.05),vals=['1','3','5'],tv=2.2,ns=.62,ne=2.75,num=(23.4,58.0)),dict(i=0,t=2.86,tt=[('DENMARK',.43,DNT(),2.88,3.66),('ZERO.',.60,RG(),3.72,99)])],None,ex)
def d_gone():
    winter();[pine(x,y,k) for x,y,k in((-2.5,5.2,1.3),(2.6,5.4,1.4))];mat('sbm',(.30,.38,.44),.4);sb=submarine(None,.80);sb.location=(.25,2.9,1.05);sb.rotation_euler=(0,0,pi/2-.35);[box((x,2.9,.40),(.16,.8,.9),OAK(),None,bev=.02) for x in(-.55,1.0)];tg=emp((.62,1.25,-.28));cap((0,0,0),(0,0,.95),.03,OAK(),tg);box((0,-.04,1.10),(.94,.04,.46),PAP(),tg,bev=.01);text('YARD SALE',(0,-.07,1.13),.15,RDK(),tg,ext=.004);text('1 sub, used',(0,-.07,.97),.11,INK(),tg,ext=.003);a=den((-.55,.95,0),.1,'grin',.92);light((-4,-5,6),(0,1,1),850,1.,(1,.94,.84));H=hud(('GOT RID OF THEM?!',.255,RDK(),.05,.82),('2 : 0',.66,INK(),.88,99),y=1.0)
    def u(p,t): a.pose(la=(1.45,.85),ra=(1.45,.85),le=.6,re=.6,brow=.7,lid=.15,look=(0,.1));a.root.location.z=.04*abs(sin(t*7));a.idle(1.);a.mouth('grin');tg.rotation_euler=(0,.06*sin(t*5),0);titles(H,t);camh(mix((-.8,-2.1,1.0),(0,-2.9,1.6),ease(t/.8)),(.05,1.2,1.20),29,t,.009)
    return u
def e_jet():
    def ex(M,F):
        dk=mat('stl',(.035,.040,.050),.5);J=[]
        for i,(lo,la,z) in enumerate(((6.6,57.3,.8),(7.6,58.5,.9),(5.9,55.9,.8))):
            j=jet(None,.24)
            for q in j.children_recursive:
                if q.type in('MESH','CURVE') and q.data.materials: q.data.materials[0]=dk
            e=emp(M.P(lo,la,z));j.parent=e;J.append((e,i))
        QM=[text('?',tuple(M.P(lo,la,1.1)),.34,WE(2.),None,ext=.02) for lo,la in((6.6,57.3),(8.3,58.3),(5.9,55.9))];[setattr(q,'rotation_euler',(pi/2-.6,0,0)) for q in QM]
        def X(t,v):
            g=t>4.55
            for e,i in J: k=pops(t,2.95+.14*i,8);f=(1-ease((t-4.45-.08*i)/.16)) if t>4.4 else 1;f=1 if t>5.5 else f;e.scale=(k*f+.001,)*3;e.rotation_euler=(0,.12*sin(t*3+i),0)
            for i,q in enumerate(QM): q.scale=((pops(t,4.6+.1*i,9)+.001)*(t<5.45)+.001,)*3
            if 2.7<t<4.4: F[0].pose(la=(1.2,-.35),ra=(1.2,-.35),le=1.5,re=1.5,brow=-.2);F[0].mouth('grin')
            return v
        return X
    return D.count(('ROUND 3: JETS',.29,Y_(2.3),.05,1.16),[dict(i=1,t=0,tt=[('SWEDEN: MORE',.33,SWT(),1.22,2.30)],kind='jet',n=20,ts=1.25,dt=.035,k=1.0,org=(10.5,69.3,5,3.0,1.5),z=1.2),dict(i=0,t=2.45,tt=[('DENMARK: STEALTH',.245,DNT(),2.47,4.24),("CAN'T SEE ME!!",.29,WE(2.),4.30,5.46)])],(5.54,'2 : 1',.70,0),ex)
# ================================================================ STRATEGY: 1658
def g_freeze():
    M=D.map();F=D.figs(M);R=random.Random(8);ic=mat('ice_',(.80,.91,1),.25,emit=.10);IC=[]
    for _ in range(620):
        lo,la=R.uniform(8.6,16.5),R.uniform(53.9,58.6);IC.append((cyl(tuple(M.P(lo,la,.012+.010*R.random())),.19+.10*R.random(),.02,ic,None,v=7,bev=0),R.random()))
    FL=[(sph((0,0,-9),(.022,)*3,mat('flk',(1,1,1),.6,emit=1.2),None,seg=6),R.uniform(-3,3),R.uniform(-3,3),R.random(),R.uniform(.5,1.)) for _ in range(110)];c0=M.P(11.8,56.4);H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,1.28),('YEAR 1658',.40,WE(2.),1.36,2.16),('THE SEA FREEZES!!',.265,WE(2.),2.22,99))
    def u(p,t):
        for o,f in IC: k=ease((t-2.15-.75*f)/.3);o.scale=(k+.001,)*3
        for o,x,y,f,s in FL: g=(f+t*.45*s)%1;o.location=c0+Vector((x+.15*sin(t*2+f*9),y,2.3-2.3*g)) if t>1.3+f*.5 else (0,0,-9)
        for i,c in enumerate(F): cross_(c) if t<2.3 else c.pose(la=(.9,-.55),ra=(.9,-.55),le=1.75,re=1.75,brow=.5);c.idle(1.);c.root.rotation_euler.z=.05*sin(t*42)*(t>2.3);c.mouth('flat' if i==0 else 'grin')
        titles(H,t);look(c0+Vector((.05,0,.35)),mix(9.5,5.4,ease(t/1.9)),mix(.66,.74,ease(t/2.)),mix(-.2,.08,ease(p)),t=t,amt=.007)
    return u
def g_walk():
    W_((.34,.46,.62),.9,(.80,.86,.94));clouds(16,10,6,(.85,.88,.94));box((0,8,-.05),(40,40,.1),mat('icf',(.60,.78,.90),.10,noise=3),None,bev=0);cr=mat('crk2',(.10,.25,.38),.5);R=random.Random(3);[tube([(x:=R.uniform(-2,2),y:=R.uniform(-.5,6),.004)]+[(x+R.uniform(-.3,.3)+.25*i,y+R.uniform(-.2,.2)+.2*i,.004) for i in range(1,4)],.010,cr,None) for _ in range(14)];[box((x,y,.05),(.5,.35,.14),mat('flo',(.88,.94,1),.5),None,rot=(.1,.15,x),bev=.03) for x,y in((-1.9,2.5),(2.0,3.4),(-2.2,5),(1.7,1.2))];S_=[];[sph((d*x,11,.1),(2.2,.8,.5),mat('cst',(.82,.86,.92),.95),None) for d in(-1,1) for x in(1.2,4)]
    for i,(x,y) in enumerate(((-.52,.9),(.55,1.0),(-1.05,2.1),(.0,2.2),(1.05,2.15),(-.6,3.3),(.6,3.4),(-1.5,3.5),(1.5,3.5))): c=swe((x,y,0),0,'grin',.84 if i<2 else .78);S_.append((c,x,y,i))
    fs=emp((0,0,0));o_=mat('fsh',(1,.42,.06),.45);ho=emp((.02,.52,0));cyl((0,0,.006),.24,.012,mat('hol',(.01,.08,.16),.2),ho);sph((0,0,.0),(.10,.06,.13),o_,fs,seg=16);[sph((d*.045,-.05,.05),(.028,.02,.03),WHT(),fs,seg=10) for d in(-1,1)];[sph((d*.045,-.068,.05),(.013,.01,.015),BLK(),fs,seg=8) for d in(-1,1)];light((-4,-5,6),(0,1,1),800,1.,(1,.94,.86));light((3,-3,3),(0,1,1),240,.9,(.7,.85,1));H=hud(('THEY JUST... WALK?!',.235,INK(),.05,2.42),("THAT'S THE OCEAN!!",.245,RDK(),2.48,99),y=1.0)
    def u(p,t):
        for c,x,y,i in S_: w=t*10+i*.8;c.root.location=(x+.02*sin(w*.5),y+1.0-.27*t,.05*abs(sin(w)));c.pose(la=(.3+.8*sin(w),.1),ra=(.3-.8*sin(w),.1),le=.5,re=.5,brow=-.2,look=(0,0));c.idle(1.);c.mouth('grin' if i%2 else 'open')
        k=ease((t-2.45)/.2);fs.location=(.02,.52,mix(-.2,.16,k)+.02*sin(t*9));fs.rotation_euler=(0,.25*sin(t*6),.3*sin(t*3));ho.scale=(k+.001,)*3;titles(H,t);camh(mix((.9,-2.0,.45),(0,-2.7,1.45),ease(t/2.0)),mix((0,1.4,1.1),(0,1.1,1.05),ease(t/2.)),31,t,.014+.05*math.exp(-abs(t-2.5)*8))
    return u
def g_third():
    W_((.12,.05,.05),.8,(.45,.24,.18));floor((.22,.11,.07),.4);box((0,3,2),(9,.1,6),mat('wl6',(.36,.13,.10),.85),None,bev=0);a=den((-.66,1.05,0),.2,'sad',.88);b=swe((.72,1.05,0),-.2,'grin',.88);cyl((0,.35,.42),.62,.06,OAK(),None,bev=.02);cyl((0,.35,.20),.10,.42,OAK(),None);cs=mat('crs',(.62,.34,.10),.9,noise=10);rd=mat('cre',(.72,.03,.04),.5);wh=mat('crw',(.95,.93,.90),.6);W=[]
    for j in range(3):
        e=emp((0,.35,.46));n=12;a0=-pi/2-pi/3+j*2*pi/3+(pi/3);V=[(0,0,0)]+[(.50*cos(a0+2*pi/3*i/n),.50*sin(a0+2*pi/3*i/n),0) for i in range(n+1)];m_=len(V);V+=[(x,y,.16) for x,y,_ in V]
        for z0,m,nm in((0,cs,'c'),(1,rd,'r')):
            U=[(x*(1 if z0==0 else .93),y*(1 if z0==0 else .93),z+(0 if z0==0 else .03 if z>0 else .13)) for x,y,z in V];me=bpy.data.meshes.new('pie');me.from_pydata(U,[],[tuple(range(m_))[::-1],tuple(range(m_,2*m_))]+[(i,(i+1)%m_,m_+(i+1)%m_,m_+i) for i in range(m_)]);me.materials.append(m);o=bpy.data.objects.new('pie',me);lib.S.collection.objects.link(o);o.parent=e
        ac=a0+pi/3;[sph((r_*cos(ac+d),r_*sin(ac+d),.22),(.055,.055,.045),wh,e,seg=12) for r_,d in((.20,0),(.38,-.5),(.38,0),(.38,.5))];W.append((e,ac))
    light((-2.2,-2.6,3.4),(0,.9,1.2),440,.5,(1,.86,.70));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(1,.8,.65));H=hud(('DENMARK = COOKED',.255,DNT(),.05,1.34),('1/3 GONE!!',.44,Y_(2.3),1.40,99),y=1.05);q=max(W,key=lambda w:cos(w[1]))
    def u(p,t):
        k=ease((t-1.35)/.45);q[0].location=mix((0,.35,.46),(.50,.42,1.02),k);q[0].rotation_euler=(.5*k,0,.3*k);b.pose(la=(.5,.1),ra=(.5,.1),le=.3,re=.3,brow=-.2,look=(-.6,-.6)) if t<1.3 else b.pose(la=(1.15,-.25),ra=(1.15,-.25),le=.7,re=.7,brow=.2,look=(-.3,-.4));a.pose(la=(.6,.1),ra=(.6,.1),le=.5,re=.5,brow=.9,look=(.4,-.5)) if t<1.4 else a.pose(la=(2.6,.1),ra=(2.6,.1),le=1.3,re=1.3,brow=.95,look=(.9,0));[c.idle(1.) for c in(a,b)];a.mouth('sad' if t<1.4 else 'open');b.mouth('grin');titles(H,t);camh(mix((-.6,-2.1,1.7),(0,-2.8,1.85),ease(t/1.)),(.02,.8,1.15),29,t,.008+.05*math.exp(-abs(t-1.45)*8))
    return u
# ================================================================ PARTNERS
def h_nato():
    W_((.03,.07,.20),.8,(.18,.24,.46));floor((.07,.10,.20),.35);box((0,3.0,2),(9,.1,6),mat('wl9',(.04,.10,.30),.85),None,bev=0);text('NATO',(0,2.85,2.72),.60,WE(1.6),None,ext=.02);a=den((-.60,1.0,0),.1,'grin',.92);b=swe((.60,1.0,0),-.1,'grin',.92)
    for c in(a,b): e=emp((0,-.33,.80),c.body);box((0,0,0),(.36,.03,.17),PAP(),e,bev=.01);text('NATO',(0,-.02,-.035),.115,mat('ntx',(.01,.07,.45),.5),e,ext=.003)
    light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.80),('BOTH IN NATO!',.30,WE(2.),.86,1.74),('SAME TEAM?',.35,WE(2.),1.80,2.70),('AWKWARD...',.38,RG(),2.76,99),y=1.05)
    def u(p,t):
        o=t>1.8;w=t>2.7
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            if not o: fists(c,t,i,d)
            elif not w: c.pose(la=(.5,.1),ra=(.5,.1),le=.3,re=.3,brow=.9,look=(d*.9,0))
            else: c.pose(la=(.3,.05),ra=(.3,.05),le=.1,re=.1,brow=.8,lid=.25,look=((-d*.9) if int(t*1.6)%2 else d*.9,.1))
            c.root.rotation_euler=(0,0,d*(.45 if not o else .15 if not w else -.10));c.idle(1.);c.mouth('open' if o and not w else 'flat')
        titles(H,t);camh(mix(mix((-.8,-2.2,1.2),(0,-2.9,1.6),ease(t/1.)),(0,-2.3,1.55),sm(2.6,3.4,t)),(0,1.,1.45),29,t,.006)
    return u
# ================================================================ PLOT TWIST: eleven wars, one bridge
def i_wars():
    W_((.10,.05,.04),.8,(.45,.28,.20));floor((.24,.14,.09),.5);box((0,3,2),(9,.1,6),mat('wl7',(.30,.14,.09),.85),None,bev=0);DS=[sph((0,0,-9),(.3,)*3,mat('dst_',(.80,.72,.62),.95),None,seg=18) for _ in range(26)];a=den((0,0,0),0,'open',.80);b=swe((0,0,0),0,'open',.80);ST=[star((0,0,-9),.12,Y_(1.8),None) for _ in range(7)];N=[text(str(i+1),(0,.9,2.42),.62,WE(2.),None,ext=.03) for i in range(11)];[setattr(q,'rotation_euler',(pi/2,0,0)) for q in N];light((-2.2,-2.6,3.4),(0,.9,1.2),440,.5,(1,.86,.70));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(1,.8,.65));H=hud(('PLOT TWIST!',.38,Y_(2.3),.05,.80),('AROUND 11 WARS!!',.265,RG(),.86,99),y=1.05)
    def u(p,t):
        for i,o in enumerate(DS): an=i*2.4+t*5;r_=.30+.42*((i*.37)%1);o.location=(r_*1.25*cos(an),1.1+.35*sin(an),.62+.42*sin(i*1.7+t*4));s=.24+.07*sin(t*11+i);o.scale=(s,)*3
        q=t*7;a.root.location=(-.55+.22*sin(q),1.05,.28+.25*abs(sin(q*.8)));b.root.location=(.55+.22*cos(q),1.05,.28+.25*abs(cos(q*.8)));a.root.rotation_euler=(0,.5*sin(q*.7),.4);b.root.rotation_euler=(0,.5*cos(q*.7),-.4)
        for c,d in((a,1),(b,-1)): c.pose(la=(1.4+.9*sin(q*2+d),.3),ra=(1.4-.9*sin(q*2+d),.3),le=.5,re=.5,brow=-.8);c.idle(1.);c.mouth('open')
        for i,o in enumerate(ST): an=i*.9+t*4;o.location=(1.05*cos(an),.55,1.0+.65*sin(an));o.rotation_euler=(pi/2 if False else 0,0,t*6)
        n=min(10,int((t-.35)/.15)) if t>.35 else -1
        for i,o in enumerate(N): z=1+.5*math.exp(-max(0,t-.35-.15*i)*9);o.scale=(z,)*3 if i==n else (.001,)*3
        titles(H,t);camh(mix((.5,-2.5,1.3),(0,-3.1,1.7),ease(t/1.)),(0,1.0,1.48),29,t,.018)
    return u
def i_bridge():
    W_((.20,.48,.90),1.,(.75,.88,1.));clouds(14,10,6,(.97,.97,.98));se=Sea(cy=12,w=60,d=46,amp=.06,col=(.01,.14,.28));cn=mat('brc',(.70,.72,.74),.7);box((0,6,1.0),(1.9,26,.12),cn,None,bev=0);box((0,6,1.07),(1.7,26,.02),mat('rdb',(.07,.07,.08),.9),None,bev=0);[box((0,y,1.085),(.06,.6,.01),WHT(),None,bev=0) for y in range(-5,18,2)];[box((d*.93,6,1.16),(.05,26,.2),cn,None,bev=0) for d in(-1,1)]
    for y in(4.2,11):
        for d in(-1,1): box((d*1.05,y,2.3),(.16,.22,5.4),cn,None,bev=.02);[cap((d*1.05,y,2.2+.55*i),(d*.96,y+s*(1.1+.75*i),1.15),.014,WHT(),None) for i in range(5) for s in(-1,1)]
    a=den((-.50,.95,1.08),.15,'grin',.66);b=swe((.50,.95,1.08),-.15,'grin',.66);CF=Conf(50,5,.8);fa=emp((0,0,0));light((-4,-5,7),(0,1,1),950,1.,(1,.93,.78));light((3,-3,4),(0,1,1.4),240,.9,(.8,.88,1));H=hud(('AND THEN?',.38,INK(),.05,.50),('A BRIDGE!!',.43,RDK(),.56,99),y=1.0)
    def u(p,t):
        se.set(t);o=t>.5
        for c,i,d in((a,0,1),(b,1,-1)): (yes(c) if o else cross_(c));c.root.location.z=1.08+.10*abs(sin(t*9+i*1.5))*o;c.idle(1.);c.mouth('open' if o else 'smirk')
        CF(t,.56) if t>.56 else CF(0,9);titles(H,t);k=ease((t-.1)/1.1);camh(mix((.3,-.7,1.9),(1.5,-4.0,3.0),k),mix((0,.9,1.75),(0,2.2,1.75),k),31,t,.009)
    return u
# ================================================================ OCTOBER 1943 (quiet)
def nsea(am=.05):
    W_((.02,.035,.09),.8,(.10,.13,.24));sph((1.0,13,5.6),(.42,.42,.42),mat('mnn',(1,.95,.82),.6,emit=2.2),None);se=Sea(cy=12,w=60,d=46,amp=am,col=(.008,.030,.075));light((-3,-3.4,5),(0,1,1),330,1.1,(.66,.78,1));light((2,8,4),(0,2,.5),300,1.4,(.75,.84,1));return se
def fboat(p=None,k=1.):
    """small wooden fishing boat, bow toward -x, cabin at the back"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('fbw',(.07,.15,.20),.8,noise=8);o=lathe([(.01,-1.45),(.26,-1.15),(.46,-.5),(.50,.2),(.46,.9),(.34,1.18),(.01,1.2)],w,e,28);o.rotation_euler=(0,pi/2,0);o.scale=(1,.95,1.);o.location=(0,0,.24);box((.05,0,.50),(2.0,.86,.10),OAK(),e,bev=.03);[box((.05,d*.44,.60),(2.05,.05,.16),mat('fbr',(.50,.46,.38),.8),e,bev=.02) for d in(-1,1)];box((.82,0,.95),(.50,.62,.75),mat('fbc',(.55,.50,.40),.85),e,bev=.04);box((.56,0,1.08),(.02,.40,.26),mat('hmw',(1,.68,.26),.4,emit=4.5),e,bev=0);box((.80,-.32,1.08),(.28,.02,.24),mat('hmw',(1,.68,.26),.4,emit=4.5),e,bev=0);cap((.15,0,.5),(.15,0,1.9),.03,OAK(),e);return e
def i_oct():
    s=snowy();home(.55,5.4,1.05,False);home(-2.0,6.4,1.0,False);a=grown('pap',(.42,1.25,0),pi*.5-.9,'flat',.94);m=grown('mum',(-.40,1.25,0),.35,'flat',.90,1);c=child('k_a',(.0,1.0,0),0,'flat',.62,0);L=[]
    for d in(): e=emp((d*1.6,3.4,2.6));cn=cyl((0,0,0),.75,4.2,mat('bem',(1,.95,.75),.9,alpha=.07,emit=.6),e,r2=.05,bev=0);cn.location=(0,0,-2.1);L.append((e,d))
    H=hud(('THE REAL STORY',.28,WE(1.7),.10,1.00),('OCTOBER 1943',.34,WE(1.7),1.10,2.50),('FAMILIES IN DANGER',.225,WE(1.7),2.58,99),y=1.0)
    def u(p,t):
        [x.location.__setitem__(2,-9) for x in ()];[setattr(e,'rotation_euler',(.15,.35*sin(t*.9+d),0)) for e,d in L];a.pose(la=(.3,.1),ra=(.9,-.3),le=.2,re=.7,brow=.8,look=(.8*sin(t*.9),0));m.pose(la=(.9,-.2),ra=(.5,.0),le=.6,re=.3,brow=.9,look=(.5,-.3));c.pose(la=(.3,.05),ra=(.3,.05),le=.2,re=.2,brow=.9,look=(.5*sin(t*.9),.3));[x.idle(.4) for x in(a,m,c)];[x.mouth('flat') for x in(a,m,c)];titles(H,t);camh(mix((.3,-2.3,1.35),(0,-2.7,1.45),ease(p)),(0,1.5,1.20),27,t,.003)
    return u
def i_boat():
    se=nsea();B=emp((0,0,0));fboat(B,1.15);tp=mat('trp',(.16,.18,.13),.95,noise=10);F_=[]
    f=grown('pap',(.34,-.18,.60),0,'flat',.50);f.root.parent=B;F_.append(f);m=grown('mum',(-.28,-.20,.42),.1,'flat',.50,1);m.root.parent=B;F_.append(m);c=child('k_a',(-.66,-.22,.44),.1,'flat',.38,0);c.root.parent=B;F_.append(c);sph((-.45,-.30,.66),(.62,.20,.20),tp,B,seg=24);H=hud(('HIDDEN IN FISHING BOATS',.185,WE(1.7),.10,1.66),('AT NIGHT',.36,WE(1.7),1.74,99),y=1.0)
    def u(p,t):
        se.set(t);B.location=(.25-.18*t,2.0,.02+se.h(0,2,t)*.7);B.rotation_euler=(.03*sin(t*1.7),.045*sin(t*1.3),.18);[(x.pose(la=(.6,-.1),ra=(.6,-.1),le=.8,re=.8,brow=.8,look=(-.6,0)),x.idle(.4),x.mouth('flat')) for x in F_];titles(H,t);camh(mix((.3,-2.0,1.3),(0,-2.3,1.45),ease(p)),(0,2.0,1.10),29,t,.003)
    return u
def i_shore():
    se=nsea(.035);box((0,3.2,.14),(5,3.,.24),mat('pir',(.20,.13,.07),.9,noise=6),None,bev=.02);[home(x,7.2,.95,True) for x in(-1.7,1.5)];wl=light((0,5.2,2.6),(0,1.6,.8),330,1.0,(1,.68,.34));light((-1.,-.5,2.2),(0,2.2,1.),110,.8,(1,.75,.45));h=grown('pap',(.72,2.35,.26),-.6,'smirk',.92);bl=mat('blk_',(.50,.16,.10),.95,noise=18);m=grown('mum',(-.52,2.25,.26),.35,'flat',.88,1);c=child('k_a',(.05,2.05,.26),.1,'flat',.62,0);ln=emp((0,-.06,-.56),h.arm[1]);cyl((0,0,0),.07,.16,mat('lmp',(1,.72,.30),.4,emit=6),ln);tor((0,0,.14),.06,.012,BLK(),ln,(pi/2,0,0));sph((0,.06,.84),(.34,.27,.36),bl,m.body,seg=24);B=emp((-1.75,.85,0));fboat(B,.7);H=hud(('SWEDEN OPENS ITS DOOR',.20,WE(1.7),.10,1.42),('AROUND 7,000 SAVED',.235,WE(1.7),1.50,99),y=1.0)
    def u(p,t): se.set(t);B.location.z=se.h(-1.7,.85,t);h.pose(la=(.9,.5),ra=(1.15,.15),le=.4,re=.7,brow=.4,look=(-.6,-.3));m.pose(la=(.6,-.2),ra=(.6,-.2),le=1.,re=1.,brow=.6,look=(.6,0));c.pose(la=(.4,.1),ra=(1.3,.5),le=.2,re=.3,brow=.5,look=(.6,.5));[x.idle(.5) for x in(h,m,c)];h.mouth('grin');m.mouth('smirk');c.mouth('grin' if t>1.6 else 'flat');titles(H,t);camh(mix((.3,-.6,1.55),(0,-1.1,1.7),ease(p)),(.05,2.2,1.38),29,t,.003)
    return u
def j_end():
    W_((.16,.16,.26),.8,(.80,.50,.38));clouds(18,9,5,(.60,.42,.42));se=Sea(cy=12,w=60,d=46,amp=.03,col=(.03,.06,.12));light((1,12,2.5),(0,0,.5),900,2.,(1,.60,.35));light((-3,-3,4),(0,1,1),260,1.,(.8,.82,1));BS=[]
    for x,y,k in((-.9,3.6,.85),(1.0,4.6,.85),(-.1,6.4,.85)): e=emp((x,y,0),None,(0,0,.3));fboat(e,k);BS.append(e)
    H=hud(('NEVER AGAIN',.34,WE(1.7),.08,99),y=1.0)
    def u(p,t): se.set(t);[setattr(e.location,'z',se.h(e.location.x,e.location.y,t)) for e in BS];titles(H,t);camh(mix((.1,-2.4,1.45),(0,-2.8,1.6),ease(p)),(0,3.2,1.10),28,t,.003)
    return u
def m_end(): return D.end(1.18,1.84,2.40,2.82)
CUTS=[(0,a_moose,'cut'),(4.33,a_tweet,'whip'),(6.08,a_cens,'cut'),(9.96,b_vs,'whip'),(11.90,b_who,'cut'),(13.90,c_tank,'whip'),(19.18,d_sub,'whip'),(23.55,d_gone,'cut'),(25.70,e_jet,'whip'),(32.06,g_freeze,'whip'),(35.40,g_walk,'whip'),(39.36,g_third,'cut'),(42.40,h_nato,'whip'),(46.18,i_wars,'whip'),(48.86,i_bridge,'cut'),(51.15,i_oct,'black'),(55.65,i_boat,'cut'),(57.94,i_shore,'cut'),(61.80,j_end,'cut'),(63.00,m_end,'whip')]
END=66.8
