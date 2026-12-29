"""python3 render.py <story> prev|full [shot ...]   several processes share the work, finished frames are kept"""
import sys,os,time,json,random,importlib;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D)
def plan(n,Q):
    J=json.load(open(D+'/out/%s/time.json'%n));Q.ENV.update(J['env']);L=J['lines'];st=[max(0,L[l]['w'][w][1]-(.10 if w==0 else .06)) for l,w,_ in Q.SH];st[0]=0;f=[round(x*24) for x in st]+[J['frames']]
    if hasattr(Q,'W21'): b=L[22];Q.W21[:]=[b['w'][i][1]-b['t0']+.10 for i in(0,3,6)]
    F=[(s[2],a,b) for s,a,b in zip(Q.SH,f,f[1:])];assert all(b-a>9 for _,a,b in F),[x for x in F if x[2]-x[1]<10];return F
class Free:
    """new-world stories: every shot has its own camera, only a little handheld movement is added"""
    cut=None;back=9
    def __init__(s,u,ix,emo): s.u=u;s.ix=ix;s.emo=emo;s.kind='free'
    def __call__(s,k,t,T):
        s.u(k,t,T);import lib;from math import sin;c=lib.S.camera;f=.0016 if s.emo not in('scared','shout','hype') else .0036
        for a,(w,p) in zip('XYZ',((1.9,0),(2.4,1.3),(1.3,2.1))): c.rotation_euler.rotate_axis(a,f*sin(T*w+p+s.ix)+.5*f*sin(T*w*2.7+p))
    def restore(s): pass
if __name__=='__main__':
    n,mode=sys.argv[1:3];sel=sys.argv[3:];import direct;ST=importlib.import_module(n);EM=getattr(ST,'EMO',{});Q=importlib.import_module(n+'_shots');import town,bpy;F=plan(n,Q);LL=json.load(open(D+'/out/%s/time.json'%n))['lines'];full=mode=='full';d=D+'/out/%s/%s/'%(n,'frames' if full else 'prev');os.makedirs(d,exist_ok=True)
    for ix,(s,a,b) in enumerate(F):
        if sel and s not in sel: continue
        N=b-a;todo=[i for i in range(a,b) if not os.path.exists(d+'%05d.jpg'%i)] if full else [a+int(N*x) for x in(.12,.5,.9)]
        if not todo: continue
        if full or not sel:
            try: os.close(os.open(d+s+'.lock',os.O_CREAT|os.O_EXCL))
            except FileExistsError: continue
        random.seed(1);town.P.n=0;direct.PEOPLE.clear();S=town.setup(*((648,1152) if full else (216,384)),int(os.environ.get('SPP',4)));t0=time.time()
        try: u=getattr(Q,s)()
        except Exception:
            if full: raise
            import traceback;print('BROKEN Error',s,traceback.format_exc()[-500:],flush=True);continue
        dk=getattr(ST,'DUCK',None)
        if dk and dk[0]==s: import memes;memes.duck(dk[1],*dk[2:])
        ln=Q.SH[ix][0];u=Free(u,ix,'hook' if ix==0 else EM.get(ln,'plain')) if getattr(ST,'NEW',0) else direct.Direct(n+s,ix,a,b,ln,'hook' if ix==0 else EM.get(ln,'plain'),ST.LINES[ln][0],u,Q.ENV,[(l['t0']-a/24,l['who'],EM.get(l['i'],'plain')) for l in LL if l['i']>ln and a/24<l['t0']<b/24],s in getattr(Q,'KEEP',()));u.kind='still' if s in getattr(Q,'STILL',()) else u.kind;json.dump(dict(a=a,b=b,cut=None if u.cut is None else a+round(u.cut*N),back=a+round(u.back*N) if u.back<1 else None,emo=u.emo,line=ln),open(D+'/out/%s/cut_%s.json'%(n,s),'w'));t1=time.time()
        for j,i in enumerate(todo):
            u((i-a)/N,(i-a)/24,i/24);o=(d+'%05d.jpg'%i) if full else d+'%s_%d.jpg'%(s,j);S.render.filepath=o+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.rename(o+'.tmp.jpg',o);u.restore()
        print('SHOT',s,N,u.kind,'close at',u.cut,'build',round(t1-t0,1),'s/frame',round((time.time()-t1)/len(todo),2),flush=True)
