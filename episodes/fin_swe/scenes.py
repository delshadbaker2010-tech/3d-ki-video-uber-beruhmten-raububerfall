"""Finland vs. Sweden, a friendly debate on the 3D flag map: the Finnish lighthouse that was built on the Swedish half of the island Market and the border that was bent around it, hockey, soldiers, jets, saunas, submarines, the NATO applications of the same day, and the Finnish war children who were sent to Sweden. The war part is quiet. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;swe=_load('swe_nor','swe_nor/scenes.py').swe;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_;_g=_load('gbr_ger','gbr_ger/scenes.py');snowy=_g.snowy;fall=_g.fall;xtree=_g.xtree;duck=_g.duck;puffs=_g.puffs;puff=_g.puff
NAT.update(fin=('wbw',0),k_a=('rrr',0),k_b=('ggg',0),k_c=('yyy',0),mum=('bbb',0),pap=('kkk',0),twl=('www',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);SWT=lambda:mat('swt_',(1,.78,.08),.4,emit=2.2);FIT=lambda:mat('fit',(.42,.70,1),.4,emit=2.2)
def fin(loc,rz=0,mood='smirk',k=1.):
    """Finland: white jumper with a blue band, blue and white knitted bobble hat"""
    c=nat('fin',loc,rz,mood,k);H=c.head;b=mat('knb2',(.02,.12,.50),.95,noise=26);w=mat('knw',(.92,.92,.90),.95,noise=26);sph((0,.02,.60),(.415,.395,.30),b,H);tor((0,.0,.53),.385,.065,w,H);sph((0,.02,.95),(.12,.12,.12),w,H,seg=16);[sph((.385*sin(a),.02-.375*cos(a),.665),(.045,.03,.045),w,H,seg=8) for a in(-1.5+.3*j for j in range(11))];return c
A_=dict(n='Finland',t='FINLAND',h=.42,flag=('fi',{}),f=fin,at=(25.8,65.6),view=(25.6,64.0,7.4,.80,.05),num=(18.6,66.8),col=FIT,pc='s',tk=(.20,.26,.18),k=.78,win=3.2)
B_=dict(n='Sweden',t='SWEDEN',h=.46,flag=('se',{'panel':1}),f=swe,at=(15.6,64.4),view=(15.4,62.6,8.0,.80,-.05),num=(7.6,66.6),col=SWT,pc='y',tk=(.24,.28,.18),k=.78,win=3.2)
D=Duel(A_,B_,(-1,42,51.5,73.5),.44,62.,((14.2,66.2,.24),(16.6,67.6,.30),(18.4,68.3,.26)))
def lhouse(p=None,k=1.):
    """white house with a red lantern tower"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('lhw',(.90,.88,.84),.8);r=mat('lhr',(.70,.05,.04),.6);box((0,0,.45),(1.05,.8,.90),w,e,bev=.03);box((0,0,.94),(1.15,.9,.08),r,e,bev=.02);cyl((0,0,1.28),.26,.66,w,e,bev=.02);cyl((0,0,1.64),.36,.06,r,e,bev=.01);L=cyl((0,0,1.84),.20,.34,mat('lhl',(1,.90,.45),.3,emit=7),e);[cap((.22*cos(a),.22*sin(a),1.66),(.22*cos(a),.22*sin(a),2.02),.014,BLK(),e) for a in[i*pi/3 for i in range(6)]];cyl((0,0,2.10),.29,.20,r,e,r2=.04);box((0,-.41,.28),(.24,.02,.52),r,e,bev=0);[box((d*.33,-.41,.52),(.20,.02,.26),mat('lhg',(.10,.22,.32),.15),e,bev=0) for d in(-1,1)];return e
def hut(p=None,k=1.,front=True):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('htw',(.40,.20,.08),.85,noise=7);[cyl((0,0,.10+.17*i),.09,1.5,m,e,(0,pi/2,0)) for i in range(0)];box((0,0,.45),(1.3,1.0,.90),m,e,bev=.03);r=mat('htr',(.90,.93,.97),.9);[box((d*.38,0,1.08),(.95,1.25,.09),r,e,rot=(0,d*.62,0),bev=.03) for d in(-1,1)];box((0,-.02,1.0),(.75,.92,.36),m,e,bev=.02);box((0,-.52,.34),(.36,.03,.66),mat('htd',(.18,.08,.03),.8),e,bev=0);cyl((.38,.1,1.42),.07,.40,DST(),e);return e
def pine(x,y,k=1.,p=None):
    e=emp((x,y,0),p);e.scale=(k,)*3;g=mat('png',(.03,.13,.07),.95,noise=10);w=mat('pnw',(.88,.92,.98),.95);cyl((0,0,.15),.08,.3,OAK(),e,v=8);[(cyl((0,0,.55+.42*i),.58-.14*i,.66,g,e,r2=.02,v=14),cyl((0,0,.72+.42*i),.30-.075*i,.33,w,e,r2=.01,v=14)) for i in range(3)];return e
