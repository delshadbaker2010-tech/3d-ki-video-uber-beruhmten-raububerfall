"""Poland vs. Italy, a friendly debate on the 3D flag map: ketchup on pizza, soldiers, tanks, carriers (and a rubber duck), a four hour dinner as the secret weapon, the two anthems that mention each other, Queen Bona and the soup vegetables called 'Italian stuff', pizza or pierogi as the open last round. Generic figures, no logos. The quiet part: Monte Cassino, 1944."""
import sys,os,importlib.util,modcache
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_hr=_load('hun_rou','hun_rou/scenes.py');conf=_hr.conf;_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;_fu=_load('fra_usa','fra_usa/scenes.py');wall2=_fu.wall2;_ig=_load('isl_gbr','isl_gbr/scenes.py');daysea=_ig.daysea;_ae=_load('arg_eng','arg_eng/scenes.py');stad=_ae.stad;Crowd=_ae.Crowd;_pg=_load('pol_ger','pol_ger/scenes.py');_ie=_load('ita_esp','ita_esp/scenes.py');_pi=_load('phl_idn','phl_idn/scenes.py');cop=_pi.cop;mic=_pi.mic;note_=_pi.note_;_gb=_load('gbr_ger','gbr_ger/scenes.py');duck=_gb.duck;heart_=_load('aus_nzl','aus_nzl/scenes.py').heart_;_uw=_load('us_world_','us_world/scenes.py');soldier=_uw.soldier;carrier=_uw.carrier;import people
INK=lambda:mat('ink_',(.010,.010,.013),.95);PLT=lambda:mat('plt_',(1,.26,.32),.4,emit=2.2);ITT=lambda:mat('itt_',(.25,1,.45),.4,emit=2.1);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);KET=lambda:mat('ket',(.62,.012,.008),.16);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
C_['Y']=(.85,.55,.03);C_['V']=(.28,.02,.10);NAT.update(qun=('VVV',0))
def _bald(c): nohair(c);return c
def pol(loc,rz=0,mood='smirk',k=1.): return _bald(_pg.pol(loc,rz,mood,k))
def ita(loc,rz=0,mood='smirk',k=1.): return _bald(_ie.ita(loc,rz,mood,k))
A_=dict(n='Poland',t='POLAND',h=.46,flag=('pl',{}),f=pol,at=(20.6,52.2),view=(19.4,51.4,5.6,.74,.06),num=(19.4,47.2),col=PLT,pc='r',tk=(.17,.25,.09),k=.72,win=3.2)
B_=dict(n='Italy',t='ITALY',h=.44,flag=('it',{'panel':3}),f=ita,at=(11.4,44.2),view=(11.6,42.3,5.2,.82,-.06),num=(11.6,39.6),col=ITT,pc='g',tk=(.16,.30,.14),k=.72,win=3.2)
D=Duel(A_,B_,(0,29,34,58),.50,46.,((7.4,45.9,.32),(9.6,46.5,.30),(11.6,46.9,.28),(20.0,49.25,.22)))
def pizza(p=None,k=1.,top=True):
    e=emp((0,0,0),p);e.scale=(k,)*3;cr=mat('piz',(.62,.34,.12),.8,noise=12);cyl((0,0,.03),.60,.05,cr,e,v=48,bev=.015);tor((0,0,.06),.585,.055,cr,e);cyl((0,0,.062),.55,.02,mat('pzs',(.55,.05,.02),.5),e,v=44);r=random.Random(4);ch=mat('pzc',(.95,.70,.24),.45,noise=8);[sph((.43*math.sqrt(r.random())*cos(a),.43*math.sqrt(r.random())*sin(a),.066),(r.uniform(.10,.17),r.uniform(.10,.17),.016),ch,e,seg=12) for a in[i*.5 for i in range(26)]]
    if top:
        [cyl((q*cos(a),q*sin(a),.084),.085,.016,mat('slm',(.48,.05,.03),.45,noise=10),e,v=20) for q,a in((.0,0),(.33,.2),(.33,1.35),(.34,2.6),(.33,3.8),(.32,5.0))];[sph((q*cos(a),q*sin(a),.10),(.060,.028,.010),mat('bsl',(.04,.24,.03),.5),e,rot=(.2,.1,a*2),seg=12) for q,a in((.20,.8),(.19,3.0),(.42,2.0),(.43,4.4),(.20,5.1))]
    return e
def bottle(p,loc=(0,-.05,-.29),rot=(0,0,0),k=1.):
    """ketchup bottle without a brand; the nozzle is child [-1]"""
    e=emp(loc,p,rot);e.scale=(k,)*3;lathe([(.01,-.22),(.13,-.22),(.14,-.18),(.13,.12),(.07,.24),(.055,.27),(.01,.27)],KET(),e,28);lathe([(.075,.25),(.07,.33),(.022,.44),(.01,.44)],WHT(),e,20);box((0,-.135,-.03),(.15,.02,.18),WHT(),e,bev=.01);sph((0,-.148,-.03),(.045,.01,.05),RED(),e,seg=12);return e,emp((0,0,.45),e)
