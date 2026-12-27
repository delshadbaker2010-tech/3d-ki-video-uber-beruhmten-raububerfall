# renders + finishes every episode listed in night.txt ("name frames"), resumes, one render at a time
cd "$(dirname "$0")/episodes"; export PYTHONPATH=../..
while true; do
  while pgrep -f "render.py full|^bash build.sh" >/dev/null; do sleep 5; done
  sleep 6; did=0
  while read -r e n; do [ -z "$e" ] && continue
    c=$(ls $e/frames/ | grep -cE '^[0-9]{5}\.jpg$')
    if [ "$c" -lt "$n" ]; then echo "$(date +%T) build $e"; bash $e/build.sh; did=1
      c=$(ls $e/frames/ | grep -cE '^[0-9]{5}\.jpg$'); echo "$(date +%T) $e frames $c/$n"; [ "$c" = "$n" ] && (bash $e/finish.sh > $e/finish.log 2>&1; echo "$(date +%T) finished $e") & break; fi
    if [ ! -f $e/${e}_v1.mp4 ] && ! pgrep -f 'post.py|finish.sh' >/dev/null; then bash $e/finish.sh > $e/finish.log 2>&1; echo "$(date +%T) finished $e"; did=1; break; fi
  done < ../night.txt
  [ $did = 0 ] && sleep 20
done
