"""Australia vs. Indonesia, a friendly debate on the 3D flag map: Komodo dragons and boxing kangaroos, soldiers, jets, submarines, 17,000 islands, the yearly holiday 'invasion' of Bali, the security treaty of 2026 and the Australian dock workers who stopped Dutch ships in 1945."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
au0=_load('aus_nzl','aus_nzl/scenes.py').au;am=_load('usa_mexico','usa_mexico/scenes.py').am;roo0=_load('emu_war','emu_war/scenes.py').roo;_sb=_load('mex_bra','mex_bra/scenes.py');jtree=_sb.jtree
NAT.update(idn=('rrw',3),dok=('sbb',0))
AUT=lambda:mat('aut',(1,.74,.08),.4,emit=2.2);IDT=lambda:mat('idt',(1,.27,.24),.4,emit=2.3)
def aus(loc,rz=0,mood='smirk',k=1.): return au0(loc,rz,mood,k)
def idn(loc,rz=0,mood='smirk',k=1.):
    """Indonesia: red and white shirt, black peci cap"""
    c=nat('idn',loc,rz,mood,k);H=c.head;b=mat('pec',(.015,.015,.02),.85,noise=18);hair0(H,mat('idh',(.014,.010,.009),.45));cyl((0,.02,.66),.365,.30,b,H,r2=.335,bev=.04);tor((0,0,1.17),.14,.035,JM('w',WHC),c.body);return c
A_=dict(n='Australia',t='AUSTRALIA',h=.35,flag=('au',{'panel':2}),f=aus,at=(134,-27),view=(133.8,-22.0,8.3,.80,.05),num=(128.5,-39.5),col=AUT,pc='y',tk=(.30,.28,.12),k=.88,win=3.5)
B_=dict(n='Indonesia',t='INDONESIA',h=.35,flag=('id',{'main':60,'panel':60}),f=idn,at=(114,0.6),view=(118.0,-4.5,8.4,.80,-.05),num=(107,-13.5),col=IDT,pc='r',tk=(.20,.30,.14),k=.88,win=3.5)
D=Duel(A_,B_,(84,172,-50,26),.13,-12.,())
# ================================================================ props
def flop(p=None,k=1.,c=(.95,.25,.45)):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('ff%d'%int(c[0]*99+c[2]*9),c,.6);sph((0,0,0),(.16,.32,.035),m,e,seg=24);tube([(-.11,.06,.03),(0,-.14,.11),(0,-.17,.03)],.018,WHT(),e);tube([(.11,.06,.03),(0,-.14,.11),(0,-.17,.03)],.018,WHT(),e);return e
def palm_(x,y,k=1.,s=0):
    e=emp((x,y,0));e.scale=(k,)*3;b=mat('plt',(.36,.22,.11),.95,noise=12);L=mat('pll',(.07,.34,.06),.7);d=-1 if x>0 else 1;tube([(0,0,0),(.10*d,0,.9),(.34*d,0,1.8),(.62*d,0,2.5)],.085,b,e)
    for i in range(9): a=i*.698+s;tube([(.62*d,0,2.5),(.62*d+.45*cos(a),.45*sin(a),2.72),(.62*d+.95*cos(a),.95*sin(a),2.35)],.055,L,e).scale=(1,1,1)
    [sph((.62*d+.12*cos(i*2.1),.12*sin(i*2.1)-.05,2.40),(.09,)*3,mat('coc2',(.22,.12,.05),.8),e,seg=12) for i in range(3)];return e
class Komodo:
    """Komodo dragon, length about 3, head toward -x and turned to the camera"""
    def __init__(s,p=None,k=1.):
        s.r=emp((0,0,0),p);s.r.scale=(k,)*3;m=mat('kmd',(.25,.22,.15),.9,noise=34);l=mat('kml',(.44,.38,.24),.9,noise=24);s.seg=[]
        for i in range(22):
            f=i/21;x=-.55+2.15*f;r=.27*(1-abs(f-.16)*.9) if f<.45 else .21*(1-(f-.45)/.60);e=emp((x,0,.42-.16*max(0,f-.4)),s.r);sph((0,0,0),(.13,max(r,.03)*1.05,max(r,.03)),m,e,seg=18);f<.45 and sph((0,-.02,-.10),(.12,r*.9,r*.72),l,e,seg=14);s.seg.append((e,f))
        s.leg=[]
        for x in(-.35,.42):
            for y in(-.26,.26): q=emp((x,y,.40),s.r);cap((0,0,0),(-.05,.5*y,-.18),.085,m,q);cap((-.05,.5*y,-.18),(-.12,.62*y,-.37),.062,m,q);[cap((-.12,.62*y,-.38),(-.24,.62*y+d*.06,-.39),.020,l,q) for d in(-1,0,1)];s.leg.append(q)
        cap((-.58,0,.46),(-.90,-.06,.74),.17,m,s.r);s.h=emp((-.98,-.10,.84),s.r,(0,0,.9));sph((0,-.10,.02),(.20,.30,.15),m,s.h,seg=26);sph((0,-.32,.0),(.145,.20,.105),m,s.h,seg=22);s.j=emp((0,.02,-.05),s.h);sph((0,-.28,-.05),(.135,.24,.05),l,s.j,seg=20);s.t=emp((0,-.45,-.03),s.j);y=mat('ktg',(1,.72,.12),.5);cap((0,0,0),(0,-.26,.0),.020,y,s.t);[cap((0,-.26,0),(d*.07,-.38,.01),.014,y,s.t) for d in(-1,1)]
        for d in(-1,1): sph((d*.125,-.16,.14),(.085,.075,.090),WHT(),s.h,seg=18);sph((d*.135,-.225,.145),(.034,.018,.046),BLK(),s.h,seg=12);cap((d*.05,-.22,.215),(d*.21,-.20,.265),.022,m,s.h);sph((d*.06,-.50,.045),.016,BLK(),s.h,seg=8)
    def go(s,t,walk=1.,roar=0.):
        for e,f in s.seg: e.location.y=.20*max(0,f-.25)*sin(t*5-f*7)*(.4+.6*walk)
        for i,q in enumerate(s.leg): q.rotation_euler=(0,.40*walk*sin(t*8+(i in(0,3))*pi),0)
        s.j.rotation_euler=(.10+.42*roar,0,0);s.t.scale=(1,.15+.85*(sin(t*16)>.1),1);s.h.rotation_euler=(-.25*roar+.05*sin(t*6),0,.9+.12*sin(t*3))
def boxroo(loc,rz=0):
    e,h=roo0(loc,rz);r=mat('bxg',(.85,.03,.03),.35);G_=[]
    for d in(-1,1): q=emp((d*.17,-.46,1.06),e);sph((0,0,0),(.15,.17,.15),r,q,seg=22);sph((-d*.10,-.05,.07),(.055,.08,.055),r,q,seg=12);cyl((0,.14,0),.09,.07,WHT(),q,(pi/2,0,0));G_.append((q,d))
    tor((0,0,.60),.36,.05,mat('bxs',(.05,.20,.65),.5),e).scale=(1,.9,1);return e,h,G_
def sea_(w=.07,y=9): s=Sea(cy=y,w=44,d=46,amp=w);light((-4,-4,6),(0,1,1),820,.9,(1,.92,.80));light((3,-3,3),(0,1,1),260,.9,(.7,.82,1));return s
# ================================================================ HOOK
def a_drag():
    W_((.20,.34,.26),.9,(.66,.62,.34));box((0,8,-.05),(40,30,.1),mat('kgr',(.34,.27,.13),.95,noise=9),None,bev=0);r=random.Random(5);[jtree((-1 if i%2 else 1)*r.uniform(1.4,4.0),2.6+.6*i,r.uniform(.8,1.2),i) for i in range(12)];gr=mat('kgs',(.30,.34,.09),.9);[cap((x,y,0),(x+.1*sin(i),y,.25+.15*sin(i*2)),.018,gr,None) for i,(x,y) in enumerate((r.uniform(-3,3),r.uniform(1.4,4)) for _ in range(70))];k=Komodo(None,1.22);DU=smoke(14,(.60,.50,.34),.5);tp=emp((0,0,0));ty=mat('tpe',(1,.78,.05),.5,emit=.5);tb=box((0,0,0),(1,.02,.13),ty,tp,bev=0);TK=[box((0,0,0),(.014,.024,.07 if i%5 else .11),BLK(),None,bev=0) for i in range(31)];light((-3,-3.5,5),(0,.6,.8),760,.7,(1,.92,.70));light((3,-3,2.5),(0,.6,.8),240,.8,(.7,.9,.8));H=hud(('REAL DRAGONS?!',.31,RG(),.90,2.20),('REAL ONES!!',.42,Y_(2.3),2.24,3.04),('3 METERS LONG!!',.285,WE(2.),3.10,99),y=.92)
    def u(p,t):
        w=1-sm(1.9,2.2,t);k.r.location=(mix(.95,-.28,ease(t/2.1)),.75,0);k.go(t,w,sm(2.15,2.35,t)*(1-sm(3.0,3.2,t)));o=ease((t-3.05)/.45)
        tp.location=(-1.55+1.72*o,.10,.22);tb.scale=(max(.001,3.44*o),1,1)
        for i,q in enumerate(TK): q.location=(-1.5+.112*i,.095,.25) if t>3.05 and -1.5+.112*i<-1.55+3.44*o else (0,0,-9)
        for i,q in enumerate(DU): f=(t*1.3+i/14)%1;q.location=(k.r.location.x+.9*sin(i*2.4),.55,.05+.35*f) if t<2.3 else (0,0,-9);q.scale=(.05+.14*f,)*3
        titles(H,t);z=sm(1.0,2.2,t);k3=sm(2.95,3.2,t);v=mix((-1.2,-2.5,.46),(-1.15,-1.45,.95),z);camh(mix(v,(.05,-5.2,1.6),k3),mix(mix((-.25,.7,.78),(-1.35,.6,1.08),z),(.0,.6,.95),k3),28,t,.008+.05*math.exp(-abs(t-2.28)*7))
    return u
def a_roo():
    ring_();R_,h,G_=boxroo((-.02,.55,0),0);k=Komodo(None,.9);H=hud(('AND THIS ONE?',.34,WE(2.),.04,.88),('KANGAROOS THAT BOX!!',.225,RG(),.94,99),y=.98)
    def u(p,t):
        o=t>.9;R_.location=(.14*sin(t*6),.55,.12*abs(sin(t*9)));R_.rotation_euler=(0,.06*sin(t*9),.30*sin(t*4)*(not o));h.rotation_euler=(.1,0,.3*sin(t*3)*(not o))
        for q,d in G_: a=max(0,sin(t*(17 if o else 9)+(d>0)*pi));q.location=(d*.17*(1-.5*a),-.46-(.62 if o else .22)*a,1.06+.22*a)
        k.r.location=(1.45,1.7,0);k.r.rotation_euler=(0,0,0);k.go(t,.3,.5+.5*sin(t*6));titles(H,t);camh(mix((1.0,-2.2,.8),(0,-2.75,1.45),ease(t/.9)),(0,.5,1.28),27,t,.012+.05*math.exp(-abs(t-.96)*8))
    return u
def b_vs(): return D.vs(.05,1.06,.84)
def b_who(): return D.who()
def b_water():
    W_((.30,.54,.86),1.,(.80,.90,.96));clouds(18,9,5,(.97,.96,.95));s=sea_(.07);sn=mat('snd',(.84,.68,.40),.95,noise=10);ix=[]
    for d in(-1,1): e=emp((0,0,0));sph((0,0,-.10),(.78,.62,.24),sn,e,seg=30);ix.append(e)
    a=aus((-.78,1.0,.10),.5,'open',.74);b=idn((.78,1.0,.10),-.5,'open',.74);P=[palm_(-1.25,1.5,.55),palm_(1.25,1.5,.55,1)];F=[emp((0,0,-9)) for _ in range(3)];[lathe([(.001,.30),(.07,.16),(.13,0),(.14,-.1)],mat('shk',(.16,.20,.26),.5),q,18,sy=.25) for q in F];H=hud(('JUST A SCENARIO',.29,BLK(),.05,1.04),('NEIGHBORS!',.42,RDK(),1.20,1.72),('SO MUCH WATER!!',.285,BLK(),1.80,99),y=.97)
    def u(p,t):
        s.set(t);k=ease((t-1.75)/.7);x=mix(.62,1.15,k)
        for i,(c,d) in enumerate(((a,-1),(b,1))): c.root.location.x=d*x;ix[i].location=(d*x,1.05,0);P[i].location.x=d*(x+.42);on=t>1.75;(c.pose(**{('ra' if d<0 else 'la'):(2.2+.3*sin(t*10),.45),('la' if d<0 else 'ra'):(.4,.1)},le=.3,re=.3,brow=.4) if not on else c.pose(la=(2.0,-.62),ra=(2.0,-.62),le=1.5,re=1.5,brow=-.2,look=(-d*.9,0)));c.root.rotation_euler=(0,0,-d*(.25 if not on else .7));c.idle(1.);c.mouth('grin' if not on else ('open' if sin(t*9+d*1.6)>0 else 'flat'))
        for i,q in enumerate(F): a_=t*1.4+i*2.1;q.location=(.5*sin(a_),.9+.35*cos(a_),.10) if t>2.1 else (0,0,-9);q.rotation_euler=(0,-.35,a_)
        titles(H,t);camh(mix(mix((-1.0,-2.2,1.2),(0,-2.9,1.5),ease(t/1.3)),(0,-3.7,2.2),k),(0,.9,mix(1.15,1.12,k)),28,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.50),[dict(i=0,t=0,tt=[('AUSTRALIA',.35,AUT(),1.58,3.52)],kind='pawn',n=7,d=.80,ps=.85,ts=1.6,dt=.10,vals=['20,000','40,000','60,000'],tv=2.72,ns=.50,ne=3.5),dict(i=1,t=3.64,tt=[('INDONESIA',.35,IDT(),3.66,6.24)],kind='pawn',n=34,d=.36,ps=.72,ts=3.8,dt=.045,vals=['200,000','300,000','400,000+'],tv=5.24,ns=.52,ne=6.35)],(6.32,'1 : 0 INDONESIA!',.29,1))
def d_jet(): return D.count(('ROUND 2: THE SKY',.26,Y_(2.3),.05,1.70),[dict(i=1,t=0,tt=[('INDONESIA',.35,IDT(),1.78,3.90)],kind='jet',n=7,ts=2.0,dt=.13,k=1.0,org=(99,2.5,7,6.2,5.0),vals=['20','40','50'],tv=2.64,ns=.62,ne=4.0),dict(i=0,t=4.05,tt=[('AUSTRALIA',.35,AUT(),4.08,5.50),('AND STEALTH!!',.34,WE(2.),5.56,6.34)],kind='jet',n=14,ts=4.3,dt=.06,k=1.0,org=(117,-17.5,5,7.0,5.5),vals=['50','80','100'],tv=5.08,ns=.62,ne=6.4)],(6.42,'1 : 1',.70,0))
def e_sub(): return D.count(('ROUND 3: SUBMARINES',.22,Y_(2.3),.05,1.56),[dict(i=1,t=0,tt=[('INDONESIA?',.32,IDT(),1.64,2.16),('FOUR!',.56,WE(2.),2.22,2.60)],kind='sub',n=4,ts=1.5,dt=.16,k=1.5,org=(100,-10.5,4,6.4,3)),dict(i=0,t=2.72,tt=[('AUSTRALIA?',.32,AUT(),2.74,3.28),('SIX!!',.62,WE(2.),3.34,99)],kind='sub',n=6,ts=2.8,dt=.09,k=1.5,org=(118,-38.0,6,6.0,3))])
def e_hide():
    W_((.30,.54,.86),1.,(.85,.90,.92));clouds(20,10,5,(.97,.96,.95));s=sea_(.05,10);r=random.Random(9);sn=mat('snd',(.84,.68,.40),.95,noise=10);gr=mat('isg',(.09,.34,.07),.9,noise=14);I=[]
    for i in range(46): x,y=r.uniform(-5.5,5.5),r.uniform(2.6,13);k=r.uniform(.35,.8);sph((x,y,-.06),(k,k*.7,.16),sn,None,seg=16);sph((x,y,.10),(k*.6,k*.45,.24*k+.06),gr,None,seg=14)
    [palm_(x,y,.5,i) for i,(x,y) in enumerate(((-1.7,3.4),(1.8,4.0),(-.5,6.2),(3.0,6.5),(-3.3,6.4)))];sb=emp((0,0,0));q=emp((0,0,0),sb);submarine(q,.62);c=aus((0,1.0,.42),0,'flat',.56);D_=sweat(c);bn=emp((0,-.42,.34),c.head);[cyl((d*.12,-.06,0),.095,.22,BLK(),bn,(pi/2,0,0),bev=.02) for d in(-1,1)];QM=[text('?',(0,0,0),.34,RDK(),None,ext=.02) for _ in range(4)];e_=idn((1.05,3.0,.05),-.2,'grin',.55);H=hud(('HIDE AND SEEK...',.30,BLK(),.10,.84),('17,000 ISLANDS?!',.285,RDK(),.90,2.22),('GOOD LUCK, BRO!!',.28,BLK(),2.28,99),y=1.0)
    def u(p,t):
        s.set(t);sb.location=(0,.95,-.06+.04*sin(t*3));c.root.location=(0,.80,.40+.04*sin(t*3));hid(bn,t>2.2);a=.75*sin(t*3.4);(c.pose(la=(1.9,-.55),ra=(1.9,-.55),le=1.5,re=1.5,brow=-.3) if t<2.2 else c.pose(la=(.9,-.5),ra=(.9,-.5),le=1.7,re=1.7,brow=.9,look=(0,.3)));c.root.rotation_euler=(0,0,a if t<2.2 else 0);c.idle(1.);c.mouth('flat');drip(D_,t-1.2)
        for i,o in enumerate(QM): o.location=(-.9+.6*i,1.3,1.95+.12*sin(t*5+i));o.scale=(pops(t,1.1+.12*i,8)*(t<2.3) or .001,)*3
        k=ease((t-2.2)/.2);e_.root.location.z=mix(-1.4,.08,k)+.06*abs(sin(t*9))*k;e_.pose(la=(2.4+.2*sin(t*14),.4),ra=(1.3,-.6),le=.3,re=.5,brow=.4,look=(-.5,0));e_.idle(1.);e_.mouth('grin');titles(H,t);camh(mix((1.1,-2.3,.9),(0,-3.0,2.0),ease(t/1.6)),(0,1.2,mix(1.1,1.35,ease(t/1.6))),28,t,.009)
    return u
# ================================================================ STRATEGY: the holiday invasion
def plane_(p,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('plw',(.93,.94,.96),.35);y=mat('ply',(1,.66,.05),.4);f=lathe([(.01,-1.2),(.12,-1.0),(.16,-.6),(.16,.6),(.06,1.2),(.01,1.25)],w,e,20);f.rotation_euler=(-pi/2,0,0);box((0,.05,-.02),(2.2,.34,.04),w,e,bev=.01);box((0,1.05,.02),(.8,.20,.03),w,e,bev=.01);box((0,1.06,.24),(.04,.26,.42),y,e,bev=.01);[cyl((d*.5,-.12,-.09),.07,.26,y,e,(pi/2,0,0)) for d in(-1,1)];return e
def g_map():
    M=D.map();F=D.figs(M);T_=M.P(115.3,-8.6,M.top);ST=[(151,-33.8),(145,-37.6),(153,-27.5),(115.9,-31.9),(138.6,-34.8),(130.9,-12.6),(146.8,-19.3),(133.9,-23.8)];PL=[(plane_(None,.24),M.P(*ST[i%8],M.top),2.0+.16*i) for i in range(30)];pin=emp(T_);cap((0,0,0),(0,0,.42),.022,WHT(),pin);sph((0,0,.50),(.13,)*3,RG(),pin);bl=text('BALI',(0,-.05,.78),.46,WE(2.),pin,ext=.01);H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.22),('AUSTRALIA INVADES...',.24,AUT(),1.30,3.40),('EVERY YEAR!!',.38,RG(),3.46,4.12),('1.6 MILLION PEOPLE',.24,WE(2.),4.20,99));vm=(M.P(128,-17,.2),11.4,.86,0);va=(M.P(118.5,-5.5,.3),6.2,.70,.10)
    def u(p,t):
        pin.scale=(pops(t,2.4,7),)*3;pin.location.z=T_.z+.05*abs(sin(t*6));bl.rotation_euler=(pi/2,0,0)
        for i,(e,a,d) in enumerate(PL):
            f=((t-d)/1.5);b=T_+Vector((.25*sin(i*2.4),.2*cos(i*1.7),.05));q=a.lerp(b,min(max(f,0),1));h=1.1*sin(pi*min(max(f,0),1));e.location=q+Vector((0,0,h+.05)) if 0<f<1 else Vector((0,0,-9));v=b-a;e.rotation_euler=(0,0,math.atan2(v[0],-v[1]))
        for i,(c,d) in enumerate(zip(F,(-1,1))): (fists(c,t,i,d) if t<1.2 else (yes(c) if i==0 else c.pose(la=(2.4,.5+.3*sin(t*12)),ra=(2.4,.5-.3*sin(t*12)),le=.2,re=.2,brow=.5)));c.idle(1.);c.mouth('flat' if t<1.2 else 'open')
        titles(H,t);k=sm(3.0,4.4,t);v=(vm[0].lerp(va[0],k),mix(vm[1]*(1.2-.2*ease(t/1.)),va[1],k),mix(vm[2],va[2],k),mix(-.10,va[3],k));look(*v,t=t,amt=.008)
    return u
def g_bali():
    W_((.28,.56,.88),1.,(.96,.84,.66));clouds(18,9,5,(.97,.96,.95));s=sea_(.05,25.1);box((0,-.6,-.04),(20,5.6,.12),mat('snd',(.84,.68,.40),.95,noise=10),None,bev=0);[palm_(x,y,k,i) for i,(x,y,k) in enumerate(((-1.75,1.9,.95),(1.8,1.7,1.0),(-2.6,2.1,.9),(2.7,2.1,.9)))];T=[];col=((.95,.25,.45),(.10,.60,.85),(1,.70,.05),(.25,.75,.30),(.75,.30,.85))
    for i,(x,y) in enumerate(((0,.45),(-.66,1.05),(.66,1.05),(-1.2,1.8),(1.2,1.8))):
        c=aus((x,y,0),0,'grin',.90);c.gl=shades(c.head,True);r=emp((0,0,.62),c.root);tor((0,0,0),.37,.12,mat('flt%d'%i,col[i],.35),r);[sph((.37*cos(a),.37*sin(a),.06),(.06,.06,.075),WHT(),r,seg=8) for a in(0,1.57,3.14,4.71)];P=[flop(None,.85,col[(i+1)%5]) for _ in(0,1)];T.append((c,P,i,x,y))
    DU=smoke(18,(.90,.78,.55),.5);H=hud(('TO BALI!!',.52,RDK(),.08,.98),('IN FLIP FLOPS!!',.32,BLK(),1.04,99),y=.98)
    def u(p,t):
        for c,P,i,x,y in T:
            yy=y+2.6*(1-ease(t/1.1));w=t*13+i;c.root.location=(x,yy,.10*abs(sin(w)));c.root.rotation_euler=(0,.06*sin(w),0);c.pose(la=(2.5,.3+.25*sin(t*12+i)),ra=(2.5,.3-.25*sin(t*12+i)),le=.2,re=.2,brow=.3);c.idle(1.);c.mouth('open' if sin(t*11+i)>-.3 else 'grin')
            for j,(q,d) in enumerate(zip(P,(-1,1))): q.location=(x+d*.13*.9,yy-.06,.035+.10*max(0,sin(w+j*pi)));q.rotation_euler=(.35*max(0,sin(w+j*pi)),0,0)
        for i,q in enumerate(DU): f=(t*1.6+i/18)%1;q.location=(1.6*sin(i*2.4),1.5+.8*cos(i*1.3),.05+.3*f);q.scale=(.03+.07*f,)*3
        s.set(t);titles(H,t);k=sm(.96,1.15,t);camh(mix(mix((-.8,-2.3,1.0),(0,-3.2,1.55),ease(t/.9)),(.35,-2.3,.62),k),mix((0,.8,1.40),(0,.7,1.02),k),28,t,.011)
    return u
# ================================================================ PARTNERS
def h_call():
    M=D.map();a=aus(M.P(134,-25,M.top),0,'open',1.05);b=idn(M.P(114,-.4,M.top),0,'open',1.0);us=am(M.P(146.5,-22.5,M.top),0,'grin',1.0);us.gl=shades(us.head,True);[handset(c) for c in(a,b)];[lean(c,-.2) for c in(a,b,us)];H=hud(('THE PARTNERS!',.29,Y_(2.3),.06,.90),('AUSTRALIA CALLS...',.25,AUT(),.96,1.58),('AMERICA!',.46,WE(2.),1.63,2.18),('INDONESIA CALLS...',.25,IDT(),2.24,3.06),('AUSTRALIA?!',.36,RG(),3.12,99));v0=(M.P(137.5,-25.5,.9),5.6,.52,.08);v1=(M.P(114,-1,.95),4.4,.52,-.08);v2=(M.P(124.5,-13,.7),8.0,.66,.0)
    def u(p,t):
        for c,on in((a,.9<t<2.1 or t>3.3),(b,t>2.2)): c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if t<3.1 else .9,look=(0,0));c.idle(1.);c.mouth('open' if on and sin(t*15)>-.2 else 'flat')
        z=sm(1.42,1.64,t);us.root.location.z=mix(5.,M.top,z**2)+.10*abs(sin(t*8))*(t>1.7);hid(us.root,t<1.4);yes(us);us.idle(1.);us.mouth('open');titles(H,t);v=(v0[0],v0[1]*(1.3-.3*ease(t/1.)),v0[2],v0[3])
        if t>2.08: v=fly(v0,v1,(t-2.08)/.4,2.)
        if t>2.98: v=fly(v1,v2,(t-2.98)/.3,0)
        look(*v,t=t,amt=.007+.05*math.exp(-abs(t-1.66)*9)+.05*math.exp(-abs(t-3.14)*9))
    return u
def h_sign():
    room((.10,.16,.28));wd=mat('tbw',(.34,.17,.07),.5,noise=6);box((0,.55,.80),(2.1,.75,.09),wd,None,bev=.03);box((0,.25,.42),(2.0,.05,.72),wd,None,bev=.02);a=aus((-.50,1.15,0),.2,'grin',.95);b=idn((.50,1.15,0),-.2,'grin',.95);PP=[box((d*.36,.45,.86),(.34,.44,.012),PAP(),None,bev=0) for d in(-1,1)];[[cap((d*.36-.11,.56-.07*j,.872),(d*.36+.11,.56-.07*j,.872),.006,BLK(),None) for j in range(4)] for d in(-1,1)];PN=[emp((0,0,-9)) for _ in(0,1)];[cap((0,0,0),(.05,-.03,.24),.018,G(),q) for q in PN];sg=emp((0,2.1,2.42));box((0,0,0),(1.7,.05,.40),mat('frm',(.55,.34,.10),.5),sg,bev=.02);box((0,-.03,0),(1.58,.03,.30),PAP(),sg,bev=0);text('TREATY 2026',(0,-.05,-.01),.19,BLK(),sg,ext=.002);C=Conf(60,3,.8);key3((0,.9,1.5),1.35);H=hud(('THEY SIGNED...',.34,WE(2.),.08,.44),('A SECURITY TREATY!!',.235,Y_(2.3),.48,1.34),('IN 2026!!',.48,WE(2.),1.40,2.84),('TEAMMATES!!',.38,RG(),3.16,99),y=1.03)
    def u(p,t):
        o=t>2.9
        for c,d,q in((a,-1,PN[0]),(b,1,PN[1])): w=.05*sin(t*26);(c.pose(la=(.9,-.3),ra=(1.15+w,-.35),le=.9,re=.9,brow=0,look=(0,-.8)) if not o else c.pose(**{('ra' if d<0 else 'la'):(2.35,-.38),('la' if d<0 else 'ra'):(.4,.2)},le=.15,re=.15,brow=.4,look=(-d*.7,0)));c.root.rotation_euler=(0,0,-d*(.2 if not o else .5));c.root.location.z=.10*abs(sin(t*10))*o;c.idle(1.);c.mouth('smirk' if not o else 'open');q.location=(d*.36+.06+w,.42,1.0) if not o else (0,0,-9)
        C(t,2.95) if o else C(0,9);titles(H,t);k=sm(2.8,3.0,t);camh(mix(mix((.0,-.7,2.15),(0,-2.7,1.85),ease((t-.1)/1.2)),(0,-2.45,1.82),k),mix((0,.7,mix(1.1,1.72,ease(t/1.2))),(0,.9,1.86),k),27,t,.006+.05*math.exp(-abs(t-3.0)*8))
    return u
# ================================================================ PLOT TWIST: 1945
def i_45():
    W_((.16,.14,.20),.9,(.86,.52,.30));clouds(16,9,5,(.92,.66,.50));box((0,8,-.05),(30,30,.1),mat('kgr2',(.20,.20,.09),.95,noise=9),None,bev=0);[palm_(x,y,1.,i) for i,(x,y) in enumerate(((-2.3,4.2),(2.5,4.6),(-3.6,6.2),(3.9,6.6)))];cap((.62,1.7,0),(.62,1.7,3.05),.035,WHT(),None);F=emp((0,0,0));[box((.07+.09*i,0,z),(.092,.018,.20),m,F,bev=0) for i in range(8) for z,m in((.10,JM('r',REDC)),(-.10,JM('w',WHC)))];P=[(idn((x,y,0),0,'smirk',k)) for x,y,k in((-.35,.75,.98),(-1.15,1.7,.88),(1.35,2.1,.88))];light((-3,-3,4),(0,.8,1.3),460,.6,(1,.80,.55));light((3,-2.4,3),(0,.8,1.3),220,.8,(.65,.72,1));H=hud(('PLOT TWIST...',.33,Y_(2.3),.08,1.16),('1945',.62,WE(2.),1.24,2.32),('INDONESIA WANTS',.28,WE(2.),2.40,3.12),('TO BE FREE',.38,Y_(2.3),3.18,99),y=.98)
    def u(p,t):
        F.location=(.66,1.68,mix(1.25,2.80,ease((t-.9)/2.0)));[setattr(o,'location',(o.location.x,.05*sin(t*6-o.location.x*6),o.location.z)) for o in F.children]
        for i,c in enumerate(P): k=ease((t-2.3)/.4);c.pose(la=(.1,.03),ra=(mix(.1,2.3,k),mix(.03,-.45,k)),le=.1,re=mix(.1,1.6,k),brow=.3,look=(.6 if c.root.location.x<.6 else -.5,.6));c.idle(.7);c.mouth('smirk')
        titles(H,t);camh(mix((-1.0,-2.2,1.0),(.1,-3.0,1.45),ease(t/2.8)),(.05,.9,mix(1.5,1.70,ease(t/2.8))),27,t,.004)
    return u
def i_dock():
    W_((.34,.50,.68),1.,(.90,.82,.68));clouds(18,9,5,(.95,.93,.90));s=sea_(.05,12);box((0,-1.5,-.05),(20,7.2,.30),mat('qay',(.33,.31,.29),.95,noise=6),None,bev=.02);[cyl((x,1.75,.22),.12,.30,BLK(),None,bev=.03) for x in(-1.9,-.65,.65,1.9)];SH=[]
    def shp(k):
        e=emp((0,0,0));e.scale=(k,)*3;h=mat('dsh2',(.10,.11,.13),.6);r=mat('dsr2',(.45,.06,.04),.6);box((0,0,.45),(3.6,.9,.75),h,e,bev=.08);box((0,-.01,.10),(3.5,.9,.14),r,e,bev=0);box((.5,0,1.10),(1.5,.7,.62),WHT(),e,bev=.03);[cyl((.3+.5*i,0,1.72),.15,.66,mat('dfn',(.85,.45,.06),.6),e,bev=.02) for i in(0,1)];cap((-1.2,0,.8),(-1.2,0,2.0),.03,DST(),e);[box((-1.65,0,1.35+.11*(1-j)),(.42,.02,.11),m,e,bev=0) for j,m in enumerate((JM('r',REDC),JM('w',WHC),mat('fbl',(.03,.10,.45),.6)))];cap((-1.44,0,.7),(-1.44,0,1.55),.02,WHT(),e);return e
    for i,(x,y,k) in enumerate(((0,3.1,.86),(-3.1,5.2,.8),(3.1,5.4,.8),(-.6,7.4,.8),(-4.2,9.2,.8),(3.0,9.6,.8),(-1.2,11.8,.8),(5.4,12,.8),(-5.6,12.5,.8),(1.6,14,.8))): SH.append((shp(k*(1.3 if i==0 else 1.)),x,y,i))
    W=[aus((x,y,.10),0,'flat',k) for x,y,k in((0,.45,.96),(-.80,1.05,.90),(.80,1.05,.90))];cr=[box((x,1.2,.10+.2),(.42,.42,.40),OAK(),None,bev=.02) for x in(-1.55,1.55)];XX=emp((0,2.2,2.1));[cap((-.55*d,0,-.55),(.55*d,0,.55),.09,RG(),XX) for d in(-1,1)];H=hud(('AUSTRALIAN DOCK WORKERS',.19,BLK(),.05,.98),('DUTCH SHIPS...',.33,BLK(),1.02,2.04),('NOPE!!',.66,RDK(),2.10,2.62),('HUNDREDS OF SHIPS',.265,BLK(),2.68,3.54),('STUCK!!',.60,RDK(),3.60,99),y=1.02)
    def u(p,t):
        s.set(t)
        for e,x,y,i in SH: q=ease(t/1.4) if i==0 else ease((t-2.55-.05*i)/.3);e.location=((mix(3.4,x,q),y,.02+.03*sin(t*2+i)) if i==0 else (x,y,mix(-3.,.02,q)+.03*sin(t*2+i)));e.rotation_euler=(.015*sin(t*2+i),0,0)
        n=t>2.05
        for i,c in enumerate(W): (c.pose(la=(.6,-.3),ra=(.6,-.3),le=1.2,re=1.2,brow=-.2,look=(.3,.2)) if not n else cross_(c,brow=-.6,lid=.25));c.root.rotation_euler=(0,0,.10*sin(t*16)*(2.05<t<2.6));c.idle(1.);c.mouth('flat' if not n or t>2.6 else 'open')
        XX.scale=(pops(t,3.6,9),)*3;titles(H,t);k=sm(1.95,2.1,t);k2=sm(2.55,2.95,t);camh(mix(mix(mix((-1.0,-2.9,1.3),(0,-3.5,2.6),ease(t/1.1)),(0,-1.9,1.72),k),(0,-4.0,2.9),k2),mix(mix((0,.9,1.45),(0,.5,1.68),k),(0,1.6,1.52),k2),28,t,.007+.05*math.exp(-abs(t-2.12)*8)+.04*math.exp(-abs(t-3.62)*8))
    return u
# ================================================================ SERIOUS PART
def j_beach():
    W_((.08,.07,.17),.8,(.90,.45,.22));clouds(16,9,4,(.92,.52,.40));s=Sea(cy=14.0,w=44,d=24,amp=.04);box((0,-.4,-.04),(20,5.0,.12),mat('snd2',(.50,.36,.24),.95,noise=10),None,bev=0);sph((.9,26,1.6),(1.8,.1,1.8),mat('snn',(1,.50,.16),.5,emit=3.),None);[palm_(x,y,k,i) for i,(x,y,k) in enumerate(((-1.9,2.0,1.0),(2.2,2.1,.95)))];a=aus((-.42,.75,0),.2,'smirk',.95);b=idn((.42,.75,0),-.2,'smirk',.95);CO=[emp((0,0,0)) for _ in(0,1)];[(sph((0,0,0),(.13,.13,.12),mat('coc3',(.10,.38,.10),.6),e),cap((.03,0,.08),(.09,-.03,.27),.014,RED(),e)) for e in CO];light((-2.4,-2.4,3.2),(0,.8,1.2),300,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.8,1.2),200,.7,(.65,.72,1));H=hud(('GOOD NEIGHBORS',.28,WE(1.7),.62,1.98),('NOBODY NEEDS THIS WAR',.20,WE(1.7),2.04,99),y=.94)
    def u(p,t):
        s.set(t);k=ease((t-.9)/.6)
        for i,(c,d) in enumerate(((a,1),(b,-1))): c.pose(**{('ra' if d>0 else 'la'):(mix(1.0,1.5,k),mix(-.1,-.28,k)),('la' if d>0 else 'ra'):(.3,.08)},le=.9,re=.9,brow=.3,look=(d*.6,0));c.idle(1.);c.mouth('smirk');CO[i].location=(-d*mix(.30,.135,k),.28,mix(.95,1.25,k)+.01*sin(t*3+i))
        titles(H,t);camh(mix((-.5,-2.6,1.25),(.25,-2.95,1.5),ease(p)),(0,.7,1.62),27,t,.003)
    return u
def m_end(): return D.end(.78,1.52,2.62,3.24)
CUTS=[(0,a_drag,'cut'),(4.14,a_roo,'cut'),(6.44,b_vs,'whip'),(9.38,b_who,'cut'),(10.48,b_water,'cut'),(13.78,c_sold,'whip'),(20.86,d_jet,'whip'),(27.96,e_sub,'whip'),(32.02,e_hide,'cut'),(35.26,g_map,'whip'),(41.04,g_bali,'cut'),(43.76,h_call,'whip'),(47.64,h_sign,'cut'),(51.72,i_45,'cut'),(55.40,i_dock,'cut'),(59.44,j_beach,'black'),(63.30,m_end,'whip')]
END=67.7
