"""Turkey vs. Germany, a friendly debate on the 3D flag map: the real doener dispute at the EU, soldiers, tanks (many of them German Leopards), money, the 2,000 km family road trip, NATO twice, and the German warship that got a new flag and new hats in 1914."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
NAT.update(slr=('bbb',0))
TRT_=lambda:mat('trt2',(1,.22,.20),.4,emit=2.3)
def tk_(loc,rz=0,mood='smirk',k=1.): return tur(loc,rz,mood,k)
A_=dict(n='Turkey',t='TURKEY',h=.48,flag=('tr',{}),f=tk_,at=(35.5,39.6),view=(35.2,38.4,6.6,.74,-.06),num=(33.5,32.6),col=TRT_,pc='r',tk=(.33,.28,.14),k=.86,win=3.5)
B_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(10.2,51.9),view=(10.4,50.9,5.6,.74,.06),num=(10.3,45.6),col=DEY,pc='y',tk=(.20,.22,.17),k=.68,win=2.8)
D=Duel(A_,B_,(-2,50,28,60),.46,45.,((9.8,47.5,.24),(11.2,47.4,.26),(12.6,47.5,.24),(8.2,46.6,.26),(41.5,40.7,.22),(43.6,42.6,.26)))
# ================================================================ props
def spit(p=None,k=1.):
    """doener on a spit"""
    e=emp((0,0,0),p);e.scale=(k,)*3;r=random.Random(4);M=[mat('dn%d'%i,c,.65,noise=16) for i,c in enumerate(((.42,.15,.045),(.55,.22,.07),(.33,.10,.03)))]
    for i in range(17): f=i/16;q=.20+.27*f+r.uniform(-.018,.018);cyl((r.uniform(-.012,.012),r.uniform(-.012,.012),.22+.066*i),q,.074,M[i%3],e,v=26,bev=.022)
    cap((0,0,-.05),(0,0,1.62),.022,STEEL(),e);cyl((0,0,.13),.30,.03,STEEL(),e);sph((0,0,1.36),(.15,.15,.12),mat('tmt',(.80,.05,.02),.3),e);return e
def doener(p=None,k=1.,face=True):
    """doener in bread with a face"""
    e=emp((0,0,0),p);e.scale=(k,)*3;b=mat('brd2',(.80,.52,.24),.8,noise=14);me=mat('dn1',(.55,.22,.07),.65,noise=16);gr=mat('sld',(.16,.50,.07),.6);rd=mat('tmt',(.80,.05,.02),.3);ws=mat('sau',(.95,.93,.86),.3);r=random.Random(2)
    for d in(-1,1): sph((0,d*.14,-.06 if d<0 else .04),(.52,.12,.33 if d<0 else .36),b,e,rot=(d*.16,0,0))
    [sph((-.40+.8*r.random(),r.uniform(-.06,.06),.27+.13*r.random()*(1-0)),(r.uniform(.07,.12),.06,.06),(me,me,gr,rd,ws)[i%5],e,seg=12) for i in range(26)]
    if face:
        for d in(-1,1): sph((d*.13,-.245,.07),(.075,.035,.085),WHT(),e,seg=16);sph((d*.12,-.278,.065),(.036,.014,.045),BLK(),e,seg=12)
        sph((0,-.250,-.085),(.055,.02,.05),mat('mth',(.12,.01,.01),.6),e,seg=14)
    return e
def car_(p=None,k=1.,c=(.10,.30,.62),load=True):
    """small family car, front toward -y, roof full of luggage"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('car%d'%int(c[2]*99),c,.25);g=mat('cgl',(.50,.68,.80),.08,alpha=.35);bk=BLK();box((0,0,.42),(1.30,2.5,.46),m,e,bev=.12);box((0,.25,1.22),(1.16,1.45,.07),m,e,bev=.03);[cap((dx*.54,y,.62),(dx*.50,y*.8+.05,1.20),.035,m,e) for dx in(-1,1) for y in(-.62,.98)];box((0,-1.24,.36),(1.20,.05,.14),bk,e,bev=.02)
    W=[];[W.append(cyl((dx*.62,y,.24),.24,.16,bk,e,(0,pi/2,0),bev=.04)) for dx in(-1,1) for y in(-.80,.82)];[sph((dx*.47,-1.24,.50),(.12,.05,.09),mat('hdl',(1,.95,.75),.2,emit=2.5),e) for dx in(-1,1)]
    if load:
        for x,y,z,w,d,h,q in((-.28,.1,1.40,.52,.8,.28,(.55,.10,.06)),(.30,.2,1.38,.50,.7,.24,(.10,.36,.16)),(-.05,.25,1.66,.80,.6,.24,(.78,.52,.10)),(.05,.2,1.88,.50,.5,.20,(.42,.10,.40))): box((x,y,z),(w,d,h),mat('lg%d'%int(q[0]*99),q,.8),e,bev=.05)
        cap((-.45,.0,1.80),(.45,.0,1.95),.05,mat('rug',(.62,.10,.10),.95,noise=20),e)
    return e
