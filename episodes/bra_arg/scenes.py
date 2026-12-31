"""Brazil vs. Argentina as a friendly debate on the 3D flag map: Brazil sank its own old aircraft carrier (2023), new jets against second-hand jets, waterfalls at the border, the war of 1825-28 that ended with Uruguay. The serious line: both ended their secret nuclear programmes and inspect each other."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
ball_=_load('arg_eng','arg_eng/scenes.py').ball_;panda=_load('usa_china','usa_china/scenes.py').panda;tiger=_load('india_2v1','india_2v1/scenes.py').tiger;crown=_load('ger_fra','ger_fra/scenes.py').crown;Dust=K._ew.Dust
NAT.update(brz=('yyb',2),ury=('ssw',0))
def bra(loc,rz=0,mood='smirk',k=1.,gl=False):
    """Brazil: yellow shirt with green collar, blue shorts, green cap"""
    c=nat('brz',loc,rz,mood,k);H=c.head;g=mat('bgr',(.01,.34,.10),.6);tor((0,0,1.13),.16,.045,g,c.body);sph((0,.02,.60),(.385,.375,.23),g,H);sph((0,-.34,.55),(.25,.20,.028),g,H);star((0,-.345,.70),.075,mat('sty_',(1,.80,.05),.5,emit=.4),H,(-.35,0,0));c.gl=shades(H,gl);return c
def ury(loc,rz=0,mood='smirk',k=1.): c=nat('ury',loc,rz,mood,k);q=emp((0,.02,.66),c.head);q.scale=(1.25,)*3;crown(q);return c
BRT=lambda:mat('brt',(.25,1,.32),.4,emit=2.);ART=lambda:mat('art',(.36,.80,1),.4,emit=2.1)
A_=dict(n='Brazil',t='BRAZIL',h=.46,flag=('br',{}),f=bra,at=(-50.5,-9.5),view=(-52,-13,8.0,.74,.10),num=(-42.5,-30.5),col=BRT,pc='g',tk=(.10,.30,.10),k=.92)
B_=dict(n='Argentina',t='ARGENTINA',h=.33,flag=('ar',{}),f=agn,at=(-65.0,-33.5),view=(-63,-36.5,7.0,.74,-.10),num=(-52.5,-40.0),col=ART,pc='s',tk=(.25,.45,.70),k=.80)
D=Duel(A_,B_,(-120,-20,-58,30),.17,20.,tuple((-70.2+.35*sin(i*2.1),-50+3.0*i,.26+.10*(i%3)) for i in range(16)))
# ================================================================ HOOK
def a_sink():
    s=seaday(.07);C=carrier(None,.70);b=bra((-.62,-.10,.14),.25,'grin',.66);bt=boat_(None,.46);bt2=emp((-.62,.02,.0));bt.parent=bt2;b.root.parent=bt2;b.root.location=(0,.05,.10);bx=emp((.42,-.32,.46),bt2);box((0,0,0),(.26,.20,.24),DST(),bx,bev=.03);btn=cyl((0,0,.15),.09,.08,mat('rbt',(1,.03,.02),.3,emit=.6),bx,bev=.02);P=smoke(16,(.55,.55,.58),.5);BB=[sph((0,0,-9),(.05,)*3,mat('bbl',(.85,.95,1),.1,alpha=.7),None,seg=12) for _ in range(26)];S_=splash(24);r=random.Random(4);R=[(r.uniform(-1.3,1.3),r.uniform(-.2,.5),r.random()) for _ in BB]
    H=hud(('SANK ITS OWN...',.32,WE(2.),.92,2.02),('AIRCRAFT CARRIER!!',.255,RG(),2.07,3.16),('ON PURPOSE!',.40,Y_(2.4),3.22,99))
    def u(p,t):
        s.set(t);k=sm(.75,3.7,t);C.location=(.12,2.7,.05-1.75*k**1.9);C.rotation_euler=(.10*k,.42*sm(.7,2.4,t)+.02*sin(t*3),0);bt2.location=(-.50,.35,.03+.04*sin(t*3));bt2.rotation_euler=(.03*sin(t*2.4),.05*sin(t*3),.10);pr=.35<t<.75
        b.pose(la=(.4,.1),ra=(1.25,.10) if t<.85 else (2.6,.3+.35*sin(t*10)),le=.4,re=.5 if t<.85 else .2,brow=-.2 if t<.85 else .3,look=(.5,-.5) if t<.85 else (.5,.2));b.idle(1.);b.mouth('smirk' if t<.85 else 'grin');btn.location.z=.15-.05*pr
        for i,q in enumerate(P): f=(t*.8+i/16)%1;q.location=(.35+.5*sin(i*3)+.2*f,2.7,.6-.8*k+1.7*f) if t>.8 else (0,0,-9);q.scale=(.08+.26*f,)*3
        for q,(x,y,f0) in zip(BB,R): f=(t*1.6+f0)%1;q.location=(.12+x,2.2+y,.05+.25*f) if t>1.6 else (0,0,-9);q.scale=(.04+.10*f,)*3
        S_(t-.80,.1,2.3);titles(H,t);camh(mix((-.9,-2.0,.9),(-.02,-3.2,1.5),ease(t/1.3)),(.0,1.5,mix(1.0,1.20,ease(t/1.3))),27,t,.012+.05*math.exp(-abs(t-.85)*8))
    return u
def a_why():
    s=seaday(.07);b=bra((-.50,.6,.12),.35,'grin',.90);a=agn((.52,.6,.12),-.35,'open',.90);B=[boat_(None,.60),boat_(None,.60)];[(setattr(c.root,'parent',o),setattr(c.root,'location',(0,.05,.12))) for c,o in zip((b,a),B)];f=flg('br' if 0 else 'fr') if 0 else None;BB=[sph((0,0,-9),(.05,)*3,mat('bbl',(.85,.95,1),.1,alpha=.7),None,seg=12) for _ in range(14)];Dr=sweat(a);H=hud(('BRO, WHY?!',.46,RDK(),.05,99))
    def u(p,t):
        s.set(t);[(setattr(o,'location',(d*.56,.9,.05+.05*sin(t*3+d))),setattr(o,'rotation_euler',(.04*sin(t*3),.05*sin(t*2.4+d),0))) for o,d in zip(B,(-1,1))];b.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.4,look=(.3,0));a.pose(la=(2.7,.4),ra=(2.7,.4),le=.2,re=.2,brow=.9,look=(-.8,0));[c.idle(1.) for c in(a,b)];b.mouth('grin');a.mouth('open');drip(Dr,t)
        for i,q in enumerate(BB): f_=(t*1.3+i/14)%1;q.location=(.5*sin(i*2.4),2.6+.3*cos(i*3),.03+.3*f_);q.scale=(.04+.08*f_,)*3
        titles(H,t);camh(mix((.8,-1.9,1.2),(0,-2.75,1.55),ease(t/1.)),(0,.8,mix(1.4,1.62,ease(t/1.))),27,t,.009+.04*math.exp(-abs(t-.12)*8))
    return u
def b_vs(): return D.vs(.05,1.06,.86)
def b_who(): return D.who()
def b_ball():
    room((.06,.16,.12));b=bra((-.55,.7,0),.3,'grin',.95);a=agn((.55,.7,0),-.3,'grin',.95);bl=ball_(.17);key3((0,.7,1.4),1.25);P=smoke(12);H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.82),('NEIGHBORS!',.38,Y_(2.3),.88,1.44),('FOOTBALL...?',.36,WE(2.),1.50,2.0),("DON'T EVEN START!!",.26,RG(),2.05,99),y=.90)
    def u(p,t):
        o=t>2.0;h=.17+1.9*abs(cos(min(1.,max(0,(t-1.35))/.9)*pi*1.5))*(1-min(1,max(0,t-1.35)/.95)) if t>1.35 else 9;bl.location=(0,.15,h);bl.rotation_euler=(t*6,t*4,0)
        for i,(c,d) in enumerate(((b,1),(a,-1))):
            c.root.location.x=-d*mix(.55,.46,sm(2.,2.15,t))+.012*sin(t*50)*o
            if not o: c.pose(**{('ra' if d>0 else 'la'):(1.45,-.5),('la' if d>0 else 'ra'):(.4,.1)},le=.3,re=.3,brow=.3 if t<1.5 else .7,look=(d*.6,0) if t<1.5 else (d*.3,-.8))
            else: c.pose(la=(.5,.35),ra=(.5,.35),le=1.4,re=1.4,brow=-.9,lid=.25,look=(d*.9,0),lean=.10)
            c.idle(1.);c.mouth('grin' if t<1.5 else ('open' if o and sin(t*20+i*pi)>0 else 'flat'))
        for i,q in enumerate(P): f=(t*1.5+i/12)%1;d=-1 if i%2 else 1;q.location=(d*(.72+.25*f),.7,1.75+.5*f) if o else (0,0,-9);q.scale=(.03+.10*f,)*3
        titles(H,t);camh(mix(mix((-1.1,-1.9,1.3),(0,-2.7,1.6),ease(t/1.2)),(0,-2.1,1.7),sm(1.95,2.15,t)),(0,.6,1.60),27,t,.007+.05*math.exp(-abs(t-2.1)*8))
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.25),[dict(i=0,t=0,tt=[('BRAZIL',.46,BRT(),1.35,3.10)],kind='pawn',n=36,d=.62,ts=.9,dt=.036,vals=['80,000','160,000','240,000','300,000','360,000'],tv=2.10,ne=3.12,num=(-45.6,-33.5),ns=.44),dict(i=1,t=3.15,tt=[('ARGENTINA',.33,ART(),3.15,5.12)],kind='pawn',n=10,d=.50,ts=3.3,dt=.06,vals=['20,000','40,000','60,000','80,000','100,000'],tv=4.22,num=(-57.5,-46.5),ns=.44,ne=5.12)],(5.20,'1 : 0 BRAZIL!',.36,0))
def cart(p=None,k=1.):
    """shopping cart, front toward -y"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('crw',(.72,.75,.80),.3,.7);h=mat('crh',(.9,.05,.04),.4)
    for z,w in((.30,.40),(.46,.46),(.64,.52)): [cap((-w/2,y,z),(w/2,y,z),.012,m,e) for y in(-.42,.36)];[cap((d*w/2,-.42,z),(d*w/2,.36,z),.012,m,e) for d in(-1,1)]
    for i in range(6): y=-.42+.156*i;[cap((d*.20,y,.30),(d*.26,y,.64),.008,m,e) for d in(-1,1)];cap((-.20,y,.30),(.20,y,.30),.008,m,e)
    for i in range(4): x=-.15+.10*i;cap((x,-.42,.30),(x*1.3,-.42,.64),.008,m,e)
    cap((-.28,.50,.80),(.28,.50,.80),.026,h,e);[cap((d*.26,.36,.64),(d*.28,.50,.80),.014,m,e) for d in(-1,1)];[(cap((d*.18,y,.30),(d*.18,y,.08),.012,m,e),cyl((d*.18,y,.06),.06,.035,BLK(),e,(0,pi/2,0))) for d in(-1,1) for y in(-.34,.30)];return e
