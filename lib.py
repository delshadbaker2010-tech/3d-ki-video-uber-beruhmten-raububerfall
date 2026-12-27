import bpy,math,random,os
from math import sin,cos,pi,radians as rad
from mathutils import Vector
S=None
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles')
    global S,_m; S=bpy.context.scene; _m={}; _sm.clear()
    S.render.engine='CYCLES'; S.render.resolution_x=720; S.render.resolution_y=1280
    c=S.cycles; c.samples=5; c.use_adaptive_sampling=False; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'
    c.max_bounces=3; c.diffuse_bounces=1; c.glossy_bounces=2; c.transmission_bounces=3; c.transparent_max_bounces=6; c.use_light_tree=False; c.use_fast_gi=True; c.ao_bounces_render=1
    c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.sample_clamp_direct=8
    S.render.use_persistent_data=True; S.view_settings.view_transform='AgX'
    S.view_settings.exposure=.4
    try: S.view_settings.look='AgX - Punchy'
    except Exception as e: print(e)
    S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
    if os.environ.get('GPU'): use_gpu()
def use_gpu():
    """GPU=1 in the environment: render on an NVIDIA card (OptiX, else CUDA), fall back to the CPU"""
    p=bpy.context.preferences.addons['cycles'].preferences
    for k in('OPTIX','CUDA'):
        try: p.compute_device_type=k; p.get_devices()
        except Exception: continue
        d=[x for x in p.devices if x.type==k]
        if d:
            for x in p.devices: x.use=x.type==k
            S.cycles.device='GPU'; S.cycles.denoising_use_gpu=True; return k
    print('no usable GPU, using the CPU')
def world(c1,s=1.,c2=None):
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear()
    b=t.nodes.new('ShaderNodeBackground'); o=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0])
    b.inputs[0].default_value=(*c1,1); b.inputs[1].default_value=s
    if c2:
        g=t.nodes.new('ShaderNodeTexCoord'); x=t.nodes.new('ShaderNodeSeparateXYZ'); r=t.nodes.new('ShaderNodeValToRGB')
        t.links.new(g.outputs['Generated'],x.inputs[0]); t.links.new(x.outputs[2],r.inputs[0]); t.links.new(r.outputs[0],b.inputs[0])
        e=r.color_ramp.elements; e[0].position=0; e[0].color=(*c2,1); e[1].position=.42; e[1].color=(*c1,1)
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,emit=0,trans=0,sss=0,noise=0,ior=1.45,alpha=1):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED')
    i=b.inputs; i['Base Color'].default_value=(*col,1); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal
    i['IOR'].default_value=ior; i['Transmission Weight'].default_value=trans; i['Alpha'].default_value=alpha
    if emit: i['Emission Color'].default_value=(*col,1); i['Emission Strength'].default_value=emit
    if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.1,.04,.02)
    if noise:
        t=n.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=noise; t.inputs['Detail'].default_value=6
        r=n.nodes.new('ShaderNodeMix'); r.data_type='RGBA'
        r.inputs[6].default_value=(*[c*.6 for c in col],1); r.inputs[7].default_value=(*[min(1,c*1.35) for c in col],1)
        n.links.new(t.outputs[0],r.inputs[0]); n.links.new(r.outputs[2],i['Base Color'])
        u=n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.25; n.links.new(t.outputs[0],u.inputs['Height']); n.links.new(u.outputs[0],i['Normal'])
    _m[name]=m; return m
def emis(m,v):
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Emission Strength'].default_value=v
def ecol(m,c):
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Base Color'].default_value=(*c,1)
def fin(m,p=None,smooth=True):
    o=bpy.context.object
    if m: o.data.materials.append(m)
    if smooth and o.type=='MESH':
        for f in o.data.polygons: f.use_smooth=True
    if p: o.parent=p
    return o
def emp(loc=(0,0,0),p=None,rot=(0,0,0)):
    o=bpy.data.objects.new('e',None); S.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; o.parent=p; return o
