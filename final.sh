cd "$(dirname "$0")"
ffmpeg -v error -y -framerate 24 -i frames/%05d.jpg -i mix.wav -vf "scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=contrast=1.05:saturation=1.2:gamma=1.18,vignette=PI/9,ass=subs.ass,format=yuv420p" -c:v libx264 -preset medium -crf 20 -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart antwerp_sandwich_heist.mp4
