# preview the given scenes in 3 processes and build a contact sheet
cd "$(dirname "$0")"; rm -f prev/*; i=0; A=""; B=""; C=""
for s in "$@"; do case $((i%3)) in 0) A="$A $s";; 1) B="$B $s";; 2) C="$C $s";; esac; i=$((i+1)); done
for g in "$A" "$B" "$C"; do (for s in $g; do timeout 100 python3 render.py prev $s 2>&1|grep -E "Error|line [0-9]+, in"|grep -v CUEW|tail -3; done)& done; wait
montage $(for s in "$@"; do ls prev/${s}_*.jpg; done) -tile 10x -geometry 230x+2+2 prev/sheet.png
