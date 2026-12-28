# wait until an episode's video is finished: bash wait.sh <episode>
cd "$(dirname "$0")/episodes/$1"; until [ -f $1_v1.mp4 ] && ! pgrep -f "post.py|finish.sh" >/dev/null; do sleep 10; done; ls -la $1_v1.mp4
