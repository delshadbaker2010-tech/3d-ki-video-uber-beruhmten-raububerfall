"""Vietnam vs. Thailand, a friendly debate on the 3D flag map: the Thai carrier without jets, the football finals, soldiers, jets, 77 million motorbikes, six submarines, the 168-letter name of Bangkok, ASEAN, and the Vietnamese refugees of 1946 who crossed the Mekong and were let into Thailand. The refugee part is quiet. Generic figures; nothing about royals, nothing about the neighbours."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;_g=_load('gbr_ger','gbr_ger/scenes.py');puffs=_g.puffs;puff=_g.puff;_w=_load('us_world','us_world/scenes.py');carrier=_w.carrier;phone=_w.phone;car_=_load('tur_ger','tur_ger/scenes.py').car_;_a=_load('arg_eng','arg_eng/scenes.py');ball_=_a.ball_;stad=_a.stad;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
NAT.update(vnf=('ryr',0),thf=('bwr',0),v_f=('ggg',0),v_m=('bbb',0),v_k=('yyy',0),t_m=('rrr',0),g_1=('ryr',0),g_2=('bwr',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);VNT=lambda:mat('vnt',(1,.80,.10),.4,emit=2.2);THT=lambda:mat('tht',(.45,.62,1),.4,emit=2.4);HRC=lambda:mat('jph',(.018,.016,.022),.45)
def cone(H,k=1.): cyl((0,.0,.70),.60*k,.36*k,mat('nla',(.78,.62,.34),.9,noise=30),H,r2=.02,v=36)
def vnm(loc,rz=0,mood='smirk',k=1.):
    """Vietnam: red and yellow jumper with a star, conical palm leaf hat"""
    c=nat('vnf',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,HRC());cone(H);star((0,-.262,1.0),.09,mat('sty',(1,.72,.05),.5,emit=.4),c.body);return c
def tha(loc,rz=0,mood='smirk',k=1.):
    """Thailand: blue, white and red jumper, the headband of a Muay Thai fighter"""
    c=nat('thf',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,HRC());sph((0,.0,.62),(.35,.34,.18),HRC(),H,seg=28);m=mat('mgk',(.80,.05,.06),.6);y=mat('mgy',(1,.70,.08),.5);tor((0,0,.56),.385,.045,m,H);[sph((.385*cos(a),.385*sin(a),.56),(.052,)*3,y,H,seg=10) for a in[i*pi/6 for i in range(12)]];cap((-.10,.40,.56),(-.16,.52,.20),.028,m,H);cap((.10,.40,.56),(.16,.52,.20),.028,y,H);return c
A_=dict(n='Vietnam',t='VIETNAM',h=.40,flag=('vn',{'panel':1}),f=vnm,at=(108.0,13.7),view=(108.3,14.6,8.0,.80,.05),num=(113.4,17.6),col=VNT,pc='r',tk=(.24,.28,.14),k=.72,win=3.2)
B_=dict(n='Thailand',t='THAILAND',h=.37,flag=('th',{'panel':1}),f=tha,at=(101.2,16.2),view=(100.8,13.6,7.6,.80,-.05),num=(95.9,18.4),col=THT,pc='b',tk=(.20,.24,.26),k=.74,win=3.2)
D=Duel(A_,B_,(89,121,3,27),.38,15.,())
# ================================================================ HOOK: the carrier without jets
def deck(z=.0):
    """the flight deck seen from above the bow"""
    dk=mat('dkk',(.14,.15,.17),.85,noise=8);box((0,3.0,z-.15),(3.6,11,.3),dk,None,bev=.05);[box((0,-1.6+1.1*i,z+.006),(.07,.55,.01),WHT(),None,bev=0) for i in range(8)];[box((d*1.62,3.0,z+.006),(.05,10.6,.01),mat('ylw',(1,.72,.05),.6,emit=.3),None,bev=0) for d in(-1,1)];m=mat('isl',(.36,.40,.45),.6);box((1.45,5.2,z+.9),(.75,1.9,1.8),m,None,bev=.06);box((1.40,5.1,z+2.1),(.60,1.3,.7),m,None,bev=.05);box((1.35,4.44,z+2.15),(.50,.03,.26),mat('iwn',(.03,.06,.10),.1),None,bev=0);cap((1.45,5.2,z+2.4),(1.45,5.2,z+3.4),.05,m,None);tor((1.45,5.2,z+3.1),.20,.03,m,None)
def a_ship():
    daysky((.26,.56,.92));s=Sea(cy=12,w=46,d=40,amp=.07,col=(.02,.24,.34));e=carrier(None,.62,jets=False);c=tha((0,0,0),0,'grin',.62);c.root.parent=e;c.root.location=(1.1,-.05,.64);c.root.scale=(1.05,)*3;light((-3,-4,6),(0,2,1),700,.8,(1,.94,.82));Q=[text('?',(0,0,-9),.34,RDK(),None,ext=.03) for _ in range(3)];H=hud(('AN AIRCRAFT CARRIER',.215,INK(),.05,2.20),('ZERO JETS?!',.38,RDK(),2.26,99),y=1.0)
    def u(p,t):
        s.set(t);o=t>2.3;e.location=(.15,2.9,.02+.03*sin(t*2));e.rotation_euler=(.02*sin(t*1.7),0,mix(-2.5,-2.15,ease(t/3.5)));c.root.rotation_euler=(0,0,-e.rotation_euler.z);yes(c) if not o else c.pose(la=(1.1,.75),ra=(1.1,.75),le=1.2,re=1.2,brow=.9,look=(.6*sin(t*6),-.3));c.idle(1.);c.mouth('open' if not o else 'flat')
        for i,q in enumerate(Q): q.location=((-.62,.05,.70)[i],2.1,1.95+.12*i%2*.1+.05*sin(t*5+i));q.scale=(pops(t,2.55+.13*i,8)+.001,)*3
        titles(H,t);camh(mix((-1.4,-2.6,.9),(0,-3.0,2.3),ease(t/1.4)),(0,2.2,mix(1.35,1.30,ease(t/1.4))),30,t,.010+.05*math.exp(-abs(t-2.3)*9))
    return u
def a_park():
    daysky((.26,.56,.92));box((0,20,-1.2),(80,60,.1),mat('sea2',(.02,.22,.32),.2,noise=5),None,bev=0);deck(0);CR=[]
    for i,(x,y,q) in enumerate(((-1.10,2.1,(.62,.05,.05)),(-1.10,3.9,(.85,.62,.08)),(.10,3.9,(.10,.30,.62)),(-1.10,5.9,(.10,.42,.20)),(.10,5.9,(.75,.75,.78)))): e=car_(None,.60,q,False);CR.append((e,x,y,.15+.16*i))
    for y in(1.2,3.0,4.9,6.8): [box((x,y,.008),(1.0,.05,.01),WHT(),None,bev=0) for x in(-1.1,.1)]
    SG=emp((1.05,2.5,0));cap((0,0,0),(0,0,2.0),.04,STEEL(),SG);box((0,-.03,2.05),(.66,.06,.66),mat('psg',(.02,.14,.62),.5,emit=.2),SG,bev=.04);text('P',(0,-.07,1.86),.52,WE(1.6),SG,ext=.01);c=tha((.42,1.15,0),-.15,'grin',.86);tk=emp((0,-.10,-.46),c.arm[0]);box((0,0,0),(.24,.02,.32),mat('tkt',(1,.82,.30),.6),tk,bev=.01);text('$5',(0,-.014,-.05),.13,INK(),tk,ext=.002);light((-3,-4,5),(0,1.5,1),600,.7,(1,.94,.82));H=hud(('BRO...',.44,INK(),.05,.50),('A PARKING LOT!',.30,RDK(),.56,99),y=1.0)
    def u(p,t):
        for e,x,y,d in CR: k=ease((t-d)/.35);e.location=(x,y+(1-k)*6,.02+.12*abs(sin(t*9))*(k<1));hid(e,t<d)
        c.pose(la=(.9,.8),ra=(1.9+.25*sin(t*9),.25),le=.3,re=.5,brow=.5);c.idle(1.);c.mouth('open' if sin(t*15)>0 else 'grin');titles(H,t);camh(mix((-.9,-2.1,1.1),(0,-2.9,1.75),ease(t/1.1)),(0,1.8,mix(1.25,1.35,ease(t/1.1))),28,t,.008)
    return u
def b_vs(): return D.vs(.09,.82,.56)
def b_who(): return D.who()
def b_ball():
    A=stad(True);a=vnm((-.56,.75,0),.25,'grin',.88);b=tha((.56,.75,0),-.25,'grin',.88);sa=shades(a.head,True);sb=shades(b.head,True);B=ball_(.17);SM=[sph((0,0,-9),(.1,)*3,mat('cld',(.93,.94,.96),.95),None,seg=18) for _ in range(14)];ST=[star((0,0,-9),.14,mat('ccs',(1,.75,.05),.4,emit=1.6)) for _ in range(6)];C=Conf(40,3,.9);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.64),('THEY ARE COOL',.31,THT(),.68,1.50),('UNTIL THE FINAL...',.25,WE(2.),1.58,2.96),('TOTAL CHAOS!!!',.33,RG(),3.02,99),y=1.0)
    def u(p,t):
        w=t>1.9;o=t>3.0;[setattr(q,'scale',(1 if not w else .001,)*3) for q in(sa,sb)]
        for c,d in((a,1),(b,-1)):
            if not w: c.pose(**{('ra' if d>0 else 'la'):(1.55,.35),('la' if d>0 else 'ra'):(1.3,-.2),('re' if d>0 else 'le'):.1,('le' if d>0 else 're'):1.3},brow=.2,lid=.2);c.mouth('grin')
            elif not o: c.pose(la=(.5,.15),ra=(.5,.15),le=.4,re=.4,brow=-.85,lid=.25,look=(d*.95,0),lean=.05);c.mouth('flat')
            else: c.pose(la=(2.4+.4*sin(t*15+d),.1),ra=(2.4-.4*sin(t*15+d),.1),le=.6,re=.6,brow=-.7,look=(d*.6,.1));c.mouth('open')
            c.idle(1.);k=sm(3.0,3.25,t);c.root.location=(-d*mix(mix(.50,.60,sm(1.85,2.0,t)),.40,k)+.05*sin(t*17+d)*o,.75,.10*abs(sin(t*12+d))*o)
        g=(t-1.55)/.35;B.location=(0,.35,mix(3.0,.17,min(1,g*g)) if 0<g<1 else .17+.25*abs(sin((t-1.9)*6))*math.exp(-2*max(0,t-1.9))) if 0<g and not o else ((.9*sin(t*7),.2+.4*cos(t*5),1.9+.5*sin(t*11)) if o else (0,0,-9));B.rotation_euler=(t*8,t*5,0)
        for i,q in enumerate(SM): an=i*.45+t*7;q.location=((.66+.14*sin(i*3+t*9))*cos(an),.85+.25*sin(an),.55+.45*sin(an+i)) if o else (0,0,-9);q.scale=(.22+.07*sin(i*2+t*13),)*3
        for i,q in enumerate(ST): an=i*1.05+t*5;q.location=(1.0*cos(an),.2,1.0+.9*sin(an)) if o else (0,0,-9)
        for i,(x,f) in enumerate(A): x.location.z=(x.get('z0') or x.__setitem__('z0',x.location.z) or x['z0'])+.16*abs(sin(t*(12 if o else 5)+f))*(1 if o else .3)
        C(t,3.05) if o else C(0,9);titles(H,t);camh(mix((.7,-2.5,1.1),(0,-2.95,1.55),ease(t/1.3)),(0,.8,1.45),27,t,.007+.035*o)
    return u
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.12),[dict(i=1,t=0,tt=[('THAILAND',.37,THT(),1.16,3.62)],kind='pawn',n=18,d=.42,ps=.68,ts=1.25,dt=.06,vals=['120,000','240,000','360,000'],tv=2.55,ns=.40,ne=3.66),dict(i=0,t=3.74,tt=[('VIETNAM',.40,VNT(),3.74,6.02)],kind='pawn',n=23,d=.34,ps=.68,ts=3.85,dt=.05,vals=['150,000','300,000','450,000'],tv=5.0,ns=.42,ne=6.0)],(6.08,'1 : 0 VIETNAM',.30,0))
def d_jet():
    def ex(M,F):
        e=carrier(None,.17,jets=False);v=M.P(101.6,10.3,-.02);q=text('?',(0,0,0),.55,RG(),None,ext=.05);q.rotation_euler=(pi/2-.25,0,0)
        def X(t,w):
            a=ease((t-4.1)/.3);e.location=v+Vector((0,0,-.9+.9*a+.02*sin(t*3)));e.rotation_euler=(0,0,.45);hid(e,t<4.08);q.location=v+Vector((.1,.05,.55+.08*sin(t*7)));q.scale=(.55*pops(t,4.45,8)+.001,)*3
            if 4.05<t<5.3: return fly(w,(M.P(101.4,12.3,.3),5.0,.70,.10),(t-4.1)/.35,1.)
            return w
        return X
    return D.count(('ROUND 2: JETS',.29,Y_(2.3),.05,1.08),[dict(i=0,t=0,tt=[('VIETNAM',.40,VNT(),1.14,2.42)],kind='jet',n=20,k=.62,ts=1.25,dt=.035,org=(110.6,12.6,4,1.9,1.7),z=.6,vals=['20','40','65'],tv=1.95,ns=.60,ne=2.42),dict(i=1,t=2.5,tt=[('THAILAND',.37,THT(),2.5,4.08),('NOT ON THE SHIP!',.255,RG(),4.16,5.56)],kind='jet',n=22,k=.62,ts=2.62,dt=.035,org=(92.0,14.6,4,1.9,1.7),z=.6,vals=['25','50','70'],tv=3.45,ns=.60,ne=4.1)],(5.62,'1 : 1',.70,1),ex)
def scoot(p=None,k=1.,c=(.62,.05,.05)):
    """small scooter, front toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('sc%d%d'%(int(c[0]*99),int(c[2]*99)),c,.25);b=BLK();[tor((0,y,.20),.15,.06,b,e,(0,pi/2,0)) for y in(-.62,.52)];[cyl((0,y,.20),.09,.05,STEEL(),e,(0,pi/2,0)) for y in(-.62,.52)];box((0,-.08,.24),(.26,.62,.07),m,e,bev=.03);sph((0,.45,.44),(.19,.38,.20),m,e);box((0,.36,.64),(.25,.55,.09),b,e,bev=.04);box((0,-.45,.52),(.30,.09,.56),m,e,bev=.05,rot=(-.22,0,0));cap((0,-.58,.25),(0,-.44,.86),.04,STEEL(),e);cap((-.27,-.42,.88),(.27,-.42,.88),.028,b,e);sph((0,-.53,.84),(.10,.07,.09),mat('hdl',(1,.95,.75),.2,emit=3.5),e,seg=14);return e
