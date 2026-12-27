"""sets and helpers shared by the episodes"""
import os,math,numpy as np
from lib import *
import lib
from people import *
from shots import G,STEEL,DST
W_=lambda c,s=1,c2=None:world(c,s,c2)
WARM=(1,.70,.40);COOL=(.2,.43,1);MOON=(.50,.66,1)
def flick(t,s=0): return .75+.25*sin(t*37+s)*sin(t*23+s*2)
def floor(c=(.03,.03,.045),r=.16): box((0,0,-.05),(40,40,.1),mat('wf',c,r))
def hid(e,v):
    for o in [e]+list(e.children_recursive): o.hide_render=v
def rim(k=130,t=(0,0,1.6),x=1.7): light((x,1.6,2.6),t,k,.5,COOL)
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

class Sea:
    """real moving waves; .h(x,y,t) is the height for things that float"""
    def __init__(s,cx=0,cy=8,w=30,d=36,n=110,amp=.10,col=(.012,.045,.085),rough=.10):
        s.amp=amp;X,Y=np.meshgrid(np.linspace(cx-w/2,cx+w/2,n),np.linspace(cy-d/2,cy+d/2,n));s.X,s.Y=X.ravel(),Y.ravel()
        me=bpy.data.meshes.new('sea');me.from_pydata([(x,y,0) for x,y in zip(s.X,s.Y)],[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)])
        for q in me.polygons: q.use_smooth=True
        m=mat('sea',col,rough,0);q=m.node_tree;b=next(x for x in q.nodes if x.type=='BSDF_PRINCIPLED');t=s.nz=q.nodes.new('ShaderNodeTexNoise');t.noise_dimensions='4D';t.inputs['Scale'].default_value=3.2;t.inputs['Detail'].default_value=3
        g=q.nodes.new('ShaderNodeNewGeometry');q.links.new(g.outputs['Position'],t.inputs['Vector']);u=q.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.55;u.inputs['Distance'].default_value=.12;q.links.new(t.outputs[0],u.inputs['Height']);q.links.new(u.outputs[0],b.inputs['Normal'])
        me.materials.append(m);s.me=me;s.o=bpy.data.objects.new('sea',me);lib.S.collection.objects.link(s.o);s.set(0)
    def h(s,x,y,t): return s.amp*(np.sin(x*.9+t*1.7)+.8*np.sin(y*1.3-t*2.1+x*.4)+.45*np.sin(x*2.3-y*1.1+t*2.9)+.25*np.sin(y*3.1+x*1.7-t*3.7))
    def set(s,t):
        z=s.h(s.X,s.Y,t);s.me.vertices.foreach_set('co',np.stack([s.X,s.Y,z],1).ravel().astype(np.float32));s.me.update();s.nz.inputs['W'].default_value=t*.5
