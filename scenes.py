import math
"""v2: cinematic shot list. Sets come from shots.py, this file relights, re-stages and re-frames them."""
from lib import *
from shots import *
import shots as V
W_=lambda c,s=1:world(c,s)
def wetfloor(c=(.03,.03,.045),r=.16): box((0,0,-.05),(40,40,.1),mat('wf',c,r))
def key_rim(k=300,r=350,kp=(-2.6,-3,3.6),t=(0,0,1.4),kc=(1,.72,.42),rc=(.2,.45,1),ks=.5):
    a=light(kp,t,k,ks,kc); b=light((2.8,2.2,3.2),t,r,.8,rc); return a,b
def flick(t,s=0): return .75+.25*sin(t*37+s)*sin(t*23+s*2)
def hidech(e,v):
    for o in e.children_recursive: o.hide_render=v
# ---- hook
def h_sandwich():
    W_((.03,.035,.06),.5); wetfloor(); box((0,5,2),(16,.1,12),mat('bk',(.02,.025,.045),.8)); cyl((0,0,.4),.95,.8,mat('ped',(.10,.10,.12),.25),v=64,bev=.05); tor((0,0,.8),.95,.025,G())
    e=emp((0,0,1.14)); sandwich(e); e.scale=(.95,)*3; pile((0,.2,0),2.5,.55,150,3,(.07,.15)); L=light((0,-.5,5),(0,0,1),1300,.15,(1,.86,.6),'SPOT',.5); b=beam((0,-.2,5.2),(0,-.1,.6),1.05,k=.55); light((3,2,2.5),(0,0,1.1),260,.8,(.2,.45,1)); light((-3,-2.5,1.6),(0,0,1.1),150,.5,(1,.55,.35)); light((2.6,-2.6,1.9),(.5,0,1.15),130,.5,(1,.8,.6))
    def u(p,t):
        on=1 if t>.12 else 0; k=on*(1 if t>.35 else flick(t*3)); L.data.energy=1300*k; bset(b,k); e.rotation_euler=(.1,0,-.75+t*.33); q=ease(t/2.9)
        camh(mix((.6,-2.3,1.5),(-.1,-4.7,1.75),q),mix((.2,0,1.2),(0,0,1.18),q),mix(46,36,q),t,.012,2.0,focus=(0,-.35,1.2))
    return u
def h_diamond():
    W_((.03,.035,.06),.5); wetfloor(); box((0,5,2),(16,.1,12),mat('bk',(.02,.025,.045),.8)); cyl((0,0,.4),.7,.8,mat('ped',(.10,.10,.12),.25),v=64,bev=.05); tor((0,0,.8),.7,.025,G()); d=dia((0,0,1.55),.62)
    L=light((0,-.8,5),(0,0,1.3),1100,.15,(.8,.92,1),'SPOT',.45); b=beam((0,-.2,5.2),(0,-.1,.6),.95,(.7,.88,1),.5); light((3,2,2.5),(0,0,1.4),300,.8,(.35,.3,1)); f=light((-2,-3,2),(0,0,1.5),160,.4,(1,.7,.4)); q_=text('?',(0,-.05,1.5),1.2,mat('gq2',(1,.45,.02),.25,emit=1.2),ext=.07)
    def u(p,t):
        T=t-1.45; k=1 if T<-.25 else (flick(t*4)*.6 if T<0 else (.0 if T<.14 else .8)); L.data.energy=1100*k; bset(b,k); f.data.energy=160*k; d.hide_render=T>.05; q_.hide_render=T<.14; d.rotation_euler=(.12,0,t*1.6); q_.rotation_euler=(pi/2,0,.3*sin(t*3))
        camh((.0,-4.9+1.3*ease(p),1.55),(0,0,1.45),38,t,.012)
    return u
# ---- city / intro
def c_city():
    f=s_city(); dim(.42,.55); light((0,-3.5,.8),(0,1,1.5),60,1,(1,.6,.3)); beam((0,.9,3.4),(0,.9,8),1.0,(.5,.8,1),.4,.12)
    def u(p,t): f(p,t); q=ease(p); camh(mix((-2.6,-5.2,.28),(0,-10.2,2.3),q),mix((-.2,1,1.9),(0,1,2.7),q),mix(24,34,q),t,.02)
    return u
def _office(mood):
    f=s_office(); dim(.22,.16); lm=light((-.2,-1.0,2.6),(0,.2,1.4),55,.25,(1,.62,.28)); r=light((1.7,2.4,2.6),(0,.3,1.5),150,.5,(.25,.45,1)); return f,lm,r
def o_wide():
    f,l,r=_office(0)
    def u(p,t): f(p,t+.3); camh(mix((-1.7,-4.6,1.15),(-.55,-3.0,1.5),ease(p)),(-.05,0,1.42),34,t,.012,2.2,focus=(0,.2,1.6))
    return u