def rider(f,p,loc,k,c,mood='grin'):
    e=emp(loc,p);scoot(e,1.,c);q=f((0,.18,.10),0,mood,.72);q.root.parent=e;e.scale=(k,)*3;return e,q
def e_moto():
    daysky((.34,.60,.92));box((0,20,-.05),(60,70,.1),mat('asp',(.10,.10,.11),.9,noise=12),None,bev=0);[box((d*3.3,10,.06),(.9,30,.14),mat('pvm',(.50,.47,.42),.9),None,bev=.02) for d in(-1,1)];r=random.Random(8)
    for d in(-1,1):
        for i in range(6): h=r.uniform(2.6,4.4);c=((.82,.62,.30),(.52,.70,.66),(.80,.45,.34),(.86,.80,.66))[(i+(d>0)*2)%4];y=3.5+2.6*i;box((d*4.9,y,h/2),(1.9,2.3,h),mat('hs%d'%((i+(d>0)*2)%4),c,.9),None,bev=.03);[box((d*3.93,y+q*.55,h*.35+.85*j),(.03,.55,.55),mat('hwn',(.06,.10,.14),.2),None,bev=0) for q in(-1,1) for j in range(int(h/1.5))]
    R=[];cl=((.62,.05,.05),(.05,.20,.62),(.80,.55,.05),(.08,.42,.20),(.75,.75,.78));e0,c0=rider(vnm,None,(0,0,0),1.05,cl[0]);R.append((e0,0,1.35,0))
    for i,(x,y) in enumerate(((-.95,2.2),(.95,2.35),(-.15,3.1),(-1.55,3.7),(1.55,3.8),(.65,4.3))): e,q=rider(vnm if i%2 else (lambda l,z,m,k:_kid(('v_m','v_f','v_k')[(i//2)%3],l,z,m,k,i%3)),None,(0,0,0),1.05,cl[(i+1)%5]);q.pose(la=(1.25,-.05),ra=(1.25,-.05),le=.1,re=.1,brow=.2);R.append((e,x,y,i+1))
    m_=[mat('dr%d'%i,c,.5) for i,c in enumerate(cl)];hx=mat('hlx',(.78,.62,.34),.9);sk=mat('skx',(.72,.45,.28),.7)
    for i in range(34): e=scoot(None,1.0,cl[i%5]);sph((0,.25,.95),(.20,.18,.28),m_[(i*3)%5],e,seg=12);sph((0,.22,1.38),(.20,.20,.20),sk,e,seg=12);(cyl((0,.22,1.58),.32,.18,hx,e,r2=.01,v=16) if i%2 else sph((0,.23,1.44),(.215,.215,.17),m_[(i*2+1)%5],e,seg=12));R.append((e,-2.55+.85*(i%7)+.2*((i//7)%2),5.3+1.25*(i//7),i+7))
    pz=puffs(12,.35);light((-3,-4,5),(0,1.5,1.3),760,.8,(1,.93,.78));H=hud(('BONUS ROUND!',.33,INK(),.05,.66),('MOTORBIKES!!',.335,RDK(),.70,2.02),('77 MILLION!!!',.35,INK(),2.08,3.64),('NOT TRAFFIC...',.30,INK(),3.70,4.64),('AN ARMY!!!',.42,RDK(),4.70,5.50),('2 : 1',.70,INK(),5.56,99),y=1.0)
    def u(p,t):
        for e,x,y,i in R:
            d=.45+.05*min(i,6)+(.0 if i<7 else .035*(i-7)+1.2);k=ease((t-d)/.75);e.location=(x+.05*sin(t*3+i),mix(y+22,y,k),.03*abs(sin(t*23+i*1.7)));e.rotation_euler=(0,.05*sin(t*3+i),0);hid(e,t<d-.05)
        o=t>4.65;(c0.pose(la=(1.25,-.05),ra=(1.25,-.05),le=.1,re=.1,brow=-.2) if not o else c0.pose(la=(1.25,-.05),ra=(2.85,-.1),le=.1,re=.1,brow=-.4));c0.idle(1.);c0.mouth('grin' if not o else 'open');puff(pz,t,(.3,2.2,.25),.5,.9,1.1);titles(H,t);k=sm(1.9,3.2,t);z=sm(4.55,4.8,t)
        camh(mix(mix((.7,-2.4,.8),(0,-3.0,2.9),k),(0,-1.9,1.35),z),mix(mix((0,1.6,1.25),(0,3.0,1.25),k),(0,1.3,1.62),z),30,t,.010+.05*math.exp(-abs(t-4.7)*8))
    return u
# ================================================================ STRATEGY
def g_sub():
    def ex(M,F):
        PS=[];m=mat('psm',(.20,.22,.24),.4,.6)
        for i,(lo,la) in enumerate(((101.6,10.6),(103.0,9.2),(100.9,8.6))): e=emp((0,0,-9));cap((0,0,-.3),(0,0,.24),.030,m,e);cap((0,0,.24),(0,-.09,.24),.034,m,e);sph((0,-.10,.24),(.026,)*3,mat('eye_',(1,.10,.05),.3,emit=5),e,seg=10);tor((0,0,.02),.10,.010,WHT(),e);PS.append((e,M.P(lo,la,0)))
        g_=(M.P(101.6,12.6,.25),5.2,.70,.05)
        def X(t,v):
            for i,(e,w) in enumerate(PS): a=ease((t-3.75-.12*i)/.3);e.location=w+Vector((.10*sin(t*1.5+i),0,-.6+.6*a));e.rotation_euler=(0,0,.9*sin(t*3+i));hid(e,t<3.7)
            if t>3.55: F[1].pose(la=(.4,.1),ra=(1.9,-.4),le=.3,re=1.7,brow=.7,look=(.8*sin(t*4),-.5));F[1].mouth('flat')
            return fly(v,g_,(t-3.55)/.45,1.)
        return X
    return D.count(('THE STRATEGY',.31,Y_(2.3),.05,1.00),[dict(i=0,t=0,tt=[('6 SUBMARINES',.32,VNT(),1.06,2.58)],kind='sub',n=6,k=1.25,ts=1.15,dt=.13,org=(111.0,15.6,2,2.6,1.9)),dict(i=1,t=2.66,tt=[('THAILAND: ZERO',.28,RG(),2.66,3.62),('NOBODY SEES THEM',.245,WE(2.),3.68,99)])],None,ex)
NAME='KRUNGTHEPMAHANAKHONAMONRATTANAKOSINMAHINTHARAYUTHAYAMAHADILOKPHOPNOPPHARATRATCHATHANIBURIROMUDOMRATCHANIWETMAHASATHANAMONPHIMANAWATANSATHITSAKKATHATTIYAWITSANUKAMPRASIT'
def g_gps():
    daysky((.34,.60,.92));lawn((.20,.40,.10));box((0,10,-.03),(2.6,40,.08),mat('asp',(.10,.10,.11),.9,noise=12),None,bev=0);g=mat('tre',(.05,.26,.07),.95,noise=8);[(cap((x,y,0),(x*1.03,y,1.9),.09,OAK(),None),[cap((x*1.03,y,1.9),(x*1.03+.8*cos(a),y+.8*sin(a),1.65),.08,g,None) for a in[j*pi/3 for j in range(6)]]) for x,y in((-2.6,6),(2.7,6.5),(-3.1,9.5),(3.3,10))]
    SB=emp((0,2.9,1.98));box((0,0,0),(2.62,.08,1.72),mat('sgg',(.01,.24,.12),.5,emit=.10),SB,bev=.05);box((0,.01,0),(2.72,.07,1.82),WHT(),SB,bev=.06);[cap((d*1.1,.04,-.9),(d*1.1,.04,-2.0),.05,STEEL(),SB) for d in(-1,1)];LN=[NAME[i:i+17] for i in range(0,len(NAME),17)];TX=[text(s,(0,-.05,.66-.155*i),.135,WE(1.6),SB,ext=.003) for i,s in enumerate(LN)];B0=text('BANGKOK',(0,-.05,-.12),.34,WE(1.7),SB,ext=.006)
    e,c=rider(vnm,None,(-.05,1.25,0),.98,(.62,.05,.05));ph=phone(None,1.15);S_=sweat(c);KY=[text(r_,(0,0,-9),.16,Y_(2.2),None,ext=.01) for r_ in 'KRUNGTHEPMAH'];light((-3,-4,5),(0,1.5,1.3),700,.8,(1,.93,.78));H=hud(('BUT WAIT...',.34,INK(),.05,.46),("BANGKOK'S REAL NAME?",.205,INK(),.50,1.80),('168 LETTERS?!',.33,RDK(),1.86,4.20),('GOOD LUCK, GPS!',.28,RDK(),4.26,99),y=1.0)
    def u(p,t):
        o=t>1.55;hid(B0,o)
        for i,x in enumerate(TX): hid(x,t<1.6+.13*i)
        SB.scale=(1+.10*math.exp(-abs(t-1.7)*9),)*3;q=t>4.1;e.location=(-.05,mix(-.2,1.25,ease(t/.7)),0);hid(ph,not q)
        if not q: c.pose(la=(1.25,-.05),ra=(1.25,-.05),le=.1,re=.1,brow=.1,look=(0,.2)) if t<1.6 else c.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.5*sin(t*4),.5))
        else: c.pose(la=(1.25,-.25),ra=(1.15+.12*sin(t*24),-.35),le=.9,re=1.1,brow=.5,look=(0,-.7),head=(.14,0,0))
        ph.location=(.02,.72,.80);ph.rotation_euler=(-.5,0,pi);c.idle(1.);c.mouth('smirk' if t<1.6 else 'open' if not q else 'flat');drip(S_,t if t>2.6 else -9)
        for i,x in enumerate(KY): f=(t-4.25-.12*i)/.9;x.location=(.55*sin(i*2.1)*(.4+f),.60,1.15+1.0*f) if 0<f<1 else (0,0,-9)
        titles(H,t);k=sm(1.45,1.8,t)*(1-sm(3.9,4.25,t));camh(mix(mix((.7,-2.4,1.0),(0,-3.0,1.45),ease(t/1.)),(0,-1.9,1.75),k),mix((0,1.6,1.50),(0,2.4,1.72),k),29,t,.007)
    return u
# ================================================================ PARTNERS: one group chat
def h_chat():
    W_((.04,.07,.16),.8,(.20,.24,.42));floor((.08,.10,.18),.35);SC=emp((0,2.0,1.72));box((0,.05,0),(1.66,.12,2.50),BLK(),SC,bev=.12);box((0,-.02,0),(1.50,.03,2.28),mat('scb',(.10,.16,.26),.4,emit=.5),SC,bev=.04);box((0,-.045,.96),(1.50,.02,.34),mat('sct',(.02,.20,.46),.5,emit=.4),SC,bev=0);text('ASEAN',(0,-.06,.87),.22,WE(1.7),SC,ext=.004)
    def bub(s,x,z,col,w,h=.13):
        e=emp((x,-.06,z),SC);box((0,0,0),(w,.03,.24),col,e,bev=.06);text(s,(0,-.025,-.05),h,INK(),e,ext=.003);return e
    va=mat('bba',(1,.80,.25),.6,emit=.5);vb=mat('bbb',(.50,.72,1),.6,emit=.5);vg=mat('bbg',(.85,.88,.92),.6,emit=.5);BB=[(bub('HELP ME!',-.28,.58,va,.82),2.55),(bub('HELP ME!',.28,.28,vb,.82),2.85),(bub('UHHH...',-.33,-.06,vg,.72),3.55),(bub('SAME TEAM?!',.0,-.36,vg,1.10),3.95)];a=vnm((-.80,.95,0),.45,'grin',.84);b=tha((.80,.95,0),-.45,'grin',.84);PP=[]
    for c,i in((a,1),(b,0)): q=phone(c.arm[i],.85);q.location=(0,-.10,-.50);q.rotation_euler=(.3,0,0);PP.append(q)
    light((-2.6,-3,3.6),(0,1,1.3),480,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,1,1.3),280,.6,(.75,.80,1));H=hud(('THE PARTNERS!',.29,WE(2.),.05,.98),('THE SAME SQUAD',.28,Y_(2.3),1.04,2.42),('THE SAME CHAT?!',.27,RG(),2.48,3.84),('AWKWARD...',.37,WE(2.),3.90,99),y=1.05)
    def u(p,t):
        for e,d in BB: e.scale=(pops(t,d,8)+.001,)*3
        w=t>3.0
        for c,d in((a,1),(b,-1)):
            if t<2.4: c.pose(**{('ra' if d>0 else 'la'):(1.5,-.15),('la' if d>0 else 'ra'):(1.2+.2*sin(t*14),-.3),('re' if d>0 else 'le'):1.0,('le' if d>0 else 're'):1.3},brow=.2,look=(d*.3,-.6))
            elif not w: c.pose(**{('ra' if d>0 else 'la'):(1.5,-.15),('la' if d>0 else 'ra'):(1.2+.25*sin(t*26),-.3),('re' if d>0 else 'le'):1.0,('le' if d>0 else 're'):1.3},brow=-.4,look=(d*.3,-.6))
            else: c.pose(la=(.5,.2),ra=(.5,.2),le=.4,re=.4,brow=.95,look=(d*.9,.1))
            c.idle(1.);c.mouth('grin' if t<2.4 else 'open' if not w or t<3.5 else 'flat')
        SC.location.z=1.72+.02*sin(t*3);titles(H,t);k=sm(2.3,2.6,t)*(1-sm(3.75,4.0,t));camh(mix(mix((.8,-2.7,1.2),(0,-3.1,1.62),ease(t/1.2)),(0,-2.1,1.85),k),mix((0,1.2,1.62),(0,1.6,1.85),k),28,t,.007)
    return u
# ================================================================ 1946 (quiet)
def _kid(n,loc,rz=0,mood='flat',k=.62,h=0):
    c=nat(n,loc,rz,mood,k);nohair(c);H=c.head;hair0(H,HRC());sph((0,-.02,.60),(.355,.345,.18),HRC(),H,seg=26)
    if h==1: [sph((d*.36,.10,.40),(.11,.11,.17),HRC(),H,seg=16) for d in(-1,1)]
    if h==2: sph((0,.34,.62),(.16,.15,.15),HRC(),H,seg=18)
    return c
def plain_(c,col,i):
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('j_'): o.data.materials[0]=mat('pln%d'%i,col,.95,noise=14)
    return c
def fam():
    a=plain_(_kid('v_f',(0,0,0),0,'flat',.86),(.20,.17,.13),0);cone(a.head,.95);b=plain_(_kid('v_m',(0,0,0),0,'flat',.82,2),(.26,.13,.12),1);d=plain_(_kid('v_k',(0,0,0),0,'flat',.58,1),(.17,.21,.24),2);return a,b,d
def dusk_():
    W_((.05,.04,.10),.9,(.42,.20,.16));S=Sea(cy=12,w=46,d=40,amp=.03,col=(.05,.07,.10));[sph((x,15,-.3),(z,1.4,h),mat('hil',(.035,.045,.06),.95,noise=6),None,seg=24) for x,z,h in((-6,4.5,2.0),(-1,5,1.5),(5,5,2.3))];light((-3.2,-3,4),(0,1,1.1),380,1.2,(.66,.70,1));light((3,5,2.2),(0,1,1.1),330,.8,(1,.55,.26));return S
def bundle(p,k=1.): e=emp((0,0,0),p);e.scale=(k,)*3;sph((0,0,.18),(.24,.22,.20),mat('bdl',(.42,.30,.17),.95,noise=14),e);sph((0,0,.40),(.07,.06,.07),mat('bdl',(.42,.30,.17),.95,noise=14),e,seg=12);return e
def i_war():
    S=dusk_();box((0,-1.0,-.02),(14,6.2,.16),mat('bnkm',(.16,.11,.07),.95,noise=8),None,bev=.05);a,b,d=fam();a.root.location=(-.55,1.0,.05);b.root.location=(.48,1.05,.05);d.root.location=(-.02,.72,.05);a.root.rotation_euler=(0,0,.2);b.root.rotation_euler=(0,0,-.25);B=bundle(None,1.2);B.location=(.95,.85,.05);B2=bundle(None,1.);B2.location=(-1.05,.85,.05);G_=light((-3,8,1.2),(0,2,1),10,1.,(1,.40,.12));H=hud(('THE REAL STORY',.28,WE(1.7),.10,1.20),('1946',.62,WE(1.7),1.28,2.06),('WAR',.55,WE(1.7),2.14,99),y=1.0)
    def u(p,t): S.set(t);G_.data.energy=240+110*sin(t*9)*sin(t*5.3);a.pose(la=(.3,.08),ra=(.9,-.1),le=.1,re=.4,brow=.7,lid=.15,look=(.3,-.5),head=(.10,0,0));b.pose(la=(.9,-.1),ra=(.3,.1),le=.4,re=.1,brow=.9,lid=.1,look=(-.5,-.5),head=(.12,0,0));d.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.95,look=(0,.3));[c.idle(.5) for c in(a,b,d)];[c.mouth('flat') for c in(a,b,d)];titles(H,t);camh(mix((.3,-2.5,1.45),(0,-2.7,1.45),ease(p)),(0,1.1,1.22),27,t,.003)
    return u
def boat(p=None,k=1.):
    """narrow wooden river boat, bow toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bot',(.24,.12,.05),.8,noise=7);N=14
    for s_ in(-1,1):
        for j in range(3): tube([(-1.9+3.8*i/N,s_*(.06+(.28+.09*j)*math.sin(pi*(i+.15)/(N+.3))**.6),.10+.12*j+.30*abs(2*i/N-1)**3) for i in range(N+1)],.075,m,e)
    box((0,0,.09),(3.0,.50,.06),m,e,bev=.02);[box((x,0,.30),(.22,.66,.05),m,e,bev=.01) for x in(-.9,.0,.9)];return e
def i_river():
    S=dusk_();BT=[(boat(None,.92),0,2.0),(boat(None,.6),1.4,6.0),(boat(None,.5),-1.7,8.0)];a,b,d=fam();P=BT[0][0]
    for c,x,k in((a,.95,.80),(b,-.72,.76),(d,.10,.60)): c.root.parent=P;c.root.location=(x,.0,.10);c.root.scale=(k,)*3
    w=mat('osk',(.30,.17,.07),.8);OR=emp((1.15,-.28,.95),P);cap((0,0,.55),(.15,-.1,-1.1),.028,w,OR);LA=emp((-1.45,0,.55),P);sph((0,0,0),(.09,.09,.11),mat('ltn',(1,.62,.20),.4,emit=10),LA,seg=14);light((-1.2,.6,1.0),(0,2,1),45,.3,(1,.6,.25));r=random.Random(2)
    for e,_,_ in BT[1:]: [(sph((x,0,.50),(.17,.16,.28),mat('sil%d'%i,((.10,.09,.10),(.15,.10,.09),(.08,.10,.13))[i],.95),e,seg=12),sph((x,0,.90),(.17,.17,.17),mat('skd',(.30,.19,.13),.8),e,seg=12),cyl((x,0,1.05),.28,.15,mat('nld',(.36,.29,.17),.9),e,r2=.01,v=14)) for i,x in enumerate((-.9,0,.9))];sph((-1.5,0,.5),(.07,.07,.09),mat('ltn',(1,.62,.20),.4,emit=10),e,seg=10)
    H=hud(('UP TO 50,000 PEOPLE',.225,WE(1.7),.10,2.20),('ACROSS THE MEKONG',.24,WE(1.7),2.28,99),y=1.0)
    def u(p,t):
        S.set(t)
        for i,(e,x,y) in enumerate(BT): e.location=(x+.55-.33*t*(1 if i==0 else .6),y,.0+.025*sin(t*1.8+i));e.rotation_euler=(.03*sin(t*1.6+i),.015*sin(t*1.3+i),0)
        OR.rotation_euler=(0,.28*sin(t*2.4),0);a.pose(la=(1.1+.15*sin(t*2.4),-.3),ra=(1.3+.15*sin(t*2.4),-.2),le=.9,re=.9,brow=.5,look=(-.6,0));a.root.rotation_euler=(0,0,-.5);b.pose(la=(.8,-.3),ra=(1.0,-.3),le=1.,re=1.,brow=.8,look=(.5,-.5));d.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.9,look=(-.6,.2));[c.idle(.5) for c in(a,b,d)];titles(H,t);camh(mix((.3,-2.3,1.5),(0,-2.9,1.6),ease(p)),(0,2.2,1.25),30,t,.003)
    return u
def stilt(x,y,k=1.):
    """house on stilts with warm windows"""
    e=emp((x,y,0));e.scale=(k,)*3;w=mat('stw',(.30,.15,.06),.85,noise=6);[cap((a,b,0),(a,b,.85),.06,w,e) for a in(-.95,0,.95) for b in(-.5,.5)];box((0,0,1.45),(2.3,1.4,1.2),w,e,bev=.02);[box((d*.62,0,2.45),(1.65,1.8,.10),mat('str',(.36,.14,.07),.9),e,rot=(0,d*.66,0),bev=.03) for d in(-1,1)];box((0,0,2.25),(1.35,1.3,.7),w,e,bev=.02);g=mat('hmw',(1,.68,.26),.4,emit=4.5);[box((d*.62,-.71,1.5),(.44,.03,.50),g,e,bev=0) for d in(-1,1)];box((0,-.71,1.33),(.46,.03,.92),g,e,bev=0);box((0,-.90,.86),(2.5,.5,.08),w,e,bev=.02);[box((0,-1.25-.16*i,.70-.20*i),(.7,.16,.06),w,e,bev=.01) for i in range(4)];return e
def i_in():
    S=dusk_();box((0,2.6,-.04),(16,5.2,.20),mat('bnkm',(.16,.11,.07),.95,noise=8),None,bev=.05);stilt(0,4.3,1.05);m=plain_(_kid('t_m',(0,0,0),0,'smirk',.86,2),(.40,.09,.10),3);m.root.location=(.52,1.35,.06);m.root.rotation_euler=(0,0,-.45);b,d=[fam()[i] for i in(1,2)] if 0 else (None,None);a_,b,d=fam();a_.root.location=(0,0,-9);LA=emp((0,-.06,-.56),m.arm[0]);sph((0,0,0),(.09,.09,.11),mat('ltn',(1,.62,.20),.4,emit=10),LA,seg=14);light((.2,.8,1.1),(-.2,1.2,1.),55,.3,(1,.62,.28));H=hud(('THAILAND LETS THEM IN',.20,WE(1.7),.25,99),y=1.0)
    def u(p,t):
        S.set(t);k=ease(t/1.3);b.root.location=(mix(-1.3,-.55,k),1.25,.06+.03*abs(sin(t*7))*(k<.97));b.root.rotation_euler=(0,0,.5);d.root.location=(mix(-.85,-.10,k),1.05,.06+.03*abs(sin(t*7+1))*(k<.97));d.root.rotation_euler=(0,0,.5);b.pose(la=(.4,.1),ra=(.9,-.1),le=.2,re=.5,brow=.6,look=(.6,0));d.pose(la=(.3,.1),ra=(1.1,.0),le=.1,re=.2,brow=.5,look=(.6,.4));m.pose(la=(1.35,.05),ra=(1.1,.35),le=.1,re=.3,brow=.4,look=(-.6,-.3),head=(.08,0,0),lean=.06);[c.idle(.5) for c in(b,d,m)];m.mouth('grin');b.mouth('flat');titles(H,t);camh(mix((.2,-2.5,1.5),(0,-2.6,1.45),ease(p)),(0,1.5,1.35),28,t,.003)
    return u
def i_today():
    daysky((.40,.62,.88));lawn((.20,.40,.11));stilt(0,5.2,1.1);K=[_kid(n,(x,1.1,0),-x*.3,'grin',k,h) for n,x,k,h in(('g_1',-.62,.68,0),('t_m',.0,.62,1),('g_2',.62,.68,2))];KT=emp((.2,2.2,3.0));box((0,0,0),(.42,.02,.42),RED(),KT,rot=(0,pi/4,0),bev=0);star((0,-.02,-.02),.10,mat('sty',(1,.72,.05),.5,emit=.4),KT);light((-3,-4,5),(0,1.5,1.2),640,.9,(1,.90,.72));H=hud(('TODAY',.44,INK(),.05,.52),('THEIR GRANDKIDS',.27,INK(),.58,1.34),('STILL LIVE THERE',.275,INK(),1.40,99),y=1.0)
    def u(p,t):
        for i,c in enumerate(K): c.pose(la=(2.4+.3*sin(t*7+i),.25),ra=(2.4-.3*sin(t*7+i),.25),le=.2,re=.2,brow=.5);c.idle(1.);c.mouth('grin');c.root.location.z=.12*abs(sin(t*6+i*.9))
        KT.location=(-.1+.25*sin(t*1.7),2.4,2.62+.08*sin(t*2.6));KT.rotation_euler=(0,.25*sin(t*2),0);hid(KT,True);titles(H,t);camh(mix((-.3,-2.3,1.2),(0,-2.6,1.35),ease(p)),(0,1.2,1.25),28,t,.004)
    return u
def j_end():
    S=dusk_();LT=[];r=random.Random(5)
    for i in range(16): e=emp((0,0,0));cyl((0,0,.05),.15,.07,mat('kra',(.10,.34,.10),.9),e,v=14,bev=.01);[sph((.13*cos(a),.13*sin(a),.09),(.05,.03,.05),mat('krp',(.85,.40,.55),.8),e,seg=8) for a in[j*pi/3 for j in range(6)]];cap((0,0,.08),(0,0,.20),.015,WHT(),e);sph((0,0,.24),(.030,.030,.05),mat('cdf',(1,.62,.18),.4,emit=14),e,seg=8);LT.append((e,-1.9+3.8*r.random(),.6+.55*i,r.random()*6))
    H=hud(('NEVER AGAIN',.34,WE(1.7),.15,99),y=.98)
    def u(p,t):
        S.set(t+5)
        for e,x,y,f in LT: e.location=(x+.10*sin(t*.8+f),y+.10*t,.04+.02*sin(t*2+f))
        titles(H,t);camh(mix((.1,-2.3,1.3),(0,-2.6,1.4),ease(p)),(0,2.0,.95),28,t,.003)
    return u
def m_end(): return D.end(.95,1.80,2.50,3.05)
CUTS=[(0,a_ship,'cut'),(3.98,a_park,'whip'),(6.55,b_vs,'whip'),(7.95,b_who,'cut'),(9.68,b_ball,'cut'),(14.36,c_sold,'whip'),(21.62,d_jet,'whip'),(28.02,e_moto,'whip'),(34.05,g_sub,'whip'),(38.98,g_gps,'cut'),(45.14,h_chat,'whip'),(50.10,i_war,'black'),(52.90,i_river,'cut'),(56.22,i_in,'cut'),(57.70,i_today,'cut'),(59.95,j_end,'cut'),(61.55,m_end,'whip')]
END=65.5
