from lib import *
import lib
G=lambda:mat('gold',(1,.6,.15),.2,1)
STEEL=lambda:mat('steel',(.55,.58,.63),.28,.9)
DST=lambda:mat('dsteel',(.16,.18,.22),.35,.8)
def vaultdoor(p,k=1.):
    """round door, center origin, facing -Y, hinge handled by caller"""
    st,ds=STEEL(),DST()
    cyl((0,0,0),1.15,.35,st,p,(pi/2,0,0),64,bev=.04); cyl((0,-.2,0),.95,.1,ds,p,(pi/2,0,0),64,bev=.03); cyl((0,-.27,0),.5,.08,st,p,(pi/2,0,0),48,bev=.02)
    for i in range(16):
        a=i*pi/8; sph((1.05*cos(a),-.19,1.05*sin(a)),.045,G(),p,seg=16)
    for i in range(8):
        a=i*pi/4+.2; box((.73*cos(a),-.27,.73*sin(a)),(.32,.07,.09),st,p,rot=(0,-a,0))
    w=emp((0,-.42,0),p); tor((0,0,0),.36,.035,G(),w,(pi/2,0,0)); sph((0,0,0),.09,G(),w)
    for i in range(5):
        a=i*2*pi/5; cap((0,0,0),(.36*cos(a),0,.36*sin(a)),.022,G(),w); sph((.42*cos(a),0,.42*sin(a)),.05,G(),w,seg=16)
    return w
def vaultwall(y=0,z=1.35,R=1.2,w=8,h=8):
    c=mat('conc',(.22,.25,.31),.75,noise=4)
    for d in(-1,1): box((d*(R+w/2-.05),y,h/2),(w,.4,h),c)
    box((0,y,(z-R)/2),(2*R,.4,z-R),c); box((0,y,(z+R+h)/2),(2*R,.4,h-z-R),c)
    for i in range(4):
        a=pi/4+i*pi/2; box((R*1.0*cos(a)*1.19,y,z+R*sin(a)*1.19),(.62,.39,1.05),c,rot=(0,pi/4*(1 if i%2 else -1),0),bev=0)
    tor((0,y-.2,z),R+.06,.1,DST(),rot=(pi/2,0,0))
def boxes(y,nx,nz,p=None,w=.42,h=.28,z0=.15,openp=0,seed=2):
    r=random.Random(seed); m=mat('sdb',(.42,.36,.24),.3,.8); m2=mat('sdb2',(.03,.03,.04),.6); L=[]
    box((0,y+.35,z0+nz*h/2),(nx*w+.1,.6,nz*h+.1),m2,p)
    for i in range(nx):
        for j in range(nz):
            x=(i-nx/2+.5)*w; z=z0+(j+.5)*h; e=emp((x-w*.47,y,z),p); box((w*.47,0,0),(w*.94,.05,h*.9),m,e,bev=.012); cyl((w*.74,-.035,0),.03,.03,G(),e,(pi/2,0,0),16)
            if r.random()<openp: L.append((e,r.random(),x,z))
    return L
def room(c1=(.12,.16,.25),fl=(.12,.1,.1),w=8,d=8,h=8,y1=3):
    box((0,y1,h/2),(w,.1,h),mat('rw',c1,.8)); box((0,y1-d/2,-.05),(w,d,.1),mat('rf',fl,.35))
    for s in(-1,1): box((s*w/2,y1-d/2,h/2),(.1,d,h),mat('rw',c1,.8))
def cash(loc,p=None,rz=0):
    e=emp(loc,p,(0,0,rz)); box((0,0,0),(.3,.15,.09),mat('cash',(.12,.42,.16),.7),e,bev=.01); box((0,0,0),(.07,.155,.095),mat('band',(.9,.85,.6),.6),e,bev=.005); return e
def ingot(loc,p=None,rz=0):
    o=lathe([(.14,0),(.1,.09)],G(),p,4,False,.55,loc); o.rotation_euler=(0,0,rz); return o
def sandwich(p):
    br=mat('bread',(.75,.42,.15),.7,noise=9); cr=mat('crumb',(.95,.78,.5),.9); 
    def half(z,sg):
        sph((0,0,z),(1.0,.42,.23),br,p,seg=40); box((0,0,z-.1*sg),(1.45,.6,.07),cr,p,bev=.03)
    half(.0,-1); half(.50,1)
    for i in range(9):
        x=-.78+i*.19; cyl((x,-.22+.05*(i%2),.24),.24,.035,mat('sal',(.62,.07,.06),.4,noise=16),p,(.25*sin(i*2),.15,0),bev=.01)
        sph((x+.05,-.02,.31),(.2,.46,.03),mat('let',(.2,.6,.08),.5),p,rot=(.3*sin(i*3),.3*cos(i*2),i))
    box((0,0,.17),(1.6,.8,.03),mat('chz',(1,.65,.08),.4),p,rot=(0,0,.05))
    # bite (cutaway spheres in background colour are fake: use boolean)
    cut=[]
    for (y,z) in((-.32,.25),(0,.3),(.32,.25)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=10,radius=.36,location=(1.0,y,z)); o=bpy.context.object; o.parent=p; o.scale=(1,.75,1.5); o.data.materials.append(cr); cut.append(o)
    for o in list(p.children):
        if o in cut or o.type!='MESH': continue
        for c in cut:
            q=o.modifiers.new('b','BOOLEAN'); q.operation='DIFFERENCE'; q.object=c; q.material_mode='TRANSFER'
            try:q.solver='EXACT'
            except: pass
    for c in cut: c.hide_render=True; c.display_type='WIRE'