def plank(col=(.30,.15,.06)): W_((.10,.07,.06),.8,(.22,.28,.32));floor((.24,.13,.08),.5);box((0,3.4,2),(12,.1,8),mat('kwl_',(.03,.13,.17),.9),None,bev=0);light((-2.4,-3,3.6),(0,.9,1.2),460,.6,(1,.90,.76));light((2.6,-2.6,2.8),(0,.9,1.2),260,.6,(.80,.88,1));light((0,1.,4.2),(0,1.6,1),220,.6,(1,.9,.8))
# ================================================================ HOOK: ketchup on pizza
def a_ket():
    plank();[box((x,3.3,2.5),(1.2,.25,.07),mat('shl',(.25,.12,.05),.7),None,bev=.01) for x in(-1.5,1.5)];[cyl((x,3.2,2.66),.10,.26,mat('jar%d'%(i%3),((.6,.08,.04),(.75,.55,.12),(.10,.30,.08))[i%3],.4),None,bev=.02) for i,x in enumerate((-1.8,-1.5,-1.2,1.2,1.5,1.8))];box((0,.45,.40),(3.2,1.2,.80),mat('tb3',(.34,.17,.07),.55,noise=6),None,bev=.04);Z=pizza(None,.88);Z.location=(-.08,.30,.94);Z.rotation_euler=(.42,0,.2)
    a=pol((-.50,1.35,0),.15,'grin',.95);b=ita((.66,1.55,0),-.25,'flat',.92);B,N=bottle(a.elb[1],rot=(0,0,0),k=1.15);n=60;K_=[sph((0,0,-9),(.045,.045,.032),KET(),Z,seg=12) for _ in range(n)];PT=[(.43*(1-2*((i/12)%1)) if int(i/12)%2==0 else -.43*(1-2*((i/12)%1)),.36-.72*i/n,.115) for i in range(n)];PT=[(x*math.sqrt(max(.1,1-(y/.55)**2)),y,z) for x,y,z in PT];ST=[sph((0,0,-9),(.022,)*3,KET(),None,seg=8) for _ in range(12)];BL=[sph((0,0,-9),(.1,)*3,KET(),Z,seg=20) for _ in range(12)];r=random.Random(3);SP=[(sph((0,0,-9),(.05,)*3,KET(),None,seg=10),r.uniform(-1,1),r.uniform(.6,1.4),r.uniform(-.8,.4)) for _ in range(40)];FC=[(sph((x,y,z),(w,.03,w),KET(),b.head,seg=14),w) for x,y,z,w in((-.16,-.30,.42,.085),(.20,-.27,.16,.10),(.05,-.345,.34,.05),(-.05,-.33,.03,.06))]
    H=hud(('IN POLAND...',.30,PLT(),.03,1.24),('KETCHUP?!',.42,RDG(),1.30,2.10),('ON PIZZA??',.36,Y_(2.4),2.16,2.98),('KETCHUP!!',.44,RDG(),3.04,3.84),('ON PIZZA!!',.38,Y_(2.4),3.90,99),y=.92)
    def u(p,t):
        o=t>3.04;q=t-3.04;h=min(n,int(4+n*min(1,t/2.9)))
        a.pose(ra=(1.28+.10*sin(t*9),.42+.22*sin(t*6)),re=.25,la=(.6,.1) if not o else (2.6,-.3+.2*sin(t*13)),le=.5,brow=.35 if not o else .8,look=(.4,-.6));B.rotation_euler=(2.35,.0,0);a.idle(1.);a.mouth('grin' if not o else 'open')
        bpy.context.view_layer.update();A=N.matrix_world.translation.copy();P=Z.matrix_world@Vector(PT[min(n-1,h-1)])
        for i,s in enumerate(K_): s.location=PT[i] if i<h else (0,0,-9)
        for i,s in enumerate(ST): s.location=A.lerp(P,(i+.5)/12) if t<4.3 else (0,0,-9);s.scale=((.022 if not o else .05)*(1+.25*sin(t*30+i)),)*3
        for i,s in enumerate(BL): a_=i*2.4;v=ease((q-.03*i)/.5);s.location=(.30*cos(a_)*min(1,i/5),.30*sin(a_)*min(1,i/5),.12+.10*v);s.scale=((.02+.20*v)*(1+.06*sin(t*12+i)),)*3 if o else (.001,)*3
        for s,x,w,y in SP: v=t-3.90;s.location=(-.05+1.3*x*v,.3+y*v*1.6,1.1+2.6*w*v-4.2*v*v) if 0<v<.8 else (0,0,-9)
        for s,w in FC: g=pops(t,4.0,9);s.scale=(w*g+.0002,.03*g+.0002,w*g+.0002)
        b.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.9,look=(-.7,-.6),lid=.05) if not o else b.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.98,look=(-.5,-.5),head=(0,0,.15*sin(t*17)));b.idle(.6);b.mouth('flat' if t<1.35 else 'open')
        titles(H,t);z=sm(1.7,2.1,t)*(1-sm(2.9,3.04,t));w=sm(3.85,4.0,t);camh(mix(mix(mix((-.3,-1.25,1.9),(-.1,-1.9,1.85),ease(t/1.2)),(.45,-.95,1.8),z),mix((0,-1.9,1.85),(.25,-1.5,1.72),w),sm(2.9,3.04,t)),mix(mix((-.1,.6,1.18),(.55,1.3,1.5),z),mix((0,.9,1.34),(.4,1.3,1.42),w),sm(2.9,3.04,t)),29,t,.010+.10*math.exp(-abs(q)*7)*o)
    return u
def a_cop():
    """Italy calls the police about it"""
    W_((.03,.03,.08),.7,(.14,.12,.25));floor((.07,.07,.13),.3);box((0,3.4,2),(12,.1,8),mat('nwl',(.06,.08,.22),.9),None,bev=0);light((0,-3.4,2.6),(0,1,1.2),300,1,(1,.92,.84));LR=light((-2.6,-1.2,2.6),(0,1,1.3),900,.4,(1,.05,.05));LB=light((2.6,-1.2,2.6),(0,1,1.3),900,.4,(.08,.15,1));a=ita((-.52,.9,0),.25,'flat',.92);h=handset(a,-1,False);c=cop((.62,1.15,0),-.2,'flat',.90);T=emp((.22,.35,0));cyl((0,0,.38),.34,.76,mat('tb4',(.30,.14,.06),.6),T,bev=.02);Z=pizza(T,.56);Z.location=(0,0,.80);Z.rotation_euler=(.5,0,0);[sph((.25*cos(i*2.4)*math.sqrt(i/14),.25*sin(i*2.4)*math.sqrt(i/14),.13),(.13,.13,.07),KET(),Z,seg=14) for i in range(14)];B=[box((0,-.38,.86+.20*i),(1.15,.02,.07),mat('tap',(.95,.62,.02),.6),T,bev=0,rot=(0,.18*(1 if i else -1),0)) for i in range(2)];tl=[text('NO!  NO!  NO!',(0,-.395,.845+.20*i),.062,INK(),T,rot=(pi/2,0,0)) for i in range(0)]
    H=hud(('HELLO?!',.46,WE(2.),.08,.62),('CALL THE...',.38,Y_(2.4),.68,1.16),('POLICE!!!',.48,RDG(),1.22,99),y=.92)
    def u(p,t):
        o=t>1.19;q=t-1.19;v=sin(t*17)>0;LR.data.energy=1100*v;LB.data.energy=1100*(not v)
        a.pose(la=(2.2,-.1),le=1.7,ra=(1.5+.35*sin(t*15),.1),re=.7,brow=-.7,look=(.7,-.3),head=(0,0,.12*sin(t*15)));a.root.location.z=.07*abs(sin(t*14));a.idle(1.);a.mouth('open' if sin(t*19)>-.4 else 'flat')
        c.root.location=(.72,1.15,mix(-2.4,0,ease(q/.18))) if q>-.05 else (0,0,-9);c.pose(la=(.3,.1),ra=(1.55,.35),le=.2,re=.05,brow=-.6 if t<2. else .8,look=(-.7,-.6),head=(.12,0,.14*sin(t*11)*o));c.idle(1.);c.mouth('open' if o and t<1.9 else 'sad')
        for i,b in enumerate(B): b.scale=(max(.001,ease((t-1.35-.1*i)/.2)),1,1)
        titles(H,t);camh(mix(mix((-.9,-1.0,1.6),(-.45,-1.3,1.6),ease(t/1.0)),(0,-2.55,1.55),sm(1.1,1.24,t)),mix((-.5,.9,1.55),(.05,.9,1.42),sm(1.1,1.24,t)),29,t,.010+.10*math.exp(-abs(q)*7)*o)
    return u
