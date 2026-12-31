"""Standard rounds on the 3D flag map (geomap.py) for every 'who would win?' video.
D=Duel(A,B,box,u,lat): A,B = dict(n=country in geo50.json, t=title, flag=(code,options), f=figure builder, at=(lon,lat), view=(lon,lat,dist,el,side), num=(lon,lat), col=title colour, pc=pawn colour, k=figure scale)"""
import sys,os,importlib.util
_s=importlib.util.spec_from_file_location('kit',os.path.join(os.path.dirname(os.path.abspath(__file__)),'kit.py'));K=importlib.util.module_from_spec(_s);_s.loader.exec_module(K)
globals().update({k:v for k,v in vars(K).items() if not k.startswith('__')})
gm=_load('geomap','geomap.py');gm.bind(globals());Map=gm.Map;hud=gm.hud;num=gm.num;look=gm.look;fly=gm.fly;sun=gm.sun;lean=gm.lean
def coins(M,p,n,cols,d0,dd,k=1.):
    cm=mat('coi',(1,.66,.12),.25,.6);cn=mat('coj',(.80,.45,.06),.3,.6);A=[]
    for i in range(n): c=i%cols;q=emp(p+Vector(((c%3-1)*.36*k,(c//3)*.36*k,(.045+.09*(i//cols))*k)));cyl((0,0,0),.165*k,.085*k,cm if (i//cols)%2 else cn,q,v=22,bev=.008);A.append((q,d0+dd*i))
    return A
class Duel:
    def __init__(s,A,B,box,u=.4,lat=45.,peaks=(),disc=None): s.S=(A,B);s.b=box;s.u=u;s.lat=lat;s.pk=peaks
    def map(s,skip=()): M=Map(s.b,{q['n']:q['flag'] for q in s.S},s.u,s.lat,skip=skip);sun();M.peaks(s.pk);return M
    def figs(s,M,k=1.,lean_=True):
        O=[]
        for q in s.S: c=q['f'](M.P(*q['at'],M.top),0,'smirk',q.get('k',.72)*k);lean_ and lean(c);O.append(c)
        return O
    def V(s,M,i,k=1.,z=.35): lo,la,D,el,sx=s.S[i]['view'];return (M.P(lo,la,z),D*k,el,sx)
    def vs(s,ta,tb,tf):
        """names both countries on the map; tf: start of the flight to the second one"""
        M=s.map();F=s.figs(M,1.25);H=hud((s.S[0]['t'],s.S[0].get('h',.42),s.S[0]['col'](),ta,tf+.15),(s.S[1]['t'],s.S[1].get('h',.42),s.S[1]['col'](),tb,99));a,b=s.V(M,0,1,.55),s.V(M,1,1,.55)
        def u(p,t):
            for i,(c,d) in enumerate(zip(F,(1,-1))): fists(c,t,i,d);c.idle(1.);c.mouth('open' if (t<tf)==(i==0) else 'smirk')
            titles(H,t);v=fly((a[0],a[1]*(1.35-.35*ease(t/.6)),a[2],a[3]),b,(t-tf)/.42,5.);look(*v,t=t,amt=.010)
        return u
    def panels(s):
        """both countries as standing flag panels"""
        A=[]
        for q,x,w in zip(s.S,(-.66,.66),(1.06,1.06)):
            n=q['n'];k,o=q['flag'];R=gm.data()[n][:o.get('panel',o.get('main',4))];la0=q['at'][1];kx=cos(math.radians(la0));Q=[[(a*kx,b) for a,b in r] for r in R];M_=[[(a*kx,b) for a,b in r] for r in gm.data()[n][:o.get('main',1)]];X=[p[0] for r in Q for p in r];Y=[p[1] for r in Q for p in r];f=min(w/(max(X)-min(X)),1.24/(max(Y)-min(Y)));cx,cy=(max(X)+min(X))/2,(max(Y)+min(Y))/2;X=[p[0] for r in M_ for p in r];Y=[p[1] for r in M_ for p in r];x0,x1,y0,y1=min(X),max(X),min(Y),max(Y);a={}
            if 'disc' in o: lo,la,rd=o['disc'];a=dict(c=((lo*kx-x0)/(x1-x0),(la-y0)/(y1-y0)),r=rd*1.15/(y1-y0))
            Q=[[((a_-cx)*f,(b_-cy)*f) for a_,b_ in r] for r in Q];e=emp((x,1.35,2.74));e.rotation_euler=(pi/2,0,0);gm._poly(Q,-.05,.05,gm._fmat(k,((x0-cx)*f,(x1-cx)*f,(y0-cy)*f,(y1-cy)*f),.55,**a),e,mat('gwl',(1,1,1),.5,emit=1.6),.010);A.append(e)
        return A
    def faceoff(s,T,q1=(9,9),q2=(9,9),s_=1):
        """the two in front of their countries, standing as flag panels"""
        W_((.02,.025,.06),.7);floor((.06,.07,.13),.35);P=s.panels();a=s.S[0]['f']((-.60,.45,0),.3,'smirk',.95);b=s.S[1]['f']((.60,.45,0),-.3,'smirk',.95);light((-1.8,-2.8,3.4),(0,.8,1.3),360,.5,WARM);light((2.4,-2,2.4),(0,.8,1.3),220,.5,(.55,.7,1));light((0,2.6,4.2),(0,.5,1.3),240,.6,(.8,.85,1));H=hud(*T,y=.98)
        def u(p,t):
            for i,(c,(x,y),d) in enumerate(((a,q1,1),(b,q2,-1))): on=x<t<y;(yes(c) if on else fists(c,t,i,d));c.idle(1.);c.root.location.z=.14*abs(sin(t*10))*on+.03*abs(sin(t*7+i));c.mouth('open' if on else 'smirk');P[i].scale=(1+.14*on+.02*sin(t*4+i),)*3
            T_=1.3 if s_>0 else .7;titles(H,t);camh(mix((-1.2*s_,-1.8,.7),(0,-3.0,1.75),ease(t/T_)),(0,.5,mix(1.6,1.92,ease(t/T_))),27,t,.009)
        return u
    def who(s): return s.faceoff((('WHO WINS?!',.42,Y_(2.3),.03,99),),s_=-1)
    def end(s,t1,ta,tb,tw): A,B=s.S;return s.faceoff((('1 VS 1',.42,Y_(2.3),t1,ta-.04),(A['t']+'?',A.get('h',.42)*.95,A['col'](),ta,tb-.04),(B['t']+'?',B.get('h',.42)*.95,B['col'](),tb,tw-.04),('WHO YOU GOT?',.34,Y_(2.3),tw,99)),(ta,tb-.04),(tb-.04,tw))
    def count(s,title,steps,fin=None,extra=None,fig=1.):
        """one round. steps: dict(i=side, t=when the camera is there, tt=[(text,size,mat,start,end),..], kind, n, ts=first piece, dt, vals, tv=number starts, ne=number ends, org=(lon,lat,cols,dx,dy) for fleets)
        kinds: pawn, tank (on the country), sub, ship, jet, coin; fin=(time,text,size,winner side or None); extra(M,F) -> update(t) for gags"""
        M=s.map();F=s.figs(M,fig);P=[];N=[];T=[title];mat('sbm',(.36,.40,.46),.38)
        for w in steps:
            q=s.S[w['i']];T+=w['tt'];kd=w.get('kind');n=w.get('n',0);sc=w.get('k',1.);av=[M.P(*z['at'],M.top) for z in s.S]
            if kd in('pawn','tank'):
                G_=M.grid(q['n'],w.get('d',.36),av,.42);random.Random(3).shuffle(G_);G_=sorted(G_[:n],key=lambda v:v[1])
                for i,v in enumerate(G_):
                    if kd=='pawn': o=pawn(q['pc'],v,.62*w.get('ps',1.))
                    else: o=emp(v);tank2(o,mat('tk'+q['n'][:3],q['tk'],.6),.13*sc,1)
                    P.append((o,w['ts']+w.get('dt',.045)*i,'g',.62*w.get('ps',1.) if kd=='pawn' else 1.,v,i))
            elif kd in('sub','ship','jet'):
                lo,la,c,dx,dy=w['org']
                for i in range(n): v=M.P(lo+dx*(i%c)+.45*dx*((i//c)%2),la-dy*(i//c),0 if kd!='jet' else w.get('z',1.0));o=submarine(None,.105*sc) if kd=='sub' else (warship(None,.10*sc) if kd=='ship' else jet(None,.17*sc));P.append((o,w['ts']+w.get('dt',.05)*i,kd,1.,v,i))
            elif kd=='coin': P+=[(o,d,'c',1.,None,0) for o,d in coins(M,M.P(*w['org'],M.top),n,w.get('cols',6),w['ts'],w.get('dt',.013),sc)]
            if w.get('vals'): lo,la=w.get('num',q['num']);N.append(num(tuple(M.P(lo,la,w.get('nz',.62))),w['vals'],w.get('ns',.6),WE(1.9),w['tv'],end=w.get('ne',99)))
        if fin: T.append((fin[1],fin[2],Y_(2.4),fin[0],99))
        H=hud(*T);X=extra(M,F) if extra else None;V_=[s.V(M,w['i'],w.get('zoom',1.)) for w in steps]
        if fin and fin[3] is not None: j=fin[3];V_.append((M.P(*s.S[j]['at'],M.top+.7*s.S[j].get('k',.72)/.92),s.S[j].get('win',3.6),.50,.12));tm=[w['t'] for w in steps]+[fin[0]-.05]
        else: tm=[w['t'] for w in steps]
        def u(p,t):
            for o,d,kd,k0,v,i in P:
                k=pops(t,d,9)
                if kd=='g' : o.scale=(k0*k*(1+.12*max(0,sin(t*9+i))),)*3
                elif kd=='c': o.scale=(k,)*3
                elif kd=='jet': a=ease((t-d)/.45);o.location=v+Vector((0,3.*(1-a),.05*sin(t*4+i)+.6*(1-a)));o.rotation_euler=(.0,.10*sin(t*3+i),0);hid(o,t<d)
                else: a=ease((t-d)/.40);o.location=v+Vector((0,0,-.30+.34*a+.012*sin(t*3+i)));o.rotation_euler=(.25*(1-a),0,-.5+.05*sin(t*2+i))
            for i,c in enumerate(F):
                on=any(w['i']==i and w.get('tv',99)-.1<t<w.get('tv',99)+1.1 for w in steps) or (fin and t>fin[0] and fin[3]==i);yes(c) if on else cross_(c);c.idle(1.);c.mouth('open' if on else 'smirk')
            titles(H,t);[q(t) for q in N];j=max([0]+[i for i,x in enumerate(tm) if t>x-.36]);v=V_[j]
            if j==0: v=(v[0],v[1]*(1.45-.45*ease(t/1.1)),v[2],v[3])
            else: v=fly(V_[j-1],v,(t-tm[j]+.36)/.42,8. if (V_[j-1][0]-v[0]).length>6 else 2.5)
            if X: v=X(t,v) or v
            look(*v,t=t,amt=.008)
        return u