def house(x,y,w,h,col,r,lit=True,p=None):
    m=mat('h%.2f%.2f%.2f'%col,col,.8); box((x,y,h/2),(w,1,h),m,p,bev=.01); roof=mat('roof',(.10,.05,.05),.7)
    n=4
    for i in range(n): box((x,y,h+.09+i*.17),(w*(1-(i+.5)/n*.9),.96,.18),m if i<n else roof,p,bev=.01)
    k=max(2,int(w/.3)); 
    for i in range(k):
        for j in range(int(h/.45)):
            z=.35+j*.45
            on=r.random()<.55; box((x+(i-(k-1)/2)*w/k,y-.5,z),(.13,.03,.24),mat('won',(1,.5,.1),.5,emit=1.3) if on else mat('woff',(.04,.06,.1),.1),p,bev=.0)
def stars(n=70,y=14,r=random.Random(5)):
    m=mat('star',(1,.95,.8),.5,emit=6)
    for i in range(n): sph((r.uniform(-9,9),y,r.uniform(3,16)),r.uniform(.015,.04),m,seg=8)
def tree(x,y,s,r):
    cyl((x,y,.3*s),.07*s,.7*s,mat('trunk',(.13,.07,.04),.9))
    for i in range(3): cyl((x,y,(.8+i*.45)*s),(.55-.13*i)*s,.7*s,mat('pine',(.03,.13,.07),.9),v=9,r2=.03)
def city(wx=9):
    r=random.Random(4); cols=[(.45,.16,.1),(.6,.42,.25),(.32,.2,.17),(.55,.5,.42),(.25,.28,.35),(.5,.28,.12)]
    x=-wx
    while x<wx:
        w=r.uniform(.8,1.15)
        if not -1.7<x+w/2<1.7: house(x+w/2,1.2,w*.97,r.uniform(1.7,2.8),r.choice(cols),r)
        x+=w
def center():
    m=mat('cen',(.30,.33,.40),.5); box((0,1.2,1.7),(3.0,1.2,3.4),m); g=mat('cglass',(.05,.1,.18),.08,.5)
    for j in range(4):
        for i in range(5): box((-1.12+.56*i,.59,1.35+j*.5),(.42,.05,.34),mat('won',(1,.5,.1),.5,emit=1.3) if (i*3+j*2)%4==0 else g,bev=.005)
    box((0,.55,.4),(.8,.08,.8),mat('door',(.9,.6,.2),.3,emit=1.2)); box((0,.5,.92),(2.7,.25,.34),mat('sgn',(.01,.015,.03),.3)); text('DIAMOND CENTER',(0,.36,.92),.245,mat('neon',(.08,.6,1),.3,emit=1.8))

