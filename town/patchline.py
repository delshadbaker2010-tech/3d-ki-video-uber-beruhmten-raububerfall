"""patchline.py <story> <kokoro> <asr> <line>: speaks one line again inside its old time slot (all other timings stay)"""
import sys,json;import numpy as np,soundfile as sf
import voice as v
i=int(sys.argv[4]);J=json.load(open(v.O+'time.json'));l=J['lines'][i];X,sr=sf.read(v.O+'voice.wav');k,txt,ps,sp=v.ST.LINES[i]
end=J['lines'][i+1]['t0'] if i+1<len(J['lines']) else J['frames']/24;tx=txt
for a,b in v.SAY.items(): tx=tx.replace(a,b)
while 1:
    x=v.say(*v.V[k],tx,sp)
    if len(x)/v.SR<=end-l['t0']-.04: break
    sp+=.02
w,d,h,rec=v.words(x,txt);a=int(l['t0']*v.SR);b=int(end*v.SR);X[a:b]=0;X[a:a+len(x)]+=x;sf.write(v.O+'voice.wav',X,sr)
e=np.sqrt(np.convolve(x**2,np.ones(1600)/1600,'same'))[::v.SR//24]/.16;f=round(l['t0']*24);g=round(end*24);E=J['env'][k];E[f:g]=[0.]*(g-f)
for j,q in enumerate(e):
    if f+j<g: E[f+j]=round(float(min(q,1.2)),3)
l['t1']=round(l['t0']+d,3);l['w']=[[q,round(l['t0']+c,3)] for q,c in zip(txt.split(),w)];json.dump(J,open(v.O+'time.json','w'));print('speed %.2f hit %.2f | %s'%(sp,h,rec),l['w'])
