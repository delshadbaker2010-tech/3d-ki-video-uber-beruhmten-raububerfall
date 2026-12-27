# renders one episode on Google Colab: bash colab.sh <episode> <folder for frames and video>
set -e
cd "$(dirname "$0")"; EP=$1; KEEP=$2
echo "1/4 Programme installieren (einige Minuten) ..."
if command -v apt-get >/dev/null && [ -z "$SKIP_APT" ]; then apt-get -qq update >/dev/null; apt-get -qq install -y fonts-inter ffmpeg libxi6 libxkbcommon0 libsm6 libgl1 libegl1 libxxf86vm1 libxfixes3 >/dev/null; fi
[ -d .venv ] || { pip install -q uv; uv venv -q -p 3.13 .venv; uv pip install -q -p .venv/bin/python bpy==5.3.1 numpy scipy soundfile opencv-python-headless pocketsphinx; }
W=/usr/share/fonts/opentype/inter/Inter-Black.otf
if [ ! -f $W ]; then F=$(find /usr/share/fonts -iname 'Inter-Black.*' | head -1); [ -n "$F" ] || { echo "Schriftart Inter fehlt"; exit 1; }; mkdir -p "$(dirname $W)"; ln -s "$F" $W; fi
export PATH="$PWD/.venv/bin:$PATH" PYTHONPATH="$PWD" GPU=1; cd "episodes/$EP"
[ -f voice.wav ] || ffmpeg -v error -i voice.flac voice.wav
mkdir -p "$KEEP/frames" prev; [ -e frames ] || ln -s "$KEEP/frames" frames; rm -f frames/*.tmp.jpg
S=($(python3 -c "from audio_cuts import CUTS;print(*[c[1] for c in CUTS])")); N=$(python3 -c "from audio_cuts import END;print(round(END*24))")
echo "2/4 Rendern: $N Bilder (fertige werden uebersprungen) ..."
for k in 0 1; do python3 ../../render.py full $(for i in "${!S[@]}"; do [ $((i%2)) = $k ] && echo ${S[$i]}; done) > r$k.log 2>&1 & done
while [ -n "$(jobs -rp)" ]; do D=$(ls frames | grep -cE '^[0-9]{5}.jpg$' || true); P=$((D*20/N)); printf '%s%s %d %%  (%d/%d)\n' "$(printf '█%.0s' $(seq 1 $P) | head -c $((P*3)))" "$(printf '░%.0s' $(seq 1 $((20-P))) | head -c $(((20-P)*3)))" $((D*100/N)) $D $N; sleep ${EVERY:-20}; done
grep -h "no usable GPU" r?.log | head -1 || true
D=$(ls frames | grep -cE '^[0-9]{5}.jpg$' || true); [ "$D" -ge "$N" ] || { echo "Es fehlen noch $((N-D)) Bilder. Zelle einfach noch einmal starten."; grep -h "Error" r?.log | tail -3 || true; exit 1; }
echo "3/4 Ton, Untertitel, Video ..."; bash finish.sh
cp ./*_v*.mp4 "$KEEP/"; echo "4/4 Fertig! Das Video liegt in deinem Google Drive im Ordner KeyholeCrimes/$EP"
