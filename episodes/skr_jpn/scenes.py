"""South Korea vs. Japan, a friendly debate on the 3D flag map: the strawberry argument of 2018, soldiers, destroyers, a sea full of submarines, the thirteen ships of 1597, ten million holiday visitors, one America on two phones, two leaders on the drums, K-pop or anime as the open last round. Generic figures, no logos, no real faces. The quiet part: Shin-Okubo station, Tokyo 2001."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_du=_load('duel','duel.py');skr0=_du.skr;_ng=_load('ned_ger','ned_ger/scenes.py');sun_l=_ng.sun_l;grass=_ng.grass;hair0=_ng.hair0;nohair=_ng.nohair;handset=_ng.handset;am=_load('usa_mexico','usa_mexico/scenes.py').am;sailship=_load('egy_tur','egy_tur/scenes.py').sailship;rails=_load('ger_jpn','ger_jpn/scenes.py').rails
INK=lambda:mat('ink_',(.010,.010,.013),.95);KOT=lambda:mat('kot',(.55,.78,1),.4,emit=2.2);JPT_=lambda:mat('jpt_',(1,.62,.66),.4,emit=2.2);SC=('JUST A SCENARIO',.15,lambda:WE(1.7));WD=lambda:mat('wdb',(.26,.13,.05),.85,noise=12)
NAT.update(adm=('hrh',0))
def sk_(loc,rz=0,mood='smirk',k=1.): return skr0(loc,rz,mood,k)
def jp_(loc,rz=0,mood='smirk',k=1.): return jpn(loc,rz,mood,k)
A_=dict(n='South Korea',t='SOUTH KOREA',h=.31,flag=('kr',{}),f=sk_,at=(127.9,37.35),view=(127.9,36.0,3.9,.74,.05),num=(128.3,32.15),col=KOT,pc='y',tk=(.20,.26,.16),k=.44,win=2.3)
B_=dict(n='Japan',t='JAPAN',h=.50,flag=('jp',dict(main=4,disc=(138.2,36.3,1.75))),f=jp_,at=(138.6,37.6),view=(137.6,36.0,6.0,.78,-.05),num=(138.3,31.2),col=JPT_,pc='o',tk=(.20,.25,.17),k=.62,win=2.9)
D=Duel(A_,B_,(119,151,27,47),.44,36.)
# ================================================================ pieces
def berry(p=None,k=1.):
    """giant strawberry with a worried face"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('bry',(.86,.02,.03),.28);f=lambda z:.50*math.sin(min(1,max(0,(z+.62)/.95))**.72*pi*.60)*(1-max(0,(z-.28)/.30)**2*.55)
    lathe([(.01,-.63)]+[(max(.03,f(z)),z) for z in[-.58+.07*i for i in range(16)]]+[(.01,.53)],m,e,40);y=mat('sed',(1,.78,.28),.5)
    rr=random.Random(4)
    for i in range(70):
        z=-.46+.11*(i%8);a=(i//8)*pi/4.5+(i%2)*pi/9+.12*rr.random()
        if abs(math.atan2(math.cos(a),-math.sin(a)))<.95 and -.20<z<.30: continue
        r_=f(z)*.985;sph((r_*cos(a),r_*sin(a),z),(.016,.016,.028),y,e,seg=8)
    g=mat('lef',(.08,.42,.06),.7);[sph((.20*cos(a),.20*sin(a),.53),(.20,.075,.025),g,e,seg=14,rot=(0,.35,a)) for a in[i*pi/3.5 for i in range(7)]];cap((0,0,.5),(.04,0,.74),.035,g,e);E=[]
    for d in(-1,1): sph((d*.15,-.43,.14),(.095,.05,.115),mat('eyew',(.95,.95,.95),.12),e,seg=18);E.append(sph((d*.15,-.478,.13),(.045,.02,.055),BLK(),e,seg=12))
    mo=emp((0,-.455,-.09),e);sph((0,0,0),(.07,.03,.055),mat('mth',(.10,.005,.01),.6),mo,seg=16);return e,E,mo
def pano(p=None,k=1.):
    """old Korean warship: flat and broad, a tower in the middle, bow toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=WD();d=mat('wdd',(.13,.06,.025),.85);r=mat('pnr',(.55,.06,.03),.6);b=mat('pnb',(.03,.12,.30),.6);V=[(-.30,1.25,0),(.30,1.25,0),(.30,-1.15,0),(-.30,-1.15,0),(-.46,1.45,.42),(.46,1.45,.42),(.44,-1.45,.46),(-.44,-1.45,.46)];me=bpy.data.meshes.new('pn');me.from_pydata(V,[],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7),(3,2,1,0)]);me.materials.append(w);o=bpy.data.objects.new('pn',me);lib.S.collection.objects.link(o);o.parent=e
    box((0,0,.50),(1.06,2.9,.10),d,e,bev=.02);[box((s*.52,0,.66),(.05,2.8,.24),w,e,bev=.01) for s in(-1,1)];[box((s*.55,-1.2+.40*i,.66),(.02,.24,.17),(r,b)[i%2],e,bev=0) for s in(-1,1) for i in range(7)];box((0,-1.42,.66),(1.0,.05,.24),r,e,bev=.01);box((0,.55,.84),(.62,.62,.56),w,e,bev=.02);cyl((0,.55,1.24),.58,.26,mat('pnf',(.07,.10,.11),.7),e,rot=(0,0,pi/4),v=4,r2=.16);F=[]
    for y,h in((1.25,1.9),): cap((0,y,.5),(0,y,h+.3),.03,d,e);[box((0,y-.04,z),(.92,.03,.20),mat('psl',(.74,.58,.34),.9),e,bev=.01) for z in(.95,1.18,1.41,1.64)]
    q=emp((.30,-1.30,.55),e);cap((0,0,0),(0,0,.95),.018,d,q);f_=emp((0,0,.80),q);box((.17,0,0),(.34,.015,.24),mat('flb',(.92,.78,.16),.7),f_,bev=0);return e,f_
def admiral(loc,rz=0,k=1.):
    c=nat('adm',loc,rz,'smirk',k);nohair(c);H=c.head;hair0(H,mat('egh',(.014,.010,.008),.5));m=mat('ahl',(.05,.06,.09),.35,.3);lathe([(.43,.40),(.41,.52),(.35,.66),(.22,.80),(.05,.88),(.01,.89)],m,H,36);tor((0,0,.43),.415,.035,G(),H);cap((0,0,.86),(0,0,1.10),.022,G(),H);sph((0,0,1.16),(.085,.085,.11),mat('plm',(.85,.03,.03),.9),H,seg=16);star((0,-.37,.62),.075,G(),H);[sph((d*.40,.06,.18),(.05,.16,.24),m,H,seg=16) for d in(-1,1)];c.gl=shades(H,False);return c
def seasky(): W_((.34,.50,.68),1.,(.90,.84,.72));clouds(18,9,5,(.95,.93,.90));sun_l()
def juice(n=26): return [sph((0,0,-9),(.06,)*3,mat('jce',(.90,.03,.05),.15),None,seg=10) for _ in range(n)]
def burst_(P,q,c,v=1.9,r=(.5,1.)):
    for i,o in enumerate(P): w=v*(r[0]+(r[1]-r[0])*((i*i*.137+i*.29)%1));a=i*2.4;o.location=(c[0]+w*q*cos(a),c[1]-.6*q*((i*.37)%1),c[2]+1.2*q+w*q*sin(a)*.8-2.6*q*q) if 0<q<1.2 else (0,0,-9);o.scale=(.045+.05*((i*.29)%1),)*3
# ================================================================ HOOK: the strawberry
def a_berry():
    daysky((.34,.56,.85));clouds(18,9,4,(.97,.97,.98));grass();sun_l();a=sk_((-.84,.95,0),.55,'grin',.90);b=jp_((.84,.95,0),-.55,'grin',.90);S1=sweat(a);B,E,mo=berry(None,1.0);J=juice()
    H=hud(('THESE TWO...',.33,INK(),.08,1.14),('BEEF...',.42,INK(),1.20,1.84),('OVER A STRAWBERRY?!',.215,RDK(),2.10,3.52),('100% SERIOUS',.29,INK(),3.56,99),y=.91)
    def u(p,t):
        f=t>3.50;q=t-3.50;w=sin(t*13)*(.5+.5*min(1,t/2.2));x=.16*w*(not f)
        for c,d in((a,1),(b,-1)):
            if t<1.20: fists(c,t,d,d);c.pose(la=(1.45,-.1),ra=(1.45,-.1),le=.25,re=.25,brow=-.75,lid=.1,look=(d*.9,0))
            elif not f: c.pose(la=(1.55,-.15),ra=(1.55,-.15),le=.10,re=.10,brow=-.9,lid=.1,look=(d*.8,.1))
            else: c.pose(la=(.5,.35),ra=(.5,.35),le=.4,re=.4,brow=.95,look=(0,0))
            c.idle(1.);c.root.location=(-d*(.84+.10*f)+x*.8,.95+.02*sin(t*9),.05*abs(sin(t*13+d))*(not f));c.root.rotation_euler=(0,x*.9-d*.10*(not f),d*(.75 if not f else .12));c.mouth('grin' if t<1.2 else ('open' if not f or q<.5 else 'flat'))
        B.location=(x,.62,1.02+.03*sin(t*26));k=min(1,t/.3);s=1+.06*sin(t*26);B.scale=(.74*k*s,.74*k,.74*k/s) if not f else (.001,)*3;B.rotation_euler=(0,.35*w,0);mo.scale=(1,1,1.+.6*abs(sin(t*10)));[setattr(o.location,'x',d*.15+.035*sin(t*11)) for o,d in zip(E,(-1,1))]
        burst_(J,q,(0,.5,1.1),2.6,(.12,1.25));drip(S1,t if f else -9);titles(H,t);z=sm(3.45,3.62,t);camh(mix(mix((1.5,-1.0,.55),(0,-3.1,1.75),ease(t/1.3)),(0,-2.75,1.65),z),mix((0,.8,1.15),(0,1.0,1.38),ease(t/1.3)),30,t,.010+.12*math.exp(-max(0,q)*5)*f)
    return u
def b_vs(): return D.vs(.06,1.00,.84)
def b_who(): return D.faceoff((('WHO WINS?!',.40,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.34),[dict(i=1,t=0,tt=[('JAPAN',.50,JPT_(),1.40,1.76),('218,000',.46,WE(2.),1.84,3.10)],kind='pawn',n=16,d=.34,ps=.38,ts=1.70,dt=.06),dict(i=0,t=3.26,tt=[('SOUTH KOREA',.31,KOT(),3.24,3.82),('450,000!!',.42,WE(2.),3.90,6.24)],kind='pawn',n=32,d=.165,ps=.38,ts=3.9,dt=.045)],(6.32,'1 : 0 KOREA',.29,0))
def d_ship(): return D.count(('ROUND 2: WARSHIPS',.235,Y_(2.3),.05,1.28),[dict(i=0,t=0,tt=[('SOUTH KOREA',.31,KOT(),1.34,1.88),('13 DESTROYERS',.265,WE(2.),1.94,2.88)],kind='ship',n=13,k=1.15,ts=1.85,dt=.05,org=(130.0,37.6,3,.95,.85)),dict(i=1,t=3.00,tt=[('LITERALLY ISLANDS',.225,JPT_(),3.30,4.76),('30+ !!',.56,WE(2.2),4.86,5.90)],kind='ship',n=36,k=1.15,ts=4.45,dt=.022,org=(135.2,33.2,6,1.30,.95))],(5.99,'1 : 1',.60,1))
# ================================================================ STRATEGY
def e_cross():
    M=D.map();F=D.figs(M,1.);S_=[]
    for i in range(9): e=emp((0,0,0));warship(e,.10);S_.append((e,129.6+.55*(i//3),37.4-.75*(i%3)-.25*(i//3),i))
    H=hud(('THE STRATEGY!',.29,Y_(2.3),.05,1.28),('CROSS THE SEA',.295,KOT(),1.40,99),y=.84);a=(M.P(128.6,36.3,.3),4.0,.74,-.05);b=(M.P(132.6,36.0,.1),4.3,.70,.05)
    def u(p,t):
        f=max(0,t-1.3)
        for e,lo,la,i in S_: e.location=M.P(lo+1.35*min(f,2.2),la,.04+.012*sin(t*4+i));k=pops(t,.35+.05*i,9);e.scale=(k,)*3;e.rotation_euler=(.06*sin(t*5+i),.06*sin(t*4+i),pi/2)
        yes(F[0]);F[1].pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.35,look=(-.8,.2));[c.idle(1.) for c in F];F[0].mouth('open');F[1].mouth('smirk');titles(H,t);look(*fly(a,b,(t-1.2)/1.1,1.0),t=t,amt=.008)
    return u
def e_deep():
    seasky();s=Sea(cy=9,w=40,d=30,amp=.045,col=(.02,.09,.13));w=WD();B=emp((0,0,0));o=lathe([(.01,-.95),(.20,-.72),(.34,-.3),(.36,.3),(.28,.72),(.01,.85)],w,B,28);o.rotation_euler=(-pi/2,0,0);o.scale=(1,.62,1);o.location=(0,0,.10);box((0,0,.235),(.56,1.2,.03),mat('wdd',(.13,.06,.025),.85),B,bev=.01);a=sk_((0,.05,.0),0,'smirk',.80);a.root.parent=B;S2=sweat(a);Sb=emp((0,0,0));submarine(Sb,1.0);j=jp_((0,0,0),0,'grin',.74);P=[]
    for i,(x,y) in enumerate(((-1.05,2.2),(1.10,1.9),(-.62,3.6),(1.9,3.9),(-2.1,4.2),(.55,4.8))):
        e=emp((0,0,0));m=mat('sbm',(.075,.085,.10),.38);cap((0,0,-.6),(0,0,.42),.055,m,e);q=emp((0,0,.42),e);box((0,-.07,.04),(.20,.26,.17),m,q,bev=.03);cyl((0,-.21,.04),.065,.03,mat('lns',(.55,.85,1),.2,emit=1.6),q,(pi/2,0,0));P.append((e,q,x,y,i))
    H=hud(('SO QUIET...',.33,INK(),.05,.66),("JAPAN'S SUBMARINES",.215,INK(),.74,2.40),('HI, BESTIE!!',.34,RDK(),2.58,99),y=.91)
    def u(p,t):
        s.set(t);o_=t>2.50;B.location=(-.02,.75,.02+.04*sin(t*2.4));B.rotation_euler=(.03*sin(t*2),.05*sin(t*1.8),0);a.root.location.z=-.20
        if t<1.0: a.pose(la=(.95,-.4+.2*sin(t*6)),ra=(.95,-.4-.2*sin(t*6)),le=.9,re=.9,brow=.1,look=(0,0));a.mouth('smirk')
        elif not o_: a.pose(la=(.5,.1),ra=(.5,.1),le=.6,re=.6,brow=.8,look=(.95*sin(t*5),0));a.mouth('flat')
        else: a.pose(la=(2.6,.4),ra=(2.6,.4),le=.3,re=.3,brow=.98,look=(.6,.2));a.mouth('open')
        a.idle(1.);a.root.rotation_euler=(0,0,.15*sin(t*40)*o_)
        for e,q,x,y,i in P: k=ease((t-.75-.14*i)/.35);e.location=(x,y,mix(-.9,.12,k)+.02*sin(t*3+i));q.rotation_euler=(0,0,(.7*sin(t*3+i)*(t<2.2) if t<2.2 else .35*(x>0)-.35*(x<0))*1.)
        k=ease((t-2.42)/.35);Sb.location=(.62,3.5,mix(-1.7,-.05,k)+.02*sin(t*3));Sb.rotation_euler=(0,0,.5);j.root.location=(.72,3.20,mix(-1.6,.72,ease((t-2.55)/.25)));j.root.rotation_euler=(0,0,-.1);hid(j.root,t<2.5);j.pose(la=(.6,.2),ra=(2.6,.25+.4*sin(t*14)),le=.3,re=.2,brow=.4);j.idle(1.);j.mouth('open' if sin(t*12)>-.3 else 'grin');drip(S2,t if t>1. else -9);titles(H,t)
        z=sm(2.35,2.7,t);camh(mix(mix((1.3,-2.0,.5),(0,-2.9,1.35),ease(t/1.8)),(-.12,-2.9,1.75),z),mix((0,.9,.95),(.10,1.2,1.35),max(z,ease(t/1.8)*.4)),30,t,.008+.07*math.exp(-abs(t-2.6)*6))
    return u
# ================================================================ 1597
def f_old():
    seasky();s=Sea(cy=13,w=46,d=36,amp=.05,col=(.02,.09,.11));K0,f0=pano(None,1.15);O=[]
    for x,y,k in((-1.75,3.4,.72),(1.8,3.6,.72),(-2.9,5.0,.70),(3.0,5.2,.70)): e,f=pano(None,k);O.append((e,f,x,y))
    c=admiral((0,0,0),0,.84);c.root.parent=K0;c.root.location=(0,-.62,.48);E=[];r=random.Random(3)
    for i in range(18): e,F=sailship(None,.62);[hid(f,True) for f in F];E.append((e,(-4.6+1.85*(i%6)+.9*((i//6)%2)),9.0+2.3*(i//6)+r.uniform(-.3,.3),i))
    S2=sweat(c);H=hud(('KOREA COOKED BEFORE',.205,INK(),.10,1.76),('1597',.58,INK(),1.86,2.98),('13 SHIPS',.40,INK(),3.06,4.10),('VS 100+ !!',.38,RDK(),4.20,99),y=.91)
    def u(p,t):
        s.set(t);K0.location=(0,1.15,-.06+.04*sin(t*2));K0.rotation_euler=(.02*sin(t*1.7),.03*sin(t*1.5),0);f0.rotation_euler=(0,0,.2*sin(t*6))
        for i,(e,f,x,y) in enumerate(O): e.location=(x,y+2.0*(1-ease((t-2.6)/.5))*1.,(-2.5*(1-ease((t-2.9-.06*i)/.35)) if t<3.6 else 0)-.04+.04*sin(t*2+i));e.rotation_euler=(0,.04*sin(t*1.6+i),0);f.rotation_euler=(0,0,.2*sin(t*6+i))
        for e,x,y,i in E: k=ease((t-3.95-.02*i)/.6);e.location=(x,y+9*(1-k)-.25*max(0,t-4.4),-.04+.05*sin(t*2+i));e.rotation_euler=(0,.05*sin(t*1.5+i),0);hid(e,t<3.9) if not(t>=3.9) else [setattr(q,'hide_render',False) for q in()]
        o=t>4.3
        (c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3,lid=.3) if t<2.9 else (c.pose(la=(.5,.1),ra=(1.5,.9),le=.3,re=.1,brow=-.2,look=(.4,0)) if not o else c.pose(la=(.6,.3),ra=(.6,.3),le=.5,re=.5,brow=.9,look=(.9*sin(t*6),.2))));c.idle(1.);c.root.rotation_euler=(0,0,.35*sin(t*5)*o);c.mouth('smirk' if not o else 'open');drip(S2,t if o else -9);titles(H,t);z=sm(3.9,4.4,t);camh(mix(mix((-1.1,-1.5,1.3),(0,-2.5,1.95),ease(t/1.6)),(0,-2.9,2.75),z),mix(mix((0,.5,1.55),(0,.6,1.72),ease(t/1.6)),(0,2.2,1.75),z),30,t,.008+.05*math.exp(-abs(t-4.3)*7))
    return u
def f_flip():
    seasky();s=Sea(cy=9,w=40,d=30,amp=.06,col=(.02,.09,.11));E=[];r=random.Random(8);X=((0,2.9),(-1.25,3.7),(1.3,3.8),(-.55,5.0),(.75,5.1),(-2.1,5.3),(2.2,5.4),(0,6.3),(-1.5,6.8),(1.6,6.9))
    for i,(x,y) in enumerate(X): e,F=sailship(None,.62);[hid(f,True) for f in F];E.append((e,x,y,r.uniform(-1,1),i))
    j=jp_((0,0,0),0,'open',.70);j.root.parent=E[0][0];j.root.scale=tuple(q/.62 for q in j.root.scale);S2=sweat(j);a=admiral((0,0,0),0,.84);K0,f0=pano(None,1.0);ST=[star((0,0,-9),.13,Y_(2.),None) for _ in range(9)];wr=[tor((0,0,.02),.7+.45*i,.02,mat('fom',(.85,.93,.95),.8),None) for i in range(4)];FO=smoke(14,(.95,.97,1.),.55)
    H=hud(('THE TIDE FLIPS...',.245,INK(),.10,1.20),('BONK!!',.56,RDK(),1.95,3.48),('SKILL ISSUE',.34,INK(),3.56,99),y=.91)
    def u(p,t):
        s.set(t*1.4);g=ease((t-.55)/.8);h=t-1.95;q=ease((t-1.25)/.75)
        for e,x,y,w,i in E:
            cx,cy=.55*x,4.1+.45*(y-4.6);b=math.exp(-max(0,h)*2.2)*abs(sin(max(0,h)*11+i))*(h>0);e.location=(mix(x,cx,q)+.10*w*b,mix(y-.5*min(t,.8)+.9*g,cy,q),-.04+.05*sin(t*2+i)+.22*b);e.rotation_euler=(.10*b+.05*sin(t*3+i),.30*w*q*(1 if h>0 else .4)+.08*sin(t*5+i)*q,(pi*w*.9+w)*g+.1*sin(t*9+i)*b)
        j.root.location=(0,-.30,.80);j.root.rotation_euler=(0,0,-E[0][0].rotation_euler.z);j.pose(la=(2.6,.4),ra=(2.6,.4),le=.3,re=.3,brow=.98,look=(.8*sin(t*9),0)) if t>.6 else j.pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.6,re=1.6,brow=-.2);j.idle(1.);j.mouth('open' if t>.6 else 'smirk');drip(S2,t if t>.6 else -9)
        for i,o in enumerate(ST): v=(h-.07*i);o.location=(1.3*cos(i*2.4)*min(1,v*3),2.7,1.3+.6*sin(i*2.4)+.5*v) if 0<v<.9 else (0,0,-9);o.rotation_euler=(0,v*6,0)
        for i,o in enumerate(wr): o.location=(0,4.1,.09);o.rotation_euler=(0,0,0);z_=(.3+((t*.8+i/4)%1)*1.6);o.scale=(z_,z_,1);hid(o,t<.3 or t>2.2)
        for i,o in enumerate(FO): v=(t*1.3+i/14)%1;o.location=(1.5*cos(i*2.4),3.6+1.2*sin(i*2.4),.05+.35*v) if t>1.9 else (0,0,-9);o.scale=(.03+.05*v,)*3
        k=ease((t-3.38)/.28);K0.location=(mix(-3.2,-.62,k),1.35,-.22);K0.rotation_euler=(0,.04*sin(t*3),.15);a.root.location=(mix(-3.2,-.52,k),.62,.28);a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.35);a.idle(1.);a.mouth('smirk');hid(a.gl,t<3.45);hid(a.root,t<3.3);hid(a.gl,t<3.45);titles(H,t);camh(mix(mix((1.4,-1.4,1.0),(0,-2.3,2.6),ease(t/1.3)),(0,-2.9,1.75),k),mix((0,3.3,.85),(0,1.5,1.38),k),30,t,.010+.12*math.exp(-max(0,h)*4)*(h>0))
    return u
# ================================================================ PLOT TWIST: ten million holiday visitors
def g_storm():
    M=D.map();F=D.figs(M,1.);P=[];C=[mat('sc%d'%i,c,.5) for i,c in enumerate(((.95,.25,.45),(.98,.72,.08),(.10,.60,.55),(.35,.25,.80)))];r=random.Random(5)
    for i in range(46):
        o=pawn('y',(0,0,-9),.34);q=emp((0,0,0));box((0,0,.075),(.12,.07,.15),C[i%4],q,bev=.012);tor((0,0,.17),.028,.006,BLK(),q,(pi/2,0,0));P.append((o,q,35.4+2.0*r.random(),133.6+7.2*r.random(),r.random(),i))
    H=hud(('PLOT TWIST!',.35,RDK_(),.06,.86),('10 MILLION KOREANS',.215,KOT(),.96,3.22),('ON VACATION!',.31,Y_(2.3),3.32,99),y=.84);a=(M.P(129.0,36.2,.3),4.4,.74,-.05);b=(M.P(135.2,35.9,.3),4.7,.66,.0)
    def u(p,t):
        for o,q,la,lo,f,i in P:
            d=.75+1.25*f;h=(t-d)/1.35;k=ease(h);x=mix(128.3,lo,k);y=mix(36.3,la if lo<137 else la+.4,k);z=M.top*(1 if k<.06 or k>.55 else .4)+.85*sin(pi*min(1,max(0,h)))*.55+.05*abs(sin(t*12+i));v=M.P(x,y,z) if h>0 else Vector((0,0,-9));o.location=v;q.location=v+Vector((.18,-.02,0)) if h>0 else (0,0,-9);q.rotation_euler=(0,.25*sin(t*12+i),0)
        c,j=F;yes(c);(j.pose(la=(2.6,.4),ra=(2.6,.4),le=.3,re=.3,brow=.98,look=(-.9,0)) if t<3.25 else j.pose(la=(1.5,.8),ra=(1.5,.8),le=.3,re=.3,brow=.4));[q.idle(1.) for q in F];c.mouth('open');j.mouth('open' if t<3.2 else 'grin');titles(H,t);look(*fly((a[0],a[1]*(1.3-.3*ease(t/.9)),a[2],a[3]),b,(t-1.3)/.9,1.2),t=t,amt=.009+.04*math.exp(-abs(t-.2)*8))
    return u
RDK_=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4)
def g_ramen():
    W_((.10,.05,.03),.8,(.50,.28,.16));floor((.20,.11,.06),.4);box((0,3.4,2),(12,.1,8),mat('rmw',(.30,.06,.04),.85),None,bev=0);[(sph((x,2.4,2.55),(.20,.20,.25),mat('ltn',(1,.25,.10),.5,emit=2.2),None,seg=20),cyl((x,2.4,2.82),.09,.05,BLK(),None)) for x in(-1.5,-.5,.5,1.5)];box((0,.55,.40),(3.4,.8,.80),OAK(),None,bev=.03);a=sk_((-.62,1.25,0),.2,'grin',.92);b=jp_((.62,1.25,0),-.2,'grin',.92);N=mat('ndl',(.96,.80,.42),.5);bw=mat('bwl_',(.75,.05,.04),.25);St=smoke(10,(1,.98,.95),.35)
    for x in(-.52,.52):
        e=emp((x,.45,.80));lathe([(.10,0),(.16,.03),(.30,.17),(.33,.25),(.30,.25),(.01,.20)],bw,e,36);cyl((0,0,.215),.285,.02,mat('brt',(.62,.28,.07),.2),e,v=32);r=random.Random(int(x*9));[tor((r.uniform(-.13,.13),r.uniform(-.10,.10),.235),r.uniform(.05,.12),.013,N,e,(r.uniform(-.2,.2),r.uniform(-.2,.2),0)) for _ in range(9)];sph((.13,-.08,.25),(.075,.06,.04),WHT(),e,seg=16);sph((.13,-.085,.272),(.036,.030,.025),mat('ylk',(1,.55,.05),.3),e,seg=12);box((-.14,.10,.32),(.13,.012,.18),mat('nri',(.02,.05,.03),.6),e,bev=0,rot=(.2,0,.3))
    key3((0,1.2,1.4),1.1);H=hud(('FOR THE RAMEN!!',.265,Y_(2.3),.08,99),y=.91)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(la=(1.5+.2*sin(t*16),.1),ra=(1.5-.2*sin(t*16),.1),le=.6,re=.6,brow=.5,look=(0,-.3));c.idle(1.);c.root.location.z=.05*abs(sin(t*12+d));c.mouth('open' if sin(t*16)>0 else 'grin')
        for i,o in enumerate(St): f=(t*.9+i/10)%1;o.location=((-.52 if i%2 else .52)+.06*sin(i*2+t*3)+(-.16 if i%4<2 else .16),.30,1.06+.24*f);o.scale=(.025+.03*f,)*3
        titles(H,t);camh(mix((.5,-2.0,1.6),(0,-2.5,1.75),ease(t/.8)),(0,1.,1.35),30,t,.010)
    return u
# ================================================================ PARTNERS: the same guy
def h_call():
    W_((.04,.05,.13),.8,(.25,.25,.48));floor((.08,.09,.18),.4);box((-2.5,4.2,2),(5,.1,8),mat('wkb',(.05,.10,.38),.85),None,bev=0);box((2.5,4.2,2),(5,.1,8),mat('wjr',(.40,.07,.09),.85),None,bev=0);a=sk_((-.88,.60,0),.30,'grin',.84);b=jp_((.88,.60,0),-.30,'grin',.84);handset(a,-1,False);handset(b,1,False);m=am((0,1.85,0),0,'flat',1.02);handset(m,1,False);handset(m,-1,False);S2=sweat(m);DR=emp((0,1.05,0));w=mat('cur',(.62,.45,.10),.8);[cyl((-.44+.11*i,0,1.35),.075,2.7,w,DR,v=14) for i in range(9)];light((-2.6,-3,3.6),(0,.9,1.3),520,.6,(1,.90,.78));light((2.6,-2.6,2.8),(0,.9,1.3),330,.6,(.85,.85,1));light((0,-.6,3.8),(0,2.2,1.6),260,.8,(1,.95,.88))
    H=hud(('THE PARTNERS!',.28,Y_(2.3),.06,.98),('KOREA CALLS...',.29,KOT(),1.08,1.72),('AMERICA!',.43,WE(2.),1.78,2.36),('JAPAN CALLS...',.29,JPT_(),2.42,2.94),('AMERICA!',.43,WE(2.),3.00,4.00),('THE SAME GUY!!',.285,RDK_(),4.42,5.50),('AWKWARD!',.40,Y_(2.3),5.58,99),y=.89)
    def u(p,t):
        o=t>4.15;w_=t>5.5;k=ease((t-4.10)/.32);DR.location=(0,1.05,3.4*k)
        for c,d,(x,y) in((a,-1,(1.0,2.3)),(b,1,(2.35,3.5))): r='ra' if d>0 else 'la';l='la' if d>0 else 'ra';e_='re' if d>0 else 'le';q='le' if d>0 else 're';on=x<t<y;c.pose(**{r:(2.2,-.1),e_:1.7,l:(.9+.5*on*abs(sin(t*9)),.3),q:.5},brow=.3 if not o else .98,look=(0,0) if not o else (-d*.95,.1));c.idle(1.);c.root.rotation_euler=(0,0,-d*(.25+.45*k*(1-.0*w_)));c.root.location.z=.08*abs(sin(t*10))*on;c.mouth('open' if (on and sin(t*15)>-.3) or (o and not w_) else ('smirk' if not o else 'flat'))
        m.pose(la=(2.2,-.1),ra=(2.2,-.1),le=1.7,re=1.7,brow=.3 if t<4.7 else .95,look=(.95*(1 if sin(t*7)>0 else -1)*(not w_),0));m.idle(1.);m.mouth('grin' if t<4.8 or w_ else 'flat');drip(S2,t if t>4.4 else -9);titles(H,t);z=sm(4.05,4.45,t);l=sm(2.25,2.5,t)
        camh(mix(mix(mix((-1.5,-1.8,1.3),(-.62,-2.2,1.6),ease(t/1.)),(.62,-2.2,1.6),l),(0,-2.9,1.65),z),mix(mix((-.55,.9,1.35),(.55,.9,1.35),l),(0,1.1,1.36),z),30,t,.008+.06*math.exp(-abs(t-4.3)*7))
    return u
# ================================================================ the drums
def kit_(loc,c):
    """small drum kit, player sits behind it (+y)"""
    e=emp(loc);m=mat('dk%d'%int(c[0]*99),c,.25,.2);w=mat('skn',(.93,.92,.88),.6);s=STEEL();cyl((0,0,.34),.34,.30,m,e,(pi/2,0,0),bev=.02,v=36);cyl((0,-.155,.34),.30,.02,w,e,(pi/2,0,0),v=36);T_=[]
    for x,y,z,r,h in((-.20,.02,.80,.17,.18),(.20,.02,.80,.17,.18),(-.50,.18,.62,.20,.16),(.52,.16,.52,.23,.34)): q=emp((x,y,z),e);cyl((0,0,0),r,h,m,q,bev=.01,v=28);cyl((0,0,h/2+.005),r*.95,.012,w,q,v=28);cap((0,0,-h/2),(0,.02,-z),.012,s,q);T_.append(q)
    for x,y,z in((-.66,-.05,1.05),(.68,-.05,1.10)): q=emp((x,y,z),e);cyl((0,0,0),.25,.015,G(),q,r2=.05,bev=.002,v=30);cap((0,0,0),(0,0,-z),.012,s,q);T_.append(q)
    return e,T_
def i_drum():
    W_((.03,.01,.07),.6);floor((.10,.05,.18),.15);LB=[box((-2.+1.*i,4.0,1.9),(.10,.05,3.4),mat('ld%d'%i,((1,.1,.5),(.2,.6,1),(1,.8,.1),(.3,1,.5),(.7,.3,1))[i],.4,emit=5),None,bev=.02) for i in range(5)];bl=mat('jkt',(.03,.10,.42),.6);C=[]
    for f,x,c in((sk_,-.76,(.62,.04,.07)),(jp_,.76,(.05,.12,.50))):
        q=f((x,1.45,.10),0,'grin',.86);_du._shirt(q,bl)
        for arm in q.arm: cap((0,0,0),(0,0,0),.001,bl,arm);cap((0,-.05,-.42),(0,-.42,-.50),.016,mat('stk',(.85,.62,.32),.6),arm)
        e,T_=kit_((x,.80,0),c);C.append((q,e,T_,x))
    N=[emp((0,0,-9)) for _ in range(8)];[(sph((0,0,0),(.06,.03,.048),Y_(2.),q,seg=12),cap((.052,0,0),(.052,0,.21),.012,Y_(2.),q)) for q in N];[light((x,-2.2,3.4),(0,.9,1.3),340,.5,c) for x,c in((-2.2,(1,.45,.75)),(2.2,(.45,.7,1)))];light((0,-3,2.6),(0,.9,1.4),330,.6,(1,.95,.9));H=hud(('THE TWO LEADERS',.25,WE(2.),.08,1.20),('PLAY K-POP?!',.33,Y_(2.3),1.28,2.06),('ON THE DRUMS!!',.285,RDK_(),2.14,3.22),('REAL STORY',.35,Y_(2.3),3.30,99),y=.89)
    def u(p,t):
        o=t>.95
        for i,b in enumerate(LB): b.scale=(1,1,.55+.45*abs(sin(t*8+i*1.3)))
        for i,(c,e,T_,x) in enumerate(C):
            s=sin(t*15+i*.6);hit=o and not 3.3<t<3.9;c.pose(la=(1.15+.55*s,.05),ra=(1.15-.55*s,.05),le=.75,re=.75,brow=.4,head=(.18*abs(s),0,.10*sin(t*7))) if hit else (c.pose(la=(2.7,.25),ra=(2.7,.25),le=.2,re=.2,brow=.4) if o else c.pose(la=(.9,-.1),ra=(.9,-.1),le=.8,re=.8,brow=-.1));c.idle(1.);c.root.location.z=.10+.06*abs(sin(t*7.5+i))*o;c.mouth('open' if o and sin(t*11+i)>0 else 'grin')
            for j,q in enumerate(T_): b=max(0,sin(t*15+j*1.7+i));q.rotation_euler=(.10*b*o+(.22*b*o if j>3 else 0),.06*b*o,0)
            e.scale=(1+.02*abs(s)*o,)*3
        for i,q in enumerate(N): f=(t*.9+i/8)%1;q.location=(1.5*sin(i*2.6),1.0,1.5+1.0*f) if o else (0,0,-9);q.rotation_euler=(0,.3*sin(t*6+i),0)
        titles(H,t);camh(mix(mix((-1.5,-1.6,.6),(1.2,-2.3,1.1),sm(0,2.0,t)),(0,-2.9,1.75),sm(2.0,2.3,t)),mix((0,1.1,1.0),(0,1.1,1.28),sm(2.0,2.3,t)),30,t,.010+.05*math.exp(-abs(t-2.15)*7))
    return u
# ================================================================ Tokyo, 26 January 2001 (quiet: an empty platform, flowers, nobody is shown)
def dusk_(): W_((.10,.10,.15),.8,(.42,.33,.32));clouds(20,8,5,(.42,.36,.38));light((3.6,9,3.4),(0,4,.8),620,1.6,(1,.68,.44));light((-3,-3.4,4),(0,2,1),360,1.4,(.60,.68,.95))
def bunch(loc,col,n=9,s=1):
    e=emp(loc);st=mat('stm_',(.06,.16,.05),.9);p=mat('pw%d'%int(col[2]*99),col,.7,emit=.10);r=random.Random(s);cyl((0,0,.10),.05,.22,PAP(),e,r2=.12,v=18)
    for i in range(n): a=i*2.4;q=.10*math.sqrt((i+.5)/n)*1.3;x,y=q*cos(a),q*sin(a);h=.30+.05*r.random();cap((x*.4,y*.4,.08),(x,y,h),.007,st,e);[sph((x+.026*cos(b),y+.026*sin(b),h+.01),(.030,.030,.022),p,e,seg=10) for b in(0,1.26,2.5,3.8,5.0)];sph((x,y,h+.025),(.013,.013,.012),mat('ylk',(1,.55,.05),.3),e,seg=8)
    return e
def j_rail():
    dusk_();rails();pf=mat('pfq',(.30,.29,.30),.9,noise=10);[box((d*1.75,8,.22),(2.1,26,.55),pf,None,bev=.03) for d in(-1,1)];[box((d*.78,8,.502),(.10,26,.012),mat('yln',(.75,.55,.10),.7),None,bev=0) for d in(-1,1)];rf=mat('rfq',(.10,.12,.13),.7);[box((d*2.1,8,2.75),(1.6,24,.10),rf,None,bev=.02) for d in(-1,1)];[cyl((d*1.9,2.2+3.0*i,1.6),.06,2.3,STEEL()) for d in(-1,1) for i in range(6)];[box((d*2.1,3.4+3.0*i,2.62),(.10,1.0,.05),mat('lmp',(1,.86,.62),.4,emit=3.2),None,bev=.01) for d in(-1,1) for i in range(6)];[light((d*1.9,3.2+4*i,2.5),(d*1.6,3.2+4*i,0),60,.6,(1,.84,.60)) for d in(-1,1) for i in range(2)]
    bunch((-1.02,1.30,.50),(.95,.93,.90),11,1);bunch((-1.30,1.42,.50),(.95,.62,.66),9,2);bunch((-.98,1.62,.50),(.95,.86,.45),8,3);H=hud(('A PAINFUL HISTORY',.215,WE(1.6),.10,1.78),('TOKYO, 2001',.33,WE(1.6),1.92,3.36),('A STRANGER FALLS',.235,WE(1.6),3.46,5.10),('TWO MEN JUMP TO HELP',.185,WE(1.6),5.24,8.30),('ALL THREE DIE',.28,WE(1.6),8.40,99),y=.88)
    def u(p,t): titles(H,t);camh(mix((.10,-3.2,1.95),(-.28,-1.7,1.42),sm(0,9.0,t)),mix((0,4.5,1.55),(-.55,3.2,1.10),sm(0,9.0,t)),29,t,.002)
    return u
def k_fl():
    dusk_();lawn((.05,.075,.035));r=random.Random(5);M=[mat('cs%d'%i,c,.7,emit=.07) for i,c in enumerate(((.93,.92,.90),(.92,.62,.68)))];st=mat('stm_',(.06,.16,.05),.9);A=[]
    for i in range(80): y=.45+3.2*(i/80)**1.2;x=r.uniform(-1.0-.45*y,1.0+.45*y);h=r.uniform(.28,.48);e=emp((x,y,0));cap((0,0,0),(0,0,h),.008,st,e);[sph((.060*cos(a),.060*sin(a),h+.01),(.062,.062,.030),M[i%2],e,seg=10) for a in(0,1.26,2.51,3.77,5.03)];sph((0,-.01,h+.025),(.024,.024,.018),mat('ylk',(1,.55,.05),.3),e,seg=8);A.append((e,r.random()*6))
    light((0,-4,3),(0,2,.5),420,2,(.85,.80,.85));H=hud(('NOBODY NEEDS THIS WAR',.180,WE(1.7),.06,99),y=.88)
    def u(p,t): [setattr(e,'rotation_euler',(.05*sin(t*1.1+f),.07*sin(t*.9+f),0)) for e,f in A];titles(H,t);camh(mix((.1,-1.5,1.0),(0,-1.8,1.15),ease(p)),(0,2.6,.95),28,t,.002)
    return u
# ================================================================ the open last round
def l_last():
    W_((.02,.02,.06),.6);floor((.07,.06,.14),.2);pk=mat('hpk',(1,.12,.50),.4,emit=3.2);bu=mat('hbu',(.15,.55,1),.4,emit=3.2);[box((-2.4+.5*i,3.6,1.9),(.08,.05,3.4),pk,None,bev=.02) for i in range(5)];au=mat('aur',(1,.72,.10),.4,emit=3.6);a=sk_((-.72,.95,0),.2,'grin',.94);b=jp_((.72,.95,0),-.2,'smirk',.94);mc=emp((0,-.06,-.44),a.arm[1]);cap((0,0,0),(0,-.02,-.20),.03,BLK(),mc);sph((0,0,.06),(.06,.06,.07),STEEL(),mc,seg=14)
    R=[];[R.append((lathe([(.05,0),(.035,.25),(.002,.60)],au,emp((0,0,0)),8),i)) for i in range(16)];SP=[box((0,3.5,0),(.05,.03,1.1),WE(1.8),None,bev=0) for _ in range(18)];N=[emp((0,0,-9)) for _ in range(6)];[(sph((0,0,0),(.06,.03,.048),Y_(2.),q,seg=12),cap((.052,0,0),(.052,0,.21),.012,Y_(2.),q)) for q in N]
    light((-2.2,-2.4,3.2),(-.5,.9,1.3),360,.5,(1,.55,.85));light((2.2,-2.4,3.2),(.5,.9,1.3),360,.5,(1,.85,.55));light((0,-3,2.6),(0,.9,1.4),260,.6,(1,.95,.9));H=hud(('THE LAST ROUND!',.265,Y_(2.3),.10,1.30),('K-POP',.52,mat('kpt',(1,.45,.75),.4,emit=2.2),1.38,1.84),('OR ANIME?!',.38,Y_(2.3),1.90,99),y=.91)
    def u(p,t):
        k=1.30<t<1.86;o=t>1.86;s=sin(t*9)
        (a.pose(la=(2.4,.3+.3*s),ra=(1.75,-.45),le=.3,re=1.5,brow=.4,lid=.2) if k or t>2.3 else a.pose(la=(1.2,.3),ra=(1.75,-.45),le=.9,re=1.5,brow=-.2,look=(.8,0)));a.root.rotation_euler=(0,.10*s*k,.2);a.root.location.z=.08*abs(s)*k;a.idle(1.);a.mouth('open' if k and sin(t*14)>-.4 else 'smirk')
        (b.pose(la=(.75,.55),ra=(.75,.55),le=1.3,re=1.3,brow=-.95,lid=.05) if o else fists(b,t,1,-1));b.root.location=(.72+.015*sin(t*50)*o,.95,.16*o*min(1,(t-1.86)*4));b.idle(1.);b.mouth('open' if o else 'smirk')
        for q,i in R: e=q.parent;an=i*2*pi/16;f=(t*3+i*.37)%1;e.location=(.72+.50*cos(an),1.05+.35*sin(an),.05+.9*f) if o else (0,0,-9);e.scale=(1.1-f*.7,1.1-f*.7,(1.5+.6*sin(t*20+i))*(1-.5*f))
        for i,q in enumerate(SP): an=i*2*pi/18+.05*sin(t*30+i);d=1.9+.25*sin(t*25+i*2);q.location=(.72+d*cos(an),3.5,1.35+d*sin(an)) if o else (0,0,-9);q.rotation_euler=(0,pi/2-an,0)
        for i,q in enumerate(N): f=(t*.9+i/6)%1;q.location=(-.72+.75*sin(i*2.6),1.3,1.4+.9*f) if t>1.3 else (0,0,-9)
        titles(H,t);z=sm(1.25,1.45,t)*(1-sm(1.84,1.98,t));y=sm(1.84,1.98,t)*(1-sm(2.35,2.55,t));camh(mix(mix(mix((0,-1.6,.6),(0,-2.9,1.6),ease(t/1.1)),(-.35,-2.3,1.55),z),(.35,-2.3,1.45),y),mix(mix((0,1.,1.3),(-.28,1.,1.42),z),(.28,1.,1.42),y),30,t,.009+.05*math.exp(-abs(t-1.95)*7))
    return u
def m_end(): return D.end(-1,.04,1.04,1.56)
CUTS=[(0,a_berry,'cut'),(4.60,b_vs,'whip'),(6.19,b_who,'cut'),(7.03,c_sold,'whip'),(13.93,d_ship,'whip'),(20.42,e_cross,'whip'),(23.50,e_deep,'cut'),(27.33,f_old,'whip'),(32.76,f_flip,'cut'),(37.00,g_storm,'whip'),(41.05,g_ramen,'cut'),(42.07,h_call,'whip'),(48.75,i_drum,'whip'),(52.87,j_rail,'black'),(62.30,k_fl,'cut'),(64.07,l_last,'whip'),(66.76,m_end,'whip')]
END=69.5
