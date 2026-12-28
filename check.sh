# final checks for one episode, run side by side: bash check.sh name [folder] -> contact sheet path + numbers
f=episodes/$1/$1_v1.mp4; o=${2:-/tmp}/$1_sheet.jpg
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets:format=duration,size -of compact $f &
ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:" | tail -2 &
ffmpeg -hide_banner -nostats -y -i $f -filter_complex "[0:v]scale=270:-2,split[a][b];[a]fps=1/2.2,scale=170:-1,tile=14x3[s];[b]blackdetect=d=0.15:pix_th=0.05[k]" -map "[s]" -frames:v 1 $o -map "[k]" -f null - 2>&1 | grep -E "black_start|Error|Invalid" &
wait; echo $o
