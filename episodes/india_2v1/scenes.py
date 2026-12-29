"""Viewer request: India vs. Pakistan + Bangladesh. Cast = national animals (Bengal tiger twice, markhor); no leaders, no religious signs, no close map of the disputed border.
Real fights cost real lives in this region: that part is serious, short and without figures; the 'fight' itself is settled with cricket."""
import sys,os,math,importlib.util
_sp=importlib.util.spec_from_file_location('usch',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../usa_china/scenes.py'));uc=importlib.util.module_from_spec(_sp);_sp.loader.exec_module(uc)
globals().update({k:v for k,v in vars(uc).items() if not k.startswith('__')})
OR_=(.92,.36,.03);GN_=(.02,.36,.12);PG_=(.02,.26,.10)
GNT=lambda:mat('gnt',(.10,.95,.38),.4,emit=2.2);ORT=lambda:mat('ort',(1,.42,.05),.4,emit=2.6);TLT=lambda:mat('tlt',(.60,1,.75),.4,emit=2.0)
def _beast(loc,rz,mood,scale,fur,face):
    c=Char(loc,rz,'plain',mood,scale,suit=fur);H=c.head
    for o in c.root.children_recursive:
        if o.type in('MESH','CURVE'):
            for i,q in enumerate(o.data.materials):
                if q and q.name=='skin': o.data.materials[i]=fur
    for o in list(H.children):
        if o.type=='MESH' and ((Vector(o.location)-Vector((0,-.35,.29))).length<.01 or abs(abs(o.location.x)-.345)<.002): o.hide_render=True;o.scale=(.001,)*3
    for v in c.mo.values():
        for o in v: o.location.y-=.125
    return c,H
def scarf(c,col,name,dot=None):
    r=mat('scf'+name,col,.8,noise=16);tor((0,-.01,1.17),.155,.050,r,c.body);cap((.09,-.20,1.13),(.13,-.285,.86),.048,r,c.body)
    if dot: sph((.130,-.330,.90),(.036,.014,.036),mat('scd'+name,dot,.6),c.body,seg=14)
def tiger(loc,rz=0,mood='smirk',scale=1.05,col=OR_,name='in',dot=(.95,.95,.95),gl=False):
    """Bengal tiger: orange, dark stripes, white muzzle"""
    f=mat('tgr',(.88,.33,.045),.92,noise=22);w=FW();k=BK();c,H=_beast(loc,rz,mood,scale,f,w);band(c,.55,.98,w)
    [sph((d*.075,-.285,.185),(.125,.115,.105),w,H,seg=28) for d in(-1,1)];sph((0,-.24,.10),(.15,.12,.08),w,H,seg=20);sph((0,-.405,.262),(.062,.040,.040),mat('tns',(.55,.14,.13),.35),H,seg=20)
    [sph((d*.215,-.215,.50),(.095,.07,.07),w,H,seg=20) for d in(-1,1)]
    [(sph((d*.250,.03,.69),(.115,.065,.115),f,H,seg=22),sph((d*.250,-.025,.69),(.068,.030,.068),w,H,seg=16)) for d in(-1,1)]
    P=lambda a,z,r=1.0:(.357*r*sin(a)*math.sqrt(max(0,1-((z-.36)/.375)**2)),-.327*r*cos(a)*math.sqrt(max(0,1-((z-.36)/.375)**2)),z)
    for a,b,z0,z1 in((-.02,.02,.60,.70),(-.30,-.10,.64,.69),(.30,.10,.64,.69)): tube([P(a+(b-a)*i/4,z0+(z1-z0)*i/4,1.01) for i in range(5)],.020,k,H)
    for d in(-1,1):
        for z,l in((.20,.55),(.31,.62),(.43,.55)): tube([P(d*(1.02+l*i/4),z+.045*sin(i/4*pi),1.012) for i in range(5)],.019,k,H)
        [cap((d*.13,-.385,.185+.028*j),(d*.33,-.36,.165+.055*j),.0045,w,H) for j in(0,1)]
    for q,z in((c.arm,-.10),(c.arm,-.19),(c.elb,-.10)): [tor((0,0,z),.074,.016,k,e) for e in q]
    for d in(-1,1):
        for z in(.68,.82,.95): tube([(d*_rad(z)*1.03*sin(a),-_rad(z)*.86*cos(a),z+.02*sin(a*3)) for a in(1.0,1.2,1.4,1.6,1.8)],.018,k,c.body)
    tube([(0,.22,.55),(.10,.42,.50),(.26,.50,.62),(.32,.48,.82)],.045,f,c.body);sph((.325,.475,.86),.060,k,c.body,seg=14)
    scarf(c,col,name,dot);c.gl=shades(H,gl);c.gl.location.y=-.03;return c
bang=lambda loc,rz=0,mood='smirk',scale=.86,gl=False:tiger(loc,rz,mood,scale,GN_,'bd',(.80,.04,.06),gl)
def markhor(loc,rz=0,mood='smirk',scale=.98,gl=False):
    """Pakistan's national animal: wild goat with corkscrew horns and a long beard"""
    f=mat('mkh',(.50,.33,.18),.95,noise=24);w=mat('mkw',(.86,.80,.70),.95,noise=24);hn=mat('mhn',(.16,.10,.06),.55);c,H=_beast(loc,rz,mood,scale,f,w)
    sph((0,-.25,.20),(.195,.19,.165),w,H,seg=30);[sph((d*.055,-.425,.275),(.020,.012,.015),BLK(),H,seg=10) for d in(-1,1)];sph((0,-.41,.285),(.095,.045,.045),mat('mns',(.42,.26,.17),.6),H,seg=20)
    [sph((d*.41,.04,.42),(.155,.05,.070),f,H,rot=(0,d*.45,0),seg=20) for d in(-1,1)]
    for i in range(9): a=-.9+.225*i;tube([(.15*sin(a),-.27*cos(a)-.02,.10),(.12*sin(a),-.30*cos(a),-.06),(.05*sin(a),-.29,-.24-.05*cos(a*2))],.036,w,H)
    for d in(-1,1):
        Q=[]
        for i in range(37): s=i/36;a=s*2*pi*2.1;r=.062*(1-s*.55);Q.append((d*(.12+.26*s+r*cos(a)),.02+.10*s+r*sin(a),.66+.80*s))
        T=tube(Q,.062,hn,H);sp=T.data.splines[0]
        pts=sp.bezier_points if len(sp.bezier_points) else sp.points
        for i,q in enumerate(pts): q.radius=1.05-.80*i/(len(pts)-1)
    sph((0,-.16,.70),(.15,.11,.09),w,H,seg=18);scarf(c,PG_,'pk',(.95,.95,.95));c.gl=shades(H,gl);c.gl.location.y=-.03;return c
def pig_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;g=mat('pg1',(.36,.40,.47),.7);h=mat('pg2',(.10,.30,.24),.35,.2);sph((0,.06,.24),(.19,.27,.19),g,e);sph((0,-.10,.42),(.115,.12,.15),h,e);H=emp((0,-.14,.60),e);sph((0,0,0),(.125,.125,.125),g,H);cyl((0,-.155,-.02),.034,.10,mat('bk',(.85,.55,.18),.5),H,(pi/2,0,0),v=14,r2=.006);[(sph((d*.075,-.085,.035),(.042,.034,.046),mat('eyew',(.95,.95,.95),.12),H,seg=14),sph((d*.080,-.117,.035),.020,BLK(),H,seg=10)) for d in(-1,1)]
    [sph((d*.18,.08,.25),(.05,.22,.13),mat('pg3',(.24,.27,.33),.7),e,seg=18) for d in(-1,1)];box((0,.38,.22),(.16,.26,.035),mat('pg3'),e,bev=.012);[(cap((d*.07,0,.10),(d*.07,-.01,.0),.014,mat('pft',(.80,.25,.18),.5),e),box((d*.07,-.04,.005),(.07,.12,.012),mat('pft'),e,bev=.004)) for d in(-1,1)];return e,H
def bat(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;box((0,0,.45),(.18,.07,.72),mat('btw',(.80,.60,.34),.5,noise=8),e,bev=.03);cap((0,0,-.16),(0,0,.12),.030,BLK(),e);return e
def tp(c,sit=None): pass
# ================================================================ HOOK
def a_jail():
    """pigeon behind bars"""
    W_((.02,.025,.04),.5);floor((.16,.16,.18),.7);box((0,2.0,1.4),(6,.1,4),mat('jwl',(.20,.22,.25),.9,noise=10),None,bev=0);box((0,1.0,.30),(1.1,.6,.10),OAK(),None,bev=.02);e,H=pig_(None,1.55);e.location=(0,.95,.35);B=[cap((-.95+.27*i,0,-.1),(-.95+.27*i,0,3.2),.032,DST()) for i in range(8)];[cap((-1.4,0,z),(1.4,0,z),.04,DST()) for z in(.20,2.45)];T=big('LOCKED UP',(0,-.07,1.98),.125,RG(),.008);light((-1.4,-1.6,3.2),(0,.9,.9),230,.25,(1,.90,.70),'SPOT',.7);light((1.6,1.2,2.9),(0,.9,.9),90,.4,(.5,.65,1));light((0,-3,1.6),(0,.9,.9),60,.8,(.9,.95,1))
    def u(p,t): H.rotation_euler=(.10*sin(t*5),0,.55*(1 if sin(t*4.2)>0 else -1)*ease(t/.15));H.location.y=-.14-.05*abs(sin(t*9));e.location.z=.35+.03*abs(sin(t*8));grow(T,t,.82);camh(mix((.35,-1.5,1.3),(0,-2.0,1.5),ease(p)),(0,.9,mix(1.05,1.45,ease(p))),26,t,.008+.05*math.exp(-abs(t-.82)*12))
    return u
def a_spy():
    room((.05,.07,.12));e,H=pig_(None,1.7);e.location=(0,.45,.45);cyl((0,.45,.22),.42,.45,mat('pst',(.35,.05,.06),.6),None,bev=.03);k=BLK();cyl((0,0,.10),.20,.02,k,H,bev=.006);cyl((0,0,.17),.115,.13,k,H,bev=.03);[sph((d*.068,-.118,.035),(.055,.018,.042),mat('lens',(.006,.006,.008),.06),H,seg=16) for d in(-1,1)];cap((-.03,-.13,.045),(.03,-.13,.045),.007,mat('lens'),H);box((0,-.02,-.20),(.07,.03,.05),RED(),H,bev=.01);tg=tag('AGENT 001',None,.9,(0,-.12,.30),1.1);T=big('A SPY?!',(0,.4,2.42),.42,Y_(2.3));key3((0,.4,1.1),.95)
    def u(p,t): H.rotation_euler=(.12*sin(t*8),0,.35*sin(t*3));e.rotation_euler=(0,0,.12*sin(t*2.5));grow(T,t,.15);camh(mix((-.4,-1.6,1.0),(.1,-2.1,1.35),ease(p)),(0,.45,mix(1.35,1.45,p)),26,t,.010)
    return u
def a_pak():
    room((.03,.16,.09));m=markhor((0,.75,0),0,'flat',.95);e,H=pig_(m.root,.55);e.location=(.36,-.02,1.02);T=big('?!',(-.62,.5,2.50),.46,Y_(2.3));key3((0,.5,1.4),.95)
    def u(p,t): m.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=.4,look=(.6,0));m.idle(1.);H.rotation_euler=(0,0,.5*sin(t*6));grow(T,t,.2);camh(mix((.3,-2.2,1.4),(0,-2.3,1.6),ease(p)),(0,.6,1.68),26,t,.008)
    return u
def a_beef():
    """a tower of files: the drama so far"""
    room((.22,.05,.05));cyl((0,.6,.15),.95,.30,OAK(),None,bev=.03);z=.30;L=[];r=random.Random(2);cc=((.70,.10,.06),(.08,.25,.55),(.75,.48,.05),(.05,.38,.18),(.40,.10,.42))
    for i in range(8):
        e=emp((0,.6,z),None,(0,0,r.uniform(-.16,.16)));m=mat('fld%d'%(i%5),cc[i%5],.6);box((0,0,.10),(1.02,.72,.155),PAP(),e,bev=.004);[box((0,0,h),(1.08,.76,.022),m,e,bev=.005) for h in(.012,.188)];box((0,-.375,.10),(1.08,.022,.19),m,e,bev=.005);text('DRAMA VOL. %d'%(i+1),(0,-.392,.10),.115,WE(1.4),e,ext=.003);L.append((e,z,.10+.11*i));z+=.203
    T=big('CRAZY WORK',(0,.5,2.45),.29,RG());key3((0,.6,1.),1.05)
    def u(p,t): [setattr(o,'location',(.012*sin(t*9+zz*4)*zz,.6,zz+3.0*(1-ease((t-d)/.20)))) for o,zz,d in L];grow(T,t,.86);camh(mix((.5,-2.0,.7),(0,-2.5,1.5),ease(p)),(0,.6,mix(.8,1.35,ease(p))),26,t,.008)
    return u
def b_ask():
    """comment bubble from the audience"""
    room((.05,.10,.26));e=emp((0,.35,1.62));box((0,0,0),(1.72,.05,.78),mat('cbw',(.93,.94,.97),.5),e,bev=.09);sph((-.62,-.05,.15),(.12,.03,.12),mat('cbp',(.20,.42,.95),.5),e,seg=20);k=mat('ink',(.03,.04,.10),.6);text('INDIA VS',(.14,-.04,.14),.155,k,e,ext=.003);text('BANGLADESH',(.14,-.04,-.06),.155,k,e,ext=.003);text('+ PAKISTAN?',(.14,-.04,-.25),.155,k,e,ext=.003);T=big('YOU ASKED',(0,.3,2.42),.34,Y_(2.3));key3((0,.3,1.6),.9)
    def u(p,t): e.scale=(pops(t,.02,8),)*3;e.rotation_euler=(0,.03*sin(t*6),0);grow(T,t,.25);camh((0,mix(-2.3,-1.95,p),1.72),(0,.35,1.85),26,t,.006)
    return u
def b_ring():
    ring_();a=tiger((0,.95,0),0,'flat',1.12);m=markhor((-.68,.45,0),.6,'flat',.80);b=bang((.68,.45,0),-.6,'flat',.78);T=big('1 VS 2',(0,.7,2.92),.56,Y_(2.4),.03);N=[big('INDIA',(0,.85,2.42),.24,ORT())]
    def u(p,t):
        [(q.pose(la=(1.35+.15*sin(t*9+i),.02),ra=(1.35-.15*sin(t*9+i),.02),le=1.5,re=1.5,brow=-.55,lid=.2,look=(l,0)),q.idle(1.),setattr(q.root.location,'z',.05*abs(sin(t*7+i)))) for i,(q,l) in enumerate(((a,.8*sin(t*3)),(m,.4),(b,-.4)))]
        hid(m.root,t<.75);hid(b.root,t<1.60);m.root.location.x=-.68-1.2*(1-ease((t-.75)/.25));b.root.location.x=.68+1.2*(1-ease((t-1.60)/.25));grow(N[0],t,.05);grow(T,t,2.22);camh(mix((.2,-2.2,1.2),(0,-3.05,1.65),ease(t/1.8)),(0,.6,1.66),26,t,.012+.05*(math.exp(-abs(t-1.0)*12)+math.exp(-abs(t-1.85)*12)))
    return u
# ================================================================ FIGHTERS
def card(c,col): return c
def d_ind():
    room((.34,.14,.03));a=tiger((0,.6,0),0,'smirk',1.05);T=big('INDIA',(0,.4,2.72),.46,ORT(),.03);Q=big('NATIONAL ANIMAL',(0,.4,2.36),.17,WE(1.6));key3((0,.5,1.3),1.05)
    def u(p,t): f=ease((t-.75)/.2);a.pose(la=(mix(.9,2.7,f),.25),ra=(mix(.9,2.7,f),.25),le=mix(1.7,.5,f),re=mix(1.7,.5,f),brow=-.45);a.idle(1.);a.mouth('open' if t>1.45 else 'smirk');grow(T,t,.88);grow(Q,t,1.45);camh(mix((.6,-1.7,.8),(0,-2.45,1.4),ease(p)),(0,.5,mix(1.45,1.62,p)),26,t,.010+.04*math.exp(-abs(t-.8)*10))
    return u
def d_ban():
    room((.03,.20,.12));a=bang((0,.6,0),0,'smirk',1.0);T=big('BANGLADESH',(0,.4,2.72),.26,GNT(),.03);Q=big('NATIONAL ANIMAL',(0,.4,2.42),.17,WE(1.6));key3((0,.5,1.3),1.05)
    def u(p,t): a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=.35 if t>.8 else -.3,look=(.8*sin(t*4),0));a.idle(1.);grow(T,t,.04);grow(Q,t,.8);camh(mix((-.5,-1.8,.9),(0,-2.4,1.4),ease(p)),(0,.5,mix(1.4,1.6,p)),26,t,.010)
    return u
