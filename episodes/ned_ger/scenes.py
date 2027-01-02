"""Netherlands vs. Germany, a friendly debate on the 3D flag map: two armies that share one tank battalion, soldiers, stealth jets that are still parked in America, the flat country that floods itself (1672), more bikes than people, two phone calls that end at the other side, World Cups as the last round. Generic figures, no logos. The quiet part: Rotterdam, May 1940."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_n=_load('ned_bel','ned_bel/scenes.py');dut=_n.dut;_poly_=_n._poly_;handset=_load('emu_war','emu_war/scenes.py').handset;nohair=_load('egy_tur','egy_tur/scenes.py').nohair;hair0=_n.hair0;cup=_load('ger_fra','ger_fra/scenes.py').cup;_c=_load('isl_gbr','isl_gbr/scenes.py');cod=_c.cod;TL=_c.TL
INK=lambda:mat('ink',(.010,.010,.013),.95);NLT=lambda:mat('nlt',(1,.42,.06),.4,emit=2.3);DET=lambda:mat('det',(1,.80,.12),.4,emit=2.2);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));TKM=lambda:mat('tkD',(.24,.25,.20),.6)
NAT.update(f72=('bwb',0))
A_=dict(n='Netherlands',t='NETHERLANDS',h=.31,flag=('nl',{}),f=dut,at=(5.9,52.15),view=(5.1,51.75,3.7,.76,.05),num=(3.72,52.5),col=NLT,pc='o',tk=(.20,.24,.14),k=.50,win=2.7)
B_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(10.3,50.6),view=(10.3,50.6,6.0,.74,-.05),num=(10.3,46.6),col=DET,pc='y',tk=(.20,.22,.17),k=.66,win=3.0)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,*((.20,.04) if n=='Netherlands' else (ra,m)));return M
D=Duel_(A_,B_,(-3,20,44.5,57.5),.72,51.)
# ================================================================ pieces
def bike(c=(.85,.05,.04),k=1.):
    """Dutch city bike, rolls toward -y"""
    e=emp((0,0,0));e.scale=(k,)*3;m=mat('bk%d%d'%(int(c[0]*99),int(c[2]*99)),c,.35);W=[]
    for y in(-.52,.52):
        w=emp((0,y,.34),e);tor((0,0,0),.31,.030,BLK(),w,(0,pi/2,0));[cap((0,0,0),(0,.30*cos(a),.30*sin(a)),.007,STEEL(),w) for a in[i*pi/4 for i in range(8)]];W.append(w)
    P=dict(r=(0,.52,.34),b=(0,.05,.32),s=(0,.20,.86),h=(0,-.36,.92),f=(0,-.52,.34));[cap(P[a],P[b],.026,m,e) for a,b in(('r','b'),('b','s'),('r','s'),('b','h'),('f','h'),('s','h'))];box((0,.22,.92),(.16,.26,.06),BLK(),e,bev=.025);cap((-.27,-.30,1.06),(.27,-.30,1.06),.022,STEEL(),e);cap((0,-.36,.92),(0,-.33,1.06),.020,STEEL(),e);[cap((d*.27,-.30,1.06),(d*.27,-.18,1.04),.030,BLK(),e) for d in(-1,1)];sph((0,-.44,.88),(.06,.05,.06),WE(1.6),e,seg=12);sph((.14,-.32,1.10),(.045,.045,.04),G(),e,seg=12);box((0,-.50,.80),(.34,.24,.20),mat('krb',(.50,.30,.12),.9,noise=12),e,bev=.02);return e,W
def btank(p=None,k=1.):
    """friendly big tank, gun toward -y; returns body, turret"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('btk',(.17,.21,.12),.6);d=mat('btd',(.10,.12,.07),.7);box((0,0,.62),(1.9,2.5,.50),m,e,bev=.12)
    for s in(-1,1): box((s*1.02,0,.42),(.42,2.85,.72),d,e,bev=.24);[cyl((s*1.24,-1.0+.5*i,.36),.20,.06,STEEL(),e,(0,pi/2,0),v=18,bev=.01) for i in range(5)]
    t=emp((0,.15,.90),e);box((0,0,.24),(1.35,1.45,.48),m,t,bev=.14);cyl((0,-1.45,.26),.085,1.9,d,t,(pi/2,0,0),v=20);cyl((0,-2.36,.26),.125,.24,d,t,(pi/2,0,0),v=20,bev=.02);cyl((0,.15,.50),.36,.07,d,t,v=26,bev=.02);return e,t
