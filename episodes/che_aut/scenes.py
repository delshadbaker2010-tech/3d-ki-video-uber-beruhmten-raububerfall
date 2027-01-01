"""Switzerland vs. Austria, a friendly debate on the 3D flag map: the accidental march into Liechtenstein (2007), two neutral countries that cannot start, soldiers, tanks, the jets with office hours (2014, fixed since the end of 2020), houses that are bunkers, nobody to call, and the Habsburg castle that stands in Switzerland. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
nohair=_load('egy_tur','egy_tur/scenes.py').nohair;cow=_load('goldsboro','goldsboro/scenes.py').cow;rain=_load('db_cooper','db_cooper/scenes.py').rain;crown=_load('ger_fra','ger_fra/scenes.py').crown;_pe=_load('por_esp','por_esp/scenes.py');clock_=_pe.clock_
NAT.update(sui=('rrr',0),ost=('rwr',0),sar=('ggg',0),lic=('bbb',0),hab=('kkk',0),hab2=('rrr',0))
INK=lambda:mat('ink',(.010,.010,.013),.95);CHT=lambda:mat('cht',(1,.28,.24),.4,emit=2.3);ATT=lambda:mat('att',(1,.93,.88),.4,emit=2.1)
def wcross(p,y,z,k=1.): box((0,y,z),(.20*k,.02,.065*k),mat('wcr',(.95,.95,.95),.5,emit=.15),p,bev=0);box((0,y,z),(.065*k,.022,.20*k),mat('wcr',(.95,.95,.95),.5,emit=.15),p,bev=0)
def sui(loc,rz=0,mood='smirk',k=1.):
    """Switzerland: red jumper with a white cross, red wool hat with a white rim and pompom"""
    c=nat('sui',loc,rz,mood,k);nohair(c);H=c.head;h=mat('suh',(.42,.24,.09),.5);hair0(H,h);r=mat('shr',(.66,.015,.02),.9,noise=18);sph((0,.03,.60),(.385,.365,.31),r,H,seg=36);tor((0,.02,.52),.365,.065,JM('w',WHC),H);sph((0,.03,.94),(.11,.11,.11),JM('w',WHC),H,seg=18);wcross(c.body,-.278,.86);return c
def ost(loc,rz=0,mood='smirk',k=1.):
    """Austria: red, white and red jumper, grey felt hat with a red band and a feather"""
    c=nat('ost',loc,rz,mood,k);nohair(c);H=c.head;h=mat('osh',(.05,.028,.014),.5);hair0(H,h);g=mat('osg',(.20,.21,.20),.9,noise=20);cyl((0,0,.585),.50,.035,g,H,bev=.01);cyl((0,.01,.72),.33,.27,g,H,r2=.22,bev=.04);tor((0,.01,.63),.325,.03,RED(),H);cap((.30,-.02,.66),(.42,.04,1.02),.04,WHT(),H);people.moustache(H,h,1.15);return c
def sarmy(loc,rz=0,mood='flat',k=1.):
    """Swiss soldier of 2007: green, helmet, backpack"""
    c=nat('sar',loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('suh',(.42,.24,.09),.5));m=mat('shl',(.13,.17,.08),.7,noise=12);lathe([(.50,.0),(.50,.05),(.43,.10),(.41,.26),(.30,.40),(.13,.47),(.01,.48)],m,H,36).location=(0,.04,.52);box((0,.34,.82),(.46,.26,.56),mat('bpk',(.16,.15,.07),.9),c.body,bev=.06);box((.21,-.245,.98),(.10,.02,.10),RED(),c.body,bev=0);wcross(emp((.21,0,0),c.body),-.262,.98,.38);return c
A_=dict(n='Switzerland',t='SWITZERLAND',h=.32,flag=('ch',{}),f=sui,at=(7.5,47.35),view=(8.2,46.5,4.7,.78,.04),num=(8.1,45.35),col=CHT,pc='r',tk=(.18,.24,.13),k=.50,win=2.5)
B_=dict(n='Austria',t='AUSTRIA',h=.42,flag=('at',{}),f=ost,at=(14.6,48.35),view=(13.5,47.2,6.6,.78,-.04),num=(13.4,45.35),col=ATT,pc='w',tk=(.24,.25,.17),k=.66,win=2.9)
D=Duel(A_,B_,(-3,26,40.5,54),.86,47.,((6.9,45.5,.30),(8.9,45.9,.24),(11.3,46.2,.24),(12.6,46.2,.26)))
# ================================================================ HOOK: 2007
def night(fog=(.05,.07,.13)):
    W_((.010,.014,.030),.8,fog);box((0,8,-.05),(40,40,.1),mat('ngr',(.045,.075,.035),.9,noise=7),None,bev=0);r=random.Random(3);g=mat('pin',(.018,.055,.030),.95,noise=8);T_=mat('trk',(.10,.06,.03),.9)
    for x,y,k in((-2.6,4.2,1.2),(2.7,4.6,1.3),(-3.8,6.4,1.5),(3.9,7.,1.5),(-1.6,8.2,1.5),(1.7,8.8,1.6),(-5.4,8.4,1.7),(5.5,9.2,1.7),(0,11.,1.7)): cap((x,y,0),(x,y,.5*k),.08*k,T_,None);[cyl((x,y,(.75+.50*i)*k),(.62-.15*i)*k,.75*k,g,None,v=12,r2=.03) for i in range(3)]
def torch(c):
    e=emp((0,-.05,-.45),c.arm[1]);cap((0,0,.05),(0,-.02,-.22),.045,BLK(),e);cyl((0,-.02,-.26),.075,.08,mat('tl',(1,.95,.75),.3,emit=14),e);return e
def a_rain():
    night();S_=[sarmy((x,y,0),0,'flat',k) for x,y,k in((0,.75,.94),(-.78,1.6,.90),(.80,1.7,.90),(-.1,2.9,.90))];torch(S_[0]);R=rain(110,0,1.5,6,7,6,0,3,.34);mp=emp((0,-.36,.98),S_[0].root);box((0,0,0),(.52,.02,.36),PAP(),mp,bev=0);tube([(-.18,-.015,-.08),(-.05,-.015,.06),(.06,-.015,-.04),(.18,-.015,.10)],.012,RDK(),mp);light((-2.5,-3.,4.),(0,1,1.2),420,.7,(.55,.68,1));light((1.2,-2.2,1.2),(0,.9,1.3),150,.3,(1,.90,.65));light((0,6,4),(0,1.5,1.5),300,.8,(.5,.65,1));H=hud(('BY ACCIDENT?!',.34,RG(),.95,2.82),('2007',.58,WE(2.),2.88,3.78),('NIGHT. RAIN.',.36,CHT(),3.84,5.50),('WRONG TURN...',.32,Y_(2.3),5.56,99),y=1.0)
    def u(p,t):
        R(t);tu=sm(5.5,6.2,t)
        for i,c in enumerate(S_):
            x,y=((0,.75),(-.78,1.6),(.80,1.7),(-.1,2.9))[i];w=sin(t*8+i*.5);c.root.location=(x+.5*tu,y+.0,.05*abs(w));c.root.rotation_euler=(0,.04*w,.65*tu);(c.pose(la=(1.15,-.25),ra=(1.15,-.25),le=.9,re=.9,brow=.5,look=(.3*sin(t*3),-.7)) if i==0 else c.pose(la=(.6*w,.1),ra=(-.6*w,.1),le=.4,re=.4,brow=-.2,look=(0,.1)));c.idle(1.);c.mouth('flat')
        titles(H,t);camh(mix(mix((-.9,-2.6,.8),(.2,-2.9,1.5),ease(t/2.6)),(.1,-2.3,1.6),sm(3.8,5.6,t)),(.1,.9,1.42),27,t,.010)
    return u
def a_lie():
    night((.07,.09,.15));S_=[sarmy((x,y,0),0,'open',k) for x,y,k in((-.45,.75,.92),(-1.15,1.5,.88),(.1,1.8,.88))];tr=sweat(S_[0]);sg=emp((.72,1.25,0));cap((-.45,0,0),(-.45,0,1.9),.04,STEEL(),sg);cap((.45,0,0),(.45,0,1.9),.04,STEEL(),sg);box((0,-.03,2.05),(1.55,.06,.50),mat('sgn',(.01,.10,.42),.5,emit=.35),sg,bev=.02);box((0,-.02,2.05),(1.61,.05,.56),WHT(),sg,bev=.02);text('LIECHTENSTEIN',(0,-.075,2.05),.155,WE(1.5),sg,ext=.003);v=nat('lic',(1.15,1.9,-9),-.3,'flat',.84);nc=emp((0,0,0),v.head);cyl((0,.03,.72),.36,.42,mat('ncp',(.75,.80,.95),.9),nc,r2=.05);sph((.02,.03,.95),(.07,)*3,WHT(),nc,seg=12);R=rain(90,0,1.5,6,7,6,0,3,.34);light((-2.5,-3.,4.),(0,1,1.2),420,.7,(.60,.72,1));light((1.6,-2.2,2.4),(.5,1.1,1.6),260,.4,(1,.92,.72));H=hud(('LIECHTENSTEIN?!',.275,RG(),.05,.94),('OOPS!!',.60,Y_(2.3),1.0,1.36),('OUR BAD!',.46,WE(2.),1.42,99),y=1.0)
    def u(p,t):
        R(t);o=t>.98;b=max(0,t-1.4)
        for i,c in enumerate(S_): c.root.location.y=(.75,1.5,1.8)[i]-.0;c.root.location.x=(-.45,-1.15,.1)[i]-.9*b*b;c.root.location.z=.06*abs(sin(t*14+i))*(b>0)+.10*ease((t-.1)/.1)*(t<.3);c.root.rotation_euler=(0,0,(-.7 if not o else .1));(c.pose(la=(2.6,.4),ra=(2.6,.4),le=.3,re=.3,brow=.95,look=(.9,.3)) if not o else c.pose(la=(.4,.1),ra=(2.3+.25*sin(t*15),.1),le=.4,re=.3,brow=.6,look=(.3,0)));c.idle(1.);c.mouth('open' if not o else 'grin')
        drip(tr,t);v.root.location.z=mix(-2.2,0,ease((t-.9)/.25)) if t>.9 else -9;v.pose(la=(.3,.1),ra=(1.7,-.5),le=.3,re=1.8,brow=.3,lid=.55,look=(-.8,0));v.idle(1.);v.mouth('flat');titles(H,t);camh(mix((.5,-1.6,1.9),(.0,-2.9,1.55),ease(t/.45)),mix((.7,1.2,2.0),(.05,1.0,1.55),ease(t/.45)),27,t,.010+.04*math.exp(-abs(t-.06)*8))
    return u
def b_vs(): return D.vs(.03,1.20,1.0)
def b_who(): return D.who()
def b_neu():
    ring_();a=sui((-.62,.6,0),.5,'smirk',.96);b=ost((.62,.6,0),-.5,'smirk',.96);BD=[]
    for c in(a,b): q=emp((0,0,0),c.head);w=mat('brd_',(.90,.90,.88),.95,noise=14);[sph((.10*j,-.30-.02*(j==0),-.06-.13*i),(.13,.10,.14),w,q,seg=16) for i in range(6) for j in(-1,0,1) if abs(j)<=1-(i>3)];BD.append(q)
    PL=[]
    for c in(a,b): e=emp((0,-.33,.80),c.body);box((0,0,0),(.60,.03,.20),PAP(),e,bev=.01);text('NEUTRAL',(0,-.02,0),.105,RDK(),e,ext=.003);PL.append(e)
    ck,h1,m1=clock_((0,2.3,2.25),.62);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,1.05),('BOTH NEUTRAL!',.32,CHT(),1.12,1.80),('YOU START!',.38,Y_(2.3),1.86,2.24),('NO, YOU START!',.32,Y_(2.3),2.30,2.94),('TAKES FOREVER!!',.28,RG(),3.0,99),y=1.0)
    def u(p,t):
        o=t>3.0;k=max(0,t-3.0)
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            on=(1.84<t<2.27 and i==0) or (2.27<t<2.98 and i==1);hid(PL[i],not 1.1<t<1.84);(c.pose(**{('ra' if d>0 else 'la'):(1.35,-.10+.15*sin(t*12)),('la' if d>0 else 'ra'):(.4,.1)},le=.15,re=.15,brow=.3,look=(d*.8,0),lean=.10) if on else (c.pose(la=(1.0,-.45),ra=(1.0,-.45),le=1.5,re=1.5,brow=.2,look=(d*.5,0)) if t<1.84 else c.pose(la=(.9,.7),ra=(.9,.7),le=1.3,re=1.3,brow=.5,look=(d*.7,0)) if not o else c.pose(la=(.2,.05),ra=(.2,.05),le=.1,re=.1,brow=.2,lid=.6,lean=.06)));c.idle(1.);c.mouth('open' if on else 'flat');g=ease((t-3.1-.1*i)/.7);BD[i].scale=(max(.01,min(1,g*3)),max(.01,min(1,g*3)),max(.01,g));hid(BD[i],t<3.1)
        m1.rotation_euler=(0,t*.5+k*k*14,0);h1.rotation_euler=(0,k*k*2.4,0);titles(H,t);camh(mix(mix((-1.1,-2.2,1.2),(.1,-2.9,1.6),ease(t/2.)),(0,-2.5,1.7),sm(2.9,3.3,t)),(0,.8,1.6),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,.60),[dict(i=1,t=0,tt=[('IF EVERYBODY SHOWS UP',.20,WE(2.),.66,1.76),('AUSTRIA',.42,ATT(),1.82,4.40)],kind='pawn',n=11,d=.46,ps=.50,ts=2.0,dt=.09,vals=['20,000','40,000','55,000'],tv=3.30,ns=.44,ne=4.45),dict(i=0,t=4.56,tt=[('SWITZERLAND',.32,CHT(),4.56,6.95)],kind='pawn',n=28,d=.24,ps=.36,ts=4.8,dt=.05,vals=['50,000','100,000','140,000'],tv=5.72,nz=.35,ns=.32,ne=7.0)],(7.08,'1 : 0',.70,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,.95),[dict(i=1,t=0,tt=[('AUSTRIA',.42,ATT(),1.0,2.60)],kind='tank',n=6,d=.62,k=.82,ts=1.1,dt=.12,vals=['20','40','56'],tv=2.08,ns=.56,ne=2.65),dict(i=0,t=2.78,tt=[('SWITZERLAND',.32,CHT(),2.78,4.45)],kind='tank',n=14,d=.34,k=.50,ts=2.95,dt=.06,vals=['50','100','134'],tv=3.45,nz=.35,ns=.46,ne=4.5)],(4.60,'2 : 0',.70,0))
# ================================================================ ROUND 3: office hours
def airliner(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;w=mat('alw',(.88,.89,.92),.35);f=lathe([(.01,-2.0),(.20,-1.85),(.32,-1.5),(.34,-.9),(.34,1.1),(.22,1.8),(.06,2.2),(.01,2.22)],w,e,30);f.rotation_euler=(-pi/2,0,0);f.scale=(1,1,1);[box((d*1.05,.15,-.08),(1.9,.55,.05),w,e,bev=.02,rot=(0,-d*.10,d*.28)) for d in(-1,1)];[box((d*.45,1.95,.08),(.75,.28,.04),w,e,bev=.01,rot=(0,0,d*.25)) for d in(-1,1)];box((0,1.95,.42),(.05,.42,.72),mat('alt',(.04,.16,.45),.4),e,bev=.02);[lathe([(.01,-.22),(.13,-.2),(.13,.2),(.01,.24)],mat('aen',(.35,.37,.40),.3,.5),e,18).__setattr__('location',(d*.75,-.15,-.28)) for d in(-1,1)];[sph((d*.325,-1.25+.24*i,.08),(.02,.05,.06),mat('awn',(.05,.10,.18),.1),e,seg=8) for d in(-1,1) for i in range(11)];[sph((d*.13,-1.72,.16),(.11,.10,.075),BLK(),e,seg=14) for d in(-1,1)];return e
def e_six():
    W_((.10,.14,.30),.9,(.95,.55,.32));clouds(14,7,9,(.98,.70,.56));clouds(8,1.0,7,(.80,.60,.62));m=mat('mtn',(.16,.17,.24),.95,noise=6);w=mat('mts',(.90,.88,.92),.8);[(cyl((x,y,h/2-2.2),h*.75,h,m,None,v=6,r2=.05),cyl((x,y,h*.80-2.2),h*.75*.42,h*.42,w,None,v=6,r2=.02)) for x,y,h in((-5,13,5.5),(-1.5,15,6.6),(2.6,14,6.0),(6,13,5.2))];box((0,14,-2.0),(60,40,.1),mat('val',(.10,.17,.10),.95,noise=5),None,bev=0);P=airliner(None,.72);ck,h1,m1=clock_((0,2.4,-9),.62);light((-3,-4,3),(0,1,1.4),700,.8,(1,.78,.60));light((4,-3,4),(0,1,1.4),320,.8,(.70,.78,1));H=hud(('ROUND 3: JETS',.28,Y_(2.3),.05,1.16),('2014',.58,WE(2.),1.24,1.94),('6 IN THE MORNING',.245,WE(2.),2.0,2.64),('A HIJACKED PLANE!',.235,RG(),2.70,99),y=1.0)
    def u(p,t):
        P.location=(mix(1.6,-.15,ease(t/4.)),mix(6.5,2.1,ease(t/4.)),1.25+.10*sin(t*2.2));P.rotation_euler=(.05*sin(t*1.7),.10*sin(t*1.9),.25-.15*t/4);o=1.9<t<2.72;ck.location=(0,1.2,1.5+.0) if 0 else (0,2.0,2.55) if t>1.9 else (0,0,-9);k=pops(t,1.95,8);ck.scale=(.55*k,)*3;h1.rotation_euler=(0,pi,0);m1.rotation_euler=(0,0,0);titles(H,t);camh(mix((-1.0,-2.6,.9),(.2,-3.0,1.5),ease(t/3.)),(0,1.6,1.55),27,t,.010)
    return u
def e_shut():
    W_((.20,.22,.38),.9,(.92,.62,.42));clouds(16,8,4,(.95,.72,.60));box((0,8,-.05),(30,30,.1),mat('apr_',(.20,.20,.21),.9,noise=9),None,bev=0);g=mat('hgr',(.20,.25,.24),.7,.2);box((0,3.6,1.75),(6.4,.3,3.5),g,None,bev=.02);DO=[emp((0,0,0)) for _ in(0,1)];dm=mat('hdo',(.34,.37,.38),.5,.3)
    for d,e in zip((-1,1),DO): box((d*.95,3.38,1.35),(1.88,.10,2.7),dm,e,bev=.02);[box((d*(.25+.35*i),3.32,1.35),(.04,.03,2.6),mat('hdl',(.22,.24,.25),.6),e,bev=0) for i in range(5)]
    box((0,3.42,1.35),(3.8,.05,2.7),mat('hin',(1,.85,.55),.5,emit=1.6),None,bev=0);J=[jet(None,.50) for _ in(0,1)];[setattr(j,'location',(d*1.15,2.5,.42)) or setattr(j,'rotation_euler',(0,0,d*.25)) for j,d in zip(J,(-1,1))];Z=[text('Z',(0,0,-9),.22,WE(2.),None,ext=.02) for _ in range(6)];sg=emp((0,1.9,2.42));A1=[box((0,0,0),(1.70,.05,.72),WHT(),sg,bev=.03),text('CLOSED',(0,-.04,.13),.30,RDK(),sg,ext=.004),text('OPEN AT 8:00',(0,-.04,-.19),.145,BLK(),sg,ext=.004)];A2=[box((0,.0,0),(1.70,.05,.72),mat('sg2',(.02,.35,.12),.5,emit=.4),sg,bev=.03),text('OPEN 24/7',(0,-.04,0),.25,WE(1.6),sg,ext=.004)];a=sui((-.62,.95,0),0,'flat',.90);nc=emp((0,0,0),a.head);b=ost((.68,.85,-9),0,'open',.92);C=Conf(60,5,.8);light((-3,-4,4),(0,1.5,1.4),760,.8,(1,.80,.60));light((3,-3,3.5),(0,1.5,1.4),360,.8,(.72,.80,1));H=hud(('WHERE ARE THE JETS?!',.215,WE(2.),.05,1.54),('CLOSED!!',.50,RG(),1.60,2.28),('OPEN AT EIGHT?!',.27,Y_(2.3),2.34,3.08),('AUSTRIA!',.44,ATT(),3.14,4.20),('2 : 1',.66,Y_(2.4),4.26,5.02),('OK, FIXED NOW',.30,GG(),5.08,99),y=1.05)
    def u(p,t):
        o=t>3.1;f=t>5.05
        for i,z in enumerate(Z): g=(t*.55+i/6)%1;d=(-1,1)[i%2];z.location=(d*1.15+.25*sin(g*6),2.2,.9+1.1*g) if not f else (0,0,-9);z.scale=(.5+.8*g,)*3
        for j in J: j.scale=(.50*(1+.03*sin(t*3)),)*3;j.location.z=.42+.03*sin(t*3)+(.25*ease((t-5.1)/.4) if f else 0)
        sp=pops(t,1.58,8);r=ease((t-5.08)/.3);sg.scale=(sp*(abs(cos(pi*r)) if f else 1)+.001,sp,sp);hid(sg,t<1.58);[hid(q,r>.5) for q in A1];[hid(q,r<=.5) for q in A2]
        for d,e in zip((-1,1),DO): e.location.x=d*1.0*ease((t-5.3)/.5)
        (a.pose(la=(2.9,.25),ra=(.6,.5),le=.1,re=.9,brow=.3,lid=.75) if t<1.6 else a.pose(la=(.9,.7),ra=(.9,.7),le=1.3,re=1.3,brow=.5,lid=.45) if not o else a.pose(la=(.3,.1),ra=(1.95,-.55),le=.3,re=1.75,brow=.4,lid=.5) if not f else a.pose(la=(.4,.1),ra=(1.55,-.05),le=.4,re=.5,brow=.3,lid=.1));a.idle(1.);a.mouth('open' if t<1.5 else 'flat' if not f else 'grin')
        b.root.location=(.68,.85,mix(3.2,0,ease((t-3.1)/.2)**2)+.13*abs(sin(t*10))*(3.3<t<5.)) if o else (0,0,-9);yes(b) if t<5. else cross_(b,brow=.1);b.idle(1.);b.mouth('open' if t<5. else 'smirk');C(t,3.3) if t>3.2 else C(0,9);titles(H,t);camh(mix(mix((-.9,-2.6,1.1),(0,-3.0,1.7),ease(t/1.4)),(0,-3.1,1.75),sm(2.9,3.3,t)),(0,1.1,1.62),27,t,.008+.05*math.exp(-abs(t-1.64)*8)+.05*math.exp(-abs(t-3.3)*8))
    return u
# ================================================================ STRATEGY: the house that is not a house
def alps():
    daysky((.26,.50,.90));lawn((.13,.36,.07));m=mat('mtn2',(.24,.25,.28),.95,noise=6);w=mat('mts',(.93,.94,.97),.8);[(cyl((x,y,h/2-.4),h*.72,h,m,None,v=7,r2=.05),cyl((x,y,h*.80-.4),h*.72*.42,h*.42,w,None,v=7,r2=.02)) for x,y,h in((-6.5,17,7),(-2.4,20,8.5),(2.8,19,7.6),(7,17,6.8))];g=mat('pin2',(.03,.14,.06),.95,noise=8);[[cyl((x,y,.5+.38*i),.48-.12*i,.6,g,None,v=12,r2=.03) for i in range(3)] for x,y in((-3.1,6.2),(3.2,6.6),(-4.4,8.),(4.6,8.4),(-2.5,9.5),(2.4,10.))];light((-3,-4,5),(0,1.5,1.3),700,.8,(1,.93,.78));light((3,-3,3.5),(0,1.5,1.3),280,.8,(.7,.82,1))
def g_house():
    alps();wd=mat('chw',(.42,.21,.08),.8,noise=6);R=emp((.25,3.0,0));box((0,0,.45),(2.3,1.6,.9),mat('chb',(.88,.86,.80),.9),R,bev=.02);box((0,.06,1.35),(2.3,1.5,.95),wd,R,bev=.02);[box((d*.78,-.02,2.06),(1.85,2.0,.12),mat('chr',(.24,.10,.05),.8),R,bev=.02,rot=(0,d*.52,0)) for d in(-1,1)];F=emp((0,-.80,.95),R);box((0,-.02,.35),(1.0,.06,.92),wd,F,bev=.01);wn=mat('cwn',(.45,.70,.85),.2,emit=.3);box((0,-.06,.38),(.62,.03,.54),wn,F,bev=0);box((0,-.08,.38),(.04,.03,.54),WHT(),F,bev=0);box((0,-.08,.38),(.62,.03,.04),WHT(),F,bev=0);[box((d*.43,-.07,.38),(.20,.04,.58),mat('sht',(.60,.03,.03),.6),F,bev=.01) for d in(-1,1)];box((0,-.12,.03),(.95,.16,.14),mat('fbx',(.30,.15,.06),.8),F,bev=.02);[sph((-.40+.10*i,-.14,.14),(.065,)*3,mat('flw%d'%(i%2),((.85,.03,.06),(1,.35,.45))[i%2],.7),F,seg=10) for i in range(9)];box((0,-.74,1.31),(.86,.10,.80),mat('dkh',(.01,.01,.012),.95),R,bev=0);cn=emp((0,0,1.30),R);st=mat('gns',(.20,.25,.17),.5,.2);cyl((0,-.55,0),.17,1.5,st,cn,(pi/2,0,0),bev=.02);cyl((0,-1.30,0),.23,.26,st,cn,(pi/2,0,0),bev=.03);cyl((0,-1.44,0),.13,.02,BLK(),cn,(pi/2,0,0));box((.72,-.84,.42),(.40,.06,.80),mat('cdr',(.30,.13,.05),.7),R,bev=.01)
    c=sui((-.62,.9,0),.3,'smirk',.88);k_,KH,KE=cow((1.25,1.1,0),-.5,.62);SM=[sph((0,0,-9),(.2,)*3,mat('smk',(.85,.85,.86),.95,alpha=.5),None,seg=14) for _ in range(8)];H=hud(('THE STRATEGY',.31,Y_(2.3),.35,1.05),('CUTE LITTLE HOUSE',.235,INK(),1.12,2.46),('NOT A HOUSE...',.31,RDK(),2.52,3.36),('A CANNON!!!',.41,RDK(),3.42,99),y=1.0)
    def u(p,t):
        o=t>3.75;k=ease((t-3.62)/.20);F.rotation_euler=(-1.75*k,0,0);F.location.z=.95-.30*k;q=ease((t-3.78)/.18);cn.location=(0,mix(1.0,-.15,q)+.22*math.exp(-max(0,t-4.02)*9)*(t>4.0),1.30);hid(cn,t<3.7)
        for i,x in enumerate(SM): g=(t-4.0)/.45;x.location=(.25+(.15+.5*g)*sin(i*.8),1.3-.4*g,1.35+.45*g*cos(i*1.7)+.3*g) if 0<g<1 else (0,0,-9);x.scale=(.08+.20*g,)*3
        (c.pose(la=(.3,.1),ra=(1.45,.10),le=.3,re=.1,brow=.3,look=(.7,.1)) if t<2.5 else c.pose(la=(.4,.1),ra=(1.9,-.55),le=.4,re=1.5,brow=-.2,lid=.25,look=(.3,0)) if not o else yes(c));c.idle(1.);c.mouth('smirk' if t<2.5 else 'flat' if not o else 'open');KH.rotation_euler=(0,0,.15*sin(t*2)) if not o else (.1,0,-.5+.1*sin(t*20));[e.__setattr__('scale',(1.5,)*3 if o else (1,)*3) for e in KE];k_.location.z=.25*max(0,sin((t-3.8)*9))*(3.8<t<4.15)
        titles(H,t);z=sm(1.0,2.6,t);camh(mix(mix((-1.0,-2.6,1.2),(.2,-3.1,1.6),ease(t/1.3)),(.10,-2.6,1.62),z),(.15,1.3,1.45),27,t,.007+.08*math.exp(-abs(t-4.02)*7))
    return u
def g_bunk():
    alps();st=mat('bnk2',(.42,.42,.40),.9,noise=9);P=((0,.75),(-.85,1.45),(.85,1.5),(-.35,2.6),(.9,2.9));HT=[];K_=[]
    for i,(x,y) in enumerate(P): tor((x,y,.03),.46,.07,st,None);cyl((x,y,.012),.44,.02,mat('hol',(.012,.008,.005),.95),None);e=emp((x,y+.46,.06));cyl((0,-.46,.04),.47,.08,st,e,bev=.02);box((0,-.46,.085),(.5,.05,.01),mat('grs2',(.16,.40,.08),.95),e,bev=0);HT.append(e)
    fs=(sui,lambda l,r,m,k:_nat2('ger',l,k),lambda l,r,m,k:_nat2('fra',l,k),sui,lambda l,r,m,k:_nat2('mex',l,k));K_=[f((x,y,-1.6),0,'grin',.84) for f,(x,y) in zip(fs,P)];TT=(.15,.55,.85,1.15,1.35);H=hud(('A BUNKER SPOT...',.28,INK(),.30,1.28),('FOR EVERYBODY?!',.275,RDK(),1.34,99),y=1.0)
    def u(p,t):
        for e,c,t0,(x,y),i in zip(HT,K_,TT,P,range(5)): k=ease((t-t0)/.14);e.rotation_euler=(1.9*k,0,0);j=ease((t-t0-.08)/.18);c.root.location=(x,y,mix(-1.6,-.42,j)+.10*abs(sin(t*8+i))*(j>=1));c.pose(la=(2.3+.3*sin(t*12+i),.25),ra=(2.3-.3*sin(t*12+i),.25),le=.3,re=.3,brow=.5);c.idle(1.);c.mouth('open' if sin(t*9+i)>0 else 'grin')
        titles(H,t);camh(mix((.6,-2.2,1.2),(0,-2.9,2.0),ease(t/1.4)),(0,1.2,1.05),27,t,.008)
    return u
def _nat2(n,l,k): return nat(n,l,0,'grin',k)
# ================================================================ PARTNERS: nobody
def h_call():
    W_((.02,.025,.05),.6);floor((.07,.08,.13),.4);a=sui((-.72,.8,0),.25,'smirk',.94);b=ost((.72,.8,0),-.25,'smirk',.94);[handset(c,1,False) for c in(a,b)];L=[light((d*.72,-1.0,4.2),(d*.72,.8,.9),0,.25,(1,.94,.82),'SPOT',.75) for d in(-1,1)];light((0,-3.4,2.4),(0,.8,1.3),110,.8,(.6,.72,1));tw=emp((0,0,-9));r=random.Random(4);[tor((0,0,0),.22,.012,mat('twd',(.55,.38,.16),.9),tw,(r.random()*3,r.random()*3,0)) for _ in range(9)];NT=[]
    for c in(a,b): e=emp((0,-.34,.52),c.body);box((0,0,0),(.60,.03,.20),PAP(),e,bev=.01);text('NEUTRAL',(0,-.02,0),.105,RDK(),e,ext=.003);NT.append(e)
    H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.74),('CALLS...',.44,CHT(),.80,1.40),('NOBODY!',.48,WE(2.),1.46,1.92),('NEUTRAL!',.46,RG(),1.98,2.78),('CALLS...',.44,ATT(),2.84,3.46),('ALSO NOBODY!',.32,WE(2.),3.52,4.0),('ALSO NEUTRAL!',.31,RG(),4.06,4.96),('LONELIEST WAR EVER',.225,Y_(2.3),5.02,99),y=1.0)
    def u(p,t):
        for l,on in zip(L,(t<2.8 or t>4.95,t>2.8)): l.data.energy=720 if on else 60
        for c,d,t0,e in((a,1,.75,NT[0]),(b,-1,2.84,NT[1])):
            ca=t0<t<t0+1.2;ne=t>t0+1.2;hid(e,not ne);(c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(0,.3)) if ca else (c.pose(la=(1.3,.5),ra=(2.05,-.30),le=1.2,re=1.95,brow=.5) if t<5. else c.pose(la=(.2,.05),ra=(.2,.05),le=.1,re=.1,brow=.6,lid=.35,look=(-d*.6,-.1))) if ne else c.pose(la=(.3,.1),ra=(2.05,-.30),le=.3,re=1.95,brow=.1));c.idle(1.);c.mouth('open' if ca and sin(t*14)>0 and t<t0+.7 else 'flat')
        k=(t-4.9)/1.5;tw.location=(mix(-2.2,2.2,k),.05,.22+.18*abs(sin(t*6))) if k>0 else (0,0,-9);tw.rotation_euler=(0,t*6,0);titles(H,t);cx=mix(-.55,.55,sm(2.65,2.95,t));z=sm(4.75,5.2,t);camh(mix((cx-.2,-2.1,1.5),(0,-3.2,1.6),z),mix((cx*1.1,.8,1.55),(0,.8,1.35),z),27,t,.007)
    return u
# ================================================================ PLOT TWIST: the castle
def i_habs():
    alps();st=mat('cst',(.56,.52,.44),.95,noise=9);dk=mat('cst2',(.40,.36,.30),.95,noise=9);E=emp((0,6.2,0));sph((0,0,-1.2),(3.6,2.6,2.3),mat('hll3',(.17,.33,.09),.95,noise=8),E,seg=36);box((-.25,0,2.05),(1.5,1.1,2.1),st,E,bev=.03);[box((-.85+.30*i,-.5,3.18),(.18,.16,.20),st,E,bev=.01) for i in range(5)];box((.85,.1,1.65),(1.3,.9,1.2),dk,E,bev=.03);rf=cyl((.85,.1,2.5),.95,.6,mat('csr',(.42,.13,.06),.85),E,(0,0,.785),v=4,r2=.15);[box((x,-.57,z),(.13,.04,.30),BLK(),E,bev=0) for x,z in((-.65,2.5),(-.25,2.5),(.15,2.5),(-.45,1.9),(.0,1.9))];[box((.55+.5*i,-.37,1.75),(.16,.04,.24),BLK(),E,bev=0) for i in(0,1)];fl=emp((-.25,0,3.1),E);cap((0,0,0),(0,0,1.25),.035,STEEL(),fl);fb=emp((.36,0,.92),fl);box((0,0,0),(.68,.03,.62),RED(),fb,bev=0);wcross(fb,-.02,0,1.9);hid(fl,True)
    a=nat('hab',(-.55,.8,0),.15,'smirk',.90);b=nat('hab2',(.55,.8,0),-.15,'smirk',.90);[nohair(c) for c in(a,b)];hair0(a.head,mat('osh',(.05,.028,.014),.5));hair0(b.head,mat('hbh',(.35,.18,.06),.5))
    for c in(a,b): lathe([(.30,0),(.33,.05),(.34,.18),(.30,.05)],G(),c.head,28).location=(0,.02,.62);[sph((.33*cos(x),.02+.33*sin(x),.84),(.045,.045,.07),G(),c.head,seg=10) for x in[i*1.047 for i in range(6)]];tor((0,0,1.15),.20,.07,mat('erm',(.94,.93,.90),.95),c.body)
    people.moustache(a.head,mat('osh',(.05,.028,.014),.5),1.3);FR=emp((0,.45,0));gm_=G();[box((d*1.22,0,1.25),(.14,.10,2.6),gm_,FR,bev=.03) for d in(-1,1)];[box((0,0,z),(2.56,.10,.14),gm_,FR,bev=.03) for z in(0,2.5)];s=sui((.95,.55,-9),-.4,'grin',.86);H=hud(('PLOT TWIST...',.33,INK(),.05,.90),('THE HABSBURGS',.29,INK(),.98,1.96),("AUSTRIA'S FAMOUS FAMILY",.18,RDK(),2.02,3.72),('THEIR FIRST CASTLE...',.20,INK(),3.80,4.82),('IN SWITZERLAND!!',.255,RDK(),4.88,6.02),('AWKWARD!!',.42,RDK(),6.10,99),y=1.0)
    def u(p,t):
        z=sm(3.55,4.1,t);o=t>4.95;FR.location.z=-4.*ease((t-3.5)/.3);hid(fl,t<5.05);fl.scale=(1,1,pops(t,5.05,6));fb.rotation_euler=(0,0,.12*sin(t*7))
        for c,d in((a,1),(b,-1)): (c.pose(la=(.3,.05),ra=(.95,-.5),le=.1,re=1.7,brow=-.1,lid=.3,look=(0,.2)) if t<3.5 else c.pose(la=(.4,.1),ra=(1.5,-.2),le=.3,re=.3,brow=.3,look=(d*.3,.3)) if not o else c.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.95,look=(.5*d,0)));c.idle(1.);c.mouth('smirk' if not o else 'open');c.root.location.x=-d*mix(.55,.62,z)
        k=ease((t-6.05)/.2);s.root.location=(.05,.35,mix(-2.0,0,k)) if t>6.05 else (0,0,-9);s.pose(la=(.9,.7),ra=(.9,.7),le=1.3,re=1.3,brow=.6);s.idle(1.);s.mouth('grin');titles(H,t);camh(mix(mix((0,-2.3,1.5),(0,-2.9,1.5),ease(t/2.)),(0,-3.1,1.55),z),mix((0,.8,1.4),(0,1.6,mix(1.95,1.65,sm(5.9,6.2,t))),z),27,t,.006+.05*math.exp(-abs(t-5.1)*8))
    return u
# ================================================================ SERIOUS PART
def j_end():
    alps();W_((.12,.11,.22),.85,(.95,.52,.30));a=sui((-.52,.95,.30),.3,'smirk',.90);b=ost((.52,.95,.30),-.3,'smirk',.90);wd=mat('bch',(.34,.18,.08),.85,noise=7);box((0,1.15,.42),(2.0,.45,.08),wd,None,bev=.02) if 0 else None;box((0,.9,.15),(2.4,1.3,.30),mat('rck',(.34,.33,.32),.95,noise=8),None,bev=.08);k_,KH,KE=cow((1.7,2.6,0),.9,.60);H=hud(('ONE QUIET BORDER',.25,WE(1.7),.75,2.38),('NOBODY NEEDS THIS WAR',.20,WE(1.7),2.46,99),y=.96)
    def u(p,t):
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(1.22,-.16),('la' if d>0 else 'ra'):(.3,.08)},le=.8,re=.8,brow=.3,look=(d*.7,0));c.idle(1.);c.mouth('smirk')
        KH.rotation_euler=(.25+.1*sin(t*2),0,0);titles(H,t);camh(mix((-.5,-2.3,1.5),(.2,-3.0,1.8),ease(p)),(0,1.0,1.75),27,t,.003)
    return u
def m_end(): return D.end(.48,1.12,1.74,2.32)
CUTS=[(0,a_rain,'cut'),(7.10,a_lie,'cut'),(9.02,b_vs,'whip'),(10.84,b_who,'cut'),(12.60,b_neu,'cut'),(17.66,c_sold,'whip'),(25.92,d_tank,'whip'),(31.50,e_six,'whip'),(35.95,e_shut,'cut'),(42.50,g_house,'whip'),(47.05,g_bunk,'cut'),(49.66,h_call,'cut'),(56.10,i_habs,'cut'),(62.95,j_end,'black'),(66.50,m_end,'whip')]
END=70.1
