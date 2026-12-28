import sys,os,cv2,numpy as np;D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);import importlib
n,out,a,b=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);Q=importlib.import_module(n+'_shots');I=[]
for _,_,s in Q.SH[a:b]:
    r=[cv2.imread(D+'/out/%s/prev/%s_%d.jpg'%(n,s,i)) for i in range(3)];r=np.hstack([np.zeros((384,216,3),np.uint8) if x is None else x for x in r]);cv2.putText(r,s,(5,16),0,.5,(0,255,255),2);I.append(np.hstack([r,np.zeros((384,6,3),np.uint8)]))
while len(I)%3: I.append(I[0]*0)
cv2.imwrite(out,np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]))
