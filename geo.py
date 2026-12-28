"""globe and maps from Natural Earth data (public domain, geo.json): earth_globe(), region()"""
import json,os,math
from PIL import Image,ImageDraw
from sets import *
_d=os.path.dirname(os.path.abspath(__file__));GEO=json.load(open(_d+'/geo.json'))
for _k in('world','europe'):                      # Crimea as recognised by the UN: part of Ukraine
    GEO[_k]=[('Ukraine' if n=='Russia' and max(p[0] for p in r)<37.2 and max(p[1] for p in r)<46.6 else n,r) for n,r in GEO[_k]]
SEA=(12,58,120);LAND=(66,124,44);SAND=(188,160,96);ICE=(226,234,238);EDGE=(238,232,206);HOT=(214,22,14)
def _tex(name,W,b,hot=(),states=False):
    """paints lon0,lon1,lat0,lat1 as a flat map; big render, small file"""
    x0,x1,y0,y1=b;k=W/(x1-x0);H=int((y1-y0)*k);im=Image.new('RGB',(W,H),SEA);d=ImageDraw.Draw(im);P=lambda r:[((x-x0)*k,(y1-y)*k) for x,y in r];src=GEO['world'] if x1-x0>100 else GEO['europe'];lw=max(2,int(k*(.28 if x1-x0>100 else .07)))
    def col(n,r):
        if isinstance(hot,dict):
            if n in hot: return hot[n]
            if '*' in hot: return hot['*']
        elif n in hot: return HOT
        la=sum(p[1] for p in r)/len(r)
        if n in('Antarctica','Greenland'): return ICE
        if 12<la<34 and n not in('India','Bangladesh','Myanmar','Vietnam','Laos','Thailand','Taiwan','Cuba','Haiti','Dominican Republic') or n=='Australia': return SAND
        h=sum(map(ord,n))%5;return tuple(int(c*(.86+.07*h)) for c in LAND)
    for n,r in src: d.polygon(P(r),fill=col(n,r))
    for n,r in src: q=P(r);d.line(q+[q[0]],fill=EDGE,width=lw,joint='curve')
    if states:
        for n,r in GEO['states']: q=P(r);d.polygon(q,fill=(255,196,40) if n=='Berlin' else HOT);
        for n,r in GEO['states']: q=P(r);d.line(q+[q[0]],fill=(250,170,140),width=max(2,lw//2),joint='curve')
        for n,r in src:
            if n in hot: q=P(r);d.line(q+[q[0]],fill=(255,255,255),width=lw+2,joint='curve')
    f='/tmp/keyhole_%s_%d.png'%(name,os.getpid());im.save(f);return f
def _tmat(name,f,em):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');t=n.nodes.new('ShaderNodeTexImage');im=bpy.data.images.load(f);im.pack();t.image=im;t.extension='EXTEND';os.remove(f);n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;b.inputs['Roughness'].default_value=.55;return m
def ll(lon,lat,lon0,r=1.): a,f=math.radians(lon-lon0),math.radians(lat);return (r*cos(f)*sin(a),-r*cos(f)*cos(a),r*sin(f))
def _patch(b,nx,ny,lon0,r,m,p):
    x0,x1,y0,y1=b;V=[ll(x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,lon0,r) for j in range(ny+1) for i in range(nx+1)];F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new('gp');me.from_pydata(V,[],F);me.materials.append(m);u=me.uv_layers.new()
    for l in me.loops: v=l.vertex_index;u.data[l.index].uv=((v%(nx+1))/nx,(v//(nx+1))/ny)
    for f in me.polygons: f.use_smooth=True
    o=bpy.data.objects.new('gp',me);lib.S.collection.objects.link(o);o.parent=p;return o
def earth_globe(lon0,lat0,hot=('Germany',),states=True,em=.12):
    """unit globe with (lon0,lat0) facing -y; pivot e: rotation z spins it, children at ll(lon,lat,lon0)"""
    e=emp();t=emp((0,0,0),e,(math.radians(lat0),0,0));_patch((-180,180,-90,90),160,80,lon0,1.,_tmat('gw',_tex('w',4096,(-180,180,-90,90),hot),em),t);_patch((-12,42,34,66),60,40,lon0,1.0012,_tmat('ge',_tex('e',4096,(-12,42,34,66),hot),em),t)
    if states: _patch((2,19,45.5,56.5),30,24,lon0,1.0020,_tmat('gd_',_tex('d',3000,(2,19,45.5,56.5),hot,True),em),t)
    c=mat('gcl',(1,1,1),1,alpha=.80);r=random.Random(5);C=emp((0,0,0),t)
    for i in range(26):
        a,b=r.uniform(-180,180),r.uniform(-60,70)
        if abs(a-lon0)<28 and abs(b-lat0)<20: continue
        for j in range(3): o=sph(ll(a+j*6,b+1.5*sin(j*2),lon0,1.045),(.075,.075,.018),c,C,seg=12);o.rotation_euler=Vector(o.location).to_track_quat('Z','Y').to_euler()
    at=mat('atm',(.25,.55,1),1,emit=.8,alpha=.10);sph((0,.0,0),1.035,at,e,seg=64);return e,t,C
def region(name,k,lon0,lat0,m,h=.10,p=None):
    """true-to-scale outline of a German state, k units per km, centred on lon0,lat0, top at z=0"""
    c=bpy.data.curves.new('rg','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=h/2;c.bevel_depth=.008
    for n,r in GEO['states']:
        if n!=name: continue
        s=c.splines.new('POLY');s.points.add(len(r)-1);s.use_cyclic_u=True
        for q,(x,y) in zip(s.points,r): q.co=((x-lon0)*111.32*cos(math.radians(lat0))*k,(y-lat0)*110.6*k,0,1)
    c.materials.append(m);o=bpy.data.objects.new('rg',c);lib.S.collection.objects.link(o);o.location=(0,0,-h/2-.008);o.parent=p;return o

def world_map(name,hot,em=.35,w=3.6,W=3000,b=(-180,180,-58,82),p=None):
    """flat political map standing upright in the xz plane, facing -y, centred on 0; pos(lon,lat) gives points on it"""
    m=_tmat('wm'+name,_tex(name,W,b,hot),em);h=w*(b[3]-b[2])/(b[1]-b[0]);me=bpy.data.meshes.new('wm');me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);me.materials.append(m);u=me.uv_layers.new()
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    o=bpy.data.objects.new('wm',me);lib.S.collection.objects.link(o);o.parent=p
    return o,lambda lo,la,y=-.02:((lo-b[0])/(b[1]-b[0])*w-w/2,y,(la-b[2])/(b[3]-b[2])*h-h/2)
