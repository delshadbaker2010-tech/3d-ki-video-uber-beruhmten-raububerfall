"""cartoon Mona Lisa variants + small landscape paintings -> tex/*.png   (python3 ../../run: PYTHONPATH=../..)"""
import sys,os;sys.path.insert(0,os.path.abspath('../..'))
from lib import *;import lib;from people import *
import numpy as np,cv2
def land(seed,w=512,h=512,pal=0):
    r=np.random.default_rng(seed);P=[((150,190,205),(60,95,140),(35,70,60),(25,45,30)),((90,150,235),(70,60,140),(50,40,60),(20,25,30)),((170,160,120),(150,130,70),(70,90,45),(25,40,25))][pal]
    y=np.linspace(0,1,h)[:,None,None];im=np.array(P[0])*(1-y)+np.array([120,170,215])*y;im=np.repeat(im,w,1);x=np.arange(w)
    for i in range(1,5):
        l=h*(.28+.15*i)+sum(r.uniform(8,34)/(j+1)*np.sin(x/w*6.28*r.uniform(.5,2.2)*(j+1)+r.uniform(0,6)) for j in range(4));c=np.array(P[min(3,i)])*(1.25-.12*i)
        m=np.arange(h)[:,None]>l[None];im[m]=c
    im+=cv2.GaussianBlur(r.standard_normal((h,w,1)),(0,0),3)[...,None]*60;return np.clip(im,0,255).astype(np.uint8)
if __name__=='__main__':
    os.makedirs('tex',exist_ok=True)
    for i in range(6): cv2.imwrite('tex/land%d.png'%i,land(i+3,512,384 if i%2 else 640,i%3))
    # misty background with winding road for the portrait
    bg=land(21,768,1080,2);bg=cv2.GaussianBlur(bg,(0,0),5);road=lambda x0,a,y0,y1:np.array([[x0+a*np.sin(k/9.),y0+(y1-y0)*k/60] for k in range(61)],np.int32);cv2.polylines(bg,[road(150,70,1080,560)],0,(80,125,160),24,cv2.LINE_AA);cv2.polylines(bg,[road(650,55,900,540)],0,(150,150,115),26,cv2.LINE_AA);cv2.imwrite('tex/bg.png',cv2.GaussianBlur(bg,(0,0),4))
    reset();S=lib.S;S.render.resolution_x=640;S.render.resolution_y=900;S.cycles.samples=40;S.render.image_settings.file_format='PNG';S.view_settings.view_transform='Standard';S.view_settings.exposure=0;S.view_settings.look='None'
    world((.5,.42,.28),.35);m=mat('bgp');n=m.node_tree;t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(os.path.abspath('tex/bg.png'));b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.45
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,2.2,1.35),rotation=(pi/2,0,0));o=fin(m);o.scale=(3.0,4.2,1)
    c=person('mona',(0,0,0),.22);light((-1.6,-2.6,3.0),(0,0,1.4),120,.7,(1,.86,.62));light((2,-1.5,2),(0,0,1.3),28,.8,(1,.8,.5))
    skin=mat('skin');sph((-.05,-.44,.66),(.17,.08,.075),skin,c.body,rot=(0,.15,0));sph((.10,-.49,.71),(.16,.07,.07),skin,c.body,rot=(0,-.2,0))
    for d in(-1,1): cap((.34*d,-.12,.82),(.12*d,-.42,.68),.095,mat('mdress'),c.body)
    cam((0,-3.7,1.42),(0,0,1.33),82)
    for a in c.arm:
        for o in a.children_recursive: o.hide_render=True
    for k,q in dict(n=dict(look=(.0,0),lid=.27),l=dict(look=(-1,0),lid=.2),r=dict(look=(1,0),lid=.2),d=dict(look=(0,-.9),lid=.3),w=dict(look=(0,0),lid=.2),o=dict(look=(0,.1),lid=0)).items():
        c.pose(la=(.0,.06),ra=(.0,.06),**q);c.ph=.2;c.idle(1);c.mouth('grin' if k=='w' else('open' if k=='o' else 'smirk'))
        if k=='w': c.lids[1].rotation_euler.x=.62
        S.render.filepath=os.path.abspath('tex/mona_%s.png'%k);bpy.ops.render.render(write_still=True)
        f='tex/mona_%s.png'%k;a=cv2.imread(f).astype(np.float32)/255;y=a.mean(2,keepdims=True);a=(y+(a-y)*.85)*np.array([.62,.90,1.04]);H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W];v=1-.45*np.clip(np.hypot((xx-W/2)/W*1.5,(yy-H*.42)/H*1.4)-.35,0,1);a*=v[...,None]
        a+=cv2.GaussianBlur(np.random.default_rng(1).standard_normal((H,W)),(0,0),1.2)[...,None]*.035;cv2.imwrite(f,np.clip(a*255,0,255).astype(np.uint8))