# ================================================================ HOOK
def a_kebab():
    W_((.10,.05,.03),.8,(.30,.14,.07));box((0,3.4,2),(9,.1,7),mat('tl_',(.55,.50,.44),.5),None,bev=0);[box((0,3.33,.4*i),(9,.02,.018),mat('fg_',(.30,.27,.24),.9),None,bev=0) for i in range(12)];box((0,.45,.42),(2.7,.8,.84),STEEL(),None,bev=.03);s=spit(None,1.0);h_=box((0,1.05,1.58),(.75,.10,1.35),mat('grl',(1,.20,.03),.5,emit=4.5),None,bev=.02);a=tk_((-.80,.95,0),.5,'flat',.98);b=ger((.80,.95,0),-.5,'flat',.98);light((-2,-2.6,3.4),(0,.7,1.4),360,.5,(1,.86,.66));light((2.2,-2,2.8),(0,.7,1.4),220,.5,(.65,.8,1));H=hud(('A REAL FIGHT...',.33,WE(2.),.90,1.94),('OVER A KEBAB!!',.33,RG(),1.98,99),y=.94)
    def u(p,t):
        o=t>1.95;w=.10*sin(t*11)*o;s.location=(w,.45,.84);s.rotation_euler=(0,.10*sin(t*11)*o,t*1.6);s.scale=(1+.10*math.exp(-abs(t-2.05)*8),)*3
        for c,d in((a,1),(b,-1)): c.root.location.x=-d*.80+w*.8;c.pose(**{('ra' if d>0 else 'la'):(1.45,-.12),('la' if d>0 else 'ra'):(1.2+.2*o*sin(t*13),-.35)},le=.35,re=.35,brow=-.8,lid=.15,look=(d*.95,0),lean=-.05*o);c.idle(1.);c.mouth('flat' if not o else ('open' if sin(t*17+d)>0 else 'grin'))
        titles(H,t);camh(mix((.0,-1.2,1.95),(0,-2.75,1.75),ease(t/1.5)),(0,.5,mix(1.55,1.72,ease(t/1.5))),27,t,.009+.05*math.exp(-abs(t-2.0)*8))
    return u
def a_war():
    ring_();a=tk_((-.82,.55,0),.6,'open',.96);b=ger((.82,.55,0),-.6,'open',.96);dn=doener(None,1.0);S_=[(sph((0,0,-9),(.045,)*3,mat('sau',(.95,.93,.86),.3),None,seg=10),i) for i in range(16)];H=hud(('FOR REAL, BRO!',.33,Y_(2.3),.06,.62),('THE',.30,WE(2.),.76,1.10,.98),('D\u00d6NER WAR!!',.42,RG(),1.12,99,.88),y=.92)
    def u(p,t):
        w=.16*sin(t*8.5)+.03*sin(t*31);dn.location=(w,.30,1.30+.03*sin(t*17));dn.rotation_euler=(0,.18*sin(t*8.5),0);dn.scale=(1.05+.10*abs(sin(t*8.5)),1.05,1.05)
        for c,d in((a,1),(b,-1)): c.root.location.x=-d*.82+w*.8;c.root.rotation_euler=(0,-d*.10+.0,d*.6);c.pose(la=(1.45,-.10),ra=(1.45,-.10),le=.25,re=.25,brow=-.8,look=(d*.6,-.2));c.idle(1.);c.mouth('open' if sin(t*13+d)>0 else 'grin')
        for q,i in S_: f=(t*1.3+i/16)%1;an=i*2.4;q.location=(w+1.1*f*cos(an),.20+.4*f*sin(an),1.55+1.3*f-1.9*f*f)
        titles(H,t);camh(mix((-1.0,-1.9,1.2),(0,-2.85,1.62),ease(t/1.3)),(0,.5,1.60),27,t,.012+.05*math.exp(-abs(t-1.14)*8))
    return u
