"""Italy vs. Spain, a friendly debate on the 3D flag map: the secret Italian divers' base inside the ship Olterra in Algeciras (1942/43), soldiers, tanks, stealth jets, France in the middle, island hopping, Nonna vs. Abuela, and who ruled whom in history."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_c=_load('chn_jpn','chn_jpn/scenes.py');deep_=_c.deep_;Bub_=_c.Bub_;eu=_load('usa_europe','usa_europe/scenes.py').eu;crown=_load('ger_fra','ger_fra/scenes.py').crown
NAT.update(spn=('ryr',0),non=('ggg',0),abu=('rrr',0),dvr=('kkk',0),cen=('rrr',0),ksp=('ryr',0))
def ita(loc,rz=0,mood='smirk',k=1.):
    c=nat('ita',loc,rz,mood,k);H=c.head;g=mat('bsg',(.02,.30,.09),.6);sph((0,.02,.60),(.385,.375,.23),g,H);sph((0,-.34,.55),(.25,.20,.028),g,H);star((0,-.345,.70),.06,WHT(),H,(-.35,0,0));return c
def esp(loc,rz=0,mood='smirk',k=1.):
    c=nat('spn',loc,rz,mood,k);H=c.head;b=mat('crd',(.10,.025,.02),.7);cyl((0,0,.60),.55,.045,b,H,bev=.012);cyl((0,.02,.72),.31,.24,b,H,bev=.03);tor((0,.02,.64),.315,.028,JM('r',REDC),H);return c
def hairm(H,m):
    for o in H.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,q in enumerate(o.data.materials):
                if q and q.name[:2]=='nh': o.data.materials[i]=m
def granny(kind,loc,rz=0,mood='flat',k=1.):
    """Nonna (green dress, wooden spoon) or Abuela (red dress, pan)"""
    c=nat('non' if kind else 'abu',loc,rz,mood,k);H=c.head;gr=mat('gry',(.72,.72,.75),.9,noise=22);sph((0,.06,.50),(.40,.37,.27),gr,H);sph((0,.10,.82),(.17,.17,.15),gr,H);[sph((d*.33,.0,.34),(.09,.14,.17),gr,H) for d in(-1,1)];gd=mat('gol',(1,.70,.12),.25,.8)
    for d in(-1,1): tor((d*.145,-.40,.30),.115,.013,gd,H,(pi/2,0,0))
    cap((-.03,-.41,.30),(.03,-.41,.30),.010,gd,H);ap=mat('apr',(.95,.94,.90),.8);box((0,-.245,.74),(.34,.05,.52),ap,c.body,bev=.02);wd=mat('wdd',(.45,.24,.09),.7);t=emp((0,0,0),c.root)
    if kind: cap((0,0,-.10),(0,0,.42),.026,wd,t);sph((0,0,.52),(.10,.045,.14),wd,t)
    else: cap((0,0,-.10),(0,0,.32),.030,BLK(),t);cyl((0,-.02,.52),.22,.06,mat('pfn',(.06,.06,.065),.35,.7),t,(pi/2,0,0),bev=.015)
    c.tool=t;hairm(H,gr);return c
def diver(loc,k=.6):
    c=nat('dvr',loc,0,'grin',k);H=c.head;rb=mat('rbk',(.03,.035,.045),.45);sph((0,.05,.30),(.40,.38,.42),rb,H);tor((0,-.36,.31),.21,.035,mat('msk',(.85,.60,.05),.4),H,(pi/2,0,0)).scale=(1.25,.9,1);cap((0,.30,.62),(0,.30,1.02),.10,mat('oxy',(.55,.58,.62),.3,.7),c.body);cap((.05,-.40,.08),(.22,-.25,-.10),.03,rb,H);hairm(H,rb);return c
def torp(p=None):
    e=emp((0,0,0),p);m=mat('trp',(.20,.24,.22),.4,.5);f=lathe([(.01,-1.35),(.12,-1.28),(.20,-1.05),(.22,-.8),(.22,.9),(.10,1.25),(.01,1.28)],m,e,26);f.rotation_euler=(-pi/2,0,0);[box((0,1.18,0),(a,.20,b),m,e,bev=.01) for a,b in((.62,.03),(.03,.62))];sph((0,-1.30,0),(.10,.10,.10),mat('lmp',(1,.85,.45),.3,emit=12),e,seg=14);return e
ITT=lambda:mat('itt',(.25,1,.40),.4,emit=2.);EST=lambda:mat('est',(1,.76,.10),.4,emit=2.1);FRT=lambda:mat('frt',(.35,.60,1),.4,emit=2.2)
A_=dict(n='Italy',t='ITALY',h=.56,flag=('it',{'panel':3}),f=ita,at=(12.6,42.9),view=(12.4,41.3,6.2,.74,.08),num=(12.2,35.6),col=ITT,pc='g',tk=(.16,.30,.14),k=.70,win=3.2)
B_=dict(n='Spain',t='SPAIN',h=.56,flag=('es',{}),f=esp,at=(-3.6,40.7),view=(-3.8,39.4,6.0,.74,-.08),num=(-3.8,34.4),col=EST,pc='r',tk=(.42,.34,.14),k=.74,win=3.2)
D=Duel(A_,B_,(-14,24,33,51),.40,41.,((7.5,45.8,.34),(9.5,46.4,.36),(11.5,46.6,.34),(-1.0,42.8,.24),(.6,42.6,.26),(1.8,42.4,.22)))
# ================================================================ HOOK
def a_divers():
    deep_();h=mat('hul',(.32,.07,.05),.8,noise=9);S_=emp((.35,3.6,2.35));S_.rotation_euler=(0,.10,0);sph((0,0,0),(3.0,.95,1.25),h,S_,seg=44);box((0,0,1.0),(5.6,1.7,1.4),mat('hub',(.05,.055,.07),.8),S_,bev=.1);hl=box((-.35,-.88,-.25),(1.15,.40,.95),mat('hol',(1,.72,.25),.5,emit=3.),S_,bev=.05);r=random.Random(3);[box((r.uniform(-2,2),-.86+.3*abs(r.uniform(-.4,.4)),r.uniform(-.3,.5)),(.30,.05,.22),mat('ptc',(.16,.13,.12),.9),S_,bev=.01) for _ in range(6)];box((0,4,-.35),(30,16,.4),mat('sbd',(.10,.10,.07),.95,noise=7),None,bev=0);[sph((r.uniform(-2.6,2.6),r.uniform(1,5),-.15),(r.uniform(.2,.5),r.uniform(.2,.4),r.uniform(.15,.4)),mat('rck',(.05,.06,.065),.95),None,seg=12) for _ in range(12)]
    T=[]
    for i,x in enumerate((-.42,.62)): e=torp();q=diver((0,-.1,.10),.72 if i==0 else .66);q.root.parent=e;T.append((e,q,x,.55*i))
    bb=Bub_(30,1,2.2,-.1,3.4);light((-1.,-2.4,2.6),(0,.8,1.1),330,.6,(.75,.92,1));light((0,2.6,2.0),(0,.5,1.1),160,.5,(1,.70,.30));H=hud(('SECRET DIVERS!',.32,Y_(2.4),.95,2.0),('INSIDE A SHIP...',.29,WE(2.),2.05,3.32),('IN SPAIN!!',.46,EST(),3.40,99),y=.92)
    def u(p,t):
        bb(t)
        for e,q,x,d in T:
            k=ease((t-d)/2.6);e.location=(mix(0,x,k),mix(3.3,.75,k),mix(1.75,.80,k)+.05*sin(t*3+d*4));e.rotation_euler=(.12*sin(t*2+d),.10*sin(t*2.4+d*3),.35*(x>0)*-1*k+.22*(x<0)*k);q.pose(la=(1.2,-.2),ra=(1.2,-.2),le=.7,re=.7,brow=-.3,look=(.6*sin(t*3+d),0)) if t<3.3 else q.pose(la=(1.2,-.2),ra=(2.5,.5+.3*sin(t*12+d)),le=.7,re=.2,brow=.3);q.idle(1.);q.mouth('grin')
        titles(H,t);camh(mix((.9,-1.5,.6),(0,-2.5,1.35),ease(t/1.8)),mix((.1,2.,1.6),(.03,.9,1.42),ease(t/1.8)),27,t,.012+.03*math.exp(-abs(t-3.42)*7))
    return u
def a_movie():
    W_((.02,.012,.03),.6);floor((.30,.02,.03),.5);cu=mat('cur',(.40,.015,.03),.8);[cap((-2.6+.26*i,3.1,0),(-2.6+.26*i,3.1,4.6),.15,cu) for i in range(21)];q=diver((-.05,.7,0),1.0);q.gl=shades(q.head,True);cb=emp((.60,.25,1.02));box((0,0,-.02),(.62,.05,.42),BLK(),cb,bev=.02);text('TAKE 1',(0,-.03,-.03),.12,WHT(),cb,ext=.002);tp=emp((-.31,0,.21),cb);box((.31,0,.05),(.62,.05,.09),WHT(),tp,bev=.01);[box((.08+.15*i,-.028,.05),(.06,.01,.09),BLK(),tp,bev=0,rot=(0,.5,0)) for i in range(4)];light((-1.8,-2.6,3.6),(0,.7,1.3),520,.4,(1,.92,.8));light((2.2,-1.8,3.),(0,.7,1.3),260,.5,(.6,.7,1));C=Conf(26,3,.8);H=hud(('STRAIGHT OUT OF',.27,WE(2.),.45,1.0),('A MOVIE!!',.46,Y_(2.4),1.05,99),y=.92)
    def u(p,t): C(t);cross_(q);q.idle(1.);q.mouth('grin');tp.rotation_euler=(0,-.55*(1-sm(.30,.40,t)),0);cb.location=(.62,.25,1.05+.05*sin(t*5));cb.rotation_euler=(0,.06*sin(t*6),0);titles(H,t);camh(mix((-.8,-1.7,1.0),(0,-2.7,1.6),ease(t/1.)),(0,.5,1.60),27,t,.008+.04*math.exp(-abs(t-.4)*9))
    return u
def b_vs(): return D.vs(.05,.78,.52)
def b_who(): return D.who()
def b_pals():
    room((.15,.08,.05));a=ita((-.40,.7,0),.3,'grin',.95);b=esp((.42,.7,0),-.3,'grin',.95);key3((0,.7,1.4),1.25);P=smoke(26,(.82,.76,.66),.75);FL=[star((0,0,-9),.09,mat('sty_',(1,.80,.05),.5,emit=.8),None) if 0 else sph((0,0,-9),(.05,)*3,mat('sty_',(1,.80,.05),.5,emit=1.),None,seg=8) for _ in range(6)];H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.80),('BASICALLY COUSINS!',.255,Y_(2.3),.86,1.84),('COUSINS FIGHT HARDEST',.215,RG(),1.95,99),y=.88)
    def u(p,t):
        o=t>2.2;f=max(0,t-2.2)
        for c,d in((a,1),(b,-1)):
            if t<1.9: c.pose(**{('ra' if d>0 else 'la'):(1.55,.45),('la' if d>0 else 'ra'):(.6,.1)},le=.2,re=.2,brow=.4,look=(d*.6,0),lean=0);c.root.location=(-d*.40,.7,.04*abs(sin(t*8)))
            else: fists(c,t,int(d>0),d);c.root.location=(-d*(.40-.12*min(1,f*4)),.7+.1*sin(t*21+d),.06*abs(sin(t*19)));c.root.rotation_euler=(0,.18*sin(t*17+d)*o,d*.6)
            c.idle(1.);c.mouth('grin' if t<1.9 else 'open')
        for i,q in enumerate(P): z=t*7+i*2.4;q.location=(.62*cos(z)*(.5+.5*((i*.37)%1)),.55+.25*sin(z),.35+1.1*((i*.29+t*.8)%1)) if o else (0,0,-9);q.scale=(.10+.07*((i*.53+t)%1),)*3
        for i,q in enumerate(FL): z=t*5+i;q.location=(.85*cos(z),.4,1.0+.7*sin(z*1.3)) if o else (0,0,-9)
        titles(H,t);camh(mix((1.0,-1.8,1.4),(0,-2.75,1.65),ease(t/1.2)),(0,.6,1.55),27,t,.008+.03*o)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.0),[dict(i=0,t=0,tt=[('ITALY',.56,ITT(),1.08,3.60)],kind='pawn',n=22,d=.33,ps=.62,ts=.85,dt=.045,vals=['40,000','80,000','120,000','160,000'],tv=2.35,ns=.42,ne=3.75),dict(i=1,t=3.72,tt=[('SPAIN',.56,EST(),3.74,5.10)],kind='pawn',n=17,d=.44,ps=.62,ts=3.82,dt=.045,vals=['40,000','80,000','120,000'],tv=4.42,ns=.42,ne=5.2)],(5.18,'1 : 0 ITALY!',.40,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.80),[dict(i=0,t=0,tt=[('ITALY',.56,ITT(),1.86,3.30)],kind='tank',n=9,d=.48,k=.95,ts=1.3,dt=.08,vals=['100','200'],tv=2.72,ns=.55,ne=3.5),dict(i=1,t=3.45,tt=[('SPAIN',.56,EST(),3.47,4.70),('BOOM!',.60,RG(),4.76,5.22)],kind='tank',n=13,d=.55,k=.95,ts=3.55,dt=.07,vals=['100','200','300'],tv=4.10,ns=.55,ne=5.2)],(5.28,'1 : 1 !!',.56,1))
def e_sea(): return D.count(('ROUND 3',.42,Y_(2.3),.05,.75),[dict(i=0,t=0,tt=[('SEA AND SKY',.33,WE(2.),.80,1.95),('ITALY',.56,ITT(),2.0,3.18),('2 STEALTH SHIPS',.26,Y_(2.3),3.24,99)],vals=['1','2'],tv=2.55,ns=.75,ne=99,num=(12.4,35.4))],None,ships2)
def ships2(M,F):
    S_=[]
    for i,(lo,la,rz) in enumerate(((10.6,40.0,-.5),(17.2,39.0,-.35))):
        e=carrier(None,.24);e.rotation_euler=(0,0,rz-1.0);S_.append((e,M.P(lo,la,-.02),1.75+.32*i,rz))
    J=[(stealth_jet(.20),i) for i in range(4)]
    def u(t,v):
        for e,q,d,rz in S_: k=ease((t-d)/.45);e.location=q+Vector((0,-1.4*(1-k),.02*sin(t*3)));e.scale=(.24*pops(t,d,8),)*3
        for j,i in J: f=t-3.0-.12*i;s=S_[i%2];j.location=s[1]+Vector((.1+.9*max(0,f)*(1 if i%2 else -1)*.6,.9*max(0,f)-.12*(i//2),.28+.55*max(0,f))) if t>2.5 else (0,0,-9);j.rotation_euler=(.30*(f>0),0,pi+(.35 if i%2==0 else -.35));j.scale=(.20*pops(t,2.6+.1*i,8),)*3
        z=sm(1.6,2.1,t);return (v[0].lerp(M.P(13.6,40.6,.25),z),v[1]*(1-.10*z),v[2]-.10*z,v[3])
    return u
def stealth_jet(k): j=jet(None,k);return j
def e_nah():
    room((.13,.05,.05));a=esp((-.30,.95,0),.12,'flat',.98);w=ita((.80,1.35,0),-.5,'grin',.80);tr=emp((.52,.35,1.12));cyl((0,0,0),.46,.03,STEEL(),tr,bev=.01);j=jet(None,.34);j.parent=tr;j.location=(0,0,.12);key3((0,.8,1.4),1.25);H=hud(('STEALTH JETS?',.32,WE(2.),.05,.98),('NO THANKS!',.42,RG(),1.04,2.30),('BOLD MOVE, BRO!',.29,Y_(2.4),2.40,99),y=.92)
    def u(p,t):
        o=t>.95;k=sm(1.15,1.45,t);tr.location=(.42+1.9*k,.35,1.12+.5*k*(1-k));tr.rotation_euler=(0,.05*sin(t*5)+1.2*k,t*.8);(a.pose(la=(.4,.1),ra=(1.5,.25),le=.4,re=.5,brow=.4,look=(.6,-.2)) if not o else a.pose(la=(.6,-.3),ra=(1.55,mix(-.3,.75,sm(1.0,1.3,t))+.25*sin(t*12)*(t<2.2)),le=.9,re=.3,brow=-.3,lid=.4,head=(0,0,.22*sin(t*11)*(t<2.3))));a.idle(1.);a.mouth('flat' if t<2.3 else 'smirk');w.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9) if o else w.pose(la=(.5,.1),ra=(1.5,-.2),le=.5,re=.4);w.idle(1.);w.mouth('open' if o else 'grin')
        titles(H,t);camh(mix((-.9,-1.8,1.2),(.05,-2.7,1.6),ease(t/1.1)),(.08,.6,1.52),27,t,.008+.05*math.exp(-abs(t-1.15)*8))
    return u
# ================================================================ STRATEGY
def g_plan():
    M=D.map();fr=eu('fra',tuple(M.P(2.6,46.6,.05)),0,'smirk',.95);bg=emp((0,0,0),fr.root);cap((.34,-.30,.62),(.62,-.40,1.12),.055,mat('bgt',(.80,.48,.16),.8,noise=12),bg);a=ita(M.P(9.1,40.1,M.top),0,'smirk',.66);b=esp(M.P(-3.0,40.4,M.top),0,'smirk',.78);it=ita(M.P(11.9,43.6,M.top),0,'smirk',.78);[lean(c) for c in(fr,a,b,it)];S0=M.P(8.9,40.0,M.top);S1=M.P(4.05,39.95,M.top);dm=mat('dsh',(1,.8,.1),.5,emit=1.8);n=14;DS=[(box(S0.lerp(S1,(i+.5)/n)+Vector((0,0,.05+.62*sin(pi*(i+.5)/n))),(.07,.04,.03),dm,None,bev=0),i/n) for i in range(n)];Dr=sweat(fr)
    H=hud(('THE STRATEGY',.31,Y_(2.3),.08,.92),('FRANCE IS IN THE WAY',.225,FRT(),1.72,2.88),('AWKWARD...',.42,WE(2.),2.96,3.42),('ISLAND TO ISLAND!',.265,Y_(2.3),3.62,4.86),('SARDINIA',.40,ITT(),4.94,5.66),('MENORCA',.42,EST(),5.72,6.22),('300+ KM',.52,WE(2.),6.28,99));v0=(M.P(3.5,43,.2),9.6,.86,0);v1=(M.P(4.2,44.6,.55),6.6,.62,.0);v2=(M.P(6.6,40.2,.5),4.3,.60,-.08)
    def u(p,t):
        k=sm(5.35,6.05,t);jmp=5.3<t;o=1.7<t<3.6
        a.root.location=S0.lerp(S1,k)+Vector((0,0,.75*sin(pi*k)));hid(a.root,t<3.5);[hid(x,f>k or t<5.35) for x,f in DS]
        fr.pose(la=(.6,-.2),ra=(.6,-.2),le=1.2,re=1.2,brow=.5 if not o else .8,look=(.9*sin(t*4),0));fr.idle(1.);fr.mouth('flat' if t<3. else 'smirk');drip(Dr,t if 2.6<t<3.6 else -9)
        for c,d in((b,1),(it,-1)): (fists(c,t,int(d>0),d) if t<1.6 else (c.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=-.4,lid=.35,look=(d*.9,.1)) if t<3.6 else cross_(c)));c.idle(1.);c.mouth('smirk' if t<1.6 else 'flat')
        (a.pose(la=(2.5,.6),ra=(2.5,.6),le=.2,re=.2,brow=.5) if jmp else a.pose(la=(.4,.1),ra=(2.35,-.5),le=.4,re=1.6,look=(-.6,.2)));a.idle(1.);a.mouth('open' if jmp else 'smirk');hid(it.root,t>3.5);titles(H,t)
        z=sm(1.2,1.8,t);v=tuple(x.lerp(y,z) if isinstance(x,Vector) else mix(x,y,z) for x,y in zip(v0,v1));v=fly(v,v2,(t-3.4)/.42,2.) if t>3.4 else v;w=sm(5.3,6.1,t);v=(v[0]+Vector((-.45*w,0,0)),v[1],v[2],v[3]+.15*w);look(*v,t=t,amt=.008+.04*math.exp(-abs(t-6.08)*9))
    return u
# ================================================================ PARTNERS
CLUB=('France','Portugal','Belgium','Netherlands','Luxembourg','Germany','Austria','Slovenia','Croatia','Czechia','Slovakia','Hungary','Poland','Greece','Bulgaria','Romania','Denmark')
def h_call():
    M=D.map(CLUB);nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[];ga=gm.data()
    for i,n in enumerate(sorted(CLUB,key=lambda n:abs(ga[n][0][0][0]-6)+abs(ga[n][0][0][1]-45))): R=[M._r(r) for r in ga[n] if min(p[0] for p in r)>-12 and max(p[0] for p in r)<33 and max(p[1] for p in r)>33];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.13,nb,None,wl,.014),1.10+.06*i))
    a=ita(M.P(12.6,42.8,M.top),0,'open',1.05);b=esp(M.P(-3.4,40.2,M.top),0,'open',1.08);[handset(c) for c in(a,b)];[lean(c,-.24) for c in(a,b)];H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.95),('BOTH IN NATO!',.33,WE(2.),1.02,1.88),('BOTH IN THE EU!',.30,Y_(2.4),1.94,2.98),('SO WHO DO THEY CALL?',.215,WE(2.),3.04,99))
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        for i,c in enumerate((a,b)): (c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3) if t<2.95 else c.pose(la=(1.45,.9),ra=(2.05,-.30),le=.5,re=1.95,brow=.9,look=((-.8,.8)[i],0)));c.idle(1.);c.mouth('open' if sin(t*15+i*2)>0 else 'grin' if t<2.95 else 'flat')
        titles(H,t);look(M.P(4.6,42.6,.6),mix(9.6,9.2,ease(p)),mix(.80,.64,ease(p)),mix(-.10,.08,p),t=t,amt=.007)
    return u
def h_gran():
    ring_();a=granny(1,(-.55,.55,0),.35,'flat',.98);b=granny(0,(.55,.55,0),-.35,'flat',.98);ia=ita((-1.25,1.9,0),.2,'open',.72);ib=esp((1.25,1.9,0),-.2,'open',.72);D1=sweat(ia);D2=sweat(ib);H=hud(('GRANDMA!!',.46,RG(),.05,.70),('NONNA',.50,ITT(),.76,1.30),('VS ABUELA!',.42,EST(),1.36,2.24),("NOW I'M SCARED",.29,WE(2.),2.32,99),y=.92)
    def u(p,t):
        for c,d,s_ in((a,1,.0),(b,-1,1.3)):
            on=(t>.7 and d>0 and t<1.32) or (d<0 and 1.32<t<2.25);w=sin(t*13+s_);c.pose(**{('la' if d<0 else 'ra'):(.55,-.35),('ra' if d<0 else 'la'):(2.25+.35*w,.12)},le=.9,re=.45,brow=-.95,lid=.25,look=(d*.7,0),lean=.06);c.root.location=(-d*(.44-.05*abs(w)),.55,.07*abs(sin(t*9+s_))*on);c.idle(1.);c.mouth('open' if on else 'flat')
            c.tool.location=(-d*.44,-.12,1.42+.05*w);c.tool.rotation_euler=(.20,-d*(.10+.30*w),0)
        for c,d in((ia,1),(ib,-1)): c.pose(la=(2.6,.35),ra=(2.6,.35),le=.2,re=.2,brow=.9,look=(d*.5,0));c.root.location.x=-d*1.25*.62+.012*sin(t*48);c.idle(1.);c.mouth('open')
        drip(D1,t);drip(D2,t+.3);titles(H,t);camh(mix((0,-1.6,1.4),(0,-2.7,1.6),ease(t/.8)),(0,.6,1.58),27,t,.009+.05*math.exp(-abs(t-.1)*8)+.03*math.exp(-abs(t-1.36)*8))
    return u
# ================================================================ PLOT TWIST
def i_hist():
    M=D.map();k_=nat('ksp',tuple(M.P(16.0,40.6,M.top)),0,'grin',.88);q=emp((0,.02,.70),k_.head);q.scale=(1.3,)*3;crown(q);a=ita(M.P(11.4,43.9,M.top),0,'open',.66);b=esp(M.P(-1.1,41.6,M.top),0,'open',.66);ce=nat('cen',tuple(M.P(-4.4,39.6,M.top)),0,'grin',.95);H_=ce.head;gd=mat('bra_',(.85,.52,.12),.25,.85);sph((0,.04,.50),(.42,.40,.34),gd,H_);[box((d*.34,-.12,.24),(.07,.26,.34),gd,H_,bev=.03) for d in(-1,1)];[box((0,.06+.34*sin(z),.60+.34*cos(z)),(.09,.10,.22),JM('r',REDC),H_,bev=.02,rot=(-z,0,0)) for z in[-1.2+.24*i for i in range(12)]];box((0,-.23,.80),(.40,.10,.42),gd,ce.body,bev=.05);[lean(c) for c in(k_,a,b,ce)]
    PF=[(pawn('r',(0,0,-9),.55),M.P(lo,la,M.top),.9+.09*i) for i,(lo,la) in enumerate(((14.3,41.0),(15.4,41.5),(16.4,39.2),(16.3,38.4),(14.2,37.5),(13.2,37.8),(15.0,37.3)))];PR=[(pawn('y',(0,0,-9),.55),M.P(lo,la,M.top),5.3+.08*i) for i,(lo,la) in enumerate(((-6.4,42.4),(-6.2,39.0),(-1.6,39.3),(-2.4,38.0),(-5.4,37.3),(-7.6,42.7),(-4.6,42.4),(.6,41.5)))]
    H=hud(('PLOT TWIST...',.33,WE(2.),.08,1.14),('SPAIN RULED HERE!',.27,EST(),1.22,3.36),('200 YEARS',.44,Y_(2.4),3.44,4.40),('BEFORE THAT?',.36,WE(2.),4.62,5.36),('ROME RULED SPAIN!',.265,RG(),5.44,6.72),('600 YEARS!!',.42,Y_(2.5),6.78,99));v0=(M.P(13.4,42.0,.3),7.0,.74,.12);v1=(M.P(14.9,40.8,.72),4.9,.56,.10);v2=(M.P(-3.4,40.2,.72),5.3,.56,-.10)
    def u(p,t):
        for c,d in((k_,1.2),(ce,5.42)): z=sm(d-.2,d,t);c.root.location.z=mix(5.,M.top,z**2)+.08*abs(sin(t*8))*(t>d+.1);hid(c.root,t<d-.22);yes(c) if t>d else c.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2);c.idle(1.);c.mouth('open' if t%.5<.25 else 'grin')
        for o,v,d in PF+PR: o.location=v;o.scale=(.55*pops(t,d+.35,9),)*3
        for c,x in((a,.7),(b,.8)): c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(x if c is a else -x,0));c.idle(1.);c.mouth('open')
        titles(H,t);z=sm(.9,1.5,t);v=tuple(x.lerp(y,z) if isinstance(x,Vector) else mix(x,y,z) for x,y in zip(v0,v1));v=fly(v,v2,(t-4.75)/.5,3.) if t>4.75 else v;look(*v,t=t,amt=.007+.06*math.exp(-abs(t-1.22)*8)+.06*math.exp(-abs(t-5.44)*8))
    return u
def j_side():
    """quiet: both stand side by side with blue helmets at sunset"""
    W_((.62,.34,.24),.8,(.95,.62,.36));clouds(16,9,6,(.95,.66,.50));box((0,8,-.06),(50,30,.1),mat('dsg_',(.30,.20,.11),.95,noise=8),None,bev=0);sph((0,24,2.2),(2.4,)*3,mat('sun_s',(1,.62,.26),.5,emit=3.),None);[sph((x,15,-.5),(4.2,2,z),mat('hls',(.20,.11,.09),.95),None) for x,z in((-6,2.1),(5,2.6),(0,1.4))];a=nat('ita',(-.42,.8,0),.10,'flat',.96);b=nat('spn',(.42,.8,0),-.10,'flat',.96);bl=mat('unb',(.10,.36,.78),.5);[(sph((0,.05,.62),(.42,.41,.27),bl,c.head),tor((0,.05,.60),.42,.03,bl,c.head),hairm(c.head,bl)) for c in(a,b)];light((-2.4,-2.6,3.0),(0,.7,1.2),300,.8,(1,.80,.60));light((0,3.4,3.2),(0,.7,1.4),320,.6,(1,.55,.25));H=hud(('TODAY: SIDE BY SIDE',.215,WE(1.7),.75,3.3),('NOBODY NEEDS THIS WAR',.185,Y_(1.8),3.45,99),y=.92)
    def u(p,t):
        k=sm(2.0,2.6,t)
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(mix(.25,1.45,k),mix(.06,.50,k)),('la' if d>0 else 'ra'):(.25,.06)},le=.2,re=.2,brow=.2,look=(d*.6*k,0));c.idle(1.);c.mouth('flat' if t<2.4 else 'smirk')
        titles(H,t);camh(mix((-.5,-2.5,1.1),(.2,-2.8,1.45),ease(p)),(0,.7,1.48),27,t,.003)
    return u
def m_end(): return D.end(.58,1.32,2.20,2.74)
CUTS=[(0,a_divers,'cut'),(4.12,a_movie,'cut'),(6.03,b_vs,'whip'),(8.20,b_who,'cut'),(9.45,b_pals,'cut'),(13.02,c_sold,'whip'),(19.25,d_tank,'whip'),(25.25,e_sea,'whip'),(29.36,e_nah,'cut'),(32.98,g_plan,'whip'),(41.20,h_call,'whip'),(45.36,h_gran,'cut'),(48.72,i_hist,'whip'),(56.96,j_side,'black'),(61.58,m_end,'whip')]
END=65.05