def room_(c=(.07,.08,.28)): W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,4.2,2),(12,.1,8),mat('wq%d'%int(c[0]*99),c,.85),None,bev=0);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));light((0,-.6,3.8),(0,2.2,1.6),280,.8,(1,.95,.88))
def grass(c=(.16,.40,.10)): box((0,20,-.05),(60,90,.1),mat('lwn%d'%int(c[1]*99),c,.95,noise=9),None,bev=0)
def sun_l(): light((-4,-5,6),(0,1,1),720,.7,(1,.94,.84));light((4,-3,3),(0,1,1),210,1,(.6,.8,1))
def mill(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,1.1),.62,2.2,mat('wmb',(.42,.20,.12),.9,noise=9),e,r2=.42);cyl((0,0,2.4),.46,.5,mat('wmt',(.10,.09,.10),.8),e,r2=.10);s=emp((0,-.52,2.25),e);[(cap((0,0,0),(1.45*cos(a),0,1.45*sin(a)),.03,WHT(),s),box((.85*cos(a),-.02,.85*sin(a)),(1.1,.02,.26),PAP(),s,bev=0,rot=(0,-a,0))) for a in(0,pi/2,pi,3*pi/2)];return s
# ================================================================ HOOK: one tank, two crews
def a_tank():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass();sun_l();e,T=btank(None,.95);e.location=(0,3.6,0);a=dut((-.78,.95,0),.45,'grin',.90);b=ger((.78,.95,0),-.45,'grin',.90);S2=sweat(b);P=emp((0,.62,-.24));box((0,0,.42),(.40,.36,.84),mat('pdd',(.95,.55,.03),.5),P,bev=.04);cyl((0,-.02,.86),.21,.06,mat('hzy',(1,.66,.02),.5),P,bev=.01);bt=cyl((0,-.02,.93),.145,.12,mat('rdb',(.95,.02,.02),.25,emit=.7),P,bev=.03);SP=smoke(22,(.97,.97,.98),.7);FL=[box((0,0,-9),(.09,.01,.12),(mat('cf1',(1,.35,.02),.5),mat('cf2',(1,.75,.05),.5),WHT())[i%3],None,bev=0) for i in range(30)]
    H=hud(('THE SAME TANKS!',.25,RDK(),.95,2.72),('WHO SHOOTS?!',.33,INK(),2.80,99),y=.91)
    def u(p,t):
        o=t>2.62;f=t>3.66;q=t-3.66;T.rotation_euler=(0,0,(.30*sin(t*2.2) if not o else .42*sin(t*9))*(not f));e.rotation_euler=(0,0,.42);e.location=(-.15,3.6+(.35*math.exp(-q*5) if f else 0),.02*abs(sin(t*18))*(t<2.6));bt.location.z=.93-.07*f
        for c,d in((a,1),(b,-1)):
            if not o: c.pose(**{('ra' if d>0 else 'la'):(1.7,-.1),('la' if d>0 else 'ra'):(.9,-.4)},le=.3,re=.3,brow=.3,look=(d*.6,.2))
            elif not f: c.pose(**{('ra' if d>0 else 'la'):(1.25+.25*sin(t*14+d),-.30),('la' if d>0 else 'ra'):(1.1,.1)},le=.15,re=.15,brow=-.8,look=(d*.9,-.2))
            else: c.pose(la=(2.4,.5),ra=(2.4,.5),le=.3,re=.3,brow=.98,look=(d*.3,.4))
            c.idle(1.);c.root.location=(-d*(.78-.10*o+.25*min(1,max(0,q)*5)),.95,.10*abs(sin(t*9+d))*(t<2.5));c.root.rotation_euler=(0,(-d*.10*sin(t*12)*(not f)*o),d*.45);c.mouth('grin' if not o else 'open')
        for i,x in enumerate(SP): h=(q-.006*i)/1.1;x.location=(.5*h*cos(i*2.4),.45-1.5*h*(.3+.7*((i*.37)%1)),1.02+.55*h*sin(i*2.4)+.3*h) if 0<h<1 else (0,0,-9);x.scale=(.07+.17*max(0,min(1,h)),)*3
        for i,x in enumerate(FL): h=q-.004*i;x.location=(1.9*h*cos(i*2.4)*(.3+.7*((i*.61)%1)),.2-.9*h*((i*.37)%1),1.2+2.6*h*abs(sin(i*1.3))-2.2*h*h) if 0<h<1.3 else (0,0,-9);x.rotation_euler=(h*8+i,h*6,i)
        drip(S2,t if o else -9);titles(H,t);z=sm(2.5,2.85,t);camh(mix(mix((1.7,-1.7,.55),(0,-3.2,2.15),ease(t/1.3)),(0,-3.0,2.1),z),mix((0,2.2,1.05),(0,1.0,1.28),ease(t/1.5)),30,t,.009+.13*math.exp(-max(0,q)*5)*f)
    return u
