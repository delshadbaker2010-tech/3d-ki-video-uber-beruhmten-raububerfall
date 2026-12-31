"""Romania vs. Canada, a friendly debate on the 3D flag map (owner's request): Dracula's castle and 10,000 bears, soldiers, tanks, the first stealth jets, the Atlantic, NATO twice, and the Canadian gold miner Joe Boyle, who got Romanian prisoners out in 1918."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_r=_load('rus_usa','rus_usa/scenes.py');tundra=_r.tundra;snow=_r.snow
NAT.update(rou=('byr',0),vmp=('kkk',0),byl=('uuo',0))
def can(loc,rz=0,mood='smirk',k=1.,gl=False): c=nat('can',loc,rz,mood,k);c.gl=shades(c.head,True) if gl else None;return c
def rou(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Romania: blue, yellow, red stripes and a tall black lambskin hat"""
    c=nat('rou',loc,rz,mood,k);m=mat('lmb',(.035,.03,.03),1.,noise=30);cyl((0,.03,.72),.33,.34,m,c.head,r2=.25,bev=.09);sph((0,.05,.90),(.24,.23,.10),m,c.head);c.gl=shades(c.head,True) if gl else None;return c
def wbear(loc,rz=0,mood='flat',k=.9):
    """a wild brown bear, without the hat and stripes of the Russian one"""
    b=_r.bear(loc,rz,mood,k);bad={JM(q,C_[q]).name for q in 'wbr'}|{'ush_'}
    for o in b.root.children_recursive:
        if o.type in('MESH','CURVE') and any(q and q.name in bad for q in o.data.materials): o.hide_render=True;o.scale=(.001,)*3
    return b
def vamp(loc,rz=0,mood='grin',k=1.):
    c=nat('vmp',loc,rz,mood,k);bk=mat('cpk',(.02,.015,.03),.5);rd=mat('cpr',(.55,.01,.03),.5);me=[]
    for r_,m,dy in((.50,bk,.04),(.47,rd,.0)):
        V=[];n=14
        for j,(z,w) in enumerate(((1.18,.30),(.75,.44),(.12,.60))): V+=[(w*r_/.5*sin(-2.2+4.4*i/n)*1.1,dy+.02+w*r_/.5*cos(-2.2+4.4*i/n)*.9,z) for i in range(n+1)]
        F_=[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(2) for i in range(n)];q=bpy.data.meshes.new('cape');q.from_pydata(V,[],F_);q.materials.append(m);[setattr(f,'use_smooth',True) for f in q.polygons];o=bpy.data.objects.new('cape',q);lib.S.collection.objects.link(o);o.parent=c.body
    [box((d*.20,.06,1.24),(.16,.20,.30),rd,c.body,bev=.02,rot=(0,d*.35,0)) for d in(-1,1)];[lathe([(.0,-.075),(.018,0)],mat('fng',(1,1,.96),.3,emit=.3),c.head,8).__setattr__('location',(d*.055,-.375,.13)) for d in(-1,1)];return c
def bats(n,seed=2):
    r=random.Random(seed);A=[];m=mat('bat',(.015,.01,.02),.7)
    for i in range(n):
        e=emp((0,0,-9));sph((0,0,0),(.05,.07,.06),m,e,seg=12);[sph((d*.03,-.03,.06),(.014,.014,.03),m,e,seg=8) for d in(-1,1)];w=[]
        for d in(-1,1): q=emp((d*.03,0,.02),e);sph((d*.12,0,0),(.13,.06,.012),m,q,seg=14);w.append((q,d))
        A.append((e,w,r.uniform(-1.5,1.5),r.uniform(1.1,3.),r.random()*6,r.uniform(.7,1.4)))
    def u(t):
        for e,w,x,z,f,v in A: e.location=(x+.5*sin(t*v*1.6+f),1.6+.8*cos(t*v+f),z+.15*sin(t*3+f));[setattr(q,'rotation_euler',(0,-d*.7*sin(t*22*v+f),0)) for q,d in w]
    return u
