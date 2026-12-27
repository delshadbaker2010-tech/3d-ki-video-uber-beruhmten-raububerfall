"""Episode 2: the theft of the Mona Lisa, 1911. Shot list + sets."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from lib import *
from people import *
import lib,shots
from shots import G,STEEL,DST,stars,tree
W_=lambda c,s=1,c2=None:world(c,s,c2)
WARM=(1,.70,.40);COOL=(.2,.43,1)
def flick(t,s=0): return .75+.25*sin(t*37+s)*sin(t*23+s*2)
def floor(c=(.03,.03,.045),r=.16): box((0,0,-.05),(40,40,.1),mat('wf',c,r))
def hid(e,v):
    for o in [e]+list(e.children_recursive): o.hide_render=v
def rim(k=130,t=(0,0,1.6),x=1.7): light((x,1.6,2.6),t,k,.5,COOL)
def warm(k=130,t=(0,0,1.6),x=-1.8): light((x,-2.4,2.6),t,k,.35,WARM)
def tex(name):
    m=mat('t_'+name,(1,1,1),.8)
    if not m.get('ok'):
        n=m.node_tree;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/%s.png'%name),check_existing=True);b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=(.30 if name.startswith('mona') else .10);m['ok']=1
    return m
def plane(name,w,h,p,y=0):
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,y,0),rotation=(pi/2,0,0));o=fin(tex(name),p,False);o.scale=(w,h,1);return o
def frame(w,h,p,b=.11,m=None):
    g=m or mat('frame',(.75,.42,.10),.28,.9)
    for s in(-1,1):
        box((0,0,s*(h/2+b/2)),(w+2*b,.10,b),g,p,bev=.03);box((s*(w/2+b/2),0,0),(b,.10,h+2*b),g,p,bev=.03)
        box((0,-.055,s*(h/2+b*.5)),(w+b,.04,b*.28),g,p,bev=.012);box((s*(w/2+b*.5),-.055,0),(b*.28,.04,h+b),g,p,bev=.012)
        for q in(-1,1): sph((s*(w/2+b/2),-.05,q*(h/2+b/2)),(b*.62,.05,b*.62),g,p,seg=16)
class Mona:
    """the painting: panel w x h, centre origin, facing -Y"""
    def __init__(s,loc=(0,0,0),p=None,k=1.,fr=True,glass=False,var='n'):
        s.e=emp(loc,p);s.e.scale=(k,)*3;s.p=emp((0,0,0),s.e);box((0,.025,0),(.64,.04,.90),mat('panel',(.30,.17,.07),.8,noise=4),s.p,bev=.004)
        s.v={q:plane('mona_'+q,.64,.90,s.p,0) for q in 'nlrdwo'};s.set(var);s.f=emp((0,0,0),s.e);s.g=emp((0,0,0),s.e)
        if fr: frame(.64,.90,s.f)
        if glass:
            box((0,-.10,0),(.70,.012,.96),mat('glas',(.75,.92,1),.03,0,0,0,alpha=.05),s.g,bev=0)
            for d in(-1,1): box((0,-.10,d*.49),(.74,.03,.025),STEEL(),s.g,bev=.004);box((d*.36,-.10,0),(.025,.03,.98),STEEL(),s.g,bev=.004)
    def set(s,k):
        for q,o in s.v.items(): o.hide_render=q!=k
def hooks(x,y,z,k=1.):
    H=[]
    for dx in(-.2,.2):
        for dz in(-.28,.28):
            e=emp((x+dx*k,y,z+dz*k));e.scale=(k,)*3;tube([(0,.05,.03),(0,-.05,.03),(0,-.10,0),(0,-.09,-.05),(0,-.05,-.055)],.013,mat('iron',(.10,.10,.11),.35,.8),e);sph((0,0,.03),(.035,.012,.035),mat('iron'),e,seg=12);H.append(e)
    return H
def salon(y=2.6,gap=True,w=11,d=9):
    """Salon Carre: dark red wall, gilded frames; the middle spot stays free"""
    rd=mat('wallr',(.26,.035,.03),.85);wd=mat('wains',(.13,.06,.025),.4);gd=mat('frame',(.75,.42,.10),.28,.9)
    box((0,y+.1,3.5),(w,.2,7),rd);box((0,y-.02,.42),(w,.08,.84),wd);box((0,y-.05,.87),(w,.08,.07),gd);box((0,y-.05,4.9),(w,.14,.14),gd)
    for i in range(int(w/1.1)): box((-w/2+.55+i*1.1,y-.07,.42),(.85,.03,.55),wd,bev=.012)
    n=int(w/.42);pq=[mat('pq%d'%i,c,.22) for i,c in enumerate([(.17,.08,.03),(.13,.06,.022),(.20,.10,.04)])];r=random.Random(3)
    for i in range(n): box((-w/2+.21+i*.42,y-d/2,-.05),(.41,d,.1),pq[r.randrange(3)],bev=.006)
    P=[(-1.65,2.0,.9,1.2,0),(1.65,2.0,.9,1.2,4),(-1.5,3.75,1.3,.95,1),(1.5,3.75,1.3,.95,3),(0,3.75,1.2,.9,5),(-3.2,2.2,1.3,1.6,2),(3.2,2.2,1.3,1.6,0)]
    for x in(-1.0,1.0): sconce(x,y-.02,2.95,5)
    for x in(-2.35,2.35): vase(x,y-.45)
    for x,z in((-1.65,1.2),(1.65,1.2),(0,1.15)): box((x,y-.03,z),(.26,.02,.08),G(),bev=.004)
    for i in range(14): box((-w/2+i*.85,y-.07,5.06),(.18,.12,.16),gd,bev=.02)
    for x,z,a,b,i in P: e=emp((x,y-.08,z));plane('land%d'%i,a,b,e);frame(a,b,e,.12)
def rope(y=.9,x=1.0):
    for d in(-1,1): cyl((d*x,y,.45),.03,.9,G());sph((d*x,y,.93),.055,G(),seg=16);cyl((d*x,y,.02),.16,.04,G())
    tube([(-x,y,.82),(-x*.5,y,.60),(x*.5,y,.60),(x,y,.82)],.028,mat('rope',(.45,.02,.04),.8))
def spot(t,k=700,x=0,y=-1.6,b=.30,z=5.2,ang=.42): L=light((x,y,z),t,k,.15,(1,.86,.62),'SPOT',ang);B=beam((x,y+.3,z),(t[0],t[1]-.25,t[2]-.9),.75,(1,.85,.6),b);return L,B
def louvre(y=4,lit=.35):
    st=mat('lst',(.42,.36,.28),.8,noise=3);rf=mat('lrf',(.07,.09,.13),.5);r=random.Random(2)
    box((0,y+1,2.0),(15,1.6,4.0),st)
    for i in range(15):
        x=-7+i
        cyl((x+.5,y+.12,1.0),.07,1.9,st,v=16);cyl((x+.5,y+.12,3.0),.06,1.5,st,v=16)
        for z,h in((.95,1.15),(2.95,1.0)):
            m=mat('won',(1,.5,.1),.5,emit=1.3) if r.random()<lit else mat('woff',(.04,.06,.1),.1);box((x,y+.19,z),(.42,.05,h),m,bev=0);cyl((x,y+.19,z+h/2),.21,.05,m,rot=(pi/2,0,0),v=24)
    for z in(2.08,4.0): box((0,y+.1,z),(15,.3,.14),st)
    for x,w,h in((0,3.0,1.6),(-6,2.4,1.5),(6,2.4,1.5)): box((x,y+.8,2.1),(w,2.0,4.2),st);[box((x,y+.9,4.2+h*(i+.5)/5),(w*(1-.09*i),1.9-.25*i,h/5+.01),rf,bev=.01) for i in range(5)];[box((x+q*w*.27,y-.22,2.95),(.42,.05,1.0),mat('won',(1,.5,.1),.5,emit=1.3) if lit else mat('woff',(.04,.06,.1),.1),bev=0) for q in(-1,0,1)]
    for x in(-3.2,3.2): [box((x,y+1,4.1+i*.16),(3.6,1.5-.25*i,.16),rf,bev=0) for i in range(4)]
    box((0,y-.24,.85),(.95,.08,1.7),mat('gate',(.07,.035,.018),.5));cyl((0,y-.24,1.7),.475,.08,mat('gate'),rot=(pi/2,0,0))
def eiffel(x,y,s):
    m=mat('eif',(.10,.075,.06),.7)
    for a,b in((-1,-1),(-1,1),(1,-1),(1,1)): tube([(x+a*.9*s,y+b*.9*s,0),(x+a*.45*s,y+b*.45*s,1.5*s),(x+a*.18*s,y+b*.18*s,3.2*s),(x,y,6.5*s)],.09*s,m)
    for z,w in((1.35,1.1),(2.7,.62)): box((x,y,z*s),(w*s,w*s,.13*s),m)
def lamp(x,y,k=20,h=1.9):
    cyl((x,y,h/2),.03,h,mat('iron',(.10,.10,.11),.35,.8));box((x,y,h+.12),(.17,.17,.24),mat('gas',(1,.72,.32),.4,emit=5),bev=.02);cyl((x,y,h+.3),.15,.13,mat('iron'),v=4,r2=.02);light((x,y-.25,h),(x,y-.5,0),k,.1,(1,.62,.28),'POINT')
def cobble(c=(.055,.055,.07)):
    m=mat('cob',c,.24)
    if not m.get('ok'):
        n=m.node_tree;N=n.nodes.new;L=n.links.new;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');t=N('ShaderNodeTexBrick');g=N('ShaderNodeNewGeometry');L(g.outputs['Position'],t.inputs['Vector']);t.inputs['Scale'].default_value=1.0;t.inputs['Brick Width'].default_value=.34;t.inputs['Row Height'].default_value=.22;t.inputs['Mortar Size'].default_value=.018;t.inputs['Mortar Smooth'].default_value=.6
        t.inputs['Color1'].default_value=(*[x*1.35 for x in c],1);t.inputs['Color2'].default_value=(*[x*.75 for x in c],1);t.inputs['Mortar'].default_value=(*[x*.25 for x in c],1);L(t.outputs['Color'],b.inputs['Base Color']);u=N('ShaderNodeBump');u.inputs['Strength'].default_value=.6;u.inputs['Distance'].default_value=.03;u.invert=True;L(t.outputs['Fac'],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal']);m['ok']=1
    box((0,-3,-.05),(40,26,.1),m)
def clouds(y=16,z=8,n=6,col=(.75,.70,.80)):
    r=random.Random(4);m=mat('cloud',col,1,emit=.18);C=[]
    for i in range(n):
        e=emp((r.uniform(-7,7),y,z+r.uniform(-1.5,2.5)));C.append(e)
        for j in range(5): sph(((j-2)*.55,0,.25*sin(j*2.1)),(.75-.12*abs(j-2),.3,.36-.06*abs(j-2)),m,e,seg=20)
    return C
def gobo(tgt,loc,e,col=(.62,.76,1),nx=3,nz=4,k=.34):
    """hard light through a window grid: paints window shadows on the set"""
    L=light(loc,tgt,e,.05,col,'SPOT',.55);bpy.context.view_layer.update();h=emp((0,0,0),L);d=(Vector(tgt)-Vector(loc)).length*k;w=d*.56;m=mat('gob',(0,0,0),1);O=[]
    for i in range(nx+1): O.append(box(((i/nx-.5)*w,0,-d),(w*.05,w*1.3,.01),m,h,bev=0))
    for i in range(nz+1): O.append(box((0,(i/nz-.5)*w*1.3,-d),(w,w*.05,.01),m,h,bev=0))
    for s in(-1,1): O.append(box((s*w,0,-d),(w,w*4,.01),m,h,bev=0));O.append(box((0,s*w*1.3,-d),(w*3,w*1.3,.01),m,h,bev=0))
    for o in O: o.visible_camera=False;o.visible_glossy=False
    return L
def sconce(x,y,z,e=9):
    cap((x,y,z-.12),(x,y-.16,z-.05),.018,G());cyl((x,y-.16,z),.05,.05,G(),r2=.075);sph((x,y-.16,z+.09),(.05,.05,.075),mat('flame',(1,.66,.25),.5,emit=9),seg=14);light((x,y-.3,z+.12),(x,y,z),e,.08,(1,.62,.28),'POINT')
def vase(x,y,k=1.):
    m=mat('mrbl',(.62,.58,.52),.3,noise=3);box((x,y,.40*k),(.36*k,.36*k,.8*k),m,bev=.02);box((x,y,.82*k),(.44*k,.44*k,.05*k),m,bev=.01);lathe([(.07*k,.84*k),(.05*k,.9*k),(.17*k,1.08*k),(.15*k,1.25*k),(.07*k,1.36*k),(.11*k,1.42*k)],mat('vas',(.05,.16,.30),.15,.2),None,28,loc=(x,y,0))
def carry(c,it,side,off,rot=(0,0,0)): q=hold(c,side,off);it.location=q;it.rotation_euler=rot
# ================= hook
def h_steal():
    W_((.03,.035,.06),.5);salon();m=Mona((0,2.40,1.95),k=1.25,var='n');hooks(0,2.57,1.95,1.25);rope(1.2);L,B=spot((0,2.4,1.9),520);light((-2.5,-1.5,3),(0,2.4,2),70,.5,WARM);light((2.8,.5,2.2),(0,2.4,1.9),70,.5,COOL)
    gl=mat('glv',(.80,.79,.74),.7);hs=[]
    for d in(-1,1): e=emp((d*.53,-.02,0),m.e);sph((0,-.02,0),(.09,.10,.12),mat('skin',(.86,.50,.34),.45),e);cap((d*.07,-.10,-.04),(d*.55,-.75,-.55),.085,mat('smockm',(.80,.79,.74),.8),e);hs.append(e)
    def u(p,t):
        m.set('n' if t<.55 else('l' if t<.95 else 'o'));a=ease((t-.45)/.35);q=ease((t-1.12)/.30)
        for d,e in zip((-1,1),hs): e.location=(d*(.53+1.6*(1-a)),-.02-.7*(1-a),-.9*(1-a))
        m.e.location=(0,2.40-1.5*q,1.95-2.6*q*q);m.e.rotation_euler=(0,.05*sin(t*30)*(a>.9),0)
        camh((0,mix(-.35,-1.1,q)+.25*(1-ease(t*1.5)),1.95),(0,2.4,1.93),36,t,.012+.03*q)
    return u
def h_empty():
    W_((.03,.035,.06),.5);salon();hooks(0,2.57,1.95,1.25);box((0,2.597,1.95),(.95,.01,1.28),mat('pale',(.40,.08,.07),.85),bev=0);rope(1.2);L,B=spot((0,2.4,1.9),900);light((-2.5,-1.5,3),(0,1.5,1.5),110,.5,WARM);light((2.8,.5,2.2),(0,1.6,1.5),110,.5,COOL)
    c=person('guard',(0,.35,0),pi/2,'smirk');q=text('?',(0,2.36,1.95),.8,mat('gq2',(1,.45,.02),.25,emit=1.2),ext=.05)
    def u(p,t):
        x=-1.95+t*1.6;c.root.location.x=x;c.root.rotation_euler.z=pi/2-.5;c.walk(t,1.5,.42,lid=.42,look=(.7,.4),head=(-.05,.06*sin(t*6),.1));q.hide_render=t<1.75;q.rotation_euler.z=.3*sin(t*3);s=ease((t-1.75)*5);q.scale=(s*(1+.25*max(0,1-abs((t-1.95)*6))),)*3
        camh((.25,mix(-3.0,-1.6,ease((t-1.2)/1.2)),1.5),(0,2.0,mix(1.6,1.85,ease(t/2))),32,t,.014)
    return u
# ================= Paris
def c_paris():
    W_((.05,.05,.16),1.1,(.75,.32,.18));louvre();eiffel(-6.5,17,1.35);cobble();[lamp(x,y,24) for x,y in((-2.2,.6),(2.2,.6),(-3.0,-1.8),(3.0,-1.8))];light((-6,-5,7),(0,4,2),900,4,(.6,.55,1));light((0,-1,1.5),(0,4,2),90,1.5,(1,.6,.3));light((5,-2,3),(0,4,3),240,2,(1,.55,.3))
    G_=[person('crowd',(x,y,0),rz,'smirk',.8,seed=i) for i,(x,y,rz) in enumerate(((-1.3,-.4,1.2),(1.3,.4,-1.3),(.75,-1.1,-1.2)))]
    def u(p,t):
        for i,c in enumerate(G_): c.root.location.x=c.loc[0]+(1 if i==0 else -1)*t*.5;c.walk(t+i*.3,1.3,.4)
        q=ease(p);camh(mix((-1.6,-6.2,.35),(0,-8.2,2.6),q),mix((-.8,4,2.5),(0,4,2.35),q),mix(25,28,q),t,.02)
    return u
def c_quiet():
    W_((.05,.045,.05),.5);salon();m=Mona((0,2.40,1.95),k=1.25,var='d');light((-2.5,-1.5,3.5),(0,2.2,1.9),330,.6,WARM);light((2.8,.2,3),(0,2.2,1.9),200,.6,COOL);spot((0,2.4,1.9),300,b=.15);g=person('guard',(1.12,1.2,0),-.3,'flat');v=person('crowd',(-1.9,1.2,0),pi*.55,'flat',seed=5);box((1.12,1.4,.42),(.6,.5,.07),mat('wains'));[box((1.12+a*.25,1.4+b*.2,.2),(.06,.06,.4),mat('wains'),bev=.005) for a in(-1,1) for b in(-1,1)]
    z=[text('Z',(0,0,0),.2,mat('zz',(.6,.8,1),.4,emit=1.2),ext=.01) for _ in range(3)]
    def u(p,t):
        m.set('d' if t<1.3 else 'r');g.pose(lid=1,head=(.28+.05*sin(t*2),0,.1),la=(.3,.1),ra=(.3,.1),le=.9,re=.9);g.idle(t)
        for i,o in enumerate(z): q=(t*.45+i/3)%1;o.location=(.95-.15*q+.05*sin(q*9),.8,2.1+.8*q);o.scale=(.4+.9*q,)*3
        v.root.location.x=-1.9-.9*max(0,t-.4);v.walk(t,1.2,.4,lid=.4);camh(mix((-1.0,-2.9,1.2),(.2,-2.7,1.6),ease(p)),(.25,2.0,1.75),28,t,.012)
    return u
# ================= Peruggia
def shop():
    W_((.06,.05,.05),.5);wl=mat('swall',(.16,.12,.09),.9,noise=3);wd=mat('wood',(.22,.09,.035),.35,noise=3);box((0,2.2,3),(10,.1,6),wl);floor((.10,.06,.035),.5);box((0,-.35,.78),(2.8,.9,.08),wd);[box((x,-.35,.37),(.14,.7,.74),wd) for x in(-1.2,1.2)]
    box((1.35,2.1,2.5),(1.2,.06,1.5),mat('win',(.35,.55,1),.4,emit=1.6));box((1.35,2.05,2.5),(.05,.08,1.5),wd);box((1.35,2.05,2.5),(1.2,.08,.05),wd)
    for i in range(6): x=-2.1+i*.36;cap((x,2.1,2.5),(x,2.1,2.05-.08*(i%2)),.022,wd);box((x,2.1,2.52),(.2 if i%2 else .07,.06,.1),STEEL(),bev=.01)
def v_shop():
    shop();c=person('per',(0,.35,0),0,'smirk');ham=emp((0,-.02,-.32),c.elb[1]);cap((0,.02,0),(0,-.42,0),.022,mat('wood'),ham);box((0,-.42,0),(.08,.09,.24),STEEL(),ham,bev=.012);fr=emp((0,-.45,.90),None,(-pi/2+.12,0,0));frame(.55,.7,fr,.09)
    light((-1.5,-2.4,3),(0,.2,1.5),230,.35,WARM);light((1.6,1.6,2.8),(0,.2,1.5),200,.5,COOL);light((-.3,-.6,2.9),(0,0,1),40,.2,WARM)
    def u(p,t):
        h=max(0,sin(t*8.5))**.7;c.pose(la=(.8,.0),le=.7,ra=(.75+.75*h,.05),re=.9+.4*h,head=(.16,0,.05*sin(t)),look=(.1,-.7),lid=.15,brow=-.1);c.idle(t);camh(mix((1.5,-3.3,1.2),(.55,-2.8,1.6),ease(p)),(0,.1,1.4),32,t,.012,2.4,focus=(0,0,1.6))
    return u
def v_face():
    shop();c=person('per',(0,.35,0),0,'smirk');light((-1.7,-1.9,2.4),(0,.3,1.6),130,.35,WARM);rim(170,(0,.35,1.6));q0=text('?',(9,0,0),.1,mat('iron'))
    def u(p,t): a=ease((t-.45)*3);c.pose(lid=.15+.25*a,brow=-.1-.2*a,look=(-.8*(1-a),0),head=(.04,.06*a,-.3*(1-a)));c.live(t);camh((.12,mix(-1.6,-1.15,ease(p)),1.58),(0,.3,1.62),40,t,.008,1.8,focus=(0,.05,1.6))
    return u
def v_case():
    W_((.05,.045,.05),.5);salon();m=Mona((0,2.46,1.7),k=1.35,glass=True,var='l');c=person('per',(-.62,1.25,0),pi-.7,'smirk');light((-2.2,-1.2,3.2),(-.3,2,1.7),260,.5,WARM);light((2.4,.2,3),(0,2,1.7),150,.5,COOL);spot((0,2.4,1.7),350,b=.2);dv=emp((0,0,0));cap((0,0,0),(0,-.2,0),.03,mat('red9',(.7,.05,.03),.4),dv);cap((0,0,0),(0,.18,0),.01,STEEL(),dv)
    def u(p,t):
        q=ease(t/.75);m.g.location=(0,-1.0*(1-q),0);m.set('r' if t<1.1 else('l' if t<1.9 else 'n'));c.pose(ra=(1.55,.12),re=.25,la=(1.2,.1),le=.5,head=(0,0,-.1),look=(.4,.1));c.idle(t);h=hold(c,1,(0,-.05,-.36));dv.location=h;dv.rotation_euler=(0,t*12,-.4);camh(mix((1.75,-1.5,1.2),(.9,-1.0,1.7),ease(p)),(-.22,2.1,1.6),29,t,.012)
    return u
def v_know():
    W_((.02,.03,.07),.6);box((0,4,2),(16,.1,12),mat('bpw',(.015,.05,.15),.8));gm=mat('grd',(.10,.35,.8),.5,emit=.35);[box((x*.6,3.93,2),(.008,.01,9),gm,bev=0) for x in range(-7,8)];[box((0,3.93,z*.6),(12,.01,.008),gm,bev=0) for z in range(0,9)]
    m=Mona((0,0,1.6),k=1.35,glass=True);H=hooks(0,.35,1.6,1.35);wl=box((0,.55,1.6),(1.7,.08,2.0),mat('wallr',(.26,.035,.03),.85));light((-2.4,-3,3.4),(0,0,1.6),300,.6,WARM);light((2.6,-1,2.6),(0,0,1.6),220,.6,COOL);light((0,2.5,4),(0,0,1.6),200,.6,COOL)
    pv=emp((0,0,1.6));[setattr(o,'parent',pv) for o in H+[wl,m.e]];[setattr(o,'location',(o.location.x,o.location.y,o.location.z-1.6)) for o in H+[wl,m.e]]
    def u(p,t):
        q=ease((t-.05)/.75);m.g.location.y=-1.15*q;m.f.location.y=-.55*q;m.p.location.y=0;[setattr(h.location,'y',.35+.30*q) for h in H];wl.location.y=.55+.75*q;pv.rotation_euler=(0,0,mix(-.1,.8,ease(t/1.2)));m.set('n' if t<1.5 else 'r');camh((0,-5.2+.5*p,2.0),(0,0,1.6),34,t,.01)
    return u
# ================= the job
def g_closed():
    W_((.03,.04,.09),.5);salon(w=11);m=Mona((0,2.40,1.95),k=1.25,var='l');rope(1.2);light((-3.6,-.5,4.2),(.2,1.8,.4),900,.6,(.45,.6,1));beam((-3.4,.8,4.8),(.4,1.6,.1),.9,(.5,.65,1),.5);beam((-2.2,.8,4.8),(1.6,1.6,.1),.9,(.5,.65,1),.35);light((2,-1,2),(0,2.4,1.9),60,.4,WARM);r=random.Random(2);D=[sph((r.uniform(-1.6,1.6),r.uniform(-.8,1.6),r.uniform(.4,3)),.008,mat('dust',(.8,.9,1),.5,emit=2),seg=6) for _ in range(40)];z0=[o.location.z for o in D]
    s=emp((0,-.35,2.35));box((0,0,0),(.86,.05,.42),mat('sgw',(.09,.045,.02),.5),s,bev=.02);text('CLOSED',(0,-.03,0),.165,mat('sgt',(1,.62,.18),.3,emit=.8),s,ext=.006);[cap((d*.3,0,.2),(0,0,.75),.008,mat('iron',(.10,.10,.11),.35,.8),s) for d in(-1,1)]
    def u(p,t):
        s.rotation_euler=(0,.10*math.exp(-t*.8)*cos(t*5),.12*sin(t*2));[setattr(o.location,'z',z+.06*sin(t+i)) for i,(o,z) in enumerate(zip(D,z0))];m.set('l' if t<1.0 else('r' if t<1.8 else 'o'));camh(mix((.5,-3.7,1.9),(-.15,-2.6,1.95),ease(p)),mix((0,.5,2.1),(0,2,1.95),ease(p)),29,t,.012)
    return u
def g_smock():
    W_((.03,.04,.08),.5);wl=mat('hal',(.20,.17,.15),.8);floor((.10,.09,.085),.12);[box((s*1.9,2,2.5),(.2,14,5),wl) for s in(-1,1)];box((0,8,2.5),(4,.2,5),wl);[box((s*1.72,-2+i*1.9,1.8),(.16,.3,3.6),mat('pil',(.42,.38,.33),.6)) for i in range(5) for s in(-1,1)]
    for i in range(5): beam((-1.7,-1.1+i*1.9,3.6),(.7,-1.1+i*1.9,0),.45,(.6,.72,1),.4)
    light((0,6.8,3.4),(0,2,1),500,.7,(.5,.65,1));light((-1.4,-2.6,2.2),(0,.5,1.5),0,.4,WARM);k=light((-1.2,-1,2.6),(0,1,1.5),170,.4,WARM);c=person('smock',(0,3.6,0),0,'flat');box((0,2,4.9),(4,14,.2),wl);oth=[person('staff',(x,y,0),0,'flat',seed=i) for i,(x,y) in enumerate(((-.95,5.2),(1.0,5.7)))]
    def u(p,t):
        y=3.6-t*1.05;c.root.location.y=y;c.walk(t,1.55,.45,lid=.22,brow=-.15,look=((-.8 if t<.9 else .8 if t<1.7 else 0),0),head=(.03,0,(-.2 if t<.9 else .2 if t<1.7 else 0)));k.location.y=y-2.2;aim(k,(0,y,1.5));c.mouth('flat' if t<1.7 else 'smirk')
        for i,o in enumerate(oth): o.root.location.y=o.loc[1]-t*.55;o.walk(t+.4*i,1.2,.35,lid=.3)
        camh((mix(-.7,.15,ease(p)),y-mix(2.7,1.9,ease(p)),mix(.5,1.45,ease(p))),(0,y,1.42),29,t,.018)
    return u
def g_lift():
    W_((.03,.035,.06),.5);salon();m=Mona((0,2.40,1.75),k=1.25,var='o');H=hooks(0,2.57,1.75,1.25);c=person('smock',(0,1.45,0),pi,'smirk');L,B=spot((0,2.4,1.8),700,b=.25);light((-2.4,.3,2.6),(0,2.2,1.7),150,.4,WARM);light((2.4,.5,2.6),(0,2,1.7),170,.5,COOL)
    def u(p,t):
        a=1;q=ease((t-.05)/.8);m.e.location=(0,2.40-.42*q,1.75+.20*min(1,q*2)-.25*max(0,q-.5)*2);m.e.rotation_euler=(.10*q,0,0);m.set('o' if t<.7 else 'l');c.root.location.y=1.45-.35*q;c.pose(la=(1.55+.1*a,-.05),ra=(1.55+.1*a,-.05),le=.15,re=.15,head=(-.1,0,0));c.idle(t);camh(mix((1.9,.35,2.1),(1.45,-.45,1.75),ease(p)),(0,2.1,1.72),27,t,.012+.012*q)
    return u
def steps(n=9,y0=.2,w=3.2):
    st=mat('stone',(.34,.31,.28),.7,noise=5)
    for i in range(n): box((0,y0+i*.36,.09+i*.18),(w,.4,.18),st,bev=.015);box((0,y0+1.7+i*.18,.05+i*.09),(w,3.2-i*.36,.18),st,bev=0) if 0 else None
    for i in range(n): box((0,y0+i*.36+.2,i*.09),(w,.36,.18*i+.01),st,bev=0)
    return st
def s_strip():
    W_((.03,.035,.06),.5);st=steps();box((0,-3,-.05),(10,6.2,.1),st);[box((s*1.75,1.5,3),(.3,8,6),mat('stw',(.24,.21,.19),.85,noise=3)) for s in(-1,1)];box((0,3.8,4),(4,.2,8),mat('stw'));c=person('smock',(0,.15,.36),0,'flat');m=Mona((0,-.62,.95),k=.95,glass=True,var='o');gl=m.g;fr=m.f;light((-1.3,-2.6,3.2),(0,-.3,1.2),200,.3,WARM);light((1.2,2.4,4.4),(0,0,1.4),260,.5,COOL);beam((1.1,2.4,5),(-.2,-.4,.2),.9,(.5,.65,1),.4)
    [setattr(l.rotation_euler,'x',-1.35) for l in c.leg];c.root.location.z=-.02+.18
    def u(p,t):
        a=ease((t-.15)/.4);b=ease((t-.95)/.4);gl.location=(1.25*a,-.15*a,-.15*a-.75*a*a);gl.rotation_euler=(0,1.2*a,.3*a);fr.location=(-1.3*b,-.2*b,.2*sin(pi*b)-.8*b*b);fr.rotation_euler=(0,-1.3*b,0);m.set('r' if a<.5 else('l' if b<.6 else 'n'))
        c.pose(la=(.95+.4*sin(pi*b),.2+.35*b*(1-b)*4),ra=(.95+.4*sin(pi*a),.2+.35*a*(1-a)*4),le=.45,re=.45,head=(.2,0,.1*sin(t*3)),look=(.5*sin(t*4),-.6),brow=-.2);c.idle(t);camh(mix((.9,-3.3,.7),(.2,-2.9,1.3),ease(p)),(0,-.3,1.1),31,t,.014+.03*math.exp(-abs(t-.6)*9)+.03*math.exp(-abs(t-1.4)*9))
    return u
def doorset(y=2):
    wl=mat('stw',(.24,.21,.19),.85,noise=3);wd=mat('odoor',(.10,.12,.09),.5)
    for s in(-1,1): box((s*3.4,y,3),(5.4,.3,6),wl)
    box((0,y,4.4),(1.5,.3,3.3),wl);h=emp((-.68,y,0));box((.68,0,1.36),(1.34,.12,2.7),wd,h,bev=.02);[box((.68,-.07,z),(1.0,.03,.95),wd,h,bev=.03) for z in(.75,1.95)];kn=emp((1.2,-.10,1.25),h);box((0,.03,0),(.13,.03,.34),G(),kn,bev=.01);cyl((0,-.05,0),.025,.12,G(),kn,(pi/2,0,0));kb=sph((0,-.12,.02),(.065,.05,.065),G(),kn);box((0,.012,-.10),(.022,.02,.055),mat('pup',(.004,)*3,.05),kn,bev=0);floor((.07,.065,.06),.25);return h,kn
def d_locked():
    W_((.03,.035,.06),.5);h,kn=doorset();light((-1.4,-.4,2.6),(.4,1.9,1.3),150,.25,WARM);light((1.8,.4,2.4),(.4,1.9,1.3),130,.4,COOL);r=light((.5,1.2,2.2),(.5,1.9,1.2),20,.1,(1,.05,.03),'POINT');hd=emp((0,-.13,.02),kn);sph((0,-.02,0),(.085,.075,.085),mat('skin',(.86,.50,.34),.45),hd);cap((-.05,-.05,-.05),(-1.0,-.42,-.75),.075,mat('smockm',(.80,.79,.74),.8),hd);cap((0,-.14,.02),(-.26,-.14,.02),.032,G(),kn);sph((-.26,-.14,.02),.045,G(),kn,seg=16);hd.location=(-.16,-.14,0)
    def u(p,t):
        s=(sin(t*32)*.35)*(1 if .25<t<.85 or 1.05<t<1.65 else 0);kn.rotation_euler=(0,s,0);h.rotation_euler.z=.012*abs(s)*3;camh(mix((-.35,.15,1.65),(.25,.75,1.35),ease(p)),(.5,1.85,1.27),34,t,.01+.02*abs(s),2.5,focus=(.5,1.8,1.27))
    return u
def d_sweat():
    W_((.03,.035,.06),.5);doorset(1.6);c=person('smock',(0,0,0),0,'flat');k=light((-1.2,-6.0,1.9),(0,1.2,1.6),1500,.06,(1,.78,.5),'SPOT',.6);light((-1.6,-1.6,2.2),(0,0,1.6),42,.3,WARM);rim(170);oc=person('plumber',(-1.9,-4.0,0),pi,'flat');sw=mat('sweat',(.75,.9,1),.02,.2,.2);dr=sph((-.24,-.3,.5),(.02,.014,.03),sw,c.head);sh=emp((1.3,-1.5,0))
    def u(p,t):
        q=ease((t-.45)*5);oc.root.location=(mix(-2.6,-.95,ease(t/1.3)),-4.0,0);oc.walk(t,1.6,.4);c.mouth('open' if t>.6 else 'flat');c.pose(lid=.15*(1-q),browz=.04*q,brow=.25*q-.1,look=(mix(-.2,.95,q),.1),head=(0,0,.35*q));c.live(t);zz=.53-.2*p;dr.location=(-.27,-.325*math.sqrt(max(0,1-(.27/.35)**2-((zz-.36)/.37)**2)),zz);camh((-.05,mix(-1.9,-1.25,ease(p)),1.55),(0,0,1.62),41,t,.01,1.8,roll=.06*q,focus=(0,-.3,1.6))
    return u
def d_plumber():
    W_((.03,.035,.06),.5);doorset(2.6);c=person('smock',(-.75,1.3,0),.55,'grin');m=person('plumber',(2.6,.4,0),-1.2,'smirk');light((-1.8,-2.2,2.8),(0,1,1.5),210,.4,WARM);light((2.4,.2,3),(.4,1,1.5),220,.5,COOL);w=Mona((0,0,0),k=.72,fr=False,var='o');tb=emp((0,-.03,-.42),m.elb[1]);box((0,0,-.07),(.2,.42,.2),mat('tbx',(.6,.05,.03),.4),tb);tor((0,0,.05),.09,.015,STEEL(),tb,(0,pi/2,0))
    ex=text('!',(9,9,9),.45,mat('gq2',(1,.45,.02),.25,emit=1.2),ext=.03)
    def u(p,t):
        a=ease(t/1.05);m.root.location.x=mix(2.7,.62,a);m.root.location.y=mix(.3,.95,a)
        if a<.98: m.walk(t,1.7,.45,la=None or(.3*sin(t*10),.15),ra=(.1,.15),re=.1)
        else: m.pose(la=(2.3,.2),le=1.0,ra=(.1,.15),re=.05,head=(0,.08,-.2),look=(-.6,0));m.idle(t)
        m.root.rotation_euler.z=-1.2+.45*a;c.pose(la=(.75,.1),ra=(.75,.1),le=1.0,re=1.0,browz=.03,brow=.15,look=(.8,0),head=(0,0,.25));c.idle(1.);w.e.location=(-1.02,1.68,.98);w.e.rotation_euler=(.1,0,.55);hid(w.e,False);w.set('r');camh(mix((.5,-2.9,1.2),(0,-2.35,1.5),ease(p)),(-.02,1.1,1.42),30,t,.014)
    return u
def d_open():
    W_((.03,.035,.06),.5);h,kn=doorset();box((0,6,3),(12,.1,8),mat('day',(1,.80,.50),.8,emit=1.3));m=person('plumber',(-.95,1.1,0),pi-.6,'grin');c=person('smock',(.55,.3,0),pi,'smirk');L=light((0,4.6,2.6),(0,0,.8),0,.5,(1,.78,.48));B=beam((0,2.6,2.2),(0,-2.6,.4),1.5,(1,.8,.5),.6,.6);light((-2,-2,2.6),(0,1,1.4),110,.4,WARM);light((2.3,-.6,2.4),(.4,.4,1.4),110,.4,COOL)
    def u(p,t):
        o=ease((t-.15)/.75);h.rotation_euler.z=1.85*o;L.data.energy=1500*o;bset(B,o);m.pose(la=(.2,.1),ra=(1.4-.7*o,.3),re=.3,head=(0,0,.35),look=(.5,0));m.idle(t);q=max(0,t-.85);c.root.location=(.55-.45*ease(q),.3+q*1.1,0);c.walk(t,1.6,.45*min(1,q*4),lean=0) if q>0 else c.idle(t);camh(mix((.7,-3.3,.75),(.1,-2.6,1.3),ease(p)),(0,1.5,1.4),29,t,.014)
    return u
def wrapped(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;box((0,0,0),(.66,.09,.92),mat('cloth',(.72,.68,.58),.9,noise=6),e,bev=.03);[box((0,0,z),(.68,.10,.02),mat('strg',(.25,.12,.04),.8),e,bev=.003) for z in(-.2,.2)];box((0,0,0),(.02,.10,.94),mat('strg'),e,bev=.003);return e
def d_street():
    W_((.35,.45,.75),.75,(1,.62,.35));louvre(5,.0);clouds(20,9,6);cobble((.12,.115,.12));c=person('smock',(0,1.6,0),0,'grin');w=wrapped((0,0,0),.95);light((-5,-3,6),(0,1,1),900,2,(1,.78,.5));light((4,5,5),(0,1,1.4),700,1.5,(.5,.65,1));A=[person('crowd',(x,y,0),rz,'smirk',.9,seed=20+i) for i,(x,y,rz) in enumerate(((-2.0,2.8,pi/2),(2.1,3.2,-pi/2),(-1.4,3.9,1.4)))];g=person('guard',(1.35,4.0,0),.3,'smirk');lamp(-1.7,.8,3);lamp(1.8,2.4,3)
    pg=[sph((r1,-.2+.4*i,.05),(.08,.12,.08),mat('pgn',(.35,.37,.42),.7),seg=12) for i,r1 in enumerate((-.8,.9,.6,-1.1))]
    def u(p,t):
        y=1.6-t*.95;c.root.location.y=y;c.walk(t,1.6,.45,la=(.35,.1),le=.5,ra=(.35*sin(t*10),.15),lid=.25,brow=-.15,look=(.7*sin(t*3),0));h=hold(c,0,(-.02,-.10,-.10));w.location=(h.x-.10,h.y-.12,h.z+.02);w.rotation_euler=(0,.06*sin(t*10),.35)
        for i,a in enumerate(A): a.root.location.x=a.loc[0]+(-1 if i==1 else 1)*t*.45;a.walk(t+i*.3,1.3,.4)
        for i,o in enumerate(pg): q=max(0,t-.3-.1*i);o.location=(o.location.x if t>.05 else o.location.x,-.2+.4*i,.05+2.2*q*q+.05*sin(t*40)*(q>0))
        g.pose(la=(2.4,.3),le=.8+.3*sin(t*9),head=(0,.05,0));g.idle(t);camh((mix(.9,-.35,ease(p)),y-mix(3.2,2.7,ease(p)),mix(.35,1.25,ease(p))),(0,y,1.35),28,t,.02)
    return u
# ================= discovered
def empties(k=1.25,z=1.95): hooks(0,2.57,z,k);box((0,2.597,z),(.76*k,.004,1.02*k),mat('pale',(.40,.08,.07),.85),bev=0)
def easel(e):
    wd=mat('wood',(.22,.09,.035),.35,noise=3);[cap((d*.28,.06,0),(d*.06,.0,1.7),.022,wd,e) for d in(-1,1)];cap((0,.55,0),(0,.02,1.6),.022,wd,e);box((0,-.05,.78),(.7,.08,.04),wd,e)
def n_painter():
    W_((.05,.045,.05),.5);salon();empties();rope(1.2);light((-2.4,-1.4,3.4),(0,1.6,1.7),260,.5,WARM);light((2.8,.2,3),(0,1.8,1.7),200,.5,COOL);L,B=spot((0,2.4,1.9),800,b=.3);e=emp((1.05,-.35,0),None,(0,0,.4));easel(e);box((0,-.07,1.15),(.52,.03,.7),mat('cnv',(.88,.85,.76),.8),e,bev=.005);c=person('painter',(-.35,-.15,0),pi,'smirk');br=emp((0,-.05,-.36),c.elb[0]);cap((0,.05,0),(0,-.28,.05),.012,mat('wood'),br);sph((0,-.31,.055),(.02,.04,.02),mat('red9',(.7,.05,.03),.4),br,seg=10);pal=emp((0,-.1,-.36),c.elb[1]);cyl((0,0,0),.2,.02,mat('pal',(.45,.22,.08),.5),pal);[sph((.12*cos(i),.12*sin(i),.015),.03,mat('sp%d'%(i%3),[(.9,.6,.05),(.8,.05,.05),(.05,.5,.3)][i%3],.5),pal,seg=10) for i in range(5)]
    def u(p,t):
        q=ease((t-.75)*5);c.root.rotation_euler.z=pi-2.55*ease((t-.9)*3.4);z=ease((t-.9)*3.2);c.mouth('open');c.pose(la=(1.0+.5*q,.15+.4*q),ra=(1.0+.5*q,.15+.4*q),le=.6,re=.6,head=(-.08,0,0),browz=.045,brow=.2,look=(.2*z,.1));c.live(t);c.wide(1.1);camh(mix((-1.3,-2.2,1.2),(-.55,-2.3,1.6),ease(p)),mix((0,1.8,1.7),(-.2,.6,1.65),z),29,t,.012)
    return u
def n_guards():
    W_((.05,.045,.05),.5);salon();empties();light((-2.2,-1.8,3),(0,.8,1.5),260,.5,WARM);light((2.8,.6,3),(0,1,1.5),200,.5,COOL);spot((0,2.4,1.9),500,b=.2);a=person('guard',(-.55,.7,0),.2,'smirk');b=person('guard',(.55,.8,0),-.2,'flat',.94);cl=emp((0,1.0,2.75));cr=box((0,0,0),(1.25,.05,.8),mat('bub',(.92,.92,.95),.6,emit=.5),cl,bev=.12);[sph((-.1-.12*i,-.0,-.5-.14*i),.07-.02*i,mat('bub'),cl,seg=16) for i in range(2)]
    k=mat('pup',(.004,)*3,.05);box((.18,-.06,.03),(.42,.06,.32),k,cl,bev=.04);cyl((.18,-.10,.03),.11,.08,STEEL(),cl,(pi/2,0,0));cyl((.18,-.15,.03),.075,.03,mat('lens2',(.05,.09,.3),.05,.4),cl,(pi/2,0,0));box((.18,-.06,.22),(.14,.05,.07),k,cl,bev=.01);mm=Mona((-.38,-.05,0),cl,k=.52,var='w')
    def u(p,t):
        s=ease((t-1.1)*5);cl.scale=(max(.001,s*(1+.2*max(0,1-abs((t-1.3)*7)))),)*3;h=ease((t-.15)*4)*(1-ease((t-1.6)*3));a.pose(la=(.55*h,.35*h+.1),ra=(.55*h,.35*h+.1),le=1.5*h+.2,re=1.5*h+.2,head=(0,.12*sin(t*3),.2),look=(.5,.1),browz=.03*h,lid=.2);b.pose(la=(.2,.1),ra=(2.3,.15),re=1.5,head=(0,-.1,-.25),look=(-.5,.6),lid=.25);a.idle(t);b.idle(t);camh(mix((.5,-3.0,1.1),(-.1,-2.4,1.65),ease(p)),(0,.9,1.78),29,t,.012)
    return u
def n_isnt():
    W_((.02,.02,.035),.5);salon();empties();L,B=spot((0,2.4,1.9),900,b=.4);light((2.8,.2,2.2),(0,2.4,1.9),70,.4,COOL)
    def u(p,t): k=flick(t*2) if t>.5 else 1;L.data.energy=900*k;bset(B,k);q=ease(t/1.1);camh((0,mix(-.9,1.0,q),1.95),(0,2.5,1.95),mix(24,30,q),t,.008,roll=.05*q)
    return u
def r_shut():
    W_((.10,.13,.30),.8,(.35,.35,.5));louvre(2.5,.0);clouds(18,8,5,(.4,.42,.6));cobble();gt=mat('iron',(.10,.10,.11),.35,.8);L=emp((-1.5,.6,0));R=emp((1.5,.6,0))
    for e,s in((L,1),(R,-1)):
        [cyl((s*(.1+i*.18),0,1.15),.022,2.3+.12*sin(i*.45),gt,e,v=12) for i in range(8)];[sph((s*(.1+i*.18),0,2.34+.06*sin(i*.45)),(.03,.03,.07),G(),e,seg=10) for i in range(8)];[box((s*.73,0,z),(1.45,.04,.05),gt,e,bev=.005) for z in(.25,1.9)]
    [box((s*1.72,.6,1.35),(.38,.4,2.7),mat('lst'),None) for s in(-1,1)];[sph((s*1.72,.6,2.85),.2,mat('lst'),seg=20) for s in(-1,1)];sg=emp((0,.5,1.25));box((0,0,0),(1.15,.05,.42),mat('sgw',(.09,.045,.02),.5),sg,bev=.02);text('CLOSED',(0,-.03,0),.21,mat('sgt',(1,.62,.18),.3,emit=.8),sg,ext=.006);g=[person('guard',(s*.95,-.1,0),-s*.2,'flat') for s in(-1,1)];light((-3,-4,4),(0,.6,1.3),420,.8,(1,.75,.5));light((3,1.8,3.5),(0,.5,1.4),350,.6,COOL)
    def u(p,t):
        q=min(1,(t/.42))**2;L.rotation_euler.z=1.5*(1-q);R.rotation_euler.z=-1.5*(1-q);hid(sg,t<.55);sg.rotation_euler.y=.15*math.exp(-max(0,t-.55)*3)*cos(t*14);[(c.pose(la=(.1,.1),ra=(1.6,.0),re=1.9,lid=.2,brow=-.25),c.idle(t)) for c in g];camh(mix((0,-3.0,.7),(0,-4.0,1.4),ease(p)),(0,.6,1.45),29,t,.012+.07*math.exp(-abs(t-.42)*9))
    return u
def r_queue():
    W_((.35,.45,.75),.75,(1,.68,.42));louvre(6,.0);clouds(20,9,6);cobble((.13,.125,.13));Q=[]
    for i in range(17): x=-.35+sin(i*.62)*.85;Q.append(person('crowd',(x+.1,-1.5+i*.40,0),pi+.5*sin(i*2.1),['smirk','open','flat','grin'][i%4],.72,seed=40+i))
    for i in range(3): Q.append(person('crowd',(1.35+.12*i,-.6+1.3*i,0),pi-.5,'open',.72,seed=80+i))
    light((-5,-4,7),(0,1,1),1000,2,(1,.8,.55));light((5,6,5),(0,2,1),900,2,(.5,.65,1));lamp(-2.2,2.0,3);lamp(2.4,3.6,3)
    def u(p,t):
        for i,c in enumerate(Q): j=max(0,sin(t*5+i*1.7));c.pose(la=(.3,.2),ra=(.3+1.9*(i%5==0),.2),head=(-.05,.06*sin(t*2+i),.5*sin(t*1.1+i)));c.root.location.z=.05*j*(i%3==0);c.idle(t)
        camh(mix((1.3,-4.4,.7),(-.3,-5.4,3.3),ease(p)),mix((.1,0,1.0),(0,2.4,.9),ease(p)),27,t,.02)
    return u
def r_stare():
    # seen from the wall: the crowd staring at nothing
    W_((.05,.045,.05),.5);floor((.13,.06,.025),.22);box((0,-6,3),(12,.1,8),mat('wallr',(.26,.035,.03),.85));e=emp((-2.6,-5.9,2.7),None,(0,0,pi));Q=[]
    for i in range(12): r=i//4;Q.append(person('crowd',((i%4-1.5)*.82+.35*(r%2)-.17,-1.0-r*.72,.16*r),pi,['open','flat','open','smirk'][i%4],.95,seed=60+i))
    H=hooks(0,.72,1.55,.95);[setattr(h.rotation_euler,'z',pi) for h in H];rope(.05,1.3);light((-2,1.8,3.4),(0,-1.4,1.5),420,.5,WARM);light((2.4,1.2,2.6),(0,-1.4,1.5),130,.5,(.7,.8,1));light((0,-5,4),(0,-1.5,1.6),500,.8,COOL)
    def u(p,t):
        for i,c in enumerate(Q): c.pose(la=(.3,.12),ra=(.3,.12),le=.6,re=.6,head=(-.05,.12*sin(i*2.3)*ease((t-.5)*2),.10*sin(i)),look=(0,.2),browz=.03);c.idle(t);c.wide(1.08)
        camh((mix(.25,0,p),mix(2.6,3.2,ease(p)),1.6),(0,-1.2,1.55),30,t,.01)
    return u
# ================= suspects
def p_picasso():
    W_((.03,.035,.06),.5);box((0,3,3),(12,.1,8),mat('pol',(.09,.11,.12),.85,noise=3));floor((.06,.055,.05),.3);wd=mat('wood',(.22,.09,.035),.35,noise=3);box((0,-.25,.78),(2.3,.8,.07),wd);[box((x,-.25,.37),(.12,.6,.74),wd) for x in(-1,1)];c=person('picasso',(0,.45,0),0,'open');g=person('guard',(1.15,.9,0),-.7,'flat');cyl((0,.1,3.55),.32,.22,mat('shd',(.03,.12,.07),.4),r2=.08);cyl((0,.1,4.6),.012,2,mat('iron',(.10,.10,.11),.35,.8));sph((0,.1,3.43),.09,mat('blb',(1,.8,.45),.4,emit=8));L=light((0,-.1,3.4),(0,.2,1),520,.12,(1,.80,.5),'SPOT',1.25);B=beam((0,.1,3.45),(0,.25,.6),1.15,k=.35);light((2.4,2,2.6),(0,.4,1.5),200,.5,COOL);light((-1.8,-2.4,2.0),(0,.4,1.5),140,.25,WARM)
    pt=emp((-.72,-.35,1.13),None,(-.25,0,.25));plane('land1',.42,.32,pt);frame(.42,.32,pt,.04)
    n=text('PABLO PICASSO',(.02,-.55,.90),.125,mat('sgt',(1,.62,.18),.3,emit=.8),ext=.006)
    def u(p,t):
        s=.05*sin(t*1.7);L.location.x=s*3;B.location.x=s*3;q=t>2.15;c.mouth('open' if not q else 'smirk');sh=sin(t*13)*.28*(0<t-1.9<1.2);c.pose(la=(.85,.35),ra=(.85,.35),le=1.4,re=1.4,browz=.04*(not q),brow=.25*(not q),lid=.0 if not q else .25,look=(.4*sin(t*4)*(not q),0),head=(0,0,sh));c.live(t);g.pose(ra=(1.5,.2) if t<2.1 else (1.9,-.25),re=.2+.15*sin(t*10) if t<2.1 else 2.0,la=(.2,.1),brow=-.35,lid=.15,head=(.05,0,-.1));g.idle(t);z=ease((t-1.1)*3);camh(mix((-.9,-3.6,1.15),(.05,-2.3,1.5),max(z,.35*ease(t))),(mix(.12,0,z),.4,mix(1.45,1.6,z)),31,t,.012)
    return u
def flat():
    W_((.04,.04,.06),.5);wl=mat('apw',(.20,.18,.11),.9,noise=2);box((0,2.6,3),(9,.1,6),wl);floor((.12,.065,.03),.4);wd=mat('wood',(.22,.09,.035),.35,noise=3)
    box((-.2,2.48,2.45),(1.1,.22,.05),wd);[lathe([(.05,0),(.07,.08),(.06,.2),(.025,.26),(.03,.32)],mat('btl%d'%(i%3),[(.05,.25,.12),(.35,.16,.04),(.1,.2,.4)][i%3],.12,.1),None,18,loc=(-.6+i*.17,2.45,2.48)) for i in range(4)];[box((.18+i*.07,2.46,2.60+.01*(i%2)),(.055,.15,.24),mat('bk%d'%(i%3),[(.5,.08,.05),(.06,.2,.35),(.6,.4,.1)][i%3],.6),bev=.004) for i in range(4)]
    cyl((0,.5,.006),1.15,.012,mat('rug',(.33,.05,.04),.95,noise=6),v=48);tor((0,.5,.012),1.05,.02,mat('rug2',(.6,.42,.16),.9));cyl((-2.6,2.2,2.2),.09,4.4,mat('iron',(.10,.10,.11),.35,.8));box((-.2,2.53,1.5),(.62,.04,.45),mat('wood'));plane('land3',.54,.37,emp((-.2,2.505,1.5)))
    for i in range(3): cap((.75+i*.17,2.5,1.75),(.75+i*.17,2.42,1.78),.012,G())
    sph((.92,2.42,1.45),(.16,.08,.36),mat('coat',(.10,.10,.13),.85))
    box((-1.75,1.6,.35),(1.3,1.9,.25),wd);box((-1.75,1.6,.55),(1.25,1.85,.2),mat('mtr',(.62,.58,.48),.9));sph((-1.75,2.25,.72),(.42,.22,.12),mat('white',(.9,.9,.9),.5));box((1.55,2.5,2.35),(1.0,.06,1.3),mat('nwin',(.08,.14,.35),.2,emit=.8));box((1.55,2.46,2.35),(.05,.06,1.3),wd);box((1.55,2.46,2.35),(1.0,.06,.05),wd)
def trunk(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;b=mat('trk',(.23,.11,.04),.5,noise=5);s=mat('trs',(.55,.36,.12),.3,.8);box((0,0,.30),(1.25,.72,.05),b,e) if 0 else None
    for y in(-.35,.35): box((0,y,.30),(1.25,.05,.6),b,e)
    for x in(-.6,.6): box((x,0,.30),(.05,.7,.6),b,e)
    box((0,0,.03),(1.2,.7,.05),b,e);h=emp((0,.36,.60),e);box((0,-.36,.07),(1.27,.76,.14),b,h,bev=.05);[box((x,-.36,.07),(.07,.78,.155),s,h,bev=.02) for x in(-.42,.42)];[box((x,-.38,.30),(.07,.03,.6),s,e,bev=.005) for x in(-.42,.42)];[box((x,-.375,z),(.1,.04,.1),s,e,bev=.01) for x in(-.59,.59) for z in(.07,.54)];box((0,-.76,.03),(.14,.04,.17),s,h,bev=.01);return e,h
def a_police():
    flat();c=person('per',(-.45,.85,0),.25,'smirk');g=person('guard',(.75,.55,0),-.9,'flat');nb=emp((0,-.12,-.33),g.elb[0]);box((0,0,0),(.2,.26,.02),mat('white'),nb);cap((0,.05,-.02),(.02,-.12,.12),.01,mat('red9',(.7,.05,.03),.4),nb);trunk((.35,1.75,0),.95);light((-1.8,-2.3,3),(0,.7,1.5),210,.4,WARM);light((2.2,1.8,3),(0,.8,1.5),200,.5,COOL);light((0,.2,3.3),(.2,1.4,.5),60,.2,WARM);cyl((0,.6,3.3),.26,.16,mat('shd',(.03,.12,.07),.4),r2=.08);cyl((0,.6,4.4),.012,2.1,mat('iron',(.10,.10,.11),.35,.8))
    def u(p,t):
        g.pose(la=(.95,.0),le=1.0,ra=(.9+.05*sin(t*16),-.1),re=1.15,head=(.12+.1*(t>1.6),0,-.1),look=(-.3,-.5),lid=.2,brow=-.2);g.idle(t);q=ease((t-1.5)*3);c.pose(la=(.4,.3),ra=(.4,.3),le=.9,re=.9,browz=.02,look=(mix(.6,.1,q),mix(.1,-.5,q)),head=(0,0,.2));c.live(t);camh(mix((-1.3,-2.9,1.1),(-.1,-2.6,1.55),ease(p)),(.12,.9,1.35),29,t,.012)
    return u
def a_alibi():
    flat();c=person('per',(0,.3,0),0,'grin');light((-1.6,-1.7,2.3),(0,.2,1.6),120,.35,WARM);rim(190,(0,.3,1.6));sw=mat('sweat',(.75,.9,1),.02,.2,.2);dr=sph((-.24,-.3,.5),(.02,.014,.03),sw,c.head)
    def u(p,t): q=ease((t-.75)*5);c.mouth('grin' if t<.75 else 'smirk');c.pose(lid=.1+.3*q,brow=.2-.45*q,browz=.03*(1-q),look=(mix(.5,-.7,q),mix(0,-.4,q)),head=(.02,0,mix(.15,-.12,q)));c.live(t);zz=.53-.2*p;dr.location=(-.27,-.325*math.sqrt(max(0,1-(.27/.35)**2-((zz-.36)/.37)**2)),zz);camh((.05,-1.5+.25*ease(p),1.56),(0,.25,1.62),40,t,.008,1.8,focus=(0,0,1.6))
    return u
def a_trunk():
    flat();e,h=trunk((0,.6,0),1.25);m=Mona((0,.66,.62),k=1.05,fr=False,var='l');m.e.rotation_euler=(-.75,0,0);box((0,.6,.12),(1.35,.75,.12),mat('velv',(.30,.02,.04),.9));light((-1.9,-1.8,3),(0,.6,.6),170,.35,WARM);light((2.2,1.9,3),(0,.6,.8),170,.5,COOL);gw=light((0,.5,.62),(0,.5,2),0,.2,(1,.72,.3),'POINT');B=beam((0,.7,.4),(0,.4,3.6),.9,(1,.75,.35),.3,.45);B.hide_render=True;bt=person('guard',(-1.35,1.6,0),pi+.4,'flat')
    def u(p,t):
        o=ease((t-1.15)/.7);h.rotation_euler.x=-1.75*o;gw.data.energy=20*o;bset(B,o);m.set('l' if t<2.2 else 'n');bt.root.location.y=1.6;bt.root.location.x=-.75-t*1.1;bt.root.rotation_euler.z=-pi/2;bt.walk(t,1.7,.45);q=ease((t-.85)/1.2);camh(mix((1.2,-2.7,.75),(.12,-1.35,2.15),q),mix((0,.6,.7),(0,.62,.66),q),mix(30,33,q),t,.01)
    return u
def t_years():
    flat();e,h=trunk((0,.5,0),1.15);light((-1.9,-1.8,3),(0,.5,.8),130,.35,WARM);wn=light((2.0,1.9,3),(0,.5,.8),170,.5,COOL);cb=mat('web',(.75,.78,.85),.8,emit=.15);[tube([(.70,.05+.0*i,.2+.13*i),(.95-.05*i,.05,.0+.03*i)],.004,cb) for i in range(5)];pg=[]
    for i,y in enumerate(('1911','1912','1913')):
        q=emp((0,-.32,1.72));box((0,0,0),(1.0,.02,.72),mat('pgp',(.90,.86,.74),.8),q,bev=.004);box((0,-.012,.30),(1.0,.012,.13),mat('pgr',(.65,.04,.03),.6),q,bev=0);text(y,(0,-.02,-.06),.36,mat('pup',(.004,)*3,.05),q,ext=.004);pg.append(q)
    def u(p,t):
        for i,q in enumerate(pg):
            a=max(0,t-(.35+.45*i)) if i<2 else 0;q.location=(.5*a*a*(1 if i else -1)*2.2,-.32+.05*i-.5*a,1.72-2.6*a*a+.25*a);q.rotation_euler=(a*2.4,a*1.5,a*(1 if i else -1));hid(q,a>1.0)
        wn.data.energy=60+260*abs(sin(t*5.2));camh(mix((.8,-3.3,1.0),(0,-2.7,1.35),ease(p)),(0,.3,1.18),31,t,.01)
    return u
def x_almost():
    W_((.02,.025,.05),.5);c=person('per',(0,0,0),0,'smirk');box((0,3,2),(12,.1,8),mat('bk',(.02,.025,.045),.8));a=light((-1.3,-1.9,2.2),(0,0,1.6),110,.25,WARM);r=light((1.3,-1.4,2.2),(0,0,1.6),0,.25,(1,.05,.03));rim(200)
    def u(p,t): q=t>.22;c.mouth('flat' if q else 'smirk');a.data.energy=25 if q else 110;r.data.energy=95 if q else 0;c.pose(lid=0 if q else .4,browz=.045 if q else 0,brow=.2 if q else -.25);c.live(t);camh((0,-1.45+.3*ease(p),1.58),(0,0,1.62),40,t,.01,roll=.05*q)
    return u
# ================= Florence
def duomo(x,y,s):
    r=mat('terra',(.62,.17,.05),.7);w=mat('mrb',(.70,.64,.54),.7);cyl((x,y,1.1*s),1.1*s,2.2*s,w,v=8);lathe([(1.1*cos(a*pi/2/7)*s+.02,1.45*sin(a*pi/2/7)*s) for a in range(8)],r,None,8,False,1,(x,y,2.2*s));cyl((x,y,3.85*s),.16*s,.5*s,w,v=8);cyl((x,y,4.2*s),.18*s,.3*s,r,v=8,r2=.01);box((x-2.0*s,y,1.8*s),(.62*s,.62*s,3.6*s),w);box((x-2.0*s,y,3.65*s),(.74*s,.74*s,.12*s),w)
    q=random.Random(1)
    for i in range(16): a=x-6+i*.8;h=q.uniform(.7,1.4);box((a,y-2,h/2),(.78,.8,h),mat('fh%d'%(i%3),[(.55,.33,.14),(.62,.44,.24),(.45,.22,.10)][i%3],.8));box((a,y-2,h+.06),(.84,.9,.12),r)
def f_city():
    W_((.35,.38,.70),.9,(1,.50,.20));duomo(.6,9,1.25);C=clouds(16,8.5,6,(.95,.55,.40));cobble((.16,.10,.06));lamp(-1.5,2.2,8);lamp(1.9,2.6,8);W2=[person('crowd',(-1.6,1.2,0),1.5,'smirk',.62,seed=7),person('crowd',(1.7,.6,0),-1.5,'smirk',.62,seed=12)];light((-7,-2,6),(0,8,2),1200,3,(1,.62,.32));light((6,3,6),(0,8,3),900,3,(.5,.55,1));[cyl((x,4.6,h/2),.22,h,mat('cyp',(.02,.09,.04),.9),v=10,r2=.03) for x,h in((-2.2,2.0),(-1.7,1.5),(2.4,2.2),(2.9,1.6))];text('FLORENCE',(.05,3.2,4.35),.62,mat('sgt',(1,.62,.18),.3,emit=.8),ext=.03);text('1913',(.05,3.2,3.88),.36,mat('ww',(.92,.95,1),.3,emit=.5),ext=.02)
    def u(p,t):
        for i,c in enumerate(W2): c.root.location.x=c.loc[0]+(.7 if i==0 else -.7)*t;c.walk(t+i*.4,1.5,.42)
        camh(mix((-1.4,-3.4,.5),(.3,-4.2,1.5),ease(p)),(.1,6,mix(2.5,2.3,p)),34,t,.02)
    return u
def hotel():
    W_((.05,.045,.05),.5);box((0,2.6,3),(9,.1,6),mat('hw',(.09,.16,.13),.85));floor((.14,.05,.03),.4);wd=mat('wood',(.22,.09,.035),.35,noise=3);box((0,2.57,.45),(9,.06,.9),wd);box((1.45,2.5,2.35),(1.0,.06,1.4),mat('swin',(1,.55,.22),.3,emit=1.5));box((1.45,2.46,2.35),(.05,.06,1.4),wd);box((1.45,2.46,2.35),(1.0,.06,.05),wd)
def f_show():
    hotel();c=person('per',(-.72,.9,0),.5,'grin');d=person('dealer',(.85,.75,0),-.75,'open');m=Mona((-.05,.35,1.05),k=.85,fr=False,var='w');light((-1.9,-2.2,3),(0,.6,1.5),220,.4,WARM);light((2.3,1.6,3),(0,.8,1.5),200,.5,COOL);spot((0,.4,1.1),260,b=.2,y=-1.0);cl=wrapped((-.05,.30,1.05),.9)
    def u(p,t):
        q=ease((t-.12)/.4);cl.location=(-.05,.28-.3*q,1.05-1.3*q);cl.scale=(.9,.9,.9*(1-.8*q));hid(cl,q>.97);m.e.rotation_euler=(-.08,0,.12);m.set('l' if t<.8 else 'r');c.pose(ra=(.95,-.15),re=.5,la=(.95,-.35),le=.6,look=(.6,0),head=(0,0,.25));c.idle(t);k=ease((t-.35)*5);d.pose(la=(.6+.5*k,.35),ra=(.6+.5*k,.35),le=1.2,re=1.2,browz=.05*k,lid=.2*(1-k),look=(-.5,-.4),head=(.12,0,-.1));d.live(t);camh(mix((.9,-2.9,1.2),(.1,-2.5,1.4),ease(p)),(.05,.6,1.32),30,t,.012)
    return u
def f_call():
    hotel();d=person('dealer',(0,.2,0),.12,'open');light((-1.6,-1.9,2.4),(0,.2,1.6),130,.35,WARM);rim(190,(0,.2,1.6));bk=mat('pup',(.004,)*3,.05);tb=emp((-.42,-.38,.98));cyl((0,0,.0),.10,.04,bk,tb,bev=.01);cyl((0,0,.18),.025,.34,G(),tb);cyl((0,-.06,.36),.03,.11,bk,tb,(pi/2-.2,0,0),r2=.065);rc=emp((0,0,0));cyl((0,0,0),.055,.05,bk,rc,(0,pi/2,0));cyl((.08,0,0),.03,.14,bk,rc,(0,pi/2,0));rb=mat('al',(1,.05,.03),.4,emit=0);rl=light((1.5,-1.2,1.8),(0,.2,1.6),0,.3,(1,.05,.03));bl=light((-1.5,-1.2,1.8),(0,.2,1.6),0,.3,(.1,.2,1))
    def u(p,t):
        d.mouth('open' if sin(t*15)>-.2 else 'flat');d.pose(ra=(1.55,.25),re=2.05,la=(1.0,.05),le=.75,lid=.1,brow=-.15,look=(.8*sin(t*5),0),head=(.03,0,.12));d.live(t);rc.location=d.head.matrix_world@Vector((.41,-.03,.33));q=t>.75;rl.data.energy=130*(q and sin(t*13)>0);bl.data.energy=130*(q and sin(t*13)<=0);camh((-.1,-2.15+.3*ease(p),1.5),(0,.1,1.5),35,t,.01)
    return u
def j_court():
    W_((.04,.035,.04),.5);wd=mat('wood',(.22,.09,.035),.35,noise=3);box((0,2.6,3),(9,.1,6),mat('ctw',(.17,.075,.03),.5));[box((-3+i*1.0,2.5,2.2),(.8,.06,3.4),wd,bev=.02) for i in range(7)];floor((.08,.04,.025),.35);c=person('per',(0,.55,0),0,'open');box((0,-.1,.48),(1.5,.1,.96),wd);box((0,-.1,.98),(1.65,.18,.06),wd);fl=emp((1.05,1.4,0));cyl((0,0,1.5),.025,3,G(),fl);F=[box((-.19-.0+.19*i-.56,0,2.45),(.19,.03,.75),mat('it%d'%i,[(.0,.28,.09),(.85,.85,.82),(.62,.02,.04)][i],.7),fl,bev=0) for i in range(3)];light((-1.8,-2.3,3),(0,.5,1.5),220,.4,WARM);light((2.3,1.4,3),(0,.6,1.5),200,.5,COOL);spot((0,.5,1.5),420,b=.28,y=-.4)
    def u(p,t): [setattr(f.location,'y',.05*sin(t*5+i)) for i,f in enumerate(F)];c.mouth('open' if sin(t*14)>-.1 else 'flat');c.pose(ra=(1.05,-.35),re=1.75,la=(1.5+.12*sin(t*5),.45),le=.3,browz=.03,brow=.22,look=(0,.5),head=(-.12,.05*sin(t*3),0));c.live(t);camh(mix((-.8,-2.7,1.0),(0,-2.3,1.5),ease(p)),(.08,.6,1.55),30,t,.012)
    return u
def j_jail():
    W_((.03,.035,.05),.5);box((0,3,3),(9,.1,7),mat('rw',(.15,.17,.2),.8));floor((.12,.12,.13),.35);c=person('perjail',(0,.2,0),0,'flat');st=STEEL();b=emp();[cyl((-2.7+i*.49,-.7,1.6),.04,3.4,st,b) for i in range(12)];[box((0,-.7,z),(6,.1,.1),st,b) for z in(.25,2.9)];tl=emp((.95,2.93,2.0));[box((i*.08,0,0),(.018,.02,.3),mat('chlk',(.8,.8,.8),.9,emit=.2),tl,bev=0,rot=(0,.05*sin(i*3),0)) for i in range(7)];light((0,-.2,5),(0,.2,1),380,.15,(.85,.92,1),'SPOT',.55);beam((0,.1,5.4),(0,.2,0),1.0,(.8,.9,1),.45);light((-1.6,-2.6,1.6),(0,.2,1.5),70,.3,WARM);light((2,1.8,3.5),(0,0,1.5),160,.5,COOL);light((.6,1.4,3),(1,2.9,2),30,.3,WARM)
    def u(p,t): k=1-ease(t*4);b.location.x=-5*k;c.mouth('flat' if t<1.0 else 'smirk');c.pose(la=(1.15,.05),le=.5,ra=(1.15,.05),re=.5,head=(.03,0,.12*sin(t*2)),lid=.3);c.live(t);camh((.3,-3.7+.6*ease(p),1.25),(.05,.1,1.6),30,t,.01+.08*math.exp(-abs(t-.25)*10)*(t>.25))
    return u
# ================= twist
def z_twist():
    W_((.02,.025,.05),.5);floor((.03,.03,.045),.1);box((0,5,2),(16,.1,12),mat('bk',(.02,.025,.045),.8));m=Mona((0,.2,1.75),k=1.25,var='n');easel_=emp((0,.32,0));easel_.scale=(1.25,)*3;easel(easel_);L=light((0,-1.2,5.2),(0,.2,1.6),0,.15,(1,.88,.65),'SPOT',.5);B=beam((0,-.2,5.4),(0,.15,.5),1.1,k=.5);light((3,2,2.5),(0,0,1.6),200,.5,COOL)
    def u(p,t): k=0 if t<.12 else(flick(t*3) if t<.35 else 1);L.data.energy=1100*k;bset(B,k);m.set('d' if t<.7 else 'n');camh((mix(-.9,-.2,ease(p)),-3.6+.6*ease(p),1.4),(0,.2,1.68),32,t,.01)
    return u
def z_fame():
    W_((.10,.11,.14),.6);box((0,2.7,3.5),(12,.2,7),mat('modw',(.10,.13,.20),.8));floor((.20,.13,.07),.25);m=Mona((0,2.5,2.25),k=1.35,glass=False,var='n');box((0,2.35,2.25),(1.35,.03,1.75),mat('glas',(.75,.92,1),.03,alpha=.04),bev=.0);tube([(-2.4,1.3,.62),(-1,1.05,.62),(1,1.05,.62),(2.4,1.3,.62)],.045,mat('wood',(.22,.09,.035),.35,noise=3));cols=[(.7,.08,.08),(.05,.3,.6),(.85,.55,.05),(.1,.45,.25),(.5,.12,.45),(.7,.7,.72),(.05,.05,.07)];Q=[];r=random.Random(5)
    for i in range(15):
        row=i//5;c=Char(((i%5-2)*.66+.3*(row%2)-.15,.35-row*.75,0),pi,'plain','smirk',r.uniform(.72,.85),suit=mat('md%d'%(i%7),cols[i%7],.7));h=mat('mh%d'%(i%4),[(.03,.015,.008),(.30,.12,.03),(.55,.36,.12),(.01,.01,.012)][i%4],.5);hair(c.head,h);sph((0,.2,.38),(.33,.2,.32 if i%2 else .42),h,c.head);ph=emp((0,-.02,-.46),c.elb[i%2]);box((0,0,0),(.17,.025,.30),mat('phn',(.01,.01,.015),.2),ph,bev=.02);box((0,-.016,0),(.15,.01,.27),mat('phs',(.35,.6,1),.3,emit=1.4),ph,bev=0);c.arm[i%2].scale=(1,1,1.55);Q.append((c,i%2,ph,r.random()*6))
    light((0,-.2,4.6),(0,2.5,2.2),650,.3,(1,.86,.62),'SPOT',.9);light((-3,-2.5,4),(0,.0,1.4),520,.6,WARM);light((3,1.8,3),(0,.2,1.4),260,.6,COOL);FL=[light((x,.7,1.9),(0,2.5,2.2),0,.1,(1,1,1),'POINT') for x in(-1.0,.2,1.1)]
    def u(p,t):
        for c,s,ph,a in Q:
            k=ease((t-.2-a*.1)*3);A=(.2+2.75*k+.05*sin(t*3+a),.05);R=(.2,.12);c.pose(la=A if s==0 else R,ra=A if s==1 else R,le=.1,re=.1,head=(-.12,0,.08*sin(t+a)));c.idle(t);c.root.location.z=.04*max(0,sin(t*4+a))
            ph.rotation_euler=(.25*k,0,0)
        for i,l in enumerate(FL): l.data.energy=90*(((t*2.1+i*.37)%1)<.07)
        m.set('n' if t<1.6 else('l' if t<2.4 else 'r'));camh(mix((-.6,-5.0,3.0),(.05,-3.3,2.5),ease(p)),mix((0,1.4,1.7),(0,2.4,2.1),ease(p)),30,t,.014)
    return u
def z_smile():
    W_((.015,.02,.04),.5);box((0,1.0,2),(12,.1,8),mat('wallr',(.26,.035,.03),.85));m=Mona((0,.8,1.7),k=1.35,var='l');a=light((-1.5,-1.6,3),(0,.8,1.7),130,.3,WARM);b=light((1.8,-.4,2.5),(0,.8,1.7),90,.4,COOL);L=light((0,-1.2,4.6),(0,.8,1.6),420,.15,(1,.88,.65),'SPOT',.5)
    def u(p,t): m.set('l' if t<.55 else('n' if t<1.72 else('w' if t<2.35 else 'n')));k=0 if t>2.5 else 1;a.data.energy=130*k;b.data.energy=90*k;L.data.energy=420*k;camh((0,mix(-2.6,-.75,ease(t/2.4)),mix(1.7,1.92,ease(t/2.4))),(0,.8,mix(1.7,1.93,ease(t/2.4))),36,t,.006)
    return u

# ================= version 2: new shots
def hall():
    wl=mat('hal',(.20,.17,.15),.8);floor((.10,.09,.085),.12);[box((q*1.9,2,2.5),(.2,14,5),wl) for q in(-1,1)];box((0,8,2.5),(4,.2,5),wl);box((0,2,4.9),(4,14,.2),wl);pl=mat('pil',(.42,.38,.33),.6)
    for i in range(5):
        for q in(-1,1): box((q*1.72,-2+i*1.9,1.8),(.16,.3,3.6),pl);box((q*1.70,-2+i*1.9,3.65),(.24,.42,.12),pl);box((q*1.70,-2+i*1.9,.1),(.24,.42,.2),pl)
        beam((-1.7,-1.1+i*1.9,3.6),(.7,-1.1+i*1.9,0),.45,(.6,.72,1),.35)
    for i in range(12): box((0,-3.5+i*.95,.003),(3.6,.02,.006),mat('til',(.03,.03,.03),.5),bev=0)
    for q,y in((1,-.1),(-1,3.6)): vase(q*1.38,y,.95)
    light((0,6.8,3.4),(0,2,1),500,.7,(.5,.65,1))
def k_visit():
    flat();c=person('per',(.12,.95,0),-.05,'flat');g=person('guard',(-.52,-.35,0),pi+.35,'flat');g2=person('guard',(.95,1.35,0),-.75,'flat',.95);nb=emp((0,-.12,-.33),g.elb[0]);box((0,0,0),(.2,.26,.02),mat('white',(.9,.9,.9),.5),nb);trunk((1.2,2.05,0),.75);light((-1.6,-.9,3.1),(.1,.9,1.6),210,.18,WARM);rim(230,(.1,.9,1.6),2.2);gobo((.0,2.6,1.9),(3.2,-2.2,3.4),900,(.5,.65,1))
    def u(p,t): g.pose(la=(.95,.05),le=1.,ra=(1.0+.5*abs(sin(t*4)),.1),re=.7,head=(0,0,-.1));g.live(t);g2.pose(la=(.3,.35),ra=(.3,.35),le=1.5,re=1.5,look=(-.6,0),brow=-.3,lid=.2,head=(0,0,-.1));g2.live(t);c.pose(la=(.2,.1),ra=(.2,.1),browz=.02,brow=.12,look=(-.35,.05),head=(0,0,-.12));c.live(t);camh(mix((-1.25,-2.6,1.55),(-.15,-1.75,1.72),ease(p)),(.10,.8,1.56),mix(30,36,p),t,.014,2.0,focus=(.1,.7,1.6))
    return u
def k_thief():
    flat();c=person('per',(0,.3,0),0,'flat');light((-1.5,-1.5,2.4),(0,.2,1.6),95,.18,WARM);rim(200,(0,.3,1.6));sw=mat('sweat',(.75,.9,1),.02,.2,.2);dr=sph((0,0,-9),(.02,.014,.03),sw,c.head)
    def u(p,t):
        q=ease((t-.35)*6)*(1-ease((t-.95)*6));c.pose(browz=.03,brow=.2,lid=.05,look=(.95*q,-.35*q),head=(0,0,.10*q));c.live(t);zz=.53-.22*p;dr.location=(-.27,-.325*math.sqrt(max(0,1-(.27/.35)**2-((zz-.36)/.37)**2)),zz);camh((.02,mix(-1.15,-.72,ease(p)),1.60),(0,.25,1.63),42,t,.008,1.6,roll=.04*p,focus=(0,0,1.62))
    return u
def k_leave():
    W_((.03,.035,.06),.5);h,kn=doorset();h.rotation_euler.z=1.75;box((0,6,3),(12,.1,8),mat('day',(1,.80,.50),.8,emit=.9));light((0,4.6,2.6),(0,0,.8),900,.4,(1,.78,.48));B=beam((0,2.6,2.2),(0,-2.6,.4),1.5,(1,.8,.5),.4,.6);c=person('per',(.38,-.55,0),.12,'flat');gg=[person('guard',(-.42,.6,0),pi,'flat'),person('guard',(.05,1.5,0),pi,'flat',.95)];light((-1.5,-2.2,2.3),(.35,-.5,1.6),85,.2,WARM);light((2.2,.3,2.5),(.35,-.5,1.6),130,.4,COOL)
    def u(p,t):
        for i,g in enumerate(gg): y=g.loc[1]+t*1.25;g.root.location.y=y;g.root.location.x=mix(g.loc[0],0,ease((y-.6)/1.2));g.walk(t+i*.3,1.7,.45)
        q=ease((t-.75)*4);c.mouth('smirk' if t>.8 else 'flat');c.pose(la=(.2,.1),ra=(.2,.1),lid=.1+.35*q,brow=.15-.45*q,look=(-.8+.8*q,0),head=(0,0,-.3+.3*q));c.live(t);camh(mix((-.55,-2.9,1.4),(.15,-2.05,1.6),ease(p)),mix((.05,.6,1.45),(.28,-.4,1.62),ease(p)),32,t,.014,2.2,focus=mix((0,1.2,1.4),(.35,-.8,1.6),q))
    return u
def c_crane():
    W_((.07,.07,.20),1.1,(.95,.45,.22));louvre();eiffel(-5.2,17,1.35);cobble();C=clouds(18,8.5,7,(.80,.50,.45));[lamp(x,y,24) for x,y in((-2.2,.6),(2.2,.6),(-3.0,-1.8),(3.0,-1.8))];light((-6,-5,7),(0,4,2),1200,2,(1,.68,.42));light((0,-1,1.5),(0,4,2),90,1.5,(1,.6,.3));light((5,-2,3),(0,4,3),300,2,(.4,.45,1));P=[person('crowd',(x,y,0),rz,'smirk',.8,seed=i) for i,(x,y,rz) in enumerate(((-1.6,-.4,1.35),(1.5,.4,-1.4),(.9,1.6,-1.3)))]
    def u(p,t):
        for i,c in enumerate(P): c.root.location.x=c.loc[0]+(1 if i==0 else -1)*t*.55;c.walk(t+i*.3,1.4,.42)
        for i,e in enumerate(C): e.location.x+=.004
        q=ease(p);camh(mix((-1.6,-6.8,5.2),(0,-4.6,1.1),q),mix((-1.0,4,4.6),(0,4,2.1),q),mix(24,27,q),t,.012)
    return u
def g_feet():
    W_((.03,.04,.08),.5);hall();k=light((-1.2,-1,1.4),(0,1,.5),260,.15,WARM);rl=light((1.3,1,1.6),(0,1,.4),170,.3,COOL);c=person('smock',(0,3.2,0),0,'flat');o=[person('staff',(-1.0,.6,0),pi,'flat',seed=0),person('staff',(1.0,1.4,0),pi,'flat',seed=1)]
    def u(p,t):
        y=3.2-t*1.35;c.root.location.y=y;c.walk(t,1.85,.6);k.location.y=y-1.5;aim(k,(0,y,.5));rl.location.y=y+1.1;aim(rl,(0,y,.4))
        for i,q in enumerate(o): q.root.location.y=q.loc[1]+t*1.1;q.walk(t+.3*i,1.6,.5)
        camh((mix(-.45,.30,p),y-1.7,.14),(0,y,mix(.20,.34,ease(p))),33,t,.02,2.0,focus=(0,y-.2,.3))
    return u
def g_face():
    W_((.03,.04,.08),.5);hall();c=person('smock',(0,2.4,0),0,'flat');k=light((-1.3,-1,2.5),(0,1,1.5),120,.18,WARM);r=light((1.4,1,2.6),(0,1,1.5),130,.3,COOL);o=person('staff',(-.95,3.9,0),0,'flat',seed=1)
    def u(p,t):
        y=2.4-t*1.1;c.root.location.y=y;s=(-1 if t<.65 else 1)*ease(abs(t-.65)*5);c.walk(t,1.65,.45,lid=.25,brow=-.2,look=(.85*s,0),head=(.04,0,.14*s));k.location.y=y-1.9;aim(k,(0,y,1.55));r.location.y=y+1.3;aim(r,(0,y,1.55));o.root.location.y=3.9-t*.9;o.walk(t,1.5,.4);camh((mix(.45,.05,p),y-mix(1.9,1.35,ease(p)),1.45),(0,y,1.6),33,t,.018,2.2,focus=(0,y-.3,1.6))
    return u
def g_pass():
    W_((.03,.035,.06),.5);salon();m=Mona((0,2.40,1.95),k=1.25,glass=True,var='l');light((-2.4,-1.6,3.4),(0,1.2,1.5),240,.25,WARM);light((2.8,.6,3),(0,1.2,1.5),190,.4,COOL);gobo((-.6,2.6,1.9),(3.6,-3.4,4.0),1300);c=person('smock',(-1.9,.55,0),pi/2-.35,'flat');g=person('guard',(1.25,1.45,0),-.45,'smirk');bk=emp((0,-.02,-.42),c.elb[1]);cyl((0,0,-.05),.10,.2,STEEL(),bk,r2=.13)
    def u(p,t):
        x=-1.9+t*1.35;c.root.location.x=x;q=ease((t-.75)*4);c.walk(t,1.75,.45,ra=(.12*sin(t*9),.12),re=.1,lid=.2,look=(.7*q,0),head=(-.02,0,-.28*q),la=((-.4*sin(t*11))*(1-q)+1.9*q,.15),le=.5+1.0*q);g.pose(ra=(.1,.12),la=(2.3*q+.1,.15),le=1.5*q+.1,look=(-.9+.5*p,0),head=(0,0,mix(-.5,.1,p)));g.live(t);m.set('l' if t<1. else 'n');camh((x*.75+.25,mix(-2.7,-2.1,p),mix(1.1,1.5,p)),(x*.8+.15,1.0,1.5),29,t,.014)
    return u
def v_secret():
    W_((.02,.025,.045),.5);hall();c=person('smock',(0,.6,0),0,'smirk');light((-1.3,-1.1,2.5),(0,.5,1.6),105,.12,WARM);rim(210,(0,.6,1.6),1.5)
    def u(p,t): q=ease((t-.55)*4);c.pose(lid=.18+.2*q,brow=-.1-.22*q,look=(.8*(1-q),.1),head=(.05*q,.05*q,.35*(1-q)));c.live(t);camh((mix(-.35,.02,ease(p)),mix(-1.25,-.62,ease(p)),1.55),(0,.55,1.62),40,t,.008,1.7,focus=(0,.25,1.6))
    return u
def w_wait():
    W_((.03,.04,.08),.5);hall();pl=mat('col',(.46,.42,.36),.5,noise=3);cyl((.95,.0,2),.36,4,pl,v=48);cyl((.95,.0,.12),.46,.24,pl,v=48,bev=.03);c=person('smock',(.95,.85,0),.25,'flat');light((-1.4,-1.9,2.5),(.4,.4,1.6),130,.2,WARM);light((-1.2,3,2.7),(.5,.6,1.6),130,.3,COOL);o=[person('staff',(-.55,1.7,0),pi,'flat',seed=0),person('staff',(-.05,2.5,0),pi,'flat',seed=1)]
    def u(p,t):
        a=ease((t-.15)/.55);c.root.location.x=.98-.62*a;c.pose(la=(.6,.1),ra=(1.1,.25),le=.6,re=.8,lean=.06,head=(0,.20*a,-.35 if t<1.35 else -.35+.45*ease((t-1.35)*4)),look=(-.8 if t<1.35 else .1,0),lid=.12,browz=.015);c.live(t);c.mouth('flat' if t<1.5 else 'smirk')
        for i,q in enumerate(o): q.root.location.y=q.loc[1]+t*1.35;q.walk(t+.4*i,1.7,.45)
        camh(mix((-.85,-2.7,1.2),(-.15,-1.9,1.5),ease(p)),mix((.1,1.4,1.4),(.35,.8,1.55),ease(p)),31,t,.012,2.4,focus=mix((-.3,3,1.4),(.35,.5,1.6),ease(t/1.0)))
    return u
def g_hookm():
    W_((.03,.035,.06),.5);salon();m=Mona((0,2.40,1.95),k=1.25,glass=True,var='o');hooks(0,2.57,1.95,1.25);light((-1.2,.6,3.4),(.1,2.4,2.2),130,.12,WARM);light((2.4,1.2,2.6),(.2,2.4,2.2),130,.3,COOL);sl=mat('smockm',(.80,.79,.74),.8);sk=mat('skin',(.86,.50,.34),.45)
    for d in(-1,1): e=emp((d*.50,-.06,-.12),m.e);sph((0,0,0),(.08,.09,.11),sk,e);[cap((-d*.045,-.05,.05-.04*i),(-d*.11,-.055,.05-.04*i),.020,sk,e) for i in range(4)];cap((d*.07,-.10,-.05),(d*.45,-.8,-.5),.085,sl,e)
    def u(p,t): a=ease((t-.25)/.5);b=ease((t-.62)/.6);m.e.location=(0,2.40-.55*b,1.95+.15*a-.10*b);m.e.rotation_euler=(.10*b,.02*sin(t*22)*a*(1-b),0);camh(mix((1.55,1.35,2.75),(1.25,.95,2.55),ease(p)),mix((.22,2.5,2.32),(.1,2.45,2.15),ease(p)),35,t,.012,2.2,focus=(.25,2.45,2.3))
    return u
def s_down():
    W_((.03,.035,.06),.5);st=steps(12);box((0,-3,-.05),(10,6.2,.1),st);[box((q*1.75,1.5,3),(.3,9,7),mat('stw',(.24,.21,.19),.85,noise=3)) for q in(-1,1)];box((0,4.8,4),(4,.2,8),mat('stw'));[cap((q*1.35,.2,1.05),(q*1.35,4.5,3.2),.035,G()) for q in(-1,1)];[cyl((q*1.35,.3+i*.72,.65+i*.36),.018,.9,mat('iron',(.10,.10,.11),.35,.8),v=10) for i in range(6) for q in(-1,1)];c=person('smock',(0,3.4,0),0,'flat');m=Mona((0,0,0),k=.8,glass=True,var='o');light((1.1,3.4,5.6),(0,1.4,1),900,.2,(.5,.66,1),'SPOT',.9);beam((1.1,3.2,5.6),(0,1.4,.6),1.1,(.5,.65,1),.4);fl=light((-1.2,-1.8,2.6),(0,1,1.6),210,.15,WARM)
    def u(p,t):
        y=3.3-t*1.55;z=.18+.5*(y-.2);c.loc=(0,y,z);c.root.location.y=y;c.walk(t,2.1,.5,la=(1.0,.10),ra=(1.0,.10),le=.5,re=.5,lean=.05,look=(.7*sin(t*6),-.3),browz=.02,head=(.1,0,.12*sin(t*6)));m.e.location=(0,y-.46,z+.80+.02*sin(t*13));m.e.rotation_euler=(.08,.03*sin(t*13),0);fl.location=(-1.2,y-2.0,z+1.9);aim(fl,(0,y,z+1.2));m.set('l' if t<.7 else 'r');camh((mix(-.9,.5,ease(p)),y-2.7,z+mix(.1,.75,p)),(0,y-.2,z+1.08),29,t,.022)
    return u
def d_run():
    W_((.03,.035,.06),.5);h,kn=doorset(3.4);[box((q*1.6,0,2.5),(.2,9,5),mat('stw')) for q in(-1,1)];c=person('smock',(0,-1.9,0),pi,'flat');m=Mona((0,0,0),k=.72,fr=False,var='r');light((.3,2.4,4.2),(0,3.3,1.2),420,.15,(1,.80,.5),'SPOT',.8);beam((.2,2.7,4.4),(.1,3.0,.3),.7,(1,.8,.5),.45);light((-1.2,-3.6,2.8),(0,0,1.3),160,.3,COOL);light((1.2,.5,2.8),(0,1,1.3),110,.3,WARM)
    def u(p,t): y=-1.7+t*1.75;c.root.location.y=y;c.walk(t,2.4,.7,la=(-.5*sin(t*15),.1),ra=(.35,.15),le=.8,re=.9,lean=-.0,head=(0,0,.25*sin(t*4)));c.body.rotation_euler.x=.12;m.e.location=(.42,y+.03,.98+.03*sin(t*15));m.e.rotation_euler=(0,.05*sin(t*15),pi/2-.25);q=ease(p);camh((mix(-.5,.0,q),mix(-4.6,-1.9,q),mix(.5,1.5,q)),(0,3.2,1.35),mix(40,24,q),t,.03)
    return u
def clock(e,k=1.):
    e.scale=(k,)*3;cyl((0,0,0),.62,.12,mat('wood',(.22,.09,.035),.35,noise=3),e,(pi/2,0,0),64,bev=.02);tor((0,-.05,0),.58,.055,G(),e,(pi/2,0,0));cyl((0,-.06,0),.54,.02,mat('dial',(.88,.84,.72),.5),e,(pi/2,0,0),64);bk=mat('pup',(.004,)*3,.05)
    for i in range(12): a=i*pi/6;box((.45*sin(a),-.08,.45*cos(a)),(.03 if i%3 else .045,.012,.08 if i%3 else .13),bk,e,bev=0,rot=(0,a,0))
    H=emp((0,-.095,0),e);cap((0,0,-.05),(0,0,.25),.022,bk,H);M=emp((0,-.115,0),e);cap((0,0,-.07),(0,0,.40),.014,bk,M);sph((0,-.12,0),.035,G(),e,seg=16);return H,M
def t_clock():
    W_((.03,.035,.06),.5);salon();empties();rope(1.2);ck=emp((-.40,-.55,1.92));H,M=clock(ck,.62);cap((-.40,-.5,2.3),(-.40,-.5,4),.02,mat('iron',(.10,.10,.11),.35,.8));light((-1.6,-2.4,3),(-.3,-.5,1.9),110,.2,WARM);L,B=spot((0,2.4,1.9),700,b=.3);w=light((3,-.5,3.2),(0,2.3,1.8),260,.3,COOL);g=person('guard',(-3,1.35,0),pi/2,'smirk')
    def u(p,t):
        a=t*t*2.2+t*1.5;M.rotation_euler.y=a*4;H.rotation_euler.y=.8+a/3;x=-2.6+((t*1.9)%5.4);g.root.location.x=x;g.root.rotation_euler.z=pi/2-.25;g.walk(t,1.8,.45,lid=.45,look=(.6,.2),head=(-.05,.05*sin(t*7),0));w.data.energy=120+260*(.5+.5*sin(a*1.1));q=ease((t-1.2)/1.6);camh(mix((-.38,-2.0,1.92),(.55,-2.9,1.7),q),mix((-.38,-.5,1.92),(.0,1.6,1.75),q),mix(38,27,q),t,.01,2.0,focus=mix((-.4,-.6,1.92),(0,2.3,1.9),q))
    return u
def t_fast():
    W_((.03,.035,.06),.5);salon();empties();rope(1.2);L,B=spot((0,2.4,1.9),700,b=.3);dl=light((-3.5,-1.5,4),(0,2.3,1.6),300,.3,(1,.8,.5));nl=light((3.5,-1.5,4),(0,2.3,1.6),0,.3,(.25,.4,1));gg=[person('guard',(0,1.3+.35*i,0),pi/2,'flat',seed=i) for i in range(2)]
    def u(p,t):
        s=.5+.5*sin(t*11);dl.data.energy=380*s;nl.data.energy=380*(1-s)
        for i,g in enumerate(gg): d=1 if i==0 else -1;x=d*(-2.6+(t*4.6+i*1.5)%5.2);g.root.location.x=x;g.root.rotation_euler.z=d*pi/2;g.walk(t*1.5,2.2,.55,lid=.4)
        camh((0,mix(-2.6,-1.5,ease(p)),1.6),(0,2.4,1.85),29,t,.01,roll=.05*sin(t*4))
    return u
def t_day():
    W_((.04,.035,.05),.5);box((0,2.0,2),(9,.2,8),mat('wallr',(.26,.035,.03),.85));gobo((0,1.9,1.8),(-3,-3.2,3.6),1500,(1,.74,.42));light((2,-1,2.5),(0,1.5,1.7),130,.4,COOL);light((-1,-2.5,2.4),(0,1.4,1.8),90,.4,WARM);pg=[]
    for i,(d,y) in enumerate((('MON','21'),('TUE','22'))):
        e=emp((0,1.75+.05*i,1.8));box((0,0,0),(1.3,.03,1.45),mat('pgp',(.90,.86,.74),.8),e,bev=.004);box((0,-.02,.53),(1.3,.016,.38),mat('pgr',(.65,.04,.03),.6),e,bev=0);text(d,(0,-.03,.53),.27,mat('white',(.9,.9,.9),.5),e,ext=.004);text(y,(0,-.03,-.15),.74,mat('pup',(.004,)*3,.05),e,ext=.004);pg.append(e)
    def u(p,t): a=max(0,t-.28);pg[0].location=(-1.6*a*a*1.6,1.75-.9*a,1.8+.5*a-3.2*a*a);pg[0].rotation_euler=(1.6*a,-1.5*a,-.8*a);pg[1].rotation_euler.y=.03*sin(t*9)*math.exp(-t*2);camh((mix(.35,0,p),mix(-1.6,-1.0,ease(p)),1.7),(0,1.8,1.78),31,t,.012,roll=-.04*(1-p))
    return u
def p_board():
    W_((.03,.035,.06),.5);box((0,2.6,3),(9,.1,7),mat('pol',(.09,.11,.12),.85,noise=3));bd=emp((0,2.45,1.95));box((0,0,0),(2.9,.06,1.9),mat('cork',(.45,.26,.12),.95,noise=22),bd);frame(2.9,1.9,bd,.07,mat('wood',(.22,.09,.035),.35,noise=3));rd=mat('strR',(.75,.03,.03),.6);P=[(-1.0,.45),(-.95,-.45),(1.0,.5),(.95,-.4),(.0,-.62)];mm=Mona((0,-.06,.15),bd,k=.62,fr=False,var='n')
    for i,(x,z) in enumerate(P):
        e=emp((x,-.05,z),bd,(0,.1*sin(i*4),0));box((0,0,0),(.46,.012,.56),mat('white',(.9,.9,.9),.5),e,bev=0);box((0,-.01,.03),(.40,.008,.42),mat('ph%d'%i,(.05,.055,.07),.6),e,bev=0);sph((0,-.02,.05),(.10,.02,.12),mat('sil',(.20,.21,.24),.8),e,seg=20);sph((0,-.02,-.12),(.16,.02,.09),mat('sil'),e,seg=20);text('?',(0,-.045,.03),.24,mat('gq2',(1,.45,.02),.25,emit=1.2),e,ext=.006);sph((0,-.03,.26),.022,rd,e,seg=10);tube([(x,-.09,z+.24),(x*.3,-.11,.15+z*.3)],.007,rd,bd)
    g=person('guard',(.95,1.35,0),pi-.6,'flat');h=person('guard',(-1.0,1.05,0),pi+.5,'flat',.95);light((-.6,-.2,4.4),(0,2.4,1.9),620,.12,(1,.80,.5),'SPOT',.85);beam((-.4,.8,4.6),(0,2.2,1.0),1.1,k=.3);light((2.4,.2,2.6),(.3,1.5,1.5),130,.4,COOL);light((-2.2,-1.4,2),(0,1.5,1.5),60,.4,WARM)
    def u(p,t): g.pose(la=(1.75+.12*sin(t*6),-.1),le=.15,ra=(.3,.4),re=1.5,head=(-.05,0,.2));g.live(t);h.pose(la=(.4,.2),le=1.,ra=(1.6,.05),re=2.1,head=(-.05,0,.25*sin(t*2.4)));h.live(t);camh(mix((-1.3,-1.6,1.3),(.35,-.6,1.95),ease(p)),mix((-.4,2.3,1.8),(.2,2.4,1.95),ease(p)),31,t,.014)
    return u
def p_wrong():
    f=p_picasso()
    def u(p,t): f(.99,2.2+t);camh(mix((.9,-1.9,1.35),(.35,-1.35,1.58),ease(p)),(.0,.4,1.6),33,t,.012,2.0,focus=(0,.1,1.6),roll=.04)
    return u
def a_knock():
    W_((.03,.035,.06),.5);h,kn=doorset();g=person('guard',(-.45,.75,0),pi-.2,'flat');g2=person('guard',(.75,.35,0),pi+.25,'flat',.95);c=person('per',(.18,2.75,0),0,'flat');light((.2,3.6,2.9),(.1,2.4,1.5),160,.2,WARM);light((-1.4,-1.6,3.2),(0,1.6,1.5),210,.15,WARM);light((2.0,-.4,2.8),(0,1.5,1.5),170,.3,COOL);k=light((-.6,1.2,2.2),(.2,2.6,1.6),0,.2,WARM)
    def u(p,t):
        kk=max(0,sin((t-.1)*17))*(t<.95);g.pose(ra=(1.55+.18*kk,-.05),re=.55-.35*kk,la=(.1,.12),head=(0,0,-.1));g.live(t);g2.pose(la=(.3,.3),ra=(.3,.3),le=1.4,re=1.4);g2.live(t);o=ease((t-1.2)/.45);h.rotation_euler.z=1.15*o;k.data.energy=90*o;c.root.location.x=.42;c.pose(lid=.05,browz=.04,brow=.2,look=(-.5+.9*(t>1.75),0),head=(0,-.15,-.1),la=(.9,.1),le=1.2);c.live(t);camh(mix((.55,-2.6,1.25),(.05,-.75,1.72),ease(p)),mix((.05,1.8,1.4),(.30,2.4,1.62),ease(p)),32,t,.012+.03*kk)
    return u
def a_believe():
    flat();g=person('guard',(-.25,-.1,0),-.35,'flat');c=person('per',(.62,1.25,0),-.25,'flat');light((-1.7,-1.9,2.5),(-.2,-.1,1.6),130,.2,WARM);light((1.7,-1.3,2.7),(.6,1.2,1.6),120,.2,WARM);rim(210,(.1,.5,1.6))
    def u(p,t): q=t>.42;g.mouth('smirk' if q else 'flat');g.pose(lid=.35-.15*q,brow=-.25+.3*q,look=(.5,.1),head=(.10*sin(t*11)*q,0,.1),la=(.9,.0),le=1.2);g.live(t);c.pose(browz=.03,brow=.2,look=(-.6,0),head=(0,0,-.2),ra=(1.9*ease((t-.4)*4),.1),re=1.7*ease((t-.4)*4));c.live(t);camh(mix((.45,-1.9,1.55),(.25,-1.65,1.58),ease(p)),(-.03,.3,1.60),32,t,.01,2.2,focus=(-.2,-.4,1.6))
    return u
def x_perfect():
    flat();trunk((0,.65,0),1.05);c=person('per',(0,.38,.24),0,'smirk');light((-1.8,-2.0,3),(0,.4,1.5),200,.2,WARM);rim(210,(0,.5,1.5),2.0);gobo((-.4,2.6,1.8),(3.2,-2.4,3.2),700,(.5,.65,1))
    def u(p,t): [setattr(l.rotation_euler,'x',-1.35+.22*sin(t*5+i*pi)) for i,l in enumerate(c.leg)];c.pose(la=(2.7,.75),ra=(2.7,.75),le=2.1,re=2.1,lid=.45,brow=-.1,head=(-.08,0,.05));c.live(t);c.root.location.z=.24;camh(mix((.9,-2.8,.95),(.1,-1.9,1.5),ease(p)),(0,.45,mix(1.2,1.62,ease(p))),31,t,.012)
    return u
def f_play():
    hotel();d=person('dealer',(0,.35,0),.1,'flat');m=Mona((-.05,-.55,.98),k=.62,fr=False,var='r');m.e.rotation_euler=(-.5,0,0);lp=emp((0,-.05,-.36),d.elb[1]);tor((0,-.10,0),.11,.016,G(),lp,(pi/2,0,0));cap((0,-.1,-.10),(0,-.1,-.24),.016,mat('wood',(.22,.09,.035),.35,noise=3),lp);light((-1.6,-1.8,2.5),(0,.3,1.6),130,.18,WARM);rim(210,(0,.35,1.6));light((0,-1.2,.9),(0,.2,1.5),14,.3,WARM)
    def u(p,t): q=ease((t-.62)*5);d.mouth('grin' if t>.68 else 'flat');d.pose(la=(.9,-.1),le=.6,ra=(1.15,-.15),re=1.0,lid=.1+.15*q,brow=-.05-.2*q,look=(.0+.9*q,-.7*(1-q)),head=(.16*(1-q),0,.18*q));d.live(t);camh((mix(-.4,.1,ease(p)),mix(-1.95,-1.35,ease(p)),1.55),(0,.2,1.54),36,t,.01,2.0,focus=(0,0,1.6))
    return u
def z_twist():
    W_((.015,.02,.04),.5);floor((.03,.03,.045),.1);box((0,5,2),(16,.1,12),mat('bk',(.02,.025,.045),.8));c=person('perjail',(-.62,.2,0),.15,'flat');m=Mona((.55,.25,1.7),k=1.0,var='l');ea=emp((.55,.36,0));ea.scale=(1.2,)*3;easel(ea);A=light((-.62,-1.0,5),(-.62,.2,1.2),900,.12,(.8,.9,1),'SPOT',.32);fA=light((-1.5,-2.0,1.9),(-.62,.2,1.5),60,.2,(.85,.9,1));BA=beam((-.62,-.1,5.3),(-.62,.15,.2),.62,(.8,.9,1),.45);L=light((.55,-1.2,5),(.55,.2,1.5),0,.12,(1,.86,.6),'SPOT',.36);BB=beam((.55,-.1,5.3),(.55,.2,.6),.72,(1,.85,.55),.6);light((0,-3,2),(0,.2,1.4),16,.5,COOL)
    def u(p,t): a=1 if t<1.36 else(flick(t*4)*.4 if t<1.55 else .05);b=0 if t<1.55 else(flick(t*3) if t<1.7 else 1);A.data.energy=1300*a;fA.data.energy=60*a;bset(BA,a);L.data.energy=1000*b;bset(BB,b);c.pose(lid=.3,brow=.2,look=(.8*(t>1.5),0),head=(.08,0,.45*ease((t-1.5)*4)));c.live(t);m.set('l' if t<1.9 else 'n');q=ease((t-1.2)/1.0);camh(mix((-.55,-2.9,1.35),(.35,-2.4,1.6),q),mix((-.58,.2,1.45),(.42,.2,1.65),q),31,t,.012)
    return u
def z_smile():
    W_((.015,.02,.04),.5);salon();m=Mona((0,2.40,1.95),k=1.25,var='l');a=light((-1.5,.2,3.2),(0,2.4,1.95),120,.2,WARM);b=light((1.8,1.2,2.7),(0,2.4,1.95),90,.4,COOL);L=light((0,.4,4.8),(0,2.4,1.9),420,.12,(1,.88,.65),'SPOT',.5);L0=750;g=person('guard',(-3,1.2,0),pi/2,'flat')
    def u(p,t): m.set('l' if t<1.1 else('n' if t<2.42 else('w' if t<2.80 else 'n')));k=0 if t>3.05 else 1;a.data.energy=120*k;b.data.energy=90*k;L.data.energy=L0*k;g.root.location.x=-1.5+t*2.3;g.walk(t,1.8,.45);q=ease(t/2.5);camh((0,mix(-1.6,1.18,q),mix(1.7,2.12,q)),(0,2.4,mix(1.9,2.13,q)),36,t,.006)
    return u
CUTS=[(0,k_visit,'cut'),(1.62,k_thief,'cut'),(2.97,k_leave,'whip'),(4.5,h_steal,'zoom'),(6.42,c_crane,'flash'),(7.95,g_closed,'whip'),(10.03,g_feet,'cut'),(11.7,g_face,'cut'),(13.15,g_pass,'whip'),(15.24,v_secret,'cut'),(17.17,v_know,'zoom'),(18.4,v_case,'whip'),(19.95,w_wait,'cut'),(22.3,g_hookm,'zoom'),(23.55,g_lift,'cut'),
(24.85,s_down,'whip'),(26.25,s_strip,'cut'),(28.13,d_run,'whip'),(29.95,d_locked,'zoom'),(30.95,d_sweat,'cut'),(32.55,d_plumber,'whip'),(34.85,d_open,'cut'),(36.8,d_street,'flash'),(39.6,t_clock,'zoom'),(42.4,t_fast,'cut'),(43.77,t_day,'flash'),(44.95,n_painter,'whip'),(46.77,n_guards,'cut'),(49.45,n_isnt,'zoom'),
(50.55,r_shut,'flash'),(52.4,r_queue,'whip'),(54.4,r_stare,'cut'),(55.45,p_board,'whip'),(57.1,p_picasso,'cut'),(59.05,p_wrong,'cut'),(60.05,a_knock,'whip'),(62.25,a_police,'cut'),(63.4,a_believe,'cut'),(64.36,a_trunk,'zoom'),(67.28,t_years,'whip'),(69.1,x_perfect,'cut'),(70.5,x_almost,'flash'),
(71.65,f_city,'whip'),(73.4,f_show,'cut'),(75.1,f_play,'cut'),(76.5,f_call,'whip'),(77.97,j_court,'cut'),(80.15,j_jail,'flash'),(81.95,z_twist,'black'),(84.27,z_fame,'whip'),(87.75,z_smile,'zoom')]
END=90.95