def b_vs(): return D.vs(.05,.88,.58)
def b_who(): return D.who()
def b_fam():
    room((.26,.15,.08));cu=mat('sof',(.34,.07,.09),.95,noise=14);sf=emp((0,1.35,0));box((0,0,.34),(2.5,.85,.42),cu,sf,bev=.12);box((0,.38,.85),(2.5,.26,.85),cu,sf,bev=.12);[box((d*1.25,0,.55),(.26,.9,.62),cu,sf,bev=.10) for d in(-1,1)];box((0,3.1,2.45),(.95,.04,.62),mat('frm',(.55,.34,.10),.5),None,bev=.02);box((0,3.07,2.45),(.80,.03,.48),mat('pcf',(.20,.42,.52),.7),None,bev=0);a=tk_((-.42,.95,0),.15,'grin',.95);b=ger((.42,.95,0),-.15,'grin',.95);key3((0,.8,1.4),1.3);BB=[];bl=mat('bub',(.95,.95,.97),.5,emit=.35)
    for i,(q,x,z) in enumerate((('MY D\u00d6NER!!',-.52,2.44),('NEIN!!',.60,2.50),('ABI!!!',-.60,2.76),('ALDER!!',.56,2.82))): e=emp((x,.75,z));box((0,0,0),(.15+.088*len(q),.05,.25),bl,e,bev=.05);text(q,(0,-.032,-.005),.115,(RED(),BLK())[i%2],e,ext=.002);BB.append((e,2.30+.28*i,z))
    H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.88),('BASICALLY FAMILY',.28,Y_(2.3),.92,1.74),('LOUDEST FIGHTS!!',.28,RG(),2.55,99),y=.92)
    def u(p,t):
        o=t>1.8
        for c,d in((a,1),(b,-1)): (c.pose(**{('ra' if d>0 else 'la'):(1.5,-.55),('la' if d>0 else 'ra'):(.5,.1)},le=.3,re=.3,brow=.4,look=(d*.6,0)) if not o else c.pose(la=(1.5+.6*sin(t*15+d),.4),ra=(1.5-.6*sin(t*15+d),.4),le=.8,re=.8,brow=-.85,lid=.1,look=(d*.95,0),lean=.10));c.root.rotation_euler=(0,0,d*(.15 if not o else .55));c.idle(1.);c.mouth('grin' if not o else ('open' if sin(t*19+d*1.5)>-.3 else 'flat'))
        for i,(e,d,z) in enumerate(BB): e.scale=(pops(t,d,9),)*3;e.location.z=z+.03*sin(t*9+i);e.rotation_euler=(0,.09*sin(t*8+i),0)
        titles(H,t);k=sm(1.75,1.95,t);camh(mix(mix((1.0,-1.8,1.4),(0,-2.75,1.75),ease(t/1.2)),(0,-2.55,1.72),k),(0,.6,mix(1.60,1.80,k)),27,t,.008+.02*k)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.18),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.25,3.05)],kind='pawn',n=13,d=.50,ps=.62,ts=.85,dt=.06,vals=['60,000','120,000','190,000'],tv=2.40,ns=.38,ne=3.2),dict(i=0,t=3.12,tt=[('TURKEY',.48,TRT_(),3.14,5.72)],kind='pawn',n=25,d=.56,ps=.78,ts=3.3,dt=.05,vals=['100,000','200,000','300,000','350,000+'],tv=4.86,ns=.48,ne=5.9)],(5.80,'1 : 0 TURKEY!',.36,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.40),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.46,3.05)],kind='tank',n=5,d=.60,k=.85,ts=1.35,dt=.10,vals=['100','200','300'],tv=2.40,ns=.52,ne=3.2),dict(i=0,t=3.12,tt=[('TURKEY',.48,TRT_(),3.14,3.84),('OVER 2,000!!',.38,WE(2.),3.90,99)],kind='tank',n=30,d=.52,k=.95,ts=3.3,dt=.03,vals=['500','1,000','1,500','2,000+'],tv=4.06,ns=.6)])
