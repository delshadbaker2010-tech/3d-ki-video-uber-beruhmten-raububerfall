"""Egypt vs. Ethiopia, a 'who would win?' scenario about the Nile dam. Mascots from the football teams' nicknames, no leaders, no map; the country in between is neither named nor joked about (there is a war there)."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('duel',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../duel.py'));du=importlib.util.module_from_spec(_s);_s.loader.exec_module(du)
globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
def nile(): daysky((.36,.58,.88));s=Sea(cy=8,w=24,amp=.035,col=(.02,.13,.17));[box((d*7.6,14,-.02),(12,46,.24),mat('bnk',(.62,.42,.18),.95,noise=7),None,bev=.05) for d in(-1,1)];[(cap((x,y,0),(x+.08,y,1.2*k),.05*k,mat('plt',(.30,.17,.08),.9)),[sph((x+.08+.34*k*cos(a),y+.34*k*sin(a),1.18*k),(.36*k,.09,.05),mat('plm',(.06,.30,.05),.7),None,rot=(0,.45*cos(a),a),seg=10) for a in[i*1.05 for i in range(6)]]) for x,y,k in((-1.95,3.0,1.),(2.05,4.2,1.1),(-2.1,6.,1.2),(2.2,1.6,.9))];return s
# ================================================================ HOOK
def a_dam():
    s=nile();b=boat_(None,.60);e=egy((0,0,.10),0,'grin',.62);e.root.parent=b;D,W=dam(None,1.,3.5,2.0);w=ibex((.55,3.05,0),-.1,'smirk',.62,True);T=[(big('GIANT DAM!!',(0,.6,3.12),.36,RDK(),.04),2.55,4.15),(big('UH OH.',(0,.6,3.12),.42,BLK(),.02),4.19,4.74),(big('BEEF UNLOCKED!',(0,.6,3.12),.24,RDK(),.03),4.78,99)];P=[sph((0,0,-9),.1,mat('spl',(.80,.92,1),.3,emit=.2),None,seg=8) for _ in range(26)];r=random.Random(3);V=[(r.uniform(-1.6,1.6),r.uniform(1.6,3.2)) for _ in P]
    def u(p,t):
        s.set(t);k=min(1,max(0,(t-2.15)/.40));D.location=(0,2.3,mix(5.5,-.02,k*k));w.root.location=(.55,3.05,D.location.z+2.10);c=t-2.55;j=.35*math.exp(-max(0,c)*3)*abs(sin(c*9))*(c>0);b.location=(.10*sin(t*1.7),.55,.09+.03*sin(t*3)+j);b.rotation_euler=(.05*sin(t*3)+.4*j,.10*sin(t*2),0)
        o=t>2.3;e.pose(la=(2.7,.7) if not o else (2.4,.35),ra=(2.7,.7) if not o else (2.4,.35),le=1.9 if not o else .3,re=1.9 if not o else .3,brow=.1 if not o else .9,head=(-.10 if not o else 0,0,0),lid=.75 if not o else 0);e.root.rotation_euler=(0,0,0 if t<2.9 else (pi-.35)*ease((t-2.9)/.3)-0*(t<4.7) if t<4.7 else pi-.35);e.idle(1.);e.mouth('grin' if not o else 'open')
        (w.pose(la=(.6,.4),ra=(2.75,.2+.3*sin(t*11)),le=.5,re=.2,brow=-.1) if t<4.7 else cross_(w));w.idle(1.);[(setattr(q,'location',(x,2.1-.3*c,max(-1,v*c-3.0*c*c)) if c>0 else (0,0,-9)),setattr(q,'scale',(.05,.05,.09))) for q,(x,v) in zip(P,V)];[setattr(q,'scale',(1,1,1) if t>3. else (.001,)*3) for q in W];titles(T,t)
        q=ease((t-1.9)/.45);z=ease((t-4.6)/.3);camh(mix(mix(mix((-.9,-1.6,.55),(-.5,-1.9,.8),ease(t/1.8)),(0,-2.9,1.35),q),(0,-3.1,.75),z),mix(mix((0,.6,.85),(0,1.0,1.72),q),(0,1.2,1.86),z),27,t,.008+.14*math.exp(-abs(t-2.58)*7))
    return u
def b_vs():
    ring_();a=egy((-.56,.45,0),.4,'flat',.98);m=ibex((.56,.45,0),-.4,'flat',.96);T=[(big('EGYPT',(-.50,.3,2.90),.27,EGT()),.10,99),(big('ETHIOPIA',(.50,.3,2.90),.205,ETT()),.95,99),(big('OVER THE NILE!',(0,.3,3.24),.25,mat('nlt',(.2,.75,1),.4,emit=2.),.02),1.72,3.0),(big('WHO WINS?!',(0,.3,3.24),.34,Y_(2.3),.03),4.12,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];titles(T,t);a_=mix(-1.1,0,ease(t/3.));camh((3.1*sin(a_),.45-3.2*cos(a_),mix(.5,1.7,ease(t/3.))),(0,.4,1.82),26,t,.012+.05*math.exp(-abs(t-4.25)*8))
    return u
def b_now():
    room((.05,.08,.22));box((0,.35,.45),(2.4,.7,.9),mat('dsk_',(.10,.14,.30),.4),None,bev=.05);box((0,-.02,.60),(2.0,.03,.14),mat('dsl',(1,.12,.10),.4,emit=1.5),None,bev=0);box((0,-.02,.36),(1.1,.03,.24),mat('dsw',(.9,.92,.95),.5),None,bev=0);text('NILE NEWS',(0,-.045,.35),.145,BLK(),None,ext=.004);NAT.update(anc=('hwh',0));n=nat('anc',(0,1.05,0),0,'open',.98);hair0(n.head,mat('anh',(.16,.07,.025),.5));sc=emp((.0,2.6,2.0));box((0,0,0),(3.4,.05,1.5),mat('scr',(.04,.20,.42),.4,emit=.5),sc,bev=0);T=[(big('JUST A SCENARIO',(0,.3,2.92),.20,WE(1.9),.02),.08,.88),(big('BUT THE BEEF?',(0,.3,2.92),.24,WE(1.9),.02),.92,1.70),(big('RIGHT NOW!',(0,.3,2.92),.36,RG(),.03),1.75,99)];L=box((-.92,.25,2.55),(.12,.03,.12),RG(),None,bev=.05);key3((0,.8,1.5),1.05);P=[box((0,0,-9),(.24,.01,.30),PAP(),None,bev=0) for _ in range(6)]
    def u(p,t): n.pose(la=(1.3+.2*sin(t*9),-.2),ra=(1.3-.2*sin(t*8),-.2),le=.8,re=.8,brow=.3+.3*sin(t*5));n.idle(1.);n.mouth('open' if sin(t*17)>-.2 else 'flat');L.scale=(1 if sin(t*12)>0 else .001,)*3;titles(T,t);[(setattr(o,'location',((-.25+.10*i)*(1+3.2*q),.2-.2*q,.95+1.9*q-1.5*q*q)),setattr(o,'rotation_euler',(q*5+i,q*3,i))) for i,o in enumerate(P) for q in[max(0,t-1.75)] if q>0];camh(mix((1.3,-1.9,2.3),(0,-2.35,1.55),ease(p)),(0,.6,1.66),26,t,.008+.05*math.exp(-abs(t-1.85)*8))
    return u
# ================================================================ THE DAM
def c_built():
    daysky((.36,.58,.88));lawn((.20,.36,.10));D,W=dam(None,1.05,5.2,2.2);D.location=(0,2.6,0);[peak((x,6.,-.1),2.,h,90+i,.8) for i,(x,h) in enumerate(((-3.2,3.2),(-.6,3.9),(2.4,3.4)))];w=ibex((-.42,.55,0),.1,'grin',.86);r=random.Random(2);B=[]
    for i in range(7): x=.45+.0*i;e=emp((.12+.21*i,.72,2.02-.10*sin(pi*i/6)));sph((0,0,-.09),(.065,.065,.08),mat('blb%d'%i,(1,.85,.35),.3,emit=3.2),e,seg=14);cyl((0,0,0),.03,.05,DST(),e);B.append(e)
    [cap((x,.72,0),(x,.72,2.1),.025,OAK()) for x in(.05,1.45)];tube([(.05+1.4*i/20,.72,2.08-.10*sin(pi*i/20)) for i in range(21)],.008,BLK());T=[(big('BIGGEST IN AFRICA!',(0,.3,3.02),.205,RDK(),.03),.80,1.95),(big('POWER ON!',(0,.3,3.02),.32,mat('gdk',(.75,.38,.0),.4,emit=.5),.03),2.0,99)]
    def u(p,t): o=t>2.05;[setattr(e,'scale',(pops(t,2.05+.06*i,9)*(1+.1*sin(t*9+i)),)*3) for i,e in enumerate(B)];w.pose(la=(.6,.3) if not o else (2.8,.2),ra=(1.6,.6) if not o else (2.8,.2),le=.5,re=.2,brow=.1);w.idle(1.);w.root.location.z=.10*abs(sin(t*9))*o;[setattr(q,'scale',(1+.06*sin(t*31+i),1,1)) for i,q in enumerate(W)];titles(T,t);k=ease(t/1.9);camh(mix((2.3,.2,4.0),(0,-2.75,1.45),k),mix((-.6,2.6,1.2),(0,1.0,1.66),k),27,t,.010)
    return u
def c_river():
    s=nile();[pyramid((x,y,.0),k) for x,y,k in((-2.5,9.,1.5),(1.9,10.5,1.9))];e=egy((0,.75,.12),0,'flat',.92);ST=emp((0,0,0));box((0,.75,.03),(1.3,1.0,.18),OAK(),None,bev=.03);st=[];g=mat('str',(1,.25,.30),.4);[st.append(cap((.06+.03*0,.36-.10*i,1.34-.24*i),(.06,.26-.10*i,1.10-.24*i),.032,g if i%2 else WHT(),ST)) for i in range(6)];D=sweat(e);T=[(big('ALMOST ALL OF IT!',(0,.4,3.00),.205,NV2(),.03),.90,2.60),(big('STRESSING...',(0,.4,2.62),.20,RDK(),.02),3.42,4.05),(big('HARD.',(0,.4,2.62),.32,RDK(),.03),4.10,99)]
    def u(p,t):
        s.set(t);x=t>2.7;ST.scale=(.001 if x else 1,)*3;e.pose(la=(1.0,-.4) if not x else (2.4,.35),ra=(1.0,-.4) if not x else (2.4,.35),le=1.2 if not x else .3,re=1.2 if not x else .3,brow=.1 if not x else .9,lid=.45 if not x else 0,look=(0,-.5) if not x else (.8*sin(t*10),0),head=(.12 if not x else 0,0,0));e.idle(1.);e.mouth('flat' if not x else 'open');drip(D,t if x else -9);e.root.location.x=.012*sin(t*45)*x;titles(T,t);k=ease((t-2.6)/.3);camh(mix(mix((1.4,-1.6,.55),(.3,-2.5,1.3),ease(t/2.3)),mix((0,-1.7,1.6),(0,-1.45,1.68),ease((t-2.8)/2)),k),mix((0,.9,1.55),(0,.6,1.76),k),26,t,.008,roll=.08*k)
    return u
# ================================================================ TANKS
def _des(): daysky((.42,.60,.86));box((0,20,-.05),(70,60,.1),mat('snd',(.72,.46,.20),.95,noise=7),None,bev=0)
def d_tank():
    _des();[pyramid((x,y,.0),k) for x,y,k in((-3.6,17,2.3),(1.2,20,2.9))];A=tanks(mat('tke',(.62,.42,.16),.6),84,7,0,2.4,.17,.40,.66);B=tanks(mat('tkh',(.05,.30,.10),.5),8,4,0,1.4,.17,.40,.66);a=egy((-.60,.15,0),0,'smirk',.62,True);w=ibex((.62,.15,0),0,'open',.60);T=[(big('ROUND 1',(0,.6,2.35),.28,RDK(),.02),.05,1.95),(big('EGYPT: THOUSANDS',(0,.6,3.04),.215,RDK(),.03),2.02,3.65),(big('ETHIOPIA: ~300',(0,.6,3.04),.225,mat('gdk2',(.0,.30,.08),.5,emit=.3),.03),3.75,4.72),(big('YIKES.',(0,.6,3.04),.42,BLK(),.03),4.76,99)]
    def u(p,t): [setattr(e,'location',(-.45+.40*(i%7-3)-.0,2.9+.66*(i//7)+6*(1-ease((t-1.5-.03*(i//7))/.6)),.012*abs(sin(t*25+f)))) for e,f,i in A];[setattr(e,'location',(.98+.40*(i%4-1.5)*.8,1.15+.62*(i//4)-3.4*(1-ease((t-3.7)/.5)),.012*abs(sin(t*25+f)))) for e,f,i in B];cross_(a);a.idle(1.);w.pose(la=(.4,.2),ra=(2.2,.3) if t>4.6 else (.4,.2),le=.5,re=.4,brow=.7,look=(-.8,.1));w.idle(1.);w.mouth('open' if t>3 else 'flat');titles(T,t);k=ease(t/2.6);camh(mix((-1.8,-.9,.35),(0,-3.1,2.3),k),mix((-.4,1.6,1.05),(0,1.5,1.38),k),27,t,.012)
    return u
# ================================================================ SKY
def _cl(n=9): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(n)]
def _cm(C,t,v=9): [(setattr(o,'location',((-2.2 if i%2 else 2.2)+.5*sin(i*3),9.5-((i*1.7+t*v)%8.5),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def e_sky():
    W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1));C=_cl();J=[(jet(None,.86 if i==0 else .36),(0,1.5,1.05) if i==0 else ((-1 if i%2 else 1)*(.55+.42*((i-1)//2%3)),2.4+.75*((i-1)//2),1.15+.32*((i*5)%4)),i) for i in range(17)];a=egy((0,.10,.16),0,'smirk',.58,True);a.root.parent=J[0][0];a.root.location=(0,.10,.16);K=jet(None,.60);w=ibex((0,.10,.16),0,'flat',.62);w.root.parent=K;w.root.location=(0,.10,.16);D=sweat(w)
    T=[(big('ROUND 2',(0,.6,3.06),.36,RDK(),.02),.05,1.45),(big('EGYPT: 200+ JETS',(0,.6,3.06),.225,RDK(),.03),2.22,3.80),(big('ETHIOPIA: ~30',(0,.6,3.06),.25,mat('gdk2',(.0,.30,.08),.5,emit=.3),.03),3.90,5.45),(big('COOKED.',(0,.6,2.95),.34,RDK(),.03),5.50,99)]
    def u(p,t):
        _cm(C,t);z=ease((t-3.75)/.35)
        for o,(x,y,q),i in J: o.location=(x+.06*sin(t*3+i)-7*z,y+4*(1-ease((t-.3-.04*i)/.9))*(i>0),q+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i)-.5*z*(z<1),0)
        K.location=(6*(1-z)+.06*sin(t*5),1.5,1.02+.06*sin(t*7));K.rotation_euler=(-.08,.14*sin(t*4),0);cross_(a);a.idle(1.);w.pose(la=(1.4,.8),ra=(1.4,.8),le=.4,re=.4,brow=.7,look=(.8*sin(t*6),0));w.idle(1.);w.mouth('flat' if t<5.4 else 'open');drip(D,t if t>4 else -9);titles(T,t);q=ease((t-.2)/1.8);y=ease((t-5.3)/.3);camh(mix(mix((-2.6,-1.2,.45),(0,-3.0,1.9),q),(0,-1.5,1.75),y),mix((0,1.3,1.72),(0,1.4,2.02),y),27,t,.014)
    return u
# ================================================================ SEA
def f_sea():
    s=seaday(.07);A=[(warship(None,.46),(-1.2+.80*(i%4)+.40*((i//4)%2),1.7+1.25*(i//4)),i) for i in range(12)];a=egy((0,.95,.50),0,'smirk',.55,True);a.root.parent=A[1][0];A[1][0].scale=(.62,)*3;a.root.location=(0,.95,.50);T=[(big('ROUND 3',(0,.5,1.95),.26,RDK(),.02),.05,1.95),(big('HUGE NAVY!',(0,.5,2.90),.33,RDK(),.03),2.0,99)]
    def u(p,t): s.set(t);[(setattr(o,'location',(x,y-.30*t+.4,.03*sin(t*2+i))),setattr(o,'rotation_euler',(.02*sin(t*2+i),.03*sin(t*1.6+i),0))) for o,(x,y),i in A];a.pose(la=(.4,.1),ra=(2.35,-.55),le=.4,re=1.6,brow=-.2);a.idle(1.);titles(T,t);k=ease(t/2.);camh(mix((1.3,-1.3,.40),(0,-2.7,2.3),k),mix((-.2,2.2,.80),(0,2.4,1.18),k),27,t,.014)
    return u
def f_beach():
    daysky((.30,.55,.90));lawn((.22,.46,.10));[peak((x,8.,-.1),2.2,h,70+i,.75) for i,(x,h) in enumerate(((-4.,3.),(-1.2,3.8),(1.8,3.3),(4.6,3.9)))];w=ibex((0,1.0,.0),0,'flat',.95);g=mat('swr',(1,.30,.45),.3);R=emp((0,0,.62),w.body);tor((0,0,0),.40,.13,g,R);[tor((.40*cos(a),.40*sin(a),0),.128,.018,WHT(),R,(0,pi/2,a+pi/2)) for a in[i*pi/3 for i in range(6)]];sph((0,-.50,.20),(.13,.13,.14),mat('dck',(1,.75,.08),.3),R,seg=18);cap((0,-.60,.19),(0,-.70,.18),.035,mat('dcb',(1,.35,.05),.4),R);box((.92,.95,.02),(.60,1.3,.03),mat('twl',(.15,.55,.95),.9),None,bev=.01);[box((.92,.45+.33*i,.038),(.60,.12,.01),WHT(),None,bev=0) for i in range(4)];U=emp((-.95,1.35,0));cap((0,0,0),(0,0,1.75),.03,OAK(),U);lathe([(.02,1.92),(.40,1.80),(.74,1.52),(.72,1.50),(.38,1.76),(.02,1.88)],mat('umb',(.95,.20,.18),.6),U,16);sg=emp((.95,1.9,0));cap((0,0,0),(0,0,1.0),.03,OAK(),sg);box((0,-.04,1.05),(.95,.05,.36),WHT(),sg,bev=.03);text('NO SEA HERE',(0,-.07,1.05),.115,BLK(),sg,ext=.003);T=[(big('ETHIOPIA?',(0,.4,3.02),.33,mat('gdk2',(.0,.30,.08),.5,emit=.3),.02),.08,1.02),(big('0 BEACHES!',(0,.4,3.02),.33,RDK(),.03),1.70,99)]
    def u(p,t): w.pose(la=(.8,.9),ra=(.8,.9),le=.5,re=.5,brow=.6 if t>1 else -.1,look=(.9*sin(t*2.6),0));w.idle(1.);w.mouth('flat');titles(T,t);camh(mix((1.5,-1.4,2.4),(0,-2.7,1.35),ease(p)),(0,.9,1.70),27,t,.007)
    return u
# ================================================================ PLOT TWIST
def g_win():
    W_((.03,.02,.06),.6);floor((.12,.08,.14),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(.74,.36,(.5,.5,.55))))];m=egy((0,.9,.62),0,'grin',.86);g=ibex((.76,.9,.36),-.3,'flat',.70);c=cup(None,.62);C=Conf(60,3,.9);T=[(big('EASY WIN?',(0,.4,3.14),.32,Y_(2.3),.02),.10,1.78),(big('PLOT TWIST.',(.66,.55,2.70),.150,RG(),.02),1.86,99)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.5;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));yes(m);m.idle(1.);m.mouth('flat' if n else 'grin');c.location=(0,.80,2.42+(0 if n else .08*abs(sin(t*9))));cross_(g,look=(-.6,.2) if not n else (0,0),lid=.4);g.idle(1.);g.mouth('smirk' if n else 'flat');titles(T,t);k=ease((t-1.45)/.22);camh(mix(mix((-.6,-2.2,.6),(0,-2.7,1.6),ease(t/1.2)),(.76,-1.30,1.60),k),mix((0,.7,1.84),(.66,.7,1.98),k),27,t,.008)
    return u
def g_gap():
    daysky((.40,.60,.88));box((0,20,-.05),(70,80,.1),mat('gpl',(.58,.44,.20),.95,noise=6),None,bev=0);a=egy((-.35,.5,0),pi,'open',.62);E,ef=flg('eg',None,1.,1.7);E.location=(.45,.55,0);F,ff=flg('et',None,2.0,1.7);F.location=(-.6,15.5,0);w=ibex((.7,15.5,0),0,'smirk',1.5);ln=[box((0,1.6+1.2*i,.012),(.12,.6,.01),mat('tpe',(1,.75,.02),.5,emit=.5),None,bev=0) for i in range(11)];qm=big('?',(-1.7,8.0,1.5),1.3,RDK(),.06);T=[(big('NO SHARED BORDER',(0,1.,2.78),.185,RDK(),.02),.45,1.85),(big('A WHOLE COUNTRY',(0,1.,3.86),.215,RDK(),.02),1.90,99),(big('IN BETWEEN!',(0,1.,3.56),.215,RDK(),.02),2.46,99)]
    def u(p,t): a.pose(la=(.5,.2),ra=(2.5,-.3),le=.4,re=1.6,brow=.6);a.idle(1.);w.pose(la=(.6,.3),ra=(2.8,.2+.3*sin(t*10)),le=.4,re=.2);w.idle(1.);[setattr(f.rotation_euler,'z',.2*sin(t*7+i)) for i,f in enumerate((ef,ff))];[setattr(o,'scale',(1,1,1) if t>1.35+.07*i else (.001,)*3) for i,o in enumerate(ln)];qm.scale=(pops(t,1.95),)*3;titles(T,t);k=ease((t-.9)/1.1);camh(mix((.7,-1.5,1.3),(0,-2.9,3.3),k),mix((0,1.2,1.65),(0,3.6,1.75),k),27,t,.008)
    return u
def g_mtn():
    alps();r=random.Random(1);[peak((-4.+1.15*i,5.4+.6*(i%2),-.1),1.7,3.6+1.3*((i*3)%4)/3,120+i,.72) for i in range(8)];a=egy((0,.6,0),pi,'open',.66);D=sweat(a);T=[(big('AND THEN: MOUNTAINS!',(0,1.2,3.85),.23,RDK(),.03),.45,1.20),(big('GOOD LUCK, BRO!',(0,1.2,3.85),.30,RDK(),.03),1.24,99)]
    def u(p,t): a.root.rotation_euler=(0,0,pi if t<1.2 else pi*(1-ease((t-1.2)/.25)));a.pose(la=(.5,.3) if t<1.2 else (1.3,.95),ra=(.5,.3) if t<1.2 else (1.3,.95),le=.4,re=.4,brow=.8,head=(-.3 if t<1.2 else 0,0,0));a.idle(1.);a.mouth('open');titles(T,t);camh(mix((-.6,-1.7,.4),(0,-3.1,1.25),ease(p)),(0,2.,mix(2.2,2.42,ease(p))),27,t,.010)
    return u
def h_old():
    W_((.035,.022,.012),.7);floor((.22,.12,.05),.4);w=ibex((0,.85,.0),0,'smirk',.98);C=Conf(60,4,.9);c=cup(None,.62);light((-2,-2.6,3),(0,.7,1.4),330,.5,(1,.80,.55));light((2.2,-2,2.4),(0,.7,1.4),150,.5,(1,.65,.4));light((0,3.2,3),(0,.8,1.4),240,.5,(1,.85,.6));bk=emp((0,.20,1.45));box((0,0,0),(1.72,.10,1.25),mat('bkc',(.28,.06,.03),.7),bk,bev=.03);box((0,-.05,0),(1.62,.03,1.15),mat('bkp',(.86,.74,.52),.9,noise=9),bk,bev=.01);box((0,-.07,0),(.015,.01,1.15),OAK(),bk,bev=0);text('1876',(-.40,-.075,.12),.30,BLK(),bk,ext=.003);text('WINNER:',(.40,-.075,.28),.14,BLK(),bk,ext=.003);Q=text('?',(.40,-.075,-.10),.46,mat('ink2',(.60,.02,.02),.6),bk,ext=.003);[box((x,-.07,z),(.55,.008,.012),mat('ink',(.03,.04,.10),.6),bk,bev=0) for x,z in((-.40,-.15),(-.40,-.26),(-.40,-.37))];T=[(big('LAST TIME...?',(0,.05,2.24),.12,WE(1.9),.02),.30,2.42),(big('ETHIOPIA!!',(0,.3,3.24),.34,ETT(),.04),2.46,3.38),(big('+1000 AURA',(0,.3,3.24),.32,Y_(2.4),.03),3.42,99)]
    def u(p,t): o=t>2.44;hid(bk,o);bk.rotation_euler=(-.08,.03*sin(t*2),0);hid(w.root,not o);hid(c,not o);k=.10*abs(sin(t*9))*(t<3.4);w.root.location.z=k;(yes(w) if t<3.4 else cross_(w));w.gl.scale=(1 if t>3.4 else .001,)*3;w.idle(1.);w.mouth('open' if t<3.4 else 'smirk');c.location=(0,.72,2.60+k) if t<3.4 else (.78,.6,.02);(C(t-2.44) if o else C(-9));titles(T,t);a_=mix(-.22,.18,ease((t-2.44)/2.2));camh(mix((.45,-.95,1.7),(0,-2.35,1.55),ease(t/2.3)) if not o else (3.0*sin(a_),.85-3.5*cos(a_),mix(.5,1.5,ease((t-2.44)/2.))),(0,.2,1.62) if not o else (0,.7,1.86),26,t,.006+.08*math.exp(-abs(t-2.5)*8)*(t>2.4))
    return u
def j_quiet():
    """serious part: a clay bowl of water, single drops falling, no jokes"""
    W_((.010,.016,.034),.5,(.03,.04,.08));floor((.07,.055,.045),.5);cl=mat('cly',(.42,.17,.07),.8,noise=9);B=emp((0,.7,0));lathe([(.02,.0),(.22,.0),(.24,.05),(.42,.20),(.50,.36),(.47,.36),(.39,.20),(.02,.08)],cl,B,48);wm=mat('wtr',(.02,.12,.18),.04);cyl((0,0,.27),.435,.012,wm,B,v=60);R=[tor((0,0,.279),1.,.0035,mat('rpl',(.55,.80,.95),.2,emit=.5),B) for _ in range(3)];d_=sph((0,.7,-9),(.026,.026,.036),mat('drp',(.70,.88,1),.05,emit=.6),None,seg=14);light((0,-.6,3.2),(0,.7,.3),210,.12,(.75,.88,1),'SPOT',.34);light((0,-2.6,1.8),(0,1,1),20,.8,(.6,.7,1));T=big('NOBODY WINS',(0,.8,1.80),.235,WE(1.4))
    def u(p,t):
        q=(t+.35)%1.5;z=2.3-2.6*q*q*2.2 if q<.6 else -9;d_.location=(0,.7,z) if z>.28 else (0,.7,-9)
        for i,o in enumerate(R): a=q-.594-.12*i;k=min(1,max(0,a/.8));o.scale=(max(.001,.42*k),max(.001,.42*k),1 if 0<k<1 else .001);hid(o,not(0<k<1))
        T.scale=(pops(t,3.72,5),)*3;camh(mix((.45,-1.0,1.05),(0,-2.2,1.15),ease(p)),mix((0,.7,.35),(0,.9,.98),ease(p)),26,t,.003)
    return u
def m_end():
    ring_();a=egy((-.56,.55,0),.35,'smirk',.98);n=ibex((.56,.55,0),-.35,'smirk',.96);T=[(big('1 VS 1',(0,.3,3.30),.46,Y_(2.3),.03),.50,2.42),(big('WHO YOU GOT?',(0,.3,3.30),.275,Y_(2.3),.02),2.48,99),(big('EGYPT?',(-.50,.3,2.92),.25,EGT()),1.14,99),(big('ETHIOPIA?',(.50,.3,2.92),.185,ETT()),1.90,99)];La=light((-.56,-.8,4.6),(-.56,.6,.6),0,.15,(1,.75,.4),'SPOT',.36);Lb=light((.56,-.8,4.6),(.56,.6,.6),0,.15,(.6,1,.7),'SPOT',.36)
    def u(p,t):
        A=1.10<t<1.84;B=1.84<=t<2.44;La.data.energy=900*A+450*(t>2.44);Lb.data.energy=900*B+450*(t>2.44)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((1.3,-1.6,.5),(0,-2.95,1.7),ease(t/1.1)),(0,.5,mix(1.5,1.88,ease(t/1.1))),26,t,.010)
    return u
CUTS=[(0,a_dam,'cut'),(5.90,b_vs,'whip'),(11.14,b_now,'cut'),(14.38,c_built,'whip'),(17.60,c_river,'cut'),(22.36,d_tank,'whip'),(27.98,e_sky,'whip'),(34.42,f_sea,'whip'),(37.60,f_beach,'cut'),(40.32,g_win,'whip'),(43.10,g_gap,'cut'),(46.20,g_mtn,'cut'),(48.42,h_old,'whip'),(53.86,j_quiet,'black'),(58.54,m_end,'whip')]
END=62.1
