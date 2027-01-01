"""Chile vs. Peru, a friendly debate on the 3D flag map: the town Chile renamed to Pisco Elqui in 1936, one drink, soldiers, jets (24 new ones arrive from 2029), submarines, the Atacama desert, Bolivia's navy without an ocean, and the Peruvian admiral who saved enemy sailors in 1879. The war part is quiet. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;desert=_load('usa_mexico','usa_mexico/scenes.py').desert;alps=_load('che_aut','che_aut/scenes.py').alps;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_
NAT.update(chl=('rrr',0),per=('rwr',0),bol=('ryg',0),grn=('kkk',0),slr=('www',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);CLT=lambda:mat('clt',(.40,.66,1),.4,emit=2.2);PET=lambda:mat('pet',(1,.28,.24),.4,emit=2.3)
def chl(loc,rz=0,mood='smirk',k=1.):
    """Chile: red jumper with a white star, copper-coloured miner's helmet with a lamp"""
    c=nat('chl',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('clh',(.05,.025,.012),.5));m=mat('cop',(.72,.30,.10),.32,.6);sph((0,.03,.56),(.40,.385,.30),m,H,seg=36);tor((0,.01,.58),.40,.040,m,H);cyl((0,-.40,.70),.085,.07,BLK(),H,(pi/2+.25,0,0),bev=.01);cyl((0,-.44,.705),.065,.02,mat('lmp',(1,.95,.75),.3,emit=6),H,(pi/2+.25,0,0));star((0,-.285,.86),.13,WHT(),c.body);return c
def per(loc,rz=0,mood='smirk',k=1.):
    """Peru: red, white and red jumper, tall chef's hat (the country is famous for its food), moustache"""
    c=nat('per',loc,rz,mood,k);nohair(c);H=c.head;h=mat('peh',(.02,.014,.010),.45);hair0(H,h);w=mat('tqe',(.95,.95,.94),.85,noise=8);cyl((0,.02,.70),.345,.26,w,H,bev=.03);[sph((.20*cos(a),.02+.20*sin(a),.92),(.20,.20,.18),w,H,seg=20) for a in[i*pi/3 for i in range(6)]];sph((0,.02,1.0),(.22,.22,.18),w,H,seg=20);people.moustache(H,h,1.0);return c
