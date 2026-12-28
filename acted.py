"""acted.json {tempo, gap, lines:[[text, start, end], ...]} + take.wav (one expressive recording) -> voice.wav + meta.json
cuts the take into lines at the quietest point, shortens dead air, speeds it up a little without changing the pitch"""
import json,subprocess,numpy as np,soundfile as sf
J=json.load(open('acted.json'));x,sr=sf.read('take.wav');x=x if x.ndim==1 else x[:,0];L=J['lines'];h=int(.01*sr)
e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);e2=np.convolve(e,np.ones(5)/5,'same')
B=[0]
for a,b in zip(L,L[1:]): lo,hi=int((a[2]-.15)*100),int((b[1]+.2)*100);B.append(lo+int(np.argmin(e2[lo:hi])))
B.append(len(e)-1);out=[np.zeros(int(.12*sr))];t=.12;meta=[]
for (txt,_,_),i,j in zip(L,B,B[1:]):
    on=np.where(e[i:j]>.004)[0];y=x[(i+max(0,on[0]-3))*h:(i+min(j-i,on[-1]+5))*h]
    f=np.array([np.abs(y[k:k+h]).max() for k in range(0,len(y),h)])>.012;idx=np.where(f)[0];keep=np.ones(len(y),bool);m=int(J['gap']*50)
    for a,b in zip(idx,idx[1:]):
        if b-a>2*m: keep[(a+m)*h:(b-m)*h]=False
    y=y[keep];n=int(.006*sr);y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n)
    y=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af','atempo=%s'%J['tempo'],'-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True).stdout,np.float32)
    meta.append(dict(start=t,end=t+len(y)/sr,text=txt));p=int(.13*sr);out+=[y,np.zeros(p)];t+=(len(y)+p)/sr
sf.write('voice.wav',np.concatenate(out),sr);json.dump(meta,open('meta.json','w'),indent=1);print('voice',round(t,2),'s')
