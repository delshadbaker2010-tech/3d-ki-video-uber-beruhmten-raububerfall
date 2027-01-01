"""Netherlands vs. Belgium, a friendly debate on the 3D flag map: the front door in two countries, fries, soldiers, rented tanks, waffles, the old flooding trick, one admiral for two navies, the ten days of 1831, and a border made of tiles. Generic figures, no real people."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
eu=_load('usa_europe','usa_europe/scenes.py').eu;nohair=_load('egy_tur','egy_tur/scenes.py').nohair
NAT.update(bel=('kyr',0),adm=('www',0),d31=('bbo',0),f31=('bwr',0),ten=('www',0))
NLT=lambda:mat('nlt',(1,.42,.06),.4,emit=2.2)
BET=lambda:mat('bet',(1,.80,.12),.4,emit=2.2)
def dut(loc,rz=0,mood='smirk',k=1.): return eu('nld',loc,rz,mood,k)
def bel(loc,rz=0,mood='smirk',k=1.):
    c=nat('bel',loc,rz,mood,k);nohair(c);H=c.head;h=mat('beh',(.16,.07,.025),.5);hair0(H,h);people.hat(H,mat('bew',(.03,.03,.035),.6),kind='bowler');tor((0,0,.625),.345,.03,RED(),H);people.moustache(H,h,1.);return c
A_=dict(n='Netherlands',t='NETHERLANDS',h=.31,flag=('nl',{}),f=dut,at=(5.9,52.15),view=(4.95,51.85,5.3,.76,.05),num=(3.72,52.5),col=NLT,pc='o',tk=(.20,.24,.14),k=.52,win=2.7)
B_=dict(n='Belgium',t='BELGIUM',h=.42,flag=('be',{}),f=bel,at=(3.95,50.85),view=(4.6,50.45,5.0,.76,-.05),num=(4.4,48.95),col=BET,pc='y',tk=(.20,.22,.17),k=.54,win=2.7)
D=Duel(A_,B_,(-7,17,44,59),1.15,51.)
# ================================================================ props
def fries(p=None,k=1.):
    """paper cone full of fries"""
    e=emp((0,0,0),p);e.scale=(k,)*3;cyl((0,0,.28),.07,.56,mat('fcn',(.85,.06,.05),.6),e,r2=.27,bev=.01,v=28);r=random.Random(7);m=mat('fry',(1,.66,.16),.5)
    for i in range(22): a=r.uniform(0,6.28);q=r.uniform(0,.19);box((q*cos(a),q*sin(a),.62+r.uniform(-.05,.12)),(.055,.055,.40),m,e,bev=.008,rot=(r.uniform(-.35,.35),r.uniform(-.35,.35),r.random()*3))
    sph((0,-.03,.80),(.16,.15,.09),mat('mayo',(.97,.93,.78),.3),e,seg=20);return e
def waffle(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('wfl',(.72,.38,.10),.6,noise=8);d=mat('wfd',(.48,.22,.05),.7);box((0,0,0),(.92,.14,.66),d,e,bev=.03);[box((-.44+.22*i,-.03,0),(.06,.17,.68),m,e,bev=.015) for i in range(5)];[box((0,-.03,-.31+.205*j),(.94,.17,.06),m,e,bev=.015) for j in range(4)];sph((.02,-.14,.10),(.20,.10,.14),WHT(),e,seg=18);sph((.02,-.22,.20),(.07,.07,.07),RED(),e,seg=14);return e
def choc_(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('chc',(.16,.06,.02),.3);box((0,0,0),(.56,.08,.80),m,e,bev=.02);[box((-.17+.17*i,-.05,-.28+.19*j),(.14,.05,.16),m,e,bev=.02) for i in range(3) for j in range(4)];box((0,0,-.22),(.60,.11,.42),mat('chw',(.55,.08,.50),.4),e,bev=.01);return e
def chbread(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;b=mat('brd',(.66,.40,.16),.9,noise=9);box((0,0,.06),(.70,.56,.12),b,e,bev=.05);box((0,-.02,.14),(.74,.60,.04),mat('chs',(1,.68,.10),.4),e,bev=.01);return e
def cross_tile(x,y,z,k=1.,p=None): m=mat('ctl',(.95,.95,.95),.5,emit=.35);box((x,y,z),(.10*k,.34*k,.02),m,p,bev=0);box((x,y,z),(.30*k,.10*k,.02),m,p,bev=0)
def flagp(code,x,y,z,w=.5,h=.34):
    C=dict(nl=((.62,.015,.03),(.9,.9,.9),(.02,.08,.42)),be=((.015,.015,.02),(1,.62,.02),(.75,.02,.05)))[code];e=emp((x,y,z));[box(((0,0,h/3-h/3*i) if code=='nl' else (-w/3+w/3*i,0,0)),((w,.03,h/3) if code=='nl' else (w/3,.03,h)),mat('fp%s%d'%(code,i),c,.6),e,bev=0) for i,c in enumerate(C)];return e
def admiral(loc,rz=0,mood='flat',k=1.):
    c=nat('adm',loc,rz,mood,k);nohair(c);H=c.head;h=mat('adh',(.55,.55,.56),.6);hair0(H,h);w=mat('adc',(.95,.95,.95),.6);cyl((0,.02,.60),.37,.12,BLK(),H,bev=.02);cyl((0,.03,.73),.38,.17,w,H,r2=.47,bev=.04);sph((0,-.33,.56),(.25,.16,.03),BLK(),H);sph((0,-.37,.69),(.07,.03,.08),G(),H,seg=12);[box((d*.27,0,1.10),(.20,.20,.05),G(),c.body,bev=.02) for d in(-1,1)];[sph((-.02+.0*i,-.275,.66+.16*i),(.03,.02,.03),G(),c.body,seg=10) for i in range(3)];[box((.13+.07*i,-.25,.94),(.06,.03,.05),m,c.body,bev=0) for i,m in enumerate((RED(),G()))];return c
def sold(kind,loc,rz=0,mood='flat',k=1.):
    c=nat(kind,loc,rz,mood,k);nohair(c);H=c.head;hair0(H,mat('sdh',(.06,.03,.015),.6));cyl((0,.03,.74),.33,.44,BLK(),H,r2=.37,bev=.02);sph((0,-.30,.55),(.22,.15,.03),BLK(),H);sph((0,-.32,.76),(.09,.03,.10),G(),H,seg=14);sph((0,-.14,1.04),(.09,.09,.13),mat('pp'+kind,(1,.35,.03) if kind=='d31' else (.75,.02,.05),.8),H,seg=14);return c
def house():
    """brick house, front door exactly on the border"""
    b=mat('hsb',(.44,.17,.09),.9,noise=9);wn=mat('hsw',(1,.80,.45),.4,emit=1.4);box((-2.05,2.9,1.8),(3.0,.3,3.6),b,None,bev=0);box((2.05,2.9,1.8),(3.0,.3,3.6),b,None,bev=0);box((0,2.93,3.1),(1.2,.3,1.4),b,None,bev=0)
    for d in(-1,1): box((d*1.55,2.72,1.45),(.84,.06,1.1),wn,None,bev=0);box((d*1.55,2.70,1.45),(.05,.06,1.1),WHT(),None,bev=0);box((d*1.55,2.70,1.45),(.84,.06,.05),WHT(),None,bev=0);box((d*1.55,2.66,.84),(1.0,.18,.08),WHT(),None,bev=.01)
    box((0,2.95,3.72),(6.4,.5,.16),mat('hsr',(.10,.09,.10),.8),None,bev=.02);dr=emp((0,2.70,0));box((0,0,1.20),(1.16,.10,2.40),WHT(),dr,bev=.02);box((0,-.04,1.17),(.96,.08,2.24),mat('hsd',(.02,.22,.12),.4),dr,bev=.02);[box((d*.22,-.09,z),(.32,.03,h),mat('hsd2',(.03,.28,.16),.4),dr,bev=.01) for d in(-1,1) for z,h in((.62,.8),(1.62,.9))];sph((.36,-.13,1.12),(.05,)*3,G(),dr,seg=14);return dr
# ================================================================ HOOK: the front door
def street_():
    W_((.34,.52,.76),1.,(.92,.84,.70));clouds(18,9,5,(.95,.93,.90));box((0,8,-.05),(30,30,.1),mat('pvm',(.36,.33,.31),.9,noise=16),None,bev=0);light((-4,-4,5),(0,1.5,1.3),800,.7,(1,.92,.76));light((4,-3,3.5),(0,1.5,1.3),300,.8,(.75,.85,1))
def a_door():
    street_();dr=house();[cross_tile(0,-1.6+.55*i,.02,1.15) for i in range(8)];F=[flagp('be',-1.15,2.3,2.62,.84,.56),flagp('nl',1.15,2.3,2.62,.84,.56)];hl=[box((d*1.55,.8,.012),(2.9,3.6,.012),mat('hl%d'%d,c,.6,emit=.5),None,bev=0) for d,c in((-1,(1,.62,.05)),(1,(1,.30,.03)))];b=bel((-.85,1.5,0),0,'grin',.92);n=dut((.85,1.5,0),0,'grin',.92);H=hud(('ONE DOOR...',.38,BLK(),.05,1.48),('TWO COUNTRIES?!',.27,RDK(),1.52,2.50),('BELGIUM',.46,BLK(),3.06,3.66),('NETHERLANDS',.34,BLK(),4.36,99),y=1.0)
    def u(p,t):
        for c,d,t0 in((b,1,3.0),(n,-1,4.3)):
            on=t>t0;k=ease((t-t0+.35)/.35);c.root.location.z=mix(3.4,0,k*k)+.12*abs(sin(t*10))*on;hid(c.root,t<t0-.35);(yes(c) if on and t<t0+.7 else c.pose(la=(.9,-.3),ra=(.9,-.3),le=1.2,re=1.2,brow=.3,look=(d*.7,0)));c.idle(1.);c.mouth('open' if on and t<t0+.7 else 'grin')
        for i,(f,h,t0) in enumerate(zip(F,hl,(3.0,4.3))): k=pops(t,t0,8);f.scale=(k,)*3;f.rotation_euler=(0,0,.10*sin(t*5+i));hid(h,t<t0)
        k=ease(t/1.5);z=sm(2.35,2.9,t);titles(H,t);camh(mix(mix((-.6,-2.6,.55),(0,.10,1.35),k),(0,-2.6,1.9),z),mix(mix((0,2.7,1.0),(0,2.7,1.30),k),(0,2.2,1.72),z),27,t,.008+.04*math.exp(-abs(t-3.05)*8)+.04*math.exp(-abs(t-4.35)*8))
    return u
def a_tax():
    street_();dr=house();[cross_tile(0,-1.6+.55*i,.02,1.15) for i in range(8)];b=bel((-.80,.9,0),.35,'flat',.92);n=dut((.80,.9,0),-.35,'flat',.92);bg=emp((0,.62,1.05));sph((0,0,0),(.30,.24,.30),mat('bag',(.55,.36,.14),.9,noise=10),bg,seg=28);cyl((0,0,.32),.10,.14,mat('bag',(.55,.36,.14),.9),bg,r2=.17);tor((0,0,.27),.11,.025,G(),bg);text('TAX',(0,-.245,0),.17,BLK(),bg,ext=.004);q=nat('ten',(3.6,2.1,0),0,'smirk',.90);C=Conf(40,5,.8);H=hud(('WHO GETS THE TAXES?!',.215,RDK(),.10,1.72),('BRO...',.50,BLK(),1.76,1.98),('JUST MOVE THE DOOR!!',.22,RDK(),2.02,99),y=1.0)
    def u(p,t):
        o=t>1.74;s=sin(t*11)*(1-o)
        for c,d in((b,1),(n,-1)): (c.pose(**{('ra' if d>0 else 'la'):(1.35,-.05),('la' if d>0 else 'ra'):(1.3,-.30)},le=.15,re=.15,brow=-.6,lid=.2,look=(d*.8,-.2)) if not o else c.pose(la=(.3,.1),ra=(.3,.1),le=.3,re=.3,brow=.9,look=(0 if d<0 else .5,.2)));c.root.location.x=-d*.80+.07*s;c.root.rotation_euler=(0,-d*.07+.05*s,d*(.35 if not o else 1.6));c.idle(1.);c.mouth('open' if not o and sin(t*16+d)>0 else 'flat')
        bg.location=(.09*s,.62,1.05 if not o else mix(1.05,.28,ease((t-1.74)/.25)));bg.rotation_euler=(0,.2*s,0);k=ease((t-2.15)/.75);dr.location.x=mix(0,-1.15,k);q.root.location=(mix(2.9,.93,ease((t-1.55)/.55))-1.15*k,2.25,.05*abs(sin(t*14)));q.root.rotation_euler=(0,-.22*(k>0)*(k<1),-pi/2+.5*(k>=1));hid(q.root,t<1.5);q.pose(la=(1.5,0),ra=(1.5,0),le=.1,re=.1,brow=-.3) if k<1 else yes(q);q.idle(1.);q.mouth('grin');C(t,2.9) if t>2.85 else C(0,9);z=sm(1.6,1.95,t);titles(H,t);camh(mix((0,-2.0,1.35),(-.1,-2.6,2.0),z),mix((0,.8,1.45),(-.1,2.2,1.62),z),27,t,.010)
    return u
def b_vs(): return D.vs(.03,.96,.80)
def b_who(): return D.who()
def b_fries():
    room((.13,.24,.30));box((0,.35,.42),(2.9,.7,.84),mat('ktb',(.45,.24,.09),.6,noise=5),None,bev=.04);a=dut((-.62,1.05,.30),.1,'grin',.96);b=bel((.62,1.05,.30),-.1,'grin',.96);f=fries(None,.95);f.location=(0,.25,.84);rl=light((0,-2.,3.4),(0,.9,1.4),0,.6,(1,.10,.05));key3((0,.9,1.5),1.25);H=hud(('JUST A SCENARIO',.27,WE(2.),.05,.92),('SIBLINGS!',.44,Y_(2.3),.98,1.96),('BEST FRIES...?',.33,Y_(2.3),2.02,3.50),('NEVER ASK!!',.42,RG(),3.58,99),y=1.0)
    def u(p,t):
        o=t>3.50;h=t<2.0
        for c,d in((a,1),(b,-1)):
            (c.pose(**{('ra' if d>0 else 'la'):(1.55,-.9),('la' if d>0 else 'ra'):(2.2+.2*sin(t*9),.25)},le=.1,re=.1,brow=.4,look=(d*.6,0)) if h else (c.pose(la=(.9,-.35),ra=(.9,-.35),le=1.5,re=1.5,brow=.2,look=(d*.7*(1 if sin(t*5)>0 else -.3),-.5)) if not o else c.pose(la=(1.35,.05),ra=(1.35,.05),le=1.5,re=1.5,brow=-.9,lid=.25,look=(d*.95,0))));c.idle(1.);c.mouth('grin' if h else ('flat' if not o else 'open'));c.root.rotation_euler=(0,d*.07*sin(t*6)*h,d*(.1 if not o else .65))
        f.scale=(.95*pops(t,2.0,8),)*3;f.rotation_euler=(0,.06*sin(t*30)*o,t*.8);rl.data.energy=900*o*(.7+.3*sin(t*25));titles(H,t);z=sm(3.42,3.58,t);camh(mix(mix((-1.0,-2.1,1.5),(0,-2.7,1.8),ease(t/2.)),(0,-1.9,1.85),z),(0,.7,1.68),27,t,.007+.05*math.exp(-abs(t-3.56)*7))
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.55),[dict(i=1,t=0,tt=[('BELGIUM',.42,BET(),1.62,3.15)],kind='pawn',n=9,d=.44,ps=.48,ts=1.7,dt=.07,vals=['10,000','20,000','25,000'],tv=2.50,ns=.38,ne=3.2),dict(i=0,t=3.32,tt=[('NETHERLANDS',.31,NLT(),3.32,5.55)],kind='pawn',n=17,d=.34,ps=.46,ts=3.5,dt=.07,vals=['15,000','30,000','40,000'],tv=4.25,ns=.42,ne=5.6)],(5.68,'1 : 0',.70,0))
def d_tank():
    def ex(M,F):
        g=ger(tuple(M.P(8.35,51.55,.05)),-.5,'smirk',.50);lean(g);tg=emp((0,0,0));box((0,0,0),(.52,.03,.26),PAP(),tg,bev=.01);text('RENT',(0,-.02,0),.15,RDK(),tg,ext=.004);tg.parent=g.root;tg.location=(-.55,-.28,1.35)
        def f(t,v):
            k=pops(t,3.45,7);g.root.scale=(.50*k,)*3;hid(g.root,t<3.4 or t>4.2);g.pose(la=(.4,.1),ra=(1.9+.3*sin(t*12),-.1),le=.3,re=.3,brow=.4);g.idle(1.);g.mouth('open');z=sm(3.15,3.5,t)*(1-sm(4.05,4.2,t));return (v[0].lerp(M.P(6.9,51.75,.45),z*.8),v[1],v[2],v[3])
        return f
    return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.20),[dict(i=0,t=0,tt=[('NETHERLANDS',.31,NLT(),1.26,1.88),('18!',.62,WE(2.),1.94,2.84),('RENTED?!',.42,RG(),2.90,3.42),('FROM GERMANY!!',.27,DEY(),3.48,4.18)],kind='tank',n=18,d=.33,k=.52,ts=.9,dt=.05),dict(i=1,t=4.30,tt=[('BELGIUM?',.40,BET(),4.28,4.74),('ZERO!',.56,RG(),4.79,5.08)],vals=['0'],tv=4.79,ns=.56,ne=5.1)],(5.14,'2 : 0',.70,0),ex)
def e_food():
    room((.10,.20,.34));box((0,.35,.42),(3.2,.9,.84),mat('ktb',(.45,.24,.09),.6,noise=5),None,bev=.04);a=dut((-.70,1.15,.30),.1,'grin',.94);b=bel((.70,1.15,.30),-.1,'grin',.94);cb=chbread(None,.85);W=waffle(None,.66);S=choc_(None,.62);f=fries(None,.80);C=Conf(60,5,.9);key3((0,.9,1.5),1.3);H=hud(('ROUND 3: FOOD',.29,Y_(2.3),.05,1.08),('CHEESE ON BREAD',.255,NLT(),1.80,2.88),('BELGIUM?',.42,BET(),2.94,3.54),('WAFFLES!',.44,WE(2.),3.58,4.14),('CHOCOLATE!',.35,WE(2.),4.18,4.66),('FRIES!!',.50,Y_(2.3),4.70,5.30),('KNOCKOUT!!',.38,RG(),5.36,6.55),('2 : 1',.66,Y_(2.4),6.62,99),y=1.0)
    def u(p,t):
        o=t>5.32
        k=ease((t-1.75)/.18);cb.location=(-.62,.15,.86+2*(1-k)) if t>1.75 else (0,0,-9);cb.rotation_euler=(.35,0,.15)
        for q,t0,x,z in((W,3.56,.36,1.10),(S,4.16,1.02,1.12),(f,4.68,.70,.86)): k=ease((t-t0)/.16);q.location=(x,.02 if q is f else .22,z+2.2*(1-k)) if t>t0 else (0,0,-9);q.rotation_euler=(-.15 if q is not f else 0,.05*sin(t*12),-.1)
        if not o: a.pose(la=(.8,-.2),ra=(.8,-.2),le=1.2,re=1.2,brow=.3 if t<3 else .9,look=(.3 if t<3 else .9,-.5));b.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.2,lid=.3,look=(-.8,-.3)) if t<3 else b.pose(la=(1.2,.5),ra=(1.2,.5),le=.4,re=.4,brow=.4)
        else: yes(b);a.pose(la=(.2,.3),ra=(.2,.3),le=.1,re=.1,brow=.9,lid=.5)
        j=ease((t-5.34)/.35);a.root.rotation_euler=(-.9*j,0,.1);a.root.location=(-.70,1.15+.5*j,.30+.25*sin(pi*j));b.root.location.z=.30+.12*abs(sin(t*10))*o
        for c in(a,b): c.idle(1.)
        a.mouth('grin' if t<3 else 'open');b.mouth('smirk' if t<3.4 else 'open' if sin(t*14)>-.3 else 'grin');C(t,5.36) if o else C(0,9);titles(H,t);sx=mix(-.25,.30,sm(2.8,3.2,t))*(1-sm(5.2,5.5,t));camh(mix((sx-.3,-2.2,1.5),(sx,-2.5,1.85),ease(t/1.6)),(sx,.7,1.60),27,t,.008+sum(.035*math.exp(-abs(t-x-.14)*9) for x in(1.75,3.56,4.16,4.68))+.06*math.exp(-abs(t-5.36)*8))
    return u
# ================================================================ STRATEGY: under water
def g_flood():
    M=D.map();F=D.figs(M,1.);a,b=F;wm=mat('fld',(.03,.28,.62),.12,alpha=.86);R=gm.data()['Netherlands'][:2];wv=_poly_(M,R,wm);H=hud(('THE STRATEGY',.31,Y_(2.3),.08,1.18),('ONE CRAZY OLD TRICK',.215,NLT(),1.28,3.18),('FLOOD YOUR OWN',.27,WE(2.),3.24,4.12),('COUNTRY?!',.42,RG(),4.16,99));v0=(M.P(5.2,51.4,.2),7.4,.86,0);v1=(M.P(4.95,52.0,.35),4.5,.66,.10)
    def u(p,t):
        k=ease((t-3.25)/1.1);wv.location.z=mix(-.35,.10,k)+.012*sin(t*5);z=sm(.9,2.2,t);o=t>3.25
        (a.pose(la=(.4,.1),ra=(2.2,-.35+.15*sin(t*10)),le=.3,re=.5,brow=.3,lid=.2) if not o else yes(a));b.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.3) if not o else b.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9,look=(0,.5))
        for c in F: c.idle(1.)
        a.root.location.z=M.top+.10*abs(sin(t*9))*o;a.mouth('smirk' if not o else 'open');b.mouth('flat' if not o else 'open');titles(H,t);look(v0[0].lerp(v1[0],z),mix(v0[1]*(1.2-.2*ease(t/.9)),v1[1],z),mix(v0[2],v1[2],z),.10*z,t=t,amt=.008+.05*math.exp(-abs(t-3.35)*7))
    return u
def _poly_(M,R,m): return gm._poly([M._r(r) for r in R],0,.16,m,None,mat('fle',(.75,.93,1),.4,emit=1.2),.016)
def g_water():
    W_((.34,.50,.68),1.,(.90,.84,.72));clouds(18,9,5,(.95,.93,.90));s=Sea(cy=9,w=40,d=30,amp=.025,col=(.03,.10,.12));g=mat('pld',(.16,.28,.08),.95,noise=8)
    wm=emp((2.7,8.2,0));cyl((0,0,1.1),.62,2.2,mat('wmb',(.42,.20,.12),.9,noise=9),wm,r2=.42);cyl((0,0,2.4),.46,.5,mat('wmt',(.10,.09,.10),.8),wm,r2=.10);sl=emp((0,-.52,2.25),wm);[(cap((0,0,0),(1.45*cos(a),0,1.45*sin(a)),.03,WHT(),sl),box((.85*cos(a),-.02,.85*sin(a)),(1.1,.02,.26),PAP(),sl,bev=0,rot=(0,-a,0))) for a in(0,pi/2,pi,3*pi/2)];[cyl((x,y,.25),.05,.9,mat('fnc',(.30,.19,.10),.9),None) for x,y in((-2.6,4.2),(-1.6,4.4),(-.6,4.6),(.5,4.8),(1.6,5.0))]
    P=[sold('d31' if 0 else 'f31',(x,y,-.42),0,'flat',k) for x,y,k in((-.74,.75,.94),(.0,1.9,.90),(-1.4,2.2,.88))];n=dut((.95,1.0,-9),-.3,'grin',.90);rf=emp((0,0,0));tor((0,0,0),.46,.16,mat('rng',(1,.40,.05),.4),rf);sh=warship(None,.62);sh.location=(.9,4.2,.15);light((-3,-4,5),(0,1,1.2),760,.8,(1,.93,.78));light((3,-3,3),(0,1,1.2),280,.8,(.7,.82,1));H=hud(('TOO DEEP TO WALK',.25,BLK(),.12,.94),('TOO SHALLOW...',.30,BLK(),1.00,1.60),('FOR SHIPS!',.38,RDK(),1.66,2.18),('GENIUS!!',.50,RDK(),2.24,99),y=1.0)
    def u(p,t):
        s.set(t);o=t>2.2;sl.rotation_euler=(0,t*1.1,0)
        for i,c in enumerate(P): k=min(t,1.0)*.35;c.root.location.y=(.75,1.9,2.2)[i]+.35-k;c.root.location.z=-.42+.05*abs(sin(t*6+i))*(t<1);c.root.rotation_euler=(0,.07*sin(t*6+i),.1*sin(t*3+i));c.pose(la=(1.9,.7),ra=(1.9,.7),le=.5,re=.5,brow=.9,look=(.4*sin(t*4+i),-.4));c.idle(1.);c.mouth('open' if sin(t*9+i*2)>0 else 'flat')
        sh.location.x=mix(3.2,.95,ease((t-.9)/.45));sh.rotation_euler=(0,-.16*ease((t-1.3)/.2),.9);hid(sh,t<.9)
        k=ease((t-1.95)/.35);n.root.location=(mix(2.4,.50,k),.35,.02+.05*sin(t*5)) if t>1.9 else (0,0,-9);yes(n) if o else n.pose(la=(.5,.3),ra=(.5,.3));n.idle(1.);n.mouth('open' if sin(t*12)>-.3 else 'grin');rf.location=(n.root.location.x,.35,.62+.05*sin(t*5)) if t>1.9 else (0,0,-9)
        titles(H,t);camh(mix(mix((-1.2,-2.0,1.0),(-.2,-2.7,1.5),ease(t/1.0)),(.1,-2.6,1.6),sm(1.,1.5,t)),mix((-.4,1.1,1.15),(0,1.2,1.35),ease(t/1.2)),27,t,.007+.05*math.exp(-abs(t-1.38)*8)+.04*math.exp(-abs(t-2.25)*8))
    return u
# ================================================================ PARTNERS
def h_adm():
    W_((.10,.14,.26),.8);floor((.10,.13,.20),.4);box((0,3.0,2),(9,.1,6),mat('wl8',(.07,.13,.30),.8),None,bev=0);[(tor((d*1.5,2.9,2.3),.42,.06,G(),None,(pi/2,0,0)),cyl((d*1.5,2.93,2.3),.40,.03,mat('ptl',(.10,.35,.55),.1,emit=.8),None,(pi/2,0,0))) for d in(-1,1)];a=dut((-.86,.45,0),.35,'open',.84);c=bel((.86,.45,0),-.35,'open',.84);[handset(q,1,False) for q in(a,c)];m=admiral((0,1.15,0),0,'flat',1.0);P=[emp((0,-.07,-.38),m.arm[i]) for i in(0,1)];[(box((0,0,-.06),(.15,.03,.30),BLK(),q,bev=.02),box((0,-.017,-.06),(.12,.004,.24),mat('scr%d'%i,x,.3,emit=1.6),q,bev=0)) for i,(q,x) in enumerate(zip(P,((1,.45,.05),(1,.8,.1))))];WV=[tor((0,0,-9),.10,.012,WE(2.),None,(pi/2,0,0)) for _ in range(6)];key3((0,.8,1.5),1.3);H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.76),('CALL THE ADMIRAL!',.255,NLT(),.82,1.96),('CALL THE ADMIRAL!',.255,BET(),2.02,3.34),('WAIT...',.50,WE(2.),3.42,3.84),('SAME ADMIRAL?!',.285,RG(),3.90,5.04),('ONE COMMAND!',.33,Y_(2.3),5.10,6.84),('FIGHTING HIMSELF?!',.245,RG(),6.90,99),y=1.05)
    def u(p,t):
        o=t>3.85;f=t>6.86
        for q,d,on in((a,1,.75<t<2.),(c,-1,2.<t<3.3)): (q.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3 if not o else .9,look=(d*.8,0)) if t<5.1 else q.pose(la=(1.2,-.42),ra=(1.2,-.42),le=1.6,re=1.6,brow=.9,look=(d*.9,0)));q.idle(1.);q.mouth('open' if on and sin(t*15)>-.2 else 'flat');q.root.rotation_euler=(0,0,d*(.35 if not o else .9))
        l,r=t>1.3,t>2.5;w=sin(t*9)>0
        if not f: m.pose(la=(1.9 if l else .3,-.05 if l else .1),ra=(1.9 if r else .3,-.05 if r else .1),le=1.0 if l else .1,re=1.0 if r else .1,brow=.1 if not o else .6,look=((.9 if w else -.9) if o else 0,0))
        else: m.pose(la=(1.35,-.25+.1*w),ra=(1.35,-.25-.1*w),le=1.2,re=1.2,brow=-.6 if w else .3,look=(.8 if w else -.8,-.5));
        m.root.rotation_euler=(0,0,(.22 if w else -.22)*f);m.idle(1.);m.mouth('open' if (o and sin(t*13)>.1) else 'flat')
        for i,q in enumerate(WV): g=(t*1.6+i/3)%1;on=(t>.8 and i<3) or (t>2. and i>=3);q.location=((-.62 if i<3 else .62)*(1-.5*g),.75,1.55+.15*g) if on and t<3.3 else (0,0,-9);q.scale=(.5+g,)*3
        titles(H,t);z=sm(3.5,3.9,t);camh(mix(mix((-1.2,-2.1,1.3),(.3,-2.8,1.6),ease(t/2.6)),(0,-1.75,1.72),z*(1-.55*sm(5.,5.5,t))),(0,.8,mix(1.5,1.62,z)),27,t,.008+.04*math.exp(-abs(t-.84)*8)+.04*math.exp(-abs(t-2.04)*8)+.06*math.exp(-abs(t-3.95)*8))
    return u
# ================================================================ PLOT TWIST: 1831
def i_1831():
    W_((.28,.30,.38),.95,(.95,.78,.54));clouds(16,9,6,(.95,.82,.66));lawn((.20,.27,.09));box((0,1.0,.012),(2.2,26,.02),mat('pth',(.42,.30,.17),.95,noise=10),None,bev=0);tr=mat('tre',(.10,.20,.06),.95,noise=7);r=random.Random(5);[(cap((x,y,0),(x,y,.9),.08,mat('trk',(.20,.11,.05),.9),None),sph((x,y,1.5),(.62,.6,.85),tr,None,seg=18)) for x,y in((-3.4,5.5),(3.5,6.),(-4.5,8.5),(4.8,9.),(-2.9,11.),(2.8,12.))]
    N=[sold('d31',(x,y,0),0,'grin',k) for x,y,k in((0,.55,.94),(-.72,1.2,.90),(.72,1.2,.90))];FR=[sold('f31',(x,y,0),0,'flat',k) for x,y,k in((0,4.6,1.2),(-1.25,5.0,1.15),(1.25,5.0,1.15),(-2.4,5.8,1.1),(2.4,5.8,1.1))];DU=[sph((0,0,-9),(.16,.16,.13),mat('dst7',(.70,.58,.42),.95,alpha=.6),None,seg=12) for _ in range(9)];cl=emp((0,0,0),lib.S.camera);light((-3,-4,5),(0,1.5,1.3),760,.8,(1,.88,.66));light((3,-3,3.5),(0,1.5,1.3),280,.8,(.75,.82,1));H=hud(('PLOT TWIST...',.33,Y_(2.3),.05,.78),('1831',.60,WE(2.),.84,1.72),('REALLY MARCHED IN?!',.225,NLT(),1.80,3.40),('THEN FRANCE...',.32,WE(2.),3.48,4.56),('NOPE!!',.60,RG(),4.62,5.02),('TEN DAYS!',.42,Y_(2.3),5.06,5.80),('GOING HOME!!',.33,WE(2.),5.86,99),y=1.0)
    def u(p,t):
        o=t>4.58;tu=sm(3.62,3.85,t);run=max(0,t-4.9)
        for i,c in enumerate(N):
            x,y=((0,.55),(-.72,1.2),(.72,1.2))[i];m=t<3.5;w=sin(t*9)
            c.root.location=(x*(1+.5*min(1,run)),y+(2.2-.63*min(t,3.5))*1.-2.6*run*run*0-2.1*run,(.05*abs(sin(t*9)) if m else .10*abs(sin(t*16+i))*o))
            c.root.rotation_euler=(.12*(run>0),.05*w*m,pi*tu*(1-sm(4.58,4.75,t)))
            (c.pose(la=(.7*w,.1),ra=(-.7*w,.1),le=.3,re=.3,brow=-.3) if m else (c.pose(la=(.4,.3),ra=(.4,.3),le=.5,re=.5,brow=.9) if not o else c.pose(la=(2.5+.3*sin(t*18+i),.35),ra=(2.5-.3*sin(t*18+i),.35),le=.2,re=.2,brow=.9)));c.idle(1.);c.mouth('grin' if m else ('open' if o else 'flat'))
        k=ease((t-3.42)/.35)
        for i,c in enumerate(FR): c.root.location.z=mix(-3.6,0,ease((t-3.42-.07*i)/.3));c.pose(la=(.95,-.55),ra=(.95,-.55),le=1.7,re=1.7,brow=-.6,lid=.25);c.idle(1.);c.mouth('smirk')
        for i,q in enumerate(DU): g=((t*1.5)+i/9)%1;q.location=(1.1*sin(i*2.4),1.7-2.1*run+.9*g,.12+.3*g) if 0<run<1.6 else (0,0,-9);q.scale=(.10+.12*g,)*3
        titles(H,t);z=sm(3.35,3.7,t);camh(mix(mix((-.9,-2.4,.8),(0,-2.9,1.25),ease(t/2.6)),(0,-3.6,1.9),z),mix((0,1.2,1.35),(0,1.8,1.75),z),27,t,.007+.06*math.exp(-abs(t-3.55)*7)+.03*math.exp(-abs(t-4.62)*8))
    return u
# ================================================================ SERIOUS PART: tiles on the street
def j_end():
    W_((.10,.09,.18),.85,(.92,.50,.26));clouds(16,9,4,(.92,.56,.42));box((0,8,-.05),(30,30,.1),mat('pvm',(.30,.27,.26),.9,noise=16),None,bev=0);[cross_tile(0,-1.3+.55*i,.02,1.15) for i in range(16)];br=mat('brk6',(.34,.14,.09),.9,noise=9);wn=mat('win6',(1,.74,.36),.4,emit=2.2)
    for d in(-1,1):
        for j,(y,h) in enumerate(((3.2,2.5),(5.2,3.0),(7.4,2.6))): box((d*2.7,y,h/2),(1.7,1.8,h),br,None,bev=.02);[box((d*1.84,y-.45+.9*i,.9+1.05*q),(.03,.42,.6),wn,None,bev=0) for i in(0,1) for q in range(2) if .9+1.05*q<h-.3]
    sph((0,26,2.0),(1.8,.1,1.8),mat('snn',(1,.50,.16),.5,emit=3.),None);cyl((0,.55,.62),.42,.05,OAK(),None,bev=.01);cyl((0,.55,.30),.04,.62,BLK(),None);cu=[emp((0,0,0)) for _ in(0,1)]
    for e,c in zip(cu,((1,.42,.06),(1,.75,.10))): cyl((0,0,.08),.075,.16,mat('cu%d'%int(c[1]*99),c,.4),e,r2=.095,bev=.01);tor((.10,0,.08),.045,.014,mat('cu%d'%int(c[1]*99),c,.4),e,(pi/2,0,0))
    a=bel((-.62,.85,0),.45,'smirk',.93);b=dut((.62,.85,0),-.45,'smirk',.93);light((-2.4,-2.4,3.2),(0,.8,1.2),340,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.8,1.2),220,.7,(.65,.72,1));H=hud(('JUST SOME TILES',.27,WE(1.7),.85,2.60),('NOBODY NEEDS THIS WAR',.20,WE(1.7),2.70,99),y=.96)
    def u(p,t):
        k=ease((t-1.9)/.7)
        for c,d,e in((a,1,cu[0]),(b,-1,cu[1])): c.pose(**{('ra' if d>0 else 'la'):(1.25,-.10),('la' if d>0 else 'ra'):(.3,.08)},le=.7,re=.7,brow=.3,look=(d*.7,-.1));c.idle(1.);c.mouth('smirk');e.location=(-d*mix(.20,.11,k),.45,.66+.28*k);e.rotation_euler=(0,-d*.12*k,0 if d<0 else pi)
        z=sm(.9,2.1,t);titles(H,t);camh(mix((0,-1.9,.55),(.1,-2.7,1.45),z),mix((0,1.6,.30),(0,.8,1.5),z),27,t,.003)
    return u
def m_end(): return D.end(.48,1.36,2.02,2.94)
CUTS=[(0,a_door,'cut'),(5.40,a_tax,'cut'),(8.47,b_vs,'whip'),(10.08,b_who,'cut'),(12.10,b_fries,'cut'),(16.25,c_sold,'whip'),(22.78,d_tank,'whip'),(28.72,e_food,'whip'),(36.20,g_flood,'whip'),(41.25,g_water,'cut'),(44.84,h_adm,'whip'),(53.34,i_1831,'cut'),(60.55,j_end,'black'),(65.02,m_end,'whip')]
END=69.3