def d_copy():
    """copy machine flash: two pointing tigers"""
    room((.16,.10,.30));a=tiger((-.52,.6,0),.45,'open',.98);b=bang((.52,.6,0),-.45,'open',.98);T=big('COPY',(-.48,.4,2.62),.34,ORT());Q=big('PASTE',(.48,.4,2.62),.34,GNT());L=light((0,-1.5,2.),(0,.6,1.2),0,1.2,(.9,.95,1));key3((0,.5,1.3),1.)
    def u(p,t):
        a.pose(ra=(1.5,.35),re=.15,la=(.2,.1),brow=.55,look=(.5,0));b.pose(la=(1.5,.35),le=.15,ra=(.2,.1),brow=.55,look=(-.5,0));a.idle(1.);b.idle(1.);L.data.energy=900*(math.exp(-abs(t-.50)*14)+math.exp(-abs(t-.98)*14));grow(T,t,.45);grow(Q,t,.93);camh(mix((.3,-2.3,1.3),(0,-2.5,1.5),ease(p)),(0,.5,1.55),26,t,.012)
    return u
def d_goat():
    room((.03,.16,.09));m=markhor((0,.6,0),0,'flat',.98);T=big('PAKISTAN',(0,.35,2.95),.36,TLT(),.03);Q=big('MARKHOR',(0,.35,2.98),.36,Y_(2.3),.03);G_=big('THE G.O.A.T.',(0,.35,2.98),.28,Y_(2.3),.03);key3((0,.5,1.4),1.05)
    def u(p,t):
        w=ease((t-2.70)/.3);m.pose(la=(.2,.12),ra=(.2,.12),brow=mix(.2,-.4,w),head=(0,0,.20*sin(t*6)*(1-w)*(t<2.2)),lid=.1);m.idle(1.);m.mouth('flat' if t<1.0 or w>0 or t>2.2 else ('open' if sin(t*20)>0 else 'flat'));T.scale=(pops(t,.15) if t<1.05 else .001,)*3;Q.scale=(pops(t,1.05) if t<2.24 else .001,)*3;grow(G_,t,2.24);k=ease((t-2.70)/.5);camh(mix(mix((-.4,-2.3,1.3),(0,-2.6,1.5),ease(t/1.2)),(.35,-2.0,2.25),k),mix((0,.5,1.68),(0,.6,2.12),k),26,t,.007)
    return u