def o_face():
    W_((.06,.05,.06),.5); room((.10,.06,.045),(.08,.04,.03)); c=Char((0,0,0),0,'leo','grin'); a=light((-1.8,-2.6,2.3),(0,0,1.6),150,.4,(1,.66,.35)); b=light((1.9,-.6,1.5),(0,0,1.6),0,.3,(1,.05,.03)); rr=light((1.6,1.6,2.6),(0,0,1.6),110,.5,(.2,.4,1))
    for x in(-1.7,1.5): sph((x,2.6,2.0),.16,mat('bok',(1,.6,.25),.5,emit=1.6))
    def u(p,t):
        T=t-.85; q=ease(T*5); c.mouth('grin' if T<.05 else 'smirk'); a.data.energy=150*(1-.88*q); b.data.energy=95*q
        c.pose(lid=.12+.42*q,brow=-.05-.3*q,head=(.04+.12*q,0,.18-.18*q),look=(-.2+.2*q,.15*q)); c.idle(t); c.ph=1; camh((.1,mix(-2.3,-1.35,ease(t/2)),mix(1.62,1.56,q)),(0,0,1.62),42,t,.008,1.6,roll=.07*q,focus=(0,-.3,1.6))
    return u
def p_board():
    f=s_plan(); dim(.18,.12); light((.2,.9,4.2),(0,2.8,1.9),230,.2,(1,.72,.4),'SPOT',.95); beam((.2,1.3,4.6),(-.1,2.6,1.3),1.2,k=.3); light((-3,.5,2),(.5,.7,1.4),70,.5,(.2,.4,1))
    def u(p,t): f(p,t); camh(mix((1.5,-1.5,2.05),(-.1,-1.2,1.75),ease(p)),(.0,2.6,1.95),30,t,.012,3.0,focus=(0,2.7,2))
    return u
def p_face():
    W_((.04,.045,.07),.5); room((.05,.06,.10),(.08,.05,.04)); c=Char((0,0,0),0,'leo','flat'); light((-.9,-1.6,2.9),(0,0,1.6),75,.25,(1,.62,.3)); light((1.7,1.4,2.4),(0,0,1.6),130,.5,(.2,.42,1)); rd=mat('red',(1,.03,.02),.5,emit=1.0)
    for a,b in(((-.9,-1.0,1.25),(.9,-.95,1.95)),((-.9,-1.05,2.05),(.9,-1.0,1.4)),((-.9,-1.0,1.55),(.9,-1.0,1.2))): tube([a,b],.004,rd)
    cl=emp((1.0,2.9,2.6)); cyl((0,0,0),.42,.06,mat('white',(.9,.9,.9),.5),cl,(pi/2,0,0)); tor((0,-.03,0),.42,.035,G(),cl,(pi/2,0,0)); ha=emp((0,-.06,0),cl); cap((0,0,0),(0,0,.3),.015,mat('pup',(.004,)*3,.05),ha); hb=emp((0,-.06,0),cl); cap((0,0,0),(0,0,.2),.02,mat('pup'),hb)
    def u(p,t):
        # story beats: watches / learns / waits
        s=0 if t<1.72 else(1 if t<2.4 else(2 if t<3.05 else 3)); ha.rotation_euler.y=t*9; hb.rotation_euler.y=t*.8
        lk=[(-.8+.9*ease(t),.2),(.8,.1),(-.6,-.5),(0,.05)][s]; c.mouth(['flat','flat','flat','smirk'][s]); c.pose(lid=[.1,.18,.3,.5][s],brow=[0,-.12,-.2,-.3][s],look=lk,head=(.05,0,lk[0]*.25)); c.idle(t); c.ph=1
        d=[-3.1+.25*t,-2.35,-1.8,-1.35][s]; camh((.45-.15*s,d,1.6),(0,0,1.62),38,t,.01,1.8,focus=(0,-.3,1.6))
    return u
# ---- target
def d_down():
    f=s_down(); dim(.4,.65)
    def u(p,t): f(p,min(3.2,.45+t*1.15)); S_=lib.S.camera; S_.location.x+=.35*sin(t*.9); S_.location.z+=0
    return u
def d_door():
    W_((.04,.05,.09),.5); vaultwall(2.6); e=emp((0,2.45,1.35)); w=vaultdoor(e); wetfloor((.03,.035,.05),.1); L=light((0,.2,5.2),(0,2.3,1.2),420,.2,(.75,.88,1),'SPOT',.8); beam((0,.5,5.6),(0,1.9,.3),1.3,(.6,.8,1),.4); light((-3,-1,1),(0,2.4,1.3),90,.5,(1,.5,.2)); light((2.8,-.5,3),(0,2.4,1.3),110,.4,(.2,.4,1))
    def u(p,t): w.rotation_euler.y=.3*t; camh(mix((-1.5,-1.4,.22),(-.35,-.35,.55),ease(p)),(0,2.4,1.5),mix(24,27,p),t,.01)
    return u
def l_laser():
    f=s_laser(); dim(.3,.32)
    def u(p,t): f(p,t+.35); camh(mix((1.5,-3.6,.5),(-.6,-2.6,1.6),ease(p)),(0,2,1.5),27,t,.014)
    return u