def winter(): daysky((.45,.66,.90));box((0,10,-.05),(60,60,.1),mat('snw2',(.84,.89,.96),.95,noise=5),None,bev=0)
# ================================================================ HOOK: the lighthouse
def a_light():
    daysky((.30,.56,.90));s=Sea(cy=10,w=46,d=18,amp=.05,col=(.03,.20,.32));rk=mat('rck',(.42,.36,.33),.95,noise=7);sph((0,1.6,-.42),(2.2,1.8,.52),rk,None,seg=36);[sph((x,y,.0),(z,z*.8,z*.5),rk,None,seg=16) for x,y,z in((-1.3,.7,.3),(1.2,.6,.26),(1.5,1.8,.4))];L=lhouse(None,.80);L.location=(.22,1.95,-9);SG=emp((-.95,2.3,.05));cap((0,0,0),(0,0,1.9),.03,STEEL(),SG);fl=emp((.42,0,1.62),SG);box((0,0,0),(.80,.02,.50),mat('sfb',(.01,.10,.40),.6,emit=.12),fl,bev=0);box((-.10,-.013,0),(.10,.01,.50),mat('sfy',(1,.72,.02),.6,emit=.2),fl,bev=0);box((0,-.013,0),(.80,.01,.10),mat('sfy',(1,.72,.02),.6,emit=.2),fl,bev=0);a=fin((.78,.70,.06),-.2,'grin',.78);b=swe((-.74,.70,.06),.3,'open',.78);DS=puffs(12,.6);H=hud(("FINLAND'S LIGHTHOUSE",.20,INK(),.05,1.50),('IN SWEDEN?!',.37,RDK(),1.56,2.28),('BY ACCIDENT',.34,INK(),2.34,99),y=1.0)
    def u(p,t):
        s.set(t);k=ease((t-.12)/.38);L.location=(.22,1.95,mix(3.2,-.02,k*k));q=max(0,t-.5)
        for i,x in enumerate(DS): f=q*1.1;an=i*.524;x.location=(.22+(.5+.8*f)*cos(an),1.75+(.4+.6*f)*sin(an)*.8,.12+.25*f) if 0<f<1 else (0,0,-9);x.scale=(.16*(1-f)+.02,)*3
        fl.rotation_euler=(0,0,.12*sin(t*5));o=t>2.28
        b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.7,.5)) if t>.45 else b.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2)
        a.pose(la=(2.4,.2),ra=(2.3+.3*sin(t*12),.35),le=.2,re=.4,brow=.5) if not o else a.pose(la=(.9,.8),ra=(.9,.8),le=1.35,re=1.35,brow=.9,look=(-.6,0));[c.idle(1.) for c in(a,b)];a.mouth('grin');b.mouth('open' if t>.45 else 'flat');titles(H,t);camh(mix((.6,-2.0,1.0),(0,-2.95,1.55),ease(t/.9)),mix((.1,1.6,1.55),(0,1.3,1.42),ease(t/.9)),27,t,.010+.05*math.exp(-abs(t-.5)*9))
    return u
def a_bend():
    daysky((.30,.56,.90));box((0,0,-.06),(40,40,.1),mat('sfl',(.02,.17,.27),.35,noise=4),None,bev=0);rk=mat('rck',(.42,.36,.33),.95,noise=7);sph((0,1.7,-.12),(1.55,2.35,.34),rk,None,seg=40);L=lhouse(None,.62);L.location=(-.52,2.1,.20);m=mat('brd',(1,.06,.04),.4,emit=2.4);N=26;P=[sph((0,0,0),(.062,)*3,m,None,seg=12) for _ in range(N)];tg=[]
    for s_,x,c in(('SWE',-.62,INK()),('FIN',.80,INK())): e=emp((x,1.15 if x<0 else 1.75,.36));e.rotation_euler=(-.35,0,0);text(s_,(0,0,0),.30,c,e,ext=.02);tg.append(e)
    b=swe((-.98,-.15,0),.3,'flat',.62);a=fin((.98,-.15,0),-.3,'grin',.62);H=hud(('JUST BEND THE',.30,INK(),.15,.82),('BORDER!!',.48,RDK(),.88,1.62),('BRO, WHAT?!',.38,RDK(),1.68,99),y=1.0)
    def u(p,t):
        k=ease((t-.60)/.55);k=k*(1+.12*sin(18*max(0,t-1.1))*math.exp(-6*max(0,t-1.1)))
        for i,o in enumerate(P): y=-.35+3.95*i/(N-1);z=.24*math.sqrt(max(0,1-((y-1.7)/2.5)**2))+.03;w=math.exp(-((y-2.15)/.55)**2)*-1.06+math.exp(-((y-.85)/.50)**2)*.42;o.location=(.02+w*k,y,z)
        [c.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3) for c in(a,b)];a.pose(la=(.4,.1),ra=(1.9+.3*sin(t*10),.1),le=.3,re=.4,brow=.4,look=(-.6,.1));b.pose(la=(1.5,.75),ra=(1.5,.75),le=1.3,re=1.3,brow=.95,look=(.6,.1)) if t>1.0 else 0;[c.idle(1.) for c in(a,b)];a.mouth('grin');b.mouth('open' if t>1.0 else 'flat');titles(H,t);camh(mix((0,-1.9,4.2),(0,-3.0,3.1),ease(p)),(0,1.35,.55),29,t,.007)
    return u
def b_vs(): return D.vs(.27,1.05,.70)
def b_who(): return D.who()
def stick(c,d,m):
    e=emp((0,-.04,-.42),c.arm[1 if d>0 else 0]);cap((0,0,.25),(0,0,-.85),.028,m,e);box((d*.12,0,-.88),(.30,.05,.10),m,e,bev=.02);return e
