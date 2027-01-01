"""Mexico vs. Argentina, a friendly debate on the 3D flag map: the boxer who was angry about a shirt on the floor (2022) and said sorry a few days later, soldiers, tanks, four thousand miles of jungle and mountains, penguins, one shared American friend, fighter jets as the deciding round. Cartoon figures without any likeness, no logos, no quotes. The serious part: people who fled Argentina's dictatorship in the 1970s and found a new home in Mexico."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_m=_load('mex_bra','mex_bra/scenes.py');mex=_m.mex;jtree=_m.jtree;MXT=_m.MXT;_b=_load('bra_arg','bra_arg/scenes.py');ART=_b.ART;_a=_load('arg_eng','arg_eng/scenes.py');arg=_a.arg;ball_=_a.ball_;stad=_a.stad;Crowd=_a.Crowd
am=_load('usa_mexico','usa_mexico/scenes.py').am;_fs=_load('fin_swe','fin_swe/scenes.py');grown=_fs.grown;home=_fs.home;scase=_fs.scase;_bp=_load('bra_por','bra_por/scenes.py');beach_=_bp.beach_;dusk=_bp.dusk;heart_=_load('ind_jpn','ind_jpn/scenes.py').heart_;handset=_load('emu_war','emu_war/scenes.py').handset;bigphone=_load('us_world','us_world/scenes.py').bigphone;Pingu=_load('duel','duel.py').Pingu
INK=lambda:mat('ink',(.010,.010,.013),.95);UST=lambda:mat('ust',(.35,.62,1),.4,emit=2.3);SC=('JUST A SCENARIO',.15,lambda:WE(1.7))
def usa_(loc,rz=0,mood='smirk',k=1.): return am(loc,rz,mood,1.03*k)
def boxr(loc,rz=0,mood='flat',k=1.):
    """a cartoon boxer: big red gloves and a gold belt"""
    c=mex(loc,rz,mood,k);r=mat('bxg',(.75,.02,.03),.3);w=mat('bxw',(.92,.91,.88),.6)
    for a in c.arm: sph((0,-.03,-.47),(.185,.175,.20),r,a,seg=22);cyl((0,0,-.28),.11,.10,w,a,bev=.02)
    g=G();o=tor((0,0,.60),.335,.045,mat('blt2',(.05,.03,.02),.5),c.body);o.scale=(1,.90,1.3);cyl((0,-.33,.60),.14,.05,g,c.body,(pi/2,0,0),bev=.015);star((0,-.365,.60),.07,WHT(),c.body);return c
def ten(loc,rz=0,mood='grin',k=1.): c=arg(loc,rz,mood,k);text('10',(0,-.285,.80),.22,BLK(),c.body,ext=.004);return c
def tee(p=None,k=1.):
    """a green shirt"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('tee',(.01,.30,.10),.85,noise=10);box((0,0,0),(.56,.09,.72),m,e,bev=.04);[box((d*.37,0,.22),(.30,.09,.24),m,e,bev=.04,rot=(0,d*.45,0)) for d in(-1,1)];tor((0,-.01,.35),.11,.028,WHT(),e);box((0,-.05,.06),(.40,.01,.06),WHT(),e,bev=0);box((0,-.05,-.05),(.40,.01,.06),mat('ter',REDC,.7),e,bev=0);return e
