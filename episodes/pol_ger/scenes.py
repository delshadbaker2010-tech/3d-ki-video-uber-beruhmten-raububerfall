"""Poland vs. Germany as a debate about numbers on the 3D flag map: Wojtek the soldier bear, soldiers, tanks, money, 80 km from the border to Berlin, the fax machine, America in both. The serious part (1939) stays quiet: flowers, then both as partners today."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
wbear=_load('rou_can','rou_can/scenes.py').wbear;am=_load('usa_mexico','usa_mexico/scenes.py').am
NAT.update(pol=('wwr',0))
def pol(loc,rz=0,mood='smirk',k=1.):
    """Poland: white and red, four-cornered field cap"""
    c=nat('pol',loc,rz,mood,k);H=c.head;r_=JM('r',REDC);w=JM('w',WHC);cyl((0,.02,.60),.385,.20,r_,H,bev=.03);box((0,.02,.77),(.62,.62,.12),r_,H,bev=.04,rot=(0,0,pi/4));tor((0,.02,.56),.385,.035,w,H);sph((0,-.34,.52),(.25,.19,.028),BLK(),H);star((0,-.375,.66),.06,mat('sty_',(1,.80,.05),.5,emit=.4),H);return c
def armybear(loc,rz=0,mood='grin',k=1.):
    c=wbear(loc,rz,mood,k);H=c.head;g=mat('olv',(.13,.15,.05),.8,noise=14);sph((.05,.0,.70),(.33,.30,.12),g,H);star((-.05,-.29,.72),.055,mat('sty_',(1,.80,.05),.5,emit=.4),H,(-.4,0,0));s_=JM('w',WHC)
    for d in(-1,1):
        q=emp((d*.335,-.10,1.02),c.body);box((0,0,0),(.035,.17,.17),g,q,bev=.01);[box((d*.022,0,.035-.055*i),(.012,.13,.022),s_,q,bev=0) for i in range(2)]
    tor((0,0,1.10),.19,.028,g,c.body);return c
PLT=lambda:mat('plt',(1,.24,.30),.4,emit=2.2)
A_=dict(n='Poland',t='POLAND',h=.50,flag=('pl',{}),f=pol,at=(19.4,53.0),view=(19.4,51.7,5.9,.74,.06),num=(19.4,47.6),col=PLT,pc='r',tk=(.17,.25,.09),k=.76,win=3.2)
B_=dict(n='Germany',t='GERMANY',h=.42,flag=('de',{'panel':2}),f=ger,at=(10.2,51.9),view=(10.4,50.9,6.6,.74,-.06),num=(10.3,46.0),col=DEY,pc='y',tk=(.20,.22,.17),k=.80,win=3.2)
D=Duel(A_,B_,(1,31,44.5,58.5),.55,51.,((9.8,47.5,.28),(11.2,47.4,.30),(12.6,47.5,.28),(19.6,49.3,.24),(20.4,49.3,.24)))
# ================================================================ HOOK
def a_bear():
    W_((.42,.50,.52),1.,(.85,.80,.68));clouds(18,9,6,(.96,.94,.90));box((0,8,-.06),(50,30,.1),mat('dst_',(.34,.27,.15),.95,noise=8),None,bev=0);light((-4,-4,6),(0,1,1),820,.8,(1,.92,.76));light((3.5,-3,3),(0,1,1),260,1,(.7,.8,1));t_=mat('tnt',(.22,.24,.10),.9,noise=10)
    for x,y in((-2.2,5.),(2.3,5.4)): cyl((x,y,.62),1.15,1.25,t_,None,r2=.02,v=4,bev=0)
    b=armybear((0,.4,0),0,'flat',1.08);P=[(pol((x,y,0),0,'flat',.80),i) for i,(x,y) in enumerate(((-.92,1.5),(.92,1.5),(-.55,2.7),(.55,2.7)))];S_=smoke(14,(.62,.55,.42),.4);H=hud(('A REAL BEAR...',.33,WE(2.),.95,2.2),('IN THE ARMY!',.38,BLK(),2.24,3.14),('WITH A RANK!!',.36,RDK(),3.2,99),y=.92)
    def u(p,t):
        m_=t<3.0;w=t*9
        for c,i in [(b,0)]+P:
            c.root.location.z=.07*abs(sin(w))*m_;(c.pose(la=(.4+.75*sin(w),.08),ra=(.4-.75*sin(w),.08),le=.5,re=.5,brow=-.2) if m_ else c.pose(la=(.25,.05),ra=(2.15,.75),le=.1,re=1.9,brow=-.1));c.idle(1.);c.mouth('flat' if c is not b or t<3.2 else 'grin')
        for i,o in enumerate(S_): f=(t*1.4+i/14)%1;o.location=(-1.+2.*((i*.38)%1),.3+2.4*((i*.61)%1),.04+.3*f) if m_ else (0,0,-9);o.scale=(.04+.13*f,)*3
        titles(H,t);camh(mix(mix((.9,-1.5,.45),(-.1,-2.6,1.2),ease(t/2.2)),(0,-2.35,1.5),sm(3.0,3.2,t)),(0,.7,mix(1.0,1.52,ease(t/1.6))),27,t,.012+.04*math.exp(-abs(t-3.22)*8))
    return u
def a_corp():
    ring_();b=armybear((.05,.5,0),0,'grin',1.05);b.g=shades(b.head,True);C=Conf(34,4,.7);H=hud(('CORPORAL BEAR',.31,Y_(2.4),.05,1.40),('BRO, WHAT?!',.40,RG(),1.46,99),y=.92)
    def u(p,t): C(t);cross_(b);b.root.location.z=.05*abs(sin(t*8));b.idle(1.);b.mouth('grin');titles(H,t);camh(mix((-1.1,-1.6,.8),(0,-2.7,1.6),ease(t/1.3)),(0,.5,1.62),27,t,.008+.04*math.exp(-abs(t-1.5)*8))
    return u
def b_vs(): return D.vs(.05,.90,.64)
def b_who(): return D.who()
def b_chat():
    room((.07,.09,.20));a=pol((-.42,.75,0),.35,'flat',.95);b=ger((.42,.75,0),-.35,'flat',.95);key3((0,.7,1.4),1.25);W=('POLAND!!','GERMANY!!','NO WAY','COOKED','CAP!!','L TAKE','BRO...','W!!');BB=[];bl=mat('bub',(.95,.95,.97),.5,emit=.35)
    for i,(x,z) in enumerate(((-.62,2.45),(.62,2.45),(-.55,2.74),(.60,2.74),(-.66,3.02),(.55,3.02)))): e=emp((x,.55,z));box((0,0,0),(.13+.082*len(W[i]),.05,.23),bl,e,bev=.05);text(W[i],(0,-.032,-.005),.105,(RED(),BLK())[i%2],e,ext=.002);BB.append((e,1.35+.17*i,z))
    H=hud(('JUST A SCENARIO',.29,WE(2.),.05,.62),('NEIGHBORS!',.38,Y_(2.3),.68,1.30),y=.88)
    def u(p,t):
        o=t>1.3
        for c,d in((a,1),(b,-1)): (c.pose(**{('ra' if d>0 else 'la'):(2.2,.5+.3*sin(t*11)),('la' if d>0 else 'ra'):(.4,.1)},le=.3,re=.3,brow=.3,look=(d*.7,0)) if not o else c.pose(la=(.5,.35),ra=(.5,.35),le=1.4,re=1.4,brow=-.8,lid=.25,look=(d*.9,0),lean=.08));c.idle(1.);c.mouth('smirk' if not o else ('open' if sin(t*18+d)>0 else 'flat'))
        for i,(e,d,z) in enumerate(BB): e.scale=(pops(t,d,9),)*3;e.location.z=z+.03*sin(t*7+i);e.rotation_euler=(0,.07*sin(t*6+i),0)
        titles(H,t);camh(mix((1.0,-1.8,1.4),(0,-2.75,1.75),ease(t/1.2)),(0,.6,mix(1.6,1.90,ease(t/1.6))),27,t,.008)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.18),[dict(i=0,t=0,tt=[('POLAND',.50,PLT(),1.25,3.50)],kind='pawn',n=24,d=.50,ps=.62,ts=.85,dt=.045,vals=['80,000','140,000','190,000','220,000'],tv=2.40,ns=.42,ne=3.7),dict(i=1,t=3.60,tt=[('GERMANY',.42,DEY(),3.62,5.0)],kind='pawn',n=20,d=.50,ps=.62,ts=3.7,dt=.045,vals=['80,000','140,000','190,000'],tv=4.32,ns=.44,ne=5.15)],(5.08,'1 : 0 POLAND!',.35,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.20),[dict(i=1,t=0,tt=[('GERMANY',.42,DEY(),1.25,2.0),('THE LEOPARD!',.35,WE(2.),2.05,2.60),('...ONLY 300?',.36,Y_(2.3),3.35,4.18)],kind='tank',n=9,d=.62,k=.95,ts=1.35,dt=.08,vals=['100','200','300'],tv=3.32,ns=.6,ne=4.3),dict(i=0,t=4.30,tt=[('POLAND',.50,PLT(),4.32,6.30)],kind='tank',n=19,d=.56,k=.95,ts=4.4,dt=.06,vals=['200','400','600+'],tv=5.35,ns=.6,ne=6.5)],(6.36,'PREPARED!!',.40,0))
def e_money():
    def x(M,F):
        g=shades(F[1].head,True);gp=M.P(10.2,51.9,M.top);N=[box((0,0,-9),(.20,.01,.10),mat('bll',(.20,.55,.22),.7),None,bev=0) for _ in range(26)]
        def u(t,v):
            o=t>5.0;g.scale=(1 if o else .001,)*3
            for i,q in enumerate(N): z=(t*.8+i/26)%1;q.location=gp+Vector((-.9+1.8*((i*.377)%1)+.1*sin(t*5+i),-.6+1.2*((i*.61)%1),2.2*(1-z))) if o else (0,0,-9);q.rotation_euler=(t*4+i,t*3+i*2,i)
            if t>4.2 : k=sm(4.75,5.1,t);return (Vector(v[0]).lerp(M.P(10.2,51.9,.75),k),mix(v[1],3.7,k),mix(v[2],.52,k),v[3])
        return u
    a=D.S[0]['view'];D.S[0]['view']=(17.0,51.3,7.0,.74,.06);r=D.count(('ROUND 3: MONEY',.27,Y_(2.3),.05,1.20),[dict(i=0,t=0,tt=[('POLAND',.50,PLT(),1.24,1.30)],kind='coin',n=24,cols=6,org=(17.2,51.6),ts=.35,dt=.03,k=.62),dict(i=1,t=1.40,tt=[('GERMANY',.42,DEY(),1.42,2.45),('$100 BILLION+',.33,Y_(2.4),2.50,3.52),('MORE THAN DOUBLE!',.255,RG(),3.60,5.0),('RICH KID!',.44,Y_(2.4),5.08,99)],kind='coin',n=60,cols=6,org=(12.0,50.7),ts=1.55,dt=.022,k=.62)],None,x);D.S[0]['view']=a;return r
# ================================================================ STRATEGY
def g_flat():
    M=D.map();a=pol(M.P(19.8,53.0,M.top),0,'grin',.76);b=ger(M.P(9.6,52.2,M.top),0,'smirk',.76);[lean(c) for c in(a,b)];BL=M.P(13.4,52.5,M.top);S0=M.P(18.6,52.0,M.top);pin=emp(BL);cap((0,0,0),(0,0,.42),.022,STEEL(),pin);star((0,0,.50),.13,mat('pns',(1,.75,.05),.4,emit=1.4),pin);TK=[]
    for i in range(7): o=emp((0,0,-9));tank2(o,mat('tkp',(.17,.25,.09),.6),.105,1);o.rotation_euler=(0,0,-pi/2);TK.append((o,i))
    dm=mat('dsh',(1,.8,.1),.5,emit=1.8);BR=M.P(14.65,52.5,M.top);DS=[(box(BR.lerp(BL,(i+.5)/7)+Vector((0,-.10,.03)),(.036,.03,.02),dm,None,bev=0),i/7) for i in range(7)];Dr=sweat(b);P=smoke(14,(.62,.55,.42),.4)
    H=hud(('THE STRATEGY',.31,Y_(2.3),.08,.80),('FLAT LAND!',.38,WE(2.),1.18,1.98),('SPEED WINS!!',.36,PLT(),2.04,3.18),('BERLIN?',.44,DEY(),3.28,3.98),('80 KM!!',.56,RG(),4.36,5.78),('UH OH...',.44,WE(2.),5.84,99))
    v0=(M.P(16.0,51.8,.2),7.8,.84,0);v1=(M.P(17.0,52.0,.3),5.2,.58,.22);v2=(M.P(13.75,52.5,.36),2.75,.60,-.05)
    def u(p,t):
        k=sm(1.6,5.6,t);h=S0.lerp(M.P(14.75,52.4,M.top),k)
        for o,i in TK: o.location=h+Vector((.30*(i//2)+.12*(i%2),-.14+.28*(i%2)-.05*(i//2),.012*abs(sin(t*30+i)))) if t>.9 else (0,0,-9);o.scale=(pops(t,1.+.05*i),)*3
        for i,q in enumerate(P): f=(t*1.6+i/14)%1;q.location=h+Vector((.35+1.0*((i*.37)%1)+.3*f,-.2+.4*((i*.61)%1),.03+.22*f)) if 1.6<t<5.6 else (0,0,-9);q.scale=(.02+.07*f,)*3
        for o,x in DS: hid(o,t<4.3+x*.5)
        pin.scale=(pops(t,3.3),)*3;pin.rotation_euler=(0,0,.5*sin(t*4));(yes(a) if t>1.6 else fists(a,t,0,-1));a.idle(1.);a.mouth('open' if t>1.6 else 'grin');(b.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(.9,-.2)) if t>3.3 else cross_(b));b.idle(1.);b.mouth('open' if t>3.3 else 'smirk');drip(Dr,t if t>3.4 else -9);titles(H,t)
        z=sm(1.0,1.6,t);v=tuple(x.lerp(y,z) if isinstance(x,Vector) else mix(x,y,z) for x,y in zip(v0,v1));v=fly(v,v2,(t-3.12)/.42,1.2) if t>3.12 else v;look(*v,t=t,amt=.009)
    return u
def g_fax():
    room((.20,.17,.12));box((0,.35,.42),(1.9,.75,.84),OAK(),None,bev=.04);g=ger((-.28,1.15,0),.08,'flat',.98);fx_=emp((.42,.22,.84));gm_=mat('fxg',(.62,.62,.58),.5);box((0,0,.13),(.66,.46,.24),gm_,fx_,bev=.04);box((0,.10,.30),(.50,.16,.14),gm_,fx_,bev=.03);[box((-.20+.075*(i%3),-.235,.17-.06*(i//3)),(.05,.02,.04),BLK(),fx_,bev=.005) for i in range(9)];led=box((.17,-.235,.17),(.20,.02,.06),mat('fxl',(.25,1,.35),.4,emit=2.),fx_,bev=.005);text('FAX',(.17,-.245,.05),.075,RED(),fx_,ext=.002);PP=[]
    for i in range(3): e=emp((0,0,-9));box((0,0,0),(.40,.012,.54),PAP(),e,bev=0);text('COPY %d'%(i+1),(0,-.010,.15),.085,BLK(),e,ext=.001);[box((0,-.009,.05-.07*j),(.28,.004,.018),mat('lin',(.35,.35,.4),.8),e,bev=0) for j in range(4)];PP.append((e,2.62+.24*i,i))
    ck=emp((-.95,1.95,2.15));cyl((0,0,0),.27,.05,WHT(),ck,(pi/2,0,0));hn=emp((0,-.035,0),ck);cap((0,0,0),(0,0,.20),.014,BLK(),hn);key3((0,.7,1.4),1.3);H=hud(('GERMANY?',.40,DEY(),.25,.92),('SENDS A FAX...',.33,WE(2.),1.55,2.55),('IN 3 COPIES!!',.36,RG(),2.62,99),y=.92)
    def u(p,t):
        fx_.location=(.42+.006*sin(t*60),.22,.84+.012*abs(sin(t*35))*(t>.9));led.scale=(1 if sin(t*22)>0 else .4,1,1);hn.rotation_euler=(0,t*7,0);g.pose(la=(.4,.1) if t<2.6 else (1.3,-.5),ra=(1.15,-.05+.2*sin(t*14)) if t<2.4 else (2.3,.3),le=.5,re=.7 if t<2.4 else .5,brow=-.2,lid=.35,look=(.6,-.6) if t<2.4 else (0,0));g.idle(1.);g.mouth('flat' if t<2.6 else 'grin')
        for e,d,i in PP: k=ease((t-d)/.30);e.location=(mix(.42,-.52+.50*i,k),mix(.25,-.12,k),mix(1.15,1.12+.03*sin(t*5+i),k)+.6*sin(pi*k)) if t>d else (0,0,-9);e.rotation_euler=(-.12,0,(1-k)*2+.06*sin(t*4+i));e.scale=(.35+.55*k,)*3
        titles(H,t);camh(mix((1.0,-1.5,1.25),(0,-2.65,1.65),ease(t/1.4)),mix((.35,.3,1.05),(0,.6,1.55),ease(t/1.4)),27,t,.007)
    return u
# ================================================================ PARTNERS
def h_call():
    M=D.map();a=pol(M.P(20.0,52.2,M.top),0,'open',.98);b=ger(M.P(9.4,51.2,M.top),0,'open',.98);[handset(c) for c in(a,b)];us=am(M.P(14.7,50.2,M.top),0,'grin',1.02);[lean(c,-.22) for c in(a,b,us)];R=random.Random(4);PW=[(pawn('b',(0,0,-9),.42),M.P(lo,la,M.top),4.05+.05*i) for i,(lo,la) in enumerate(((7.3,49.6),(8.4,49.9),(9.8,49.3),(11.4,49.6),(12.0,50.6),(11.5,48.6),(7.6,51.0),(16.6,51.6),(17.6,50.8),(21.8,53.4),(22.2,51.6),(18.0,53.2)))];Dr=sweat(us)
    H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.86),('POLAND CALLS...',.27,PLT(),.92,1.92),('AMERICA!',.46,WE(2.),1.97,2.62),('GERMANY CALLS...',.26,DEY(),2.68,3.38),('ALSO AMERICA!',.32,WE(2.),3.43,4.28),('SOLDIERS IN BOTH!',.26,SKT() if 'SKT' in globals() else WE(2.),4.36,6.08),('AWKWARD!!',.46,RG(),6.16,99))
    va=(M.P(20.0,52.2,.92),4.3,.50,.12);vb=(M.P(9.4,51.2,.92),4.3,.50,-.12);vc=(M.P(14.7,51.2,.60),6.9,.60,.0)
    def u(p,t):
        o=t>6.1
        for c,on,d in((a,.9<t<2.6,1),(b,2.6<t<4.2,-1)): (c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=.3) if t<4.3 else c.pose(la=(.4,.1),ra=(2.05,-.30),le=.4,re=1.95,brow=-.6,lid=.3,look=(-d*.9,0)));c.idle(1.);c.mouth('open' if on and sin(t*15)>0 else ('grin' if t<4.3 else 'flat'))
        z=sm(3.75,3.95,t);us.root.location.z=mix(5.,M.top,z**2);hid(us.root,t<3.72);(yes(us) if t<4.6 else us.pose(la=(1.25,.75),ra=(1.25,.75),le=.7,re=.7,brow=.6,look=(.9*sin(t*4),0)));us.idle(1.);us.mouth('grin' if t<4.6 else 'flat');drip(Dr,t if t>4.8 else -9)
        for q,v,d in PW: q.location=v;q.scale=(.42*pops(t,d+.3,9),)*3
        titles(H,t);v=(va[0],va[1]*(1.3-.3*ease(t/.9)),va[2],va[3]);v=fly(v,vb,(t-2.42)/.36,1.5) if t>2.42 else v;v=fly(vb,vc,(t-3.45)/.42,0) if t>3.45 else v;look(*v,t=t,amt=.007+.06*math.exp(-abs(t-3.95)*8))
    return u
# ================================================================ PLOT TWIST
def i_woj():
    W_((.03,.03,.05),.6,(.14,.11,.08));floor((.12,.10,.07),.6);box((0,3.0,1.7),(9,.3,4.6),mat('wlg',(.17,.17,.12),.9,noise=8),None,bev=0);b=armybear((0,.6,0),0,'grin',1.06);w=mat('crt',(.38,.26,.11),.8,noise=12);cr=emp((0,-.14,.86));box((0,0,0),(.92,.46,.38),w,cr,bev=.02);[box((0,-.238,z),(.92,.02,.05),mat('crb',(.24,.15,.06),.8),cr,bev=0) for z in(-.13,.13)];[box((d*1.35,1.9,.20+.40*j),(.80,.55,.36),w,None,bev=.02) for d in(-1,1) for j in range(2+(d>0))];tg=emp((0,0,-9));box((0,0,0),(1.16,.03,.60),STEEL(),tg,bev=.03);text('WOJTEK',(0,-.022,.10),.20,BLK(),tg,ext=.003);text('SERVICE No. ***',(0,-.022,-.14),.10,BLK(),tg,ext=.002);light((-1.6,-2.6,3.6),(0,.6,1.3),470,.5,(1,.88,.66));light((2.2,-1.8,2.8),(0,.7,1.2),230,.7,(.65,.8,1));A=[pol((d*1.02,1.35,0),-d*.35,'grin',.76) for d in(-1,1)];H=hud(('PLOT TWIST...',.33,WE(2.),.08,1.10),('THE BEAR?',.40,Y_(2.3),1.18,1.64),('WOJTEK!!',.50,PLT(),2.05,2.60),('HIS OWN NUMBER!',.28,WE(2.),2.72,4.28),('RESPECT!',.46,Y_(2.4),4.38,99),y=.92)
    def u(p,t):
        o=t>4.3;f=t>1.95;cr.location=(0,-.14,.86+.03*sin(t*6)) if t<2.6 else (0,-.14,mix(.86,.20,sm(2.6,2.8,t)));(b.pose(la=(1.12,-.10),ra=(1.12,-.10),le=.55,re=.55,brow=-.1) if t<2.6 else (cross_(b) if not o else b.pose(la=(.25,.05),ra=(2.15,.75),le=.1,re=1.9,brow=-.1)));b.root.location.z=.05*abs(sin(t*7))*(t<1.9);b.idle(1.);b.mouth('grin')
        k=sm(2.75,3.0,t);tg.location=(0,-.30,mix(3.4,.62,k)) if t>2.7 else (0,0,-9);tg.rotation_euler=(-.10,.10*sin(t*5)*math.exp(-max(0,t-3)*1.5),0)
        for c in A: hid(c.root,not f);(yes(c) if not o else c.pose(la=(.25,.05),ra=(2.15,.75),le=.1,re=1.9));c.root.location.z=.09*abs(sin(t*9))*(not o);c.idle(1.);c.mouth('open' if not o else 'grin')
        titles(H,t);camh(mix(mix((.8,-1.6,.9),(0,-2.3,1.55),ease(t/1.8)),(0,-2.75,1.5),sm(1.95,2.2,t)),(0,.5,mix(1.3,1.50,ease(t/1.8))),27,t,.007+.05*math.exp(-abs(t-2.08)*8))
    return u
# ================================================================ SERIOUS PART: no figures, no jokes
def j_1939(): return flowers(99,((.62,.02,.02),(.10,.16,.55),(.80,.80,.74)),1)
def j_today():
    M=D.map();a=pol(M.P(16.0,52.2,M.top),-.0,'flat',.80);b=ger(M.P(13.2,52.0,M.top),.0,'flat',.80);[lean(c,-.20) for c in(a,b)];H=hud(('TODAY: PARTNERS',.27,WE(1.7),.15,99))
    def u(p,t):
        k=sm(.35,.9,t)
        for c,d in((b,1),(a,-1)): c.pose(**{('ra' if d>0 else 'la'):(mix(.25,1.4,k),mix(.06,.35,k)),('la' if d>0 else 'ra'):(.25,.06)},le=.2,re=.2,brow=.2,look=(d*.6*k,0));c.idle(1.);c.mouth('smirk' if t>.9 else 'flat')
        titles(H,t);look(M.P(14.6,52.2,.62),mix(4.2,3.7,ease(p)),.50,mix(-.12,.06,p),t=t,amt=.003)
    return u
def m_end(): return D.end(.50,1.24,1.88,2.32)
CUTS=[(0,a_bear,'cut'),(3.84,a_corp,'cut'),(6.24,b_vs,'whip'),(8.30,b_who,'cut'),(9.32,b_chat,'cut'),(12.50,c_sold,'whip'),(19.02,d_tank,'whip'),(26.90,e_money,'whip'),(33.52,g_flat,'whip'),(39.84,g_fax,'cut'),(43.55,h_call,'whip'),(50.80,i_woj,'cut'),(55.96,j_1939,'black'),(59.68,j_today,'cut'),(62.00,m_end,'whip')]
END=65.05