def d_laugh():
    W_((.006,.007,.012),.4);floor((.10,.10,.13),.5);m=markhor((0,.6,0),0,'flat',.98);light((0,-.5,4.6),(0,.6,1.2),700,.2,(1,.94,.82),'SPOT',.45);light((-1.8,-2.2,1.6),(0,.6,1.5),60,.4,(.4,.9,.6))
    def u(p,t): m.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.6,lid=.42);m.idle(1.);camh((0,mix(-1.35,-.85,ease(p)),1.72),(0,.5,1.74),26,t,.003)
    return u
def d_boss():
    W_((.03,.006,.010),.6);floor((.10,.03,.03),.3);m=markhor((0,.9,0),0,'smirk',1.15,True);r=random.Random(5);F=[(sph((0,0,-9),r.uniform(.012,.03),mat('emb',(1,.32,.05),.4,emit=7),None,seg=6),r.uniform(-1.6,1.6),r.uniform(-.2,2.2),r.random(),r.uniform(.5,1.1)) for _ in range(60)];light((0,2.8,1.2),(0,.9,1.2),900,.8,(1,.16,.05));light((-2,-2.2,3),(0,.8,1.4),260,.4,(1,.80,.60));light((2.2,-1.8,1.4),(0,.8,1.4),140,.4,(1,.30,.15));T=big('FINAL BOSS',(0,.4,3.02),.38,RG(),.03);hb=emp((0,.35,.38));box((0,.01,0),(1.44,.04,.17),BLK(),hb,bev=.02);b=box((0,-.02,0),(1.36,.04,.10),mat('hbr',(1,.05,.03),.4,emit=2.2),hb,bev=.01)
    def u(p,t):
        m.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.55,head=(-.10,0,0));m.idle(1.);[setattr(o,'location',(x+.12*sin(t*3+f*9),y,3.2*((f+t*v*.5)%1))) for o,x,y,f,v in F];k=ease((t-.15)/.7);b.scale.x=max(.001,k);b.location.x=-.68*(1-k);grow(T,t,.85);camh(mix((.7,-2.1,.45),(-.1,-2.35,.95),ease(p)),(0,.8,mix(1.55,1.65,p)),27,t,.012+.05*math.exp(-abs(t-.9)*10))
    return u
