# cuplik.sh berkas.json folder [nama,nama]   (tanpa nama = semua)
F=$1; O=$2; cd $S/gabung/skill/kartun-kisah; rm -rf $O; node scripts/drone.mjs $F --lihat $O --ukuran ${UK:-405x720} --pekerja ${PK:-4} ${3:+--pilih $3} 2>&1 | grep -v "png "; montage $(ls -v $O/*.png) -tile ${KOL:-7}x -geometry ${LB:-330}x+3+3 $O.jpg; ls $O | wc -l
