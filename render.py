"""python3 render.py prev|full [scene ...]   (full resumes: finished frames are kept)"""
import sys,os,time,random
ROOT=os.getcwd();sys.path[:0]=[ROOT,os.path.dirname(os.path.abspath(__file__))]   # run it from an episode folder
import lib,scenes,bpy
FPS=24;C=scenes.CUTS
F=[(f.__name__,round(a*FPS),round((C[i+1][0] if i+1<len(C) else scenes.END)*FPS)) for i,(a,f,_) in enumerate(C)]
assert all(x[2]==y[1] for x,y in zip(F,F[1:])) and F[0][1]==0
if __name__=='__main__':
    full=sys.argv[1]=='full';sel=sys.argv[2:];d=ROOT+('/frames/' if full else '/prev/');os.makedirs(d,exist_ok=True)
    for s,a,b in F:
        if sel and s not in sel: continue
        N=b-a;out=(lambda k:d+'%05d.jpg'%(a+k)) if full else (lambda k:d+'%s_%03d.jpg'%(s,k))
        todo=[k for k in(range(N) if full else (int(N*.2),int(N*.85))) if not full or not os.path.exists(out(k))]
        if not todo: continue
        random.seed(1);lib.reset();u=getattr(scenes,s)();lib.S.render.resolution_percentage=80 if full else 50;lib.S.cycles.samples=4;t0=time.time()
        for k in todo:
            u(k/N,k/FPS);f=out(k);lib.S.render.filepath=f+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(f+'.tmp.jpg',f)
        print('SHOT',s,N,'s/frame',round((time.time()-t0)/len(todo),2),flush=True)
