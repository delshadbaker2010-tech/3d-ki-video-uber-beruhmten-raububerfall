"""python3 check.py <story> <out.jpg>: length, loudness, contact sheet with one picture per shot"""
import sys,subprocess,re,cv2,numpy as np,importlib;n,o=sys.argv[1:3];sys.path.insert(0,'.');import render;v='out/%s.mp4'%n
print(subprocess.run(['ffprobe','-v','error','-show_entries','stream=codec_name,width,height,nb_frames,duration:format=size,duration','-of','compact',v],capture_output=True,text=True).stdout)
print([l.strip() for l in subprocess.run(['ffmpeg','-hide_banner','-i',v,'-af','ebur128=peak=true','-vn','-f','null','-'],capture_output=True,text=True).stderr.splitlines()[-14:] if 'I:' in l or 'Peak:' in l])
F=render.plan(n,importlib.import_module(n+'_shots'));c=cv2.VideoCapture(v);W={16+a+int((b-a)*.6):s for s,a,b in F};W.update({4:'fly',20:'fly2',32:'fly3'});I=[];i=0
while True:
    k=c.grab()
    if not k: break
    if i in W: _,f=c.retrieve();f=cv2.resize(f,(200,356),interpolation=3);cv2.putText(f,'%s %.1f'%(W[i],i/24),(4,14),0,.42,(0,255,255),1);I.append(f)
    i+=1
while len(I)%11: I.append(I[0]*0)
cv2.imwrite(o,np.vstack([np.hstack(I[k:k+11]) for k in range(0,len(I),11)]))
