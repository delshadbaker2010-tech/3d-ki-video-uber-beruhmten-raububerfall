"""python3 mvrender.py <artist> prev|full [shot ...]   finished frames are kept, several processes can share the work"""
import sys,os,time,random;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
import hero as H,lib,shots_mv as Q,artists,bpy
def plan(n):
    a=artists.AR[n];Q.A.clear();Q.A.update(a);H.TH.clear();H.TH.update(H.TH0);H.TH.update(a['th']);Q.BT=60/a['bpm'];F=[];b=0;S=a['shots']
    for i,(d,s) in enumerate(S): e=b+d if i+1<len(S) else a['bpm'];F.append((s,round(b*Q.BT*24),round(e*Q.BT*24)));b=e
    assert F[-1][2]==1440 and all(q[2]-q[1]>20 for q in F),F
    return F
if __name__=='__main__':
    n=sys.argv[1];full=sys.argv[2]=='full';sel=sys.argv[3:];F=plan(n);d=os.path.join(D,'out',n,'frames' if full else 'prev')+'/';os.makedirs(d,exist_ok=True)
    for s,a,b in F:
        if sel and s not in sel: continue
        N=b-a;todo=[a+int(N*x) for x in((.12,.5,.88) if not os.environ.get('ONE') else (.6,))] if not full else [i for i in range(a,b) if not os.path.exists(d+'%05d.jpg'%i)]
        if not todo: continue
        if full:
            try: os.close(os.open(d+s+'_%d.lock'%a,os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
        random.seed(1);W,h_=(1152,648) if full else (480,270);H.setup(W,h_,int(os.environ.get('SPP',3 if full else 5)));t0=time.time();u=getattr(Q,s)();t1=time.time()
        for i in todo:
            u((i-a)/N,(i-a)/24,i/24);o=(d+'%05d.jpg'%i) if full else d+'%s_%d.jpg'%(s,todo.index(i));lib.S.render.filepath=o+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(o+'.tmp.jpg',o)
        print('SHOT',n,s,N,'build',round(t1-t0,1),'s/frame',round((time.time()-t1)/len(todo),2),flush=True)
