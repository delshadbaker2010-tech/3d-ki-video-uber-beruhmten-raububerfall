"""Episode 5: Goldsboro 1961, two hydrogen bombs fall on North Carolina. Shot list + sets."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from jet_sets import *
OLV=lambda:mat('olv',(.10,.12,.055),.8);HULL=lambda:mat('bhull',(.60,.63,.67),.28,.35);BOMB=lambda:mat('bombm',(.50,.53,.55),.32,.35);RD=lambda:mat('rdl',(1,.05,.02),.4,emit=4);MUD=lambda:mat('mud',(.10,.060,.032),.75,noise=7)
YEL=lambda e=1.6:mat('ttl',(1,.80,.35),.4,emit=e)
# ---------------------------------------------------------------- cast
def flier(loc,rz=0,mood='flat',helmet=True,scale=1,dark=False):
    """air force crew: olive flight suit, white helmet"""
    c=Char(loc,rz,'plain',mood,scale,suit=OLV());H=c.head
    if helmet: sph((0,.045,.44),(.395,.36,.345),WHT(),H,seg=40);tor((0,-.02,.52),.375,.022,DST(),H,(.25,0,0)).scale=(1,.93,1)
    else: hair(H,mat('fh%d'%dark,(.010,.008,.007) if dark else (.12,.05,.02),.6))
    for d in(-1,1): cap((.15*d,-.225,.62),(.13*d,-.13,1.14),.026,mat('strp',(.45,.38,.22),.8),c.body)
    box((0,-.262,.86),(.30,.03,.05),mat('strp'),c.body,bev=.01);box((.13,-.235,1.0),(.10,.02,.05),mat('patch',(.05,.12,.35),.6),c.body,bev=.005)
    if dark: brown(c)
    return c
def brown(c):
    m=mat('skinb',(.26,.115,.055),.42)
    for o in [c.root]+list(c.root.children_recursive):
        if o.type in('MESH','CURVE'):
            for i,x in enumerate(o.data.materials):
                if x and x.name.startswith('skin'): o.data.materials[i]=m
def adam(loc,rz=0,mood='flat',helmet=False): return flier(loc,rz,mood,helmet,1,True)
def soldier(loc,rz=0,mood='flat',k=0):
    c=Char(loc,rz,'plain',mood,1,suit=mat('khk',(.26,.21,.11),.8));H=c.head;sph((0,.06,.40),(.362,.315,.30),mat('soh%d'%k,[(.05,.02,.01),(.35,.18,.05),(.02,.015,.012)][k%3],.5),H,seg=30);sph((0,.02,.53),(.42,.40,.27),mat('helm',(.10,.13,.06),.6),H,seg=36);cyl((0,.0,.50),.45,.03,mat('helm'),H,bev=.01);tor((0,0,.60),.28,.03,mat('belt',(.15,.09,.04),.5),c.body).scale=(1,.84,1);return c
def farmer(loc,rz=0,mood='flat'):
    c=person('plumber',loc,rz,mood);hat(c.head,mat('straw',(.70,.52,.24),.8),mat('sband',(.45,.05,.03),.6),'boater');return c
def cow(loc,rz=0,k=1.):
    e=emp(loc,None,(0,0,rz));e.scale=(k,)*3;w=mat('cww',(.86,.84,.80),.7);b=BLK();sph((0,0,.80),(.40,.72,.38),w,e);[sph(p,s,b,e) for p,s in(((.24,-.15,.92),(.20,.22,.20)),((-.25,.25,.85),(.18,.26,.22)),((.05,.45,1.0),(.24,.22,.20)))]
    [cyl((x,y,.27),.075,.55,w,e) or None for x in(-.2,.2) for y in(-.42,.42)];[cyl((x,y,.05),.08,.10,b,e) for x in(-.2,.2) for y in(-.42,.42)]
    H=emp((0,-.72,1.10),e);sph((0,-.10,.05),(.25,.30,.25),w,H);sph((0,-.34,-.06),(.19,.16,.15),mat('snout',(.85,.42,.38),.6),H);[sph((d*.07,-.49,-.04),(.025,.015,.03),b,H,seg=10) for d in(-1,1)];E=[]
    for d in(-1,1): sph((d*.32,.02,.16),(.15,.05,.08),b if d>0 else w,H,rot=(0,d*.3,0));cap((d*.14,.0,.26),(d*.19,-.02,.38),.028,mat('horn',(.75,.68,.50),.5),H);g=emp((d*.115,-.315,.13),H);E.append(g);sph((0,0,0),(.085,.06,.095),mat('eyew',(.95,.95,.95),.12),g);sph((0,-.05,0),(.045,.022,.05),b,g);sph((.015,-.072,.02),.011,mat('glint',(1,1,1),.2,emit=1.5),g)
    return e,H,E
# ---------------------------------------------------------------- props
def bomb(loc=(0,0,0),rot=(0,0,0),k=1.,p=None):
    """fat grey 1950s bomb, nose at -z"""
    e=emp(loc,p,rot);e.scale=(k,)*3;m=BOMB();lathe([(.03,-1.02),(.22,-.98),(.36,-.80),(.42,-.50),(.42,.45),(.36,.72),(.28,.95),(.24,1.02)],m,e,36);[tor((0,0,z),.425,.014,DST(),e) for z in(-.42,.0,.42)];tor((0,0,-.62),.405,.022,mat('bylw',(.85,.55,.04),.4),e)
    for i in range(4): a=i*pi/2+pi/4;box((.40*cos(a),.40*sin(a),.86),(.46,.035,.42),m,e,bev=.01,rot=(0,0,a))
    text('MK 39',(0,-.424,.18),.17,BLK(),e,ext=.002);box((.0,-.42,-.16),(.24,.02,.16),DST(),e,bev=.01);return e
def b52(k=1.,fire=False):
    """swept eight-engine bomber, nose at -y; returns pivot and the detachable right wing"""
    e=emp();e.scale=(k,)*3;w=HULL();f=lathe([(.03,-5.0),(.26,-4.85),(.42,-4.4),(.48,-3.6),(.48,2.8),(.36,3.9),(.16,4.9)],w,e,36);f.rotation_euler=(-pi/2,0,0);box((0,-4.42,.30),(.52,.30,.14),mat('cwin',(.95,.75,.45),.2,emit=1.4),e,bev=.04,rot=(.55,0,0));W=[]
    for d in(-1,1):
        g=emp((d*.40,-1.2,.22),e);W.append(g);me=bpy.data.meshes.new('wg');me.from_pydata([(0,-.7,.06),(d*5.6,2.6,.12),(d*5.6,3.2,.12),(0,1.3,.06),(0,-.7,-.12),(d*5.6,2.6,.06),(d*5.6,3.2,.06),(0,1.3,-.12)],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(0,3,7,4)]);me.materials.append(w);o=bpy.data.objects.new('wg',me);lib.S.collection.objects.link(o);o.parent=g
        for x in(1.9,3.6):
            for q in(-.17,.17): cyl((d*x+q,x*.58-.55,-.30),.15,.95,w,g,(pi/2,0,0),bev=.03);cyl((d*x+q,x*.58-1.03,-.30),.12,.03,BLK(),g,(pi/2,0,0))
            box((d*x,x*.58-.25,-.12),(.06,.6,.26),w,g,bev=0)
        sph((d*5.6,2.9,.09),.05,mat('nav%d'%(d>0),[(1,.03,.02),(.03,1,.1)][d>0],.3,emit=9),g,seg=12);me=bpy.data.meshes.new('ht');me.from_pydata([(d*.1,3.9,.15),(d*1.9,4.9,.2),(d*1.9,5.2,.2),(d*.1,4.8,.15),(d*.1,3.9,.08),(d*1.9,4.9,.16),(d*1.9,5.2,.16),(d*.1,4.8,.08)],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.materials.append(w);o=bpy.data.objects.new('ht',me);lib.S.collection.objects.link(o);o.parent=e
    me=bpy.data.meshes.new('vf');me.from_pydata([(x,y,z) for x in(-.05,.05) for y,z in((3.3,.35),(4.5,2.2),(5.1,2.2),(5.0,.15))],[],[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3)]);me.materials.append(w);o=bpy.data.objects.new('vf',me);lib.S.collection.objects.link(o);o.parent=e;box((0,4.62,1.55),(.115,.62,.30),RED(),e,bev=0);return e,W[1]
def bcan(p,k=1.):
    e=canopy(p,k)
    return e
def farm(lit=.5,house=True,sky_=True):
    if sky_: sky()
    box((0,10,-.1),(60,60,.2),mat('fld',(.075,.060,.032),.98,noise=4));m=mat('row',(.060,.085,.035),.95,noise=9);[sph((x*.95,9,-.02),(.24,12,.13),m) for x in range(-9,10)]
    if house:
        b=mat('barn',(.33,.030,.022),.8,noise=6);box((3.4,14,1.3),(3.2,3,2.6),b,None,bev=.03);cyl((3.4,14,3.25),2.55,1.35,mat('broof',(.10,.09,.09),.7),None,(0,0,pi/4),v=4,r2=.9);box((3.4,12.48,.9),(1.0,.06,1.7),WHT(),None,bev=0);box((3.4,12.44,.9),(.85,.06,1.55),b,None,bev=0);box((3.4,12.46,2.2),(.5,.06,.4),mat('hw',(1,.70,.30),.4,emit=5),None,bev=0);h=mat('hou',(.62,.60,.54),.8);box((-3.6,15,1.1),(2.8,2.4,2.2),h,None,bev=.03);cyl((-3.6,15,2.8),2.3,1.2,mat('broof'),None,(0,0,pi/4),v=4,r2=.15);[box((-3.6+x,13.77,1.2),(.45,.05,.6),mat('hw'),None,bev=0) for x in(-.7,.7)]
def tree(x,y,h=5.):
    b=mat('bark',(.06,.035,.02),.95,noise=8);tube([(x,y,0),(x+.10,y,h*.4),(x-.05,y,h*.7),(x+.05,y,h)],.17,b);[tube([(x,y,h*z),(x+dx*.5,y-.1,h*(z+.08)),(x+dx,y-.2,h*(z+.16))],.055,b) for z,dx in((.45,1.3),(.52,-1.4),(.64,1.1),(.72,-1.0),(.82,.8))]
def puff(n,c,m,seed=1):
    r=random.Random(seed);P=[(sph((0,0,-60),r.uniform(.5,1.)*c,m,seg=14),r.uniform(-1,1),r.uniform(-1,1),r.uniform(.5,1.),r.random()) for _ in range(n)];return P
def switch(s=1.,arm=False):
    """a big invented toggle: SAFE / ARM plate with a lever"""
    e=emp();e.scale=(s,)*3;box((0,.10,0),(1.05,.14,1.5),mat('splt',(.16,.18,.19),.45,.5),e,bev=.05);[cyl((x*.42,.02,z*.64),.035,.03,STEEL(),e,(pi/2,0,0),v=16) for x in(-1,1) for z in(-1,1)];S_=mat('sgrn',(.10,.95,.30),.4,emit=1.);A_=mat('sred',(1,.06,.03),.4,emit=.1);text('SAFE',(0,.015,.50),.20,S_,e,ext=.006);text('ARM',(0,.015,-.52),.22,A_,e,ext=.006);tor((0,.01,0),.17,.035,STEEL(),e,(pi/2,0,0));L=emp((0,.02,0),e);cap((0,0,0),(0,-.34,0),.052,STEEL(),L);sph((0,-.40,0),.095,RED(),L);L.rotation_euler.x=.72 if arm else -.72;return e,L,S_,A_
def field_men(P):
    return [soldier(p,r,m,i) for i,(p,r,m) in enumerate(P)]
def panel():
    W_((.012,.014,.02),.5);box((0,.5,1.4),(5,.1,5),mat('pnl',(.12,.14,.14),.5,.4,noise=3));[cyl((x,.44,z),.04,.03,STEEL(),None,(pi/2,0,0),v=12) for x in(-1.2,1.2) for z in(.3,1.,1.7,2.4)];[tube([(-1.6,.40,.4+.3*i),(-.6+.1*i,.30,.35+.32*i),(.4,.36,.5+.28*i),(1.7,.40,.3+.33*i)],.022,mat('wire%d'%i,[(.8,.05,.03),(.85,.65,.05),(.05,.25,.75),(.05,.55,.15)][i],.35)) for i in range(4)]
# ================================================================ HOOK
def a_drop():
    sky();e=b52(.42)[0];e.location=(1.2,17,8.6);e.rotation_euler=(0,.1,-1.0);B=[bomb(k=1.0),bomb(k=1.0)];light((-4,-5,5),(0,1,2),900,.6,MOON);light((3,-4,-2),(0,1,2),420,.6,WARM);light((0,3,8),(0,1,2),500,.5,(1,.5,.3));m=mat('spd',(.6,.7,.95),.4,emit=.7);R=rain(46,0,2,7,6,9,-2,k=1.1)
    def u(p,t): B[0].location=(-.75,.9,4.9-3.4*ease(t/.5)-.45*t);B[0].rotation_euler=(.35+.1*sin(t*5),.25,t*.8);B[1].location=(1.0,2.6,6.4-3.6*ease((t-.45)/.6)-.3*t);B[1].rotation_euler=(-.3,-.3+.1*sin(t*4),-t);R(t,0,0,-16);camh(mix((.5,-4.4,.6),(-.2,-3.9,1.0),ease(p)),(0,1.2,1.9),24,t,.05)
    return u
def a_usa():
    farm();light((-3,-3,4),(0,1,1),320,.4,MOON);light((2,-2,2.2),(0,.6,1.3),70,.3,WARM);c=farmer((-.45,.6,0),0,'open');W,H,E=cow((.95,1.3,0),-.35);w=mat('woodp',(.35,.17,.06),.7,noise=6);[box((x,2.6,1.0),(.10,.10,3.2),w) for x in(-1.0,1.0)];box((0,2.55,3.22),(2.7,.08,.80),mat('sgn2',(.03,.16,.10),.5),None,bev=.03);text('WELCOME TO',(0,2.48,3.40),.20,WHT(),ext=.004);text('NORTH CAROLINA',(0,2.48,3.12),.235,WHT(),ext=.004)
    def u(p,t): a=ease(t/.3);c.pose(la=(.4*a,.35),ra=(2.3*a,.5),re=.15,le=.6,head=(-.42*a,0,.05),look=(0,.8*a),browz=.05*a,brow=.3);c.live(t);c.wide(1.+.22*a);H.rotation_euler=(-.55*a,0,.1*sin(t*3));[setattr(g,'scale',(1+.35*a,)*3) for g in E];camh(mix((.2,-3.7,1.0),(.15,-3.2,1.15),ease(p)),(.15,1.0,1.85),23,t,.015)
    return u
def a_oops():
    desk();c=agent((0,.95,0),0);c.mouth('flat');light((1.2,-1.6,2.6),(0,.9,1.5),130,.2,WARM);light((-1.6,-.6,2.),(0,.9,1.4),60,.3,COOL);D=[sph((.30,-.20,.60),(.022,.02,.032),mat('swt',(.55,.78,1),.05,emit=.2),c.head,seg=12) for _ in range(2)]
    def u(p,t): a=ease((t-.25)/.2);c.pose(la=(1.0,-.1),ra=(1.0,-.1),le=1.,re=1.,head=(.06,0,-.35+.35*a),look=(.9-1.8*ease((t-.75)/.15),0),brow=-.35,browz=.04);c.idle(1.);c.mouth('sad');[setattr(d,'location',(.30+.02*i,-.20,.62-.30*((t*.8+i*.5)%1))) for i,d in enumerate(D)];camh(mix((-.2,-2.3,1.7),(0,-1.5,1.62),ease(t/.5)),(0,.8,1.55),28,t,.006)
    return u
# ================================================================ THE FLIGHT
def b_sky():
    sky();e=b52(.78)[0];T=text('1961',(0,7,6.2),1.5,YEL(1.8),ext=.06);light((-8,-8,9),(0,4,2),2600,.6,MOON);light((7,-4,-3),(0,4,2),900,.6,(.4,.5,1))
    def u(p,t): e.location=(1.5-.8*t,5.0-.5*t,2.2+.08*sin(t*1.5));e.rotation_euler=(0,.06*sin(t),-1.05);k=ease((t-.45)*6);T.scale=(max(.001,k),)*3;camh((-1.4+.3*t,-7.2,1.2),(0,4,3.0),25,t,.03)
    return u
def b_circle():
    farm(house=True);e=b52(.62)[0];light((-6,-4,9),(0,7,4),2200,.6,MOON);light((4,2,1),(0,7,4),260,.5,WARM)
    def u(p,t): a=-.9+t*.55;e.location=(3.2*sin(a),9-2.6*cos(a),5.4);e.rotation_euler=(0,-.42,a+pi/2+pi);camh(mix((.4,-1.8,.9),(0,-1.4,1.1),p),(e.location.x*.55,8.5,4.6),25,t,.02)
    return u
def b_crew():
    P=cockpit();light((0,-1.4,2.3),(0,.2,1.4),60,.3,WARM);light((-1.2,-1.3,1.6),(-.6,.1,1.4),22,.2,COOL)
    def u(p,t): [(c.pose(la=(1.0,.1),ra=(1.0,.1),le=.5,re=.5,head=(0,0,d*.25*ease((t-.2)*3)),look=(d*.5,0)),c.live(t+i)) for i,(c,d) in enumerate(zip(P,(1,-1)))];camh(mix((.35,-2.6,1.75),(-.2,-2.3,1.7),ease(p)),(0,.1,1.42),25,t,.012)
    return u
def b_bay():
    W_((.012,.014,.02),.5);w=mat('bayw',(.14,.17,.15),.6,.3);box((0,2.4,1.4),(5,.1,4),w);box((0,0,3.0),(5,5,.1),w);floor((.05,.055,.05),.3);[tor((0,-1.2+y*.9,1.4),2.05,.07,w,None,(pi/2,0,0)) for y in range(4)];B=[bomb((x,.55+.35*(x>0),1.45),(-pi/2+.12,0,.22*(-1 if x<0 else 1)),1.0) for x in(-.62,.62)];[box((x,.6,2.6),(.10,.10,.9),STEEL()) for x in(-.62,.62)];K=light((0,-1.6,2.6),(0,.4,1.4),150,.2,(1,.30,.18));light((-1.6,-1.8,1.4),(0,.4,1.4),70,.2,COOL)
    def u(p,t): [setattr(b.rotation_euler,'y',.02*sin(t*3+i)) for i,b in enumerate(B)];K.data.energy=150*(1+.1*sin(t*9));camh(mix((-1.0,-3.0,1.1),(.7,-2.7,1.6),ease(p)),(0,.3,1.45),25,t,.012)
    return u
def b_size():
    """1 dot against 250 dots"""
    W_((.010,.012,.022),.5);box((0,3,2),(12,.1,10),mat('szw',(.035,.045,.075),.9));a=mat('dot1',(1,.80,.35),.4,emit=2.6);b=mat('dot2',(1,.20,.05),.4,emit=2.2);o1=sph((0,0,3.42),.085,a,seg=16);T=text('1 DOT = HIROSHIMA',(0,0,3.10),.20,WHT(),ext=.004);T2=text('250 DOTS = ONE OF THESE',(0,0,-.02),.17,WHT(),ext=.004);D=[(sph((-.98+.14*(i%15),0,2.76-.155*(i//15)),.052,b,seg=12),i) for i in range(250)];light((0,-3,3),(0,0,2),40,.5)
    def u(p,t):
        o1.scale=(.085*(ease(t*6) or .01),)*3;n=250*ease((t-.75)/1.5);[(setattr(o,'hide_render',i>=n)) for o,i in D];T2.hide_render=t<2.0;camh(mix((0,-3.1,2.9),(0,-4.15,1.75),ease((t-.5)/1.4)),mix((0,0,3.05),(0,0,1.72),ease((t-.5)/1.4)),29,t,.004)
    return u
# ================================================================ THE LEAK
def c_leak():
    sky();e,w=b52(1.);e.rotation_euler=(0,0,.35);light((-3,-6,7),(2,1,1),1500,.5,MOON);light((5,-3,-1),(2,0,0),420,.5,(1,.45,.25));m=mat('fuel',(.75,.86,1),.2,emit=.7);P=puff(60,.11,m,4)
    def u(p,t):
        lib.bpy.context.view_layer.update();o=w.matrix_world@Vector((2.7,1.45,.0));d=(e.matrix_world.to_3x3()@Vector((0,1,0))).normalized()
        for s,x,z,v,f in P: q=(t*1.7+f)%1;s.location=o+d*(q*5.2)+Vector((x*.40*q,0,z*.32*q-.5*q*q));s.scale=(.05+.16*q*v,)*3
        e.location=(0,0,.05*sin(t*3));camh(mix((5.6,-3.6,2.7),(5.0,-2.4,2.1),ease(p)),(2.55,1.4,.1),25,t,.03)
    return u
def c_gauge():
    W_((.012,.014,.02),.5);box((0,.3,1.4),(5,.1,5),mat('cpd',(.045,.05,.055),.6));cyl((0,.2,1.45),.74,.12,DST(),None,(pi/2,0,0),v=60,bev=.03);cyl((0,.13,1.45),.66,.02,mat('dlf',(.80,.77,.66),.6),None,(pi/2,0,0),v=60);text('FUEL',(0,.11,1.12),.17,BLK(),ext=.003);text('F',(.47,.11,1.62),.18,BLK(),ext=.003);text('E',(-.47,.11,1.62),.18,mat('ered',(.75,.02,.01),.5),ext=.003);[box((.57*cos(a),.115,1.45+.57*sin(a)),(.09,.01,.022),BLK(),None,bev=0,rot=(0,-a,0)) for a in [pi*i/8 for i in range(9)]];N=emp((0,.09,1.45));box((.23,0,0),(.46,.015,.035),mat('ndl',(.75,.02,.01),.4),N,bev=0);cyl((0,0,0),.05,.03,BLK(),N,(pi/2,0,0));lm=mat('lamp',(1,.05,.02),.3,emit=3);sph((.0,.18,2.42),(.13,.08,.13),lm);K=light((0,-.6,2.4),(0,.1,1.6),20,.1,(1,.1,.05));light((-.8,-1.6,2.),(0,.2,1.4),32,.2,WARM)
    def u(p,t): f=1 if sin(t*15)>0 else .1;emis(lm,9*f);K.data.energy=34*f;N.rotation_euler=(0,-(.35+2.45*ease(t/1.0))+.03*sin(t*40),0);camh(mix((.35,-2.5,1.5),(.1,-1.9,1.55),ease(p)),(0,.1,1.62),27,t,.02)
    return u
def c_turn():
    P=cockpit();light((0,-1.5,2.3),(0,.2,1.4),50,.3,WARM);K=light((0,-1.2,2.4),(0,.2,1.3),90,.2,(1,.08,.04))
    def u(p,t): j=.02*sin(t*47);K.data.energy=130 if sin(t*15)>0 else 12;[(c.mouth('sad'),c.pose(la=(1.15,.05),ra=(1.15,.05),le=.35,re=.35,head=(.05+j,.22,(-.2,.2)[i]),brow=-.45,lean=.08+j),c.idle(1.),c.wide(1.12)) for i,c in enumerate(P)];camh(mix((.4,-2.5,1.7),(.1,-1.9,1.6),ease(p)),(0,.1,1.45),25,t,.05,roll=.08*ease(t/.7))
    return u
def c_break():
    sky();e,w=b52(.95);e.location=(0,4,2.4);e.rotation_euler=(0,0,-.55);light((-6,-7,8),(0,4,2),2300,.6,MOON);light((4,-3,-2),(1,3,2),700,.5,(1,.40,.18));F=mat('fire',(1,.35,.06),.5,emit=4);P=puff(34,.2,F,8);S_=puff(26,.3,mat('smk',(.10,.10,.12),1),5);q0=Vector(w.location)
    def u(p,t):
        a=max(0,t-.85);e.rotation_euler=(.10*a,.10*sin(t*9)*(t<.85)+.42*a,-.55+.12*a);e.location=(-.25*a,4,2.4-.55*a*a);w.location=q0+Vector((1.3*a,.5*a,.9*a-.5*a*a));w.rotation_euler=(.8*a,-1.7*a,.5*a);lib.bpy.context.view_layer.update();o=e.matrix_world@Vector((.55,-.9,.2))
        for L,sp,on in((P,1.5,.75),(S_,1.0,.95)):
            for s,x,z,v,f in L: k=(t*sp+f)%1;s.location=o+Vector((x*.9*k+.3*k,1.6*k,z*.7*k+.9*k)) if t>on else (0,0,-60);s.scale=((.12+.42*v*k)*(1 if sp==1. else (1-k)+.05),)*3
        camh(mix((1.2,-6.4,1.6),(.3,-5.6,2.),ease(p)),(.4,4,2.1-.3*a),25,t,.03+.10*math.exp(-a*5)*(t>.85))
    return u
def d_out():
    """five white canopies open one after another"""
    sky();light((-5,-6,7),(0,5,3),2200,.6,MOON);light((4,-4,0),(0,5,3),600,.5,WARM);C_=[]
    for i,(x,y,z,k) in enumerate(((-.9,3.,2.9,1.),(1.25,4.5,4.3,1.),(-2.2,7.,5.6,1.1),(2.7,8.,2.6,1.1),(.4,9.5,6.8,1.2))): e=emp((x,y,z));q=canopy(e,.95*k);c=flier((0,0,-2.55*k),0,'open',scale=.72*k);c.root.parent=e;c.pose(la=(2.7,.25),ra=(2.7,.25),le=.2,re=.2);C_.append((e,q,c,z))
    def u(p,t):
        for i,(e,q,c,z) in enumerate(C_): a=ease((t-.12-.18*i)/.25);q.scale=(max(.05,a)*.95,)*2+(.5+.5*a,);e.location.z=z+1.8*(1-a)-.35*t;e.rotation_euler=(0,.12*sin(t*2+i),0);c.live(t+i)
        camh(mix((.2,-5.2,.8),(-.1,-4.8,1.2),ease(p)),(0,5,3.0),29,t,.02)
    return u
def d_three():
    """quiet: three helmets on a bench"""
    W_((.010,.012,.022),.4);floor((.03,.03,.04),.4);box((0,3,2),(9,.1,6),mat('lkw',(.05,.065,.085),.9));box((0,.3,.62),(2.9,.6,.08),mat('woodp',(.35,.17,.06),.6,noise=6));[box((x,.3,.3),(.10,.5,.6),DST()) for x in(-1.2,1.2)]
    for x in(-.82,0,.82): sph((x,.3,.93),(.30,.31,.29),WHT(),seg=40);sph((x,.12,.90),(.235,.20,.17),BLK());tor((x,.27,.98),.295,.016,DST(),None,(.3,0,0))
    light((-1.7,-.7,3.0),(0,.3,.8),85,.25,(.8,.88,1));light((1.8,1.8,2.2),(0,.3,.9),40,.3,WARM)
    def u(p,t): camh(mix((.15,-2.75,1.35),(0,-2.45,1.25),p),(0,.3,.95),25,0,0)
    return u
# ================================================================ ADAM MATTOCKS
def e_seat():
    P=cockpit();c=adam((0,.62,.12),0,'flat');light((0,-1.5,2.4),(0,.4,1.6),75,.3,WARM);K=light((0,-1.0,2.4),(0,.2,1.3),40,.2,(1,.08,.04));light((1.0,-.6,2.2),(0,.6,1.6),30,.2,COOL)
    def u(p,t): K.data.energy=60 if sin(t*14)>0 else 8;[(q.pose(la=(1.1,.05),ra=(1.1,.05),le=.4,re=.4,head=(.1,0,0),brow=-.3),q.live(t+i)) for i,q in enumerate(P)];s=ease((t-1.35)/.25);c.pose(la=(.35+.3*s,.2+.55*s),ra=(.35+.3*s,.2+.55*s),le=1.0+.8*s,re=1.0+.8*s,head=(0,.12*s,(.6 if .3<t<.8 else -.6 if t<1.3 else 0)*(1-s)),look=((.8 if t<.8 else -.8)*(1-s),0),browz=.05*s,brow=.3);c.mouth('sad' if s>.5 else 'flat');c.idle(1.);c.wide(1.12);camh(mix((.1,-2.5,1.95),(0,-1.75,1.85),ease(p)),(0,.5,1.62),25,t,.02)
    return u
def e_hatch():
    sky();w=HULL();o=lathe([(1.5,-6),(1.5,6)],w,None,64);o.rotation_euler=(-pi/2,0,0);o.location=(0,1,-1.5);[tor((0,y,-1.5),1.503,.010,DST(),None,(pi/2,0,0)) for y in(-2,-.5,1.8,3.2)];tor((0,.6,.0),.44,.05,DST());cyl((0,.6,-.012),.42,.02,BLK());l=emp((0,1.05,.03));cyl((0,-.44,.02),.43,.05,w,l,bev=.01);c=adam((0,.6,-2.0),0,'open',True);R=rain(70,0,1,6,7,5,-1.5,k=.8);light((-2.6,-3,3.2),(0,.6,.6),330,.4,MOON);light((1.4,-3,2.4),(0,1.2,1.4),260,.3,(1,.5,.3));light((0,.6,-.4),(0,.6,1),18,.1,(1,.15,.08))
    def u(p,t): l.rotation_euler.x=-2.0*ease(t/.22);a=ease((t-.15)/.55);b=ease((t-1.25)/.5);c.root.location=(.1*b,.6+1.5*b,-2.1+1.35*a+1.5*b);c.pose(la=(1.3*a+1.2*b,.35),ra=(1.3*a+1.2*b,.35),le=.6*(1-b)+.1,re=.6*(1-b)+.1,head=(-.1,0,.12*sin(t*9)),brow=.35,browz=.04,lean=-.3*b);c.idle(1.);c.wide(1.22);R(t,-.5,5,3.5);camh(mix((-1.35,-2.7,.75),(-.9,-2.5,.95),ease(p)),(0,.7,.62+.5*b),25,t,.04)
    return u
def e_float():
    farm(sky_=True);e=emp((0,1.4,3.9));q=canopy(e,1.05);c=adam((0,0,-2.72),0,'grin',True);c.root.parent=e;light((-3,-4,4),(0,1.3,2.3),420,.4,MOON);light((2.4,-2.5,1.6),(0,1.3,2.),100,.3,WARM)
    def u(p,t): q.scale=(1.05*ease(.3+t*3),)*2+(1.05,);e.rotation_euler=(0,.14*sin(t*3.4),0);e.location.z=4.4-.5*t;c.pose(la=(2.75,.25),ra=(2.75,.25),le=.15,re=.15,head=(.05,.1*sin(t*3),0),browz=.05,brow=.3);c.leg[0].rotation_euler.x=.35*sin(t*6);c.leg[1].rotation_euler.x=-.35*sin(t*6);c.live(t);camh((.2,-3.2,1.7),(0,1.3,2.75-.3*t),23,t,.02)
    return u
def gate(day=False):
    sky();box((0,8,-.1),(40,40,.2),mat('road',(.05,.052,.055),.6,noise=9));w=mat('gbox',(.42,.44,.40),.7)
    for d in(-1,1):
        for i in range(7): cyl((d*(1.55+.5*i),3.2,1.1),.03,2.2,STEEL(),None,v=10)
        [cap((d*1.55,3.2,z),(d*5,3.2,z),.016,STEEL()) for z in(.4,.8,1.2,1.6,2.0)]
    box((1.75,2.5,1.05),(1.0,1.0,2.1),w,None,bev=.03);box((1.75,1.98,1.45),(.7,.04,.6),mat('hw',(1,.70,.30),.4,emit=2.5));box((0,3.1,2.95),(3.7,.12,.62),mat('sgnb',(.03,.08,.22),.5),None,bev=.02);text('AIR FORCE BASE',(0,3.02,2.95),.30,WHT(),ext=.005);[cyl((d*1.75,3.1,1.5),.05,3.,STEEL()) for d in(-1,1)]
def bundle(p,loc): 
    e=emp(loc,p);m=mat('silk',(.82,.80,.74),.75);[sph((x,y,z),s,m,e,seg=24) for x,y,z,s in((0,0,0,(.34,.24,.26)),(.20,.02,.12,(.22,.2,.2)),(-.2,.0,.10,(.23,.2,.2)),(.02,-.05,.22,(.2,.18,.16)))];tube([(.2,0,-.1),(.35,-.05,-.4),(.25,.05,-.75),(.45,.5,-.95)],.07,m,e);[tube([(x,-.1,-.1),(x*1.3,-.2,-.4),(x*1.8,.1,-.7)],.010,WHT(),e) for x in(-.15,.05,.15)];return e
def f_gate():
    gate();c=adam((0,0,0),0,'smirk');b=bundle(c.body,(0,-.36,.86));light((-2.2,-3,3.6),(0,.3,1.2),260,.3,MOON);light((1.7,-1.2,2.8),(0,.2,1.2),130,.2,WARM)
    def u(p,t): c.loc=(-.1,2.6-.78*t,0);c.root.location.y=2.6-.78*t;c.walk(t,1.7,.42,la=(1.0,-.12),ra=(1.0,-.12),le=.9,re=.9,head=(-.05,.06*sin(t*5),0),browz=.03);y=c.root.location.y;camh(mix((.7,-3.4,.9),(-.4,-2.9,1.25),ease(p)),(0,y,1.35),25,t,.018)
    return u
def f_guard():
    gate();c=adam((0,.9,0),0,'flat');b=bundle(None,(0,.25,.24));G_=[soldier((d*.98,.55,0),d*1.15,'flat',i) for i,d in enumerate((-1,1))];[ (cyl((0,-.05,-.33),.03,.30,DST(),g.elb[k],(1.2,0,0)),cyl((0,-.22,-.40),.045,.02,mat('tl',(1,.92,.7),.3,emit=14),g.elb[k],(1.2,0,0))) for g,k in zip(G_,(1,0))];light((-2,-2.8,3.2),(0,.7,1.3),190,.3,MOON);light((1.8,-2.2,2.4),(0,.7,1.3),110,.2,WARM)
    def u(p,t):
        h=ease((t-.50)/.18);c.pose(la=(2.5*h+.2,.35*h),ra=(2.5*h+.2,.35*h),le=.5*h+.1,re=.5*h+.1,head=(0,0,(.4*sin(t*4.5))*(t>.9)),look=(sin(t*4.5)*(t>.9),0),browz=.05*h,brow=.3);c.mouth('open' if .5<t<1.2 else 'flat');c.idle(1.);c.wide(1.+.2*h)
        for i,g in enumerate(G_): s=(-1,1)[i];a=ease((t-.35)/.2);g.pose(**{('la','ra')[1-i]:(1.35*a,.05),('ra','la')[1-i]:(.2,.15)},le=.1,re=.1,head=(0,0,0),brow=-.5,lean=.06*a);g.talk(t*1.0+i) if t<1.6 else g.mouth('flat');g.live(t+i)
        b.location.z=.24+max(0,.75*(1-((t-.5)/.25)**2)) if .5<t<.75 else (.9 if t<=.5 else .24);b.location.y=.45;camh(mix((0,-3.7,1.45),(0,-3.0,1.5),ease(p)),(0,.6,1.38),25,t,.015)
    return u
def f_bruh():
    gate();c=adam((0,.4,0),0,'flat');light((-1.6,-1.8,2.6),(0,.4,1.6),120,.2,MOON);light((1.3,-1.6,2.),(0,.4,1.6),75,.15,WARM)
    def u(p,t): c.pose(la=(2.6,.35),ra=(2.6,.35),le=.5,re=.5,lid=.38,brow=.05,head=(0,0,0),look=(0,0));c.idle(1. if not .42<t<.52 else 0);camh(mix((0,-2.0,1.62),(0,-1.45,1.62),p),(0,.3,1.60),29,0,0)
    return u
# ================================================================ BOMB ONE
def g_two():
    sky();B=[bomb(k=1.1),bomb(k=.9)];e=b52(.4)[0];e.location=(2.4,20,9.5);e.rotation_euler=(.25,.5,-.7);light((-4,-4,5),(0,2,2),900,.5,MOON);light((3,-3,-1),(0,2,1),380,.5,(1,.5,.3));R=rain(46,0,2,7,6,9,-2,k=1.1)
    def u(p,t): B[0].location=(-.8,1.6,2.9-.5*t);B[0].rotation_euler=(.25*sin(t*2.6),.35,t*.5);B[1].location=(1.2,4.,4.2-.6*t);B[1].rotation_euler=(-.4,-.45+.2*sin(t*3),-t*.7);R(t,0,0,-15);camh((.2,-4.3,1.4-.3*t),(.05,2,2.35-.4*t),24,t,.04)
    return u
def g_chute():
    farm();e=emp((0,2.4,5.));q=canopy(e,1.7);b=bomb((0,0,-3.0),(0,0,0),1.,e);[tube([(0,0,-2.1),(.02,0,-2.0)],.03,DST(),e)];light((-4,-4,6),(0,2.4,3),900,.5,MOON);light((3,-3,1),(0,2.4,2),260,.4,WARM)
    def u(p,t): a=ease((t-.55)/.35);q.scale=(1.7*max(.06,a),)*2+(1.7*(.7+.3*a),);e.location.z=mix(8.2,5.9,ease(t/.8))-.75*max(0,t-.8);e.rotation_euler=(.05*sin(t*2),.13*sin(t*2.3),0);camh(mix((.3,-5.4,1.0),(-.2,-4.7,1.2),ease(p)),(0,2.4,e.location.z-1.5),23,t,.02)
    return u
def treebomb():
    farm();tree(.75,2.2,5.6);e=emp((0,1.9,4.4));q=canopy(e,1.35);q.rotation_euler=(.5,.55,0);q.location=(.55,.1,.35);b=bomb((-.10,0,-2.95),(0,0,0),1.,e);[tube([(-.10+.2*d,0,-1.95),(.1+.3*d,.05,-.9),(.45+.3*d,.1,.15)],.012,WHT(),e) for d in(-1,0,1)];return e,b
def g_tree():
    e,b=treebomb();W,H,E=cow((1.55,.5,0),-1.0,.85);light((-3.5,-3.5,5),(0,1.8,2),620,.4,MOON);light((2.6,-2.5,2),(.3,1.5,1.6),150,.3,WARM)
    def u(p,t): k=math.exp(-t*2.2);e.rotation_euler=(0,.30*k*cos(t*8),0);H.rotation_euler=(-.2,.2*sin(t*2),-.35+.1*sin(t*4));[setattr(g,'scale',(1.25,)*3) for g in E];camh(mix((-.5,-4.4,1.3),(-.2,-3.9,1.5),ease(p)),(.25,1.5,1.9),24,t,.02+.05*k)
    return u
def h_steps():
    """abstract: three lamps switch on, the fourth stays dark"""
    panel();L=[];light((-1.4,-2.2,2.6),(0,.4,1.4),65,.2,COOL);light((1.5,-2,1.),(0,.4,1.4),22,.2,WARM)
    for i in range(4): z=2.32-i*.62;m=mat('st%d'%i,(.25,.05,.03),.35,emit=.1);box((0,.38,z),(1.75,.10,.50),DST(),None,bev=.04);cyl((-.60,.30,z),.17,.08,STEEL(),None,(pi/2,0,0));sph((-.60,.26,z),(.135,.08,.135),m);T=text('STEP %d'%(i+1),(.22,.315,z),.23,WHT(),ext=.004);L.append(m)
    K=light((0,-1.2,1.5),(0,.4,1.4),0,.3,(1,.2,.08))
    def u(p,t):
        n=0
        for i,x in enumerate((2.84,3.70,4.53)):
            on=t>x;n+=on;ecol(L[i],(1,.16,.04) if on else (.18,.03,.02));emis(L[i],(1.6+5*math.exp(-(t-x)*7)) if on else .1)
        ecol(L[3],(.18,.03,.02));emis(L[3],1.2*(sin(t*22)>0) if t>4.7 else .1);K.data.energy=16*n;camh(mix((-.8,-3.3,1.9),(.1,-2.55,1.35),ease(p)),mix((-.1,.3,1.8),(0,.3,1.38),ease(p)),25,t,.012+.01*n)
    return u
def h_guess():
    e,b=treebomb();c=farmer((-1.0,.4,0),2.4,'open');t_=torch_(c.elb[1]);t_.scale=(.8,)*3;W,H,E=cow((1.3,.2,0),2.2,.8);light((-3,-3,4),(0,1.4,1.5),420,.4,MOON);S_=light((-.75,.3,1.5),(0,1.7,1.5),120,.05,(1,.92,.72),'SPOT',.6);light((2.2,-1.8,1.6),(0,1,1.3),70,.3,WARM)
    def u(p,t): e.rotation_euler=(0,.03*sin(t*2),0);q=ease((t-.75)/.25);c.pose(ra=(1.3,.0),la=(.3,.2),re=.1,head=(0,0,-2.0*q),look=(0,0),browz=.05,brow=.35);c.root.rotation_euler.z=2.4-.9*q;c.live(t);c.wide(1.22);H.rotation_euler=(-.1,0,1.1*q*0+.1*sin(t*5));camh(mix((.35,-3.4,1.4),(.0,-2.9,1.45),ease(p)),(-.1,1.0,1.40),24,t,.012)
    return u
def swset(arm=False):
    W_((.010,.012,.02),.5);box((0,1.6,1.3),(9,.1,7),mat('swb',(.05,.06,.075),.8));e,L,S_,A_=switch(1.,arm);e.location=(0,.2,1.45);return e,L,S_,A_
def h_switch():
    e,L,S_,A_=swset();light((-1.3,-1.9,2.7),(0,.1,1.5),80,.12,WARM);light((1.5,-1.0,1.8),(0,.1,1.5),40,.12,COOL);K=light((0,-1.6,3.4),(0,.1,1.5),0,.05,(1,.95,.85),'SPOT',.55)
    def u(p,t): a=ease((t-.05)/.10);K.data.energy=330*a;q=ease((t-1.15)/.35);e.scale=(1.-.55*q,)*3;e.rotation_euler=(0,0,.25*sin(t*1.4));emis(S_,3);camh(mix((.3,-2.8,1.35),(-.1,-2.4,1.5),ease(p)),(0,.1,1.45),27,t,.008)
    return u
def h_armor():
    e,L,S_,A_=swset();emis(S_,3);e.scale=(.55,)*3;light((-1.2,-1.9,2.6),(0,0,1.5),80,.12,WARM);light((1.5,-1.4,1.4),(0,0,1.5),50,.15,(.6,.3,1));sh=emp((0,-.50,1.42));m=mat('shd',(.95,.62,.12),.2,.9);me=bpy.data.meshes.new('sh');P=[(-.62,.62),(0,.74),(.62,.62),(.60,.05),(.36,-.45),(0,-.78),(-.36,-.45),(-.60,.05)];n=len(P);me.from_pydata([(x,-.06,z) for x,z in P]+[(x,.06,z) for x,z in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]);me.materials.append(m);o=bpy.data.objects.new('sh',me);lib.S.collection.objects.link(o);o.parent=sh;b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=3;text('1',(0,-.075,.0),.70,BLK(),sh,ext=.012);RY=[box((1.02*cos(a),.5,1.42+1.02*sin(a)),(.34,.02,.05),mat('ray',(1,.80,.30),.4,emit=2.5),None,bev=0,rot=(0,-a,0)) for a in [i*pi/6 for i in range(12)]]
    def u(p,t): a=ease((t-.42)/.16);sh.location=(0,-.50-1.6*(1-a),1.42+.0*a);sh.hide_render=False;hid(sh,t<.42);sh.rotation_euler=(0,0,.35*sin(t*3)*(1-a*.5));[setattr(o,'hide_render',t<.56) for o in RY];camh(mix((.25,-3.0,1.4),(0,-2.7,1.48),ease(p)),(0,0,1.45),27,t,.01+.05*math.exp(-abs(t-.56)*9)*(t>.56))
    return u
# ================================================================ BOMB TWO
def i_drop():
    sky();b=bomb(k=1.1);R=rain(80,0,2,6,6,9,-3,k=1.8);light((-3,-4,5),(0,2,2),700,.5,MOON);light((2.5,-3,-1),(0,2,1.5),380,.4,(1,.42,.2))
    def u(p,t): b.location=(.08*sin(t*31),1.6,2.+.06*sin(t*27));b.rotation_euler=(.10,.16+.03*sin(t*33),t*2.4);R(t,0,0,-30);camh(mix((.7,-3.0,-.6),(-.5,-2.6,.2),ease(p)),(0,1.6,1.95),24,t,.05,roll=.12*p)
    return u
def i_hit():
    farm();b=bomb(k=.8);P=puff(64,.22,MUD(),3);cr=emp((0,3.6,0));tor((0,0,.02),1.1,.30,MUD(),cr);cyl((0,0,.035),.95,.03,BLK(),cr);W,H,E=cow((-1.75,2.2,0),.6,.8);light((-4,-4,6),(0,3.4,1),950,.5,MOON);light((3,-2,2),(0,3,1),260,.4,WARM);F=light((0,2.6,1.4),(0,3.6,.3),0,.5,(1,.85,.6),'POINT')
    def u(p,t):
        T=.30;a=t-T;b.location=(0,3.6,max(-3,7.-26*t));b.rotation_euler=(0,0,t);cr.scale=(max(.001,ease(a*7)),)*2+(max(.001,ease(a*7)),);F.data.energy=600*math.exp(-abs(a)*12)*(a>0)
        for i,(s,x,y,v,f) in enumerate(P): s.location=(x*2.1*a*(.5+v),3.6+y*1.6*a*(.5+v),(3.6+3.4*f)*v*a-2.3*a*a) if a>0 else (0,0,-60);s.scale=(.08+.24*v,)*3
        q=max(0,a-.05);W.location=(-1.75-.25*ease(q*4),2.2,max(0,.55*(1-((q-.25)/.25)**2)) if 0<q<.5 else 0);[setattr(g,'scale',(1.+.5*(a>0),)*3) for g in E];H.rotation_euler=(-.25*(a>0),0,.5*(a>0));camh(mix((.3,-3.6,1.2),(.0,-3.0,1.5),ease(p)),(-.15,3.2,1.25),24,t,.015+.16*math.exp(-max(0,a)*4)*(a>0))
    return u
def pit():
    sky();m=MUD();box((0,8,-.1),(40,12,.2),mat('fld',(.075,.060,.032),.98,noise=4));lathe([(2.1,-1.3),(2.3,-.6),(2.7,0),(3.1,.30),(3.9,.05),(4.6,0)],m,None,40,loc=(0,1.4,0));cyl((0,1.4,-1.28),2.3,.1,m)
    for x in(-2.6,2.6): cyl((x,3.6,1.5),.05,3.,DST());box((x,3.5,3.05),(.7,.2,.42),mat('fldl',(1,.92,.75),.3,emit=5));light((x,3.0,3.0),(0,1.2,-.3),300,.25,(1,.86,.62))
    light((0,-3.4,2.8),(0,1.2,.2),170,.4,MOON)
def shovel(p=None):
    sh=emp((0,0,0),p);cap((0,0,.55),(0,0,-.35),.024,WOOD(),sh);box((0,0,-.52),(.26,.035,.34),STEEL(),sh,bev=.02);return sh
def i_dig():
    pit();M_=field_men([((-.85,1.0,-.50),.35,'flat'),((.80,.7,-.50),-.4,'sad'),((.05,2.2,-.45),0,'flat')]);S_=[shovel() for _ in M_];P=puff(30,.10,MUD(),6)
    def u(p,t):
        for i,(c,s) in enumerate(zip(M_,S_)): y=sin(t*9+i*2.1);c.pose(la=(1.0+.3*y,-.1),ra=(1.0+.3*y,-.1),le=.6,re=.6,lean=.22+.13*y,head=(-.05,0,0),brow=-.2);c.live(t+i);z=c.root.rotation_euler.z;l=c.root.location;s.location=(l.x+.45*sin(z),l.y-.45*cos(z),0.10+.12*y);s.rotation_euler=(.5+.25*y,0,z)
        for i,(o,x,y,v,f) in enumerate(P): g=(t*1.5+f)%1;c=M_[i%3].root.location;o.location=(c.x+x*1.0*g,c.y-.3-.5*g,-.3+7.*g*(1-g)*v);o.scale=(.04+.06*v,)*3
        camh(mix((.9,-3.2,2.5),(-.2,-2.8,2.0),ease(p)),(0,1.1,.55),24,t,.015)
    return u
def i_found():
    pit();c=soldier((0,.5,-.42),0,'open',1);o=soldier((-1.15,1.6,-.42),.5,'flat',0);e,L,S_,A_=switch(.40,True);light((0,-2.4,1.4),(0,.5,.4),85,.2,WARM)
    def u(p,t): a=ease((t-.75)/.25);c.pose(la=(2.55*a+.5*(1-a),.30),ra=(2.55*a+.5*(1-a),.30),le=.25,re=.25,lean=.25*(1-a),head=(-.12*a,0,.06*sin(t*12)),browz=.05*a,brow=.3);c.talk(t) if t>.7 else c.mouth('flat');c.live(t);c.wide(1.+.18*a);o.pose(head=(0,0,.4));o.live(t);e.location=mix((0,-.05,.05),(0,.25,2.02),a);e.rotation_euler=(0,0,.25*sin(t*3));camh(mix((.4,-3.1,1.5),(.1,-2.7,1.5),ease(p)),(0,.5,1.28),24,t,.02)
    return u
def lieut(loc,mood='grin'):
    c=soldier(loc,0,mood,2);box((0,-.262,.92),(.16,.02,.05),G(),c.body,bev=.004);return c
def j_great():
    pit();c=lieut((0,-.2,.0));light((-1.4,-2.4,2.6),(0,-.2,1.6),110,.2,WARM);light((1.4,-2.2,1.8),(0,-.2,1.6),50,.2,COOL)
    def u(p,t): k=ease((t-.28)/.12);c.mouth('grin' if t<.26 else 'flat' if t<.5 else 'sad');h=1-k;c.pose(la=(.3+1.2*h,.15),ra=(.3+1.9*h,.15),le=.3+1.2*h,re=.3+.9*h,head=(0,0,.0),brow=.35*k,browz=.06,look=(0,-.3*k));c.idle(1.);c.wide(1.+.25*k);camh(mix((.15,-2.6,1.6),(0,-1.9,1.62),ease(p)),(0,-.25,1.58),28,t,.008)
    return u
def j_arm():
    e,L,S_,A_=swset(True);light((-1.3,-1.9,2.7),(0,.1,1.5),50,.12,WARM);K=light((0,-1.6,.6),(0,.1,1.2),50,.12,(1,.10,.05));emis(S_,.05);ecol(S_,(.05,.12,.07))
    def u(p,t): on=t>.38;q=1 if on and sin(t*20)>-.4 else .15;emis(A_,6*q);K.data.energy=90*q;camh(mix((.35,-2.7,1.6),(0,-1.65,1.12),ease(t/.5)),mix((0,.1,1.5),(0,.1,1.08),ease(t/.5)),27,t,.008+.03*math.exp(-abs(t-.38)*7)*(t>.38))
    return u
def j_noboom():
    pit();A=[soldier((-.80,-.3,0),.18,'sad',1),lieut((0,-.5,0),'sad'),soldier((.80,-.3,0),-.18,'sad',0)];light((-1.6,-3.2,2.8),(0,-.4,1.5),150,.3,WARM);light((1.8,-2.8,1.8),(0,-.4,1.4),70,.3,COOL)
    def u(p,t):
        for i,c in enumerate(A): j=.012*sin(t*41+i)*(t<.75);op=ease((t-(.80,.62,.98)[i])/.12);c.pose(la=(2.35-1.9*ease((t-1.05)/.3),-.28),ra=(2.35-1.9*ease((t-1.05)/.3),-.28),le=1.3,re=1.3,lid=1-op,head=(.10-.1*op+j,0,(.3,0,-.3)[i]*op),look=((.8,0,-.8)[i]*op,0),brow=.3,browz=.05*op);c.idle(1.);c.mouth('sad' if t<1.05 else 'grin' if i==1 else 'flat')
        camh(mix((0,-3.9,1.55),(0,-3.35,1.5),ease(p)),(0,-.4,1.40),25,t,.006)
    return u
# ================================================================ HOW CLOSE
def k_argue():
    W_((.03,.035,.05),.5);floor((.10,.06,.035),.3);box((0,2.2,2.25),(3.6,.10,2.5),mat('bbd',(.02,.07,.05),.8,noise=4),None,bev=.02);[box((0,2.16,z),(3.7,.12,.08),WOOD()) for z in(1.0,3.5)];ch=mat('chk',(.85,.87,.82),.9,emit=.25);text('HOW CLOSE?',(0,2.12,3.15),.36,ch,ext=.003);[text(s,(x,2.12,2.62),.26,ch,ext=.003) for s,x in(('VERY!',-.85),('NOT SO!',.85))];A=person('dealer',(-.68,.6,0),.95,'open');B=person('staff',(.68,.6,0),-.95,'open',seed=0);light((-1.4,-2.4,2.9),(0,.6,1.4),150,.3,WARM);light((1.7,-1.8,2.2),(0,.6,1.4),70,.3,COOL)
    def u(p,t):
        for c,s in((A,1),(B,-1)): k=.5+.5*s*sin(t*4.4);c.pose(ra=(.4+1.2*k,.1) if s>0 else (.3,.2),la=(.4+1.2*k,.1) if s<0 else (.3,.2),le=.7,re=.7,lean=.05+.12*k,head=(0,0,.10*sin(t*9)),brow=-.45);c.live(t+s);c.talk(t+s) if k>.4 else c.mouth('flat')
        camh(mix((.4,-3.3,1.6),(-.2,-2.9,1.55),ease(p)),(0,.8,1.75),24,t,.012)
    return u
def k_memo():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,4,.1),WOOD());e=emp((0,0,.02),None,(0,0,.06));box((0,0,0),(1.5,2.0,.015),PAP(),e,bev=0);t_=lambda s,y,z,m=None:text(s,(0,y,.012),z,m or BLK(),e,(0,0,0),.002);t_('REPORT, 1969',.72,.15);[box((-.05+.04*(i%3),.42-.13*i,.010),(1.1-.16*(i%3),.030,.004),mat('lin',(.25,.24,.22),.9),e,bev=0) for i in range(6)];St=emp((0,-.52,.02),e,(0,0,.22));text('1 SWITCH',(0,0,0),.24,mat('stmp',(.70,.02,.015),.6),St,(0,0,0),.003);[box((x,y,0),s,mat('stmp'),St,bev=0) for x,y,s in((0,.18,(1.35,.025,.006)),(0,-.18,(1.35,.025,.006)),(-.67,0,(.025,.38,.006)),(.67,0,(.025,.38,.006)))];light((-1.4,-1.2,2.2),(0,0,0),70,.2,WARM);light((1.4,.8,1.8),(0,0,0),30,.3,COOL)
    def u(p,t): a=ease((t-.55)/.12);hid(St,t<.55);St.scale=(2.-a,)*3;camh(mix((.2,-1.5,2.3),(0,-1.1,2.35),ease(p)),(0,-.02,0),25,t,.008+.04*math.exp(-abs(t-.67)*9)*(t>.67))
    return u
def k_wall():
    """the little switch holds the glowing danger back"""
    W_((.012,.012,.02),.5);floor((.05,.05,.06),.25);e,L,S_,A_=switch(1.25);e.location=(0,.5,.98);e.rotation_euler=(0,0,.95);emis(S_,3);D=mat('dng',(1,.16,.03),.6,emit=3.2);B=[(sph((1.42+.2*(i%3),.5+.55*((i%4)-1.5),.45+.55*(i//4)),(.55,.5,.5),D,seg=20),i) for i in range(12)];K=light((1.9,-1.6,1.8),(0,.5,1.),120,.4,(1,.22,.06));C_=[farmer((-1.35,.9,0),1.1,'sad'),lieut((-.95,.15,0),'sad')];C_[1].root.rotation_euler.z=1.1;[c.root.__setattr__('scale',(.72,)*3) for c in C_];light((-2,-2.6,2.6),(-.9,.4,.9),90,.3,WARM)
    def u(p,t): [(setattr(o,'scale',(.55+.06*sin(t*7+i),.5+.05*sin(t*6+i*2),.5+.06*sin(t*8+i*3)))) for o,i in B];emis(D,3.+.8*sin(t*11));q=.03*sin(t*37);e.rotation_euler=(0,q,.95);[(c.pose(la=(1.3,.1),ra=(1.3,.1),le=.3,re=.3,head=(0,0,.05*sin(t*8)),brow=.4,browz=.05,lean=-.06),c.live(t+i),c.wide(1.2)) for i,c in enumerate(C_)];camh(mix((-.35,-4.0,1.5),(.05,-3.6,1.25),ease(p)),(.10,.5,.98),25,t,.015)
    return u
# ================================================================ STILL DOWN THERE
def l_hole():
    """cross-section: from the field straight down to the missing piece"""
    W_((.10,.16,.30),1.,(.30,.30,.38));g=mat('grs',(.07,.15,.04),.95,noise=9);box((0,1.6,-.06),(9,3,.16),g);cl=[(.17,.095,.045),(.13,.072,.036),(.095,.055,.034),(.07,.046,.036),(.05,.038,.036),(.042,.034,.034),(.036,.03,.032)]
    for i,c in enumerate(cl): box((0,1.6,-1.0-1.8*i),(9,3,1.82),mat('lay%d'%i,c,.95,noise=4),None,bev=0)
    r=random.Random(2);[sph((r.uniform(-2.6,2.6),.1,r.uniform(-8.6,-.6)),(r.uniform(.08,.22),.08,r.uniform(.06,.16)),mat('stn',(.22,.20,.18),.9),seg=14) for _ in range(40)];lathe([(.35,-.36),(.42,-.2),(.42,.2),(.30,.34)],BOMB(),None,30,loc=(.1,.0,-7.6)).rotation_euler=(.5,.7,0);Q=text('?',(.1,-.35,-6.6),1.0,YEL(2.2),ext=.05);K=light((0,-2.2,-7),(0,0,-7.5),30,.3,WARM);SL=light((-1,-3.,1.8),(0,0,-.4),160,.5,(1,.93,.8));f=farmer((-.6,.7,.02),.2,'smirk');light((0,-3.4,-3.6),(0,0,-3.8),70,.6,COOL)
    def u(p,t): q=ease((t-.75)/1.45);f.pose(head=(0,0,.2));f.live(t);z=mix(.75,-7.2,q);Q.scale=(max(.001,ease((t-2.15)*6)),)*3;Q.rotation_euler=(pi/2,0,.3*sin(t*3));camh((0,-4.6,z+.15),(0,0,z),27,t,.012)
    return u
def day():
    W_((.42,.58,.80),1.,(.85,.90,.95));clouds(30,9,5,(.95,.95,.97));farm(sky_=False);light((3,-4,6),(0,0,1),420,.3,(1,.93,.80));light((-3,-3,2.5),(0,0,1),90,.4,COOL)
def l_farm():
    day();gm=mat('leaf',(.10,.34,.05),.7);PL=[]
    for i,(x,y) in enumerate(((-1.2,.3),(-.45,.0),(.5,.0),(1.25,.35),(-1.6,1.5),(1.7,1.6),(.0,-.5))): e=emp((x,y,0));[sph((.13*cos(a),.13*sin(a),.22),(.055,.16,.20),gm,e,rot=(.5,0,a-pi/2),seg=14) for a in [j*1.05 for j in range(6)]];sph((0,0,.38),(.12,.12,.13),mat('flw%d'%(i%2),[(.90,.25,.10),(.95,.75,.10)][i%2],.5),e);PL.append(e)
    c=farmer((0,1.1,0),0,'grin');W,H,E=cow((1.35,2.2,0),-.5);can=emp((0,-.05,-.42),c.elb[1]);cyl((0,0,0),.13,.24,mat('wcan',(.05,.20,.42),.4,.3),can);tube([(0,-.12,-.05),(0,-.28,.05),(0,-.36,.13)],.025,mat('wcan'),can);WT=puff(16,.022,mat('wtr',(.45,.72,1),.1,emit=.3),9)
    def u(p,t):
        for i,e in enumerate(PL): k=ease((t-.15-.13*i)/.25);e.scale=(k*(1+.12*sin(max(0,t-.4-.13*i)*14)*math.exp(-max(0,t-.4-.13*i)*5)) or .001,)*3
        c.pose(ra=(1.05,.0),la=(.3,.25),re=.35,head=(.10,.08*sin(t*3),0),browz=.03);c.live(t);lib.bpy.context.view_layer.update();o=can.matrix_world@Vector((0,-.38,.13))
        for s,x,y,v,f in WT: q=(t*2+f)%1;s.location=o+Vector((x*.12*q,-.35*q,-1.0*q*q));s.scale=(.02,)*3
        H.rotation_euler=(.1*sin(t*2.),0,.15*sin(t*3));camh(mix((.6,-3.8,1.1),(-.1,-3.3,1.3),ease(p)),(0,.7,1.12),24,t,.015)
    return u
def l_dig():
    day();c=farmer((-.15,.6,0),0,'flat');s=shovel();w=mat('woodp',(.35,.17,.06),.7,noise=6);cyl((.95,.9,.75),.045,1.5,w);box((.95,.84,1.55),(1.02,.06,.68),mat('ywl',(.95,.72,.05),.5),None,bev=.02);text('NO',(.95,.79,1.70),.27,BLK(),ext=.004);text('DIGGING',(.95,.79,1.42),.185,BLK(),ext=.004);A=[soldier((-1.55,1.7,0),.5,'flat',1)]
    def u(p,t): q=ease((t-.36)/.12);c.pose(la=(1.3-.3*q,-.12),ra=(1.3-.3*q,-.12),le=.7,re=.7,lean=.18*(1-q),head=(0,0,-.75*q*(t<.95)),look=(-.8*q*(t<.95),0),brow=.3*q,browz=.05*q);c.idle(1.);c.wide(1+.2*q);c.mouth('sad' if q>.5 else 'smirk');s.location=(-.15,.10,.70-.1*(1-q));s.rotation_euler=(.25,0,0);A[0].pose(ra=(2.0,.2),re=1.6,la=(.2,.2),head=(0,0,.0),brow=-.5);A[0].live(t);camh(mix((.45,-3.1,1.4),(.15,-2.7,1.45),ease(p)),(.12,.7,1.38),25,t,.012)
    return u
# ================================================================ YOU TELL ME
def m_eng():
    W_((.03,.035,.05),.5);floor((.05,.06,.07),.25);box((0,2.2,2),(8,.1,6),mat('lab',(.10,.16,.20),.8));c=person('staff',(-.30,.5,0),.1,'grin',seed=0);e,L,S_,A_=switch(.62);e.location=(.62,.15,1.30);emis(S_,3);light((-1.3,-2.2,2.7),(0,.4,1.4),130,.2,WARM);light((1.6,-1.8,1.8),(.3,.3,1.3),60,.2,COOL)
    def u(p,t): c.pose(la=(1.45,-.05),ra=(.3,.2),le=.3,re=.3,head=(0,.06,-.2),browz=.04);c.live(t);e.rotation_euler=(0,0,-.2+.25*sin(t*3));camh(mix((.3,-3.0,1.4),(.15,-2.6,1.45),ease(p)),(.12,.4,1.42),26,t,.01)
    return u
def m_luck():
    day();e=emp((0,0,1.45));m=mat('clv',(.06,.42,.08),.45)
    for i in range(4): a=pi/4+i*pi/2;[sph((.47*cos(a+d*.30),0,.47*sin(a+d*.30)),(.205,.07,.205),m,e) for d in(-1,1)];sph((.22*cos(a),0,.22*sin(a)),(.20,.06,.20),m,e)
    tube([(0,.02,0),(.05,.02,-.6),(.22,.02,-1.05)],.045,m,e);light((-1.5,-2.5,2.5),(0,0,1.4),80,.2,WARM)
    def u(p,t): e.scale=(ease(t*6)*(1+.12*sin(t*16)*math.exp(-t*4)) or .001,)*3;e.rotation_euler=(0,.25*sin(t*4),.4*sin(t*2.6));camh(mix((.3,-3.6,1.3),(0,-3.1,1.4),ease(p)),(0,0,1.42),27,t,.01)
    return u
def n_end():
    """everyone looks at the viewer; the bomb still hangs behind them"""
    e,b=treebomb();A=adam((0,-.35,0),0,'flat',True);A.eyes=0;B=farmer((-.92,.10,0),.15,'flat');W,H,E=cow((1.15,.25,0),-.25,.9);light((-2.6,-3.4,3.4),(0,0,1.4),260,.3,MOON);light((2,-2.8,2.2),(0,0,1.4),120,.25,WARM);bun=bundle(A.body,(0,-.36,.84))
    def u(p,t):
        e.rotation_euler=(0,.05*sin(t*1.7),0);sp=.02<t<.68 or .73<t<1.14 or 1.20<t<1.62;A.pose(la=(1.0,-.12),ra=(1.0,-.12),le=.9,re=.9,head=(0,.10*ease((t-1.1)*4),0),browz=.05*ease((t-.4)*4),brow=.25);A.live(t);A.talk(t*1.1) if sp else A.mouth('smirk');s=ease((t-1.62)/.2);B.pose(la=(.4+.3*s,.2+.5*s),ra=(.4+.3*s,.2+.5*s),le=1.+.7*s,re=1.+.7*s,head=(0,.10*s,-.1),browz=.05*s,brow=.3);B.live(t);H.rotation_euler=(.1*sin(t*2),.12*sin(t*1.6),.25);[setattr(g,'scale',(1.,1.,.12 if 2.1<t<2.2 else 1.)) for g in E];camh(mix((0,-3.9,1.4),(0,-3.4,1.5),ease(p)),(0,0,1.45),25,t,.01)
    return u
CUTS=[(0,a_drop,'cut'),(2.36,a_usa,'zoom'),(3.44,a_oops,'cut'),(4.70,b_sky,'flash'),(8.12,b_circle,'cut'),(10.18,b_crew,'cut'),(11.18,b_bay,'whip'),(12.95,b_size,'cut'),(16.82,c_leak,'whip'),(18.88,c_gauge,'zoom'),(20.24,c_turn,'cut'),(21.34,c_break,'whip'),(24.05,d_out,'cut'),(25.66,d_three,'black'),
(27.05,e_seat,'cut'),(29.34,e_hatch,'whip'),(31.24,e_float,'cut'),(32.34,f_gate,'flash'),(35.20,f_guard,'cut'),(38.0,f_bruh,'cut'),(38.90,g_two,'whip'),(40.72,g_chute,'cut'),(43.22,g_tree,'cut'),(44.62,h_steps,'zoom'),(49.70,h_guess,'cut'),(52.0,h_switch,'cut'),(54.88,h_armor,'whip'),
(56.48,i_drop,'whip'),(58.14,i_hit,'cut'),(61.52,i_dig,'flash'),(63.30,i_found,'cut'),(65.50,j_great,'zoom'),(66.42,j_arm,'cut'),(67.92,j_noboom,'cut'),(69.50,k_argue,'whip'),(72.05,k_memo,'cut'),(73.48,k_wall,'zoom'),(76.02,l_hole,'flash'),(79.24,l_farm,'flash'),(82.02,l_dig,'cut'),(83.40,m_eng,'whip'),(84.50,m_luck,'cut'),(85.68,n_end,'cut')]
END=88.8
