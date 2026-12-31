"""Germany vs. Japan as a friendly debate: soldiers, budget, submarines, punctual and late trains, partners. No symbols of the past; the line about the world war is quiet and shows only flowers."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('kit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit.py'));K=importlib.util.module_from_spec(_s);_s.loader.exec_module(K)
globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
_c=_load('chn_jpn','chn_jpn/scenes.py');deep_=_c.deep_;Bub_=_c.Bub_
_g=_load('ger_fra','ger_fra/scenes.py');trn=_g.trn;track=_g.track;pretz=_g.pretz
gm=_load('geomap','geomap.py');gm.bind(globals());Map=gm.Map;hud=gm.hud;num=gm.num;look=gm.look;fly=gm.fly;sun=gm.sun;lean=gm.lean
HOT_=dict(Germany=('de',{}),Japan=('jp',dict(main=4,disc=(138.2,36.3,1.75))))
EUR=(-14,40,33,68);ASI=(112,156,20,56);ALL=(-14,156,18,70)
ALPS=((7.2,45.9,.26),(8.4,46.3,.30),(9.8,46.5,.27),(11.2,46.7,.30),(12.6,46.9,.25))
def GE(M,z=None): return M.P(10.4,51.1,M.top if z is None else z)
def JA(M,z=None): return M.P(138.0,37.0,M.top if z is None else z)
def rails():
    L=track(0);[setattr(q.location,'y',-1.5+.45*i) for i,q in enumerate(L)];box((0,20,-.08),(60,60,.1),mat('bal',(.16,.15,.14),.95,noise=14),None,bev=0)
def clock(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;cyl((0,0,0),.42,.10,mat('clr',(.05,.05,.06),.4),e,(pi/2,0,0),bev=.02);cyl((0,-.03,0),.37,.10,WHT(),e,(pi/2,0,0));[box((.31*sin(i*pi/6),-.085,.31*cos(i*pi/6)),(.02,.01,.06),BLK(),e,bev=0,rot=(0,i*pi/6,0)) for i in range(12)];h=[]
    for l,w,m in((.19,.030,BLK()),(.28,.020,BLK()),(.30,.010,RED())): q=emp((0,-.095,0),e);box((0,0,l/2),(w,.01,l),m,q,bev=0);h.append(q)
    return e,h
# ================================================================ HOOK
def a_lock():
    room((.05,.08,.15));g=ger((-.66,.95,0),.3,'flat',.94);j=jpn((.66,.95,0),-.3,'flat',.94);cb=emp((0,.25,0));w=mat('crt',(.34,.20,.08),.9,noise=16);box((0,0,.40),(.92,.62,.76),w,cb,bev=.03);[box((x,-.32,.40),(.07,.02,.76),mat('crd',(.20,.11,.04),.9),cb,bev=0) for x in(-.40,.40)];text('ARMY',(0,-.335,.52),.20,WE(1.5),cb,ext=.004);ch=STEEL()
    for d in(-1,1): [tor((d*.045*i*2,-.36,.28+.028*i*2*(1 if d>0 else 1)*.0+.03*abs(i)),.040,.012,ch,cb,(pi/2 if i%2 else 0,0,pi/2 if i%2 else 0)) for i in range(1,6)]
    lk=emp((0,-.40,.22),cb);box((0,0,0),(.24,.09,.20),Y_(.25),lk,bev=.03);tor((0,0,.12),.08,.022,ch,lk,(pi/2,0,0));sph((0,-.05,.01),(.025,.01,.035),BLK(),lk,seg=10);key3((0,.6,1.3),1.15);T=TT(('80 YEARS AGO...',.225,WE(1.9),.08,1.50),('NOT ALLOWED!',.29,RG(),1.56,99),z=2.90)
    def u(p,t):
        o=t>1.55
        for i,(c,d) in enumerate(((g,1),(j,-1))): k=.5+.5*sin(t*12+i*pi);(c.pose(la=(1.35,-.15*d),ra=(1.35,-.15*d),le=.3+.4*k,re=.3+.4*k,brow=-.6,lid=.2,lean=.25,look=(d*.5,-.7)) if not o else c.pose(la=(.35,.1),ra=(.35,.1),le=.2,re=.2,brow=.9,look=(d*.4,-.7),head=(.22,0,0)));c.idle(1.);c.mouth('flat')
        cb.rotation_euler=(0,.03*sin(t*24)*(not o),.03*sin(t*19)*(not o));lk.rotation_euler=(0,.35*sin(t*22)*(not o)+.25*math.exp(-max(0,t-2.8)*4)*sin(t*30)*(t>2.8),0);titles(T,t);camh(mix(mix((-.5,-1.3,.6),(0,-2.7,1.65),ease(t/1.4)),(0,-1.9,1.35),sm(2.5,3.1,t)),mix((0,.3,.55),(0,.7,mix(1.62,1.45,sm(2.5,3.1,t))),ease(t/1.4)),27,t,.009+.05*math.exp(-abs(t-1.6)*8))
    return u
def a_beast():
    W_((.10,.02,.05),.9,(.60,.16,.06));floor((.10,.05,.05),.4);T1=tanks(mat('tg1',(.06,.07,.07),.6),6,3,-.95,2.0,.24,.55,.9);T2=tanks(mat('tg2',(.35,.30,.22),.6),6,3,.95,2.0,.24,.55,.9,3);g=ger((-.50,.5,0),.2,'grin',.96);j=jpn((.50,.5,0),-.2,'grin',.96);sg=[shades(c.head,True) for c in(g,j)];au_=[]
    for c,m in((g,mat('ag1',(1,.62,.05),.5,alpha=.30,emit=1.2)),(j,mat('ag2',(1,.12,.16),.5,alpha=.30,emit=1.2))):
        for i in range(9): e=emp((0,.18,0),c.root);cyl((.52*cos(i*.7),.25*sin(i*.7),.45),.17,.9,m,e,v=12,r2=.004);au_.append((e,i))
    J=[jet(None,.34) for _ in range(4)];light((-2,-2.6,3.4),(0,.6,1.2),420,.5,WARM);light((2.4,-2,2.2),(0,.6,1.2),260,.5,(.6,.7,1));light((0,3.4,1.6),(0,.5,1.4),500,.6,(1,.35,.10));T=TT(('NOW?!',.42,WE(2.),.10,1.28),('BEAST MODE!!',.31,Y_(2.5),1.34,99),z=2.96)
    def u(p,t):
        o=t>1.3
        for i,(c,d) in enumerate(((g,1),(j,-1))): c.pose(la=(.35,1.35) if o else (.5,.3),ra=(.35,1.35) if o else (.5,.3),le=2.1+.15*sin(t*18) if o else .6,re=2.1+.15*sin(t*18) if o else .6,brow=-.8);c.idle(1.);c.root.scale=((1+.10*sm(1.28,1.5,t))*c0[i],)*3
        [setattr(s_,'scale',(1 if o else .001,)*3) for s_ in sg];[setattr(e,'scale',(1,1,(.7+.6*abs(sin(t*9+i*1.9)))*(sm(1.25,1.45,t)+.001))) for e,i in au_]
        for i,q in enumerate(J): q.location=((-.9,.9,-1.7,1.7)[i],mix(9,1.8,min(1,t/2.1))+.6*i,3.0+.25*(i%2));q.rotation_euler=(0,.2*sin(t*3+i),0)
        titles(T,t);camh(mix((-.8,-1.9,.35),(0,-2.9,1.35),ease(t/1.3)),(0,.6,mix(1.3,1.62,ease(t/1.3))),28,t,.014+.07*math.exp(-abs(t-1.38)*8))
    c0=[g.root.scale[0],j.root.scale[0]];return u
def panels(ka=1.32):
    """both countries as standing flag panels"""
    A=[]
    for n,x,w in(('Germany',-.66,1.02),('Japan',.66,1.16)):
        R=gm.data()[n];kx=cos(math.radians(51 if x<0 else 37));k,o=HOT_[n];Q=[[(a*kx,b) for a,b in r] for r in R if max(q[1] for q in r)>30];X=[q[0] for r in Q for q in r];Y=[q[1] for r in Q for q in r];x0,x1,y0,y1=min(X),max(X),min(Y),max(Y);f=min(w/(x1-x0),1.24/(y1-y0));cx,cy=(x0+x1)/2,(y0+y1)/2;Q=[[((a-cx)*f,(b-cy)*f) for a,b in r] for r in Q];a={}
        if 'disc' in o: lo,la,rd=o['disc'];a=dict(c=((lo*kx-x0)/(x1-x0),(la-y0)/(y1-y0)),r=rd*1.15/(y1-y0))
        e=emp((x,1.35,2.74));e.rotation_euler=(pi/2,0,0);gm._poly(Q,-.05,.05,gm._fmat(k,((x0-cx)*f,(x1-cx)*f,(y0-cy)*f,(y1-cy)*f),.55,**a),e,mat('gwl',(1,1,1),.5,emit=1.6),.010);A.append(e)
    return A
def b_vs():
    M=N=Map(ALL,HOT_);sun();M.peaks(ALPS+((138.2,35.5,.38),));g=ger(GE(M)+Vector((0,-.55,0)),0,'grin',.92);j=jpn(N.P(139.2,35.9,N.top),0,'grin',.92);[lean(c) for c in(g,j)];H=hud(('GERMANY',.40,DEY(),.09,.70),('JAPAN',.46,JPT(),.75,99));A=(GE(M,.55),4.9,.66,-.25);B=(N.P(138.5,37.6,.55),5.9,.66,.2)
    def u(p,t):
        for i,(c,d) in enumerate(((g,1),(j,-1))): fists(c,t,i,d);c.idle(1.);c.mouth('open' if (t<.7)==(i==0) and t<2.2 else 'smirk')
        titles(H,t)
        if t<.60: look(*(A[0],mix(7.4,5.5,ease(t/.5)),A[2],A[3]),t=t,amt=.010)
        else: v=fly((A[0],5.5,A[2],A[3]),B,(t-.52)/.42,5.);look(*(v[0],v[1]+.5-.5*sm(1.1,2.2,t),v[2],v[3]),t=t,amt=.010)
    return u
def b_pals():
    room((.10,.07,.20));g=ger((-.52,.7,0),.3,'grin',.95);j=jpn((.52,.7,0),-.3,'grin',.95);a=sushi(None,.34);b=pretz(None,.42);key3((0,.7,1.4),1.2);T=TT(('JUST A SCENARIO',.20,WE(1.9),.05,.95),("THEY'RE FRIENDS",.205,Y_(2.3),1.0,1.95),('BUT IT GETS CLOSE!',.18,RG(),2.05,99),z=2.94)
    def u(p,t):
        k=sm(.75,1.25,t);o=t>2.0
        g.pose(la=(.4,.1),ra=(1.30,-.1) if not o else (1.4,.2),le=.4 if not o else 1.4,re=.25 if not o else 1.4,brow=.3 if not o else -.8,look=(.7,0));j.pose(ra=(.4,.1),la=(1.30,-.1) if not o else (1.4,.2),re=.4 if not o else 1.4,le=.25 if not o else 1.4,brow=.3 if not o else -.8,look=(-.7,0));[(c.idle(1.),c.mouth('grin' if not o else 'smirk')) for c in(g,j)]
        a.location=(mix(.24,-.30,k),.02,1.02+.45*sin(pi*k));b.location=(mix(-.24,.30,k),.02,1.10+.75*sin(pi*k));b.rotation_euler=(0,2*pi*k,0);a.rotation_euler=(2*pi*k,0,0);[hid(q,o) for q in(a,b)]
        titles(T,t);camh(mix(mix((-1.2,-1.8,1.2),(0,-2.7,1.6),ease(t/1.3)),(0,-1.85,1.65),sm(1.95,2.3,t)),(0,.6,1.70),27,t,.007+.05*math.exp(-abs(t-2.1)*8))
    return u
# ================================================================ ROUNDS
def crowd(M,n,k,col,avoid,s):
    G_=M.grid(n,.36,avoid,.42);random.Random(3).shuffle(G_);G_=G_[:k];return [(pawn(col,q,s),i) for i,q in enumerate(sorted(G_,key=lambda q:q[1]))]
def c_sold():
    M=Map(ALL,HOT_);sun();M.peaks(ALPS+((138.2,35.5,.38),));gp=GE(M)+Vector((.0,-1.05,0));jp=M.P(140.0,36.3,M.top);g=ger(gp,0,'smirk',.72);j=jpn(jp,0,'smirk',.72);[lean(c) for c in(g,j)];PJ=crowd(M,'Japan',22,'r',(jp,),.62);PG=crowd(M,'Germany',18,'g',(gp,),.62)
    H=hud(('ROUND 1',.42,Y_(2.3),.05,1.05),('JAPAN',.42,JPT(),1.10,3.20),('GERMANY',.38,DEY(),3.27,4.86),('1 : 0 JAPAN!',.36,Y_(2.4),4.92,99));na=num(tuple(M.P(139.0,32.6,.42)),['40,000','90,000','150,000','190,000','220,000'],.62,WE(1.9),1.95,end=4.8);nb=num(tuple(M.P(10.2,46.0,.62)),['30,000','80,000','130,000','160,000','185,000'],.50,WE(1.9),4.0);VJ=(M.P(138.6,36.6,.3),6.3,.74,-.10);VG=(M.P(10.4,49.9,.3),4.9,.70,.12)
    def u(p,t):
        for i,(L,d) in enumerate(((PJ,.85),(PG,3.30))): [setattr(o,'scale',(.62*pops(t,d+.045*q,9)*(1+.12*max(0,sin(t*9+q))),)*3) for o,q in L]
        (yes(j) if 1.9<t<3.1 or t>4.9 else cross_(j));(yes(g) if 4.<t<4.85 else cross_(g));[c.idle(1.) for c in(g,j)];g.mouth('flat' if t>4.8 else 'smirk');j.mouth('open' if t>4.9 else 'smirk');titles(H,t);na(t);nb(t)
        if t<3.05: v=(VJ[0],mix(9.5,VJ[1],ease(t/1.1)),VJ[2],mix(-.5,VJ[3],ease(t/1.6)))
        elif t<4.75: v=fly(VJ,VG,(t-3.05)/.42,8.)
        else: v=fly(VG,(jp+Vector((0,0,.7)),3.6,.50,.12),(t-4.75)/.42,8.)
        look(*v,t=t,amt=.008)
    return u
def d_money():
    M=Map(ALL,HOT_);sun();M.peaks(ALPS);cm=mat('coi',(1,.66,.12),.25,.6);cn=mat('coj',(.80,.45,.06),.3,.6);A=[];gp=M.P(10.2,48.9,M.top);jp=M.P(140.0,36.3,M.top);g=ger(gp,0,'grin',.72);j=jpn(jp,0,'smirk',.72);sg=shades(g.head,True);[lean(c) for c in(g,j)]
    for (lo,la,sp),n,d0,dd in(((138.5,37.0,.30),18,.10,.03),((9.9,51.6,.40),66,1.75,.013)):
        for i in range(n): c_=i%3 if n<30 else i%6;q=emp(M.P(lo,la,M.top+.045+.09*(i//(3 if n<30 else 6)))+Vector(((c_%3-1)*.36 if n>30 else (-.62-.02*c_ if c_<1 else -.28+.0*c_ if c_<2 else -.45),(c_//3)*.36 if n>30 else (.30 if c_==2 else 0),0)));cyl((0,0,0),.165,.085,cm if (i//6)%2 else cn,q,v=22,bev=.008);A.append((q,d0+dd*i))
    N=[box((0,0,-9),(.22,.01,.11),mat('bll',(.20,.55,.22),.7),None,bev=0) for _ in range(26)];H=hud(('ROUND 2: MONEY',.27,Y_(2.3),.05,1.40),('GERMANY',.38,DEY(),1.48,2.55),('ALMOST DOUBLE!',.265,Y_(2.4),2.60,3.36),('RICH KID ENERGY',.25,Y_(2.4),3.42,4.70),('1 : 1',.62,WE(2.),4.78,99));na=num(tuple(M.P(139.0,32.6,.42)),['$20 BN','$45 BN','$62 BN'],.62,WE(1.9),.55);nb=lambda t:titles(HB,t);HB=hud(*[(q,.40,WE(1.9),2.45+.045*i,2.45+.045*(i+1) if i<4 else 3.36,.58) for i,q in enumerate(('$40 BN','$62 BN','$80 BN','$100 BN','$114 BN'))]);VJ=(M.P(138.4,36.6,.3),5.8,.72,-.1);VG=(M.P(10.4,50.2,.4),5.2,.62,.15)
    def u(p,t):
        [setattr(q,'scale',(pops(t,d,12),)*3) for q,d in A];o=t>3.38;sg.scale=(1 if o else .001,)*3;(g.pose(la=(1.5,.25+.2*sin(t*14)),ra=(1.5,.25-.2*sin(t*14)),le=.7+.4*sin(t*16),re=.7-.4*sin(t*16),brow=-.2) if o else (yes(g) if t>2.4 else cross_(g)));g.idle(1.);cross_(j);j.idle(1.)
        for i,q in enumerate(N): z=(t*.8+i/26)%1;q.location=gp+Vector((-.9+1.8*((i*.377)%1)+.1*sin(t*5+i),-.6+1.2*((i*.61)%1),2.4*(1-z))) if o else (0,0,-9);q.rotation_euler=(t*4+i,t*3+i*2,i)
        titles(H,t);na(t);nb(t)
        if t<1.30: v=(VJ[0],mix(7.5,VJ[1],ease(t/.9)),VJ[2],VJ[3])
        else: v=fly(VJ,VG,(t-1.30)/.45,8.);k=sm(3.3,3.6,t);w=sm(4.62,4.85,t);T_=gp+Vector((0,0,.80));v=(Vector(v[0]).lerp(T_,k).lerp(Vector(VG[0]),w),mix(mix(v[1],2.9,k),5.4,w),mix(mix(v[2],.34,k),.75,w),v[3]-.25*k)
        look(*v,t=t,amt=.008)
    return u
def e_sea():
    mat('sbm',(.36,.40,.46),.38)
    M=Map(ALL,HOT_);sun();M.peaks(((138.2,35.5,.38),));A=[];B=[];gp=M.P(9.8,52.6,M.top);jp=M.P(139.6,36.4,M.top);g=ger(gp,0,'smirk',.66);j=jpn(jp,0,'smirk',.66);[lean(c) for c in(g,j)]
    for i in range(6): A.append((submarine(None,.105),M.P(3.6+1.55*(i%3),54.6+1.35*(i//3)),1.55+.13*i))
    for i in range(23): x=i%6;y=i//6;B.append((submarine(None,.105),M.P(136.6+1.45*x+.7*(y%2),34.0-1.45*y-(.6 if x<2 else 0)),3.42+.028*i))
    H=hud(('ROUND 3: THE SEA',.25,Y_(2.3),.05,1.48),('GERMANY',.38,DEY(),1.54,3.30),('JAPAN',.42,JPT(),3.40,99));na=num(tuple(M.P(5.4,58.3,.35)),['1','2','3','4','5','6'],1.0,WE(1.9),2.05,.07);nb=num(tuple(M.P(145.6,37.2,.35)),['3','7','11','16','20','23'],1.05,WE(1.9),3.95,.05);VG=(M.P(7.2,54.6,.2),5.6,.80,-.10);VJ=(M.P(140.3,34.0,.2),6.6,.80,.10)
    def u(p,t):
        for L in(A,B):
            for i,(e,q,d) in enumerate(L): k=ease((t-d)/.40);e.location=q+Vector((0,0,-.30+.34*k+.012*sin(t*3+i)));e.rotation_euler=(.25*(1-k),0,-.5+.05*sin(t*2+i))
        (yes(g) if 2.3<t<3.2 else cross_(g));(yes(j) if t>3.9 else cross_(j));[c.idle(1.) for c in(g,j)];titles(H,t);na(t);nb(t)
        v=fly((VG[0],mix(9.,VG[1],ease(t/1.6)),VG[2],VG[3]),VJ,(t-3.02)/.42,8.);look(*v,t=t,amt=.008)
    return u
def e_boo():
    deep_();A=submarine(None,.46);Bq=submarine(None,.46);g=ger((0,-.85,.33),0,'flat',1.25);j=jpn((0,-.85,.33),0,'grin',1.25);g.root.parent=A;j.root.parent=Bq;bb=Bub_(26,1,1.9,.8,3.6);light((0,-2.4,2.2),(0,1,1.2),330,.6,(.8,.93,1));mk=mat('nmk',(.03,.03,.05),.8);nm=emp((0,0,0),j.head);sph((0,-.02,.07),(.40,.385,.20),mk,nm);D=sweat(g);T=TT(('SO QUIET...',.17,WE(1.6),.05,.90),x=-.42,z=2.16)+TT(('BOO!!',.62,RG(),.96,1.52),('NINJA LEVEL!',.30,Y_(2.4),1.58,99),z=2.66)
    def u(p,t):
        bb(t);o=t>.94;k=sm(.90,1.05,t);n=t>1.55;A.location=(-.62-.25*k,1.15,.80+.03*sin(t*3)+.10*math.exp(-max(0,t-.95)*4)*o*abs(sin(t*20)));A.rotation_euler=(0,0,pi/2);g.root.rotation_euler=(0,0,-pi/2+.25);Bq.location=(mix(2.3,.66,k),.75,mix(.2,.62,k)+.03*sin(t*3+1));Bq.rotation_euler=(0,0,-pi/2);j.root.rotation_euler=(0,0,pi/2-.25);hid(nm,not n)
        (g.pose(la=(.4,.1),ra=(2.2,-.2),le=.4,re=1.2,brow=.2,look=(.8*sin(t*5),0)) if not o else g.pose(la=(2.7,.5),ra=(2.7,.5),le=.1,re=.1,brow=.9,look=(.8,0)));g.idle(1.);g.mouth('flat' if not o else 'open');drip(D,t if o else -9);(j.pose(la=(1.7,.7),ra=(1.7,.7),le=.5,re=.5,brow=-.4,look=(-.6,0)) if not n else cross_(j));j.idle(1.);j.mouth('open' if not n else 'grin');titles(T,t);camh(mix((-.5,-1.9,1.2),(0,-2.7,1.4),sm(.85,1.05,t)),mix((-.45,1.,1.25),(0,1.,1.45),sm(.85,1.05,t)),28,t,.006+.10*math.exp(-abs(t-1.0)*8))
    return u
# ================================================================ STRATEGY
def g_fly():
    """the real distance, flown over the map"""
    M=Map(ALL,HOT_);sun();r=random.Random(4);M.peaks(ALPS+tuple((r.uniform(74,100),r.uniform(28,36),r.uniform(.35,.75)) for _ in range(26))+tuple((r.uniform(84,112),r.uniform(46,52),r.uniform(.25,.45)) for _ in range(14))+tuple((59+r.uniform(-1,1),52+2*i,.30) for i in range(6)));A=M.P(10.4,51.1);B=M.P(138.6,36.6);jt=jet(None,.42);g=ger((0,.10,.16),0,'flat',.95);g.root.parent=jt;D=sweat(g);j=jpn(M.P(139.6,36.2,M.top),0,'smirk',.80);ck,h=clock((0,0,0),.85);dm=mat('dsh',(1,.8,.1),.5,emit=1.6);n=58;f=lambda k:A.lerp(B,k)+Vector((0,3.2*sin(pi*k),0));DS=[]
    for i in range(1,n): q=f(i/n);w=f((i+.4)/n)-q;DS.append((box((q[0],q[1],.09),(.34,.09,.03),dm,None,bev=0,rot=(0,0,math.atan2(w[1],w[0]))),i/n))
    km=[('%s KM'%format(1000*i,','),.40,WE(2.),1.50+.21*(i-1),1.50+.21*i if i<9 else 3.44) for i in range(1,10)];H=hud(('THE STRATEGY',.31,Y_(2.3),.10,1.42),*km,('GOOD TIMING!',.32,RG(),3.52,99))
    def u(p,t):
        k=sm(1.25,3.40,t) if 0 else min(1,max(0,(t-1.30)/2.10))**1.25;e=t>3.45;q=f(min(.965,k));w=f(min(1,k+.02))-f(max(0,k-.02));jt.location=q+Vector((0,0,mix(.42,1.25,min(1,k*9))-(.0 if not e else .0)));jt.rotation_euler=(-.10,.12*sin(t*6),math.atan2(w[1],w[0])+pi/2);g.root.rotation_euler=(0,0,-1.05)
        (g.pose(la=(1.5,.3),ra=(1.5,.3),le=.2,re=.2,brow=.8 if t>1.4 else -.4));g.idle(1.);g.mouth('smirk' if t<1.3 else 'open');drip(D,t if t>1.4 else -9);[setattr(o,'scale',(1,1,1) if 0 else tuple(c*(1 if k>=x or t<1.25 and False else .001) for c in(1,1,1))) for o,x in()]
        for o,x in DS: hid(o,x>k)
        j.pose(la=(.4,.1),ra=(1.5,.5),le=.4,re=1.5,brow=-.5 if e else .1,look=(.5,.2));j.idle(1.);ck.location=M.P(143.6,34.6,.95);ck.rotation_euler=(-.55,0,0);ck.scale=(.95*pops(t,3.42),)*3;[setattr(x.rotation_euler,'y',t*w_) for x,w_ in zip(h,(1.,6.,20.))];titles(H,t)
        T_=q+Vector((0,0,.9));a=(T_,mix(2.7,3.3,ease(t/1.2)),mix(.45,.62,ease(t/1.2)),mix(.5,.1,ease(t/1.2)));m_=sm(1.3,1.8,t)*(1-sm(3.0,3.4,t));v=(T_,a[1]+4.2*m_,a[2]+.20*m_,a[3]);z=sm(3.05,3.5,t);v=(Vector(v[0]).lerp(M.P(140.6,36.0,.75),z),mix(v[1],4.6,z),mix(v[2],.62,z),v[3]);look(*v,t=t,amt=.007)
    return u
def station(c1,sg_):
    W_((.42,.55,.72),1.,(.92,.88,.82));clouds(22,9,6,(.95,.95,.94));rails();pf=mat('pfm',(.42,.42,.43),.9,noise=10);[box((d*1.75,6,.22),(2.1,20,.55),pf,None,bev=.03) for d in(-1,1)];[box((d*.78,6,.502),(.10,20,.012),Y_(.4),None,bev=0) for d in(-1,1)];[box((d*2.0,6,2.75),(1.7,14,.10),c1,None,bev=.02) for d in(-1,1)];[cyl((d*1.85,1.6+2.4*i,1.6),.06,2.3,STEEL()) for d in(-1,1) for i in range(4)];light((-3,-4,5),(0,1,1),520,.8,(1,.94,.84));light((3,-3,3),(0,1,1),220,.8,(.7,.82,1))
def g_jap():
    station(mat('rf1',(.70,.08,.10),.6),'');e=trn(None,.82,(.86,.88,.92),(.05,.20,.60));j=jpn((-.62,-.05,.50),.25,'flat',.84);ck,h=clock((.88,.9,2.15),.62);D=sweat(j);T=TT(('IN JAPAN...',.29,NV2(),.05,.98),('20 SEC EARLY!',.265,RDK(),1.10,2.72),('"SO SORRY!!"',.29,NV2(),2.80,99),z=2.98)
    def u(p,t):
        y=2.0+.0*t if t<.70 else 2.0-11*max(0,t-.70)**1.5;e.location=(.22,y,.03);hid(e,y<-9);b=sm(2.45,2.75,t);q=.5+.5*sin((t-2.7)*11);j.pose(la=(2.4,.3) if t<2.3 and t>.75 else (.2,.05),ra=(2.4,.3) if t<2.3 and t>.75 else (.2,.05),le=.4,re=.4,brow=.9 if t>.75 else .1,lean=(.30+.32*q)*b,look=(.8,0) if t<2.3 else (0,-.3));j.idle(1.);j.mouth('flat' if t<.75 or t>2.4 else 'open');drip(D,t if t>.8 else -9);[setattr(x.rotation_euler,'y',a) for x,a in zip(h,(1.2,-.08,-2*pi/3+t*.105))];titles(T,t);camh(mix(mix((.45,-2.4,1.2),(.05,-2.9,1.7),ease(t/1.2)),(-.1,-2.9,1.6),sm(2.3,2.7,t)),mix((0,.9,1.6),(-.05,.6,1.80),ease(t/1.2)),28,t,.008+.05*math.exp(-abs(t-1.0)*5))
    return u
def g_ger():
    station(mat('rf2',(.12,.15,.17),.6),'');g=ger((-.56,-.05,.50),.15,'flat',.84);P=[pawn('y',(-1.25+.26*(i%3),.75+.36*(i//3),.50),.62) for i in range(9)];w=mat('brdw',(.86,.86,.88),.95,noise=18);bd=emp((0,-.27,.10),g.head);lathe([(.01,-1.0),(.07,-.72),(.15,-.35),(.20,-.05),(.16,.06),(.02,.08)],w,bd,20);B=emp((.52,.55,2.02));box((0,0,0),(1.10,.10,.62),mat('dsp',(.01,.02,.10),.4),B,bev=.03);X=[(text(s_,(0,-.062,-.05),h,m,B,ext=.004),a,b) for s_,h,m,a,b in(('ON TIME',.17,WE(1.8),.0,.86),('+30 MIN',.18,Y_(2.4),.90,1.62),('+90 MIN',.18,Y_(2.4),1.66,2.38),('LATE!!',.23,RG(),2.42,3.76),('NEXT WEEK',.15,RG(),3.82,99))];tw=[emp((0,0,0)) for _ in range(1)];bl=mat('tmb',(.45,.32,.14),.95);r=random.Random(2)
    for _ in range(16): a=r.uniform(0,pi);b=r.uniform(0,pi);tor((0,0,0),.16+.03*r.random(),.008,bl,tw[0],(a,b,0))
    T=TT(('IN GERMANY...',.255,BLK(),.05,.84),('ALMOST HALF ARE LATE',.165,RDK(),.90,2.72),("BRO'S ARMY...",.25,BLK(),2.78,3.76),('...NEXT WEEK!!',.245,RDK(),3.82,99),z=2.98)
    def u(p,t):
        k=sm(.95,3.6,t);bd.scale=(max(.001,min(1,k*3)),)*2+(max(.001,k*1.05),);(g.pose(la=(.4,.1),ra=(1.45,-.45),le=.4,re=1.7,brow=-.2,look=(-.2,-.8)) if t<2.4 else (cross_(g,brow=-.7,lid=.35) if t<3.78 else g.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.8)));g.idle(1.);g.mouth('smirk' if t<.9 else ('flat' if t<3.78 else 'open'));[setattr(o,'scale',(pops(t,a+.01) if a<=t<b else .001,)*3) for o,a,b in X];tw[0].location=(1.5-.95*max(0,t-1.0),1.6,.24+.12*abs(sin(t*6)));tw[0].rotation_euler=(0,-t*6,0);[setattr(o.rotation_euler,'y',.25*sm(3.75,3.9,t)*(1 if i%2 else -1)) for i,o in enumerate(P)]
        titles(T,t);camh(mix(mix((-1.0,-2.0,1.3),(0,-2.9,1.75),ease(t/1.2)),(0,-2.45,1.8),sm(3.7,3.9,t)),(-.02,.6,1.82),28,t,.007+.05*math.exp(-abs(t-3.88)*8))
    return u
# ================================================================ PARTNERS
NATO_=('France','United Kingdom','Italy','Spain','Portugal','Belgium','Netherlands','Luxembourg','Denmark','Norway','Sweden','Finland','Estonia','Latvia','Lithuania','Poland','Czechia','Slovakia','Hungary','Slovenia','Croatia','Albania','North Macedonia','Montenegro','Greece','Bulgaria','Romania','Turkey','Iceland')
def h_call():
    M=Map(ALL,HOT_,skip=NATO_);sun();nb=mat('nto',(.03,.16,.62),.55,emit=.10);wl=mat('gwl',(1,1,1),.5,emit=1.6);gl_=mat('glnd',(.15,.23,.085),.95,noise=4);S_=[]
    for i,n in enumerate(sorted(NATO_,key=lambda n:abs(gm.data()[n][0][0][0]-10.4)+abs(gm.data()[n][0][0][1]-51))): R=[M._r(r) for r in gm.data()[n] if max(p[1] for p in r)>33 and max(p[0] for p in r)>-26 and min(p[1] for p in r)<72];gm._poly(R,-.06,.05,gl_);S_.append((gm._poly(R,-.06,.13,nb,None,wl,.014),1.62+.034*i))
    gp=GE(M)+Vector((0,-.45,0));jp=M.P(138.2,36.0,M.top);g=ger(gp,0,'open',.92);j=jpn(jp,0,'open',.86);[handset(c) for c in(g,j)];[lean(c,-.22) for c in(g,j)];a=am(tuple(M.P(142.6,38.6,M.top)),0,'grin',.86);H=hud(('THE PARTNERS!',.29,Y_(2.3),.10,.82),('GERMANY CALLS...',.25,DEY(),.90,1.66),('NATO!',.52,WE(2.),1.70,2.14),('31 FRIENDS!',.36,Y_(2.4),2.18,3.06),('JAPAN CALLS...',.27,JPT(),3.13,3.96),('AMERICA!',.42,WE(2.),4.02,99));VG=(gp+Vector((0,0,.72)),4.1,.52,-.15);VJ=(M.P(140.0,37.0,.75),4.6,.62,.1)
    def u(p,t):
        for e,d in S_: k=pops(t,d,6);e.location.z=-.30+.30*min(1.15,k);hid(e,t<d)
        for i,(c,on) in enumerate(((g,.85<t<3.),(j,t>3.1))): c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(0,0));c.idle(1.);c.mouth('open' if on and sin(t*15)>0 else 'grin')
        z=sm(3.88,4.06,t);a.root.location.z=mix(5.,M.top,z**2);hid(a.root,t<3.85);yes(a) if t>4.05 else a.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2);a.idle(1.);titles(H,t);o=sm(1.5,2.0,t);v=(Vector(VG[0]).lerp(M.P(12,50,.2),o),mix(VG[1],11.5,o),mix(VG[2],1.0,o),VG[3])
        v=v if t<3.0 else fly(v,VJ,(t-3.0)/.42,6.);look(*v,t=t,amt=.007+.05*math.exp(-abs(t-4.06)*9))
    return u
def h_usa():
    ring_();a=am((0,.7,0),0,'flat',.98);b=am((.55,.7,0),-.5,'open',.98);D=sweat(a);T=TT(('BUT WAIT...',.31,WE(1.9),.06,.80),('AMERICA IS IN NATO',.18,SKT(),.86,2.34),('AMERICA VS AMERICA',.185,RG(),2.40,3.56),('BRO, WHAT?!',.31,Y_(2.4),3.60,99),z=2.98)
    def u(p,t):
        o=t>2.36;w=t>3.56;k=sm(2.3,2.5,t);a.root.location=(-.55*k,.7,.07*abs(sin(t*8))*(o and not w));b.root.location=(.55,.7,mix(-2.4,0,k)+.07*abs(sin(t*8+1))*(o and not w));a.root.rotation_euler=(0,0,.5*k*(1-sm(3.5,3.65,t)));b.root.rotation_euler=(0,0,-.5*(1-sm(3.5,3.65,t)));hid(b.root,t<2.28)
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            if w: c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9)
            elif o: fists(c,t,i,d)
            else: c.pose(la=(.4,.1),ra=(2.35,-.5),le=.4,re=1.6,brow=.4,look=(.8*sin(t*5),.3))
            c.idle(1.);c.mouth('flat' if not o else ('open' if w else 'smirk'))
        drip(D,t if t>1.4 else -9);titles(T,t);camh(mix(mix((-.7,-1.5,1.4),(0,-2.1,1.75),ease(t/1.3)),(0,-2.8,1.7),k),(0,.6,1.80),27,t,.008+.05*math.exp(-abs(t-2.45)*8)+.05*math.exp(-abs(t-3.66)*8))
    return u
def j_quiet(): return flowers(5.16,((.80,.80,.74),(.62,.45,.66)),1)
def faceoff(T,q1=(9,9),q2=(9,9),s_=1):
    """the two in front of their countries, standing as flag panels"""
    W_((.02,.025,.06),.7);floor((.06,.07,.13),.35);P=panels();a=ger((-.60,.45,0),.3,'smirk',.95);b=jpn((.60,.45,0),-.3,'smirk',.95);light((-1.8,-2.8,3.4),(0,.8,1.3),360,.5,WARM);light((2.4,-2,2.4),(0,.8,1.3),220,.5,(.55,.7,1));light((0,2.6,4.2),(0,.5,1.3),240,.6,(.8,.85,1));H=hud(*T,y=.98)
    def u(p,t):
        for i,(c,(x,y),d) in enumerate(((a,q1,1),(b,q2,-1))): on=x<t<y;(yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk');P[i].scale=(1+.14*on+.02*sin(t*4+i),)*3
        titles(H,t);camh(mix((-1.2*s_,-1.8,.7),(0,-3.0,1.75),ease(t/(1.3 if s_>0 else .7))),(0,.5,mix(1.6,1.92,ease(t/(1.3 if s_>0 else .7)))),27,t,.009)
    return u
def b_who(): return faceoff((('WHO WINS?!',.42,Y_(2.3),.03,99),),s_=-1)
def m_end(): return faceoff((('1 VS 1',.42,Y_(2.3),.54,1.28),('GERMANY?',.38,DEY(),1.32,1.84),('JAPAN?',.44,JPT(),1.86,2.34),('WHO YOU GOT?',.34,Y_(2.3),2.38,99)),(1.32,1.82),(1.82,2.38))
CUTS=[(0,a_lock,'cut'),(3.20,a_beast,'whip'),(5.45,b_vs,'whip'),(7.73,b_who,'cut'),(8.65,b_pals,'cut'),(12.20,c_sold,'whip'),(18.25,d_money,'whip'),(23.85,e_sea,'whip'),(28.80,e_boo,'cut'),(31.10,g_fly,'whip'),(35.40,g_jap,'whip'),(38.65,g_ger,'cut'),(43.65,h_call,'whip'),(48.25,h_usa,'cut'),(52.55,j_quiet,'black'),(58.55,m_end,'whip')]
END=62.4