def d_sale():
    W_((.36,.48,.62),1.,(.74,.80,.84));clouds(16,9,5,(.95,.95,.97));box((0,4,-.06),(30,26,.1),mat('asp',(.09,.095,.10),.95,noise=8),None,bev=0);e=emp((0,1.7,0));tank2(e,mat('tkg',(.20,.22,.17),.6),.62,1);tg=emp((0,0,0));box((0,0,0),(1.05,.04,.44),PAP(),tg,bev=.03);S1=text('FOR SALE',(0,-.028,-.01),.20,RED(),tg,ext=.003);S2=text('SOLD!!',(0,-.028,-.01),.25,RED(),tg,ext=.003)
    fl=[box((-1.8+.4*i,3.4,2.65+.05*sin(i*2)),(.22,.02,.20),mat('fl%d'%(i%3),((.8,.05,.05),(.9,.65,.05),(.05,.05,.05))[i%3],.6),None,bev=0,rot=(0,pi/4,0)) for i in range(10)];g=ger((-.80,.55,0),.35,'grin',.92);t_=tk_((.80,.55,0),-.35,'grin',.92);N=[box((0,0,-9),(.24,.01,.12),mat('bll',(.20,.55,.22),.7),None,bev=0) for _ in range(12)];light((-3,-3.5,5),(0,1,1),720,.8,(1,.94,.8));light((3,-2,3),(0,1,1),260,.8,(.7,.8,1));H=hud(('HUNDREDS OF THEM?',.25,BLK(),.10,1.32),('GERMAN LEOPARDS!!',.255,RDK(),1.40,2.10),('BRO SOLD THEM!!',.30,BLK(),2.16,99),y=.95)
    def u(p,t):
        o=t>2.12;tg.location=(0,.70,2.18+.02*sin(t*5));tg.rotation_euler=(0,.07*sin(t*4)+.25*math.exp(-max(0,t-2.12)*8)*o,0);hid(S1,o);hid(S2,not o);(cross_(g,brow=.2,lid=.3) if not o else g.pose(la=(1.2,-.3),ra=(1.2+.2*sin(t*16),-.3),le=1.2,re=1.2,brow=.3,look=(0,-.5)));(t_.pose(la=(.4,.1),ra=(1.6,-.3),le=.4,re=.3,brow=.4) if not o else yes(t_));t_.root.location.z=.10*abs(sin(t*10))*o
        for c in(g,t_): c.idle(1.);c.mouth('grin' if not o else 'open')
        for i,q in enumerate(N): f=(t*1.1+i/12)%1;q.location=(mix(.55,-.70,f),.15+.1*sin(i*3),1.25+.75*sin(pi*f)+.08*sin(i*5)) if o else (0,0,-9);q.rotation_euler=(t*5+i,t*3+i,i)
        titles(H,t);camh(mix(mix((1.2,-1.4,.8),(0,-2.9,1.55),ease(t/1.3)),(0,-2.55,1.6),sm(2.05,2.25,t)),(0,.7,mix(1.1,1.50,ease(t/1.3))),27,t,.009+.05*math.exp(-abs(t-2.14)*8))
    return u
def e_money(): return D.count(('ROUND 3: MONEY',.27,Y_(2.3),.05,1.20),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.24,1.95),('$100 BILLION+',.33,Y_(2.4),2.00,3.60)],kind='coin',n=54,cols=6,org=(11.6,50.2),ts=.9,dt=.03,k=.56),dict(i=0,t=3.68,tt=[('TURKEY',.48,TRT_(),3.70,4.28),('WAY LESS',.42,WE(2.),4.34,4.86)],kind='coin',n=15,cols=6,org=(33.4,38.6),ts=3.8,dt=.03,k=.62)],(4.92,'2 : 1',.70,1))
# ================================================================ STRATEGY: the road trip
RT=[(11.6,49.0),(13.6,48.4),(16.4,48.0),(18.9,47.2),(20.2,45.2),(21.9,43.4),(23.8,42.3),(26.3,41.6),(28.9,41.0),(32.4,39.9)]
def g_drive():
    M=D.map();a=tk_(M.P(36.6,39.6,M.top),0,'grin',.86);b=ger(M.P(9.6,51.9,M.top),0,'grin',.68);[lean(c) for c in(a,b)];P=[M.P(x,y,.0) for x,y in RT];P=[Vector((q[0],q[1],.17 if i in(0,8,9) else .09)) for i,q in enumerate(P)];L=[0]
    for u0,u1 in zip(P,P[1:]): L.append(L[-1]+(u1-u0).length)
    def at(f): s=min(max(f,0),.9999)*L[-1];j=max(k for k in range(len(L)-1) if L[k]<=s);return P[j].lerp(P[j+1],(s-L[j])/(L[j+1]-L[j])),P[j+1]-P[j]
    dm=mat('dsh',(1,.8,.1),.5,emit=2.2);n=46;DS=[]
    for i in range(n): q,_=at((i+.5)/n);e_=emp(q);sph((0,0,0),(.045,.045,.03),dm,e_,seg=10);DS.append((e_,i/n))
    cr=car_(None,.20);N=num(tuple(M.P(18.5,36.8,.62)),['500 KM','1,000 KM','2,000 KM'],.58,WE(1.9),2.80);H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.02),("THEY DON'T TOUCH!",.26,WE(2.),1.08,2.62),('ROAD TRIP??',.40,Y_(2.4),2.70,99))
    v0=(M.P(22.8,44.0,.2),11.6,.84,0)
    def u(p,t):
        k=sm(2.55,4.7,t);q,d=at(k);cr.location=q+Vector((0,0,.02+.012*abs(sin(t*28))));cr.rotation_euler=(0,.04*sin(t*20),math.atan2(d[0],-d[1]));cr.scale=(.20*pops(t,2.3),)*3
        for o,x in DS: o.scale=(1 if x<=max(k,sm(1.7,2.4,t)) else .001,)*3
        fists(a,t,0,-1) if t<2.6 else a.pose(la=(.4,.1),ra=(2.3,.6+.35*sin(t*11)),le=.3,re=.3,brow=.4);fists(b,t,1,1) if t<2.6 else b.pose(la=(.4,.1),ra=(2.3,.6+.35*sin(t*10)),le=.3,re=.3,brow=.4)
        for c in(a,b): c.idle(1.);c.mouth('flat' if t<2.6 else 'grin')
        N(t);titles(H,t);z=sm(3.6,4.4,t);look(v0[0].lerp(q+Vector((0,0,.2)),z),mix(v0[1]*(1.3-.3*ease(t/1.1)),4.2,z),mix(v0[2],.62,z),.0,t=t,amt=.008)
    return u
