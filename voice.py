"""script.json ([text, speed, pause after, optional spoken spelling]) -> voice.wav + meta.json"""
import json,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('models/kokoro-v1.0.onnx','models/voices-v1.0.bin')
from kokoro_onnx.tokenizer import Tokenizer
tk=Tokenizer();FIX={'pˈɛɹuːdʒə':'pəɹˈuːdʒə','vɪnsˈɛnzoʊ':'vɪntʃˈɛnzoʊ'}   # names the phonemizer gets wrong
def ph(x):
    x=tk.phonemize(x,'en-us')
    for a,b in FIX.items(): x=x.replace(a,b)
    return x
sr=24000;LEAD=.15;out=[np.zeros(int(LEAD*sr))];t=LEAD;meta=[]
for x,sp,pause,*say in json.load(open('script.json')):
    a,_=k.create(ph(say[0] if say else x),is_phonemes=True,voice=sys.argv[1] if len(sys.argv)>1 else 'am_michael',speed=sp*1.04,lang='en-us')
    n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-600):n[-1]+1500]
    # shorten dead air inside a line to at most .32 s
    e=np.abs(a)>.012;idx=np.where(e)[0];keep=np.ones(len(a),bool)
    for i,j in zip(idx,idx[1:]):
        if j-i>.32*sr: keep[i+int(.16*sr):j-int(.16*sr)]=False
    a=a[keep]
    meta.append(dict(start=t,end=t+len(a)/sr,text=x));out+=[a,np.zeros(int(pause*sr))];t+=len(a)/sr+pause
sf.write('voice.wav',np.concatenate(out),sr);json.dump(meta,open('meta.json','w'),indent=1)
for i,m in enumerate(meta):print(i,round(m['start'],2),round(m['end']-m['start'],2),m['text'])
