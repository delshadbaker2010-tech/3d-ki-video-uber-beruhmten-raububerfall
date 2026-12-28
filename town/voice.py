"""python3 voice.py <story> <kokoro dir> <asr dir>: speaks all lines -> out/<story>/voice.wav, time.json (line and word times, mouth curves)"""
import sys,os,json,difflib,re,importlib,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
import sherpa_onnx as so
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);n,K,Z=sys.argv[1:4];ST=importlib.import_module(n);O=D+'/out/'+n+'/';os.makedirs(O,exist_ok=True)
T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=K+'/model.onnx',voices=K+'/voices.bin',tokens=K+'/tokens.txt',lexicon=K+'/lexicon-us-en.txt',data_dir=K+'/espeak-ng-data'),num_threads=4)))
g=lambda p:[Z+'/'+f for f in sorted(os.listdir(Z)) if f.startswith(p) and f.endswith('.onnx') and 'int8' not in f][0]
A=so.OfflineRecognizer.from_transducer(encoder=g('encoder'),decoder=g('decoder'),joiner=g('joiner'),tokens=Z+'/tokens.txt',num_threads=4)
X_={l.split()[0] for l in open(K+'/lexicon-us-en.txt') if l.strip()};m_=sorted({w for l in ST.LINES for w in re.sub(r"[^a-z' ]",' ',l[1].lower()).split() if w not in X_ and not w.endswith("'s")});print('not in the pronunciation list:',m_)
SR=48000
V={'K':(4,2.6,1.10),'G':(26,-1.0,1.02),'R':(15,3.2,1.05),'C':None};V.update(getattr(ST,'VO',{}));SAY=getattr(ST,'SAY',{})      # speaker id, semitones, speed (a pitch shift also shortens)
def say(sid,st,sp,text,speed):
    f=2**(st/12);x=T.generate(text,sid=sid,speed=sp*speed/f);x=np.array(x.samples,np.float32);sr=T.sample_rate
    x=np.interp(np.arange(0,len(x),f*sr/SR),np.arange(len(x)),x);e=np.abs(x)>.012*np.abs(x).max()*2;i=np.flatnonzero(e);x=x[max(0,i[0]-800):i[-1]+2400];return x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.13
def words(x,text):
    w=text.split();c=[re.sub(r"[^a-z']",'',a.lower()) for a in w];s=A.create_stream();y=resample_poly(np.r_[np.zeros(SR//4),x,np.zeros(SR//2)],1,3).astype(np.float32);s.accept_waveform(16000,y);A.decode_stream(s);r=s.result
    L=[];
    for t,k in zip(r.timestamps,r.tokens):
        k=k.replace('▁',' ')
        if k.startswith(' ') or not L: L.append([k.strip().lower(),t-.25])
        else: L[-1][0]+=k.lower()
    d=len(x)/SR;q=[None]*len(w);m=difflib.SequenceMatcher(None,c,[a for a,_ in L],autojunk=False)
    for a,b,k in m.get_matching_blocks():
        for j in range(k): q[a+j]=max(0,L[b+j][1])
    q[0]=0.;hit=sum(v is not None for v in q);ln=np.cumsum([0]+[len(a)+1 for a in c])
    kn=[i for i,v in enumerate(q) if v is not None];q=np.interp(ln[:-1],[ln[i] for i in kn]+[ln[-1]],[q[i] for i in kn]+[d]);return q,d,hit/len(w),' '.join(a for a,_ in L)
if __name__=='__main__':
    t=.12;X=np.zeros(SR*200);J=[];FP=24;E={k:np.zeros(FP*200) for k in V}
    for i,(k,txt,ps,sp) in enumerate(ST.LINES):
        if k=='C':
            q=[say(a,b,.95,txt,sp) for a,b in((2,0),(16,0),(4,3),(15,2))];m_=int(np.median([len(y) for y in q]));q=[np.interp(np.linspace(0,len(y)-1,m_),np.arange(len(y)),y) for y in q];d=m_+1500;x=np.zeros(d);r=np.random.default_rng(1)
            for y in q: o=r.integers(0,900);x[o:o+len(y)]+=y*.5
        else:
            tx=txt
            for a,b in SAY.items(): tx=tx.replace(a,b)
            x=say(*V[k],tx,sp)
        w,d,h,rec=words(x,txt);a=int(t*SR);X[a:a+len(x)]+=x
        e=np.sqrt(np.convolve(x**2,np.ones(1600)/1600,'same'))[::SR//FP]/.16;f=round(t*FP);E[k][f:f+len(e)]=np.maximum(E[k][f:f+len(e)],np.clip(e,0,1.2))
        J.append(dict(i=i,who=k,text=txt,t0=round(t,3),t1=round(t+d,3),w=[(b,round(t+c,3)) for b,c in zip(txt.split(),w)]));print('%2d %s %6.2f %5.2f hit %.2f | %s'%(i,k,t,d,h,rec));t+=d+ps
    t+=.05;N=int(np.ceil(t*FP));sf.write(O+'voice.wav',X[:int(N/FP*SR)],SR);json.dump(dict(frames=N,lines=J,env={k:[round(float(v),3) for v in e[:N]] for k,e in E.items()}),open(O+'time.json','w'));print('frames',N,'sec',N/FP)