A_=dict(n='Chile',t='CHILE',h=.50,flag=('cl',{}),f=chl,at=(-69.6,-22.8),view=(-74.5,-29.5,9.4,.80,.04),num=(-85.0,-31.0),col=CLT,pc='r',tk=(.20,.25,.14),k=.60,win=3.0)
B_=dict(n='Peru',t='PERU',h=.54,flag=('pe',{}),f=per,at=(-74.9,-6.6),view=(-76.5,-10.0,6.6,.80,-.04),num=(-87.3,-10.0),col=PET,pc='r',tk=(.26,.26,.13),k=.54,win=3.0)
D=Duel(A_,B_,(-112,-34,-58,16),.17,-20.,tuple((-69.4+.1*sin(i*2),-24.5-3.1*i,.16+.05*(i%2)) for i in range(5)))
def bottle(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;g=mat('btl',(.16,.34,.20),.12);lathe([(.01,0),(.15,0),(.16,.04),(.16,.40),(.06,.56),(.055,.74),(.07,.76),(.07,.80),(.01,.80)],g,e,28);box((0,-.158,.22),(.22,.012,.18),PAP(),e,bev=0);text('PISCO',(0,-.168,.19),.070,RDK(),e,ext=.002);cyl((0,0,.83),.05,.08,mat('crk',(.50,.32,.15),.9),e);return e
def glass(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;cyl((0,0,.02),.13,.03,WHT(),e,bev=.01);cap((0,0,.03),(0,0,.22),.018,WHT(),e);lathe([(.02,.22),(.13,.30),(.17,.46),(.17,.50),(.01,.50)],mat('gls',(.93,.90,.55),.12,emit=.10),e,28);cyl((0,0,.515),.165,.04,mat('fom',(.97,.96,.90),.9),e,bev=.015);sph((.06,-.05,.54),(.02,)*3,mat('ang',(.35,.08,.03),.6),e,seg=8);return e
def town():
    daysky((.28,.54,.92));box((0,10,-.05),(50,50,.1),mat('twn',(.50,.38,.22),.95,noise=7),None,bev=0);m=mat('hlb',(.42,.27,.14),.95,noise=5);[sph((x,15,-.3),(3.6,2.,z),m,None,seg=24) for x,z in((-5,3.6),(-.8,4.6),(3.6,3.9),(7,3.2))]
    for i,(x,y,c) in enumerate(((-2.6,5.6,(.82,.55,.20)),(2.6,5.8,(.30,.50,.62)),(-3.9,7.6,(.75,.30,.20)),(3.9,7.8,(.85,.80,.68)),(1.3,8.6,(.70,.35,.28)),(-1.3,8.8,(.55,.62,.40)))):
        box((x,y,.75),(1.5,1.3,1.5),mat('th%d'%i,c,.85),None,bev=.02);box((x,y,1.56),(1.7,1.5,.14),mat('trf',(.50,.17,.08),.85),None,bev=.02);box((x,y-.66,.45),(.34,.03,.80),mat('tdr',(.20,.10,.05),.8),None,bev=0);[box((x+d*.48,y-.66,.95),(.26,.03,.34),mat('twi',(.30,.50,.62),.2),None,bev=0) for d in(-1,1)]
def board(w=1.9):
    e=emp((0,1.9,0));[cap((d*w*.42,0,0),(d*w*.42,0,1.6),.045,OAK(),e) for d in(-1,1)];return e
# ================================================================ HOOK: the renamed town
def a_town():
    town();P=board();O=emp((0,-.02,1.95),P);box((0,0,0),(2.0,.07,.56),WHT(),O,bev=.03);text('LA UNION',(0,-.045,-.09),.32,INK(),O,ext=.006);N=emp((0,-.04,1.95),P);box((0,0,0),(2.06,.08,.60),mat('sgg',(.02,.30,.12),.5,emit=.25),N,bev=.03);text('PISCO',(0,-.05,-.12),.40,WE(1.6),N,ext=.006);c=chl((-.78,.95,0),.35,'grin',.90);hm=emp((0,-.05,-.42),c.arm[1]);cap((0,0,.10),(0,0,-.34),.03,OAK(),hm);box((0,0,-.36),(.30,.13,.13),STEEL(),hm,bev=.02);C=Conf(40,3,.7);H=hud(('NEW NAME, WHO DIS?',.225,RDK(),.95,1.48),('A WHOLE TOWN!',.30,INK(),.05,.90),('JUST TO WIN?!',.32,RDK(),1.52,99),y=1.0)
    def u(p,t):
        f=max(0,t-.62);O.location=(.25*f,-.02-.5*f,1.95-4.2*f*f);O.rotation_euler=(1.2*f,.7*f,0);hid(O,O.location.z<-1);k=ease((t-.72)/.14);N.scale=(k+.001,)*3;N.location=(0,-.04-.5*(1-k),1.95);hit=abs(sin(t*9));c.pose(la=(.5,.2),ra=(2.2+.6*hit,-.1),le=.3,re=.25,brow=.1,look=(.6,.3));c.idle(1.);c.mouth('grin');C(t,.9) if t>.85 else C(0,9);titles(H,t);camh(mix((.9,-1.7,1.9),(.05,-2.9,1.55),ease(t/1.2)),mix((.1,1.8,1.95),(0,1.4,1.55),ease(t/1.2)),27,t,.012+.05*math.exp(-abs(t-.84)*8))
    return u
def a_drink():
    W_((.15,.03,.05),.8,(.65,.20,.12));floor((.24,.06,.07),.45);a=chl((-.68,.85,0),.4,'flat',.94);b=per((.68,.85,0),-.4,'flat',.94);cyl((0,.52,.60),.50,.06,OAK(),None,bev=.02);cyl((0,.52,.29),.07,.58,OAK(),None);g=glass(None,1.0);BT=bottle(None,.62);light((-2.6,-3,3.6),(0,.8,1.3),480,.6,(1,.80,.60));light((2.6,-2.6,2.6),(0,.8,1.3),240,.6,(.75,.80,1));sp=light((0,-.4,4.4),(0,.5,.8),420,.2,(1,.95,.8),'SPOT',.25);H=hud(('CHILE VS PERU',.30,WE(2.),.07,1.45),('ONE DRINK!!',.38,Y_(2.3),1.52,2.35),('WHO MADE IT?!',.32,RG(),2.42,99),y=1.0)
    def u(p,t):
        x=.16*sin(t*7)*(t>.9);g.location=(x,.46,.63+.02*abs(sin(t*14)));g.rotation_euler=(0,.22*sin(t*7+.6),0);BT.location=(0,.78,.63);o=t>2.4
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(1.25+(.5*abs(sin(t*9)) if o else 0),-.28),('la' if d>0 else 'ra'):(.5,.3) if not o else (1.5,.3)},le=.3,re=.3,brow=-.75,lid=.15,look=(d*.7,-.1),lean=.10+.05*sin(t*7)*d);c.idle(1.);c.mouth('open' if o and sin(t*13+(d>0)*3)>0 else 'flat')
        titles(H,t);camh(mix((0,-1.0,1.25),(0,-2.8,1.60),ease(t/1.5)),mix((0,.5,.95),(0,.8,1.50),ease(t/1.3)),27,t,.010+.03*math.exp(-abs(t-2.5)*6))
    return u
