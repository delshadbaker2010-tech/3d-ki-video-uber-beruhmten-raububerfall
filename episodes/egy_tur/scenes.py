"""Egypt vs. Turkey, a friendly debate on the 3D flag map: the Ottoman fleet that changed sides in 1839, soldiers, jets (a draw), submarines, the two sea gates Suez and Bosphorus, NATO and the Arab League, the exercise 'Friendship Sea' 2026 and the battle of Kadesh with two winners and a peace treaty."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
warship=_load('duel','duel.py').warship
NAT.update(egy=('wrk',3),pha=('yhy',3),hit=('rwr',0),sul=('rrr',0))
EGT=lambda:mat('egt',(1,.76,.22),.4,emit=2.2);TRT_=lambda:mat('trt2',(1,.22,.20),.4,emit=2.3);SND=lambda:mat('esn',(.72,.50,.24),.95,noise=8)
def nohair(c):
    for o in list(c.head.children_recursive):
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('nh') and o.data.materials[0].name[2:3].isdigit(): bpy.data.objects.remove(o)
def tk_(loc,rz=0,mood='smirk',k=1.): return tur(loc,rz,mood,k)
def egy(loc,rz=0,mood='smirk',k=1.):
    """Egypt: white, red and black jumper, sand-coloured field cap with a golden badge"""
    c=nat('egy',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('egh',(.014,.010,.008),.5));m=mat('egc',(.62,.46,.24),.85,noise=16);cyl((0,.03,.62),.385,.24,m,H,r2=.40,bev=.05);sph((0,-.36,.53),(.30,.17,.03),m,H,seg=24);star((0,-.395,.65),.06,G(),H);tor((0,.03,.53),.385,.028,mat('ecb',(.20,.12,.04),.7),H);return c
def pharaoh(loc,rz=0,mood='smirk',k=1.):
    c=nat('pha',loc,rz,mood,k);nohair(c);H=c.head;g=mat('phg',(1,.62,.08),.3,.45);b=mat('phb',(.02,.10,.50),.5)
    for i in range(7): z=.70-.10*i;w=.36+.035*min(i,3)+.02*max(0,i-3);[sph((d*w,.06,z-.02),(.10,.20,.062),b if i%2 else g,H,seg=14) for d in(-1,1)];sph((0,.16,z),(w*.98,.28,.062),b if i%2 else g,H,seg=18)
    sph((0,.05,.58),(.40,.37,.24),g,H,seg=26);tor((0,.0,.52),.385,.035,b,H);tube([(0,-.38,.55),(0,-.44,.66),(0,-.38,.74)],.03,g,H);sph((0,-.40,.76),(.045,.06,.04),g,H,seg=10);cyl((0,-.33,-.20),.04,.17,b,H,r2=.055,bev=.01);tor((0,0,1.17),.20,.06,g,c.body);return c
def sultan(loc,rz=0,mood='smirk',k=1.):
    c=nat('sul',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('trh',(.025,.012,.007),.5));w=mat('tbn',(.93,.91,.86),.9,noise=10);[tor((0,.03,.56+.10*i),.36-.035*i,.105,w,H,rot=(.10*(-1)**i,.10*(-1)**i,0)) for i in range(4)];sph((0,.03,.80),(.26,.26,.20),mat('tbr',(.60,.02,.04),.6),H);sph((0,-.42,.66),(.06,.04,.07),RED(),H,seg=12);tube([(0,-.43,.70),(0,-.44,.90),(.04,-.40,1.04)],.022,G(),H);moustache(H,mat('trh',(.025,.012,.007),.5));return c
def hittite(loc,rz=0,mood='smirk',k=1.):
    c=nat('hit',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('hih',(.03,.015,.008),.6));m=mat('hic',(.62,.34,.10),.35,.6);cyl((0,.04,.78),.37,.58,m,H,r2=.06,bev=.02);tor((0,.03,.51),.375,.04,m,H);[sph((.14*sin(i*1.26),-.30+.02*abs(i-2)-.02,-.06-.0*i),(.07,.05,.11),mat('hih',(.03,.015,.008),.6),H,seg=10) for i in(-1,0,1)];return c
A_=dict(n='Egypt',t='EGYPT',h=.52,flag=('eg',{}),f=egy,at=(32.0,28.6),view=(30.5,29.0,6.2,.76,.05),num=(25.3,33.6),col=EGT,pc='y',tk=(.40,.32,.16),k=.84,win=3.4)
B_=dict(n='Turkey',t='TURKEY',h=.48,flag=('tr',{}),f=tk_,at=(39.0,39.3),view=(35.2,39.4,6.4,.76,-.05),num=(33.0,33.6),col=TRT_,pc='r',tk=(.33,.28,.14),k=.84,win=3.4)
D=Duel(A_,B_,(4,62,8,56),.40,33.,((41.5,40.7,.20),(43.6,42.6,.24),(45.5,42.4,.22)))
# ================================================================ props
def pyra(x,y,k): o=cyl((x,y,k*.5-.02),k*.95,k,mat('pyr',(.74,.55,.28),.95,noise=14),None,(0,0,.785),v=4,r2=.01);return o
def sailship(p=None,k=1.):
    """wooden sailing warship, bow toward -y; returns root and the two flags"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('swd',(.26,.12,.05),.8,noise=14);y=mat('swy',(.70,.48,.16),.7);s=mat('ssl',(.93,.88,.76),.9,noise=8);o=lathe([(.01,-1.5),(.24,-1.2),(.40,-.6),(.42,.3),(.36,1.0),(.28,1.25),(.01,1.27)],w,e,26);o.rotation_euler=(-pi/2,0,0);o.scale=(1,.95,1);o.location=(0,0,.22);box((0,.1,.50),(.72,1.9,.06),y,e,bev=.02);box((0,.95,.66),(.62,.45,.32),w,e,bev=.03);[sph((d*.40,-.5+.3*i,.34),(.04,.05,.05),BLK(),e,seg=8) for d in(-1,1) for i in range(5)];cap((0,-1.35,.5),(0,-2.0,.85),.03,w,e);F=[]
    for yy,h in((-.55,1.9),(.25,2.25)):
        cap((0,yy,.5),(0,yy,h+.25),.035,w,e)
        for z,wd in((.50+h*.28,.62),(.50+h*.62,.48)): sph((0,yy-.10,z),(wd,.13,.27),s,e,seg=22);cap((-wd,yy,z+.27),(wd,yy,z+.27),.022,w,e)
    for m in(RED(),G()): q=emp((0,.25,2.52),e);box((.22,0,0),(.44,.02,.26),m,q,bev=0);F.append(q)
    return e,F
