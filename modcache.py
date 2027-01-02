"""Load every episodes/<name>/scenes.py only once per process.
The episodes borrow figures from each other; without this the same files were executed thousands of times (about 20 s and 4 GB per process).
Use: import modcache (before the first spec_from_file_location call)."""
import importlib.util as u,os
_orig=u.spec_from_file_location;_M={}
class _Once:
    def __init__(s,l,p): s.l=l;s.p=p
    def __getattr__(s,n): return getattr(s.l,n)
    def create_module(s,spec): return _M.get(s.p)
    def exec_module(s,m):
        if s.p in _M: return
        s.l.exec_module(m);_M[s.p]=m
def _spec(name,path=None,*a,**k):
    sp=_orig(name,path,*a,**k)
    if sp and path and str(path).endswith('scenes.py'): sp.loader=_Once(sp.loader,os.path.realpath(path))
    return sp
if u.spec_from_file_location is not _spec: u.spec_from_file_location=_spec
