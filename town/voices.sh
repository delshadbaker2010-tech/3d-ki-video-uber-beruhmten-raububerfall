# voices.sh <supertonic dir> <asr dir> <story ...>: speaks the stories one after the other, 2 at a time
cd "$(dirname "$0")"; a=$1; b=$2; shift 2; mkdir -p out; printf '%s\n' "$@" | xargs -P2 -I{} sh -c "mkdir -p out/{}; python3 voice.py {} $a $b > out/{}/voice.log 2>&1 && touch out/{}/voice.ok"
