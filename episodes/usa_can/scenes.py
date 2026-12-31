"""USA vs. Canada, a friendly debate on the 3D flag map: the two real old invasion plans, soldiers, tanks, carriers, the longest border, winter, NATO on both sides and the maple syrup heist."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_r=_load('rus_usa','rus_usa/scenes.py');tundra=_r.tundra;snow=_r.snow
NAT.update(thf=('kwk',0))
def can(loc,rz=0,mood='smirk',k=1.): return nat('can',loc,rz,mood,k)
am=_load('usa_mexico','usa_mexico/scenes.py').am     # neutral figure with cap: the old plans have nothing to do with anyone in office today
def usa_(loc,rz=0,mood='smirk',k=1.): return am(loc,rz,mood,1.03*k)
def thief(loc,rz=0,mood='grin',k=1.):
    c=nat('thf',loc,rz,mood,k);bk=mat('msk',(.015,.015,.02),.8);sph((0,.05,.62),(.41,.40,.29),bk,c.head);tor((0,.04,.58),.375,.045,bk,c.head)
    [tor((d*.135,-.335,.37),.115,.030,bk,c.head,(pi/2,0,0)) for d in(-1,1)];return c
CAR=lambda:mat('car',(1,.20,.16),.4,emit=2.3);UST=lambda:mat('ust',(.35,.62,1),.4,emit=2.3)
A_=dict(n='United States of America',t='USA',h=.58,flag=('us',{'panel':1}),f=usa_,at=(-90,38.5),view=(-97,42.0,12.8,.80,-.04),num=(-97,22.5),col=UST,pc='b',tk=(.30,.27,.17),k=1.45,win=6.2)
B_=dict(n='Canada',t='CANADA',h=.46,flag=('ca',{'panel':8}),f=can,at=(-109,54),view=(-97,58.5,14.5,.86,.06),num=(-80,60.0),col=CAR,pc='r',tk=(.24,.27,.20),k=1.75,win=6.4)
PK=((-113,44,.6),(-110,41,.6),(-107,38.5,.65),(-119,37.5,.55),(-117,51.5,.7),(-121,55,.8),(-126,59,.8),(-133,63,.7))
D=Duel(A_,B_,(-170,-50,8,80),.30,50.,PK)
# ================================================================ HOOK
def folder(p,s,big_=True):
    e=emp((0,0,0),p);box((0,.02,0),(.92,.03,.66),mat('fld',(.62,.42,.16),.85,noise=10),e,bev=.02);box((-.25,.03,.36),(.34,.02,.10),mat('fld',(.62,.42,.16),.85),e,bev=.02);text('TOP SECRET',(0,-.005,.10),.125,RED(),e,ext=.003);text(s,(0,-.005,-.13),.088,BLK(),e,ext=.002);return e
def plan_(who,s,T,rz):
    room((.07,.06,.05));box((0,.42,.42),(2.1,.72,.84),OAK(),None,bev=.04);c=who((0,1.05,.34),0,'smirk',1.02);f=folder(None,s);cyl((-.82,.55,.86),.13,.04,BLK(),None);cap((-.82,.55,.86),(-.74,.55,1.35),.018,GOLD(),None);cyl((-.66,.50,1.40),.17,.17,mat('lmg',(.02,.22,.10),.4,emit=.5),None,r2=.09,bev=.01);light((-.66,.44,1.28),(0,.4,.9),75,.12,(1,.72,.38));light((-1.6,-2.6,3.2),(0,.9,1.5),230,.5,(1,.82,.6));light((2.2,-1.4,2.8),(0,.9,1.5),190,.5,(.45,.6,1));H=hud(*T,y=.92)
    def u(p,t):
        o=ease((t-.10)/.25);f.location=(.02,.18,mix(.6,1.16,o)+.012*sin(t*6));f.rotation_euler=(-.12,.05*sin(t*3),0);c.pose(la=(1.05,-.35),ra=(1.05,-.35),le=.9,re=.9,brow=-.45,lid=.30,look=(.95*sin(t*3.6),0),head=(0,0,.12*sin(t*1.8)));c.idle(1.);c.mouth('smirk' if t%1.<.6 else 'grin');titles(H,t);camh(mix((rz*1.1,-1.5,1.05),(0,-2.35,1.55),ease(t/1.3)),(0,.6,mix(1.5,1.72,ease(t/1.3))),27,t,.008+.05*math.exp(-abs(t-1.5)*8))
    return u
def a_plan(): return plan_(usa_,'PLAN: INVADE CANADA',(('A SECRET PLAN...',.31,WE(2.),.72,1.48),('INVADE CANADA?!',.285,CAR(),1.52,2.18),('FOR REAL!!',.44,Y_(2.4),2.22,99)),1)
def a_too(): return plan_(can,'PLAN: INVADE USA',(('AND CANADA?',.36,CAR(),.12,.66),('HAD ONE TOO!!',.36,Y_(2.4),.72,99)),-1)
def a_what():
    ring_();a=usa_((-.52,.5,0),.5,'open',.98);b=can((.52,.5,0),-.5,'open',.98);F=[folder(None,'PLAN: INVADE '+s) for s in('CANADA','USA')];[setattr(f,'scale',(.62,)*3) for f in F];H=hud(('BRO, WHAT?!',.42,RG(),.05,99),y=.92)
    def u(p,t):
        for i,(c,d) in enumerate(((a,1),(b,-1))): c.pose(la=(1.15,-.25),ra=(1.15,-.25),le=.8,re=.8,brow=.9,look=(d*.95,-.1));c.root.location.x=-d*(.52+.10*ease((t-.35)/.15));c.idle(1.);c.mouth('open');F[i].location=(-d*.44,.04,.98);F[i].rotation_euler=(-.1,.03*sin(t*8+i),d*.18)
        titles(H,t);camh(mix((1.1,-1.8,1.2),(0,-2.75,1.62),ease(t/.8)),(0,.5,1.60),27,t,.008+.05*math.exp(-abs(t-.38)*9))
    return u
def b_vs(): return D.vs(.05,.95,.62)
def b_who(): return D.who()
def b_pals():
    room((.09,.10,.22));a=usa_((-.40,.7,0),.2,'grin',.95);b=can((.42,.7,0),-.2,'grin',.95);key3((0,.7,1.4),1.25);H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.84),('BEST FRIENDS!',.33,Y_(2.3),.90,1.72),('MOST OF THE TIME...',.25,RG(),1.78,99),y=.90)
    def u(p,t):
        o=t>1.75
        for c,d in((a,1),(b,-1)): (c.pose(**{('ra' if d>0 else 'la'):(1.5,-.55),('la' if d>0 else 'ra'):(2.2,.5+.3*sin(t*11))},le=.3,re=.3,brow=.4,look=(d*.5,0)) if not o else c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.7,lid=.42,look=(d*.98,0)));c.idle(1.);c.mouth('grin' if not o else 'flat')
        titles(H,t);k=sm(1.65,1.95,t);camh(mix(mix((-1.0,-1.8,1.4),(0,-2.75,1.75),ease(t/1.2)),(0,-2.15,1.72),k),(0,.6,mix(1.72,1.62,k)),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.35),[dict(i=0,t=0,tt=[('USA',.58,UST(),1.42,4.15)],kind='pawn',n=52,d=1.05,ps=1.35,ts=.9,dt=.028,vals=['200,000','600,000','1,000,000','1.3 MILLION'],tv=2.40,ns=.95,ne=4.3),dict(i=1,t=4.22,tt=[('CANADA',.46,CAR(),4.25,5.06),('ONLY 70,000?!',.34,Y_(2.4),5.10,99)],kind='pawn',n=3,d=2.2,ps=2.0,ts=4.75,dt=.22,tv=5.10)])
def c_stad():
    W_((.03,.04,.10),.8,(.10,.12,.24));box((0,3,-.06),(30,24,.1),mat('ast',(.05,.055,.06),.9),None,bev=0);g=mat('trf',(.06,.30,.07),.9,noise=9);sph((0,1.6,.02),(1.02,.80,.03),g);ln=WE(.7);tor((0,1.6,.055),.25,.012,ln,None);cn=mat('std',(.42,.44,.50),.8);A=[]
    for j in range(4):
        n=22+3*j
        for i in range(n): a=6.283*(i+.5*(j%2))/n;x,y=(1.25+.24*j)*cos(a),(1.0+.24*j)*sin(a);z=.12+.17*j;box((x,1.6+y,z/2),(.30,.24,z),cn,None,bev=0,rot=(0,0,a));A.append((pawn('r',(x,1.6+y,z),.50),i+j,z)) if (i*7+j*3)%9>1 else None
    for x,y in((-2.1,3.1),(2.1,3.1)): cap((x,y,0),(x,y,2.1),.03,STEEL(),None);box((x,y,2.2),(.5,.08,.28),WE(5.),None,bev=.02)
    c=can((0,1.55,.05),0,'open',.62);light((-3,-3,5.5),(0,1.6,.3),720,.8,(1,.95,.85));light((3,3.5,4),(0,1.6,.4),420,.7,(.7,.82,1));H=hud(('ONE STADIUM!!',.36,Y_(2.4),.12,99),y=.88)
    def u(p,t):
        [setattr(o,'location',(o.location.x,o.location.y,z+.10*max(0,sin(t*9-i*.45)))) for o,i,z in A];c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.8,look=(.8*sin(t*5),0));c.idle(1.);titles(H,t);camh(mix((.7,-1.2,2.0),(0,-2.7,2.95),ease(t/1.2)),(0,1.45,mix(.65,.78,ease(t/1.2))),27,t,.008)
    return u
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.20),[dict(i=0,t=0,tt=[('USA',.58,UST(),1.25,1.90),('THOUSANDS!!',.38,WE(2.),1.94,2.52)],kind='tank',n=30,d=1.45,k=2.1,ts=.6,dt=.05),dict(i=1,t=2.60,tt=[('CANADA',.46,CAR(),2.62,3.32),('74.',.75,Y_(2.4),3.36,99)],kind='tank',n=2,d=3.4,k=2.6,ts=3.0,dt=.3,tv=3.36)])
def d_park():
    W_((.30,.42,.58),1.,(.70,.76,.80));clouds(16,9,5,(.95,.95,.97));box((0,4,-.06),(30,26,.1),mat('asp',(.07,.075,.08),.95,noise=8),None,bev=0);ln=WE(.5);[box((x,2.6,.0),(.045,1.7,.012),ln,None,bev=0) for x in(-1.95,-.65,.65,1.95)];[box((x,5.3,.0),(.045,1.7,.012),ln,None,bev=0) for x in(-2.6,-1.3,0,1.3,2.6)];T_=[]
    for i,(x,y) in enumerate(((-1.3,2.7),(0,2.7),(1.3,2.7),(-1.95,5.4),(-.65,5.4),(.65,5.4),(1.95,5.4))): e=emp((x,y,0));tank2(e,mat('tkc',(.24,.27,.20),.6),.34,1);T_.append((e,i))
    sg=emp((1.02,1.2,0));cap((0,0,0),(0,0,1.7),.03,STEEL(),sg);box((0,-.04,1.85),(.52,.05,.60),mat('psg',(.03,.20,.75),.5,emit=.2),sg,bev=.03);text('P',(0,-.075,1.85),.42,WE(1.2),sg,ext=.004);c=can((-.35,.75,0),0,'flat',.92);ky=emp((0,0,0));tor((0,0,.05),.05,.013,GOLD(),ky,(pi/2,0,0));cap((0,0,0),(0,0,-.13),.012,GOLD(),ky);light((-3,-3.5,5),(0,1.5,1),700,.8,(1,.94,.8));light((3,-2,3),(0,1,1),240,.8,(.7,.8,1));H=hud(('A PARKING LOT!!',.31,RDK(),.10,99),y=.90)
    def u(p,t): c.pose(la=(.4,.1),ra=(1.7,.75+.2*sin(t*13)),le=.4,re=.8,brow=.2,lid=.25,look=(.3,0));c.idle(1.);c.mouth('smirk');ky.location=(-.86,.62,1.62+.02*sin(t*13));ky.rotation_euler=(0,.5*sin(t*13),0);titles(H,t);camh(mix((-1.1,-1.2,1.1),(.1,-2.8,1.85),ease(t/1.)),(0,1.1,1.25),27,t,.008)
    return u
def e_sea():
    M=D.map();a=usa_(M.P(-98,40,M.top),0,'grin',1.5);lean(a);S_=[];Q=((-128,46.0),(-129.5,40.5),(-126,35.0),(-121,29.5),(-116,24.0),(-91.0,25.5),(-76,27.0),(-73.5,32.0),(-68,36.0),(-63.5,39.5),(-84.5,21.0))
    for i,(lo,la) in enumerate(Q): e=carrier(None,.25,(.50,.55,.62),i%3==0,False);S_.append((e,M.P(lo,la,-.02),1.95+.075*i,(-1.25 if lo<-110 else 1.05 if lo>-80 else .2)))
    bt=boat_(None,1.15);b=can((0,.05,.12),0,'smirk',.95);b.root.parent=bt;B0=M.P(-85.5,58.6,.0);Dr=sweat(b);N=num(tuple(M.P(-98,21.0,.62)),['1','4','8','11'],1.5,WE(1.9),2.05,end=4.2);H=hud(('ROUND 3: THE SEA',.255,Y_(2.3),.05,1.38),('USA',.58,UST(),1.44,2.75),('GIANT CARRIERS!',.30,WE(2.),2.80,4.16),('CANADA HAS...',.32,CAR(),4.30,5.12),('ZERO!!',.62,RG(),5.18,5.74),('3 : 0 OUCH!',.42,Y_(2.4),5.80,99))
    va=(M.P(-97,45.5,.2),15.0,.86,0);vb=(M.P(-85.5,58.6,1.05),5.2,.46,.12)
    def u(p,t):
        for i,(e,v,d,rz) in enumerate(S_): k=ease((t-d)/.35);e.location=v+Vector((0,0,-.5+.5*k+.02*sin(t*3+i)));e.rotation_euler=(.2*(1-k),0,rz);hid(e,t<d)
        (yes(a) if 1.9<t<4.1 else cross_(a));a.idle(1.);a.mouth('open' if 1.9<t<4.1 else 'smirk');o=t>5.15;bt.location=B0+Vector((0,0,.05+.05*sin(t*5)));bt.rotation_euler=(.05*sin(t*4),.07*sin(t*5),-.25);(b.pose(la=(1.0+.5*sin(t*9),-.2),ra=(1.0+.5*sin(t*9),-.2),le=.7,re=.7,brow=.1) if not o else b.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(0,.2)));b.idle(1.);b.mouth('smirk' if not o else 'open');drip(Dr,t if o else -9);N(t);titles(H,t)
        v=(va[0],va[1]*(1.30-.30*ease(t/1.2)),va[2],va[3]);v=fly(v,vb,(t-4.05)/.55,3.) if t>4.05 else v;v=(v[0],v[1]*(1-.10*sm(5.1,5.25,t)),v[2],v[3]);look(*v,t=t,amt=.008+.05*math.exp(-abs(t-5.2)*8))
    return u
# ================================================================ STRATEGY
BORD=[(-123.2,49.),(-120,49),(-116.5,49),(-113,49),(-109.5,49),(-106,49),(-102.5,49),(-99,49),(-95.2,49.),(-92.5,48.4),(-89.6,48.),(-87,47.6),(-84.6,46.6),(-83.,45.4),(-82.4,43.2),(-80.6,42.4),(-79.,43.4),(-76.4,44.1),(-74.6,45.),(-71.5,45.1),(-70.2,46.4),(-68.2,47.3),(-67.7,45.8)]
def g_border():
    M=D.map();a=usa_(M.P(-92,33.5,M.top),0,'smirk',1.15);b=can(M.P(-112,54,M.top),0,'grin',1.4);[lean(c) for c in(a,b)];gm_=mat('brg',(1,.75,.08),.4,emit=3.2);P=[M.P(x,y,M.top+.10) for x,y in BORD];L=[0]
    for u0,u1 in zip(P,P[1:]): L.append(L[-1]+(u1-u0).length)
    n=60;DS=[]
    for i in range(n):
        s=(i+.5)/n*L[-1];j=max(k for k in range(len(L)) if L[k]<=s);j=min(j,len(P)-2);q=P[j].lerp(P[j+1],(s-L[j])/(L[j+1]-L[j]));e_=emp(q);sph((0,0,0),(.075,)*3,gm_,e_,seg=10);DS.append((e_,i/n))
    G_=[(pawn('b',(0,0,-9),1.25),j) for j in range(2)];Dr=sweat(a);N=num(tuple(M.P(-97,22,.62)),['1,000','3,000','6,000','ALMOST 9,000 KM'],.78,WE(1.9),3.25);H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.40),('LONGEST BORDER',.29,BLK(),1.48,2.52),('IN THE WORLD!!',.32,Y_(2.4),2.56,4.55),('GOOD LUCK, BRO!',.31,RG(),4.62,99));v0=(M.P(-122,47.5,.3),6.6,.78,-.22);v1=(M.P(-72,45.5,.3),7.4,.78,.16);v2=(M.P(-96,43.5,.2),14.8,.84,0)
    def u(p,t):
        k=sm(1.4,3.1,t)
        for o,x in DS: o.scale=((1+.35*max(0,sin(t*7-x*30)) if x<=k else .001),)*3
        o=t>4.55;(a.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.95*sin(t*7),0)) if o else cross_(a));a.idle(1.);a.mouth('open' if o else 'smirk');drip(Dr,t if o else -9);(b.pose(la=(.4,.1),ra=(2.3,.6+.35*sin(t*11)),le=.3,re=.3,brow=.4) if o else cross_(b));b.idle(1.);b.mouth('grin')
        for q,j in G_: q.location=M.P(-99+9*sin(t*2.2+j*3),47.2,M.top+.10*abs(sin(t*14+j)))
        N(t);hid(b.root,t<2.95);titles(H,t);v=(v0[0].lerp(v1[0],k),mix(v0[1],v1[1],k),mix(v0[2],v1[2],k),mix(v0[3],v1[3],k));v=fly(v,v2,(t-2.95)/.55,1.) if t>2.95 else v;look(*v,t=t,amt=.008)
    return u
def g_cold():
    tundra();S_=snow(130,4);a=usa_((0,.6,0),0,'open',1.0);bv=can((.98,1.7,0),-.4,'grin',.80);ph=emp((0,0,0));box((0,0,0),(.30,.045,.54),BLK(),ph,bev=.04);sc=box((0,-.026,0),(.25,.01,.46),mat('scr',(.25,.75,1),.3,emit=2.2),ph,bev=.02);bt=box((0,-.036,.0),(.15,.01,.08),RG(),ph,bev=.008);ic=mat('icb',(.62,.86,1),.08,alpha=.45);[lathe([(0,-.16),(.028,0)],ic,ph,8).__setattr__('location',(-.10+.07*i,-.02,-.27)) for i in range(4)];H=hud(('WINTER...',.42,NV2(),.12,1.08),('MINUS 40!!',.42,RDK(),1.14,2.12),('MY PHONE DIED!',.32,NV2(),2.18,99),y=.92)
    def u(p,t):
        S_(t,2.6);d=t>2.15;a.root.location=(.020*sin(t*54),.6,0);(a.pose(la=(1.25,-.38),ra=(1.25,-.38),le=1.6,re=1.6,brow=.8,look=(.6*sin(t*6),0)) if not d else a.pose(la=(1.2,-.38),ra=(1.35,-.18),le=1.6,re=1.35,brow=.9,look=(-.3,-.6)));a.idle(1.);a.mouth('grin' if sin(t*36)>0 and not d else ('open' if d else 'flat'));ph.location=(-.24,.06,1.22) if d else (0,0,-9);ph.rotation_euler=(-.15,.05*sin(t*40),.12);sc.scale=(1 if t<2.45 else .001,)*3;bt.scale=(1 if t>2.45 and sin(t*16)>-.2 else .001,)*3
        bv.pose(la=(.4,.1),ra=(2.3,.6+.35*sin(t*11)),le=.3,re=.3,brow=.4);bv.idle(1.);bv.mouth('grin');titles(H,t);k=sm(2.05,2.25,t);camh(mix(mix((-1.0,-1.7,1.0),(.0,-2.7,1.6),ease(t/1.3)),(-.1,-2.0,1.55),k),(0,.6,mix(1.62,1.52,k)),27,t,.008+.05*math.exp(-abs(t-1.2)*9))
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Italy','Spain','Portugal','Belgium','Netherlands','Luxembourg','Denmark','Norway','Sweden','Finland','Estonia','Latvia','Lithuania','Poland','Czechia','Slovakia','Hungary','Slovenia','Croatia','Albania','North Macedonia','Montenegro','Greece','Bulgaria','Romania','Germany','Turkey','Iceland')
D2=Duel(A_,B_,(-150,45,24,80),.30,50.,())
def h_call():
    M=D2.map(NATO_);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(NATO_): R=[M._r(r) for r in ga[n] if max(p[1] for p in r)>25 and max(p[0] for p in r)>-150 and max(p[0] for p in r)<60 and min(p[1] for p in r)<74];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.13,nb,None,wl,.014),1.55+.022*i))
    a=usa_(M.P(-98,37,M.top),0,'grin',1.75);b=can(M.P(-104,54,M.top),0,'open',1.8);HA=[handset(c) for c in(a,b)];[lean(c,-.24) for c in(a,b)];Dr=sweat(a);H=hud(('THE PARTNERS!',.29,Y_(2.3),.08,.92),('CANADA CALLS...',.27,CAR(),.98,1.54),('NATO!',.58,WE(2.),1.60,2.08),('AMERICA PICKS UP',.255,UST(),2.36,3.90),('WHO DEFENDS WHO?',.25,WE(2.),3.96,5.32),('AWKWARD!!',.46,RG(),5.40,99))
    va=(M.P(-104,55.5,1.35),9.6,.62,.10);vb=(M.P(8,51,.2),10.5,.84,0);vc=(M.P(-98,38.5,1.35),8.0,.54,-.12);vd=(M.P(-97,47,1.5),13.0,.60,0)
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        o=t>5.35;b.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if t<3.9 else .9,look=(0,-.5) if o else (0,0));b.idle(1.);b.mouth('open' if (t<2.2 and sin(t*15)>0) or o else 'flat' if t>3.9 else 'grin')
        hid(a.root,t<1.7);hid(HA[0],t<2.2);hid(b.root,2.0<t<3.85);a.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(.6*sin(t*3),.0)) if not o else a.pose(la=(1.45,.9),ra=(2.05,-.30),le=.5,re=1.95,brow=.9,look=(0,.7));a.idle(1.);a.mouth('smirk' if t<2.4 or (t<3.9 and sin(t*15)<0) else 'open');drip(Dr,t if o else -9);titles(H,t)
        v=(va[0],va[1]*(1.25-.25*ease(t/.9)),va[2],va[3]);v=fly(v,vb,(t-1.32)/.36,3.) if t>1.32 else v;v=fly(vb,vc,(t-2.08)/.40,3.) if t>2.08 else v;v=fly(vc,vd,(t-3.80)/.40,.5) if t>3.80 else v;look(*v,t=t,amt=.007+.04*math.exp(-abs(t-5.4)*8))
    return u
# ================================================================ PLOT TWIST: the maple syrup heist
def leaf(p,s,m,loc):
    L=[(0,-1.),(.18,-.66),(.42,-.78),(.32,-.22),(.62,-.52),(.68,-.36),(1.,-.42),(.88,-.10),(1.,0),(.52,.36),(.58,.56),(.06,.48),(.06,1.)];L=L+[(-a,b) for a,b in L[::-1]];n=len(L);me=bpy.data.meshes.new('lf');me.from_pydata([(x*s,0,-y*s) for x,y in L],[],[tuple(range(n))]);me.materials.append(m);o=bpy.data.objects.new('lf',me);lib.S.collection.objects.link(o);o.parent=p;o.location=loc;return o
def barrel(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;m=mat('brl',(.70,.72,.76),.35,.5);cyl((0,0,.40),.30,.80,m,e,bev=.03);[tor((0,0,z),.302,.018,m,e) for z in(.10,.40,.70)];sph((0,0,.80),(.26,.26,.03),mat('syr',(.50,.17,.015),.08),e);leaf(e,.15,RED(),(0,-.315,.55));return e
def i_store():
    W_((.05,.04,.03),.7,(.18,.13,.08));floor((.16,.12,.09),.4);box((0,7.2,2.4),(14,.2,6),mat('whw',(.24,.19,.14),.9,noise=4),None,bev=0);B=[]
    for i in range(6):
        for j in range(4):
            for z in range(1+(j>0)+(j>1)): x=-1.9+.76*i;(abs(x)<.5 and j==0) or B.append(barrel((x,2.0+.85*j,.82*z)))
    c=can((0,.75,0),0,'grin',1.0);jr=emp((0,0,0));cyl((0,0,.15),.12,.30,mat('syj',(.62,.24,.02),.05,emit=.25),jr,bev=.03);cyl((0,0,.33),.08,.06,RED(),jr);leaf(jr,.07,RED(),(0,-.125,.15));light((-2,-2.6,3.8),(0,1.2,1.2),560,.5,(1,.86,.62));light((2.4,-1.6,3),(0,1,1.2),260,.6,(.65,.78,1));light((0,4,4.4),(0,3,1),420,1.,(1,.8,.5));H=hud(('PLOT TWIST...',.33,WE(2.),.08,1.10),('A SECRET WEAPON?',.27,CAR(),1.16,2.92),('MAPLE SYRUP!!',.36,Y_(2.4),3.70,5.0),('A GIANT RESERVE!',.27,WE(2.),5.04,99),y=.92)
    def u(p,t):
        o=t>2.95;(c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.35,look=(.9*sin(t*3),0)) if not o else c.pose(la=(.6,.7),ra=(2.5,.28),le=.4,re=.2,brow=.3));c.idle(1.);c.mouth('smirk' if not o else 'open' if t<4.6 else 'grin');c.root.location.z=.07*abs(sin(t*9))*o;jr.location=(-.36,.62,2.08+.07*abs(sin(t*9))) if o else (0,0,-9)
        titles(H,t);k=sm(2.9,3.6,t);camh(mix(mix((.7,-1.0,1.7),(.1,-1.7,1.65),ease(t/1.8)),(0,-3.6,2.35),k),mix((0,.7,1.72),(0,1.4,1.75),k),27,t,.007+.05*math.exp(-abs(t-3.7)*7))
    return u
def i_heist():
    W_((.012,.016,.04),.6,(.06,.06,.12));floor((.10,.09,.10),.25);box((0,4.6,2.4),(14,.2,6),mat('whn',(.10,.10,.14),.9,noise=4),None,bev=0);[barrel((x,3.7,z)) for x in(-1.5,-.75,.75,1.5) for z in(0,.82)];TH=[(thief((0,1.0+.55*i,0),0,'grin',.92),barrel((0,0,0),.82),i) for i in range(3)];sy=mat('syr',(.50,.17,.015),.08);PD=[(lambda e_:(sph((0,0,0),(rx,ry,.018),sy,e_),e_)[1])(emp((x,y,.005))) for x,y,rx,ry in((0,.7,.85,.42),(.55,.5,.4,.22),(-.6,.85,.36,.22))];ST=[(lambda e_:(cap((0,0,0),(0,0,.30),.018,sy,e_),e_)[1])(emp((0,0,-9))) for _ in range(6)];s=light((0,-1.6,4.8),(0,.9,.8),900,.18,(1,.95,.8),'SPOT',.5);light((-2.4,-2.6,3.4),(0,1,1.2),190,.5,(.5,.62,1));light((2.6,-1.6,2.6),(0,1,1.2),150,.5,(1,.7,.45));rd=light((-2.2,.4,2.8),(0,1,1),1,.4,(1,.05,.03));bl=light((2.2,.4,2.8),(0,1,1),1,.4,(.05,.15,1))
    H=hud(('THIEVES?!',.42,WE(2.),.12,.58),('3,000 TONS STOLEN!!',.245,RG(),.64,2.28),('STICKY CRIME!!',.35,Y_(2.4),2.36,99),y=.92)
    def u(p,t):
        o=t>2.3;[setattr(q,'scale',(pops(t,2.25+.03*i,8) if o else .001,)*3) for i,q in enumerate(PD)]
        for c,b,i in TH:
            x=mix(-2.0,2.1,min(1,max(0,(t-.0+.42*(2-i)-.55)/2.2)))
            if o: x=(0,-.66,.70)[i]
            y=.75+.42*i;w=t*15+i;c.root.location=(x,y,.08*abs(sin(w)) if not o else 0);c.root.rotation_euler=(0,0,1.0 if not o else 0);b.location=(x+.52,y-.18,.24) if not o else (x+(.52,-.50,.56)[i],y+.75,0);b.rotation_euler=(pi/2,t*7,0) if not o else (0,0,0)
            if not o: b.location=(x+.60,y-.02,.26);b.rotation_euler=(pi/2,0,0);b.rotation_euler=(pi/2,t*6,0);c.pose(la=(1.5,.0),ra=(1.5,.0),le=.3,re=.3,brow=-.4,lean=.12,look=(.5,0))
            else: c.pose(la=(1.45+.3*sin(t*13+i),.9),ra=(1.45-.3*sin(t*13+i),.9),le=.5,re=.5,brow=.9,look=(.9*sin(t*7+i),0),lean=.07*sin(t*9+i))
            c.idle(1.);c.mouth('grin' if not o else 'open')
        for i,q in enumerate(ST): q.location=((0,-.66,.70)[i%3]+(-.12 if i<3 else .12),.70+.42*(i%3),0) if o else (0,0,-9);q.rotation_euler=(.0,.35*sin(t*9+i),0)
        f=sin(t*16)>0;rd.data.energy=420 if o and f else 0;bl.data.energy=420 if o and not f else 0;titles(H,t);camh(mix(mix((-.9,-1.9,.9),(.1,-2.8,1.5),ease(t/1.4)),(0,-2.75,1.75),sm(2.2,2.4,t)),(0,.9,mix(1.0,1.42,sm(2.2,2.4,t)+.4*ease(t/1.4)*(1-sm(2.2,2.4,t)))),27,t,.010+.05*math.exp(-abs(t-2.36)*8))
    return u
# ================================================================ SERIOUS PART
def j_sky():
    W_((.012,.022,.07),.9,(.10,.13,.24));r=random.Random(7);st=WE(5.);[sph((r.uniform(-6,6),9.5,r.uniform(2.4,8.5)),(r.uniform(.010,.026),)*3,st,None,seg=6) for _ in range(110)];sph((0,9,-5.2),(9,3,6),mat('hll',(.025,.045,.075),.95),None);box((0,3,-.06),(30,14,.1),mat('snn',(.30,.38,.52),.9,noise=5),None,bev=0);a=usa_((-.42,.8,0),.12,'flat',.95);b=can((.42,.8,0),-.12,'flat',.95);J=[jet(None,.19) for _ in(0,1)];light((-2.2,-2.6,3.4),(0,.8,1.2),250,.7,(.75,.85,1));light((2.4,-1.8,2.8),(0,.8,1.2),170,.7,(1,.8,.6));H=hud(('THE SAME SKY',.30,WE(1.7),1.30,2.70),('NOBODY NEEDS THIS WAR',.20,WE(1.7),2.78,99),y=.92)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(.35,.06),('la' if d>0 else 'ra'):(mix(.3,2.15,sm(.5,1.,t)),.75)},le=.2,re=1.2 if 0 else .2,brow=.35,head=(-.16,0,0),look=(d*.2,.75));c.idle(1.);c.mouth('smirk')
        for i,q in enumerate(J): f=(t-.3)/3.4;q.location=(-2.4+4.8*f-.5*i,5.2,3.85+.5*f-.22*i);q.rotation_euler=(.15,.0,-pi/2+.0)
        titles(H,t);camh(mix((-.5,-2.7,1.15),(.35,-3.0,1.25),ease(p)),(0,.8,1.80),27,t,.003)
    return u
def m_end(): return D.end(.70,1.60,2.42,3.98)
CUTS=[(0,a_plan,'cut'),(3.13,a_too,'cut'),(4.74,a_what,'cut'),(6.42,b_vs,'whip'),(8.98,b_who,'cut'),(10.34,b_pals,'cut'),(13.60,c_sold,'whip'),(20.00,c_stad,'cut'),(21.22,d_tank,'whip'),(25.44,d_park,'cut'),(26.74,e_sea,'whip'),(33.88,g_border,'whip'),(39.70,g_cold,'cut'),(43.36,h_call,'whip'),(49.80,i_store,'cut'),(55.04,i_heist,'cut'),(58.72,j_sky,'black'),(62.66,m_end,'whip')]
END=68.0