def box(loc,size,m,p=None,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=size
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        b=o.modifiers.new('b','BEVEL'); b.width=min(bev,min(size)*.45); b.segments=3
    return fin(m,p,False)
def cyl(loc,r,h,m,p=None,rot=(0,0,0),v=40,r2=None,bev=.0):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r,radius2=r if r2 is None else r2,depth=h,location=loc,rotation=rot)
    o=fin(m,p,False)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3; b.limit_method='ANGLE'
    for f in o.data.polygons: f.use_smooth=len(f.vertices)==4
    return o
_sm={}
def sph(loc,s,m,p=None,rot=(0,0,0),seg=32):
    """unit sphere mesh is built once per resolution and copied (bpy.ops takes 35 ms per sphere)"""
    me=None
    try: me=_sm[seg].copy()
    except(KeyError,ReferenceError):
        q=max(4,seg//2);V=[(0,0,1)]+[(sin(pi*a/q)*cos(2*pi*b/seg),sin(pi*a/q)*sin(2*pi*b/seg),cos(pi*a/q)) for a in range(1,q) for b in range(seg)]+[(0,0,-1)];n=len(V)-1
        F=[(0,1+b,1+(b+1)%seg) for b in range(seg)]+[(1+a*seg+b,1+(a+1)*seg+b,1+(a+1)*seg+(b+1)%seg,1+a*seg+(b+1)%seg) for a in range(q-2) for b in range(seg)]+[(n,1+(q-2)*seg+(b+1)%seg,1+(q-2)*seg+b) for b in range(seg)]
        o=bpy.data.meshes.new('sph%d'%seg);o.from_pydata(V,[],F);o.use_fake_user=True
        for f in o.polygons: f.use_smooth=True
        _sm[seg]=o;me=o.copy()
    me.use_fake_user=False
    if m: me.materials.append(m)
    o=bpy.data.objects.new('sph',me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(s,)*3 if not hasattr(s,'__len__') else s;o.parent=p;return o
def tor(loc,R,r,m,p=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=48,minor_segments=12); return fin(m,p)
def tube(pts,r,m,p=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=5; c.use_fill_caps=True
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for q,a in zip(s.points,pts): q.co=(*a,1)
    s.use_endpoint_u=True; s.order_u=min(4,len(pts)); s.resolution_u=8
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); c.materials.append(m); o.parent=p; return o
def cap(a,b,r,m,p=None):
    tube([a,b],r,m,p); sph(a,r,m,p,seg=20); return sph(b,r,m,p,seg=20)
def text(s,loc,size,m,p=None,rot=(pi/2,0,0),ext=.02):
    c=bpy.data.curves.new('x','FONT'); c.body=s; c.size=size; c.extrude=ext; c.bevel_depth=ext*.08; c.space_character=1.1; c.align_x='CENTER'; c.align_y='CENTER'
    c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf',check_existing=True)
    o=bpy.data.objects.new('x',c); S.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=p; return o
def lathe(prof,m,p=None,seg=32,smooth=True,sy=1,loc=(0,0,0)):
    v=[(r*cos(2*pi*i/seg),r*sy*sin(2*pi*i/seg),z) for r,z in prof for i in range(seg)]; n=len(prof)
    f=[(j*seg+i,j*seg+(i+1)%seg,(j+1)*seg+(i+1)%seg,(j+1)*seg+i) for j in range(n-1) for i in range(seg)]
    f+= [tuple(range(seg))[::-1],tuple((n-1)*seg+i for i in range(seg))]
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); me.update(); o=bpy.data.objects.new('l',me); S.collection.objects.link(o)
    me.materials.append(m); o.parent=p; o.location=loc
    for q in me.polygons: q.use_smooth=smooth
    if smooth: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=1
    return o
_dc=[(.7,.95,1),(.85,.97,1),(.6,.85,1)]
def dia(loc,s,p=None,rot=(0,0,0),glass=False):
    me=bpy.data.meshes.get('diaM')
    if not me:
        ms=[mat('dA',(.35,.8,1),.05,.6,.25),mat('dB',(.75,.96,1),.03,.4,.55),mat('dC',(.06,.38,.75),.05,.7,.15),mat('dD',(1,1,1),.05,.2,1.1),mat('dE',(.15,.6,.95),.05,.7,.2)]
        o=lathe([(.02,-.78),(.52,-.36),(1,0),(1,.06),(.82,.24),(.58,.36)],ms[0],seg=10,smooth=False); me=o.data; me.name='diaM'
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)==4]); bm.to_mesh(me); bm.free()
        for m in ms[1:]: me.materials.append(m)
        r=random.Random(7)
        for f in me.polygons: f.use_smooth=False; f.material_index=r.choice([0,0,1,2,2,3,4,4])
        bpy.data.objects.remove(o)
    o=bpy.data.objects.new('d',me); S.collection.objects.link(o); o.location=loc; o.scale=(s,)*3; o.rotation_euler=rot; o.parent=p; return o