ROT=lambda:mat('rot',(1,.80,.12),.4,emit=2.1);CAR=lambda:mat('car',(1,.20,.16),.4,emit=2.3)
A_=dict(n='Romania',t='ROMANIA',h=.42,flag=('ro',{}),f=rou,at=(25.2,46.2),view=(25.6,45.3,3.9,.74,-.10),num=(33.0,42.6),col=ROT,pc='y',tk=(.16,.20,.08),k=.52,win=2.4)
B_=dict(n='Canada',t='CANADA',h=.46,flag=('ca',{'panel':8}),f=can,at=(-97,60),view=(-97,58.5,14.5,.86,.06),num=(-78,45.0),col=CAR,pc='r',tk=(.24,.27,.20),k=1.75,win=6.4)
D=Duel(A_,B_,(-148,45,32,80),.30,55.,((23.6,45.5,.16),(24.8,45.5,.18),(25.9,45.9,.15),(25.3,47.2,.15),(-117,51.5,.7),(-121,55,.8),(-126,59,.8),(-133,63,.7)))
MOON=lambda x=.6,z=3.1,r=.42: sph((x,7.5,z),(r,)*3,mat('moo',(1,.95,.78),.6,emit=2.4),None)
# ================================================================ HOOK
def a_castle():
    W_((.03,.035,.09),.9,(.10,.08,.20));clouds(14,9,4,(.20,.20,.32));MOON(1.05,4.4,.62);hl=mat('hil',(.03,.07,.035),.95,noise=8);sph((.55,4.6,-.9),(2.3,1.6,2.4),hl);box((0,3,-.06),(24,20,.1),hl,None,bev=0);w=mat('cst',(.52,.46,.42),.9,noise=12);rf=mat('crf',(.30,.07,.05),.7);gl_=mat('cwn',(1,.72,.20),.4,emit=4.);E=emp((.55,4.3,1.35))
    for x,y,s_,h in((0,0,.62,1.0),(-.62,.1,.34,1.35),(.60,.05,.38,1.15),(.12,.35,.36,1.75)):
        cyl((x,y,h/2),s_*.62,h,w,E,v=20,bev=.01);cyl((x,y,h+.22),s_*.76,.46,rf,E,r2=.005,v=20,bev=0);[box((x+dx,y-s_*.60,h*.72),(.055,.03,.12),gl_,E,bev=.005) for dx in(-.09,.09)]
    box((0,-.05,.32),(1.3,.4,.64),w,E,bev=.01);v=vamp((-.42,.6,0),.25,'grin',.96);U_=bats(9);light((-2.2,-2.6,3.0),(0,.8,1.2),330,.6,(.75,.8,1));light((2.6,1.2,3.2),(-.3,.8,1.2),260,.6,(1,.55,.30));H=hud(("DRACULA'S CASTLE",.27,RG(),.95,99),y=.90)
    def u(p,t):
        o=sm(.55,.80,t);v.pose(la=(mix(1.15,2.1,o),mix(-.75,.95,o)),ra=(mix(1.15,2.1,o),mix(-.75,.95,o)),le=mix(1.5,.4,o),re=mix(1.5,.4,o),brow=-.6,look=(.5*sin(t*2),0),head=(-.08*o,0,0));v.root.location.z=.04*sin(t*3)+.12*o;v.idle(1.);v.mouth('grin' if t<.6 else 'open' if t<1.2 else 'grin');U_(t+1);titles(H,t);camh(mix((-.55,-1.4,1.45),(.12,-2.9,1.1),ease((t-.35)/.8)),mix((-.42,.6,1.55),(.02,.8,1.72),ease((t-.35)/.8)),27,t,.010+.05*math.exp(-abs(t-.72)*8))
    return u
def a_bears():
    W_((.10,.16,.20),.9,(.42,.42,.40));box((0,3,-.06),(30,24,.1),mat('fgr',(.05,.13,.04),.95,noise=9),None,bev=0);tr=mat('fir',(.02,.10,.045),.95,noise=14);r=random.Random(5)
    for i in range(20): x=r.uniform(-4,4);y=r.uniform(4.6,8);[cyl((x,y,.8+.62*j),.62-.15*j,.9,tr,None,r2=.02,v=12,bev=0) for j in range(3)]
    B=[(wbear((x,y,0),0,'open' if i%2 else 'flat',k),x,y,i) for i,(x,y,k) in enumerate(((0,.9,1.0),(-.72,1.7,.95),(.74,1.7,.95),(-1.35,2.7,.95),(0,2.6,1.02),(1.38,2.7,.95)))];light((-3,-3,4.5),(0,1.2,1),620,.8,(1,.90,.72));light((3,-2,3),(0,1,1),240,.8,(.6,.75,1));P=smoke(14,(.62,.55,.45),.45);H=hud(('10,000+ BEARS!!',.33,Y_(2.4),.10,99))
    def u(p,t):
        for b,x,y,i in B:
            s_=t*11+i;q=ease((t-.02*i)/.8);b.root.location=(x,y+3.2*(1-q),.10*abs(sin(s_))*(1-.6*q));b.pose(la=(1.9+.5*sin(s_),.35),ra=(1.9-.5*sin(s_),.35),le=.7,re=.7,brow=-.7,lean=.10);b.idle(1.);b.mouth('open' if (t*1.6+i*.3)%1<.6 else 'flat')
        for i,o in enumerate(P): f=(t*1.4+i/14)%1;o.location=(-1.6+3.2*((i*.38)%1),1.+1.4*((i*.61)%1),.05+.4*f);o.scale=(.06+.16*f,)*3
        titles(H,t);camh(mix((.7,-1.7,.55),(-.1,-2.7,1.25),ease(t/1.1)),(0,1.,mix(1.05,1.42,ease(t/1.1))),27,t,.016+.05*math.exp(-abs(t-.75)*6))
    return u