def pin(M,lo,la,s_):
    p=M.P(lo,la,M.top);e=emp(p);cap((0,0,0),(0,0,.34),.022,WHT(),e);sph((0,0,.40),(.10,)*3,mat('pnr',(1,.08,.05),.3,emit=.8),e);q=emp((.10,-.02,.74),e);q.rotation_euler=(-.60,0,0);box((0,0,0),(.86,.04,.30),WHT(),q,bev=.03);text(s_,(0,-.026,-.07),.20,RDK(),q,ext=.004);return e
def a_map():
    M=D.map();F=D.figs(M,1.15);P1=pin(M,-76.0,-13.7,'PISCO');P2=pin(M,-70.9,-30.2,'PISCO');SG=[shades(F[0].head,True)];a=D.V(M,1,.95);b=(M.P(-71.5,-27.5,.3),5.6,.72,.05);H=hud(("PERU'S CITY",.34,PET(),.05,1.28),('1936...',.46,WE(2.),1.34,2.36),('"BET."',.56,CLT(),2.42,3.28),('NOW WE HAVE ONE TOO',.205,Y_(2.3),3.34,99),y=1.0)
    def u(p,t):
        P1.scale=(pops(t,.5,7)+.001,)*3;P2.scale=(pops(t,3.35,8)+.001,)*3;o=t>2.8;hid(SG[0],not o)
        (yes(F[1]) if t<1.4 else F[1].pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9));F[0].pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.5,re=1.5,brow=.2,lid=.2) if not o else F[0].pose(la=(1.2,.8),ra=(1.2,.8),le=1.3,re=1.3,brow=.5);[c.idle(1.) for c in F];F[1].mouth('open');F[0].mouth('smirk' if not o else 'grin');titles(H,t);v=fly((a[0],a[1]*(1.3-.3*ease(t/.9)),a[2],a[3]),b,(t-1.45)/.5,3.);look(*v,t=t,amt=.008)
    return u
def b_vs(): return D.vs(.06,.91,.62)
def b_who(): return D.who()
def b_beef():
    ring_();a=chl((-.60,.6,0),.5,'flat',.96);b=per((.60,.6,0),-.5,'flat',.96);g=glass(None,1.25);hl=light((0,-.6,4.0),(0,.4,1.6),420,.2,(1,.92,.6),'SPOT',.30);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.70),('THE REAL BEEF:',.30,RG(),.76,1.82),('THE DRINK!!',.38,Y_(2.3),1.88,99),y=1.0)
    def u(p,t):
        k=ease((t-.9)/.7);g.location=(0,.30,mix(3.2,1.55,k)+.04*sin(t*4));g.rotation_euler=(0,.10*sin(t*3),t*1.5);hid(g,t<.85)
        for c,d in((a,1),(b,-1)): (fists(c,t,0 if d>0 else 1,d) if t<.8 else c.pose(la=(1.5,.2),ra=(1.5,.2),le=.5,re=.5,brow=.8,look=(d*.7,.3)));c.idle(1.);c.mouth('flat' if t<.8 else 'open')
        titles(H,t);camh(mix((-.9,-2.2,1.2),(0,-2.8,1.6),ease(t/1.)),(0,.6,1.62),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,.95),[dict(i=0,t=0,tt=[('CHILE',.50,CLT(),1.0,2.60)],kind='pawn',n=12,d=.20,ps=.60,ts=1.1,dt=.08,vals=['20,000','50,000','70,000'],tv=1.95,ns=.50,ne=2.66),dict(i=1,t=2.72,tt=[('PERU',.54,PET(),2.72,5.0)],kind='pawn',n=17,d=.27,ps=.46,ts=2.9,dt=.06,vals=['30,000','60,000','85,000'],tv=3.77,ns=.36,ne=5.05)],(5.10,'0 : 1',.70,1))
