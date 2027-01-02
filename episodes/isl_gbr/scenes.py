"""Iceland vs. UK, a friendly debate on the 3D flag map: the Cod Wars (1958-1976), a country without an army, net cutters, a threat to leave NATO, the volcano of 2010, two calls to America, carriers as the last round. Generic figures and ships, no logos. The quiet part: the engineer who died in 1973."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;handset=_load('emu_war','emu_war/scenes.py').handset;airliner=_load('che_aut','che_aut/scenes.py').airliner;carrier=_load('us_world','us_world/scenes.py').carrier;am=_load('usa_mexico','usa_mexico/scenes.py').am
INK=lambda:mat('ink',(.010,.010,.013),.95);UKT=lambda:mat('ukt2',(1,.34,.28),.4,emit=2.3);IST=lambda:mat('ist',(.35,.66,1),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
NAT.update(isl=('www',0))
def isl(loc,rz=0,mood='smirk',k=1.):
    """Iceland: blue knitted jumper with a white and red ring pattern, yellow rain hat, blond beard"""
    c=nat('isl',loc,rz,mood,k);nohair(c);H=c.head;y=mat('swh',(1,.62,.02),.35);r=mat('lpr',(.70,.02,.03),.95,noise=26);b=mat('brd',(.80,.52,.20),.9,noise=18)
    sph((0,.04,.56),(.40,.385,.31),y,H,seg=32);cyl((0,.08,.545),.56,.045,y,H,(.10,0,0),bev=.02,v=36);tor((0,0,1.13),.17,.045,mat('lpb',(.02,.10,.42),.95,noise=26),c.body);tor((0,0,1.04),.245,.035,r,c.body);tor((0,0,.955),.285,.035,mat('lpb',(.02,.10,.42),.95,noise=26),c.body)
    sph((0,-.155,-.035),(.255,.170,.135),b,H,seg=28);return c
A_=dict(n='United Kingdom',t='UK',h=.66,flag=('gb',{'panel':2}),f=gbr,at=(-1.3,52.6),view=(-2.6,53.6,5.6,.74,.03),num=(-2.6,48.3),col=UKT,pc='r',tk=(.22,.27,.13),k=.60,win=2.7)
B_=dict(n='Iceland',t='ICELAND',h=.42,flag=('is',{'panel':2}),f=isl,at=(-18.6,65.0),view=(-18.6,63.9,4.3,.74,-.04),num=(-18.6,61.6),col=IST,pc='b',tk=(.2,.2,.2),k=.60,win=2.7)
D=Duel(A_,B_,(-32,12,46,70),.42,58.,())
# ---------------------------------------------------------------- pieces
_X={}
def TL(e): return _X[e.name]['tail']
def HD(e): return _X[e.name]['head']
def WG(e): return _X[e.name]['w']
def cod(p=None,k=1.,col=(.42,.30,.09)):
    """cartoon cod, head toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('cod%d'%int(col[0]*99),col,.35,noise=10);b=mat('cdb',(.90,.88,.80),.4);f=mat('cdf%d'%int(col[0]*99),tuple(c*.7 for c in col),.5);sph((0,0,0),(.62,.17,.24),m,e,seg=28);sph((-.04,0,-.085),(.50,.135,.175),b,e,seg=24);sph((-.44,0,.0),(.22,.16,.19),m,e,seg=20)
    q=emp((.56,0,0),e);_X[e.name]=dict(tail=q);[box((.16,0,d*.11),(.34,.03,.17),f,q,bev=.012,rot=(0,-d*.55,0)) for d in(-1,1)];[box((x,0,.24),(.26,.025,.16),f,e,bev=.01,rot=(0,.35,0)) for x in(-.18,.12,.36)];[(sph((-.50,d*.135,.07),(.065,.045,.065),WHT(),e,seg=14),sph((-.52,d*.172,.07),(.034,.02,.036),BLK(),e,seg=10)) for d in(-1,1)];sph((-.655,0,-.03),(.035,.06,.045),mat('cdm',(.25,.05,.05),.5),e,seg=12);return e
