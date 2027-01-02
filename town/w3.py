"""world 3: the cinema look. Real surfaces (stone, rust, cloth, mud), cartoon eyes, hair made of locks, fog, depth of field, warm and cold light.
Same interface as w2, so poses, faces and streets keep working."""
import w2
from w2 import *
import lib
Vm=lambda *a:Vector(a)
# ------------------------------------------------------------------ surfaces
FOG=[None]                                                                   # (colour, density) of the air, set by the scene
def rich(m,kind='wall',dirt=.35,dc=(.10,.065,.035)):
    """gives a flat material a real surface: grime, small bumps, uneven shine, fog"""
    if not m.use_nodes or m.get('rich'): return m
    m['rich']=1;t=m.node_tree;N=t.nodes.new;K=t.links.new;b=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
    if b is None: return m
    i=b.inputs;em=i['Emission Strength'].default_value;c=tuple(i['Base Color'].default_value)[:3];ro=i['Roughness'].default_value
    def mx(f,a,b_,op='MIX'):
        n=N('ShaderNodeMix');n.data_type='RGBA';n.blend_type=op
        for k,v in((0,f),(6,a),(7,b_)):
            if hasattr(v,'node'): K(v,n.inputs[k])
            else: n.inputs[k].default_value=v if k==0 else (*v[:3],1)
        return n.outputs[2]
    def rg(v,a,b_,x,y,s=False):
        n=N('ShaderNodeMapRange');K(v,n.inputs[0]);[setattr(n.inputs[j+1],'default_value',q) for j,q in enumerate((a,b_,x,y))]
        if s: n.interpolation_type='SMOOTHSTEP'
        return n.outputs[0]
    def noise(v,sc,de=5,rgh=.62):
        n=N('ShaderNodeTexNoise');K(v,n.inputs['Vector']);n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=min(de,3);n.inputs['Roughness'].default_value=rgh;return n.outputs
    if em<.05 and not i['Alpha'].default_value<.9 and not i['Base Color'].links:
        g=N('ShaderNodeTexCoord').outputs['Object'];S_=dict(wall=(1.1,.9,.030),stone=(.9,1.,.05),cloth=(4.2,.55,.010),skin=(5.,.10,.0),wood=(2.6,.9,.02),metal=(1.7,.9,.012),road=(.55,1.,.03),hair=(6,.4,0),gold=(2.2,.55,.010),clean=(1.5,.20,.006))[kind]
        if kind=='wood': q=N('ShaderNodeMapping');K(g,q.inputs[0]);q.inputs[3].default_value=(.35,6,3.);v=q.outputs[0]
        else: v=g
        n=noise(v,S_[0]);a=S_[1];col=mx(rg(n[0],.30,.72,0,1),tuple(q*(1-.55*a) for q in c),tuple(min(1,q*(1+.28*a)) for q in c));h=n[0]
        if kind in('wall','stone'):                                          # bricks or big stones
            s=N('ShaderNodeSeparateXYZ');K(g,s.inputs[0]);ad=N('ShaderNodeMath');K(s.outputs[0],ad.inputs[0]);K(s.outputs[1],ad.inputs[1]);cb=N('ShaderNodeCombineXYZ');K(ad.outputs[0],cb.inputs[0]);K(s.outputs[2],cb.inputs[1]);br=N('ShaderNodeTexBrick');K(cb.outputs[0],br.inputs['Vector']);W=(.46,.17,.016) if kind=='wall' else (1.5,.72,.035)
            br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=W[0];br.inputs['Row Height'].default_value=W[1];br.inputs['Mortar Size'].default_value=W[2];br.inputs['Mortar Smooth'].default_value=.4;br.inputs['Color1'].default_value=(1,1,1,1);br.inputs['Color2'].default_value=(.62,.62,.62,1);br.inputs['Mortar'].default_value=(.30,.30,.30,1);col=mx(.85,col,br.outputs['Color'],'MULTIPLY');z=N('ShaderNodeMath');z.operation='MULTIPLY_ADD';K(br.outputs['Fac'],z.inputs[0]);z.inputs[1].default_value=-.9;K(n[0],z.inputs[2]);h=z.outputs[0]
        if kind=='road':                                                     # cobbles with puddles
            vo=N('ShaderNodeTexVoronoi');vo.feature='DISTANCE_TO_EDGE';K(g,vo.inputs['Vector']);vo.inputs['Scale'].default_value=2.6;e=rg(vo.outputs['Distance'],.0,.10,0,1,True);col=mx(e,tuple(.35*q for q in c),col);pu=rg(n[0],.52,.58,0,1,True);iv=N('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;K(pu,iv.inputs[1]);z=N('ShaderNodeMath');z.operation='MULTIPLY';K(e,z.inputs[0]);K(iv.outputs[0],z.inputs[1]);h=z.outputs[0];col=mx(pu,col,(.030,.036,.055));K(rg(pu,0,1,.62,.06),i['Roughness'])
        elif kind not in('skin','hair'): K(rg(n[0],.3,.7,min(1,ro+.18),max(.08,ro-.16)),i['Roughness'])
        if dirt and kind not in('skin','hair'):
            s=N('ShaderNodeSeparateColor');K(n[1],s.inputs[0]);col=mx(rg(s.outputs[1],.63-.13*dirt,.72-.10*dirt,0,min(1,.35+dirt),True),col,dc)
        K(col,i['Base Color'])
        if S_[2]: bu=N('ShaderNodeBump');bu.inputs['Strength'].default_value=.75;bu.inputs['Distance'].default_value=S_[2];K(h,bu.inputs['Height']);K(bu.outputs[0],i['Normal'])
        if kind=='hair': i['Specular IOR Level'].default_value=.8
    if FOG[0]: fog(m)
    return m
def fog(m):
    if m.get('fog') or not FOG[0]: return
    m['fog']=1;t=m.node_tree;N=t.nodes.new;K=t.links.new;o=next((n for n in t.nodes if n.type=='OUTPUT_MATERIAL'),None)
    if not o or not o.inputs[0].links: return
    c,d=FOG[0];s=o.inputs[0].links[0].from_socket;cd=N('ShaderNodeCameraData');a=N('ShaderNodeMath');a.operation='MULTIPLY';K(cd.outputs['View Distance'],a.inputs[0]);a.inputs[1].default_value=-d;x=N('ShaderNodeMath');x.operation='EXPONENT';K(a.outputs[0],x.inputs[0]);lp=N('ShaderNodeLightPath');y=N('ShaderNodeMath');y.operation='SUBTRACT';y.inputs[0].default_value=1;K(x.outputs[0],y.inputs[1]);z=N('ShaderNodeMath');z.operation='MULTIPLY';K(y.outputs[0],z.inputs[0]);K(lp.outputs['Is Camera Ray'],z.inputs[1])
    e=N('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);q=N('ShaderNodeMixShader');K(z.outputs[0],q.inputs[0]);K(s,q.inputs[1]);K(e.outputs[0],q.inputs[2]);K(q.outputs[0],o.inputs[0])
def kind_of(n):
    n=n.split('.')[0]
    for k,w in(('road',('asp',)),('stone',('pv','kb','stw','stf')),('wall',('fc','hw0','hw1')),('wood',('hf','hdc','sbd','bem','cei','hdd','mt','wd','trm','rf','hfd')),('metal',('lp','roof','rust','rim')),('gold',('gold',)),('cloth',('rug','cur','aw','sofa','clo'))):
        if n.startswith(w): return k
    return 'clean'
def finish(dirt=.5):
    """call once at the end of building a scene: every remaining material gets a surface and fog"""
    for m in list(bpy.data.materials):
        if m.users and m.use_nodes:
            if not m.get('rich'): n=m.name;rich(m,kind_of(n),0 if n.startswith(('hen','dky','eggm','skyp','skyw','pvt','vil','clol','clou','pool','gr3','hdg','plm','rfv','wdp','oj','flw')) else .08 if n.startswith('gold') else dirt)
            fog(m)
# ------------------------------------------------------------------ people
def disc(rx,rz,m,p,loc,n=28,half=0):
    V=[(rx*cos(2*pi*i/n),0,rz*sin(2*pi*i/n)) for i in range(n)];me=bpy.data.meshes.new('d');me.from_pydata(V,[],[tuple(range(n))]);return w2._obj(me,m,p,loc,(0,0,0))
class P3(P2):
    IRIS=(.10,.045,.02);DIRT=.35;HAIRY=1.
    def __init__(s,*a,iris=None,dirt=None,**k):
        s.iris=iris or s.IRIS;s.ir=[];s.dirt=s.DIRT if dirt is None else dirt;P2.__init__(s,*a,**k)
        for (part,n),m in s.mats.items():
            if n in('ink','wh','mo','to','te','ey','iris','teeth','fr','ck','gl'): continue
            rich(m,'skin' if n in('k','h') else 'hair' if n in('hr','br','bd') else 'cloth',s.dirt)
        for n in('k','h'):
            for (q,w),m in s.mats.items():
                if w==n: i=bs(m);i['Subsurface Weight'].default_value=0;i['Roughness'].default_value=.42
    def face_(s,skin,hair,brow,beard,glasses,cheeks):
        P2.face_(s,skin,hair,brow,beard,glasses,cheeks);f=s.f;K=s.M('head','ink');W=s.M('head','ey',(.93,.93,.92),.25);I=s.M('head','iris',s.iris,.2);H=lambda o:s.A('head',o)
        for i,d in enumerate((-1,1)):
            e=s.eye[i]
            for o in list(e.children): s.obj['head'].remove(o);bpy.data.objects.remove(o)
            H(disc(.086,.080,K,e,(0,-.004,.0)));H(disc(.078,.072,W,e,(0,-.007,-.004)));g=emp((0,0,0),e);s.ir.append(g)
            H(disc(.047,.054,K,g,(0,-.010,0)));H(disc(.040,.047,I,g,(0,-.0125,-.003)));H(disc(.029,.036,K,g,(0,-.015,.002)));H(disc(.0165,.019,W,g,(.017,-.018,.022)));H(disc(.008,.009,W,g,(-.017,-.018,-.022)))
            la=emp((0,0,0),e);s.lash=getattr(s,'lash',[])[:i]+[la];H(disc(.10,.030,s.M('head','k'),la,(0,-.0195,.106)));lo=la.children[-1:] ;s.lids=getattr(s,'lids',[])[:i]+[lo]
            H(tube([(-.088,-.012,.030),(-.060,-.016,.070),(0,-.018,.084),(.060,-.016,.070),(.090,-.012,.026)],.0105,K,la))
            s.brow[i].location.z=.165
        t=s.M('head','teeth',(.95,.95,.92),.4);H(box((0,-.012,.030),(.085,.008,.024),t,s.mo,.004))
    def look(s,x,z=0):
        for g in s.ir: g.location=(max(-.030,min(.030,.026*x)),0,max(-.018,min(.018,.016*z)))
    def face(s,mood='happy',talk=0,lid=1,eyes=None,big=1):
        P2.face(s,mood,talk,lid,eyes,big);e=eyes or('happy' if mood=='joy' else 'open');op=e=='open' and lid>.25
        for i,g in enumerate(s.ir): [s.show(o,op) for o in g.children];sad={'sad':.34,'cry':.40,'shock':.20,'angry':-.30}.get(mood,0);s.lash[i].rotation_euler=(0,sad*(-1,1)[i],0);s.lash[i].location=(0,0,-.012*(sad>0));[s.show(o,op) for o in s.lash[i].children];[s.show(o,op and sad!=0) for o in s.lids[i]];s.brow[i].location=(s.brow[i].location.x,-.030,s.brow[i].location.z+(.004 if sad>0 else .022))
    def hair_(s,cut,c):
        """locks that fall from the crown over the head"""
        St=dict(mess=(.455,.30,.12,.07,.09),bob=(.44,-.02,-.10,.03,.02),pony=(.45,.22,.10,.02,.02),side=(.60,.28,.16,.03,.02),short=(.50,.40,.24,.03,.03),grandma=(.50,.30,.18,.08,.0),long=(.43,-.16,-.26,.03,.03),spike=(.55,.40,.24,.16,.12),mop=(.41,.26,.10,.06,.04),bun=(.47,.22,.12,.03,.02),henny=(.43,.24,-.20,.03,.03))
        if cut not in St: return P2.hair_(s,cut,c)
        h=s.h;m=s.M('head','hr',c,.40);m2=s.M('head','hr',c);H=lambda o:s.A('head',o);r=random.Random(5);fr,sd,bk,vol,fl=St[cut]
        cv=bpy.data.curves.new('hair','CURVE');cv.dimensions='3D';cv.bevel_depth=1.;cv.bevel_resolution=2;cv.use_fill_caps=True;cv.materials.append(m)
        def lock(P,R):
            q=cv.splines.new('NURBS');q.points.add(len(P)-1)
            for a,p,ra in zip(q.points,P,R): a.co=(*p,1);a.radius=ra
            q.use_endpoint_u=True;q.order_u=4;q.resolution_u=3
        sq=lambda a,p=.55:(abs(cos(a))**p*(1 if cos(a)>=0 else -1),abs(sin(a))**p*(1 if sin(a)>=0 else -1))
        for ly,(n,out,dz) in enumerate(((34,.0,0),(34,.030,.04),(24,.045,.13))):
            for i in range(n):
                a=2*pi*(i+.5*(ly%2)+r.uniform(-.3,.3))/n;cx,cy=sq(a);front=max(0,-sin(a))**1.6 if sin(a)<0 else 0;back_=max(0,sin(a));ze=(sd*(1-front)+fr*front)*(1-back_)+bk*back_+dz*(1 if ly<2 else 1)+r.uniform(-.025,.025)
                if cut in('side',) and front>.5: ze=.56
                ex,ey=.315+out,.300+out;P=[];R=[];tw=r.uniform(-.10,.10)
                zk=max(.40,ze+.05);top=.62+vol+.02*ly
                for k in range(7):
                    u=k/6;th=min(1,u/.5)*pi/2;ra=sin(th)**.75;z=zk+(top-zk)*max(0,cos(th))**.7
                    if u>.5: z=zk+(ze-zk)*(u-.5)/.5
                    off=fl*max(0,u-.6)/.4*(1 if ly else .4)+(.02*(1-u) if u>.5 else 0);x=(ex*ra+off)*cx+tw*u*(-sin(a))+.012*sin(4*u+i);y=.03+(ey*ra+off)*cy+tw*u*cos(a);P.append((x,y,z));R.append((.050,.060,.062,.058,.046,.030,.006)[k]*(1.06 if cut=='mess' else 1))
                lock(P,R)
        if cut in('mess','spike'):                                            # tufts that stand up
            for i in range(14): a=2.4*i;q=.22*((i+.5)/14)**.5;x,y=q*cos(a),.04+q*sin(a);b=.10+vol+.06*r.random();lock([(x,y,.58),(x*1.3,y*1.2-.02,.66+vol),(x*1.9+.05,y*1.5-.04,.70+b),(x*2.3+.10,y*1.7-.04,.68+b)],[.075,.065,.04,.008])
        if cut in('bun','grandma'):
            for i in range(12): a=2*pi*i/12;lock([(.16*cos(a),.14+.16*sin(a),.66),(.18*cos(a+.7),.14+.18*sin(a+.7),.78),(.10*cos(a+1.5),.14+.10*sin(a+1.5),.88),(.01,.14,.90)],[.06,.065,.05,.03])
        if cut=='pony':
            for i in range(9): a=2*pi*i/9;x,y=.06*cos(a),.06*sin(a);lock([(x*.4,.30,.56),(x*1.3,.50+y,.60),(x*1.8,.60+y,.38),(x*1.6,.58+y,.12),(x*.6,.50+y,-.06-.05*(i%3))],[.05,.07,.075,.055,.01])
            H(tor((0,.36,.57),.075,.03,s.M('head','bd2',(.95,.20,.35)),h,(1.2,0,0)))
        o=bpy.data.objects.new('hair',cv);lib.S.collection.objects.link(o);o.parent=h;H(o);H(box((0,.045,.50),(.60,.53,.20),m2,h,.09))
def hero(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.,**dict(dict(skin=(.93,.64,.45),top=(.86,.84,.78),stripe=(.07,.18,.46),coat=(.90,.50,.03),pants=(.09,.16,.33),shoes=(.62,.07,.05),hair=(.20,.065,.022),cut='mess',freckles=True,iris=(.05,.17,.06)),**k))
def mama(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.03,**dict(dict(skin=(.93,.66,.48),top=(.62,.13,.20),pants=(.13,.13,.22),shoes=(.30,.18,.10),hair=(.42,.10,.03),cut='bun',girl=True,iris=(.05,.17,.06)),**k))
def luna(loc=(0,0,0),rz=0,**k): return P3(loc,rz,.99,**dict(dict(skin=(.93,.66,.48),top=(.16,.40,.62),skirt=(.12,.28,.46),pants=(.93,.66,.48),shoes=(.80,.78,.74),hair=(.42,.10,.03),cut='long',girl=True,freckles=True,emblem='star',iris=(.05,.17,.06)),**k))
def finn(loc=(0,0,0),rz=0,**k): return P3(loc,rz,1.02,**dict(dict(skin=(.86,.56,.40),top=(.42,.36,.27),coat=(.16,.15,.13),pants=(.12,.11,.10),shoes=(.05,.04,.03),hair=(.80,.80,.82),cut='side',beard=(.84,.84,.86),iris=(.16,.30,.45),dirt=.6),**k))
def gregg(loc=(0,0,0),rz=0,**k): return P3(loc,rz,.98,**dict(dict(skin=(.96,.72,.55),top=(.10,.46,.22),sleeve=(.80,.78,.72),pants=(.17,.17,.20),shoes=(.80,.78,.74),hair=(.86,.56,.12),cut='short',emblem='G',iris=(.06,.24,.55)),**k))
def one_(i,loc=(0,0,0),rz=0,**k): return P3(loc,rz,(1.,1.,1.05,.97,.94,.96,1.02,1.04)[i%8],**dict(TW[i%8],**k))
def worker(i,loc=(0,0,0),rz=0,**k):
    """people of the dark town: the same faces in old brown and grey clothes"""
    q=dict(TW[i%8]);q.pop('hat',None);C_=((.30,.20,.12),(.22,.25,.26),(.36,.26,.14),(.18,.20,.28),(.32,.14,.10),(.26,.28,.18))
    q.update(top=C_[i%6],pants=C_[(i+3)%6],shoes=(.07,.05,.04),dirt=.75);[q.__setitem__(n,C_[(i+1)%6]) for n in('coat','skirt') if n in q]
    if 'tie' in q: q.pop('tie')
    q.update(k);return P3(loc,rz,(1.,1.,1.05,.97,.94,.96,1.02,1.04)[i%8],**q)
# ------------------------------------------------------------------ camera with a real lens
def S3(a,b,l0,l1=None,focus=None,f=1.1,sh=.010):
    """camera move from a to b (each: place, target). focus: a point or a function; f: blur (small = soft background)"""
    l1=l1 or l0
    def c(k,T):
        k=min(1,max(0,k));p,q=(mix(a[i],b[i],k) for i in(0,1));w=lambda i:sin(T*1.7+i)*.6+sin(T*3.1+i*2.3)*.4;p=(p[0]+sh*w(0),p[1],p[2]+sh*w(4));lib.cam(p,q,lerp(l0,l1,k));o=lib.S.camera;d=o.data.dof;d.use_dof=f>0
        if f>0: g=focus() if callable(focus) else focus or q;d.focus_distance=max(.2,(Vector(g)-Vector(p)).length);d.aperture_fstop=f;d.aperture_blades=0
    return c
def at(p): return lambda:tuple(p.r.location+Vector((0,-.25,1.45*p.r.scale.x)))
def air(col,d): FOG[0]=(col,d) if d else None
def world(col,k=1.,cam=None):
    w=bpy.data.worlds.new('w3');lib.S.world=w;w.use_nodes=True;t=w.node_tree;t.nodes.clear();N=t.nodes.new;K=t.links.new;a=N('ShaderNodeBackground');a.inputs[0].default_value=(*col,1);a.inputs[1].default_value=k;b=N('ShaderNodeBackground');b.inputs[0].default_value=(*(cam or col),1);l=N('ShaderNodeLightPath');m=N('ShaderNodeMixShader');K(l.outputs['Is Camera Ray'],m.inputs[0]);K(a.outputs[0],m.inputs[1]);K(b.outputs[0],m.inputs[2]);o=N('ShaderNodeOutputWorld');K(m.outputs[0],o.inputs[0])
def ray(a,b,r0,r1,col=(1,.60,.20),k=.10,seg=28):
    """a visible beam of light from a to b that fades out along the way"""
    m=bpy.data.materials.new('ray');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;K=t.links.new;g=N('ShaderNodeTexCoord');s=N('ShaderNodeSeparateXYZ');K(g.outputs['Generated'],s.inputs[0]);lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;f=N('ShaderNodeMath');f.operation='SUBTRACT';f.inputs[0].default_value=1;K(lw.outputs['Facing'],f.inputs[1]);p=N('ShaderNodeMath');p.operation='POWER';K(f.outputs[0],p.inputs[0]);p.inputs[1].default_value=1.8;q=N('ShaderNodeMath');q.operation='MULTIPLY';K(p.outputs[0],q.inputs[0]);K(s.outputs[2],q.inputs[1]);v=N('ShaderNodeMath');v.operation='MULTIPLY';K(q.outputs[0],v.inputs[0]);v.inputs[1].default_value=k*3
    e=N('ShaderNodeEmission');e.inputs[0].default_value=(*col,1);e.inputs[1].default_value=1.3;d=N('ShaderNodeBsdfTransparent');x=N('ShaderNodeMixShader');K(v.outputs[0],x.inputs[0]);K(d.outputs[0],x.inputs[1]);K(e.outputs[0],x.inputs[2]);o=N('ShaderNodeOutputMaterial');K(x.outputs[0],o.inputs[0]);a,b=Vector(a),Vector(b);c=cyl((a+b)/2,r1,(b-a).length,m,None,(a-b).to_track_quat('Z','Y').to_euler(),seg,r0);m['rich']=m['fog']=1;c.visible_shadow=False;c.visible_diffuse=False;c.visible_glossy=False;return c
class Motes:
    """dust that floats in the light"""
    def __init__(s,loc,size,n=60,col=(1,.66,.22),r=.0075,e=1.5):
        m=mat('mote%.2f%.1f'%(col[2],e),col,.5,emit=e);q=random.Random(4);s.P=[(sph((0,0,0),r*q.uniform(.5,1.5),m,None,seg=6),[loc[i]+size[i]*q.uniform(-.5,.5) for i in range(3)],q.uniform(0,6),q.uniform(.5,1.4)) for _ in range(n)]
    def __call__(s,T):
        for o,p,a,v in s.P: o.location=(p[0]+.12*sin(T*.5*v+a),p[1]+.10*sin(T*.4*v+2*a),p[2]+.10*sin(T*.35*v+a*3)+.05*sin(T*v))
