"""world 2: a real town street, a sky with clouds and sun, slimmer block people. Same interface as town.P, so all poses and faces work.
Coordinates: the main street runs along y, the camera usually looks to +y (north, clock tower at y=52). Road x -3..3, pavements to +-5.6, houses behind."""
import town
from town import *
import lib
# ------------------------------------------------------------------ fast builders (no bpy.ops: those get slow in a scene with thousands of objects)
_c={}
def _obj(me,m,p,loc,rot):
    o=bpy.data.objects.new(me.name,me);lib.S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=p
    if m: me.materials.append(m)
    return o
def box(loc,size,m,p=None,bev=.02,rot=(0,0,0)):
    a,b,c=(q/2 for q in size);me=bpy.data.meshes.new('b');me.from_pydata([(x,y,z) for x in(-a,a) for y in(-b,b) for z in(-c,c)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=_obj(me,m,p,loc,rot)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=min(bev,min(size)*.45);q.segments=3
    return o
def cyl(loc,r,h,m,p=None,rot=(0,0,0),v=40,r2=None,bev=.0):
    r2=r if r2 is None else r2;V=[(q*sin(2*pi*i/v),q*cos(2*pi*i/v),z) for q,z in((r,-h/2),(max(r2,1e-4),h/2)) for i in range(v)];me=bpy.data.meshes.new('c');me.from_pydata(V,[],[(i,v+i,v+(i+1)%v,(i+1)%v) for i in range(v)]+[tuple(range(v)),tuple(range(2*v-1,v-1,-1))]);me.validate();o=_obj(me,m,p,loc,rot)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE'
    for f in me.polygons: f.use_smooth=len(f.vertices)==4
    return o
def tor(loc,R,r,m,p=None,rot=(0,0,0)):
    a,b=40,10;V=[((R+r*cos(2*pi*j/b))*cos(2*pi*i/a),(R+r*cos(2*pi*j/b))*sin(2*pi*i/a),r*sin(2*pi*j/b)) for i in range(a) for j in range(b)];me=bpy.data.meshes.new('t');me.from_pydata(V,[],[(i*b+j,((i+1)%a)*b+j,((i+1)%a)*b+(j+1)%b,i*b+(j+1)%b) for i in range(a) for j in range(b)]);[setattr(f,'use_smooth',True) for f in me.polygons];return _obj(me,m,p,loc,rot)
town.box=box;town.cyl=cyl;town.tor=tor
# ------------------------------------------------------------------ sky
def sky(top,low,cl,k=1.,sun=None,sc=1.,cover=.50,stars=False,glow=(1,.9,.7)):
    """gradient + soft clouds + sun disc with a glow. sun: direction of the sun"""
    w=bpy.data.worlds.new('w2');lib.S.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N=t.nodes.new;K=t.links.new
    def M(op,a,b=None,c=None,cl_=False):
        n=N('ShaderNodeMath');n.operation=op;n.use_clamp=cl_
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'links') or hasattr(v,'node'): K(v,n.inputs[i])
            else: n.inputs[i].default_value=v
        return n.outputs[0]
    def X(f,a,b):
        n=N('ShaderNodeMix');n.data_type='RGBA';K(f,n.inputs[0])
        for i,v in((6,a),(7,b)):
            if hasattr(v,'node'): K(v,n.inputs[i])
            else: n.inputs[i].default_value=(*v,1)
        return n.outputs[2]
    g=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');K(g.outputs['Generated'],s.inputs[0]);x,y,z=s.outputs;zz=M('MAXIMUM',z,0.)
    base=X(M('POWER',M('MULTIPLY',zz,2.1,cl_=True),.75),low,top)
    if sun:
        v=N('ShaderNodeVectorMath');v.operation='DOT_PRODUCT';K(g.outputs['Generated'],v.inputs[0]);v.inputs[1].default_value=Vector(sun).normalized();d=M('MAXIMUM',v.outputs['Value'],0.)
        base=X(M('MULTIPLY',M('POWER',d,14.),.55),base,glow)
    # clouds: flat layer seen in perspective, two noises
    q=M('ADD',zz,.16);c=N('ShaderNodeCombineXYZ');K(M('DIVIDE',x,q),c.inputs[0]);K(M('DIVIDE',y,q),c.inputs[1])
    n=N('ShaderNodeTexNoise');K(c.outputs[0],n.inputs['Vector']);n.inputs['Scale'].default_value=1.15*sc;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.52;n.inputs['Distortion'].default_value=.25;n.name='CL'
    a=N('ShaderNodeMapRange');a.interpolation_type='SMOOTHSTEP';K(n.outputs[0],a.inputs[0]);a.inputs[1].default_value=cover;a.inputs[2].default_value=cover+.17
    sh=N('ShaderNodeMapRange');K(n.outputs[0],sh.inputs[0]);sh.inputs[1].default_value=cover+.05;sh.inputs[2].default_value=cover+.32;cc=X(sh.outputs[0],cl,tuple(.62*p+.38*u for p,u in zip(cl,top)))
    f=M('MULTIPLY',a.outputs[0],M('MULTIPLY',zz,9.,cl_=True));base=X(M('MULTIPLY',f,.94),base,cc)
    if stars:
        st=N('ShaderNodeTexVoronoi');K(g.outputs['Generated'],st.inputs['Vector']);st.inputs['Scale'].default_value=60;h=M('LESS_THAN',st.outputs['Distance'],.055);base=X(M('MULTIPLY',h,M('SUBTRACT',1.,f)),base,(1.,.97,.85))
    if sun: base=X(M('GREATER_THAN',d,.9995 if not stars else .9986),base,(1.6,1.5,1.25) if not stars else (1,.97,.85))
    # the picture sees the sky as it is, the light in the scene is gentler
    b=N('ShaderNodeBackground');K(base,b.inputs[0]);b.inputs[1].default_value=1.;b2=N('ShaderNodeBackground');b2.inputs[0].default_value=(*[.40*(.35*p+.65*u)+.60*sum(low)/3*w_ for p,u,w_ in zip(top,low,(1.12,1.,.90))],1);b2.inputs[1].default_value=k;lp=N('ShaderNodeLightPath');mx=N('ShaderNodeMixShader');K(lp.outputs['Is Camera Ray'],mx.inputs[0]);K(b2.outputs[0],mx.inputs[1]);K(b.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputWorld');K(mx.outputs[0],o.inputs[0]);return n
MOOD=dict(   # top, horizon, clouds, fill light, sun direction, sunlight (rotation, energy, colour), front light
 day=((.035,.22,.82),(.46,.76,1.),(1,1,1),.92,(-.42,1,.62),((1.0,.10,-.50),4.3,(1,.92,.78)),None),
 dusk=((.20,.13,.48),(1,.44,.20),(1,.55,.46),.80,(.30,1,.16),((1.05,.15,.70),3.4,(1,.62,.34)),None),
 night=((.010,.018,.090),(.05,.08,.28),(.10,.13,.30),.55,(-.30,1,.55),((.80,.2,-.5),1.15,(.55,.68,1)),None),
 red=((.16,.012,.03),(.85,.12,.05),(.42,.04,.05),.62,None,((.9,.15,.6),2.3,(1,.36,.22)),None),
 grey=((.20,.25,.34),(.52,.58,.66),(.72,.76,.82),.95,None,((.6,.1,-.4),1.8,(.85,.92,1)),None))
def light_(mood='day',cover=None):
    q=MOOD[mood];n=sky(q[0],q[1],q[2],q[3],q[4],cover=cover or dict(day=.465,dusk=.47,night=.53,red=.44,grey=.42)[mood],stars=mood=='night',glow=dict(day=(1,.97,.88),dusk=(1,.74,.40),night=(.25,.30,.52)).get(mood,(1,.5,.3)));sun(q[5][0],q[5][1],q[5][2],.05);sun((1.15,0,.25),dict(day=.7,dusk=1.5,night=.75,red=1.75,grey=.6)[mood],dict(day=(1,.95,.88),dusk=(1,.80,.72),night=(.62,.72,1),red=(1,.66,.54),grey=(1,1,1))[mood],.4);return n   # soft light from the camera side
# ------------------------------------------------------------------ people
class P2(town.P):
    """slimmer block person: small head, square shoulders, arms and legs like bricks"""
    HK=.80
    def M(s,part,name,col=None,rough=.62): return s.mats[part,name] if (part,name) in s.mats else town.P.M(s,part,name,col,rough)
    def __init__(s,loc=(0,0,0),rz=0,scale=1,skin=(.86,.56,.38),top=(.10,.28,.62),pants=(.06,.09,.22),shoes=(.04,.04,.05),hair=(.10,.045,.02),cut='mess',hat=None,beard=None,glasses=False,tall=0,stripe=None,coat=None,brow=None,tie=None,skirt=None,emblem=None,cheeks=False,belly=0,sleeve=None,bag=None,scarf=None,girl=False,freckles=False):
        P=town.P;P.n+=1;s.k='P%d'%P.n;s.mats={};s.obj={};s.val={};s.r=emp(loc,None,(0,0,rz));s.r.scale=(scale,)*3;s.x0=Vector(loc);s.rz=rz;M=s.M;s.scarf=None
        lh=.60;th=.64;s.lh=lh;s.b=emp((0,0,0),s.r);s.leg=[];s.arm=[];w=.64
        for d in(-1,1):
            L=emp((.163*d,0,lh),s.b);s.leg.append(L);s.A('legs',box((0,0,-lh/2+.05),(.310,.33,lh-.10),M('legs','p',pants),L,.028));s.A('legs',box((0,-.02,-lh+.055),(.318,.40,.11),M('legs','s',shoes,.45),L,.028));s.A('legs',box((0,-.021,-lh+.015),(.325,.41,.03),M('legs','so',WHITE,.6),L,.008))
        s.t=emp((0,0,lh),s.b);s.A('torso',box((0,0,th/2),(w+belly,.34+belly,th),M('torso','t',top),s.t,.035))
        if stripe: [s.A('torso',box((0,0,th*q),(w+.008,.348,.075),M('torso','st',stripe),s.t,.006)) for q in(.28,.56,.84)]
        if coat:
            for d in(-1,1): s.A('torso',box((.225*d,-.012,th/2-.005),(.215,.372,th+.012),M('torso','c',coat),s.t,.03))
            s.A('torso',box((0,.09,th/2),(w+.02,.20,th+.012),M('torso','c',coat),s.t,.03));[s.A('torso',box((.10*d,-.185,th-.09),(.07,.05,.17),M('torso','cl',tuple(.8*q for q in coat)),s.t,.02,(0,.45*d,0))) for d in(-1,1)]
        if skirt: s.A('torso',cyl((0,0,-.10),.46,.36,M('torso','sk',skirt),s.t,(0,0,pi/4),4,.33,.03))
        if tie: s.A('torso',box((0,-.180,th-.22),(.09,.02,.36),M('torso','ti',tie),s.t,.01));s.A('torso',box((0,-.185,th-.05),(.12,.03,.07),M('torso','ti',tie),s.t,.01))
        if emblem=='star':
            V=[(.13*(1 if i%2==0 else .45)*sin(i*pi/5),-.182,.36+.13*(1 if i%2==0 else .45)*cos(i*pi/5)) for i in range(10)];me=bpy.data.meshes.new('st');me.from_pydata(V+[(0,-.186,.36)],[],[(i,(i+1)%10,10) for i in range(10)]);o=bpy.data.objects.new('st',me);lib.S.collection.objects.link(o);me.materials.append(M('torso','em',(1,.78,.12)));o.parent=s.t;s.A('torso',o)
        elif emblem: s.A('torso',word(emblem,(0,-.178,th*.55),.26,M('torso','em',WHITE),s.t))
        if bag: s.A('torso',box((0,.27,.36),(.46,.22,.52),M('torso','bg',bag),s.t,.07));s.A('torso',box((0,.39,.26),(.32,.06,.22),M('torso','bg2',tuple(.7*q for q in bag)),s.t,.03));[s.A('torso',box((.21*d,-.186,.40),(.065,.02,.48),M('torso','bg2'),s.t,.008)) for d in(-1,1)]
        if scarf: s.A('torso',tor((0,0,th+.015),.20,.065,M('torso','sc',scarf),s.t));s.A('torso',box((.14,-.21,th-.16),(.11,.05,.30),M('torso','sc',scarf),s.t,.02,(0,.12,0)))
        for d in(-1,1):
            a=emp((.468*d,0,th-.06),s.t);s.arm.append(a);sl=sleeve or coat or top;s.A('arms',box((0,0,-.175),(.275,.31,.47),M('arms','a',sl),a,.032));s.A('arms',box((0,0,-.49),(.262,.295,.17),M('arms','h',skin,.55),a,.034))
            if stripe and not coat: [s.A('arms',box((0,0,z),(.283,.318,.075),M('arms','st',stripe),a,.006)) for z in(-.05,-.24)]
            if coat or sleeve: s.A('arms',box((0,0,-.385),(.284,.319,.05),M('arms','cu',tuple(.8*q for q in sl)),a,.01))
        h=s.h=emp((0,0,th),s.t);h.scale=(s.HK,)*3;s.A('head',box((0,0,.29),(.60,.56,.58),M('head','k',skin,.55),h,.135));s.A('head',cyl((0,0,0),.17,.10,M('head','k'),h,v=20));f=s.f=emp((0,-.283,.27),h);s.face_(skin,hair,brow or hair,beard,glasses,cheeks);s.to.scale=(.030,.010,.012);s.to.location.z=-.036;s.hair_(cut,hair);s.hat=None
        if girl: [s.A('head',tube([(.135*d+.035*d,-.012,.075),(.135*d+.075*d,-.016,.105)],.008,M('head','ink'),f)) for d in(-1,1)]
        if freckles: [s.A('head',sph((d*(.18+.035*i),.0,-.045-.02*(i%2)),(.010,.006,.010),M('head','fr',tuple(.62*q for q in skin)),f,seg=10)) for d in(-1,1) for i in range(3)]
        if hat: s.hat_(hat)
        s.tears=[];s.mood='happy';s.pose()
    def hair_(s,cut,c):
        h=s.h;H=lambda o:s.A('head',o)
        if cut not in('mess','bob','pony','grandma'): 
            town.P.hair_(s,cut,c);return
        m=s.M('head','hr',c,.7);r=random.Random(5)
        H(box((0,.045,.53),(.64,.56,.18),m,h,.08));H(box((0,.235,.36),(.64,.14,.42),m,h,.05));[H(box((.305*d,.09,.41),(.055,.36,.26),m,h,.025)) for d in(-1,1)]
        if cut=='mess':
            for i in range(9): x=-.27+.0675*i;H(cyl((x,-.235-.03*(i%2),.535-.012*(i%3)),.088,.27,m,h,(pi+.62-.10*(i%2),.55*(x/.27)*.5+.22,0),5,.012))             # fringe
            for i in range(17): a=2.4*i;q=.27*((i+.5)/17)**.5;x,y=q*cos(a),.04+q*sin(a);H(cyl((x,y,.67-.25*q),.105,.27+.05*(i%3),m,h,(-.55-1.2*(y-.04)+.15*(i%2),.5+1.7*x,a),5,.010))
        if cut=='bob' or cut=='pony':
            H(box((0,.235,.17 if cut=='bob' else .30),(.67,.17,.66 if cut=='bob' else .40),m,h,.06));[H(box((.325*d,.02,.24 if cut=='bob' else .36),(.075,.42,.54 if cut=='bob' else .30),m,h,.035)) for d in(-1,1)];[H(box((x,-.285,.50),(.20,.06,.14),m,h,.03,(0,a,0))) for x,a in((-.20,-.25),(0,-.1),(.20,.22))]
            if cut=='pony': H(sph((0,.36,.52),.10,m,h));H(tube([(0,.38,.52),(0,.56,.50),(0,.60,.25),(0,.52,.0)],.085,m,h))
        if cut=='grandma': H(sph((0,.16,.74),.17,m,h));[H(sph((.24*sin(a),-.20*abs(cos(a))-.03,.575),.10,m,h,seg=18)) for a in(-1.3,-.65,0,.65,1.3)]
def hero(loc=(0,0,0),rz=0,**k): return P2(loc,rz,1.,**dict(dict(skin=(.92,.62,.43),top=(.93,.92,.88),stripe=(.08,.22,.60),coat=(1,.62,.03),pants=(.10,.20,.42),shoes=(.85,.09,.06),hair=(.30,.095,.025),cut='mess',freckles=True),**k))
def gramps(loc=(0,0,0),rz=0,**k): return P2(loc,rz,1.03,**dict(dict(skin=(.88,.58,.42),top=(.90,.86,.76),coat=(.09,.34,.20),pants=(.25,.17,.11),shoes=(.10,.05,.03),hair=(.86,.86,.88),cut='side',beard=(.92,.92,.93),glasses=True,tie=(.75,.10,.08)),**k))
def mama(loc=(0,0,0),rz=0,**k): return P2(loc,rz,1.03,**dict(dict(skin=(.92,.62,.43),top=(.86,.20,.34),pants=(.13,.17,.32),shoes=(.90,.88,.85),hair=(.30,.095,.025),cut='bob',girl=True),**k))
def gregg(loc=(0,0,0),rz=0,**k): return P2(loc,rz,.98,**dict(dict(skin=(.95,.70,.52),top=(.14,.62,.32),sleeve=(.92,.92,.90),pants=(.22,.22,.26),shoes=(.95,.95,.95),hair=(.90,.62,.16),cut='short',emblem='G'),**k))
def rosa(loc=(0,0,0),rz=0,**k): return P2(loc,rz,.90,**dict(dict(skin=(.45,.23,.12),top=(.98,.78,.14),pants=(.45,.20,.60),shoes=(.95,.35,.55),hair=(.03,.02,.02),cut='pony',girl=True,emblem='star'),**k))
TW=[dict(skin=(.42,.21,.11),top=(.85,.13,.10),pants=(.07,.09,.17),hair=(.02,.015,.012),cut='curl'),dict(skin=(.95,.68,.52),top=(.46,.20,.66),skirt=(.30,.12,.46),pants=(.95,.68,.52),hair=(.85,.60,.20),cut='bob',girl=True,glasses=True),dict(skin=(.84,.54,.36),top=(.92,.92,.90),coat=(.08,.10,.20),tie=(.85,.10,.08),pants=(.08,.10,.20),hair=(.05,.03,.02),cut='short',hat='top'),dict(skin=(.62,.35,.20),top=(.06,.58,.54),pants=(.85,.80,.70),hair=(.03,.02,.02),cut='pony',girl=True),
    dict(skin=(.95,.68,.50),top=(.98,.46,.08),pants=(.10,.28,.46),hair=(.72,.16,.04),cut='mess'),dict(skin=(.95,.70,.55),top=(.95,.52,.66),coat=(.55,.32,.62),pants=(.35,.25,.40),hair=(.85,.85,.88),cut='grandma',glasses=True,girl=True),dict(skin=(.90,.60,.42),top=(.20,.50,.88),pants=(.55,.50,.42),hair=(.35,.22,.10),cut='short',belly=.08),dict(skin=(.36,.18,.10),top=(.90,.88,.84),coat=(.10,.42,.70),pants=(.10,.10,.12),hair=(.02,.015,.012),cut='short')]
def one_(i,loc=(0,0,0),rz=0,**k): return P2(loc,rz,(1.,1.,1.05,.97,.94,.96,1.02,1.04)[i%8],**dict(TW[i%8],**k))
def run(p,T,v=2.6,a=1.): q=sin(T*2*pi*v+p.x0.x*3);p.pose((1.35*q*a,.06),(-1.35*q*a,.06),-1.0*q*a,1.0*q*a,(-.05,0,.04*q),(.22*a,.05*q,0),.10*abs(cos(T*2*pi*v+p.x0.x*3)))
# ------------------------------------------------------------------ town
FC=[(.96,.62,.50),(.98,.84,.55),(.62,.82,.78),(.78,.74,.95),(.95,.93,.88),(.66,.80,.96),(.96,.70,.76),(.74,.40,.30)]
AW=[(.88,.12,.10),(.08,.55,.42),(.10,.38,.80),(.98,.62,.08),(.60,.22,.62)]
SG=['BAKERY','TOYS','CAFE','BOOKS','PIZZA','FLOWERS','BARBER','FISH']
def front(i,lit=False,night=False):
    """a town house with a shop. Its front looks to -y, width 5, origin at the left foot corner middle"""
    r=random.Random(i*7+1);fl=(3,2,4,3,2,3,4,2)[i%8];w=(4.9,4.4,5.4,4.6,5.2,4.9,4.5,5.)[i%8];c=FC[i%8];z0=2.7;h=z0+2.15*(fl-1)+.35;tr=mat('trm',(.95,.94,.90),.7);m=mat('fc%d'%(i%8),c,.85);dk=mat('fcd%d'%(i%8),tuple(.62*q for q in c),.85)
    g=mat('gl2%d'%lit,(1,.70,.30) if lit else (.22,.42,.62),.10,emit=1.7 if lit else 0);gd=mat('gl3',(.07,.10,.17),.12) if lit else g;sh=mat('shg%d'%lit,(1,.76,.42) if lit else (.12,.24,.38),.08,emit=2.0 if lit else 0);d=6.
    box((0,d/2,h/2),(w,d,h),m,None,0);box((0,-.06,z0),(w+.10,.22,.22),tr,None,.03);box((0,-.10,h-.05),(w+.24,.40,.26),tr,None,.04);[box((q*(w/2-.10),-.05,h/2),(.24,.16,h),dk,None,.02) for q in(-1,1)]
    # shop: big window, door, awning, sign
    box((0,-.04,.20),(w-.4,.14,.40),dk,None,.02);box((-.62,-.06,1.28),(w-2.1,.10,1.72),tr,None,.02);box((-.62,-.10,1.28),(w-2.3,.08,1.54),sh,None,0);[box((-.62+q*(w-2.3)/3,-.13,1.28),(.06,.06,1.54),tr,None,0) for q in(-.5,.5)]
    dc=mat('dr%d'%(i%4),((.75,.12,.10),(.08,.36,.34),(.12,.24,.55),(.40,.20,.09))[i%4],.6);x=w/2-.85;box((x,-.05,1.05),(1.06,.12,2.10),tr,None,.02);box((x,-.10,1.02),(.88,.10,1.96),dc,None,.02);box((x,-.14,1.42),(.58,.06,.80),sh,None,.02);sph((x-.32,-.19,.98),.045,mat('knob2',(1,.75,.25),.3,1),seg=10)
    a=AW[i%5];n=9
    for q in range(n): box((-w/2+.25+(w-.5)*(q+.5)/n,-.62,2.40),((w-.5)/n,1.25,.05),mat('aw2%d'%(i%5 if q%2==0 else 9),a if q%2==0 else (.95,.95,.92),.85),None,0,(.33,0,0));box((-w/2+.25+(w-.5)*(q+.5)/n,-1.21,2.10),((w-.5)/n,.04,.18),mat('aw2%d'%(i%5 if q%2==0 else 9)),None,.0)
    box((-.3,-.20,z0+.42),(2.6,.12,.52),mat('sgb%d'%(i%4),((.10,.12,.18),(.92,.90,.84),(.60,.14,.10),(.08,.30,.26))[i%4],.7),None,.03);word(SG[i%8],(-.3,-.27,z0+.41),.36,mat('sgt%d'%(i%4==1),(.12,.10,.12) if i%4==1 else (1,.90,.62),.6,emit=.25 if not lit else 1.2),ext=.01)
    k=3 if w>4.7 else 2
    for f in range(fl-1):
        for j in range(k):
            wx=(j-(k-1)/2)*(w/k*.92);wz=z0+1.22+2.15*f+(.12 if f==0 else 0);G=g if r.random()<.62 or not lit else gd;box((wx,-.04,wz),(1.0,.14,1.34),tr,None,.02);box((wx,-.09,wz),(.80,.10,1.14),G,None,0);box((wx,-.15,wz),(.05,.04,1.14),tr,None,0);box((wx,-.15,wz+.10),(.80,.04,.05),tr,None,0);box((wx,-.14,wz-.72),(1.14,.28,.09),tr,None,.02)
            if (i+j+f)%3==0: box((wx,-.24,wz-.58),(.94,.24,.20),mat('fbx',(.45,.22,.10),.9),None,.02);[sph((wx-.38+.127*q,-.27,wz-.42),.105,mat('fl2%d'%((q+i)%3),((.95,.18,.28),(1,.80,.20),(.25,.60,.18))[(q+i)%3],.85),seg=10) for q in range(7)]
            elif (i+f)%2: [box((wx+q*.66,-.06,wz),(.28,.08,1.30),mat('shu%d'%(i%3),((.10,.36,.36),(.62,.14,.10),(.16,.30,.52))[i%3],.8),None,.02) for q in(-1,1)] if k==2 or w>5.1 else None
    if i%2==0:                                                          # gabled roof
        R=mat('rf2%d'%(i%3),((.70,.20,.10),(.22,.26,.38),(.55,.24,.12))[i%3],.85);H_=1.9;a_=w/2+.25;me=bpy.data.meshes.new('g');me.from_pydata([(-a_,-.35,0),(a_,-.35,0),(0,-.35,H_),(-a_,d,0),(a_,d,0),(0,d,H_)],[],[(1,4,5,2),(3,0,2,5),(0,3,4,1)]);o=bpy.data.objects.new('g',me);lib.S.collection.objects.link(o);me.materials.append(R);o.location=(0,0,h+.05);me2=bpy.data.meshes.new('g');me2.from_pydata([(-a_+.1,-.12,0),(a_-.1,-.12,0),(0,-.12,H_-.08)],[],[(0,1,2)]);o=bpy.data.objects.new('g',me2);lib.S.collection.objects.link(o);me2.materials.append(m);o.location=(0,0,h+.05);cyl((0,-.14,h+.75),.34,.10,tr,None,(pi/2,0,0),24);cyl((0,-.18,h+.75),.25,.10,g,None,(pi/2,0,0),24);box((w*.28,2,h+1.5),(.6,.6,1.6),mat('ch2',(.55,.28,.20),.9),None,.04)
    else: box((0,d/2,h+.22),(w+.1,d,.34),dk,None,.03);box((0,d/2+.2,h+.34),(w-.5,d-.6,.2),mat('rft',(.45,.46,.50),.9),None,0);cyl((w*.22,1.8,h+1.35),.62,1.1,mat('tank',(.50,.28,.14),.9),None,v=14);cyl((w*.22,1.8,h+2.1),.72,.45,mat('tankr',(.30,.18,.12),.9),None,v=14,r2=.05)
def tree2(c=(.13,.48,.10),s=1.):
    cyl((0,0,.8),.13,1.7,mat('tr2',(.30,.16,.08),.9),v=9,r2=.10);m=mat('lf%.2f'%c[0],c,.95);r=random.Random(4);[sph((.55*cos(a)*q,.55*sin(a)*q,z),(R,R,R*.86),m,seg=12) for a,q,z,R in((0,0,2.35,.95),(.4,1.2,2.0,.66),(2.5,1.2,2.1,.70),(4.5,1.15,1.95,.66),(1.4,.7,2.95,.62),(5.5,.8,2.85,.58))]
def lamp2(lit=False):
    m=mat('lp2',(.03,.05,.07),.4);cyl((0,0,.16),.13,.32,m,v=12);cyl((0,0,1.7),.050,3.3,m,v=10);box((0,0,3.36),(.08,.9,.08),m,None,.02)
    for d in(-1,1): cyl((0,.40*d,3.16),.13,.30,mat('lpg%d'%lit,(1,.80,.45),.4,emit=9 if lit else .4),v=12,r2=.17);cyl((0,.40*d,3.34),.22,.10,m,v=12,r2=.05)
def tower(lit=False,x=0,y=50,s=1.):
    """clock tower at the end of the street"""
    st=mat('tw',(.86,.72,.55),.9);sd=mat('twd',(.62,.46,.33),.9);t=mat('trm',(.95,.94,.90),.7);e=emp((x,y,0));e.scale=(s,)*3;box((0,0,8),(5.2,5.2,16),st,e,.05);[box((a*2.45,b*2.45,8),(.7,.7,16.2),sd,e,.03) for a in(-1,1) for b in(-1,1)];[box((0,0,z),(5.8,5.8,.5),t,e,.05) for z in(5.2,11.2,16.2)];box((0,-2.6,1.7),(2.2,.3,3.4),mat('twg',(.24,.12,.06),.8),e,.05);cyl((0,-2.68,3.4),1.1,.2,mat('twg'),e,(pi/2,0,0),24)
    for z in(7.6,): [box((q,-2.62,z),(.8,.1,2.),mat('gl2%d'%lit,(1,.70,.30) if lit else (.22,.42,.62),.1,emit=1.7 if lit else 0),e,.02) for q in(-1.2,1.2)]
    cyl((0,-2.70,13.7),1.85,.3,mat('twr',(.20,.12,.08),.6),e,(pi/2,0,0),40);cyl((0,-2.82,13.7),1.62,.2,mat('twc%d'%lit,(1,.95,.82),.6,emit=.4 if not lit else 1.6),e,(pi/2,0,0),40);[box((1.32*sin(i*pi/6),-2.94,13.7+1.32*cos(i*pi/6)),(.10,.03,.30),mat('ktx',INK),e,0,(0,i*pi/6,0)) for i in range(12)]
    hh=emp((0,-2.97,13.7),e);box((0,0,.40),(.16,.03,.95),mat('ktx'),hh,0);mm=emp((0,-3.0,13.7),e);box((0,0,.58),(.10,.03,1.35),mat('ktx'),mm,0);sph((0,-2.98,13.7),.14,mat('ktx'),e,seg=14)
    box((0,0,18),(4.6,4.6,3.2),st,e,.05);[box((0,-2.25,18),(1.6,.2,2.2),mat('twb',(.05,.04,.05),.9),e,.05)];cyl((0,0,21.8),3.9,4.8,mat('twrf',(.16,.36,.40),.7),e,(0,0,pi/4),4,.05);sph((0,0,24.4),.28,mat('knob2',(1,.75,.25),.3,1),e);return hh,mm
def mountains(mood):
    c,w=dict(day=((.36,.55,.80),(.86,.93,1)),dusk=((.42,.24,.44),(.95,.55,.48)),night=((.03,.05,.15),(.08,.12,.28)),red=((.22,.03,.05),(.50,.08,.06)),grey=((.42,.48,.56),(.70,.74,.80)))[mood];a=mat('mt'+mood,c,1.,emit=.25);b=mat('mtw'+mood,w,1.,emit=.25);r=random.Random(5)
    for i in range(15): x=-130+18.5*i+r.uniform(-4,4);h=r.uniform(20,44)*(.75+.35*abs(i-7)/7);R=r.uniform(17,24);y=150+r.uniform(-8,8);cyl((x,y,h/2-2),R,h,a,v=9,r2=.4);cyl((x,y-.6,h*.80-2),R*.40*.98,h*.42,b,v=9,r2=.4)
CACHE=os.path.dirname(os.path.abspath(__file__))+'/out/w2/'
class Street:
    """the whole town around the main street, loaded from out/w2/<mood>.blend (built once by "python3 w2.py <mood>"). .cars move with (T)"""
    def __init__(s,mood='day',cars=True,people=0,cover=None,park=True,build=False,seed=1,bunt=True):
        lit=mood in('night','dusk','red');s.mood=mood;s.cars=[];s.walk=[];r=random.Random(seed)
        if build: s.build(mood,lit)
        else:
            with bpy.data.libraries.load(CACHE+mood+'.blend') as (a,b): b.objects=list(a.objects);b.meshes=[m for m in a.meshes if m.startswith('CM')]
            for o in b.objects: lib.S.collection.objects.link(o)
        O=lib.S.collection.objects;s.sky=light_(mood,cover);s.CM=[next(m for m in bpy.data.meshes if m.name.startswith('CM%d'%i)) for i in range(5)];s.hands=[next(o for o in O if o.name.startswith(n)) for n in('HANDH','HANDM')]
        if build: return
        for o in O:
            if o.name.startswith('PARK'): o.hide_render=not park
            if o.name.startswith('BUNT'): o.hide_render=not bunt
        if cars:
            for i,(x,y,v) in enumerate(((1.0,2,5.),(-1.0,40,-5.5),(1.0,-18,5.),(-1.0,27,-5.5),(1.0,30,5.))): s.cars.append((put(s.CM[(i*2+1)%5],x,y,0,0 if v>0 else pi),y,v))
        for i in range(people):
            d=(-1,1)[i%2];p=one_((i*3+seed)%8,(d*(4.35+.5*((i*7)%3)/2),(-3,3,7.5,21,25,29,33,37,-8,-12)[i%10]+1.5*(i//10),.09),0 if (i//2)%2 else pi);s.walk.append((p,1 if (i//2)%2 else -1,r.random()))
    def build(s,mood,lit):
        far=tw=bunt=park=True;seed=1;r=random.Random(seed)
        gr=mat('gr2'+mood,(.30,.62,.16) if mood in('day','grey') else (.12,.24,.10) if mood!='night' else (.04,.10,.06),.95);box((0,40,-.10),(300,300,.1),gr,None,0)
        box((0,16,-.045),(6.0,100,.09),mat('asp',(.115,.12,.15),.9),None,0);pv=mat('pv',(.80,.77,.74),.9);pj=mat('pvj',(.60,.57,.56),.9);kb=mat('kb',(.92,.91,.88),.8)
        def pave(x0,x1,y0,y1,z=.10):
            box(((x0+x1)/2,(y0+y1)/2,z/2-.02),(x1-x0,y1-y0,z),pv,None,0);[box((x0+(x1-x0)*q,(y0+y1)/2,z-.016),(.022,y1-y0,.006),pj,None,0) for q in(.33,.66)];me=one(lambda:box((0,0,0),(x1-x0,.022,.006),pj,None,0));[put(me,(x0+x1)/2,y0+1.0*j,z-.016) for j in range(int(y1-y0))]
        cr=(14.,) 
        for d in(-1,1):
            for y0,y1 in((-34,11.4),(17.6,66)): x=sorted((3.*d,5.75*d));pave(x[0],x[1],y0,y1);box((3.06*d,(y0+y1)/2,.055),(.16,y1-y0,.13),kb,None,.02)
        ln=mat('ln2',(.97,.95,.88),.8);yl=mat('ln3',(1,.76,.12),.8);L_=one(lambda:box((0,0,0),(.13,1.6,.012),yl,None,0));[put(L_,0,-32+3.2*j,.004) for j in range(30) if abs(-32+3.2*j-14.5)>4.5]
        box((0,14.5,-.040),(160,6.0,.09),mat('asp'),None,0);[box((d*2.75,16,.003),(.09,100,.012),ln,None,0) for d in(-1,1)]
        Z=one(lambda:[box((-2.45+.70*i,0,0),(.42,2.2,.012),ln,None,0) for i in range(8)]);[put(Z,0,y,.008) for y in(-1.0,9.6,19.4,34)]
        H=[one(lambda:front(i,lit)) for i in range(8)];W_=(4.9,4.4,5.4,4.6,5.2,4.9,4.5,5.);k=seed
        for d in(-1,1):
            y=-33.;k+=3
            while y<62:
                i=k%8;w=W_[i]
                if y<17.6 and y+w>11.2: y=17.8;continue
                put(H[i],d*5.8,y+w/2,0,pi/2 if d>0 else -pi/2) if 0 else put(H[i],d*5.8,y+w/2,0,(-pi/2 if d>0 else pi/2)*1);y+=w+.06;k+=3 if (k%2) else 1
            for j in range(9):                                       # houses in the side street
                i=(k+j*3)%8;[put(H[(i+q)%8],d*(14.5+5.3*j),(18.2 if q else 10.9),0,0 if q else pi) for q in(0,1)]
        T_=[one(lambda:tree2(c)) for c in(((.13,.48,.10),(.24,.58,.12),(.98,.48,.62)) if mood!='night' else ((.03,.13,.06),(.05,.16,.06),(.30,.16,.28)))];L=one(lambda:lamp2(lit));s.trees=T_
        for j in range(14):
            y=-31+7*j
            if 10<y<19: continue
            for d in(-1,1): put(L,d*3.45,y+3.4,.08);put(T_[(j+(d>0))%2 if (j*3+(d>0))%5 else 2],d*3.75,y,.08,j*1.3,.92+.12*(j%3))
        if far:
            hills=mat('hl2'+mood,(.34,.62,.22) if mood in('day','grey') else (.16,.22,.14) if mood!='night' else (.04,.09,.07),1.)
            for x,y,R,z in((-60,92,34,15),(58,96,36,17),(-22,104,24,9),(24,106,26,10),(-92,60,30,12),(94,62,30,13)): sph((x,y,-2),(R,R*.7,z),hills,seg=36)
            for i in range(46):
                x=r.uniform(-80,80);y=r.uniform(70,96)
                if abs(x)<9: continue
                q=0
                for hx,hy,R,z in((-60,92,34,15),(58,96,36,17),(-22,104,24,9),(24,106,26,10)): u=((x-hx)/R)**2+((y-hy)/(R*.7))**2;q=max(q,z*math.sqrt(1-u)-2 if u<1 else 0)
                put(H[i%8] if i%4 else T_[i%3],x,y,q-.6,r.uniform(-.2,.2),1. if i%4 else 2.2)
            mountains(mood)
        if tw: s.hands=tower(lit,0,58);box((0,57,.02),(17,17,.12),pv,None,0)
        if bunt:
            for y in(4.5,24,40):
                for i in range(17): q=i/16*2-1;box((5.4*q,y,5.6-1.0*(1-q*q)),(.30,.02,.36),mat('bn2%d'%(i%4),((.92,.14,.12),(1,.76,.10),(.10,.45,.85),(.95,.94,.90))[i%4],.8),None,0,(0,pi/4,0)).name='BUNT'
        CM=[one(lambda:car2(i,lit)) for i in range(5)]
        for i,m in enumerate(CM): m.name='CM%d'%i;m.use_fake_user=True
        for j,(d,y) in enumerate(((1,25),(-1,30),(1,38),(-1,43),(-1,-9),(1,-14),(1,46),(-1,22.6))): put(CM[(j*2+(d>0))%5],d*2.15,y,0,0 if d>0 else pi).name='PARK%d'%j
        s.hands[0].name='HANDH';s.hands[1].name='HANDM'
    def __call__(s,T):
        for o,y,v in s.cars: o.location.y=(y+v*T+34)%96-34
        for p,v,q in s.walk: p.walk(T+q,1.5,.5);p.r.location.y=p.x0.y-v*1.0*T;p.face('happy',0,p.idle(T))
def car2(i,lit=False):
    c=((.90,.10,.08),(1,.72,.05),(.08,.40,.85),(.94,.95,.97),(.12,.66,.45))[i%5];m=mat('cr2%d'%i,c,.28);g=mat('cg2',(.08,.13,.20),.08);bk=mat('tyre',(.05,.05,.06),.8);t=mat('lp2',(.03,.05,.07),.4)
    box((0,0,.52),(1.62,3.4,.52),m,None,.14);me=box((0,-.15,1.02),(1.40,1.85,.56),m,None,.16);box((0,-.15,1.03),(1.44,1.45,.36),g,None,.05);box((0,-.15,1.03),(1.18,1.90,.38),g,None,.05);[box((0,y,.36),(1.56,.16,.20),t,None,.04) for y in(-1.70,1.70)]
    [(cyl((dx*.76,dy*1.08,.34),.34,.24,bk,None,(0,pi/2,0),v=20),cyl((dx*.885,dy*1.08,.34),.18,.03,mat('rim',(.75,.77,.80),.3),None,(0,pi/2,0),v=16)) for dx in(-1,1) for dy in(-1,1)];[box((dx*.55,1.70,.60),(.32,.06,.18),mat('hd2%d'%lit,(1,.95,.72),.3,emit=5 if lit else .8),None,.03) for dx in(-1,1)];[box((dx*.58,-1.70,.60),(.28,.06,.14),mat('tl2%d'%lit,(.95,.05,.03),.4,emit=3 if lit else .5),None,.03) for dx in(-1,1)]
    if i==1: box((0,-.15,1.38),(.50,.24,.16),mat('taxi',(1,.95,.75),.5,emit=1.),None,.03)
def roofcam(): return ((0,-20,13),(0,20,3))
# ------------------------------------------------------------------ at home. The room stands in the street, so an open door shows the real town outside
class Home:
    """living room 5.2 x 5 m, open to the camera. Back wall y=2.4 with the front door (hinge .door) at x=-1.05 and a window. .lamp: warm light, .clock hands"""
    def __init__(s,mood='night',door=True,k=1.):
        s.st=Street(mood,cars=False,park=False,bunt=False);n=mood!='day';s.n=n;z0=.10;wl=mat('hw%d'%n,(.30,.50,.52) if n else (.98,.80,.52),.85);w2=mat('hw2%d'%n,(.90,.88,.82),.7);fl=mat('hf',(.52,.28,.13),.6);fd=mat('hfd',(.36,.18,.08),.7);y=2.4;a,b=-1.60,-.50
        box((0,-1.2,z0-.06),(5.4,7.4,.12),fl,None,0);[box((0,-4.7+.42*i,z0+.004),(5.4,.02,.006),fd,None,0) for i in range(17)]
        def wall(x0,x1,z1,z2): box(((x0+x1)/2,y+.10,(z1+z2)/2),(x1-x0,.20,z2-z1),wl,None,0)
        if door: wall(-2.7,a,z0,3.0);wall(a,b,2.32,3.0);wall(b,.55,z0,3.0)
        else: wall(-2.7,.55,z0,3.0)
        wall(.55,2.05,z0,1.15);wall(.55,2.05,2.55,3.0);wall(2.05,2.7,z0,3.0)
        [box((d*2.75,-1.2,1.5),(.12,7.4,3.0),wl,None,0) for d in(-1,1)];box((0,-1.2,3.06),(5.6,7.4,.12),mat('cei%d'%n,(.42,.27,.16) if n else (.96,.93,.86),.8),None,0);bm=mat('bem',(.30,.15,.07),.7);[box((0,-3.6+1.45*i,2.90),(5.4,.20,.22),bm,None,.03) for i in range(5)];cyl((.35,.95,2.72),.012,.5,mat('lp2',(.03,.05,.07),.4),None,v=8);cyl((.35,.95,2.42),.30,.20,mat('pnd',(.88,.22,.12) if n else (.10,.45,.55),.5),None,v=28,r2=.09);sph((.35,.95,2.33),.10,mat('pnb%d'%n,(1,.86,.55),.4,emit=8 if n else .6),None,seg=16);[box((q,y-.02,z0+.09),(p,.06,.18),w2,None,.01) for q,p in((1.12,3.1),(-2.17,1.08))];[box((d*2.67,-1.2,z0+.09),(.06,7.4,.18),w2,None,.01) for d in(-1,1)]
        for q in(.55,1.30,2.05): box((q,y-.02,1.85),(.08,.12,1.46),w2,None,.01)
        [box((1.30,y-.02,z),(1.58,.12,.08),w2,None,.01) for z in(1.12,1.85,2.58)];c=mat('cur',(.80,.16,.18) if n else (.98,.95,.88),.9);[[box((1.30+d*(.92+.09*i),y-.10-.03*(i%2),1.75),(.10,.10,2.0),c,None,.03) for i in range(4)] for d in(-1,1)];tube([(.05,y-.12,2.80),(2.55,y-.12,2.80)],.03,mat('gold2',(1,.72,.12),.25,1))
        if door:
            [box((q,y-.03,1.22),(.12,.14,2.3),w2,None,.01) for q in(a-.03,b+.03)];box(((a+b)/2,y-.03,2.38),(1.28,.14,.14),w2,None,.01);s.door=d=emp((a+.03,y+.04,z0));dc=mat('hdc',(.62,.14,.10),.55);W_=1.04
            for q,z,p,h in((.52,.62,W_,1.24),(.13,1.52,.26,.62),(W_-.13,1.52,.26,.62),(.52,2.02,W_,.40)): box((q,0,z),(p,.09,h),dc,d,.0)
            s.pane=box((.52,0,1.52),(.54,.03,.60),mat('pane',(.50,.62,.80) if n else (.8,.9,1),.3,alpha=.10),d,0);[box((.52,-.03,z),(.72,.06,.05),mat('hdd',(.42,.08,.06),.6),d,.01) for z in(1.22,1.82)];sph((W_-.12,-.10,1.02),.055,mat('gold2'),d,seg=16);[box((W_-.12,-.07,z),(.16,.06,.12),mat('gold2'),d,.02) for z in(.75,1.98,2.12)];box((.52,-.06,.42),(.7,.03,.5),mat('hdd'),d,.02)
        box((.1,.3,z0+.012),(2.9,1.9,.024),mat('rug',(.62,.13,.14),.95),None,.01);box((.1,.3,z0+.018),(2.6,1.6,.024),mat('rug2',(.92,.76,.48),.95),None,.01);box((.1,.3,z0+.024),(2.3,1.3,.024),mat('rug'),None,.01)
        # sideboard with lamp, pictures, clock
        box((1.72,1.95,z0+.42),(1.3,.55,.84),mat('sbd',(.42,.21,.09),.6),None,.03);[box((1.40+.62*i,1.66,z0+.45),(.54,.03,.62),mat('sbd2',(.55,.29,.13),.6),None,.02) for i in(0,1)];s.lamp=emp((2.15,1.9,z0+.84));cyl((0,0,.16),.05,.32,mat('gold2'),s.lamp,v=14);cyl((0,0,.46),.24,.34,mat('lsh%d'%n,(1,.78,.42),.7,emit=3.2 if n else .2),s.lamp,v=24,r2=.15)
        s.vase=lathe([(.06,0),(.13,.06),(.15,.18),(.07,.30),(.10,.38)],mat('vas',(.12,.42,.85),.25),None,24,loc=(1.28,1.88,z0+.84));[sph((1.28+.06*cos(i*2.1),1.88+.05*sin(i*2.1),z0+1.30+.03*(i%2)),.075,mat('fl2%d'%(i%3),((.95,.18,.28),(1,.80,.20),(.25,.60,.18))[i%3],.85),None,seg=12) for i in range(5)]
        for q,z,c in((-.02,1.75,(.98,.80,.35)),(-.02,2.38,(.40,.72,.85))): box((q,y-.03,z),(.44,.05,.46),mat('sbd2'),None,.02);box((q,y-.06,z),(.34,.03,.36),mat('pp%.2f'%c[0],c,.9),None,0);sph((q-.05,y-.08,z-.02),(.07,.01,.07),mat('pf1',(.92,.62,.43),.8),None,seg=14);sph((q+.08,y-.08,z-.06),(.055,.01,.055),mat('pf1'),None,seg=14)
        k_=s.clock=emp((-2.15,y-.03,2.25));cyl((0,0,0),.30,.07,mat('sbd'),k_,(pi/2,0,0),32);cyl((0,-.03,0),.255,.05,mat('ckf',(.98,.96,.88),.6,emit=.25),k_,(pi/2,0,0),32);[box((.21*sin(i*pi/6),-.06,.21*cos(i*pi/6)),(.014,.01,.045),mat('ktx',INK),k_,0,(0,i*pi/6,0)) for i in range(12)];s.hh=emp((0,-.07,0),k_);box((0,0,.06),(.028,.01,.14),mat('ktx'),s.hh,0);s.mm=emp((0,-.08,0),k_);box((0,0,.09),(.020,.01,.20),mat('ktx'),s.mm,0);s.sec=emp((0,-.09,0),k_);box((0,0,.09),(.010,.008,.22),mat('red',(.9,.05,.04),.5),s.sec,0)
        s.time(11.97 if n else 8.2)
        if n: light((2.1,1.3,1.75),(0,0,.8),70*k,.35,(1,.66,.32),'POINT');light((0,-3.8,2.7),(0,.6,1.),105*k,2.2,(1,.84,.64));light((.35,.95,2.15),(.35,.9,0),34*k,.3,(1,.76,.46),'POINT');light((-1.05,3.6,2.4),(-.8,0,.4),60*k,.9,(.45,.62,1));light((-1.05,1.75,2.25),(-1.05,3.2,1.6),16*k,.3,(1,.82,.60))
        else: light((1.3,3.4,2.6),(0,0,.6),420*k,1.6,(1,.93,.78));light((0,-3.8,2.7),(0,.6,1.1),205*k,2.6,(1,.94,.86));light((0,-1.2,.5),(0,-1.0,3),45*k,2.5,(1,.90,.78))
    def time(s,h): s.hh.rotation_euler[1]=h*pi/6;s.mm.rotation_euler[1]=(h%1)*2*pi;s.sec.rotation_euler[1]=0
def thing(loc=(0,0,0),rz=0,k=1.9):
    """the thing in the dark: far too tall, black, only eyes and a grin"""
    i=(.012,.010,.020);p=P2(loc,rz,1.,skin=i,top=i,pants=i,shoes=i,hair=i,cut='mess');p.r.scale=(.72,.72,k);w=mat('thw',(1,.97,.88),.5,emit=6)
    for o in p.obj['head']:
        if o.parent in p.eye or o.parent==p.mo or o in(p.smile,p.frown,p.flat) or any(o in a for a in p.arc): o.scale=(0,0,0)
    [sph((.13*d,-.012,.05),(.050,.02,.034),w,p.f,seg=18) for d in(-1,1)];p.grin=tube([(-.21,-.006,-.04),(-.13,-.012,-.125),(0,-.014,-.150),(.13,-.012,-.125),(.21,-.006,-.04)],.016,w,p.f);return p
def grin(p,q):
    """a smile that grows too wide, q 0..1"""
    k=1+1.35*q;p.smile.scale=(k,1,1+.9*q);p.smile.location.z=.105*.9*q-.012*q
def housefront(i=3,lit=True,y=2.,x=0): return put(one(lambda:front(i,lit)),x,y,.1)
if __name__=='__main__':
    os.makedirs(CACHE,exist_ok=True)
    for m in sys.argv[1:]:
        setup(100,100,1);Street(m,build=True)
        for o in list(lib.S.collection.objects):                            # lights and camera come later
            if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
            elif o.type=='FONT': pass
        bpy.ops.wm.save_as_mainfile(filepath=CACHE+m+'.blend',compress=False);print('BUILT',m,flush=True)