# ================================================================ ON PAPER
def e_cook():
    """'cooking', literally"""
    room((.34,.14,.03));a=tiger((0,.85,0),0,'grin',1.0);w=mat('chf',(.92,.92,.90),.8);cyl((0,.02,.80),.235,.26,w,a.head,bev=.03);[sph((.17*sin(q),.02+.17*cos(q),.97),.14,w,a.head,seg=18) for q in(0,1.26,2.51,3.77,5.03)];sph((0,.02,1.02),.17,w,a.head,seg=18);box((0,.25,.40),(2.2,.55,.80),DST(),None,bev=.03);pn=emp((0,.22,.92));lathe([(.02,0),(.27,.0),(.33,.10),(.31,.10),(.25,.02),(.02,.02)],mat('pan',(.03,.03,.035),.35,.5),pn,32);cap((.30,0,.06),(.68,-.05,.10),.028,BLK(),pn);A=[sph((0,0,-9),(.055,.055,.03),mat('eg%d'%(i%3),((1,.70,.06),(.80,.10,.05),(.20,.60,.12))[i%3],.5),None,seg=12) for i in range(9)];F=[sph((0,0,0),(.05,.05,.09),mat('fl_',(1,.35,.05),.4,emit=7),None,seg=10) for _ in range(7)];T=big('COOKING',(0,.4,2.86),.40,ORT(),.03);key3((0,.5,1.3),1.05)
    def u(p,t):
        z=.92+.08*abs(sin(t*7));pn.location.z=z;pn.rotation_euler=(.12*sin(t*7),0,0);[setattr(o,'location',(.16*sin(i*2.2),.22+.13*cos(i*2.2),z+.06+.55*abs(sin(t*7+.25*i)))) for i,o in enumerate(A)];[(setattr(o,'location',(-.24+.08*i,.20,.86+.02*sin(t*20+i))),setattr(o,'scale',(.045,.045,.07+.03*sin(t*23+i*2)))) for i,o in enumerate(F)];a.pose(la=(1.1+.2*sin(t*7),.05),ra=(1.1+.2*sin(t*7),.05),le=.9,re=.9,brow=-.35,head=(0,.08*sin(t*7),0));a.idle(1.);grow(T,t,1.15);camh(mix((.6,-2.0,1.3),(0,-2.5,1.6),ease(p)),(0,.5,1.66),26,t,.010)
    return u
