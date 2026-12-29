"""python3 uses.py <story>: shots whose set is the open town (they change when the town changes)"""
import sys,os,inspect,importlib,re;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import render;n=sys.argv[1];Q=importlib.import_module(n+'_shots');seen={}
def uses(f):
    if f in seen: return seen[f]
    seen[f]=False
    if not inspect.isfunction(f) or not inspect.getsourcefile(f).startswith(D): return False
    g=f.__globals__;r=f.__name__=='square' or any(uses(g[w]) for w in set(re.findall(r'\b[A-Za-z_]\w*',inspect.getsource(f))) if inspect.isfunction(g.get(w)) and g[w] is not f);seen[f]=r;return r
J=render.plan(n,Q);S=[(s,b-a) for s,a,b in J if uses(getattr(Q,s))];print(*[s for s,_ in S]) if len(sys.argv)<3 else [print(s,a,b) for s,a,b in J if uses(getattr(Q,s))];print(sum(b for _,b in S),'of',J[-1][2],file=sys.stderr)
