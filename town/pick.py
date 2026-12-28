"""python3 pick.py <story> <out.jpg> shot ...: contact sheet of single shots"""
import sys,cv2,numpy as np;n,o,*L=sys.argv[1:]
I=[np.hstack([cv2.imread('out/%s/prev/%s_%d.jpg'%(n,s,i)) for i in range(3)]+[np.zeros((384,6,3),np.uint8)]) for s in L]
while len(I)%4: I.append(I[0]*0)
cv2.imwrite(o,cv2.resize(np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]),None,fx=.75,fy=.75,interpolation=3))
