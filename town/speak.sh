# speak.sh <story>: all lines in 4 processes, then the times
cd "$(dirname "$0")"; S=/tmp/claude-0/s/920227260202/scratchpad/tts; A="$S/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 $S/sherpa-onnx-zipformer-small-en-2023-06-26"
for k in 0 1 2 3; do python3 voice.py $1 $A $k/4 2>/dev/null & done; wait
python3 voice.py $1 $A 2>/dev/null