def d_sea(): return D.count(('ROUND 2: THE SEA',.25,Y_(2.3),.05,1.05),[dict(i=0,t=0,tt=[('BRAZIL',.46,BRT(),1.14,3.22)],kind='sub',n=4,k=3.1,org=(-50.5,-34,2,7.,6.),ts=1.35,dt=.16,vals=['1','2','3','4'],tv=1.95,num=(-40.3,-28.5),ns=1.0,ne=3.25),dict(i=1,t=3.28,tt=[('ARGENTINA',.33,ART(),3.29,99)],vals=['0'],tv=4.83,num=(-55.0,-42.5),ns=1.0,ne=99)])
def d_shop():
    room((.10,.13,.20));c=cart(None,1.);c.location=(.0,.05,0);s=submarine(None,.24);s.parent=c;s.location=(0,-.05,.60);s.rotation_euler=(-.35,0,.15);a=agn((0,.82,0),0,'grin',.96);tg=emp((.24,-.40,.62),c);box((0,0,0),(.26,.012,.17),mat('tgp',(1,.80,.05),.5),tg,bev=.01);text('SALE',(0,-.010,0),.085,RED(),tg,ext=.002);[box((d*1.35,2.0,.8+.62*j),(.9,.5,.05),STEEL(),None,bev=.01) for d in(-1,1) for j in range(3)];r=random.Random(2);[box((d*1.35+.26*i-.26,1.85,.96+.62*j),(.18,.18,.26),mat('bxx%d'%((i+j)%4),((.8,.1,.1),(.1,.4,.8),(.9,.6,.05),(.1,.55,.2))[(i+j)%4],.6),None,bev=.02) for d in(-1,1) for i in range(3) for j in range(2)];key3((0,.7,1.4),1.3);H=hud(("THEY'RE SHOPPING!",.265,Y_(2.4),.10,99),y=.92)
    def u(p,t): x=mix(1.6,0,ease(t/.6));c.location=(x,.05,.012*abs(sin(t*30))*(t<.6));a.root.location=(x,.82,.05*abs(sin(t*12)));c.rotation_euler=(0,0,.10*sin(t*5));tg.rotation_euler=(0,.25*sin(t*9),0);a.pose(la=(1.15,.05),ra=(1.15,.05),le=.35,re=.35,brow=.3,look=(.3*sin(t*3),-.4));a.idle(1.);a.mouth('grin');titles(H,t);camh(mix((-.9,-1.9,1.0),(0,-2.6,1.55),ease(t/.9)),(0,.5,mix(1.1,1.48,ease(t/.9))),27,t,.008)
    return u
