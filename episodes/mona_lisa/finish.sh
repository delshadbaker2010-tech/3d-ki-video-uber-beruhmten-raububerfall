cd "$(dirname "$0")"; export PYTHONPATH=../.. OUT=mona_lisa_heist_v2.mp4 VIG=.30
python3 ../../align.py && python3 ../../subs.py|grep overlaps && python3 audio.py && python3 ../../post.py && ffprobe -v error -show_entries format=duration,size -of csv $OUT
