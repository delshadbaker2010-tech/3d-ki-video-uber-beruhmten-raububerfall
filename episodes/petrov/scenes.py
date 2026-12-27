"""Episode 7: Stanislav Petrov, 26 September 1983: the man who did not believe his computer. Shot list + sets."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
WE=lambda:mat('whe',(1,1,1),.4,emit=1.6);Y_=lambda e=1.8:mat('ttl',(1,.80,.35),.4,emit=e);RG=lambda:mat('rgl',(1,.10,.03),.4,emit=3);GG=lambda:mat('ggl',(.15,1,.45),.4,emit=2.2);UNI=lambda:mat('uni',(.13,.15,.095),.8);PNL=lambda:mat('pnl2',(.22,.27,.27),.55,.2)
# ---------------------------------------------------------------- cast
def officer(loc,rz=0,mood='flat',cap_=True,old=False,scale=1,k=0):
    su=mat('cardi',(.20,.10,.055),.9,noise=22) if old else UNI();c=Char(loc,rz,'plain',mood,scale,suit=su);H=c.head;hair(H,mat('oh%d%d'%(old,k),(.62,.61,.59) if old else [(.10,.045,.018),(.02,.015,.012),(.32,.16,.05)][k%3],.5),1);cap((0,-.215,.84),(0,-.165,1.1),.055,mat('shrt',(.72,.70,.58),.8),c.body)
    if not old:
        cap((0,-.266,.80),(0,-.220,1.08),.021,mat('tieo',(.05,.055,.04),.6),c.body);[box((.285*d,0,1.145),(.13,.11,.022),G() if k==0 else mat('sbd',(.35,.05,.04),.6),c.body) for d in(-1,1)];[sph((d*.13,-.225,.95),.017,G(),c.body,seg=10) for d in(-1,1)];tor((0,0,.60),.278,.028,mat('belt',(.15,.09,.04),.5),c.body).scale=(1,.84,1)
        if cap_: m=UNI();cyl((0,.02,.585),.355,.10,mat('cband',(.45,.04,.03),.6),H,bev=.02);cyl((0,.0,.69),.47,.10,m,H,r2=.40,bev=.03);sph((0,-.33,.545),(.23,.15,.022),BLK(),H);sph((0,-.37,.60),(.045,.02,.045),G(),H,seg=14)
        elif k: tor((0,.02,.42),.375,.018,DST(),H,(pi/2,0,pi/2));[sph((.355*d,.02,.36),(.05,.08,.09),DST(),H) for d in(-1,1)];tube([(-.35,-.05,.30),(-.27,-.28,.16),(-.10,-.36,.12)],.012,DST(),H)
    return c
def computer(loc=(0,0,0),rz=0,k=1.,face='flat'):
    """beige 1980s terminal with a face; returns pivot, screen material, eyes, mouths"""
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;b=mat('beige',(.62,.55,.40),.6);box((0,.10,.62),(1.0,.72,.86),b,e,bev=.08);box((0,.0,.08),(.86,.62,.16),b,e,bev=.03);m=mat('crt',(.015,.055,.035),.15,emit=.4);box((0,-.262,.66),(.80,.03,.62),mat('crtf',(.10,.09,.07),.5),e,bev=.02);box((0,-.275,.66),(.72,.03,.54),m,e,bev=.05);kb=box((0,-.55,.03),(.86,.30,.06),b,e,bev=.02);[box((-.34+.085*i,-.64+.08*j,.068),(.062,.055,.02),DST(),e,bev=.005) for i in range(9) for j in range(3)];g=GG();E=[]
    for d in(-1,1): q=emp((d*.17,-.30,.75),e);sph((0,0,0),(.06,.012,.085),g,q);E.append(q)
    M={'flat':[cap((-.13,-.30,.54),(.13,-.30,.54),.016,g,e)],'happy':[tube([(-.16,-.30,.58),(-.07,-.30,.50),(.07,-.30,.50),(.16,-.30,.58)],.018,g,e)],'angry':[box((0,-.30,.54),(.34,.02,.10),g,e,bev=.02)],'shy':[tube([(-.12,-.30,.52),(-.04,-.30,.56),(.04,-.30,.51),(.12,-.30,.55)],.016,g,e)]}
    M['flat']=M['flat']+[];
    def mouth(n): [[setattr(o,'hide_render',a!=n) for o in v] for a,v in M.items()]
    mouth(face);return e,m,E,mouth
_BR={}
def earth(loc=(0,0,0),r=.5,p=None):
    m=mat('earthm',(.03,.16,.42),.35);n=m.node_tree
    if not any(x.type=='VALTORGB' for x in n.nodes):
        b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');c=n.nodes.new('ShaderNodeTexCoord');t=n.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=1.9;t.inputs['Detail'].default_value=5;q=n.nodes.new('ShaderNodeValToRGB');E=q.color_ramp.elements;E[0].position=.515;E[0].color=(.02,.15,.45,1);E[1].position=.53;E[1].color=(.09,.34,.07,1);z=E.new(.62);z.color=(.42,.32,.12,1);n.links.new(c.outputs['Object'],t.inputs['Vector']);n.links.new(t.outputs[0],q.inputs[0]);n.links.new(q.outputs[0],b.inputs['Base Color'])
    e=emp(loc,p);e.scale=(r,)*3;s=sph((0,0,0),1,m,e,seg=56);[sph((0,0,d*.93),(.36,.36,.085),WHT(),e) for d in(-1,1)];w=mat('cld',(.95,.96,1),.9);R=random.Random(5)
    for i in range(9): a,b=R.random()*6.3,R.uniform(-.8,.8);[sph((1.03*cos(a+j*.13)*cos(b),1.03*sin(a+j*.13)*cos(b),1.03*sin(b)+.02*j),(.13,.13,.05),w,e,seg=12) for j in range(3)]
    return e
def rocket(loc=(0,0,0),k=1.,col=(.70,.72,.74),p=None,fl=False,rot=(0,0,0)):
    e=emp(loc,p,rot);e.scale=(k,)*3;m=mat('rk%.2f%.2f'%(col[0],col[1]),col,.35,.2);lathe([(.11,-.55),(.12,-.45),(.12,.25),(.085,.44),(.01,.62)],m,e,22);tor((0,0,.24),.12,.012,RED(),e);[box((.14*cos(a),.14*sin(a),-.46),(.14,.018,.20),RED(),e,bev=0,rot=(0,0,a)) for a in(0,pi/2,pi,3*pi/2)];e['f']=0;F=None
    if fl: F=emp((0,0,-.56),e);cyl((0,0,-.20),.02,.42,mat('fla',(1,.55,.12),.4,emit=8),F,v=16,r2=.09);cyl((0,0,-.12),.01,.26,mat('flb',(1,.92,.6),.4,emit=12),F,v=16,r2=.05)
    return e,F
def horn(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;lathe([(.09,-.25),(.10,-.05),(.16,.10),(.34,.34),(.36,.36),(.30,.33),(.10,.06),(.05,-.1)],mat('hrn',(.50,.09,.05),.4,.2),e,32).rotation_euler=(pi/2,0,0);return e
def lamp_(loc,k=1.):
    """spinning red alarm light; returns updater"""
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,-.02),.15,.08,DST(),e,bev=.01);m=mat('alm',(1,.05,.02),.2,emit=3);lathe([(.12,.02),(.125,.16),(.09,.25),(.02,.28)],m,e,24);L=light(loc,(loc[0],loc[1]-3,loc[2]),0,.05,(1,.08,.03),'SPOT',1.7);w=Vector(loc)+Vector((0,0,.12*k));L.location=w
    def u(t,on=1,g=900): a=t*7.5;aim(L,(w.x+3*sin(a),w.y-3*cos(a)*1.,w.z-1.0));L.data.energy=g*on;emis(m,(3+3*sin(a*2))*on+.1)
    return u
def room_(lit=1.,desk=True):
    """underground control room; the big map screen fills the back wall"""
    W_((.012,.016,.022),.5);floor((.05,.06,.065),.25);w=mat('bnk',(.13,.16,.16),.75,noise=3);box((0,5.0,3.),(14,.2,7),w,None,bev=0);[box((d*3.6,2,3.),(.2,8,7),w,None,bev=0) for d in(-1,1)];[box((d*3.0,4.7,3.),(.30,.4,7),PNL(),None,bev=.03) for d in(-1,1)];box((0,4.86,2.75),(4.9,.10,2.7),DST(),None,bev=.05);sc=mat('scr',(.012,.07,.09),.25,emit=.9);box((0,4.80,2.75),(4.6,.06,2.45),sc,None,bev=.02);g=mat('grid',(.08,.55,.60),.5,emit=.8);[box((0,4.75,1.7+.42*i),(4.5,.01,.010),g,None,bev=0) for i in range(6)];[box((-2.1+.6*i,4.75,2.75),(.010,.01,2.35),g,None,bev=0) for i in range(8)];l=mat('landm',(.10,.75,.45),.5,emit=.9);r=random.Random(3)
    for cx,cz,n,s in((-1.35,3.05,11,.30),(-1.05,2.1,6,.17),(1.0,3.15,15,.34),(.75,2.2,6,.20)): [sph((cx+r.gauss(0,s),4.745,cz+r.gauss(0,s*.45)),(r.uniform(.10,.22),.012,r.uniform(.07,.14)),l,seg=14) for _ in range(n)]
    if desk:
        for x in(-1.9,0,1.9): box((x,3.0,.55),(1.5,.7,.9),PNL(),None,bev=.04);box((x,2.72,1.15),(.62,.4,.46),mat('beige',(.62,.55,.40),.6),None,bev=.05);box((x,2.51,1.16),(.46,.02,.32),mat('crt',(.015,.055,.035),.15,emit=.4),None,bev=.03)
    light((0,3.4,3.6),(0,0,1.0),60*lit,1.6,(.35,.85,.95));light((-2.2,-2.4,3.4),(0,.4,1.3),170*lit,.4,WARM)
def console(y=-.62,z=.80):
    d=PNL();box((0,y,z-.35),(2.6,.62,.90),d,None,bev=.06);r=random.Random(6)
    for i in range(22): m=mat('btn%d'%(i%4),[(1,.55,.10),(.1,.8,.3),(.9,.85,.6),(.2,.45,1)][i%4],.4,emit=1.6);cyl((-1.1+.21*(i%11),y-.32,z-.05-.17*(i//11)),.038,.03,m,None,(pi/2,0,0),v=14)
def phone(loc=(0,0,0),k=1.,p=None):
    e=emp(loc,p);e.scale=(k,)*3;m=RED();lathe([(.26,0),(.27,.05),(.20,.16),(.14,.20)],m,e,28,sy=.85);cyl((0,-.10,.165),.105,.02,WHT(),e,(.45,0,0));[sph((.07*cos(a),-.115+.06*sin(a),.178+.035*sin(a)),.013,BLK(),e,seg=8) for a in[i*.63 for i in range(10)]];h=emp((0,.02,.27),e);cap((-.17,0,.02),(.17,0,.02),.034,m,h);[sph((d*.20,0,-.02),(.07,.07,.05),m,h) for d in(-1,1)];return e,h
def clockf(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cyl((0,.03,0),.5,.08,WHT(),e,(pi/2,0,0),v=56);tor((0,0,0),.5,.045,DST(),e,(pi/2,0,0));[box((.42*sin(a),-.02,.42*cos(a)),(.022,.01,.07),BLK(),e,bev=0,rot=(0,a,0)) for a in[i*pi/6 for i in range(12)]];H=emp((0,-.03,0),e);cap((0,0,-.04),(0,0,.24),.022,BLK(),H);M=emp((0,-.04,0),e);cap((0,0,-.05),(0,0,.36),.015,BLK(),M);X=emp((0,-.05,0),e);cap((0,0,-.08),(0,0,.40),.007,RED(),X);return e,H,M,X
def cape(): W_((.006,.008,.02),.5);r=random.Random(9);m=mat('star',(1,1,1),.5,emit=2);[sph((r.uniform(-16,16),26,r.uniform(-10,18)),r.uniform(.02,.06),m,seg=6) for _ in range(120)]
# ================================================================ HOOK
def a_hook():
    """the earth drops off its stand, he catches it"""
    room_();c=officer((0,.2,0),0,'open');e=earth((0,-.2,3.),.31);U=lamp_((1.5,2.2,3.0),1.3);light((.8,-2.6,2.4),(0,0,1.3),110,.3,(.75,.85,1))
    def u(p,t): U(t);k=min(1,t/.42);z=3.05-2.15*k*k if t<.42 else .90-.12*sin(pi*min(1,(t-.42)/.35));s=ease((t-.75)/.3);e.location=(.02,-.42,z+.06*s);e.rotation_euler=(.3,.2,t*2.2);c.pose(la=(.95,.0),ra=(.95,.0),le=.45,re=.45,head=(-.22*(t<.4)+.05,0,0),look=(0,.7*(t<.4)-.3),brow=.3*(1-s),browz=.05);c.mouth('open' if t<.75 else 'grin');c.idle(1.);c.wide(1.25-.2*s);camh(mix((.4,-3.3,1.4),(0,-2.7,1.5),ease(p)),(0,.0,1.55),25,t,.02+.10*math.exp(-abs(t-.42)*9)*(t>.42))
    return u
def a_ignore():
    room_();e,m,E,mo=computer((-.62,-.15,.75),.35,.95,'angry');box((-.62,-.1,.36),(1.2,.8,.75),PNL(),None,bev=.04);c=officer((.62,.25,0),.5,'smirk');U=lamp_((-1.6,2.2,3.0),1.3);light((.8,-2.6,2.4),(0,0,1.3),130,.3,(1,.85,.7));T=[text('!',(-.95+.33*i,-.5,2.05),.36,RG(),ext=.02) for i in range(3)]
    def u(p,t): U(t);e.rotation_euler=(0,.03*sin(t*44),.35+.03*sin(t*37));[setattr(o,'location',(-.95+.33*i,-.5,2.02+.09*abs(sin(t*11+i)))) for i,o in enumerate(T)];a=ease((t-.25)/.25);c.pose(la=(1.5*a+.2,.15),le=.05,ra=(.3,.45),re=1.2,head=(0,0,.45*a),lid=.35*a,brow=.1);c.live(t);mo('angry' if sin(t*26)>-.3 else 'flat');camh(mix((.1,-3.4,1.5),(.05,-2.8,1.5),ease(p)),(0,.0,1.45),25,t,.015)
    return u
def b_bunker():
    sky();forest(20,2,6.,16);box((0,4.6,.9),(3.6,2.2,1.8),mat('conc',(.30,.31,.30),.9,noise=5),None,bev=.05);sph((0,4.9,1.3),(2.6,1.6,1.1),mat('hill',(.05,.09,.035),.98,noise=8));box((0,3.42,.72),(1.0,.10,1.40),mat('bdr',(.20,.24,.20),.4,.5),None,bev=.02);[box((0,3.36,.35+.36*i),(.9,.03,.04),DST()) for i in range(3)];box((0,3.40,1.62),(.5,.08,.14),mat('hw',(1,.70,.30),.4,emit=5),None);light((0,2.9,1.6),(0,2.4,0),30,.2,WARM);sph((3.0,7.5,3.2),1.1,mat('rdome',(.70,.72,.74),.5));cyl((3.0,7.5,1.4),.7,2.4,mat('conc'),v=30);d=emp((-2.7,6.8,3.0));lathe([(.02,-.2),(.6,-.05),(1.0,.25),(.98,.27),(.55,.0),(.02,-.14)],mat('dsh',(.62,.65,.68),.4,.4),d,34).rotation_euler=(1.1,0,0);cyl((-2.7,6.8,1.5),.10,3.,DST());T=text('1983',(0,5.2,4.6),1.25,Y_(),ext=.05);G_=[officer((x,2.6,0),r_,'flat',scale=.72,k=1) for x,r_ in((-1.05,.1),(1.05,-.1))];light((-3,-3,5),(0,3,1),420,.5,MOON)
    def u(p,t): d.rotation_euler=(0,0,t*.9);T.scale=(ease((t-.48)*6) or .001,)*3;[c.live(t+i) for i,c in enumerate(G_)];camh(mix((.9,-4.2,1.1),(-.1,-2.6,1.4),ease(p)),(0,4,2.35),25,t,.02)
    return u
def b_desk():
    room_(.8);console();c=officer((0,.1,.0),0,'flat');cup=emp((0,-.07,-.33),c.elb[1]);cyl((0,0,0),.075,.15,WHT(),cup,v=24);e,m,E,mo=computer((-.92,-.55,.86),.5,.5,'flat');light((.8,-2.4,2.4),(0,0,1.4),70,.3,(.75,.9,1))
    def u(p,t): a=ease((t-.7)/.35)*(1-ease((t-1.6)/.3));c.pose(ra=(1.3+.5*a,-.05),re=1.1+.5*a,la=(1.0,.1),le=.6,head=(-.10*a,0,.05),lid=.42,brow=.1);c.live(t);c.mouth('open' if a>.4 else 'flat');camh(mix((.5,-2.9,1.6),(.05,-2.4,1.6),ease(p)),(0,0,1.45),26,t,.010)
    return u
def b_screen():
    room_(1.);A=[officer((x,1.7,0),pi,'flat',False,k=1+i) for i,x in enumerate((-1.45,1.45))];c=officer((0,.2,0),pi,'flat');W=emp((0,4.72,2.75));box((.55,0,0),(1.1,.012,.03),GG(),W,bev=0);B=sph((-1.3,4.70,3.0),(.05,.02,.05),RG())
    def u(p,t): W.rotation_euler=(0,-t*3,0);B.hide_render=True;[x.live(t+i) for i,x in enumerate(A)];c.pose(head=(-.05,0,.12*sin(t*2)));c.live(t);camh(mix((.9,-3.2,1.9),(.2,-2.6,2.0),ease(p)),(0,3,2.05),25,t,.012)
    return u
def b_war():
    """two rows of missiles face to face over the globe"""
    cape();e=earth((0,1.8,-.4),1.55);L=[]
    for i in range(9):
        for d,col in((-1,(.25,.40,.75)),(1,(.72,.16,.10))): a=d*(.34+.17*(i%5));q=.10+.22*(i//5);r_=1.55;r1,_=rocket((0,0,0),.60,col);r1.rotation_euler=(-.25+q,a,0);r1.location=(r_*sin(a)*1.12,1.8-.62-.25*q,-.4+r_*cos(a)*1.10-.1*q);L.append((r1,i,d))
    light((-3,-4,5),(0,1,1),620,.5,(1,.92,.82));light((3,-2,1),(0,1,1),260,.5,(.5,.6,1));T=text('ZERO CHILL',(0,.6,2.75),.40,WE(),ext=.012)
    def u(p,t): e.rotation_euler=(.2,.1,t*.25);[(setattr(r,'scale',(.60*(ease((t-.75-.11*i)*7) or .001),)*3),setattr(r.rotation_euler,'z',.05*sin(t*30+i)*(t>2.7))) for r,i,d in L];T.scale=(ease((t-2.70)*7) or .001,)*3;camh(mix((.5,-4.4,1.4),(0,-3.9,1.2),ease(p)),(0,1,1.15),25,t,.012)
    return u
# ================================================================ ALARM
def c_clock():
    W_((.02,.025,.03),.5);box((0,1,2),(6,.1,6),mat('bnk',(.13,.16,.16),.75,noise=3));e,H,M,X=clockf((0,.7,1.6),1.5);light((-1.4,-2,3),(0,.6,1.6),110,.2,WARM);light((1.5,-1.4,1.2),(0,.6,1.6),40,.2,COOL)
    def u(p,t): X.rotation_euler=(0,math.floor(t*4)*pi/30*3-1.2,0);M.rotation_euler=(0,pi/2,0);H.rotation_euler=(0,.13,0);camh(mix((.3,-2.6,1.5),(0,-1.9,1.6),ease(p)),(0,.6,1.6),27,t,.006)
    return u
def alarm_(big):
    def f():
        W_((.02,.015,.015),.5);box((0,1,2),(6,.1,6),mat('bnk',(.13,.16,.16),.75,noise=3));h=horn(None,1.7);h.location=(0,.55,1.35);h.rotation_euler=(-.1,0,.25 if big else -.2);U=lamp_((0,.6,2.35),1.7);W=[tor((0,0,0),.4,.018,mat('swv',(1,.75,.25),.4,emit=2.5),None,(pi/2,0,0)) for _ in range(4)];light((-1.4,-2,2.6),(0,.6,1.6),70,.2,WARM)
        def u(p,t): U(t,1,1200);j=.025*sin(t*60);h.scale=(1.7+j,)*3;[(setattr(o,'location',(.10*q*(1 if big else -1),.0-1.8*q,1.32)),setattr(o,'scale',(.8+2.2*q,)*3)) for i,o in enumerate(W) for q in[((t*1.9+i/4)%1)]];camh(mix((.7,-2.9,1.4),(.1,-2.4,1.6),ease(p)),(0,.5,1.72),25,t,.05,roll=.05*sin(t*9))
        return u
    return f
c_siren=alarm_(False);c_siren.__name__='c_siren'
e_loud=alarm_(True);e_loud.__name__='e_loud'
def crt_big():
    W_((.012,.016,.018),.5);box((0,.4,1.5),(3.4,.6,2.9),mat('beige',(.62,.55,.40),.6),None,bev=.18);box((0,.08,1.5),(2.5,.06,2.0),mat('crtf',(.10,.09,.07),.5),None,bev=.05);m=mat('crt2',(.03,.012,.010),.8,emit=.6);box((0,.04,1.5),(2.3,.06,1.8),m,None,bev=.08);g=mat('scl',(1,.2,.08),.5,emit=.10);[box((0,.005,.66+.09*i),(2.2,.004,.010),g,None,bev=0) for i in range(19)];return m
def c_launch():
    crt_big();r=mat('ltx',(1,.16,.05),.4,emit=4);T=text('LAUNCH',(0,-.03,1.62),.46,r,ext=.006);F=[box((0,-.02,1.62+d*.36),(1.95,.01,.05),r,None,bev=0) for d in(-1,1)];K=light((0,-1.6,1.6),(0,0,1.6),30,.4,(1,.2,.08));light((-1.8,-2.4,3),(0,.2,1.5),90,.3,(.7,.85,1))
    def u(p,t): on=t>.38 and sin((t-.38)*22)>-.35;T.hide_render=not on;[setattr(o,'hide_render',not on) for o in F];K.data.energy=45*on;camh(mix((.4,-3.3,1.5),(0,-2.35,1.6),ease(t/.55)),(0,0,1.55),26,t,.015+.05*math.exp(-abs(t-.4)*9)*(t>.4))
    return u
def c_missile():
    cape();e=earth((0,3.2,-2.4),2.9);r,F=rocket((0,0,0),1.5,fl=True);K=light((0,0,0),(0,1,-2),120,.2,(1,.6,.25),'POINT');sm=mat('smk2',(.55,.56,.60),1);S_=[(sph((0,0,-60),.1,sm,seg=12),i/26) for i in range(26)];light((-4,-4,4),(0,1,0),900,.5,(1,.92,.82))
    P=lambda q:Vector((-1.7+3.0*q,1.15-1.6*q,.25+1.55*sin(pi*q*.62)))
    def u(p,t):
        q=.08+.72*ease(t/2.3);a=P(q);d=(P(q+.02)-a).normalized();r.location=a;r.rotation_euler=d.to_track_quat('Z','Y').to_euler();F.scale=(1,1,1+.25*sin(t*50));K.location=a-d*1.1;e.rotation_euler=(.3,.1,t*.12)
        for o,f in S_: k=q*f;o.location=P(k)-d*.9 if q-k>.03 else (0,0,-60);o.scale=(.05+.22*(q-k),)*3
        camh((.2+.4*p,-4.2,1.3),mix((-.3,.8,.6),(.35,.4,1.1),ease(p)),25,t,.03)
    return u
def c_what():
    room_();c=officer((0,.2,0),0,'flat');U=lamp_((1.4,2.2,3.0),1.3);light((-1.2,-2.2,2.2),(0,.2,1.6),90,.2,WARM)
    def u(p,t): U(t);a=ease((t-.78)/.12);c.pose(la=(.3+.4*a,.2+.35*a),ra=(.3+.4*a,.2+.35*a),le=.4+1.5*a,re=.4+1.5*a,head=(-.03,.16*a,.0),look=(0,0),brow=.12,browz=.06*a);[setattr(b.location,'z',.545+(.075 if i else -.01)*a) for i,b in enumerate(c.brow)];c.idle(1. if not .35<t<.45 else 0);c.wide(1+.15*a);c.mouth('open' if .82<t<1.10 or 1.14<t<1.42 else 'sad' if a>.5 else 'flat');camh(mix((.1,-2.2,1.62),(0,-1.5,1.65),ease(t/.85)),(0,.1,1.60),28,t,.008)
    return u
def d_report():
    """dominoes: phone call, order, strike"""
    W_((.02,.02,.03),.5);floor((.14,.07,.035),.35);box((0,3,3),(14,.1,8),mat('dbk',(.06,.07,.11),.9));p_,h=phone((-1.25,-.35,0),1.1);D=[]
    for i in range(9): e=emp((-.80+.27*i,.0,0));m=mat('dom%d'%(i>5),[(.85,.82,.74),(.75,.07,.03)][i>5],.4);box((0,0,.33+.03*i),(.09,.42,.66+.06*i),m,e,bev=.02);D.append(e)
    r,F=rocket((1.75,.2,.62),1.05,(.72,.16,.10));light((-2,-3,3.6),(0,0,.5),210,.3,WARM);light((2.4,-2,2.4),(.5,0,.5),90,.3,(.6,.7,1));T=text('STRIKE BACK?',(.2,1.4,2.0),.36,RG(),ext=.012)
    def u(p,t):
        h.location=(0,.02,.27+.10*abs(sin(t*20))*(t<.9));h.rotation_euler=(0,.1*sin(t*40)*(t<.9),0)
        for i,e in enumerate(D): e.rotation_euler=(0,1.05*ease((t-.85-.13*i)/.22),0)
        q=max(0,t-2.15);r.location=(1.75,.2,.62+3.2*q*q);T.scale=(ease((t-2.0)*7) or .001,)*3;camh(mix((-.9,-3.3,1.3),(.55,-3.5,1.5),ease(t/2.2)),mix((-.5,0,.55),(.45,.2,.95),ease(t/2.2)),25,t,.012)
    return u
def d_over():
    crt_big();r=mat('ltx',(1,.16,.05),.4,emit=3);T=text('GAME OVER',(0,-.03,1.85),.30,r,ext=.006);T2=text('PLAYERS LEFT: 0',(0,-.03,1.28),.15,GG(),ext=.004);e=earth((0,-.18,1.0),.001);light((-1.8,-2.4,3),(0,.2,1.5),70,.3,(.7,.85,1));K=light((0,-1.6,1.6),(0,0,1.6),24,.4,(1,.2,.08))
    def u(p,t): T.hide_render=t<.5 or (t>1.0 and sin(t*18)<-.4);T2.hide_render=t<1.15;camh(mix((.25,-2.7,1.55),(0,-3.4,1.55),ease(p)),(0,0,1.52),26,t,.008)
    return u
def e_more():
    crt_big();r=mat('ltx',(1,.16,.05),.4,emit=2.6);T=text('MISSILES',(0,-.03,2.08),.26,r,ext=.004);N=text('1',(0,-.03,1.72),.42,r,ext=.004);R_=[]
    for i in range(5): e,_=rocket((-.72+.36*i,-.10,1.02),.38,(.80,.20,.10));R_.append(e)
    light((-1.8,-2.4,3),(0,.0,1.3),90,.3,(.8,.88,1));K=light((0,-1.6,1.6),(0,0,1.4),30,.4,(1,.2,.08))
    def u(p,t):
        TT=(-1,1.24,1.52,1.76,2.10);n=sum(t>x for x in TT);N.data.body=str(n);last=t-TT[n-1];[setattr(e,'scale',(.38*(ease((t-x)*9) or .001),)*3) for e,x in zip(R_,TT)];N.scale=(1+.5*math.exp(-last*9)*(n>1),)*3;K.data.energy=30+70*math.exp(-last*6)*(n>1);camh(mix((.35,-3.3,1.5),(0,-2.7,1.5),ease(p)),(0,0,1.48),26,t,.01+.05*math.exp(-last*7)*(n>1))
    return u
def e_comp():
    room_();box((0,.0,.36),(1.7,.9,.75),PNL(),None,bev=.04);e,m,E,mo=computer((0,-.05,.75),0,1.25,'happy');T=text('100% SURE',(0,-.2,2.28),.30,GG(),ext=.012);light((-1.2,-2.4,2.6),(0,0,1.4),120,.2,WARM)
    def u(p,t): e.rotation_euler=(0,.06*sin(t*9),.10*sin(t*4));e.location.z=.75+.04*abs(sin(t*9));T.scale=(ease((t-.48)*8) or .001,)*3;camh(mix((.4,-3.2,1.5),(0,-2.8,1.6),ease(p)),(0,0,1.60),25,t,.01)
    return u
def e_look():
    room_();c=officer((0,.55,0),0,'flat');A=[officer((x,y,0),r_,'flat',False,k=k) for x,y,r_,k in((-.95,.05,1.2,1),(.95,.05,-1.2,2),(-1.35,1.5,.9,3),(1.35,1.5,-.9,4))];U=lamp_((1.7,2.6,3.2),1.3);light((0,-2.6,2.8),(0,.5,1.4),120,.3,WARM);D=[sph((.30,-.20,.60),(.022,.02,.032),mat('swt',(.55,.78,1),.05,emit=.2),c.head,seg=12) for _ in range(2)]
    def u(p,t):
        U(t);a=ease((t-.15)/.2);[(x.pose(head=(0,0,(1-a)*-.9*(1 if i%2 else -1)),look=(0,0),brow=-.1),x.idle(1.),x.wide(1.15)) for i,x in enumerate(A)];c.pose(head=(.04,0,0),look=(.85*sin(t*6.5),0),brow=.3,browz=.05);c.idle(1.);c.wide(1.15);c.mouth('sad');[setattr(d,'location',(.30+.02*i,-.20,.60-.32*((t*.9+i*.5)%1))) for i,d in enumerate(D)];camh(mix((0,-3.6,1.55),(0,-2.3,1.6),ease(p)),(0,.5,1.52),25,t,.008)
    return u
def f_choice():
    W_((.02,.024,.04),.6);floor((.05,.06,.09),.25);box((0,4,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));c=officer((0,.4,0),0,'flat');e,m,E,mo=computer((-1.12,.0,.55),.35,.72,'happy');box((-1.12,.05,.27),(.75,.55,.55),PNL(),None,bev=.03);g=emp((1.12,.0,.98));p_=mat('gutm',(.80,.16,.17),.6);sph((0,0,0),(.40,.30,.38),p_,g);sph((0,-.29,-.12),(.035,.02,.035),mat('gutd',(.45,.12,.12),.6),g);[sph((d*.13,-.265,.10),(.075,.04,.09),mat('eyew',(.95,.95,.95),.12),g) for d in(-1,1)];[sph((d*.13,-.30,.10),(.035,.02,.045),BLK(),g) for d in(-1,1)];tube([(-.10,-.31,-.03),(-.03,-.325,-.07),(.03,-.325,-.07),(.10,-.31,-.03)],.014,mat('gutd'),g);box((1.12,.05,.27),(.75,.55,.55),PNL(),None,bev=.03);A=text('COMPUTER',(-.98,-.1,1.62),.165,GG(),ext=.008);B=text('GUT',(1.12,-.1,1.62),.30,mat('gtx',(1,.45,.40),.4,emit=2),ext=.008);light((-2,-3,3.6),(0,.4,1.2),270,.4,(1,.9,.8));light((2.4,-2.2,2.4),(0,.4,1.2),120,.4,COOL)
    def u(p,t): k=-.6*ease((t-.9)*6)+1.2*ease((t-1.85)*5)-.6*ease((t-2.6)*6);s=ease((t-2.6)*6);A.scale=(ease((t-1.25)*8) or .001,)*3;B.scale=(ease((t-2.38)*8) or .001,)*3;e.location.z=.55+.05*abs(sin(t*8))*(.9<t<1.9);g.location.z=.98+.07*abs(sin(t*8))*(1.85<t<2.8);g.scale=(1+.03*sin(t*5),1,1-.03*sin(t*5));c.pose(head=(0,.08*s,k),look=(k*1.2,-.2),la=(.3+.3*s,.2+.5*s),ra=(.3+.3*s,.2+.5*s),le=.4+1.4*s,re=.4+1.4*s,brow=.3,browz=.05);c.live(t);c.wide(1.12);c.mouth('sad' if s>.5 else 'flat');camh(mix((0,-4.2,1.5),(0,-3.6,1.5),ease(p)),(0,.3,1.30),24,t,.010)
    return u
# ================================================================ THE THOUGHT
def g_think():
    room_(.7);c=officer((0,.2,0),.2,'flat');light((-1.2,-2.2,2.2),(0,.2,1.6),100,.2,WARM);Q=text('?',(.62,.1,2.15),.55,Y_(2),ext=.03)
    def u(p,t): c.pose(ra=(1.9,-.28),re=1.75,la=(.6,-.2),le=1.2,head=(.05,.10,.15),look=(.5,.6),brow=-.15,lid=.2);c.live(t);Q.scale=(ease((t-.55)*7) or .001,)*3;Q.rotation_euler=(pi/2,.2*sin(t*5),0);camh(mix((.2,-2.6,1.6),(.05,-2.0,1.65),ease(p)),(.08,.1,1.65),27,t,.008)
    return u
def g_five():
    W_((.02,.024,.035),.5);box((0,3,3),(14,.1,8),mat('dbk',(.06,.07,.11),.9));box((0,0,.62),(3.2,1.3,.10),PNL(),None,bev=.02);box((0,.1,.3),(2.8,.9,.6),PNL());c=officer((0,1.25,.0),0,'flat');R_=[rocket((-.92+.46*i,-.15,1.02),.62,(.80,.20,.10))[0] for i in range(5)];light((-1.8,-2.8,3.4),(0,.2,1.1),190,.25,WARM);light((2,-1.6,2.2),(0,.4,1.1),70,.3,COOL);h=emp((0,0,0),None,(-.15,0,0));arm_(h,(.10,1.,.15),UNI())
    def u(p,t):
        i=min(4,max(0,(t-.35)*3.2));x=-.92+.46*i;h.location=(x,.18,1.50+.05*abs(sin((t-.35)*3.2*pi)));h.rotation_euler=(.5,0,0);[setattr(r.location,'z',1.02+.10*max(0,1-abs(i-j)*2.2)) for j,r in enumerate(R_)];d=ease((t-1.55)*5);c.pose(head=(.12*(1-d),.15*d,-.25+.25*(i/2)*(1-d)+.25*d),look=((i/2-1)*(1-d),-.5*(1-d)),brow=-.1,browz=.03,la=(.3,.2),ra=(.4,.1));[setattr(b.location,'z',.545+(.07 if j else 0)*d) for j,b in enumerate(c.brow)];c.live(t);camh(mix((.5,-3.5,1.7),(0,-3.1,1.6),ease(p)),(0,.4,1.42),25,t,.010)
    return u
def g_sense():
    W_((.012,.014,.024),.5);floor((.035,.04,.06),.3);box((0,4,3),(16,.1,10),mat('szw',(.035,.045,.075),.9));A=text('5',(-.72,.3,1.45),1.35,WE(),ext=.06);B=text('???',(.85,.3,1.45),.75,RG(),ext=.05);[rocket((-1.5+.21*i,1.8+.5*(j%2),.42+.55*j),.42,(.30,.34,.42))[0] for i in range(15) for j in range(5)];light((-2,-3,3.6),(0,.4,1.2),230,.4,(1,.9,.8));light((2.4,-2.2,2.4),(0,1,1.2),130,.4,COOL)
    def u(p,t): A.scale=(ease(t*8) or .001,)*3;B.scale=(ease((t-.34)*8) or .001,)*3;camh(mix((.3,-3.8,1.5),(0,-3.4,1.5),ease(p)),(.05,.6,1.45),25,t,.010)
    return u
def g_radar():
    W_((.010,.014,.014),.5);box((0,.5,1.5),(5,.3,5),PNL(),None);cyl((0,.30,1.5),1.12,.16,DST(),None,(pi/2,0,0),v=64,bev=.03);cyl((0,.20,1.5),1.0,.02,mat('rsc',(.008,.05,.025),.15,emit=.5),None,(pi/2,0,0),v=64);[tor((0,.18,1.5),r,.008,GG(),None,(pi/2,0,0)) for r in(.33,.66,.98)];[box((0,.18,1.5),s,GG(),None,bev=0) for s in((1.96,.008,.010),(.010,.008,1.96))];W=emp((0,.17,1.5));SW=[]
    for i in range(14): m=mat('sw%d'%i,(.15,1,.45),.4,emit=2.6*(1-i/14)**2+.02);q=emp((0,.002*i,0),W,(0,i*.07,0));me=bpy.data.meshes.new('sw');me.from_pydata([(0,0,0),(0,0,.97),(-.97*sin(.075),0,.97*cos(.075))],[],[(0,1,2)]);me.materials.append(m);o=bpy.data.objects.new('sw',me);lib.S.collection.objects.link(o);o.parent=q
    T=text('NOTHING',(0,.10,.92),.27,WE(),ext=.006);light((-1.6,-2.2,3),(0,.3,1.5),60,.3,WARM);light((0,-1.2,1.5),(0,.3,1.5),10,.6,(.2,1,.5))
    def u(p,t): W.rotation_euler=(0,t*3.4,0);T.scale=(ease((t-1.62)*7) or .001,)*3;camh(mix((.45,-2.9,1.45),(0,-2.4,1.5),ease(p)),(0,.2,1.5),25,t,.008)
    return u
def h_phone():
    room_(.6);box((0,0,.70),(2.6,1.2,.10),PNL(),None,bev=.02);e,h=phone((0,.0,.75),1.5);H=emp((0,0,0),None,(0,0,0));arm_(H,(.35,-1.,.35),UNI());light((-1.4,-2.0,2.6),(0,0,.9),120,.2,WARM);light((1.5,-1.0,1.8),(0,0,.9),50,.2,(1,.2,.1))
    def u(p,t): a=ease((t-.12)/.22);b=ease((t-.55)/.35);H.location=mix((.9,-1.0,1.6),(.02,-.03,1.26),a);H.location.z+=.85*b;h.location=(0,.02,.27+.57*b);h.rotation_euler=(0,.25*b,0);camh(mix((.6,-2.2,1.6),(.1,-1.9,1.5),ease(p)),(0,0,1.10+.2*b),27,t,.012+.03*math.exp(-abs(t-.34)*10))
    return u
def withphone(c):
    m=RED();e=emp((.40,-.10,.27),c.head,(0,.0,.35));cap((0,0,.13),(0,-.02,-.15),.030,m,e);sph((-.03,0,.17),(.06,.06,.06),m,e);sph((-.03,-.06,-.19),(.06,.06,.06),m,e);tube([(0,-.03,-.24),(.03,-.10,-.6),(.0,-.2,-1.1)],.012,m,e);return e
def h_say():
    room_();c=officer((0,.2,0),0,'flat');withphone(c);U=lamp_((-1.5,2.4,3.0),1.3);light((-1.2,-2.2,2.2),(0,.2,1.6),100,.2,WARM);light((1.4,-1.8,1.8),(0,.2,1.6),30,.2,COOL)
    def u(p,t): U(t,1-ease((t-1.1)/.3));c.pose(ra=(2.05,-.02),re=1.55,la=(.2,.15),head=(.02,0,-.06),look=(0,0),brow=-.18);c.idle(1. if not 1.25<t<1.35 else 0);sp=.12<t<.36 or .48<t<.80 or .80<t<1.18;c.talk(t) if sp else c.mouth('flat');camh(mix((-.1,-2.2,1.62),(0,-1.45,1.62),ease(p)),(.02,.1,1.60),28,t,.006)
    return u
def h_coin():
    room_(.7);c=officer((0,.75,0),0,'flat');e=emp((0,-.35,1.6));cyl((0,0,0),.30,.05,G(),e,(pi/2,0,0),v=48,bev=.012);A=text('YES',(0,-.035,0),.19,BLK(),e,ext=.004);B=text('NO',(0,.035,0),.22,BLK(),e,(pi/2,0,pi),.004);T=text('50 / 50',(0,.55,2.42),.42,Y_(2),ext=.015);light((-1.6,-2.4,3.),(0,0,1.6),170,.2,WARM);light((1.6,-2,1.6),(0,0,1.5),60,.2,COOL)
    def u(p,t): q=(t%1.75)/1.75;z=1.15+1.15*4*q*(1-q)*.85;e.location=(0,-.45,z);e.rotation_euler=(t*17,0,0);c.pose(la=(1.15,-.1),ra=(1.15,-.1),le=.5,re=.5,head=(-.18+.3*(1.9-z)*.6,0,.04*sin(t*3)),look=(0,(z-1.5)*1.3),brow=.3,browz=.04);c.live(t);c.wide(1.1);c.mouth('sad' if t>1.6 else 'flat');T.scale=(ease((t-3.10)*7) or .001,)*3;camh(mix((.4,-3.5,1.6),(0,-3.0,1.65),ease(p)),(0,.2,1.65),25,t,.010)
    return u
# ================================================================ THE WAIT
def i_wait():
    room_(.6,False);e,H,M,X=clockf((0,1.9,2.35),1.15);c=officer((0,.2,0),0,'flat');A=[officer((x,.9,0),r_,'flat',False,k=k) for x,r_,k in((-1.0,.35,1),(1.0,-.35,2))];light((-1.4,-2.6,2.8),(0,.3,1.5),130,.2,WARM);light((0,.4,3.6),(0,1.9,2.3),60,.3,WARM)
    def u(p,t): n=math.floor(t*4)/4;X.rotation_euler=(0,n*4*pi/30*2,0);M.rotation_euler=(0,2.1+.5*n,0);H.rotation_euler=(0,.3,0);[(x.pose(head=(-.12,0,0),look=(0,.8),lid=0),x.idle(1.)) for x in A];c.pose(head=(0,0,0),look=(.7*sin(t*2.2),.0),brow=.25,browz=.03,la=(.9,-.35),ra=(.9,-.35),le=1.5,re=1.5);c.idle(1.);c.mouth('sad');camh(mix((.25,-3.4,1.6),(0,-2.9,1.7),p),(0,.6,1.85),25,t,.004)
    return u
def i_then():
    room_(.5,False);c=officer((0,.2,0),0,'flat');light((-1.0,-1.8,2.1),(0,.2,1.65),55,.15,WARM);D=sph((.30,-.20,.60),(.022,.02,.032),mat('swt',(.55,.78,1),.05,emit=.2),c.head,seg=12)
    def u(p,t): c.pose(look=(.5*(1 if t<.65 else -1),.1),brow=.3,browz=.03);c.idle(1.);c.wide(1.22);D.location=(.29,-.22,.62-.42*p);camh(mix((0,-1.35,1.65),(0,-1.0,1.66),p),(0,.0,1.64),31,0,0)
    return u
def i_relief():
    room_(1.2);c=officer((0,.35,0),0,'grin');A=[officer((x,y,0),r_,'grin',False,k=k) for x,y,r_,k in((-.95,.15,.5,1),(.95,.15,-.5,2),(-1.3,1.5,.2,3),(1.3,1.5,-.2,4))];light((0,-2.6,2.8),(0,.5,1.4),150,.3,WARM);r=random.Random(4);P=[(box((0,0,-9),(.05,.012,.07),mat('cf%d'%(i%4),[(.9,.2,.1),(.95,.75,.1),(.2,.6,.9),(.2,.75,.3)][i%4],.6),None,bev=0),r.uniform(-1.5,1.5),r.uniform(-.6,1.),r.random()) for i in range(40)]
    def u(p,t):
        a=ease((t-.42)/.2)
        for i,x in enumerate(A): j=abs(sin(t*8+i))*a;x.root.location.z=.16*j;x.pose(la=(.3+2.4*a,.25),ra=(.3+2.4*a,.25),le=.2,re=.2,browz=.05*a);x.live(t+i);x.mouth('grin' if a>.4 else 'flat')
        c.pose(la=(.2,.1),ra=(.2+1.75*a,-.1*a),re=.2+1.4*a,head=(.12*a,0,0),lid=.9*a,brow=.25);c.idle(1.);c.mouth('smirk' if a>.4 else 'flat')
        for o,x,y,f in P: o.location=(x+.1*sin(t*5+f*6),y,3.2-(t-.45)*1.9-f*1.0) if t>.45 else (0,0,-9);o.rotation_euler=(t*6+f*6,t*5,f*6)
        camh(mix((0,-3.5,1.5),(0,-3.0,1.55),ease(p)),(0,.5,1.50),25,t,.012)
    return u
def i_world():
    cape();e=earth((0,1.2,1.3),1.05);light((-4,-4,4),(0,1,1.3),800,.4,(1,.93,.82));light((3,3,2),(0,1,1.3),260,.5,(.4,.6,1));sg=emp((0,0,0),e);w=mat('eyew',(.95,.95,.95),.12)
    F=emp((0,.12,1.38));[sph((d*.28,0,.10),(.17,.09,.21),w,F) for d in(-1,1)];[sph((d*.27,-.085,.10),(.08,.03,.10),BLK(),F) for d in(-1,1)];[sph((d*.27+.03,-.115,.14),.022,mat('glint',(1,1,1),.2,emit=1.5),F,seg=10) for d in(-1,1)];tube([(-.26,.0,-.20),(-.10,-.05,-.36),(.10,-.05,-.36),(.26,.0,-.20)],.030,mat('mouthd',(.09,.01,.01),.6),F)
    def u(p,t): e.rotation_euler=(.2,.1,t*.8);j=.06*abs(sin(t*7));e.location.z=1.3+j;F.location=(0,.12,1.38+j);F.rotation_euler=(0,.08*sin(t*5),0);camh(mix((.4,-3.9,1.4),(0,-3.3,1.45),ease(p)),(0,1,1.35),31,t,.010)
    return u
# ================================================================ WHAT WAS IT
def sat(k=1.):
    e=emp();e.scale=(k,)*3;cyl((0,0,0),.30,.95,mat('satb',(.75,.55,.16),.3,.7),e,(0,pi/2,0),v=30,bev=.03);[box((0,d*1.15,0),(.62,1.45,.03),mat('sol',(.03,.07,.30),.2,.4),e,bev=0) for d in(-1,1)];[box((-.2+.2*i,d*1.15,.02),(.012,1.45,.01),STEEL(),e,bev=0) for i in range(3) for d in(-1,1)];cyl((.62,0,0),.20,.34,DST(),e,(0,pi/2,0),v=30,r2=.24);m=mat('lns',(.05,.12,.25),.05,.3,emit=.3);sph((.80,0,0),(.05,.19,.19),m,e);return e,m
def j_sat():
    cape();E=earth((.4,4.6,-2.2),3.);e,m=sat(.95);light((-4,-4,4),(0,1,1),800,.4,(1,.93,.82));light((3,-2,0),(0,1,1),160,.5,(.4,.6,1))
    def u(p,t): E.rotation_euler=(.3,.1,t*.15);e.location=(-.25+.2*t,.6,1.55+.04*sin(t*3));e.rotation_euler=(.55,.75,.35+.05*sin(t*2));emis(m,.3+2*(sin(t*12)>.4));camh(mix((.7,-3.6,1.2),(.2,-3.1,1.4),ease(p)),(.05,.9,1.05),25,t,.015)
    return u
def j_sun():
    cape();E=earth((.2,4.2,-3.0),3.2);S_=sph((-1.55,6.5,3.6),.75,mat('sunm',(1,.80,.30),.4,emit=9));e,m=sat(.62);e.location=(1.05,.9,2.35);e.rotation_euler=(.4,1.0,2.8);w=mat('cld2',(1,.97,.90),.9,emit=.25);C_=[sph((-.35+.32*i,1.7,.20+.07*sin(i*2)),(.34,.25,.19),w,seg=20) for i in range(5)];bm=mat('bmm',(1,.85,.45),.4,emit=5);A=emp();cap((0,0,0),(0,0,1),.030,bm,A);B=emp();cap((0,0,0),(0,0,1),.030,bm,B);F=sph((.85,.7,2.05),.01,mat('flr',(1,.95,.8),.4,emit=14));K=light((-3,1,4),(0,2,0),700,.4,(1,.85,.55));light((3,-3,3),(0,1,1),160,.5,(.5,.65,1))
    def ln(o,a,b,k): a=Vector(a);d=(Vector(b)-a);o.location=a;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.scale=(1,1,max(.001,d.length*k))
    def u(p,t): ln(A,(-1.35,5.8,3.2),(.25,1.55,.38),ease(t/.35));k=ease((t-.42)/.25);ln(B,(.25,1.55,.38),(.85,.7,2.05),k);hid(B,t<.42);f=ease((t-.66)*8);F.scale=((.11+.03*sin(t*30))*f*1. or .001,)*3;camh(mix((.4,-3.6,1.6),(.1,-3.2,1.6),ease(p)),(.05,2,1.45),25,t,.010)
    return u
def j_ww3():
    W_((.20,.36,.70),1.,(.75,.82,.92));clouds(12,-.6,6,(.95,.95,.98));m=mat('sunc',(1,.62,.06),.5,emit=.9);e=emp((0,1,1.5));sph((0,0,0),(.85,.60,.85),m,e,seg=48);R_=emp((0,.1,0),e)
    for i in range(12): a=i*pi/6;cyl((1.12*cos(a),0,1.12*sin(a)),.15,.38,mat('sray',(1,.45,.04),.5,emit=.9),R_,(0,pi/2-a,0),v=14,r2=.01)
    g=emp((0,-.52,.16),e);l=mat('lens',(.006,.006,.008),.06);[sph((d*.29,-.05,0),(.25,.06,.18),l,g) for d in(-1,1)];cap((-.10,-.08,.05),(.10,-.08,.05),.025,l,g);tube([(-.24,-.56,-.26),(-.08,-.60,-.36),(.10,-.60,-.34),(.30,-.54,-.20)],.032,mat('mouthd',(.09,.01,.01),.6),e);T=text('OOPS',(0,-.3,3.0),.55,WE(),ext=.02);light((-2,-4,4),(0,1,1.5),260,.5,(1,.95,.85))
    def u(p,t): R_.rotation_euler=(0,t*.8,0);e.rotation_euler=(0,.10*sin(t*4),0);g.location=(0,-.52,.16-.16*ease((t-1.35)/.25));T.scale=(ease((t-1.40)*7) or .001,)*3;camh(mix((.4,-4.0,1.5),(0,-3.6,1.7),ease(p)),(0,1,1.72),25,t,.010)
    return u
def j_bruh():
    room_(.9);c=officer((0,.2,0),0,'flat');light((-1.2,-2.2,2.2),(0,.2,1.6),110,.2,WARM)
    def u(p,t): c.pose(la=(.1,.1),ra=(.1,.1),lid=.42,brow=.02);c.idle(1.);camh(mix((0,-2.0,1.62),(0,-1.4,1.62),p),(0,.1,1.60),29,0,0)
    return u
# ================================================================ NO MEDAL
def k_medal():
    W_((.03,.03,.04),.5);box((0,0,-.05),(6,4,.1),WOOD());b=mat('mbx',(.30,.02,.03),.6);box((0,0,.12),(1.3,1.0,.24),b,None,bev=.03);box((0,0,.225),(1.12,.82,.04),mat('velv',(.03,.03,.10),.95),None,bev=0);l=emp((0,.5,.24));box((0,-.5,.05),(1.3,1.0,.10),b,l,bev=.03);f=emp((0,-.05,.30));sph((0,0,0),(.05,.02,.02),BLK(),f,seg=12);W=[]
    for d in(-1,1): h=emp((0,0,.02),f);sph((d*.055,.01,.01),(.055,.028,.006),mat('flw',(.75,.85,.95),.2),h);W.append((h,d))
    T=text('EMPTY',(0,.03,.26),.22,Y_(1.4),None,(0,0,0),.004);light((-1.4,-1.6,2.6),(0,0,.2),95,.2,WARM);light((1.4,.8,1.8),(0,0,0),35,.3,COOL)
    def u(p,t): l.rotation_euler=(1.9*ease((t-.08)/.32),0,0);q=max(0,t-.35);f.location=(.25*sin(q*7),-.05-.1*q,.32+.9*q);[setattr(h.rotation_euler,'y',d*.9*sin(t*70)) for h,d in W];T.scale=(ease((t-.72)*8) or .001,)*3;camh(mix((.4,-2.2,1.9),(.0,-1.9,1.85),ease(p)),(0,.10,.32),27,t,.010)
    return u
def k_angry():
    desk();c=officer((0,.05,0),0,'sad');A=[officer((d*.88,.25,0),d*1.15,'open',k=3+i) for i,d in enumerate((-1,1))];light((-1.4,-2.8,3.),(0,0,1.4),170,.2,WARM);light((1.6,-2.4,2.),(0,0,1.4),60,.3,COOL);Q=[text('?!',(x,-.1,2.35),.32,RG(),ext=.012) for x in(-.75,0,.75)]
    for o in lib.S.objects:
        if o.type=='MESH' and abs(o.location.y-.15)<.01 and abs(o.location.z-.78)<.02: o.hide_render=True
        if o.type=='MESH' and abs(o.location.y+.4)<.01 and abs(o.location.z-.38)<.02: o.hide_render=True
    def u(p,t): c.root.scale=(1.-.06*ease(t/.6),)*3;c.pose(la=(.1,.03),ra=(.1,.03),head=(.10,0,.18*sin(t*7)),look=(.8*sin(t*7),.4),brow=.35,browz=.03);c.idle(1.);c.wide(1.15);[(x.pose(**{('ra','la')[i]:(1.4+.25*sin(t*14+i),.0),('re','le')[i]:.15},head=(.05,0,.08*sin(t*16+i)),brow=-.5,lean=.13+.05*sin(t*14+i)),x.live(t+i),x.talk(t*1.2+i)) for i,x in enumerate(A)];[(setattr(o,'location',(o.location.x,-.1,2.32+.09*abs(sin(t*9+i)))),setattr(o,'hide_render',t<.2+.3*i)) for i,o in enumerate(Q)];camh(mix((.2,-3.4,1.5),(0,-3.0,1.55),ease(p)),(0,.1,1.52),25,t,.018)
    return u
def k_paper():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,4,.1),WOOD());e=emp((0,0,.02));P_=mat('newsp',(.74,.71,.62),.9);box((0,0,0),(1.7,2.2,.012),P_,e,bev=0);T=lambda s,y,z:text(s,(0,y,.010),z,BLK(),e,(0,0,0),.002);T('THE NEWS',.90,.17);box((0,.76,.008),(1.5,.012,.003),BLK(),e,bev=0);T('HE SAVED',.55,.27);T('THE WORLD',.27,.25);[box((-.40+.80*c_,-.02-.085*i-(.0),.008),(.66,.022,.003),mat('lin',(.25,.24,.22),.9),e,bev=0) for c_ in(0,1) for i in range(12) if not(c_ and i<7)];box((.40,-.28,.009),(.66,.60,.004),mat('pho',(.35,.38,.38),.8),e,bev=0);sph((.40,-.22,.014),(.14,.16,.008),mat('phs',(.70,.60,.50),.8),e);sph((.40,-.50,.012),(.24,.10,.006),UNI(),e);box((.40,-.09,.018),(.30,.07,.006),UNI(),e,bev=0);light((-1.4,-1.2,2.2),(0,0,0),80,.2,WARM);light((1.4,.8,1.8),(0,0,0),30,.3,COOL)
    def u(p,t): a=ease(t/.45);e.rotation_euler=(0,0,(1-a)*7+.08);e.scale=(.2+.8*a,)*3;camh(mix((.25,-1.5,2.5),(0,-.85,2.45),ease(p)),(0,.08,0),25,t,.008+.03*math.exp(-abs(t-.45)*9))
    return u
def k_hero():
    W_((.05,.045,.04),.5);box((0,2.2,2.4),(8,.1,6),mat('kwl',(.42,.36,.22),.85),None,bev=0);boxes_=[box((-3.+.42*i,2.13,2.4),(.10,.01,6),mat('kst',(.48,.42,.28),.85),None,bev=0) for i in range(15)];floor((.20,.10,.05),.4);box((.0,-.25,.72),(1.9,.85,.07),WOOD(),None,bev=.02);[box((x,-.2,.35),(.09,.6,.70),WOOD()) for x in(-.85,.85)];box((1.25,2.10,1.95),(1.1,.10,1.2),WHT(),None,bev=.02);box((1.25,2.05,1.95),(.95,.05,1.05),mat('evs',(.95,.55,.30),.4,emit=1.4),None,bev=0);[box((1.25,2.02,1.95),s,WHT(),None,bev=0) for s in((.05,.03,1.05),(.95,.03,.05))];c=officer((0,.40,0),0,'smirk',False,True);e=earth((-.52,-.30,1.02),.24);cyl((-.52,-.30,.79),.10,.06,WOOD());g=emp((.52,-.35,.755));cyl((0,0,.09),.075,.18,mat('tea',(.55,.20,.04),.1,emit=.2),g,v=24);tor((.10,0,.09),.045,.012,STEEL(),g,(pi/2,0,0));s_=mat('stm',(.9,.9,.95),1,alpha=.25);SM=[sph((0,0,0),.03,s_,g,seg=10) for _ in range(5)];light((1.6,-2.2,2.8),(0,.2,1.2),150,.3,(1,.80,.55));light((-1.8,-2,2.),(0,.2,1.2),50,.3,COOL)
    def u(p,t): e.rotation_euler=(.2,.1,t*1.3);a=ease((t-1.7)/.35);c.pose(la=(1.0,.10),le=.45,ra=(.9+.2*a,.10+.35*a),re=.5+1.2*a,head=(.05,.10*a,.25-.25*a),look=(-.4*(1-a),-.3*(1-a)),lid=.22,browz=.03*a,brow=.15);c.live(t);[setattr(o,'location',(.02*sin(t*3+i),0,.22+.28*((t*.5+i/5)%1))) for i,o in enumerate(SM)];camh(mix((-.5,-3.0,1.5),(.05,-2.5,1.5),ease(p)),(0,.2,1.32),25,t,.010)
    return u
def l_end():
    room_();c=officer((.45,.2,0),-.08,'flat');box((-.72,.1,.36),(1.0,.8,.75),PNL(),None,bev=.04);e,m,E,mo=computer((-.72,.0,.75),.12,.85,'shy');light((-1.2,-2.6,2.6),(0,.1,1.5),150,.25,WARM);light((1.6,-2.2,2.),(.2,.1,1.5),50,.3,COOL);A=text('YES',(-.72,-.1,2.30),.36,GG(),ext=.015);B=text('NO',(.45,-.1,2.62),.36,RG(),ext=.015)
    def u(p,t): sp=.12<t<.66 or .88<t<2.2 or 2.36<t<2.62 or 2.68<t<3.1;k=ease((t-1.65)/.2)*(1-ease((t-2.3)/.2));s=ease((t-3.15)/.25);c.pose(la=(.2+1.1*k+.4*s,.25+.3*s),le=.1+1.6*s,ra=(.3+.4*s,.2+.4*s),re=.5+1.3*s,head=(0,.10*s,-.35*k),browz=.05*(t>.9),brow=.2,look=(-.5*k,0));c.live(t);c.talk(t*1.1) if sp else c.mouth('smirk');e.rotation_euler=(0,.05*sin(t*5),.12+.1*sin(t*2));[setattr(q,'scale',(1,1,.12 if 1.2<t%2.<1.3 else 1)) for q in E];mo('happy' if t>3.1 else 'shy');A.scale=(ease((t-2.36)*8) or .001,)*3;B.scale=(ease((t-2.70)*8) or .001,)*3;camh(mix((0,-3.9,1.5),(0,-3.4,1.55),ease(p)),(-.08,.1,1.62),25,t,.010)
    return u
CUTS=[(0,a_hook,'cut'),(1.84,a_ignore,'zoom'),(3.46,b_bunker,'flash'),(7.0,b_desk,'cut'),(9.12,b_screen,'cut'),(11.56,b_war,'whip'),(15.24,c_clock,'cut'),(16.30,c_siren,'cut'),(17.70,c_launch,'zoom'),(19.0,c_missile,'whip'),(21.18,c_what,'cut'),(22.96,d_report,'whip'),(26.08,d_over,'cut'),(28.22,e_more,'cut'),(31.10,e_comp,'whip'),(32.22,e_loud,'cut'),(33.44,e_look,'cut'),(35.04,f_choice,'whip'),
(39.12,g_think,'cut'),(40.56,g_five,'cut'),(43.64,g_sense,'zoom'),(44.66,g_radar,'cut'),(47.0,h_phone,'whip'),(48.12,h_say,'cut'),(49.76,h_coin,'cut'),(54.04,i_wait,'cut'),(56.88,i_then,'black'),(58.14,i_relief,'cut'),(59.62,i_world,'cut'),(61.04,j_sat,'whip'),(62.28,j_sun,'cut'),(63.80,j_ww3,'zoom'),(65.90,j_bruh,'cut'),(66.70,k_medal,'whip'),(68.14,k_angry,'cut'),(70.0,k_paper,'cut'),(72.30,k_hero,'flash'),(75.46,l_end,'cut')]
END=81.0