def b_who(): return D.faceoff((('POLAND',.46,PLT(),.06,.74),('VS ITALY!',.42,ITT(),.78,1.26),('WHO WINS?!',.40,Y_(2.3),1.30,99),(SC[0],SC[1],SC[2](),1.32,99,.68)),(.05,.72),(.74,1.28),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.16),[dict(i=1,t=0,tt=[('ITALY',.44,ITT(),1.20,3.28)],kind='pawn',n=17,d=.40,ps=.70,ts=1.7,dt=.05,vals=['60,000','120,000','170,000'],tv=2.22,ns=.40,ne=3.24),dict(i=0,t=3.34,tt=[('POLAND',.46,PLT(),3.34,3.90),('OVER...',.46,WE(2.),3.94,5.44)],kind='pawn',n=22,d=.44,ps=.70,ts=3.9,dt=.045,vals=['100,000','150,000','200,000+'],tv=4.21,ns=.40,ne=5.44)],(5.52,'1 : 0 POLAND',.32,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.285,Y_(2.3),.05,1.22),[dict(i=1,t=0,tt=[('ITALY',.44,ITT(),1.26,2.80)],kind='tank',n=6,d=.62,k=1.25,ts=1.7,dt=.08,vals=['100','200'],tv=2.28,ns=.62,ne=2.78),dict(i=0,t=2.86,tt=[('POLAND',.46,PLT(),2.86,3.44),('OVER 600!!',.40,WE(2.2),3.48,4.90)],kind='tank',n=19,d=.50,k=1.25,ts=3.3,dt=.055)],(4.98,'2 : 0',.66,0))
def e_cook():
    """a ring of toy tanks around Italy"""
    W_((.34,.50,.78),1.,(.88,.84,.74));clouds(20,8,6,(.97,.95,.92));grass((.20,.34,.08));sun_l();a=ita((0,1.5,0),0,'flat',.95);S1=sweat(a);T=[]
    for i in range(9): w=-.15+(pi+.3)*i/8;x,y=2.05*cos(w),1.5+1.75*sin(w);o=emp((x,y,0));tank2(o,mat('tke',(.15,.22,.08),.6),.46,1);f=emp((0,.1,.80),o);cap((0,0,-.3),(0,0,.45),.014,STEEL(),f);box((.17,0,.37),(.34,.012,.11),WHT(),f,bev=0);box((.17,0,.26),(.34,.012,.11),RED(),f,bev=0);T.append((o,x,y,w))
    H=hud(('ITALY IS SO...',.285,INK(),.05,.92),('COOKED!!',.46,RDK(),.96,99),y=.92)
    def u(p,t):
        k=ease(t/.9)
        for o,x,y,w in T: m=mix(1.7,1.,k);o.location=(x*m,1.5+(y-1.5)*m,.02*abs(sin(t*20+w)));o.rotation_euler=(0,0,w-pi/2)
        a.pose(la=(2.5,-.2+.2*sin(t*14)),ra=(2.5,-.2-.2*sin(t*14)),le=.2,re=.2,brow=.95,look=(.9*sin(t*8),-.2),lid=.0);a.root.location.z=.08*abs(sin(t*13));a.idle(1.);a.mouth('open');drip(S1,t);titles(H,t);camh(mix((1.6,-2.6,2.7),(0,-2.3,2.35),ease(t/1.1)),(0,1.5,1.18),29,t,.010+.08*math.exp(-abs(t-.96)*7))
    return u
def f_duck():
    s=daysea(.05);a=pol((.45,2.2,.18),-.1,'grin',.92);box((.3,2.5,.06),(3.2,1.5,.20),mat('pier',(.34,.22,.12),.9,noise=9),None,bev=.02);[cyl((x,1.85,-.1),.09,1.0,mat('pier',(.34,.22,.12),.9),None) for x in(-1.1,1.6)];Q=duck(None,1.30);fl=emp((.18,0,.36),Q);cap((0,0,0),(0,0,.62),.012,STEEL(),fl);box((.13,0,.55),(.26,.01,.085),WHT(),fl,bev=0);box((.13,0,.465),(.26,.01,.085),RED(),fl,bev=0);SP=smoke(16,(.82,.93,1.),.8);B=emp((.45,1.7,0));S1=sweat(a)
    H=hud(('ROUND 3:',.44,INK(),.05,.82),('AIRCRAFT CARRIERS',.215,RDK(),.86,1.94),('POLAND HAS...',.285,INK(),2.02,3.36),('A RUBBER DUCK.',.26,RDK(),3.46,99),y=.92)
    def u(p,t):
        s.set(t);o=t>3.42;q=t-3.42;a.pose(la=(.3,.1),ra=(1.9,-.1),le=.2,re=1.9,brow=.1,look=(.8*sin(t*2.5),.1)) if not o else a.pose(la=(.3,.1),ra=(1.75,.25) if t<4.1 else (2.7,-.1),le=.2,re=.1,brow=.4,look=(-.5,-.6));a.idle(1.);a.mouth('grin' if not o else ('smirk' if sin(t*12)>0 else 'grin'))
        Q.location=(mix(-.05,-.25,ease(q/1.)),.75,mix(-1.2,.02,pops(t,3.42,7))+.05*sin(t*3)) if q>-.05 else (0,0,-9);Q.rotation_euler=(.06*sin(t*2.6),.08*sin(t*3.1),.45+.15*sin(t*1.4))
        for i,f in enumerate(SP): w=i*2.4;f.location=(-.1+.6*cos(w)*(1+1.6*q),.7+.4*sin(w),.1+1.9*q*(1+(i%3)/3)-4.6*q*q) if 0<q<.5 else (0,0,-9);f.scale=(.05,)*3
        titles(H,t);z=sm(3.3,3.5,t);camh(mix(mix((1.5,-2.2,1.2),(.1,-1.6,1.55),ease(t/2.2)),(-.05,-2.0,1.0),z),mix((.35,2.2,1.5),(.02,1.2,.98),z),29,t,.010)
    return u
def f_car():
    s=daysea(.05);C1=emp((0,0,0));c1=carrier(C1,.78);C2=emp((0,0,0));c2=carrier(C2,.70);a=ita((0,0,0),0,'grin',.56);J=[jet(None,.52) for _ in range(4)];Q=duck(None,.42);cf=conf(44,7);H=hud(('ITALY HAS...',.33,INK(),.05,.66),('TWO SHIPS!!',.345,RDK(),.70,1.46),('STEALTH JETS!!',.27,INK(),1.50,2.36),('2 : 1',.64,INK(),2.43,99),y=.93)
    def u(p,t):
        s.set(t);cf(t,t>2.43);k=ease(t/.9);C1.location=(-.55,mix(6.5,3.6,k),.03*sin(t*1.7));C1.rotation_euler=(0,.01*sin(t*1.4),-pi/2+.20);C2.location=(1.75,mix(9.5,6.6,ease((t-.5)/.9)),.03*sin(t*1.5+1));C2.rotation_euler=(0,0,-pi/2-.16)
        bpy.context.view_layer.update();P=C1.matrix_world@Vector((2.35*.78,0,.63*.78));a.root.location=P;a.root.rotation_euler=(0,0,.05);yes(a) if t>.6 else a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3);a.idle(1.);a.mouth('open');a.root.location.z+=.06*abs(sin(t*10))*(t>.6)
        for i,j in enumerate(J): v=(t-1.42-.16*i)/.95;j.location=mix((-.6+.9*i-.6,8.,1.0),(-2.2+1.5*i,-3.2,3.5+.2*(i%2)),max(0,v)) if 0<v<1.1 else (0,0,-9);j.rotation_euler=(-.22,.25*sin(t*3+i),.12*(1.5-i))
        Q.location=(.62,.55,.02+.04*sin(t*3));Q.rotation_euler=(.1*sin(t*4),.1*sin(t*5),.5+.3*sin(t*2));titles(H,t);camh(mix((1.3,-2.3,.55),(0,-2.7,1.05),ease(t/1.6)),(0,2.4,mix(1.1,1.35,ease(t/1.6))),30,t,.010+.05*math.exp(-abs(t-2.43)*7))
    return u
