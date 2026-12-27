cd /tmp/claude-0/s/171780634141/scratchpad
python3 /home/user/kartun-kisah/scripts/buat.py /home/user/kartun-kisah/contoh/demo.json --out demo --workers 4
for s in pasar pendopo arsip; do node /home/user/kartun-kisah/scripts/render.mjs klip_$s.json --still 0,5 --out lat_$s; mv lat_$s/f_0.00.png /home/user/aset-kartun-kisah/3_latar/${s}_lebar.png; mv lat_$s/f_5.00.png /home/user/aset-kartun-kisah/3_latar/${s}_dekat.png
node /home/user/kartun-kisah/scripts/render.mjs klip_$s.json --out /home/user/aset-kartun-kisah/3_latar/${s}_kamera_bergerak.mp4 --workers 4; done
echo BERES
