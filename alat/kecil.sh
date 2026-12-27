# kecil.sh v nama : salinan enteng ke folder video
cd /tmp/claude-0/s/171780634141/scratchpad; ffmpeg -v error -y -i $1/o/$2.mp4 -c:v libx264 -preset veryfast -crf 22 -maxrate 6.5M -bufsize 13M -pix_fmt yuv420p -c:a copy -movflags +faststart /home/user/video-serial/$2.mp4; cp $1/o/$2.srt /home/user/video-serial/ 2>/dev/null; ls -la /home/user/video-serial/$2.mp4