def padlock(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,0),(.56,.22,.44),G(),e,bev=.06);s=emp((0,0,.22),e);tube([(-.17,0,-.06),(-.17,0,.16),(-.10,0,.27),(0,0,.31),(.10,0,.27),(.17,0,.16),(.17,0,-.06)],.045,STEEL(),s);cyl((0,-.12,.03),.055,.03,BLK(),e,(pi/2,0,0));box((0,-.12,-.06),(.04,.03,.12),BLK(),e,bev=0);return e,s
def bigship(k=1.):
    """huge container ship, bow toward -x, no name and no brand"""
    e=emp((0,0,0));e.scale=(k,)*3;g=mat('bsg',(.05,.20,.14),.5);box((.1,0,.34),(4.2,.72,.60),g,e,bev=.10);sph((-2.0,0,.36),(.45,.30,.29),g,e);box((.1,0,.06),(4.2,.73,.12),mat('bsr',(.45,.05,.04),.6),e,bev=0);C=[mat('bc%d'%i,c,.6) for i,c in enumerate(((.75,.10,.06),(.06,.30,.62),(.90,.55,.06),(.16,.50,.22),(.80,.78,.74)))];r=random.Random(6)
    for i in range(9):
        for j in(-1,0,1):
            for z in range(r.choice((3,4,4))): box((-1.55+.37*i,j*.235,.75+.19*z),(.35,.215,.175),r.choice(C),e,bev=.01)
    box((1.95,0,1.15),(.28,.66,1.1),WHT(),e,bev=.03);box((1.80,0,1.55),(.02,.6,.13),BLK(),e,bev=0);return e
