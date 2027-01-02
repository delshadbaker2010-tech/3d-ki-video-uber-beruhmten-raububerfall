"""python3 voice.py <story> <supertonic dir> <asr dir>: speaks all lines -> out/<story>/voice.wav, time.json (line and word times, mouth curves)"""
import sys,os,json,difflib,re,importlib,numpy as np,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
import sherpa_onnx as so,pyworld as pw
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);n,K,Z=sys.argv[1:4];ST=importlib.import_module(n);O=D+'/out/'+n+'/';os.makedirs(O,exist_ok=True)
f_=lambda x:K+'/'+x
T=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(f_('duration_predictor.int8.onnx'),f_('text_encoder.int8.onnx'),f_('vector_estimator.int8.onnx'),f_('vocoder.int8.onnx'),f_('tts.json'),f_('unicode_indexer.bin'),f_('voice.bin')),num_threads=1)))
g=lambda p:[Z+'/'+f for f in sorted(os.listdir(Z)) if f.startswith(p) and f.endswith('.onnx') and 'int8' not in f][0]
A=so.OfflineRecognizer.from_transducer(encoder=g('encoder'),decoder=g('decoder'),joiner=g('joiner'),tokens=Z+'/tokens.txt',num_threads=1)
SR=48000;SAY=dict({'Tung':'Toong'},**getattr(ST,'SAY',{}))
# who -> (speaker 0-4 female 5-9 male, semitones, speed, middle pitch in Hz before the shift)
V={'K':(5,2.2,1.02,142),'G':(6,-.6,.92,100),'R':(8,3.4,1.04,125),'M':(4,0,1.,169),'T':(3,.6,1.,189),'C':None}
V.update({'laugh':{'L':(1,.8,1.,188),'D':(7,-1.5,.98,107)},'lie':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100)},'meet':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100),'B':(7,-5.,.88,107)},'battery':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100)},'luck':{'L':(1,.8,1.,188)},'words':{'F':(9,-1.5,.88,100),'L':(1,.8,1.,188)},'jars':{'F':(9,-1.5,.88,100)},'shadow':{'L':(1,.8,1.,188)},'gta':{'S':(7,-1.5,1.,107)},'power':{'D':(0,0,.98,177)},'secret':{'D':(9,0,.95,100)},'window':{'O':(1,2.,.95,186)},'thought':{'O':(1,2.6,.96,186),'Q':(6,-2.5,.9,100)},'name':{'O':(1,2.6,.98,186)},'black':{'B':(6,-1.8,.9,100)},'task':{'H':(9,-1.5,.88,100)},'dream':{'S':(7,-3.,.92,107)},'siren':{'D':(7,-6.,.92,107)},'door':{'N':(4,0,1.,169)},'search':{'Q':(1,1.4,1.,188)},'sunc':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100),'B':(7,-3.,.92,107)},'sunb':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100),'B':(7,-3.,.92,107)},'sun':{'L':(1,.8,1.,188),'F':(9,-1.5,.88,100)}}.get(n,{}))
# feeling -> speed, pitch above the usual middle (semitones), wanted liveliness (semitones std), loudness dB, drive, brightness, tag in front of the text
EMO=dict(plain=(1.,.5,5.6,0,0,0,''),hook=(.70,2.8,6.,3.4,.3,.14,''),fun=(1.05,1.8,6.4,.5,0,.05,''),hype=(1.10,3.2,6.6,2.5,.3,.12,''),angry=(1.07,2.6,6.4,3.5,.9,.22,''),shout=(1.,4.4,5.6,4.5,.8,.22,''),
 scared=(1.12,3.4,6.6,.5,0,.05,'<breath> '),sad=(.84,-2.2,3.8,-1.5,0,-.12,''),cry=(.78,-1.2,4.6,-1.,0,-.08,'<sigh> '),warm=(.90,-.6,4.8,-.5,0,-.05,''),low=(.90,-2.4,4.2,-1.,0,0,''),laugh=(1.04,2.4,6.4,1.,0,.05,'<laugh> '),sigh=(.94,-1.2,4.8,0,0,0,'<sigh> '))
def tone_(x):
    y=resample_poly(x,1,3);f,t=pw.dio(y,16000,60,520);f=f[f>0]
    return (np.median(f),(12*np.log2(f/100)).std()) if len(f)>12 else (1.,0.)
def tight(x,keep):
    """shortens the gaps inside a line, like a fast talker does"""
    n=480;e=np.array([np.sqrt((x[k:k+n]**2).mean()) for k in range(0,len(x)-n+1,n)]);q=20*np.log10(e/np.percentile(e,92)+1e-9)<-36;o=[];k=0;K_=int(keep*100)
    while k<len(q):
        if not q[k]: o.append(x[k*n:(k+1)*n]);k+=1;continue
        j=k
        while j<len(q) and q[j]: j+=1
        if j-k>K_: h=K_//2;a=x[k*n:(k+h)*n]*np.linspace(1,0,h*n);b=x[(j-K_+h)*n:j*n]*np.linspace(0,1,(K_-h)*n);o+=[a,b]
        else: o.append(x[k*n:j*n])
        k=j
    return np.concatenate(o)
