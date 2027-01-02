"""Germany vs. Austria, a friendly debate on the 3D flag map: the Austrian village that can only be reached through Germany, soldiers, skiing, a tank in the Alps, thirty-one friends against a neutral country, the EU help that turns Germany against Germany, the World Cup of 1978 and the flight home, fighter jets as the last round. Generic figures, no logos. The quiet part: the one day in July 1866."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;auto=_load('mys_sgp','mys_sgp/scenes.py').auto;_p=_load('pol_cze','pol_cze/scenes.py');fir=_p.fir;chapel=_p.chapel;haus=_p.haus;_f=_load('fin_swe','fin_swe/scenes.py');winter=_f.winter;pine=_f.pine;skier=_load('nor_fin','nor_fin/scenes.py').skier;_a=_load('arg_eng','arg_eng/scenes.py');ball_=_a.ball_;goal_=_a.goal_;stad=_a.stad;_d=_load('db_cooper','db_cooper/scenes.py');seat=_d.seat;cabin=_d.cabin
INK=lambda:mat('ink',(.010,.010,.013),.95);DEY=lambda:mat('dey',(1,.66,.06),.4,emit=2.2);ATT=lambda:mat('atr',(1,.26,.24),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));CUP=lambda:mat('cup',(1,.62,.10),.2,.8,emit=.15)
NAT.update(ost=('rwr',0))
def aut(loc,rz=0,mood='smirk',k=1.):
    """Austria: red, white and red jumper, white ski helmet with red stripe and goggles pushed up"""
    c=nat('ost',loc,rz,mood,k);nohair(c);H=c.head;w=mat('hkw',(.92,.92,.92),.3);r=mat('shr',(.70,.015,.02),.35);sph((0,.05,.48),(.385,.37,.37),w,H,seg=36);box((0,.05,.68),(.13,.72,.36),r,H,bev=.06);[sph((d*.365,.0,.33),(.06,.11,.14),r,H,seg=18) for d in(-1,1)];sph((0,-.245,.645),(.255,.115,.115),mat('gog',(.03,.03,.04),.4),H,(-.35,0,0),seg=28);sph((0,-.300,.660),(.215,.085,.085),mat('gol',(1,.38,.05),.08,.3,emit=.35),H,(-.35,0,0),seg=28);return c
A_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(9.3,49.9),view=(10.4,50.9,6.2,.74,-.05),num=(10.3,46.0),col=DEY,pc='y',tk=(.20,.22,.17),k=.60,win=2.9)
B_=dict(n='Austria',t='AUSTRIA',h=.42,flag=('at',{}),f=aut,at=(15.0,47.75),view=(13.6,47.0,4.3,.74,.05),num=(13.4,45.35),col=ATT,pc='r',tk=(.24,.25,.17),k=.56,win=2.7)
class Duel_(Duel):
    def map(s,skip=()):
        M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,*((.22,.05) if n=='Austria' else (ra,m)));return M
PK=((7.2,45.9,.30),(8.6,46.5,.28),(9.9,46.6,.26),(10.6,47.15,.20),(11.6,47.05,.26),(12.7,47.1,.30),(13.5,46.95,.22),(11.8,46.4,.26))
D=Duel_(A_,B_,(-1,27,42,57),.55,50.,PK)
# ================================================================ HOOK: the village behind Germany
def alps(y0=13,k=1.,dx=0):
    rk=mat('gpk',(.30,.27,.25),.95,noise=8);sn=mat('gsn',(.92,.94,.97),.8)
    for x,y,h in((-4.2,0,5.6),(-1.4,2.6,7.2),(1.9,1.2,6.2),(4.8,.4,5.4),(-7,2,6.4),(7.6,2.4,6.6)): h*=k;cyl((x+dx,y0+y,h/2-.2),h*.60,h,rk,None,v=7,r2=.05);cyl((x+dx,y0+y,h*.80-.19),h*.60*.50,h*.41,sn,None,v=7,r2=.02)
def flagp(loc,cols,k=1.):
    e=emp(loc);e.scale=(k,)*3;cap((0,0,0),(0,0,1.9),.03,STEEL(),e);[box((.36,0,1.72-.16*i),(.70,.02,.16),mat('fp%d%d'%(int(c[0]*99),int(c[1]*99)),c,.7,emit=.1),e,bev=0) for i,c in enumerate(cols)];return e
ATF=((.80,.03,.05),(.93,.93,.93),(.80,.03,.05));DEF=((.02,.02,.02),(.75,.02,.03),(1,.66,.03))
def a_vill():
    daysky((.30,.58,.92));box((0,20,-.05),(60,90,.1),mat('lwn',(.16,.42,.10),.95,noise=9),None,bev=0);alps(12);lit=mat('wly',(1,.75,.35),.4,emit=.6);chapel((.95,4.6,0),.95);[haus(l,k,lit) for l,k in(((-1.0,3.6,0),.85),((-2.2,5.6,0),.95),((2.6,6.0,0),.95),((-.2,6.4,0),.9))];[fir(x,y,k) for x,y,k in((-3.2,4.2,1.1),(3.1,4.2,1.),(.2,8.,1.2),(-2.9,8.,1.3))];f=flagp((-.05,2.3,0),ATF,1.);H=hud(('AUSTRIA',.42,RDK(),.18,99),y=.90)
    def u(p,t): f.rotation_euler=(0,0,.25*sin(t*5));titles(H,t);camh(mix((1.1,-1.4,3.2),(0,-2.8,1.9),ease(t/1.4)),mix((0,5,1.0),(0,4,1.45),ease(t/1.4)),29,t,.008)
    return u
def a_drive():
    daysky((.30,.58,.92));box((0,20,-.05),(60,90,.1),mat('lwn',(.16,.42,.10),.95,noise=9),None,bev=0);alps(15);box((0,20,.005),(2.3,90,.02),mat('asp',(.11,.11,.125),.9,noise=30),None,bev=0);[box((0,-3+2.2*i,.02),(.09,1.2,.012),WHT(),None,bev=0) for i in range(22)]
    sg=emp((0,2.6,0));[cap((d*1.45,0,0),(d*1.45,0,2.25),.05,STEEL(),sg) for d in(-1,1)];box((0,0,2.30),(3.1,.10,.62),mat('sgb',(.02,.12,.50),.5,emit=.15),sg,bev=.03);text('GERMANY',(0,-.07,2.18),.34,WE(1.6),sg,ext=.006);[flagp((d*1.75,2.5,0),DEF,.85) for d in(-1,1)];[fir(x,y,k) for x,y,k in((-3.0,6.2,1.1),(3.1,6.6,1.2),(-3.6,9,1.3),(3.8,9.4,1.2))]
    A=auto((.75,.05,.04));A.scale=(1.25,)*3;c=aut((0,0,0),0,'grin',.62);S2=sweat(c);H=hud(('ONLY THROUGH...',.245,INK(),.10,2.06),('GERMANY?!',.37,RDK(),2.14,3.02),('BRO, WHAT?!',.33,INK(),3.10,99),y=.90)
    def u(p,t):
        o=t>3.05;y=mix(-.6,1.15,ease(t/2.9));A.location=(0,y,.012*sin(t*30)*(not o));A.rotation_euler=(0,0,pi if 0 else 0);c.root.location=(0,y+.05,.42+.012*sin(t*30)*(not o)+.10*abs(sin(t*13))*(3.05<t<3.7));c.root.rotation_euler=(0,0,0)
        c.pose(la=(1.35,-.25+.1*sin(t*6)),ra=(1.35,-.25-.1*sin(t*6)),le=.3,re=.3,brow=.2,look=(.4*sin(t*3),.3)) if not o else c.pose(la=(2.6,.3),ra=(2.6,.3),le=.3,re=.3,brow=.98,look=(0,.5));c.idle(1.);c.mouth('grin' if not o else 'open');drip(S2,t if o else -9);titles(H,t);z=sm(2.95,3.25,t);camh(mix(mix((1.5,-2.9,1.0),(.1,-3.6,1.75),ease(t/1.6)),(.15,-1.0,1.55),z),mix((0,1.6,1.35),(0,1.2,1.42),z),29,t,.009+.05*math.exp(-abs(t-3.1)*7))
    return u
def b_vs(): return D.vs(.10,.73,.42)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUND 1
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.46),[dict(i=1,t=0,tt=[('AUSTRIA',.38,ATT(),1.56,2.26),('23,000',.48,WE(2.),2.32,3.52)],kind='pawn',n=8,d=.28,ps=.48,ts=1.9,dt=.07),dict(i=0,t=3.66,tt=[('GERMANY',.37,DEY(),3.62,4.14),('190,000',.44,WE(2.),4.20,6.20)],kind='pawn',n=60,d=.27,ps=.55,ts=4.0,dt=.032)],(6.28,'1 : 0 GERMANY',.25,0))
# ================================================================ ROUND 2: skiing
def d_ski():
    winter();alps(17,1.1);T_=[emp((0,0,0)) for _ in range(12)]
    for i,e in enumerate(T_): pine(0,0,1.1+.1*(i%4),e)
    g=ger((0,0,0),0,'grin',.80);a=aut((0,0,0),0,'grin',.84);skier(g,(.05,.05,.06));skier(a,(.75,.05,.05));S2=sweat(g);SP=smoke(26,(.97,.98,1),.9);pile_=emp((-.72,1.35,-9));[sph((x,y,z),(r,r,r*.8),mat('snw2',(.84,.89,.96),.95,noise=5),pile_,seg=20) for x,y,z,r in((0,0,.15,.55),(-.35,.1,.1,.4),(.36,.05,.1,.42),(0,-.2,.05,.45))]
    MD=[]
    for i in range(9): e=emp(((i%3-1)*.15,-.30-.03*(i//3),1.00-.15*(i//3)),a.body);cyl((0,0,0),.075,.02,CUP(),e,(pi/2,0,0),bev=.005,v=20);box((0,.02,.10),(.035,.01,.14),RED(),e,bev=0);MD.append(e)
    FM=[(cyl((0,0,-9),.085,.025,CUP(),None,(pi/2,0,0),bev=.006,v=18),(i*.618)%1,(i*.37)%1) for i in range(22)];H=hud(('ROUND 2: SKIING!',.235,INK(),.05,1.34),('NOT BAD',.37,RDK(),1.90,2.62),('MOST SKI MEDALS!!',.215,INK(),3.50,5.70),('1 : 1',.60,RDK(),5.78,99),y=.90)
    def u(p,t):
        f=t>2.0;w=t>2.75
        for i,e in enumerate(T_): d=-1 if i%2 else 1;v=min(t,2.75);y=(i*1.5-v*6)%18-.5;e.location=(d*(2.7+.5*(i%3)),y,0)
        for c,x,i in((g,-.72,0),(a,.68,1)):
            q=t*7.5+i*.9;on=not(f if i==0 else w);c.root.location=(x+.06*sin(q*.5)*on,1.05-.15*i,.03*abs(sin(q))*on+(.14*abs(sin(t*9)) if i and w else 0));on and c.pose(la=(.55+.65*sin(q),.16),ra=(.55-.65*sin(q),.16),le=.35,re=.35,brow=-.3,look=((.8,-.8)[i],0),lean=.12)
        if f: q=ease((t-2.0)/.35);g.root.location=(-.72,1.2,-.35*q);g.root.rotation_euler=(-.5*q,0,.25*q);g.pose(la=(2.3,.7+.2*sin(t*11)),ra=(2.3,.7-.2*sin(t*11)),le=.3,re=.3,brow=.95,look=(.9,0))
        pile_.location.z=mix(-1.,0,ease((t-2.0)/.15)) if t>1.95 else -9
        if w: yes(a)
        for i,e in enumerate(MD): s=pops(t,3.45+.09*i,9);e.scale=(s,)*3;e.rotation_euler=(0,.15*sin(t*8+i),0)
        for i,o in enumerate(SP): h=(t-2.0-.01*i)/.8;o.location=(-.72+1.1*h*cos(i*1.7),1.1+.4*h*sin(i*1.7),.2+1.7*h*abs(sin(i*1.1))-1.5*h*h) if 0<h<1 else ((-1.3+2.6*((i*.37)%1),.3+2.2*((t*1.7+i/26)%1),.08) if t<1.95 else (0,0,-9));o.scale=(.07+.10*max(0,min(1,h)),)*3 if t>1.95 else (.035,)*3
        for o,x,y in FM: h=t-3.9-1.2*y;o.location=((x-.5)*3.2,1.9+1.2*y,3.4-1.5*h) if 0<h<2.2 else (0,0,-9);o.rotation_euler=(pi/2,0,t*6+x*9)
        for c in(g,a): c.idle(1.)
        g.mouth('grin' if not f else 'open');a.mouth('grin' if not w else 'open');drip(S2,t if f else -9);titles(H,t);z=sm(3.2,3.6,t)*(1-sm(5.55,5.8,t));camh(mix(mix((1.5,-2.2,.8),(0,-3.1,1.65),ease(t/1.3)),(.45,-1.55,1.45),z),mix((0,1.2,1.25),(.48,.9,1.22),z),30,t,.009+.05*math.exp(-abs(t-2.05)*6)+.04*math.exp(-abs(t-5.8)*8))
    return u
# ================================================================ STRATEGY
def e_strat():
    M=D.map();F=D.figs(M,1.);T=[]
    for i in range(12): o=emp((0,0,0));tank2(o,mat('tkD',(.24,.25,.20),.6),.135,1);T.append((o,10.0+.85*(i%4)+.35*((i//4)%2),49.9+.48*(i//4),i))
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,.85),('SEND THE TANKS!',.25,DEY(),.92,99));a=(M.P(10.6,50.6,.3),5.6,.72,-.05);b=(M.P(12.4,48.3,.3),3.7,.60,.05)
    def u(p,t):
        f=max(0,t-.85)
        for o,lo,la,i in T: g=min(f*.95,1.2);o.location=M.P(lo+.75*g,la-1.15*g,M.top);o.rotation_euler=(.04*sin(t*20+i),0,.35);k=pops(t,.25+.04*i,9);o.scale=(k,)*3
        yes(F[0]);F[1].pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.35,look=(-.8,.2))
        for c in F: c.idle(1.)
        F[0].mouth('open');F[1].mouth('smirk');titles(H,t);look(*fly(a,b,(t-.95)/1.0,1.0),t=t,amt=.008)
    return u
def e_alp():
    daysky((.30,.58,.92));clouds(16,8,5,(.97,.96,.95));rk=mat('gpk',(.30,.27,.25),.95,noise=8);sn=mat('gsn',(.92,.94,.97),.8);alps(13,.9)
    cyl((0,2.2,-.95),3.0,4.1,rk,None,v=9,r2=.85);cyl((0,2.2,.72),1.38,.90,sn,None,v=9,r2=.92,bev=.05)
    c=aut((-.12,1.95,1.02),0,'smirk',.66);ch=emp((-.12,2.12,1.16));w=mat('dkw',(.55,.28,.10),.6);s_=mat('dkc',(.85,.08,.08),.8);box((0,-.10,.16),(.46,.50,.04),s_,ch,bev=.01,rot=(.15,0,0));box((0,.24,.50),(.46,.04,.70),s_,ch,bev=.01,rot=(-.35,0,0));[cap((d*.25,-.36,-.10),(d*.25,.30,.24),.022,w,ch) for d in(-1,1)];[cap((d*.25,.24,-.10),(d*.25,-.30,.24),.022,w,ch) for d in(-1,1)]
    mg=emp((0,0,0));cyl((0,0,0),.075,.15,WHT(),mg,bev=.01);tor((.09,0,0),.045,.014,WHT(),mg,(pi/2,0,0));sph((0,0,.085),(.07,.07,.035),mat('crm',(.98,.95,.88),.8),mg,seg=14);ST=smoke(6,(1,1,1),.35);T=emp((0,0,-9));tank2(T,mat('tkD',(.24,.25,.20),.6),.42,1);g=ger((0,0,0),0,'open',.46);SP=smoke(14,(.97,.98,1),.8);flagp((.55,2.5,1.12),ATF,.62);H=hud(('AUSTRIA? CHILLING.',.215,RDK(),.10,1.86),('GOOD LUCK, BRO!!',.235,INK(),1.96,99),y=.92)
    def u(p,t):
        c.root.location=(-.12,1.90,.90);c.leg[0].rotation_euler=(-1.35,0,0);c.leg[1].rotation_euler=(-1.35,0,.12*sin(t*3));c.pose(la=(.6,.25),ra=(1.35,-.1),le=.3,re=.95,brow=.1,lid=.35,look=(.1,-.1 if t<2 else -.7),lean=-.18);c.idle(1.);c.mouth('smirk' if t<2. else ('grin' if sin(t*13)>-.3 else 'open'));mg.location=(.30,1.42,1.62+.01*sin(t*4))
        for i,o in enumerate(ST): f=(t*.6+i/6)%1;o.location=(.30+.04*sin(f*7+i),1.42,1.74+.35*f);o.scale=(.03+.05*f,)*3
        q=max(0,t-1.0);up=min(1,q/1.0);sl=ease((t-2.35)/1.0) if t>2.35 else 0;s=up*(1-sl)+0;wob=.05*sin(t*26)*(1.9<t<2.4);T.location=(1.10-.45*s+wob,.95+.25*s-.8*sl,mix(-.9,.55,s)-1.5*sl*sl) if t>1. else (0,0,-9);T.rotation_euler=(.75-.35*sl,.10*sin(t*20)*(sl>0)+.25,2.55+.9*sl);g.root.location=(T.location.x,T.location.y,T.location.z+.30) if t>1. else (0,0,-9);g.root.rotation_euler=(0,.2*sin(t*12),-.2);g.pose(la=(2.6,.4),ra=(2.6,.4),le=.3,re=.3,brow=.98,look=(-.3,.6));g.idle(1.);g.mouth('open')
        for i,o in enumerate(SP): h=(t-2.35-.03*i)/.8;o.location=(.75+.5*h*cos(i*2),.8,.3-.6*h+.4*abs(sin(i))) if 0<h<1 else (0,0,-9);o.scale=(.05+.12*max(0,min(1,h)),)*3
        titles(H,t);z=sm(1.7,2.1,t);camh(mix(mix((-1.3,-1.2,2.6),(0,-2.0,1.95),ease(t/1.4)),(.15,-2.6,1.95),z),mix((0,1.9,1.72),(.12,1.7,1.42),z),29,t,.008)
    return u
# ================================================================ PARTNERS
def room(): W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,4.2,2),(12,.1,8),mat('wl8',(.07,.08,.28),.85),None,bev=0);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));light((0,-.6,3.8),(0,2.2,1.6),280,.8,(1,.95,.88))
def i_part():
    room();g=ger((-.55,.75,0),.15,'smirk',.86);P=[]
    for i in range(31): r=i//8;x=-1.75+.30*(i%8)+.15*(r%2);o=pawn('bwrsgyb'[i%7],(x,1.45+.42*r,-9),1.15);P.append((o,.30*r,i))
    box((1.02,.9,.20),(.9,.9,.02),mat('spt',(.8,.8,.7),.9,emit=.25),None,bev=0).location.z=.005;a=aut((1.02,.85,0),-.1,'flat',.72);S2=sweat(a);tw=emp((0,0,-9));r=random.Random(2);[tor((0,0,0),.13+.03*r.random(),.010,mat('tmb',(.50,.32,.12),.9),tw,(r.random()*6,r.random()*6,0)) for _ in range(9)];H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.84),('31 FRIENDS!!',.31,DEY(),1.30,2.50),('NEUTRAL...',.34,WE(1.8),3.22,99),y=.88)
    def u(p,t):
        o=t>2.55
        for q,z,i in P: k=ease((t-1.0-.025*i)/.2);q.location.z=mix(-1.2,z*.55,k)+.06*abs(sin(t*9+i))*(k>.9)*(not o);hid(q,k<=0)
        yes(g) if 1.2<t<2.5 else (g.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=-.3,lid=.3,look=(.8,0)));g.idle(1.);g.mouth('open' if 1.2<t<2.5 else 'smirk');a.pose(la=(.15,.1),ra=(.15,.1),le=.1,re=.1,brow=.95,look=(.9*sin(t*2.2),0) if t>2.6 else (-.9,.1)) ;a.idle(1.);a.mouth('sad' if t>3.0 else 'flat');drip(S2,t if t>2.6 else -9);h=t-2.7;tw.location=(2.2-1.7*h,.42,.17+.18*abs(sin(h*6))) if h>0 else (0,0,-9);tw.rotation_euler=(0,-h*9,0);titles(H,t);z=sm(2.45,2.75,t);camh(mix(mix((-1.2,-2.0,1.2),(-.05,-3.0,1.8),ease(t/1.1)),(.95,-1.5,1.35),z),mix((-.1,1.3,1.35),(.98,.9,1.08),z),30,t,.008)
    return u
def i_eu():
    room();R_=emp((0,4.05,2.55));[star((.62*cos(a),0,.62*sin(a)),.12,CUP() if 0 else mat('eus',(1,.72,.05),.4,emit=1.3),R_) for a in[i*pi/6 for i in range(12)]];box((0,4.13,2.55),(2.5,.04,1.75),mat('eub',(.005,.03,.35),.7,emit=.25),None,bev=.02);g=ger((-.84,.85,0),.35,'smirk',.80);a=aut((.20,.90,0),-.2,'grin',.70);g2=ger((1.15,.65,-9),-.45,'grin',.78);S2=sweat(g);S3=sweat(g2);H=hud(('WAIT...',.38,Y_(2.3),.10,1.10),('BOTH ARE IN THE EU!',.20,WE(2.),1.16,1.90),('THE EU HAS TO HELP!',.20,WE(2.),1.98,3.52),('GERMANY HELPS...',.235,DEY(),3.62,5.20),('VS GERMANY?!',.29,RG(),5.28,99),y=.90)
    def u(p,t):
        R_.rotation_euler=(0,.25*sin(t),0);s=t>3.6;v=t>5.2;k=ease((t-3.75)/.35);g2.root.location=(mix(2.6,.90,k),.72,.18*abs(sin(t*12))*(0<k<1)) if s else (0,0,-9)
        if t<1.1: fists(g,t,0,1);a.pose(la=(1.2,.5),ra=(1.2,.5),le=1.,re=1.,brow=.9,look=(-.8,0))
        elif not s: g.pose(la=(1.1,.8),ra=(1.1,.8),le=1.2,re=1.2,brow=.9,look=(.5*sin(t*5),.6));a.pose(la=(.5,.1),ra=(2.6,.1),le=.3,re=.15,brow=.3,look=(-.6,.4))
        else:
            g.pose(la=(1.1,.8),ra=(1.1,.8),le=1.2,re=1.2,brow=.97,look=(.9,0)) if not v else g.pose(la=(.6,.1),ra=(1.55,-.05),le=.3,re=.05,brow=.97,look=(.9,0));cross_(a,look=(-.8,0))
        if s: fists(g2,t,1,-1) if not v else g2.pose(la=(1.55,-.05),ra=(.6,.1),le=.05,re=.3,brow=.97,look=(-.9,0))
        for c in(g,a,g2): c.idle(1.)
        g.mouth('smirk' if t<1.1 else ('flat' if not v else 'open'));a.mouth('open' if t<3.6 else 'grin');g2.mouth('grin' if not v else 'open');drip(S2,t if t>3.9 else -9);drip(S3,t if v else -9);titles(H,t);z=sm(5.0,5.3,t);camh(mix(mix((.9,-2.1,1.3),(0,-3.1,1.75),ease(t/1.1)),(.04,-3.0,1.62),z),(.03,1.0,1.52),30,t,.008+.06*math.exp(-abs(t-5.3)*7))
    return u
# ================================================================ PLOT TWIST: 1978 and the flight home
def j_cup():
    C=stad(False,60,3);goal_(3.6,1.35,1.95);g=ger((.0,3.1,0),0,'flat',.86);a=aut((-.55,.75,0),.35,'grin',.86);B=ball_(.16);S2=sweat(g);CF=[box((0,0,-9),(.07,.01,.10),(RED(),WHT())[i%2],None,bev=0) for i in range(34)];H=hud(('PLOT TWIST!',.34,RDK(),.06,1.04),('WORLD CUP 1978',.255,INK(),1.12,2.64),('3 : 2 AUSTRIA!!',.265,RDK(),3.30,4.16),('BOTH ARE OUT',.27,INK(),4.24,99),y=.92)
    def u(p,t):
        for i,(o,f) in enumerate(C): o.location.z+=0;o.rotation_euler=(0,.2*sin(t*9+f),0)
        q=(t-2.75)/.42;B.location=(-.25,.45,.16) if q<0 else ((mix(-.25,.95,min(1,q)),mix(.45,4.0,min(1,q)),.16+1.25*min(1,q)) if q<1 else (.95,4.0,max(.16,1.41-2.5*(q-1)**2)));B.rotation_euler=(-t*9*(0<q<1.5),0,0);d=ease((t-2.9)/.35);o=t>4.2
        g.root.location=(mix(.25*sin(t*3),-.85,d),3.1,0+.35*sin(min(1,max(0,(t-2.9)/.5))*pi));g.root.rotation_euler=(0,-.9*d*(1-sm(3.7,4.0,t)),0);g.pose(la=(2.4,.5),ra=(2.4,.5),le=.3,re=.3,brow=.9 if t>3. else -.3,look=(.6*(t>3.2),0)) if not o else g.pose(la=(1.9,-.3),ra=(1.9,-.3),le=1.7,re=1.7,brow=.97,look=(0,-.6));g.idle(1.);g.mouth('flat' if t<3.1 else ('open' if not o else 'sad'));a.leg[1].rotation_euler=(mix(.7,-1.1,ease((t-2.62)/.16))*(2.3<t<3.1),0,0)
        (a.pose(la=(.5,.3),ra=(.5,.3),le=.4,re=.4,brow=-.2,look=(.4,.1)) if t<3.15 else yes(a) if not o else a.pose(la=(1.2,.8),ra=(1.2,.8),le=1.1,re=1.1,brow=.97,look=(0,.2)));a.root.location.z=.16*abs(sin(t*10))*(3.15<t<4.2);a.root.rotation_euler=(0,0,.35+2.2*0);a.idle(1.);a.mouth('grin' if t<3.15 else ('open' if not o else 'flat'))
        for i,x in enumerate(CF): f=t-3.2-.03*(i%17);x.location=(((i*.618)%1-.5)*3.4+.1*sin(f*6+i),1.+2.*((i*.37)%1),3.6-1.25*f) if 0<f<2.6 else (0,0,-9);x.rotation_euler=(f*5+i,f*3,i)
        drip(S2,t if t>3.3 else -9);titles(H,t);z=sm(3.1,3.5,t);camh(mix(mix((1.3,-2.0,.8),(.1,-3.0,1.7),ease(t/1.3)),(.35,-2.5,1.55),z),mix((0,1.6,1.35),(-.05,1.6,1.32),z),30,t,.009+.06*math.exp(-abs(t-3.2)*6))
    return u
def j_plane():
    W_((.10,.12,.18),.8,(.35,.38,.50));cabin(3,2.0,1.);[seat(0,y) for y in(.95,2.1,3.2)];g=ger((-.31,.80,.05),.12,'flat',.84);a=aut((.31,.80,.05),-.12,'flat',.84);S2=sweat(g);S3=sweat(a);light((0,-2.2,2.4),(0,.8,1.3),230,.7,(1,.93,.84));light((-1.2,-1.,2.2),(-.3,.8,1.3),90,.4,(.8,.88,1));B=emp((0,0,0));cyl((0,0,0),.085,.02,CUP(),B,(pi/2,0,0),v=18);H=hud(('THE SAME PLANE?!',.235,RDK(),.60,2.14),('AWKWARD...',.33,RDK(),2.22,99),y=.86)
    def u(p,t):
        B.location=(0,0,-9);o=t>2.15
        for c,d in((g,1),(a,-1)):
            c.leg[0].rotation_euler=(-1.45,0,0);c.leg[1].rotation_euler=(-1.45,0,0);c.root.location.z=.06+.012*sin(t*14);x=.95*d if .7<t<1.9 else -.95*d;c.pose(la=(.55,-.15),ra=(.55,-.15),le=.9,re=.9,brow=.9 if o else -.3,look=(x,.5*o),head=(0,0,(-.30*d if not .7<t<1.9 else .18*d)));c.idle(1.);c.mouth('flat' if not(.7<t<1.9) else 'open')
        drip(S2,t if o else -9);drip(S3,t+.4 if o else -9);titles(H,t);camh(mix((.5,-2.6,1.9),(0,-1.9,1.55),ease(t/1.)),mix((0,.8,1.35),(0,.8,1.40),sm(2.1,3.2,t)),mix(29,33,sm(2.1,3.2,t)),t,.010)
    return u
# ================================================================ FINAL ROUND
def k_jet(): return D.count(('LAST ROUND!',.37,Y_(2.4),.05,.80),[dict(i=1,t=0,tt=[('FIGHTER JETS!',.31,Y_(2.4),.86,1.62),('AUSTRIA?',.36,ATT(),1.68,2.32),('15',.62,WE(2.),2.38,3.04)],kind='jet',n=3,ts=1.9,dt=.12,k=.85,org=(12.9,46.7,3,1.35,.8),z=.85),dict(i=0,t=3.20,tt=[('GERMANY?',.35,DEY(),3.16,4.12),('200+!!',.55,WE(2.),4.18,5.48)],kind='jet',n=36,ts=3.6,dt=.030,k=.72,org=(7.1,53.0,7,1.15,1.05),z=.95)],(5.56,'2 : 1 GERMANY',.25,0))
# ================================================================ July 1866 (quiet)
def dawn():
    W_((.10,.09,.13),.8,(.42,.30,.26));box((0,20,-.05),(60,60,.1),mat('lwd',(.10,.12,.06),.95,noise=9),None,bev=0);[sph((x,y,-.6),(rx,3.,h),mat('hld',(.07,.085,.06),.95,noise=8),None,seg=36) for x,y,rx,h in((-4,13,7,2.2),(4.5,15,8,2.9),(0,21,11,3.8))];light((3.4,8,3.2),(0,2,.6),620,1.6,(1,.66,.42));light((-3,-3.4,4),(0,1,1),300,1.4,(.60,.68,.95));sph((1.9,24,3.9),(.8,.2,.8),mat('sun_',(1,.62,.36),.5,emit=2.2),None,seg=28);m=mat('mst',(.80,.74,.74),1,alpha=.10);return [(sph((x,y,.35),(2.2,.9,.28),m,None,seg=18),x,i) for i,(x,y) in enumerate(((-2,3.4),(1.8,4.8),(-1,6.6),(2.4,8.4),(0,10.5)))]
def cannon(loc,rz,k=1.):
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;w=mat('cnw',(.17,.10,.05),.8);b=mat('cnb',(.20,.17,.11),.35,.7);cyl((0,-.35,.62),.11,1.5,b,e,(pi/2-.12,0,0),r2=.08,bev=.01);cap((0,.1,.55),(0,1.25,.06),.07,w,e)
    for d in(-1,1): tor((d*.42,0,.46),.42,.04,w,e,(0,pi/2,0));[cap((d*.42,0,.46),(d*.42,.40*cos(a),.46+.40*sin(a)),.018,w,e) for a in[i*pi/4 for i in range(8)]]
    return e
def l_field():
    F=dawn();cannon((-.95,2.6,0),.5,.95);cannon((1.05,3.2,0),-.6,.95);H=hud(('1866',.50,WE(1.6),.10,1.06),('ONE SINGLE DAY',.26,WE(1.6),3.42,4.16),('7,000+ KILLED',.27,WE(1.6),4.22,99),y=.88)
    def u(p,t):
        for o,x,i in F: o.location.x=x+.12*t*(1 if i%2 else -1)
        titles(H,t);camh(mix((.15,-2.2,1.3),(0,-2.9,1.6),ease(p)),(0,2.6,1.20),28,t,.002)
    return u
def l_cross():
    F=dawn();r=random.Random(5);w=mat('crw',(.34,.25,.17),.9,noise=8);FL=mat('flr_',(.60,.03,.03),.7,emit=.06)
    for j in range(7):
        for i in range(-4,5):
            x=i*.78+.39*(j%2);y=.9+1.05*j
            if abs(x)>.9+.45*y: continue
            e=emp((x,y,0),None,(0,.04*r.uniform(-1,1),.08*r.uniform(-1,1)));box((0,0,.34),(.075,.05,.70),w,e,bev=.01);box((0,-.005,.48),(.34,.045,.075),w,e,bev=.01);j%2==0 and [sph((.09*cos(a),-.12+.05*sin(a),.05),(.045,.045,.035),FL,e,seg=10) for a in(0,2,4)]
    H=hud(('NOBODY NEEDS THIS WAR',.180,WE(1.7),.06,99),y=.88)
    def u(p,t):
        for o,x,i in F: o.location.x=x+.12*t*(1 if i%2 else -1)
        titles(H,t);camh(mix((.1,-1.5,1.5),(0,-1.9,1.75),ease(p)),(0,2.6,.70),28,t,.002)
    return u
# ================================================================ the open question
def n_alp():
    daysky((.30,.58,.92));alps(13,1.);rk=mat('gpk',(.30,.27,.25),.95,noise=8);sn=mat('gsn',(.92,.94,.97),.8);C=[]
    for f,x,d in((ger,-.82,1),(aut,.82,-1)): cyl((x,2.0,-.9),1.35,3.0,rk,None,v=8,r2=.42);cyl((x,2.0,.45),.68,.45,sn,None,v=8,r2=.44,bev=.04);C.append((f((x,1.9,.66),d*.4,'smirk',.70),d))
    clouds(14,6,2,(.97,.96,.95));H=hud(('UP IN THE ALPS?',.25,INK(),.10,99),y=.92)
    def u(p,t):
        for i,(c,d) in enumerate(C): fists(c,t,i,d);c.idle(1.);c.mouth('smirk' if sin(t*8+i)>0 else 'grin')
        titles(H,t);camh(mix((1.6,-.6,3.0),(0,-2.2,1.95),ease(t/1.3)),mix((0,4,1.2),(0,2.0,1.35),ease(t/1.3)),29,t,.009)
    return u
def m_end(): return D.end(-1,.06,.64,1.60)
CUTS=[(0,a_vill,'cut'),(1.60,a_drive,'whip'),(6.06,b_vs,'whip'),(7.22,b_who,'cut'),(7.92,c_sold,'whip'),(15.16,d_ski,'whip'),(21.94,e_strat,'whip'),(24.36,e_alp,'cut'),(28.24,i_part,'whip'),(32.08,i_eu,'cut'),(38.18,j_cup,'whip'),(43.52,j_plane,'cut'),(46.80,k_jet,'whip'),(53.62,l_field,'black'),(59.94,l_cross,'cut'),(61.70,n_alp,'whip'),(63.50,m_end,'whip')]
END=66.3
