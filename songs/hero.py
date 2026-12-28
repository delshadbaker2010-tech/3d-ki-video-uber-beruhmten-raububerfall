"""music video cast and stages on top of ../lib.py: Hero (hooded rapper with IK arms, fingers, lip sync), birds, city, peak, studio, cell, forest"""
import os,sys;sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import lib,bpy,random,math
from lib import *
from mathutils import Matrix,Quaternion
FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts/Anton.ttf')
SKIN=(.50,.25,.135)
TH={}
TH0=dict(sky=(.055,.010,.050),sky2=(.20,.018,.055),neon=(1,.03,.04),neon2=(.10,.35,1),rim=(1,.06,.10),rim2=(.15,.45,1),key=(1,.72,.50),glow=(1,.05,.12),deck=(.030,.012,.020),velvet=(.30,.004,.012),win=((1,.42,.12),(1,.16,.10),(.35,.55,1)),wall=(.05,.012,.016),peak=((.24,.045,.085),(.80,.22,.16)),flag=(.85,.02,.03),accent=(1,.45,.08))
TH.update(TH0)
def setup(w=1280,h=720,samples=8):
    lib.reset();s=lib.S;s.render.resolution_x=w;s.render.resolution_y=h;s.cycles.samples=samples;s.cycles.max_bounces=4;s.cycles.transparent_max_bounces=24;s.cycles.sample_clamp_indirect=2;return s
def word(s,loc,size,m,p=None,rot=(pi/2,0,0),ext=.02,ax='CENTER'):
    c=bpy.data.curves.new('x','FONT');c.body=s;c.size=size;c.extrude=ext;c.bevel_depth=min(.008,ext*.2);c.align_x=ax;c.align_y='CENTER';c.font=bpy.data.fonts.load(FONT,check_existing=True)
    o=bpy.data.objects.new('x',c);lib.S.collection.objects.link(o);c.materials.append(m);o.location=loc;o.rotation_euler=rot;o.parent=p;return o
def mesh(v,f,m,p=None,smooth=False,name='m'):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update()
    for x in(m if isinstance(m,(list,tuple)) else [m]): me.materials.append(x)
    for q in me.polygons: q.use_smooth=smooth
    o=bpy.data.objects.new(name,me);lib.S.collection.objects.link(o);o.parent=p;return o
def show(o,v):
    """hide or show an object with everything below it"""
    o.hide_render=not v
    for c in o.children_recursive: c.hide_render=not v
