# contact sheet of the given scenes (all when none are given), 4 processes
i=0;for k in 0 1 2 3;do G[$k]="";done
for s in ${@:-$(python3 -c "from audio_cuts import CUTS;print(*[c[1] for c in CUTS])")};do G[$((i%4))]+=" $s";i=$((i+1));L="$L $s";done
for g in "${G[@]}";do [ -n "$g" ]&&(python3 ../../render.py prev $g 2>&1|grep -E "Error|line [0-9]+, in"|grep -v CUEW|tail -4)& done;wait
montage $(for s in $L;do ls prev/${s}_*.jpg;done) -tile 12x -geometry 165x+2+2 prev/sheet.png
