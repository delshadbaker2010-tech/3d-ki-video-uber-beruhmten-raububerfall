"""python3 render.py prev|full [scene ...]   (full resumes: finished frames are kept)"""
import sys,os,time,random
ROOT=os.getcwd();sys.path[:0]=[ROOT,os.path.dirname(os.path.abspath(__file__))]   # run it from an episode folder
import lib,scenes,bpy
FPS=24;C=scenes.CUTS
F=[(f.__name__,round(a*FPS),round((C[i+1][0] if i+1<len(C) else scenes.END)*FPS)) for i,(a,f,_) in enumerate(C)]
assert all(x[2]==y[1] for x,y in zip(F,F[1:])) and F[0][1]==0
# warp.json (written when a new voice changes the timing): the scene code keeps its old clock, the frames follow the new one
WP=None
if os.path.exists('warp.json'):
    import json,bisect;WP=json.load(open('warp.json'));_a=[x[0] for x in WP['map']];_b=[x[1] for x in WP['map']];OC={n:(t,(WP['cuts'][i+1][0] if i+1<len(WP['cuts']) else WP['end'])) for i,(t,n) in enumerate(WP['cuts'])}
def old(s,t):
    """new time -> (old time inside the scene, old scene length)"""
    j=min(max(1,bisect.bisect_left(_b,t)),len(_b)-1);o=_a[j-1]+(_a[j]-_a[j-1])*(t-_b[j-1])/max(1e-9,_b[j]-_b[j-1]);A,B=OC[s];return min(max(0,o-A),B-A-1e-4),B-A
if __name__=='__main__':
    full=sys.argv[1]=='full';sel=sys.argv[2:];d=ROOT+('/frames/' if full else '/prev/');os.makedirs(d,exist_ok=True)
    for s,a,b in F:
        if sel and s not in sel: continue
        N=b-a;out=(lambda k:d+'%05d.jpg'%(a+k)) if full else (lambda k:d+'%s_%03d.jpg'%(s,k))
        todo=[k for k in(range(N) if full else (int(N*.2),int(N*.85))) if not full or not os.path.exists(out(k))]
        if not todo: continue
        random.seed(1);lib.reset();u=getattr(scenes,s)();lib.S.render.resolution_percentage=80 if full else 50;lib.S.cycles.samples=4;t0=time.time()
        for k in todo:
            if WP: o,L=old(s,(a+k)/FPS);u(o/L,o)
            else: u(k/N,k/FPS)
            f=out(k);lib.S.render.filepath=f+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(f+'.tmp.jpg',f)
        print('SHOT',s,N,'s/frame',round((time.time()-t0)/len(todo),2),flush=True)