def d_jets(): return D.count(('ROUND 2: JETS',.29,Y_(2.3),.05,1.32),[dict(i=0,t=0,tt=[('CHILE',.50,CLT(),1.40,3.58)],kind='jet',n=46,k=.62,ts=1.7,dt=.028,org=(-92.5,-25.0,5,3.0,2.25),z=.5,vals=['15','30','46'],tv=2.10,num=(-85.5,-19.5),ns=.62,ne=3.60),dict(i=1,t=3.70,tt=[('PERU',.54,PET(),3.70,4.95),('24 BRAND NEW!!',.29,Y_(2.3),5.0,99)],kind='jet',n=24,k=.52,ts=4.3,dt=.03,org=(-90.0,-5.4,4,2.4,2.2),z=.5,vals=['8','16','24'],tv=4.72,num=(-86.0,-1.2),ns=.50)],None)
def snail(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('snl',(.62,.50,.28),.5);cap((-.70,0,.10),(.55,0,.12),.12,m,e);cap((.50,0,.14),(.72,0,.52),.11,m,e);[(cap((.72,d*.07,.56),(.82,d*.11,.82),.022,m,e),sph((.82,d*.11,.86),(.065,)*3,mat('eyew',(.95,.95,.95),.12),e,seg=14),sph((.855,d*.11-.02,.87),(.035,.035,.035),BLK(),e,seg=10)) for d in(-1,1)];sh=mat('shl2',(.50,.22,.08),.45,noise=6);sph((-.10,0,.46),(.40,.24,.38),sh,e,seg=30);[tor((-.10,-.20,.46),r_,.025,mat('shs',(.25,.10,.04),.5),e,(pi/2,0,0)) for r_ in(.10,.20,.29)];cap((.74,-.10,.50),(.78,-.06,.44),.012,BLK(),e);return e
def d_ship():
    daysky((.30,.55,.90));lawn((.20,.36,.10));box((0,2.0,.02),(30,1.1,.05),mat('rd',(.14,.14,.15),.9,noise=9),None,bev=0);[box((-4+1.3*i,2.0,.05),(.6,.07,.01),Y_(.4),None,bev=0) for i in range(8)];S_=snail(None,.95);bx=emp((-.10,0,.84),S_);box((0,0,.26),(.72,.52,.50),mat('crt2',(.55,.36,.16),.9,noise=12),bx,bev=.02);box((0,0,.52),(.14,.53,.01),mat('tpe',(.80,.68,.42),.5),bx,bev=0);j=jet(bx,.30);j.location=(0,0,.72);j.rotation_euler=(0,0,pi/2);text('JET',(0,-.27,.18),.20,INK(),bx,ext=.003);b=per((-.66,.75,0),.2,'flat',.92);mb=emp((.92,1.0,0));cap((0,0,0),(0,0,.85),.04,OAK(),mb);box((0,0,1.0),(.30,.46,.28),mat('mbx',(.70,.05,.05),.4),mb,bev=.08);cal=emp((.55,1.7,2.35));box((0,0,0),(.98,.06,.62),WHT(),cal,bev=.03);box((0,-.01,.24),(.98,.06,.15),RED(),cal,bev=.02);Y=[text(y,(0,-.04,-.20),.34,INK(),cal,ext=.005) for y in('2026','2027','2028','2029')];H=hud(('ARRIVES IN 2029?!',.25,RDK(),.05,1.76),('SHIPPING: FOREVER',.235,INK(),1.82,3.34),('1 : 1',.70,RDK(),3.40,99),y=1.0)
    def u(p,t):
        S_.location=(mix(-3.1,.42,min(1,t/3.6)),2.0,0);S_.scale=(.95*(1+.08*sin(t*7)),.95,.95*(1-.05*sin(t*7)));i=0 if t<.25 else 1 if t<.55 else 2 if t<.85 else 3
        for n,o in enumerate(Y): hid(o,n!=i)
        cal.scale=(1+.25*max(0,math.exp(-max(0,t-.85)*6))*(t>.85),)*3;(b.pose(la=(.3,.1),ra=(1.95,-.55),le=.3,re=1.75,brow=.7,look=(.7,.5)) if t<1.75 else b.pose(la=(.9,.7),ra=(.9,.7),le=1.3,re=1.3,brow=.9,lid=.3,look=(-.5,.1)) if t<3.35 else cross_(b,brow=-.3));b.idle(1.);b.mouth('open' if 1.2<t<3.3 else 'flat');titles(H,t);camh(mix((.9,-2.0,1.2),(.0,-2.95,1.6),ease(t/1.3)),(0,1.3,1.45),27,t,.008)
    return u
def e_sub(): return D.count(('ROUND 3: SUBS',.29,Y_(2.3),.05,1.30),[dict(i=0,t=0,tt=[('CHILE',.50,CLT(),1.36,2.18)],kind='sub',n=4,k=1.7,ts=1.0,dt=.10,org=(-89.5,-32.5,2,6.5,5.5),vals=['4'],tv=1.90,num=(-86.0,-27.0),ns=.80,ne=2.20),dict(i=1,t=2.28,tt=[('PERU',.54,PET(),2.28,3.50),('BY ONE SUB!!',.34,RG(),3.56,4.44)],kind='sub',n=5,k=1.3,ts=2.45,dt=.08,org=(-89.0,-8.0,2,4.8,4.0),vals=['5'],tv=2.78,num=(-86.5,-3.8),ns=.70,ne=4.46)],(4.52,'1 : 2',.70,1))
# ================================================================ STRATEGY: the desert
def g_des():
    desert();r=random.Random(8);rk=mat('rkk',(.42,.20,.09),.95,noise=6);[sph((r.uniform(-4,4),r.uniform(3,8),.0),(r.uniform(.12,.35),)*3,rk,None,seg=10) for _ in range(14)];a=chl((0,.55,0),0,'smirk',.96);T=emp((.15,2.6,-9));tank2(T,mat('tkp',(.30,.28,.14),.6),.66,1);FC=emp((0,-1.05,.55),T);ey=[]
    for d in(-1,1): sph((d*.24,0,.22),(.17,.10,.19),mat('eyew',(.95,.95,.95),.12),FC);ey.append(sph((d*.22,-.085,.18),(.07,.035,.08),BLK(),FC,seg=14))
    tg=emp((0,-.05,-.06),FC);sph((0,-.06,-.16),(.13,.06,.26),mat('tng',(.90,.22,.25),.4),tg,seg=18);b=per((-.62,.9,-9),.2,'flat',.90);SB=sweat(b);SA=sweat(a);ST=[sph((0,0,-9),(.1,)*3,mat('stm',(.95,.93,.9),.95,alpha=.35),None,seg=12) for _ in range(12)];sn=sph((1.9,12,5.2),(.75,)*3,mat('snn',(1,.80,.20),.4,emit=5),None,seg=28);H=hud(("CHILE'S SECRET WEAPON",.195,INK(),.05,1.42),('THE DESERT!!',.37,RDK(),1.50,2.60),('SUPER DRY...',.36,INK(),2.66,4.36),('THIRSTY TANK',.32,RDK(),4.42,5.50),('THIRSTY YOU',.34,RDK(),5.56,6.10),('ALL COOKED!!!',.33,RDK(),6.15,99),y=1.0)
    def u(p,t):
        o=t>4.35;z=sm(4.2,4.55,t);q=.5+.5*sin(t*10)
        if t<1.5: a.pose(la=(1.3,-.35),ra=(1.3,-.35),le=.9+.2*q,re=.9+.2*q,brow=-.5,lid=.25,lean=.15,look=(.5*sin(t*3),0))
        elif not o: a.pose(la=(1.6,.9),ra=(1.6,.9),le=.3,re=.3,brow=.5)
        else: a.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.9,lid=.45,lean=.18)
        a.root.location=(mix(0,.72,z),mix(.55,.75,z),0);a.idle(1.);a.mouth('smirk' if t<1.4 else 'grin' if not o else 'open');b.root.location=(-.72,.75,0) if o else (0,0,-9);b.pose(la=(.3,.1),ra=(1.9+.15*sin(t*6),.35),le=.3,re=1.9,brow=.9,lid=.4,lean=.2);b.idle(1.);b.mouth('open');T.location=(0,2.5,0) if o else (0,0,-9);T.rotation_euler=(.03*sin(t*9),0,.12*sin(t*2));tg.scale=(1,1,1+.25*sin(t*9));drip(SB,t if o else -9);drip(SA,t if t>6.1 else -9)
        for i,x in enumerate(ST): g=(t*.7+i/12)%1;x.location=(-.95+1.9*((i*.37)%1),.9+.9*((i*.61)%1),1.5+1.1*g) if t>6.1 else (0,0,-9);x.scale=(.06+.14*g,)*3
        sn.scale=(.75*(1+.06*sin(t*6)+(.5 if t>6.1 else 0)),)*3;titles(H,t);camh(mix(mix((0,-1.1,1.55),(.1,-3.0,1.75),sm(1.35,1.75,t)),(0,-3.0,1.60),z),mix((0,.6,1.50),(0,1.2,1.55),sm(1.35,1.75,t)),27,t,.008)
    return u
