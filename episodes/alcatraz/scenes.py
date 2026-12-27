"""Episode 3: the escape from Alcatraz, 1962. Shot list + sets."""
import sys,os,math
sys.path.append(os.path.abspath('../..'))
from sets import *
from mathutils import Matrix
CRM=lambda:mat('cream',(.50,.45,.33),.8,noise=5);MNT=lambda:mat('mint',(.13,.27,.22),.7,noise=5);IRON=lambda:mat('iron',(.10,.11,.12),.4,.7);CON=lambda:mat('concr',(.25,.25,.25),.9,noise=6)
SK=lambda:mat('skin',(.86,.50,.34),.45);BLK=lambda:mat('pup',(.004,)*3,.05);WHT=lambda:mat('white',(.9,.9,.9),.5);WOOD=lambda:mat('wood',(.22,.09,.035),.35,noise=3);PAP=lambda:mat('paper',(.80,.74,.58),.85)
def flash_(L,on,e): L.data.energy=e if on else 0
# ---------------------------------------------------------------- props
class Dummy:
    """fake head: a prisoner's head without body, waxy skin, eyes shut; e = pivot in the middle of the head"""
    def __init__(s,k=0,loc=(0,0,0),p=None,eyes=False):
        c=s.c=person('con',(0,0,-40),0,'flat',seed=k);s.e=emp(loc,p);c.head.parent=s.e;c.head.location=(0,0,-.36);c.pose(lid=1.);c.idle(1.);c.head.rotation_euler=(0,0,0)
        w=mat('wax',(.80,.55,.42),.75,noise=9);s.nose=None
        for o in list(c.head.children_recursive):
            if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('skin'): o.data.materials.clear();o.data.materials.append(w)
            if o.type=='MESH' and (Vector(o.location)-Vector((0,-.35,.29))).length<.01 and o.parent==c.head: s.nose=o
        for d in(-1,1): tube([(.05*d,-.348,.385),(.12*d,-.358,.365),(.20*d,-.318,.385)],.009,BLK(),c.head)
        s.seam=tube([(-.33,-.04,.18),(-.2,-.22,.06),(0,-.28,.03),(.2,-.22,.06),(.33,-.04,.18)],.010,mat('seam',(.45,.28,.20),.9),c.head)
        if not eyes:
            for e in c.eye:
                for o in list(e.children_recursive):
                    if o.type!='MESH' or o in c.lids: continue
                    if o.data.materials[0].name.startswith('eyew'): o.data.materials.clear();o.data.materials.append(w)
                    else: o.hide_render=True
        s.hair=[o for o in c.head.children_recursive if o.type in('MESH','CURVE') and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('conh')]
    def lie(s,loc,p=None,tilt=.25):
        """on its side: face to +x, crown to -y"""
        M=Matrix(((0,-1,0),(0,0,-1),(1,0,0)));s.e.rotation_euler=(Matrix.Rotation(-tilt,3,'Y')@M).to_euler();s.e.location=loc
    def wink(s,a,b): s.c.lids[0].rotation_euler.x=-1.15+a*1.75;s.c.lids[1].rotation_euler.x=-1.15+b*1.75
