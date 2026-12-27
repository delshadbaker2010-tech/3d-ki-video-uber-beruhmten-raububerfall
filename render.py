import sys,os,json,time;ROOT=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,ROOT)
import lib,shots,bpy
FPS=24;M=json.load(open(ROOT+'/meta.json'));T=[];n=len(M);last=M[-1]['end']+1.3
for i,L in enumerate(shots.PLAN):
    a=M[i]['start'];b=M[i+1]['start'] if i<n-1 else last
    t0=a
    for s,w in L: T.append([s,a,a+(b-t0)*w]); a+=(b-t0)*w
F=[(s,round(a*FPS),round(b*FPS)) for s,a,b in T]
if __name__=='__main__':
    mode=sys.argv[1];sel=sys.argv[2:]
    for s,a,b in F:
        if sel and s not in sel: continue
        N=b-a; todo=range(N) if mode=='full' else [int(N*.12),int(N*.55),int(N*.95)]
        out=(lambda k:ROOT+'/frames/%05d.jpg'%(a+k)) if mode=='full' else (lambda k:ROOT+'/prev/%s_%03d.jpg'%(s,k))
        todo=[k for k in todo if mode!='full' or not os.path.exists(out(k))]
        if not todo: continue
        import random;random.seed(1);lib.reset();u=getattr(shots,s)()
        lib.S.render.resolution_percentage=80 if mode=='full' else 50; lib.S.cycles.samples=4
        t0=time.time()
        for k in todo:
            u(k/N,k/FPS); f=out(k); lib.S.render.filepath=f+'.tmp.jpg'; bpy.ops.render.render(write_still=True); os.rename(f+'.tmp.jpg',f)
        print('SHOT',s,N,'s/frame',round((time.time()-t0)/len(todo),2),flush=True)