def digger(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;y=mat('dgy',(1,.62,.03),.45);b=BLK();[box((d*.22,0,.09),(.14,.62,.18),b,e,bev=.06) for d in(-1,1)];box((0,.05,.32),(.42,.50,.24),y,e,bev=.04);box((-.08,-.02,.56),(.24,.28,.28),mat('dgg',(.25,.45,.55),.1),e,bev=.03);a=emp((.12,-.15,.38),e);cap((0,0,0),(0,-.40,.38),.045,y,a);f=emp((0,-.40,.38),a);cap((0,0,0),(0,-.34,-.30),.035,y,f);sph((0,-.34,-.36),(.10,.09,.08),b,f,seg=12);return e,a,f
# ================================================================ HOOK: 1839
def egcoast(sea=True):
    W_((.30,.50,.82),1.,(.98,.82,.58));clouds(18,10,5,(.98,.94,.86))
def a_fleet():
    egcoast();s=Sea(cy=15.3,w=46,d=30,amp=.05);box((0,-1.9,-.03),(20,4.6,.14),SND(),None,bev=0);S=[]
    for x,y,k in((0,4.0,.82),(-2.4,6.2,.80),(2.5,6.6,.80),(-4.8,9.,.8),(0.2,9.6,.8),(5,9.8,.8)): e,F=sailship(None,k);hid(F[1],True);S.append((e,F,x,y))
    c=egy((-.05,.05,.04),0,'flat',.92);dr=sweat(c);light((-4,-4,6),(0,1,1),900,.9,(1,.90,.70));light((3.5,-3,3),(0,1,1),300,.9,(.75,.85,1));H=hud(('1839',.62,BLK(),.16,1.14),('A WHOLE NAVY...',.32,BLK(),1.20,2.55),('TO FIGHT?!',.46,RDK(),3.10,99),y=1.05)
    def u(p,t):
        s.set(t);k=ease(t/3.4)
        for i,(e,F,x,y) in enumerate(S): e.location=(x,y+5.5*(1-k),-.02+.05*sin(t*2+i));e.rotation_euler=(.03*sin(t*1.7+i),.05*sin(t*1.5+i*2),0)
        o=t>2.9;c.root.rotation_euler=(0,0,pi*(1-sm(2.55,2.8,t))*.92);c.pose(la=(.4,.1) if not o else (1.2,-.42),ra=(2.0,-.45) if not o else (1.2,-.42),le=.4 if not o else 1.6,re=1.6,brow=.9);c.root.location.x=-.05+.02*sin(t*40)*o;c.idle(1.);c.mouth('flat');drip(dr,t-2.8);titles(H,t);camh(mix(mix((.9,-3.2,2.0),(.1,-3.3,2.1),ease(t/2.6)),(0,-2.3,1.85),sm(2.6,2.95,t)),(0,.4,mix(1.62,1.72,sm(2.6,2.95,t))),28,t,.007)
    return u
def a_team():
    egcoast();s=Sea(cy=14,w=46,d=34,amp=.05);e,F=sailship(None,1.25);e.location=(0,3.0,0);S2=[]
    for x in(-2.9,2.9): q,f=sailship(None,.9);q.location=(x,6.2,0);S2.append((q,f))
    box((0,-.6,.28),(3.6,3.2,.16),mat('dck',(.42,.24,.10),.8,noise=10),None,bev=.02);P=[tk_((x,y,.36),0,'flat',k) for x,y,k in((0,.25,.88),(-.78,.72,.80),(.78,.72,.80))];SC=[]
    for c in P: q=emp((0,0,1.14),c.body);tor((0,0,0),.20,.07,G(),q);box((.12,-.24,-.24),(.13,.04,.42),G(),q,bev=.02,rot=(.1,0,.1));SC.append(q)
    C=Conf(70,4,1.);light((-3,-4,5),(0,.6,1.3),620,.7,(1,.90,.72));light((3,-3,3),(0,.6,1.3),240,.8,(.75,.85,1));H=hud(('NO!!',.72,RDK(),.02,.50),('SWITCH TEAMS!!',.34,BLK(),.54,99),y=1.08)
    def u(p,t):
        s.set(t);o=t>.60
        for f in [F]+[g for _,g in S2]: hid(f[0],o);hid(f[1],not o);[setattr(q,'scale',(1,1,1+.25*sin(t*14))) for q in f]
        for i,(c,q) in enumerate(zip(P,SC)): hid(q,not o);q.scale=(pops(t,.60+.06*i,9),)*3;(cross_(c,brow=-.5) if not o else c.pose(la=(2.5,.3+.3*sin(t*12+i)),ra=(2.5,.3-.3*sin(t*12+i)),le=.2,re=.2,brow=.5));c.root.location.z=.36+.10*abs(sin(t*10+i))*o;c.idle(1.);c.mouth('flat' if not o else 'open')
        C(t,.62) if o else C(0,9);titles(H,t);camh(mix((0,-2.0,1.9),(0,-2.9,1.85),sm(.45,.8,t)),(0,.5,1.75),28,t,.010+.05*math.exp(-abs(t-.64)*8))
    return u
def a_what():
    W_((.45,.06,.05),1.);c=sultan((0,.5,0),0,'flat',1.0);light((-2,-3,3.5),(0,.5,1.6),420,.5,(1,.9,.8));light((2,-2,2),(0,.5,1.6),200,.6,(.7,.8,1));H=hud(('BRO, WHAT?!',.42,WE(2.),.10,99),y=1.05)
    def u(p,t): k=sm(.28,.42,t);c.pose(la=(.4+1.0*k,.1-.45*k),ra=(.4+1.0*k,.1-.45*k),le=.3+1.3*k,re=.3+1.3*k,brow=.2+.9*k,look=(.2*sin(t*20)*(1-k),0));c.root.rotation_euler=(0,.08*sin(t*18)*k,0);c.idle(1.);c.mouth('flat' if t<.25 else 'open');titles(H,t);camh(mix((0,-2.6,1.75),(0,-1.5,1.85),sm(.25,.45,t)),(0,.5,1.82),29,t,.010+.05*math.exp(-abs(t-.35)*8))
    return u
def b_vs(): return D.vs(.05,.75,.52)
def b_who(): return D.who()
def b_phar():
    egcoast();box((0,10,-.05),(50,40,.1),SND(),None,bev=0);pyra(-2.6,9,3.2);pyra(1.9,12,4.2);a=egy((-.52,.7,0),.2,'grin',.94);b=tk_((.52,.7,0),-.2,'grin',.94);[setattr(c,'gl',shades(c.head,True)) for c in(a,b)];x=pharaoh((-.54,.7,0),.5,'flat',.94);y=sultan((.54,.7,0),-.5,'flat',.94);PF=smoke(14,(.95,.88,.70),.6);light((-3,-4,5),(0,.7,1.3),640,.7,(1,.90,.70));light((3,-3,3),(0,.7,1.3),240,.8,(.75,.85,1));H=hud(('JUST A SCENARIO',.29,BLK(),.05,.78),("THEY'RE CHILL",.35,BLK(),.84,1.50),('PHARAOHS',.45,mat('ph_',(.55,.25,.0),.5,emit=.5),1.84,2.40),('VS. SULTANS!!',.38,RDK(),2.46,99),y=1.02)
    def u(p,t):
        o=t>1.62
        for c in(a,b): hid(c.root,o)
        for c in(x,y): hid(c.root,not o)
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(1.25+.12*sin(t*13),-.10),('la' if d>0 else 'ra'):(.4,.1)},le=.3,re=.9,brow=.3);c.idle(1.);c.mouth('grin')
        for c,d,w in((x,1,1.84),(y,-1,2.46)): cross_(c,brow=-.7,look=(d*.8,0));c.root.location.z=.16*math.exp(-abs(t-w-.1)*9);c.root.location.x=-d*mix(.60,.42,sm(1.9,3.2,t));c.idle(1.);c.mouth('open' if w<t<w+.45 else 'flat')
        for i,q in enumerate(PF): f=(t-1.55)/.6;g=0<f<1;q.location=((-.5 if i%2 else .5)+.5*sin(i*2.4)*f,.35,.9+.6*cos(i*1.7)*(.3+f)) if g else (0,0,-9);q.scale=(.30*sin(pi*min(max(f,0),1))+.001,)*3
        titles(H,t);camh(mix(mix((-1.1,-2.3,1.1),(0,-2.9,1.55),ease(t/1.3)),(0,-2.35,1.72),sm(1.7,2.1,t)),(0,.7,mix(1.5,1.78,ease(t/1.2))),27,t,.008+.04*math.exp(-abs(t-1.68)*8))
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.10),[dict(i=1,t=0,tt=[('TURKEY',.48,TRT_(),1.18,2.96)],kind='pawn',n=22,d=.50,ps=.72,ts=1.2,dt=.05,vals=['100,000','200,000','350,000+'],tv=2.10,ns=.46,ne=3.1),dict(i=0,t=3.05,tt=[('EGYPT',.52,EGT(),3.08,5.02)],kind='pawn',n=28,d=.46,ps=.72,ts=3.2,dt=.05,vals=['200,000','300,000','440,000'],tv=4.28,ns=.34,ne=5.2)],(5.12,'1 : 0 EGYPT!',.38,0))
def d_sky(): return D.count(('ROUND 2: THE SKY',.26,Y_(2.3),.05,1.74),[dict(i=0,t=0,tt=[('EGYPT',.52,EGT(),1.84,3.82)],kind='jet',n=12,ts=2.0,dt=.09,k=1.0,org=(22.5,30.5,4,5.0,3.6),vals=['50','100','200'],tv=2.95,ns=.46,ne=4.0),dict(i=1,t=3.95,tt=[('TURKEY?',.46,TRT_(),3.98,4.66),('ALSO 200!!',.40,WE(2.),4.74,99)],kind='jet',n=12,ts=4.1,dt=.08,k=1.0,org=(27.0,40.6,4,5.0,2.8),vals=['50','100','200'],tv=5.40,ns=.62)])
def d_point():
    W_((.26,.42,.72),1.,(.80,.86,.92));box((0,6,-.05),(40,30,.1),mat('rwy',(.20,.21,.23),.95),None,bev=0);[box((x,4,.01),(.10,9,.012),WE(.6),None,bev=0) for x in(-1.0,1.0)];J=[]
    for x in(-1.05,1.05): e=emp((x,3.0,2.15));jet(e,.82);J.append(e)
    a=egy((-.56,.7,0),.55,'flat',.96);b=tk_((.56,.7,0),-.55,'flat',.96);light((-3,-4,5),(0,.7,1.3),600,.7,(1,.92,.76));light((3,-3,3),(0,.7,1.3),260,.8,(.75,.85,1));H=hud(('AWKWARD...',.40,BLK(),.04,.56),('A DRAW!!',.52,RDK(),.62,99),y=1.04)
    def u(p,t):
        for c,d in((a,1),(b,-1)): w=.05*sin(t*17)*(t<.5);c.pose(**{('ra' if d>0 else 'la'):(1.55+w,-.06),('la' if d>0 else 'ra'):(.5,.15)},le=.3 if d>0 else .05,re=.05 if d>0 else .3,brow=.7,look=(d*.9,0));c.idle(1.);c.mouth('flat' if t<.62 else 'open')
        titles(H,t);camh(mix((0,-2.3,1.6),(0,-2.9,1.6),ease(t/.5)),(0,.7,1.60),27,t,.007)
    return u
