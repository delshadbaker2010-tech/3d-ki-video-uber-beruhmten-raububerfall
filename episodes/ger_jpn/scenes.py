"""Germany vs. Japan as a friendly debate: soldiers, budget, submarines, punctual and late trains, partners. No symbols of the past; the line about the world war is quiet and shows only flowers."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('kit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit.py'));K=importlib.util.module_from_spec(_s);_s.loader.exec_module(K)
globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
_c=_load('chn_jpn','chn_jpn/scenes.py');deep_=_c.deep_;Bub_=_c.Bub_
_g=_load('ger_fra','ger_fra/scenes.py');trn=_g.trn;track=_g.track;pretz=_g.pretz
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
def b_vs(): return vs(ger,jpn,'GERMANY','JAPAN',DEY(),JPT(),.09,.75,2.34,1,(.225,.27))
def b_pals():
    room((.10,.07,.20));g=ger((-.52,.7,0),.3,'grin',.95);j=jpn((.52,.7,0),-.3,'grin',.95);a=sushi(None,.34);b=pretz(None,.42);key3((0,.7,1.4),1.2);T=TT(('JUST A SCENARIO',.20,WE(1.9),.05,.95),("THEY'RE FRIENDS",.205,Y_(2.3),1.0,1.95),('BUT IT GETS CLOSE!',.18,RG(),2.05,99),z=2.94)
    def u(p,t):
        k=sm(.75,1.25,t);o=t>2.0
        g.pose(la=(.4,.1),ra=(1.30,-.1) if not o else (1.4,.2),le=.4 if not o else 1.4,re=.25 if not o else 1.4,brow=.3 if not o else -.8,look=(.7,0));j.pose(ra=(.4,.1),la=(1.30,-.1) if not o else (1.4,.2),re=.4 if not o else 1.4,le=.25 if not o else 1.4,brow=.3 if not o else -.8,look=(-.7,0));[(c.idle(1.),c.mouth('grin' if not o else 'smirk')) for c in(g,j)]
        a.location=(mix(.24,-.30,k),.02,1.02+.45*sin(pi*k));b.location=(mix(-.24,.30,k),.02,1.10+.75*sin(pi*k));b.rotation_euler=(0,2*pi*k,0);a.rotation_euler=(2*pi*k,0,0);[hid(q,o) for q in(a,b)]
        titles(T,t);camh(mix(mix((-1.2,-1.8,1.2),(0,-2.7,1.6),ease(t/1.3)),(0,-1.85,1.65),sm(1.95,2.3,t)),(0,.6,1.70),27,t,.007+.05*math.exp(-abs(t-2.1)*8))
    return u
# ================================================================ ROUNDS
def c_sold(): return soldiers(('w',36,5),('y',30,5),'JAPAN','GERMANY',JPT(),DEY(),(('ROUND 1',.36,Y_(2.3),.05,1.10),('220,000',.40,JPT(),2.12,3.15),('185,000',.40,DEY(),4.14,4.84),('1 : 0 JAPAN!',.29,Y_(2.4),4.92,99)),3.20,4.82)
def d_money():
    W_((.02,.03,.055),.7);floor((.10,.12,.18),.5);cm=mat('coi',(1,.66,.12),.25,.8);cn=mat('coj',(.80,.45,.06),.3,.8);A=[];r=random.Random(4)
    for x0,n,d0,dd in((-.62,60,.9,.024),(.70,32,.15,.02)):
        for i in range(n): q=emp((x0-.30+.30*(i%3)+r.uniform(-.015,.015),1.15+.30*((i//3)%2),.035+.07*(i//6)));cyl((0,0,0),.135,.062,cm if (i//6)%2 else cn,q,v=26,bev=.008);A.append((q,d0+dd*i))
    g=ger((-.62,.30,0),0,'grin',.66);j=jpn((.70,.30,0),0,'flat',.66);sg=shades(g.head,True);N=[sph((0,0,-9),(.1,)*3,mat('x_',(1,1,1),1),None,seg=6) if 0 else box((0,0,-9),(.22,.01,.11),mat('bll',(.20,.55,.22),.7),None,bev=0) for _ in range(26)];stage_l(1.2);T=TT(('ROUND 2: MONEY',.17,Y_(2.3),.05,1.42),('GERMANY: x2!!',.255,DEY(),2.60,3.36),('1 : 1',.52,WE(2.),4.78,99),y=.6,z=2.42)+TT(('RICH KID ENERGY',.165,Y_(2.4),3.42,4.70),x=-.36,y=.6,z=2.42)
    def u(p,t):
        [setattr(q,'scale',(pops(t,d,12),)*3) for q,d in A];o=t>3.38;sg.scale=(1 if o else .001,)*3;(g.pose(la=(1.5,.25+.2*sin(t*14)),ra=(1.5,.25-.2*sin(t*14)),le=.7+.4*sin(t*16),re=.7-.4*sin(t*16),brow=-.2) if o else (yes(g) if t>2.4 else cross_(g)));g.idle(1.);cross_(j,look=(-.8,.3));j.idle(1.);j.mouth('smirk' if t<2.4 else 'flat')
        for i,q in enumerate(N): z=(t*.8+i/26)%1;q.location=(-1.2+1.3*((i*.377)%1)+.1*sin(t*5+i),.2+.9*((i*.61)%1),2.6*(1-z)) if o else (0,0,-9);q.rotation_euler=(t*4+i,t*3+i*2,i)
        titles(T,t);k=sm(.6,1.7,t);camh(mix(mix((-.9,-2.3,.8),(0,-2.9,1.5),k),mix((-.35,-2.2,1.35),(0,-2.9,1.6),sm(4.6,4.85,t)),sm(3.3,3.6,t)),mix(mix((-.15,.9,1.12),(.02,.9,1.12),k),mix((-.35,.7,1.35),(.02,.9,1.18),sm(4.6,4.85,t)),sm(3.3,3.6,t)),28,t,.010+.05*math.exp(-abs(t-4.82)*8))
    return u
def e_sea():
    s=seaday(.05);A=[];B=[]
    for i in range(6): A.append((submarine(None,.165),-1.02+.36*(i%3),1.1+.95*(i//3),-.2+.16*i))
    for i in range(23): B.append((submarine(None,.165),.20+.25*(i%4),.85+.62*(i//4),3.1+.045*i))
    T=[big('ROUND 3: THE SEA',(-.42,1.6,2.62),.185,RDK(),.02),big('GERMANY: 6',(-.45,1.6,2.75),.29,BLK(),.03),big('JAPAN: 23!!',(0,1.6,2.95),.36,RDK(),.03)];T=list(zip(T,(.05,2.38,3.96),(2.30,3.90,99)));fa=flg('jp');fb=None
    f=fa[0] if isinstance(fa,(tuple,list)) else fa;f.location=(1.25,3.9,.1)
    def u(p,t):
        s.set(t)
        for L in(A,B):
            for i,(e,x,y,d) in enumerate(L): k=ease((t-d)/.45);e.location=(x,y,-.55+.60*k+.02*sin(t*3+i));e.rotation_euler=(.25*(1-k)+.03*sin(t*2+i),0,0)
        titles(T,t);k=ease(t/2.0);camh(mix(mix((-1.2,-1.7,1.1),(-.50,-2.2,2.3),k),(.10,-2.7,3.0),sm(3.0,3.6,t)),mix(mix((-.5,1.8,1.25),(-.42,1.6,1.25),k),(.03,1.8,1.30),sm(3.0,3.6,t)),29,t,.012+.05*math.exp(-abs(t-4.05)*8))
    return u
def e_boo():
    deep_();A=submarine(None,.46);Bq=submarine(None,.46);g=ger((0,-.85,.33),0,'flat',1.25);j=jpn((0,-.85,.33),0,'grin',1.25);g.root.parent=A;j.root.parent=Bq;bb=Bub_(26,1,1.9,.8,3.6);light((0,-2.4,2.2),(0,1,1.2),330,.6,(.8,.93,1));mk=mat('nmk',(.03,.03,.05),.8);nm=emp((0,0,0),j.head);sph((0,-.02,.07),(.40,.385,.20),mk,nm);D=sweat(g);T=TT(('SO QUIET...',.17,WE(1.6),.05,.90),x=-.42,z=2.16)+TT(('BOO!!',.62,RG(),.96,1.52),('NINJA LEVEL!',.30,Y_(2.4),1.58,99),z=2.66)
    def u(p,t):
        bb(t);o=t>.94;k=sm(.90,1.05,t);n=t>1.55;A.location=(-.62-.25*k,1.15,.80+.03*sin(t*3)+.10*math.exp(-max(0,t-.95)*4)*o*abs(sin(t*20)));A.rotation_euler=(0,0,pi/2);g.root.rotation_euler=(0,0,-pi/2+.25);Bq.location=(mix(2.3,.66,k),.75,mix(.2,.62,k)+.03*sin(t*3+1));Bq.rotation_euler=(0,0,-pi/2);j.root.rotation_euler=(0,0,pi/2-.25);hid(nm,not n)
        (g.pose(la=(.4,.1),ra=(2.2,-.2),le=.4,re=1.2,brow=.2,look=(.8*sin(t*5),0)) if not o else g.pose(la=(2.7,.5),ra=(2.7,.5),le=.1,re=.1,brow=.9,look=(.8,0)));g.idle(1.);g.mouth('flat' if not o else 'open');drip(D,t if o else -9);(j.pose(la=(1.7,.7),ra=(1.7,.7),le=.5,re=.5,brow=-.4,look=(-.6,0)) if not n else cross_(j));j.idle(1.);j.mouth('open' if not n else 'grin');titles(T,t);camh(mix((-.5,-1.9,1.2),(0,-2.7,1.4),sm(.85,1.05,t)),mix((-.45,1.,1.25),(0,1.,1.45),sm(.85,1.05,t)),28,t,.006+.10*math.exp(-abs(t-1.0)*8))
    return u
# ================================================================ STRATEGY
def g_globe():
    W_((.012,.016,.045),.9,(.04,.05,.13));P=emp((0,1.2,1.15));sph((0,0,0),(.86,)*3,mat('ocn',(.03,.20,.50),.9),P,seg=48);r=random.Random(9);gm=mat('lnd',(.16,.42,.12),.9,noise=10)
    for i in range(26): a=r.uniform(0,2*pi);b=r.uniform(-1.2,1.2);v=Vector((cos(b)*cos(a),cos(b)*sin(a),sin(b)));q=sph(v*.80,(.10+.16*r.random(),.10+.14*r.random(),.085),gm,P,seg=14);q.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    g=ger((0,1.2,1.99),0,'flat',.42);H=emp((0,1.2,1.15));j=jpn((0,0,.84),0,'smirk',.42);j.root.parent=H;ck,h=clock((0,0,0),.52);D=sweat(g);st=mat('sta',(1,1,1),.5,emit=4);[sph((r.uniform(-4,4),7,r.uniform(-2,6)),(.018,)*3,st,None,seg=6) for _ in range(60)];light((-2.2,-2.6,3.6),(0,1.2,1.2),480,.5,WARM);light((2.6,-1.6,1.4),(0,1.2,1.2),260,.5,(.5,.7,1));T=TT(('THE STRATEGY',.135,Y_(2.3),.10,1.38),('9,000 KM APART',.225,WE(2.),1.44,3.48),('GOOD TIMING!',.265,RG(),3.52,99),z=3.42)
    def u(p,t):
        q=t*11;P.rotation_euler=(0,-.75*t,.2);H.rotation_euler=(0,2.15,0);g.root.rotation_euler=(0,0,pi/2-.45);g.root.location.z=1.99+.03*abs(sin(q));g.pose(la=(.9*sin(q),.1),ra=(-.9*sin(q),.1),le=.6,re=.6,brow=-.3,lean=.12);[setattr(l.rotation_euler,'x',s_*.7*sin(q)) for l,s_ in zip(getattr(g,'leg',()),(1,-1))];g.idle(1.);g.mouth('open' if t>1.4 else 'flat');drip(D,t if t>1.4 else -9);j.pose(la=(.4,.1),ra=(2.5,.3+.35*sin(t*9)),le=.4,re=.3,brow=.2);j.idle(1.)
        ck.location=(-.72,.2,.52);ck.scale=(.52*pops(t,3.50),)*3;[setattr(x.rotation_euler,'y',t*w) for x,w in zip(h,(1.,6.,20.))];titles(T,t);k=sm(1.2,1.9,t);camh(mix(mix((-.7,-.9,2.4),(-.2,-1.6,2.3),ease(t/1.2)),(0,-3.6,1.7),k),mix((0,1.1,2.42),(0,1.1,1.88),k),27,t,.008);T[0][0].location=(-.05,.6,2.86)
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
def h_call():
    room((.04,.08,.20));g=ger((-.52,.55,0),.25,'open',.92);j=jpn((.52,.55,0),-.25,'open',.92);[handset(c) for c in(g,j)];N=[(eu(n,(x,y+.35,.72),0,'grin',.72),x,.85+.10*i) for i,(n,x,y) in enumerate((('fra',-1.02,1.5),('ita',-.58,1.5),('gbr',-.14,1.5),('nld',-.80,2.2),('swe',-.36,2.2)))];a=am((.52,1.75,1.12),0,'grin',.90);box((-.55,2.15,.36),(1.45,1.3,.72),mat('rsr',(.03,.06,.18),.7),None,bev=.03);box((.62,1.9,.56),(.85,.8,1.12),mat('rsr'),None,bev=.03);key3((0,.8,1.4),1.3);T=TT(('THE PARTNERS!',.235,Y_(2.3),.10,.82),('GERMANY: NATO',.235,DEY(),.90,2.12),('31 FRIENDS!',.31,Y_(2.4),2.18,3.08),('JAPAN: AMERICA!',.215,JPT(),3.14,99),z=3.12)
    def u(p,t):
        v=t>3.05;g.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if not v else .7,look=(.2,0) if not v else (.8,0));j.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.7 if not v else -.2,look=(-.8,0) if not v else (0,0));[c.idle(1.) for c in(g,j)];g.mouth('open' if (.85<t<3 and sin(t*15)>0) else 'grin');j.mouth('open' if v and sin(t*15)>0 else 'flat')
        for i,(c,x,d) in enumerate(N): c.root.location.z=mix(-2.2,.72+.42*(i>2),ease((t-d+.15)/.3))+.08*abs(sin(t*8+i))*(t>d+.2);yes(c) if t<3.1 else cross_(c);c.idle(1.)
        a.root.location.z=mix(-2.4,1.12,sm(3.75,4.0,t));cross_(a);a.idle(1.);titles(T,t);camh(mix(mix((1.1,-1.8,1.2),(-.10,-2.9,1.75),ease(t/1.4)),(.10,-2.9,1.75),sm(3.,3.4,t)),mix((-.1,.8,1.72),(.06,.8,1.74),sm(3.,3.4,t)),28,t,.008+.05*math.exp(-abs(t-2.25)*8)+.05*math.exp(-abs(t-4.05)*8))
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
def m_end(): return ending(ger,jpn,'GERMANY?','JAPAN?',DEY(),JPT(),.54,1.32,1.86,2.38,1,(.21,.25))
CUTS=[(0,a_lock,'cut'),(3.20,a_beast,'whip'),(5.45,b_vs,'whip'),(8.65,b_pals,'cut'),(12.20,c_sold,'whip'),(18.25,d_money,'whip'),(23.85,e_sea,'whip'),(28.80,e_boo,'cut'),(31.10,g_globe,'whip'),(35.40,g_jap,'whip'),(38.65,g_ger,'cut'),(43.65,h_call,'whip'),(48.25,h_usa,'cut'),(52.55,j_quiet,'black'),(58.55,m_end,'whip')]
END=62.4
