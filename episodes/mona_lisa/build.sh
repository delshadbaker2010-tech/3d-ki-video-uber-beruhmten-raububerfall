# voice -> frames (3 processes, resumes) ; then: bash finish.sh
cd "$(dirname "$0")"; export PYTHONPATH=../..; ln -sfn ../../models models; mkdir -p frames prev
[ -f tex/mona_n.png ] || python3 textures.py; [ -f voice.wav ] || python3 ../../voice.py
S=($(python3 -c "from audio_cuts import CUTS;print(*[c[1] for c in CUTS])"))
for k in 0 1 2;do python3 ../../render.py full $(for i in "${!S[@]}";do [ $((i%3)) = $k ]&&echo ${S[$i]};done) > r$k.log 2>&1 & done; wait
echo frames $(ls frames/?????.jpg|wc -l); ! grep -hE "Error:" r?.log