def e_sub(): return D.count(('ROUND 3: SUBMARINES',.22,Y_(2.3),.05,1.50),[dict(i=0,t=0,tt=[('EGYPT: 8',.40,EGT(),1.62,2.36)],kind='sub',n=8,ts=1.3,dt=.10,k=1.25,org=(21.5,35.2,4,4.0,1.9)),dict(i=1,t=2.44,tt=[('TURKEY?',.46,TRT_(),2.46,2.94),('12 OR MORE!!',.34,WE(2.),3.00,4.20)],kind='sub',n=12,ts=2.6,dt=.05,k=1.25,org=(26.2,45.4,6,2.5,1.5))],(4.28,'1 : 1',.72,1))
# ================================================================ STRATEGY: two gates of the sea
def g_suez():
    return _gate2((('THE STRATEGY',.31,Y_(2.3),.08,.98),('EGYPT CLOSES...',.31,EGT(),1.04,1.96),('THE SUEZ CANAL!!',.27,RG(),2.02,99)),(32.5,30.6),.95,2.06,0,(32,33,10.2,.84),(32.3,30.6,3.9,.66))
def _gate2(title,at_,ts,tc,who,a,b):
    M=D.map();F=D.figs(M);p=M.P(*at_,M.top);F[0].root.location.x-=1.55*(who==0);L,s=padlock(None,.72);rg=emp(p);tor((0,0,.06),.30,.035,RG(),rg);H=hud(*title);v0=(M.P(a[0],a[1],.2),a[2],a[3],0);v1=(M.P(b[0],b[1],.55),b[2],b[3],.05)
    def u(p_,t):
        z=sm(ts,ts+.7,t);f=min(1,max(0,(t-tc)/.16));L.location=p+Vector((0,-.05,mix(3.2,.42,f*f)+.05*abs(sin(t*9))*(f>=1)));hid(L,t<tc-.02);hid(F[1-who].root,z>.5);L.rotation_euler=(-.2,0,.25*sin(t*14)*math.exp(-max(0,t-tc)*3));rg.scale=(pops(t,max(.05,ts+.2))*(1+.18*sin(t*10)),)*3
        for i,c in enumerate(F): (yes(c) if i==who and t>tc else fists(c,t,i,1-2*i));c.idle(1.);c.mouth('open' if i==who and t>tc else 'flat')
        titles(H,t);look(v0[0].lerp(v1[0],z),mix(v0[1]*(1.2-.2*ease(t/.9)),v1[1],z),mix(v0[2],v1[2],z),.05*z,t=t,amt=.008+.07*math.exp(-abs(t-tc-.16)*9))
    return u
