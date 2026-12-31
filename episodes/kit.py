"""Generic rounds for the 'who would win?' series (ring intro, soldiers, ring outro, stealth jets, quiet scenes); each episode passes its fighters, colours and word times."""
import sys,os,importlib.util
_K=os.path.dirname(os.path.abspath(__file__))
def _load(n,p): s=importlib.util.spec_from_file_location(n,os.path.join(_K,p));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
du=_load('duel','duel.py');globals().update({k:v for k,v in vars(du).items() if not k.startswith('__')})
_ew=_load('emu_war','emu_war/scenes.py');handset=_ew.handset
import geo
JPT=lambda:mat('jpt',(1,.16,.22),.4,emit=2.4);NV2=lambda:mat('dkb2',(.01,.09,.50),.5,emit=.3);DEY=lambda:mat('dey',(1,.62,.05),.4,emit=2.2);FRB=lambda:mat('frb',(.25,.50,1),.4,emit=2.2)
def fra(loc,rz=0,mood='smirk',k=1.,gl=False): return eu('fra',loc,rz,mood,k,gl)
def ger(loc,rz=0,mood='smirk',k=1.,gl=False): return eu('ger',loc,rz,mood,k,gl)
def sm(a,b,t): return ease((t-a)/(b-a))
def titles(T,t):
    for o,d,e in T: o.scale=(pops(t,d) if d-.02<t<e else .001,)*3
def TT(*A,x=0,y=.3,z=2.92,ext=.03): return [(big(q,(x,y,z),h,m,ext),d,e) for q,h,m,d,e in A]
def smoke(n=14,c=(.95,.95,.96),a=.4): m=mat('smk%d'%int(c[0]*99),c,1,alpha=a);return [sph((0,0,-9),(.1,)*3,m,None,seg=10) for _ in range(n)]
def stage_l(k=1.): light((-1.8,-2.8,3.4),(0,.8,1.3),340*k,.5,WARM);light((2.4,-2,2.4),(0,.8,1.3),200*k,.5,(.55,.7,1));light((0,3,3.4),(0,.8,1.3),220*k,.6,(1,.9,.8))
def vs(A,B,na,nb,ma,mb,ta,tb,tw,s=1,h=(.27,.27)):
    ring_();a=A((-.57,.45,0),.4,'flat',.98);b=B((.57,.45,0),-.4,'flat',.98);T=[(big(na,(-.52,.3,2.90),h[0],ma),ta,99),(big(nb,(.52,.3,2.90),h[1],mb),tb,99),(big('WHO WINS?!',(0,.3,3.24),.34,Y_(2.3),.03),tw,99)]
    def u(p,t): [(fists(c,t,i,d),c.idle(1.),setattr(c.root.location,'z',.06*abs(sin(t*7+i)))) for i,(c,d) in enumerate(((a,1),(b,-1)))];titles(T,t);q=mix(s*1.1,0,ease(t/2.2));camh((3.1*sin(q),.45-3.2*cos(q),mix(.5,1.7,ease(t/2.2))),(0,.4,1.82),26,t,.012+.05*math.exp(-abs(t-tw-.12)*8))
    return u
