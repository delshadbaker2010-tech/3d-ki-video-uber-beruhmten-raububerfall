# redo.sh <shot> <artist…>: renders one shot again and rebuilds the videos; old frames are kept in out/<artist>/old_<shot>
cd "$(dirname "$0")"; s=$1; shift
for n in "$@"; do
  o=out/$n/old_$s; if [ ! -d $o ]; then mkdir -p $o
  python3 -c "import mvrender as m;[print('%05d.jpg'%i) for s,a,b in m.plan('$n') if s=='$s' for i in range(a,b)]" | while read f; do mv out/$n/frames/$f $o/; done; fi
  rm -f out/$n/frames/${s}_*.lock
  python3 mvrender.py $n full $s </dev/null > out/$n.redo.log 2>&1
  c=$(ls out/$n/frames | grep -cE '^[0-9]{5}\.jpg$'); [ "$c" = 1440 ] && python3 mvpost.py $n > out/$n.post.log 2>&1; echo "$n $c done $?"
done