def g_car():
    W_((.34,.54,.78),1.,(.95,.82,.62));clouds(18,10,5,(.97,.95,.92));lawn((.34,.36,.14));rd=box((0,8,-.02),(2.7,40,.06),mat('rod',(.075,.078,.085),.95),None,bev=0);LN=[box((0,0,.015),(.09,.8,.012),WE(.6),None,bev=0) for _ in range(12)];TR=[];tm_=mat('trm',(.20,.10,.04),.9);lf=mat('lfg',(.07,.24,.05),.95,noise=12)
    for i in range(12): e=emp((0,0,0));cap((0,0,0),(0,0,.7),.07,tm_,e);sph((0,0,1.15),(.42,.42,.55),lf,e);TR.append(e)
    c=car_(None,1.);a=tk_((-.32,.0,.18),0,'flat',.66);b=ger((.32,.0,.18),0,'open',.66);K=[(tk_((-.30,.72,.36),0,'open',.50)),(ger((.30,.72,.36),0,'open',.50))];[setattr(q.root,'parent',c) for q in(a,b)+tuple(K)];light((-3,-4,5),(0,0,1),800,.8,(1,.92,.76));light((3,-3,3),(0,0,1),320,.8,(.75,.85,1));H=hud(('ARE WE THERE YET?!',.25,RDK(),.10,99),y=.92)
    def u(p,t):
        c.location=(.05*sin(t*3),.9,.025*abs(sin(t*21)));c.rotation_euler=(0,.022*sin(t*13),0)
        for i,q in enumerate(LN): q.location.y=-3+((i*1.7+20-t*-9)%20.4) if 0 else -3+((i*1.7-t*-6)%20.4)
        for i,q in enumerate(TR): q.location=((-2.6 if i%2 else 2.6)+.3*sin(i*5),-2+((i*1.9+t*6)%22),0)
        a.pose(la=(1.2,-.2),ra=(1.2,-.2),le=1.,re=1.,brow=-.7,lid=.45,look=(.5*sin(t*5),.4));b.pose(la=(.8,-.3),ra=(2.3,.5),le=1.2,re=.4,brow=.7,look=(-.8,0))
        for i,q in enumerate(K): q.pose(la=(2.6,.2+.3*sin(t*16+i*2)),ra=(2.6,.2-.3*sin(t*16+i*2)),le=.3,re=.3,brow=.6);q.mouth('open' if sin(t*18+i*2)>-.4 else 'flat')
        [q.idle(1.) for q in(a,b)+tuple(K)];a.mouth('flat');b.mouth('open');titles(H,t);camh(mix((1.3,-2.3,1.0),(0,-3.1,1.65),ease(t/.9)),(0,.7,1.25),27,t,.012)
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Italy','Spain','Portugal','Belgium','Netherlands','Luxembourg','Denmark','Norway','Sweden','Finland','Estonia','Latvia','Lithuania','Poland','Czechia','Slovakia','Hungary','Slovenia','Croatia','Albania','North Macedonia','Montenegro','Greece','Bulgaria','Romania')
def h_call():
    M=D.map(NATO_);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(NATO_): R=[M._r(r) for r in ga[n] if max(p[1] for p in r)>30 and max(p[0] for p in r)>-11 and min(p[1] for p in r)<72];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.12,nb,None,wl,.012),2.05+.035*((i*7)%27)))
    a=tk_(M.P(35.4,39.4,M.top),0,'open',1.05);b=ger(M.P(10.2,51.0,M.top),0,'open',.98);[lean(c,-.24) for c in(a,b)];H=hud(('THE PARTNERS!',.29,Y_(2.3),.08,1.36),('TURKEY: IN NATO',.28,TRT_(),1.42,2.66),('GERMANY: IN NATO',.265,DEY(),2.72,99));va=(M.P(35.4,39.4,.92),4.7,.50,.10);vb=(M.P(10.2,51.0,.92),4.3,.50,-.10);vm=(M.P(21,45,.3),10.4,.80,0)
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        for c,on in((a,t<2.5),(b,t>2.5)): (yes(c) if on and t>1.3 else cross_(c));c.idle(1.);c.mouth('open' if on and t>1.3 else 'smirk')
        titles(H,t);v=(vm[0],vm[1],vm[2],vm[3]);v=fly(v,va,(t-.75)/.55,.5) if t>.75 else v;v=fly(va,vb,(t-2.42)/.42,3.) if t>2.42 else v;look(*v,t=t,amt=.007)
    return u