def hold(c,side,off):
    bpy.context.view_layer.update(); return c.elb[side].matrix_world@Vector(off)
def pile(c,R,H,n,seed=1,s=(.05,.1),p=None):
    r=random.Random(seed)
    for i in range(n):
        a=r.random()*2*pi; q=r.random()**.6; z=H*(1-q)**1.1*(.9+.2*r.random())
        dia((c[0]+R*q*cos(a),c[1]+R*q*sin(a),c[2]+z+.03),r.uniform(*s),p,(r.uniform(-1,1),r.uniform(-1,1),r.random()*6))
def light(loc,tgt,e,size=1.,col=(1,1,1),kind='AREA',spot=.8):
    l=bpy.data.lights.new('l',kind); l.energy=e; l.color=col
    if kind=='AREA': l.size=size
    elif kind=='SPOT': l.spot_size=spot; l.spot_blend=.5; l.shadow_soft_size=size
    elif kind=='POINT': l.shadow_soft_size=size
    o=bpy.data.objects.new('l',l); S.collection.objects.link(o); o.location=loc; aim(o,tgt); return o
def aim(o,t):
    o.rotation_euler=(Vector(t)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
def cam(loc,tgt,lens=35,dof=None):
    if not S.camera:
        c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); S.collection.objects.link(o); S.camera=o
        c.sensor_fit='VERTICAL'; c.sensor_height=36
    o=S.camera; o.data.lens=lens; o.location=loc; aim(o,tgt)
    if dof: o.data.dof.use_dof=True; o.data.dof.focus_distance=(Vector(tgt)-Vector(loc)).length; o.data.dof.aperture_fstop=dof
def camh(loc,tgt,lens=35,t=0,amt=.012,dof=None,roll=0,focus=None):
    """handheld camera with optional depth of field"""
    n=lambda k:sin(t*1.7+k)*.6+sin(t*3.1+k*2.3)*.4
    loc=(loc[0]+amt*n(0),loc[1],loc[2]+amt*n(4)); tgt=(tgt[0]+amt*1.3*n(1),tgt[1],tgt[2]+amt*1.3*n(5)); cam(loc,tgt,lens)
    S.camera.rotation_euler.rotate_axis('Z',roll+.004*n(2)*(amt>0))
    d=S.camera.data.dof; d.use_dof=bool(dof)
    if dof: d.focus_distance=(Vector(focus or tgt)-Vector(loc)).length; d.aperture_fstop=dof
def dim(w,l):
    """turn a day-lit set into a low-key one"""
    for n in S.world.node_tree.nodes:
        if n.type=='BACKGROUND': n.inputs[1].default_value*=w
    for o in S.objects:
        if o.type=='LIGHT': o.data.energy*=l