def clamp(x,a=0.,b=1.): return max(a,min(b,x))
def back(x): x=clamp(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2      # overshoot
def seg(t,a,b): return ease((t-a)/(b-a))
VIS=dict(a=(1,.95),ɑ=(1,.95),ɐ=(.8,.9),ɛ=(.62,1.05),ə=(.42,.9),ɜ=(.55,.9),e=(.45,1.1),i=(.28,1.2),ɪ=(.36,1.1),y=(.3,.55),ʏ=(.32,.6),ø=(.42,.6),œ=(.5,.65),o=(.5,.55),ɔ=(.7,.7),u=(.3,.5),ʊ=(.36,.55),m=(0,.95),b=(0,.95),p=(0,.95),f=(.1,1),v=(.12,1),ʃ=(.24,.65),ː=None)
class Hero:
    U,F_=.29,.27
    def __init__(s,loc=(0,0,0),rz=0,scale=1,jacket=(.012,.05,.36),hood=(.80,.66,.44),skin=SKIN,hat='hood',pend='FREI',seed=0,pants=(.015,.015,.02),hair=(.012,.007,.005),beard=0,fur=None,cool=0,body='puffer',strings=1,tash=0):
        s.cool=cool;s.beard=beard
        s.loc=loc;s.r=emp(loc,None,(0,0,rz));s.r.scale=(scale,)*3;s.ph=seed*1.7;k=str(seed)
        J=s.J=mat('jk'+k,jacket,.36);HO=s.HO=mat('ho'+k,hood,.85);SK=s.SK=mat('sk'+k,skin,.48,sss=.05);PA=mat('pa'+k,pants,.7);SH=mat('shw',(.85,.85,.88),.4);SO=mat('sole',(.6,.04,.04),.5);G=s.G=mat('goldc',(1,.62,.16),.18,1);DK=mat('dk',(.01,.01,.012),.4);HA=mat('hair'+k,hair,.5)
        B=s.b=emp((0,0,.56),s.r);s.leg=[];s.knee=[]
        for d in(-1,1):
            L=emp((.13*d,0,0),s.r);L.location.z=.56;s.leg.append(L);cap((0,0,0),(0,0,-.22),.108,PA,L);K=emp((0,0,-.22),L);s.knee.append(K);cap((0,0,0),(0,0,-.2),.098,PA,K)
            tor((0,0,-.21),.085,.03,PA,K);sph((0,-.05,-.265),(.105,.175,.075),SH,K);box((0,-.05,-.31),(.2,.34,.045),SO,K,bev=.02)
        if body=='puffer':       # stacked soft rings
            for z,rx,ry,h in((.02,.255,.215,.085),(.13,.285,.24,.09),(.25,.30,.25,.092),(.37,.30,.245,.09),(.48,.27,.22,.085)): sph((0,0,z),(rx,ry,h),J,B,seg=40)
            sph((0,0,.24),(.278,.232,.36),J,B)
        else:                    # smooth cotton: hoodie, shirt, tank top
            J=s.J=mat('jk'+k,jacket,.8);lathe([(.20,-.09),(.262,-.06),(.272,.05),(.285,.20),(.298,.34),(.275,.46),(.20,.545),(.12,.58)],J,B,sy=.84)
        if hood: tor((0,0,.575),.155,.062 if body not in('tee','tank') else .030,HO if body!='tank' else J,B,(-.10,0,0)).scale=(1.12,1,1)
        if body in('puffer','hoodie'): tor((0,0,-.045),.215,.04,DK if body=='puffer' else J,B).scale=(1.08,.92,1)
        if body=='puffer': cap((0,-.236,.05),(0,-.232,.44),.011,mat('zip',(.7,.7,.75),.25,1),B)
        for d in(-1,1) if body in('puffer','hoodie') else (): cap((.075*d,-.20,.54),(.085*d,-.262,.34),.011,HO,B);sph((.085*d,-.263,.33),(.017,.017,.03),mat('zip'),B,seg=12)
        # chain with pendant
        if pend:
            C=s.chain=emp((0,0,0),B);n=30
            for i in range(n+1):
                a=(i/n-.5)*2;x=.165*math.sin(a*1.75)/math.sin(1.75)*1.0;z=.235+.31*abs(a)**1.7;y=-.268+.12*abs(a)**2.6
                o=tor((x,y,z),.0165,.0062,G,C,(pi/2 if i%2 else .3,(0 if i%2 else pi/2),a*1.1));o.scale=(1,1.25,1)
            P=s.pd=emp((0,-.295,.145),C);cyl((0,0,0),.092,.024,G,P,(pi/2,0,0),bev=.004);cyl((0,-.008,0),.078,.016,DK,P,(pi/2,0,0));word(pend,(0,-.019,0),.082,mat('goldt',(1,.70,.25),.4,emit=1.3),P,ext=.003)
        # arms (IK, see reach)
        s.sh=[];s.el=[];s.hand=[];s.fin=[]
        for i,d in enumerate((-1,1)):
            A=emp((.275*d,0,.45),B);s.sh.append(A);sph((0,0,-.01),(.115,.11,.11),J if body!='tank' else SK,A)
            if body!='puffer':
                U_=SK if body=='tank' else J;W_=SK if body in('tank','tee') else J;cap((0,0,0),(0,0,-s.U),.088 if body!='tank' else .080,U_,A)
                if body=='tee': tor((0,0,-.20),.085,.018,J,A)
            for j,z in enumerate((-.09,-.18,-.265) if body=='puffer' else ()): sph((0,0,z),(.095-.004*j,.093-.004*j,.074),J,A,seg=28)
            E=emp((0,0,-s.U),A);s.el.append(E)
            if body!='puffer': cap((0,0,0),(0,0,-.21),.076 if W_ is J else .066,W_,E)
            for j,z in enumerate((-.02,-.10,-.175) if body=='puffer' else ()): sph((0,0,z),(.084-.004*j,.084-.004*j,.068),J,E,seg=28)
            (tor((0,0,-.215),.055,.022,DK if body=='puffer' else J,E) if body in('puffer','hoodie') else None);H=emp((0,0,-s.F_),E);s.hand.append(H);sph((0,0,-.015),(.062,.036,.062),SK,H);FF=[]
            for q in range(4):
                R=emp((-.042+.028*q,0,-.062),H);cap((0,0,0),(0,0,-.040),.0165,SK,R);M=emp((0,0,-.040),R);cap((0,0,0),(0,0,-.034),.0155,SK,M);FF.append((R,M))
            T=emp((-.055*d*-1 if 0 else -.05*d,0,-.012),H,(0,.7*d,0));cap((0,0,0),(0,0,-.042),.019,SK,T);M=emp((0,0,-.042),T);cap((0,0,0),(0,0,-.026),.017,SK,M);FF.append((T,M));s.fin.append(FF)
        # head
        H=s.h=emp((0,-.01,.60),B);cyl((0,0,0),.085,.16,SK,H);h0=.385
        sph((0,-.02,h0),(.375,.345,.365),SK,H,seg=48);sph((0,-.08,h0-.16),(.27,.26,.19),SK,H,seg=40);sph((0,-.378,h0-.065),(.042,.045,.036),SK,H)
        if hat=='hood': s._hood(H,HO,h0)
        elif hat=='cap':
            sph((0,.02,h0+.06),(.395,.375,.345),HA,H,seg=40);sph((0,.0,h0+.15),(.41,.39,.28),HO,H,seg=40);sph((0,-.34,h0+.19),(.27,.22,.025),HO,H,rot=(.12,0,0));[sph((.375*d,-.02,h0-.03),(.05,.07,.09),SK,H) for d in(-1,1)]
        elif hat=='beanie':
            sph((0,.02,h0+.04),(.39,.37,.34),HA,H,seg=40);sph((0,.03,h0+.13),(.40,.385,.30),HO,H,seg=40);tor((0,.01,h0+.165),.375,.052,HO,H,(.08,0,0)).scale=(1.04,1,1);[sph((.375*d,-.02,h0-.03),(.05,.07,.09),SK,H) for d in(-1,1)]
        elif hat in('slick','long','durag','bandana','bald','fade'):
            [sph((.375*d,.0,h0-.03),(.05,.07,.09),SK,H) for d in(-1,1)]
            if hat=='slick':     # short sides, combed back on top
                s._cap(H,HA,h0);[tube([(x,-.285+.2*x*x,h0+.255),(x*1.05,-.22,h0+.385),(x*1.1,.0,h0+.42),(x*1.0,.22,h0+.33)],.058,HA,H) for x in(-.20,-.10,0,.10,.20)]
            if hat=='fade': s._cap(H,HA,h0);r=random.Random(seed);[sph((r.uniform(-.24,.24),r.uniform(-.22,.12),h0+.335+r.uniform(-.02,.02)),r.uniform(.05,.075),HA,H,seg=14) for _ in range(34)]
            if hat=='long':      # shoulder-length wavy hair with a centre parting
                sph((0,.055,h0+.055),(.400,.355,.355),HA,H,seg=40)
                for d in(-1,1):
                    for q,(y,x,r_,e) in enumerate(((-.235,.17,.065,-.02),(-.17,.27,.080,.02),(-.06,.33,.090,.03),(.08,.34,.10,.02),(.20,.27,.11,0),(.28,.12,.11,0))):
                        tube([(.03*d,y*.55,h0+.385),(x*.85*d,y,h0+.30),((x+.10)*d,y+.02,h0+.05),((x+.055+e)*d,y+.03,h0-.20),((x+.11+e)*d,y+.03,h0-.42),((x+.05)*d,y+.02,h0-.56)],r_,HA,H)
            if hat=='durag':
                s._shell(H,HO,h0,lambda x,y,z:z>.42 if y<-.3 else z>.42-(y+.3)*1.1,.020);tube([(-.33,-.13,h0+.13),(-.2,-.30,h0+.155),(0,-.352,h0+.165),(.2,-.30,h0+.155),(.33,-.13,h0+.13)],.020,HO,H);[tube([(.05*d,.33,h0),(.10*d,.42,h0-.12),(.13*d,.40,h0-.34)],.030,HO,H) for d in(-1,1)]
            if hat=='bandana':   # folded band with the knot in front
                tube([(.375*cos(a),-.02+.345*sin(a),h0+.215-.05*sin(a)*-1*-1) for a in[2*pi*i/24 for i in range(25)]],.052,HO,H);tube([(.355*cos(a),-.02+.327*sin(a),h0+.262-.05*sin(a)) for a in[2*pi*i/24 for i in range(25)]],.045,HO,H);sph((0,-.395,h0+.275),(.055,.045,.050),HO,H)
                [tube([(.02*d,-.41,h0+.285),(.09*d,-.44,h0+.36),(.17*d,-.42,h0+.37)],.027,HO,H) for d in(-1,1)];[sph((.375*cos(a)*1.0,-.02+.345*sin(a)-.045,h0+.225-.05*sin(a)),.012,mat('dotw',(.85,.85,.85),.6),H,seg=8) for a in[pi*1.08+pi*.84*i/11 for i in range(12)]]
        elif hat=='buzz':       # very short hair with a sharp hairline
            s._cap(H,HA,h0);[sph((.375*d,.0,h0-.03),(.05,.07,.09),SK,H) for d in(-1,1)]
        else:
            sph((0,.06,h0+.06),(.395,.35,.36),HA,H,seg=40);r=random.Random(seed);[sph((r.uniform(-.3,.3),-.16+r.uniform(-.05,.3),h0+.33+r.uniform(-.05,.03)),r.uniform(.08,.12),HA,H,seg=16) for _ in range(26)];[sph((.375*d,-.02,h0-.03),(.05,.07,.09),SK,H) for d in(-1,1)]
        if hat=='hood':
            r=random.Random(5);[sph((-.17+.057*i,-.285+.018*abs(i-3),h0+.235-.016*abs(i-3)+r.uniform(-.012,.012)),(.045,.04,.05),HA,H,seg=16) for i in range(7)]
        if beard: s._beard(H,mat('beard'+k,tuple(c*1.0 for c in hair),.75,noise=60),h0)
        if tash: [tube([(.012*d,-.362,h0-.128),(.055*d,-.358,h0-.130),(.098*d,-.335,h0-.150),(.118*d,-.318,h0-.19)],.0125,mat('beard'+k,hair,.75),H) for d in(-1,1)]
        if tash>1: sph((0,-.31,h0-.30),(.055,.035,.045),mat('beard'+k,hair,.75),H)
        if fur:
            r=random.Random(2);fm=mat('fur'+k,fur,.95,noise=40)
            for i in range(34): a=-1.25*pi+1.5*pi*i/33+pi*.0;sph((.215*cos(a-pi*.0+pi*1.0)*-1,.03+.175*sin(a+pi*1.5+pi*.5)*1.0,.555+r.uniform(-.015,.015)),r.uniform(.055,.075),fm,B,seg=14)
        s.eye=[];s.pup=[];s.lid=[];s.br=[];ye=-.305
        for d in(-1,1):
            e=emp((.128*d,ye,h0+.045),H);s.eye.append(e);sph((0,0,0),(.092,.068,.104),mat('eyew',(.93,.93,.93),.12),e);P=emp((0,0,0),e);s.pup.append(P)
            sph((-.010*d,-.050,0),(.052,.024,.058),mat('iris',(.10,.04,.012),.15),P);sph((-.010*d,-.063,0),(.031,.015,.036),mat('pup',(.004,)*3,.05),P);sph((-.010*d+.016,-.076,.022),.011,mat('glint',(1,1,1),.2,emit=2),P,seg=12)
            l=lathe([(.106*cos(a*pi/20),.106*sin(a*pi/20)) for a in range(0,10)]+[(.004,.106)],SK,e,28,True,.76);l.data.polygons[0].flip();s.lid.append(l)
            b=emp((.132*d,ye-.052,h0+.185),H);s.br.append(b);tube([(-.068*d,0,-.006),(-.01*d,-.012,.010),(.066*d,.026,-.004)],.0165,HA,b)
        # mouth: dark opening, teeth and tongue inside a lip ring, all scaled by lips()
        M=s.m=emp((0,-.330 if not beard else -.352,h0-.195),H,(.18,0,0));LP=mat('lip'+k,tuple(c*.62 for c in skin),.45);s.mi=emp((0,0,0),M);s.ring=tor((0,0,0),.06,.0125,LP,s.mi,(pi/2,0,0));sph((0,.012,0),(.060,.024,.060),mat('mdk',(.05,.006,.006),.6),s.mi)
        s.teeth=sph((0,-.002,.032),(.045,.018,.020),mat('teeth',(.93,.91,.86),.25),s.mi);s.tong=sph((0,-.004,-.036),(.034,.018,.018),mat('tong',(.55,.10,.09),.5),s.mi)
        s.smile=tube([(-.092,.03,.028),(-.045,-.006,-.008),(.045,-.006,-.008),(.092,.03,.028)],.0125,LP,M);s.frown=tube([(-.07,.018,-.022),(-.03,-.002,.006),(.03,-.002,.006),(.07,.018,-.022)],.0125,LP,M)
        s.kw={};s.pose()
    def _shell(s,H,m,h0,keep,off=.012,c=(0,-.02,0),R=(.375,.345,.365),n=96,q=64):
        """thin layer on the head where keep(x,y,z) of the unit sphere is true (y<0 = face)"""
        V=[];F=[];ix={}
        def vid(a,b):
            b%=n
            if (a,b) not in ix:
                t=pi*a/q;p=2*pi*b/n;u=(sin(t)*cos(p),sin(t)*sin(p),cos(t));ix[a,b]=len(V);V.append(tuple(c[i]+(h0 if i==2 else 0)+u[i]*(R[i]+off) for i in range(3)))
            return ix[a,b]
        for a in range(q):
            for b in range(n):
                t=pi*(a+.5)/q;p=2*pi*(b+.5)/n
                if keep(sin(t)*cos(p),sin(t)*sin(p),cos(t)): F.append((vid(a,b),vid(a+1,b),vid(a+1,b+1),vid(a,b+1)))
        o=mesh(V,F,m,H,True,'shell');w=o.modifiers.new('w','SMOOTH');w.factor=.5;w.iterations=10;x=o.modifiers.new('s','SOLIDIFY');x.thickness=.026;x.offset=0;return o
    def _cap(s,H,m,h0): s._shell(H,m,h0,lambda x,y,z:(z>.60+.10*abs(x) if y<-.50 else z>.66-(y+.50)*2.2 if y<-.28 else z>.10-.55*(y+.28)) or(-.50<y<-.22 and abs(x)>.80 and z>-.05),.014)
    def _beard(s,H,m,h0):
        def g(x,y,z):
            X=abs(x)
            if y>-.06: return False
            if X>.80 and y<-.18 and -.35<z<.02: return True                       # sideburns
            if X<.16 and -.62<z<-.50: return False                               # mouth
            return z<-.47+.95*max(0,X-.42)**1.5+.02*sin(x*23) or (X<.33 and -.50<z<-.385-.25*X)
        s._shell(H,m,h0,g,.014 if s.beard>.6 else .006,n=140,q=100)
        if s.beard>.6: sph((0,-.125,h0-.245-.05*(s.beard>1)),(.215,.215,.125+.05*(s.beard>1)),m,H,seg=40)
        for d in(-1,1): tube([(.012*d,-.362,h0-.128),(.055*d,-.358,h0-.130),(.098*d,-.335,h0-.158),(.118*d,-.318,h0-.215)],.0165,m,H)
    def shades(s,loc=(0,0,0)):
        """black sunglasses, returns the parent to animate"""
        if TH.get('round'):
            g=emp(loc,s.h);G=mat('goldc',(1,.62,.16),.18,1);L=mat('shc',TH['round'],.08,emit=.15)
            for d in(-1,1): cyl((.135*d,-.395,.430),.105,.018,L,g,(pi/2,0,0));tor((.135*d,-.40,.430),.108,.010,G,g,(pi/2,0,0));cap((.24*d,-.385,.455),(.385*d,-.02,.45),.010,G,g)
            cap((-.035,-.402,.44),(.035,-.402,.44),.010,G,g);return g
        g=emp(loc,s.h);bk=mat('shd',(.004,.004,.006),.06);bk.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.10;G=mat('goldc',(1,.62,.16),.18,1)
        for d in(-1,1): box((.135*d,-.40,.425),(.225,.035,.205),bk,g,bev=.07);cap((.24*d,-.385,.455),(.385*d,-.02,.45),.012,G,g)
        cap((-.05,-.402,.465),(.05,-.402,.465),.013,G,g);return g
    def _hood(s,H,m,h0):
        rx,ry,rz=.445,.43,.44;c=(0,.035,h0+.01);fx,fz=.60,.66;V=[];F=[];n,q=64,40
        for a in range(q+1):       # polar rings around the face axis -y, starting at the rim
            for b in range(n):
                p=2*pi*b/n;t0=.80 if 1 else 0;t0=.76+.05*cos(2*p)*-1;t=t0+(pi-t0)*a/q;x=sin(t)*cos(p);z=sin(t)*sin(p);y=-cos(t)
                peak=1+.05*max(0,z)*max(0,-y+.3);V.append((c[0]+rx*x*peak,c[1]+ry*y,c[2]+rz*z*peak-.06*max(0,-z)*max(0,y+.4)))
        for a in range(q):
            for b in range(n): F.append((a*n+b,a*n+(b+1)%n,(a+1)*n+(b+1)%n,(a+1)*n+b))
        o=mesh(V,F,m,H,True,'hood');x=o.modifiers.new('s','SOLIDIFY');x.thickness=.035;x.offset=0
        rim=[V[b] for b in range(n)]+[V[0]];tube([(v[0],v[1]-.004,v[2]) for v in rim],.034,m,H);sph((0,.10,h0-.27),(.30,.26,.16),m,H,seg=32)
    # ---- posing
    def reach(s,i,tgt,pole=None,twist=0,wrist=0):
        """hand i (0 = left in picture, 1 = right) to tgt, in body space (x right, -y front, z up, origin at the hips)"""
        d=(-1,1)[i];A=Vector((.275*d,0,.45));t=Vector(tgt)-A;L=min(t.length,s.U+s.F_-.004);t=t.normalized()*max(L,.12);L=t.length
        p=Vector(pole or (d*.8,.35,-1));p=(p-t.normalized()*p.dot(t.normalized())).normalized();ca=(s.U**2+L*L-s.F_**2)/(2*s.U*L);ca=clamp(ca,-1,1);E=t.normalized()*s.U*ca+p*s.U*math.sqrt(1-ca*ca)
        qa=E.to_track_quat('-Z','Y');s.sh[i].rotation_mode=s.el[i].rotation_mode='QUATERNION';s.sh[i].rotation_quaternion=qa
        f=(t-E);qf=f.to_track_quat('-Z','Y')@Quaternion((0,0,1),twist);s.el[i].rotation_quaternion=qa.inverted()@qf;s.hand[i].rotation_euler=(wrist,0,0)
    def grip(s,i,k):
        c={'fist':[1.45]*4+[.9],'open':[.10,.05,.05,.12,0],'relax':[.5,.55,.6,.65,.25],'point':[1.45,1.45,1.45,.05,.9] if i==0 else [.05,1.45,1.45,1.45,.9],'thumb':[1.5]*4+[-.45],'grip':[1.05]*4+[.6],'claw':[.7]*4+[.3]}[k];spread=.16 if k=='open' else 0
        for q,((R,M),a) in enumerate(zip(s.fin[i],c)):
            if q<4:R.rotation_euler=(-a,(q-1.5)*-spread*-1,0);M.rotation_euler=(-a*1.05,0,0)
            else: d=(-1,1)[i];R.rotation_euler=(-a*.9,.7*d if a>-.2 else 1.5*d,0);M.rotation_euler=(-max(0,a)*.8,0,0)
    def pose(s,la=(-.36,-.05,-.06),ra=(.36,-.05,-.06),lh='relax',rh='relax',lt=0,rt=0,lp=None,rp=None,lw=0,rw=0,head=(0,0,0),lean=0,side=0,turn=0,brow=0,browz=0,look=(0,0),lid=.0,bob=0,rest='smile'):
        """la/ra hand targets in body space, brow>0 = angry, lid 0 open .. 1 closed, look (-1..1,-1..1)"""
        s.reach(0,la,lp,lt,lw);s.reach(1,ra,rp,rt,rw);s.grip(0,lh);s.grip(1,rh);s.h.rotation_euler=head;s.b.rotation_euler=(lean,side,turn);s.b.location.z=.56+bob
        for b,d in zip(s.br,(-1,1)): b.rotation_euler=(0,-(.65*brow+.08*(s.cool>0))*d,0);b.location.z=.385+.185+browz-.02*max(0,brow)-.045*(s.cool>0)
        for p in s.pup: p.location=(clamp(look[0],-1,1)*.034,0,clamp(look[1],-1,1)*.036)
        s.L=max(lid,s.cool);s.rest=rest
    def lips(s,o,w=1.):
        op=o>.07;s.mi.scale=(w*(.95+.12*o),1,max(.05,o*1.02));show(s.mi,op);s.smile.hide_render=op or s.rest!='smile';s.frown.hide_render=op or s.rest!='frown'
    def alive(s,t,beat=None,amt=1.):
        """breathing, blink, head nod on the beat (beat = seconds per beat)"""
        h=s.ph;s.b.location.z+=.006*sin(t*3+h);r=s.h.rotation_euler;r.y+=.03*sin(t*1.7+h)*amt;r.z+=.04*sin(t*1.2+h*2)*amt
        if beat: x=(t/beat)%1;n=math.exp(-x*3.2)*min(1,x*12);r.x+=.13*n*amt;s.b.location.z-=.024*n*amt;s.b.rotation_euler.y+=.03*amt*(1 if int(t/beat)%2 else -1)*n
        b=(t+h*.7+.9)%2.3;L=1 if b<.10 else s.L
        for l in s.lid: l.rotation_euler.x=-1.12+L*1.72
    def wide(s,k=1.12):
        for e in s.eye: e.scale=(k,1,k)
    def walk(s,t,f=1.6,amp=.5):
        a=sin(2*pi*f*t)
        for i,d in((0,1),(1,-1)): s.leg[i].rotation_euler.x=d*a*amp;s.knee[i].rotation_euler.x=.75*amp*max(0,-d*cos(2*pi*f*t))*-1*-1
        s.b.location.z+=.022*abs(cos(2*pi*f*t));return a
    def sit(s,k=1.45):
        for i in(0,1): s.leg[i].rotation_euler.x=-k;s.knee[i].rotation_euler.x=k
def sing(ph,T):
    """mouth opening and width at song time T from the phoneme list"""
    def at(x):
        last=(0,1)
        for c,a,b in ph:
            if c!='ː': v=VIS.get(c,(.22,.95))
            else: v=last
            if a<=x<b: return v
            last=v
        return (0,1)
    S_=[at(T+d) for d in(-.03,-.005,.02,.045)];return sum(x[0] for x in S_)/4,sum(x[1] for x in S_)/4
# ---------------------------------------------------------------- props
def bird(p=None,s=1.,e=5.):
    m=mat('birdm',(1,.50,.07),.4,emit=e);r=emp((0,0,0),p);r.scale=(s,)*3
    mesh([(0,-.16,.01),(.035,0,.03),(0,.17,.0),(-.035,0,.03),(0,-.01,-.035),(.07,.27,.01),(-.07,.27,.01)],[(0,1,3),(1,2,3),(0,4,1),(0,3,4),(1,4,2),(3,2,4),(2,5,6)],m,r);W=[]
    for d in(-1,1):
        w=emp((.02*d,0,.02),r);W.append(w);mesh([(0,-.07,0),(.17*d,-.06,.012),(.36*d,.07,0),(.15*d,.06,0),(0,.08,0)],[(0,1,3,4),(1,2,3)],m,w)
    r['i']=random.random()*6;return r,W
def fly(b,pos,t,to=None,f=5.):
    r,W=b;r.location=pos
    if to is not None:
        d=Vector(to)-Vector(pos)
        if d.length>1e-5:r.rotation_mode='QUATERNION';r.rotation_quaternion=d.to_track_quat('-Y','Z')
    a=sin(2*pi*f*t+r['i'])*.75+.15;W[0].rotation_euler.y=a;W[1].rotation_euler.y=-a
def path(b,fn,t,f=5.): fly(b,fn(t),t,fn(t+.03),f)
def windows(boxes,seed=1,dens=.34,face=1):
    """all lit windows of a skyline as three meshes (three colours), facing the camera (-y)"""
    r=random.Random(seed);V=[[],[],[]];F=[[],[],[]]
    for x,y,z0,w,d,h in boxes:
        nx=max(2,int(w/.42));nz=max(3,int(h/.50))
        for i in range(nx):
            for j in range(nz):
                if r.random()>dens: continue
                k=r.choice((0,0,0,1,2));cx=x-w/2+(i+.5)*w/nx;cz=z0+(j+.6)*h/nz;a,b=w/nx*.24,h/nz*.20;y0=y-d/2-.02;v=V[k];n=len(v);v+=[(cx-a,y0,cz-b),(cx+a,y0,cz-b),(cx+a,y0,cz+b),(cx-a,y0,cz+b)];F[k].append((n,n+1,n+2,n+3))
    for k,c in enumerate(TH['win']): 
        if F[k]: mesh(V[k],F[k],mat('win%d'%k,c,.5,emit=2.2))
def stars(n=160,R=60,seed=2,z=(3,40),y=(30,60)):
    r=random.Random(seed);V=[];F=[]
    for i in range(n):
        p=(r.uniform(-R,R),r.uniform(*y),r.uniform(*z));s=r.uniform(.05,.14);k=len(V);V+=[(p[0]-s,p[1],p[2]),(p[0],p[1],p[2]-s),(p[0]+s,p[1],p[2]),(p[0],p[1],p[2]+s)];F.append((k,k+1,k+2,k+3))
    mesh(V,F,mat('star',(1,.9,.8),.5,emit=3))
def moon(loc,r,c=(1,.80,.55),e=1.7): return sph(loc,r,mat('moon',c,.9,emit=e,noise=0),seg=48)
def neon(a,b,c=None,e=9,r=.028): 
    c=c or TH['neon']
    m=mat('ne%.2f%.2f%.2f'%c,c,.4,emit=e);return tube([a,b],r,m)
def rig(key=260,rim=420,fill=60,c1=None,c2=None,c3=None,at=(0,0,1.2)):
    c1=c1 or TH['key'];c2=c2 or TH['rim'];c3=c3 or TH['rim2']
    a=Vector(at);K=light(a+Vector((-1.9,-2.7,1.6)),a,key,1.5,c1);light(a+Vector((2.3,1.5,1.2)),a,rim,1.0,c2);light(a+Vector((-2.3,1.6,.8)),a,rim*.75,1.0,c3);light(a+Vector((2.2,-2.6,.2)),a,fill,2.,(.75,.55,1));return K
def city(seed=3,floor=True):
    world(TH['sky'],1.3,TH['sky2']);r=random.Random(seed);bx=[]
    for row,(y,n,h0,h1) in enumerate(((13,17,2.5,6.5),(20,20,5,11),(30,22,8,16))):
        for i in range(n):
            w=r.uniform(1.3,2.4)*(1+.35*row);h=r.uniform(h0,h1);x=(i-n/2+.5)*(1.75+.75*row)+r.uniform(-.3,.3);m=mat('bld%d'%row,tuple(x*q for x,q in zip(((.25,.25,.45),(.42,.5,.62),(.8,.9,.9))[row],TH['sky'])),.8);box((x,y,h/2-3.5),(w,1.6,h),m,bev=0);bx.append((x,y,-3.5,w,1.6,h))
    windows(bx,seed)
    if floor:
        box((0,2.0,-.06),(14,7.6,.12),mat('deck',TH['deck'],.22),bev=0);[box((0,-1.6+.62*i,.002),(14,.012,.006),mat('gap',(.004,.002,.003),.6),bev=0) for i in range(12)]
        for x in(-3.5,-1.95,1.95,3.5): box((x,5.3,1.5),(.13,.13,3.4),mat('post',(.02,.012,.02),.4));neon((x-.10,5.18,.05),(x-.10,5.18,3.1));neon((x+.10,5.18,.05),(x+.10,5.18,3.1))
        for z in(.55,1.0): cyl((0,5.3,z),.022,14,mat('rail',(.05,.03,.05),.3,1),None,(0,pi/2,0),12)
    light((0,8,3),(0,4,0),500,5,TH['glow']);rig()
def crag(x,y,z,w,h,seed,p=None):
    r=random.Random(seed);n,q=13,7;V=[(x,y,z+h)];F=[]
    for a in range(1,q+1):
        for b in range(n):
            t=a/q;ph=2*pi*b/n+.25*a;k=t**.92*w*(1+r.uniform(-.24,.24));V.append((x+k*cos(ph),y+k*sin(ph)*.8,z+h*(1-t)*(1+r.uniform(-.10,.10))))
    for b in range(n): F.append((0,1+b,1+(b+1)%n))
    for a in range(q-1):
        for b in range(n): i=1+a*n;F+=[(i+b,i+n+b,i+n+(b+1)%n),(i+b,i+n+(b+1)%n,i+(b+1)%n)]
    o=mesh(V,F,[mat('snow',(.80,.72,.80),.6),mat('rock',(.105,.075,.125),.85),mat('rock2',(.065,.045,.085),.9)],p)
    for f in o.data.polygons: c=f.center.z;f.material_index=0 if (c-z)/h>.60+r.uniform(-.13,.13) else r.choice((1,2))
    return o
def peak(night=False):
    if night: world((.012,.014,.07),1.6,(.06,.05,.16))
    else: world(TH['peak'][0],1.5,TH['peak'][1])
    for i,(x,y,w,h) in enumerate(((-11,17,6,7.5),(-5,22,6.5,10),(2.5,25,7,8.5),(9,19,6,9.5),(15,24,7,9),(-17,24,7,10),(5.5,14,3.6,4.6),(-7.5,12.5,3.6,4.0))): crag(x,y,-4,w,h,i+3)
    crag(0,.25,-3.3,2.7,3.36,40);box((0,.1,-.03),(1.5,1.2,.10),mat('snow'),bev=.05);stars(70 if not night else 260)
    if not night: moon((-9,40,12.5),2.0)
    light((-8,-3,9),(0,0,0),1900 if not night else 900,4,(1,.62,.45) if not night else (.45,.55,1));rig(200,330,50,c2=(1,.25,.2) if not night else (.4,.5,1),c3=(.5,.3,1))
def flag(txt,loc,p=None):
    r=emp(loc,p);cyl((0,0,.75),.016,1.9,mat('pole',(.75,.75,.8),.25,1),r,v=14);n,q=24,8;m=mat('flagm',TH['flag'],.6);o=mesh([(.02+.62*i/n,0,1.30+.36*j/q) for j in range(q+1) for i in range(n+1)],[(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(q) for i in range(n)],m,r,True)
    T=word(txt,(.33,-.05,1.48),.25,mat('white',(.9,.88,.84),.5),r,ext=.004)
    def up(t):
        for v in o.data.vertices: x=v.co.x-.02;v.co.y=.085*x/.62*sin(9*x-t*9)*1.3
        o.data.update();T.location.y=-.055+.04*sin(2.8-t*9);T.rotation_euler.z=.18*cos(2.8-t*9)
    return r,up
def micro(loc,p=None,rot=(0,0,0)):
    """studio microphone with shock mount and pop filter"""
    r=emp(loc,p,rot);S_=mat('msil',(.55,.55,.60),.25,1);D=mat('mblk',(.02,.02,.025),.4);cyl((0,0,-.14),.062,.20,D,r,bev=.01);cyl((0,0,.03),.066,.16,S_,r);sph((0,0,.11),(.066,.066,.05),S_,r)
    for z in range(9): tor((0,0,-.04+.018*z),.0665,.0045,D,r)
    tor((0,0,-.13),.115,.009,mat('goldc',(1,.62,.16),.18,1),r);[cyl((.09*cos(a),.09*sin(a),-.13),.004,.06,D,r,(0,pi/2,a),8) for a in(0,pi/2,pi,3*pi/2)];tube([(0,.06,-.22),(0,.12,-.45),(.1,.5,-.8),(.2,.9,-1.4)],.018,D,r)
    return r
def studio():
    world((.02,.006,.012),1.);W=mat('slat',(.035,.018,.020),.7);box((0,2.2,1.6),(9,.1,4.2),mat('wallst',TH['wall'],.8),bev=0)
    for i in range(44): box((-4.3+.2*i,2.08,1.6),(.095,.14,4.2),W,bev=.012)
    for x in(-3.1,-1.5,1.7,3.3): neon((x,1.98,.1),(x,1.98,3.6),e=11,r=.024)
    box((0,1,-.05),(9,7,.1),mat('fl',(.03,.015,.02),.3),bev=0)
    for x in(-2.35,2.45):
        b=emp((x,1.55,1.05),None,(0,0,-.25 if x>0 else .25));box((0,0,0),(.62,.45,.95),mat('spk',(.018,.018,.022),.45),b);G=mat('goldc',(1,.62,.16),.18,1)
        for z,q in((-.16,.20),(.27,.10)): tor((0,-.235,z),q,.016,G,b,(pi/2,0,0));sph((0,-.22,z),(q*.85,.03,q*.85),mat('cone',(.05,.05,.06),.5),b);sph((0,-.25,z),q*.3,mat('mblk',(.02,.02,.025),.4),b)
        box((0,0,-.8),(.5,.4,.62),mat('spk'),b)
    rig(230,380,45,c3=(1,.42,.08))
def bricks(loc,size,rot=(0,0,0),c=(.17,.17,.22)):
    m=bpy.data.materials.get('brk')
    if not m:
        m=mat('brk',c,.85);n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');t=n.nodes.new('ShaderNodeTexBrick');co=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(pi/2,0,0)
        t.inputs['Color1'].default_value=(*c,1);t.inputs['Color2'].default_value=(*[x*.6 for x in c],1);t.inputs['Mortar'].default_value=(.02,.02,.03,1);t.inputs['Scale'].default_value=1.6;t.inputs['Mortar Size'].default_value=.022;n.links.new(co.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],t.inputs[0]);n.links.new(t.outputs[0],b.inputs['Base Color'])
        u=n.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=.7;u.inputs['Distance'].default_value=.04;u.invert=True;n.links.new(t.outputs[1],u.inputs['Height']);n.links.new(u.outputs[0],b.inputs['Normal'])
    return box(loc,size,m,None,0,rot)
def bars(y=-.75,x0=-1.7,n=13,dx=.283,z=2.7,p=None):
    m=mat('iron',(.10,.10,.13),.32,1);r=emp((0,y,0),p);o=[]
    for i in range(n): b=emp((x0+dx*i,0,0),r);cyl((0,0,z/2),.028,z,m,b,v=20);o.append(b)
    rails=[box((x0+dx*(n-1)/2,0,h),(dx*(n-1)+.1,.05,.07),m,r) for h in(.35,2.35)];return r,o,rails
def cell():
    world((.010,.014,.035),1.);bricks((0,2.0,1.5),(6,.2,3.4));bricks((-2.35,.2,1.5),(4,.2,3.4),(0,0,pi/2));bricks((2.35,.2,1.5),(4,.2,3.4),(0,0,pi/2));box((0,.3,-.05),(6,5,.1),mat('cfl',(.05,.05,.07),.35,noise=3),bev=0)
    box((.95,1.88,2.25),(.80,.12,.62),mat('winl',(.45,.65,1),.5,emit=5),bev=0);[cyl((.68+.18*i,1.80,2.25),.02,.62,mat('iron',(.10,.10,.13),.32,1),v=12) for i in range(4)]
    box((-1.55,1.35,.42),(1.4,.75,.10),mat('bed',(.16,.17,.20),.8));box((-2.0,1.35,.52),(.35,.6,.12),mat('white',(.9,.88,.84),.5),bev=.05);beam((.95,1.7,2.25),(-.25,-.3,.0),.75,(.5,.7,1),.55,.32);light((.95,1.6,2.3),(-.2,-.2,.6),260,.5,(.5,.7,1))
    light((-1.7,-2.3,2.1),(0,0,1.1),120,1.2,(.75,.80,1));light((2.0,-1.2,1.3),(0,0,1.1),130,.9,(1,.35,.10));light((-1.6,1.3,2.2),(0,0,1.2),120,.8,(.25,.5,1))
def forest():
    world((.010,.028,.055),1.5,(.03,.09,.11));r=random.Random(8);bk=mat('bark',(.045,.028,.026),.9,noise=9);G=[mat('leaf%d'%i,c,.8) for i,c in enumerate(((.012,.060,.045),(.018,.085,.05),(.010,.04,.05)))]
    box((0,8,-.05),(40,24,.1),mat('gr',(.018,.05,.032),.9,noise=6),bev=0)
    for i in range(34):
        y=r.uniform(3.0,16);x=r.uniform(-1.0,1.0)*(3+y*.75)
        if abs(x)<.9 and y<6: x+=2*(1 if x>0 else -1)
        h=r.uniform(2.6,4.6);cyl((x,y,.7),.13,1.5,bk,v=12,r2=.10)
        for j in range(4): cyl((x,y,1.1+j*h*.2),.95*(1-.2*j),h*.33,G[(i+j)%3],v=9,r2=.02)
    for i in range(26): sph((r.uniform(-5,5),r.uniform(1.4,5),0),(r.uniform(.15,.4),.2,r.uniform(.1,.25)),G[i%3],seg=12)
    moon((3.6,30,10.),1.9,(.75,.88,1),1.8);stars(110);light((3,9,5),(0,0,1),900,2.5,(.35,.65,1));rig(230,330,55,c2=(.25,.7,1),c3=(.2,1,.7))