A_=dict(n='Mexico',t='MEXICO',h=.46,flag=('mx',{}),f=mex,at=(-103.5,25.5),view=(-101.5,21.5,7.0,.76,.05),num=(-104.0,11.0),col=MXT,pc='r',tk=(.16,.28,.14),k=.86,win=3.5)
B_=dict(n='Argentina',t='ARGENTINA',h=.33,flag=('ar',{}),f=agn,at=(-65.0,-33.5),view=(-63,-36.5,7.0,.74,-.10),num=(-55.5,-47.0),col=ART,pc='s',tk=(.25,.45,.70),k=.80,win=3.5)
D=Duel(A_,B_,(-132,-20,-58,52),.17,10.,tuple((-70.2+.35*sin(i*2.1),-50+3.0*i,.26+.10*(i%3)) for i in range(14)))
# ================================================================ HOOK
def a_shirt():
    P=stad(False,60,3);W=Crowd(P);b=boxr((-.62,.95,0),.35,'flat',1.0);a=ten((.68,1.0,0),-.35,'grin',.90);s=tee(None,.80);s.location=(.12,.02,.07);s.rotation_euler=(-pi/2+.10,0,.35);S2=sweat(a);H=hud(('HE THREATENED...',.225,INK(),.05,1.96),('MESSI!!',.56,RDK(),2.02,2.66),('OVER A SHIRT?!',.33,RDK(),2.72,99),y=.92)
    def u(p,t):
        W(t);o=t>2.7;q=max(0,sin(t*11))
        b.pose(la=(1.55,-.15),ra=(1.55+.1*q,.05),le=.15+1.3*(1-q),re=.15+1.3*q,brow=-.95,lid=.25,look=(.7,0) if not o else (.5,-.7),lean=.10*q) if not o else b.pose(la=(.9,.1),ra=(1.35,.15),le=1.2,re=.1,brow=-.9,lid=.2,look=(.6,-.8))
        a.pose(la=(1.2,.5),ra=(1.2,.5),le=.6,re=.6,brow=.2,look=(-.5,0)) if t<2. else a.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.95,look=(-.7,0) if not o else (-.4,-.9))
        b.root.location.x=mix(-.05,-.62,sm(1.45,1.8,t));b.root.location.y=mix(.35,.95,sm(1.45,1.8,t));a.root.location.x=mix(2.4,.68,ease((t-1.45)/.35));a.root.location.z=-9 if t<1.45 else 0;[c.idle(1.) for c in(a,b)];b.mouth('open' if sin(t*13)>-.2 else 'flat');a.mouth('grin' if t<2. else 'open');drip(S2,t if t>2. else -9);titles(H,t)
        z=sm(2.6,2.85,t);camh(mix(mix((.7,-1.9,1.0),(0,-2.75,1.55),sm(.0,1.8,t)),(.2,-2.1,2.75),z),mix(mix((0,.4,1.5),(0,1.,1.42),sm(1.2,1.8,t)),(.02,.55,.72),z),28,t,.012+.05*math.exp(-abs(t-2.05)*8)+.05*math.exp(-abs(t-2.85)*8))
    return u
def a_sorry():
    P=stad(False,60,3);W=Crowd(P);b=boxr((-.48,.95,0),.45,'sad',.98);a=ten((.56,1.0,0),-.45,'smirk',.90);HT=[heart_(None,.17) for _ in range(6)];h=heart_(None,.55);H=hud(('DAYS LATER...',.33,INK(),.03,.74),('"SORRY!"',.50,RDK(),.78,99),y=.92)
    def u(p,t):
        o=t>.74;h.location=(-.10,.42,1.15+.04*sin(t*9));h.scale=(.55*pops(t,.72),)*3
        b.pose(la=(.5,.1),ra=(.5,.1),le=.5,re=.5,brow=.9,look=(.5,-.5)) if not o else b.pose(la=(1.35,-.35),ra=(1.35,-.35),le=.3,re=.3,brow=.95,look=(.7,.1),head=(.1,0,.15*sin(t*6)));a.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.2,look=(-.7,0)) if not o else a.pose(la=(2.6,.3),ra=(1.4,.5),le=.2,re=.3,brow=.3,look=(-.7,0))
        [c.idle(1.) for c in(a,b)];b.mouth('sad' if not o else 'open');a.mouth('smirk' if not o else 'grin')
        for i,x in enumerate(HT): f=(t*.7+i/6)%1;x.location=(-.9+1.8*((i*.37)%1),1.6,.9+1.5*f) if o else (0,0,-9);x.rotation_euler=(0,.3*sin(t*3+i),0)
        titles(H,t);camh(mix((-1.1,-1.8,1.2),(0,-2.55,1.55),ease(t/.8)),(0,.9,1.38),28,t,.008+.04*math.exp(-abs(t-.8)*8))
    return u