def a_who():
    ring_();c=can((-.42,.5,0),.35,'open',.98);b=wbear((.50,.75,0),-.25,'smirk',1.02);Dr=sweat(c);H=hud(('WHO ATTACKS THAT?!',.25,RG(),.05,99),y=.92);gls=shades(b.head,True)
    def u(p,t): c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.8*sin(t*5),0));c.root.location.x=-.42+.012*sin(t*46);b.pose(la=(.6,-.1),ra=(1.7,.75+.2*sin(t*9)),le=1.,re=.9,brow=.1);[q.idle(1.) for q in(c,b)];c.mouth('open');b.mouth('smirk');drip(Dr,t);titles(H,t);camh(mix((-1.0,-1.7,1.4),(0,-2.6,1.6),ease(t/1.)),(0,.5,1.62),27,t,.008+.04*math.exp(-abs(t-.1)*8))
    return u
def b_vs(): return D.vs(.05,.66,.46)
def b_who(): return D.who()
def b_pals():
    room((.10,.09,.20));a=rou((-.40,.7,0),.3,'grin',.95);b=can((.42,.7,0),-.3,'grin',.95);key3((0,.7,1.4),1.25);BB=[];W=('WHO WINS??','ROMANIA!!','CANADA!!','NO WAY!','TELL US!!','BRO!!');bl=mat('bub',(.95,.95,.97),.5,emit=.35)
    for i,(x,z) in enumerate(((-.60,2.55),(.62,2.70),(-.55,2.92),(.58,3.10),(-1.05,1.75),(1.05,1.95))): e=emp((x,.55,z));box((0,0,0),(.13+.082*len(W[i]),.05,.24),bl,e,bev=.05);text(W[i],(0,-.032,-.005),.105,(RED(),BLK())[i%2],e,ext=.002);BB.append((e,1.55+.16*i,z))
    H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.86),('THEY ARE FRIENDS!',.26,Y_(2.3),.92,1.5),y=.88)
    def u(p,t):
        o=t>1.5
        for c,d in((a,1),(b,-1)):
            if not o: c.pose(**{('ra' if d>0 else 'la'):(1.5,-.55),('la' if d>0 else 'ra'):(1.0+.3*sin(t*14),.1)},le=.3,re=.3,brow=.4,look=(d*.6,0))
            else: c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.8,look=(.9*sin(t*9+d),.4))
            c.idle(1.);c.mouth('grin' if not o else 'open')
        for i,(e,d,z) in enumerate(BB): e.scale=(pops(t,d,9),)*3;e.location.z=z+.03*sin(t*7+i);e.rotation_euler=(0,.07*sin(t*6+i),0)
        titles(H,t);camh(mix((1.0,-1.8,1.4),(0,-2.75,1.75),ease(t/1.2)),(0,.6,mix(1.6,1.92,ease(t/1.6))),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,.96),[dict(i=0,t=0,tt=[('ROMANIA',.42,ROT(),1.02,2.78)],kind='pawn',n=15,d=.27,ps=.40,ts=.8,dt=.05,vals=['20,000','40,000','60,000','80,000'],tv=1.92,num=(27.6,42.7),nz=.25,ns=.24,ne=2.9),dict(i=1,t=2.85,tt=[('CANADA',.46,CAR(),2.85,4.62),('WAIT, WHAT?!',.36,WE(2.),4.68,5.55)],kind='pawn',n=14,d=1.9,ps=1.9,ts=2.95,dt=.05,vals=['20,000','40,000','60,000','68,000'],tv=3.85,num=(-92,43.5),ns=.95)],(5.62,'1 : 0 ROMANIA!',.33,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,.98),[dict(i=0,t=0,tt=[('ROMANIA',.42,ROT(),1.03,99)],kind='tank',n=11,d=.36,k=.62,ts=.9,dt=.07,vals=['100','200','300+'],tv=2.0,num=(28.6,42.7),nz=.25,ns=.34)])