def b_vs(): return D.vs(.12,.94,.60)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUND 1
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.72),[dict(i=0,t=0,tt=[('NETHERLANDS',.30,NLT(),1.82,2.62),('45,000',.48,WE(2.),2.70,3.92)],kind='pawn',n=14,d=.20,ps=.42,ts=2.1,dt=.06),dict(i=1,t=4.04,tt=[('GERMANY',.37,DET(),4.00,4.70),('190,000',.44,WE(2.),4.78,6.74)],kind='pawn',n=60,d=.27,ps=.55,ts=4.5,dt=.032)],(6.82,'1 : 0 GERMANY',.25,1))
# ================================================================ ROUND 2: stealth jets
def d_park():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass((.15,.33,.10));sun_l();box((0,6,.0),(7.5,17,.03),mat('tar',(.13,.13,.145),.9,noise=26),None,bev=0);y_=mat('ylw',(1,.66,.03),.5,emit=.2);[box((d*1.0,2.9,.03),(.07,2.6,.012),y_,None,bev=0) for d in(-1,1)];box((0,4.2,.03),(2.07,.07,.012),y_,None,bev=0);hg=mat('hng',(.42,.45,.50),.6);cyl((0,9.5,.2),2.9,3.4,hg,None,(pi/2,0,0),v=36,bev=.02);cyl((0,7.78,.2),2.55,.05,mat('hgd',(.05,.06,.08),.9),None,(pi/2,0,0),v=36,bev=0);sg=emp((1.28,2.2,0));cap((0,0,0),(0,0,1.15),.03,STEEL(),sg);box((0,-.02,1.22),(.92,.05,.42),mat('sgb',(.02,.12,.50),.5,emit=.15),sg,bev=.02);text('MY JETS',(0,-.06,1.15),.19,WE(1.5),sg,ext=.004)
    c=ger((-.30,1.0,0),0,'grin',.90);S2=sweat(c);K=emp((0,0,0));box((0,0,0),(1.72,.03,1.16),WHT(),K,bev=.02);box((0,-.02,.05),(1.60,.01,.94),mat('psk',(.95,.45,.18),.6,emit=.45),K,bev=0);box((0,-.027,-.28),(1.60,.01,.28),mat('psd',(.75,.42,.18),.7,emit=.2),K,bev=0);sph((.52,-.03,.30),(.13,.01,.13),mat('pss',(1,.85,.35),.5,emit=1.8),K,seg=24);ct=mat('cct',(.05,.30,.08),.7)
    for x,k in((-.64,1.),(.66,.8)): cap((x,-.05,-.30),(x,-.05,-.30+.42*k),.045*k,ct,K);cap((x,-.05,-.12),(x+.13*k,-.05,-.10),.03*k,ct,K);cap((x+.13*k,-.05,-.10),(x+.13*k,-.05,.06),.03*k,ct,K)
    J=jet(None,.34);J.parent=K;J.location=(0,-.30,-.05);J.rotation_euler=(.25,0,.9);h=mat('cwh',(.45,.24,.09),.8);e=emp((-.20,-.44,.07),K);cyl((0,0,0),.17,.022,h,e,bev=.008,v=24);cyl((0,0,.07),.095,.13,h,e,r2=.07,bev=.01,v=20);e.rotation_euler=(0,-.15,0);text('HOWDY!',(0,-.05,-.53),.13,mat('rdq',(.75,.02,.02),.5),K,ext=.003)
    H=hud(('ROUND 2: STEALTH JETS!',.190,INK(),.05,1.52),('FIRST ONES...',.28,RDK(),1.96,3.16),('IN AMERICA?!',.30,RDK(),3.90,99),y=.92)
    def u(p,t):
        o=t>3.30;k=ease((t-3.28)/.30);c.root.rotation_euler=(0,0,.9*sin(t*2.6)*(not o))
        c.pose(la=(.3,.1),ra=(2.25,-.35),le=.1,re=1.5,brow=.2,look=(.9*sin(t*2.6),.1)) if 1.4<t<3.3 else (c.pose(la=(1.2,.5),ra=(1.2,.5),le=.4,re=.4,brow=.4) if not o else c.pose(la=(.6,.3),ra=(.6,.3),le=.5,re=.5,brow=.98,look=(.9,.1)));c.idle(1.);c.mouth('grin' if t<1.6 else ('flat' if not o else 'open'));c.root.location.x=mix(-.30,-.86,k);c.root.location.y=mix(1.0,1.25,k);c.root.location.z=.10*abs(sin(t*9))*(t<1.3)
        K.scale=(.80,)*3;K.location=(mix(3.,.26,k),.55,1.42+.02*sin(t*4)) if t>3.25 else (0,0,-9);K.rotation_euler=(0,.06*sin(t*5)+.05,-.05);e.location.z=.07+.05*abs(sin(t*9));drip(S2,t if o else -9);titles(H,t);camh(mix(mix((1.6,-1.7,.7),(0,-2.9,1.6),ease(t/1.2)),(-.10,-2.9,1.62),k),mix((0,2.2,1.05),(.02,1.0,1.38),max(k,ease(t/1.6)*.6)),30,t,.008+.05*math.exp(-abs(t-3.5)*7))
    return u
