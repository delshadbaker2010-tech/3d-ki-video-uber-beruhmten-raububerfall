"""Brazil vs. Portugal, a friendly debate on the 3D flag map: the years when Rio was the capital of Portugal, Napoleon in an empty palace, soldiers, jets, NATO and its small print, a sunburnt landing, the prince who ghosted his dad, and two countries that took in each other's exiles. The last part is quiet. Generic figures."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
bra=_load('bra_arg','bra_arg/scenes.py').bra;_pe=_load('por_esp','por_esp/scenes.py');por=_pe.por;nap=_load('ita_fra','ita_fra/scenes.py').nap;king=_load('can_aus','can_aus/scenes.py').king;crown=_load('ger_fra','ger_fra/scenes.py').crown;sailship=_load('egy_tur','egy_tur/scenes.py').sailship
_f=_load('fin_swe','fin_swe/scenes.py');child=_f.child;grown=_f.grown;scase=_f.scase;_i=_load('aus_idn','aus_idn/scenes.py');palm_=_i.palm_;sea_=_i.sea_;_g=_load('gbr_ger','gbr_ger/scenes.py');puffs=_g.puffs;puff=_g.puff
NAT.update(prz=('ggg',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);BRT=lambda:mat('brt',(.25,1,.32),.4,emit=2.);PTT=lambda:mat('ptt',(1,.30,.25),.4,emit=2.3);BRD=lambda:mat('brd',(.0,.20,.05),.7)
A_=dict(n='Brazil',t='BRAZIL',h=.46,flag=('br',{}),f=bra,at=(-50.5,-9.5),view=(-51,-12,9.2,.74,.10),num=(-43.0,-31.0),col=BRT,pc='g',tk=(.10,.30,.10),k=1.05,win=4.0)
B_=dict(n='Portugal',t='PORTUGAL',h=.42,flag=('pt',{'panel':1}),f=por,at=(-8.1,40.7),view=(-9.5,40.2,4.0,.76,.05),num=(-12.6,38.0),col=PTT,pc='r',tk=(.16,.26,.13),k=.40,win=2.3)
D=Duel(A_,B_,(-88,34,-38,62),.22,20.)
# ================================================================ HOOK: the capital jumps over the ocean
def a_cap():
    M=D.map();a=bra(M.P(-54.,-8.,M.top),0,'smirk',1.05);b=por(M.P(-7.9,41.1,M.top),0,'flat',.42);[lean(c) for c in(a,b)];C=emp((0,0,0));st=emp((0,0,0),C);q=emp((0,0,.0),st);q.scale=(1.5,)*3;crown(q);P0=M.P(-9.0,38.9,M.top+.05);P1=M.P(-43.6,-21.5,M.top+.05);n=26;dm=mat('dsh',(1,.8,.1),.5,emit=1.6);DS=[(sph((0,0,-9),(.05,.05,.05),dm,None,seg=8),(i+.5)/n) for i in range(n)];H=hud(('CAPITAL OF PORTUGAL?',.225,Y_(2.3),.05,2.06),('BRAZIL?!',.56,BRT(),2.12,2.98),('WRONG CONTINENT!!',.27,WE(2.),3.06,99))
    arc=lambda f:P0.lerp(P1,f)+Vector((0,0,2.0*sin(pi*f)))
    def u(p,t):
        k=ease((t-1.30)/.82);C.location=arc(k)+Vector((0,0,.05*abs(sin(t*6))*(k>=1 or k<=0)));C.rotation_euler=(0,0,t*2+k*9);s=mix(.62,1.5,k)*(1+.35*math.exp(-abs(t-2.16)*8)*(t>2.1));C.scale=(s,)*3
        for o,f in DS: o.location=arc(f) if f<k else (0,0,-9)
        b.pose(la=(1.5,.7),ra=(1.5,.7),le=1.3,re=1.3,brow=.95,look=(-.8,.2)) if t>1.35 else cross_(b);yes(a) if t>2.15 else a.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.3);[c.idle(1.) for c in(a,b)];a.mouth('open' if t>2.15 else 'flat');b.mouth('open' if t>1.35 else 'smirk');titles(H,t)
        v0=(M.P(-9.0,39.8,.45),mix(4.6,3.5,ease(t/.9)),.70,.05);v1=(M.P(-48,-15,.5),7.0,.72,-.05);v2=(M.P(-30,13,.3),19.5,.92,0.);v=fly(v0,v1,(t-1.35)/.78,5.);v=fly(v,v2,(t-3.0)/.6,2.) if t>3. else v;look(*v,t=t,amt=.009+.06*math.exp(-abs(t-2.15)*8))
    return u
def march_(c,t,i=0): w=t*10+i*.9;c.pose(la=(.3+.8*sin(w),.1),ra=(.3-.8*sin(w),.1),le=.5,re=.5,brow=-.5,lid=.15)
def a_nap():
    W_((.30,.20,.20),.9,(.95,.62,.40));clouds(18,10,5,(.85,.60,.45));gr=mat('grd',(.20,.16,.07),.95,noise=8);box((0,8,-.05),(40,40,.1),gr,None,bev=0);a=nap((0,.9,0),0,'flat',1.0);S_=[]
    for i in range(18):
        e=emp((0,0,0));bl=mat('frb',(.02,.05,.24),.9);sph((0,0,.55),(.17,.14,.32),bl,e,seg=14);box((0,-.13,.60),(.13,.05,.40),WHT(),e,bev=.01);sph((0,0,.98),(.13,.13,.14),SKIN_(),e,seg=14);cyl((0,0,1.17),.13,.22,BLK(),e,r2=.15);cap((.16,-.06,.5),(.16,.06,1.45),.018,OAK(),e);S_.append((e,(i%6-2.5)*.68,2.2+.75*(i//6),i))
    light((-4,-4,5),(0,1,1),800,1.,(1,.80,.60));light((3,-3,3),(0,1,1),250,.9,(.8,.7,1));H=hud(('NAPOLEON!!',.37,RG(),.05,99),y=1.0)
    def u(p,t):
        march_(a,t);a.root.location=(0,1.3-.5*t,.05*abs(sin(t*10)));a.idle(.8);a.mouth('flat')
        for e,x,y,i in S_: e.location=(x,y-.5*t,.06*abs(sin(t*10+(i%2)*.4)))
        titles(H,t);camh(mix((.4,-2.1,.7),(0,-2.5,1.1),ease(p)),(0,1.0,1.45),30,t,.014)
    return u
SKIN_=lambda:mat('skn2',(.78,.48,.33),.7)
def a_pack():
    W_((.20,.46,.86),1.,(.80,.88,.96));clouds(18,10,6,(.97,.97,.98));se=sea_(.07);SH,F=sailship(None,1.12);SH.rotation_euler=(0,0,0);B=emp((0,0,0));e=emp((0,0,0),B,(0,0,-pi/2+.28));SH.parent=e;F2=[]
    for x,y,s in((-3.4,9.,.7),(3.2,11,.6)): q,_=sailship(None,s);w=emp((x,y,0),None,(0,0,-pi/2+.2));q.parent=w;F2.append(w)
    k=king((.02,-.52,.60),0,'open',.60);k.root.parent=B;c2=por((-.82,-.34,.60),.2,'open',.46);c2.root.parent=B;c3=por((.84,-.34,.60),-.2,'open',.46);c3.root.parent=B;IT=[]
    def it(f,x,y,z,d,s=1.): o=emp((x,y,z),B);f(o);IT.append((o,d,Vector((x,y,z)),s))
    it(lambda o:scase(o,.75),-.44,-.62,.58,.55);it(lambda o:scase(o,.75),.46,-.62,.58,.72);it(lambda o:(box((0,0,.16),(.40,.34,.28),mat('chs',(.34,.17,.06),.8),o,bev=.03),[sph((.12*cos(j*2.4),.08*sin(j*2.4),.32),(.07,.07,.03),G(),o,seg=10) for j in range(6)]),-1.28,-.28,.62,.88);it(lambda o:(box((0,0,.20),(.34,.30,.07),RED(),o,bev=.02),box((0,.14,.46),(.34,.06,.52),G(),o,bev=.03),[cap((d*.14,-.12,0),(d*.14,-.12,.2),.022,G(),o) for d in(-1,1)]),1.34,-.28,.60,1.02);it(lambda o:(cyl((0,0,.10),.10,.20,mat('pot_',(.45,.18,.07),.8),o,r2=.13),[cap((0,0,.18),(.20*cos(j),.20*sin(j),.48),.03,mat('lf_',(.04,.30,.07),.7),o) for j in range(0,6)]),-1.72,-.10,.74,1.16)
    H=hud(('GRAB EVERYTHING!',.235,INK(),.05,1.54),('ON THE SHIPS...',.29,INK(),1.60,2.52),('BYE!!!',.58,RDK(),2.58,99),y=.84)
    def u(p,t):
        se.set(t);o=max(0,t-2.58);B.location=(-2.6*o*o-.6*o,2.6,.05+se.h(0,2.6,t)*.6);B.rotation_euler=(.03*sin(t*3),.05*sin(t*2.3)+.08*min(1,o*3),0)
        for q,d,v,s in IT: f=ease((t-d)/.3);q.location=v+Vector((0,-.4*(1-f),1.9*(1-f)));q.scale=(1,)*3 if t>d else (.001,)*3
        for i,w in enumerate(F2): w.location.x=(-3.4,3.2)[i]-.3*t-2.*o;w.location.z=.03*sin(t*3+i)
        k.pose(la=(2.5,.3+.3*sin(t*12)),ra=(2.5,.3-.3*sin(t*12)),le=.3,re=.3,brow=.9);[c.pose(la=(1.0+.5*sin(t*14+j),-.1),ra=(1.0-.5*sin(t*14+j),-.1),le=.7,re=.7,brow=.8) for j,c in enumerate((c2,c3))];[c.idle(1.) for c in(k,c2,c3)];[c.mouth('open' if sin(t*13+j)>-.3 else 'flat') for j,c in enumerate((k,c2,c3))]
        titles(H,t);camh(mix((1.0,-2.2,1.5),(0,-2.9,1.9),ease(t/1.6)),(0,2.2,mix(1.25,1.62,ease(t/1.6))),33,t,.012)
    return u
def a_empty():
    W_((.10,.08,.07),.8,(.45,.36,.28));floor((.26,.17,.10),.35);box((0,3.2,2),(9,.1,6),mat('plw',(.42,.30,.16),.85),None,bev=0);[(box((d*1.25,3.12,1.5),(.9,.05,1.7),mat('win_',(.55,.75,1),.4,emit=1.3),None,bev=0),box((d*1.25,3.08,1.5),(.05,.05,1.7),G(),None,bev=0),box((d*1.25,3.08,1.5),(.9,.05,.05),G(),None,bev=0)) for d in(-1,1)];box((0,3.10,1.75),(.95,.03,1.1),mat('plx',(.34,.23,.12),.9),None,bev=0)
    a=nap((-.25,1.0,0),0,'open',.98);pp=emp((.86,1.3,0));cap((0,0,0),(0,0,.95),.03,OAK(),pp);box((0,-.04,1.12),(.86,.04,.46),PAP(),pp,bev=.01);text('GONE',(0,-.07,1.13),.20,RDK(),pp,ext=.004);text('bye :)',(0,-.07,.98),.11,INK(),pp,ext=.003);tw=emp((0,0,0));tm=mat('tmb',(.45,.30,.12),.95);[tor((0,0,0),.17,.014,tm,tw,(i*.7,i*1.1,0)) for i in range(7)];light((-2.4,-2.6,3.6),(0,1,1.2),460,.6,(1,.88,.72));light((2.6,-2.2,2.6),(0,1,1.2),260,.6,(.75,.82,1));H=hud(('NAPOLEON ARRIVES',.255,RG(),.05,1.16),('NOBODY HOME...',.29,WE(2.),1.22,99),y=1.0)
    def u(p,t):
        o=t>1.15;a.pose(la=(.4,.1),ra=(2.6,.1),le=.2,re=.2,brow=-.7) if not o else a.pose(la=(.9,-.55),ra=(.9,-.55),le=1.7,re=1.7,brow=.3,lid=.35,look=(.9*sin(t*5),0));a.idle(1.);a.mouth('open' if not o else 'flat');a.root.location.x=mix(-1.4,-.30,ease(t/.4));x=mix(1.8,-1.9,(t-.9)/1.3);tw.location=(x,.45,.20+.12*abs(sin(t*8)));tw.rotation_euler=(0,-x*5,0);titles(H,t);camh(mix((-.3,-2.1,1.5),(0,-3.0,1.6),ease((t-.6)/.7)),(.05,1.0,1.38),28,t,.006)
    return u
def b_vs(): return D.vs(.05,.98,.52)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.05,.92),('JUST A SCENARIO',.29,WE(2.),.98,99)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.10),[dict(i=1,t=0,tt=[('PORTUGAL',.42,PTT(),1.16,2.92)],kind='pawn',n=6,d=.19,ps=.50,ts=1.5,dt=.07,vals=['5,000','15,000','25,000'],tv=2.1,ns=.25,ne=2.92,nz=.3),dict(i=0,t=3.02,tt=[('BRAZIL',.46,BRT(),3.04,5.80)],kind='pawn',n=70,d=.42,ps=.85,ts=3.3,dt=.03,vals=['100,000','250,000','350,000+'],tv=4.35,ns=.32,ne=5.82)],(5.88,'1 : 0 BRAZIL',.36,0))
def d_jet(): return D.count(('ROUND 2: JETS',.29,Y_(2.3),.05,1.38),[dict(i=1,t=0,tt=[('PORTUGAL',.42,PTT(),1.44,2.90)],kind='jet',n=9,ts=1.5,dt=.06,k=.50,org=(-13.6,43.6,3,2.0,1.7),z=.75,vals=['5','15','25'],tv=2.1,ns=.40,ne=2.92,nz=.3),dict(i=0,t=3.0,tt=[('BRAZIL',.46,BRT(),3.04,5.0)],kind='jet',n=22,ts=3.25,dt=.04,k=1.1,org=(-63,2.5,5,5.6,4.6),z=1.5,vals=['20','45','65'],tv=4.3,ns=.62,ne=5.02)],(5.08,'2 : 0',.70,0))
def d_cook():
    W_((.10,.03,.02),.8,(.55,.20,.08));floor((.16,.07,.04),.4);box((0,3,2),(9,.1,6),mat('ckw',(.34,.09,.04),.85),None,bev=0);po=emp((-.28,1.0,0));m=mat('pt_',(.10,.10,.115),.3,.5);lathe([(.01,.16),(.50,.18),(.64,.34),(.66,.86),(.70,.90),(.64,.92),(.60,.84)],m,po,40);sph((0,0,.80),(.60,.60,.05),mat('sop',(.85,.34,.05),.3),po,seg=30);[tor((d*.74,0,.72),.10,.03,m,po,(pi/2,0,0)) for d in(-1,1)];a=por((-.28,1.0,.28),0,'sad',.84);VG=[sph((0,0,0),(.09,.09,.06),mat('vg%d'%i,c,.6),None,seg=12) for i,c in enumerate(((.85,.30,.04),(.10,.42,.08),(.80,.06,.04),(.9,.75,.15),(.85,.30,.04)))];b=bra((.86,1.35,0),-.3,'grin',.90);cyl((0,0,1.02),.24,.30,WHT(),b.head,r2=.30,bev=.06);sp=emp((0,-.05,-.5),b.arm[0]);cap((0,.1,.25),(0,-.1,-.55),.025,OAK(),sp);sph((0,-.11,-.62),(.10,.05,.12),OAK(),sp,seg=14);S_=puffs(12,.35);FA=[]
    for i in range(7): e=emp((-.28+.42*cos(i*.9),1.0-.45*abs(sin(i*.9)),0));[sph((0,0,h_),(w_,w_,h_),mat(n_,c_,.5,emit=v_),e,seg=12) for w_,h_,n_,c_,v_ in((.09,.16,'fl1',(1,.20,.02),3.2),(.05,.10,'fl2',(1,.62,.08),5.))];FA.append((e,i))
    light((-2.2,-2.6,3.4),(0,.9,1.2),430,.5,(1,.84,.66));light((2.4,-2.2,2.6),(0,.9,1.2),260,.5,(1,.7,.5));H=hud(('PORTUGAL IS...',.31,PTT(),.05,.66),('COOKED!!!',.47,Y_(2.3),.72,99),y=1.05)
    def u(p,t):
        a.pose(la=(1.6,.9),ra=(1.6,.9),le=.9,re=.9,brow=.9,lid=.2,look=(.8,.3));a.root.location.z=.28+.03*sin(t*9);a.idle(1.);a.mouth('open' if t>.65 else 'sad');b.pose(la=(1.35+.25*sin(t*8),-.35),ra=(.5,.2),le=.3,re=.3,brow=-.3,look=(-.8,0));b.idle(1.);b.mouth('grin')
        for i,o in enumerate(VG): w=t*2+i*1.26;o.location=(-.28+.50*cos(w),1.0+.50*sin(w),.84+.02*sin(t*9+i))
        for e,i in FA: e.scale=(1,1,.8+.4*sin(t*13+i*2))
        puff(S_,t,(-.28,1.25,1.0),1.3,.5,1.2);titles(H,t);camh(mix((-.9,-1.9,1.2),(0,-2.9,1.65),ease(t/.8)),(.05,1.0,1.32),28,t,.009+.05*math.exp(-abs(t-.75)*8))
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Italy','Spain','Belgium','Netherlands','Luxembourg','Denmark','Norway','Sweden','Finland','Estonia','Latvia','Lithuania','Poland','Czechia','Slovakia','Hungary','Slovenia','Croatia','Albania','North Macedonia','Montenegro','Greece','Bulgaria','Romania','Germany','Turkey','Iceland')
def h_nato():
    M=D.map(NATO_);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(NATO_): R=[M._r(r) for r in ga[n] if min(p[0] for p in r)>-26 and max(p[0] for p in r)<46 and max(p[1] for p in r)>33 and max(p[1] for p in r)<72];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.11,nb,None,wl,.010),1.75+.035*i))
    a=por(M.P(-8.05,40.7,M.top+.02),0,'smirk',.44);lean(a,-.26);handset(a,1,False);H=hud(('ROUND 3: PARTNERS',.235,Y_(2.3),.05,.98),('PORTUGAL CALLS NATO!',.215,PTT(),1.04,2.26),('32 COUNTRIES!!',.31,WE(2.),2.32,3.38),('2 : 1',.70,Y_(2.4),3.46,99))
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        o=t>3.42;(a.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3) if not o else a.pose(la=(2.7,.2),ra=(2.05,-.30),le=.2,re=1.95,brow=.4));a.root.location.z=M.top+.02+.10*abs(sin(t*10))*o;a.idle(1.);a.mouth('open' if (t<2.2 and sin(t*15)>-.2) or o else 'grin');titles(H,t)
        v0=(M.P(-8.6,40.9,.4),3.7,.66,.05);v1=(M.P(8,47.5,.3),10.5,.84,-.05);v2=(M.P(-8.1,40.7,.42),2.7,.55,.1);v=(v0[0],v0[1]*(1.3-.3*ease(t/.9)),v0[2],v0[3]);v=fly(v,v1,(t-1.65)/.5,1.5) if t>1.65 else v;v=fly(v1,v2,(t-3.15)/.38,1.) if t>3.15 else v;look(*v,t=t,amt=.008)
    return u
def h_fine():
    W_((.05,.07,.14),.8,(.24,.28,.42));floor((.10,.11,.18),.4);box((0,3,2),(9,.1,6),mat('fnw',(.06,.10,.24),.85),None,bev=0);P_=emp((.18,1.45,1.25));box((0,0,0),(1.55,.05,2.05),PAP(),P_,bev=.02);text('NATO',(0,-.035,.72),.34,BDK(),P_,ext=.004);[box((-.06+.03*(i%2),-.03,.44-.11*i),(1.20-.10*(i%3),.01,.030),mat('ln_',(.35,.35,.38),.8),P_,bev=0) for i in range(6)];SM=emp((0,-.04,-.52),P_);text('only the north',(0,0,.06),.085,INK(),SM,ext=.002);text('Atlantic. sorry!',(0,0,-.05),.085,INK(),SM,ext=.002);mg=emp((0,0,0));tor((0,0,0),.42,.040,mat('mgr',(.55,.36,.08),.3,.5),mg,(pi/2,0,0));cap((.30,0,-.30),(.62,0,-.66),.045,OAK(),mg);cyl((0,.03,0),.40,.02,PAP(),mg,(pi/2,0,0));BT=emp((0,-.01,0),mg);text('ONLY THE',(0,0,.08),.125,RDK(),BT,ext=.004);text('NORTH!',(0,0,-.13),.17,RDK(),BT,ext=.004);a=por((-.92,.75,0),.5,'grin',.78);b=bra((1.05,.85,0),-.45,'grin',.74)
    light((-2.2,-2.8,3.6),(0,1,1.2),450,.6,(1,.92,.80));light((2.6,-2.2,2.6),(0,1,1.2),260,.6,(.75,.82,1));H=hud(('READ THE...',.36,WE(2.),.05,.40),('SMALL PRINT!!',.33,Y_(2.3),.46,1.96),('ONLY THE NORTH!',.29,RG(),2.02,99),y=1.05)
    def u(p,t):
        k=ease((t-.45)/.5);mg.location=mix((1.6,1.0,.4),(.18,1.22,.80),k);mg.scale=(.55+.65*ease((t-.7)/.5),)*3;o=t>1.95;yes(a) if not o else a.pose(la=(1.5,.7),ra=(1.5,.7),le=1.4,re=1.4,brow=.95,look=(.8,.3));b.pose(la=(.5,.1),ra=(.5,.1),le=.3,re=.3,brow=.1,look=(-.8,.2)) if not o else b.pose(la=(1.2,-.35),ra=(.6,.1),le=1.5,re=.5,brow=.3,lid=.3);b.root.location.z=.04*abs(sin(t*16))*o;[c.idle(1.) for c in(a,b)];a.mouth('grin' if not o else 'open');b.mouth('grin');titles(H,t);z=ease((t-.7)/.7);camh(mix((.3,-2.8,1.5),(.1,-2.55,1.35),z),mix((0,1.1,1.45),(.06,1.1,1.28),z),28,t,.007)
    return u
def beach_(sd=(.80,.62,.36)):
    W_((.20,.48,.90),1.,(.75,.88,1.));clouds(14,10,5,(.97,.97,.98));box((0,4,-.06),(40,10,.1),mat('snd',sd,.95,noise=8),None,bev=0);se=Sea(cy=26,w=60,d=34,amp=.05,col=(.01,.26,.34));[palm_(x,y,k,x) for x,y,k in((-2.0,4.2,1.05),(2.1,4.5,1.15))];light((-4,-5,6),(0,1,1),900,.9,(1,.93,.78));light((3,-3,3),(0,1,1),260,.9,(.8,.88,1));return se
def h_alone():
    se=beach_();a=por((0,.95,0),0,'flat',.96);handset(a,1,False);H=hud(('IN BRAZIL?',.38,BRD(),.05,.58),('ON YOUR OWN, BRO!',.255,RDK(),.64,99),y=1.0)
    def u(p,t): se.set(t);a.pose(la=(.3,.05),ra=(2.05,-.30),le=.2,re=1.95,brow=.9,lid=.15,look=(.9*sin(t*4),0));a.idle(.6);a.mouth('flat' if t<.6 else 'sad');titles(H,t);k=ease(t/1.3);camh(mix((0,-1.5,1.5),(.3,-4.6,2.1),k),mix((0,.95,1.42),(0,1.2,1.42),k),29,t,.006)
    return u
# ================================================================ STRATEGY
def g_sea():
    M=D.map();c=bra(M.P(-50.5,-9.5,M.top),0,'grin',1.05,True);lean(c);S0=M.P(-11.5,38,0);S1=M.P(-36.5,-16,0);bt,F=sailship(None,.34);wr=emp((0,0,0));bt.parent=wr;dm=mat('dsh',(1,.8,.1),.5,emit=1.6);n=24;DS=[(sph(S0.lerp(S1,(i+.4)/n)+Vector((0,0,.03)),(.055,.055,.03),dm,None,seg=8),i/n) for i in range(n)];N=num(tuple(M.P(-14.,-1.0,.5)),['1,000 km','4,000 km','7,000+ km'],1.1,WE(1.9),1.15,end=99);H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,.78),('SO MUCH WATER!!',.28,WE(2.),.84,99))
    def u(p,t):
        k=sm(.5,3.2,t);q=S0.lerp(S1,k);wr.location=q+Vector((0,0,.02+.03*sin(t*7)));wr.rotation_euler=(.10*sin(t*5),.10*sin(t*6),-.35);[hid(o,x>k) for o,x in DS];cross_(c);c.idle(1.);c.mouth('smirk');N(t);titles(H,t);v=fly((M.P(-11,38,.4),5.0,.62,.1),(M.P(-27,11,.3),18.0,.90,0),(t-.35)/.9,1.);look(*v,t=t,amt=.008)
    return u
def g_burn():
    se=beach_();rd=mat('brn_',(.88,.12,.07),.5);A=[];ho=[]
    for i,(x,y,k) in enumerate(((-.66,.85,.86),(.10,1.0,.86),(-1.35,2.1,.80),(-.35,2.3,.80),(.65,2.2,.80))):
        c=por((x,y,0),.1,'sad',k)
        for o in c.root.children_recursive:
            if o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] and ('skin' in o.data.materials[0].name.lower() or o.data.materials[0].name.startswith('sk')): o.data.materials[0]=rd
        A.append((c,x,y,i))
    b=bra((.95,.80,0),-.4,'grin',.84,True);tb=emp((0,-.06,-.52),b.arm[0]);cyl((0,0,0),.10,.34,mat('scr',(1,.50,.05),.4),tb,r2=.07,bev=.02);text('SPF 50',(0,-.105,0),.07,WHT(),tb,ext=.003);S_=puffs(14,.5);H=hud(('THEY LANDED!',.34,BRD(),.05,.98),('SUNBURN!!!',.42,RDK(),1.04,99),y=1.0)
    def u(p,t):
        se.set(t)
        for c,x,y,i in A: c.pose(la=(.8+.1*sin(t*20+i),.75),ra=(.8-.1*sin(t*20+i),.75),le=.5,re=.5,brow=.95,lid=.1,look=(.5*sin(t*3+i),.2));c.root.location=(x+.012*sin(t*44+i),y+.9*(1-ease(t/.9)),.05*abs(sin(t*9+i))*(t<.9));c.idle(1.);c.mouth('open' if t>1. and sin(t*12+i)>-.2 else 'sad')
        b.pose(la=(1.5,.05),ra=(.7,-.3),le=.6,re=1.3,brow=.3,look=(-.8,0));b.root.location.z=.05*abs(sin(t*15))*(t>1.5);b.idle(1.);b.mouth('grin');puff(S_[:7],t,(-.66,.95,1.62),.6,.15,.9);puff(S_[7:],t,(.10,1.1,1.62),.6,.15,.9);titles(H,t);k=ease((t-.9)/.3);camh(mix((.8,-2.8,1.2),(-.1,-2.75,1.6),k),mix((0,1.1,1.25),(.02,.95,1.28),k),30,t,.009+.05*math.exp(-abs(t-1.06)*8))
    return u
# ================================================================ PLOT TWIST: the prince
def prince(loc,rz=0,mood='smirk',k=1.):
    """young generic prince: dark blue coat, gold shoulders, small crown"""
    c=nat('prz',loc,rz,mood,k);nohair_(c);H=c.head;hair0(H,mat('prh',(.06,.03,.015),.5));q=emp((0,.02,.70),H);q.scale=(1.05,)*3;crown(q);m=mat('prc',(.01,.12,.07),.9,noise=14);KN_=getattr(_g,'KN','j_')
    for o in c.root.children_recursive:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('j_'): o.data.materials[0]=m
    [sph((d*.30,0,1.08),(.12,.13,.045),G(),c.body,seg=16) for d in(-1,1)];[sph((d*.10,-.29,.60+.14*i),(.024,)*3,G(),c.body,seg=10) for d in(-1,1) for i in range(3)];return c
nohair_=_pe.nohair
def throne_():
    W_((.05,.01,.03),.7);floor((.34,.03,.05),.4);box((0,3.0,2),(16,.1,9),mat('kwl',(.16,.03,.09),.85),None,bev=0);[cyl((d*1.35,2.6,2.),.16,4.4,mat('clm',(.62,.52,.36),.6),None) for d in(-1,1)];light((-2.2,-2.8,3.6),(0,1,1.2),470,.6,(1,.88,.72));light((2.6,-2.2,2.6),(0,1,1.2),270,.6,(.8,.78,1))
def i_son():
    throne_();c=prince((0,.95,0),0,'smirk',1.0);k_=king((1.0,1.5,0),-.35,'grin',.90);cu=emp((0,.35,0));m=mat('crt',(.45,.015,.04),.9,noise=10);[box((-.9+.2*i,.03*(i%2),1.5),(.21,.08,3.4),m,cu,bev=.03) for i in range(10)];H=hud(('PLOT TWIST!',.38,Y_(2.3),.05,1.02),('WHO FREED BRAZIL?',.26,WE(2.),1.08,2.74),("THE KING'S SON!!",.285,RG(),2.80,99),y=1.05)
    def u(p,t):
        o=t>2.78;cu.location=(0,.35,4.2*ease((t-2.72)/.22));c.pose(la=(.35,.1),ra=(2.7,.15),le=.2,re=.15,brow=-.2) if o else c.pose(la=(.4,.1),ra=(.4,.1),le=.2,re=.2);k_.pose(la=(1.2,.5),ra=(1.2,.5),le=1.4,re=1.4,brow=.95,look=(-.8,0)) if t>3.3 else yes(k_);k_.root.location.x=mix(2.6,.98,ease((t-3.15)/.3));[x.idle(1.) for x in(c,k_)];c.mouth('grin');k_.mouth('open');titles(H,t);z=ease((t-2.72)/.3);camh(mix(mix((-.7,-2.3,1.2),(0,-2.7,1.6),ease(t/1.2)),(0,-2.9,1.6),z),(.12*z,.9,1.42),28,t,.008+.05*math.exp(-abs(t-2.82)*8))
    return u
def phone_(k=1.):
    e=emp((0,0,0));e.scale=(k,)*3;box((0,0,0),(.92,.09,1.66),BLK(),e,bev=.08);box((0,-.05,0),(.84,.02,1.50),mat('phs',(.015,.03,.06),.3,emit=.3),e,bev=.03);return e
def i_ghost():
    throne_();k_=king((-.78,1.05,0),.25,'sad',.84);ph=phone_(.66);R_=[]
    for i in range(4): r=emp((0,-.07,.44-.30*i),ph);box((.10,0,0),(.60,.02,.22),mat('bbl',(.05,.32,.85),.5,emit=.4),r,bev=.05);text(('SON?','HELLO?','SON!!','seen')[i],(.10,-.018,-.045),.13 if i<3 else .10,WHT(),r,ext=.003);R_.append((r,.12+.17*i))
    ph.location=(-.02,1.25,2.02);ph.rotation_euler=(0,.05,0);gh=emp((.80,1.0,0));w=mat('gst',(.94,.95,1.),.85,emit=.10);lathe([(.50,0),(.46,.45),(.40,.95),(.36,1.35),(.25,1.60),(.01,1.70)],w,gh,40);[sph((.47*cos(a),.47*sin(a),.03),(.11,.11,.07),w,gh,seg=12) for a in[i*pi/5 for i in range(10)]];[sph((d*.13,-.345,1.28),(.065,.05,.10),BLK(),gh,seg=14) for d in(-1,1)];sph((0,-.375,1.02),(.06,.05,.07),BLK(),gh,seg=12);q=emp((0,0,1.68),gh);q.scale=(1.0,)*3;crown(q);AR=[sph((d*.46,-.08,1.0),(.13,.13,.17),w,gh,seg=14) for d in(-1,1)];H=hud(('HE GHOSTED...',.33,WE(2.),.05,1.28),('HIS OWN DAD!!!',.31,RG(),1.34,99),y=1.05)
    def u(p,t):
        for r,d in R_: r.scale=(pops(t,d,9)+.001,)*3
        gh.location=(.80,1.0,.10+.08*sin(t*5));gh.rotation_euler=(0,.07*sin(t*6),-.25);gh.scale=(.94*pops(t,.15,7)+.001,)*3;[setattr(o.location,'z',1.0+.15*sin(t*8+i*2)) for i,o in enumerate(AR)]
        k_.pose(la=(1.5,.7),ra=(1.5,.7),le=.9,re=.9,brow=.95,look=(.8,.1)) if t>1.28 else k_.pose(la=(.4,.1),ra=(1.3,-.3),le=.3,re=1.5,brow=.9,lid=.2,look=(.4,.5));k_.idle(1.);k_.mouth('open' if t>1.28 else 'sad');titles(H,t);camh(mix((.7,-2.3,1.3),(0,-3.0,1.65),ease(t/1.1)),(0,1.0,1.48),28,t,.008+.05*math.exp(-abs(t-1.36)*8))
    return u
# ================================================================ THE REAL STORY (quiet)
def dusk(): W_((.03,.05,.11),.8,(.16,.18,.30));box((0,8,-.05),(40,40,.1),mat('stn2',(.10,.11,.14),.9,noise=6),None,bev=0);light((-3,-3.4,4.5),(0,1,1),300,1.1,(.70,.80,1));light((3,-2,2.5),(0,1,1),110,.9,(.6,.7,1))
def hs(x,y,k=1.,lit=True,col=(.55,.50,.42),door=False):
    """plain southern house with a tiled roof; no flag and no sign"""
    e=emp((x,y,0));e.scale=(k,)*3;c=mat('hs%d'%int(col[0]*99),col,.9,noise=6);box((0,0,1.0),(1.9,1.3,2.0),c,e,bev=.03);box((0,0,2.10),(2.15,1.55,.20),mat('tl',(.38,.12,.05),.9,noise=10),e,bev=.05);w=mat('hmw',(1,.68,.26),.4,emit=4.5) if lit else mat('hmk',(.02,.025,.04),.4);[box((d*.58,-.66,1.25),(.40,.03,.56),w,e,bev=0) for d in(-1,1)];[box((d*.58,-.68,1.25),(.04,.03,.56),WHT(),e,bev=0) for d in(-1,1)];box((0,-.66,.62),(.54,.03,1.22),mat('dro',(1,.72,.34),.4,emit=3.2) if door else mat('drc',(.09,.05,.03),.8),e,bev=0);return e
def i_dict():
    dusk();[hs(x,6.2,1.15,False,c) for x,c in((-2.3,(.30,.28,.26)),(0,(.26,.27,.30)),(2.3,(.31,.27,.25)))];box((0,2.9,.45),(1.3,.7,.9),mat('pdm',(.07,.07,.085),.8),None,bev=.03);[cap((d*.16,2.62,.9),(d*.05,2.5,1.22),.014,STEEL(),None) for d in(-1,0,1)];[sph((d*.05,2.49,1.26),(.045,.05,.055),BLK(),None,seg=10) for d in(-1,0,1)];sk=mat('sil',(.012,.014,.02),.95);fg=emp((0,3.05,.85));sph((0,0,.35),(.27,.18,.42),sk,fg);sph((0,0,.95),(.17,.17,.20),sk,fg);sph((0,-.02,1.08),(.24,.22,.07),sk,fg);SP=[]
    for d in(-1,1): cap((d*1.25,2.8,0),(d*1.25,2.8,2.1),.05,sk,None);e=emp((d*1.25,2.72,2.15),None,(0,0,-d*.35));cyl((0,-.14,0),.10,.34,STEEL(),e,(pi/2,0,0),r2=.24);SP.append(e)
    CR=[]
    for i in range(7): e=emp((-1.35+.45*i,1.5+.16*(i%2),0));sph((0,0,.55),(.17,.13,.34),mat('cwd%d'%(i%3),((.05,.06,.09),(.08,.06,.06),(.06,.08,.07))[i%3],.95),e,seg=14);sph((0,0,1.0),(.13,.13,.15),mat('chr%d'%(i%2),((.03,.02,.015),(.07,.05,.04))[i%2],.9),e,seg=14);CR.append(e)
    H=hud(('THE REAL STORY',.28,WE(1.7),.10,1.02),('DICTATORS',.40,WE(1.7),1.10,99),y=1.0)
    def u(p,t): [setattr(e,'scale',(1+.02*sin(t*14),)*3) for e in SP];[setattr(e.location,'z',.006*sin(t*2+i)) for i,e in enumerate(CR)];titles(H,t);camh(mix((.3,-1.9,1.2),(0,-1.5,1.35),ease(p)),(0,2.6,1.38),28,t,.003)
    return u
def i_run():
    dusk();[hs(x,5.4,1.1,False,c) for x,c in((-2.0,(.30,.28,.26)),(.3,(.26,.27,.30)),(2.5,(.31,.27,.25)))];m=grown('mum',(-.35,1.2,0),pi/2-.5,'flat',.90,1);f=grown('pap',(.55,1.4,0),pi/2-.5,'flat',.94);c=child('k_a',(-.95,1.05,0),pi/2-.5,'flat',.62,0);S=scase(None,.9);H=hud(('PEOPLE HAD TO RUN',.235,WE(1.7),.10,99),y=1.0)
    def u(p,t):
        for i,(x,x0) in enumerate(((m,-.35),(f,.55),(c,-.95))): w=t*8+i;x.root.location.x=x0-.45+.55*t;x.root.location.z=.03*abs(sin(w));x.pose(la=(.3+.35*sin(w),.06),ra=(.3-.35*sin(w),.06),le=.2,re=.2,brow=.9);x.idle(.4);x.mouth('flat')
        S.location=(1.05-.45+.55*t,1.15,.16+.02*sin(t*8));titles(H,t);camh((0,-2.6,1.4),(0,1.4,1.20),28,t,.005)
    return u
def i_door():
    dusk();W=hs(0,4.0,1.45,True,(.62,.50,.34),True);L=light((0,2.7,1.3),(0,.8,.8),0,.7,(1,.66,.32));LF=emp((-.39,3.02,0));box((.39,0,.90),(.78,.04,1.77),mat('drc',(.09,.05,.03),.8),LF,bev=.01);h=grown('pap',(.62,2.45,0),-.45,'smirk',.88);m=grown('mum',(-.62,1.0,0),pi-.45,'flat',.88,1);c=child('k_a',(.02,.95,0),pi-.1,'flat',.62,0);S=scase(None,.9);S.location=(-1.08,.95,0);H=hud(('ONE NOT SAFE?',.31,WE(1.7),.10,1.66),('THE OTHER OPENS ITS DOOR',.175,WE(1.7),1.74,99),y=1.0)
    def u(p,t):
        k=sm(1.5,2.3,t);LF.rotation_euler=(0,0,2.0*k);L.data.energy=40+360*k;h.root.location=(mix(0,.60,sm(1.9,2.5,t)),mix(3.3,2.35,sm(1.8,2.5,t)),0 if t>1.7 else -9);h.pose(la=(.4,.1),ra=(1.4,.55),le=.3,re=.5,brow=.4,look=(-.5,-.3));m.pose(la=(.3,.06),ra=(.3,.06),le=.1,re=.1,brow=.7);c.pose(la=(.3+1.0*k,.2),ra=(.3,.1),le=.2,re=.2);[x.idle(.5) for x in(h,m,c)];h.mouth('grin');titles(H,t);camh(mix((.3,-2.3,1.35),(0,-2.0,1.45),ease(p)),(0,2.0,1.25),29,t,.003)
    return u
def j_end():
    dusk();hs(-1.35,4.8,1.1,True,(.62,.50,.34),True);hs(1.35,4.8,1.1,True,(.50,.55,.44),True);[box((x,2.4,.03),(.5,2.6,.02),mat('wrm',(.55,.36,.16),.8,emit=.5),None,bev=0) for x in(-1.35,1.35)];H=hud(('NEVER AGAIN',.34,WE(1.7),.08,99),y=1.0)
    def u(p,t): titles(H,t);camh(mix((.1,-2.4,1.25),(0,-2.8,1.45),ease(p)),(0,3.2,1.25),28,t,.003)
    return u
def m_end(): return D.end(.76,1.68,2.40,2.98)
BDK=lambda:mat('bdk',(.02,.08,.45),.7)
CUTS=[(0,a_cap,'cut'),(5.30,a_nap,'whip'),(6.25,a_pack,'whip'),(9.88,a_empty,'whip'),(11.90,b_vs,'whip'),(14.70,b_who,'cut'),(16.66,c_sold,'whip'),(23.55,d_jet,'whip'),(29.34,d_cook,'cut'),(31.13,h_nato,'whip'),(35.42,h_fine,'whip'),(38.14,h_alone,'cut'),(39.65,g_sea,'whip'),(43.06,g_burn,'whip'),(45.82,i_son,'whip'),(50.47,i_ghost,'cut'),(52.50,i_dict,'black'),(55.16,i_run,'cut'),(56.28,i_door,'cut'),(59.50,j_end,'cut'),(60.66,m_end,'whip')]
END=64.6
