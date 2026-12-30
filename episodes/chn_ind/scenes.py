"""China vs. India, a 'who would win?' scenario with the national animals (panda, Bengal tiger). No leaders, no map of the disputed border; the 2020 deaths are one short, quiet line."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
pd=lambda *a,**k:panda(*a,**k)
# ================================================================ HOOK
def a_two():
    alps(True);ridge(5.2,7,9.,(2.2,3.8),4);a=pd((-.56,1.0,0),.75,'flat',.95);b=tiger((.56,1.0,0),-.75,'flat',.95);ln=box((0,.6,.0),(.07,3.4,.02),mat('tpr',(1,.05,.03),.5,emit=1.6),None,bev=0);light((0,3.6,2.6),(0,1,1.2),500,.6,(1,.4,.25));T=[big('2 SUPERPOWERS',(0,.3,2.94),.245,RG(),.03),big('1 BORDER',(0,.3,2.94),.36,Y_(2.3),.03)]
    def u(p,t): [(cross_(c,brow=-.8,lid=.3,lean=-.14,look=(0,0)),c.idle(1.)) for c in(a,b)];T[0].scale=(pops(t,.95) if t<1.75 else .001,)*3;grow(T[1],t,1.80);k=ease(t/1.5);camh(mix((-3.4,-3.0,4.4),(0,-2.7,1.5),k),mix((0,2.6,1.6),(0,.9,1.70),k),mix(24,26,k),t,.010+.05*math.exp(-abs(t-2.0)*8))
    return u
def a_sign():
    alps();ridge(5.2,7,9.,(2.2,3.6),4);b=tiger((.12,1.05,0),0,'open',.98);g=mat('wtp',(.10,.80,.25),.35);w=emp((0,0,0));box((0,0,0),(.42,.10,.13),g,w,bev=.03);box((.12,0,-.14),(.11,.09,.22),g,w,bev=.03);sph((.06,0,.10),(.12,.08,.09),mat('wtk',(1,.55,.05),.3),w,seg=16);cap((-.21,0,.0),(-.30,0,.0),.025,mat('wtk'),w);S_=emp((0,-.05,0));cap((0,0,-.2),(0,0,1.5),.05,STEEL(),S_);cyl((0,-.06,1.55),.62,.05,WHT(),S_,(pi/2,0,0),bev=.01,v=48);tor((0,-.10,1.55),.56,.065,mat('sgr',(.85,.02,.02),.5,emit=.3),S_,(pi/2,0,0));q=box((-.02,-.12,1.58),(.50,.02,.13),BLK(),S_,bev=.02);box((.14,-.12,1.44),(.12,.02,.22),BLK(),S_,bev=.02);cap((-.40,-.15,1.15),(.40,-.15,1.95),.055,mat('sgr'),S_);T=big('NO GUNS ALLOWED!',(0,-.1,2.62),.175,RDK(),.02)
    def u(p,t): k=min(1,t/.42);S_.location.z=mix(3.,-.35,k*k)+.08*math.exp(-max(0,t-.42)*7)*abs(sin(t*30))*(t>.42);S_.location.x=-.40;b.root.location.x=.50;b.pose(la=(2.5,.2),ra=(2.5,.2),le=.2,re=.2,brow=.7,look=(-.5,0));b.idle(1.);j=max(0,t-.42);w.location=(.62+.35*j,.35,1.45+1.9*j-3.2*j*j) if t>.42 else (.62,.45,1.35);w.rotation_euler=(0,j*9,.2);grow(T,t,.50);camh(mix((.8,-2.2,.7),(0,-2.7,1.5),ease(p)),(0,.5,1.62),26,t,.008+.07*math.exp(-abs(t-.44)*9))
    return u
def b_vs():
    ring_();a=pd((-.54,.45,0),.4,'flat',1.0);m=tiger((.54,.45,0),-.4,'flat',1.0);T=[big('CHINA',(-.50,.3,2.66),.27,CHT()),big('INDIA',(.50,.3,2.66),.27,INT()),big('3 BILLION PEOPLE',(0,.3,3.02),.205,WE(1.9),.02),big('WHO WINS?!',(0,.3,3.02),.34,Y_(2.3),.03)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.08);grow(T[1],t,.76);T[2].scale=(pops(t,1.65) if 1.63<t<2.8 else .001,)*3;grow(T[3],t,2.86);a_=mix(.95,0,ease(t/2.6));camh((3.0*sin(a_),.45-3.1*cos(a_),mix(.7,1.65,ease(t/2.6))),(0,.4,1.72),26,t,.012+.05*math.exp(-abs(t-3.15)*8))
    return u
def b_note():
    desk_();e=emp((0,.10,.02));e.rotation_euler=(0,0,.06);box((0,0,0),(1.25,1.45,.012),PAP(),e,bev=0);k=mat('ink',(.03,.04,.10),.6);text('CHINA VS INDIA',(0,.52,.012),.125,k,e,(0,0,0),.002);[box((0,.30-.11*i,.009),(.95-.18*(i%3),.012,.003),k,e,bev=0) for i in range(8)]
    st=[]
    for s,z,r,c in(('SCENARIO',.18,.22,(.80,.03,.03)),('FACTS: REAL',-.30,-.14,(.02,.45,.12))): q=emp((0,z,.03),e);q.rotation_euler=(0,0,r);m=mat('stm%d'%int(c[1]*99),c,.5,emit=.35);[box(p_,s_,m,q,bev=0) for p_,s_ in(((0,.12,0),(1.0,.02,.006)),((0,-.12,0),(1.0,.02,.006)),((.5,0,0),(.02,.26,.006)),((-.5,0,0),(.02,.26,.006)))];text(s,(0,-.0,.004),.145,m,q,(0,0,0),.003);st.append(q)
    light((.3,-1.2,2.4),(0,.1,0),75,.5,(1,.94,.84))
    def u(p,t): [setattr(q,'scale',(mix(3.5,1,ease((t-d)/.12)) if t>d else .001,)*3) for q,d in zip(st,(.40,1.30))];camh(mix((.5,-1.5,1.9),(0,-1.05,2.25),ease(p)),(0,.08,.05),27,t,.004+.05*(math.exp(-abs(t-.52)*12)+math.exp(-abs(t-1.42)*12)))
    return u
# ================================================================ SOLDIERS
def _mass(c,n,x0,x1,y0,dy,k=.62,seed=1): r=random.Random(seed);m=12;return [(pawn(c,(x0+(x1-x0)*(i%m)/(m-1)+.05*(i//m%2),y0+dy*(i//m),0),k),r.random()*6,(i//m)*.10+r.random()*.05) for i in range(n)]
def c_chn():
    W_((.10,.015,.02),.8);floor((.22,.05,.05),.5);A=_mass('r',132,-1.65,1.65,.7,.30);a=pd((0,-.15,0),0,'smirk',.86);light((-1.6,-2.6,3.6),(0,.8,.4),420,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),220,.5,(1,.6,.6));f,q=flg('cn',None,1.,2.3);f.location=(-1.05,.4,0);T=[big('ROUND 1',(0,1.,2.86),.36,Y_(2.3),.02),big('2 MILLION',(0,1.,2.86),.36,CHT(),.03),big('MOST ON EARTH',(0,1.,2.46),.205,WE(1.9),.02)]
    def u(p,t): [setattr(o,'scale',(.62*pops(t,.45+d,9)*(1+.08*max(0,sin(t*9+f_))),)*3) for o,f_,d in A];cross_(a);a.idle(1.);q.rotation_euler=(0,0,.2*sin(t*7));T[0].scale=(pops(t,.08) if t<2.05 else .001,)*3;grow(T[1],t,2.12);grow(T[2],t,3.05);k=ease((t-1.1)/1.2);camh(mix(mix((-.7,-1.7,.8),(-.3,-2.0,1.0),ease(t)),(0,-3.0,2.2),k),mix((0,.2,1.62),(0,1.0,1.42),k),27,t,.008+.04*math.exp(-abs(t-2.3)*8))
    return u
def c_ind():
    W_((.12,.05,.01),.8);floor((.26,.14,.04),.5);A=_mass('o',96,-1.65,1.65,.8,.30,.62,2);a=tiger((0,-.15,0),0,'grin',.86,gl=True);light((-1.6,-2.6,3.6),(0,.8,.4),420,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),220,.5,(1,.8,.5));f,q=flg('in',None,1.,2.3);f.location=(-1.05,.4,0);T=big('1.4 MILLION+',(0,1.,2.86),.30,INT(),.03)
    def u(p,t): [setattr(o,'scale',(.62*pops(t,.10+d,9)*(1+.08*max(0,sin(t*9+f_))),)*3) for o,f_,d in A];a.pose(la=(1.3,.9),ra=(1.3,.9),le=.4,re=.4,brow=-.2);a.idle(1.);q.rotation_euler=(0,0,.2*sin(t*7));grow(T,t,.92);camh(mix((1.5,-1.9,.45),(0,-2.9,1.8),ease(p)),(0,.8,1.52),27,t,.010)
    return u
def c_bro():
    daysky();lawn((.24,.36,.12));r=random.Random(3);A=[(pawn('ro'[i%2],(r.uniform(-4.2,4.2),r.uniform(.2,15),0),.70),r.random()*6) for i in range(330)];T=[big('NOT AN ARMY',(0,1.,2.62),.24,BLK(),.02),big('A WHOLE COUNTRY!',(0,1.,2.62),.205,RDK(),.03)]
    def u(p,t): [setattr(o.location,'z',.12*abs(sin(t*8+f))) for o,f in A];T[0].scale=(pops(t,.18) if t<.90 else .001,)*3;grow(T[1],t,.94);k=ease(t/1.8);camh(mix((-.6,-1.2,.75),(0,-3.0,3.3),k),mix((0,2.0,1.0),(0,2.6,.95),k),28,t,.012+.04*math.exp(-abs(t-1.35)*8))
    return u
# ================================================================ SEA
def d_sea():
    s=seaday(.08);A=[carrier(None,.55,(.42,.20,.18)) for _ in range(3)];a=pd((.1,-.25,.62),0,'smirk',.62);a.root.parent=A[0];a.loc=(.1,-.25,.62);T=[big('ROUND 2',(0,.5,2.90),.36,RDK(),.02),big('CHINA: 3',(0,.5,2.90),.36,RDK(),.03)];P=((-.45,2.4),(.35,4.6),(-.85,6.8))
    def u(p,t): s.set(t);[(setattr(o,'location',(x+.10*t-2.4*(1-ease((t-.25*i)/.6)),y,.04+.04*sin(t*2+i))),setattr(o,'rotation_euler',(.015*sin(t*1.7+i),0,-.50))) for i,(o,(x,y)) in enumerate(zip(A,P))];cross_(a);a.idle(1.);a.root.rotation_euler=(0,0,.50);T[0].scale=(pops(t,.08) if t<1.45 else .001,)*3;grow(T[1],t,1.52);camh(mix((-1.6,-1.5,.45),(.1,-2.6,2.2),ease(t/2.2)),(0,2.0,mix(.9,1.52,ease(t/2.2))),27,t,.014)
    return u
def d_two():
    s=seaday(.08);A=[carrier(None,.55,(.34,.36,.34)) for _ in range(2)];a=tiger((.1,-.25,.62),0,'smirk',.62,gl=True);a.root.parent=A[0];a.loc=(.1,-.25,.62);T=[big('INDIA: 2',(0,.5,2.90),.36,mat('ord',(.90,.28,.0),.5,emit=.35),.03),big('RESPECT.',(0,.5,2.90),.36,RDK(),.03)];P=((.35,2.4),(-.35,4.6))
    def u(p,t): s.set(t);[(setattr(o,'location',(x-.10*t,y,.04+.04*sin(t*2+i))),setattr(o,'rotation_euler',(.015*sin(t*1.7+i),0,.50+pi*0))) for i,(o,(x,y)) in enumerate(zip(A,P))];a.pose(la=(.6,.5),ra=(2.0,-.30) if t>1.6 else (.6,.5),le=.6,re=1.9 if t>1.6 else .6,brow=-.2);a.idle(1.);a.root.rotation_euler=(0,0,-.50);T[0].scale=(pops(t,.50) if t<1.72 else .001,)*3;grow(T[1],t,1.78);camh(mix((1.5,-1.3,.5),(-.1,-2.5,1.9),ease(t/1.7)),(0,2.0,mix(1.0,1.50,ease(t/1.7))),27,t,.014)
    return u
# ================================================================ TANKS
def e_tank():
    W_((.60,.24,.14),.9,(.95,.62,.40));lawn((.38,.26,.15));A=tanks(mat('tkr',(.60,.03,.03),.5),60,6,0,1.2,.23,.56,.90);b=tiger((0,-.75,0),pi,'open',.66);D=_dust();light((-3,-4,5),(0,1.5,.5),650,.8,(1,.85,.65));light((3,-2,3),(0,1.5,.5),200,.8,(.7,.7,1));T=[big('ROUND 3',(0,.6,2.96),.36,RDK(),.02),big('CHINA: WAY MORE',(0,.6,2.96),.225,RDK(),.03),big('COOKED?',(0,.6,2.54),.30,BLK(),.02)]
    def u(p,t): y=-.24*t;[setattr(e,'location',(.56*(i%6-2.5),2.0+.90*(i//6)+y+.02*sin(t*20+f),.012*abs(sin(t*25+f)))) for e,f,i in A];[(setattr(o,'location',(.56*(i%6-2.5)+.2*sin(i),2.6+i//6+y+.5*k,.1+.25*k)),setattr(o,'scale',(.05+.13*k,)*3)) for i,o in enumerate(D) for k in[((t*1.4+i*.37)%1)]];b.root.location.x=.012*sin(t*40);b.pose(la=(.8,.5),ra=(.8,.5),le=.8,re=.8,brow=.7);b.idle(1.);T[0].scale=(pops(t,.12) if t<2.0 else .001,)*3;grow(T[1],t,2.06);grow(T[2],t,2.84);k=ease(t/2.4);camh(mix((1.4,-1.0,.35),(0,-3.6,2.1),k),mix((0,1.7,.85),(0,1.2,1.34),k),28,t,.014)
    return u
def _dust(n=14): return [sph((0,0,-9),.1,mat('dst2',(.72,.55,.36),1),None,seg=10) for _ in range(n)]
def e_nah():
    alps();b=tiger((0,.8,0),0,'open',1.05);R=ridge(5.,7,9.,(4.,6.5),5);T=[big('NAH!',(0,.3,2.72),.50,RDK(),.04),big('LOOK UP!',(0,2.4,4.55),.62,RDK(),.03)]
    def u(p,t): b.pose(la=(.6,.3),ra=(2.75,.1) if t>.35 else (1.2,.3),le=.5,re=.05,brow=-.4,look=(0,.8),head=(-.3*ease((t-.35)/.2),0,0));b.idle(1.);T[0].scale=(pops(t,.08) if t<.62 else .001,)*3;grow(T[1],t,.78);k=ease((t-.45)/.5);camh(mix((.2,-2.3,1.1),(.3,-2.5,.75),k),mix((0,.6,1.7),(0,2.0,3.35),k),mix(26,23,k),t,.010+.05*math.exp(-abs(t-.15)*8))
    return u
# ================================================================ HIMALAYAS
def f_him():
    alps();ridge(6.,8,12.,(3.6,6.4),5);ridge(9.5,7,14.,(5.,7.6),6);peak((.1,5.,-.1),2.3,6.0,77);a=pd((-.9,-.4,0),pi-.3,'open',.50);b=tiger((.9,-.4,0),pi+.3,'open',.50);C=[(sph((0,0,0),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14),i) for i in range(9)];T=[big('THE HIMALAYAS',(0,1.2,5.45),.60,mat('dkb2',(.01,.09,.50),.5,emit=.3),.03),big('IN THE WAY!',(0,1.2,5.45),.70,RDK(),.03)]
    def u(p,t): [(setattr(o,'location',(-3.4+((i*1.9+t*.5)%7),3.0+.4*(i%3),2.7+.35*(i%4))),setattr(o,'scale',(.55,.28,.15))) for o,i in C];[(c.pose(la=(.6,.4),ra=(.6,.4),le=.4,re=.4,head=(-.35,0,0)),c.idle(1.)) for c in(a,b)];T[0].scale=(pops(t,.15) if t<2.62 else .001,)*3;grow(T[1],t,2.70);k=ease(t/2.6);camh(mix((-.8,-3.0,.45),(0,-6.0,2.9),k),mix((0,3.,3.0),(0,3.,3.1),k),27,t,.010)
    return u
def f_park():
    alps();peak((0,1.4,-2.2),2.4,3.6,31);ridge(8.,7,13.,(2.,4.),6);e=emp((0,1.4,1.34));tk=emp((0,0,0),e);tank2(tk,mat('tkr',(.60,.03,.03),.5),.42,1);tk.rotation_euler=(0,0,.9);a=pd((0,0,.42),0,'open',.62);a.root.parent=e;a.loc=(0,0,.42);T=big('GOOD LUCK!',(0,.6,3.12),.32,RDK(),.03);D=sweat(a)
    def u(p,t): e.rotation_euler=(.05*sin(t*7),.26*sin(t*5.2),0);a.pose(la=(1.5,-.95+.3*sin(t*13)),ra=(1.5,-.95-.3*sin(t*13)),le=.2,re=.2,brow=.7,look=(.6*sin(t*6),-.4));a.idle(1.);drip(D,t);grow(T,t,.10);camh(mix((1.8,-1.9,2.7),(.2,-2.9,1.9),ease(p)),(0,1.2,2.12),27,t,.014)
    return u
def f_heli():
    alps();ridge(7.,8,12.,(2.4,4.6),8);H,q,s=heli(None,.78);cap((0,0,0),(0,0,-.75),.010,BLK(),H);bx=emp((0,0,-.90),H);box((0,0,0),(.30,.30,.28),OAK(),bx,bev=.02);a=pd((.55,-.2,0),0,'flat',.55);C=[(sph((0,0,0),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14),i) for i in range(7)];T=[big('AIR: TOO THIN',(0,.6,3.22),.33,mat('dkb2',(.01,.09,.50),.5,emit=.3),.02),big('ONLY ONE SNACK?!',(0,.6,3.22),.29,RDK(),.02)]
    def u(p,t): [(setattr(o,'location',(3.6-((i*1.9+t*2.6)%7.4),2.8+.4*(i%3),1.1+.45*(i%4))),setattr(o,'scale',(.55,.28,.15))) for o,i in C];H.location=(.08*sin(t*17),1.4,2.06+.14*sin(t*6)+.03*sin(t*33));H.rotation_euler=(.08*sin(t*9),.10+.09*sin(t*5),.35);q.rotation_euler=(0,0,t*26);s.rotation_euler=(0,t*31,0);bx.rotation_euler=(.15*sin(t*4),.25*sin(t*3),0);a.root.location=(.62,-.9,.0);a.pose(la=(.3,.1),ra=(.3,.1),head=(-.3,0,0),brow=.5,look=(-.3,.7));a.idle(1.);T[0].scale=(pops(t,.72) if t<1.6 else .001,)*3;grow(T[1],t,1.72);camh(mix((-1.3,-3.2,.8),(.2,-3.2,1.7),ease(p)),(.05,1.0,1.90),27,t,.012)
    return u
def f_air():
    alps();ridge(5.4,7,10.,(2.,3.8),9);a=pd((-.48,.7,0),.15,'open',.95);b=tiger((.48,.7,0),-.15,'open',.95);cl=emp((0,.16,1.02));box((0,0,0),(.62,.05,.62),PAP(),cl,bev=.02);box((0,-.03,.24),(.62,.02,.16),RED(),cl,bev=0);N=[text('DAY %d'%i,(0,-.04,-.06),.165,BLK(),cl,ext=.003) for i in(1,2,3,4,5,6)];P=[sph((0,0,-9),.1,mat('smk',(.8,.8,.82),1),None,seg=12) for _ in range(8)];T=big('CAN\'T BREATHE',(0,.3,2.84),.235,RDK(),.02)
    def u(p,t):
        k=min(5,int(max(0,t-.55)/.26));[setattr(o,'scale',(1 if i==k else .001,)*3) for i,o in enumerate(N)];h=abs(sin(t*6))
        for i,c in enumerate((a,b)): c.pose(la=(.8,.1),ra=(.8,.1),le=.5,re=.5,brow=.7,lean=-.18-.06*h,head=(.12+.12*h,0,0),lid=.3);c.idle(1.);c.mouth('open')
        [(setattr(o,'location',((-.48 if i%2 else .48)*(1+.35*k_),.25-.4*k_,1.48+.05*k_)),setattr(o,'scale',(.02+.05*k_*(1-k_)*4*.8,)*3)) for i,o in enumerate(P) for k_ in[((t*1.6+i/8)%1)]];grow(T,t,1.45);camh(mix((-.7,-2.0,1.1),(0,-2.4,1.5),ease(p)),(0,.5,1.62),26,t,.008)
    return u
def g_boss():
    alps(True);M=emp((0,2.6,0));peak((0,0,-.1),2.1,3.5,41,.50,M);[peak((x,1.2,-.1),1.4,2.2,50+i,.6,M) for i,x in enumerate((-1.9,1.9))];bk=mat('lnb',(.006,.006,.008),.06);gl=emp((0,-.98,1.86),M);[box((d*.30,0,0),(.50,.06,.26),bk,gl,bev=.05) for d in(-1,1)];box((0,0,.06),(.2,.05,.05),bk,gl,bev=.01);tube([(-.30,-1.12,1.32),(-.05,-1.20,1.24),(.26,-1.14,1.36)],.035,mat('mth2',(.05,.01,.01),.6),M);[(cap((d*.95,-.6,1.2),(d*1.55,-1.0,.95),.13,mat('pkr'),M),sph((d*1.55,-1.02,.98),(.24,.24,.24),mat('pkr'),M,seg=14)) for d in(-1,1)];a=pd((-.62,-1.0,0),pi,'open',.44);b=tiger((.62,-1.0,0),pi,'open',.44);light((0,-1.5,5.),(0,2,1.8),700,.4,(1,.55,.3));light((-3,-1,1.),(0,2,1.5),240,.6,(1,.2,.1));hb=emp((0,.4,3.35));box((0,.02,0),(1.7,.04,.16),BLK(),hb,bev=.02);bar=box((0,-.01,0),(1.62,.04,.11),RG(),hb,bev=.01);T=[big('FINAL BOSS?',(0,.4,3.70),.44,WE(1.9),.02),big('THE MOUNTAIN!',(0,.4,3.70),.38,RG(),.03),big('+1000 AURA',(0,.4,3.70),.44,Y_(2.4),.03)]
    def u(p,t): r=ease((t-1.3)/.5);M.location.z=mix(-2.6,0,r)+.02*sin(t*30)*(1.3<t<1.9);gl.location.z=1.86+1.6*(1-ease((t-2.2)/.3));k=max(.001,ease((t-1.6)/.6));bar.scale=(k,1,1);bar.location.x=-.81*(1-k);hb.scale=(pops(t,1.45),)*3;[(c.pose(la=(2.5,.4),ra=(2.5,.4),le=.2,re=.2,head=(-.3,0,0)) if t>1.4 else c.pose(la=(.5,.2),ra=(.5,.2)),c.idle(1.)) for c in(a,b)];T[0].scale=(pops(t,.70) if t<1.45 else .001,)*3;T[1].scale=(pops(t,1.52) if 1.5<t<2.42 else .001,)*3;grow(T[2],t,2.46);camh(mix((.9,-4.2,.4),(0,-4.7,1.5),ease(t/2.6)),(0,1.6,mix(1.7,2.15,ease(t/2.))),27,t,.010+.08*math.exp(-abs(t-1.55)*5))
    return u
# ================================================================ TRADE, FRIENDS
def h_trade():
    room((.30,.06,.16));a=pd((-.62,.85,0),.35,'smirk',.95);b=tiger((.62,.85,0),-.35,'smirk',.95);r=random.Random(5);B=[(box((0,0,0),(.24,.24,.20),mat('bx%d'%(i%3),((.62,.40,.18),(.72,.50,.26),(.52,.32,.14))[i%3],.8),None,bev=.015),i) for i in range(9)];box((0,.30,.62),(2.4,.40,.08),DST(),None,bev=.03);H=heart_(None,.42,mat('hrt2',(1,.08,.14),.35,emit=.8));bd=[box((0,-.14,0),(.40,.03,.09),mat('bnd',(.92,.72,.50),.8),H,bev=.01,rot=(0,x,0)) for x in(-.7,.7)];T=[big('PLOT TWIST',(0,.35,3.04),.34,Y_(2.3),.02),big('BIGGEST TRADE PARTNER?',(0,.35,3.04),.150,WE(1.9),.02),big('CHINA!!',(0,.35,3.04),.44,CHT(),.03),big('TOXIC RELATIONSHIP',(0,.35,3.04),.185,RG(),.02)];key3((0,.5,1.5),1.)
    def u(p,t):
        [setattr(o,'location',(-1.35+((i*.30+t*.95)%2.7),.30,.77)) for o,i in B];x=t>2.4;[(c.pose(la=(1.2,-.1),ra=(1.2,-.1),le=.6+.3*sin(t*8+i),re=.6-.3*sin(t*8+i),brow=.1 if not x else -.5,look=(d*(.8 if t<3.1 else -.8),0),head=(0,0,(d*.35 if t<3.1 else -d*.35)*ease(max(0,t-2.4)/.3))),c.idle(1.),c.mouth('smirk' if not x else 'flat')) for i,(c,d) in enumerate(((a,1),(b,-1)))]
        H.location=(0,.45,2.36+.03*sin(t*5));H.scale=(.42*pops(t,3.25)*(1+.08*sin(t*10)),)*3;[setattr(o,'scale',(pops(t,d) if d-.02<t<e else .001,)*3) for o,d,e in zip(T,(.10,.92,2.45,3.22),(.88,2.38,3.16,99))];k=ease((t-2.35)/.2);camh(mix(mix((-1.4,-1.8,1.9),(0,-2.5,1.6),ease(t/2.2)),(0,-2.3,1.55),k),(0,.6,1.76),26,t,.007+.06*math.exp(-abs(t-2.5)*8))
    return u
def h_pak():
    room((.03,.18,.10));a=pd((-.42,.7,0),.1,'grin',.96);m=markhor((.44,.7,0),-.1,'grin',.92);H=heart_(None,.36,mat('hrt2',(1,.08,.14),.35,emit=.8));T=big('PAKISTAN!',(0,.35,3.10),.34,TLT(),.03);key3((0,.5,1.5),1.05)
    def u(p,t): [(c.pose(la=(.4,.1) if d>0 else (1.35,-1.0),ra=(1.35,-1.0) if d>0 else (.4,.1),le=.3,re=.3,brow=.2,lid=.15,head=(0,.05*sin(t*5),d*.12)),c.idle(1.)) for c,d in((a,1),(m,-1))];H.location=(-.02,.40,2.55+.04*sin(t*5));H.scale=(.36*pops(t,.85)*(1+.08*sin(t*10)),)*3;grow(T,t,1.60);camh(mix((1.2,-1.8,.9),(0,-2.4,1.6),ease(p)),(0,.5,1.80),26,t,.008)
    return u
def h_card():
    room((.34,.15,.03));b=tiger((0,.8,0),0,'grin',1.0,gl=True);F=[flg(k,None,.72,1.7) for k in('ru','fr','us')];X=((-1.02,1.25,.2),(-.34,1.9,.55),(.52,1.25,.2));T=[big('RUSSIA',(0,.3,2.98),.32,WE(1.9),.02),big('FRANCE',(0,.3,2.98),.32,FRB(),.02),big('AMERICA',(0,.3,2.98),.32,SKT(),.02),big('LOYALTY CARD: FULL',(0,.3,2.98),.185,Y_(2.4),.02)];key3((0,.5,1.5),1.05);C=[];r=random.Random(2)
    cd_=emp((0,.12,1.05));box((0,0,0),(1.06,.03,.62),mat('lcd',(.95,.62,.10),.35,emit=.1),cd_,bev=.04);text('LOYALTY CARD',(0,-.022,.20),.098,BLK(),cd_,ext=.003);S_=[star((-.36+.24*(i%4),-.022,.02-.19*(i//4)),.085,REDM(),cd_) for i in range(8)]
    def u(p,t):
        [(setattr(e,'location',(x,y,z*pops(t,d)-.0)),setattr(e,'scale',(.72*pops(t,d) if t>d else .001,)*3),setattr(q,'rotation_euler',(0,0,.2*sin(t*7+x)))) for (e,q),(x,y,z),d in zip(F,X,(.72,1.0,1.74))];q=ease((t-2.45)/.2);b.pose(la=(mix(1.4,1.05,q),mix(.9,.0,q)),ra=(mix(1.4,1.05,q),mix(.9,.0,q)),le=mix(.4,.8,q),re=mix(.4,.8,q),brow=.1,head=(0,.12*sin(t*8),0));b.idle(1.);cd_.scale=(pops(t,2.50,9),)*3;cd_.rotation_euler=(0,.05*sin(t*5),0);[setattr(o,'scale',(.085*0+pops(t,2.75+.10*i),)*3) for i,o in enumerate(S_)]
        [setattr(o,'scale',(pops(t,d) if d-.02<t<e else .001,)*3) for o,d,e in zip(T,(.74,1.02,1.76,2.72),(.98,1.70,2.66,99))];k=ease((t-2.4)/.3);camh(mix(mix((-.6,-2.3,.7),(.4,-2.7,1.5),ease(t/2.4)),(0,-2.25,1.5),k),(0,.6,1.70),26,t,.009)
    return u
def j_quiet():
    """serious part: candles in the snow below the mountains, no jokes"""
    alps(True);ridge(5.4,7,10.,(2.,3.8),9);A=[]
    for i,(x,h) in enumerate(((-.36,.34),(0,.46),(.36,.30))): cyl((x,.9,h/2),.085,h,mat('cdl',(.88,.84,.74),.6),None,bev=.015);A.append((sph((x,.9,h+.10),(.030,.030,.075),mat('flm',(1,.52,.12),.4,emit=9),None,seg=12),light((x,.82,h+.16),(x,.9,0),22,.06,(1,.58,.22)),i))
    r=random.Random(3);S_=[(sph((0,0,-9),.012,mat('snk',(.9,.93,1),.6,emit=.4),None,seg=6),r.uniform(-1.6,1.6),r.uniform(-.6,3),r.random(),r.uniform(.10,.2)) for _ in range(60)];T=big('NOBODY WINS',(0,.7,1.92),.235,WE(1.4))
    def u(p,t): [setattr(o,'location',(x+.1*sin(t+f*9),y,2.6*(1-((f+t*v)%1)))) for o,x,y,f,v in S_];[(setattr(f,'scale',(.030*(1+.1*sin(t*13+i)),.030,.075*(1+.14*sin(t*11+i*2)))),setattr(l.data,'energy',22*(1+.18*sin(t*12+i*2)))) for f,l,i in A];T.scale=(pops(t,4.12,5),)*3;camh(mix((.35,-1.7,.75),(0,-2.4,1.0),ease(p)),mix((0,.9,.72),(0,1.,1.05),ease(p)),26,t,.003)
    return u
def m_end():
    ring_();a=pd((-.54,.55,0),.35,'smirk',1.0);n=tiger((.54,.55,0),-.35,'smirk',1.0);T=[big('NO NUKES.',(0,.3,3.10),.34,WE(1.9),.02),big('NO FRIENDS.',(0,.3,3.10),.30,WE(1.9),.02),big('1 VS 1',(0,.3,3.10),.46,Y_(2.3),.03),big('WHO YOU GOT?',(0,.3,3.10),.275,Y_(2.3),.02)];N=[big('CHINA?',(-.52,.3,2.70),.25,CHT()),big('INDIA?',(.52,.3,2.70),.25,INT())];La=light((-.54,-.8,4.6),(-.54,.6,.6),0,.15,(1,.6,.5),'SPOT',.36);Lb=light((.54,-.8,4.6),(.54,.6,.6),0,.15,(1,.8,.45),'SPOT',.36)
    def u(p,t):
        A=3.15<t<3.72;B=3.72<=t<4.35;La.data.energy=900*A+450*(t>4.35);Lb.data.energy=900*B+450*(t>4.35)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        [setattr(o,'scale',(pops(t,x) if x-.02<t<y else .001,)*3) for o,x,y in((T[0],.85,1.52),(T[1],1.56,2.18),(T[2],2.22,4.33))];grow(T[3],t,4.38);grow(N[0],t,3.24);grow(N[1],t,3.96);camh(mix((.2,-1.7,3.6),(0,-2.75,1.65),ease(t/2.2)),(0,.5,mix(1.3,1.74,ease(t/2.2))),26,t,.010)
    return u
CUTS=[(0,a_two,'cut'),(2.92,a_sign,'cut'),(4.82,b_vs,'whip'),(8.76,b_note,'cut'),(11.16,c_chn,'whip'),(14.96,c_ind,'cut'),(17.22,c_bro,'cut'),(19.52,d_sea,'whip'),(22.72,d_two,'cut'),(25.22,e_tank,'whip'),(29.24,e_nah,'cut'),(30.62,f_him,'whip'),(34.04,f_park,'cut'),(35.66,f_heli,'cut'),(38.24,f_air,'cut'),(40.86,g_boss,'whip'),(44.90,h_trade,'whip'),(49.86,h_pak,'cut'),(52.40,h_card,'cut'),(56.62,j_quiet,'black'),(61.56,m_end,'whip')]
END=67.2