def g_stuck():
    egcoast();s=Sea(cy=6,w=5.4,d=40,amp=.02);[box((d*12.3,8,.02),(20,50,.5),SND(),None,bev=.05) for d in(-1,1)];B=bigship(1.12);B.location=(0,2.9,-.05);B.rotation_euler=(0,0,.26);g,ar,fo=digger(None,.85);g.location=(-2.72,1.25,.27);g.rotation_euler=(0,0,2.9);W=[bigship(.42) for _ in range(5)];E_=[text('!',(0,0,0),.42,RDK(),None,ext=.03) for _ in range(5)];light((-5,-5,8),(0,2,1),1300,1.,(1,.90,.70));light((4,-4,4),(0,2,1),400,1.,(.75,.85,1));H=hud(('THAT STUCK SHIP?',.28,BLK(),.05,1.14),('EVERYONE PANICKED!!',.235,RDK(),1.20,99),y=.98)
    def u(p,t):
        s.set(t);o=t>1.18;B.rotation_euler=(.012*sin(t*9),0,.26+.012*sin(t*11));ar.rotation_euler=(.35+.35*sin(t*7),0,0);fo.rotation_euler=(.4*sin(t*7+1),0,0)
        for i,(w,q) in enumerate(zip(W,E_)): x=(-1.5+1.5*(i%3))*.9;y=7.2+2.6*(i//3)+.5*(i%3);w.location=(x,y+3*(1-ease((t-.1*i)/1.2)),-.02);w.rotation_euler=(0,0,pi/2+.06*sin(t*6+i)*o);q.location=(x,y-.9,1.55+.12*abs(sin(t*9+i)));q.scale=(pops(t,1.25+.07*i,9),)*3
        titles(H,t);k=sm(1.0,1.3,t);camh(mix(mix((-1.3,-2.6,1.5),(-1.3,-3.2,1.9),ease(t/1.1)),(0,-5.2,4.2),k),mix(mix((-1.9,2.0,1.0),(-1.5,2.3,1.25),ease(t/1.1)),(0,3.4,1.45),k),30,t,.008+.04*math.exp(-abs(t-1.24)*8))
    return u
def g_bos(): return _gate2((('SO TURKEY CLOSES...',.24,TRT_(),.05,1.22),('THE BOSPHORUS!!',.28,RG(),1.28,99)),(29.1,41.1),.25,1.34,1,(33,38,7.2,.80),(29.9,40.9,3.9,.66))
def g_pack():
    room((.30,.20,.12));c=nat('can',(0,.9,0),0,'flat',.96) if 0 else None;f=nat('ken',(0,.85,0),0,'flat',.96);so=mat('sof',(.10,.30,.34),.9);box((0,1.35,.36),(2.0,.9,.44),so,None,bev=.10);box((0,1.80,.90),(2.0,.25,.95),so,None,bev=.10);ph=emp((.42,.28,1.50));box((0,0,0),(.52,.05,.92),BLK(),ph,bev=.05);box((0,-.03,0),(.46,.01,.84),WHT(),ph,bev=0);text('YOUR ORDER',(0,-.045,.28),.062,BLK(),ph,ext=.002);N=[text(x,(0,-.045,.02),.15,RDK(),ph,ext=.002) for x in('1 DAY','9 DAYS','99 DAYS','LATE!!')];box((0,-.04,-.24),(.36,.01,.05),mat('lgr',(.75,.75,.75),.6),ph,bev=0);br=box((-.14,-.046,-.24),(.08,.01,.05),RDK(),ph,bev=0);w=[box((0,0,-9),(.03,.03,.03),WHT(),None) for _ in(0,)];key3((0,.85,1.5),1.2);H=hud(('NO PACKAGES!!',.33,RG(),.32,99),y=1.02)
    def u(p,t):
        f.pose(la=(.4,.12),ra=(1.1,-.25),le=mix(.4,1.5,sm(.4,.7,t)),re=mix(.4,1.5,sm(.4,.7,t)),brow=.9*sm(.4,.7,t),look=(.5,-.15),lean=0);f.root.location.x=-.38;f.root.rotation_euler=(0,0,.15);f.idle(1.);f.mouth('flat' if t<.5 else 'open');j=min(3,int(max(0,t-.15)/.24))
        for i,q in enumerate(N): hid(q,i!=j)
        ph.rotation_euler=(0,.04*sin(t*30)*(j==3),-.10);titles(H,t);camh(mix((.35,-1.7,1.55),(0,-2.5,1.62),ease(t/1.)),(.02,.7,1.58),27,t,.008)
    return u
# ================================================================ PARTNERS
def h_call():
    M=D.map();F=D.figs(M);[handset(c) for c in F];R=[]
    for who,(lo,la),n,c,t0 in((1,(35.5,39.0),31,'b',1.42),(0,(30.0,27.2),21,'g',3.05)):
        o=M.P(lo,la,M.top)
        for i in range(n): a=2*pi*i/n*(1 if n<25 else 1);r=.80+.26*(i%2);v=o+Vector((r*1.35*cos(a),r*.72*sin(a),0));R.append((pawn(c,v,.44),v,t0+.016*i))
    H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.62),('TURKEY CALLS...',.29,TRT_(),.66,1.36),('NATO!!',.60,WE(2.),1.42,1.90),('EGYPT CALLS...',.30,EGT(),1.94,2.70),('THE ARAB LEAGUE!!',.25,WE(2.),2.76,99));v0=(M.P(35.5,39.4,.8),5.0,.62,.0);v1=(M.P(30.0,28.0,.8),5.0,.62,.0)
    def u(p,t):
        for i,c in enumerate(F): on=(t<1.9)==(i==1);c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.6,brow=.3);c.idle(1.);c.mouth('open' if on and sin(t*15)>-.2 else 'flat')
        for q,v,d in R: f=min(1,max(0,(t-d)/.16));q.location=v+Vector((0,0,2.4*(1-f*f)+.05*abs(sin(t*9+v[0]*5))*(f>=1)));hid(q,t<d)
        titles(H,t);v=(v0[0],v0[1]*(1.3-.3*ease(t/.8)),v0[2],v0[3])
        if t>1.82: v=fly(v0,v1,(t-1.82)/.38,2.)
        look(*v,t=t,amt=.007+.05*math.exp(-abs(t-1.60)*8)+.05*math.exp(-abs(t-3.2)*8))
    return u