# ================================================================ STRATEGY: dinner
def resto(z=3.4):
    """a warm little restaurant: brick wall, arches, string lights, table with a checkered cloth"""
    W_((.06,.035,.03),.8,(.30,.18,.12));floor((.20,.09,.05),.45);box((0,z,2),(12,.1,8),mat('brk',(.45,.17,.08),.9,noise=14),None,bev=0);[(box((x,z-.06,1.55),(.80,.05,1.05),mat('frm',(.55,.34,.10),.4,.4),None,bev=.02),box((x,z-.10,1.55),(.66,.03,.90),mat('pcs',(.16,.36,.52),.7),None,bev=0),sph((x-.1,z-.12,1.32),(.24,.01,.20),mat('pcg',(.12,.30,.08),.8),None,seg=20),sph((x+.14,z-.13,1.78),(.08,.01,.08),mat('pcy',(1,.70,.12),.6),None,seg=16)) for x in(-1.75,1.75)];[sph((-3+.4*i,z-.5,2.95-.16*sin(pi*((i%5)/5))),(.05,)*3,mat('blb',(1,.72,.30),.4,emit=6),None,seg=10) for i in range(16)];light((-2.2,-2.6,3.),(0,.9,1.3),330,.6,(1,.84,.62));light((2.4,-2.2,2.6),(0,.9,1.3),220,.6,(1,.72,.55));light((0,.6,3.6),(0,1.6,1.),200,.6,(1,.85,.62))
def tablec(y=.45,w=2.6,z=.78):
    box((0,y,z-.02),(w,.95,.06),mat('clw',(.90,.88,.84),.8),None,bev=.02);box((0,y-.47,z-.30),(w,.02,.56),mat('clw',(.90,.88,.84),.8),None,bev=.01);r=mat('clr',(.62,.03,.03),.8);n=int(w/.2);[box((-w/2+.1+.2*i,y-.38+.19*j,z+.012),(.2,.19,.004),r,None,bev=0) for i in range(n) for j in range(5) if (i+j)%2==0];[box((-w/2+.1+.2*i,y-.482,z-.10-.19*j),(.2,.004,.19),r,None,bev=0) for i in range(n) for j in range(3) if (i+j)%2==1]
def candle(x,y,z=.80): cyl((x,y,z+.05),.05,.10,G(),None);cyl((x,y,z+.22),.032,.26,WHT(),None);f=sph((x,y,z+.41),(.026,.026,.06),mat('fl_',(1,.55,.10),.4,emit=9),None,seg=10);light((x,y-.1,z+.5),(x,y+1,z+.4),18,.1,(1,.6,.25));return f
def dish(m=(.93,.93,.90)): e=emp((0,0,0));lathe([(.01,0),(.22,.0),(.40,.06),(.42,.085),(.24,.035),(.01,.03)],mat('dsh',m,.25),e,40);return e
def pasta_(): 
    e=dish();r=random.Random(6);m=mat('spg',(.93,.66,.22),.45)
    for i in range(34): a=r.random()*6.28;q=.20*r.random();b=r.uniform(.05,.13);z=.06+.17*(1-q/.24)+.02*r.random();tor((q*cos(a),q*sin(a),z),b,.016,m,e,(r.uniform(-.5,.5),r.uniform(-.5,.5),0))
    sph((0,0,.24),(.17,.17,.07),KET(),e,seg=18);[sph((.07*cos(a),.07*sin(a),.30),(.06,)*3,mat('mbl',(.22,.08,.035),.8,noise=18),e,seg=14) for a in(0,2.1,4.2)];sph((.0,-.02,.36),(.06,.03,.012),mat('bsl',(.04,.24,.03),.5),e,seg=10);return e
def steak_():
    e=dish();m=mat('stk',(.20,.07,.03),.45,noise=10);sph((0,0,.11),(.27,.19,.075),m,e,seg=26);[cap((-.14+.09*i,-.12,.178),(-.08+.09*i,.11,.178),.010,BLK(),e) for i in range(4)];cap((.22,.02,.12),(.42,.07,.16),.035,mat('bne',(.92,.86,.74),.5),e);[sph((-.22+.06*i,-.20,.07),(.035,.035,.03),mat('pea',(.10,.42,.05),.4),e,seg=10) for i in range(6)];return e
def cake_():
    e=dish();c=mat('ck1',(.42,.20,.08),.8,noise=12);w=mat('crm',(.97,.94,.88),.5);[cyl((0,0,.08+.11*i),.27-.012*i,.07,c,e,v=36) for i in range(3)];[cyl((0,0,.135+.11*i),.275-.012*i,.045,w,e,v=36) for i in range(3)];[sph((.18*cos(a),.18*sin(a),.39),(.055,.055,.05),w,e,seg=12) for a in[i*pi/4 for i in range(8)]];[sph((.18*cos(a),.18*sin(a),.44),(.030,)*3,RED(),e,seg=10) for a in[i*pi/4 for i in range(8)]];return e
def g_din():
    resto();a=ita((0,1.35,0),0,'smirk',.98);tablec(.35);cs=[candle(x,.35) for x in(-.72,.72)];P_=pasta_();SM=smoke(8,(.95,.92,.88),.10);SPK=[star((0,0,-9),.05,mat('fxs',(1,.85,.25),.4,emit=4),None) for _ in range(12)];H=hud(('PSSST...',.44,WE(2.),.06,.40),('ITALY HAS A...',.27,WE(2.),.46,.94),('SECRET WEAPON',.265,RDG(),.98,1.94),('DINNER.',.50,Y_(2.4),2.01,99),y=.92)
    def u(p,t):
        o=t>1.98;q=t-1.98;a.pose(la=(.5,.1),ra=(2.05,-.35),le=.4,re=1.45,brow=-.35,lid=.35,look=(.8*sin(t*5),0),lean=.12) if not o else a.pose(la=(1.45,.50),ra=(1.45,.50),le=.35,re=.35,brow=.3,lid=.2);a.idle(1.);a.mouth('smirk' if sin(t*13)<.2 or o else 'open');P_.location=(0,.30,mix(2.9,.80,ease(q/.16))) if q>-.1 else (0,0,-9)
        for i,f in enumerate(cs): f.scale=(.026*(1+.1*sin(t*20+i)),.026,.06*(1+.2*sin(t*23+i*2)))
        for i,f in enumerate(SM): v=(t*.8+i/8)%1;f.location=(.16*sin(i*2.4+t),.30,1.18+.32*v) if o else (0,0,-9);f.scale=(.03+.03*v,)*3
        for i,f in enumerate(SPK): w=i*pi/6;f.location=((.45+1.0*q)*cos(w),.28,1.05+(.3+.8*q)*sin(w)) if 0<q<.7 else (0,0,-9);f.rotation_euler=(0,t*5+i,0)
        titles(H,t);z=sm(1.84,2.0,t);camh(mix(mix((-.35,-.55,1.73),(0,-.35,1.80),ease(t/1.8)),(0,-1.95,1.62),z),mix((0,1.35,1.74),(0,.9,1.34),z),29,t,.008+.10*math.exp(-abs(q)*7)*o)
    return u