def d_dad():
    room((.16,.12,.10));tk=emp((0,.9,0));tank2(tk,mat('otk',(.22,.24,.13),.9,noise=9),.62,1);fc=emp((0,-.02,.80),tk);gr=mat('brd',(.86,.86,.88),.95,noise=24);eyes=[]
    for d in(-1,1): q=emp((d*.17,-.30,.02),fc);sph((0,0,0),(.12,.07,.12),mat('eyew',(.95,.95,.95),.12),q);eyes.append(sph((0,-.065,-.01),(.05,.03,.06),BLK(),q));tor((0,-.05,0),.15,.016,mat('gol',(1,.70,.12),.25,.8),q,(pi/2,0,0));cap((d*-.10,-.05,.19),(d*.13,-.05,.15),.030,gr,q)
    [sph((.055*(i%7)-.165+.02*(i//7),-.33,-.20-.075*(i//7)),(.055,.05,.075),gr,fc,seg=10) for i in range(21)];kn=emp((.86,.25,0));cap((0,0,0),(0,0,.78),.030,WOOD() if 'WOOD' in globals() else mat('wdd',(.35,.17,.06),.7),kn);tor((0,-.07,.78),.07,.028,mat('wdd',(.35,.17,.06),.7),kn,(0,pi/2,0));a=rou((-.80,1.0,0),.45,'flat',.86);P=smoke(12,(.45,.43,.40),.5);key3((0,.6,1.0),1.3);H=hud(('OLDER THAN YOUR DAD',.225,Y_(2.4),.55,99),y=.90)
    def u(p,t):
        tk.location=(.12,.9,.012*abs(sin(t*40)));tk.rotation_euler=(0,.02*sin(t*30),0);[setattr(o,'location',(.03*sin(t*3),-.065,-.02)) for o in eyes];kn.rotation_euler=(0,.10*sin(t*9),0);a.pose(la=(1.25,-.2) if t>.6 else (.4,.1),ra=(2.3,-.75),le=.5,re=1.75,brow=.2,lid=.35,look=(.6,-.3));a.idle(1.);a.mouth('flat')
        for i,q in enumerate(P): f=(t*1.1+i/12)%1;q.location=(.55+.2*sin(i*2),1.7,.5+1.1*f);q.scale=(.05+.17*f,)*3
        titles(H,t);camh(mix((.9,-1.6,.7),(0,-2.7,1.25),ease(t/1.1)),(0,.6,mix(.8,1.18,ease(t/1.1))),27,t,.009)
    return u
def d_can(): return D.count(('CANADA',.46,CAR(),.03,1.85),[dict(i=1,t=0,tt=[('YIKES!',.52,RG(),1.92,99)],kind='tank',n=5,d=3.0,k=2.6,ts=.35,dt=.09,vals=['20','60','<100'],tv=1.10,num=(-90,43.0),ns=1.2)])
def e_sky(): return D.count(('ROUND 3: THE SKY',.25,Y_(2.3),.05,1.16),[dict(i=1,t=0,tt=[('CANADA',.46,CAR(),1.22,2.55),('STEALTH!!',.42,WE(2.),2.62,3.42)],kind='jet',n=2,k=5.2,org=(-118,49.5,2,30,0),z=1.8,ts=1.9,dt=.38,vals=['1','2'],tv=2.10,num=(-84,42.5),ns=1.5),dict(i=0,t=3.50,tt=[('ROMANIA',.42,ROT(),3.52,4.30),('ORDERED: 32',.34,Y_(2.3),4.36,99)],vals=['8','16','24','32'],tv=4.50,num=(28.6,42.7),nz=.25,ns=.36)])
def e_load():
    room((.07,.10,.20));a=rou((0,.95,0),0,'flat',.92);a.root.location=(0,.95,0);bx=emp((0,.35,1.02));box((0,0,0),(1.62,.06,.30),mat('ldb',(.03,.035,.05),.4),bx,bev=.04);bars=[box((-.66+.147*i,-.045,0),(.12,.03,.19),mat('ldg',(.10,.95,.25),.4,emit=1.6),bx,bev=.012) for i in range(10)];sp=[sph((0,0,0),(.045,)*3,mat('spn',(1,1,1),.4,emit=1.8),None,seg=12) for _ in range(8)];key3((0,.8,1.3),1.2);j=jet(None,.34);H=hud(('LOADING...',.40,WE(2.),.05,99),y=.92)
    def u(p,t):
        [hid(o,i>2 or t<.16*i) for i,o in enumerate(bars)]
        for i,o in enumerate(sp): f=(i/8-t*1.2)%1;o.location=(.22*cos(6.283*i/8),.3,2.62+.22*sin(6.283*i/8));o.scale=(.016+.040*f,)*3
        j.location=(0,.20,.60);j.rotation_euler=(0,0,.6+.2*sin(t*2));j.scale=(.30,)*3;a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,lid=.45,look=(0,-.4));a.idle(1.);a.mouth('flat');titles(H,t);camh(mix((.6,-1.9,1.3),(0,-2.6,1.6),ease(t/.8)),(0,.5,1.55),27,t,.006)
    return u
# ================================================================ STRATEGY
def g_sea():
    M=D.map();c=can(M.P(-97,60,M.top),0,'grin',1.75);lean(c);S0=M.P(-4,44.5,0);S1=M.P(-56,43.5,0);bt=boat_(None,.62);a=rou((0,.05,.12),0,'smirk',.80);a.root.parent=bt;dm=mat('dsh',(1,.8,.1),.5,emit=1.6);n=20;DS=[(box(S0.lerp(S1,(i+.4)/n)+Vector((0,0,.03)),(.20,.08,.03),dm,None,bev=0),i/n) for i in range(n)];Dr=sweat(a);r0=M.P(25.2,46.2,M.top);a2=rou(r0,0,'flat',.52);lean(a2)
    H=hud(('THE STRATEGY',.31,Y_(2.3),.08,.92),('42x BIGGER!!',.40,CAR(),1.62,3.06),('THE WHOLE ATLANTIC',.24,WE(2.),3.70,99))
    v0=(M.P(25.6,46.4,.30),4.2,.66,-.12);v1=(M.P(-92,58,.4),13.6,.78,.10)
    def u(p,t):
        k=sm(3.4,5.7,t);q=S0.lerp(S1,k*.92);bt.location=q+Vector((0,0,.02+.05*sin(t*7)));bt.rotation_euler=(.06*sin(t*5),.10*sin(t*6),-.5);bt.scale=(.62*pops(t,3.05) if t<3.6 else .62,)*3 if t>3.0 else (.001,)*3;a.pose(la=(.9+.6*sin(t*12),-.2),ra=(.9+.6*sin(t*12),-.2),le=.7,re=.7,brow=.7 if t>4.4 else -.2);a.idle(1.);a.mouth('open' if t>4.4 else 'flat');drip(Dr,t if t>4.2 else -9);hid(a2.root,t>3.)
        (yes(c) if 1.55<t<3. else cross_(c));c.idle(1.);c.mouth('grin');z=1+1.3*sm(1.6,1.85,t)*(1-sm(2.8,3.0,t));M.c['Canada'].scale=(1,1,z);c.root.location.z=M.top*z;[hid(o,x>k*.92 or t<3.3) for o,x in DS];titles(H,t)
        v=fly(v0,v1,(t-.85)/.70,5.);v2=(q+Vector((-.15,.2,.62)),4.4,.44,.15);v=fly(v,v2,(t-3.0)/.45,4.) if t>3. else v;look(*v,t=t,amt=.008)
    return u
def g_ice():
    tundra();S_=snow(130,4);a=rou((0,.6,0),0,'open',1.0);ic=mat('icb',(.62,.86,1),.08,alpha=.42);B=emp((0,.6,1.10));box((0,0,0),(1.28,.95,2.5),ic,B,bev=.10);bv=can((.95,1.8,0),-.4,'grin',.80);H=hud(('WINTER!!',.46,NV2(),.05,.62),('MINUS 40!!',.42,RDK(),.68,1.42),('NOPE.',.58,NV2(),1.48,99),y=.92)
    def u(p,t):
        S_(t,2.6);f=t>1.45;a.root.location=(.024*sin(t*54)*(not f),.6,0);a.pose(la=(1.25,-.38),ra=(1.25,-.38),le=1.6,re=1.6,brow=.8,look=(.6*sin(t*6)*(not f),0));a.idle(1.);a.mouth('grin' if sin(t*36)>0 and not f else ('open' if f else 'flat'));B.scale=(1,1,1) if f else (.001,)*3;bv.pose(la=(.4,.1),ra=(2.3,.6+.35*sin(t*11)),le=.3,re=.3,brow=.4);bv.idle(1.);bv.mouth('grin');titles(H,t);camh(mix((-1.0,-1.7,1.0),(.0,-2.7,1.6),ease(t/1.2)),(0,.6,mix(1.4,1.72,ease(t/1.2))),27,t,.008+.05*math.exp(-abs(t-1.47)*9))
    return u
def g_climb():
    W_((.05,.08,.14),.9,(.22,.26,.36));clouds(14,9,5,(.35,.38,.48));MOON(-1.0,5.2,.45);rk=mat('crk',(.13,.13,.135),.95,noise=7);sn=mat('csn',(.80,.86,.95),.8);gr=mat('cgr',(.04,.11,.045),.95,noise=10);box((0,4,-.06),(30,24,.1),gr,None,bev=0)
    for x,y,r_,h in((1.9,5.4,1.9,3.5),(-2.2,6.2,2.2,3.9),(.2,7.4,2.2,4.5)): cyl((x,y,h/2),r_,h,rk,None,r2=.03,v=9,bev=0);cyl((x,y,h*.85),r_*.31,h*.31,sn,None,r2=.02,v=9,bev=0)
    sl=box((.0,1.7,.10),(3.6,3.2,1.0),rk,None,bev=.04,rot=(.42,0,0));tr=mat('fir',(.02,.10,.045),.95,noise=14);[[cyl((x,y,z+.3+.42*j),.42-.10*j,.62,tr,None,r2=.02,v=12,bev=0) for j in range(3)] for x,y,z in((-1.55,2.8,.8),(1.55,2.9,.8),(-1.3,4.,1.),(1.25,4.1,1.))]
    c=can((0,1.0,.4),0,'flat',.78);B=[wbear((x,2.95+.1*abs(x),1.18),0,'smirk',.72) for x in(-.72,0,.72)];Dr=sweat(c);light((-2.6,-2.8,4.2),(0,1.4,1),520,.8,(.95,.92,.85));light((2.8,-1,3.4),(0,1.8,1.3),330,.7,(.55,.7,1));H=hud(('AND CANADA?',.33,CAR(),.05,1.18),('CLIMB THE MOUNTAINS',.225,WE(2.),1.24,2.42),('WITH THE BEARS...',.27,Y_(2.3),2.48,3.28),('RUN!!!',.62,RG(),3.34,99))
    def u(p,t):
        o=t>3.3;k=sm(.2,2.3,t);x=max(0,t-3.3);w=t*(9 if not o else 24);y=mix(.55,1.75,k)-2.2*x;c.root.location=(.0+.05*sin(w),y,mix(.36,.86,k)*(1-min(1,1.4*x))+.10*abs(sin(w)));c.root.rotation_euler=(0,0,pi*(1-sm(2.5,2.8,t))*(t>.0)*(1 if t<2.8 else 0))
        c.pose(la=(1.9+.6*sin(w),.2),ra=(1.9-.6*sin(w),.2),le=.7,re=.7,brow=.2) if not o else c.pose(la=(2.7,.4+.3*sin(w)),ra=(2.7,.4-.3*sin(w)),le=.3,re=.3,brow=.9);c.idle(1.);c.mouth('flat' if not o else 'open');drip(Dr,t if t>2.7 else -9)
        for i,b in enumerate(B): q=ease((t-2.35-.08*i)/.35);b.root.location=((-.72+.72*i)*(1-.1*x),2.95-1.5*x,mix(.05,1.12,q)-.9*x+.12*abs(sin(t*13+i))*o);b.pose(la=(2.4,.7),ra=(2.4,.7),le=.6,re=.6,brow=-.7) if o else b.pose(la=(.9,.1),ra=(.9,.1),le=.8,re=.8,brow=-.4);b.idle(1.);b.mouth('open' if o else 'grin')
        titles(H,t);camh(mix(mix((1.4,-2.2,1.2),(.2,-2.6,1.9),ease(t/1.6)),(-.2,-3.1,1.25),sm(3.2,3.45,t)),mix((0,1.4,1.25),(0,1.0,1.55),ease(t/2.)),27,t,.009+.05*math.exp(-abs(t-3.36)*7))
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Italy','Spain','Portugal','Belgium','Netherlands','Luxembourg','Denmark','Norway','Sweden','Finland','Estonia','Latvia','Lithuania','Poland','Czechia','Slovakia','Hungary','Slovenia','Croatia','Albania','North Macedonia','Montenegro','Greece','Bulgaria','Germany','Turkey','Iceland','United States of America')
def h_call():
    M=D.map(NATO_);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(sorted(NATO_,key=lambda n:abs(ga[n][0][0][0]-25)+abs(ga[n][0][0][1]-46))): R=[M._r(r) for r in ga[n] if max(p[1] for p in r)>25 and max(p[0] for p in r)>-150 and max(p[0] for p in r)<60 and min(p[1] for p in r)<74];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.13,nb,None,wl,.014),1.76+.040*i))
    a=rou(M.P(24.6,45.4,M.top),0,'open',1.05);b=can(M.P(-95,56,M.top),0,'open',1.9);[handset(c) for c in(a,b)];[lean(c,-.24) for c in(a,b)];b2=can(M.P(33.2,43.2,.06),0,'open',.95);lean(b2,-.24);handset(b2);ca=M.P(24.6,45.4,M.top+.78);cb=M.P(-95,57.5,1.4);H=hud(('THE PARTNERS!',.29,Y_(2.3),.08,.90),('ROMANIA CALLS...',.25,ROT(),.96,1.74),('NATO!',.56,WE(2.),1.80,2.18),('CANADA CALLS...',.27,CAR(),2.24,2.88),('NATO!',.56,WE(2.),2.94,3.28),('SAME SQUAD!!',.38,RG(),3.40,99))
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        o=t>3.38
        for i,(c,on) in enumerate(((a,.9<t<2.2),(b,2.2<t<3.3),(b2,False))): (c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3) if not o else c.pose(la=(1.45,.9),ra=(2.05,-.30),le=.5,re=1.95,brow=.9,look=((.8,-.8,-.8)[i],0)));c.idle(1.);hid(b2.root,t<3.3);c.mouth('open' if (on and sin(t*15)>0) or o else 'grin')
        titles(H,t);o1=sm(1.55,2.0,t);v=(Vector(ca).lerp(M.P(20,48,.3),o1),mix(4.6,7.0,o1),mix(.56,.86,o1),-.12);v=fly(v,(cb,10.5,.62,.10),(t-2.12)/.34,4.) if t>2.12 else v;v=fly((cb,10.5,.62,.10),(M.P(28.6,45.0,M.top+.82),4.9,.50,.06),(t-3.24)/.34,4.) if t>3.24 else v;look(*v,t=t,amt=.007)
    return u