# ================================================================ PARTNERS
def bolv(loc,rz=0,mood='smirk',k=1.):
    """Bolivia: red, yellow and green jumper, white sailor's hat"""
    c=nat('bol',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('peh',(.02,.014,.010),.45));w=mat('slh',(.95,.95,.96),.7);cyl((0,.02,.66),.34,.14,w,H,r2=.30,bev=.04);tor((0,.02,.62),.35,.05,w,H);return c
def h_call():
    alps();b=per((-.74,.65,0),.25,'smirk',.90);handset(b,1,False);BT=emp((.58,1.35,0));m=mat('hull',(.10,.22,.45),.5);V=[(-.55,.9,.55),(.55,.9,.55),(.60,-.5,.55),(0,-1.2,.66),(-.60,-.5,.55),(-.36,.8,.14),(.36,.8,.14),(.40,-.4,.14),(0,-.85,.20),(-.40,-.4,.14)];me=bpy.data.meshes.new('bt');me.from_pydata(V,[],[(0,1,6,5),(1,2,7,6),(2,3,8,7),(3,4,9,8),(4,0,5,9),(5,6,7,8,9),(4,3,2,1,0)]);me.materials.append(m);o_=bpy.data.objects.new('bt',me);lib.S.collection.objects.link(o_);o_.parent=BT;tube([(-.55,.9,.57),(-.60,-.5,.57),(0,-1.2,.68),(.60,-.5,.57),(.55,.9,.57)],.045,WHT(),BT);cap((.42,.72,.5),(.42,.72,2.62),.03,STEEL(),BT);NB=emp((.10,.68,2.66),BT);NB.rotation_euler=(0,0,.30);box((0,0,0),(.84,.04,.32),WHT(),NB,bev=.03);text('NAVY',(0,-.026,-.075),.22,INK(),NB,ext=.004);[cyl((x,y,.13),.14,.10,BLK(),BT,(0,pi/2,0),bev=.02) for x in(-.48,.48) for y in(-.35,.6)];c=bolv((0,.25,.50),-.1,'grin',.86);c.root.parent=BT;BT.scale=(.92,)*3;dk=[];f=emp((.0,0,0));H=hud(('THE PARTNERS!',.29,INK(),.05,.64),('PERU CALLS BOLIVIA',.235,INK(),.70,1.76),('THEY HAVE A NAVY!',.24,RDK(),1.82,2.70),('BUT NO OCEAN...',.285,INK(),2.76,3.82),('BRO, WHAT?!',.38,RDK(),3.88,99),y=1.0)
    def u(p,t):
        o=t>2.95;ca=.7<t<1.7;BT.location=(mix(3.2,.56,ease((t-1.45)/.45)),1.35,.03*abs(sin(t*12))*(t<2.2));BT.rotation_euler=(0,0,-.30)
        b.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.4,look=(.6,.1)) if t<3.85 else b.pose(la=(1.5,.8),ra=(2.05,-.30),le=1.0,re=1.95,brow=.95,look=(.8,0));b.idle(1.);b.mouth('open' if (ca and sin(t*14)>0) or t>3.85 else 'flat' if o else 'grin')
        c.pose(la=(.3,.1),ra=(2.25,-.35),le=.3,re=2.0,brow=.2) if not o else c.pose(la=(.3,.1),ra=(1.9,.2),le=.3,re=2.1,brow=.7,look=(.9*sin((t-2.9)*4),0)) if t<3.85 else c.pose(la=(1.0,.8),ra=(1.0,.8),le=1.3,re=1.3,brow=.9);c.idle(1.);c.mouth('grin' if not o else 'flat')
        titles(H,t);camh(mix((-1.0,-2.0,1.4),(0,-3.0,1.65),sm(1.2,1.8,t)),mix((-.6,.8,1.45),(0,1.1,1.50),sm(1.2,1.8,t)),27,t,.007)
    return u
