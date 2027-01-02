"""Ireland vs. New Zealand, a friendly debate on the 3D flag map: the official wizard of Christchurch (on the payroll until 2021), New Zealand missing on maps, soldiers, zero fighter jets on both sides, a pillow fight, sheep, the Irish fishermen and the navy exercise of 2022, seventy million people with Irish roots, rugby as the open last round. New Zealand is moved next to Ireland and made smaller for the map. Generic figures, no logos. The quiet part: Messines, 1917."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_hr=_load('hun_rou','hun_rou/scenes.py');conf=_hr.conf;_sk=_load('skr_jpn','skr_jpn/scenes.py');sun_l=_sk.sun_l;grass=_sk.grass;nohair=_sk.nohair;handset=_sk.handset;dusk_=_sk.dusk_;k_fl=_sk.k_fl;_fu=_load('fra_usa','fra_usa/scenes.py');wall2=_fu.wall2;_ig=_load('isl_gbr','isl_gbr/scenes.py');hull=_ig.hull;cod=_ig.cod;daysea=_ig.daysea;_ae=_load('arg_eng','arg_eng/scenes.py');stad=_ae.stad;_an=_load('aus_nzl','aus_nzl/scenes.py');nz0=_an.nz;_uw=_load('us_world_','us_world/scenes.py');soldier=_uw.soldier;import people
INK=lambda:mat('ink_',(.010,.010,.013),.95);IRT=lambda:mat('irt',(.25,1,.45),.4,emit=2.1);NZT=lambda:mat('nzt',(.55,.80,1),.4,emit=2.3);RDG=lambda:mat('rdg',(1,.30,.20),.4,emit=2.4);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
C_['G']=(.02,.30,.10);C_['O']=(.90,.28,.04);C_['W']=(.86,.86,.84);C_['V']=(.10,.05,.20);C_['Y']=(.85,.55,.03);C_['P']=(.38,.22,.45)
NAT.update(irl=('GWO',0),wiz=('VVV',0),fsh=('YYY',0),gra=('PPP',0),cl1=('YYY',3),cl2=('OOO',1),cl3=('WWW',2),cl4=('GGG',0))
# New Zealand sits on the other side of the Earth: for this map it is moved next to Ireland and shrunk
_d=gm.data();_d['New Zealand']=[[(-17.4+(x-172.6)*1.26*.50,52.9+(y+41.0)*.50) for x,y in r] for r in _d['New Zealand'] if min(p[0] for p in r)>166 and max(p[0] for p in r)<179 and min(p[1] for p in r)>-47.6 and max(p[1] for p in r)<-34]
def irl(loc,rz=0,mood='smirk',k=1.):
    """Ireland: green, white and orange shirt and a tweed flat cap"""
    c=nat('irl',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('irh',(.13,.055,.02),.55));t=mat('twd_',(.16,.19,.13),.95,noise=34);sph((0,.05,.60),(.40,.40,.185),t,H,seg=32);sph((0,-.30,.545),(.25,.20,.035),t,H,seg=24);sph((0,.03,.785),(.035,.035,.02),t,H,seg=10);return c
def nzl(loc,rz=0,mood='smirk',k=1.): return nz0(loc,rz,mood,k)
def beard(H,m,k=1.): [sph((x,-.27+.03*abs(x)*6,z),(a,.085,b),m,H,seg=20) for x,z,a,b in((0,.02,.17,.14),(0,-.14,.125,.17),(0,-.31,.07,.15),(-.17,.10,.10,.13),(.17,.10,.10,.13))];people.moustache(H,m,1.05)
def wiz(loc,rz=0,mood='grin',k=1.,hat_=True):
    """a friendly generic wizard: pointed hat, long grey beard, dark robe with stars"""
    c=nat('wiz',loc,rz,mood,k);nohair(c);H=c.head;w=mat('wzb',(.80,.80,.80),.9,noise=16);hair0(H,w);beard(H,w);r=mat('wzr',(.055,.025,.16),.85,noise=10);g=mat('wzs',(1,.72,.08),.4,emit=.8);lathe([(.44,.06),(.40,.35),(.33,.65),(.30,.80)],r,c.body,40,sy=.86)
    for a,z,q in((-.5,.30,.05),(.3,.45,.045),(.75,.22,.05),(-.15,.18,.04),(-.9,.52,.04)): R=.40-.10*z;star((R*sin(a)*1.02,-.87*R*cos(a)-.03,z),q,g,c.body)
    c.hat=hat(H) if hat_ else None;return c
def hat(p):
    h=emp((0,.03,.56),p);r=mat('wzr',(.055,.025,.16),.85,noise=10);g=mat('wzs',(1,.72,.08),.4,emit=.8);cyl((0,0,.01),.60,.035,r,h,bev=.012,v=44);lathe([(.37,.02),(.27,.28),(.17,.55),(.09,.78),(.02,.95)],r,h,32);tor((0,0,.06),.365,.030,g,h);[star((.30*sin(a)*q,-.33*cos(a)*q-.035,z),.05,g,h) for a,z,q in((-.35,.22,.93),(.30,.42,.68),(-.05,.62,.47))];return h
def staff(p,loc=(0,-.05,-.29),rot=(0,0,0),k=1.):
    e=emp(loc,p,rot);e.scale=(k,)*3;cap((0,0,-.95),(0,0,.85),.030,mat('stf',(.28,.15,.06),.8,noise=12),e);o=sph((0,0,.98),(.13,)*3,mat('orb',(.25,.75,1),.15,emit=3.5),e,seg=20);[cap((.05*cos(a),.05*sin(a),.82),(.12*cos(a),.12*sin(a),1.0),.018,mat('stf',(.28,.15,.06),.8),e) for a in(0,1.57,3.14,4.71)];return e
def sheep(p=None,k=1.,lo=False):
    """toy sheep facing -y; the head pivot is stored under its name"""
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('wol',(.90,.88,.82),.95,noise=20);d=mat('shf',(.05,.045,.045),.7)
    if lo: sph((0,.02,.34),(.26,.34,.24),w,e,seg=10);sph((0,-.36,.46),(.12,.15,.13),d,e,seg=8);return e
    sph((0,.05,.50),(.34,.46,.32),w,e,seg=22);[sph((.26*cos(a),.05+.36*sin(a),.56+.10*sin(a*3)),(.18,.18,.17),w,e,seg=12) for a in[i*pi/5 for i in range(10)]];[sph((.13*(i%3-1),-.15+.20*(i//3),.76),(.15,.15,.12),w,e,seg=12) for i in range(9)];[cap((x,y,.28),(x,y,.03),.045,d,e) for x in(-.17,.17) for y in(-.20,.30)]
    H=emp((0,-.46,.66),e);_SH[e.name]=H;sph((0,-.07,0),(.155,.20,.17),d,H,seg=18);sph((0,.03,.15),(.15,.13,.10),w,H,seg=12);[(sph((s*.20,.0,.05),(.11,.04,.05),d,H,seg=10,rot=(0,s*.35,0)),sph((s*.075,-.215,.05),(.052,.04,.06),mat('eyew',(.95,.95,.95),.12),H,seg=12),sph((s*.07,-.25,.05),(.026,.018,.030),BLK(),H,seg=8)) for s in(-1,1)];sph((0,-.27,-.06),(.05,.03,.03),mat('shn',(.35,.20,.20),.6),H,seg=8);return e
_SH={}
def kiwi(k=1.):
    """a kiwi, the bird that cannot fly, with pilot goggles; returns root, legs, head"""
    e=emp((0,0,0));e.scale=(k,)*3;b=mat('kwb',(.20,.105,.045),.95,noise=26);o=mat('kwl',(.72,.55,.38),.5);sph((0,.05,.52),(.34,.42,.34),b,e,seg=26);H=emp((0,-.30,.84),e);sph((0,0,0),(.19,.20,.18),b,H,seg=20);cap((0,-.15,-.02),(0,-.62,-.20),.026,o,H);[(sph((s*.085,-.155,.045),(.060,.045,.065),WHT(),H,seg=12),sph((s*.085,-.195,.045),(.030,.018,.034),BLK(),H,seg=8)) for s in(-1,1)];g=mat('kgg',(.45,.24,.08),.5);tor((0,.0,.10),.185,.028,g,H,(.25,0,0));[tor((s*.08,-.15,.155),.062,.020,G(),H,(1.25,0,0)) for s in(-1,1)];L=[]
    for s in(-1,1): q=emp((s*.13,0,.30),e);cap((0,0,0),(0,0,-.26),.030,o,q);[cap((0,0,-.27),(.07*a,-.13,-.285),.022,o,q) for a in(-1,0,1)];L.append(q)
    return e,L,H
class Duel_(Duel):
    def map(s,skip=()): M=super().map(skip);g=M.grid;M.grid=lambda n,d,av=(),ra=.4,m=.10: g(n,d,av,.34,.05);return M
A_=dict(n='Ireland',t='IRELAND',h=.44,flag=('ie',{}),f=irl,at=(-7.9,53.3),view=(-8.0,52.9,4.3,.78,.08),num=(-8.,50.6),col=IRT,pc='y',tk=(.20,.28,.17),k=.60,win=2.9)
B_=dict(n='New Zealand',t='NEW ZEALAND',h=.32,flag=('nz',{'main':2,'panel':3}),f=nzl,at=(-17.1,52.7),view=(-17.1,52.2,5.9,.78,-.08),num=(-12.8,49.5),col=NZT,pc='y',tk=(.20,.30,.14),k=.70,win=3.4)
D=Duel_(A_,B_,(-36,14,42,64),.50,53.,())
# ================================================================ HOOK: the official wizard
def square_():
    """a city square with a grey stone church, no real building"""
    W_((.20,.34,.66),1.,(.86,.80,.78));clouds(16,8,5,(.95,.94,.95));box((0,8,-.06),(40,40,.1),mat('sqr',(.34,.32,.30),.9,noise=8),None,bev=0);s=mat('chs',(.46,.43,.38),.9,noise=12);rf=mat('chr',(.16,.17,.20),.8);g=mat('chw',(.10,.20,.42),.3,emit=.5);box((.5,6.6,1.2),(3.4,2.6,2.4),s,None,bev=.02);cyl((.5,6.6,2.8),2.2,1.0,rf,None,v=4,r2=.05,rot=(0,0,pi/4));box((-1.75,5.6,1.7),(1.1,1.1,3.4),s,None,bev=.02);cyl((-1.75,5.6,4.2),.78,1.7,rf,None,v=4,r2=.01,rot=(0,0,pi/4));[box((x,5.28,1.3),(.34,.05,1.1),g,None,bev=.02) for x in(-.3,.5,1.3)];cyl((.5,5.27,2.15),.01,.02,g);box((-1.75,5.02,1.9),(.34,.05,.9),g,None,bev=.02);light((-3.4,-4,5),(0,1,1.2),620,.6,(1,.93,.82));light((3,-3,3),(0,1,1.2),240,.8,(.70,.82,1))
def a_wiz():
    square_();c=wiz((0,.95,0),0,'grin',.94);S_=staff(c.elb[1]);FX=[star((0,0,-9),.06,mat('fxs',(1,.85,.25),.4,emit=4),None) for _ in range(20)];B=emp((0,0,-9));bm=mat('sck',(.50,.38,.20),.95,noise=14);sph((0,0,0),(.27,.24,.27),bm,B,seg=24);cyl((0,0,.31),.09,.13,bm,B,r2=.16);text('$',(0,-.245,-.10),.28,INK(),B);H=hud(('THIS COUNTRY...',.27,WE(2.),.04,.84),('OFFICIAL WIZARD!!',.235,Y_(2.4),.90,2.06),('ON THE PAYROLL!',.265,Y_(2.4),2.12,99),y=.92)
    def u(p,t):
        o=t>1.30;q=t-1.30;r=t>2.44
        if not o: c.pose(la=(.3,.1),ra=(1.25,.10),le=.3,re=.5,brow=-.5,lid=.3,look=(.8*sin(t*5),0),head=(.16,0,0))
        elif not r: c.pose(la=(2.4,-.45),ra=(2.25,.05+.1*sin(t*12)),le=.3,re=.1,brow=.5)
        else: c.pose(la=(1.45,.05),ra=(2.25,.05+.1*sin(t*12)),le=.5,re=.1,brow=.6,look=(-.6,-.3))
        S_.rotation_euler=(1.72,0,0) if not o else (2.25,0,0);c.root.location.z=.12*abs(sin(t*8))*(1.3<t);c.idle(1.);c.mouth('smirk' if not o else 'open')
        for i,f in enumerate(FX): a=i*2.4;v=(q*1.1+i*.05)%1.1;f.location=((.35+.95*v)*cos(a),.7,1.55+(.35+.85*v)*sin(a)) if o else (0,0,-9);f.rotation_euler=(0,t*5+i,0)
        k=ease((t-2.20)/.24);B.location=(-.42,.38,mix(3.4,1.22,k)+.12*abs(sin(t*8))) if t>2.15 else (0,0,-9);titles(H,t);z=sm(.75,1.25,t);camh(mix(mix((.5,-1.15,1.5),(0,-1.0,1.62),ease(t/.8)),(0,-2.75,1.35),z),mix((0,.95,1.62),(0,1.0,1.60),z),29,t,.009+.11*math.exp(-abs(q)*7)*o)
    return u
def a_mag():
    """sixteen thousand dollars a year, to turn a hat into a sheep"""
    square_();c=wiz((-.50,1.0,0),.15,'grin',.90);S_=staff(c.elb[0],k=.8);hm=emp((.55,.75,0));tb=mat('tbl',(.50,.06,.10),.7);cyl((0,0,.32),.36,.64,tb,hm,bev=.02);tor((0,0,.63),.35,.025,G(),hm);tp=mat('thp',(.02,.02,.025),.4);cyl((0,0,.66),.33,.03,tp,hm);cyl((0,0,.84),.21,.36,tp,hm,r2=.235);tor((0,0,.72),.215,.025,RED(),hm);s=sheep(None,.80);SM=smoke(18,(.80,.70,1.),.5);FX=[star((0,0,-9),.05,mat('fxs',(1,.85,.25),.4,emit=4),None) for _ in range(12)]
    H=hud(('$16,000',.48,Y_(2.4),.05,.80),('A YEAR!!',.46,Y_(2.4),.86,1.48),('TO DO...',.42,WE(2.),1.54,1.80),('MAGIC!',.56,NZT(),1.86,99),y=.92)
    def u(p,t):
        o=t>1.86;q=t-1.86
        c.pose(la=(1.5+.25*sin(t*9)*(not o),-.25),ra=(1.9,.5) if not o else (2.6,-.35+.2*sin(t*13)),le=.3,re=.5 if not o else .3,brow=.3 if not o else .6,look=(.8,-.2));S_.rotation_euler=(1.3,0,0);c.root.rotation_euler=(0,0,.35);c.idle(1.);c.mouth('open' if sin(t*14)>-.2 or o else 'grin')
        k=ease(q/.20);s.location=(.55,.70,mix(.30,1.02+.06*abs(sin(t*9)),k)) if o else (0,0,-9);s.rotation_euler=(0,0,.25*sin(t*6));_SH[s.name].rotation_euler=(.15*sin(t*12),.15*sin(t*7),0);s.scale=(.80*(.3+.7*k),)*3
        for i,f in enumerate(SM): a=i*2.4;f.location=(.55+(.2+1.1*q)*cos(a)*.7,.6,1.05+(.1+1.1*q)*sin(a)*.6) if 0<q<.5 else (0,0,-9);f.scale=(.07*(1.3-q*2),)*3
        for i,f in enumerate(FX): v=(t*1.3+i/12)%1;f.location=mix((-.62,.30,1.35),(.55,.5,1.1),v) if .9<t<1.86 else (0,0,-9);f.location.z+=.12*sin(i*2+t*9) if .9<t<1.86 else 0
        titles(H,t);camh(mix((-.9,-2.1,1.2),(0,-2.75,1.5),ease(t/1.3)),mix((-.3,.9,1.5),(0,.9,1.48),ease(t/1.3)),29,t,.009+.09*math.exp(-abs(q)*7)*o)
    return u
def b_who(): return D.faceoff((('NEW ZEALAND',.32,NZT(),.06,.80),('VS IRELAND!',.33,IRT(),.86,1.84),('WHO WINS?!',.40,Y_(2.3),1.90,99),(SC[0],SC[1],SC[2](),1.92,99,.68)),(1.20,1.86),(.05,.80),s_=-1)
def b_map():
    """New Zealand is missing on the map and then drops into the sea"""
    M=D.map();F=D.figs(M,1.25);a,b=F;L=M.c['New Zealand'];P=M.P(*B_['at'],0);z0=b.root.location.z;SP=smoke(34,(.75,.88,1.),.8);Q=text('?',(0,0,-9),.95,Y_(2.4),None,(.8,0,0));H=hud(('WAIT...',.48,WE(2.),.05,.32),('WHERE IS IT?!',.285,NZT(),.38,1.60),('FORGOTTEN...',.30,WE(2.),1.72,3.16),('AGAIN!!',.50,RDG(),3.22,3.98),('THERE IT IS!',.31,NZT(),4.30,99),y=.80)
    def u(p,t):
        k=ease((t-3.98)/.30)**2;o=t>4.24;q=t-4.24;L.location.z=mix(7.,0,k) if t>3.98 else 90
        if not o: b.root.location.z=z0-.62+.06*sin(t*5);b.pose(la=(1.5,1.0+.3*sin(t*9)),ra=(1.5,1.0-.3*sin(t*9)),le=.4,re=.4,brow=.9 if t<3.2 else -.8,look=(.9*sin(t*6),.1),head=(0,0,.5*sin(t*6)*(t<1.7)))
        else: b.root.location.z=z0+.35*abs(sin(q*8))*math.exp(-q*1.2);yes(b)
        if t>3.90 and not o: b.root.location.y=P[1]-.0
        b.idle(1.);b.mouth('flat' if t<3.2 else 'open');Q.location=(P[0]-.15,P[1]+.1,1.55+.1*sin(t*5)) if .3<t<1.7 else (0,0,-9)
        (a.pose(la=(.4,.1),ra=(2.1,-.35),le=.3,re=1.6,brow=.3) if t<1.6 else a.pose(la=(.9,.3),ra=(.9,.3),le=1.2,re=1.2,brow=.3,lean=.12*sin(t*16)) if not o else a.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.9));a.idle(1.);a.mouth('grin' if not o else 'open')
        for i,f in enumerate(SP): w=i*2.4;v=.8+.6*(i%4)/3;f.location=(P[0]+1.2*cos(w)*(1+1.1*q*v),P[1]+1.7*sin(w)*(1+.8*q*v),max(-.2,3.*v*q-5.5*q*q)) if 0<q<.62 else (0,0,-9);f.scale=(.11,)*3
        titles(H,t);v=D.V(M,1,.95,.35);w=(v[0]+Vector((1.45,0,0)),9.0,.86,0.);g=fly((v[0],v[1]*(1.5-.5*ease(t/.5)),v[2],v[3]),w,(t-1.55)/.5,.5);look(*g,t=t,amt=.010+.16*math.exp(-abs(q)*6)*(q>-.05))
    return u
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.235,Y_(2.3),.05,1.34),[dict(i=0,t=0,tt=[('IRELAND',.44,IRT(),1.38,1.94),('UNDER 8,000',.32,WE(2.),2.00,2.98)],kind='pawn',n=8,d=.34,ps=.58,ts=1.9,dt=.07),dict(i=1,t=3.06,tt=[('NEW ZEALAND',.32,NZT(),3.06,3.74),('ALMOST 9,000!!',.275,WE(2.2),3.80,5.24)],kind='pawn',n=9,d=.44,ps=.66,ts=3.7,dt=.07)],(5.30,'1 : 0 NEW ZEALAND',.215,1))
def d_jets():
    """two hangars: a paper plane, and a bird that cannot fly"""
    W_((.30,.50,.84),1.,(.86,.88,.92));clouds(22,9,6,(.96,.96,.97));box((0,8,-.06),(60,40,.1),mat('apr',(.30,.31,.33),.9,noise=8),None,bev=0);[box((x,-.2,.0),(.8,.07,.01),mat('apl',(.95,.75,.10),.6),None,bev=0) for x in(-4.5,-3,-1.5,0,1.5,3,4.5)];light((-4,-5,6),(0,1.5,1),760,.7,(1,.94,.84));light((4,-4,3),(0,1,1),260,1,(.6,.8,1));DR=[]
    for x,c in((-2.3,(.05,.30,.13)),(2.3,(.05,.08,.28))):
        m=mat('hg%d'%int(x>0),c,.6,noise=5);k=mat('hgk',(.03,.03,.04),.9);box((x,3.9,1.15),(3.1,.1,2.3),k,None,bev=0);[box((x+d*1.60,2.9,1.25),(.16,2.0,2.5),m,None,bev=.02) for d in(-1,1)];box((x,2.9,2.55),(3.5,2.1,.22),m,None,bev=.03);box((x,3.0,-.0),(3.1,2.0,.02),mat('hgf',(.16,.16,.18),.6),None,bev=0);light((x,2.0,2.3),(x,3.0,.6),150,.6,(1,.93,.80));w=mat('hgd',(.60,.63,.66),.45,.3);D2=[]
        for d in(-1,1): e=emp((x+d*.78,1.95,1.2));box((0,0,0),(1.56,.07,2.4),w,e,bev=.01);[box((-.6+.24*i,-.045,0),(.03,.03,2.3),mat('hgl',(.38,.40,.43),.5),e,bev=0) for i in range(6)];D2.append((e,x,d))
        DR.append(D2)
    pp=emp((-2.3,2.3,.95));w=mat('ppl',(.96,.96,.94),.8);me=bpy.data.meshes.new('pp');me.from_pydata([(0,-.75,0),(-.50,.45,.10),(-.07,.45,.06),(0,.45,-.20),(.07,.45,.06),(.50,.45,.10)],[],[(0,1,2),(0,2,3),(0,3,4),(0,4,5)]);me.materials.append(w);o=bpy.data.objects.new('pp',me);lib.S.collection.objects.link(o);o.parent=pp;K,KL,KH=kiwi(1.25);K.location=(2.3,2.4,0);a=irl((-3.35,1.1,0),.3,'grin',.80);b=nzl((1.20,1.1,0),.3,'grin',.80);S1=sweat(a);S2=sweat(b)
    H=hud(('ROUND 2: FIGHTER JETS',.195,Y_(2.3),.05,1.52),('IRELAND...',.38,IRT(),1.58,2.44),('ZERO.',.62,WE(2.2),2.50,3.36),('NEW ZEALAND...',.265,NZT(),3.42,4.50),('ALSO ZERO.',.35,WE(2.2),4.56,99),y=.93)
    def u(p,t):
        for D2,t0 in zip(DR,(2.05,4.02)):
            k=ease((t-t0)/.35)
            for e,x,d in D2: e.location.x=x+d*(.78+1.40*k)
        o=t>2.5;j=t>4.5;pp.location=(-2.3+.10*sin(t*2),2.95,.95+.07*sin(t*3));pp.rotation_euler=(.35,.25*sin(t*2.2),.5*sin(t*1.1));v=t*11*(t>4.3);K.location=(2.3+.25*sin(t*2),3.10,.07*abs(sin(v)) if t>4.0 else -9);K.rotation_euler=(0,.05*sin(v),.35*sin(t*2.3));[setattr(q,'rotation_euler',(.5*sin(v+i*pi),0,0)) for i,q in enumerate(KL)];KH.rotation_euler=(.12*sin(t*6),0,.35*sin(t*3))
        for c,on,t0 in((a,o,2.05),(b,j,4.02)):
            c.pose(la=(.3,.1),ra=(1.9,.55),le=.2,re=.1,brow=.3,look=(.5,.1)) if not on else c.pose(la=(.3,.1),ra=(.3,.1),le=.2,re=.2,brow=.95,lid=.1,look=(.9*sin(t*3),-.1),head=(0,0,0))
            c.idle(1.);c.mouth('grin' if not on else 'flat')
        drip(S1,t if o else -9);drip(S2,t if j else -9);titles(H,t);x=mix(-2.45,2.15,ease((t-3.28)/.45));z=sm(0,1.35,t);r=1-z;camh((x*z,mix(-3.9,-2.1,z)-.5*math.sin(pi*min(1,max(0,(t-3.28)/.45))),mix(2.3,1.45,z)),(x*z,2.0,mix(1.55,1.48,z)),27,t,.008+.05*math.exp(-abs(t-2.5)*7))
    return u
def e_pil():
    """the pillow fight"""
    W_((.05,.05,.13),.8,(.20,.16,.30));floor((.22,.14,.10),.5);box((0,3.2,2),(12,.1,8),mat('plw',(.15,.22,.38),.9),None,bev=0);wd=mat('bdd',(.30,.16,.07),.6,noise=8);box((0,2.2,.30),(2.9,1.4,.4),wd,None,bev=.05);box((0,2.15,.55),(2.8,1.35,.24),mat('mtr',(.88,.86,.80),.9),None,bev=.08);box((0,2.95,.95),(3.0,.10,1.2),wd,None,bev=.05);a=irl((-.62,1.0,0),.55,'grin',.90);b=nzl((.62,1.0,0),-.55,'grin',.90);PW=[box((0,-.20,-.52),(.44,.20,.62),mat('pw%s'%n,c,.95,noise=8),c_.elb[i],bev=.09) for n,c,c_,i in(('g',(.50,.85,.55),a,1),('b',(.55,.68,.95),b,0))];r=random.Random(4);fm=mat('fth',(.97,.97,.96),.9,emit=.15);FE=[(sph((0,0,-9),(.065,.012,.024),fm,None,seg=8),r.uniform(-1,1),r.uniform(.4,1.),r.random()*6) for _ in range(54)]
    light((-2.2,-2.8,3.4),(0,1,1.2),400,.6,(1,.86,.70));light((2.4,-2.4,2.6),(0,1,1.2),260,.6,(.70,.80,1));light((0,1.6,3.8),(0,1.4,1),180,.6,(1,.9,.9));H=hud(('BRO...',.48,WE(2.),.05,.66),('THIS WAR IS A...',.25,WE(2.),.72,1.34),('PILLOW FIGHT!!',.285,Y_(2.4),1.40,99),y=.91)
    HT=(.32,.80,1.45,1.98,2.40)
    def u(p,t):
        for c,d,ph in((a,1,0),(b,-1,pi)):
            w=sin(t*12+ph);s=1.7+1.15*w;hitme=max(0,-w);ar=dict(ra=(s,-.15),re=.15,la=(1.5,-.1),le=1.2) if d>0 else dict(la=(s,-.15),le=.15,ra=(1.5,-.1),re=1.2);c.pose(**ar,brow=-.5+.9*hitme,look=(d*.7,0),lean=.10-.22*hitme,head=(-.12*hitme,0,d*.35*hitme));c.root.location.x=-d*(.60+.10*hitme);c.root.location.z=.08*abs(w);c.idle(1.);c.mouth('open' if w>-.2 else 'grin')
        for o,x,v,f in FE: q=t-.15-.045*(f*8%40)/2;o.location=(x*(.25+1.0*max(0,q)),.75+.5*sin(f),1.45+1.6*v*q-1.0*q*q) if q>0 else (0,0,-9);o.rotation_euler=(t*3+f,t*2.3+f,f+t)
        titles(H,t);z=sm(1.2,1.5,t);camh(mix(mix((-1.1,-1.9,1.2),(.5,-2.3,1.4),ease(t/1.3)),(0,-2.7,1.6),z),(0,1.0,1.46),29,t,.014+.05*math.exp(-abs(t-1.42)*7),roll=.05*sin(t*6)) 
    return u
def f_sheep():
    old=MK.pawn;MK.pawn=lambda pc,v,k: (lambda e:(setattr(e,'location',v),setattr(e,'rotation_euler',(0,0,random.uniform(-.9,.9))),e)[2])(sheep(None,1.,True))
    def ex(M,F):
        r=random.Random(5);Q=[]
        for i in range(46): a=r.random()*6.28;v=M.P(-17.4+4.6*cos(a)*r.uniform(.75,1.25),52.7+4.0*sin(a)*r.uniform(.8,1.2),-.05);e=sheep(None,.30,True);e.location=v;e.rotation_euler=(0,0,r.uniform(-1,1));Q.append((e,v,4.35+.022*i,r.random()*6))
        def X(t,v_):
            for e,v,d,f in Q: e.scale=(.34*pops(t,d,9),)*3;e.location.z=v[2]+.05*sin(t*5+f)
        return X
    try: u=D.count(('ROUND 3: SHEEP',.285,Y_(2.3),.05,1.40),[dict(i=0,t=0,tt=[('IRELAND',.44,IRT(),1.44,1.94),('ALMOST 4 MILLION',.245,WE(2.),2.00,3.20)],kind='pawn',n=8,d=.34,ps=.62,ts=1.95,dt=.06),dict(i=1,t=3.34,tt=[('NEW ZEALAND',.32,NZT(),3.34,3.90),('23 MILLION!!',.34,WE(2.2),3.96,99)],kind='pawn',n=46,d=.25,ps=.60,ts=3.75,dt=.014,zoom=.84)],None,ex)
    finally: MK.pawn=old
    return u
def f_cook():
    """Ireland is carried away by the flock"""
    W_((.28,.52,.88),1.,(.86,.90,.90));clouds(20,8,6,(.97,.97,.98));grass((.13,.38,.09));hl=mat('hlg',(.10,.32,.08),.95,noise=7);[sph((x,13,-1.2),(w,3,h),hl,None,seg=30) for x,w,h in((-4,5,3.0),(4,6,3.4))];sun_l();c=irl((0,1.5,0),0,'flat',.95);S1=sweat(c);r=random.Random(8);SH=[]
    for i in range(30): x=r.uniform(-2.3,2.3);y=-.1+5.2*(i/30);SH.append((sheep(None,r.uniform(.62,.76)),x if abs(y-1.5)>.35 or abs(x)>.5 else x+.9,y,r.random()*6))
    H=hud(('2 : 0',.66,INK(),.05,1.52),('IRELAND IS...',.29,INK(),1.58,2.34),('SO COOKED!!',.33,RDK(),2.40,99),y=.91)
    def u(p,t):
        o=t>1.55
        for e,x,y,f in SH: k=ease((t-.05-.03*(f*3%7))/.7);w=t*13+f;e.location=(x+(1-k)*(-5 if x<0 else 5),y,.10*abs(sin(w))*(.35+.65*(k<1)));e.rotation_euler=(0,.05*sin(w),(1-k)*(1.5 if x<0 else -1.5)+.25*sin(t*2+f));_SH[e.name].rotation_euler=(.16*sin(t*9+f),0,.3*sin(t*3+f))
        u_=ease((t-.9)/.5);c.root.location=(.18*sin(t*3)*u_,1.5,mix(0,.62,u_)+.10*abs(sin(t*11))*u_);c.root.rotation_euler=(0,.13*sin(t*5)*u_,.15*sin(t*4))
        c.pose(la=(2.5,-.25+.25*sin(t*15)),ra=(2.5,-.25-.25*sin(t*15)),le=.2,re=.2,brow=.95,look=(.8*sin(t*9),0)) if u_>.2 else c.pose(la=(.5,.4),ra=(.5,.4),le=.6,re=.6,brow=.9,look=(.9*sin(t*12),-.2))
        c.idle(1.);c.mouth('open');drip(S1,t);titles(H,t);z=sm(1.5,1.7,t)*(1-sm(2.3,2.5,t));camh(mix(mix((.9,-2.6,1.2),(0,-3.0,1.9),ease(t/1.2)),(0,-1.1,2.0),z),mix((0,1.5,1.42),(0,1.5,2.02),z),29,t,.010)
    return u
# ================================================================ STRATEGY: the fishermen
def fman(loc,rz=0,mood='flat',k=1.):
    """fisherman in a yellow raincoat with a rain hat and a short beard"""
    c=nat('fsh',loc,rz,mood,k);nohair(c);H=c.head;y=mat('ysl',(.90,.58,.03),.4);hair0(H,mat('fhr',(.30,.14,.05),.8));b=mat('fbr',(.34,.16,.06),.9,noise=18);[sph((x,-.225+.25*abs(x),z),(.11,.09,.11),b,H,seg=16) for x,z in((0,.03),(-.13,.06),(.13,.06),(-.22,.15),(.22,.15))];sph((0,.03,.58),(.37,.36,.27),y,H,seg=32);e=cyl((0,.06,.53),.52,.035,y,H,bev=.012,v=44);lathe([(.36,.34),(.325,.60),(.30,.80)],y,c.body,40,sy=.86);[sph((0,-.275,z),(.025,.02,.025),BLK(),c.body,seg=8) for z in(.66,.80,.94)];return c
def rod(p,loc=(0,-.05,-.29)): e=emp(loc,p);cap((0,0,-.22),(0,0,1.35),.020,mat('rdd',(.35,.18,.06),.6),e);cap((0,0,-.22),(0,0,.05),.032,BLK(),e);cyl((0,-.06,.02),.06,.05,STEEL(),e,(0,pi/2,0));return e
def g_weap():
    daysea(.05);c=irl((0,.95,-.0),0,'smirk',.98);f=fman((0,1.05,0),0,'flat',.98);R=rod(f.elb[1]);box((0,1.3,.10),(4.4,2.2,.16),mat('pier',(.34,.22,.12),.9,noise=9),None,bev=.02);[box((0,.35+.36*i,.185),(4.4,.02,.012),mat('prl',(.10,.06,.03),.9),None,bev=0) for i in range(6)];[cyl((d*1.05,2.0,.25),.09,.8,mat('pier',(.34,.22,.12),.9),None) for d in(-1,1)];F_=cod(None,.60);SP=smoke(16,(.80,.92,1.),.8);H=hud(('PSSST...',.40,INK(),.05,.70),('SECRET WEAPON',.265,RDK(),.76,2.50),('FISHERMEN.',.35,INK(),2.58,99),y=.91)
    def u(p,t):
        o=t>2.54;q=t-2.54;c.pose(la=(.5,.1),ra=(2.05,-.35),le=.4,re=1.45,brow=-.35,lid=.35,look=(.8*sin(t*5),0),lean=.12);c.root.location=(mix(0,-3.0,ease((t-2.36)/.2)),.95,.18);c.idle(1.);c.mouth('smirk' if sin(t*13)<.2 else 'open')
        f.root.location=(0,1.05,mix(-2.4,.18,ease(q/.16)) if q>-.05 else -9);f.pose(la=(.9,-.35),ra=(1.5,.10),le=1.5,re=.5,brow=-.75,lid=.32);R.rotation_euler=(1.85,.30,0);f.idle(.3);F_.location=(-.20+.0*q,.45,.95) if o else (0,0,-9);F_.location.x=-.34;F_.rotation_euler=(0,-.5+.35*sin(t*19),0)
        for i,s in enumerate(SP): a=i*2.4;s.location=(.8*cos(a)*(1+2*q),.7,.5+2.4*q*(1+(i%3)/3)-5*q*q) if 0<q<.45 else (0,0,-9);s.scale=(.05,)*3
        titles(H,t);z=sm(2.42,2.54,t);camh(mix(mix((-.35,-.9,1.73),(0,-.75,1.80),ease(t/2.2)),(0,-2.45,1.35),z),mix((0,1.,1.74),(0,1.0,1.62),z),29,t,.008+.11*math.exp(-abs(q)*6)*o)
    return u
def fleet_(k0=1.):
    """one grey warship and three small fishing boats with a fisherman on each"""
    s=daysea(.05);W=emp((0,0,0));w_=warship(W,1.55,(.34,.38,.43));dk=mat('wsd',(.12,.13,.15),.6);sph((0,-.1,1.46),(.13,.13,.13),mat('rdm',(.75,.77,.80),.5),w_,seg=16);[cap((d*.15,-.1,.9),(d*.03,-.1,1.38),.02,dk,w_) for d in(-1,1)];cap((-.22,-.1,1.12),(.22,-.1,1.12),.02,dk,w_);[box((d*.18,-.515,.60),(.10,.02,.06),mat('wnw',(1,.85,.5),.4,emit=1.5),w_,bev=0) for d in(-1,1)];B=[]
    for x,y,k,c in((0,.9,.62,(.05,.30,.12)),(-1.15,2.0,.55,(.75,.05,.04)),(1.2,2.1,.55,(.05,.15,.50))): e=emp((x,y,0));h=hull(e,k,c);h.rotation_euler=(0,0,pi/2);f=fman((0,-.30*k,.28*k),0,'flat',.62*k/.62);f.root.parent=e;B.append((e,f,x,y))
    return s,W,B
def g_navy():
    s,W,B=fleet_();H=hud(('THE RUSSIAN NAVY',.235,INK(),.10,1.06),('WANTED TO TRAIN',.245,INK(),1.12,1.96),('FISHERMEN SAID:',.245,INK(),2.02,2.92),('NAH.',.62,RDK(),2.98,3.50),("WE'RE FISHING",.275,INK(),3.56,99),y=.93);R=rod(B[0][1].elb[1])
    def u(p,t):
        s.set(t);W.location=(.25,mix(7.6,5.0,ease(t/2.)),.05+.05*sin(t*1.6));W.rotation_euler=(.02*sin(t*1.3),.02*sin(t),0);o=t>2.98
        for i,(e,f,x,y) in enumerate(B): e.location=(x,y,.02+.05*sin(t*2.2+i));e.rotation_euler=(.05*sin(t*1.9+i),.06*sin(t*1.5+i),0);cross_(f,brow=-.8,lid=.35,look=(0,.0)) if i else f.pose(la=(.9,-.35),ra=(1.5,.15),le=1.5,re=.5,brow=-.8 if o else .1,lid=.35,look=(0,0),head=(0,0,.35*sin(t*13)*(2.98<t<3.5)));f.idle(.3);f.mouth('flat' if i or not(3.0<t<4.1 and sin(t*16)>0) else 'open')
        R.rotation_euler=(1.85,.30,0);titles(H,t);z=sm(1.9,2.1,t);w=sm(2.90,3.02,t)*(1-sm(3.5,3.65,t));camh(mix(mix(mix((1.9,-2.2,1.0),(1.1,-2.6,1.3),ease(t/1.9)),(0,-1.55,1.25),z),(0,-.95,1.28),w),mix(mix((.1,4.,1.7),(0,.8,1.18),z),(0,.8,1.26),w),29,t,.010)
    return u
def g_move():
    s,W,B=fleet_();J=conf(50,6);WK=smoke(26,(.93,.96,1.),.6);H=hud(('THE NAVY MOVED!!',.240,RDK(),.10,1.40),('NO CAP!',.44,INK(),1.46,2.12),('2 : 1',.64,INK(),2.20,99),y=.93)
    def u(p,t):
        s.set(t);J(t,t>2.18);k=ease(t/.8);W.rotation_euler=(.02*sin(t*1.3),.10*sin(pi*k),mix(0,2.75,k));W.location=(.25+1.2*k+.5*max(0,t-.6),5.0+4.2*max(0,t-.55),.05+.05*sin(t*1.6))
        for i,f in enumerate(WK): v=(t*1.3+i/26)%1;f.location=(W.location.x-1.1*(1-k)+.5*sin(i*2.4)-.4*v,W.location.y-1.9-2.2*v,.10+.10*sin(i)) if t>.3 else (0,0,-9);f.scale=(.05+.08*v,)*3
        for i,(e,f,x,y) in enumerate(B): e.location=(x,y,.02+.05*sin(t*2.2+i)+.10*abs(sin(t*9+i))*(t>.7));e.rotation_euler=(.05*sin(t*1.9+i),.06*sin(t*1.5+i),0);(cross_(f,brow=-.8,lid=.35) if t<.7 else yes(f));f.idle(1.);f.mouth('flat' if t<.7 else 'open')
        titles(H,t);camh(mix((-1.5,-2.0,1.2),(0,-2.6,1.55),ease(t/1.1)),mix((.3,3.,1.25),(0,1.6,1.25),sm(.9,1.4,t)),29,t,.010+.04*math.exp(-abs(t-.68)*7))
    return u
# ================================================================ PARTNERS
def h_wiz():
    wall2((.02,.07,.32),(.16,.05,.30),'z');a=nzl((-.74,.9,0),.2,'grin',.86);b=wiz((.72,1.0,0),-.2,'grin',.84);h1=handset(a,-1,False);h2=handset(b,1,False);BX=emp((0,0,-9));cb=mat('cbx',(.52,.34,.17),.95,noise=8);box((0,0,0),(.56,.40,.34),cb,BX,bev=.01);[box((d*.29,0,.20),(.16,.38,.015),cb,BX,bev=0,rot=(0,d*.5,0)) for d in(-1,1)];o_=sph((-.10,0,.24),(.11,)*3,mat('orb',(.25,.75,1),.15,emit=1.5),BX,seg=18);pl=emp((.14,0,.20),BX);[cap((0,0,0),(.10*cos(a_),.06*sin(a_),.24),.022,mat('plg',(.06,.35,.08),.7),pl) for a_ in(0,1.3,2.6,3.9,5.2)];S1=sweat(a)
    H=hud(('THE PARTNERS!',.28,Y_(2.3),.05,.96),('CALL THE WIZARD!',.235,NZT(),1.02,2.24),('PLOT TWIST?',.33,WE(2.),2.32,2.92),('THEY FIRED HIM!!',.240,RDG(),2.98,99),y=.90)
    def u(p,t):
        o=t>2.96;q=t-2.96;hid(h2,o)
        if t<2.3: a.pose(la=(2.2,-.1),le=1.7,ra=(.9+.2*sin(t*9),.1),re=.6,brow=.25,look=(.9,.1));b.pose(ra=(2.2,-.1),re=1.7,la=(.4,.1) if t<1. else (2.5,-.30+.25*sin(t*14)),le=.3,brow=.4,look=(-.9,.1));a.mouth('open' if sin(t*15)>-.2 else 'grin');b.mouth('grin')
        elif not o: a.pose(la=(2.2,-.1),le=1.7,ra=(.5,.1),re=.4,brow=.6,look=(.9,.1));b.pose(ra=(2.2,-.1),re=1.7,la=(.3,.1),le=.2,brow=.6,look=(-.9*sin(t*9),-.2));a.mouth('flat');b.mouth('flat')
        else: a.pose(la=(2.5,.35),ra=(2.5,.35),le=.15,re=.15,brow=.98,look=(.9,0));b.pose(la=(.75,-.05),ra=(.75,-.05),le=.60,re=.60,brow=.85,lid=.30,look=(-.2,-.5),head=(.14,0,.08*sin(t*3)));a.mouth('open');b.mouth('sad')
        hid(h1,o);a.root.rotation_euler=(0,0,.3);b.root.rotation_euler=(0,0,-.3 if not o else -.08);a.root.location.z=.10*abs(sin(t*9))*(t<1);BX.location=(.72,.48,.70+.02*sin(t*5)) if o else (0,0,-9);a.idle(1.);b.idle(1.);drip(S1,t if o else -9);titles(H,t);z=sm(2.86,3.0,t);w=sm(2.2,2.4,t)*(1-z);camh(mix(mix(mix((1.2,-1.8,1.3),(0,-2.75,1.6),ease(t/1.)),(.0,-2.3,1.55),w),(.36,-1.75,1.45),z),mix((0,.9,1.46),(.44,.9,1.46),z),30,t,.008+.10*math.exp(-abs(q)*7)*o)
    return u
def gran(loc,rz=0,mood='grin',k=1.):
    c=nat('gra',loc,rz,mood,k);nohair(c);H=c.head;w=mat('grh',(.78,.78,.80),.9,noise=14);hair0(H,w);[sph((.30*cos(a),.05+.24*sin(a),.60+.06*sin(a*2)),(.13,.13,.12),w,H,seg=14) for a in[i*pi/5 for i in range(10)]];sph((0,.10,.84),(.17,.17,.15),w,H,seg=18);[tor((d*.13,-.37,.40),.098,.014,G(),H,(pi/2,0,0)) for d in(-1,1)];cap((-.035,-.38,.41),(.035,-.38,.41),.010,G(),H);lathe([(.42,.12),(.37,.40),(.31,.70)],mat('grs',(.20,.30,.20),.9,noise=16),c.body,36,sy=.86);[sph((.17*sin(a),-.235*cos(a)+.01,1.09),(.028,)*3,WHT(),c.body,seg=8) for a in[-1.1+.275*i for i in range(9)]];return c
def i_gran():
    """one grandma, and then the whole world shows up"""
    W_((.20,.40,.80),1.,(.84,.88,.88));clouds(30,11,6,(.96,.96,.97));grass((.11,.36,.10));light((-5,-4,8),(0,3,1),1500,.8,(1,.93,.82));light((4,-3,3),(0,1,1),300,.9,(.65,.8,1));a=irl((-.42,.9,0),.15,'grin',.88);handset(a,-1,False);g=gran((.46,.95,0),-.15,'grin',.80);r=random.Random(6);N=[];V=('cl1','cl2','cl3','cl4')
    for i in range(18): y=2.0+.95*(i//6);x=(-2.5+1.0*(i%6)+.5*((i//6)%2));c=nat(V[i%4],(x,y,0),0,'grin',.80);N.append((c,i))
    K_=[pawn('swrbwsygoy'[i%7],(-13+.52*(i%50)+.26*((i//50)%2)+r.uniform(-.14,.14),5.0+.62*(i//50)+r.uniform(-.2,.2),0),1.9) for i in range(900) if abs(-13+.52*(i%50))<2.6+.62*(5.0+.62*(i//50))]
    H=hud(('IRELAND CALLS...',.255,INK(),.05,.66),('EVERYBODY WITH AN',.220,INK(),.72,1.44),('IRISH GRANDMA',.275,RDK(),1.50,2.20),('70 MILLION PEOPLE!!',.205,INK(),2.44,99),y=.93)
    def u(p,t):
        o=t>2.1;a.pose(la=(2.2,-.1),le=1.7,ra=(.9+.2*sin(t*6),.1) if not o else (2.85,-.12),re=.6 if not o else .1,brow=.25,look=(.5,.1));g.pose(la=(.9,-.1),le=1.4,ra=(.9,-.1) if t<1.5 else (2.5,-.30+.25*sin(t*13)),re=1.4 if t<1.5 else .3,brow=.3);a.root.location.z=.10*abs(sin(t*9))*o;g.root.location.z=.07*abs(sin(t*9+1))*o
        for c in(a,g): c.idle(1.);c.mouth('open' if (c is a and sin(t*15)>-.1) or o else 'grin')
        for c,i in N: w=t*9+i*1.7;c.pose(la=(2.6,-.25+.2*sin(w)),ra=(2.6,-.25-.2*sin(w)),le=.2,re=.2,brow=.3);c.root.location.z=.12*abs(sin(w));c.idle(1.);c.mouth('open')
        titles(H,t);z=ease((t-2.0)/.55);b=sm(2.8,4.2,t);camh(mix(mix((-.25,-1.75,1.28),(.05,-1.55,1.35),ease(t/1.8)),mix((0,-3.1,3.2),(0,-3.5,4.0),b),z),mix((.02,.9,1.38),mix((0,3.0,1.65),(0,3.6,1.75),b),z),28,t,.009)
    return u
# ================================================================ 1917 (quiet)
def j_17():
    dusk_();lawn((.06,.085,.04));hl=mat('hl7',(.045,.055,.04),.95,noise=8);[sph((x,12,-1.0),(w,3,h),hl,None,seg=30) for x,w,h in((-4,5,2.3),(4,6,2.6))];a=soldier((-.40,1.1,0),.12,'flat',0);b=soldier((.40,1.1,0),-.12,'flat',1);[c.root.__setattr__('scale',(.90,)*3) for c in(a,b)];[setattr(o.location,'z',o.location.z+.13) for c in(a,b) for o in c.head.children if o.type=='MESH' and o.data.materials and o.data.materials[0].name.startswith('helm')];light((0,-4,3),(0,1,1.2),260,2,(.90,.82,.80));H=hud(('BUT FOR REAL.',.27,WE(1.6),.10,.92),('1917',.52,WE(1.6),1.00,2.14),('IRISH + NEW ZEALAND',.200,WE(1.6),2.26,3.70),('ON THE SAME SIDE',.235,WE(1.6),3.80,4.50),('IN THE SAME BATTLE',.210,WE(1.6),4.58,99),y=.90)
    def u(p,t):
        g=ease((t-3.5)/.7)
        for c,d in((a,1),(b,-1)): inn=(mix(.15,1.30,g),mix(.08,-.62,g));dn=(.15,.08);c.pose(la=dn if d>0 else inn,ra=inn if d>0 else dn,le=.15,re=.15,brow=.3,lid=.2,look=(mix(0,d*.6,g),0));c.idle(t*.3);c.mouth('flat' if t<4. else 'smirk')
        titles(H,t);k=sm(0,5.5,t);camh(mix((.4,-2.9,1.4),(0,-2.1,1.5),k),mix((0,1.2,1.42),(0,1.1,1.44),k),29,t,.002)
    return u
def j_helm():
    """two helmets on a rail, side by side"""
    dusk_();lawn((.05,.075,.035));wd=mat('rl7',(.22,.15,.09),.9,noise=10);cap((-1.4,1.0,.80),(1.4,1.0,.80),.05,wd,None);[cap((x,1.02,0),(x,1.02,.86),.05,wd,None) for x in(-.9,0,.9)];h=mat('helm',(.10,.12,.065),.6,noise=6)
    for x,z in((-.38,.3),(.38,-.2)): e=emp((x,.98,.90),None,(.10,0,z));sph((0,0,.06),(.27,.28,.19),h,e,seg=32);cyl((0,0,.04),.36,.025,h,e,bev=.01,v=40)
    r=random.Random(9);rd=mat('pop',(.75,.03,.02),.6,emit=.10);st=mat('stm_',(.06,.16,.05),.9);A=[]
    for i in range(60): y=.55+3.0*(i/60)**1.2;x=r.uniform(-1.1-.4*y,1.1+.4*y);q=r.uniform(.28,.52);e=emp((x,y,0));cap((0,0,0),(0,0,q),.008,st,e);[sph((.045*cos(a),.045*sin(a),q+.02),(.060,.060,.040),rd,e,seg=10) for a in(0,1.57,3.14,4.71)];sph((0,-.01,q+.045),(.020,.020,.016),BLK(),e,seg=8);A.append((e,r.random()*6))
    light((0,-4,3),(0,1,.8),420,2,(.88,.82,.84));H=hud(('THOUSANDS',.35,WE(1.6),.06,.62),('NEVER CAME HOME',.235,WE(1.6),.66,99),y=.88)
    def u(p,t): [setattr(e,'rotation_euler',(.05*sin(t*1.1+f),.07*sin(t*.9+f),0)) for e,f in A];titles(H,t);camh(mix((.15,-1.5,1.15),(0,-1.2,1.2),ease(p)),(0,1.0,1.02),28,t,.002)
    return u
# ================================================================ the open last round
def l_last():
    A=Crowd(stad(True,75,9));a=irl((-.62,1.1,0),.35,'grin',.92);b=nzl((.62,1.1,0),-.35,'grin',.92);w=mat('pst',(.93,.93,.93),.5);[cap((d*.85,6.4,0),(d*.85,6.4,4.6),.06,w,None) for d in(-1,1)];cap((-.85,6.4,1.7),(.85,6.4,1.7),.06,w,None);B=emp((0,0,0));sph((0,0,0),(.27,.17,.17),mat('rgb_',(.90,.88,.80),.5),B,seg=28);[tor((x,0,0),q,.010,mat('rgl',(.05,.20,.45),.5),B,(0,pi/2,0)) for x,q in((-.12,.155),(.12,.155))];[light((d*2.4,-2.8,3.4),(0,1,1.3),330,.6,c) for d,c in((-1,(.85,1,.88)),(1,(.82,.90,1)))]
    H=hud(('THE LAST ROUND!',.265,Y_(2.3),.08,1.42),('RUGBY!!',.52,WE(2.3),1.50,99),y=.91)
    def u(p,t):
        A(t,.22);o=t>1.48;q=t-1.48
        if not o: B.location=(0,.55,mix(3.6,.95,ease(t/.7))+.25*abs(sin(t*6))*math.exp(-t));[fists(c,t,i,d) for i,(c,d) in enumerate(((a,1),(b,-1)))]
        else:
            B.location=(.34*sin(q*5),.78,1.72+.25*abs(sin(t*8)))
            for c,d in((a,1),(b,-1)): c.pose(la=(2.5,.10*d-.1+.12*sin(t*12)),ra=(2.5,-.10*d-.1-.12*sin(t*12)),le=.2,re=.2,brow=.3,look=(d*.6,.5))
        B.rotation_euler=(t*5,.3,t*3)
        for i,(c,d) in enumerate(((a,1),(b,-1))): c.idle(1.);c.root.location.z=(.04 if not o else .18)*abs(sin(t*9+i));c.mouth('grin' if not o else 'open')
        titles(H,t);camh(mix(mix((0,-1.6,.5),(0,-2.9,1.35),ease(t/1.2)),(0,-2.7,1.55),sm(1.4,1.6,t)),(0,1.0,1.46),30,t,.009+.08*math.exp(-abs(q)*7)*o)
    return u
def m_end(): return D.end(-1,.06,.62,1.30)
CUTS=[(0,a_wiz,'cut'),(3.12,a_mag,'cut'),(5.53,b_who,'whip'),(8.29,b_map,'whip'),(13.38,c_sold,'cut'),(19.32,d_jets,'whip'),(25.07,e_pil,'cut'),(27.78,f_sheep,'whip'),(33.28,f_cook,'cut'),(36.16,g_weap,'whip'),(39.33,g_navy,'cut'),(43.58,g_move,'cut'),(46.47,h_wiz,'whip'),(50.77,i_gran,'whip'),(54.92,j_17,'black'),(60.48,j_helm,'cut'),(61.91,k_fl,'cut'),(63.45,l_last,'whip'),(65.71,m_end,'whip')]
END=68.9
