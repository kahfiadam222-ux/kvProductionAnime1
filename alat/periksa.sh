F=$1; N=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$F"); echo durasi $N; nice ffmpeg -hide_banner -i "$F" -vf scale=180:-1,blackdetect=d=0.15 -af loudnorm=print_format=summary -f null - 2>&1 | grep -i "black_start\|Input Integ\|Input True"
nice ffmpeg -y -v error -i "$F" -vf "fps=48/$N,scale=160:-1,tile=12x4" -frames:v 1 $2
