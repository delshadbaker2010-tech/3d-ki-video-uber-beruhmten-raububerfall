# prev.sh <story> [shot...]: quick preview pictures of all (or some) shots, 4 processes; a broken shot does not stop the others
cd "$(dirname "$0")"; n=$1; shift; mkdir -p out/$n/prev; A="$@"; [ -z "$A" ] && A=$(python3 -c "import sys;sys.argv=['x'];import ${n}_shots as Q;print(*[s[2] for s in Q.SH])" 2>/dev/null)
for s in $A; do rm -f out/$n/prev/${s}_?.jpg out/$n/prev/$s.lock; done
echo $A | tr ' ' '\n' | awk '{print > "/tmp/pv" NR%4}' ; for k in 0 1 2 3; do (cat /tmp/pv$k 2>/dev/null | xargs -r -n 4 sh -c 'SPP=2 python3 render.py '$n' prev "$@" 2>&1 | grep -A0 "Error\|line .* in [a-z]"' x) & done; wait; rm -f /tmp/pv?
