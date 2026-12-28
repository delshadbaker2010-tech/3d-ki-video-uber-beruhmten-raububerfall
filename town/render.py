"""python3 render.py <story> prev|full [shot ...]   several processes share the work, finished frames are kept"""
import sys,os,time,json,random,importlib;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
def plan(n,Q):
    J=json.load(open(D+'/out/%s/time.json'%n));Q.ENV.update(J['env']);L=J['lines'];st=[max(0,L[l]['w'][w][1]-(.10 if w==0 else .06)) for l,w,_ in Q.SH];st[0]=0;f=[round(x*24) for x in st]+[J['frames']]
    if hasattr(Q,'W21'): b=L[21];Q.W21[:]=[b['w'][i][1]-b['t0']+.10 for i in(0,3,6)]
    F=[(s[2],a,b) for s,a,b in zip(Q.SH,f,f[1:])];assert all(b-a>9 for _,a,b in F),[x for x in F if x[2]-x[1]<10];return F
if __name__=='__main__':
    n,mode=sys.argv[1:3];sel=sys.argv[3:];Q=importlib.import_module(n+'_shots');import town,bpy;F=plan(n,Q);full=mode=='full';d=D+'/out/%s/%s/'%(n,'frames' if full else 'prev');os.makedirs(d,exist_ok=True)
    for s,a,b in F:
        if sel and s not in sel: continue
        N=b-a;todo=[i for i in range(a,b) if not os.path.exists(d+'%05d.jpg'%i)] if full else [a+int(N*x) for x in(.12,.5,.9)]
        if not todo: continue
        if full or not sel:
            try: os.close(os.open(d+s+'.lock',os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
        random.seed(1);town.P.n=0;S=town.setup(*((648,1152) if full else (216,384)),int(os.environ.get('SPP',4)));t0=time.time();u=getattr(Q,s)();t1=time.time()
        for j,i in enumerate(todo):
            u((i-a)/N,(i-a)/24,i/24);o=(d+'%05d.jpg'%i) if full else d+'%s_%d.jpg'%(s,j);S.render.filepath=o+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(o+'.tmp.jpg',o)
        print('SHOT',s,N,'build',round(t1-t0,1),'s/frame',round((time.time()-t1)/len(todo),2),flush=True)