def belly_(c): o=sph((0,-.10,.62),(.30,.28,.28),JM('w',WHC),c.body,seg=30);g=mat('btn_',(.85,.60,.12),.3,.7);return o
def g_four():
    """pasta, meat and cake land one after the other, the guest gets rounder"""
    resto();a=pol((-.02,1.40,0),0,'grin',.95);b=belly_(a);tablec(.30);[candle(x,.55) for x in(-1.05,1.05)];F=[pasta_(),steak_(),cake_()];S1=sweat(a);W=emp((-1.05,3.25,2.65));cyl((0,0,0),.40,.06,WHT(),W,(pi/2,0,0),v=40);tor((0,-.03,0),.40,.035,G(),W,(pi/2,0,0));h1=emp((0,-.06,0),W);cap((0,0,0),(0,0,.30),.018,INK(),h1);h2=emp((0,-.07,0),W);cap((0,0,0),(0,0,.19),.026,INK(),h2);[cyl((.32*sin(k*pi/6),-.04,.32*cos(k*pi/6)),.018,.02,INK(),W,(pi/2,0,0)) for k in range(12)]
    fk=emp((0,-.05,-.29),a.elb[1]);cap((0,0,-.10),(0,0,.22),.016,STEEL(),fk);[cap((x,0,.22),(x,0,.34),.010,STEEL(),fk) for x in(-.03,0,.03)];TM=(1.47,2.22,2.84);X=(-.62,.0,.62);H=hud(('IT TAKES...',.33,WE(2.),.06,.40),('FOUR HOURS!!',.30,Y_(2.4),.45,1.46),('PASTA!',.52,RDG(),1.52,2.16),('THEN MEAT!',.37,RDG(),2.22,2.68),('THEN CAKE!!',.33,RDG(),2.73,99),y=.93)
    def u(p,t):
        h1.rotation_euler=(0,t*9,0);h2.rotation_euler=(0,t*.75,0);g=sum(ease((t-x-.25)/.3) for x in TM);b.scale=((.20+.085*g)*(1+.02*sin(t*9)),.20+.075*g,.22+.055*g)
        for f,x,d in zip(F,X,TM): v=t-d;f.location=(x,.18,mix(3.0,.80,min(1,max(0,(v+.16)/.16))**2)+.10*abs(sin(v*14))*math.exp(-max(0,v)*6)) if v>-.16 else (0,0,-9);f.rotation_euler=(.28,0,.1)
        e_=any(0<t-d-.15<.5 for d in TM);a.pose(ra=(1.55+.45*sin(t*16)*e_,-.25),re=1.5,la=(.7,.3),le=.9,brow=(.4,.1,.5,.95)[int(min(3,g))],lid=.1+.1*g,look=(0,-.5));fk.rotation_euler=(2.6,0,0);a.idle(1.);a.mouth('open' if (e_ and sin(t*18)>0) or g>2.3 else ('grin' if g<2 else 'flat'));drip(S1,t if g>1.5 else -9);a.head.scale=(1+.04*g,1,1)
        titles(H,t);k=sm(.0,1.1,t);j=sum(math.exp(-abs(t-d)*9) for d in TM);camh(mix(mix((-.9,-1.2,2.2),(0,-2.1,1.7),k),(0,-1.85,1.55),sm(2.5,3.4,t)),mix(mix((-.7,2.6,2.3),(0,1.,1.42),k),(0,1.1,1.42),sm(2.5,3.4,t)),30,t,.008+.07*j)
    return u
def g_full():
    """the whole army, too full to move"""
    W_((.30,.50,.84),1.,(.90,.86,.78));clouds(20,8,6,(.97,.96,.94));grass((.16,.36,.09));sun_l();T=emp((1.15,4.6,0),None,(0,0,.5));tank2(T,mat('tkf',(.15,.22,.08),.6),.85,1);C=[]
    for i,(x,y,z) in enumerate(((0,.9,.05),(-1.0,1.9,.3),(.98,1.8,-.3),(-.15,2.9,0),(-1.6,3.5,.4))): c=pol((x,y,0),z,'flat',.86);b=belly_(c);C.append((c,b,i))
    H=hud(('NOW THE ARMY...',.255,INK(),.06,.60),("CAN'T MOVE!!",.315,RDK(),.64,99),y=.92)
    def u(p,t):
        for c,b,i in C:
            w=sin(t*5+i);b.scale=(.45*(1+.03*w),.40*(1+.05*w),.37*(1+.03*w));c.pose(la=(.85,.55),ra=(.85,.55),le=.95,re=.95,brow=.9,lid=.45,look=(.2*sin(t*2+i),.3),head=(-.12,0,.10*sin(t*3+i)));c.root.rotation_euler=(-.10,.05*sin(t*4+i),(.05,.3,-.3,0,.4)[i]);c.idle(.5);c.mouth('open' if (t*3+i)%2<1 else 'sad')
        titles(H,t);camh(mix((-.7,-1.9,.95),(0,-2.5,1.7),ease(t/.9)),(0,1.3,mix(1.1,1.28,ease(t/.9))),31,t,.010)
    return u
# ================================================================ PLOT TWIST: the two anthems
def bub(f,s=1):
    """speech bubble with a small flag"""
    e=emp((0,0,-9));w=mat('bbw',(.97,.97,.97),.6,emit=.5);sph((0,.03,0),(.50,.03,.36),w,e,seg=36);cyl((-s*.28,.03,-.34),.09,.24,w,e,(0,s*.6+pi,0),r2=.005,v=14)
    if f=='it': [box((-.19+.19*i,-.02,0),(.19,.03,.36),m,e,bev=0) for i,m in enumerate((mat('fig',(.0,.28,.06),.6),WHT(),RED()))]
    else: [box((0,-.02,.09-.18*i),(.57,.03,.18),m,e,bev=0) for i,m in enumerate((mat('fpw',(.80,.80,.80),.6),RED()))]
    box((0,-.008,0),(.60,.03,.39),mat('bbk',(.05,.05,.06),.7),e,bev=0);return e
