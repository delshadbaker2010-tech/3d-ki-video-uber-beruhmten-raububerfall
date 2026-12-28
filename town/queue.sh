# queue.sh <story>: renders all frames with 3 processes; can be restarted
cd "$(dirname "$0")"; n=$1; t=$(python3 -c "import json;print(json.load(open('out/$n/time.json'))['frames'])"); mkdir -p out/$n/frames
for round in 1 2 3; do rm -f out/$n/frames/*.lock out/$n/frames/*.tmp.jpg
  for k in 1 2 3; do python3 render.py $n full </dev/null > out/$n/r$k.log 2>&1 & done; wait
  c=$(ls out/$n/frames | grep -cE '^[0-9]{5}\.jpg$'); echo "$n $c/$t"; [ "$c" = "$t" ] && break; done