def puffin(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;b=mat('pfb',(.015,.015,.02),.6);w=mat('pfw',(.95,.95,.93),.7);o=mat('pfo',(1,.28,.02),.4);sph((0,0,.42),(.27,.25,.36),b,e,seg=24);sph((0,-.07,.39),(.215,.205,.30),w,e,seg=24);h=emp((0,-.02,.86),e);_X[e.name]=dict(head=h,w=[]);sph((0,0,0),(.215,.205,.205),b,h,seg=24);[sph((d*.085,-.085,-.01),(.125,.125,.135),w,h,seg=18) for d in(-1,1)];[(sph((d*.105,-.19,.035),(.035,.025,.035),BLK(),h,seg=10)) for d in(-1,1)];sph((0,-.245,-.05),(.055,.13,.095),o,h,seg=16);sph((0,-.20,-.045),(.062,.065,.10),mat('pfg',(.10,.14,.22),.5),h,seg=14)
    for d in(-1,1): q=emp((d*.25,0,.58),e);sph((d*.02,0,-.15),(.05,.13,.22),b,q,seg=14);_X[e.name]['w'].append(q)
    [sph((d*.11,-.10,.035),(.085,.13,.035),o,e,seg=12) for d in(-1,1)];return e
def hull(p=None,k=1.,c=(.75,.05,.04),top=(.92,.92,.90)):
    """small fishing or coast guard boat, bow toward -x"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('hl%d%d'%(int(c[0]*99),int(c[2]*99)),c,.5);t=mat('ht%d'%int(top[0]*99),top,.5);V=[(-.95,0,-.1),(-.7,-.26,-.1),(.95,-.28,-.1),(.95,.28,-.1),(-.7,.26,-.1),(-1.35,0,.50),(-.75,-.40,.36),(1.05,-.40,.34),(1.05,.40,.34),(-.75,.40,.36)];me=bpy.data.meshes.new('hl');me.from_pydata(V,[],[(4,3,2,1,0),(5,6,7,8,9)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)]);me.materials.append(m);o=bpy.data.objects.new('hl',me);lib.S.collection.objects.link(o);o.parent=e
    box((.45,0,.62),(.55,.48,.56),t,e,bev=.04);box((.45,-.245,.70),(.40,.02,.14),BLK(),e,bev=0);box((.17,0,.70),(.02,.36,.14),BLK(),e,bev=0);cap((.62,0,.9),(.62,0,1.45),.022,STEEL(),e);return e
def daysea(amp=.05,stormy=False):
    if stormy: W_((.16,.22,.30),.9,(.46,.50,.55));light((-3,-4,6),(0,1,1),560,1,(.85,.92,1));light((4,-3,3),(0,1,1),200,1,(.6,.8,1))
    else: W_((.36,.56,.80),1.,(.86,.88,.90));light((-4,-5,6),(0,1,1),760,.7,(1,.94,.84));light((4,-3,3),(0,1,1),190,1,(.6,.8,1))
    clouds(26,9,6,(.95,.96,.98) if not stormy else (.50,.54,.60));return Sea(cy=10,w=44,d=44,amp=amp,col=(.02,.10,.16))
def volc(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;r=mat('vlc',(.075,.07,.08),.95,noise=8);cyl((0,0,1.1),2.1,2.4,r,e,r2=.50,v=18,bev=.03);cyl((0,0,1.86),.96,.86,mat('vsn',(.90,.93,.97),.85,noise=6),e,r2=.515,v=18,bev=.02);cyl((0,0,2.30),.44,.05,mat('lva',(1,.20,.01),.4,emit=5),e,v=18);return e
def land(c=(.14,.30,.09)): box((0,20,-.05),(60,90,.1),mat('isl_',c,.95,noise=9),None,bev=0)
def flagi(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cap((0,0,0),(0,0,1.9),.03,STEEL(),e);box((.42,0,1.56),(.84,.02,.56),mat('fb_',(.01,.07,.40),.7,emit=.1),e,bev=0);w=mat('fw_',(.93,.93,.93),.7);r=mat('fr_',(.80,.03,.05),.7);box((.30,0,1.56),(.16,.026,.56),w,e,bev=0);box((.42,0,1.56),(.84,.028,.16),w,e,bev=0);box((.30,0,1.56),(.08,.032,.56),r,e,bev=0);box((.42,0,1.56),(.84,.035,.08),r,e,bev=0);return e
# ================================================================ HOOK
def a_noarmy():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));land();volc((-1.6,11,0),1.5);volc((3.4,13,0),1.25);a=isl((-.52,1.0,0),.25,'smirk',.92);P=puffin((.62,.95,0),.92);hm=sph((0,.02,.10),(.235,.225,.17),mat('hlm',(.10,.15,.06),.6),HD(P),seg=20);flagi((1.28,2.2,0),.95);H=hud(('NO ARMY!',.42,RDK(),.72,99),y=.90)
    def u(p,t):
        o=t>.75;a.pose(la=(1.75,.5),ra=(1.75,.5),le=.15,re=.15,brow=.5,look=(.3,.2)) if o else a.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=-.3,look=(.7,0));a.idle(1.);a.mouth('grin' if o else 'smirk');P.location.z=.06*abs(sin(t*11));P.rotation_euler=(0,.05*sin(t*11),-.15);WG(P)[1].rotation_euler=(-.3,-2.3*ease((t-.35)/.2),0);HD(P).rotation_euler=(0,0,.25*sin(t*3));titles(H,t);camh(mix((1.5,-1.5,.7),(.05,-2.9,1.55),ease(t/1.1)),mix((.5,1,.85),(.05,1.1,1.28),ease(t/1.1)),30,t,.009)
    return u
def a_beat():
    s=daysea(.05);box((0,1.3,-.06),(4.4,2.6,.34),OAK(),None,bev=.03);a=isl((-.62,.95,.11),.45,'grin',.90);g=gbr((.66,1.0,.11),-.40,'smirk',.88);C=cod(None,1.05);S2=sweat(g);ST=[star((0,0,0),.085,Y_(1.6)) for _ in range(5)];H=hud(('BEAT THE UK?!',.31,RDK(),.10,1.06),('3 TIMES!!',.42,INK(),1.12,2.16),('OVER FISH?!',.36,RDK(),2.24,99),y=.92)
    def u(p,t):
        s.set(t);X=(.62,1.14,1.56);q=min((abs(t-x) for x in X));sw=max([0]+[max(0,1-abs(t-x)/.14) for x in X]);n=sum(t>x for x in X);o=t>2.15
        a.pose(la=(1.5,.2),ra=(1.5+.5*(1-sw),.1-.5*sw),le=.2,re=.25,brow=-.5 if not o else .5,look=(.8,0) if not o else (0,.1));a.root.rotation_euler=(0,0,.45+.55*sw-.35*o);a.idle(1.);a.mouth('open' if sw>.2 or 2.25<t<2.9 else 'grin')
        C.location=mix((-.35,.35,1.62),(.30,.50,1.34),sw) if not o else (-.18,.30,1.18+.03*sin(t*9));C.rotation_euler=(0,mix(-.9,.15,sw) if not o else .12*sin(t*9),0);TL(C).rotation_euler=(0,0,.6*sin(t*22))
        h=max([0]+[math.exp(-(t-x)*5) for x in X if t>x]);g.root.location=(.66+.16*h,1.0,.11);g.root.rotation_euler=(0,.40*h*(1 if n%2 else -1)*1.,-.40-.5*h);g.pose(la=(2.2,.5),ra=(2.2,.5),le=.6,re=.6,brow=.95,look=(-.5,.3)) if n else g.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=-.2,look=(-.8,0));g.idle(1.);g.mouth('open' if n else 'smirk');drip(S2,t if n else -9)
        for i,x in enumerate(ST): b=t*5+i*1.257;x.location=(g.root.location.x+.42*cos(b),.95+.42*sin(b),2.02+.03*sin(b*2)) if n else (0,0,-9);x.rotation_euler=(0,0,t*4)
        titles(H,t);z=sm(2.15,2.45,t);camh(mix(mix((-1.2,-2.0,1.1),(0,-2.9,1.65),ease(t/.9)),(-.10,-2.2,1.55),z),mix((0,1,1.45),(-.05,.9,1.42),z),30,t,.009+.07*h)
    return u
def b_vs(): return D.vs(.42,.90,.62)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUND 1
def c_sold():
    def extra(M,F):
        P=puffin(tuple(M.P(-20.6,64.3,M.top)),.46)
        def u(t,v): k=pops(t,4.55,9);P.scale=(.46*max(.001,k),)*3;P.rotation_euler=(0,.08*sin(t*9),.2);WG(P)[0].rotation_euler=(0,1.2+.9*sin(t*14),0);WG(P)[1].rotation_euler=(0,-1.2-.9*sin(t*14),0)
        return u
    return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.26),[dict(i=0,t=0,tt=[('THE UK?',.42,UKT(),1.34,1.92),('140,000',.48,WE(2.),1.98,3.18)],kind='pawn',n=34,d=.27,ps=.50,ts=1.7,dt=.030),dict(i=1,t=3.28,tt=[('ICELAND?',.38,IST(),3.26,3.84),('0',.85,WE(2.2),3.90,6.22)],kind='pawn',n=0,ts=9)],(6.28,'1 : 0 UK',.34,0),extra)
# ================================================================ ROUND 2: the Cod Wars
def d_fish():
    s=daysea(.06);B=hull(None,1.15,(.05,.12,.35));I=hull(None,1.15,(.90,.45,.05));g=gbr((0,0,0),0,'grin',.66);a=isl((0,0,0),0,'open',.66);C=cod(None,1.15);S2=sweat(g);H=hud(('ROUND 2: COD WARS!',.215,INK(),.05,1.30),('YOINK!',.44,RDK(),1.72,2.62),("THAT'S OUR FISH!",.235,INK(),2.98,99),y=.91)
    def u(p,t):
        s.set(t);o=ease((t-2.55)/.35);z1=s.h(-.9,1.6,t);z2=s.h(1.,1.6,t);B.location=(-.98,1.75,.05+z1);B.rotation_euler=(.05*sin(t*2),.04*sin(t*1.7),pi+.25);I.location=(mix(3.6,1.02,o),1.75,.05+z2);I.rotation_euler=(.05*sin(t*2+1),.04*sin(t*1.7+1),-.25)
        g.root.location=(-.72,1.35,.34+z1);g.root.rotation_euler=(0,-.10*o*sin(t*12),.35);a.root.location=(mix(3.3,.76,o),1.35,.34+z2);a.root.rotation_euler=(0,.10*sin(t*12),-.35);tug=.10*sin(t*12)*(t>2.9)
        f=ease((t-1.45)/.3);C.location=mix((-.2,.9,-.7),(-.02+tug,.80,1.16+z1),f) if t>1.3 else (0,0,-9);C.rotation_euler=(0,.10*sin(t*12)+1.2*(1-f),0);TL(C).rotation_euler=(0,0,.7*sin(t*24))
        g.pose(la=(1.5,-.25),ra=(1.5,.1),le=.2,re=.2,brow=.3 if t<2.9 else .9,look=(.5,0));a.pose(la=(1.5,.1),ra=(1.5,-.25),le=.2,re=.2,brow=-.7,look=(-.7,0));g.idle(1.);a.idle(1.);g.mouth('grin' if t<2.9 else 'open');a.mouth('open');drip(S2,t if t>3. else -9);titles(H,t);camh(mix(mix((-1.3,-1.9,1.0),(-.3,-2.7,1.55),ease(t/1.2)),(.02,-2.9,1.55),o),mix((-.5,1.3,1.1),(.02,1.3,1.22),o),31,t,.010+.04*math.exp(-abs(t-2.95)*7))
    return u
def d_navy():
    s=daysea(.07,True);W3=[warship(None,k) for k in(1.15,1.0,1.0)];I=hull(None,.72,(.90,.45,.05));a=isl((0,0,0),0,'grin',.46);f=flagi((0,0,0),.40);H=hud(('THE UK: NAVY!',.29,UKT(),.15,1.52),('ICELAND:',.36,IST(),1.66,2.60),('COAST GUARD...',.255,WE(2.),2.68,99),y=.90)
    def u(p,t):
        s.set(t)
        for i,(w,x,y) in enumerate(zip(W3,(0,-2.1,2.1),(4.4,6.4,6.4))): yy=y-1.0*min(t,1.6);w.location=(x,yy,s.h(x,yy,t)+.02);w.rotation_euler=(.05*sin(t*1.5+i),.05*sin(t*1.9+i),0)
        q=ease((t-1.65)/.6);x=mix(2.4,.12,q);z=s.h(x,.5,t);I.location=(x,.5,z+.06);I.rotation_euler=(.10*sin(t*4),.09*sin(t*5),.25);a.root.location=(x-.18,.40,z+.26);a.root.rotation_euler=(.06*sin(t*4),.08*sin(t*5),0);f.location=(x+.55,.62,z+.25)
        a.pose(la=(2.5,.5+.4*sin(t*12)),ra=(.5,.1),le=.2,re=.3,brow=.5,look=(0,.1));a.idle(1.);a.mouth('grin');titles(H,t);c=sm(1.55,1.95,t);camh(mix(mix((1.4,-2.0,.5),(0,-2.6,.75),ease(t/1.4)),(.1,-2.2,1.05),c),mix((0,3,1.25),(.1,.9,1.08),c),30,t,.010+.03*(t<1.5))
    return u
def d_cut():
    W_((.02,.16,.26),1.,(.10,.42,.55));box((0,9,-.1),(40,40,.2),mat('sbd',(.45,.38,.24),.95,noise=7),None,bev=0);light((-1.5,-2,6),(0,1,1),620,1.2,(.75,.95,1));light((2.5,-3,3),(0,1,1.2),260,.8,(.7,.9,1));[cyl((x,7,4),.25,9,mat('ray',(.6,.9,1),1,alpha=.06),None,(0,.25,0)) for x in(-2.4,-.6,1.4,3.)]
    n=emp((0,0,0));m=mat('net',(.85,.75,.45),.8);R=7
    def pt(i,j): a=i*2*pi/14;r=(.95,.93,.86,.72,.50,.22)[j];return (r*cos(a),r*.75*sin(a),.10+.0*j-.0+(.95-.34*j*.6)+.0)
    for j in range(6): [cap(pt(i,j),pt((i+1)%14,j),.011,m,n) for i in range(14)]
    [[cap(pt(i,j),pt((i+j%2)%14 if 0 else i,j+1),.011,m,n) for j in range(5)] for i in range(14)];RP=emp((0,0,0));cap((0,0,0),(0,0,3.),.020,m,RP);[cap((.9*cos(a),.68*sin(a),1.05),(0,0,1.75),.014,m,n) for a in(0,1.57,3.14,4.71)]
    F=[cod(None,.48,((.42,.30,.09),(.10,.24,.42),(.62,.22,.06))[i%3]) for i in range(7)];SC_=emp((0,0,0));BL=[emp((0,0,0),SC_) for _ in(0,1)];st=mat('scs',(.75,.78,.82),.2,.8);hd=mat('sch',(.85,.03,.03),.35)
    for d,b in zip((1,-1),BL): box((-.36,-.01*d,.045*d),(.78,.02,.10),st,b,bev=.012);cap((0,0,0),(.34,0,-.10*d),.03,hd,b);tor((.52,0,-.15*d),.15,.035,hd,b,(pi/2,0,0))
    H=hud(('SNIP SNIP...',.34,WE(2.),.34,1.56),('SNIP!!',.50,Y_(2.3),1.64,2.08),('BYE BYE, FISH!',.27,WE(2.),2.14,99),y=.92)
    def u(p,t):
        q=max(0,t-1.66);o=q>0;n.location=(.06*sin(t*2)*(not o),1.3,.95+.10*sin(t*2.4)*(not o)-1.1*min(q,1.)**1.5);n.rotation_euler=(.9*min(1,q),.06*sin(t*3)+.5*min(1,q),0);RP.location=(0,1.3,2.68+.9*min(1,q)*2);RP.rotation_euler=(0,.25*sin(t*9)*o,0)
        g=ease((t-.1)/.55);ang=(.35+.25*sin(t*13))*(t<1.5)+.50*(1.5<=t<1.64);SC_.location=mix((2.4,1.15,2.75),(.34,1.15,2.72),g) if t<2.0 else mix((.34,1.15,2.72),(2.6,1.15,3.2),ease((t-2.0)/.5));BL[0].rotation_euler=(0,ang,0);BL[1].rotation_euler=(0,-ang,0)
        for i,c in enumerate(F):
            a=i*.9+t*1.6;e=ease((q-.25-.05*i)/1.1);b=Vector((.45*cos(a),1.3+.32*sin(a),n.location.z+.30+.10*(i%4)));w=Vector(((-1)**i*(1.0+.35*(i%3)),.5+.25*(i%4)-1.2*(i%3==0),1.1+.28*i));c.location=b.lerp(w,e);c.rotation_euler=(0,.15*sin(t*5+i),(-a+pi/2+pi/2)*(1-e)+(pi if i%2==0 else 0)*e);TL(c).rotation_euler=(0,0,.6*sin(t*18+i))
        titles(H,t);camh(mix(mix((1.2,-1.9,2.5),(0,-2.9,1.9),ease(t/1.2)),(0,-2.6,1.75),sm(1.7,2.3,t)),(0,1.3,1.72),31,t,.010+.05*math.exp(-abs(t-1.66)*8))
    return u
def d_crash():
    s=daysea(.10,True);A=warship(None,1.05);B=hull(None,1.15,(.90,.45,.05));a=isl((0,0,0),0,'open',.50);g=gbr((0,0,0),0,'open',.44);SP=smoke(30,(.92,.96,1),.6);H=hud(('CRASH!!',.52,Y_(2.3),.42,99),y=.92)
    def u(p,t):
        s.set(t);q=min(1,t/.48);h=math.exp(-max(0,t-.48)*3)*(t>.48);r=.18*max(0,t-.48);A.location=(mix(-3.1,-.95,q**1.4)-r,1.9,s.h(-1,1.9,t)+.02+.16*h);A.rotation_euler=(.28*h*sin(t*14),-.18*h,pi/2);B.location=(mix(3.1,1.05,q**1.4)+r*1.6,1.7,s.h(1,1.7,t)+.06+.22*h);B.rotation_euler=(.20*h*sin(t*13),.30*h,.06)
        a.root.location=(B.location.x-.12,1.5,B.location.z+.34+.35*h*abs(sin(t*8)));a.root.rotation_euler=(0,.3*h*sin(t*13),-.4);g.root.location=(A.location.x-.35,1.6,A.location.z+.50+.35*h*abs(sin(t*8)));g.root.rotation_euler=(0,-.3*h*sin(t*13),.4)
        for c,d in((a,-1),(g,1)): c.pose(la=(2.5,.5),ra=(2.5,.5),le=.3,re=.3,brow=.95,look=(d*.6,.2));c.idle(1.);c.mouth('open')
        for i,o in enumerate(SP): f=(t-.46-.008*i)/1.0;v=i*2.4;o.location=(.05+1.5*f*cos(v)*(.4+.6*(i%3)/2),1.5-.6*f*abs(sin(v)),.2+(2.6+.5*(i%4))*f-3.0*f*f) if 0<f<1 else (0,0,-9);o.scale=(.09+.10*f*(i%3)/2,)*3
        titles(H,t);camh(mix((1.3,-2.3,.9),(0,-2.9,1.45),ease(t/.7)),(0,1.7,1.10),31,t,.010+.13*h)
    return u
def d_nato():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,4.2,2),(12,.1,8),mat('wl8',(.07,.08,.28),.85),None,bev=0);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));light((0,-.6,3.8),(0,2.2,1.6),280,.8,(1,.95,.88))
    box((1.15,2.9,1.1),(1.1,.10,2.2),mat('dro',(.50,.26,.10),.6),None,bev=.02);box((1.15,2.84,2.42),(.84,.06,.32),mat('exs',(.02,.45,.12),.4,emit=.8),None,bev=.02);text('EXIT',(1.15,2.80,2.34),.22,WE(1.8),None,ext=.005);sph((.74,2.80,1.05),(.05,.05,.05),GOLD(),None,seg=12);text('NATO',(-.85,4.1,2.42),.42,WE(1.5),None,ext=.008)
    a=isl((0,0,0),0,'flat',.82);g=gbr((-.66,1.0,0),.3,'smirk',.86);S2=sweat(g);K=emp((0,0,0));box((0,0,0),(.46,.18,.34),mat('kof',(.35,.16,.06),.6),K,bev=.03);tor((0,0,.19),.07,.018,BLK(),K,(pi/2,0,0));WF=emp((0,0,-9));cap((0,0,-.3),(0,0,.62),.022,OAK(),WF);fl=box((.24,0,.42),(.48,.02,.34),WHT(),WF,bev=0)
    H=hud(('FINE. BYE, NATO!',.245,IST(),.74,2.00),('WAIT WAIT WAIT!',.25,UKT(),2.08,3.34),('1 : 1',.60,Y_(2.3),3.42,99),y=.91)
    def u(p,t):
        o=t>1.95;w=ease((t-.15)/1.75);x=mix(-.05,.86,w);y=mix(.95,1.75,w);a.root.location=(x,y,.05*abs(sin(t*9))*(t<1.9));a.root.rotation_euler=(0,0,(.5+1.2*sm(.1,.4,t))*(not o)+(-.35)*o);lg=.6*sin(t*9)*(.15<t<1.9);a.leg[0].rotation_euler=(lg,0,0);a.leg[1].rotation_euler=(-lg,0,0)
        a.pose(la=(.3,.05),ra=(.3,.05),le=.1,re=.1,brow=-.5,lid=.3,look=(0,.1)) if not o else (a.pose(la=(.3,.05),ra=(.95,-.5),le=.1,re=1.6,brow=.3,lid=.35,look=(-.8,0)) if t<3.4 else yes(a));a.idle(1.);a.mouth('flat' if not o else ('smirk' if t<3.4 else 'open'));K.location=(x+.34*(1 if o else .7),y-.22,.42)
        k=sm(2.0,2.35,t);g.root.location=(mix(-.72,-.34,k),mix(1.0,.85,k),-.22*k+.05*abs(sin(t*13))*o);g.root.rotation_euler=(0,0,.3+.35*k);g.pose(la=(1.9,.5),ra=(1.9,.2+.3*sin(t*13)),le=.4,re=.3,brow=.97,look=(.8,.3)) if o else cross_(g);g.idle(1.);g.mouth('open' if o else ('smirk' if t<1. else 'flat'));drip(S2,t if t>1.3 else -9)
        WF.location=(-.02,.55,1.15-.22*k) if t>2.2 else (0,0,-9);WF.rotation_euler=(0,.45*sin(t*11),0);titles(H,t);camh(mix(mix((-1.1,-2.0,1.5),(.1,-2.9,1.68),ease(t/1.2)),(.15,-2.7,1.62),k),(.12,1.3,1.38),31,t,.008+.05*math.exp(-abs(t-2.1)*7))
    return u
# ================================================================ STRATEGY
def e_strat():
    M=D.map(('Iceland',) if 0 else ());F=D.figs(M,1.);T=[]
    for i in range(9): o=warship(None,.13);T.append((o,-7.2-1.35*(i%3)-.5*(i//3),55.6-1.15*(i//3)+.2*(i%3),i))
    v=emp(tuple(M.P(-15.6,64.4,M.top)));r=mat('vlc',(.075,.07,.08),.95,noise=8);cyl((0,0,.18),.36,.40,r,v,r2=.09,v=14);cyl((0,0,.385),.075,.02,mat('lva',(1,.20,.01),.4,emit=5),v,v=12);SM=smoke(18,(.16,.15,.16),.85);LV=[sph((0,0,-9),(.035,)*3,mat('lva',(1,.20,.01),.4,emit=5),None,seg=8) for _ in range(16)];c0=M.P(-15.6,64.4,M.top+.40)
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,.88),('HUGE FLEET!',.34,UKT(),.96,2.88),('VOLCANOES!!',.33,mat('lvt',(1,.42,.08),.4,emit=2.4),3.66,99));a=(M.P(-4.5,54.6,.3),5.6,.72,-.03);b=(M.P(-17.8,64.3,.35),3.9,.62,.04)
    def u(p,t):
        for o,lo,la,i in T: f=max(0,t-.9);o.location=M.P(lo-.9*f,la+.75*f,.02+.012*sin(t*3+i));k=pops(t,.35+.05*i,9);o.scale=(.13*max(k,.001),)*3;o.rotation_euler=(0,0,pi+.75)
        e=t>3.5;q=max(0,t-3.55)
        for i,o in enumerate(SM): f=(t*.75+i/18)%1;o.location=c0+Vector((.10*sin(i*2.1+t)+.55*f*f,.0,1.35*f));o.scale=((.05+.24*f),)*3 if e else (.001,)*3
        for i,o in enumerate(LV): f=(q*1.3+i*.0625)%1;w=i*2.4;o.location=c0+Vector((.5*f*cos(w),.5*f*sin(w),1.1*f-1.5*f*f)) if e else (0,0,-9)
        (yes(F[0]) if t<2.8 else F[0].pose(la=(2.3,.5),ra=(2.3,.5),le=.3,re=.3,brow=.95));(F[1].pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.35,look=(.5,.2)) if t<3.4 else yes(F[1]))
        for c in F: c.idle(1.)
        F[0].mouth('open');F[1].mouth('smirk' if t<3.4 else 'open');titles(H,t);look(*fly(a,b,(t-2.75)/.75,2.),t=t,amt=.008+.04*math.exp(-abs(t-3.7)*5)*(t>3.5))
    return u
def e_vol():
    W_((.22,.26,.32),.9,(.62,.55,.50));land((.12,.22,.08));light((-4,-5,6),(0,1,1),620,.8,(1,.90,.80));light((4,-3,3),(0,1,1),180,1,(.6,.8,1));V=volc((0,11,0),1.75);light((0,9,7),(0,6,3),420,1.,(1,.40,.12));SM=smoke(34,(.13,.12,.13),.9);LV=[sph((0,0,-9),(.09,)*3,mat('lva',(1,.20,.01),.4,emit=5),None,seg=8) for _ in range(26)];P=airliner(None,.62);a=isl((-.98,1.0,0),.3,'grin',.72);g=gbr((.98,.95,0),-.3,'flat',.72);S2=sweat(g)
    B=emp((0,1.55,0));pa=mat('sgw',(.05,.22,.55),.5);[cap((d*.9,0,0),(d*.9,0,1.1),.035,OAK(),B) for d in(-1,1)];box((0,0,1.02),(2.15,.06,.42),pa,B,bev=.03);tx=text('EYJAFJALLAJÖKULL',(0,-.05,.955),.185,WE(1.5),B,ext=.004)
    H=hud(('2010',.55,INK(),.06,.80),('EUROPE: NO FLIGHTS!',.20,RDK(),.90,3.10),('HOW DO YOU SAY IT?!',.20,Y_(2.3),3.20,99),y=.93)
    def u(p,t):
        for i,o in enumerate(SM): f=(t*.45+i/34)%1;o.location=(.5*sin(i*2.1)*(.3+f)+2.6*f*f*(1 if i%2 else -1),11+.3*cos(i),4.1+3.4*f);o.scale=(.28+1.2*f,)*3
        for i,o in enumerate(LV): f=(t*.9+i/26)%1;w=i*2.4;o.location=(1.5*f*cos(w),10.6,4.1+3.2*f-4.4*f*f)
        q=ease((t-.5)/1.1);P.location=(mix(-2.6,-.55,q) if t<1.75 else mix(-.55,-3.4,ease((t-1.75)/1.1)),4.2,2.95+.05*sin(t*7));P.rotation_euler=(0,.05*sin(t*7),pi/2 if t<1.75 else pi/2+pi*ease((t-1.75)/.35))
        r=t>3.1;B.location=(0,1.55,mix(-1.6,0,ease((t-2.8)/.3)));a.pose(la=(.95,-.5),ra=(.95,-.5),le=1.6,re=1.6,brow=.2,look=(.6,0)) if r else a.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2,brow=.5);g.pose(la=(2.2,-.1),ra=(.5,.2),le=1.9,re=.3,brow=.98,look=(-.9*sin(t*9),.2)) if r else g.pose(la=(2.3,.5),ra=(2.3,.5),le=.3,re=.3,brow=.9,look=(-.4,.6))
        for c in(a,g): c.idle(1.)
        a.mouth('grin' if r else 'open');g.mouth('open' if sin(t*17)>0 or not r else 'flat');drip(S2,t if r else -9);titles(H,t);z=sm(2.95,3.3,t);camh(mix(mix((.6,-3.6,.9),(0,-3.1,1.3),ease(t/1.4)),(.05,-2.3,1.42),z),mix((0,5,2.35),(.02,1.2,1.42),z),33,t,.010+.05*math.exp(-abs(t-.15)*5))
    return u
# ================================================================ PARTNERS
def i_part():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((0,3,2),(9,.1,6),mat('wl8',(.07,.08,.28),.85),None,bev=0);p=gbr((-.82,.55,0),.35,'smirk',.78);c=isl((.82,.55,0),-.35,'smirk',.78);handset(p,1,False);handset(c,-1,False);n=am((0,1.75,.42),0,'smirk',.84);handset(n,1,False);handset(n,-1,False);S2=sweat(n);box((0,1.35,.48),(1.25,.55,.96),OAK(),None,bev=.03);box((0,1.05,.74),(.86,.04,.32),mat('npl',(.02,.08,.35),.4),None,bev=.02);text('USA',(0,1.02,.67),.22,WE(1.6),None,ext=.006);light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1));light((0,-.6,3.8),(0,1.8,1.8),260,.8,(1,.95,.88))
    H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,.86),('HELLO, USA?',.31,UKT(),.94,2.44),('ALSO: HELLO, USA?',.225,IST(),2.58,4.70),('AWKWARD!',.40,Y_(2.3),4.78,99),y=.88)
    def u(q,t):
        o=t>4.72;a=.9<t<2.45;b=2.5<=t<4.72
        for x,on,s,d in((p,a,1,1),(c,b,0,-1)):
            k=dict(la=(2.2,-.1),le=1.7,ra=(.9,.3),re=.5) if s==0 else dict(ra=(2.2,-.1),re=1.7,la=(.9,.3),le=.5);x.pose(**k,brow=(.3 if on else -.1) if not o else .97,look=(d*(.2 if not o else .95),.1),head=(0,0,0));x.idle(1.);x.mouth(('open' if sin(t*15)>0 else 'grin') if on else ('smirk' if not o else 'open'))
        n.pose(la=(2.2,-.1),ra=(2.2,-.1),le=1.7,re=1.7,brow=.3 if t<3.3 else .98,look=(-.9 if a else (.9 if b else .9*sin(t*13)),0),head=(0,0,(-.3 if a else (.3 if b else .35*sin(t*9)))));n.idle(1.);n.mouth('smirk' if t<3.3 else 'open');drip(S2,t if t>3.3 else -9);titles(H,t);z=sm(3.2,3.5,t)*(1-sm(4.65,4.9,t));camh(mix(mix((-.9,-2.1,1.3),(0,-3.0,1.68),ease(t/1.)),(0,-1.5,1.75),z),mix((0,1.1,1.40),(0,1.6,1.62),z),30,t,.008+.05*math.exp(-abs(t-4.8)*8))
    return u
# ================================================================ FINAL ROUND
def k_carr():
    def extra(M,F):
        O=[(carrier(None,.20,None,True,False),lo,la,i) for i,(lo,la) in enumerate(((-9.3,56.6),(-10.6,53.6)))];R=emp(tuple(M.P(-23.6,61.9,.06)));y=mat('dck',(1,.66,.02),.4);sph((0,0,.10),(.20,.15,.11),y,R,seg=18);sph((-.12,0,.27),(.10,.10,.10),y,R,seg=16);sph((-.23,0,.26),(.05,.05,.025),mat('dkb',(1,.25,.02),.4),R,seg=10);[sph((-.17,d*.075,.31),(.018,)*3,BLK(),R,seg=8) for d in(-1,1)]
        def u(t,v):
            for o,lo,la,i in O: a=ease((t-3.64-.16*i)/.45);o.location=M.P(lo-3*(1-a),la,.05+.012*sin(t*3+i)-.35*(1-a));o.rotation_euler=(0,.03*sin(t*2+i),.25);hid(o,t<3.62)
            k=max(.001,pops(t,2.55,9));R.scale=(1.3*k,)*3;R.rotation_euler=(.1*sin(t*4),.1*sin(t*5),.4*sin(t*2))
        return u
    return D.count(('LAST ROUND!',.37,Y_(2.4),.05,.68),[dict(i=1,t=0,tt=[('AIRCRAFT CARRIERS!',.215,Y_(2.4),.74,1.80),('ICELAND?',.38,IST(),1.88,2.46),('0',.85,WE(2.2),2.52,3.10)],kind='ship',n=0,org=(0,0,1,1,1),ts=9),dict(i=0,t=3.18,tt=[('THE UK?',.42,UKT(),3.14,3.58),('2!!',.80,WE(2.2),3.64,4.78)],kind='ship',n=0,org=(0,0,1,1,1),ts=9)],(4.86,'2 : 1 UK',.34,0),extra)
# ================================================================ 1973 (quiet)
def dusk():
    W_((.10,.10,.14),.8,(.42,.32,.28));s=Sea(cy=12,w=50,d=44,amp=.035,col=(.04,.06,.09));light((3.4,9,3.2),(0,2,.6),620,1.6,(1,.66,.42));light((-3,-3.4,4),(0,1,1),320,1.4,(.60,.68,.95));sph((1.7,24,3.4),(.8,.2,.8),mat('sun_',(1,.62,.36),.5,emit=2.2),None,seg=28);return s
def l_ship():
    s=dusk();B=hull(None,1.25,(.24,.27,.30),(.62,.64,.64));lp=sph((0,0,-9),(.05,)*3,mat('lmp',(1,.70,.35),.4,emit=6),None,seg=10);H=hud(('1973',.50,WE(1.6),.10,1.10),('A CRASH AT SEA',.25,WE(1.6),1.20,2.20),('ONE ENGINEER DIES',.225,WE(1.6),3.08,99),y=.88)
    def u(p,t): s.set(t*.6);z=s.h(0,4,t*.6);B.location=(.1,4.0,z+.05);B.rotation_euler=(.03*sin(t),.03*sin(t*.8),.35);lp.location=(.1+.75,4.25,z+1.95);titles(H,t);camh(mix((.1,-1.4,1.2),(0,-2.1,1.45),ease(p)),(0,3.6,1.15),28,t,.002)
    return u
def l_wreath():
    s=dusk();W=emp((0,0,0));g=mat('wrg',(.05,.20,.06),.9,noise=14);f=(mat('wrw',(.90,.88,.84),.8),mat('wrr',(.60,.03,.04),.8));[sph((.50*cos(a),.50*sin(a),.03*sin(i*2)),(.13,.13,.10),g,W,seg=12) for i,a in enumerate(i*pi/12 for i in range(24))];[sph((.50*cos(a),.50*sin(a),.11),(.075,.075,.055),f[i%2],W,seg=12) for i,a in enumerate(i*pi/6 for i in range(12))]
    H=hud(('NOBODY NEEDS THIS WAR',.180,WE(1.7),.06,99),y=.86)
    def u(p,t): s.set(t*.6);W.location=(0,1.7,s.h(0,1.7,t*.6)+.07);W.rotation_euler=(.05*sin(t),.05*sin(t*.9),.10*t);titles(H,t);camh(mix((.05,-1.3,1.55),(0,-1.5,1.65),ease(p)),(0,2.1,.72),28,t,.002)
    return u
# ================================================================ the open question
def n_last():
    s=daysea(.04);box((0,1.3,-.06),(4.4,2.6,.34),OAK(),None,bev=.03);br=mat('brl',(.34,.18,.07),.7,noise=8);cyl((0,.85,.47),.34,.72,br,None,bev=.03);[tor((0,.85,z),.345,.020,STEEL()) for z in(.28,.66)];cyl((0,.72,.86),.40,.04,WHT(),None,bev=.015);C=cod(None,.62);a=gbr((-.84,1.0,.11),.45,'smirk',.86);b=isl((.84,1.0,.11),-.45,'smirk',.86);H=hud(('THE LAST FISH!',.28,RDK(),.95,99),y=.91)
    def u(p,t):
        s.set(t);C.location=(0,.68,1.02+.02*abs(sin(t*15)));C.rotation_euler=(0,.05*sin(t*15),.10*sin(t*7));TL(C).rotation_euler=(0,0,.6*sin(t*20))
        for i,(c,d) in enumerate(((a,1),(b,-1))): fists(c,t,i,d);c.idle(1.);c.mouth('smirk' if sin(t*8+i)>0 else 'grin')
        titles(H,t);camh(mix((0,-.9,1.25),(0,-2.7,1.62),ease((t-.35)/1.)),mix((0,.8,1.12),(0,1,1.32),ease((t-.35)/1.)),30,t,.009)
    return u
def m_end(): return D.end(-1,.72,.06,1.32)
CUTS=[(0,a_noarmy,'cut'),(2.14,a_beat,'whip'),(5.45,b_vs,'whip'),(6.82,b_who,'cut'),(8.02,c_sold,'whip'),(14.96,d_fish,'whip'),(19.35,d_navy,'whip'),(22.74,d_cut,'cut'),(25.62,d_crash,'whip'),(27.78,d_nato,'cut'),(32.34,e_strat,'whip'),(37.00,e_vol,'whip'),(42.22,i_part,'whip'),(48.08,k_carr,'whip'),(53.98,l_ship,'black'),(58.56,l_wreath,'cut'),(59.86,n_last,'whip'),(61.98,m_end,'whip')]
END=64.7