def b_hockey():
    W_((.05,.09,.18),.9,(.30,.42,.60));box((0,8,-.05),(40,40,.1),mat('ice',(.80,.88,.96),.16),None,bev=0);box((0,1.1,.002),(.09,9,.004),RED(),None,bev=0);tor((0,1.1,.002),.95,.03,mat('icb',(.05,.18,.60),.5),None).scale=(1,1,.1);box((0,4.4,.45),(12,.15,.9),WHT(),None,bev=.03);box((0,4.3,.86),(12,.2,.08),JM('r',REDC),None,bev=0);r=random.Random(4);[sph((-4+.55*i,5.3+.5*(i%2),1.15+.06*r.random()),(.22,.2,.25),mat('fan%d'%(i%4),((.03,.15,.5),(.9,.7,.05),(.85,.87,.9),(.05,.25,.6))[i%4],.8),None,seg=12) for i in range(16)]
    a=fin((-.70,.95,0),.5,'flat',.92);b=swe((.70,.95,0),-.5,'flat',.92);sk=mat('stk',(.60,.36,.12),.6);stick(a,1,sk);stick(b,-1,sk);pk=cyl((0,.55,.03),.11,.06,BLK(),None,bev=.01);light((-2.5,-3,4.5),(0,1,1.2),560,.7,(.9,.95,1));light((2.6,-2.6,3),(0,1,1.2),280,.6,(1,.85,.75));CL=[sph((0,0,-9),(.1,)*3,mat('cld',(.93,.94,.96),.95),None,seg=18) for _ in range(16)];ST=[star((0,0,-9),.14,mat('ccs',(1,.75,.05),.4,emit=1.6)) for _ in range(6)];H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.66),('ONE THING...',.34,WE(2.),.72,1.56),('HOCKEY!!',.50,Y_(2.3),1.60,2.30),('IT GETS UGLY',.33,RG(),2.36,99),y=1.0)
    def u(p,t):
        o=t>2.45;x=.5*sin(t*5) if t<1.6 else .3*sin(t*12);pk.location=(x,.50,.03)
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(.75+.25*sin(t*(5 if t<1.6 else 12)+d),.10),('la' if d>0 else 'ra'):(.9,-.3),('re' if d>0 else 'le'):.1,('le' if d>0 else 're'):1.1},brow=-.75,lid=.15,look=(d*.7,-.1),lean=.16);c.idle(1.);c.mouth('flat' if t<1.6 else 'open')
        a.root.location.x=mix(-.72,-.42,sm(2.3,2.6,t));b.root.location.x=mix(.72,.42,sm(2.3,2.6,t))
        for i,q in enumerate(CL): an=i*.393+t*7;q.location=((.62+.14*sin(i*3+t*9))*cos(an),.62+.25*sin(an),.95+.62*sin(an*1.0+i)) if o else (0,0,-9);q.scale=(.27+.08*sin(i*2+t*13),)*3
        for i,q in enumerate(ST): an=i*1.05+t*5;q.location=(1.0*cos(an),.25,1.05+.85*sin(an)) if o else (0,0,-9)
        titles(H,t);camh(mix((.5,-2.5,1.0),(0,-2.95,1.55),ease(t/1.2)),(0,.9,1.42),27,t,.008+.03*o)
    return u
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.40),[dict(i=1,t=0,tt=[('SWEDEN',.46,SWT(),1.86,3.30)],kind='pawn',n=9,d=.42,ps=.68,ts=2.0,dt=.07,vals=['30,000','60,000','90,000'],tv=2.72,num=(7.2,67.3),ns=.46,ne=3.32),dict(i=0,t=3.38,tt=[('FINLAND',.42,FIT(),3.38,99)],kind='pawn',n=28,d=.34,ps=.68,ts=3.5,dt=.045,vals=['90,000','180,000','280,000'],tv=4.20,num=(34.5,69.4),ns=.34)],None)
def c_hide():
    winter();r=random.Random(5);[pine(x,y,k) for x,y,k in((-1.15,2.1,.95),(1.15,2.2,1.0),(0,3.1,1.15),(-2.1,3.6,1.25),(2.1,3.7,1.2),(-1.1,4.8,1.3),(1.2,5.0,1.35),(0,6.2,1.4),(-2.8,5.6,1.4),(2.9,5.8,1.4))];sn=mat('snw2',(.84,.89,.96),.95,noise=5);[sph((x,y,-.05),(z,.35,z*.62),sn,None,seg=20) for x,y,z in((-.62,.95,.52),(.66,1.0,.55))];b=swe((0,.45,0),pi,'flat',.80);F_=[(fin((x,y,-3),0,'grin',k),x,y,z,d) for x,y,z,k,d in((-.62,1.35,-.42,.72,.62),(.68,1.40,-.42,.72,.80),(-1.05,2.6,.0,.66,.95),(1.10,2.75,.0,.66,1.08),(0.02,3.65,.25,.70,1.2))];H=hud(('WHERE ARE THEY?!',.25,RDK(),.05,1.34),('1 : 0 FINLAND',.30,INK(),1.40,99),y=1.0)
    def u(p,t):
        b.root.rotation_euler=(0,0,pi+.9*sin(t*4) if t<.9 else pi+2.9*ease((t-.9)/.25));b.pose(la=(1.9,-.3),ra=(.4,.1),le=1.5,re=.3,brow=.3) if t<.9 else b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95);b.idle(1.);b.mouth('open')
        for i,(c,x,y,z,d) in enumerate(F_): k=pops(t,d,8);c.root.location=(x,y,mix(-2.2,z,min(1.1,k)));c.pose(la=(2.6+.2*sin(t*12+i),.2),ra=(2.6-.2*sin(t*12+i),.2),le=.2,re=.2,brow=.5);c.idle(1.);c.mouth('grin')
        titles(H,t);camh(mix((.3,-2.3,1.7),(0,-3.0,1.95),ease(t/1.1)),(0,1.5,1.35),28,t,.008)
    return u
