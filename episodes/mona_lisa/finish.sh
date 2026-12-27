cd "$(dirname "$0")"; export PYTHONPATH=../.. OUT=mona_lisa_heist.mp4
python3 ../../subs.py|grep overlaps && python3 audio.py && python3 ../../post.py && ffprobe -v error -show_entries format=duration,size -of csv $OUT
