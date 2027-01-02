"""3D board-game map: the countries of an episode are raised slabs with their flag on top, everything else is one borderless land mass.
Figures, pawns, tanks and subs stand on it; the camera flies from country to country. Outlines: Natural Earth 1:50m (public domain, geo50.json)."""
import os,json,math
from PIL import Image,ImageDraw
_D=os.path.dirname(os.path.abspath(__file__));_G=None
def data():
    global _G
    if _G is None: _G=json.load(open(os.path.join(_D,'../geo50.json')))
    return _G
def bind(ns): own=set(globals());globals().update({k:v for k,v in ns.items() if not k.startswith('__') and k not in own})
def _flag(k,W=900,H=600,c=(.5,.5),r=.3):
    """flag as a picture; c,r: centre and radius of a disc in shares of width and height"""
    im=Image.new('RGB',(W,H),(240,240,240));d=ImageDraw.Draw(im);S_=dict(hu=('h',((205,42,62),(240,240,240),(67,111,77))),ie=('v',((22,155,98),(242,242,242),(255,136,62))),ng=('v',((0,125,65),(240,240,240),(0,125,65))),gh=('h',((205,16,38),(252,209,22),(0,107,63))),nl=('h',((190,20,32),(240,240,240),(20,60,150))),be=('v',((18,18,20),(255,205,20),(225,20,40))),de=('h',((18,18,20),(205,8,14),(255,190,0))),ru=('h',((240,240,240),(0,50,160),(205,30,24))),fr=('v',((0,36,125),(240,240,240),(225,20,40))),it=('v',((0,135,65),(240,240,240),(205,30,40))))
    if k in S_:
        o,C=S_[k]
        for i,q in enumerate(C): d.rectangle((0,H*i//3,W,H*(i+1)//3) if o=='h' else (W*i//3,0,W*(i+1)//3,H),fill=q)
        if k=='gh': q=.155*H;d.polygon([(W/2+q*(1 if j%2==0 else .40)*math.sin(j*math.pi/5),H/2-q*(1 if j%2==0 else .40)*math.cos(j*math.pi/5)) for j in range(10)],fill=(12,12,14))
    elif k=='br':
        d.rectangle((0,0,W,H),fill=(0,146,60));m=.09*min(W,H);d.polygon([(m,H/2),(W/2,m),(W-m,H/2),(W/2,H-m)],fill=(255,215,0));q=.20*min(W,H);d.ellipse((W/2-q,H/2-q,W/2+q,H/2+q),fill=(0,35,115));d.arc((W/2-1.35*q,H/2-.25*q,W/2+1.35*q,H/2+2.2*q),232,308,fill=(240,240,240),width=int(q*.17))
    elif k in('ar','uy'):
        n=3 if k=='ar' else 9;B=(108,172,228) if k=='ar' else (0,56,168)
        for i in range(n): d.rectangle((0,H*i/n,W,H*(i+1)/n),fill=(240,240,240) if (i%2)==(1 if k=='ar' else 0) else B)
        if k=='uy': d.rectangle((0,0,W*.45,H*5/9),fill=(240,240,240))
        x,y,q=(c[0]*W,H/2,.075*H if H>W else .13*H) if k=='ar' else (W*.22,H*.27,H*.13);[d.line((x,y,x+1.75*q*math.cos(i*math.pi/8),y+1.75*q*math.sin(i*math.pi/8)),fill=(250,180,20),width=max(3,int(q*.16))) for i in range(16)];d.ellipse((x-q,y-q,x+q,y+q),fill=(250,180,20))
    elif k=='ph':     # blue on top (peace); the white triangle reaches the Visayas
        d.rectangle((0,0,W,H),fill=(206,17,38));d.rectangle((0,0,W,H*.55),fill=(0,56,168));d.polygon([(0,H*.16),(W*.80,H*.55),(0,H*.94)],fill=(242,242,242));x,y,q=.545*W,.575*H,.030*H;[d.line((x,y,x+2.0*q*math.cos(i*math.pi/4),y+2.0*q*math.sin(i*math.pi/4)),fill=(252,209,22),width=max(3,int(q*.35))) for i in range(8)];d.ellipse((x-q,y-q,x+q,y+q),fill=(252,209,22))
    elif k=='ro': [d.rectangle((W*i/3,0,W*(i+1)/3,H),fill=q) for i,q in enumerate(((0,43,127),(252,209,22),(206,17,38)))]
    elif k=='es': d.rectangle((0,0,W,H),fill=(198,11,30));d.rectangle((0,H/4,W,H*3/4),fill=(255,196,0));q=.085*H;x=W*.34;y=H*.5;d.rounded_rectangle((x-q,y-q*.9,x+q,y+q*1.3),q*.5,fill=(170,20,30));d.rectangle((x-q*.8,y-q*1.5,x+q*.8,y-q),fill=(200,140,10))
    elif k=='pl': d.rectangle((0,H/2,W,H),fill=(214,20,55))
    elif k=='cz': d.rectangle((0,H/2,W,H),fill=(215,20,26));d.polygon([(0,0),(W*.42,H/2),(0,H)],fill=(17,69,126))
    elif k=='us':
        for i in range(13): d.rectangle((0,H*i/13,W,H*(i+1)/13),fill=(190,20,45) if i%2==0 else (240,240,240))
        d.rectangle((0,0,W*.42,H*7/13),fill=(20,40,110));q=.019*W
        for j in range(5):
            for i in range(6 if j%2==0 else 5): x=W*.42*(i+.5+.5*(j%2))/6;y=H*7/13*(j+.5)/5;d.polygon([(x+q*(1 if n%2==0 else .42)*math.sin(n*math.pi/5),y-q*(1 if n%2==0 else .42)*math.cos(n*math.pi/5)) for n in range(10)],fill=(245,245,245))
    elif k=='se': d.rectangle((0,0,W,H),fill=(0,82,160));q=.045*H;d.rectangle((.36*W-q,0,.36*W+q,H),fill=(255,198,0));d.rectangle((0,.52*H-q,W,.52*H+q),fill=(255,198,0))
    elif k=='no':
        d.rectangle((0,0,W,H),fill=(190,12,38));x,y=.155*W,.745*H     # the cross sits over the wide southern part
        for q,c in((.040*H,(240,240,240)),(.020*H,(0,30,92))): d.rectangle((x-q,0,x+q,H),fill=c);d.rectangle((0,y-q,W,y+q),fill=c)
    elif k=='mx': [d.rectangle((W*i/3,0,W*(i+1)/3,H),fill=q) for i,q in enumerate(((0,104,71),(240,240,240),(206,17,38)))];q=.10*H;d.ellipse((W/2-q,H*.45-q,W/2+q,H*.45+q),fill=(130,80,35));d.arc((W/2-1.3*q,H*.45-1.2*q,W/2+1.3*q,H*.45+1.5*q),20,160,fill=(0,104,71),width=int(q*.3))
    elif k=='id': d.rectangle((0,0,W,H),fill=(238,238,238));d.rectangle((0,0,W,H*.52),fill=(206,17,38))
    elif k=='au':
        d.rectangle((0,0,W,H),fill=(0,20,110));x0,y0,x1,y1=.06*W,.16*H,.50*W,.50*H;w_=.055*H     # Union Jack moved a little so it sits on the land
        for q,c in((w_,(240,240,240)),(w_*.45,(200,16,46))): d.line((x0,y0,x1,y1),fill=c,width=int(q));d.line((x0,y1,x1,y0),fill=c,width=int(q))
        xm,ym=(x0+x1)/2,(y0+y1)/2
        for q,c in((w_*.95,(240,240,240)),(w_*.55,(200,16,46))): d.rectangle((xm-q,y0,xm+q,y1),fill=c);d.rectangle((x0,ym-q,x1,ym+q),fill=c)
        for x,y,r in((.30,.64,.062),(.72,.34,.036),(.64,.52,.036),(.80,.50,.036),(.72,.70,.036),(.76,.58,.022)): d.polygon([(x*W+r*H*1.3*(1 if n%2==0 else .5)*math.sin(n*math.pi/7),y*H-r*H*1.3*(1 if n%2==0 else .5)*math.cos(n*math.pi/7)) for n in range(14)],fill=(240,240,240))
    elif k=='nz':     # Union Jack on the North Island's top, red stars with a white edge on the land below
        d.rectangle((0,0,W,H),fill=(0,24,110));x0,y0,x1,y1=.44*W,.03*H,1.0*W,.34*H;w_=.05*H
        for q,c in((w_,(240,240,240)),(w_*.45,(200,16,46))): d.line((x0,y0,x1,y1),fill=c,width=int(q));d.line((x0,y1,x1,y0),fill=c,width=int(q))
        xm,ym=(x0+x1)/2,(y0+y1)/2
        for q,c in((w_*.95,(240,240,240)),(w_*.55,(200,16,46))): d.rectangle((xm-q,y0,xm+q,y1),fill=c);d.rectangle((x0,ym-q,x1,ym+q),fill=c)
        for x,y,r in((.78,.42,.050),(.50,.66,.055),(.36,.76,.055),(.20,.87,.055)):
            for z,c in((1.5,(240,240,240)),(1.,(215,16,40))): d.polygon([(x*W+r*H*z*(1 if n%2==0 else .45)*math.sin(n*math.pi/5),y*H-r*H*z*(1 if n%2==0 else .45)*math.cos(n*math.pi/5)) for n in range(10)],fill=c)
    elif k=='gr':
        for i in range(9): d.rectangle((0,H*i/9,W,H*(i+1)/9),fill=(13,94,175) if i%2==0 else (240,240,240))
        x1,y1=.44*W,H*5/9;d.rectangle((0,0,x1,y1),fill=(13,94,175));q=H/18;d.rectangle((x1/2-q,0,x1/2+q,y1),fill=(240,240,240));d.rectangle((0,y1/2-q,x1,y1/2+q),fill=(240,240,240))
    elif k in('my','sg'):
        def cr(x,y,q,f,bg,o=.34): d.ellipse((x-q,y-q,x+q,y+q),fill=f);e=q*.84;d.ellipse((x-e+o*q,y-e,x+e+o*q,y+e),fill=bg)
        def st(x,y,q,f,n=5,i_=.42): d.polygon([(x+q*(1 if i%2==0 else i_)*math.sin(i*math.pi/n),y-q*(1 if i%2==0 else i_)*math.cos(i*math.pi/n)) for i in range(2*n)],fill=f)
        if k=='sg': d.rectangle((0,0,W,H/2),fill=(220,20,40));q=.17*H;cr(W*.25,H*.25,q,(245,245,245),(220,20,40),.42);[st(W*.25+q*.72+q*.50*math.sin(a*math.tau/5),H*.25-q*.50*math.cos(a*math.tau/5),q*.20,(245,245,245)) for a in range(5)]
        else:     # the blue corner sits on the peninsula
            for i in range(14): d.rectangle((0,H*i/14,W,H*(i+1)/14),fill=(204,0,1) if i%2==0 else (240,240,240))
            d.rectangle((0,0,W*.30,H*8/14),fill=(1,0,102));q=.155*H;x,y=W*.095,H*.37;cr(x,y,q,(255,204,0),(1,0,102),.40);st(x+q*1.15,y,q*.72,(255,204,0),14,.5)
    elif k=='eg':
        d.rectangle((0,0,W,H),fill=(240,240,240));d.rectangle((0,0,W,H*.34),fill=(206,17,38));d.rectangle((0,H*.67,W,H),fill=(12,12,14));x,y,q=.42*W,.505*H,.135*H;g=(200,150,20)     # simplified golden eagle
        d.polygon([(x-q*.95,y-q*.85),(x-q*.30,y-q*.45),(x-q*.25,y-q),(x+q*.25,y-q),(x+q*.30,y-q*.45),(x+q*.95,y-q*.85),(x+q*.80,y+q*.45),(x+q*.35,y+q*.55),(x+q*.45,y+q),(x-q*.45,y+q),(x-q*.35,y+q*.55),(x-q*.80,y+q*.45)],fill=g)
    elif k=='pt':
        d.rectangle((0,0,W,H),fill=(205,10,25));d.rectangle((0,0,W*.42,H),fill=(0,98,45));x,y,q=.44*W,.50*H,.17*min(W,H)*1.25;d.ellipse((x-q,y-q,x+q,y+q),outline=(255,205,20),width=int(q*.28));a_=q*.52;d.polygon([(x-a_,y-a_*1.05),(x+a_,y-a_*1.05),(x+a_,y+a_*.3),(x,y+a_*1.25),(x-a_,y+a_*.3)],fill=(205,10,25));a_*=.66;d.polygon([(x-a_,y-a_),(x+a_,y-a_),(x+a_,y+a_*.3),(x,y+a_*1.2),(x-a_,y+a_*.3)],fill=(240,240,240));[d.ellipse((x+u*a_*.5-a_*.17,y+v*a_*.5-a_*.17-a_*.05,x+u*a_*.5+a_*.17,y+v*a_*.5+a_*.17-a_*.05),fill=(0,40,140)) for u,v in((0,-1),(0,0),(0,1),(-1,0),(1,0))]
    elif k=='ch': d.rectangle((0,0,W,H),fill=(205,10,20));x,y,q=.50*W,.52*H,.30*H;a_=q*.32;d.rectangle((x-q,y-a_,x+q,y+a_),fill=(245,245,245));d.rectangle((x-a_,y-q,x+a_,y+q),fill=(245,245,245))
    elif k=='at': d.rectangle((0,0,W,H),fill=(205,10,28));d.rectangle((0,H*.36,W,H*.66),fill=(242,242,242))
    elif k=='in':
        [d.rectangle((0,H*i/3,W,H*(i+1)/3),fill=q) for i,q in enumerate(((255,120,20),(244,244,244),(10,120,20)))];x,y,q=c[0]*W,.5*H,.125*H;d.ellipse((x-q,y-q,x+q,y+q),outline=(0,0,128),width=int(.02*H));[d.line((x,y,x+q*math.cos(a*math.pi/12),y+q*math.sin(a*math.pi/12)),fill=(0,0,128),width=max(1,int(.005*H))) for a in range(24)]
    elif k=='cl':
        d.rectangle((0,0,W,H/2),fill=(244,244,244));d.rectangle((0,H*.5,W,H),fill=(205,20,25));d.rectangle((0,0,W*.84,H*.27),fill=(0,50,150));x,y,q=.665*W,.135*H,.055*H;d.polygon([(x+(q if i%2==0 else q*.4)*math.sin(i*math.pi/5),y-(q if i%2==0 else q*.4)*math.cos(i*math.pi/5)*1.) for i in range(10)],fill=(255,255,255))
    elif k=='pe': d.rectangle((0,0,W,H),fill=(205,15,30));d.rectangle((W*.34,0,W*.66,H),fill=(244,244,244))
    elif k=='gb':
        w_,r_=(240,240,240),(200,16,46);d.rectangle((0,0,W,H),fill=(1,33,105));q=.085*W
        for A,B in(((0,0),(W,H)),((0,H),(W,0))): d.line((A,B),fill=w_,width=int(q));d.line((A,B),fill=r_,width=int(q*.36))
        for z,c in((.088*W,w_),(.052*W,r_)): d.rectangle((W/2-z,0,W/2+z,H),fill=c);d.rectangle((0,H/2-z,W,H/2+z),fill=c)
    elif k=='dk': d.rectangle((0,0,W,H),fill=(200,16,46));q=.055*H;d.rectangle((.40*W-q,0,.40*W+q,H),fill=(245,245,245));d.rectangle((0,.50*H-q,W,.50*H+q),fill=(245,245,245))
    elif k=='is': d.rectangle((0,0,W,H),fill=(2,60,150));x,y=.36*W,.52*H;[(d.rectangle((x-q,0,x+q,H),fill=c_),d.rectangle((0,y-q,W,y+q),fill=c_)) for q,c_ in((.085*H,(242,242,242)),(.042*H,(215,20,45)))]
    elif k=='fi': d.rectangle((0,0,W,H),fill=(244,244,244));q=.055*H;d.rectangle((.42*W-q,0,.42*W+q,H),fill=(0,47,150));d.rectangle((0,.50*H-q,W,.50*H+q),fill=(0,47,150))
    elif k=='vn':
        d.rectangle((0,0,W,H),fill=(214,18,24));x,y,q=.43*W,.115*H,.15*W;d.polygon([(x+(q if i%2==0 else q*.4)*math.sin(i*math.pi/5),y-(q if i%2==0 else q*.4)*math.cos(i*math.pi/5)) for i in range(10)],fill=(255,215,0))
    elif k=='th': [d.rectangle((0,H*a/6,W,H*b/6),fill=q) for a,b,q in((0,1,(190,18,38)),(1,2,(244,244,244)),(2,4,(38,34,92)),(4,5,(244,244,244)),(5,6,(190,18,38)))]
    elif k=='kr':
        d.rectangle((0,0,W,H),fill=(242,242,242));x,y,q=.5*W,.5*H,.25*min(W,H);b=(205,20,45);u_=(0,50,130);d.pieslice((x-q,y-q,x+q,y+q),180-33+66,360-33+66,fill=b);d.pieslice((x-q,y-q,x+q,y+q),0-33+66,180-33+66,fill=u_);a_=math.radians(33);h=q/2
        for s_,c in((-1,b),(1,u_)): X,Y=x+s_*h*math.cos(a_),y+s_*h*math.sin(a_);d.ellipse((X-h,Y-h,X+h,Y+h),fill=c)
        for sx,sy in((-1,-1),(1,-1),(-1,1),(1,1)):
            X,Y=x+sx*q*1.25,y+sy*q*1.35;t_=math.atan2(sy,sx);nx,ny=math.cos(t_),math.sin(t_)
            for i in(-1,0,1): cx,cy=X+nx*i*q*.17,Y+ny*i*q*.17;d.line((cx-ny*q*.28,cy+nx*q*.28,cx+ny*q*.28,cy-nx*q*.28),fill=(15,15,18),width=max(2,int(q*.10)))
    elif k=='tr': d.rectangle((0,0,W,H),fill=(215,8,22));q=.30*H;x,y=.40*W,.5*H;d.ellipse((x-q,y-q,x+q,y+q),fill=(240,240,240));x+=.29*q;r_=.80*q;d.ellipse((x-r_,y-r_,x+r_,y+r_),fill=(215,8,22));x+=1.02*q;d.polygon([(x-q*.44*(1 if n%2==0 else .40)*math.cos(n*math.pi/5),y+q*.44*(1 if n%2==0 else .40)*math.sin(n*math.pi/5)) for n in range(10)],fill=(240,240,240))
    elif k=='ca':
        d.rectangle((0,0,W,H),fill=(240,240,240));d.rectangle((0,0,W*.27,H),fill=(213,0,0));d.rectangle((W*.73,0,W,H),fill=(213,0,0));q=.19*min(W,H);x,y=W/2,H*.5
        L=[(0,-1.),(.18,-.66),(.42,-.78),(.32,-.22),(.62,-.52),(.68,-.36),(1.,-.42),(.88,-.10),(1.,0),(.52,.36),(.58,.56),(.06,.48),(.06,1.)];L=L+[(-a_,b_) for a_,b_ in L[::-1]];d.polygon([(x+a_*q,y+b_*q) for a_,b_ in L],fill=(213,0,0))
    elif k=='jp': x,y=c[0]*W,(1-c[1])*H;q=r*H;d.ellipse((x-q,y-q,x+q,y+q),fill=(200,0,32))
    else: raise KeyError(k)
    f='/tmp/keyhole_flag_%s_%d.png'%(k,os.getpid());im.save(f);return f
def _fmat(k,box_,em=.10,**a):
    x0,x1,y0,y1=box_;m=bpy.data.materials.new('fm'+k);m.use_nodes=True;n=m.node_tree;b=next(q for q in n.nodes if q.type=='BSDF_PRINCIPLED');c=n.nodes.new('ShaderNodeTexCoord');g=n.nodes.new('ShaderNodeMapping');t=n.nodes.new('ShaderNodeTexImage')
    a.setdefault('H',int(900*(y1-y0)/(x1-x0)));f=_flag(k,**a);im=bpy.data.images.load(f);im.pack();os.remove(f);t.image=im;t.extension='EXTEND';g.inputs['Scale'].default_value=(1/(x1-x0),1/(y1-y0),1);g.inputs['Location'].default_value=(-x0/(x1-x0),-y0/(y1-y0),0)
    n.links.new(c.outputs['Object'],g.inputs[0]);n.links.new(g.outputs[0],t.inputs[0]);n.links.new(t.outputs[0],b.inputs['Base Color']);n.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em;b.inputs['Roughness'].default_value=.55;return m
def _poly(R,z0,z1,m,p=None,line=None,lw=.022):
    """filled outline from z0 to z1; line: glowing edge on top"""
    e=emp((0,0,0),p)
    for fill in(True,False):
        if not fill and line is None: break
        c=bpy.data.curves.new('gm','CURVE');c.dimensions='2D' if fill else '3D'
        if fill: c.fill_mode='BOTH';c.extrude=(z1-z0)/2
        else: c.bevel_depth=lw;c.bevel_resolution=1
        for r in R:
            s=c.splines.new('POLY');s.points.add(len(r)-1);s.use_cyclic_u=True
            for q,(x,y) in zip(s.points,r): q.co=(x,y,0,1)
        c.materials.append(m if fill else line);o=bpy.data.objects.new('gm',c);lib.S.collection.objects.link(o);o.parent=e;o.location=(0,0,(z0+z1)/2 if fill else z1)
    return e
SAND_=('Algeria','Libya','Egypt','Tunisia','Morocco','Western Sahara','Mauritania','Mali','Niger','Chad','Sudan','Saudi Arabia','Yemen','Oman','United Arab Emirates','Qatar','Kuwait','Iraq','Iran','Jordan','Syria','Turkmenistan','Uzbekistan','Kazakhstan','Mongolia','Afghanistan','Pakistan','Israel','Australia')
class Map:
    """b: lon0,lon1,lat0,lat1 to build; hot: {country: (flag code, options)}; u: units per degree of latitude"""
    def __init__(s,b,hot,u=.40,lat=45.,top=.16,skip=()):
        s.u=u;s.kx=u*math.cos(math.radians(lat));s.top=top;s.c={};G_=data();s.hot=hot;W_((.035,.06,.12),.8,(.09,.15,.26));sm=mat('gsea',(.018,.085,.17),.42,noise=3);cx,cy,_=s.P((b[0]+b[1])/2,(b[2]+b[3])/2);box((cx,cy,-.10),((b[1]-b[0])*s.kx+60,(b[3]-b[2])*u+60,.1),sm,None,bev=0)
        L=(mat('glnd',(.15,.23,.085),.95,noise=4),mat('gsnd',(.40,.30,.15),.95,noise=4));wl=mat('gwl',(1,1,1),.5,emit=1.6)
        for n,R in G_.items():
            if n in hot or n in skip: continue
            q=[r for r in R if max(p[0] for p in r)>b[0] and min(p[0] for p in r)<b[1] and max(p[1] for p in r)>b[2] and min(p[1] for p in r)<b[3]]
            if q: s.c[n]=_poly([s._r(r) for r in q],-.06,.05,L[n in SAND_])
        for n,(k,o) in hot.items():
            R=[r for r in G_[n] if max(p[0] for p in r)>b[0] and min(p[0] for p in r)<b[1] and max(p[1] for p in r)>b[2]];M=R[:o.get('main',1)];X=[p[0] for r in M for p in r];Y=[p[1] for r in M for p in r];x0,x1,y0,y1=min(X)*s.kx,max(X)*s.kx,min(Y)*u,max(Y)*u;a={}
            if 'disc' in o: lo,la,rd=o['disc'];a=dict(c=((lo*s.kx-x0)/(x1-x0),(la*u-y0)/(y1-y0)),r=rd*u/(y1-y0))
            s.c[n]=_poly([s._r(r) for r in R],-.06,top,_fmat(k,(x0,x1,y0,y1),**a),None,wl)
    def _r(s,r): return [(x*s.kx,y*s.u) for x,y in r]
    def P(s,lo,la,z=0.): return Vector((lo*s.kx,la*s.u,z))
    def inside(s,n,lo,la):
        for r in data()[n]:
            c=False;j=len(r)-1
            for i in range(len(r)):
                (x1,y1),(x2,y2)=r[i],r[j]
                if (y1>la)!=(y2>la) and lo<(x2-x1)*(la-y1)/(y2-y1)+x1: c=not c
                j=i
            if c: return True
        return False
    def grid(s,n,d,avoid=(),ra=.4,m=.10):
        """points on a country, d units apart, sorted from front to back; avoid: figures"""
        X=[p for r in data()[n] for p in r];x0,x1=min(p[0] for p in X),max(p[0] for p in X);y0,y1=min(p[1] for p in X),max(p[1] for p in X);O=[];j=0;y=y0
        while y<y1:
            x=x0+(j%2)*d/2/s.kx
            while x<x1:
                q=s.P(x,y,s.top)
                if all(s.inside(n,x+a*m/s.kx,y+c*m/s.u) for a,c in((0,0),(1,0),(-1,0),(0,1),(0,-1))) and all((q-Vector((v[0],v[1],q[2]))).length>ra for v in avoid): O.append(q)
                x+=d/s.kx
            y+=d*.86/s.u;j+=1
        return O
    def peaks(s,P_):
        a=mat('gpk',(.30,.27,.25),.95,noise=8);w=mat('gsn',(.92,.94,.97),.8)
        for lo,la,h in P_: x,y,_=s.P(lo,la);cyl((x,y,.05+h/2),h*.62,h,a,None,v=7,r2=.012);cyl((x,y,.05+h*.80),h*.62*.42,h*.42,w,None,v=7,r2=.004)
def sun(): l=bpy.data.lights.new('gs','SUN');l.energy=5.0;l.angle=.06;l.color=(1,.94,.84);o=bpy.data.objects.new('gs',l);lib.S.collection.objects.link(o);o.rotation_euler=(.70,-.45,0);return o
def look(T,D,el,sx=0.,lens=27,t=0,amt=.008):
    """camera D away from T, el radians above the ground, sx: sideways angle"""
    camh((T[0]+D*cos(el)*sin(sx),T[1]-D*cos(el)*cos(sx),T[2]+D*sin(el)),tuple(T),lens,t,amt*D/3)
def fly(A,B,k,up=6.):
    """between two (T,D,el,sx) views over a high arc"""
    q=ease(k);h=sin(pi*min(1,max(0,k)));return (Vector(A[0]).lerp(Vector(B[0]),q),A[1]+(B[1]-A[1])*q+up*h,A[2]+(B[2]-A[2])*q+.18*h,A[3]+(B[3]-A[3])*q)
def hud(*A,y=.80):
    """titles fixed to the camera, so they are never cropped: (text, size, material, start, end[, y])"""
    O=[];cam((0,-3,2),(0,0,0),27)
    for a in A: q,h,m,d,e=a[:5];o=text(q,(0,a[5] if len(a)>5 else y,-2.),h*.62,m,lib.S.camera,(0,0,0),ext=.012);O.append((o,d,e))
    return O
def lean(c,a=-.34):
    """tips a figure back a little, so that the high camera sees its face"""
    c.root.rotation_mode='YXZ' if 0 else 'XYZ';c.root.rotation_euler=(a,0,c.root.rotation_euler[2]);return c
def num(loc,vals,size,m,t0,dt=.045,tilt=.95,end=99):
    """number that counts up on the map; the last value stays"""
    O=[]
    for i,v in enumerate(vals): O.append((text(v,loc,size,m,None,(tilt,0,0),ext=.02),t0+i*dt,end if i==len(vals)-1 else t0+(i+1)*dt))
    def u(t):
        for i,(o,a,b) in enumerate(O): o.scale=((1 if i<len(O)-1 else 1+.35*math.exp(-max(0,t-a)*9)) if a<=t<b else .001,)*3
    return u