# ================================================================ PLOT TWIST: 1879 (quiet)
def dusk():
    W_((.10,.11,.22),.9,(.80,.45,.28));clouds(18,10,5,(.55,.38,.40));light((3.5,6,3.5),(0,1,1),420,1.2,(1,.60,.35));light((-3,-3.5,3.5),(0,1,1.2),330,.8,(.65,.75,1));return Sea(cy=10,w=46,d=44,amp=.05,col=(.02,.07,.14))
def oldship(k=1.):
    """wooden three-master, bow toward -x"""
    e=emp((0,0,0));e.scale=(k,)*3;m=mat('owd',(.13,.07,.035),.8,noise=8);V=[(-1.7,0,.62),(-1.0,-.34,.50),(1.2,-.34,.50),(1.45,0,.58),(1.2,.34,.50),(-1.0,.34,.50),(-1.2,0,-.2),(-.9,-.2,-.2),(1.1,-.2,-.2),(1.1,.2,-.2),(-.9,.2,-.2)];me=bpy.data.meshes.new('os');me.from_pydata(V,[],[(0,1,7,6),(1,2,8,7),(2,3,8),(3,4,9),(3,9,8),(4,5,10,9),(5,0,6,10),(0,5,4,3,2,1)]);me.materials.append(m);o=bpy.data.objects.new('os',me);lib.S.collection.objects.link(o);o.parent=e;cap((-1.6,0,.62),(-2.3,0,.85),.03,m,e);s=mat('sal',(.78,.72,.60),.95)
    for x,h in((-.85,1.9),(.05,2.2),(.90,1.7)): cap((x,0,.5),(x,0,h+.3),.035,m,e);[(cap((x,-.42*w,z),(x,.42*w,z),.018,m,e),box((x-.03,0,z-.20*w),(.03,.72*w,.36*w),s,e,bev=.01)) for z,w in((h*.62+.2,1.1),(h+.10,.8))]
    return e