def soldiers(L,R,na,nb,ma,mb,T,tb,tz,fl=(.12,.13,.20)):
    """L,R=(colour,count,cols); counts are in proportion; tb: camera to the right side; tz: both"""
    W_((.03,.03,.06),.7);floor(fl,.5);A=[]
    for (c,n,k),x0,d0 in((L,-1.05,.05),(R,.24,tb-.15)): A+=[(pawn(c,(x0+.20*(i%k),.0+.24*(i//k),0),.62),d0+.018*i) for i in range(n)]
    T=TT(*T,y=1.5,z=2.50)+[(big(na,(-.55,1.5,2.02),.20,ma),.9,99),(big(nb,(.62,1.5,2.02),.20,mb),tb,99)];light((-1.6,-2.6,3.6),(0,.8,.4),330,.5,WARM);light((2.4,-1.8,2.6),(.3,.7,.4),220,.5,(.8,.85,1))
    def u(p,t): [setattr(o,'scale',(.62*pops(t,d,9)*(1+.10*max(0,sin(t*9+i))),)*3) for i,(o,d) in enumerate(A)];titles(T,t);k=sm(tb-.25,tb+.15,t);z=sm(tz-.2,tz+.15,t);camh(mix(mix(mix((-1.7,-1.0,.5),(-.9,-1.8,1.15),ease(t/2.)),(1.1,-1.8,.8),k),(0,-2.5,1.75),z),mix(mix((-.42,.7,1.10),(.40,.7,1.28),k),(0,.9,1.24),z),27,t,.008+.04*math.exp(-abs(t-tb-.1)*8))
    return u
def stealth(C_f,T,n=5,ta=1.5,night=False,s=1,dark=True,k0=.70):
    _s=_uk();(_s._sky() if not night else (W_((.03,.05,.14),.8,(.20,.20,.34)),clouds(26,8,5,(.20,.22,.32)),light((-4,-5,7),(0,2,1),600,.8,(.7,.82,1)),light((3,-3,1),(0,2,1),260,1,(1,.6,.4))));C=_s._cl();dk=mat('stl',(.035,.040,.050),.5);J=[(jet(None,.86 if i==0 else .42),((0,1.3,1.05),(-1.0,2.7,1.6),(1.0,2.7,1.6),(-.55,3.8,2.2),(.55,3.8,2.2))[i] if i<5 else (-1.35+.45*((i-5)%7),4.8+.8*((i-5)//7),1.3+.55*((i*3)%4)),i) for i in range(n)]
    if dark:
        for o,_,_ in J:
            for q in o.children_recursive:
                if q.type=='MESH' and q.data.materials and q.data.materials[0].name.startswith('jgr'): q.data.materials[0]=dk
    a=C_f((0,.10,.16),0,'grin',k0);sg=shades(a.head,True);a.root.parent=J[0][0]
    def u(p,t):
        _s._cm(C,t,11);r_=2*pi*sm(ta-.75,ta,t)*s
        for o,(x,y,q),i in J: kk=ease((t+.05-.05*i)/.4) if i else 1;o.location=(x+.06*sin(t*3+i),mix(-4,y,kk),q+.05*sin(t*4+i));o.rotation_euler=(-.08,.12*sin(t*2+i)+(r_ if i==0 else 0),0)
        cross_(a) if t>ta else a.pose(la=(1.4,.8),ra=(1.4,.8),le=.2,re=.2,brow=-.2);a.idle(1.);sg.scale=(1 if t>ta-.05 else .001,)*3;titles(T,t);y=sm(ta,ta+.35,t);camh(mix(mix((s*1.6,-2.0,1.0),(0,-2.9,1.8),ease(t/1.2)),(-.2*s,-2.2,1.6),y),mix((0,1.2,1.68),(0,1.2,1.94),y),27,t,.014)
    return u
_ukm=[]
def _uk():
    if not _ukm: _ukm.append(_load('uk_arg','uk_arg/scenes.py'))
    return _ukm[0]
def ending(A,B,na,nb,ma,mb,t1,ta,tb,tw,s=1,h=(.24,.24)):
    ring_();a=A((-.57,.55,0),.35,'smirk',.98);b=B((.57,.55,0),-.35,'smirk',.98);T=TT(('1 VS 1',.46,Y_(2.3),t1,tw-.04),('WHO YOU GOT?',.275,Y_(2.3),tw,99),z=3.30)+[(big(na,(-.53,.3,2.92),h[0],ma),ta,99),(big(nb,(.53,.3,2.92),h[1],mb),tb,99)];La=light((-.56,-.8,4.6),(-.56,.6,.6),0,.15,(.6,.75,1),'SPOT',.36);Lb=light((.56,-.8,4.6),(.56,.6,.6),0,.15,(1,.8,.7),'SPOT',.36)
    def u(p,t):
        q1=ta<t<tb-.04;q2=tb-.04<=t<tw;La.data.energy=900*q1+450*(t>tw);Lb.data.energy=900*q2+450*(t>tw)
        for i,(c,on,d) in enumerate(((a,q1,1),(b,q2,-1))): (yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk')
        titles(T,t);camh(mix((-s*1.3,-1.6,.5),(0,-2.95,1.7),ease(t/1.4)),(0,.5,mix(1.5,1.88,ease(t/1.4))),26,t,.010)
    return u
def flowers(tn,cols=((.62,.02,.02),),s=1):
    """serious part: a field of remembrance flowers at dusk, no figures, no jokes"""
    W_((.020,.022,.045),.6,(.20,.11,.10));lawn((.035,.055,.028));r=random.Random(5);M=[mat('fl%d'%i,c,.7,emit=.06) for i,c in enumerate(cols)];st=mat('stm_',(.04,.09,.03),.9);A=[]
    for i in range(120):
        y=.15+4.8*(i/120)**1.3;x=r.uniform(-1.1-.45*y,1.1+.45*y);h=r.uniform(.26,.46);e=emp((x,y,0));cap((0,0,0),(0,0,h),.007,st,e);m=M[i%len(M)];[sph((.058*cos(a),.058*sin(a),h+.01),(.066,.066,.036),m,e,seg=10) for a in(.3,1.87,3.44,5.01)];sph((0,-.01,h+.025),(.024,.024,.018),BLK(),e,seg=8);A.append((e,r.random()*6))
    light((s*3.5,3.5,1.6),(0,1.5,.3),460,1.2,(1,.55,.32));light((-s*2,-2.6,3.),(0,1,.3),150,1.,(.55,.65,1));T=TT(('NOBODY WINS',.25,WE(1.4),tn,99),y=1.6,z=1.72)
    def u(p,t): [setattr(e,'rotation_euler',(.05*sin(t*1.1+f),.07*sin(t*.9+f),0)) for e,f in A];titles(T,t);camh(mix((-s*.5,-1.0,.55),(0,-2.2,1.25),ease(p)),mix((0,1.4,.35),(0,1.6,1.02),ease(p)),27,t,.003)
    return u