def l_cam():
    W_((.03,.04,.07),.5); box((0,3,2),(12,.1,8),mat('conc',(.22,.25,.31),.75,noise=4)); cm=emp((0,0,1.6)); wh=mat('camw',(.62,.64,.68),.3); bk=mat('pup',(.004,)*3,.05); box((0,.2,0),(.62,1.1,.5),wh,cm,bev=.06); cyl((0,-.45,0),.2,.3,bk,cm,(pi/2,0,0),bev=.02); tor((0,-.6,0),.2,.022,STEEL(),cm,(pi/2,0,0)); sph((0,-.52,0),(.165,.09,.165),mat('lens',(.03,.05,.16),.02,.4),cm); tor((0,-.585,0),.1,.006,mat('lensr',(.3,.2,.9),.1,emit=.6),cm,(pi/2,0,0)); led=mat('laser',(1,.0,.01),.5,emit=3.2); sph((.2,-.36,.17),.035,led,cm); cyl((0,.5,1.4),.06,2.4,DST(),cm)
    light((-2,-2.5,3),(0,0,1.6),160,.4,(.7,.85,1)); rl=light((1.4,-1.8,1.3),(0,0,1.6),60,.3,(1,.05,.03)); light((2,1.8,3),(0,0,1.6),160,.6,(.2,.4,1))
    def u(p,t): k=.5+.5*sin(t*9); emis(led,.6+4*k); rl.data.energy=20+70*k; q=ease((t-.15)/1.1); cm.rotation_euler=(.12*(1-q),0,mix(1.25,.0,q)); camh((.12,mix(-3.3,-2.0,ease(p)),1.5),(0,0,1.6),40,t,.008,2.5,focus=(0,-.6,1.6))
    return u
def l_alarm():
    W_((.05,.01,.012),.5); vaultwall(2.6); e=emp((0,2.45,1.35)); vaultdoor(e); wetfloor((.03,.02,.025),.1); a=light((-2.2,0,3.4),(0,2.4,1.3),260,.3,(1,.03,.02)); b=light((2.2,0,3.4),(0,2.4,1.3),260,.3,(1,.03,.02)); sp=emp((0,2.0,3.35)); sph((0,0,0),.2,mat('al',(1,.05,.03),.4,emit=3),sp); b1=beam((0,1.9,3.35),(3,1,3),.7,(1,.05,.03),1.0); b2=beam((0,1.9,3.35),(-3,1,3),.7,(1,.05,.03),1.0)
    def u(p,t):
        k=.5+.5*sin(t*8); a.data.energy=40+300*k; b.data.energy=40+300*(1-k)
        for o,s in((b1,0),(b2,pi)): an=t*5+s; aim(o,(3*cos(an),1.9+3*sin(an),3.2))
        q=ease(p); camh((.0,mix(-1.2,-4.8,q),1.0),(0,2.2,1.7),mix(17,42,q),t,.03,roll=.05*sin(t*5))   # dolly zoom
    return u
# ---- replica / plan
def r_replica():
    f=s_replica(); dim(.2,.14); light((0,-.4,4.8),(0,.3,1),420,.2,(1,.75,.45),'SPOT',.9); beam((0,-.1,5.2),(0,.2,0),1.7,k=.28); light((3,1,2.5),(0,0,1.2),90,.5,(.2,.42,1))
    def u(p,t): f(p,t); camh(mix((2.3,-3.4,3.0),(.4,-3.5,1.5),ease(p)),(0,.4,1.45),31,t,.014)
    return u
def r_watch():
    W_((.04,.045,.07),.5); box((0,3,2),(12,.1,8),mat('ply',(.62,.38,.17),.8,noise=2)); wa=emp((.27,-.55,1.36)); wa.scale=(.82,)*3; cyl((0,0,0),.34,.1,G(),wa,(pi/2,0,0),64,bev=.02); cyl((0,-.05,0),.29,.02,mat('white',(.9,.9,.9),.5),wa,(pi/2,0,0),64); cyl((0,0,.39),.05,.1,G(),wa)
    for i in range(12): a=i*pi/6; box((.24*sin(a),-.065,.24*cos(a)),(.014,.01,.05),mat('pup',(.004,)*3,.05),wa,bev=0,rot=(0,a,0))
    ha=emp((0,-.075,0),wa); cap((0,0,-.05),(0,0,.23),.009,mat('red',(1,.03,.02),.5,emit=1),ha); c=Char((-.42,.25,0),.35,'leo','flat'); light((-1.8,-2.8,3),(0,0,1.5),190,.3,(1,.7,.38)); light((2,1.5,2.6),(0,0,1.5),180,.5,(.2,.42,1))
    def u(p,t): ha.rotation_euler.y=.9*int(t*6)/1.0*.35; c.pose(lid=.22,brow=-.25,look=(.5,-.6),head=(.1,0,.0)); c.idle(t); camh((.25,-2.7+.5*p,1.5),(-.05,-.2,1.52),40,t,.008,1.8,focus=(.1,-.6,1.42))
    return u
def sensor(p,k=1):
    e=emp((0,0,0),p); e.scale=(k,)*3; box((0,.1,0),(1.1,.5,.8),mat('camw',(.62,.64,.68),.3),e,bev=.09); dm=mat('sdome',(1,.02,.01),.08,emit=.4); sph((0,-.18,-.02),(.29,.2,.29),dm,e); tor((0,-.15,-.02),.3,.03,DST(),e,(pi/2,0,0)); led=mat('sled',(1,.02,.01),.4,emit=3); sph((.42,-.17,.27),.04,led,e); cyl((0,.1,2.4),.06,4,DST(),e); return dm,led
def x_sensor():
    W_((.03,.035,.06),.5); room((.05,.06,.10),(.04,.04,.05)); boxes(2.7,16,16); e=emp((0,0,2.3)); dm,led=sensor(e); text('HEAT SENSOR',(0,-.18,.62),.17,mat('neon3',(1,.04,.02),.3,emit=1.4),e,ext=.008); rl=light((0,-.9,2.0),(0,0,2.3),30,.2,(1,.03,.02),'POINT'); light((-2,-2.5,3.5),(0,0,2.3),110,.3,(.6,.8,1)); light((2,1.5,3.5),(0,0,2.3),150,.4,(.2,.4,1))
    sw=beam((0,-.35,2.28),(0,-3.5,0),1.1,(1,.04,.02),.7)
    def u(p,t): k=.5+.5*sin(t*7.5); emis(dm,.2+1.6*k); rl.data.energy=12+45*k; aim(sw,(2*sin(t*1.7),-3.2,0)); camh(mix((.9,-4.2,.7),(.12,-1.9,1.85),ease(p)),(0,0,2.38),34,t,.01)
    return u