def d_jet(): return D.count(('ROUND 2: JETS',.29,Y_(2.3),.05,.94),[dict(i=0,t=0,tt=[('FINLAND',.42,FIT(),.99,2.44)],kind='jet',n=20,k=.62,ts=1.1,dt=.04,org=(33.0,67.2,4,2.2,1.9),z=.5,vals=['20','40','60'],tv=1.95,num=(34.0,69.6),ns=.56,ne=2.46),dict(i=1,t=2.52,tt=[('SWEDEN',.46,SWT(),2.52,3.96),('HOMEMADE!!',.36,WE(2.),4.02,5.0)],kind='jet',n=32,k=.60,ts=2.7,dt=.03,org=(2.6,61.8,5,1.9,1.8),z=.5,vals=['30','70','100'],tv=3.34,num=(6.8,66.6),ns=.62,ne=5.0)],(5.05,'1 : 1',.70,1))
def e_sau():
    M=D.map();F=D.figs(M);R=random.Random(7);HT=[]
    for n,m,i0 in(('Sweden',5,0),('Finland',44,0)):
        G_=M.grid(n,.30 if n=='Finland' else .5,[M.P(*q['at'],M.top) for q in D.S],.40);R.shuffle(G_)
        for i,v in enumerate(G_[:m]): HT.append((hut(emp(v),.17 if n=='Finland' else .17),(1.75+.12*i) if n=='Sweden' else 2.80+.032*i))
    a=D.V(M,1,.98);b=D.V(M,0,.92);c=(M.P(21.,63.6,.2),8.8,.84,.0);H=hud(('BONUS ROUND!',.33,Y_(2.3),.05,.62),('SAUNAS!!',.48,RG(),.68,1.62),('SWEDEN: SOME',.32,SWT(),1.68,2.62),('FINLAND: 3 MILLION',.235,FIT(),2.68,99),y=1.0)
    def u(p,t):
        for e,d in HT: e.scale=(.17*pops(t,d,9)+.0005,)*3
        o=t>2.7;yes(F[0]) if o else cross_(F[0]);F[1].pose(la=(.9,.6),ra=(.9,.6),le=1.2,re=1.2,brow=.5) if not o else F[1].pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.8,0));[x.idle(1.) for x in F];F[0].mouth('open' if o else 'smirk');F[1].mouth('flat' if not o else 'open');titles(H,t);v=fly(c,a,(t-1.25)/.4,2.);v=fly(v,b,(t-2.35)/.4,2.) if t>2.35 else v;look(*v,t=t,amt=.008)
    return u