def beam(loc,tgt,r2,col=(1,.85,.6),k=.5,r1=.03,p=None):
    """fake volumetric light cone"""
    d=Vector(tgt)-Vector(loc); L=d.length
    m=bpy.data.materials.new('beam'); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); N=n.nodes.new; K=n.links.new
    out=N('ShaderNodeOutputMaterial'); mx=N('ShaderNodeMixShader'); tr=N('ShaderNodeBsdfTransparent'); em=N('ShaderNodeEmission'); lw=N('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35
    em.inputs[0].default_value=(*col,1); em.inputs[1].default_value=1; tc=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'],sx.inputs[0])
    a=N('ShaderNodeMath'); a.operation='SUBTRACT'; a.inputs[0].default_value=1; K(lw.outputs['Facing'],a.inputs[1]); a2=N('ShaderNodeMath'); a2.operation='POWER'; a2.inputs[1].default_value=2.2; K(a.outputs[0],a2.inputs[0])
    z=N('ShaderNodeMath'); z.operation='MULTIPLY'; K(a2.outputs[0],z.inputs[0]); zz=N('ShaderNodeMath'); zz.operation='POWER'; zz.inputs[1].default_value=1.5; K(sx.outputs[2],zz.inputs[0]); K(zz.outputs[0],z.inputs[1])
    f=N('ShaderNodeMath'); f.operation='MULTIPLY'; f.inputs[1].default_value=k*.5; K(z.outputs[0],f.inputs[0]); K(f.outputs[0],mx.inputs[0]); K(tr.outputs[0],mx.inputs[1]); K(em.outputs[0],mx.inputs[2]); K(mx.outputs[0],out.inputs[0])
    v=[(r*cos(i*pi/24),r*sin(i*pi/24),zc) for r,zc in((r2,-L),(r1,0)) for i in range(48)]; me=bpy.data.meshes.new('b'); me.from_pydata(v,[],[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)])
    for q in me.polygons: q.use_smooth=True
    me.materials.append(m); o=bpy.data.objects.new('beam',me); S.collection.objects.link(o); o.location=loc; aim(o,tgt); o.parent=p; o.visible_shadow=False; o.visible_diffuse=False; o.visible_glossy=False
    o['k']=f.name; o['base']=k*.5; return o
def bset(o,x): o.data.materials[0].node_tree.nodes[o['k']].inputs[1].default_value=o['base']*x
def ease(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b)) if hasattr(a,'__len__') else a+(b-a)*x

def key(p,k=1):
    g=mat('gold',(1,.6,.15),.2,1); e=emp((0,0,0),p); e.scale=(k,)*3
    tor((0,0,0),.055,.016,g,e,(pi/2,0,0)); cap((0,0,-.06),(0,0,-.23),.014,g,e)
    for z,w in((-.17,.05),(-.215,.065)): box((w/2,0,z),(w,.02,.024),g,e,bev=.004)
    return e
