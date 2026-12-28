"""python3 avatar.py out.png size spp: profile picture, an own mascot (no real person)"""
import sys,os;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import hero as H,shots_mv as Q,artists,bpy
from shots_mv import *
from hero import *
out,n,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
Q.A.clear();Q.A.update(artists.AR['samra']);H.TH.clear();H.TH.update(H.TH0);H.TH.update(artists.PURPLE);Q.BT=.6;H.setup(n,n,spp)
world((.030,.006,.10),1.,(.16,.012,.20))
h=Hero((0,0,0),0,1,(1,.24,.005),(.95,.90,.80),(.46,.21,.10),hat='other',pend='BABO',cool=.3)
g=h.shades();c=crown(h.h,(0,.0,.79));c.rotation_euler=(-.10,.12,.3);c.scale=(1.06,1.06,.95)
HA=mat('curl',(.030,.014,.008),.55);R_=random.Random(5);sph((0,.05,.50),(.40,.37,.36),HA,h.h,seg=48)
for i in range(120):
    a=R_.uniform(0,2*pi);e=R_.uniform(.05,1.45);x,y,z=.40*cos(e)*cos(a),.05+.37*cos(e)*sin(a),.47+.38*sin(e)
    if y<-.12 and z<.66: continue
    sph((x,y,z),R_.uniform(.065,.095),HA,h.h,seg=16)
tor((0,1.6,1.60),1.00,.05,mat('ring',(1,.42,.03),.4,emit=3.2),None,(pi/2,0,0));tor((0,1.7,1.60),1.20,.022,mat('ring2',(.05,.55,1),.4,emit=4),None,(pi/2,0,0))
rig(215,420,60);light((0,-3,3.6),(0,0,1.9),110,1.6,(1,.70,.30));light((-1.6,-2.2,2.4),(0,0,1.45),60,1.2,(1,.92,.82));light((1.8,.6,2.2),(0,0,1.5),220,.8,(.2,.6,1));light((-1.8,.6,2.2),(0,0,1.5),220,.8,(1,.15,.5))
h.pose(la=(.21,-.30,.30),ra=(-.21,-.36,.24),lh='fist',rh='fist',lp=(-1,-.7,-.45),rp=(1,-.7,-.45),rest='flat',brow=.12,browz=.02,head=(.02,.07,-.10));h.alive(.3,None,.0);h.lips(.42,1.45)
C(((-.12,-3.6,1.44),(-.02,0,1.56)),((-.12,-3.6,1.44),(-.02,0,1.56)),0,69,69,0,None,amt=0)
bpy.context.scene.render.filepath=out;bpy.context.scene.render.image_settings.file_format='PNG';bpy.ops.render.render(write_still=True)

import cv2,numpy as np                                    # glow, contrast, colour, vignette
a=cv2.imread(out).astype(np.float32)/255;k=n/1024;l=a.max(2,keepdims=True);b=a*np.clip((l-.6)/.4,0,1);b=.35*cv2.GaussianBlur(b,(0,0),12*k)+.45*cv2.GaussianBlur(b,(0,0),45*k);a=1-(1-a)*(1-np.clip(b,0,1)*.7)
a=a*a*(3-2*a)*.55+a*.45;y=(a@np.array([.114,.587,.299],np.float32))[...,None];a=y+(a-y)*1.38;v=np.mgrid[0:n,0:n]/n-.5;a*=(1-.7*np.clip(np.hypot(*v)-.33,0,1))[...,None]
cv2.imwrite(out,(np.clip(a,0,1)*255).astype(np.uint8))
