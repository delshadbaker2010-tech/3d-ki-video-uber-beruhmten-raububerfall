"""Episode 8: Sarajevo 1914 and the end of World War One. Light until the shots; from then on serious: no victims on screen, only symbols."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
from people import moustache
WE=lambda:mat('whe',(1,1,1),.4,emit=1.6);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);DAY=(1,.90,.74)
def sun(e=520,k=1.): light((-5,-6,8),(0,1,1),e*k*3.2,.9,DAY);light((5,-5,5),(0,1,1),300*k,2,(.55,.70,1))
def day(): W_((.16,.40,.85),1.,(.95,.90,.80));clouds(24,3,6,(.95,.95,.97))
# ---------------------------------------------------------------- cast
def franz(loc,rz=0,mood='flat',plume=True):
    c=Char(loc,rz,'plain',mood,1.05,suit=mat('ftun',(.20,.34,.50),.75));H=c.head;hair(H,mat('fhr',(.13,.06,.025),.5),1);m=mat('fmst',(.10,.045,.018),.6);[tube([(d*.02,-.375,.235),(d*.12,-.385,.225),(d*.21,-.36,.255),(d*.27,-.33,.315)],.030,m,H) for d in(-1,1)]
    tor((0,0,1.175),.135,.045,G(),c.body);[sph((0,-.268+.03*i,.80+.10*i),.017,G(),c.body,seg=10) for i in range(4)];[box((d*.285,0,1.15),(.14,.12,.025),G(),c.body) for d in(-1,1)];cap((-.20,-.17,1.10),(.19,-.215,.72),.030,mat('sash',(.60,.04,.05),.6),c.body);[sph((.12+.06*i,-.235,.99-.02*i),(.024,.012,.03),G(),c.body,seg=10) for i in range(2)]
    if plume:
        k=BLK();cyl((0,.02,.60),.335,.16,k,H,bev=.03,r2=.30);sph((0,-.30,.55),(.22,.13,.02),k,H);g=mat('plm',(.12,.42,.20),.9,noise=30)
        for i in range(16): a=i*.4;sph((.13*cos(a)*(1+i%3*.5),.02+.13*sin(a)*(1+i%3*.5),.74+.05*(i%4)),(.10,.10,.13),g,H,rot=(.4*sin(a),.4*cos(a),0),seg=12)
    return c
def sophie(loc,rz=0,mood='flat'):
    w=mat('sdr',(.88,.85,.78),.8);c=Char(loc,rz,'plain',mood,.97,suit=w);H=c.head;h=mat('shr',(.07,.03,.015),.45);hair(H,h,-1);sph((0,.10,.40),(.40,.32,.32),h,H);cyl((0,.0,.66),.55,.035,w,H,bev=.01);cyl((0,.03,.74),.27,.14,w,H,bev=.05);tor((0,.03,.69),.27,.03,mat('srb',(.55,.05,.07),.6),H);[sph((.16+.09*i,-.20+.03*i,.74),(.075,.06,.065),mat('srs',(.75,.10,.13),.7),H,seg=12) for i in range(3)];skirt(c,w,.36,.16);tor((0,0,1.18),.12,.03,w,c.body);return c
def driver_(loc,rz=0,mood='flat'):
    c=Char(loc,rz,'plain',mood,1,suit=mat('drv',(.10,.095,.085),.7));H=c.head;hair(H,mat('drh',(.30,.13,.04),.5),1);m=mat('drc',(.07,.065,.06),.6);cyl((0,.02,.60),.35,.10,m,H,bev=.02);cyl((0,.02,.69),.42,.08,m,H,r2=.38,bev=.03);sph((0,-.31,.555),(.22,.16,.022),BLK(),H);[tor((d*.13,-.31,.655),.085,.022,G(),H,(pi/2,0,0)) for d in(-1,1)];[sph((d*.13,-.31,.655),(.08,.02,.08),mat('gog',(.25,.40,.45),.08),H,seg=16) for d in(-1,1)];[sph((d*.09,-.245,.80+.13*i),.018,G(),c.body,seg=10) for d in(-1,1) for i in range(3)];return c
def youth(loc,rz=0,mood='flat',k=0,scale=.98):
    c=Char(loc,rz,'plain',mood,scale,suit=mat('yth%d'%(k%4),[(.10,.10,.11),(.16,.11,.07),(.09,.13,.13),(.18,.17,.15)][k%4],.85,noise=20));H=c.head;hair(H,mat('yh%d'%(k%3),[(.018,.012,.01),(.09,.04,.018),(.03,.018,.012)][k%3],.5),1);cap((0,-.215,.84),(0,-.165,1.1),.055,mat('ysh',(.75,.72,.64),.8),c.body)
    if k%2: m=mat('ycap%d'%(k%3),[(.12,.10,.08),(.20,.16,.11),(.08,.08,.09)][k%3],.9,noise=18);sph((0,.02,.60),(.40,.40,.13),m,H);sph((0,-.31,.555),(.21,.15,.022),m,H)
    return c
def princip(loc,rz=0): c=youth(loc,rz,'flat',2);m=mat('pmst',(.02,.012,.01),.6);tube([(-.17,-.355,.215),(-.07,-.385,.24),(.07,-.385,.24),(.17,-.355,.215)],.008,m,c.head);return c
NAT={'AUSTRIA':((.72,.62,.36),(.85,.83,.78)),'SERBIA':((.30,.33,.20),(.60,.06,.06)),'RUSSIA':((.20,.30,.16),(.75,.75,.72)),'GERMANY':((.24,.27,.27),(.02,.02,.02)),'FRANCE':((.07,.14,.42),(.70,.04,.05)),'BRITAIN':((.33,.25,.12),(.65,.05,.06))}
def nation(n,loc,rz=0,mood='flat'):
    a,b=NAT[n];c=Char(loc,rz,'plain',mood,1,suit=mat('nt'+n,a,.75));H=c.head;hair(H,mat('nh'+n,[(.10,.045,.02),(.03,.02,.015),(.36,.20,.07)][len(n)%3],.5),1);tor((0,0,1.18),.135,.04,mat('nb'+n,b,.7),c.body);[sph((0,-.268+.03*i,.80+.10*i),.017,G(),c.body,seg=10) for i in range(4)];m=mat('nc'+n,b if n in('FRANCE','SERBIA') else a,.7)
    if n in('RUSSIA','BRITAIN'): cyl((0,.02,.60),.35,.11,m,H,bev=.02);cyl((0,.02,.69),.44,.09,m,H,r2=.40,bev=.03);sph((0,-.31,.555),(.22,.16,.022),BLK(),H)
    elif n=='GERMANY': sph((0,.02,.55),(.40,.42,.30),BLK(),H);cyl((0,.02,.90),.022,.22,G(),H,r2=.004);sph((0,-.37,.62),(.08,.03,.06),G(),H,seg=12)
    else: cyl((0,.0,.64),.36,.20,m,H,bev=.02,r2=.32);sph((0,-.31,.555),(.22,.16,.022),BLK(),H)
    if n in('AUSTRIA','GERMANY','BRITAIN'): moustache(H,mat('nm'+n,(.30,.27,.23) if n=='AUSTRIA' else (.10,.05,.02),.6))
    text(n,(0,-.02,2.22),.19,WE(),c.root,ext=.006);return c
def soldier(loc,rz=0,mood='flat',k=0,helmet=True):
    m=mat('sold',(.20,.18,.11),.9,noise=18);c=Char(loc,rz,'plain',mood,1,suit=m);H=c.head;hair(H,mat('soh%d'%k,[(.10,.045,.02),(.34,.19,.06),(.02,.014,.012)][k%3],.5),1);h=mat('helm',(.13,.14,.085),.6)
    if helmet: sph((0,.02,.56),(.38,.40,.20),h,H);cyl((0,.02,.55),.52,.035,h,H,bev=.012)
    else: cyl((0,.02,.60),.35,.11,m,H,bev=.02);cyl((0,.02,.69),.43,.08,m,H,bev=.03);sph((0,-.31,.555),(.22,.16,.022),BLK(),H)
    cap((-.20,-.17,1.12),(.20,-.21,.70),.022,LEA(),c.body);tor((0,0,.62),.28,.03,LEA(),c.body).scale=(1,.84,1);return c
# ---------------------------------------------------------------- props + sets
def auto_(k=1.):
    """open 1911 touring car, front at -y; returns pivot, wheels, steering wheel"""
    e=emp();e.scale=(k,)*3;b=mat('grn',(.025,.075,.06),.18,.25);l=mat('lth',(.28,.06,.025),.45);box((0,.35,.55),(1.50,2.5,.22),b,e,bev=.06);[box((d*.74,.75,.86),(.08,1.65,.50),b,e,bev=.04) for d in(-1,1)];box((0,1.60,.90),(1.5,.10,.60),b,e,bev=.05);box((0,-1.35,.80),(1.0,1.05,.52),b,e,bev=.08);box((0,-1.90,.80),(.86,.08,.60),G(),e,bev=.03);box((0,-1.945,.80),(.70,.02,.46),DST(),e,bev=0);[box((0,-1.96,.62+.07*i),(.68,.01,.012),G(),e,bev=0) for i in range(6)]
    for y in(.15,1.25): box((0,y+.08,.74),(1.30,.55,.20),l,e,bev=.06);box((0,y+.34,.98),(1.30,.14,.46),l,e,bev=.06)
    W=[]
    for x in(-.82,.82):
        for y in(-1.35,1.20):
            w=emp((x,y,.42),e);tor((0,0,0),.36,.065,mat('tyre',(.03,.03,.03),.8),w,(0,pi/2,0));cyl((0,0,0),.08,.14,G(),w,(0,pi/2,0));[cap((0,0,0),(0,.33*cos(a),.33*sin(a)),.018,mat('spk',(.55,.30,.08),.5),w) for a in[i*pi/5 for i in range(10)]];W.append(w)
        tube([(x,-1.85,.62),(x,-1.35,.88),(x,-.85,.62),(x,-.6,.40),(x,.6,.40),(x,.85,.70),(x,1.25,.88),(x,1.65,.62)],.055,BLK(),e);sph((x*.62,-1.99,1.02),(.14,.12,.14),G(),e);sph((x*.62,-2.06,1.02),(.115,.07,.115),mat('hlm',(1,.85,.5),.2,emit=1.5),e)
    box((0,-.72,1.18),(1.25,.03,.42),mat('wsh',(.6,.75,.8),.05,alpha=.22),e,bev=0);[cap((d*.63,-.72,.95),(d*.63,-.72,1.42),.022,G(),e) for d in(-1,1)];cap((-.63,-.72,1.42),(.63,-.72,1.42),.022,G(),e);s=emp((-.33,-.42,1.10),e,(-.9,0,0));tor((0,0,0),.19,.022,WOOD(),s);[cap((0,0,0),(.18*cos(a),.18*sin(a),0),.012,G(),s) for a in(0,2.1,4.2)];return e,W,s
def ride(mf='smirk',ms='smirk',md='flat',plume=True):
    e,W,s=auto_();d=driver_((-.33,.12,.26),0,md);f=franz((.47,1.2,.44),0,mf,plume);q=sophie((-.20,1.32,.80),0,ms);[sit(c) for c in(d,f,q)]
    for c in(d,f,q): c.root.parent=e
    d.pose(la=(1.25,-.05),ra=(1.25,.0),le=.35,re=.35);return e,W,s,d,f,q
CLF=((.70,.46,.24),(.62,.30,.22),(.72,.62,.42),(.42,.50,.44),(.60,.52,.50))
def bxs(L,m,p=None):
    """many plain blocks (x,y,z centre, w,d,h) in one mesh: far faster than single boxes"""
    V=[];F=[]
    for x,y,z,w,d,h in L: n=len(V);V+=[(x+a*w/2,y+b*d/2,z+c*h/2) for c in(-1,1) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];F+=[tuple(n+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    me=bpy.data.meshes.new('bl');me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new('bl',me);lib.S.collection.objects.link(o);o.parent=p;return o
def fac(x,y,w,h,k=0,rz=0,shop=None):
    e=emp((x,y,0),None,(0,0,rz));m=mat('fc%d'%(k%5),CLF[k%5],.85,noise=3);t=mat('trm',(.78,.73,.63),.8);g=mat('fwn',(.05,.08,.11),.12);T=[(0,.46,h+.06,w+.12,1.2,.16),(0,-.02,1.95,w,.10,.09)];W=[];n=max(1,int(w/.95))
    for i in range(n):
        for j in range(int((h-2.2)/1.35)): X=(i-(n-1)/2)*w/n;Z=2.75+1.35*j;T+=[(X,-.01,Z,.50,.06,.82),(X,-.065,Z,.03,.02,.70)];W.append((X,-.035,Z,.38,.05,.70))
    bxs([(0,.5,h/2,w,1.,h)],m,e);bxs(T,t,e);bxs(W,g,e)
    if shop: box((0,-.05,1.70),(w*.92,.08,.40),mat('shs',(.05,.13,.10),.4),e,bev=.01);text(shop,(0,-.10,1.70),min(.24,w*.092),Y_(1.2),e,ext=.004);bxs([(d*w*.27,-.02,.85,w*.32,.06,1.0) for d in(-1,1)],mat('shw',(1,.72,.35),.2,emit=.6),e);bxs([(0,-.02,.70,w*.16,.06,1.4)],WOOD(),e)
    else: bxs([(0,-.03,.70,.62,.08,1.4)],WOOD(),e)
    return e
def pave(): box((0,0,-.05),(60,60,.1),mat('cob',(.30,.27,.24),.9,noise=16),None,bev=0)
def street_(dx=2.7,n=5,y0=-1,shop=False):
    day();pave();sun()
    for i in range(n):
        for d in(-1,1): fac(d*(dx+.5),y0+i*2.7,2.65,3.8+.7*((i*2+d)%3),i*2+(d>0),-d*pi/2*-1 if False else d*pi/2*-1*-1 if d<0 else pi/2*-1, None)
    [box((d*(dx-.25),y0+5,.04),(.55,16,.10),mat('kerb',(.48,.45,.40),.9),None,bev=.01) for d in(-1,1)]
def bombp(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;cyl((0,0,0),.085,.24,DST(),e,bev=.03);cap((0,0,.12),(0,0,.17),.03,G(),e);tube([(0,0,.17),(.03,0,.23),(.08,0,.26)],.010,mat('fus',(.6,.5,.35),.9),e);s=sph((.08,0,.26),.03,mat('spk_',(1,.7,.2),.4,emit=14),e,seg=10);return e,s
def newsheet(head,l2,k=1.):
    e=emp((0,0,.02));e.scale=(k,)*3;box((0,0,0),(1.7,2.2,.012),mat('newsp',(.74,.71,.62),.9),e,bev=0);T=lambda s,y,z,x=0,m=None:text(s,(x,y,.010),z,m or BLK(),e,(0,0,0),.002);T('SARAJEVO NEWS',.90,.15);box((0,.78,.008),(1.5,.012,.003),BLK(),e,bev=0);T(head,.60,.22);T(l2,.38,.15);return e,T
def treesn(n=16,y0=2,seed=2,c=(.05,.15,.05)):
    r=random.Random(seed);m=mat('fir',c,.95)
    for i in range(n): x=r.uniform(-9,9);y=r.uniform(y0,y0+8);h=r.uniform(3,5.5);cyl((x,y,.4),.12,.9,WOOD(),v=10);[cyl((x,y,.7+h*.24*j+h*.18),.95-.24*j,h*.42,m,None,v=14,r2=.03) for j in range(3)]
# ================================================================ HOOK
def a_turn():
    street_(3.6,5,1);e,W,s,d,f,q=ride('open','open','open');P=box((1.05,-.3,1.2),(.07,.07,2.4),DST());box((1.05,-.36,2.3),(1.35,.06,.62),mat('sgr',(.65,.03,.02),.5),None,bev=.03);text('WRONG WAY',(1.05,-.41,2.3),.20,WE(),ext=.004);dst=mat('dstm',(.62,.56,.48),1,alpha=.55);D=[sph((0,0,-9),.2,dst,seg=12) for _ in range(12)]
    def u(p,t):
        k=ease(t/.95);e.location=mix((-3.4,5.2,0),(-.45,.9,0),k);e.rotation_euler=(.05*sin(t*22)*(t>.8)*math.exp(-(t-.8)*3) if t>.8 else 0,.05*(1-k),-1.15*(1-k)+.10);[setattr(w,'rotation_euler',(9*k,0,0)) for w in W];s.rotation_euler=(-.9,0,2.6*(1-k))
        for i,o in enumerate(D): a=max(0,t-.45-.03*i);o.location=(-2.2+.30*i-.6*a,2.4+.10*i,.12+.35*a) if a>0 else (0,0,-9);o.scale=(.10+.30*a,)*3
        for i,c in enumerate((d,f,q)): c.pose(la=(1.25,-.05) if i==0 else (2.4*k,.2),ra=(1.25,0) if i==0 else (2.2*k,.2),le=.35,re=.35,head=(.0,0,.12*sin(t*9+i)),brow=.35,browz=.05);c.idle(1.);c.wide(1.2);c.mouth('open')
        camh(mix((.9,-5.0,1.7),(.35,-4.0,1.7),ease(t/1.1)),(.1,.2,1.45),24,t,.02+.10*math.exp(-abs(t-.95)*7))
    return u
def a_joke():
    street_(3.6,4,2);e,W,s,d,f,q=ride('flat','flat','sad')
    def u(p,t): d.pose(la=(1.25,-.05),ra=(1.25,0),le=.35,re=.35,head=(.05,0,0),look=(.9*(1 if t<.4 else -1),0),brow=.35,browz=.04);d.idle(1.);d.wide(1.2);[(c.pose(head=(.05,0,0),lid=.35,brow=-.45),c.idle(1.)) for c in(f,q)];camh(mix((-.3,-3.2,1.85),(-.33,-2.35,1.85),ease(p*1.4)),(-.33,.1,1.72),27,t,.006)
    return u
# ================================================================ THE VISIT
def b_city():
    day();sun(700);box((0,0,-.05),(60,60,.1),mat('hillg',(.16,.26,.09),.95,noise=2));[sph((x,17,-1.),(7,4,h),mat('hl%d'%i,(.12+.03*i,.24,.10),.95),None) for i,(x,h) in enumerate(((-7,6.),(1,5.),(8,6.8)))];r=random.Random(4);rf=mat('roof',(.52,.16,.07),.85)
    for i in range(46):
        x=r.uniform(-6,6);y=r.uniform(5,12.5);w=r.uniform(.6,1.0);h=r.uniform(.6,1.3);z=max(0,(y-8)*.34);box((x,y,z+h/2),(w,w,h),mat('fc%d'%(i%5),CLF[i%5],.85,noise=3),None,bev=0);cyl((x,y,z+h+.18),w*.80,.36,rf,None,(0,0,pi/4),v=4,r2=.05);[box((x+d*w*.22,y-w/2-.01,z+h*.6),(.14,.02,.22),mat('fwn',(.05,.08,.11),.12),None,bev=0) for d in(-1,1)]
    box((0,3.4,.01),(40,2.0,.04),mat('riv',(.10,.24,.24),.1),None,bev=0);st=mat('brd',(.62,.55,.44),.85,noise=4);box((0,3.4,.62),(.95,2.6,.14),st,None,bev=.02);[cyl((0,3.4+.62*i,.30),.46,.6,st,None,(0,pi/2,0),v=20).__setattr__('scale',(.5,.12,2.0)) for i in(-1,0,1)]
    for x,y in((-2.2,6.2),(2.7,7.2)): cyl((x,y,1.5),.13,3.,WHT(),v=16);cyl((x,y,2.55),.21,.10,WHT(),v=16);cyl((x,y,3.3),.15,.7,mat('mnr',(.20,.34,.30),.5),v=16,r2=.01);box((x+.8,y+.1,.6),(1.0,1.0,1.2),WHT(),None,bev=.02);sph((x+.8,y+.1,1.2),(.52,.52,.42),mat('mnr'),None)
    T=text('1914',(0,4.6,4.4),1.35,WE(),ext=.06)
    def u(p,t): T.scale=(ease((t-.34)*6) or .001,)*3;camh(mix((1.4,-3.0,2.6),(0,-1.2,2.3),ease(p)),(0,5,2.45),25,t,.012)
    return u
def b_franz():
    day();pave();sun();[fac(-4+2.7*i,5,2.65,4+.6*(i%2),i) for i in range(4)];c=franz((0,.2,0),0,'flat');g=mat('gd',(.60,.56,.50),.8)
    for d in(-1,1):
        for i in range(3): k=soldier((d*(1.15+.05*i),.9+1.3*i,0),-d*.9,'flat',i,False);k.pose(ra=(2.55,.25),re=1.2) if d<0 else k.pose(la=(2.55,.25),le=1.2)
    box((0,1,.006),(1.5,9,.012),mat('rcp',(.50,.02,.03),.9),None,bev=0);T=text('NEXT EMPEROR',(0,-.35,.62),.20,Y_(2),ext=.01)
    def u(p,t): c.walk(t,1.3,.28,la=(.2,.1),ra=(1.9*ease((t-.7)/.4),.1),re=.9+.4*sin(t*7),head=(-.04,0,.08*sin(t*2)),browz=.02);c.root.location.y=1.1-.55*p*2;c.live(t);c.mouth('smirk' if t>1.4 else 'flat');T.scale=(ease((t-2.15)*7) or .001,)*3;T.location=(0,-1.2,.62);camh(mix((.55,-3.4,1.2),(.1,-3.3,1.6),ease(p)),(0,.2,1.45),27,t,.010)
    return u
def b_car():
    street_(3.4,6,1);e,W,s,d,f,q=ride();C_=[youth((dd*2.35,1.2+1.5*i,0),-dd*1.1,'grin',i+(dd>0)) for i in range(3) for dd in(-1,1)]
    def u(p,t): e.location=(0,2.2-1.5*p,.02*abs(sin(t*14)));[setattr(w,'rotation_euler',(t*5,0,0)) for w in W];f.pose(la=(2.5,.35),le=.5+.4*sin(t*9),ra=(.6,.1),head=(0,0,.25));f.live(t);q.pose(ra=(2.4,.35),re=.6+.4*sin(t*8+1),la=(.6,.1),head=(0,0,-.25));q.live(t);d.live(t);[(c.pose(la=(2.6,.3),ra=(2.6,.3),le=.3*sin(t*9+i),re=.3*sin(t*9+i)),c.live(t+i)) for i,c in enumerate(C_)];camh(mix((1.5,-4.4,2.1),(.6,-3.9,2.0),ease(p)),(0,1.4,1.35),25,t,.012)
    return u
def b_news():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,4,.1),WOOD());e,T=newsheet('ROYAL VISIT!','FULL ROUTE INSIDE');m=mat('mpp',(.62,.66,.52),.9);box((0,-.38,.009),(1.5,1.15,.004),m,e,bev=0);[box((x,-.38,.012),(.03,1.15,.003),mat('mst',(.85,.82,.74),.9),e,bev=0) for x in(-.45,.05,.5)];[box((0,y,.012),(1.5,.03,.003),mat('mst'),e,bev=0) for y in(-.1,-.62)];tube([(-.75,-.80,.013),(-.2,-.76,.013),(.3,-.82,.013),(.75,-.78,.013)],.05,mat('riv',(.10,.24,.24),.1),e).scale=(1,1,.1);R_=RED();pts=[(-.68,-.62),(-.45,-.62),(-.20,-.62),(.05,-.62),(.05,-.36),(.05,-.10),(.28,-.10),(.50,-.10),(.68,-.10)];D=[sph((x,y,.02),(.040,.040,.012),R_,e,seg=14) for x,y in pts];X=text('X',(.68,-.10,.03),.22,R_,e,(0,0,0),.006);light((-1.4,-1.2,2.2),(0,0,0),85,.2,WARM);light((1.4,.8,1.8),(0,0,0),30,.3,COOL)
    def u(p,t): a=ease(t/.35);e.rotation_euler=(0,0,(1-a)*6+.05);e.scale=(.2+.8*a,)*3;[hid(o,t<.55+.08*i) for i,o in enumerate(D)];hid(X,t<1.25);camh(mix((.2,-1.4,2.6),(.05,-1.2,1.9),ease(p)),mix((0,0,0),(.05,-.25,0),ease(p)),25,t,.006)
    return u
def crowd_(y=2.2,n=7,sm='grin'): return [youth((-2.7+.9*i,y+.35*(i%2),0),0,sm,i+1) for i in range(n)]
def c_six():
    day();pave();sun();[fac(-5.4+2.7*i,4.2,2.65,4+.6*(i%2),i) for i in range(5)];C_=crowd_(2.3);A=[youth((-1.55+.62*i,.5+.22*((i*2)%3),0),0,'flat',i) for i in range(6)];M=[cyl((0,0,-9),.13,.26,RG(),None,(pi,0,0),v=4,r2=.01) for _ in A]
    def u(p,t):
        [(c.pose(la=(2.4,.3),ra=(2.4,.3)),c.live(t+i)) for i,c in enumerate(C_)]
        for i,(c,m) in enumerate(zip(A,M)): c.pose(la=(.3,-.1),ra=(.3,-.1),le=1.0,re=1.0,look=(.8*sin(t*3+i*1.7),0),brow=-.35,head=(.05,0,.15*sin(t*2+i)));c.idle(1.);a=t-.35-.16*i;m.location=(c.root.location.x,c.root.location.y-.1,2.32+.06*sin(t*7+i)+1.2*max(0,1-a*5)) if a>0 else (0,0,-9)
        camh(mix((-1.3,-4.4,1.3),(1.0,-4.2,1.6),ease(p)),(0,.6,1.42),24,t,.010)
    return u
def c_freeze():
    day();pave();sun();[fac(-2.7+2.7*i,4.2,2.65,4+.6*(i%2),i) for i in range(3)];crowd_(2.3);c=youth((0,.2,0),0,'sad',1);i_=mat('ice',(.55,.80,.95),.05,alpha=.35);I=box((0,.2,1.0),(1.25,1.0,2.15),i_,None,bev=.10);S_=[cyl((x,-.28,.06+h/2),.07,h,i_,None,v=6,r2=.01) for x,h in((-.55,.35),(-.3,.22),(.35,.30),(.6,.42))]
    def u(p,t): k=ease((t-.40)*7);j=(1-k)*.03;c.root.location.x=j*sin(t*70);c.pose(la=(.5,-.1),ra=(.5,-.1),le=1.1,re=1.1,brow=.4,browz=.05,look=(0,0));c.idle(1.);c.wide(1.25);hid(I,k<.05);I.scale=(1,1,k or .01);I.location.z=1.05*k;[hid(o,k<.9) for o in S_];camh(mix((.3,-3.2,1.5),(0,-2.7,1.5),ease(p)),(0,.1,1.25),25,t,.008)
    return u
def c_throw():
    day();pave();sun();[fac(-2.7+2.7*i,4.2,2.65,4+.6*(i%2),i) for i in range(3)];C_=crowd_(2.3);c=youth((0,.4,0),0,'flat',3);b,s=bombp(None,1.5);K=light((0,0,0),(0,0,0),14,.05,(1,.6,.2),'POINT')
    def u(p,t):
        a=ease((t-.55)/.22);c.pose(ra=(-1.2+3.6*a,.15),re=.9-.8*a,la=(1.1-.9*a,.2),lean=-.12+.35*a,brow=-.45);c.idle(1.);[(x.pose(),x.live(t+i)) for i,x in enumerate(C_)];q=max(0,t-.68)/.85;b.location=mix((.50,.95,1.75),(.05,-2.6,1.72),min(q,1));b.location.z+=(.55*4*q*(1-q) if q<1 else 0);b.rotation_euler=(t*8*(q>0),t*3*(q>0),0);s.scale=(.03+.012*sin(t*50),)*3;K.location=b.location;camh((.35-.3*p,-3.4,1.55),mix((0,.3,1.45),(.02,.2,1.55),p),24,t,.012)
    return u
def c_bounce():
    street_(3.6,5,2);e,W,s,d,f,q=ride('open','open','flat');b,sp=bombp(None,1.6);e.location=(0,0,0);T=text('BOING!',(.95,.6,2.95),.36,Y_(2.2),None,(pi/2,0,0),.012);T.rotation_euler=(pi/2,-.2,0)
    def u(p,t):
        h=.30;q_=t/h if t<h else (t-h)/.8;b.location=mix((-1.9,-1.2,3.0),(.0,1.9,1.45),q_) if t<h else Vector(mix((.0,1.9,1.45),(1.2,5.0,.4),q_))+Vector((0,0,2.6*4*q_*(1-q_)*.6 if q_<1 else 0));b.rotation_euler=(t*14,t*9,0);[setattr(w,'rotation_euler',(t*5,0,0)) for w in W]
        for i,c in enumerate((f,q)): c.pose(la=(1.9,.2),ra=(1.9,.2),le=1.3,re=1.3,head=(-.15*(t>h),0,(-.5 if t<h else .4)),brow=.4,browz=.05);c.idle(1.);c.wide(1.25)
        T.scale=(ease((t-h)*9) or .001,)*3;camh(mix((.8,-3.9,2.2),(.4,-3.4,2.3),ease(p)),(0,1.2,1.75),25,t,.02+.05*math.exp(-abs(t-h)*9))
    return u
def c_boom():
    street_(3.6,7,2);e,W,s,d,f,q=ride('open','open','open');F=mat('exp',(1,.45,.08),.5,emit=5);Sm=mat('exs',(.30,.28,.27),1);r=random.Random(3);B=[(sph((0,0,0),1,F if i%2 else Sm,seg=16),r.uniform(-1,1),r.uniform(-.6,.6),r.uniform(0,1.4),r.uniform(.35,.75)) for i in range(20)];K=light((0,6.2,1.5),(0,0,1),0,.4,(1,.55,.2),'POINT')
    def u(p,t):
        a=ease(t/.28);K.data.energy=2600*math.exp(-t*3.)
        for i,(o,x,y,z,k) in enumerate(B): o.location=(x*a*1.7,7.+y*a,.6+z*a*1.5+.9*t);o.scale=(k*a*(1+.4*t)*(1 if i%2==0 else max(.01,1-t*.9))+.001,)*3
        e.location=(0,-.3*t,0);[setattr(w,'rotation_euler',(t*7,0,0)) for w in W]
        for i,c in enumerate((d,f,q)): c.pose(la=(1.25,0) if i==0 else (2.0,.15),ra=(1.25,0) if i==0 else (2.0,.15),le=.4 if i==0 else 1.6,re=.4 if i==0 else 1.6,lean=.25*a,head=(.2*a,0,0),brow=.4,browz=.05);c.idle(1.);c.wide(1.2)
        camh(mix((.6,-4.3,1.9),(.2,-4.6,2.0),ease(p)),(0,1.6,1.65),24,t,.02+.14*math.exp(-t*3.5),roll=.04*sin(t*30)*math.exp(-t*3))
    return u
# ================================================================ PLAN FAILED
def d_poison():
    day();pave();sun();[fac(-2.7+2.7*i,4.2,2.65,4+.6*(i%2),i+2) for i in range(3)];c=youth((0,.2,0),0,'flat',3);gt=mat('grt',(.45,.44,.42),.9);X=text('X',(.0,-.55,2.35),.62,RG(),ext=.03);T=text('FAILED',(0,-.55,2.35),.34,RG(),ext=.02);X.hide_render=True
    def u(p,t): a=ease(t/.3)*(1-ease((t-.85)/.25));c.pose(ra=(2.0*a+.2,-.25*a),re=2.0*a+.2,la=(.3,.2),head=(-.12*a,0,0),brow=-.2 if t<1.2 else .35,browz=.05*(t>1.4),look=(0 if t<1.4 else .8*sin(t*7),.2));c.idle(1.);c.mouth('flat' if t<1.35 else 'sad');T.scale=(ease((t-1.72)*8) or .001,)*3;camh(mix((.25,-2.7,1.6),(0,-2.2,1.65),ease(p)),(0,.1,1.68),27,t,.008)
    return u
def d_river():
    day();sun();box((0,2,-.30),(30,7.0,.1),mat('rbed',(.34,.30,.22),.95,noise=5));w=box((0,1.4,-.02),(30,4.6,.03),mat('rwa',(.10,.26,.26),.06,alpha=.75),None,bev=0);st=mat('quay',(.55,.49,.40),.9,noise=5);box((0,4.0,.55),(30,.8,1.5),st,None,bev=.02);[bxs([(-9+1.2*i,3.58,.15+.42*j,1.12,.04,.38) for i in range(16) for j in range(3) if (i+j)%2==k],mat('quay%d'%k,((.60,.53,.43),(.50,.44,.36))[k],.9)) for k in(0,1)];[fac(-5.4+2.7*i,5.4,2.65,4.4+.6*(i%2),i) for i in range(5)];box((0,-1.6,-.10),(30,1.6,.3),mat('bank',(.24,.32,.12),.95,noise=6));c=youth((0,3.2,1.3),0,'open',3);R_=[tor((0,1.4,.0),1,.02,mat('rip',(.7,.85,.85),.1),None) for _ in range(3)];D=[sph((0,0,-9),.05,mat('drp',(.55,.80,.85),.05),seg=10) for _ in range(18)];rr=random.Random(5);V=[(rr.uniform(-1.5,1.5),rr.uniform(-1.2,.6),rr.uniform(1.8,3.6)) for _ in D];T=text('ANKLE DEEP',(0,.6,2.35),.32,WE(),ext=.012);b=mat('ark',(.8,.8,.8),.5)
    def u(p,t):
        k=min(1,t/.55);z=1.3+1.1*4*k*(1-k)*.55-1.42*k*k;c.root.location=(0,3.2-1.9*k,z if k<1 else -.13);c.pose(la=(2.7 if k<1 else .2+1.5*ease((t-1.4)/.2),.35),ra=(2.7 if k<1 else .2+1.5*ease((t-1.4)/.2),.35),le=.2 if k<1 else 1.3*ease((t-1.4)/.2),re=.2 if k<1 else 1.3*ease((t-1.4)/.2),head=(.35*ease((t-.8)/.2)*(1-ease((t-1.4)/.2)),0,0),look=(0,-.7*(.8<t<1.45)),brow=.3,browz=.04);c.idle(1.);c.wide(1.15);c.mouth('open' if k<1 else 'sad')
        a=t-.55
        for i,o in enumerate(R_): q=a-.18*i;o.scale=(.3+1.5*q,.2+1.1*q,1) if 0<q<1.6 else (.001,)*3;o.location=(0,1.3,.005)
        for o,v in zip(D,V): zz=v[2]*a-4.9*a*a;o.location=(v[0]*a,1.3+v[1]*a,.05+zz) if a>0 and zz>-.05 else (0,0,-9)
        T.scale=(ease((t-1.15)*7) or .001,)*3;camh(mix((.7,-3.6,1.5),(0,-3.0,1.4),ease(p)),(0,1.4,1.15),25,t,.012+.05*math.exp(-abs(a)*8))
    return u
def d_home():
    street_(3.2,6,0);A=[youth((-1.3+.65*i,1.+.5*(i%2),0),pi,'flat',i) for i in range(5)];T=text('PLAN FAILED',(0,3.6,3.1),.52,RG(),ext=.02);O=text('GO HOME',(0,.0,.50),.0001,WE())
    def u(p,t): [(c.walk(t+i*.2,1.25,.45,head=(.28,0,.05*sin(t*3+i))),setattr(c.root.location,'y',.6+.5*(i%2)+.9*t)) for i,c in enumerate(A)];T.scale=(ease((t-.30)*7) or .001,)*3;camh(mix((.6,-3.6,1.5),(0,-3.2,1.9),ease(p)),(0,2,1.62),25,t,.012)
    return u
def e_wrong():
    day();pave();sun();b=mat('hsp',(.80,.77,.70),.85);box((1.0,4.6,2.5),(4.6,1.4,5.),b,None,bev=0);[box((-.6+1.05*i,3.88,1.6+1.5*j),(.55,.06,.85),mat('fwn',(.05,.08,.11),.12),None,bev=0) for i in range(4) for j in range(3)];r_=mat('rdc',(.75,.03,.02),.5,emit=.5);box((.95,3.84,4.15),(.22,.10,.75),r_,None);box((.95,3.83,4.15),(.75,.10,.22),r_,None);text('HOSPITAL',(.95,3.80,2.35),.42,mat('hst',(.10,.14,.20),.6),ext=.02);c=franz((-.45,.3,0),.15,'flat');o=soldier((.75,.55,0),-.7,'sad',0,False);N=text('NEW PLAN!',(0,-.2,2.55),.30,Y_(2),ext=.012)
    def u(p,t): a=ease((t-.45)/.25);c.pose(la=(1.75*a,.35*a),le=.1,ra=(.4,.1),re=.6,head=(0,0,-.45+.1*a),brow=-.2);c.live(t);c.talk(t);o.pose(la=(.8,-.2),ra=(.8,-.2),le=1.1,re=1.1,head=(0,.08*sin(t*5),.1),brow=.3);o.live(t);N.scale=(ease((t-.75)*7) or .001,)*3;camh(mix((.4,-3.7,1.4),(.1,-3.2,1.55),ease(p)),(.12,.8,1.65),25,t,.010)
    return u
def e_driver():
    street_(3.4,5,2);e,W,s,d,f,q=ride('smirk','smirk','flat');Q=[text('?',(-.33+.38*(i-1),-.1,2.62+.12*(i%2)),.36,Y_(2),ext=.02) for i in range(3)];N=[text('LA LA',(.6,-.2,2.35),.20,WE(),ext=.004)]
    def u(p,t): e.location=(0,.3,.012*abs(sin(t*16)));[setattr(w,'rotation_euler',(t*5,0,0)) for w in W];d.pose(la=(1.25,-.05),ra=(1.25+.0,0),le=.35+.15*sin(t*8),re=.35-.15*sin(t*8),head=(0,.14*sin(t*6),0),lid=.25);d.live(t);d.mouth('open' if sin(t*9)>.3 else 'smirk');f.live(t);q.live(t);N[0].location=(.55+.05*sin(t*5),-.2,2.40+.10*t);hid(N[0],t>1.6);[(setattr(o,'scale',(ease((t-1.65-.12*i)*8) or .001,)*3),setattr(o,'rotation_euler',(pi/2,.25*sin(t*5+i),0))) for i,o in enumerate(Q)];camh(mix((.35,-3.6,1.9),(-.15,-3.0,1.9),ease(p)),(-.1,.5,1.85),26,t,.012)
    return u
# ================================================================ THE CORNER
def f_right():
    """table-top street plan: planned route straight on, the car turns right"""
    W_((.03,.03,.04),.5);box((0,0,-.10),(7,6,.1),WOOD());box((0,0,-.02),(3.4,4.4,.06),mat('brdp',(.50,.46,.38),.9),None,bev=.02);r=random.Random(2)
    for x0,x1 in((-1.6,-.62),(.05,1.6)):
        for y0,y1 in((-2.1,-.42),(.10,2.1)):
            nx=max(1,round((x1-x0)/.42));ny=max(1,round((y1-y0)/.42));[box((x0+(i+.5)*(x1-x0)/nx,y0+(j+.5)*(y1-y0)/ny,.16),(.34,.34,r.uniform(.22,.42)),mat('fc%d'%((i+j*2)%5),CLF[(i+j*2)%5],.85,noise=3),None,bev=.01) for i in range(nx) for j in range(ny)]
    g=mat('gar',(.15,1,.35),.4,emit=1.6);[box((-.285,-1.9+.34*i,.02),(.05,.20,.01),g,None,bev=0) for i in range(12)];X=text('X',(1.15,-.16,.10),.42,RG(),None,(0,0,0),.02);e,W,s=auto_(.17);light((-2,-2,4),(0,0,0),230,.4,WARM);light((2,2,3),(0,0,0),80,.4,COOL)
    def u(p,t): k=ease(t/.55);q=ease((t-.5)/.6);e.location=(-.285+.85*q,-1.5+1.34*k,.02);e.rotation_euler=(0,0,pi-1.571*ease((t-.42)/.35));X.scale=(ease((t-.76)*8) or .001,)*3;camh(mix((.3,-3.2,4.1),(.2,-2.2,3.5),ease(p)),(.05,-.15,0),25,t,.012)
    return u
def corner():
    day();pave();sun();fac(-2.15,3.0,3.2,4.6,0,0,'DELIKATESSEN');fac(2.9,3.0,2.65,5.0,3);fac(.35,8.5,3.2,4.4,2);[fac(-.55-.5,4.6+2.7*i,2.65,4.6,i,pi/2) for i in range(1)];box((-2.2,2.6,.04),(3.4,.7,.10),mat('kerb',(.48,.45,.40),.9),None,bev=.01)
def f_stop():
    street_(3.6,5,2);e,W,s,d,f,q=ride('flat','flat','flat');T=text('OOPS',(0,-.4,2.85),.50,RG(),ext=.02)
    def u(p,t): a=ease((t-.35)/.15);e.location=(0,.9-.6*ease(t/.4)+.35*ease((t-1.0)/.8),0);e.rotation_euler=(.045*sin((t-.35)*20)*math.exp(-(t-.35)*4) if t>.35 else 0,0,0);d.pose(la=(1.25,-.05),ra=(1.25,0),le=.35,re=.35,head=(0,0,.9*ease((t-.95)/.25)),brow=.35,browz=.05,look=(0,0));d.idle(1.);d.wide(1.2);d.mouth('sad' if t<.9 else 'open');[(c.pose(lean=.25*a*math.exp(-max(0,t-.4)*3),ra=(1.5,.0) if i==0 else (.3,.1),head=(0,0,.0),brow=-.4,lid=.2),c.idle(1.),c.talk(t) if i==0 else 0) for i,c in enumerate((f,q))];T.scale=(ease((t-.42)*8) or .001,)*3;camh(mix((.7,-4.1,1.8),(.2,-3.4,1.9),ease(p)),(-.05,.6,1.78),25,t,.012+.07*math.exp(-abs(t-.38)*8))
    return u
def f_corner():
    corner();e,W,s,d,f,q=ride('flat','flat','sad');e.location=(1.35,2.6,0);e.rotation_euler=(0,0,-.35);c=princip((-.75,-.6,0),2.75)
    def u(p,t): c.pose(la=(.05,.08),ra=(.05,.08),head=(0,0,-.25*ease((t-1.4)/.5)));c.idle(1.);d.pose(la=(1.25,-.05),ra=(1.25,0),le=.35,re=.35,head=(0,0,.6*sin(t*2)),brow=.3);[x.live(t+i) for i,x in enumerate((d,f,q))];camh(mix((.9,-5.4,2.1),(-.55,-3.5,1.75),ease(p)),mix((.4,1.4,1.4),(.15,1.4,1.35),ease(p)),25,t,.006)
    return u
def f_princip():
    corner();c=princip((0,-.2,0),.10);light((1.6,-1.6,1.5),(0,-.2,1.6),30,.2,(1,.5,.25))
    def u(p,t): c.pose(la=(.05,.08),ra=(.05,.08),brow=-.12,look=(.55*ease((t-1.9)/.3),0),head=(.03,0,.10*ease((t-1.9)/.5)));c.idle(1. if not 1.1<t<1.22 else 0);camh(mix((.25,-2.9,1.6),(0,-1.75,1.62),p),(0,-.2,1.60),29,0,0)
    return u
def g_doves():
    W_((.30,.33,.40),.8,(.66,.66,.68));clouds(20,2,8,(.62,.63,.68));m=mat('dov',(.75,.76,.80),.8);r=random.Random(7);B=[]
    for i in range(16): e=emp();sph((0,0,0),(.07,.17,.07),m,e,seg=14);sph((0,-.17,.05),.055,m,e,seg=12);w=[emp((0,0,.03),e) for _ in(0,1)];[box((d*.17,.02,0),(.32,.15,.02),m,w[d>0],bev=.01) for d in(-1,1)];B.append((e,w,r.uniform(-1,1),r.uniform(.6,1.6),r.uniform(1.3,2.6),r.random()*6))
    pave();[fac(-6+3*i,6.,3.0,2.6+.5*(i%2),i,0) for i in range(5)];light((-3,-4,6),(0,1,2),240,1,(.85,.9,1))
    def u(p,t):
        for e,w,x,y,v,f in B: q=t*1.6;e.location=(x*(.5+1.3*q),2+y*.5-.4*q,.2+v*q);e.rotation_euler=(-.5,0,-x*.7);[setattr(o,'rotation_euler',(0,d*.9*sin(t*32+f),0)) for o,d in zip(w,(1,-1))]
        camh((0,-4.4,1.2),(0,1.5,2.0+.5*p),24,t,.02)
    return u
def g_hat():
    W_((.10,.11,.14),.6);pave();sun(120);e=emp((-.28,.1,.0),None,(0,.0,.4));k=BLK();cyl((0,.0,.10),.335,.18,k,e,bev=.03,r2=.30);g=mat('plm',(.12,.42,.20),.9,noise=30);F=[]
    for i in range(16): a=i*.4;o=sph((.13*cos(a)*(1+i%3*.5),.13*sin(a)*(1+i%3*.5),.24+.05*(i%4)),(.10,.10,.13),g,e,rot=(.4*sin(a),.4*cos(a),0),seg=12);F.append(o)
    b=emp((.42,-.12,.06),None,(0,0,.5));gr=mat('stem',(.08,.25,.06),.8);[cap((.0,-.05+.03*i,.0),(.42,-.12+.07*i,.02+.02*(i%2)),.012,gr,b) for i in range(5)];[sph((-.05-.05*(i%2),-.12+.07*i,.05+.05*(i%3)),(.085,.085,.075),[mat('srs',(.75,.10,.13),.7),WHT()][i%2],b,seg=16) for i in range(6)];light((-1.5,-1.2,2.4),(0,0,.1),60,.25,(1,.86,.70));P=[(sph((0,0,0),(.035,.05,.008),mat('srs'),seg=10),i) for i in range(7)]
    def u(p,t): [(setattr(o,'location',(.9-.25*i+.2*sin(t*1.5+i),-.3+.12*i,max(.01,1.5-.35*t+.1*i))),setattr(o,'rotation_euler',(t+i,t*1.3,0))) for o,i in P];[setattr(o.rotation_euler,'x',.06*sin(t*3+i)) for i,o in enumerate(F)];camh(mix((.3,-1.9,.95),(0,-2.7,1.5),p),(.05,0,.14),27,0,0)
    return u
# ================================================================ EUROPE
MSG=[('AUSTRIA','THIS IS YOUR FAULT!',0),('SERBIA','WHAT??',1),('RUSSIA','LEAVE SERBIA ALONE',0),('GERMANY','AUSTRIA, I GOT YOU',1),('FRANCE','I\'M WITH RUSSIA',0),('BRITAIN','OK THAT\'S IT',1)]
def phone_(first,times):
    W_((.02,.024,.04),.6);floor((.05,.06,.09),.25);box((0,4,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));e=emp((0,0,1.55));box((0,.06,0),(1.72,.14,3.05),BLK(),e,bev=.12);box((0,-.02,0),(1.58,.03,2.86),mat('scrn',(.035,.05,.075),.3,emit=.5),e,bev=.08);box((0,-.045,1.20),(1.56,.02,.40),mat('hdr',(.03,.16,.15),.4,emit=.7),e,bev=.02);text('EUROPE 1914',(0,-.07,1.25),.165,WE(),e,ext=.002);text('6 MEMBERS',(0,-.07,1.09),.075,mat('ghd',(.5,.8,.75),.4,emit=1.2),e,ext=.002);B=[]
    for i,(n,m,s) in enumerate(MSG[first:first+len(times)]):
        x=(-.13,.13)[s];q=emp((x,-.05,.70-.50*i),e);box((0,0,0),(1.20,.03,.40),mat('bb%d'%s,((.12,.15,.20),(.02,.26,.17))[s],.5,emit=.7),q,bev=.012);text(n,(0,-.03,.105),.092,mat('nmc%d'%(i%3),((1,.55,.2),(.4,.8,1),(1,.85,.3))[i%3],.4,emit=1.7),q,ext=.002);text(m,(0,-.03,-.06),min(.115,1.72/len(m)),WE(),q,ext=.002);B.append(q)
    light((-2,-3,3.6),(0,.0,1.5),170,.4,(1,.9,.8));light((2.4,-2.2,2.4),(0,0,1.5),90,.4,COOL)
    def u(p,t): j=max([math.exp(-(t-x)*12) if t>x else 0 for x in times]);e.rotation_euler=(0,.03*j*sin(t*90),.12*sin(t*.9));[setattr(q,'scale',(ease((t-x)*8) or .001,)*3) for q,x in zip(B,times)];camh(mix((.35,-3.5,1.5),(0,-2.95,1.55),ease(p)),(0,0,1.52),25,t,.008+.03*j)
    return u
def h_chat(): return phone_(0,(.35,.95,1.45,1.95))
def h_chat2(): return phone_(2,(-1,-1,.12,.62))
def h_table():
    W_((.03,.035,.05),.6);floor((.20,.10,.05),.3);w=mat('hall',(.32,.07,.06),.8);box((0,4.6,3.5),(14,.2,8),w,None,bev=0);[box((-3+1.5*i,4.45,3.),(.12,.1,6),G(),None) for i in range(5)];cyl((0,1.,.62),1.45,.10,WOOD(),v=60,bev=.02);cyl((0,1.,.3),.35,.6,WOOD());m=mat('mpp',(.62,.66,.52),.9);cyl((0,1.,.675),1.15,.01,m,v=50);C_={n:nation(n,l,r) for n,l,r in(('AUSTRIA',(-1.55,.9,0),1.1),('SERBIA',(1.55,.9,0),-1.1),('RUSSIA',(.88,2.35,0),-.35),('GERMANY',(-.88,2.35,0),.35))};light((0,-2.6,4.2),(0,1.2,1.2),260,.5,WARM);light((0,1,4.6),(0,1,.6),160,.8,WARM)
    def u(p,t):
        A=C_['AUSTRIA'];S_=C_['SERBIA'];R=C_['RUSSIA'];D=C_['GERMANY'];a=ease((t-.1)/.2);A.pose(ra=(.3,.1),la=(1.5*a,.0),lean=.1*a,brow=-.5,head=(0,0,-.1));A.talk(t);S_.pose(la=(.3+1.3*a,.3),ra=(.3+1.3*a,.3),le=1.2*a,re=1.2*a,brow=.35,browz=.05);S_.mouth('open' if a>.5 else 'flat');b=ease((t-1.3)/.2);R.pose(la=(1.5*b,.1),ra=(.5*b,.2),brow=-.5*b,lean=.1*b,head=(0,0,.4*b));R.talk(t) if 1.3<t<2.4 else R.mouth('flat');c=ease((t-2.5)/.2);D.pose(ra=(1.5*c,.1),la=(.5*c,.2),brow=-.5*c,lean=.1*c,head=(0,0,-.4*c));D.talk(t) if t>2.5 else D.mouth('flat');[x.idle(1.) for x in C_.values()];camh(mix((-.8,-3.0,2.0),(.6,-2.9,2.1),ease(p)),(0,1.3,1.45),22,t,.012)
    return u
def h_37():
    W_((.02,.024,.035),.5);box((0,1,2),(8,.1,8),mat('dbk',(.06,.07,.11),.9));box((0,.30,1.5),(1.9,.10,2.1),WHT(),None,bev=.03);box((0,.23,2.36),(1.9,.06,.38),RED(),None,bev=.02);text('DAYS',(0,.18,2.36),.24,WE(),ext=.004);N=text('1',(0,.23,1.38),1.15,BLK(),ext=.006);light((-1.6,-2.6,3),(0,.3,1.5),150,.3,WARM);light((1.6,-2,1.5),(0,.3,1.5),50,.3,COOL)
    def u(p,t): N.data.body=str(max(1,min(37,int(37*min(1,(t/.62))**1.0))));N.scale=(1+.25*math.exp(-abs(t-.65)*8),)*3;camh(mix((.4,-3.6,1.5),(0,-2.9,1.5),ease(p)),(0,.3,1.5),26,t,.012+.04*math.exp(-abs(t-.65)*8))
    return u
def cannon(k=1.):
    e=emp();e.scale=(k,)*3;m=mat('cann',(.13,.15,.11),.5,.4);b=emp((0,0,.75),e,(-.38,0,0));cyl((0,-.75,0),.10,2.1,m,b,(pi/2,0,0),r2=.075);cyl((0,.35,0),.16,.6,m,b,(pi/2,0,0));box((0,-.15,.85),(1.1,.06,.75),m,e,bev=.02,rot=(-.2,0,0))
    for d in(-1,1): tor((d*.62,0,.55),.50,.06,WOOD(),e,(0,pi/2,0));[cap((d*.62,0,.55),(d*.62,.48*cos(a),.55+.48*sin(a)),.025,WOOD(),e) for a in[i*pi/5 for i in range(10)]]
    cap((0,.2,.6),(0,1.8,.08),.07,m,e);return e,b
def h_war():
    W_((.05,.02,.015),.9,(.55,.16,.05));floor((.06,.045,.035),.9);C_=[];[box((0,0,-9),(1,1,1),BLK())]
    for i,(x,y) in enumerate(((-1.5,1.0),(0,2.2),(1.5,3.4),(-1.9,4.6))): e,b=cannon(.95);e.location=(x,y,0);e.rotation_euler=(0,0,.25);F=sph((0,-1.95,0),.3,mat('mzf',(1,.6,.2),.4,emit=12),b,seg=14);K=light((x+.4,y-2,1.9),(0,0,0),0,.2,(1,.55,.2),'POINT');C_.append((e,b,F,K,.05+.28*i,y))
    sm=mat('wsm',(.20,.13,.11),1);[sph((-7+2.*i,13,.6+.5*sin(i*2.)),(1.8,1.,1.3),sm,seg=20) for i in range(8)];light((-3,-5,4),(0,2,1),900,.6,(1,.66,.42));light((4,7,3),(0,2,1),700,.6,(1,.35,.12))
    def u(p,t):
        for e,b,F,K,x,y in C_: a=(t-x)%1.15 if t>x else 9;q=math.exp(-a*14);F.scale=(.3*q*3 or .001,)*3;hid(F,q<.05);K.data.energy=700*q;e.location.y=y+.22*math.exp(-a*5)*(t>x)
        camh(mix((-2.6,-4.2,1.9),(-3.2,-4.6,2.2),ease(p)),(-.1,1.4,1.15),24,t,.03)
    return u
# ================================================================ THE WAR
def i_xmas():
    day();pave();sun();g=mat('wag',(.05,.17,.10),.4);box((0,2.4,1.55),(9,1.6,2.3),g,None,bev=.05);box((0,2.4,2.85),(9.2,1.8,.25),DST(),None,bev=.06);[cyl((x,1.55,.32),.32,.12,DST(),None,(pi/2,0,0)) for x in(-2.4,-1.4,1.4,2.4)];S_=[]
    for i,x in enumerate((-1.25,0,1.25)): box((x,1.58,1.62),(1.0,.05,1.15),mat('wdk',(.02,.02,.02),.8),None,bev=0);[box((x+d*.52,1.54,1.62),(.06,.06,1.25),WOOD()) for d in(-1,1)];box((x,1.54,1.03),(1.12,.10,.07),WOOD());S_.append(soldier((x,1.75,.55),0,'grin',i,False))
    T=text('HOME BY',(0,1.45,3.55),.40,WE(),ext=.02);T2=text('CHRISTMAS!',(0,1.45,3.10),.40,RG(),ext=.02);C_=[person('lady',(x,.1,0),pi,'smirk',.72,seed=i) for i,x in enumerate((-.66,.66))]
    def u(p,t): [(c.pose(la=(2.4,.3),le=.4+.4*sin(t*10+i),ra=(1.2,.0),re=.6,head=(0,.06*sin(t*6+i),.1*sin(t*3+i))),c.live(t+i)) for i,c in enumerate(S_)];[c.pose(ra=(2.7,.25),re=.3+.4*sin(t*9+i)) for i,c in enumerate(C_)];T.scale=(ease((t-.52)*7) or .001,)*3;T2.scale=(ease((t-.90)*7) or .001,)*3;camh(mix((.7,-3.9,1.6),(0,-3.6,1.9),ease(p)),(0,1.4,2.0),24,t,.010)
    return u
def i_years():
    W_((.02,.022,.03),.5);box((0,1,2),(8,.1,8),mat('dbk2',(.05,.05,.06),.9));box((0,.30,1.5),(2.2,.10,1.5),mat('oldp',(.62,.58,.50),.9),None,bev=.03);N=text('1914',(0,.23,1.5),.78,BLK(),ext=.006);light((-1.6,-2.6,3),(0,.3,1.5),110,.3,(.8,.85,1))
    def u(p,t): i=min(4,int(t/.19));N.data.body=str(1914+i);camh(mix((.2,-2.9,1.5),(0,-2.4,1.5),p),(0,.3,1.5),26,t,.02)
    return u
def trench(gas=False):
    W_((.10,.11,.12),.8,(.33,.33,.32));m=mat('mud',(.105,.075,.050),.75,noise=6);box((0,3,-.05),(3.2,16,.1),mat('mud2',(.06,.045,.032),.35),None,bev=0);w=mat('plk',(.17,.12,.08),.9,noise=6)
    for d in(-1,1): box((d*3.4,3,.9),(4.4,16,2.0),m,None,bev=.05);bxs([(d*1.17,-1.5+.9*j,.35+.42*i,.05,.86,.34) for i in range(4) for j in range(12)],w);[sph((d*(1.35+.15*(j%2)),-1.4+.62*j,1.98+.03*(j%3)),(.34,.36,.15),mat('sbg',(.34,.29,.20),.95,noise=14),seg=16) for j in range(18)]
    bxs([(0,-1.+.42*j,.03,1.3,.16,.05) for j in range(24)],w);p_=mat('pst',(.08,.06,.045),.9);[cyl((d*2.3,1+2.2*j,2.5),.045,1.3,p_,None,(.1*d,.12,0),v=8) for d in(-1,1) for j in range(5)];[tube([(d*2.3+.09*sin(i*2.1),1+.37*i,2.7+.18*sin(i*1.3)) for i in range(25)],.010,DST()) for d in(-1,1)]
def i_mud():
    trench();r=rain(90,0,3,5,8,7,-.0,4,.4);c=soldier((-.25,1.7,0),.15,'sad',0);d=soldier((.45,3.4,0),-.2,'sad',1);light((-1,-3,4),(0,2,1),620,1,(.75,.82,.95))
    def u(p,t): r(t);[(x.pose(la=(.5,-.3),ra=(.5,-.3),le=1.5,re=1.5,head=(.22,0,.05),lid=.35,brow=.3,lean=.08),x.idle(1.)) for x in(c,d)];camh(mix((.35,-2.9,1.3),(.2,-2.5,1.4),p),(0,2,1.42),25,t,.015)
    return u
def i_gas():
    trench();g=mat('gas',(.62,.60,.16),1,alpha=.035);r=random.Random(3);B=[(sph((0,0,0),1,g,seg=16),r.uniform(-1.2,1.2),r.uniform(2.6,7),r.uniform(.1,1.2),r.uniform(.5,1.1)) for _ in range(22)];light((-1,-3,4),(0,2,1),420,1,(.9,.9,.6));c=soldier((0,1.9,0),0,'flat',2);k=mat('gmk',(.24,.20,.13),.8);sph((0,-.10,.28),(.385,.345,.33),k,c.head);[tor((d*.14,-.41,.38),.10,.028,DST(),c.head,(pi/2,0,0)) for d in(-1,1)];[sph((d*.14,-.40,.38),(.095,.03,.095),mat('gml',(.10,.14,.14),.05),c.head,seg=18) for d in(-1,1)];cyl((0,-.46,.12),.10,.20,DST(),c.head,(pi/2+.3,0,0))
    def u(p,t): [(setattr(o,'location',(x+.5*t+.2*sin(y),y,z+.1*sin(t+y))),setattr(o,'scale',(s*(1+.25*t),s,s*.7))) for o,x,y,z,s in B];c.pose(la=(.2,.05),ra=(.2,.05),head=(.05,0,.15*sin(t*3)));camh(mix((.2,-2.2,1.6),(.1,-1.6,1.6),p),(0,2,1.58),26,t,.01)
    return u
def i_trench():
    W_((.10,.11,.12),.8,(.36,.33,.30));m=mat('mud',(.105,.075,.050),.75,noise=6);box((0,0,-.10),(60,60,.2),m,None,bev=0);r=random.Random(8);dk=mat('mud2',(.06,.045,.032),.35)
    for y in(2.0,7.0): [box((-9+1.4*i,y+.35*(i%2),.012),(1.5,.55,.05),dk,None,bev=0) for i in range(14)];[sph((-9+.5*i,y-.38+.35*(int(i*.36)%2),.08),(.28,.14,.11),mat('sbg',(.34,.29,.20),.95,noise=14),seg=12) for i in range(38)]
    for i in range(26): x=r.uniform(-6,6);y=r.uniform(2.8,12);s=r.uniform(.25,.65);tor((x,y,.0),s,.12*s+.04,m);cyl((x,y,.012),s*.9,.02,mat('pud',(.12,.13,.14),.05),v=24)
    for i in range(7): x=r.uniform(-5,5);y=r.uniform(3,11);cyl((x,y,.7),.08,1.6,BLK(),None,(r.uniform(-.2,.2),r.uniform(-.2,.2),0),v=8,r2=.04)
    light((-4,-3,6),(0,4,0),1500,1.5,(.80,.82,.92));light((5,10,4),(0,4,0),260,1,(1,.7,.45))
    def u(p,t): camh(mix((-.8,-2.6,3.0),(.8,-2.2,3.2),p),(0,4.4,.3),24,t,.006)
    return u
def i_cross():
    W_((.12,.14,.20),.8,(.62,.42,.30));box((0,0,-.10),(80,80,.2),mat('grs',(.085,.13,.045),.95,noise=8),None,bev=0);w=mat('crw',(.72,.71,.68),.8);V=[]
    for i in range(-9,10):
        for j in range(16): x=i*1.05;y=1.2+j*1.5;V+=[(x,y,0,.11,.08,.92),(x,y-.012,.58,.50,.08,.11)]
    me=bpy.data.meshes.new('cr');vv=[];ff=[]
    for x,y,z,a,b,h in V: n=len(vv);vv+=[(x+p*a/2,y+q*b/2,z+c*h) for c in(0,1) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))];ff+=[tuple(n+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
    me.from_pydata(vv,[],ff);me.materials.append(w);o=bpy.data.objects.new('cr',me);lib.S.collection.objects.link(o);r=random.Random(3);pm=mat('pop',(.75,.03,.02),.7);P=[]
    for i in range(60): x=r.uniform(-1.8,1.8);y=r.uniform(-1.6,2.2);h=r.uniform(.12,.30);cyl((x,y,h/2),.006,h,mat('stem',(.08,.25,.06),.8),v=6);sph((x,y,h),(.055,.055,.035),pm,seg=12)
    light((5,14,4),(0,2,.5),1500,1.5,(1,.60,.32));light((-4,-4,4),(0,2,.5),170,1,(.6,.7,1))
    def u(p,t): camh(mix((0,-2.5,.55),(0,-3.0,1.9),ease(p)),(0,3.5,.75),25,0,0)
    return u
# ================================================================ THE END
def wagon():
    m=mat('wgn',(.045,.075,.11),.35);box((0,2.6,1.60),(6.4,1.7,1.9),m,None,bev=.08);box((0,2.6,2.72),(6.7,1.95,.30),mat('wrf',(.30,.30,.32),.6),None,bev=.12);box((0,1.73,.98),(6.4,.03,.05),G());box((0,1.73,2.42),(6.4,.03,.05),G());bxs([(-2.4+.96*i,1.73,1.80,.62,.05,.80) for i in range(6)],WOOD());bxs([(-2.4+.96*i,1.70,1.80,.50,.04,.68) for i in range(6)],mat('wlt',(1,.70,.32),.3,emit=3));[tor((x,1.75,.42),.33,.07,DST(),None,(pi/2,0,0)) for x in(-2.5,-1.6,1.6,2.5)];[cyl((x,1.75,.42),.10,.12,DST(),None,(pi/2,0,0)) for x in(-2.5,-1.6,1.6,2.5)];[box((0,y,.06),(30,.08,.08),STEEL(),None,bev=0) for y in(1.8,3.3)];bxs([(-9+.7*i,2.55,.02,.25,2.2,.06) for i in range(26)],WOOD())
def j_train():
    sky();box((0,0,-.05),(60,60,.1),mat('fgr',(.05,.06,.03),.95,noise=6));treesn(26,5,2,(.035,.075,.035));wagon();fg=mat('fog',(.45,.50,.60),1,alpha=.10);F=[sph((-5+1.5*i,.4+.5*(i%3),.25),(1.7,.8,.42),fg,seg=16) for i in range(8)];light((-4,-5,6),(0,2,1),520,.6,MOON);light((0,-.4,1.8),(0,2,1),40,.6,WARM)
    def u(p,t): [setattr(o.location,'x',-5+1.5*i+.25*t) for i,o in enumerate(F)];camh(mix((3.0,-4.6,1.3),(1.0,-3.4,1.6),ease(p)),(0,2.3,1.75),24,t,.008)
    return u
def j_sign():
    W_((.02,.018,.02),.5);box((0,0,.70),(3.0,1.7,.08),WOOD(),None,bev=.02);box((0,1.1,2.),(6,.1,4),mat('wpn',(.20,.09,.04),.4,noise=3),None,bev=0);[(box((x,1.03,2.1),(.9,.05,1.2),mat('wngt',(.03,.05,.10),.1),None,bev=0),box((x,1.0,1.48),(1.0,.06,.06),G())) for x in(-1.2,1.2)];e=emp((0,-.05,.75));box((0,0,0),(.80,1.05,.012),PAP(),e,bev=0);text('ARMISTICE',(0,.38,.01),.125,BLK(),e,(0,0,0),.002);[box((0,.24-.065*i,.008),(.60-.1*(i%3==2),.018,.003),mat('lin',(.25,.24,.22),.9),e,bev=0) for i in range(7)];H=emp();arm_(H,(.55,-.75,.45),mat('fblu',(.18,.26,.38),.8));pn=emp((-.02,.0,-.02),H);cap((0,0,-.12),(.10,-.02,.22),.014,BLK(),pn);P=[sph((-.26+.03*i,-.36+.035*sin(i*1.4),.012),(.018,.012,.004),BLK(),e,seg=8) for i in range(18)];cyl((.95,.35,.86),.045,.24,WHT());L=light((.95,.35,1.25),(0,0,.7),30,.05,(1,.6,.25),'POINT');fl=sph((.95,.35,1.05),(.025,.025,.055),mat('cfl',(1,.65,.2),.4,emit=14));light((-1.3,-1.4,2.4),(0,0,.7),70,.25,WARM);ck,Hh,M,X=(lambda e_:e_)((None,)*4)
    def u(p,t): q=min(17,max(0,(t-.25)*17));H.location=(-.26+.03*q+.03,-.41+.035*sin(q*1.4),.90);[hid(o,i>q) for i,o in enumerate(P)];fl.scale=(.025,.025,.055*(1+.2*sin(t*17)));L.data.energy=30+5*sin(t*19);camh(mix((-.4,-1.8,2.0),(0,-1.4,1.8),ease(p)),(0,-.05,.76),27,t,.006)
    return u
def j_guns():
    W_((.10,.09,.09),.8,(.45,.36,.30));floor((.085,.062,.045),.9);e,b=cannon(1.15);e.location=(0,1.,0);e.rotation_euler=(0,0,.45);F=sph((0,-1.95,0),.3,mat('mzf',(1,.6,.2),.4,emit=12),b,seg=14);K=light((.9,-1.2,2.),(0,0,0),0,.2,(1,.55,.2),'POINT');sm=mat('gsm',(.55,.52,.50),1,alpha=.5);S_=[sph((0,0,-9),.3,sm,seg=14) for _ in range(8)];light((-3,-4,5),(0,1,1),330,.7,(1,.85,.7))
    def u(p,t):
        a=(t-.12)%.62 if t>.12 else 9;q=math.exp(-a*14);F.scale=(q or .001,)*3;hid(F,q<.05);K.data.energy=700*q;e.location.y=1+.30*math.exp(-a*5);[setattr(o,'location',(.95+.14*i*a+.05*(i%3),-1.0-.5*a*i*.3,1.75+.6*a+.09*(i%3))) or setattr(o,'scale',(.12+.34*a,)*3) for i,o in enumerate(S_)] if a<2 else 0
        camh(mix((1.6,-4.0,1.2),(1.2,-3.6,1.4),p),(.15,.4,1.35),24,t,.02+.10*math.exp(-a*7))
    return u
def j_clock():
    W_((.08,.09,.12),.7,(.45,.40,.40));clouds(18,2,6,(.45,.42,.45));from math import floor as fl_;e=emp((0,.7,1.7));e.scale=(1.55,)*3;box((0,.25,0),(1.45,.4,1.9),mat('twst',(.42,.38,.33),.9,noise=5),e,bev=.03);cyl((0,.03,0),.5,.08,WHT(),e,(pi/2,0,0),v=56);tor((0,0,0),.5,.045,G(),e,(pi/2,0,0));[text(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][i],(.39*sin(i*pi/6),-.02,.39*cos(i*pi/6)),.085,BLK(),e,ext=.002) for i in range(12)];H=emp((0,-.035,0),e);cap((0,0,-.04),(0,0,.22),.022,BLK(),H);M=emp((0,-.045,0),e);cap((0,0,-.05),(0,0,.33),.015,BLK(),M);L=[text(s,(0,-.2,.05-.0*i),.30,WE(),ext=.01) for i,s in enumerate(('11 AM','DAY 11','MONTH 11'))];light((-2,-3,4),(0,.7,1.7),190,.4,(1,.86,.7));light((2,-2,1.5),(0,.7,1.7),50,.4,COOL)
    def u(p,t): k=ease(t/.12);a=-.30+.30*min(1,t/.25);M.rotation_euler=(0,a,0);H.rotation_euler=(0,11*pi/6+a/12,0);[hid(o,not(x<=t<y)) for o,x,y in zip(L,(.12,.95,2.12),(.95,2.12,99))];camh(mix((.4,-3.9,1.3),(0,-3.4,1.4),ease(p)),(0,.6,1.35),26,t,.006)
    return u
def k_last():
    W_((.12,.13,.17),.8,(.58,.46,.38));box((0,0,-.10),(60,60,.2),mat('mud',(.105,.075,.050),.75,noise=6),None,bev=0);r=random.Random(2);[sph((r.uniform(-5,5),r.uniform(2,9),0),(r.uniform(.5,1.2),.6,.18),mat('mud'),seg=16) for _ in range(16)];e=emp((0,.3,0),None,(0,.06,0));w=WOOD();cap((0,0,.0),(0,0,1.15),.035,w,e);cap((0,0,.7),(0,0,1.0),.045,mat('gnm',(.05,.05,.055),.4,.6),e);h=mat('helm',(.13,.14,.085),.6);sph((0,0,1.18),(.27,.28,.15),h,e);cyl((0,0,1.17),.37,.028,h,e,bev=.01);[cyl((.34+.10*i,.05*(i%2),.10+.03*i),.006,.2+.06*i,mat('stem',(.08,.25,.06),.8),v=6) for i in range(3)];[sph((.34+.10*i,.05*(i%2),.20+.06*i),(.06,.06,.04),mat('pop',(.75,.03,.02),.7),seg=12) for i in range(3)];T=text('10:59',(0,1.6,2.05),.55,WE(),ext=.01);light((3,8,3.5),(0,0,.8),620,1,(1,.62,.35));light((-2,-3,3),(0,.3,.8),80,.6,(.7,.8,1))
    def u(p,t): T.scale=(ease((t-1.55)*4) or .001,)*3;camh(mix((.5,-2.6,.9),(0,-3.2,1.25),p),(0,.3,1.10),26,0,0)
    return u
def l_end():
    day();pave();sun();[fac(d*2.9,3.2,2.65,4.6,1+d) for d in(-1,1)];fac(0,8,3.4,4.2,3);d_=driver_((0,.3,0),0,'flat');A=[]
    for d in(-1,1): e=emp((d*1.02,.35,0));cyl((0,0,.95),.035,1.9,DST(),e);box((0,-.04,1.95),(.82,.05,.50),mat('sg%d'%(d>0),((.03,.32,.12),(.62,.04,.03))[d>0],.5),e,bev=.03);text(('YES','NO')[d>0],(0,-.075,1.95),.32,WE(),e,ext=.004);A.append(e)
    def u(p,t): sp=.0<t<1.95 or 2.3<t<3.1;k=ease((t-2.35)/.15)*(1-ease((t-2.62)/.12))-ease((t-2.70)/.15)*(1-ease((t-3.2)/.2));s=ease((t-3.25)/.25);d_.pose(la=(.3+1.2*max(0,-k)+.4*s,.3),ra=(.3+1.2*max(0,k)+.4*s,.3),le=.4+1.2*s,re=.4+1.2*s,head=(0,.10*s,-.45*k),look=(-.5*k,0),brow=.3,browz=.04);d_.live(t);d_.talk(t*1.1) if sp else d_.mouth('smirk');[setattr(e,'scale',(ease((t-x)*8) or .001,)*3) for e,x in zip(A,(2.37,2.70))];camh(mix((0,-3.9,1.5),(0,-3.4,1.5),ease(p)),(0,.3,1.40),24,t,.010)
    return u
CUTS=[(0,a_turn,'cut'),(2.38,a_joke,'cut'),(3.46,b_city,'flash'),(5.75,b_franz,'cut'),(9.74,b_car,'whip'),(11.50,b_news,'whip'),(14.18,c_six,'cut'),(16.36,c_freeze,'cut'),(17.45,c_throw,'whip'),(19.13,c_bounce,'cut'),(20.36,c_boom,'flash'),(21.86,d_poison,'cut'),(24.10,d_river,'whip'),(26.80,d_home,'cut'),(29.18,e_wrong,'zoom'),(31.46,e_driver,'cut'),(34.35,f_right,'whip'),(35.95,f_stop,'cut'),(38.02,f_corner,'cut'),(41.55,f_princip,'cut'),(44.98,g_doves,'black'),(46.40,g_hat,'cut'),(48.76,h_chat,'whip'),(51.42,h_table,'cut'),(55.02,h_chat2,'cut'),(56.84,h_37,'whip'),(58.40,h_war,'flash'),(59.82,i_xmas,'cut'),(61.92,i_years,'cut'),(62.93,i_mud,'cut'),(63.29,i_gas,'cut'),(63.76,i_trench,'cut'),(64.75,i_cross,'black'),(67.0,j_train,'cut'),(69.38,j_sign,'cut'),(71.13,j_guns,'cut'),(72.40,j_clock,'cut'),(75.84,k_last,'black'),(79.18,l_end,'cut')]
END=84.6
