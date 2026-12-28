# chain.sh: renders the stories listed in out/list.txt one after the other; new names can be added while it runs
cd "$(dirname "$0")"
while true; do n=$(while read -r a; do [ -n "$a" ] && [ ! -e "out/$a/done" ] && echo "$a" && break; done < out/list.txt); [ -z "$n" ] && break
  while pgrep -f "render.py [a-z0-9]* full" >/dev/null || [ "$n" != gta -a ! -e out/gta/done -a "$(ls out/gta/frames 2>/dev/null | grep -cE '^[0-9]{5}\.jpg$')" -lt 1748 ]; do sleep 5; done
  bash queue.sh $n && touch out/$n/done; done
