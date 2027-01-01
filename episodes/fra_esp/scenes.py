"""France vs. Spain, a friendly debate on the 3D flag map: the village of Lijar that declared war on France in 1883 and signed peace in 1983 without one shot, soldiers, tanks, tourists, the Pyrenees, NATO, Pheasant Island that changes its owner every six months, and August 1944, when Spanish soldiers were among the first to roll into Paris. The last part is quiet. Generic figures."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;esp=_load('ita_esp','ita_esp/scenes.py').esp;_du=_load('duel','duel.py');casas=_du.casas;flg=_du.flg;car_=_load('tur_ger','tur_ger/scenes.py').car_;soldier=_load('us_world','us_world/scenes.py').soldier;_g=_load('gbr_ger','gbr_ger/scenes.py');puffs=_g.puffs;pig_=_load('india_2v1','india_2v1/scenes.py').pig_;tank2=_load('usa_europe','usa_europe/scenes.py').tank2;eiffel=_load('mona_lisa','mona_lisa/scenes.py').eiffel
NAT.update(tr1=('ryr',0),tr2=('bwb',0),tr3=('ggg',0),tr4=('sws',0),tr5=('yry',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);FRT=lambda:mat('frt',(.42,.66,1),.4,emit=2.3);EST=lambda:mat('est',(1,.76,.10),.4,emit=2.1)
A_=dict(n='France',t='FRANCE',h=.46,flag=('fr',{'panel':1}),f=fra,at=(2.4,47.0),view=(2.8,45.6,6.4,.76,-.05),num=(-4.4,45.3),col=FRT,pc='b',tk=(.18,.24,.30),k=.74,win=3.2)
B_=dict(n='Spain',t='SPAIN',h=.56,flag=('es',{'panel':2}),f=esp,at=(-3.0,40.5),view=(-3.6,39.9,6.3,.76,.05),num=(-3.9,34.6),col=EST,pc='r',tk=(.42,.34,.14),k=.70,win=3.1)
PYR=((-1.3,43.02,.20),(-.5,42.85,.28),(.25,42.72,.34),(1.0,42.66,.33),(1.75,42.55,.28),(2.4,42.45,.22))
D=Duel(A_,B_,(-12,12,34,52.5),.42,43.5,PYR)
def tourist(i,loc,rz=0,mood='grin',k=.9,cam=True):
    """holiday guest: straw hat, sunglasses, camera on the belly"""
    c=nat('tr%d'%(i%5+1),loc,rz,mood,k);H=c.head;s=mat('stw',(.80,.60,.28),.95,noise=20);cyl((0,.01,.58),.53,.04,s,H,bev=.015);cyl((0,.02,.70),.31,.22,s,H,bev=.05);tor((0,.02,.62),.315,.03,mat('bnd%d'%(i%3),((.60,.03,.03),(.03,.15,.50),(.05,.35,.12))[i%3],.7),H)
    [(cyl((d*.145,-.375,.30),.105,.03,mat('sgl',(.01,.01,.014),.12),H,(pi/2,0,0),v=24)) for d in(-1,1)];cap((-.05,-.385,.31),(.05,-.385,.31),.012,BLK(),H)
    if cam: box((0,-.33,.80),(.24,.12,.16),BLK(),c.body,bev=.02);cyl((0,-.41,.80),.055,.06,STEEL(),c.body,(pi/2,0,0),bev=.01);tube([(-.13,-.30,.87),(-.20,-.12,1.10),(.20,-.12,1.10),(.13,-.30,.87)],.012,BLK(),c.body)
    return c
def beard(c,k=1.):
    w=mat('brd',(.85,.85,.87),.95,noise=20);e=emp((0,-.30,.08),c.head);[sph((x,-.02,z),(r,.08,r*1.15),w,e,seg=16) for x,z,r in((-.15,.02,.11),(.15,.02,.11),(0,-.05,.15),(-.08,-.14,.12),(.08,-.14,.12),(0,-.26,.12),(0,-.38,.08))];return e
# ================================================================ HOOK: the village at war
def a_vil():
    daysky((.25,.52,.92));hl=mat('hl2',(.40,.33,.14),.95,noise=8);sph((0,4.6,-1.2),(5.5,3.4,1.75),hl,None,seg=40);box((0,1,-.06),(20,9,.12),mat('dst2',(.52,.40,.22),.95,noise=8),None,bev=0);v=casas(None,1.15,False,2,16);v.location=(.35,3.6,.45);v2=casas(None,1.0,False,6,11);v2.location=(-1.9,2.9,.20);v3=casas(None,1.0,False,9,11);v3.location=(2.2,2.8,.15);c=esp((0,.85,0),0,'open',.95)
    P_=emp((0,-.36,.86),c.body);box((0,0,0),(.62,.02,.44),PAP(),P_,bev=.008);text('WAR!',(0,-.016,-.06),.20,RDK(),P_,ext=.004);B=beard(c);yr=[(1883+i*5,2.95+.062*i) for i in range(21)];H=hud(('ONE TINY VILLAGE',.255,INK(),.05,1.50),('WAR ON FRANCE?!',.27,RDK(),1.56,2.90),('1883',.72,INK(),2.96,3.22),('1913',.72,INK(),3.23,3.50),('1943',.72,INK(),3.51,3.78),('1983',.72,INK(),3.79,4.50),('100 YEARS!!!',.37,RDK(),4.55,99),y=1.0)
    light((-4,-5,6),(0,1,1),950,1.,(1,.92,.76))
    def u(p,t):
        o=t>1.5;k=ease((t-3.0)/1.1);B.scale=(k+.001,k+.001,k+.001);hid(B,t<2.98)
        (c.pose(la=(1.05,-.22),ra=(1.05,-.22),le=.75,re=.75,brow=-.5,look=(0,-.3)) if not o else c.pose(la=(1.1,-.20),ra=(2.5+.3*sin(t*15),.2),le=.8,re=.2,brow=-.9 if t<4.5 else .9,lid=.1));c.root.location.z=.07*abs(sin(t*9))*(1.5<t<2.9);c.idle(1.);c.mouth('open' if sin(t*15)>-.3 and t<4.5 else ('open' if t>4.5 else 'flat'));titles(H,t);z=sm(1.3,1.6,t);camh(mix(mix((1.4,-5.0,3.0),(.5,-3.6,2.2),ease(t/1.3)),(0,-2.35,1.60),z),mix((0,2.2,1.15),(0,.85,1.48),z),28,t,.008+.05*math.exp(-abs(t-4.55)*8))
    return u
def a_zero():
    daysky((.25,.52,.92));box((0,1,-.06),(20,12,.12),mat('dst2',(.52,.40,.22),.95,noise=8),None,bev=0);hl=mat('hl2',(.40,.33,.14),.95,noise=8);[sph((x,9,-.6),(w,2,h),hl,None,seg=30) for x,w,h in((-3,4,1.9),(3,5,2.3))];v=casas(None,.9,False,2,11);v.location=(-.2,5.2,0);bk=mat('can',(.06,.06,.07),.45,.5);wd=mat('wdc',(.30,.16,.06),.8,noise=6);C_=emp((.45,1.35,0),None,(0,0,-.55));BR=emp((0,0,.62),C_,(-.25,0,0));lathe([(.01,-.72),(.24,-.68),(.25,-.3),(.20,.3),(.18,.80),(.22,.84),(.22,.92),(.12,.92),(.11,.60),(.01,.58)],bk,BR,28).rotation_euler=(pi/2,0,0);box((0,.35,.35),(.30,1.2,.16),wd,C_,bev=.03)
    for d in(-1,1): tor((d*.30,0,.36),.32,.045,wd,C_,(0,pi/2,0));[cap((d*.30,0,.36),(d*.30,.30*cos(a),.36+.30*sin(a)),.022,wd,C_) for a in[i*pi/4 for i in range(8)]]
    w=mat('cob',(.92,.92,.95),.6,alpha=.75);[cap((0,-.93,0),(.20*cos(a),-.93,.20*sin(a)),.006,w,BR) for a in[i*pi/4 for i in range(8)]];[tor((0,-.935,0),r_,.005,w,BR,(pi/2,0,0)) for r_ in(.07,.13,.18)];pg,ph=pig_(BR,.72);pg.location=(0,.10,.20);c=esp((-.72,1.25,0),.35,'flat',.90);B=beard(c);Z=[text('Z',(0,0,-9),.22,INK(),None,ext=.01) for _ in range(3)];H=hud(('HOW MANY SHOTS?',.265,INK(),.05,1.28),('ZERO.',.68,RDK(),1.35,99),y=1.0);light((-4,-5,6),(0,1,1),950,1.,(1,.92,.76))
    def u(p,t):
        o=t>1.3;ph.rotation_euler=(.25*max(0,sin(t*9)),0,.6*sin(t*2.4));c.pose(la=(.3,.1),ra=(.3,.1),le=.3,re=.3,brow=.1,lid=.55 if not o else 0,look=(.7,0));c.idle(1.);c.mouth('flat' if not o else 'smirk')
        for i,z in enumerate(Z): f=(t*.7+i/3)%1;z.location=(-.45+.25*f,.9,1.75+.45*f) if not o else (0,0,-9)
        titles(H,t);k=sm(1.2,1.45,t);camh(mix(mix((1.1,-2.1,1.1),(.1,-2.7,1.45),ease(t/1.)),(.1,-1.5,1.25),k),mix((0,1.2,1.15),(.18,1.2,1.10),k),28,t,.006)
    return u
def b_vs(): return D.vs(.05,.84,.60)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.05,.70),('JUST A SCENARIO',.29,WE(2.),.76,99)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.18),[dict(i=1,t=0,tt=[('SPAIN',.56,EST(),1.24,2.84)],kind='pawn',n=18,d=.34,ps=.80,ts=1.4,dt=.035,vals=['40,000','80,000','120,000'],tv=2.2,ns=.42,ne=2.9),dict(i=0,t=2.96,tt=[('FRANCE',.46,FRT(),2.98,4.58)],kind='pawn',n=30,d=.34,ps=.80,ts=3.1,dt=.030,vals=['70,000','140,000','200,000'],tv=3.95,ns=.42,num=(5.0,38.1),ne=4.62)],(4.66,'1 : 0 FRANCE',.36,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,.98),[dict(i=0,t=0,tt=[('FRANCE',.46,FRT(),1.04,2.70)],kind='tank',n=12,d=.55,k=1.25,ts=1.3,dt=.06,vals=['50','120','200'],tv=2.1,ns=.52,ne=2.72,num=(6.2,41.5)),dict(i=1,t=2.82,tt=[('SPAIN',.56,EST(),2.86,4.62)],kind='tank',n=18,d=.48,k=1.25,ts=3.0,dt=.05,vals=['100','200','300'],tv=3.8,ns=.62,ne=4.66)],(4.72,'1 : 1',.70,1))
def e_march():
    """the third army: holiday guests in step"""
    daysky((.20,.50,.95));box((0,3,-.06),(20,16,.12),mat('snd3',(.78,.62,.38),.95,noise=8),None,bev=0);S_=box((0,17,-.02),(60,14,.06),mat('se3',(.02,.30,.42),.15),None,bev=0);T=[(tourist(0,(0,.9,0),0,'grin',.95),0)]+[(tourist(i+1,(x,y,0),0,'grin',.84,i<4),i+1) for i,(x,y) in enumerate(((-.95,1.9),(.95,1.9),(0,2.6),(-1.5,3.2),(1.5,3.2),(-.6,3.9),(.75,4.0)))];UM=emp((0,0,0));um=mat('umr',(.85,.06,.05),.7);H=hud(('ROUND 3...',.40,Y_(2.3),.05,.60),('TOURISTS?!',.43,RDK(),.66,1.50),('YES. TOURISTS.',.32,INK(),1.56,99),y=1.0);light((-4,-5,6),(0,1.5,1),950,1.,(1,.92,.76))
    fl=flg('xx',None,1.,2.0) if False else None
    def u(p,t):
        for c,i in T:
            q=t*8;b=c.root;x0=b.location.x;b.location.z=.07*abs(sin(q));b.rotation_euler=(0,.05*sin(q),0)
            c.pose(la=(.45+.55*sin(q),.1),ra=((.45-.55*sin(q)),.1) if i or t<1.5 else (2.45,-.30),le=.4,re=.4 if i or t<1.5 else 1.75,brow=.2);c.idle(1.);c.mouth('grin')
        titles(H,t);camh(mix((.9,-2.1,.7),(0,-2.7,1.65),ease(t/1.6)),(0,1.3,mix(1.45,1.50,ease(t/1.6))),29,t,.010+.02*abs(sin(t*8)))
    return u
def e_tour(): return D.count(('SPAIN',.56,EST(),.05,2.05),[dict(i=1,t=0,tt=[],kind='pawn',n=42,d=.24,ps=.62,ts=.15,dt=.028,vals=['30 MILLION','60 MILLION','97 MILLION'],tv=.85,ns=.42,ne=2.1),dict(i=0,t=2.16,tt=[('FRANCE',.46,FRT(),2.18,3.0),('FRANCE WINS!!',.34,Y_(2.3),3.06,99)],kind='pawn',n=70,d=.235,ps=.62,ts=2.3,dt=.018,vals=['40 MILLION','80 MILLION','102 MILLION'],tv=3.0,ns=.29,num=(4.1,38.2))])
def e_wc():
    """a very long queue for one little door"""
    daysky((.20,.50,.95));box((0,5,-.06),(24,24,.12),mat('snd3',(.78,.62,.38),.95,noise=8),None,bev=0);W=emp((.92,1.25,0));b_=mat('wcb',(.03,.22,.52),.6);box((0,0,1.05),(1.0,1.0,2.1),b_,W,bev=.05);box((0,0,2.16),(1.12,1.12,.14),WHT(),W,bev=.03);DR=emp((-.36,-.52,0),W);box((.36,0,1.02),(.74,.05,1.76),mat('wcd',(.80,.82,.84),.5),DR,bev=.02);sph((.62,-.05,1.0),(.045,)*3,STEEL(),DR,seg=12);text('WC',(.36,-.035,1.42),.30,INK(),DR,ext=.005)
    Q=[]
    for i in range(12): y=1.0+.80*i;x=-.22-.30*i+.18*sin(i*1.3);Q.append((tourist(i,(x,y,0),.35,'flat',.84,i<4),i))
    SW=sweat(Q[0][0]);H=hud(('NOT AN ARMY...',.33,INK(),.05,1.16),('THE TOILET LINE!',.29,RDK(),1.22,2.62),('2 : 1',.70,INK(),2.68,99),y=1.0);light((-4,-5,6),(0,1.5,1),950,1.,(1,.92,.76))
    def u(p,t):
        for c,i in Q:
            f=t*13+i;c.root.rotation_euler=(0,.09*sin(f),.35);c.pose(la=(.75,-.42),ra=(.75,-.42),le=.9,re=.9,brow=.9,look=(.6*sin(t*2+i),0));c.idle(1.);c.mouth('flat' if sin(f*.5)>0 else 'open')
        W.rotation_euler=(0,.025*sin(t*34)*(t>1.2 and t<2.6),0);drip(SW,t);titles(H,t);k=sm(.95,1.30,t);camh(mix(mix((-.3,-1.5,1.5),(-.2,-1.75,1.5),ease(t/1.)),(-.1,-3.0,2.5),k),mix((-.20,1.0,1.42),(0,1.7,1.12),k),29,t,.009)
    return u
# ================================================================ STRATEGY
def g_wall():
    M=D.map(1) if False else D.map();F=D.figs(M);M.peaks([(a,b,c*1.5) for a,b,c in PYR]);r=random.Random(4);P=[];n=26
    for s_ in(0,1):
        for i in range(n): P.append((pawn('br'[s_],(0,0,-9),.55),s_,i%2,i/n,r.uniform(-.14,.14)))
    AR=[sph((0,0,-9),(.05,)*3,Y_(3.),None,seg=10) for _ in range(20)];a=(M.P(-.4,43.6,.1),7.6,.86,0);b=(M.P(.6,42.9,.22),3.9,.60,.10);H=hud(('THE STRATEGY',.31,Y_(2.3),.05,.62),('A GIANT WALL',.34,WE(2.),.68,2.84),('ONLY 2 WAYS...',.32,Y_(2.3),2.90,4.0),('SQUEEZE!!',.44,RG(),4.06,99),y=1.0);E=((-1.95,43.36),(3.02,42.42))
    def u(p,t):
        for o,s_,e,f,j in P:
            X,Y=E[e];k=max(0,min(1,(t-2.75-f*.5)/1.7))
            sx,sy=(1.6+1.7*(f-.5)*3,46.2+j*6) if s_==0 else (-1.6+1.5*(f-.5)*3,40.0+j*6);ey=Y+(.55 if s_==0 else -.55)*(1-.25*f)+1.5*(1 if s_==0 else -1)*f;ex=X+.35*j*3+(.25 if e==0 else -.25)
            o.location=M.P(mix(sx,ex,ease(k)),mix(sy,ey,ease(k)),M.top+.06*abs(sin(t*15+f*20)))
            o.scale=(.55*pops(t,2.55+.01*f*n,9)+.001,)*3
        for c in F: cross_(c);c.idle(1.);c.mouth('flat' if t<2.8 else 'open')
        titles(H,t);v=fly((a[0],a[1]*(1.3-.3*ease(t/.6)),a[2],a[3]),b,(t-.60)/.6,1.) if t<2.7 else fly(b,(M.P(.5,43.1,.1),5.6,.84,0),(t-2.7)/.5,1.);look(*v,t=t,amt=.008)
    return u
def g_jam():
    daysky((.30,.56,.92));r=mat('rd',(.13,.13,.14),.9,noise=6);box((0,6,-.06),(5.0,30,.12),r,None,bev=0);g=mat('gr4',(.14,.34,.08),.95,noise=8);[box((d*8,6,-.03),(11,30,.14),g,None,bev=0) for d in(-1,1)];[cyl((d*4.3,7+2.5*i,1.5),2.2,4.2,mat('gpk',(.30,.27,.25),.95,noise=8),None,v=7,r2=.05) for d in(-1,1) for i in range(3)];[cyl((d*4.3,7+2.5*i,2.85),.82,1.5,mat('gsn',(.92,.94,.97),.8),None,v=7,r2=.02) for d in(-1,1) for i in range(3)];V=[]
    for i,(x,y,kd) in enumerate(((-.85,1.5,0),(.85,1.3,1),(-.85,4.3,1),(.85,4.1,0),(-.85,7.,0),(.85,6.8,1),(0,9.6,0))):
        if kd: e=emp((x,y,0));tank2(e,mat('tkj%d'%(i%2),((.18,.24,.30),(.42,.34,.14))[i%2],.6),.62,1)
        else: e=car_(None,.92,((.10,.30,.62),(.60,.08,.05),(.08,.35,.14))[i%3]);e.location=(x,y,0)
        V.append((e,x,y,i))
    BP=[text('BEEP!',(0,0,-9),.26,RDK(),None,ext=.02) for _ in range(5)];H=hud(('TRAFFIC JAM!',.37,RDK(),.05,99),y=1.0);light((-4,-5,6),(0,1.5,1),950,1.,(1,.92,.76))
    def u(p,t):
        for e,x,y,i in V: e.location=(x,y,.025*abs(sin(t*26+i)));e.rotation_euler=(.03*sin(t*15+i*2),0,0)
        for i,b in enumerate(BP): f=(t*1.9+i*.37)%1;b.location=((-.9,.75,-.2,.95,-.7)[i],1.0+1.1*(i%3),1.5+.4*f);b.scale=(.26*min(1,f*5)*(1 if f<.75 else .01),)*3
        titles(H,t);camh(mix((.2,-2.6,1.9),(0,-3.0,2.4),ease(t/1.2)),(0,2.2,1.25),30,t,.014)
    return u
# ================================================================ PARTNERS
def h_nato():
    W_((.03,.07,.20),.8,(.18,.24,.46));floor((.07,.10,.20),.35);box((0,3.0,2),(9,.1,6),mat('wl9',(.04,.10,.30),.85),None,bev=0);text('NATO',(0,2.85,2.15),.58,WE(1.6),None,ext=.02);a=fra((.70,.95,0),-.1,'flat',.90);b=esp((-.70,.95,0),.1,'open',.88);DA=box((.70,.42,.34),(1.05,.40,.68),mat('dk5',(.28,.15,.07),.6),None,bev=.03);DB=box((-.70,.42,.34),(1.05,.40,.68),mat('dk5',(.28,.15,.07),.6),None,bev=.03);HB=handset(b,-1,False);HA=handset(a,1,False);PH=emp((.70,.38,.72));box((0,0,.06),(.34,.24,.12),RED(),PH,bev=.03);RH=cap((-.15,-.02,.18),(.15,-.02,.18),.04,RED(),PH)
    light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));SW=sweat(b);H=hud(('THE PARTNERS!',.29,WE(2.),.05,.98),('SPAIN CALLS NATO!',.25,EST(),1.04,2.06),('FRANCE: "HELLO?"',.255,FRT(),2.12,2.84),('AWKWARD...',.37,RG(),2.90,99),y=1.05)
    def u(p,t):
        r_=1.1<t<2.1;w=t>2.85;PH.location=(.70+.02*sin(t*60)*r_,.38,.72+.03*abs(sin(t*30))*r_);hid(RH,t>2.1);hid(HA,t<2.1)
        b.pose(la=(2.05,-.30),ra=(.5,.1) if t<2.1 else (1.0,.5),le=1.95,re=.5,brow=.3 if not w else .95,look=(0,.1) if not w else (.95,0));a.pose(la=(.6,-.1),ra=(2.05,-.30) if t>2.1 else (.6,-.1),le=.9,re=1.95 if t>2.1 else .9,brow=.1 if not w else .8,look=(0,-.5) if t<2.1 else ((0,0) if not w else (-.95,0)))
        f=sm(2.8,3.0,t);b.root.rotation_euler=(0,0,mix(.1,.45,f));a.root.rotation_euler=(0,0,mix(-.1,-.45,f));[c.idle(1.) for c in(a,b)];b.mouth('open' if t<2.0 and sin(t*15)>-.2 else 'flat');a.mouth('open' if 2.1<t<2.8 and sin(t*15)>-.2 else 'flat');drip(SW,t if w else -9);titles(H,t);k=sm(2.0,2.2,t)*(1-sm(2.75,2.9,t));camh(mix(mix((-.9,-2.5,1.5),(0,-3.0,1.75),ease(t/1.)),(.45,-2.0,1.62),k),mix((-.1,.95,1.48),(.55,.95,1.50),k),28,t,.007)
    return u
# ================================================================ PLOT TWIST: Pheasant Island
def i_isl():
    daysky((.28,.55,.92));S=Sea(cy=12,w=46,d=40,amp=.025,col=(.04,.20,.16));g=mat('isl5',(.16,.38,.09),.95,noise=8);sph((0,1.7,-.42),(1.75,1.25,.60),g,None,seg=40);tg=mat('tre',(.06,.24,.05),.95,noise=10);[(cap((x,y,.05),(x,y,.7),.05,OAK(),None),sph((x,y,1.0),(.32,.30,.42),tg,None,seg=16)) for x,y in((-1.1,2.3),(1.15,2.35),(-.55,2.75),(.65,2.75))];[box((d*9,7,-.1),(9,18,.9),g,None,bev=.3) for d in(-1,1)];[sph((d*(5.5+1.5*i),8+2*i,.5),(1.,.9,.9),tg,None,seg=16) for d in(-1,1) for i in range(3)];FE=flg('es',None,1.,2.35);FF=flg('fr',None,1.,2.35);[setattr(f,'location',(0,1.95,.12)) for f in(FE,FF)] if not isinstance(FE,tuple) else [setattr(f[0],'location',(0,1.95,.12)) for f in(FE,FF)]
    rE=FE[0] if isinstance(FE,tuple) else FE;rF=FF[0] if isinstance(FF,tuple) else FF;a=esp((0,1.25,.14),0,'grin',.78);b=fra((0,1.25,.14),0,'grin',.78);SC=[]
    for c,q in((a,(.50,.05,.04)),(b,(.05,.12,.42))): e=emp((0,-.05,-.62),c.arm[1]);box((0,0,0),(.42,.15,.32),mat('sui%d'%int(q[0]*99),q,.6),e,bev=.04);cap((-.08,0,.19),(.08,0,.19),.02,BLK(),e);SC.append(e)
    H=hud(('PLOT TWIST!',.38,RDK(),.05,.92),('THEY SHARE THIS?!',.25,INK(),.98,2.52),('6 MONTHS: SPAIN',.28,RDK(),2.58,3.40),('6 MONTHS: FRANCE',.265,mat('bdk',(.02,.08,.45),.7),3.46,4.26),('DIVORCED PARENTS',.25,INK(),4.32,99),y=1.0);light((-3.5,-4,5),(0,1.5,1),800,1.,(1,.92,.76))
    def u(p,t):
        S.set(t);sp=t<3.44;hid(rE,(not sp and t<4.3) or t<2.3 or (t>4.3 and sin(t*9)<0));hid(rF,(sp) or (t>4.3 and sin(t*9)>=0));e1=ease((t-2.35)/.3);e2=ease((t-3.42)/.28);d=t>4.3;f=ease((t-4.3)/.25)
        ax=mix(mix(-2.6,0,e1),-2.4,e2) if not d else mix(-1.9,-.62,f);bx=mix(2.6,0,e2) if not d else mix(0,.62,f);hp=lambda e:.28*sin(pi*min(1,max(0,e)))
        a.root.location=(ax,1.25,.14+hp(e1)+hp(e2)*(not d));b.root.location=(bx,1.25,.14+hp(e2)*(not d));a.root.location.z-=9*(t<2.35 or 3.72<t<4.3);b.root.location.z-=9*(t<3.42)
        for c,s_ in((a,1),(b,-1)): (c.pose(ra=(.35,.05),la=(2.5+.25*sin(t*13),.75),le=.15,re=.15,brow=.3) if not d else c.pose(la=(.35,.05),ra=(.9,-.35),le=.15,re=1.5,brow=-.8,lid=.35,look=(-s_*.8,.1)));c.root.rotation_euler=(0,0,0 if not d else -s_*.45);c.idle(1.);c.mouth('grin' if not d else 'flat')
        titles(H,t);k=sm(.85,1.3,t);camh(mix((0,-5.6,4.6),mix((.3,-2.7,1.7),(0,-3.0,1.6),ease((t-2)/3)),k),mix((0,2.2,.0),(0,1.5,1.28),k),29,t,.007)
    return u
# ================================================================ AUGUST 1944 (quiet)
def paris(lit=0.):
    W_((.03,.04,.09),.9,(.20,.17,.24));st=mat('cob2',(.10,.10,.12),.75,noise=14);box((0,8,-.06),(5.4,34,.12),st,None,bev=0);w=mat('ph1',(.34,.31,.28),.9,noise=4);rf=mat('ph2',(.08,.09,.13),.8);O=[]
    for d in(-1,1):
        box((d*3.1,8,-.0),(1.0,34,.14),mat('pvm',(.22,.21,.21),.9),None,bev=.02)
        for i in range(6):
            y=1.5+2.7*i;h=3.0+.4*((i*7)%3);box((d*4.4,y,h/2),(1.9,2.6,h),w,None,bev=.03);box((d*4.4,y,h+.28),(1.7,2.5,.6),rf,None,bev=.12)
            for z in(.75,1.65,2.55):
                for q in(-.65,.65): box((d*3.43,y+q,z),(.05,.44,.62),mat('wsh',(.05,.07,.10),.6),None,bev=.01);O.append((box((d*3.40,y+q,z),(.04,.38,.56),mat('wlt',(1,.66,.28),.4,emit=3.4),None,bev=0),i,z,q))
    eiffel(0,30,1.35) if False else None;m=mat('eif',(.05,.05,.08),.8);T_=emp((0,26,0));[tube([(a*2.0,b*2.0,0),(a*1.15,b*1.15,2.2),(a*.45,b*.45,5.2),(a*.12,b*.12,9.0)],.14,m,T_) for a in(-1,1) for b in(-1,1)];box((0,0,2.2),(2.9,2.9,.25),m,T_,bev=.02);box((0,0,4.4),(1.6,1.6,.2),m,T_,bev=.02);cap((0,0,8.6),(0,0,10.2),.05,m,T_)
    light((-3,-3,5),(0,1.5,1),330,1.4,(.60,.70,1));light((2.5,20,6),(0,2,1),900,2.,(1,.62,.40));return O
def half(p=None,k=1.):
    """old half-track, front toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('hft',(.15,.17,.10),.8,noise=6);box((0,.55,.95),(1.7,2.3,.75),m,e,bev=.05);box((0,-.95,.82),(1.15,1.0,.55),m,e,bev=.06);box((0,-.50,1.42),(1.6,.12,.30),m,e,bev=.02);box((0,-1.48,.78),(.80,.05,.36),BLK(),e,bev=.01);[box((0,-1.50,.66+.08*i),(.78,.04,.025),m,e,bev=0) for i in range(4)];[box((d*.72,-.95,.72),(.40,.95,.08),m,e,bev=.03) for d in(-1,1)];[cyl((d*.72,-1.05,.36),.36,.24,BLK(),e,(0,pi/2,0),bev=.05) for d in(-1,1)];[box((d*.80,.75,.42),(.34,1.9,.62),DST(),e,bev=.22) for d in(-1,1)];[sph((d*.46,-1.50,1.0),(.09,.05,.09),mat('hl9',(1,.90,.65),.3,emit=9),e,seg=14) for d in(-1,1)];star((0,-1.49,1.18),.001,WHT(),e);return e
