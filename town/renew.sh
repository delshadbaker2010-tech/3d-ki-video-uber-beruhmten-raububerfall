# renew.sh <story ...>: renders the shots with the open town again (after town.py changed) and assembles the films; can be restarted
cd "$(dirname "$0")"
for n in "$@"; do
  while pgrep -f "render.py [a-z0-9]* full" >/dev/null; do sleep 5; done
  if [ ! -e out/$n/renewed ]; then python3 uses.py $n frames 2>/dev/null | while read -r s a b; do echo "$n $s $a $b"; rm -f out/$n/frames/$s.lock; for i in $(seq $a $((b-1))); do rm -f out/$n/frames/$(printf %05d $i).jpg; done; done; touch out/$n/renewed; fi
  bash queue.sh $n; bash fin.sh $n; done