def e_sky(): return D.count(('ROUND 3: THE SKY',.25,Y_(2.3),.05,1.28),[dict(i=0,t=0,tt=[('BRAZIL',.46,BRT(),1.36,2.62),('BRAND NEW!',.38,Y_(2.4),2.68,3.52)],kind='jet',n=20,k=1.9,org=(-66,2,5,7.4,7.6),z=1.5,ts=1.0,dt=.045,vals=['10','20','32','44','52'],tv=2.0,num=(-43.5,-31.5),ns=.95,ne=3.5),dict(i=1,t=3.58,tt=[('ARGENTINA',.33,ART(),3.60,4.98),('...USED.',.42,WE(2.),5.04,99)],kind='jet',n=9,k=1.8,org=(-70,-26,3,6.6,8.),z=1.35,ts=3.75,dt=.05,vals=['6','12','18','24'],tv=4.40,num=(-53.5,-41),ns=.9)])
def e_thrift():
    daysky();box((0,20,-.05),(60,60,.1),mat('rwy',(.10,.10,.11),.9,noise=16),None,bev=0);j=jet(None,.72);a=agn((-.72,.35,.07),.35,'grin',.92);tp=mat('dct',(.55,.56,.58),.5,.3);[box((x,y,z),(.26,.20,.02),tp,j,bev=.005,rot=(0,0,q)) for x,y,z,q in((.05,-.4,.33,.5),(.55,.45,.10,-.4),(-.55,.6,.10,.3))];tg=emp((.60,-.35,1.15));box((0,0,0),(.52,.02,.34),mat('tgp',(1,.80,.05),.5),tg,bev=.02);text('USED',(0,-.016,.05),.13,RED(),tg,ext=.002);text('24 JETS',(0,-.016,-.08),.085,BLK(),tg,ext=.002);P=smoke(18,(.25,.25,.27),.55);H=hud(('THRIFT STORE VIBES',.25,RDK(),.08,.92),('BUT HEY...',.36,BLK(),.98,1.60),('THEY FLY!!',.42,RDK(),1.66,99),y=.92)
    def u(p,t):
        o=max(0,t-1.55);j.location=(.36,1.35,.62+1.5*o*o+.015*sin(t*40)*(t<1.6));j.rotation_euler=(-.30*min(1,o*2),.10*sin(t*7)*(o>0),.45);tg.location=(.56,-.15,.48+.03*sin(t*6)-3*o*o);tg.rotation_euler=(0,.15*sin(t*7),0);(a.pose(la=(.4,.1),ra=(1.5,-.45),le=.4,re=.6,brow=.3,look=(.7,0)) if t<1.6 else yes(a));a.idle(1.);a.mouth('grin' if t<1.6 else 'open')
        for i,q in enumerate(P): f=(t*1.6+i/18)%1;q.location=(.0+.35*f*sin(i),2.1+.9*f,.62+1.5*o*o+.3*f);q.scale=(.05+.20*f,)*3
        titles(H,t);camh(mix((1.0,-2.2,.8),(-.05,-2.9,1.5),ease(t/1.2)),(0,.8,mix(1.1,1.50,ease(t/1.2))),27,t,.010+.03*math.exp(-abs(t-1.7)*8))
    return u