def e_sold():
    """one pawn = 100,000 active soldiers: 13+ against 9"""
    W_((.02,.03,.055),.7);floor((.12,.15,.22),.5);A=[]
    for i in range(13): A.append((pawn('o',(-1.0+.21*(i%4),.2+.30*(i//4),0),.72),.05+.055*i))
    for i in range(9): A.append((pawn('g',(.26+.22*(i%3),.2+.30*(i//3),0),.72),1.95+.07*i))
    T=[big('INDIA',(-.62,1.6,2.12),.26,ORT()),big('1.3 M+',(-.62,1.6,1.76),.30,ORT()),big('BOTH',(.58,1.6,2.12),.26,GNT()),big('< 1 M',(.58,1.6,1.76),.30,GNT())];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),190,.5,(.5,.7,1))
    def u(p,t): [setattr(o,'scale',(.72*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];[grow(o,t,d) for o,d in zip(T,(.08,.30,1.90,2.95))];camh(mix((-.6,-2.0,1.4),(0,-2.35,1.75),ease(t/2.0)),(mix(-.3,0,ease(t/2.0)),.9,.98),25,t,.007)
    return u
def e_car():
    W_((.26,.42,.66),1.,(.95,.76,.56));w=Sea(cy=9,w=40,d=40,amp=.09);clouds(28,8,5,(.95,.92,.92));A=[carrier(None,.52),carrier(None,.52)];a=tiger((.15,-.25,.62),0,'grin',.62,gl=True);a.root.parent=A[0];a.loc=(.15,-.25,.62);D=emp((0,0,0));y=mat('dky',(1,.66,.03),.35);sph((0,0,.10),(.20,.24,.14),y,D);sph((0,-.13,.32),.125,y,D);sph((0,-.26,.31),(.07,.07,.028),mat('dko',(1,.28,.02),.4),D);[sph((d*.055,-.225,.36),.022,BLK(),D,seg=10) for d in(-1,1)];T=[big('2',(-.45,2.0,2.72),.62,ORT(),.03),big('0',(.55,2.0,2.72),.62,GNT(),.03)];light((-5,-5,7),(0,3,1),1050,.8,(1,.89,.70));light((4,-3,3),(0,3,1),250,1,(.5,.7,1))
    def u(p,t): w.set(t);[(setattr(o,'location',(x+.10*t,yy,.05+.04*sin(t*2+i))),setattr(o,'rotation_euler',(.015*sin(t*1.7+i),0,-.55))) for i,(o,x,yy) in enumerate(((A[0],-.55,2.4),(A[1],-.35,4.3)))];a.pose(la=(.6,.62),ra=(2.75,.15),le=1.75,re=.25);a.idle(1.);a.root.rotation_euler=(0,0,.55);k=ease((t-1.25)/.35);D.location=(.62,1.15,mix(-.6,.06,k)+.03*sin(t*5));D.rotation_euler=(.06*sin(t*4),.10*sin(t*5),.3);grow(T[0],t,.88);grow(T[1],t,1.50);camh(mix((.5,-1.8,1.0),(0,-2.2,1.45),ease(p)),(0,2.2,1.42),26,t,.012)
    return u
def e_easy():
    daysky((.30,.52,.90));lawn();a=tiger((0,.6,0),0,'grin',1.0,gl=True);C=Conf(50,5,.6);T=big('EASY DUB?',(0,.5,2.66),.36,Y_(2.3))
    def u(p,t): a.pose(la=(1.55,-.9+.2*sin(t*15)),ra=(1.55,-.9-.2*sin(t*15)),le=1.6,re=1.6,head=(0,.12*sin(t*10),0));a.idle(1.);a.root.location.z=.10*abs(sin(t*10));a.root.rotation_euler.z=.25*sin(t*7);C(t);grow(T,t,.05);camh(mix((.5,-2.1,1.0),(0,-2.4,1.5),ease(p)),(0,.5,1.58),26,t,.014)
    return u
def e_nope():
    room((.03,.16,.09));m=markhor((-.42,.65,0),.25,'smirk',.88,True);b=bang((.46,.65,0),-.25,'smirk',.86,True);T=big('NAH.',(0,.4,2.62),.50,RG());key3((0,.5,1.4),.95)
    def u(p,t): [(q.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,head=(0,0,.28*sin(t*9))),q.idle(1.)) for q in(m,b)];grow(T,t,.26);camh(mix((-.2,-2.4,1.5),(0,-2.2,1.55),p),(0,.5,1.60),26,t,.006)
    return u
# ================================================================ MIDDLE SEAT
def f_seat():
    W_((.05,.06,.09),.7);sm=mat('sts',(.06,.13,.32),.85);wl=mat('cbn',(.72,.74,.78),.6);box((0,2.0,1.5),(6,.1,4),wl,None,bev=0);[(box((x,1.93,1.92),(.34,.06,.46),mat('wnf',(.55,.57,.62),.5),None,bev=.10),box((x,1.89,1.92),(.25,.03,.36),mat('sky_',(.45,.70,1),.4,emit=1.3),None,bev=.08)) for x in(-1.1,-.36,.38,1.12)];box((0,1.2,-.05),(6,5,.1),mat('crp',(.07,.08,.13),.95),None,bev=0)
    for x in(-.66,0,.66): box((x,.98,.36),(.60,.62,.26),sm,None,bev=.08);box((x,1.28,.92),(.58,.20,1.20),sm,None,bev=.09)
    [box((x,.80,.66),(.07,.56,.06),DST(),None,bev=.02) for x in(-.99,-.33,.33,.99)]
    m=markhor((-.68,.86,.02),0,'grin',.80);a=tiger((0,.86,.02),0,'sad',.84);b=bang((.68,.86,.02),0,'grin',.80);Q=[m,a,b];D=sweat(a);T=[big('PAKISTAN',(-.42,.3,2.30),.125,TLT()),big('BANGLADESH',(.42,.3,2.30),.108,GNT()),big('MIDDLE SEAT',(0,.3,2.60),.265,RG())];light((-1.4,-2.6,3.4),(0,.8,1.2),300,.5,WARM);light((1.9,-2,2.4),(0,.8,1.2),170,.5,(.6,.75,1))
    def u(p,t):
        s=ease((t-3.75)/.2)
        for i,q in enumerate(Q):
            if i==1: q.pose(la=(.5,-.35),ra=(.5,-.35),le=1.9,re=1.9,brow=.55,look=(.9*sin(t*4),0),head=(0,0,.25*sin(t*4)))
            else: d=1 if i==0 else -1;w=.18*s*sin(t*16+i);q.pose(la=(1.0,.15+(.45*s if i==2 else 0)),ra=(1.0,.15+(.45*s if i==0 else 0)),le=1.0,re=1.0,brow=-.3,head=(0,d*(.10*s)+w*.3,d*.35),look=(d*.7,0))
            q.idle(1.);[setattr(l.rotation_euler,'x',-1.45) for l in q.leg];q.root.location.x=(-.68,0,.68)[i]+(.10*s*(1,0,-1)[i])+(.015*s*sin(t*30) if i==1 else 0)
        drip(D,t);grow(T[0],t,1.45);grow(T[1],t,2.30);grow(T[2],t,4.55);k=ease((t-3.75)/.4);camh(mix(mix((.4,-2.6,1.6),(0,-2.75,1.55),ease(t/2.8)),(0,-2.05,1.55),k),(0,.9,mix(1.45,1.52,k)),26,t,.007)
    return u
def f_aura():
    room((.10,.06,.16));a=tiger((0,.45,0),0,'sad',1.05);D=sweat(a);T=big('-1000 AURA',(0,.35,2.52),.255,RG(),.03);key3((0,.4,1.5),.75)
    def u(p,t): a.pose(la=(.2,.1),ra=(.2,.1),head=(.10,0,.06*sin(t*3)),brow=.6,look=(0,.2),lid=.35);a.idle(.6);drip(D,t);T.location.z=2.52-.10*ease((t-.6)/.8);grow(T,t,.05);camh((0,mix(-2.1,-1.65,ease(p)),1.62),(0,.4,1.72),26,t,.005)
    return u
# ================================================================ ONE COUNTRY
def g_one():
    room((.10,.12,.20));m=markhor((-.82,.75,0),.35,'smirk',.78);b=bang((.82,.75,0),-.35,'smirk',.78);e=emp((0,.52,1.10));cl=mat('bnn',(.90,.88,.80),.8);box((0,0,0),(1.50,.03,.42),cl,e,bev=.02);text('ONE COUNTRY',(0,-.022,.05),.175,mat('grn2',(.02,.30,.12),.6),e,ext=.003);text('1947 - 1971',(0,-.022,-.13),.115,mat('ink',(.03,.04,.10),.6),e,ext=.003);a=tiger((0,1.05,0),0,'flat',1.0);T=big('INDIA',(0,.9,2.62),.36,ORT());Q=big('WAIT... WHAT?',(0,.4,2.72),.28,Y_(2.3));key3((0,.6,1.2),1.05)
    def u(p,t):
        m.pose(ra=(1.35,.35),re=.2,la=(.2,.1));b.pose(la=(1.35,.35),le=.2,ra=(.2,.1));m.idle(1.);b.idle(1.);k=ease((t-3.85)/.3);e.scale=(pops(t,2.25,8),)*3;e.rotation_euler=(0,.02*sin(t*6),0);a.root.location.z=mix(-2.0,0,k)+.0;a.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=.6,look=(.9*sin(t*4.5),0));a.idle(1.);a.root.location.z=mix(-2.1,.06*abs(sin(t*6)),k);grow(T,t,4.0);Q.scale=(pops(t,.15) if t<3.75 else .001,)*3;camh(mix((.3,-2.5,1.3),(0,-2.8,1.5),ease(p)),(0,.7,1.55),26,t,.008)
    return u
def g_who():
    """office desk with a silly plan"""
    desk_();e=emp((0,.10,.02));box((0,0,0),(1.30,1.20,.012),PAP(),e,bev=0);k=mat('ink',(.03,.04,.10),.6);text('THE PLAN',(0,.46,.012),.14,k,e,(0,0,0),.002)
    for x,s,c_ in((-.42,'A',PG_),(.42,'A',PG_),(0,'B',(.80,.30,.03))): cyl((x,.05,.012),.19 if s=='A' else .21,.012,mat('pln'+s,c_,.6),e,bev=.004,v=30);text(s,(x,.05,.022),.20,WE(1.2),e,(0,0,0),.002)
    X=text('A+',(.30,-.40,.02),.26,RED(),e,(0,0,.2),.003);Y=text('?!',(-.30,-.40,.02),.30,RED(),e,(0,0,-.2),.003);light((.3,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84))
    def u(p,t): X.scale=(1+1.8*max(0,1-(t-.62)*9),)*3 if t>.62 else (.001,)*3;Y.scale=(1+1.8*max(0,1-(t-.30)*9),)*3 if t>.30 else (.001,)*3;camh(mix((.25,-1.6,2.1),(0,-1.25,1.9),ease(p)),(0,.10,.05),27,t,.004+.03*math.exp(-abs(t-.65)*14))
    return u
# ================================================================ SAME POET
def h_poet():
    """two anthem sheets, one pen (no portrait)"""
    desk_();S_=[]
    for d,s,c_ in((-1,'INDIA',(.80,.30,.03)),(1,'BANGLADESH',GN_)):
        e=emp((d*.36,.12,.02),None,(0,0,-d*.10));box((0,0,0),(.64,.92,.012),PAP(),e,bev=0);text(s,(0,.34,.010),.105 if d<0 else .082,mat('an%d'%d,c_,.6),e,(0,0,0),.002);text('ANTHEM',(0,.23,.010),.070,mat('ink',(.03,.04,.10),.6),e,(0,0,0),.002)
        for i in range(5): box((0,.10-.10*i,.009),(.50,.007,.003),mat('ink'),e,bev=0);[sph((-.20+.10*j+.02*(i%2),.115-.10*i+.012*((i*j)%3),.012),(.016,.012,.006),mat('ink'),e,seg=8) for j in range(5)]
        S_.append(e)
    P=emp((0,-.1,.3));cap((0,0,0),(.10,.12,.42),.022,mat('pen',(.05,.06,.20),.3,.3),P);cyl((-.012,-.014,-.03),.004,.07,mat('gold',(1,.6,.15),.2,1),P,r2=.018);X=text('SAME POET',(0,-.47,.05),.17,WE(1.5),None,(0,0,.06),.004);light((.3,-1.2,2.4),(0,.1,0),70,.5,(1,.94,.84))
    def u(p,t): q=(t*.9)%1;d=-1 if t<1.7 else 1;P.location=(d*.36-.20+.40*abs((t*1.6)%2-1),.10-.09*(int(t*1.6)%5),.09);[setattr(e,'scale',(pops(t,.05+.45*i,8),)*3) for i,e in enumerate(S_)];X.scale=(1+1.8*max(0,1-(t-1.55)*8),)*3 if t>1.55 else (.001,)*3;camh(mix((.35,-1.55,1.95),(0,-1.30,1.85),ease(p)),(0,.08,.05),28,t,.004+.03*math.exp(-abs(t-1.6)*14))
    return u
def h_mhm():
    room((.16,.10,.30));a=tiger((-.46,.6,0),.35,'smirk',.96,gl=True);b=bang((.46,.6,0),-.35,'smirk',.92,True);T=big('SAME GUY',(0,.4,2.62),.36,Y_(2.3));key3((0,.5,1.4),1.)
    def u(p,t): [(q.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,head=(.20*abs(sin(t*8)),0,0)),q.idle(1.)) for q in(a,b)];grow(T,t,.42);camh((0,mix(-2.35,-2.15,p),1.5),(0,.5,1.56),26,t,.005)
    return u
# ================================================================ SERIOUS
def i_real():
    """three candles, no jokes"""
    W_((.006,.007,.012),.4);floor((.05,.05,.07),.35);A=[]
    for i,(x,h) in enumerate(((-.36,.42),(0,.58),(.36,.36))):
        cyl((x,.6,h/2),.10,h,mat('cdl',(.88,.84,.74),.6),None,bev=.015);cap((x,.6,h),(x,.6,h+.05),.007,BLK());f=sph((x,.6,h+.11),(.030,.030,.075),mat('flm',(1,.52,.12),.4,emit=9),None,seg=12);A.append((f,light((x,.55,h+.16),(x,.6,0),16,.06,(1,.58,.22)),x,h,i))
    light((0,-2.4,1.8),(0,.6,.3),16,.8,(.6,.7,1))
    def u(p,t):
        for f,L,x,h,i in A: q=.5+.5*sin(t*9+i*2)*sin(t*5.3+i);f.scale=(.030,.030,.068+.016*q);f.location.x=x+.006*sin(t*7+i);L.data.energy=13+6*q
        camh(mix((.18,-2.1,1.0),(0,-1.6,.85),ease(p)),(0,.6,.52),26,t,.001)
    return u
def i_nobody():
    W_((.006,.007,.012),.4);floor((.08,.08,.10),.4);Q=[markhor((-.74,.9,0),0,'sad',.80),tiger((0,1.0,0),0,'sad',.96),bang((.74,.9,0),0,'sad',.80)];T=big('NOBODY WINS',(0,.8,2.50),.27,WE(1.5));light((0,-.6,5),(0,.9,.6),700,.3,(1,.94,.84),'SPOT',.62);light((-2,-2.5,2),(0,.8,1.2),50,.6,(.5,.7,1))
    def u(p,t): [(q.pose(la=(.15,.10),ra=(.15,.10),head=(.16,0,0),brow=.6,lid=.35),q.idle(.6)) for q in Q];T.scale=(pops(t,.92,5),)*3;camh(mix((.2,-2.9,1.4),(0,-2.7,1.45),ease(p)),(0,.8,1.45),26,t,.002)
    return u
# ================================================================ CRICKET
def field():
    daysky((.30,.52,.90));lawn((.18,.44,.10));box((0,2.2,.005),(1.5,7.5,.012),mat('ptc',(.62,.50,.30),.95,noise=14),None,bev=0);r=random.Random(8);[pawn(r.choice('rwgybos'),(r.uniform(-7,7),r.uniform(9,12),r.uniform(.3,1.6)),1.9) for _ in range(80)];box((0,10.6,.3),(16,4,.5),mat('std',(.22,.25,.32),.8),None,bev=0)
def wick(y,x=0): return [cyl((x+.13*i,y,.36),.022,.72,mat('wkt',(.82,.66,.40),.5),None,v=12) for i in(-1,0,1)]+[box((x,y,.735),(.30,.035,.03),mat('wkt'),None,bev=.008)]
def j_bat():
    """bowler in front of us (back row), batter hits the ball at the camera"""
    field();wick(1.55);a=tiger((-.12,1.1,0),.25,'flat',.98);B=bat(None,.95);cyl((0,.03,.62),.39,.22,mat('hmt',(.05,.12,.42),.4),a.head,r2=.30,bev=.05);sph((0,-.33,.58),(.22,.15,.025),mat('hmt'),a.head);ball=sph((0,0,-9),.075,mat('bll_',(.62,.03,.04),.3),None,seg=18);m=markhor((-.92,3.3,0),0,'open',.80);b=bang((.95,3.3,0),0,'open',.80);T=big('CRICKET!',(0,.9,2.72),.40,Y_(2.4),.03)
    def u(p,t):
        h=ease((t-1.02)/.16);a.pose(la=(mix(.9,2.2,h),-.5),ra=(mix(.9,2.2,h),-.5),le=.6,re=.6,brow=-.5,lid=.2);a.idle(1.);B.location=(mix(.34,-.10,h),.62,mix(.86,1.62,h));B.rotation_euler=(mix(2.5,1.0,h),mix(.5,-.9,h),0)
        if t<1.08: q=t/1.08;ball.location=(mix(.9,.15,q),mix(-2.0,.60,q),1.0+.35*sin(pi*q))
        else: q=(t-1.08)/.42;ball.location=(mix(.15,.05,q),mix(.55,-2.0,q),1.2+.33*q)
        [(z.pose(la=(2.6,.3),ra=(2.6,.3),le=.3,re=.3),z.idle(1.),setattr(z.root.location,'z',.1*abs(sin(t*8+i)))) for i,z in enumerate((m,b))];grow(T,t,1.22);camh(mix((.35,-2.2,1.25),(0,-2.35,1.45),ease(p)),(0,1.0,1.55),26,t,.010+.06*math.exp(-abs(t-1.08)*14))
    return u
def j_fans():
    """crowd in front of one TV"""
    room((.10,.12,.24));tv=emp((0,1.9,2.05));box((0,0,0),(1.75,.10,1.05),BLK(),tv,bev=.03);box((0,-.055,0),(1.62,.01,.92),mat('tvg',(.08,.42,.12),.4,emit=1.2),tv,bev=0);box((0,-.065,-.05),(.22,.01,.80),mat('tvp',(.60,.48,.28),.5,emit=.8),tv,bev=0);r=random.Random(4);A=[]
    for i in range(60): o=pawn(('o','g','w','y')[i%4],(-1.35+.30*(i%10)+.06*(i//10%2),.15+.26*(i//10),0),1.05+.03*(i%3));A.append((o,r.random()*6))
    T=big('100,000,000s',(0,.6,2.98),.30,Y_(2.3));light((0,-2.4,3.6),(0,1,.8),260,.6,WARM);light((0,1.6,2.2),(0,.4,.4),130,.8,(.45,1,.55))
    def u(p,t): [setattr(o.location,'z',.22*abs(sin(t*8+f))) for o,f in A];grow(T,t,.75);camh(mix((.4,-2.0,1.4),(0,-2.7,1.8),ease(p)),(0,1.0,mix(1.45,1.62,p)),26,t,.012)
    return u
def j_tv():
    room((.10,.12,.24));box((0,1.2,.35),(1.7,.6,.70),OAK(),None,bev=.03);tv=emp((0,1.15,1.28));box((0,0,0),(1.62,.10,1.0),BLK(),tv,bev=.03);sc=mat('tvs',(.10,.45,.95),.3,emit=1.4);S1=box((0,-.055,0),(1.48,.01,.86),sc,tv,bev=0);text('LOST',(0,-.065,-.05),.36,WE(1.6),tv,ext=.003);r=random.Random(3);K=[]
    for i in range(9): a=i*.70+.2;K.append(tube([(0,-.075,0)]+[(q*cos(a+r.uniform(-.2,.2)),-.075,q*.62*sin(a+r.uniform(-.2,.2))) for q in(.25,.48,.70)],.010,mat('crk',(.9,.95,1),.4,emit=1.4),tv))
    s=emp((0,0,0));f=mat('slp',(.75,.08,.30),.8);sph((0,0,0),(.12,.27,.045),mat('sls',(.95,.90,.80),.8),s);sph((0,-.10,.05),(.13,.15,.08),f,s);T=big('RIP TV',(0,.9,2.42),.38,RG());key3((0,.8,1.2),.9)
    def u(p,t): q=min(1,t/.42);s.location=(mix(.5,0,q),mix(-1.6,1.02,q),mix(1.0,1.30,q)+.25*sin(pi*q)) if t<.42 else (0,1.0,max(.75,1.3-3*(t-.42)**2));s.rotation_euler=(t*14 if t<.42 else .3,0,t*5 if t<.42 else .4);[hid(o,t<.42) for o in K];tv.rotation_euler=(.10*math.exp(-max(0,t-.42)*4)*sin(max(0,t-.42)*22),0,0);grow(T,t,.62);camh(mix((.4,-2.3,1.4),(0,-2.1,1.5),ease(p)),(0,1.0,1.52),26,t,.008+.05*math.exp(-abs(t-.45)*12))
    return u
# ================================================================ END
def k_team():
    field();a=tiger((0,1.4,0),0,'flat',1.08);m=markhor((-.78,.7,0),.35,'flat',.84);b=bang((.78,.7,0),-.35,'flat',.82);T=big('SO, CHAT?',(0,.7,2.92),.36,Y_(2.4),.03);w=wick(2.3)
    def u(p,t): [(q.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.5,lid=.25),q.idle(1.)) for q in(a,m,b)];grow(T,t,.05);camh(mix((-.6,-1.8,.8),(0,-2.7,1.55),ease(p)),(0,.9,1.60),26,t,.012)
    return u
def k_end():
    ring_();a=tiger((.58,.65,0),-.15,'smirk',.98);m=markhor((-.78,.55,0),.2,'smirk',.78);b=bang((-.22,.85,0),.1,'smirk',.80);T=big('WHO YOU GOT?',(0,.4,3.02),.32,Y_(2.3));N=[big('TIGER',(.58,.2,2.42),.23,ORT()),big('TAG TEAM',(-.50,.2,2.42),.185,GNT())];La=light((.60,-.8,4.6),(.60,.6,.6),0,.15,(1,.7,.4),'SPOT',.36);Lb=light((-.52,-.8,4.6),(-.52,.6,.6),0,.15,(.5,1,.65),'SPOT',.42)
    def u(p,t):
        A=1 if .20<t<.80 else .5*(t>2.0);B=1 if .95<=t<2.0 else .5*(t>2.0);La.data.energy=1000*A;Lb.data.energy=1000*B
        for q,on,i in((a,A,0),(m,B,1),(b,B,2)): q.pose(la=(mix(1.3,2.75,ease(on)),.2),ra=(mix(1.3,2.75,ease(on)),.2),le=mix(1.5,.3,ease(on)),re=mix(1.5,.3,ease(on)),brow=-.3,head=(0,.08*sin(t*6+i*pi),0));q.idle(1.);q.root.location.z=.08*on*abs(sin(t*9+i));q.mouth('open' if on==1 else 'smirk')
        grow(T,t,.02);grow(N[0],t,.22);grow(N[1],t,.98);camh(mix((.3,-2.95,1.5),(0,-2.65,1.6),ease(p)),(0,.5,1.66),26,t,.010)
    return u
CUTS=[(0,a_jail,'cut'),(2.20,a_spy,'cut'),(3.25,a_pak,'cut'),(4.28,a_beef,'whip'),(6.05,b_ask,'cut'),(7.35,b_ring,'whip'),(10.45,b_note,'cut'),(12.98,d_ind,'whip'),(14.90,d_ban,'cut'),(16.48,d_copy,'cut'),(17.98,d_goat,'whip'),(21.55,d_laugh,'cut'),(22.52,d_boss,'cut'),(24.35,e_cook,'whip'),(26.35,e_sold,'cut'),(30.20,e_car,'whip'),(32.30,e_easy,'cut'),(33.28,e_nope,'cut'),(33.92,f_seat,'whip'),(39.42,f_aura,'cut'),(41.00,g_one,'whip'),(45.80,g_who,'cut'),(47.05,h_poet,'whip'),(50.33,h_mhm,'cut'),(51.35,i_real,'black'),(55.15,i_nobody,'cut'),(57.00,j_bat,'whip'),(58.85,j_fans,'cut'),(61.50,j_tv,'cut'),(63.10,k_team,'whip'),(64.10,k_end,'cut')]
END=67.0
