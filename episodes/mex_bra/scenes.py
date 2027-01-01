"""Mexico vs. Brazil, a friendly debate on the 3D flag map: the bakery behind France's blockade of Mexico (1838) and the lobster dispute between France and Brazil (1961-63), soldiers, tanks, jets, the Amazon in the middle, BRICS and the big neighbour, and the Olympic football final of 2012."""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('mapkit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../mapkit.py'));MK=importlib.util.module_from_spec(_s);_s.loader.exec_module(MK)
globals().update({k:v for k,v in vars(MK).items() if not k.startswith('__')})
_m=_load('usa_mexico','usa_mexico/scenes.py');am=_m.am;mx0=_m.mx;_b=_load('bra_arg','bra_arg/scenes.py');bra=_b.bra;panda=_b.panda;tiger=_b.tiger;BRT=_b.BRT;_a=_load('arg_eng','arg_eng/scenes.py');ball_=_a.ball_;goal_=_a.goal_;stad=_a.stad;Crowd=_a.Crowd;car_=_load('tur_ger','tur_ger/scenes.py').car_
MXT=lambda:mat('mxt',(1,.28,.24),.4,emit=2.3);FRT=lambda:mat('frt',(.35,.60,1),.4,emit=2.2)
def mex(loc,rz=0,mood='smirk',k=1.): return mx0(loc,rz,mood,k)
A_=dict(n='Mexico',t='MEXICO',h=.46,flag=('mx',{}),f=mex,at=(-103.5,25.5),view=(-101.5,21.5,7.0,.76,.05),num=(-104.0,11.0),col=MXT,pc='r',tk=(.16,.28,.14),k=.86,win=3.5)
B_=dict(n='Brazil',t='BRAZIL',h=.46,flag=('br',{}),f=bra,at=(-50.5,-9.5),view=(-52,-12.5,8.2,.76,-.08),num=(-49.0,-35.8),col=BRT,pc='g',tk=(.10,.30,.10),k=.92,win=3.5)
D=Duel(A_,B_,(-132,-20,-58,52),.17,10.,tuple((-70.2+.35*sin(i*2.1),-50+3.0*i,.26+.10*(i%3)) for i in range(14)))
# ================================================================ props
def croi(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('cro',(.78,.42,.12),.45,noise=10);n=mat('crp',(.60,.28,.07),.5,noise=10)
    for i in range(9): a=-1.25+2.5*i/8;r=.17-.011*abs(i-4)**1.5;sph((.42*sin(a),0,.42*cos(a)-.25),(r*.62,r,r),(m,n)[i%2],e,rot=(0,a,0),seg=18)
    return e
def lob(p=None,k=1.):
    """lobster standing upright, claws up, googly eyes; returns (root, [claw arms])"""
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('lbs',(.80,.07,.03),.3,noise=7);n=mat('lbd',(.55,.03,.02),.35);sph((0,0,.95),(.30,.24,.46),m,e,seg=32)
    for i in range(6): sph((0,.03+.01*i*i,.52-.10*i),(.25-.02*i,.19-.012*i,.085),(m,n)[i%2],e,seg=24)
    [sph((d*.13,.34,-.06),(.14,.05,.10),n,e,rot=(0,d*.5,0),seg=16) for d in(-1,0,1)];[tube([(d*.22,-.06,z),(d*.44,-.12,z+.02),(d*.50,-.16,z-.20)],.025,n,e) for d in(-1,1) for z in(.62,.76,.90)]
    for d in(-1,1): cap((d*.11,-.10,1.34),(d*.14,-.15,1.50),.030,m,e);sph((d*.145,-.17,1.56),(.105,.095,.105),WHT(),e,seg=20);sph((d*.135,-.258,1.56),(.045,.02,.05),BLK(),e,seg=12);tube([(d*.07,-.15,1.38),(d*.30,-.20,1.85),(d*.62,-.10,2.02)],.012,n,e)
    sph((0,-.215,1.16),(.085,.03,.055),mat('mth',(.12,.01,.01),.6),e,seg=16);A=[]
    for d in(-1,1):
        q=emp((d*.26,0,1.18),e);cap((0,0,0),(d*.26,-.04,.12),.06,m,q);cap((d*.26,-.04,.12),(d*.34,-.08,.40),.06,m,q);c=emp((d*.34,-.08,.42),q);sph((0,0,.16),(.17,.10,.20),m,c,seg=24);f=[sph((s*.085,0,.40),(.065,.07,.17),(m,n)[s>0],c,rot=(0,s*-.22,0),seg=18) for s in(-1,1)];A.append((q,f,d))
    return e,A
def claws(A,t,w=12): [(setattr(q,'rotation_euler',(0,-d*.18*sin(t*w+d),0)),[setattr(o,'rotation_euler',(0,s*(-.10-.30*(.5+.5*sin(t*w*1.4+d))),0)) for o,s in zip(f,(-1,1))]) for q,f,d in A]
def cptn(loc,rz=0,mood='flat',k=1.): return fra(loc,rz,mood,k)
def fships(ys=(4.5,5.6,5.6),xs=(0,-2.0,2.0),k=.8): S=[emp((0,0,0)) for _ in xs];[warship(e,k,(.50,.49,.46)) for e in S];return [(e,x,y) for e,x,y in zip(S,xs,ys)]
def jtree(x,y,k=1.,s=0):
    e=emp((x,y,0));e.scale=(k,)*3;r=random.Random(s);cap((0,0,0),(.1*sin(s),0,2.4),.09,mat('jtk',(.16,.09,.04),.95,noise=10),e);[sph((.5*cos(a),.5*sin(a),2.4+r.uniform(-.2,.3)),(.55,.40,.22),mat('jl%d'%(i%3),((.03,.20,.04),(.05,.28,.06),(.02,.14,.04))[i%3],.9,noise=14),e,seg=14) for i,a in enumerate(1.05*j for j in range(6))];return e
# ================================================================ HOOK
def a_ships():
    W_((.36,.52,.74),1.,(.92,.82,.66));s=Sea(cy=9,w=40,d=44,amp=.07);clouds(18,9,5,(.97,.94,.90));S=fships((1.6,4.2,4.4,7.2,7.4),(0,-2.0,2.0,-3.2,3.3),.95);c=cptn((0,-.60,.42),0,'flat',.56);c.root.parent=S[0][0];fl=emp((.34,-.10,1.35),S[0][0]);cap((-.02,0,-1.0),(-.02,0,.30),.02,WHT(),fl);[box((.10+.16*i,0,.12),(.16,.02,.32),m,fl,bev=0) for i,m in enumerate((mat('fb',(.02,.10,.45),.6),JM('w',WHC),JM('r',REDC)))];FO=smoke(20,(.94,.96,.98),.7);light((-4,-4,6),(0,1,1),820,.9,(1,.92,.80));light((3,-3,3),(0,1,1),260,.9,(.7,.82,1));H=hud(('FRANCE SENT...',.33,BLK(),.10,.84),('WARSHIPS!!',.44,RDK(),.90,99),y=.96)
    def u(p,t):
        s.set(t)
        for i,(e,x,y) in enumerate(S): e.location=(x,y-.55*t,.05+.05*sin(t*3+i));e.rotation_euler=(.04*sin(t*3+i),.03*sin(t*2+i),0)
        for i,o in enumerate(FO): f=(t*1.5+i/20)%1;d=1 if i%2 else -1;o.location=S[0][0].location+Vector((d*(.10+.75*f),-1.5+2.0*f,.03));o.scale=(.05+.13*f,)*3
        c.pose(la=(.3,.1),ra=(1.5,-.05+.1*sin(t*7)),le=.3,re=.05,brow=-.8,lid=.2);c.idle(1.);c.mouth('flat' if t<.85 else 'open');titles(H,t);camh(mix((-1.6,-3.2,.55),(.15,-3.2,1.35),ease(t/1.6)),(0,.6,mix(.9,1.12,ease(t/1.6))),27,t,.012+.04*math.exp(-abs(t-.9)*8))
    return u
def a_bake():
    daysky((.40,.58,.84));box((0,8,-.05),(30,30,.1),mat('dsr',(.60,.42,.22),.95,noise=7),None,bev=0);w=mat('bkw',(.88,.62,.36),.85,noise=5);box((0,2.4,1.1),(2.7,1.4,2.2),w,None,bev=.03);box((0,1.67,.62),(1.5,.06,.9),mat('cnt',(.42,.22,.09),.7),None,bev=.02);box((0,1.69,1.42),(1.5,.05,.62),mat('opn',(.10,.05,.03),.8),None,bev=0);[box((-1.05+.30*i,1.42,1.98),(.30,.62,.04),(JM('r',REDC),JM('w',WHC))[i%2],None,bev=0,rot=(.45,0,0)) for i in range(8)];sg=emp((0,1.5,2.52));box((0,0,0),(1.5,.06,.38),WHT(),sg,bev=.03);text('BAKERY',(0,-.04,-.01),.23,BLK(),sg,ext=.003);[croi(None,.34).__setattr__('location',(-.5+.33*i,1.55,1.16)) for i in range(4)]
    b=mex((0,.45,0),0,'flat',.92);h=emp((0,.02,.60),b.head);ch=mat('chf',(.94,.94,.92),.85);cyl((0,0,.10),.33,.24,ch,h,bev=.03);[sph((.20*sin(q),.20*cos(q),.30),.17,ch,h,seg=18) for q in(0,1.26,2.51,3.77,5.03)];sph((0,0,.34),.20,ch,h,seg=18);box((0,-.25,.70),(.36,.05,.50),ch,b.body,bev=.02);cr=croi(None,.50);RD=[(tor((0,0,0),.20,.012,mat('lsr',(1,.05,.05),.3,emit=5),None,(pi/2,0,0)),i) for i in range(3)];H=hud(('OVER A BAKERY?!',.30,RDK(),.02,99),y=1.0)
    def u(p,t):
        b.pose(la=(2.4,.5),ra=(1.3,-.35),le=.3,re=1.0,brow=.9,look=(.5*sin(t*9),.1));b.idle(1.);b.mouth('open');cr.location=(.16,-.05,1.05+.03*sin(t*8))
        for q,i in RD: q.location=(mix((-.9,.9,.2)[i],0.,ease(t/.5)),1.25,mix((1.6,1.9,.9)[i],2.52,ease(t/.5)));q.scale=(1+.4*i+.1*sin(t*10),)*3
        titles(H,t);camh(mix((.2,-3.8,1.5),(0,-2.75,1.65),ease(t/.5)),(0,.8,1.62),27,t,.010+.05*math.exp(-abs(t-.1)*8))
    return u
def a_lob():
    W_((.30,.52,.80),1.,(.95,.84,.66));s=Sea(cy=9.6,w=40,d=40,amp=.06);clouds(18,9,5,(.97,.95,.92));S=fships((6.6,7.6,7.6),(0,-2.3,2.3),.85);L,A=lob(None,1.02);L2=[lob(None,.55) for _ in range(4)];light((-3,-4,5),(0,.6,1.2),820,.8,(1,.92,.78));light((3,-3,3),(0,.6,1.2),280,.8,(.7,.85,1));H=hud(('AND AGAIN?',.38,BLK(),.05,.72),('OVER LOBSTERS!!',.30,RDK(),.78,1.86),('BRO, WHAT?!',.40,BLK(),1.92,99),y=1.0)
    def u(p,t):
        s.set(t)
        for i,(e,x,y) in enumerate(S): e.location=(x,y-.3*t,.02+.05*sin(t*3+i));e.rotation_euler=(.03*sin(t*3+i),0,0)
        k=ease((t-.72)/.30);L.location=(0,.35,mix(-2.6,.08,k)+.10*abs(sin(t*9))*(t>1.1));L.rotation_euler=(0,.10*sin(t*9)*(t>1.1),.1*sin(t*5));claws(A,t)
        for i,(e,a) in enumerate(L2): q=ease((t-1.1-.12*i)/.25);e.location=((-1.0,1.0,-.72,.72)[i],(.1,.1,1.1,1.1)[i],mix(-1.6,.05,q)+.08*abs(sin(t*10+i)));e.rotation_euler=(0,.12*sin(t*9+i),0);claws(a,t+i)
        titles(H,t);z=sm(1.85,2.0,t);camh(mix(mix((.9,-2.9,.7),(0,-3.2,1.45),ease(t/1.1)),(0,-1.75,1.72),z),(0,.5,mix(mix(1.0,1.50,ease(t/1.1)),1.78,z)),27,t,.010+.05*math.exp(-abs(t-.85)*8))
    return u
def b_two():
    W_((.05,.08,.16),.8,(.16,.22,.34));floor((.08,.10,.16),.4);box((-1.5,3.4,2),(3.,.1,8),mat('wl1',(.02,.28,.14),.8),None,bev=0);box((1.5,3.4,2),(3.,.1,8),mat('wl2',(.80,.56,.03),.8),None,bev=0);a=mex((-.60,.7,0),.15,'grin',.95);b=bra((.60,.7,0),-.15,'grin',.95);c=croi(None,.66);L,A=lob(None,.42);key3((0,.7,1.4),1.3);H=hud(('THE BAKERY?',.35,WE(2.),.05,.76),('MEXICO!',.50,MXT(),.80,1.40),('THE LOBSTERS?',.32,WE(2.),1.44,2.18),('BRAZIL!',.50,BRT(),2.22,99),y=.98)
    def u(p,t):
        x=.76<t<1.42;y=t>2.18;a.pose(la=(.4,.1),ra=(2.5 if x else 1.35,-.10),le=.3,re=.35,brow=.3 if x else 0,look=(.3,0));b.pose(la=(2.5 if y else 1.35,-.10),ra=(.4,.1),le=.35,re=.3,brow=.3 if y else 0,look=(-.3,0));[q.idle(1.) for q in(a,b)];a.mouth('open' if x else 'grin');b.mouth('open' if y else 'grin')
        a.root.location.z=.12*abs(sin(t*11))*x;b.root.location.z=.12*abs(sin(t*11))*y;c.location=(-.28,.18,mix(1.16,2.05,ease((t-.74)/.12)*(1-ease((t-1.42)/.2)))+a.root.location.z);c.rotation_euler=(0,.15*sin(t*8),0);L.location=(.27,.16,mix(.72,1.62,ease((t-2.16)/.12))+b.root.location.z);claws(A,t);titles(H,t);k=sm(1.40,1.62,t);camh(mix(mix((-1.3,-1.9,1.3),(-.45,-2.4,1.68),ease(t/.8)),mix((.45,-2.4,1.68),(.25,-2.85,1.72),ease((t-1.6)/1.2)),k),mix((-.35,.7,1.66),(.25,.7,1.68),k),27,t,.008)
    return u
def b_vs(): return D.vs(.04,.56,.36)
def b_who(): return D.who()
def b_cool():
    A=Crowd(stad(False,60,4));goal_(4.2);a=mex((-.50,.7,0),.2,'grin',.95);b=bra((.50,.7,0),-.2,'grin',.95);a.gl=shades(a.head,True);b.gl=shades(b.head,True);bl=ball_(.18);P=smoke(16);H=hud(('JUST A SCENARIO',.29,BLK(),.05,.68),('THEY ARE COOL',.31,BLK(),.74,1.58),('UNTIL FOOTBALL!!',.285,RDK(),1.64,99),y=.97)
    def u(p,t):
        o=t>2.1;A(t,.25 if o else .05);h=abs(cos(min(1,max(0,t-1.6)/.55)*pi*1.5))*2.4*(1-.8*min(1,max(0,t-1.6)/.55));bl.location=(0,.10,.18+h) if t>1.6 else (0,0,-9);bl.rotation_euler=(t*8,t*5,0)
        for i,(c,d) in enumerate(((a,1),(b,-1))):
            c.pose(**{('ra' if d>0 else 'la'):(1.45,-.45),('la' if d>0 else 'ra'):(.4,.2)},le=.4,re=.4,brow=0) if t<1.75 else (c.pose(la=(.8,.1),ra=(.8,.1),le=.5,re=.5,brow=.8,look=(d*.5,-.8)) if not o else c.pose(la=(1.3+.8*sin(t*22+d),-.1),ra=(1.3-.8*sin(t*22+d),-.1),le=.7,re=.7,brow=-.85,lid=.1,look=(d*.9,-.1)));c.gl.location.z+=0;hid(c.gl,t>1.85) if hasattr(c.gl,'hide_render') else None;c.root.rotation_euler=(0,0,d*(.3 if not o else .75));c.root.location.x=-d*mix(.50,.36,sm(2.05,2.2,t));c.idle(1.);c.mouth('grin' if t<1.75 else 'flat' if not o else 'open')
        for i,q in enumerate(P): f=(t*2+i/16)%1;q.location=(.7*sin(i*2.4)*f,.3+.2*cos(i*3),.5+.8*sin(i*1.7)*f) if o else (0,0,-9);q.scale=(.08+.16*f,)*3
        titles(H,t);camh(mix((-1.1,-2.0,1.4),(0,-2.9,1.68),ease(t/1.3)),(0,.6,1.60),27,t,.008+.03*o)
    return u
# ================================================================ ROUNDS ON THE MAP
def c_sold(): return D.count(('ROUND 1',.42,Y_(2.3),.05,1.05),[dict(i=0,t=0,tt=[('MEXICO',.46,MXT(),1.12,3.05)],kind='pawn',n=14,d=.55,ps=.72,ts=1.1,dt=.06,vals=['50,000','100,000','200,000+'],tv=2.36,ns=.46,ne=3.2),dict(i=1,t=3.16,tt=[('BRAZIL',.46,BRT(),3.18,5.46)],kind='pawn',n=26,d=.66,ps=.82,ts=3.3,dt=.04,vals=['150,000','250,000','350,000+'],tv=4.30,ns=.46,ne=5.55)],(5.52,'1 : 0 BRAZIL!',.36,1))
def d_tank():
    def X(M,F):
        tw=emp((0,0,0));m=mat('twd',(.52,.34,.14),.95);[tor((0,0,0),.20,.012,m,tw,(i*.55,i*.9,0)) for i in range(9)];P0=M.P(-96,18.2,M.top)
        def u(t,v): tw.location=P0+Vector((1.6-1.5*(t-4.3),-.05,.22+.10*abs(sin(t*6)))) if 4.2<t<6.0 else (0,0,-9);tw.rotation_euler=(0,-t*6,0);return None
        return u
    return D.count(('ROUND 2: TANKS',.27,Y_(2.3),.05,1.36),[dict(i=1,t=0,tt=[('BRAZIL',.46,BRT(),1.44,3.36)],kind='tank',n=18,d=.72,k=1.15,ts=1.3,dt=.05,vals=['100','200','290'],tv=2.80,ns=.62,ne=3.5),dict(i=0,t=3.54,tt=[('MEXICO?',.42,MXT(),3.56,4.20),('ZERO!!',.60,WE(2.),4.26,5.80)],n=0)],(5.86,'2 : 0',.70,1),X)
def e_sky(): return D.count(('ROUND 3: THE SKY',.26,Y_(2.3),.05,1.36),[dict(i=1,t=0,tt=[('BRAZIL',.46,BRT(),1.46,3.42)],kind='jet',n=15,ts=1.55,dt=.07,k=1.05,org=(-62,-3.5,4,7.0,6.0),vals=['20','40','60+'],tv=2.72,ns=.62,ne=3.5),dict(i=0,t=3.60,tt=[('MEXICO?',.42,MXT(),3.62,4.36),('FOUR...',.52,WE(2.),4.52,99)],kind='jet',n=4,ts=3.9,dt=.16,k=1.05,org=(-107,20.5,4,4.4,4.0))])
def e_car():
    W_((.34,.54,.80),1.,(.95,.84,.64));clouds(18,10,5,(.97,.95,.92));box((0,20,-.06),(70,60,.1),mat('dsr',(.58,.38,.18),.95,noise=7),None,bev=0);box((0,8,-.02),(2.7,40,.06),mat('rod',(.075,.078,.085),.95),None,bev=0);LN=[box((0,0,.015),(.09,.8,.012),WE(.6),None,bev=0) for _ in range(12)];CT=[];g=mat('cct',(.08,.32,.10),.8,noise=16)
    for i in range(8): e=emp((0,0,0));cap((0,0,0),(0,0,1.3),.13,g,e);[(cap((d*.1,0,z),(d*.38,0,z),.08,g,e),cap((d*.38,0,z),(d*.38,0,z+.35),.08,g,e)) for d,z in((-1,.55),(1,.75))];CT.append(e)
    c=car_(None,1.,(.72,.10,.06),False);J=[]
    for x,y,z in((-.30,-.02,.74),(.30,-.02,.74),(-.30,.72,.78),(.30,.72,.78)):
        e=emp((x,y,z),c);jet(e,.38);[(sph((d*.075,-.50,.10),(.065,.045,.075),WHT(),e,seg=14),sph((d*.070,-.545,.10),(.030,.016,.036),BLK(),e,seg=10)) for d in(-1,1)];cap((-.16,-.10,.16),(.12,-.28,-.06),.018,BLK(),e);J.append(e)
    light((-3,-4,5),(0,0,1),800,.8,(1,.92,.76));light((3,-3,3),(0,0,1),320,.8,(.75,.85,1));H=hud(("THAT'S A FAMILY CAR!",.225,RDK(),.10,99),y=.94)
    def u(p,t):
        c.location=(.05*sin(t*3),.7,.03*abs(sin(t*19)));c.rotation_euler=(0,.025*sin(t*13),0)
        for i,q in enumerate(LN): q.location.y=-3+((i*1.7-t*6)%20.4)
        for i,q in enumerate(CT): q.location=((-2.5 if i%2 else 2.5)+.3*sin(i*5),-2+((i*2.7-t*6)%22),0)
        for i,e in enumerate(J): e.rotation_euler=(.06*sin(t*15+i),.10*sin(t*12+i*2),.10*sin(t*9+i));e.location.z=(.74 if i<2 else .80)+.04*abs(sin(t*14+i))
        titles(H,t);camh(mix((1.2,-2.2,1.1),(0,-3.0,1.75),ease(t/.9)),(0,.5,1.15),27,t,.011)
    return u
# ================================================================ STRATEGY: the Amazon
def g_map():
    M=D.map();F=D.figs(M);R=random.Random(4);T=[];g=[mat('amz%d'%i,c,.9,noise=12) for i,c in enumerate(((.02,.20,.04),(.04,.28,.06),(.015,.13,.03)))]
    while len(T)<95:
        x,y=R.uniform(-74,-51),R.uniform(-10,3.5)
        if M.inside('Brazil',x,y): e=emp(M.P(x,y,M.top));sph((0,0,.10),(.13,.13,.15),g[len(T)%3],e,seg=10);T.append((e,R.random()))
    H=hud(('THE STRATEGY',.31,Y_(2.3),.08,.96),("WHAT'S IN BETWEEN?",.24,WE(2.),1.02,1.62),('THE AMAZON!!',.37,BRT(),1.68,99));vm=(M.P(-74,6,.2),14.9,.86,.0);va=(M.P(-61.5,-2.0,.2),4.3,.58,.12)
    def u(p,t):
        for e,f in T: e.scale=(pops(t,1.2+.45*f,7),)*3
        for i,(c,d) in enumerate(zip(F,(1,-1))): (fists(c,t,i,d) if t<1. else c.pose(la=(.4,.1),ra=(2.3,-.75),le=.5,re=1.75,brow=.5,look=(d*.8,-.3)));c.idle(1.);c.mouth('flat')
        titles(H,t);v=(vm[0],vm[1]*(1.2-.2*ease(t/1.)),vm[2],vm[3]);v=fly(v,va,(t-1.30)/.5,0) if t>1.30 else v;look(*v,t=t,amt=.008)
    return u
def g_jung():
    W_((.10,.20,.10),.8,(.28,.44,.20));box((0,8,-.05),(30,30,.1),mat('jgr2',(.06,.11,.03),.95,noise=10),None,bev=0);r=random.Random(3);[jtree((-1 if i%2 else 1)*r.uniform(1.3,3.6),1.6+.55*i,r.uniform(.9,1.3),i) for i in range(16)];lf=[mat('jf%d'%i,c,.8) for i,c in enumerate(((.03,.24,.05),(.06,.34,.07)))];[cap((x,y,0),(x+.25*sin(i*2),y-.1,.55+.2*sin(i)),.045,lf[i%2],None) for i,(x,y) in enumerate((r.uniform(-2.6,2.6),r.uniform(.9,3.2)) for _ in range(40))]
    m=mex((0,.35,0),0,'flat',.90);hl=mat('hlm',(.20,.26,.12),.7);sph((0,.02,.60),(.43,.42,.30),hl,m.head);tor((0,.02,.56),.42,.03,hl,m.head);D_=sweat(m);sk=mat('snk',(.14,.38,.06),.35,noise=18);sy=mat('sny',(.62,.60,.10),.4);SN=emp((0,0,0));N=[]
    for i in range(34): o=sph((0,0,0),(.17-.0022*i,)*3,(sk,sk,sy)[i%3],SN,seg=14);N.append(o)
    hd=emp((0,0,0),SN);sph((0,-.06,0),(.22,.30,.17),sk,hd,seg=24);[(sph((d*.12,-.20,.13),(.07,.06,.075),WHT(),hd,seg=14),sph((d*.12,-.25,.135),(.028,.018,.05),BLK(),hd,seg=10)) for d in(-1,1)];tg=box((0,-.44,-.04),(.03,.24,.012),RED(),hd,bev=0)
    sp=emp((0,0,0));bk=mat('spb',(.07,.045,.035),.95,noise=30);sph((0,.18,.10),(.34,.38,.30),bk,sp,seg=24);sph((0,-.22,0),(.24,.24,.20),bk,sp,seg=24);[(sph((d*.09,-.42,.07),(.075,.045,.085),WHT(),sp,seg=14),sph((d*.085,-.46,.07),(.034,.016,.042),BLK(),sp,seg=10)) for d in(-1,1)];LG=[]
    for d in(-1,1):
        for j in range(4): e=emp((d*.18,-.20+.12*j,0),sp);a=-.5+.35*j;tube([(0,0,0),(d*.50,a*.6,.34),(d*.85,a,-.10),(d*.95,a*1.1,-.46)],.040,bk,e);LG.append((e,d,j))
    th=emp((0,0,0));cap((0,0,0),(0,0,3.),.010,WHT(),th);light((-2.4,-3,4),(0,.6,1.2),420,.5,(1,.95,.72));light((2.4,-2,3),(0,.6,1.2),170,.7,(.6,1,.7));H=hud(('GIANT SNAKES!!',.31,RG(),.20,1.02),('GIANT SPIDERS!!',.29,RG(),1.06,1.50),('NOPE.',.60,WE(2.),1.58,1.92),('GOING HOME!!',.34,Y_(2.3),1.96,99),y=.98)
    def u(p,t):
        k=ease((t-.10)/.35);o=t>1.90
        for i,q in enumerate(N): f=i/33;a=f*6.2+.3*sin(t*3);q.location=(-.95+.34*cos(a)+.25*f-.0,.95+.24*sin(a),mix(-1.9,.15,k)+1.75*(1-f))
        a=.3*sin(t*3);hd.location=(-.95+.34*cos(a)+.10*sin(t*5),.55,mix(-1.9,.15,k)+1.95);hd.rotation_euler=(.25,0,.35+.1*sin(t*5));tg.scale=(1,.3+.7*(sin(t*22)>0),1)
        z=mix(4.2,1.98,ease((t-.95)/.30))+.06*sin(t*6);sp.location=(.88,.55,z);sp.rotation_euler=(.25,.08*sin(t*5),-.3);th.location=(.88,.72,z+.25)
        for e,d,j in LG: e.rotation_euler=(0,d*.12*sin(t*14+j*1.6),0)
        (m.pose(la=(.9,-.5),ra=(.9,-.5),le=1.75,re=1.75,brow=1.,look=(-.9 if t<1. else .9,.5)) if t<1.5 else m.pose(la=(.05,.02),ra=(.05,.02),le=.05,re=.05,brow=0,lid=.5) if not o else m.pose(la=(1.2*sin(t*17),.1),ra=(-1.2*sin(t*17),.1),le=.8,re=.8,brow=.5));w=ease((t-1.90)/.22);m.root.rotation_euler=(0,.06*sin(t*17)*o,pi*.86*w);m.root.location=(.05*sin(t*40)*(t<1.5)+.5*max(0,t-2.05),.35+2.6*max(0,t-2.05),.08*abs(sin(t*17))*o);m.idle(1.);m.mouth('open' if t<1.5 else 'flat');drip(D_,t if t<2. else -9)
        titles(H,t);z=sm(1.50,1.62,t)*(1-sm(1.90,2.05,t));camh(mix(mix((-.5,-2.2,1.1),(0,-3.0,1.6),ease(t/.8)),(0,-1.75,1.58),z),(0,.5,1.55),27,t,.010+.02*(t<1.5))
    return u
# ================================================================ PARTNERS
def h_call():
    M=D.map();b=bra(M.P(-50.5,-15,M.top),0,'open',1.05);a=mex(M.P(-103,22.5,M.top),0,'flat',.92);us=am(M.P(-97,36.5,.05),0,'grin',1.35);us.gl=shades(us.head,True);[lean(c,-.2) for c in(a,b,us)];pn=panda(M.P(-64.0,-8.0,M.top),0,'grin',.84);tg=tiger(M.P(-38.5,-8.0,M.top),0,'grin',.84);G_=[(pn,2.76),(tg,3.40)];H=hud(('THE PARTNERS!',.29,Y_(2.3),.08,1.28),('BRAZIL: BRICS!',.31,BRT(),1.34,2.70),('CHINA!',.46,CHT(),2.75,3.32),('INDIA!',.46,INT(),3.36,3.92),('MEXICO?',.44,MXT(),3.98,5.40),('AMERICA...',.38,WE(2.),5.56,6.38),("IT'S COMPLICATED",.265,RG(),6.44,99));DA=sweat(a);v0=(M.P(-51,-12,.9),7.6,.60,.08);v1=(M.P(-101.0,25.0,.95),5.0,.50,-.08);v2=(M.P(-99.5,28.5,1.05),6.2,.50,.06)
    def u(p,t):
        b.pose(la=(2.4,.4+.2*sin(t*10)),ra=(2.4,.4-.2*sin(t*10)),le=.2,re=.2,brow=.4) if t>1.3 else cross_(b);b.idle(1.);b.mouth('open')
        for c,d in G_: z=sm(d-.16,d+.02,t);c.root.location.z=mix(5.,M.top,z**2)+.10*abs(sin(t*8))*(t>d+.1);hid(c.root,t<d-.18);yes(c) if t>d else c.pose(la=(2.4,.4),ra=(2.4,.4),le=.2,re=.2);c.idle(1.)
        cross_(us);us.idle(1.);us.mouth('grin');o=t>5.4;us.root.location.z=mix(-2.4,.05,ease((t-5.3)/.35));hid(us.root,t<5.2)
        a.pose(la=(.4,.1),ra=(1.2,-.4),le=.4,re=1.5,brow=.5,look=(.3,.2)) if not o else a.pose(la=(.9,-.5),ra=(.9,-.5),le=1.7,re=1.7,brow=.9,look=(.8*sin(t*5),.7));a.idle(1.);a.mouth('flat');drip(DA,t if t>6.3 else -9);titles(H,t)
        v=(v0[0],v0[1]*(1.3-.3*ease(t/1.)),v0[2],v0[3])
        if t>3.84: v=fly(v0,v1,(t-3.84)/.42,6.);w=sm(5.2,5.6,t);v=(v[0].lerp(v2[0],w),mix(v[1],v2[1],w),v[2],mix(v[3],v2[3],w))
        look(*v,t=t,amt=.007+.05*math.exp(-abs(t-2.78)*9)+.05*math.exp(-abs(t-3.42)*9)+.05*math.exp(-abs(t-5.6)*9))
    return u
# ================================================================ PLOT TWIST: the Olympic final of 2012
def i_stars():
    A=Crowd(stad(True,75,6));goal_(5.0);B=[bra((x,y,0),-x*.15,'grin',k) for x,y,k in((0,.55,1.),(-.86,1.15,.94),(.86,1.15,.94),(-1.5,2.2,.9),(1.5,2.2,.9))];[setattr(c,'gl',shades(c.head,True)) for c in B];ST=[(star((0,0,0),.15,mat('stg',(1,.78,.10),.3,emit=2.2),None),i) for i in range(5)];a=mex((.0,-.85,0),pi,'flat',.62);bl=ball_(.15);H=hud(('PLOT TWIST...',.33,Y_(2.3),.10,1.06),('2012',.62,WE(2.),1.12,2.20),('OLYMPIC FINAL!',.30,Y_(2.3),2.26,3.06),('ALL THE STARS!!',.29,BRT(),3.14,99),y=1.0)
    def u(p,t):
        o=t>3.1;A(t,.10+.16*o)
        for i,c in enumerate(B): (cross_(c,brow=-.2) if not o else c.pose(la=(.4,.3),ra=(2.3+.2*sin(t*8+i),-.3),le=.3,re=.9,brow=.2));c.idle(1.);c.mouth('smirk' if not o else 'grin');c.root.location.z=.06*abs(sin(t*9+i))*o
        for q,i in ST: f=t*2.2+i*1.257;c=B[i];q.location=(c.root.location.x,c.root.location.y-.15,2.28*c.k0+.05*sin(t*6+i)) if hasattr(c,'k0') else (c.root.location.x,c.root.location.y-.1,(2.12,2.02,2.02,1.96,1.96)[i]+.04*sin(t*6+i));q.scale=(pops(t,3.25+.14*i,8),)*3;q.rotation_euler=(0,0,.6*sin(t*4+i))
        a.pose(la=(.3,.2),ra=(.3,.2),le=.2,re=.2);a.idle(1.);bl.location=(.34,-.95,.15);titles(H,t);k=sm(2.9,3.2,t);camh(mix(mix((-1.6,-2.2,.8),(0,-4.0,1.35),ease(t/2.2)),(0,-3.1,1.9),k),(0,.9,mix(mix(1.3,1.45,ease(t/2.2)),1.62,k)),28,t,.008)
    return u
def i_goal():
    A=Crowd(stad(True,75,6));goal_(2.9,1.35,1.9);a=mex((-.35,.4,0),0,'open',.98);b=bra((.95,2.3,0),-.3,'flat',.90);bl=ball_(.17);ck=emp((0,3.4,2.62));box((0,.03,0),(1.3,.08,.62),mat('brd',(.015,.025,.06),.4),ck,bev=.03);N=[text('0:%02d'%n,(0,-.03,-.01),.40,mat('led',(1,.20,.05),.4,emit=3),ck,ext=.003) for n in(5,12,20,26,29)];C=Conf(60,3,.8);H=hud(('MEXICO...',.44,MXT(),.04,.86),('UNDER 30 SECONDS!!',.235,RG(),.92,1.62),('GOOOAL!!',.52,MXT(),1.68,99),y=1.0)
    def u(p,t):
        A(t,.26 if t>1.2 else .10);n=min(4,int(t/.24));[hid(o,i!=n) for i,o in enumerate(N)];k=min(1,max(0,(t-.85)/.35));bl.location=mix((.0,-.45,.17),(.55,3.25,1.25),k) if 0 else (mix(.0,.62,k),mix(-.45,3.2,k),.17+1.1*k+.5*sin(pi*k));bl.rotation_euler=(-t*14,0,0);g=t>1.2
        (a.pose(la=(.8*sin(t*15),.2),ra=(-.8*sin(t*15),.2),le=1.,re=1.,brow=-.6) if not g else yes(a));a.root.location=(-.35,mix(1.4,.4,ease(t/.7)) if not g else .4,.20*abs(sin(t*10))*g);a.root.rotation_euler=(0,0,mix(2.6,0,ease((t-.95)/.3)));a.idle(1.);a.mouth('open');b.pose(la=(.9,-.5),ra=(.9,-.5),le=1.7,re=1.7,brow=.9) if g else b.pose(la=(1.2,.5),ra=(1.2,.5),le=.3,re=.3,brow=-.5);b.idle(1.);b.mouth('open' if g else 'flat');C(t,1.2) if g else C(0,9);titles(H,t);camh(mix((-.9,-2.6,.6),(0,-2.9,1.65),ease(t/1.2)),(0,.9,1.58),27,t,.010+.06*math.exp(-abs(t-1.2)*8))
    return u
def i_gold():
    A=Crowd(stad(True,75,6));pd=mat('pod',(.86,.86,.88),.4);box((0,1.2,.25),(1.15,.9,.5),pd,None,bev=.03);text('1',(0,.735,.24),.34,Y_(1.2),None,ext=.004);m=mex((0,1.15,.50),0,'open',1.0);md=emp((0,-.285,.74),m.body);cyl((0,0,0),.12,.035,G(),md,(pi/2,0,0),bev=.01);[cap((d*.02,.0,.10),(d*.13,.07,.40),.020,mat('rbb',(.30,.10,.50),.6),md) for d in(-1,1)];C=Conf(90,4,.8);H=hud(('MEXICO TAKES',.33,MXT(),.05,.98),('THE GOLD!!',.44,Y_(2.4),1.00,99),y=1.08)
    def u(p,t): A(t,.26);C(t);yes(m);m.root.location.z=.50+.16*abs(sin(t*9));m.idle(1.);m.mouth('open');md.rotation_euler=(0,.2*sin(t*12),0);titles(H,t);camh(mix((.9,-2.1,.8),(0,-2.35,1.75),ease(t/.9)),(0,1.1,mix(1.6,2.02,ease(t/.9))),27,t,.010)
    return u
def i_cook():
    A=Crowd(stad(True,75,6));m=mex((-.52,.75,0),.15,'grin',.95);h=emp((0,.02,.60),m.head);ch=mat('chf',(.94,.94,.92),.85);cyl((0,0,.10),.33,.24,ch,h,bev=.03);[sph((.20*sin(q),.20*cos(q),.30),.17,ch,h,seg=18) for q in(0,1.26,2.51,3.77,5.03)];sph((0,0,.34),.20,ch,h,seg=18);b=bra((.80,1.35,0),-.35,'flat',.92);D_=sweat(b)
    pn=emp((0,0,0));lathe([(.01,0),(.30,0),(.36,.10),(.34,.10),(.28,.03),(.01,.03)],mat('pfn',(.06,.06,.065),.35,.7),pn,32);cap((-.34,0,.06),(-.72,0,.10),.035,BLK(),pn);bl=ball_(.17);F=[sph((0,0,-9),(.1,)*3,mat('fir%d'%(i%3),((1,.35,.03),(1,.62,.08),(1,.85,.35))[i%3],.5,emit=6),None,seg=10) for i in range(20)];sb=emp((.0,3.4,2.72));box((0,.03,0),(2.0,.08,.50),mat('brd',(.015,.025,.06),.4),sb,bev=.03);text('MEX 2 : 1 BRA',(0,-.03,-.01),.22,WE(1.7),sb,ext=.003);H=hud(('BRAZIL GOT',.34,BRT(),.03,.60),('COOKED!!',.56,RG(),.66,99),y=1.10)
    def u(p,t):
        A(t,.22);f=abs(sin(t*6));m.pose(la=(1.35,-.25),ra=(2.3,.4+.2*sin(t*12)),le=.5,re=.3,brow=.2,look=(.4,-.1));m.idle(1.);m.mouth('grin');pn.location=(.10,.10,1.02+.05*f);pn.rotation_euler=(0,-.12*f,0);bl.location=(.10,.10,1.24+.42*f);bl.rotation_euler=(t*9,0,t*4)
        b.pose(la=(2.4,-.5),ra=(2.4,-.5),le=1.6,re=1.6,brow=.9,look=(-.8,-.3));b.idle(1.);b.mouth('open');drip(D_,t)
        for i,o in enumerate(F): q=(t*2+i/20)%1;a=i*2.4;o.location=(.10+.27*cos(a)*(1-.5*q),.10+.27*sin(a)*(1-.5*q),1.08+.05*f+.42*q);o.scale=(.075*(1-q)+.008,)*3
        titles(H,t);camh(mix((1.0,-2.0,1.9),(0,-2.75,1.68),ease(t/.8)),(.05,.7,1.66),27,t,.008+.05*math.exp(-abs(t-.70)*8))
    return u
# ================================================================ SERIOUS PART
def j_pitch():
    W_((.10,.08,.16),.8,(.86,.42,.20));clouds(16,9,4,(.90,.50,.38));lawn((.06,.22,.06));goal_(4.6,1.5,2.0);sph((1.2,24,1.9),(1.7,.1,1.7),mat('snn',(1,.50,.16),.5,emit=3.),None);a=mex((-.42,.75,0),.2,'smirk',.95);b=bra((.42,.75,0),-.2,'smirk',.95);bl=ball_(.18);light((-2.4,-2.4,3.2),(0,.8,1.2),300,.6,(1,.74,.48));light((2.4,-1.8,2.8),(0,.8,1.2),200,.7,(.65,.72,1));light((1.,4.5,2.6),(0,.8,1.4),220,.6,(1,.55,.25));H=hud(('KEEP IT ON THE PITCH',.215,WE(1.7),.55,1.58),('NOBODY NEEDS THIS WAR',.20,WE(1.7),1.64,99),y=.94)
    def u(p,t):
        k=ease((t-.5)/.6)
        for c,d in((a,1),(b,-1)): c.pose(**{('ra' if d>0 else 'la'):(mix(.6,1.5,k),mix(.1,-.42,k)),('la' if d>0 else 'ra'):(.3,.08)},le=.3,re=.3,brow=.3,look=(d*.6,0));c.idle(1.);c.mouth('smirk')
        bl.location=(.0,.10,.18);titles(H,t);camh(mix((-.5,-2.6,1.2),(.25,-2.95,1.5),ease(p)),(0,.7,1.60),27,t,.003)
    return u
def m_end(): return D.end(.51,1.32,1.96,2.40)
CUTS=[(0,a_ships,'cut'),(2.10,a_bake,'cut'),(3.32,a_lob,'cut'),(6.80,b_two,'whip'),(10.05,b_vs,'whip'),(11.08,b_who,'cut'),(11.90,b_cool,'cut'),(14.58,c_sold,'whip'),(20.86,d_tank,'whip'),(27.38,e_sky,'whip'),(32.62,e_car,'cut'),(34.14,g_map,'whip'),(36.50,g_jung,'cut'),(39.30,h_call,'whip'),(47.00,i_stars,'cut'),(51.56,i_goal,'cut'),(53.74,i_gold,'cut'),(55.06,i_cook,'cut'),(56.48,j_pitch,'black'),(59.28,m_end,'whip')]
END=62.7