# ================================================================ STRATEGY
def g_march():
    M=D.map();b=bra(M.P(-48,-14.5,M.top),0,'smirk',.95);a=agn(M.P(-62,-34,M.top),0,'flat',.60);[lean(c) for c in(b,a)];S0=M.P(-58.6,-34.4,M.top);S1=M.P(-48.6,-17.0,M.top);dm=mat('dsh',(1,.8,.1),.5,emit=1.6);n=20;DS=[(box(S0.lerp(S1,(i+.4)/n)+Vector((0,0,.05)),(.15,.06,.03),dm,None,bev=0,rot=(0,0,math.atan2((S1-S0)[1],(S1-S0)[0]))),i/n) for i in range(n)];PW=[pawn('s',(0,0,-9),.55) for _ in range(6)];Dr=sweat(a)
    H=hud(('THE STRATEGY',.31,Y_(2.3),.10,1.0),('3x BIGGER!!',.42,BRT(),1.72,2.92),*[('%s KM'%format(500*i,','),.42,WE(2.),3.35+.42*(i-1),3.35+.42*i if i<4 else 5.42) for i in range(1,5)],('AND THE BORDER?',.28,RG(),5.48,99))
    def u(p,t):
        k=min(.97,max(0,(t-3.0)/2.3));q=S0.lerp(S1,.47*k*2 if k<.5 else .47+.0*k) if 0 else S0.lerp(S1,k*.80);w=t*13
        a.root.location=q+Vector((0,0,.05*abs(sin(w))*(t>3)));a.pose(la=(.9*sin(w),.1),ra=(-.9*sin(w),.1),le=.6,re=.6,brow=-.3 if t<4.4 else .8,lean=.1) if t>3 else a.pose(la=(.4,.1),ra=(2.35,-.5),le=.4,re=1.6,look=(.5,.5));a.idle(1.);a.mouth('flat' if t<4.4 else 'open');drip(Dr,t if t>3.6 else -9)
        for i,o in enumerate(PW): o.location=q+Vector((-.18*(i//2+1)-.10,-.34-.24*(i//2)+(.24 if i%2 else 0),.04*abs(sin(w+i))));o.scale=(.55*pops(t,2.9+.05*i),)*3
        (yes(b) if 1.7<t<2.9 else cross_(b));b.idle(1.);b.mouth('grin');[hid(o,x>k*.80 or t<3) for o,x in DS];s_=1+.05*sm(1.7,1.9,t)*(1-sm(2.7,2.9,t));M.c['Brazil'].scale=(1,1,1+1.4*sm(1.68,1.95,t)*(1-sm(2.75,2.95,t)));b.root.location.z=M.top+.23*sm(1.68,1.95,t)*(1-sm(2.75,2.95,t));titles(H,t)
        v0=(M.P(-58,-24,.3),12.0,.86,-.12);v1=(M.P(-53,-18,.3),10.4,.72,.10);v2=(q+Vector((.35,.25,.45)),4.6,.62,.12);k1=sm(1.3,1.9,t);k2=sm(2.85,3.3,t);v=tuple(mix(mix(x,y,k1),z,k2) if not isinstance(x,Vector) else x.lerp(y,k1).lerp(z,k2) for x,y,z in zip(v0,v1,v2));look(*v,t=t,amt=.008)
    return u
def g_falls():
    W_((.30,.52,.80),1.,(.86,.92,.95));clouds(22,9,6,(.96,.97,.98));light((-4,-5,7),(0,1,1),900,.8,(1,.94,.82));light((4,-4,3),(0,1,1),260,1,(.6,.8,1));rk=mat('clf',(.24,.15,.09),.95,noise=7);gr=mat('jgl',(.05,.24,.05),.95,noise=14);r=random.Random(3);box((0,2.6,-.2),(9,2.6,3.6),rk,None,bev=.08);[sph((r.uniform(-3.4,3.4),1.75+r.uniform(0,1.6),1.62+r.uniform(0,.1)),(r.uniform(.25,.5),r.uniform(.2,.4),r.uniform(.16,.34)),gr,None,seg=12) for _ in range(34) ]
    wt=mat('wfl',(.86,.95,1),.35,emit=.35);wd=mat('wfd',(.60,.82,.95),.35,emit=.2);F=[]
    for x,w in((-1.35,.75),(-.05,1.35),(1.40,.70)):
        box((x,2.1,1.66),(w,1.6,.10),wd,None,bev=.02)
        for i in range(int(w/.09)): xx=x-w/2+.045+.09*i;cap((xx,1.22,1.66),(xx,1.10,-.6),.050,wt if i%2 else wd);F.append((sph((xx,1.05,0),(.05,.05,.17),wt,None,seg=8),r.random(),xx))
    Pp=smoke(22,(.95,.97,1),.55);s=Sea(cy=0,w=20,d=6,amp=.10,col=(.02,.22,.30));s_z=0;e=emp((0,1.45,1.72));wd_=mat('brl',(.42,.22,.08),.8,noise=16);lathe([(.24,-.02),(.31,.20),(.33,.36),(.30,.54),(.27,.56)],wd_,e,26);[tor((0,0,z),q,.018,DST(),e) for z,q in((.10,.285),(.46,.325))];a=agn((0,.0,.16),0,'open',.62);a.root.parent=e;Dr=sweat(a);H=hud(('GIANT WATERFALLS!',.27,RDK(),.08,1.12),('NOPE.',.60,BLK(),1.18,99),y=.92)
    def u(p,t):
        s.set(t);o=t>1.15;x=max(0,t-1.2);e.location=(.03*sin(t*14)*(not o),mix(2.0,1.42,ease(t/.8))+(1.6*x*x),1.74+.03*sin(t*9)+.0*x);e.rotation_euler=(.10*sin(t*8)-.10*(not o),.10*sin(t*7),(pi*sm(1.25,1.5,t)));(a.pose(la=(2.7,.4+.2*sin(t*20)),ra=(2.7,.4-.2*sin(t*20)),le=.2,re=.2,brow=.9,look=(0,-.9)) if not o else a.pose(la=(1.2,-.3),ra=(1.2,-.3),le=1.5,re=1.5,brow=-.5,lid=.3));a.idle(1.);a.mouth('open' if not o else 'flat');drip(Dr,t)
        for q,f,xx in F: k=(t*1.5+f)%1;q.location=(xx,1.04,1.6-2.1*k*k-.1*k)
        for i,q in enumerate(Pp): f=(t*.7+i/22)%1;q.location=(-1.9+3.8*((i*.381)%1),.85-.2*f,-.05+.75*f);q.scale=(.09+.17*f,)*3
        titles(H,t);camh(mix((1.2,-2.4,.5),(0,-2.7,1.75),ease(t/1.0)),mix((0,1.2,1.0),(0,1.2,1.92),ease(t/1.0)),27,t,.014)
    return u
# ================================================================ PARTNERS
def h_call():
    M=D.map();b=bra(M.P(-49,-16,M.top),0,'open',.95);a=agn(M.P(-65,-35.5,M.top),0,'open',.86);[handset(c) for c in(b,a)];[lean(c,-.2) for c in(b,a)];pn=panda(M.P(-58.5,-8.5,M.top),0,'grin',.80);tg=tiger(M.P(-41.0,-8.5,M.top),0,'grin',.80);us=am(M.P(-57.0,-37.5,.0),0,'grin',.86);bt=boat_(None,.55);bt.location=M.P(-57.0,-37.5,-.02);G_=[(pn,2.85),(tg,3.36),(us,6.70)]
    iv=emp((0,0,0));box((0,0,0),(.62,.02,.40),PAP(),iv,bev=.01);text('BRICS',(0,-.014,.06),.13,NV2(),iv,ext=.002);text('INVITE',(0,-.014,-.09),.085,BLK(),iv,ext=.002)
    H=hud(('THE PARTNERS!',.29,Y_(2.3),.10,.98),('BRAZIL CALLS...',.28,BRT(),1.05,1.98),('BRICS SQUAD!',.35,Y_(2.4),2.03,2.80),('CHINA!',.46,CHT(),2.85,3.32),('INDIA!',.46,INT(),3.36,3.98),('ARGENTINA?',.33,ART(),4.04,5.60),('NAH.',.62,RG(),5.66,6.36),('AMERICA!!',.42,WE(2.),6.70,99));P0=M.P(-65,-35.5,M.top)
    v0=(M.P(-49,-15,1.0),6.0,.60,-.15);v1=(M.P(-49.5,-13,.85),7.2,.60,.05);v2=(P0+Vector((.30,0,.85)),4.7,.52,-.10)
    def u(p,t):
        for i,(c,on) in enumerate(((b,1.<t<3.9),(a,t>6.2))): (c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3,look=(0,0)) if i==0 or t>6.2 or t<4.0 else (c.pose(la=(1.25,.1),ra=(.4,.1),le=.6,re=.4,brow=.5,look=(-.3,-.4)) if t<5.6 else c.pose(la=(2.4,.9),ra=(.4,.1),le=.1,re=.4,brow=-.5,lid=.3)));c.idle(1.);c.mouth('open' if on and sin(t*15)>0 else 'grin' if i==0 else 'flat')
        for c,d in G_: z=sm(d-.16,d+.02,t);y0=M.top if c is not us else .16;c.root.location.z=mix(5.,y0,z**2)+.10*abs(sin(t*8))*(t>d+.1);hid(c.root,t<d-.18);yes(c) if t>d else c.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2);c.idle(1.)
        hid(bt,t<6.5);x=max(0,t-5.62);iv.location=P0+Vector((-.42-2.4*x,-.52+0*x,.95+1.6*x-2.0*x*x));iv.rotation_euler=(-.4+5*x,6*x,.1);iv.scale=(pops(t,4.65) if t<6.6 else .001,)*3;titles(H,t)
        k=sm(2.0,2.5,t);v=(v0[0].lerp(v1[0],k),mix(v0[1],v1[1],k)*(1.3-.3*ease(t/1.)),v0[2],mix(v0[3],v1[3],k))
        if t>3.92: v=fly(v1,v2,(t-3.92)/.42,2.5);w=sm(6.4,6.75,t);v=(v[0]+Vector((.28*w,0,0)),v[1]+.5*w,v[2],v[3])
        look(*v,t=t,amt=.007+.05*math.exp(-abs(t-2.87)*9)+.05*math.exp(-abs(t-3.38)*9)+.05*math.exp(-abs(t-6.72)*9))
    return u
def i_war():
    M=D.map();uy=gm._fmat('uy',(-58.44*M.kx,-53.13*M.kx,-34.93*M.u,-30.1*M.u));R=[M._r(r) for r in gm.data()['Uruguay']];U=gm._poly(R,-.06,M.top+.10,uy,None,mat('gwl',(1,1,1),.5,emit=1.6));c0=M.P(-56.,-32.8,0);b=bra(M.P(-51.8,-28.6,M.top),0,'flat',.60);a=agn(M.P(-60.6,-33.8,M.top),0,'flat',.60);y=ury(M.P(-55.9,-32.9,M.top+.12),0,'grin',.62);[lean(c) for c in(a,b,y)];C=Conf(44,5,.0);PW=[(pawn('sg'[i%2],(0,0,-9),.42),i) for i in range(12)];P=smoke(16,(.80,.74,.64),.55);cr=emp((0,0,0))
    H=hud(('PLOT TWIST...',.33,WE(2.),.12,.98),('THEY HAD A WAR!',.28,RG(),1.06,2.36),('3 YEARS LONG',.33,Y_(2.3),2.42,3.28),('WHO WON?',.42,WE(2.),3.34,4.36),('URUGUAY!!',.42,Y_(2.5),4.42,5.00),('BRO, WHAT?!',.38,RG(),5.05,99))
    def u(p,t):
        o=t>4.38;f=1.0<t<4.3;k=ease((t-4.36)/.22);U.location.z=-.30+.30*k;hid(U,not o);y.root.location.z=mix(-2.,M.top+.12,k)+.10*abs(sin(t*9))*o;hid(y.root,not o);yes(y);y.idle(1.);y.mouth('open' if sin(t*12)>0 else 'grin')
        for i,(c,d) in enumerate(((a,1),(b,-1))): (fists(c,t,i,d) if not o else c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(d*.8,0)));c.idle(1.);c.mouth('open' if o else ('smirk' if t<1 else 'flat'))
        for q,i in PW: s_=-1 if i%2==0 else 1;w=t*9+i*1.7;q.location=c0+Vector((s_*(.17+.14*(i%3)+.10*sin(w)),-.42+.17*(i//2),.10+.06*abs(sin(w*1.3)))) if f else (0,0,-9);q.rotation_euler=(0,-s_*.3*abs(sin(w)),0)
        for i,q in enumerate(P): z=(t*1.3+i/16)%1;q.location=c0+Vector((.42*sin(i*2.4),.38*cos(i*1.7),.10+.42*z)) if f else (0,0,-9);q.scale=(.05+.13*z,)*3
        for q,x,yy,f_,w in C.o: z=(f_+(t-4.4)*.45)%1;q.location=(c0+Vector((x*.8,yy,2.2-2.2*z))) if o else (0,0,-9);q.rotation_euler=(t*w,f_*6,t*w*.7)
        titles(H,t);v0=(c0+Vector((0,.15,.5)),mix(6.5,3.7,ease(t/1.4)),.66,-.2+.10*t*(t<4.3)+.43*(t>=4.3));v=(v0[0]+Vector((0,0,.12*k)),v0[1]-.5*k,v0[2]-.10*k,mix(v0[3],0,k));look(*v,t=t,amt=.008+.07*math.exp(-abs(t-4.45)*8))
    return u
def j_check():
    """quiet: both check each other's reactor barrel, then shake hands"""
    W_((.03,.04,.07),.6,(.10,.10,.14));floor((.10,.11,.13),.4);b=bra((-.56,.85,0),.35,'flat',.94);a=agn((.56,.85,0),-.35,'flat',.94);sl=mat('sel',(.12,.75,.28),.4,emit=.7);dm=mat('atm_',(1,.75,.08),.5,emit=.3);X=[]
    for d,c in((-1,(.05,.30,.10)),(1,(.22,.45,.70))):
        e=emp((d*.60,.12,0));cyl((0,0,.32),.24,.64,mat('bar%d'%d,c,.5),e,bev=.03);[tor((0,0,z),.243,.016,STEEL(),e) for z in(.16,.48)];q=emp((0,-.245,.33),e);sph((0,0,0),(.022,)*3,dm,q);[setattr(tor((0,0,0),.085,.007,dm,q,(pi/2,0,0)),'scale',(1,.38,1)) if 0 else tor((0,0,0),.085,.007,dm,q,(pi/2+.0,g_,0)).__setattr__('scale',(1,.40,1)) for g_ in(0,1.05,2.1)];s_=emp((.0,-.10,.67),e);box((0,0,0),(.20,.12,.05),sl,s_,bev=.015);X.append(s_)
    light((-1.6,-2.4,3.2),(0,.7,1.1),210,.8,(1,.88,.70));light((2.2,-1.8,2.6),(0,.7,1.1),120,.8,(.6,.75,1));H=hud(('SECRET NUCLEAR PROGRAMS',.185,WE(1.5),1.75,3.05),('NOW: THEY CHECK EACH OTHER',.155,Y_(1.8),3.75,99),y=.90)
    def u(p,t):
        o=t>3.2;k=sm(3.2,3.6,t);s2=sm(4.6,4.95,t)
        for i,(c,d) in enumerate(((b,1),(a,-1))):
            if s2>.5: c.pose(**{('ra' if d>0 else 'la'):(1.28,-.42),('la' if d>0 else 'ra'):(.35,.1)},le=.25,re=.25,brow=.25,look=(d*.6,0))
            else: c.pose(la=(.8*k+.35,.05),ra=(.8*k+.35,.05),le=.5,re=.5,brow=.15,look=(d*.6*k,-.6),head=(.12,0,d*.18*k))
            c.idle(1.);c.mouth('smirk' if s2>.5 else 'flat');c.root.rotation_euler=(0,0,d*mix(.12,.45,k))
        for i,q in enumerate(X): q.scale=(pops(t,3.72+.35*i),)*3
        titles(H,t);camh(mix((-.35,-2.6,1.3),(.15,-2.75,1.5),ease(p)),(0,.6,1.42),27,t,.003)
    return u
def m_end(): return D.end(.50,1.23,1.97,2.60)
CUTS=[(0,a_sink,'cut'),(3.92,a_why,'cut'),(5.10,b_vs,'whip'),(7.66,b_who,'cut'),(8.60,b_ball,'cut'),(11.65,c_sold,'whip'),(17.98,d_sea,'whip'),(23.20,d_shop,'cut'),(24.58,e_sky,'whip'),(30.50,e_thrift,'cut'),(32.82,g_march,'whip'),(39.00,g_falls,'cut'),(41.28,h_call,'whip'),(49.30,i_war,'whip'),(55.45,j_check,'black'),(61.65,m_end,'whip')]
END=65.0
