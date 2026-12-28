import json,re,numpy as np,soundfile as sf
v,sr=sf.read('voice.wav');M=json.load(open('meta.json'));W=[]
for m in M:
    a=v[int(m['start']*sr):int(m['end']*sr)];h=int(.01*sr);e=np.array([np.abs(a[i:i+h]).max() for i in range(0,len(a)-h,h)])
    on=np.where(e>.02)[0];s0,s1=on[0],on[-1]
    ph=[p.strip() for p in re.findall(r"[^,.?!]+[,.?!]*",m['text']) if p.strip()]
    gaps=[];i=s0
    while i<s1:
        if e[i]<=.02:
            j=i
            while j<s1 and e[j]<=.02:j+=1
            gaps.append((j-i,i,j));i=j
        else:i+=1
    # expected boundary positions, choose best gaps near them
    K=len(ph)-1;cuts=[]
    if K:
        L=[len(p)+2 for p in ph];tot=sum(L);xs=[s0+(s1-s0)*c/tot for c in np.cumsum(L)[:-1]]
        g=[q for q in gaps if q[0]>=4]
        from itertools import combinations
        g=sorted(sorted(g,reverse=True)[:12]+[(0,int(x),int(x)) for x in xs],key=lambda q:q[1])  # fallback: no pause
        def score(cs):
            sp=np.diff([s0]+[v for q in cs for v in (q[1],q[2])]+[s1])[::2]
            return sum(min(q[0],25)-.25*abs((q[1]+q[2])/2-x) for q,x in zip(cs,xs))-sum(20*max(0,4.5*len(p)-d) for p,d in zip(ph,sp))
        cuts=max(combinations(g,K),key=score)
    st=[s0]+[g[2] for g in cuts];en=[g[1] for g in cuts]+[s1]
    for p,s,f in zip(ph,st,en):
        print('%6.2f %5.2f %s'%(m['start']+s*.01,(f-s)*.01,p))
        w=p.split();l=[len(x)+1.5 for x in w];T=sum(l);q=s
        for i,(x,y) in enumerate(zip(w,l)):
            d=(f-s)*y/T;W.append([m['start']+q*.01,m['start']+(q+d)*.01,x,i==len(w)-1]);q+=d
import os
if os.path.exists('words.json'): W=json.load(open('words.json'))      # exact word times from align.py
C=[];cur=[]
for w in W:
    cur.append(w)
    if w[3] or len(cur)==3 or sum(len(x[2])+1 for x in cur)>=15: C.append(cur);cur=[]
from PIL import ImageFont
_f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Black.otf',96); wid=lambda s:_f.getlength(s)*.83+30   # libass draws this font smaller than its nominal size
ts=lambda t:'%d:%02d:%05.2f'%(t//3600,t%3600//60,t%60)
out="""[Script Info]
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: C,Inter Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,-1,0,1,11,5,5,60,60,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
HOT={"SANDWICH","MISSING","THIEF","OVER","HAIRSPRAY!","SILENCE","ALMOST","MISTAKE","DNA","KING","KEYS","HEAT","SENSOR","WATCHING","IDENTIFIED"}
import os
if os.path.exists('hot.json'): HOT=set(json.load(open('hot.json')))
cl=lambda s:re.sub(r"[.,]$","",s).upper()
for ci,c in enumerate(C):
    nxt=C[ci+1][0][0] if ci+1<len(C) else 1e9
    for i,w in enumerate(c):
        e=c[i+1][0] if i+1<len(c) else min(nxt,w[1]+.35)
        parts=[((r"{\c&H3A3AFF&\fscx114\fscy114}%s{\r}" if cl(x[2]) in HOT else r"{\c&H00D7FF&\fscx108\fscy108}%s{\r}") if j==i else "%s")%cl(x[2]) for j,x in enumerate(c)]
        # one line if short, else break
        # stay clear of the buttons on the right (TikTok/Shorts): no line wider than 780 px
        words=[cl(x[2]) for x in c]; one=len(c)==1 or wid(' '.join(words))<=780
        txt=' '.join(parts) if one else ' '.join(parts[:-1])+r'\N'+parts[-1]
        big=max(wid(' '.join(words)) if one else max(wid(' '.join(words[:-1])),wid(words[-1])),1); fs=r'\fs%d'%int(96*min(1,780/big))
        pop=r"{\pos(540,1390)"+fs+(r"\fscx80\fscy80\t(0,80,\fscx100\fscy100)" if i==0 else "")+"}"
        out+="Dialogue: 0,%s,%s,C,,0,0,0,,%s%s\n"%(ts(w[0]),ts(e),pop,txt)
# questions for the viewer at the top of the picture: extra.json = [[start, end, text], ...]
if os.path.exists('extra.json'):
    for a,b,x,*k in json.load(open('extra.json')):
        out+="Dialogue: 1,%s,%s,C,,0,0,0,,{\\pos(540,330)\\fs84\\bord10\\c%s\\fscx60\\fscy60\\t(0,140,\\fscx108\\fscy108)\\t(140,220,\\fscx100\\fscy100)\\fad(0,120)}%s\n"%(ts(a),ts(b),{"G":"&H6BF04A&","R":"&H4A4AFF&"}.get(k[0] if k else "","&H00D7FF&"),x)
open('subs.ass','w').write(out)
bad=[(p[2],q[2]) for p,q in zip(W,W[1:]) if q[0]<p[1]-1e-6 or p[1]-p[0]<.05];print('overlaps/too short:',bad)
print(len(W));print([(round(w[0],1),w[2]) for w in W if w[2] in('sandwich.','vault,','hairspray!','Gold.','Cash.','DNA','silent.')])
