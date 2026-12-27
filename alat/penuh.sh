cd /tmp/claude-0/s/171780634141/scratchpad; V=/home/user/video-serial; set -e
python3 kk_beku/scripts/buat.py laga2s.json --out laga_o4 --workers 4 > laga_o4/r.log 2>&1; tail -n 1 laga_o4/r.log
(cd wm && python3 akhir4.py ../laga_o4/laga_kai.mp4 $V/laga_kai_kv1media_v4.mp4)
bash periksa.sh $V/laga_kai_kv1media_v4.mp4 wm/pl4.jpg; echo LAGA_SELESAI
python3 kk_beku/scripts/buat.py kk_beku/contoh/serial_eps2_kai.json --rekaman vo2.wav --out ep2/o4 --workers 4 > ep2/r4.log 2>&1; tail -n 1 ep2/r4.log
sed 's#ep2/o2/#ep2/o4/#g' wm/buat_wm3.py > wm/buat_wm4.py
(cd wm && python3 buat_wm4.py && python3 akhir4.py ../ep2/o4/video_eps2_kai.mp4 $V/eps2_lincah_kv1media_v3.mp4 outro2.png)
cp ep2/o4/video_eps2_kai.srt $V/eps2_lincah_kv1media_v3.srt; bash periksa.sh $V/eps2_lincah_kv1media_v3.mp4 wm/p4.jpg; echo EPS2_SELESAI
