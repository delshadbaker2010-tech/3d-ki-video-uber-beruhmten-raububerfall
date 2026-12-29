"""hear.py <story> <asr dir>: speech recognition on the finished mix (voice+music+effects) - are all words still understood?"""
import sys,json,re,difflib,numpy as np,soundfile as sf
import os,sherpa_onnx as so
a,Z=sys.argv[1:3];t=open('voice.py').read().split('\n');exec(t[7]);exec(t[8])
from scipy.signal import resample_poly
m,sr=sf.read('out/%s/mix.wav'%a);m=m.mean(1);J=json.load(open('out/%s/time.json'%a));q=[]
for l in J['lines']:
    x=m[int(max(0,l['t0']-.15)*sr):int((l['t1']+.2)*sr)];y=resample_poly(x,16000,sr).astype(np.float32);s=A.create_stream();s.accept_waveform(16000,np.r_[np.zeros(4000,'f4'),y,np.zeros(8000,'f4')]);A.decode_stream(s);h=s.result.text.lower().split();w=[re.sub("[^a-z']",'',x[0].lower()) if isinstance(x,list) else '' for x in l['w']];r=difflib.SequenceMatcher(None,[i for i in w if i],h).ratio();q.append(r)
    if r<.8: print(a,'%.2f'%r,' '.join(w),'|',' '.join(h))
print(a,'mean %.2f'%np.mean(q))