def w_walk():
    f=s_walkin(); dim(.22,.2); L=light((.3,-1.5,4.8),(.35,.6,1),420,.2,(1,.8,.55),'SPOT',.8); light((3,2,2.5),(.4,.8,1.3),120,.5,(.2,.42,1)); light((-1.8,-2.5,2),(.35,.2,1.4),50,.4,(1,.7,.45))
    def u(p,t): f(p,t); y=1.9-t*.75; camh((-.55+.25*p,y-2.3,1.12),(.45,y,1.42),30,t,.02)
    return u
def _spray():
    f=s_spray(); dim(.25,.2); light((-1.6,-2.6,3.2),(-.4,-.3,1.7),130,.3,(1,.72,.42)); light((2.4,1.2,3),(0,-.3,1.8),190,.5,(.2,.42,1)); light((-.2,.9,2.9),(.4,-.5,2.2),70,.3,(.8,.9,1)); return f
def w_spray():
    f=_spray()
    def u(p,t): f(p,min(t,2.4)); c=ease(p); camh(mix((1.3,-3.5,1.3),(.7,-2.9,1.8),c),mix((.02,-.4,1.8),(.16,-.4,2.02),c),33,t,.014)
    return u
def w_hold():
    W_((.03,.035,.06),.5); room((.05,.06,.10),(.04,.04,.05)); c=Char((0,0,0),0,'leo','flat'); rl=light((1.0,-1.2,2.7),(0,0,1.6),60,.2,(1,.03,.02)); light((-1.8,-2.4,2.4),(0,0,1.6),60,.3,(1,.7,.4)); light((1.6,1.6,2.6),(0,0,1.6),130,.5,(.2,.42,1))
    sw=mat('sweat',(.75,.9,1),.02,.2,.2); dr=sph((-.24,-.2,.5),(.02,.014,.03),sw,c.head)
    def u(p,t): k=.5+.5*sin(t*10); rl.data.energy=15+95*k; c.pose(lid=0,browz=.035,brow=.25,look=(.55*0+.35,.75),head=(-.16,0,.12)); c.idle(1.0); c.ph=.2; zz=.53-.2*p; dr.location=(-.27,-.325*math.sqrt(max(0,1-(.27/.35)**2-((zz-.36)/.37)**2)),zz); camh((.05,-1.75+.45*ease(p),1.5),(0,0,1.64),42,t,.01,1.8,roll=-.05,focus=(0,-.3,1.6))
    return u
# ---- the night
def crew(T,t,step=1.15,sp=.42,x0=-2.7,dx=.95):
    for i,c in enumerate(T): c.root.location.x=x0+i*dx+t*sp; c.walk(t+i*.31,step,.55,la=(1.1+.15*sin(t*7),.1),ra=(1.1-.15*sin(t*7),.1),le=1.2,re=1.2,lean=.16,look=(.6*sin(t*2.2+i),0),lid=.15)
def n_wide():
    f=s_night(); dim(.45,.4); light((-1,4.5,5),(-1,-1.6,.8),1500,.8,(.35,.55,1)); beam((-3,-.5,1.25),(-3,-.5,0),.5,(1,.6,.25),.5)
    def u(p,t): f(p,t); camh(mix((1.9,-5.0,.35),(.9,-5.6,.55),ease(p)),mix((-.5,0,1.7),(-.2,0,1.5),p),28,t,.02)
    return u
def n_feet():
    W_((.02,.03,.08),.7); stars(); city(); center(); box((0,-7,-.05),(40,16,.1),mat('road',(.03,.035,.05),.08)); T=[Char((x,y,0),-.05*x,k,m) for x,y,k,m in((0,-2.6,'leoheist','flat'),(-.75,-1.7,'king',''),(.8,-1.6,'thief',''),(.1,-.9,'thief',''))]
    light((0,3.5,5),(0,-2,.8),1000,.7,(.3,.52,1)); light((-2.6,-6,2.2),(0,-2.6,1.3),300,.4,(1,.62,.32))
    def u(p,t):
        for i,c in enumerate(T): y=c.loc[1]-t*.75; c.root.location.y=y; c.walk(t+i*.23,1.5,.5,lid=.38,brow=-.3,head=(.05,0,0),look=(0,0))
        y=-2.6-t*.75; camh((-.35+.3*p,y-2.75,mix(.18,.75,ease(p))),(0,y,mix(1.0,1.35,ease(p))),27,t,.02)
    return u
