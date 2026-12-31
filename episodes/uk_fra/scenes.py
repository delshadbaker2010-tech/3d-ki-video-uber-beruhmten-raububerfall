"""UK vs. France as a friendly debate: the 2009 submarine collision (nobody was hurt), the Hundred Years' War, the Channel Tunnel. No leaders, no brands; the serious line shows poppies and cornflowers, the remembrance flowers of both countries."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('kit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../kit.py'));K=importlib.util.module_from_spec(_s);_s.loader.exec_module(K)
globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
_c=_load('chn_jpn','chn_jpn/scenes.py');deep_=_c.deep_;Bub_=_c.Bub_
_g=_load('ger_fra','ger_fra/scenes.py');trn=_g.trn;track=_g.track
NAT.update(gbr=('rwr',0));GBT=lambda:mat('ukr',(1,.24,.20),.4,emit=2.3)     # red here, so that the two are easy to tell apart
def two_subs():
    A=[submarine(None,.42),submarine(None,.42)];g=gbr((0,-.85,.33),0,'smirk',1.25);f=fra((0,-.85,.33),0,'smirk',1.25);g.root.parent=A[0];f.root.parent=A[1];return A,g,f
# ================================================================ HOOK
def a_bonk():
    deep_();A,g,f=two_subs();B=Bub_(26,1,1.9,.8,3.6);S_=[star((0,0,-9),.07,Y_(2.6)) for _ in range(9)];light((0,-2.4,2.2),(0,1,1.2),330,.6,(.8,.93,1));T=TT(('BONK!!',.56,Y_(2.5),1.48,2.40),('NUCLEAR SUBS!',.245,RG(),2.46,3.62),('INTO EACH OTHER!',.205,WE(2.),3.70,99),z=2.62)
    def u(p,t):
        B(t);h=1.45;o=t>h;d=.62+.30*math.exp(-max(0,t-h)*1.2)*0;x=mix(1.75,.90,min(1,t/h)**1.6) if not o else .90+.30*(1-math.exp(-(t-h)*4))-.30*sm(3.25,3.65,t)+.18*(1-math.exp(-max(0,t-3.7)*4))
        w=math.exp(-max(0,t-h)*2.5)*o+math.exp(-max(0,t-3.68)*3)*(t>3.68)
        for e,c,d in((A[0],g,-1),(A[1],f,1)):
            e.location=(d*x,1.15,.82+.04*sin(t*3+d));e.rotation_euler=(.10*w*sin(t*22),0,-d*pi/2+(.10*sin(t*18)*w));c.root.rotation_euler=(0,0,d*(pi/2-.75))
            if not o: c.pose(la=(.4,.1),ra=(.4,.1),le=.4,re=.4,brow=.1,look=(-d*.2,.6),lid=.35)
            else: c.pose(la=(2.7,.4),ra=(2.7,.4),le=.2,re=.2,brow=.9,look=(-d*.6,0),head=(0,.2*sin(t*20)*w,0))
            c.idle(1.);c.mouth('smirk' if not o else 'open')
        for i,s in enumerate(S_): a=i*2*pi/9;q=(t-h) if t<3.68 else t-3.68;s.location=(.9*q*2.0*cos(a),.55,1.05+.9*q*1.8*sin(a)) if o and q<.55 else (0,0,-9)
        titles(T,t);camh(mix(mix((.6,-2.6,.7),(0,-3.0,1.45),ease(t/1.3)),(0,-2.35,1.45),sm(3.3,3.7,t)),(0,1.0,mix(1.15,1.52,ease(t/1.3))),29,t,.008+.10*math.exp(-abs(t-h-.04)*9)+.08*math.exp(-abs(t-3.72)*9))
    return u
def a_ocean():
    W_((.015,.10,.20),1.);s=Sea(cy=4,w=40,d=40,amp=.05,col=(.01,.13,.27));light((-3,-3,9),(0,3,0),1500,2.,(1,.95,.85));A=[submarine(None,.20),submarine(None,.20)];[(setattr(e,'location',(d*.36,3.0,.10)),setattr(e,'rotation_euler',(0,0,d*pi/2))) for e,d in zip(A,(-1,1))];R=tor((0,3.0,.25),.95,.045,RG());ar=emp((1.15,2.1,.4));[box((d*.16,0,.0),(.09,.44,.06),RG(),ar,bev=.01,rot=(0,0,d*.75)) for d in(-1,1)]
    a=emp((0,3.,.3));T=[(text('A WHOLE OCEAN!!',(0,4.75,.45),.36,WE(2.),None,(.75,0,0),ext=.03),.35,99),(text('...HERE?!',(0,1.75,.45),.34,Y_(2.4),None,(.75,0,0),ext=.03),1.05,99)]
    def u(p,t): s.set(t);[setattr(e.location,'x',d*(.34+.05*abs(sin(t*9)))) for e,d in zip(A,(-1,1))];R.scale=(pops(t,.98)*(1+.08*sin(t*10)),)*3;hid(ar,True);titles(T,t);k=ease(t/.8);camh(mix((0,1.0,3.0),(0,-1.2,6.4),k),mix((0,3.0,.1),(0,3.3,.1),k),27,t,.008)
    return u
def a_how():
    s=seaday(.08);A,g,f=two_subs();D=[sweat(c) for c in(g,f)];T=TT(('BRO, HOW?!',.36,RDK(),.05,99),z=2.86);[(setattr(e,'scale',(.42,)*3)) for e in A];bd=mat('bnd_',(.90,.80,.66),.8)
    for e in A: [box((0,-1.55,.34),(.12,.52,.03),bd,e,bev=.01,rot=(.25,0,r_)) for r_ in(-.7,.7)]
    def u(p,t):
        s.set(t)
        for e,c,d in((A[0],g,-1),(A[1],f,1)): e.location=(d*.58,1.1,.10+.05*sin(t*3+d));e.rotation_euler=(.04*sin(t*3+d),.05*sin(t*2.4+d),-d*.25);c.pose(la=(1.45,.9),ra=(1.45,.9),le=1.3,re=1.3,brow=.8,look=(-d*.8*(sin(t*5)>0),0),head=(0,d*.10,-d*.2));c.idle(1.);c.mouth('flat')
        [drip(q,t+i) for i,q in enumerate(D)];titles(T,t);camh(mix((-.9,-1.9,.8),(0,-2.7,1.45),ease(t/.9)),(0,1.,mix(1.35,1.62,ease(t/.9))),27,t,.008+.04*math.exp(-abs(t-.12)*8))
    return u
def b_vs(): return vs(gbr,fra,'THE UK','FRANCE',GBT(),FRB(),.12,1.02,2.95,-1)
def b_war():
    daysky((.40,.42,.60));lawn((.20,.32,.10));box((0,7,1.2),(6,1.,2.4),mat('cst_',(.36,.34,.33),.95,noise=5),None,bev=.02);[(cyl((x,6.6,1.7),.62,3.4,mat('cst_'),None),cyl((x,6.6,3.8),.75,.9,mat('crf',(.30,.06,.05),.8),None,r2=.02)) for x in(-2.4,2.4)];g=gbr((-.56,.6,0),.3,'grin',.95);f=fra((.56,.6,0),-.3,'grin',.95);w=mat('brdw',(.86,.86,.88),.95,noise=18);BD=[]
    for c in(g,f): e=emp((0,-.27,.10),c.head);lathe([(.01,-1.0),(.07,-.72),(.15,-.35),(.20,-.05),(.16,.06),(.02,.08)],w,e,20);BD.append(e)
    sh=[]
    for c,m in((g,JM('r',REDC)),(f,JM('b',BLU))): e=emp((0,-.05,-.38),c.arm[0]);cyl((0,-.10,0),.27,.05,m,e,(pi/2,0,0),bev=.015);sph((0,-.14,0),(.07,.05,.07),G(),e,seg=14);sh.append(e)
    N=[(1,1.95),(20,2.55),(50,3.0),(80,3.4),(100,3.72)];T=TT(('BESTIES NOW',.30,BLK(),.52,1.72),*[(('YEAR %d'%n),.36,BLK(),d,e) for (n,d),e in zip(N,[2.53,2.98,3.38,3.70,4.02])],('116 YEARS!!',.34,RDK(),4.05,99),z=2.98)
    def u(p,t):
        o=t>1.75;k=sm(1.9,4.1,t)
        for i,(c,d) in enumerate(((g,1),(f,-1))):
            if not o: c.pose(la=(1.5,.9) if d<0 else (1.5,-.9),ra=(1.5,-.9) if d<0 else (1.5,.9),le=.3,re=.3,brow=.3)
            else: c.pose(la=(1.3,.1+.1*sin(t*13+i)),ra=(1.9+.7*sin(t*13*(1-.6*k)+i*pi),.1),le=1.2,re=.6,brow=-.6,lid=.2+.35*k,lean=.15*k,look=(d*.8,0))
            c.idle(1.);c.mouth('grin' if not o else 'open' if k<.7 else 'flat');BD[i].scale=(max(.001,min(1,k*3)),)*2+(max(.001,k*1.05),);hid(sh[i],not o)
        titles(T,t);camh(mix(mix((.5,-2.0,1.5),(0,-2.6,1.6),ease(t/1.4)),mix((-1.2,-2.3,1.2),(0,-2.35,1.65),ease((t-1.8)/2.4)),sm(1.7,1.9,t)),(0,.6,1.72),27,t,.008+.05*math.exp(-abs(t-4.15)*8))
    return u
# ================================================================ ROUNDS
def c_sold(): return soldiers(('b',40,5),('r',30,5),'FRANCE','THE UK',FRB(),GBT(),(('ROUND 1',.36,Y_(2.3),.05,1.12),('200,000',.40,FRB(),2.22,3.20),('150,000',.40,GBT(),4.02,4.72),('1 : 0 FRANCE!',.27,Y_(2.4),4.78,99)),3.25,4.70)
def d_tank():
    W_((.34,.42,.56),1.,(.90,.80,.68));clouds(22,9,6,(.95,.93,.92));lawn((.24,.34,.13));light((-4,-5,6),(0,1,1),800,.8,(1,.90,.74));light((4,-3,3),(0,1,1),200,1,(.6,.8,1));A=tanks(mat('tkf',(.10,.17,.36),.6),14,4,-.68,1.0,.17,.42,.72);B=tanks(mat('tkg',(.42,.10,.08),.6),20,4,.80,1.0,.17,.42,.72,3);f=fra((-.62,.25,0),0,'smirk',.60);g=gbr((.72,.25,0),0,'smirk',.60);T=TT(('ROUND 2',.27,RDK(),.05,1.35),('FRANCE: 200',.27,NV2(),1.84,2.95),('THE UK: 285!',.27,RDK(),3.12,4.50),('1 : 1',.56,BLK(),4.62,99),y=.6,z=2.40)
    def u(p,t):
        [(setattr(e,'scale',(pops(t,(.05 if j==0 else 2.5)+.03*i),)*3),setattr(e.location,'z',.012*abs(sin(t*23+q)))) for j,L in enumerate((A,B)) for e,q,i in L];(yes(f) if 1.8<t<2.6 else cross_(f));(yes(g) if 3.1<t<4.5 else cross_(g));[c.idle(1.) for c in(f,g)];f.mouth('grin' if t<3 else 'flat');titles(T,t);k=sm(.5,1.8,t);z=sm(2.4,2.8,t);w=sm(4.4,4.7,t)
        camh(mix(mix(mix((-1.5,-1.6,.6),(-.45,-2.5,1.5),k),(.55,-2.5,1.6),z),(0.04,-3.1,1.7),w),mix(mix(mix((-.3,1.2,1.1),(-.12,1.1,1.22),k),(.16,1.1,1.22),z),(.04,1.,1.20),w),28,t,.010+.04*math.exp(-abs(t-4.7)*8))
    return u
def e_two():
    s=seaday(.07);A=[carrier(None,.62),carrier(None,.62)];a=gbr((.1,-.25,.62),0,'smirk',.70);a.root.parent=A[0];T=[(big('ROUND 3',(-.45,.5,1.95),.24,RDK(),.02),.05,1.30),(big('2 CARRIERS!',(0,.5,2.86),.29,RDK(),.03),2.08,99)]
    def u(p,t):
        s.set(t)
        for i,(o,x,y) in enumerate(zip(A,(-.62,.88),(1.8,3.0))): o.location=(x,y+5*(1-ease((t+.3-.9*i)/1.0))-.10*t,.05+.03*sin(t*2+i));o.rotation_euler=(.015*sin(t*2+i),.02*sin(t*1.6+i),0)
        cross_(a) if t<2. else a.pose(la=(.4,.1),ra=(2.35,-.55),le=.4,re=1.6,brow=-.2);a.idle(1.);titles(T,t);k=ease((t-.8)/1.3);camh(mix((-1.5,-1.3,.5),(0,-2.8,2.1),k),mix((-.4,2.0,1.25),(.05,2.2,1.25),k),27,t,.014)
    return u
def e_one():
    s=night_();o=carrier(None,.78);f=fra((.1,-.25,.62),0,'smirk',.66);f.root.parent=o;g=mat('ngl',(.25,1,.30),.4,emit=6);R=[tor((0,2.0,.30),.9,.018,g) for _ in range(3)];l=light((0,1.2,.35),(0,1.6,1.2),0,.6,(.25,1,.35));l2=light((0,-2.4,2.6),(0,1.5,1.4),130,.5,(1,.92,.8));gg=gbr((-.95,.55,.05),.6,'flat',.55);b=boat_(None,.40);b.location=(-.95,.6,.0);T=TT(('FRANCE: 1',.32,FRB(),.12,1.00),('NUCLEAR POWERED!',.205,mat('ngt',(.25,1,.3),.4,emit=2.2),1.06,2.05),('OK. RESPECT.',.28,WE(1.9),2.12,99),y=.5,z=2.86)
    def u(p,t):
        s.set(t);n=t>1.0;o.location=(.16,2.0,.05+.03*sin(t*2));o.rotation_euler=(.015*sin(t*2),.02*sin(t*1.6),0);l.data.energy=(260+120*sin(t*12))*n;[(setattr(q,'scale',((.6+1.2*k)*n+.001,)*3),setattr(q,'location',(.16,2.0,.25+.9*k))) for i,q in enumerate(R) for k in[((t*.8+i/3)%1)]];cross_(f);f.idle(1.);gg.root.location.z=.06+.03*sin(t*3);(gg.pose(la=(.4,.1),ra=(.4,.1),le=.3,re=.3,brow=.6,look=(.8,.4)) if t<2.1 else gg.pose(la=(.4,.1),ra=(2.35,-.5),le=.4,re=1.6,brow=0,look=(.8,.3)));gg.idle(1.);titles(T,t);camh(mix((1.3,-1.7,.7),(-.05,-2.8,1.6),ease(t/1.3)),(0,1.5,mix(1.2,1.50,ease(t/1.3))),27,t,.010)
    return u
def f_uk(): return stealth(gbr,[(big('ROUND 4',(0,.6,2.96),.34,RDK(),.02),.05,1.40),(big('STEALTH JETS!',(0,.6,3.02),.26,RDK(),.03),2.10,99)],5,2.0)
def f_fr():
    hall();e=jet(None,.92);e.location=(0,1.9,1.20);f=fra((-.02,.35,0),0,'grin',.92);sp=random.Random(2);Kk=[(sph((0,0,-9),.014,mat('spk',(1,.7,.2),.4,emit=12),None,seg=6),sp.uniform(-1,1),sp.uniform(.3,1),sp.random(),sp.choice((-1,1))) for _ in range(26)];C=Conf(40,5,.8);wr=emp((0,-.05,-.40),f.arm[1]);cap((0,0,0),(0,0,-.34),.03,STEEL(),wr);tor((0,0,-.40),.07,.025,STEEL(),wr,(pi/2,0,0));key3((0,.9,1.1),1.35);sg=shades(f.head,True);T=TT(('BUILDS ITS OWN!',.225,FRB(),.42,1.68),('+1000 AURA',.32,Y_(2.4),1.74,99),z=2.90)
    def u(p,t):
        o=t>1.68;e.rotation_euler=(.12,0,.35+.25*t);e.location.z=1.30+.05*sin(t*3);(f.pose(la=(.5,.2),ra=(2.2+.5*sin(t*15),.35),le=.5,re=.4,brow=-.1) if not o else cross_(f));f.idle(1.);hid(wr,o);sg.scale=(1 if o else .001,)*3;C(t-1.7 if o else -1)
        for q,vx,vz,k,d in Kk: a=(t*2.2+k)%1;q.location=(.42+vx*.5*a,.6,2.0+vz*.6*a-1.4*a*a) if not o else (0,0,-9)
        titles(T,t);camh(mix(mix((1.1,-2.0,.8),(0,-2.6,1.5),ease(t/1.2)),(0,-1.9,1.55),sm(1.6,1.85,t)),mix((0,.7,1.4),(0,.5,1.72),sm(0,1.7,t)),27,t,.010)
    return u
# ================================================================ STRATEGY
def g_map():
    W_((.03,.05,.10),.7);w=4.4;c1=(196,60,52);c2=(62,104,205);o,pos=geo.world_map('ukfr',{'United Kingdom':c1,'France':c2,'*':(92,96,104)},.45,w,2600,(-13,13,41,62));sc=[(c/255)**2.2 for c in geo.SEA];box((0,.014,0),(30,.02,30),mat('seab',sc,.6,emit=.45),None,bev=0);A=Vector(pos(1.9,49.9,-.06));B=Vector(pos(.4,51.6,-.06));light((-2,-5,3),(0,0,0),420,1.2);N=[(big('FRANCE',(pos(2.4,46.6)[0],-.10,pos(2.4,46.6)[2]),.24,WE(1.9),.02),.05,99),(big('UK',(pos(-1.5,52.6)[0],-.10,pos(-1.5,52.6)[2]),.24,WE(1.9),.02),.15,99)]
    f=fra((pos(2.6,48.3)[0]+.55,-.32,pos(2.6,48.3)[2]-.55),-.5,'smirk',.36);D=[box(A.lerp(B,(i+.5)/6),(.05,.03,.05),Y_(2.6),None,bev=.01) for i in range(6)];T=TT(('THE STRATEGY',.24,Y_(2.3),.10,1.25),('CROSS THE SEA?',.225,Y_(2.4),1.95,99),y=-.25,z=1.72)
    def u(p,t):
        [setattr(q,'scale',(1 if t>1.75+.11*i else .001,)*3) for i,q in enumerate(D)];titles(N,t);titles(T,t);f.pose(la=(.4,.1),ra=(1.9,-.3),le=.4,re=1.9,brow=-.2,look=(-.5,.4));f.idle(1.);k=ease(t/1.4);z=sm(1.5,2.2,t);C0=Vector(pos(1.0,50.6));[(setattr(q[0],'location',(0 if z<.5 else C0.x,-.25,1.72 if z<.5 else C0.z+.95)),setattr(q[0],'scale',tuple((1 if z<.5 else .62)*v for v in q[0].scale))) for q in T];camh(mix(mix((1.6,-4.6,-.6),(0,-5.4,.1),k),(C0.x,-3.1,C0.z+.10),z),mix((0,0,.1),(C0.x,0,C0.z+.12),z),25,t,.007)
    return u
def g_train():
    W_((.05,.06,.10),.7);SL=track(0);[setattr(q.location,'y',-1.5+.45*i) for i,q in enumerate(SL)];box((0,20,-.08),(60,60,.1),mat('bal',(.16,.15,.14),.95,noise=14),None,bev=0);w=mat('tnw',(.34,.34,.35),.9,noise=6);[box((d*1.75,4.0,1.6),(1.9,.6,3.6),w,None,bev=.03) for d in(-1,1)];box((0,4.0,2.95),(1.8,.6,1.2),w,None,bev=.03);box((0,5.8,1.),(2.6,.1,3.),BLK(),None,bev=0);tor((0,3.72,1.20),1.02,.13,mat('tnr',(.55,.54,.52),.8),None,(pi/2,0,0));text('TUNNEL',(0,3.66,2.62),.26,Y_(2.2),ext=.02);e=trn(None,.82,(.05,.16,.55));f=fra((0,1.1,1.02),0,'smirk',.62);f.root.parent=e;g=gbr((-.78,.10,0),.35,'flat',.90);tk=emp((0,0,0));box((0,0,0),(.42,.012,.22),mat('tkt',(1,.80,.35),.6),tk,bev=.005);text('TICKET',(0,-.012,-.03),.085,BLK(),tk,ext=.002);D=sweat(f);light((-2,-2.8,3.4),(0,.8,1.),420,.5,WARM);light((2.4,-2,2.6),(0,1.6,1.2),260,.5,(.6,.75,1));light((0,2.4,2.6),(0,3.6,1.),160,.5,(1,.8,.5))
    T=[(big('THE TRAIN!',(-.25,.6,2.25),.24,WE(2.),.03),.12,1.18)]+TT(('A TUNNEL!',.32,Y_(2.4),1.24,1.96),('TICKETS, PLEASE!',.215,RG(),2.02,99),z=2.86)
    def u(p,t):
        o=t>1.98;y=mix(5.6,1.55,ease(t/1.8));e.location=(.18,y,.05+.010*sin(t*40)*(not o));f.pose(la=(.95,-.55) if not o else (1.4,.9),ra=(2.2,-.5) if not o else (1.4,.9),le=1.7 if not o else .5,re=1.4 if not o else .5,brow=-.3 if not o else .9);f.idle(1.);f.mouth('smirk' if not o else 'open');drip(D,t) if o else drip(D,-9);g.pose(la=(1.55,.35) if o else (.4,.1),ra=(.95,.2) if not o else (1.6,.15),le=.05 if o else .4,re=.9,brow=-.5,look=(.8,0) if o else (0,.4));g.idle(1.);g.mouth('open' if o and sin(t*16)>0 else 'flat');tk.location=(-.42,-.42,1.12);tk.scale=(pops(t,2.0),)*3;titles(T,t)
        camh(mix(mix((1.3,-1.8,.6),(0,-2.7,1.5),ease(t/1.4)),(-.05,-2.4,1.6),sm(1.9,2.2,t)),mix((.1,2.2,1.2),(-.05,1.,1.62),ease(t/1.4)),28,t,.010+.05*math.exp(-abs(t-2.05)*8))
    return u
def h_nato():
    room((.03,.07,.24));L=[eu(n,(x,2.0,.55),0,'flat',.70) for n,x in(('ger',-1.05),('ita',-.35),('nld',.35),('swe',1.05))];box((0,2.1,.27),(3.4,.8,.55),mat('trb',(.05,.08,.20),.7),None,bev=.03);pc=[]
    for c in L: q=emp((0,-.42,.62),c.body);box((0,0,0),(.20,.16,.26),mat('ppc',(.85,.10,.08),.6),q,bev=.01);[sph((.05*cos(i*2.1),.05*sin(i*2.1),.16),(.05,.05,.045),mat('ppn',(1,.92,.70),.9),q,seg=8) for i in range(6)]
    g=gbr((-.56,.45,0),.2,'flat',.94);f=fra((.56,.45,0),-.2,'flat',.94);[handset(c) for c in(g,f)];key3((0,.8,1.4),1.3);T=TT(('THE PARTNERS?',.255,Y_(2.3),.10,.80),('AWKWARD...',.32,WE(1.9),.86,1.72),('SAME SQUAD!',.30,GBT(),1.80,2.72),('BOTH: NATO',.31,Y_(2.3),2.78,3.68),('CALL WHO?!',.33,RG(),3.74,99),z=2.96)
    def u(p,t):
        o=t>1.78;z=t>3.7
        for i,(c,d) in enumerate(((g,1),(f,-1))): c.pose(la=(.4,.1) if not z else (1.45,.9),ra=(2.05,-.30),le=.4 if not z else .5,re=1.95,brow=(.3 if not o else .7) if not z else .9,look=(d*.9,0) if (o and not z) else ((.8*sin(t*5),0) if not z else (0,0)));c.idle(1.);c.mouth('open' if z or (o and sin(t*15+i*pi)>0) else 'flat')
        [(c.pose(la=(1.2,-.35),ra=(1.2,-.35),le=1.1,re=1.1,brow=.3,look=(.8*sin(t*2+i),-.3)),c.idle(1.),c.mouth('open' if sin(t*9+i*2)>0 else 'flat')) for i,c in enumerate(L)]
        titles(T,t);camh(mix(mix((1.2,-1.9,1.2),(0,-2.7,1.65),ease(t/1.5)),(0,-2.35,1.7),sm(3.6,3.85,t)),(0,.7,1.72),27,t,.007+.04*math.exp(-abs(t-3.8)*8))
    return u
def j_quiet(): return flowers(4.62,((.62,.02,.02),(.06,.14,.62)),1)
def m_end(): return ending(gbr,fra,'THE UK?','FRANCE?',GBT(),FRB(),.55,1.50,2.12,2.80,1)
CUTS=[(0,a_bonk,'cut'),(4.76,a_ocean,'whip'),(6.52,a_how,'cut'),(8.25,b_vs,'whip'),(12.00,b_war,'cut'),(17.10,c_sold,'whip'),(23.40,d_tank,'whip'),(29.05,e_two,'whip'),(32.55,e_one,'cut'),(35.68,f_uk,'whip'),(38.52,f_fr,'cut'),(42.02,g_map,'zoom'),(45.40,g_train,'cut'),(48.52,h_nato,'whip'),(53.38,j_quiet,'black'),(58.76,m_end,'whip')]
END=62.6