def spoon(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('silver',(.78,.80,.84),.16,1);sph((0,0,.0),(.075,.022,.105),m,e);tube([(0,0,-.08),(0,.012,-.18),(0,-.006,-.34),(0,.01,-.46)],.017,m,e);sph((0,.01,-.46),(.03,.014,.045),m,e,seg=16);return e
def coat(loc,p=None,k=1.,rz=0,c=0):
    e=emp(loc,p,(0,0,rz));e.scale=(k,)*3;m=mat('rain%d'%(c%3),[(.42,.36,.10),(.30,.30,.13),(.50,.40,.16)][c%3],.32);lathe([(.34,-.95),(.33,-.9),(.27,-.45),(.24,-.15),(.13,.02),(.05,.06)],m,e,28,sy=.5)
    for d in(-1,1): cap((.17*d,0,-.06),(.33*d,-.02,-.62),.075,m,e)
    sph((0,.02,.06),(.13,.11,.12),m,e,seg=20);tube([(0,0,.1),(0,0,.2),(.05,0,.24),(.03,0,.18)],.01,IRON(),e);[sph((0,-.135-.02*i,-.2-.2*i),.017,BLK(),e,seg=10) for i in range(3)];return e
def raft(loc=(0,0,0),k=1.):
    e=emp(loc);e.scale=(k,)*3;P=[]
    for i in range(33): a=i/32*2*pi;c,s_=cos(a),sin(a);P.append((.85*abs(c)**.6*(1 if c>0 else -1),1.45*abs(s_)**.6*(1 if s_>0 else -1),.18))
    for j,(r,z) in enumerate(((.20,0),)): 
        for i in range(32):
            a,b=Vector(P[i]),Vector(P[i+1]);m=mat('rain%d'%(i//3%3),[(.42,.36,.10),(.30,.30,.13),(.50,.40,.16)][i//3%3],.32);tube([tuple(a),tuple(b)],r,m,e);sph(tuple(a),r,m,e,seg=24)
            if i%3==0: d=(b-a).normalized();q=tor(tuple(a),r+.004,.011,mat('stitch',(.75,.70,.55),.8),e);q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    box((0,0,.08),(1.45,2.6,.06),mat('rain1',(.30,.30,.13),.32),e,bev=.03);[box((0,-.9+i*.6,.12),(1.45,.012,.01),mat('stitch'),e,bev=0) for i in range(4)];return e
def paddle(p=None,k=1.):
    e=emp((0,0,0),p);e.scale=(k,)*3;m=mat('ply',(.50,.30,.12),.7,noise=6);cap((0,0,.65),(0,0,-.45),.026,m,e);box((0,0,-.62),(.22,.035,.42),m,e,bev=.012);[sph((x,-.02,-.47+z),.012,STEEL(),e,seg=8) for x in(-.05,.05) for z in(0,-.08)];return e
def torch_(p): e=emp((0,-.02,-.36),p);cyl((0,0,-.05),.035,.26,DST(),e);cyl((0,0,-.2),.065,.08,DST(),e,r2=.04);cyl((0,0,-.245),.055,.01,mat('tl',(1,.92,.7),.3,emit=14),e);return e
def arm_(p,d=(0,-1.,.25),m=None,r=.085): sph((0,0,0),(.09,.10,.11),SK(),p);[cap((x*.045,.06,.02),(x*.05,.15,-.01),.022,SK(),p) for x in(-1,0,1)];v=Vector(d);cap(tuple(v.normalized()*.15),d,r,m or mat('copb',(.02,.07,.28),.6),p)
# ---------------------------------------------------------------- sets
HX,HZ=.52,.44     # the vent hole in the back wall
def cell(x=0,hole=True,bunk=True,bars=True,k=0):
    """x: centre; front bars y=0, back wall y=2.5; bunk on the left, pillow near the bars"""
    e=emp((x,0,0));c,m=CRM(),MNT();w=1.25
    for d in(-1,1): box((d*w,1.25,1.95),(.12,2.5,1.9),c,e,bev=0);box((d*w,1.25,.5),(.125,2.5,1.0),m,e,bev=0);box((d*w,1.25,1.0),(.135,2.5,.035),mat('trim',(.05,.09,.08),.6),e,bev=0)
    box((0,2.56,2.0),(2.5,.14,1.9),c,e,bev=0);hx0,hx1,hz0,hz1=HX-.36,HX+.36,HZ-.32,HZ+.32
    box(((-1.25+hx0)/2,2.56,.52),(hx0+1.25,.14,1.06),m,e,bev=0);box(((1.25+hx1)/2,2.56,.52),(1.25-hx1,.14,1.06),m,e,bev=0);box((HX,2.56,hz0/2),(.72,.14,hz0),m,e,bev=0);box((HX,2.56,(hz1+1.05)/2),(.72,.14,1.05-hz1),m,e,bev=0);box((0,2.48,1.0),(2.5,.02,.035),mat('trim'),e,bev=0)
    box((0,1.25,-.05),(2.5,2.6,.1),CON(),e,bev=0);box((0,1.25,2.95),(2.5,2.6,.1),c,e,bev=0)
    v=emp((HX,2.47,HZ),e);box((0,0,0),(.80,.04,.72),mat('ventf',(.30,.33,.30),.5,.4),v,bev=.01);[box((0,-.025,-.26+i*.074),(.62,.02,.030),BLK(),v,bev=0) for i in range(8)]
    r=random.Random(k+5)
    for i in range(16): a=i*2*pi/16;box((HX+.37*cos(a)*1.02,2.49,HZ+.33*sin(a)),(r.uniform(.05,.13),.05,r.uniform(.05,.10)),CON(),e,bev=.012,rot=(r.random(),a+r.random(),r.random()))
    if bunk: box((-.72,1.2,.42),(.92,2.2,.07),IRON(),e);[box((-.72+q*.42,y,.2),(.05,.05,.42),IRON(),e) for q in(-1,1) for y in(.18,2.2)];box((-.72,1.2,.53),(.88,2.12,.16),mat('mtr',(.55,.50,.40),.9),e,bev=.05);sph((-.72,.52,.66),(.42,.30,.11),WHT(),e)
    box((.62,2.36,1.12),(.46,.26,.10),WHT(),e,bev=.04);cyl((.62,2.38,1.27),.018,.2,STEEL(),e);box((-.55,2.38,2.10),(1.1,.22,.04),WOOD(),e);[box((-.95+i*.075,2.38,2.23+.012*(i%3)),(.06,.15,.22),mat('bk%d'%(i%4),[(.5,.08,.05),(.06,.2,.35),(.1,.3,.15),(.6,.4,.1)][i%4],.6),e,bev=.004) for i in range(6)];cyl((-.25,2.36,2.17),.045,.1,STEEL(),e);box((1.17,1.7,1.35),(.02,.42,.6),mat('twl',(.62,.60,.55),.95),e,bev=.008)
    b=emp((0,0,0),e)
    if bars: [cyl((-1.2+i*.2,0,1.45),.024,2.9,IRON(),b,v=12) for i in range(13)];[box((0,0,z),(2.5,.05,.06),IRON(),b,bev=0) for z in(.12,1.45,2.75)]
    return e,v,b
def blanket(p,x=-.72,y0=.92): 
    m=mat('blnk',(.16,.19,.24),.95,noise=20);sph((x,y0+.55,.66),(.44,.72,.28),m,p);sph((x,y0+.05,.74),(.43,.24,.30),m,p);sph((x-.02,y0+1.0,.64),(.40,.55,.22),m,p);box((x,y0+.62,.60),(.90,1.45,.10),m,p,bev=.05)
def block(n=6,lit=True):
    """Broadway: two rows of cells left and right, three tiers"""
    floor((.10,.10,.095),.10);L=[]
    for s in(-1,1):
        for j in range(3):
            z=j*2.5;box((s*3.45,n*1.0,z+2.42),(2.2,n*2+4,.16),MNT(),bev=0);box((s*4.4,n*1.0,z+1.2),(.1,n*2+4,2.4),CRM() if j else MNT(),bev=0)
            if j: tube([(s*2.42,-2,z+.75),(s*2.42,n*2+2,z+.75)],.025,IRON());tube([(s*2.42,-2,z+.4),(s*2.42,n*2+2,z+.4)],.018,IRON())
            for i in range(n+1):
                y=i*2-1;box((s*3.4,y,z+1.2),(1.95,.14,2.4),CRM(),bev=0)
                for q in range(1,9): cyl((s*2.55,y+q*.222,z+1.2),.018,2.4,IRON(),v=8)
                if j<2 and (i+j)%2==0: sph((s*3.6,y+1.0,z+.65),(.5,.75,.28),mat('blnk',(.16,.19,.24),.95,noise=20),seg=20)
            box((s*2.55,n*1.0,z+1.35),(.04,n*2+4,.05),IRON(),bev=0)
    box((0,n*2+2,4),(8,.2,8),CRM(),bev=0);box((0,n,8.0),(9,n*2+6,.1),CON(),bev=0)
    for i in range(4): y=i*3.6;cyl((0,y,6.55),.30,.18,IRON(),r2=.08);cyl((0,y,7.3),.012,1.4,IRON(),v=6);b=sph((0,y,6.42),.11,mat('blb%d'%i,(1,.80,.5),.5,emit=10));l=light((0,y,6.3),(0,y,0),500,.25,(1,.80,.52),'SPOT',2.0);L.append((l,b,i))
    return L
def duct(w=1.25):
    """the utility corridor behind the cells"""
    c=CON();r=random.Random(3);floor((.06,.06,.06),.7)
    for s in(-1,1): box((s*(w/2+.1),3,4),(.2,14,10),c,bev=0)
    box((0,9,4),(2,.2,10),c,bev=0)
    for i in range(9): x=(-1 if i%2 else 1)*(w/2-.07-.04*(i%3));y=.2+i*.75;cyl((x,y,4.5),r.uniform(.035,.075),9,[IRON(),mat('rust',(.28,.10,.04),.7,.3,noise=8),mat('copr',(.50,.22,.10),.4,.8)][i%3],v=16);[tor((x,y,z),.085,.02,IRON()) for z in(1,3,5)]
    for z in(2.3,4.4,6.5): [tube([(-w/2,y,z),(w/2,y,z)],.03,IRON()) for y in(1.0,2.6,4.4)]
    tube([(-w/2+.12,0,2.7),(-w/2+.12,8,2.7)],.05,mat('rust'))
def loft():
    W_((.03,.03,.045),.5);box((0,3,2),(9,.15,5),CON());floor((.10,.075,.05),.6);[box((x,2.85,2),(.16,.16,4.4),WOOD()) for x in(-2.4,-.8,.8,2.4)];[box((0,y,3.35),(9,.16,.18),WOOD()) for y in(.3,1.9)];tube([(-4,2.7,2.7),(4,2.7,2.7)],.07,mat('rust',(.28,.10,.04),.7,.3,noise=8))
    cyl((0,.6,3.05),.012,.7,IRON(),v=6);cyl((0,.6,2.72),.17,.12,IRON(),r2=.05);sph((0,.6,2.64),.07,mat('blbw',(1,.75,.4),.5,emit=14));beam((0,.6,2.7),(0,.6,0),1.3,(1,.78,.45),.30);return light((0,.6,2.6),(0,.6,0),190,.10,(1,.74,.42),'POINT')
def rock(x,y,s,sd=1,z=0,m=None):
    r=random.Random(sd);m=m or mat('rock',(.11,.095,.085),.85,noise=3);return [sph((x+r.uniform(-1,1)*s,y+r.uniform(-.4,.4)*s,z+r.uniform(-.2,.35)*s),(r.uniform(.4,.8)*s,r.uniform(.4,.7)*s,r.uniform(.35,.7)*s),m,rot=(r.random(),r.random(),r.random()),seg=9) for _ in range(9)]
def smooth_off(L):
    for o in L:
        for q in o.data.polygons: q.use_smooth=False
def island(x=0,y=14,k=1.,lit=.4):
    e=emp((x,y,0));e.scale=(k,)*3;r=random.Random(8);rk=mat('rock',(.11,.095,.085),.85,noise=3);L=[]
    for i in range(46): a=r.random()*2*pi;q=r.random()**.5;h=(1-q)*1.0+.25;L.append(sph((4.6*q*cos(a),1.7*q*sin(a),h*.45),(r.uniform(.7,1.2),r.uniform(.6,1.),h*.9+.25),rk,e,rot=(r.random()*.4,r.random()*.4,r.random()*3),seg=9))
    smooth_off(L);w=mat('chw',(.46,.42,.34),.85,noise=3);on=mat('won',(1,.6,.2),.5,emit=2.0);off=mat('woff',(.04,.06,.1),.1)
    box((0,0,1.75),(4.6,1.1,1.5),w,e);box((0,0,2.55),(4.75,1.2,.12),w,e);box((0,.1,2.75),(3.2,.6,.3),w,e);[box((q*2.0,-.1,1.55),(.9,1.3,1.3),w,e) for q in(-1,1)]
    for i in range(13):
        for z in(1.45,1.95): box((-2.1+i*.35,-.56 if abs(-2.1+i*.35)<1.5 else -.76,z),(.13,.03,.32),on if r.random()<lit else off,e,bev=0)
    cyl((3.0,-.2,1.9),.16,2.6,WHT(),e,v=20,r2=.11);cyl((3.0,-.2,3.25),.2,.08,IRON(),e,v=20);cyl((3.0,-.2,3.4),.10,.24,mat('lh',(1,.92,.7),.4,emit=16),e,v=16);cyl((3.0,-.2,3.6),.15,.16,IRON(),e,v=16,r2=.02)
    for a in(-1,1):
        for b in(-1,1): cyl((-3.3+a*.18,b*.18,1.8),.025,1.9,IRON(),e,v=8)
    cyl((-3.3,0,2.95),.34,.5,mat('tank',(.40,.16,.10),.7),e,v=24);cyl((-3.3,0,3.28),.36,.2,mat('tank'),e,v=24,r2=.03);cyl((1.3,.1,3.1),.09,.9,CON(),e,v=16)
    tw=(-2.6,-1.35);[cyl((tw[0]+a*.16,tw[1]+b*.16,1.0),.022,1.6,IRON(),e,v=8) for a in(-1,1) for b in(-1,1)];box((tw[0],tw[1],1.95),(.5,.5,.36),w,e);box((tw[0],tw[1]-.02,2.0),(.42,.5,.16),on,e,bev=0);box((tw[0],tw[1],2.17),(.6,.6,.07),IRON(),e)
    p=emp((3.0,-.2,3.4),e);B=beam((0,0,0),(0,-13,-1.2),1.5,(1,.93,.72),.55,.05,p);B2=beam((0,0,0),(0,13,.3),1.5,(1,.93,.72),.4,.05,p);return e,p,(B,B2)
def skyline(y=34,x0=-14,x1=14):
    r=random.Random(11);m=mat('skyl',(.03,.04,.075),.9);x=x0
    while x<x1: w=r.uniform(.7,1.5);h=r.uniform(.8,3.0)*(1.4 if abs(x-3)<4 else .8);box((x,y,h/2),(w,.6,h),m,bev=0);[box((x+r.uniform(-.35,.35)*w,y-.32,r.uniform(.15,.95)*h),(.07,.02,.09),mat('sw',(1,.70,.32),.5,emit=3),bev=0) for _ in range(7)];x+=w*.92
def moon(x=-3.5,y=36,z=10,r=1.1): sph((x,y,z),r,mat('moonm',(.95,.93,.82),.9,emit=2.2))
def stars_(n=80,y=38,z0=4,z1=22):
    r=random.Random(6);m=mat('star',(1,.95,.8),.5,emit=5);[sph((r.uniform(-14,14),y,r.uniform(z0,z1)),r.uniform(.02,.055),m,seg=6) for _ in range(n)]
def fog(y,z=.5,n=7,k=1.,a=.10):
    """soft low fog banks"""
    m=bpy.data.materials.new('fog');m.use_nodes=True;q=m.node_tree;q.nodes.clear();N=q.nodes.new;K=q.links.new;o=N('ShaderNodeOutputMaterial');mx=N('ShaderNodeMixShader');tr=N('ShaderNodeBsdfTransparent');em=N('ShaderNodeEmission');em.inputs[0].default_value=(.32,.42,.62,1);em.inputs[1].default_value=.8;lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;s=N('ShaderNodeMath');s.operation='SUBTRACT';s.inputs[0].default_value=1;K(lw.outputs['Facing'],s.inputs[1]);pw=N('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.;K(s.outputs[0],pw.inputs[0]);mu=N('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=a;K(pw.outputs[0],mu.inputs[0]);K(mu.outputs[0],mx.inputs[0]);K(tr.outputs[0],mx.inputs[1]);K(em.outputs[0],mx.inputs[2]);K(mx.outputs[0],o.inputs[0])
    r=random.Random(int(y*7));F=[]
    for i in range(n): f=sph((r.uniform(-6,6)*k,y+r.uniform(-1,1),z+r.uniform(-.1,.3)),(r.uniform(2.2,4)*k,.8,r.uniform(.3,.6)*k),m,seg=24);f.visible_shadow=False;F.append(f)
    return F
def bridge(y=30,x=0,k=1.,col=(.55,.09,.03)):
    e=emp((x,y,0));e.scale=(k,)*3;m=mat('ggb',col,.6);box((0,0,1.5),(26,.35,.16),m,e,bev=0)
    for d in(-1,1):
        for q in(-.14,.14): box((d*4.2,q,2.9),(.34,.12,5.8),m,e,bev=0)
        [box((d*4.2,0,z),(.30,.34,.22),m,e,bev=0) for z in(2.4,3.6,4.7,5.7)]
    P=[(-4.2+8.4*i/16,0,1.75+3.95*((i/8-1)**2)) for i in range(17)];tube(P,.045,m,e);[cyl((p[0],0,(p[2]+1.5)/2),.012,max(.02,p[2]-1.5),m,e,v=6) for p in P]
    for d in(-1,1): Q=[(d*(4.2+7*i/8),0,5.7-4.1*(i/8)**.8) for i in range(9)];tube(Q,.045,m,e);[cyl((p[0],0,(p[2]+1.5)/2),.012,max(.02,p[2]-1.5),m,e,v=6) for p in Q]
    return e
def night(m=True):
    W_((.018,.035,.10),1.0,(.06,.12,.24));stars_();
    if m: moon()
def moonkey(t,e=260,x=-2.2,y=2.6,z=4.): light((x,t[1]+y,t[2]+z-1.2),t,e,.35,MOON)
def roof():
    night();r=mat('roofm',(.10,.10,.105),.85,noise=8);box((0,2.5,-.1),(16,9,.2),r);box((0,7,.18),(16,.25,.36),CON());cyl((1.75,3.2,1.6),.36,3.4,mat('stack',(.24,.15,.11),.85,noise=5));tor((1.75,3.2,3.3),.37,.06,CON());box((-2.4,3.4,.4),(1.2,1.0,.8),CON());skyline(30)
    [cyl((x,y,.28),.12,.56,STEEL(),v=20) for x,y in((-1.2,5),(3.2,4.6))];h=emp((-.0,1.35,.12));cyl((0,1.0,.06),.46,.24,IRON(),v=40);cyl((0,1.0,.185),.41,.01,BLK(),v=40);lid=emp((0,1.46,.2));cyl((0,-.46,.03),.47,.06,STEEL(),lid,v=40);cyl((0,-.46,.10),.2,.1,STEEL(),lid,v=24,r2=.05);return lid
def shore():
    night(False);moon(3.2,36,9,1.);s=Sea(0,13,34,26,120,.075);sm=smooth_off;[sm(rock(x,y,k,i)) for i,(x,y,k) in enumerate(((-2.6,.9,.9),(2.7,1.3,1.),(-3.8,2.6,1.1),(3.9,3.,1.2)))];box((0,-4.3,-.18),(16,10,.4),mat('sand',(.13,.11,.09),.9,noise=9));skyline(34);return s
# ================================================================ HOOK
def bed_(k=0,x=0,eyes=False): 
    e,v,b=cell(x);blanket(e);d=Dummy(k,eyes=eyes);d.lie((x-.72,.47,.93));return e,v,b,d
def a_reach():
    W_((.03,.04,.07),.5);e,v,b,d=bed_();d.seam.hide_render=True;light((.55,-.20,2.55),(-.62,-.75,1.45),120,.12,WARM);floor((.09,.09,.085),.15);g=person('guard',(-.62,-.70,0),pi,'flat');box((0,-4.6,2),(12,.1,7),mat('farw',(.10,.12,.12),.9));g.root.location=(-.62,-.70,0);light((.8,1.2,2.5),(-.6,-.5,1.5),95,.12,WARM);light((-1.9,-1.8,2.7),(-.6,-.6,1.5),190,.2,COOL);tc=torch_(g.elb[0]);tc.scale=(.8,)*3;B=beam((0,0,0),(0,3,0),.42,(1,.92,.72),.30,.03);SP=light((0,-1,1.3),(0,1,.8),260,.04,(1,.92,.72),'SPOT',.5);light((1.6,-2.6,2.9),(-.3,0,1.),120,.2,MOON)
    def u(p,t):
        a=ease((t-.45)/1.5);g.pose(la=(1.25,-.05),le=.1,ra=(1.55*a,-.10*a),re=.5*(1-a)+.02,head=(.20*a,0,-.10+.35*(1-a)),look=(0,-.6*a),lid=.1,brow=-.35,browz=.02,lean=.14*a);g.live(t);lib.bpy.context.view_layer.update();o=g.elb[0].matrix_world@Vector((0,-.02,-.52));tg=Vector(mix((1.1,1.3,1.6),(-.62,.45,1.0),ease(t/.9)));B.location=o;aim(B,tg);SP.location=o;aim(SP,tg);camh(mix((.75,2.05,.95),(.30,1.65,1.42),ease(p)),mix((-.45,-.2,1.25),(-.62,-.1,1.18),ease(p)),25,t,.014)
    return u
def a_sleep():
    W_((.03,.04,.07),.5);e,v,b,d=bed_();d.seam.hide_render=True;light((.9,-.6,1.9),(-.6,.5,.9),42,.12,WARM);light((.4,2.0,2.2),(-.7,.5,.9),45,.2,MOON);h=emp((0,0,0),None,(-.10,0,.12));arm_(h,(.05,-1.2,.35))
    def u(p,t): a=ease(t/1.05);h.location=mix((-.50,-.75,1.62),(-.56,.10,1.36),a);k=max(0,t-1.05);d.lie((-.72+.05*ease(k*5),.47,.93),tilt=.25-.35*ease(k*5));camh(mix((.95,.75,1.20),(.45,.55,1.12),ease(p)),(-.62,.36,1.04),29,t,.008,2.0,focus=(-.4,.45,.95))
    return u
def a_fall():
    W_((.03,.04,.07),.5);e,v,b,d=bed_();light((.9,2.3,1.6),(.45,.6,.35),38,.10,WARM);light((1.0,-.7,2.2),(-.2,.6,.4),75,.12,WARM);light((.8,2.2,2.2),(-.5,.6,.5),75,.2,MOON);h=emp((-.56,.10,1.36),None,(-.10,0,.12));arm_(h,(.05,-1.2,.35));no=[sph((0,0,-9),s,mat('wax'),seg=10) for s in(.035,.025,.02)]
    def u(p,t):
        f=max(0,t-.28);T=.42
        if f<T: q=f/T;pos=(-.72+.82*q,.47+.10*q,.93+.42*q-1.02*q*q);ang=q*3.4
        else: q=f-T;pos=(.10+.42*(1-math.exp(-q*2.2)),.57+.05*q,.33+.20*abs(sin(q*7.5))*math.exp(-q*5));ang=3.4+2.88*(1-math.exp(-q*2.6))
        R=(Matrix.Rotation(1.0*(ease((f-T)/.7) if f>T else 0),3,'Z')@Matrix.Rotation(ang*(1 if f else 0)+(.35*ease((f-T)/.7) if f>T else 0),3,'Y')@Matrix(((0,-1,0),(0,0,-1),(1,0,0))));d.e.location=pos;d.e.rotation_euler=R.to_euler()
        if d.nose: d.nose.hide_render=f>T
        for i,o in enumerate(no): o.location=(.35+.5*(f-T)*(i+1)*.8,.3-.35*(f-T)*(i-1),max(.03,.25+.9*(f-T)-3.5*(f-T)**2)) if f>T else (0,0,-9)
        h.location=(-.56,.10-.35*ease((t-.7)*2),1.36);camh((mix(1.05,1.0,p),mix(1.95,1.72,p),mix(.62,.26,ease(p))),mix((-.55,.45,.95),(.42,.56,.32),ease((t-.2)*2.6)),23,t,.01+.04*math.exp(-abs(f-T)*9)*(f>T))
    return u
def a_gone():
    W_((.03,.04,.07),.5);e,v,b=cell(0,bars=False);blanket(e);v.location=(HX-.62,2.30,.36);v.rotation_euler=(-.25,.9,.15);d=Dummy(0);d.e.location=(.08,1.25,.34);d.e.rotation_euler=(-.35,-.35,.55);d.nose.hide_render=True;box((HX,3.3,.6),(2,.1,2),mat('dkk',(.012,.02,.035),1));vl=light((HX,3.0,.9),(HX,2.0,.2),30,.1,MOON);light((-.9,.2,2.6),(.2,1.3,.4),75,.12,WARM);light((.9,.3,2.4),(.4,2.4,.5),40,.2,WARM)
    def u(p,t): q=ease((t-.55)/1.2);camh(mix((.80,-.35,.75),(HX+.08,1.35,.52),q),mix((.12,1.2,.38),(HX,2.55,.45),ease((t-.35)/.8)),mix(30,26,q),t,.008,2.5,focus=mix((.1,.95,.36),(HX,2.45,.45),ease((t-.4)/.6)))
    return u
def a_fake():
    W_((.03,.04,.07),.5);e,v,b=cell(0,bars=False);blanket(e);floor((.09,.09,.085),.15);g=person('guard',(.30,-.55,0),0+pi,'open');g.root.rotation_euler.z=0;g.root.location=(.35,2.0,0);g.root.scale=(.95,)*3;light((-.6,.2,2.4),(.3,1.8,1.5),95,.15,WARM);light((1.0,.9,2.6),(.3,1.9,1.5),60,.2,MOON);d=Dummy(0);d.e.scale=(.95,)*3;d.nose.hide_render=True
    def u(p,t): a=ease(t/.35);g.wide(1.24);g.mouth('open');g.pose(la=(1.75,-.22),ra=(1.75,-.22),le=.75,re=.75,browz=.05,brow=.3,look=(0,-.6),head=(.16,0,0));g.live(t);d.e.location=(.35,1.40,.86+.02*sin(t*30)*(1-p));d.e.rotation_euler=(-.10,.05*sin(t*26),.12);camh(mix((.35,-.35,1.2),(.35,.10,1.36),ease(p)),(.35,1.8,1.32),32,t,.012+.01*(1-p))
    return u
# ================================================================ THE ROCK
def b_island():
    night(False);moon(-2.8,36,9.5,1.2);s=Sea(0,14,44,44,130,.10);e,pv,_=island(0,14);clouds(33,8,6,(.10,.13,.22));fog(9.5,.35);fog(17,.5);light((-7,3,9),(0,14,1),2600,1.2,MOON);light((3,4,3),(0,13,1.8),260,.5,WARM);skyline(35)
    def u(p,t): s.set(t);pv.rotation_euler.z=-.9+t*.95;q=ease(p);camh(mix((-4.2,-3.0,3.8),(.6,3.0,1.5),q),mix((0,14,1.7),(.2,14,2.0),q),mix(30,34,q),t,.02,roll=.02*(1-q))
    return u
def b_bay():
    W_((.10,.09,.20),1.0,(.80,.34,.16));s=Sea(0,14,50,50,130,.09,(.03,.05,.10));island(1.2,17,.8,.7);bridge(34,-5,1.0);clouds(36,8,8,(.75,.36,.30));light((-8,8,6),(1,17,2),2600,1.5,(1,.58,.30));light((0,2,4),(1,16,2),500,2,(.5,.5,1));T=text('1962',(0,9,4.55),1.45,mat('ttl',(1,.86,.60),.4,emit=1.6),ext=.06);b=emp();box((0,0,.10),(.5,1.2,.28),mat('btr',(.40,.07,.04),.5),b,bev=.08);box((0,.1,.38),(.34,.4,.34),WHT(),b);cyl((0,.35,.7),.018,.7,IRON(),b)
    def u(p,t): s.set(t);x=2.4-t*.7;b.location=(x,6.5,float(s.h(x,6.5,t))+.05);b.rotation_euler=(.06*sin(t*2.4),.10*sin(t*1.9),pi/2);k=ease((t-1.25)*4);T.scale=(max(.001,k*(1+.15*max(0,1-abs((t-1.5)*6)))),)*3;camh(mix((-1.4,-1.0,.75),(.3,-2.2,2.1),ease(p)),mix((.4,14,2.2),(.3,14,3.0),ease(p)),30,t,.02)
    return u
def b_water():
    night(False);s=Sea(0,7,18,18,150,.24,(.010,.05,.085),.06);island(1,20,.8);fog(12,.5);light((-3,8,5),(0,2,0),900,.4,MOON);light((3,-2,3),(0,3,0),150,.4,COOL);b=emp();cyl((0,0,.1),.42,.34,mat('buoy',(.65,.06,.03),.4),b,v=32,bev=.05);[cyl((.2*cos(a),.2*sin(a),.62),.025,.8,IRON(),b,v=8) for a in(0,2.1,4.2)];sph((0,0,1.06),.10,mat('blr',(1,.12,.05),.4,emit=9),b);bl=light((0,-.2,1.1),(0,0,0),30,.1,(1,.12,.05),'POINT');bl.parent=b
    def u(p,t): s.set(t*1.25);z=lambda x,y:float(s.h(x,y,t*1.25));b.location=(.55,3.6,z(.55,3.6));b.rotation_euler=(.30*sin(t*2.6),.34*sin(t*2.1+1),0);bl.data.energy=60*(sin(t*7)>0);y=-1.4+t*.75;camh((-.2+.2*p,y,max(.42,z(0,y+.4)+.42)),(.45,4,.55),25,t,.05,roll=.10*sin(t*2.2))
    return u
def b_tower():
    night();s=Sea(0,16,44,30,90,.10);skyline(33);g=person('guard',(0,.6,0),.05,'flat');box((0,.6,-.06),(3.0,2.2,.12),CON());[cyl((x,y,1.3),.045,2.7,IRON()) for x in(-1.4,1.4) for y in(-.4,1.6)];[tube([(-1.4,-.4,z),(1.4,-.4,z)],.03,IRON()) for z in(.55,.98)];box((0,.6,2.72),(3.2,2.4,.14),mat('tank',(.40,.16,.10),.7));rf=emp((0,-.36,.98));cap((-.55,0,-.18),(-.1,0,0),.04,WOOD(),rf);cap((-.1,0,0),(.62,0,.22),.022,DST(),rf);light((-1.5,-2.0,2.4),(0,.5,1.5),130,.15,WARM);light((1.7,2.0,2.4),(0,.6,1.5),180,.3,MOON);sl=emp((.95,-.25,1.35));cyl((0,-.05,0),.2,.3,DST(),sl,(pi/2,0,0),32);cyl((0,-.21,0),.17,.02,mat('slm',(1,.95,.8),.3,emit=9),sl,(pi/2,0,0));B=beam((0,-.2,0),(0,-7,-1.2),1.3,(1,.95,.8),.5,.16,sl)
    def u(p,t): s.set(t);a=.9*sin(t*1.6-.6);sl.rotation_euler.z=-.55+a;g.pose(la=(1.15,-.15),ra=(1.05,-.05),le=.55,re=.6,head=(.05,0,-.4+.5*sin(t*1.6-.4)),look=(.6*sin(t*1.6-.3),-.1),lid=.28,brow=-.3);g.live(t);camh(mix((-.8,-3.2,.55),(-.15,-2.3,1.25),ease(p)),(.10,.4,1.62),31,t,.014)
    return u
# ================================================================ THE WEAK SPOT
def daycell(k=0,**q):
    W_((.07,.08,.11),.6);e,v,b=cell(0,k=k,**q);return e,v,b
def c_morris():
    e,v,b=daycell(bars=False);c=person('con',(-.52,1.30,.17),.95,'flat',seed=0);[setattr(l.rotation_euler,'x',-1.4) for l in c.leg];light((-.2,-1.2,2.6),(-.2,1.2,1.3),120,.15,WARM);light((1.0,.4,2.5),(-.4,1.2,1.3),70,.2,COOL);gobo((.4,2.4,1.4),(-1.2,-3.2,3.0),420,(1,.80,.5),5,2)
    def u(p,t): q=ease((t-.75)*3.5);[setattr(l.rotation_euler,'x',-1.4) for l in c.leg];c.pose(la=(.8,.1),ra=(.8,.1),le=.9,re=.9,head=(.05+.22*q,0,.05+.45*q),look=(.7*q,-.7*q),lid=.18,brow=.1-.3*q,browz=.02*q);c.live(t);c.mouth('smirk' if t>1.35 else 'flat');camh(mix((.75,-.35,1.15),(.55,.12,1.45),ease(p)),mix((-.42,1.15,1.32),(-.40,1.12,1.38),ease(p)),33,t,.01,2.8,focus=(-.45,1.1,1.5))
    return u
def crumbs(n,o,sd=1):
    r=random.Random(sd);Q=[]
    for i in range(n): s=r.uniform(.012,.036);Q.append((sph((0,0,-9),(s,s*r.uniform(.6,1),s),CON(),seg=7),r.uniform(-.36,.36),r.uniform(0,1.4),r.uniform(-.5,.5),r.uniform(.2,.9)))
    def u(t):
        for q,x,d,vx,vy in Q:
            f=t-d;q.location=(o[0]+x+vx*f*.5,o[1]-.05-vy*f*.5,max(.025,o[2]-3.2*f*f)) if f>0 else (0,0,-9)
    return u
def c_vent():
    e,v,b=daycell(bars=False);light((-.3,.6,1.7),(HX,2.45,.5),34,.08,WARM);light((1.0,1.2,1.4),(HX,2.45,.5),16,.15,COOL);h=emp((0,0,0),None,(0,0,0));sl=mat('denim',(.085,.16,.31),.8,noise=30);arm_(h,(-1.0,-.45,.22),sl);cr=crumbs(34,(HX-.25,2.44,.78),3);ck=[tube([(HX-.42+.02*i,2.475,.80-.05*i),(HX-.55-.05*i,2.476,.90+.03*i),(HX-.60-.12*i,2.476,.98-.10*i)],.007,BLK()) for i in range(4)]
    def u(p,t): a=ease(t/.5);sc=.03*sin(t*17)*(t>.5);h.location=mix((-.4,1.4,1.0),(HX-.30+sc,2.28,.82+sc*.5),a);cr(t-.5);v.rotation_euler.y=.012*sin(t*17)*(t>.5);camh(mix((-.35,1.05,.95),(.10,1.35,.62),ease(p)),(HX-.1,2.45,.58),27,t,.008,2.2,focus=(HX-.2,2.4,.7))
    return u
def c_trio():
    W_((.05,.06,.09),.55);floor((.09,.09,.085),.12);P=[]
    for i in range(3): e,v,b=cell((i-1)*2.62,k=i);c=person('con',((i-1)*2.62+.15,-.95,0),0,'smirk' if i!=1 else 'flat',seed=i);P.append(c);light(((i-1)*2.62-.9,-3.1,2.6),((i-1)*2.62+.1,-1.0,1.5),120,.15,WARM);light(((i-1)*2.62+.7,.1,2.6),((i-1)*2.62+.1,-1.0,1.5),80,.2,COOL)
    def u(p,t):
        for i,c in enumerate(P): q=ease((t-.25-i*.6)*4);c.pose(la=(1.3,.12),ra=(1.3,.12),le=.55,re=.55,brow=-.3*q,browz=.02*q,look=(.7*(1-q)*(1 if i<2 else -1),0),head=(0,0,(.3 if i<2 else -.3)*(1-q)),lid=.2);c.live(t+i);c.mouth('smirk' if q>.6 and i!=1 else 'flat')
        q=ease(t/2.35);x=mix(-2.7,2.5,q);camh((x+.15,-2.95,1.42),(x+.12,-1.0,1.46),31,t,.012)
    return u
def c_spoon():
    W_((.02,.025,.045),.5);box((0,3,1.5),(8,.1,6),mat('bk',(.03,.045,.06),.9));sp=spoon(k=2.1);h=emp((0,0,0));sph((0,0,0),(.17,.15,.17),SK(),h);[cap((-.13,-.12,.10-.075*i),(.08,-.17,.10-.075*i),.042,SK(),h) for i in range(4)];cap((.02,.10,-.10),(.25,.5,-1.1),.16,mat('denim',(.085,.16,.31),.8,noise=30),h);k=light((-1.2,-1.4,2.4),(0,0,1.7),60,.10,WARM);g=light((1.5,-.6,2.2),(0,0,1.7),80,.06,(.9,.95,1));rim(110,(0,0,1.6),1.4);gl=[box((0,0,0),(a,.004,b),mat('glint2',(1,1,.95),.3,emit=14),None,bev=0) for a,b in((.012,.42),(.30,.010))]
    def u(p,t):
        a=ease(t/.38);z=mix(.4,1.62,a);h.location=(0,0,z-.42);sp.location=(0,-.06,z+.38);r=.5-1.0*ease(t/1.2);sp.rotation_euler=(0,.05*sin(t*3),r);s=max(0,1-abs(t-.52)*5)
        for o in gl: o.location=(-.06,-.18,2.13);o.scale=(s+.001,)*3;o.rotation_euler=(0,.6*t,0)
        camh(mix((.12,-2.4,1.45),(0,-1.75,1.62),ease(p)),(0,0,1.68),33,t,.01,2.5,focus=(0,-.05,1.9))
    return u
def c_dig():
    W_((.03,.04,.07),.5);e,v,b=cell(0,bars=False);v.location=(HX+.5,2.2,.37);v.rotation_euler=(-.3,0,-.5);c=person('con',(HX-.16,1.72,-.47),pi-.25,'flat',seed=0);light((-.45,2.35,1.75),(HX-.1,1.7,.9),26,.10,WARM);k=light((-.7,.9,1.8),(HX-.1,2.2,.7),44,.08,WARM);m=light((1.0,.5,2.2),(HX-.1,2.,.6),35,.15,MOON);fl=light((HX,2.9,.6),(HX,2.,.5),18,.05,WARM);sp=spoon(p=c.elb[1],k=1.);sp.location=(0,-.04,-.40);sp.rotation_euler=(pi+.2,0,0);cr=crumbs(60,(HX,2.46,.72),5);box((HX,3.2,.6),(2.,.1,2),CON());T=[box((.93+(i%5)*.045-(.09 if i%5==4 else 0),2.485,1.45-.17*(i//5)),(.014,.01,.13),mat('chlk',(.85,.85,.8),.9,emit=.25),bev=0,rot=(0,-1.0 if i%5==4 else .05*sin(i*3),0)) for i in range(25)]
    def u(p,t):
        s=sin(t*21);c.pose(ra=(1.35+.16*s,-.18),re=.35+.2*s,la=(.9,.3),le=.8,lean=.10,head=(.15,0,.12*sin(t*3)));c.live(t);cr((t*1.0)%1.7);k.data.energy=44*(.5+.5*(sin(t*9)>-.2));m.data.energy=35*(1.4-.8*(sin(t*9)>-.2))
        for i,o in enumerate(T): o.hide_render=i>t*17
        if t<.95: camh(mix((-.55,.15,1.25),(-.25,.55,1.0),t),mix((HX,2.3,.72),(HX+.1,2.4,.85),t),25,t,.014)
        else: camh(mix((-.80,2.20,1.15),(-.62,2.25,.95),(t-.95)),mix((.38,1.72,.82),(.42,1.82,.76),t-.95),17,t,.012)
    return u
# ================================================================ BEHIND THE WALL
def wallhole(y=0,m=None):
    m=CON();x=0;w=[box((-2.5+0,y,2),(4.28,.18,4),m,bev=0),box((2.5,y,2),(4.28,.18,4),m,bev=0),box((0,y,.06),(.74,.18,.12),m,bev=0),box((0,y,2.4),(.74,.18,3.2),m,bev=0)];r=random.Random(9)
    for i in range(18): a=i*2*pi/18;box((.39*cos(a),y-.06,.46+.36*sin(a)),(r.uniform(.06,.16),.10,r.uniform(.05,.12)),m,bev=.015,rot=(r.random(),a+r.random(),r.random()))
def d_hole():
    W_((.015,.02,.035),.5);wallhole();floor((.06,.06,.06),.8);[cyl((x,-.28,2.5),r_,5,q,v=16) for x,r_,q in((-.95,.07,mat('rust',(.28,.10,.04),.7,.3,noise=8)),(-.72,.045,IRON()),(1.0,.08,mat('copr',(.50,.22,.10),.4,.8)))];tube([(-3,-.25,1.7),(3,-.25,1.7)],.05,mat('rust'));cv=emp((0,-.02,.46));box((0,0,0),(.72,.08,.64),CON(),cv,bev=.02);c=person('con',(0,1.35,0),0,'flat',seed=0);c.root.rotation_euler=(1.35,0,0);c.root.location=(0,1.9,.28);bl=light((0,1.5,1.4),(0,0,.4),60,.12,WARM);B=beam((0,.8,.75),(0,-1.9,.1),.75,(1,.75,.45),.5,.3);light((-1.3,-1.6,1.9),(0,-.1,.6),36,.12,COOL);f=light((.6,-1.7,.9),(0,-.2,.5),0,.1,WARM)
    def u(p,t):
        a=max(0,t-.55);cv.location=(0,-.02-.75*min(1,a*2.4),.46-min(.42,2.6*a*a));cv.rotation_euler=(min(1.5,3.6*a),0,.1*a);k=ease((t-.45)*3);bl.data.energy=60*k;bset(B,k);f.data.energy=16*k;q=ease((t-.85)/.7);c.root.location=(0,mix(1.95,1.30,q),.10);c.pose(head=(-1.20,.18*sin(t*4)*q,0),look=(.8*sin(t*4.2),.0),browz=.03,lid=.05,la=(2.6,.1),ra=(2.6,.1));c.live(t);c.mouth('open' if t>1.35 else 'flat');camh(mix((.7,-2.6,.75),(.12,-1.55,.52),ease(p)),(0,.0,.52),31,t,.01+.03*math.exp(-abs(t-.95)*9))
    return u
def climber(k,x,y,z,s=1): c=person('con',(x,y,z),pi,'flat',seed=k,scale=s);return c
def climb(c,t,z,f=2.1):
    s=sin(t*2*pi*f/2);c.root.location.z=z;c.pose(la=(2.75+.30*s,.10),ra=(2.75-.30*s,.10),le=.35-.3*s,re=.35+.3*s,head=(-.45,0,.08*s));c.leg[0].rotation_euler.x=-.55-.5*s;c.leg[1].rotation_euler.x=-.55+.5*s;c.live(t);c.body.rotation_euler.y=.06*s
def d_climb():
    W_((.02,.028,.05),.5);duct();c=climber(0,.05,2.0,2.3);light((-.3,.2,1.0),(.1,2,3.3),90,.12,WARM);light((0,3.4,8.5),(0,2,3),900,.3,MOON);beam((.1,3.2,8.8),(0,1.8,.5),.9,MOON,.35)
    def u(p,t): climb(c,t,2.2+t*1.1);camh((mix(-.28,-.1,p),.45,mix(.7,1.1,p)),(0.05,2.3,mix(4.6,5.4,p)),19,t,.02,roll=.12-.18*p)
    return u
def e_sew():
    loft_l=loft();P=[person('con',(x,y,-.30),rz,'flat',seed=k) for x,y,rz,k in((-1.05,1.45,.55,0),(1.05,1.45,-.55,1),(.0,2.05,0,2))];[setattr(l.rotation_euler,'x',-1.45) for c in P for l in c.leg];r=raft((0,.75,.0),.72);r.scale=(.80,.60,.42);[coat((x,2.55,2.25),k=.85,rz=.1*i,c=i) for i,x in enumerate((-2.0,-1.35,1.45,2.1))];light((-1.8,-1.8,2.3),(0,1.2,1.0),85,.2,WARM);light((2.4,.4,2.8),(0,1.4,1.0),90,.3,COOL);nd=[cap((0,-.02,-.36),(0,-.16,-.42),.008,STEEL(),c.elb[1]) for c in P]
    def u(p,t):
        for i,c in enumerate(P): s=sin(t*8+i*2);c.pose(la=(.95,-.05),le=.8,ra=(1.0+.22*s,-.05),re=.75+.45*s,head=(.30,0,.06*sin(t*3+i)),look=(.2,-.7),lid=.2);[setattr(l.rotation_euler,'x',-1.45) for l in c.leg];c.live(t+i)
        loft_l.data.energy=190*(.94+.06*sin(t*13));camh(mix((-1.9,-1.9,2.35),(.5,-2.2,1.55),ease(p)),(0,1.15,.92),29,t,.014)
    return u
def e_coats():
    loft();[coat(((i%2*2-1)*(.62+.10*(i%3)),-1.6+i*.42,2.2),k=.95,rz=.5*(i%2*2-1)+.2*sin(i),c=i) for i in range(11)];light((-1.2,-2.2,2.4),(0,.4,1.6),110,.2,WARM);light((1.5,2.5,2.8),(0,.5,1.6),120,.3,COOL);T=text('50+',(0,1.9,1.72),.85,mat('gq2',(1,.45,.02),.25,emit=1.6),ext=.06);c=person('con',(0,2.4,0),0,'smirk',seed=1);co=[o for o in lib.S.objects if o.type=='EMPTY' and o.parent is None and 2.1<o.location.z<2.3]
    def u(p,t):
        for i,o in enumerate(co): o.rotation_euler.y=.06*sin(t*3+i)
        k=ease((t-.45)*4.5);T.scale=(max(.001,k*(1+.25*max(0,1-abs((t-.7)*6)))),)*3;c.pose(la=(.2,.2),ra=(.2,.2),browz=.02);c.live(t);T.location.z=2.25;camh((.05*sin(t),mix(-3.0,-1.25,ease(p)),mix(1.35,1.65,p)),(0,1.8,1.75),28,t,.016)
    return u
# ================================================================ THE DOUBLES
def f_patrol():
    W_((.02,.03,.06),.5);e,v,b=cell(0);blanket(e);sl=person('con',(0,0,-30),0,'flat',seed=0);sl.head.parent=None;sl.head.location=(-.72,.83,.91);M=Matrix(((0,-1,0),(0,0,-1),(1,0,0)));sl.head.rotation_euler=(Matrix.Rotation(-.15,3,'Y')@M).to_euler();floor((.09,.09,.085),.12);box((0,-4.4,2),(12,.1,6),CRM());g=person('guard',(2.2,-1.0,0),-pi/2,'flat');tc=torch_(g.elb[0]);L=light((0,-1,1.3),(0,1,.8),700,.05,(1,.92,.72),'SPOT',.55);B=beam((0,0,0),(0,3,0),.75,(1,.92,.72),.28,.05);light((.4,-.3,2.6),(0,-1,1.4),70,.15,WARM);light((.9,2.2,2.4),(-.6,.6,.9),45,.2,MOON);light((-1,-2.8,3.2),(0,-1,1.4),100,.3,COOL)
    def u(p,t):
        x=2.3-t*1.55;g.root.location.x=x;q=ease((t-.75)*4)*(1-ease((t-1.9)*4));g.root.rotation_euler.z=-pi/2-.75*q;g.walk(t,1.6,.42*(1-.5*q),la=(1.3,-.05),le=.15,look=(.3,-.2),lid=.2,brow=-.2,head=(.05,0,-.35*q));lib.bpy.context.view_layer.update();o=g.elb[0].matrix_world@Vector((0,-.02,-.62));L.location=o;tg=Vector((x-1.4+.1*sin(t*3),1.2,.7));aim(L,tg);B.location=o;aim(B,tg);sl.pose(lid=1. if t<1.55 else .35,look=(.6,.3));sl.head.rotation_euler=(Matrix.Rotation(-.15,3,'Y')@M).to_euler();sl.idle(1.);camh(mix((.95,1.75,1.05),(.55,1.35,1.0),ease(p)),mix((-.35,-.1,1.15),(-.5,.0,1.05),ease(p)),24,t,.01)
    return u
def f_double():
    W_((.04,.05,.08),.5);e,v,b=cell(0,bars=False);c=person('con',(-.42,.75,0),.62,'flat',seed=0);d=Dummy(0);light((-.7,-1.4,2.3),(0,.7,1.5),95,.12,WARM);light((1.0,1.7,2.4),(0,.7,1.5),70,.2,COOL);h=[emp((0,0,0)) for _ in(0,1)]
    def u(p,t): q=ease((t-.75)*4);c.pose(la=(1.45,-.25),ra=(1.45,.22),le=.45,re=.35,look=(.7,0),head=(0,.10*q,.25),brow=.15,browz=.03,lid=.05+.3*q);c.live(t);c.mouth('flat' if t<.8 else 'smirk');d.e.location=(.42,.42,1.55+.01*sin(t*4));d.e.rotation_euler=(0,-.10*q,-.62);camh(mix((.1,-2.0,1.5),(.0,-1.45,1.58),ease(p)),(.0,.6,1.55),33,t,.01,2.6,focus=(0,.4,1.58))
    return u
def bench():
    W_((.03,.03,.05),.5);box((0,3,2),(9,.15,6),CON());box((0,.3,.86),(3.0,1.5,.08),WOOD());light((-1.2,-1.1,2.5),(0,.2,1.2),85,.10,WARM);light((1.4,1.2,2.4),(0,.2,1.2),70,.2,COOL)
def f_make():
    bench();sb=emp((-.42,-.05,.97));box((0,0,0),(.40,.24,.15),mat('soap',(.70,.72,.52),.35),sb,bev=.05);text('SOAP',(0,-.0,.078),.10,mat('soap2',(.42,.46,.30),.5),sb,rot=(0,0,0),ext=.004);bg=emp((.50,.25,.90));lathe([(.20,0),(.22,.04),(.21,.34),(.17,.42),(.19,.47)],mat('sack',(.62,.56,.44),.9,noise=12),bg,28,sy=.75);text('PLASTER',(0,-.195,.17),.07,BLK(),bg,ext=.004).visible_shadow=False;w=mat('plas',(.72,.70,.66),.85,noise=7);bl=emp((0,.35,1.32));sph((0,0,0),(.35,.32,.37),w,bl);sph((0,-.35,-.07),(.055,.065,.05),w,bl);[sph((.125*q,-.27,.045),(.095,.06,.10),w,bl) for q in(-1,1)];[sph((q*.345,.02,-.03),(.05,.075,.095),w,bl) for q in(-1,1)];hs=[emp((0,0,0)) for _ in(0,1)];dn=mat('denim',(.085,.16,.31),.8,noise=30);[arm_(h,(0,-1.0,-.1),dn) for h in hs]
    def u(p,t):
        a=ease(t*5);b=ease((t-.36)*5);sb.location.z=.97+.8*(1-a);bg.location.z=.90+1.*(1-b);s=ease((t-.1)*3);bl.scale=(1.06-.06*s+.03*sin(t*18),)*3
        for d,h in zip((-1,1),hs): h.location=(d*(.36+.02*sin(t*18)),.12,1.30+.05*sin(t*9+d));h.rotation_euler=(0,0,d*.25)
        camh(mix((.35,-1.9,1.85),(-.05,-1.45,1.5),ease(p)),(0,.25,1.18),30,t,.01+.02*math.exp(-abs(t-.2)*12)+.02*math.exp(-abs(t-.56)*12))
    return u
def f_hair():
    bench();d=Dummy(0,(0,.3,1.30));hb=[(o,Vector(o.location)) for o in d.hair];r=random.Random(2);hm=mat('conh0');F=[]
    for i in range(46): x=r.uniform(-.4,.4);F.append((tube([(0,0,0),(.05,0,.03),(.10,.01,0)],.006,hm),x,r.uniform(-.3,.3),r.uniform(0,.6),r.random()*6))
    sc=emp((0,0,0));[cap((0,0,0),(d_*.05,0,.36),.013,STEEL(),emp((0,0,0),sc,(0,d_*.10,0))) for d_ in(-1,1)];[tor((d_*.07,0,-.07),.05,.014,STEEL(),sc,(pi/2,0,0)) for d_ in(-1,1)]
    def u(p,t):
        a=ease((t-.45)/.35)
        for o,l in hb: o.location=(l.x,l.y,l.z+1.4*(1-a))
        for o,x,y,dl,q in F: f=t-dl;o.location=(x+.05*sin(f*6+q),.1+y,max(.91,2.0-1.9*f)) if f>0 else (0,0,-9);o.rotation_euler=(q+f*3,q,f*4)
        k=abs(sin(t*9));sc.location=(.52,.0,1.55);sc.rotation_euler=(0,-.9,0)
        for c_,s in zip(sc.children[:2],(-1,1)): c_.rotation_euler.y=s*(.05+.28*k)
        camh(mix((-.35,-1.6,1.5),(.02,-.98,1.36),ease(p)),(0,.25,1.33),34,t,.008,2.2,focus=(0,0,1.33),roll=.03*p)
    return u
# ================================================================ THE NIGHT
def g_lights():
    W_((.02,.03,.055),.5);L=block();g=person('guard',(0,1.2,0),pi,'flat');mo=light((0,16,9),(0,4,0),700,.8,MOON);k=light((0,-3,4),(0,3,1),260,.4,COOL)
    def u(p,t):
        for l,b,i in L: on=t<1.02+(3-i)*.13;l.data.energy=500 if on else 0;emis(b.data.materials[0],10 if on else 0)
        g.root.location.y=1.2+t*1.1;g.walk(t,1.6,.45);camh(mix((-.6,-3.6,.9),(.2,-2.6,2.1),ease(p)),mix((0,5,2.2),(0,6,2.4),ease(p)),20,t,.014)
    return u
def g_eyes():
    W_((.02,.03,.055),.5);e,v,b=cell(0);blanket(e);M=Matrix(((0,-1,0),(0,0,-1),(1,0,0)));c=person('con',(0,0,-30),0,'flat',seed=0);c.head.parent=None;c.head.location=(-.72,.83,.93);light((.2,-.8,2.0),(-.7,.5,.9),30,.06,MOON);k=light((.8,.9,1.4),(-.6,.5,.95),14,.1,WARM)
    def u(p,t): o=t>.40;c.pose(lid=1. if not o else .12,look=(-.3 if t<.85 else .2,.5),brow=-.35);c.head.rotation_euler=(Matrix.Rotation(-.30-.25*ease((t-.7)*3),3,'Y')@M).to_euler();c.idle(1.);[setattr(l.rotation_euler,'x',1.35) for l in c.lids if not o];c.mouth('smirk' if t>.85 else 'flat');camh((mix(.62,.22,ease(p)),.40,1.05),(-.7,.47,.97),33,t,.006,1.8,roll=.10*(1-p),focus=(-.42,.42,.95))
    return u
def h_west():
    W_((.02,.03,.055),.5);e,v,b=cell(0,bars=False);v.location=(HX+.45,2.2,.37);v.rotation_euler=(-.3,0,-.5);c=person('con',(HX,1.78,-.40),pi,'sad',seed=3);box((HX,3.4,.6),(3,.1,2.4),CON());box((HX+.24,2.53,.45),(.26,.16,.66),CON(),bev=.03);box((HX-.27,2.53,.45),(.20,.16,.66),CON(),bev=.03);light((-.5,2.3,2.0),(HX,1.75,1.05),42,.10,WARM);light((-.8,.4,2.2),(HX,1.8,1.),60,.12,WARM);light((1.1,.7,2.0),(HX,1.8,1.),50,.2,MOON);light((HX,3.1,1.3),(HX,2.4,.4),25,.1,MOON);cr=crumbs(18,(HX,2.44,.7),8)
    def u(p,t): s=sin(t*15);c.root.location.y=1.80+.05*s*(t<1.7);c.root.rotation_euler.z=pi+.9*ease((t-1.55)*3.5);c.pose(la=(1.5+.1*s,.18),ra=(1.5-.1*s,.18),le=.2,re=.2,lean=.10,head=(.12,.08*s,.1),browz=.05,brow=.5,look=(.2,.1));c.live(t);c.wide(1.1);cr(t-.2);camh(mix((-1.0,2.0,1.35),(-.72,2.15,1.15),ease(p)),(HX-.02,1.82,.98),17.5,t,.016)
    return u
def h_west2():
    W_((.015,.02,.035),.5);wallhole();box((-.30,-.02,.46),(.17,.14,.72),CON(),bev=.03);box((.30,-.02,.46),(.17,.14,.72),CON(),bev=.03);floor((.06,.06,.06),.8);[cyl((x,-.28,2.5),r_,5,q,v=16) for x,r_,q in((-.95,.07,mat('rust',(.28,.10,.04),.7,.3,noise=8)),(1.0,.08,mat('copr',(.50,.22,.10),.4,.8)))];c=person('con',(0,1.3,.1),0,'open',seed=3);c.root.rotation_euler=(1.35,0,0);light((0,-1.4,1.2),(0,.2,.5),26,.08,WARM);light((1.2,-1.4,1.7),(0,-.1,.5),26,.12,COOL);h=emp((0,0,0));arm_(h,(0,1.0,0),mat('denim',(.085,.16,.31),.8,noise=30));h.rotation_euler=(0,0,pi)
    def u(p,t): s=sin(t*17);c.root.location=(.02*s,1.36,.10);c.pose(head=(-1.2,.08*s,0),look=(.5*sin(t*4),.2),browz=.06,brow=.55);c.live(t);c.wide(1.12);c.mouth('open' if sin(t*13)>-.2 else 'sad');h.location=(0,.0,-5);camh(mix((-.35,-1.75,.75),(.0,-1.15,.55),ease(p)),(0,.1,.50),33,t,.012)
    return u
def h_wait():
    W_((.02,.028,.05),.5);duct(2.4);P=[person('con',(x,y,0),rz,'flat',seed=k) for x,y,rz,k in((0,.35,0,0),(-.68,.95,.3,1),(.68,.95,-.3,2))];light((-.8,-1.3,2.3),(0,.5,1.5),95,.12,WARM);light((.7,2.8,3.4),(0,.6,1.5),240,.2,MOON)
    def u(p,t):
        q=ease((t-.62)*4)
        for i,c in enumerate(P): c.pose(la=(.2,.12),ra=(.2,.12),look=((0,-.6),(.7,0),(-.7,0))[i] if t<.65 else (0,.7),head=((.22,0,0),(.05,0,.35),(.05,0,-.35))[i] if t<.65 else (-.18,0,0),brow=.35 if t<.65 else -.3,lid=.2);c.live(t+i)
        camh(mix((0,-1.95,1.2),(0,-1.45,1.5),ease(p)),(0,.5,1.55),31,t,.01)
    return u
def i_wall():
    W_((.02,.03,.055),.5);e,v,b=cell(0,bars=False);blanket(e);d=Dummy(0);d.lie((-.72,.47,.93));box((HX,3.6,.6),(3,.1,2.4),CON());v.location=(HX+.52,2.2,.37);v.rotation_euler=(-.3,0,-.5);c=person('con',(HX,2.2,.12),0,'flat',seed=0);c.root.rotation_euler=(Matrix.Rotation(-1.50,3,'X')@Matrix.Rotation(pi,3,'Z')).to_euler();light((-.4,.0,2.3),(.1,1.6,.6),80,.12,WARM);light((HX,3.2,1.2),(HX,2.,.3),40,.1,MOON);light((.8,-.5,2.2),(-.5,.6,.9),45,.15,MOON)
    def u(p,t): q=ease(t/.62);c.root.location=(HX,mix(1.05,2.75,q),.42);s=sin(t*24);c.leg[0].rotation_euler.x=.3*s;c.leg[1].rotation_euler.x=-.3*s;camh(mix((.85,-.75,1.65),(.80,.15,1.15),p),mix((-.05,1.1,.72),(HX-.12,2.2,.55),p),23,t,.016)
    return u
def i_pipes():
    W_((.02,.028,.05),.5);duct();C=[climber(k,x,y,z) for k,x,y,z in((0,.12,2.0,4.2),(1,-.14,1.9,2.3),(2,.10,1.8,.5))];light((-.3,.0,.8),(0,2,2.6),110,.12,WARM);light((0,3.4,9),(0,2,3),1100,.3,MOON);beam((.1,3.2,9),(0,1.8,.5),.9,MOON,.35)
    def u(p,t): [climb(c,t*1.4+i*.3,z+t*2.0) for i,(c,z) in enumerate(zip(C,(4.2,2.3,.5)))];camh((mix(.30,.1,p),.15,mix(1.0,2.4,p)),(0,2.2,mix(4.0,6.0,p)),16,t,.03,roll=-.15+.2*p)
    return u
def i_roof():
    lid=roof();c=person('con',(0,1.0,-1.7),0,'flat',seed=0);light((-1.6,-1.6,2.2),(0,.9,.7),60,.15,WARM);light((2.0,3.4,3.6),(0,1,.6),420,.2,MOON);light((0,1.0,-.6),(0,1,1),10,.1,WARM,'POINT')
    def u(p,t): a=ease(t/.28);lid.rotation_euler.x=-1.9*a;q=ease((t-.15)/.45);c.root.location.z=mix(-1.75,-.72,q);c.pose(la=(1.5,.35),ra=(1.5,.35),le=.6,re=.6,look=(.9*sin(t*7),.1),head=(0,0,.45*sin(t*7)),browz=.03,lid=.05);c.live(t);camh(mix((-.5,-1.5,.35),(.1,-1.75,.75),ease(p)),(0,1.1,mix(.55,.95,p)),25,t,.012+.03*math.exp(-abs(t-.2)*10))
    return u
def i_sound():
    roof();g=person('guard',(-.62,-.35,-.55),.0,'flat');P=[person('con',(x,y,-.38),rz,'flat',.92,seed=k) for x,y,rz,k in((.45,2.6,.9,0),(1.05,3.0,.9,1),(1.5,2.5,.9,2))];light((-1.8,-1.8,2.0),(-.6,-.3,1.1),70,.12,WARM);light((-1.9,4.6,3.8),(.8,2.7,.9),520,.25,MOON);cn=cyl((.1,2.2,.06),.07,.16,STEEL(),v=20);sw=beam((-6,3,1.6),(5,3.2,.7),1.1,(1,.95,.8),.35)
    def u(p,t):
        cl=t>1.12
        fr=t>.62
        for i,c in enumerate(P):
            if not fr: c.root.location.x=c.loc[0]-t*.55;c.walk(t+i*.2,1.6,.4,lean=.25)
            else: c.pose(la=(1.0,.5),ra=(.3,.6),le=.8,re=.8,lean=.22,browz=.06,brow=.4,head=(-.2,0,-.75),look=(-.3,.1));c.live(1+.0*t);c.wide(1.18)
        f=max(0,t-.5);cn.location=(.1-.35*min(f,.7),2.2-.3*min(f,.7),.08+.06*abs(sin(f*14))*math.exp(-f*3));cn.rotation_euler=(pi/2*min(1,f*5),f*7 if f<.8 else 5.6,.5);q=ease((t-.72)*4.5);g.pose(la=(.3,.15),ra=(.3,.15),head=(0,0,.75*q),look=(1.0*q,0),brow=-.3*q,lid=.12,browz=.02*q);g.live(t)
        if cl: k=(t-1.12)/.76;[c.pose(la=(1.0,.5),ra=(.3,.6),le=.8,re=.8,lean=.10,browz=.07,brow=.5,head=(-.05,0,-.95),look=(-.75 if .30<t-1.12<.55 else -.1,.05)) for c in P];[c.wide(1.28) for c in P];P[1].mouth('open');P[0].mouth('sad');camh(mix((.50,-.15,1.05),(.55,.20,1.08),k),(.66,2.7,.90),27,t*.3,.006);return
        camh(mix((.25,-2.5,1.15),(.08,-2.05,1.15),ease(p)),(.10,1.2,.98),28,t if not fr else .62+(t-.62)*.3,.008,2.4,focus=mix((.6,2.6,.9),(-.6,-.6,1.1),q))
    return u
def j_shore():
    s=shore();b=island(-3.5,-20);P=[person('con',(x,y,0),rz,'flat',.95,seed=k) for x,y,rz,k in((-.55,-2.6,pi,0),(.05,-3.3,pi,1),(.62,-2.8,pi,2))];bd=emp();cap((-.6,0,0),(.6,0,0),.17,mat('rain1',(.30,.30,.13),.32),bd);[tor((x,0,0),.175,.018,mat('rope2',(.5,.4,.25),.9),bd,(0,pi/2,0)) for x in(-.35,0,.35)];light((3,5,5),(0,-1,1),900,.25,MOON);light((-2.0,-4.8,2.2),(0,-2,1.2),120,.2,WARM);B=beam((-9,4,4),(9,9,.2),1.2,(1,.95,.8),.35)
    def u(p,t):
        s.set(t)
        for i,c in enumerate(P): y=c.loc[1]+t*2.1;c.root.location.y=y;c.walk(t+i*.23,2.3,.65,lean=.22,la=(1.1,.2),ra=(1.1,.2))
        bd.location=(.05,P[0].root.location.y-.02+.25,1.0+.04*sin(t*14));aim(B,(9-14*p,9,.2));camh(mix((-1.7,-5.6,.55),(-.5,-4.6,1.35),ease(p)),(0,-.8+t,.95),27,t,.03)
    return u
def j_pump():
    s=shore();r=raft((0,.15,.02),.85);P=[person('con',(-1.15,-.55,-.28),.75,'flat',.95,seed=0),person('con',(1.2,.35,0),-1.0,'flat',.95,seed=1),person('con',(.55,1.45,0),-.3,'flat',.95,seed=2)];q=emp((0,-.05,-.42),P[0].elb[1]);bx=[box((0,-.02,0),(.34,.05,.28),mat('conc2',(.45,.05,.04),.35),q) for _ in(0,1)];fo=[box((0,0,0),(.29,.03,.23),mat('bel',(.05,.05,.06),.6),q,bev=0) for _ in range(6)];light((2.5,5,4.5),(0,.2,.8),620,.25,MOON);light((-1.8,-2.6,2.2),(-.4,-.2,1),105,.15,WARM)
    def u(p,t):
        s.set(t);k=.5+.5*sin(t*19);d=.12+.26*k;P[0].pose(la=(1.05,-.1),le=.7,ra=(1.05,.12+.25*k),re=.7,head=(.2,0,-.05),look=(.3,-.5),lid=.15,brow=-.2,lean=.12);[setattr(l.rotation_euler,'x',-.9) for l in P[0].leg];P[0].live(t);bx[0].location.x=0;bx[1].location.x=-d;[setattr(f.location,'x',-d*(i+1)/7) for i,f in enumerate(fo)];q.rotation_euler=(0,0,.2)
        for o in bx+fo: o.rotation_euler=(0,0,pi/2) if 0 else (0,0,0)
        a=min(1,.30+t*.62);r.scale=(.85*(.86+.14*a),.85*(.86+.14*a),.85*a*(1+.05*sin(t*19)));P[1].pose(la=(.9,.1),ra=(.9,.1),le=.3,re=.3,lean=.2,head=(.2,0,.1),look=(-.2,-.6));P[1].live(t);P[2].pose(head=(-.05,0,.9*sin(t*4)),look=(.7*sin(t*4),0),browz=.03);P[2].live(t);camh(mix((.7,-3.4,.75),(-.15,-2.95,1.25),ease(p)),(-.12,.1,.88),26,t,.014)
    return u
def crew(r,mid=True):
    P=[person('con',(x,y,-.36),pi,'flat',.80,seed=k) for x,y,k in((0,.62,0),(-.30,-.22,1),(.32,-.75,2))]
    for c in P: c.root.parent=r;[setattr(l.rotation_euler,'x',-1.45) for l in c.leg]
    return P
def rowing(P,t):
    for i,c in enumerate(P): s=sin(t*5.2+i*.25);c.pose(la=(1.1+.35*s,.05),ra=(1.1+.35*s,.05),le=.4-.2*s,re=.4-.2*s,lean=.10+.10*s,head=(-.05,0,.1*sin(t*2+i)));[setattr(l.rotation_euler,'x',-1.45) for l in c.leg];c.live(t+i)
def j_row():
    night(False);moon(0,37,7.0,1.25);s=Sea(0,14,34,34,140,.12);skyline(35);r=raft((0,0,0),1.);P=crew(r);pa=[paddle(P[i].elb[1],.9) for i in(1,2)];[setattr(o,'location',(.08,-.05,-.5)) for o in pa];F=[fog(y,.45,8,1.,.26) for y in(8,11,14.5)];light((-4,10,6),(0,4,.6),1300,.4,MOON);k=light((1.6,-1.5,2.4),(0,2.5,.8),190,.25,WARM);B=beam((-12,2,6),(4,6,0),1.0,(1,.95,.8),.4)
    def u(p,t):
        s.set(t);y=2.0+t*2.2+.9*t*t*.4;z=float(s.h(0,y,t));r.location=(.12*sin(t),y,z-.02);r.rotation_euler=(.10*sin(t*2.1),.07*sin(t*1.7),.05*sin(t));rowing(P,t);k.data.energy=190*max(0,1-t*.6);aim(B,(8-9*p,9,0));[setattr(f.location,'x',f.location.x+.006) for q in F for f in q];camh((mix(-.7,.0,ease(p)),mix(-2.0,-1.1,p),mix(.75,1.25,p)),(0,y+1,.85),29,t,.03)
    return u
def k_west():
    lid=roof();c=person('con',(0,1.0,-.70),0,'flat',seed=3);lid.rotation_euler.x=-1.9;light((-1.6,-1.5,2.2),(0,.9,.9),75,.15,WARM);light((2.0,3.4,3.6),(0,1,.7),420,.2,MOON);sw=beam((-7,5.5,2.2),(6,5.5,1.0),1.0,(1,.95,.8),.4)
    def u(p,t): q=ease(t/.55);c.root.location.z=mix(-1.6,-.62,q);a=t-.55;L=1. if .5<a<1.0 else(-1. if 0<a<.5 else 0);c.lk=getattr(c,'lk',0)*.8+.2*L;c.pose(la=(1.5,.35),ra=(1.5,.35),le=.6,re=.6,head=(0,0,.75*c.lk),look=(.8*c.lk,0),browz=.05,brow=.45 if t>1.4 else .1,lid=.05);c.live(t);c.mouth('sad' if t>1.5 else 'open');aim(sw,(6,5.5-6*p,.8));camh(mix((.7,-2.1,1.35),(.0,-1.0,1.05),ease(p)),(0,1.0,1.0),28,t,.012)
    return u
def k_gone():
    night(False);moon(0,37,7.5,1.25);s=Sea(0,16,44,40,130,.10);skyline(35);fog(13,.45,8,1.,.22);fog(20,.6,8,1.,.25);light((-4,12,6),(0,9,0),1100,.4,MOON);B=beam((-10,1,7),(-4,12,0),1.3,(1,.95,.8),.55);L=light((-10,1,7),(-4,12,0),16000,.2,(1,.95,.8),'SPOT',.18)
    def u(p,t): s.set(t);T=(mix(-4.5,4.5,ease(p)),10,0);aim(B,T);aim(L,T);camh((0,mix(1.6,.4,p),mix(2.2,2.5,p)),(0,12,mix(1.0,1.6,p)),25,t,.012)
    return u
# ================================================================ THE HUNT
def l_beds():
    W_((.10,.10,.11),.6);c,m=CRM(),MNT();floor((.12,.12,.11),.9);D=[];DV=[];box((-1.35,2.6,1.5),(.1,12,3),c,bev=0);box((-1.33,2.6,.45),(.1,12,.95),m,bev=0)
    for i in range(3):
        y=i*2.3;DV.append(box((-.45,y+1.75,1.5),(1.8,.12,3),c,bev=0));e=emp((0,y,0));box((-.72,.65,.42),(.92,1.9,.07),IRON(),e);box((-.72,.65,.53),(.88,1.85,.16),mat('mtr',(.55,.50,.40),.9),e,bev=.05);sph((-.72,.05,.66),(.42,.30,.11),WHT(),e);b=blanket(e,-.72,.45);d=Dummy(i);d.lie((-.72,y,.93),tilt=.15);D.append(d);light((1.3,y-.6,2.4),(-.6,y+.1,.9),70,.15,(1,.86,.62));light((.6,y+1.3,2.2),(-.6,y,.9),40,.2,COOL)
    DV.append(box((-.45,-.55,1.5),(1.8,.12,3),c,bev=0));K=light((-.6,2.4,8.6),(-.6,2.4,0),1,.9,COOL);box((-4,2.6,.0),(5.1,14,.1),mat('flx',(.10,.13,.12),.9))
    def u(p,t):
        for i,d in enumerate(D): k=ease((t-1.28-i*.2)*7);d.lie((-.72,i*2.3,.93),tilt=.85)
        q=sum(ease((t-x)/.42) for x in(.30,.95));y=q*2.3;z=ease((t-1.35)/.55);up=z>.02;K.data.energy=520 if up else 0;[(setattr(o.scale,'z',.30 if up else 1),setattr(o.location,'z',.45 if up else 1.5)) for o in DV];camh(mix((.95,y+.05,1.55),(-.55,1.9,9.0-.6*p),z),mix((-.65,y+.05,.95),(-.62,2.55,.5),z),mix(31,36,z),t,.008)
    return u
def l_hunt():
    night();s=Sea(0,14,44,44,120,.12);island(0,20,1.,.95);BO=[]
    for i,(x,y) in enumerate(((-1.6,4.5),(1.7,6.5),(-.6,9.5))):
        b=emp((x,y,0));box((0,0,.16),(.7,1.7,.36),mat('btg',(.30,.34,.38),.5),b,bev=.10);box((0,.15,.55),(.5,.6,.46),WHT(),b);box((0,-.16,.60),(.42,.02,.18),mat('won',(1,.6,.2),.5,emit=2.0),b,bev=0);rl=sph((0,.15,.86),.07,mat('rdl',(1,.05,.03),.4,emit=14),b);sl=emp((0,-.5,.55),b);B=beam((0,0,0),(0,-6,-.5),.9,(1,.96,.85),.5,.06,sl);l=light((0,0,0),(0,-6,-.7),2500,.05,(1,.96,.85),'SPOT',.28);l.parent=sl;BO.append((b,sl,x,y))
    light((-5,6,7),(0,8,1),1500,.6,MOON);R=light((0,3,2.5),(0,7,.5),0,.3,(1,.06,.04),'POINT');g=person('guard',(.95,.75,.1),pi+.35,'flat',.9);light((2.2,-1,2.4),(.9,.7,1.5),90,.2,WARM);box((1.1,.6,-.1),(1.6,1.4,.5),mat('btg'),bev=.1)
    def u(p,t):
        s.set(t)
        for i,(b,sl,x,y) in enumerate(BO): yy=y-t*.8;b.location=(x+t*.25*(1 if i%2 else -1),yy,float(s.h(x,yy,t)));b.rotation_euler=(.07*sin(t*2.3+i),.09*sin(t*1.9+i),.3*(1 if i%2 else -1));sl.rotation_euler.z=.8*sin(t*2.2+i*2)
        R.data.energy=300*(sin(t*13)>0);g.pose(ra=(1.6,.1),re=.0,la=(.2,.2),head=(0,0,.3*sin(t*3)));g.live(t);camh(mix((-.9,-2.6,1.25),(.1,-2.0,1.95),ease(p)),(.0,6,.95),25,t,.03,roll=.03*sin(t*2))
    return u
def m_finds():
    W_((.03,.035,.05),.5);box((0,.4,.80),(4,2.4,.1),mat('tbl',(.07,.10,.11),.5));box((0,3,2),(9,.1,6),mat('pol',(.09,.11,.12),.85,noise=3));K=light((-.5,-.4,3.2),(0,.2,.9),900,.10,(1,.85,.6),'SPOT',.75);beam((-.4,.2,3.6),(0,.3,.8),1.2,k=.3);light((1.9,1.3,2.2),(0,.3,1.),90,.3,COOL);light((-1.4,-1.8,1.9),(0,.2,.95),70,.25,WARM);A=emp((-.75,.45,.90),None,(pi/2-.05,0,-.35));pd=paddle(A,.95);W=emp((.12,.10,.90));lt=mat('lthr',(.20,.08,.03),.5,noise=9);box((0,0,.02),(.42,.30,.04),lt,W,bev=.015);box((.02,.02,.075),(.40,.28,.035),lt,W,bev=.015,rot=(0,-.18,0));box((.02,-.05,.10),(.20,.16,.01),mat('phot',(.75,.72,.62),.5),W,bev=0,rot=(0,-.18,.2));R=emp((.85,.45,.90));r=random.Random(4);[box((r.uniform(-.22,.22),r.uniform(-.2,.2),.02+.018*i),(r.uniform(.18,.36),r.uniform(.14,.3),.012),mat('rain%d'%(i%3),[(.42,.36,.10),(.30,.30,.13),(.50,.40,.16)][i%3],.32),R,bev=0,rot=(r.uniform(-.2,.2),r.uniform(-.2,.2),r.random()*3)) for i in range(7)];TG=[]
    for i,(x,y) in enumerate(((-.62,-.28),(.12,-.38),(.85,-.20))): g=emp((x,y,.86));box((0,0,.10),(.20,.02,.2),mat('tag',(.85,.60,.05),.5),g,rot=(-.3,0,0));text(str(i+1),(0,-.018,.10),.13,BLK(),g,rot=(pi/2-.3,0,0),ext=.003);TG.append(g)
    def u(p,t):
        for o,z,at in((A,.92,.15),(W,.86,1.05),(R,.86,1.75)): f=t-at;o.location.z=z+(1.8*(1-min(1,f/.18))**1 if f>0 else 9)
        for g,at in zip(TG,(.30,1.2,1.9)): g.location.z=.86 if t>at else -9
        x=mix(mix(-.62,.12,ease((t-.80)/.4)),.72,ease((t-1.55)/.4));sh=sum(math.exp(-(t-a)*9)*(t>a) for a in(.33,1.23,1.93));camh((x*.85,mix(-1.30,-1.05,p),1.92),(x,.18,.93),29,t,.008+.03*sh)
    return u
def mug(x,z,k,p,s=1.):
    e=emp((x,0,z),p);e.scale=(s,)*3;box((0,.0,0),(.80,.03,1.0),mat('phot',(.75,.72,.62),.5),e,bev=.006);box((0,-.018,.05),(.70,.01,.78),mat('phbg',(.25,.28,.30),.7),e,bev=0);c=person('con',(0,-.02,-.98),0,'flat',.82,seed=k);c.root.parent=e;c.root.scale=(.82,.12,.82);c.body.location.y=0;[hid(l,True) for l in c.leg];[hid(a,True) for a in c.arm];return e,c
def mugwall(ks=(0,1,2),gap=.95):
    W_((.03,.035,.05),.5);box((0,1.2,1.7),(9,.1,6),mat('cork',(.38,.22,.10),.95,noise=22));Q=[]
    for i,k in enumerate(ks):
        e=emp(((i-1)*gap,1.08,1.72+(.05 if i==1 else 0)));box((0,.02,0),(.82,.03,1.04),mat('phot',(.75,.72,.62),.5),e,bev=.006);box((0,-.0,.03),(.72,.012,.84),mat('phbg%d'%(k>9),(.22,.26,.28) if k<9 else (.35,.28,.20),.7),e,bev=0);c=person('con',(0,0,0),0,'flat',seed=k);H=c.head;H.parent=e;H.location=(0,.0,-.29);H.scale=(.80,.16,.80);c.root.location=(0,0,-40);c.pose(lid=.15);c.idle(1.);H.rotation_euler=(0,0,0);tube([(-.30,-.02,-.385),(-.12,-.05,-.27),(0,-.055,-.255),(.12,-.05,-.27),(.30,-.02,-.385)],.05,mat('denim',(.085,.16,.31),.8,noise=30),e);box((0,-.075,-.435),(.52,.012,.12),BLK(),e,bev=0);text(['MORRIS','J. ANGLIN','C. ANGLIN'][k%10],(0,-.085,-.435),.075,WHT(),e,ext=.002);sph((0,-.05,.48),.03,mat('strR',(.75,.03,.03),.6),e,seg=12);Q.append((e,c))
    return Q
def m_men():
    Q=mugwall();L=[light(((i-1)*.95,-.9,3.1),((i-1)*.95,1.1,1.7),420,.08,(1,.85,.6),'SPOT',.46) for i in range(3)];light((0,-2,1.6),(0,1,1.7),14,.5,COOL);qs=[text('?',((i-1)*.95,.86,1.75),.62,mat('gq2',(1,.45,.02),.25,emit=1.6),ext=.05) for i in range(3)]
    def u(p,t):
        for i in range(3): on=t<.55+.22*i;L[i].data.energy=420 if on else 16;k=ease((t-.60-.22*i)*7);qs[i].scale=(max(.001,k),)*3;qs[i].rotation_euler.z=.25*sin(t*3+i)
        camh(mix((-.5,-1.75,1.5),(0,-2.35,1.7),ease(p)),(0,1.1,1.72),25,t,.01)
    return u
def desk():
    W_((.03,.035,.05),.5);box((0,3,2.2),(9,.1,6),mat('offw',(.13,.12,.09),.85,noise=2));box((0,.15,.78),(3.2,1.3,.09),WOOD());box((0,-.4,.38),(2.8,.06,.75),WOOD());floor((.09,.05,.03),.35);[box((-2.0+i*.62,2.75,.75),(.56,.4,1.5),mat('fcab',(.13,.18,.15),.45,.4)) for i in range(3)];[box((-2.0+i*.62,2.53,.3+.48*j),(.48,.02,.4),mat('fcab2',(.17,.23,.19),.45,.4)) for i in range(3) for j in range(3)]
    fl=emp((1.55,2.6,0));cyl((0,0,1.35),.02,2.6,G(),fl);[box((.05+.0*i,-.02,2.25-.075*i),(.55,.02,.075),mat('fr',(.60,.03,.04),.8) if i%2==0 else WHT(),fl,bev=0) for i in range(9)];box((-.10,-.035,2.12),(.24,.02,.33),mat('fb',(.03,.06,.30),.8),fl,bev=0)
def folder(loc,k=1.):
    e=emp(loc);e.scale=(k,)*3;m=mat('fold',(.62,.42,.16),.8,noise=5);box((0,0,0),(.78,1.02,.02),m,e,bev=0);box((0,0,.018),(.70,.94,.02),PAP(),e,bev=0);h=emp((-.39,0,.032),e);box((.39,0,0),(.78,1.02,.014),m,h,bev=0);text('ALCATRAZ',(.39,.30,.010),.115,BLK(),h,rot=(0,0,0),ext=.002);text('1962',(.39,.14,.010),.13,BLK(),h,rot=(0,0,0),ext=.002);return e,h
def agent(loc,rz=0,hat_=True):
    c=Char(loc,rz,'plain','flat',1,suit=mat('gsuit',(.045,.05,.065),.7));hair(c.head,mat('agh',(.10,.05,.02),.5));cap((0,-.215,.84),(0,-.165,1.1),.062,WHT(),c.body);cap((0,-.268,.80),(0,-.222,1.08),.022,mat('tie2',(.35,.03,.04),.5),c.body)
    if hat_: hat(c.head,mat('fedo',(.10,.085,.07),.8),mat('fedb',(.02,.02,.02),.6),'bowler')
    return c
def n_fbi():
    desk();c=agent((0,1.0,0),0);text('F B I',(-.62,2.92,2.72),.36,G(),ext=.02);tor((-.62,2.93,2.72),.52,.025,G(),None,(pi/2,0,0));e,h=folder((.05,.12,.84),.85);light((-1.5,-1.6,2.6),(0,.8,1.5),130,.15,WARM);light((2.0,1.9,2.8),(0,1,1.5),130,.3,COOL);gobo((.3,2.9,1.9),(3.,-2.6,3.6),700,(1,.78,.5),2,7)
    def u(p,t): c.pose(la=(.95,.05),ra=(1.0,-.05+.25*sin(t*5)),le=.75,re=.75,head=(.05,0,.14*sin(t*5)),look=(0,-.1),lid=.28,brow=.15);c.live(t);c.talk(t);camh(mix((-1.1,-2.6,1.2),(-.05,-1.75,1.62),ease(p)),(0,.8,1.52),31,t,.012)
    return u
def n_stamp():
    desk();e,h=folder((0,.05,.84),1.);st=emp((0,0,0));box((0,0,.05),(.66,.30,.10),WOOD(),st);cyl((0,0,.22),.045,.26,WOOD(),st);sph((0,0,.38),.085,WOOD(),st);hd=emp((0,-.02,.36),st);arm_(hd,(.25,-.9,.5),mat('gsuit',(.045,.05,.065),.7));sp=[];rd=mat('stmp',(.70,.02,.02),.6,emit=.35);q=emp((.0,-.17,.0),None,(0,0,.16));sp=[text('CASE',(0,.075,0),.145,rd,q,rot=(0,0,0),ext=.002),text('CLOSED',(0,-.075,0),.145,rd,q,rot=(0,0,0),ext=.002)]+[box((0,s*.165,0),(.72,.016,.004),rd,q,bev=0) for s in(-1,1)]+[box((s*.36,0,0),(.016,.34,.004),rd,q,bev=0) for s in(-1,1)];light((-1.,-.9,2.4),(0,0,.9),75,.10,WARM);light((1.4,1.2,2.2),(0,0,.9),60,.2,COOL)
    def u(p,t):
        T=1.40;a=ease((t-.9)/.35)*.55;z=.93+.65*a if t<T-.10 else (.93+1.20*max(0,(T-t)/.10) if t<T else .93+1.3*ease((t-T-.12)/.3));z=max(.87,min(2.2,z)) if t<T else z;st.location=(0,-.12+.0*t,(1.55+.25*a) if t<T-.10 else z);st.rotation_euler.z=.16;q.location=(0,-.12,.892);[setattr(o,'hide_render',t<T) for o in sp];sh=math.exp(-(t-T)*8)*(t>T);camh(mix((.45,-1.35,2.05),(.0,-.85,1.95),ease(p)),(0,-.02,.88),32,t,.008+.05*sh)
    return u
def n_isit():
    desk();e,h=folder((0,.05,.84),1.);rd=mat('stmp',(.70,.02,.02),.6,emit=.35);q=emp((.39,-.17,.012),h,(0,0,.16));text('CASE',(0,.075,0),.145,rd,q,rot=(0,0,0),ext=.002);text('CLOSED',(0,-.075,0),.145,rd,q,rot=(0,0,0),ext=.002);pg=emp((0,.05,.866));c=person('con',(0,0,0),0,'smirk',seed=0);H=c.head;H.parent=pg;H.location=(0,-.26,.0);H.rotation_euler=(-pi/2,0,0);H.scale=(.72,.10,.72);c.root.location=(0,0,-40);box((0,.0,.004),(.62,.80,.006),mat('phbg0',(.22,.26,.28),.7),pg,bev=0);k=light((-.8,-.7,2.2),(0,0,.9),40,.06,WARM);light((1.2,1.2,2.0),(0,0,.9),50,.2,COOL);g=light((0,.1,.98),(0,.2,1.4),0,.1,(1,.5,.15),'POINT')
    def u(p,t): a=ease((t-.12)/.65);h.rotation_euler.y=-2.7*a;g.data.energy=4*a*(1-a)*4;c.pose(lid=.12,look=(0 if t<.85 else -.5,0 if t<.85 else -.4),brow=-.25);H.rotation_euler=(-pi/2,0,0);c.idle(1.);[setattr(o,'hide_render',True) for o in H.children if o.type=='MESH' and abs(o.location.z-.02)<.001 and abs(o.location.x)<.001];camh(mix((.1,-1.15,1.95),(.0,-.42,1.85),ease(p)),(0,.03,.88),32,t,.008,roll=.05*(1-p))
    return u
# ================================================================ THE LETTER
LT=["My name is John Anglin.","I escape from Alcatraz","in June 1962.","Yes we all made it that night","but barely!"]
def letter(p,k=1.,font=None):
    box((0,0,0),(1.0,1.30,.006),mat('letp',(.80,.75,.62),.9),p,bev=0);[box((0,.42-i*.135,.0045),(.90,.003,.001),mat('lin',(.35,.45,.62),.9),p,bev=0) for i in range(8)];ink=mat('ink',(.015,.03,.16),.6);O=[]
    for i,s in enumerate(LT):
        o=text(s,(-.42,.445-.135*i-(.135 if i>2 else 0),.006),.066,ink,p,rot=(0,0,.008*sin(i*5)),ext=.0008);o.data.align_x='LEFT';o.data.shear=0 if HAND else .32;o.data.space_character=1.02
        f=HAND
        if f: o.data.font=bpy.data.fonts.load(f,check_existing=True);o.data.size=HS
        O.append(o)
    return O
import glob
HAND=(glob.glob(os.path.abspath('../../fonts/hand.*'))+[None])[0];HS=.088
def o_letter():
    desk();c=person('guard',(0,1.05,0),0,'flat');box((.8,.0,1.02),(.52,.06,.38),mat('mon',(.03,.03,.035),.3));box((.8,-.035,1.03),(.46,.01,.31),mat('scr',(.25,.45,.7),.3,emit=.5),bev=0);text('2013',(-.30,2.9,2.80),.46,mat('ttl',(1,.86,.60),.4,emit=1.6),ext=.03);n=emp((0,0,0));box((0,0,0),(.60,.38,.014),WHT(),n,bev=.003);for_=mat('lin2',(.45,.42,.38),.9);tube([(-.29,.18,.012),(0,-.02,.012),(.29,.18,.012)],.004,for_,n);box((.20,.10,.009),(.10,.12,.004),mat('strR',(.75,.03,.03),.6),n,bev=0);light((-1.5,-1.6,2.6),(0,.7,1.4),125,.15,WARM);light((2.0,1.9,2.8),(0,1,1.5),130,.3,COOL);gobo((.3,2.9,1.9),(3.,-2.6,3.6),600,(1,.78,.5),2,7)
    def u(p,t): a=ease((t-.75)/.40);n.location=mix((1.4,-1.0,1.9),(0,-.05,.85),a);n.rotation_euler=(.4*(1-a),.6*(1-a),2.6*(1-a)+.12);q=ease((t-1.1)*4);c.pose(la=(.95+.15*q,-.02),ra=(.95+.15*q,-.02),le=.6,re=.6,head=(.05+.18*q,0,.05),look=(.5*(1-q),-.7*q),browz=.04*q,brow=.2*q,lid=.1);c.live(t);c.mouth('open' if t>1.55 else 'flat');camh(mix((.35,-2.5,1.75),(.05,-1.75,1.72),ease(p)),mix((-.1,.9,1.62),(0,.6,1.28),ease((t-.5)/1.)),31,t,.012)
    return u
def o_read():
    W_((.03,.03,.04),.5);box((0,0,-.05),(5,5,.08),WOOD());e=emp((0,0,0),None,(0,0,.05));letter(e);light((-.8,.5,1.0),(0,.05,0),16,.05,WARM);light((.9,-.8,1.1),(0,0,0),12,.1,COOL)
    sh=person('con',(0,0,-40),0,'flat',seed=1)
    def u(p,t): q=ease((t-1.45)/.35);x=mix(-.34,.22,min(1,t/1.5));camh((mix(x,-.10,q),mix(-.49,-.46,q),mix(.52,.66,q)),(mix(x,-.10,q),mix(-.10,-.17,q),0),mix(23,17.5,q),t,.005,2.8,roll=.06-.05*p,focus=(x,-.1,0))
    return u
def o_expert():
    W_((.03,.035,.05),.5);box((0,3,2.2),(9,.1,6),mat('labw',(.08,.14,.17),.85));[box((x,2.85,2.2),(1.3,.3,.05),STEEL()) for x in(-1.2,1.2)];[lathe([(.05,0),(.08,.08),(.03,.22),(.03,.3)],mat('fl%d'%(i%3),[(.1,.6,.5),(.7,.3,.1),(.3,.3,.8)][i%3],.1,.1),None,18,loc=(-1.6+i*.3+(1.5 if i>2 else 0),2.8,2.23)) for i in range(6)];box((0,.0,.80),(3.,1.1,.08),STEEL());c=person('dealer',(0,.85,0),0,'flat');n=emp((-.10,-.10,1.05),None,(.75,0,.06));letter(n,1.);n.scale=(.62,)*3;L=emp((0,-.05,-.36),c.elb[1]);tor((0,-.10,0),.12,.016,G(),L,(pi/2,0,0));cap((0,-.1,-.11),(0,-.1,-.26),.018,WOOD(),L);light((-1.5,-1.6,2.6),(0,.7,1.5),125,.15,WARM);light((2.0,1.9,2.8),(0,1,1.5),130,.3,COOL);T=[text(s,(x,.45,2.42),.21,mat('g'+s,cl,.4,emit=1.5),ext=.02) for s,x,cl in(('REAL?',-.40,(.1,.9,.35)),('FAKE?',.42,(1,.12,.06)))]
    def u(p,t):
        q=ease((t-1.35)*4);c.pose(la=(.85+.3*q,.1+.35*q),le=.9+.5*q,ra=(1.15,-.25+.6*q),re=1.1,head=(.16*(1-q),.16*sin(t*2.6)*q,.12*sin(t*5)*(1-q)),look=(.5*sin(t*5)*(1-q),-.6*(1-q)),browz=.05*q,brow=.4*q,lid=.1);c.live(t);c.mouth('sad' if q>.5 else 'flat')
        for o,a in zip(T,(.05,.50)): k=ease((t-a)*7);o.scale=(max(.001,k*(1+.2*max(0,1-abs((t-a-.2)*8)))),)*3
        camh(mix((-.6,-2.45,1.4),(.05,-1.95,1.7),ease(p)),(0,.6,1.68),29,t,.012)
    return u
# ================================================================ THE TIDES
def bayt():
    W_((.03,.04,.06),.5);box((0,2.9,2.2),(9,.1,6),mat('labw',(.08,.14,.17),.85));wm=mat('mw',(.02,.16,.28),.12);box((0,0,.88),(2.7,1.9,.10),mat('tbl2',(.10,.10,.11),.5));box((0,0,.94),(2.5,1.7,.05),wm);ld=mat('land',(.13,.26,.10),.9,noise=5);r=random.Random(5)
    for cx,cy,n,sx,sy in((-.95,.62,9,.28,.18),(-.85,-.62,9,.28,.16),(1.05,.0,7,.14,.55)): [sph((cx+r.uniform(-1,1)*sx,cy+r.uniform(-1,1)*sy,.96),(r.uniform(.16,.28),r.uniform(.12,.2),r.uniform(.05,.12)),ld,seg=14) for _ in range(n)]
    sph((.45,-.12,.96),(.14,.09,.07),mat('rock',(.11,.095,.085),.85,noise=3),seg=10);box((.45,-.12,1.05),(.17,.07,.07),mat('chw',(.46,.42,.34),.85,noise=3));b=bridge(0,0,1.);b.scale=(.055,.055,.075);b.location=(-.98,.0,.955);b.rotation_euler.z=pi/2
def p_tide():
    bayt();c=person('dealer',(.35,1.55,0),-.15,'flat');c2=agent((-.65,1.6,0),.2,False);hair(c2.head,mat('agh'));A=[]
    for i in range(7): e=emp((0,0,.985));m=mat('arw',(.35,.85,1),.4,emit=2.);cap((-.09,0,0),(.05,0,0),.012,m,e);cyl((.09,0,0),.035,.07,m,e,(0,pi/2,0),12,r2=.001);A.append(e)
    light((-1.5,-1.6,2.6),(0,.9,1.4),140,.15,WARM);light((2.0,2.2,2.8),(0,1.2,1.5),130,.3,COOL)
    def u(p,t):
        for i,e in enumerate(A): q=((t*.55+i/7)%1);e.location=(mix(.85,-1.05,q),-.05+.22*sin(q*5+i),.99);e.rotation_euler=(0,0,pi+.35*cos(q*5+i))
        c.pose(ra=(1.15,.15*sin(t*3)),re=.2,la=(.5,.2),le=1.4,head=(.22,0,.1),look=(-.3,-.7),lid=.1);c.live(t);c2.pose(la=(.6,.1),ra=(1.9,-.2),le=1.,re=1.7,head=(.25,0,-.1),look=(.3,-.7));c2.live(t);camh(mix((.9,-2.2,1.95),(-.25,-1.7,2.1),ease(p)),(0,.45,1.25),26,t,.012)
    return u
def p_path():
    bayt();r=raft((0,0,0),.055);m=mat('pth',(1,.72,.12),.4,emit=3.);P=[(.36,-.06),(.18,.06),(-.02,.10),(-.25,.05),(-.48,-.02),(-.72,.02),(-.95,.12),(-1.02,.30)];D=[]
    def pt(q): x=q*(len(P)-1);i=min(len(P)-2,int(x));return mix(P[i],P[i+1],x-i)
    for i in range(34): a=pt(i/33);D.append(sph((a[0],a[1],.985),.012,m,seg=10))
    T=text('MIDNIGHT',(.42,-.02,1.34),.095,mat('ttl',(1,.86,.60),.4,emit=1.6),ext=.008);fl=emp((-1.02,.34,1.0));cyl((0,0,.12),.006,.24,STEEL(),fl,v=8);box((.05,0,.2),(.1,.006,.06),mat('gq3',(.1,.9,.3),.4,emit=1.5),fl,bev=0);light((-1.2,-1.2,2.4),(-.2,0,1),85,.10,WARM);light((1.4,1.0,2.0),(0,0,1),50,.2,COOL)
    def u(p,t):
        q=ease((t-.45)/1.45);a=pt(q);b=pt(min(1,q+.02));r.location=(a[0],a[1],.985);r.rotation_euler.z=math.atan2(b[1]-a[1],b[0]-a[0])-pi/2 if q<.97 else 0
        for i,d in enumerate(D): d.hide_render=i/33>q
        k=ease((t-.55)*6);T.scale=(max(.001,k),)*3;zz=ease(t/2.0);T.location=(mix(.42,-.75,zz)+.02,mix(.10,.20,zz),1.27);z=ease((t-1.65)*6);fl.scale=(max(.001,z),)*3;camh(mix((.62,-1.15,1.72),(-.75,-.95,1.55),ease(t/2.0)),mix((.42,.0,1.10),(-.75,.10,1.02),ease(t/2.0)),30,t,.008,3.,focus=(a[0],a[1],1.))
    return u
def q_marsh():
    Q=mugwall((10,11,12));text('STILL WANTED',(0,1.10,2.62),.20,mat('wnt',(.70,.03,.02),.5,emit=.5),ext=.02);c=agent((.62,-.25,0),pi-.35,True);sph((.0,-.24,.95),(.07,.02,.07),G(),c.body);light((-1.4,-1.5,3.0),(0,1.1,1.8),260,.12,(1,.85,.6),'SPOT',.9);light((2.0,-1.2,2.6),(.6,-.2,1.5),75,.3,COOL);light((-.6,-2.8,2.5),(.6,-.2,1.4),120,.2,WARM)
    def u(p,t): c.pose(la=(1.65+.05*sin(t*3),.0),le=.1,ra=(.3,.4),re=1.4,head=(-.05,0,.25*sin(t*2)));c.live(t);camh(mix((-.75,-1.9,1.45),(-.25,-3.0,1.75),ease(p)),mix((-.10,1.1,1.95),(.02,1.0,1.88),ease(p)),27,t,.012)
    return u
# ================================================================ THE QUESTION
def r_bay():
    W_((.004,.035,.075),1.0,(.0,.008,.02));s=Sea(0,3,24,24,110,.16,(.03,.22,.34),.2);s.o.location.z=3.6;b=next(x for x in mat('sea').node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Emission Color'].default_value=(.10,.45,.65,1);b.inputs['Emission Strength'].default_value=.55;r=raft((0,3.2,3.35),1.);pd=paddle(None,1.);L=[beam((x,3.5,3.7),(x*1.5-.5,1.2,-3),.8,(.45,.85,1),.35,.25) for x in(-1.5,-.4,.8,1.8)];light((0,3,3.2),(0,2,0),300,.6,(.4,.8,1));light((-2,-1,1),(0,2,1.5),60,.5,(.3,.7,1));bb=[(sph((0,0,-9),random.uniform(.015,.05),mat('bubl',(.7,.9,1),.05,emit=.5),seg=10),random.uniform(-1.1,1.1),random.uniform(1,3),random.random()*3) for _ in range(38)]
    def u(p,t):
        s.set(t);r.location.z=3.45+.12*sin(t*2);r.rotation_euler=(.16*sin(t*1.8),.22*sin(t*1.5),.15*t);pd.location=(.45-.12*t,1.7,2.5-.75*t);pd.rotation_euler=(.6+.5*t,.7*sin(t*1.5)+.5,.4*t)
        for o,x,y,d in bb: o.location=(x+.06*sin(t*5+d*4),y,-.3+((t*1.2+d)%3.4))
        camh((mix(.3,-.1,p),mix(-1.2,-.7,p),mix(.9,.35,ease(p))),(0,2.8,mix(3.0,2.5,p)),22,t,.03,roll=.08*sin(t*1.4))
    return u
def r_beat():
    W_((.16,.14,.30),1.05,(1.0,.42,.14));s=Sea(0,17,50,32,120,.07,(.06,.06,.10));bridge(26,-1.5,1.05,(.42,.07,.03));sph((2.6,44,3.6),2.6,mat('sun',(1,.62,.22),.9,emit=5));clouds(42,10,8,(.85,.42,.30));box((0,-.2,-.16),(18,4.4,.4),mat('sand',(.13,.11,.09),.9,noise=9));P=[person('con',(x,y,.04),pi+rz,'flat',.95,seed=k) for x,y,rz,k in((0,-.1,0,0),(-.78,.15,-.12,1),(.80,.15,.12,2))];light((3.5,9,4.0),(0,0,1.2),1500,.4,(1,.60,.28));light((-2.2,-3.,2.4),(0,0,1.2),60,.4,COOL)
    def u(p,t):
        s.set(t)
        for i,c in enumerate(P): y=c.loc[1]+t*.55;c.root.location.y=y;c.walk(t+i*.2,1.3,.34,head=(-.04,0,(.0,-.35,.35)[i]*ease((t-.5)*3)))
        camh(mix((-.5,-3.0,.55),(.15,-3.5,1.45),ease(p)),(.05,3,1.55),27,t,.014)
    return u
def r_wink():
    W_((.03,.04,.07),.5);e,v,b,d=bed_(0,0,True);L=light((.9,-.6,1.9),(-.6,.5,.9),42,.12,WARM);M=light((.4,2.0,2.2),(-.7,.5,.9),45,.2,MOON);d.lines=[o for o in d.c.head.children if o.type=='CURVE' and o.data.materials[0].name.startswith('pup')]
    def u(p,t):
        op=t>.42;w=2.98<t<3.18;[setattr(o,'hide_render',op) for o in d.lines];d.c.pose(lid=0,look=(0,.0));d.c.head.rotation_euler=(0,0,0);d.wink(.10 if op else 1.43,(1.43 if w else .10) if op else 1.43);sp=.93<t<1.70 or 1.80<t<2.18 or 2.24<t<2.85;d.c.mouth('open' if sp and sin(t*24)>-.35 else 'smirk' if op else 'flat');k=1 if t<3.25 else 0;L.data.energy=42*k;M.data.energy=45*k;z=ease((t-.85)/.6);camh((mix(mix(.62,.18,ease(t/.9)),.80-.12*ease((t-1.4)/1.8),z),mix(.34,.40,z),1.05),(-.65,mix(.42,.50,z),.95),34,t,.006,2.4,focus=(-.4,.45,.95))
    return u
CUTS=[(0,a_reach,'cut'),(2.95,a_sleep,'cut'),(4.42,a_fall,'zoom'),(6.25,a_fake,'cut'),(6.88,a_gone,'whip'),(8.87,b_island,'flash'),(11.58,b_bay,'cut'),(14.25,b_water,'whip'),(16.58,b_tower,'cut'),(18.55,c_morris,'whip'),(20.63,c_vent,'zoom'),(22.6,c_trio,'whip'),(25.18,c_spoon,'zoom'),(26.55,c_dig,'cut'),(28.4,d_hole,'whip'),(30.75,d_climb,'cut'),
(31.66,e_sew,'whip'),(33.42,e_coats,'cut'),(35.45,f_patrol,'whip'),(37.8,f_double,'cut'),(39.28,f_make,'zoom'),(40.33,f_hair,'cut'),(41.9,g_lights,'cut'),(43.8,g_eyes,'zoom'),(45.13,h_west,'whip'),(47.54,h_west2,'cut'),(48.9,h_wait,'cut'),(50.38,i_wall,'whip'),(51.08,i_pipes,'cut'),(51.96,i_roof,'cut'),(53.04,i_sound,'cut'),
(54.92,j_shore,'whip'),(56.02,j_pump,'cut'),(57.3,j_row,'cut'),(59.12,k_west,'whip'),(61.18,k_gone,'zoom'),(62.14,l_beds,'flash'),(64.68,l_hunt,'whip'),(66.36,m_finds,'cut'),(69.42,m_men,'cut'),(71.12,n_fbi,'whip'),(73.7,n_stamp,'cut'),(75.95,n_isit,'zoom'),(77.18,o_letter,'flash'),(79.5,o_read,'cut'),(82.27,o_expert,'whip'),
(85.23,p_tide,'cut'),(87.28,p_path,'zoom'),(89.58,q_marsh,'whip'),(92.08,r_bay,'black'),(93.68,r_beat,'flash'),(95.2,r_wink,'cut')]
END=98.7
