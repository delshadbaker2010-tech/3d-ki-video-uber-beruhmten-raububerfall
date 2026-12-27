# render everything (two processes), then sound, captions and final encode
cd "$(dirname "$0")"; mkdir -p frames prev
S=$(python3 -c "import render;print(*[f[0] for f in render.F])"|tail -1); A=$(echo $S|tr ' ' '\n'|awk 'NR%2'); B=$(echo $S|tr ' ' '\n'|awk 'NR%2==0')
python3 render.py full $A > r1.log 2>&1 & python3 render.py full $B > r2.log 2>&1 & wait
echo frames $(ls frames/?????.jpg|wc -l); grep -hE "Error:" r?.log
python3 subs.py|grep overlaps && python3 audio.py && python3 post.py && ffprobe -v error -show_entries format=duration,size -of csv antwerp_heist_v2.mp4
ffmpeg -v error -y -i antwerp_heist_v2.mp4 -vf "fps=24/43,scale=200:-1,tile=12x4" -frames:v 1 prev/check.jpg
