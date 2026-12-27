# final checks for one episode: bash check.sh name -> contact sheet path + numbers
f=episodes/$1/$1_v1.mp4; o=${2:-/tmp}/$1_sheet.jpg
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets:format=duration,size -of compact $f
ffmpeg -hide_banner -nostats -i $f -af ebur128=peak=true -vn -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -hide_banner -nostats -i $f -vf blackdetect=d=0.15:pix_th=0.05 -an -f null - 2>&1 | grep black_start
ffmpeg -v error -y -i $f -vf "fps=1/2.2,scale=170:-1,tile=14x3" -frames:v 1 $o; echo $o