def m_plate():
    W_((.03,.035,.06),.5); vaultwall(2.6); e=emp((0,2.45,1.35)); vaultdoor(e); m1=emp((0,1.55,2.55)); m1.scale=(1.5,)*3
    box((-.14,0,0),(.25,.16,.36),mat('mr',(.85,.04,.03),.35),m1,bev=.03); box((.14,0,0),(.25,.16,.36),mat('mb',(.04,.12,.7),.35),m1,bev=.03); pt=emp((0,0,0),m1); box((0,-.13,0),(.75,.05,.2),STEEL(),pt,bev=.015); sph((-.42,-.2,-.03),(.09,.08,.1),mat('glove',(.08,.08,.09),.5),pt); sph((.42,-.2,-.03),(.09,.08,.1),mat('glove'),pt); cap((-.45,-.28,-.08),(-.8,-1.0,-.6),.075,mat('blackc',(.022,.022,.03),.7),pt); cap((.45,-.28,-.08),(.8,-1.0,-.6),.075,mat('blackc'),pt)
    led=mat('sled',(1,.02,.01),.4,emit=2.5); sph((0,-.1,.27),.035,led,m1); text('N',(-.14,-.082,.12),.12,mat('white',(.9,.9,.9),.5),m1,ext=.002); text('S',(.14,-.082,.12),.12,mat('white'),m1,ext=.002); light((-1.8,-.8,3.8),(0,1.5,2.5),130,.25,(1,.72,.42)); light((2,0,2.2),(0,1.5,2.5),100,.4,(.2,.42,1)); r=light((0,.9,3.2),(0,1.5,2.6),10,.1,(1,.05,.03),'POINT')
    def u(p,t): a=ease(t/1.25); pt.location=(.02*sin(t*21)*(1-a),-.55*(1-a),.02*sin(t*17)*(1-a)); k=.5+.5*sin(t*8); emis(led,.5+3*k); r.data.energy=3+14*k; camh(mix((.9,-1.7,2.15),(.25,-1.0,2.45),ease(p)),(0,1.5,2.52),36,t,.01,2.5,focus=(0,1.4,2.55))
    return u
def m_open():
    # from inside the vault: the door swings away and the crew stands in the light
    W_((.02,.025,.045),.5); vaultwall(0); box((0,3,-.05),(14,9,.1),mat('gl',(.05,.055,.07),.1)); box((0,-3,-.05),(14,6,.1),mat('gl')); box((0,-6,3),(14,.1,9),mat('hall',(.30,.42,.62),.8,emit=.5)); e=emp((-1.15,.05,1.35)); d=emp((1.15,0,0),e); vaultdoor(d); tor((0,.2,1.35),1.24,.17,STEEL(),rot=(pi/2,0,0))
    T=[Char((0,-1.0,0),pi,'leoheist','flat'),Char((-.75,-1.5,0),pi,'king'),Char((.75,-1.5,0),pi,'thief')]; bl=light((0,-4.5,3.2),(0,2,.6),1500,.5,(.6,.8,1)); bm=beam((0,-2.6,2.4),(0,3.5,.5),1.8,(.55,.75,1),.55,.7); light((-2.2,3.5,2.8),(0,-.3,1.3),230,.4,(1,.7,.42)); pile((1.9,2.0,0),.8,.6,50,3,(.07,.14))
    def u(p,t):
        o=ease((t-.15)/1.35); e.rotation_euler.z=-1.9*o; bset(bm,o); bl.data.energy=200+1300*o
        for i,c in enumerate(T): c.pose(la=(.15,.2),ra=(.15,.2),lid=.1); c.idle(t)
        camh(mix((.35,5.6,.9),(.1,4.3,1.1),ease(p)),(0,0,1.4),29,t,.012)
    return u
def m_hold():
    W_((.03,.035,.06),.5); room((.05,.06,.10),(.04,.04,.05)); c=Char((0,0,0),0,'leoheist','flat'); rl=light((.9,-1.4,2.6),(0,0,1.6),80,.2,(1,.03,.02)); gl=light((.9,-1.4,2.6),(0,0,1.6),0,.2,(.05,1,.25)); light((-1.8,-2.2,2.2),(0,0,1.6),38,.3,(.7,.85,1)); light((1.6,1.6,2.6),(0,0,1.6),130,.5,(.2,.42,1)); k2=Char((-.8,.9,0),.2,'king'); k2.pose(lid=0); k2.idle(1)
    def u(p,t): q=t>.72; rl.data.energy=0 if q else 80; gl.data.energy=95 if q else 0; c.mouth('smirk' if q else 'flat'); c.pose(lid=.35 if q else 0,browz=0 if q else .035,brow=-.15 if q else .25,look=(.3-.3*q,.6-.6*q),head=(-.1+.1*q,0,.08)); c.idle(1.0); c.ph=.2; camh((-.1,-1.55-.25*ease((t-.72)*2),1.55),(0,0,1.63),41,t,.008,1.8,focus=(0,-.3,1.6))
    return u
def b_dark():
    f=s_boxes(); dim(.55,.6); bb=[beam((x,.55,1.1),(x*2.2,2.3,1.5),.75,(1,.8,.5),.6) for x in(-.95,1.1)]
    def u(p,t):
        f(p,t*1.6+.3); 
        for i,o in enumerate(bb): aim(o,((-1.4,1.7)[i]+.9*sin(t*2+i*2),2.4,1.7+.7*cos(t*1.7+i)))
        camh(mix((-2.0,-3.4,.6),(.4,-3.7,1.5),ease(p)),(0,.6,1.55),29,t,.016)
    return u