def grau(loc,rz=0,mood='flat',k=1.):
    """generic naval officer of 1879: dark coat, gold epaulettes, cap"""
    c=nat('grn',loc,rz,mood,k);nohair(c);H=c.head;h=mat('peh',(.02,.014,.010),.45);hair0(H,h);n=mat('nvc',(.012,.016,.045),.8);cyl((0,.02,.64),.35,.17,n,H,bev=.03);sph((0,-.30,.57),(.24,.17,.028),BLK(),H);tor((0,.02,.59),.352,.022,GOLD(),H);[sph((d*.33,-.04,.22),(.07,.14,.20),h,H,seg=14) for d in(-1,1)];people.moustache(H,h,1.1);[sph((d*.27,0,1.08),(.11,.10,.05),G(),c.body,seg=14) for d in(-1,1)];[sph((d*.07,-.278,.62+.13*i),(.022,.015,.022),G(),c.body,seg=8) for d in(-1,1) for i in range(4)];return c
def i_war():
    s=dusk();E=oldship(.95);c=grau((-.30,.55,.20),.25,'flat',.94);rl=mat('rlw',(.20,.11,.05),.8,noise=7);box((0,.55,.10),(5,1.5,.20),rl,None,bev=.02);[cap((-2+.5*i,1.15,.18),(-2+.5*i,1.15,.73),.025,rl,None) for i in range(9)];cap((-2.5,1.15,.74),(2.5,1.15,.74),.035,rl,None);SM=smoke(12,(.30,.28,.30),.45);H=hud(('PLOT TWIST...',.33,WE(1.8),.05,.66),('1879',.58,WE(1.8),.72,1.62),('A REAL WAR',.36,WE(1.6),1.68,2.60),('THE SHIP SINKS...',.26,WE(1.6),3.60,4.80),('THEN HE STOPS.',.29,WE(1.6),4.95,99),y=1.0)
    def u(p,t):
        s.set(t*.6);k=sm(3.3,6.0,t);E.location=(1.25,7.2,-.02-.75*k+.03*sin(t));E.rotation_euler=(.05*sin(t*.9),-.22*k,.25)
        for i,q in enumerate(SM): f=(t*.35+i/12)%1;q.location=(1.4+.4*sin(i*2)+.5*f,7.4,.9+2.0*f-.4*k);q.scale=(.14+.36*f,)*3
        (c.pose(la=(.2,.05),ra=(1.5,.10),le=.1,re=.3,brow=-.1,look=(.6,.1)) if t<3.3 else c.pose(la=(.2,.05),ra=(.2,.05),le=.1,re=.1,brow=.7,lid=.15,look=(.6,0)));c.root.rotation_euler=(0,0,mix(.25,1.0,sm(3.0,3.5,t)*(1-sm(4.9,5.2,t))));c.idle(.6);c.mouth('flat');titles(H,t);camh(mix((-.9,-2.5,1.5),(.15,-2.9,1.80),ease(p)),(0,1.1,1.66),27,t,.004)
    return u