def j_paris():
    O=paris();[hid(o,not(i==3 and z<1 and q<0 )) for o,i,z,q in O];H=hud(('THE REAL STORY',.28,WE(1.7),.10,1.06),('AUGUST 1944',.37,WE(1.7),1.12,2.46),('PARIS IS WAITING',.255,WE(1.7),2.52,99),y=1.05)
    def u(p,t): titles(H,t);camh(mix((.25,-3.6,1.5),(0,-2.9,1.7),ease(p)),(0,4,1.9),27,t,.003)
    return u
def j_roll():
    O=paris();[hid(o,not(i>=3 and z<1)) for o,i,z,q in O];V=[half(None,.78) for _ in range(3)];S_=[]
    for j,v in enumerate(V): S_+=[soldier((x,y,.62),0,'flat',0) for x,y in(((-.38,.05),(.38,.05),(0,.8)) if j==0 else ((-.3,.1),(.3,.1)))]
    n=0
    for j,v in enumerate(V):
        for _ in range(3 if j==0 else 2): S_[n].root.parent=v;S_[n].root.scale=(.82,)*3;n+=1
    LG=light((0,-1.5,1.2),(0,-3,.2),120,.5,(1,.85,.6));H=hud(('THE FIRST SOLDIERS',.225,WE(1.7),.10,1.30),('MOSTLY SPANISH',.28,WE(1.7),1.36,99),y=1.05)
    def u(p,t):
        for j,v in enumerate(V): v.location=((0,.5,-.4)[j],6.2+4.2*j-1.35*t,.015*abs(sin(t*17+j)))
        for c in S_: c.pose(la=(.8,0),ra=(.8,0),le=.8,re=.8,brow=.4,lid=.1);c.idle(.5);c.mouth('flat')
        titles(H,t);camh(mix((.9,-1.7,1.0),(.5,-1.9,1.3),ease(p)),(0,3.,1.45),29,t,.005)
    return u