def b_inside():
    # camera inside a deposit box
    W_((.02,.025,.045),.5); wl=mat('boxin',(.22,.19,.13),.35,.8); W=.62;H=.46
    for s in(-1,1): box((s*(W+.06),0,1.5),(.12,2.4,2*H+.24),wl); box((0,0,1.5+s*(H+.06)),(2*W+.24,2.4,.12),wl)
    dr=emp((-W,-1.2,1.5)); box((W,0,0),(2*W-.02,.06,2*H-.02),wl,dr,bev=.01); c=Char((0,-2.0,.0),pi,'leoheist','flat'); c.root.location.z=-.12; box((0,-6,2),(12,.1,8),mat('bk',(.02,.025,.045),.8))
    r=random.Random(3)
    for i in range(34): dia((r.uniform(-.5,.5),r.uniform(-.95,.2),1.5-H+.05+r.random()*.09),r.uniform(.05,.1),None,(r.random(),r.random(),r.random()*6))
    gw=light((0,-1.0,1.25),(0,-2,1.6),0,.3,(.35,.8,1),'POINT'); kl=light((-1.6,-4.4,3),(0,-2,1.5),120,.4,(1,.7,.4)); fl=light((.7,-1.55,2.35),(0,-.4,1.2),16,.05,(1,.85,.6),'POINT')
    def u(p,t):
        o=ease((t-.1)*2.6); dr.rotation_euler.z=-1.95*o; gw.data.energy=45*o; q=t>.62; c.mouth('open' if q else 'flat'); c.pose(lid=0 if q else .3,browz=.04 if q else 0,brow=.1,look=(.2*sin(t*4),-.5),head=(.12,0,0)); c.idle(1); c.ph=.2; camh((.0,.95-.35*ease(p),1.55),(0,-2,1.5),30,t,.006)
    return u
def g_loot():
    f=s_loot(); dim(.4,.35); light((-.3,-.6,5),(0,0,.4),650,.2,(1,.85,.6),'SPOT',.6); beam((0,-.2,5.4),(0,0,0),1.5,k=.28)
    def u(p,t): f(p,.15+t*.95); s=0 if t<.58 else(1 if t<.92 else 2); tg=[(-.9,.2,.65),(.75,.1,.4),(.0,-.6,.5)][s]; camh((tg[0]+.25-.3*p,tg[1]-2.35+.3*p,tg[2]+.35),tg,31,t,.014)
    return u
# ---- mistake
def a_dawn():
    f=s_dawn(); dim(.62,.6)
    def u(p,t): f(p,t+.4); x=-6+(t+.4)*3.8; camh((x+mix(3.6,1.7,ease(p)),-4.1,.5),(x+.1,-.3,1.0),30,t,.03)
    return u
def a_face():
    world((.20,.20,.55),.6,(1,.36,.08)); r=random.Random(6); TR=[]
    for i in range(16): e=emp((-12+i*1.6,6,0)); TR.append(e); cyl((0,0,1.6),.55,3.2,mat('pine',(.03,.13,.07),.9),e,v=9,r2=.03)
    e=emp((0,0,0)); W,C=car(e); light((-2.4,-2.6,2.4),(0,-.2,1.1),130,.4,(1,.6,.32)); light((2,2.5,2.4),(0,0,1.2),200,.6,(1,.42,.15)); c=C[0]; c.root.rotation_euler.z=.55
    def u(p,t):
        for i,o in enumerate(TR): o.location.x=(-12+i*1.6-t*9)%25.6-12.8
        q=t>.35; c.mouth('open' if q else 'smirk'); c.pose(la=(1.3,0),ra=(1.3,0),lid=0 if q else .35,browz=.045 if q else 0,brow=.3 if q else -.1,look=(0,0)); c.idle(1); c.ph=.2; e.location.z=.008*sin(t*30); camh((.75,mix(-2.1,-1.5,ease(t*3-1)),1.2),(.12,-.25,1.17),38,t,.012)
    return u
def t_toss():
    f=s_trash(); dim(.5,.5)
    def u(p,t): f(p,.35+t*.98); camh(mix((-2.6,-3.6,.4),(-.2,-4.6,.9),ease(p)),mix((-1.6,0,1.0),(.3,-.8,1.0),ease(p)),27,t,.025)
    return u
def t_land():
    W_((.10,.12,.25),.6); box((0,2,-.05),(40,24,.1),mat('gr',(.05,.075,.04),.95,noise=1.5)); r=random.Random(9)
    for i in range(22): tree(r.uniform(-7,7),r.uniform(3,9),r.uniform(1.4,2.4),r)
    bl=mat('bag',(.015,.015,.018),.22); g=emp(); sph((0,0,0),(.42,.38,.4),bl,g); lathe([(.12,.33),(.06,.42),(.17,.56)],bl,g)
    for i in range(6): sph((.27*cos(i),.25*sin(i),-.08+.1*sin(i*3)),.2,bl,g)
    P=[box((0,0,0),(.2,.15,.008),mat('ph',(.8,.78,.7),.6),bev=0) for i in range(9)]; light((-3,-3,3),(0,0,.4),170,.4,(1,.6,.32)); light((3,3,3),(0,0,.4),420,.7,(.25,.45,1)); tl=light((5,-1,.6),(0,0,.4),160,.3,(1,.04,.02))
    def u(p,t):
        T=t-.5; q=max(0,min(1,t/.5)); g.location=mix((-1.2,.9,2.3),(0,0,.4),q) if T<0 else (0,0,.4+.32*abs(sin(T*7))*math.exp(-T*5)); g.rotation_euler=((1-q)*3,(1-q)*2,.4); sq=.28*math.exp(-max(0,T)*7)*(T>0); g.scale=(1+sq,1+sq,1-sq); tl.data.energy=200*math.exp(-t*1.3)
        for i,o in enumerate(P): a=i*.7; v=max(0,T); o.location=(cos(a)*min(1.3,v*(1.2+.2*i)),sin(a)*min(1.0,v*1.2),max(.01,.35+v*1.6-3.2*v*v)); o.rotation_euler=(v*6*(o.location.z>.02),0,a); o.hide_render=T<0
        camh((.7-.3*p,-2.9+.5*ease(p),.35),(0,0,.5),29,t,.012+.09*math.exp(-abs(T)*9)*(T>0))
    return u