def h_sea():
    egcoast();s=Sea(cy=8,w=44,d=46,amp=.09);S=[]
    for d,f in((-1,egy),(1,tk_)): e=emp((d*1.05,1.9,0));warship(e,1.0,(.40,.44,.48));c=f((0,-1.0,.40),0,'grin',.66);c.root.parent=e;c.gl=shades(c.head,True);S.append((e,c,d))
    B=emp((0,.9,2.22));box((0,0,0),(2.35,.04,.42),WHT(),B,bev=.02);text('FRIENDSHIP SEA',(0,-.04,0),.215,RDK(),B,ext=.006);HT=[];[HT.append(emp((0,0,-9))) for _ in range(9)];[heart_(q,.20) for q in HT];C=Conf(60,5,1.);light((-4,-4,6),(0,1,1),820,.9,(1,.90,.72));light((3,-3,3),(0,1,1),300,.9,(.75,.85,1));H=hud(('BUT IN 2026...',.33,BLK(),.05,1.30),('THEY TRAINED TOGETHER',.20,BLK(),1.36,2.18),('THE NAME?',.38,BLK(),2.24,2.62),("FRIENDSHIP SEA!",.28,RDK(),2.68,3.66),("I CAN'T!!",.52,RDK(),3.72,99),y=1.04)
    def u(p,t):
        s.set(t);o=t>2.66
        for e,c,d in S: e.location=(d*mix(1.9,.78,ease(t/2.0)),1.9,s.h(d,1.9,t)+.02);e.rotation_euler=(.03*sin(t*2+d),.04*sin(t*1.7),0);c.pose(**{('ra' if d<0 else 'la'):(2.35,-.30+.1*sin(t*9)) if o else (.9,-.2),('la' if d<0 else 'ra'):(2.3,.5+.3*sin(t*11)) if o else (2.2,-.42)},le=.2,re=.2,brow=.3);c.idle(1.);c.mouth('open' if o else 'grin')
        B.scale=(pops(t,2.68,8),)*3;B.rotation_euler=(0,.03*sin(t*4),0)
        for i,q in enumerate(HT): f=(t*.7+i/9)%1;q.location=(1.3*sin(i*2.4),.6,1.0+1.5*f) if o else (0,0,-9);q.scale=(.9*sin(pi*f)+.001,)*3
        C(t,2.7) if o else C(0,9);titles(H,t);camh(mix(mix((-1.6,-3.2,1.1),(0,-3.9,1.8),ease(t/2.2)),(0,-3.1,1.9),sm(2.5,2.75,t)),(0,1.,1.55),29,t,.009+.05*math.exp(-abs(t-2.72)*8))
    return u