def h_chat():
    room((.05,.09,.22));ph=emp((0,1.25,1.95));box((0,0,0),(1.62,.10,2.15),BLK(),ph,bev=.12);box((0,-.055,0),(1.48,.02,1.98),mat('chb',(.80,.85,.82),.6,emit=.35),ph,bev=.05);box((0,-.07,.86),(1.48,.02,.26),mat('chh',(.03,.16,.42),.5,emit=.3),ph,bev=0);text('NATO GROUP CHAT',(0,-.085,.855),.135,WE(1.2),ph,ext=.001);BB=[]
    for i,(q,x,z,c) in enumerate((('TURKEY: YO',-.10,.54,(.95,.95,.95)),('GERMANY: YO',.05,.24,(.70,.92,.62)),('...',-.42,-.06,(.95,.95,.95)),('...',.42,-.32,(.70,.92,.62)))): e=emp((x,-.09,z),ph);box((0,0,0),(.18+.100*len(q),.02,.25),mat('cb%d'%(i%2),c,.6,emit=.3),e,bev=.05);text(q,(0,-.015,-.005),.128,BLK(),e,ext=.001);BB.append((e,.08+.22*i))
    a=tk_((-.66,.35,0),.35,'flat',.72);b=ger((.66,.35,0),-.35,'flat',.72);DA=[sweat(c) for c in(a,b)];key3((0,.7,1.4),1.2);H=hud(('SAME GROUP CHAT!',.27,Y_(2.3),.02,.76),('AWKWARD!!',.46,RG(),.82,99),y=1.0)
    def u(p,t):
        o=t>.8
        for e,d in BB: e.scale=(pops(t,d,9),)*3
        for i,(c,d) in enumerate(((a,1),(b,-1))): (c.pose(la=(.9,-.4),ra=(.9,-.4),le=1.6,re=1.6,brow=.2,look=(d*.5,.8)) if not o else c.pose(la=(.4,.1),ra=(2.3,-.75),le=.5,re=1.75,brow=.8,look=(d*.95*(sin(t*4)>-.2),0)));c.idle(1.);c.mouth('smirk' if not o else 'flat');drip(DA[i],t+i*.3 if o else -9)
        titles(H,t);camh(mix((-.8,-2.2,1.5),(0,-2.85,1.72),ease(t/.8)),(0,.7,1.78),27,t,.007+.05*math.exp(-abs(t-.84)*8))
    return u
# ================================================================ PLOT TWIST: 1914
def i_run():
    W_((.30,.36,.42),1.,(.80,.72,.58));clouds(18,9,5,(.86,.82,.76));box((0,8,-.06),(50,40,.1),mat('se2',(.03,.14,.20),.25,noise=5),None,bev=0);S0=emp((0,0,0));warship(S0,1.0,(.30,.32,.34));[cyl((0,y,1.02),.13,.75,mat('fun',(.30,.32,.34),.6),S0,bev=.02) for y in(.18,.62)];BR=[emp((0,0,0)) for _ in(0,1)];[warship(e,.80,(.52,.50,.46)) for e in BR];SM=smoke(18,(.10,.10,.11),.55);FO=smoke(16,(.92,.95,.97),.7);g=nat('slr',(0,-.62,.40),0,'open',.52);g.root.parent=S0;cyl((0,.02,.60),.36,.10,JM('w',WHC),g.head,bev=.03);cyl((0,-.02,.52),.35,.05,BLK(),g.head);SP=[(emp((0,0,0)),x,y,d) for x,y,d in((-1.0,1.2,1.5),(1.05,.8,2.0),(-.85,.2,2.45),(1.1,1.7,2.8))];w=mat('spl',(.85,.93,.97),.4,alpha=.8);[[sph((.24*cos(j*1.05)*(.4+.6*(j%2)),.24*sin(j*1.05)*(.4+.6*(j%2)),.25+.16*(j%5)),(.12-.007*j,)*3,w,e,seg=12) for j in range(11)] for e,*_ in SP]
    light((-4,-4,6),(0,1,1),820,.9,(1,.92,.80));light((3,-3,3),(0,1,1),260,.9,(.7,.82,1));H=hud(('PLOT TWIST...',.33,BLK(),.08,.86),('1914',.62,RDK(),.92,1.72),('A GERMAN WARSHIP',.255,BLK(),1.80,2.52),('RUNS FROM THE BRITISH!',.205,RDK(),2.58,99),y=.95)
    def u(p,t):
        S0.location=(.10*sin(t*2.2),.55,.02+.05*sin(t*5));S0.rotation_euler=(.04*sin(t*5),.05*sin(t*3.4),.10*sin(t*2.2+1))
        for i,e in enumerate(BR): k=sm(.6,3.2,t);e.location=((-1.45,1.55)[i]*(1.15-.15*k),mix(8.5,4.6+.5*i,k),.05*sin(t*4+i));e.rotation_euler=(.03*sin(t*4+i),0,(-.12,.12)[i])
        for i,o in enumerate(SM): f=(t*.9+i/18)%1;o.location=S0.location+Vector((.10*sin(i*2),.2+.44*(i%2)+2.6*f,1.45+.9*f));o.scale=(.07+.28*f,)*3
        for i,o in enumerate(FO): f=(t*1.6+i/16)%1;d=1 if i%2 else -1;o.location=S0.location+Vector((d*(.10+.75*f),-1.5+2.0*f,.03));o.scale=(.05+.13*f,)*3
        for e,x,y,d in SP: f=(t-d)/.7;e.location=(x,y,-.9+1.0*sin(pi*f)) if 0<f<1 else (0,0,-9)
        g.pose(la=(2.7,.3+.3*sin(t*14)),ra=(2.7,.3-.3*sin(t*14)),le=.3,re=.3,brow=.9,look=(.8*sin(t*6),0));g.idle(1.);g.mouth('open');titles(H,t);camh(mix((2.2,-2.4,1.0),(.0,-3.6,1.9),ease(t/2.)),(0,.6,mix(.8,1.25,ease(t/2.))),27,t,.012)
    return u
