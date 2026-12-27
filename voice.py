import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
L=json.load(open('script.json'));sr=24000;out=[];t=0;meta=[]
for i,x in enumerate(L):
    a,_=k.create(x,voice=sys.argv[1] if len(sys.argv)>1 else 'am_michael',speed=1.08,lang='en-us')
    n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-600):n[-1]+1500]
    meta.append(dict(start=t,end=t+len(a)/sr,text=x));g=np.zeros(int(.16*sr));out+=[a,g];t+=(len(a)+len(g))/sr
sf.write('voice.wav',np.concatenate(out),sr);json.dump(meta,open('meta.json','w'),indent=1)
for m in meta:print(round(m['start'],2),round(m['end'],2),m['text'])