def _woods():
    W_((.03,.045,.11),.6); box((0,2,-.05),(40,24,.1),mat('gr',(.05,.075,.04),.95,noise=1.5)); r=random.Random(9)
    for i in range(24): tree(r.uniform(-7,7),r.uniform(3,9),r.uniform(1.6,2.8),r)
    bl=mat('bag',(.015,.015,.018),.22); lathe([(.5,0),(.85,.15),(.9,.5),(.72,.8),(.8,.95),(.66,.93),(.6,.7),(.6,.35)],bl,loc=(0,.1,0))
    for i in range(7): a=i*.9; sph((.85*cos(a),.1+.8*sin(a),.2),.22,bl)
def f_cop():
    _woods(); c=Char((.15,1.5,0),0,'cop','flat'); fl=emp((-.35,1.0,1.25)); b=beam((-.35,1.0,1.3),(0,.1,.6),.55,(1,.92,.7),.9); s=light((-.35,.9,1.35),(0,.1,.5),420,.05,(1,.9,.65),'SPOT',.8); light((-1.8,-1.8,2.6),(0,1.4,1.5),60,.4,(.5,.65,1)); up=light((0,.1,1.0),(0,1.4,1.7),24,.2,(1,.8,.5),'POINT'); light((2.5,4,3),(0,1.4,1.4),320,.6,(.25,.45,1)); cap((-.35,1.02,1.32),(-.42,1.2,1.42),.05,DST())
    def u(p,t): q=t>.95; c.mouth('open' if q else 'flat'); c.pose(la=(1.25,.0),le=.25,ra=(.3,.3),re=.8,lid=0 if q else .25,browz=.045 if q else 0,brow=.1 if q else -.2,look=(-.1,-.8),head=(.22,0,0)); c.idle(1); c.ph=.2; s.data.energy=420*flick(t*.6); camh(mix((1.0,-2.6,1.55),(.2,-1.5,1.4),ease(p)),(0,1.1,mix(1.2,1.42,ease(p))),30,t,.014)
    return u
def f_sandwich():
    _woods(); e=emp((0,0,1)); sandwich(e); L=light((0,-1.0,5),(0,0,1.3),1000,.15,(1,.88,.6),'SPOT',.6); b=beam((0,0,5.4),(0,.05,.5),1.15,k=.55); light((-2.6,-3,2),(0,0,1.5),70,.4,(1,.45,.25)); light((2.8,-2.4,2.2),(.5,0,1.6),110,.5,(1,.8,.6)); light((3,3,3),(0,0,1.5),420,.7,(.22,.42,1))
    def u(p,t):
        q=ease((t-.25)/.85); e.location=(0,0,mix(.4,1.65,q)); e.scale=(mix(.45,.86,q),)*3; e.rotation_euler=(.16,.06*sin(t*2),-.9+t*.55); L.data.energy=300+900*q; bset(b,.3+.8*q); z=e.location.z; r=t*.28-.35; camh((2.6*sin(r)*1.4,-3.9*cos(r)+.7*ease(p),z*.55+.55),(0,0,z*.8+.25),33,t,.01)
    return u
def x_dna():
    f=s_dna(); dim(.25,.22); light((-1.1,1.4,3.9),(-1.1,2.8,2.8),60,.3,(.5,1,.7)); light((-2,-2,3.5),(-.6,-.2,1.2),110,.3,(1,.8,.55)); light((2.8,1.5,3),(.6,.3,1.6),170,.5,(.2,.45,1)); g=light((-1.1,1.6,2.6),(0,-1,1.4),0,.4,(.05,1,.25))
    def u(p,t): f(p,.75+t); g.data.energy=70*(t>.95); q=ease((t-.75)/.7); camh(mix((-1.6,-2.9,1.25),(-.75,-.6,2.35),q),mix((-.4,0,1.45),(-1.05,2.8,2.72),q),mix(30,34,q),t,.012)
    return u
def j_jail():
    f=s_jail(); dim(.2,.18); light((0,-.2,5),(0,.2,1),380,.15,(.85,.92,1),'SPOT',.55); beam((0,.1,5.4),(0,.2,0),1.0,(.8,.9,1),.45); light((-1.6,-2.6,1.6),(0,.2,1.5),55,.3,(1,.6,.35)); c=[o for o in[None]]
    def u(p,t): f(p,t); q=1-ease(t*4); camh((.3,-3.9+.8*ease(p),1.25),(0,.1,1.72),30,t,.01+.08*math.exp(-abs(t-.25)*10)*(t>.25))
    return u