def i_hats():
    W_((.40,.52,.68),1.,(.98,.80,.58));clouds(18,9,5,(.98,.92,.86));box((0,9,-.30),(50,30,.1),mat('se3',(.04,.20,.28),.25,noise=5),None,bev=0);w=mat('mqw',(.72,.62,.50),.85,noise=5)
    for x,y,k in((-1.9,11,1.3),(2.1,12,1.5)):
        sph((x,y,.75*k),(.95*k,.95*k,.85*k),w,seg=28);box((x,y,.3*k),(2.1*k,1.6*k,.9*k),w,None,bev=.04);[(cyl((x+d*1.35*k,y,1.15*k),.085*k,2.5*k,w,None),cyl((x+d*1.35*k,y,2.60*k),.10*k,.50*k,mat('mqr',(.22,.26,.30),.6),None,r2=.005)) for d in(-1,1)]
    dk=mat('dkw',(.42,.28,.14),.8,noise=6);box((0,1.6,-.03),(5,4.2,.1),dk,None,bev=0);[box((x,1.6,.024),(.012,4.2,.004),mat('dkl',(.14,.08,.04),.9),None,bev=0) for x in[-2.4+.3*i for i in range(17)]];[cap((x,3.6,0),(x,3.6,.8),.025,WHT(),None) for x in(-2.2,-1.1,0,1.1,2.2)];cap((-2.4,3.6,.8),(2.4,3.6,.8),.025,WHT(),None);cap((1.02,1.9,0),(1.02,1.9,3.1),.03,WHT(),None)
    F1=emp((0,0,0));q=[box((0,0,.13*(1-i)),(.78,.02,.13),m,F1,bev=0) for i,m in enumerate((BLK(),JM('w',WHC),JM('r',REDC)))];F2=emp((0,0,0));box((0,0,0),(.78,.02,.42),JM('r',REDC),F2,bev=0);cres((-.08,-.014,0),.13,JM('w',WHC),F2,.012);star((.10,-.014,0),.06,JM('w',WHC),F2)
    S_=[];fz=mat('fez',(.52,.015,.02),.85,noise=16);wh=JM('w',WHC)
    for i,(x,y,k) in enumerate(((0,.55,.95),(-.80,1.15,.92),(.62,1.25,.92))):
        c=nat('slr',(x,y,0),0,'flat',k);h1=emp((0,0,0),c.head);cyl((0,.02,.60),.40,.13,wh,h1,bev=.04);cyl((0,0,.51),.375,.06,BLK(),h1);h2=emp((0,0,0),c.head);cyl((0,.03,.70),.31,.36,fz,h2,r2=.235,bev=.03);cap((0,.03,.88),(.20,-.05,.86),.012,BLK(),h2);sph((.22,-.06,.78),(.03,.03,.08),BLK(),h2);S_.append((c,h1,h2,i))
    light((-3,-3.5,5),(0,.9,1.2),720,.8,(1,.92,.76));light((3,-2.4,3),(0,.9,1.2),280,.8,(.75,.85,1));H=hud(('ISTANBUL!!',.42,RDK(),.42,1.10),('NEW FLAG!',.42,BLK(),1.16,1.76),('NEW NAME!',.42,BLK(),1.80,2.42),('SAME CREW...',.38,BLK(),2.46,3.18),('NEW HATS!!',.46,RDK(),3.24,4.08),('BEST DISGUISE EVER',.235,BLK(),4.14,99),y=.97)
    def u(p,t):
        k=sm(1.16,1.40,t);z=2.78-1.0*sm(1.12,1.22,t)*(1-sm(1.24,1.40,t));n=t>1.23;F1.location=(.60,1.9,z) if not n else (0,0,-9);F2.location=(.60,1.9,z) if n else (0,0,-9);[setattr(f,'rotation_euler',(0,.05*sin(t*6),.12*sin(t*5))) for f in(F1,F2)]
        for c,h1,h2,i in S_:
            d=3.40+.12*i;o=t>d;f=max(0,t-d);h1.location=(0,.5*f*3*(.4 if i==0 else (-1 if i==1 else 1)),2.2*f);h1.rotation_euler=(f*6,0,0);hid(h1,f>.8);hid(h2,not o);h2.location=(0,0,.9*(1-ease(f/.16)));q=t>4.1
            (c.pose(la=(.25,.05),ra=(2.15,.75),le=.1,re=1.9,brow=-.1) if q else (c.pose(la=(1.0,-.4),ra=(1.0,-.4),le=1.5,re=1.5,brow=.5,look=(.7*sin(t*4+i),.2)) if t<3.3 else yes(c)));c.root.location.z=.08*abs(sin(t*10+i))*(3.4<t<4.1);c.idle(1.);c.mouth('flat' if t<3.3 else 'open' if not q else 'grin')
        titles(H,t);v=mix((-.9,-2.9,1.2),(0,-3.0,1.8),ease(t/1.1));k2=sm(2.4,2.6,t);k3=sm(4.05,4.2,t);camh(mix(mix(v,(0,-2.6,1.72),k2),(0,-2.15,1.68),k3),mix((.15,1.,1.75),(0,.8,1.62),k2),27,t,.008+.05*math.exp(-abs(t-3.42)*8))
    return u
