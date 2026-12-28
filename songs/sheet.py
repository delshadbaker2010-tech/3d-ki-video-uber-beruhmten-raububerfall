import sys,cv2,numpy as np
R=[]
for s in sys.argv[3:]: R.append(np.hstack([cv2.imread('out/'+sys.argv[2]+'/prev/%s_%d.jpg'%(s,i)) for i in range(3)]))
cv2.imwrite(sys.argv[1],np.vstack(R))