# ================================================================ PLOT TWIST: Kadesh
def i_kad():
    W_((.50,.34,.22),1.,(.98,.72,.40));clouds(14,10,4,(.98,.78,.55));box((0,10,-.05),(50,40,.1),SND(),None,bev=0);pyra(-3.0,11,3.0);[sph((2.6+1.5*i,12,-.1),(1.9,1.2,1.7-.4*i),mat('mnt',(.42,.28,.18),.95,noise=6),None) for i in(0,1)];a=pharaoh((-.72,1.0,0),.35,'flat',.96);b=hittite((.72,1.0,0),-.35,'flat',.96);P=[];T_=[]
    for d,m in((-1,mat('pdb',(.05,.16,.50),.6)),(1,mat('pdr',(.55,.08,.05),.6))): e=emp((d*.72,1.0,-.6));box((0,0,.20),(.95,.85,.40),WHT(),e,bev=.03);text('1',(0,-.44,.20),.28,m,e,ext=.01);P.append(e)
    for c in(a,b): q=emp((0,0,-.45),c.arm[0]);lathe([(.10,0),(.03,.05),(.03,.14),(.15,.26),(.18,.42)],G(),q,22);q.rotation_euler=(pi,0,0);T_.append(q)
    DU=smoke(22,(.85,.66,.40),.6);C=Conf(70,3,.9);light((-3,-4,5),(0,1,1.4),700,.7,(1,.84,.58));light((3,-3,3),(0,1,1.4),280,.8,(.8,.8,1));H=hud(('PLOT TWIST...',.33,Y_(2.3),.08,.52),('3,000 YEARS AGO',.29,WE(1.8),.58,2.36),('EGYPT VS...',.40,Y_(2.3),2.44,3.06),('AN OLD EMPIRE',.32,TRT_(),3.12,4.66),('WE WON!!',.56,RG(),5.24,5.70),('BOTH?!',.66,RG(),5.76,99),y=1.04)
    def u(p,t):
        o=t>5.16;w=2.4<t<4.9;k=ease((t-5.14)/.22)
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            x=-d*(mix(.78,.50+.10*abs(sin(t*9)),sm(2.4,2.8,t)) if not o else .72);c.root.location=(x,1.0,(.40*k if o else .0)+.10*abs(sin(t*11+i))*o)
            (c.pose(la=(.4,.1),ra=(.4,.1),le=.5,re=.5,brow=-.3,look=(d*.9,0)) if t<2.4 else (c.pose(la=(1.5+.5*sin(t*19+i),-.2),ra=(1.5-.5*sin(t*19+i),-.2),le=.5,re=.5,brow=-.8,lid=.3,look=(d*.6,0)) if not o else c.pose(la=(2.75,.15),ra=(2.3,.35+.2*sin(t*12)),le=.3,re=.2,brow=.4,look=(0 if t<5.76 else d*1.,0))));c.idle(1.);c.mouth('flat' if t<2.4 else 'open');hid(T_[i],not o);P[i].location.z=mix(-.6,0,k)
        for i,q in enumerate(DU): f=(t*1.8+i/22)%1;q.location=(.95*sin(i*2.4)*(.5+f),.62+.3*cos(i*1.7),.15+1.0*((i*7%22)/22)+.3*f) if w else (0,0,-9);q.scale=(.05+.16*sin(pi*f),)*3
        C(t,5.2) if o else C(0,9);titles(H,t);camh(mix(mix((1.2,-2.5,.9),(0,-3.2,1.6),ease(t/2.0)),(0,-3.5,1.85),sm(5.0,5.25,t)),(0,1.,mix(1.62,1.92,sm(5.0,5.25,t))),28,t,.008+.05*math.exp(-abs(t-5.22)*8)+.04*math.exp(-abs(t-5.80)*8)+.02*w)
    return u
