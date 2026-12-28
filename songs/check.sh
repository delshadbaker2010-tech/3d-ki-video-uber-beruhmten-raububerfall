# check.sh <artist>: duration, size, loudness and a contact sheet (one picture per shot, 60% in) -> out/<artist>/check.jpg
cd "$(dirname "$0")"; f=out/$1.mp4; ls -lh $f | awk '{print $5}'
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,duration,nb_read_packets:format=duration -of csv=p=0 $f
ffmpeg -hide_banner -i $f -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "^ +(I|Peak):"
python3 - $1 <<'P'
import sys,cv2,numpy as np,mvrender as m
F=m.plan(sys.argv[1]);c=cv2.VideoCapture('out/%s.mp4'%sys.argv[1]);I=[]
for s,a,b in F:
    c.set(1,int(a+.6*(b-a)));i=cv2.resize(c.read()[1],(480,270),interpolation=cv2.INTER_AREA);cv2.putText(i,s,(6,264),0,.45,(255,255,255),1);I.append(i)
I+=[I[0]*0]*(-len(I)%4);cv2.imwrite('out/%s/check.jpg'%sys.argv[1],np.vstack([np.hstack(I[k:k+4]) for k in range(0,len(I),4)]))
P
