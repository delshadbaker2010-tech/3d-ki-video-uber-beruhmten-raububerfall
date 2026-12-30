cd "$(dirname "$0")"; export PYTHONPATH=../.. OUT=chn_ind_v1.mp4 VIG=.30
python3 ../../subs.py|grep overlaps && python3 audio.py && python3 ../../post.py && ffprobe -v error -show_entries format=duration,size -of csv $OUT