# ================================================================ PLOT TWIST
def i_boyle():
    W_((.05,.04,.05),.7,(.16,.11,.10));rk=mat('mrk',(.19,.12,.075),.95,noise=6);floor((.13,.08,.05),.9);box((0,3.2,1.8),(9,.6,5),rk,None,bev=.1);wd=mat('wdd',(.35,.17,.06),.7);[(box((d*1.25,1.9,1.3),(.18,.18,2.6),wd,None,bev=.02)) for d in(-1,1)];box((0,1.9,2.68),(2.9,.22,.20),wd,None,bev=.02);go=mat('gld',(1,.62,.08),.22,.85,emit=.12);r=random.Random(3);[sph((r.uniform(-1.3,1.3),2.75+r.uniform(0,.1),r.uniform(.4,2.4)),(r.uniform(.05,.11),)*3,go,None,seg=8) for _ in range(22)];lp=sph((-.95,1.7,2.35),(.09,.09,.12),mat('lmp',(1,.7,.25),.3,emit=14),None)
    c=nat('byl',(0,.7,0),0,'grin',.98);ht=mat('hat',(.20,.11,.05),.8,noise=16);cyl((0,0,.60),.56,.045,ht,c.head,bev=.012);cyl((0,.02,.74),.30,.32,ht,c.head,r2=.25,bev=.05);ms=mat('mst',(.16,.07,.03),.9,noise=24);[sph((d*.085,-.40,.185),(.105,.045,.045),ms,c.head) for d in(-1,1)];nu=emp((0,0,0));sph((0,0,0),(.15,.12,.13),go,nu,seg=9);sph((.09,0,.05),(.08,.07,.08),go,nu,seg=8);cl=can((.98,1.1,0),-.5,'grin',.74);ro=rou((-.98,1.1,0),.5,'open',.74)
    cg=emp((0,1.25,0));bm=STEEL();[cap((-.52+.13*i,0,.0),(-.52+.13*i,0,1.35),.020,bm,cg) for i in range(9)];cap((-.55,0,1.35),(.55,0,1.35),.03,bm,cg);PW=[(pawn('y',(0,0,-9),1.15),i) for i in range(5)];light((-1.4,-2.4,3.2),(0,.8,1.3),420,.6,(1,.80,.52));light((2,-1.6,2.6),(0,.9,1.2),200,.7,(1,.62,.35))
    H=hud(('PLOT TWIST...',.33,WE(2.),.08,.95),('A HERO OF ROMANIA',.23,ROT(),1.02,2.16),('WAS CANADIAN!!',.32,CAR(),2.22,3.20),('JOE BOYLE',.40,WE(2.),3.26,3.76),('GOLD MINER!',.36,Y_(2.5),3.82,4.68),('FREED PRISONERS (1918)',.185,WE(2.),4.95,99))
    def u(p,t):
        r_=t>2.2;g_=3.75<t<4.7;l=t>4.7;c.root.location=(0,.7-.0,mix(-2.4,0,ease((t-1.0)/.3)) if t<2.2 else 0);hid(c.root,t<.98)
        if r_ is False: c.pose(la=(.6,-.1),ra=(.6,-.1),le=1.,re=1.,brow=.1,head=(.35,0,0));c.root.rotation_euler=(0,0,pi*(1-sm(1.95,2.2,t)))
        elif g_: c.pose(la=(.5,-.05),ra=(2.5,.25),le=1.2,re=.2,brow=.4);c.root.rotation_euler=(0,0,0)
        elif l: c.root.location.x=-.62*sm(4.7,4.95,t);c.pose(la=(.5,.1),ra=(1.5,.6),le=1.2,re=.4,brow=.4,look=(.5,0));c.root.rotation_euler=(0,0,.25)
        else: yes(c);c.root.rotation_euler=(0,0,0)
        c.idle(1.);c.mouth('open' if t%.4<.2 and t<3.7 else 'grin');nu.location=(-.40,.50,2.05+.03*sin(t*8)) if g_ else (0,0,-9);nu.rotation_euler=(0,0,t*3)
        for q,d in((cl,1),(ro,-1)): hid(q.root,t<2.2 or l);(yes(q) if d>0 else q.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.7,0)));q.idle(1.);q.root.location.z=.10*abs(sin(t*9))*(d>0);q.mouth('open')
        o=sm(5.0,5.4,t);cg.location=(.42,1.25,5.2*o) if l else (0,0,-9)
        for q,i in PW: f=max(0,t-5.4-.10*i);q.location=(-.02+.22*i+.7*f*(1 if i>1 else -.0),1.6-.35*(i%2)-1.0*min(f,.75),.12*abs(sin(t*12+i))*(t>5.4)) if l else (0,0,-9)
        titles(H,t);camh(mix(mix((0,-1.5,1.3),(0,-2.7,1.6),ease(t/1.5)),(.05,-2.85,1.5),sm(4.7,5.,t)),(0,.8,mix(1.62,1.42,sm(4.7,5.,t))),27,t,.007+.05*math.exp(-abs(t-2.24)*8))
    return u