def d_fifty(): return D.count(('NETHERLANDS?',.30,NLT(),.05,.86),[dict(i=0,t=0,tt=[('50+!!',.60,WE(2.2),1.20,1.90)],kind='jet',n=52,ts=.72,dt=.014,k=.50,org=(1.9,53.1,9,.68,.42),z=.85)],(1.98,'1 : 1',.60,0))
# ================================================================ STRATEGY
def e_roll():
    M=D.map();F=D.figs(M,1.);T=[]
    for i in range(15): o=emp((0,0,0));tank2(o,TKM(),.120,1);T.append((o,9.0+.85*(i%5),53.0-.62*(i//5)+.2*(i%2),i))
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,1.16),('IT\'S ALL FLAT!',.29,DET(),2.50,99),y=.84);a=(M.P(9.4,51.5,.3),5.6,.72,-.05);b=(M.P(7.0,52.1,.3),4.2,.60,.05)
    def u(p,t):
        f=max(0,t-1.15)
        for o,lo,la,i in T: o.location=M.P(lo-1.25*min(f,2.6),la,M.top);o.rotation_euler=(.04*sin(t*20+i),0,-pi/2);k=pops(t,.30+.035*i,9);o.scale=(k,)*3
        yes(F[1]);F[0].pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.35,look=(.8,.2))
        for c in F: c.idle(1.)
        F[1].mouth('open');F[0].mouth('smirk');titles(H,t);look(*fly(a,b,(t-1.2)/1.0,1.0),t=t,amt=.008)
    return u