# ---------------- shots: each returns update(p,t)
def s_hook():
    world((.15,.2,.4),.5); room((.05,.08,.16),(.05,.05,.07)); boxes(2.5,14,12); pile((0,.9,0),2.2,1.15,330,1,(.09,.2)); 
    for i in range(14): ingot((-1.6+(i%7)*.5,-.35-(i//7)*.18,0),None,.3*i)
    c=Char((0,-.75,0),0,'leoheist'); d=dia((0,-1.25,1.5),.2,glass=False)
    light((-2.5,-4,4),(0,0,1),420,1.5,(1,.8,.6)); light((3,-1,3.5),(0,0,1),300,1,(.3,.6,1)); light((0,2,3.8),(0,0,.5),200,1,(.6,.85,1))
    def u(p,t):
        h=abs(sin(t*2.6)); c.pose(la=(.2,.35),ra=(.95+.15*(1-h),.45),re=.55,le=1.0,head=(-.12*h,0,.15),look=(.6,h)); c.idle(t); q=hold(c,1,(0,-.0,-.3)); d.location=(q.x+.02,q.y,q.z+.22+.75*h); d.rotation_euler=(t*2,t*3,0); cam((.5-.6*p,-5.2+1.5*ease(p),1.5),(0,-.3,1.25),32)
    return u
def s_sand():
    world((.04,.05,.09),.6); box((0,3,2),(14,.1,9),mat('b',(.10,.03,.05),.8)); box((0,0,-.05),(14,8,.1),mat('f',(.05,.02,.03),.2))
    cyl((0,0,.4),.95,.8,mat('ped',(.75,.75,.78),.3),v=64,bev=.05); tor((0,0,.8),.95,.03,G()); e=emp((0,0,1.18)); sandwich(e)
    light((0,-1.5,5.5),(0,0,1),900,.4,(1,.92,.75),'SPOT',.7); light((-3,-4,2.5),(0,0,1.2),160,1.5,(1,.7,.5)); light((3,2,3),(0,0,1.2),260,1,(1,.2,.25))
    def u(p,t):
        k=1.0*min(1,ease(t*4)+.0); e.scale=(max(.01,k*(1+.25*max(0,1-abs(t*4-1))))*.95,)*3; e.rotation_euler=(.12,0,-.5+t*.9); cam((0,-5.6+1.2*ease(p),1.9),(0,0,1.25),34)
    return u
def s_city():
    world((.03,.03,.14),1.1,(.45,.16,.35)); stars(); city(); center(); box((0,-7,-.05),(40,16,.1),mat('road',(.07,.07,.09),.25)); d=dia((0,1.2,4.6),.75)
    for x in(-3,-1.6,1.6,3):
        cyl((x,-.5,.6),.025,1.2,DST()); sph((x,-.5,1.25),.09,mat('lamp',(1,.7,.3),.4,emit=12)); light((x,-.7,1.2),(x,-.7,0),18,.1,(1,.6,.25),'POINT')
    light((-5,-5,7),(0,1,1),700,4,(.5,.5,1)); light((0,-1.5,5.5),(0,1.2,4.5),160,.8,(.6,.9,1))
    def u(p,t): d.rotation_euler=(.15,0,t*1.3); d.location.z=4.55+.08*sin(t*2); cam((2.2-2.2*ease(p),-10+2.2*ease(p),1.2+1.2*p),(0,1,2.5+.2*p),36)
    return u
def office():
    room((.16,.10,.07),(.13,.06,.03)); wd=mat('wood',(.22,.09,.035),.35,noise=3)
    box((0,-.35,.78),(2.6,.9,.08),wd); 
    box((0,-.62,.40),(2.1,.05,.7),wd)
    for x in(-1.1,1.1): box((x,-.35,.37),(.3,.8,.74),wd)
    box((1.7,2.9,2.3),(1.5,.06,1.5),mat('win',(.35,.55,1),.4,emit=1.6)); box((1.7,2.85,2.3),(.05,.08,1.5),wd); box((1.7,2.85,2.3),(1.5,.08,.05),wd)
    cyl((-.85,-.3,1.0),.02,.4,G()); cyl((-.85,-.3,1.25),.24,.2,mat('shade',(.05,.35,.2),.4,emit=.5),r2=.12); light((-.85,-.4,1.12),(-.5,-.5,.8),12,.1,(1,.75,.4),'POINT')
    light((-3,-4,4),(0,0,1),420,1.5,(1,.8,.58)); light((2.5,1.8,3.2),(0,0,1),170,1,(.4,.6,1))
def s_office():
    world((.3,.25,.22),.5); office(); pile((.45,-.45,.82),.3,.13,45,3,(.035,.065)); text('GEMS & DIAMONDS',(-1.0,2.9,3.1),.3,G())
    for z in(1.4,2.0,2.6):
        box((-1.7,2.75,z),(1.7,.35,.06),mat('wood'),)
        for i in range(7): box((-2.4+i*.22,2.72,z+.22),(.13,.25,.36),mat('bk%d'%(i%4),[(.5,.08,.05),(.06,.2,.35),(.1,.3,.15),(.6,.4,.1)][i%4],.6))
    c=Char((0,.35,0),0,'leo'); d=dia((0,0,0),.13); loupe=emp((0,0,0)); tor((0,0,0),.12,.02,G(),loupe,(pi/2,0,0)); cap((.09,0,-.09),(.2,0,-.22),.02,mat('shoe',(.03,.015,.01),.25),loupe)
    def u(p,t):
        a=ease((t-.8)*1.2); c.pose(la=(1.05,.0),le=1.0,ra=(.5+.75*a,-.02),re=.8+.5*a,head=(.12,0,-.1+.08*sin(t)),look=(-.3,-.6)); c.idle(t)
        q=hold(c,0,(0,-.03,-.45)); d.location=(q.x,q.y,q.z+.06); d.rotation_euler=(.2,0,t*1.5); q=hold(c,1,(0,0,-.33)); loupe.location=(q.x-.2,q.y-.08,q.z+.2); cam((-1.3+1.5*ease(p),-5.0+.9*p,1.75),(0,0,1.4),33)
    return u
def s_plan():
    world((.2,.2,.3),.5); room((.08,.10,.16),(.10,.06,.04)); bp=mat('bp',(.02,.10,.34),.7); ln=mat('ln',(.75,.9,1),.6,emit=.7); box((0,2.85,2.1),(3.6,.06,2.6),bp)
    def L(x1,z1,x2,z2,m=ln,r=.012): tube([(x1,2.8,z1),(x2,2.8,z2)],r,m)
    for a in[(-1.5,1.1,1.5,1.1),(1.5,1.1,1.5,2.7),(1.5,2.7,-1.5,2.7),(-1.5,2.7,-1.5,1.1),(-.5,1.1,-.5,2.0),(-1.5,2.0,-.2,2.0),(.4,2.7,.4,1.7),(.4,1.7,1.0,1.7)]: L(*a)
    tor((.95,2.8,2.2),.28,.014,ln,rot=(pi/2,0,0)); text('VAULT',(0,2.8,3.05),.27,ln,ext=.005); red=mat('red',(1,.03,.02),.5,emit=1.5)
    for q in((-1,1.5),(-.1,1.45),(-.9,2.35),(.95,2.2)): sph((q[0],2.76,q[1]),.055,red)
    L(-1,1.5,-.1,1.45,red);L(-.1,1.45,-.9,2.35,red);L(-.9,2.35,.95,2.2,red)
    for i in range(4): box((-1.45+i*.95,2.78,.62),(.55,.03,.36),mat('ph',(.8,.78,.7),.6),rot=(0,.1*sin(i*3),0))
    c=Char((.55,.7,0),pi-.6,'leo'); light((-2,-1.5,4),(0,2.8,2),380,1,(1,.85,.65)); light((3,-2,3),(.5,.5,1),200,1,(.4,.6,1))
    def u(p,t):
        c.pose(la=(.15,.12),ra=(.9,.1),re=1.7,head=(-.08,0,-.55+.35*sin(t*1.4))); c.idle(t); cam((-1.6+.9*ease(p),-3.7+.6*p,1.9),(.0,2,1.75),31)
    return u
def s_down():
    world((.03,.03,.14),1.1,(.40,.16,.38)); stars(); city(); center(); ear=mat('earth',(.16,.085,.045),.95,noise=2.5); cc=mat('cc',(.33,.35,.4),.7)
    y0=.6
    box((0,-1.2,-.05),(20,3.4,.1),mat('road',(.07,.07,.09),.4)) if 0 else None
    for s in(-1,1): box((s*6.85,2.2,-7),(10,3.2,14),ear,bev=0)
    box((0,2.2,-10.3),(3.7,3.18,8),ear,bev=0); box((0,3.6,-3),(4,.4,7),ear,bev=0)
    for z in(-.1,-2.6,-6.2): box((0,2.0,z),(3.6,2.8,.2),cc)
    for z in(-1.35,-4.4):
        box((0,3.3,z),(3.4,.1,3.4 if z<-2 else 2.4),mat('in%d'%(z<-2),(.35,.3,.24) if z>-2 else (.1,.2,.34),.7))
    for s in(-1,1): box((s*1.75,2.0,-3.1),(.15,2.8,6.2),cc)
    for i in range(3): box((-.9+i*.8,2.6,-2.1),(.6,.8,.8),mat('crate',(.4,.22,.08),.7))
    text('-1',(1.15,.95,-1.0),.5,mat('neon',(.08,.6,1),.3,emit=1.8)); text('-2',(1.2,.95,-3.2),.5,mat('red2',(1,.04,.02),.3,emit=1.6))
    e=emp((-.1,2.6,-4.75)); e.scale=(1.1,)*3; w=vaultdoor(e); light((0,1.2,-1),(0,3,-2),50,.5,(1,.8,.5),'POINT'); light((0,.2,-3.2),(0,3,-5),110,.6,(.5,.8,1),'POINT'); light((-5,-6,5),(0,1,0),900,4,(.6,.6,1))
    def u(p,t):
        q=ease((t-.7)/2.3); z=mix(2.0,-4.55,q); cam((.0,-7.2+2.2*ease((t-2.6)/2),z+.5),(0,1,z),35); w.rotation_euler.y=t*.7
    return u
def s_laser():
    world((.12,.14,.25),.35); vaultwall(2.6); 
    e=emp((0,2.45,1.35)); w=vaultdoor(e); box((0,-1,-.05),(9,9,.1),mat('gl',(.05,.06,.08),.12))
    for s in(-1,1): box((s*2.1,-1,4),(.2,8,8),mat('conc',(.22,.25,.31),.75,noise=4))
    lm=mat('laser',(1,.0,.01),.5,emit=3.2); r=random.Random(3); B=[]
    for i in range(10):
        y=2.0-i*.5; z=r.uniform(.3,2.6); dz=r.uniform(-1,1); o=tube([(-2.05,y,z),(2.05,y,z+dz)],.012,lm); B.append(o); sph((-2,y,z),.06,DST()); sph((2,y,z+dz),.06,DST())
    cm=emp((1.5,1.6,3.0)); box((0,0,0),(.28,.5,.24),mat('white',(.9,.9,.9),.5),cm); cyl((0,-.28,0),.09,.12,mat('pup',(.004,)*3,.05),cm,(pi/2,0,0)); sph((.09,-.26,.08),.025,lm,cm)
    al=mat('al',(1,.05,.03),.4,emit=6); sph((-1.3,2.3,3.1),.16,al); rl=light((-1.2,1.8,3),(0,0,1),60,.2,(1,.05,.03),'POINT')
    light((0,-3,4.4),(0,2.5,1.3),260,1.5,(.6,.8,1)); light((0,1.2,4.4),(0,2.6,1.3),130,1,(1,.9,.75))
    def u(p,t):
        for i,o in enumerate(B): o.hide_render=t<i*.22; o.location.z=.18*sin(t*1.7+i)
        k=.5+.5*sin(t*7); emis(al,.4+3*k); rl.data.energy=20+110*k; cm.rotation_euler=(-.25,0,.4*sin(t*1.2)-.4); w.rotation_euler.y=.4*sin(t); cam((.5*sin(t*.6),-5.6+1.9*ease(p),1.9),(0,2,1.55),30)
    return u
def s_replica():
    world((.35,.3,.25),.4); room((.20,.16,.12),(.17,.15,.13)); pl=mat('ply',(.62,.38,.17),.8,noise=2)
    for i in range(9): box((-2.4+i*.6,1.7,1.9),(.57,.12,3.8),pl,bev=.01)
    e=emp((0,1.6,2.0)); cyl((0,0,0),1.05,.25,mat('card',(.45,.27,.12),.9,noise=5),e,(pi/2,0,0),48); tor((0,-.15,0),.36,.04,mat('rd',(.7,.05,.03),.5),e,(pi/2,0,0)); cap((-.36,-.15,0),(.36,-.15,0),.03,mat('rd'),e); cap((0,-.15,-.36),(0,-.15,.36),.03,mat('rd'),e)
    text('FAKE VAULT',(0,1.55,3.35),.36,mat('pt',(.02,.02,.02),.7),ext=.004)
    a=Char((-.95,.55,0),pi-.5,'thief'); b=Char((.95,.45,0),pi+.6,'thief'); l=Char((0,-.75,0),0,'leo'); wa=emp(); cyl((0,0,0),.12,.05,G(),wa,(pi/2,0,0)); cyl((0,-.03,0),.095,.02,mat('white',(.9,.9,.9),.5),wa,(pi/2,0,0)); ha=emp((0,-.045,0),wa); cap((0,0,0),(0,0,.07),.008,mat('red',(1,.03,.02),.5,emit=1),ha)
    light((-2.5,-3.5,4),(0,0,1),420,1.2,(1,.8,.55)); light((2.5,-1,4),(0,1.5,1),200,1,(.6,.75,1))
    def u(p,t):
        a.pose(la=(1.3+.25*sin(t*7),.1),ra=(1.3-.25*sin(t*7),.1),le=.4,re=.4); b.pose(la=(1.4-.25*sin(t*6),.1),ra=(1.2+.25*sin(t*6),.1),le=.4,re=.4); a.idle(t);b.idle(t)
        l.pose(la=(.1,.5),le=.9,ra=(.95,.1),re=1.2,head=(.1,0,.12),look=(.5,-.6)); l.idle(t); wa.location=(.33,-1.28,1.35); ha.rotation_euler.y=t*5; cam((-.8+1.3*ease(p),-5.0+.5*p,1.7),(0,0,1.4),33)
    return u
def s_walkin():
    world((.3,.32,.4),.5); vaultwall(2.6); e=emp((-1.15,2.5,1.35)); d=emp((1.15,0,0),e); vaultdoor(d); e.rotation_euler.z=-1.9; box((0,-1,-.05),(12,12,.1),mat('gl',(.12,.12,.14),.2)); box((0,5.2,2),(5,.1,5),mat('bk',(.25,.2,.12),.6)); light((0,4,2.6),(0,5,1),60,.6,(1,.8,.5),'POINT')
    c=Char((.35,1.6,0),0,'leo'); g=Char((1.75,1.2,0),-.2,'cop','open'); light((-2.5,-4,4),(0,1,1),450,1.4,(1,.85,.65)); light((3,-2,4),(0,1,1),200,1,(.5,.7,1))
    def u(p,t):
        c.root.location.y=1.9-t*.75; c.walk(t,1.7,.5,look=(.6*sin(t*2),0),head=(0,0,.1)); g.pose(ra=(2.3,.25),re=1.1,head=(0,0,-.3)); g.idle(t); cam((-.7,-4.6,1.55),(.25,0,1.3),33)
    return u
def s_spray():
    world((.2,.22,.32),.45); room((.13,.17,.24),(.1,.1,.1)); boxes(2.6,16,9); sn=emp((.72,-.35,2.45)); box((0,0,0),(.42,.3,.3),mat('white',(.9,.9,.9),.5),sn,bev=.05); sph((-.12,-.13,-.06),.11,mat('dome',(.25,.02,.03),.08),sn); led=mat('led',(1,.05,.03),.4,emit=8); sph((.13,-.16,.06),.035,led,sn); cyl((.0,.0,1.2),.025,2.2,DST(),sn); text('HEAT SENSOR',(0,-.16,.27),.115,mat('neon',(1,.6,.05),.3,emit=1.3),sn,ext=.006)
    c=Char((-.55,-.3,0),.45,'leo'); can=emp((0,-.02,-.40),c.elb[1],(pi,0,0)); cyl((0,0,0),.065,.3,mat('pink',(.95,.12,.42),.25,.3),can,bev=.015); cyl((0,0,.18),.04,.07,mat('white'),can); cyl((0,0,0),.067,.09,mat('white'),can)
    pf=mat('puff',(.92,.95,1),1,alpha=.32); P=[sph((0,0,-9),1,pf,seg=12) for i in range(26)]; r=random.Random(2); J=[(r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)) for _ in P]
    light((-2.5,-4,4),(0,0,1.3),430,1.4,(1,.85,.65)); light((3,-1,4),(0,0,1),200,1,(.5,.65,1))
    A=Vector((.14,-.62,2.03)); B=Vector((.8,-.25,2.28))
    def u(p,t):
        on=ease((t-.3)*3); sh=.02*sin(t*30)*on; c.pose(la=(.1,.2),ra=(1.9,-.15),re=.45,head=(-.2,0,.15),look=(.5,.7)); c.idle(t); A=hold(c,1,(.05,0,-.62)); B=Vector((.60,-.48,2.4))
        for i,o in enumerate(P):
            q=(t*1.6+i/26)%1; j=J[i]; o.location=(A+(B-A)*q+Vector(j)*.17*q) if t>.35+q*.4 else (0,0,-9); o.scale=(.02+.10*q*(1.1-q*.4),)*3
        ecol(led,(1,.05,.03) if t<2.5 else (.05,1,.2)); cam((0,-4.6+.8*ease(p),1.75),(.02,-.1,1.78),31)
    return u
def s_night():
    world((.015,.03,.12),1.2,(.12,.2,.5)); stars(); city(); center(); box((0,-7,-.05),(40,16,.1),mat('road',(.05,.055,.08),.25)); sph((-2.6,13,8.6),.95,mat('moon',(.95,.88,.6),.8,emit=.75)); T=[Char((-1.8+i*1.05,-1.6-.12*(i%2),0),pi/2+0,'thief' if i!=3 else 'leoheist',scale=.8) for i in range(4)]
    sk=mat('sack',(.28,.2,.1),.9,noise=8); 
    for c in T[:3]: sph((0,.34,.95),(.24,.22,.32),sk,c.body)
    light((-4,-5,7),(0,-1,1),650,2,(.45,.6,1)); light((3,-4,2.5),(0,-1.6,1),110,1,(1,.65,.35))
    def u(p,t):
        for i,c in enumerate(T): c.root.location.x=-2.7+i*.95+t*.42; c.root.rotation_euler.z=pi/2-.45; c.walk(t+i*.31,1.15,.55,la=(1.1+.15*sin(t*7),.1),ra=(1.1-.15*sin(t*7),.1),le=1.2,re=1.2,lean=.16,look=(.6*sin(t*2.2+i),0)); c.wide(1.05)
        cam((-.6+1.0*p,-7.4+.8*p,1.35),(-.35+.9*p,0,1.55),35)
    return u
def s_magnet():
    world((.1,.12,.2),.4); vaultwall(2.6); e=emp((-1.15,2.45,1.35)); d=emp((1.15,0,0),e); w=vaultdoor(d); box((0,-1,-.05),(12,12,.1),mat('gl',(.06,.06,.08),.15)); box((0,6,2),(6,.1,6),mat('bk',(1,.6,.2),.6,emit=.8)); pile((0,4.5,0),1.2,1.0,70,2,(.1,.2))
    il=light((0,3.4,2.4),(0,4.6,.6),160,.5,(1,.75,.35),'POINT')
    m1=emp((.62,1.75,2.72)); box((-.14,0,0),(.25,.16,.36),mat('mr',(.85,.04,.03),.35),m1,bev=.03); box((.14,0,0),(.25,.16,.36),mat('mb',(.04,.12,.7),.35),m1,bev=.03); pt=box((0,-.13,0),(.75,.05,.2),STEEL(),m1,bev=.015); led=mat('ledg',(.05,1,.2),.4,emit=8); sph((0,-.1,.28),.045,led,m1); text('N',(-.14,-.17,.0),.01,led,m1)
    c=Char((-.85,.2,0),pi-.35,'thief'); l=Char((1.05,-.1,0),pi+.4,'leoheist'); light((-2.5,-3.5,4),(0,1.5,1),330,1.2,(.5,.7,1)); light((2.5,-3,3),(0,1,1.4),180,1,(1,.75,.5))
    def u(p,t):
        a=ease(t/1.2); pt.location.y=-.9*(1-a)-.13; pt.hide_render=t<.05; o=ease((t-2.5)/2.6); m1.location=mix((.62,1.75,2.72),(-.4,.9,2.9),o); e.rotation_euler.z=-1.75*o; w.rotation_euler.y=4*ease((t-1.3)/1.4); il.data.energy=260*o
        c.pose(la=(.3,.1),ra=(1.7-1.2*o,.0),re=.3,head=(-.25+.2*o,0,-.2)); l.pose(la=(1.8-1.5*o,.1),le=.3,ra=(.2,.2),head=(-.2+.2*o,0,.2)); c.idle(t); l.idle(t); c.root.location.x=-.85-.35*o; l.root.location.x=1.05+.25*o
        cam((.35*(1-a),-3.6-.9*o,2.0-.2*o),(.35*(1-o),2,2.15-.55*o),33)
    return u
def s_boxes():
    world((.05,.07,.15),.4); room((.05,.07,.12),(.07,.07,.08)); L=boxes(2.2,16,12,openp=.5); 
    for (e,q,x,z) in L[::2]: dia((x,2.28,z),.07); 
    for (e,q,x,z) in L[1::3]: ingot((x,2.3,z-.08))
    a=Char((-.75,.95,0),pi-.4,'thief'); b=Char((.85,1.0,0),pi+.3,'thief'); l=Char((.05,-.5,0),.3,'leoheist'); fl=[]
    for c in(a,b): f=light((0,-.45,1.5),(0,-3,1.6),190,.05,(1,.85,.55),'SPOT',.75); f.parent=c.root; fl.append(f); cyl((.3,-.4,1.05),.045,.22,mat('torch',(.8,.5,.05),.3),c.root,(pi/2,0,0))
    sk=sph((-.75,-.75,.42),(.42,.36,.45),mat('sack',(.28,.2,.1),.9,noise=8)); pile((-.75,-.8,.72),.26,.2,30,5,(.05,.09))
    light((-3,-3.5,4),(0,0,1),380,1.5,(.35,.55,1)); light((2.5,-3,2.5),(0,-.5,1),170,1,(1,.7,.4))
    def u(p,t):
        for (e,q,x,z) in L: e.rotation_euler.z=-1.9*ease((t-q*3.2)*4)
        for k,(c,f) in enumerate(zip((a,b),fl)): s=sin(t*1.8+k*2); c.pose(la=(1.5+.3*sin(t*9+k),.05),le=.3,ra=(1.1,0),re=.5,head=(0,0,.3*s)); f.rotation_euler=(pi/2+.12*cos(t*1.3+k),0,pi*0+.35*s); c.idle(t)
        l.pose(la=(.9,.2),le=.9,ra=(.9,.2),re=.9+.2*sin(t*6),look=(sin(t*2),0),head=(0,0,.2*sin(t*2))); l.idle(t); l.wide(1.12); cam((.7-1.2*ease(p),-4.9+.5*p,1.8),(0,.5,1.5),32)
    return u
def s_loot():
    world((.2,.22,.35),.5); box((0,3,2),(12,.1,8),mat('b',(.05,.05,.12),.8)); box((0,0,-.05),(12,8,.1),mat('f',(.05,.045,.05),.2)); pile((-.95,.3,0),.75,.9,130,1,(.08,.16))
    for j in range(5):
        for i in range(5-j): ingot((.25+(i+j/2)*.27-.1,.0,.095*j)); ingot((.25+(i+j/2)*.27-.1,.25,.095*j))
    for j in range(7):
        for i in range(3): cash((-.35+i*.34,-.75+.05*sin(j*5+i),.05+j*.093*(1 if i!=2 or j<4 else 0)),None,.12*sin(i*9+j*4))
    r=random.Random(8); F=[]
    for i in range(26):
        o=[lambda l:dia(l,.11),lambda l:ingot(l),lambda l:cash(l)][i%3]((r.uniform(-1.4,1.4),r.uniform(-.5,1),0)); F.append((o,(i%3)*.42+r.uniform(-.1,.35),r.random()*6))
    light((-2.5,-3.5,4),(0,0,.5),480,1.2,(1,.85,.6)); light((3,0,3),(0,0,.5),260,1,(.4,.65,1))
    def u(p,t):
        for o,q,a in F: o.location.z=3.6-(t-q)*3.0; o.rotation_euler=(a+t*3,a,t*4); o.hide_render=o.location.z<.25
        x=mix(-.55,.35,ease(t/1.3)); cam((x,-4.4+.6*p,1.35),(x*.7,0,.75),34)
    return u
def car(p,col=(.65,.02,.02)):
    b=mat('car',col,.18,.3); g=mat('cg',(.03,.05,.08),.05,.3); k=mat('int',(.03,.02,.02),.7); W=[]
    box((0,0,.40),(2.2,.98,.34),b,p,bev=.13); box((.72,0,.52),(.72,.9,.2),b,p,bev=.09); box((-.86,0,.54),(.42,.9,.22),b,p,bev=.09)
    for y in(-.44,.44): box((-.15,y,.56),(1.2,.09,.2),b,p,bev=.04)
    box((-.15,0,.5),(1.1,.8,.18),k,p); box((.40,0,.80),(.05,.84,.38),mat('ws',(.25,.5,.65),.05,.3,.1),p,rot=(0,-.45,0)); box((0,0,.33),(2.26,1.02,.05),mat('trim',(.7,.7,.72),.2,1),p)
    for x in(-.68,.68):
        for y in(-.46,.46): w=emp((x,y,.24),p); cyl((0,0,0),.24,.16,mat('tire',(.015,)*3,.7),w,(pi/2,0,0),bev=.03); cyl((0,-.02 if y<0 else .02,0),.13,.16,STEEL(),w,(pi/2,0,0),6); W.append(w)
    for y in(-.32,.32): sph((1.09,y,.46),(.04,.1,.07),mat('hl',(1,.8,.4),.3,emit=4),p); sph((-1.09,y,.46),(.03,.1,.05),mat('tl',(1,.03,.02),.3,emit=3),p)
    C=[]
    for x,y,kd in((.08,-.2,'leoheist'),(-.42,.2,'thief')): c=Char((x,y,.22),1.15,kd,scale=.58); c.root.parent=p; c.pose(la=(1.3,0),ra=(1.3,0)); [setattr(l,'scale',(.001,)*3) for l in c.leg]; C.append(c)
    p['x']=1; return W,C
def road(sky,gr=(.06,.10,.05)):
    box((0,0,-.05),(60,3,.1),mat('road',(.07,.07,.085),.45)); box((0,8.5,-.06),(60,14,.1),mat('gr',gr,.95,noise=1.5)); box((0,-8.5,-.06),(60,14,.1),mat('gr'),)
    for i in range(30): box((-28+i*2,0,.005),(.9,.09,.012),mat('white',(.9,.9,.9),.5),bev=0)
    r=random.Random(6)
    for i in range(46): tree(r.uniform(-24,24),r.uniform(2.6,9),r.uniform(1.1,2.1),r)
def s_dawn():
    world((.25,.25,.6),1.0,(1,.38,.08)); road(0); sph((3.,30,4.5),3.2,mat('sun',(1,.5,.06),.8,emit=2.2)); e=emp((0,-.5,0)); W,C=car(e)
    pl=sph((-.92,0,.84),(.27,.28,.26),mat('sack',(.28,.2,.1),.9,noise=8),e); light((-6,-6,7),(0,0,0),1300,4,(1,.65,.4)); light((8,12,5),(0,0,0),2500,3,(1,.5,.2))
    def u(p,t):
        x=-6+t*3.8; e.location=(x,-.5,.02*sin(t*22)); 
        for w in W: w.rotation_euler.y=t*16
        [c.idle(t) for c in C]; cam((x*.75+.9,-6.4,1.35),(x*.95+.3,0,1.15),33)
    return u
def s_trash():
    world((.25,.35,.65),.9,(.9,.5,.35)); road(0,(.07,.10,.05)); e=emp((0,-.4,0)); W,C=car(e); bl=mat('bag',(.015,.015,.018),.22); g=emp(); sph((0,0,0),(.42,.38,.4),bl,g); lathe([(.12,.33),(.06,.42),(.17,.56)],bl,g)
    for i in range(6): a=i; sph((.27*cos(a),.25*sin(a),-.08+.1*sin(i*3)),.2,bl,g)
    light((-5,-6,7),(0,0,0),1100,3,(1,.75,.6)); light((6,6,6),(0,0,0),900,3,(.6,.6,1))
    text('BRUSSELS',(.9,2.0,2.3),.36,mat('white',(.9,.9,.9),.5)); box((.9,2.1,2.3),(2.4,.08,.7),mat('sg',(.02,.16,.5),.5)); 
    for x in(.1,1.7): cyl((x,2.15,1.1),.05,2.2,DST())
    def u(p,t):
        x=-3.6+t*2.6; e.location=(x,.35,.02*sin(t*22))
        for w in W: w.rotation_euler.y=t*11
        q=max(0,min(1,(t-1.0)/1.1)); a=(-1.0,-.1,1.0); b=(.35,-2.5,.42); g.location=mix(a,b,q); g.location.z+=1.5*4*q*(1-q)*.6; g.rotation_euler=(q*6.28,q*3,0); 
        if t<1.0: g.location=(x+0,-.1,.9); g.scale=(.55,)*3
        else: g.scale=(mix(.55,1,q),)*3
        if t>2.1: k=max(0,1-(t-2.1)*4); g.scale=(1+.2*k,1+.2*k,1-.3*k)
        cam((.2,-6.6,1.9),(.1,0,1.05),32)
    return u
def s_found():
    world((.04,.07,.22),.9,(.25,.3,.5)); box((0,2,-.05),(40,24,.1),mat('gr',(.07,.10,.05),.95,noise=1.5)); r=random.Random(9)
    for i in range(22): tree(r.uniform(-7,7),r.uniform(2.5,8),r.uniform(1.4,2.4),r)
    bl=mat('bag',(.015,.015,.018),.22); lathe([(.5,0),(.85,.15),(.9,.5),(.72,.8),(.8,.95),(.66,.93),(.6,.7),(.6,.35)],bl,loc=(0,.1,0)); 
    for i in range(7): a=i*.9; sph((.85*cos(a),.1+.8*sin(a),.2),.22,bl)
    for i in range(6): box((-1.6+i*.62,-1.1+.2*sin(i*4),.01),(.3,.22,.01),mat('ph',(.8,.78,.7),.6),rot=(0,0,i))
    e=emp((0,0,1)); sandwich(e); light((0,-1.5,5),(0,0,1.2),700,.3,(1,.9,.65),'SPOT',.75); light((-3,-4,3),(0,0,1),260,1.5,(.5,.65,1)); light((3,3,3),(0,0,1),350,1,(1,.7,.4))
    st=mat('star',(1,.9,.5),.5,emit=6); Q=[sph((0,0,0),.03,st,seg=8) for i in range(16)]
    def u(p,t):
        q=ease((t-.8)/.8); e.location=(0,0,mix(.35,1.62,q)); e.scale=(mix(.45,.78,q),)*3; e.rotation_euler=(.18,.08*sin(t*2),-.4+t*.8)
        for i,o in enumerate(Q): a=i*.39+t*.6; R=1.0+.25*sin(i*5+t*2); o.location=(R*cos(a),.1,1.8+R*sin(a)); o.scale=(.001+.035*q*(.6+.4*sin(t*5+i*2)),)*3
        cam((0,-5.6+.8*ease(p),1.7),(0,0,1.25),33)
    return u
def s_dna():
    world((.3,.4,.5),.5); room((.22,.30,.36),(.2,.24,.27)); mt=mat('tb',(.75,.78,.8),.3); box((0,-.2,.8),(3.4,1.0,.08),mt); box((0,-.2,.38),(3.0,.8,.76),mat('tb2',(.3,.36,.42),.5)); e=emp((-.95,-.3,1.0)); sandwich(e); e.scale=(.42,)*3
    h=emp((.2,.35,2.05)); a1=mat('d1',(.02,.5,1),.3,emit=.6); a2=mat('d2',(1,.05,.2),.3,emit=.6)
    for i in range(22):
        a=i*.5; z=-1.05+i*.1; p1=(.36*cos(a),.36*sin(a),z); p2=(-.36*cos(a),-.36*sin(a),z); sph(p1,.065,a1,h,seg=14); sph(p2,.065,a2,h,seg=14); tube([p1,p2],.016,mt,h)
    c=Char((1.05,.45,0),-.3,'cop','open'); sc=emp((-1.1,2.88,2.75)); box((0,0,0),(1.7,.06,1.5),mat('scr',(.02,.05,.08),.2),sc); text('MATCH',(0,-.05,.53),.33,mat('grn',(.02,1,.15),.4,emit=1.4),sc); hd=Char((-1.1,2.6,2.0),0,'leo',scale=.55); hd.root.location.z=2.03
    light((-2.5,-3.5,4),(0,0,1),420,1.4,(.85,.95,1)); light((3,-2,3.5),(0,0,1),220,1,(1,.8,.6))
    def u(p,t):
        h.rotation_euler.z=t*1.6; q=t>1.7; c.pose(la=(.3 if not q else 1.5,.2),le=.8 if not q else .1,ra=(.2,.2),head=(-.05,0,.35),look=(-.6,.2)); c.idle(t); c.wide(1.2 if q else 1); sc.hide_render=False
        for o in sc.children: o.hide_render=not q
        for o in hd.root.children_recursive: o.hide_render=not q
        cam((.6-.8*ease(p),-5.2+.6*p,1.8),(0,.3,1.55),32)
    return u
def s_jail():
    world((.15,.17,.25),.5); room((.15,.17,.2),(.12,.12,.13),6); c=Char((0,.2,0),0,'jail','sad'); st=STEEL(); b=emp()
    for i in range(12): cyl((-2.7+i*.49,-.7,1.6),.04,3.4,st,b)
    for z in(.25,2.9): box((0,-.7,z),(6,.1,.1),st,b)
    box((1.5,2.9,3.0),(.8,.05,.6),mat('win',(.5,.65,1),.4,emit=2)); text('10 YEARS',(0,-.85,2.62),.42,mat('red2',(1,.04,.02),.3,emit=1.6)); light((-2,-4,4),(0,0,1),380,1,(1,.85,.65)); light((2,1.8,4),(0,0,1),230,.6,(.5,.7,1))
    def u(p,t):
        k=1-ease(t*4); b.location.x=-5*k; c.pose(la=(1.15,.05),le=.5,ra=(1.15,.05),re=.5,head=(.12,0,.15*sin(t*2)),look=(0,-.3)); c.idle(t); cam((0,-4.6+.5*p,1.6),(0,0,1.45),33)
    return u
def s_empty():
    world((.05,.07,.15),.5); room((.05,.08,.16),(.05,.05,.07)); L=boxes(2.4,16,12,openp=.7); [setattr(e.rotation_euler,'z',-1.9) for (e,*_ ) in L]
    r=random.Random(3); D=[(dia((0,0,0),r.uniform(.1,.24)),r.random()*6.28,r.uniform(.6,1.6),r.uniform(.5,2.7),r.uniform(.4,1)) for i in range(34)]
    c=Char((0,.6,0),0,'cop','open'); light((-2.5,-4,4),(0,0,1),400,1.4,(.6,.8,1)); light((3,-1,3.5),(0,0,1),260,1,(1,.6,.35))
    def u(p,t):
        f=ease((t-2.0)/1.4)
        for o,a,R,z,s in D: q=a+t*s; o.location=(R*cos(q)*(1+f*.3),.4+R*sin(q),z+f*3.5*s); o.rotation_euler=(t*2,q,t); o.scale=(o.scale.x if f<.97 else 0,)*3
        c.pose(la=(.7+.4*ease(t-2),.6),le=1.1,ra=(.7+.4*ease(t-2),.6),re=1.1,head=(-.15,0,.3*sin(t*1.8)),look=(sin(t*1.8),.5)); c.idle(t); c.wide(1.15); cam((-.5+p,-5.0+.7*ease(p),1.6),(0,.3,1.5),32)
    return u
def s_end():
    world((.03,.02,.12),1.0,(.35,.1,.4)); stars(60); box((0,0,-.05),(40,40,.1),mat('f',(.03,.03,.06),.12)); pile((0,1.2,0),2.3,1.0,230,4,(.09,.2)); d=dia((0,.6,2.75),.8,glass=False); q=text('?',(0,-.35,2.75),1.0,mat('gq',(1,.5,.02),.25,emit=.5),ext=.09)
    c=Char((0,-1.0,0),0,'leoheist'); light((-3,-4,5),(0,0,1.5),560,1.5,(1,.8,.6)); light((3,-1,4),(0,0,2),380,1,(.4,.6,1)); light((0,4,4),(0,0,2),500,1,(.8,.4,1))
    def u(p,t):
        d.rotation_euler=(.12,0,t*1.2); q.rotation_euler=(pi/2,0,.35*sin(t*2)); q.location.z=2.75+.05*sin(t*3); a=ease(t*2); c.pose(la=(.6*a,.75*a),le=1.2*a,ra=(.6*a,.75*a),re=1.2*a,head=(0,.12*sin(t*2.5),0)); c.idle(t); cam((0,-6.4+.8*ease(p),1.75),(0,0,1.85),34)
    return u
# narration line index -> list of (shot, weight)
PLAN=[[('s_hook',1)],[('s_sand',1)],[('s_city',1)],[('s_office',1)],[('s_plan',1)],[('s_down',1)],[('s_laser',1)],[('s_replica',1)],[('s_walkin',.42),('s_spray',.58)],[('s_night',1)],[('s_magnet',1)],[('s_boxes',1)],[('s_loot',1)],[('s_dawn',1)],[('s_trash',1)],[('s_found',1)],[('s_dna',1)],[('s_jail',1)],[('s_empty',1)],[('s_end',1)]]