def i_save():
    s=dusk();B=emp((-.25,1.15,0));m=mat('rbw',(.34,.19,.08),.8,noise=7);V=[(-1.15,0,.46),(-.7,-.44,.36),(.8,-.44,.36),(1.05,0,.42),(.8,.44,.36),(-.7,.44,.36),(-.8,0,-.15),(-.5,-.25,-.15),(.7,-.25,-.15),(.7,.25,-.15),(-.5,.25,-.15)];me=bpy.data.meshes.new('rb');me.from_pydata(V,[],[(0,1,7,6),(1,2,8,7),(2,3,8),(3,4,9),(3,9,8),(4,5,10,9),(5,0,6,10)]);me.materials.append(m);o=bpy.data.objects.new('rb',me);lib.S.collection.objects.link(o);o.parent=B;tube([(-1.15,0,.47),(-.7,-.44,.37),(.8,-.44,.37),(1.05,0,.43),(.8,.44,.37),(-.7,.44,.37),(-1.15,0,.47)],.035,mat('rbd',(.20,.10,.04),.8),B);a=grau((.28,.05,-.10),.5,'flat',.80);a.root.parent=B;L=[]
    bk=mat('blk2',(.45,.10,.08),.95,noise=12)
    for i,(x,mm) in enumerate(((-.42,'smirk'),(.95,'flat'))):
        c=nat('slr',(0,0,-9),0,mm,.74);nohair(c);hz=mat('shz%d'%i,((.05,.025,.012),(.16,.07,.02))[i],.5);hair0(c.head,hz);sph((0,-.03,.60),(.36,.34,.17),hz,c.head,seg=26);L.append(c)
    bl=emp((0,.02,0),L[0].body);tor((0,0,1.0),.22,.10,bk,bl);cyl((0,.02,.76),.33,.50,bk,bl,r2=.24,bev=.05);H=hud(('HE SAVES THE ENEMY',.225,WE(1.8),.20,1.95),('RESPECT.',.46,Y_(2.2),2.04,99),y=1.0)
    def u(p,t):
        s.set(t*.6);z=.05+.03*sin(t*1.4);B.location=(-.25,1.15,z);B.rotation_euler=(.02*sin(t*1.2),.025*sin(t*1.5),0);q=sm(.4,1.6,t);L[0].root.parent=B;L[0].root.location=(-.50,.05,-.12);L[0].root.rotation_euler=(0,0,.2);L[0].pose(la=(1.2,-.35),ra=(1.2,-.35),le=1.5,re=1.5,brow=.7,look=(.5,0))
        x=mix(1.02,.72,q);L[1].root.location=(x,.62,mix(-.95,-.50,q)+z);L[1].root.rotation_euler=(0,-.10,-.7);L[1].pose(la=(2.0,-.1),ra=(1.9,-.1),le=.2,re=.2,brow=.8,look=(-.7,.3));a.pose(la=(1.25+.1*sin(t*2),.15),ra=(.5,.2),le=.1,re=.4,brow=.5,lean=.22*(1-q),look=(.7,-.4) if t<3. else (0,0));[c.idle(.6) for c in(a,L[0],L[1])];a.mouth('flat' if t<3. else 'smirk');L[0].mouth('smirk');L[1].mouth('flat' if t<2.4 else 'smirk');titles(H,t);camh(mix((.9,-1.9,1.1),(.05,-2.9,1.45),ease(t/2.5)),(0,1.0,1.22),27,t,.004)
    return u
def j_end():
    s=dusk();W=emp((0,.9,.05));g=mat('wrg',(.05,.20,.05),.95,noise=14);tor((0,0,.03),.34,.10,g,W);[sph((.34*cos(a),.34*sin(a),.12),(.085,.085,.06),(RED(),WHT(),mat('wrb',(.10,.22,.60),.6))[i%3],W,seg=12) for i,a in enumerate([k_*2*pi/12 for k_ in range(12)])];H=hud(('NEVER AGAIN',.34,WE(1.7),.25,99),y=.96)
    def u(p,t): s.set(t*.5);W.location=(.02*sin(t),.9+.03*t,.05+.02*sin(t*1.3));W.rotation_euler=(.04*sin(t),.04*sin(t*.9),.1*t);titles(H,t);camh(mix((.1,-1.9,1.35),(0,-2.3,1.5),ease(p)),(0,1.3,.95),27,t,.003)
    return u
def m_end(): return D.end(.50,1.62,2.24,2.58)
CUTS=[(0,a_town,'cut'),(3.05,a_drink,'whip'),(6.98,a_map,'whip'),(11.65,b_vs,'cut'),(12.84,b_who,'cut'),(14.68,b_beef,'cut'),(17.11,c_sold,'whip'),(23.50,d_jets,'whip'),(29.78,d_ship,'cut'),(33.83,e_sub,'whip'),(39.38,g_des,'whip'),(46.76,h_call,'whip'),(51.48,i_war,'black'),(57.70,i_save,'cut'),(60.70,j_end,'cut'),(62.72,m_end,'whip')]
END=66.8
