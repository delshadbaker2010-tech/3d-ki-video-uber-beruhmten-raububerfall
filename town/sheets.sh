# sheets.sh <story> <out prefix>: contact sheets of the previews in film order, 2 pictures per shot
cd "$(dirname "$0")"; python3 - "$1" "$2" <<'P' 2>/dev/null
import sys,os,cv2,numpy as np,importlib;n,o=sys.argv[1:3];sys.path.insert(0,'.');Q=importlib.import_module(n+'_shots');I=[]
for _,_,s in Q.SH:
    for j in(0,2):
        p='out/%s/prev/%s_%d.jpg'%(n,s,j);a=cv2.imread(p) if os.path.exists(p) else np.zeros((384,216,3),np.uint8);a=cv2.resize(a,(216,384));cv2.putText(a,s,(4,14),0,.45,(0,255,255),1);I.append(a)
k=int(os.environ.get('N',27))*2
for q in range(0,len(I),k): B=I[q:q+k];B+=[np.zeros_like(B[0])]*(-len(B)%18);cv2.imwrite('%s%d.jpg'%(o,q//k),np.vstack([np.hstack(B[i:i+18]) for i in range(0,len(B),18)]))
P
