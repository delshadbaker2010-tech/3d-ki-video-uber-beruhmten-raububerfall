"""the director: lies over every shot of every story. Extra close-ups, zooms, orbits, whip starts, shaking on loud lines; people look at the speaker, shift their weight, gesture.
Everything depends only on the film time, so several processes can share the frames."""
import sys,os,math,random;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);sys.path.insert(0,os.path.dirname(D))
import lib,bpy
from math import sin,cos,pi
from mathutils import Vector
LAST=[None];_cam=lib.cam
def cam(p,q,l=35,dof=None): LAST[0]=(Vector(p),Vector(q),l);_cam(p,q,l,dof)
lib.cam=cam
import town;town.cam=cam
PEOPLE=[];_i=town.P.__init__
def init(s,*a,**k): _i(s,*a,**k);PEOPLE.append(s)
town.P.__init__=init
import forget_shots as FS
ease=town.ease
def world_head(p): return p.h.matrix_world@Vector((0,-.05,.26))
def seen(p): return p.val.get('head',1)>.5 and p.r.matrix_world.to_scale().x>.05
def angle(a,b): return (b-a).normalized()
class Direct:
    def __init__(s,name,idx,a,b,line,emo,who,u,env,later=(),keep=False):
        """later: [(second, who, feeling)] of lines that begin inside this shot"""
        s.n=(b-a)/24;s.base=(emo,who);s.idx=idx;s.u=u;s.a=a;s.emo=emo;s.who=who;s.env=env;s.r=random.Random(name+str(idx));s.side=s.r.choice((-1,1));s.close=None;s.cut=None;s.zoom=None
        s.kind=s.r.choice(('orbit','rise','push','drop'));s.lead=None
        loud=emo in('angry','shout','hype','scared','hook')
        # where does the close-up start? long shots get two cameras
        cuts=[]
        for q,w,e in () if keep else later:
            if .55<q<s.n-.5:                                                                # somebody else starts to talk: cut to that face
                s.who=w;s.emo=e
                if s.try_close(q/s.n): s.cut=q/s.n;s.lemo=e;s.lwho=w;loud=loud or e in('angry','shout','hype','scared');break
                s.emo,s.who=s.base
        if s.cut: cuts=[]
        elif s.n>=1.75 and not keep: cuts=[.50,.60] if not loud else [.42,.55]
        for c in cuts:
            if s.try_close(c): s.cut=c;break
        if s.cut and s.n>4.2: s.back=.80
        else: s.back=9
        if s.cut and s.until<9: s.back=max(s.cut+.12,s.until)
        s.loud=loud
    def focus(s):
        F=[p for p,w in FS.FOCUS if w==s.who and seen(p)] or [p for p,w in FS.FOCUS if seen(p)]
        if F: return F[0],True
        p0,q0,_=LAST[0];d=(q0-p0).normalized();B=[]
        for p in PEOPLE:
            try:
                if not seen(p): continue
                h=world_head(p);v=h-p0;t=v.dot(d)
                if t>.8: B.append(((v-d*t).length+.12*t,p))
            except ReferenceError: pass
        B=[x for x in B if x[0]<1.4];return (min(B,key=lambda x:x[0])[1],False) if B else (None,False)
    def step(s,k): FS.FOCUS.clear();s.u(k,k*s.n,s.a/24+k*s.n)
    def free(s,cp,h,p):
        """nothing stands between camera and face"""
        dg=bpy.context.evaluated_depsgraph_get();own=set()
        for l in p.obj.values(): own.update(o.name for o in l)
        for off in(Vector((0,0,0)),Vector((.18,0,.05)),Vector((-.18,0,.05)),Vector((.14,0,-.16)),Vector((-.14,0,-.16))):
            v=(h+off)-cp;ok,loc,_,_,o,_=lib.S.ray_cast(dg,cp,v.normalized(),distance=v.length)
            if ok and o.name not in own and (loc-(h+off)).length>.30: return False
        for w in((1,0,0),(-1,0,0),(0,0,1),(0,1,0),(0,-1,0)):
            ok,*_=lib.S.ray_cast(dg,cp,Vector(w),distance=.16)
            if ok: return False
        return True
    def try_close(s,c):
        s.step(c+.02);bpy.context.view_layer.update();p,sp=s.focus()
        if p is None: return False
        p0,q0,l0=LAST[0];h=world_head(p);f=(p.h.matrix_world.to_3x3()@Vector((0,-1,0))).normalized();v=(p0-h);dist=v.length;b=v.normalized();sc=p.h.matrix_world.to_scale().z
        if f.dot(b)<.35 or l0/dist*sc>26: return False                                  # looks away, or already a close-up
        for ang in(.42*s.side,-.42*s.side,.20*s.side,0.):
            d=Vector((b.x*cos(ang)-b.y*sin(ang),b.x*sin(ang)+b.y*cos(ang),max(-.12,min(.35,b.z))+(-.10 if s.idx%3 else .16))).normalized()
            if f.dot(d)<.45: continue
            cp=h+d*2.15*sc
            if cp.z<.12: continue
            if s.free(cp,h,p):
                bad=None
                for k in(c+.18,c+.32,c+.46,.97):                                           # does the view stay clear until the end?
                    if k>.98 or k<=c+.03: continue
                    s.step(k);bpy.context.view_layer.update();h2=world_head(p);f2=(p.h.matrix_world.to_3x3()@Vector((0,-1,0))).normalized();c2=h2+d*2.15*sc
                    if not seen(p) or f2.dot(d)<.25 or (h2-h).length>1.2 or not s.free(c2,h2,p): bad=k;break
                s.step(c+.02);bpy.context.view_layer.update()
                if bad and bad-c<.17: continue
                s.close=(p,d,sc);s.until=bad-.14 if bad else 9;return True
        return False
    def life(s,T,sp):
        """small extra movements; returns what must be undone after the frame"""
        U=[]
        def add(o,x=0,y=0,z=0,loc=None):
            U.append((o,tuple(o.rotation_euler),tuple(o.location)));e=o.rotation_euler;o.rotation_euler=(e[0]+x,e[1]+y,e[2]+z)
            if loc: o.location=Vector(o.location)+Vector(loc)
        hp=world_head(sp) if sp else None;en=FS.tk(s.who,T)
        for i,p in enumerate(PEOPLE):
            if not seen(p): continue
            ph=p.x0.x*2.7+p.x0.y*1.9+i;w=sin(T*1.7+ph)
            if p is sp:                                                                     # talks with head, shoulders and hands
                add(p.h,.055*sin(T*9.5)*min(1,en*1.4)+.02*sin(T*2.2),.05*sin(T*3.4+ph),.07*sin(T*2.1+ph));add(p.t,.02*sin(T*4.4)*min(1,en),.035*w,.05*sin(T*1.9+ph));g=min(1,en*1.3);[add(o,-.22*g*max(0,sin(T*5.2+ph+j*2.1)),0,0) for j,o in enumerate(p.arm)]
            else:
                yaw=0
                if hp is not None and p.x0.y>-1:
                    v=p.h.matrix_world.inverted()@hp;yaw=math.atan2(v.x,-v.y) if abs(v.x)+abs(v.y)>.1 else 0;yaw=max(-.55,min(.55,yaw))*.55*ease(.5+.8*sin(T*.9+ph)) if abs(yaw)<1.9 else 0
                add(p.h,.03*sin(T*2.4+ph),.045*sin(T*1.6+ph),yaw+.05*sin(T*1.1+ph));add(p.t,0,.04*w,.05*sin(T*1.3+ph));[add(o,.07*sin(T*2.2+ph+j),0,0) for j,o in enumerate(p.arm)]
            add(p.b,0,0,0,(.018*w,0,0))
        return U
    def __call__(s,k,t,T):
        if hasattr(s,'lwho'): s.emo,s.who=(s.lemo,s.lwho) if k>=s.cut else s.base
        FS.FOCUS.clear();s.u(k,t,T);bpy.context.view_layer.update();p,sp=s.focus();s.undo=s.life(T,p if sp else None);p0,q0,l0=LAST[0];roll0=lib.S.camera.rotation_euler.copy();shake=.004;roll=0
        inclose=s.cut is not None and s.cut<=k<s.back;loud=s.loud
        if inclose:
            q=(k-s.cut)/(min(1,s.back)-s.cut);P_,d,sc=s.close;bpy.context.view_layer.update();h=world_head(P_)
            e=ease(min(1,(t-s.cut*s.n)/.28)) if loud else q;l=(38+15*e) if loud else (42+10*q);dr=.10*s.side*(q-.5)
            d2=Vector((d.x*cos(dr)-d.y*sin(dr),d.x*sin(dr)+d.y*cos(dr),d.z));cp=h+d2*2.15*sc;tg=h+Vector((0,0,-.15*sc));shake=.012 if loud else .006;roll=(.07*s.side if loud else .02*s.side)*(1 if loud else q)
        else:
            z=k if s.cut is None else min(1,k/s.cut)
            if k>=s.back: z=(k-s.back)/(1-s.back)
            v=p0-q0;an={'orbit':.16,'rise':.05,'push':.03,'drop':-.10,'still':.04}[s.kind]*s.side*(z-.5);v=Vector((v.x*cos(an)-v.y*sin(an),v.x*sin(an)+v.y*cos(an),v.z));m={'orbit':1.-.10*z,'rise':1.04-.12*z,'push':1.06-.24*ease(z),'drop':.88+.14*z,'still':1.04-.06*z}[s.kind];cp=q0+v*m;cp.z=max(.12,cp.z+{'orbit':0,'rise':.45*(1-ease(z*1.4)),'push':0,'drop':-.25*(1-z),'still':0}[s.kind]*min(1,v.length/4));tg=q0.copy();l=l0
            w=math.exp(-t/.085) if k<s.back else 0;l*=1+.16*w;cp+=Vector((.35*s.side*w,0,.05*w));roll=.05*s.side*w                    # arrives with speed
            if loud and s.cut is None:
                shake=.012;e=ease((t-.18)/.22);l*=1+.22*e
                if p is not None: h=world_head(p);tg=tg.lerp(h+Vector((0,0,-.20)),.55*e)
            if s.emo in('sad','cry','warm','low'): roll*=.3;shake=.003
        if s.emo in('angry','shout'): sh=.020*min(1.2,FS.tk(s.who,T));tg=tg+Vector((sh*sin(T*61),0,sh*sin(T*47)))
        cp=cp+Vector((shake*sin(T*2.9+s.idx),0,shake*sin(T*3.7+2*s.idx)));_cam(cp,tg,l);lib.S.camera.rotation_euler.rotate_axis('Z',roll+.006*sin(T*1.3+s.idx))
    def restore(s):
        for o,r,l in reversed(s.undo): o.rotation_euler=r;o.location=l