def e_in():
    W_((.12,.06,.03),.6,(.50,.24,.10));m=mat('swd',(.52,.29,.13),.85,noise=6);box((0,2.6,1.5),(7,.1,3.6),m,None,bev=0);[box((0,2.53,.15+.30*i),(7,.02,.02),mat('swl',(.28,.14,.06),.9),None,bev=0) for i in range(11)];floor((.34,.18,.08),.8);box((0,1.65,.30),(3.4,1.0,.60),mat('sbn',(.60,.36,.17),.8,noise=6),None,bev=.03)
    a=fin((-.62,1.15,.0),.25,'smirk',.90);b=swe((.62,1.15,.0),-.25,'flat',.90);tw=mat('twl',(.94,.94,.92),.95,noise=14);[(cyl((0,0,.56),.335,.34,tw,c.body,bev=.05)) for c in(a,b)];SV=emp((1.15,.65,0));box((0,0,.28),(.50,.45,.56),DST(),SV,bev=.03);[sph((-.16+.11*(i%4),-.12+.12*(i//4),.60),(.085,.08,.07),mat('stn',(.28,.25,.24),.9),SV,seg=10) for i in range(12)];box((0,-.235,.24),(.28,.02,.16),mat('svf',(1,.35,.05),.4,emit=6),SV,bev=0);S_=puffs(18,.28);SB=sweat(b,3);SA=sweat(a,3);light((-2.5,-3,3.6),(0,1,1.4),480,.7,(1,.82,.58));light((1.2,-.6,.7),(.4,1,1.2),60,.3,(1,.45,.15));H=hud(('1 SAUNA = 2 PEOPLE',.225,Y_(2.3),.45,2.38),('2 : 1',.70,Y_(2.3),2.44,99),y=1.0)
    def u(p,t):
        for i,x in enumerate(S_): f=(t*.35+i/18)%1;x.location=(-1.2+2.4*((i*.37)%1),.4+.9*((i*.61)%1),.3+2.1*f);x.scale=(.10+.20*f,)*3
        a.pose(la=(.9,.65),ra=(.9,.65),le=.6,re=.6,brow=.1,lid=.6) if t<2.44 else yes(a);b.pose(la=(.4,.15),ra=(2.1+.12*sin(t*10),.25),le=.3,re=1.9,brow=.9,lid=.3,lean=.12,look=(-.5,0));[c.idle(1.) for c in(a,b)];a.mouth('smirk' if t<2.44 else 'open');b.mouth('open');drip(SB,t*1.8);drip(SA,t*.6);titles(H,t);camh(mix((.8,-1.9,1.5),(0,-2.8,1.65),ease(t/1.1)),mix((.35,1.1,1.5),(0,1.1,1.46),ease(t/1.1)),27,t,.007)
    return u
# ================================================================ STRATEGY
def g_forest():
    M=D.map();F=D.figs(M);R=random.Random(6);g=mat('png',(.03,.13,.07),.95);w=mat('pnw',(.88,.92,.98),.95);G_=M.grid('Finland',.26,[M.P(*q['at'],M.top) for q in D.S],.38);R.shuffle(G_);PP=[(emp(v),R.uniform(.24,.36),i) for i,v in enumerate(G_[:70])]
    for e,h,i in PP: cyl((0,0,h/2),h*.34,h,g,e,v=8,r2=.01);cyl((0,0,h*.76),h*.18,h*.48,w,e,v=8,r2=.004)
    c0=M.P(26.,64.4);FL=[(sph((0,0,-9),(.022,)*3,mat('flk',(1,1,1),.6,emit=1.2),None,seg=6),R.uniform(-3,3),R.uniform(-3.5,3),R.random(),R.uniform(.5,1.)) for _ in range(120)];a=D.V(M,0,1.05);b=(M.P(26.,62.6,.3),4.6,.62,-.10);H=hud(('THE STRATEGY',.31,Y_(2.3),.05,.72),('SNOWY FOREST',.31,FIT(),.78,2.26),('GOOD LUCK, BRO',.28,WE(2.),2.32,99),y=1.0)
    def u(p,t):
        for e,h,i in PP: e.scale=(pops(t,.35+.018*i,8)+.0005,)*3
        for o,x,y,f,s in FL: o.location=c0+Vector((x+.2*sin(t*2+f*9),y,2.9-2.9*((f+t*.45*s)%1)))
        k=sm(1.3,2.0,t);F[0].root.location=M.P(25.8,65.6,M.top-.95*k);F[0].pose(la=(.5,.1),ra=(1.5,-.5),le=.3,re=1.9,brow=.3);F[1].pose(la=(1.8,-.35),ra=(1.8,-.35),le=1.6,re=1.6,brow=.4,look=(.8,0));[c.idle(1.) for c in F];F[0].mouth('smirk');F[1].mouth('flat');titles(H,t);v=fly((a[0],a[1]*(1.3-.3*ease(t/.9)),a[2],a[3]),b,(t-2.2)/.6,1.);look(*v,t=t,amt=.007)
    return u
def g_sub():
    def ex(M,F):
        d=duck(None,.60);dp=M.P(20.0,61.0,0)
        def X(t,v): a=ease((t-2.5)/.25);d.location=dp+Vector((.08*sin(t*2),0,-.6+.6*a+.03*sin(t*6)));d.rotation_euler=(0,.10*sin(t*6),.5)
        return X
    return D.count(('BUT WAIT...',.36,WE(2.),.05,.72),[dict(i=1,t=0,tt=[('SWEDEN: SUBS!!',.30,SWT(),.78,1.64)],kind='sub',n=4,k=1.25,ts=.95,dt=.09,org=(19.4,58.6,2,3.0,1.9)),dict(i=0,t=1.72,tt=[('FINLAND: ZERO',.31,RG(),1.72,99)])],None,extra=ex)
def g_split():
    daysky((.30,.56,.90));wt=mat('wbk',(.02,.22,.36),.6,emit=.14);box((0,4,-4.0),(30,.1,10),wt,None,bev=0);box((0,7,.98),(30,6,.06),mat('wtp',(.05,.32,.46),.15,noise=4),None,bev=0);ld=mat('lnd',(.30,.20,.12),.95,noise=6);sn=mat('snw2',(.84,.89,.96),.95,noise=5);box((-1.95,2.2,-1.0),(2.9,2.6,4.0),ld,None,bev=.10);box((-1.95,2.2,1.02),(3.0,2.7,.16),sn,None,bev=.07);hu=hut(None,.98);hu.location=(-.98,2.4,1.08);a=fin((-.98,1.30,1.08),.15,'smirk',.44);S_=puffs(8,.6);sb=emp((.72,1.5,.42));sq=emp((0,0,0),sb);submarine(sq,.44);sq.rotation_euler=(0,0,-pi/2);b=swe((.72,1.45,.40),-.1,'grin',.46);BB=[sph((0,0,-9),(.05,)*3,mat('bbl',(.75,.92,1),.1,alpha=.4),None,seg=10) for _ in range(20)];FS=[sph((0,0,0),(.11,.04,.07),mat('fsh',(1,.45,.08),.5),None,seg=12) for _ in range(5)];light((1.2,-2.5,.6),(.6,1.5,.3),120,.8,(.6,.9,1));H=hud(('SAUNA GUY',.38,INK(),.10,1.20),('SUBMARINE GUY',.28,INK(),1.26,99),y=1.0)
    def u(p,t):
        puff(S_,t,(-.62,2.5,2.45),.8,.18,1.2);a.pose(la=(.9,.65),ra=(.9,.65),le=.6,re=.6,brow=.1,lid=.55);a.idle(1.);a.mouth('smirk');z=.04*sin(t*3);sb.location=(.72,1.5,.40+z);b.root.location=(.72,1.62,.42+z);b.pose(la=(.4,.1),ra=(2.3+.3*sin(t*11),.25),le=.3,re=.3,brow=.4);b.idle(1.);b.mouth('grin')
        for i,o in enumerate(BB): f=(t*.7+i/20)%1;o.location=(1.35+.2*sin(i*3),1.3,.35+.55*f);o.scale=(.015+.025*f,)*3
        for i,o in enumerate(FS): o.location=(.2+((i*.43+t*.25)%1)*1.5,2.6,-.1-.16*i)
        titles(H,t);k=sm(1.0,1.35,t);q=sm(1.9,2.3,t);v=mix((-.85,-1.9,1.85),(.62,-1.9,.75),k);l=mix((-.90,1.3,1.62),(.66,1.4,.72),k);camh(mix(v,(0,-3.3,1.35),q),mix(l,(0,1.4,1.15),q),27,t,.007)
    return u
# ================================================================ PARTNERS
def h_call():
    W_((.04,.08,.18),.8,(.20,.25,.45));floor((.08,.10,.18),.35);box((0,3.0,2),(9,.1,6),mat('wl9',(.05,.10,.24),.85),None,bev=0);a=fin((-.72,.85,0),.35,'grin',.90);b=swe((.72,.85,0),-.35,'grin',.90);cyl((0,1.1,.36),.28,.72,OAK(),None,bev=.03);PH=emp((0,1.1,.72));r=mat('tph',(.75,.03,.03),.25);box((0,0,.12),(.42,.34,.20),r,PH,bev=.06);cyl((0,-.17,.15),.11,.03,WHT(),PH,(pi/2-.3,0,0),bev=.01);[cap((d*.14,0,.2),(d*.14,0,.30),.03,r,PH) for d in(-1,1)];handset(a,1,False);handset(b,-1,False);cb=mat('cbl',(.02,.02,.025),.6);[tube([(d*.16,1.05,.84),(d*.22,.75,.62),(d*.30,.62,.80),(d*.36,.62,1.12)],.014,cb,None) for d in(-1,1)];SN=emp((0,2.85,2.62));text('NATO',(0,0,0),.44,WE(1.6),SN,ext=.02)
    light((-2.6,-3,3.6),(0,.8,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.8,1.3),270,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,WE(2.),.05,1.28),('FINLAND CALLS...',.265,FIT(),1.34,2.26),('NATO!',.60,WE(2.),2.32,2.66),('SWEDEN CALLS...',.27,SWT(),2.72,3.62),('ALSO NATO',.40,RG(),3.68,99),y=1.0)
    def u(p,t):
        ta=1.3<t<2.7;tb=2.7<t<4.1;w=t>3.9;a.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if not w else .9,look=(0 if not w else .8,0));b.pose(la=(2.05,-.30),ra=(.4,.1),le=1.95,re=.4,brow=.3 if not w else .9,look=(0 if not w else -.8,0));[c.idle(1.) for c in(a,b)];a.mouth('open' if ta and sin(t*14)>0 else 'flat' if w else 'grin');b.mouth('open' if tb and sin(t*14)>0 else 'flat' if w else 'smirk')
        PH.rotation_euler=(0,.07*sin(t*40)*(t<1.2 or 2.3<t<2.6 or 3.7<t<4.0),0);hid(SN,t<2.3);titles(H,t);k=sm(1.2,1.5,t)*(1-sm(3.8,4.05,t));x=mix(-.62,.62,sm(2.6,2.9,t));camh(mix((0,-2.95,1.65),(x*.9,-2.1,1.62),k),mix((0,.85,1.45),(x*.8,.85,1.50),k),27,t,.007)
    return u
def h_same():
    W_((.10,.16,.34),.9,(.55,.62,.80));floor((.30,.34,.44),.4);box((0,3.0,2),(9,.1,6),mat('wl7',(.28,.38,.60),.85),None,bev=0);a=fin((-.64,.80,0),.3,'grin',.92);b=swe((.64,.80,0),-.3,'grin',.92);CA=emp((0,2.0,2.50));box((0,0,0),(1.10,.06,.78),WHT(),CA,bev=.03);box((0,-.01,.29),(1.10,.06,.20),RED(),CA,bev=.02);text('MAY 2022',(0,-.045,.245),.13,WE(1.4),CA,ext=.003);text('18',(0,-.04,-.28),.44,INK(),CA,ext=.006);PA=[]
    for c,i in((a,1),(b,0)): e=emp((0,-.06,-.50),c.arm[i]);box((0,0,-.10),(.34,.02,.42),PAP(),e,bev=.008);[box((0,-.014,-.02-.07*j),(.24,.004,.015),INK(),e,bev=0) for j in range(4)];PA.append(e)
    HT=heart_(None,.34);light((-2.6,-3,3.6),(0,.8,1.3),500,.6,(1,.90,.78));light((2.6,-2.6,2.6),(0,.8,1.3),270,.6,(.75,.80,1));C=Conf(44,6,.8);H=hud(('THEY APPLIED...',.285,INK(),.10,1.16),('SAME DAY!!',.42,RDK(),1.22,2.24),('BESTIES!',.46,Y_(2.3),2.30,99),y=1.0)
    def u(p,t):
        o=t>2.25
        for c,d in((a,1),(b,-1)):
            ar='ra' if d>0 else 'la';ot='la' if d>0 else 'ra';ae='re' if d>0 else 'le';oe='le' if d>0 else 're'
            if t<1.2: c.pose(**{ar:(1.9+.15*sin(t*12),-.05),ot:(.3,.1),ae:.2,oe:.2},brow=.3,look=(0,.2))
            elif not o: c.pose(**{ar:(1.9,-.05),ot:(.9,.6),ae:.2,oe:1.2},brow=.95,look=(d*.9,0))
            else: c.pose(**{ar:(2.5,-.18),ot:(2.3+.3*sin(t*12),.3),ae:.1,oe:.3},brow=.4,look=(d*.5,.1))
            c.root.location=(-d*mix(.66,.50,sm(2.2,2.5,t)),.80,.05*abs(sin(t*9))*o);c.idle(1.);c.mouth('grin' if not(1.2<t<2.25) else 'open')
        [hid(e,o) for e in PA];CA.scale=(1+.18*max(0,math.exp(-max(0,t-1.3)*6))*(t>1.3),)*3;HT.location=(0,.75,2.02+.03*sin(t*7));HT.scale=(.30*pops(t,2.35,8)*(1+.08*sin(t*10))+.001,)*3;hid(CA,t>2.35);C(t,2.3) if t>2.3 else C(0,9);titles(H,t);camh(mix((.3,-2.6,1.4),(0,-2.95,1.65),ease(t/1.)),(0,.85,1.48),27,t,.008)
    return u
# ================================================================ WAR CHILDREN (quiet)
def child(n,loc,rz=0,mood='flat',k=.62,h=0):
    """a child with a cap or a headscarf and a paper name tag around the neck"""
    c=nat(n,loc,rz,mood,k);nohair(c);H=c.head;hc=((.40,.24,.09),(.18,.08,.03),(.55,.38,.16))[h];hair0(H,mat('chh%d'%h,hc,.6));w=mat('chk%d'%h,((.22,.25,.34),(.45,.16,.14),(.24,.34,.24))[h],.95,noise=20);sph((0,.05,.50),(.42,.40,.40),w,H) if h==1 else (sph((0,.02,.60),(.40,.385,.26),w,H),tor((0,0,.53),.375,.055,w,H));tor((0,0,1.14),.23,.07,w,c.body);tube([(-.16,-.20,1.12),(-.06,-.30,.96),(.0,-.315,.90)],.010,LEA(),c.body);tube([(.16,-.20,1.12),(.06,-.30,.96),(.0,-.315,.90)],.010,LEA(),c.body);t=emp((0,-.325,.79),c.body);box((0,0,0),(.26,.015,.17),PAP(),t,bev=.006);[box((0,-.010,.03-.05*j),(.18,.004,.014),INK(),t,bev=0) for j in range(2)]
    for o in c.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('j_'): o.data.materials[0]=mat('cot%d'%h,((.30,.13,.10),(.12,.22,.20),(.34,.27,.14))[h],.95,noise=14)
    return c
def scase(p=None,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,.20),(.46,.18,.34),mat('scs',(.30,.15,.06),.8,noise=9),e,bev=.04);tor((0,0,.40),.07,.016,BLK(),e,(pi/2,0,0));[box((d*.13,0,.20),(.03,.19,.35),LEA(),e,bev=0) for d in(-1,1)];return e
def grown(n,loc,rz=0,mood='flat',k=.92,f=0):
    c=nat(n,loc,rz,mood,k);H=c.head
    if f: nohair(c);h=mat('mmh',(.45,.27,.10),.6);hair0(H,h);sph((0,.10,.36),(.43,.33,.42),h,H);sph((0,.28,.72),(.17,)*3,h,H)
    else: cyl((0,.02,.64),.37,.12,mat('pcp',(.16,.14,.12),.95),H,bev=.03);sph((0,-.30,.60),(.24,.17,.028),mat('pcp',(.16,.14,.12),.95),H)
    return c
def home(x,y,k=1.,lit=True,door=False):
    e=emp((x,y,0));e.scale=(k,)*3;r=mat('hmr',(.42,.06,.04),.85,noise=6);box((0,0,.9),(2.4,1.6,1.8),r,e,bev=.03);[box((d*.68,0,2.15),(1.7,1.9,.14),mat('snw',(.72,.78,.90),.95),e,rot=(0,d*.62,0),bev=.05) for d in(-1,1)];box((0,0,1.95),(1.35,1.5,.9),r,e,bev=.02);w=mat('hmw',(1,.68,.26),.4,emit=4.5 if lit else .2);[(box((d*.78,-.81,1.05),(.44,.03,.52),w,e,bev=0),box((d*.78,-.83,1.05),(.04,.03,.56),WHT(),e,bev=0),box((d*.78,-.83,1.05),(.50,.03,.04),WHT(),e,bev=0)) for d in(-1,1)];box((0,-.81,.66),(.72,.04,1.32),WHT(),e,bev=.01);box((0,-.835,.64),(.60,.02,1.24),w if door else mat('hmd',(.10,.05,.03),.8),e,bev=0);return e
def i_war():
    s=snowy();home(.9,6.0,1.1);xtree((-1.6,5.0,0),0);a=grown('pap',(-.52,1.15,0),.45,'flat',.96);c=child('k_a',(.42,1.05,0),-.55,'flat',.66,0);S=scase();S.location=(.98,.95,0);H=hud(('THE REAL STORY',.28,WE(1.7),.10,1.46),('WORLD WAR 2',.36,WE(1.7),1.54,2.10),('FINLAND: ATTACKED',.24,WE(1.7),2.16,99),y=1.0)
    def u(p,t): fall(s,t);a.pose(la=(.3,.08),ra=(1.0,-.05),le=.1,re=.2,brow=.7,lid=.15,look=(.6,-.6),head=(.18,0,0),lean=.10);c.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.9,look=(-.5,.7),head=(-.15,0,0));[x.idle(.5) for x in(a,c)];a.mouth('flat');c.mouth('flat');titles(H,t);camh(mix((.3,-2.4,1.5),(0,-2.7,1.5),ease(p)),(0,1.1,1.25),27,t,.003)
    return u