def j_close():
    O=paris();[hid(o,(i+int(z*3)+(q>0))%3==0) for o,i,z,q in O];v=emp((0,0,0));m=mat('hft',(.15,.17,.10),.8,noise=6);box((0,.45,.62),(3.4,.10,.80),m,v,bev=.04);box((0,.40,1.04),(3.4,.16,.07),mat('hf2',(.22,.24,.15),.7),v,bev=.02);a=soldier((-.46,1.05,.12),.12,'flat',0);b=soldier((.46,1.05,.12),-.12,'flat',2);c=soldier((0,1.95,.16),0,'flat',0);P_=emp((0,-.05,-.50),a.arm[1]);box((0,0,0),(.24,.015,.18),PAP(),P_,bev=.004);box((0,-.010,0),(.20,.006,.14),mat('pho',(.45,.34,.22),.8),P_,bev=0);h_=mat('phh',(.85,.78,.66),.8);box((0,-.015,-.02),(.08,.004,.06),h_,P_,bev=0);cyl((0,-.015,.03),.06,.04,mat('phr',(.35,.12,.06),.8),P_,(0,0,0),v=4,r2=.005);[setattr(x.root,'scale',(k,)*3) for x,k in((a,.90),(b,.90),(c,.86))];light((-2,-2.5,3),(0,1,1.4),230,.8,(1,.78,.55));H=hud(('THEY LOST THEIR HOME',.205,WE(1.7),.10,1.38),('STILL FOUGHT FOR OTHERS',.180,WE(1.7),1.44,99),y=1.05)
    def u(p,t):
        k=sm(1.3,1.8,t);a.pose(la=(1.35,-.20),ra=(.6,.05),le=.95,re=.6,brow=.7,lid=.15,look=(mix(.2,0,k),mix(-.8,.25,k)));b.pose(la=(.6,.05),ra=(mix(.6,1.4,k),mix(.05,.25,k)),le=.6,re=mix(.6,.2,k),brow=.7,lid=.15,look=(mix(0,-.6,k),0));c.pose(la=(.5,.05),ra=(.5,.05),brow=.5,lid=.12);[x.idle(.5) for x in(a,b,c)];[x.mouth('flat' if t<1.9 else 'smirk') for x in(a,b,c)];v.location=(0,0,.012*sin(t*9));titles(H,t);camh(mix((-.35,-2.3,1.6),(0,-2.5,1.65),ease(p)),(0,1.05,1.42),28,t,.004)
    return u
def j_end():
    O=paris();H=hud(('NEVER AGAIN',.34,WE(1.7),.10,99),y=1.05);[flg(k_,None,.9,2.0) for k_ in()]
    def u(p,t): [hid(o,t<.06*((i*5+int(z*4)+(q>0)*3)%12)) for o,i,z,q in O];titles(H,t);camh(mix((0,-3.0,1.7),(0,-3.5,1.9),ease(p)),(0,4,1.95),27,t,.003)
    return u
def m_end(): return D.end(.55,1.32,2.06,2.46)
CUTS=[(0,a_vil,'cut'),(5.24,a_zero,'whip'),(7.02,b_vs,'whip'),(9.35,b_who,'cut'),(10.84,c_sold,'whip'),(16.48,d_tank,'whip'),(21.92,e_march,'whip'),(25.04,e_tour,'whip'),(29.50,e_wc,'cut'),(33.00,g_wall,'whip'),(37.94,g_jam,'cut'),(39.25,h_nato,'whip'),(42.86,i_isl,'whip'),(48.50,j_paris,'black'),(52.46,j_roll,'cut'),(54.92,j_close,'cut'),(58.30,j_end,'cut'),(59.88,m_end,'whip')]
END=63.2