# ================================================================ SERIOUS PART
def j_share():
    W_((.05,.05,.10),.8,(.50,.26,.16));clouds(16,9,4,(.62,.36,.28));box((0,3,-.06),(30,24,.1),mat('pvm',(.20,.16,.14),.95,noise=8),None,bev=0);bn=OAK();box((0,1.0,.40),(2.2,.55,.08),bn,None,bev=.02);[box((d*.85,1.0,.18),(.10,.45,.36),bn,None,bev=.01) for d in(-1,1)];a=tk_((-.42,.75,.0),.18,'smirk',.95);b=ger((.42,.75,.0),-.18,'smirk',.95);X=[doener(None,.46,False) for _ in(0,1)];light((-2.4,-2.4,3.2),(0,.8,1.2),300,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.8,1.2),180,.7,(.65,.72,1));r=random.Random(3);[sph((x,4.6+.2*sin(x*3),3.0-.22*cos(x*1.1)),(.045,)*3,mat('blb',(1,.72,.32),.4,emit=9),None,seg=10) for x in[-2.6+.4*i for i in range(14)]];H=hud(('3 MILLION PEOPLE',.255,WE(1.7),.95,2.50),('TURKISH ROOTS',.28,WE(1.7),2.56,3.62),('NOBODY NEEDS THIS WAR',.20,WE(1.7),3.70,99),y=.94)
    def u(p,t):
        for i,(c,d) in enumerate(((a,1),(b,-1))): bt=max(0,sin(t*1.9+i*1.7));c.pose(la=(1.15+.25*bt,-.42),ra=(1.15+.25*bt,-.42),le=1.05+.4*bt,re=1.05+.4*bt,brow=.25,look=(d*.6,0));c.idle(1.);c.mouth('smirk');X[i].location=(-d*.42+d*.05,.26,1.02+.16*bt);X[i].rotation_euler=(-.2,0,0)
        titles(H,t);camh(mix((-.5,-2.6,1.35),(.3,-2.9,1.55),ease(p)),(0,.7,1.62),27,t,.003)
    return u
def m_end(): return D.end(.66,1.56,2.34,2.86)
CUTS=[(0,a_kebab,'cut'),(3.20,a_war,'cut'),(5.26,b_vs,'whip'),(7.64,b_who,'cut'),(8.32,b_fam,'cut'),(12.80,c_sold,'whip'),(19.46,d_tank,'whip'),(24.44,d_sale,'cut'),(28.28,e_money,'whip'),(33.80,g_drive,'whip'),(40.04,g_car,'cut'),(41.34,h_call,'whip'),(45.38,h_chat,'cut'),(47.58,i_run,'cut'),(51.10,i_hats,'cut'),(56.66,j_share,'black'),(62.12,m_end,'whip')]
END=66.3
