"""forced alignment: voice.wav + meta.json -> words.json with the exact start/end of every word (offline, pocketsphinx)"""
import json,re,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder,Config
v,sr=sf.read('voice.wav');M=json.load(open('meta.json'));W=[];bad=[]
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
for w,p in (('20','T W EH N T IY'),('260','T UW HH AH N D R AH D AH N D S IH K S T IY'),('145000','W AH N HH AH N D R AH D AH N D F AO R T IY F AY V TH AW Z AH N D'),('120000','W AH N HH AH N D R AH D AH N D T W EH N T IY TH AW Z AH N D'),('14','F AO R T IY N'),('24','T W EH N T IY F AO R'),('1945','N AY N T IY N F AO R T IY F AY V'),('kilotons','K IH L AH T AH N Z'),('fallout','F AO L AW T'),('radioactive','R EY D IY OW AE K T IH V'),('1961','N AY N T IY N S IH K S T IY W AH N'),('250','T UW HH AH N D R AH D AH N D F IH F T IY'),('700','S EH V AH N HH AH N D R AH D'),('mattocks','M AE T AH K S'),('hiroshima','HH IH R OW SH IY M AH'),('voltage','V OW L T IH JH'),('ejection','IH JH EH K SH AH N'),('hydrogen','HH AY D R AH JH AH N'),('nuclear','N UW K L IY ER'),('lowkey','L OW K IY'),('bruh','B R AH'),('bro','B R OW'),('loafers','L OW F ER Z'),('vibes','V AY B Z'),('gonna','G AA N AH'),('awkward','AO K W ER D'),('backyard','B AE K Y AA R D'),('1971','N AY N T IY N S EH V AH N T IY W AH N'),('1980','N AY N T IY N EY T IY'),('2016','T W EH N T IY S IH K S T IY N'),('thanksgiving','TH AE NG K S G IH V IH NG'),('flirting','F L ER T IH NG'),('reno','R IY N OW'),('parachutes','P EH R AH SH UW T S'),('serial','S IH R IY AH L'),('peruggia','P ER UW JH AH'),("peruggia's",'P ER UW JH AH Z'),('vincenzo','V IH N CH EH N Z OW'),('louvre','L UW V'),('1911','N AY N T IY N IH L EH V AH N'),('1913','N AY N T IY N TH ER T IY N'),('smock','S M AA K'),('reopens','R IY OW P AH N Z'),('1962','N AY N T IY N S IH K S T IY T UW'),('1979','N AY N T IY N S EH V AH N T IY N AY N'),('2013','T W EH N T IY TH ER T IY N'),('u_s','Y UW EH S'),('fbi','EH F B IY AY'),('anglin','AE NG G L IH N'),('alcatraz','AE L K AH T R AE Z'),('raincoats','R EY N K OW T S'),('raft','R AE F T'),('manhunt','M AE N HH AH N T'),('reportedly','R IH P AO R T IH D L IY')): d.lookup_word(w) or d.add_word(w,p,True)
for m in M:
    a=v[max(0,int((m['start']-.05)*sr)):int((m['end']+.08)*sr)];off=max(0,m['start']-.05);x=(np.clip(resample_poly(a,2,3)*.9/np.abs(a).max(),-1,1)*32767).astype(np.int16).tobytes()
    ws=m['text'].split();k=['u_s' if w=='US' else re.sub(r"[^a-z0-9']",'',w.lower()) for w in ws]
    miss=[w for w in k if d.lookup_word(w) is None]
    if miss: print('NOT IN DICT',miss)
    d.set_align_text(' '.join(k));d.start_utt();d.process_raw(x,full_utt=True);d.end_utt()
    s=[(q.word,q.start_frame/100+off,(q.end_frame+1)/100+off) for q in (d.seg() or []) if not q.word.startswith(('<','['))]
    if len(s)!=len(ws):      # fallback: spread the words over the voiced part
        bad.append(m['text']);h=int(.01*sr);e=np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a)-h,h)])>.02;vo=np.where(e)[0];L=np.array([len(w)+1.5 for w in k]);c=np.r_[0,np.cumsum(L)]/L.sum()*len(vo);s=[(w,off+vo[min(len(vo)-1,int(c[i]))]*.01,off+vo[min(len(vo)-1,int(c[i+1]))]*.01) for i,w in enumerate(k)]
    for (q,b,e),w in zip(s,ws): W.append([round(b,3),round(e,3),w,bool(re.search(r'[,.?!]$',w))])
json.dump(W,open('words.json','w'));print(len(W),'words, failed lines:',bad)