def h_anth():
    A=Crowd(stad(True,75,4));a=pol((-.60,1.0,0),.12,'grin',.90);b=ita((.60,1.0,0),-.12,'grin',.90);m1=mic(a.elb[1],loc=(0,-.05,-.40),rot=(pi,0,0),k=1.15);m2=mic(b.elb[0],loc=(0,-.05,-.40),rot=(pi,0,0),k=1.15);B1=bub('it',1);B2=bub('pl',-1);NT=[note_(.62,(PLT() if i%2 else ITT()),i) for i in range(14)];[light((d*2.4,-2.8,3.4),(0,1,1.3),330,.6,c) for d,c in((-1,(1,.85,.86)),(1,(.82,1,.88)))]
    H=hud(('PLOT TWIST?',.34,WE(2.),.06,1.00),("POLAND'S ANTHEM",.245,PLT(),1.06,1.94),('TALKS ABOUT...',.265,WE(2.),1.98,2.48),('ITALY?!',.54,ITT(),2.53,3.20),("ITALY'S ANTHEM",.255,ITT(),3.26,4.14),('TALKS ABOUT...',.265,WE(2.),4.18,4.58),('POLAND!!',.48,PLT(),4.64,99),y=.93)
    def u(p,t):
        A(t,.14);pa=1.0<t<3.2;pb=t>3.25
        a.pose(ra=(1.70,-.34),re=1.15,la=(1.2+.5*sin(t*4),.5) if pa else (.3,.1),le=.4,brow=.5 if t<4.6 else .95,look=(0,.5) if pa else (.8,0),head=(-.14 if pa else 0,0,.10*sin(t*4)*pa));b.pose(la=(1.70,-.34),le=1.15,ra=(1.2+.5*sin(t*4),.5) if pb else (.3,.1),re=.4,brow=.5 if not 2.5<t<3.2 else .98,look=(0,.5) if pb else (-.8,0),head=(-.14 if pb else 0,0,.10*sin(t*4)*pb));pass
        a.idle(1.);b.idle(1.);a.mouth('open' if (pa and sin(t*9)>-.5) or t>4.64 else 'flat');b.mouth('open' if (pb and sin(t*9)>-.5) or 2.53<t<3.2 else 'flat');a.root.location.z=.05*abs(sin(t*6))*pa;b.root.location.z=.05*abs(sin(t*6))*pb
        k=pops(t,2.50,8);B1.location=(-.30,.75,2.30+.03*sin(t*4));B1.scale=(max(.0005,.78*k*(1 if t<3.3 else max(0,1-(t-3.3)/.15))),)*3;k=pops(t,4.60,8);B2.location=(.30,.75,2.30+.03*sin(t*4));B2.scale=(max(.0005,.78*k),)*3
        for i,n in enumerate(NT): v=(t*.55+i/14)%1;s_=-1 if pa else 1;n.location=(s_*.45+(.35+.5*v)*sin(i*2.4+t),1.35+.2*cos(i),1.5+1.5*v) if (pa or pb) else (0,0,-9);n.rotation_euler=(0,.3*sin(t*4+i),0)
        titles(H,t);z=sm(.9,1.1,t)*(1-sm(2.3,2.5,t));w=sm(3.2,3.35,t)*(1-sm(4.4,4.6,t));camh(mix(mix(mix((0,-3.3,1.9),(0,-2.75,1.62),ease(t/.9)),(-.25,-1.5,1.5),z),(.25,-1.5,1.5),w),mix(mix((0,1.,1.62),(-.50,1.,1.62),z),(.50,1.,1.62),w),29,t,.008+.05*(math.exp(-abs(t-2.5)*8)+math.exp(-abs(t-4.6)*8)))
    return u
def h_mar():
    """just get married already"""
    W_((.60,.42,.62),1.,(.95,.84,.82));clouds(18,8,6,(1,.94,.95));grass((.18,.42,.12));sun_l();a=pol((-.44,1.1,0),.3,'grin',.92);b=ita((.44,1.1,0),-.3,'grin',.92);w=mat('arw',(.95,.93,.90),.6);r=random.Random(5)
    for i in range(34): v=i/33;q=pi*v;x,z=-1.12*cos(q),1.55+1.10*sin(q);sph((x,1.9,z),(.13,.12,.13),mat('rs%d'%(i%3),((.85,.12,.25),(.96,.92,.90),(.95,.50,.60))[i%3],.7),None,seg=12)
    [(cap((d*1.12,1.9,0),(d*1.12,1.9,1.55),.05,w,None),[sph((d*1.12+r.uniform(-.06,.06),1.84,.2+.2*j),(.09,)*3,mat('rs%d'%(j%3),((.85,.12,.25),(.96,.92,.90),(.95,.50,.60))[j%3],.7),None,seg=10) for j in range(7)]) for d in(-1,1)]
    for c in(a,b): [cyl((d*.07,-.235,1.11),.055,.10,BLK(),c.body,(0,d*pi/2,0),r2=.02,v=12) for d in(-1,1)];sph((0,-.245,1.11),(.028,)*3,BLK(),c.body,seg=10)
    HT=[heart_(None,.001) for _ in range(9)];cf=conf(56,9);H=hud(('BRO...',.50,INK(),.06,.50),('JUST GET MARRIED',.215,RDK(),.56,1.50),('THEY DID.',.40,INK(),1.56,99),y=.94)
    def u(p,t):
        o=t>1.54;cf(t,t>.62)
        for c,d in((a,1),(b,-1)): inn=(1.35,-.15);dn=(.2,.08);(c.pose(la=dn if d>0 else inn,ra=inn if d>0 else dn,le=.2,re=.2,brow=.75,look=(d*.8,.0)) if not o else c.pose(la=(.2,.05),ra=(.2,.05),le=.1,re=.1,brow=.0,lid=.35,look=(0,0),head=(0,0,-d*.30)));c.idle(.6);c.mouth('grin' if not o else 'smirk');c.root.location.z=.05*abs(sin(t*9))*(not o)
        for i,h in enumerate(HT): v=(t*.7+i/9)%1;h.location=(.8*sin(i*2.4)*(.4+v),.8,1.9+1.1*v) if .5<t else (0,0,-9);h.scale=(.34*sin(pi*v)+.001,)*3
        titles(H,t);camh(mix(mix((1.1,-2.4,1.2),(0,-2.7,1.62),ease(t/.8)),(0,-1.75,1.62),sm(1.46,1.58,t)),(0,1.1,mix(1.60,1.66,sm(1.46,1.58,t))),29,t,.010*(not o)+.002)
    return u
def queen(loc,rz=0,mood='smirk',k=1.):
    """a generic renaissance queen: long dress, crown, pearls"""
    c=nat('qun',loc,rz,mood,k);nohair(c);H=c.head;h=mat('qhr',(.16,.065,.025),.6,noise=10);hair0(H,h);[sph((d*.33,.10,.16),(.13,.20,.34),h,H,seg=18) for d in(-1,1)];sph((0,.16,.25),(.37,.27,.40),h,H,seg=26);sph((0,.05,.50),(.375,.36,.19),h,H,seg=30);[sph((d*.20,-.20,.47),(.17,.12,.10),h,H,seg=18,rot=(0,d*.5,0)) for d in(-1,1)];g=mat('crg',(1,.62,.10),.25,.8);tor((0,.03,.66),.25,.035,g,H);[(cyl((.25*cos(q),.03+.25*sin(q),.75),.045,.17,g,H,r2=.008,v=10),sph((.25*cos(q),.03+.25*sin(q),.85),(.028,)*3,RED(),H,seg=8)) for q in[i*pi/4 for i in range(8)]];d=mat('qdr',(.34,.015,.06),.55,noise=8);lathe([(.56,.02),(.50,.22),(.38,.55),(.31,.82)],d,c.body,40,sy=.88);tor((0,0,.05),.555,.035,g,c.body);box((0,-.40,.40),(.12,.05,.55),g,c.body,bev=.02,rot=(-.28,0,0));[sph((.19*sin(q),-.245*cos(q)+.01,1.08),(.030,)*3,WHT(),c.body,seg=8) for q in[-1.1+.275*i for i in range(9)]];[sph((d_*.105,-.30,.49),(.05,.012,.012),BLK(),H,seg=8) for d_ in()];return c
