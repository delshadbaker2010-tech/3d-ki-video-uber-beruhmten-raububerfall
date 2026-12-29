"""block people and sets for the "In this town" stories, on top of ../lib.py"""
import sys,os,math,random
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.dirname(D))
import lib,bpy
from lib import *
from mathutils import Vector
FONT=D+'/fonts/Fredoka.ttf'
def setup(w,h,spp):
    lib.reset();S=lib.S;S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=spp;S.cycles.transparent_max_bounces=14
    S.view_settings.view_transform='Standard';S.view_settings.look='None';S.view_settings.exposure=0;return S
def ease(x): x=min(1,max(0,x));return x*x*(3-2*x)
def back(x): x=min(1,max(0,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2
def lerp(a,b,x): return a+(b-a)*x
def mix(a,b,x): return tuple(p+(q-p)*x for p,q in zip(a,b))
def bs(m): return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs
def word(s,loc,size,m,p=None,rot=(pi/2,0,0),ext=.01,align='CENTER'):
    c=bpy.data.curves.new('x','FONT');c.body=s;c.size=size;c.extrude=ext;c.align_x=align;c.align_y='CENTER';c.font=bpy.data.fonts.load(FONT,check_existing=True);c.offset=.012*size
    o=bpy.data.objects.new('x',c);lib.S.collection.objects.link(o);c.materials.append(m);o.location=loc;o.rotation_euler=rot;o.parent=p;return o
def hide(o,v): o.hide_render=v
WHITE=(.86,.85,.82);INK=(.018,.014,.018)
class P:
    """one block person. parts: head hat torso arms legs, each can fade on its own"""
    n=0
    def __init__(s,loc=(0,0,0),rz=0,scale=1,skin=(.80,.48,.30),top=(.10,.28,.62),pants=(.06,.09,.22),shoes=(.55,.10,.06),hair=(.10,.045,.02),cut='mop',hat=None,beard=None,glasses=False,tall=0,stripe=None,coat=None,brow=None,tie=None,skirt=None,emblem=None,cheeks=True,belly=0):
        P.n+=1;s.k='P%d'%P.n;s.mats={};s.obj={};s.val={};s.r=emp(loc,None,(0,0,rz));s.r.scale=(scale,)*3;s.x0=Vector(loc);s.rz=rz;M=s.M
        lh=.36+tall*.6;th=.50+tall*.4;s.lh=lh;s.b=emp((0,0,0),s.r);s.leg=[];s.arm=[]
        for d in(-1,1):
            L=emp((.145*d,0,lh),s.b);s.leg.append(L);s.A('legs',box((0,0,-lh/2+.04),(.255,.27,lh-.09),M('legs','p',pants),L,.045));s.A('legs',box((0,-.03,-lh+.055),(.275,.35,.11),M('legs','s',shoes,.4),L,.04))
        s.t=emp((0,0,lh),s.b);s.A('torso',box((0,0,th/2),(.56+belly*.12,.33+belly,th),M('torso','t',top),s.t,.055))
        if stripe:
            for i in range(2): s.A('torso',box((0,0,th*(.34+.30*i)),(.572,.342,.062),M('torso','st',stripe),s.t,.02))
        if coat:
            for d in(-1,1): s.A('torso',box((.20*d,-.03,th/2-.02),(.19,.34,th+.03),M('torso','c',coat),s.t,.04))
        if skirt: s.A('torso',box((0,0,-.02),(.62,.40,.24),M('torso','sk',skirt),s.t,.05))
        if tie: s.A('torso',box((0,-.175,th-.14),(.08,.02,.24),M('torso','ti',tie),s.t,.01))
        if emblem: s.A('torso',word(emblem,(0,-.172,th*.52),.22,M('torso','em',WHITE),s.t))
        for d in(-1,1):
            a=emp((.385*d,0,th-.05),s.t);s.arm.append(a);s.A('arms',box((0,0,-.17),(.195,.235,.40),M('arms','a',coat or top),a,.05))
            if stripe: s.A('arms',box((0,0,-.18),(.207,.247,.062),M('arms','st',stripe),a,.02))
            s.A('arms',box((0,0,-.43),(.185,.215,.16),M('arms','h',skin,.55),a,.055))
        h=s.h=emp((0,0,th),s.t);s.A('head',box((0,0,.265),(.62,.54,.52),M('head','k',skin,.55),h,.085));f=s.f=emp((0,-.272,.25),h);s.face_(skin,hair,brow or hair,beard,glasses,cheeks);s.hair_(cut,hair);s.hat=None
        if hat: s.hat_(hat)
        s.tears=[];s.mood='happy';s.pose()
    def M(s,part,name,col,rough=.62):
        k=s.k+part+name
        if (part,name) not in s.mats: s.mats[part,name]=mat(k,col,rough)
        return s.mats[part,name]
    def A(s,part,o): s.obj.setdefault(part,[]).append(o);return o
    def fade(s,v,*parts):
        """opacity 0..1 of the parts (all but the hat by default); looks like coloured glass on the way"""
        for p in parts or('head','torso','arms','legs'):
            if s.val.get(p,1)==v: continue
            s.val[p]=v
            for (q,n),m in s.mats.items():
                if q==p:
                    i=bs(m);i['Alpha'].default_value=v
                    c=i['Base Color'].default_value;i['Emission Color'].default_value=(.35*c[0]+.10,.45*c[1]+.22,.45*c[2]+.34,1);i['Emission Strength'].default_value=.55*(1-v)*(v>0)
            for o in s.obj.get(p,[]): o['z']=int(v<.015);s.vis(o)
    def vis(s,o): o.hide_render=bool(o.get('z',0) or o.get('off',0))
    def show(s,o,on): o['off']=int(not on);s.vis(o)
    def face_(s,skin,hair,brow,beard,glasses,cheeks):
        f=s.f;K=s.M('head','ink',INK,.35);W=s.M('head','wh',(.95,.95,.95),.4);s.eye=[];s.arc=[];s.brow=[];H=lambda o:s.A('head',o)
        for d in(-1,1):
            e=emp((.135*d,0,.035),f);s.eye.append(e);H(sph((0,0,0),(.040,.016,.060),K,e,seg=24));H(sph((.012,-.013,.022),(.014,.006,.018),W,e,seg=12));H(sph((-.012,-.013,-.022),(.007,.005,.009),W,e,seg=10))
            s.arc.append([H(tube([(.135*d-.045,-.004,.020),(.135*d-.03,-.006,.062),(.135*d+.03,-.006,.062),(.135*d+.045,-.004,.020)],.011,K,f)),H(tube([(.135*d-.045,-.004,.045),(.135*d-.03,-.006,.008),(.135*d+.03,-.006,.008),(.135*d+.045,-.004,.045)],.011,K,f))])
            b=emp((.135*d,-.006,.150),f);s.brow.append(b);H(box((0,0,0),(.115,.022,.030 if not beard else .046),s.M('head','br',brow),b,.010))
            if cheeks: H(sph((.215*d,.001,-.070),(.045,.006,.028),s.M('head','ck',mix(skin,(.95,.16,.14),.42)),f,seg=20))
        s.mo=emp((0,-.004,-.105),f);H(sph((0,0,0),(.070,.014,.055),s.M('head','mo',(.13,.012,.018),.5),s.mo,seg=28));s.to=H(sph((0,-.008,-.026),(.042,.010,.020),s.M('head','to',(.80,.16,.16),.5),s.mo,seg=18))
        q=lambda z1,z2,w=.065:H(tube([(-w,-.003,-.105+z1),(-w*.6,-.005,-.105+z2),(w*.6,-.005,-.105+z2),(w,-.003,-.105+z1)],.0105,K,f));s.smile=q(.024,-.026);s.frown=q(-.026,.022,.055);s.flat=q(0,0,.045)
        if beard:
            B=s.M('head','bd',beard,.75);H(box((0,.035,-.235),(.60,.14,.16),B,f,.05));[H(box((.275*d,.10,-.10),(.075,.22,.24),B,f,.03)) for d in(-1,1)];[H(box((.070*d,-.018,-.045),(.150,.045,.052),B,f,.022,(0,.20*d,0))) for d in(-1,1)]
        if glasses:
            G=s.M('head','gl',(.05,.04,.045),.3)
            for d in(-1,1): H(tor((.135*d,-.026,.035),.088,.0095,G,f,(pi/2,0,0)));H(tube([(.223*d,-.02,.045),(.318*d,.03,.05),(.318*d,.20,.05)],.008,G,f))
            H(tube([(-.047,-.028,.045),(.047,-.028,.045)],.009,G,f))
    def hair_(s,cut,c):
        if not cut: return
        h=s.h;m=s.M('head','hr',c,.75);H=lambda o:s.A('head',o);r=random.Random(3)
        if cut=='mop':      # thick straight mop with a fringe
            H(box((0,.035,.50),(.68,.56,.16),m,h,.06));H(box((0,.23,.34),(.68,.16,.40),m,h,.05));[H(box((.315*d,.09,.38),(.07,.32,.24),m,h,.03)) for d in(-1,1)];[H(box((x,-.275,.475-z),(.125,.075,.13),m,h,.03,(0,a,0))) for x,z,a in((-.25,.015,.25),(-.125,0,.12),(0,.02,-.1),(.125,-.005,.14),(.25,.02,-.22))]
        if cut=='long': H(box((0,.03,.50),(.69,.60,.16),m,h,.06));H(box((0,.24,.20),(.70,.17,.66),m,h,.06));[H(box((.325*d,.06,.22),(.085,.36,.60),m,h,.035)) for d in(-1,1)];H(box((-.13,-.28,.485),(.36,.07,.12),m,h,.035,(0,-.18,0)));H(box((.21,-.28,.50),(.22,.07,.10),m,h,.03,(0,.3,0)))
        if cut=='bun': H(box((0,.03,.50),(.68,.58,.13),m,h,.055));H(box((0,.24,.33),(.68,.15,.36),m,h,.05));H(sph((0,.14,.68),.16,m,h));[H(box((.32*d,.08,.40),(.06,.34,.20),m,h,.03)) for d in(-1,1)]
        if cut=='side': [H(box((.325*d,.08,.30),(.075,.34,.22),m,h,.03)) for d in(-1,1)];H(box((0,.27,.28),(.64,.07,.26),m,h,.03))
        if cut=='short': H(box((0,.02,.505),(.65,.57,.10),m,h,.045));H(box((0,.25,.38),(.65,.10,.28),m,h,.04));[H(box((.318*d,.08,.42),(.045,.36,.17),m,h,.02)) for d in(-1,1)]
        if cut=='spike': H(box((0,.02,.505),(.65,.57,.10),m,h,.045));H(box((0,.25,.38),(.65,.10,.28),m,h,.04));[H(cyl((x,-.10+.12*(i%3),.60),.075,.20,m,h,((.3,-.1,-.4)[i%3]*-1,x*1.2,0),4,.012)) for i,x in enumerate((-.24,-.12,0,.12,.24,-.18,.18))]
        if cut=='curl': [H(sph((r.uniform(-.29,.29),r.uniform(-.24,.26),.52+r.uniform(-.02,.09)),r.uniform(.10,.13),m,h,seg=18)) for _ in range(20)];[H(sph((.32*d,.05+.12*i,.40),.09,m,h,seg=16)) for d in(-1,1) for i in range(3)]
    def hat_(s,k):
        e=s.hat=emp((0,0,.56),s.h);H=lambda o:s.A('hat',o)
        if k=='paper': [H(o) for o in paperhat(e,s.M('hat','pa',(.92,.90,.84),.8),s.M('hat','ln',(.45,.46,.50),.8),s.M('hat','fi',(.90,.16,.05),.6))]
        if k=='cap': m=s.M('hat','cp',(.75,.10,.05));H(box((0,.02,.02),(.68,.60,.15),m,e,.06));H(box((0,-.36,-.035),(.50,.24,.05),m,e,.02))
        if k=='top': m=s.M('hat','tp',(.05,.05,.07));H(cyl((0,0,-.01),.46,.05,m,e,bev=.015));H(cyl((0,0,.24),.29,.46,m,e,bev=.03));H(cyl((0,0,.07),.297,.09,s.M('hat','bn',(.75,.08,.06)),e))
        if k=='mega': m=s.M('hat','tp',(.75,.08,.35));H(cyl((0,0,.0),.95,.07,m,e,bev=.02));H(cyl((0,0,.75),.50,1.45,m,e,bev=.04,r2=.62));H(cyl((0,0,.17),.525,.24,s.M('hat','bn',(1,.72,.05)),e));H(box((0,-.56,.80),(.62,.03,.36),s.M('hat','sg',WHITE),e,.03));H(word('BOB',(0,-.585,.80),.30,s.M('hat','tx',(.10,.14,.55)),e))
        if k=='party': H(cyl((0,0,.17),.17,.40,s.M('hat','p1',(.95,.70,.08)),e,r2=.015));H(sph((0,0,.38),.055,s.M('hat','p2',(.90,.12,.30)),e))
        if k=='nurse': H(box((0,0,.03),(.50,.30,.12),s.M('hat','n',WHITE),e,.03))
    # posing: arms are one piece like on a toy; (forward, outward) in radians
    def pose(s,la=(0,.10),ra=(0,.10),ll=0,rl=0,head=(0,0,0),lean=(0,0,0),z=0,sq=0):
        for i,(o,(f,q)) in enumerate(zip(s.arm,(la,ra))): d=(1,-1)[i];o.rotation_euler=(-f,q*d,0)
        s.leg[0].rotation_euler=(-ll,0,0);s.leg[1].rotation_euler=(-rl,0,0);s.h.rotation_euler=head;s.t.rotation_euler=lean;s.b.location.z=z;s.b.scale=(1+sq*.5,1+sq*.5,1-sq)
    def look(s,x,z=0):
        for i in(0,1): s.eye[i].location=(.135*(-1,1)[i]+.022*x,0,.035+.016*z)
    def face(s,mood='happy',talk=0,lid=1,eyes=None,big=1):
        """mood: happy joy neutral sad cry shock angry; eyes: open, happy (arcs up), shut (arcs down)"""
        eyes=eyes or('happy' if mood=='joy' else 'open');br={'happy':(.0,.012),'joy':(.0,.03),'neutral':(0,0),'sad':(.30,.012),'cry':(.38,.018),'shock':(.10,.055),'angry':(-.42,-.022)}[mood]
        for i,d in enumerate((-1,1)):
            op=eyes=='open' and lid>.25;s.eye[i].scale=(big,1,max(.05,lid)*big);[s.show(o,op) for o in s.eye[i].children]
            s.show(s.arc[i][0],eyes=='happy');s.show(s.arc[i][1],eyes=='shut' or(eyes=='open' and not op));s.brow[i].rotation_euler=(0,br[0]*d,0);s.brow[i].location.z=.150+br[1]
        t=talk if talk>.10 else 0;joy=mood in('happy','joy');s.mo.scale=((1.05 if joy else .72)*(1-.25*min(1,t)*(not joy)),1,max(.05,min(1.25,.25+t)));op=t>0 or mood=='shock'
        if mood=='shock' and not t: s.mo.scale=(.62,1,.80)
        if mood=='joy' and not t: op=True;s.mo.scale=(1.1,1,.75)
        [s.show(o,op) for o in s.mo.children];s.show(s.smile,not op and joy);s.show(s.frown,not op and mood in('sad','cry'));s.show(s.flat,not op and mood in('neutral','angry','shock'))
    def tear(s,T,v=1):
        if not s.tears:
            m=s.M('head','te',(.20,.58,.95),.12)
            for d in(-1,1):
                for i in range(4): s.tears.append((s.A('head',sph((0,0,0),1,m,s.f,seg=16)),d,i))
        for o,d,i in s.tears:
            x=(T*.55+i/4+.13*d)%1;o.location=(.150*d+.006*sin(9*x+i),-.012,-.03-.24*x);k=v*min(1,x*6)*(1-.4*x);o.scale=(.022*k+1e-4,.014*k+1e-4,.032*k+1e-4)
    def idle(s,T,a=1.):
        """breathing, blinking"""
        q=sin(T*2.6+s.x0.x*3);s.t.scale=(1,1,1+.010*a*q);b=(T*.9+s.x0.x*.7)%2.9;return .1 if b<.11 else 1
    def walk(s,T,v=1.,sw=.55): a=sin(T*2*pi*v);s.pose((.0+sw*a,.08),(-sw*a,.08),-sw*a,sw*a,(0,0,.04*a),(0,.03*a,0),.035*abs(cos(T*2*pi*v)))
    def sit(s,la=(.7,.05),ra=(.7,.05),head=(0,0,0),lean=(0,0,0)): s.pose(la,ra,1.5,1.5,head,lean,-s.lh+.14)
def paperhat(e,m,ln,fi):
    """folded newspaper boat with a red fish"""
    V=[(-.42,0,.0),(.42,0,.0),(0,0,.40),(-.30,-.20,-.10),(.30,-.20,-.10),(-.30,.20,-.10),(.30,.20,-.10),(-.46,0,.02),(.46,0,.02),(-.26,-.17,.10),(.26,-.17,.10),(-.26,.17,.10),(.26,.17,.10)]
    def ms(V,F,mm): me=bpy.data.meshes.new('ph');me.from_pydata(V,[],F);o=bpy.data.objects.new('ph',me);lib.S.collection.objects.link(o);me.materials.append(mm);o.parent=e;x=o.modifiers.new('s','SOLIDIFY');x.thickness=.022;x.offset=0;return o
    O=[ms([(-.28,-.16,.02),(.28,-.16,.02),(0,-.01,.42),(-.28,.16,.02),(.28,.16,.02),(-.40,0,.06),(.40,0,.06)],[(0,1,2),(3,2,4),(5,0,2),(5,2,3),(1,6,2),(6,4,2)],m),
       ms([(-.33,-.27,-.10),(.33,-.27,-.10),(.30,-.215,.10),(-.30,-.215,.10),(-.33,.27,-.10),(.33,.27,-.10),(.30,.215,.10),(-.30,.215,.10),(-.47,0,-.06),(.47,0,-.06),(-.43,0,.13),(.43,0,.13)],[(0,1,2,3),(5,4,7,6),(8,0,3,10),(4,8,10,7),(1,9,11,2),(9,5,6,11)],m)]
    O+=[box((-.17+.02*(i%2),-.262+.055*(i*.05+.02)/.2,-.075+.05*i),(.20-.04*(i%2),.006,.012),ln,e,0,(-.27,0,0)) for i in range(4)]
    f=emp((.14,-.258,.0),e,(-.27,0,0));O+=[sph((0,0,0),(.085,.014,.050),fi,f,seg=20),cyl((.105,0,0),.055,.018,fi,f,(pi/2,0,0),3),sph((-.045,-.012,.012),(.011,.006,.011),mat('fe',INK),f,seg=10)];O[-2].rotation_euler=(pi/2,pi/2+pi/6*0,0);return O
def fishtoy(p=None,loc=(0,0,0),s=1.,col=(.95,.28,.06)):
    e=emp(loc,p);e.scale=(s,)*3;m=mat('fishm'+str(col),col,.5);w=mat('fishw',WHITE);sph((0,0,0),(.20,.09,.13),m,e);[sph((-.11,.075*d,.04),(.035,.02,.035),w,e,seg=14) for d in(-1,1)];[sph((-.118,.092*d,.04),(.018,.01,.018),mat('fe',INK),e,seg=12) for d in(-1,1)]
    [box((.24,0,.05*d),(.13,.035,.07),m,e,.015,(0,-.6*d,0)) for d in(-1,1)];box((.0,0,.14),(.14,.03,.07),m,e,.015,(0,.2,0));return e
class Dust:
    """little glowing cubes that rise from a fading body"""
    def __init__(s,at,n=40,box_=(.35,.22,1.2),col=(.45,.85,1),seed=1):
        r=random.Random(seed);m=mat('dust%d'%seed,col,.5,emit=2.2);s.o=[];s.at=Vector(at)
        for i in range(n): o=box((0,0,-9),(1,1,1),m,None,0);o.rotation_euler=(r.random()*3,r.random()*3,0);s.o.append((o,r.uniform(-1,1)*box_[0],r.uniform(-1,1)*box_[1],r.random()*box_[2],r.random(),r.uniform(.012,.030)))
    def __call__(s,T,v=1.):
        for o,x,y,z,p,k in s.o: q=(T*.7+p)%1;o.location=s.at+Vector((x*(1+.5*q)+.05*sin(6*q+p*9),y,z+.75*q));g=k*v*min(1,q*8)*(1-q)+1e-5;o.scale=(g,)*3
def rain(n=90,c=(.70,.82,1),snow=False):
    r=random.Random(8);m=mat('drop',c if not snow else (.95,.97,1),.5,emit=.6);O=[(box((0,0,0),(.008,.008,.22) if not snow else (.035,.035,.035),m,None,0),r.uniform(-2.2,2.2),r.uniform(-1.6,3),r.random()) for _ in range(n)]
    def u(T):
        for o,x,y,p in O: o.location=(x+(.15*sin(T*1.5+p*9) if snow else 0),y,3.8-3.9*((T*(.28 if snow else 1.9)+p)%1))
    return u
def confetti(n=70,seed=2,at=(0,0,0),w=1.6):
    r=random.Random(seed);C=[(.95,.20,.12),(1,.72,.05),(.10,.55,.90),(.15,.70,.35),(.95,.35,.60)];O=[(box((0,0,0),(.05,.008,.032),mat('cf%d'%(i%5),C[i%5],.5),None,0),r.uniform(-w,w),r.uniform(-1.2,1.4),r.random(),r.uniform(1,4)) for i in range(n)]
    def u(T):
        for o,x,y,p,s in O: o.location=(at[0]+x+.1*sin(T*s+p*9),at[1]+y,at[2]+3.4-3.5*((T*.33+p)%1));o.rotation_euler=(T*s*2,T*s,p*6)
    return u
# ---------- light and camera
def sun(rot=(.9,.25,-.6),e=3.2,col=(1,.93,.82),soft=.12):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=col;l.angle=soft;o=bpy.data.objects.new('s',l);lib.S.collection.objects.link(o);o.rotation_euler=rot;return o
def C(a,b,k,l0=40,l1=None,T=0,shake=.006,roll=0,eas=True):
    e=ease(k) if eas else k;l=lerp(l0,l1 or l0,e);p=Vector(mix(a[0],b[0],e));q=Vector(mix(a[1],b[1],e));p+=Vector((sin(T*1.7),0,sin(T*2.3+1)))*shake*2
    lib.cam(p,q,l);c=lib.S.camera
    if roll: c.rotation_euler.rotate_axis('Z',roll)
def tone(sky,s=1.,low=None): world(sky,s,low or sky)
# ---------- sets
def cloud(x,y,z,s=1.,c=(.97,.97,.98)):
    m=mat('cloud'+str(c[0]),c,.9,emit=.25);return [box((x+dx*s,y,z+dz*s),(w*s,.5*s,h*s),m,None,.16*s) for dx,dz,w,h in((0,0,1.9,.42),(-.25,.28,.9,.42),(.42,.20,.7,.36))]
def house(x,y,c,w=2.,h=2.6,roof=(.62,.16,.08),seed=0,lit=False):
    m=mat('h%.2f%.2f%.2f'%c,c,.8);t=mat('trim',(.90,.88,.82),.7);g=mat('glas%d'%lit,(1,.72,.30) if lit else (.35,.62,.80),.15,emit=2.2 if lit else .1);d=mat('door%d'%(seed%3),((.12,.30,.36),(.55,.12,.10),(.35,.18,.08))[seed%3],.6)
    box((x,y,h/2),(w,1.6,h),m,None,.05);R=mat('rf%.2f%.2f'%roof[:2],roof,.8)
    me=bpy.data.meshes.new('g');a=w/2+.15;me.from_pydata([(-a,-.95,0),(a,-.95,0),(0,-.95,w*.55),(-a,.95,0),(a,.95,0),(0,.95,w*.55)],[],[(0,1,2),(4,3,5),(1,4,5,2),(3,0,2,5),(0,3,4,1)]);o=bpy.data.objects.new('g',me);lib.S.collection.objects.link(o);me.materials.append(R);o.location=(x,y,h);b=o.modifiers.new('b','BEVEL');b.width=.05;b.segments=2
    box((x-w*.22,y-.82,.62),(.52,.06,1.24),d,None,.03);box((x-w*.22,y-.80,.66),(.66,.06,1.36),t,None,.02);sph((x-w*.22+.17,y-.87,.6),.035,mat('knob',(1,.75,.25),.3,1),seg=12)
    for wx,wz in((w*.24,.85),(-w*.24,h-.62),(w*.24,h-.62)):
        box((x+wx,y-.80,wz),(.62,.08,.66),t,None,.02);box((x+wx,y-.83,wz),(.50,.06,.54),g,None,.01);box((x+wx,y-.865,wz),(.04,.03,.54),t,None,0);box((x+wx,y-.865,wz),(.50,.03,.04),t,None,0)
    if seed%2: box((x+w*.24,y-.93,.45),(.66,.18,.14),mat('fbox',(.40,.20,.10),.8),None,.02);[sph((x+w*.24-.24+.12*i,y-.95,.57),.075,mat('flw%d'%(i%2),((.95,.25,.30),(1,.75,.15))[i%2],.8),seg=12) for i in range(5)]
    box((x+w*.28,y+.1,h+w*.42),(.26,.26,.6),mat('chim',(.50,.25,.18),.9),None,.02)
def tree(x,y,s=1.,c=(.12,.42,.12)):
    cyl((x,y,.45*s),.10*s,.9*s,mat('trunk',(.28,.14,.06),.9),v=10);m=mat('leaf%.2f'%c[0],c,.9);[box((x+a*s,y+b*s,z*s),(w*s,)*3,m,None,.14*s,(0,0,q)) for a,b,z,w,q in((0,0,1.35,.95,.2),(.12,-.05,1.85,.68,.6),(-.30,-.12,1.15,.50,.1))]
def lamp(x,y,on=False):
    m=mat('lampm',(.05,.07,.08),.5);cyl((x,y,1.1),.045,2.2,m,v=10);cyl((x,y,.08),.12,.16,m,v=12);box((x,y,2.32),(.24,.24,.30),mat('lampg%d'%on,(1,.80,.45),.4,emit=6 if on else .5),None,.05);box((x,y,2.50),(.32,.32,.06),m,None,.02)
PAL=[(.95,.55,.42),(.98,.80,.45),(.55,.78,.72),(.92,.68,.72),(.60,.72,.90),(.96,.88,.74)]
def one(make):
    """builds something with make() and joins it into one mesh, so that it can be placed many times for free"""
    a=set(lib.S.collection.objects);make();N=[o for o in lib.S.collection.objects if o not in a]
    bpy.ops.object.select_all(action='DESELECT');[o.select_set(True) for o in N];bpy.context.view_layer.objects.active=N[0];bpy.ops.object.convert(target='MESH');bpy.ops.object.join();o=bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);me=o.data;bpy.data.objects.remove(o);return me
def put(me,x,y,z=0,rz=0,s=1.): o=bpy.data.objects.new('i',me);lib.S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler[2]=rz;o.scale=(s,)*3;return o
def sm(x,a,b): x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def hill(x,y): return 13*sm(abs(x),1.6+max(0,y-13)*.06,9.5)*sm(y,8.2,25)
def bigtown(ox=0,lit=False,front=False):
    """the whole harbour town: streets of houses that climb the hills on both sides of the bay. front: also the part behind the camera, for flights"""
    r=random.Random(11);RF=((.62,.16,.08),(.14,.28,.42),(.50,.22,.10),(.70,.30,.10),(.10,.34,.32));H=[one(lambda:house(0,0,PAL[i%6],2.1+.2*(i%2),2.3+.5*(i%4),RF[i%5],i,lit)) for i in range(10)]
    T=[one(lambda:tree(0,0,1.,c)) for c in((.12,.42,.12),(.20,.50,.10),(.92,.42,.55))];L=one(lambda:lamp(0,0,lit)) if front else None
    n=40;V=[];F=[];g=mat('hillg',(.22,.50,.13) if not lit else (.10,.22,.10),.95)
    for j in range(n+1):
        for i in range(n+1): x=-42+84*i/n;y=8+34*j/n;V.append((x,y,hill(x,y)-.12))
    for j in range(n):
        for i in range(n):
            a=j*(n+1)+i;xm=-42+84*(i+.5)/n
            if abs(xm)>1.6+max(0,8+34*(j+.5)/n-13)*.06: F.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('hill');me.from_pydata(V,[],F);[setattr(p,'use_smooth',True) for p in me.polygons];o=bpy.data.objects.new('hill',me);lib.S.collection.objects.link(o);me.materials.append(g);o.location=(ox,0,0)
    mo=mat('mount%d'%lit,(.42,.60,.78) if not lit else (.26,.16,.34),1.,emit=.12);mw=mat('mountw',(.80,.88,.96) if not lit else (.60,.42,.55),1.,emit=.12)
    for mx,mh,mr in((-34,15,15),(-20,20,15),(-7,13,11),(9,15,12),(22,22,16),(37,16,15)): cyl((ox+mx,62,mh/2),mr,mh,mo,v=7,r2=mr*.12);cyl((ox+mx,61.6,mh*.86),mr*.27,mh*.30,mw,v=7,r2=mr*.10)
    k=0
    def spot(x,y):
        nonlocal k
        k+=1;z=hill(x,y)
        if r.random()<.13: put(T[r.randrange(3)],ox+x,y,z-.1,r.random()*6,1.2+.5*r.random())
        else:
            put(H[(k*7+r.randrange(3))%10],ox+x+r.uniform(-.25,.25),y+r.uniform(-.3,.3),z-.35*(y>9),r.uniform(-.09,.09),r.uniform(.92,1.12))
            if r.random()<.45: put(T[r.randrange(3)],ox+x+1.65,y-1.2,hill(x+1.6,y-1.2)-.1,r.random()*6,.7+.4*r.random())
    for j in range(8):
        y=11+3.3*j
        for i in range(13):
            x=2.9+2.75*i+(j%2)*1.3
            if x<2.7+max(0,y-13)*.09: continue
            if j==3 or abs(x-11)<2.15: continue
            for d in(-1,1):
                if abs(x)<9.2 and y<11.5: continue
                spot(d*x,y)
    for sy,z0,x1 in((5.7,3.55,3.4),(9.0,5.3,4.)):
        for i in range(15): q=i/14*2-1;box((ox+x1*q,sy,z0-.55*(1-q*q)),(.26,.02,.30),mat('bunt%d'%(i%4),((.92,.14,.12),(1,.76,.10),(.10,.45,.85),(.95,.94,.90))[i%4],.8),None,0,(0,pi/4,0))
    for d in(-1,1): stall(ox+d*4.6,1.6,(1,2)[d>0],d)
    CARS.clear();CM=[one(lambda:car(i)) for i in range(5)];hz=lambda x,y:hill(x-ox,y)-.02
    road(ox-22,3.25,ox+22,3.25,1.5);zebra(ox,3.25,1.4,pi/2);put(CM[1],ox-3.0,3.0,.02,-pi/2,.92);put(CM[2],ox+3.3,3.5,.02,pi/2,.92);put(CM[0],ox+6.2,3.5,.02,pi/2,.92)
    for d in(-1,1): road(ox+d*11,4.2,ox+d*11,38,1.9,.03,hz);road(ox+d*4.4,20.9,ox+d*40,20.9,1.9,.05,hz);[put(CM[(i*2+(d>0))%5],ox+d*(11+.42*(-1)**i),9.5+5.5*i,hz(ox+d*11,9.5+5.5*i)+.06,pi*(i%2)) for i in range(5)]
    if front:
        gr=mat('grass',(.24,.55,.14) if not lit else (.10,.24,.10),.95)
        for d in(-1,1): box((ox+d*23,-15,-.052),(39,31,.12),gr,None,0);box((ox+d*26.5,4.5,-.052),(33,9,.12),gr,None,0)
        road(ox,-3.4,ox,-46,3.4);[road(ox-38,y,ox+38,y,2.9,.016) for y in(-9.4,-21.1)];[box((ox,y,.03),(3.3,2.85,.01),mat('asphalt'),None,0) for y in(-9.4,-21.1)]
        [zebra(ox,y,3.3) for y in(-4.3,-7.2,-11.6,-18.9,-23.3)];[zebra(ox+d*2.55,y,2.8,pi/2) for d in(-1,1) for y in(-9.4,-21.1)]
        [signal(ox+d*2.15,y+q*1.75,0 if q<0 else pi) for d,q in((1,-1),(-1,1)) for y in(-9.4,-21.1)]
        for i,(cx,cy,vx,vy) in enumerate(((.85,-34,0,1),(.85,-27.5,0,1),(-.85,-13.5,0,-1),(-.85,-25.5,0,-1),(.85,-15.5,0,1),(-9,-10.1,1,0),(8,-8.7,-1,0),(-12,-21.8,1,0),(9,-20.4,-1,0),(-.85,-38,0,-1))): CARS.append((put(CM[i%5],ox+cx,cy,.03,{(0,1):0,(0,-1):pi,(1,0):-pi/2,(-1,0):pi/2}[(vx,vy)]),cx+ox,cy,vx,vy))
        for j in range(8):
            y=-1.6-3.9*j
            if j in(2,5): continue
            for i in range(9):
                for d in(-1,1): spot(d*(4.75+3.1*i),y)
            for d in(-1,1): put(L,ox+d*2.75,y-1.6)
        for i in range(6):
            for d in(-1,1): spot(d*(10.4+3.1*i),2.6);spot(d*(10.4+3.1*i),6.4)
        box((ox,-29,-.056),(60,34,.1),mat('walkw',(.80,.74,.66),.9),None,0)
        for j in range(7):
            for d in(-1,1):
                if j not in(1,4) and r.random()<.8: stall(ox+d*3.05,-5.2-3.9*j+r.uniform(-.5,.5),(j*2+(d>0))%5,d)
        for i in range(5): boat(ox-9+4.4*i+r.uniform(-.8,.8),24+r.uniform(-2,9),r)
def stall(x,y,i,d):
    c=((.90,.16,.12),(.10,.42,.80),(.98,.72,.10),(.20,.62,.30),(.85,.30,.62))[i];w=mat('stw',(.50,.26,.10),.8);e=emp((x,y,0),None,(0,0,-d*pi/2));box((0,0,.42),(1.5,.7,.84),w,e,.03)
    for q in range(5): box((-.68+.34*q,-.08,1.86),(.34,1.15,.06),mat('aw%d'%(i if q%2==0 else 9),c if q%2==0 else WHITE,.8),e,.02,(.30,0,0))
    [cyl((sx,sy,.95),.03,1.9,w,e,v=8) for sx in(-.72,.72) for sy in(-.38,.34)]
    for q in range(6): sph((-.58+.23*q,-.12,.92),.11,mat('fr_%d'%((q+i)%3),((.95,.45,.05),(.85,.10,.08),(.35,.65,.12))[(q+i)%3],.5),e,seg=12)
def road(x0,y0,x1,y1,w=3.,z=.012,f=None,dash=True):
    """street with kerbs and a dashed line; f(x,y): height of the hill below it"""
    L=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L,(y1-y0)/L
    def strip(a,b,c,d,h,m):
        n=max(1,int((b-a)/1.0)) if f else 1;V=[];F=[]
        for i in range(n+1):
            t=a+(b-a)*i/n
            for q in(c,d): px,py=x0+ux*t-uy*q,y0+uy*t+ux*q;V.append((px,py,z+h+(f(px,py) if f else 0)))
        for i in range(n): F.append((2*i,2*i+2,2*i+3,2*i+1))
        me=bpy.data.meshes.new('road');me.from_pydata(V,[],F);me.materials.append(m);o=bpy.data.objects.new('road',me);lib.S.collection.objects.link(o)
        for p in me.polygons:
            if p.normal.z<0: p.flip()
    k=mat('walk',(.70,.68,.66),.9);[strip(0,L,d*(w/2+.02)-.17,d*(w/2+.02)+.17,.012,k) for d in(-1,1)];strip(0,L,-w/2,w/2,0,mat('asphalt',(.105,.11,.135),.9));m=mat('line',(.95,.94,.88),.8)
    if dash: [strip(.4+1.9*i,1.4+1.9*i,-.055,.055,.016,m) for i in range(int(L/1.9))]
def zebra(x,y,w=3.,rz=0):
    m=mat('line',(.95,.94,.88),.8)
    for i in range(7): q=-w/2+w*(i+.5)/7;box((x+q*cos(rz),y+q*sin(rz),.034),(w/14,1.15,.012),m,None,0,(0,0,rz))
def car(i=0):
    c=((.90,.10,.08),(.98,.74,.06),(.08,.40,.80),(.93,.94,.96),(.12,.62,.42))[i%5];m=mat('car%d'%i,c,.35);g=mat('carg',(.16,.26,.36),.15);bk=mat('tyre',(.05,.05,.06),.8)
    box((0,0,.36),(.92,1.85,.42),m,None,.10);box((0,-.10,.74),(.80,1.05,.42),m,None,.10);box((0,-.10,.76),(.83,.80,.26),g,None,.03);box((0,-.10,.76),(.66,1.08,.26),g,None,.03)
    [cyl((dx*.45,dy*.58,.20),.20,.14,bk,None,(0,pi/2,0),v=14) for dx in(-1,1) for dy in(-1,1)];[sph((dx*.30,.92,.40),.075,mat('head',(1,.95,.70),.3,emit=2.),seg=10) for dx in(-1,1)];[sph((dx*.30,-.92,.40),.065,mat('tail',(.95,.06,.04),.4,emit=.8),seg=10) for dx in(-1,1)]
    if i==1: box((0,-.1,1.0),(.34,.18,.13),mat('taxi',(1,.95,.75),.5,emit=1.),None,.02)
def signal(x,y,rz=0):
    e=emp((x,y,0),None,(0,0,rz));m=mat('sigp',(.16,.17,.20),.6);cyl((0,0,.95),.035,1.9,m,e,v=8);box((0,0,2.05),(.24,.20,.62),m,e,.04)
    for q,(n_,c) in enumerate((('r',(1,.08,.05)),('y',(1,.70,.05)),('g',(.10,.95,.25)))): sph((0,-.10,2.24-.19*q),.075,mat('sig'+n_,c,.4,emit=2.4 if n_=='g' else .15),e,seg=12)
CARS=[]
def boat(x,y,r):
    w=mat('bw',(.42,.18,.08),.7);box((x,y,.22),(1.5,.6,.42),mat('bh%d'%r.randrange(3),((.80,.12,.08),(.08,.30,.60),(.92,.62,.10))[r.randrange(3)],.6),None,.12);cyl((x,y,1.3),.04,2.,w,v=8);box((x+.36,y,1.45),(.62,.03,1.1),mat('sail',(.95,.94,.90),.8),None,.01)
def square(mood='day',ox=0,houses=True,front=False):
    """market square of a little harbour town"""
    if mood=='day': tone((.10,.42,.95),.62,(.62,.85,1));sun(e=4.3,col=(1,.90,.74));light((0,-4.5,2.4),(0,0,1),60,2.5,(1,.86,.72))
    else: tone((.28,.12,.38),.8,(1,.42,.18));sun((1.15,.2,.7),3.0,(1,.58,.30));light((.8,-5.,2.8),(0,0,1.),95,2.4,(1,.76,.60))
    box((0,6,-.05),(60,40,.1),mat('pave',(.86,.62,.38),.9),None,0);r=random.Random(2);t=mat('tileA',(.78,.52,.30),.9);[box((ox-3.4+.85*i+(j%2)*.42,-1.6+.85*j,.0),(.78,.78,.02),t,None,.01) for i in range(9) for j in range(9) if r.random()<.55]
    lit=mood!='day';box((0,30,-.02),(120,24,.1),mat('sea',(.03,.28,.46) if not lit else (.45,.16,.16),.15),None,0)
    if houses:
        bigtown(ox,lit,front)
        for i,(x,y) in enumerate(((-4.5,6.6),(-2.2,7.4),(2.35,7.4),(4.7,6.6),(-6.9,5.2),(7.1,5.2))): house(ox+x,y,PAL[i],2.1,2.5+.45*(i%3),((.62,.16,.08),(.14,.28,.42),(.50,.22,.10))[i%3],i,lit)
        x=ox+.1;[cyl((x,19,1.+1.5*i),.95-.11*i,1.5,mat('lh%d'%(i%2),((.88,.10,.07),WHITE)[i%2],.7),r2=.84-.11*i) for i in range(5)];cyl((x,19,8.6),.42,.8,mat('lhg',(1,.85,.45),.3,emit=3));cyl((x,19,9.3),.62,.6,mat('lh0'),r2=.02);tree(ox-3.3,4.4,1.05);tree(ox+3.6,4.2,1.2,(.20,.48,.10));lamp(ox-1.6,4.6,lit);lamp(ox+1.75,4.6,lit)
    cc=(.97,.97,.98) if not lit else (1,.55,.45);cloud(ox-4,22,9.5,2.,cc);cloud(ox+4.5,24,11.5,2.4,cc);cloud(ox+.5,26,14,1.7,cc)
def room(wall=(.95,.62,.34),floor=(.45,.22,.09),low=None,win=None,key=1.,day=True,wx=.95):
    """warm room; win: None or 'day','dusk'"""
    tone((.75,.70,.72),.34);W=mat('wall%.2f%.2f'%wall[:2],wall,.9);box((0,2.05,2),(9,.1,5),W,None,0);box((-2.7,0,2),(.1,5,5),W,None,0);box((2.7,0,2),(.1,5,5),W,None,0);box((0,1.97,.09),(9,.08,.18),mat('skirt',(.92,.90,.85),.7),None,.02)
    if low: box((0,1.985,.55),(9,.05,1.1),mat('low',low,.9),None,0);box((0,1.965,1.12),(9,.07,.07),mat('skirt'),None,.02)
    [box((-2.6+.42*i,0,-.03),(.405,5,.06),mat('fl%d'%(i%3),tuple(c*(1,.86,1.12)[i%3] for c in floor),.55),None,.008) for i in range(13)]
    if win:
        sk={'day':((.35,.68,1),2.2),'dusk':((1,.42,.16),2.4),'night':((.05,.08,.28),1.2)}[win];box((wx,1.99,1.75),(1.12,.05,1.22),mat('wsky'+win,sk[0],.8,emit=sk[1]*.45),None,0);t=mat('skirt');[box((wx+a,1.95,1.75+b),(w,.09,h),t,None,.015) for a,b,w,h in((0,.64,1.28,.09),(0,-.64,1.36,.10),(-.60,0,.09,1.3),(.60,0,.09,1.3),(0,0,.05,1.2),(0,.06,1.2,.05))]
        r=random.Random(1);hs=mat('whouse'+win,(.95,.90,.85) if win=='day' else (.22,.08,.20),.9,emit=.1);[box((wx-.42+.21*i,1.955,1.25+.10*r.random()),(.20,.02,.30+.2*r.random()),hs,None,0) for i in range(5)]
        cu=mat('curt',(.80,.20,.12),.95);[box((wx+d*(.72+.09*i),1.90-.03*(i%2),1.72),(.10,.08,1.65),cu,None,.035) for d in(-1,1) for i in range(3)];cyl((wx,1.88,2.58),.03,2.2,mat('rod',(.35,.18,.07)),None,(0,pi/2,0));light((wx+.1,1.7,1.8),(-.5,-1.2,.4),130*key,1.1,sk[0] if win!='day' else (1,.93,.80))
    light((-1.6,-2.6,3.1),(0,0,.9),170*key,1.6,(1,.88,.72));light((1.9,-2.8,2.0),(0,0,.9),70*key,1.8,(.82,.86,1))
def frame(x,z,w=.5,h=.6,y=1.95,c=(.50,.26,.10),back_=(.93,.88,.76)): box((x,y,z),(w,.06,h),mat('fr%.2f'%c[0],c,.6),None,.02);return box((x,y-.03,z),(w-.10,.03,h-.10),mat('pp%.2f'%back_[0],back_,.9),None,.005)
def armchair(x=0,y=.45,rz=0,c=(.10,.34,.30)):
    e=emp((x,y,0),None,(0,0,rz));m=mat('sofa%.2f'%c[0],c,.95);box((0,0,.24),(.92,.80,.30),m,e,.09);box((0,.36,.70),(.98,.24,1.10),m,e,.11);[box((.50*d,-.03,.40),(.22,.84,.56),m,e,.09) for d in(-1,1)];box((0,-.05,.42),(.72,.66,.12),mat('sofb',tuple(q*1.35 for q in c),.95),e,.05);return e
def table(x=0,y=0,w=1.,d=.6,h=.62,c=(.50,.26,.10)):
    m=mat('tab',c,.55);box((x,y,h),(w,d,.07),m,None,.025);[box((x+a*(w/2-.07),y+b*(d/2-.07),h/2),(.08,.08,h),m,None,.015) for a in(-1,1) for b in(-1,1)]
def chair(x,y,rz=0,c=(.70,.18,.10)): e=emp((x,y,0),None,(0,0,rz));m=mat('chr%.2f'%c[0],c,.6);box((0,0,.34),(.44,.44,.06),m,e,.02);box((0,.20,.66),(.44,.05,.58),m,e,.02);[box((.18*a,.18*b,.17),(.05,.05,.34),m,e,.01) for a in(-1,1) for b in(-1,1)];return e
def mug(p=None,loc=(0,0,0),c=(.12,.45,.70)): e=emp(loc,p);m=mat('mug%.2f'%c[0],c,.35);cyl((0,0,0),.07,.15,m,e,bev=.01);cyl((0,0,.07),.058,.02,mat('coc',(.22,.09,.03),.4),e);tor((.085,0,0),.042,.014,m,e,(pi/2,0,0));return e
def pier(mood='dusk'):
    """wooden pier on the sea"""
    Q={'dusk':((.36,.14,.42),(1,.40,.14),(1,.56,.28),2.8,(.55,.18,.20)),'day':((.12,.45,.95),(.66,.86,1),(1,.94,.84),3.0,(.03,.32,.52)),'rain':((.16,.20,.28),(.34,.38,.45),(.72,.80,.95),1.3,(.07,.13,.20)),'snow':((.52,.62,.78),(.82,.88,.96),(.90,.94,1),2.0,(.18,.32,.45)),'dawn':((.45,.55,.85),(1,.72,.50),(1,.80,.55),2.8,(.35,.38,.52))}[mood]
    tone(Q[0],.85,Q[1]);sun((1.05,.25,.55) if mood!='day' else (.9,.25,-.6),Q[3],Q[2]);box((0,40,-.75),(200,90,.1),mat('sea'+mood,Q[4],.12,noise=0),None,0)
    if mood in('dusk','dawn'): sph((.9,70,5.5 if mood=='dusk' else 4.),4.6,mat('sunb',(1,.70,.25),.9,emit=3.4),seg=40);[box((.9+.3*sin(i*2),26-3.2*i,-.68),(2.7-.28*i,.35,.02),mat('gl',(1,.60,.25),.6,emit=1.3),None,0) for i in range(8)]
    c={'snow':(.90,.93,.98)}.get(mood,(.46,.25,.12));[box((0,-2.4+.30*j,-.03),(2.9,.28,.07),mat('pl%d%s'%(j%3,mood),tuple(q*(1,.86,1.10)[j%3] for q in c),.8),None,.012) for j in range(20)];[(cyl((1.35*d,-1.2+1.7*i,.05),.09,1.0,mat('post',(.30,.15,.07),.9),v=14),sph((1.35*d,-1.2+1.7*i,.56),(.10,.10,.05),mat('postt',WHITE,.9),seg=14)) for d in(-1,1) for i in range(3)]
    if mood!='rain': cc={'dusk':(1,.55,.45),'dawn':(1,.80,.72)}.get(mood,(.97,.97,.98));cloud(-5,45,13,2.6,cc);cloud(6,50,17,3,cc)
    light((0,-3.2,2.2),(0,0,.9),75 if mood!='rain' else 45,2.2,(1,.85,.75) if mood in('dusk','dawn') else (.9,.95,1))
def bench(y=.35): m=mat('benm',(.60,.32,.12),.7);box((0,y,.36),(1.9,.46,.07),m,None,.02);[box((0,y+.22,.56+.17*i),(1.9,.05,.13),m,None,.02) for i in(0,1)];[box((.8*d,y,.17),(.08,.40,.34),mat('benl',(.10,.12,.14),.5),None,.02) for d in(-1,1)]
def rod(p,loc=(0,0,0),rot=(0,0,0)): e=emp(loc,p,rot);tube([(0,0,-.1),(0,-.7,.55),(0,-1.5,.95)],.014,mat('rodm',(.25,.12,.05),.6),e);tube([(0,-1.5,.95),(0,-1.52,.2),(0,-1.52,-1.3)],.003,mat('line',WHITE),e);return e
# ---------- cast
def captain(loc=(0,0,0),rz=0,hat=True,**k): return P(loc,rz,1.,**dict(dict(skin=(.86,.52,.33),top=(.07,.24,.62),stripe=(.93,.92,.88),pants=(.62,.38,.16),shoes=(.88,.14,.06),hair=(.42,.13,.035),cut='mop',hat='paper' if hat else None),**k))
def grandpa(loc=(0,0,0),rz=0,**k): return P(loc,rz,1.12,**dict(dict(skin=(.84,.50,.34),top=(.88,.78,.56),coat=(.10,.38,.20),pants=(.22,.15,.10),shoes=(.10,.05,.03),hair=(.86,.86,.88),cut='side',beard=(.90,.90,.92),glasses=True,tall=.10),**k))
def mom(loc=(0,0,0),rz=0,**k): return P(loc,rz,1.10,**dict(dict(skin=(.86,.52,.33),top=(.92,.62,.10),skirt=(.10,.42,.44),pants=(.86,.52,.33),shoes=(.10,.30,.32),hair=(.36,.10,.03),cut='long',tall=.10),**k))
def greg(loc=(0,0,0),rz=0,**k): return P(loc,rz,.98,**dict(dict(skin=(.90,.62,.46),top=(.42,.44,.48),pants=(.20,.22,.28),shoes=(.75,.75,.75),hair=(.62,.42,.14),cut='short'),**k))
def folk(i,loc=(0,0,0),rz=0,**k):
    F=[dict(skin=(.42,.21,.11),top=(.80,.14,.10),pants=(.08,.10,.18),hair=(.02,.015,.012),cut='curl',tall=.14),dict(skin=(.88,.58,.42),top=(.45,.20,.55),skirt=(.30,.12,.40),hair=(.80,.55,.18),cut='bun',tall=.10),dict(skin=(.80,.48,.30),top=(.08,.10,.20),tie=(.80,.10,.08),pants=(.08,.10,.20),hair=(.05,.03,.02),cut='short',hat='top',tall=.16),
       dict(skin=(.60,.33,.18),top=(.10,.58,.50),pants=(.85,.80,.70),hair=(.03,.02,.02),cut='long',tall=.05),dict(skin=(.90,.60,.45),top=(.98,.55,.10),pants=(.12,.30,.45),hair=(.75,.20,.05),cut='spike'),dict(skin=(.38,.19,.10),top=(.95,.80,.20),pants=(.30,.12,.35),hair=(.03,.02,.02),cut='bun'),dict(skin=(.86,.54,.38),top=(.20,.50,.85),pants=(.55,.50,.45),hair=(.40,.38,.36),cut='short',belly=.10,tall=.12)]
    return P(loc,rz,1.12 if F[i].get('tall') else .95,**dict(F[i],**k))
