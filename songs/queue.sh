# renders and finishes the artists one after the other; can be started again at any time, finished frames are kept
cd "$(dirname "$0")"; mkdir -p out
for n in "$@"; do
  for round in 1 2 3; do
    rm -f out/$n/frames/*.lock out/$n/frames/*.tmp.jpg
    for k in 1 2 3; do python3 mvrender.py $n full </dev/null > out/$n.r$k.log 2>&1 & done; wait
    c=$(ls out/$n/frames | grep -cE '^[0-9]{5}\.jpg$'); echo "$(date +%T) $n $c/1440"; [ "$c" = 1440 ] && break
  done
  [ "$c" = 1440 ] && { python3 mvbeat.py $n && python3 mvpost.py $n; } > out/$n.post.log 2>&1; echo "$(date +%T) $n done $?"
done
