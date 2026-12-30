"""Spain vs. Morocco, a 'who would win?' scenario: the empty rock of 2002, animal mascots, no leaders, no map of the disputed places, no word or joke about people crossing the border."""
import sys,os,importlib.util
def _load(n,p): s=importlib.util.spec_from_file_location(n,os.path.join(os.path.dirname(os.path.abspath(__file__)),p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
du=_load('duel','../duel.py');globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')});_ae=_load('arg_eng','../arg_eng/scenes.py')
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3)
# ================================================================ HOOK
def a_rock():
    s=seaday(.05);b1=boat_(None,.62);b2=boat_(None,.62);b=toro((0,.05,.12),0,'flat',.64);b.root.parent=b1;m=lion((0,.05,.12),0,'flat',.64);m.root.parent=b2;R=islet((0,1.9,.02),.95,4);G_,H,J=goat(None,.36);G_.location=(0,1.75,.34);T=[(big('2 COUNTRIES',(0,.6,2.75),.30,BLK(),.02),.04,1.34),(big('SOLDIERS...',(0,.6,2.75),.30,BLK(),.02),1.38,2.35),(big('OVER A ROCK?!',(0,.6,2.75),.275,RDK(),.04),3.45,4.95),(big('FOR REAL!',(0,.6,2.75),.36,RDK(),.03),4.98,99)]
    def u(p,t):
        s.set(t);k=ease((t-2.9)/.55);w=1.0+.16*(1-ease(t/2.5))
        for e,x,rz,i in((b1,-w,-1.05,0),(b2,w,1.05,1)): e.location=(x,1.0,.05+.03*sin(t*3+i));e.rotation_euler=(.04*sin(t*3+i),.05*sin(t*2.4+i),0)
        for c,rz,i in((b,1.05,0),(m,-1.05,1)):
            o=t>3.85;c.root.rotation_euler=(0,0,rz*(.95 if t<3.0 else .55));(fists(c,t,i) if not o else c.pose(la=(1.0,.7),ra=(1.0,.7),le=1.1,re=1.1,brow=.6,look=(-.5*(1 if i else -1),.2)));c.idle(1.);c.mouth('open' if (o or sin(t*9+i*3)>.2) else 'flat')
        J.rotation_euler=(.25*abs(sin(t*9)),0,.2*sin(t*9));H.rotation_euler=(0,0,.5*sin(t*1.7)*(t>3.6));titles(T,t);hid(G_,t<2.9)
        camh(mix(mix((-.10,-.55,1.05),(.12,-.75,1.05),ease(t/2.8)),(0,-3.2,1.55),k),mix((mix(-.72,.72,ease((t-.9)/.8)),1.0,.98),(0,1.2,1.30),k),27,t,.010+.10*math.exp(-abs(t-3.5)*7))
    return u
def b_vs():
    ring_();a=toro((-.58,.45,0),.4,'flat',.96);m=lion((.58,.45,0),-.4,'flat',.98);T=[(big('SPAIN',(-.52,.3,2.90),.29,SPT()),.05,99),(big('MOROCCO',(.50,.3,2.90),.23,MAT_()),.85,99),(big('WHO WINS?!',(0,.3,3.24),.34,Y_(2.3),.03),2.28,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(m,-1)))];titles(T,t);a_=mix(1.1,0,ease(t/1.9));camh((3.1*sin(a_),.45-3.2*cos(a_),mix(.5,1.7,ease(t/1.9))),(0,.4,1.82),26,t,.012+.05*math.exp(-abs(t-2.4)*8))
    return u