def j_sky():
    """quiet: two Canadian jets over Romania"""
    M=D.map();a=rou(M.P(25.2,45.6,M.top),0,'smirk',.62);lean(a);J=[jet(None,.20) for _ in(0,1)];H=hud(('REAL: CANADIAN JETS',.215,WE(1.7),.75,3.0),("GUARDED ROMANIA'S SKY",.195,Y_(1.8),1.55,3.0,.90) if 0 else ('GUARDED ITS SKY',.27,Y_(1.8),3.06,4.6))
    def u(p,t):
        for i,q in enumerate(J): f=t*.42-1.0;c0=M.P(25.2,46.6,1.35);q.location=c0+Vector((1.15*sin(f*1.5+.5*i)+.0,.35-.45*cos(f*1.5+.5*i),.10*i));q.rotation_euler=(0,.35,f*1.5+.5*i+pi/2)
        a.pose(la=(.4,.05),ra=(2.2,.55+.15*sin(t*4)),le=.3,re=.4,brow=.3,head=(-.30,0,0),look=(0,.7));a.idle(1.);a.mouth('smirk');titles(H,t);look(M.P(25.2,46.0,.72),mix(4.4,3.8,ease(p)),.52,mix(-.25,.12,p),t=t,amt=.003)
    return u
def m_end(): return D.end(.80,1.58,2.40,3.14)
CUTS=[(0,a_castle,'cut'),(2.04,a_bears,'cut'),(3.95,a_who,'cut'),(6.24,b_vs,'whip'),(8.50,b_who,'cut'),(9.50,b_pals,'cut'),(12.70,c_sold,'whip'),(19.54,d_tank,'whip'),(22.50,d_dad,'cut'),(24.50,d_can,'whip'),(27.05,e_sky,'whip'),(32.50,e_load,'cut'),(33.36,g_sea,'whip'),(39.05,g_ice,'cut'),(41.00,g_climb,'cut'),(44.94,h_call,'whip'),(49.84,i_boyle,'whip'),(56.90,j_sky,'black'),(61.96,m_end,'whip')]
END=66.05