# ================================================================ SERIOUS PART
def j_peace():
    W_((.08,.07,.17),.8,(.90,.45,.22));clouds(16,9,4,(.92,.52,.40));box((0,10,-.05),(50,40,.1),mat('snd3',(.42,.28,.16),.95,noise=10),None,bev=0);pyra(-3.2,13,3.4);sph((2.4,26,2.0),(1.8,.1,1.8),mat('snn',(1,.50,.16),.5,emit=3.),None);st=mat('stl',(.50,.38,.25),.9,noise=14);tb=emp((0,1.5,0));box((0,0,1.05),(1.05,.22,2.0),st,tb,bev=.08);r=random.Random(3);g=mat('gly',(.16,.10,.05),.9)
    for i in range(9):
        for j in range(5):
            x,z=-.36+.18*j,1.82-.19*i;k=r.randrange(4);[lambda:cyl((x,-.115,z),.045,.02,g,tb,(pi/2,0,0)),lambda:box((x,-.115,z),(.10,.02,.035),g,tb,bev=0),lambda:box((x,-.115,z),(.03,.02,.11),g,tb,bev=0),lambda:(cap((x-.04,-.115,z-.04),(x,-.115,z+.05),.012,g,tb),cap((x+.04,-.115,z-.04),(x,-.115,z+.05),.012,g,tb))][k]()
    a=egy((-.80,.75,0),.35,'smirk',.90);b=tk_((.80,.75,0),-.35,'smirk',.90);light((-2.4,-2.4,3.2),(0,.9,1.2),340,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.9,1.2),200,.7,(.65,.72,1));H=hud(('THEN: PEACE.',.33,WE(1.7),.30,2.72),('NOBODY NEEDS THIS WAR',.20,WE(1.7),2.80,99),y=1.10)
    def u(p,t):
        k=ease((t-2.4)/.6)
        for c,d in((a,1),(b,-1)): c.root.location.x=-d*mix(.66,.46,k);c.root.location.y=mix(.75,.35,k);c.pose(**{('ra' if d>0 else 'la'):(mix(.3,1.22,k),mix(.08,-.16,k)),('la' if d>0 else 'ra'):(.3,.08)},le=.8,re=.8,brow=.3,look=(d*.7,.25*(1-k)));c.idle(1.);c.mouth('smirk')
        titles(H,t);camh(mix((-.5,-2.3,1.35),(.15,-2.9,1.5),ease(p)),(0,.9,1.58),28,t,.003)
    return u
def m_end(): return D.end(.58,1.34,2.10,2.72)
CUTS=[(0,a_fleet,'cut'),(3.80,a_team,'cut'),(5.24,a_what,'cut'),(6.36,b_vs,'whip'),(8.28,b_who,'cut'),(9.10,b_phar,'cut'),(12.85,c_sold,'whip'),(18.64,d_sky,'whip'),(24.66,d_point,'cut'),(26.18,e_sub,'whip'),(31.52,g_suez,'whip'),(34.38,g_stuck,'cut'),(36.88,g_bos,'whip'),(39.00,g_pack,'cut'),(40.70,h_call,'whip'),(44.08,h_sea,'cut'),(49.50,i_kad,'cut'),(55.84,j_peace,'black'),(60.02,m_end,'whip')]
END=63.8
