"""North vs. South Korea, a 'who would win?' scenario. Generic fighters, no leaders. The nuclear line is short and quiet; the big guns are never shown hitting anything."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
# ================================================================ HOOK
def a_trash():
    daysky();lawn((.16,.36,.10));s=skr((0,.5,0),0,'open',.92);r=random.Random(4);B=[(tballoon(None,r.uniform(.55,.85),((.92,.92,.94),(.85,.30,.30),(.40,.62,.90))[i%3]),r.uniform(-1.3,1.3),r.uniform(.6,4.2),r.random()) for i in range(15)];X=tballoon(None,.74);T=big('TRASH BALLOONS!',(0,.1,3.12),.205,RDK(),.03)
    def u(p,t):
        for e,x,y,f in B: k=(f+t*.22)%1;e.location=(x+.10*sin(t*2+f*9),y,4.6-3.9*k);e.rotation_euler=(.15*sin(t*3+f*7),.18*sin(t*2.4+f*5),0)
        k=min(1,t/2.55);X.location=(0,.45,mix(4.2,2.02,k*k)+.10*math.exp(-max(0,t-2.55)*5)*abs(sin((t-2.55)*16))*(t>2.55));h=t>2.55;s.pose(la=(2.7,.3) if not h else (1.4,.9),ra=(2.7,.3) if not h else (1.4,.9),le=.2,re=.2,brow=.7,look=(0,.8) if not h else (0,0),head=(-.35 if not h else .12,0,0),lid=.0 if not h else .4);s.idle(1.);s.mouth('open' if not h else 'flat');grow(T,t,2.06);c=ease((t-1.3)/.5);camh(mix((.35,-1.1,.35),(0,-2.6,1.35),c),mix((0,.7,2.3),(0,.5,1.55),c),mix(24,27,c),t,.010+.05*math.exp(-abs(t-2.55)*9))
    return u
def speaker(x,y,k=1.): e=emp((x,y,0));e.scale=(k,)*3;box((0,0,1.1),(1.0,.6,2.2),BLK(),e,bev=.05);C=[(cyl((0,-.31,z),q,.06,mat('spc',(.10,.10,.12),.5),e,(pi/2,0,0),bev=.02),sph((0,-.33,z),(q*.45,.07,q*.45),mat('spr',(.25,.25,.28),.4),e,seg=18),tor((0,-.34,z),q,.02,mat('nep2',(.2,.8,1),.4,emit=2.5),e,(pi/2,0,0))) for z,q in((.62,.38),(1.55,.30))];return e,C
def stage_(cr=16):
    W_((.05,.01,.10),.7);floor((.10,.05,.18),.2);L=[(light((x,3.,4.),(x*.3,.6,1.),700,.2,c,'SPOT',.5),x) for x,c in((-1.6,(1,.2,.7)),(0,(.3,.6,1)),(1.6,(.6,.3,1)))];light((-1.8,-2.6,3.),(0,.6,1.3),330,.5,(1,.85,.9));light((2.2,-2.2,2.4),(0,.6,1.3),200,.5,(.6,.7,1));return L
def mic(p=None): e=emp((0,0,0),p);cap((0,0,0),(0,0,-.24),.03,BLK(),e);sph((0,0,.06),(.06,.06,.07),STEEL(),e,seg=14);return e
def a_kpop():
    L=stage_();s=skr((0,.6,0),0,'open',1.0,True);S_=[speaker(d*1.18,1.35,.95) for d in(-1,1)];M=mic();T=big('K-POP!!',(0,.3,2.98),.46,mat('nep',(1,.1,.6),.4,emit=2.5),.03);C=Conf(50,3,.8);cr=[(pawn('bwryp'[i%4],(-1.3+.29*i,-.95,-.55),1.4),i*.7) for i in range(10)]
    def u(p,t):
        b=abs(sin(t*2*pi*1.15));s.pose(la=(2.5+.3*sin(t*7),.4),ra=(1.55,-.42),le=.2,re=1.75,brow=.1,head=(0,.18*sin(t*7),.1),lean=.08*sin(t*7));s.idle(1.);s.mouth('open' if sin(t*19)>-.2 else 'grin');s.root.location=(.10*sin(t*3.6),.6,.10*b);M.location=(.10*sin(t*3.6)-.12,.10,1.50+.10*b);M.rotation_euler=(.5,.2,0);[setattr(c[1],'scale',(1+.25*b,1,1+.25*b)) for e,C2 in S_ for c in[(None,C2[0][1]),(None,C2[1][1])]] if False else None
        [setattr(e,'scale',(.95*(1+.05*b),)*3) for e,_ in S_];[setattr(l.data,'energy',700*(.3+.9*abs(sin(t*6+x)))) for l,x in L];[setattr(o.location,'z',-.55+.12*abs(sin(t*8+f))) for o,f in cr];C(t);grow(T,t,1.16);camh(mix((-1.1,-2.2,.7),(.5,-2.7,1.5),ease(p)),(0,.5,1.68),26,t,.012+.05*math.exp(-abs(t-1.22)*8))
    return u
def b_vs():
    ring_();a=nkr((-.54,.45,0),.4,'flat',.98);m=skr((.54,.45,0),-.4,'flat',.98);T=[big('NORTH',(-.50,.3,2.62),.265,NKT()),big('SOUTH',(.50,.3,2.62),.265,SKT()),big('WHO WINS?!',(0,.3,3.02),.34,Y_(2.3),.03)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];grow(T[0],t,.05);grow(T[1],t,.65);grow(T[2],t,2.44);camh(mix((.7,-1.5,.8),(0,-2.65,1.65),ease(t/1.8)),(0,.4,1.72),26,t,.012+.05*math.exp(-abs(t-2.6)*8))
    return u
def b_war():
    W_((.02,.04,.10),.8,(.10,.12,.22));floor((.10,.13,.10),.9);light((-3,-4,6),(0,1,1),420,.8,(.65,.80,1));light((2.6,-3,3),(0,1,1),260,.8,(1,.75,.55));wr=emp((0,1.0,0),None);[cap((0,y,0),(0,y,1.3),.03,STEEL()) for y in(-.1,.6,1.3,2.0,2.7)];[cap((0,-.1,z),(0,2.7,z),.010,STEEL()) for z in(.3,.6,.9,1.2)];tube([(.10*cos(i*1.1),-.1+2.8*i/80,1.38+.10*sin(i*1.1)) for i in range(81)],.009,STEEL());a=nkr((-.62,.75,0),.7,'flat',.90);m=skr((.62,.75,0),-.7,'flat',.90);sg=emp((0,-.28,1.02));box((0,0,0),(1.0,.04,.52),mat('sgy',(.95,.68,.05),.6),sg,bev=.03);text('CEASEFIRE',(0,-.03,.09),.125,BLK(),sg,ext=.003);text('SINCE 1953',(0,-.03,-.11),.115,BLK(),sg,ext=.003);T=[big('JUST A SCENARIO',(0,.3,2.86),.215,WE(1.9)),big('IT NEVER ENDED',(0,.3,2.86),.235,RG(),.03)]
    def u(p,t): [(cross_(c,look=(d*.8,0),head=(0,0,-.2*d*(t>2.3))),c.idle(1.)) for c,d in((a,1),(m,-1))];sg.scale=(pops(t,.85,9),)*3;sg.rotation_euler=(0,.05*sin(t*3),0);T[0].scale=(pops(t,.12) if t<1.52 else .001,)*3;grow(T[1],t,1.58);k=ease((t-1.45)/.5);camh(mix(mix((1.7,-1.6,1.9),(1.2,-1.9,1.7),ease(p)),(0,-2.55,1.45),k),(0,.6,1.60),26,t,.008)
    return u
# ================================================================ SOLDIERS
def c_sold():
    W_((.05,.02,.03),.7);floor((.20,.12,.12),.5);A=[(pawn('r',(-.96+.22*(i%5),.1+.30*(i//5),0),.72),.20+.045*i) for i in range(25)]+[(pawn('b',(.42+.23*(i%3),.1+.32*(i//3),0),.72),2.5+.03*i) for i in range(9)];T=[big('ROUND 1',(0,1.5,2.50),.34,Y_(2.3),.02),big('NORTH',(-.52,1.5,1.98),.20,NKT()),big('SOUTH',(.62,1.5,1.98),.20,SKT()),big('OVER 1 MILLION',(0,1.5,2.50),.255,RG(),.03),big('2X THE SOUTH',(0,1.5,2.50),.27,RG(),.03)];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.72*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];T[0].scale=(pops(t,.05) if t<1.6 else .001,)*3;T[3].scale=(pops(t,1.72) if 1.7<t<2.60 else .001,)*3;grow(T[4],t,2.66);grow(T[1],t,1.2);grow(T[2],t,2.75);k=ease((t-.9)/1.2);camh(mix(mix((-1.5,-.9,.35),(-1.1,-1.2,.4),ease(t/.9)),(0,-2.35,1.6),k),mix((-.4,.7,.62),(0,.9,1.24),k),26,t,.008+.04*math.exp(-abs(t-1.95)*8))
    return u
def c_yikes():
    room((.05,.10,.26));s=skr((0,.4,0),0,'open',1.05);D=sweat(s);T=big('YIKES.',(0,.25,2.62),.34,RG(),.03);key3((0,.5,1.5),1.)
    def u(p,t): s.pose(la=(2.4,.3),ra=(2.4,.3),le=.3,re=.3,brow=.7,look=(-.8,0));s.idle(1.);drip(D,t);grow(T,t,.06);camh((mix(.35,.2,p),mix(-1.5,-1.2,p),1.75),(0,.4,1.90),26,t,.012,roll=.12)
    return u
# ================================================================ SKY
def _cl(): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(9)]
def _cm(C,t,v=9): [(setattr(o,'location',((-1.9 if i%2 else 1.9)+.5*sin(i*3),9-((i*1.7+t*v)%13),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def d_jet():
    W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1));C=_cl();J=jet(None,.90);s=skr((0,.10,.16),0,'smirk',.62,True);s.root.parent=J;s.loc=(0,.10,.16);T=[big('ROUND 2',(0,.6,3.02),.36,RDK(),.02),big('STEALTH JETS',(0,.6,3.02),.255,NVT(),.02)]
    def u(p,t): r=2*pi*ease((t-1.0)/.75);J.location=(.10*sin(t*2),1.5,1.05+.35*sin(min(pi,max(0,(t-1.0)/.75*pi))));J.rotation_euler=(-.10,r+.15*sin(t*2.4),.25*sin(t));_cm(C,t);s.pose(la=(1.4,.8),ra=(1.4,.8),le=.2,re=.2,brow=-.2);s.idle(1.);T[0].scale=(pops(t,.05) if t<1.55 else .001,)*3;grow(T[1],t,1.86);camh(mix((1.7,-1.6,.5),(-.3,-2.8,1.7),ease(p)),(0,1.0,1.68),28,t,.014)
    return u
def d_bi():
    W_((.42,.50,.60),1.,(.90,.84,.72));clouds(30,8,5,(.92,.90,.86));light((-4,-5,7),(0,2,1),850,.8,(1,.90,.74));light((3,-3,1),(0,2,1),240,1,(.6,.8,1));C=_cl();J,q=biplane(None,.72);n=nkr((0,.35,.12),0,'grin',.60);n.root.parent=J;n.loc=(0,.35,.12);k_=mat('smk2',(.05,.05,.055),1,alpha=.6);P=[sph((0,0,-9),.1,k_,None,seg=12) for _ in range(14)];T=[big('STILL HAS...',(0,.6,2.98),.29,BLK(),.02),big('WOODEN BIPLANES',(0,.6,2.98),.205,RDK(),.03)]
    def u(p,t): J.location=(.12*sin(t*3),1.5,1.10+.10*sin(t*5)+.03*sin(t*31));J.rotation_euler=(-.05+.06*sin(t*7),.12*sin(t*4.2),.45+.05*sin(t*3));q.rotation_euler=(0,t*17,0);_cm(C,t,2.5);[(setattr(o,'location',(.25+.8*k+.1*sin(i*5),2.2+2.0*k,1.25+.8*k)),setattr(o,'scale',(.08+.25*k,)*3)) for i,o in enumerate(P) for k in[((t*.9+i/14)%1)]];n.pose(la=(1.1,.5),ra=(2.7,.25+.3*sin(t*12)),le=.3,re=.2,brow=.3);n.idle(1.);T[0].scale=(pops(t,.55) if t<1.18 else .001,)*3;grow(T[1],t,1.24);camh(mix((-1.0,-2.4,1.8),(-.2,-2.7,1.3),ease(p)),(0,1.0,1.62),28,t,.012)
    return u
def d_mus():
    W_((.03,.03,.04),.6);floor((.30,.16,.07),.2);box((0,4.4,3),(14,.1,8),mat('msw',(.34,.08,.07),.8),None,bev=0);cyl((0,2.0,.15),1.45,.30,WHT(),None,bev=.03);J,q=biplane(None,.80);J.location=(0,2.0,.98);[(cyl((x,.35,.45),.04,.9,G()),sph((x,.35,.93),.06,G())) for x in(-1.2,-.4,.4,1.2)];[tube([(x,.35,.82),(x+.4,.35,.62),(x+.8,.35,.82)],.025,mat('rpr',(.55,.02,.04),.8)) for x in(-1.2,-.4,.4)];s=skr((-.78,.95,0),.6,'grin',.74);light((0,.2,5.),(0,2,.8),1100,.3,(1,.92,.78),'SPOT',.55);light((-2,-2.4,2.4),(0,1,1.),160,.5,WARM);T=big('MUSEUM!',(0,.4,2.76),.38,Y_(2.3),.03)
    def u(p,t): J.rotation_euler=(0,0,.5+.35*t);q.rotation_euler=(0,.5+t,0);s.pose(la=(.6,.2),ra=(1.5,.15),le=1.4,re=.1,brow=.2,look=(.7,0));s.idle(1.);s.root.location.z=.04*abs(sin(t*12));grow(T,t,.52);camh(mix((1.2,-2.5,2.3),(.2,-2.8,1.4),ease(p)),(0,1.1,1.42),27,t,.008)
    return u
def d_cook():
    room((.34,.10,.03));P=emp((0,.7,.62));lathe([(.02,0),(.62,0),(.72,.10),(.74,.62),(.80,.66),(.70,.66),(.66,.12),(.02,.08)],mat('pot',(.10,.11,.13),.3,.6),P,44);cyl((0,0,.52),.68,.03,mat('sup',(.85,.30,.05),.25),P);e=nkr((0,.7,.42),0,'open',.92);D=sweat(e);T=big('COOKED.',(0,.4,3.02),.38,RG(),.03);box((0,.7,.22),(1.5,1.1,.44),DST(),None,bev=.03);key3((0,.5,1.4),1.05)
    def u(p,t): e.pose(la=(2.6,.5+.2*sin(t*15)),ra=(2.6,.5-.2*sin(t*15)),le=.3,re=.3,brow=.6);e.idle(1.);e.root.location.z=.42+.05*sin(t*11);drip(D,t);grow(T,t,.04);camh(mix((-.8,-2.0,2.3),(-.2,-2.4,1.7),ease(p)),(0,.5,1.76),26,t,.010)
    return u
# ================================================================ MONEY
def e_money():
    room((.05,.12,.34));T=[big('ROUND 3',(0,.4,2.92),.36,Y_(2.3),.02),big('MADE IN THE SOUTH',(0,.4,2.92),.195,SKT(),.02)];key3((0,.6,1.3),1.05);b=mat('dvb',(.02,.02,.03),.2);sc=mat('dvs',(.10,.45,1),.3,emit=1.6);s=skr((0,1.45,0),0,'grin',.90)
    ph=emp((-.58,.55,1.0));box((0,0,0),(.40,.05,.80),b,ph,bev=.05);box((0,-.03,0),(.35,.01,.72),sc,ph,bev=.02);[box((-.10+.10*(i%3),-.04,.24-.13*(i//3)),(.07,.01,.07),mat('ap%d'%(i%4),((1,.3,.2),(.2,.9,.3),(1,.8,.1),(.9,.3,.9))[i%4],.5,emit=1.),ph,bev=.01) for i in range(12)]
    tv=emp((.52,.70,1.22));box((0,0,0),(1.02,.06,.62),b,tv,bev=.02);box((0,-.035,0),(.96,.01,.56),sc,tv,bev=0);text('4K',(0,-.05,-.02),.26,WE(2.),tv,ext=.003);box((0,0,-.38),(.30,.16,.03),b,tv,bev=.01);cap((0,0,-.36),(0,0,-.30),.03,b,tv)
    N=[]
    for i in range(7): e=emp((0,0,-9));m=mat('nt%d'%(i%3),((1,.2,.6),(.2,.8,1),(1,.8,.1))[i%3],.4,emit=1.8);sph((0,0,0),(.075,.05,.055),m,e,seg=14);cap((.065,0,0),(.065,0,.30),.014,m,e);cap((.065,0,.30),(.17,0,.22),.018,m,e);N.append((e,i))
    def u(p,t):
        ph.scale=(pops(t,2.40,9),)*3;ph.rotation_euler=(0,.10*sin(t*5),.25);tv.scale=(pops(t,2.92,9),)*3;tv.rotation_euler=(0,.05*sin(t*4),-.15);[setattr(e,'location',(-1.0+.34*i+.10*sin(t*3+i),.25,.55+1.75*((t*.6+i*.29)%1)) if t>3.6 else (0,0,-9)) for e,i in N]
        s.pose(la=(1.3,.9),ra=(1.3,.9),le=.4,re=.4,brow=.1,head=(0,.12*sin(t*8)*(t>3.6),0));s.idle(1.);T[0].scale=(pops(t,.05) if t<1.85 else .001,)*3;grow(T[1],t,1.95);k=ease((t-2.3)/.4);camh(mix(mix((-.9,-2.0,2.2),(0,-2.2,1.8),ease(t/2)),mix((-.6,-1.9,1.2),(.3,-2.35,1.45),ease((t-2.4)/1.6)),k),(0,.7,1.60),26,t,.008)
    return u
def e_aura():
    L=stage_();m=skr((0,.9,.2),0,'smirk',1.08,True);T=big('+1000 AURA',(0,.4,3.10),.30,Y_(2.4),.03);R=[tor((0,.9,.1),.9,.025,mat('nep2',(.2,.8,1),.4,emit=2.5)) for _ in range(4)]
    def u(p,t): cross_(m,head=(-.10,0,0));m.idle(1.);m.root.location.z=.20+.05*sin(t*5);m.root.rotation_euler=(0,0,.5*sin(t*2.2));[(setattr(o.location,'z',.05+2.4*k),setattr(o,'scale',(1-.4*k,1-.4*k,1))) for i,o in enumerate(R) for k in[((t*.8+i/4)%1)]];[setattr(l.data,'energy',700*(.4+.6*abs(sin(t*5+x)))) for l,x in L];grow(T,t,.10);a=mix(-.7,.3,ease(p));camh((2.9*sin(a),.9-3.2*cos(a),mix(.4,1.1,p)),(0,.8,1.80),27,t,.010)
    return u
# ================================================================ SEOUL
def f_win():
    W_((.02,.03,.09),.6);floor((.10,.08,.16),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(-.74,.36,(.5,.5,.55))))];m=skr((0,.9,.62),0,'grin',.88);g=nkr((-.74,.9,.36),.3,'flat',.70);c=cup(None,.62);C=Conf(60,3,.9);T=[big('SOUTH WINS?',(0,.4,3.06),.29,Y_(2.3),.02),big('NOT SO FAST',(-.64,.55,2.50),.150,RG(),.02)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.42;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));yes(m);m.idle(1.);m.mouth('flat' if n else 'grin');c.location=(0,.80,2.42+(0 if n else .08*abs(sin(t*9))));cross_(g,look=(.6,.2) if not n else (0,0),lid=.4);g.idle(1.);g.mouth('smirk' if n else 'flat');T[0].scale=(pops(t,.20) if not n else .001,)*3;grow(T[1],t,1.48);k=ease((t-1.0)/.25);camh(mix(mix((.6,-2.2,.6),(0,-2.7,1.6),ease(t/1.)),(-.70,-1.25,1.55),k),mix((0,.7,1.80),(-.62,.7,1.82),k),27,t,.008)
    return u
def f_seoul():
    daysky();lawn((.30,.38,.22));skyline(30,3,2.6,6.4,False,(.7,2.1));wire(-6.,-2.4,2.4);s=skr((0,1.15,0),0,'grin',.86);gd=[box((0,y,.012),(.10,.30,.01),mat('tpe',(1,.75,.02),.5,emit=.5),None,bev=0) for y in[-5.4+.62*i for i in range(10)]];n=nkr((.52,-6.0,0),pi,'smirk',.80);T=[big('SEOUL',(0,.8,2.86),.46,NVT(),.03),big('ONLY 50 KM!',(.62,-4.9,2.92),.27,RDK(),.03)]
    def u(p,t): s.pose(la=(1.2,.9),ra=(2.6,.25+.3*sin(t*10)),le=.4,re=.2,brow=.2);s.idle(1.);cross_(n);n.idle(1.);[setattr(o,'scale',(1,1,1) if t>1.15+.07*(9-i) else (.001,)*3) for i,o in enumerate(gd)];grow(T[0],t,.58);grow(T[1],t,1.75);k=ease((t-1.0)/1.3);camh(mix(mix((-.6,-1.9,1.2),(0,-2.2,1.4),ease(t)),(1.1,-8.4,2.7),k),mix((0,1.1,1.55),(0,.2,1.05),k),mix(27,30,k),t,.010)
    return u
def f_guns():
    W_((.55,.30,.18),.9,(.95,.62,.36));lawn((.34,.28,.16));light((-3,-4,5),(0,1.5,.5),620,.8,(1,.82,.62));light((3,-2,3),(0,1.5,.5),220,.8,(.7,.7,1));G_=[(cannon(None,.62),x,y) for x,y in((-.95,1.3),(0,1.3),(.95,1.3),(-.5,2.8),(.5,2.8),(-1.4,4.2),(0,4.2),(1.4,4.2))];[setattr(e,'location',(x,y,0)) for (e,b,f),x,y in G_];T=big('THEY CAN REACH IT',(0,.4,2.62),.205,RDK(),.03);P=[sph((0,0,-9),.1,mat('smk',(.8,.8,.82),1),None,seg=12) for _ in range(8)]
    def u(p,t):
        for i,((e,b,f),x,y) in enumerate(G_): d=.18+.13*((i*3)%8);q=t-d;f.scale=(.24,.40,.24) if 0<q<.09 else (.001,)*3;b.location.y=.1+.28*math.exp(-max(0,q)*7)*(q>0);P[i].location=(x,y-1.35-.25*max(0,q),1.25+.3*max(0,q)) if q>0 else (0,0,-9);P[i].scale=(max(.001,.08+.20*min(1,q*1.4)),)*3 if q>0 else (.001,)*3
        grow(T,t,.62);camh(mix((-1.3,-1.7,.35),(.5,-2.5,.8),ease(p)),(0,1.0,1.18),28,t,.020)
    return u
def f_main():
    W_((.006,.007,.014),.4);floor((.12,.12,.16),.4);s=skr((0,.7,0),0,'open',1.05);D=sweat(s);light((0,-.4,4.8),(0,.7,1.),950,.2,(1,.92,.80),'SPOT',.42);light((-2,-2.2,1.6),(0,.7,1.4),110,.4,(1,.25,.2));e=emp((0,.15,1.55));m=mat('rtc',(1,.05,.03),.4,emit=3);tor((0,0,0),.46,.018,m,e,(pi/2,0,0));tor((0,0,0),.27,.010,m,e,(pi/2,0,0));[box((x,0,z),(.22 if z==0 else .018,.01,.22 if x==0 else .018),m,e,bev=0) for x,z in((-.46,0),(.46,0),(0,.46),(0,-.46))];T=[big('MAIN CHARACTER',(0,.3,3.02),.205,Y_(2.3),.02),big('IN DANGER!',(0,.3,2.68),.30,RG(),.03)]
    def u(p,t): s.pose(la=(2.4,.35),ra=(2.4,.35),le=.3,re=.3,brow=.7,look=(.8*sin(t*9),0));s.idle(1.);drip(D,t);k=ease(t/.7);e.location=(mix(.5,0,k)*cos(t*7),.15,mix(1.2,1.62,k)+.15*(1-k)*sin(t*9));e.rotation_euler=(0,t*1.5,0);grow(T[0],t,.10);grow(T[1],t,.90);camh(mix((.7,-2.2,2.5),(0,-2.35,1.6),ease(p)),(0,.5,1.86),26,t,.010+.05*math.exp(-abs(t-1.05)*8))
    return u
# ================================================================ FAKE TOWN
def g_fake():
    daysky();lawn((.24,.42,.14));wd=mat('stu',(.62,.44,.24),.85,noise=5);cs=((.45,.68,.85),(.92,.78,.45),(.90,.55,.50),(.60,.80,.58),(.80,.78,.74))
    for i in range(5):
        x=-1.7+.85*i;h=1.5+.35*((i*2)%3);y=2.1+.12*(i%2);box((x,y,h/2),(.80,.05,h),mat('fk%d'%i,cs[i],.7),None,bev=0);box((x,y-.03,h+.03),(.88,.10,.07),mat('frf',(.55,.14,.10),.7),None,bev=0)
        for zz in range(int(h/.42)):
            for xx in(-.22,.22): box((x+xx,y-.030,.32+.42*zz),(.22,.008,.24),mat('fwn',(.12,.20,.32),.3),None,bev=0);box((x+xx,y-.036,.32+.42*zz),(.22,.006,.02),WHT(),None,bev=0);box((x+xx,y-.036,.32+.42*zz),(.02,.006,.24),WHT(),None,bev=0)
        box((x,y+.03,h/2),(.78,.02,h-.02),wd,None,bev=0);cap((x-.25,y+.05,h*.8),(x-.25,y+.95,0),.035,wd);cap((x+.25,y+.05,h*.8),(x+.25,y+.95,0),.035,wd);cap((x-.25,y+.5,h*.4),(x+.25,y+.5,h*.4),.03,wd)
    n=nkr((.1,1.0,0),0,'grin',.86);bk=emp((.42,2.85,0));br=box((0,0,1.05),(.07,.30,.06),wd,bk,bev=.01);W=nkr((-.15,3.0,0),pi,'open',.78);T=[big('NICE TOWN!',(0,.4,2.86),.31,NVT(),.02),big("IT'S FAKE",(0,.4,2.86),.38,RDK(),.03)];Q=big('EMPTY!',(0,3.2,2.72),.40,RDK(),.03);Q.rotation_euler=(pi/2,0,pi);R=big('PAINTED WINDOWS',(0,.4,2.86),.205,RDK(),.02)
    def u(p,t):
        n.pose(la=(1.4,.9),ra=(1.4,.9),le=.3,re=.3,brow=.2);n.idle(1.);hid(n.root,t>=4.0);b=3.12<t<4.0;W.pose(la=(1.5,.2),ra=(2.3,.2),le=.4,re=.3+.4*abs(sin(t*9)),brow=.6);W.idle(1.);T[0].scale=(pops(t,.55) if t<2.10 else .001,)*3;T[1].scale=(pops(t,2.14) if 2.12<t<3.1 else .001,)*3;Q.scale=(pops(t,3.2) if b else .001,)*3;grow(R,t,4.02)
        if t<3.12: camh(mix((-.5,-2.3,1.0),(0,-2.7,1.5),ease(t/2.2)),(0,1.,1.55),27,t,.007+.05*math.exp(-abs(t-2.2)*8))
        elif t<4.0: camh(mix((1.9,6.6,1.5),(.9,7.2,1.6),(t-3.12)/.88),(0,2.4,1.42),27,t,.010)
        else: camh(mix((-1.5,-.35,1.0),(-.9,-.1,1.15),(t-4.)),mix((-.6,2.1,1.35),(-.35,2.1,1.35),(t-4.)),24,t,.007)
    return u
def g_who():
    room((.28,.05,.04));a=skr((0,.6,0),0,'open',1.05);T=big('WHO DOES THAT?!',(0,.3,2.96),.215,WE(1.9));key3((0,.5,1.5),1.)
    def u(p,t): a.pose(la=(1.25,.95),ra=(1.25,.95),le=.9,re=.9,brow=.6,head=(0,0,.2*sin(t*9)));a.idle(1.);grow(T,t,.06);camh((0,mix(-2.4,-1.9,ease(p)),1.6),(0,.4,1.82),26,t,.007,roll=.08*sin(t*3))
    return u
# ================================================================ FLAGPOLES
def h_pole():
    daysky();lawn((.24,.42,.14));wire(1.9,-3,3,.6);F=[flg('kr',None,1.35,1.),flg('kp',None,1.7,1.)];a=skr((-.85,.75,0),.3,'smirk',.62);n=nkr((.50,.75,0),-.3,'flat',.62);T=[big('HUGE FLAGPOLE',(0,.2,3.3),.0001,RDK()),big('PETTIEST BEEF EVER',(0,.2,3.0),.0001,RDK())];P=[];S_=STEEL()
    for (e,f),x in zip(F,(-.95,.42)): e.scale=(1,1,1);[setattr(o,'hide_render',True) for o in e.children if o.type=='MESH'];P.append((e,f,cyl((x,1.1,.5),.035,1.,S_),sph((x,1.1,1.),.07,G()),x))
    Z=lambda i,t:(mix(.3,3.6,ease((t-.65)/.8)) if i==0 else mix(.3,5.4,ease((t-2.45)/.8)))
    L=[big('330 FT',(-1.05,.6,0),.40,NVT(),.02),big('525 FT',(.62,.6,0),.40,RDK(),.02)];B=big('PETTIEST BEEF',(0,-.2,2.02),.205,RDK(),.02)
    def u(p,t):
        for i,(e,f,c,g,x) in enumerate(P): z=Z(i,t);c.scale.z=z;c.location.z=z/2;g.location.z=z;s=1.15 if i==0 else 1.4;e.location=(x,1.1,0);f.location=(0,0,z-.35*s);f.scale=(s if z>.95 else .001,)*3;f.rotation_euler=(0,0,.2*sin(t*7+i));L[i].location.z=z-(1.15 if i==0 else 1.35)
        L[0].scale=(pops(t,1.35) if t<3.8 else .001,)*3;L[1].scale=(pops(t,3.15) if t<3.8 else .001,)*3;grow(B,t,3.92);q=ease((t-2.2)/.5);cross_(a,brow=-.4 if t<2.4 else .6,head=(-.25*(t>2.4),0,0),look=(.6*(t>2.4),.5*(t>2.4)));a.idle(1.);a.mouth('smirk' if t<2.4 else 'open');n.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.3);n.idle(1.);n.mouth('flat' if t<2.4 else 'smirk')
        k=ease((t-3.75)/.35);z=max(Z(0,t),Z(1,t));tg=mix((-.1,1.1,1.1),(-.05,1.1,z*.62+.25),ease(t/.8));camh(mix(mix((-.5,-2.6,.35),(.3,-4.6-.35*z,.45),ease((t-.5)/1.)),(0,-2.7,1.15),k),mix(tg,(-.15,.7,1.42),k),28,t,.010+.05*math.exp(-abs(t-3.95)*8))
    return u
# ================================================================ SQUADS
def bear_(*a,**k):
    s=importlib.util.spec_from_file_location('rus',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../rus_usa/scenes.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m.bear(*a,**k)
def i_squad():
    W_((.02,.025,.06),.6);floor((.12,.12,.2),.3);s=skr((-.92,.55,0),.35,'smirk',.84);u_=am((-.40,1.25,0),.15,'smirk',1.0,True);n=nkr((.92,.55,0),-.35,'smirk',.84);b=bear_((.42,1.3,0),-.15,'flat',1.08);light((-2.2,-2.6,3.4),(-.5,.9,1.2),420,.5,(.6,.75,1));light((2.4,-2.4,3.),(.5,.9,1.2),420,.5,(1,.55,.45));light((0,3.8,3),(0,1,1.4),420,.6,(.8,.8,1));T=[big('THE SQUADS',(0,.4,3.06),.31,Y_(2.3),.02),big('AMERICA!',(-.50,.4,2.72),.20,SKT(),.02),big('RUSSIA!',(.52,.4,2.72),.22,NKT(),.02),big('THAT ESCALATED.',(0,.4,3.06),.225,RG(),.03)]
    def u(p,t):
        A=ease((t-1.40)/.18);B=ease((t-2.46)/.18);hid(u_.root,t<1.38);hid(b.root,t<2.44);u_.root.location=(-.40,1.25,1.6*(1-A));b.root.location=(.42,1.3,1.6*(1-B));[(cross_(c,brow=-.6),c.idle(1.)) for c in(u_,b)]
        e=t>3.15;s.pose(la=(.4,.1),ra=(.95,.6),le=.4,re=.9,brow=-.3 if not e else .7,look=(0,0) if not e else (.9,0));n.pose(ra=(.4,.1),la=(.95,.6),re=.4,le=.9,brow=-.3 if not e else .7,look=(0,0) if not e else (-.9,0));[(c.idle(1.),c.mouth('smirk' if not e else 'open')) for c in(s,n)]
        T[0].scale=(pops(t,.10) if t<1.36 else .001,)*3;grow(T[1],t,1.42);grow(T[2],t,2.50);grow(T[3],t,3.55);k=ease((t-2.3)/.25);z=ease((t-3.1)/.3);camh(mix(mix(mix((-.2,-2.7,1.5),(-.7,-2.1,.8),ease(t/1.4)),(.7,-2.1,.8),k),(0,-3.0,1.7),z),mix(mix((-.35,.8,1.66),(.35,.8,1.66),k),(0,.8,1.72),z),27,t,.010+.07*(math.exp(-abs(t-1.58)*10)+math.exp(-abs(t-2.64)*10)))
    return u
def j_quiet():
    """serious part: a quiet city at night, lights in the windows, one candle"""
    W_((.010,.014,.032),.5,(.03,.035,.07));floor((.03,.035,.05),.35);A=skyline(34,7,3.0,7.2,True,(.8,2.6));cyl((0,.55,.18),.10,.36,mat('cdl',(.88,.84,.74),.6),None,bev=.015);f=sph((0,.55,.47),(.032,.032,.08),mat('flm',(1,.52,.12),.4,emit=9),None,seg=12);l=light((0,.45,.55),(0,.55,0),26,.06,(1,.58,.22));light((0,-2.6,2.4),(0,2,1),30,.8,(.6,.7,1));T=big('NOBODY WINS',(0,.8,2.02),.235,WE(1.4))
    def u(p,t): f.scale=(.032*(1+.1*sin(t*13)),.032,.08*(1+.14*sin(t*11)));l.data.energy=26*(1+.18*sin(t*12));T.scale=(pops(t,4.38,5),)*3;camh(mix((.45,-1.3,.7),(0,-2.6,1.05),ease(p)),mix((0,.6,.75),(0,.9,1.12),ease(p)),26,t,.003)
    return u
def m_end():
    ring_();a=nkr((-.54,.55,0),.35,'smirk',.98);n=skr((.54,.55,0),-.35,'smirk',.98);T=[big('NO NUKES.',(0,.3,3.10),.34,WE(1.9),.02),big('NO FRIENDS.',(0,.3,3.10),.30,WE(1.9),.02),big('1 VS 1',(0,.3,3.10),.46,Y_(2.3),.03),big('WHO YOU GOT?',(0,.3,3.10),.275,Y_(2.3),.02)];N=[big('NORTH?',(-.52,.3,2.70),.235,NKT()),big('SOUTH?',(.52,.3,2.70),.235,SKT())];La=light((-.54,-.8,4.6),(-.54,.6,.6),0,.15,(1,.6,.5),'SPOT',.36);Lb=light((.54,-.8,4.6),(.54,.6,.6),0,.15,(.6,.75,1),'SPOT',.36)
    def u(p,t):
        A=3.05<t<3.65;B=3.65<=t<4.18;La.data.energy=900*A+450*(t>4.18);Lb.data.energy=900*B+450*(t>4.18)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        [setattr(o,'scale',(pops(t,x) if x-.02<t<y else .001,)*3) for o,x,y in((T[0],1.05,1.70),(T[1],1.74,2.32),(T[2],2.36,4.16))];grow(T[3],t,4.2);grow(N[0],t,3.08);grow(N[1],t,3.70);a_=mix(-.9,0,ease(t/2.4));camh((2.9*sin(a_),.5-3.2*cos(a_),mix(.9,1.65,ease(t/2.4))),(0,.5,1.74),26,t,.010)
    return u
CUTS=[(0,a_trash,'cut'),(3.28,a_kpop,'cut'),(5.38,b_vs,'whip'),(8.84,b_war,'cut'),(12.80,c_sold,'whip'),(16.50,c_yikes,'cut'),(17.54,d_jet,'whip'),(20.14,d_bi,'cut'),(22.64,d_mus,'cut'),(24.06,d_cook,'cut'),(24.66,e_money,'whip'),(28.86,e_aura,'cut'),(30.60,f_win,'whip'),(33.05,f_seoul,'cut'),(36.20,f_guns,'cut'),(37.52,f_main,'cut'),(38.98,g_fake,'whip'),(43.98,g_who,'cut'),(45.32,h_pole,'whip'),(50.84,i_squad,'whip'),(55.92,j_quiet,'black'),(61.22,m_end,'whip')]
END=66.7