def b_mini():
    room((.10,.045,.03));box((0,.35,.42),(2.3,.9,.84),OAK(),None,bev=.04);tr=emp((0,.12,.86));cyl((0,0,.02),.46,.05,mat('try',(.03,.22,.42),.08),tr,v=48);IS=islet((0,0,.05),.52,4);IS.parent=tr;NAT.update(mns=('bwn',0));n=nat('mns',(0,1.15,0),0,'flat',.98);hair0(n.head,mat('mnh',(.45,.44,.43),.6));L=emp((0,0,0));tor((0,0,0),.23,.03,G(),L,(pi/2,0,0));cap((0,0,-.24),(0,0,-.62),.032,OAK(),L);key3((0,.8,1.5),1.05);T=[(big('JUST A SCENARIO',(0,.3,2.92),.20,WE(1.9),.02),.08,.85),(big('BUT THE ROCK?',(0,.3,2.92),.23,WE(1.9),.02),.88,1.50),(big('2002',(0,.3,2.92),.46,Y_(2.3),.03),1.55,2.26),(big('"A STUPID',(0,.3,3.06),.24,WE(1.9),.02),3.62,4.94),(big('LITTLE ISLAND"',(0,.3,2.76),.22,WE(1.9),.02),4.16,4.94),(big('BRO?!',(0,.3,2.92),.50,RG(),.03),4.97,99)]
    def u(p,t):
        o=t>4.95;z=ease((t-2.3)/.4)*(1-ease((t-4.85)/.12));L.location=mix((.72,-.2,1.05),(.16,-.12,1.42),z);n.pose(la=(.8,.1),ra=(1.75,.10) if not o else (2.0,.8),le=1.1,re=.9 if not o else 1.2,brow=-.2 if not o else .9,head=(.24*(1-o),0,.05*sin(t*3)),look=(0,-.7) if not o else (0,0));n.idle(1.);n.mouth('open' if (2.3<t<4.8 and sin(t*16)>-.1) or o else 'flat');L.rotation_euler=(-.1,.1*sin(t*2),0);titles(T,t)
        k=ease((t-4.85)/.15);camh(mix(mix((-.5,-1.5,1.45),(.0,-2.6,1.95),ease((t-.8)/1.6)),(0,-2.15,1.9),k),mix(mix((0,.2,1.08),(0,.7,1.74),ease((t-.8)/1.4)),(0,.8,1.88),k),27,t,.008+.05*math.exp(-abs(t-1.6)*8))
    return u
def c_city():
    s=seaday(.03);box((0,3.2,.02),(9,4.2,.22),mat('cst_',(.66,.46,.20),.95,noise=8),None,bev=.08);A=casas(None,.62,False,2);A.location=(-.72,1.75,.12);B=casas(None,.62,False,5);B.location=(.62,1.75,.12);F=[flg('es',None,.62,1.5) for _ in(0,1)]
    for (e,f),x in zip(F,(-.95,.40)): e.location=(x,1.45,.12)
    m=lion((0,3.6,.05),0,'smirk',1.55);b=toro((0,.72,.12),0,'flat',.62);bt=boat_(None,.60);T=[(big('2 CITIES',(0,.8,3.42),.34,RDK(),.03),.55,1.15),(big('...IN AFRICA?!',(0,.8,3.42),.29,RDK(),.03),1.20,2.40),(big('"MINE?"',(0,.8,3.42),.36,mat('gdk2',(.0,.30,.08),.5,emit=.3),.02),2.44,3.22),(big('BEEF UNLOCKED!',(0,.8,3.42),.255,RDK(),.03),3.26,99)]
    def u(p,t):
        s.set(t);m.root.location.z=mix(-3.6,.0,ease((t-2.3)/.45));m.pose(la=(1.5,.35) if t<3.3 else (.95,-.55),ra=(1.5,.35) if t<3.3 else (.95,-.55),le=.5 if t<3.3 else 1.7,re=.5 if t<3.3 else 1.7,brow=-.2,look=(.7*sin(t*4),-.7) if t<3.3 else (0,-.7));m.idle(1.);[setattr(f.rotation_euler,'z',.2*sin(t*7+i)) for i,(e,f) in enumerate(F)]
        y=mix(-2.6,.62,ease((t-3.15)/.35));bt.location=(0,y,.06+.02*sin(t*4));b.root.location=(0,y,.16+.02*sin(t*4));b.root.rotation_euler=(0,0,pi);b.pose(la=(2.4,.8+.2*sin(t*17)),ra=(2.4,.8-.2*sin(t*17)),le=.2,re=.2,brow=.9);b.idle(1.);titles(T,t);q=ease((t-2.2)/.4)
        camh(mix(mix((1.7,-.3,3.6),(.3,-1.3,1.6),ease(t/1.9)),(0,-2.9,1.75),q),mix((0,1.7,.55),(0,1.9,1.95),q),28,t,.009+.05*math.exp(-abs(t-3.35)*8))
    return u
