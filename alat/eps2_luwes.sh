cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial; set -e; mkdir -p ep2/seg7; WK=${1:-2}
D=$(python3 -c "import json;print(json.load(open('ep2/o4/video_eps2_kai_siap.json'))['durasi'])"); n=0
for a in $(python3 -c "print(*range(0,int(-(-$D//6))))"); do f=$(printf ep2/seg7/%02d.mp4 $a); [ -s $f ] && continue; node kk_eps2/scripts/render.mjs ep2/o4/video_eps2_kai_siap.json --bagian $((a*6))-$((a*6+6)) --mutu 12 --workers $WK --out ep2/seg7/t.mp4 > ep2/seg7.log 2>&1 || node kk_eps2/scripts/render.mjs ep2/o4/video_eps2_kai_siap.json --bagian $((a*6))-$((a*6+6)) --mutu 12 --workers $WK --out ep2/seg7/t.mp4 >> ep2/seg7.log 2>&1; mv ep2/seg7/t.mp4 $f; echo "$f $(tail -n1 ep2/seg7.log)"; done
ls ep2/seg7/[0-9]*.mp4 | sed "s#ep2/seg7/#file '#;s#\$#'#" > ep2/seg7/l.txt
ffmpeg -v error -y -f concat -safe 0 -i ep2/seg7/l.txt -i ep2/o4/video_eps2_kai_audio.wav -c:v libx264 -preset medium -crf 15 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest ep2/o4/video_eps2_kai_luwes.mp4
sed 's#ep2/o2/#ep2/o4/#g' wm/buat_wm3.py > wm/buat_wm4.py
(cd wm && python3 buat_wm4.py && python3 akhir4.py ../ep2/o4/video_eps2_kai_luwes.mp4 $V/eps2_lincah_kv1media_v4.mp4 outro2.png)
cp ep2/o4/video_eps2_kai.srt $V/eps2_lincah_kv1media_v4.srt; bash periksa.sh $V/eps2_lincah_kv1media_v4.mp4 wm/p5.jpg; echo EPS2_SELESAI
