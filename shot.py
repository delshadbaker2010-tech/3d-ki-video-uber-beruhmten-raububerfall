"""python3 ../../shot.py scene:t [scene:t ...]  single preview frames at given scene times -> $SHOT_OUT (default prev)/x_*.jpg"""
import sys,os
OUT=os.environ.get('SHOT_OUT',os.path.join(os.getcwd(),'prev'));os.makedirs(OUT,exist_ok=True)
A=sys.argv[1:];sys.argv=[sys.argv[0],'none'];sys.path.insert(0,os.getcwd());sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import render as R,random,bpy
L={s:(b-a) for s,a,b in R.F}
for x in A:
    s,*ts=x.split(':')
    random.seed(1);R.lib.reset();u=getattr(R.scenes,s)();R.lib.S.render.resolution_percentage=50;R.lib.S.cycles.samples=4
    for t in ts: u(float(t)*R.FPS/L[s],float(t));R.lib.S.render.filepath=OUT+'/x_%s_%05.2f.jpg'%(s,float(t));bpy.ops.render.render(write_still=True)