# ================================================================ ROUNDS
def d_tank():
    daysky((.42,.60,.86));box((0,20,-.05),(70,60,.1),mat('snd2',(.70,.50,.24),.95,noise=7),None,bev=0);A=tanks(mat('tks',(.10,.17,.07),.5),10,4,0,1.5,.17,.40,.66);B=tanks(mat('tkm',(.60,.40,.16),.6),30,4,0,1.5,.17,.40,.66,2);a=toro((-.66,.15,0),0,'smirk',.62);w=lion((.66,.15,0),0,'flat',.62);sg=shades(w.head,True);sg.location.y=-.04;T=[(big('ROUND 1',(0,.6,2.35),.28,RDK(),.02),.05,1.35),(big('SPAIN: ~300',(0,.6,3.04),.27,RDK(),.03),1.42,2.84),(big('MOROCCO: 3X MORE!',(0,.6,3.04),.205,mat('gdk2',(.0,.30,.08),.5,emit=.3),.03),3.62,5.36),(big('OKAY, LION!',(0,.6,3.04),.29,BLK(),.03),5.40,99)]
    def u(p,t):
        [setattr(e,'location',(-.86+.40*(i%4-1.5)*.92,1.5+.66*(i//4)-4*(1-ease((t-1.35)/.4)),.012*abs(sin(t*25+f)))) for e,f,i in A];[setattr(e,'location',(.86+.40*(i%4-1.5)*.92,1.5+.66*(i//4)+7*(1-ease((t-2.9-.05*(i//4))/.5)),.012*abs(sin(t*25+f)))) for e,f,i in B]
        (yes(a) if 1.4<t<2.9 else a.pose(la=(.4,.2),ra=(2.2,.3) if t>3.6 else (.4,.2),le=.5,re=.4,brow=.8,look=(.9,.1)));a.idle(1.);a.mouth('grin' if t<2.9 else 'open');cross_(w,look=(-.5,0));w.idle(1.);w.mouth('smirk' if t>3.4 else 'flat');sg.scale=(1 if t>4.6 else .001,)*3;titles(T,t);k=ease(t/2.);camh(mix(mix((-1.9,-.8,.32),(0,-3.1,1.7),k),(0,-3.1,2.5),ease((t-2.9)/.7)),mix((-.4,1.6,1.05),(0,1.5,1.42),k),27,t,.012)
    return u
def _cl(n=9): return [sph((0,0,-9),(1,1,1),mat('cl2',(.95,.96,.98),1),None,seg=14) for _ in range(n)]
def _cm(C,t,v=9): [(setattr(o,'location',((-2.2 if i%2 else 2.2)+.5*sin(i*3),9.5-((i*1.7+t*v)%8.5),.3+.25*(i%4))),setattr(o,'scale',(.5,.8,.26))) for i,o in enumerate(C)]
def e_sky():
    W_((.12,.34,.80),1.,(.75,.86,.98));clouds(30,8,5,(.97,.97,.98));light((-4,-5,7),(0,2,1),900,.8,(1,.93,.82));light((3,-3,1),(0,2,1),240,1,(.6,.8,1));C=_cl();J=[(jet(None,.86 if i==0 else .36),(0,1.3,1.05) if i==0 else ((-1 if i%2 else 1)*(.55+.42*((i-1)//2%3)),2.4+.75*((i-1)//2),1.10+.32*((i*5)%4)),i) for i in range(15)];a=toro((0,.10,.16),0,'smirk',.70);sg=shades(a.head,True);sg.location.y=-.02;a.root.parent=J[0][0];T=[(big('ROUND 2',(0,.6,2.96),.36,RDK(),.02),.05,1.55),(big('WAY MORE JETS!',(0,.6,2.96),.255,RDK(),.03),2.10,3.48),(big('+1000 AURA',(0,.6,2.96),.31,mat('gdk',(.75,.38,.0),.4,emit=.5),.03),3.55,99)]
    def u(p,t):
        _cm(C,t);r_=2*pi*ease((t-2.5)/.75)
        for o,(x,y,q),i in J: o.location=(x+.06*sin(t*3+i),y+4*(1-ease((t-.3-.05*i)/.9))*(i>0),q+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i)+(r_ if i==0 else 0),0)
        (cross_(a) if t<3.5 else a.pose(la=(2.85,-.1),ra=(.95,-.4),le=.1,re=1.6,brow=-.3));a.idle(1.);a.mouth('grin' if t>3.5 else 'smirk');sg.scale=(1 if t>3.45 else .001,)*3;titles(T,t);q=ease((t-.2)/1.7);y=ease((t-3.3)/.3);camh(mix(mix((2.6,-1.2,.40),(0,-2.9,1.8),q),(-.25,-1.9,1.55),y),mix((0,1.2,1.66),(0,1.2,1.90),y),27,t,.014)
    return u
def f_sub():
    s=seaday(.05);D=[submarine(None,.62 if i==0 else .42) for i in range(3)];P=[(0,1.7),(-1.15,3.6),(1.15,3.6)];a=toro((0,-.25,.74),0,'grin',.86);a.root.parent=D[0];F=[sph((0,0,-9),.08,mat('spl',(.80,.92,1),.3,emit=.2),None,seg=8) for _ in range(22)];r=random.Random(4);V=[(r.uniform(-1.2,1.2),r.uniform(-1.4,.6),r.uniform(1.5,3.2)) for _ in F];T=[(big('ROUND 3',(0,.5,1.75),.24,RDK(),.02),.05,1.38),(big('SUBMARINES!',(0,.5,2.80),.30,RDK(),.03),1.88,99)]
    def u(p,t):
        s.set(t)
        for i,(o,(x,y)) in enumerate(zip(D,P)): k=ease((t-1.35-.15*i)/.35);o.location=(x,y-.15*t,mix(-.60 if i==0 else -2.4,.12,k)+.03*sin(t*3+i));o.rotation_euler=(-.5*(1-k)*(t>1.3),.04*sin(t*2+i),0)
        c=t-1.4-0;[(setattr(o,'location',(x*(.5+c),1.6+y,max(-1,v*c-3.*c*c)) if c>0 else (0,0,-9)),setattr(o,'scale',(.028,.028,.045))) for o,(x,y,v) in zip(F,V)];hid(a.root,t<1.42);a.pose(la=(.4,.1),ra=(2.35,-.55),le=.4,re=1.6,brow=-.2);a.idle(1.);titles(T,t);camh(mix((-1.1,-1.6,.42),(0,-2.3,1.25),ease(t/1.6)),mix((0,1.8,.75),(0,1.8,1.62),ease(t/1.6)),27,t,.010+.08*math.exp(-abs(t-1.55)*7))
    return u
def f_zero():
    s=seaday(.04);m=lion((0,.9,-.42),0,'flat',.94);g=mat('swr',(1,.30,.45),.3);R=emp((0,0,.60),m.body);tor((0,0,0),.42,.13,g,R);[tor((.42*cos(a),.42*sin(a),0),.128,.018,WHT(),R,(0,pi/2,a+pi/2)) for a in[i*pi/3 for i in range(6)]];gk=mat('gog',(.05,.35,.85),.3);[tor((d*.145,-.335,.36),.105,.028,gk,m.head,(pi/2,0,0)) for d in(-1,1)];cap((.44,-.10,.20),(.44,-.10,.98),.032,mat('snk',(1,.55,.05),.4),m.head);cap((.10,-.40,.12),(.44,-.10,.18),.030,mat('snk'),m.head);T=[(big('MOROCCO: 0',(0,.4,2.40),.30,RDK(),.03),.58,1.16),(big('COOKED.',(0,.4,2.40),.40,BLK(),.03),1.20,99)]
    def u(p,t): s.set(t);z=ease((t-1.15)/.55);m.root.location.z=-.42+.04*sin(t*4)-.42*z;m.root.rotation_euler=(0,.05*sin(t*3),0);m.pose(la=(1.0,1.1+.2*sin(t*8)),ra=(1.0,1.1-.2*sin(t*8)),le=.3,re=.3,brow=.7);m.idle(1.);m.mouth('flat');titles(T,t);camh(mix((.8,-1.6,1.5),(0,-2.2,1.05),ease(p)),(0,.8,1.26),27,t,.007)
    return u
def f_money():
    W_((.02,.05,.07),.6);floor((.05,.09,.13),.3);g=mat('cng_',(1,.66,.12),.22,.9);cn=lambda x,y,z,r=.17:cyl((x,y,z),r,.055,g,None,bev=.012,v=28);A=[]
    for q,(x0,n) in enumerate(((-.40,3),(.36,1))):
        for j in range(n): A+=[(cn(x0+(j%2)*.42-.21*(n>1)+(.21 if j==2 else 0),1.0+.40*(j//2),-9),.03+.080*i,1.50+.28*j*(q==0)+.02*i) for i in range(14)]
    a=toro((-.74,.0,0),0,'smirk',.58);sg=shades(a.head,True);sg.location.y=-.02;b=lion((.72,.15,0),0,'flat',.60);r=random.Random(5);N=[(box((0,0,-9),(.24,.01,.12),mat('nte',(.10,.45,.16),.7),None,bev=0),r.uniform(-1.2,.5),r.random()*6,r.uniform(0,.5)) for _ in range(22)];key3((0,.7,1.1),1.15);T=[(big('ROUND 4',(0,.6,2.80),.36,Y_(2.3),.02),.05,1.50),(big('~3X MORE!',(0,.6,2.80),.36,SPT(),.03),2.25,3.20),(big('RICH KID!',(0,.6,2.80),.36,Y_(2.4),.03),3.25,99)]
    def u(p,t):
        [setattr(o.location,'z',z+2.5*max(0,1-(t-d)/.22)**2 if t>d else -9) for o,z,d in A];c=t-3.15;[(setattr(o,'location',(x+.12*sin(t*4+f),1.1+.25*sin(f),3.4-1.7*(c-d)) if c>d else (0,0,-9)),setattr(o,'rotation_euler',(t*3+f,.6*sin(t*4+f),f))) for o,x,f,d in N]
        cross_(a);a.idle(1.);a.mouth('grin' if t>2 else 'smirk');sg.scale=(1 if t>3.2 else .001,)*3;b.pose(la=(.3,.1),ra=(1.2,.7),le=.4,re=1.2,brow=.7,look=(-.8,.2));b.idle(1.);titles(T,t);camh(mix((.9,-1.6,.5),(0,-2.7,1.6),ease(t/2.2)),(0,.7,mix(1.15,1.46,ease(t/2.2))),26,t,.009+.04*math.exp(-abs(t-2.3)*8))
    return u
# ================================================================ PLOT TWISTS
def g_win():
    W_((.03,.02,.06),.6);floor((.12,.08,.14),.3);[box((x,.9,h/2),(.72,.7,h),mat('pd%d'%i,c,.4),None,bev=.03) for i,(x,h,c) in enumerate(((0,.62,(.85,.55,.05)),(.76,.36,(.5,.5,.55))))];m=toro((0,.9,.62),0,'grin',.84);g=lion((.78,.9,.36),-.3,'flat',.72);c=cup(None,.62);C=Conf(60,3,.9);T=[(big('EASY WIN?',(0,.4,3.14),.32,Y_(2.3),.02),.10,1.55),(big('HMM...',(.68,.55,2.62),.18,WE(1.9),.02),1.62,2.62),(big('PLOT TWIST.',(.68,.55,2.62),.150,RG(),.02),2.68,99)];key3((0,.8,1.6),1.1)
    def u(p,t):
        n=t>1.55;C(t);m.root.location.z=.62+(0 if n else .08*abs(sin(t*9)));yes(m);m.idle(1.);m.mouth('flat' if n else 'grin');c.location=(0,.80,2.40+(0 if n else .08*abs(sin(t*9))));(g.pose(la=(.95,-.55),ra=(1.9,-.35),le=1.7,re=2.1,brow=-.3,lid=.4,look=(0,.5)) if n else cross_(g,look=(-.6,.2),lid=.4));g.idle(1.);g.mouth('smirk' if n else 'flat');titles(T,t);k=ease((t-1.45)/.22);camh(mix(mix((.6,-2.2,.6),(0,-2.7,1.6),ease(t/1.2)),(.78,mix(-1.45,-1.15,ease((t-1.7)/2)),1.60),k),mix((0,.7,1.84),(.68,.7,1.92),k),27,t,.008)
    return u
def g_nato():
    W_((.10,.13,.20),.8,(.32,.38,.50));clouds(20,8,4,(.30,.33,.40));light((-3,-4,6),(0,1,1),520,.8,(.8,.88,1));light((3,-3,3),(0,1,1),200,.8,(1,.85,.7));box((0,20,-.05),(60,60,.1),mat('wet',(.10,.12,.13),.25),None,bev=0);b=toro((-.62,.8,0),0,'smirk',.80);U=emp((-.62,.72,0));cap((.36,-.25,.62),(.05,0,2.75),.028,STEEL(),U);nb=mat('nbl',(.01,.10,.42),.5,emit=.15);lathe([(.02,2.78),(.30,2.70),(.62,2.50),(.84,2.20),(.82,2.19),(.60,2.46),(.28,2.66),(.02,2.74)],nb,U,28);text('NATO',(-.0,-.80,2.36),.24,WE(1.6),U,ext=.006,rot=(pi/2-.45,0,0));C_=[casas(None,.40,False,i+2) for i in(0,1)];C_[0].location=(.62,.55,0);C_[1].location=(.80,1.75,0);F=[flg('es',None,.45,1.5) for _ in(0,1)];F[0][0].location=(.30,.35,0);F[1][0].location=(.42,1.55,0);r=random.Random(8);W=mat('rn',(.65,.78,.95),.2,emit=.5);R=[(cap((0,0,0),(.02,0,.20),.011,W),r.uniform(-1.8,1.8),r.uniform(-.6,2.6),r.random()) for _ in range(130)];T=[(big('SPAIN: IN NATO',(0,.4,3.24),.235,WE(1.9),.02),.10,1.05),(big('THOSE 2 CITIES?',(0,.4,3.24),.225,WE(1.9),.02),1.10,2.30),(big('NOT AUTOMATICALLY!',(0,.4,3.24),.185,RG(),.03),2.36,3.88),(big('UH OH!',(0,.4,3.24),.46,RG(),.03),3.92,99)]
    def u(p,t):
        for o,x,y,f in R: z=3.6*(1-((t*1.7+f)%1));dry=(x+.62)**2+(y-.72)**2<.66;o.location=(x,y,max(z,2.55) if dry else z)
        o_=t>2.3;b.pose(la=(.5,.2) if not o_ else (2.4,.35),ra=(1.35,.35),le=.6 if not o_ else .3,re=1.4,brow=-.2 if not o_ else .9,look=(0,0) if t<1.05 else (.9,-.4));b.idle(1.);b.mouth('smirk' if not o_ else 'open');[setattr(f.rotation_euler,'z',.35*sin(t*11+i)) for i,(e,f) in enumerate(F)];titles(T,t);k=ease((t-1.0)/.4)*(1-ease((t-2.25)/.3));camh(mix(mix((-1.6,-1.6,.6),(0,-3.0,1.7),ease(t/1.)),(1.1,-1.35,.75),k),mix((0,.7,1.82),(.58,.8,.72),k),28,t,.009+.04*math.exp(-abs(t-2.45)*8))
    return u
def h_cup():
    A=_ae.stad(False,60);C=_ae.Crowd(A);a=toro((-.52,.75,0),.25,'grin',.92);m=lion((.52,.75,0),-.25,'grin',.94);g=cup(None,.95);B=_ae.ball_(.17);F=[flg('es',None,.8,1.9),flg('ma',None,.8,1.9)];F[0][0].location=(-1.45,1.6,0);F[1][0].location=(.80,2.0,0);D=Conf(60,6,.9);T=[(big('CRAZIEST PART...',(0,.3,3.05),.225,RDK(),.02),.45,1.38),(big('NEXT WORLD CUP',(0,.3,3.05),.225,NV2(),.03),2.02,3.20),(big('TOGETHER!!',(0,.3,3.05),.34,RDK(),.04),3.25,4.0),(big('AWKWARD!',(0,.3,3.05),.36,BLK(),.03),4.03,99)]
    def u(p,t):
        C(t);w=t>3.98;h=1.42<t<3.98;D(t-3.24 if t>3.24 else -9);j=.10*abs(sin(t*9))*(3.2<t<3.98);g.location=(.0+.05*sin(t*13)*(t>2.0)*(not w),.42,(1.02 if t>1.4 else -3)+j)
        for c,s_,i in((a,1,0),(m,-1,1)):
            c.root.location.z=j;c.pose(la=((1.35,-.35) if h else (.5,.2)),ra=((1.35,-.35) if h else (.5,.2)),le=.5,re=.5,brow=(.1 if not w else .5),look=((.6*s_,.1) if h else ((-.9*s_,.3) if w else (0,0))),lid=0 if not w else .2);c.idle(1.);c.mouth('grin' if not w else 'flat')
            c.root.rotation_euler=(0,0,.25*s_ if not w else -.35*s_)
        B.location=(1.0*sin(t*1.1)-.2,.25,.17);B.rotation_euler=(t*4,0,t*5);[setattr(f.rotation_euler,'z',.2*sin(t*7+i)) for i,(e,f) in enumerate(F)];titles(T,t);k=ease(t/1.8);z=ease((t-3.95)/.2);camh(mix(mix((-1.3,-1.4,3.7),(0,-3.0,1.5),k),(0,-2.7,1.75),z),mix((0,.8,.9),(0,.8,1.62),k),27,t,.009+.05*math.exp(-abs(t-3.3)*8)*(1-z))
    return u
def j_quiet():
    """serious part: two shores with lit windows across a narrow strait at night, one small light crossing; no jokes"""
    s=night_();gr=mat('shr',(.035,.040,.045),.95,noise=8);[box((d*2.5,3.2,.0),(2.9,5.4,.34),gr,None,bev=.10) for d in(-1,1)];A=casas(None,.80,True,2,12);A.location=(-1.62,2.6,.16);B=casas(None,.80,True,6,12);B.location=(1.62,2.6,.16);ln=emp((0,0,0));sph((0,0,.16),(.05,.05,.07),mat('lnt',(1,.72,.32),.4,emit=8),ln,seg=14);sph((0,0,.03),(.13,.09,.05),OAK(),ln,seg=16);lp=bpy.data.lights.new('lp','POINT');lp.energy=5;lp.color=(1,.65,.3);lp.shadow_soft_size=.05;lo=bpy.data.objects.new('lp',lp);lib.S.collection.objects.link(lo);lo.parent=ln;lo.location=(0,0,.28);[light((x,1.0,2.4),(x,2.6,.5),26,.3,(1,.70,.40)) for x in(-1.6,1.6)];T=[(big('14 KILOMETERS',(0,1.2,2.55),.20,WE(1.4),.02),.35,2.60),(big('NOBODY WINS',(0,1.2,2.55),.235,WE(1.4),.02),4.86,99)]
    def u(p,t): s.set(t*.6);ln.location=(mix(-.75,.75,ease(p)),2.0,.06+.02*sin(t*1.6));titles(T,t);camh(mix((0,-2.6,1.9),(0,-1.9,1.35),ease(p)),mix((0,2.0,1.25),(0,2.0,1.35),ease(p)),28,t,.003)
    return u
def m_end():
    ring_();a=toro((-.58,.55,0),.35,'smirk',.96);n=lion((.58,.55,0),-.35,'smirk',.98);T=[(big('1 VS 1',(0,.3,3.30),.46,Y_(2.3),.03),.50,1.90),(big('WHO YOU GOT?',(0,.3,3.30),.275,Y_(2.3),.02),1.96,99),(big('SPAIN?',(-.52,.3,2.92),.26,SPT()),1.12,99),(big('MOROCCO?',(.50,.3,2.92),.21,MAT_()),1.52,99)];La=light((-.58,-.8,4.6),(-.58,.6,.6),0,.15,(1,.8,.4),'SPOT',.36);Lb=light((.58,-.8,4.6),(.58,.6,.6),0,.15,(1,.6,.5),'SPOT',.36)
    def u(p,t):
        A=1.08<t<1.48;B=1.48<=t<1.94;La.data.energy=900*A+450*(t>1.94);Lb.data.energy=900*B+450*(t>1.94)
        for i,(c,on,d) in enumerate(((a,A,1),(n,B,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((-1.3,-1.6,.5),(0,-2.95,1.7),ease(t/1.)),(0,.5,mix(1.5,1.88,ease(t/1.))),26,t,.010)
    return u
CUTS=[(0,a_rock,'cut'),(5.57,b_vs,'whip'),(8.56,b_mini,'cut'),(14.44,c_city,'whip'),(18.85,d_tank,'whip'),(25.87,e_sky,'whip'),(31.34,f_sub,'whip'),(33.94,f_zero,'cut'),(35.67,f_money,'whip'),(40.12,g_win,'whip'),(43.98,g_nato,'cut'),(48.86,h_cup,'whip'),(53.80,j_quiet,'black'),(60.12,m_end,'whip')]
END=63.6
