cd /tmp/claude-0/s/171780634141/scratchpad; B=/home/user/kartun-kisah/scripts/buat.py; C=/home/user/kartun-kisah/contoh; rm -f semua.log
r(){ (cd $1 && nice python3 $B $C/$2.json --out o --workers $4 > r.log 2>&1; k=$?; echo "$1 selesai $k" >> ../semua.log; [ $k = 0 ] && bash ../kecil.sh $1 $3; echo "$1 siap" >> ../semua.log); }
r v6 latihan_gerak latihan_gerak_dan_tangan 3
(r v3 transformasi transformasi_16_petarung 2; r v5 putar_tokoh putar_360_semua_tokoh 2) & (r v2 serial_2_kai_dari_dlaga video2_kai_dari_dlaga 2; r v1 serial_1_asal_usul_dunia video1_asal_usul_dunia 2) & wait