def b_vs(): return D.vs(.10,1.04,.68)
def b_who(): return D.faceoff((('WHO WINS?!',.42,Y_(2.3),.03,99),(SC[0],SC[1],SC[2](),.05,99,.68)),s_=-1)
# ================================================================ ROUNDS
def c_sold(): return D.count(('ROUND 1: SOLDIERS',.245,Y_(2.3),.05,1.36),[dict(i=1,t=0,tt=[('ARGENTINA',.33,ART(),1.44,3.08),(SC[0],.15,SC[2](),.05,3.08,.56)],kind='pawn',n=10,d=.50,ts=1.5,dt=.06,vals=['40,000','70,000','100,000'],tv=2.18,ns=.44,ne=3.1),dict(i=0,t=3.20,tt=[('MEXICO',.46,MXT(),3.24,4.02),('DOUBLE THAT!!',.35,WE(2.),4.09,5.28)],kind='pawn',n=24,d=.52,ps=.80,ts=3.4,dt=.045,vals=['80,000','150,000','200,000+'],tv=4.06,ns=.50,ne=5.3)],(5.34,'1 : 0 MEXICO',.36,0))
def d_tank(): return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.12),[dict(i=1,t=0,tt=[('ARGENTINA',.33,ART(),1.18,2.62)],kind='tank',n=12,d=.66,k=1.15,ts=1.0,dt=.06,vals=['60','130','200'],tv=2.02,ns=.62,ne=2.62),dict(i=0,t=2.78,tt=[('AND MEXICO?',.34,MXT(),2.70,3.60),('ZERO.',.60,WE(2.),3.66,99)],n=0,vals=['0'],tv=3.66,ns=1.0)])
def d_box():
    """a soldier inside a cardboard box that wants to be a tank"""
    W_((.10,.09,.08),.9,(.42,.36,.28));floor((.26,.24,.21),.6);box((0,3.2,2.),(10,.1,6),mat('grw',(.44,.40,.34),.9,noise=5),None,bev=0);[box((x,3.1,.01),(.06,3.,.02),WHT(),None,bev=0) for x in(-2.4,-.9,.9,2.4)];sg=emp((0,3.05,2.62));box((0,0,0),(1.9,.05,.56),mat('sgn',(.03,.20,.08),.6),sg,bev=.03);text('TANK PARKING',(0,-.04,-.07),.21,WHT(),sg,ext=.004)
    c=mex((0,.9,0),0,'flat',.98);cb=mat('crd',(.52,.33,.15),.95,noise=14);e=emp((0,-.02,.50),c.root);[box((0,d*.50,0),(1.12,.05,.56),cb,e,bev=.01) for d in(-1,1)];[box((d*.55,0,0),(.05,1.0,.56),cb,e,bev=.01) for d in(-1,1)];text('TANK',(0,-.535,-.06),.28,INK(),e,ext=.003);[cyl((d*.585,-.30+.30*i,-.20),.13,.03,INK(),e,(0,pi/2,0),bev=.005) for d in(-1,1) for i in range(3)];[cyl((-.36+.24*i,-.53,-.235),.062,.03,INK(),e,(pi/2,0,0),bev=.005) for i in range(4)];br=emp((.30,-.45,.30),e);cyl((0,-.28,0),.07,.70,mat('crt2',(.72,.55,.34),.9),br,(pi/2,0,0),v=20);cyl((0,-.64,0),.055,.02,INK(),br,(pi/2,0,0),v=20);PF=smoke(8,(.95,.95,.95),.6);S2=sweat(c)
    light((-2.2,-2.8,3.4),(0,.9,1.1),560,.6,(1,.90,.76));light((2.6,-2.4,2.8),(0,.9,1.1),330,.6,(.8,.88,1));H=hud(('ZERO?!',.56,RG(),.10,.92),('FORGOT THE TANKS!!',.235,WE(2.),.98,2.58),('1 : 1',.66,Y_(2.4),2.64,99),y=.92)
    def u(p,t):
        o=t>.95;e.location.z=mix(3.2,.50,ease((t-.75)/.25)**2);hid(e,t<.72);w=t*9;c.root.location=(mix(0,.35*sin(w*.5),sm(1.1,1.5,t)),.9,.07*abs(sin(w))*o);c.root.rotation_euler=(0,.07*sin(w)*o,.22*sin(t*3)*o);br.rotation_euler=(.10*sin(t*12),0,0)
        if not o: c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.95,look=(.8*sin(t*9),0))
        elif t<2.6: c.pose(la=(1.5,-.15),ra=(1.5,-.15),le=.5,re=.5,brow=-.5,lid=.15,look=(0,-.2))
        else: c.pose(la=(1.45,.9),ra=(1.45,.9),le=.5,re=.5,brow=.9,look=(0,.2))
        c.idle(1.);c.mouth('open' if not o else ('grin' if t<2.6 else 'sad'))
        for i,x in enumerate(PF): f=(t-1.75-.02*i)/.6;x.location=c.root.location+Vector((.30+.18*sin(i*2.4)*f,-1.25-.3*f,.80+.25*f*cos(i))) if 0<f<1 else (0,0,-9);x.scale=(.05+.12*max(0,f),)*3
        drip(S2,t if t<.95 or t>2.6 else -9);titles(H,t);camh(mix((.9,-2.0,1.1),(0,-2.95,1.5),ease(t/1.1)),(0,.8,mix(1.35,1.32,ease(t/1.))),28,t,.008+.05*math.exp(-abs(t-1.0)*8)+.03*math.exp(-abs(t-1.78)*8))
    return u