def i_queen():
    W_((.05,.03,.07),.8,(.26,.16,.24));floor((.20,.16,.18),.35);box((0,3.6,2),(12,.1,8),mat('qwl',(.30,.05,.09),.9),None,bev=0);[cyl((x,3.1,2),.17,4.2,mat('qcl',(.62,.56,.48),.6),None) for x in(-2.1,-1.1,1.1,2.1)];box((0,1.2,.01),(1.3,5,.02),mat('cpt',(.50,.02,.04),.9),None,bev=0);[box((d*.62,1.2,.015),(.06,5,.025),G(),None,bev=0) for d in(-1,1)];[cyl((0,1.75,.06+.12*i),.95-.18*i,.12,mat('qst',(.55,.50,.46),.6),None,bev=.01,v=44) for i in range(2)];q=queen((0,1.75,.24),0,'smirk',.95);P_=[pol((d*1.0,.95,0),-d*.9,'grin',.74) for d in(-1,1)];light((-2.2,-2.8,3.4),(0,1.2,1.4),420,.6,(1,.88,.72));light((2.4,-2.4,2.6),(0,1.2,1.3),240,.6,(1,.78,.78));light((0,.6,4),(0,1.7,1.5),320,.4,(1,.92,.76));
    H=hud(('POLAND HAD AN...',.240,PLT(),.06,.74),('ITALIAN QUEEN!!',.255,Y_(2.4),.80,99),('BONA, FROM 1518',.14,WE(1.7),1.30,99,.69),y=.93)
    def u(p,t):
        q.pose(la=(.35,.28),ra=(2.5,-.30+.22*sin(t*11)),le=.3,re=.35,brow=.25,lid=.25,look=(0,0),head=(0,0,.06*sin(t*3)));q.idle(1.);q.mouth('smirk' if t<1.3 else 'grin')
        for c,i in zip(P_,(0,1)): w=.5+.5*sin(t*8+i*.3);c.pose(la=(2.4-1.2*w,.0),ra=(2.4-1.2*w,.0),le=.1,re=.1,brow=.6,lean=.15+.35*w);c.idle(1.);c.mouth('open')
        titles(H,t);camh(mix((.0,-1.4,.7),(0,-2.75,1.55),ease(t/1.1)),(0,1.5,mix(1.75,1.50,ease(t/1.1))),29,t,.008)
    return u
def veg(p=None,k=1.):
    """a bundle of soup vegetables: carrots, parsley root, leek, celery"""
    e=emp((0,0,0),p);e.scale=(k,)*3;c=mat('crt',(.95,.30,.03),.5,noise=6);w=mat('psr',(.88,.80,.62),.7,noise=8);g=mat('lfg',(.05,.32,.05),.6);lk=mat('lkw',(.85,.92,.70),.5)
    for x,m,a,y in((-.13,c,.16,-.06),(.02,c,.0,-.10),(.15,w,-.16,-.05)): q=emp((x,y,0),e,(0,a,0));cyl((0,0,-.22),.075,.50,m,q,(pi,0,0),r2=.012,v=18);sph((0,0,.03),(.075,.075,.04),m,q,seg=14);[cap((0,0,.04),(.10*cos(s),.05*sin(s),.34),.014,g,q) for s in(.3,1.7,2.9,4.4)];[sph((.10*cos(s),.05*sin(s),.35),(.06,.04,.06),g,q,seg=8) for s in(.3,1.7,2.9,4.4)]
    cyl((.27,.02,-.02),.055,.55,lk,e,(0,-.25,0));[cap((.20,.02,.22),(.16+.10*i,.04,.56),.030,g,e) for i in range(3)];sph((-.28,.03,-.10),(.13,.12,.13),mat('cel',(.78,.74,.55),.8,noise=14),e,seg=16);[cap((-.28,.03,0),(-.36+.08*i,.05,.40),.020,g,e) for i in range(3)];tor((0,-.02,-.02),.20,.018,mat('ppt',(.60,.42,.20),.8),e);return e
def i_veg():
    W_((.36,.56,.80),1.,(.90,.88,.84));clouds(18,8,6,(.97,.96,.95));box((0,8,-.06),(40,40,.1),mat('sqr',(.42,.37,.32),.9,noise=8),None,bev=0);light((-3.4,-4,5),(0,1,1.2),620,.6,(1,.93,.82));light((3,-3,3),(0,1,1.2),240,.8,(.75,.85,1));wd=mat('stw',(.36,.19,.08),.7,noise=8);box((0,.75,.40),(2.7,.75,.80),wd,None,bev=.03)
    VG=[]
    for i in range(7): v=veg(None,.55);v.location=(-1.05+.35*i,.55,.98);v.rotation_euler=(.9,.0,.25*sin(i*3));VG.append(v)
    a=pol((-.38,1.5,0),.15,'grin',.92);b=ita((.66,1.55,0),-.2,'flat',.90);V=veg(a.elb[0],.90);S=emp((0,.28,.45));box((0,0,0),(2.1,.05,.42),mat('sgn',(.95,.90,.76),.8),S,bev=.02);T1=text('SOUP VEGETABLES',(0,-.035,-.06),.20,INK(),S);T2=text('ITALIAN STUFF',(0,-.035,-.07),.24,RDK(),S)
    H=hud(('IN POLISH...',.31,INK(),.06,.74),('SOUP VEGETABLES',.235,INK(),.78,1.50),('ARE CALLED...',.28,INK(),1.55,2.16),('ITALIAN STUFF!!',.255,RDK(),2.21,3.34),('NO CAP!',.44,INK(),3.39,99),y=.94)
    def u(p,t):
        o=t>2.19;q=t-2.19;a.pose(la=(2.15,-.42+.10*sin(t*9)),le=.30,ra=(.5,.1) if not o else (1.5,-.35),re=.5 if not o else .3,brow=.4,look=(.6,.1));V.location=(0,-.05,-.29);V.rotation_euler=(2.5,0,0);a.idle(1.);a.mouth('open' if sin(t*15)>-.2 and t<3.9 else 'grin')
        b.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.3,look=(-.8,.2)) if not o else (b.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.98,look=(-.6,0)) if t<3.36 else yes(b));b.idle(1.);b.mouth('flat' if not o else 'open');b.root.location.z=.08*abs(sin(t*10))*o
        k=ease(q/.22);S.rotation_euler=(pi*2*k if 0<q<.3 else 0,0,0);hid(T1,t>2.28);hid(T2,t<=2.28);titles(H,t);z=sm(2.1,2.25,t)*(1-sm(3.1,3.3,t));camh(mix(mix((-1.1,-2.0,1.9),(0,-2.75,1.6),ease(t/1.1)),(0,-2.0,1.30),z),mix((0,1.1,1.42),(0,.9,1.16),z),29,t,.009+.08*math.exp(-abs(q)*7)*o)
    return u
# ================================================================ 1944 (quiet)
def hill_(crosses=False):
    """a dark hill with a plain ruined abbey on top"""
    g=mat('hl4',(.05,.065,.04),.95,noise=7);[sph((x,y,-1.6),(w,3.4,h),g,None,seg=36) for x,y,w,h in((-.2,13,4.6,5.6),(-6,16,6,4.3),(6.2,17,6,4.0))];s=mat('abb',(.36,.32,.28),.95,noise=14);r=random.Random(2)
    for i in range(9): h=r.uniform(.35,.95);box((-1.35+.30*i,12.4,4.02-.05*abs(i-4)+h/2-.25),(.31,.6,h+.5),s,None,bev=.01)
    [box((-1.05+.6*i,12.08,4.15),(.10,.05,.22),BLK(),None,bev=0) for i in range(4)]
