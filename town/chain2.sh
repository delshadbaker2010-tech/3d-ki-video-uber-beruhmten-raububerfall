# chain2.sh <story>...: renders and finishes the new-world stories one after the other; a story starts as soon as out/<story>/READY exists
cd "$(dirname "$0")"
for n in "$@"; do until [ -e out/$n/READY ]; do sleep 10; done
  t=$(python3 -c "import json;print(json.load(open('out/$n/time.json'))['frames'])"); while pgrep -f "queue.sh $n\$" >/dev/null; do sleep 5; done
  c=$(ls out/$n/frames 2>/dev/null | grep -cE '^[0-9]{5}\.jpg$'); [ "$c" = "$t" ] || bash queue.sh $n; bash fin.sh $n > out/$n/fin.log 2>&1; echo "DONE $n"; done