# ================================================================ STRATEGY
def g_march():
    M=D.map();c=mex((0,0,0),0,'grin',.62);lean(c,-.28);S2=sweat(c);a=agn(M.P(-65,-33.5,M.top),0,'grin',.80);lean(a);W=[(1.15,-100,20),(2.6,-84,11),(3.55,-73,2),(4.05,-66,-7),(4.66,-67.5,-19)];T_=[(jtree(0,0,.26+.05*(i%3),i),M.P(-72+2.9*(i%5)+.8*sin(i),3.5-3.6*(i//5)-.8*(i%2),.04)) for i in range(20)]
    for i,(q,w) in enumerate(T_): q.location=w
    def at(t):
        if t<=W[0][0]: return M.P(*W[0][1:],M.top)
        for (t0,x0,y0),(t1,x1,y1) in zip(W,W[1:]):
            if t<t1: k=(t-t0)/(t1-t0);return M.P(mix(x0,x1,k),mix(y0,y1,k),.16)
        return M.P(*W[-1][1:],.16)
    dm=mat('dsh',(1,.8,.1),.5,emit=1.6);N=44;DS=[(box(at(1.15+3.5*i/N)+Vector((0,0,.03)),(.10,.10,.03),dm,None,bev=0),1.15+3.5*i/N) for i in range(N)]
    H=hud(('THE STRATEGY!',.31,Y_(2.3),.05,1.18),('4,000 MILES?!',.34,WE(2.),2.30,3.64),('JUNGLE!!',.46,mat('jgt',(.35,1,.40),.4,emit=2.),3.70,4.20),('MOUNTAINS!!',.34,WE(2.),4.26,99))
    def u(p,t):
        q=at(t);w=t*15;c.root.location=q+Vector((0,0,.06*abs(sin(w))*(t>1.1)));(fists(c,t) if t<1.1 else c.pose(la=(.9*sin(w),.1),ra=(-.9*sin(w),.1),le=.6,re=.6,brow=-.2 if t<2.3 else .9,lean=.1));c.idle(1.);c.mouth('grin' if t<2.3 else 'open');drip(S2,t if t>2.3 else -9);cross_(a);a.idle(1.);a.mouth('smirk');[hid(o,d>t) for o,d in DS];titles(H,t)
        m=sm(2.0,2.5,t)*(1-sm(3.1,3.6,t));look(q+Vector((.25,0,.55)),4.1*(1.3-.3*ease(t/1.))+5.0*m,.60+.30*m,mix(.30,-.15,ease(t/3)),t=t,amt=.008)
    return u
def g_peng():
    se=beach_((.62,.52,.38));[setattr(o,'hide_render',True) for o in lib.S.collection.objects if o.data and o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith(('pl','coc'))];c=mex((0,1.0,0),0,'flat',.92);S2=sweat(c);r=random.Random(5);P=[]
    for i in range(34): x=r.uniform(-2.9,2.9);y=1.9+.52*(i//6)+r.uniform(-.15,.15);P.append((Pingu((x,y,0),r.uniform(.72,.86),r.uniform(-.3,.3),f=r.random()*6),1.02+.035*(i%18)))
    P+=[(Pingu((-.86,.55,0),.92,.35,f=1),1.0),(Pingu((.88,.50,0),.92,-.35,f=3),1.06),(Pingu((-.34,-.05,0),.62,.1,f=2),1.9),(Pingu((.40,-.10,0),.58,-.1,f=5),2.05)];ld=[(q,q.loc.copy(),d) for q,d in P]
    H=hud(('ON THE BEACH...',.29,INK(),.05,.96),('PENGUINS!!',.42,RDK(),1.02,1.78),('SOOO MANY!!',.37,INK(),1.84,2.94),('NO TRAINING FOR THIS',.215,RDK(),3.0,99),y=.92)
    def u(p,t):
        se.set(t);o=t>1.03;w=t*6
        for q,l,d in ld: k=ease((t-d)/.25);q.loc=Vector((l.x*(1+.9*(1-k)),l.y,l.z-1.6*(1-k)));q.go(t,.10 if t<3. else .04,1.,.6,abs(sin(t*9+q.f)),.25*sin(t*3+q.f));hid(q.root,t<d-.02)
        if not o: c.pose(la=(.5+.3*sin(w),.1),ra=(.5-.3*sin(w),.1),le=.4,re=.4,brow=.8,lid=.55,lean=.25,head=(.15,0,.06*sin(t*5)))
        elif t<2.95: c.pose(la=(2.6,.4+.1*sin(t*20)),ra=(2.6,.4-.1*sin(t*20)),le=.2,re=.2,brow=.98,look=(.9*sin(t*5),-.2))
        else: c.pose(la=(1.45,.95),ra=(1.45,.95),le=.5,re=.5,brow=.9,look=(.7*sin(t*3),-.4),head=(0,0,.14*sin(t*7)))
        c.idle(1.);c.mouth('sad' if not o else ('open' if t<2.95 or sin(t*13)>0 else 'flat'));drip(S2,t);titles(H,t);camh(mix(mix((.4,-1.3,1.5),(0,-2.9,1.6),ease((t-.85)/.4)),(0,-3.5,2.0),sm(1.8,3.2,t)),mix((0,1.,1.42),(0,1.1,1.25),sm(.9,1.3,t)),28,t,.008+.06*math.exp(-abs(t-1.08)*8))
    return u
# ================================================================ PARTNERS
def h_call():
    W_((.04,.06,.14),.8,(.25,.28,.48));floor((.08,.10,.18),.4);box((0,3,2),(9,.1,6),mat('wl9',(.05,.10,.26),.85),None,bev=0);us=usa_((0,1.35,0),0,'grin',.98);mx=mex((-.84,.75,0),.35,'grin',.82);ar=agn((.84,.75,0),-.35,'grin',.82);hm=handset(mx,-1,False);ha=handset(ar,1,False);HT=[heart_(None,.14) for _ in range(6)];S2=sweat(us);RG_=[(tor((0,0,0),.10,.014,Y_(2.),None,(pi/2,0,0)),d,i) for d in(-1,1) for i in range(3)];light((-2.6,-3,3.6),(0,.9,1.3),500,.6,(1,.88,.74));light((2.6,-2.6,2.6),(0,.9,1.3),270,.6,(.75,.80,1))
    H=hud(('THE PARTNERS!',.29,Y_(2.3),.05,.86),('ARGENTINA: US ALLY',.215,ART(),.92,3.04),('MEXICO: NEIGHBOR!',.245,MXT(),3.10,4.46),('BOTH CALL AMERICA',.215,WE(2.),4.52,99),y=.92)
    def u(p,t):
        x=.9<t<3.05;y=3.05<=t<4.5;o=t>=4.5;us.root.location.x=mix(mix(0,.14,sm(.9,1.2,t)),mix(-.14,0,sm(4.4,4.6,t)),sm(3.0,3.3,t))
        if x: us.pose(la=(.4,.1),ra=(1.4,.75),le=.3,re=.2,brow=.1,look=(.8,0))
        elif y: us.pose(la=(1.4,.75),ra=(.4,.1),le=.2,re=.3,brow=.1,look=(-.8,0))
        elif o: us.pose(la=(2.5,-.15),ra=(2.5,-.15),le=1.4,re=1.4,brow=.95,look=(.9*(1 if int(t*4)%2 else -1),0))
        else: fists(us,t)
        for c,on,h_,s_ in((mx,y,hm,-1),(ar,x,ha,1)):
            hid(h_,not o)
            if o: c.pose(**{('ra' if s_>0 else 'la'):(2.05,-.30),('la' if s_>0 else 'ra'):(.9+.3*sin(t*12),.2),('re' if s_>0 else 'le'):1.95,('le' if s_>0 else 're'):.6},brow=.4,look=(-.6*s_,.2))
            elif on: yes(c)
            else: cross_(c)
            c.idle(1.);c.mouth('open' if (on or (o and sin(t*15+s_)>0)) else 'smirk')
        us.idle(1.);us.mouth('open' if o else 'grin')
        for i,q in enumerate(HT): f=(t*.8+i/6)%1;q.location=(mix(.05,.95,(i*.37)%1),1.2,1.3+1.0*f) if x else (0,0,-9)
        for q,d,i in RG_: f=(t*1.6+i/3)%1;q.location=(d*(.62-.35*f),.72,1.75+.10*f) if o else (0,0,-9);q.scale=(.5+1.3*f,)*3
        drip(S2,t if o else -9);titles(H,t);camh(mix((-.9,-2.1,1.1),(0,-3.0,1.62),ease(t/1.0)),(0,1.,1.38),28,t,.007+.04*math.exp(-abs(t-4.6)*8))
    return u
def h_messi():
    """the number ten lives on a beach in Florida"""
    se=beach_();a=ten((.05,1.0,0),0,'grin',1.0);a.gl.scale=(1,)*3;sg=shades(a.head,True);us=usa_((-.95,1.9,0),.4,'grin',.84);b=boxr((.98,1.55,0),-.45,'flat',.86);B=ball_(.15);S2=sweat(b);CF=Conf(44,4,.8);tw=box((0,.75,.55),(1.25,.10,1.10),mat('twl',(.95,.70,.10),.95,noise=14),None,bev=.05);[box((0,.69,.22+.30*i),(1.26,.02,.10),WHT(),None,bev=0) for i in range(0)]
    H=hud(('GUESS WHO...',.34,INK(),.05,1.22),('LIVES THERE?',.33,INK(),1.26,1.82),('MESSI!!',.60,RDK(),1.88,2.58),('AWKWARD...',.38,INK(),2.66,99),y=.92)
    def u(p,t):
        se.set(t);o=t>1.84;k=ease((t-1.84)/.2);w=t>2.62;a.root.location.z=mix(-1.9,0,k)+.10*abs(sin(t*9))*(o and not w)-(7 if t<1.8 else 0);tw.location.z=mix(.55,-1.,k);yes(a) if not w else a.pose(la=(.9,-.5),ra=(.9,-.5),le=1.6,re=1.6,brow=-.1,look=(.7,0));a.idle(1.);a.mouth('open' if not w else 'smirk')
        B.location=(-.48,.45,.25+.9*abs(sin(t*5))) if o else (.45,.35,.15);B.rotation_euler=(t*5,t*3,0);us.pose(la=(.4,.1),ra=(1.45,.3),le=.3,re=.2,brow=.3,look=(.7,0)) if not o else yes(us);us.idle(1.);us.mouth('grin')
        q=ease((t-2.62)/.25);b.root.location.x=mix(2.6,.84,q);b.root.location.z=-9 if t<2.6 else 0;b.pose(la=(.5,.1),ra=(.5,.1),le=.5,re=.5,brow=.95,look=(.9*sin(t*4),.2));b.idle(1.);b.mouth('flat');drip(S2,t if w else -9);CF(t,1.88) if t>1.88 else CF(0,9);titles(H,t);camh(mix((-.6,-2.0,1.0),(0,-2.9,1.6),ease(t/1.3)),mix((-.1,1.,1.1),(0,1.1,1.38),ease(t/1.3)),28,t,.008+.05*math.exp(-abs(t-1.95)*8))
    return u
# ================================================================ FINAL ROUND
def k_jet(): return D.count(('1 : 1',.66,WE(2.),.05,.54),[dict(i=0,t=0,tt=[('LAST ROUND!',.37,Y_(2.4),.60,1.12),('FIGHTER JETS!',.33,Y_(2.4),1.17,2.18),('MEXICO',.46,MXT(),2.24,3.50),('ONLY 3?!',.48,WE(2.),3.56,99)],kind='jet',n=3,ts=2.5,dt=.30,k=1.9,org=(-112.0,17.5,3,8.3,4.0),z=1.1,vals=['1','2','3'],tv=3.5,ns=.9)])
def k_chat():
    W_((.07,.04,.13),.8,(.36,.22,.50));floor((.16,.10,.24),.4);box((0,3.2,2),(9,.1,6),mat('wl5',(.24,.13,.38),.85),None,bev=0);f=bigphone(1.25,1.95,(.05,.07,.12));f.location=(.24,1.25,1.34);hd=mat('chd',(.03,.36,.20),.5,emit=.3);box((0,-.07,.76),(1.12,.02,.30),hd,f,bev=.02);text('AIR FORCE',(0,-.09,.77),.135,WHT(),f,ext=.003);text('3 MEMBERS',(0,-.09,.655),.075,WHT(),f,ext=.003);R=[]
    for i,(s,x,w,z,d) in enumerate((('FLYING TODAY?',-.10,.86,.38,.98),('NAH BRO',.20,.62,.06,1.38),('ME NEITHER',.12,.76,-.26,1.84),('OK. FOOTBALL?',-.08,.92,-.58,2.36))): r=emp((x,-.08,z),f);box((0,0,0),(w,.02,.24),mat('bb%d'%(i%3),((.20,.24,.34),(.04,.40,.22),(.06,.28,.62))[i%3],.5,emit=.35),r,bev=.05);text(s,(0,-.018,-.038),.104,WHT(),r,ext=.003);R.append((r,d))
    c=mex((-.72,.55,0),.35,'open',.80);light((-2.2,-2.6,3.4),(0,.9,1.2),420,.5,(1,.86,.72));light((2.4,-2.2,2.6),(0,.9,1.2),270,.5,(.8,.7,1));H=hud(('THREE?!',.54,RG(),.10,.92),('NOT AN AIR FORCE',.25,WE(2.),.98,1.78),('A GROUP CHAT!!',.30,Y_(2.4),1.84,99),y=.98)
    def u(p,t):
        for r,d in R: r.scale=(pops(t,d,9)+.001,)*3
        f.rotation_euler=(0,.02*sin(t*5),-.08);(c.pose(la=(2.5,.35),ra=(2.5,.35),le=.3,re=.3,brow=.95,look=(.6,.1)) if t<.95 else c.pose(la=(.4,.1),ra=(1.5,.85),le=.3,re=.2,brow=.2,look=(.8,.3)));c.root.location.z=.05*abs(sin(t*11))*(t>1.8);c.idle(1.);c.mouth('open' if t<.95 or sin(t*16)>0 else 'grin');titles(H,t);camh(mix((-.9,-1.6,1.5),(0,-2.75,1.50),ease(t/.8)),(mix(-.4,.02,ease(t/.8)),1.,1.42),28,t,.008+.05*math.exp(-abs(t-.15)*8)+.03*math.exp(-abs(t-1.9)*8))
    return u
def k_f16(): return D.count(('ARGENTINA',.33,ART(),.03,.56),[dict(i=1,t=0,tt=[('12 F-16s!!',.42,WE(2.),.62,2.02)],kind='jet',n=12,ts=.30,dt=.07,k=1.15,org=(-74,-23.0,4,7.4,8.0),z=1.35,vals=['4','8','12'],tv=.66,ns=.80,ne=1.62)],(2.09,'2 : 1 ARGENTINA',.285,1))
# ================================================================ THE 1970s (quiet)
def l_flee():
    dusk();[box((d*2.6,5+2.6*i,1.5),(1.8,2.3,3.0+.5*(i%2)),mat('hsn%d'%i,(.05+.01*i,.055,.08),.95),None,bev=.02) for d in(-1,1) for i in range(3)];[cyl((x,y,1.2),.03,2.4,DST()) for x,y in((-1.45,3.3),(1.45,5.2))];[sph((x,y,2.45),(.09,)*3,mat('lmp',(1,.70,.30),.4,emit=9),None,seg=14) for x,y in((-1.45,3.3),(1.45,5.2))];light((-1.45,3.0,2.4),(-.6,1.6,.2),90,.2,(1,.66,.30));a=grown('pap',(-.30,1.,0),pi,'flat',.92);b=grown('mum',(.34,1.1,0),pi,'flat',.84,1);S1=scase(None,.95);S2=scase(None,.80);H=hud(('ARGENTINA, 1970s',.235,WE(1.5),.50,3.5),('THOUSANDS HAD TO FLEE',.185,WE(1.5),3.62,99),y=.90)
    def u(p,t):
        for i,(c,x) in enumerate(((a,-.30),(b,.34))): w=t*5.2+i*.6;y=.7+.42*t;c.root.location=(x,y,.02*abs(sin(w)));c.root.rotation_euler=(0,.02*sin(w),pi);c.pose(la=(.28*sin(w),.08),ra=(-.28*sin(w),.08),le=.15,re=.15,brow=.6,head=(.10,0,0));c.idle(.3);c.mouth('flat')
        for s_,x,i in((S1,-.72,0),(S2,.74,1)): s_.location=(x,.70+.42*t,.10+.02*abs(sin(t*5.2+i*.6)));s_.rotation_euler=(0,0,pi/2)
        titles(H,t);camh(mix((.25,-2.2,1.5),(0,-1.5,1.7),ease(p)),mix((0,1.5,1.15),(0,3.0,1.3),ease(p)),27,t,.003)
    return u
def l_door():
    dusk();mat('snw',(.34,.11,.05),.95,noise=8);mat('hmr',(.66,.36,.14),.9,noise=6);home(0,2.8,1.25,True,True);m=mex((.02,1.55,0),0,'smirk',.90);b=grown('mum',(0,0,0),pi-.4,'flat',.84,1);a=grown('pap',(0,0,0),pi+.4,'flat',.90);light((0,1.7,1.7),(0,.4,.4),80,.5,(1,.62,.28));S1=scase(None,.9);S1.location=(1.02,.55,0);H=hud(('A NEW HOME: MEXICO',.215,WE(1.6),.10,1.24),('NOBODY NEEDS THIS WAR',.185,WE(1.6),1.32,99),y=.90)
    def u(p,t):
        k=ease(t/1.3);b.root.location=(mix(.95,.58,k),mix(.2,.80,k),.03*abs(sin(t*7))*(k<.97));a.root.location=(mix(-1.0,-.60,k),mix(.1,.75,k),.03*abs(sin(t*7+1))*(k<.97));[(c.pose(la=(.8*k+.2,.1),ra=(.8*k+.2,.1),le=.2,re=.2,brow=.4),c.idle(.4)) for c in(a,b)];m.pose(la=(1.3,.65),ra=(1.3,.65),le=.2,re=.2,brow=.35,look=(.3*sin(t),-.2),lean=.06);m.idle(.6);m.mouth('grin');titles(H,t);camh(mix((.35,-2.7,1.5),(0,-2.7,1.55),ease(p)),(0,1.3,1.30),28,t,.003)
    return u
def m_end(): return D.end(.36,1.07,1.84,2.63)
CUTS=[(0,a_shirt,'cut'),(4.56,a_sorry,'whip'),(5.97,b_vs,'whip'),(7.62,b_who,'cut'),(8.28,c_sold,'whip'),(14.36,d_tank,'whip'),(18.90,d_box,'cut'),(22.21,g_march,'whip'),(26.87,g_peng,'whip'),(31.63,h_call,'whip'),(37.38,h_messi,'whip'),(41.24,k_jet,'whip'),(46.06,k_chat,'cut'),(49.26,k_f16,'whip'),(52.95,l_flee,'black'),(57.52,l_door,'cut'),(59.95,m_end,'whip')]
END=63.9