def i_kids():
    s=snowy();tr=emp((0,4.2,0));g=mat('wgn',(.10,.17,.13),.6);box((0,0,1.35),(9,1.6,1.9),g,tr,bev=.10);box((0,0,2.42),(9.2,1.8,.30),mat('snw',(.72,.78,.90),.95),tr,bev=.10);[box((-3.6+1.2*i,-.82,1.6),(.72,.03,.62),mat('hmw',(1,.68,.26),.4,emit=4.5),tr,bev=0) for i in range(7)];[cyl((-3.9+1.3*i,-.75,.30),.30,.10,BLK(),tr,(pi/2,0,0)) for i in range(7)];K_=[child(n,(0,0,0),0,'flat',k,h) for n,k,h in(('k_a',.72,0),('k_b',.62,1),('k_c',.68,2))];SC=[scase(None,.75) for _ in K_];H=hud(('70,000 CHILDREN',.27,WE(1.7),.15,1.95),('WITH NAME TAGS',.28,WE(1.7),2.35,99),y=1.0)
    def u(p,t):
        fall(s,t+4);w=1-sm(1.5,2.0,t)
        for i,(c,q) in enumerate(zip(K_,SC)): x=(-.78,0,.78)[i];c.root.location=(x+mix(-.9,0,ease(t/1.9)),1.0+.1*(i==1),.03*abs(sin(t*7+i))*w);c.root.rotation_euler=(0,0,mix(.7,0,sm(1.5,2.1,t)));c.pose(la=(.3+.2*sin(t*7+i)*w,.05),ra=(.25,.06),le=.1,re=.1,brow=.75,lid=.1,look=(0,.25));c.idle(.5);c.mouth('flat');q.location=(c.root.location.x+.30,.98,.02)
        titles(H,t);k=sm(2.0,3.0,t);camh(mix((0,-2.9,1.45),(0,-1.9,1.05),k),mix((0,1.0,1.18),(0,1.0,.84),k),27,t,.003)
    return u