def say(v,text,emo='plain',speed=1.,takes=4):
    """speaks a line several times and keeps the take whose pitch and liveliness fit the feeling best (and whose words are understood)"""
    sid,st,sp,mid=v;es,ep,el,db,dr,br,tag=EMO[emo];best=None;f=2**(st/12)
    for j in range(takes):
        g_=so.GenerationConfig();g_.sid=sid;g_.speed=sp*es*speed/f;g_.num_steps=12;g_.silence_scale=.2;g_.extra={'lang':'en'};a=T.generate((tag if j%2==0 else '')+text,g_);x=np.array(a.samples,float);x=np.interp(np.arange(0,len(x),a.sample_rate/SR),np.arange(len(x)),x)
        m,l=tone_(x);d=12*np.log2(m/mid)-ep;_,_,hit,rec=words(x,text);c=.35*abs(d)+.5*abs(l-el)+14*(1-hit)+1.6*max(0,len(rec.split())-len(text.split()))
        if best is None or c<best[0]: best=(c,x,d,hit)
    c,x,d,hit=best;f*=2**(float(np.clip(-d*.5,-1.3,1.3))/12);x=np.interp(np.arange(0,len(x),f),np.arange(len(x)),x)
    x=tight(x,.10 if es>=1 else .16);e=np.abs(x)>.02*np.abs(x).max();i=np.flatnonzero(e);x=x[max(0,i[0]-700):i[-1]+2000];x=x/np.sqrt((x[np.abs(x)>.02*np.abs(x).max()*2]**2).mean())*.13
    if dr: k=1+2.2*dr;y=np.tanh(x*k*2)/(k*2);x=y/np.sqrt((y**2).mean())*np.sqrt((x**2).mean())
    if br: h=sosfilt(butter(1,2200,'high',fs=SR,output='sos'),x);x=x+br*2*h
    x=x*10**(db/20);x[:240]*=np.linspace(0,1,240);x[-960:]*=np.linspace(1,0,960);return x
def speak(i):
    k,txt,ps,sp=ST.LINES[i];emo=getattr(ST,'EMO',{}).get(i,'plain');tx=txt
    for a,b in SAY.items(): tx=tx.replace(a,b)
    if k=='C':
        q=[say(a,tx,'shout',sp,3) for a in((5,2.,1.,142),(1,1.,1.,186),(8,3.,1.,125),(3,3.,1.,189),(6,0,1.,100))];m_=int(np.median([len(y) for y in q]));q=[np.interp(np.linspace(0,len(y)-1,m_),np.arange(len(y)),y) for y in q];x=np.zeros(m_+1500);r=np.random.default_rng(1)
        for y in q: o=r.integers(0,900);x[o:o+len(y)]+=y*.42
        return x
    if i==0 and re.match('In this (town|world),',tx):                       # the three words of the series get their own, stronger take
        q=tx.index(',');a=say(V[k],tx[:q]+'!','hook',1.,12);b=say(V[k],tx[q+1:].strip(),emo,sp,10);return np.r_[a,np.zeros(int(.06*SR)),b]
    return say(V[k],tx,emo,sp)
def cached(i):
    """every spoken line is kept in out/<story>/v; "voice.py <story> .. .. k/n" speaks only every n-th line, so several processes can share the work"""
    import hashlib;k,txt,ps,sp=ST.LINES[i];h=hashlib.md5(repr((i==0,k,txt,sp,getattr(ST,'EMO',{}).get(i,'plain'),V[k],SAY)).encode()).hexdigest()[:12];p=O+'v/%s.npy'%h
    if not os.path.exists(p): os.makedirs(O+'v',exist_ok=True);x=speak(i);np.save(O+'v/t%s_%d.npy'%(h,os.getpid()),x);os.replace(O+'v/t%s_%d.npy'%(h,os.getpid()),p)
    return np.load(p)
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
if len(sys.argv)>4: a,b=map(int,sys.argv[4].split('/'));[cached(i) for i in range(a,len(ST.LINES),b)];sys.exit()
if __name__=='__main__':
    t=.12;X=np.zeros(SR*200);J=[];FP=24;E={k:np.zeros(FP*200) for k in V}
    for i,(k,txt,ps,sp) in enumerate(ST.LINES):
        x=cached(i);ps*=.55 if ps<.35 else .8
        w,d,h,rec=words(x,txt);a=int(t*SR);X[a:a+len(x)]+=x
        e=np.sqrt(np.convolve(x**2,np.ones(1600)/1600,'same'))[::SR//FP]/.16;f=round(t*FP);E[k][f:f+len(e)]=np.maximum(E[k][f:f+len(e)],np.clip(e,0,1.2))
        J.append(dict(i=i,who=k,text=txt,t0=round(t,3),t1=round(t+d,3),w=[(b,round(t+c,3)) for b,c in zip(txt.split(),w)]));print('%2d %s %-6s %6.2f %5.2f hit %.2f | %s'%(i,k,getattr(ST,'EMO',{}).get(i,'plain'),t,d,h,rec),flush=True);t+=d+ps
    t+=.05;N=int(np.ceil(t*FP));sf.write(O+'voice.wav',X[:int(N/FP*SR)],SR);json.dump(dict(frames=N,lines=J,env={k:[round(float(v),3) for v in e[:N]] for k,e in E.items()}),open(O+'time.json','w'));print('frames',N,'sec',N/FP)