# ---- final mystery
def k_lineup():
    W_((.03,.035,.055),.5); wetfloor((.05,.05,.06),.15); wl=mat('lw',(.20,.22,.26),.8); box((0,1.2,3),(9,.1,7),wl); ln=mat('lln',(.03,.03,.04),.8)
    for i in range(7): box((0,1.14,.4+i*.4),(9,.01,.018),ln,bev=0)
    A=[Char((-1.35,.5,0),.1,'jail','sad'),Char((-.45,.5,0),0,'jail','sad'),Char((.45,.5,0),0,'jail','flat')]
    for c,sc in zip(A[1:],(.93,1.06)): c.root.scale=(sc,)*3
    g=mat('ghost',(.004,.004,.006),1); gh=Char((1.35,.5,0),0,'king')
    for o in gh.root.children_recursive:
        if o.type in('MESH','CURVE'): o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(g)
    q=text('?',(1.35,-.05,1.62),.62,mat('gq2',(1,.45,.02),.25,emit=1.5),ext=.04); LL=[(light((x,-.6,4.6),(x,.5,1),900,.1,(1,.88,.7),'SPOT',.38),beam((x,.1,4.8),(x,.4,0),.5,(1,.9,.7),.4)) for x in(-1.35,-.45,.45,1.35)]; light((0,-4,2),(0,.5,1.2),70,.6,(.4,.55,1))
    def u(p,t):
        for i,c in enumerate(A): c.pose(lid=.35,brow=.2,head=(.08,0,0)); c.idle(t)
        for i,(l,b) in enumerate(LL[:3]): k=1 if t<1.0 else .3; l.data.energy=900*k; bset(b,k)
        k=0 if t<.95 else flick(t*2); LL[3][0].data.energy=500*k; bset(LL[3][1],1.2*k); q.hide_render=t<1.05; q.rotation_euler.z=.25*sin(t*3); a=ease((t-.85)/.8); camh(mix((-.35,-5.0,1.35),(1.0,-2.6,1.45),a),mix((-.2,.5,1.35),(1.3,.4,1.4),a),30,t,.012)
    return u
def k_king():
    W_((.02,.025,.05),.5); wetfloor((.03,.03,.045),.1); boxes(3.2,18,16); c=Char((0,.6,0),pi,'king'); kk=emp((.42,-1.1,1.55)); K=key(kk,2.6); light((0,3.0,3.4),(0,.5,1.3),520,.4,(.25,.48,1)); light((-1.6,-2.8,2.6),(.3,-1,1.4),60,.2,(1,.7,.35)); beam((0,1.6,4.8),(0,.7,0),1.3,(.4,.6,1),.5)
    def u(p,t): kk.rotation_euler=(0,.18*sin(t*2.6),t*2.4); c.root.rotation_euler.z=pi-1.0*ease((t-.6)/1.4); c.pose(lid=.3,head=(0,0,-.75*ease((t-.4)/1.2))); c.idle(t); camh(mix((.2,-3.7,1.35),(.05,-3.0,1.5),ease(p)),(.1,0,1.4),36,t,.01,2.0,focus=mix((.4,-1.1,1.4),(0,.4,1.6),ease((t-.7)/.7)))
    return u
def k_eyes():
    W_((.015,.02,.04),.5); room((.03,.035,.06),(.03,.03,.04)); c=Char((0,0,0),0,'king'); a=light((-1.0,-2.0,2.0),(0,0,1.62),42,.12,(1,.72,.42)); b=light((1.7,1.2,2.4),(0,0,1.6),170,.4,(.2,.45,1)); r=light((-1.7,1.2,2.4),(0,0,1.6),120,.4,(.2,.45,1))
    def u(p,t):
        q=ease((t-.75)/.25); off=t>3.05; c.pose(lid=mix(.5,.22,q),brow=-.25,look=(-.95*(1-q),.0),head=(.03,0,-.38*(1-q)+.05*sin(t))); c.idle(1); c.ph=.2
        if 1.9<t<2.02: [setattr(l.rotation_euler,'x',.62) for l in c.lids]
        k=0 if off else(flick(t*3) if t>2.8 else 1); a.data.energy=42*k; b.data.energy=170*k; r.data.energy=120*k; camh((0,mix(-2.3,-1.05,ease(t/3.0)),1.6),(0,0,1.625),44,t,.006,1.8,focus=(0,-.3,1.62))
    return u
# (start second, scene, transition into it: cut / whip / flash / black / zoom)
CUTS=[(0,h_sandwich,'cut'),(3.12,h_diamond,'zoom'),(5.62,c_city,'black'),(8.88,o_wide,'whip'),(13.2,o_face,'cut'),(15.2,p_board,'whip'),(17.85,p_face,'cut'),(21.88,d_down,'whip'),(24.45,d_door,'zoom'),
(26.42,l_laser,'cut'),(28.9,l_cam,'whip'),(31.28,l_alarm,'flash'),(33.14,r_replica,'whip'),(36.15,r_watch,'cut'),(37.16,x_sensor,'zoom'),(39.9,w_walk,'whip'),(42.32,w_spray,'cut'),(44.9,w_hold,'cut'),
(46.22,n_wide,'black'),(49.05,n_feet,'cut'),(50.42,m_plate,'zoom'),(53.0,m_open,'cut'),(54.62,m_hold,'cut'),(56.28,b_dark,'whip'),(58.1,b_inside,'cut'),(59.48,g_loot,'flash'),(61.03,a_dawn,'whip'),(63.75,a_face,'zoom'),
(64.9,t_toss,'whip'),(67.75,t_land,'cut'),(69.5,f_cop,'black'),(71.75,f_sandwich,'zoom'),(73.92,x_dna,'whip'),(76.32,j_jail,'flash'),(77.88,k_lineup,'black'),(80.4,k_king,'cut'),(82.42,k_eyes,'cut')]
END=85.75