def i_door():
    s=snowy();home(0,2.8,1.25,True,True);m=grown('mum',(-.02,1.45,0),0,'smirk',.92,1);c=child('k_b',(0,0,0),pi-.5,'smirk',.62,1);light((0,1.7,1.7),(0,.4,.4),70,.5,(1,.62,.28));H=hud(('SWEDEN OPENS ITS DOORS',.185,WE(1.7),.45,99),y=1.0)
    def u(p,t):
        fall(s,t+8);k=ease(t/1.5);c.root.location=(mix(.95,.42,k),mix(.1,.95,k),.04*abs(sin(t*9))*(k<.97));c.root.rotation_euler=(0,0,mix(pi-.7,pi-.55,k));c.pose(la=(1.5,.2),ra=(1.5,.2),le=.1,re=.1,brow=.3);c.idle(.5);m.pose(la=(1.25,.45),ra=(1.25,.45),le=.25,re=.25,brow=.4,look=(.5,-.5),head=(.14,0,0),lean=.10);m.idle(.6);m.mouth('grin');titles(H,t);camh(mix((.35,-2.7,1.5),(0,-2.7,1.55),ease(p)),(0,1.3,1.30),28,t,.003)
    return u
def j_end():
    s=snowy();home(0,3.4,1.0);[((cyl((x,1.2+.2*abs(x),.10),.10,.20,mat('lnb',(.85,.90,1),.2,alpha=.5),None,bev=.02)),sph((x,1.2+.2*abs(x),.10),(.035,.035,.06),mat('cdf',(1,.62,.18),.4,emit=14),None,seg=10)) for x in(-.7,-.35,0,.35,.7)];H=hud(('NEVER AGAIN',.34,WE(1.7),.20,99),y=.96)
    def u(p,t): fall(s,t+12);titles(H,t);camh(mix((.1,-2.2,1.2),(0,-2.6,1.3),ease(p)),(0,1.8,1.0),27,t,.003)
    return u
def m_end(): return D.end(.53,1.19,1.85,2.38)
CUTS=[(0,a_light,'cut'),(3.13,a_bend,'whip'),(5.98,b_vs,'whip'),(7.68,b_who,'cut'),(9.00,b_hockey,'cut'),(12.64,c_sold,'whip'),(18.27,c_hide,'cut'),(20.67,d_jet,'whip'),(26.18,e_sau,'whip'),(30.95,e_in,'cut'),(34.15,g_forest,'whip'),(37.60,g_sub,'whip'),(40.55,g_split,'cut'),(43.17,h_call,'whip'),(47.45,h_same,'cut'),(50.70,i_war,'black'),(54.25,i_kids,'cut'),(58.03,i_door,'cut'),(60.18,j_end,'cut'),(61.50,m_end,'whip')]
END=65.2
