"""python3 branding.py pfp|banner  -> branding/*.png"""
import sys;from lib import *;import lib
k=sys.argv[1];reset();S=lib.S;S.cycles.samples=32;S.render.image_settings.file_format='PNG'
world((.03,.05,.14),.7)
if k=='pfp':
    S.render.resolution_x=S.render.resolution_y=1080
    box((0,3,2),(14,.1,9),mat('b',(.02,.07,.24),.8)); light((0,1.2,2.2),(0,3,1.7),70,.6,(.2,.55,1))
    c=Char((0,0,0),0,'king'); c.pose(lid=.16,brow=-.25,look=(.0,0),head=(.02,0,-.05)); c.ph=.2; c.idle(1)
    K=key(emp((.36,-.62,1.60),None,(0,.35,.25)),1.9)
    light((-1.6,-2.8,2.6),(0,0,1.55),190,.4,(1,.80,.55)); light((1.8,1.0,2.5),(0,0,1.6),260,.4,(.2,.5,1)); light((-1.8,1.0,2.4),(0,0,1.6),200,.4,(.3,.5,1)); light((1.2,-2.2,1.6),(.3,-.6,1.4),60,.4,(1,.8,.5))
    camh((0,-3.1,1.62),(.07,0,1.52),52,0,0)
    S.camera.data.sensor_fit='HORIZONTAL'; S.camera.data.sensor_width=36; S.camera.data.lens=92
else:
    S.render.resolution_x=2560;S.render.resolution_y=1440
    from shots import boxes
    box((0,0,-.05),(40,40,.1),mat('wf',(.03,.03,.045),.14)); boxes(3.2,20,11,w=.72,h=.48)
    c=Char((-1.62,.2,0),.12,'king'); c.pose(lid=.25,brow=-.25,head=(.02,0,.0)); c.ph=.2; c.idle(1); K=key(emp((1.72,-.1,1.62),None,(0,.3,.35)),3.0); pile((1.7,.5,0),.8,.6,90,3,(.07,.15)); pile((-2.6,.6,0),.6,.4,50,5,(.07,.13))
    box((0,.32,1.38),(2.42,.1,1.16),mat('gold',(1,.6,.15),.2,1),bev=.04); box((0,.27,1.38),(2.36,.1,1.10),mat('pl',(.006,.008,.016),.5),bev=.03)
    text('KEYHOLE',(.0,.1,1.70),.44,mat('gg',(1,.42,.02),.35,emit=.35)); text('CRIMES',(.0,.1,1.30),.44,mat('ww',(.92,.95,1),.3,emit=.5)); text('TRUE CRIME. IN 3D.',(0,.1,.99),.13,mat('cy',(.08,.6,1),.3,emit=1.3),ext=.006)
    light((-3.4,-3.5,3.4),(-1.4,.2,1.4),330,.5,(1,.78,.5)); light((3.2,-2.8,3),(1.7,0,1.3),240,.5,(1,.8,.5)); light((0,2.4,4.4),(0,3.2,1.4),420,1,(.2,.45,1)); light((-3,2,2.8),(-1.6,.2,1.5),200,.5,(.2,.5,1)); beam((-1.62,.9,4.6),(-1.62,.5,0),1.1,(.4,.6,1),.45); beam((1.72,.9,4.6),(1.72,.5,0),1.0,(1,.8,.5),.35)
    for o in S.objects:
        if o.type=='LIGHT': o.data.energy*=.55
    cam((0,-7.4,1.45),(0,0,1.42),40); S.camera.data.sensor_fit='HORIZONTAL'; S.camera.data.sensor_width=36
S.render.filepath=lib.bpy.path.abspath('')+__import__('os').path.abspath('branding/'+{'pfp':'profile','banner':'youtube_banner'}[k]+'.png');bpy.ops.render.render(write_still=True)