def e_flood():
    M=D.map();F=D.figs(M,1.);a,b=F;wm=mat('fld',(.03,.28,.62),.12,alpha=.86);R=gm.data()['Netherlands'][:2];wv=_poly_(M,R,wm);T=[]
    for i in range(8): o=emp((0,0,0));tank2(o,TKM(),.120,1);T.append((o,6.1+.50*(i%4)+.2*(i//4),52.75-.42*(i//4)-.9*(i//4),i))
    H=hud(('THE OLD TRICK...',.255,NLT(),.15,1.78),('FLOOD IT!!',.42,WE(2.2),1.90,99),y=.86);v0=(M.P(6.4,52.0,.3),4.5,.66,.05);v1=(M.P(5.5,52.0,.35),3.6,.60,-.06)
    def u(p,t):
        k=ease((t-1.95)/.75);wv.location.z=mix(-.35,.10,k)+.012*sin(t*6);o=t>1.85
        (a.pose(la=(.4,.1),ra=(2.2,-.35+.15*sin(t*10)),le=.3,re=.5,brow=.3,lid=.2,look=(.6,0)) if not o else yes(a));b.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3) if not o else b.pose(la=(2.3,.5),ra=(2.3,.5),le=.3,re=.3,brow=.95,look=(-.6,0))
        for c in F: c.idle(1.)
        for q,lo,la,i in T: q.location=M.P(lo,la,M.top+(.12+.03*sin(t*7+i))*k);q.rotation_euler=(.25*k*sin(t*5+i),.22*k*sin(t*4+2*i),-pi/2+.9*k*sin(t*1.5+i))
        a.root.location.z=M.top+.10*abs(sin(t*9))*o;a.mouth('smirk' if not o else 'open');b.mouth('flat' if not o else 'open');titles(H,t);z=sm(.7,1.7,t);look(v0[0].lerp(v1[0],z),mix(v0[1]*(1.15-.15*ease(t/.9)),v1[1],z),mix(v0[2],v1[2],z),mix(v0[3],v1[3],z),t=t,amt=.008+.07*math.exp(-abs(t-2.05)*6))
    return u
def f1672(loc,rz,k):
    c=nat('f72',loc,rz,'flat',k);nohair(c);H=c.head;hair0(H,mat('sdh',(.06,.03,.015),.6));h=mat('wdh',(.05,.04,.04),.8);cyl((0,.02,.60),.58,.03,h,H,bev=.01);cyl((0,.03,.73),.33,.26,h,H,r2=.29,bev=.04);tor((0,.03,.64),.335,.03,mat('hbb',(.05,.12,.60),.6),H);cap((.28,.05,.66),(.52,.28,.98),.055,mat('fea',(.93,.93,.92),.9),H);_n.people.moustache(H,mat('sdh',(.06,.03,.015),.6),1.1);return c
def f_wet():
    W_((.34,.50,.68),1.,(.90,.84,.72));clouds(18,9,5,(.95,.93,.90));s=Sea(cy=9,w=40,d=30,amp=.025,col=(.03,.10,.12));sun_l();ml=[mill((2.5,8.2,0),1.),mill((-3.4,11,0),.9)];[cyl((x,y,.25),.05,.9,mat('fnc',(.30,.19,.10),.9),None) for x,y in((-2.6,4.2),(-1.6,4.4),(-.6,4.6),(.5,4.8),(1.6,5.0))];P=[f1672((x,y,-.42),0,k) for x,y,k in((-.72,.85,.90),(.10,2.0,.88),(-1.45,2.3,.86))];n=dut((.9,1.0,-9),-.3,'grin',.88);rf=emp((0,0,0));tor((0,0,0),.46,.16,mat('rng',(1,.40,.05),.4),rf);C=cod(None,.42);S2=sweat(P[0]);H=hud(('1672',.58,INK(),.10,1.02),('FRENCH ARMY: STUCK!',.205,RDK(),1.10,2.98),('JUST ADD WATER',.27,INK(),3.14,99),y=.91)
    def u(p,t):
        s.set(t);o=t>2.95;[setattr(x,'rotation_euler',(0,t*1.1+i,0)) for i,x in enumerate(ml)]
        for i,c in enumerate(P): k=min(t,1.0)*.35;c.root.location.y=(.85,2.0,2.3)[i]+.35-k;c.root.location.z=-.42+.05*abs(sin(t*6+i))*(t<1);c.root.rotation_euler=(0,.07*sin(t*6+i),.1*sin(t*3+i));c.pose(la=(1.9,.7),ra=(1.9,.7),le=.5,re=.5,brow=.95,look=((.9 if o and i==0 else .4*sin(t*4+i)),-.4*(not o)));c.idle(1.);c.mouth('open' if sin(t*9+i*2)>0 and not o else 'flat')
        k=ease((t-2.55)/.45);x=mix(2.5,.62,k);n.root.location=(x,.45,-.42+.05*sin(t*5)) if t>2.5 else (0,0,-9);n.pose(la=(.95,-.45),ra=(.95,-.45),le=1.6,re=1.6,brow=-.1,lid=.35,look=(-.6,0));n.idle(1.);n.mouth('smirk' if sin(t*12)<.2 else 'open');rf.location=(x,.45,.16+.05*sin(t*5)) if t>2.5 else (0,0,-9);h=(t-1.2)/.9;C.location=(mix(.55,-.25,h),.55,.25+1.5*h-1.6*h*h) if 0<h<1 else (0,0,-9);C.rotation_euler=(0,.9-1.8*h,0);TL(C).rotation_euler=(0,0,.7*sin(t*25))
        drip(S2,t if t>1.2 else -9);titles(H,t);z=sm(2.5,2.95,t);camh(mix(mix((-1.2,-2.0,1.0),(-.15,-2.8,1.5),ease(t/1.2)),(.04,-2.5,1.55),z),mix((-.4,1.1,1.15),(.02,1.1,1.25),ease(t/1.3)),29,t,.008+.05*math.exp(-abs(t-1.15)*8))
    return u
# ================================================================ PLOT TWIST: bikes
def g_bike():
    daysky((.34,.56,.85));clouds(18,9,5,(.97,.96,.95));sun_l();box((0,14,-.05),(40,50,.1),mat('pvm',(.38,.36,.35),.9,noise=16),None,bev=0);box((0,14,.005),(3.0,50,.012),mat('bkl',(.50,.10,.06),.9,noise=20),None,bev=0)
    for d in(-1,1):
        for j in range(5): h=(3.1,3.7,3.3)[(j+(d>0))%3];x=d*3.1;y=3.2+1.65*j;c=((.42,.17,.09),(.62,.50,.30),(.20,.26,.34),(.48,.12,.10))[(j*2+(d>0))%4];box((x,y,h/2),(1.5,1.55,h),mat('hz%d'%int(c[0]*99),c,.9,noise=9),None,bev=.02);cyl((x,y,h+.24),.78,.5,mat('hzr',(.12,.09,.09),.8),None,v=4,r2=.25).rotation_euler=(0,0,pi/4);[box((x-d*.77,y-.38+.76*a,.9+1.0*b),(.03,.40,.60),WHT(),None,bev=0) for a in(0,1) for b in range(3) if 1.2+1.0*b<h];[box((x-d*.785,y-.38+.76*a,.9+1.0*b),(.03,.30,.50),mat('wnb',(.08,.14,.22),.15),None,bev=0) for a in(0,1) for b in range(3) if 1.2+1.0*b<h]
    Cb=((.85,.05,.04),(.02,.18,.55),(1,.42,.03),(.04,.35,.14),(.05,.05,.06),(.95,.70,.05));r=random.Random(4);B=[bike(Cb[i%6],.92) for i in range(20)];X=[((-1.15,-.55,.60,1.15)[i%4]+.08*r.uniform(-1,1),4.5+1.15*(i//4)*1.3+.5*r.random()+(i%4)*.25) for i in range(20)];g=ger((0,1.05,0),0,'flat',.90);d1=dut((0,0,-9),0,'grin',.62);S2=sweat(g);H=hud(('PLOT TWIST!',.33,RDK(),.10,1.10),('24 MILLION BIKES',.235,INK(),1.22,2.00),('18 MILLION PEOPLE',.225,INK(),2.06,2.74),('DING DING!!',.34,RDK(),2.80,99),y=.91)
    def u(p,t):
        o=t>2.7
        for i,((e,W),(x,y)) in enumerate(zip(B,X)):
            yy=y-.5*t-3.9*max(0,t-1.75);a=max(0,1-abs(yy-1.0)/1.3);e.location=(x+(.38 if x>0 else -.38)*a*(abs(x)<.75),yy,.03*abs(sin(t*16+i)));e.rotation_euler=(0,.10*sin(t*7+i),0);[setattr(w,'rotation_euler',(-yy/.3,0,0)) for w in W]
        y0=B[1][0].location.y;e=B[1][0];d1.root.location=(e.location.x,y0+.20,.56);d1.root.rotation_euler=(0,0,0);d1.leg[0].rotation_euler=(-.9+.4*sin(t*14),0,0);d1.leg[1].rotation_euler=(-.9-.4*sin(t*14),0,0);d1.pose(la=(1.1,0),ra=(1.1,0),le=.2,re=.2,brow=-.5);d1.idle(1.);d1.mouth('open')
        g.pose(la=(.9,-.3),ra=(.9,-.3),le=1.2,re=1.2,brow=.3,look=(.7*sin(t*3),0)) if t<1.2 else (g.pose(la=(.5,.3),ra=(.5,.3),le=.5,re=.5,brow=.95,look=(0,.2)) if not o else g.pose(la=(2.7,-.2),ra=(2.7,-.2),le=.2,re=.2,brow=.98,look=(.9*sin(t*12),0)));g.root.rotation_euler=(0,0,(pi if 0 else 0)+(.5*sin(t*20)*o));g.root.location.z=.10*abs(sin(t*14))*o;g.idle(1.);g.mouth('flat' if t<1.2 else 'open');drip(S2,t if t>1.2 else -9);titles(H,t);z=sm(1.0,1.5,t);camh(mix(mix((1.2,-1.8,.7),(.1,-2.7,1.6),ease(t/1.)),(0,-3.0,1.95),z),mix((0,1.2,1.3),(0,2.0,1.20),z),30,t,.009+.05*math.exp(-abs(t-2.9)*6))
    return u
# ================================================================ PARTNERS: two phone calls
def h_tank():
    room_();e,T=btank(None,.72);e.location=(.55,2.5,0);e.rotation_euler=(0,0,.28);g=ger((-.82,.70,0),.40,'smirk',.84);handset(g,1,False);S2=sweat(g);d=dut((0,0,-9),0,'grin',.62);handset(d,1,False);lid=cyl((0,0,0),.27,.05,mat('btd',(.10,.12,.07),.7),None,bev=.02);H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,.84),('HELLO, TANKS?',.285,DET(),.94,2.30),('HOI!!',.56,NLT(),2.42,99),y=.88)
    def u(p,t):
        o=t>2.36;k=ease((t-2.34)/.22);x,y=.50,2.62;d.root.location=(x,y,mix(.05,1.0,k)+.05*abs(sin(t*10))*o);d.root.rotation_euler=(0,0,-.25);hid(d.root,t<2.3);d.pose(ra=(2.2,-.1),re=1.7,la=(2.5,.3+.3*sin(t*12)),le=.3,brow=.4,look=(-.5,0));d.idle(1.);d.mouth('open' if sin(t*13)>-.2 else 'grin');lid.location=(x+.38*k,y+.05,1.02+.28*k);lid.rotation_euler=(0,1.2*k,0)
        g.pose(ra=(2.2,-.1),re=1.7,la=(.9,.3),le=.5,brow=.3 if not o else .98,look=(.3 if not o else .95,.1));g.root.rotation_euler=(0,0,.40+.35*k);g.idle(1.);g.mouth('open' if (o or (.9<t<2.2 and sin(t*15)>0)) else 'smirk');T.rotation_euler=(0,0,.05*sin(t*3));e.location.z=.01*abs(sin(t*25));drip(S2,t if o else -9);titles(H,t);z=sm(2.2,2.5,t);camh(mix(mix((-1.1,-2.0,1.2),(0,-2.9,1.62),ease(t/1.1)),(-.04,-2.9,1.60),z),mix((0,1.1,1.25),(-.02,1.3,1.32),z),30,t,.008+.05*math.exp(-abs(t-2.45)*7))
    return u
def h_boss():
    room_((.20,.10,.06));box((.52,1.35,.42),(1.55,.62,.84),OAK(),None,bev=.03);box((.52,1.02,.52),(.78,.04,.26),mat('npl',(.02,.08,.35),.4),None,bev=.02);text('THE BOSS',(.52,.99,.46),.155,WE(1.6),None,ext=.005);ch=emp((.55,2.0,0));m=mat('chl',(.16,.03,.03),.5);box((0,.25,1.0),(.92,.14,1.5),m,ch,bev=.07);box((0,-.05,.55),(.86,.60,.14),m,ch,bev=.05);[tor((x,4.1,2.4),.30,.045,G(),None,(pi/2,0,0)) for x in(-.9,1.6)];a=dut((-.84,.60,0),.40,'smirk',.84);handset(a,1,False);S2=sweat(a);g=ger((0,0,0),0,'grin',.74);g.root.parent=ch;g.root.location=(0,-.10,.44);handset(g,1,False);[box((-.16+.085*i,-.27,.90),(.07,.03,.05),q,g.body,bev=0) for i,q in enumerate((RED(),G(),WHT()))]
    H=hud(('HELLO, BOSS?',.30,NLT(),.15,1.92),('HALLO!!',.46,DET(),2.30,3.90),('AWKWARD!',.40,Y_(2.3),4.02,99),y=.88)
    def u(p,t):
        o=t>2.1;k=ease((t-1.95)/.45);w=t>3.98;ch.rotation_euler=(0,0,pi*(1-k));g.pose(ra=(2.2,-.1),re=1.7,la=(2.4,.3+.3*sin(t*12)) if not w else (.5,.1),le=.3,brow=.5 if not w else .98,look=(-.5 if not w else -.95,.1));g.idle(1.);g.mouth('open' if 2.2<t<3.9 and sin(t*13)>-.3 else 'grin' if not w else 'flat')
        a.pose(ra=(2.2,-.1),re=1.7,la=(.9,.3),le=.5,brow=.3 if not o else .98,look=(.4 if not o else (.95 if t<4.3 else 0),.1));a.root.rotation_euler=(0,0,mix(.40,.75,k)*(1-.8*sm(4.2,4.4,t)));a.idle(1.);a.mouth(('open' if sin(t*15)>0 else 'grin') if t<1.5 else ('smirk' if not o else ('open' if not w else 'flat')));drip(S2,t if o else -9);titles(H,t);z=sm(1.5,2.3,t);y=sm(3.9,4.2,t);camh(mix(mix((-1.0,-2.0,1.3),(-.1,-2.9,1.65),ease(t/1.1)),mix((.02,-2.8,1.58),(0,-2.9,1.6),y),z),mix((-.1,1.1,1.28),mix((.02,1.2,1.35),(0,1.1,1.3),y),z),30,t,.008+.05*math.exp(-abs(t-2.3)*7))
    return u
# ================================================================ FINAL ROUND: World Cups
def k_cup():
    def extra(M,F):
        C=[]
        for i,(lo,la) in enumerate(((8.5,51.5),(12.1,51.5),(8.9,49.75),(11.8,49.75))): o=cup(None,.62);C.append((o,M.P(lo,la,M.top),4.72+.13*i))
        tb=emp(tuple(M.P(4.2,51.55,M.top)));r=random.Random(2);tw=mat('tmb',(.50,.32,.12),.9);[tor((0,0,.14),.10+.03*r.random(),.008,tw,tb,(r.random()*6,r.random()*6,0)) for _ in range(9)]
        def u(t,v):
            for i,(o,q,d) in enumerate(C): k=ease((t-d)/.22);o.location=q+Vector((0,0,2.4*(1-k)+.05*abs(sin(t*9+i))*(t>d+.3)));o.rotation_euler=(0,0,t*1.5+i);hid(o,t<d)
            h=t-3.1;tb.location=M.P(7.3-2.6*h,51.45,M.top+.05+.10*abs(sin(h*6)));hid(tb,not 0<h<1.15)
        return u
    return D.count(('LAST ROUND!',.37,Y_(2.4),.05,.62),[dict(i=0,t=0,tt=[('WORLD CUPS!',.34,Y_(2.4),.68,1.30),('NETHERLANDS?',.29,NLT(),1.38,2.10),('3 FINALS...',.34,WE(2.),2.18,3.08),('0 CUPS',.48,WE(2.),3.16,4.02)],kind='ship',n=0,org=(0,0,1,1,1),ts=9),dict(i=1,t=4.14,tt=[('GERMANY?',.35,DET(),4.10,4.66),('FOUR!!',.52,WE(2.2),4.76,5.62)],kind='ship',n=0,org=(0,0,1,1,1),ts=9)],(5.70,'2 : 1 GERMANY',.25,1),extra)
# ================================================================ May 1940 (quiet)
def ruins():
    W_((.10,.09,.12),.8,(.40,.30,.27));box((0,20,-.05),(60,60,.1),mat('ash',(.10,.095,.095),.95,noise=14),None,bev=0);b=mat('rub',(.15,.11,.10),.95,noise=10);r=random.Random(9)
    for x,y,w,h in((-2.6,5.0,1.3,1.7),(2.9,5.6,1.4,2.1),(-4.3,7.5,1.6,2.5),(4.6,8.0,1.5,1.6),(-1.7,9.0,1.2,1.3),(2.0,9.6,1.3,1.5)):
        n=6
        for i in range(n): q=h*r.uniform(.35,1.);box((x-w/2+w*(i+.5)/n,y,q/2),(w/n+.01,.22,q),b,None,bev=0)
        for i in range(2): box((x-w*.22+w*.44*i,y-.115,h*.30),(w*.16,.02,h*.20),mat('hol',(.03,.025,.03),1),None,bev=0)
    for _ in range(46): x=r.uniform(-4.5,4.5);y=r.uniform(2.6,9);k=r.uniform(.08,.26);box((x,y,k*.3),(k*1.6,k,k),b,None,bev=.01,rot=(r.random(),r.random(),r.random()*3))
    t=mat('chs_',(.19,.16,.15),.95,noise=8);box((0,11,1.9),(1.5,1.5,3.8),t,None,bev=.03);box((-.42,11,4.0),(.6,1.4,.9),t,None,bev=.03);box((.35,11,3.9),(.35,1.3,.35),t,None,bev=.02);[box((d*.36,10.23,2.7),(.26,.04,1.1),mat('hol',(.03,.025,.03),1),None,bev=.05) for d in(-1,1)];box((0,10.23,.55),(.5,.04,1.1),mat('hol',(.03,.025,.03),1),None,bev=.05);light((3.4,9,3.2),(0,4,.8),700,1.6,(1,.66,.42));light((-3,-3.4,4),(0,2,1),330,1.4,(.60,.68,.95));sph((2.4,24,4.1),(.8,.2,.8),mat('sun_',(1,.62,.36),.5,emit=2.0),None,seg=28);light((0,-4,3),(0,6,1.2),900,3,(.85,.80,.82));clouds(20,7,5,(.42,.34,.33));return []
def l_rot():
    Q=ruins();H=hud(('1940',.50,WE(1.6),.10,1.06),('ROTTERDAM',.36,WE(1.6),1.14,3.40),('HUNDREDS ARE KILLED',.205,WE(1.6),3.50,99),y=.88)
    def u(p,t):
        for o,x,y,i in Q: f=(t*.10+i/18)%1;o.location=(x+.6*f+.15*sin(i*2),y,.4+3.6*f);o.scale=(.5+1.4*f,)*3
        titles(H,t);camh(mix((.15,-1.6,1.25),(0,-2.3,1.55),ease(p)),(0,4.5,1.75),28,t,.002)
    return u
def l_tulip():
    Q=ruins();r=random.Random(3);st=mat('stm_',(.06,.16,.05),.9);wt=mat('tlw',(.92,.90,.86),.7,emit=.08);A=[]
    for i in range(60): y=.5+2.6*(i/60)**1.2;x=r.uniform(-1.0-.45*y,1.0+.45*y);h=r.uniform(.28,.44);e=emp((x,y,0));cap((0,0,0),(0,0,h),.009,st,e);sph((0,0,h+.05),(.050,.050,.075),wt,e,seg=12);[sph((.028*cos(a),.028*sin(a),h+.07),(.032,.032,.070),wt,e,seg=10) for a in(0,2.1,4.2)];sph((.05,0,.12),(.02,.04,.11),st,e,seg=8);A.append((e,r.random()*6))
    H=hud(('NOBODY NEEDS THIS WAR',.180,WE(1.7),.06,99),y=.88)
    def u(p,t):
        for o,x,y,i in Q: f=(t*.10+.3+i/18)%1;o.location=(x+.6*f+.15*sin(i*2),y,.4+3.6*f);o.scale=(.5+1.4*f,)*3
        [setattr(e,'rotation_euler',(.05*sin(t*1.1+f),.07*sin(t*.9+f),0)) for e,f in A];titles(H,t);camh(mix((.1,-1.3,1.0),(0,-1.6,1.2),ease(p)),(0,2.6,.95),28,t,.002)
    return u
# ================================================================ the open question
def n_feet():
    W_((.34,.50,.68),1.,(.90,.84,.72));clouds(18,9,5,(.95,.93,.90));s=Sea(cy=9,w=40,d=30,amp=.03,col=(.03,.12,.15));sun_l();ml=mill((2.4,8.2,0),1.);a=dut((-.68,1.0,-.30),.45,'smirk',.92);b=ger((.68,1.0,-.30),-.45,'smirk',.92);C=cod(None,.50);H=hud(('WET FEET EDITION',.24,INK(),.95,99),y=.91)
    def u(p,t):
        s.set(t);ml.rotation_euler=(0,t*1.2,0)
        for i,(c,d) in enumerate(((a,1),(b,-1))): fists(c,t,i,d);c.idle(1.);c.root.location.z=-.30+.08*abs(sin(t*7+i));c.mouth('smirk' if sin(t*8+i)>0 else 'grin')
        h=(t-.75)/1.0;C.location=(mix(.75,-.75,h),.45,.10+2.5*h-2.5*h*h) if 0<h<1 else (0,0,-9);C.rotation_euler=(0,.9-1.8*h,0);TL(C).rotation_euler=(0,0,.7*sin(t*25));titles(H,t);camh(mix((1.3,-1.6,.55),(0,-2.8,1.45),ease(t/1.2)),mix((0,1,.9),(0,1,1.22),ease(t/1.2)),30,t,.009)
    return u
def m_end(): return D.end(-1,.08,.74,1.52)
CUTS=[(0,a_tank,'cut'),(4.12,b_vs,'whip'),(5.42,b_who,'cut'),(6.34,c_sold,'whip'),(14.30,d_park,'whip'),(18.94,d_fifty,'whip'),(21.66,e_roll,'whip'),(25.10,e_flood,'cut'),(28.58,f_wet,'whip'),(33.56,g_bike,'whip'),(37.66,h_tank,'whip'),(41.20,h_boss,'cut'),(46.28,k_cup,'whip'),(53.66,l_rot,'black'),(59.20,l_tulip,'cut'),(60.56,n_feet,'whip'),(62.50,m_end,'whip')]
END=65.3