def j_44():
    dusk_();lawn((.06,.085,.04));hill_();a=soldier((-.40,1.1,0),.12,'flat',0);b=soldier((.40,1.1,0),-.12,'flat',1);[c.root.__setattr__('scale',(.90,)*3) for c in(a,b)];[setattr(o.location,'z',o.location.z+.13) for c in(a,b) for o in c.head.children if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('helm')]
    for c,d in((a,-1),(b,1)): q=emp((d*.335,-.10,1.0),c.body);box((0,0,.03),(.03,.16,.06),mat('pw4',(.70,.70,.68),.8),q,bev=0);box((0,0,-.03),(.03,.16,.06),mat('pr4',(.50,.03,.04),.8),q,bev=0)
    light((0,-4,3),(0,1,1.2),260,2,(.90,.82,.80));H=hud(('BUT FOR REAL.',.27,WE(1.6),.07,.92),('1944',.52,WE(1.6),1.00,2.06),('POLISH SOLDIERS',.245,WE(1.6),2.14,2.90),('FOUGHT TO FREE ITALY',.190,WE(1.6),2.95,99),y=.90)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(la=(.15,.08),ra=(.15,.08),le=.15,re=.15,brow=.3,lid=.2,look=(0,.1));c.idle(t*.3);c.mouth('flat')
        titles(H,t);k=sm(0,4.1,t);camh(mix((.4,-2.9,1.4),(0,-2.2,1.5),k),mix((0,1.2,1.42),(0,1.1,1.46),k),29,t,.002)
    return u
def j_cas():
    """rows of plain stone crosses and poppies under the hill"""
    dusk_();lawn((.05,.075,.035));hill_();w=mat('mrb',(.72,.70,.66),.6);r=random.Random(9);rd=mat('pop',(.75,.03,.02),.6,emit=.10);st=mat('stm_',(.06,.16,.05),.9);A=[]
    for j in range(9):
        for i in range(-6,7):
            x,y=.80*i+.40*(j%2),1.7+1.0*j
            if abs(x)<1.1+.55*y: box((x,y,.26),(.09,.06,.52),w,None,bev=.01);box((x,y,.36),(.30,.055,.09),w,None,bev=.01);box((x,y-.02,.03),(.26,.20,.06),w,None,bev=.01)
    for i in range(54): y=.55+2.6*(i/54)**1.2;x=r.uniform(-1.0-.4*y,1.0+.4*y);q=r.uniform(.20,.38);e=emp((x,y,0));cap((0,0,0),(0,0,q),.008,st,e);[sph((.045*cos(a),.045*sin(a),q+.02),(.060,.060,.040),rd,e,seg=10) for a in(0,1.57,3.14,4.71)];sph((0,-.01,q+.045),(.020,.020,.016),BLK(),e,seg=8);A.append((e,r.random()*6))
    light((0,-4,3),(0,2,.5),420,2,(.88,.82,.84));H=hud(('MONTE CASSINO',.265,WE(1.6),.08,.88),('MORE THAN 900',.27,WE(1.6),.94,2.06),('NEVER CAME HOME',.235,WE(1.6),2.14,99),y=.88)
    def u(p,t): [setattr(e,'rotation_euler',(.05*sin(t*1.1+f),.07*sin(t*.9+f),0)) for e,f in A];titles(H,t);k=sm(0,3.2,t);camh(mix((.25,-2.3,1.5),(0,-1.5,1.25),k),mix((0,3.,1.3),(0,2.6,1.05),k),29,t,.002)
    return u
def k_fl(): mat('cs0',(.93,.92,.90),.7,emit=.07);mat('cs1',(.72,.04,.05),.7,emit=.07);return _sk.k_fl()
# ================================================================ the open last round
def pier_():
    e=dish((.90,.90,.95));m=mat('prg',(.93,.80,.55),.5,noise=6)
    for i,(x,y,z,a) in enumerate(((-.15,-.10,.09,.3),(.14,-.11,.09,-.4),(-.13,.13,.09,2.6),(.15,.12,.09,3.6),(0,0,.19,.9))): q=emp((x,y,z),e,(.35,0,a));sph((0,0,0),(.17,.11,.065),m,q,seg=24);[sph((.165*cos(s),-.105*abs(sin(s)),0),(.024,.024,.018),m,q,seg=8) for s in[pi*j/10 for j in range(11)]]
    r=random.Random(1);[sph((r.uniform(-.2,.2),r.uniform(-.2,.2),.20+.05*r.random()),(.022,.022,.012),mat('onn',(.55,.28,.06),.4),e,seg=8) for _ in range(16)];return e
def l_last():
    wall2((.34,.04,.06),(.02,.24,.09),'p');a=pol((-.62,1.1,0),.2,'grin',.92);b=ita((.62,1.1,0),-.2,'grin',.92);Z=pizza(None,.52);P_=pier_();SM=smoke(12,(.95,.95,.95),.10);S_=[star((0,0,-9),.05,mat('fxs',(1,.85,.25),.4,emit=4),None) for _ in range(12)];H=hud(('THE LAST ROUND!',.265,Y_(2.3),.05,1.20),('PIZZA?!',.50,ITT(),1.26,2.06),('OR PIEROGI?!',.315,PLT(),2.14,99),y=.92)
    def u(p,t):
        i1=t>1.24;i2=t>2.12
        for c,d,on,F,x in((b,-1,i1,Z,.42),(a,1,i2,P_,-.42)):
            now=on and (d>0 or not i2);A_r=(1.35,.05);c.pose(la=A_r,ra=A_r,le=.55,re=.55,brow=.5 if now else -.4,look=(d*.6,0 if not now else -.4)) if on else fists(c,t,0,d);c.idle(1.);c.root.location.z=.08*abs(sin(t*10))*now;c.mouth('open' if now else 'smirk');q=t-(1.24 if d<0 else 2.12);F.location=(-d*.52,.50,mix(2.8,1.12,ease(q/.16))+.08*abs(sin(t*10))*now) if q>-.05 else (0,0,-9);F.rotation_euler=(.75,0,.3*sin(t*3));F.scale=((.56 if d<0 else .95)*(1+.06*sin(t*10)*now),)*3
        for i,s in enumerate(S_): q=t-(1.24 if t<2.12 else 2.12);w=i*pi/6;cx=.52 if t<2.12 else -.52;s.location=(cx+(.3+1.1*q)*cos(w),.45,1.15+(.3+1.1*q)*sin(w)) if 0<q<.5 else (0,0,-9);s.rotation_euler=(0,t*5+i,0)
        for i,f in enumerate(SM): v=(t*.9+i/12)%1;f.location=((.52 if i%2 else -.52)+.16*sin(i*2+t),.55,1.42+.25*v) if (i1 if i%2 else i2) else (0,0,-9);f.scale=(.022+.022*v,)*3
        titles(H,t);camh(mix((1.2,-2.0,1.2),(0,-2.75,1.58),ease(t/1.1)),(0,1.0,1.48),29,t,.009+.08*(math.exp(-abs(t-1.24)*8)+math.exp(-abs(t-2.12)*8)))
    return u
def m_end(): return D.end(-1,.06,.78,1.34)
CUTS=[(0,a_ket,'cut'),(4.44,a_cop,'cut'),(6.56,b_who,'whip'),(8.78,c_sold,'whip'),(15.41,d_tank,'whip'),(21.27,e_cook,'cut'),(23.16,f_duck,'whip'),(27.81,f_car,'cut'),(30.94,g_din,'whip'),(33.80,g_four,'cut'),(37.42,g_full,'cut'),(38.82,h_anth,'whip'),(44.25,h_mar,'cut'),(46.21,i_queen,'whip'),(48.29,i_veg,'cut'),(52.16,j_44,'black'),(56.25,j_cas,'cut'),(59.47,k_fl,'cut'),(60.81,l_last,'whip'),(63.56,m_end,'whip')]
END=66.8