class Char:
    def __init__(s,loc=(0,0,0),rz=0,kind='leo',mood='smirk',scale=1,suit=None,glovec=None):
        s.k=kind; s.root=emp(loc,None,(0,0,rz)); s.root.scale=(scale,)*3; s.loc=loc; s.ph=random.random()*6
        skin=mat('skin',(.86,.50,.34),.45)
        dark=kind in('thief','leoheist','king')
        suit=suit or {'leo':mat('suit',(.035,.06,.17),.75),'cop':mat('copb',(.02,.07,.28),.6),'jail':mat('jail',(1,.25,.02),.7)}.get(kind) or mat('blackc',(.022,.022,.03),.7)
        shoe=mat('shoe',(.03,.015,.01),.25); white=mat('white',(.9,.9,.9),.5); glove=mat('glove',(.08,.08,.09),.5)
        hand=glovec or (glove if dark else skin); B=s.body=emp(p=s.root)
        s.leg=[]; s.arm=[]; s.elb=[]
        for d in(-1,1):
            L=emp((.14*d,0,.56),s.root); s.leg.append(L); cap((0,0,-.03),(0,0,-.42),.105,suit,L); sph((0,-.06,-.50),(.105,.18,.075),shoe,L)
        lathe([(.12,.45),(.25,.5),(.29,.66),(.29,.85),(.27,1.02),(.2,1.16),(.1,1.22),(.07,1.26)],suit,B,sy=.82)
        if kind=='leo':
            cap((0,-.215,.84),(0,-.165,1.1),.062,white,B); cap((0,-.268,.80),(0,-.222,1.08),.022,mat('tie',(.6,.02,.03),.4),B)
            for d in(-1,1): cap((.075*d,-.215,.80),(.13*d,-.13,1.12),.032,mat('lapel',(.06,.10,.26),.6),B)
            for z in(.70,.6): sph((0,-.245,z),.018,mat('gold',(1,.6,.15),.2,1),B)
        if kind=='cop':
            tor((0,0,.62),.27,.03,shoe,B).scale=(1,.85,1); sph((.13,-.215,.98),(.045,.02,.05),mat('gold',(1,.6,.15),.2,1),B); box((0,-.245,.62),(.09,.03,.07),mat('gold',(1,.6,.15),.2,1),B)
        if dark:
            tor((0,0,.6),.28,.028,mat('belt',(.15,.09,.04),.5),B).scale=(1,.84,1)
        for d in(-1,1):
            A=emp((.285*d,0,1.07),B); s.arm.append(A); cap((0,0,0),(.03*d,0,-.25),.08,suit,A)
            E=emp((.03*d,0,-.25),A); s.elb.append(E); cap((0,0,0),(0,0,-.2),.072,suit,E)
            sph((0,0,-.29),(.075,.07,.09),hand,E); sph((-.055*d,-.045,-.27),(.028,.03,.05),hand,E)
        H=s.head=emp((0,0,1.22),B)
        cyl((0,0,.02),.1,.16,skin if not dark else suit,H)
        kn=mat('knit',(.018,.018,.024),.9)
        masked=kind in('thief','king')
        sph((0,0,.36),(.35,.32,.37),kn if masked else skin,H,seg=48)
        if not masked: sph((0,-.04,.22),(.265,.26,.2),skin,H)
        if masked: sph((0,-.10,.40),(.30,.255,.14),skin,H)
        else:
            for d in(-1,1): sph((.345*d,.02,.33),(.05,.075,.095),skin,H)
        sph((0,-.35,.29),(.055,.065,.05) if not masked else (.05,.03,.04),skin if not masked else kn,H)
        s.eye=[];s.brow=[];s.pup=[];s.lids=[];s.mo={};s.lid=0
        for d in(-1,1):
            e=emp((.125*d,-.262,.405),H); s.eye.append(e); sph((0,0,0),(.095,.075,.105),mat('eyew',(.95,.95,.95),.12),e)
            P=emp((0,0,0),e); s.pup.append(P)
            ld=lathe([(.108*cos(a*pi/20),.108*sin(a*pi/20)) for a in range(0,10)]+[(.004,.108)],skin,e,28,True,.80); ld.data.polygons[0].flip(); s.lids.append(ld)
            sph((-.012*d,-.056,0),(.055,.026,.059),mat('iris'+str(masked),(.16,.07,.02) if not masked else (.05,.2,.35),.15),P); sph((-.012*d,-.072,0),(.03,.014,.032),mat('pup',(.004,)*3,.05),P)
            sph((-.012*d+.014,-.084,.02),.010,mat('glint',(1,1,1),.2,emit=1.5),P)
            b=emp((.13*d,-.325,.545),H); s.brow.append(b); br=mat('hair',(.018,.01,.007),.5)
            cap((-.065*d,0,-.005),(.06*d,.03,.012),.02,br,b)
        if not masked:
            y=-.292; mm=mat('mouth',(.25,.04,.03),.5); dk=mat('mouthd',(.09,.01,.01),.6); M=s.mo
            M['smirk']=[tube([(-.075,y,.165),(-.02,y-.02,.145),(.05,y-.012,.16),(.105,y+.03,.205)],.013,mm,H)]
            M['sad']=[tube([(-.08,y,.13),(-.03,y-.02,.168),(.03,y-.02,.168),(.08,y,.13)],.013,mm,H)]
            M['flat']=[tube([(-.075,y,.155),(-.02,y-.02,.153),(.03,y-.02,.153),(.075,y,.155)],.013,mm,H)]
            M['open']=[sph((0,y+.008,.15),(.05,.022,.065),dk,H)]
            M['grin']=[tube([(-.12,y+.035,.215),(-.05,y-.02,.145),(.05,y-.02,.145),(.12,y+.035,.215)],.016,mm,H),tube([(-.095,y+.012,.205),(-.045,y-.016,.165),(.045,y-.016,.165),(.095,y+.012,.205)],.022,mat('teeth',(.95,.93,.88),.25),H)]
            s.mouth(mood or 'smirk')
        if kind in('leo','jail'):
            h=mat('hair',(.018,.01,.007),.5); sph((0,.055,.45),(.36,.315,.32),h,H,seg=40)
            for i in range(5): sph((-.2+.1*i,-.17,.66+.03*sin(i*.8)),(.095,.17,.07),h,H,rot=(.35,0,.25))
        if kind=='leoheist':
            sph((0,.02,.50),(.372,.345,.285),kn,H,seg=40); tor((0,.0,.535),.335,.045,kn,H).scale=(1.03,.97,1)
        if kind=='cop':
            c=mat('copb',(.02,.07,.28),.6); cyl((0,.02,.60),.34,.14,c,H,bev=.03); cyl((0,.02,.70),.42,.09,c,H,r2=.36,bev=.03); sph((0,-.31,.555),(.22,.16,.025),shoe,H); sph((0,-.35,.66),(.05,.025,.06),mat('gold',(1,.6,.15),.2,1),H)
        if kind in('king','kingjail'): s.key=key(emp((0,-.27,.93),B,(0,0,0)),.8)
        s.pose()
    def mouth(s,m):
        for k,v in s.mo.items():
            for o in v: o.hide_render=k!=m
    def pose(s,la=(0,.12),ra=(0,.12),le=.15,re=.15,head=(0,0,0),lean=0,brow=0,look=(0,0),lid=0,browz=0):
        """la/ra: (forward swing, out)  le/re: elbow bend. ra = arm at +x"""
        s.arm[0].rotation_euler=(-la[0],la[1],0); s.arm[1].rotation_euler=(-ra[0],-ra[1],0)
        s.elb[0].rotation_euler=(-le,0,0); s.elb[1].rotation_euler=(-re,0,0)
        s.head.rotation_euler=head; s.body.rotation_euler=(lean,0,0)
        s.lid=lid
        for b,d in zip(s.brow,(-1,1)): b.rotation_euler=(0,brow*d,0); b.location.z=.545+browz
        for q in s.pup: q.location=(look[0]*.03,0,look[1]*.03)
    def idle(s,t):
        s.body.location.z=.012*sin(t*3+s.ph); b=(t+s.ph)%2.7; L=1 if b<.11 else s.lid
        for e in s.eye: e.scale=(1,1,1)
        for l in s.lids: l.rotation_euler.x=-1.15+L*1.75
    def live(s,t):
        """breathing, weight shift and small head moves without a blink"""
        h=s.ph; s.ph=.2; s.idle(1.); s.ph=h; s.body.location.z=.014*sin(t*2.6+h); b=s.body.rotation_euler; b.y+=.022*sin(t*1.5+h); b.z+=.035*sin(t*1.1+h*2)
        r=s.head.rotation_euler; r.x+=.022*sin(t*1.9+h); r.y+=.028*sin(t*1.3+h*3); r.z+=.05*sin(t*.9+h*1.7)
    def talk(s,t,rest='flat',alt='open'): s.mouth(alt if sin(t*15.5+s.ph)+.5*sin(t*9.3)>-.15 else rest)
    def walk(s,t,f=1.6,amp=.55,**k):
        a=sin(t*2*pi*f+s.ph); s.leg[0].rotation_euler.x=a*amp; s.leg[1].rotation_euler.x=-a*amp
        q=dict(la=(-a*amp,.15),ra=(a*amp,.15),le=.6,re=.6); q.update(k); s.pose(**q); w=t*2*pi*f+s.ph; k_=min(1,amp/.45); s.body.rotation_euler.z+=.13*a*k_; s.body.rotation_euler.y+=.045*cos(w)*k_; s.head.rotation_euler.z-=.09*a*k_; s.head.rotation_euler.x+=.035*cos(2*w+.6)*k_; s.root.location.z=s.loc[2]+.04*abs(cos(t*2*pi*f+s.ph)); s.idle(t)
    def wide(s,k=1.15):
        for e in s.eye: e.scale=(k,1,k)
