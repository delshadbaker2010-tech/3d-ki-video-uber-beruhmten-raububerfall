# fin.sh <story>: waits until all frames exist, then sound, film and check picture
cd "$(dirname "$0")"; n=$1; t=$(python3 -c "import json;print(json.load(open('out/$n/time.json'))['frames'])")
until [ "$(ls out/$n/frames 2>/dev/null | grep -cE '^[0-9]{5}\.jpg$')" = "$t" ]; do sleep 10; done
python3 sound.py $n && python3 post.py $n && python3 check.py $n out/$n.check.jpg
